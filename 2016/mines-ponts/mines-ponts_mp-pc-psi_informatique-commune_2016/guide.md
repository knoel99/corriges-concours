# Mines-Ponts MP-PC-PSI — Informatique commune 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve étudie la propagation d’une épidémie à trois échelles : une **ligne de données** par pays et par année, un **vecteur de quatre fractions** pour toute la population, puis une **case par individu** dans un modèle spatial. Il faut savoir ce que représente l’objet manipulé : un code pays n’identifie pas à lui seul un relevé annuel, et une fraction d’infectés ne dit pas quelles cases sont voisines.

| Partie | Questions | Notions mobilisées |
|---|---|---|
| I — Tri et bases de données | Q1–Q9 | Tri par insertion, invariant, complexité, clé primaire, jointure et classement SQL |
| II — Modèle à compartiments | Q10–Q14 | Vecteurs NumPy, Euler explicite, historique des états, rectangles à gauche |
| III — Modélisation dans des grilles | Q15–Q25 | Listes de listes, voisinage, transitions aléatoires simultanées, terminaison et dichotomie |

**Gestion du temps.** Pour 1 h 30 sans ordinateur ni calculatrice, une répartition possible est de consacrer 25 minutes à chacune des deux premières parties, 35 minutes à la troisième et 5 minutes à la relecture. Les questions de lecture de code et les requêtes simples sont abordables indépendamment des plus longues démonstrations. En cas de blocage sur Q14, on peut passer directement à Q15. À la relecture, vérifier surtout les indices temporels en Q13–Q14 et la grille sur laquelle on lit les voisins en Q20.

## Partie I — Tri et bases de données

Le tri demandé insère une valeur à la fois dans un préfixe déjà ordonné. Pour les requêtes, on distinguera la sélection des lignes, le choix des colonnes et, lorsqu’un calcul utilise deux tables, l’appariement des observations.

### Q1
> [!INDICATION]
> Pour chaque valeur de `i`, noter `x` avant toute écriture. Suivre ensuite la case où il faudra le réinsérer, plutôt que de recopier la liste après chaque ligne de code.

#### Solution

À droite de l’indice `i`, rien ne change. À sa gauche, seuls les éléments strictement plus grands que `x` se décalent.

| `i` | `x` | Éléments décalés, dans l’ordre des décalages | Liste après réinsertion |
|---:|---:|---|---|
| 1 | 2 | 5 | `[2, 5, 3, 1, 4]` |
| 2 | 3 | 5 | `[2, 3, 5, 1, 4]` |
| 3 | 1 | 5, puis 3, puis 2 | `[1, 2, 3, 5, 4]` |
| 4 | 4 | 5 | `[1, 2, 3, 4, 5]` |

La question porte sur la fin du `for` à chaque passage : il faut donc relever la liste **après** `L[j] = x`.

### Q2
> [!INDICATION]
> La borne droite d’une tranche Python est exclue. Quel préfixe peut-on supposer trié juste avant l’itération `i` ?

> [!INDICATION]
> À la sortie du `while`, distinguer les éléments qui sont restés à gauche de `j` et ceux qui ont été décalés à droite. Où se situe `x` par rapport à chacun des deux groupes ?

#### Solution

**Initialisation.** À l’entrée de l’itération 1, `L[0:1]` contient le seul élément `L[0]`. Ce préfixe est trié.

**Conservation.** Supposons `L[0:i]` trié à l’entrée de l’itération `i`. On garde `L[i]` dans la variable `x`. En partant de la droite, on décale les éléments du préfixe tant qu’ils sont strictement supérieurs à `x`. Leur ordre relatif est conservé. Le compteur `j` diminue à chaque décalage et ne descend pas sous zéro.

À l’arrêt, si `j` est non nul, le voisin de gauche vérifie `L[j-1] <= x`. Par l’ordre du préfixe, c’est aussi le cas de tous les éléments précédents. Si `j` est nul, il n’y a pas d’élément à gauche. À droite de l’emplacement `j`, jusqu’à l’indice `i` inclus, il n’y a que les éléments décalés, tous strictement supérieurs à `x`. Écrire `L[j] = x` rend donc **`L[0:i+1]` trié**. Chaque ancienne valeur est présente avec la même multiplicité : les unes ont été déplacées, la valeur sauvegardée a été réinsérée.

