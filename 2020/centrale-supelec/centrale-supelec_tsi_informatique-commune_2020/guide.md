# Centrale-Supélec TSI — Informatique commune 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |

## Présentation du sujet

Pour former une **photomosaïque**, on remplace chaque rectangle d’une photographie, appelé *pavé*, par une petite image de même taille, la *vignette*. De loin, on souhaite reconnaître la photographie. De près, l’intérêt de la mosaïque tient à la diversité des vignettes. Ces deux objectifs peuvent entrer en conflit sur une plage de couleur uniforme.

L’épreuve dure **3 heures**, calculatrice autorisée. Les 32 questions s’appuient sur Python, NumPy et SQL. On utilise les importations fournies, notamment `import math, numpy as np`, et des dimensions strictement positives.

| Partie | Travail à réaliser | Temps indicatif |
|---|---|---:|
| I, Q1 à Q6 | Coder un pixel et convertir une image en niveaux de gris | 20 min |
| II, Q7 à Q18 | Comparer trois façons de redimensionner une image | 55 min |
| III, Q19 à Q25 | Sélectionner les photographies et faire évoluer le schéma relationnel | 35 min |
| IV, Q26 à Q32 | Construire la mosaïque et répartir les répétitions | 60 min |

Garder 10 minutes pour relire indices et types. Q1, Q5, Q7 et Q12 sont courtes. En cas de difficulté sur les tranches en Q16, passer au SQL, indépendant. Réserver environ 30 minutes à la conception et à la programmation de la stratégie en Q31 et Q32.

## Partie I — Pixels et images

On passe des trois intensités d’un pixel à un tableau à deux dimensions. **Rappel de cours.** Un entier non signé sur $b$ bits prend ses valeurs de 0 à $2^b-1$. Le type des opérandes intervient dès la première opération arithmétique.

## I.A — Pixels

### Q1
> [!INDICATION]
> Compter les configurations d’un octet, puis se demander combien de choix sont encore possibles pour le vert et le bleu une fois le rouge fixé.

#### Solution

Chaque composante admet $2^8$ valeurs. Les trois choix sont indépendants, donc le nombre de couleurs est

$$C=(2^8)^3$$

$$\boxed{C=16\,777\,216}$$

On retrouve ce total en comptant les mots de 24 bits formés des trois octets.

### Q2
> [!INDICATION]
> Partir du noir et augmenter de la même façon les trois intensités. Vérifier la forme et le type du vecteur demandé.

#### Solution

En synthèse additive, le blanc s’obtient en portant les trois composantes à leur maximum.

```python
blanc = np.array([255, 255, 255], dtype=np.uint8)
```

> [!PIEGE]
> `np.array([[255, 255, 255]])` crée un tableau à deux dimensions. Le type `pixel` demande une seule dimension de longueur 3 et le type explicite `np.uint8`.

### Q3
> [!INDICATION]
> Distinguer ce qui se passe à la construction des deux scalaires de ce qui se passe lors de chaque opération.

> [!INDICATION]
> Pour un résultat entier hors intervalle, chercher le reste dans la division euclidienne par la taille du domaine. Traiter séparément les deux divisions.

#### Solution

Dans le modèle de l’énoncé, les résultats entiers sur huit bits non signés se réduisent modulo 256. La conversion de 280 donne 24. La somme avant réduction vaut 264 et la différence vaut $-216$.

| Expression | Valeur | Type |
|---|---:|---|
| `a` | `24` | `np.uint8` |
| `b` | `240` | `np.uint8` |
| `a + b` | `8` | `np.uint8` |
| `a - b` | `40` | `np.uint8` |
| `a // b` | `0` | `np.uint8` |
| `a / b` | `0.1` | `np.float64` |

La division entière prend la partie entière du quotient positif. La division `/` conserve sa partie fractionnaire. Si NumPy refuse la conversion directe de 280, `np.uint8(280 % 256)` reproduit la convention de l’épreuve.

Pour ramener $-216$ dans le domaine, on ajoute 256. Pour 264, on retranche 256. Les divisions utilisent ensuite 24 comme numérateur.

> [!METHODE]
> Inscrire au brouillon la valeur effectivement stockée. Élargir le type après un débordement ne rétablit pas l’information perdue.

### Q4
> [!INDICATION]
> Repérer dans l’énoncé une fonction qui calcule la moyenne sans former au préalable une somme de trois octets. À quel moment faut-il arrondir ?

#### Solution

```python
def gris(p):
    return np.uint8(round(np.mean(p)))
```

`np.mean` calcule la moyenne en flottant pour ces données entières. L’arrondi est compris entre 0 et 255, donc la conversion finale est exacte.

Le blanc, dont la somme vaut 765, permet de vérifier l’absence de débordement. Le pixel `[0, 1, 1]` permet de contrôler l’arrondi, car la moyenne de deux tiers doit donner 1.

## I.B — Images

### Q5
> [!INDICATION]
> Se servir de l’exemple `img1[1, 5]` de la figure 2 pour retrouver l’ordre des coordonnées. Identifier ensuite ce qui reste lorsqu’on fixe les deux premiers indices de `source`.

#### Solution

