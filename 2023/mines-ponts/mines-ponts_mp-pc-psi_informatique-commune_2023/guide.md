# Mines-Ponts MP-PC-PSI — Informatique commune 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/92a39347d1d3d71add420842dcbdd2ab937e999d#diff-20054144162308e86a79c071c4dc5331fdb1dcdae53bb065e7b324f014997315) |

## Présentation du sujet

Comment passer d’une lettre désignée par son code à une page de texte justifiée ? Le sujet fait travailler trois représentations successives : des **enregistrements** pour choisir le dessin d’un caractère, des **points** puis des **pixels** pour le tracer, enfin des **longueurs de mots** pour composer un paragraphe.

| Partie | Questions | Travail principal |
|---|---|---|
| I — Préambule | Q1–Q2 | Lire un entier en base 16 et une description par multi-lignes. |
| II — Gestion de polices | Q3–Q5 | Choisir les tables, joindre sur les clés, agréger en SQL. |
| III — Manipulation vectorielle | Q6–Q12 | Parcourir des listes imbriquées et appliquer une fonction aux points. |
| IV — Rasterisation | Q13–Q17 | Analyser les pixels visités par une boucle, puis couvrir toutes les directions. |
| V — Affichage | Q18–Q20 | Changer de repère et calculer l’encombrement réel du texte en pixels. |
| VI — Justification | Q21–Q26 | Comparer glouton et optimum, mémoriser les coûts, reconstruire le texte. |

**Gestion des 2 heures.** Une répartition possible est de consacrer 30 minutes aux parties I à III, 40 aux parties IV et V, 40 à la partie VI et 10 à la relecture. Les parcours de listes de Q6–Q9 et le calcul à la main de Q22 sont accessibles indépendamment des questions plus délicates. Si la géométrie de Q17 bloque, on peut admettre `trace_segment` pour continuer. Les deux points qui méritent une vérification au brouillon sont la taille limite en Q18 et le travail réellement effectué par `sum` en Q24.

## Partie I — Préambule

Un caractère est un signe abstrait ; un glyphe en est un dessin. Pour lire ce dessin vectoriel, on utilise encore le repère mathématique, avec les ordonnées croissantes vers le haut.

### Q1
> [!INDICATION]
> Distinguer deux conversions : la valeur de position du chiffre 1 dans l’écriture du nombre, puis le passage des cents aux dollars.

#### Solution

Dans une écriture en base 16, les poids des trois positions de droite à gauche sont $1$, $16$ et $16^2$. Seule la dernière de ces positions porte ici un chiffre non nul. On obtient 256 cents. Le rapport entre cent et dollar, lui, n’a pas changé : il faut diviser 256 par 100 en base décimale. **Le montant est de 2,56 dollars.**

### Q2
> [!INDICATION]
> Suivre la première liste avec la pointe d’un crayon. À quel endroit faut-il lever le crayon avant de lire la suite ?

#### Solution

Les deux premiers points ont la même abscisse : le trait part de la hauteur 1 et descend sous la ligne de base jusqu’à la hauteur $-1$. Le troisième point a la même ordonnée que le deuxième, mais se trouve à sa gauche. Il termine le pied de la lettre. La nouvelle multi-ligne n’a qu’un point : on le marque sans le relier au pied.

```text
              x = 0     x = 0,25
 y = 1,25                   •

 y = 1                      │
 y = 0                      │
                            │
 y = -1         ────────────┘
```

Le point supérieur, le jambage sous la ligne de base et le pied vers la gauche dessinent un **j minuscule**.

## Partie II — Gestion de polices de caractères vectorielles

**Rappel de cours.** Une jointure associe les lignes de deux tables qui satisfont sa condition. Une agrégation compte ou résume les lignes *après* jointure et filtrage. Avant d’écrire `COUNT`, il faut donc savoir ce que représente une ligne à ce stade de la requête.

### Q3
> [!INDICATION]
> Chercher la table dans laquelle une ligne représente déjà l’objet à compter. Porte-t-elle aussi l’information nécessaire au filtre ?

#### Solution

Une ligne de `Glyphe` décrit un dessin dans une police et une variante. On garde les lignes pour lesquelles le booléen `groman` est vrai, puis on les compte :

