# CCINP TSI — Informatique 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/8eec677f66dbdb1f388111835af8e1cb2aaed062#diff-ac30253775271aac3c8051b84e59ed5898b15125e4714efb2c56107fdfa56100) |

## Présentation du sujet

Épreuve d'informatique de la filière TSI, durée 3 heures, calculatrices interdites. Le sujet comporte **sept parties indépendantes** et **27 questions** (Q1 à Q27). Thème unique : la **géolocalisation de photos** — lire les données exif d'un fichier photo (date de prise de vue, coordonnées GPS), placer les noms des photos sur une carte numérique avec le module `folium`, parcourir des dossiers avec `os`, trier, puis interroger une base SQLite avec SQL.

- **Partie I — Géolocalisation de photos** (Q1–Q4) : chaînes de caractères, comparaison lexicographique, extension d'un nom de fichier. Questions très abordables, à ne pas manquer.
- **Partie II — Lecture de données exif** (Q5–Q7) : conversion degrés/minutes/secondes → décimal signé, type `Point`, filtrage horaire. Relier chaque question à l'annexe 2.
- **Partie III — Module Folium** (Q8–Q15) : le cœur du sujet. Création de carte, markers avec popup, rectangle GPS (diagonale `inf`–`sup`), tests d'appartenance, sauvegarde en `.html`. Les fonctions des premières questions sont réutilisées ensuite : les écrire proprement dès le départ.
- **Partie IV — Lignes entre markers** (Q16–Q17) : `folium.PolyLine`, tracé du rectangle.
- **Partie V — Recherche de photos dans un dossier** (Q18–Q20) : `os.listdir`, distinction fichier/dossier, récursivité.
- **Partie VI — Fonction mystère** (Q21–Q22) : reconnaître un tri par insertion, analyser sa boucle interne et sa complexité, puis lire un script d'application.
- **Partie VII — SQL** (Q23–Q27) : requêtes simples puis jointures sur les tables `Photos` et `Dir` (annexe 3).

Le sujet mobilise les chaînes (comparaison, slicing, parcours), les tuples, les listes, la récursivité, le tri par insertion et sa complexité, ainsi que SQL (sélection, filtre, jointure, agrégat `COUNT`). Il fournit les exemples d'utilisation de `os.listdir` et de `folium`.

Questions abordables à ne pas laisser passer : Q1–Q4, Q5, Q8, Q12–Q14, Q18, Q23–Q25. Questions plus délicates : Q7 (slicing de la date), Q15–Q16 (valeur de retour `False`), Q20 (récursivité et chemins), Q21 (analyse de la boucle interne), Q22 (lecture globale), Q27 (croisement des noms en base et des dates exif). Gestion du temps : environ 20–25 minutes par partie, en commençant par les parties I, II, III et VII.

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
> Pour comparer des dates comme des chaînes, vérifier que les champs numériques ont une largeur fixe et vont du plus significatif au moins significatif, de l'année à la seconde pour `AAAA:MM:JJ HH:MM:SS`.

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

Exemple de l'annexe 2 : `(36, 10, 11.78)` donne $36 + \frac{10}{60} + \frac{11{,}78}{3600} \approx 36{,}169939$.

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

Exemple de l'annexe 2 : `(36,10,11.78)`, `(115,8,23.38)`, `'N'`, `'W'` donnent, après arrondi, `(36.169939, -115.13983)`.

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
> Pour extraire un champ d'une chaîne à format fixe, compter les positions depuis le début (ici l'heure commence au 12e caractère, indice 11) et utiliser le slicing.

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
def transfertTocarte(carte, my_image, popupPassé):
    point = imageToGpsPoint(my_image)
    folium.Marker(point, popup=popupPassé).add_to(carte)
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
# Exemple de liste non vide : listePhotos = ['Venitian.jpeg', 'Bellagio.jpeg', 'Palazzo.png']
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
> Quelle latitude est à égale distance des latitudes des deux extrémités ? Appliquer le même raisonnement à la longitude.

#### Solution

```python
def milieu(point1, point2):
    return ((point1[0] + point2[0]) / 2, (point1[1] + point2[1]) / 2)
```

La fonction retourne un `Point`.

### Q14

> [!INDICATION]
> Examiner séparément la latitude et la longitude. Quel résultat faut-il obtenir si une coordonnée est égale à une borne ?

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
> Combien de points faut-il pour tracer un premier segment ? Et combien pour sauvegarder la carte ?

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

Avec un seul marker, on sauvegarde la carte sans tracer de segment. Dès le deuxième, la ligne relie les points retenus dans l'ordre de la liste.

### Q17

> [!INDICATION]
> Quelles coordonnées de `inf` et de `sup` faut-il combiner pour trouver les deux autres sommets ? Vérifier aussi que Q16 a bien renvoyé une carte.

