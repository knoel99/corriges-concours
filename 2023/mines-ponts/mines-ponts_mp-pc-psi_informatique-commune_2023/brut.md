# Mines-Ponts MP-PC-PSI — Informatique commune 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/92a39347d1d3d71add420842dcbdd2ab937e999d#diff-e278375448ce4bf11c76c0c035be1fa9d3f27ca5dd157cc824642651164f41c3) |

## Présentation du sujet

L’épreuve dure 2 heures et comporte 26 questions en six parties. Elle suit la composition d’un texte : identification d’un glyphe, recherche dans une base de polices en SQL, transformation de listes de points en Python, tracé en pixels, affichage de mots et justification d’un paragraphe. Les fonctions fournies par le sujet, notamment `glyphe`, `trace_quadrant_est` et `cout`, sont supposées disponibles.

## Partie I — Préambule

### Q1
#### Solution

Le chiffre 1 de $(100)_{16}$ a pour poids $16^2$. Le chèque vaut donc 256 cents. En divisant par les 100 cents d’un dollar, on obtient **2,56 dollars**.

### Q2
#### Solution

Croquis dans le repère du glyphe, non à l’échelle :

```text
              x = 0     x = 0,25
 y = 1,25                   •

 y = 1                      │
 y = 0                      │
                            │
 y = -1         ────────────┘
```

La première multi-ligne descend de $(0{,}25;1)$ à $(0{,}25;-1)$ puis rejoint $(0;-1)$. La seconde est un point isolé en $(0{,}25;1{,}25)$. Il s’agit d’un **j minuscule**.

## Partie II — Gestion de polices de caractères vectorielles

### Q3
#### Solution

```sql
SELECT COUNT(*)
FROM Glyphe
WHERE groman = TRUE;
```

### Q4
#### Solution

```sql
SELECT g.gdesc
FROM Glyphe AS g
JOIN Caractere AS c ON c.code = g.code
JOIN Police AS p ON p.pid = g.pid
WHERE c.car = 'A'
  AND p.pnom = 'Helvetica'
  AND g.groman = FALSE;
```

La question porte sur **A majuscule** : l’appel paramétré correspondant est `glyphe("A", "Helvetica", False)`, et non l’appel avec `"a"` indiqué ensuite dans le sujet.

### Q5
#### Solution

```sql
SELECT f.fnom, COUNT(p.pid) AS nombre_polices
FROM Famille AS f
JOIN Police AS p ON p.fid = f.fid
GROUP BY f.fid, f.fnom
ORDER BY f.fnom ASC;
```

La jointure interne exclut les familles sans police. Chaque police figure une fois dans le groupe de sa famille.

## Partie III — Manipulation de descriptions vectorielles de glyphes

### Q6
#### Solution

```python
def points(v):
    resultat = []
    for ligne in v:
        for p in ligne:
            resultat.append(p)
    return resultat
```

La liste contient les points dans l’ordre de parcours, avec leurs répétitions éventuelles.

### Q7
#### Solution

```python
def dim(l, n):
    return [u[n] for u in l]
```

### Q8
#### Solution

```python
def largeur(v):
    xs = dim(points(v), 0)
    return max(xs) - min(xs)
```

Les extrémités des segments suffisent pour déterminer les abscisses extrêmes. La liste `xs` n’est pas vide.

### Q9
#### Solution

```python
def obtention_largeur(police):
    resultat = []
    for c in "abcdefghijklmnopqrstuvwxyz":
        for roman in (True, False):
            resultat.append(largeur(glyphe(c, police, roman)))
    return resultat
```

On obtient **52 largeurs**, les deux variantes de chaque lettre étant consécutives, romane d’abord.

### Q10
#### Solution

```python
def transforme(f, v):
    return [[f(p) for p in ligne] for ligne in v]
```

Chaque multi-ligne conserve son nombre de points et leur ordre.

### Q11
#### Solution

Chaque point $(x,y)$ devient $(0{,}5x,y)$. Les écarts horizontaux sont divisés par deux et les ordonnées sont inchangées : **le glyphe est deux fois moins large, à hauteur égale**.

### Q12
#### Solution

```python
def penche(v):
    def incline(p):
        x, y = p
        return [x + 0.5 * y, y]
    return transforme(incline, v)
```

Les points de la ligne de base sont fixes ; ceux situés au-dessus sont déplacés vers la droite.

## Partie IV — Rasterisation

### Q13
#### Solution

On a `dx = 6` et `dy = 2`. Pour les abscisses intermédiaires $i$ de 1 à 5, l’ordonnée est $\lfloor 0{,}5+i/3\rfloor$. Avec les deux extrémités, les pixels encrés sont :

```text
(0, 0), (1, 0), (2, 1), (3, 1), (4, 1), (5, 2), (6, 2)
```

