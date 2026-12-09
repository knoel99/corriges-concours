# CCINP TSI — Informatique 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique d'informatique de la filière TSI, session 2018 (jeudi 3 mai, 14 h – 17 h, durée 3 h, sans calculatrice) : « Optimisation d'un correcteur PID par un algorithme génétique ». Les réponses se rendent sur un Document Réponse (DR) de 12 pages ; les bibliothèques usuelles sont préchargées :

```python
from numpy import min, max, zeros, roots, real
from scipy import linspace
from scipy.signal import lti, step
from matplotlib import pyplot as plt
from random import random
```

Le sujet comporte cinq parties et 29 questions :

- **Partie I — Problématique** : schéma de l'asservissement à retour unitaire (consigne $e(p)$, erreur $\varepsilon(p)$, correcteur PID $C(p)$, procédé $G(p)$, sortie $s(p)$), FTBO et FTBF ; Q1 déclare le procédé, du premier ordre, $G(p) = \frac{K}{1+\tau p}$ avec $K = 1{,}13$ et $\tau = 0{,}273$ s, sous la forme `lti(numG, denG)`.
- **Partie II — Correcteur du système** (Q2 à Q10) : représentation des fonctions de transfert par listes de coefficients (`num`, `den`, puissances décroissantes de $p$) ; produit de polynômes (`multi_listes`) et somme ; FTBO = $C(p)G(p)$ et FTBF = $\frac{\mathrm{FTBO}}{1+\mathrm{FTBO}}$ ; réponse indicielle, temps de réponse à 5 % et dépassement.
- **Partie III — Règles d'évaluation** (Q11 à Q15) : critère de coût combinant temps de réponse à 5 % ($T_5$) et dépassement relatif ($D_1$) ; fonction d'évaluation d'un correcteur.
- **Partie IV — Bureau d'étude, algorithme génétique** (Q16 à Q24) : codage binaire des trois paramètres $(K_p, Ti, Td)$ (16 bits par gène, chromosome de 32 bits), population initiale, sélection, croisement à deux points (figure 9), mutation, nouvelle génération et tri.
- **Partie V — Historique des données, cas concret** (Q25 à Q29) : table `HISTORIQUE(N°, GENE_KP, GENE_TI, GENE_TD, SCORE, APPARITION, DISPARITION)` et cinq requêtes SQL.

**Précision sur les figures.** Plusieurs schémas et blocs de code de l'énoncé utilisent des polices de symboles non restituées par l'extraction texte (les formules y apparaissent illisibles). Là où une valeur numérique n'est pas lisible, la méthode et la réponse déductible du texte sont données, sans inventer de valeur ; la limite est signalée dans la revue.

## Partie I — Problématique

Schéma de l'asservissement à retour unitaire : $u(p) = C(p)\,\varepsilon(p)$ et $s(p) = G(p)\,u(p)$ avec $\varepsilon(p) = e(p) - s(p)$ ; la FTBO vaut $C(p)G(p)$ et la FTBF $\frac{C(p)G(p)}{1+C(p)G(p)}$, de sorte que $s(p) = \mathrm{FTBF}(p)\,e(p)$. Le correcteur est un PID : $C(p) = K_p\left(1 + \frac{1}{T_i p} + T_d p\right)$. Le procédé étudié est du premier ordre : $G(p) = \frac{K}{1+\tau p}$, avec $K = 1{,}13$ et $\tau = 0{,}273$ s.

**I.2 — Système asservi**

### Q1

#### Solution

$G(p) = \frac{K}{1+\tau p}$, donc le numérateur est le polynôme constant $K$ et le dénominateur $1 + \tau p$. En listant les coefficients par puissances décroissantes de $p$ (convention `scipy.signal.lti`) :

```python
numG = [1.13]
denG = [0.273, 1]
G = lti(numG, denG)
```

**Remarque.** Une troisième constante figure à côté du schéma de l'énoncé sans être lisible dans le texte extrait ; si le procédé comporte un retard pur $e^{-Tp}$, celui-ci n'entre pas dans la représentation `lti` (qui ne gère que les fractions rationnelles).

## Partie II — Correcteur du système

**II.1 — Déclaration du correcteur PID**

### Q2

#### Solution

