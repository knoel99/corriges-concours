# CCINP TSI — Informatique 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/8eec677f66dbdb1f388111835af8e1cb2aaed062#diff-79e7cc04e49a53ab835333d12c5b79dedb9a6de5ca5f1be02fb10c71c5c07f1d) |

## Présentation du sujet

Épreuve d'informatique de la filière TSI (durée 3 heures, calculatrices interdites), composée de sept parties indépendantes et de 27 questions (Q1 à Q27). Le thème est la géolocalisation de photos : lecture des données exif (date, coordonnées GPS), placement des noms de photos sur une carte numérique avec le module `folium`, parcours de dossiers avec `os`, tri par insertion, puis interrogation d'une base SQLite.

- **Partie I — Géolocalisation de photos** : comparaison de chaînes et manipulation des extensions de fichiers (Q1–Q4).
- **Partie II — Lecture de données exif** : conversion des coordonnées GPS et filtrage horaire (Q5–Q7).
- **Partie III — Module Folium** : carte, markers, rectangle GPS et sélection de photos (Q8–Q15).
- **Partie IV — Ajout d'une ligne entre chaque marker** : lignes polygonales et tracé du rectangle (Q16–Q17).
- **Partie V — Recherche de photos dans un dossier** : `os.listdir` et parcours récursif (Q18–Q20).
- **Partie VI — Une fonction mystère et son application** : tri par insertion et script complet (Q21–Q22).
- **Partie VII — Interrogation de bases de données SQL** : requêtes sur les tables `Photos` et `Dir` (Q23–Q27).

Notions mobilisées : comparaison lexicographique des chaînes, slicing, tuples, listes, récursivité, modules `os` et `folium`, tri par insertion et sa complexité, SQL (`SELECT`, `WHERE`, `BETWEEN`, `COUNT`, jointure sur le nom des photos).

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

D'après l'annexe 2 : 1 minute vaut $\frac{1}{60}$ degré et 1 seconde $\frac{1}{3600}$ degré. Le tuple `(36, 10, 11.78)` de l'exemple donne $36 + \frac{10}{60} + \frac{11{,}78}{3600} \approx 36{,}169939$.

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

Chaque coordonnée exif (degrés, minutes, secondes) est convertie en décimal (Q5), puis on applique le signe : négatif si la référence est `'S'` pour la latitude ou `'W'` pour la longitude, positif sinon (`'N'` ou `'E'`). La fonction retourne un `Point`, c'est-à-dire le tuple `(latitude, longitude)`. Exemple de l'annexe 2 : `(36,10,11.78)`, `(115,8,23.38)`, `'N'`, `'W'` donnent, après arrondi, `(36.169939, -115.13983)`.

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
def transfertTocarte(carte, my_image, popupPassé):
    point = imageToGpsPoint(my_image)
    folium.Marker(point, popup=popupPassé).add_to(carte)
    return carte
```

On récupère le `Point` GPS de l'image (Q6), on ajoute à la carte un marker placé en ce point et nommé par la chaîne `popupPassé` via l'option `popup`, puis on retourne la carte modifiée.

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
# Exemple de liste non vide : listePhotos = ['Venitian.jpeg', 'Bellagio.jpeg', 'Palazzo.png']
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
    if len(coordinates) >= 2:
        ligne = folium.PolyLine(locations=coordinates, weight=1, color='red')
        ligne.add_to(carte)
    carte.save(titre + '.html')
    return carte
```

Même sélection que `listeTomap` (Q15), mais on mémorise dans `coordinates` les `Point` des photos ajoutées, dans l'ordre de la liste ; si la liste est vide, on retourne `False`. Dès deux points, on les relie dans cet ordre par une ligne polygonale **rouge, de largeur 1**. On sauvegarde et retourne la carte même avec un seul marker.

### Q17

#### Solution

```python
carte = listeTomapLine(listePhotos, inf, sup, titre)
if carte is not False:
    inf2 = (inf[0], sup[1])
    sup2 = (sup[0], inf[1])
    coordinates = [inf, inf2, sup, sup2, inf]
    ligne = folium.PolyLine(locations=coordinates, weight=1, color='blue')
    ligne.add_to(carte)
    carte.save('monRectangle.html')
```

