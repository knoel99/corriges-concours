# ENS de Lyon Second concours — Informatique 2004 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

Épreuve de trois heures, commune aux ENS d’Ulm et de Lyon. L’usage d’une calculatrice de poche autonome, sans imprimante ni document d’accompagnement, est autorisé. Les 16 questions portent sur des programmes qui impriment des descriptions de circuits booléens. Les premiers exemples introduisent le OU exclusif et le multiplexeur. Le compteur produit ensuite un codage thermométrique, puis un codage « 1 parmi N ». La dernière partie utilise ce compteur pour inverser un tableau en économisant des portes NON.

- **Q1 à Q4** demandent des cellules simples puis leur instanciation sur des tableaux parcourus avec trois pas distincts.
- **Q5 à Q9** font passer d’un nombre d’entrées vraies à des seuils, puis à une unique sortie active. Le découpage par couples rend possible une conversion récursive.
- **Q10 à Q16** construisent une inversion sous hypothèse de poids, assemblent les circuits conditionnels et comparent le nombre de négations à un minimum théorique.

En trois heures, les cellules et leurs parcours peuvent être rédigés rapidement après validation sur un exemple d’indices. Garder du temps pour préciser l’invariant des seuils, compter les portes réellement imprimées et traiter les tailles limites. Q10 et Q11 restent abordables même si la conversion récursive n’est pas achevée. Pour chaque question, chercher d’abord avec le sujet, puis ouvrir une indication si nécessaire avant de passer à la solution.

## I. Important

Les programmes sont écrits en Python 3, le langage étant au choix du candidat. Les blocs de code se complètent dans l’ordre du corrigé.

## II. Préambule

Une entrée, une sortie ou une case intermédiaire est désignée dans le programme par une chaîne telle que `"A"` ou `"W[1][2]"`. Les cases d’entrée, de sortie et de travail sont disjointes et chaque sortie est définie une fois. Chaque pas est non nul et les indices désignent des cases valides. Les bornes passées à `INV` sont inclusives lorsque le pas permet de les atteindre.

Les fonctions suivantes parenthèsent les opérateurs et impriment une définition par ligne. Les boucles, tests et appels de fonctions s’exécutent dans le générateur. Le circuit imprimé est une suite de définitions booléennes.

```python
def case(nom, *indices):
    return nom + "".join(f"[{i}]" for i in indices)


def definir(nom, formule):
    print(f"{nom} = {formule}")


def et(a, b):
    return f"({a} ET {b})"


def ou(a, b):
    return f"({a} OU {b})"


def non(a):
    return f"(NON ({a}))"


def disjonction(termes):
    """Forme une disjonction parenthésée d'une liste de formules."""
    def former(debut, fin):
        if fin - debut == 1:
            return termes[debut]
        milieu = (debut + fin) // 2
        return ou(former(debut, milieu), former(milieu, fin))

    return former(0, len(termes)) if termes else "FAUX"
```

## III. Premiers exemples

Pour une cellule, une table de vérité aide à choisir les opérateurs. Les constantes neutres sont `VRAI` pour ET et `FAUX` pour OU. Un ET avec `FAUX` et un OU avec `VRAI` donnent respectivement une valeur toujours fausse et toujours vraie. Ces règles permettent de vérifier des cellules en substituant les valeurs d’une entrée de commande.

Le programme Python décrit des connexions entre noms de signaux. Pour les tableaux, on peut contrôler une instanciation en écrivant d’abord les trois listes d’indices des cases effectivement parcourues.

### Q1

> [!INDICATION]
> Séparer les deux conditions contenues dans « une et une seule ». Chercher pour chacune une formule puis choisir comment les réunir.

#### Solution

La disjonction exige qu’au moins une entrée soit vraie. La négation de la conjonction exclut le cas où elles sont toutes deux vraies.

```text
D = ((A OU B) ET (NON ((A ET B))))
```

```python
def XOR(a, b, d):
    definir(d, et(ou(a, b), non(et(a, b))))
```

Le tableau suivant contrôle les deux sous-expressions utilisées par `XOR`. Dans les exemples, $0$ désigne `FAUX` et $1$ désigne `VRAI`.

| A | B | A OU B | A ET B | D |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 | 1 |
| 1 | 0 | 1 | 0 | 1 |
| 1 | 1 | 1 | 1 | 0 |

> [!METHODE]
> Quand une cellule servira plusieurs fois, compter ses portes avant de choisir sa formule. La façon d’écrire la même fonction booléenne change le nombre d’opérateurs émis.

### Q2

> [!INDICATION]
> Fixer un rang dans le parcours, indépendamment des indices réels des tableaux.

> [!INDICATION]
> Pour chaque tableau, exprimer l’indice à ce rang en utilisant son propre début et son propre pas.

#### Solution

Au rang `j`, la case de chaque tableau est son indice de départ augmenté de `j` fois son propre pas. On imprime un OU exclusif par rang.

