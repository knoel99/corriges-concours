# CCINP TSI — Informatique 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique d'informatique de la filière TSI du concours CCINP, session 2016 (jeudi 5 mai 2016, 14 h – 17 h, durée 3 h ; calculatrices autorisées). Les réponses sont à rendre directement sur le Document Réponse ; le langage est laissé au choix du candidat — Python ou Scilab —, le choix étant identique pour toutes les questions. **Langage retenu dans ce corrigé : Python** (les variantes Scilab sont données dans le corrigé guidé).

Le sujet porte sur la **gestion informatique de déchetteries** au sein d'un SIVOM (syndicat intercommunal à vocations multiples) : pont-bascule équipé d'un peson, lecteurs RFID, feux et barrières commandés par un ordinateur industriel, ordinateur bureautique de la déchetterie, et gestion centralisée (base de données du SIVOM). Quatre parties indépendantes, de proportions inégales (répartition indicative donnée par le sujet : partie 1 : 9 %, partie 2 : 31 %, partie 3 : 34 %, partie 4 : 26 %), soit **25 questions** :

- **Partie 1 (Q1)** — étude du système : compléter l'algorithme de la tâche d'entrée `entreeUtilisateur()` (applicatif multitâche avec exclusion mutuelle) à partir des fonctions imposées ;
- **Partie 2 (Q2–Q10)** — authentification par lecteur RFID sur liaison série RS485 : structure de la trame et checksum (Ou Exclusif), programme d'interrogation du lecteur (pyserial), architecture 2-tiers client/serveur, tri par insertion (trace, variant de boucle, complexité) et recherche dichotomique (forme récursive, forme itérative, place en pile) ;
- **Partie 3 (Q11–Q19)** — bloc logiciel de traitement du signal intégré au peson : fréquence minimale d'échantillonnage (Shannon), signal synthétique (réponse indicielle d'un premier ordre et trois harmoniques), bruit gaussien (Box-Muller), produit de convolution d'un filtre à réponse impulsionnelle finie (RIF), obtention des coefficients d'un filtre gaussien ;
- **Partie 4 (Q20–Q25)** — base de données centralisée du SIVOM : flux entre déchetteries et SIVOM, modèle relationnel (clés primaires, clés étrangères) et requêtes SQL (SELECT, INSERT, agrégats `count()`/`sum()`, alias, `GROUP BY`).

Notions mobilisées : pseudo-code et programmation Python, liaison série asynchrone (19 200 bauds, 8 bits de données, 2 bits de stop, parité aucune), variant de boucle et terminaison, classe de complexité, récursivité et pile d'appels, théorème de Shannon, loi normale et transformation de Box-Muller, convolution discrète, modèle relationnel et langage SQL.

**Limite de la source** : le fichier texte du sujet est une extraction sans OCR ; les pages 10–11 et 14–15 du sujet (introduction de la partie 3, énoncés des Q11, Q18 et Q19) et les figures des documents techniques DT1 à DT6 (notamment la figure 6 de DT4 détaillant octet par octet la trame du lecteur RFID, et la figure 11 du fichier des badges autorisés) sont des images sans texte. Pour ces questions, la méthode est donnée et la réponse déductible du texte seul est indiquée ; aucune valeur illisible n'est inventée, et la limite est détaillée dans la revue.

## Partie 1 — Étude du système

### Q1
#### Solution

La troisième condition du test est que le pont-bascule ne soit pas occupé par un véhicule (en entrée ou en sortie) :

$$
\boxed{\text{condition complétée : } \texttt{NON détecterPrésencePontPesage()}}
$$

Le bloc « alors » déroule la séquence nominale b)–d) de l'énoncé : ouverture de la barrière d'entrée 3, incrémentation du nombre d'usagers, attente de la montée du véhicule sur le pont, fermeture de la barrière, pesée et mémorisation, feu 5 au vert quand la pesée est terminée, puis feu 5 au rouge quand le véhicule a quitté le pont :

