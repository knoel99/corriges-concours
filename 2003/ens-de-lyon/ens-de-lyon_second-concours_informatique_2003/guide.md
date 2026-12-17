# ENS de Lyon Second concours — Informatique 2003 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · ultrafast | 04/12/2026 | — |

## Présentation du sujet

Les deux premières parties demandent d’énumérer sans omission. L’ordre lexicographique précise quel terme peut changer et quelle queue doit suivre. La troisième partie demande de préserver l’ordre des lignes et des colonnes quand une valeur se déplace. Le sujet autorise le langage de son choix. Les programmes ci-dessous utilisent des listes Python et des indices commençant à zéro.

Sur les trois heures, on peut consacrer environ 35 minutes aux compositions, 50 minutes aux partitions et 55 minutes aux algorithmes sur les tableaux. Il reste 40 minutes pour le dénombrement final et la relecture. Une lecture complète reste profitable avant de s’arrêter à une preuve difficile.

> [!JURY]
> Le rapport de 2003 indique que les difficultés de la deuxième partie concernaient surtout le raisonnement combinatoire, celles de la troisième surtout les algorithmes. Aucun des neuf candidats n’a abordé la dernière question.

## Partie 1. Compositions

### Question 1.1.1

> [!INDICATION]
> Regrouper les réponses par premier terme. Une fois ce terme fixé, quel entier reste-t-il à composer ?

#### Solution

Voici les seize compositions de 5, par premier terme décroissant, puis par le même ordre sur leur suffixe.

- $(5)$.
- $(4,1)$.
- $(3,2)$, $(3,1,1)$.
- $(2,3)$, $(2,2,1)$, $(2,1,2)$, $(2,1,1,1)$.
- $(1,4)$, $(1,3,1)$, $(1,2,2)$, $(1,2,1,1)$, $(1,1,3)$, $(1,1,2,1)$, $(1,1,1,2)$, $(1,1,1,1,1)$.

### Question 1.1.2

> [!INDICATION]
> Dessiner cinq points en ligne et transformer chaque composition en coupures. Compter les emplacements intérieurs.

#### Solution

Alignons $n$ unités. Les $k-1$ coupures qui séparent les parts occupent des intervalles distincts parmi les $n-1$ intervalles intérieurs. Inversement, toute sélection de ces intervalles donne exactement une composition. Le nombre cherché est $\binom{n-1}{k-1}$ pour $1\le k\le n$, et zéro sinon.

### Question 1.1.3

> [!INDICATION]
> Reprendre le dessin précédent en oubliant le nombre de parts imposé.

#### Solution

Chacun des $n-1$ intervalles peut porter une coupure ou rester vide, indépendamment des autres. Il y a donc **$2^{n-1}$ compositions**.

### Question 1.2.1

> [!INDICATION]
> Repérer le dernier terme modifiable. Pourquoi changer un terme plus à gauche ferait-il sauter une composition ?

#### Solution

Soit $i$ le dernier indice où $p_i>1$. Les $t=k-i$ termes suivants valent tous 1. Une composition plus petite doit diminuer un terme à l’indice $i$ ou avant, puisque aucun 1 ne peut diminuer. Le plus grand choix inférieur conserve tout le préfixe avant $i$ puis prend $p_i-1$. Il reste $t+1$ unités. La continuation maximale les met en une seule part. Le successeur est donc $(p_1,\ldots,p_{i-1},p_i-1,t+1)$.

### Question 1.2.2

> [!INDICATION]
> Si le balayage rencontre plusieurs 1 à droite, conserver leur nombre. Avec des indices démarrant à zéro, combien d’unités reste-t-il à placer après la décrémentation ?

#### Solution

Un tableau d’entiers contient les parts dans l’ordre. Le code rend un nouveau tableau et renvoie `None` si la composition fournie est la dernière.

```python
def composition_suivante(parts):
    for i in range(len(parts) - 1, -1, -1):
        if parts[i] > 1:
            return parts[:i] + [parts[i] - 1, len(parts) - i]
    return None
```

### Question 1.2.3

> [!INDICATION]
> Distinguer produire un nouveau suffixe et écrire la composition entière. Compter le nombre de compositions dans lesquelles une coupure donnée est présente.

