# ENS de Lyon Second concours — Informatique 2007 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

L’épreuve « Évaluation de polynômes » dure trois heures, sans documents ni calculatrice. Les 26 questions comparent plusieurs manières de calculer la même valeur. Le langage des pseudo-programmes est au choix. Les algorithmes ci-dessous sont en Python, et les programmes machine utilisent les affectations du sujet.

- **I — Généralités.** Écrire et comparer deux boucles, puis exploiter une identité pour un polynôme particulier.
- **II — Arbres polynômieurs.** Programmer des arbres binaires. Les équilibrer permet d’exécuter certains calculs en parallèle.
- **III — Arbres économes.** Partager les puissances entre plusieurs calculs. Justifier le coût et la hauteur du graphe obtenu.
- **IV et V — Code machine et dépendances.** Produire un code correct à partir d’un arbre. Relever les contraintes d’ordre que ses instructions doivent respecter.
- **VI — Processeur superscalaire.** Placer au plus quatre instructions par ligne. La dernière partie demande à la fois des programmes valides et des preuves de minimalité.

Les parties I, IV et les premières questions de V sont abordables. Les preuves de III-3 et VI-4 demandent davantage de temps, car il faut exclure des constructions concurrentes. Sur les trois heures, on peut prévoir environ 45 minutes pour I et II, 45 minutes pour III, 30 minutes pour IV et V, puis une heure pour VI. Cherchez d’abord chaque question, puis ouvrez une indication si le raisonnement bloque.

## Partie I — Généralités

La partie couvre I.1 « Évaluation de la forme développée », I.2 « Schéma de Horner » et I.3 « Polynômes particuliers ».

**Rappel de cours.** Un invariant de boucle décrit ce que contient une variable à chaque itération. Pour vérifier une évaluation, préciser l’intervalle des coefficients déjà traités et la puissance associée à chacun. Le coût demandé ici porte uniquement sur les additions et les multiplications arithmétiques.

### QI-1

> [!INDICATION]
> Gardez deux variables, l’une pour la somme, l’autre pour la puissance courante. Cherchez comment obtenir la puissance suivante sans appel à une fonction d’exponentiation.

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

> [!INDICATION]
> Séparez les multiplications qui mettent à jour la puissance de celles qui attachent un coefficient. Repérez la première et la dernière puissance utiles.

#### Solution

Pour $n\ge 1$, il y a $n$ produits par les coefficients, $n-1$ produits pour passer d’une puissance à la suivante et $n$ additions. Le nombre total vaut

$$
\boxed{N=3n-1}.
$$

Pour $n=0$, le coût est nul.

> [!PIEGE]
> Les affectations et le contrôle de la boucle sont hors du coût choisi dans cette partie. Si votre version part de la puissance 1 et la multiplie dès la première itération, comptez aussi cette multiplication. Le coût exact dépend de l’initialisation écrite.

### QI-3

> [!INDICATION]
> Partez de l’expression la plus intérieure du parenthésage.

> [!INDICATION]
> Une fois un suffixe de coefficients traité, demandez-vous comment introduire le coefficient d’indice immédiatement inférieur.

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

Par exemple, pour le degré 2, la variable contient d’abord $a_2$, puis $a_1+xa_2$. La dernière itération multiplie toute cette valeur par $x$ et ajoute $a_0$. En développant mentalement le résultat, on retrouve l’exposant de chacun des trois coefficients.

> [!METHODE]
> Pour prouver une boucle qui parcourt un tableau à rebours, formulez l’invariant par rapport au dernier indice traité. Vérifiez ensuite séparément l’initialisation, la mise à jour et la valeur à la sortie.

### QI-4

> [!INDICATION]
> Comptez le coût d’une itération, puis le nombre de coefficients traités par la boucle.

#### Solution

Chacune des $n$ itérations effectue une multiplication et une addition, pour **$2n$ opérations** au total.

### QI-5

> [!INDICATION]
> Comparez les coefficients du polynôme avec ceux du développement d’un cube d’un binôme.

#### Solution

Le développement du cube donne

$$
P(x)=(x+1)^3+2.
$$

