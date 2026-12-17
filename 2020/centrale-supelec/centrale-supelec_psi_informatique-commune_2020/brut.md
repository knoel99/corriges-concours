# Centrale-Supélec PSI — Informatique commune 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de 3 heures, avec calculatrice autorisée, porte sur la construction d’une **photomosaïque**. Les 32 questions traitent du codage des images (I), de leur redimensionnement (II), de la sélection des photographies en SQL (III) et du placement des vignettes (IV).

On utilise l’import `import numpy as np` du sujet. Les dimensions sont strictement positives. La taille d’une image s’écrit largeur × hauteur, tandis que ses deux premiers axes sont la ligne puis la colonne.

## Partie I — Pixels et images

## I.A — Pixels

### Q1

#### Solution

Chaque composante admet $2^8$ valeurs. Les trois choix étant indépendants, le nombre de couleurs est

$$\boxed{(2^8)^3 = 16\,777\,216}$$

### Q2

#### Solution

Le blanc correspond au maximum d’intensité sur les trois canaux.

```python
blanc = np.array([255, 255, 255], dtype=np.uint8)
```

### Q3

#### Solution

Avec la convention de l’épreuve, on conserve les huit bits de poids faible, donc le reste modulo 256. Les opérations utilisent la valeur déjà stockée de `a`.

| Expression | Calcul | Valeur |
|---|---|---|
| `a` | $280-256$ | **24** |
| `b` | $240$ | **240** |
| `a+b` | $264-256$ | **8** |
| `a-b` | $-216+256$ | **40** |
| `a//b` | $\lfloor 24/240\rfloor$ | **0** |
| `a/b` | Division flottante de 24 par 240 | **0,1** |

Avec les versions de NumPy qui refusent la conversion directe de 280 en octet, `np.uint8(280)` lève `OverflowError`. L’écriture `np.uint8(280 % 256)` reproduit la convention de 2020.

### Q4

#### Solution

`np.mean` calcule la moyenne en flottant sans débordement de la somme sur un octet. L’arrondi appartient à $[0,255]$.

```python
def gris(p):
    return np.uint8(round(np.mean(p)))
```

## I.B — Images

### Q5

#### Solution

Le tableau contient **3 000 lignes, 4 000 colonnes et 3 composantes par pixel**. L’image mesure donc **4 000 × 3 000 pixels**. Le pixel supérieur gauche, ligne 0 et colonne 0, a pour intensités rouge 144, verte 191 et bleue 221, codées sur des octets non signés.

### Q6

#### Solution

On applique le calcul de Q4 sur l’axe des trois composantes. Les axes des lignes et des colonnes sont conservés.

```python
def conversion(a):
    return np.uint8(a.mean(2).round())
```

## Partie II — Redimensionnement d’images

On note $N=HW$ le nombre de pixels de l’image initiale et $n=hw$ celui de l’image finale.

## II.A — Le contexte

### Q7

#### Solution

Soient $L$ la largeur en millimètres et $\rho$ la résolution en pixels par millimètre. La largeur en pixels vaut

$$\begin{aligned}
W_{\mathrm{final}} &= L\rho\\
                   &= 2\,000\times 10\\
                   &= 20\,000
\end{aligned}$$

Chaque rangée contient 40 vignettes. En conservant le rapport $4/3$, on obtient

$$\begin{aligned}
w &= \frac{W_{\mathrm{final}}}{40}\\
  &= 500\\
h &= \frac{3w}{4}\\
  &= 375
\end{aligned}$$

Une **vignette mesure 500 × 375 pixels**. Avec 40 rangées, la **photomosaïque mesure 20 000 × 15 000 pixels**.

## II.B — Algorithme d’interpolation au plus proche voisin

### Q8

#### Solution

On parcourt les pixels de sortie. La division entière `//` donne la partie entière du quotient prescrit pour chaque indice.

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

Comme $i<h$, on a $iH/h<H$. De même, $jW/w<W$. Les deux indices sont donc valides.

### Q9

#### Solution

Chacune des $n$ cases de sortie demande un nombre constant d’opérations. Le temps est **$\Theta(n)$**.