> [!INDICATION]
> Le nom de sauvegarde demandé est `monRectangle` ; penser à l'extension `.html` pour une page web.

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
> Vérifier d'abord l'écriture du séparateur dans la chaîne Python et le nom de la fonction du module `os`.

> [!INDICATION]
> Ne pas oublier le cas où le test est faux : que se passe-t-il pour `liste` ?

#### Solution

Tel qu'imprimé, le script ne s'exécute pas. Dans `'\'`, la barre oblique inverse échappe l'apostrophe finale, ce qui provoque une `SyntaxError`. Même après correction de cette chaîne, `os.listedir` provoquerait une `AttributeError` si le bloc était exécuté. On corrige donc le bloc comme suit.

```python
monDir = 'rep'
if '.' not in mot:
    monDir = monDir + '\\' + mot
    liste = os.listdir(monDir)
```

Si `mot` est un dossier, par exemple `'vacances'`, `monDir` devient `'rep\\vacances'`. `liste` contient **les noms des fichiers et des sous-dossiers directement contenus dans ce dossier**. Si `mot` est un fichier, le bloc est sauté et `liste` garde sa valeur antérieure ou reste indéfinie.

> [!PIEGE]
> Dans une chaîne Python ordinaire, il faut écrire `'\\'` pour représenter un seul caractère `\`.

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
> Chaque appel descend dans un sous-dossier. Dans une arborescence finie, on finit par atteindre un dossier sans sous-dossier. On renvoie alors directement la liste des chemins de ses fichiers, éventuellement vide.

## Partie VI — Une fonction mystère et son application

### Q21

> [!INDICATION]
> Pour le type attendu, repérer quelles fonctions le corps de `mysteryMachine` applique aux éléments de la liste : que doit donc être chaque élément ?

> [!INDICATION]
> Que décale l'instruction `liste[i] = liste[i-1]` ? Que désignerait `liste[i-1]` si `i` valait 0 en Python ?

> [!INDICATION]
> Quelle partie de la liste est déjà triée au début de chaque tour ? Compter les comparaisons pour une liste triée puis pour une liste en ordre inverse.

#### Solution

1. **Type attendu** : une liste de chaînes de caractères, chaque chaîne étant le nom ou le chemin d'un fichier photo ouvrable par `openImage` et doté d'une date exif au format `AAAA:MM:JJ HH:MM:SS` (la boucle appelle `openImage(nom).datetime` et `openImage(liste[i-1]).datetime`) — concrètement la liste des noms des photos d'un dossier, produite par exemple par `listerFichiers` (Q20).
2. **Boucle `# Question 2`** — On a mémorisé `liste[x]` dans `nom`. Le préfixe `liste[:x]` est trié au début du tour, ce qui est vrai initialement pour un seul élément. Tant que `liste[i-1]` est plus récent que `nom`, on le décale d'une case vers la droite et on décrémente `i`. À la sortie, `liste[i] = nom` rend le préfixe `liste[:x+1]` trié.
3. **Test `# Question 3`** : si `i` atteignait 0 sans `break`, `liste[i-1]` désignerait `liste[-1]`, c'est-à-dire en Python le **dernier élément** de la liste (indice négatif), ce qui fausserait la comparaison ; le `break` arrête les décalages et `liste[0] = nom` place `nom` en tête du préfixe trié. Une photo encore plus ancienne pourra le décaler au tour suivant.
4. **Algorithme** : le **tri par insertion**.
5. **Complexité** — Pour $n$ photos, on compte les comparaisons de dates en supposant chaque lecture exif de coût constant. Dans le pire cas (dates strictement décroissantes), l'élément d'indice $x$ est comparé à ses $x$ prédécesseurs, tous décalés. Le total est $1 + 2 + \dots + (n-1) = \frac{n(n-1)}{2}$ comparaisons, soit $O(n^2)$. Dans le meilleur cas (liste déjà triée), une comparaison par tour suffit, soit $O(n)$.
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

Le script demande le nom d'un dossier, en liste récursivement les fichiers (Q20) et les trie par date de prise de vue croissante (Q21). Si la liste est vide, `liste[0]` provoque une `IndexError`. Sinon, `jpgTohtml` remplace l'extension du chemin de la plus ancienne photo par `.html` (Q4), même si cette photo est hors du rectangle.

`listeTomap` centre la carte sur le milieu du rectangle et ne place que les photos strictement à l'intérieur, avec leur chemin en popup (Q15). Si au moins une photo est retenue, le script enregistre **deux fichiers**. Pour `titre` égal à `Photos\Photo10.html`, Q15 ajoute encore `.html` et sauvegarde `Photos\Photo10.html.html` sans contour. Après le tracé du rectangle bleu d'épaisseur 1, `carte.save(titre)` écrit `Photos\Photo10.html` avec le contour.

