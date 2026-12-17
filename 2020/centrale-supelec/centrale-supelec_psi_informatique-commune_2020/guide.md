# Centrale-Supélec PSI — Informatique commune 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |

## Présentation du sujet

De loin, on veut retrouver le surfeur de l’image source. De près, on veut reconnaître les petites photographies qui composent l’image. Comment choisir l’une de ces photographies pour remplacer un morceau de la source ? Il faut pouvoir les mettre au même format, comparer leurs pixels et tenir compte des choix déjà faits.

L’épreuve dure **3 heures**, calculatrice autorisée. Les **32 questions** se répartissent en quatre parties.

| Partie | Questions | Travail demandé |
|---|---|---|
| I — Pixels et images | Q1 à Q6 | Coder trois intensités sur des octets et passer du RGB au gris. |
| II — Redimensionnement d’images | Q7 à Q18 | Programmer une interpolation, étudier deux méthodes de calcul des moyennes et comparer leurs coûts. |
| III — Sélection des images de la banque | Q19 à Q25 | Interroger cinq tables en SQL, puis concevoir une représentation multilingue des mots-clés. |
| IV — Placement des vignettes | Q26 à Q32 | Chercher un minimum, remplir une grille et limiter les répétitions. |

**Gestion du temps.** Une répartition possible est de consacrer 20 minutes à la partie I, 50 à la II, 35 à la III et 65 à la IV, puis 10 à la relecture. Les Q1 à Q9 et Q19 à Q22 sont de bons points d’entrée. Les passages délicats sont le suivi des indices en Q16, l’exclusion d’un troisième modèle en Q23 et la traduction d’une stratégie en code aux Q31 et Q32. La partie SQL peut être traitée indépendamment des calculs d’images.

On reprend l’import `import numpy as np` du sujet. Les dimensions sont des entiers strictement positifs. Les fonctions ne nécessitent pas d’annotations de types.

## Partie I — Pixels et images

Un pixel couleur est un vecteur de trois octets. Un pixel gris est un seul octet. Le passage de l’un à l’autre permet de revoir deux points de cours, la capacité d’un type entier et les axes d’un tableau NumPy.

## I.A — Pixels

**Rappel de cours.** Sur $b$ bits, on peut former $2^b$ mots binaires. L’entier non signé associé à un mot va de zéro à $2^b-1$. Le nombre de valeurs possibles dépasse donc d’une unité la plus grande valeur représentable.

### Q1

> [!INDICATION]
> Fixer d’abord le rouge. Combien de choix indépendants reste-t-il pour le vert et pour le bleu ?

#### Solution

Chaque canal est décrit par 8 bits, ce qui donne 256 valeurs possibles, zéro compris. Pour chaque choix du rouge, les 256 verts sont possibles, puis pour chaque couple rouge-vert, les 256 bleus le sont aussi.

$$\begin{aligned}
N_{\mathrm{couleurs}} &= 256\times 256\times 256\\
                       &= 2^{24}
\end{aligned}$$

On peut représenter **16 777 216 couleurs**.

### Q2

> [!INDICATION]
> Partir du noir donné par l’énoncé. En synthèse additive, comment obtenir la lumière blanche ? Vérifier ensuite la forme et le type de l’objet Python.

#### Solution

Le blanc s’obtient en portant les trois intensités à leur maximum, soit 255. Le constructeur reçoit une seule liste de trois valeurs et le type des éléments.

```python
blanc = np.array([255, 255, 255], dtype=np.uint8)
```

On obtient un vecteur de forme `(3,)`. Une deuxième paire de crochets autour de la liste donnerait un tableau de forme `(1, 3)`.

### Q3

> [!INDICATION]
> Séparer la conversion initiale des deux entiers et les opérations arithmétiques effectuées ensuite.

> [!INDICATION]
> Dans le modèle du sujet, chercher pour chaque résultat entier son représentant entre 0 et 255 modulo la taille de l’ensemble des valeurs. Examiner à part l’opérateur `/`.

#### Solution

Conserver les huit bits de poids faible d’un entier revient à prendre son reste modulo 256. Le stockage de 280 a donc déjà changé la valeur sur laquelle les opérations vont porter.

| Expression | Justification | Résultat |
|---|---|---|
| `a` | On retranche 256 à 280. | **24** |
| `b` | 240 tient sur un octet. | **240** |
| `a+b` | La somme vaut 264. On lui retranche 256. | **8** |
| `a-b` | La différence vaut $-216$ en entiers signés. On lui ajoute 256. | **40** |
| `a//b` | 24 est strictement inférieur à 240. | **0** |
| `a/b` | Le quotient flottant de 24 par 240 vaut un dixième. | **0,1** |

**Pour reproduire le calcul.** Les versions de NumPy qui contrôlent les bornes à la construction lèvent `OverflowError` sur `np.uint8(280)`. L’instruction `a = np.uint8(280 % 256)` permet de retrouver la situation étudiée en 2020.

> [!PIEGE]
> Convertir le résultat d’une soustraction en entier Python ne rétablit pas les bits perdus. Cette distinction sera décisive dans le calcul de distance de Q27.

### Q4

> [!INDICATION]
> Essayer mentalement le pixel blanc. Que devient la somme des deux premières composantes si elle est effectuée sur un octet ?

> [!INDICATION]
> Utiliser une opération de l’annexe qui donne une moyenne flottante. Dans quel ordre effectuer ensuite l’arrondi et la conversion ?

#### Solution

Le niveau de gris idéal est la moyenne arithmétique des trois intensités. Pour le blanc, la somme intermédiaire vaudrait 765. La fonction `np.mean` traite ici des entiers avec un calcul en flottant et fournit une moyenne comprise entre 0 et 255. Il reste à l’arrondir et à choisir le type du résultat.

```python
def gris(p):
    return np.uint8(round(np.mean(p)))
```

Pour le pixel de la page 3, la somme des composantes est 556. La moyenne vaut $185+1/3$, d’où le niveau **185**. Pour le triplet $(0,1,1)$, l’arrondi donne 1 alors qu’une troncature donnerait 0.

## I.B — Images

**Rappel de cours.** Dans une image, le premier indice désigne la ligne, le deuxième la colonne. La numérotation des axes commence à zéro. Un tableau de taille `(h, w, 3)` possède donc un axe 2 qui regroupe les couleurs de chaque pixel.

