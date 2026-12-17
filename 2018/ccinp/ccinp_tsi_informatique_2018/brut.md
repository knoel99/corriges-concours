# CCINP TSI — Informatique 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b9e2b6230f89acf99c3b4e8685d259a39d59ef58#diff-569ac69a59074ac0b96fcafadc67cbf1c504afac453e9451ae919debba25b750) |

## Présentation du sujet

Épreuve spécifique d'informatique de la filière TSI, session 2018 (jeudi 3 mai, 14 h – 17 h, durée 3 h, sans calculatrice) : « Optimisation d'un correcteur P.I.D. par un algorithme génétique ». Les réponses se rendent sur un Document Réponse (DR) de 12 pages ; les bibliothèques usuelles sont préchargées :

```python
from numpy import min, max, zeros, roots, real
from scipy import linspace
from scipy.signal import lti, step
from matplotlib import pyplot as plt
from random import random
```

Le sujet comporte six parties et 29 questions :

- **Partie I — Problématique** (Q1) : asservissement à retour unitaire, correcteur $C(p)$, système $G(p) = \frac{8}{1 + 1{,}13\,p + 0{,}273\,p^2 + 0{,}0072\,p^3}$, à déclarer avec `lti(numG, denG)`.
- **Partie II — Correction du système** (Q2 à Q6) : correcteur P.I.D. sous forme de fraction, produit et somme de polynômes représentés par des listes, fonctions de transfert en boucle ouverte et en boucle fermée.
- **Partie III — Détermination des critères d'optimisation** (Q7 à Q15) : stabilité, temps de réponse à 5 %, dépassement relatif, critère IAE, fonction coût, nombre de combinaisons à tester.
- **Partie IV — Résolution par un algorithme génétique** (Q16 à Q24) : gènes binaires de 16 caractères, décodage, tri, croisement, mutation, nouvelle génération, élimination des clones.
- **Partie V — Historique des candidats** (Q25 à Q28) : requêtes SQL sur la table `Historique`.
- **Partie VI — En conclusion** (Q29) : intérêt de l'algorithme génétique.

Convention de tout le sujet (annexe A.1) : une liste qui représente un polynôme range ses coefficients par puissances **décroissantes** de $p$.

## Partie I — Problématique

**I.2 — Système à réguler**

### Q1

#### Solution

$N_G(p) = 8$ et $D_G(p) = 0{,}0072\,p^3 + 0{,}273\,p^2 + 1{,}13\,p + 1$. Les coefficients sont rangés par puissances décroissantes de $p$ (annexe A.1) :

```python
numG = [8]
denG = [0.0072, 0.273, 1.13, 1]
G = lti(numG, denG)
```

## Partie II — Correction du système

**II.1 — Définition du correcteur P.I.D.**

### Q2

#### Solution

$C(p) = K_p\left(1 + \frac{1}{T_i p} + T_d p\right) = \frac{K_p T_i T_d\, p^2 + K_p T_i\, p + K_p}{T_i p}$, soit $N_C(p) = K_p T_i T_d\,p^2 + K_p T_i\,p + K_p$ et $D_C(p) = T_i\,p$ :

```python
def correcteur(Kp, Ti, Td):
    num = [Kp*Ti*Td, Kp*Ti, Kp]
    den = [Ti, 0]
    return num, den

numC, denC = correcteur(Kp, Ti, Td)
```

Le dénominateur a un coefficient constant nul (présence du terme intégrateur $\frac{1}{T_i p}$).

**II.2 — Détermination des fonctions de transfert en boucle ouverte et en boucle fermée**

### Q3

#### Solution

Avec `P = [a, b, c]` et `Q = [r, s]` : `deg_max = (3-1) + (2-1) = 3`, donc `P1`, `Q1` et `R` sont des listes de 4 zéros. Les lignes 6 à 9 recopient `P` et `Q` au début de `P1` et `Q1` : `P1 = [a, b, c, 0]`.