#### Solution

Partir de $[n]$ et appeler le programme précédent jusqu’à épuisement. Pour ce programme qui matérialise les listes, comptons les lectures et écritures d’entiers. Chaque étape coûte $O(n)$, donc le total est $O(n2^{n-1})$. Pour $n\ge2$, chacun des $n-1$ emplacements porte une coupure dans exactement $2^{n-2}$ compositions. Le nombre total de parts à produire vaut

$$2^{n-1}+(n-1)2^{n-2}=(n+1)2^{n-2}.$$

Écrire explicitement toutes les compositions coûte donc **$\Theta(n2^n)$** opérations. L’espace de travail hors sorties conservées est $O(n)$.

> [!METHODE]
> Annoncer les opérations comptées avant de donner un ordre de grandeur. La taille cumulée des sorties fournit ici une borne inférieure indépendante du choix d’algorithme.

## Partie 2. Partitions

### Question 2.1.1

> [!INDICATION]
> Après avoir choisi le premier terme, interdire au suivant de le dépasser. Utiliser la somme encore disponible pour arrêter la branche.

#### Solution

Les quinze partitions de 7 se présentent dans l’ordre suivant.

- $(7)$, $(6,1)$.
- $(5,2)$, $(5,1,1)$.
- $(4,3)$, $(4,2,1)$, $(4,1,1,1)$.
- $(3,3,1)$, $(3,2,2)$, $(3,2,1,1)$, $(3,1,1,1,1)$.
- $(2,2,2,1)$, $(2,2,1,1,1)$, $(2,1,1,1,1,1)$.
- $(1,1,1,1,1,1,1)$.

### Question 2.1.2

> [!INDICATION]
> Essayer la règle des compositions sur (4,1,1,1,1). Quel plafond doit respecter le suffixe pour que la sortie soit une partition ?

#### Solution

Comme pour les compositions, conserver le préfixe le plus long conduit à diminuer de 1 le dernier terme $p_i>1$. Posons $b=p_i-1$. Il reste $S=k-i+1$ unités à distribuer après ce terme. La décroissance impose un plafond $b$. Pour obtenir la plus grande continuation, choisir toujours la plus grande part autorisée, soit $b$ tant qu’il reste au moins $b$ unités, puis le reste positif éventuel. Cette règle maximise successivement chaque terme. Elle fournit toujours une partition et prouve qu’il n’en existe aucune autre entre les deux.

### Question 2.1.3

> [!INDICATION]
> Pour éviter une boucle qui cherche toutes les queues possibles, diviser le reste à répartir par la nouvelle part.

#### Solution

```python
def partition_suivante(parts):
    for i in range(len(parts) - 1, -1, -1):
        if parts[i] > 1:
            plafond = parts[i] - 1
            quotient, reste = divmod(len(parts) - i, plafond)
            suivante = parts[:i] + [plafond] * (1 + quotient)
            if reste:
                suivante.append(reste)
            return suivante
    return None
```

La recherche et la copie traitent au plus $k$ termes. Le suffixe écrit contient au plus $k-i+1$ parts en notation mathématique. Le coût est **$O(k)$**, soit $O(n)$ dans le pire cas, en temps et en taille de sortie. Des partitions contenant de nombreux 1 rendent ce pire cas linéaire en $n$.

### Question 2.2.1

> [!INDICATION]
> Peut-on déplacer une unité du maximum au minimum tout en gardant les parts positives, décroissantes et aussi nombreuses ?

#### Solution

Écrivons $n=kq+r$ avec $0\le r<k$. La dernière partition a **$r$ parts égales à $q+1$ suivies de $k-r$ parts égales à $q$**. Si les extrêmes d’une partition diffèrent d’au moins deux, enlever 1 à la dernière occurrence du maximum et ajouter 1 à la première occurrence du minimum conserve l’ordre et la positivité. On obtient une partition strictement inférieure. Le processus s’arrête car il y a un nombre fini de partitions. Toute partition terminale a des parts qui diffèrent d’au plus un. La somme fixe alors exactement les multiplicités ci-dessus. L’unique minimum est donc la partition annoncée.

### Question 2.2.2

