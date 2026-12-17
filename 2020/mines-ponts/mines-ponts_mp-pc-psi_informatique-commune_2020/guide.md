# Mines-Ponts MP-PC-PSI — Informatique commune 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Comment faire osciller une gondole dans le sillage d’un bateau ? Le problème ne demande pas de calculer les vagues : un programme extérieur fournit leur hauteur. Il faut rendre ces données utilisables par un logiciel d’animation et en déduire le mouvement de la gondole.

- **Partie I, Q1 à Q14 :** passer des tables SQL aux listes Python. Les points importants sont le sens d’une jointure, l’ordre des sommets d’un triangle et le coût d’une recherche séquentielle répétée.
- **Partie II, Q15 à Q20 :** passer d’une grille de hauteurs à un fichier. La distinction décisive est celle entre la taille d’un flottant en mémoire et le nombre de caractères de sa représentation en texte.
- **Partie III, Q21 à Q27 :** passer d’un maillage à une force verticale, puis à une nouvelle altitude. Le tri-fusion sert à sélectionner les facettes sur lesquelles le calcul sera effectué.

**Gestion des 1 h 30, sans calculatrice.** Une répartition possible est de consacrer 30 minutes à la partie I, 20 à la partie II, 35 à la partie III et 5 à la relecture. Les questions d’indexation, d’importation, de filtrage et de découpage d’une liste sont rapides. Ne pas rester bloqué sur une primitive vectorielle : le sujet autorise à réutiliser une fonction même si l’on n’a pas su la programmer. Réserver de l’attention à l’indentation en Q13–Q14, aux conventions de taille en Q18–Q19 et aux signes en Q22 et Q27.

## Partie I — Création d’un objet dans la scène

Dans la base, une face contient des **identifiants** de sommets. Dans le maillage Python déjà construit, une face contient directement les **coordonnées** des trois sommets. Cette différence explique pourquoi il faut des jointures dans les premières questions et de simples accès par indice dans les suivantes.

### I.a — Chargement d’un modèle 3D à partir d’une base de données

### Q1
> [!INDICATION]
> Chercher la table dont une ligne représente exactement une unité de ce qu’il faut compter.

#### Solution

Il y a une ligne par maillage dans `maillages_bateau`. Aucun filtre ni regroupement n’est nécessaire :

```sql
SELECT COUNT(*)
FROM maillages_bateau;
```

> [!PIEGE]
> Compter les lignes de `faces` compterait les triangles. Compter les identifiants distincts de maillages dans `faces` ne compterait que les maillages possédant au moins une face.

### Q2
> [!INDICATION]
> Le nom sur lequel porte le filtre et le numéro que l’on veut afficher sont-ils dans la même table ?

> [!INDICATION]
> Repérer la colonne de `faces` qui fait référence à un identifiant de maillage.

#### Solution

Pour chaque face, `f.maillage` désigne le maillage propriétaire. Après la jointure, on peut tester le nom de ce maillage tout en sélectionnant le numéro de la face.

```sql
SELECT f.numero
FROM faces AS f
JOIN maillages_bateau AS m ON f.maillage = m.id
WHERE m.nom = 'gouvernail';
```

Il n’est pas nécessaire de joindre `sommets` : on ne demande aucune coordonnée. Aucun ordre particulier des numéros n’est imposé.

### Q3
> [!INDICATION]
> Lire la requête en partant des lignes réunies par les jointures et conservées par le filtre. Interpréter l’agrégat seulement ensuite.

#### Solution

Un sommet est retenu s’il appartient à une face de la coque, quelle que soit sa position dans le triplet de sommets de cette face. Parmi les abscisses ainsi obtenues, la requête prend la plus grande et lui retranche la plus petite. **Le résultat est la dimension de la coque mesurée parallèlement à $Ox$**, en mètres avec les unités du sujet. Ce n’est pas la distance dans l’espace entre les deux sommets les plus éloignés.

On peut rendre la jointure explicite en SQL portable :

```sql
SELECT MAX(s.x) - MIN(s.x)
FROM maillages_bateau AS m
JOIN faces AS f ON f.maillage = m.id
JOIN sommets AS s ON s.id IN (f.s1, f.s2, f.s3)
WHERE m.nom = 'coque';
```

