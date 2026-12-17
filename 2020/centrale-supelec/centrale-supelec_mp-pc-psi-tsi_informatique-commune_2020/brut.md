# Centrale-Supélec MP-PC-PSI-TSI — Informatique commune 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L’épreuve « Photomosaïque » dure trois heures et comporte 32 questions. Elle part du codage des pixels, compare trois méthodes de redimensionnement, interroge en SQL une banque de photographies puis construit une mosaïque dont chaque pavé reçoit une vignette de la banque. Les fonctions Python utilisent la notation et les imports du sujet.

## Partie I — Pixels et images

### I.A — Pixels

### Q1

#### Solution

Chaque canal possède $2^8$ niveaux et les trois canaux sont indépendants.

$$C=(2^8)^3$$

$$\boxed{C=16\,777\,216\ \text{couleurs}}$$

### Q2

#### Solution

Le blanc correspond à l’intensité maximale pour chacun des trois canaux.

```python
blanc = np.array([255, 255, 255], dtype=np.uint8)
```

### Q3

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

### Q4

#### Solution

On convertit les composantes en entiers Python avant l’addition. Si la somme des composantes vaut $s$, l’entier le plus proche de $s/3$ est $(s+1)\mathbin{//}3$, comme on le vérifie avec les trois restes possibles de $s$ modulo 3.

```python
def gris(p):
    somme = int(p[0]) + int(p[1]) + int(p[2])
    return np.uint8((somme + 1) // 3)
```

### I.B — Images

### Q5

#### Solution

Les axes de `source` correspondent aux **3 000 lignes**, aux **4 000 colonnes** et aux **trois canaux RGB**. L’image a donc une largeur de 4 000 pixels et une hauteur de 3 000 pixels. Le pixel supérieur gauche contient 144 en rouge, 191 en vert et 221 en bleu, codés sur des octets non signés.

### Q6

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

## Partie II — Redimensionnement d’images

### II.A — Le contexte

### Q7

#### Solution

Avec une largeur imprimée de $2\,000\ \mathrm{mm}$ et une densité de $10\ \mathrm{pixels/mm}$, la largeur $W_{\mathrm{m}}$ de la mosaïque s’obtient par multiplication.

$$W_{\mathrm{m}}=2\,000\times 10\ \mathrm{pixels}$$

Une vignette occupe un quarantième de cette largeur. Sa hauteur est égale aux trois quarts de sa largeur.

$$w=\frac{W_{\mathrm{m}}}{40}$$

$$h=\frac{3}{4}w$$

La hauteur de la mosaïque vaut $40h$. **Une vignette mesure 500 × 375 pixels et la mosaïque 20 000 × 15 000 pixels.**

### II.B — Algorithme d’interpolation au plus proche voisin

### Q8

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

### Q9

#### Solution

Chaque pixel de sortie demande un nombre constant d’opérations et une lecture dans `A`. Les boucles parcourent les $n$ pixels de sortie.

$$\boxed{T=\Theta(n)}$$

### II.C — Algorithme de réduction par moyenne locale

### Q10

#### Solution

Le code partitionne `A` en blocs disjoints de hauteur `ph = H // h` et de largeur `pw = W // w`. Les indices `I` et `J` parcourent les coins supérieurs gauches des blocs. Pour chaque bloc, on arrondit sa moyenne et on la range dans la case de sortie `[I // ph, J // pw]`.

### Q11

#### Solution

Les $n$ moyennes portent chacune sur `ph * pw` pixels. Les blocs partitionnent `A`, donc le total des pixels lus est $N$. Le coût des boucles externes et des écritures est en $O(n)$ avec $n\le N$.

$$\boxed{T=\Theta(N)}$$

### II.D — Optimisation de la réduction par moyenne locale

### Q12

#### Solution

Pour une image toute blanche, le dernier terme de la table atteint la somme maximale. Avec $N$ pixels, cette somme vaut $255N$.

$$S(H,W)=12\,750\,000\,000$$

Le plus grand entier codable sur 32 bits non signés est $2^{32}-1$, soit $4\,294\,967\,295$. **Le type `np.uint32` est insuffisant.**

### Q13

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

### Q14

#### Solution

Pour un bloc de coin $(I,J)$, la première différence de la ligne 8 somme la bande de colonnes du bloc sur les lignes d’indice inférieur à `I + ph`. La seconde somme les mêmes colonnes sur les lignes d’indice inférieur à `I`. Leur différence isole le bloc.

$$X=\sum_{i=I}^{I+\text{ph}-1}\sum_{j=J}^{J+\text{pw}-1}A(i,j)$$

Les deux sommes de bande sont ordonnées par inclusion, donc leur soustraction est non négative. On divise $X$ par le nombre de pixels du bloc et on arrondit au plus proche pour obtenir le pixel de sortie.

### Q15

#### Solution

Une fois `S` disponible, chaque case de sortie utilise quatre lectures dans la table et un nombre constant d’opérations.

$$\boxed{T=\Theta(n)}$$

### Q16

#### Solution

L’échantillonnage de `S` retient les lignes et colonnes qui délimitent les blocs. Pour les indices $i$ et $j$ où les expressions correspondantes sont définies, on a successivement

$$\mathrm{sred}[i,j]=S(i\,\text{ph},j\,\text{pw})$$

$$\mathrm{dc}[i,j]=\mathrm{sred}[i,j+1]-\mathrm{sred}[i,j]$$

$$\mathrm{dl}[i,j]=\mathrm{dc}[i+1,j]-\mathrm{dc}[i,j]$$

En posant $I=i\,\text{ph}$ et $J=j\,\text{pw}$, la substitution donne

$$\mathrm{dl}[i,j]=(S(I+\text{ph},J+\text{pw})-S(I+\text{ph},J))-(S(I,J+\text{pw})-S(I,J))$$

C’est exactement la valeur `X` de la première version au pixel $(i,j)$. Les deux fonctions divisent par `ph * pw`, arrondissent à l’entier le plus proche avec choix de l’entier pair à mi-distance et stockent en `np.uint8`. **Leurs tableaux de sortie sont identiques.**

### Q17

#### Solution

La table `S` est supposée fournie. La tranche `sred` est une vue de `S`, et les tableaux intermédiaires `dc`, `dl` et `d` contiennent chacun $\Theta(n)$ éléments.

| Version | Temps | Mémoire auxiliaire hors entrées et résultat |
| --- | --- | --- |
| `réductionSommation1` | $\Theta(n)$ | $\Theta(1)$ |
| `réductionSommation2` | $\Theta(n)$ | $\Theta(n)$ |

Le résultat commun aux deux méthodes occupe $\Theta(n)$ cases. Le stockage de `S`, si on le compte, ajoute $\Theta(N)$ cases dans les deux cas. **La seconde version vectorise les calculs dans NumPy**, ce qui réduit le coût des boucles interprétées, au prix de tableaux temporaires.

### II.E — Synthèse

### Q18

#### Solution

- **`procheVoisin`** convient à l’agrandissement et au redimensionnement à des dimensions quelconques. Il est économique, mais peut faire disparaître des détails et produire du repliement en réduction, car il ne prélève qu’un pixel par échantillon.
- **`moyenneLocale`** convient à une réduction ponctuelle lorsque $h$ divise $H$ et $w$ divise $W$. Elle agrège les pixels de chaque bloc, ce qui atténue les détails fins, avec un parcours de l’image et peu de mémoire auxiliaire.
- **`réductionSommation`** calcule les mêmes moyennes dans les mêmes conditions de divisibilité. Elle est intéressante quand la table est déjà disponible ou réutilisée pour plusieurs réductions de la même image. Sa construction coûte $\Theta(N)$ en temps et en mémoire, puis chaque réduction coûte $\Theta(n)$ en temps.

## Partie III — Sélection des images de la banque

### III.A — Quelques requêtes

### Q19

#### Solution

On exprime l’égalité des rapports par un produit croisé sur des entiers.

```sql
SELECT PH_id
FROM Photo
WHERE PH_haut > 0
  AND 3 * CAST(PH_larg AS BIGINT) = 4 * CAST(PH_haut AS BIGINT)
```

### Q20

#### Solution

On joint chaque photo à son auteur par l’identifiant de la personne.

```sql
SELECT COUNT(*) AS nombre_photos
FROM Photo AS p
JOIN Personne AS a ON a.PE_id = p.PH_auteur
WHERE a.PE_prenom IN ('Alice', 'Bernard')
```

### Q21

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

### Q22

#### Solution

Le couple formé par la photo et son auteur doit exister dans la table des présences.

```sql
SELECT a.PE_prenom, p.PH_id
FROM Photo AS p
JOIN Present AS r ON r.PH_id = p.PH_id
                  AND r.PE_id = p.PH_auteur
JOIN Personne AS a ON a.PE_id = p.PH_auteur
```

### Q23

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

### III.B — Internationalisation des mots-clés

### Q24

#### Solution

On retire `MC_texte` de `Motcle`. Sa clé `MC_id` identifie désormais le **concept commun à toutes ses traductions**. On ajoute une seule table.

| Nouvelle table | Colonnes et contraintes |
| --- | --- |
| `Traduction` | `MC_id`, clé étrangère vers `Motcle`. `langue`, code textuel de la langue. `libelle`, texte du mot dans cette langue. Les trois champs sont obligatoires. |
| Clé primaire | `(MC_id, langue)` |
| Unicité du vocabulaire | `(langue, libelle)` |

On enregistre un libellé par concept dans chaque langue proposée pour ce concept. L’unicité impose qu’un libellé dans une langue désigne un seul concept. Les traductions d’un concept pointent ainsi vers le même `MC_id` que celui utilisé par `Decrit`.

### Q25

#### Solution

```sql
SELECT d.PH_id
FROM Decrit AS d
JOIN Traduction AS t ON t.MC_id = d.MC_id
WHERE t.langue = 'en'
  AND t.libelle = 'mountain'
```

**Pour rechercher une traduction du même concept, seules les deux constantes du `WHERE` changent.**

## Partie IV — Placement des vignettes

### IV.A — Préparatifs

### Q26

#### Solution

La largeur cible vaut $pw$ et la hauteur vaut $ph$. Le plus proche voisin s’applique à ces dimensions, y compris quand elles ne divisent pas celles de la source.

```python
def initMosaïque(source, w, h, p):
    return procheVoisin(source, p * w, p * h)
```

### Q27

#### Solution

La conversion en `int` précède la soustraction et le cumul se fait en entier Python.

```python
def L1(a, b):
    distance = 0
    for niveau_a, niveau_b in zip(a.flat, b.flat):
        distance += abs(int(niveau_a) - int(niveau_b))
    return distance
```

### Q28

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

### IV.B — Méthode sans restriction du choix des vignettes

### Q29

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

### Q30

#### Solution

Le redimensionnement écrit $rn$ pixels. Sur chacun des $r$ pavés, on compare $q$ vignettes en $\Theta(n)$ par comparaison, puis on copie $n$ pixels. Comme la liste comporte au moins une vignette, le total est

$$\boxed{T=\Theta(rqn)}$$

### IV.C — Améliorations

### Q31

#### Solution

On parcourt les pavés ligne par ligne. Tant qu’une vignette inédite est disponible, on choisit celle qui minimise $L_1$ parmi les inédites. La mosaïque atteint ainsi **le maximum $\min(q,r)$ d’indices de vignettes distincts**.

Pour les réemplois, on mesure la distance entre deux positions de pavés par la distance de Chebyshev.

$$d_\infty((i,j),(u,v))=\max(|i-u|,|j-v|)$$

On fixe un seuil entier $d\ge 1$. Pour chaque vignette, on considère sa distance à l’occurrence précédente la plus proche, plafonnée à $d$. Une vignette sans occurrence à distance strictement inférieure à $d$ reçoit le score $d$. On maximise ce score, puis on choisit le plus petit $L_1$ parmi les ex æquo. Un réemploi respecte donc le seuil lorsque c’est possible avec les placements déjà réalisés. Si aucune vignette ne respecte le seuil, le choix maximise l’écart à sa plus proche occurrence.

### Q32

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

## Bilan

La table de sommation ramène le coût d’une moyenne rectangulaire à un nombre constant d’opérations après préparation. Les clés de la base servent à exprimer les critères sur les auteurs, les présences et les mots-clés. Le placement glouton atteint la diversité maximale en nombre d’indices et module leur réutilisation selon un seuil de distance.