$C(p) = K_p\left(1 + \frac{1}{T_i p} + T_d p\right) = \frac{K_p T_i T_d\, p^2 + K_p T_i\, p + K_p}{T_i p}$ :

```python
def correcteur(Kp, Ti, Td):
    num = [Kp*Ti*Td, Kp*Ti, Kp]
    den = [Ti, 0]
    return num, den

numC, denC = correcteur(Kp, Ti, Td)
```

Le dénominateur a un coefficient constant nul (présence du terme intégrateur $\frac{1}{T_i p}$).

**II.2 — FTBO et FTBF par listes de coefficients**

### Q3

#### Solution

`multi_listes(A, B)` renvoie la liste des coefficients du produit des deux polynômes de coefficients `A` et `B` (convolution des listes) :

```python
def multi_listes(A, B):
    R = [0] * (len(A) + len(B) - 1)
    for i in range(len(A)):
        for k in range(len(B)):
            R[i + k] = R[i + k] + A[i] * B[k]
    return R
```

Trace demandée : à l'itération $(i = 1,\ k = 2)$, on ajoute $A[1] \times B[2]$ à `R[3]` (car $i + k = 3$). Le produit des numérateurs de la boucle ouverte est :

$$Q_1 = \text{multi\_listes(numC, numG)} = [K_p T_i T_d K,\ K_p T_i K,\ K_p K]$$

**Que fait `multi_listes` ?** Elle multiplie deux polynômes représentés par leurs listes de coefficients et renvoie la liste des coefficients du produit (de longueur `len(A) + len(B) - 1`).

### Q4

#### Solution

La fonction `multi` applique `multi_listes` aux numérateurs et aux dénominateurs de deux fonctions de transfert :

```python
def multi(num1, den1, num2, den2):
    num = multi_listes(num1, num2)
    den = multi_listes(den1, den2)
    return num, den
```

### Q5

#### Solution

La somme de deux polynômes s'obtient en complétant la liste la plus courte par des zéros du côté des constantes, puis en ajoutant terme à terme :

```python
def somme_listes(A, B):
    n = max(len(A), len(B))
    R = [0] * n
    for i in range(len(A)):
        R[i] = R[i] + A[i]
    for i in range(len(B)):
        R[i] = R[i] + B[i]
    return R
```

### Q6

#### Solution

FTBO = $C(p)G(p)$ et FTBF = $\frac{\mathrm{FTBO}}{1+\mathrm{FTBO}}$, donc :

```python
numBO, denBO = multi(numC, denC, numG, denG)
numBF = numBO
denBF = somme_listes(denBO, numBO)
FTBF = lti(numBF, denBF)
```

Avec les listes de Q1 et Q2 : `denBO = multi_listes([Ti, 0], [0.273, 1]) = [0.273*Ti, Ti, 0]` et

$$\text{denBF} = [\,0{,}273\,T_i + K_p T_i T_d K,\ T_i + K_p T_i K,\ K_p K\,]$$

### Q7

#### Solution

Réponse indicielle de la boucle fermée à un échelon unitaire, tracée avec `step` et `pyplot` :

```python
t = linspace(0, 10, 1000)
t, s = step(FTBF, T=t)
plt.plot(t, s)
plt.xlabel('t (s)')
plt.ylabel('s(t)')
plt.grid()
plt.show()
```

(`step(FTBF, T=t)` renvoie les instants `t` et la réponse `s` ; on peut aussi utiliser `step(FTBF)` qui choisit le vecteur temps.)

**II.3 — Temps de réponse à 5 % et dépassement**

### Q8

#### Solution

La fonction donnée parcourt `s` à l'envers ($j$ de `len(s)-1` à 0) et s'arrête au premier indice où `s[j]` et `s[j-1]` encadrent $0{,}95\,s_{\text{fin}}$ (montée) ou $1{,}05\,s_{\text{fin}}$ (descente), avec $s_{\text{fin}} = s[-1]$. Elle renvoie donc $T_5 = t[j]$, le **temps de réponse à 5 %** : le dernier instant auquel la réponse franchit la bande $[0{,}95\,s_{\text{fin}}; 1{,}05\,s_{\text{fin}}]$ ; pour tout $t' \geq T_5$, la réponse reste dans la bande à ±5 % autour de la valeur finale. Le balayage à l'envers garantit qu'on retient la dernière entrée dans la bande (cas avec dépassement au-delà de 105 %), ce qui est bien la définition du temps de réponse à 5 %. Précaution : $s_{\text{fin}}$ doit être non nul.

