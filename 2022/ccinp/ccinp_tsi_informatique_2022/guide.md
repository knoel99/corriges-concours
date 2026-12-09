# CCINP TSI — Informatique 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve d'informatique de la filière TSI, durée 3 heures, calculatrices interdites. Le sujet comporte **sept parties indépendantes** et **26 questions** (Q1 à Q16, puis Q18 à Q27 — dans l'énoncé, la partie V porte les numéros Q18, Q19, Q20). Thème unique : la **géolocalisation de photos** — lire les données exif d'un fichier photo (date de prise de vue, coordonnées GPS), placer les noms des photos sur une carte numérique avec le module `folium`, parcourir des dossiers avec `os`, trier, puis interroger une base SQLite avec SQL.

- **Partie I — Géolocalisation de photos** (Q1–Q4) : chaînes de caractères, comparaison lexicographique, extension d'un nom de fichier. Questions très abordables, à ne pas manquer.
- **Partie II — Lecture de données exif** (Q5–Q7) : conversion degrés/minutes/secondes → décimal signé, type `Point`, filtrage horaire. Relier chaque question à l'annexe 2.
- **Partie III — Module Folium** (Q8–Q15) : le cœur du sujet. Création de carte, markers avec popup, rectangle GPS (diagonale `inf`–`sup`), tests d'appartenance, sauvegarde en `.html`. Les fonctions des premières questions sont réutilisées ensuite : les écrire proprement dès le départ.
- **Partie IV — Lignes entre markers** (Q16–Q17) : `folium.PolyLine`, tracé du rectangle.
- **Partie V — Recherche de photos dans un dossier** (Q18–Q20) : `os.listdir`, distinction fichier/dossier, récursivité.
- **Partie VI — Fonction mystère** (Q21–Q22) : reconnaître un tri par insertion, analyser sa boucle interne et sa complexité, puis lire un script d'application.
- **Partie VII — SQL** (Q23–Q27) : requêtes simples puis jointures sur les tables `Photos` et `Dir` (annexe 3).

Notions du programme mobilisées : chaînes (comparaison, slicing, parcours), tuples, listes, récursivité, dictionnaire implicite du module `os` (`listdir`), bibliothèque `folium`, tri par insertion et complexité, bases de données SQL (sélection, filtre, jointure interne et externe, agrégat `COUNT`, tri).

Questions abordables à ne pas laisser passer : Q1–Q4, Q5, Q8, Q12–Q14, Q18, Q23–Q25. Questions plus délicates : Q7 (slicing de la date), Q15–Q16 (valeur de retour `False`), Q20 (récursivité et chemins), Q21 (analyse de la boucle interne), Q22 (lecture globale), Q27 (jointure externe). Gestion du temps : environ 20–25 minutes par partie, en commençant par les parties I, II, III et VII.

## Partie I — Géolocalisation de photos

Rappel de cours : en Python, comparer deux chaînes avec `>` compare leurs caractères un par un selon leur code Unicode, dès le premier caractère différent (comparaison lexicographique). Le slicing `chaine[i:j]` renvoie la sous-chaîne des indices `i` à `j-1` ; `chaine[:i]` va du début jusqu'à l'indice `i-1` inclus.

### Q1

> [!INDICATION]
> Une comparaison de chaînes en Python n'est pas une comparaison de nombres : elle est caractère par caractère. Où les deux chaînes cessent-elles d'être identiques ?

> [!INDICATION]
> Le format de date `AAAA:MM:JJ HH:MM:SS` a des champs de largeur fixe : que peut-on dire de l'ordre lexicographique des dates dans ce format ?

#### Solution

`print(x > y)` affiche **`False`**.

Les deux chaînes ont le même préfixe `2020:06:12 21:` ; au premier caractère différent, on compare `1` (de `21:12:40`) et `3` (de `21:32:40`) : comme `1 < 3` dans l'ordre des caractères, on a `x < y`, donc `x > y` vaut `False`.

Conséquence : le format exif des dates, à champs de largeur fixe, fait coïncider ordre lexicographique et ordre chronologique. C'est ce qui permettra de comparer des dates exif comme de simples chaînes (Q7 et Q21).

