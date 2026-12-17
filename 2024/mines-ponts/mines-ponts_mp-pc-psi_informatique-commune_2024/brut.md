# Mines-Ponts MP-PC-PSI — Informatique commune 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3f30204aac23c21c74f726c270b274001d1c5fc5#diff-f3f9e8e1b313a767b7476ea3f35fecb5b41300e68547f82a62dce29767738a41) |

## Présentation du sujet

L’épreuve dure 2 heures, sans calculatrice. Les questions Q1 à Q14 portent sur la compression : comptage des caractères en Python, calcul de fréquences en SQL et codage arithmétique. Les questions Q15 à Q25 portent sur le décodage d’un message bruité : on cherche un chemin de poids maximal dans un graphe en couches, d’abord par une stratégie gloutonne, puis par programmation dynamique.

## 1 — Compression du message d’Alice : codage arithmétique

### Q1
#### Solution

On choisit **`a : 0`, `b : 10`, `c : 11`**, dans l’ordre demandé. Aucun mot de code n’est préfixe d’un autre : un `0` initial décode un `a`, tandis qu’après un `1` il faut lire exactement un bit supplémentaire, qui distingue `b` de `c`.

Le codage de `abaabaca` est `0 10 0 0 10 0 11 0`, soit **11 bits** sans les espaces.

## 1.1 — Analyse du texte source

### Q2
#### Solution

```python
def nbCaracteres(c, s):
    nb = 0
    for x in s:
        if x == c:
            nb += 1
    return nb
```

Le compteur est incrémenté une fois par occurrence. Les $n$ caractères sont examinés une fois chacun : le temps est **$\Theta(n)$**.

### Q3
#### Solution

La fonction renvoie **`['a', 'b', 'c']`**. Elle lit `s` de gauche à droite et ajoute le caractère courant seulement s’il ne figure pas encore dans la liste. Les caractères distincts sont donc rangés par ordre de première apparition.

### Q4
#### Solution

Chacun des $n$ tests d’appartenance examine au plus $k$ éléments, d’où un coût en $O(nk)$.

Considérons une chaîne commençant par ses $k$ caractères distincts et se poursuivant uniquement par le dernier d’entre eux. Les insertions demandent au total $k(k-1)/2$ comparaisons et les $n-k$ recherches suivantes en demandent $k$ chacune. Avec le coût fixe des $n$ tours, on atteint bien la borne :

$$
\boxed{\Theta(nk)\text{ dans le pire cas}}
$$

### Q5
#### Solution

La fonction renvoie la liste des couples `(caractère, nombre d’occurrences dans s)`, dans l’ordre de première apparition. Pour `babaaaabca`, le résultat est **`[('b', 3), ('a', 6), ('c', 1)]`**.

### Q6
#### Solution

`listeCaracteres(s)` coûte $O(nk)$. Ensuite, il y a exactement $k$ appels à `nbCaracteres`, chacun de coût $\Theta(n)$. Le coût total dans le pire cas est donc **$\Theta(nk)$**.

### Q7
#### Solution

```python
def analyseTexte(s):
    effectifs = {}
    for c in s:
        if c in effectifs:
            effectifs[c] += 1
        else:
            effectifs[c] = 1
    return effectifs
```

Après chaque tour, le dictionnaire contient les effectifs du préfixe lu. Sous l’hypothèse de coût constant des opérations sur une clé, le temps est **$\Theta(n)$**, sans facteur $k$, en un seul parcours de `s`.

## 1.2 — Exploitation d’analyses existantes

### Q8
#### Solution

```sql
SELECT DISTINCT auteur
FROM corpus;
```

### Q9
#### Solution

Le numérateur compte les occurrences dans les livres en français. Le dénominateur est la longueur totale des textes de tout le corpus, supposée non nulle.

```sql
SELECT f.symbole,
       1.0 * SUM(f.nb) / (
           SELECT SUM(nombreCaracteres)
           FROM corpus
       ) AS frequence
FROM (
    SELECT c.symbole, SUM(o.nombreOccurrences) AS nb
    FROM caractere AS c
    JOIN occurrences AS o ON o.idCar = c.idCar
    JOIN corpus AS l ON l.idLivre = o.idLivre
    WHERE l.langue = 'Français'
    GROUP BY c.symbole
    UNION
    SELECT symbole, 0 AS nb
    FROM caractere
) AS f
GROUP BY f.symbole;
```

Les effectifs français sont additionnés par symbole avant l’union. L’ajout d’un effectif nul par symbole assure sa présence même s’il est absent des livres français. `UNION` fusionne les deux lignes d’un symbole uniquement si son total vaut déjà zéro. Le facteur `1.0` impose une division non entière. Chaque livre est compté une seule fois au dénominateur.

