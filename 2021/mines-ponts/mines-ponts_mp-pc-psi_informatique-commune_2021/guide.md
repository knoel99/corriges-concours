# Mines-Ponts MP-PC-PSI — Informatique commune 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/7f9b39fce35314490995bec006a6a17e05089374#diff-fbcc823b6cd65ac68ebc11257ae083a3e5b204ef91c963ac42962713627b8371) |

## Présentation du sujet

Le mot « marche » désigne trois objets différents : une suite de positions **mesurées**, une suite d’états **calculés** et un chemin **construit sous contrainte**. Dans chaque partie, il faut identifier ce qu’est un point, ce qu’est un pas et quelle information garder d’un pas au suivant.

| Partie | Travail demandé | Point d’attention |
|---|---|---|
| I — Randonnée, Q1 à Q9 | Écrire quatre requêtes SQL, puis exploiter une liste de relevés GPS. | Distinguer ligne et groupe en SQL ; respecter les colonnes et les unités en Python. |
| II — Mouvement brownien, Q10 à Q12 | Traduire une équation du mouvement en une mise à jour d’Euler. | Une force aléatoire par pas ; quatre composantes calculées à partir du même état. |
| III — Marche auto-évitante, Q13 à Q23 | Générer un chemin par croissance, puis par rotations d’un chemin existant. | Distinguer longueur et nombre de points, candidat et chemin accepté, coût d’un essai et coût d’un succès. |

**Organisation possible des 2 heures** : 35 minutes pour la première partie, 20 pour la deuxième, 55 pour la troisième et 10 pour relire. Les requêtes simples, les cumuls sur une liste et la multiplication-addition vectorielle sont abordables indépendamment des preuves. Si la minimalité en Q14 bloque, on peut poursuivre avec Q15 : le code de génération n’a pas besoin de connaître la longueur minimale du piège.

## Partie I — Randonnée

Pour les quatre requêtes, lire d’abord la nature du résultat attendu : un nombre, un tableau de moyennes, des noms ou des identifiants. Dans le relevé GPS, chaque ligne de données représente ensuite un point, mais la distance et les dénivelés font intervenir **deux lignes consécutives**.

### Q1
> [!INDICATION]
> Si deux participants sont nés la même année, combien de lignes faut-il compter ? Vérifier aussi le traitement des années limites.

#### Solution

```sql
SELECT COUNT(*) AS nb_participants
FROM Participant
WHERE ne BETWEEN 1999 AND 2003;
```

`WHERE` conserve les lignes satisfaisant la condition sur l’année de naissance ; `BETWEEN` inclut ses deux bornes. `COUNT(*)` compte ensuite les lignes conservées. Compter les années distinctes ne compterait pas les participants.

### Q2
> [!INDICATION]
> Imaginer le tableau résultat : quelle valeur doit caractériser une ligne de ce tableau ? Sur quelles randonnées sa moyenne doit-elle porter ?

#### Solution

```sql
SELECT diff, AVG(duree) AS duree_moyenne
FROM Rando
GROUP BY diff;
```

Toutes les randonnées ayant la même valeur de `diff` constituent un groupe. `AVG` utilise chacune de leurs durées, même si plusieurs randonnées ont la même durée. On obtient une ligne par niveau représenté, avec une moyenne en minutes.

### Q3
> [!INDICATION]
> Chercher d’abord comment obtenir la difficulté de la randonnée désignée. Pour un participant juste à son niveau maximal, la randonnée est-elle trop difficile ?

#### Solution

```sql
SELECT p.pnom
FROM Participant AS p
WHERE p.diff_max < (
    SELECT r.diff
    FROM Rando AS r
    WHERE r.rid = 42
);
```

La sous-requête lit la difficulté effective de la randonnée 42 ; la clé primaire garantit qu’elle ne sélectionne pas plusieurs lignes. Pour chaque participant, le filtre demande si cette difficulté **dépasse** son maximum.

> [!PIEGE]
> `pid` et `rid` identifient des objets différents. Les mettre en correspondance parce que ce sont deux entiers n’aurait ici aucune signification.

### Q4
> [!INDICATION]
> Pour prouver qu’une randonnée a un homonyme, il suffit d’exhiber une autre ligne. Comment désigner deux lignes de la même table dans une requête ?