`source.shape` indique 3 000 lignes, 4 000 colonnes et trois composantes par pixel. L’image mesure **4 000 × 3 000 pixels**, soit 12 millions de pixels. Le pixel du coin supérieur gauche, `source[0, 0]`, a pour intensités **144 en rouge, 191 en vert et 221 en bleu**, chacune codée sur un octet.

Ainsi `img1[1, 5]` vaut 170 sur la deuxième ligne, en sixième colonne. Dans `source`, l’indice supplémentaire de `source[0, 0, 2]` isole le bleu du premier pixel.

### Q6
> [!INDICATION]
> Pour un pixel fixé, quel indice faut-il faire varier pour retrouver ses trois intensités ?

> [!INDICATION]
> L’annexe permet de prendre une moyenne suivant un seul axe. Suivre la forme et le type du tableau à chaque étape.

#### Solution

```python
def conversion(a):
    return np.uint8(a.mean(2).round())
```

La moyenne suivant l’axe 2 applique le calcul de Q4 à chaque triplet. Les deux axes spatiaux sont conservés et le résultat est un tableau d’octets.

| Étape | Forme sur la photographie du sujet | Type des éléments |
|---|---|---|
| `a` | `(3000, 4000, 3)` | `np.uint8` |
| `a.mean(2)` | `(3000, 4000)` | `np.float64` |
| `a.mean(2).round()` | `(3000, 4000)` | `np.float64` |
| Résultat | `(3000, 4000)` | `np.uint8` |

Le premier pixel converti vaut **185**, entier le plus proche de $556/3$. Un appel à `a.mean()` sans argument ne donnerait qu’un nombre pour toute la photographie.

## Partie II — Redimensionnement d’images

La difficulté consiste à repérer quels pixels sont effectivement lus. **Rappel de cours.** Un coût en $\Theta(m)$ croît comme $m$ à des facteurs constants près. Une opération sur un tableau peut parcourir tous ses éléments, même si elle tient en une seule instruction Python.

On note $N=HW$ le nombre de pixels de l’image initiale et $n=hw$ celui de l’image obtenue.

## II.A — Le contexte

### Q7
> [!INDICATION]
> Convertir la largeur imprimée dans l’unité de la résolution. Compter combien de vignettes se partagent une ligne de l’image.

> [!INDICATION]
> Le rapport donné est la largeur divisée par la hauteur. Quelle dimension doit être la plus petite ?

#### Solution

Pour une largeur imprimée $L$ en millimètres et une résolution $\rho$ en pixels par millimètre, la largeur d’une vignette est

$$w=\frac{\rho L}{40}$$

Avec 2 000 mm et 10 pixels par millimètre, on obtient **500 pixels**. Le rapport largeur sur hauteur impose

$$h=\frac{3w}{4}$$

La vignette mesure donc **500 × 375 pixels**. En multipliant les deux dimensions par 40, la photomosaïque mesure **20 000 × 15 000 pixels**, soit **300 millions de pixels**.

> [!METHODE]
> Contrôler le calcul sur les longueurs physiques. Chaque vignette occupe 50 mm en largeur et 37,5 mm en hauteur. Quarante lignes de vignettes donnent donc une hauteur de 1,5 m, cohérente avec la largeur de 2 m.

## II.B — Algorithme d’interpolation au plus proche voisin

### Q8
> [!INDICATION]
> Parcourir les coordonnées de l’image à produire. Pour chacune, chercher dans quel pixel de l’image initiale lire l’intensité.

> [!INDICATION]
> Dans la formule du sujet, la partie entière porte sur le quotient du produit. L’ordre des opérations est important quand on agrandit.

#### Solution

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

Les divisions entières donnent les parties entières demandées. Le dernier indice de ligne calculé est strictement inférieur à $H$ puisque $i<h$. De même, l’indice de colonne reste strictement inférieur à $W$.

Sur une ligne de trois pixels élargie à cinq pixels, les indices à lire sont successivement 0, 0, 1, 1 et 2. Les répétitions assurent que la sortie est remplie intégralement.

> [!PIEGE]
> Dans cet exemple, calculer d’abord `W // w` donnerait zéro. Multiplier ensuite par `j` ramènerait tous les pixels à la première colonne.

### Q9
> [!INDICATION]
> Distinguer le nombre d’éléments de `A` du nombre d’affectations faites dans `a`.

#### Solution

Chaque pixel de sortie demande un nombre borné d’opérations. Les deux boucles effectuent $hw$ affectations, d’où un **temps en $\Theta(n)$**.

À taille de sortie fixée, agrandir le tableau initial déjà en mémoire n’augmente donc pas le nombre de lectures.

## II.C — Algorithme de réduction par moyenne locale

### Q10
> [!INDICATION]
> Fixer `I` et `J` à zéro, puis les avancer d’un pas. Quelles lignes et quelles colonnes entrent dans chaque moyenne ?

#### Solution

Les pas `ph = H // h` et `pw = W // w` sont les dimensions d’un bloc de l’image initiale. Les boucles parcourent les coins supérieurs gauches de ces blocs rectangulaires, disjoints et couvrant toute l’image par divisibilité. Chaque pixel de sortie contient **la moyenne arrondie des intensités de son bloc**.

