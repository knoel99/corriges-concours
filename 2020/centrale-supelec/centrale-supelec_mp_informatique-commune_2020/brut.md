# Centrale-Supélec MP — Informatique commune 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |

## Présentation du sujet

L’épreuve de trois heures, avec calculatrice, porte sur la construction d’une **photomosaïque**. On découpe une image source en pavés. À chaque pavé, on substitue une vignette de mêmes dimensions choisie dans une banque d’images.

Les 32 questions portent sur le codage des pixels (I), le redimensionnement (II), la sélection des photographies en SQL (III) et le placement des vignettes (IV). On suppose les dimensions strictement positives et on utilise `import numpy as np` comme dans le sujet.

## Partie I — Pixels et images

Une image en niveaux de gris de largeur $w$ et de hauteur $h$ est un tableau `np.uint8` de forme `(h, w)`. Une image RGB possède un troisième axe pour les composantes de couleur.

## I.A – Pixels

### Q1

#### Solution

Chacune des trois composantes peut prendre $2^8$ valeurs indépendamment des autres. Le nombre de triplets RGB est donc

$$
C=(2^8)^3
$$

$$
\boxed{C=16\,777\,216}
$$

### Q2

#### Solution

Le blanc correspond à l’intensité maximale sur les trois canaux.

```python
blanc = np.array([255, 255, 255], dtype=np.uint8)
```

### Q3

#### Solution

Dans le modèle de l’énoncé, les résultats entiers sur 8 bits non signés sont réduits modulo 256. On obtient **les six valeurs suivantes**.

| Expression | Calcul | Valeur |
|---|---|---|
| `a` | $280-256$ | `24` |
| `b` | $240$ | `240` |
| `a+b` | $264-256$ | `8` |
| `a-b` | $-216+256$ | `40` |
| `a//b` | $\lfloor 24/240\rfloor$ | `0` |
| `a/b` | quotient flottant de 24 par 240 | `0.1` |

Sur les versions de NumPy qui refusent la conversion directe de 280 en `uint8`, `np.uint8(280 % 256)` reproduit la convention du sujet.

### Q4

#### Solution

```python
def gris(p):
    return np.uint8(round(np.mean(p)))
```

`np.mean` calcule la moyenne des trois octets en virgule flottante, sans débordement. Son arrondi appartient à l’intervalle $[0,255]$ et peut donc être converti en `np.uint8`.

## I.B – Images

### Q5

#### Solution

`source.shape` indique **3 000 lignes, 4 000 colonnes et trois composantes par pixel**, soit une image de 4 000 × 3 000 pixels. Le pixel supérieur gauche `source[0, 0]` contient, dans l’ordre, 144 de rouge, 191 de vert et 221 de bleu, chaque intensité étant codée sur un octet.

### Q6

#### Solution

```python
def conversion(a):
    return a.mean(axis=2).round().astype(np.uint8)
```

La moyenne sur l’axe 2 remplace chaque triplet RGB par un scalaire. L’arrondi puis la conversion donnent un tableau d’octets de forme **`(h, w)`**.

## Partie II — Redimensionnement d’images

L’image initiale `A` contient $N=HW$ pixels. L’image de sortie `a` en contient $n=hw$.

## II.A – Le contexte

### Q7

#### Solution

La largeur imprimée est de 2 000 mm à 10 pixels par millimètre. Les 40 vignettes d’une ligne se partagent cette largeur. Le rapport largeur sur hauteur vaut $4/3$.

$$
w=\frac{2\,000\times 10}{40}
$$

$$
h=\frac{3w}{4}
$$

Il faut donc des **vignettes de 500 × 375 pixels**. Avec 40 lignes et 40 colonnes, la **photomosaïque mesure 20 000 × 15 000 pixels**.

## II.B – Algorithme d’interpolation au plus proche voisin

### Q8

#### Solution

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

Les quotients entiers donnent les parties entières prescrites. Comme $i<h$, la ligne calculée est strictement inférieure à $H$. De même, la colonne est strictement inférieure à $W$.

### Q9

#### Solution

Chaque pixel de sortie demande un nombre constant d’opérations d’indexation et d’affectation. Les deux boucles parcourent exactement $hw$ pixels. Le temps d’exécution est donc **$\Theta(n)$**.

## II.C – Algorithme de réduction par moyenne locale

### Q10

#### Solution

On pose $p_h=H/h$ et $p_w=W/w$, tous deux entiers. Les pas `ph` et `pw` découpent `A` en $hw$ blocs disjoints de même taille. Pour le bloc d’origine `(I, J)`, `moyenneLocale` écrit en `(I // ph, J // pw)` **la moyenne arrondie de ses pixels**. Les blocs recouvrent toute l’image.

