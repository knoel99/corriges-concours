# Mines-Ponts MP-PC-PSI — Informatique commune 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve, d’une durée de 1 h 30, comporte 23 questions sur les tests de fin de chaîne d’une imprimante. Elle traite de la réception d’une trame, de l’analyse numérique des mesures, de leur exploitation en SQL, de la construction d’un arbre de Huffman en Python et de la simulation d’un moteur en Scilab.

## Partie I — Réception des données issues de la carte d’acquisition

### Q1
#### Solution

En complément à deux sur 10 bits, le bit de poids fort a pour poids $-2^9$. Les neuf autres bits représentent un entier de $0$ à $2^9-1$. La plage, bornes incluses, est donc :

$$\boxed{-512\leq x\leq 511}$$

### Q2
#### Solution

Le quantum d’un CAN idéal est l’étendue de pleine échelle divisée par le nombre de codes :

$$q=\frac{5-(-5)}{2^{10}}\,\mathrm V$$

$$\boxed{q\simeq 0{,}00977\,\mathrm V}$$

Si l’on imposait que les deux **valeurs représentées** extrêmes soient exactement $-5\,\mathrm V$ et $+5\,\mathrm V$, leur espacement serait $10/1023$ volt. Ce n’est pas la convention du quantum de pleine échelle utilisée ci-dessus.

### Q3
#### Solution

On utilise la convention du sujet : `com.read(p)` fournit les `p` caractères demandés sous forme d’une chaîne.

```python
def lect_mesures():
    entete = com.read(1)
    while entete not in ('U', 'I', 'P'):
        entete = com.read(1)

    n = int(com.read(3))
    valeurs = []
    for _ in range(n):
        valeurs.append(int(com.read(4)))
    checksum = int(com.read(4))
    return [entete, valeurs, checksum]
```

Chaque champ de mesure est lu avec son signe. Pour la trame donnée, le résultat est `['U', [12, 4, -23, -2, 42], 83]`.

### Q4
#### Solution

```python
def check(mesure, CheckSum):
    return sum(abs(x) for x in mesure) % 10000 == CheckSum
```

Le nombre d’échantillons n’intervient pas. Dans l’exemple, la somme des valeurs absolues vaut bien **83**.

### Q5
#### Solution

À l’indice $j$, l’abscisse est $2j$ en millisecondes et l’ordonnée est $0{,}004$ fois le code signé en ampères.

```python
import matplotlib.pyplot as plt

def affichage(mesure):
    t_ms = [2 * j for j in range(len(mesure))]
    i_A = [0.004 * x for x in mesure]
    plt.plot(t_ms, i_A)
    plt.show()
```

## Partie II — Analyse des mesures

### Q6
#### Solution

Les $n$ valeurs sont déjà en ampères. Pour $n\geq 2$ et un pas $h$, la durée est $(n-1)h$. En divisant la somme des aires des trapèzes par cette durée, le pas se simplifie :

$$\boxed{\widehat I_{\mathrm{moy}}=\frac{1}{n-1}\sum_{j=0}^{n-2}\frac{I_j+I_{j+1}}{2}}$$

```python
def moyenne(mesure):
    n = len(mesure)
    if n < 2:
        raise ValueError("Il faut au moins deux instants.")
    somme = 0.0
    for j in range(n - 1):
        somme += (mesure[j] + mesure[j + 1]) / 2.0
    return somme / (n - 1)
```

### Q7
#### Solution

On applique la même moyenne temporelle aux carrés des écarts, puis on en prend la racine carrée.

```python
from math import sqrt

def ecart_type(mesure):
    m = moyenne(mesure)
    return sqrt(moyenne([(x - m)**2 for x in mesure]))
```

## Partie III — Base de données

### Q8
#### Solution

Avec `:Imin` et `:Imax` comme paramètres numériques :

```sql
SELECT nSerie
FROM testfin
WHERE Imoy > :Imin AND Imoy < :Imax;
```

### Q9
#### Solution

La sous-requête calcule une seule valeur de référence pour tous les tests.

```sql
SELECT nSerie, Iec, fichierMes
FROM testfin
WHERE Iec < (SELECT AVG(Iec) FROM testfin);
```

### Q10
#### Solution

Un test correspond à une imprimante non validée si aucune ligne de `production` ne porte le même numéro de série.

```sql
SELECT t.nSerie, t.fichierMes
FROM testfin AS t
WHERE NOT EXISTS (
    SELECT 1
    FROM production AS p
    WHERE p.nSerie = t.nSerie
);
```