**Conclusion.** La dernière itération correspond à `i = n-1`, donc `L[0:n]` est trié et est une permutation de la liste initiale. Pour une liste de longueur 1, la conclusion vaut sans entrer dans la boucle.

> [!METHODE]
> Pour prouver qu’un programme effectue un tri, justifier deux propriétés : l’ordre final et la conservation des éléments. L’ordre seul ne suffit pas : remplacer toutes les valeurs par zéro produirait aussi une liste ordonnée.

### Q3
> [!INDICATION]
> Chercher deux listes pour lesquelles le nouvel élément parcourt respectivement la plus petite et la plus grande distance possible à chaque insertion.

> [!INDICATION]
> Pour comparer avec un tri qui partage la liste en deux, compter le travail total à un niveau de découpage, puis le nombre de niveaux.

#### Solution

Sur une liste déjà croissante au sens large, le test `x < L[j-1]` échoue dès sa première évaluation à chaque passage du `for`. Il reste un travail constant pour chacun des $n-1$ passages. Le **meilleur cas est en $\Theta(n)$**.

Sur une liste strictement décroissante, la valeur à insérer est à chaque fois plus petite que toutes les précédentes. À l’indice $i$, le `while` effectue $i$ décalages, ce qui est le maximum possible. Le total vaut

$$\sum_{i=1}^{n-1}i=\frac{n(n-1)}2$$

Le **pire cas est en $\Theta(n^2)$**.

Le **tri fusion** partage la liste en deux jusqu’aux singletons, puis fusionne les listes triées. Une fusion classique écrit tous les éléments concernés. Le volume traité par niveau est linéaire et la profondeur est logarithmique. Pour cette version qui fait toujours les fusions, les temps du meilleur et du pire cas sont tous deux en **$\Theta(n\log n)$**.

### Q4
> [!INDICATION]
> Distinguer ce qui sert à comparer deux éléments et ce qu’il faut sauvegarder ou déplacer pour ne pas perdre l’association entre un nom et son entier.

#### Solution

`x` désigne maintenant un couple entier, tandis que `x[1]` est sa clé de tri. Le reste du mécanisme d’insertion demeure inchangé :

```python
def tri_chaine(L):
    for i in range(1, len(L)):
        x = L[i]
        j = i
        while j > 0 and x[1] < L[j-1][1]:
            L[j] = L[j-1]
            j -= 1
        L[j] = x
```

La liste passée en argument est modifiée, comme dans l’exemple du sujet. En cas d’égalité des clés, le couple antérieur n’est pas décalé : ce tri conserve l’ordre initial des ex æquo.

> [!PIEGE]
> Comparer directement les couples ferait d’abord intervenir les noms. À l’inverse, déplacer seulement les entiers laisserait les noms à leur place et fausserait les associations.

### Q5
> [!INDICATION]
> Une clé doit distinguer deux **lignes de la table**, pas seulement deux pays. Chercher des répétitions dans chacune des colonnes proposées.

#### Solution

`nom` et `iso` se répètent pour le Brésil en 2009 et en 2010. `annee` se répète par exemple pour le Brésil et le Kenya en 2010. **Aucun des trois attributs n’est donc une clé à lui seul.**

En revanche, pour des données annuelles à raison d’un relevé par pays et par année, **`(iso, annee)` identifie une ligne**. Les deux colonnes ont des rôles distincts : la première distingue les pays, la seconde distingue les observations successives d’un pays.

### Q6
> [!INDICATION]
> Traduire séparément « toutes les données », « de l’année 2010 » et « supérieur ou égal ». Les deux conditions sur les lignes doivent être vérifiées ensemble.

#### Solution

```sql
SELECT *
FROM palu
WHERE annee = 2010 AND deces >= 1000;
```

L’étoile conserve toutes les colonnes. Le filtre sur les décès est inclusif : une ligne comptant exactement 1 000 décès est retenue. Parmi les lignes montrées, celles du Kenya et de l’Ouganda passent le filtre ; l’extrait ne donne pas nécessairement toute la réponse.

### Q7
> [!INDICATION]
> Dans quelle table trouve-t-on le numérateur ? Et le dénominateur ? Déterminer les correspondances nécessaires pour que les deux nombres décrivent la même observation.

> [!INDICATION]
> Avant de traduire le quotient en SQL, préciser son unité : le résultat demandé n’est ni un effectif brut ni un pourcentage.

#### Solution

Pour chaque pays ayant les deux relevés en 2011, il faut calculer

