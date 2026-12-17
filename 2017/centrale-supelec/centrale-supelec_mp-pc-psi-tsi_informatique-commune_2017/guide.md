# Centrale-Supélec MP-PC-PSI-TSI — Informatique commune 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Le robot reçoit des points d’intérêt, ou PI, et doit tous les visiter. Le terrain étant horizontal, homogène et sans obstacle, minimiser l’énergie revient à minimiser une somme de distances euclidiennes. Le **départ est fixé**, mais rien n’impose de revenir au départ : cette distinction intervient aussi bien dans le code que dans les calculs de longueur.

| Partie | Travail demandé | Notion à maîtriser |
|---|---|---|
| I — Données de l’exploration, Q1 à Q10 | Générer des PI, traiter une image, interroger la base embarquée | Indices de tableaux ; signification d’une ligne avant et après jointure |
| II — Première approche, Q11 à Q17 | Évaluer un chemin et construire un parcours glouton | Permutations, complexité, contre-exemple |
| III — Algorithme génétique, Q18 à Q26 | Faire évoluer une population de chemins | Modification en place, listes partagées, cohérence entre un chemin et sa note |

**Organisation possible des 3 heures, calculatrice autorisée :** 55 minutes pour I, 45 pour II, 60 pour III, et 20 minutes réparties entre lecture et vérification. L’histogramme, les deux premières requêtes SQL, le dénombrement des chemins et la mutation par échange sont abordables indépendamment. Les deux questions où il est particulièrement utile de travailler au brouillon sont I.C.5, pour éviter de compter deux fois une utilisation, et III.E.1, pour suivre l’état de la population.

Les repères Q1 à Q26 distinguent les deux demandes de I.A.1. Pour le code, `position_robot()` est fournie et les importations communes sont :

```python
import math
import numpy as np
import random
```

## Partie I — Création d’une exploration et gestion des points d’intérêt

Un même point a plusieurs représentations : une paire de coordonnées dans une image, une ligne dans le tableau des PI et une ligne identifiée par une clé dans la base. Il faut choisir la représentation adaptée à l’opération demandée.

**I.A – Génération d’une exploration d’essai**

### Q1

*I.A.1) a) — Choix de points au hasard.*

> [!INDICATION]
> Tirer séparément les deux coordonnées est facile. Quelle propriété supplémentaire faut-il garantir entre deux lignes du résultat ?

> [!INDICATION]
> Chercher une numérotation des cases du carré. Si l’on sait passer d’une case à son numéro et revenir à ses coordonnées, on peut faire le tirage sur des entiers.

#### Solution

Prenons la convention géométrique du carré fermé : les coordonnées extrêmes sont 0 et `cmax`. Posons $b=\mathrm{cmax}+1$. À la case $(x,y)$, on associe le numéro $k=bx+y$. Puisque $y$ est compris entre 0 et $b-1$, la division euclidienne de $k$ par $b$ restitue $x$ comme quotient et $y$ comme reste.

```python
def générer_PI(n: int, cmax: int) -> np.ndarray:
    b = cmax + 1
    if cmax < 0 or not (0 <= n <= b*b):
        raise ValueError("Dimensions incompatibles")
    PI = np.empty((n, 2), dtype=int)
    for i, k in enumerate(random.sample(range(b*b), n)):
        PI[i] = divmod(k, b)
    return PI
```

`random.sample` tire sans remise : deux numéros tirés ne peuvent être égaux. La bijection assure donc à la fois l’absence de doublons et l’uniformité du tirage des points. Même si presque toutes les cases sont demandées, il n’y a pas à rejeter de propositions déjà rencontrées dans notre code.

> [!METHODE]
> Lorsqu’un problème porte sur des couples d’entiers dans une grille rectangulaire, le quotient et le reste permettent de remplacer deux indices par un seul sans perdre d’information.

### Q2

*I.A.1) b) — Contraintes sur les arguments.*

> [!INDICATION]
> Compter les valeurs possibles sur un seul axe en tenant compte des deux extrémités, puis examiner le cas où l’on demande toutes les cases.

#### Solution

`n` est un effectif entier positif ou nul ; `cmax` est ici une largeur entière positive ou nulle en millimètres. Avec les deux bords inclus, il y a `cmax + 1` choix pour chaque coordonnée. La capacité de la grille impose :

$$\boxed{0\leq n\leq(\mathrm{cmax}+1)^2}$$

Cette condition et $\mathrm{cmax}\geq 0$ sont suffisantes : la méthode de Q1 peut même tirer toutes les cases. Par exemple, une largeur géométrique nulle laisse un seul point possible, l’origine. Pour `n = 0`, la fonction renvoie un tableau entier de forme `(0, 2)`.

**Autre convention de discrétisation :** si `cmax` compte les positions plutôt que la distance entre les bords, les indices appartiennent à `range(cmax)`. On prend alors `b = cmax` et la capacité est $\mathrm{cmax}^2$. C’est la cohérence entre convention, tirage et borne qui importe.

### Q3

*I.A.2) — Calcul des distances.*