### Q5

> [!INDICATION]
> Faire correspondre chaque entrée de `shape` à un indice. Que reste-t-il après avoir donné les deux premiers indices ?

#### Solution

La forme `(3000, 4000, 3)` décrit **3 000 lignes et 4 000 colonnes**, avec trois intensités par case. Au format largeur × hauteur, la photo mesure **4 000 × 3 000 pixels**, soit 12 millions de pixels.

La position `[0, 0]` est en haut à gauche. Le vecteur lu contient respectivement **144 de rouge, 191 de vert et 221 de bleu**, chaque intensité étant codée par un entier non signé sur 8 bits.

### Q6

> [!INDICATION]
> Écrire le type de la sortie attendue pour une seule case, puis chercher quel axe il faut réduire pour garder une valeur par position.

#### Solution

Pour chaque paire d’indices `i, j`, il s’agit d’appliquer le calcul de `gris` au vecteur `a[i, j]`. NumPy sait appliquer ce calcul à tous les pixels simultanément. La moyenne sur l’axe 2 élimine la dimension de longueur trois.

```python
def conversion(a):
    return np.uint8(a.mean(2).round())
```

| Étape | Forme obtenue | Type des éléments |
|---|---|---|
| Image en couleurs | `(h, w, 3)` | `np.uint8` |
| Moyenne sur l’axe 2 | `(h, w)` | `np.float64` |
| Arrondi | `(h, w)` | `np.float64` |
| Conversion finale | `(h, w)` | `np.uint8` |

> [!METHODE]
> Pour choisir un axe de calcul, écrire la forme de départ et barrer la dimension qui doit disparaître. La commande `a.mean()` sans axe produirait une seule valeur pour toute l’image.

## Partie II — Redimensionnement d’images

On note $N=HW$ le nombre de pixels de départ et $n=hw$ celui d’arrivée. L’interpolation copie une valeur de la source par pixel de sortie. Une moyenne locale résume toute une zone. La question de coût est donc de savoir combien de fois il faut lire les données de cette zone.

## II.A — Le contexte

### Q7

> [!INDICATION]
> Ramener toutes les longueurs en millimètres. Diviser la largeur totale par le nombre de vignettes d’une rangée avant d’utiliser le rapport de forme.

#### Solution

Notons $L$ la largeur imprimée en millimètres et $\rho$ le nombre de pixels par millimètre. La largeur totale en pixels est

$$\begin{aligned}
W_{\mathrm{final}} &= \rho L\\
                   &= 10\times 2\,000\\
                   &= 20\,000
\end{aligned}$$

On trouve la largeur d’une vignette en répartissant ces pixels entre 40 colonnes. Comme la largeur vaut les quatre tiers de la hauteur, la hauteur est les trois quarts de la largeur.

$$\begin{aligned}
w &= W_{\mathrm{final}}/40\\
  &= 500\\
h &= 3w/4\\
  &= 375\\
H_{\mathrm{final}} &= 40h\\
                   &= 15\,000
\end{aligned}$$

Les tailles sont **500 × 375 pixels pour la vignette** et **20 000 × 15 000 pixels pour la photomosaïque**. Pour vérifier l’échelle, une vignette occupe 50 mm en largeur. Quarante vignettes occupent bien deux mètres.

## II.B — Algorithme d’interpolation au plus proche voisin

### Q8

> [!INDICATION]
> Choisir le tableau que les boucles doivent remplir intégralement, même lorsque l’image est agrandie.

> [!INDICATION]
> Les facteurs de changement d’échelle sont des fractions. Traduire la partie entière d’un produit par un quotient entier en soignant l’ordre des opérations.

#### Solution

Le pixel $(i,j)$ de la sortie doit être lu à la ligne $I$ et à la colonne $J$ de l’entrée, avec les indices prescrits par l’énoncé.

$$\begin{aligned}
I &= \left\lfloor\frac{iH}{h}\right\rfloor\\
J &= \left\lfloor\frac{jW}{w}\right\rfloor
\end{aligned}$$

Comme $i<h$, le quotient $iH/h$ reste strictement inférieur à $H$. Son plancher est donc un indice valide. Le raisonnement sur les colonnes est identique. On peut calculer `I` une seule fois par ligne.

```python
def procheVoisin(A, w, h):
    H, W = A.shape
    a = np.empty((h, w), dtype=np.uint8)
    for i in range(h):
        I = i * H // h
        for j in range(w):
            J = j * W // w
            a[i, j] = A[I, J]
    return a
```

Par exemple, pour passer de trois à cinq colonnes, les colonnes lues sont successivement **0, 0, 1, 1, 2**. La répétition est l’effet attendu lors de cet agrandissement.

> [!PIEGE]
> Dans cet exemple, `W // w` vaut zéro. En écrivant `j * (W // w)`, on lirait toujours la première colonne. Il faut multiplier avant de diviser.

### Q9

> [!INDICATION]
> Compter les passages dans la boucle intérieure, puis le nombre d’accès au tableau pour un passage.

#### Solution

Les $h$ lignes demandent chacune $w$ affectations. Un calcul d’indice et une copie d’octet prennent un temps constant. Le nombre de calculs de l’indice de ligne est seulement $h$.

$$\boxed{T_{\mathrm{voisin}} = \Theta(hw)}$$

Le temps est donc **linéaire en $n$**, y compris lors d’une forte réduction où seules quelques valeurs de l’entrée sont lues.

## II.C — Algorithme de réduction par moyenne locale

### Q10

> [!INDICATION]
> Dessiner les blocs que visitent les deux boucles pour une image de six colonnes et quatre lignes réduite à trois colonnes et deux lignes.

> [!INDICATION]
> Distinguer les pas des boucles, les bornes des tranches et les indices d’écriture dans `a`.

#### Solution

Les quotients $p_h=H/h$ et $p_w=W/w$ sont ici entiers. Le premier est le nombre de lignes par bloc, le second le nombre de colonnes. Un déplacement de `ph` lignes dans `A` correspond à un déplacement d’une ligne dans `a`.