$$\text{incidence pour 100 000 personnes}=\frac{100\,000\times\text{nouveaux cas en 2011}}{\text{population en 2011}}$$

Les colonnes à apparier ne portent pas les mêmes noms dans les deux tables :

```sql
SELECT p.nom, 100000.0 * p.cas / d.pop AS incidence
FROM palu AS p
JOIN demographie AS d
  ON d.pays = p.iso AND d.periode = p.annee
WHERE p.annee = 2011;
```

Le littéral décimal permet de calculer un quotient non entier. Pour vérifier l’échelle sur la ligne du Mali, $100\,000\times307\,035/14\,417\,000\simeq2\,130$ : ce sont environ 2 130 nouveaux cas pour 100 000 personnes en 2011.

> [!PIEGE]
> Joindre seulement sur le pays associerait potentiellement un nombre de cas de 2011 à plusieurs populations annuelles. Filtrer `p.annee` ne suffit pas à fixer `d.periode` si les années ne sont pas reliées.

### Q8
> [!INDICATION]
> Délimiter d’abord l’ensemble dans lequel se fait le classement. Penser ensuite au sens du classement et au nombre de lignes à sauter.

#### Solution

```sql
SELECT nom
FROM palu
WHERE annee = 2010
ORDER BY cas DESC
LIMIT 1 OFFSET 1;
```

On classe les pays de 2010 par **nombre de cas**, non par décès. Dans l’ordre décroissant, le maximum occupe la première ligne. On saute celle-ci avec `OFFSET 1`, puis on conserve une ligne. L’absence d’ex æquo garantit que le nom au deuxième rang est déterminé. On ne peut pas le déduire en classant seulement les quelques lignes reproduites dans l’énoncé.

### Q9
> [!INDICATION]
> Lire les noms des deux colonnes dans l’ordre de la projection. Quelle fonction déjà écrite travaille sur des éléments de cette forme ?

#### Solution

La sélection a déjà limité les lignes à 2010 et la projection a mis `deces` en deuxième position dans `(nom, deces)`. On écrit simplement :

```python
tri_chaine(deces2010)
```

> [!PIEGE]
> Ne pas affecter le résultat à `deces2010`. La fonction de Q4 modifie la liste et, faute de `return` explicite, renvoie `None`.

## Partie II — Modèle à compartiments

**Rappel de cours.** Dans le schéma d’Euler explicite, on part de l’état au début du pas et on lui ajoute la dérivée à cet instant multipliée par la durée du pas. Pour un système à retard, le début du pas reste l’instant de référence, mais le calcul de la dérivée consulte aussi l’historique.

### Q10
> [!INDICATION]
> Choisir une fois pour toutes un ordre des compartiments. Dans cet ordre, quelle colonne doit être la dérivée du vecteur d’état ?

#### Solution

On rassemble les quatre fractions dans la colonne

$$X(t)=\begin{pmatrix}S(t)\\I(t)\\R(t)\\D(t)\end{pmatrix}$$

À paramètres $r,a,b$ fixés, on définit $f:\mathbb R^4\to\mathbb R^4$ par

$$f(S,I,R,D)=\begin{pmatrix}-rSI\\rSI-(a+b)I\\aI\\bI\end{pmatrix}$$

Les quatre équations sont exactement les quatre composantes de **$X'(t)=f(X(t))$**. La formule de $f$ est définie sur tout $\mathbb R^4$ ; les états représentant la population sont, eux, à composantes positives ou nulles de somme 1.

On peut contrôler les signes en suivant les transferts : le flux perdu par $S$ entre dans $I$, et les deux flux qui sortent de $I$ arrivent dans $R$ et $D$. La somme des composantes de $f$ est donc nulle.

### Q11
> [!INDICATION]
> Faire correspondre à chaque compartiment son indice Python. Le résultat doit être utilisable dans une addition vectorielle et une multiplication par un flottant.

#### Solution

Une écriture de la fonction complétée est :

```python
def f(X):
    global r, a, b
    S, I = X[0], X[1]
    c = r * S * I
    return np.array([-c, c - (a+b)*I, a*I, b*I])
```

On calcule le flux `c` une seule fois et on le reporte avec des signes opposés. Avec les paramètres du sujet, `f(X0)` a pour composantes, à l’arrondi machine près, `[-0.0475, 0.0225, 0.02, 0.005]`. Leur somme est bien nulle. Ce sont des **dérivées**, non les valeurs des fractions au pas suivant : la multiplication par `dt` est déjà faite dans la boucle d’Euler.

