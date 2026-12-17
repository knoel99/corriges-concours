# CCINP TSI — Informatique 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique d'informatique de la filière TSI (Concours Communs Polytechniques, session 2017, jeudi 4 mai, 14 h – 17 h, calculatrices interdites). Les réponses se rédigent sur le document réponse (DR) ; lorsqu'une réponse est spécifique d'un langage, elle est proposée en Python. Le sujet, intitulé « Conception d'une application sportive "Rugby Manager" », comporte 28 questions (Q1 à Q28), chaque partie étant indépendante.

- **Partie I — Étude des modes jeu et statistiques** (Q1 à Q15) : traitement d'images avec numpy (affichage du terrain, couleur du gazon, couleurs interdites des maillots, floutage par moyenne puis flou gaussien), histogrammes et statistiques (min, max, moyenne) sur la matrice `resultat`, puis requêtes SQL sur les tables `Joueurs` et `Clubs`.
- **Q16 à Q23** : pages 10 à 12 du sujet, consacrées notamment à la représentation des nombres — Q22 porte sur l'écriture au format IEEE 754 simple précision (d'après le DR) — et à l'occupation mémoire des données numériques (Q23).
- **Partie IV — Entraînement à la passe vissée au rugby** (Q24 à Q28) : équation différentielle du premier ordre modélisant la vitesse du ballon, solution analytique pour une entrée échelon, résolution par la méthode d'Euler d'ordre 1 et tracé avec matplotlib.

Notions mobilisées : tableaux numpy (`shape`, `dot`, `sum`, `exp`, `zeros`), images (PIL, matplotlib), listes Python, modèle relationnel et requêtes SQL (`SELECT`, `WHERE`, `JOIN`, `COUNT`, `SUM`, `GROUP BY`), codage IEEE 754 simple précision, équation différentielle linéaire du premier ordre et méthode d'Euler.

