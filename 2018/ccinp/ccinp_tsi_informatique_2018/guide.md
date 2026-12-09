# CCINP TSI — Informatique 2018 · Corrigé guidé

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

- **Partie I — Problématique** (Q1) : schéma de l'asservissement à retour unitaire (consigne $e(p)$, erreur $\varepsilon(p) = e(p) - s(p)$, correcteur PID $C(p)$, procédé $G(p)$, sortie $s(p)$), FTBO = $C(p)G(p)$ et FTBF = $\frac{\mathrm{FTBO}}{1+\mathrm{FTBO}}$ ; le procédé, du premier ordre, est $G(p) = \frac{K}{1+\tau p}$ avec $K = 1{,}13$ et $\tau = 0{,}273$ s, à déclarer sous la forme `lti(numG, denG)`.
- **Partie II — Correcteur du système** (Q2 à Q10) : le correcteur PID $C(p) = K_p\left(1 + \frac{1}{T_i p} + T_d p\right)$ ; représentation des fonctions de transfert par listes de coefficients (`num`, `den`, puissances décroissantes de $p$) ; produit de polynômes (`multi_listes`), somme de polynômes, FTBO et FTBF ; puis réponse indicielle (`step`), temps de réponse à 5 % et dépassement relatif.
- **Partie III — Règles d'évaluation** (Q11 à Q15) : le correcteur recherché doit être stable, assez rapide et le plus précis possible ; on évalue chaque correcteur par son temps de réponse à 5 % ($T_5$) et son dépassement ($D_1$), combinés en un coût $k$ à minimiser, avec des seuils imposés.
- **Partie IV — Bureau d'étude, algorithme génétique** (Q16 à Q24) : codage binaire des paramètres $(K_p, T_i, T_d)$ (16 bits par gène, chromosome de 32 bits), population initiale, sélection, croisement à deux points (figure 9), mutation, nouvelle génération et tri.
- **Partie V — Historique des données, cas concret** (Q25 à Q29) : table `HISTORIQUE(N°, GENE_KP, GENE_TI, GENE_TD, SCORE, APPARITION, DISPARITION)` et cinq requêtes SQL.

**Notions du programme mobilisées** : transformée de Laplace et fonctions de transfert (asservissement, FTBO/FTBF, pôles), `scipy.signal.lti` et `step`, listes Python (parcours, `len`, concaténation, tranches), `linspace`, `random`, flottants et tolérance de comparaison, algorithmes glouton/génétique (population, sélection, croisement, mutation, tri), modèle relationnel et SQL (`SELECT`, `WHERE`, `MIN`, `AVG`, `COUNT`, `SUM(CASE ...)`, sous-requêtes).