### Q12
> [!INDICATION]
> Dans les deux expériences, les paramètres et la durée finale changent-ils ? Revenir à la formule du pas, puis compter les appels à `f`.

#### Solution

À durée finale fixée, $\Delta t=t_{\max}/N$. Les deux calculs ne discrétisent donc pas le temps de la même manière :

| Nombre de pas | Pas en unités de temps du modèle | Nombre d’états, initial compris |
|---:|---:|---:|
| 7 | $25/7\simeq3{,}57$ | 8 |
| 250 | $25/250=0{,}1$ | 251 |

Avec le grand pas, la pente évaluée au début d’un intervalle est utilisée sur toute une durée d’environ $3{,}57$. L’erreur n’est pas seulement graphique : **les états calculés eux-mêmes** sont moins précis. Par exemple, la mise à jour des infectés s’écrit

$$I_{i+1}=I_i\bigl(1+\Delta t(rS_i-a-b)\bigr)$$

Un grand pas peut rendre le facteur entre parenthèses négatif, ce qui n’a pas de sens pour une fraction de population. Avec le petit pas, Euler suit mieux l’évolution du champ de dérivées ; les courbes restent néanmoins des approximations.

**Le calcul avec $N=250$ prend le plus de temps** : la boucle effectue un appel à `f` par pas, sur un vecteur de taille fixe.

### Q13
> [!INDICATION]
> Repérer dans les équations les occurrences de l’infection évaluées à un instant passé. Les autres occurrences doivent garder leur signification initiale.

> [!INDICATION]
> À l’entrée du passage d’indice `i`, quel état se trouve dans `XX[i]` ? Que dit l’énoncé si l’instant recherché précède zéro ?

#### Solution

Le flux de contagion utilise $S(t)$ et $I(t-\tau)$. En revanche, guérisons et décès dépendent encore de $I(t)$. La fonction complétée est :

```python
def f(X, Itau):
    global r, a, b
    S, I = X[0], X[1]
    c = r * S * Itau
    return np.array([-c, c - (a+b)*I, a*I, b*I])
```

Avant de remplacer `X`, on dispose de `XX[0]` jusqu’à `XX[i]` inclus. Comme $\tau=p\,\Delta t$, l’instant retardé a pour indice `i-p`. S’il est négatif, l’histoire imposée donne `X0[1]`. Voici la boucle avec le remplacement de la ligne 28 :

```python
for i in range(N):
    t = t + dt
    if i < p:
        Itau = X0[1]
    else:
        Itau = XX[i-p][1]
    X = X + dt * f(X, Itau)
    tt.append(t)
    XX.append(X)
```

Bien que `t` ait déjà été augmenté, **le tableau `X` utilisé à droite de l’affectation représente encore l’état à l’indice `i`**. Pour `i == p`, le retard ramène exactement à `XX[0]`.

> [!PIEGE]
> `XX[i-p]` sans test ne code pas une histoire à temps négatif : un indice négatif Python compte depuis la fin de la liste ou sort de ses bornes. Conserver aussi l’affectation `X = X + ...`, qui crée un nouveau tableau ; `X += ...` modifierait le tableau déjà référencé dans l’historique.

### Q14
> [!INDICATION]
> Dans le rectangle d’abscisse gauche $t_j$, écrire $t_i-t_j$ en nombre de pas. Adapter la lecture de l’historique de Q13 à cet indice.

> [!INDICATION]
> Séparer ce qui dépend de `i` de ce qui dépend seulement de la densité et du découpage de l’intervalle d’intégration.

#### Solution

La nouveauté est le calcul du second argument de `f`. Au lieu d’une seule valeur passée, il faut fournir une somme pondérée. En notant $I_k$ la valeur enregistrée à l’indice $k$ et en tenant compte de l’histoire constante, cette somme est

$$J_i=\sum_{j=0}^{p-1}\bigl(\Delta t\,h(j\Delta t)\bigr)I_{\max(0,i-j)}$$

Les $p$ poids sont indépendants de `i` : on peut les préparer avant la boucle. On garde les initialisations du sujet et la fonction `f` de Q13.

```python
poids = [dt * h(j * dt) for j in range(p)]

for i in range(N):
    J = 0.0
    for j in range(p):
        k = max(0, i-j)
        J += poids[j] * XX[k][1]

    X = X + dt * f(X, J)
    t = t + dt
    tt.append(t)
    XX.append(X)
```

