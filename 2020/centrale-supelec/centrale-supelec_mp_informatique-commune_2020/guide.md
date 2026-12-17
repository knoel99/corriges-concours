# Centrale-Supélec MP — Informatique commune 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |

## Présentation du sujet

De loin, une **photomosaïque** doit restituer la scène d’origine. De près, chaque rectangle doit montrer une petite photographie. Le sujet demande de programmer cette transformation. Le rectangle de l’image source est le *pavé*. La photo qui vient le remplacer est la *vignette*. Les deux ont la même taille au moment de la comparaison.

L’épreuve dure **3 heures**, calculatrice autorisée. On dispose de Python, notamment de `numpy` importé par `import numpy as np`, et de SQL. Les 32 questions se répartissent en quatre parties.

| Partie | Questions | Travail proposé | Temps indicatif |
|---|---|---|---|
| I. Pixels et images | Q1 à Q6 | Représenter les couleurs et passer au gris | 20 min |
| II. Redimensionnement d’images | Q7 à Q18 | Programmer une interpolation, puis comparer trois calculs de moyennes | 55 min |
| III. Sélection des images de la banque | Q19 à Q25 | Interroger les cinq tables et prévoir les traductions | 35 min |
| IV. Placement des vignettes | Q26 à Q32 | Chercher un minimum, construire la mosaïque et limiter les répétitions | 60 min |

Il reste ainsi dix minutes de relecture. Les Q1, Q2, Q5, Q7 et Q19 se traitent directement à partir des données. La difficulté augmente avec les différences de tranches en Q16 et le choix d’une stratégie en Q31. En cas de blocage sur la table de sommation, la partie SQL est indépendante. La construction de la partie IV peut s’appuyer sur la seule fonction de Q8 pour le redimensionnement.

## Partie I — Pixels et images

On part de trois intensités par pixel pour obtenir une seule intensité. Le point délicat est de choisir le type des opérations intermédiaires.

## I.A – Pixels

**Rappel de cours.** Un entier non signé sur $b$ bits prend les valeurs de 0 à $2^b-1$. L’énoncé adopte une arithmétique modulo $2^b$ en cas de dépassement de capacité. Un entier Python de type `int` peut, lui, grandir avec la valeur à représenter.

### Q1

> [!INDICATION]
> Compter d’abord les valeurs d’un canal, zéro compris. Pour un rouge fixé, combien reste-t-il de couples vert-bleu possibles ?

#### Solution

Un canal a huit bits, donc $2^8$ états possibles. Pour chacune des 256 valeurs de rouge, on choisit indépendamment l’une des 256 valeurs de vert et l’une des 256 valeurs de bleu. Le principe multiplicatif donne

$$
C=(2^8)^3
$$

$$
\boxed{C=16\,777\,216}
$$

> [!PIEGE]
> 255 est la plus grande intensité. Compter les valeurs de 1 à 255 ferait oublier l’intensité nulle sur chacun des canaux.

### Q2

> [!INDICATION]
> Utiliser la synthèse additive. Vérifier à la fois le nombre d’éléments du vecteur et le type imposé pour chacun.

#### Solution

Le noir est l’absence de lumière sur les trois canaux. Pour obtenir le blanc, on règle les trois intensités à leur maximum.

```python
blanc = np.array([255, 255, 255], dtype=np.uint8)
```

Le résultat est un vecteur de forme `(3,)`. Une seconde paire de crochets donnerait un tableau à deux dimensions.

### Q3

> [!INDICATION]
> Traiter la conversion de chaque opérande avant de calculer les expressions qui le contiennent.

> [!INDICATION]
> Pour une valeur négative, chercher son représentant dans l’intervalle de stockage en ajoutant un multiple de la taille de cet intervalle. Examiner séparément les deux divisions.

#### Solution

Dans le modèle du sujet, on conserve le reste de la division euclidienne de 280 par 256, soit 24. L’entier 240 est déjà représentable. À partir de ces valeurs stockées, la somme ordinaire vaut 264 et la différence vaut $-216$. Pour chacune, on revient dans l’intervalle $[0,255]$.

| Expression | Opération effectuée | Valeur obtenue |
|---|---|---|
| `a` | $280-256$ | `24` |
| `b` | conservation de 240 | `240` |
| `a+b` | $264-256$ | `8` |
| `a-b` | $-216+256$ | `40` |
| `a//b` | partie entière du quotient de 24 par 240 | `0` |
| `a/b` | quotient flottant de 24 par 240 | `0.1` |

**Pour refaire l’expérience**, si `np.uint8(280)` lève `OverflowError` sur la version de NumPy utilisée, écrire `np.uint8(280 % 256)` pour se placer dans les conditions de l’épreuve de 2020.

> [!METHODE]
> Pour vérifier une soustraction sur 8 bits, ajouter le résultat au second opérande et réduire modulo 256. Ici, la somme de 40 et de 240 redonne bien 24 après réduction.

### Q4

> [!INDICATION]
> Examiner le calcul sur un pixel blanc. À quel moment une addition des composantes sur un octet poserait-elle problème ?

> [!INDICATION]
> Distinguer le calcul de la moyenne, le choix de l’entier le plus proche et le type exigé au retour.

#### Solution

La somme de trois composantes peut atteindre 765. En employant `np.mean` sur les trois octets, on obtient directement une moyenne flottante dans $[0,255]$. On peut alors l’arrondir et convertir le résultat.

```python
def gris(p):
    return np.uint8(round(np.mean(p)))
```

Pour le pixel `[0, 0, 2]`, la moyenne vaut $2/3$. **Le gris attendu est 1**. Une conversion directe en entier aurait donné 0. La moyenne de trois entiers ne tombe jamais exactement à mi-chemin entre deux entiers.

## I.B – Images

**Rappel de cours.** La notation usuelle d’une taille d’image commence par la largeur. L’indexation d’un tableau NumPy commence par la ligne. Pour une image de largeur $w$ et de hauteur $h$, les formes sont `(h, w)` en gris et `(h, w, 3)` en RGB.

### Q5

> [!INDICATION]
> Sur la figure 2, utiliser l’exemple `img1[1, 5]` pour retrouver la signification des deux premiers indices, puis interpréter la dimension restante de `source`.

#### Solution

`source.shape` vaut `(3000, 4000, 3)`. Le premier axe compte 3 000 lignes, le second 4 000 colonnes et le dernier trois canaux de couleur. L’image de **4 000 × 3 000 pixels** contient donc 12 millions de pixels.

