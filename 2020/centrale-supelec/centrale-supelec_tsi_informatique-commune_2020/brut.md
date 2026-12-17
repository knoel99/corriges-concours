# Centrale-Supélec TSI — Informatique commune 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |

## Présentation du sujet

L’épreuve **Photomosaïque** dure trois heures, calculatrice autorisée. Une photographie est découpée en pavés rectangulaires. On remplace chaque pavé par une vignette de mêmes dimensions choisie dans une banque d’images.

Les 32 questions portent successivement sur la représentation des pixels (I), le redimensionnement (II), la sélection en SQL (III) et le placement des vignettes (IV). On utilise les importations du sujet, en particulier `import math, numpy as np`. Les dimensions sont strictement positives. Une image en niveaux de gris de largeur $w$ et de hauteur $h$ est un tableau `np.uint8` de forme `(h, w)`.

## Partie I — Pixels et images

## I.A — Pixels

### Q1
#### Solution

Chaque composante admet $2^8$ valeurs. Les trois choix sont indépendants, donc le nombre de couleurs est

$$C=(2^8)^3$$

$$\boxed{C=16\,777\,216}$$

### Q2
#### Solution

En synthèse additive, le blanc s’obtient en portant les trois composantes à leur maximum.

```python
blanc = np.array([255, 255, 255], dtype=np.uint8)
```

### Q3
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

### Q4
#### Solution

```python
def gris(p):
    return np.uint8(round(np.mean(p)))
```

`np.mean` calcule la moyenne en flottant pour ces données entières. L’arrondi est compris entre 0 et 255, donc la conversion finale est exacte.

## I.B — Images

### Q5
#### Solution

`source.shape` indique 3 000 lignes, 4 000 colonnes et trois composantes par pixel. L’image mesure **4 000 × 3 000 pixels**, soit 12 millions de pixels. Le pixel du coin supérieur gauche, `source[0, 0]`, a pour intensités **144 en rouge, 191 en vert et 221 en bleu**, chacune codée sur un octet.

### Q6
#### Solution

```python
def conversion(a):
    return np.uint8(a.mean(2).round())
```

La moyenne suivant l’axe 2 applique le calcul de Q4 à chaque triplet. Les deux axes spatiaux sont conservés et le résultat est un tableau d’octets.

## Partie II — Redimensionnement d’images

On note $N=HW$ le nombre de pixels de l’image initiale et $n=hw$ celui de l’image obtenue.

## II.A — Le contexte

### Q7
#### Solution

Pour une largeur imprimée $L$ en millimètres et une résolution $\rho$ en pixels par millimètre, la largeur d’une vignette est

$$w=\frac{\rho L}{40}$$

Avec 2 000 mm et 10 pixels par millimètre, on obtient **500 pixels**. Le rapport largeur sur hauteur impose

$$h=\frac{3w}{4}$$

La vignette mesure donc **500 × 375 pixels**. En multipliant les deux dimensions par 40, la photomosaïque mesure **20 000 × 15 000 pixels**, soit **300 millions de pixels**.

## II.B — Algorithme d’interpolation au plus proche voisin

### Q8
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

### Q9
#### Solution

Chaque pixel de sortie demande un nombre borné d’opérations. Les deux boucles effectuent $hw$ affectations, d’où un **temps en $\Theta(n)$**.

## II.C — Algorithme de réduction par moyenne locale

### Q10
#### Solution

Les pas `ph = H // h` et `pw = W // w` sont les dimensions d’un bloc de l’image initiale. Les boucles parcourent les coins supérieurs gauches de ces blocs rectangulaires, disjoints et couvrant toute l’image par divisibilité. Chaque pixel de sortie contient **la moyenne arrondie des intensités de son bloc**.

### Q11
#### Solution

Il y a $n$ blocs, chacun de $N/n$ pixels. Le calcul de `np.mean` parcourt tout le bloc. Au total, chaque pixel initial est lu une fois, d’où un **temps en $\Theta(N)$**.

## II.D — Optimisation de la réduction par moyenne locale

### Q12
#### Solution

Le plus grand élément possible est la somme de tous les pixels d’une image blanche.

$$S_{\max}=255N$$