- **Avant la boucle `for k`** (ligne 11) : `Q1 = [r, s, 0, 0]` (elle valait `[0, 0, 0, 0]` à sa création, ligne 4).
- Déroulement de la double boucle, `R[k]` recevant la somme des `P1[i]*Q1[k-i]` pour $i$ de 0 à $k$ :
  - $k = 0$ : `R[0] = a*r` ;
  - $k = 1$ : `R[1] = a*s + b*r` ;
  - $k = 2$ : $i = 0$ ajoute `a*Q1[2] = 0`, $i = 1$ ajoute `b*s`. **Pour $k = 2$ et $i = 1$ : `R = [a*r, a*s + b*r, b*s, 0]`**. Puis $i = 2$ ajoute `c*r` ;
  - $k = 3$ : seul le terme $i = 2$ est non nul, `R[3] = c*s`.
- **À la fin de l'exécution** : `R = [a*r, a*s + b*r, b*s + c*r, c*s]`.

**Que fait `multi_listes` ?** Elle renvoie la liste des coefficients du produit des deux polynômes dont `P` et `Q` sont les listes de coefficients, l'élément d'indice $k$ étant le coefficient de $p^k$ (puissances croissantes) :

$$(a + b\,p + c\,p^2)(r + s\,p) = ar + (as + br)\,p + (bs + cr)\,p^2 + cs\,p^3$$

### Q4

#### Solution

```python
def inverse(liste):
    liste_r = []
    for i in range(len(liste)):
        liste_r.append(liste[len(liste) - 1 - i])
    return liste_r
```

La liste d'entrée n'est pas modifiée ; `inverse([1, 2, 3])` renvoie `[3, 2, 1]`.

### Q5

#### Solution

$F_1(p) \times F_2(p) = \frac{N_1(p)\,N_2(p)}{D_1(p)\,D_2(p)}$ : on multiplie les numérateurs entre eux et les dénominateurs entre eux. `multi_listes` travaille en puissances croissantes : on inverse les listes avant le produit, puis on inverse le résultat pour revenir aux puissances décroissantes.

```python
def multi_FT(num1, den1, num2, den2):
    num = inverse(multi_listes(inverse(num1), inverse(num2)))
    den = inverse(multi_listes(inverse(den1), inverse(den2)))
    return num, den
```

**Remarque.** Le produit de `multi_listes` est symétrique : inverser les deux listes d'entrée inverse exactement la liste de sortie. `multi_listes(num1, num2)` donne donc déjà la même liste que la ligne ci-dessus. En revanche, inverser **seulement** le résultat (sans inverser les entrées) rangerait les coefficients à l'envers.
### Q6

#### Solution

Les deux listes sont rangées par puissances décroissantes : les termes constants sont **à la fin**. On aligne donc les listes à droite, en ajoutant la plus courte aux derniers éléments de la plus longue.

```python
def somme_poly(P, Q):
    if len(P) >= len(Q):
        grand, petit = P, Q
    else:
        grand, petit = Q, P
    somme = []
    for c in grand:
        somme.append(c)
    d = len(grand) - len(petit)
    for i in range(len(petit)):
        somme[d + i] = somme[d + i] + petit[i]
    return somme
```

Exemple : `somme_poly([1, 2], [1, 0, 0, 5])` renvoie `[1, 0, 1, 7]`, c'est-à-dire $(p + 2) + (p^3 + 5) = p^3 + p + 7$. La fonction `FTBF` de l'énoncé s'en sert pour former $D_F = N_O + D_O$. On n'écrit pas `max(len(P), len(Q))` : le `max` importé est celui de `numpy`, qui attend une liste.

## Partie III — Détermination des critères d'optimisation

**III.2 — Stabilité**

### Q7

#### Solution

Le système est stable si toutes les racines de $P(p)$ ont une partie réelle strictement négative.

```python
def stabilite(P):
    parties_reelles = real(roots(P))
    stable = True
    for x in parties_reelles:
        if x >= 0:
            stable = False
    return stable
```

Variante en une ligne : `return max(real(roots(P))) < 0`.

**III.3 — Critères usuels d'optimisation**

### Q8

#### Solution

