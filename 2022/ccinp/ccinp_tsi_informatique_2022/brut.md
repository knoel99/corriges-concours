# CCINP TSI — Informatique 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve d'informatique de la filière TSI (durée 3 heures, calculatrices interdites), composée de sept parties indépendantes et de 26 questions (Q1 à Q16, puis Q18 à Q27 — la partie V porte dans l'énoncé les numéros Q18, Q19, Q20). Le thème est la géolocalisation de photos : lecture des données exif (date, coordonnées GPS), placement des noms de photos sur une carte numérique avec le module `folium`, parcours de dossiers avec `os`, tri par insertion, puis interrogation d'une base SQLite.

- **Partie I — Géolocalisation de photos** : comparaison de chaînes et manipulation des extensions de fichiers (Q1–Q4).
- **Partie II — Lecture de données exif** : conversion des coordonnées GPS et filtrage horaire (Q5–Q7).
- **Partie III — Module Folium** : carte, markers, rectangle GPS et sélection de photos (Q8–Q15).
- **Partie IV — Ajout d'une ligne entre chaque marker** : lignes polygonales et tracé du rectangle (Q16–Q17).
- **Partie V — Recherche de photos dans un dossier** : `os.listdir` et parcours récursif (Q18–Q20).
- **Partie VI — Une fonction mystère et son application** : tri par insertion et script complet (Q21–Q22).
- **Partie VII — Interrogation de bases de données SQL** : requêtes sur les tables `Photos` et `Dir` (Q23–Q27).

Notions mobilisées : comparaison lexicographique des chaînes, slicing, tuples, listes, récursivité, modules `os` et `folium`, tri par insertion et sa complexité, SQL (`SELECT`, `WHERE`, `BETWEEN`, `COUNT`, jointures, `ORDER BY`).

## Partie I — Géolocalisation de photos

### Q1

#### Solution

`print(x > y)` affiche **`False`**.

La comparaison `x > y` entre deux chaînes de caractères est une comparaison **lexicographique**, caractère par caractère selon les codes Unicode : les deux chaînes ont le même préfixe `2020:06:12 21:`, puis on compare le caractère `1` (de `21:12:40`) au caractère `3` (de `21:32:40`) ; comme `1 < 3`, on a `x < y`, donc `x > y` vaut `False`.

Conséquence utile pour tout le sujet : le format de date exif `AAAA:MM:JJ HH:MM:SS`, à champs de largeur fixe, fait coïncider l'ordre chronologique et l'ordre lexicographique ; les dates exif pourront donc être comparées comme des chaînes (Q7, Q21).

### Q2

#### Solution

```python
def placeDuPoint(chaine):
    i = 0
    while chaine[i] != '.':
        i = i + 1
    return i
```

L'énoncé garantit que la chaîne contient une fois et une seule le caractère `.` (et ne commence pas par `.`), donc la boucle termine toujours. On pouvait aussi écrire directement `return chaine.index('.')`. Exemple : `placeDuPoint('devoir.ipynb')` retourne `6`.

### Q3

#### Solution

```python
def coupeExtension(chaine):
    return chaine[:placeDuPoint(chaine)]
```

Avec `placeDuPoint` (Q2), le slicing `chaine[:i]` conserve les caractères d'indices `0` à `i-1`, c'est-à-dire tout ce qui précède le point. Exemple : `coupeExtension('devoir.ipynb')` retourne `'devoir'`.

### Q4

#### Solution

```python
def jpgTohtml(nomFichier):
    return coupeExtension(nomFichier) + '.html'
```

On remplace l'extension du fichier (tout ce qui suit le point) par `.html`, le nom sans extension étant fourni par `coupeExtension` (Q3). Exemple : `jpgTohtml('photo.jpeg')` retourne `'photo.html'`.

## Partie II — Lecture de données exif

### Q5

#### Solution

```python
def convertTodecimale(t):
    d, m, s = t
    return d + m / 60 + s / 3600
```