### Q11

#### Solution

La tranche est une vue, mais `np.mean` parcourt les $p_hp_w$ pixels du bloc. Le nombre total de pixels lus vérifie

$$
hw\,p_hp_w=HW
$$

Les $n$ arrondis et écritures n’augmentent pas l’ordre de grandeur puisque $n\leq N$. La complexité temporelle est **$\Theta(N)$**.

## II.D – Optimisation de la réduction par moyenne locale

### Q12

#### Solution

La case `S[H, W]` contient la somme de tous les pixels. Pour une image de 50 millions de pixels, le maximum est atteint lorsque tous les pixels sont blancs.

$$
S_{\max}=255N
$$

$$
S_{\max}=12\,750\,000\,000
$$

Un entier `np.uint32` est limité à $2^{32}-1$, soit 4 294 967 295. **Ce type est insuffisant.** Il faut au moins 34 bits non signés. On choisit `np.uint64`.

### Q13

#### Solution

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

La première ligne et la première colonne sont nulles. Après l’ajout de `A[i, j]`, `cumul` est la somme des $j+1$ premiers pixels de la ligne $i$. La case `S[i, j + 1]` contient déjà la somme des mêmes colonnes sur les $i$ lignes précédentes. Leur addition donne exactement `S[i + 1, j + 1]`. L’initialisation et les $HW$ mises à jour prennent au total un temps **$\Theta(N)$**.

### Q14

#### Solution

On conserve les pas entiers de Q10. Pour le bloc d’origine $(I,J)$, la différence suivante somme les colonnes du bloc sur les $\ell$ premières lignes.

$$
B(\ell)=S(\ell,J+p_w)-S(\ell,J)
$$

En retranchant les lignes situées au-dessus du bloc, on obtient sa somme exacte

$$
\boxed{X=B(I+p_h)-B(I)}
$$

Les deux différences de colonnes puis la différence de lignes sont positives ou nulles. `réductionSommation1` divise $X$ par $p_hp_w$ et arrondit. Elle produit ainsi **la même moyenne locale avec quatre lectures de la table**.

### Q15

#### Solution

La table étant fournie, chacun des $n$ blocs demande un temps constant. La réduction prend **$\Theta(n)$**. Si l’on doit aussi construire la table, le temps total de cette première réduction est **$\Theta(N+n)$**, donc linéaire en $N$.

### Q16

#### Solution

Les bornes de tranche `H+1` et `W+1` permettent d’inclure la dernière ligne et la dernière colonne de `S`. La vue `sred` est de forme `(h + 1, w + 1)` et vérifie

$$
\mathrm{sred}[i,j]=S(ip_h,jp_w)
$$

La première différence donne un tableau `dc` de forme `(h + 1, w)`.

$$
\mathrm{dc}[i,j]=S(ip_h,(j+1)p_w)-S(ip_h,jp_w)
$$

Pour le bloc d’origine $I=ip_h$ et $J=jp_w$, cette valeur est $B(I)$ au sens de Q14. La seconde différence a pour forme `(h, w)`.

$$
\mathrm{dl}[i,j]=\mathrm{dc}[i+1,j]-\mathrm{dc}[i,j]
$$

On retrouve donc $B(I+p_h)-B(I)$, exactement le `X` de la première version. La division par l’effectif, l’arrondi à l’entier le plus proche et la conversion en octets sont identiques. **Les deux versions coïncident en chaque pixel.**

### Q17

#### Solution

| Coût, table déjà calculée | `réductionSommation1` | `réductionSommation2` |
|---|---|---|
| Temps | $\Theta(n)$ | $\Theta(n)$ |
| Mémoire auxiliaire hors entrées et sortie | $\Theta(1)$ | $\Theta(n)$ |
| Mémoire de la sortie | $\Theta(n)$ | $\Theta(n)$ |

La première version ne conserve que quelques scalaires en plus du résultat. Dans la seconde, `sred` est une vue, mais `dc`, `dl` et `d` sont des tableaux temporaires de taille proportionnelle à $n$. En comptant l’image initiale et la table, les deux occupations totales sont en $\Theta(N+n)$.

**La seconde version est vectorisée.** NumPy exécute les boucles élémentaires en code compilé, ce qui réduit généralement le temps effectif au prix des tableaux intermédiaires.

## II.E – Synthèse

### Q18

#### Solution