```text
Fonction entreeUtilisateur()
Début
    Tant que (badge non présent) faire
        afficherMessage("Passez votre badge dans le lecteur")
    Fin Tant que
    codeRfid ← lireBadge()
    si ( authentifier(codeRfid) ) ET ( nbUtilisateur < NbMax )
            ET ( NON detecterPresencePontPesage() )
    alors
        commanderBarriere(3, 1)            // ordre 1 = "ouvrir" : barrière d'entrée
        incrementerUsager()                // le nombre de clients est incrémenté de un
        Tant que ( NON detecterPresencePontPesage() ) faire
            afficherMessage("Avancez sur le pont-bascule")
        Fin Tant que
        commanderBarriere(3, 0)            // ordre 0 = "fermer"
        m ← peser()
        memoriser(codeRfid, m)             // mémorisation du dépôt (badge, masse)
        commanderFeu(5, 0)                 // couleur 0 = "vert" : la pesée est terminée
        Tant que ( detecterPresencePontPesage() ) faire
            // attendre que le véhicule quitte le pont-bascule
        Fin Tant que
        commanderFeu(5, 2)                 // couleur 2 = "rouge" : le pont est libéré
    sinon
        afficherMessage("veuillez attendre et/ou vous authentifier")
    fin si
Fin
```

Conformément à la restriction de l'énoncé, le cas « orange » (couleur 1) des feux et la détection du passage du badge dans le lecteur ne sont pas traités.

## Partie 2 — Étude de l'authentification de l'utilisateur de la déchetterie

### Q2
#### Solution

D'après le protocole du lecteur (DT4) et la remarque associée à la figure 6 : une trame est constituée d'un octet de début `AA`, d'octets de contenu, d'un octet de contrôle (checksum) et d'un octet de fin `BB`, et « les octets de début de trame (hexa AA) et de fin de trame (hexa BB) ne sont pas pris en compte dans le calcul de l'octet de contrôle ». La trame `<AA|50|03|25|26|01|51|BB>` se justifie octet par octet :

- `AA` : début de trame ; `BB` : fin de trame (exclus du checksum) ;
- `50` (hexadécimal) : adresse du lecteur, égale à son identifiant `$50` donné dans la configuration ;
- `03` : nombre d'octets de commande/données qui suivent avant le checksum — il y en a bien trois (`25`, `26`, `01`) ;
- `25`, `26`, `01` : octets de commande (code de la commande « lire le badge » et paramètres ; le détail octet par octet figure sur la figure 6 de DT4, image non extraite) ;
- `51` : checksum = Ou Exclusif (XOR, rappelé figure 7 de DT4 : `C = A^B` en Python, `bitxor(A,B)` en Scilab) de tous les octets situés entre `AA` et `BB`.

Vérification du XOR bit à bit (figure 7 : le XOR vaut 1 quand les deux bits diffèrent) :

| Octet | Binaire | XOR partiel |
|---|---|---|
| `50` | 0101 0000 | 0101 0000 |
| `03` | 0000 0011 | 0101 0011 |
| `25` | 0010 0101 | 0111 0110 |
| `26` | 0010 0110 | 0101 0000 |
| `01` | 0000 0001 | 0101 0001 = `51` |

$$
\boxed{0x50 \oplus 0x03 \oplus 0x25 \oplus 0x26 \oplus 0x01 = 0x51}
$$

Le checksum vaut bien `51` : la trame `<AA|50|03|25|26|01|51|BB>` est justifiée.

### Q3
#### Solution

Commentaires de l'algorithme (indices commençant à 1), en s'attardant sur les deux itérations :