Les indices commencent à zéro. `source[0, 0]` fixe la première ligne et la première colonne. Il reste le vecteur des intensités du pixel **en haut à gauche**, avec 144 de rouge, 191 de vert et 221 de bleu, chacune sur un octet.

### Q6

> [!INDICATION]
> À ligne et colonne fixées, quel indice doit varier pour parcourir les composantes dont on veut la moyenne ?

#### Solution

Pour chaque couple d’indices `(i, j)`, on veut effectuer le calcul de Q4 sur `a[i, j, :]`. La réduction de l’axe des couleurs applique cette opération à tous les couples en une seule instruction.

```python
def conversion(a):
    return a.mean(axis=2).round().astype(np.uint8)
```

`mean(axis=2)` supprime l’axe des trois canaux. `round()` agit ensuite sur chaque moyenne et `astype(np.uint8)` crée le tableau d’octets demandé. Pour l’exemple de Q5, la somme des intensités vaut 556. La première case du tableau de gris vaut donc **185** après arrondi.

> [!PIEGE]
> Un appel à `a.mean()` sans axe calcule un seul nombre pour toute la photographie. Le contrôle de la forme de sortie `(h, w)` permet de déceler immédiatement cette erreur.

## Partie II — Redimensionnement d’images

La source `A` a $H$ lignes et $W$ colonnes, soit $N=HW$ pixels. La sortie `a` en contient $n=hw$. La distinction entre $N$ et $n$ explique les écarts de coût entre les méthodes.

**Rappel de cours.** Une complexité en $\Theta(n)$ encadre le temps par deux multiples positifs de $n$ pour des tailles assez grandes, dans le modèle usuel où une opération élémentaire a un coût constant. Pour une opération sur un tableau, il faut compter les éléments effectivement parcourus.

## II.A – Le contexte

### Q7

> [!INDICATION]
> Ramener les deux mètres à l’unité de la résolution, puis répartir les pixels d’une même ligne entre les vignettes de cette ligne.

#### Solution

La largeur est de 2 000 mm. Si $L$ est cette largeur en millimètres et $\rho$ la résolution en pixels par millimètre, la largeur d’une vignette est

$$
w=\frac{L\rho}{40}
$$

À 10 pixels par millimètre, la mosaïque mesure 20 000 pixels de large. Une vignette en occupe 500. Son rapport largeur sur hauteur impose

$$
h=\frac{3w}{4}
$$

On trouve **500 × 375 pixels par vignette**. Les 40 rangées de 375 pixels donnent une hauteur de 15 000 pixels. La photomosaïque mesure donc **20 000 × 15 000 pixels**.

> [!METHODE]
> Contrôler le calcul par les aires. Une vignette contient 187 500 pixels. Les 1 600 vignettes réunies contiennent bien les 300 millions de pixels de la mosaïque.

## II.B – Algorithme d’interpolation au plus proche voisin

### Q8

> [!INDICATION]
> Partir d’une case de l’image à remplir. La formule de l’énoncé indique où lire sa valeur dans la source.

> [!INDICATION]
> Pour prendre une partie entière par division euclidienne, repérer tout ce qui appartient au numérateur.

#### Solution

La case de sortie `(i, j)` reçoit le pixel de la ligne $\lfloor iH/h\rfloor$ et de la colonne $\lfloor jW/w\rfloor$. Les deux produits sont des entiers positifs ou nuls, donc `//` réalise les arrondis par défaut prescrits.

```python
def procheVoisin(A, w, h):
    H, W = A.shape
    a = np.empty((h, w), dtype=np.uint8)
    for i in range(h):
        ligne = i * H // h
        for j in range(w):
            a[i, j] = A[ligne, j * W // w]
    return a
```

Les lignes calculées sont positives ou nulles. Comme $i<h$, le quotient réel $iH/h$ est strictement inférieur à $H$. Sa partie entière est donc un indice valide. Le même raisonnement s’applique aux colonnes. Toutes les cases de `a` sont remplies et `A` reste intacte.

**Exemple avec `img1`.** Pour passer de 6 × 4 à 3 × 2, on lit les lignes 0 et 2, et les colonnes 0, 2 et 4. On obtient

$$
a=\begin{pmatrix}
85 & 127 & 85\\
255 & 90 & 63
\end{pmatrix}
$$

> [!PIEGE]
> `i * (H // h)` tronque le facteur avant de le multiplier. Pour passer de deux à quatre lignes, cette expression donnerait quatre fois la ligne zéro. Le code demandé prend deux fois chacune des lignes.

### Q9

> [!INDICATION]
> Compter les passages dans la boucle intérieure. Le nombre de pixels de l’image lue intervient-il dans le coût d’un passage ?

#### Solution

Pour chaque ligne de sortie, la boucle intérieure réalise $w$ lectures et autant d’écritures. À chaque tour, le calcul d’indice et l’accès au tableau coûtent un temps constant. Avec $h$ lignes, on obtient **$\Theta(hw)$, soit $\Theta(n)$**.

En particulier, lorsqu’on réduit fortement une image, de nombreux pixels de `A` ne sont jamais consultés.

## II.C – Algorithme de réduction par moyenne locale

### Q10

> [!INDICATION]
> Relever le pas de chaque boucle et le comparer à l’étendue de la tranche lue dans cette boucle. Suivre le premier bloc de `img1` pour une réduction de moitié sur chaque axe.

#### Solution

Les quantités $p_h=H/h$ et $p_w=W/w$ sont ici entières. Elles donnent la hauteur et la largeur du rectangle source associé à un pixel de sortie. La tranche `A[I:I+ph, J:J+pw]` commence en `(I, J)` et contient exactement $p_hp_w$ pixels.

Les origines successives avancent d’un bloc complet. Il n’y a ni recouvrement ni zone oubliée. Les quotients `I // ph` et `J // pw` donnent le numéro de ligne et de colonne du bloc dans la sortie. **Chaque bloc fournit un pixel égal à sa moyenne arrondie.**

Dans `img1`, pour une sortie de 3 × 2, le premier bloc contient 85, 0, 119 et 102. Leur somme vaut 306. La moyenne vaut 76,5 et l’arrondi au pair utilisé ici donne 76. On peut comparer toute l’image au résultat de Q8.

$$
a=\begin{pmatrix}
76 & 130 & 122\\
202 & 153 & 123
\end{pmatrix}
$$

### Q11

> [!INDICATION]
> La création d’une vue et le calcul de sa moyenne ont des coûts différents. Multiplier l’effectif du bloc par le nombre de blocs.

