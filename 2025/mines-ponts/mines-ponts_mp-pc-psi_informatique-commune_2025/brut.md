# Mines-Ponts MP-PC-PSI — Informatique commune 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/725c10a0721f9155b69481b66a1076d9378d8e74#diff-116374b0313f4568d687be5efe6c828caa6e42ed0685fff2b97bbee224b10998) |
| Révision | Claude Fable 5.2 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/95c7556d715a2468829df97154afa6ed8e835bfb#diff-116374b0313f4568d687be5efe6c828caa6e42ed0685fff2b97bbee224b10998) |

## Présentation du sujet

L’épreuve dure 2 heures et comporte 24 questions. Après deux requêtes SQL sur le fret maritime, elle étudie en Python le sac à dos 0/1 : chaque objet peut être pris une fois ou laissé. Il faut maximiser le profit sans dépasser la capacité $b$. Le sujet compare la force brute, un algorithme glouton, la programmation dynamique, la séparation et évaluation (PSE) et une méthode par colonie de fourmis (ACO).

Dans `obj[i]`, les deux composantes sont, dans cet ordre, le poids et le profit. Les rapports profit/poids supposent des poids strictement positifs ; la majoration du profit par ajout de tous les objets restants suppose des profits non négatifs.

## Partie 1 — Base de données - Exemple de fret maritime de conteneurs

### Q1
#### Solution

```sql
SELECT idC, 1.0 * val / taille AS ratio
FROM CONTENEURS
WHERE portDepC = 'Marseille'
  AND portDestC = 'Barcelone'
  AND dateDisp < '2025-01-01'
ORDER BY ratio DESC;
```

Le facteur `1.0` évite une division entière. La date limite est exclue.

### Q2
#### Solution

```sql
SELECT n.idN,
       (SELECT COUNT(*)
        FROM CONTENEURS AS c
        WHERE c.idN = n.idN AND c.idN <> 0) AS nb_conteneurs
FROM NAVIRES AS n;
```

Pour chaque navire, la sous-requête compte ses conteneurs et donne **0** en l’absence d’attribution. La valeur sentinelle `0` côté conteneurs ne constitue pas une attribution.

Si l’on ne retient que les navires ayant reçu au moins un conteneur, l’agrégation avec `GROUP BY` suffit :

```sql
SELECT idN, COUNT(*) AS nb_conteneurs
FROM CONTENEURS
WHERE idN <> 0
GROUP BY idN;
```

## Partie 2 — Structure de données pour l’espace des objets

### Q3
#### Solution

```python
def profit(obj, S):
    total = 0
    for i in range(len(obj)):
        total += obj[i][1] * S[i]
    return total
```

### Q4
#### Solution

```python
def contrainte(obj, S, b):
    charge = 0
    for i in range(len(obj)):
        charge += obj[i][0] * S[i]
    return charge <= b
```

## Partie 3 — Structure de données pour l’espace des solutions

### Q5
#### Solution

La feuille **b** est atteinte par gauche, gauche, droite : **`S = [1, 1, 0]`**. La feuille **c** est atteinte par gauche, droite, gauche : **`S = [1, 0, 1]`**.

### Q6
#### Solution

Chacune des $n$ décisions offre deux choix : il y a **$2^n$ feuilles**.

La force brute a donc un coût exponentiel. Avec `contrainte` et `profit` évalués sur des vecteurs complets, le coût est **$\Theta(n2^n)$** : le seul test de charge parcourt déjà $n$ positions à chacune des $2^n$ feuilles. Si l’on parcourt l’arbre implicitement en tenant à jour la charge et le profit, sans recopier les vecteurs, le calcul du meilleur profit prend **$\Theta(2^n)$** : chacun des $2^{n+1}-1$ nœuds coûte alors un temps constant.

## Partie 4 — Résolution approchée par un algorithme glouton

### Q7
#### Solution

Les rapports des objets 0, 1 et 2 valent respectivement $3/2$, $4$ et $1$. L’ordre d’examen est donc `Li = [1, 0, 2]`. On prend l’objet 1, puis l’objet 0 ; les capacités restantes sont successivement 4 et 2. L’objet 2, de poids 4, ne tient plus. On obtient **`S = [1, 1, 0]`**, de profit **7**.

### Q8
#### Solution

```python
Lqi.append(obj[i][1] / obj[i][0])  # ligne 5
Li[j] = Li[j - 1]                  # ligne 12
Li[j] = i                          # ligne 15
```

Les indices sont décalés avec les rapports. Avant l’insertion du rapport en position `i`, seuls les indices de positions strictement inférieures à `i` ont été réordonnés : l’objet à insérer porte donc l’indice d’origine `i`.

Après le tri, `Lqi[j]` contient le rapport de l’objet `Li[j]`. La condition de l’étape 2 s’écrit donc `Lqi[j] >= Lqi[j + 1]`. L’expression `Lqi[Li[j]]` de l’énoncé appliquerait la permutation une seconde fois.