## II.C — Algorithme de réduction par moyenne locale

### Q10

#### Solution

On découpe `A` en $h$ rangées de $w$ blocs disjoints, chacun de hauteur $p_h=H/h$ et de largeur $p_w=W/w$. Les indices `I` et `J` repèrent le coin supérieur gauche du bloc. Sa **moyenne arrondie à l’entier le plus proche** est écrite à la position `(I // ph, J // pw)` de l’image réduite.

### Q11

#### Solution

Chaque moyenne lit les $p_h p_w$ pixels du bloc. Les $n$ blocs recouvrent l’image sans chevauchement.

$$n p_h p_w = HW$$

La complexité temporelle est donc **$\Theta(N)$**.

## II.D — Optimisation de la réduction par moyenne locale

### Q12

#### Solution

Pour une image blanche, le dernier coefficient de la table vaut la somme maximale

$$\begin{aligned}
S_{\max} &= 255N\\
         &= 12\,750\,000\,000
\end{aligned}$$

Le plus grand entier sur 32 bits non signés vaut $2^{32}-1$, soit $4\,294\,967\,295$. **`np.uint32` est insuffisant.** On choisit `np.uint64`.

### Q13

#### Solution

La première ligne et la première colonne représentent des sommes vides. Pour remplir la case $(i+1,j+1)$, on ajoute au rectangle des $i$ lignes précédentes la somme des $j+1$ premiers pixels de la ligne $i$.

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

La somme `ligne` se met à jour en temps constant. Initialisation comprise, le temps est **$\Theta(N)$**.

### Q14

#### Solution

Les quotients $H/h$ et $W/w$ sont entiers, donc les dimensions de l’image réduite divisent celles de l’original. Pour la bande de colonnes allant de $J$ inclus à $J+p_w$ exclu, la somme sur les $t$ premières lignes est

$$B(t) = S(t,J+p_w)-S(t,J)$$

En retirant les lignes précédant le bloc, il reste exactement la somme cherchée à la ligne 8.

$$\boxed{X = B(I+p_h)-B(I)}$$

La division par $p_h p_w$ puis l’arrondi donnent **le même pixel que `moyenneLocale`**.

### Q15

#### Solution

À table fournie, quatre lectures et un calcul de coût constant suffisent par pixel de sortie. Le temps est **$\Theta(n)$**. En incluant la construction de `S` pour une seule réduction, le temps total est **$\Theta(N+n)$**, soit $\Theta(N)$ puisque $n\leq N$.

### Q16

#### Solution

Pour le pixel $(i,j)$, posons $I=i p_h$ et $J=j p_w$. La vue `sred` contient les sommes aux sommets des blocs, y compris le bord inférieur et le bord droit. Sa forme est $(h+1,w+1)$.

$$\mathrm{sred}[i,j] = S(i p_h,j p_w)$$

La différence de deux colonnes consécutives donne `dc` de forme $(h+1,w)$, puis celle de deux lignes consécutives donne `dl` de forme $(h,w)$. Avec la bande $B$ de Q14,

$$\begin{aligned}
\mathrm{dc}[i,j] &= S(I,J+p_w)-S(I,J)\\
                 &= B(I)\\
\mathrm{dl}[i,j] &= \mathrm{dc}[i+1,j]-\mathrm{dc}[i,j]\\
                 &= B(I+p_h)-B(I)\\
                 &= X
\end{aligned}$$

Les deux versions divisent cette même somme par le même effectif, arrondissent au plus proche et stockent le résultat sur un octet. **Les deux tableaux sont donc identiques.**

### Q17

#### Solution

Les deux versions traitent un nombre de valeurs proportionnel à $n$. La tranche `sred` est une vue. Les différences `dc` et `dl` ainsi que la division et l’arrondi de la seconde version produisent des tableaux temporaires.

| Coût, table déjà disponible | `réductionSommation1` | `réductionSommation2` |
|---|---|---|
| Temps | $\Theta(n)$ | $\Theta(n)$ |
| Mémoire auxiliaire hors résultat | $\Theta(1)$ | $\Theta(n)$ |
| Mémoire supplémentaire avec résultat | $\Theta(n)$ | $\Theta(n)$ |