#### Solution

La tranche désigne une partie du tableau sans recopier ses valeurs. Le calcul de sa moyenne lit en revanche $p_hp_w$ éléments. Comme les blocs forment une partition de l’image source, le nombre de lectures vérifie

$$
hw\,p_hp_w=HW
$$

Il faut encore arrondir puis écrire $n$ résultats. Il s’agit d’une réduction, donc $n\leq N$. Le coût total est **$\Theta(N)$**.

> [!METHODE]
> On peut retrouver ce résultat sans compter les tours de boucle. Marquer chaque pixel de l’entrée au moment où il contribue à une moyenne montre que chacun est marqué exactement une fois.

## II.D – Optimisation de la réduction par moyenne locale

**Rappel de cours.** Une somme préfixe mémorise le total situé avant une borne. En dimension deux, `S[l, c]` somme le rectangle formé des `l` premières lignes et des `c` premières colonnes. Ainsi, `S[0, c]` et `S[l, 0]` valent zéro, et `S[H, W]` couvre toute la source. Les indices de `S` représentent des frontières entre pixels.

### Q12

> [!INDICATION]
> Chercher conjointement la case la plus grande de la table et l’image qui rend cette case aussi grande que possible.

#### Solution

Les valeurs des pixels sont positives ou nulles. La somme sur l’image entière est donc au moins aussi grande que celle de tout préfixe. Pour une image blanche de $N$ pixels, chaque terme vaut 255. On atteint la borne

$$
S_{\max}=255N
$$

Pour 50 millions de pixels, cela donne

$$
S_{\max}=12\,750\,000\,000
$$

La plus grande valeur de `np.uint32` est $2^{32}-1$, soit 4 294 967 295. **Le type `np.uint32` ne suffit pas.** La somme maximale dépasse même $2^{33}-1$ et tient sur 34 bits non signés. On utilisera `np.uint64`.

> [!PIEGE]
> L’arrondi final de la moyenne tient sur un octet. La table doit conserver la somme entière avant toute division, sur une capacité beaucoup plus grande.

### Q13

> [!INDICATION]
> Décomposer le rectangle à calculer en un rectangle déjà connu sur la ligne précédente et une portion de la ligne courante.

> [!INDICATION]
> De gauche à droite, mettre à jour la somme de cette portion en lisant un seul nouveau pixel. Prévoir une bordure pour que le cas du premier pixel soit traité par le même calcul.

#### Solution

On complète `S` ligne par ligne. Le rectangle qui se termine au pixel `A[i, j]` a pour hauteur $i+1$ et pour largeur $j+1$. Sa somme se trouve donc dans `S[i + 1, j + 1]`.

```python
def tableSommation(A):
    H, W = A.shape
    S = np.zeros((H + 1, W + 1), dtype=np.uint64)
    for i in range(H):
        cumul = 0
        for j in range(W):
            cumul += int(A[i, j])
            S[i + 1, j + 1] = int(S[i, j + 1]) + cumul
    return S
```

**Justification.** Les bords nuls donnent les bonnes sommes pour les rectangles vides. Supposons la ligne d’indice $i$ de `S` correcte. Au début de la boucle intérieure, `cumul` est nul. Après le passage en colonne $j$, il contient exactement la somme des pixels de `A[i, :j+1]`.

La valeur `S[i, j + 1]` compte les mêmes colonnes sur toutes les lignes précédentes. L’addition de ces deux quantités, sur des zones disjointes, fournit le rectangle recherché. La ligne suivante de `S` est ainsi correcte, ce qui établit le résultat par récurrence. Les conversions en `int` permettent de faire les additions en entiers Python avant le stockage dans `S`.

**Coût.** Il faut initialiser $(H+1)(W+1)$ cases, puis mettre à jour $HW$ cases en temps constant chacune. Avec des dimensions positives, l’initialisation demande au plus $4HW$ écritures. Le temps et la taille de la table sont donc en **$\Theta(N)$**.

> [!METHODE]
> Avec `img1`, la case `S[1, 2]` vaut 85. Sur la ligne suivante, les deux premiers pixels ont pour somme 221. Le calcul fournit donc `S[2, 2]` égal à 306, le total du premier bloc de Q10.

### Q14

> [!INDICATION]
> Dans la ligne qui calcule `X`, interpréter d’abord les deux parenthèses séparément comme des sommes sur des bandes verticales.

> [!INDICATION]
> Les bandes ont les mêmes colonnes. Repérer quelles lignes subsistent après leur soustraction.

#### Solution

On conserve les facteurs entiers $p_h=H/h$ et $p_w=W/w$. Considérons le bloc qui commence à la ligne $I$ et à la colonne $J$. Pour une hauteur $\ell$, la différence

$$
B(\ell)=S(\ell,J+p_w)-S(\ell,J)
$$

conserve les colonnes $J$ à $J+p_w-1$ sur les $\ell$ premières lignes. La bande de hauteur $I+p_h$ contient la bande de hauteur $I$ et, juste en dessous, le bloc recherché. On en déduit sa somme

$$
\boxed{X=B(I+p_h)-B(I)}
$$

Les soustractions dans cet ordre restent toutes positives ou nulles, même avec des données non signées. La fonction divise la somme par `nbp`, le nombre de pixels du bloc, puis arrondit et range cette moyenne dans la case correspondante de `a`.

**Exemple.** Reprenons la réduction de `img1` en 3 × 2. Le bloc du bas au milieu commence en `(2, 2)`. Voici les quatre valeurs utiles de la table.

| Frontière de ligne | Colonne 2 de `S` | Colonne 4 de `S` | Différence |
|---|---|---|---|
| 2 | 306 | 828 | 522 |
| 4 | 1 114 | 2 249 | 1 135 |

En retranchant 522 de 1 135, on obtient 613, la somme des intensités des quatre pixels du bloc. La moyenne vaut donc 153,25. On retrouve bien **153** en bas au milieu de l’image de Q10.

### Q15

> [!INDICATION]
> Lire la signature de la fonction pour déterminer si le coût de construction de la table intervient dans cet appel.

#### Solution

La table `S` est une entrée de la fonction. Pour chaque bloc, le calcul lit quatre valeurs de `S`, effectue trois soustractions, divise, arrondit et écrit un octet. Ce nombre d’opérations est indépendant de l’aire du bloc. Il y a $n$ blocs. **Le temps de la réduction seule est en $\Theta(n)$.**