Pour calculer la fréquence parmi les seuls caractères des livres français, on ajoute `WHERE langue = 'Français'` dans la sous-requête du dénominateur.

## 1.3 — Compression

### Q10
#### Solution

Sur un intervalle courant $[g\,;\,d[$, une borne relative $u$ devient $g+(d-g)u$. On obtient :

| Préfixe | Intervalle |
|---|---|
| `b` | $[0{,}2\,;\,0{,}3[$ |
| `ba` | $[0{,}2\,;\,0{,}22[$ |
| `bac` | $[0{,}2+0{,}02\times0{,}3\,;\,0{,}2+0{,}02\times0{,}5[$ |

L’intervalle demandé est **$[0{,}206\,;\,0{,}210[$**.

### Q11
#### Solution

```python
def codage(s):
    g, d = 0.0, 1.0
    for c in s:
        g, d = codeCar(c, g, d)
    return g, d
```

À chaque tour, `codeCar` remplace l’intervalle du préfixe déjà codé par celui du préfixe prolongé de `c`.

## 1.4 — Décodage

### Q12
#### Solution

L’intervalle de `ad` est $[0{,}10\,;\,0{,}18[$, de largeur $0{,}08$. La portion relative $[0{,}2\,;\,0{,}3[$, associée à `b`, y détermine le sous-intervalle **$[0{,}116\,;\,0{,}124[$**. Il contient $0{,}123$ : le caractère suivant est **`b`**.

### Q13
#### Solution

**`b` et `ba`** conviennent : leurs intervalles respectifs sont $[0{,}2\,;\,0{,}3[$ et $[0{,}2\,;\,0{,}22[$, tous deux fermés en $0{,}2$. Le réel ne précise pas à quelle profondeur s’arrêter : une chaîne et l’un de ses prolongements peuvent être représentés par le même réel.

### Q14
#### Solution

```python
def decodage(x):
    g, d = 0.0, 1.0
    s = ''
    while True:
        c = decodeCar(x, g, d)
        s += c
        if c == '#':
            return s
        g, d = codeCar(c, g, d)
```

On conserve `x` et on affine l’intervalle après chaque caractère ordinaire. Pour un `x` codant une chaîne terminée, en calcul exact, la boucle atteint `#`, **inclus dans la chaîne renvoyée**.

## 2 — Décodage du message reçu par Bob à l’aide de l’algorithme de Viterbi

## 2.1 — Modélisation du canal de communication par un graphe

### Q15
#### Solution

On suppose $N\geq 1$ et $K\geq 1$. Chacune des $N$ couches contient $K$ sommets. Chacune des $N-1$ paires de couches consécutives est reliée par $K^2$ arcs orientés.

En excluant la source, la cible et les arcs associés, on compte **$NK$ sommets et $(N-1)K^2$ arcs**.

### Q16
#### Solution

Le graphe comporte deux couches de trois sommets, d’indices de symbole $0,1,2$ dans cet ordre.

- De $\sigma$ aux sommets $S_{i,0}$, les poids sont ceux de la ligne `E[2]`, soit **$(0{,}1\,;\,0{,}1\,;\,0{,}6)$**.
- De $S_{i,0}$ à $S_{k,1}$, le poids vaut $P_{i,k}E_{0,k}$. La matrice des neuf arcs, **départs en lignes et arrivées en colonnes**, est :

$$
\begin{pmatrix}
0{,}21 & 0{,}04 & 0{,}15 \\
0{,}28 & 0{,}08 & 0{,}06 \\
0{,}14 & 0{,}06 & 0{,}15
\end{pmatrix}.
$$

- De chacun des trois sommets $S_{k,1}$ à $\tau$, le poids est **1**.

### Q17
#### Solution

Le choix de l’un des $K$ symboles à chacune des $N$ dates détermine un unique chemin, et toutes les suites de choix sont possibles. Il y a donc **$K^N$ chemins**. Pour $K\geq 2$, leur nombre croît exponentiellement avec $N$ : l’exploration exhaustive n’est pas envisageable pour de longs messages.

## 2.2 — Stratégie gloutonne

### Q18
#### Solution

Pour une liste non vide :

```python
def maximumListe(liste):
    imax = 0
    for i in range(1, len(liste)):
        if liste[i] > liste[imax]:
            imax = i
    return liste[imax], imax
```

Le test strict conserve **le premier indice du maximum** en cas d’égalité.

### Q19
#### Solution

`Obs[0]` est un entier. Il faut lire **`E[Obs[0]][i]`**, et non `E[Obs[0][i]]` : les probabilités initiales occupent la **ligne** `Obs[0]`. On corrige donc l’auxiliaire fourni.

```python
def initialiserGlouton(Obs, E, K):
    return maximumListe(E[Obs[0]])[1]

def glouton(Obs, P, E, K, N):
    etat = initialiserGlouton(Obs, E, K)
    chemin = [etat]
    for j in range(1, N):
        poids = [P[etat][i] * E[Obs[j]][i] for i in range(K)]
        _, etat = maximumListe(poids)
        chemin.append(etat)
    return chemin
```

À chaque date après la première, on choisit la destination de l’arc de poids maximal issu de l’état retenu.

### Q20
#### Solution

L’initialisation parcourt $K$ valeurs. Chacune des $N-1$ étapes suivantes construit puis parcourt une liste de $K$ poids. Le temps total est **$\Theta(NK)$**.

### Q21
#### Solution

Dans la figure 4, le glouton choisit d’abord l’état 0 car $0{,}6>0{,}4$. Il choisit ensuite l’arc vers l’état 0 car $0{,}5>0{,}1$.

Le chemin **$\sigma\to S_{0,0}\to S_{0,1}\to\tau$**, soit **`[0, 0]`**, a pour poids $0{,}6\times0{,}5=0{,}30$. Le chemin `[1, 0]` a pour poids $0{,}4\times0{,}9=0{,}36$. **L’approche gloutonne ne garantit pas l’optimum global.**

## 2.3 — Stratégie de programmation dynamique

### Q22
#### Solution

Pour un arc de poids $p>0$, on prend comme coût $-\ln p$, qui est positif ou nul puisque $p\leq 1$. Pour un chemin $C$ de poids non nul :

$$
\sum_{a\in C}(-\ln p_a)=-\ln\left(\prod_{a\in C}p_a\right).
$$

Comme $-\ln$ est strictement décroissante, minimiser ce coût revient à maximiser le produit. **L’algorithme de Dijkstra** s’applique. Un arc de probabilité nulle reçoit un coût infini ; on peut l’écarter pour chercher un chemin de poids non nul. S’il n’existe aucun tel chemin, le poids maximal est zéro.

### Q23
#### Solution

```python
def construireTableauViterbi(Obs, P, E, K, N):
    T, argT = initialiserViterbi(E, Obs[0], K, N)
    for j in range(1, N):
        for i in range(K):
            e = E[Obs[j]][i]
            candidats = [T[k][j - 1] * P[k][i] * e
                         for k in range(K)]
            T[i][j], argT[i][j] = maximumListe(candidats)
    return T, argT
```

Tout chemin arrivant en $S_{i,j}$ passe par un prédécesseur $S_{k,j-1}$. Pour $k$ fixé, le meilleur poids possible est celui du meilleur préfixe arrivant en ce prédécesseur, multiplié par le poids de l’arc final. Le maximum donne `T[i][j]` et l’indice retenu donne `argT[i][j]`. Le parcours par colonnes garantit que tous les préfixes nécessaires sont déjà évalués.

### Q24
#### Solution

Le maximum de la dernière colonne est $1{,}8\times10^{-5}$, sur la ligne 0. À partir de cet état, on lit `argT` de droite à gauche :

| Date $j$ | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
|---|---|---|---|---|---|---|---|---|
| État $i_j$ | 0 | 0 | 1 | 1 | 2 | 0 | 0 | 2 |

La séquence dans l’ordre chronologique est **`[2, 0, 0, 2, 1, 1, 0, 0]`**.

### Q25
#### Solution

L’initialisation des deux tables coûte $\Theta(NK)$. Pour chacune des $K(N-1)$ cases à compléter dans `T`, on examine $K$ prédécesseurs.

Pour $N\geq 2$, le temps est donc **$\Theta(NK^2)$**. Pour $N=1$, il se réduit à $\Theta(K)$. La recherche du dernier état et la remontée, en $O(K+N)$, ne changent pas ces ordres.

L’espace de travail, hors données d’entrée, est **$\Theta(NK)$** pour les deux tables, la liste temporaire des $K$ candidats ne changeant pas cet ordre.

## Bilan

Un dictionnaire permet d’obtenir tous les effectifs en un passage. Le codage arithmétique exploite les fréquences en emboîtant des intervalles ; le symbole de fin indique quand cesser de les affiner. Pour le décodage du canal, conserver **un meilleur préfixe par état et par date**, plutôt qu’un seul chemin glouton, permet de retrouver une séquence optimale sans énumérer les $K^N$ chemins.