Les boucles énumèrent les coins supérieurs gauches des blocs. La tranche `A[I:I+ph, J:J+pw]` contient toutes les cases du bloc, les deux bornes supérieures étant exclues. Le code écrit la **moyenne arrondie du bloc** en `a[I // ph, J // pw]`.

Sur l’image `img1` du sujet ramenée à la taille 3 × 2, les blocs ont deux lignes et deux colonnes. Le premier bloc donne

$$\begin{aligned}
m &= \frac{85+0+119+102}{4}\\
  &= 76{,}5
\end{aligned}$$

À mi-chemin entre deux entiers, l’arrondi de Python et de NumPy choisit l’entier pair. Le premier pixel vaut donc 76. En traitant les six blocs, on obtient

$$a = \begin{pmatrix}
76 & 130 & 122\\
202 & 153 & 123
\end{pmatrix}$$

### Q11

> [!INDICATION]
> Une instruction de la boucle appelle une fonction dont le coût dépend de la taille du bloc. Compter les pixels lus par l’ensemble de ces appels.

#### Solution

Une tranche NumPy est une vue créée en temps constant. Le calcul de sa moyenne exige de parcourir les $p_h p_w$ valeurs. Les $hw$ blocs étant disjoints, le nombre de pixels lus est

$$\begin{aligned}
n p_h p_w &= hw\,\frac{H}{h}\frac{W}{w}\\
          &= HW\\
          &= N
\end{aligned}$$

Les $n$ arrondis et écritures coûtent au plus autant en ordre de grandeur. Le temps est **$\Theta(N)$**.

> [!METHODE]
> Dans une boucle qui appelle une opération sur un tableau, multiplier le nombre d’appels par la taille effectivement parcourue à chaque appel. Cette taille peut changer avec le facteur de réduction.

## II.D — Optimisation de la réduction par moyenne locale

**Rappel de cours.** Une somme préfixe contient la somme des valeurs précédant une borne. Sur une ligne, soustraire deux sommes préfixes isole un intervalle. Sur une image, on peut effectuer cette opération dans les deux directions. La ligne et la colonne nulles de `S` permettent de traiter les blocs touchant le bord par le même calcul que les autres.

### Q12

> [!INDICATION]
> Chercher une image qui rend maximale la somme de tous les pixels. Identifier la case qui contient cette somme.

#### Solution

Chaque terme est positif ou nul. La case `S[H, W]` contient la somme de tous les pixels et majore les autres cases. Pour une image entièrement blanche, chaque pixel atteint 255. Avec 50 millions de pixels, cela donne

$$\begin{aligned}
S_{\max} &= 255N\\
         &= 255\times 50\,000\,000\\
         &= 12\,750\,000\,000
\end{aligned}$$

La valeur maximale d’un entier non signé sur 32 bits est

$$2^{32}-1 = 4\,294\,967\,295$$

**Le type `np.uint32` ne suffit donc pas.** Même 33 bits ne permettraient de représenter que des valeurs strictement inférieures à $8\,589\,934\,592$. Il faut au moins 34 bits. On emploie `np.uint64` pour la table.

### Q13

> [!INDICATION]
> Comparer les rectangles associés aux cases `S[i+1, j+1]` et `S[i, j+1]`. Quelle partie de l’image reste à ajouter ?

> [!INDICATION]
> Lorsqu’on avance d’une colonne sur une ligne donnée, comment mettre à jour la somme de la partie nouvelle avec une seule lecture de `A` ?

#### Solution

Fixons une ligne $i$. Au moment de traiter la colonne $j$, on appelle $L_j$ la somme de cette ligne depuis la colonne 0 jusqu’à $j$ incluse. On la met à jour en ajoutant le nouveau pixel. Le rectangle recherché se décompose en deux parties disjointes, le rectangle déjà traité des $i$ premières lignes et cette portion de ligne.

$$\boxed{S(i+1,j+1) = S(i,j+1)+L_j}$$

Les zéros de la première ligne et de la première colonne correspondent aux rectangles vides. Les conversions en `int` font effectuer les additions intermédiaires en entiers Python.

```python
def tableSommation(A):
    H, W = A.shape
    S = np.zeros((H + 1, W + 1), dtype=np.uint64)
    for i in range(H):
        ligne = 0
        for j in range(W):
            ligne += int(A[i, j])
            S[i + 1, j + 1] = int(S[i, j + 1]) + ligne
    return S
```

**Justification.** À l’entrée d’une nouvelle ligne, `ligne` vaut zéro et la ligne précédente de `S` est connue. Après l’addition de `A[i, j]`, `ligne` vaut exactement $L_j$. L’affectation applique donc la décomposition précédente. Les boucles calculent toutes les cases intérieures dans un ordre où chaque valeur nécessaire est disponible.

Le tableau possède $(H+1)(W+1)$ cases. Sa mise à zéro puis les $HW$ passages de coût constant donnent **un temps et une taille de table en $\Theta(N)$**.

> [!PIEGE]
> Une double boucle qui calcule `A[:i+1, :j+1].sum()` à chaque case reparcourt les mêmes rectangles. La somme des aires parcourues est proportionnelle à $H^2W^2$.

### Q14

> [!INDICATION]
> Regrouper les quatre termes de la ligne 8 comme dans les parenthèses du programme. Pour la première différence, quelles colonnes ont disparu ?

> [!INDICATION]
> Les deux différences concernent les mêmes colonnes mais des hauteurs différentes. Dessiner la zone qui subsiste après la dernière soustraction.

#### Solution

On utilise $p_h=H/h$ et $p_w=W/w$ entiers, comme le demandent les boucles de réduction. Les dimensions de l’image réduite divisent donc celles de l’original. Fixons le coin $(I,J)$ d’un bloc. La quantité

$$B(t) = S(t,J+p_w)-S(t,J)$$

additionne les pixels des $t$ premières lignes dans les seules colonnes de `J` à `J+pw-1`. On retire ensuite la partie située au-dessus de la ligne $I$.

$$\boxed{X = B(I+p_h)-B(I)}$$

Il reste la somme du bloc. Chacune des différences porte sur deux sommes emboîtées dans le bon ordre, ce qui évite de passer par une valeur négative pour des entiers non signés.