> [!METHODE]
> Un sommet partagé peut apparaître plusieurs fois après une jointure. Cela compte pour `SUM` ou `COUNT`, mais pas pour `MAX` et `MIN`. Sur une sélection vide, ces deux extrema SQL valent `NULL`, et leur différence aussi.

### I.b — Travail sur les facettes

### Q4
> [!INDICATION]
> Descendre d’un niveau de liste à chaque choix : facette, puis sommet, puis coordonnée.

#### Solution

Les indices commencent à zéro. La première facette a pour indice `0`, son premier sommet aussi. Dans un sommet rangé sous la forme `[x, y, z]`, la coordonnée demandée est la deuxième :

```python
maillage_tetra[0][0][1]  # 0.0
```

### Q5
> [!INDICATION]
> Lire les trois triplets de l’élément d’indice `1`. Quelle coordonnée commune permet de situer le triangle, même sans perspective ?

#### Solution

Il s’agit de la **deuxième** facette. Son premier sommet est l’origine $A$, son deuxième est le sommet $D$ sur l’axe $Oy$ et son troisième le sommet $B$ sur l’axe $Ox$. On obtient donc **$(A,D,B)$, la face inférieure $S_4$**. On peut contrôler le résultat sans utiliser la numérotation des faces : les trois altitudes sont nulles et le seul sommet absent est $C$.

### Q6
> [!INDICATION]
> Dans un import sélectif, distinguer le nom du module, le nom défini dans ce module et le nom local utilisé à l’appel.

#### Solution

```python
from operations_vectorielles import prod_scalaire as ps

vect_1 = [1.0, 2.0, 3.0]
vect_2 = [2.0, 3.0, 4.0]
scal12 = ps(vect_1, vect_2)
```

`ps` désigne la fonction elle-même. Son résultat est le flottant `20.0`, somme des produits $1\times 2$, $2\times 3$ et $3\times 4$. Dans les fragments suivants, on suppose disponibles les fonctions vectorielles sous les noms donnés dans le sujet.

### Q7
> [!INDICATION]
> Reconnaître l’opération effectuée par la puissance `0.5` sur une somme de carrés.

#### Solution

La puissance `0.5` prend la racine carrée de la somme des carrés des composantes. La fonction renvoie le scalaire

$$\boxed{\lVert V\rVert_2=\sqrt{V_x^2+V_y^2+V_z^2}}$$

et non son carré. En particulier, appliquée à un vecteur position, elle donne la distance du point à l’origine.

### Q8
> [!INDICATION]
> Traduire l’opération sur une coordonnée, puis construire une liste avec les trois résultats.

#### Solution

```python
def multiplie_scalaire(a, V):
    return [a * x for x in V]
```

La compréhension construit un nouveau vecteur. Les coordonnées de `V` ne sont pas modifiées.

> [!PIEGE]
> Les vecteurs du sujet sont des listes Python, pas des tableaux numériques. `2 * V` répète une liste et `2.0 * V` provoque une erreur ; aucune des deux écritures ne double ses coordonnées.

### Q9
> [!INDICATION]
> La boucle déjà écrite parcourt les sommets. Que reste-t-il à parcourir pour que chaque sommet contribue à chacune des coordonnées de `G` ?

#### Solution

Pour calculer l’abscisse du centre de gravité du triangle, on additionne le tiers de l’abscisse de chacun des trois sommets. Le calcul est identique pour l’ordonnée et l’altitude. L’indice `i` désigne le sommet et `k` la coordonnée :

```python
def barycentre(F):
    G = [0, 0, 0]
    for i in range(3):
        for k in range(3):
            G[k] += F[i][k] / 3
    return G
```

Après la dernière itération, `G[k]` est bien la moyenne de `F[0][k]`, `F[1][k]` et `F[2][k]`. La division par trois porte ici sur chaque contribution entrante, pas sur la somme courante.

### Q10
> [!INDICATION]
> Construire deux vecteurs du plan de la facette à partir d’un même sommet.

> [!INDICATION]
> Séparer le calcul d’une direction normale orientée de celui d’une longueur unité.

#### Solution