> [!METHODE]
> Dès qu'un format de date est à champs de largeur fixe (`AAAA:MM:JJ HH:MM:SS`), on peut trier et comparer les dates par simples comparaisons de chaînes, sans les convertir.

### Q2

> [!INDICATION]
> Parcourir la chaîne caractère par caractère jusqu'au caractère cherché, en mémorisant l'indice courant.

#### Solution

```python
def placeDuPoint(chaine):
    i = 0
    while chaine[i] != '.':
        i = i + 1
    return i
```

L'énoncé garantit une fois et une seule le caractère `.` dans la chaîne (qui ne commence pas par `.`), donc la boucle termine. On accepte aussi `return chaine.index('.')`. Exemple : `placeDuPoint('devoir.ipynb')` retourne `6`.

### Q3

> [!INDICATION]
> Réutiliser `placeDuPoint` (les fonctions créées dans une question peuvent être utilisées ensuite) et un slicing qui s'arrête avant le point.

#### Solution

```python
def coupeExtension(chaine):
    return chaine[:placeDuPoint(chaine)]
```

`chaine[:i]` conserve les indices `0` à `i-1` : tout ce qui précède le point. `coupeExtension('devoir.ipynb')` retourne `'devoir'`.

### Q4

> [!INDICATION]
> Combiner `coupeExtension` et la concaténation pour remplacer l'extension par `.html`.

#### Solution

```python
def jpgTohtml(nomFichier):
    return coupeExtension(nomFichier) + '.html'
```

`jpgTohtml('photo.jpeg')` retourne `'photo.html'`.

> [!PIEGE]
> Ne pas chercher à isoler l'ancienne extension (`.jpg`, `.jpeg`, `.png`…) : l'énoncé ne fixe pas la liste des extensions, il suffit de couper au point et de recoller `.html`.

## Partie II — Lecture de données exif

Rappel de cours (annexe 2) : `openImage(nom)` renvoie un objet dont on lit `my_image.datetime` (chaîne de longueur 19, format `AAAA:MM:JJ HH:MM:SS`), `my_image.gps_latitude` et `my_image.gps_longitude` (tuples de trois nombres degrés, minutes, secondes), ainsi que `gps_latitude_ref` (`'N'`/`'S'`) et `gps_longitude_ref` (`'E'`/`'W'`). Conversion : 1 minute = $\frac{1}{60}$ degré, 1 seconde = $\frac{1}{3600}$ degré ; le signe est négatif pour `'S'` et `'W'`. Un `Point` est un tuple `(latitude, longitude)` de deux flottants signés.

### Q5

> [!INDICATION]
> Décomposer le tuple en ses trois composantes, puis appliquer la règle de conversion de l'annexe 2 (minutes en 1/60, secondes en 1/3600).

#### Solution

```python
def convertTodecimale(t):
    d, m, s = t
    return d + m / 60 + s / 3600
```

Exemple de l'annexe 2 : `(36, 10, 11.78)` donne $36 + \frac{10}{60} + \frac{11.78}{3600} = 36{,}169939$.

### Q6

> [!INDICATION]
> Convertir latitude et longitude avec `convertTodecimale`, puis appliquer le signe donné par les champs `_ref` (`'S'` et `'W'` rendent la valeur négative).

> [!INDICATION]
> Le résultat attendu est un `Point`, c'est-à-dire un tuple `(latitude, longitude)`.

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

Exemple de l'annexe 2 : `(36,10,11.78)`, `(115,8,23.38)`, `'N'`, `'W'` donnent `(36.169939, -115.13983)`.

> [!PIEGE]
> Ne pas oublier le signe : Las Vegas est en latitude Nord (positive) mais en longitude Ouest (négative), d'où la longitude $-115{,}13983$ de l'exemple.

### Q7

> [!INDICATION]
> La date exif a un format à champs fixes : à quels indices se trouvent `HH:MM:SS` ? Extraire cette sous-chaîne par slicing.

> [!INDICATION]
> « Avant midi » se teste par une comparaison de chaînes avec `'12:00:00'`, puisque l'ordre lexicographique coïncide avec l'ordre chronologique (Q1).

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

`datetime` est de la forme `AAAA:MM:JJ HH:MM:SS` (longueur 19) : les indices 11 à 18 forment `HH:MM:SS`. La comparaison `heure < '12:00:00'` sélectionne les photos prises strictement avant 12:00:00. Variante : `int(openImage(photo).datetime[11:13]) < 12`.