**Exemple.** Reprenons le bloc du bas au centre dans la réduction de `img1` de Q10. Il commence à la ligne 2 et à la colonne 2. Les quatre sommes donnent

$$\begin{aligned}
B(4) &= 2\,249-1\,114\\
     &= 1\,135\\
B(2) &= 828-306\\
     &= 522\\
X    &= 1\,135-522\\
     &= 613
\end{aligned}$$

Les quatre pixels sont 90, 112, 225 et 186. Leur somme vaut bien 613. En divisant par 4 et en arrondissant, on retrouve **153**.

### Q15

> [!INDICATION]
> Repérer les données qui sont déjà disponibles quand on entre dans la fonction. Quel coût dépend encore de l’aire d’un bloc ?

#### Solution

Les quatre accès à `S`, les trois différences, la division, l’arrondi et l’écriture ont un coût indépendant du nombre de pixels du bloc. Il y a un bloc par pixel de sortie.

$$\boxed{T_{\text{réduction}} = \Theta(n)}$$

Si l’on part uniquement de l’image `A`, il faut d’abord construire la table de Q13. On obtient $\Theta(N+n)$, donc **$\Theta(N)$ pour une réduction isolée**. Le coût de préparation peut être réparti entre plusieurs appels.

### Q16

> [!INDICATION]
> Lister les indices extraits par `0:H+1:ph`. Lequel sert de bord inférieur à la dernière rangée de blocs ?

> [!INDICATION]
> Suivre une seule case $(i,j)$ à travers `sred`, `dc` puis `dl`. Comparer chacune des différences avec la bande de Q14.

#### Solution

Le pas `ph` sélectionne les lignes $0,p_h,2p_h,\ldots,H$. La borne d’arrêt `H+1` est exclue, ce qui inclut bien $H$. Les colonnes suivent le même principe.

| Tableau | Forme | Interprétation |
|---|---|---|
| `sred` | $(h+1,w+1)$ | Valeurs de `S` sur les sommets du pavage |
| `dc` | $(h+1,w)$ | Sommes des bandes de largeur $p_w$ depuis le haut |
| `dl` | $(h,w)$ | Sommes dans les blocs |
| `d` | $(h,w)$ | Moyennes avant arrondi |

Pour le pixel $(i,j)$, écrivons $I=i p_h$ et $J=j p_w$. La ligne 4 donne directement

$$\mathrm{sred}[i,j] = S(I,J)$$

La tranche `[:, 1:]` commence une colonne plus loin que `[:, :-1]`. On obtient donc à la ligne 5

$$\begin{aligned}
\mathrm{dc}[i,j] &= \mathrm{sred}[i,j+1]-\mathrm{sred}[i,j]\\
                 &= S(I,J+p_w)-S(I,J)\\
                 &= B(I)
\end{aligned}$$

La ligne 6 reproduit la différence suivant l’axe des lignes.

$$\begin{aligned}
\mathrm{dl}[i,j] &= \mathrm{dc}[i+1,j]-\mathrm{dc}[i,j]\\
                 &= B(I+p_h)-B(I)\\
                 &= X
\end{aligned}$$

La division se fait case par case par $p_h p_w$, avec le même arrondi au plus proche et la même conversion en octet que dans la première version. **L’égalité vaut pour chaque pixel**, y compris au bord.

> [!METHODE]
> Pour démontrer l’équivalence entre une boucle et une expression vectorisée, donner la forme de chaque tableau intermédiaire puis écrire son coefficient général. Un test sur une image permet ensuite de repérer un décalage éventuel.

### Q17

> [!INDICATION]
> Pour chaque ligne de la seconde version, déterminer si le résultat partage les données de départ ou s’il faut réserver de nouvelles cases.

> [!INDICATION]
> Séparer les tableaux déjà fournis, la place du résultat et la mémoire temporaire de travail.

#### Solution

Dans la première version, les variables de boucle et la somme d’un bloc occupent une place constante en dehors de la sortie. Dans la seconde, `sred` est une vue de `S`. En revanche, `dc` contient $(h+1)w$ valeurs nouvellement calculées. Les tableaux `dl`, `d` et le résultat de l’arrondi contiennent chacun $hw$ valeurs.

Comme $h$ est au moins égal à un, le nombre $(h+1)w$ est au plus égal à $2n$. Toutes ces opérations portent sur un nombre de valeurs proportionnel à $n$.

| Coût | `réductionSommation1` | `réductionSommation2` |
|---|---|---|
| Temps une fois `S` disponible | $\Theta(n)$ | $\Theta(n)$ |
| Espace auxiliaire hors résultat | $\Theta(1)$ | $\Theta(n)$ |
| Espace ajouté en incluant le résultat | $\Theta(n)$ | $\Theta(n)$ |
| Espace total avec `A` et `S` | $\Theta(N+n)$ | $\Theta(N+n)$ |

L’avantage pratique de la seconde fonction est la **vectorisation**. Les boucles de calcul s’exécutent dans les routines de NumPy. Le temps réel diminue généralement, même si l’ordre de grandeur asymptotique reste le même. Le prix à payer est la mémoire des résultats intermédiaires.

## II.E — Synthèse

### Q18

> [!INDICATION]
> Comment les contraintes changent-elles selon qu’on souhaite agrandir une image, la réduire une fois ou produire de nombreuses tailles à partir du même original ?

#### Solution

Pour une réduction par blocs, la condition de divisibilité doit être satisfaite sur **chacun des deux axes**. Elle n’intervient pas dans l’interpolation au plus proche voisin.

| Besoin | Méthode | Raisons du choix |
|---|---|---|
| Agrandissement ou rapport de tailles quelconque | `procheVoisin` | $\Theta(n)$, sans préparation. La duplication crée des marches en agrandissement. En réduction, une ligne fine peut disparaître entre les échantillons. |
| Réduction ponctuelle par facteurs entiers | `moyenneLocale` | $\Theta(N)$, sans table supplémentaire. Tous les pixels contribuent, ce qui atténue les variations fines. |
| Réductions répétées par facteurs entiers | `réductionSommation` | Mêmes niveaux de gris que la moyenne locale. La table coûte $\Theta(N)$ en temps et en place, puis chaque sortie coûte $\Theta(n)$. |