**Exemple suivi.** Réduisons `img1` de $6\times4$ à $3\times2$. Le premier bloc a deux lignes et deux colonnes. Sa somme vaut $85+0+119+102$, soit 306. La moyenne est 76,5. L’arrondi au pair donne 76. En procédant de même sur les cinq blocs restants, on obtient

$$a=\begin{pmatrix}76&130&122\\202&153&123\end{pmatrix}$$

### Q11
> [!INDICATION]
> Multiplier le nombre d’appels à `np.mean` par le nombre d’éléments parcourus lors d’un appel.

#### Solution

Il y a $n$ blocs, chacun de $N/n$ pixels. Le calcul de `np.mean` parcourt tout le bloc. Au total, chaque pixel initial est lu une fois, d’où un **temps en $\Theta(N)$**.

> [!METHODE]
> La tranche se construit sans copie. C’est `np.mean` qui lit les valeurs, ici quatre pixels par bloc et six blocs pour les 24 pixels de `img1`.

## II.D — Optimisation de la réduction par moyenne locale

### Q12
> [!INDICATION]
> Choisir une image qui maximise tous les termes de la somme. Comparer la dernière case de sa table au plus grand entier représentable.

#### Solution

Le plus grand élément possible est la somme de tous les pixels d’une image blanche.

$$S_{\max}=255N$$

Pour 50 millions de pixels, cette somme vaut **12 750 000 000**. Un entier non signé de 32 bits est limité à $2^{32}-1$, soit 4 294 967 295. **`np.uint32` ne suffit donc pas.** On utilise `np.uint64` pour les tailles considérées.

Le seuil exact pour garantir le stockage quelle que soit l’image est

$$N_{\max}=\left\lfloor\frac{2^{32}-1}{255}\right\rfloor$$

Il vaut 16 843 009 pixels. Une photographie plus grande peut tenir si elle est sombre, mais cette propriété ne peut être présumée.

### Q13
> [!INDICATION]
> Dessiner le rectangle correspondant à `S[i+1, j+1]` et isoler sa dernière ligne. Quelle partie du rectangle est déjà disponible ?

> [!INDICATION]
> En avançant d’une colonne, mettre à jour une somme partielle de ligne avec un seul pixel. Réinitialiser cette variable au bon endroit.

#### Solution

On initialise la première ligne et la première colonne à zéro. Après lecture de `A[i, j]`, `ligne` contient la somme de la ligne $i$ jusqu’à la colonne $j$ incluse. On y ajoute la somme du rectangle de même largeur situé au-dessus.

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

Les deux zones sont disjointes et leur réunion est le rectangle définissant $S(i+1,j+1)$. L’initialisation et le parcours à coût constant par case donnent un **temps en $\Theta(N)$**.

Dans `img1`, les deux premiers pixels de la deuxième ligne totalisent 221. Juste au-dessus, `S[1, 2]` vaut 85. On trouve bien 306 dans `S[2, 2]`, comme en Q10.

> [!PIEGE]
> Recalculer `A[:i+1, :j+1].sum()` pour chaque case relit les mêmes pixels. En multipliant la somme des largeurs par celle des hauteurs, on obtiendrait un coût en $\Theta(H^2W^2)$.

### Q14
> [!INDICATION]
> Interpréter les deux parenthèses de la ligne 8 comme des sommes sur deux bandes de même largeur. Quelle bande faut-il enlever de l’autre ?

#### Solution

On utilise les quotients entiers $p_h=H/h$ et $p_w=W/w$. Pour le bloc de coin $(I,J)$, posons

$$F(l)=S(l,J+p_w)-S(l,J)$$

Cette différence somme les $p_w$ colonnes du bloc dans les $l$ premières lignes. La ligne 8 calcule donc la somme du seul bloc par

$$X=F(I+p_h)-F(I)$$

Les différences sont non négatives dans cet ordre. Le pixel produit est **l’arrondi de $X/(p_h p_w)$**, comme pour `moyenneLocale`.

**Vérification sur le bloc central de la dernière rangée.** Prenons les lignes 2 et 3, colonnes 2 et 3 de `img1`. On lit ces quatre cases de la table.

| $l$ | $S(l,2)$ | $S(l,4)$ | $F(l)$ |
|---|---:|---:|---:|
| 2 | 306 | 828 | 522 |
| 4 | 1 114 | 2 249 | 1 135 |

La différence entre 1 135 et 522 donne 613. C’est bien la somme directe $90+112+225+186$. Le gris obtenu est 153. Le calcul fonctionne aussi à l’origine, grâce à la ligne et à la colonne de zéros de `S`.

### Q15
> [!INDICATION]
> Lire la liste des paramètres de la fonction avant de compter les opérations. Distinguer ce qui a déjà été calculé de ce que fait la boucle.

#### Solution

Avec `S` fournie, quatre consultations et un nombre constant d’opérations suffisent par bloc. Le temps est **$\Theta(n)$** pour la réduction seule. Construire d’abord `S` porte le coût d’une réduction isolée à $\Theta(N)$ puisque l’on réduit l’image.

Un bloc de cent pixels et un bloc d’un million de pixels demandent ainsi le même travail une fois la table établie.

### Q16
> [!INDICATION]
> Écrire la suite exacte des lignes sélectionnées par `0:H+1:ph`. Refaire le raisonnement sur les colonnes.