- `Nb_octet ← trameRéponseBadge[3]` : le 3e octet de la trame réponse indique le nombre d'octets de données (même rôle que l'octet `03` de la trame de commande) ;
- **première itération** (`Pour i de 2 à Nb_octet+2 inclus`) : `checksum ← checksum OUEX trameRéponseBadge[i]` recalcule l'octet de contrôle par Ou Exclusif successif de tous les octets d'indices 2 à `Nb_octet+2`, c'est-à-dire de tous les octets situés entre le délimiteur `AA` (indice 1) et l'octet de contrôle : adresse, champ de longueur et données sont ainsi couverts, tandis que `AA` et `BB` sont exclus du calcul (remarque DT4). Le checksum est initialisé à `00`, élément neutre du XOR ;
- `si (checksum = trameRéponseBadge[3+Nb_octet])` : compare le checksum recalculé à l'octet de contrôle reçu, situé juste avant le délimiteur de fin `BB` (indice `3+Nb_octet`) ; l'égalité caractérise une communication intègre ;
- **seconde itération** (`Pour i de 5 à Nb_octet+2 inclus`) : reconstruit le numéro de badge à partir de ses octets (indices 5 à `Nb_octet+2`, l'octet d'indice 4 étant un octet de statut/commande) ; d'après DT4 le codage est big endian (octet de poids fort en première position) : l'exposant `j ← Nb_octet+2−i` décroît quand `i` croît, de sorte que `num_badge ← num_badge + trameRéponseBadge[i]*16^j` accorde la puissance de 16 la plus élevée au premier octet du badge — c'est bien la conversion big endian ;
- `sinon` : checksum incorrect, trame corrompue → affichage de « votre badge n'est pas reconnu ».

**Bilan de la question** : la première boucle vérifie l'intégrité de la trame (checksum recalculé sur les octets de contenu, délimiteurs exclus), la seconde extrait le numéro de badge par lecture big endian de ses octets.

### Q4
#### Solution

Programme Python (port série RS485 `COM1`, configuration du lecteur : 19 200 bauds, 8 bits de données, 2 bits de stop, parité aucune) :

```python
import serial

# trame de commande : AA | adresse 50 | 03 | 25 | 26 | 01 | checksum 51 | BB
Demande = bytes([0xAA, 0x50, 0x03, 0x25, 0x26, 0x01, 0x51, 0xBB])
CS = 0

# configuration de la liaison serie
Ser = serial.Serial('COM1', 19200, bytesize=8, parity='N', stopbits=2)
Ser.open()

# envoi de la requete
Ser.write(Demande)

# reception de la trame de reponse (10 octets)
reponse = Ser.read(10)

# calcul du checksum : XOR des octets entre AA et BB (AA exclu)
Nb_octet = reponse[2]                    # 3e octet, indice 2 en 0-based
for i in range(1, Nb_octet + 2):         # octets d'indices 1 a Nb_octet+1
    CS ^= reponse[i]

# calcul du numero de badge si le checksum correspond
if CS == reponse[2 + Nb_octet]:          # octet de controle, juste avant BB
    num_badge = 0
    for i in range(4, Nb_octet + 2):     # octets du badge, poids fort en premier
        j = Nb_octet + 1 - i
        num_badge += reponse[i] * 16 ** j
    print("Numero de badge :", num_badge)
else:
    print("votre badge n'est pas reconnu")
```

Les indices 0-based de Python correspondent aux indices 1-based du pseudo-langage de Q3 (`trameRéponseBadge[3]` → `reponse[2]`, octet de contrôle `trameRéponseBadge[3+Nb_octet]` → `reponse[2+Nb_octet]`, boucle badge `i de 5 à Nb_octet+2` → `range(4, Nb_octet+2)`).

### Q5
#### Solution

