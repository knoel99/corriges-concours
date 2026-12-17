# Centrale-Supélec PC — Informatique commune 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |

## Présentation du sujet

L’épreuve de 3 heures, avec calculatrice autorisée, porte sur la réalisation d’une **photomosaïque**. Chacun des pavés de l’image source est remplacé par une petite image, la vignette. Les 32 questions traitent du codage des pixels (I), du redimensionnement (II), de la sélection des photographies en SQL (III) et du placement des vignettes (IV).

On utilise les imports du sujet, notamment `numpy as np` et `math`. Les dimensions sont strictement positives. Les opérations élémentaires et les accès à une case sont supposés de coût constant. Une image en niveaux de gris de largeur $w$ et de hauteur $h$ est un tableau de forme `(h, w)` et de type `np.uint8`.

## Partie I — Pixels et images

## I.A – Pixels

### Q1

#### Solution

Chaque composante admet $2^8$ valeurs. Les trois composantes se choisissent indépendamment, d’où $(2^8)^3$ triplets, soit **16 777 216 couleurs**.

### Q2

#### Solution

En synthèse additive, le blanc correspond au maximum des trois intensités.

```python
blanc = np.array([255, 255, 255], np.uint8)
```

### Q3

#### Solution

Avec la convention de l’énoncé, la conversion et les opérations entières sur huit bits non signés se font modulo 256. La division `/` donne un flottant.

- `a` vaut **24** après soustraction de 256 à 280.
- `b` vaut **240**, déjà représentable.
- `a+b` vaut **8**, reste de 264 modulo 256.
- `a-b` vaut **40**, reste de $-216$ modulo 256.
- `a//b` vaut **0**, quotient entier de 24 par 240.
- `a/b` vaut **0,1**.

Avec NumPy 2, `np.uint8(280)` lève dès la conversion une exception `OverflowError`. Pour reproduire la convention du sujet, on peut écrire `np.uint8(280 % 256)`.

### Q4

#### Solution

```python
def gris(p):
    return np.uint8(round(np.mean(p)))
```

`np.mean` calcule la moyenne sans additionner les trois valeurs sur huit bits. Son arrondi est compris entre 0 et 255, donc représentable en `np.uint8`.

## I.B – Images

### Q5

#### Solution

`source.shape` indique **3 000 lignes, 4 000 colonnes et trois composantes par pixel**. L’image mesure donc 4 000 × 3 000 pixels. Le pixel supérieur gauche, `source[0, 0]`, a pour intensités **144 en rouge, 191 en vert et 221 en bleu**, chacune codée sur un octet non signé.

### Q6

#### Solution

```python
def conversion(a):
    return np.uint8(a.mean(axis=2).round())
```

La moyenne sur l’axe 2 regroupe les trois composantes de chaque pixel. L’arrondi suivi de la conversion donne un tableau d’octets de forme **`(hauteur, largeur)`**.

## Partie II — Redimensionnement d’images

On note $N=HW$ le nombre de pixels de l’image initiale et $n=hw$ celui de l’image obtenue.

## II.A – Le contexte

### Q7

#### Solution

Pour une largeur imprimée $L$ en millimètres et une résolution $\rho$ en pixels par millimètre, la largeur totale vaut $L\rho$. Elle est ici de $2\,000\times 10$ pixels, à répartir sur 40 vignettes.

$$
w=\frac{L\rho}{40}
$$

$$
h=\frac{3w}{4}
$$

Une vignette mesure donc **500 × 375 pixels**. En multipliant chaque dimension par 40, on obtient une photomosaïque de **20 000 × 15 000 pixels**, soit 300 millions de pixels.

## II.B – Algorithme d’interpolation au plus proche voisin

### Q8

#### Solution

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

La division entière réalise la partie entière prescrite. L’inégalité $i<h$ donne $iH/h<H$, donc l’indice de ligne est compris entre 0 et $H-1$. De même, l’indice de colonne est compris entre 0 et $W-1$.

### Q9

#### Solution

Chacun des $hw$ pixels de sortie demande un nombre constant d’opérations. Le temps de calcul est **$\Theta(n)$**.

## II.C – Algorithme de réduction par moyenne locale

### Q10

#### Solution

Les pas $p_h=H/h$ et $p_w=W/w$ sont entiers. Les deux boucles énumèrent les coins supérieurs gauches de blocs disjoints de $p_h$ lignes et $p_w$ colonnes qui recouvrent `A`. **La moyenne arrondie de chaque bloc** est placée dans la case de sortie d’indices `I // ph, J // pw`.

### Q11

#### Solution

Chaque moyenne parcourt $p_h p_w$ pixels. Sur les $hw$ blocs, le nombre de pixels lus est