Si `S` doit d’abord être produite, il faut ajouter le travail de Q13. Le premier calcul complet prend un temps en $\Theta(N+n)$, donc en $\Theta(N)$ pour une réduction. Les appels suivants sur la même source peuvent réutiliser `S`.

### Q16

> [!INDICATION]
> Trouver la forme exacte de `sred` en listant les indices retenus le long d’un axe. Vérifier la présence de la dernière frontière.

> [!INDICATION]
> Traduire chaque différence de tranches en une égalité portant sur une seule case. Comparer ensuite avec les deux bandes de Q14.

#### Solution

**Échantillonnage des frontières.** Le pas `ph` dans `0:H+1:ph` retient les indices $0,p_h,2p_h,\ldots,H$. Le dernier est bien inclus car la borne d’arrêt vaut `H+1`. Il y a donc $h+1$ indices de ligne. De même, on obtient $w+1$ indices de colonne. La vue `sred` vérifie

$$
\mathrm{sred}[i,j]=S(ip_h,jp_w)
$$

**Différences de colonnes.** Pour une ligne donnée, `sred[:, 1:]` commence une colonne après `sred[:, :-1]`. La soustraction case par case donne un tableau `dc` de forme `(h + 1, w)`.

$$
\mathrm{dc}[i,j]=S(ip_h,(j+1)p_w)-S(ip_h,jp_w)
$$

En posant $I=ip_h$ et $J=jp_w$, on reconnaît $B(I)$ de Q14. Une ligne plus bas, `dc[i + 1, j]` représente la bande de hauteur $I+p_h$.

**Différences de lignes.** La dimension verticale perd à son tour une unité. Le tableau `dl` de forme `(h, w)` contient

$$
\mathrm{dl}[i,j]=\mathrm{dc}[i+1,j]-\mathrm{dc}[i,j]
$$

C’est exactement la somme $X$ calculée en Q14. On divise par le même effectif $p_hp_w$. Les deux arrondis prennent l’entier le plus proche, avec choix de l’entier pair à mi-chemin. Les valeurs arrondies sont convertibles en octets. **Les deux images sont identiques.**

Pour l’exemple de `img1`, les tableaux intermédiaires permettent de suivre le calcul jusqu’au bloc de somme 613.

$$
\mathrm{sred}=\begin{pmatrix}
0 & 0 & 0 & 0\\
0 & 306 & 828 & 1314\\
0 & 1114 & 2249 & 3228
\end{pmatrix}
$$

$$
\mathrm{dc}=\begin{pmatrix}
0 & 0 & 0\\
306 & 522 & 486\\
1114 & 1135 & 979
\end{pmatrix}
$$

$$
\mathrm{dl}=\begin{pmatrix}
306 & 522 & 486\\
808 & 613 & 493
\end{pmatrix}
$$

> [!METHODE]
> Lorsqu’une expression NumPy paraît difficile à lire, noter la forme avant et après chaque opération, puis écrire le calcul d’un seul coefficient. Cette méthode donne à la fois le sens de l’opération et ses bornes.

### Q17

> [!INDICATION]
> Distinguer la mémoire déjà fournie, celle du résultat et celle que les calculs occupent provisoirement. Quelles expressions créent des tableaux ?

#### Solution

Dans `réductionSommation1`, une itération traite un bloc à l’aide de quelques scalaires. Dans `réductionSommation2`, la tranche `sred` partage sa mémoire avec `S`. En revanche, les soustractions, la division et l’arrondi créent des tableaux. Le plus grand des deux tableaux de différences, `dc`, contient $(h+1)w$ cases, soit au plus $2n$.

| Quantité | Version 1 | Version 2 |
|---|---|---|
| Temps avec `S` fournie | $\Theta(n)$ | $\Theta(n)$ |
| Mémoire auxiliaire hors entrées et sortie | $\Theta(1)$ | $\Theta(n)$ |
| Sortie seule | $\Theta(n)$ | $\Theta(n)$ |
| Mémoire totale avec `A` et `S` | $\Theta(N+n)$ | $\Theta(N+n)$ |

**L’avantage de la seconde version est le temps d’exécution pratique.** Les calculs sont vectorisés. Quelques appels à NumPy déclenchent des boucles en code compilé, ce qui évite d’interpréter des instructions Python pour chaque bloc. Le nombre d’éléments traités reste proportionnel à $n$.

> [!PIEGE]
> Compter les lignes du programme ne donne pas sa complexité. Une seule soustraction de deux tableaux de même forme calcule autant de différences qu’il y a de cases.

## II.E – Synthèse

### Q18

> [!INDICATION]
> Examiner successivement un agrandissement, une réduction isolée et plusieurs réductions de tailles différentes sur la même source. Tenir compte de la mémoire disponible.

#### Solution

| Besoin | Méthode adaptée | Justification |
|---|---|---|
| Agrandir ou utiliser un rapport quelconque | `procheVoisin` | Chaque pixel de sortie copie un pixel existant. Le temps est en $\Theta(n)$. |
| Réduire une fois par facteurs entiers | `moyenneLocale` | Chaque pixel initial participe à une moyenne. Un parcours en $\Theta(N)$ suffit, sans table de grande taille. |
| Réduire plusieurs fois par facteurs entiers | `réductionSommation` | Une table construite en $\Theta(N)$ permet ensuite un calcul en $\Theta(n)$ par sortie. |

Le plus proche voisin peut créer des blocs visibles à l’agrandissement. À la réduction, une alternance de colonnes noires et blanches dont on garde une colonne sur deux peut devenir entièrement noire. Une moyenne sur chaque paire de colonnes donne un gris et conserve mieux l’intensité d’ensemble. Elle peut en revanche adoucir les contours.

Les deux méthodes de moyenne donnent le même résultat. Pour $k$ réductions directes, on lit $k$ fois la source. Avec la table et des sorties de tailles $n_1,\ldots,n_k$, le coût devient

$$
T=\Theta(N+n_1+\cdots+n_k)
$$

**Le gain est surtout sensible pour plusieurs petites sorties issues de la même grande image.** Il faut pouvoir conserver la table en mémoire. Si l’on change de photographie à chaque appel, il faut aussi la reconstruire à chaque fois.

## Partie III — Sélection des images de la banque

La table `Photo` décrit chaque prise de vue, `Personne` réunit auteurs et modèles, et `Motcle` contient le vocabulaire de la banque. Il faut choisir la bonne liaison selon le rôle de chaque personne ou de chaque mot.

