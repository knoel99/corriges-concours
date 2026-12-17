# ENS de Lyon Second concours — Informatique 2007 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

L’épreuve « Évaluation de polynômes » dure trois heures, sans documents ni calculatrice. Les 26 questions étudient successivement le nombre d’opérations, la hauteur d’un graphe de calcul et le temps d’exécution sur un processeur à quatre unités. Le langage des pseudo-programmes est au choix. Les algorithmes sont donnés en Python et les programmes machine dans la notation du sujet.

## Partie I — Généralités

La partie couvre I.1 « Évaluation de la forme développée », I.2 « Schéma de Horner » et I.3 « Polynômes particuliers ».

### QI-1

#### Solution

Le coefficient d’indice `k` est `a[k]`. La somme part de `a[0]` et la première puissance utile est `x`.

```python
def evaluer_developpee(n, x, a):
    somme = a[0]
    puissance = x
    for k in range(1, n + 1):
        # puissance contient x à la puissance k.
        somme += a[k] * puissance
        if k < n:
            puissance *= x
    return somme
```

Après l’itération `k`, `somme` contient les termes d’indices 0 à `k`. Le programme renvoie aussi directement le coefficient constant pour `n = 0`.

### QI-2

#### Solution

Pour $n\ge 1$, il y a $n$ produits par les coefficients, $n-1$ produits pour passer d’une puissance à la suivante et $n$ additions. Le nombre total vaut

$$
\boxed{N=3n-1}.
$$

Pour $n=0$, le coût est nul.

### QI-3

#### Solution

```python
def evaluer_horner(n, x, a):
    valeur = a[n]
    for k in range(n - 1, -1, -1):
        # Le suffixe de coefficients déjà traité est décalé d'un rang.
        valeur = a[k] + x * valeur
    return valeur
```

Après le traitement de l’indice $k$, la variable `valeur` contient $v_k$ avec

$$
v_k=\sum_{j=k}^n a_j x^{j-k}.
$$

La propriété est vraie à l’initialisation pour $k=n$. Multiplier par $x$ et ajouter le coefficient suivant maintient la propriété. Au rang zéro, le résultat est **$P(x)$**.

### QI-4

#### Solution

Chacune des $n$ itérations effectue une multiplication et une addition, pour **$2n$ opérations** au total.

### QI-5

#### Solution

Le développement du cube donne

$$
P(x)=(x+1)^3+2.
$$

On calcule $u=x+1$, puis son carré, le produit de ce carré par $u$ et enfin la somme avec 2. Cela donne **quatre opérations** contre six pour Horner.

## Partie II — Arbres polynômieurs

### QII-1

#### Solution

L’écriture de Horner est $2+x(3+3x)$. Son arbre se lit de bas en haut pour le calcul.

```text
+
├── 2
└── ×
    ├── x
    └── +
        ├── 3
        └── ×
            ├── 3
            └── x
```

Le chemin de la feuille du bas à la racine traverse les quatre opérations. **L’arbre de Horner a quatre opérations et une hauteur de quatre.** L’arbre développé de l’énoncé comporte trois produits et deux sommes, avec au plus trois opérations sur un chemin.

### QII-2

#### Solution

Une feuille porte un nom. Un nœud interne porte une opération binaire et deux sous-arbres. Les deux constructeurs correspondent à `nouvelleFeuille` et `nouvelleOp`.

```python
from dataclasses import dataclass
from typing import Literal


@dataclass(frozen=True)
class Feuille:
    nom: str


@dataclass(frozen=True)
class Noeud:
    gauche: "Arbre"
    droite: "Arbre"
    operation: Literal["+", "*"]


Arbre = Feuille | Noeud
```

Le test `isinstance(a, Feuille)` distingue les deux cas. Les attributs `nom`, `gauche`, `droite` et `operation` donnent les accès demandés dans leur cas respectif.

### QII-3

#### Solution

Pour $k\ge 2$, on sépare l’exposant en ses deux moitiés arrondies par défaut et par excès.

