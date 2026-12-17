# ENS de Lyon Second concours — Informatique 2004 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

Épreuve de trois heures, commune aux ENS d’Ulm et de Lyon. L’usage d’une calculatrice de poche autonome, sans imprimante ni document d’accompagnement, est autorisé. Les 16 questions portent sur des programmes qui impriment des descriptions de circuits booléens. Les premiers exemples introduisent le OU exclusif et le multiplexeur. Le compteur produit ensuite un codage thermométrique, puis un codage « 1 parmi N ». La dernière partie utilise ce compteur pour inverser un tableau en économisant des portes NON.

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

### Q1

#### Solution

La disjonction exige qu’au moins une entrée soit vraie. La négation de la conjonction exclut le cas où elles sont toutes deux vraies.

```text
D = ((A OU B) ET (NON ((A ET B))))
```

```python
def XOR(a, b, d):
    definir(d, et(ou(a, b), non(et(a, b))))
```

### Q2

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

### Q3

#### Solution

Si `C` vaut `VRAI`, le premier terme vaut `A` et le second vaut `FAUX`. Si `C` vaut `FAUX`, le premier terme vaut `FAUX` et le second vaut `B`.

```text
D = ((C ET A) OU ((NON (C)) ET B))
```

```python
def MUX(a, b, c, d):
    definir(d, ou(et(c, a), et(non(c), b)))
```

### Q4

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

## IV. Compteur à codage 1 parmi N

Les sorties du compteur sont numérotées de $0$ à $N-1$. Un tableau thermométrique de $N$ signaux commence donc par `VRAI`. Pour un compte égal à $k$, son dernier signal vrai est celui d’indice $k$.

### Q5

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

### Q6

#### Solution

Pour $k<N-1$, le seuil d’indice $k$ et son suivant diffèrent exactement quand le compte vaut $k$. Pour le dernier indice, on copie le dernier seuil, ce qui revient à prendre un seuil suivant virtuel égal à `FAUX`.

```python
def PREMIER_THERMO_EN_1_PARMI_N(t, s, n):
    XOR_Tableau(t, 0, 1, t, 1, 1, s, 0, 1, n - 1)
    definir(case(s, n - 1), case(t, n - 1))
```

La description imprimée contient **$N-1$ opérateurs NON**, un par appel à `XOR`.

### Q7

#### Solution

Les entrées thermométriques `A` et `B` sont dans l’ordre des seuils. `A` est toujours vraie. Le premier indice est sélectionné si `A` est vraie et `B` fausse. Le second est sélectionné si `B` est vraie.

```python
def THERMO_EN_1_PARMI_2(a, b, s0, s1):
    definir(s0, et(a, non(b)))
    definir(s1, b)
```

Le circuit utilise **une seule négation**, appliquée à `B`.

### Q8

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

### Q9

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

## V. Négations logiques avec moins d’opérateurs NON

Dans les fonctions auxiliaires, `entrees` et `sorties` sont des listes de noms de cases, dans l’ordre des indices choisis. On note $V_i$ et $U_i$ les signaux de rang $i$ dans ces listes, à partir du rang zéro.

### Q10

#### Solution

Chaque $V_i$ est faux par hypothèse. Sa négation est donc la constante **`VRAI`**.

```python
def INV_N_SACHANT_0_VRAI(sorties):
    for u in sorties:
        definir(u, "VRAI")
```

### Q11

#### Solution

Si le signal vrai est $V_i$, tous les autres sont faux. S’il est ailleurs, un autre signal est vrai et $V_i$ est faux. **La disjonction de toutes les entrées sauf $V_i$** donne donc $U_i$ sous l’hypothèse. La disjonction vide vaut `FAUX`.

```python
def INV_N_SACHANT_1_VRAI(entrees, sorties):
    for i, u in enumerate(sorties):
        autres = entrees[:i] + entrees[i + 1:]
        definir(u, disjonction(autres))
```

### Q12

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

### Q13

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

### Q14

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

### Q15

#### Solution

Pour $N=3$, les poids possibles vont de zéro à trois. On obtient $M=4$ et $m=2$. Le terme commun $A_3$ vaut $11$. L’appel `INV("V", "U", 1, 3, 1)` imprime un circuit de **21 ET, 13 OU et 2 NON**. Il économise une négation par rapport aux trois inversions directes.

### Q16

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

## Bilan

Les seuils positifs se calculent avec des ET et des OU. Leur unique frontière se localise par couples avec une négation par étage. Sous un poids fixé, inverser une case revient à tester un seuil sur les autres. La chaîne d’entrées emboîtées établit l’optimalité du nombre de négations.