**Rappel de cours.** Une clé primaire identifie une ligne de façon unique. Une clé étrangère désigne une ligne d’une autre table. Une table d’association permet, par exemple, de représenter plusieurs personnes sur une photo et plusieurs photos pour une personne.

| Information cherchée | Chemin de jointure |
|---|---|
| Auteur de la photo | `Photo.PH_auteur` vers `Personne.PE_id` |
| Personne représentée | `Photo` vers `Present` par `PH_id`, puis vers `Personne` par `PE_id` |
| Mot-clé descriptif | `Photo` vers `Decrit` par `PH_id`, puis vers `Motcle` par `MC_id` |

## III.A – Quelques requêtes

### Q19

> [!INDICATION]
> Le rapport demandé est exact. Comment comparer deux fractions sans demander au moteur SQL d’effectuer une division ?

#### Solution

Pour une hauteur strictement positive, la condition sur la largeur $W$ et la hauteur $H$ équivaut à

$$
3W=4H
$$

Les deux dimensions et l’identifiant se trouvent dans `Photo`. Aucune jointure n’est nécessaire.

```sql
SELECT PH_id
FROM Photo
WHERE 3 * PH_larg = 4 * PH_haut;
```

> [!PIEGE]
> Si les divisions entières sont tronquées, les quotients `5 / 4` et `4 / 3` donnent tous deux 1. Le produit en croix distingue ces deux formats.

### Q20

> [!INDICATION]
> Repérer le verbe « prises ». Quelle colonne donne la personne derrière l’appareil ? Vérifier combien de lignes une photographie peut engendrer après la jointure.

#### Solution

On cherche l’auteur dans `Personne` par son identifiant. On filtre ensuite sur les deux prénoms. Le prédicat `IN` exprime que l’un ou l’autre convient.

```sql
SELECT COUNT(*) AS nombre
FROM Photo AS ph
JOIN Personne AS pe ON pe.PE_id = ph.PH_auteur
WHERE pe.PE_prenom IN ('Alice', 'Bernard');
```

La clé primaire `PE_id` assure qu’une photographie ne rencontre qu’une ligne d’auteur au plus. `COUNT(*)` compte donc les clichés retenus, y compris plusieurs clichés du même auteur. Une photographie prise par Alice reste comptée si Bernard y figure ou si personne n’y figure.

**Portée du filtre.** Le schéma ne garantit pas qu’un prénom soit unique. Si la banque contient deux personnes prénommées Alice, la requête retient les photos des deux. Pour viser une personne précise, il faudrait connaître son `PE_id`.

### Q21

> [!INDICATION]
> Suivre le lien entre un texte de mot-clé et un fichier photographique. Transformer « avant 2006 » en une comparaison avec une seule date frontière.

#### Solution

`Motcle` porte le texte « surf ». L’association `Decrit` fournit les identifiants des photos décrites par ce mot. Il faut encore retrouver dans `Photo` l’horodatage à filtrer et à afficher.

```sql
SELECT DISTINCT ph.PH_id, ph.PH_date
FROM Photo AS ph
JOIN Decrit AS d ON d.PH_id = ph.PH_id
JOIN Motcle AS m ON m.MC_id = d.MC_id
WHERE ph.PH_date < '2006-01-01'
  AND m.MC_texte = 'surf';
```

Le premier instant de 2006 est exclu par l’inégalité stricte. Une photo prise le 31 décembre 2005 à 23 h 59 reste donc admissible. `DISTINCT` évite les répétitions si des mots-clés d’identifiants différents portent le même texte.

> [!METHODE]
> Pour sélectionner une période, fixer la borne de début incluse et la borne de fin exclue. Cela évite d’avoir à connaître la précision de l’horodatage.

### Q22

> [!INDICATION]
> Une photographie possède un auteur et éventuellement plusieurs modèles. Comment exprimer que la même personne joue les deux rôles sur le même cliché ?

#### Solution

On lit le prénom de l’auteur grâce à `PH_auteur`. Pour que le cliché soit un selfie au sens du sujet, il faut aussi trouver dans `Present` le couple formé par l’identifiant de cette photo et celui de son auteur.

```sql
SELECT pe.PE_prenom, ph.PH_id
FROM Photo AS ph
JOIN Personne AS pe ON pe.PE_id = ph.PH_auteur
JOIN Present AS pr ON pr.PH_id = ph.PH_id
                  AND pr.PE_id = ph.PH_auteur;
```

La clé primaire composée de `Present` empêche de répéter ce couple. Les autres personnes présentes n’empêchent pas la sélection. Le résultat contient **une ligne par selfie**, avec le prénom demandé et l’identifiant de la photo.

> [!PIEGE]
> Si la jointure avec `Present` ne vérifie que l’identifiant de photo, toute scène avec au moins un modèle est retenue. Si elle ne vérifie que la personne, une apparition de l’auteur sur un autre cliché suffit.

### Q23

> [!INDICATION]
> Décomposer la demande en trois propriétés sur l’identifiant d’une photo. Les deux premières concernent chacune un prénom. La dernière concerne l’effectif du groupe entier.

> [!INDICATION]
> Imaginer une photo montrant Alice, Bernard et une troisième personne. À quel moment du calcul doit-on compter les lignes de `Present` pour pouvoir encore détecter cette personne ?

#### Solution

**Rappel de cours.** `WHERE` filtre des lignes avant regroupement. `GROUP BY` forme des groupes, puis `HAVING` retient ceux qui satisfont une condition sur le groupe. `INTERSECT` conserve les lignes communes à deux sélections de même format.

On constitue deux ensembles d’identifiants, celui des photos où figure Alice et celui des photos où figure Bernard. Un troisième ensemble contient les identifiants qui figurent exactement deux fois dans `Present`. Les lignes de cette table sont uniques par couple personne-photo. Deux lignes pour une photo représentent donc deux personnes distinctes.

```sql
SELECT ph.*
FROM Photo AS ph
WHERE ph.PH_id IN (
    SELECT PH_id
    FROM Present JOIN Personne USING (PE_id)
    WHERE PE_prenom = 'Alice'
    INTERSECT
    SELECT PH_id
    FROM Present JOIN Personne USING (PE_id)
    WHERE PE_prenom = 'Bernard'
    INTERSECT
    SELECT PH_id
    FROM Present
    GROUP BY PH_id
    HAVING COUNT(*) = 2
);
```

