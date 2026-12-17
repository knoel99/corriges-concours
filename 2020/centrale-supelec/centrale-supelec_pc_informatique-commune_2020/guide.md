# Centrale-Supélec PC — Informatique commune 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |

## Présentation du sujet

De loin, on doit reconnaître la photographie d’origine. De près, on veut distinguer beaucoup de petites photos différentes. Pour construire cette **photomosaïque**, on découpe l’image source redimensionnée en rectangles appelés *pavés*. Une *vignette* est une photographie de la banque préparée pour remplacer un pavé.

L’épreuve dure **3 heures**, calculatrice autorisée. Elle comprend 32 questions et une annexe de fonctions Python et SQL. On utilise les imports du sujet, en particulier `numpy as np` et `math`. Voici une répartition possible du temps.

- **I, Q1 à Q6, 20 min.** Coder les couleurs et convertir une image en niveaux de gris.
- **II, Q7 à Q18, 50 min.** Redimensionner, justifier les coûts et exploiter des sommes cumulées.
- **III, Q19 à Q25, 35 min.** Interroger la banque en SQL et traduire ses mots-clés.
- **IV, Q26 à Q32, 65 min.** Choisir les vignettes puis organiser leurs répétitions.

Les 10 minutes restantes permettent de relire les indices, les types et les conditions de jointure. Les premières questions de chaque partie sont abordables. Les Q13 à Q17 demandent de suivre avec soin la géométrie des tableaux. Les Q31 et Q32 laissent le choix de l’algorithme et méritent du temps au brouillon. La partie SQL se traite indépendamment des programmes Python.

## Partie I — Pixels et images

On passe d’un codage sur trois octets à une intensité unique. Il faut repérer le type de chaque résultat intermédiaire, puis l’axe du tableau sur lequel on calcule la moyenne.

## I.A – Pixels

**Rappel de cours.** Avec $b$ bits, un entier non signé prend toutes les valeurs de 0 à $2^b-1$ inclus. Un entier Python `int` peut grandir au cours d’un calcul. Un entier NumPy de type `np.uint8` occupe toujours huit bits.

### Q1

> [!INDICATION]
> Compter d’abord les valeurs possibles d’une seule composante, zéro compris. Appliquer ensuite le principe multiplicatif.

#### Solution

Chacun des huit bits peut prendre deux valeurs. Une composante admet donc $2^8$ intensités, soit 256. Pour chacune des valeurs du rouge, on peut choisir librement le vert, puis le bleu.

$$
N_{\mathrm{couleurs}}=(2^8)^3
$$

Les 24 bits du pixel permettent de coder **16 777 216 couleurs**.

### Q2

> [!INDICATION]
> En synthèse additive, partir du pixel noir et se demander comment obtenir le plus de lumière sur les trois canaux. Préciser le type des éléments du vecteur.

#### Solution

Le dernier niveau disponible est $2^8-1$, soit 255. Le blanc s’obtient en poussant les trois intensités à ce niveau.

```python
blanc = np.array([255, 255, 255], np.uint8)
```

Le résultat a pour forme `(3,)`. Les trois composantes sont accessibles par un seul indice.

### Q3

> [!INDICATION]
> Déterminer ce que contient effectivement chaque variable après la conversion, avant de calculer une somme ou une différence.

> [!INDICATION]
> Pour un résultat entier hors de l’intervalle représentable, chercher le reste de la division euclidienne par le nombre de valeurs possibles. Examiner à part les deux divisions.

#### Solution

Dans la convention du sujet de 2020, la conversion en entier non signé sur huit bits conserve les huit bits de poids faible. Cela revient à prendre le reste modulo 256, y compris pour un entier négatif. On applique cette règle à 280 dès l’affectation de `a`.

- `a` vaut **24** car on retranche 256 à 280.
- `b` vaut **240** car cette valeur est déjà représentable.
- `a+b` vaut **8**. La somme 264 dépasse 255, on retranche donc 256.
- `a-b` vaut **40**. La différence vaut $-216$, on ajoute donc 256.
- `a//b` vaut **0** car 24 est strictement inférieur à 240.
- `a/b` vaut **0,1** car la division fournit le flottant correspondant à $24/240$.

Les cinq premiers résultats sont des entiers sur huit bits. Avec NumPy 2, `np.uint8(280)` lève une exception `OverflowError` dès la conversion. Pour tester le calcul demandé, on peut initialiser `a` par `np.uint8(280 % 256)`.

> [!PIEGE]
> Une valeur finale qui tient sur un octet ne garantit rien sur les étapes intermédiaires. En Q27, prendre la valeur absolue d’une différence déjà calculée en entier non signé ne répare pas le dépassement.

### Q4

> [!INDICATION]
> Repérer dans l’énoncé la fonction qui calcule une moyenne en utilisant un type plus large. Dans quel ordre faut-il arrondir et convertir le résultat ?

#### Solution

La somme des composantes peut atteindre $3\times255$, soit 765. `np.mean` fournit ici une moyenne flottante sans débordement de la somme sur huit bits. On arrondit au plus proche, puis on code l’entier obtenu sur un octet.

```python
def gris(p):
    return np.uint8(round(np.mean(p)))
```

Pour les intensités 0, 0 et 2, la moyenne vaut $2/3$. **Le niveau de gris est 1.** Une conversion directe de la moyenne en entier donnerait 0 par troncature. Avec trois composantes entières, la moyenne ne tombe jamais exactement entre deux entiers consécutifs.

## I.B – Images

**Rappel de cours.** La première coordonnée d’un tableau d’image est le numéro de ligne, la deuxième le numéro de colonne. Les indices commencent à zéro. Dans une image couleur, la dernière coordonnée choisit la composante.

### Q5

> [!INDICATION]
> Associer chaque dimension à un indice de `source[i, j, k]`. Regarder ce qu’il reste quand seuls les deux premiers indices sont fixés.

#### Solution

La forme `(3000, 4000, 3)` décrit **3 000 lignes, 4 000 colonnes et trois canaux**. Dans la convention largeur × hauteur, la photo mesure **4 000 × 3 000 pixels**.

