# CCINP TSI — Informatique 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique d'informatique de la filière TSI (Concours Communs Polytechniques, session 2017, jeudi 4 mai, 14 h – 17 h, calculatrices interdites). Les réponses se rédigent sur le document réponse (DR), dans les cadres proposés ; lorsqu'une réponse est spécifique d'un langage, elle est proposée en Python, avec des indentations visibles. Le sujet, intitulé « Conception d'une application sportive "Rugby Manager" », comporte 28 questions (Q1 à Q28), chaque partie étant indépendante — on peut donc avancer même si une question bloque.

- **Partie I — Étude des modes jeu et statistiques** (Q1 à Q15) : traitement d'images avec numpy (affichage du terrain `stade.bmp`, couleur du gazon, couleurs interdites des maillots, floutage par moyenne puis flou gaussien), histogrammes et statistiques (min, max, moyenne) sur la matrice `resultat`, puis requêtes SQL sur les tables `Joueurs` et `Clubs`.
- **Q16 à Q23** : pages 10 à 12 du sujet, consacrées notamment à la représentation des nombres — Q22 porte sur l'écriture au format IEEE 754 simple précision (d'après le DR) — et à l'occupation mémoire des données numériques (Q23).
- **Partie IV — Entraînement à la passe vissée au rugby** (Q24 à Q28) : équation différentielle du premier ordre modélisant la vitesse du ballon, solution analytique pour une entrée échelon, résolution par la méthode d'Euler d'ordre 1 et tracé avec matplotlib.

Notions du programme mobilisées : tableaux numpy (`shape`, `dot`, `sum`, `exp`, `zeros`, `arange`), images (PIL, matplotlib), listes Python (construction, parcours, `append`, `len`), modèle relationnel et requêtes SQL (`SELECT`, `WHERE`, `JOIN`, `DISTINCT`, `COUNT`, `SUM`, `GROUP BY`), codage IEEE 754 simple précision, équation différentielle linéaire du premier ordre et méthode d'Euler.