> [!INDICATION]
> Après diminution du pivot, calculer la quantité minimale et la quantité maximale que les places encore libres peuvent recevoir. Tester d’abord le pivot le plus à droite.

#### Solution

Essayons les indices $i$ de $k-1$ à 1. On conserverait le préfixe strictement avant $i$, puis on remplacerait $p_i$ par $b=p_i-1$. Il reste $m=k-i$ parts à écrire et $S=1+\sum_{j>i}p_j$ unités à y placer. Le choix est réalisable exactement lorsque $b\ge1$ et $m\le S\le mb$. En effet, on peut répartir ces unités en $m$ entiers entre 1 et $b$ puis les ranger. Si le choix échoue parce que $S>mb$, diminuer davantage $p_i$ ferait augmenter la somme à répartir et baisser son plafond. Il faut donc essayer un indice plus à gauche.

Retenir le premier indice réalisable. Pour construire la plus grande queue, avec $m$ places encore libres, choisir $u=\min(b,S-m+1)$. Si $u=b$, les $m-1$ places suivantes peuvent encore recevoir $S-u$ unités entre 1 et $b$. Si $u<b$, toutes les places suivantes reçoivent 1. Recommencer avec $b=u$, $S$ remplacée par $S-u$ et $m$ par $m-1$. On a conservé le plus long préfixe réalisable, choisi la moindre diminution à son extrémité et maximisé la queue. C’est exactement le successeur de longueur $k$. Lire les sommes de suffixe de droite à gauche puis écrire la queue prend $O(k)$ opérations.

> [!PIEGE]
> Conserver le nombre de parts oblige à réserver une unité par place. Sur (3,3,1), diminuer le deuxième 3 fonctionne. Sur (3,3,2), le même geste ne laisse aucune queue admissible.

## Partie 3. Tableaux de Young

### Question 3.1.1

> [!INDICATION]
> Suivre les colonnes des déplacements successifs. Comparer la valeur éjectée à la case de même colonne sur la ligne suivante, si elle existe.

#### Solution

Dans une ligne, on remplace le premier élément supérieur à la valeur entrante. Son prédécesseur est inférieur et son successeur reste supérieur. Si l’on atteint le bout, on ajoute une case à droite. Les lignes restent donc strictement croissantes.

Supposons que $y$ ait été déplacé de la colonne $j$ à la ligne précédente. Si la ligne suivante possède une case en colonne $j$, sa valeur était supérieure à $y$. Le premier élément supérieur à $y$ est alors en colonne $h\le j$. Si la ligne suivante finit avant $j$, le remplacement ou l’ajout intervient également en $h\le j$. Au-dessus de $h$, la valeur est inférieure à $y$. Pour $h<j$, elle était située à gauche de $y$ dans sa ligne. Pour $h=j$, c’est la valeur plus petite qui vient de déplacer $y$. La case en dessous, si elle existe, reste supérieure puisque la valeur insérée remplace une valeur plus grande. En cas d’ajout à droite, il y a bien une case au-dessus, sauf sur la première ligne, et aucune case au-dessous.

Chaque remplacement descend d’une ligne. Au plus tard sur une ligne nouvelle, l’insertion s’arrête. Une seule case est ajoutée, toutes les valeurs sont conservées et les longueurs restent décroissantes. On obtient un tableau de taille **$n+1$**.

### Question 3.1.2

> [!INDICATION]
> Faire porter la valeur déplacée par une variable. Prévoir séparément la fin d’une ligne existante et l’arrivée sous la dernière ligne.

#### Solution

Le tableau est une liste de lignes. La variable `valeur` contient successivement la valeur à insérer, puis chaque valeur déplacée.

```python
def inserer(tableau, valeur):
    for ligne in tableau:
        for j, ancienne in enumerate(ligne):
            if ancienne > valeur:
                ligne[j] = valeur
                valeur = ancienne
                break
        else:
            ligne.append(valeur)
            return
    tableau.append([valeur])
```

### Question 3.2.1

> [!INDICATION]
> Essayer de supprimer la case du milieu de la première ligne du tableau formé par (1,3,7) et (2,5). Quel voisin peut combler le trou sans inverser un ordre ?