`range(p)` s’arrête à `p-1` : la borne $\tau$ est l’extrémité **droite** du dernier rectangle, pas une abscisse gauche supplémentaire. Il y a $p$ termes à sommer par pas d’Euler, soit un travail en $\Theta(Np)$ pour ces sommes.

> [!METHODE]
> Les deux facteurs `dt` ont des rôles distincts. Celui de `poids[j]` est la largeur d’un rectangle d’intégration. Celui devant `f(X, J)` convertit une dérivée en accroissement d’état sur le pas d’Euler.

## Partie III — Modélisation dans des grilles

L’état est désormais discret et les transitions sont aléatoires. Les codes `0`, `1`, `2`, `3` désignent respectivement une case saine, infectée, rétablie et décédée. Une génération complète doit être calculée à partir d’une même grille de départ.

### Q15
> [!INDICATION]
> Compter les ajouts faits par chaque boucle et repérer à quel moment une nouvelle liste `L` est construite.

#### Solution

La boucle intérieure ajoute `n` zéros à `L`. La boucle extérieure ajoute `n` fois une telle ligne à `M`. **Le résultat est une liste de `n` listes distinctes de longueur `n`, remplies de zéros** : toutes les cases sont saines.

> [!PIEGE]
> `[[0] * n] * n` aurait le même aspect à l’affichage, mais répéterait la référence à une seule ligne. Modifier une case modifierait alors toute une colonne. Le code du sujet évite ce partage.

### Q16
> [!INDICATION]
> Une case est repérée par deux coordonnées. Quelles valeurs chacune peut-elle prendre pour que toutes les cases soient accessibles avec la même probabilité ?

#### Solution

```python
def init(n):
    G = grille(n)
    i = rd.randrange(n)
    j = rd.randrange(n)
    G[i][j] = 1
    return G
```

`randrange(n)` inclut `0` et exclut `n`. Pour une case fixée, obtenir sa ligne puis sa colonne par deux tirages indépendants a pour probabilité $1/n^2$. Une seule case change d’état.

### Q17
> [!INDICATION]
> Les codes des quatre états sont des entiers consécutifs à partir de zéro. Comment s’en servir pour choisir le compteur à incrémenter ?

#### Solution

```python
def compte(G):
    c = [0, 0, 0, 0]
    for ligne in G:
        for etat in ligne:
            c[etat] += 1
    return c
```

C’est un histogramme : après chaque case lue, `c[e]` donne le nombre de cases de code `e` déjà rencontrées. À la fin, la somme des compteurs vaut $n^2$. On parcourt la grille une seule fois, en $\Theta(n^2)$ opérations.

### Q18
> [!INDICATION]
> Dans les lignes `return` données, quelle est la dernière opération évaluée : la multiplication ou la comparaison ?

#### Solution

C’est la comparaison `== 0` qui fournit le résultat. Il s’agit donc **d’un booléen Python, de type `bool`**. Un facteur `etat - 1` s’annule exactement pour le code infecté. Le résultat signifie « au moins un voisin infecté » ; il ne donne pas le nombre de ces voisins.

### Q19
> [!INDICATION]
> Quand on atteint la ligne 12, les coins ont déjà été traités. Dessiner les lignes de la grille qui contiennent encore des voisins de la case étudiée.

> [!INDICATION]
> Pour la dernière branche, parcourir mentalement le carré de trois lignes et trois colonnes centré en `(i, j)`. Ne pas inclure la case centrale.

#### Solution

Chercher `1` dans une collection de codes revient à tester si le produit des codes diminués de 1 est nul.

**Ligne 12.** Sur le bord supérieur hors coins, on a deux voisins sur la même ligne et trois en dessous :

```python
        return 1 in (G[0][j-1], G[0][j+1],
                     G[1][j-1], G[1][j], G[1][j+1])
```

**Ligne 20.** À l’intérieur, il y a trois voisins au-dessus, deux sur la ligne courante et trois en dessous :

```python
        return 1 in (G[i-1][j-1], G[i-1][j], G[i-1][j+1],
                     G[i][j-1],               G[i][j+1],
                     G[i+1][j-1], G[i+1][j], G[i+1][j+1])
```

**Cas limite.** Le premier coin du code fourni accède à une ligne et à une colonne d’indice 1. Pour respecter le domaine annoncé, qui comprend `n = 1`, insérer juste après `n = len(G)` :