## Partie IV — Préparation du fichier texte avant envoi : la compression

### IV.1 — Présentation

### Q11
#### Solution

- `test(x)` renvoie un **booléen**. Il vaut `True` si `x` est un tuple de longueur 2 dont les éléments sont, dans l’ordre, une chaîne et un entier : c’est le format d’une feuille.
- Sur une feuille, `get1(x)` renvoie son **symbole**, de type `str`.
- Sur une feuille, `get2(x)` renvoie son **poids**, de type `int`.

Les deux accesseurs ne vérifient pas eux-mêmes que leur argument est une feuille.

### IV.2 — Analyse des fonctions `make_huffman_tree()` et `freq_table()`

### Q12
#### Solution

Dans l’annexe transmise, `get6` appelle `get2q` pour une feuille. Ce nom n’est pas défini : l’exécution littérale échoue avec `NameError`. Pour les constructions d’arbres, on lit **`get2(huff_tree)`** à cet endroit, puisque c’est le poids qui est demandé.

Le constructeur range successivement le fils gauche, le fils droit, la liste concaténée de leurs symboles et la somme de leurs poids :

```python
node1 = [('F', 1), ('E', 1), ['F', 'E'], 2]
node2 = [('D', 1), ('B', 1), ['D', 'B'], 2]
```

### Q13
#### Solution

```python
node3 = [
    [('F', 1), ('E', 1), ['F', 'E'], 2],
    [('D', 1), ('B', 1), ['D', 'B'], 2],
    ['F', 'E', 'D', 'B'],
    4
]
```

Les deux nœuds de Q12 sont conservés comme fils ; leurs poids s’additionnent.

### Q14
#### Solution

Après comptage des six caractères :

```python
f = {'A': 2, 'B': 3, 'C': 1}
```

### IV.3 — Analyse de la fonction `insert_item()`

### Q15
#### Solution

**La fonction est récursive et modifie la liste sur place.** Si la position courante ne convient pas, elle se rappelle avec `pos + 1`. Elle insère l’élément à la première position de poids supérieur ou égal au sien, ou l’ajoute en fin de liste. Son `return` sans expression renvoie `None`.

### Q16
#### Solution

Notons $w(x)$ le poids de `x`. À l’entrée d’un appel, l’invariant est : **pour tout** $j$ **tel que** $0\leq j<\texttt{pos}$, **on a** $w(\texttt{lst}[j])<w(\texttt{item})$.

- **Initialisation.** Pour `pos = 0`, le préfixe `lst[:pos]` est vide ; l’assertion est vraie.
- **Conservation.** L’appel suivant n’a lieu que si `freq_cmp(item, lst[pos]) > 0`. L’élément d’indice `pos` a donc un poids strictement inférieur à celui de `item`. La liste n’ayant pas changé, le préfixe étendu d’un élément satisfait l’invariant au rang `pos + 1`.
- **Arrêt.** On atteint la fin, ou le premier poids supérieur ou égal à celui de `item`. L’insertion à cet endroit conserve le tri.

### IV.4 — Analyse de `build_huffman_tree()`

### Q17
#### Solution

```python
## 5. Répéter une fusion tant qu'il reste plus de deux arbres.
## 6. Former un parent ayant pour fils les deux arbres de plus faibles poids.
## 7. Retirer ces deux arbres : après le premier retrait, le second est en tête.
## 8. Réinsérer le parent à son rang pour conserver le tri par poids.
```

Chaque tour diminue de un le nombre d’arbres. Les deux derniers sont fusionnés par le `return` final. Une liste initialement vide donne `None` ; une feuille seule est retournée directement.

### Q18
#### Solution

On compte les évaluations des conditions `if` et `elif` de `insert_item`, avec `pos = 0` au départ et $n\geq 1$.

- **Meilleur cas : 2 tests.** L’insertion se fait en tête : le test de fin est faux et le test de rang est vrai.
- **Pire cas : $2n+1$ tests.** Si `item` est strictement plus lourd que tous les éléments, les deux conditions sont évaluées à chacune des $n$ positions occupées. Le dernier appel ne teste que `pos == len(lst)`.

Cela représente respectivement **1 et $n$ appels à `freq_cmp`**. Pour une liste vide, il y a un seul test et aucun appel au comparateur.

### Q19
#### Solution