> [!INDICATION]
> Quelle ligne pourrait-on ajouter, dans un tableau auxiliaire, pour ne pas avoir à écrire une formule spéciale pour la distance au robot ?

> [!INDICATION]
> Avant de remplir toute la matrice, repérer les valeurs connues sur sa diagonale et le lien entre deux cases symétriques.

#### Solution

On forme un tableau de $n+1$ positions dont la dernière est le départ du robot. On ne demande cette position qu’une fois : toutes les distances se rapportent ainsi au même point de départ. Pour deux positions $i$ et $j$, la distance en millimètres est

$$d_{ij}=\sqrt{(x_i-x_j)^2+(y_i-y_j)^2}.$$

```python
def calculer_distances(PI: np.ndarray) -> np.ndarray:
    n = len(PI)
    points = np.empty((n + 1, 2), dtype=float)
    points[:n] = PI
    points[n] = position_robot()
    d = np.zeros((n + 1, n + 1), dtype=float)
    for i in range(1, n + 1):
        x, y = points[i]
        for j in range(i):
            dx = x - points[j, 0]
            dy = y - points[j, 1]
            d[i, j] = d[j, i] = math.sqrt(dx*dx + dy*dy)
    return d
```

Le tableau initialisé à zéro contient déjà la bonne diagonale. Chaque paire d’indices différents est traitée une seule fois et remplit deux cases. Le tableau de travail en flottants évite notamment d’effectuer les carrés dans un type entier NumPy de petite capacité.

> [!PIEGE]
> Il y a $n+1$ indices dans `d`, mais seulement $n$ indices à placer dans un chemin. Le dernier indice de `d` est un départ, pas un PI supplémentaire à visiter.

**I.B – Traitement d’image**

### Q4

*I.B.1) — Analyse d’une image.*

> [!INDICATION]
> Suivre un pixel d’intensité minimale, puis un pixel dont l’intensité dépasse le minimum de deux unités. Quelle case change lorsque le même niveau se présente à nouveau ?

#### Solution

`photo.flat` parcourt tous les pixels, sans tenir compte de leur position. Si `n` est le minimum et `b` le maximum, `p - n` est compris entre 0 et `b - n`. L’incrément ajoute une occurrence au compteur de l’intensité `p`.

Le résultat est **un histogramme à origine décalée**. C’est un vecteur d’entiers `np.int64` de taille `b - n + 1` ; la case `h[k]` compte les pixels d’intensité `n + k`. Par exemple, des pixels de niveaux 5, 7 et 5 produiraient `[2, 0, 1]` : le zéro central représente le niveau 6, pas le niveau 1. La somme des compteurs est égale au nombre de pixels. Les coordonnées des pixels ne sont pas conservées.

**Précaution d’implémentation :** la photo doit être non vide pour que le minimum et le maximum soient définis. Dans une implantation destinée à des images codées sur un octet, on peut fixer `n = int(photo.min())` et `b = int(photo.max())` pour que le calcul de `b - n + 1` ne déborde pas dans le type du pixel, notamment si les 256 niveaux sont couverts.

### Q5

*I.B.2) — Sélection de points d’intérêts.*

> [!INDICATION]
> Cette fois, faut-il mémoriser la valeur du pixel retenu ou les indices auxquels cette valeur a été lue ? Prévoir aussi la forme du résultat lorsqu’aucun pixel ne convient.

#### Solution

On peut parcourir explicitement la photo. Selon la convention du sujet, l’abscisse `x` est le **premier** indice et l’ordonnée `y` le second.

```python
def sélectionner_PI(photo: np.ndarray, imin: int, imax: int) -> np.ndarray:
    points = []
    nx, ny = photo.shape
    for x in range(nx):
        for y in range(ny):
            if imin <= photo[x, y] <= imax:
                points.append((x, y))
    return np.array(points, dtype=int).reshape((-1, 2))
```

Le remodelage impose deux colonnes, y compris pour une sélection vide. La condition inclut `imin` et `imax`. Une écriture NumPy équivalente est :

```python
    return np.argwhere((photo >= imin) & (photo <= imax))
```

`np.argwhere` donne une ligne d’indices par case vraie du masque. À l’inverse, `photo[masque]` donnerait les **intensités**, et non les coordonnées demandées.

**I.C – Base de données**

### Q6

*I.C.1) — Numéro de l’exploration en cours.*

> [!INDICATION]
> Une exploration chargée dans la base, mais qui n’a pas commencé, est-elle distinguée d’une exploration en cours par sa seule date de fin ?

#### Solution

La date de début doit être renseignée ; la date de fin doit être absente. Ces deux conditions portent sur la même ligne de `EXPLO`.

```sql
SELECT EX_NUM
FROM EXPLO
WHERE EX_DEB IS NOT NULL AND EX_FIN IS NULL;
```

Si rien n’est en cours, aucune ligne ne satisfait le filtre : il n’y a pas besoin de fabriquer un numéro spécial.

> [!PIEGE]
> `NULL` marque l’absence de valeur. On la teste par `IS NULL` ou `IS NOT NULL`, et non par `= NULL`.

### Q7

*I.C.2) — Points d’une exploration connue.*