### Q9
#### Solution

C’est un **tri par insertion décroissant**.

- **Meilleur cas : $\Theta(n)$.** Si les rapports sont déjà en ordre décroissant au sens large, le test du `while` échoue immédiatement à chaque insertion.
- **Pire cas : $\Theta(n^2)$.** Si les rapports sont strictement croissants, le rapport en position `i` passe devant les `i` rapports précédents. Le nombre de décalages vaut
  $$\sum_{i=1}^{n-1}i=\frac{n(n-1)}{2}.$$

La construction initiale des listes est linéaire et ne change pas ces ordres de grandeur.

### Q10
#### Solution

```python
while j < len(Li):                     # ligne 4
    if obj[Li[j]][0] <= b:             # ligne 5
        S[Li[j]] = 1                   # ligne 6
        b = b - obj[Li[j]][0]          # ligne 7
    j += 1                             # ligne 8 fournie
```

### Q11
#### Solution

Sans l’objet 2, le meilleur profit est 7, obtenu avec les objets 0 et 1. Avec l’objet 2, il reste une unité de capacité : on peut y ajouter l’objet 1, mais pas l’objet 0. On obtient **`S = [0, 1, 1]`**, de poids **5** et de profit **8**, qui est donc optimale. Le glouton fournit une solution réalisable, **pas nécessairement optimale**. Il reste pertinent pour obtenir rapidement une solution approchée : son coût se réduit à un tri et à un parcours des objets.

## Partie 5 — Résolution exacte par un algorithme de programmation dynamique

### Q12
#### Solution

Après les lignes 2 à 8 :

$$
T=\begin{pmatrix}
0&0&0&0&0&0\\
0&0&0&0&0&0\\
0&0&0&0&0&0\\
0&0&0&0&0&0
\end{pmatrix}.
$$

| `i` | `T[i+1]` à la fin de l’itération |
|---:|---|
| 0 | `[0, 0, 3, 3, 3, 3]` |
| 1 | `[0, 4, 4, 7, 7, 7]` |
| 2 | `[0, 4, 4, 7, 7, 8]` |

La fonction retourne **`T[3][5]`, soit 8**, le profit maximal réalisable avec les trois objets et une capacité de 5.

### Q13
#### Solution

L’initialisation écrit $(n+1)(b+1)$ cases. Le remplissage traite ensuite $n(b+1)$ cases avec un nombre constant d’opérations par case. Dans le modèle usuel de coût des opérations élémentaires, la complexité temporelle est donc

$$\boxed{C(n,b)=\Theta\big((n+1)(b+1)\big)}$$

soit **$\Theta(nb)$** pour $n,b\geq 1$.

### Q14
#### Solution

Au départ, `S = [0, 0, 0]`, `k = 2`, `r = 5`.

| Fin d’itération du `while` extérieur | `S` | `k` | `r` |
|---:|---|---:|---:|
| 1 | `[0, 0, 1]` | 1 | 1 |
| 2 | `[0, 1, 1]` | 0 | 0 |

La reconstruction prend l’objet 2 car `T[3][5] != T[2][5]`, puis l’objet 1 car `T[2][1] != T[1][1]`. Elle s’arrête sur `r == 0`. Le retour est **`([0, 1, 1], 8)`**.

Sur l’ensemble des deux boucles `while`, `k` ne fait que décroître : il y a au plus $n$ décrémentations. La construction de `S` ajoute un coût linéaire en $n$ ; **la complexité asymptotique totale est inchangée**.

## Partie 6 — Résolution exacte par un algorithme PSE

### Q15
#### Solution

```python
def estFeuille(a):
    return a != {} and a['g'] == {} and a['d'] == {}
```

Une feuille est un nœud dont les deux fils sont absents ; le dictionnaire vide représente l’absence de nœud.

### Q16
#### Solution

```python
def possible(obj, Sk, b):
    m = len(obj) - len(Sk)
    if not contrainte(obj, Sk + [0] * m, b):
        return False
    return profit(obj, Sk + [1] * m) > Pmin
```

Le prolongement par des zéros donne le poids minimal de la branche. Le prolongement par des uns donne un majorant de son profit, indépendamment de sa faisabilité. Si ce majorant ne dépasse pas strictement `Pmin`, aucune amélioration n’est perdue en coupant la branche.

### Q17
#### Solution

À partir de la ligne 9 uniquement :

```python
    else:
        for cote in ('g', 'd'):
            fils = arbre[cote]
            if possible(obj, fils['S'], b):
                KPpse(fils, obj, b)
```

Avant l’appel initial, `Sol` doit contenir la solution gloutonne et `Pmin` son profit : si aucune amélioration stricte n’est trouvée, cette solution est optimale et reste disponible.

On passe à `KPpse` la capacité initiale du sac. Si l’on utilise le code de Q10, il faut donc conserver cette valeur avant que le glouton ne diminue `b`.