Les indices `[0, 0]` désignent le pixel du coin supérieur gauche. Il reste un vecteur de trois octets. Le premier, 144, donne l’intensité du rouge, le deuxième, 191, celle du vert et le troisième, 221, celle du bleu.

### Q6

> [!INDICATION]
> Imaginer l’application de `gris` à chaque position de l’image. Quelle dimension de `a` doit disparaître, les deux autres restant inchangées ?

#### Solution

On veut une moyenne pour chaque couple ligne-colonne. L’axe de numéro 2 énumère les trois composantes pour ce couple. `mean(axis=2)` effectue toutes les moyennes, puis `round` arrondit chaque case.

```python
def conversion(a):
    return np.uint8(a.mean(axis=2).round())
```

Le résultat est un tableau `np.uint8` de forme **`(hauteur, largeur)`**. Pour le pixel de Q5, la somme vaut 556. Le niveau de gris obtenu en `[0, 0]` est donc 185.

> [!METHODE]
> Pour vérifier une réduction NumPy, rayer dans la forme d’entrée la dimension correspondant à l’axe choisi. En rayant le dernier terme de `(3000, 4000, 3)`, on retrouve bien une valeur par pixel.

## Partie II — Redimensionnement d’images

L’entrée contient $N=HW$ pixels, la sortie $n=hw$. Une méthode peut visiter chaque pixel de sortie une fois tout en lisant la totalité de l’entrée. C’est la distinction à suivre dans les questions de complexité.

## II.A – Le contexte

### Q7

> [!INDICATION]
> Exprimer la largeur imprimée dans l’unité utilisée pour la résolution. Compter les vignettes traversées en allant du bord gauche au bord droit.

> [!INDICATION]
> Une fois la largeur d’une vignette connue, utiliser le rapport largeur sur hauteur. Une photo au format indiqué est plus large que haute.

#### Solution

Soient $L$ la largeur en millimètres et $\rho$ le nombre de pixels par millimètre. Les 40 vignettes d’une ligne se partagent la largeur totale de $L\rho$ pixels.

$$
w=\frac{L\rho}{40}
$$

Avec $L=2\,000\ \mathrm{mm}$ et $\rho=10\ \mathrm{pixels/mm}$, on trouve une largeur de **500 pixels**. Le rapport largeur sur hauteur vaut $4/3$, donc

$$
h=\frac{3w}{4}.
$$

La vignette mesure **500 × 375 pixels**. La mosaïque compte 40 colonnes et 40 lignes de vignettes. Avec une largeur de $40w$ et une hauteur de $40h$, elle mesure **20 000 × 15 000 pixels**.

On peut vérifier le résultat par les aires. Les 1 600 vignettes comportent chacune 187 500 pixels, ce qui redonne les 300 millions de pixels de la grande image.

## II.B – Algorithme d’interpolation au plus proche voisin

### Q8

> [!INDICATION]
> Parcourir les cases de l’image à remplir. Pour chacune, la formule du sujet désigne une case à lire dans l’autre image.

> [!INDICATION]
> Former le numérateur entier de chaque coordonnée avant de faire la division entière. Vérifier le cas d’un agrandissement.

#### Solution

Pour la ligne $i$ de sortie, l’indice de lecture est $\lfloor iH/h\rfloor$. Il reste le même sur toute la ligne. Pour la colonne $j$, on lit à l’indice $\lfloor jW/w\rfloor$. Les deux quotients portent sur des entiers positifs ou nuls, avec dénominateurs non nuls.

```python
def procheVoisin(A, w, h):
    H, W = A.shape
    a = np.empty((h, w), np.uint8)
    for i in range(h):
        I = i * H // h
        for j in range(w):
            a[i, j] = A[I, j * W // w]
    return a
```

Les indices sont valides. En effet, $i<h$ donne $iH/h<H$, donc la partie entière ne dépasse pas $H-1$. Le même raisonnement s’applique aux colonnes.

**Exemple.** Pour réduire `img1` de 6 × 4 à 3 × 2 pixels, on retient les lignes 0 et 2 et les colonnes 0, 2 et 4. Le résultat est

$$
a=\begin{pmatrix}85&127&85\\255&90&63\end{pmatrix}.
$$

> [!PIEGE]
> Si la hauteur double, `H // h` vaut zéro. Le calcul `i * (H // h)` sélectionnerait alors toujours la première ligne. Les parenthèses changent l’algorithme.

### Q9

> [!INDICATION]
> Compter les affectations dans le tableau de sortie. Le coût de l’une d’elles dépend-il du facteur de réduction ?

#### Solution

Il y a $h$ passages dans la boucle extérieure et $w$ dans la boucle intérieure pour chaque ligne. Une itération calcule un indice, lit un pixel et en écrit un autre. Ce coût est constant dans le modèle usuel de l’épreuve.

**Le temps est en $\Theta(n)$** car la fonction effectue $hw$ écritures et ne balaie pas l’image d’entrée en dehors des pixels sélectionnés.

## II.C – Algorithme de réduction par moyenne locale

### Q10

> [!INDICATION]
> Dessiner le rectangle fourni à `np.mean` au premier passage. Repérer ensuite de combien il se déplace quand `J` augmente, puis quand `I` augmente.

#### Solution

Les quotients entiers $p_h=H/h$ et $p_w=W/w$ donnent la hauteur et la largeur d’un bloc. La tranche `A[I:I+ph, J:J+pw]` commence en $(I,J)$ et exclut ses deux bornes finales. Elle contient exactement $p_h p_w$ pixels.

Les déplacements des boucles sont égaux aux dimensions du bloc. On couvre ainsi toute l’image sans chevauchement. Le quotient `I // ph` donne la ligne du bloc dans la grille de sortie, et `J // pw` sa colonne. **Chaque case reçoit la moyenne arrondie des pixels du bloc correspondant.**

Pour `img1` réduite à 3 × 2 pixels, le premier bloc contient 85, 0, 119 et 102. Leur moyenne vaut $306/4$, soit 76,5. L’arrondi au plus proche avec départage vers l’entier pair donne 76. La Q8 prélevait seulement le pixel 85.

### Q11

> [!INDICATION]
> Consulter le coût de `np.mean` dans l’annexe. Multiplier la taille de la tranche traitée par le nombre d’appels.