```python
def XOR_Tableau(r, debut_r, pas_r, s, debut_s, pas_s,
                t, debut_t, pas_t, nombre):
    for j in range(nombre):
        XOR(case(r, debut_r + j * pas_r),
            case(s, debut_s + j * pas_s),
            case(t, debut_t + j * pas_t))
```

Par exemple, `XOR_Tableau("R", 1, 2, "S", 4, 1, "T", 0, 3, 2)` associe d’abord `R[1]` à `S[4]` pour `T[0]`, puis `R[3]` à `S[5]` pour `T[3]`. Les deux rangs du parcours déterminent les deux définitions. Un nombre de rangs nul donne une description vide.

> [!PIEGE]
> Le dernier indice dépend du tableau. Une boucle pilotée par le nombre de cases permet d’utiliser des pas différents sans transformer un indice de `R` en indice de `S`.

### Q3

> [!INDICATION]
> Étudier les deux valeurs de la commande. Quel opérateur permet de laisser passer un signal ou de le forcer à FAUX selon cette commande ?

#### Solution

Si `C` vaut `VRAI`, le premier terme vaut `A` et le second vaut `FAUX`. Si `C` vaut `FAUX`, le premier terme vaut `FAUX` et le second vaut `B`.

```text
D = ((C ET A) OU ((NON (C)) ET B))
```

```python
def MUX(a, b, c, d):
    definir(d, ou(et(c, a), et(non(c), b)))
```

Une vérification rapide consiste à prendre des données différentes. Pour `A` vraie et `B` fausse, la sortie suit `C`. En échangeant les données, la sortie suit sa négation. Quand les données coïncident, la sortie conserve leur valeur pour les deux commandes.

> [!METHODE]
> Vérifier une formule de multiplexage en substituant successivement les deux constantes à la commande. Dans chaque vérification, laisser les variables de données symboliques pour couvrir tous leurs cas.

### Q4

> [!INDICATION]
> Reprendre le parcours de Q2. Repérer quel paramètre de `MUX` désigne le même signal à tous les rangs.

#### Solution

On réutilise la même commande `c` à chaque rang et on avance dans chaque tableau selon son pas.

```python
def MUX_Tableau(r, debut_r, pas_r, s, debut_s, pas_s,
                t, debut_t, pas_t, c, nombre):
    for j in range(nombre):
        MUX(case(r, debut_r + j * pas_r),
            case(s, debut_s + j * pas_s),
            c,
            case(t, debut_t + j * pas_t))
```

Avec `R` parcouru aux indices $1$ et $3$, `S` aux indices $2$ et $5$, et `T` aux indices $0$ et $2$, la sortie `T[2]` est le multiplexage de `R[3]` et `S[5]`. Ce sont les noms de ces cases que reçoit `MUX`. Le générateur laisse la valeur de la commande à déterminer pour chaque évaluation du circuit.

> [!PIEGE]
> Une chaîne Python telle que `"C"` a une valeur de vérité en Python sans rapport avec le signal `C`. Le multiplexeur de Q4 se construit en transmettant le nom de la commande à `MUX`.

## IV. Compteur à codage 1 parmi N

Les sorties du compteur sont numérotées de $0$ à $N-1$. Un tableau thermométrique de $N$ signaux commence donc par `VRAI`. Pour un compte égal à $k$, son dernier signal vrai est celui d’indice $k$.

Un seuil « au moins $k$ » est monotone en les entrées. Passer une entrée de faux à vrai préserve un seuil déjà atteint. En revanche, si l’on fixe les entrées et que l’on augmente $k$, les seuils deviennent de plus en plus exigeants. Cette deuxième propriété donne la suite initiale de signaux vrais, suivie des signaux faux. Le codage « 1 parmi N » désigne un seul indice.

### Q5

> [!INDICATION]
> Introduire une information sur un préfixe de l’entrée. Préciser les deux indices dont elle dépend.

> [!INDICATION]
> En ajoutant une case au préfixe, distinguer le cas où l’ancien préfixe suffit à atteindre le seuil de celui où la nouvelle case est nécessaire.

#### Solution

On note $X_i$ l’entrée de rang $i$, numéroté à partir de un. Le signal $P_{i,k}$ indique si le préfixe de longueur $i$ atteint le seuil d’ordre $k$. Le seuil d’ordre zéro vaut toujours `VRAI`.

Pour $1<k<i$, il y a deux possibilités. Soit les $i-1$ premières entrées suffisent, soit $X_i$ est vraie et l’ancien préfixe atteint le seuil précédent.

$$
P_{i,k}=P_{i-1,k}\lor (X_i\land P_{i-1,k-1})
$$

Pour $k=1$, une disjonction avec $X_i$ suffit à partir de la deuxième ligne. Sur la diagonale, toutes les entrées du préfixe doivent être vraies. Pour $i=1$, le seuil positif est une copie de $X_1$. Ces formules établissent l’invariant par récurrence sur $i$.