```python
def arbre_puissance(k: int) -> Arbre:
    if k == 0:
        return Feuille("1")  # Entrée connue de valeur 1, si nécessaire.
    if k == 1:
        return Feuille("x")
    moitie = k // 2
    # Les deux appels construisent deux sous-arbres distincts.
    gauche = arbre_puissance(moitie)
    droite = arbre_puissance(k - moitie)
    return Noeud(gauche, droite, "*")
```

Les deux exposants sont strictement inférieurs à $k$ et leur somme vaut $k$. Par récurrence, le produit calcule donc $x^k$. À chaque étage, le plus grand exposant restant est la moitié arrondie par excès. Après $\lceil\log_2 k\rceil$ étages, tous les exposants valent 1. **La hauteur est logarithmique en $k$.**

### QII-4

#### Solution

L’arbre $P_k$ a exactement $k$ feuilles $x$, par récurrence sur la décomposition de l’exposant. Tout arbre binaire de hauteur $h$ a au plus $2^h$ feuilles. Avec la borne supérieure de QII-3, on obtient, pour $k\ge 1$,

$$
\boxed{h(P_k)=\lceil\log_2 k\rceil}.
$$

Dans l’écriture binaire sans zéro initial, le bit de poids fort est au rang $p$. Si tous les bits de rang inférieur sont nuls, $k$ est la puissance $2^p$ et la hauteur vaut $p$. Sinon, $k$ est strictement compris entre $2^p$ et $2^{p+1}$ et la hauteur vaut $p+1$. Pour $k=0$, la feuille de valeur 1 a une hauteur nulle.

### QII-5

#### Solution

On construit récursivement la somme sur un intervalle d’indices semi-ouvert. Un intervalle singleton fournit l’arbre déjà disponible.

```python
def arbre_somme(arbres, debut: int, fin: int) -> Arbre:
    # Précondition : la tranche [debut, fin[ est non vide.
    if fin - debut == 1:
        return arbres[debut]
    milieu = (debut + fin) // 2
    gauche = arbre_somme(arbres, debut, milieu)
    droite = arbre_somme(arbres, milieu, fin)
    return Noeud(gauche, droite, "+")
```

L’appel initial utilise les bornes 0 et $n$. La réunion des deux intervalles donne la somme voulue par récurrence. L’équilibrage ajoute au plus $\lceil\log_2 n\rceil$ niveaux d’addition au-dessus des arbres donnés. Si $h_i$ désigne leur hauteur, **la hauteur totale est au plus $\max_i h_i+\lceil\log_2 n\rceil$**.

### QII-6

#### Solution

On prend une feuille pour $a_0$ et, pour chaque $i$ positif, on place une multiplication au-dessus de la feuille $a_i$ et de l’arbre $P_i$. On applique QII-5 aux $n+1$ arbres ainsi construits. Pour $n\ge 1$, leur hauteur maximale vaut $1+\lceil\log_2 n\rceil$, donc

$$
h\le 1+\lceil\log_2 n\rceil+\lceil\log_2(n+1)\rceil.
$$

**L’arbre évalue $P$ avec une hauteur en $O(\log(n+1))$.** Pour $n=0$, il se réduit à la feuille $a_0$.

## Partie III — Arbres économes

### QIII-1

#### Solution

Dans le schéma, `y1` est l’entrée `x`. Chaque instruction donne les deux arcs entrants du sommet qu’elle définit. Tous les résultats `y1` à `y8` sont accessibles.

```text
Niveau 1    y2 ← y1 × y1
Niveau 2    y3 ← y1 × y2    y4 ← y2 × y2
Niveau 3    y5 ← y2 × y3    y6 ← y3 × y3    y7 ← y3 × y4    y8 ← y4 × y4
```

Les sept puissances autres que $x$ sont sept polynômes distincts, donc sept sorties d’opérations distinctes. **Sept produits suffisent et sont nécessaires.**

### QIII-2

#### Solution

On note $y_1$ l’entrée $x$. Pour chaque $k$ de 2 à $n$, on crée un seul nœud, défini par

$$
y_k=y_{\lfloor k/2\rfloor}\,y_{\lceil k/2\rceil}.
$$

Les deux opérandes ont été créés plus tôt. Par récurrence, leur produit est bien $x^k$. On crée ainsi **$n-1$ multiplications**.