> [!INDICATION]
> Identifier la table qui contient à la fois les coordonnées, le numéro du PI et celui de son exploration. Une jointure est-elle nécessaire ?

#### Solution

La table `PI` suffit. Son identifiant est **composé** : un même `PI_NUM` peut réapparaître dans une autre exploration. On sélectionne d’abord l’exploration à l’aide du paramètre `:numero`.

```sql
SELECT PI_NUM, PI_X, PI_Y
FROM PI
WHERE EX_NUM = :numero
ORDER BY PI_NUM;
```

`ORDER BY` présente les lignes par numéro de PI ; il ne prétend pas reconstituer l’ordre des visites. Les coordonnées sont celles de la base, en millimètres.

### Q8

*I.C.3) — Surface de chaque zone déjà explorée.*

> [!INDICATION]
> Projeter le plus petit rectangle sur chacun des axes. De quelles valeurs extrêmes de la table dépend chaque projection ?

> [!INDICATION]
> À quelle échelle faut-il former les groupes SQL ? Vérifier ensuite l’unité d’un côté avant de multiplier les deux côtés.

#### Solution

On entend par « déjà explorée » une exploration **terminée**. Pour ses PI, le côté horizontal s’étend de l’abscisse minimale à l’abscisse maximale. Le côté vertical se détermine de la même façon. L’aire en mètres carrés est donc

$$S=\frac{x_{\max}-x_{\min}}{1000}\times\frac{y_{\max}-y_{\min}}{1000}.$$

```sql
SELECT e.EX_NUM,
       ((MAX(p.PI_X) - MIN(p.PI_X)) / 1000.0)
       * ((MAX(p.PI_Y) - MIN(p.PI_Y)) / 1000.0) AS surface_m2
FROM EXPLO AS e
LEFT JOIN PI AS p ON p.EX_NUM = e.EX_NUM
WHERE e.EX_FIN IS NOT NULL
GROUP BY e.EX_NUM;
```

Le filtre sur `EXPLO` exclut les missions futures ou en cours. `GROUP BY` empêche de mélanger les extrêmes d’explorations différentes. La division par `1000.0` évite une division entière ; convertir les côtés avant le produit évite aussi un grand produit entier en millimètres carrés. Si la zone n’a qu’un seul PI, ses deux côtés sont nuls. S’il n’y a aucun PI, les extrêmes et l’aire sont `NULL`.

> [!PIEGE]
> Pour compter des positions entières entre deux bornes incluses, on ajoute 1 à leur différence. Pour mesurer la **longueur géométrique** entre les mêmes bornes, on ne l’ajoute pas.

### Q9

*I.C.4) — Limite de stockage d’une zone.*

> [!INDICATION]
> La base stocke-t-elle directement la surface ? Chercher plutôt la colonne dont la capacité limite l’écart entre les deux extrémités d’un côté.

#### Solution

Soit $M$ la plus grande coordonnée représentable en millimètres. Une coordonnée ne descend pas sous 0, donc aucun côté ne dépasse $M$ millimètres. La borne est atteignable : placer deux PI aux coins $(0,0)$ et $(M,M)$ suffit pour que le rectangle englobant soit le carré entier. On obtient

$$\boxed{S_{\max}=\left(\frac{M}{1000}\right)^2\,\mathrm{m}^2}.$$

`integer` est indiqué sans nombre de bits ni moteur de base de données. **Il n’y a donc pas de valeur numérique unique déductible du schéma.** Sous l’hypothèse courante d’un entier signé sur 32 bits, la plus grande valeur positive est $2^{31}-1$. Le côté maximal est alors d’environ $2{,}147\times10^6$ m et l’aire d’environ $4{,}61\times10^{12}\,\mathrm{m}^2$.

### Q10

*I.C.5) — Nombre et durée des utilisations de chaque instrument.*

> [!INDICATION]
> Partir d’une analyse prévue pour un PI. Dans quelle table trouve-t-on la liste des instruments qu’elle mobilise ? Que représentera une ligne après cette jointure ?

> [!INDICATION]
> Un instrument embarqué peut ne servir à rien pendant cette exploration. Partir de la liste des instruments pour que celui-ci ne disparaisse pas du résultat.

#### Solution

La jointure de `ANALY` avec `INTYP` sur le **type d’analyse** donne une ligne par utilisation prévue d’un instrument. Si la même analyse est demandée à trois PI, un instrument associé à cette analyse aura bien trois utilisations, et non une. La durée de chacune est `IT_DUR`, en jours martiens.

On part des couples (exploration en cours, instrument embarqué). On rattache à ces couples les utilisations lorsqu’elles existent, puis on regroupe.

```sql
SELECT e.EX_NUM, i.IN_NUM, i.IN_NOM,
       COUNT(u.IN_NUM) AS nb_utilisations,
       COALESCE(SUM(u.IT_DUR), 0.0) AS duree_jours
FROM EXPLO AS e
CROSS JOIN INSTR AS i
LEFT JOIN (
    SELECT a.EX_NUM, a.PI_NUM, a.TY_NUM, t.IN_NUM, t.IT_DUR
    FROM ANALY AS a
    JOIN INTYP AS t ON t.TY_NUM = a.TY_NUM
) AS u ON u.EX_NUM = e.EX_NUM AND u.IN_NUM = i.IN_NUM
WHERE e.EX_DEB IS NOT NULL AND e.EX_FIN IS NULL
GROUP BY e.EX_NUM, i.IN_NUM, i.IN_NOM;
```