D'après l'annexe 2 : 1 minute vaut $\frac{1}{60}$ degré et 1 seconde $\frac{1}{3600}$ degré. Le tuple `(36, 10, 11.78)` de l'exemple donne $36 + \frac{10}{60} + \frac{11.78}{3600} = 36{,}169939$.

### Q6

#### Solution

```python
def imageToGpsPoint(my_image):
    lat = convertTodecimale(my_image.gps_latitude)
    if my_image.gps_latitude_ref == 'S':
        lat = -lat
    long = convertTodecimale(my_image.gps_longitude)
    if my_image.gps_longitude_ref == 'W':
        long = -long
    return (lat, long)
```

Chaque coordonnée exif (degrés, minutes, secondes) est convertie en décimal (Q5), puis on applique le signe : négatif si la référence est `'S'` pour la latitude ou `'W'` pour la longitude, positif sinon (`'N'` ou `'E'`). La fonction retourne un `Point`, c'est-à-dire le tuple `(latitude, longitude)`. Exemple de l'annexe 2 : `(36,10,11.78)`, `(115,8,23.38)`, `'N'`, `'W'` donnent `(36.169939, -115.13983)`.

### Q7

#### Solution

```python
def listeAvantMidi(listePhotos):
    res = []
    for photo in listePhotos:
        heure = openImage(photo).datetime[11:19]
        if heure < '12:00:00':
            res.append(photo)
    return res
```

`my_image.datetime` est une chaîne de longueur 19 au format `AAAA:MM:JJ HH:MM:SS` à champs de largeur fixe : les caractères d'indices 11 à 18 forment l'heure `HH:MM:SS`. Par comparaison lexicographique (Q1), `heure < '12:00:00'` équivaut à « l'heure de prise de vue est strictement inférieure à midi ». Variante : `int(openImage(photo).datetime[11:13]) < 12`.

## Partie III — Module Folium

### Q8

#### Solution

```python
def carteVide(centre):
    return folium.Map(centre, zoom_start=20)
```

`folium.Map(location=centre, zoom_start=20)` crée une carte vide centrée sur le `Point` `centre`, avec un niveau de zoom initial de 20.

### Q9

#### Solution

```python
def transfertTocarte(carte, my_image, popupPasse):
    point = imageToGpsPoint(my_image)
    folium.Marker(point, popup=popupPasse).add_to(carte)
    return carte
```

On récupère le `Point` GPS de l'image (Q6), on ajoute à la carte un marker placé en ce point et nommé par la chaîne `popupPasse` via l'option `popup`, puis on retourne la carte modifiée.

### Q10

#### Solution

```python
def transfertListeTocarte(centre, listePhotos):
    carte = carteVide(centre)
    for photo in listePhotos:
        carte = transfertTocarte(carte, openImage(photo), photo)
    return carte
```

La carte est créée centrée sur `centre` (Q8) ; pour chaque photo de la liste, on ouvre son image exif et on ajoute un marker dont le popup est le nom de la photo (Q9). La fonction retourne la carte.

### Q11

#### Solution

```python
listePhotos = ['Venitian.jpeg', 'Bellagio.jpeg', 'Palazzo.png']
centre = imageToGpsPoint(openImage(listePhotos[0]))
carte = transfertListeTocarte(centre, listePhotos)
carte.save('Las Vegas.html')
```

La carte est centrée sur le `Point` GPS du **premier élément** de la liste (ouvert avec `openImage`), chaque nom de la liste devient le popup d'un marker (Q10), et la carte est sauvegardée sous le nom `Las Vegas.html` — l'extension `.html` est nécessaire pour obtenir une page web lisible.

### Q12

#### Solution

```python
def testRectangle(point1, point2):
    return point1[0] < point2[0] and point1[1] < point2[1]
```