> [!INDICATION]
> Développer une case de `dc`, puis une case de `dl`. Comparer avec les deux parenthèses étudiées en Q14.

#### Solution

La tranche `sred` contient les valeurs de `S` aux intersections des frontières de blocs, bords externes compris. Elle a pour forme `(h + 1, w + 1)`. On a

$$\mathrm{sred}[i,j]=S(i p_h,j p_w)$$

Les différences de colonnes, puis de lignes, donnent successivement

$$\mathrm{dc}[i,j]=\mathrm{sred}[i,j+1]-\mathrm{sred}[i,j]$$

$$\mathrm{dl}[i,j]=\mathrm{dc}[i+1,j]-\mathrm{dc}[i,j]$$

Pour $J=j p_w$, la première différence vaut $F(i p_h)$ au sens de Q14. La seconde est donc exactement la somme $X$ du bloc de coin $(i p_h,j p_w)$. La division par l’aire du bloc, l’arrondi à l’entier le plus proche et la conversion en octets donnent **la même image dans les deux versions**, y compris aux demi-entiers où les deux arrondis choisissent l’entier pair.

**Contrôle des indices.** Pour la réduction de `img1` déjà étudiée, on prélève les lignes 0, 2, 4 et les colonnes 0, 2, 4, 6. On peut refaire toutes les soustractions à la main.

$$\mathrm{sred}=\begin{pmatrix}0&0&0&0\\0&306&828&1314\\0&1114&2249&3228\end{pmatrix}$$

$$\mathrm{dc}=\begin{pmatrix}0&0&0\\306&522&486\\1114&1135&979\end{pmatrix}$$

$$\mathrm{dl}=\begin{pmatrix}306&522&486\\808&613&493\end{pmatrix}$$

On retrouve 613 sur la dernière ligne, au centre. Après division par quatre et arrondi, la première ligne de l’image redevient 76, 130, 122.

> [!PIEGE]
> La borne de fin d’une tranche Python est exclue. S’arrêter à `H` au lieu de `H+1` omettrait la frontière inférieure, nécessaire au calcul de la dernière rangée de blocs.

### Q17
> [!INDICATION]
> Dresser la liste des tableaux encore présents au moment du retour. Distinguer une tranche qui partage les données et une soustraction qui produit de nouvelles valeurs.

> [!INDICATION]
> Séparer le nombre d’opérations élémentaires du temps nécessaire pour les exécuter dans une boucle Python ou dans une fonction NumPy.

#### Solution

`sred` est une vue sur `S`. Les soustractions créent `dc` de forme `(h + 1, w)` et `dl` de forme `(h, w)`. La division et l’arrondi créent aussi des tableaux de taille $n$.

| Coût, avec `S` fournie | `réductionSommation1` | `réductionSommation2` |
|---|---|---|
| Temps | $\Theta(n)$ | $\Theta(n)$ |
| Mémoire auxiliaire hors résultat | $\Theta(1)$ | $\Theta(n)$ |
| Mémoire supplémentaire avec résultat | $\Theta(n)$ | $\Theta(n)$ |

En comptant aussi `A` et `S`, la mémoire totale est en $\Theta(N)$ dans les deux cas. La seconde version **confie les boucles à NumPy**, ce qui réduit en pratique le coût d’interprétation des opérations pixel par pixel.

Pour mesurer la mémoire au plus fort du calcul, compter les tableaux qui coexistent. Ainsi `dc` est encore présent quand `dl` est créé. Il a une ligne de plus que le résultat et stocke des sommes sur 64 bits.

## II.E — Synthèse

### Q18
> [!INDICATION]
> Considérer un agrandissement, une réduction isolée et la préparation de plusieurs formats à partir du même original. Vérifier les conditions arithmétiques avant de comparer les coûts.

#### Solution

- **`procheVoisin`** convient à tout changement de dimensions, y compris un agrandissement et une réduction de rapport non entier. Son coût est en $\Theta(n)$. Il peut dupliquer des pixels ou perdre des détails fins en ne prélevant qu’un pixel par position.
- **`moyenneLocale`** convient à une réduction isolée de facteurs entiers. Elle exploite tous les pixels du bloc, ce qui atténue les variations fines et limite le repliement de spectre, au prix d’un lissage. Elle coûte $\Theta(N)$ sans table à conserver.
- **`réductionSommation`** donne les mêmes moyennes sous les mêmes hypothèses. Elle est intéressante si la table existe déjà ou si l’on réduit plusieurs fois la même image. Pour $k$ réductions de tailles $n_t$, le temps total avec précalcul vérifie

$$T_{\mathrm{table}}\in\Theta\left(N+\sum_t n_t\right)$$

Les $k$ appels à `moyenneLocale` coûtent de l’ordre de $kN$. Le gain éventuel exige une table supplémentaire de taille $\Theta(N)$.

**Exemple du damier noir et blanc.** En réduisant par blocs de deux sur deux, le plus proche voisin prélève toujours le même coin et peut rendre l’image entièrement noire. Les moyennes des blocs valent toutes 127,5 et donnent un gris uniforme après arrondi.

## Partie III — Sélection des images de la banque

Les colonnes se déduisent de la description des cinq tables sous la figure 4. **Rappel de cours.** Une clé primaire identifie une ligne. Une clé étrangère renvoie à une ligne d’une autre table. Une association comme `Present` relie plusieurs personnes à plusieurs photos au moyen de couples d’identifiants.