> [!INDICATION]
> Considérer le cas de trois randonnées de même nom. Combien de partenaires trouve-t-on pour la première ?

#### Solution

```sql
SELECT DISTINCT a.rid
FROM Rando AS a
JOIN Rando AS b
  ON a.rnom = b.rnom AND a.rid <> b.rid;
```

Les alias `a` et `b` jouent les rôles de la randonnée examinée et du témoin. L’inégalité des clés exclut la ligne elle-même ; l’égalité des noms impose l’homonymie. Si `a` possède deux témoins, la jointure produit deux fois sa clé, d’où `DISTINCT`.

> [!METHODE]
> Distinguer « lister les paires d’homonymes » et « lister tous les éléments ayant un homonyme ». Une condition `a.rid < b.rid` conviendrait pour ne garder qu’un sens par paire, mais, si l’on affiche seulement `a.rid`, elle ferait perdre la plus grande clé de chaque groupe d’homonymes.

### Q5
> [!INDICATION]
> Simuler la lecture des deux premières lignes : peut-on leur appliquer le même traitement ? Quel est le type des champs juste après le découpage ?

#### Solution

```python
def importe_rando(nom_fichier):
    coords = []
    with open(nom_fichier, "r") as fichier:
        fichier.readline()
        for ligne in fichier:
            champs = ligne.strip().split(",")
            coords.append([float(champ) for champ in champs])
    return coords
```

Le premier `readline()` fait avancer le fichier au-delà de l’en-tête : on ne tente donc pas de convertir `height(m)` en nombre. Sur chacune des lignes suivantes, `strip()` enlève notamment la fin de ligne, puis `split(",")` fournit les quatre chaînes. **Tous** les champs, instant compris, deviennent des flottants. Le bloc `with` assure la fermeture du fichier.

L’instruction du canevas `coords = importe_rando("suivi_rando.csv")` suffit alors. Il n’y a aucun tri à faire : les calculs suivants utilisent les points dans l’ordre du relevé.

### Q6
> [!INDICATION]
> La grandeur à comparer est-elle aussi celle que la fonction doit renvoyer ? Conserver assez d’information pour produire la sortie demandée.

#### Solution

```python
def plus_haut(coords):
    sommet = coords[0]
    for point in coords:
        if point[2] > sommet[2]:
            sommet = point
    return sommet[:2]
```

Après l’examen de chaque point, `sommet` désigne un point d’altitude maximale parmi ceux déjà examinés. L’initialisation par le premier point est valable même si toutes les altitudes sont négatives. La tranche `[:2]` renvoie une **liste** contenant la latitude puis la longitude, sans altitude ni instant.

> [!PIEGE]
> `max(coords)` comparerait les listes dans l’ordre lexicographique, donc d’abord par latitude. Le critère demandé est la colonne d’indice 2.

### Q7
> [!INDICATION]
> Sur un itinéraire qui monte puis redescend à l’altitude de départ, la variation entre les extrémités est nulle. Quelle information perd-on si l’on ne regarde pas les points intermédiaires ?

#### Solution

```python
def deniveles(coords):
    positif, negatif = 0.0, 0.0
    for i in range(1, len(coords)):
        dz = coords[i][2] - coords[i - 1][2]
        if dz > 0:
            positif += dz
        else:
            negatif += dz
    return [positif, negatif]
```

On répartit les variations de chaque segment entre deux accumulateurs. Un segment horizontal ajoute zéro. Une descente contribue par une valeur **négative**, conformément à l’exemple de sortie du canevas.

> [!METHODE]
> Contrôle par télescopage : à l’arrondi près, `positif + negatif` doit être égal à l’altitude finale moins l’altitude initiale. Ce test détecte notamment une erreur de signe sur les descentes.

### Q8
> [!INDICATION]
> Séparer le problème en deux calculs : l’arc parcouru à altitude constante, puis l’effet du changement d’altitude. Dans quelle unité doit être le rayon pour obtenir des mètres ?

> [!INDICATION]
> Dans la formule de haversine, isoler le nombre sans dimension placé sous la racine. Repérer tous les angles à convertir, y compris ceux des cosinus.

#### Solution

Notons $z_1$ et $z_2$ les altitudes en mètres. Le rayon à utiliser pour le déplacement horizontal est :