```python
def table_seuils(entrees, w):
    definir(case(w, 0, 0), "VRAI")
    for i, x in enumerate(entrees, start=1):
        definir(case(w, i, 0), "VRAI")
        if i == 1:
            definir(case(w, i, 1), x)
            continue

        definir(case(w, i, 1), ou(case(w, i - 1, 1), x))
        for k in range(2, i):
            avec_x = et(x, case(w, i - 1, k - 1))
            definir(case(w, i, k), ou(case(w, i - 1, k), avec_x))
        definir(case(w, i, i), et(case(w, i - 1, i - 1), x))


def THERMOMETRE(r, t, n, w, debut=0, pas=1):
    """Imprime n seuils pour les n - 1 cases choisies dans r."""
    entrees = [case(r, debut + j * pas) for j in range(n - 1)]
    table_seuils(entrees, w)
    for k in range(n):
        definir(case(t, k), case(w, n - 1, k))
```

**La sortie `T[k]` est le seuil $P_{N-1,k}$.** La ligne $i$ pour $i\ge 2$ coûte $i-1$ ET et autant de OU. Pour $L$ entrées, la table utilise donc $\binom{L}{2}$ portes de chaque type et zéro NON.

Pour les entrées $(1,0,1)$, les seuils du préfixe de longueur deux valent $(1,1,0)$ dans l’ordre des seuils zéro, un et deux. En ajoutant la dernière entrée, le seuil d’ordre deux devient vrai grâce au seuil d’ordre un de la ligne précédente. Le seuil d’ordre trois reste faux, puisque la deuxième entrée est fausse.

> [!METHODE]
> Dans une programmation dynamique, préciser avant de coder le sens d’une case et les indices définis à chaque ligne. Ici, la colonne zéro représente un seuil toujours atteint. Les seuils supérieurs à la longueur du préfixe seraient toujours faux. Les formules de bord évitent de lire ces cases hors du triangle.

### Q6

> [!INDICATION]
> Sur un thermomètre valide, repérer la forme de la suite de valeurs avant et après la dernière case vraie.

> [!INDICATION]
> Chercher quelle paire de seuils consécutifs change de valeur. Traiter le bord droit à part.

#### Solution

Pour $k<N-1$, le seuil d’indice $k$ et son suivant diffèrent exactement quand le compte vaut $k$. Pour le dernier indice, on copie le dernier seuil, ce qui revient à prendre un seuil suivant virtuel égal à `FAUX`.

```python
def PREMIER_THERMO_EN_1_PARMI_N(t, s, n):
    XOR_Tableau(t, 0, 1, t, 1, 1, s, 0, 1, n - 1)
    definir(case(s, n - 1), case(t, n - 1))
```

La description imprimée contient **$N-1$ opérateurs NON**, un par appel à `XOR`.

Prenons quatre seuils de valeurs $(1,1,0,0)$. Les différences entre voisins valent $(0,1,0)$. La copie du dernier seuil fixe la dernière sortie à zéro. Si les quatre seuils valent un, toutes les comparaisons donnent zéro et la copie du dernier seuil suffit à désigner le maximum.

> [!PIEGE]
> Compter les occurrences dans les lignes effectivement imprimées. Une éventuelle simplification d’une formule sachant que le premier seuil vaut toujours vrai produirait une autre description.

### Q7

> [!INDICATION]
> Énumérer les deux entrées thermométriques valides. Regarder quel signal permet de les distinguer.

#### Solution

Les entrées thermométriques `A` et `B` sont dans l’ordre des seuils. `A` est toujours vraie. Le premier indice est sélectionné si `A` est vraie et `B` fausse. Le second est sélectionné si `B` est vraie.

```python
def THERMO_EN_1_PARMI_2(a, b, s0, s1):
    definir(s0, et(a, non(b)))
    definir(s1, b)
```

Le circuit utilise **une seule négation**, appliquée à `B`.

Le contrôle peut se faire sur les deux seules lignes de la table utiles ici.

| A | B | Première sortie | Seconde sortie |
|---|---|---|---|
| 1 | 0 | 1 | 0 |
| 1 | 1 | 0 | 1 |

Quand `B` passe de faux à vrai, la première sortie décroît. Une expression à base de ET et de OU resterait croissante avec les entrées. L’unique NON est donc déjà nécessaire pour cette cellule, même sur ses seules entrées valides.

### Q8

> [!INDICATION]
> Numéroter les couples à partir de zéro. Si le dernier signal vrai était à l’une ou l’autre position d’un même couple, quel signal de ce couple serait vrai dans les deux cas ?

> [!INDICATION]
> Après la conversion du tableau réduit, tous les couples sauf un sont écartés. Chercher comment utiliser les signaux de sélection pour lire les deux cases de ce couple avec des ET et des OU.