#### Solution

Localiser l’élément puis considérer sa case comme vide. Parmi les voisins disponibles à droite et en dessous, déplacer le plus petit dans la case vide. Son ancienne case devient vide. À chaque déplacement, la nouvelle valeur est plus petite que l’autre successeur éventuel. Notons $z$ la valeur que contenait à l’origine la case du trou. Les successeurs à droite et en dessous sont encore intacts et supérieurs à $z$, car le chemin ne s’est déplacé que vers la droite ou le bas. Parmi les prédécesseurs au-dessus et à gauche, celui que le trou vient de quitter contient maintenant $z$, et l’autre est intact, donc inférieur à $z$. S’il s’agit du premier trou, les deux prédécesseurs éventuels sont encore intacts. Le voisin choisi dépasse ainsi tous les prédécesseurs et reste inférieur à l’autre successeur éventuel.

Le trou avance toujours vers la droite ou le bas. Il finit dans une case sans successeur, en bout de ligne et sans case en dessous. On retire ce coin. Les longueurs des lignes demeurent décroissantes et les valeurs restantes apparaissent une fois chacune.

> [!METHODE]
> Pour vérifier un déplacement, regarder les arêtes d’ordre incidentes à la case que l’on remplit. Le reste du tableau conserve ses relations d’ordre.

### Question 3.2.2

> [!INDICATION]
> Mémoriser les coordonnées du trou. Tester l’existence des voisins avant de lire leur valeur.

#### Solution

```python
def retirer_case(tableau, i, j):
    while True:
        droite = j + 1 < len(tableau[i])
        bas = i + 1 < len(tableau) and j < len(tableau[i + 1])
        if not (droite or bas):
            tableau[i].pop()
            if not tableau[i]:
                tableau.pop(i)
            return
        if droite and (not bas or tableau[i][j + 1] < tableau[i + 1][j]):
            tableau[i][j] = tableau[i][j + 1]
            j += 1
        else:
            tableau[i][j] = tableau[i + 1][j]
            i += 1

def supprimer(tableau, valeur):
    for i, ligne in enumerate(tableau):
        for j, element in enumerate(ligne):
            if element == valeur:
                retirer_case(tableau, i, j)
                return True
    return False
```

### Question 3.3.1

> [!INDICATION]
> Partir de la case en haut à gauche et regarder comment varient les valeurs sur tout chemin qui en part vers la droite ou le bas.

#### Solution

Toute case peut être atteinte depuis le coin supérieur gauche par un chemin vers la droite et vers le bas. Les valeurs augmentent sur ce chemin. Le minimum est donc en position $(0,0)$ avec les indices du programme. Lire sa valeur, appeler `retirer_case(tableau, 0, 0)`, puis rendre la valeur lue. La recherche initiale coûte une opération, suivie d’au plus un déplacement par ligne ou colonne parcourue.

### Question 3.3.2

> [!INDICATION]
> Chercher une opération de lecture que l’on peut répéter après avoir inséré toutes les valeurs.

#### Solution

Partir du tableau vide et y insérer tous les éléments, supposés distincts. Tant qu’il reste une case, écrire son minimum puis le retirer par l’algorithme précédent. L’ensemble des valeurs encore présentes est exactement l’ensemble des valeurs non écrites. Chaque extraction écrit donc la prochaine valeur de la suite triée. Avec les parcours linéaires ci-dessus, chaque insertion ou extraction sur au plus $n$ cases coûte $O(n)$ et le tri coûte $O(n^2)$. Pour trier des valeurs comportant des égalités, on peut ordonner les couples (valeur, indice initial) lexicographiquement puis oublier l’indice à la sortie.

### Question 3.4.1

> [!INDICATION]
> Suivre la position de la plus grande étiquette. Quelles formes restent possibles quand on l’enlève ?

#### Solution

Dans un tableau rempli par les entiers de 1 à $n$, $n$ est obligatoirement dans un coin sans case à droite ni en dessous. En l’enlevant au bout de la ligne $i$, on obtient un tableau de forme $p-e_i$ rempli par $1,\ldots,n-1$, où $e_i$ vaut 1 à la position $i$ et zéro ailleurs. Réciproquement, ajouter $n$ dans le coin supprimé prolonge chaque tel tableau d’une seule manière. Les possibilités sont disjointes selon la position de $n$. Une suppression incompatible avec la forme compte pour zéro. Ainsi