**Questions abordables à ne pas laisser passer** : Q1, Q2, Q3, Q6, Q7, Q9, Q10, Q21, Q25, Q28, Q29. **Questions plus techniques** : Q8 (lecture du code donné), Q13-Q14 (mise en boîte de l'évaluation), Q22-Q24 (décodage, mutation, génération), Q26-Q27 (requêtes avec agrégat et conditions). **Gestion du temps** : environ 1 h 15 pour les parties I-II, 45 min pour la partie III, 45 min pour la partie IV, 15 min pour le SQL.

**Précision sur les figures.** Plusieurs schémas et blocs de code de l'énoncé utilisent des polices de symboles non restituées par l'extraction texte (les formules y apparaissent illisibles). Là où une valeur numérique n'est pas lisible (troisième constante du schéma, seuils du coût, seuils de la requête Q27), la méthode et la réponse déductible du texte sont données, sans inventer de valeur ; la limite est signalée dans la revue.

## Partie I — Problématique

Rappel de cours : dans un asservissement à retour unitaire, l'erreur est $\varepsilon(p) = e(p) - s(p)$, la commande $u(p) = C(p)\,\varepsilon(p)$ et la sortie $s(p) = G(p)\,u(p)$ ; la fonction de transfert en boucle ouverte est $\mathrm{FTBO}(p) = C(p)G(p)$ et celle en boucle fermée $\mathrm{FTBF}(p) = \frac{\mathrm{FTBO}(p)}{1+\mathrm{FTBO}(p)}$. En python, `scipy.signal.lti(num, den)` représente la fraction rationnelle dont les coefficients sont donnés par puissances décroissantes de $p$. Le procédé est ici du premier ordre : $G(p) = \frac{K}{1+\tau p}$, avec $K = 1{,}13$ et $\tau = 0{,}273$ s.

**I.2 — Système asservi**

### Q1

> [!INDICATION]
> Relire la définition de `lti(num, den)` : `num` et `den` sont les coefficients du numérateur et du dénominateur rangés par puissances décroissantes de $p$.

> [!INDICATION]
> $G(p) = \frac{K}{1+\tau p}$ : le numérateur est le polynôme constant $K$, le dénominateur s'écrit $\tau p + 1$.

#### Solution

$G(p) = \frac{K}{1+\tau p}$ avec $K = 1{,}13$ et $\tau = 0{,}273$ s, donc :

```python
numG = [1.13]
denG = [0.273, 1]
G = lti(numG, denG)
```

`numG` contient le seul coefficient $K$ (polynôme de degré 0) et `denG = [0.273, 1]` correspond à $0{,}273\,p + 1$.

**Remarque.** Une troisième constante figure à côté du schéma de l'énoncé sans être lisible dans le texte extrait ; si le procédé comporte un retard pur $e^{-Tp}$, celui-ci n'entre pas dans la représentation `lti`, qui ne gère que les fractions rationnelles de $p$.

> [!METHODE]
> Convention à retenir : `lti([a, b], [c, d, e])` représente $\frac{a p + b}{c p^2 + d p + e}$. Toujours ranger les coefficients par puissances décroissantes.

## Partie II — Correcteur du système

Rappel de cours : les listes `num` et `den` représentent des polynômes ; le produit de deux fonctions de transfert correspond au produit des polynômes (convolution des listes de coefficients), et la somme de deux FT de même dénominateur au produit croisé. Une fonction de transfert se simule avec `t, s = step(F, T=t)` où `t = linspace(a, b, n)`.

**II.1 — Déclaration du correcteur PID**

### Q2

> [!INDICATION]
> Mettre $C(p) = K_p\left(1 + \frac{1}{T_i p} + T_d p\right)$ au même dénominateur.

> [!INDICATION]
> Le dénominateur commun est $T_i p$ ; développer le numérateur et ranger ses coefficients par puissances décroissantes de $p$.

#### Solution

$C(p) = K_p\left(1 + \frac{1}{T_i p} + T_d p\right) = \frac{K_p T_i T_d\, p^2 + K_p T_i\, p + K_p}{T_i p}$, d'où :

```python
def correcteur(Kp, Ti, Td):
    num = [Kp*Ti*Td, Kp*Ti, Kp]
    den = [Ti, 0]
    return num, den

numC, denC = correcteur(Kp, Ti, Td)
```

Le coefficient constant du dénominateur est nul à cause du terme intégrateur $\frac{1}{T_i p}$.

> [!PIEGE]
> Ne pas oublier le terme en $p^2$ au numérateur (action dérivée) ni le zéro constant au dénominateur ; `den = [Ti, 0]` et non `[Ti]`.

**II.2 — FTBO et FTBF par listes de coefficients**

### Q3

> [!INDICATION]
> Écrire la double boucle qui accumule dans `R[i+k]` le produit `A[i]*B[k]` : c'est la convolution de deux listes.

> [!INDICATION]
> Pour la trace, fixer $i = 1$ et $k = 2$ : quel indice de `R` est modifié, et par quel produit ?

#### Solution

`multi_listes(A, B)` renvoie la liste des coefficients du produit des deux polynômes de coefficients `A` et `B` :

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

**Que fait `multi_listes` ?** Elle multiplie deux polynômes représentés par leurs listes de coefficients et renvoie la liste des coefficients du produit, de longueur `len(A) + len(B) - 1`.

> [!METHODE]
> Le degré du produit est la somme des degrés : une liste de longueur $n$ représente un polynôme de degré $n-1$, d'où la longueur $n_A + n_B - 1$ du résultat.

### Q4

> [!INDICATION]
> Le produit de deux fonctions de transfert se fait composante par composante : numérateur avec numérateur, dénominateur avec dénominateur.

#### Solution

```python
def multi(num1, den1, num2, den2):
    num = multi_listes(num1, num2)
    den = multi_listes(den1, den2)
    return num, den
```

### Q5

> [!INDICATION]
> Pour additionner deux polynômes de degrés différents, compléter la liste la plus courte par des zéros à la fin (côté des constantes), puis additionner terme à terme.

#### Solution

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

> [!PIEGE]
> Compléter par des zéros à droite (coefficients des basses puissances), pas à gauche : `A = [1, 2]` et `B = [3]` représentent $p + 2$ et $3$, dont la somme est $p + 5$, soit `[1, 5]`.

### Q6

> [!INDICATION]
> FTBF = $\frac{\mathrm{FTBO}}{1+\mathrm{FTBO}}$ : le numérateur de la FTBF est celui de la FTBO ; le dénominateur est la somme du dénominateur et du numérateur de la FTBO.

> [!INDICATION]
> Assembler Q4 (produit $C \times G$) et Q5 (somme) puis créer l'objet `lti`.

#### Solution

```python
numBO, denBO = multi(numC, denC, numG, denG)
numBF = numBO
denBF = somme_listes(denBO, numBO)
FTBF = lti(numBF, denBF)
```

Avec les listes de Q1 et Q2 : `denBO = multi_listes([Ti, 0], [0.273, 1]) = [0.273*Ti, Ti, 0]` et

$$\text{denBF} = [\,0{,}273\,T_i + K_p T_i T_d K,\ T_i + K_p T_i K,\ K_p K\,]$$

### Q7

> [!INDICATION]
> Une réponse indicielle se trace avec `step` : préciser le vecteur temps `t = linspace(...)` puis `plt.plot(t, s)`.

#### Solution

```python
t = linspace(0, 10, 1000)
t, s = step(FTBF, T=t)
plt.plot(t, s)
plt.xlabel('t (s)')
plt.ylabel('s(t)')
plt.grid()
plt.show()
```

`step(FTBF, T=t)` renvoie les instants `t` et la réponse `s` à un échelon unitaire d'amplitude 1.

**II.3 — Temps de réponse à 5 % et dépassement**

### Q8

> [!INDICATION]
> Lire la boucle : elle part de la fin de `s` et remonte ; que vaut `j` à chaque itération, et quand s'arrête-t-elle ?

> [!INDICATION]
> Les conditions testent les franchissements de $0{,}95\,s_{\text{fin}}$ (montée) et de $1{,}05\,s_{\text{fin}}$ (descente) : à quoi correspond l'instant renvoyé ?

#### Solution

La fonction donnée parcourt `s` à l'envers et s'arrête au premier indice $j$ (en partant de la fin) où `s[j]` et `s[j-1]` encadrent $0{,}95\,s_{\text{fin}}$ (montée) ou $1{,}05\,s_{\text{fin}}$ (descente), avec $s_{\text{fin}} = s[-1]$. Elle renvoie $T_5 = t[j]$ : le **temps de réponse à 5 %**, c'est-à-dire le dernier instant auquel la réponse franchit la bande $[0{,}95\,s_{\text{fin}}; 1{,}05\,s_{\text{fin}}]$ ; pour tout $t' \geq T_5$, la réponse reste dans la bande à ±5 % de la valeur finale. Le balayage à l'envers retient bien la dernière entrée dans la bande (utile quand il y a dépassement au-delà de 105 %). Précaution d'emploi : $s_{\text{fin}} = s[-1]$ doit être non nul.

> [!METHODE]
> Temps de réponse à 5 % = premier instant à partir duquel la réponse ne sort plus de la bande à ±5 % autour de la valeur finale. Le balayage depuis la fin « remonte » jusqu'à la dernière sortie de bande.

### Q9

> [!INDICATION]
> Écrire soi-même la fonction : on veut le premier instant à partir duquel toute la suite reste dans la bande.

> [!INDICATION]
> Balayer depuis la fin tant que `abs(s[j] - s_fin) <= 0.05*s_fin`, puis renvoyer `t[j+1]`.

#### Solution

```python
def Temps_reponse(s, t):
    s_fin = s[-1]
    j = len(s) - 1
    while j >= 0 and abs(s[j] - s_fin) <= 0.05 * s_fin:
        j = j - 1
    return t[j + 1]
```

On balaie depuis la fin tant que la réponse est dans la bande ; `j` s'arrête sur le dernier indice hors bande, donc $T_5 = t[j+1]$ (et `t[0]` si la réponse n'est jamais sortie de la bande, `j = -1`). C'est la définition usuelle du temps de réponse à 5 %.

