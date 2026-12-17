# Centrale-Supélec MP-PC-PSI-TSI — Informatique commune 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Dans « Photomosaïque », chaque pavé de l’image source doit être remplacé par une petite photographie tirée d’une banque. L’épreuve dure trois heures, comporte 32 questions et autorise la calculatrice. Les seuls langages demandés sont Python et SQL. Les fonctions reprennent les imports du sujet, en particulier NumPy sous le nom `np`.

- **Q1 à Q6** examinent le codage RGB, le choix des types numériques et le parcours des axes de tableaux NumPy.
- **Q7 à Q18** comparent l’échantillonnage, la moyenne locale et les sommes préfixes. Les questions de complexité demandent de distinguer les tailles de l’entrée et de la sortie.
- **Q19 à Q25** mobilisent les jointures, les agrégations, les opérations ensemblistes et la conception d’un schéma relationnel.
- **Q26 à Q32** assemblent les opérations précédentes, puis introduisent un algorithme glouton pour varier les vignettes et espacer les répétitions.

Les questions de lecture de tableau et les premières requêtes SQL sont directement accessibles. On peut viser environ 20 minutes pour la partie I, 55 pour la partie II, 35 pour la partie III et 60 pour la partie IV, puis utiliser les 10 dernières minutes pour vérifier les indices, les types et les jointures. Pour les deux questions ouvertes, formuler d’abord une règle de placement et son comportement lorsque les contraintes se contredisent. Chercher chaque question avant de déplier son indication, puis reprendre le raisonnement avant de consulter la solution.

## Partie I — Pixels et images

**Rappel de cours.** Sur $b$ bits, un entier non signé dispose de $2^b$ valeurs, de zéro à $2^b-1$. Dans le modèle arithmétique du sujet sur huit bits, un résultat entier hors intervalle est réduit modulo 256. Dans un tableau image, la ligne précède la colonne. Pour une image couleur, un seul pixel est donc représenté par une séquence de trois composantes.

### I.A — Pixels

### Q1

> [!INDICATION]
> Compter d’abord les niveaux possibles pour une composante, puis examiner comment les trois choix se combinent.

#### Solution

Chaque canal possède $2^8$ niveaux et les trois canaux sont indépendants.

$$C=(2^8)^3$$

$$\boxed{C=16\,777\,216\ \text{couleurs}}$$

> [!METHODE]
> Quand plusieurs champs binaires sont indépendants, on multiplie leurs nombres de valeurs. On additionne les nombres de bits parce que les bits de chaque champ occupent des positions distinctes dans le mot complet.

### Q2

> [!INDICATION]
> En synthèse additive, partir du noir et faire varier simultanément l’intensité des trois canaux. Quel type doit avoir le tableau créé ?

#### Solution

Le blanc correspond à l’intensité maximale pour chacun des trois canaux.

```python
blanc = np.array([255, 255, 255], dtype=np.uint8)
```

> [!PIEGE]
> Un tableau de trois entiers créé sans `dtype` peut afficher les valeurs attendues tout en utilisant un codage différent du type `pixel` demandé.

### Q3

> [!INDICATION]
> Appliquer la convention sur huit bits dès la construction de `a`, puis lire chaque expression indépendamment.

> [!INDICATION]
> En cas de dépassement, prendre le reste modulo la capacité. Pour les deux quotients, distinguer quotient entier et quotient réel.

#### Solution

Selon la convention de l’énoncé, la conversion vers `np.uint8` et les opérations entières qui débordent se font modulo 256. La division `/` donne un flottant.

| Expression | Valeur |
| --- | ---: |
| `a` | 24 |
| `b` | 240 |
| `a+b` | 8 |
| `a-b` | 40 |
| `a//b` | 0 |
| `a/b` | 0,1 |

En effet, `a+b` réduit 264 modulo 256 et `a-b` réduit −216 modulo 256.

> [!PIEGE]
> L’interprétation du sujet correspond à la convention NumPy de l’époque. Des versions récentes rejettent la conversion directe `np.uint8(280)`. Pour reproduire le calcul avec une telle version, on peut écrire `np.uint8(280 % 256)`.

### Q4

> [!INDICATION]
> Élargir le type avant l’addition des trois niveaux.

> [!INDICATION]
> Pour arrondir sans flottants, écrire la somme sous la forme `3*q + r` et examiner les trois valeurs possibles de `r`.

#### Solution