Questions abordables à ne pas laisser passer : Q1–Q5 (manipulation d'image de base), Q10–Q12 (listes et statistiques), Q13–Q15 (SQL simples), Q24–Q26 (EDL et Euler, cœur de la partie IV). Questions plus techniques : Q6–Q9 (filtrage, noyaux), Q22–Q23 (IEEE 754, mémoire). Gestion du temps : la partie I concentre la majorité des questions ; prévoir environ 2 h pour elle, 30 min pour le bloc Q16–Q23, 30 min pour la partie IV.

**Précision sur les sources.** Le fichier texte extrait du sujet (`sujet.txt`) ne contient pas les pages 8, 10, 11, 12, 15 et 16 du PDF, ni la figure 1 (image du terrain), ni les annexes 1 (bibliothèque d'images, page 15) et 2 (matplotlib, page 16). En conséquence : Q11 et Q12 sont reconstituées à partir du texte de la page 7 et du squelette du DR (`def minMaxMoy(...)`) ; Q16 à Q21 ne sont pas lisibles et sont signalées comme telles (aucune valeur n'est inventée) ; Q22 n'est connue que par la ligne du DR et est traitée par la méthode générale ; les noms exacts des fonctions des annexes 1 et 2 n'étant pas vérifiables, les solutions utilisent les bibliothèques standard usuelles (PIL, numpy, matplotlib.pyplot). Les limites sont détaillées dans la revue.

## Partie I — Étude des modes jeu et statistiques

Rappel de cours : une image couleur (format BMP) est un tableau de pixels ; chaque pixel est un triplet (R, V, B) de trois entiers sur 8 bits (0 à 255). Avec numpy, l'image se lit dans un tableau de forme $(n, p, 3)$ : `tab[i, j]` est le pixel de la ligne $i$ et de la colonne $j$, `tab[i, j, k]` sa composante $k$. La bibliothèque PIL (`Image.open`) lit le fichier image, et `matplotlib.pyplot` (`imshow`, `show`) l'affiche.

**I.1 — Partie graphique du mode jeu**

### Q1

> [!INDICATION]
> Trois opérations demandées : changer de répertoire courant, ouvrir le fichier image dans une variable, afficher l'image. Quels modules standards font cela ?

> [!INDICATION]
> Le chemin de l'image est `C:/CCP`, le fichier s'appelle `stade.bmp` ; la variable imposée s'appelle `image_terrain`.

#### Solution

Le programme se place dans le dossier `C:/CCP`, ouvre l'image `stade.bmp` dans la variable `image_terrain` et l'affiche en arrière-plan :

```python
import os
os.chdir("C:/CCP")                         # se placer dans le dossier où se trouve l'image

from PIL import Image
image_terrain = Image.open("stade.bmp")    # ouvrir l'image et la stocker dans image_terrain

import matplotlib.pyplot as plt
plt.imshow(image_terrain)                  # afficher l'image en arrière-plan
plt.show()
```

(Les noms exacts des fonctions de la bibliothèque d'images décrite en annexe 1, page 15 — non extraite du PDF — ne sont pas vérifiables dans le texte ; la méthode demandée, changement de répertoire puis ouverture puis affichage, est celle du code ci-dessus, écrit avec les bibliothèques standard PIL et matplotlib.)

> [!METHODE]
> `os.chdir` change le répertoire courant : ensuite, `Image.open("stade.bmp")` trouve le fichier sans écrire tout le chemin. Toujours ouvrir l'image dans une variable avant de l'afficher.

### Q2

> [!INDICATION]
> Quelles propriétés de l'objet image donnent ses dimensions en pixels ? (PIL : attribut `size` ; numpy : attribut `shape` du tableau.)

> [!INDICATION]
> Attention à l'ordre : pour un tableau numpy de forme (n, p, 3), la longueur (nombre de colonnes, 620 px d'après l'énoncé) est `shape[1]` et la largeur (nombre de lignes) `shape[0]`.

#### Solution

Avec PIL, `image_terrain.size` renvoie le couple (longueur, largeur) en pixels ; avec numpy, les dimensions se lisent dans le `shape` du tableau de l'image :

```python
dim_long = image_terrain.size[0]    # dimension en longueur (nombre de colonnes : 620 px)
dim_larg = image_terrain.size[1]    # dimension en largeur (nombre de lignes)
print(dim_long, "×", dim_larg)      # affichage sous la forme "longueur × largeur"
```

Variante numpy : `tab = np.array(image_terrain)` puis `dim_long = tab.shape[1]` et `dim_larg = tab.shape[0]` (la première dimension d'un tableau d'image est le nombre de lignes).

> [!PIEGE]
> Ne pas inverser longueur et largeur : dans un tableau numpy `(n, p, 3)`, c'est `shape[1]` (les colonnes) qui vaut 620, pas `shape[0]`.

### Q3

> [!INDICATION]
> L'argument est l'image ; la sortie est la couleur d'un pixel bien choisi. Comment accéder au pixel (i, j) d'un tableau numpy ?

> [!INDICATION]
> Le pixel de référence doit être un des plus proches du centre du terrain — mais le centre tombe sur une ligne blanche (les lignes font 2 px de large) : il faut se décaler de 2 px pour viser le gazon.

#### Solution

```python
def coul(image):
    tab = np.array(image)
    n, p = tab.shape[0], tab.shape[1]
    # pixel de référence : au centre de l'image, à 2 px de la ligne centrale (large de 2 px)
    coul_ter = tab[n//2, p//2 + 2]
    return coul_ter
```

Le centre de l'image tombe sur une ligne (les lignes font 2 pixels de large) : on décale de 2 pixels pour viser le gazon et non la ligne blanche.

> [!METHODE]
> Pour lire la couleur « du terrain », ne jamais prendre un pixel sur une ligne : se placer au centre, puis se décaler de l'épaisseur de la ligne.

### Q4

> [!INDICATION]
> Quel est le type d'un élément `tab[i, j]` d'un tableau d'image (n, p, 3) ? Et combien de bits par composante, donc par pixel ?

#### Solution

`coul_ter` est un triplet (R, V, B) de trois entiers compris entre 0 et 255 — type `tuple` de trois `int`, ou `numpy.ndarray` de trois `uint8` selon ce que renvoie la bibliothèque d'images de l'annexe 1.

Un pixel est codé sur $3 \times 8 = 24$ bits (8 bits par composante rouge, vert, bleu).

> [!METHODE]
> Retenir : image couleur classique = 3 octets par pixel = 24 bits, soit $256^3 = 2^{24} = 16\,777\,216$ couleurs possibles.

### Q5

> [!INDICATION]
> Quelles sont les deux couleurs interdites pour les maillots ? L'énoncé les nomme : la couleur du terrain et celle du ballon et des lignes.

> [!INDICATION]
> La fonction `maillot` doit utiliser `coul` (Q3) pour la première, et la valeur du blanc (255, 255, 255) pour la seconde ; elle renvoie une liste.

#### Solution

```python
def maillot(image):
    coul_ter = coul(image)        # couleur du terrain (vert), interdite pour les maillots
    blanc = (255, 255, 255)       # couleur du ballon et des lignes, interdite
    return [coul_ter, blanc]      # liste des couleurs interdites
```

> [!PIEGE]
> Le blanc pur est (255, 255, 255), pas (255, 255, 0) ni une chaîne "white" : on manipule ici des triplets numériques.

**I.2 — Partie graphique du mode statistique**

Rappel de cours : le filtrage (ou convolution) d'une matrice $B$ par un noyau (masque) $A$ de taille $t \times t$ consiste, pour chaque élément intérieur $b_{ij}$, à extraire la fenêtre carrée $B_{ij}$ de taille $t$ centrée sur $b_{ij}$, à calculer le produit matriciel $B_{ij} * A$ (`np.dot`) et à sommer ses coefficients (`np.sum`) ; les éléments de bord, dont la fenêtre déborderait, sont recopiés tels quels.

### Q6

> [!INDICATION]
> Deux cas par élément : bordure (la fenêtre de taille t centrée en (i, j) déborde) → recopier b_ij ; intérieur → extraire la fenêtre, faire np.dot avec le filtre, sommer avec np.sum.

> [!INDICATION]
> Condition de bordure pour un filtre de taille t (impaire, t//2 de chaque côté) : i < t//2 ou i > n-1-t//2 (idem en j). Extraire la fenêtre avec des slices : matB[i-t//2 : i+t//2+1, j-t//2 : j+t//2+1].

#### Solution

On recopie les bords de `matB` et, pour chaque élément intérieur, on calcule la somme des coefficients du produit de la fenêtre $B_{ij}$ (carrée de taille `taille`, centrée sur $b_{ij}$) par le noyau `filtreA` :

```python
def filtrer1(filtreA, matB):
    n, p = matB.shape          # dimensions de matB, supérieures à celles du filtre
    t = filtreA.shape[0]       # taille du filtre (carré, taille impaire)
    C = np.zeros((n, p))
    for i in range(n):
        for j in range(p):
            if i < t//2 or i > n - 1 - t//2 or j < t//2 or j > p - 1 - t//2:
                C[i, j] = matB[i, j]                        # bordure : c_ij = b_ij
            else:
                B_ij = matB[i - t//2 : i + t//2 + 1, j - t//2 : j + t//2 + 1]
                C[i, j] = np.sum(np.dot(B_ij, filtreA))     # c_ij = somme des coeff. de B_ij * A
    return C
```

Vérification sur l'exemple de l'énoncé ($A = \frac{1}{9}$ partout, taille 3) : la fenêtre centrée sur l'élément ligne 2, colonne 2 (en 1-based) vaut $\begin{pmatrix}5&6&7\\-5&-6&-7\\1&1&1\end{pmatrix}$, son produit par $A$ a pour somme $6 - 6 + 1 = 1$ : on retrouve bien $c_{22} = 1$.

> [!METHODE]
> Un filtre de flou est un noyau dont la somme des coefficients vaut 1 : ici $A$ vaut $1/9$ partout, et le floutage est une moyenne des 9 voisins.

### Q7

> [!INDICATION]
> Une image couleur est un tableau n × p × 3 : il faut filtrer séparément chaque composante. Comment extraire la composante k ? matB[:, :, k].

> [!INDICATION]
> Construire C de même forme que matB, et remplir C[:, :, k] avec filtrer1 appliqué à matB[:, :, k], dans une boucle sur k de 0 à 2.

#### Solution

```python
def filtrer(filtreA, matB):
    n, p, _ = matB.shape
    C = np.zeros((n, p, 3))
    for k in range(3):                          # les 3 composantes R, V, B
        C[:, :, k] = filtrer1(filtreA, matB[:, :, k])
    return C
```

> [!PIEGE]
> Ne pas appliquer le filtre au tableau 3D entier : `np.dot` sur des tableaux 3D ne ferait pas la convolution voulue. Toujours séparer les 3 composantes.

### Q8

> [!INDICATION]
> Chaque élément (i, j) du filtre vaut k·exp(−(x²+y²)/(2σ²)) avec x = i − taille//2 et y = j − taille//2 (écarts au centre). Comment normaliser ensuite pour que la somme vaille 1 ?

> [!INDICATION]
> Diviser toute la matrice par np.sum(F) : c'est le coefficient k cherché.

#### Solution

Chaque élément du filtre vaut $k\,e^{-(x^2+y^2)/(2\sigma^2)}$, où $x$ et $y$ sont les écarts en lignes et en colonnes à l'élément central ; la constante $k$ est choisie pour que la somme des éléments vaille 1 :

```python
def matriceFlouGaussien(taille, sigma):
    F = np.zeros((taille, taille))
    for i in range(taille):
        for j in range(taille):
            x = i - taille//2      # écart en lignes au centre
            y = j - taille//2      # écart en colonnes au centre
            F[i, j] = np.exp(-(x**2 + y**2) / (2 * sigma**2))
    F = F / np.sum(F)              # k = 1 / somme : la somme des coefficients vaut 1
    return F
```

Vérification sur l'exemple de l'énoncé ($\sigma = 0{,}9$, taille 5) : le coefficient central vaut $198/1002$, ses voisins à distance 1 valent $107/1002$, à distance $\sqrt{2}$ valent $58/1002$, à distance 2 valent $17/1002$, etc., comme annoncé — la matrice obtenue est bien

$$\frac{1}{1002}\begin{pmatrix}1&9&17&9&1\\9&58&107&58&9\\17&107&198&107&17\\9&58&107&58&9\\1&9&17&9&1\end{pmatrix}$$

> [!METHODE]
> Flou gaussien = moyenne pondérée où le poids décroît avec la distance au centre selon une gaussienne ; plus σ est grand, plus les poids sont étalés, plus le flou est fort. La normalisation (somme = 1) évite de changer la luminosité globale de l'image.

### Q9

> [!INDICATION]
> Enchaîner les deux fonctions précédentes : construire le filtre avec matriceFlouGaussien(taille, sigma), puis l'appliquer à tabPix avec filtrer.

#### Solution

```python
def FloutageGaussien(tabPix, taille, sigma):
    filtre = matriceFlouGaussien(taille, sigma)
    return filtrer(filtre, tabPix)
```

**I.3 — Fonctionnalités du mode statistique**

Rappel de cours : la matrice `resultat` a une ligne par joueur (numéro de maillot en colonne 0) et 6 colonnes de statistiques : essais, passes réussies, plaquages réussis, plaquages manqués, franchissements de ligne, kilomètres parcourus. Un histogramme représente, en abscisse, le numéro du joueur et, en ordonnée, la valeur de la statistique choisie.

### Q10

> [!INDICATION]
> Quelles colonnes de resultat faut-il lire ? L'énoncé précise : l'histogramme porte sur les plaquages réussis, « la 4e colonne ».

> [!INDICATION]
> Construire deux listes par parcours des lignes : la 1re colonne (indice 0) pour x, la 4e (indice 3) pour y_plaR.

#### Solution

L'abscisse est le numéro du joueur (1re colonne de `resultat`), l'ordonnée le nombre de plaquages réussis (4e colonne, d'indice 3) :

```python
x = []         # abscisses : numéros des joueurs
y_plaR = []    # ordonnées : plaquages réussis
for i in range(len(resultat)):
    x.append(resultat[i][0])
    y_plaR.append(resultat[i][3])
```

Variante numpy : `x = resultat[:, 0]` et `y_plaR = resultat[:, 3]`.

> [!PIEGE]
> « 4e colonne » = indice 3 en Python (les indices commencent à 0).

### Q11

> [!INDICATION]
> Relire le texte de la page 7 (la question elle-même est page 8, absente du texte extrait) : on veut deux listes construites simultanément, barre et abscisse, telles que abscisse ait autant d'éléments que barre.

> [!INDICATION]
> Pour chaque i, ajouter à barre les valeurs de 0 à y_plaR[i] par pas de 0,1, et à chaque fois ajouter x[i] à abscisse.

#### Solution

La question Q11 (page 8, absente du texte extrait) porte, d'après le texte de la page 7 qui la précède, sur la construction simultanée des deux listes `barre` et `abscisse` : pour chaque joueur $i$, les valeurs de 0 à `y_plaR[i]` incluses par pas de 0,1 dans `barre`, et autant de valeurs `x[i]` dans `abscisse` :

```python
barre = []       # ordonnées des barres
abscisse = []    # abscisse associée à chaque ordonnée
for i in range(len(x)):
    v = 0.0
    while v <= y_plaR[i]:
        barre.append(v)          # valeur de 0 à y_plaR[i] incluse, pas de 0,1
        abscisse.append(x[i])    # autant d'éléments que barre, tous égaux à x[i]
        v = v + 0.1
```

`barre` et `abscisse` ont la même longueur ; `plt.plot(abscisse, barre)` trace alors les barres de l'histogramme.

> [!PIEGE]
> La borne y_plaR[i] doit être incluse : la condition d'arrêt est `v <= y_plaR[i]`, pas `v < y_plaR[i]`.

### Q12

> [!INDICATION]
> Le squelette du DR impose `def minMaxMoy(...)` et l'objectif de la sous-partie annonce « performances moyennes, minimales et maximales » : calculer, pour chaque colonne de resultat, le min, le max et la moyenne sur les joueurs.

> [!INDICATION]
> Parcourir les colonnes j de 0 à p-1 ; pour chacune, extraire la colonne, puis min(col), max(col) et sum(col)/n. Renvoyer les trois listes.

#### Solution

D'après le squelette du DR (`def minMaxMoy(...)`) et l'objectif annoncé de la sous-partie I.3, la fonction renvoie, pour chaque statistique (chaque colonne de `resultat`), le minimum, le maximum et la moyenne sur les joueurs de l'équipe :

```python
def minMaxMoy(resultat):
    n = len(resultat)        # nombre de joueurs (lignes)
    p = len(resultat[0])     # nombre de statistiques (6 colonnes)
    mini = []
    maxi = []
    moy = []
    for j in range(p):
        col = [resultat[i][j] for i in range(n)]
        mini.append(min(col))
        maxi.append(max(col))
        moy.append(sum(col) / n)
    return mini, maxi, moy
```

Variante numpy : `return resultat.min(axis=0), resultat.max(axis=0), resultat.mean(axis=0)`.

> [!METHODE]
> Min, max et moyenne se calculent « par statistique » (par colonne), pas par joueur : comparer les essais d'un joueur à ses kilomètres n'aurait pas de sens.

## Requêtes SQL sur les tables Joueurs et Clubs (Q13 à Q15)

Rappel de cours : dans le modèle relationnel, `Clubs(Id_Club, Nom, Budget_total)` a pour clé primaire `Id_Club`, référencée par la clé étrangère `Id_Club` de `Joueurs(Nom, Poste, Age, Poids, Taille, VMA, Id_Club, Salaire)`. Syntaxe utile : `SELECT ... FROM ... WHERE ...`, jointure `FROM A JOIN B ON A.cle = B.cle`, agrégats `COUNT(*)` et `SUM(colonne)`, regroupement `GROUP BY`, dédoublonnage `DISTINCT`. Ici `Salaire` est en euros et `Budget_total` en millions d'euros.

### Q13

> [!INDICATION]
> Deux conditions sur la même table Joueurs : Age > 23 et VMA > 13, reliées par AND.

#### Solution

```sql
SELECT *
FROM Joueurs
WHERE Age > 23 AND VMA > 13;
```

Sur l'extrait de table donné dans le sujet, seul Nkang Jesus a plus de 23 ans (27 ans) mais sa VMA est 12,9 km/h : la requête renvoie un résultat vide sur ces quatre lignes.

> [!METHODE]
> « Plus de 23 ans » se traduit par `Age > 23` (strict), pas `>=`.

### Q14

> [!INDICATION]
> Première requête : les clubs possédant au moins un joueur dont le salaire dépasse 30 000 € — joindre Clubs et Joueurs sur Id_Club, filtrer sur Salaire, et ne pas oublier DISTINCT (un club peut avoir plusieurs joueurs concernés).

> [!INDICATION]
> Seconde requête : compter les joueurs du Stade Toulousain au poste de Talonneur — joindre pour trouver l'Id_Club du club nommé 'Stade Toulousain' (31 dans l'extrait), filtrer sur Poste, et agréger avec COUNT(*).

#### Solution

Clubs dont au moins un joueur a un salaire supérieur à 30 000 € :

```sql
SELECT DISTINCT Clubs.Nom
FROM Clubs JOIN Joueurs ON Clubs.Id_Club = Joueurs.Id_Club
WHERE Joueurs.Salaire > 30000;
```

Nombre de joueurs du Stade Toulousain (Id_Club = 31) au poste de Talonneur :

```sql
SELECT COUNT(*)
FROM Joueurs JOIN Clubs ON Joueurs.Id_Club = Clubs.Id_Club
WHERE Clubs.Nom = 'Stade Toulousain' AND Joueurs.Poste = 'Talonneur';
```

> [!PIEGE]
> Sans DISTINCT, la première requête renverrait le nom du club une fois par joueur concerné. Sur l'extrait, les salaires > 30 000 € sont ceux de Nkang Jesus (35 000, club 10) et Ramis Thomas (40 000, club 31 = Stade Toulousain).

### Q15

> [!INDICATION]
> Par club : sommer les salaires des joueurs (SUM + GROUP BY sur Id_Club) et diviser par le budget total du club. Attention : le budget est en millions d'euros et les salaires en euros.

> [!INDICATION]
> Le résultat est un pourcentage : multiplier par 100, et par 1/10^6 pour l'unité. Penser à 100.0 * pour forcer un calcul en réel.

#### Solution

Le rapport masse salariale / budget total, en pourcentage, se calcule pour chaque club (attention aux unités : `Salaire` en euros, `Budget_total` en millions d'euros, d'où le facteur $10^6$) :

```sql
SELECT Clubs.Nom,
       100.0 * SUM(Joueurs.Salaire) / (Clubs.Budget_total * 1000000) AS Pourcentage
FROM Joueurs JOIN Clubs ON Joueurs.Id_Club = Clubs.Id_Club
GROUP BY Clubs.Id_Club, Clubs.Nom;
```

Sur l'extrait du sujet, le Stade Toulousain donne $100 \times 40\,000 / (150 \times 10^6) \approx 0{,}0267\ \%$ de son budget.

> [!PIEGE]
> Piège d'unité : diviser des euros par des millions d'euros sans conversion fausserait le résultat d'un facteur $10^6$.

## Q16 à Q23 — pages 10 à 12 du sujet (absentes du texte extrait)

Rappel de cours (utile pour Q22–Q23) : le format IEEE 754 simple précision code un réel sur 32 bits — 1 bit de signe, 8 bits d'exposant biaisé de 127, 23 bits de mantisse (bit de poids fort implicite) ; la double précision code sur 64 bits (1 + 11 + 52). La mémoire occupée par des données vaut nombre de valeurs × taille d'une valeur.

Les pages 10, 11 et 12 du PDF ne figurent pas dans `sujet.txt`. Les questions Q16 à Q21 ne sont donc pas lisibles ; seules Q22 et Q23 sont partiellement connues (par le DR et par le haut de la page 13). Aucune réponse n'est inventée pour les questions illisibles.

### Q16

> [!INDICATION]
> Vérifier si l'énoncé de Q16 figure dans le sujet papier (page 10) : il est absent de l'extraction texte utilisée ici.

#### Solution

Énoncé non présent dans le texte extrait du sujet (page 10 absente de `sujet.txt`) : aucune réponse ne peut être donnée sans inventer de données. Contexte connu : Q16 suit les requêtes SQL de Q13–Q15 et précède Q22 (écriture au format IEEE 754 simple précision).

### Q17

> [!INDICATION]
> L'énoncé de Q17 (page 10 ou 11) est absent de l'extraction texte : se reporter au sujet papier.

#### Solution

Énoncé non présent dans le texte extrait du sujet (page 10 ou 11 absente de `sujet.txt`) : question non traitable à partir du seul texte, sans invention.

### Q18

> [!INDICATION]
> L'énoncé de Q18 (page 11) est absent de l'extraction texte : se reporter au sujet papier.

#### Solution

Énoncé non présent dans le texte extrait du sujet (page 11 absente de `sujet.txt`) : question non traitable à partir du seul texte, sans invention.

### Q19

> [!INDICATION]
> L'énoncé de Q19 (page 11) est absent de l'extraction texte : se reporter au sujet papier.

#### Solution

Énoncé non présent dans le texte extrait du sujet (page 11 absente de `sujet.txt`) : question non traitable à partir du seul texte, sans invention.

### Q20

> [!INDICATION]
> L'énoncé de Q20 (page 12) est absent de l'extraction texte : se reporter au sujet papier.

#### Solution

Énoncé non présent dans le texte extrait du sujet (page 12 absente de `sujet.txt`) : question non traitable à partir du seul texte, sans invention.

### Q21

> [!INDICATION]
> L'énoncé de Q21 (page 12) est absent de l'extraction texte : se reporter au sujet papier.

#### Solution

Énoncé non présent dans le texte extrait du sujet (page 12 absente de `sujet.txt`) : question non traitable à partir du seul texte, sans invention.

### Q22

> [!INDICATION]
> D'après la ligne du DR, il faut écrire un réel au format IEEE 754 simple précision (32 bits) : décomposer en signe, exposant biaisé sur 8 bits, mantisse sur 23 bits.

> [!INDICATION]
> Pour un réel x non nul : écrire |x| = 1,m × 2^e, poser E = e + 127, coder E sur 8 bits et la partie fractionnaire de 1,m sur 23 bits (le 1 de poids fort est implicite).

#### Solution

D'après la ligne du DR (« Écriture au format IEEE 754 simple précision »), il s'agit d'écrire un nombre réel au format IEEE 754 simple précision (32 bits). Méthode générale :

- bit 31 : le signe $s$ (0 si $x \geq 0$, 1 sinon) ;
- on écrit $|x| = 1,m \times 2^{e}$ ; l'exposant biaisé $E = e + 127$ est codé sur les 8 bits suivants ;
- la mantisse $m$ (partie fractionnaire de $1,m$, dont le bit de poids fort 1 est implicite) est codée sur les 23 bits de poids faible ;
- cas particuliers : $E = 0$ avec mantisse nulle → $x = 0$ ; $E = 255$ → $\pm\infty$ (mantisse nulle) ou NaN.

Exemple d'application (illustratif) : $13{,}25 = 1101{,}01_2 = 1{,}10101_2 \times 2^3$, donc $s = 0$, $E = 130 = 10000010_2$, mantisse $10101\,0000\ldots0$ :

$$0\ 10000010\ 10101000000000000000000$$

> [!METHODE]
> Ordre des 32 bits : signe | exposant (8 bits) | mantisse (23 bits). L'exposant stocké est toujours l'exposant réel + 127 (biais), ce qui permet de comparer les nombres comme des entiers.

### Q23

> [!INDICATION]
> La mémoire occupée vaut nombre de valeurs numériques × taille d'une valeur en octets ; 1 ko = 1000 o. Quelles sont les données numériques connues du texte (table Joueurs, image stade.bmp) et combien de bits par valeur / par pixel ?

> [!INDICATION]
> Pour la comparaison simple / double précision : simple = 32 bits (1+8+23), environ 7 chiffres significatifs, plage ≈ 10^±38 ; double = 64 bits (1+11+52), environ 16 chiffres, plage ≈ 10^±308. Quels avantages et inconvénients de la simple précision ?

#### Solution

Méthode : la mémoire occupée vaut nombre de valeurs numériques $\times$ taille d'une valeur en octets (avec 1 ko = 1000 o). En simple précision IEEE 754, une valeur occupe 32 bits = 4 o ; en double précision, 64 bits = 8 o.

Applications déductibles du texte (le jeu de données exact visé par « les données numériques » est défini dans les pages 10–12 absentes du texte ; on donne les formules) :

- table `Joueurs` : 6 attributs numériques par joueur (Age, Poids, Taille, VMA, Id_Club, Salaire), soit $6 \times 4 = 24$ o par joueur en simple précision, c'est-à-dire $24\,n$ o $= 0{,}024\,n$ ko pour $n$ joueurs (contre $48\,n$ o en double précision) ;
- image `stade.bmp` : largeur 620 px (donnée du texte), hauteur $H$ lisible uniquement sur la figure 1 ; un pixel occupe 24 bits = 3 o (Q4), d'où $620 \times H \times 3 = 1860\,H$ o $= 1{,}86\,H$ ko.

Format simple précision (float32 : 1 bit de signe + 8 bits d'exposant biaisé de 127 + 23 bits de mantisse) contre double précision (float64 : 1 + 11 + 52) :

- **simple précision** : précision relative d'environ $2^{-24} \approx 6 \times 10^{-8}$, soit environ 7 chiffres significatifs décimaux, pour des valeurs d'environ $10^{-38}$ à $10^{38}$. Avantages : deux fois moins de mémoire (4 o par valeur), calculs et transferts plus rapides, précision suffisante pour des pixels ou des statistiques sportives. Inconvénients : arrondis plus fréquents et erreurs qui se cumulent, plage de valeurs limitée (risque de dépassement par le haut ou par le bas).
- **double précision** : environ 16 chiffres significatifs ($2^{-53} \approx 1{,}1 \times 10^{-16}$), plage d'environ $10^{-308}$ à $10^{308}$. Avantage : grande précision et grande plage, indispensable au calcul scientifique exigeant. Inconvénient : 8 o par valeur, donc mémoire et temps de calcul doublés par rapport à la simple précision.

> [!PIEGE]
> Ne pas confondre taille d'un pixel en mémoire (24 bits = 3 o, Q4) et taille d'un nombre flottant en simple précision (32 bits = 4 o) : le codage IEEE 754 concerne les flottants, pas les octets RVB d'un pixel.

## Partie IV — Entraînement à la passe vissée au rugby

Rappel de cours : l'équation $\tau \frac{dv}{dt} + v = K_c\,u(t)$ est une équation différentielle linéaire du premier ordre à coefficients constants. Pour une entrée échelon $u(t) = U_0$ et une condition initiale nulle, la solution s'écrit $v(t) = v_{permanent} + (v(0) - v_{permanent})e^{-t/\tau}$ avec $v_{permanent} = K_c U_0$. La méthode d'Euler d'ordre 1 discrétise $v'(t) = f(t, v)$ par $v_{k+1} = v_k + \Delta t \cdot f(t_k, v_k)$.

### Q24

> [!INDICATION]
> Construire la liste des temps de 0 à tmax par pas de `pas` : initialiser une liste vide et une variable t à 0, puis boucler tant que t <= tmax en ajoutant t puis en incrémentant.

#### Solution

```python
def liste_temps(pas, tmax):
    temps = []
    t = 0.0
    while t <= tmax:
        temps.append(t)
        t = t + pas
    return temps
```

> [!METHODE]
> `while t <= tmax` inclut la borne tmax ; avec un pas de 0,2 et tmax = 1, on obtient [0.0, 0.2, 0.4, 0.6, 0.8, 1.0].

### Q25

> [!INDICATION]
> Résoudre l'EDL du premier ordre : mettre sous forme canonique v' + v/τ = Kc·U0/τ, reconnaître la solution permanente Kc·U0, écrire la solution générale avec la constante d'intégration, et utiliser v(0) = 0.

> [!INDICATION]
> La fonction vitesse(k, tau, u, temps) renvoie la liste des k·u·(1 − exp(−t/τ)) pour t dans temps.

#### Solution

L'équation $\tau \dfrac{dv}{dt} + v = K_c\,u(t)$ avec l'entrée échelon $u(t) = U_0$ se réécrit :

$$\frac{dv}{dt} + \frac{1}{\tau}\,v = \frac{K_c U_0}{\tau}$$

Solution générale $v(t) = K_c U_0 + A\,e^{-t/\tau}$ ; la condition initiale nulle $v(0) = 0$ donne $A = -K_c U_0$, d'où :

$$\boxed{v(t) = K_c\,U_0 \left(1 - e^{-t/\tau}\right)}$$

```python
def vitesse(k, tau, u, temps):
    L = []
    for t in temps:
        L.append(k * u * (1 - np.exp(-t / tau)))
    return L
```

> [!METHODE]
> Réponse à un échelon d'un système du premier ordre : exponentielle de constante de temps τ, régime permanent Kc·U0 atteint asymptotiquement (pratiquement à t ≈ 5τ).

### Q26

> [!INDICATION]
> Euler d'ordre 1 : v_{k+1} = v_k + pas · f(t_k, v_k). Quelle est f ici ? Relire l'équation τ·v' + v = Kc·U0 pour isoler v'.

> [!INDICATION]
> Le pas se lit dans la liste temps : pas = temps[1] − temps[0]. La condition initiale nulle donne v_0 = 0, et la fonction renvoie la liste des v_k.

#### Solution

La méthode d'Euler d'ordre 1 applique $v_{k+1} = v_k + \Delta t \cdot f(t_k, v_k)$ avec $f(t, v) = \dfrac{K_c U_0 - v}{\tau}$ (d'après $\tau v' + v = K_c U_0$) et $\Delta t = $ pas :

$$\boxed{v_{k+1} = v_k + \Delta t\,\frac{K_c\,U_0 - v_k}{\tau}}$$

```python
def ordre1_euler(Kc, tau, U0, temps):
    pas = temps[1] - temps[0]
    v = 0.0                       # condition initiale nulle
    L = [v]
    for k in range(1, len(temps)):
        v = v + pas * (Kc * U0 - v) / tau
        L.append(v)
    return L
```

> [!PIEGE]
> Ne pas oublier le terme source Kc·U0 dans f : v' = (Kc·U0 − v)/τ, pas −v/τ. Et la liste renvoyée commence par la condition initiale v_0 = 0.

### Q27

> [!INDICATION]
> Une boucle for sur la liste des pas [0.2, 0.4, 0.6] (l'énoncé écrit [0,2; 0,4; 0,6] en notation française) ; à chaque pas, reconstruire la liste des temps puis appeler ordre1_euler.

#### Solution

```python
for pas in [0.2, 0.4, 0.6]:
    temps = liste_temps(pas, tmax)        # tmax : borne supérieure des temps (énoncé)
    v = ordre1_euler(Kc, tau, U0, temps)  # résolution pour ce pas de discrétisation
    # conserver le couple (temps, v) pour le tracé de Q28
```

> [!METHODE]
> Tester plusieurs pas de discrétisation permet de vérifier la convergence du schéma : plus le pas est petit, plus la courbe d'Euler se rapproche de la solution analytique.

### Q28

> [!INDICATION]
> Tracer avec matplotlib (annexe 2) : pour chaque pas, plt.plot(temps, v, label=...). Ajouter la solution analytique de Q25 en pointillés, les labels d'axes, la légende, puis plt.show().

#### Solution

```python
import matplotlib.pyplot as plt

for pas in [0.2, 0.4, 0.6]:
    temps = liste_temps(pas, tmax)
    v = ordre1_euler(Kc, tau, U0, temps)
    plt.plot(temps, v, label="Euler, pas = " + str(pas))

# solution analytique (Q25) en pointillés
temps_ref = liste_temps(0.01, tmax)
plt.plot(temps_ref, vitesse(Kc, tau, U0, temps_ref), "--", label="solution analytique")

plt.xlabel("t")
plt.ylabel("v(t)")
plt.legend()
plt.show()
```

> [!METHODE]
> Superposer la courbe analytique (Q25) aux courbes d'Euler est le réflexe de vérification : l'écart doit diminuer quand le pas diminue (Euler d'ordre 1 est d'autant meilleur que le pas est petit).

## Bilan

- **Traitement d'images avec numpy** : une image couleur est un tableau $n \times p \times 3$ ; le filtrage (floutage) est une convolution par un noyau (masque) : on recopie les bords et, à l'intérieur, $c_{ij} = \sum (B_{ij} * A)$ ; le flou gaussien pondère par $e^{-(x^2+y^2)/(2\sigma^2)}$ avec un noyau normalisé (somme 1). Ne jamais filtrer le tableau 3D d'un coup : traiter chaque composante R, V, B séparément.
- **Statistiques** : histogramme (abscisses = numéros des joueurs, ordonnées = la statistique choisie ; « 4e colonne » = indice 3), puis min, max et moyenne par colonne de la matrice `resultat`.
- **SQL** : jointures sur les clés, agrégats `COUNT` et `SUM`, `GROUP BY`, `DISTINCT` contre les doublons ; penser aux unités (salaire en euros, budget en millions d'euros) et aux inégalités strictes (`>` et non `>=`).
- **IEEE 754 simple précision** : 32 bits (1 signe + 8 exposant biaisé de 127 + 23 mantisse), environ 7 chiffres significatifs, plage $\approx 10^{\pm 38}$ ; la double précision (64 bits) offre 16 chiffres et $\approx 10^{\pm 308}$ au prix d'une mémoire doublée. Ne pas confondre codage d'un pixel (24 bits) et codage d'un flottant (32 ou 64 bits).
- **Équation différentielle du 1er ordre à entrée échelon** : $v(t) = K_c U_0 (1 - e^{-t/\tau})$ ; schéma d'Euler d'ordre 1 : $v_{k+1} = v_k + \Delta t\,(K_c U_0 - v_k)/\tau$ — plus le pas est petit, plus la courbe numérique épouse la solution analytique ; tracer les deux pour vérifier.
- **Pièges classiques de Python croisés dans ce sujet** : indice de la « 4e colonne » = 3 ; `shape` d'une image = (lignes, colonnes, 3) ; inclusion de la borne dans une boucle `while` ; filtrage composante par composante.