Pour chaque $j$ de 0 à $p$, tous les nœuds d’indice au plus $2^j$ ont une hauteur au plus $j$. En effet, les parents d’un produit de cette tranche ont un indice au plus $2^{j-1}$ si $j>0$. Le chemin obtenu en chaînant les carrés successifs de $x$ jusqu’à $y_{2^p}$ a longueur $p$ en nombre d’opérations. **La hauteur du GAD est donc $p$**, y compris pour $p=0$, où le seul sommet est $x$.

### QIII-3

#### Solution

Le GAD de QIII-2 fournit les puissances jusqu’à $n=2^p$. En calculant les monômes séparément, on ajoute $n$ multiplications par les coefficients et $n$ additions, soit $3n-1$ opérations au total. Une somme équilibrée des $n+1$ monômes donne une hauteur au plus égale à $2p+2$. Pour minimiser la hauteur, on peut aussi décaler tout un groupe de termes avec la même puissance de $x$.

On traite les $a_i$ comme des variables indépendantes. Dans le modèle à additions et multiplications, tous les coefficients des polynômes intermédiaires en ces variables et en $x$ sont positifs ou nuls. Sur un chemin vers le résultat, choisir un monôme dans chacun des facteurs rencontrés montre que les monômes d’un nœud utile se retrouvent tous dans le résultat après multiplication par un même monôme. Un nœud contenant des $a_i$ porte donc une somme de termes linéaires en ces coefficients, chacun avec un exposant de $x$ distinct. Une addition y réunit deux supports disjoints. Une multiplication utile à un tel nœud a pour autre opérande une puissance $x^j$, car plusieurs monômes dans cet opérande feraient réapparaître un même $a_i$. De même, partager un nœud contenant des $a_i$ sur deux chemins vers le résultat ferait réapparaître ces coefficients. On obtient ainsi un arbre pour les calculs contenant les coefficients et un GAD partagé pour les puissances.

Pour un ensemble non vide $S$ d’exposants distincts, soit $d(S)$ la hauteur minimale d’une somme de termes de ces exposants, avec un coefficient indépendant par terme. Le seul cas de hauteur nulle est $d(\{0\})=0$. Pour les autres cas, on forme les candidats suivants.

- Pour chaque partition en deux parties non vides $A$ et $B$, prendre $1+\max(d(A),d(B))$.
- Pour chaque entier $j$ de 1 à $\min S$, prendre $1+\max(\lceil\log_2 j\rceil,d(S-j))$, où $S-j$ est le support translaté de $-j$.

**$d(S)$ est le minimum de cette liste.** Les appels diminuent le cardinal ou, à cardinal constant, la somme des exposants. La borne $\lceil\log_2 j\rceil$ pour la puissance est atteinte dans le GAD de QIII-2. Elle est aussi nécessaire, car le degré en $x$ d’un nœud sans coefficient est au plus doublé par niveau. Chaque candidat donne un circuit, par addition ou par multiplication de la somme décalée par $y_j$. Réciproquement, la dernière opération d’un circuit utile est de l’une de ces deux formes. Cette récurrence calcule donc une hauteur minimale exacte.

On conserve un choix réalisant le minimum pour chaque support, en départageant par le plus petit nombre de produits agissant sur les coefficients parmi les candidats construits. À égalité, on essaie d’abord les partitions, par ordre croissant du masque binaire de la partie contenant $\min S$, puis les décalages par ordre croissant. Le masque d’une partie a pour bits à 1 les exposants de cette partie. Soit $m(S)$ le nombre de décalages du choix conservé. Il vaut 0 pour $\{0\}$, s’additionne à une séparation et augmente de 1 à un décalage. Soit $E$ l’ensemble des indices $j\ge 2$ des puissances utilisées, complété par les indices au moins égaux à 2 nécessaires à leur calcul selon QIII-2. En ne gardant que ces puissances, les résultats pour $S=\{0,\ldots,2^p\}$ sont

$$
\boxed{H_p=d(S)}
$$

$$
\boxed{N_p=2^p+m(S)+|E|}.
$$