#### Solution

Les deux boucles conduisent à $hw$ moyennes, chacune de coût proportionnel à $p_h p_w$. Le nombre total de pixels pris en compte vaut

$$
hw\,p_h p_w=HW.
$$

Le calcul parcourt donc les $N$ pixels d’entrée exactement une fois. Les $n$ affectations supplémentaires ne changent pas l’ordre du coût puisque $n\le N$. **La complexité est $\Theta(N)$.**

> [!METHODE]
> Une tranche NumPy simple est une vue. Sa création ne copie pas le bloc, mais calculer la moyenne de cette vue impose d’en lire les valeurs. Pour chiffrer une boucle, examiner aussi les opérations effectuées à l’intérieur des fonctions appelées.

## II.D – Optimisation de la réduction par moyenne locale

**Rappel de cours.** Une somme cumulée permet de retrouver la somme d’un intervalle par différence de deux valeurs. En deux dimensions, `S[l, c]` additionne le rectangle des $l$ premières lignes et des $c$ premières colonnes. Les indices de `S` comptent les lignes et colonnes déjà incluses. Une frontière vide correspond à une somme nulle.

### Q12

> [!INDICATION]
> Chercher l’image et le rectangle pour lesquels l’accumulation est la plus grande possible. Comparer ce total à la capacité du type proposé.

#### Solution

Les niveaux de gris sont positifs ou nuls. La plus grande valeur de la table est donc dans le coin inférieur droit, où tous les pixels ont été additionnés. Pour une image entièrement blanche,

$$
S_{\max}=255N.
$$

Avec 50 millions de pixels, on obtient 12 750 000 000. La borne d’un entier non signé sur 32 bits est $2^{32}-1$, soit 4 294 967 295.

**Le type `np.uint32` ne convient pas.** Même 33 bits ne suffisent pas, car $2^{33}$ vaut 8 589 934 592. On peut utiliser **`np.uint64`** pour cette table.

### Q13

> [!INDICATION]
> Éviter de sommer à nouveau tout le rectangle pour chaque case de `S`. Que sait-on déjà au moment de traiter une nouvelle ligne ?

> [!INDICATION]
> Découper le rectangle demandé en deux morceaux disjoints, le rectangle situé au-dessus de la ligne courante et une portion de cette ligne. Mettre à jour la somme de la portion en avançant d’une colonne.

#### Solution

On réserve une ligne et une colonne supplémentaires pour les rectangles vides. Sur la ligne $i$ de `A`, on appelle `ligne` la somme depuis la première colonne jusqu’au pixel que l’on vient de lire.

```python
def tableSommation(A):
    H, W = A.shape
    S = np.zeros((H + 1, W + 1), np.uint64)
    for i in range(H):
        ligne = 0
        for j in range(W):
            ligne += int(A[i, j])
            S[i + 1, j + 1] = int(S[i, j + 1]) + ligne
    return S
```

**Justification.** La ligne 0 de `S` représente une hauteur nulle. Supposons que la ligne $i$ de `S` contienne les sommes correctes. Juste après l’addition de `A[i, j]`, `ligne` vaut la somme des $j+1$ premières valeurs de la ligne courante. La case `S[i, j + 1]` contient déjà la somme sur les mêmes colonnes pour les $i$ lignes précédentes. On obtient donc

$$
S(i+1,j+1)=S(i,j+1)+\mathrm{ligne}.
$$

La colonne 0 reste nulle, ce qui achève la justification par récurrence. Les calculs intermédiaires se font en entiers Python, puis la somme est rangée dans la table sur 64 bits.

**Coût.** Pour des dimensions positives, la taille $(H+1)(W+1)$ de l’initialisation est proportionnelle à $N$. Les deux boucles traitent chaque pixel en temps constant. Le temps total et l’espace occupé par la table sont en **$\Theta(N)$**.

> [!METHODE]
> Contrôler trois cases sur un exemple. Pour `img1`, `S[0, 2]` vaut 0, `S[1, 2]` vaut 85 et `S[2, 2]` vaut 306. Cette dernière valeur redonne la somme du premier bloc de Q10.

### Q14

> [!INDICATION]
> Dans l’expression de `X`, interpréter séparément les deux parenthèses. Pour chacune, quelles colonnes restent une fois le rectangle de gauche retiré ?

> [!INDICATION]
> Les deux bandes obtenues ont la même largeur. Comparer leurs hauteurs pour localiser les pixels qui contribuent à la différence finale.

#### Solution

On suit les quotients entiers $H/h$ et $W/w$ indiqués dans l’énoncé et utilisés par le code. Le bloc à sommer commence en ligne $I$, colonne $J$.

On isole d’abord les colonnes de $J$ à $J+p_w-1$ dans les $t$ premières lignes.

$$
B(t)=S(t,J+p_w)-S(t,J)
$$

Avec une hauteur $I+p_h$, on inclut les lignes du bloc et celles situées au-dessus. Avec une hauteur $I$, on obtient seulement les lignes du dessus. Leur différence donne **la somme du bloc voulu**.

$$
\boxed{X=B(I+p_h)-B(I)}
$$

Les deux soustractions intérieures, puis la soustraction finale, donnent des résultats positifs ou nuls. C’est utile avec des entiers non signés. On divise enfin par `nbp`, le nombre de pixels du bloc, et on arrondit comme à la Q10.

**Exemple.** Dans la réduction de `img1` à 3 × 2 pixels, regardons le bloc inférieur central, de coin $(2,2)$ et de taille 2 × 2. Les quatre lectures sont les suivantes.

- Sur quatre lignes, on soustrait `S[4, 2]` de `S[4, 4]`. La bande a pour somme $2\,249-1\,114$, soit **1 135**.
- Sur deux lignes, on soustrait `S[2, 2]` de `S[2, 4]`. La bande a pour somme $828-306$, soit **522**.

La différence entre 1 135 et 522 donne 613. On retrouve la somme des quatre pixels 90, 112, 225 et 186. La moyenne de 153,25 s’arrondit à **153**.

### Q15

> [!INDICATION]
> Faire la liste des données reçues par la fonction. Puis compter les lectures de la table pour un bloc, même si ce bloc est très grand.