#### Solution

Soit $k$ l’indice du dernier signal vrai parmi les $2N$ entrées. On forme le thermomètre des premières cases de couple.

$$
P[j]=T[2j]
$$

Son dernier signal vrai porte l’indice $q=\lfloor k/2\rfloor$. La conversion à $N$ entrées donne un tableau `H` dont seule la case d’indice $q$ est vraie. Avec $J=\{0,\ldots,N-1\}$, on lit les deux signaux du couple sélectionné par deux disjonctions de conjonctions.

$$
F=\bigvee_{j\in J}\bigl(H[j]\land T[2j]\bigr)
$$

$$
G=\bigvee_{j\in J}\bigl(H[j]\land T[2j+1]\bigr)
$$

Ainsi `F` est vraie et `G` est vraie exactement si $k$ est impair. La cellule de Q7 appliquée à `F` et `G` fournit `B[0]` et `B[1]`. La sortie complète concatène les couples suivants, pour chaque $j$.

$$
S[2j]=H[j]\land B[0]
$$

$$
S[2j+1]=H[j]\land B[1]
$$

La seule sortie vraie est celle d’indice $k$. En dehors des deux conversions prescrites, la méthode utilise uniquement des ET et des OU.

Sur huit seuils avec cinq pour dernier indice vrai, les couples sont $(1,1)$, $(1,1)$, $(1,1)$ et $(0,0)$. Leur réduction donne $(1,1,1,0)$ et la conversion sélectionne le couple d’indice deux. Si l’on s’arrête plutôt à l’indice quatre, le même couple est sélectionné, avec la seconde case fausse. La réduction détermine donc la position du couple, puis la cellule à deux entrées détermine la position dans ce couple.

> [!METHODE]
> Un tableau dont une seule case est vraie sert de commande de sélection. Dans une disjonction de conjonctions, les facteurs de commande éteignent tous les termes sauf celui de la case choisie.

### Q9

> [!INDICATION]
> Identifier les plus petites tailles et le travail à émettre à un étage quelconque. Suivre l’unique appel récursif de Q8.

> [!INDICATION]
> Vérifier quels noms peuvent être construits à partir du niveau courant. Pour le décompte, relever la seule sous-cellule qui ajoute une négation.

#### Solution

On applique Q8 récursivement. À taille un, on copie l’unique seuil. À taille deux, on utilise directement Q7. Le niveau de récursion réserve des cases distinctes dans `w`.

```python
def THERMO_EN_1_PARMI_N(t, s, n, w):
    if n < 1 or (n & (n - 1)) != 0:
        raise ValueError("la taille doit être une puissance de deux")

    def produire(t, s, n, niveau):
        if n == 1:
            definir(case(s, 0), case(t, 0))
            return
        if n == 2:
            THERMO_EN_1_PARMI_2(case(t, 0), case(t, 1),
                                case(s, 0), case(s, 1))
            return

        moitie = n // 2
        paires = case(w, niveau, 0)
        choix = case(w, niveau, 1)
        signaux = case(w, niveau, 2)
        position = case(w, niveau, 3)

        for j in range(moitie):
            definir(case(paires, j), case(t, 2 * j))
        produire(paires, choix, moitie, niveau + 1)

        for parite in range(2):
            termes = [et(case(choix, j), case(t, 2 * j + parite))
                      for j in range(moitie)]
            definir(case(signaux, parite), disjonction(termes))
        THERMO_EN_1_PARMI_2(case(signaux, 0), case(signaux, 1),
                            case(position, 0), case(position, 1))

        for j in range(moitie):
            for parite in range(2):
                definir(case(s, 2 * j + parite),
                        et(case(choix, j), case(position, parite)))

    produire(t, s, n, 0)
```

L’induction sur la taille découle de Q8. À chaque niveau non terminal, seule la cellule de Q7 ajoute un NON. Elle en utilise aussi un à la taille deux.

$$
\boxed{L_{\mathrm c}(N)=\log_2 N}
$$

Pour le décompte de Q14, notons $E_{\mathrm c}$ et $O_{\mathrm c}$ les nombres de ET et de OU de cette conversion. Pour $N\ge 4$, les deux signaux extraits utilisent ensemble $N$ ET et $N-2$ OU. Les sorties utilisent $N$ ET, et la cellule de Q7 ajoute un ET.

$$
E_{\mathrm c}(N)=E_{\mathrm c}(N/2)+2N+1
$$

$$
O_{\mathrm c}(N)=O_{\mathrm c}(N/2)+N-2
$$

La taille un coûte zéro porte. Avec un ET et zéro OU à la taille deux, la somme des coûts pour $N\ge 2$ donne les expressions suivantes.

$$
E_{\mathrm c}(N)=4N-8+\log_2 N
$$

$$
O_{\mathrm c}(N)=2N-2-2\log_2 N
$$