Il y a une addition par branchement de l’arbre des $2^p+1$ coefficients, un produit par décalage et un par puissance conservée. Si on conserve toute la table de QIII-2, le compte vaut $2^{p+1}-1+m(S)$.

| Degré | Hauteur minimale | Nombre d’opérations du GAD construit |
| ---: | ---: | ---: |
| 1 | 2 | 2 |
| 2 | 3 | 5 |
| 4 | 4 | 10 |
| 8 | 6 | 20 |

## Partie IV — Évaluation sur un processeur simple

### QIV-1

#### Solution

Les variables des feuilles sont disponibles à l’entrée. On réserve leurs noms pour que `nouvelleVariable()` fournisse un nom distinct de toute entrée et de tout temporaire.

```python
def codeMachine(a: Arbre) -> str:
    if isinstance(a, Feuille):
        return a.nom
    # Chaque appel imprime d'abord le code qui produit son résultat.
    gauche = codeMachine(a.gauche)
    droite = codeMachine(a.droite)
    resultat = nouvelleVariable()
    symbole = "+" if a.operation == "+" else "×"
    print(f"{resultat} ← {gauche} {symbole} {droite}")
    return resultat
```

Pour une feuille, le nom renvoyé désigne une entrée. Pour un nœud interne, l’hypothèse de récurrence garantit que les deux noms renvoyés par les appels sont disponibles avant l’impression de l’instruction du nœud. Le nom renvoyé contient alors sa valeur. **Chaque instruction est précédée des instructions qui définissent ses opérandes.**

## Partie V — Dépendances de données

### QV-1

#### Solution

Une flèche va du fournisseur de la valeur vers l’instruction qui la lit. Les arcs entre instructions et les arcs issus des entrées sont respectivement les suivants. Les deux lectures de `x` par `x2` ont la même origine.

```text
x2   → a2x2 → p02
a1x  → p01  → p02

x    → x2
x    → a1x
a2   → a2x2
a1   → a1x
a0   → p01
```

### QV-2

#### Solution

Les deux produits qui définissent `a2x2` et `a1x` peuvent être permutés, puisqu’ils utilisent des valeurs disponibles et écrivent dans deux temporaires distincts.

```text
x2   ← x × x
a1x  ← a1 × x
a2x2 ← a2 × x2
p01  ← a0 + a1x
p02  ← p01 + a2x2
```

### QV-3

#### Solution

En assignation unique, les deux destinations sont distinctes. Par indépendance, aucune instruction ne lit la destination de l’autre. Dès que leurs autres prédécesseurs ont fourni les opérandes, les deux instructions lisent donc les mêmes valeurs dans les deux ordres et écrivent dans des destinations distinctes.

Dans le graphe des dépendances, imposer l’un des deux ordres par un arc ne crée pas de cycle, puisque le chemin inverse est absent. Chaque ordre est ainsi réalisable dans une exécution respectant les autres dépendances. **Lorsque les deux instructions sont prêtes, elles peuvent aussi s’exécuter sur la même ligne.**

### QV-4

#### Solution

L’arbre annoté est le suivant. Le calcul se fait des feuilles vers `p02`.

```text
p02 (+)
├── p01 (+)
│   ├── a0
│   └── a1x (×)
│       ├── a1
│       └── x
└── a2x2 (×)
    ├── a2
    └── x2 (×)
        ├── x
        └── x
```

En partageant la feuille `x`, on obtient un GAD. **Les arcs des opérandes vers les résultats redonnent les dépendances directes de QV-1.** On retrouve les cinq opérations et la hauteur de trois de l’arbre quadratique développé.

## Partie VI — Évaluation sur un processeur superscalaire

### QVI-1

#### Solution

Les flèches entre les instructions du programme sont données par les chaînes suivantes, dans le sens producteur vers lecteur.

```text
a1x → p01    → p03
a3x → p23    → x2p23 → p03
x2           → x2p23
```

Les entrées sont également reliées à leurs lecteurs par les arcs `x → x2`, `x → a1x`, `x → a3x`, `a1 → a1x`, `a3 → a3x`, `a0 → p01` et `a2 → p23`.

### QVI-2

#### Solution