```sql
SELECT COUNT(*)
FROM Glyphe
WHERE groman = TRUE;
```

On ne compte pas les codes **distincts** : deux glyphes romans du même caractère dans deux polices différentes comptent pour deux.

### Q4
> [!INDICATION]
> Repérer séparément où se trouvent la valeur à renvoyer, le nom de la police et le caractère demandé.

> [!INDICATION]
> Retrouver les colonnes qui désignent le même identifiant de caractère ou de police dans deux tables différentes.

#### Solution

La colonne à renvoyer est `Glyphe.gdesc`. Le code relie un glyphe à `Caractere`, et `pid` le relie à `Police`. Enfin, dans le système à deux variantes du sujet, italique signifie que `groman` est faux.

```sql
SELECT g.gdesc
FROM Glyphe AS g
JOIN Caractere AS c ON c.code = g.code
JOIN Police AS p ON p.pid = g.pid
WHERE c.car = 'A'
  AND p.pnom = 'Helvetica'
  AND g.groman = FALSE;
```

Comme le code de `A` est fourni, on pourrait aussi supprimer la jointure avec `Caractere` et remplacer le test sur `c.car` par `g.code = 65`.

> [!PIEGE]
> La majuscule et la minuscule n’ont pas le même code. L’exemple `glyphe("a", "Helvetica", False)` suivant Q5 ne correspond pas à la lettre demandée en Q4 ; il faut `"A"`.

### Q5
> [!INDICATION]
> Se demander si une famille n’ayant aucune correspondance dans `Police` doit figurer dans le résultat.

> [!INDICATION]
> Après la jointure, distinguer la clé qui définit un groupe et le nom qui définit l’ordre d’affichage.

#### Solution

Il faut une jointure interne, car une famille sans police ne doit pas être affichée, même avec un effectif nul. Dans chaque groupe, on compte les identifiants de police.

```sql
SELECT f.fnom, COUNT(p.pid) AS nombre_polices
FROM Famille AS f
JOIN Police AS p ON p.fid = f.fid
GROUP BY f.fid, f.fnom
ORDER BY f.fnom ASC;
```

Le regroupement comprend l’identifiant : deux familles ne sont pas confondues sur la seule foi de leur nom. Le tri porte bien sur le nom, et non sur l’effectif.

> [!METHODE]
> Ne pas joindre une table dont on n’utilise aucune information sans vérifier l’effet sur le comptage. Joindre aussi `Glyphe` répéterait une police autant de fois qu’elle possède de glyphes.

## Partie III — Manipulation de descriptions vectorielles de glyphes

Il y a trois niveaux à distinguer : le glyphe contient des multi-lignes, une multi-ligne contient des points, un point contient deux coordonnées. Une boîte englobante ne dépend pas du regroupement des points en traits ; un dessin, en revanche, en dépend.

### Q6
> [!INDICATION]
> Décrire dans l’ordre les parcours nécessaires pour atteindre un point, puis s’arrêter avant d’entrer dans la liste de ses coordonnées.

#### Solution

```python
def points(v):
    resultat = []
    for ligne in v:
        for p in ligne:
            resultat.append(p)
    return resultat
```

On supprime un seul niveau d’imbrication. Ainsi `[[[0, 0]], [[1, 0]]]` donne `[[0, 0], [1, 0]]`, et non `[0, 0, 1, 0]`. Un même point rencontré deux fois apparaît deux fois : on ne construit pas un ensemble.

### Q7
> [!INDICATION]
> Sur une sous-liste donnée, le rang à lire dépend-il de la position de cette sous-liste dans la liste extérieure ?

#### Solution

Le rang `n` est le même dans toutes les sous-listes. On en extrait une valeur par sous-liste, dans leur ordre :

```python
def dim(l, n):
    return [u[n] for u in l]
```

En particulier, si `l` est une liste de points du plan, `dim(l, 0)` fournit les abscisses et `dim(l, 1)` les ordonnées.

### Q8
> [!INDICATION]
> Projeter mentalement le glyphe sur l’axe horizontal. De quelles valeurs a-t-on besoin pour mesurer l’étendue de cette projection ?

#### Solution