Si la liste est non vide mais qu'aucune photo n'est retenue, `listeTomap` retourne `False` sans sauvegarder et `aline.add_to(carte)` échoue.

## Partie VII — Interrogation de bases de données SQL

Rappel de cours (annexe 3) : table `Photos(Nom, Date, Latitude, Longitude, Id)` — les latitudes et longitudes y sont des **entiers**, la valeur réelle s'obtient en divisant par 10 000 ; `Date` est de la forme `'2020/06/16'`. Table `Dir(Id, Dossier, NomPhoto)`. Syntaxe : `SELECT colonnes FROM table WHERE condition`, `AND`, `BETWEEN a AND b` (inclusif), `COUNT(*)`, jointure `FROM A JOIN B ON A.cle = B.cle`. Pour une requête qui sélectionne une seule colonne de noms, `requete_to_liste(sql)` fournit la liste des noms.

### Q23

> [!INDICATION]
> Une seule table suffit. Comment obtenir des coordonnées en degrés à partir des deux colonnes entières ?

#### Solution

```sql
SELECT Nom, Latitude / 10000.0 AS Latitude, Longitude / 10000.0 AS Longitude
FROM Photos
WHERE Date = '2020/06/16';
```

On divise par `10000.0` pour obtenir les coordonnées en degrés et éviter la division entière dans SQLite. Pour les valeurs brutes de l'annexe 3, la première ligne devient `SELECT Nom, Latitude, Longitude`.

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

Les Q25 à Q27 écrivent `Las Vegas`, tandis que l'annexe 3 indique `LasVegas`. On retient la graphie de l'annexe et on interprète `C :` comme `C:`. L'égalité SQL exige la chaîne exacte stockée dans `Dir.Dossier`. Si elle contient l'espace entre `Las` et `Vegas`, il faut le conserver dans les trois questions.

```sql
SELECT COUNT(*)
FROM Dir
WHERE Dossier = 'C:\Images\LasVegas\Bellagio';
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
  AND Dir.Dossier = 'C:\Images\LasVegas\Bellagio';
```

### Q27

> [!INDICATION]
> Quelle information manque dans `Dir` pour une photo sans ligne correspondante dans `Photos` ? Où la retrouver dans le fichier ?

> [!INDICATION]
> Comparer la liste des noms du dossier à celle de toutes les photos de la base. Quel nom permet d'ouvrir une photo dont l'annexe ne donne que le nom sans extension ?

> [!INDICATION]
> Quelle partie de la date exif comparer pour inclure la journée entière du 21 juin ? Quelle fonction précédente sait trier les chemins par date de prise de vue ?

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

> [!METHODE]
> Garder le chemin complet pour `openImage` et `mysteryMachine`. Pour comparer les noms aux valeurs de l'annexe 3, retirer le chemin du dossier et l'extension.

> [!PIEGE]
> Filtrer `Photos` par date avant de tester l'absence ferait passer une photo déjà enregistrée hors période pour une photo manquante. Vérifier l'absence dans la table entière.

## Bilan

- **Chaînes et dates** (Q1–Q4, Q7) : comparaison lexicographique ; avec des champs de largeur fixe rangés de l'année à la seconde comme dans `AAAA:MM:JJ HH:MM:SS`, elle coïncide avec l'ordre chronologique, ce qui permet de comparer et filtrer des dates exif sans conversion. Slicing pour extraire un champ ou couper une extension.
- **Données exif et GPS** (Q5–Q6) : conversion degrés/minutes/secondes → décimal, signe négatif pour `'S'` et `'W'` ; un `Point` est un tuple `(latitude, longitude)`.
- **folium** (Q8–Q17) : `Map` centrée sur un `Point`, `Marker` avec `popup`, `PolyLine` pour les lignes ; rectangle défini par la diagonale `inf`–`sup`, appartenance stricte (bord exclu) ; sauvegarde en `.html` ; valeur de retour `False` quand aucune photo n'est sélectionnée.
- **Arborescence de dossiers** (Q18–Q20) : `os.listdir`, test `'.' in mot` pour distinguer fichier et dossier, parcours récursif renvoyant les chemins complets.
- **Tri par insertion** (Q21) : insertion de chaque élément dans la partie triée, arrêt en tête de liste pour éviter l'indice `-1` ; complexité $O(n^2)$ au pire, $O(n)$ au mieux ; tri en place.
- **SQL** (Q23–Q27) : `WHERE`, `BETWEEN` inclusif, `COUNT(*)`, `JOIN` pour croiser deux tables, comparaison des listes de noms en Python puis filtrage et tri sur les dates exif.

Prérequis à revoir si besoin : slicing et comparaison de chaînes en Python ; récursivité sur les arborescences ; tri par insertion et calcul de complexité ; jointure SQL sur une clé commune.