$$r=1000R_T+\frac{z_1+z_2}{2}$$

Avec les angles en radians, la quantité de haversine est :

$$u=\sin^2\left(\frac{\varphi_2-\varphi_1}{2}\right)+\cos(\varphi_1)\cos(\varphi_2)\sin^2\left(\frac{\lambda_2-\lambda_1}{2}\right)$$

L’arc à l’altitude moyenne a pour longueur $\ell=2r\arcsin(\sqrt{u})$. Dans l’approximation de l’énoncé, on le combine au déplacement vertical par :

$$\boxed{D=\sqrt{\ell^2+(z_2-z_1)^2}}$$

```python
from math import asin, cos, radians, sin, sqrt

RT = 6371  # km

def distance(c1, c2):
    phi1 = radians(c1[0])
    phi2 = radians(c2[0])
    demi_phi = (phi2 - phi1) / 2
    demi_lambda = radians(c2[1] - c1[1]) / 2

    terme_lat = sin(demi_phi) ** 2
    terme_lon = cos(phi1) * cos(phi2) * sin(demi_lambda) ** 2
    u = min(1.0, max(0.0, terme_lat + terme_lon))

    rayon = 1000 * RT + (c1[2] + c2[2]) / 2
    arc = 2 * rayon * asin(sqrt(u))
    dz = c2[2] - c1[2]
    return sqrt(arc ** 2 + dz ** 2)
```

Mathématiquement, `u` est entre 0 et 1 ; le bornage évite une erreur de domaine due à l’arrondi. Le premier intervalle du relevé donne environ **16,23 m**. On peut aussi vérifier le code sans données numériques : si latitude et longitude sont identiques aux deux points, l’arc doit être nul et la distance égale à la valeur absolue de `dz`.

### Q9
> [!INDICATION]
> Pour une liste de trois points, écrire les arguments des appels à `distance` nécessaires. Faut-il relier le dernier point au premier ?

#### Solution

```python
def distance_totale(coords):
    total = 0.0
    for i in range(1, len(coords)):
        total += distance(coords[i - 1], coords[i])
    return total
```

Avec $m$ relevés, on ajoute exactement $m-1$ longueurs de segments. Le calcul inclut tous les détours observés, contrairement à un unique appel entre le départ et l’arrivée. Il n’ajoute pas de segment de retour absent du relevé.

## Partie II — Mouvement brownien d’une petite particule

L’état est rangé dans l’ordre position, puis vitesse. Il faut distinguer la fonction qui **tire une force et évalue une dérivée** de celle qui **avance le temps** : le pas `dt` n’intervient que dans la seconde.

### Q10
> [!INDICATION]
> Écrire la composante d’indice $i$ du résultat. Quelle condition permet d’utiliser les mêmes indices sur les deux listes ?

#### Solution

```python
def vma(v1, a, v2):
    assert len(v1) == len(v2)
    return [v1[i] + a * v2[i] for i in range(len(v1))]
```

La compréhension construit une nouvelle liste : aucun argument n’est modifié. La fonction reste valable pour toute longueur commune, pas seulement pour les quatre composantes du modèle.

> [!PIEGE]
> En Python, `+` appliqué à deux listes les concatène. Les opérations vectorielles doivent ici porter sur leurs éléments, qui sont des flottants.

### Q11
> [!INDICATION]
> Écrire d’abord la dérivée d’un état sous la forme « dérivées des positions, dérivées des vitesses ». Quelles composantes sont déjà disponibles dans l’état ?

> [!INDICATION]
> La loi de la force est donnée en coordonnées polaires. Effectuer les tirages dans ces coordonnées avant de projeter sur les axes.

#### Solution

Pour une norme $F$ et un angle $\theta$, la composante horizontale de la force aléatoire est $F\cos\theta$ et sa composante verticale dans le plan de simulation est $F\sin\theta$. On ajoute à chacune la composante correspondante du frottement, opposé à la vitesse, puis on divise **la force totale** par la masse.