`soustraction(B, A)` représente $\overrightarrow{AB}$. Son produit vectoriel avec $\overrightarrow{AC}$ a l’orientation demandée et une norme égale au double de l’aire du triangle. Comme la facette n’est pas dégénérée, on peut multiplier ce vecteur par l’inverse de sa norme.

```python
def normale(F):
    A, B, C = F
    AB = soustraction(B, A)
    AC = soustraction(C, A)
    U = prod_vectoriel(AB, AC)
    return multiplie_scalaire(1.0 / mystere1(U), U)
```

> [!PIEGE]
> Permuter `AB` et `AC` donne encore un vecteur unitaire perpendiculaire à la face, mais de sens opposé. Ce signe interviendra dans le calcul de la force de pression.

### I.c — Liste des sommets

### Q11
> [!INDICATION]
> Ramener la distance entre deux points à la longueur d’un vecteur déjà calculable avec les primitives disponibles.

#### Solution

La distance est la norme du vecteur différence. L’expression de comparaison est déjà un booléen ; il est inutile d’écrire deux branches `if` et `else`.

```python
def sont_proches(S1, S2, eps):
    return mystere1(soustraction(S1, S2)) < eps
```

Le test est **strict**. Pour `eps` positif, on pourrait aussi comparer le produit scalaire de la différence par elle-même à `eps**2`.

> [!PIEGE]
> Tester séparément que chacun des trois écarts est inférieur à `eps` en valeur absolue ne suffit pas : la somme de leurs carrés peut dépasser `eps**2`.

### Q12
> [!INDICATION]
> Distinguer le `return` situé dans le `if` de celui qui n’est atteint qu’après le parcours complet.

#### Solution

Il suffit **qu’il existe un élément `S2` de `L` à distance strictement inférieure à $10^{-7}$ de `S1`**. Dès qu’un tel élément est rencontré, `return True` termine la fonction. Si aucun élément ne convient, notamment si la liste est vide, le résultat est `False`.

### Q13
> [!INDICATION]
> Noter les sommets dans l’ordre où ils sont rencontrés. Avant de passer à une nouvelle face, regarder à quel niveau est aligné le `return`.

#### Solution

**Avec le `return res` indenté dans la boucle externe comme dans l’extrait :**

```python
[[0.0, 0.0, 0.0], [0.0, 0.0, 1.0], [0.0, 1.0, 0.0]]
```

**Avec le `return res` placé après le parcours de toutes les facettes :**

```python
[[0.0, 0.0, 0.0], [0.0, 0.0, 1.0], [0.0, 1.0, 0.0], [1.0, 0.0, 0.0]]
```

### Q14
> [!INDICATION]
> Pour une seule recherche, compter les tests jusqu’au premier succès, ou jusqu’à l’épuisement de la liste.

> [!INDICATION]
> Pour un parcours complet du maillage, suivre la **longueur de `res` à l’instant de chaque appel**, en comparant un maillage qui réutilise les mêmes sommets à un maillage qui n’en réutilise aucun.

#### Solution

**Recherche `mystere2`.** Un test de distance traite toujours trois coordonnées, donc son coût ne croît pas avec $n$. Si le premier élément convient, on ne fait qu’un test : meilleur cas en $\Theta(1)$. En l’absence de succès, ou si seul le dernier élément convient, il y a $n$ tests : pire cas en $\Theta(n)$. La liste vide est traitée en temps constant.

**`mystere3` avec l’indentation reproduite.** S’il y a une première face, la fonction en traite les trois sommets puis renvoie immédiatement `res`. Elle effectue au plus $0+1+2$ tests de distance, indépendamment du nombre des autres faces. **Meilleur et pire cas : $\Theta(1)$.** En l’absence de face, aucun retour explicite n’est exécuté.

**`mystere3` avec le retour après les deux boucles.** Il faut visiter $3m$ occurrences, même dans le meilleur cas. Si la liste des représentants reste de taille bornée, par exemple quand les mêmes trois sommets se répètent, le coût est **$\Theta(m)$**. Au pire, chaque sommet est nouveau et éloigné de tous les précédents. La recherche qui précède son ajout examine alors tous les représentants déjà retenus :

$$N_{\mathrm{tests}}=\sum_{k=0}^{3m-1}k.$$

Cette somme vaut $3m(3m-1)/2$. On ne peut pas faire davantage de tests puisque la liste ne croît que d’une unité par occurrence. **Le pire cas est donc en $\Theta(m^2)$.**