Les deux prénoms distincts imposent déjà deux personnes. Le comptage indépendant exclut tout tiers. Réciproquement, une photo d’Alice et Bernard seuls appartient aux trois ensembles. La requête externe récupère alors **toutes les colonnes des photographies voulues**. Comme en Q20, le ciblage de personnes précises en cas d’homonymie nécessiterait leurs identifiants.

> [!PIEGE]
> Un filtre préalable sur les deux prénoms suivi d’un décompte des seules lignes filtrées accepterait aussi une photo d’Alice, Bernard et Chloé. La ligne de Chloé aurait déjà disparu.

## III.B – Internationalisation des mots-clés

### Q24

> [!INDICATION]
> Distinguer la notion illustrée par une photo de la chaîne de caractères utilisée pour la nommer. Quelle information doit rester stable lorsqu’on change de langue ?

> [!INDICATION]
> Pour une notion et une langue données, déterminer combien de libellés sont souhaités. Examiner aussi le trajet inverse, du libellé à l’identifiant.

#### Solution

On dissocie le **concept** de ses **traductions**. Les associations de photos restent attachées au concept. On apporte les deux changements suivants.

| Table | Colonnes obligatoires | Contraintes |
|---|---|---|
| `Motcle` | `MC_id INTEGER` | Clé primaire `MC_id` |
| `Traduction` | `MC_id INTEGER`, `langue CHAR(2)`, `MC_texte VARCHAR(30)` | Clé primaire `(MC_id, langue)`, clé étrangère `MC_id` vers `Motcle`, unicité de `(langue, MC_texte)` |

On transfère le texte de `Motcle` à `Traduction`. La première contrainte de cette nouvelle table impose au plus un libellé par concept dans une langue. L’unicité du couple langue-libellé garantit qu’une recherche désigne une seule notion. On complète les traductions de chaque concept pour toutes les langues proposées. Cette dernière exigence de complétude se contrôle lors de l’alimentation de la banque.

Voici un exemple avec un identifiant arbitraire commun aux quatre traductions du sujet.

| `MC_id` | `langue` | `MC_texte` |
|---|---|---|
| 17 | fr | montagne |
| 17 | en | mountain |
| 17 | de | Berg |
| 17 | es | montaña |

`Decrit` conserve les mêmes couples d’identifiants. Associer une nouvelle photo au mot-clé 17 la rend immédiatement accessible dans les quatre langues, avec une seule ligne de description.

> [!METHODE]
> Tester un modèle de données en simulant une modification. Pour ajouter une langue, il suffit ici d’ajouter des lignes de traduction. Les associations avec les photos n’ont aucune raison de changer.

### Q25

> [!INDICATION]
> Partir de la table qui contient les deux constantes de recherche et rejoindre celle qui contient les identifiants à renvoyer.

#### Solution

La jointure par `MC_id` suffit. L’identifiant de chaque photo recherchée se trouve déjà dans `Decrit`.

```sql
SELECT d.PH_id
FROM Decrit AS d
JOIN Traduction AS t ON t.MC_id = d.MC_id
WHERE t.langue = 'en'
  AND t.MC_texte = 'mountain';
```

Avec la table d’exemple, le couple `('en', 'mountain')` désigne le concept 17. Si l’on remplace les deux constantes du `WHERE` par `'fr'` et `'montagne'`, on atteint encore le concept 17. **La liste des photos est indépendante de la langue.** Le couple langue-libellé est unique et chaque association concept-photo l’est aussi, donc aucune élimination de doublons n’est nécessaire.

## Partie IV — Placement des vignettes

La banque contient $q$ vignettes de mêmes dimensions, avec $q\geq 1$. Une grille de $p$ lignes et $p$ colonnes doit être remplie. On distingue la **ressemblance des contenus**, mesurée entre des images, de l’**éloignement des positions**, mesuré entre des cases de la grille.

## IV.A – Préparatifs

### Q26

> [!INDICATION]
> Compter les colonnes de pixels sur une ligne complète de la photomosaïque. Faire le même calcul verticalement. Quelle fonction de la partie II n’exige aucune condition de divisibilité ?

#### Solution

Une rangée de $p$ vignettes de largeur $w$ occupe $pw$ colonnes. La grille contient de même $ph$ lignes de pixels. Comme les deux dimensions de la vignette sont multipliées par le même facteur, on conserve le rapport largeur sur hauteur, supposé commun à la source et à la mosaïque.

```python
def initMosaïque(source, w, h, p):
    return procheVoisin(source, p * w, p * h)
```

`procheVoisin` convient aussi bien à un agrandissement qu’à une réduction. Il renvoie une nouvelle image de forme **`(p * h, p * w)`**. On pourra donc écrire dans cette image sans altérer la source.

> [!PIEGE]
> Les fonctions de redimensionnement reçoivent la largeur avant la hauteur. En revanche, quand on lit `h, w = vignettes[0].shape`, la première variable reçoit la hauteur.

### Q27

> [!INDICATION]
> Tester mentalement la différence des intensités 0 et 255 dans chacun des deux sens. La distance obtenue doit être symétrique.

> [!INDICATION]
> Examiner séparément le type du résultat d’une soustraction et celui de l’accumulateur qui reçoit les valeurs absolues.

#### Solution

Les intensités étant comprises entre 0 et 255, une différence peut varier de $-255$ à $255$. Elle doit donc pouvoir être négative. Dans le modèle de Q3, le calcul sur octets de zéro moins 255 donnerait 1. Prendre ensuite la valeur absolue laisserait cette erreur intacte.

On convertit **les deux intensités avant de les soustraire**. `a.flat` et `b.flat` parcourent les pixels dans le même ordre, et `zip` les associe deux à deux.

```python
def L1(a, b):
    distance = 0
    for x, y in zip(a.flat, b.flat):
        distance += abs(int(x) - int(y))
    return distance
```

La variable `distance` est initialisée par un entier Python. Chaque terme ajouté est aussi un entier Python, si bien que la somme ne subit aucune limitation à 8 bits. Le parcours de $n$ couples coûte $\Theta(n)$ et la fonction utilise une mémoire auxiliaire constante.

**Contrôle.** Pour un pavé tout noir et une vignette toute blanche, chaque terme vaut 255. La distance maximale est donc

$$
L_{1,\max}=255n
$$

Avec les dimensions de Q7, elle atteint **47 812 500**.

### Q28

> [!INDICATION]
> Identifier les deux informations dont on a besoin après avoir examiné les premières vignettes. L’une doit permettre la comparaison suivante et l’autre fournir la réponse finale.

#### Solution