#### Solution

La table `S` est un argument. Chaque bloc nécessite quatre lectures, trois soustractions, une division, un arrondi et une écriture, auxquels s’ajoutent des calculs d’indices en nombre borné. Il y a autant de blocs que de pixels de sortie.

**La réduction seule coûte $\Theta(n)$ en temps.** Si l’on part d’une image encore dépourvue de table, il faut y ajouter le coût $\Theta(N)$ de Q13. Pour une seule réduction, le total est alors en $\Theta(N)$.

### Q16

> [!INDICATION]
> Écrire les indices sélectionnés par la tranche de `S`, en vérifiant que la dernière frontière de chaque axe est atteinte.

> [!INDICATION]
> Fixer une case de `dl`. Remonter de cette case aux deux valeurs de `dc`, puis aux quatre valeurs de `sred` dont elle dépend.

#### Solution

La borne finale d’une tranche est exclue. Les bornes `H+1` et `W+1` permettent donc de prendre les indices $H$ et $W$. Chacun est un multiple du pas correspondant. La vue `sred` contient les sommes cumulées à tous les coins du découpage.

$$
\mathrm{sred}[i,j]=S(i p_h,j p_w)
$$

La tranche `[:, 1:]` commence à la deuxième colonne, tandis que `[:, :-1]` s’arrête avant la dernière. La soustraction associe donc des colonnes consécutives.

$$
\mathrm{dc}[i,j]=\mathrm{sred}[i,j+1]-\mathrm{sred}[i,j]
$$

Pour la bande qui commence en $J=j p_w$, cette valeur est $B(i p_h)$ au sens de Q14. On applique ensuite le même procédé aux lignes.

$$
\mathrm{dl}[i,j]=\mathrm{dc}[i+1,j]-\mathrm{dc}[i,j]
$$

À la position $I=i p_h$, ce dernier calcul donne précisément la différence de bandes de Q14. La forme des tableaux permet de suivre la disparition des frontières supplémentaires.

- `sred` a pour forme `(h + 1, w + 1)`. Une case correspond à une intersection de la grille.
- `dc` a pour forme `(h + 1, w)`. Une case donne la somme d’une bande depuis le haut de l’image.
- `dl`, puis `d`, ont pour forme `(h, w)`. Une case donne la somme du bloc, puis sa moyenne.

La division se fait par la même aire dans les deux programmes. Les deux arrondis départagent les demi-entiers vers l’entier pair, et toutes les valeurs arrondies tiennent sur un octet. **Les deux résultats sont identiques.** Pour l’exemple de `img1`, on obtient dans les deux cas

$$
a=\begin{pmatrix}76&130&122\\202&153&123\end{pmatrix}.
$$

### Q17

> [!INDICATION]
> Distinguer le nombre d’opérations sur les valeurs, le nombre de boucles exécutées en Python et la place allouée aux tableaux.

> [!INDICATION]
> Reprendre les formes de Q16. À quel moment une simple tranche laisse-t-elle place à un calcul qui crée un nouveau tableau ?

#### Solution

La première version exécute une boucle Python par ligne avec une boucle intérieure par colonne. Hors résultat, elle ne conserve que des indices et quelques valeurs. La seconde version sélectionne d’abord une vue de `S`, puis calcule des différences portant sur des tableaux entiers.

La taille de `dc` est $(h+1)w$, au plus $2hw$ puisque la hauteur est positive. Les tableaux `dl`, `d` et celui produit par l’arrondi ont chacun $n$ éléments. Un nombre fixé d’opérations parcourt donc des tableaux de taille proportionnelle à $n$.

- **Temps de réduction.** Les deux versions ont un coût en $\Theta(n)$.
- **Mémoire auxiliaire hors résultat.** La première demande $\Theta(1)$ et la seconde $\Theta(n)$.
- **Mémoire allouée avec le résultat.** Les deux sont en $\Theta(n)$. Si l’on inclut aussi les entrées `A` et `S`, l’occupation totale passe à $\Theta(N)$ pour les deux programmes.

**L’intérêt de la seconde version est la vectorisation.** NumPy exécute les parcours dans ses routines compilées. On évite l’interprétation d’une suite d’instructions Python à chaque pixel, ce qui accélère généralement le calcul. Il faut en contrepartie de la place pour les résultats intermédiaires.

## II.E – Synthèse

### Q18

> [!INDICATION]
> Classer d’abord les transformations possibles selon la géométrie des images. Examiner ensuite la qualité recherchée et le nombre de fois où l’on traite la même entrée.

#### Solution

Les deux méthodes à base de moyennes supposent que la taille d’un bloc en pixels est entière sur chaque axe. Le plus proche voisin accepte toute paire de dimensions de sortie positives.

- **Agrandissement, facteurs non entiers ou aperçu rapide.** `procheVoisin` effectue un seul prélèvement par pixel de sortie, en temps total $\Theta(n)$. Il peut produire un aspect en escalier ou manquer un motif fin lors d’une réduction.
- **Réduction unique par facteurs entiers.** Avec `moyenneLocale`, tous les pixels contribuent. On atténue les variations rapides en temps $\Theta(N)$ et on évite de stocker la table.
- **Plusieurs réductions par facteurs entiers de la même image.** `réductionSommation` fournit les mêmes moyennes. On partage entre les réductions le calcul d’une table de taille $\Theta(N)$.

Pour $k$ réductions, la méthode directe parcourt $k$ fois les $N$ pixels. On note $n_1,\ldots,n_k$ les tailles de sortie. Avec la table, le temps total est

$$
T=\Theta\left(N+n_1+\cdots+n_k\right).
$$

**Exemple.** Une photo de 4 000 × 3 000 pixels peut être réduite à 500 × 375 en moyennant des blocs de 8 × 8. Pour préparer au contraire la grande image de 20 000 × 15 000 pixels à partir de cette photo, il faut l’agrandir. Parmi les fonctions proposées, le plus proche voisin le permet.

> [!METHODE]
> Avant de prétraiter une donnée, identifier les appels qui réutiliseront le résultat. Une table de sommation calculée pour une photo ne servira pas pour une autre.