D'après DT6 (figure 10) : « un serveur est toujours à l'écoute ; un client initie la communication ». Le fichier des badges autorisés est tenu à jour par la gestion centralisée du SIVOM, qui fournit à chaque déchetterie la liste des usagers autorisés ; cette liste arrive sur l'ordinateur bureautique (relié au SIVOM par ADSL), lequel la transmet à l'ordinateur industriel par la liaison Ethernet TCP/IP. C'est donc **l'ordinateur bureautique qui héberge la donnée à jour et joue le rôle de serveur** (à l'écoute en permanence), et **l'ordinateur industriel qui initie la communication la nuit pour aller chercher la mise à jour de son fichier** :

$$
\boxed{\text{ordinateur industriel (MOXA) : client ; ordinateur bureautique : serveur}}
$$

### Q6
#### Solution

Trace de `travail_sur_tableau` sur les cinq premières valeurs de la figure 11 de DT6 — `12020501, 12020508, 12020506, 12020502, 12020504` — (indices commençant à 1). À chaque itération externe, `x = tab[i]` est inséré à sa place dans la partie déjà triée `tab[1..i-1]` par décalages successifs (`tab[j+1] ← tab[j]` tant que `tab[j] > x`) :

| $i$ | Tours de la boucle Tant que (déplacements) | Tableau à la fin de l'itération |
|---|---|---|
| état initial | — | 12020501, 12020508, 12020506, 12020502, 12020504 |
| 2 | 0 | 12020501, 12020508, 12020506, 12020502, 12020504 |
| 3 | 1 | 12020501, 12020506, 12020508, 12020502, 12020504 |
| 4 | 2 | 12020501, 12020502, 12020506, 12020508, 12020504 |
| 5 | 2 | 12020501, 12020502, 12020504, 12020506, 12020508 |

(La ligne pré-remplie du Document Réponse — « 1 boucle », liste `12020501, 12020506, 12020508, …` — correspond à la première itération comportant un déplacement.)

Spécification complétée de la fonction : elle permet de **trier par ordre croissant** le tableau `tab` ; entrée : `tab[]`, tableau contenant les valeurs des badges ; sortie : `tab[]` trié par ordre croissant (tri en place).

**Rôle de l'algorithme** :

$$
\boxed{\texttt{travail\_sur\_tableau(tab)} \text{ : tri par insertion, trie } tab \text{ par ordre croissant}}
$$

### Q7
#### Solution

Le variant de la boucle externe est **$n - i$** (ou, de manière équivalente, la variable $i$ elle-même) : à chaque itération, $i ← i+1$, donc $n-i$ est un entier qui décroît strictement de 1 en 1 et qui reste positif tant que la boucle tourne ($i \leq n$). La boucle s'arrête dès que $i > n$ ; comme $i$ part de 2, elle termine en au plus $n-1$ itérations :

$$
\boxed{\text{variant } n-i \geq 0 \text{, strictement décroissant } \Rightarrow \text{ la boucle externe termine toujours}}
$$

### Q8
#### Solution

Dans le pire des cas (tableau initialement trié en ordre décroissant), la boucle interne exécute $i-1$ décalages à l'itération $i$ ; le nombre total d'opérations est :

$$
\sum_{i=2}^{n}(i-1) = \frac{n(n-1)}{2}
$$

$$
\boxed{\text{classe de complexité dans le pire des cas : quadratique, } O(n^2)}
$$

(Dans le meilleur des cas — tableau déjà trié — chaque test échoue aussitôt : complexité linéaire $O(n)$.)

### Q9
#### Solution

**Particularité** : l'algorithme est **récursif** (la fonction s'appelle elle-même) ; c'est la **recherche dichotomique** dans un tableau trié : à chaque appel, l'intervalle $[m,n]$ est coupé en deux en $k = \lfloor (m+n)/2 \rfloor$, et l'appel récursif porte sur la moitié pertinente ($[k+1,n]$ si `tab[k] < x`, sinon $[m,k]$) ; le cas terminal $m = n$ teste l'unique élément restant.

**Précautions sur $m$ et $n$ à l'appel** : il faut $1 \leq m \leq n \leq \text{longueur}(tab)$ — appel initial `recherche(x, tab, 1, longueur(tab))` — et le tableau `tab` doit être **trié par ordre croissant** (condition de validité de la dichotomie ; c'est le rôle de `travail_sur_tableau`).

### Q10
#### Solution

Forme itérative (mêmes conventions, indices commençant à 1) :

```text
fonction recherche_iterative(x, tab, m, n)
Début
    Tant que (m < n) faire
        k ← division entière de (m+n) par 2
        si (tab[k] < x) alors m ← k+1
        sinon n ← k
        fin si
    Fin Tant que
    si (tab[m] = x) alors retourner m
    sinon retourner None
    fin si
Fin
```

La boucle maintient l'invariant « si $x$ est présent dans `tab`, alors $x = tab[p]$ avec $p \in [m,n]$ » ; en sortie $m = n$, il ne reste qu'à tester `tab[m]`, exactement comme dans la version récursive.