Pour un instrument sans utilisation, la jointure externe fournit une ligne où `u.IN_NUM` est `NULL`. `COUNT(u.IN_NUM)` vaut alors zéro, alors que `COUNT(*)` vaudrait un. `COALESCE` remplace la somme absente par zéro. S’il n’y a pas d’exploration en cours, la requête ne renvoie aucune ligne.

> [!METHODE]
> Avant un `COUNT` ou un `SUM`, dire en une phrase ce que représente **une ligne à agréger**. Ici, ce n’est ni un type d’analyse distinct, ni un instrument distinct, mais un instrument mobilisé pour une analyse à un PI donné. On ne filtre pas sur `AN_DAT` : même les analyses déjà réalisées font partie du programme total.

## Partie II — Planification d’une exploration : première approche

Un chemin complet est une permutation des indices des PI. Une fois les distances calculées, les algorithmes n’ont plus besoin des coordonnées : ils consultent des cases de `d`.

**II.A – Quelques fonctions utilitaires**

### Q11

*II.A.1) — Longueur d’un chemin.*

> [!INDICATION]
> Pour une liste ne contenant qu’un seul PI, quelle distance doit-on renvoyer ? Choisir l’indice initial qui fait fonctionner la même boucle pour un PI et pour plusieurs.

#### Solution

On conserve l’indice du point d’où l’on part pour le prochain déplacement. Au début, c’est celui du robot ; ensuite, c’est le dernier PI lu. À chaque tour on ajoute exactement la distance **du précédent au nouveau**.

```python
def longueur_chemin(chemin: list, d: np.ndarray) -> float:
    précédent = len(d) - 1
    total = 0.0
    for j in chemin:
        total += d[précédent, j]
        précédent = j
    return float(total)
```

Pour `[a, b]`, la somme est `d[n, a] + d[a, b]`. Cela vérifie les deux extrémités : la première liaison part bien du robot et il n’y a pas de terme `d[b, n]` à la fin. Pour `[]`, la boucle ne s’exécute pas et la distance vaut zéro.

### Q12

*II.A.2) — Normalisation d’un chemin.*

> [!INDICATION]
> La partie conservée et la partie ajoutée sont-elles rangées selon le même ordre ? Envisager deux parcours distincts.

> [!INDICATION]
> Les indices valides appartiennent à un intervalle connu. Quelle information booléenne pourrait-on mémoriser à l’indice `j` ?

#### Solution

Au premier passage, on lit les éléments **dans l’ordre du chemin d’entrée**. `vu[j]` indique si l’indice valide `j` a déjà été recopié. Au second passage, on parcourt **dans l’ordre des numéros** tous les indices valides ; il reste seulement à ajouter ceux qui n’ont pas été vus.

```python
def normaliser_chemin(chemin: list, n: int) -> list:
    vu = [False] * n
    résultat = []
    for j in chemin:
        if 0 <= j < n and not vu[j]:
            résultat.append(j)
            vu[j] = True
    for j in range(n):
        if not vu[j]:
            résultat.append(j)
    return résultat
```

Par exemple, pour `n = 5`, l’entrée `[3, 8, 1, 3, -1]` donne d’abord `[3, 1]`, puis `[3, 1, 0, 2, 4]`. Le premier passage préserve les premières occurrences et le second n’ajoute que leur complément. Le temps est linéaire en `len(chemin) + n`.

> [!PIEGE]
> Tester les bornes **avant** de consulter `vu[j]`. Un grand indice déclencherait une exception ; un indice négatif pourrait, plus discrètement, désigner une case à partir de la fin de la liste.

**II.B – Force brute**

### Q13

*II.B.1) — Nombre de chemins.*

> [!INDICATION]
> Fixer successivement le premier, puis le deuxième PI. Après chaque choix, combien de candidats reste-t-il pour la position suivante ?

#### Solution

Il y a $n$ possibilités pour la première position du chemin ; pour chacune d’elles, $n-1$ pour la suivante. On continue jusqu’à épuiser les PI. Le principe multiplicatif donne :

$$\boxed{N(n)=n!}$$

On ne permute pas le départ du robot avec les PI. On ne divise pas non plus par deux : un ordre et son ordre inverse sont deux listes différentes et, depuis un départ imposé, ils n’ont même pas nécessairement la même longueur.

### Q14

*II.B.2) — Faisabilité pour 20 PI.*

> [!INDICATION]
> Donner un ordre de grandeur concret. Même en supposant un débit de calcul très favorable, combien de temps faudrait-il pour examiner tous les candidats ?

#### Solution

Chaque évaluation directe additionne $n$ distances. Évaluer toutes les permutations coûte donc $\Theta(n\,n!)$ opérations avec cette méthode. Or, pour 20 PI, le nombre de candidats à lui seul est :

