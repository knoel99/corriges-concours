# CCINP TPC — Informatique 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique d'informatique du concours CCINP, filière TPC, session 2023 (TPC5IN, **durée 3 h**, **calculatrices interdites**). Particularité : on répond **directement sur le Document Réponse**, en complétant des programmes Python et en écrivant des requêtes SQL — presque rien à rédiger en français, mais chaque programme doit être exact. L'énoncé autorise à utiliser les fonctions des questions précédentes même si on ne les a pas toutes implémentées : ne pas bloquer sur une question de code.

**Découpage et notions mobilisées** — cinq parties indépendantes, **22 questions** :

- **Partie I — Tests de code de sécurité sociale (Q1–Q4)** : structure du numéro (NIR à 13 chiffres + clé à 2 chiffres), clé = 97 − reste de la division par 97 ; conversions chaîne ↔ entier (`str`, `int`), suppression des espaces, slicing de chaînes (Q1–Q4) ;
- **Partie II — Test de carte de crédit, algorithme de Luhn (Q5–Q9)** : liste des chiffres d'un entier, indices pairs/impairs comptés depuis la droite, slicing à pas 2, dictionnaires, doublement et réduction des chiffres, test de divisibilité par 10 (Q5–Q9) ;
- **Partie III — Tests de QR code (Q10–Q17)** : matrices comme listes de listes, image 420×420 lue par blocs de 20×20 via `getpixel`, bloc de positionnement 7×7, test pixel par pixel, rotation de 90° en place par cycles de 4 éléments (Q10–Q17) ;
- **Partie IV — Gestion réseau, Dijkstra (Q18–Q19)** : graphe pondéré des serveurs (figure 6), exécution pas à pas dans le tableau M+ du DR, tableau des prédécesseurs, lecture du plus court chemin de A à F (Q18–Q19) ;
- **Partie V — Requêtes SQL (Q20–Q22)** : tables `clients`, `produits`, `ventes` (annexe 2) ; filtre sur le premier chiffre d'un entier, formatage avec séparateur de milliers, `DISTINCT`, jointures, comparaison lexicographique de dates ISO (Q20–Q22).

**Difficulté et gestion du temps** : 3 h pour 22 questions, soit environ 8 minutes par question. Les parties I, II et V sont très guidées et rapportent vite (Q1–Q9 sont des fonctions courtes, Q20–Q22 des requêtes directes) ; la partie III demande du soin sur les indices et les rotations (Q13–Q17). **Questions abordables à ne pas manquer** : Q1–Q4, Q5, Q10, Q12, Q14, Q20–Q22. **Questions qui demandent du soin** : Q6 (ordre des indices), Q8 (réduction des doubles), Q11 (parcours par blocs), Q15–Q16 (cycles de la rotation).

**Limite de la source** : la figure 6 (graphe des serveurs et poids des arêtes) et le tableau M+ du Document Réponse sont des images sans texte extrait. Pour Q18–Q19, la méthode est donnée et seules les valeurs déductibles du texte de l'énoncé sont indiquées ; la limite est détaillée dans la revue. Les figures 1 à 5 (QR code) sont aussi des images, mais toutes les données utiles figurent dans le texte (taille des modules, positions des blocs, motif du bloc, exemple de rotation).

## Partie I — Tests de code de sécurité sociale

Cette partie enchaîne quatre fonctions très courtes autour d'un même objet, le numéro de sécurité sociale : chaîne avec espaces → entier (Q1), clé de contrôle (Q2), numéro complet (Q3), test de validité (Q4). **Rappel de cours** : en Python, `int("12345")` convertit une chaîne de chiffres en entier, mais `int` échoue si la chaîne contient un espace (annexe 3) ; `str(12345)` fait l'inverse ; `a % b` est le reste de la division euclidienne de `a` par `b` ; le slicing `ch[:13]` / `ch[13:]` découpe une chaîne.

### Q1
> [!INDICATION]
> L'annexe 3 prévient que `int` échoue sur une chaîne contenant un espace : il faut donc construire une nouvelle chaîne sans les espaces avant de convertir.

> [!INDICATION]
> Parcourir la chaîne caractère par caractère, ne garder que ceux qui ne sont pas des espaces, puis convertir le résultat avec `int`.