- `s_fin = s[-1]` est la dernière valeur calculée : c'est la valeur finale $s_\infty$ (approchée).
- La boucle parcourt les indices **en partant de la fin** : `j = len(t) - tt - 1` vaut `len(t) - 1`, puis `len(t) - 2`, etc.
- Le test est vrai quand, entre les instants `t[j-1]` et `t[j]`, la réponse **entre dans la bande** $[0{,}95\,s_\infty\,;\,1{,}05\,s_\infty]$ : soit par le bas (`s[j-1] < 0.95*s_fin < s[j]`), soit par le haut (`s[j-1] > 1.05*s_fin > s[j]`).
- Comme on remonte le temps et qu'on s'arrête (`break`) au premier franchissement rencontré, il s'agit du **dernier** franchissement : après `t[j]`, la réponse ne sort plus de la bande. C'est la définition du temps de réponse à 5 %.
- Le franchissement réel a lieu entre deux points calculés : $t_{j-1} < T_{5\%} \leq t_j$. La fonction renvoie `t[j]`, la borne supérieure de cet intervalle.

**Conclusion : la valeur renvoyée est une valeur approchée de $T_{5\%}$, à un pas de temps près, et elle le majore.** (Si la réponse ne quitte jamais la bande, la fonction renvoie 0.)

### Q9

#### Solution

On remonte depuis la fin tant que le point précédent est encore dans la bande :

```python
def Temps_reponse(s, t):
    s_fin = s[-1]
    j = len(t) - 1
    while j > 0 and s[j-1] >= 0.95*s_fin and s[j-1] <= 1.05*s_fin:
        j = j - 1
    T5 = t[j]
    return T5
```