On convertit les composantes en entiers Python avant l’addition. Si la somme des composantes vaut $s$, l’entier le plus proche de $s/3$ est $(s+1)\mathbin{//}3$, comme on le vérifie avec les trois restes possibles de $s$ modulo 3.

```python
def gris(p):
    somme = int(p[0]) + int(p[1]) + int(p[2])
    return np.uint8((somme + 1) // 3)
```

> [!METHODE]
> Le reste dans la division de la somme par 3 donne la partie décimale de la moyenne. Un tiers conduit à garder le quotient, deux tiers à l’augmenter d’une unité. Le retour en octet est sûr après l’arrondi, car une moyenne de niveaux entre 0 et 255 reste dans cet intervalle.

### I.B — Images

### Q5

> [!INDICATION]
> Associer chaque axe à sa signification et repérer le pixel désigné en partant de l’indice zéro.

#### Solution

Les axes de `source` correspondent aux **3 000 lignes**, aux **4 000 colonnes** et aux **trois canaux RGB**. L’image a donc une largeur de 4 000 pixels et une hauteur de 3 000 pixels. Le pixel supérieur gauche contient 144 en rouge, 191 en vert et 221 en bleu, codés sur des octets non signés.

> [!PIEGE]
> L’écriture d’une taille d’image place généralement la largeur en premier. La forme d’un tableau NumPy commence par le nombre de lignes, donc par la hauteur. Le dernier axe représente les composantes du pixel.

### Q6

> [!INDICATION]
> Les deux premiers axes décrivent le quadrillage. Quelle fonction permet déjà de traiter le dernier axe ?

#### Solution

On conserve les deux axes spatiaux et on remplace chaque triplet par son niveau de gris.

```python
def conversion(a):
    h, w, _ = a.shape
    resultat = np.empty((h, w), dtype=np.uint8)
    for i in range(h):
        for j in range(w):
            resultat[i, j] = gris(a[i, j])
    return resultat
```

> [!METHODE]
> L’invariant est que chaque case déjà visitée contient le niveau de gris du pixel de mêmes indices. La fonction `gris` concentre le calcul numérique et `conversion` se limite à organiser le parcours.

## Partie II — Redimensionnement d’images

**Rappel de cours.** La partie entière de $x$ est le plus grand entier inférieur ou égal à $x$. En Python, `//` appliqué à des entiers donne la partie entière du quotient. Les tranches NumPy ordinaires utilisent une borne de fin exclue. Dans une table de préfixes à deux dimensions, une case agrège un rectangle ancré à l’origine. La différence de préfixes permet de déplacer les bords de la zone sommée. Dans l’analyse de coût, on compte séparément le nombre de pixels d’origine $N$ et celui de la sortie $n$.

### II.A — Le contexte

### Q7

> [!INDICATION]
> Convertir les mètres en millimètres avant d’utiliser la résolution.

> [!INDICATION]
> Compter les vignettes sur une ligne, puis appliquer le ratio à une seule vignette.

#### Solution

Avec une largeur imprimée de $2\,000\ \mathrm{mm}$ et une densité de $10\ \mathrm{pixels/mm}$, la largeur $W_{\mathrm{m}}$ de la mosaïque s’obtient par multiplication.

$$W_{\mathrm{m}}=2\,000\times 10\ \mathrm{pixels}$$

Une vignette occupe un quarantième de cette largeur. Sa hauteur est égale aux trois quarts de sa largeur.

$$w=\frac{W_{\mathrm{m}}}{40}$$

$$h=\frac{3}{4}w$$

La hauteur de la mosaïque vaut $40h$. **Une vignette mesure 500 × 375 pixels et la mosaïque 20 000 × 15 000 pixels.**

> [!PIEGE]
> Le quotient 4:3 signifie quatre unités en largeur pour trois en hauteur. Multiplier la largeur par cette fraction inverserait les dimensions de la vignette.

### II.B — Algorithme d’interpolation au plus proche voisin

### Q8

> [!INDICATION]
> Construire le tableau dans l’ordre lignes, colonnes. Pour chaque axe, mettre à l’échelle l’indice de sortie avant de prendre sa partie entière.

#### Solution

Chaque indice de sortie donne un indice source par multiplication suivie d’une division entière.

```python
def procheVoisin(A, w, h):
    H, W = A.shape
    a = np.empty((h, w), dtype=np.uint8)
    for i in range(h):
        I = (i * H) // h
        for j in range(w):
            J = (j * W) // w
            a[i, j] = A[I, J]
    return a
```

Les indices calculés sont valides puisque $iH/h$ est dans $[0,H[$ et $jW/w$ dans $[0,W[$.

> [!METHODE]
> La multiplication avant la division entière permet de travailler exactement, y compris quand les dimensions ne sont pas multiples. Calculer `H // h` une fois puis le multiplier par `i` changerait la formule. Quand on agrandit, plusieurs indices de sortie peuvent légitimement pointer vers le même pixel source.

### Q9

> [!INDICATION]
> Compter les pixels effectivement parcourus et examiner le coût d’une affectation.

#### Solution

Chaque pixel de sortie demande un nombre constant d’opérations et une lecture dans `A`. Les boucles parcourent les $n$ pixels de sortie.

$$\boxed{T=\Theta(n)}$$

> [!METHODE]
> Une double boucle n’implique une complexité quadratique que si ses deux bornes sont de l’ordre du même paramètre. Ici le nombre de tours est le produit des deux dimensions cibles, indépendamment du nombre de pixels de l’entrée.

### II.C — Algorithme de réduction par moyenne locale

### Q10

> [!INDICATION]
> Lire les deux tranches de la ligne 7 pour comprendre le rôle des pas `ph` et `pw`. Repérer ensuite le pixel de sortie associé au coin du bloc.

#### Solution

Le code partitionne `A` en blocs disjoints de hauteur `ph = H // h` et de largeur `pw = W // w`. Les indices `I` et `J` parcourent les coins supérieurs gauches des blocs. Pour chaque bloc, on arrondit sa moyenne et on la range dans la case de sortie `[I // ph, J // pw]`.

> [!METHODE]
> Le coin supérieur gauche d’un bloc de sortie repéré par ses indices de ligne et de colonne s’obtient en multipliant ces indices par les pas. Le code parcourt les coins dans l’autre sens puis divise exactement pour retrouver les indices de sortie.

### Q11

> [!INDICATION]
> Le coût de `np.mean` dépend de la taille de son argument. Combien de fois chaque pixel source appartient-il à une tranche utilisée ?

#### Solution

Les $n$ moyennes portent chacune sur `ph * pw` pixels. Les blocs partitionnent `A`, donc le total des pixels lus est $N$. Le coût des boucles externes et des écritures est en $O(n)$ avec $n\le N$.

$$\boxed{T=\Theta(N)}$$

> [!PIEGE]
> La syntaxe compacte de `np.mean` masque un parcours de tous les coefficients de la tranche. La tranche NumPy est une vue, mais le calcul de sa moyenne lit chaque coefficient.

### II.D — Optimisation de la réduction par moyenne locale

### Q12

> [!INDICATION]
> Chercher un contenu d’image qui maximise chaque préfixe. Comparer la somme maximale au plus grand entier sans signe sur 32 bits.

#### Solution

Pour une image toute blanche, le dernier terme de la table atteint la somme maximale. Avec $N$ pixels, cette somme vaut $255N$.

$$S(H,W)=12\,750\,000\,000$$

Le plus grand entier codable sur 32 bits non signés est $2^{32}-1$, soit $4\,294\,967\,295$. **Le type `np.uint32` est insuffisant.**

> [!METHODE]
> Pour dimensionner un type numérique, tester le maximum possible à partir des bornes des entrées. Cette borne est atteinte ici lorsque chaque pixel vaut 255. Une estimation fondée sur une luminosité moyenne risque de sous-estimer la capacité nécessaire.

### Q13

> [!INDICATION]
> Identifier les préfixes qui sont vides.

> [!INDICATION]
> En parcourant la ligne courante, tenir à jour un cumul. Quelle case déjà calculée complète ce cumul pour former un rectangle partant de l’origine ?

#### Solution

On initialise la ligne et la colonne d’indice zéro à zéro. En parcourant une ligne $i$ de `A`, on maintient son cumul jusqu’à la colonne $j$. Le préfixe recherché est la somme de ce cumul et du préfixe de même largeur dans les $i$ premières lignes.

$$S(i+1,j+1)=S(i,j+1)+\sum_{k=0}^{j}A(i,k)$$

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

Le calcul en entier Python est exact. Le stockage en `np.uint64` convient dès que $255N\le 2^{64}-1$, ce qui couvre les tailles du sujet. Pour une image de dimensions positives, la table a $\Theta(N)$ cases et chaque pixel donne lieu à une mise à jour en temps constant. **Le coût temporel est $\Theta(N)$.**

> [!METHODE]
> La bordure ajoute une ligne et une colonne de zéros. Ainsi, le même calcul s’applique dès le coin supérieur gauche. En Q14, couper un bloc qui atteint le bas ou la droite de l’image reste possible puisque les indices $H$ et $W$ existent dans la table.

### Q14

> [!INDICATION]
> Dessiner mentalement les quatre préfixes de la ligne 8. Interpréter d’abord chaque différence de deux cases situées sur la même ligne de `S`.

#### Solution

Pour un bloc de coin $(I,J)$, la première différence de la ligne 8 somme la bande de colonnes du bloc sur les lignes d’indice inférieur à `I + ph`. La seconde somme les mêmes colonnes sur les lignes d’indice inférieur à `I`. Leur différence isole le bloc.

$$X=\sum_{i=I}^{I+\text{ph}-1}\sum_{j=J}^{J+\text{pw}-1}A(i,j)$$

Les deux sommes de bande sont ordonnées par inclusion, donc leur soustraction est non négative. On divise $X$ par le nombre de pixels du bloc et on arrondit au plus proche pour obtenir le pixel de sortie.

> [!METHODE]
> Un préfixe à deux dimensions est délimité par des bornes exclusives. On obtient d’abord une bande verticale avec une différence horizontale de préfixes. On retire ensuite la partie située au-dessus du bloc. Ce regroupement évite aussi une soustraction intermédiaire négative sur les entiers non signés.

### Q15

> [!INDICATION]
> Compter les accès à `S` pour un bloc et préciser si la table doit encore être construite.

#### Solution

Une fois `S` disponible, chaque case de sortie utilise quatre lectures dans la table et un nombre constant d’opérations.

$$\boxed{T=\Theta(n)}$$

> [!PIEGE]
> Le coût de l’algorithme complet, lorsque la table doit être construite pour cette exécution, ajoute le temps de Q13. Le coût demandé ici est celui de la fonction qui reçoit déjà la table.

### Q16

> [!INDICATION]
> Exprimer le coefficient `[i, j]` de `sred` dans les indices de `S`.

> [!INDICATION]
> Écrire les coefficients des deux différences successives de tranches, puis rapprocher les quatre coins obtenus de ceux de Q14.

#### Solution

L’échantillonnage de `S` retient les lignes et colonnes qui délimitent les blocs. Pour les indices $i$ et $j$ où les expressions correspondantes sont définies, on a successivement

$$\mathrm{sred}[i,j]=S(i\,\text{ph},j\,\text{pw})$$

$$\mathrm{dc}[i,j]=\mathrm{sred}[i,j+1]-\mathrm{sred}[i,j]$$

$$\mathrm{dl}[i,j]=\mathrm{dc}[i+1,j]-\mathrm{dc}[i,j]$$

En posant $I=i\,\text{ph}$ et $J=j\,\text{pw}$, la substitution donne

$$\mathrm{dl}[i,j]=(S(I+\text{ph},J+\text{pw})-S(I+\text{ph},J))-(S(I,J+\text{pw})-S(I,J))$$

C’est exactement la valeur `X` de la première version au pixel $(i,j)$. Les deux fonctions divisent par `ph * pw`, arrondissent à l’entier le plus proche avec choix de l’entier pair à mi-distance et stockent en `np.uint8`. **Leurs tableaux de sortie sont identiques.**

> [!METHODE]
> Compter les formes après chaque opération permet de contrôler les décalages. On passe d’un tableau de forme $(h+1,w+1)$ à une différence horizontale de forme $(h+1,w)$, puis à une différence verticale de forme $(h,w)$. Chaque différence de deux tranches aligne les cases de même indice relatif.

### Q17

> [!INDICATION]
> Distinguer les tranches simples, qui peuvent partager le stockage de leur tableau, des résultats d’opérations arithmétiques.

> [!INDICATION]
> Faire d’abord le décompte en supposant la table et le résultat hors mémoire auxiliaire. Comparer ensuite le lieu d’exécution des boucles.

#### Solution

La table `S` est supposée fournie. La tranche `sred` est une vue de `S`, et les tableaux intermédiaires `dc`, `dl` et `d` contiennent chacun $\Theta(n)$ éléments.

| Version | Temps | Mémoire auxiliaire hors entrées et résultat |
| --- | --- | --- |
| `réductionSommation1` | $\Theta(n)$ | $\Theta(1)$ |
| `réductionSommation2` | $\Theta(n)$ | $\Theta(n)$ |

Le résultat commun aux deux méthodes occupe $\Theta(n)$ cases. Le stockage de `S`, si on le compte, ajoute $\Theta(N)$ cases dans les deux cas. **La seconde version vectorise les calculs dans NumPy**, ce qui réduit le coût des boucles interprétées, au prix de tableaux temporaires.

> [!METHODE]
> Pour comparer deux implantations, préciser les structures communes avant de compter les tableaux supplémentaires. La vectorisation garde le même ordre de grandeur en temps, mais exécute le parcours dans les routines de NumPy. Les coûts d’allocation et la taille des données déterminent le gain observé.

### II.E — Synthèse

### Q18

> [!INDICATION]
> Pour chaque fonction, examiner les dimensions qu’elle accepte, les informations conservées par un pixel de sortie et le coût payé lors d’une nouvelle réduction.

#### Solution

- **`procheVoisin`** convient à l’agrandissement et au redimensionnement à des dimensions quelconques. Il est économique, mais peut faire disparaître des détails et produire du repliement en réduction, car il ne prélève qu’un pixel par échantillon.
- **`moyenneLocale`** convient à une réduction ponctuelle lorsque $h$ divise $H$ et $w$ divise $W$. Elle agrège les pixels de chaque bloc, ce qui atténue les détails fins, avec un parcours de l’image et peu de mémoire auxiliaire.
- **`réductionSommation`** calcule les mêmes moyennes dans les mêmes conditions de divisibilité. Elle est intéressante quand la table est déjà disponible ou réutilisée pour plusieurs réductions de la même image. Sa construction coûte $\Theta(N)$ en temps et en mémoire, puis chaque réduction coûte $\Theta(n)$ en temps.

> [!METHODE]
> Pour obtenir une petite image destinée à une prévisualisation rapide, un échantillonnage simple peut suffire. Si une zone contient des détails alternés entre clair et sombre, une moyenne de bloc représente mieux sa luminosité d’ensemble. Si l’on modifie plusieurs fois la résolution cible, on peut amortir le coût du précalcul.

## Partie III — Sélection des images de la banque

**Rappel de cours.** Une clé primaire identifie une ligne de façon unique. Une clé étrangère désigne une ligne d’une autre table. Une table d’association peut avoir une clé composée des deux identifiants qu’elle relie. `WHERE` filtre les lignes avant la formation des groupes, et `HAVING` filtre les groupes après l’agrégation. `INTERSECT` conserve les éléments communs à deux résultats compatibles.

### III.A — Quelques requêtes

### Q19

> [!INDICATION]
> Éviter de diviser les deux entiers pour comparer les ratios. Vérifier aussi que le dénominateur représente une hauteur valide.

#### Solution

On exprime l’égalité des rapports par un produit croisé sur des entiers.

```sql
SELECT PH_id
FROM Photo
WHERE PH_haut > 0
  AND 3 * CAST(PH_larg AS BIGINT) = 4 * CAST(PH_haut AS BIGINT)
```

> [!PIEGE]
> Selon le moteur SQL, diviser deux entiers peut donner un quotient entier. Le produit croisé conserve l’égalité exacte, et la conversion de type intervient avant la multiplication pour élargir sa plage.

### Q20

> [!INDICATION]
> Identifier la colonne qui renvoie à la personne ayant pris la photo. À quel moment faut-il appliquer l’agrégation ?

#### Solution

On joint chaque photo à son auteur par l’identifiant de la personne.

```sql
SELECT COUNT(*) AS nombre_photos
FROM Photo AS p
JOIN Personne AS a ON a.PE_id = p.PH_auteur
WHERE a.PE_prenom IN ('Alice', 'Bernard')
```

> [!METHODE]
> L’identifiant `PE_id` est une clé primaire. La jointure associe chaque photo à au plus une ligne d’auteur, ce qui permet de compter les lignes après le filtre avec `COUNT(*)`. Plusieurs personnes peuvent partager un prénom.

### Q21

> [!INDICATION]
> Partir de la photo et suivre la table d’association vers le mot-clé. Formuler séparément les conditions sur le libellé et sur l’année.

#### Solution

Le lien entre une photo et un mot-clé passe par `Decrit`. `DISTINCT` rend chaque photo une seule fois si plusieurs mots-clés ont le même libellé.

```sql
SELECT DISTINCT p.PH_id, p.PH_date
FROM Photo AS p
JOIN Decrit AS d ON d.PH_id = p.PH_id
JOIN Motcle AS m ON m.MC_id = d.MC_id
WHERE EXTRACT(YEAR FROM p.PH_date) < 2006
  AND m.MC_texte = 'surf'
```

> [!METHODE]
> Une clé sur le couple photo et mot-clé empêche la répétition d’une même association. Elle laisse possible que deux identifiants de mot-clé différents portent le même texte. Projeter sur le seul couple identifiant et date puis dédupliquer traite ce cas.

### Q22

> [!INDICATION]
> Exprimer « l’auteur est présent » comme une correspondance entre deux identifiants de personne portant sur la même photo.

#### Solution

Le couple formé par la photo et son auteur doit exister dans la table des présences.

```sql
SELECT a.PE_prenom, p.PH_id
FROM Photo AS p
JOIN Present AS r ON r.PH_id = p.PH_id
                  AND r.PE_id = p.PH_auteur
JOIN Personne AS a ON a.PE_id = p.PH_auteur
```

> [!PIEGE]
> Une jointure de `Present` sur l’identifiant de la photo seul associe à la photo tous ses modèles. Il faut aussi imposer l’identité entre la personne présente et l’auteur.

### Q23

> [!INDICATION]
> Traiter séparément « Alice est présente », « Bernard est présent » et le nombre total de personnes visibles.

> [!INDICATION]
> Si on filtre les prénoms avant de compter, que devient une troisième personne qui ne porte aucun des deux prénoms ?

#### Solution

On intersecte les identifiants des photos ayant exactement deux personnes présentes avec ceux des photos comportant une personne de chacun des deux prénoms. La clé de `Present` garantit qu’une ligne compte une personne présente distincte pour la photo.

```sql
SELECT PH_id
FROM Present
GROUP BY PH_id
HAVING COUNT(*) = 2

INTERSECT

SELECT r.PH_id
FROM Present AS r
JOIN Personne AS a ON a.PE_id = r.PE_id
WHERE a.PE_prenom = 'Alice'

INTERSECT

SELECT r.PH_id
FROM Present AS r
JOIN Personne AS a ON a.PE_id = r.PE_id
WHERE a.PE_prenom = 'Bernard'
```

Les critères portent sur les prénoms disponibles dans l’énoncé. En cas d’homonymie, les identifiants des deux personnes permettraient de désigner les mariés précisément.

> [!METHODE]
> Pour vérifier une exclusion, partir du groupe complet des présences. Ici les deux intersections imposent les prénoms, tandis que l’agrégation indépendante vérifie le nombre de lignes du groupe. Une photo avec deux personnes prénommées Alice et une personne prénommée Bernard échoue au test du nombre de présences.

### III.B — Internationalisation des mots-clés

### Q24

> [!INDICATION]
> Distinguer le sens auquel la photographie est associée et la chaîne de caractères qui nomme ce sens dans une langue.

> [!INDICATION]
> Choisir des clés permettant de retrouver le sens à partir des deux constantes de la future requête.

#### Solution

On retire `MC_texte` de `Motcle`. Sa clé `MC_id` identifie désormais le **concept commun à toutes ses traductions**. On ajoute une seule table.

| Nouvelle table | Colonnes et contraintes |
| --- | --- |
| `Traduction` | `MC_id`, clé étrangère vers `Motcle`. `langue`, code textuel de la langue. `libelle`, texte du mot dans cette langue. Les trois champs sont obligatoires. |
| Clé primaire | `(MC_id, langue)` |
| Unicité du vocabulaire | `(langue, libelle)` |

On enregistre un libellé par concept dans chaque langue proposée pour ce concept. L’unicité impose qu’un libellé dans une langue désigne un seul concept. Les traductions d’un concept pointent ainsi vers le même `MC_id` que celui utilisé par `Decrit`.

> [!METHODE]
> L’identifiant de concept stabilise l’association aux photos. Une nouvelle langue s’ajoute par des lignes de traduction. On distingue la clé primaire, qui organise les traductions d’un concept, et l’autre contrainte d’unicité, qui rend la résolution inverse déterministe à partir de la langue et du libellé.

### Q25

> [!INDICATION]
> Suivre le chemin depuis un libellé et sa langue jusqu’aux identifiants des photos. Garder ces deux critères dans le filtre.

#### Solution

```sql
SELECT d.PH_id
FROM Decrit AS d
JOIN Traduction AS t ON t.MC_id = d.MC_id
WHERE t.langue = 'en'
  AND t.libelle = 'mountain'
```

**Pour rechercher une traduction du même concept, seules les deux constantes du `WHERE` changent.**

> [!METHODE]
> Pour tester le cahier des charges, prendre deux traductions d’un même concept et suivre leurs jointures. Elles atteignent la même valeur de `MC_id`, donc les mêmes lignes de `Decrit`.

## Partie IV — Placement des vignettes

**Rappel de cours.** La distance $L_1$ additionne les écarts absolus des pixels correspondants. Géométriquement, on emploie ensuite une autre distance pour comparer des positions dans la grille de pavés. Un algorithme glouton fixe ses choix successifs à partir de l’état courant. Il faut identifier la propriété garantie par chaque décision et préciser la portée des garanties sur le résultat final.

### IV.A — Préparatifs

### Q26

> [!INDICATION]
> Compter les pixels occupés par `p` vignettes accolées dans chacune des deux directions. Chercher une fonction de la partie II utilisable sans condition de divisibilité.

#### Solution

La largeur cible vaut $pw$ et la hauteur vaut $ph$. Le plus proche voisin s’applique à ces dimensions, y compris quand elles ne divisent pas celles de la source.

```python
def initMosaïque(source, w, h, p):
    return procheVoisin(source, p * w, p * h)
```

> [!PIEGE]
> Respecter l’ordre `w, h` dans les paramètres de `procheVoisin`. Le tableau qu’elle rend est ensuite indexé selon l’ordre ligne, colonne.

### Q27

> [!INDICATION]
> Regarder ce qui arrive si on soustrait un niveau élevé d’un niveau faible en type non signé. Choisir aussi un type adapté à l’accumulation des écarts absolus.

#### Solution

La conversion en `int` précède la soustraction et le cumul se fait en entier Python.

```python
def L1(a, b):
    distance = 0
    for niveau_a, niveau_b in zip(a.flat, b.flat):
        distance += abs(int(niveau_a) - int(niveau_b))
    return distance
```

> [!PIEGE]
> Appliquer `abs` après une soustraction entre deux `np.uint8` ne répare pas un débordement. Par exemple, soustraire 250 à 10 modulo 256 donne 16, alors que l’écart recherché vaut 240.

### Q28

> [!INDICATION]
> Parcourir la liste une seule fois en conservant un indice et sa distance. S’assurer que la valeur initiale correspond à une vignette réelle.

#### Solution

La liste est supposée non vide. Après chaque itération, `meilleur` est l’indice d’un minimum dans la partie déjà examinée.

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

> [!METHODE]
> Un minimum se calcule en un parcours avec un seul candidat courant. Le test strict laisse en place le premier minimum rencontré. Un changement de règle de départage est acceptable dès lors qu’il conserve une distance minimale.

### IV.B — Méthode sans restriction du choix des vignettes

### Q29

> [!INDICATION]
> Commencer par mettre la source aux dimensions finales. Pour un pavé repéré par ses indices dans la grille, chercher les bornes de sa tranche en pixels.

> [!INDICATION]
> Vérifier que remplacer le pavé courant conserve les données nécessaires au traitement des autres pavés.

#### Solution

On initialise un nouveau tableau aux dimensions finales. Ses pavés sont disjoints, donc la mise en place d’une vignette conserve les pavés qui restent à comparer. La mosaïque est homothétique de la source puisque les vignettes ont, par hypothèse, le même rapport largeur sur hauteur que la source et qu’il y en a autant par ligne que par colonne.

```python
def construireMosaïque(source, vignettes, p):
    h, w = vignettes[0].shape
    mosaïque = initMosaïque(source, w, h, p)
    for i in range(p):
        for j in range(p):
            lignes = slice(i * h, (i + 1) * h)
            colonnes = slice(j * w, (j + 1) * w)
            pavé = mosaïque[lignes, colonnes]
            k = choixVignette(pavé, vignettes)
            mosaïque[lignes, colonnes] = vignettes[k]
    return mosaïque
```

> [!METHODE]
> On passe de la grille des vignettes à la grille des pixels en multipliant les indices par les dimensions d’un pavé. Les tranches ont des bornes exclusives. Une réécriture en place du nouveau tableau fonctionne parce que chacune de ses cases appartient à un seul pavé et que la distance est évaluée avant l’écriture.

### Q30

> [!INDICATION]
> Décomposer le coût en initialisation, recherche sur un pavé et écriture du résultat. À quel moment intervient chacun des paramètres $n$, $r$ et $q$ ?

#### Solution

Le redimensionnement écrit $rn$ pixels. Sur chacun des $r$ pavés, on compare $q$ vignettes en $\Theta(n)$ par comparaison, puis on copie $n$ pixels. Comme la liste comporte au moins une vignette, le total est

$$\boxed{T=\Theta(rqn)}$$

> [!METHODE]
> Le plus proche voisin lit un pixel source par pixel produit, même si la source est grande. La boucle de construction compare toutes les vignettes à chaque pavé, et une comparaison lit les $n$ niveaux de chacune des deux images. Cette séparation des étapes explique les trois facteurs du coût dominant.

### IV.C — Améliorations

### Q31

> [!INDICATION]
> Séparer le critère de diversité du critère de ressemblance au pavé. Que faut-il imposer tant qu’il reste des vignettes inédites ?

> [!INDICATION]
> Pour un réemploi, mesurer la proximité avec toutes les occurrences de l’indice, puis prévoir le cas où chaque indice enfreint le seuil.

#### Solution

On parcourt les pavés ligne par ligne. Tant qu’une vignette inédite est disponible, on choisit celle qui minimise $L_1$ parmi les inédites. La mosaïque atteint ainsi **le maximum $\min(q,r)$ d’indices de vignettes distincts**.

Pour les réemplois, on mesure la distance entre deux positions de pavés par la distance de Chebyshev.

$$d_\infty((i,j),(u,v))=\max(|i-u|,|j-v|)$$

On fixe un seuil entier $d\ge 1$. Pour chaque vignette, on considère sa distance à l’occurrence précédente la plus proche, plafonnée à $d$. Une vignette sans occurrence à distance strictement inférieure à $d$ reçoit le score $d$. On maximise ce score, puis on choisit le plus petit $L_1$ parmi les ex æquo. Un réemploi respecte donc le seuil lorsque c’est possible avec les placements déjà réalisés. Si aucune vignette ne respecte le seuil, le choix maximise l’écart à sa plus proche occurrence.

> [!METHODE]
> La stratégie est gloutonne. Une vignette inédite ne crée aucune répétition et augmente d’une unité le nombre d’indices distincts. Pour un indice déjà utilisé, regarder la dernière occurrence dans l’ordre de parcours pourrait ignorer une occurrence antérieure plus proche dans la grille. Le minimum des distances évite cette erreur. Le plafonnement à $d$ permet de départager par ressemblance tous les indices qui satisfont la contrainte.

### Q32

> [!INDICATION]
> Conserver l’indice affecté à chaque pavé et une information sur les indices déjà utilisés.

> [!INDICATION]
> Pour décider si un indice est admissible, limiter la recherche aux positions dont la proximité pourrait faire échouer le seuil. Ordonner les critères de sélection avant d’écrire la boucle.

#### Solution

Comme en Q29, la liste de vignettes est non vide et toutes ses images ont la même taille. Le tableau `placements` mémorise l’indice de la vignette affectée à chaque pavé, avec `-1` tant qu’aucun choix n’a été fait. Le tableau `utilisee` indique si un indice a déjà été choisi. Le paramètre `d` est le seuil d’espacement de Q31. Par défaut `d=2` écarte les réemplois sur les voisins par côté ou par coin lorsqu’un choix le permet.

```python
def belleMosaïque(source, vignettes, p, d=2):
    h, w = vignettes[0].shape
    q = len(vignettes)
    mosaïque = initMosaïque(source, w, h, p)
    placements = np.full((p, p), -1, dtype=int)
    utilisee = [False] * q

    for i in range(p):
        for j in range(p):
            lignes = slice(i * h, (i + 1) * h)
            colonnes = slice(j * w, (j + 1) * w)
            pavé = mosaïque[lignes, colonnes]

            ecarts = [d] * q
            for u in range(max(0, i - d + 1), i + 1):
                for v in range(max(0, j - d + 1), min(p, j + d)):
                    k = placements[u, v]
                    if k >= 0:
                        distance = max(i - u, abs(j - v))
                        ecarts[k] = min(ecarts[k], distance)

            priorites = [(utilisee[k], -ecarts[k]) for k in range(q)]
            meilleure = min(priorites)
            admissibles = (k for k in range(q) if priorites[k] == meilleure)
            k = min(admissibles, key=lambda k: L1(pavé, vignettes[k]))

            mosaïque[lignes, colonnes] = vignettes[k]
            placements[i, j] = k
            utilisee[k] = True

    return mosaïque
```

Le voisinage parcouru contient tout pavé déjà affecté à distance strictement inférieure à `d`. Les cases encore non affectées sont ignorées. L’ordre des couples de priorité préfère une vignette inédite, puis le plus grand écart plafonné. La dernière sélection minimise $L_1$ parmi les indices de priorité optimale.

> [!METHODE]
> Avec le seuil par défaut, le parcours par lignes n’a placé dans le voisinage à distance strictement inférieure à 2 que le pavé de gauche et jusqu’à trois pavés sur la ligne précédente. Il y a donc toujours un indice admissible avec au moins cinq vignettes, même si ces quatre voisins portent des indices différents. Avec une seule vignette, la solution reproduit naturellement cette vignette partout. Entre ces situations, le repli s’applique selon les placements déjà réalisés.

## Bilan

- **Conversions de types et tableaux.** Vérifier la plage des opérandes avant d’additionner ou de soustraire, puis vérifier la plage de la valeur avant de la stocker. Refaire Q3, Q4 et Q27 avec des valeurs proches de 0 et de 255 pour repérer l’endroit où une conversion est indispensable.
- **Sommes de rectangles.** Redériver Q14 à partir d’un bloc qui ne touche aucun bord. Faire ensuite le même calcul pour un bloc qui atteint le coin inférieur droit de l’image. La bordure de la table et les bornes exclusives traitent ces deux cas avec les mêmes expressions.
- **Requêtes.** Vérifier sur un exemple comportant des doublons de libellés et une personne supplémentaire que Q21 et Q23 renvoient les bonnes photos. Pour Q24, relire les clés dans le sens de la recherche, de la traduction au concept puis du concept aux photos.
- **Choix successifs.** Pour adapter le placement à un autre voisinage, définir la distance entre pavés, choisir un seuil et préciser le départage quand le seuil est irréalisable à l’étape courante. La diversité est garantie par la priorité accordée aux indices inédits. La ressemblance et l’espacement des réemplois dépendent des décisions locales.