$$f(p)=\sum_{i=1}^{k}f(p-e_i),\qquad f(\varnothing)=1.$$

### Question 3.4.2

> [!INDICATION]
> Examiner le changement de signe lors de la permutation de deux variables. Après division par le produit des différences, quel est le degré du quotient ? Pour trouver le coefficient de la dernière variable, n’en conserver que le terme linéaire.

#### Solution

Posons $d=k(k-1)/2$ et $\Delta(x)=\prod_{i<j}(x_i-x_j)$. Le polynôme $g(x,y)=\sum_i x_i\Delta(x+ye_i)$ est homogène de degré $d+1$ et alterné en $x_1,\ldots,x_k$. En effet, une transposition échange les termes correspondants et change le signe de chaque déterminant. Pour $x_i=x_j$, $g$ s’annule, donc $x_i-x_j$ le divise. Ces facteurs linéaires étant premiers entre eux deux à deux au sens de la factorisation, leur produit $\Delta$ divise $g$.

Le quotient est homogène de degré 1 et symétrique en les $x_i$. Il s’écrit donc $a\sum_i x_i+b y$. En $y=0$, on obtient $a=1$. Le coefficient de $y$ dans $g$ est $\sum_i x_i\partial_i\Delta(x)$. Sur chaque monôme de degré $d$ de $\Delta$, cette somme de dérivées multiplie le monôme par $d$. Ainsi $b=d$. Finalement

$$g(x,y)=\left(\sum_{i=1}^{k} x_i+\frac{k(k-1)}2y\right)\Delta(x).$$

### Question 3.4.3

> [!INDICATION]
> Décaler le numéro de chaque ligne pour faire apparaître les arguments du déterminant. Mettre les factorielles au même dénominateur, y compris pour les coins interdits.

#### Solution

Fixons le nombre $k$ de lignes en autorisant les zéros terminaux et posons $x_i=p_i+k-i$. Pour $p=0$, les $x_i$ valent $k-1,\ldots,0$. Le produit des différences $\prod_{i<j}(j-i)=\prod_{j=1}^k(j-1)!$ coïncide avec $\prod_i x_i!$. La formule donne bien 1.

Supposons la formule acquise au rang $n-1$. Pour chaque coin retirable, son terme dans la récurrence s’écrit

$$f(p-e_i)=\frac{(n-1)!}{\prod_j x_j!}\,x_i\Delta(x-e_i).$$

Si $p_i=p_{i+1}$, diminuer $p_i$ rend deux coordonnées $x_i-1$ et $x_{i+1}$ égales. Le terme algébrique est nul. Si $i=k$ et $p_k=0$, le facteur $x_k$ est nul. Ces observations éliminent également toutes les suppressions illégales dans un suffixe de zéros. La somme des termes algébriques est donc la somme de la récurrence. En appliquant la question précédente avec $y=-1$ et $\sum_i x_i=n+d$, on obtient $\sum_i x_i\Delta(x-e_i)=n\Delta(x)$. Par récurrence,

$$\boxed{f(p_1,\ldots,p_k)=\frac{n!\,\prod_{i<j}(p_i-p_j+j-i)}{\prod_{i=1}^{k}(p_i+k-i)!}}.$$

> [!PIEGE]
> Ne pas écrire la factorielle de −1 pour la dernière ligne vide. Le facteur qui multiplie le déterminant donne directement zéro.

## Bilan

Le successeur d’un objet ordonné se construit en fixant le plus long préfixe possible, puis en maximisant ce qui reste sous les contraintes. Dans une partition de longueur imposée, ces contraintes portent à la fois sur chaque part et sur le nombre de places disponibles.

Pour un tableau de Young, l’insertion descend par lignes tandis que la suppression suit un chemin vers un coin. Les deux opérations se justifient par les inégalités locales. Pour dénombrer les tableaux, enlever l’étiquette maximale dispense de suivre ce chemin. On distingue alors des formes plus petites, dont les contributions s’additionnent.