$$20!=2\,432\,902\,008\,176\,640\,000.$$

Supposons, seulement pour établir une échelle, que l’on sache évaluer $10^9$ chemins complets par seconde. Le temps nécessaire serait alors d’environ $2{,}43\times10^9$ secondes, soit **77 années terrestres**. **La force brute n’est pas praticable** pour la planification demandée. Cette conclusion ne suppose pas de connaître la cadence réelle du calculateur du robot.

**II.C – Algorithme du plus proche voisin**

### Q15

*II.C.1) — Construction du chemin.*

> [!INDICATION]
> Deux informations évoluent à chaque étape : la position depuis laquelle comparer les distances et l’ensemble des PI qui restent disponibles.

> [!INDICATION]
> Comment initialiser une recherche de minimum sans supposer que l’indice 0 est encore disponible ? Prévoir le cas de deux distances égales.

#### Solution

On part de l’indice `n`. À chaque étape, `meilleur` mémorise le PI non visité le plus proche parmi les indices examinés jusque-là. Sa valeur `None` signifie qu’aucun candidat n’a encore été rencontré dans ce parcours.

```python
def plus_proche_voisin(d: np.ndarray) -> list:
    n = len(d) - 1
    visité = [False] * n
    courant = n
    chemin = []
    for _ in range(n):
        meilleur = None
        for j in range(n):
            if not visité[j]:
                if meilleur is None or d[courant, j] < d[courant, meilleur]:
                    meilleur = j
        chemin.append(meilleur)
        visité[meilleur] = True
        courant = meilleur
    return chemin
```

Avant le tour de numéro $k$, compté à partir de zéro, exactement $k$ PI sont marqués. Si le tour a lieu, il reste donc au moins un candidat : `meilleur` n’est plus `None` à la fin de la boucle intérieure. Le test strict conserve le premier indice rencontré en cas d’égalité. Après $n$ tours, le chemin est une permutation complète. Pour $n=0$, il est vide.

> [!PIEGE]
> Prendre le minimum d’une ligne entière de `d` ne convient pas : on risquerait notamment de choisir la distance nulle du point courant à lui-même. Il faut limiter les **candidats**, et non éliminer toutes les distances nulles, car le départ pourrait coïncider avec un PI.

### Q16

*II.C.2) — Complexité temporelle de l’ensemble.*

> [!INDICATION]
> Compter séparément les paires utilisées pour la matrice et les indices examinés pendant les choix successifs. Tenir compte du coût du test de visite dans le code effectivement écrit.

#### Solution

`calculer_distances` initialise une matrice carrée de côté $n+1$ et traite une fois chaque paire non ordonnée d’indices. Le nombre de calculs de distance est donc $n(n+1)/2$. Cette phase est quadratique.

`plus_proche_voisin` effectue $n$ étapes. Même quand il reste peu de candidats, notre boucle examine les $n$ drapeaux `visité[j]`. Chaque consultation de drapeau ou de distance prend un temps constant. Le temps de cette seconde phase est également quadratique.

Les phases sont **successives**, pas imbriquées l’une dans l’autre :

$$\boxed{T(n)=\Theta(n^2)}$$

La matrice occupe aussi une mémoire en $\Theta(n^2)$ ; la liste de visite et le chemin n’ajoutent qu’un espace linéaire.

> [!METHODE]
> Une boucle sur $n$ candidats n’a un coût linéaire que si son corps est de coût constant. Remplacer `not visité[j]` par `j not in chemin`, avec `chemin` de type liste, introduirait une recherche linéaire supplémentaire.

### Q17

*II.C.3) — Contre-exemple à l’optimalité.*

> [!INDICATION]
> Sur la droite des trois PI, essayer de faire choisir d’abord le point intérieur. Ce choix tient-il compte du coût du trajet qui restera entre les deux extrémités ?

> [!INDICATION]
> Placer le départ entre le point intérieur et l’extrémité la plus éloignée de celui-ci. Comparer le trajet glouton à celui qui visite d’abord cette extrémité, sans utiliser d’égalité de distances.

#### Solution

Notons $A=(0,0)$, $B=(0,3000)$ et $C=(0,7000)$. Choisissons $R=(0,4000)$. Depuis $R$, les distances à $A$, $B$ et $C$ sont respectivement 4000, 1000 et 3000 mm. Le premier choix est donc $B$. De $B$, le robot se dirige vers $A$, plus proche que $C$, puis il doit rejoindre $C$.

| Ordre des visites | Calcul de longueur en mm |
|---|---:|
| $R,B,A,C$ | $1000+3000+7000=11000$ |
| $R,C,B,A$ | $3000+4000+3000=10000$ |

Le second chemin suffit à réfuter l’optimalité du premier. On peut même vérifier qu’il est optimal pour ce départ : il faut atteindre une première extrémité, ce qui coûte au moins 3000 mm, puis aller jusqu’à l’autre, ce qui coûte au moins 7000 mm. Le chemin $R,C,B,A$ atteint cette borne. Les visites sont ici les arrêts aux PI dans l’ordre de la liste.