## III.A — Quelques requêtes

### Q19
> [!INDICATION]
> Transformer l’égalité de fractions en une égalité entre deux produits d’entiers.

#### Solution

Les dimensions sont positives. Le produit en croix teste le rapport exact sans division entière ni arrondi.

```sql
SELECT PH_id
FROM Photo
WHERE 3 * PH_larg = 4 * PH_haut;
```

> [!PIEGE]
> En division entière, 5 sur 4 et 4 sur 3 donnent tous deux 1. Le test sur les produits compare 15 à 16 pour la première image et la rejette.

### Q20
> [!INDICATION]
> Suivre le lien entre une photo et le photographe qui a déclenché la prise de vue. Déterminer si ce lien peut multiplier les lignes.

#### Solution

```sql
SELECT COUNT(*)
FROM Photo AS f
JOIN Personne AS a ON a.PE_id = f.PH_auteur
WHERE a.PE_prenom IN ('Alice', 'Bernard');
```

La clé primaire de `Personne` assure qu’une photographie ne figure qu’une fois dans la jointure avec son auteur. Les prénoms désignent ici les personnes visées. En cas d’homonymie, il faudrait connaître leurs identifiants, également en Q23.

Passer par `Present` risquerait de compter une photo de groupe plusieurs fois et d’omettre une photo de paysage, même prises par Alice.

### Q21
> [!INDICATION]
> La date et le texte du mot-clé se trouvent dans deux tables distinctes. Repérer dans le schéma la table qui les relie.

> [!INDICATION]
> Exprimer « avant 2006 » par une borne sur la date complète. Tester mentalement un cliché pris à minuit le premier jour de 2006.

#### Solution

```sql
SELECT DISTINCT f.PH_id, f.PH_date
FROM Photo AS f
JOIN Decrit AS d ON d.PH_id = f.PH_id
JOIN Motcle AS m ON m.MC_id = d.MC_id
WHERE f.PH_date < '2006-01-01'
  AND m.MC_texte = 'surf';
```

La borne exclut le 1er janvier 2006 dès minuit. `DISTINCT` évite de répéter un cliché si plusieurs identifiants de mot-clé portent le même texte.

> [!METHODE]
> Suivre un seul cliché. `Decrit` fournit les identifiants de ses mots-clés. La jointure avec `Motcle` donne ensuite leurs textes, que l’on peut enfin filtrer.

### Q22
> [!INDICATION]
> Un photographe peut figurer sur une image prise par un autre photographe. Quelles deux informations faut-il vérifier simultanément dans `Present` ?

#### Solution

```sql
SELECT a.PE_prenom, f.PH_id
FROM Photo AS f
JOIN Personne AS a ON a.PE_id = f.PH_auteur
JOIN Present AS pr ON pr.PH_id = f.PH_id
                  AND pr.PE_id = f.PH_auteur;
```

On exige la présence du couple **auteur et photographie correspondante** dans `Present`. La clé composée garantit une seule ligne pour ce couple.

Si Alice prend deux photos et ne figure que sur la première, une jointure sur le seul identifiant d’Alice pourrait aussi renvoyer la seconde.

### Q23
> [!INDICATION]
> Distinguer « Alice et Bernard sont sur la photo » et « personne d’autre ne s’y trouve ». Sur quelles lignes doit porter le comptage ?

> [!INDICATION]
> Construire des ensembles d’identifiants satisfaisant chacun une condition. Chercher dans l’annexe l’opération qui impose toutes les conditions à la fois.

#### Solution

```sql
SELECT f.*
FROM Photo AS f
WHERE f.PH_id IN (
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

Les deux premiers ensembles imposent les deux présences. Le troisième compte **toutes les personnes** de chaque cliché. La clé de `Present` exclut le double comptage d’une personne, donc l’intersection écarte toute présence supplémentaire.

**Rappel de cours.** `WHERE` filtre les lignes avant le regroupement. `HAVING` filtre les groupes constitués. Ici, le comptage par photographie a sa propre requête, indépendante des tests sur les prénoms.

| Personnes figurant sur la photographie | Les deux prénoms sont présents | Le groupe a deux lignes | Photo retenue |
|---|---|---|---|
| Alice et Bernard | Oui | Oui | Oui |
| Alice et Claire | Non | Oui | Non |
| Alice, Bernard et Claire | Oui | Non | Non |

> [!PIEGE]
> Filtrer d’abord sur les prénoms Alice et Bernard ferait disparaître Claire de la troisième ligne de l’exemple. Le comptage qui suivrait ne pourrait plus détecter sa présence.

## III.B — Internationalisation des mots-clés

### Q24
> [!INDICATION]
> Dessiner une photo liée à un mot-clé, puis imaginer qu’on ajoute une quatrième langue. Quel lien doit rester inchangé ?

> [!INDICATION]
> Pour chaque nouvelle table, choisir ce qui identifie une ligne. Vérifier qu’une recherche avec un texte et une langue désigne bien un seul concept.

#### Solution

On sépare le concept de ses traductions. Seules deux tables sont à décrire.

| Table | Colonnes | Contraintes |
|---|---|---|
| `Motcle` modifiée | `MC_id INTEGER` | Clé primaire `MC_id` |
| `Traduction` nouvelle | `MC_id INTEGER`, `langue VARCHAR(10)`, `MC_texte VARCHAR(30)` | Clé primaire `(MC_id, langue)`, clé étrangère `MC_id` vers `Motcle`, texte non nul, couple `(langue, MC_texte)` unique |

On retient un libellé par concept et par langue et des libellés non ambigus dans chaque langue. On renseigne les traductions pour toutes les langues proposées. `Decrit` reste liée au seul `MC_id`. Ainsi **« montagne » et « mountain » désignent le même identifiant** et donc le même ensemble de photos.

**Exemple de contenu de `Traduction`.** L’identifiant 7 est choisi ici pour illustrer un même concept.

| MC_id | langue | MC_texte |
|---:|---|---|
| 7 | fr | montagne |
| 7 | en | mountain |
| 7 | de | Berg |
| 7 | es | montaña |

Une seule ligne dans `Decrit` suffit par photo pour ce concept. L’unicité des libellés évite les ambiguïtés. La présence de toutes les traductions reste à contrôler lors de l’alimentation de la base.

### Q25
> [!INDICATION]
> Partir des deux valeurs connues, la langue et le texte. À quel identifiant donnent-elles accès et où cet identifiant est-il associé à des photos ?

#### Solution

```sql
SELECT d.PH_id
FROM Decrit AS d
JOIN Traduction AS t ON t.MC_id = d.MC_id
WHERE t.langue = 'en'
  AND t.MC_texte = 'mountain';