**Rappel de cours.** Pour trouver l’indice d’un minimum, on peut conserver l’indice du meilleur élément déjà rencontré et sa valeur. L’initialisation par le premier élément évite d’inventer une borne sur les distances.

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

**Invariant.** Après traitement des indices de 0 à $k$, `minimum` est la plus petite distance rencontrée et `meilleur` le premier indice qui la réalise. La propriété est vraie pour l’indice zéro. Une distance strictement plus petite remplace simultanément les deux informations. Une valeur supérieure ou égale les laisse correctes.

À la sortie, le minimum porte sur toute la liste. On ne fait que lire ses éléments. Par exemple, avec des distances successives de 10, 22 et 10, la fonction renvoie **l’indice 0**. La troisième vignette convenait aussi.

> [!METHODE]
> Calculer chaque distance une seule fois. Garder la valeur courante du minimum évite de recalculer la distance au meilleur candidat à chaque comparaison.

## IV.B – Méthode sans restriction du choix des vignettes

### Q29

> [!INDICATION]
> Faire un croquis distinguant les indices de grille et les indices de pixels. Trouver l’origine en pixels de la case de grille `(i, j)`.

> [!INDICATION]
> Quelle propriété des tranches NumPy permet de remplir la mosaïque sans construire une deuxième grande image ?

#### Solution

On lit les dimensions $h$ et $w$ sur la première vignette. Avant la case `(i, j)`, on compte $i$ rangées au-dessus et $j$ colonnes à gauche. L’origine de son rectangle de pixels est donc donnée par

$$
I=ih
$$

$$
J=jw
$$

On initialise la mosaïque avec l’image source redimensionnée. Chaque rectangle peut être lu, comparé aux vignettes puis recouvert dès que le choix est fait.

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

**Pourquoi peut-on écraser le pavé ?** Les intervalles de lignes de deux rangées distinctes sont disjoints. À l’intérieur d’une même rangée, les intervalles de colonnes sont disjoints. Au début de chaque tour, tous les pavés déjà traités contiennent leur vignette, tandis que les suivants contiennent toujours l’image source redimensionnée. La nouvelle affectation préserve cette propriété.

Par exemple, avec des vignettes de hauteur 1 et de largeur 2, la case de grille `(1, 1)` occupe la tranche `mosaïque[1:2, 2:4]`. La tranche `1:2` conserve l’axe des lignes et donne au pavé la forme `(1, 2)` attendue.

> [!PIEGE]
> L’instruction `pavé = vignettes[k]` changerait seulement l’objet désigné par le nom local `pavé`. L’affectation à `pavé[:, :]` écrit les valeurs dans la vue, donc dans la mosaïque.

### Q30

> [!INDICATION]
> Décompter séparément les pixels de l’initialisation, ceux parcourus pour comparer un pavé à toute la banque et ceux recopiés une fois la décision prise.

#### Solution

Posons $n=hw$ et $r=p^2$. La mosaïque compte $rn$ pixels. Une distance $L_1$ demande un parcours complet des $n$ couples de pixels.

| Opération | Nombre d’exécutions | Coût unitaire |
|---|---|---|
| Initialisation au plus proche voisin | 1 | $\Theta(rn)$ |
| Extraction d’une vue | $r$ | $\Theta(1)$ |
| Calcul d’une distance | $rq$ | $\Theta(n)$ |
| Copie d’une vignette | $r$ | $\Theta(n)$ |

Le suivi du minimum ajoute un coût constant par distance. On additionne les contributions de toutes les lignes.

$$
T=\Theta(rn+r+rqn+rn)
$$

Pour une banque non vide et des dimensions positives, chaque terme est au plus de l’ordre de $rqn$. Les calculs de distances atteignent déjà cet ordre à eux seuls. Le coût est donc

$$
\boxed{T(n,r,q)=\Theta(rqn)}
$$

> [!METHODE]
> Vérifier la formule dans un cas limite. Avec une seule vignette disponible, chaque pavé entraîne un calcul de distance et une copie. On retrouve bien un coût proportionnel au nombre total de pixels de la mosaïque.

## IV.C – Améliorations

### Q31

> [!INDICATION]
> Chercher une borne sur le nombre de vignettes différentes visibles dans la grille. Distinguer les placements avant et après la première réutilisation.

> [!INDICATION]
> Pour une vignette déjà vue plusieurs fois, quelle apparition risque de gêner le plus le placement en cours ? Prévoir le cas où toutes les vignettes ont déjà été placées à proximité.

#### Solution

On identifie chaque vignette par son indice dans la banque, supposée sans doublons. Le parcours se fait de gauche à droite puis de haut en bas. À chaque indice $k$, on associe une liste $P_k$ des cases de grille qui ont reçu cette vignette.

**Obtenir le plus de vignettes différentes possible.** La mosaïque possède $r$ places et la banque $q$ entrées. Le nombre de vignettes distinctes ne peut dépasser $\min(q,r)$. Tant qu’une liste de positions est vide, on réserve le choix aux vignettes encore inutilisées. Parmi elles, on prend celle dont le contenu est le plus proche du pavé au sens de $L_1$.

À chaque étape de cette première phase, le nombre de vignettes différentes augmente d’une unité. Si la grille se remplit en premier, chaque place porte une vignette différente. Si la banque est épuisée en premier, toutes ses vignettes figurent déjà sur la grille. **La borne est atteinte dans les deux cas.**

**Espacer les réutilisations.** On fixe une distance souhaitée $d$ en pas de grille. Une différence d’une ligne ou d’une colonne compte pour un pas, indépendamment de la taille en pixels du pavé. Pour chaque vignette déjà utilisée, on considère le carré de la distance euclidienne de la nouvelle case $(i,j)$ à sa plus proche apparition.

$$
D_k=\min_{(u,v)\in P_k}\big((i-u)^2+(j-v)^2\big)
$$

Toutes les listes sont à présent non vides. On plafonne la quantité précédente au carré de la distance souhaitée.

$$
E_k=\min(d^2,D_k)
$$

On conserve les indices qui maximisent $E_k$. Ce plafonnement répond à deux situations.

- Si au moins une vignette respecte la distance souhaitée, toutes celles qui la respectent obtiennent le même score maximal. On les départage par la plus petite distance $L_1$ au pavé.
- Si aucune ne la respecte, on privilégie la vignette dont l’apparition la plus proche est la plus éloignée possible. On départage encore les ex æquo par $L_1$.