Renommer chaque étage garantit que ses signaux intermédiaires appartiennent à des cases différentes. Le premier tableau d’un étage apparaît avant l’appel qui l’utilise. Les autres sorties de l’étage utilisent ensuite le choix imprimé par l’appel récursif. Cet ordre permet de lire la description comme une suite de calculs.

Pour huit signaux, les tailles successives sont huit, quatre et deux. Les deux premiers étages ajoutent respectivement 17 et 9 ET, puis la taille deux en ajoute un. Les OU proviennent des lectures des deux signaux à chacun des deux étages supérieurs, pour 6 puis 2 OU. On retrouve donc 27 ET, 8 OU et 3 NON.

> [!PIEGE]
> Les sources de coût sont les portes écrites, y compris la cellule à deux sorties. Les copies et le contrôle de la puissance de deux avec `&` appartiennent respectivement au câblage et au générateur.

## V. Négations logiques avec moins d’opérateurs NON

Dans les fonctions auxiliaires, `entrees` et `sorties` sont des listes de noms de cases, dans l’ordre des indices choisis. On note $V_i$ et $U_i$ les signaux de rang $i$ dans ces listes, à partir du rang zéro.

Deux faits de cours interviennent. D’abord une composition d’opérateurs ET et OU est croissante en chacune de ses entrées. Ensuite, pour analyser un circuit combinatoire, on peut ranger ses portes dans un ordre où chacune vient après celles dont elle dépend. Ici, les définitions émises construisent directement cet ordre. Pour économiser les inversions, on exploitera l’information sur le poids global de l’entrée, puis on évaluera combien de décroissances une porte NON peut introduire.

### Q10

> [!INDICATION]
> Demander quelle valeur est connue avant même de lire une case. Traduire directement sa négation par une constante.

#### Solution

Chaque $V_i$ est faux par hypothèse. Sa négation est donc la constante **`VRAI`**.

```python
def INV_N_SACHANT_0_VRAI(sorties):
    for u in sorties:
        definir(u, "VRAI")
```

Par exemple, pour les cases parcourues aux indices $1$, $3$ et $5$, la fonction reçoit la liste des trois noms de sortie et émet trois constantes. L’hypothèse donne déjà toutes les valeurs à écrire. Elle sera contrôlée à Q14 à l’aide d’un signal commun.

### Q11

> [!INDICATION]
> Fixer une sortie, puis comparer le cas où l’unique entrée vraie se trouve au même rang avec celui où elle se trouve ailleurs.

> [!INDICATION]
> Chercher une formule positive qui détecte la présence d’une entrée vraie en dehors du rang fixé.

#### Solution

Si le signal vrai est $V_i$, tous les autres sont faux. S’il est ailleurs, un autre signal est vrai et $V_i$ est faux. **La disjonction de toutes les entrées sauf $V_i$** donne donc $U_i$ sous l’hypothèse. La disjonction vide vaut `FAUX`.

```python
def INV_N_SACHANT_1_VRAI(entrees, sorties):
    for i, u in enumerate(sorties):
        autres = entrees[:i] + entrees[i + 1:]
        definir(u, disjonction(autres))
```

Sur les cases `V[1]`, `V[3]` et `V[5]`, la définition de `U[3]` est `(V[1] OU V[5])`. Si `V[5]` porte l’unique vrai, la sortie `U[3]` vaut vrai. Si `V[3]` le porte, les deux entrées de la disjonction valent faux.

> [!PIEGE]
> Le raisonnement utilise l’hypothèse de poids un. Avec deux entrées vraies dont `V[3]`, la disjonction des autres pourrait être vraie en même temps que `V[3]`.

### Q12

> [!INDICATION]
> Comparer le poids de tout le tableau et celui du tableau privé d’une case. Préciser le seuil qui distingue les deux valeurs possibles de la case retirée.

> [!INDICATION]
> Pour partager les calculs entre sorties, couper de part et d’autre du rang retiré. Décrire les paires de seuils compatibles avec les deux longueurs obtenues.

#### Solution

Si les entrées contiennent exactement $K$ signaux vrais, $V_i$ est faux exactement quand les autres en contiennent au moins $K$.

Pour obtenir ce seuil, on répartit les $K$ signaux requis entre les $i$ cases à gauche et les $N-1-i$ cases à droite. Pour chaque répartition possible, on forme la conjonction des deux seuils, puis on prend la disjonction de ces termes.

Si une conjonction est vraie, les deux côtés contiennent ensemble au moins $K$ signaux vrais. Réciproquement, si les deux côtés en contiennent au moins $K$ au total, on peut choisir $K$ signaux vrais et prendre la répartition fournie par ce choix. Un seuil d’ordre zéro est neutre dans une conjonction. Pour $K=0$, la réponse est uniformément vraie, et pour $K=N$, elle est uniformément fausse.