> [!METHODE]
> Pour réfuter une garantie d’optimalité, il suffit d’exhiber **un** chemin strictement meilleur que celui de l’algorithme. Il n’est pas nécessaire de classer toutes les permutations.

## Partie III — Deuxième approche : algorithme génétique

Deux propriétés doivent rester vraies : chaque chemin est une permutation valide, et la note d’un individu correspond à **son chemin actuel**. Les fonctions de cette partie se comprennent en demandant laquelle de ces deux propriétés une opération risque de détruire.

**III.A – Initialisation et évaluation**

### Q18

*III.A — Création des individus.*

> [!INDICATION]
> Distinguer deux contraintes : les PI ne doivent pas se répéter à l’intérieur d’un chemin, mais deux individus ont-ils l’interdiction de représenter le même chemin ?

> [!INDICATION]
> Réutiliser la fonction qui évalue un trajet depuis le robot. Cette évaluation sera également nécessaire après une mutation ou une naissance.

#### Solution

La matrice a `len(d) - 1` PI. Un tirage sans remise de **tous** leurs indices donne une permutation. On recommence le tirage pour chaque individu ; deux résultats identiques sont autorisés, mais les listes sont des objets distincts. On regroupe la construction du couple dans une petite fonction.

```python
def individu(c: list, d: np.ndarray) -> tuple:
    L = longueur_chemin(c, d)
    return (L, c)

def créer_population(m: int, d: np.ndarray) -> list:
    n = len(d) - 1
    p = []
    for _ in range(m):
        c = random.sample(range(n), n)
        p.append(individu(c, d))
    return p
```

**Quelle précision conserver ?** Même si les coordonnées sont entières en millimètres, une diagonale peut mesurer $\sqrt{2}$ mm. Le mot « entier » de III.A et la longueur flottante demandée en II.A.1 et III.E.1 ne coïncident donc pas en général. Le choix ci-dessus est de comparer les longueurs **sans arrondi entier**.

Pour employer une note entière, une convention possible est l’arrondi au millimètre : écrire `return (round(L), c)` dans `individu`. Cela fournit bien des couples `(entier, chemin)` pour toute la partie. La sélection porte alors sur ces notes ; deux longueurs différentes peuvent devenir indiscernables. En Q24, on indique comment restituer la longueur non arrondie du meilleur chemin final.

**III.B – Sélection**

### Q19

*III.B — Réduction de la population.*

> [!INDICATION]
> De quel côté d’une liste triée par note croissante se trouvent les individus à conserver ? L’appelant doit observer le changement sans récupérer une valeur de retour.

#### Solution

On trie la liste en place par sa première composante. Les meilleurs individus forment alors un préfixe qu’on laisse en place en supprimant le suffixe.

```python
def réduire(p: list) -> None:
    p.sort(key=lambda ind: ind[0])
    del p[(len(p) + 1) // 2:]
```

Pour un effectif pair, la moitié est exacte. Pour un effectif impair, il faut annoncer une convention : ici on conserve la moitié arrondie au supérieur, ce qui conserve notamment un parent si la population n’en compte qu’un. Q24 tient compte de cette convention. En cas d’égalité sur la note, il n’est pas nécessaire de comparer les chemins.

> [!PIEGE]
> `p = sorted(p)[:k]` ne réduit pas la liste de l’appelant : cette instruction affecte un nouvel objet au nom local `p`. Une suppression de tranche par `del` modifie bien l’objet reçu.

**III.C – Mutation**

### Q20

*III.C.1) — Mutation d’un chemin.*

> [!INDICATION]
> Une mutation doit conserver toutes les valeurs du chemin. Tirer des positions, en vérifiant qu’il est possible d’en choisir deux différentes.

#### Solution

On effectue une **transposition**, et non un renversement de tout le segment qui sépare les deux indices. Un tirage sans remise évite de tirer deux fois la même position.

```python
def muter_chemin(c: list) -> None:
    if len(c) >= 2:
        i, j = random.sample(range(len(c)), 2)
        c[i], c[j] = c[j], c[i]
```

L’affectation simultanée évite d’écraser l’une des anciennes valeurs avant de l’avoir copiée. Pour un chemin vide ou réduit à un seul PI, aucune transposition n’est possible : le chemin reste inchangé.

### Q21

*III.C.2) — Mutation d’une population.*

> [!INDICATION]
> La proportion annoncée est-elle un nombre imposé de mutations ou une probabilité pour chaque individu ?

> [!INDICATION]
> Après avoir échangé deux PI, vérifier les deux composantes du couple représentant l’individu. Sont-elles encore cohérentes ?

#### Solution