L’abscisse d’un point d’un segment reste comprise entre celles de ses extrémités. Il suffit donc de considérer toutes les abscisses des sommets, y compris celles des points isolés.

```python
def largeur(v):
    xs = dim(points(v), 0)
    return max(xs) - min(xs)
```

Un glyphe contient au moins une multi-ligne non vide, donc les deux extrema existent. Pour un point seul, le résultat vaut zéro : c’est sa **largeur géométrique**, à distinguer de la largeur en pixels que l’on calculera en Q19.

### Q9
> [!INDICATION]
> Comparer les deux premières entrées attendues puis la deuxième et la troisième. Quel paramètre doit varier le plus rapidement ?

#### Solution

Pour chaque lettre, on calcule les deux largeurs avant de passer à la lettre suivante. Le booléen vrai sélectionne la variante romane.

```python
def obtention_largeur(police):
    resultat = []
    for c in "abcdefghijklmnopqrstuvwxyz":
        for roman in (True, False):
            v = glyphe(c, police, roman)
            resultat.append(largeur(v))
    return resultat
```

On peut contrôler l’ordre en examinant les indices `2*k` et `2*k + 1` : ils contiennent les deux variantes de la lettre de rang `k` à partir de zéro. La liste a **52 éléments**.

### Q10
> [!INDICATION]
> Que deviendrait la séparation entre le jambage et le point du « j » si l’on commençait par appliquer `points(v)` ?

#### Solution

Cette fois, on ne veut pas aplatir le glyphe. La construction intérieure transforme les points d’une seule multi-ligne. La construction extérieure rassemble les multi-lignes ainsi produites.

```python
def transforme(f, v):
    return [[f(p) for p in ligne] for ligne in v]
```

Si les deux multi-lignes de l’entrée contiennent respectivement trois points et un point, celles de la sortie contiennent les mêmes nombres de points. Avec la fonction `applique` de l’énoncé, la construction intérieure pourrait aussi s’écrire `applique(f, ligne)`.

> [!METHODE]
> Pour écrire une compréhension imbriquée, partir de la forme voulue en sortie : faut-il une seule liste de résultats ou une liste de listes de résultats ?

### Q11
> [!INDICATION]
> Comparer l’écart entre deux abscisses avant et après la transformation, puis faire de même pour deux ordonnées.

#### Solution

`zzz` envoie $(x,y)$ sur $(0{,}5x,y)$. Si deux points étaient séparés horizontalement de $\Delta x$, leur nouvel écart horizontal vaut $0{,}5\Delta x$. Leur écart vertical n’a pas changé. En particulier, les deux abscisses extrêmes sont divisées par deux : **c’est une compression horizontale de facteur 0,5**, pas une réduction uniforme du glyphe.

### Q12
> [!INDICATION]
> Séparer la règle locale sur un point du parcours des multi-lignes. Pour laquelle des deux tâches dispose-t-on déjà d’une fonction ?

#### Solution

On écrit la transformation d’un point et on confie à `transforme` la responsabilité du parcours emboîté :

```python
def penche(v):
    def incline(p):
        x, y = p
        return [x + 0.5 * y, y]
    return transforme(incline, v)
```

C’est un **cisaillement** : le décalage horizontal dépend de la hauteur. La ligne de base est fixe point par point, le haut du glyphe part vers la droite et les points sous la base partent vers la gauche. On n’ajoute pas de recentrage qui modifierait la formule imposée.

## Partie IV — Rasterisation

Dans un bitmap, aller vers la droite augmente l’abscisse et aller vers le **bas** augmente l’ordonnée. La fonction fournie calcule des ordonnées arrondies à des abscisses entières ; les trois exécutions proposées permettent de déterminer le domaine dans lequel ce choix donne un segment continu.

### Q13
> [!INDICATION]
> Séparer les deux écritures d’extrémités des écritures dans la boucle. Attention à la borne finale de `range`.

#### Solution

Du point `(0, 0)` au point `(6, 2)`, le rapport `dy / dx` est $1/3$. On ajoute l’ordonnée initiale, ici nulle, à l’arrondi $\lfloor 0{,}5+i/3\rfloor$.

| `i` dans la boucle | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| Ordonnée arrondie | 0 | 1 | 1 | 1 | 2 |