Si Q16 a produit une carte, on y trace la ligne polygonale passant par les quatre sommets du rectangle donnés dans l'ordre `inf, inf2, sup, sup2`, refermée sur `inf` (le cinquième point), en **bleu** et d'épaisseur 1, puis on sauvegarde la carte sous le nom `monRectangle.html` (l'extension `.html` rend la page lisible par un navigateur).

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

Tel qu'imprimé, le script ne s'exécute pas. Dans `'\'`, la barre oblique inverse échappe l'apostrophe finale, ce qui provoque une `SyntaxError`. Même après correction de cette chaîne, `os.listedir` provoquerait une `AttributeError` si le bloc était exécuté. On corrige donc le bloc comme suit.

```python
monDir = 'rep'
if '.' not in mot:
    monDir = monDir + '\\' + mot
    liste = os.listdir(monDir)
```

Si `mot` est un dossier, par exemple `'vacances'`, `monDir` devient `'rep\\vacances'`. `liste` contient **les noms des fichiers et des sous-dossiers directement contenus dans ce dossier**. Si `mot` est un fichier, le bloc est sauté et `liste` garde sa valeur antérieure ou reste indéfinie.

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

1. **Type attendu** : une liste de chaînes de caractères, chaque chaîne étant le nom ou le chemin d'un fichier photo ouvrable par `openImage` et doté d'une date exif au format `AAAA:MM:JJ HH:MM:SS` — la boucle interne appelle `openImage(nom).datetime` et `openImage(liste[i-1]).datetime`. Concrètement : la liste des noms des photos d'un dossier, par exemple produite par `listerFichiers` (Q20).
2. **Boucle `# Question 2`** — On a mémorisé `liste[x]` dans `nom`. Le préfixe `liste[:x]` est trié au début du tour, ce qui est vrai initialement pour un seul élément. Tant que `liste[i-1]` est plus récent que `nom`, on le décale d'une case vers la droite et on décrémente `i`. À la sortie, `liste[i] = nom` rend le préfixe `liste[:x+1]` trié.
3. **Test `# Question 3`** : lorsque `i` atteint 0, l'expression `liste[i-1]` désignerait `liste[-1]`, c'est-à-dire en Python le **dernier** élément de la liste (adressage d'indice négatif), ce qui fausserait la comparaison ; le `break` interrompt alors la boucle, et l'instruction suivante `liste[i] = nom` place `nom` en tête du préfixe trié. Une insertion ultérieure peut encore le décaler.
4. **Algorithme** : le **tri par insertion** — on insère successivement chaque élément, du deuxième au dernier, à sa place dans la partie de liste déjà triée.
5. **Complexité** — Pour $n$ photos, on compte les comparaisons de dates en supposant chaque lecture exif de coût constant. Dans le pire cas (dates strictement décroissantes), l'élément d'indice $x$ est comparé à ses $x$ prédécesseurs, tous décalés. Le total est $1 + 2 + \dots + (n-1) = \frac{n(n-1)}{2}$ comparaisons, soit $O(n^2)$. Dans le meilleur cas (liste déjà triée), une comparaison par tour suffit, soit $O(n)$.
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
la liste est triée par date de prise de vue croissante (Q21). Si elle est vide, l'accès à `liste[0]` à la ligne suivante provoque une `IndexError`.

```python
titre = jpgTohtml(liste[0])
```
le chemin de la plus ancienne photo prend l'extension `.html` (Q4), par exemple `Photos\Photo10.html`. Cette photo peut se trouver hors du rectangle.

```python
carte = listeTomap(liste, inf, sup, titre)
```
`listeTomap` centre la carte sur le milieu du rectangle `inf`–`sup` et ajoute les seules photos strictement à l'intérieur, avec leur chemin en popup. Dès qu'au moins une photo est retenue, la fonction sauvegarde une première carte sans le contour sous `titre + '.html'`, ici `Photos\Photo10.html.html`. Si aucune photo n'est retenue, `listeTomap` retourne `False` sans sauvegarder.

```python
coordinates = [inf, inf2, sup, sup2, inf]
aline = folium.PolyLine(locations=coordinates, weight=1, color='blue')
aline.add_to(carte)
carte.save(titre)
```
sur la carte obtenue, ces lignes ajoutent le rectangle bleu d'épaisseur 1 de diagonale `inf`–`sup`, puis enregistrent cette seconde version sous `titre`, ici `Photos\Photo10.html`.

**En résumé**, si la sélection est non vide, les deux cartes portent les mêmes marqueurs. Seule la seconde montre le contour bleu du rectangle. Si la liste est non vide mais qu'aucune photo n'est dans le rectangle, `carte` vaut `False` et l'instruction `aline.add_to(carte)` échoue.

## Partie VII — Interrogation de bases de données SQL

### Q23

#### Solution

```sql
SELECT Nom, Latitude / 10000.0 AS Latitude, Longitude / 10000.0 AS Longitude
FROM Photos
WHERE Date = '2020/06/16';
```

On divise par `10000.0` pour obtenir les coordonnées en degrés et éviter la division entière dans SQLite. Pour les valeurs brutes de l'annexe 3, la première ligne devient `SELECT Nom, Latitude, Longitude`.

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

Les Q25 à Q27 écrivent `Las Vegas`, tandis que l'annexe 3 indique `LasVegas`. On retient la graphie de l'annexe et on interprète `C :` comme `C:`. L'égalité SQL exige la chaîne exacte stockée dans `Dir.Dossier`. Si elle contient l'espace entre `Las` et `Vegas`, il faut le conserver dans les trois questions.

```sql
SELECT COUNT(*)
FROM Dir
WHERE Dossier = 'C:\Images\LasVegas\Bellagio';
```

La table `Dir` associe à chaque dossier les noms des photos qu'il contient : compter les lignes du dossier demandé donne le nombre de photos qui y sont situées. (Si l'on ne veut compter que les photos effectivement présentes dans la table `Photos`, on remplace le `FROM` par `FROM Dir JOIN Photos ON Dir.NomPhoto = Photos.Nom`.) Dans SQLite, le caractère `\` n'a pas de rôle particulier dans une chaîne littérale. `'C:\Images\LasVegas\Bellagio'` est compris tel quel.

### Q26

#### Solution

```sql
SELECT Photos.Nom
FROM Photos
JOIN Dir ON Photos.Nom = Dir.NomPhoto
WHERE Photos.Date = '2020/06/17'
  AND Dir.Dossier = 'C:\Images\LasVegas\Bellagio';
```

La date de prise de vue est dans `Photos`, le dossier dans `Dir` : la jointure sur les noms de photos (`Photos.Nom = Dir.NomPhoto`) permet de filtrer simultanément sur les deux tables.

### Q27

#### Solution

`Dir` ne donne aucune date et une photo absente de `Photos` n'y a pas de ligne. **Les seules tables ne permettent donc ni de filtrer ni de trier les photos manquantes par date.** On suppose que les fichiers du dossier sont accessibles et que leur date exif est renseignée.

On reprend la graphie du chemin retenue en Q25. Comme dans l'annexe 3, on suppose que les deux tables identifient chaque photo par son nom sans extension, par exemple `Photo10` pour `Photo10.jpg`.

```python
dossier = 'C:\\Images\\LasVegas\\Bellagio'
noms_dossier = requete_to_liste(
    "SELECT NomPhoto FROM Dir WHERE Dossier = '" + dossier + "'")
noms_base = requete_to_liste("SELECT Nom FROM Photos")

prefixe = dossier + '\\'
manquantes = []
for fichier in os.listdir(dossier):
    nom = coupeExtension(fichier)
    if nom in noms_dossier and nom not in noms_base:
        chemin = prefixe + fichier
        jour = openImage(chemin).datetime[:10]
        if '2020:06:15' <= jour <= '2020:06:21':
            manquantes.append(chemin)

chemins_tries = mysteryMachine(manquantes)
print([coupeExtension(chemin[len(prefixe):]) for chemin in chemins_tries])
```

Les dix premiers caractères de la date exif donnent le jour au format `AAAA:MM:JJ`. Le test inclut donc toute la journée du 21 juin. Le tri de Q21 utilise ensuite la date et l'heure complètes. L'affichage de `[]` signifie que toutes les photos du dossier prises pendant la période figurent dans `Photos`. Si les deux tables conservent les extensions, il suffit de retirer les deux appels à `coupeExtension` en gardant leurs arguments.

## Bilan

- **Chaînes de caractères** (Q1–Q4) : la comparaison de chaînes est lexicographique — avec le format de date exif à champs fixes, elle coïncide avec l'ordre chronologique ; repérer un caractère et slicing (`chaine[:i]`) donnent le nom sans extension et le changement d'extension.
- **Données exif** (Q5–Q7) : conversion degrés/minutes/secondes en décimal avec signe selon la référence `N`/`S`/`E`/`W` ; filtrage horaire par comparaison de l'heure `HH:MM:SS` extraite par slicing.
- **folium** (Q8–Q17) : `folium.Map` centrée sur un `Point`, `folium.Marker` avec `popup`, `folium.PolyLine` pour les lignes ; rectangle GPS défini par sa diagonale `inf`–`sup`, appartenance stricte (bord exclu) ; sauvegarde en `.html`.
- **Parcours de dossiers** (Q18–Q20) : `os.listdir`, distinction fichier/dossier par la présence de `.`, récursivité pour lister tous les fichiers d'une arborescence.
- **Tri par insertion** (Q21) : insertion de chaque élément à sa place dans la partie triée, arrêt en tête de liste (`i == 0`) pour éviter l'indice `-1` ; complexité $O(n^2)$ au pire, $O(n)$ au mieux ; tri en place par date croissante.
- **SQL** (Q23–Q27) : `SELECT ... WHERE ...`, `BETWEEN` inclusif, `COUNT(*)`, jointure interne (`JOIN`) sur le nom, puis comparaison des listes de noms en Python pour identifier les photos manquantes.

Méthodes à retenir : comparer des dates exif comme des chaînes grâce au format fixe ; tester le type d'un élément de dossier par `'.' in nom` ; penser récursif pour parcourir une arborescence ; pour dater les photos absentes de `Photos`, lire les données exif des fichiers.