La chaîne `a3x → p23 → x2p23 → p03` comporte quatre instructions. Chaque flèche impose un passage sur une ligne strictement ultérieure. **Quatre lignes sont nécessaires**, et le programme donné en utilise quatre.

### QVI-3

#### Solution

Horner part de l’entrée `a3` et enchaîne trois couples multiplication puis addition. Chaque instruction consomme le résultat de la précédente. Avec un temporaire neuf pour chaque résultat, on exécute **six instructions sur six lignes**. Il y a six instructions pour vingt-quatre places, d’où

$$
\boxed{U=\frac14}.
$$

### QVI-4

#### Solution

Dans le code, `pij` représente le bloc de coefficients de `ai` à `aj`, avec l’exposant de `ai` ramené à zéro. Chaque rangée est une ligne machine et `|` sépare les instructions simultanées. Pour le degré 5, le résultat est `p05`.

```text
x2     ← x × x      | a1x ← a1 × x   | a3x ← a3 × x   | a5x ← a5 × x
x4     ← x2 × x2    | p01 ← a0 + a1x | p23 ← a2 + a3x | p45 ← a4 + a5x
x2p23  ← x2 × p23   | x4p45 ← x4 × p45
p03    ← p01 + x2p23
p05    ← p03 + x4p45
```

Pour le degré 7, le résultat est `p07`.

```text
x2     ← x × x      | a1x ← a1 × x   | a3x ← a3 × x   | a7x ← a7 × x
a5x    ← a5 × x     | p01 ← a0 + a1x | p23 ← a2 + a3x | p67 ← a6 + a7x
x4     ← x2 × x2    | x2p23 ← x2 × p23 | x2p67 ← x2 × p67 | p45 ← a4 + a5x
p03    ← p01 + x2p23 | p47 ← p45 + x2p67
x4p47  ← x4 × p47
p07    ← p03 + x4p47
```

Les programmes utilisent respectivement **12 opérations sur 5 lignes et 16 opérations sur 6 lignes**. Horner en utilise respectivement 10 et 14, chacune sur sa propre ligne. Les deux opérations supplémentaires calculent `x2` et `x4`.

Pour établir la minimalité, on reprend les supports de QIII-3. À hauteur $h$, le degré total est au plus $2^h$. Un monôme contenant un coefficient a donc un exposant en $x$ au plus $2^h-1$. À hauteur 2, un support à deux termes est nécessairement $\{0,1\}$. En effet, à hauteur 1 un terme avec coefficient est seul, d’exposant 0 ou 1. À hauteur 3, un support à deux termes s’obtient en réunissant deux termes isolés d’exposants au plus 3 ou en décalant $\{0,1\}$ d’au plus 4. Son exposant maximal est donc au plus 5. Les seuls supports à trois termes de hauteur au plus 3 sont $\{0,1,2\}$ et $\{0,1,3\}$, obtenus en ajoutant un terme isolé à $\{0,1\}$. Deux supports à trois termes ont ainsi des exposants communs. À hauteur 4, on obtient au plus cinq termes, et cinq termes s’obtiennent par réunion d’un triple et d’un double de hauteur au plus 3. Le degré 5 exige six termes, donc au moins cinq lignes.

Considérons un éventuel programme de degré 7 en cinq lignes. Le résultat, qui contient l’exposant 0, doit s’obtenir par addition de deux supports de hauteur au plus 4.

- Si 0 et 7 sont dans un même support, ce support résulte d’une addition. À hauteur 3, l’exposant 7 ne peut apparaître que seul. Le support de hauteur 4 a donc au plus quatre termes. Son complément exclut 0, donc il a aussi au plus quatre termes, car aucun triple de hauteur 3 n’exclut 0. Les deux supports devraient alors avoir quatre termes chacun. Le premier serait de la forme $\{0,1,k,7\}$ avec $k$ égal à 2 ou 3. Son complément contiendrait 6. Or à hauteur 4, quatre termes sans 0 requièrent deux doubles de hauteur au plus 3, dont les exposants sont au plus 5.
- Si 0 et 7 sont séparés, le support qui contient 7 a au plus trois termes. Un décalage conserve au plus trois termes de hauteur 3, et une addition comportant le singleton 7 peut lui joindre au plus deux termes en l’absence de 0. L’autre support doit donc avoir cinq termes. Aucun de ses termes n’a un exposant supérieur à 5, d’après sa décomposition en un triple et un double. Le support de trois termes contient donc 6 et 7. Comme chacun de ces deux exposants doit rester seul à hauteur 3, le triple résulte d’un décalage. Le seul décalage compatible donne $\{5,6,7\}$.