Les extrémités sont posées séparément, de sorte que la liste complète est :

```text
(0, 0), (1, 0), (2, 1), (3, 1), (4, 1), (5, 2), (6, 2)
```

### Q14
> [!INDICATION]
> Examiner le signe du déplacement en abscisse ; `range` sans troisième argument sait-il parcourir des entiers en ordre décroissant ?

#### Solution

De l’abscisse 9 à l’abscisse 1, `dx` vaut $-8$. La boucle `for i in range(1, -8)` ne fait aucun tour. Il n’y a pas d’exception : le programme exécute simplement les deux instructions qui encrent **`(9, 8)` et `(1, 9)`**.

Pour que cette fonction de tracé vers l’est refuse un passage dans le mauvais sens, on peut exiger dès l’entrée :

```python
assert p1[0] > p0[0]
```

On réserve ainsi à une autre branche les segments verticaux et le point unique. Cette assertion vérifie le sens de parcours ; elle ne dit pas encore si la pente convient.

### Q15
> [!INDICATION]
> Comparer le nombre de colonnes franchies au nombre de rangées franchies. Combien de pixels intermédiaires la boucle a-t-elle la possibilité de placer ?

#### Solution

De `(3, 0)` à `(5, 8)`, le déplacement horizontal est 2 et le déplacement vertical 8. La seule abscisse intermédiaire est 4. À cette abscisse, le point du segment a exactement pour ordonnée 4. Le code encre donc :

```text
(3, 0), (4, 4), (5, 8)
```

L’erreur ne vient **pas de l’arrondi** : même avec des calculs exacts, les rangées 1, 2 et 3, par exemple, ne seraient jamais visitées. Pour un segment aussi pentu, il faut échantillonner suivant la verticale.

### Q16
> [!INDICATION]
> Reprendre l’interpolation du code fourni en réfléchissant au rôle symétrique des deux coordonnées.

> [!INDICATION]
> Un segment dirigé vers le sud peut aller vers le bas à gauche comme vers le bas à droite. Quel déplacement doit garder son signe dans le calcul ?

#### Solution

Dans le quadrant sud, `dy` est strictement positif pour un segment non réduit à un point, et `dx` est compris entre `-dy` et `dy`. À la rangée `y0 + k`, la fraction de segment parcourue est `k / dy`. On l’utilise pour déterminer le décalage horizontal et on arrondit comme dans le code de l’énoncé.

```python
from math import floor

def trace_quadrant_sud(im, p0, p1):
    x0, y0 = p0
    x1, y1 = p1
    dx, dy = x1 - x0, y1 - y0
    assert dy > 0 and -dy <= dx and dx <= dy
    for k in range(dy + 1):
        x = x0 + floor(0.5 + k * dx / dy)
        im.putpixel((x, y0 + k), 0)
```

Il y a un pixel dans chaque rangée de `y0` à `y1`. Sur l’exemple de Q15, on parcourt les neuf rangées de 0 à 8, au lieu de se limiter à trois colonnes. Le déplacement horizontal entre deux pixels consécutifs ne peut dépasser une colonne.

### Q17
> [!INDICATION]
> Choisir l’axe de progression d’après les amplitudes des déplacements, indépendamment de leurs signes.

> [!INDICATION]
> Le segment géométrique change-t-il quand on échange ses extrémités ? Traiter séparément le cas dans lequel aucun sens de progression n’est défini.

#### Solution

On sépare trois cas : le point unique ; le segment à dominante horizontale, que l’on oriente vers l’est ; le segment à dominante verticale, que l’on oriente vers le sud. Comparer les carrés revient à comparer les amplitudes des déplacements. Une égalité des deux amplitudes pour un segment non nul peut être classée dans le cas horizontal.

```python
def trace_segment(im, p0, p1):
    dx = p1[0] - p0[0]
    dy = p1[1] - p0[1]
    if dx == 0 and dy == 0:
        im.putpixel((p0[0], p0[1]), 0)
    elif dx * dx >= dy * dy:
        if dx < 0:
            p0, p1 = p1, p0
        trace_quadrant_est(im, p0, p1)
    else:
        if dy < 0:
            p0, p1 = p1, p0
        trace_quadrant_sud(im, p0, p1)
```