### Q14
#### Solution

Ici `dx = -8`. Le parcours `range(1, -8)` est vide : **seuls `(9, 8)` et `(1, 9)` sont encrés**. La boucle suppose que l’on va vers les abscisses croissantes. Pour réserver cette fonction aux tracés de gauche à droite, on peut mettre en tête :

```python
assert p1[0] > p0[0]
```

Le cas du point unique sera traité à part en Q17.

### Q15
#### Solution

On a `dx = 2` et `dy = 8`. Pour l’unique itération `i = 1`, l’ordonnée vaut 4. Les pixels encrés sont donc **`(3, 0)`, `(4, 4)` et `(5, 8)`**. Ils ne sont pas voisins : échantillonner une seule fois par colonne ne suffit pas lorsque la variation verticale dépasse la variation horizontale en valeur absolue.

### Q16
#### Solution

Vers le sud, on avance d’une rangée à chaque pas et on arrondit l’abscisse interpolée :

```python
from math import floor

def trace_quadrant_sud(im, p0, p1):
    x0, y0 = p0
    x1, y1 = p1
    dx, dy = x1 - x0, y1 - y0
    assert dy > 0 and -dy <= dx and dx <= dy
    for k in range(dy + 1):
        x = x0 + floor(0.5 + k * dx / dy)
        im.putpixel((x, y0 + k), 0)
```

Les valeurs `k = 0` et `k = dy` donnent les extrémités.

### Q17
#### Solution

```python
def trace_segment(im, p0, p1):
    dx = p1[0] - p0[0]
    dy = p1[1] - p0[1]
    if dx == 0 and dy == 0:
        im.putpixel((p0[0], p0[1]), 0)
    elif dx * dx >= dy * dy:
        if dx < 0:
            p0, p1 = p1, p0
        trace_quadrant_est(im, p0, p1)
    else:
        if dy < 0:
            p0, p1 = p1, p0
        trace_quadrant_sud(im, p0, p1)
```

La comparaison des carrés choisit l’axe de plus grand déplacement en valeur absolue. On le parcourt par pas de 1 dans le sens croissant. Sur l’autre axe, la coordonnée arrondie varie d’au plus 1 par pas, ce qui donne un **tracé continu au sens des pixels voisins, diagonales comprises**.

## Partie V — Affichage de texte

### Q18
#### Solution

On compte les rangées de pixels **extrémités incluses**. Pour occuper `taille` rangées entre la base et le haut de l’œil, l’écart entre leurs indices doit être `taille - 1`. On utilise la même échelle en abscisse.

```python
from math import floor

def position(p, pz, taille):
    assert taille >= 1
    s = taille - 1
    x, y = p
    return (pz[0] + floor(s * x + 0.5),
            pz[1] - floor(s * y + 0.5))
```

L’origine est envoyée en `pz`. L’ordonnée de page diminue quand celle du glyphe augmente. Pour `taille = 1`, le haut et le bas de l’œil sont sur la rangée `pz[1]` : **une seule rangée de pixels**.

### Q19
#### Solution

```python
def affiche_car(page, c, police, roman, pz, taille):
    v = glyphe(c, police, roman)
    for ligne in v:
        a = position(ligne[0], pz, taille)
        page.putpixel(a, 0)
        for p in ligne[1:]:
            b = position(p, pz, taille)
            trace_segment(page, a, b)
            a = b

    droite = position((largeur(v), 0), pz, taille)[0]
    return droite - pz[0] + 1
```

Le premier pixel de chaque multi-ligne est encré même s’il s’agit d’un point isolé. Le glyphe normalisé a pour abscisse minimale 0 et pour abscisse maximale `largeur(v)`. Sa boîte en pixels s’étend donc de `pz[0]` à `droite`, bornes incluses.

### Q20
#### Solution

```python
def affiche_mot(page, mot, ic, police, roman, pz, taille):
    x, y = pz
    dernier = x - 1
    for c in mot:
        w = affiche_car(page, c, police, roman, (x, y), taille)
        dernier = x + w - 1
        x = dernier + 1 + ic
    return dernier
```

Le résultat entier est **l’abscisse la plus à droite de la dernière lettre**, non l’abscisse où commencerait la lettre suivante. Entre ces deux abscisses, il y a `ic` colonnes libres. Pour le mot vide, sans dernier pixel, on adopte la convention `pz[0] - 1`.

## Partie VI — Justification d’un paragraphe

### Q21
#### Solution

L’algorithme ajoute les mots dans l’ordre tant qu’ils tiennent sur la ligne avec un espace minimal entre voisins ; dès qu’un mot ne tient plus, il commence une nouvelle ligne avec ce mot. Il est **glouton** car il garde le plus long préfixe admissible sur chaque ligne, sans reconsidérer ce choix en fonction des lignes suivantes.