Le support $\{0,1,2,3,4\}$ se sépare alors en $\{0,1,2\}$ et $\{3,4\}$. La possibilité $\{0,1,3\}$ laisserait $\{2,4\}$, qui ne s’obtient pas à hauteur 3. Le double $\{3,4\}$ est le décalage de $\{0,1\}$ par 3. Le triple $\{5,6,7\}$ est le décalage de $\{0,1,2\}$ par 5. Les deux triples normalisés contiennent nécessairement une somme des deux premiers termes et un terme quadratique isolé.

Dans le code de QVI-5, ces contraintes se lisent sur les six valeurs `p01`, `a2x2`, `p34`, `x3`, `p56` et `a7x2`. Chacune exige au moins deux opérations successives et chacune est suivie d’une chaîne de trois instructions jusqu’à la sortie. Elles devraient donc toutes être produites sur la deuxième ligne. Celle-ci n’a que quatre places. **Six lignes sont nécessaires pour le degré 7.**

### QVI-5

#### Solution

On applique la construction de QIII-3 au support $\{0,\ldots,7\}$. Le partage des coefficients et les décalages établis en QVI-4 donnent le circuit suivant.

$$
P(x)=\bigl(((a_0+a_1x)+a_2x^2)+x^3(a_3+a_4x)\bigr)+x^5\bigl((a_5+a_6x)+a_7x^2\bigr).
$$

Les seules puissances à construire sont $x^2$, $x^3$ et $x^5$. Le graphe a une hauteur de cinq, et son implantation à quatre unités peut se faire comme suit.

```text
x2     ← x × x      | a1x ← a1 × x      | a4x ← a4 × x    | a6x ← a6 × x
x3     ← x × x2     | p01 ← a0 + a1x    | p34 ← a3 + a4x  | p56 ← a5 + a6x
x5     ← x2 × x3    | a2x2 ← a2 × x2    | a7x2 ← a7 × x2  | x3p34 ← x3 × p34
p02    ← p01 + a2x2 | p57 ← p56 + a7x2
p04    ← p02 + x3p34 | x5p57 ← x5 × p57
p07    ← p04 + x5p57
```

Le résultat est `p07`. On compte sept additions, sept produits dans les calculs contenant les coefficients et trois produits de puissances. Le code prend **six lignes et 17 opérations**, avec le même nombre de lignes qu’en QVI-4 et une opération de plus. La borne de QVI-4 prouve la minimalité en nombre de lignes.

### QVI-6

#### Solution

Pour $n=2^p-1$, on regroupe les coefficients en blocs de longueur $2^j$. À l’étape $j$, `blocs[i]` nomme la valeur du bloc $i$, décalé de façon que son premier coefficient soit constant. Pour réunir deux blocs adjacents, on multiplie celui de droite par $x^{2^j}$ puis on ajoute celui de gauche. Le carré de la puissance courante peut être calculé en même temps que les produits des blocs.

```python
def imprimer_par_blocs(p: int) -> str:
    def imprimer_lignes(instructions):
        # Une ligne lit uniquement des valeurs disponibles avant son exécution.
        for debut in range(0, len(instructions), 4):
            print(" | ".join(instructions[debut:debut + 4]))

    blocs = [f"a{i}" for i in range(2**p)]
    for j in range(p):
        puissance = "x" if j == 0 else f"x_{2**j}"
        produits = []
        sommes = []
        nouveaux_blocs = []
        for i in range(len(blocs) // 2):
            produit = f"produit_{j}_{i}"
            bloc = f"bloc_{j + 1}_{i}"
            produits.append(f"{produit} ← {puissance} × {blocs[2 * i + 1]}")
            sommes.append(f"{bloc} ← {blocs[2 * i]} + {produit}")
            nouveaux_blocs.append(bloc)
        if j + 1 < p:
            suivante = f"x_{2**(j + 1)}"
            produits.append(f"{suivante} ← {puissance} × {puissance}")
        imprimer_lignes(produits)
        imprimer_lignes(sommes)
        blocs = nouveaux_blocs
    return blocs[0]
```