$$
hw\,p_h p_w=HW.
$$

Le coût des écritures est linéaire en $n$, avec $n\le N$. La complexité temporelle est donc **$\Theta(N)$**.

## II.D – Optimisation de la réduction par moyenne locale

### Q12

#### Solution

La somme maximale est atteinte en `S[H, W]` pour une image blanche.

$$
S_{\max}=255N
$$

Pour 50 millions de pixels, elle vaut **12 750 000 000**. Le plus grand entier non signé sur 32 bits, $2^{32}-1$, vaut 4 294 967 295. **`np.uint32` est insuffisant.** On choisit `np.uint64`.

### Q13

#### Solution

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

Après l’ajout de `A[i, j]`, `ligne` somme les colonnes 0 à $j$ incluses de la ligne $i$. La case `S[i, j + 1]` somme les mêmes colonnes sur les lignes précédentes. Leur somme donne exactement `S[i + 1, j + 1]`. La première ligne et la première colonne, relatives à des rectangles vides, restent nulles. Le calcul est donc correct de proche en proche sur les lignes.

Initialiser $(H+1)(W+1)$ cases puis effectuer un nombre constant d’opérations par pixel demande un temps **$\Theta(N)$**.

### Q14

#### Solution

Les dimensions de la sortie divisent celles de l’entrée, conformément aux quotients entiers $H/h$ et $W/w$ et au code. Pour le bloc de coin $(I,J)$, la somme des $p_w$ colonnes du bloc sur les $t$ premières lignes vaut

$$
B(t)=S(t,J+p_w)-S(t,J).
$$

La différence des deux bandes élimine toutes les lignes précédant le bloc.

$$
\boxed{X=B(I+p_h)-B(I)}
$$

On obtient la somme des pixels du bloc avec quatre lectures de `S`. Les soustractions ainsi groupées restent positives ou nulles. La division par $p_h p_w$ puis l’arrondi donnent **la même moyenne locale qu’en Q10**.

### Q15

#### Solution

La table est fournie. Le coût par bloc est constant, indépendamment de son aire, d’où **$\Theta(n)$** pour la réduction. Si l’on construit aussi la table, le coût total est **$\Theta(N)$** pour une réduction.

### Q16

#### Solution

La tranche `sred` retient les frontières des blocs, y compris les indices $H$ et $W$. Elle est de forme `(h + 1, w + 1)`.

$$
\mathrm{sred}[i,j]=S(i p_h,j p_w)
$$

Les deux tranches de colonnes sont décalées d’un indice. Leur différence, de forme `(h + 1, w)`, donne les sommes de bandes.

$$
\mathrm{dc}[i,j]=\mathrm{sred}[i,j+1]-\mathrm{sred}[i,j]
$$

En procédant ensuite sur les lignes, on obtient les sommes de blocs dans un tableau de forme `(h, w)`.

$$
\mathrm{dl}[i,j]=\mathrm{dc}[i+1,j]-\mathrm{dc}[i,j].
$$

Pour $I=i p_h$ et $J=j p_w$, les deux termes de la dernière différence sont les deux bandes de Q14. Ainsi `dl[i, j]` vaut exactement `X`. La division par l’aire, l’arrondi à l’entier le plus proche et la conversion en octets sont identiques dans les deux versions. **Les deux images coïncident pixel par pixel.**

### Q17

#### Solution

Les coûts suivants excluent les entrées `A` et `S`.

- **Version 1.** Les $n$ blocs sont traités en temps $\Theta(n)$ avec un nombre constant de variables scalaires. La mémoire auxiliaire hors résultat est en $\Theta(1)$.
- **Version 2.** `sred` est une vue. `dc` contient $(h+1)w$ éléments, puis `dl`, `d` et l’arrondi en contiennent chacun $n$. Le temps et la mémoire auxiliaire sont en $\Theta(n)$.
- **Résultat compris**, les deux versions allouent une mémoire en $\Theta(n)$.

En comptant aussi la table et l’image initiale, les deux occupations totales sont en $\Theta(N)$.

**La seconde version est vectorisée.** Les boucles sur les pixels sont exécutées par NumPy, ce qui réduit généralement le temps effectif au prix de tableaux intermédiaires.

## II.E – Synthèse

### Q18

#### Solution

- **`procheVoisin`** accepte un agrandissement comme une réduction, même avec des rapports non entiers. Son coût est en $\Theta(n)$. En agrandissement, il produit des blocs de pixels identiques. En réduction, il peut manquer des détails fins.
- **`moyenneLocale`** convient à une réduction ponctuelle par facteurs entiers. Elle tient compte de tous les pixels, atténue les variations fines et coûte $\Theta(N)$ sans table supplémentaire.
- **`réductionSommation`** donne les mêmes moyennes pour les mêmes facteurs entiers. Elle est intéressante pour plusieurs réductions de la même image. La table coûte $\Theta(N)$ en temps et en mémoire, puis chaque réduction coûte un temps proportionnel à sa taille de sortie.