En comptant aussi `A` et `S`, l’espace total est $\Theta(N+n)$ dans les deux cas. **La seconde version confie les boucles à NumPy**, ce qui réduit généralement le temps effectif au prix des temporaires.

## II.E — Synthèse

### Q18

#### Solution

- **`procheVoisin`** accepte tout format de sortie, y compris un agrandissement, en $\Theta(n)$. Il peut produire des effets d’escalier et perdre des détails en réduction puisqu’il ne prélève qu’un échantillon par pixel produit.
- **`moyenneLocale`** convient à une réduction ponctuelle par facteurs entiers. Elle atténue les variations fines en exploitant tous les pixels, en $\Theta(N)$, sans stocker de table.
- **`réductionSommation`** donne les mêmes moyennes pour ces réductions. Sa table coûte $\Theta(N)$ en temps et en espace. Pour plusieurs formats compatibles d’une même image, on ne la construit qu’une fois et chaque nouvelle réduction coûte $\Theta(n)$ pour sa propre taille de sortie.

## Partie III — Sélection des images de la banque

## III.A — Quelques requêtes

### Q19

#### Solution

Le produit en croix teste le rapport exact, sans division entière ni flottante.

```sql
SELECT PH_id
FROM Photo
WHERE 3 * PH_larg = 4 * PH_haut;
```

### Q20

#### Solution

On identifie l’auteur par `PH_auteur`. Chaque photographie a au plus une correspondance dans `Personne` grâce à la clé `PE_id`.

```sql
SELECT COUNT(*) AS nombre
FROM Photo AS f
JOIN Personne AS a ON a.PE_id = f.PH_auteur
WHERE a.PE_prenom IN ('Alice', 'Bernard');
```

### Q21

#### Solution

La borne supérieure exclut le début de l’année 2006. `DISTINCT` évite de répéter une photographie si plusieurs identifiants portent le même texte.

```sql
SELECT DISTINCT f.PH_id, f.PH_date
FROM Photo AS f
JOIN Decrit AS d ON d.PH_id = f.PH_id
JOIN Motcle AS m ON m.MC_id = d.MC_id
WHERE f.PH_date < '2006-01-01'
  AND m.MC_texte = 'surf';
```

### Q22

#### Solution

La présence doit concerner simultanément la photo considérée et son auteur.

```sql
SELECT a.PE_prenom, f.PH_id
FROM Photo AS f
JOIN Personne AS a ON a.PE_id = f.PH_auteur
JOIN Present AS r ON r.PH_id = f.PH_id AND r.PE_id = a.PE_id;
```

### Q23

#### Solution

La clé de `Present` interdit de compter deux fois la même personne pour une photo. On exige **deux personnes en tout** et **les deux prénoms demandés**.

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

Comme en Q20, la sélection porte sur les prénoms fournis. En cas d’homonymie, il faudrait connaître les identifiants des deux personnes visées pour les distinguer.

## III.B — Internationalisation des mots-clés

### Q24

#### Solution

On attribue **un identifiant commun à toutes les traductions d’un même concept**. Seules les relations suivantes changent ou sont créées.

| Relation | Attributs | Clés et contraintes |
|---|---|---|
| `Motcle` | `MC_id` entier | Clé primaire `MC_id` |
| `Langue` | `LG_code` chaîne | Clé primaire `LG_code` |
| `Traduction` | `MC_id` entier, `LG_code` chaîne, `MC_texte` chaîne non nulle | Clé primaire `(MC_id, LG_code)`, clés étrangères vers `Motcle` et `Langue`, unicité de `(LG_code, MC_texte)` |

On renseigne une traduction pour chaque couple concept-langue, en vérifiant la couverture complète à l’insertion des données. `Decrit` conserve son lien avec `Motcle`. Changer de langue pour le même concept conduit ainsi au même `MC_id` et aux mêmes photographies.

### Q25

#### Solution