Après l’échange éventuel, la fonction appelée reçoit bien des extrémités dans son domaine. Le pas sur l’axe dominant est 1 ; sur l’autre, le déplacement avant arrondi est de valeur absolue au plus 1, donc les indices arrondis diffèrent d’au plus 1. Deux pixels successifs ont ainsi un côté ou un coin commun.

> [!METHODE]
> Pour vérifier cette répartition en cas, essayer un point, une verticale ascendante, une horizontale vers la gauche et une diagonale. Ces essais contrôlent le cas nul, les deux échanges possibles et le traitement de l’égalité des amplitudes.

## Partie V — Affichage de texte

On change maintenant d’unité : la hauteur d’œil 1 est une longueur vectorielle, tandis que `taille` compte des rangées de pixels. Une fois cette conversion fixée, la largeur renvoyée par une fonction doit avoir exactement le sens utilisé par la fonction suivante.

### Q18
> [!INDICATION]
> Où doit se trouver le haut de l’œil sur la page par rapport au pixel représentant l’origine du glyphe ?

> [!INDICATION]
> Dessiner quelques rangées contiguës. Distinguer le nombre de rangées du nombre d’intervalles entre leurs centres.

#### Solution

Pour `taille` rangées, première et dernière incluses, la distance entre indices extrêmes vaut `taille - 1`. On choisit ce facteur d’échelle dans les deux directions pour respecter les proportions. On arrondit les déplacements à l’entier le plus proche avec la convention $\lfloor u+0{,}5\rfloor$, puis on ajoute le déplacement horizontal et on **soustrait** le déplacement vertical.

```python
from math import floor

def position(p, pz, taille):
    assert taille >= 1
    s = taille - 1
    x, y = p
    return (pz[0] + floor(s * x + 0.5),
            pz[1] - floor(s * y + 0.5))
```

Vérifications :

- Pour `(0, 0)`, les deux déplacements sont nuls : le pixel obtenu est `pz`.
- Pour l’œil, l’ordonnée 0 est envoyée sur `pz[1]` et l’ordonnée 1 sur `pz[1] - s`. En comptant les deux bornes, cela fait `s + 1` rangées.
- Pour `taille = 1`, `s` est nul et les deux bords de l’œil coïncident sur la page. **La hauteur est bien un pixel.**

> [!PIEGE]
> Prendre `taille` comme distance entre les centres des deux pixels extrêmes ferait occuper deux rangées à un segment vertical allant de la base au haut de l’œil pour `taille = 1`.

### Q19
> [!INDICATION]
> Prendre comme test le « j » de Q2. Comment tracer son point sans le relier au jambage ?

> [!INDICATION]
> Quelle est la colonne la plus à gauche d’un glyphe normalisé ? Comment déduire une largeur des indices des deux colonnes extrêmes ?

#### Solution

À chaque nouvelle multi-ligne, on repart de son premier point, qu’on encre. Ensuite seulement on relie les points successifs. On peut suivre la colonne extrême droite pendant ce même parcours :

```python
def affiche_car(page, c, police, roman, pz, taille):
    droite = pz[0]
    for ligne in glyphe(c, police, roman):
        a = position(ligne[0], pz, taille)
        page.putpixel(a, 0)
        if a[0] > droite:
            droite = a[0]
        for k in range(1, len(ligne)):
            b = position(ligne[k], pz, taille)
            trace_segment(page, a, b)
            if b[0] > droite:
                droite = b[0]
            a = b
    return droite - pz[0] + 1
```

Pourquoi les abscisses des sommets suffisent-elles ? Le tracé d’un segment ne déborde pas à gauche ou à droite de ses extrémités. La plus petite colonne est `pz[0]` puisque la description est collée à l’abscisse vectorielle 0. La largeur cherchée est le **nombre de colonnes de la boîte englobante**, et non le nombre de pixels noirs. Un glyphe réduit à un point a ainsi une largeur de 1 pixel.

> [!PIEGE]
> Une boucle qui trace seulement les segments entre sommets consécutifs n’exécute aucune instruction pour une multi-ligne de longueur 1. Le point du « j » disparaîtrait.