## Partie III — Sélection des images de la banque

La difficulté est de choisir les bonnes relations avant d’écrire les clauses SQL. Une même personne peut prendre une photo ou y figurer. Ces deux rôles sont enregistrés séparément.

## III.A – Quelques requêtes

**Rappel de cours.** Une clé primaire identifie une ligne. Une clé étrangère permet de retrouver une ligne dans une autre table. Dans `Present`, c’est le couple `(PE_id, PH_id)` qui est unique. Un même identifiant de photo peut donc apparaître plusieurs fois, une fois par personne représentée.

### Q19

> [!INDICATION]
> La division de deux entiers peut perdre de l’information. Traduire l’égalité de deux fractions en une égalité de produits.

#### Solution

Le rapport voulu est $\mathrm{largeur}/\mathrm{hauteur}=4/3$. La hauteur est strictement positive. En multipliant les deux membres par trois fois la hauteur, on obtient un test exact sur des entiers.

```sql
SELECT PH_id
FROM Photo
WHERE 3 * PH_larg = 4 * PH_haut;
```

Une photo de 401 × 300 est ainsi rejetée, même si une division entière donnerait le même quotient que pour 400 × 300.

### Q20

> [!INDICATION]
> « Prises par » renvoie au photographe. Chercher dans `Photo` la colonne qui permet de retrouver son prénom.

#### Solution

`PH_auteur` contient l’identifiant de l’auteur. On le rapproche de la clé primaire de `Personne`, on retient les deux prénoms demandés puis on compte les lignes.

```sql
SELECT COUNT(*)
FROM Photo AS ph
JOIN Personne AS pe ON pe.PE_id = ph.PH_auteur
WHERE pe.PE_prenom IN ('Alice', 'Bernard');
```

La jointure fournit une seule ligne par photo dont l’auteur est identifié. **Le comptage est indépendant du nombre de personnes présentes sur la photo**, même si aucune n’y figure.

### Q21

> [!INDICATION]
> Partir de la table contenant le texte du mot-clé et remonter jusqu’à celle qui contient la date. Repérer la table d’association.

> [!INDICATION]
> Fixer la borne temporelle au tout début de l’année exclue. La date de la dernière prise de vue admise peut contenir une heure.

#### Solution

`Motcle` porte le texte « surf ». `Decrit` associe son identifiant aux identifiants de photos et `Photo` fournit la date de chaque prise de vue.

```sql
SELECT DISTINCT ph.PH_id, ph.PH_date
FROM Photo AS ph
JOIN Decrit AS d ON d.PH_id = ph.PH_id
JOIN Motcle AS m ON m.MC_id = d.MC_id
WHERE ph.PH_date < '2006-01-01'
  AND m.MC_texte = 'surf';
```

Le 31 décembre 2005 à 23 h 59 est admis. Le 1er janvier 2006 à minuit est exclu. La clé de `Motcle` porte sur `MC_id` et le schéma n’impose pas l’unicité du texte. `DISTINCT` évite de répéter le même couple identifiant-date.

### Q22

> [!INDICATION]
> Un selfie impose deux égalités sur une même ligne de `Present`. Il faut vérifier à la fois de quelle photo il s’agit et qui y figure.

#### Solution

Pour une photo donnée, on cherche la ligne de `Present` dont l’identifiant de personne est précisément celui du photographe. On peut ensuite lire le prénom de cet auteur.

```sql
SELECT pe.PE_prenom, ph.PH_id
FROM Photo AS ph
JOIN Present AS pr ON pr.PH_id = ph.PH_id
                  AND pr.PE_id = ph.PH_auteur
JOIN Personne AS pe ON pe.PE_id = ph.PH_auteur;
```

Le couple auteur-photo ne peut se présenter qu’une fois dans `Present`. **Un selfie collectif est donc renvoyé une seule fois**, même si d’autres personnes figurent sur la photo.

### Q23

> [!INDICATION]
> Former les ensembles de photos correspondant séparément à la présence de chacun des deux prénoms. Quelle condition faut-il encore imposer à leur intersection ?

> [!INDICATION]
> Pour dénombrer les personnes représentées, garder toutes les lignes de `Present` jusqu’au regroupement. Que deviendrait une troisième personne si l’on filtrait d’abord sur les prénoms ?

#### Solution

On demande trois conditions simultanées. La photo montre exactement deux personnes, l’une se prénomme Alice et l’autre Bernard. Comme les couples de `Present` sont uniques, compter toutes les lignes d’une photo donne exactement le nombre de personnes répertoriées sur celle-ci.

```sql
SELECT ph.*
FROM Photo AS ph
WHERE ph.PH_id IN (
    SELECT PH_id
    FROM Present
    GROUP BY PH_id
    HAVING COUNT(*) = 2
    INTERSECT
    SELECT PH_id
    FROM Present JOIN Personne USING (PE_id)
    WHERE PE_prenom = 'Alice'
    INTERSECT
    SELECT PH_id
    FROM Present JOIN Personne USING (PE_id)
    WHERE PE_prenom = 'Bernard'
);
```

Les trois requêtes internes renvoient chacune une colonne `PH_id`. Leur intersection contient les identifiants voulus. La requête extérieure restitue toutes les colonnes des photos correspondantes.

Les Q20 et Q23 utilisent le prénom comme seul critère disponible. Si plusieurs personnes portent ce prénom, **il faut connaître les `PE_id` pour viser deux individus précis**.

> [!PIEGE]
> Sur une photo d’Alice, Bernard et Chloé, un filtre préalable sur les deux premiers prénoms ferait disparaître Chloé avant le comptage. À l’inverse, compter deux lignes portant des prénoms autorisés ne suffit pas à exclure deux Alice.

## III.B – Internationalisation des mots-clés

**Rappel de cours.** On évite de stocker plusieurs fois un même lien entre une photo et une notion. Si les images d’une montagne sont associées séparément aux termes français et anglais, un ajout fait dans une seule langue risque de laisser les deux sélections en désaccord.

### Q24

> [!INDICATION]
> Distinguer ce qui reste identique lors d’une traduction et ce qui change. À quoi la photo doit-elle rester attachée ?