- **`procheVoisin`** accepte tout agrandissement ou toute réduction en temps $\Theta(n)$. Il peut répéter des pixels à l’agrandissement et faire disparaître des détails à la réduction.
- **`moyenneLocale`** convient à une réduction ponctuelle par facteurs entiers. Elle utilise tous les pixels, atténue les variations rapides et ne nécessite aucune table. Son coût est en $\Theta(N)$.
- **`réductionSommation`** donne la même image pour ces facteurs entiers. Elle convient aux réductions répétées d’une même source si l’on peut stocker la table en $\Theta(N)$ cases. Pour $k$ sorties de tailles $n_1,\ldots,n_k$, le coût total est en $\Theta(N+n_1+\cdots+n_k)$. Les moyennes directes demanderaient $\Theta(kN)$ opérations.

## Partie III — Sélection des images de la banque

`Photo.PH_auteur` identifie le photographe. Les associations `Present` et `Decrit` relient chaque cliché respectivement aux personnes représentées et aux mots-clés.

## III.A – Quelques requêtes

### Q19

#### Solution

Les hauteurs étant positives, un produit en croix permet de tester le rapport exact sans division entière.

```sql
SELECT PH_id
FROM Photo
WHERE 3 * PH_larg = 4 * PH_haut;
```

### Q20

#### Solution

On joint chaque photographie à son auteur. Comme `PE_id` est une clé primaire, chaque photo retenue est comptée une fois.

```sql
SELECT COUNT(*) AS nombre
FROM Photo AS ph
JOIN Personne AS pe ON pe.PE_id = ph.PH_auteur
WHERE pe.PE_prenom IN ('Alice', 'Bernard');
```

Le filtre retient tous les auteurs portant l’un de ces prénoms. En cas d’homonymie, il faudrait les identifiants des deux personnes visées pour les isoler.

### Q21

#### Solution

```sql
SELECT DISTINCT ph.PH_id, ph.PH_date
FROM Photo AS ph
JOIN Decrit AS d ON d.PH_id = ph.PH_id
JOIN Motcle AS m ON m.MC_id = d.MC_id
WHERE ph.PH_date < '2006-01-01'
  AND m.MC_texte = 'surf';
```

La borne exclut le 1er janvier 2006 dès minuit. `DISTINCT` évite de répéter une photo si plusieurs identifiants de mot-clé portent le même texte.

### Q22

#### Solution

Une ligne de `Present` doit correspondre **à la fois à la photographie et à son auteur**.

```sql
SELECT pe.PE_prenom, ph.PH_id
FROM Photo AS ph
JOIN Personne AS pe ON pe.PE_id = ph.PH_auteur
JOIN Present AS pr ON pr.PH_id = ph.PH_id
                  AND pr.PE_id = ph.PH_auteur;
```

### Q23

#### Solution

On prend l’intersection de trois ensembles d’identifiants de photos, ceux des clichés montrant Alice, ceux des clichés montrant Bernard et ceux des clichés montrant exactement deux personnes.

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

La clé composée de `Present` interdit de compter deux fois une même personne sur une photo. Le décompte porte sur **toutes les présences**, ce qui exclut tout tiers. La réserve sur les homonymes de Q20 s’applique aussi ici.

## III.B – Internationalisation des mots-clés

### Q24

#### Solution

On identifie chaque notion indépendamment de la langue. Seules deux tables sont à décrire.

- **`Motcle`** conserve `MC_id`, entier et clé primaire. On déplace `MC_texte` dans la nouvelle table.
- **`Traduction`** possède trois colonnes obligatoires, `MC_id` (entier, clé étrangère vers `Motcle`), `langue` (`CHAR(2)`) et `MC_texte` (`VARCHAR(30)`). Sa clé primaire est `(MC_id, langue)`. On impose aussi l’unicité de `(langue, MC_texte)` pour que chaque libellé désigne une seule notion dans sa langue.

Chaque notion reçoit un libellé dans chaque langue prise en charge. Les traductions « montagne » et « mountain » partagent donc un seul `MC_id`. **`Decrit` reste inchangée** et rattache les photos à cet identifiant commun.

### Q25

#### Solution

```sql
SELECT d.PH_id
FROM Decrit AS d
JOIN Traduction AS t ON t.MC_id = d.MC_id
WHERE t.langue = 'en'
  AND t.MC_texte = 'mountain';
```

Remplacer les deux constantes par `'fr'` et `'montagne'` sélectionne le même identifiant de notion, donc le même ensemble de photographies.

## Partie IV — Placement des vignettes

La mosaïque compte $p$ vignettes par côté. On dispose d’une liste non vide de vignettes en niveaux de gris, toutes de mêmes dimensions.