On calcule $u=x+1$, puis son carré, le produit de ce carré par $u$ et enfin la somme avec 2. Cela donne **quatre opérations** contre six pour Horner.

> [!PIEGE]
> Le symbole de puissance masque des opérations. Pour le cube, écrivez explicitement le carré puis le produit final. Chaque fois qu’un produit calculé est réutilisé, comptez l’opération une seule fois.

## Partie II — Arbres polynômieurs

**Rappel de cours.** Une feuille a une hauteur nulle. Pour un nœud interne, on ajoute une unité à la plus grande hauteur de ses enfants. Le nombre d’opérations d’un arbre est son nombre de nœuds internes. Lorsque deux enfants sont calculables en parallèle, leurs hauteurs se combinent par un maximum.

### QII-1

> [!INDICATION]
> Placez la dernière opération à la racine. Représentez les parenthèses par des sous-arbres et comptez les nœuds internes.

> [!INDICATION]
> Dans l’arbre donné, suivez chacun des deux chemins qui partent des produits placés le plus bas.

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

> [!METHODE]
> Sur un arbre de calcul, annotez les feuilles par 0 et remontez les hauteurs. Additionnez les nombres de nœuds pour le coût total. Prenez le maximum des deux hauteurs avant d’ajouter une unité pour le temps parallèle.

### QII-2

> [!INDICATION]
> Listez les informations portées par chaque sorte de sommet. Les deux enfants d’un sommet interne doivent avoir le type que vous êtes en train de définir.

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

> [!INDICATION]
> Écrivez $k$ comme somme de deux entiers. Choisissez-les en fonction du plus grand des deux, qui gouverne la profondeur de l’appel récursif.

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

Par exemple, pour construire l’arbre de $x^5$, la racine multiplie un arbre de $x^2$ par un arbre de $x^3$. Dans le second arbre, un enfant est une feuille $x$ et l’autre calcule $x^2$. Le carré apparaît ainsi à deux endroits de l’arbre.

> [!PIEGE]
> Deux sous-arbres de même forme restent deux sous-arbres dans cette partie. La réutilisation d’un unique sommet de calcul pour leurs résultats intervient dans la partie III.

### QII-4

> [!INDICATION]
> Reliez le nombre de feuilles de votre arbre à l’exposant, puis utilisez la capacité maximale d’un arbre binaire de hauteur donnée.

> [!INDICATION]
> Localisez $k$ entre deux puissances consécutives de 2. Examinez les bits situés sous le bit de poids fort pour repérer l’égalité.

#### Solution

L’arbre $P_k$ a exactement $k$ feuilles $x$, par récurrence sur la décomposition de l’exposant. Tout arbre binaire de hauteur $h$ a au plus $2^h$ feuilles. Avec la borne supérieure de QII-3, on obtient, pour $k\ge 1$,

$$
\boxed{h(P_k)=\lceil\log_2 k\rceil}.
$$

Dans l’écriture binaire sans zéro initial, le bit de poids fort est au rang $p$. Si tous les bits de rang inférieur sont nuls, $k$ est la puissance $2^p$ et la hauteur vaut $p$. Sinon, $k$ est strictement compris entre $2^p$ et $2^{p+1}$ et la hauteur vaut $p+1$. Pour $k=0$, la feuille de valeur 1 a une hauteur nulle.

### QII-5

> [!INDICATION]
> Coupez le tableau en deux morceaux de tailles aussi proches que possible et cherchez ce que représente la racine obtenue.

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

Pour cinq arbres d’entrée, la première coupure isole deux arbres d’un côté et trois de l’autre. Le côté à trois arbres est à nouveau coupé en un singleton et une paire. Cette lecture par tailles suffit à vérifier la hauteur ajoutée, même si l’on ignore le contenu de chaque arbre.

> [!PIEGE]
> La borne logarithmique compte la partie construite au-dessus des arbres donnés. Un chemin peut aussi traverser un arbre d’entrée déjà haut.

### QII-6

> [!INDICATION]
> Construisez d’abord un arbre par terme. Combinez ensuite la hauteur maximale de ces arbres avec la hauteur ajoutée par la sommation.