```python
    if n == 1:
        return False
```

> [!METHODE]
> Pour écrire une version sans séparation en coins et bords, on pourrait aussi borner les indices des lignes et colonnes voisines entre `0` et `n-1`, puis ignorer `(i, j)`. Il ne faut pas laisser l’indice `-1` désigner par inadvertance le bord opposé.

### Q20
> [!INDICATION]
> Si la première case visitée change d’état, ce changement doit-il influencer une case visitée plus tard dans le même parcours ?

> [!INDICATION]
> Pour chaque état initial, identifier les états d’arrivée possibles. Une case saine exposée par plusieurs voisins nécessite-t-elle plusieurs essais ?

#### Solution

On crée une grille `H` entièrement saine. Pour une case infectée, un tirage décide entre décès et rétablissement. Pour une case saine, le test d’exposition décide s’il faut faire **un** tirage de contagion, quel que soit le nombre de voisins infectés. Les deux états définitifs sont simplement recopiés.

```python
def suivant(G, p1, p2):
    n = len(G)
    H = grille(n)
    for i in range(n):
        for j in range(n):
            e = G[i][j]
            if e == 1:
                H[i][j] = 3 if rd.random() < p1 else 2
            elif e == 0:
                if est_exposee(G, i, j) and rd.random() < p2:
                    H[i][j] = 1
            else:
                H[i][j] = e
    return H
```

Le test `rd.random() < p` joue le rôle du tirage de Bernoulli. La borne stricte convient aussi aux extrêmes : pour `p = 0`, le test est toujours faux ; pour `p = 1`, il est toujours vrai, puisque `random()` ne renvoie pas `1`.

> [!PIEGE]
> Écrire les résultats dans `G` au fil du parcours autoriserait une case tout juste infectée à contaminer immédiatement une autre case. À l’inverse, un voisin déjà traité pourrait ne plus apparaître infecté alors qu’il l’était au début du pas. Lire exclusivement dans `G` et écrire dans `H` évite les deux erreurs.

### Q21
> [!INDICATION]
> Chercher une condition d’arrêt qui se lit dans la liste des quatre effectifs. Pour justifier la terminaison, suivre les cases qui entrent dans un état définitif.

#### Solution

Tant qu’il reste un infecté, cette case au moins va changer d’état. En l’absence d’infecté, aucune case saine n’est exposée et tous les autres états sont définitifs. Le critère d’arrêt est donc exact :

```python
def simulation(n, p1, p2):
    G = init(n)
    effectifs = compte(G)
    while effectifs[1] > 0:
        G = suivant(G, p1, p2)
        effectifs = compte(G)
    return [k / (n*n) for k in effectifs]
```

Le nombre de cases rétablies ou décédées augmente d’au moins une unité à chaque passage, car chaque infecté de l’ancienne grille rejoint l’un de ces deux états et n’en ressort plus. Ce nombre étant au plus $n^2$, la boucle termine, quels que soient les tirages. La division finale par le **nombre de cases**, et non par le nombre de lignes, transforme les effectifs en proportions.

### Q22
> [!INDICATION]
> Dans le modèle sans vaccination, quels états finaux sont accessibles à une case qui a été infectée ? Une telle case peut-elle se confondre avec une case restée saine ?

#### Solution

La boucle de Q21 s’arrête lorsque l’effectif infecté est nul, donc **$x_1=0$**. Chaque case est dans un et un seul état, et le dénominateur de chaque proportion est le même. Ainsi,

$$\boxed{x_0+x_1+x_2+x_3=1}$$

Les cases finales de code `0` n’ont jamais été infectées. Toutes les autres l’ont été, y compris la case infectée dès l’initialisation. Par complément,

$$\boxed{x_{\mathrm{atteinte}}=1-x_0}$$

On peut également additionner **$x_2+x_3$** puisque les cases atteintes ont toutes quitté l’état infecté à l’arrêt. Ce raisonnement utilise l’initialisation **sans vaccination** : en Q24–Q25, une case pourra avoir le code `2` sans avoir jamais été infectée.

### Q23
> [!INDICATION]
> Transformer la définition « plus de la moitié » en une question à réponse vraie ou fausse pour chaque indice. Que garantit la croissance des données sur la succession de ces réponses ?

> [!INDICATION]
> Choisir deux bornes de statuts différents et tester l’indice du milieu. À quelle distance entre les indices ne reste-t-il plus aucune mesure à examiner ?