Pour $k$ réductions de tailles $n_1$ à $n_k$, le calcul direct par moyennes coûte $\Theta(kN)$. Avec la table, le coût cumulé devient

$$\boxed{T = \Theta\bigl(N+n_1+\cdots+n_k\bigr)}$$

Le gain est particulièrement intéressant si les sorties sont petites devant l’original. Construire la table d’une photo dont on ne tirera qu’une vignette laisse peu de chances d’amortir ce travail.

## Partie III — Sélection des images de la banque

La base décrit deux rôles possibles pour une personne. Elle peut avoir pris une photo et elle peut figurer sur celle-ci. Le chemin à suivre dans la base dépend du rôle visé par la question.

## III.A — Quelques requêtes

**Rappel de cours.** Une clé primaire identifie une ligne de façon unique. Une clé étrangère désigne une ligne d’une autre table. Les tables `Present` et `Decrit` représentent des associations. Un même identifiant de photo peut y apparaître sur plusieurs lignes, mais chaque couple constituant la clé primaire est unique.

| Information recherchée | Lien à suivre depuis `Photo` |
|---|---|
| Auteur | `PH_auteur` rejoint `Personne.PE_id` |
| Modèles figurant sur la photo | `PH_id` mène à `Present`, puis `PE_id` à `Personne` |
| Mots-clés | `PH_id` mène à `Decrit`, puis `MC_id` à `Motcle` |

### Q19

> [!INDICATION]
> Transformer la condition sur le rapport en un test exact entre deux entiers. Vérifier le sens de l’égalité sur une photo de quatre colonnes et trois lignes.

#### Solution

Les dimensions sont strictement positives. En multipliant l’égalité des deux rapports par trois fois la hauteur, on obtient la condition

$$3\,\mathrm{PH\_larg} = 4\,\mathrm{PH\_haut}$$

Elle se traduit directement avec les colonnes de `Photo`.

```sql
SELECT PH_id
FROM Photo
WHERE 3 * PH_larg = 4 * PH_haut;
```

> [!PIEGE]
> Une division entière peut rendre 1 aussi bien pour 400 divisé par 300 que pour 401 divisé par 300. Seule la première de ces deux photos convient. Le produit en croix les distingue.

### Q20

> [!INDICATION]
> Repérer la colonne de `Photo` qui indique qui a déclenché l’appareil. Pour cette clé, combien de lignes de `Personne` une photo peut-elle rejoindre ?

#### Solution

Le prénom est un attribut de `Personne`. On relie chaque photo à son auteur, puis on garde les deux prénoms demandés avant de compter les lignes.

```sql
SELECT COUNT(*) AS nombre
FROM Photo AS f
JOIN Personne AS a ON a.PE_id = f.PH_auteur
WHERE a.PE_prenom IN ('Alice', 'Bernard');
```

Comme `PE_id` est une clé primaire, la jointure produit au plus une ligne par photo. **`COUNT(*)` compte donc les clichés recherchés**, y compris ceux où personne ne figure.

### Q21

> [!INDICATION]
> Écrire le chemin des jointures entre l’identifiant de la photographie et le texte du mot-clé. Déterminer ensuite la première date à exclure.

#### Solution

Une ligne de `Decrit` relie un identifiant de photo à un identifiant de mot-clé. On a besoin de `Photo` pour la date et de `Motcle` pour le texte. La comparaison stricte avec le début du 1er janvier 2006 conserve toutes les heures du 31 décembre 2005.

```sql
SELECT DISTINCT f.PH_id, f.PH_date
FROM Photo AS f
JOIN Decrit AS d ON d.PH_id = f.PH_id
JOIN Motcle AS m ON m.MC_id = d.MC_id
WHERE f.PH_date < '2006-01-01'
  AND m.MC_texte = 'surf';
```

La clé de `Motcle` est son identifiant. L’unicité du texte seul n’est pas imposée par la figure 4. `DISTINCT` assure que chaque couple identifiant-date apparaît une seule fois.

### Q22

> [!INDICATION]
> Une personne peut être photographe sur un cliché et modèle sur un autre. Quelles égalités prouvent que les deux rôles sont tenus par la même personne sur la même photo ?

#### Solution

L’alias `a` désigne la personne liée à `f` par la colonne auteur. Pour que la photo soit un selfie au sens du sujet, il doit exister une ligne de `Present` ayant pour clés l’identifiant de `f` et celui de `a`.

```sql
SELECT a.PE_prenom, f.PH_id
FROM Photo AS f
JOIN Personne AS a ON a.PE_id = f.PH_auteur
JOIN Present AS r ON r.PH_id = f.PH_id AND r.PE_id = a.PE_id;
```

Les deux conditions du dernier `ON` réalisent ce test. La clé composée de `Present` fait qu’une photo satisfaisant la condition apparaît une seule fois. D’autres personnes peuvent figurer à côté de l’auteur.

### Q23

> [!INDICATION]
> Tester une première requête sur une photo d’Alice avec Bernard et un ami, puis sur une photo de deux personnes prénommées Alice.

> [!INDICATION]
> Faire deux comptages par photo. Le premier doit voir toutes les présences. Le second peut se limiter aux prénoms recherchés.

#### Solution

**Rappel de cours.** `WHERE` filtre les lignes avant leur répartition en groupes. `HAVING` teste une condition sur les groupes constitués. Une personne écartée par `WHERE` ne peut plus être comptée par un `HAVING` de la même requête.

On construit deux ensembles d’identifiants.

1. Dans `Present`, chaque groupe de même `PH_id` doit contenir exactement deux lignes. La clé de la table garantit qu’elles représentent deux personnes différentes.
2. Après jointure avec `Personne` et filtrage sur les deux prénoms, on exige deux **prénoms distincts**. Il faut donc qu’Alice et Bernard soient tous les deux présents.

Le `AND` impose l’appartenance simultanée aux deux ensembles. La requête principale restitue les photographies avec toutes leurs colonnes.

```sql
SELECT f.*
FROM Photo AS f
WHERE f.PH_id IN (
    SELECT PH_id
    FROM Present
    GROUP BY PH_id
    HAVING COUNT(*) = 2
)
AND f.PH_id IN (
    SELECT r.PH_id
    FROM Present AS r
    JOIN Personne AS p ON p.PE_id = r.PE_id
    WHERE p.PE_prenom IN ('Alice', 'Bernard')
    GROUP BY r.PH_id
    HAVING COUNT(DISTINCT p.PE_prenom) = 2
);
```