**Précision sur les sources.** Le fichier texte extrait du sujet (`sujet.txt`) ne contient pas les pages 8, 10, 11, 12, 15 et 16 du PDF, ni la figure 1 (image du terrain), ni les annexes 1 (bibliothèque d'images, page 15) et 2 (matplotlib, page 16). En conséquence : Q11 et Q12 sont reconstituées à partir du texte de la page 7 et du squelette du DR (`def minMaxMoy(...)`) ; Q16 à Q21 ne sont pas lisibles et sont signalées comme telles ; Q22 n'est connue que par la ligne du DR et est traitée par la méthode générale ; les noms exacts des fonctions des annexes 1 et 2 n'étant pas vérifiables, les solutions utilisent les bibliothèques standard usuelles (PIL, numpy, matplotlib.pyplot). Aucune valeur non déductible du texte n'est inventée ; les limites sont détaillées dans la revue.

## Partie I — Étude des modes jeu et statistiques

**I.1 — Partie graphique du mode jeu**

### Q1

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

### Q2

#### Solution

Avec PIL, `image_terrain.size` renvoie le couple (longueur, largeur) en pixels ; avec numpy, les dimensions se lisent dans le `shape` du tableau de l'image :

```python
dim_long = image_terrain.size[0]    # dimension en longueur (nombre de colonnes : 620 px)
dim_larg = image_terrain.size[1]    # dimension en largeur (nombre de lignes)
print(dim_long, "×", dim_larg)      # affichage sous la forme "longueur × largeur"
```

Variante numpy : `tab = np.array(image_terrain)` puis `dim_long = tab.shape[1]` et `dim_larg = tab.shape[0]` (la première dimension d'un tableau d'image est le nombre de lignes).

### Q3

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

### Q4

#### Solution

`coul_ter` est un triplet (R, V, B) de trois entiers compris entre 0 et 255 — type `tuple` de trois `int`, ou `numpy.ndarray` de trois `uint8` selon ce que renvoie la bibliothèque d'images de l'annexe 1.

Un pixel est codé sur $3 \times 8 = 24$ bits (8 bits par composante rouge, vert, bleu).

### Q5

#### Solution

```python
def maillot(image):
    coul_ter = coul(image)        # couleur du terrain (vert), interdite pour les maillots
    blanc = (255, 255, 255)       # couleur du ballon et des lignes, interdite
    return [coul_ter, blanc]      # liste des couleurs interdites
```

**I.2 — Partie graphique du mode statistique**

### Q6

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

### Q7

#### Solution

```python
def filtrer(filtreA, matB):
    n, p, _ = matB.shape
    C = np.zeros((n, p, 3))
    for k in range(3):                          # les 3 composantes R, V, B
        C[:, :, k] = filtrer1(filtreA, matB[:, :, k])
    return C
```

### Q8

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

Vérification sur l'exemple de l'énoncé ($\sigma = 0{,}9$, taille 5) : le coefficient central vaut $198/1002$, ses voisins à distance 1 valent $107/1002$, à distance $\sqrt{2}$ valent $58/1002$, etc., comme annoncé.

### Q9

#### Solution

```python
def FloutageGaussien(tabPix, taille, sigma):
    filtre = matriceFlouGaussien(taille, sigma)
    return filtrer(filtre, tabPix)
```

**I.3 — Fonctionnalités du mode statistique**

### Q10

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

### Q11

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

### Q12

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

## Requêtes SQL sur les tables Joueurs et Clubs (Q13 à Q15)

Rappel du schéma lu dans le texte : table `Joueurs(Nom, Poste, Age, Poids, Taille, VMA, Id_Club, Salaire)` avec `Salaire` en euros, et table `Clubs(Id_Club, Nom, Budget_total)` avec `Budget_total` en millions d'euros ; `Id_Club` est la clé primaire de `Clubs` et la clé étrangère de `Joueurs`.

### Q13

#### Solution

```sql
SELECT *
FROM Joueurs
WHERE Age > 23 AND VMA > 13;
```

Sur l'extrait de table donné dans le sujet, seul Nkang Jesus a plus de 23 ans (27 ans) mais sa VMA est 12,9 km/h : la requête renvoie un résultat vide sur ces quatre lignes.

### Q14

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

### Q15

#### Solution

Le rapport masse salariale / budget total, en pourcentage, se calcule pour chaque club (attention aux unités : `Salaire` en euros, `Budget_total` en millions d'euros, d'où le facteur $10^6$) :

```sql
SELECT Clubs.Nom,
       100.0 * SUM(Joueurs.Salaire) / (Clubs.Budget_total * 1000000) AS Pourcentage
FROM Joueurs JOIN Clubs ON Joueurs.Id_Club = Clubs.Id_Club
GROUP BY Clubs.Id_Club, Clubs.Nom;
```

Sur l'extrait du sujet, le Stade Toulousain donne $100 \times 40\,000 / (150 \times 10^6) \approx 0{,}0267\ \%$ de son budget.

## Q16 à Q23 — pages 10 à 12 du sujet (absentes du texte extrait)

Les pages 10, 11 et 12 du PDF ne figurent pas dans `sujet.txt`. Les questions Q16 à Q21 ne sont donc pas lisibles ; seules Q22 et Q23 sont partiellement connues (par le DR et par le haut de la page 13). Aucune réponse n'est inventée pour les questions illisibles.

### Q16

#### Solution

Énoncé non présent dans le texte extrait du sujet (page 10 absente de `sujet.txt`) : aucune réponse ne peut être donnée sans inventer de données. Contexte connu : Q16 suit les requêtes SQL de Q13–Q15 et précède Q22 (écriture au format IEEE 754 simple précision).

### Q17

#### Solution

Énoncé non présent dans le texte extrait du sujet (page 10 ou 11 absente de `sujet.txt`) : question non traitable à partir du seul texte, sans invention.

### Q18

#### Solution

Énoncé non présent dans le texte extrait du sujet (page 11 absente de `sujet.txt`) : question non traitable à partir du seul texte, sans invention.

### Q19

#### Solution

Énoncé non présent dans le texte extrait du sujet (page 11 absente de `sujet.txt`) : question non traitable à partir du seul texte, sans invention.

### Q20

#### Solution

Énoncé non présent dans le texte extrait du sujet (page 12 absente de `sujet.txt`) : question non traitable à partir du seul texte, sans invention.

### Q21

#### Solution

Énoncé non présent dans le texte extrait du sujet (page 12 absente de `sujet.txt`) : question non traitable à partir du seul texte, sans invention.

### Q22

#### Solution

D'après la ligne du DR (« Écriture au format IEEE 754 simple précision »), il s'agit d'écrire un nombre réel au format IEEE 754 simple précision (32 bits). Méthode générale :

- bit 31 : le signe $s$ (0 si $x \geq 0$, 1 sinon) ;
- on écrit $|x| = 1,m \times 2^{e}$ ; l'exposant biaisé $E = e + 127$ est codé sur les 8 bits suivants ;
- la mantisse $m$ (partie fractionnaire de $1,m$, dont le bit de poids fort 1 est implicite) est codée sur les 23 bits de poids faible ;
- cas particuliers : $E = 0$ avec mantisse nulle → $x = 0$ ; $E = 255$ → $\pm\infty$ (mantisse nulle) ou NaN.

Exemple d'application (illustratif) : $13{,}25 = 1101{,}01_2 = 1{,}10101_2 \times 2^3$, donc $s = 0$, $E = 130 = 10000010_2$, mantisse $10101\,0000\ldots0$ :

$$0\ 10000010\ 10101000000000000000000$$

### Q23

#### Solution

Méthode : la mémoire occupée vaut nombre de valeurs numériques $\times$ taille d'une valeur en octets (avec 1 ko = 1000 o). En simple précision IEEE 754, une valeur occupe 32 bits = 4 o ; en double précision, 64 bits = 8 o.

Applications déductibles du texte (le jeu de données exact visé par « les données numériques » est défini dans les pages 10–12 absentes du texte ; on donne les formules) :

- table `Joueurs` : 6 attributs numériques par joueur (Age, Poids, Taille, VMA, Id_Club, Salaire), soit $6 \times 4 = 24$ o par joueur en simple précision, c'est-à-dire $24\,n$ o $= 0{,}024\,n$ ko pour $n$ joueurs (contre $48\,n$ o en double précision) ;
- image `stade.bmp` : largeur 620 px (donnée du texte), hauteur $H$ lisible uniquement sur la figure 1 ; un pixel occupe 24 bits = 3 o (Q4), d'où $620 \times H \times 3 = 1860\,H$ o $= 1{,}86\,H$ ko.

Format simple précision (float32 : 1 bit de signe + 8 bits d'exposant biaisé de 127 + 23 bits de mantisse) contre double précision (float64 : 1 + 11 + 52) :

- **simple précision** : précision relative d'environ $2^{-24} \approx 6 \times 10^{-8}$, soit environ 7 chiffres significatifs décimaux, pour des valeurs d'environ $10^{-38}$ à $10^{38}$. Avantages : deux fois moins de mémoire (4 o par valeur), calculs et transferts plus rapides, précision suffisante pour des pixels ou des statistiques sportives. Inconvénients : arrondis plus fréquents et erreurs qui se cumulent, plage de valeurs limitée (risque de dépassement par le haut ou par le bas).
- **double précision** : environ 16 chiffres significatifs ($2^{-53} \approx 1{,}1 \times 10^{-16}$), plage d'environ $10^{-308}$ à $10^{308}$. Avantage : grande précision et grande plage, indispensable au calcul scientifique exigeant. Inconvénient : 8 o par valeur, donc mémoire et temps de calcul doublés par rapport à la simple précision.

## Partie IV — Entraînement à la passe vissée au rugby

### Q24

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

### Q25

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

### Q26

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

### Q27

#### Solution

```python
for pas in [0.2, 0.4, 0.6]:
    temps = liste_temps(pas, tmax)        # tmax : borne supérieure des temps (énoncé)
    v = ordre1_euler(Kc, tau, U0, temps)  # résolution pour ce pas de discrétisation
    # conserver le couple (temps, v) pour le tracé de Q28
```

### Q28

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

## Bilan

- **Traitement d'images avec numpy** : une image couleur est un tableau $n \times p \times 3$ ; le filtrage (floutage) est une convolution par un noyau (masque) : on recopie les bords et, à l'intérieur, $c_{ij} = \sum (B_{ij} * A)$ ; le flou gaussien pondère par $e^{-(x^2+y^2)/(2\sigma^2)}$ avec un noyau normalisé (somme 1).
- **Statistiques** : histogramme (abscisses = numéros des joueurs, ordonnées = la statistique choisie), puis min, max et moyenne par colonne de la matrice `resultat`.
- **SQL** : jointures sur les clés, agrégats `COUNT` et `SUM`, `GROUP BY` ; penser aux unités (salaire en euros, budget en millions d'euros) et à `DISTINCT` quand une jointure peut dupliquer.
- **IEEE 754 simple précision** : 32 bits (1 signe + 8 exposant biaisé + 23 mantisse), environ 7 chiffres significatifs, plage $\approx 10^{\pm 38}$ ; la double précision (64 bits) offre 16 chiffres et $\approx 10^{\pm 308}$ au prix d'une mémoire doublée.
- **Équation différentielle du 1er ordre à entrée échelon** : $v(t) = K_c U_0 (1 - e^{-t/\tau})$ ; schéma d'Euler d'ordre 1 : $v_{k+1} = v_k + \Delta t\,(K_c U_0 - v_k)/\tau$ — plus le pas est petit, plus la courbe numérique épouse la solution analytique.