Les seuils de gauche se lisent dans une table de préfixes et ceux de droite dans la table des préfixes de l’entrée renversée. Chacune peut s’arrêter à la longueur $N-1$. Le paramètre facultatif `seuils` permet de passer les deux tables déjà émises, dans l’ordre gauche puis droite.

```python
def INV_N_SACHANT_K_VRAI(entrees, sorties, k, w="W", seuils=None):
    n = len(entrees)
    if not 0 <= k <= n:
        raise ValueError("le nombre de signaux vrais doit être compris entre 0 et n")
    if k == 0:
        INV_N_SACHANT_0_VRAI(sorties)
        return
    if k == n:
        for u in sorties:
            definir(u, "FAUX")
        return

    if seuils is None:
        gauche = case(w, 0)
        droite = case(w, 1)
        table_seuils(entrees[:-1], gauche)
        table_seuils(entrees[:0:-1], droite)
    else:
        gauche, droite = seuils

    for i, u in enumerate(sorties):
        longueur_droite = n - 1 - i
        premier = max(0, k - longueur_droite)
        dernier = min(k, i)
        termes = []
        for a in range(premier, dernier + 1):
            b = k - a
            if a == 0:
                termes.append(case(droite, longueur_droite, b))
            elif b == 0:
                termes.append(case(gauche, i, a))
            else:
                termes.append(et(case(gauche, i, a),
                                 case(droite, longueur_droite, b)))
        definir(u, disjonction(termes))
```

Prenons cinq cases et un poids de deux, pour la sortie du milieu. Chaque côté possède deux cases. Les répartitions requises sont $(0,2)$, $(1,1)$ et $(2,0)$. On accepte donc si les deux cases de droite sont vraies, ou si chaque côté en contient au moins une de vraie, ou si les deux cases de gauche sont vraies. Cette construction accède aux seuils de chaque côté sans consulter la case du milieu.

> [!METHODE]
> Pour réutiliser des seuils sur la gauche et la droite d’une case supprimée, indexer les tables par longueur. Inverser l’ordre des entrées rend les suffixes accessibles par le même calcul de préfixes, car le nombre de vrais est invariant par renversement.

### Q13

> [!INDICATION]
> Pour compter les termes, fixer la part du seuil demandée à gauche et compter les rangs de sortie qui l’admettent.

> [!INDICATION]
> Regarder quand il faut réellement un ET dans un terme. Pour les OU, compter les jonctions d’une disjonction binaire et ajouter la construction des tables si elle a lieu.

#### Solution

Si $K$ vaut zéro ou $N$, **les deux nombres d’opérateurs sont nuls**. Supposons $1\le K<N$. Chaque table autonome de seuils contient $\binom{N-1}{2}$ ET et autant de OU.

Fixons la part gauche $a$ entre zéro et $K$. Les rangs compatibles vont de $a$ à $N-1-(K-a)$ inclus. Il y en a donc $N-K$.

On obtient $(K+1)(N-K)$ termes au total. Ceux qui utilisent un ET correspondent aux $K-1$ choix qui laissent un seuil positif de chaque côté. Pour une sortie, $d$ termes demandent $d-1$ OU. Chaque sortie possède au moins un terme.

Par conséquent, pour un appel autonome à Q12, les décomptes sont les suivants.

$$
\boxed{E_{12}(N,K)=(N-1)(N-2)+(K-1)(N-K)}
$$

$$
\boxed{O_{12}(N,K)=(N-1)(N-2)+(K+1)(N-K)-N}
$$

Avec deux tables déjà émises, la contribution de l’appel est donnée par les mêmes expressions privées du terme $(N-1)(N-2)$.

Le calcul par rang de sortie demanderait de traiter séparément les positions du bord et celles du milieu. En fixant d’abord la part gauche, toutes les valeurs de cette part donnent des intervalles de rangs de même longueur. Ainsi, pour cinq cases et un poids de deux, chacune des trois répartitions est valable pour trois rangs. Il y a neuf termes, dont trois conjonctions de deux seuils positifs. Les cinq disjonctions utilisent ensemble quatre OU. Chaque table de longueur quatre utilise six portes de chaque type. L’appel autonome émet donc quinze ET et seize OU.

### Q14

> [!INDICATION]
> Commencer par faire la liste des poids possibles. Chercher comment donner au thermomètre une longueur acceptée par Q9 tout en gardant la position de sa frontière.

> [!INDICATION]
> Utiliser les signaux fournis par le convertisseur pour décider quelle formule conditionnelle influence chaque sortie. Examiner les deux poids extrêmes.

> [!INDICATION]
> Repérer quelles tables de seuils peuvent servir dans plusieurs cas. Compter à part leur construction, la conversion et le raccordement des sorties.

#### Solution