> [!PIEGE]
> Ne pas confondre : le premier indice hors bande en partant du début ne convient pas (la réponse peut y entrer, sortir, renter). C'est le dernier indice hors bande qui donne le bon $T_5$.

### Q10

> [!INDICATION]
> Le dépassement relatif se calcule à partir du maximum de la réponse et de la valeur finale.

#### Solution

$D_1 = 100\,\frac{s_{\max} - s_{\text{fin}}}{s_{\text{fin}}}$ (en %) :

```python
def depassement(s, t):
    s_fin = s[-1]
    s_max = max(s)
    D1 = 100 * (s_max - s_fin) / s_fin
    return D1
```

`max` est importé de `numpy` ; `D1` est nul (voire négatif) si la réponse est monotone sans dépassement — on peut renvoyer `max(0, D1)` si l'on ne veut retenir que les dépassements positifs.

## Partie III — Règles d'évaluation

Rappel de cours : un asservissement se juge sur trois qualités — **stabilité** (réponse qui converge), **rapidité** (temps de réponse à 5 %, noté $T_5$) et **précision** (dépassement relatif $D_1$ le plus faible possible, erreur statique nulle grâce à l'action intégratrice du PID). On agrège $T_5$ et $D_1$ en un **coût** $k$ à minimiser, avec des seuils à ne pas dépasser.

### Q11

> [!INDICATION]
> Le critère s'appuie sur les deux fonctions de la partie II.3 : réutiliser `Temps_reponse` et `depassement`.

#### Solution

```python
def critere(t, s):
    T5 = Temps_reponse(s, t)
    D1 = depassement(s, t)
    return T5, D1
```

### Q12

> [!INDICATION]
> Le coût est une combinaison pondérée de $T_5$ et $D_1$, plus une pénalité si l'un des deux dépasse son seuil.

#### Solution

```python
def cout(T5, D1):
    k = alpha * T5 + beta * D1
    if T5 > T_max or D1 > D_max:
        k = k + PENALITE
    return k
```

Les poids $\alpha, \beta$ et les seuils $T_{\max}, D_{\max}$ sont lus sur la formule de l'énoncé (illisible dans le texte extrait) : on les note symboliquement. Le correcteur est d'autant meilleur que $k$ est petit.

### Q13

> [!INDICATION]
> Chaîner les fonctions déjà écrites : `correcteur` → `multi` → `somme_listes` → `lti` → `step` → `Temps_reponse`/`depassement` → `cout`.

#### Solution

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

> [!INDICATION]
> La « boîte » du DR reprend le corps de Q13 en s'appuyant sur les variables externes (`numG, denG`, et les fonctions déclarées) ; penser à la complexité.

#### Solution

La fonction complétée dans le cadre du DR est celle de Q13, avec `numG, denG` et les fonctions `correcteur`, `multi`, `somme_listes`, `step`, `Temps_reponse`, `depassement`, `cout` définies dans le programme principal. Complexité : $O(\mathrm{len}(t))$ à cause de la simulation indicielle (le balayage de `Temps_reponse` est linéaire).

### Q15

> [!INDICATION]
> À quoi sert une tolérance de $10^{-3}$ quand on manipule des flottants, et dans un algorithme itératif ?

#### Solution

La tolérance $10^{-3}$ sert (1) à comparer des flottants sans test d'égalité exact : `abs(k1 - k2) < 1e-3` ; (2) de critère d'arrêt de l'algorithme génétique : on stoppe les itérations lorsque le meilleur coût n'évolue plus de plus de $10^{-3}$ entre deux générations.

## Partie IV — Bureau d'étude (algorithme génétique)

Rappel de cours : un algorithme génétique fait évoluer une **population** d'**individus** (ici des chromosomes binaires) ; à chaque génération, on **sélectionne** les meilleurs (selon un coût), on les fait **croiser** (échange de segments) et on **mute** certains bits au hasard, puis on itère jusqu'à un critère d'arrêt. Ici chaque individu code les trois paramètres $(K_p, T_i, T_d)$ sur 16 bits chacun (chromosome de 32 bits) ; les masques $1111111111111111\,0000000000000000$ et $0000000000000000\,1111111111111111$ séparent les deux gènes. Les domaines lus sur l'énoncé sont $K_p \in [0{,}01; 2{,}11]$, $T_i \in [0{,}01; 1{,}00]$, $T_d \in [0; 5{,}0]$ ; la valeur réelle d'un gène $g$ est $x = \min + (\max - \min)\frac{g}{65535}$.

### Q16

> [!INDICATION]
> `random()` renvoie un flottant de $[0, 1[$ ; tirer un bit au hasard avec un test à 0,5 et constituer une chaîne de 32 caractères.

#### Solution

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

> [!INDICATION]
> La population initiale est une liste de `N` chromosomes, chacun tiré indépendamment.

#### Solution

```python
def genere_population(N):
    pop = []
    for i in range(N):
        pop.append(genere_chromosome())
    return pop
```

### Q18

> [!INDICATION]
> Pour passer d'une liste de bits à une chaîne, concaténer ; pour passer d'une chaîne binaire à un entier, utiliser `int(c, 2)`.

> [!INDICATION]
> Les deux gènes de 16 bits s'extraient avec un `&` et un décalage (masques de la figure).

#### Solution

```python
def liste_vers_chaine(L):
    c = ''
    for b in L:
        c = c + str(b)
    return c

v = int(c, 2)          # entier sur 32 bits
m_haut = 0b11111111111111110000000000000000
m_bas  = 0b00000000000000001111111111111111
g1 = (v & m_haut) >> 16
g2 = v & m_bas
```

### Q19

> [!INDICATION]
> Structure du programme principal : population initiale, évaluation de chaque individu, puis boucle des générations jusqu'au critère d'arrêt (nombre de générations ou amélioration < 1e-3).

#### Solution

```python
pop = genere_population(N)
scores = []
for c in pop:
    Kp, Ti, Td = decode(int(c, 2))    # Q18 + proportionnalité dans les domaines
    scores.append(calcul_cout_correcteur(Kp, Ti, Td))

n = 0
while n < NB_GEN:
    pop = nouvelle_generation(pop, scores, p_mut)   # Q24
    scores = [calcul_cout_correcteur(*decode(int(c, 2))) for c in pop]
    n = n + 1
```

### Q20

> [!INDICATION]
> Relire la définition du « bureau d'étude » dans l'énoncé : qui explore le domaine des paramètres et que renvoie-t-il ?

#### Solution

Le « bureau d'étude » est l'algorithme génétique : il explore le domaine des paramètres $(K_p, T_i, T_d)$ codés en binaire, évalue chaque individu par le coût de Q12-Q14, fait évoluer la population (croisement, mutation, tri) et renvoie le meilleur individu, c'est-à-dire le triplet $(K_p, T_i, T_d)$ de coût minimal — le correcteur optimal proposé.

### Q21

> [!INDICATION]
> Figure 9 : découpage des parents en trois morceaux, échange du morceau central, recollage. Où sont les deux points de coupe dans l'exemple ?

> [!INDICATION]
> Avec des chaînes, les tranches `c[:i]`, `c[i:j]`, `c[j:]` réalisent le découpage ; vérifier sur l'exemple de la figure.

#### Solution

Croisement à deux points aux positions $i = 5$ et $j = 12$ (exemple de la figure 9) :

```python
def croisement(c1, c2, i=5, j=12):
    e1 = c1[:i] + c2[i:j] + c1[j:]
    e2 = c2[:i] + c1[i:j] + c2[j:]
    return e1, e2
```

Vérification sur la figure 9 : `c1 = "10001001000011100"`, `c2 = "00101001001100100"` donnent `e1 = "10001001001111100"` (enfant 1) et `e2 = "00101001000000100"` (enfant 2), exactement les valeurs de la figure.

> [!METHODE]
> Un croisement à deux points échange le segment central : enfant 1 = début de P1 + milieu de P2 + fin de P1. Les tranches python rendent l'opération directe.

### Q22

> [!INDICATION]
> La chaîne de 32 bits se lit comme un entier en base 2 ; les deux gènes de 16 bits se retrouvent par masque et décalage (Q18).

#### Solution

La commande est `v = int(chaine, 2)` ; puis `g1 = (v & m_haut) >> 16` et `g2 = v & m_bas` (masques de Q18), et enfin la conversion en valeur réelle par proportionnalité dans le domaine de chaque paramètre : $x = \min + (\max - \min)\frac{g}{65535}$.

### Q23

> [!INDICATION]
> Mutation = inverser chaque bit avec une petite probabilité $p$ ; tirer `random()` pour chaque bit.

#### Solution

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

> [!INDICATION]
> Nouvelle génération = trier les individus par coût croissant, croiser deux à deux les parents consécutifs, mutter les enfants ; conserver éventuellement le meilleur (élitisme).

#### Solution

```python
def nouvelle_generation(pop, scores, p_mut):
    ordre = sorted(range(len(pop)), key=lambda k: scores[k])
    new = []
    for k in range(0, len(pop) - 1, 2):
        e1, e2 = croisement(pop[ordre[k]], pop[ordre[k + 1]])
        new.append(mutation(e1, p_mut))
        new.append(mutation(e2, p_mut))
    if len(pop) % 2 == 1:
        new.append(pop[ordre[-1]])
    return new
```

> [!PIEGE]
> Ne pas perdre le meilleur individu entre deux générations (élitisme) : on recopie `pop[ordre[0]]` ou le dernier élément si la population est de taille impaire.

## Partie V — Historique des données, cas concret

Rappel de cours : dans le modèle relationnel, une table possède des attributs typés ; on interroge par `SELECT ... FROM ... WHERE ...`, avec les agrégats `MIN`, `MAX`, `AVG`, `SUM`, `COUNT(*)`, la condition `CASE WHEN ... THEN ... ELSE ... END`, et les sous-requêtes scalaires `IN (SELECT ...)` ou comparées à `(SELECT AVG(...) FROM ...)`. Ici les résultats du bureau d'étude sont consignés dans la table `HISTORIQUE(N°, GENE_KP, GENE_TI, GENE_TD, SCORE, APPARITION, DISPARITION)` : pour chaque individu testé, ses trois gènes, son score (coût), et le nombre de ses apparitions et disparitions au fil des générations.

### Q25

> [!INDICATION]
> On cherche la valeur minimale d'un attribut : penser à l'agrégat `MIN`.

#### Solution

```sql
SELECT MIN(SCORE) FROM HISTORIQUE;
```

Renvoie le meilleur (plus petit) coût atteint par le bureau d'étude.

### Q26

> [!INDICATION]
> Un pourcentage se calcule avec un `COUNT` ou un `SUM(CASE ...)` rapporté au nombre total de lignes ; la moyenne se fait avec `AVG` en sous-requête.

#### Solution

Pourcentage d'individus dont le score est inférieur à la moyenne :

```sql
SELECT 100.0 * SUM(CASE WHEN SCORE < (SELECT AVG(SCORE) FROM HISTORIQUE)
                        THEN 1 ELSE 0 END) / COUNT(*) AS pourcentage
FROM HISTORIQUE;
```

### Q27

> [!INDICATION]
> L'énoncé donne la forme de la requête : `SELECT * FROM HISTORIQUE` avec une condition sur `APPARITION` et `DISPARITION` (comparaisons à 15).

#### Solution

Individus apparus moins de 15 fois et disparus plus de 15 fois (forme de l'énoncé : `15 > APPARITION AND 15 < DISPARITION`) :

```sql
SELECT * FROM HISTORIQUE
WHERE APPARITION < 15 AND DISPARITION > 15;
```

### Q28

> [!INDICATION]
> On demande la moyenne des trois gènes : un `AVG` par attribut, sur toute la table.

#### Solution

```sql
SELECT AVG(GENE_KP), AVG(GENE_TI), AVG(GENE_TD) FROM HISTORIQUE;
```

### Q29

> [!INDICATION]
> « Tous les systèmes du bureau d'étude » = toutes les lignes de la table ; le nombre se compte avec `COUNT(*)`.

#### Solution

```sql
SELECT * FROM HISTORIQUE;
```

et, pour le nombre de systèmes étudiés : `SELECT COUNT(*) FROM HISTORIQUE;`.

## Bilan

- **Fonctions de transfert en listes** : `lti(num, den)` avec coefficients par puissances décroissantes de $p$ ; produit de FT par convolution des listes (`multi_listes`), somme par addition après complétion de zéros (`somme_listes`) ; FTBF = $\frac{\mathrm{FTBO}}{1+\mathrm{FTBO}}$.
- **Correcteur PID** : $C(p) = K_p\left(1 + \frac{1}{T_i p} + T_d p\right)$, soit `num = [Kp*Ti*Td, Kp*Ti, Kp]`, `den = [Ti, 0]` ; l'action intégratrice annule l'erreur statique.
- **Réponse indicielle** : `t = linspace(...)`, `t, s = step(FTBF, T=t)` ; $T_5$ = premier instant à partir duquel la réponse reste dans la bande à ±5 % de $s_{\text{fin}}$ (balayage depuis la fin) ; $D_1 = 100\frac{s_{\max}-s_{\text{fin}}}{s_{\text{fin}}}$ en %.
- **Évaluation** : coût $k = \alpha T_5 + \beta D_1$ (+ pénalité si seuils dépassés), calculé en chaînant correcteur → boucle fermée → simulation → $T_5$, $D_1$ ; comparaison de flottants avec une tolérance de $10^{-3}$.
- **Algorithme génétique** : chromosome de 32 bits = deux gènes de 16 bits (`int(c, 2)`, masques, décalage), conversion par proportionnalité dans les domaines ; croisement à deux points par tranches `c[:i] + c[i:j] + c[j:]` ; mutation bit à bit (`random() < p`) ; tri par score et élitisme ; arrêt sur nombre de générations ou amélioration < $10^{-3}$.
- **SQL** : `MIN`, `AVG`, `COUNT(*)`, `SUM(CASE WHEN ...)`, sous-requêtes scalaires ; la table `HISTORIQUE` mémorise gènes, score, apparitions et disparitions de chaque individu testé.