On convient que le code de l’anglais est `en`. Seules les deux constantes du `WHERE` dépendent de la recherche.

```sql
SELECT d.PH_id
FROM Decrit AS d
JOIN Traduction AS t ON t.MC_id = d.MC_id
WHERE t.LG_code = 'en'
  AND t.MC_texte = 'mountain';
```

## Partie IV — Placement des vignettes

## IV.A — Préparatifs

### Q26

#### Solution

La cible a $ph$ lignes et $pw$ colonnes. Le plus proche voisin n’impose aucune condition de divisibilité.

```python
def initMosaïque(source, w, h, p):
    return procheVoisin(source, p * w, p * h)
```

### Q27

#### Solution

On convertit les **deux pixels avant la soustraction**. Le cumul en entiers Python accepte une somme pouvant atteindre $255hw$.

```python
def L1(a, b):
    h, w = a.shape
    total = 0
    for i in range(h):
        for j in range(w):
            total += abs(int(a[i, j]) - int(b[i, j]))
    return total
```

### Q28

#### Solution

Pour une liste non vide, on conserve le premier indice réalisant la distance minimale sur le préfixe parcouru. La liste reste intacte.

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

## IV.B — Méthode sans restriction du choix des vignettes

### Q29

#### Solution

Les vignettes ont toutes la même forme. Les pavés sont disjoints, on peut donc les remplacer dans l’image redimensionnée dès que le choix est fait.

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

La tranche `pavé` est une vue. L’affectation de ses éléments modifie `mosaïque` et préserve `source`.

### Q30

#### Solution

L’initialisation écrit $rn$ pixels. Pour chacun des $r=p^2$ pavés, le choix calcule $q$ distances en $\Theta(n)$ chacune, puis la copie écrit $n$ pixels. La banque contient au moins une vignette, donc

$$\boxed{T(n,r,q) = \Theta(rqn)}$$

## IV.C — Améliorations

### Q31

#### Solution

On distingue les vignettes par leur indice dans la banque non vide. On parcourt les pavés ligne par ligne et on fixe un écart souhaité $d$, entier strictement positif, en pas de la grille.

1. Tant qu’il reste des indices inutilisés, on limite le choix à ces indices. On obtient ainsi **$\min(q,r)$ vignettes distinctes**, maximum possible.
2. Ensuite, pour chaque indice, on mesure le carré de la distance euclidienne du pavé courant à l’occurrence la plus proche de cet indice sur la grille. On plafonne cette valeur à $d^2$ et on conserve les indices de score maximal.
3. Parmi les indices retenus, on minimise $L_1$ avec le pavé à remplacer.

Toutes les vignettes éloignées d’au moins $d$ sont donc admissibles en cas de réemploi. Si aucune n’atteint ce seuil, on réalise **le plus grand écart minimal possible à cette étape**. Pour $d=2$, les huit cases voisines, diagonales comprises, sont évitées dès que possible.

### Q32

#### Solution

`plan` contient l’indice placé dans chaque case, ou `-1` si elle est vide. `utilisee[k]` indique si l’indice `k` a déjà servi. `candidats` renvoie les indices admis par les deux premières règles. Seules les cases déjà remplies dont les deux écarts de coordonnées sont strictement inférieurs à `d` peuvent abaisser un score.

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

`rang` est local à `choix`. La lecture de `indices[rang]` restitue l’indice dans la banque. La liste des candidats contient toujours au moins un élément, puisqu’un maximum existe dès que la banque est non vide. La construction remplit donc les $r$ cases, même si $q=1$.

Avec $d=2$, seules trois cases de la ligne précédente et la voisine de gauche peuvent interdire un réemploi. **Cinq indices suffisent donc à garantir le respect de ce seuil** pendant tout le parcours.

## Bilan

La mosaïque demandée compte **1 600 vignettes de 500 × 375 pixels**. La table de sommation ramène chaque moyenne de bloc à quatre lectures après un précalcul linéaire. Le placement sans restriction coûte $\Theta(rqn)$. La variante de Q32 garantit la diversité maximale des indices et règle localement l’espacement des réemplois avant de comparer les niveaux de gris.