#### Solution

On prend une feuille pour $a_0$ et, pour chaque $i$ positif, on place une multiplication au-dessus de la feuille $a_i$ et de l’arbre $P_i$. On applique QII-5 aux $n+1$ arbres ainsi construits. Pour $n\ge 1$, leur hauteur maximale vaut $1+\lceil\log_2 n\rceil$, donc

$$
h\le 1+\lceil\log_2 n\rceil+\lceil\log_2(n+1)\rceil.
$$

**L’arbre évalue $P$ avec une hauteur en $O(\log(n+1))$.** Pour $n=0$, il se réduit à la feuille $a_0$.

Cette version comporte $k-1$ produits dans l’arbre de $x^k$, puis un produit par $a_k$ pour chaque $k$ positif. Le total des produits vaut donc $n(n+1)/2$, auquel s’ajoutent $n$ sommes. La réduction de hauteur a ici un coût en nombre d’opérations. Le partage des puissances rendra ce coût linéaire pour la construction terme à terme.

## Partie III — Arbres économes

**Rappel de cours.** Un graphe acyclique dirigé admet un ordre de calcul où chaque opérande est disponible avant son utilisation. La valeur produite par un sommet peut servir à plusieurs calculs. Toutes ces lectures comptent pour un seul calcul du sommet.

### QIII-1

> [!INDICATION]
> Une fois une puissance calculée, dessinez des arcs qui permettent de la réutiliser. Pour la borne inférieure, comptez les valeurs distinctes qui ne sont pas déjà des entrées.

#### Solution

Dans le schéma, `y1` est l’entrée `x`. Chaque instruction donne les deux arcs entrants du sommet qu’elle définit. Tous les résultats `y1` à `y8` sont accessibles.

```text
Niveau 1    y2 ← y1 × y1
Niveau 2    y3 ← y1 × y2    y4 ← y2 × y2
Niveau 3    y5 ← y2 × y3    y6 ← y3 × y3    y7 ← y3 × y4    y8 ← y4 × y4
```

Les sept puissances autres que $x$ sont sept polynômes distincts, donc sept sorties d’opérations distinctes. **Sept produits suffisent et sont nécessaires.**

> [!METHODE]
> Une liste de sommets et de leurs deux opérandes suffit à décrire un graphe. Les niveaux indiquent quels sommets peuvent être calculés ensemble dans un modèle sans limite d’unités. Pour une puissance obtenue par carré, les deux ports lisent le même sommet.

### QIII-2

> [!INDICATION]
> Pour une puissance d’exposant $k$, réutilisez deux puissances d’exposants proches dont la somme vaut $k$.

> [!INDICATION]
> Regroupez les exposants par tranches délimitées par les puissances de 2. Cherchez également un chemin produit par des carrés successifs.

#### Solution

On note $y_1$ l’entrée $x$. Pour chaque $k$ de 2 à $n$, on crée un seul nœud, défini par

$$
y_k=y_{\lfloor k/2\rfloor}\,y_{\lceil k/2\rceil}.
$$

Les deux opérandes ont été créés plus tôt. Par récurrence, leur produit est bien $x^k$. On crée ainsi **$n-1$ multiplications**.

Pour chaque $j$ de 0 à $p$, tous les nœuds d’indice au plus $2^j$ ont une hauteur au plus $j$. En effet, les parents d’un produit de cette tranche ont un indice au plus $2^{j-1}$ si $j>0$. Le chemin obtenu en chaînant les carrés successifs de $x$ jusqu’à $y_{2^p}$ a longueur $p$ en nombre d’opérations. **La hauteur du GAD est donc $p$**, y compris pour $p=0$, où le seul sommet est $x$.

La même preuve donne la hauteur exacte de chaque puissance $y_k$. Elle est au plus $\lceil\log_2 k\rceil$ par découpage en tranches. Pour la borne inférieure, à la hauteur $h$ les polynômes issus de la seule entrée $x$ ont un degré en $x$ au plus $2^h$. Une addition conserve la borne et un produit ajoute les deux degrés. On peut donc construire toute la table des puissances avec une hauteur optimale pour chaque entrée.