## Partie 7 — Résolution approchée par colonie de fourmis (ACO)

### Q18
#### Solution

```python
for i in range(len(T)):
    T[i] = rho * T[i]
```

**Coquille à corriger en ligne 2 de la fonction :** la déclaration doit être `global SbestOfAll, PbestOfAll`, et non `global SbestOfAll, PbestOffAll`, pour que les lignes 10 et 11 lisent et modifient le même record global.

### Q19
#### Solution

```python
kmax = 0
Pmax = profit(obj, S[0])
for k in range(1, len(S)):
    p = profit(obj, S[k])
    if p > Pmax:
        Pmax = p
        kmax = k
```

Il y a au moins une fourmi. En cas d’égalité, ce code conserve la première fourmi ayant atteint le maximum du cycle.

### Q20
#### Solution

```python
depot = 1 / (1 + PbestOfAll - Pmax)
for i in range(len(T)):
    if S[kmax][i] == 1:
        T[i] += depot
    if T[i] < Tmin:
        T[i] = Tmin
    elif T[i] > Tmax:
        T[i] = Tmax
```

Le dépôt porte sur les objets de la meilleure fourmi **du cycle**. L’encadrement s’applique à **toutes** les traces après évaporation et dépôt.

### Q21
#### Solution

```python
o0 = randint(0, n - 1)  # ligne 15
S[k][o0] = 1            # ligne 17
b2 -= obj[o0][0]        # ligne 18
```

Chaque objet est initialement admissible puisque son poids est au plus $b$.

### Q22
#### Solution

```python
def construitProb(obj, candidats, b, T):
    m = len(candidats)
    prob = {}                                                     # 3
    for i in range(m):
        oi = candidats[i]                                         # 5
        prob[oi] = T[oi]**alpha * (b * obj[oi][1] / obj[oi][0])**beta  # 6
    s = sum(prob.values())
    for i in range(m):
        oi = candidats[i]                                         # 9
        prob[oi] = prob[oi] / s                                   # 10
    return prob
```

Le paramètre `b` est ici la capacité restante. Pour une liste non vide de candidats, la loi donnée suppose des poids de tirage définis et non négatifs, de somme `s` strictement positive.

### Q23
#### Solution

Dans le corps du `while` :

```python
prob = construitProb(obj, candidats, b2, T)
oi = choixCandidat(candidats, prob)
S[k][oi] = 1
b2 -= obj[oi][0]
candidats.remove(oi)
miseAjourCandidats(obj, candidats, b2)
```

## Partie 8 — Analyse des résultats

### Q24
#### Solution

Pour $n=20$ et $b=200$, les mesures, ramenées à la milliseconde, donnent :

| Méthode | Temps approximatif (ms) | Profit |
|---|---:|---:|
| Force brute | 1 275 | 567 |
| Glouton | 0,0230 | 548 |
| PSE | 26,75 | 567 |
| Programmation dynamique | 0,8504 | 567 |
| ACO, 5 fourmis, 1 itération | 0,2995 | 548 |
| ACO, 5 fourmis, 5 itérations | 1,273 | 567 |
| ACO, 5 fourmis, 50 itérations | 11,39 | 567 |

**L’optimum vaut 567.** Les trois méthodes exactes renvoient le même vecteur sur cette instance. Le PSE est environ 48 fois plus rapide que la force brute sur les temps affichés ; la programmation dynamique est la plus rapide des méthodes exactes. Le glouton est le plus rapide de tous, mais perd 19 unités de profit, soit environ 3,35 % de l’optimum.

L’ACO égale le glouton en une itération. Les essais à 5 et 50 itérations atteignent l’optimum, sans gain de qualité observé pour les 45 itérations supplémentaires. Avec les paramètres illustrés, la première évaporation laisse une trace de $6\times 0{,}8=4{,}8$ ; le premier dépôt vaut 1, d’où 5,8 sur les objets de la meilleure fourmi. Les cycles ultérieurs renforcent certains objets, tandis que d’autres traces atteignent le plancher 0,01.

Augmenter `nbAnts` ou `nbit` augmente le nombre de solutions construites et généralement le temps ; cela peut améliorer le meilleur profit, sans garantie d’optimalité. `alpha` règle l’influence des traces, `beta` celle du rapport profit/poids ; `rho` règle la persistance, et `Tmin`, `Tmax` limitent le contraste entre traces. Ces paramètres modifient la diversité des choix. **Un essai aléatoire par réglage ne suffit pas à établir un classement général.**

## Bilan

Le glouton fournit rapidement une solution réalisable qui sert aussi de borne inférieure au PSE. La programmation dynamique garantit l’optimum pour un coût dépendant de la capacité entière ; le PSE le garantit par élimination de branches sans amélioration possible. L’ACO permet d’ajuster le temps consacré à la recherche, mais ne certifie pas la qualité du résultat.