### Q20
> [!INDICATION]
> Marquer sur une rangée de papier quadrillé la première et la dernière colonne d’une lettre, puis compter les cases qui doivent rester libres avant la suivante.

#### Solution

Si une lettre commence en colonne `x` et occupe `w` colonnes, sa dernière colonne est `x + w - 1`. Après cette colonne viennent les `ic` colonnes du blanc, puis la première colonne de la lettre suivante. L’ordonnée de base, elle, ne change pas.

```python
def affiche_mot(page, mot, ic, police, roman, pz, taille):
    x, y = pz
    dernier = x - 1
    for c in mot:
        w = affiche_car(page, c, police, roman, (x, y), taille)
        dernier = x + w - 1
        x = dernier + 1 + ic
    return dernier
```

Par exemple, si une lettre commence en colonne 10 et a pour largeur 3, sa dernière colonne est 12. Avec `ic = 2`, les colonnes 13 et 14 séparent les lettres, et la suivante commence en colonne 15. Si le mot s’arrête après cette première lettre, la valeur à renvoyer est **12**, pas 15. Pour un mot vide, la convention choisie est la colonne juste avant l’origine, puisqu’aucun pixel n’a été encré.

## Partie VI — Justification d’un paragraphe

On quitte les pixels : une lettre ou un espace compte désormais pour une place. Il faut prendre deux décisions distinctes : **où couper** le paragraphe, puis **combien d’espaces insérer** dans chaque intervalle d’une ligne fixée. On suppose que chaque mot peut tenir seul sur une ligne.

### Q21
> [!INDICATION]
> Donner un sens à `l` juste avant le test sur le mot suivant : que représente le `+1` effectué à chaque ajout ?

#### Solution

L’algorithme prend le plus grand nombre de mots consécutifs qui tiennent sur la ligne, `l` réservant déjà une place de séparation après le dernier mot ajouté ; le premier mot refusé commence la ligne suivante. Le choix est **glouton** car la ligne ainsi remplie est définitive, sans comparaison avec les découpages du texte restant.

### Q22
> [!INDICATION]
> Numéroter les mots à partir de zéro. Pour une ligne donnée, compter d’abord les lettres et les séparateurs obligatoires, puis seulement les places inutilisées.

#### Solution

Dans `ut enim ad`, il y a huit lettres et deux séparateurs obligatoires : il ne manque aucune place pour atteindre 10. Dans `ut enim`, il y a six lettres mais déjà un séparateur ; il reste donc trois places, et non quatre.

| Découpage | Ligne | `i` | `j` inclus | Places occupées | Places restantes | Coût |
|---|---|---:|---:|---:|---:|---:|
| a | ut enim ad | 0 | 2 | 10 | 0 | 0 |
| a | minima | 3 | 3 | 6 | 4 | 16 |
| a | veniam | 4 | 4 | 6 | 4 | 16 |
| b | ut enim | 0 | 1 | 7 | 3 | 9 |
| b | ad minima | 2 | 3 | 9 | 1 | 1 |
| b | veniam | 4 | 4 | 6 | 4 | 16 |

Le total du glouton est $0+16+16$, soit **32**. Le total du découpage dynamique est $9+1+16$, soit **26**. La dernière ligne intervient dans les deux coûts. En déplaçant `ad` sur la deuxième ligne, on renonce à une première ligne parfaite, mais on réduit suffisamment le coût de la deuxième pour améliorer le total.

### Q23
> [!INDICATION]
> Deux branches récursives ont placé différemment les premiers mots, mais arrivent au même début de ligne. Ont-elles encore deux problèmes distincts à résoudre ?

> [!INDICATION]
> Choisir le moment où il faut consulter le dictionnaire et celui où le minimum peut y être inscrit définitivement.

#### Solution

Pour `lmots` et `L` fixés, définissons $d(i)$ comme le coût minimal du **suffixe commençant en** $i$. Si la prochaine ligne commence en $j$, la ligne courante finit en $j-1$. Pour un paragraphe de $n$ mots, on a $d(n)=0$ et, pour les autres états :

$$d(i)=\min_{i<j\le n}\bigl(\operatorname{cout}(i,j-1)+d(j)\bigr).$$