Pour chaque individu on tire un réel uniforme dans $[0,1[$. Le test strict `< proba` réalise la probabilité demandée, y compris aux bornes : aucun succès pour 0, succès systématique pour 1. Le nombre total d’individus choisis est aléatoire.

```python
def muter_population(p: list, proba: float, d: np.ndarray) -> None:
    for i in range(len(p)):
        if random.random() < proba:
            c = p[i][1][:]
            muter_chemin(c)
            p[i] = individu(c, d)
```

On mute une copie du chemin, puis on remplace le couple dans la population d’origine. Ainsi, même si deux couples reçus contenaient une référence à la même liste, la mutation de l’un ne rendrait pas la note de l’autre fausse.

> [!PIEGE]
> Le couple `(longueur, chemin)` ne recalcule pas sa première composante lorsque sa seconde change. Oublier l’évaluation après mutation ferait trier, à la génération suivante, des chemins d’après leurs **anciennes** longueurs.

**III.D – Croisement**

### Q22

*III.D.1) — Croisement de deux chemins.*

> [!INDICATION]
> Découper les deux listes à un indice commun. Même si chacune est une permutation, que peut-il manquer dans la concaténation obtenue ?

#### Solution

On conserve le préfixe du premier parent et le suffixe du second. Pour une longueur impaire, on choisit de laisser l’élément supplémentaire au suffixe.

```python
def croiser(c1: list, c2: list) -> list:
    n = len(c1)
    k = n // 2
    return normaliser_chemin(c1[:k] + c2[k:], n)
```

Par exemple, `[2, 0, 3, 1]` et `[3, 1, 0, 2]` fournissent avant normalisation `[2, 0, 0, 2]`. On garde les premières occurrences, `[2, 0]`, puis on ajoute les absents, 1 et 3. L’enfant `[2, 0, 1, 3]` visite bien tous les PI. Aucun parent n’a été modifié.

### Q23

*III.D.2) — Doublement de l’effectif.*

> [!INDICATION]
> Écrire les couples à former avec trois parents. Quel successeur attribuer au dernier parent ? La borne de la boucle doit-elle varier à mesure que l’on ajoute les enfants ?

#### Solution

Les parents sont disposés en cercle **pour le croisement**. Si l’effectif initial vaut $m$, le successeur du parent $i$ a pour indice le reste de $i+1$ modulo $m$. On garde la valeur initiale de $m$ : les nouveau-nés ne deviennent pas parents pendant cet appel.

```python
def nouvelle_génération(p: list, d: np.ndarray) -> None:
    m = len(p)
    for i in range(m):
        c = croiser(p[i][1], p[(i + 1) % m][1])
        p.append(individu(c, d))
```

Chaque itération ajoute un seul enfant, évalué avec la même matrice que ses parents. Comme les ajouts ont lieu en fin de liste, les indices des parents ne changent pas. On passe de $m$ à $2m$ individus. En particulier, on ne croise pas les parents par paires disjointes : le parent d’indice 1 est successivement second parent du couple commençant en 0 et premier parent du couple commençant en 1.

**III.E – Algorithme complet**

### Q24

*III.E.1) — Assemblage des opérations.*

> [!INDICATION]
> Séparer les données qui restent fixes durant toute la planification de celles qui doivent évoluer d’une génération à la suivante.

> [!INDICATION]
> Suivre les effectifs pour une taille paire, puis impaire. Que doit renvoyer la fonction si l’on demande zéro génération d’évolution ?

#### Solution

Les PI et le départ ne changent pas : on calcule `d` une seule fois. On crée une population initiale de $m$ individus. Une génération sélectionne les survivants, leur ajoute leurs enfants, puis soumet la population à la mutation.

```python
def algo_génétique(PI: np.ndarray, m: int, proba: float, g: int) -> tuple:
    if m < 1 or g < 0 or not (0 <= proba <= 1):
        raise ValueError("Paramètres de population invalides")
    d = calculer_distances(PI)
    p = créer_population(m, d)
    for _ in range(g):
        réduire(p)
        nouvelle_génération(p, d)
        del p[m:]
        muter_population(p, proba, d)
    return min(p, key=lambda ind: ind[0])
```

Avec un effectif pair, le doublement rétablit exactement la taille initiale. Avec un effectif impair, la sélection de Q19 conserve un parent de plus que la moitié arrondie au-dessous. Le doublement produit alors un individu de trop : `del p[m:]` retire le dernier enfant, sans retirer de parent.

Le minimum existe parce que $m$ est strictement positif. On le **recherche** dans la dernière population : à ce stade, ni l’ajout des enfants ni la mutation n’ont préservé un ordre de tri. Si $g=0$, on renvoie le meilleur individu de la population initiale. `-> tuple` est une annotation Python valide pour le résultat, qui contient un flottant et une liste.

**Variante à notes entières de Q18.** Pour comparer les individus encore présents par leur distance non arrondie et rendre le résultat flottant demandé, la dernière ligne s’écrit :

```python
    return min((longueur_chemin(c, d), c) for _, c in p)
```

Ce calcul départage les chemins finaux ; il ne peut pas faire réapparaître un individu écarté lors d’une sélection précédente.

### Q25

*III.E.2) — Risque de dégradation.*

> [!INDICATION]
> Suivre le meilleur individu d’une génération à travers chacune des trois opérations. À quel moment risque-t-on de perdre sa dernière copie ?

> [!INDICATION]
> Distinguer deux garanties : se souvenir du meilleur résultat rencontré depuis le début et avoir encore un chemin de cette qualité dans la population courante.