> [!METHODE]
> Les deux boucles visibles du parcours des facettes et de leurs sommets ne suffisent pas à expliquer le coût quadratique : la boucle sur les sommets d’une face n’a que trois tours. Le facteur supplémentaire vient de la recherche dans une liste qui grandit.

## Partie II — Génération de vagues

Une image correspond à une matrice. On va comparer deux écritures du **même** tableau : écrire toutes les hauteurs, dans un ordre qui indique implicitement leur position, ou ne garder que les hauteurs significatives, en payant alors le coût de leurs indices.

### Q15
> [!INDICATION]
> Calculer successivement le nombre de hauteurs par image, le nombre total de hauteurs et le nombre d’octets par hauteur.

#### Solution

La donnée « $200\times 200$ sommets » fixe déjà le nombre de hauteurs par image ; il n’y a pas à ajouter une ligne ni une colonne. Avec $N_{\rm img}$ images, $n$ sommets de côté et $b$ bits par hauteur, le nombre d’octets de données est :

$$V=N_{\rm img}\,n^2\,\frac{b}{8}.$$

Les 350 images représentent 14 000 000 hauteurs, chacune sur 8 octets. Il faut donc **112 000 000 octets**. En divisant par $10^6$, on obtient **112 Mo** ; en divisant par $2^{20}$, **environ 106,8 Mio**.

> [!METHODE]
> Ce calcul porte sur les valeurs numériques demandées. Pour prédire la mémoire réelle d’une liste de listes de flottants Python, il faudrait aussi connaître les tailles des objets, des références et des listes dans l’implémentation utilisée.

### Q16
> [!INDICATION]
> Le séparateur dépend du niveau de la structure : que doit-on placer entre deux valeurs d’une ligne, puis entre deux lignes ?

#### Solution

On convertit d’abord les valeurs d’une ligne en chaînes. `join` intercale un séparateur sans en ajouter après le dernier élément. On utilise cette opération une seconde fois pour réunir les lignes.

```python
def mat2str(mat_h):
    lignes = []
    for ligne in mat_h:
        lignes.append(";".join(str(h) for h in ligne))
    return "\n".join(lignes)
```

Le parcours par lignes écrit `mat_h[0][0]` en premier et ne saute aucune valeur. La chaîne renvoyée ne se termine pas par `"\n"` ; ce choix simplifie l’écriture de plusieurs matrices à la suite.

### Q17
> [!INDICATION]
> Si le séparateur est écrit juste **avant** une matrice, quelle matrice doit faire exception ?

#### Solution

Le fichier est ouvert une seule fois, en écriture. Chaque matrice sauf la première est précédée de deux caractères de fin de ligne, ce qui laisse une ligne vide entre matrices.

```python
with open("fichier_vagues.txt", "w", encoding="utf-8", newline="\n") as f:
    for k, mat_h in enumerate(liste_vagues):
        if k > 0:
            f.write("\n\n")
        f.write(mat2str(mat_h))
```

Le bloc `with` assure la fermeture du fichier. L’écriture matrice par matrice évite de construire en mémoire une chaîne supplémentaire contenant le texte des 350 images.

### Q18
> [!INDICATION]
> Distinguer le type d’un indice en Python du nombre de caractères qu’occupe son écriture décimale dans le fichier.

> [!INDICATION]
> Sur chacune des trois lignes, dénombrer les intervalles entre les champs. Compter ensuite les séparateurs entre lignes.

#### Solution

| Liste | Type des éléments | Représentation dans le fichier |
|---|---|---|
| `I` | `int`, indice de ligne | entier de 0 à 199, au plus 3 chiffres |
| `J` | `int`, indice de colonne | entier de 0 à 199, au plus 3 chiffres |
| `N` | `float`, hauteur | 15 caractères par valeur, par hypothèse |

Les caractères numériques et le point-virgule occupent chacun un octet en ASCII ou UTF-8 ; on compte également un octet par `\n`. Pour $p\geq 1$, les trois lignes contiennent chacune $p-1$ points-virgules, et il y a deux sauts de ligne entre elles. Si $D$ est le nombre de chiffres effectivement écrits pour l’ensemble des indices, le coût est :