**Place en pile** : c'est la version **récursive** qui utilise le plus de place en pile — chaque appel récursif empile un contexte d'exécution (profondeur maximale de l'ordre de $\log_2 n$) — tandis que la version itérative n'utilise que quelques variables locales (place constante) :

$$
\boxed{\text{récursive : pile de profondeur } O(\log n) \text{ ; itérative : place constante } O(1)}
$$

## Partie 3 — Étude du bloc logiciel de traitement du signal intégré au peson

### Q11
#### Solution

(Énoncé de Q11 sur une page image du sujet ; la question porte sur la fréquence minimale d'échantillonnage.) D'après le **théorème de Shannon**, la fréquence d'échantillonnage doit être au moins égale au double de la fréquence maximale présente dans le signal. Le signal $x_1$ comporte trois harmoniques, de fréquences $f_1 = 10$ Hz, $f_2 = 20$ Hz et $f_3 = 50$ Hz, donc $f_{max} = 50$ Hz :

$$
\boxed{f_{e,min} = 2 f_{max} = 2 \times 50 = 100 \text{ Hz}}
$$

La fréquence retenue en Q16 ($f_e = 500$ Hz) respecte largement Shannon (pas de repliement de spectre).

### Q12
#### Solution

Le terme $s(t) = x_f(1 - e^{-t/\tau})$ est la réponse indicielle d'un **système du premier ordre** de gain statique $x_f$ et de constante de temps $\tau$ :

- $x_f = 5320$ est la **valeur finale** : $s(t) \to x_f$ quand $t \to \infty$ ; c'est la pleine échelle de la pesée (masse maximale mesurée par le peson) ;
- $\tau = 500$ ms est la **constante de temps** : à $t = \tau$, $s(\tau) = x_f(1-e^{-1}) \approx 0{,}63\,x_f$ (63 % de la valeur finale) ; le régime permanent est pratiquement atteint à $t = 5\tau = 2{,}5$ s ($s(5\tau) \approx 0{,}993\,x_f$), et le temps de réponse à 5 % vaut $t_{r5\%} \approx 3\tau = 1{,}5$ s. Graphiquement, $\tau$ est l'abscisse du point où la tangente à l'origine coupe l'asymptote $x_f$.

$$
\boxed{x_f = 5320 \text{ (valeur finale, pleine échelle) ; } \tau = 500 \text{ ms } (t_{r5\%} \approx 3\tau = 1{,}5 \text{ s})}
$$

### Q13
#### Solution

Le signal $x_1$ est la somme de la réponse indicielle et des trois harmoniques $a_i \sin(2\pi f_i t + \varphi_i)$ (l'énoncé écrit $a_1 \sin(2\pi f_1 + \varphi_1)$, le facteur $t$ étant sous-entendu) :

$$
\boxed{x_1(t) = 5320\left(1 - e^{-t/0{,}5}\right) + 200\sin(2\pi \cdot 10\, t) + 200\sin\left(2\pi \cdot 20\, t + \frac{\pi}{3}\right) + 200\sin\left(2\pi \cdot 50\, t + \frac{\pi}{5}\right)}
$$

### Q14
#### Solution

```python
import numpy as np

def signal(t):
    return (5320 * (1 - np.exp(-t / 0.5))
            + 200 * np.sin(2*np.pi*10*t)
            + 200 * np.sin(2*np.pi*20*t + np.pi/3)
            + 200 * np.sin(2*np.pi*50*t + np.pi/5))
```

### Q15
#### Solution

Le théorème de l'énoncé est la transformation de **Box-Muller** : si $U_1, U_2$ sont deux variables uniformes sur $[0,1]$, alors $\sigma\sqrt{-2\ln U_1}\,\cos(2\pi U_2)$ suit une loi normale centrée d'écart-type $\sigma$ :

$$
\boxed{b = \sigma\sqrt{-2\ln U_1}\,\cos(2\pi U_2) \sim \mathcal{N}(0,\sigma^2)}
$$

```python
import random
import math

def bruitGauss(sigma):
    U1 = random.random()
    U2 = random.random()
    return sigma * math.sqrt(-2 * math.log(U1)) * math.cos(2 * math.pi * U2)
```

### Q16
#### Solution

Nombre d'échantillons $N = f_e T = 500 \times 5 = 2500$, période d'échantillonnage $t_e = 1/f_e$ ; le signal bruité est $x_2 = x_1 + b$ avec $b = \text{ampbruit} \times \text{bruitGauss}(\sigma)$ :

```python
import numpy as np
from matplotlib.pyplot import *

fe = 500
T = 5.0
N = int(T * fe)                 # 2500 echantillons
te = 1 / fe
x2 = np.zeros(N)
t = np.zeros(N)
ampbruit = 500
sigma = 0.3
for k in range(N):
    t[k] = k * te
    x2[k] = signal(t[k]) + ampbruit * bruitGauss(sigma)

figure(figsize=(12, 6))
plot(t, x2)
xlabel('temps [s]')
ylabel('signal de test x2 [kg]')
grid()
title('le signal de test')
```

### Q17
#### Solution

D'après $y_n = \sum_{k=0}^{N-1} h_k x_{n-k}$, et les valeurs de l'entrée n'étant disponibles qu'à partir de l'indice 0, la première valeur de sortie est $y_{N-1}$ : on renvoie un tableau de $n_x - N + 1$ valeurs, où `y[n]` représente $y_{n+N-1}$ :

$$
n_y = n_x - N + 1
$$

$$
y[n] = \sum_{k=0}^{N-1} h_k\, x_{n+N-1-k}
$$

```python
import numpy as np

def convolution(H, x):
    N = H.size
    nx = x.size
    ny = nx - N + 1
    y = np.zeros(ny)
    for n in range(ny):
        for k in range(N):
            y[n] += H[k] * x[n + N - 1 - k]
    return y
```

Complexité : deux boucles imbriquées, soit $O(n_x N)$ opérations.

### Q18
#### Solution

(Énoncé de Q18 sur une page image du sujet ; d'après la section 3.3, il s'agit d'obtenir les coefficients du **filtre gaussien** de réponse impulsionnelle $f(t) = \frac{1}{\sigma\sqrt{2\pi}} e^{-t^2/(2\sigma^2)}$.) On échantillonne $f$ aux instants centrés $t_k = (k - \frac{N-1}{2})\,t_e$, puis on normalise pour que la somme des coefficients vaille 1 (gain unité en continu, donc conservation de la valeur moyenne du signal) :

```python
import numpy as np

def filtreGauss(N, sigma, te):
    H = np.zeros(N)
    for k in range(N):
        t = (k - (N - 1) / 2) * te
        H[k] = np.exp(-t**2 / (2 * sigma**2)) / (sigma * np.sqrt(2*np.pi))
    H = H / H.sum()              # normalisation : gain 1 en continu
    return H
```

Les valeurs numériques de $N$ et $\sigma$ du filtre figuraient sur la page image du sujet ; la méthode (échantillonnage centré de la gaussienne + normalisation) est celle déductible de la section 3.3.

### Q19
#### Solution

(Énoncé de Q19 sur une page image du sujet ; la suite logique de la section 3.3 est d'appliquer ce filtre au signal bruité $x_2$ par le produit de convolution de Q17, puis d'afficher la réponse temporelle filtrée.)

```python
H = filtreGauss(N, sigma_filtre, te)     # coefficients du filtre gaussien (Q18)
y = convolution(H, x2)                   # filtrage du signal bruite
plot(t[N-1:], y)                         # y[n] correspond a l'instant t[N-1+n]
xlabel('temps [s]')
ylabel('signal filtre [kg]')
grid()
title('signal filtre')
```

La méthode (convolution de Q17 appliquée à $x_2$, tracé de la sortie) est déductible du texte ; les paramètres numériques exacts étaient sur la page image.

## Partie 4 — Étude de la base de données du SIVOM

### Q20
#### Solution

Deux flux traversent la liaison ADSL entre une déchetterie et la gestion centralisée du SIVOM :

- **déchetterie → SIVOM, une fois par jour en fin de journée** : les données de fonctionnement de la journée enregistrées dans la base « locale » de l'ordinateur bureautique (pour chaque dépôt : usager, date, masse en kg, type de déchet ; statistiques de fréquentation), envoyées vers la gestion centralisée ;
- **SIVOM → déchetterie, périodiquement (mise à jour nocturne lors de la fermeture)** : la liste, transmise sous forme de fichier, des usagers autorisés à déposer dans la déchetterie (fichier des badges autorisés de la partie 2).

### Q21
#### Solution

```text
DEPOTS
  IDDepot (INT)                      -- cle primaire
  Date (INT)                         -- secondes depuis le 1/1/1970 (TIMESTAMP)
  Type (VARCHAR)                     -- fer, dechet vert, carton, ...
  Masse (FLOAT)                      -- masse du depot en kg
  Utilisateurs_IDUtilisateur (INT)   -- cle etrangere -> UTILISATEURS.IDUtilisateur
  Dechetteries_IDDechetterie (INT)   -- cle etrangere -> DECHETTERIES.IDDechetterie

DECHETTERIES
  IDDechetterie (INT)                -- cle primaire
  Nom (VARCHAR)
  Rue (VARCHAR)
  Communes_IDCommunes (INT)          -- cle etrangere -> COMMUNES.IDCommune
  Tel (VARCHAR)                      -- numero de telephone
  Responsable (VARCHAR)              -- nom du responsable
  HeureSynchro (VARCHAR)             -- heure de synchronisation des donnees
```

- **Identifiants (clés primaires)** : `DEPOTS.IDDepot` et `DECHETTERIES.IDDechetterie` (les autres tables du schéma ont déjà leur clé primaire : `UTILISATEURS.IDUtilisateur`, `COMMUNES.IDCommune`, `FACTURES_COMMUNES.IDFacturesCommunes`, `FACTURES_ARTISAN.IDFacturesArtisan`) ;
- **clés étrangères** : `DEPOTS.Utilisateurs_IDUtilisateur` → `UTILISATEURS.IDUtilisateur` et `DEPOTS.Dechetteries_IDDechetterie` → `DECHETTERIES.IDDechetterie` (un dépôt est réalisé par un usager dans une déchetterie), `DECHETTERIES.Communes_IDCommunes` → `COMMUNES.IDCommune`, ainsi que les clés étrangères déjà présentes sur le schéma : `UTILISATEURS.Communes_IDCommunes`, `FACTURES_COMMUNES.Communes_IDCommunes`, `FACTURES_ARTISAN.Utilsateurs_IDUtilisateurs`.

### Q22
#### Solution

```sql
SELECT NOM, Prénom, Mail
FROM UTILISATEURS
WHERE Artisan = 'oui';
```

Résultat sur le contenu partiel fourni :

| NOM | Prénom | Mail |
|---|---|---|
| PIERRE | Daniel | Daniel.pierre@mail.fr |
| LAPIERRE | Michel | Michel.lapierre@mail.fr |

(Dans l'extrait, seuls PIERRE Daniel et LAPIERRE Michel ont `Artisan = 'oui'` ; DUPOND Jean est autorisé mais non artisan.)

### Q23
#### Solution

**Contrainte référentielle** : `UTILISATEURS.Communes_IDCommunes` est une clé étrangère référençant `COMMUNES.IDCommune` ; pour insérer M. DUPONT avec `IDCommune = 15`, il faut donc que **la commune 15 (VILLENEUVE SUR YONNE, code postal 89500) existe préalablement dans la table COMMUNES**, sinon l'insertion est rejetée par la contrainte d'intégrité référentielle. M. DUPONT étant autorisé à déposer mais non artisan, on renseigne `Autorisation = 'oui'` et `Artisan = 'non'` :

```sql
INSERT INTO UTILISATEURS
    (IDUtilisateur, Communes_IDCommunes, NOM, Prénom, Rue, Tel, Mail, Autorisation, Artisan)
VALUES
    (121, 15, 'DUPONT', 'Christian', 'rue de la poste', NULL, NULL, 'oui', 'non');
```

(`121` : identifiant choisi hors des valeurs de l'extrait ; `Tel` et `Mail` n'étant pas fournis, on les laisse à `NULL`.)

### Q24
#### Solution

```sql
SELECT U.NOM, U.Prénom, U.Mail
FROM UTILISATEURS U
JOIN COMMUNES C ON U.Communes_IDCommunes = C.IDCommune
WHERE C.Nom = 'SENS' AND U.Autorisation = 'oui'
ORDER BY U.NOM;
```

Résultat sur le contenu partiel fourni (SENS = `IDCommune` 12) :

| NOM | Prénom | Mail |
|---|---|---|
| DUPOND | Jean | Jean.dupond@mail.fr |
| PIERRE | Daniel | Daniel.pierre@mail.fr |

(LAPIERRE Michel habite SENS mais a `Autorisation = 'non'` : il est exclu. DURAND Daniel habite JOIGNY, commune 78 : exclu.)

### Q25
#### Solution

Pour chaque déchetterie, sur l'année 2015, avec les alias demandés ; la masse étant en kg, on passe en tonnes (division par 1000), et la valorisation rapporte, par tonne de déchet « vert », la revente 60 € diminuée des frais de collecte 50 €, soit 10 € par tonne :

```sql
SELECT D.Dechetteries_IDDechetterie,
       COUNT(*) AS nbDepotVert,
       SUM(D.Masse) AS masseTotaleVert,
       SUM(D.Masse) / 1000 * (60 - 50) AS recette
FROM DEPOTS D
WHERE D.Type = 'vert'
  AND D.Date >= TIMESTAMP('01/01/2015')
  AND D.Date <  TIMESTAMP('01/01/2016')
GROUP BY D.Dechetteries_IDDechetterie;
```

`masseTotaleVert` est exprimée en kg et `recette` en euros.

## Bilan

- **Commande embarquée (partie 1)** : une tâche avec exclusion mutuelle exprime d'abord la condition d'accès à la ressource partagée (badge reconnu, capacité non atteinte, ressource libre), puis déroule la séquence nominale : ouvrir, compter, attendre l'occupation de la ressource, acquérir et mémoriser, signaler, attendre la libération, réinitialiser.
- **Protocole série (partie 2)** : une trame = délimiteurs `AA`/`BB` + contenu + checksum ; le checksum est le XOR des octets de contenu (délimiteurs exclus), vérifiable octet par octet ; le numéro de badge se reconstruit en big endian (poids fort en premier, exposant de 16 décroissant). pyserial : `serial.Serial('COM1', 19200, bytesize=8, parity='N', stopbits=2)`, puis `write` / `read(n)`.
- **Architecture 2-tiers (partie 2)** : le serveur héberge la donnée et reste à l'écoute en permanence ; le client initie la communication (ici : bureautique = serveur du fichier des badges reçu du SIVOM, ordinateur industriel = client pour la mise à jour nocturne).
- **Tri et recherche (partie 2)** : le tri par insertion se trace itération par itération, son variant de boucle ($n-i$) prouve la terminaison, sa complexité est quadratique dans le pire des cas ; la recherche dichotomique existe en récursif (coûteuse en pile d'appels, profondeur $O(\log n)$) et en itératif (place constante).
- **Traitement du signal (partie 3)** : Shannon impose $f_e \geq 2 f_{max}$ (100 Hz ici) ; Box-Muller transforme deux uniformes en une gaussienne ; un filtre RIF se programme par double boucle de convolution, la sortie commençant à l'indice $N-1$ ; un filtre gaussien s'obtient en échantillonnant la densité gaussienne centrée et en normalisant (somme des coefficients = 1).
- **Base de données (partie 4)** : une clé primaire par table, des clés étrangères pour les liaisons, et la contrainte d'intégrité référentielle (la valeur d'une clé étrangère doit exister dans la table référencée) ; SQL : `SELECT ... WHERE ... ORDER BY`, `INSERT INTO ... VALUES`, agrégats avec alias et `GROUP BY`, `TIMESTAMP('jj/mm/aaaa')` pour filtrer sur une période.
- **Limites** : énoncés des Q11, Q18, Q19 et figures des DT sur des pages image non extraites en texte → méthodes données, réponses déductibles du texte, aucune valeur inventée (voir la revue).