> [!METHODE]
> Pour extraire un champ d'une chaîne à format fixe, compter les positions depuis le début (ici l'heure commence au 12-ème caractère, indice 11) et utiliser le slicing.

## Partie III — Module Folium

Rappel de cours : `folium.Map(location=centre, zoom_start=20)` crée une carte vide centrée sur le tuple `(latitude, longitude)` ; `folium.Marker(point, popup='nom').add_to(carte)` ajoute un marker nommé ; `carte.save('nom.html')` sauvegarde la carte en une page web. Un `Point` est un tuple `(latitude, longitude)` de flottants signés. Sur une carte, le coin inférieur gauche d'un rectangle est le point de plus petite latitude et de plus petite longitude.

### Q8

> [!INDICATION]
> Une seule ligne : créer la carte avec `folium.Map` centrée sur `centre`, avec l'option de zoom demandée.

#### Solution

```python
def carteVide(centre):
    return folium.Map(centre, zoom_start=20)
```

### Q9

> [!INDICATION]
> Récupérer le `Point` GPS de l'image avec la fonction de la partie II, puis ajouter un marker à cette coordonnée avec l'option `popup`.

> [!INDICATION]
> La fonction retourne la carte modifiée : ne pas oublier le `return`.

#### Solution

```python
def transfertTocarte(carte, my_image, popupPasse):
    point = imageToGpsPoint(my_image)
    folium.Marker(point, popup=popupPasse).add_to(carte)
    return carte
```

### Q10

> [!INDICATION]
> Créer la carte centrée sur `centre` avec `carteVide`, puis boucler sur la liste de photos en appelant `transfertTocarte` avec le nom de la photo comme popup.

#### Solution

```python
def transfertListeTocarte(centre, listePhotos):
    carte = carteVide(centre)
    for photo in listePhotos:
        carte = transfertTocarte(carte, openImage(photo), photo)
    return carte
```

Chaque popup a pour nom le nom de la photo ajouté à la carte ; la fonction retourne la carte créée.

### Q11

> [!INDICATION]
> Le centre est le `Point` GPS du premier élément de la liste : l'ouvrir avec `openImage` et convertir avec la fonction de Q6. Puis réutiliser la fonction de Q10 et sauvegarder.

> [!INDICATION]
> Le nom de sauvegarde demandé est `Las Vegas` : quelle extension faut-il ajouter pour une page web lisible ?

#### Solution

```python
listePhotos = ['Venitian.jpeg', 'Bellagio.jpeg', 'Palazzo.png']
centre = imageToGpsPoint(openImage(listePhotos[0]))
carte = transfertListeTocarte(centre, listePhotos)
carte.save('Las Vegas.html')
```

### Q12

> [!INDICATION]
> point1 est le coin inférieur gauche et point2 le coin supérieur droit d'un rectangle non aplati : quelles inégalités strictes relient leurs latitudes et leurs longitudes ?

#### Solution

```python
def testRectangle(point1, point2):
    return point1[0] < point2[0] and point1[1] < point2[1]
```

Le coin inférieur gauche est le plus au sud (plus petite latitude) et le plus à l'ouest (plus petite longitude) ; le coin supérieur droit a les plus grandes coordonnées. Les inégalités strictes assurent que le rectangle n'est pas aplati. La fonction retourne `True` si et seulement si c'est le cas.

### Q13

> [!INDICATION]
> Le milieu d'un segment a pour coordonnées les moyennes des coordonnées des extrémités.

#### Solution

```python
def milieu(point1, point2):
    return ((point1[0] + point2[0]) / 2, (point1[1] + point2[1]) / 2)
```

La fonction retourne un `Point`.

### Q14

> [!INDICATION]
> « Appartenir au rectangle, bord exclu » se traduit par des inégalités strictes sur la latitude et sur la longitude entre celles de `inf` et de `sup`.

#### Solution

```python
def intRectangle(point, inf, sup):
    return inf[0] < point[0] < sup[0] and inf[1] < point[1] < sup[1]
```

Les inégalités strictes traduisent l'exclusion du bord.