$$T_c=D+15p+3(p-1)+2 \quad\text{(en octets)}.$$

Pour estimer la place à réserver, on peut compter trois chiffres par indice, donc six par couple ligne-colonne. On obtient :

$$\boxed{T_c=24p-1\ \text{octets pour des indices sur trois chiffres}}$$

**Sans zéros de remplissage, cette valeur est un majorant**, et la taille exacte est $18p+D-1$ octets. Pour $p=0$, il n’y a plus aucun champ ni point-virgule, seulement les deux sauts de ligne.

> [!PIEGE]
> Huit bits suffiraient à coder un indice de 0 à 199 en binaire. Mais dans ce fichier texte, `199` occupe trois octets, et non un.

### Q19
> [!INDICATION]
> Dans la matrice complète, les positions sont implicites. Quels caractères reste-t-il à compter en plus des valeurs ?

> [!INDICATION]
> Comparer les tailles **dans le fichier** avec les mêmes conventions de séparateurs et chercher le premier entier qui donne un dépassement.

#### Solution

Il y a 40 000 champs dans la matrice dense. Entre deux champs consécutifs figure soit un point-virgule si l’on reste sur la ligne, soit un saut de ligne si l’on change de ligne. Il y a donc 39 999 séparateurs et la taille en octets est :

$$T_d=15\times 40\,000+39\,999.$$

Cela donne **639 999 octets**. En comptant trois chiffres pour chaque indice du format creux, il faut résoudre $24p-1>639\,999$, soit $p>640\,000/24$. On passe de 639 983 octets pour 26 666 entrées à 640 007 octets pour 26 667 entrées.

**Le format creux devient donc moins avantageux à partir de 26 667 entrées non nulles dans cette estimation**, soit environ deux cases sur trois. Avec des indices en largeur variable, on doit comparer $18p+D-1$ à $639\,999$ : deux matrices de même $p$ peuvent coûter différemment, selon que les indices écrits ont peu ou beaucoup de chiffres.

> [!METHODE]
> Une représentation creuse économise des **valeurs**, mais doit ajouter des **adresses**. Pour trouver un seuil de rentabilité, comparer les deux représentations dans le même support : la taille binaire en mémoire calculée en Q15 n’est pas la taille du texte dense.

### Q20
> [!INDICATION]
> Au moment où une hauteur est retenue, quelles informations doivent être ajoutées au même rang dans les deux autres listes ?

#### Solution

`enumerate` donne simultanément la position et le contenu. On écrit un triplet dès qu’une hauteur n’entre pas dans la catégorie des valeurs considérées nulles.

```python
I, J, N = [], [], []
for i, ligne in enumerate(mat_h):
    for j, h in enumerate(ligne):
        if abs(h) >= 1e-3:
            I.append(i)
            J.append(j)
            N.append(h)
```

Ainsi, pour chaque rang `k`, `N[k]` est la valeur de `mat_h[I[k]][J[k]]`. Le test conserve aussi les hauteurs négatives significatives, ainsi que l’égalité au seuil.

> [!PIEGE]
> Ne pas initialiser par `I = J = N = []` : les trois noms désigneraient la même liste. Une insertion dans l’une serait alors visible dans les deux autres.

## Partie III — Mouvement de flottaison

Le maillage et la hauteur d’eau sont connus à l’instant de l’image. On filtre les facettes, on calcule une force **vectorielle** par facette, puis on additionne des composantes **scalaires** pour obtenir la force à introduire dans l’équation verticale.

### III.a — Estimation de la poussée d’Archimède

### Q21
> [!INDICATION]
> Le sujet définit l’immersion d’une face à partir d’un point représentatif. Comparer deux altitudes à la même position horizontale.

#### Solution

La surface locale n’est pas toujours à l’altitude zéro : au-dessus du point de coordonnées horizontales $(x,y)$, elle est à l’altitude `hauteur(x, y)`. Il faut donc calculer le barycentre de chaque facette avant de décider de la conserver.

```python
def lister_FI(M):
    immergees = []
    for F in M:
        x, y, z = barycentre(F)
        if z < hauteur(x, y):
            immergees.append(F)
    return immergees
```