```python
from math import cos, pi, sin
from random import gauss, uniform

MU = 0.0
SIGMA = 1e-8
M = 1e-6
ALPHA = 1e-5
assert MU >= 0 and SIGMA > 0 and M > 0 and ALPHA > 0

def derive(E):
    vx, vy = E[2], E[3]
    theta = uniform(0.0, 2 * pi)
    norme = abs(gauss(MU, SIGMA))
    fx = norme * cos(theta)
    fy = norme * sin(theta)
    ax = (-ALPHA * vx + fx) / M
    ay = (-ALPHA * vy + fy) / M
    return [vx, vy, ax, ay]
```

La position n’intervient pas dans les forces de ce modèle. Les deux premières composantes de la dérivée sont donc simplement les vitesses lues dans `E` ; les deux dernières sont les accélérations calculées.

> [!PIEGE]
> Tirer deux composantes gaussiennes indépendantes ne respecterait pas la loi imposée à la **norme**. Ici, la norme est la valeur absolue d’un seul tirage gaussien, et l’angle fait l’objet d’un autre tirage, uniforme.

### Q12
> [!INDICATION]
> Dans Euler explicite, à quel instant la pente est-elle évaluée ? Utiliser l’outil de Q10 sans modifier l’état déjà enregistré.

#### Solution

Pour le pas d’indice $k$, le schéma est :

$$E_{k+1}=E_k+\Delta t\,\dot E_k$$

```python
def euler(E0, dt, n):
    Es = [E0]
    for k in range(n):
        E = Es[-1]
        dE = derive(E)
        Es.append(vma(E, dt, dE))
    return Es
```

Un appel à `derive` suffit pour toutes les composantes d’un pas. Comme `vma` construit une nouvelle liste, les positions et les vitesses de l’état précédent restent disponibles dans l’historique. Après $k$ tours, il y a $k+1$ états. Ainsi les 5 000 pas de l’annexe donnent 5 001 états, état initial compris ; les valeurs de la trajectoire dépendent des tirages.

## Partie III — Marche auto-évitante

Sur la grille carrée, un pas unitaire modifie une seule coordonnée d’une unité. La méthode naïve doit trouver **un nouveau sommet** à chaque pas ; la méthode du pivot dispose déjà de tous ses sommets et doit vérifier **leur compatibilité après transformation**.

### Q13
> [!INDICATION]
> Décrire les déplacements élémentaires indépendamment de la position de départ. Quel test faut-il appliquer au point obtenu avant de l’ajouter ?

#### Solution

```python
def positions_possibles(p, atteints):
    possibles = []
    x, y = p
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        q = [x + dx, y + dy]
        if q not in atteints:
            possibles.append(q)
    return possibles
```

Les quatre candidats sont distincts et épuisent les voisins à distance 1 sur $\mathbb Z^2$. Le test se fait sur un **point représenté par une liste**, comme les éléments de `atteints`. Si les quatre candidats ont déjà été visités, le résultat est la liste vide, et non `None` : c’est à la fonction appelante de décider de l’échec.

### Q14
> [!INDICATION]
> Partir de la situation finale plutôt que du départ : quelles cases doivent déjà être occupées autour de la dernière case ?

> [!INDICATION]
> Colorier le quadrillage en damier. En remontant le chemin depuis la fin, à quels rangs peut-on rencontrer les cases recherchées ?

> [!INDICATION]
> Pour classer les cas de longueur minimale, examiner si deux voisins diamétralement opposés peuvent être reliés en deux pas sans utiliser la case finale.

#### Solution

**Une réalisation.** Dans le dessin, 0 est l’origine ; les chiffres donnent l’ordre des visites. La dernière case est immédiatement à droite de l’origine.

```text
1---2---3
|       |
0   7   4
    |   |
    6---5
```

Depuis 7, aller à gauche mènerait en 0, en haut en 2, à droite en 4, en bas en 6. Les quatre voisins sont interdits.

**Pourquoi pas plus court ?** Les quatre voisins de l’extrémité sont de couleur opposée à l’extrémité. Comme on change de couleur à chaque pas, il faut les avoir visités à quatre rangs *impairs distincts* en remontant depuis la fin. Les quatre premiers rangs disponibles sont 1, 3, 5 et 7. Il faut donc au moins **7 pas**, borne réalisée par le dessin.