Sur une carte, le coin inférieur gauche est le point le plus au sud et le plus à l'ouest, donc de plus petite latitude et de plus petite longitude ; le coin supérieur droit a les plus grandes latitude et longitude. `point1` et `point2` forment la diagonale d'un rectangle **non aplati** avec `point1` en coin inférieur gauche et `point2` en coin supérieur droit si et seulement si les deux coordonnées de `point1` sont strictement inférieures à celles de `point2` ; les inégalités strictes excluent le rectangle aplati. La fonction retourne le booléen correspondant.

### Q13

#### Solution

```python
def milieu(point1, point2):
    return ((point1[0] + point2[0]) / 2, (point1[1] + point2[1]) / 2)
```

Le milieu du segment a pour latitude la moyenne des latitudes et pour longitude la moyenne des longitudes ; la fonction retourne un `Point`.

### Q14

#### Solution

```python
def intRectangle(point, inf, sup):
    return inf[0] < point[0] < sup[0] and inf[1] < point[1] < sup[1]
```

Le point appartient à l'intérieur du rectangle si sa latitude et sa longitude sont strictement comprises entre celles de `inf` et de `sup` (rectangle non aplati, `inf` coin inférieur gauche, `sup` coin supérieur droit) ; les inégalités strictes signifient que **le bord est exclu**.

### Q15

#### Solution

```python
def listeTomap(listePhotos, inf, sup, titre):
    carte = carteVide(milieu(inf, sup))
    n = 0
    for photo in listePhotos:
        point = imageToGpsPoint(openImage(photo))
        if intRectangle(point, inf, sup):
            folium.Marker(point, popup=photo).add_to(carte)
            n = n + 1
    if n == 0:
        return False
    carte.save(titre + '.html')
    return carte
```

La carte est centrée sur le milieu du segment `inf`–`sup` (Q13) ; seules les photos dont le `Point` GPS est strictement à l'intérieur du rectangle (Q14) sont ajoutées, avec leur nom en popup. Si aucune photo n'a été ajoutée, la fonction retourne `False` ; sinon elle sauvegarde la carte sous le nom `titre + '.html'` et retourne la carte.

## Partie IV — Ajout d'une ligne entre chaque marker

### Q16

#### Solution

```python
def listeTomapLine(listePhotos, inf, sup, titre):
    carte = carteVide(milieu(inf, sup))
    coordinates = []
    for photo in listePhotos:
        point = imageToGpsPoint(openImage(photo))
        if intRectangle(point, inf, sup):
            folium.Marker(point, popup=photo).add_to(carte)
            coordinates.append(point)
    if len(coordinates) == 0:
        return False
    ligne = folium.PolyLine(locations=coordinates, weight=1, color='red')
    ligne.add_to(carte)
    carte.save(titre + '.html')
    return carte
```

Même sélection que `listeTomap` (Q15), mais on mémorise dans `coordinates` les `Point` des photos ajoutées, dans l'ordre de la liste ; si au moins une photo a été ajoutée, on trace une ligne polygonale **rouge, de largeur 1**, reliant chaque élément consécutif ajouté (`folium.PolyLine(locations=coordinates, weight=1, color='red')`), puis on sauvegarde la carte et on la retourne ; sinon on retourne `False`.

### Q17

#### Solution

```python
coordinates = [inf, inf2, sup, sup2, inf]
ligne = folium.PolyLine(locations=coordinates, weight=1, color='blue')
ligne.add_to(carte)
carte.save('monRectangle.html')
```