#### Solution
```python
def num_secu(s):
    ch = ""
    for c in s:
        if c != " ":
            ch = ch + c
    return int(ch)
```
On peut aussi écrire directement `int(s.replace(" ", ""))`. Vérification : `num_secu("2 91 01 75 018 002")` renvoie `2910175018002`.

> [!METHODE]
> Chaîne → entier : supprimer d'abord tout caractère qui fait échouer `int` (ici l'espace), puis convertir.

### Q2
> [!INDICATION]
> « Le reste de la division par 97 » se calcule avec l'opérateur `%` ; « le résultat retranché de 97 » signifie 97 moins ce reste.

#### Solution
```python
def clef(n):
    return 97 - (n % 97)
```
La clé vaut 97 moins le reste de la division euclidienne du NIR par 97 :

$$\boxed{\mathrm{clef}(n) = 97 - (n \bmod 97)}$$

Vérification : $2910175018002 \bmod 97 = 29$, donc $\mathrm{clef}(2910175018002) = 68$.

### Q3
> [!INDICATION]
> Ajouter une clé de 2 chiffres à droite d'un entier de 13 chiffres, c'est multiplier l'entier par 100 puis ajouter la clé. La clé se calcule avec la fonction de la Q2.

#### Solution
```python
def num_secu_complet(n):
    return n * 100 + clef(n)
```
$$\boxed{\mathrm{num\_secu\_complet}(n) = 100\,n + \mathrm{clef}(n)}$$

Vérification : $100 \times 2910175018002 + 68 = 291017501800268$.

### Q4
> [!INDICATION]
> Après suppression des espaces, la chaîne fait 15 chiffres : les 13 premiers sont le NIR, les 2 derniers la clé. Le slicing `ch[:13]` et `ch[13:]` découpe la chaîne.

> [!INDICATION]
> Convertir les deux morceaux en entiers et comparer la clé lue à `clef(n)` ; renvoyer le booléen de cette comparaison.

#### Solution
```python
def test_num_secu(s):
    ch = s.replace(" ", "")
    n = int(ch[:13])
    cle = int(ch[13:])
    return clef(n) == cle
```
Vérifications : `test_num_secu("2 91 01 75 018 002 68")` → `True` ; `test_num_secu("2 91 01 75 018 002 93")` → `False`.

> [!PIEGE]
> Ne pas comparer la chaîne complète à `num_secu_complet` sans tenir compte de la clé : c'est bien la clé lue (2 derniers chiffres) qu'il faut comparer à la clé calculée.

## Partie II — Test de numéro de carte de crédit

Cette partie met en œuvre l'algorithme de Luhn sur un entier de 16 chiffres : chiffres dans une liste (Q5), répartition en indices pairs/impairs comptés depuis la droite (Q6), puis dictionnaire (Q7), doublement des pairs (Q8) et test final (Q9). **Rappel de cours** : `str(n)` donne les chiffres du plus significatif au moins significatif ; `L.reverse()` renverse la liste en place ; `L[0::2]` prend un élément sur deux à partir de l'indice 0 ; `v // 10` et `v % 10` donnent le chiffre des dizaines et celui des unités ; un dictionnaire se construit avec `{"cle": valeur}`.

### Q5
> [!INDICATION]
> `str(n)` donne la chaîne des chiffres du nombre, du plus significatif au moins significatif ; il reste à convertir chaque caractère en chiffre.

> [!INDICATION]
> Une compréhension de liste `[int(c) for c in str(n)]` fait les deux opérations en une ligne.

#### Solution
```python
def num_en_liste(n):
    return [int(c) for c in str(n)]
```
Vérification : `num_en_liste(4532015112830465)` renvoie `[4, 5, 3, 2, 0, 1, 5, 1, 1, 2, 8, 3, 0, 4, 6, 5]`.

> [!METHODE]
> Sans `str` : boucle `while n > 0` avec `L.insert(0, n % 10)` et `n = n // 10` (le chiffre des unités est `n % 10`, le quotient `n // 10`).

### Q6
> [!INDICATION]
> Le chiffre le plus à droite est le premier « indice impair » : commencer par inverser la liste des chiffres pour que ce chiffre soit en position 0.