**Combien de chemins ?** À l’égalité, les voisins occupent exactement les indices 0, 2, 4 et 6 dans le sens de la marche. Entre deux de ces voisins, il n’y a qu’une case intermédiaire disponible dans le chemin. Si les voisins étaient opposés, cette case serait la case finale, qui ne peut pas encore être visitée. Il faut donc suivre les voisins dans l’ordre circulaire ; entre deux voisins successifs, le coin extérieur est alors imposé. On a quatre choix pour la position finale par rapport à l’origine et deux choix de sens. Cela donne **8 chemins à origine fixée**, **2 à rotations près**, et **1 à rotations et réflexions près**.

> [!PIEGE]
> La longueur d’un chemin est son nombre de pas. Le chemin dessiné contient huit points et a déjà réussi à faire sept pas ; c’est la **demande d’un huitième pas** qui échoue.

### Q15
> [!INDICATION]
> Au début de chaque tour, prendre pour position courante le dernier point du chemin. Que faut-il vérifier avant d’appeler le tirage uniforme ?

#### Solution

```python
from random import choice

def genere_chemin_naif(n):
    chemin = [[0, 0]]
    for k in range(n):
        possibles = positions_possibles(chemin[-1], chemin)
        if not possibles:
            return None
        chemin.append(choice(possibles))
    return chemin
```

Au départ, le chemin réduit à un point est auto-évitant. À chaque tour réussi, `choice` choisit uniformément un voisin non visité. Le nouveau pas est donc unitaire et ne crée pas de répétition. Après $n$ tours réussis, la liste contient bien $n+1$ points. Si aucun voisin ne reste avant cela, on renvoie `None` sans tirer dans la liste vide.

### Q16
> [!INDICATION]
> La liste dans laquelle on cherche un voisin a-t-elle la même taille au premier et au dernier tour ? Sommer les coûts avec leur taille réelle.

> [!INDICATION]
> Pour obtenir aussi une minoration, considérer la recherche d’un voisin finalement déclaré accessible. À quel moment la recherche séquentielle peut-elle conclure à son absence ?

#### Solution

Avant le $k$-ième pas, la liste contient $k$ points. Chacun des quatre tests d’appartenance compare au plus $k$ points à un candidat. Une comparaison de deux points à deux coordonnées est de coût constant dans le modèle usuel. Cela donne une **majoration** en $O(k)$ pour ce tour, le tirage et les ajouts en fin de liste n’augmentant pas cet ordre de grandeur en coût amorti.

Pour la **minoration**, on sait que le pas réussit. Il existe donc au moins un candidat absent. Son test `not in` parcourt la totalité de la liste : même si les trois autres tests concluaient immédiatement, celui-ci coûterait à lui seul au moins un temps proportionnel à $k$.

Le coût cumulé est ainsi du même ordre que la somme :

$$\sum_{k=1}^{n} k=\frac{n(n+1)}{2}$$

**La complexité temporelle dans le pire cas de succès est $\Theta(n^2)$.** Pour l’implémentation proposée, la minoration vaut même pour chaque exécution réussie.

### Q17
> [!INDICATION]
> Pour identifier les axes du graphique, suivre ce qui est ajouté à `L` et à `P`. Quel événement fait augmenter `nb` ?

> [!INDICATION]
> Imaginer une même marche qu’on laisse se développer : peut-elle réussir à atteindre une longueur donnée après avoir échoué à une longueur moindre ?

#### Solution

`range(1, 351)` fait varier la **longueur demandée de 1 à 350** : c’est l’abscisse. Pour chaque longueur, `nb` est remis à zéro, puis compte les `None` sur 10 000 essais. L’ordonnée `nb / N` est donc la **fréquence des échecs** pour cette longueur, entre 0 et 1, et non le nombre moyen de pas avant blocage.

Sur le graphique, la fréquence d’échec augmente globalement. Elle atteint environ $0{,}8$ vers 100 pas et est proche de 1 vers 250 pas.

Soit $p_n$ la probabilité qu’une marche ne puisse pas atteindre $n$ pas. Sur une même marche, l’événement « atteindre $n+1$ pas » implique « atteindre $n$ pas ». Ainsi $p_n$ est non décroissante. Elle vaut zéro jusqu’à 7 inclus ; le piège de Q14 devient possible pour la demande suivante. Les fréquences empiriques, issues de nouvelles séries de tirages pour chaque abscisse, ne sont pas obligées d’être parfaitement monotones.