> [!INDICATION]
> Tester le modèle dans les deux sens. En donnant une notion et une langue, peut-on retrouver le libellé ? En donnant un libellé et une langue, peut-on retrouver sans ambiguïté la notion ?

#### Solution

On garde **un identifiant par notion**. Toutes les désignations de cette notion partagent donc le même identifiant.

- **`Motcle`** conserve la seule colonne `MC_id`, clé primaire entière. On retire `MC_texte`.
- **`Traduction`** est une nouvelle table de colonnes obligatoires `MC_id INTEGER`, `langue CHAR(2)` et `MC_texte VARCHAR(30)`. Le champ `MC_id` est une clé étrangère vers `Motcle(MC_id)`. On choisit `(MC_id, langue)` comme clé primaire. On impose l’unicité de `(langue, MC_texte)` pour que la recherche désigne une seule notion.

On retient un libellé par notion et par langue. Pour chaque langue prise en charge, il faut renseigner toutes les notions. La clé primaire empêche les doublons. Lors de l’ajout d’une langue ou d’une notion, on vérifie la présence de chaque traduction.

Par exemple, si la notion « montagne » porte l’identifiant 7, les lignes `(7, 'fr', 'montagne')`, `(7, 'en', 'mountain')`, `(7, 'de', 'Berg')` et `(7, 'es', 'montaña')` conduisent toutes aux photos associées à 7.

**La relation entre une photo et une notion reste unique dans `Decrit`.** L’ajout d’une photographie liée à cette notion affecte simultanément les recherches dans les quatre langues.

### Q25

> [!INDICATION]
> Retrouver d’abord l’identifiant de la notion avec les deux constantes imposées. La table d’association contient déjà le champ à renvoyer.

#### Solution

Le couple langue-texte désigne un unique `MC_id`. La jointure fournit toutes les photos qui lui sont associées.

```sql
SELECT d.PH_id
FROM Decrit AS d
JOIN Traduction AS t ON t.MC_id = d.MC_id
WHERE t.langue = 'en'
  AND t.MC_texte = 'mountain';
```

Le passage au français change uniquement `'en'` en `'fr'` et `'mountain'` en `'montagne'`. Les deux libellés renvoient au même identifiant de notion, d’où **les mêmes identifiants de photographies**.

## Partie IV — Placement des vignettes

Chaque pavé de la source redimensionnée a les dimensions d’une vignette. On commence par choisir l’image qui lui ressemble le plus. On étudie ensuite comment coordonner ces choix sur l’ensemble de la grille.

## IV.A – Préparatifs

**Rappel de cours.** En NumPy, la tranche rectangulaire obtenue avec deux intervalles simples est une vue. Écrire dans ses cases modifie le tableau dont elle est issue. Cette propriété permettra de remplir la mosaïque sans recopier l’image à chaque placement.

### Q26

> [!INDICATION]
> Dessiner une ligne et une colonne de la grille finale. Parmi les fonctions de la partie II, laquelle fonctionne quelle que soit la taille de la source ?

#### Solution

Chaque ligne contient $p$ vignettes de largeur $w$. La largeur de la mosaïque est donc $pw$. De même, elle a une hauteur de $ph$ pixels. Les deux dimensions sont multipliées par le même facteur, ce qui préserve le rapport des côtés des vignettes, supposé égal à celui de la source.

```python
def initMosaïque(source, w, h, p):
    return procheVoisin(source, p * w, p * h)
```

On obtient une nouvelle image de forme **`(p * h, p * w)`**. L’appel fonctionne même si la mosaïque est plus grande que la source, comme dans l’exemple de Q18.

### Q27

> [!INDICATION]
> Essayer sur papier un pixel noir et un pixel blanc, puis échanger les deux images. À quel moment un entier négatif peut-il apparaître ?

> [!INDICATION]
> Examiner séparément le type des opérandes de la différence et celui de l’accumulateur.

#### Solution

La distance $L_1$ somme les valeurs absolues des écarts entre pixels de mêmes coordonnées. Comme les deux tableaux ont la même forme, les itérateurs `flat` les parcourent dans le même ordre. La fonction Python `zip` associe les valeurs deux à deux.

```python
def L1(a, b):
    total = 0
    for x, y in zip(a.flat, b.flat):
        total += abs(int(x) - int(y))
    return total
```

Chaque différence se situe entre $-255$ et 255. **La conversion des deux opérandes précède la soustraction.** Avec des entiers non signés sur huit bits, la soustraction de 255 à 0 donnerait 1 modulo 256. En entiers Python, elle donne $-255$, dont la valeur absolue est bien 255.

Le cumul peut atteindre $255hw$. Il reste exact en entiers Python. Le parcours effectue un nombre constant d’opérations par couple de pixels, soit un temps $\Theta(n)$.

### Q28

> [!INDICATION]
> Quel renseignement faut-il conserver en plus de la plus petite distance rencontrée ? Initialiser à partir d’un candidat réel.

#### Solution

La liste est supposée non vide et chaque vignette a la forme du pavé. La première fournit à la fois une distance de référence et un indice valide.

```python
def choixVignette(pavé, vignettes):
    indice = 0
    minimum = L1(pavé, vignettes[0])
    for k in range(1, len(vignettes)):
        distance = L1(pavé, vignettes[k])
        if distance < minimum:
            minimum = distance
            indice = k
    return indice
```

**Invariant de boucle.** Avant de traiter la vignette d’indice $k$, `minimum` est la plus petite distance sur les $k$ premières vignettes et `indice` en désigne la première occurrence. Si la nouvelle distance est strictement inférieure, on modifie les deux variables ensemble. Sinon, le meilleur choix déjà connu reste valide.

En fin de boucle, le résultat convient pour toute la liste. La fonction n’effectue ni tri ni suppression. Avec une seule vignette, la boucle est vide et l’indice 0 convient.

## IV.B – Méthode sans restriction du choix des vignettes

### Q29

> [!INDICATION]
> Énumérer les coins supérieurs gauches des pavés en coordonnées de pixels. Les pas de ligne et de colonne peuvent être différents.

> [!INDICATION]
> Se demander si l’écriture dans un pavé peut modifier un autre pavé encore à comparer. Distinguer une affectation à une variable et une affectation aux cases d’une vue.