### QIII-3

> [!INDICATION]
> Observez les termes qui peuvent partager un facteur puissance de $x$. Les coefficients arbitraires doivent rester indépendants dans la preuve de minimalité.

> [!INDICATION]
> Décrivez les formes possibles de la dernière opération sur une somme de monômes, puis appliquez le même raisonnement aux supports des calculs dont elle dépend.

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

Le degré 4 illustre le rôle du décalage. Le support $\{0,1,2\}$ a une hauteur de trois. On peut traiter $\{3,4\}$ en trois niveaux aussi, en décalant $\{0,1\}$ par $x^3$. Les deux résultats se rejoignent en un quatrième niveau. Pour établir la borne inférieure, la sortie doit comporter une addition de deux supports puisque son premier exposant est nul. Le terme $a_4x^4$ a un degré total de cinq, et un nœud à hauteur deux atteint au plus le degré quatre. Ce terme exige donc au moins trois niveaux avant l’addition finale. Les deux puissances utiles sont $x^2$ et $x^3$. Les quatre décalages et les quatre additions donnent les dix opérations du tableau.

> [!METHODE]
> Pour calculer les candidats de la récurrence, mémorisez un résultat par ensemble d’exposants. Après un décalage, les noms des coefficients restent attachés à leurs termes. Seuls les exposants changent. Une fois les choix retrouvés, parcourez la table des puissances à rebours depuis les indices utilisés pour déterminer quels produits doivent réellement être exécutés.

## Partie IV — Évaluation sur un processeur simple

**Rappel de cours.** Dans un parcours postfixe, on visite les deux sous-arbres avant leur racine. Dans un générateur de code, les appels récursifs renvoient les noms des variables machine. Les instructions émises calculeront leurs valeurs lors de l’exécution.

### QIV-1

> [!INDICATION]
> Décidez ce que renvoie une feuille. À un nœud interne, traitez les deux opérandes avant de produire l’instruction qui les lit.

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

> [!METHODE]
> Prouvez ensemble la valeur de retour et le contenu du code émis. L’hypothèse de récurrence doit garantir que le nom renvoyé par chaque appel désigne une valeur disponible. Ce lien entre génération et exécution justifie le placement de l’instruction finale.

## Partie V — Dépendances de données

**Rappel de cours.** Une dépendance directe se voit dans les opérandes d’une instruction. Une dépendance transitive se lit sur un chemin de plusieurs arcs. Un ordre topologique place les producteurs avant leurs lecteurs.

### QV-1

> [!INDICATION]
> Pour chaque opérande, cherchez la ligne qui le définit ou relevez qu’il s’agit d’une entrée. Orientez la flèche de cette définition vers l’instruction examinée.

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

> [!INDICATION]
> Repérez deux instructions voisines qui écrivent des variables distinctes et dont les opérandes sont disponibles avant la première.

#### Solution

Les deux produits qui définissent `a2x2` et `a1x` peuvent être permutés, puisqu’ils utilisent des valeurs disponibles et écrivent dans deux temporaires distincts.

```text
x2   ← x × x
a1x  ← a1 × x
a2x2 ← a2 × x2
p01  ← a0 + a1x
p02  ← p01 + a2x2
```

> [!PIEGE]
> Pour échanger deux lignes éloignées, contrôlez aussi les lignes intermédiaires. Une instruction indépendante de l’autre peut produire un opérande pour une ligne située entre les deux.

### QV-3

> [!INDICATION]
> Pour chacune des deux instructions, identifiez ses lectures et son écriture. Exploitez l’assignation unique pour les destinations.

> [!INDICATION]
> Si vous imposez un ordre entre deux sommets indépendants, cherchez quelle sorte de chemin pourrait créer un cycle.

#### Solution

En assignation unique, les deux destinations sont distinctes. Par indépendance, aucune instruction ne lit la destination de l’autre. Dès que leurs autres prédécesseurs ont fourni les opérandes, les deux instructions lisent donc les mêmes valeurs dans les deux ordres et écrivent dans des destinations distinctes.