**Interprétation pratique** : plus le chemin demandé est long, plus la construction s’expose à un blocage sans retour en arrière. Lorsque la fréquence d’échec approche 1, les longues marches réussies sont rares. Avec des relances indépendantes, la probabilité de succès par essai est $1-p_n$ et le nombre moyen d’essais pour un succès est $1/(1-p_n)$.

### Q18
> [!INDICATION]
> Il s’agit d’un tri par comparaisons et d’une garantie dans le pire cas, non d’un coût moyen sous une hypothèse sur les entrées.

#### Solution

**Pour $m$ éléments, le coût temporel attendu dans le pire cas est $\Theta(m\log m)$.** Un algorithme possible est le **tri fusion**. La question demande un exemple réalisant cet ordre de grandeur, et non le nom de l’algorithme effectivement employé par une version de Python.

### Q19
> [!INDICATION]
> Quel avantage le tri donne-t-il pour rechercher deux points égaux, même s’ils étaient initialement très éloignés dans la liste ?

> [!INDICATION]
> Distinguer deux ordres : celui qui permet de contrôler les pas et celui qui facilite le contrôle des répétitions.

#### Solution

Dans une liste triée par ordre lexicographique, toutes les occurrences d’un même point sont consécutives. S’il existe un doublon, il y a donc deux éléments voisins égaux dans la **liste triée**. En revanche, pour vérifier la longueur des pas, il faut garder l’ordre de la **marche**.

```python
def est_CAE(chemin):
    if not chemin:
        return False
    for i in range(1, len(chemin)):
        x, y = chemin[i - 1]
        u, v = chemin[i]
        if abs(u - x) + abs(v - y) != 1:
            return False

    tries = sorted(chemin)
    for i in range(1, len(tries)):
        if tries[i] == tries[i - 1]:
            return False
    return True
```

Sur le réseau entier, la somme des valeurs absolues des écarts vaut 1 si et seulement si un seul écart vaut $1$ ou $-1$ et l’autre zéro. Le premier parcours vérifie donc bien les pas unitaires. Il est facultatif si l’entrée est déjà connue comme chemin à pas unitaires, ce qui est le cas après les rotations du sujet.

Pour $m$ points, chaque parcours effectue au plus $m-1$ contrôles à coût constant. `sorted` trie des couples de taille fixe en $O(m\log m)$ dans le pire cas. **Ajouter les deux parcours linéaires ne dépasse donc pas le coût asymptotique du tri.**

> [!PIEGE]
> Trier `chemin` en place détruirait son ordre de visite. Même si les points étaient tous distincts, on ne pourrait plus utiliser la liste modifiée comme marche pour le pivot suivant.

### Q20
> [!INDICATION]
> Ramener le centre de rotation à l’origine. Suivre l’image d’un vecteur horizontal dirigé vers la droite permet de retrouver le signe de chacun des quarts de tour.

#### Solution

Posons $(d_x,d_y)=q-p$. Le demi-tour change les deux signes. Le quart de tour direct envoie le déplacement sur $(-d_y,d_x)$ ; le quart de tour indirect l’envoie sur $(d_y,-d_x)$. Il reste à ajouter les coordonnées du centre.

```python
def rot(p, q, a):
    assert a in (0, 1, 2)
    x, y = p
    dx, dy = q[0] - x, q[1] - y
    if a == 0:
        return [x - dx, y - dy]
    if a == 1:
        return [x - dy, y + dx]
    return [x + dy, y - dx]
```

Ces permutations et changements de signe sont **exacts sur les entiers**. Il n’y a ni appel trigonométrique ni arrondi à justifier. En particulier, le code d’angle 0 désigne le demi-tour, pas la rotation d’angle nul.

### Q21
> [!INDICATION]
> Déterminer le dernier indice à copier sans rotation et le premier à transformer. Si la proposition est rejetée plus tard, de quelle liste aura-t-on encore besoin ?

#### Solution

```python
def rotation(chemin, i_pivot, a):
    pivot = chemin[i_pivot]
    nouveau = [p[:] for p in chemin[:i_pivot + 1]]
    for j in range(i_pivot + 1, len(chemin)):
        nouveau.append(rot(pivot, chemin[j], a))
    return nouveau
```