```

Seules les constantes `'en'` et `'mountain'` deviennent `'fr'` et `'montagne'` pour la recherche en français.

Dans l’exemple précédent, la recherche en anglais et celle en français retrouvent le concept 7. Les identifiants de photographies sont alors directement accessibles dans `Decrit`.

## Partie IV — Placement des vignettes

On prépare un tableau aux dimensions finales, puis on le remplit par rectangles. **Rappel de cours.** Une tranche NumPy ordinaire partage ses données avec le tableau d’origine. Pour construire une nouvelle image sans altérer la photographie de départ, on peut donc créer une seule copie redimensionnée et travailler dans ses tranches.

## IV.A — Préparatifs

### Q26
> [!INDICATION]
> Calculer la largeur d’une rangée de vignettes et la hauteur d’une colonne. Choisir une fonction de la partie II qui accepte aussi les agrandissements.

#### Solution

La grille compte $p$ vignettes en largeur et autant en hauteur. Sous l’hypothèse d’homothétie, le rapport $w/h$ coïncide avec celui de la source. Le plus proche voisin accepte tous les facteurs de redimensionnement.

```python
def initMosaïque(source, w, h, p):
    return procheVoisin(source, p * w, p * h)
```

Avec les données de Q7, la forme attendue est `(15000, 20000)`. La fonction reçoit la largeur avant la hauteur, tandis que le tableau donne les lignes en premier.

### Q27
> [!INDICATION]
> Essayer deux images d’un pixel, l’une noire et l’autre blanche. La distance doit rester la même lorsqu’on échange les images.

> [!INDICATION]
> Localiser la première opération qui peut produire une valeur négative. Vérifier également la capacité du type de l’accumulateur.

#### Solution

```python
def L1(a, b):
    h, w = a.shape
    total = 0
    for i in range(h):
        for j in range(w):
            total += abs(int(a[i, j]) - int(b[i, j]))
    return total
```

Les deux intensités sont converties en entiers Python **avant la soustraction**. Le signe de l’écart est conservé et l’accumulation peut atteindre $255hw$ sans débordement.

La différence de 0 et 255 devrait être $-255$. Sur huit bits non signés elle se réduit à 1, que la valeur absolue laisse inchangé. Même une somme finale calculée sur 64 bits ne pourrait retrouver la contribution attendue de 255.

> [!METHODE]
> Pour une distance, vérifier l’annulation sur deux images égales, la symétrie et le cas extrême. Deux vignettes de Q7, l’une noire et l’autre blanche, sont à distance $255\times500\times375$, soit 47 812 500.

### Q28
> [!INDICATION]
> Une recherche de minimum peut conserver un couple formé d’une valeur et de sa position. Comment l’initialiser avec une distance qui existe réellement ?

#### Solution

Pour la suite, la banque contient $q$ vignettes de mêmes dimensions, avec $q\ge 1$.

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

Après examen de l’indice $k$, `meilleur` est l’indice du premier minimum parmi les $k+1$ vignettes examinées. La comparaison stricte conserve le premier indice en cas d’égalité. **La liste reste inchangée.**

**Exemple avec deux minima égaux.**

| Indice examiné | Distance | `meilleur` | `minimum` |
|---:|---:|---:|---:|
| 0 | 12 | 0 | 12 |
| 1 | 5 | 1 | 5 |
| 2 | 5 | 1 | 5 |
| 3 | 8 | 1 | 5 |

Avec une seule entrée, la boucle est vide et l’initialisation suffit.

## IV.B — Méthode sans restriction du choix des vignettes

### Q29
> [!INDICATION]
> Passer des indices de grille aux coordonnées en pixels du coin supérieur gauche. Relire dans l’annexe l’effet d’une écriture dans une tranche.

> [!INDICATION]
> Avant de remplacer un pavé, vérifier que les comparaisons des étapes suivantes n’auront plus besoin des pixels de ce pavé.

#### Solution

```python
def construireMosaïque(source, vignettes, p):
    h, w = vignettes[0].shape
    mosaïque = initMosaïque(source, w, h, p)
    for i in range(p):
        for j in range(p):
            I, J = i * h, j * w
            pavé = mosaïque[I:I+h, J:J+w]
            k = choixVignette(pavé, vignettes)
            pavé[:, :] = vignettes[k]
    return mosaïque