> [!PIEGE]
> Ne pas confondre avec Q12 : ici on teste un troisième point, pas la validité du rectangle formé par deux points.

### Q15

> [!INDICATION]
> Assembler les fonctions précédentes : carte centrée sur le milieu de `inf`–`sup`, boucle sur les photos, test d'appartenance au rectangle, marker avec le nom en popup.

> [!INDICATION]
> Compter les markers ajoutés : si le compteur est nul, retourner `False` ; sinon sauvegarder avec l'extension `.html` et retourner la carte.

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

> [!METHODE]
> Pour « retourner `False` si rien n'a été ajouté, sinon sauvegarder et retourner la carte », un compteur d'éléments ajoutés (ou la longueur d'une liste de points retenus) fait l'affaire.

## Partie IV — Ajout d'une ligne entre chaque marker

Rappel de cours : `folium.PolyLine(locations=coordinates, weight=2, color='blue')` trace une ligne polygonale passant par les points de la liste `coordinates` (des tuples `(latitude, longitude)`), d'épaisseur `weight` et de couleur `color` ; `.add_to(carte)` l'ajoute à la carte.

### Q16

> [!INDICATION]
> Reprendre la structure de `listeTomap`, mais mémoriser dans une liste les `Point` des photos effectivement ajoutées, dans l'ordre de parcours de la liste.

> [!INDICATION]
> Si cette liste est vide, retourner `False` ; sinon tracer une `folium.PolyLine` rouge de largeur 1 sur ces points, sauvegarder et retourner la carte.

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

La ligne relie chaque élément consécutif ajouté, suivant l'ordre d'apparition des noms dans la liste.

### Q17

> [!INDICATION]
> Sur la carte précédente, ajouter une `folium.PolyLine` passant par les cinq points fournis (le rectangle refermé sur son premier sommet), en bleu et épaisseur 1, puis sauvegarder.

> [!INDICATION]
> Le nom de sauvegarde demandé est `monRectangle` ; penser à l'extension `.html` pour une page web.

#### Solution

```python
coordinates = [inf, inf2, sup, sup2, inf]
ligne = folium.PolyLine(locations=coordinates, weight=1, color='blue')
ligne.add_to(carte)
carte.save('monRectangle.html')
```

## Partie V — Recherche de photos dans un dossier

Rappel de cours : `os.listdir(chemin)` renvoie la liste des noms des fichiers **et** des sous-dossiers du dossier désigné. Pour descendre dans un sous-dossier, on concatène les noms avec le séparateur `\` (exemple : `'Photos\\Photos2019'`). Dans tout le sujet, un nom de fichier contient une fois et une seule le caractère `.`, et un nom de dossier ne contient pas ce caractère : le test `'.' in mot` distingue donc un fichier d'un dossier.

### Q18

> [!INDICATION]
> Parcourir `donnees` ; distinguer fichier et dossier par la présence de `.` dans le nom.

> [!INDICATION]
> Un dossier de la liste ne contient que des photos : `os.listdir` sur ce dossier renvoie directement les noms de ses photos. Comment ajouter tous les éléments d'une liste à une autre ?

#### Solution

```python
photos = []
for mot in donnees:
    if '.' in mot:
        photos.append(mot)                  # mot est un fichier : c'est une photo
    else:
        photos = photos + os.listdir(mot)   # mot est un dossier de photos
```

(Remarque : avec un `append` standard, qui n'ajoute qu'un seul élément, il faudrait `photos.extend(os.listdir(mot))` ou `photos += os.listdir(mot)` ; le commentaire de l'annexe 1 qui décrit `append(liste)` comme ajoutant tous les éléments n'est pas le comportement standard de `append`.)

### Q19

> [!INDICATION]
> Lire le code comme une exécution pas à pas : que vaut `monDir` après la concaténation, et que renvoie `os.listdir` sur ce chemin ?

> [!INDICATION]
> Ne pas oublier le cas où le test est faux : que se passe-t-il pour `liste` ?

#### Solution

Si `mot` ne contient pas de `.` (nom de dossier), le bloc s'exécute : `monDir` devient `'rep\\mot'` et `liste` reçoit `os.listdir('rep\\mot')`, c'est-à-dire **la liste des noms des fichiers et des sous-dossiers contenus dans le dossier `mot` situé dans `rep`**. Si `mot` contient un `.` (nom de fichier), le bloc est sauté et `liste` n'est pas modifiée (elle garde sa valeur antérieure, si elle en avait une).

(Remarque : l'énoncé écrit `os.listedir`, faute de frappe pour `os.listdir`.)

> [!PIEGE]
> Ne pas oublier le `else` implicite : quand `'.' in mot` est vrai, `liste` n'est pas touchée par ce extrait.

### Q20

> [!INDICATION]
> C'est un parcours d'arborescence : traiter chaque élément de `os.listdir(dossier)`, et pour un sous-dossier, rappeler la fonction sur le chemin complété (récursivité).

> [!INDICATION]
> Pour que les fichiers restent ouvrables ensuite (Q22 ouvre chaque élément avec `openImage`), renvoyer de préférence les chemins complets `dossier\\mot`, pas seulement les noms.

#### Solution

```python
def listerFichiers(dossier):
    liste = []
    for mot in os.listdir(dossier):
        if '.' in mot:
            liste.append(dossier + '\\' + mot)                 # fichier
        else:
            liste = liste + listerFichiers(dossier + '\\' + mot)  # sous-dossier
    return liste
```

La fonction retourne la liste de tous les fichiers contenus dans le dossier, y compris dans ses sous-dossiers, sous forme de chemins complets.

> [!METHODE]
> Parcours récursif d'une arborescence de dossiers : une fonction qui s'appelle elle-même sur chaque sous-dossier, avec les fichiers comme cas de base. C'est le schéma standard à retenir.

## Partie VI — Une fonction mystère et son application

### Q21

> [!INDICATION]
> Pour le type attendu, repérer quelles fonctions le corps de `mysteryMachine` applique aux éléments de la liste : que doit donc être chaque élément ?

> [!INDICATION]
> Pour la boucle interne : que fait concrètement chaque itération (`liste[i] = liste[i-1]`, `i = i-1`) ? Quelle condition d'arrêt ?

> [!INDICATION]
> Pourquoi le test `if i == 0: break` est-il indispensable ? Que désignerait `liste[i-1]` si `i` valait 0 en Python ?

> [!INDICATION]
> Reconnaître l'algorithme : on insère chaque élément à sa place dans la partie déjà triée de la liste. Et pour la complexité, compter les comparaisons dans le pire cas (liste en ordre inverse).

#### Solution

1. **Type attendu** : une liste de chaînes de caractères, chaque chaîne étant le nom d'un fichier photo ouvrable par `openImage` (la boucle appelle `openImage(nom).datetime` et `openImage(liste[i-1]).datetime`) — concrètement la liste des noms des photos d'un dossier, produite par exemple par `listerFichiers` (Q20).
2. **Boucle `# Question 2`** : tant que `nom = liste[x]` a une date exif strictement antérieure à celle de `liste[i-1]`, on décale ce précédent d'une position vers la droite (`liste[i] = liste[i-1]`, `i = i-1`) : on fait remonter `nom` pas à pas dans la partie de liste située avant lui, jusqu'à trouver sa place.
3. **Test `# Question 3`** : si `i` atteignait 0 sans `break`, `liste[i-1]` désignerait `liste[-1]`, c'est-à-dire en Python le **dernier élément** de la liste (indice négatif), ce qui fausserait la comparaison ; le `break` arrête le décalage en tête de liste, où `liste[0] = nom` place `nom` à sa position définitive.
4. **Algorithme** : le **tri par insertion**.
5. **Complexité** : pire cas (liste en ordre décroissant des dates) : $1 + 2 + \dots + (n-1) = \frac{n(n-1)}{2}$ comparaisons, soit $O(n^2)$ ; meilleur cas (liste déjà triée) : $O(n)$.
6. **Effet** : la fonction trie la liste **en place** par dates de prise de vue croissantes et retourne la liste triée.

> [!METHODE]
> Pour reconnaître un tri par insertion dans un code : une boucle externe qui fait avancer un indice `x`, et une boucle interne qui décale des éléments vers la droite pour insérer `liste[x]` à sa place.

> [!PIEGE]
> En Python, `liste[-1]` est le dernier élément, pas une erreur : c'est exactement le piège que le test `if i == 0: break` évite.

### Q22

> [!INDICATION]
> Lire le script ligne à ligne en traduisant chaque instruction avec les fonctions des questions précédentes (`listerFichiers`, `mysteryMachine`, `jpgTohtml`, `listeTomap`).

> [!INDICATION]
> Quel est le rôle de `liste[0]` après le tri ? Et que se passe-t-il si aucune photo n'est dans le rectangle ?

#### Solution

```python
nom = input("Nom dossier?")
liste = listerFichiers(nom)      # liste récursive de tous les fichiers du dossier
liste = mysteryMachine(liste)    # tri par date de prise de vue croissante
titre = jpgTohtml(liste[0])      # nom de la carte = plus ancienne photo, en .html
carte = listeTomap(liste, inf, sup, titre)  # carte centrée sur le rectangle, photos filtrées
coordinates = [inf, inf2, sup, sup2, inf]
aline = folium.PolyLine(locations=coordinates, weight=1, color='blue')
aline.add_to(carte)              # tracé du rectangle en bleu
carte.save(titre)                # sauvegarde (titre se termine déjà par .html)
```

**Description détaillée** : le script demande le nom d'un dossier, en liste récursivement tous les fichiers (Q20), les trie par date de prise de vue croissante (Q21), donc `liste[0]` est la photo la plus ancienne ; il construit une carte centrée sur le milieu du rectangle `inf`–`sup` et n'y place (avec leur nom en popup) que les photos situées strictement dans le rectangle (Q15), la carte étant nommée d'après la plus ancienne photo convertie en `.html` (Q4) ; il y ajoute le tracé bleu du rectangle, puis sauvegarde la carte.

Limite : si aucune photo n'est dans le rectangle, `listeTomap` retourne `False` et `aline.add_to(carte)` échoue.

## Partie VII — Interrogation de bases de données SQL

Rappel de cours (annexe 3) : table `Photos(Nom, Date, Latitude, Longitude, Id)` — les latitudes et longitudes y sont des **entiers**, la valeur réelle s'obtient en divisant par 10 000 ; `Date` est de la forme `'2020/06/16'`. Table `Dir(Id, Dossier, NomPhoto)`. Syntaxe : `SELECT colonnes FROM table WHERE condition`, `AND`, `BETWEEN a AND b` (inclusif), `COUNT(*)`, `ORDER BY colonne`, jointure `FROM A JOIN B ON A.cle = B.cle`, jointure externe `LEFT JOIN` (conserve les lignes de gauche même sans correspondance, colonnes de droite à `NULL`). La fonction `requete_to_liste(sql)` exécute une requête passée en chaîne et retourne la liste des lignes.

### Q23

> [!INDICATION]
> Une seule table suffit : sélectionner les trois colonnes demandées, filtrer sur la colonne `Date` avec l'égalité.

#### Solution

```sql
SELECT Nom, Latitude, Longitude
FROM Photos
WHERE Date = '2020/06/16';
```

### Q24

> [!INDICATION]
> Filtrer sur la date (égalité) et sur la latitude (intervalle). Quel opérateur SQL exprime « entre 35935 et 35940 » ?

> [!INDICATION]
> La latitude est un entier dans la table : faut-il diviser par 10 000 pour comparer ?

#### Solution

```sql
SELECT Nom
FROM Photos
WHERE Date = '2020/06/16'
  AND Latitude BETWEEN 35935 AND 35940;
```

`BETWEEN` est inclusif. La comparaison se fait sur les entiers tels quels : diviser par 10 000 n'est utile que pour afficher la latitude réelle, pas pour filtrer.

### Q25

> [!INDICATION]
> Dans quelle table se trouvent les dossiers et les photos qu'ils contiennent ? Compter les lignes filtrées avec `COUNT(*)`.

#### Solution

```sql
SELECT COUNT(*)
FROM Dir
WHERE Dossier = 'C:\Images\Las Vegas\Bellagio';
```

La table `Dir` associe à chaque dossier les noms de ses photos : le nombre de lignes du dossier demandé est le nombre de photos qui y sont situées. Variante ne comptant que les photos aussi présentes dans `Photos` : `FROM Dir JOIN Photos ON Dir.NomPhoto = Photos.Nom`.

### Q26

> [!INDICATION]
> La date est dans `Photos`, le dossier dans `Dir` : il faut donc joindre les deux tables sur le nom de la photo, puis filtrer sur les deux conditions.

#### Solution

```sql
SELECT Photos.Nom
FROM Photos
JOIN Dir ON Photos.Nom = Dir.NomPhoto
WHERE Photos.Date = '2020/06/17'
  AND Dir.Dossier = 'C:\Images\Las Vegas\Bellagio';
```

### Q27

> [!INDICATION]
> On cherche les photos d'un dossier (table `Dir`) qui n'ont pas de correspondance dans `Photos` : quelle jointure conserve les lignes sans correspondance, et comment teste-t-on l'absence de correspondance ?

> [!INDICATION]
> La restriction sur les dates (entre le 2020/06/15 et le 2020/06/21) s'écrit avec `>=` et `<=` (ou `BETWEEN`) sur `Photos.Date` ; le tri par date se demande dans la requête avec `ORDER BY`.

> [!INDICATION]
> Côté Python, utiliser `requete_to_liste` (définie précédemment) pour exécuter la requête, puis extraire de chaque ligne retournée le nom des photos dont la date est `NULL`.

#### Solution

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

La jointure externe `LEFT JOIN` conserve toutes les photos enregistrées dans le dossier `Bellagio` ; celles qui n'existent pas dans `Photos` ont `Photos.Date = NULL`. La requête filtre sur le dossier, restreint aux dates du 15 au 21 juin 2020 (ou à l'absence de date), et ordonne par date croissante. Le script affiche la liste des noms de ces photos absentes de la base `Photos`.