La borne supérieure d’une tranche Python est exclue : `[:i_pivot + 1]` contient donc le pivot. La copie `p[:]` rend même les listes de coordonnées du préfixe indépendantes des listes initiales. Tous les points suivants sont transformés autour du **même** centre.

Le suffixe tourné reste sans répétition et ses pas restent unitaires ; le pas partant du pivot reste lui aussi unitaire. Ce qui peut rendre le nouveau chemin inadmissible est la rencontre d’un point tourné avec la partie restée fixe.

### Q22
> [!INDICATION]
> Séparer le nombre de propositions du nombre de transformations acceptées. Quel est le bon moment pour remplacer le chemin courant ?

> [!INDICATION]
> Écrire les indices des points du chemin droit, puis éliminer les deux extrémités. Tenir compte de la borne supérieure exclue de `randrange`.

#### Solution

```python
from random import randrange

def genere_chemin_pivot(n, n_rot):
    assert n >= 0 and n_rot >= 0
    assert n_rot == 0 or n >= 2
    chemin = [[k, 0] for k in range(n + 1)]
    for k in range(n_rot):
        while True:
            i_pivot = randrange(1, n)
            a = randrange(0, 3)
            candidat = rotation(chemin, i_pivot, a)
            if est_CAE(candidat):
                chemin = candidat
                break
    return chemin
```

La liste initiale a pour indices 0 à $n$ : les pivots autorisés vont de 1 à $n-1$. Il en faut au moins un si une rotation est demandée, d’où la précondition sur $n$. Après chaque rejet, la boucle intérieure tire de nouveau **un pivot et un angle**. La boucle extérieure, elle, compte exactement les acceptations.

Il n’y a pas de borne déterministe sur le nombre de tirages. En revanche, pour les chemins atteints par ce code, il existe une proposition valide : sur le chemin droit, on peut faire un quart de tour, et après une acceptation on peut au moins effectuer la rotation inverse autour du même pivot. L’existence d’un tel choix ne garantit pas qu’il sera tiré du premier coup.

### Q23
> [!INDICATION]
> Ne regarder d’abord que le point suivant. Parmi les quatre voisins du pivot, lesquels peut-il occuper après une rotation non nulle ? L’un d’eux appartient-il nécessairement à la partie fixe ?

#### Solution

Le point précédent et le point suivant sont **deux voisins distincts** du pivot. Les trois rotations proposées envoient le suivant sur trois positions distinctes : tous les voisins autres que sa position d’origine. L’une de ces positions est donc celle du précédent.

- Si le chemin traverse le pivot en ligne droite, le **demi-tour** superpose le suivant au précédent.
- Si le chemin forme un coude au pivot, c’est **le quart de tour qui ramène le suivant vers le précédent** qui est interdit.

Ainsi, pour chaque pivot, exactement un des trois codes peut être écarté sans examiner le reste du chemin. Au lieu de tirer parmi les trois, on peut écrire, une fois `i_pivot` choisi :

```python
from random import choice

pivot = chemin[i_pivot]
precedent = chemin[i_pivot - 1]
suivant = chemin[i_pivot + 1]
angles = [a for a in range(3) if rot(pivot, suivant, a) != precedent]
a = choice(angles)
```

On évite ainsi de construire puis de trier un chemin pour une collision prévisible à coût constant. **Les deux codes conservés passent le test local, pas forcément le test global** : une autre partie du suffixe peut rencontrer le préfixe.

## Bilan

- **SQL** : formuler l’unité du résultat avant d’écrire la requête. Une ligne de participant, un groupe de difficulté et une paire de lignes témoignant d’une homonymie ne se comptent pas de la même façon.
- **Parcours numériques** : vérifier les unités et les bornes de boucle. Deux tests simples sont la somme algébrique des dénivelés et le nombre d’états conservés après $n$ pas d’Euler.
- **Complexité** : identifier la taille réelle de la liste au moment de chaque recherche. Pour justifier un ordre quadratique, le test d’un élément absent fournit ici la minoration qui manque à un simple comptage de boucles.
- **Génération sous contrainte** : distinguer les propriétés préservées par construction de celles qui restent à tester. Une rotation préserve les longueurs ; elle ne préserve pas nécessairement l’absence de collision avec la partie fixe.