On calcule les $N+1$ seuils et on complète le thermomètre par `FAUX` jusqu’à la plus petite puissance de deux $M$ qui peut les contenir. Le prolongement conserve l’indice du dernier signal vrai. La conversion donne des signaux `H[k]`, et `H[k]` est vrai exactement quand le poids, c’est-à-dire le nombre d’entrées vraies, vaut $k$.

Pour chaque $k$ de $I=\{1,\ldots,N-1\}$, on calcule la sortie candidate `C[k][i]` de Q12 et on la combine avec `H[k]`. Le cas $k=0$ contribue directement par `H[0]` puisque toutes les sorties doivent alors être vraies. Le cas $k=N$ contribue par la constante fausse à chaque sortie. Ainsi, une seule hypothèse détermine les sorties pour chaque entrée.

$$
U_i=H[0]\lor\bigvee_{k\in I}\bigl(H[k]\land C[k][i]\bigr)
$$

La table de préfixes produite par `THERMOMETRE` sert aussi à toutes les sorties candidates. Il reste à calculer les seuils des suffixes une seule fois.

```python
def INV(v, u, debut, fin, pas, w="W"):
    if pas == 0:
        raise ValueError("le pas doit être non nul")
    arret = fin + (1 if pas > 0 else -1)
    indices = range(debut, arret, pas)
    n = len(indices)
    if n == 0:
        return

    entrees = [case(v, i) for i in indices]
    sorties = [case(u, i) for i in indices]
    thermometre, poids, gauche, droite, candidats, conversion = (
        case(w, j) for j in range(6)
    )

    taille = 1
    while taille < n + 1:
        taille *= 2

    THERMOMETRE(v, thermometre, n + 1, gauche, debut, pas)
    for k in range(n + 1, taille):
        definir(case(thermometre, k), "FAUX")
    THERMO_EN_1_PARMI_N(thermometre, poids, taille, conversion)

    if n > 1:
        table_seuils(entrees[:0:-1], droite)
    for k in range(1, n):
        sorties_cas = [case(candidats, k, j) for j in range(n)]
        INV_N_SACHANT_K_VRAI(entrees, sorties_cas, k,
                             seuils=(gauche, droite))

    for j, sortie in enumerate(sorties):
        termes = [case(poids, 0)]
        for k in range(1, n):
            termes.append(et(case(poids, k), case(candidats, k, j)))
        definir(sortie, disjonction(termes))
```

Pour $N\ge 1$, posons

$$
m=\lceil\log_2(N+1)\rceil
$$

$$
M=2^m
$$

Les préfixes et les suffixes utilisent ensemble $\binom{N}{2}+\binom{N-1}{2}$ portes de chaque type ET et OU, soit $(N-1)^2$. D’après Q13, la contribution des appels avec tables communes se calcule par les sommes suivantes.

$$
\sum_{k\in I}(k-1)(N-k)=\binom{N}{3}
$$

$$
\sum_{k\in I}k(N-k-1)=\binom{N}{3}
$$

Dans la première somme on compte les triplets strictement croissants de $\{1,\ldots,N\}$ en fixant l’élément du milieu à $k$. Dans la seconde on le fixe à $k+1$. Les facteurs de la seconde somme viennent de la simplification du nombre de OU de Q13.

La sélection finale utilise $N-1$ ET et $N-1$ OU par sortie. Si l’on pose

$$
A_N=(N-1)^2+\binom{N}{3}+N(N-1)
$$

alors les totaux, conversion de Q9 incluse, sont