#### Solution

On déduit $h$ et $w$ de la forme de la première vignette. La fonction de Q26 construit un nouveau tableau, qui contient encore les pixels à approcher. Dans chaque direction, le pas de la boucle est la dimension d’un pavé.

```python
def construireMosaïque(source, vignettes, p):
    h, w = vignettes[0].shape
    mosaïque = initMosaïque(source, w, h, p)
    for I in range(0, p * h, h):
        for J in range(0, p * w, w):
            pavé = mosaïque[I:I + h, J:J + w]
            k = choixVignette(pavé, vignettes)
            pavé[:, :] = vignettes[k]
    return mosaïque
```

Chaque vue contient exactement $h$ lignes et $w$ colonnes. Les rectangles juxtaposés sont disjoints. Quand on choisit une vignette, le pavé examiné contient encore **les valeurs de la source redimensionnée**. L’affectation recopie ensuite la vignette dans cette zone, en laissant toute la banque disponible pour les choix suivants.

> [!PIEGE]
> Écrire `pavé = vignettes[k]` ferait seulement désigner un autre tableau par le nom `pavé`. L’écriture `pavé[:, :] = vignettes[k]` remplit les cases de la vue déjà créée.

### Q30

> [!INDICATION]
> Décomposer le coût en trois opérations, la préparation de la grande image, la recherche d’une vignette pour un pavé et la copie de cette vignette. Combien de fois chacune est-elle réalisée ?

#### Solution

La grille contient $r=p^2$ pavés et chacun comporte $n=hw$ pixels. La banque offre $q$ candidats à chaque choix.

- La préparation de la grande image coûte $\Theta(rn)$.
- On évalue $rq$ distances $L_1$, chacune en $\Theta(n)$.
- Les $r$ copies de vignettes coûtent au total $\Theta(rn)$.

La création de chaque vue est de coût constant. La recherche du minimum ajoute $q-1$ comparaisons par pavé. Puisque la banque est non vide, le coût des calculs de distance suffit à donner l’ordre de grandeur total.

$$
\boxed{T(r,q,n)=\Theta(rqn)}
$$

> [!METHODE]
> Tester le résultat avec une seule vignette. Même dans ce cas, le programme écrit les $rn$ pixels de sortie. Une estimation plus petite que ce nombre serait incompatible avec le code.

## IV.C – Améliorations

On propose une stratégie possible. Elle donne priorité à la diversité et à l’espacement. Pour choisir les images à l’intérieur de ces contraintes, elle conserve la distance de Q27.

### Q31

> [!INDICATION]
> Sur une source uniforme, les pavés sont identiques. Pour éviter de choisir toujours le même indice, décider d’abord quelles cases pourront partager une vignette.

> [!INDICATION]
> Colorier une petite grille en numérotant périodiquement les cases sur chaque ligne. Essayer de décaler la numérotation d’une ligne à la suivante pour éloigner les répétitions verticales et diagonales.

> [!INDICATION]
> Pour borner le meilleur espacement possible, chercher la taille d’un carré qui contient nécessairement deux occurrences d’une même vignette.

#### Solution

**Deux distances interviennent.** La distance $L_1$ mesure la différence de contenu entre deux images. Pour espacer les répétitions, on mesure une distance sur la grille des pavés. On choisit le maximum des écarts absolus de ligne et de colonne.

$$
D=\max\bigl(|\Delta i|,|\Delta j|\bigr)
$$

Ainsi, deux cases qui se touchent par un côté ou par un coin sont à distance 1. La distance est exprimée en cases, indépendamment des dimensions en pixels.

**Nombre de vignettes et objectif d’espacement.** On distingue les vignettes par leur indice dans la banque. Le nombre maximal utilisable est $m=\min(q,p^2)$. Posons

$$
s=\lfloor\sqrt{m}\rfloor.
$$

Si la banque est plus petite que la grille, un carré de côté $s+1$ tient dans celle-ci et contient plus de $m$ cases. Deux cases de ce carré recevront la même vignette. Leurs écarts de ligne et de colonne valent au plus $s$. On ne peut donc pas garantir une distance minimale supérieure à $s$.

**Construction.** On crée $m$ groupes de cases. On part du groupe 0 dans le coin supérieur gauche. Sur chaque ligne, le numéro augmente d’une unité par colonne, modulo $m$. À chaque changement de ligne, on décale le numéro de départ de $b$ positions.

On prend $b=s$ si $m\le s(s+1)$ et $b=s+1$ sinon. La case de ligne $i$ et de colonne $j$, à partir de zéro, reçoit le numéro

$$
\boxed{c(i,j)=(bi+j)\bmod m}.
$$

Pour cinq vignettes et quatre pavés par côté, le décalage vaut 2. Voici les numéros des groupes, avant de choisir les photos.

$$
C=\begin{pmatrix}0&1&2&3\\2&3&4&0\\4&0&1&2\\1&2&3&4\end{pmatrix}
$$

Les trois cases du groupe 0 sont $(0,0)$, $(1,3)$ et $(2,1)$. Elles ne se touchent pas. Choisir un décalage adapté permet aussi de faire apparaître tous les groupes. Par exemple, avec huit vignettes sur une grille de côté 3, un décalage de 2 n’atteindrait que les numéros 0 à 6. La règle prend alors 3.

**Tous les numéros sont utilisés.** Il suffit de vérifier que les $b$ premières colonnes tiennent dans la grille et contiennent au moins $m$ cases. En effet, dans ces colonnes, les valeurs de $bi+j$ sont successivement tous les entiers de 0 à $pb-1$.

- Si $m$ est un carré, $b=s$ et la grille a au moins $s$ lignes et colonnes. Le carré de côté $s$ suffit.
- Sinon, la grille a au moins $s+1$ lignes et colonnes. Avec $b=s$, la définition du décalage donne $m\le s(s+1)$. Avec $b=s+1$, le carré de côté $s+1$ suffit.

On dispose donc bien de **$m$ groupes non vides**.