| Présences | Nombre total | Nombre de prénoms recherchés distincts | Photo retenue |
|---|---|---|---|
| Alice et Bernard | 2 | 2 | Oui |
| Alice, Bernard et Camille | 3 | 2 | Non |
| Alice et Camille | 2 | 1 | Non |
| Deux personnes prénommées Alice | 2 | 1 | Non |

Le sujet ne donne que les prénoms. Comme en Q20, s’il faut distinguer des homonymes, il faut disposer des deux valeurs de `PE_id` visées.

> [!METHODE]
> Pour traduire « tous les éléments demandés et eux seuls », contrôler la présence de chacun et l’absence de tout élément supplémentaire. Garder l’ensemble complet pour le deuxième contrôle.

## III.B — Internationalisation des mots-clés

### Q24

> [!INDICATION]
> Distinguer ce qui reste identique lorsqu’on passe de « montagne » à « mountain » et ce qui change.

> [!INDICATION]
> Le changement de langue doit se faire dans `WHERE`. Chercher une organisation où la langue est une valeur de colonne et où la photo garde une seule association avec le concept.

#### Solution

Une photo est liée au concept « montagne ». Le texte qui permet de chercher ce concept dépend de la langue. On garde donc **le même identifiant de concept dans `Decrit`** et on place les libellés dans une relation séparée.

| Relation modifiée ou nouvelle | Attributs et types | Clé primaire |
|---|---|---|
| `Motcle` | `MC_id` entier | `MC_id` |
| `Langue` | `LG_code` chaîne | `LG_code` |
| `Traduction` | `MC_id` entier, `LG_code` chaîne, `MC_texte` chaîne non nulle | `(MC_id, LG_code)` |

Dans `Traduction`, `MC_id` référence `Motcle` et `LG_code` référence `Langue`. On impose aussi l’unicité de `(LG_code, MC_texte)` pour qu’un mot exprimé dans une langue identifie un seul concept.

La clé primaire assure **au plus un libellé par concept et par langue**. Pour en avoir exactement un, on vérifie lors de l’alimentation de la base que chaque couple concept-langue possède sa traduction. L’ajout d’une langue suppose donc de renseigner tous les concepts.

Voici un exemple de lignes de `Traduction` avec un identifiant choisi pour l’illustration.

| `MC_id` | `LG_code` | `MC_texte` |
|---|---|---|
| 32 | fr | montagne |
| 32 | en | mountain |
| 32 | de | Berg |
| 32 | es | montaña |

Les quatre recherches aboutissent à 32. Une seule association dans `Decrit` suffit alors pour retrouver une même photographie dans les quatre langues.

> [!PIEGE]
> Créer une colonne de texte par langue obligerait à changer le nom de colonne dans les requêtes. Le cahier des charges exige que seuls les littéraux du `WHERE` changent.

### Q25

> [!INDICATION]
> Partir de la ligne de traduction recherchée. Quelle table fournit déjà les identifiants de photos pour le concept obtenu ?

#### Solution

On choisit `en` comme code de l’anglais. Une fois le concept identifié, `Decrit` fournit directement les identifiants de photos.

```sql
SELECT d.PH_id
FROM Decrit AS d
JOIN Traduction AS t ON t.MC_id = d.MC_id
WHERE t.LG_code = 'en'
  AND t.MC_texte = 'mountain';
```

Avec les contraintes de Q24, la recherche détermine au plus un `MC_id`. Chaque couple de `Decrit` étant unique, on obtient chaque identifiant de photo une seule fois. Le remplacement de `'en'` et `'mountain'` par `'fr'` et `'montagne'` conserve le résultat.

## Partie IV — Placement des vignettes

On appelle **pavé** la zone que l’on veut remplacer et **vignette** l’image candidate à ce remplacement. Les deux ont la même taille. Il faut distinguer les coordonnées d’un pavé dans la grille et les coordonnées de son premier pixel dans l’image.

## IV.A — Préparatifs

### Q26

> [!INDICATION]
> Compter les pixels d’une ligne complète de la mosaïque. La source peut-elle devoir être agrandie ?

#### Solution

Il y a $p$ vignettes côte à côte, chacune large de $w$ pixels. La largeur finale est donc $pw$. En comptant les lignes de la même façon, on obtient une hauteur $ph$. La fonction de Q8 convient à toute taille et retourne une nouvelle image.

```python
def initMosaïque(source, w, h, p):
    return procheVoisin(source, p * w, p * h)
```

L’ordre des arguments de `procheVoisin` est largeur puis hauteur. Le tableau renvoyé a pour forme **`(p*h, p*w)`**. Avec les dimensions de Q7, on retrouverait `(15000, 20000)`.

### Q27

> [!INDICATION]
> Comparer deux images d’un pixel, l’une noire et l’autre blanche, dans les deux ordres. À quelle étape du calcul une valeur peut-elle devenir négative ?

> [!INDICATION]
> Choisir un type permettant de calculer aussi bien une différence signée que la somme des écarts sur une grande image.

#### Solution

Une différence de niveaux de gris est comprise entre $-255$ et $255$. En arithmétique sur un octet non signé, la différence de 0 et de 255 donnerait 1 modulo 256. Une valeur absolue calculée ensuite donnerait encore 1.

On convertit donc les **opérandes** en entiers Python. La somme, elle aussi en entiers Python, peut atteindre $255hw$ sans dépassement de capacité.

```python
def L1(a, b):
    h, w = a.shape
    total = 0
    for i in range(h):
        for j in range(w):
            total += abs(int(a[i, j]) - int(b[i, j]))
    return total
```

Chaque paire de pixels fournit exactement un terme à la somme des valeurs absolues. Cette fonction renvoie un `int` et demande **$\Theta(n)$ en temps et $\Theta(1)$ en mémoire auxiliaire** dans le modèle de coût du sujet.

> [!METHODE]
> Tester la distance sur deux images identiques, puis sur un noir et un blanc dans les deux ordres. Les résultats attendus pour ces trois tests sur un pixel sont 0, 255 et 255.

### Q28