> [!INDICATION]
> Sur la liste inversée, le slicing à pas 2 (`[0::2]` et `[1::2]`) sépare les deux listes ; la fonction retourne le tuple (pairs, impairs).

#### Solution
```python
def tuple_pairs_impairs(n):
    L = num_en_liste(n)
    L.reverse()
    impairs = L[0::2]
    pairs = L[1::2]
    return (pairs, impairs)
```
Vérification : la liste inversée de 4532015112830465 est `[5, 6, 4, 0, 3, 8, 2, 1, 1, 5, 1, 0, 2, 3, 5, 4]`, d'où `([6, 0, 8, 1, 5, 0, 3, 4], [5, 4, 3, 2, 1, 1, 2, 5])`.

> [!PIEGE]
> L'ordre compte : les indices sont comptés depuis la droite. Sans `reverse`, on obtient les listes dans le mauvais ordre (et décalées d'un indice).

### Q7
> [!INDICATION]
> Réutiliser `tuple_pairs_impairs` (l'énoncé autorise les fonctions précédentes) et placer les deux listes dans un dictionnaire aux clés `'pair'` et `'impair'`.

#### Solution
```python
def cree_dico(n):
    pairs, impairs = tuple_pairs_impairs(n)
    return {"pair": pairs, "impair": impairs}
```
Vérification : `cree_dico(4532015112830465)` renvoie `{'pair': [6, 0, 8, 1, 5, 0, 3, 4], 'impair': [5, 4, 3, 2, 1, 1, 2, 5]}`.

### Q8
> [!INDICATION]
> Parcourir `d["pair"]`, doubler chaque chiffre ; si le double dépasse 9, remplacer par la somme de ses deux chiffres.

> [!INDICATION]
> Pour un entier v à deux chiffres au plus, la somme des chiffres vaut `v // 10 + v % 10` (12 → 3, 16 → 7). Construire un nouveau dictionnaire : `'pair'` transformée, `'impair'` inchangée.

#### Solution
```python
def traitement_nb_pairs(d):
    nouveaux = []
    for c in d["pair"]:
        v = 2 * c
        if v > 9:
            v = v // 10 + v % 10
        nouveaux.append(v)
    return {"pair": nouveaux, "impair": d["impair"]}
```
Vérification : `{'pair': [6, 0, 8, 1, 5, 0, 3, 4], 'impair': [5, 4, 3, 2, 1, 1, 2, 5]}` devient `{'pair': [3, 0, 7, 2, 1, 0, 6, 8], 'impair': [5, 4, 3, 2, 1, 1, 2, 5]}`.

> [!METHODE]
> Luhn : doublement des chiffres d'indice pair (comptés depuis la droite), puis « somme des chiffres » du double — pour un chiffre, le double est ≤ 18, donc `v - 9` équivaut à `v // 10 + v % 10`.

### Q9
> [!INDICATION]
> Chaîner `cree_dico` puis `traitement_nb_pairs` (l'énoncé demande d'utiliser `traitement_nb_pairs`), sommer les deux listes, et tester si le total est un multiple de 10.

> [!INDICATION]
> « Multiple de 10 » se teste avec `total % 10 == 0` ; la fonction retourne un booléen.

#### Solution
```python
def test_num_carte_credit(n):
    d = traitement_nb_pairs(cree_dico(n))
    total = sum(d["pair"]) + sum(d["impair"])
    return total % 10 == 0
```
Vérifications : pour 4532015112830465, total = 27 + 23 = 50 → `True` ; pour 4762 (exemple de l'énoncé), impairs `[2, 7]`, pairs `[6, 4]` → `[3, 8]`, total 20 → `True`.

> [!PIEGE]
> Ne pas oublier de réduire les doubles > 9 avant de sommer : sommer 12 au lieu de 3 fausse le test de divisibilité par 10.

## Partie III — Tests de QR code

Cette partie manipule une matrice 21×21 représentant un QR code version 1 : initialisation (Q10), réduction de l'image 420×420 par blocs de 20×20 (Q11), bloc de positionnement 7×7 (Q12), test pixel par pixel (Q13), test des trois blocs (Q14), puis rotation de 90° en place (Q15–Q16) et repositionnement (Q17). **Rappel de cours** : une matrice est ici une liste de listes ; `[[0] * n for _ in range(n)]` crée n lignes distinctes, alors que `[[0] * n] * n` aliase toutes les lignes sur le même objet. Le module `Gestion_QRCode` (annexe 1) fournit `open`, `show`, `size` (tuple (largeur, hauteur)) et `getpixel(x, y)` qui renvoie le triplet (r, v, b) du pixel de coordonnées x (colonne) et y (ligne). Convention du sujet : 1 = blanc, 0 = noir.

### Q10
> [!INDICATION]
> Il faut n lignes, chacune étant une liste de n zéros. Comment construire n listes distinctes en une expression ?

#### Solution
```python
def init(n):
    return [[0] * n for _ in range(n)]
```
Vérification : `init(4)` renvoie `[[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]`.

> [!PIEGE]
> `[[0] * n] * n` est un piège classique : les n « lignes » sont le même objet, donc `mat[0][0] = 1` modifierait toutes les lignes.

### Q11
> [!INDICATION]
> L'image fait 420×420 pixels et un module vaut 20×20 pixels : il y a 21 blocs par ligne et par colonne. Parcourir les coordonnées de début de bloc de 0 à 400 par pas de 20.

> [!INDICATION]
> Tous les pixels d'un bloc sont identiques : un seul `getpixel` par bloc suffit, par exemple au coin haut gauche `(x, y)`. `img.size` donne (largeur, hauteur).

#### Solution
```python
def charge_valeur(img):
    largeur, hauteur = img.size
    mat = []
    for y in range(0, hauteur, 20):
        ligne = []
        for x in range(0, largeur, 20):
            ligne.append(img.getpixel(x, y))
        mat.append(ligne)
    return mat
```
On obtient une liste de 21 listes de 21 triplets (r, v, b) : `(0, 0, 0)` pour noir, `(255, 255, 255)` pour blanc. (N'importe quel pixel du bloc convient, par exemple le centre `getpixel(x + 10, y + 10)`.)

> [!METHODE]
> Réduire une image par blocs uniformes : boucles `range(0, taille, taille_du_bloc)` et un seul échantillon par bloc.

### Q12
> [!INDICATION]
> Le bloc de positionnement (figure 3) est un carré 7×7 : bord noir, anneau blanc, centre 3×3 noir. Avec la convention 1 = blanc, 0 = noir, écrire la liste de listes à la main, ou la construire par deux boucles emboîtées.

#### Solution
```python
def cree_bloc():
    return [[0, 0, 0, 0, 0, 0, 0],
            [0, 1, 1, 1, 1, 1, 0],
            [0, 1, 0, 0, 0, 1, 0],
            [0, 1, 0, 0, 0, 1, 0],
            [0, 1, 0, 0, 0, 1, 0],
            [0, 1, 1, 1, 1, 1, 0],
            [0, 0, 0, 0, 0, 0, 0]]
```
Sous forme de matrice, le bloc vaut :

$$\begin{pmatrix}
0&0&0&0&0&0&0\\
0&1&1&1&1&1&0\\
0&1&0&0&0&1&0\\
0&1&0&0&0&1&0\\
0&1&0&0&0&1&0\\
0&1&1&1&1&1&0\\
0&0&0&0&0&0&0
\end{pmatrix}$$

Construction équivalente : `bloc = [[0]*7 for _ in range(7)]`, puis mettre des 1 pour `1 <= i <= 5` et `1 <= j <= 5`, et remettre des 0 pour `2 <= i <= 4` et `2 <= j <= 4`.

### Q13
> [!INDICATION]
> `x` et `y` sont les coordonnées (ligne, colonne) du pixel le plus haut et à gauche du bloc ; comparer les 49 éléments `mat[x + i][y + j]` (pour i, j de 0 à 6) à ceux du bloc de référence de la Q12.

> [!INDICATION]
> Dès qu'un élément diffère, renvoyer `False` ; si les 49 comparaisons passent, renvoyer `True`.

#### Solution
```python
def test_bloc(x, y, mat):
    bloc = cree_bloc()
    for i in range(7):
        for j in range(7):
            if mat[x + i][y + j] != bloc[i][j]:
                return False
    return True
```
Vérifications : `test_bloc(0, 0, mat1)` → `True` ; `test_bloc(1, 3, mat1)` → `False`.

> [!PIEGE]
> Si `mat` vient de `charge_valeur`, ses éléments sont des triplets RVB, pas des 0/1 : convertir d'abord (`(0, 0, 0)` → 0, `(255, 255, 255)` → 1), sinon le test est toujours faux.

### Q14
> [!INDICATION]
> Un QR code bien positionné a ses trois blocs en haut à gauche, en haut à droite et en bas à gauche. Quelles sont les coordonnées du pixel haut-gauche de chacun dans une matrice 21×21 ?

#### Solution
```python
def test_QRcode(mat):
    return test_bloc(0, 0, mat) and test_bloc(0, 14, mat) and test_bloc(14, 0, mat)
```
Les trois positions sont (0, 0), (0, 14) et (14, 0) : un bloc 7×7 en haut à droite d'une matrice 21×21 commence à la colonne 21 − 7 = 14. `test_QRcode(mat1)` renvoie `True`.

### Q15
> [!INDICATION]
> Une rotation de 90° horaire envoie l'élément de coordonnées (x, y) en (y, n−1−x). Quels sont les trois autres éléments du cycle ? Écrire le cycle complet des quatre positions.

> [!INDICATION]
> Mémoriser les quatre valeurs dans des variables avant d'écrire (sinon on écraserait des valeurs encore utiles), puis écrire chaque ancienne valeur à la place suivante du cycle : b → place de h, h → place de o, o → place de i, i → place de b.

#### Solution
```python
def tourHoraire(x, y, mat):
    n = len(mat)
    b = mat[x][y]
    h = mat[y][n - 1 - x]
    o = mat[n - 1 - x][n - 1 - y]
    i = mat[n - 1 - y][x]
    mat[x][y] = i
    mat[y][n - 1 - x] = b
    mat[n - 1 - x][n - 1 - y] = h
    mat[n - 1 - y][x] = o
```
Le cycle des quatre positions est $(x, y) \to (y, n-1-x) \to (n-1-x, n-1-y) \to (n-1-y, x) \to (x, y)$ : sur la figure 5 (matrice 4×4, exemple `tourHoraire(0, 1, mat1)`), cela correspond au cycle b → h → o → i → b. La procédure modifie la matrice en place et ne retourne rien (`None`).

> [!METHODE]
> Rotation en place d'une matrice : décomposer en cycles de 4 éléments et permuter chaque cycle circulairement, en sauvegardant d'abord les valeurs dans des temporaires.

> [!PIEGE]
> Écrire les quatre affectations sans temporaires fait perdre des valeurs (par exemple `mat[x][y] = mat[n-1-y][x]` puis utiliser `mat[x][y]` à nouveau). Toujours lire d'abord, écrire ensuite.

### Q16
> [!INDICATION]
> Chaque élément de la matrice appartient à un unique cycle de 4 sous la rotation. Quels couples (x, y) faut-il passer à `tourHoraire` pour couvrir chaque cycle exactement une fois ?

> [!INDICATION]
> Parcourir le « triangle » supérieur gauche : x de 0 à n//2 − 1, et pour chaque x, y de x à n−2−x. (Pour n impair, l'élément central est fixe.)

#### Solution
```python
def rotationHoraire(mat):
    n = len(mat)
    for x in range(n // 2):
        for y in range(x, n - 1 - x):
            tourHoraire(x, y, mat)
```
Pour $n = 21$ : 110 cycles de 4 éléments (440 éléments permutés) et l'élément central (10, 10) fixe. La matrice entière est tournée de 90° dans le sens horaire.

### Q17
> [!INDICATION]
> Il y a quatre positions possibles (figure 4). Tester la position courante avec `test_QRcode` ; si elle est fausse, tourner de 90° avec `rotationHoraire` et retester.

> [!INDICATION]
> Combien de rotations au maximum faut-il ? Une boucle de 4 itérations avec un test en début de boucle suffit.

#### Solution
```python
def QRcode_posi(mat):
    for k in range(4):
        if test_QRcode(mat):
            return
        rotationHoraire(mat)
```
Au plus trois rotations ramènent le QR code dans la bonne position (quatre orientations possibles au total).

## Partie IV — Gestion réseau

Cette partie applique l'algorithme de Dijkstra au graphe pondéré des serveurs (figure 6) : le tableau M+ du Document Réponse déroule l'algorithme étape par étape, chaque ligne marquant le sommet choisi sous la forme $s(M[s], \mathrm{Parent}[s])$. **Rappel de cours** : Dijkstra calcule les plus courts chemins depuis un sommet d : à chaque étape, on choisit hors de P le sommet s de plus petite distance courante M[s], on l'ajoute à P, puis on « relâche » ses voisins u hors de P : si $M[u] > M[s] + \mathrm{poids}(s, u)$, alors $M[u] = M[s] + \mathrm{poids}(s, u)$ et $\mathrm{Parent}[u] = s$. À la fin, M[F] est la distance du plus court chemin d → F, et le chemin se reconstruit à rebours via Parent.

### Q18
> [!INDICATION]
> Relire la règle de construction d'une ligne de M+ : choisir le sommet non marqué de plus petite distance courante, le marquer s(valeur, prédécesseur), puis mettre à jour ses voisins non marqués.

> [!INDICATION]
> Les poids des arêtes se lisent sur la figure 6 (graphe des serveurs) ; le tableau M+ du DR donne les premières lignes. Quels éléments du texte de l'énoncé sont déductibles sans la figure ? (Indice : l'énoncé mentionne B(2A) et la valeur 3 de la colonne E.)

#### Solution
Règle de construction d'une ligne de M+ : choisir hors de P le sommet $s$ de plus petite distance courante $M[s]$, le marquer $s(M[s], \mathrm{Parent}[s])$, puis pour chaque voisin $u$ hors de P, si $M[u] > M[s] + \mathrm{poids}(s, u)$ alors $M[u] = M[s] + \mathrm{poids}(s, u)$ et $\mathrm{Parent}[u] = s$.

Seules valeurs déductibles du texte de l'énoncé : l'élément $B(2A)$, soit $M[B] = 2$ et $\mathrm{Parent}[B] = A$ (l'arête A–B pèse 2), et sur la ligne de B c'est la colonne E qui est choisie à l'étape suivante avec la valeur 3. Les trois lignes manquantes de M+ dépendent des poids de la figure 6 et du tableau du DR, images sans texte extrait : elles ne sont pas déductibles de `sujet.txt` seul et ne sont pas inventées ici.

Pour exécuter l'algorithme pas à pas (poids lus sur la figure 6) :

```python
def dijkstra(n, poids, d):
    # poids : dictionnaire {(s, u): poids de l'arête (s, u)}, lu sur la figure 6
    M = [float("inf")] * n
    Parent = [-1] * n
    P = [False] * n
    M[d] = 0
    for etape in range(n):
        s = min((u for u in range(n) if not P[u]), key=lambda u: M[u])
        P[s] = True                    # on marque s : s(M[s], Parent[s])
        for u in range(n):
            if not P[u] and (s, u) in poids:
                if M[u] > M[s] + poids[(s, u)]:
                    M[u] = M[s] + poids[(s, u)]
                    Parent[u] = s
    return M, Parent
```

Chaque itération produit une ligne de M+ : le sommet marqué est celui qui est choisi, et les colonnes mises à jour sur la ligne sont celles de ses voisins hors de P.

> [!METHODE]
> Dijkstra pas à pas : (1) marquer le minimum non marqué, (2) relaxer ses voisins. Ne jamais remettre à jour un sommet déjà dans P.

### Q19
> [!INDICATION]
> Dans M+, la colonne F à la dernière ligne contient la distance du plus court chemin A → F. Comment reconstruire le chemin lui-même ?

> [!INDICATION]
> L'élément marqué F(v, p) donne le prédécesseur p de F ; remonter les prédécesseurs de proche en proche jusqu'à A, puis retourner la liste.

#### Solution
La valeur du plus court chemin entre A et F est la dernière valeur marquée de la colonne F :

$$\boxed{d(A, F) = M[F] \text{ (valeur finale marquée dans la colonne F de M+)}}$$

Le chemin se lit à rebours : si la dernière ligne marque $F(v, p)$, le dernier arc est $p \to F$ avec $p = \mathrm{Parent}[F]$ ; on remonte ainsi jusqu'à A (chaque prédécesseur se lit sur la ligne où il a été marqué), puis on retourne la liste : $A \to \cdots \to p \to F$.

La valeur numérique de $M[F]$ et le chemin dépendent des poids de la figure 6 (image non lisible dans le texte extrait) : ils ne sont pas déductibles de `sujet.txt` seul et ne sont pas inventés ici.

> [!PIEGE]
> Ne pas lire le chemin « en avant » dans M+ : les prédécesseurs se lisent à rebours, de F vers A.

## Partie V — Requêtes SQL

Cette partie interroge la base `Gestion_Entreprise` (annexe 2) : tables `clients` (id, num_secu, nom, prenom, num_CB), `produits` (id, ref_produit, nom_produit, qrcode, prix) et `ventes` (date au format 'AAAA-MM-JJ', ref_produit → `produits.id`, num_client → `clients.id`). **Rappel de cours** : `SELECT ... FROM ... WHERE ...` projette et filtre ; `DISTINCT` élimine les doublons ; `JOIN ... ON` joint deux tables sur leurs clés ; les chaînes se comparent lexicographiquement, ce qui convient aux dates ISO ('2020-06-17' est entre '2020-06-01' et '2020-07-30') ; `CAST(x AS TEXT)` convertit un entier en chaîne (pour tester son premier chiffre avec `LIKE '2%'`) ; `printf('%,d', x)` formate un entier avec séparateurs de milliers.

### Q20
> [!INDICATION]
> num_secu est un entier de 15 chiffres : « commencer par 2 » se teste en convertissant en chaîne et en filtrant avec `LIKE '2%'` (ou par un encadrement numérique entre 2·10^14 et 3·10^14 − 1).

> [!INDICATION]
> Pour le séparateur de milliers « _ » : formater le numéro avec `printf('%,d', num_CB)` (séparateur virgule), puis remplacer la virgule par « _ » avec `REPLACE`.

#### Solution
```sql
SELECT REPLACE(printf('%,d', num_CB), ',', '_') AS num_CB
FROM clients
WHERE CAST(num_secu AS TEXT) LIKE '2%';
```
D'après l'annexe 2, les clients concernés sont les id 1, 2 et 3 ; résultat attendu :

| num_CB |
|---|
| 6_767_342_589_219_928 |
| 2_324_563_490_665_454 |
| 9_889_454_573_204_522 |

> [!PIEGE]
> `num_secu LIKE '2%'` ne marche pas directement sur un entier : il faut d'abord `CAST(num_secu AS TEXT)` (ou `substr(CAST(num_secu AS TEXT), 1, 1) = '2'`).

### Q21
> [!INDICATION]
> « Personnes ayant effectué un achat » = clients dont l'id apparaît dans la table ventes : une sous-requête `IN (SELECT num_client FROM ventes)` ou une jointure fait le filtre.

> [!INDICATION]
> « Sans doublon » : penser à `DISTINCT` (un client avec plusieurs achats ne doit apparaître qu'une fois).

#### Solution
```sql
SELECT DISTINCT nom, prenom
FROM clients
WHERE id IN (SELECT num_client FROM ventes);
```
Équivalent avec jointure : `SELECT DISTINCT nom, prenom FROM clients JOIN ventes ON ventes.num_client = clients.id;`. D'après l'annexe 2, le résultat attendu est : Eldyn Sophie, Gomez Maria, Motreff Erwan, Settin Michel, Valérie Georges.

### Q22
> [!INDICATION]
> Il faut joindre les trois tables : ventes → clients (num_client = clients.id) pour obtenir le num_CB, ventes → produits (ref_produit = produits.id, clé étrangère pointant vers la clé primaire id) pour obtenir le produit.

> [!INDICATION]
> Les dates étant au format 'AAAA-MM-JJ', la comparaison lexicographique convient : filtrer avec `date >= '2020-06-01' AND date <= '2020-07-30'` (bornes incluses).

#### Solution
```sql
SELECT DISTINCT c.num_CB, p.nom_produit
FROM clients c
JOIN ventes v ON v.num_client = c.id
JOIN produits p ON p.id = v.ref_produit
WHERE v.date >= '2020-06-01' AND v.date <= '2020-07-30';
```
D'après l'annexe 2, les ventes de la période sont 2020-06-17 (client 1, produit 3), 2020-06-21 (client 7, produit 3) et 2020-07-19 (client 5, produit 4) ; résultat attendu :

| num_CB | nom_produit |
|---|---|
| 6767342589219928 | Table ronde |
| 8787564521392354 | Table ronde |
| 4745342178563217 | Table ovale |

> [!PIEGE]
> Ne pas joindre `ventes.ref_produit` à `produits.ref_produit` : l'énoncé dit que la clé étrangère pointe vers la clé primaire `id` de `produits`.

## Bilan

**Méthodes à retenir** :

- **Clé modulo 97** (Q1–Q4) : chaîne → entier après suppression des espaces ; clé = 97 − (NIR mod 97) ; test par comparaison de la clé lue et de la clé calculée.
- **Algorithme de Luhn** (Q5–Q9) : indices comptés depuis la droite (premier chiffre = indice impair) ; slicing à pas 2 après `reverse` ; doublement des pairs avec somme des chiffres si > 9 ; validité = somme totale multiple de 10.
- **Matrices en listes de listes** (Q10–Q14) : initialisation par compréhension (`[[0]*n for _ in range(n)]`, jamais l'aliasing `[[0]*n]*n`) ; réduction d'image par blocs uniformes (`range(0, taille, bloc)` + un `getpixel` par bloc) ; test de motif par double boucle sur le sous-bloc 7×7 aux positions (0, 0), (0, 14), (14, 0).
- **Rotation 90° en place** (Q15–Q17) : cycles de 4 éléments $(x, y) \to (y, n-1-x) \to (n-1-x, n-1-y) \to (n-1-y, x)$ ; parcourir le triangle $x \in [0, n/2[$, $y \in [x, n-1-x[$ pour couvrir chaque cycle une fois ; repositionnement par tests successifs et rotations (au plus 3).
- **Dijkstra pas à pas** (Q18–Q19) : marquer le minimum non marqué $s(M[s], \mathrm{Parent}[s])$, relaxer ses voisins, lire la distance finale dans la colonne F et remonter le chemin à rebours via Parent.
- **SQL** (Q20–Q22) : premier chiffre d'un entier par `CAST(... AS TEXT) LIKE '2%'` ; séparateur de milliers par `printf('%,d', ...)` + `REPLACE(..., ',', '_')` ; `DISTINCT` ; jointures sur clés étrangères (`ventes.num_client` → `clients.id`, `ventes.ref_produit` → `produits.id`) ; dates ISO comparées lexicographiquement.

**Pré-requis à revoir** : conversions `str`/`int` et piège de l'espace (annexe 3), slicing de listes et chaînes à pas 2, dictionnaires, listes de listes (aliasing), lecture d'image par `getpixel`, boucles `range` à pas, SQL (filtre, `LIKE`, `CAST`, `printf`, `REPLACE`, `DISTINCT`, `JOIN`, comparaison de dates).

**Questions classiques transposables à d'autres sujets** : Q2/Q4 (clé de contrôle modulo), Q6/Q9 (Luhn, très fréquent en TPC/TP), Q10 (matrice sans aliasing), Q11 (réduction par blocs), Q13–Q14 (test de motif dans une matrice), Q15–Q17 (rotation en place par cycles), Q18–Q19 (Dijkstra déroulé dans un tableau), Q20–Q22 (SQL : `LIKE` sur un `CAST`, formatage, jointures, dates).

**Limites** : la figure 6 (graphe des serveurs et poids) et le tableau M+ du Document Réponse sont des images non OCRisées → Q18–Q19 sont traitées en méthode, avec les seules valeurs déductibles du texte (B(2A), E choisi avec 3) ; aucune valeur numérique de chemin A → F n'est inventée. La revue détaille cette limite.