$$
\boxed{\#\mathrm{ET}=A_N+4M-8+m}
$$

$$
\boxed{\#\mathrm{OU}=A_N+2M-2-2m}
$$

$$
\boxed{\#\mathrm{NON}=m}
$$

Pour une plage vide, le générateur n’imprime aucune porte.

Avec quatre entrées, le thermomètre doit contenir les seuils d’ordres zéro à quatre. On le complète avec trois constantes fausses pour atteindre huit signaux. Si tout est vrai, le signal de poids quatre commande le résultat tout faux. Sur un poids intermédiaire, la valeur de la formule de Q12 est garantie pour cette branche. Les termes des autres branches sont neutralisés par leur signal de poids.

Les deux tables de seuils jouent des rôles différents. Les préfixes sont calculés jusqu’à la longueur totale pour donner le thermomètre. Les suffixes s’arrêtent à la longueur $N-1$, suffisante pour la droite de n’importe quelle case retirée. Le passage par `seuils` réemploie les noms de ces cases dans tous les appels. Le calcul de la taille par doublements est entier et fonctionne aussi pour $N=1$.

> [!METHODE]
> Dans un circuit qui combine plusieurs hypothèses exclusives, vérifier séparément la couverture des cas et la correction de la formule sur chaque cas. La taille du circuit s’obtient en comptant les portes partagées au moment de leur définition.

### Q15

> [!INDICATION]
> Faire l’inventaire des poids possibles de trois entrées. Reprendre la taille de conversion puis les coûts de Q14.

#### Solution

Pour $N=3$, les poids possibles vont de zéro à trois. On obtient $M=4$ et $m=2$. Le terme commun $A_3$ vaut $11$. L’appel `INV("V", "U", 1, 3, 1)` imprime un circuit de **21 ET, 13 OU et 2 NON**. Il économise une négation par rapport aux trois inversions directes.

Pour les entrées vrai, faux, vrai, le poids deux est sélectionné. Dans cette branche, chaque sortie teste si les deux autres entrées sont vraies. C’est le cas uniquement pour la case centrale. On obtient faux, vrai, faux, ce qui vérifie sur un exemple l’utilisation de la sélection par poids.

### Q16

> [!INDICATION]
> Comparer deux vecteurs d’entrée qui ne diffèrent que par le passage d’une case de FAUX à VRAI. Que peut faire une formule constituée de ET et de OU ? Que doit faire l’inversion ?

> [!INDICATION]
> Enchaîner de tels passages. Considérer les portes NON dans l’ordre de leurs dépendances et chercher en combien de portions une porte peut couper une portion déjà monotone.

#### Solution

Considérons un circuit combinatoire de $N$ inversions qui utilise $p$ portes NON. Ordonnons ces portes dans un ordre compatible avec les dépendances du circuit. Parcourons la chaîne de $N+1$ entrées qui part de toutes les cases fausses et met une nouvelle case à vrai à chaque pas.

Au départ, la chaîne forme un seul bloc contigu, sur lequel les entrées sont croissantes au sens large. Supposons qu’après $r$ portes NON on ait au plus $2^r$ blocs dans lesquels les sorties de ces portes sont constantes. L’entrée de la porte suivante est une combinaison de ET et OU des entrées du circuit et des sorties des portes NON déjà traitées. Elle est donc croissante sur chaque bloc. La sortie de cette nouvelle porte a au plus un passage de vrai à faux par bloc. Couper en ce point, quand il existe, donne au plus deux sous-blocs où elle est constante.

Après traitement des $p$ portes, toutes les sorties du circuit sont croissantes au sens large à l’intérieur de chacun des $2^p$ blocs au plus, car les signaux restants sont obtenus par ET et OU. Or, dans la chaîne choisie, chaque pas force la sortie correspondant à la nouvelle entrée vraie à passer de vrai à faux. Chaque bloc contient donc un seul état au plus.

$$
N+1\le 2^p
$$

La construction de Q14 atteint cette borne. **Le minimum est de deux NON pour trois entrées**, et en général il vaut

$$
\boxed{p_{\min}(N)=\lceil\log_2(N+1)\rceil}
$$

Voici la chaîne pour trois entrées. Elle impose trois décroissances successives dans le vecteur des sorties.

| Entrées sur la chaîne | Sorties inversées |
|---|---|
| 000 | 111 |
| 100 | 011 |
| 110 | 001 |
| 111 | 000 |

Avec une seule porte NON, son entrée est croissante le long de toute la chaîne. Après avoir coupé à l’éventuelle bascule de cette porte, il reste au plus deux blocs, alors que quatre états exigent quatre blocs. Le principe de la preuve générale est de répéter la coupure chaque fois qu’une nouvelle porte peut provoquer une décroissance.

> [!METHODE]
> Pour prouver un minimum de portes, choisir des entrées successives qui obligent les sorties à décroître. Suivre la grandeur que chaque porte autorisée peut modifier. Ici, l’ordre des dépendances permet de faire le raisonnement même si les portes NON occupent plusieurs étages.

## Bilan

- **Circuits élémentaires.** Vérifier la formule d’une cellule par substitution ou table de vérité. Pour une instanciation sur des tableaux, choisir le rang comme variable de boucle et en déduire chaque indice.
- **Seuils.** Retrouver la récurrence de Q5 par le passage d’un préfixe au suivant. La réemployer sur l’entrée renversée pour traiter les suffixes à Q12.
- **Récursion et comptage.** Pour Q8 et Q9, suivre sur un exemple la position de la dernière case vraie, puis écrire le coût d’un étage avant de sommer sur les tailles.
- **Sélection et borne inférieure.** À Q14, distinguer la validité des formules sous hypothèse du choix de l’hypothèse. À Q16, relire la preuve en suivant sur la chaîne la découpe produite par chaque porte NON.

Les prérequis à revoir sont les tables de vérité, les invariants de boucle, la récurrence et les sommes finies. Q5 est un exercice classique de programmation dynamique à deux indices. Q8 illustre une réduction de problème par regroupement, et Q13 un double comptage utile quand le coût varie selon la position.

Les seuils positifs se calculent avec des ET et des OU. Leur unique frontière se localise par couples avec une négation par étage. Sous un poids fixé, inverser une case revient à tester un seuil sur les autres. La chaîne d’entrées emboîtées établit l’optimalité du nombre de négations.