> [!INDICATION]
> Chercher ce qu’il faut mémoriser après avoir examiné les premières vignettes pour ne jamais recalculer une distance déjà obtenue.

#### Solution

La liste doit contenir au moins une vignette pour que le minimum existe. Le premier élément donne une distance de référence et un indice valide. Pour les éléments suivants, on change les deux valeurs ensemble lorsqu’on obtient une distance strictement plus petite.

```python
def choixVignette(pavé, vignettes):
    meilleur = 0
    minimum = L1(pavé, vignettes[0])
    for k in range(1, len(vignettes)):
        distance = L1(pavé, vignettes[k])
        if distance < minimum:
            meilleur = k
            minimum = distance
    return meilleur
```

**Rappel de cours.** Un invariant de boucle est une propriété vraie avant la première itération, conservée par chaque itération et permettant de justifier le résultat à la sortie.

Ici, après examen des $k$ premières vignettes, `minimum` est la plus petite distance rencontrée et `meilleur` le premier indice qui la réalise. C’est vrai après l’initialisation. Une nouvelle distance améliore le minimum ou laisse valide le choix précédent, y compris en cas d’égalité. À la fin, la propriété porte sur la liste entière. **La liste et ses éléments restent intacts.**

## IV.B — Méthode sans restriction du choix des vignettes

### Q29

> [!INDICATION]
> Pour une case de grille $(i,j)$, compter les lignes et les colonnes de pixels déjà dépassées quand on arrive au début du pavé.

> [!INDICATION]
> Se rappeler qu’une tranche NumPy est une vue. Une fois le choix effectué, quels pixels de la source redimensionnée doivent encore être consultés ?

#### Solution

La forme de la première vignette donne `h` et `w`, communs à toute la banque. Le coin supérieur gauche du pavé de grille $(i,j)$ a pour coordonnées

$$\begin{aligned}
I &= ih\\
J &= jw
\end{aligned}$$

La tranche des lignes de `I` à `I+h-1` et des colonnes de `J` à `J+w-1` a bien la forme `(h, w)`. Par exemple, pour des vignettes de hauteur 2 et de largeur 3, le pavé de grille $(1,2)$ occupe les lignes 2 et 3 et les colonnes 6 à 8.

```python
def construireMosaïque(source, vignettes, p):
    h, w = vignettes[0].shape
    mosaïque = initMosaïque(source, w, h, p)
    for i in range(p):
        I = i * h
        for j in range(p):
            J = j * w
            pavé = mosaïque[I:I+h, J:J+w]
            k = choixVignette(pavé, vignettes)
            pavé[:, :] = vignettes[k]
    return mosaïque
```

`initMosaïque` crée une nouvelle image. À chaque étape, le pavé courant contient encore les pixels de la source redimensionnée car les pavés sont disjoints. Le choix porte toujours sur la banque entière, ce qui autorise la réutilisation d’une même vignette.

> [!PIEGE]
> `pavé = vignettes[k]` changerait seulement l’objet désigné par le nom `pavé`. Avec `pavé[:, :] = vignettes[k]`, on écrit dans toutes les cases de la vue et donc dans la mosaïque.

### Q30

> [!INDICATION]
> Pour un pavé, distinguer le coût de la recherche et celui de la copie. Revenir ensuite au nombre total de pavés et inclure le redimensionnement initial.

#### Solution

On a $n=hw$ pixels par vignette, $r=p^2$ emplacements et $q$ choix par emplacement. La mosaïque contient donc $rn$ pixels.

| Opération | Nombre d’exécutions | Temps par exécution |
|---|---|---|
| Redimensionner la source | 1 | $\Theta(rn)$ |
| Créer la vue d’un pavé | $r$ | $\Theta(1)$ |
| Calculer une distance | $rq$ | $\Theta(n)$ |
| Copier la vignette retenue | $r$ | $\Theta(n)$ |

La banque est non vide. Le coût des distances suffit donc à donner l’ordre de grandeur de l’ensemble.

$$\boxed{T(n,r,q) = \Theta(rqn)}$$

On peut retrouver ce résultat en observant que chacun des $rn$ pixels de la mosaïque est comparé à un pixel de chacune des $q$ vignettes.

## IV.C — Améliorations

Les deux dernières questions laissent le choix de la stratégie. On propose de garantir d’abord le nombre d’indices distincts, puis de fixer un écart souhaité entre répétitions. La ressemblance avec le pavé départage les vignettes admises par ces règles.

### Q31

> [!INDICATION]
> Comparer le nombre de cases au nombre d’indices de la banque. À quel moment une répétition devient-elle inévitable ?

> [!INDICATION]
> Choisir une distance sur la grille des pavés. Pour une vignette déjà posée plusieurs fois, quelle occurrence risque le plus de gêner le nouveau placement ?

> [!INDICATION]
> Prévoir ce que fait l’algorithme si toutes les vignettes ont déjà été utilisées près du pavé courant.

#### Solution

**Diversité.** On distingue les vignettes par leur indice, seule identité dont dispose le programme. Il y a au plus $q$ indices et $r$ emplacements. Tant qu’il existe des indices inédits, on choisit celui dont la vignette minimise $L_1$ sur le pavé courant. Chaque étape ajoute alors un indice différent. Le nombre final d’indices utilisés est exactement

$$\boxed{D = \min(q,r)}$$

Si la banque est assez grande, la construction s’arrête sans répétition.

**Éloignement.** Pour les réemplois, on fixe un entier $d$ strictement positif, mesuré en pas de la grille. Pour un indice $k$, une ancienne position $(u,v)$ et la nouvelle position $(i,j)$, le carré de l’écart vaut

$$e^2 = (i-u)^2+(j-v)^2$$

On note $m_k$ le plus petit de ces carrés sur les occurrences précédentes de $k$. On lui attribue le score

$$s_k = \min(d^2,m_k)$$

On conserve les indices dont le score est maximal. Le plafond a un rôle précis. Si plusieurs indices permettent de respecter l’écart souhaité, ils sont à égalité et on peut privilégier la ressemblance. Si aucun ne le permet, on éloigne autant que possible la répétition la plus proche. Dans les deux cas, **`choixVignette` départage les candidats par $L_1$**.