À la sortie de la boucle, soit `s[j-1]` est hors de la bande alors que tous les points suivants y sont (on renvoie `t[j]`, comme la fonction d'origine), soit `j = 0` : la réponse n'est jamais sortie de la bande et `T5 = t[0] = 0`.

### Q10

#### Solution

$D_1 = \frac{s_{max} - s_\infty}{s_\infty}$, avec $s_\infty$ approchée par la dernière valeur de `s` :

```python
def depassement(s, t):
    s_inf = s[-1]
    s_max = max(s)
    D1 = (s_max - s_inf) / s_inf
    return D1
```

Le résultat est un rapport (0,05 pour 5 %), comme la référence `D10 = 0.05` de la fonction coût. L'argument `t` n'est pas utilisé.

**III.4 — Critère de la valeur absolue de l'intégrale de l'erreur**

### Q11

#### Solution

**Méthode des trapèzes.** Sur chaque intervalle $[t_i, t_{i+1}]$, l'aire sous $|\varepsilon(t)| = |1 - s(t)|$ est approchée par celle d'un trapèze :

$$IAE \approx \sum_{i=0}^{n-2} \frac{|1 - s_i| + |1 - s_{i+1}|}{2}\,(t_{i+1} - t_i)$$

```python
def critere_IAE(s, t):
    IAE = 0
    for i in range(len(t) - 1):
        IAE = IAE + (abs(1 - s[i]) + abs(1 - s[i+1])) / 2 * (t[i+1] - t[i])
    return IAE
```

L'intégrale jusqu'à $+\infty$ est limitée à la durée de simulation : l'erreur tend vers 0 (action intégrale), la partie négligée est très petite. La méthode des rectangles, `IAE = IAE + abs(1 - s[i]) * (t[i+1] - t[i])`, est aussi acceptée.

**III.5 — Fonction coût**

### Q12

#### Solution

Avec $k_1 = k_2 = k_3 = 1$, la fonction renvoie la moyenne des trois critères rapportés à ceux du réglage de référence :

$$\text{cout} = \frac{1}{3}\left(\frac{T_5}{T_{50}} + \frac{D_1}{D_{10}} + \frac{IAE}{IAE_0}\right)$$

Pour le réglage de référence, chaque rapport vaut 1, donc le coût vaut 1. Les trois critères sont positifs, donc le coût est positif. **La configuration est meilleure que la référence si la valeur renvoyée est dans l'intervalle $[0\,;\,1[$.**

### Q13

#### Solution

```python
def calcul_coef_correcteur(Ip, Ii, Id):
    Kpmin, Kpmax = 0.01, 100
    Timin, Timax = 0.01, 100
    Tdmin, Tdmax = 0, 50
    Kp = (Kpmax - Kpmin) * Ip / (2**16 - 1) + Kpmin
    Ti = (Timax - Timin) * Ii / (2**16 - 1) + Timin
    Td = (Tdmax - Tdmin) * Id / (2**16 - 1) + Tdmin
    return Kp, Ti, Td
```

Chacun des trois entiers prend $2^{16}$ valeurs (de 0 à $2^{16} - 1$). Le nombre de combinaisons est :

$$\left(2^{16}\right)^3 = 2^{48} = 2^8 \times \left(2^{10}\right)^4 \approx 256 \times 10^{12} \approx 2{,}6 \times 10^{14}$$

La valeur exacte est $2^{48} \approx 2{,}8 \times 10^{14}$ : l'ordre de grandeur est de quelques centaines de milliers de milliards.

### Q14

#### Solution

Les lignes 2 à 5 sont fournies (la ligne 2 du DR appelle la fonction de Q13). On complète :

```python
def calcul_cout(Ip, Ii, Id):
    Kp, Ti, Td = calcul_coef_correcteur(Ip, Ii, Id)
    numC, denC = correcteur(Kp, Ti, Td)
    num_BO, den_BO = multi_FT(numG, denG, numC, denC)
    num_BF, den_BF = FTBF(num_BO, den_BO)
    stable = stabilite(den_BF)
    if stable:
        t, s = rep_Temp(Kp, Ti, Td)
        T5 = Temps_reponse(s, t)
        D1 = depassement(s, t)
        IAE = critere_IAE(s, t)
        cout = ponderation_cout(T5, D1, IAE)
    else:
        cout = 100
    return cout
```

`rep_Temp` renvoie le temps puis la sortie, d'où `t, s = rep_Temp(...)` ; les fonctions de critère attendent `(s, t)`.

### Q15

#### Solution

Durée d'un test exhaustif : $2^{48} \times 10{,}3 \times 10^{-3} \approx 2{,}8 \times 10^{14} \times 10^{-2} \approx 2{,}9 \times 10^{12}$ s. Une année dure environ $3{,}2 \times 10^{7}$ s, soit **environ 90 000 ans de calcul**. **Il n'est pas envisageable de tester toutes les combinaisons** : il faut une méthode qui n'explore qu'une petite partie des cas, d'où l'algorithme génétique.

## Partie IV — Résolution par un algorithme génétique

**IV.2 — Initialisation des candidats**

### Q16

#### Solution

`genererGene(n)` construit un gène aléatoire : `random()` renvoie un flottant de $[0, 1[$, donc `int(random()*2)` vaut 0 ou 1 avec la même probabilité ; `str` le convertit en caractère, ajouté à la chaîne `b2`, et cela `n` fois. La valeur renvoyée (notée `gen2` dans l'annexe A.3, `b2` dans le listing) est une **chaîne de caractères** (`str`) de `n` caractères `'0'` ou `'1'`. Chaque paramètre prenant $2^{16}$ valeurs, un gène a 16 caractères : **`n = 16`**.

### Q17

#### Solution

Un candidat est une liste de trois gènes ; on en crée 100 :

```python
def generer_liste_initiale(n):
    CandidatS = []
    for i in range(100):
        Candidat = [genererGene(n), genererGene(n), genererGene(n)]
        CandidatS.append(Candidat)
    return CandidatS
```

### Q18

#### Solution

Le premier caractère est le bit de poids faible : le caractère d'indice $i$ a pour poids $2^i$. Dans `'1001001000000000'`, les `'1'` sont aux indices 0, 3 et 6 :

$$2^0 + 2^3 + 2^6 = 1 + 8 + 64 = \boxed{73}$$

### Q19

#### Solution

```python
def decodage(b2):
    b10 = 0
    for i in range(len(b2)):
        b10 = b10 + float(b2[i]) * 2**i
    return b10
```

`decodage('1001001000000000')` renvoie `73.0`.

**IV.3 — Tri et sélection des candidats**

### Q20

#### Solution

C'est un **tri par insertion** : pour chaque indice `i`, on cherche parmi les éléments déjà triés `L[0:i]` la position `p` de `L[i]` (boucle `while`), puis on le retire (`pop`) et on l'insère à cette position (`insert`). Les candidats sont rangés par coût croissant. En notant $n$ la longueur de `L` :

- **meilleur cas** (liste déjà triée) : le test `if` est toujours faux, une seule comparaison par élément, soit $n - 1$ comparaisons : complexité **linéaire, $O(n)$** ;
- **pire cas** (liste triée dans l'ordre inverse) : l'élément d'indice `i` est comparé aux `i` précédents, soit de l'ordre de $\frac{n(n-1)}{2}$ comparaisons : complexité **quadratique, $O(n^2)$**.

Chaque comparaison appelle deux fois `perf`, donc `calcul_cout` : c'est elle qui domine le temps de calcul.

**IV.4 — Croisement des candidats**

### Q21

#### Solution

Pour chacun des trois gènes, l'enfant 1 garde les caractères 1 à 4 et 13 à 16 du parent 1 (indices 0 à 3 et 12 à 15) et reçoit les caractères 5 à 12 du parent 2 (indices 4 à 11) ; l'enfant 2 fait l'inverse.

```python
def croisement(P1, P2):
    E1 = []
    E2 = []
    for k in range(3):
        E1.append(P1[k][:4] + P2[k][4:12] + P1[k][12:])
        E2.append(P2[k][:4] + P1[k][4:12] + P2[k][12:])
    return E1, E2
```

Vérification sur l'exemple de l'énoncé, premier gène : `'1111' + '00000000' + '1111' = '1111000000001111'` ; troisième gène : `'1111' + '00001111' + '0000' = '1111000011110000'`. Ce sont bien les gènes de `E1`.

### Q22

#### Solution

`mutation(E, i, j)` inverse le caractère d'indice `j` du gène d'indice `i`. Ici `i = 1` désigne le deuxième gène, `'0000000000000000'`, et `j = 12` son treizième caractère, qui vaut `'0'` : il devient `'1'`. La commande renvoie :

```python
['1111111111111111', '0000000000001000', '1111111100000000']
```

(la liste `Candidat` est elle-même modifiée).

### Q23

#### Solution

Deuxième boucle : 30 couples tirés parmi les candidats d'indices 1 à 19 (le meilleur, d'indice 0, est exclu), chaque couple donnant deux enfants mutés.

```python
def nouvGeneration(L):  # L la liste actuelle des candidats
    L_new = L
    for i in range(10):
        E1, E2 = croisement(L[0], L[int(random()*19)+1])
        L_new.append(mutation(E1, int(random()*3), int(random()*16)))
        L_new.append(mutation(E2, int(random()*3), int(random()*16)))
    for i in range(30):
        a = int(random()*19) + 1
        b = int(random()*19) + 1
        while b == a:
            b = int(random()*19) + 1
        E1, E2 = croisement(L[a], L[b])
        L_new.append(mutation(E1, int(random()*3), int(random()*16)))
        L_new.append(mutation(E2, int(random()*3), int(random()*16)))
    return L_new
```

`int(random()*19) + 1` est un entier de 1 à 19. La boucle `while` évite de croiser un candidat avec lui-même. Bilan : $20 + 2 \times 10 + 2 \times 30 = 100$ candidats.

### Q24

#### Solution

On compare chaque candidat à ceux qui le précèdent ; tant qu'il est le clone de l'un d'eux, on le remplace par un candidat tiré au hasard.

```python
def doublons(L):
    for i in range(1, len(L)):
        while L[i] in L[:i]:
            L[i] = [genererGene(n), genererGene(n), genererGene(n)]
    return L
```

Deux candidats sont égaux si leurs trois gènes sont identiques. La première occurrence est conservée : les 20 meilleurs, placés en tête de liste, ne sont jamais remplacés. `n` est la variable globale du programme (16).

## Partie V — Historique des candidats

Les numéros d'itération vont de 0 à 49 (`range(cycle)`). Un candidat est présent de l'itération `apparition` à l'itération `disparition` incluses.

### Q25

#### Solution

**But** : obtenir le plus petit score de la table, c'est-à-dire le coût du meilleur candidat trouvé par l'algorithme. **Résultat** sur l'extrait du tableau 2 : **0,618248479198** (candidat d'`Id` 65).

### Q26

#### Solution

```sql
SELECT disparition - apparition FROM Historique
WHERE score = (SELECT MIN(score) FROM Historique);
```

**Résultat** : le meilleur candidat (`Id` 65) apparaît à l'itération 21 et est encore présent à l'itération 49, la dernière : **$49 - 21 = 28$**. **Conclusion** : le meilleur candidat est trouvé dès l'itération 21 et les 28 itérations suivantes n'apportent aucune amélioration. On peut arrêter l'algorithme avant la 50e itération, par exemple dès que le meilleur candidat n'a pas changé depuis un nombre fixé d'itérations.

### Q27

#### Solution

**But** : obtenir les identifiants des candidats apparus strictement avant l'itération 15 et disparus strictement après, c'est-à-dire les candidats présents à l'itération 15 qui existaient déjà avant elle et lui ont survécu. **Résultat** sur l'extrait du tableau 2 : les `Id` **46** (itérations 12 à 16) et **50** (itérations 13 à 18).

### Q28

#### Solution

Un candidat est présent à l'itération 20 s'il est apparu au plus tard à l'itération 20 et a disparu au plus tôt à l'itération 20 :

```sql
SELECT AVG(gene_Kp), AVG(gene_Ti), AVG(gene_Td) FROM Historique
WHERE apparition <= 20 AND disparition >= 20;
```

(Si l'on compte les itérations à partir de 0, la 20e porte le numéro 19 : on remplace alors 20 par 19.)

## Partie VI — En conclusion

### Q29

#### Solution

Sur la figure 7, la réponse $s_{gene}(t)$ obtenue par l'algorithme génétique monte plus vite que la réponse $s_{prat}(t)$ du réglage pratique : elle entre dans la bande à ±5 % plus tôt (vers 0,1 s au lieu de 0,123 s), dépasse moins la consigne (environ 2 % au lieu de 5 %) et l'aire entre la courbe et la consigne est plus petite. L'erreur finale est nulle dans les deux cas. Le score du meilleur candidat, 0,618, est inférieur à 1 : le coût est réduit d'environ 38 % par rapport à la référence.

**L'algorithme génétique est donc pertinent** : il améliore le réglage en évaluant seulement quelques milliers de combinaisons (au plus $50 \times 80$ nouveaux candidats), alors que le test des $2^{48}$ combinaisons est impossible (Q15). Ses limites : le résultat dépend de tirages aléatoires et rien ne garantit que l'optimum trouvé soit le meilleur possible ; une trentaine d'itérations ont été inutiles ici (Q26) ; enfin le réglage obtenu ($K_p \approx 65$, bien plus grand que $K_{p0} = 2{,}33$) reste à valider sur le système réel, qui limite la commande.

## Bilan

- **Polynômes et listes** : coefficients par puissances décroissantes pour `lti` ; produit par double boucle (`multi_listes`), somme en alignant les listes à droite (`somme_poly`) ; $BF = \frac{N_O}{N_O + D_O}$.
- **Correcteur P.I.D.** : $C(p) = \frac{K_p T_i T_d\,p^2 + K_p T_i\,p + K_p}{T_i\,p}$.
- **Critères** : stabilité par le signe des parties réelles des pôles (`roots`, `real`) ; temps de réponse à 5 % par parcours depuis la fin ; dépassement relatif ; IAE par la méthode des trapèzes ; coût égal à 1 pour la référence, à minimiser.
- **Taille du problème** : $2^{48} \approx 2{,}8 \times 10^{14}$ combinaisons, environ 90 000 ans à 10,3 ms l'une.
- **Algorithme génétique** : gènes en chaînes de 16 caractères (poids faible en premier), tri par insertion ($O(n)$ à $O(n^2)$), croisement par tranches, mutation d'un caractère, 100 candidats par génération, suppression des clones.
- **SQL** : `MIN`, `AVG`, sous-requête pour retrouver la ligne du meilleur score, conditions sur `apparition` et `disparition`.