Pour 50 millions de pixels, cette somme vaut **12 750 000 000**. Un entier non signé de 32 bits est limité à $2^{32}-1$, soit 4 294 967 295. **`np.uint32` ne suffit donc pas.** On utilise `np.uint64` pour les tailles considérées.

### Q13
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

### Q14
#### Solution

On utilise les quotients entiers $p_h=H/h$ et $p_w=W/w$. Pour le bloc de coin $(I,J)$, posons

$$F(l)=S(l,J+p_w)-S(l,J)$$

Cette différence somme les $p_w$ colonnes du bloc dans les $l$ premières lignes. La ligne 8 calcule donc la somme du seul bloc par

$$X=F(I+p_h)-F(I)$$

Les différences sont non négatives dans cet ordre. Le pixel produit est **l’arrondi de $X/(p_h p_w)$**, comme pour `moyenneLocale`.

### Q15
#### Solution

Avec `S` fournie, quatre consultations et un nombre constant d’opérations suffisent par bloc. Le temps est **$\Theta(n)$** pour la réduction seule. Construire d’abord `S` porte le coût d’une réduction isolée à $\Theta(N)$ puisque l’on réduit l’image.

### Q16
#### Solution

La tranche `sred` contient les valeurs de `S` aux intersections des frontières de blocs, bords externes compris. Elle a pour forme `(h + 1, w + 1)`. On a

$$\mathrm{sred}[i,j]=S(i p_h,j p_w)$$

Les différences de colonnes, puis de lignes, donnent successivement

$$\mathrm{dc}[i,j]=\mathrm{sred}[i,j+1]-\mathrm{sred}[i,j]$$

$$\mathrm{dl}[i,j]=\mathrm{dc}[i+1,j]-\mathrm{dc}[i,j]$$

Pour $J=j p_w$, la première différence vaut $F(i p_h)$ au sens de Q14. La seconde est donc exactement la somme $X$ du bloc de coin $(i p_h,j p_w)$. La division par l’aire du bloc, l’arrondi à l’entier le plus proche et la conversion en octets donnent **la même image dans les deux versions**, y compris aux demi-entiers où les deux arrondis choisissent l’entier pair.

### Q17
#### Solution

`sred` est une vue sur `S`. Les soustractions créent `dc` de forme `(h + 1, w)` et `dl` de forme `(h, w)`. La division et l’arrondi créent aussi des tableaux de taille $n$.

| Coût, avec `S` fournie | `réductionSommation1` | `réductionSommation2` |
|---|---|---|
| Temps | $\Theta(n)$ | $\Theta(n)$ |
| Mémoire auxiliaire hors résultat | $\Theta(1)$ | $\Theta(n)$ |
| Mémoire supplémentaire avec résultat | $\Theta(n)$ | $\Theta(n)$ |

En comptant aussi `A` et `S`, la mémoire totale est en $\Theta(N)$ dans les deux cas. La seconde version **confie les boucles à NumPy**, ce qui réduit en pratique le coût d’interprétation des opérations pixel par pixel.

## II.E — Synthèse

### Q18
#### Solution

- **`procheVoisin`** convient à tout changement de dimensions, y compris un agrandissement et une réduction de rapport non entier. Son coût est en $\Theta(n)$. Il peut dupliquer des pixels ou perdre des détails fins en ne prélevant qu’un pixel par position.
- **`moyenneLocale`** convient à une réduction isolée de facteurs entiers. Elle exploite tous les pixels du bloc, ce qui atténue les variations fines et limite le repliement de spectre, au prix d’un lissage. Elle coûte $\Theta(N)$ sans table à conserver.
- **`réductionSommation`** donne les mêmes moyennes sous les mêmes hypothèses. Elle est intéressante si la table existe déjà ou si l’on réduit plusieurs fois la même image. Pour $k$ réductions de tailles $n_t$, le temps total avec précalcul vérifie

$$T_{\mathrm{table}}\in\Theta\left(N+\sum_t n_t\right)$$

Les $k$ appels à `moyenneLocale` coûtent de l’ordre de $kN$. Le gain éventuel exige une table supplémentaire de taille $\Theta(N)$.