```

La tranche `pavé` est une vue. L’affectation modifie la nouvelle image. Les pavés sont disjoints, donc chaque comparaison porte encore sur le contenu de la source redimensionnée.

**Une case de la grille.** Avec des vignettes de 3 colonnes et 2 lignes, le pavé de coordonnées $(1,2)$ commence à la ligne 2 et à la colonne 6. Il occupe la tranche `mosaïque[2:4, 6:9]`. Son dernier pixel est donc à la ligne 3 et à la colonne 8.

> [!PIEGE]
> `pavé = vignettes[k]` changerait seulement l’objet associé au nom local `pavé`. Les deux-points de `pavé[:, :] = vignettes[k]` font écrire les valeurs dans la zone du tableau de sortie.

### Q30
> [!INDICATION]
> Décomposer le temps en trois coûts. Combien de pixels faut-il préparer, combien de distances faut-il évaluer et combien d’intensités faut-il copier ?

#### Solution

Avec $r=p^2$ pavés de $n=hw$ pixels, l’initialisation coûte $\Theta(rn)$. Sur chaque pavé, on calcule $q$ distances en $\Theta(n)$ chacune, puis on copie $n$ intensités. La recherche sur la banque de $q$ vignettes coûte donc $\Theta(qn)$ par pavé. Comme la banque est non vide, le temps total vérifie

$$\boxed{T\in\Theta(rqn)}$$

Avec les dimensions de Q7, chaque candidat supplémentaire dans la banque impose de calculer 300 millions de différences de plus sur l’ensemble de la mosaïque.

## IV.C — Améliorations

### Q31
> [!INDICATION]
> Distinguer la diversité des vignettes, la distance spatiale entre leurs apparitions et la ressemblance avec la source. Définir une unité pour chacune de ces trois grandeurs.

> [!INDICATION]
> Si la banque est trop petite, chercher quelle taille de carré impose qu’une vignette y apparaisse deux fois. Cela donne une limite à ce que peut garantir une stratégie de répartition.

> [!INDICATION]
> Essayer de numéroter périodiquement les cases de chaque ligne en décalant le début de la ligne suivante. Sur un petit carré, vérifier à la fois l’absence de répétition proche et la présence de tous les numéros.

#### Solution

On identifie les vignettes par leurs indices dans la banque. On ne peut utiliser davantage de vignettes distinctes qu’il n’y a d’indices disponibles ou de places à remplir. On vise donc

$$\boxed{s=\min(q,p^2)}$$

On répartit les positions en $s$ groupes non vides et on affecte une vignette différente à chaque groupe. Pour mesurer l’espacement en nombre de pavés, on choisit la distance

$$D((i,j),(i',j'))=\max(|i-i'|,|j-j'|)$$

Posons $d=\lfloor\sqrt{s}\rfloor$. On décale le début de chaque ligne de $d$ groupes si $s\le d(d+1)$, de $d+1$ groupes sinon. En notant $a$ ce décalage, le numéro du groupe est

$$c(i,j)=(ai+j)\bmod s$$

**Tous les groupes sont représentés.** Si $s=d^2$, le carré supérieur gauche de côté $d$ contient les numéros de 0 à $s-1$. Sinon, $p\ge d+1$. Dans le carré supérieur gauche de côté $d+1$, la ligne $i$ couvre avant réduction les entiers de $ai$ à $ai+d$. Les intervalles se suivent sans trou puisque $a\le d+1$. Le dernier se termine à $ad+d$, qui vaut $d(d+1)$ si $a=d$, et $(d+1)^2-1$ sinon. On atteint ainsi au moins $s-1$.

**Deux apparitions d’une vignette sont espacées d’au moins $d$.** Pour deux cases distinctes à distance strictement inférieure à $d$, posons $\Delta i=i-i'$ et $\Delta j=j-j'$. Si les lignes diffèrent, $a\ge d$ et $|\Delta j|<d$ empêchent la compensation du décalage vertical. Sur une même ligne, les colonnes diffèrent. Dans les deux cas, $a\Delta i+\Delta j$ est non nul et vérifie

$$|a\Delta i+\Delta j|\le (a+1)(d-1)$$

Cette borne vaut $d^2-1$ si $a=d$, et $d(d+1)-2$ sinon. Dans les deux cas elle est strictement inférieure à $s$. Les deux cases ont donc des restes distincts.

Si $q<p^2$, alors $s=q$ et la grille contient un carré de côté $d+1$. Ce carré a davantage de cases que de vignettes disponibles. Deux de ses cases portent forcément la même vignette à distance au plus $d$. **L’espacement minimal obtenu est donc optimal pour la distance choisie.** Si $q\ge p^2$, toutes les positions ont des vignettes distinctes.

Par exemple, pour cinq vignettes sur une grille de côté quatre, le décalage est de deux groupes. La matrice des numéros est

$$C=\begin{pmatrix}0&1&2&3\\2&3&4&0\\4&0&1&2\\1&2&3&4\end{pmatrix}$$

Enfin, on traite les groupes par numéro croissant. Dans chaque groupe, on choisit parmi les indices encore libres celui qui minimise la somme des distances $L_1$ à ses pavés. Ce choix glouton favorise la ressemblance sans garantir le minimum global de cette somme.

Dans cet exemple, chaque carré de côté deux contient quatre numéros différents. Le groupe 0 apparaît notamment tout en haut à gauche et deux lignes plus bas, une colonne à droite. La distance entre ces deux cases vaut bien 2.

Le second choix du décalage devient utile avec huit vignettes et une grille de côté trois. Avec un décalage de deux, le plus grand entier rencontré avant réduction serait 6. Il manquerait le groupe 7. Avec un décalage de trois, on lit les entiers de 0 à 8 avant la réduction modulo 8.

> [!METHODE]
> Pour justifier une stratégie, préciser ce qu’elle garantit et exhiber un cas qui interdit de faire mieux. Le carré de côté $d+1$ joue ici ce second rôle. L’argument porte sur des rangées et des colonnes de pavés. Une distance physique en millimètres pondérerait différemment les deux directions si les pavés sont rectangulaires.

### Q32
> [!INDICATION]
> Séparer la construction des groupes et le choix des images. Quelle information peut-on stocker pour retrouver directement un pavé et le remplacer ?

> [!INDICATION]
> Adapter la recherche de minimum de Q28 à un ensemble de pavés. Utiliser une liste séparée pour mémoriser les indices encore disponibles.

#### Solution

`pas` est le décalage $a$ de Q31. À la position $(i,j)$, `I` et `J` désignent la ligne et la colonne du coin supérieur gauche du pavé. `groupes[c]` rassemble les vues des pavés du groupe `c`. `libres` contient les indices encore disponibles. `coût` mesure l’erreur totale du candidat `k` sur le groupe courant. `coût_min` et `retenu` mémorisent le meilleur coût rencontré et l’indice correspondant.

```python
def belleMosaïque(source, vignettes, p):
    h, w = vignettes[0].shape
    mosaïque = initMosaïque(source, w, h, p)
    q = len(vignettes)
    s = min(q, p * p)
    d = math.floor(math.sqrt(s))
    pas = d if s <= d * (d + 1) else d + 1

    groupes = [[] for _ in range(s)]
    for i in range(p):
        for j in range(p):
            I, J = i * h, j * w
            c = (pas * i + j) % s
            groupes[c].append(mosaïque[I:I+h, J:J+w])

    libres = list(range(q))
    for groupe in groupes:
        coût_min = None
        for k in libres:
            coût = 0
            for pavé in groupe:
                coût += L1(pavé, vignettes[k])
            if coût_min is None or coût < coût_min:
                coût_min = coût
                retenu = k
        libres.remove(retenu)
        for pavé in groupe:
            pavé[:, :] = vignettes[retenu]
    return mosaïque