#### Solution

On cherche la séparation entre les indices pour lesquels `Lxa[k] <= 0.5` et ceux pour lesquels `Lxa[k] > 0.5`. Dans le cas usuel où les deux groupes existent, on conserve une borne gauche dans le premier groupe et une borne droite dans le second. Le traitement des extrémités permet aussi de distinguer un dépassement dès l’origine de l’absence de dépassement.

```python
def seuil(Lp2, Lxa):
    g = 0
    d = len(Lp2) - 1

    if Lxa[g] > 0.5:
        return [Lp2[g], Lp2[g]]
    if Lxa[d] <= 0.5:
        raise ValueError("Seuil non franchi")

    while d - g > 1:
        m = (g + d) // 2
        if Lxa[m] > 0.5:
            d = m
        else:
            g = m

    return [Lp2[g], Lp2[d]]
```

Si le milieu dépasse la moitié, on peut le prendre pour nouvelle borne droite ; sinon, on peut le prendre pour borne gauche. L’intervalle d’indices diminue à chaque tour sans perdre l’encadrement. Lorsque `d == g + 1`, **les deux probabilités renvoyées sont consécutives dans les mesures** : il n’y a pas de donnée intermédiaire permettant de resserrer l’intervalle. Pour $m$ mesures, le nombre de tests est en $O(\log m)$.

> [!PIEGE]
> Une valeur exactement égale à `0.5` n’est pas un dépassement. S’il existe un plateau à `0.5`, il faut continuer vers sa droite. Prendre la moyenne des deux probabilités finales donnerait une estimation, pas un encadrement plus précis justifié par les données.

### Q24
> [!INDICATION]
> Imaginer que le hasard désigne deux fois la même position, ou qu’il désigne la position choisie dans `init`. Que compterait alors `k` en l’absence du test ?

#### Solution

**Il ne faut pas supprimer le test.** Si une case déjà vaccinée était tirée de nouveau, `k` augmenterait sans qu’une case supplémentaire ait été vaccinée. Si la case infectée était tirée, elle serait écrasée par le code `2`. Le test `G[i][j] == 0` garantit donc à la fois la conservation de l’infecté initial et le comptage de vaccinations **distinctes**.

Il y a une condition de faisabilité : seules $n^2-1$ cases sont initialement saines. Si `nvac` dépasse ce nombre, la boucle ne peut pas atteindre son objectif ; c’est notamment le cas pour `q = 1`.

### Q25
> [!INDICATION]
> Faire le bilan des états juste après `init`, puis déterminer combien de zéros sont effectivement changés en `2`. Distinguer les effectifs de leurs positions.

#### Solution

`init(5)` construit 25 cases, dont une infectée et 24 saines. Le nombre de vaccinations demandées est `int(0.2 * 5**2)`, soit 5. Chacune transforme un zéro distinct en `2`, sans déplacer l’infecté. Le bilan est :

| Code | État | Effectif |
|---:|---|---:|
| 0 | Sain | 19 |
| 1 | Infecté | 1 |
| 2 | Immunisé par vaccination | 5 |
| 3 | Décédé | 0 |

**La fonction renvoie la grille**, c’est-à-dire cinq listes de cinq entiers avec ces effectifs et des positions aléatoires. `[19, 1, 5, 0]` serait le résultat de `compte` appliqué à cette grille, et non le résultat direct de `init_vac`.

## Bilan

- **Tri et données.** Pour un tri, suivre la valeur sauvegardée et le préfixe déjà ordonné. Pour une base, identifier ce que représente une ligne avant de proposer une clé ou une jointure : ici, le pays ne suffit pas sans l’année.
- **Calcul dans le temps.** Écrire au brouillon « avant la mise à jour, `X` représente l’indice `i` ». Cela fixe l’indice à consulter en cas de retard et l’instant auquel calculer l’intégrale. La conservation de la somme des fractions permet ensuite de contrôler les signes.
- **Automate.** Séparer les lectures et les écritures entre deux générations. Pour justifier l’arrêt, suivre les états définitifs plutôt que le nombre courant d’infectés, qui n’est pas nécessairement décroissant.
- **Dichotomie.** Formuler le prédicat exact, décider de quel côté ranger l’égalité, puis arrêter sur deux indices consécutifs. Ces réflexes se réutilisent pour toute recherche de premier dépassement dans des mesures ordonnées.