En supposant `carte` la carte construite à la question précédente : on y trace la ligne polygonale passant par les quatre sommets du rectangle donnés dans l'ordre `inf, inf2, sup, sup2`, refermée sur `inf` (le cinquième point), en **bleu** et d'épaisseur 1, puis on sauvegarde la carte sous le nom `monRectangle.html` (l'extension `.html` rend la page lisible par un navigateur).

## Partie V — Recherche de photos dans un dossier

### Q18

#### Solution

```python
photos = []
for mot in donnees:
    if '.' in mot:
        photos.append(mot)                  # mot est un fichier : c'est une photo
    else:
        photos = photos + os.listdir(mot)   # mot est un dossier ne contenant que des photos
```

Un nom de fichier contient le caractère `.`, un nom de dossier non : le test `'.' in mot` distingue les deux cas. Chaque dossier de `donnees` ne contenant que des photos, `os.listdir(mot)` retourne directement les noms de ses photos, qu'on concatène à la liste résultat. (Remarque : avec un `append` standard, qui n'ajoute qu'un seul élément, il faudrait écrire `photos.extend(os.listdir(mot))` ou `photos += os.listdir(mot)` ; le commentaire de l'annexe 1 qui décrit `append(liste)` comme ajoutant tous les éléments n'est pas le comportement standard de `append`.)

### Q19

#### Solution

Si `mot` ne contient pas de `.` (c'est un nom de dossier), le bloc s'exécute : `monDir` devient `'rep\\mot'` et `liste` reçoit le résultat de `os.listdir('rep\\mot')`, c'est-à-dire **la liste des noms des fichiers et des sous-dossiers contenus dans le dossier `mot`, lui-même situé dans `rep`**. Si `mot` contient un `.` (c'est un nom de fichier), le bloc est sauté : `liste` n'est pas modifiée par ce code (elle conserve sa valeur antérieure, si elle en avait une).

(Remarque : l'énoncé écrit `os.listedir`, faute de frappe pour `os.listdir`.)

### Q20

#### Solution

```python
def listerFichiers(dossier):
    liste = []
    for mot in os.listdir(dossier):
        if '.' in mot:
            liste.append(dossier + '\\' + mot)          # fichier : on garde le chemin complet
        else:
            liste = liste + listerFichiers(dossier + '\\' + mot)  # sous-dossier : appel récursif
    return liste
```

Parcours **récursif** de l'arborescence : chaque élément de `os.listdir(dossier)` est soit un fichier (présence de `.`), soit un sous-dossier (absence de `.`) ; dans ce second cas, on rappelle `listerFichiers` sur le chemin `dossier\\mot`. On retourne les **chemins complets** des fichiers (et non les seuls noms), ce qui permettra d'ouvrir chaque photo avec `openImage` dans le script de Q22, y compris celles des sous-dossiers.

## Partie VI — Une fonction mystère et son application

### Q21

#### Solution

1. **Type attendu** : une liste de chaînes de caractères, chaque chaîne étant le nom d'un fichier photo ouvrable par `openImage` — la boucle interne appelle `openImage(nom).datetime` et `openImage(liste[i-1]).datetime`. Concrètement : la liste des noms des photos d'un dossier, par exemple produite par `listerFichiers` (Q20).
2. **Boucle `# Question 2`** : tant que l'élément `nom = liste[x]` a une date exif strictement antérieure à celle de l'élément qui le précède dans la liste (`liste[i-1]`), on décale ce précédent d'une position vers la droite (`liste[i] = liste[i-1]` puis `i = i-1`) : on fait « remonter » `nom` pas à pas dans la partie de liste située avant lui.
3. **Test `# Question 3`** : lorsque `i` atteint 0, l'expression `liste[i-1]` désignerait `liste[-1]`, c'est-à-dire en Python le **dernier** élément de la liste (adressage d'indice négatif), ce qui fausserait la comparaison ; le `break` interrompt alors la boucle, et l'instruction suivante `liste[i] = nom` place `nom` en tête de liste, à sa place définitive.
4. **Algorithme** : le **tri par insertion** — on insère successivement chaque élément, du deuxième au dernier, à sa place dans la partie de liste déjà triée.
5. **Complexité** : dans le pire cas (liste triée par dates décroissantes), la $k$-ième insertion parcourt $k-1$ éléments, soit au total $1 + 2 + \dots + (n-1) = \frac{n(n-1)}{2}$ comparaisons et décalages : complexité en $O(n^2)$. Dans le meilleur cas (liste déjà triée par dates croissantes), chaque élément n'est comparé qu'à son prédécesseur : $O(n)$.
6. **Effet** : la fonction trie la liste **en place** par dates de prise de vue croissantes (ordre chronologique) et retourne la liste triée.

### Q22

#### Solution

Description du script ligne à ligne :

```python
nom = input("Nom dossier?")
```
demande à l'utilisateur le nom du dossier contenant les photos.

```python
liste = listerFichiers(nom)
```
`liste` reçoit la liste récursive de tous les fichiers contenus dans le dossier `nom` (Q20).

```python
liste = mysteryMachine(liste)
```
la liste est triée par date de prise de vue croissante (Q21) : `liste[0]` est la photo la plus ancienne du dossier.

```python
titre = jpgTohtml(liste[0])
```
le nom de la carte sera le nom de la plus ancienne photo, avec l'extension `.html` (Q4) — par exemple `Photo10.html`.

```python
carte = listeTomap(liste, inf, sup, titre)
```
crée la carte centrée sur le milieu du rectangle `inf`–`sup`, y ajoute (avec leur nom en popup) uniquement les photos dont le point GPS est strictement à l'intérieur du rectangle, et sauvegarde la carte sous `titre + '.html'` ; si aucune photo n'est dans le rectangle, `listeTomap` retourne `False`.

```python
coordinates = [inf, inf2, sup, sup2, inf]
aline = folium.PolyLine(locations=coordinates, weight=1, color='blue')
aline.add_to(carte)
carte.save(titre)
```
ajoute à la carte le rectangle bleu d'épaisseur 1 de diagonale `inf`–`sup`, puis sauvegarde la carte sous le nom `titre` (qui se termine déjà par `.html` grâce à Q4).

**En résumé** : le script produit une carte numérique nommée d'après la plus ancienne photo du dossier, centrée sur le rectangle `inf`–`sup`, sur laquelle figurent les noms des seules photos du dossier situées strictement à l'intérieur de ce rectangle, ce rectangle étant tracé en bleu. Limite du script : si aucune photo n'est dans le rectangle, `carte` vaut `False` et l'instruction `aline.add_to(carte)` échoue.

## Partie VII — Interrogation de bases de données SQL

### Q23

#### Solution

```sql
SELECT Nom, Latitude, Longitude
FROM Photos
WHERE Date = '2020/06/16';
```

### Q24

#### Solution

```sql
SELECT Nom
FROM Photos
WHERE Date = '2020/06/16'
  AND Latitude BETWEEN 35935 AND 35940;
```

`BETWEEN` est inclusif : les latitudes 35935 et 35940 sont acceptées. Les latitudes étant stockées en entiers dans la table, la comparaison se fait directement sur les entiers (la latitude réelle s'obtient en divisant par 10 000, inutile ici).

### Q25

#### Solution

```sql
SELECT COUNT(*)
FROM Dir
WHERE Dossier = 'C:\Images\Las Vegas\Bellagio';
```

La table `Dir` associe à chaque dossier les noms des photos qu'il contient : compter les lignes du dossier demandé donne le nombre de photos qui y sont situées. (Si l'on ne veut compter que les photos effectivement présentes dans la table `Photos`, on remplace le `FROM` par `FROM Dir JOIN Photos ON Dir.NomPhoto = Photos.Nom`.) Dans SQLite, le caractère `\` n'a pas de rôle particulier dans une chaîne littérale : `'C:\Images\Las Vegas\Bellagio'` est compris tel quel.

### Q26

#### Solution

```sql
SELECT Photos.Nom
FROM Photos
JOIN Dir ON Photos.Nom = Dir.NomPhoto
WHERE Photos.Date = '2020/06/17'
  AND Dir.Dossier = 'C:\Images\Las Vegas\Bellagio';
```

La date de prise de vue est dans `Photos`, le dossier dans `Dir` : la jointure sur les noms de photos (`Photos.Nom = Dir.NomPhoto`) permet de filtrer simultanément sur les deux tables.

### Q27

#### Solution

Principe : parmi les photos enregistrées dans le dossier `Bellagio` (table `Dir`), repérer celles qui n'ont **aucune correspondance dans la table `Photos`**, en se restreignant aux photos dont la date est comprise entre le 2020/06/15 et le 2020/06/21, et afficher ces photos absentes ordonnées par date. La jointure externe `LEFT JOIN` conserve justement les photos du dossier absentes de `Photos` (leur colonne `Date` vaut alors `NULL`) :

```python
dossier = 'C:\\Images\\Las Vegas\\Bellagio'

sql = ("SELECT Dir.NomPhoto, Photos.Date "
       "FROM Dir LEFT JOIN Photos ON Dir.NomPhoto = Photos.Nom "
       "WHERE Dir.Dossier = '" + dossier + "' "
       "AND (Photos.Date IS NULL "
       "OR (Photos.Date >= '2020/06/15' AND Photos.Date <= '2020/06/21')) "
       "ORDER BY Photos.Date")
lignes = requete_to_liste(sql)

manquantes = [ligne[0] for ligne in lignes if ligne[1] is None]
print(manquantes)
```

`requete_to_liste` (fonction donnée, définie précédemment dans le sujet) exécute la requête SQL passée en chaîne et retourne la liste des lignes `(NomPhoto, Date)` ; la clause `ORDER BY Photos.Date` ordonne le résultat par date croissante. On affiche enfin les noms des photos du dossier absentes de la base `Photos` (celles dont la date est `NULL` dans la jointure) : ce sont les photos « qui ne sont pas dans la base Photos ». Les photos absentes de `Photos` n'ayant pas de date dans la base, elles apparaissent sans date dans le résultat ordonné.

Variante en deux requêtes avec `requete_to_liste` :

```python
noms_dossier = requete_to_liste(
    "SELECT NomPhoto FROM Dir WHERE Dossier = '" + dossier + "'")
noms_base = requete_to_liste(
    "SELECT Nom FROM Photos WHERE Date >= '2020/06/15' AND Date <= '2020/06/21'")
manquantes = [n for n in noms_dossier if n not in noms_base]
print(manquantes)
```

## Bilan

- **Chaînes de caractères** (Q1–Q4) : la comparaison de chaînes est lexicographique — avec le format de date exif à champs fixes, elle coïncide avec l'ordre chronologique ; repérer un caractère et slicing (`chaine[:i]`) donnent le nom sans extension et le changement d'extension.
- **Données exif** (Q5–Q7) : conversion degrés/minutes/secondes en décimal avec signe selon la référence `N`/`S`/`E`/`W` ; filtrage horaire par comparaison de l'heure `HH:MM:SS` extraite par slicing.
- **folium** (Q8–Q17) : `folium.Map` centrée sur un `Point`, `folium.Marker` avec `popup`, `folium.PolyLine` pour les lignes ; rectangle GPS défini par sa diagonale `inf`–`sup`, appartenance stricte (bord exclu) ; sauvegarde en `.html`.
- **Parcours de dossiers** (Q18–Q20) : `os.listdir`, distinction fichier/dossier par la présence de `.`, récursivité pour lister tous les fichiers d'une arborescence.
- **Tri par insertion** (Q21) : insertion de chaque élément à sa place dans la partie triée, arrêt en tête de liste (`i == 0`) pour éviter l'indice `-1` ; complexité $O(n^2)$ au pire, $O(n)$ au mieux ; tri en place par date croissante.
- **SQL** (Q23–Q27) : `SELECT ... WHERE ...`, `BETWEEN` inclusif, `COUNT(*)`, jointure interne (`JOIN`) et jointure externe (`LEFT JOIN` ... `IS NULL` pour les absents), `ORDER BY` pour le tri par date.

Méthodes à retenir : comparer des dates exif comme des chaînes grâce au format fixe ; tester le type d'un élément de dossier par `'.' in nom` ; penser récursif pour parcourir une arborescence ; pour trouver les éléments d'une table absents d'une autre, penser à la jointure externe `LEFT JOIN` et au test `IS NULL`.