#### Solution

**Oui, le minimum peut augmenter.** Le meilleur parent survit à la sélection et le croisement ne le modifie pas. Mais la mutation de Q24 porte aussi sur les parents.

Prenons le robot en $(0,0)$ et deux PI en $(1,0)$ et $(3,0)$, en millimètres. Une population peut ne contenir que des chemins `[0, 1]`, de longueur $1+2=3$ mm ; tous les croisements produisent alors également `[0, 1]`. Avec `proba = 1`, la seule transposition possible transforme chacun de ces chemins en `[1, 0]`, de longueur $3+2=5$ mm. Le minimum passe de 3 à 5 mm.

**Modification élitiste.** Dans la version à longueurs flottantes, `réduire` place en `p[0]` un meilleur parent de l’ancienne génération. `nouvelle_génération` le laisse à cet indice. Il suffit de le préserver de la mutation en remplaçant la dernière opération de la boucle de Q24 par :

```python
        autres = p[1:]
        muter_population(autres, proba, d)
        p[1:] = autres
```

La réaffectation de tranche reporte les couples mutés dans `p`. L’ancien meilleur parent y figure toujours ; un enfant ou un mutant peut faire mieux. Si $L_t$ est le minimum à la génération $t$, on garantit ainsi $L_{t+1}\leq L_t$.

> [!METHODE]
> Archiver séparément une copie du meilleur chemin jamais rencontré suffit à ne pas dégrader le **résultat à renvoyer**. Pour imposer la non-dégradation du **minimum de chaque population**, comme ici, il faut préserver ou réintroduire l’élite dans cette population. Le critère de choix de l’élite doit être la grandeur que l’on veut protéger.

### Q26

*III.E.3) — Choix de la condition d’arrêt.*

> [!INDICATION]
> Classer les critères selon ce qu’ils observent : les ressources consommées, la qualité d’un chemin, les progrès récents ou l’état de la population.

> [!INDICATION]
> Pour chacun, poser deux questions : peut-il arrêter trop tôt ? Peut-il ne jamais déclencher l’arrêt ?

#### Solution

Le nombre de générations de Q24 fixe l’effort à l’avance, mais ne mesure pas le gain obtenu. On peut lui substituer ou lui associer les critères suivants.

| Critère | Avantage | Limite |
|---|---|---|
| Atteindre $g$ générations | Simple, reproductible pour le nombre de tours ; coût prévisible à tailles fixées | Peut imposer du travail après une stagnation ou couper une phase de progrès |
| Atteindre un budget de temps ou d’évaluations | Adapté à une échéance de départ ou à une ressource de calcul limitée | Le meilleur chemin disponible à l’échéance peut être médiocre |
| Passer sous une longueur cible, ou l’atteindre | Arrête dès qu’une exigence de mission est satisfaite | Nécessite une cible pertinente ; une cible inaccessible ne déclenchera jamais l’arrêt |
| Ne pas améliorer le record pendant $k$ générations | Évite de poursuivre longtemps sans gain observé | Le choix de $k$ est délicat ; un long palier peut précéder une mutation favorable |
| Descendre sous un seuil de diversité, par exemple en nombre de chemins distincts | Signale que les croisements portent sur des chemins trop semblables | Le manque de diversité ne prouve pas l’optimalité ; la mutation peut en recréer |

Une cible peut provenir du plus proche voisin si l’on cherche un trajet au moins aussi bon que cette référence. **Atteindre la référence ne prouve pas que le trajet est optimal.** En revanche, si l’on atteint une borne inférieure démontrée de la longueur de tout trajet, on possède un certificat d’optimalité. Une telle borne n’est pas nécessairement atteignable.

Pour le robot, on peut combiner « cible atteinte **ou** stagnation prolongée **ou** budget épuisé ». Le budget sert de limite même si la cible n’est jamais atteinte ; le record conservé indique quel chemin rendre à l’arrêt.

## Bilan

Trois vérifications permettent de relire une copie sur ce sujet :

- **Vérifier l’objet produit.** Un tableau de PI a deux colonnes, même vide ; une matrice de distances a une ligne supplémentaire pour le robot ; un chemin ne contient pas cet indice supplémentaire. En SQL, déterminer ce que représente une ligne jointe avant de la compter.
- **Vérifier la promesse de l’algorithme.** La force brute examine tous les ordres. Le plus proche voisin ne compare que les prochains déplacements : son coût quadratique est établi, mais pas son optimalité. De même, un minimum *dans une population* n’est pas un minimum sur toutes les permutations.
- **Vérifier ce qui reste vrai après une modification.** La normalisation restaure une permutation ; la mutation par échange la conserve ; l’évaluation restaure l’accord entre chemin et longueur ; l’élitisme conserve le meilleur niveau déjà atteint. Ce sont quatre garanties différentes.

Pour s’entraîner, les tests les plus révélateurs sont petits : zéro PI pour les dimensions, un seul PI pour la liaison depuis le départ, un instrument inutilisé pour la jointure externe et deux PI pour vérifier qu’une mutation peut bien changer la longueur.
