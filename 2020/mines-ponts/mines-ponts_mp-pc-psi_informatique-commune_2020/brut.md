# Mines-Ponts MP-PC-PSI — Informatique commune 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve dure 1 h 30 et comporte 27 questions, à traiter en SQL et en Python 3. Pour animer une scène de canal, on extrait d’abord la géométrie d’un bateau d’une base de données, puis on enregistre les hauteurs d’eau calculées pour chaque image. Enfin, on utilise la pression de l’eau sur les facettes d’une gondole pour estimer son mouvement vertical.

## Partie I — Création d’un objet dans la scène

### I.a — Chargement d’un modèle 3D à partir d’une base de données

### Q1
#### Solution

```sql
SELECT COUNT(*)
FROM maillages_bateau;
```

### Q2
#### Solution

```sql
SELECT f.numero
FROM faces AS f
JOIN maillages_bateau AS m ON f.maillage = m.id
WHERE m.nom = 'gouvernail';
```

### Q3
#### Solution

La jointure retient les sommets apparaissant en position `s1`, `s2` ou `s3` dans les faces du maillage nommé `coque`. La requête renvoie **l’étendue de la coque suivant l’axe $Ox$**, c’est-à-dire l’abscisse maximale de ces sommets moins leur abscisse minimale. Un sommet commun à plusieurs faces ne change pas ces extrema. S’il n’y a aucun sommet sélectionné, le résultat vaut `NULL`.

### I.b — Travail sur les facettes

### Q4
#### Solution

```python
maillage_tetra[0][0][1]  # 0.0
```

### Q5
#### Solution

La deuxième facette est **le triangle ordonné $(A,D,B)$**, de sommets $(0,0,0)$, $(0,1,0)$ et $(1,0,0)$. C’est la base du tétraèdre, dans le plan $z=0$, repérée $S_4$ en bas de la figure 2(a).

### Q6
#### Solution

```python
from operations_vectorielles import prod_scalaire as ps
```

L’appel proposé donne `scal12 = 20.0`. Dans la suite, les primitives vectorielles du sujet sont supposées accessibles par leur nom.

### Q7
#### Solution

`mystere1(V)` renvoie **la norme euclidienne de `V`**, soit $\sqrt{V_x^2+V_y^2+V_z^2}$.

### Q8
#### Solution

```python
def multiplie_scalaire(a, V):
    return [a * x for x in V]
```

### Q9
#### Solution

Le barycentre a pour coordonnées les moyennes des coordonnées des trois sommets.

```python
def barycentre(F):
    G = [0, 0, 0]
    for i in range(3):
        for k in range(3):
            G[k] += F[i][k] / 3
    return G
```

### Q10
#### Solution

```python
def normale(F):
    A, B, C = F
    U = prod_vectoriel(soustraction(B, A), soustraction(C, A))
    return multiplie_scalaire(1.0 / mystere1(U), U)
```

L’aire étant non nulle, le vecteur $\overrightarrow{AB}\wedge\overrightarrow{AC}$ a une norme non nulle. La division lui donne une norme unité sans changer son orientation.

### I.c — Liste des sommets

### Q11
#### Solution

```python
def sont_proches(S1, S2, eps):
    return mystere1(soustraction(S1, S2)) < eps
```

### Q12
#### Solution

`mystere2(S1, L)` renvoie **`True` si et seulement si au moins un sommet de `L` est à distance strictement inférieure à $10^{-7}$ de `S1`**.

### Q13
#### Solution

Avec l’indentation reproduite (`return res` dans la boucle sur les facettes) :

```python
[[0.0, 0.0, 0.0], [0.0, 0.0, 1.0], [0.0, 1.0, 0.0]]
```

Avec `return res` après les deux boucles, pour le parcours du maillage complet :

```python
[[0.0, 0.0, 0.0], [0.0, 0.0, 1.0], [0.0, 1.0, 0.0], [1.0, 0.0, 0.0]]
```

### Q14
#### Solution

Un test de proximité sur trois coordonnées est de coût constant. Pour `mystere2`, **le meilleur cas est en $\Theta(1)$** (premier sommet convenable) ; **le pire est en $\Theta(n)$** (aucun sommet convenable, ou seul le dernier convient). Sur la liste vide, le coût est constant.

- **Indentation reproduite de `mystere3` : $\Theta(1)$ dans les deux cas.** Pour $m\geq 1$, seule la première facette est parcourue ; `res` contient au plus trois sommets. Pour $m=0$, la fonction se termine sans `return` et renvoie `None`.
- **Retour après les deux boucles : meilleur cas en $\Theta(m)$, pire cas en $\Theta(m^2)$.** Les $3m$ occurrences de sommets sont visitées. Si les mêmes trois sommets sont réutilisés, chaque recherche a un coût borné. Si tous les sommets sont mutuellement distants d’au moins $10^{-7}$, chaque recherche parcourt tout `res` et le nombre de tests vaut
  $$\sum_{k=0}^{3m-1}k=\frac{3m(3m-1)}{2}.$$

## Partie II — Génération de vagues

### Q15
#### Solution

La taille des hauteurs, en octets, est $350\times 200^2\times (64/8)$. Cela donne **112 000 000 octets, soit 112 Mo** en convention décimale, ou environ **106,8 Mio**. Ce calcul ne comprend pas le surcoût des objets et listes Python.

### Q16
#### Solution

```python
def mat2str(mat_h):
    return "\n".join(";".join(str(h) for h in ligne) for ligne in mat_h)
```