Pour $k$ réductions, la moyenne directe coûte $\Theta(kN)$. Si les sorties comportent respectivement $n_1,\ldots,n_k$ pixels, le coût avec une seule construction de la table est

$$
T=\Theta(N+n_1+\cdots+n_k).
$$

## Partie III — Sélection des images de la banque

## III.A – Quelques requêtes

### Q19

#### Solution

Pour des dimensions positives, le rapport largeur sur hauteur vaut $4/3$ exactement quand le triple de la largeur égale le quadruple de la hauteur. On évite ainsi toute division entière.

```sql
SELECT PH_id
FROM Photo
WHERE 3 * PH_larg = 4 * PH_haut;
```

### Q20

#### Solution

```sql
SELECT COUNT(*)
FROM Photo AS ph
JOIN Personne AS pe ON pe.PE_id = ph.PH_auteur
WHERE pe.PE_prenom IN ('Alice', 'Bernard');
```

La jointure sur la clé de l’auteur donne au plus une ligne par photo. **Chaque photo retenue est comptée une seule fois.**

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

`Decrit` relie chaque photo à ses mots-clés. La borne est le début de 2006, exclu. `DISTINCT` évite les doublons si plusieurs identifiants de mots-clés portent le même texte.

### Q22

#### Solution

```sql
SELECT pe.PE_prenom, ph.PH_id
FROM Photo AS ph
JOIN Present AS pr ON pr.PH_id = ph.PH_id
                  AND pr.PE_id = ph.PH_auteur
JOIN Personne AS pe ON pe.PE_id = ph.PH_auteur;
```

Le couple **(auteur, photographie)** doit figurer dans `Present`. Sa clé composée garantit l’unicité de cette présence.

### Q23

#### Solution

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

Le premier ensemble impose **exactement deux personnes distinctes** grâce à la clé de `Present`. Les deux autres imposent les présences d’Alice et de Bernard. En Q20 comme ici, les prénoms sont les seuls critères d’identité fournis. Pour distinguer des homonymes, il faudrait les identifiants des intéressés.

## III.B – Internationalisation des mots-clés

### Q24

#### Solution

On sépare **la notion** et **sa désignation dans chaque langue**.

- La table `Motcle` ne conserve que la clé primaire entière `MC_id` de la notion. On en retire `MC_texte`.
- On crée `Traduction` avec trois colonnes obligatoires. `MC_id` est un entier qui référence `Motcle(MC_id)`. Le code `langue` est de type `CHAR(2)` et le libellé `MC_texte` de type `VARCHAR(30)`.

La clé primaire de `Traduction` est `(MC_id, langue)`. On impose aussi l’unicité de `(langue, MC_texte)` et l’on renseigne une traduction de chaque notion dans chaque langue prise en charge.

`Decrit` continue d’associer les photos à `MC_id`. Les traductions d’une même notion renvoient donc **au même ensemble de photographies**.

### Q25

#### Solution

```sql
SELECT d.PH_id
FROM Decrit AS d
JOIN Traduction AS t ON t.MC_id = d.MC_id
WHERE t.langue = 'en'
  AND t.MC_texte = 'mountain';
```

Pour la recherche en français, seules les constantes de `WHERE` deviennent `'fr'` et `'montagne'`.

## Partie IV — Placement des vignettes

## IV.A – Préparatifs

### Q26

#### Solution

La grille compte $p$ vignettes par ligne et par colonne. Le plus proche voisin convient aussi en cas d’agrandissement.

```python
def initMosaïque(source, w, h, p):
    return procheVoisin(source, p * w, p * h)
```

Le tableau obtenu est de forme **`(p * h, p * w)`**. L’homothétie suppose que la source et les vignettes ont le même rapport largeur sur hauteur.

### Q27

#### Solution

```python
def L1(a, b):
    total = 0
    for x, y in zip(a.flat, b.flat):
        total += abs(int(x) - int(y))
    return total
```

Les deux parcours suivent le même ordre. Les conversions en entiers Python ont lieu **avant la soustraction**. Les différences sont ainsi exactes de $-255$ à 255. Le cumul, qui peut atteindre $255hw$, est lui aussi un entier Python.

### Q28

#### Solution

On suppose la liste de vignettes non vide et toutes les vignettes de même forme que le pavé.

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

Après chaque étape, `indice` désigne la première vignette de distance minimale parmi celles examinées. **La liste reste inchangée.**

## IV.B – Méthode sans restriction du choix des vignettes