Variante en deux requêtes :

```python
noms_dossier = requete_to_liste(
    "SELECT NomPhoto FROM Dir WHERE Dossier = '" + dossier + "'")
noms_base = requete_to_liste(
    "SELECT Nom FROM Photos WHERE Date >= '2020/06/15' AND Date <= '2020/06/21'")
manquantes = [n for n in noms_dossier if n not in noms_base]
print(manquantes)
```

> [!METHODE]
> « Les éléments de A qui ne sont pas dans B » se traduit en SQL par `FROM A LEFT JOIN B ON ... WHERE B.cle IS NULL` — la jointure externe est l'outil standard de la différence entre deux tables.

> [!PIEGE]
> Une jointure interne (`JOIN`) ferait disparaître précisément les lignes cherchées : pour trouver des absences, il faut une jointure externe.

## Bilan

- **Chaînes et dates** (Q1–Q4, Q7) : comparaison lexicographique ; avec un format à champs fixes comme `AAAA:MM:JJ HH:MM:SS`, elle coïncide avec l'ordre chronologique, ce qui permet de comparer et filtrer des dates exif sans conversion. Slicing pour extraire un champ ou couper une extension.
- **Données exif et GPS** (Q5–Q6) : conversion degrés/minutes/secondes → décimal, signe négatif pour `'S'` et `'W'` ; un `Point` est un tuple `(latitude, longitude)`.
- **folium** (Q8–Q17) : `Map` centrée sur un `Point`, `Marker` avec `popup`, `PolyLine` pour les lignes ; rectangle défini par la diagonale `inf`–`sup`, appartenance stricte (bord exclu) ; sauvegarde en `.html` ; valeur de retour `False` quand aucune photo n'est sélectionnée.
- **Arborescence de dossiers** (Q18–Q20) : `os.listdir`, test `'.' in mot` pour distinguer fichier et dossier, parcours récursif renvoyant les chemins complets.
- **Tri par insertion** (Q21) : insertion de chaque élément dans la partie triée, arrêt en tête de liste pour éviter l'indice `-1` ; complexité $O(n^2)$ au pire, $O(n)$ au mieux ; tri en place.
- **SQL** (Q23–Q27) : `WHERE`, `BETWEEN` inclusif, `COUNT(*)`, `JOIN` pour croiser deux tables, `LEFT JOIN ... IS NULL` pour trouver les absences, `ORDER BY` pour le tri.

Prérequis à revoir si besoin : slicing et comparaison de chaînes en Python ; récursivité sur les arborescences ; tri par insertion et calcul de complexité ; jointures SQL interne et externe.