Toutes les colonnes sont écrites, y compris celle d’indice zéro. Il n’y a ni point-virgule en fin de ligne ni saut de ligne final.

### Q17
#### Solution

```python
with open("fichier_vagues.txt", "w", encoding="utf-8", newline="\n") as f:
    for k, mat_h in enumerate(liste_vagues):
        if k != 0:
            f.write("\n\n")
        f.write(mat2str(mat_h))
```

### Q18
#### Solution

`I` et `J` contiennent des entiers de 0 à 199 ; `N` contient des flottants. En texte, on compte un octet par chiffre, par caractère du flottant, par `;` et par saut de ligne `\n`.

Pour $p\geq 1$, soit $D$ le nombre total de chiffres écrits pour les $2p$ indices. Aux $D+15p$ octets des champs s’ajoutent $3(p-1)$ points-virgules et deux sauts de ligne. Sans terminaison supplémentaire, la taille est donc :

$$T_c=(18p+D-1)\ \text{octets}.$$

En comptant trois chiffres par indice, on obtient **$24p-1$ octets, soit environ $24p$ octets**. C’est une taille exacte pour des champs d’indice de largeur trois et un majorant pour des indices décimaux sans remplissage. Pour $p=0$, les trois lignes vides séparées par deux sauts de ligne coûtent deux octets.

### Q19
#### Solution

La matrice complète contient $200^2$ flottants et $200^2-1$ séparateurs, points-virgules ou sauts de ligne. Sa taille est donc **639 999 octets**.

Avec l’estimation à trois chiffres par indice, le format creux est plus volumineux si $24p-1>639\,999$. Le premier entier convenable est :

$$\boxed{p_{\min}=26\,667}$$

La bascule estimée se situe donc aux deux tiers environ des 40 000 cases. Si les indices sont écrits en largeur variable, le critère exact est $18p+D>640\,000$ ; près de la bascule, la décision dépend alors aussi des positions enregistrées.

### Q20
#### Solution

```python
I, J, N = [], [], []
for i, ligne in enumerate(mat_h):
    for j, h in enumerate(ligne):
        if abs(h) >= 1e-3:
            I.append(i)
            J.append(j)
            N.append(h)
```

Une hauteur de valeur absolue exactement égale au seuil est conservée.

## Partie III — Mouvement de flottaison

### III.a — Estimation de la poussée d’Archimède

### Q21
#### Solution

```python
def lister_FI(M):
    immergees = []
    for F in M:
        x, y, z = barycentre(F)
        if z < hauteur(x, y):
            immergees.append(F)
    return immergees
```

### Q22
#### Solution

On suppose les facettes non dégénérées et leurs sommets ordonnés pour que `normale(F)` pointe vers l’extérieur de la coque. La pression de l’eau agit en sens opposé. Pour une profondeur $d>0$, la force est $-S\rho g d\,\vec n$.

```python
def force_facette(F):
    x, y, z = barycentre(F)
    d = hauteur(x, y) - z
    if d <= 0:
        return [0.0, 0.0, 0.0]
    p = 1000.0 * 9.81 * d
    return multiplie_scalaire(-aire(F) * p, normale(F))
```

### Q23
#### Solution

```python
def resultante(L):
    Fz = 0.0
    for F in L:
        Fz += force_facette(F)[2]
    return Fz
```

Le résultat est **la composante verticale algébrique de la force totale**, en newtons.

### III.b — Tri des facettes

### Q24
#### Solution

```python
def fusion(L1, L2):
    R = []
    i, j = 0, 0
    while i < len(L1) and j < len(L2):
        if aire(L1[i]) >= aire(L2[j]):
            R.append(L1[i])
            i += 1
        else:
            R.append(L2[j])
            j += 1
    R.extend(L1[i:])
    R.extend(L2[j:])
    return R
```

La plus grande aire restante est à la tête de l’une des deux portions non parcourues. Lorsqu’une liste est épuisée, le reste de l’autre est déjà trié.

### Q25
#### Solution

```python
def trier_facettes(L):
    if len(L) <= 1:
        return L[:]
    k = len(L) // 2
    return fusion(trier_facettes(L[:k]), trier_facettes(L[k:]))
```

Les deux appels trient des listes strictement plus courtes. Leur fusion donne une nouvelle liste en ordre décroissant.

### Q26
#### Solution

```python
n = len(maillageG)
grandesFacettes = trier_facettes(maillageG)[:(n + 1) // 2]
```

On garde $\lceil n/2\rceil$ facettes, donc la facette médiane si $n$ est impair.

### III.c — Mouvement vertical de la gondole

### Q27
#### Solution

En notant `m` la masse de la gondole, disponible dans le programme, les deux lignes à placer dans la fonction sont :

```python
posG = addition(posG, [0.0, 0.0, dt * vitG[2]])
vitG = addition(vitG, [0.0, 0.0,
                       dt * (resultante(facettes_immergees) / m - 9.81)])
```

C’est **Euler explicite** : le déplacement utilise la vitesse avant mise à jour et l’accélération utilise la force sur les facettes immergées au début du pas. `addition` réalise l’opération vectorielle, contrairement à `+` entre listes.

## Bilan

La simulation distingue trois objets : une géométrie de facettes orientées, un champ de hauteurs par image et un état dynamique position-vitesse. La sélection par aire peut être faite une fois, car une translation ne change pas les aires ; la sélection par immersion et le calcul de force doivent, eux, être repris à chaque pas de $1/25$ de seconde.