### Q22
#### Solution

Les indices commencent à 0 ; `cout(i, j, lmots, L)` inclut les deux mots d’indices `i` et `j`.

| Découpage | Ligne | $(i,j)$ | Longueur avec espaces minimaux | Coût |
|---|---|---|---:|---:|
| a | ut enim ad | $(0,2)$ | 10 | 0 |
| a | minima | $(3,3)$ | 6 | 16 |
| a | veniam | $(4,4)$ | 6 | 16 |
| b | ut enim | $(0,1)$ | 7 | 9 |
| b | ad minima | $(2,3)$ | 9 | 1 |
| b | veniam | $(4,4)$ | 6 | 16 |

Chaque coût est le carré de la différence entre 10 et la longueur de la ligne. Le total vaut **32 pour a**, contre **26 pour b**. Au sens du critère imposé, le découpage b par programmation dynamique est plus harmonieux.

### Q23
#### Solution

Le coût restant à partir du mot d’indice `i` dépend seulement de `i` pour un paragraphe et une largeur fixés. On le mémorise :

```python
def progd_memo(i, lmots, L, memo):
    if i not in memo:
        meilleur = float("inf")
        for j in range(i + 1, len(lmots) + 1):
            d = cout(i, j - 1, lmots, L) + progd_memo(j, lmots, L, memo)
            if d < meilleur:
                meilleur = d
        memo[i] = meilleur
    return memo[i]
```

Pour la liste de longueurs `m`, on initialise `memo = {len(m): 0}` puis on appelle `progd_memo(0, m, L, memo)`. L’entrée initiale est le coût nul du suffixe vide.

### Q24
#### Solution

Posons $n=\operatorname{len}(\text{lmots})$. Un essai qui place $h$ mots sur la ligne coûte $\Theta(h)$ additions ou soustractions, car `cout` somme les $h$ longueurs.

- **Récursion naïve.** L’appel d’indice 0 est unique. Un indice $i>0$ est atteint $2^{i-1}$ fois, une fois par choix des coupures strictement comprises entre 0 et $i$.

  Un essai de longueur $h$ est donc effectué $2^{n-h}$ fois, tous indices de départ confondus. La somme des travaux est de l’ordre de $\sum_{h=1}^n h\,2^{n-h}$, soit **$\Theta(2^n)$**.
- **Bas en haut, avec le `cout` fourni : $\Theta(n^3)$.** Un essai de longueur $h$ est effectué à chacun des $n-h+1$ départs possibles, une seule fois par départ. La somme $\sum_{h=1}^n h(n-h+1)$ est d’ordre cubique.

La programmation dynamique supprime les recalculs de suffixes. Avec des sommes préfixes pour évaluer `cout` en temps constant, les $n(n+1)/2$ essais du bas en haut ne demanderaient plus que **$\Theta(n^2)$** opérations.

### Q25
#### Solution

```python
def lignes(mots, t, L):
    resultat = []
    i = 0
    while i < len(mots):
        j = t[i]
        assert i < j <= len(mots)
        resultat.append(mots[i:j])
        i = j
    return resultat
```

L’indice `j` est à la fois la borne **exclue** de la ligne courante et le début de la suivante. `L` a déjà servi à calculer `t`. Pour le premier exemple on suit les indices $0\to2\to4\to5$.

Dans la version modifiée de `progd_bashaut`, `return M[-1]` renvoie le coût nul du suffixe vide ; pour renvoyer le coût global il faudrait `return M[0]`. Cela ne change pas le remplissage de `t`.

### Q26
#### Solution

```python
def formatage(lignesdemots, L):
    texte = ""
    separateur = ""
    for mots in lignesdemots:
        texte = texte + separateur + mots[0]
        separateur = "\n"
        g = len(mots) - 1
        if g > 0:
            espaces = L
            for mot in mots:
                espaces = espaces - len(mot)
            q, r = espaces // g, espaces % g
            for i in range(g):
                nb = q
                if i < r:
                    nb = nb + 1
                texte = texte + " " * nb + mots[i + 1]
    return texte
```

Les lignes produites en Q25 sont non vides et admissibles. S’il y a `g` intervalles entre les mots, les `r` premiers reçoivent `q + 1` espaces et les autres `q`, avec `q >= 1`. La ligne mesure alors exactement `L` caractères. Un mot seul reste aligné à gauche, sans espaces finaux. Pour l’exemple en minuscules, le résultat est **`"ut    enim\nad  minima\nveniam"`**.

## Bilan

Le tracé continu repose sur le choix de l’axe de plus grande variation ; le placement des lettres repose sur le comptage inclusif des colonnes occupées. Pour le paragraphe, il faut distinguer le **choix des coupures**, optimisé sur les suffixes, de la **répartition des espaces** une fois les lignes fixées.