`memo[i]` représentera la valeur de ce minimum. Une entrée déjà présente est utilisable immédiatement, y compris si sa valeur est nulle.

```python
def progd_memo(i, lmots, L, memo):
    if i in memo:
        return memo[i]

    meilleur = float("inf")
    for j in range(i + 1, len(lmots) + 1):
        ligne = cout(i, j - 1, lmots, L)
        suite = progd_memo(j, lmots, L, memo)
        d = ligne + suite
        if d < meilleur:
            meilleur = d

    memo[i] = meilleur
    return meilleur

def cout_optimal(m, L):
    memo = {len(m): 0}
    return progd_memo(0, m, L, memo)
```

L’initialisation extérieure traite le suffixe vide. Tous les appels partagent ensuite le **même dictionnaire**, si bien que la boucle d’un état n’est exécutée qu’une fois. Pour un autre paragraphe ou une autre largeur, on recrée le dictionnaire.

> [!PIEGE]
> Dans la boucle, appeler `algo_recursif` au lieu de `progd_memo` rendrait la mémorisation inopérante dans toutes les branches situées sous cet appel.

### Q24
> [!INDICATION]
> Pour la récursion naïve, compter les chemins qui peuvent conduire au même indice. Pour le bas en haut, compter les couples « début de ligne, début de la suivante ».

> [!INDICATION]
> Ouvrir le corps de `cout`. Le nombre d’additions nécessaires est-il le même pour un mot et pour dix mots ?

#### Solution

Soit $h=j-i$ le nombre de mots de la ligne essayée. Dans `cout(i, j - 1, lmots, L)`, la tranche sommée est `lmots[i:j]`. Cela demande $\Theta(h)$ additions ou soustractions en incluant les opérations constantes autour de `sum`. Même pour une ligne trop longue, le code effectue la somme avant le test de faisabilité.

**Récursion naïve.** Pour atteindre l’indice $i>0$ depuis 0, on peut passer par n’importe quel sous-ensemble des $i-1$ indices intermédiaires dans l’ordre croissant. Il y a donc $2^{i-1}$ appels à cet indice. Ils sont tous effectués, le code ne supprimant pas les branches dont une ligne est trop longue. En comptant aussi l’appel à 0, l’arbre contient $2^n$ appels.

Pour tenir compte du travail variable de `sum`, fixons $h$. Chaque appel d’indice compris entre 0 et $n-h$ essaie une fois une ligne de $h$ mots. Cela donne $2^{n-h}$ essais de cette longueur. Le nombre d’opérations est d’ordre **$\Theta(2^n)$**, car la somme pondérée vaut :

$$\sum_{h=1}^{n} h\,2^{n-h}=2^{n+1}-n-2.$$

**Bas en haut.** Le coût optimal `M[j]` est déjà calculé quand on traite `i`, car la boucle extérieure va de droite à gauche. Chaque couple de bornes n’est donc essayé qu’une fois. Pour une longueur $h$, il y a $n-h+1$ couples. La quantité qui donne l’ordre du travail devient :

$$\sum_{h=1}^{n} h(n-h+1)=\frac{n(n+1)(n+2)}{6}.$$

Ainsi **`progd_bashaut` est cubique, $\Theta(n^3)$, avec le `cout` fourni**, ce qui remplace une complexité exponentielle par une complexité polynomiale.

> [!METHODE]
> Distinguer le nombre d’états, le nombre de transitions et le coût d’une transition. Ici, si `P[k]` contient la somme des `k` premières longueurs, `P[j] - P[i]` remplace `sum(lmots[i:j])`. Ce prétraitement linéaire rend chaque transition constante et l’algorithme de bas en haut quadratique. Ce n’est pas la complexité du code imprimé.

### Q25
> [!INDICATION]
> Une entrée de `t` indique quoi faire **si** une ligne commence à cet indice. Comment trouver la prochaine entrée utile sans parcourir toute la liste `t` ?

#### Solution

Partons de `i = 0`. L’indice `j = t[i]` désigne le premier mot qui n’est pas sur la ligne : la tranche Python `mots[i:j]` a précisément les bonnes bornes. Il reste alors à reprendre en `j`.