**Vérification de l’espacement.** Supposons que deux cases du même groupe aient une distance strictement inférieure à $s$. Leurs écarts absolus sont au plus $s-1$. Comme leurs numéros de groupe coïncident, $b\Delta i+\Delta j$ est un multiple de $m$. Or

$$
|b\Delta i+\Delta j|\le (b+1)(s-1).
$$

Si $b=s$, la borne vaut $s^2-1$, strictement inférieure à $m$. Si $b=s+1$, elle vaut $s(s+1)-2$, encore strictement inférieure à $m$ par le choix de ce décalage. Le seul multiple possible est zéro. On en tire

$$
b\Delta i=-\Delta j.
$$

Comme $|\Delta j|<b$, le membre de droite ne peut être un multiple de $b$ que s’il est nul. Les deux écarts sont donc nuls, et les cases sont confondues. **Deux cases distinctes d’un même groupe sont à distance au moins $s$.** Quand une répétition est inévitable, on atteint la meilleure borne possible pour $D$.

**Attribution des images.** On traite les groupes par numéro croissant. Pour chaque vignette encore libre, on additionne ses distances $L_1$ à tous les pavés du groupe. On retient celle de somme minimale et on la réserve à ce groupe. Ce choix glouton minimise l’erreur du groupe courant parmi les vignettes disponibles. L’erreur visuelle totale dépend en général de l’ordre de traitement et n’est pas nécessairement minimale.

### Q32

> [!INDICATION]
> Séparer la préparation de la grille, l’évaluation d’une vignette pour un groupe et le remplissage du groupe. Dans quelle unité faut-il mémoriser les coordonnées pour pouvoir découper directement les pavés ?

> [!INDICATION]
> Garder à part les indices des candidats encore libres. Attendre la fin des comparaisons d’un groupe avant de modifier les pixels correspondants.

#### Solution

La fonction `belleMosaïque` garde les trois paramètres de Q29. La longueur de la banque et la taille de la grille déterminent le décalage.

- `m` compte les groupes. `s` est l’espacement établi en Q31. `pas` est le décalage $b$ entre deux lignes.
- `groupes[c]` est une liste de couples `(I, J)` donnant, en pixels, le coin supérieur gauche de chaque pavé du groupe `c`. La case de grille `(i, j)` donne le coin `(i * h, j * w)`.
- `libres` contient les indices des vignettes encore disponibles. On retire un indice dès que son image a été attribuée à un groupe.
- `coûtGroupe` somme les erreurs pour une même vignette sur tous les pavés du groupe. `minimum` mémorise le meilleur coût déjà calculé et `choix` l’indice qui le réalise.

```python
def coûtGroupe(mosaïque, groupe, vignette):
    h, w = vignette.shape
    total = 0
    for I, J in groupe:
        total += L1(mosaïque[I:I + h, J:J + w], vignette)
    return total


def belleMosaïque(source, vignettes, p):
    h, w = vignettes[0].shape
    mosaïque = initMosaïque(source, w, h, p)
    q = len(vignettes)
    m = min(q, p * p)
    s = math.floor(math.sqrt(m))
    pas = s if m <= s * (s + 1) else s + 1

    groupes = [[] for _ in range(m)]
    for i in range(p):
        for j in range(p):
            c = (pas * i + j) % m
            groupes[c].append((i * h, j * w))

    libres = list(range(q))
    for groupe in groupes:
        minimum = None
        for k in libres:
            erreur = coûtGroupe(mosaïque, groupe, vignettes[k])
            if minimum is None or erreur < minimum:
                minimum = erreur
                choix = k
        libres.remove(choix)
        for I, J in groupe:
            mosaïque[I:I + h, J:J + w] = vignettes[choix]
    return mosaïque
```

**Pourquoi le remplissage est correct.** Avant de traiter un groupe, seules les cases des groupes précédents ont été modifiées. L’évaluation porte donc sur les bons pixels. Le premier candidat initialise le minimum, puis toute amélioration stricte remplace l’indice retenu. Il reste au moins un candidat à chaque tour, car on a au plus autant de groupes que de vignettes.

Chaque affectation remplit un groupe entier. Le retrait de l’indice interdit son utilisation dans un autre groupe. **Le résultat utilise exactement $m$ indices différents**, avec l’espacement démontré en Q31. Chaque pavé est comparé à au plus $q$ vignettes, d’où un coût en $O(rqn)$ et un espace supplémentaire en $O(r+q)$ hors image de sortie.

**Cas limites.** Quand la banque contient au moins autant d’images que de cases, chaque groupe contient une seule case. Une vignette ne revient jamais. Avec une seule image disponible, tous les pavés reçoivent nécessairement cette image. Avec deux images et au moins deux cases par côté, le décalage vaut 1 et on obtient un damier.

> [!PIEGE]
> L’expression `[[]] * m` donne plusieurs références à la même liste. Un ajout dans un groupe modifierait alors tous les autres. La compréhension crée une liste indépendante pour chaque groupe.

## Bilan

- **Contrôler les types avant l’opération.** Pour une moyenne, élargir le calcul et arrondir avant de ranger le résultat. Pour un écart, passer aux entiers signés avant la soustraction.
- **Dessiner les frontières des rectangles.** Les indices des pixels décrivent des cases, ceux de la table de sommation des coins. Les différences de deux bandes donnent la somme d’un bloc en temps constant.
- **Compter les valeurs réellement traitées.** Une boucle visible peut cacher un parcours de chaque bloc. Une instruction vectorisée peut créer un tableau entier.
- **En SQL, préciser ce que compte une ligne.** La table des présences contient des couples personne-photo. Une recherche d’exclusivité exige d’y compter toutes les personnes. Les traductions se rattachent à l’identifiant commun d’une notion.
- **Séparer les garanties des choix locaux.** Le découpage de Q31 garantit la diversité et l’écart entre répétitions pour la distance choisie. L’affectation gloutonne de Q32 peut laisser un candidat moins adapté à un groupe traité tardivement.

Pour s’entraîner, on peut refaire les Q8, Q10 et Q16 sur les mêmes 24 pixels de `img1`, puis tracer les groupes de Q31 pour une grille de 3 × 3 et huit vignettes. Ces deux essais permettent de contrôler à la main les bornes de tranches et les effets du décalage.