```

Il y a au moins autant de vignettes que de groupes. Chaque choix est donc défini. Le retrait d’un indice réserve sa vignette au seul groupe traité. Les vues de groupes distincts étant disjointes, les écritures laissent intacts les pavés encore à comparer.

La compréhension crée une liste distincte par groupe. `coût_min` est réinitialisé à chaque groupe, tandis que `libres` se raccourcit tout au long de la construction.

> [!PIEGE]
> Avec `[[]] * s`, chaque groupe partagerait la même liste intérieure. Dès le premier ajout, toutes les listes sembleraient contenir le même pavé.

Avec une seule vignette, toutes les cases appartiennent au même groupe. Deux fichiers identiques d’indices différents comptent pour deux entrées. Pour viser une diversité visuelle, on peut éliminer ces doublons avant le placement.

## Bilan

**Quatre réflexes à retenir**

- **Calcul sur des images (Q3, Q4, Q27).** Chercher les extrêmes de chaque résultat intermédiaire. Convertir avant la première opération susceptible de déborder et arrondir avant la conversion finale en octets.
- **Sommes de rectangles (Q13 à Q18).** Dessiner les frontières entre les cases. Une ligne et une colonne de zéros rendent la formule valable jusqu’aux bords. Pour comparer les coûts, préciser si le précalcul sera réutilisé.
- **Requêtes (Q20 à Q25).** Dire à quoi correspond une ligne après chaque jointure. Pour exclure des présences supplémentaires, tester le résultat sur une photo de trois personnes. Pour traduire un mot-clé, conserver le même identifiant de concept.
- **Placement (Q29 à Q32).** Séparer la distance entre deux images de la distance entre deux emplacements. Le choix libre minimise l’erreur locale. La répartition en groupes garantit le nombre maximal d’indices distincts et, en cas de répétition, un espacement minimal optimal pour la distance retenue.

Pour reprendre l’épreuve sans aide, refaire de mémoire la table de sommation sur `img1`, retrouver les six moyennes de Q10, puis dessiner à la main les groupes de Q31 pour huit vignettes sur neuf pavés.