```python
def lignes(mots, t, L):
    resultat = []
    i = 0
    while i < len(mots):
        j = t[i]
        assert i < j <= len(mots)
        resultat.append(mots[i:j])
        i = j
    return resultat
```

L’assertion exprime la progression assurée par une découpe valide. Pour un paragraphe vide, la boucle ne démarre pas et on renvoie `[]`. La largeur `L` figure dans la signature mais n’est plus nécessaire : toutes les décisions ont été prises.

- Dans le premier exemple, on suit $0\to2\to4\to5$, ce qui donne `["Ut", "enim"]`, puis `["ad", "minima"]`, puis `["veniam"]`.
- Dans le deuxième, les indices suivis sont $0\to2\to5\to6\to7\to9\to11$. Les valeurs de `t` aux indices non visités ne constituent pas d’autres lignes à produire.

> [!PIEGE]
> La version modifiée de `progd_bashaut` dans le sujet se termine par `return M[-1]`. Or `M[-1]` est `M[n]`, la valeur du suffixe vide. Pour renvoyer le coût optimal global il faut `M[0]`. Les décisions de `t`, écrites en place avant le `return`, restent exploitables.

### Q26
> [!INDICATION]
> Après avoir compté les lettres d’une ligne, combien de places reste-t-il à distribuer au total ? Ne pas soustraire deux fois les espaces obligatoires.

> [!INDICATION]
> Penser à un partage entier avec reste. Examiner à part le cas où il n’existe aucun intervalle entre deux mots.

#### Solution

Pour `k` mots, avec `k >= 2`, il y a `g = k - 1` intervalles. Le nombre **total** d’espaces à insérer est la différence entre `L` et la somme des longueurs des mots. La ligne étant admissible, ce nombre est au moins `g`. On divise le nombre d’espaces par `g` : le quotient va dans chaque intervalle, le reste est distribué à raison d’un espace supplémentaire dans chacun des premiers intervalles.

```python
def formatage(lignesdemots, L):
    texte = ""
    separateur = ""
    for mots in lignesdemots:
        texte = texte + separateur + mots[0]
        separateur = "\n"
        g = len(mots) - 1
        if g > 0:
            espaces = L
            for mot in mots:
                espaces = espaces - len(mot)
            q, r = espaces // g, espaces % g
            for i in range(g):
                nb = q
                if i < r:
                    nb = nb + 1
                texte = texte + " " * nb + mots[i + 1]
    return texte
```

Les tailles des intervalles diffèrent d’au plus 1 et leur somme est exactement `espaces`. Toute ligne de plusieurs mots atteint donc la marge droite, y compris la dernière si elle contient plusieurs mots. Pour une ligne d’un seul mot, on ne peut pas étirer un intervalle : on laisse le mot à gauche. Les listes de mots passées à cette fonction viennent de Q25, donc aucune ligne n’est vide ; un paragraphe vide donne la chaîne vide.

Avec `L = 10`, `ut` et `enim` doivent être séparés par quatre espaces, `ad` et `minima` par deux. La chaîne est :

```python
"ut    enim\nad  minima\nveniam"
```

> [!METHODE]
> Pour tester également le cas d’un reste non nul, prendre trois mots de deux lettres sur une ligne de longueur 9 : les deux intervalles doivent occuper trois places en tout. Ce test détecte une solution qui utiliserait le quotient en oubliant le reste.

## Bilan

Trois contrôles sont transposables à d’autres sujets :

1. **Préciser ce que représente un élément.** En SQL, compte-t-on une police ou un glyphe ? En Python, la liste en cours de construction contient-elle des points ou des multi-lignes ? Cette précision détermine la jointure ou la boucle à écrire.
2. **Tester les bornes sur le plus petit cas.** Un point isolé doit être encré, une hauteur d’un pixel doit occuper une rangée, et une lettre d’une colonne finit à l’abscisse où elle commence. Ces tests permettent de décider où intervient le `+1`.
3. **Séparer valeur, décision et reconstruction.** `M[i]` donne le coût du meilleur suffixe, `t[i]` mémorise le prochain début de ligne, et le formatage ne modifie plus les coupures. Pour analyser la durée du calcul, il reste à regarder non seulement combien de transitions sont essayées, mais aussi ce que coûte chacune.