Dans le graphe des dépendances, imposer l’un des deux ordres par un arc ne crée pas de cycle, puisque le chemin inverse est absent. Chaque ordre est ainsi réalisable dans une exécution respectant les autres dépendances. **Lorsque les deux instructions sont prêtes, elles peuvent aussi s’exécuter sur la même ligne.**

Appelons $r_1$ et $r_2$ les destinations, et $L_1$ et $L_2$ les ensembles lus. L’indépendance donne $r_1\notin L_2$ et $r_2\notin L_1$. Le résultat local de chaque instruction dépend uniquement des valeurs dans son ensemble de lecture. L’assignation unique garantit en plus que les écritures aboutissent à des emplacements distincts. Un instantané commun des opérandes produit donc le même état final que les deux exécutions séquentielles.

### QV-4

> [!INDICATION]
> Partez de la variable résultat et remontez vers ses deux opérandes. Répétez sur chacune des variables calculées.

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

> [!METHODE]
> Pour reconstruire un graphe à partir d’assignations uniques, associez chaque destination à sa définition. Développez cette définition à chaque lecture, ou réutilisez son sommet déjà construit pour obtenir directement un GAD.

## Partie VI — Évaluation sur un processeur superscalaire

**Rappel de cours.** Une instruction peut prendre place sur une ligne si ses opérandes sont disponibles au début de cette ligne. Une chaîne de dépendances borne le nombre de lignes par sa longueur. Le volume de travail fournit une seconde borne, puisqu’une ligne dispose de quatre places.

### QVI-1

> [!INDICATION]
> Reprenez la méthode de QV-1 en lisant toutes les instructions de chaque ligne. Une valeur peut avoir plusieurs lecteurs.

#### Solution

Les flèches entre les instructions du programme sont données par les chaînes suivantes, dans le sens producteur vers lecteur.

```text
a1x → p01    → p03
a3x → p23    → x2p23 → p03
x2           → x2p23
```

Les entrées sont également reliées à leurs lecteurs par les arcs `x → x2`, `x → a1x`, `x → a3x`, `a1 → a1x`, `a3 → a3x`, `a0 → p01` et `a2 → p23`.

### QVI-2

> [!INDICATION]
> Suivez les flèches vers le résultat. Cherchez un chemin dont chaque étape impose d’attendre la ligne suivante.

#### Solution

La chaîne `a3x → p23 → x2p23 → p03` comporte quatre instructions. Chaque flèche impose un passage sur une ligne strictement ultérieure. **Quatre lignes sont nécessaires**, et le programme donné en utilise quatre.

> [!PIEGE]
> Une place libre est exploitable seulement si ses opérandes sont prêts. Reporter une instruction d’une chaîne peut retarder toute la chaîne, même si le nombre d’opérations à exécuter reste identique.

### QVI-3

> [!INDICATION]
> Reliez chaque opération de Horner à celle qui lui fournit la valeur partielle. Comptez ensuite les places occupées sur une ligne.

#### Solution

Horner part de l’entrée `a3` et enchaîne trois couples multiplication puis addition. Chaque instruction consomme le résultat de la précédente. Avec un temporaire neuf pour chaque résultat, on exécute **six instructions sur six lignes**. Il y a six instructions pour vingt-quatre places, d’où

$$
\boxed{U=\frac14}.
$$

La première multiplication peut lire `a3` directement. Si l’on reprend la copie initiale du code de la partie IV dans un autre temporaire, elle occupe une ligne supplémentaire avant la chaîne. Elle laisse une seule place occupée par ligne, donc le même taux d’utilisation.

### QVI-4

> [!INDICATION]
> Formez des blocs de deux coefficients comme dans l’exemple. Décalez ensuite un bloc de la puissance qui lui rend ses exposants d’origine.

> [!INDICATION]
> Pour la minimalité, raisonnez d’abord sur les supports accessibles à très faible hauteur. Puis repérez les opérations qui devraient être exécutées à une ligne précise.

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

> [!METHODE]
> Pour vérifier un programme à plusieurs unités, parcourez chaque ligne avec la liste des valeurs disponibles avant la ligne. Ajoutez ensuite les résultats de la ligne d’un seul coup. Pour réfuter un objectif de temps, calculez aussi les dates au plus tard à rebours. Chaque instruction dont la sortie doit alimenter trois autres instructions en chaîne doit occuper une ligne qui laisse trois lignes libres après elle.