Soit $n$ le nombre de feuilles initiales, donc de symboles distincts. On néglige le tri demandé. Avec $m$ arbres avant une fusion, la recherche du rang d’insertion porte sur $m-2$ éléments ; $m$ décroît de $n$ à 3.

**Dans le modèle de Q18, où l’on compte les tests de recherche du rang**, la construction est en **$\Theta(n)$ au mieux et $\Theta(n^2)$ au pire**. Il y a $n-2$ réinsertions. Des poids successifs $1,2,4,8,\ldots$ donnent toujours une insertion en tête. Au pire, la somme des longueurs parcourues est majorée par $\sum_{j=1}^{n-2}j$. L’ordre quadratique est atteint avec des poids initiaux tous égaux à 1 : pendant les $\lfloor n/4\rfloor$ premières fusions, chaque nouveau poids 2 doit dépasser au moins $n/2$ feuilles de poids 1.

**En temps, pour les listes Python de l’annexe**, `del lst[0]` décale $m-1$ références dès le premier retrait. La somme de ces décalages est déjà en $\Theta(n^2)$ dans tous les cas. Recherches et mutations de `lst` coûtent au plus $O(m)$ par tour ; la concaténation des symboles coûte au plus $O(n)$ par fusion. Ainsi, tri exclu, **la construction sur les feuilles est en $\Theta(n^2)$ au mieux comme au pire**.

Pour l’appel complet sur un texte de longueur $N$, il faut ajouter le comptage des occurrences en $\Theta(N)$, sous l’hypothèse usuelle d’accès au dictionnaire en temps constant en moyenne.

### Q20
#### Solution

Les poids de `Z`, `C` et `B` sont respectivement 1, 1 et 3. Si les ex æquo sont présentés dans l’ordre de première apparition, le tri stable place `Z` avant `C`. Leur parent de poids 2 est réinséré avant `B`, d’où :

```python
htree = [
    [('Z', 1), ('C', 1), ['Z', 'C'], 2],
    ('B', 3),
    ['Z', 'C', 'B'],
    5
]
```

L’ordre d’insertion des dictionnaires, garanti en Python depuis la version 3.7, ne l’était pas en 2015. Si `ftble.items()` présente `C` avant `Z`, l’autre résultat possible s’obtient en **échangeant `Z` et `C` partout**.

### Q21
#### Solution

Pour l’ordre retenu en Q20, avec 0 à gauche et 1 à droite :

```text
Racine (5)
├─ 0 : nœud (2)
│  ├─ 0 : Z (1)
│  └─ 1 : C (1)
└─ 1 : B (3)
```

Les codes sont **`Z : 00`, `C : 01`, `B : 1`**. Dans l’autre ordre possible, seuls les codes de `Z` et `C` sont échangés.

## Partie V — Simulation physique

### Q22
#### Solution

Le second membre vaut $k(\sin t-s)/10$. On le fournit au solveur Scilab `ode`, avec $k$ comme paramètre supplémentaire.

```scilab
function ds = moteur(t, s, k)
    ds = (k / 10) * (sin(t) - s);
endfunction

function s = simule(k)
    t = (0:100) / 10;
    s = ode(0, 0, t, list(moteur, k));
endfunction
```

La condition initiale est $s(0)=0$ et le résultat contient les **101 valeurs** demandées.

### Q23
#### Solution

Pour chaque $k$ proposé, on calcule l’écart absolu maximal aux 101 mesures. On accepte le moteur dès qu’un de ces écarts maximaux est inférieur ou égal à une tolérance `tol`, fixée en unités du signal d’après les incertitudes de mesure et de simulation.

```scilab
function [defaut, ecarts] = diagnostic(s_mes, tol)
    obs = matrix(s_mes, 1, -1);
    K = [0.5 1.1 2];
    ecarts = zeros(1, 3);
    for j = 1:3
        ecarts(j) = max(abs(simule(K(j)) - obs));
    end
    defaut = (min(ecarts) > tol);
endfunction
```

**`defaut` vaut `%t` si et seulement si les trois modèles sont rejetés.** Aucun verdict numérique n’est possible sans l’enregistrement et la tolérance.

## Bilan

La trame est décodée selon la largeur de ses champs ; les statistiques temporelles sont calculées sur les intervalles entre échantillons. Le numéro de série relie test et validation. Pour Huffman, le tri par poids est conservé après chaque fusion, mais le coût des décalages dans une liste Python se distingue du nombre de comparaisons. Le diagnostic final porte sur la meilleure des trois simulations admissibles.