### Q9

#### Solution

Version robuste, qui renvoie le premier instant à partir duquel la réponse reste dans la bande à ±5 % :

```python
def Temps_reponse(s, t):
    s_fin = s[-1]
    j = len(s) - 1
    while j >= 0 and abs(s[j] - s_fin) <= 0.05 * s_fin:
        j = j - 1
    return t[j + 1]
```

On balaie depuis la fin tant que la réponse est dans la bande ; `j` s'arrête sur le dernier indice hors bande, donc $T_5 = t[j+1]$ (et `t[0]` si la réponse n'est jamais sortie de la bande, `j = -1`).

### Q10

#### Solution

Le dépassement relatif (en %) vaut $D_1 = \frac{s_{\max} - s_{\text{fin}}}{s_{\text{fin}}} \times 100$ :

```python
def depassement(s, t):
    s_fin = s[-1]
    s_max = max(s)
    D1 = 100 * (s_max - s_fin) / s_fin
    return D1
```

$D_1$ est nul si la réponse est monotone sans dépassement (on peut renvoyer `max(0, D1)` si l'on veut un dépassement positif).

## Partie III — Règles d'évaluation

Règles générales : le correcteur recherché doit être **stable**, **assez rapide** et **le plus précis possible** ; on évalue chaque correcteur par son temps de réponse à 5 % ($T_5$) et son dépassement relatif ($D_1$), combinés en un coût $k$ à minimiser, avec des seuils imposés sur $T_5$ et $D_1$. Les valeurs numériques des seuils et des poids figurent sur une formule de l'énoncé illisible dans le texte extrait : on les note symboliquement.

### Q11

#### Solution

La fonction critère prend la réponse indicielle $(t, s)$ et renvoie le couple $(T_5, D_1)$ :

```python
def critere(t, s):
    T5 = Temps_reponse(s, t)
    D1 = depassement(s, t)
    return T5, D1
```

### Q12

#### Solution

La fonction coût combine les deux grandeurs, par exemple $k = \alpha\,T_5 + \beta\,D_1$ (poids $\alpha, \beta > 0$ lus sur la figure de l'énoncé), avec une pénalité si les seuils sont dépassés :

```python
def cout(T5, D1):
    k = alpha * T5 + beta * D1
    if T5 > T_max or D1 > D_max:
        k = k + PENALITE
    return k
```

Le correcteur est d'autant meilleur que $k$ est petit.

### Q13

#### Solution

Évaluation complète d'un correcteur $(K_p, T_i, T_d)$ : on construit le correcteur, on ferme la boucle, on simule la réponse à un échelon, puis on calcule le coût :

```python
def calcul_cout_correcteur(Kp, Ti, Td):
    numC, denC = correcteur(Kp, Ti, Td)
    numBO, denBO = multi(numC, denC, numG, denG)
    numBF = numBO
    denBF = somme_listes(denBO, numBO)
    BF = lti(numBF, denBF)
    t = linspace(0, 10, 1000)
    t, s = step(BF, T=t)
    T5 = Temps_reponse(s, t)
    D1 = depassement(s, t)
    return cout(T5, D1)
```

### Q14

#### Solution

Dans la « boîte » du DR, la fonction reprend le code de Q13 en utilisant les variables externes du correcteur PID (`numC, denC` et le procédé `numG, denG` déclarés dans le programme principal) ; elle renvoie le coût $k$ du correcteur, en complexité $O(\mathrm{len}(t))$ à cause de la simulation indicielle.

### Q15

#### Solution

La tolérance $10^{-3}$ sert à comparer des flottants (éviter les tests d'égalité exacts) et de critère d'arrêt de l'algorithme génétique : on compare deux scores avec `abs(k1 - k2) < 1e-3`, et on arrête les itérations lorsque le meilleur coût n'évolue plus de plus de $10^{-3}$ entre deux générations.

## Partie IV — Bureau d'étude (algorithme génétique)

Principe (figure 7) : initialisation d'une population de chromosomes binaires ; à chaque génération, sélection des meilleurs individus, croisement et mutation, puis itération $n = n + 1$ ; arrêt après un nombre fixé de générations ou quand le critère d'arrêt ($10^{-3}$, Q15) est atteint. Chaque paramètre $(K_p, T_i, T_d)$ est codé sur 16 bits (chromosome de 32 bits = deux gènes de 16 bits, séparés par les masques $1111111111111111\,0000000000000000$ et $0000000000000000\,1111111111111111$). Les domaines des paramètres lus sur l'énoncé sont $K_p \in [0{,}01; 2{,}11]$, $T_i \in [0{,}01; 1{,}00]$, $T_d \in [0; 5{,}0]$ ; la valeur réelle est obtenue par proportionnalité : $x = \min + (\max - \min)\frac{g}{65535}$.

### Q16

#### Solution

Génération d'un chromosome de 32 bits aléatoires :

```python
def genere_chromosome():
    c = ''
    for i in range(32):
        if random() < 0.5:
            c = c + '1'
        else:
            c = c + '0'
    return c
```

### Q17

#### Solution

Génération de la population initiale de $N$ individus :

```python
def genere_population(N):
    pop = []
    for i in range(N):
        pop.append(genere_chromosome())
    return pop
```

### Q18

#### Solution

Conversion d'une liste de bits en chaîne, puis en entier (décodage du chromosome) :

```python
def liste_vers_chaine(L):
    c = ''
    for b in L:
        c = c + str(b)
    return c

v = int(c, 2)          # valeur entière du chromosome sur 32 bits
```

Extraction des deux gènes de 16 bits avec les masques de la figure :

```python
m_haut = 0b11111111111111110000000000000000
m_bas  = 0b00000000000000001111111111111111
g1 = (v & m_haut) >> 16
g2 = v & m_bas
```

### Q19

#### Solution

Programme principal : population initiale, évaluation de chaque individu, puis boucle des générations (sélection, croisement, mutation, tri) jusqu'au critère d'arrêt :

```python
pop = genere_population(N)
scores = []
for c in pop:
    v = int(c, 2)
    Kp, Ti, Td = decode(v)          # Q18 + proportionnalité dans les domaines
    scores.append(calcul_cout_correcteur(Kp, Ti, Td))

n = 0
while n < NB_GEN:
    pop = nouvelle_generation(pop, scores, p_mut)   # Q24
    scores = [calcul_cout_correcteur(*decode(int(c, 2))) for c in pop]
    n = n + 1
```

### Q20

#### Solution

Le « bureau d'étude » est l'algorithme génétique lui-même : il explore le domaine des paramètres $(K_p, T_i, T_d)$ (codés en binaire), évalue chaque individu par le coût de Q12-Q14, fait évoluer la population (croisement, mutation) et renvoie le meilleur individu, c'est-à-dire le triplet $(K_p, T_i, T_d)$ de coût minimal — le correcteur optimal proposé au bureau d'études.

### Q21

#### Solution

Croisement à deux points (figure 9 : découpage, croisement, recollage) : on coupe les deux parents aux positions $i$ et $j$, on échange les segments centraux :

```python
def croisement(c1, c2, i=5, j=12):
    e1 = c1[:i] + c2[i:j] + c1[j:]
    e2 = c2[:i] + c1[i:j] + c2[j:]
    return e1, e2
```

Vérification sur la figure 9 : avec `c1 = "10001001000011100"` et `c2 = "00101001001100100"`, on obtient `e1 = "10001001001111100"` (enfant 1) et `e2 = "00101001000000100"` (enfant 2), conformes à la figure.

### Q22

#### Solution

Lecture de la chaîne binaire comme entier, puis extraction des gènes (voir Q18) ; la commande demandée est `v = int(chaine, 2)` (la chaîne étant une suite de 32 caractères '0'/'1'). Les deux gènes de 16 bits sont ensuite convertis en valeurs réelles dans leurs domaines par proportionnalité (Q16-Q18).

### Q23

#### Solution

Mutation : on parcourt le chromosome bit à bit et on inverse chaque bit avec une petite probabilité $p$ (tirage `random()`) :

```python
def mutation(c, p):
    r = ''
    for b in c:
        if random() < p:
            if b == '0':
                r = r + '1'
            else:
                r = r + '0'
        else:
            r = r + b
    return r
```

### Q24

#### Solution

Construction de la nouvelle génération : tri des individus par coût croissant (les meilleurs en tête), puis croisement deux à deux des parents consécutifs et mutation des enfants :

```python
def nouvelle_generation(pop, scores, p_mut):
    ordre = sorted(range(len(pop)), key=lambda k: scores[k])
    new = []
    for k in range(0, len(pop) - 1, 2):
        e1, e2 = croisement(pop[ordre[k]], pop[ordre[k + 1]])
        new.append(mutation(e1, p_mut))
        new.append(mutation(e2, p_mut))
    if len(pop) % 2 == 1:
        new.append(pop[ordre[-1]])      # on conserve le meilleur individu (élitisme)
    return new
```

## Partie V — Historique des données, cas concret

Les résultats du bureau d'étude sont consignés dans une base de données : table `HISTORIQUE(N°, GENE_KP, GENE_TI, GENE_TD, SCORE, APPARITION, DISPARITION)` — pour chaque individu testé, ses trois gènes, son score (coût), le nombre de fois où il est apparu et disparu dans la population au fil des générations.

### Q25

#### Solution

Le score minimal (meilleur coût) de l'historique :

```sql
SELECT MIN(SCORE) FROM HISTORIQUE;
```

### Q26

#### Solution

Pourcentage d'individus dont le score est inférieur à la moyenne (requête avec sous-requête et agrégat) :

```sql
SELECT 100.0 * SUM(CASE WHEN SCORE < (SELECT AVG(SCORE) FROM HISTORIQUE)
                        THEN 1 ELSE 0 END) / COUNT(*) AS pourcentage
FROM HISTORIQUE;
```

### Q27

#### Solution

Individus dont l'apparition reste inférieure à 15 et la disparition supérieure à 15 (requête écrite dans l'énoncé sous la forme `15 > APPARITION AND 15 < DISPARITION`) :

```sql
SELECT * FROM HISTORIQUE
WHERE APPARITION < 15 AND DISPARITION > 15;
```

### Q28

#### Solution

Moyennes des trois gènes sur tout l'historique :

```sql
SELECT AVG(GENE_KP), AVG(GENE_TI), AVG(GENE_TD) FROM HISTORIQUE;
```

### Q29

#### Solution

Tous les systèmes (individus) étudiés par le bureau d'étude :

```sql
SELECT * FROM HISTORIQUE;
```

Le nombre de systèmes étudiés s'obtient par `SELECT COUNT(*) FROM HISTORIQUE;`.

## Bilan

- **Représentation des fonctions de transfert** : listes `num`/`den` de coefficients par puissances décroissantes de $p$, objets `scipy.signal.lti` ; le produit de deux FT se fait par convolution des listes (`multi_listes`), la somme par addition terme à terme après complétion par des zéros (`somme_listes`) ; FTBF = $\frac{\mathrm{FTBO}}{1+\mathrm{FTBO}}$.
- **Correcteur PID** : $C(p) = K_p\left(1 + \frac{1}{T_i p} + T_d p\right) = \frac{K_p T_i T_d p^2 + K_p T_i p + K_p}{T_i p}$, soit `num = [Kp*Ti*Td, Kp*Ti, Kp]`, `den = [Ti, 0]`.
- **Réponse indicielle** : `t = linspace(...)`, `t, s = step(FTBF, T=t)` ; temps de réponse à 5 % lu en balayant la réponse depuis la fin tant qu'elle reste dans la bande à ±5 % de $s_{\text{fin}}$ ; dépassement $D_1 = 100\frac{s_{\max}-s_{\text{fin}}}{s_{\text{fin}}}$ (en %).
- **Algorithme génétique** : chromosome binaire (16 bits par paramètre), `int(c, 2)` et masques pour décoder, croisement à deux points (échanger le segment central), mutation bit à bit avec `random() < p`, tri par score, élitisme ; arrêt sur un nombre de générations ou une amélioration inférieure à $10^{-3}$.
- **SQL** : agrégats `MIN`, `AVG`, `COUNT(*)`, `SUM(CASE WHEN ...)`, sous-requêtes scalaires ; la table `HISTORIQUE` stocke les gènes, le score et les apparitions/disparitions de chaque individu.