C’est **la facette** que l’on ajoute à la liste, pas son barycentre. Si la surface coupe un triangle, le modèle ne découpe pas ce triangle : seul le test au barycentre décide.

### Q22
> [!INDICATION]
> Séparer le calcul de la profondeur, celui de la pression et celui de la force. Lequel donne une grandeur en pascals ?

> [!INDICATION]
> Pour choisir le signe, imaginer une face horizontale au fond de la coque : dans quel sens pointe sa normale sortante, et dans quel sens l’eau la pousse-t-elle ?

#### Solution

Pour le barycentre de la facette, la profondeur est $d=\mathrm{hauteur}(x,y)-z$. Une profondeur positive donne une pression relative $p=\rho g d$. La pression multipliée par l’aire donne l’intensité en newtons. L’eau pousse la coque **vers l’intérieur**, donc dans le sens opposé à la normale sortante :

$$\boxed{\vec F=-pS\,\vec n_{\mathrm{sortante}}}$$

Le code suppose que l’ordre des sommets rend `normale(F)` sortante, et traite aussi le cas d’une facette émergée.

```python
def force_facette(F):
    x, y, z = barycentre(F)
    d = hauteur(x, y) - z
    if d <= 0:
        return [0.0, 0.0, 0.0]
    p = 1000.0 * 9.81 * d
    return multiplie_scalaire(-p * aire(F), normale(F))
```

> [!METHODE]
> Vérification de signe : sous une face horizontale de fond, la normale sortante pointe vers le bas. La formule donne bien une force de l’eau vers le haut. Une facette isolée, sans convention sur l’ordre des sommets, ne permettrait pas de reconnaître l’extérieur.

### Q23
> [!INDICATION]
> Regarder le type de grandeur utilisé ensuite dans l’équation du mouvement : vecteur, norme ou composante algébrique ?

#### Solution

La projection verticale d’une somme de forces est la somme de leurs projections verticales. Avec la représentation `[Fx, Fy, Fz]`, on peut donc extraire la composante d’indice `2` dès que la force est calculée :

```python
def resultante(L):
    Fz = 0.0
    for F in L:
        Fz += force_facette(F)[2]
    return Fz
```

La fonction renvoie un flottant, nul en particulier pour une liste vide. Il ne faut ni prendre la norme des forces ni passer les composantes en valeur absolue : les signes sont nécessaires à la somme.

### III.b — Tri des facettes

### Q24
> [!INDICATION]
> Dans chacune des deux listes déjà triées, où se trouve la plus grande facette qui n’a pas encore été copiée ?

> [!INDICATION]
> Utiliser un indice par liste. Se demander ce qui reste à faire lorsque l’un des deux indices atteint la fin de sa liste.

#### Solution

Tant qu’il reste des éléments des deux côtés, la prochaine facette à écrire est la plus grande des deux têtes restantes. On avance uniquement l’indice du côté choisi.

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

**Invariant :** `R` est la fusion décroissante des préfixes déjà consommés, et aucune facette encore à lire n’a une aire supérieure à la dernière aire écrite. À la sortie, au moins l’un des suffixes est vide ; l’autre est déjà dans le bon ordre. Le choix de la liste gauche en cas d’égalité préserve l’ordre des ex æquo lors du tri-fusion.

> [!METHODE]
> Les curseurs évitent de supprimer le premier élément avec `pop(0)`, opération qui décale le reste d’une liste Python. En dimension fixée, une aire de triangle se calcule en temps constant ; la fusion par curseurs est linéaire en la longueur totale des deux listes.

### Q25
> [!INDICATION]
> Trouver d’abord les tailles pour lesquelles la liste est déjà triée. Pour les autres tailles, utiliser la fonction précédente sur deux problèmes plus petits.

#### Solution

Une liste vide ou réduite à un élément n’a pas besoin d’être triée. On en retourne une copie puisque la fonction doit produire une nouvelle liste. Sinon, on partage la liste en deux moitiés, on trie chaque moitié puis on fusionne.

```python
def trier_facettes(L):
    if len(L) <= 1:
        return L[:]
    k = len(L) // 2
    gauche = trier_facettes(L[:k])
    droite = trier_facettes(L[k:])
    return fusion(gauche, droite)
```