**Exemple de seuil.** Pour $d=2$, les cases qui touchent le pavé par un côté sont à distance 1, celles qui le touchent par un coin à distance $\sqrt{2}$. Les huit voisines sont donc à éviter. Seules quatre d’entre elles au plus sont déjà remplies lors du parcours, les trois du dessus et celle de gauche. Avec au moins cinq vignettes, il y en a toujours une absente de ces quatre cases. Le seuil est alors garanti pour toute la construction.

Ce choix favorise la diversité même si une vignette inédite est peu ressemblante. Il résout exactement la question du nombre de vignettes différentes. L’espacement et la ressemblance sont traités par des décisions locales, sans garantie d’optimum pour la grille entière.

> [!PIEGE]
> Ne mémoriser que la dernière apparition peut laisser passer une répétition juste au-dessous d’une ancienne occurrence. Une vignette utilisée aux deux extrémités d’une ligne est proche du début de la ligne suivante, même si sa dernière apparition en est éloignée.

### Q32

> [!INDICATION]
> Isoler le choix des indices admissibles dans une fonction. Examiner ce que doit renvoyer cette fonction lorsque la banque se réduit à une seule vignette.

> [!INDICATION]
> Réutiliser la recherche du minimum de Q28 sur une liste réduite. Prévoir comment retrouver l’indice de la banque à partir de l’indice obtenu dans cette liste.

#### Solution

On ajoute à `belleMosaïque` le paramètre entier strictement positif `d`, fixé par défaut à 2. On conserve les positions dans une liste de listes. L’entrée `positions[k]` contient des couples d’indices de grille `(u, v)`.

La fonction `candidats` reçoit cet historique et la case courante `(i, j)`. Elle renvoie les indices encore inutilisés, `neufs`, s’il en existe. Sinon elle initialise chaque score de `écarts` au plafond `d * d`. Pour chaque position mémorisée, `carré` est le carré de la distance à la case courante. Les minimums successifs donnent le score de Q31. On retient toutes les vignettes qui réalisent le maximum de ces scores.

```python
def candidats(positions, i, j, d):
    q = len(positions)
    neufs = [k for k in range(q) if not positions[k]]
    if neufs:
        return neufs

    écarts = [d * d] * q
    for k in range(q):
        for u, v in positions[k]:
            carré = (i - u)**2 + (j - v)**2
            écarts[k] = min(écarts[k], carré)
    maximum = max(écarts)
    return [k for k in range(q) if écarts[k] == maximum]


def belleMosaïque(source, vignettes, p, d=2):
    h, w = vignettes[0].shape
    mosaïque = initMosaïque(source, w, h, p)
    positions = [[] for _ in vignettes]
    for i in range(p):
        I = i * h
        for j in range(p):
            J = j * w
            pavé = mosaïque[I:I+h, J:J+w]
            indices = candidats(positions, i, j, d)
            sélection = [vignettes[k] for k in indices]
            t = choixVignette(pavé, sélection)
            k = indices[t]
            pavé[:, :] = vignettes[k]
            positions[k].append((i, j))
    return mosaïque
```

**Passage d’une liste à l’autre.** `indices` contient les numéros admissibles dans la banque. `sélection` contient les vignettes correspondantes dans le même ordre, sans recopier leurs pixels. Si `indices` vaut `[2, 5, 8]` et que `choixVignette` renvoie `t` égal à 1, l’indice à mémoriser est `k` égal à 5. Le pavé est rempli et la position est ajoutée à la seule liste `positions[5]`.

**Vérification sur une plage uniforme.** Prenons une source noire de 3 × 3 pixels et quatre vignettes d’un seul pixel d’intensités respectives 0, 1, 2 et 3. Avec trois vignettes par côté et le seuil par défaut, la grille des indices obtenue est

$$
G=\begin{pmatrix}
0 & 1 & 2\\
3 & 0 & 3\\
1 & 2 & 1
\end{pmatrix}
$$

Les quatre premières positions utilisent les quatre indices. Au centre, les quatre vignettes sont déjà apparues à moins de deux pas. Les indices 0 et 2 sont en diagonale, les indices 1 et 3 touchent le centre par un côté. La règle de repli conserve 0 et 2, puis la comparaison au pavé noir retient 0. À droite du centre, l’indice 3 respecte le seuil et peut être réutilisé.

**Terminaison.** La liste des candidats n’est jamais vide. Même avec une seule vignette, le maximum d’une liste non vide de scores est atteint. Chaque tour remplit exactement une case.

**Coût.** L’historique contient à la fin $r$ couples répartis entre $q$ listes. Hors images, la mémoire supplémentaire est en $O(q+r)$.

Une recherche parcourt au plus $q$ listes et $r$ anciennes positions. Elle compare ensuite au plus $q$ vignettes de $n$ pixels au pavé courant. Le temps total est donc en $O(rqn+r^2)$.

> [!PIEGE]
> Écrire `[[]] * q` donnerait plusieurs références à une seule liste. Au premier ajout, toutes les vignettes sembleraient déjà utilisées. La compréhension `[[] for _ in vignettes]` crée bien une liste distincte par vignette.

## Bilan

Quatre contrôles permettent de relire l’essentiel d’une copie.

- **Vérifier les types avant les opérations** (Q3, Q4, Q12 et Q27). Un test sur le noir et le blanc révèle un débordement ou une erreur de signe. Le plus grand cumul peut demander davantage de bits que le résultat final.
- **Distinguer les pixels des frontières** (Q8 à Q18). Un bloc de pixels est délimité par quatre coins de la table de sommation. Une table de forme `(H + 1, W + 1)` permet de traiter les blocs de bord comme ceux de l’intérieur.
- **Compter les bonnes lignes en SQL** (Q19 à Q25). Identifier ce qu’une ligne représente avant la jointure, après la jointure et après le regroupement. Le test « Alice, Bernard et une troisième personne » permet de vérifier la condition d’exclusion.
- **Formuler ce que la boucle garantit** (Q28 à Q32). Le minimum est correct sur les entrées déjà lues, les pavés restants sont intacts et chaque historique donne toutes les apparitions d’un indice. Ces trois propriétés permettent de justifier les fonctions séparément.

Pour s’entraîner, on peut refaire la Q16 avec une réduction vers un unique pixel. Le calcul doit alors retrouver la moyenne de toute l’image à partir de la dernière case de la table et des trois zéros de bord. Pour la Q32, les cas d’une seule vignette, d’une banque plus grande que la grille et d’une zone uniforme éprouvent chacun une branche différente de la stratégie.