## Partie III — Sélection des images de la banque

## III.A — Quelques requêtes

### Q19
#### Solution

Les dimensions sont positives. Le produit en croix teste le rapport exact sans division entière ni arrondi.

```sql
SELECT PH_id
FROM Photo
WHERE 3 * PH_larg = 4 * PH_haut;
```

### Q20
#### Solution

```sql
SELECT COUNT(*)
FROM Photo AS f
JOIN Personne AS a ON a.PE_id = f.PH_auteur
WHERE a.PE_prenom IN ('Alice', 'Bernard');
```

La clé primaire de `Personne` assure qu’une photographie ne figure qu’une fois dans la jointure avec son auteur. Les prénoms désignent ici les personnes visées. En cas d’homonymie, il faudrait connaître leurs identifiants, également en Q23.

### Q21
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

### Q22
#### Solution

```sql
SELECT a.PE_prenom, f.PH_id
FROM Photo AS f
JOIN Personne AS a ON a.PE_id = f.PH_auteur
JOIN Present AS pr ON pr.PH_id = f.PH_id
                  AND pr.PE_id = f.PH_auteur;
```

On exige la présence du couple **auteur et photographie correspondante** dans `Present`. La clé composée garantit une seule ligne pour ce couple.

### Q23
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

## III.B — Internationalisation des mots-clés

### Q24
#### Solution

On sépare le concept de ses traductions. Seules deux tables sont à décrire.

| Table | Colonnes | Contraintes |
|---|---|---|
| `Motcle` modifiée | `MC_id INTEGER` | Clé primaire `MC_id` |
| `Traduction` nouvelle | `MC_id INTEGER`, `langue VARCHAR(10)`, `MC_texte VARCHAR(30)` | Clé primaire `(MC_id, langue)`, clé étrangère `MC_id` vers `Motcle`, texte non nul, couple `(langue, MC_texte)` unique |

On retient un libellé par concept et par langue et des libellés non ambigus dans chaque langue. On renseigne les traductions pour toutes les langues proposées. `Decrit` reste liée au seul `MC_id`. Ainsi **« montagne » et « mountain » désignent le même identifiant** et donc le même ensemble de photos.

### Q25
#### Solution

```sql
SELECT d.PH_id
FROM Decrit AS d
JOIN Traduction AS t ON t.MC_id = d.MC_id
WHERE t.langue = 'en'
  AND t.MC_texte = 'mountain';
```

Seules les constantes `'en'` et `'mountain'` deviennent `'fr'` et `'montagne'` pour la recherche en français.

## Partie IV — Placement des vignettes

## IV.A — Préparatifs

### Q26
#### Solution

La grille compte $p$ vignettes en largeur et autant en hauteur. Sous l’hypothèse d’homothétie, le rapport $w/h$ coïncide avec celui de la source. Le plus proche voisin accepte tous les facteurs de redimensionnement.

```python
def initMosaïque(source, w, h, p):
    return procheVoisin(source, p * w, p * h)
```

### Q27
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

### Q28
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

## IV.B — Méthode sans restriction du choix des vignettes

### Q29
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

### Q30
#### Solution

Avec $r=p^2$ pavés de $n=hw$ pixels, l’initialisation coûte $\Theta(rn)$. Sur chaque pavé, on calcule $q$ distances en $\Theta(n)$ chacune, puis on copie $n$ intensités. La recherche sur la banque de $q$ vignettes coûte donc $\Theta(qn)$ par pavé. Comme la banque est non vide, le temps total vérifie

$$\boxed{T\in\Theta(rqn)}$$

## IV.C — Améliorations

### Q31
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

### Q32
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

## Bilan

Pour un tirage de **20 000 × 15 000 pixels**, la taille d’une vignette est **500 × 375 pixels**. Le précalcul des sommes ramène une réduction par moyenne à un temps proportionnel au nombre de pixels produits. La sélection multilingue conserve les associations entre photos et concepts. Le placement libre en $\Theta(rqn)$ minimise séparément chaque erreur locale. Le placement par groupes utilise $\min(q,r)$ vignettes distinctes et maximise l’espacement minimal des répétitions pour la distance de grille retenue.