Chaque groupe de produits et chaque groupe de sommes peut être partitionné en lignes de quatre instructions au plus. L’invariant des blocs est vrai pour les entrées et est conservé par la réunion de deux blocs. À l’étape $p$, le seul bloc vaut $P(x)$. Pour $p=0$, le résultat est directement `a0`.

On peut obtenir le minimum exact en nombre de lignes par une recherche finie, avec la longueur du programme par blocs comme borne supérieure. On part d’une table qui associe les polynômes formels des entrées à leurs noms. Au début d’une ligne, on forme toutes les sommes et tous les produits de deux valeurs de cette table, en autorisant deux fois le même opérande. On essaie tous les choix de une à quatre instructions ainsi obtenues. On prolonge la table en associant un nom neuf à chaque nouvelle valeur à la fin de la ligne. On ignore les copies et les valeurs identiques à une valeur déjà disponible ou produite sur la même ligne. Un lecteur ultérieur peut utiliser directement un nom portant la même valeur. On conserve avec chaque état le programme qui le produit.

On parcourt les états par nombre de lignes croissant, jusqu’à ce que $P$ appartienne à la table. Toute ligne utile d’un programme valide est représentée dans cette recherche, à renommage des temporaires près. Le programme par blocs assure que la recherche atteint une solution. **Le premier programme trouvé est de longueur minimale** et peut être imprimé avec le nom associé à $P$.

### QVI-7

#### Solution

Pour $p\ge 1$, les réunions de blocs se font par $m_j=2^{p-j-1}$ à l’étape $j$. Chacune utilise deux opérations. Il faut calculer $p-1$ carrés, d’où

$$
N_{\mathrm{blocs}}=2n+p-1.
$$

Le groupe des produits de l’étape $j$ contient $m_j+\varepsilon_j$ instructions, avec $\varepsilon_j=1$ si une puissance est encore nécessaire à l’étape suivante et 0 sinon. Celui des sommes contient $m_j$ instructions. Pour $p\ge 2$, les étapes à deux blocs à former et à un bloc à former coûtent chacune deux lignes. Pour $m_j\ge4$, l’étape prend $m_j/2+1$ lignes, le carré occupant une place dans une ligne supplémentaire. La somme donne

$$
L_{\mathrm{blocs}}=2^{p-1}+p.
$$

On en déduit, lorsque $n$ tend vers l’infini le long des degrés considérés,

$$
\boxed{N_{\mathrm{blocs}}\sim 2n}
$$

$$
\boxed{L_{\mathrm{blocs}}\sim n/2}
$$

$$
\boxed{U_{\mathrm{blocs}}\longrightarrow 1}.
$$

Ces équivalents valent aussi pour un programme de longueur minimale. L’arbre des calculs contenant les coefficients a $n+1$ feuilles et $n$ additions. En remontant depuis la feuille $a_i$, on lui associe le premier produit de décalage rencontré ou l’absence d’un tel produit. Deux coefficients associés au même premier produit subiraient exactement les mêmes décalages jusqu’à la racine et auraient le même exposant. Il faut donc au moins $n$ produits de décalage distincts et **au moins $2n$ opérations** dans tout programme. Avec quatre places par ligne, $L_{\min}$ est au moins $\lceil n/2\rceil$ et au plus $L_{\mathrm{blocs}}$. Le nombre d’opérations d’un programme à $L_{\min}$ lignes est compris entre $2n$ et $4L_{\min}$, d’où les mêmes limites pour ce programme.

## Bilan

Horner évalue un polynôme générique en $2n$ opérations en série. L’équilibrage réduit la hauteur, et le partage réutilise les puissances. Sur quatre unités, le chemin critique et le nombre de places disponibles imposent des contraintes distinctes. Le regroupement en blocs atteint asymptotiquement $n/2$ lignes et une utilisation de 100 %.