**Exemple.** Prenons une source noire, deux vignettes d’un pixel, l’une noire (indice 0), l’autre blanche (indice 1), et $d=2$. Sur une grille de deux cases de côté, la première ligne utilise les deux indices. En bas à gauche, le carré de la distance à l’indice 0 vaut 1, celui de la distance à l’indice 1 vaut 2. On reprend l’indice 1. La grille des indices est finalement

$$P = \begin{pmatrix}
0 & 1\\
1 & 0
\end{pmatrix}$$

L’écart demandé dépasse même la longueur de la diagonale. Le choix par score réussit néanmoins à placer les répétitions en diagonale. Avec une seule vignette dans la banque, toute répétition est imposée.

> [!METHODE]
> Pour une stratégie gloutonne, préciser ce qui est garanti sur toute la construction et ce qui est optimisé seulement au moment du choix. Ici la diversité est maximale. L’espacement et la fidélité visuelle dépendent de l’ordre de parcours.

### Q32

> [!INDICATION]
> Conserver les indices déjà placés dans une grille de même découpage que la mosaïque. Représenter explicitement les cases encore libres.

> [!INDICATION]
> Le score est plafonné. Chercher jusqu’où regarder autour de la case courante pour trouver toutes les occurrences capables de le diminuer.

> [!INDICATION]
> Si l’on passe à `choixVignette` une liste réduite, préparer le moyen de retrouver l’indice dans la banque d’origine.

#### Solution

On reprend le parcours de Q29, de gauche à droite et de haut en bas. La fonction `candidats` se charge de la diversité et de l’écart. La fonction `belleMosaïque` réalise le choix visuel et met à jour l’historique.

| Variable | Rôle |
|---|---|
| `plan[i][j]` | Indice de la vignette en ligne `i` et colonne `j` de la grille, ou `-1` tant que la case est libre |
| `utilisee[k]` | Booléen indiquant si l’indice `k` figure déjà dans le plan |
| `d` | Écart souhaité, par défaut deux pas de grille |
| `scores[k]` | Carré de l’écart à la plus proche occurrence de `k`, plafonné à `d*d` |
| `indices` | Indices admissibles dans la banque, rangés par ordre croissant |
| `choix` | Références aux vignettes admissibles dans le même ordre |

Si un écart de ligne ou de colonne atteint déjà `d`, le carré de la distance est au moins `d*d`. On peut donc limiter la visite aux lignes et colonnes situées à moins de `d` pas. Les lignes au-delà de `i` sont encore vides. Sur la ligne courante, le test de `-1` écarte les cases non traitées.

```python
def candidats(plan, utilisee, i, j, d):
    q = len(utilisee)
    libres = [k for k in range(q) if not utilisee[k]]
    if libres:
        return libres

    p = len(plan)
    scores = [d * d] * q
    for u in range(max(0, i - d + 1), i + 1):
        for v in range(max(0, j - d + 1), min(p, j + d)):
            k = plan[u][v]
            if k != -1:
                ecart2 = (i - u)**2 + (j - v)**2
                scores[k] = min(scores[k], ecart2)
    maximum = max(scores)
    return [k for k in range(q) if scores[k] == maximum]


def belleMosaïque(source, vignettes, p, d=2):
    h, w = vignettes[0].shape
    mosaïque = initMosaïque(source, w, h, p)
    plan = [[-1] * p for _ in range(p)]
    utilisee = [False] * len(vignettes)
    for i in range(p):
        I = i * h
        for j in range(p):
            J = j * w
            pavé = mosaïque[I:I+h, J:J+w]
            indices = candidats(plan, utilisee, i, j, d)
            choix = [vignettes[k] for k in indices]
            rang = choixVignette(pavé, choix)
            k = indices[rang]
            pavé[:, :] = vignettes[k]
            plan[i][j] = k
            utilisee[k] = True
    return mosaïque
```

**Pourquoi le code aboutit.** Si `libres` est vide, la liste `scores` a tout de même $q$ éléments. Les minima successifs incorporent toutes les positions qui peuvent diminuer le score de chaque indice. Un maximum est atteint puisque $q$ est strictement positif, et le choix est donc toujours possible.

**Lecture des indices.** Si `indices` vaut `[2, 5, 7]` et si `choixVignette` renvoie 1, l’indice à placer est 5. La mise à jour de `plan` et de `utilisee` se fait avec cette valeur de la banque. Les deux structures décrivent ainsi exactement les pavés remplis à l’entrée de l’itération suivante.

**Contrôle de l’espacement.** Avec $d=2$, les positions déjà remplies qui pourraient interdire un indice sont au plus les trois voisines de la ligne précédente et la voisine de gauche. Avec au moins cinq indices, il en reste donc toujours un qui respecte le seuil. Une banque plus petite peut déclencher le choix de repli illustré en Q31.

**Coût.** Pour un écart fixé, on parcourt au plus $q$ indices, un voisinage de taille bornée et au plus $q$ vignettes par pavé. Le temps est en $O(rqn)$ et les structures de sélection occupent $O(r+q)$ cases en dehors des images.

> [!PIEGE]
> La construction `[[-1] * p] * p` partagerait une même ligne entre toutes les rangées. La compréhension de liste crée ici une ligne indépendante à chaque itération.

## Bilan

Trois vérifications permettent de retrouver l’essentiel du raisonnement.

- **Quel type contient le résultat intermédiaire ?** Le blanc de Q4, l’image blanche de Q12 et l’écart noir-blanc de Q27 contrôlent respectivement une moyenne, un cumul et une différence signée.
- **Quels éléments une opération rassemble-t-elle ?** En Q16, les différences suivant les deux axes isolent exactement un bloc. En Q23, le premier comptage doit inclure toutes les personnes présentes pour détecter un éventuel troisième modèle.
- **Quelle information garder d’une étape à la suivante ?** Une somme de ligne suffit en Q13, un indice et une distance suffisent en Q28. Pour écarter les répétitions en Q32, il faut aussi connaître leur position.

Pour réviser, reprendre la réduction de `img1` en retrouvant le pixel 153 par les deux calculs, puis tracer à la main le choix des quatre cases de Q31. Ces deux exercices permettent de contrôler les bornes des tranches, le coût d’un calcul et la portée d’une décision locale.