### Q29

#### Solution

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

`pavé` est une vue sur la nouvelle image. Les pavés sont disjoints, donc **chaque choix porte sur les pixels d’origine de la source redimensionnée**. Toutes les vignettes restent disponibles.

### Q30

#### Solution

L’initialisation traite $rn$ pixels. Pour chacun des $r=p^2$ pavés, on calcule $q$ distances en temps $\Theta(n)$ chacune.

La recherche du minimum demande $q-1$ comparaisons par pavé et la copie de la vignette retenue écrit $n$ pixels. Pour $q\ge 1$, le temps total est donc

$$
\boxed{T(r,q,n)=\Theta(rqn)}
$$

## IV.C – Améliorations

### Q31

#### Solution

On distingue les vignettes par leur indice. On répartit les pavés en **$m=\min(q,p^2)$ groupes non vides**, avec une vignette différente par groupe. C’est le maximum possible de vignettes distinctes.

On mesure l’écart entre deux cases de la grille en unités de pavé par

$$
D=\max\bigl(|\Delta i|,|\Delta j|\bigr).
$$

Posons $s=\lfloor\sqrt m\rfloor$. Le décalage entre lignes vaut $b=s$ si $m\le s(s+1)$. Sinon, on prend $b=s+1$. Le groupe de la case $(i,j)$ est

$$
\boxed{c(i,j)=(bi+j)\bmod m}
$$

Avec cinq vignettes et quatre pavés par côté, les numéros de groupe forment la grille suivante.

$$
C=\begin{pmatrix}0&1&2&3\\2&3&4&0\\4&0&1&2\\1&2&3&4\end{pmatrix}
$$

**Tous les groupes apparaissent.** Sur les $b$ premières colonnes, les nombres $bi+j$ parcourent les entiers de 0 à $pb-1$.

- Si $m$ est un carré, $b=s$ et $p\ge s$.
- Sinon, $p\ge s+1$ et le choix du décalage assure $m\le b(s+1)$.

Dans les deux cas, $b\le p$ et $pb\ge m$. La grille contient donc tous les restes modulo $m$.

**Deux occurrences d’une même vignette sont espacées d’au moins $s$ cases** pour la distance choisie. En effet, si les deux écarts absolus sont au plus $s-1$, alors

$$
|b\Delta i+\Delta j|\le (b+1)(s-1).
$$

Pour $b=s$, la borne vaut $s^2-1$ et reste strictement inférieure à $m$. Dans l’autre cas, elle vaut $s(s+1)-2$ alors que $m>s(s+1)$.

Pour un même groupe, $b\Delta i+\Delta j$ est un multiple de $m$. Sa valeur absolue étant strictement inférieure à $m$, il est nul. Alors $\Delta j$ est un multiple de $b$ de valeur absolue strictement inférieure à $b$. Les deux écarts sont donc nuls.

Si $q<p^2$, un carré de côté $s+1$ tient dans la grille et contient plus de cases que de vignettes disponibles. Une répétition y est inévitable. **L’écart minimal garanti est donc optimal** pour cette distance.

Pour préserver la ressemblance, on traite les groupes par numéro croissant. À chacun, on affecte la vignette encore libre qui minimise la somme des distances $L_1$ à ses pavés. Ce choix glouton ne garantit pas le minimum global de l’erreur visuelle.

### Q32

#### Solution

`pas` représente le décalage de Q31. `groupes[c]` contient les coins supérieurs gauches, en pixels, des pavés du groupe `c`. `libres` contient les indices encore disponibles. `coûtGroupe` évalue l’erreur totale commise en plaçant une même vignette sur le groupe. Aucun paramètre supplémentaire n’est nécessaire.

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

Les variables `minimum` et `choix` conservent le plus petit coût rencontré et l’indice correspondant. Chaque groupe est rempli une seule fois, après comparaison sur des pavés encore intacts. Comme $m\le q$, il reste toujours au moins un candidat. **La mosaïque utilise exactement $m$ indices différents**, sans modification de la banque. Avec une seule vignette, les répétitions sont imposées. Dès que la banque offre au moins deux indices et que la grille a plusieurs cases, deux voisins par un côté ont des groupes distincts, car ni 1 ni le décalage ne sont alors multiples de $m$.

## Bilan

Une vignette de **500 × 375 pixels** permet l’impression demandée. La table de sommation ramène une réduction par moyenne à un temps proportionnel au nombre de pixels de sortie dès que la table est disponible. Le modèle multilingue conserve les associations entre photos et notions. Enfin, le placement libre minimise séparément chaque erreur locale en temps $\Theta(rqn)$ pour toute l’image. Le placement par groupes garantit la diversité maximale et contrôle l’espacement des répétitions.