### QVI-5

> [!INDICATION]
> Appliquez la construction par supports au degré 7 et listez les puissances réellement utilisées. Une fois le graphe fixé, répartissez ses produits et ses additions en lignes valides.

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

Les deux blocs de départ `p01` et `p56` sont évalués comme des polynômes du premier degré. En ajoutant le terme quadratique à chacun, on obtient `p02` et `p57`, écrits dans leur variable $x$ locale. Le produit par `x5` restitue aux coefficients `a5`, `a6` et `a7` leurs exposants d’origine. Le même raisonnement explique le rôle de `x3` pour le bloc `p34`.

### QVI-6

> [!INDICATION]
> À chaque tour, réunissez deux blocs voisins de même longueur. Identifiez la puissance qui permet d’aligner leurs exposants.

> [!INDICATION]
> Séparez les produits des sommes d’un même tour. Pour une recherche exacte, demandez-vous quelles lignes on peut construire avec les valeurs disponibles à un instant donné.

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

L’invariant se vérifie avec les indices. Appelons $B_{j,i}(x)$ la valeur nommée par le bloc $i$ de la liste au début du tour $j$. Elle vaut

$$
B_{j,i}(x)=\sum_{t=0}^{2^j-1}a_{i2^j+t}x^t.
$$

Le premier coefficient du bloc droit apparaît à l’exposant 0 dans son propre bloc et doit apparaître à l’exposant $2^j$ dans le bloc réuni. La relation de fusion est

$$
B_{j+1,i}(x)=B_{j,2i}(x)+x^{2^j}B_{j,2i+1}(x).
$$

> [!METHODE]
> Dans la recherche par lignes, deux préfixes de même longueur qui rendent disponibles les mêmes polynômes formels ont les mêmes possibilités de continuation. Conserver un représentant suffit pour trouver une longueur minimale. Le programme par blocs donne directement une réponse et évite d’explorer cet espace quand on veut seulement la performance asymptotique.

### QVI-7

> [!INDICATION]
> Additionnez les effectifs des groupes de produits et de sommes. Pour les lignes, comptez séparément les groupes qui occupent moins d’une ligne entière.

> [!INDICATION]
> Pour comparer à l’optimum, cherchez une borne sur le nombre d’additions et expliquez comment les produits peuvent donner des exposants différents aux coefficients.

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

Par exemple, pour $p=4$, le regroupement forme successivement huit, quatre, deux et un blocs. Les produits, carrés compris, s’impriment sur trois, deux, une et une lignes. Les sommes occupent deux, une, une et une lignes. On obtient 33 opérations sur 12 lignes et un taux d’occupation de $33/48$. Les dernières étapes sont peu remplies, mais leur nombre est logarithmique. Leur poids relatif diminue à mesure que la taille du premier groupe augmente.

## Bilan

Pour un décompte exact, fixez d’abord l’algorithme et ses opérations élémentaires. En partie I, la forme développée réutilise les puissances successives tandis que Horner utilise une suite de valeurs partiellement factorisées. Les invariants des deux boucles en donnent directement des preuves de correction.

Les parties II et III mobilisent la récurrence sur un arbre binaire. Savoir équilibrer un produit ou une somme permet de gagner en hauteur. Dès que des sous-calculs peuvent être partagés, annotez leur graphe et comptez chaque sommet une seule fois. Une borne de hauteur se démontre par un chemin, par la capacité d’un arbre ou par le degré des termes qu’un niveau peut produire.

Les parties IV à VI transposent ces idées à un autre programme de calcul. Un parcours postfixe engendre le code. Les dépendances fixent les instructions prêtes et les chemins critiques. Un ordonnancement doit également tenir compte du nombre d’unités et des dates au plus tard. Les exemples de degré 5 et 7 permettent de s’entraîner à prouver qu’un placement est optimal, et le regroupement par blocs permet de calculer l’utilisation sur de grandes entrées.