Pour une taille d’au moins deux, les tailles des sous-listes sont strictement inférieures à la taille initiale : la récursion termine. Si les deux sous-listes reviennent triées, Q24 garantit que le résultat l’est aussi. À chaque niveau, découpages et fusions portent au total sur un nombre linéaire d’éléments ; il y a de l’ordre de $\log n$ niveaux pour $n$ facettes, d’où un coût en $\Theta(n\log n)$ pour $n\geq 2$.

### Q26
> [!INDICATION]
> Après le tri, faut-il garder le début ou la fin de la liste ? Examiner séparément une taille paire et une taille impaire pour choisir l’indice de coupure.

#### Solution

Pour $n=2k$, il faut garder $k$ facettes. Pour $n=2k+1$, la médiane est la $(k+1)$-ième et doit encore être gardée. Dans les deux cas, le nombre à conserver est `(n + 1) // 2`. La borne de fin d’une tranche Python est exclue :

```python
n = len(maillageG)
grandesFacettes = trier_facettes(maillageG)[:(n + 1) // 2]
```

> [!METHODE]
> Une translation verticale ne modifie pas les aires : le choix des grandes facettes peut être conservé d’une image à la suivante. En revanche, conserver 99 % de la surface ne garantit pas exactement 99 % de la force : pression et orientation interviennent aussi.

### III.c — Mouvement vertical de la gondole

### Q27
> [!INDICATION]
> Écrire un pas d’Euler pour chacune des deux inconnues scalaires, altitude et vitesse verticale. À quel instant évalue-t-on leurs dérivées ?

> [!INDICATION]
> Traduire les incréments scalaires en incréments de vecteurs à trois composantes, sans modifier les composantes horizontales.

#### Solution

**Rappel de cours.** Euler explicite ajoute à la valeur ancienne le pas de temps multiplié par la dérivée **au début du pas**. Notons $F_{z,k}$ la résultante calculée à partir du maillage et de la surface d’eau de l’image courante. Les deux mises à jour sont :

$$z_{k+1}=z_k+\Delta t\,v_k.$$

$$v_{k+1}=v_k+\Delta t\left(\frac{F_{z,k}}{m}-g\right).$$

Le pas vaut $1/25$ de seconde, soit $0{,}04$ s. Avec `m` la masse de la gondole, connue du programme, la fonction complétée s’écrit :

```python
def nouvelle_hauteur(posG, vitG, mailG):
    dt = 1.0 / 25.0
    facettes_immergees = lister_FI(mailG)
    posG = addition(posG, [0.0, 0.0, dt * vitG[2]])
    vitG = addition(vitG, [0.0, 0.0,
                           dt * (resultante(facettes_immergees) / m - 9.81)])
    return posG, vitG
```

Le calcul de position utilise encore l’ancienne `vitG`. La force porte sur les facettes de `mailG` dans leur position au moment de l’appel. Avec la vitesse initiale nulle, l’altitude ne change donc pas au tout premier pas d’Euler explicite, même si la vitesse commence à changer.

> [!PIEGE]
> Le signe `+` du canevas représente une somme physique. En Python, additionner deux listes par `+` les concatène : on obtiendrait six composantes. Il faut utiliser `addition` ou réécrire uniquement la composante d’indice `2`.

## Bilan

- **Suivre les représentations.** Dans une jointure, un identifiant relie deux tables ; dans un maillage Python, trois indexations successives mènent du maillage à une coordonnée. Pour une force, distinguer le vecteur de sa composante verticale évite de sommer les mauvaises grandeurs.
- **Analyser le coût réellement exécuté.** En Q14, l’emplacement du `return` décide si l’on traite une face ou toutes les faces. En Q24, le fait d’avancer un curseur, plutôt que de décaler les éléments d’une liste, permet de tenir le coût linéaire de la fusion.
- **Fixer le modèle de stockage avant de compter.** Une valeur en mémoire, ses chiffres dans un fichier et les séparateurs de ce fichier n’ont pas le même coût. Un seuil de compression n’a de sens qu’avec des conventions de représentation explicites.
- **Vérifier une simulation sur un cas simple.** Une face horizontale immergée au fond de la coque permet de contrôler le signe de la pression. Un départ au repos permet de contrôler quelle vitesse est utilisée dans le déplacement d Euler explicite.