## IV.A – Préparatifs

### Q26

#### Solution

Chaque côté contient $p$ vignettes. La largeur finale est $pw$ et la hauteur finale $ph$. Le plus proche voisin s’applique même si la source doit être agrandie.

```python
def initMosaïque(source, w, h, p):
    return procheVoisin(source, p * w, p * h)
```

### Q27

#### Solution

```python
def L1(a, b):
    distance = 0
    for x, y in zip(a.flat, b.flat):
        distance += abs(int(x) - int(y))
    return distance
```

Les deux parcours associent les pixels homologues. Les conversions en entiers Python ont lieu **avant la soustraction**. Les différences signées, leurs valeurs absolues et la somme sont ainsi calculées sans débordement.

### Q28

#### Solution

Le premier élément de la liste fournit à la fois une distance initiale et l’indice qui la réalise.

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

Après chaque étape, `meilleur` est l’indice du premier minimum parmi les vignettes parcourues. Le test strict conserve cet indice en cas d’égalité. **La liste reste intacte.**

## IV.B – Méthode sans restriction du choix des vignettes

### Q29

#### Solution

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

Chaque tranche `pavé` est une vue sur la nouvelle image. Les tranches sont disjointes et la recouvrent. Ainsi chaque comparaison se fait sur le pavé source encore intact, puis l’affectation remplit exactement ce pavé.

### Q30

#### Solution

On a $r=p^2$ pavés de $n=hw$ pixels et $q$ vignettes disponibles. L’initialisation par plus proche voisin coûte $\Theta(rn)$.

Pour chaque pavé, les $q$ distances coûtent $\Theta(qn)$ et la copie coûte $\Theta(n)$. Puisque la banque est non vide, le temps total est

$$
\boxed{T(n,r,q)=\Theta(rqn)}
$$

## IV.C – Améliorations

### Q31

#### Solution

On identifie les vignettes par leurs indices dans la banque, supposée sans doublons. On parcourt les pavés ligne par ligne et on garde pour chaque indice $k$ la liste $P_k$ de ses positions déjà occupées.

1. Tant qu’il existe des vignettes inutilisées, on choisit parmi elles celle de plus petite distance $L_1$ au pavé. Les $\min(q,r)$ premiers placements sont donc distincts. **Ce nombre est maximal**, puisqu’il n’y a que $q$ vignettes et $r$ places.
2. Ensuite, on fixe une distance souhaitée $d$ en pas de grille. Pour le pavé $(i,j)$, on mesure l’éloignement de chaque vignette par rapport à son occurrence la plus proche, en plafonnant le carré de la distance à $d^2$.

$$
E_k=\min\left(d^2,\min_{(u,v)\in P_k}\big((i-u)^2+(j-v)^2\big)\right)
$$

On retient les indices de score maximal, puis celui de plus petite distance $L_1$ au pavé. Si le seuil est réalisable, toutes les vignettes suffisamment éloignées sont en concurrence. Sinon, on maximise la distance à l’occurrence la plus proche.

Avec $d=2$, les huit cases voisines sont à éviter. Dans le parcours choisi, au plus quatre d’entre elles sont déjà remplies, trois sur la ligne précédente et une à gauche. Dès que la banque contient au moins cinq vignettes, une vignette au moins respecte donc le seuil à chaque placement. **La décision est locale** et ne garantit pas un espacement optimal sur la grille entière.

### Q32

#### Solution

La fonction `candidats` renvoie les indices admissibles pour la case `(i, j)`. `positions[k]` mémorise $P_k$, `neufs` les indices encore inutilisés et `écarts[k]` le score $E_k$. Le paramètre `d` est un entier strictement positif. Pour chaque position antérieure `(u, v)`, `carré` mesure le carré de sa distance à la case courante.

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

`sélection` contient les références aux vignettes admissibles. `t` est un indice dans cette sélection et `k` l’indice correspondant dans la banque. L’ajout final met à jour l’historique du seul indice retenu. Pour $q\geq 1$, il existe toujours au moins un candidat, même si le seuil est irréalisable.

## Bilan

Le format d’impression exige **1 600 vignettes de 500 × 375 pixels**. Un seul parcours de la source suffit à construire la table de sommation. Chaque réduction par facteurs entiers coûte ensuite un temps proportionnel à la taille de la sortie. La sélection SQL repose sur les identifiants des photos, des personnes et des notions. Le placement libre coûte **$\Theta(rqn)$**. La variante améliorée atteint **$\min(q,r)$ vignettes différentes** et espace les réutilisations selon les possibilités de chaque placement.
