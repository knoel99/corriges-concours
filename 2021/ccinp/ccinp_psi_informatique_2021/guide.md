# CCINP PSI — Informatique 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 18/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f83aee404c54c9407935fb17852f4d2f010285bf#diff-91355df362656cd23062d8323dc2df841c4bcc666a726d4a9d9745b163e61c68) |

## Présentation du sujet

Épreuve d'Informatique du concours CCINP, filière PSI, session 2021 (épreuve mutualisée avec E3A-Polytech, code PSI5IN, **durée 3 h**, calculatrices interdites, langage **Python** imposé avec `from numpy import *` et `from matplotlib.pyplot import *`). Le sujet, « Autour des montres multisports », comporte **trois parties indépendantes et 24 questions** :

- **Partie I — Acquisition et traitement des données GPS (Q1–Q11)** : manipulation de chaînes de caractères (trames NMEA 0183), contrôle de validité d'une trame (champs présents, précision, somme de contrôle), conversions d'unités (horaire, latitude/longitude), et stockage mémoire d'une activité ;
- **Partie II — Acquisition du rythme cardiaque (Q12–Q21)** : un filtre passe-bas discrétisé par la méthode des trapèzes (Q12–Q13), une détection de pics sur fenêtre glissante (Q14–Q15), puis une étude fréquentielle par transformée de Fourier discrète (Q16–Q21) ;
- **Partie III — Partage des activités (Q22–Q24)** : trois requêtes SQL sur une base à deux tables (`activite`, `amis`).

**Notions du programme mobilisées** : chaînes et listes Python (`split`, slicing, `in`, `ord`/`hex`/`bin`, opérateur XOR `^`), tableaux numpy (`zeros`, `exp`, `abs` sur complexe), récurrence et complexité linéaire, équation différentielle du premier ordre et méthode des trapèzes, transformée de Fourier discrète, fenêtrage de Hann, bases de données relationnelles et SQL (jointure, sous-requête, `UNION`).

**Difficulté et gestion du temps** : 3 h pour 24 questions, soit 7 min 30 par question en moyenne. Les questions de code sont courtes mais exigent une syntaxe exacte (le sujet rappelle que les programmes doivent être écrits dans leur forme définitive et commentés). **Questions abordables à ne pas manquer** : Q2–Q5 (parsing simple), Q7–Q9 (conversions directes), Q10 (comptage d'octets), Q12–Q13 (filtre classique), Q16 (double boucle directe), Q22–Q23 (SQL simple). La Q24 (explication de requête) et la Q15 (commentaire de fonction) rapportent des points sûrs si on lit attentivement.

## Partie I — Acquisition et traitement des données GPS

Cette partie enchaîne le découpage de la chaîne `donneesGPS` en trames (Q1–Q3), le contrôle de validité de la trame GPGGA (Q4–Q6), l'extraction des données converties (Q7–Q9), puis le stockage mémoire (Q10–Q11). **Rappel de cours** : en Python, une chaîne se traite comme une liste de caractères — `chaine[i:j]` extrait une tranche, `chaine.split(sep)` découpe au séparateur `sep`, `in` teste la présence d'une sous-chaîne. `ord(c)` donne le code ASCII de `c`, `hex(n)` sa représentation hexadécimale préfixée par `'0x'` (on enlève le préfixe par `[2:]`), et `a ^ b` est le « ou exclusif » bit à bit de deux entiers.

### Q1
> [!INDICATION]
> Lire la fonction ligne par ligne : à quoi sert le découpage en lignes, que teste la condition `if`, pourquoi enlève-t-on le premier caractère puis l'avant-dernier élément ?

> [!INDICATION]
> La trame GPGGA se termine par `',,*64'` : quel champ occupe la position `len(ligne)-2` après le `split(',')` ?

#### Solution

```python
def recupererGPGGA(chaine):
    chaineDecoupe = chaine.split('\n')     # ligne 2
    indGGA = indice_GPGGA(chaineDecoupe)   # ligne 3
    ligne = []                             # ligne 4
    if indGGA != len(chaineDecoupe):       # ligne 5
        ligne = chaineDecoupe[indGGA][1:]  # ligne 6
        ligne = ligne.split(',')           # ligne 7
        ligne.pop(len(ligne)-2)            # ligne 8
    return ligne
```

- **ligne 2** : `chaine.split('\n')` découpe la chaîne reçue en une liste dont chaque élément est une ligne (une trame) ; le séparateur est le caractère de saut de ligne.
- **ligne 3** : `indice_GPGGA(chaineDecoupe)` renvoie l'indice de la ligne contenant `'$GPGGA'`, ou `len(chaineDecoupe)` si aucune ligne ne la contient.
- **ligne 4** : `ligne = []` initialise le résultat à la liste vide, valeur renvoyée si la trame GPGGA est absente.
- **ligne 5** : le test `indGGA != len(chaineDecoupe)` détecte le cas où la trame GPGGA a bien été trouvée.
- **ligne 6** : `chaineDecoupe[indGGA][1:]` extrait la ligne GPGGA et supprime son premier caractère (`'$'`).
- **ligne 7** : `ligne.split(',')` découpe cette ligne au séparateur `','` ; `ligne` devient la liste des champs de la trame.
- **ligne 8** : `ligne.pop(len(ligne)-2)` supprime l'avant-dernier élément, c'est-à-dire le champ vide situé juste avant la somme de contrôle (la trame se termine par `',,*64'`) ; le dernier élément de la liste est donc `'*64'`.

> [!METHODE]
> Pour extraire une trame dans une chaîne multi-lignes : `split('\n')`, repérer la ligne, `split(',')`, et nettoyer les caractères de ponctuation (`'$'` en tête, champ vide avant `'*'`).

### Q2
> [!INDICATION]
> Parcourir la liste avec une boucle `while` et un indice `i` ; la boucle s'arrête dès que la ligne courante contient la sous-chaîne recherchée. Quelle valeur rendre si la boucle va jusqu'au bout ?

#### Solution

```python
def indice_GPGGA(listeChaine):
    i = 0
    while i < len(listeChaine) and '$GPGGA' not in listeChaine[i]:
        i = i + 1
    return i
```

La boucle avance tant que la ligne courante ne contient pas `'$GPGGA'` ; si aucune ligne ne convient, `i` atteint `len(listeChaine)`, et c'est cette longueur qui est renvoyée (ce qui permet de tester ensuite `indGGA != len(chaineDecoupe)`, comme en Q1).

### Q3
> [!INDICATION]
> Une seule instruction suffit : appliquer la fonction de Q1 à la variable `donneesGPS` et stocker le résultat dans `listeGPGGABrute`.

#### Solution

```python
listeGPGGABrute = recupererGPGGA(donneesGPS)
```

### Q4
> [!INDICATION]
> Parcourir les champs de la trame : lesquels sont vides dans la trame invalide donnée par l'énoncé ? Le type de trame (indice 0) et la somme de contrôle (dernier indice) sont toujours renseignés : ce sont les champs situés entre les deux qu'il faut contrôler.

> [!INDICATION]
> Comparer chaque champ à la chaîne vide `''` ; initialiser un booléen à `True` et le passer à `False` dès qu'un champ est vide.

#### Solution

```python
def testPresence(trame):
    presence = True
    for i in range(1, len(trame)-1):
        if trame[i] == '':
            presence = False
    return presence
```

On vérifie que tous les champs situés entre le type de trame (`'GPGGA'`, indice 0) et la somme de contrôle (dernier indice) sont présents et non vides. La trame non valide de l'exemple (`"$GPGGA,092811.00,,,,,0,00,99.99,,,,,,*65\n"`) contient des champs vides : la fonction renvoie **False** ; la trame valide renvoie **True**.

> [!PIEGE]
> Le champ « toujours vide » de la norme ne figure plus dans `trame` : `recupererGPGGA` l'a déjà retiré (ligne 8, Q1). Tous les champs restants doivent donc être renseignés : le test n'a aucune exception à prévoir.

### Q5
> [!INDICATION]
> Dans `listeGPGGABrute`, quel indice correspond au coefficient de précision (champ `2.61`) ? Convertir la chaîne en réel et comparer à 5.

#### Solution

Le coefficient de précision est le champ d'indice 8 :

```python
def testPrecision(trame):
    return float(trame[8]) < 5
```

`float(trame[8])` convertit la chaîne (par exemple `'2.61'`) en réel ; la fonction renvoie **True** si la précision est strictement inférieure à 5, **False** sinon (`'99.99'` donne False).

### Q6
> [!INDICATION]
> Rejouer la fonction `testCS` à la main sur `['GPG', '*A0']` : `somme` est le dernier élément privé de son premier caractère ; `cs` est le XOR des `ord` de tous les caractères des autres éléments ; `csHex = hex(cs)[2:]`.

> [!INDICATION]
> Utiliser les valeurs données : `ord('G') = 0b01000111`, `ord('P') = 0b01010000` ; penser que `x ^ x = 0`.

#### Solution

Pour `trame = ['GPG', '*A0']` : `somme = trame[-1][1:] = 'A0'`, et la double boucle calcule le « ou exclusif » des codes ASCII des caractères de `'GPG'` :

$$
cs = \operatorname{ord}('G') \oplus \operatorname{ord}('P') \oplus \operatorname{ord}('G') = 71 \oplus 80 \oplus 71 = 80
$$

$$
csHex = \texttt{hex(80)[2:]} = \texttt{'50'}
$$

**`csHex` vaut `'50'`** et `testSC` renvoie **False**, car `'50' != 'A0'`. (Remarque : `hex` renvoie des lettres minuscules, donc même une somme de contrôle « A0 » écrite en majuscules ne serait pas reconnue telle quelle.)

### Q7
> [!INDICATION]
> Le format est `hhmmss.ss` : les deux premiers caractères sont les heures, les deux suivants les minutes, le reste les secondes. Convertir chaque morceau (`int` ou `float`) puis tout ramener en secondes.

#### Solution

```python
def convHoraire(chHoraire):
    heures = int(chHoraire[0:2])
    minutes = int(chHoraire[2:4])
    secondes = float(chHoraire[4:])
    return heures*3600 + minutes*60 + secondes
```

Pour `'092828.00'` (09 h 28 min 28,00 s) :

$$
9 \times 3600 + 28 \times 60 + 28{,}00 = 34108\ \text{s}
$$

**La fonction renvoie 34108,0 s** (cohérent avec la ligne d'exemple `34108,...` de la partie I.5).

### Q8
> [!INDICATION]
> L'énoncé précise que les minutes occupent toujours 8 caractères (virgule comprise) : les degrés sont donc `chAngle[:-8]` et les minutes `chAngle[-8:]`. Convertir les minutes en décimale de degré (diviser par 60).

> [!INDICATION]
> Appliquer le signe selon `chCard` : N positif, S négatif, O positif, E négatif (convention de l'énoncé I.4).

#### Solution

```python
def convAngle(chAngle, chCard):
    degres = int(chAngle[:-8])
    minutes = float(chAngle[-8:])
    angle = degres + minutes/60
    if chCard == 'S' or chCard == 'E':
        angle = -angle
    return angle
```

Application numérique :

$$
47 + \frac{54{,}68988}{60} = 47{,}911498°
$$

$$
1 + \frac{54{,}69147}{60} = 1{,}9115245°
$$

la longitude étant négative ici puisque la trame indique E (convention Ouest positif, Est négatif de l'énoncé).

> [!PIEGE]
> Ne pas confondre minutes d'angle et degrés décimaux : `4754.68988` signifie 47° 54,68988′ et non 4754,68988° ; la conversion divise les minutes par 60.

### Q9
> [!INDICATION]
> Réutiliser `convHoraire` et `convAngle` sur les bons indices de la trame, et convertir l'altitude (champ 9) en réel. Quels sont les indices de l'horaire, de la latitude, de sa direction, de la longitude, de sa direction et de l'altitude dans `listeGPGGABrute` ?

#### Solution

```python
def recupDonnees(trame):
    Horaire = convHoraire(trame[1])
    Latitude = convAngle(trame[2], trame[3])
    Longitude = convAngle(trame[4], trame[5])
    Altitude = float(trame[9])
    return [Horaire, Latitude, Longitude, Altitude]
```

### Q10
> [!INDICATION]
> Compter les caractères de la ligne d'exemple `34108,47.911498,001.911526,0084.3,105\n` selon le format décrit (5 + 1 + 9 + 1 + 10 + 1 + 6 + 1 + 3 + 1) ; chaque caractère ASCII occupe 1 octet. Multiplier par 3600 (une mesure par seconde) puis par 200.

#### Solution

Une ligne compte : 5 (horaire) + 1 (virgule) + 9 (latitude) + 1 + 10 (longitude) + 1 + 6 (altitude) + 1 + 3 (fréquence cardiaque) + 1 (saut de ligne) = **38 octets**. Une mesure par seconde, soit 3600 points par heure :

$$
3600 \times 38 = 136\,800\ \text{octets} \approx 1{,}4 \times 10^{5}\ \text{octets}
$$

soit environ **0,14 Mo par heure** (ordre de grandeur $10^{5}$ octets). Pour 200 h d'activités :

$$
200 \times 136\,800 = 27\,360\,000\ \text{octets} \approx 2{,}7 \times 10^{7}\ \text{octets} \approx 27\ \text{Mo}
$$

### Q11
> [!INDICATION]
> 27 Mo > 20 Mo : il faut diviser la taille par au moins 27/20. Penser au codage binaire des nombres (entier/réel sur 4 ou 2 octets) au lieu de l'ASCII, ou à la compression du fichier texte.

#### Solution

**Proposition : enregistrer les données en binaire plutôt qu'en ASCII** — horaire (entier 32 bits : 4 o), latitude et longitude (entiers 32 bits, en millionièmes de degré, ce qui conserve les 6 décimales : 4 o chacun), altitude (entier 32 bits, en décimètres : 4 o), fréquence cardiaque (entier 16 bits : 2 o), soit 18 octets par point :

$$
200 \times 3600 \times 18 = 12\,960\,000\ \text{octets} \approx 13\ \text{Mo} < 20\ \text{Mo}
$$

La solution binaire suffit donc à tenir dans la mémoire disponible. On peut aussi compresser le fichier texte (type zip) ou augmenter la période d'échantillonnage.

> [!METHODE]
> Taille mémoire d'un fichier texte : compter les caractères par enregistrement (séparateurs et saut de ligne compris) × fréquence d'échantillonnage × durée ; comparer à la mémoire disponible et proposer binaire/compression.

#### Compléments de cours — Partie I (trames NMEA et chaînes Python)

**Trame NMEA 0183.** Une trame commence par `'$'`, contient des champs séparés par `','`, et se termine par `'*'` suivi de la somme de contrôle en hexadécimal. La somme de contrôle est le XOR des codes ASCII des caractères situés entre `'$'` et `'*'` exclus. La trame GPGGA contient : type, horaire UTC `hhmmss.ss`, latitude `ddmm.mmmmm`, direction N/S, longitude `dddmm.mmmmm`, direction E/O, type de positionnement, nombre de satellites, coefficient de précision (HDOP), altitude et son unité, correction de géoïde, champ vide, somme de contrôle.

**Manipulation des chaînes en Python.** `chaine.split(sep)` découpe au séparateur ; `chaine[i:j]` extrait la tranche d'indices `i` à `j-1` ; `chaine[-k:]` donne les `k` derniers caractères ; `'$GPGGA' in ligne` teste la présence d'une sous-chaîne ; `ord(c)`/`chr(n)` passent du caractère à son code ASCII et inversement ; `hex(n)[2:]` donne l'hexadécimal sans le préfixe `'0x'` ; `a ^ b` est le XOR bit à bit.

**Conversion d'angle.** Une latitude/longitude NMEA s'écrit `degrés + minutes/60` ; les minutes occupent un nombre fixe de caractères (ici 8, virgule comprise), ce qui permet de séparer degrés et minutes par slicing (`[:-8]` et `[-8:]`).

## Partie II — Acquisition du rythme cardiaque

Cette partie modélise le signal PPG (échantillonné à $T_e = 0{,}02$ s, soit $f_e = 50$ Hz) : filtrage passe-bas par récurrence (Q12–Q13), détection de pics (Q14–Q15), puis étude fréquentielle par TFD (Q16–Q21). **Rappel de cours** : la TFD d'un signal de $N$ échantillons est $S(k) = \sum_{n=0}^{N-1} s_n e^{-2i\pi kn/N}$ pour $0 \le k < N$, aux fréquences $f_k = k f_e/N$ ; en Python, le complexe $a+ib$ s'écrit `a+b*1j` et `exp` (numpy) accepte un complexe.

### Q12
> [!INDICATION]
> Partir de l'équation (2) : intégrer la relation entre $s_{k+1}$ et $s_k$ ; approcher l'intégrale de $(e-s)$ sur $[t_k, t_k+T_e]$ par la méthode des trapèzes (deux points : $(e_k-s_k)$ et $(e_{k+1}-s_{k+1})$, pondérés par $T_e/2$).

> [!INDICATION]
> Regrouper les termes en $s_{k+1}$ à gauche et en $s_k$ à droite ; la constante $G$ est le facteur qui apparaît devant le crochet. L'exprimer ensuite avec $f_e = 1/T_e$.

#### Solution

On intègre l'équation (1) entre $t_k$ et $t_{k+1} = t_k + T_e$ :

$$
s(t_{k+1}) = s(t_k) + 2\pi f_c \int_{t_k}^{t_k+T_e} \bigl(e(u) - s(u)\bigr)\,du
$$

Méthode des trapèzes pour approcher l'intégrale :

$$
\int_{t_k}^{t_k+T_e} \bigl(e(u)-s(u)\bigr)\,du \approx \frac{T_e}{2}\Bigl[(e_k - s_k) + (e_{k+1} - s_{k+1})\Bigr]
$$

D'où, en posant $G = \pi f_c T_e$ :

$$
s_{k+1} = s_k + G\Bigl[(e_k - s_k) + (e_{k+1} - s_{k+1})\Bigr]
$$

$$
(1+G)\,s_{k+1} = (1-G)\,s_k + G\,(e_k + e_{k+1})
$$

$$
\boxed{s_{k+1} = \frac{(1-G)\,s_k + G\,(e_{k+1}+e_k)}{1+G}}
$$

avec

$$
\boxed{G = \pi f_c T_e = \frac{\pi f_c}{f_e}}
$$

> [!METHODE]
> Discrétiser une équation différentielle linéaire du premier ordre : intégrer entre deux instants d'échantillonnage, approcher l'intégrale par les trapèzes, isoler $s_{k+1}$.

### Q13
> [!INDICATION]
> Créer le tableau de sortie de même taille que `e` (`zeros(n)`), initialiser $s_0$ (par exemple $s_0 = e_0$), puis dérouler la récurrence de Q12 pour `k` de 0 à `n-2`.

#### Solution

```python
def filtrage(e, G):
    n = len(e)
    s = zeros(n)     # tableau numpy de n zéros (from numpy import *)
    s[0] = e[0]      # condition initiale
    for k in range(n-1):
        s[k+1] = ((1-G)*s[k] + G*(e[k+1] + e[k]))/(1+G)
    return s
```

Complexité linéaire $O(n)$.

### Q14
> [!INDICATION]
> Un pic est validé si $P_1 > P_0$, $P_1 > P_2$ et les trois points dépassent le seuil. Le `while` continue tant que ce n'est pas le cas : écrire la négation de cette condition (avec `or`).

#### Solution

```python
def detectionPics(extSignal, seuil):
    P0, P1, P2 = extSignal[:3]
    i = 1
    while i < len(extSignal)-2 and (P1 <= P0 or P1 <= P2 or P0 <= seuil or P1 <= seuil or P2 <= seuil):
        P0, P1 = P1, P2
        P2 = extSignal[i+2]
        i = i + 1
    return i
```

Le test du `while` est la négation de la condition de pic : on continue tant que $P_1$ n'est pas strictement supérieur à $P_0$ et à $P_2$, ou tant que l'un des trois points n'est pas strictement supérieur au seuil. L'indice renvoyé est celui du pic $P_1$ dans `extSignal` (ou `len(extSignal)-2` si aucun pic valide n'est trouvé).

> [!PIEGE]
> Le test porte sur **trois** points (le seuil s'applique à $P_0$, $P_1$ et $P_2$), pas seulement au point central ; et l'inégalité est stricte (`>` pour un pic, donc `<=` dans la négation).

### Q15
> [!INDICATION]
> Lire la fonction ligne par ligne : que vaut `int(3/Te)` ? Que représente `deb` après `deb = deb + detectionPics(...)` ? Que représente `pics` ?

> [!INDICATION]
> `periode_moy` est une période moyenne en secondes (indice × Te, divisé par le nombre d'intervalles) ; que vaut donc `60/periode_moy` ?

#### Solution

Commentaire ligne par ligne de `pulsationCardiaque(signal, Te, seuil)` :

- `pics = []` et `deb = 0` : liste (vide au départ) des indices des pics détectés, et indice de début de la fenêtre courante ;
- `nbPoints = int(3/Te)` : vaut 150 pour $T_e = 0{,}02$ s ; c'est la largeur de la fenêtre de travail, soit **3 s** de signal ;
- `while deb+nbPoints < len(signal)` : parcours du signal complet par fenêtres successives de 150 points, à partir de l'indice `deb` ;
- `deb = deb + detectionPics(signal[deb:deb+nbPoints], seuil)` : `detectionPics` renvoie l'indice **relatif** du premier pic dans la fenêtre ; en l'ajoutant à `deb`, on obtient son indice **absolu** dans `signal`. La fenêtre suivante commence donc à ce pic et, comme la recherche démarre à l'indice 1 de la fenêtre, c'est le pic **suivant** qui est trouvé au tour d'après ;
- `pics.append(deb)` : mémorise l'indice absolu de chaque pic détecté ;
- `periode_moy = (pics[-1]-pics[0])*Te/(len(pics)-1)` : période moyenne entre le premier et le dernier pic, en secondes (entre $p$ pics il y a $p-1$ intervalles) ;
- `return 60/periode_moy` : convertit la période moyenne (en s) en fréquence.

**La valeur renvoyée est la fréquence cardiaque moyenne estimée sur la durée du signal, en battements par minute (bpm).**

(La fenêtre de 3 s garantit au moins un pic dès que la période cardiaque est inférieure à 3 s, c'est-à-dire pour toute fréquence supérieure à 20 bpm ; dans la plage [30, 220] bpm retenue ensuite, chaque fenêtre contient donc au moins un pic.)

> [!METHODE]
> Fréquence cardiaque = 60 / période moyenne entre pics. Pour rendre la détection robuste, on cherche chaque pic dans une fenêtre plus large que la période maximale supposée, qui commence au pic précédent, et on n'y garde que le premier pic.

### Q16
> [!INDICATION]
> Double boucle sur `k` (0 à N-1) et `n` (0 à N-1) : sommer `signal[n]*exp(-2j*pi*k*n/N)`. Construire en parallèle la liste des fréquences `k*fe/N` avec `fe = 1/Te`. Le module s'obtient avec `abs`.

> [!INDICATION]
> Renvoyer les deux listes (fréquences, modules). Penser que `exp` vient de numpy et accepte un complexe, et qu'en Python le complexe s'écrit `...j`.

#### Solution

```python
def TFD(signal, Te):
    N = len(signal)
    fe = 1/Te
    freq = []
    S = []
    for k in range(N):
        somme = 0
        for n in range(N):
            somme = somme + signal[n]*exp(-2j*pi*k*n/N)
        S.append(abs(somme))
        freq.append(k*fe/N)
    return freq, S
```

La fonction renvoie la liste des fréquences $f_k = k f_e/N$ et la liste des modules $|S(k)|$, avec $S(k) = \sum_{n=0}^{N-1} s_n e^{-2i\pi kn/N}$. Complexité $O(N^2)$.

### Q17
> [!INDICATION]
> Calculer $S(0)$ dans la définition de la TFD : que reste-t-il de l'exponentielle pour $k=0$ ? Interpréter le résultat comme une somme d'échantillons, donc liée à la valeur moyenne du signal.

#### Solution

$$
S(0) = \sum_{n=0}^{N-1} s_n\,e^{0} = \sum_{n=0}^{N-1} s_n
$$

Le signal PPG comporte une composante continue élevée (valeur quasi constante ≈ 300 sur la figure 1 : absorption par les tissus, flux veineux et partie constante du flux artériel), donc $|S(0)| \approx 300\,N$ : pour $N = 300$ échantillons (6 s à 50 Hz), $|S(0)| \approx 9 \times 10^{4}$. C'est la composante continue (fréquence nulle) qui explique le pic très élevé observé à $f = 0$ sur la figure 2 (environ $1{,}1 \times 10^{5}$ : un peu plus que $300\,N$, car les pics relèvent la valeur moyenne du signal au-dessus de 300).

> [!METHODE]
> $S(0)$ est toujours la somme des échantillons (N fois la valeur moyenne) : un signal de moyenne non nulle a un pic à fréquence nulle.

### Q18
> [!INDICATION]
> Les fréquences cardiaques [30, 220] bpm correspondent à quelles fréquences en Hz (diviser par 60) ? Quelles valeurs de `k` donnent $f_k = k f_e/N$ dans cet intervalle ?

#### Solution

Les fréquences retenues sont $[0{,}5\ \text{Hz} ; 3{,}67\ \text{Hz}]$ (30/60 à 220/60). On ne calcule $S(k)$ que pour les $k$ tels que $f_k = k f_e/N$ appartient à cet intervalle :

```python
def TFD(signal, Te):
    N = len(signal)
    fe = 1/Te
    fmin = 30/60     # 0,5 Hz
    fmax = 220/60    # environ 3,67 Hz
    kmin = int(fmin*N/fe)
    if kmin*fe/N < fmin:     # int arrondit par défaut : on passe à l'indice suivant
        kmin = kmin + 1
    kmax = int(fmax*N/fe)
    freq = []
    S = []
    for k in range(kmin, kmax+1):
        somme = 0
        for n in range(N):
            somme = somme + signal[n]*exp(-2j*pi*k*n/N)
        S.append(abs(somme))
        freq.append(k*fe/N)
    return freq, S
```

`kmin` est le plus petit indice tel que $f_k \ge 0{,}5$ Hz et `kmax` le plus grand tel que $f_k \le 220/60$ Hz. La fonction modifiée garde le nom `TFD` : c'est elle qu'appelle le programme de la Q19.

> [!PIEGE]
> `int` arrondit par défaut : sans la correction de `kmin`, une fréquence située juste sous 0,5 Hz serait calculée dès que $0{,}5\,N/f_e$ n'est pas entier.

### Q19
> [!INDICATION]
> $\Delta t$ se calcule à partir de `indFin - indDepart` (600 points) et de la fréquence d'échantillonnage (50 Hz). Pour la ligne 69, décomposer : `max(Sk)`, `Sk.index(...)`, `freq[...]`, puis le facteur 60. Pour les lignes 70-71, la fenêtre glisse « d'une seconde » : combien de points cela représente-t-il à 50 Hz ?

#### Solution

- **Intervalle $\Delta t$** : la fenêtre initiale va de `indDepart = 0` à `indFin = 600`, soit 600 points à $f_e = 50$ Hz :

$$
\Delta t = \frac{600}{50} = 12\ \text{s}
$$

- **Ligne 69** : `HR.append(60*freq[Sk.index(max(Sk))])`. `Sk.index(max(Sk))` donne l'indice du module maximal de la TFD sur la fenêtre ; `freq[...]` est la fréquence dominante $f_{dom}$ de la fenêtre (en Hz) ; `60*freq[...]` la convertit en **battements par minute** ; `HR.append(...)` ajoute cette fréquence cardiaque à la liste `HR`. La fonction `TFD` appelée est celle de la Q18, limitée à la bande cardiaque : sur le spectre complet, le maximum serait la composante continue de la Q17, à $f = 0$.
- **Lignes 70 et 71** : on fait glisser la fenêtre d'une seconde, soit $f_e = 50$ points :

```python
indDepart = indDepart + fe
indFin = indFin + fe
```

Remarque : la ligne 68 transmet `fe` à `TFD`, dont le second argument est la période `Te` (Q16). Pour que `freq` soit bien en hertz, il faut y lire `TFD(partSignal, 1/fe)`.

> [!PIEGE]
> Ne pas confondre fréquence cardiaque en bpm et fréquence du signal en Hz : la conversion est × 60 (1 Hz = 60 bpm).

### Q20
> [!INDICATION]
> Évaluer la fonction de Hann donnée aux trois points clés : début ($t=0$), milieu ($t = t[-1]/2$), fin ($t = t[-1]$). Quelles valeurs obtient-on ?

#### Solution

La fonction donnée vaut $h(0) = \frac{1}{2} - \frac{1}{2}\cos 0 = 0$, $h(T/2) = \frac{1}{2} - \frac{1}{2}\cos\pi = 1$ et $h(T) = \frac{1}{2} - \frac{1}{2}\cos 2\pi = 0$ (avec $T = t[-1]$) : c'est un **cosinus relevé**, nul aux deux extrémités de la fenêtre et maximal (égal à 1) au milieu.

**Il faut donc entourer la courbe en haut à droite du document réponse** : c'est la seule qui vaut 0 en $T_d$, monte à 1 au milieu de $[T_d, T_f]$ et redescend à 0 en $T_f$. Les trois autres sont exclues : celle en haut à gauche part de 1 et devient négative (cosinus), celle en bas à gauche est nulle aux bords mais devient négative (sinus), celle en bas à droite vaut 1/2 aux deux bords.

### Q21
> [!INDICATION]
> La fenêtre de Hann sert à pondérer la fenêtre extraite avant la TFD : où faut-il insérer l'appel à `Hann` dans le programme de la Q19 ? Quel effet sur les bords de la fenêtre et sur les lobes secondaires ?

#### Solution

Il faut multiplier chaque fenêtre extraite par la fenêtre de Hann **avant** d'appliquer la TFD, c'est-à-dire remplacer la ligne 67 par :

```python
partSignal = Hann(SignalFiltre[indDepart:indFin], fe)
freq, Sk = TFD(partSignal, fe)
```

La ligne 68 (TFD) et la suite du programme sont inchangées. Le fenêtrage atténue les valeurs aux bords de chaque fenêtre, ce qui réduit les lobes secondaires (fuites spectrales) de la TFD et améliore la précision de la fréquence dominante retenue, donc de la fréquence cardiaque mesurée.

> [!METHODE]
> Fenêtrage avant TFD : toute discontinuité aux bords de la fenêtre crée des lobes secondaires dans le spectre ; une fenêtre nulle aux bords (Hann) lisse ces discontinuités.

#### Compléments de cours — Partie II (filtrage, pics, TFD)

**Filtre passe-bas du premier ordre.** Équation différentielle $\frac{ds}{dt} + 2\pi f_c s = 2\pi f_c e$ ; discrétisée par les trapèzes à la période $T_e$, elle donne la récurrence $s_{k+1} = \frac{(1-G)s_k + G(e_{k+1}+e_k)}{1+G}$ avec $G = \pi f_c T_e = \pi f_c/f_e$ (Q12–Q13). Dans le programme de la Q19, `G = 0.628` correspond à $f_c = G f_e/\pi \approx 10$ Hz.

**Détection de pics.** Un pic local est un échantillon strictement supérieur à ses deux voisins, au-dessus d'un seuil (Q14). En cherchant le premier pic d'une fenêtre de 3 s (150 points à 50 Hz), puis en faisant repartir la fenêtre suivante de ce pic (Q15), on obtient les instants des battements successifs ; la fréquence cardiaque est $60/\bar{T}$ en bpm, où $\bar{T}$ est la période moyenne entre le premier et le dernier pic.

**Transformée de Fourier discrète.** Pour $N$ échantillons à la fréquence $f_e$ : $S(k) = \sum_{n=0}^{N-1} s_n e^{-2i\pi kn/N}$, $0 \le k < N$, aux fréquences $f_k = k f_e/N$ (Q16). Propriétés utiles : $S(0) = \sum s_n$ (composante continue, Q17) ; la fréquence cardiaque se lit au maximum de $|S(k)|$ dans la bande $[0{,}5 ; 3{,}67]$ Hz (Q18–Q19). **Fenêtrage** : la TFD d'une fenêtre rectangulaire présente des lobes secondaires ; multiplier la fenêtre par une fenêtre de Hann (nulle aux bords, 1 au centre, Q20) réduit ces fuites (Q21).

## Partie III — Partage des activités

Cette partie est une lecture de schéma relationnel et trois requêtes SQL (Q22–Q24). **Rappel de cours** : `SELECT ... FROM ... WHERE ...` filtre les lignes ; `JOIN t2 ON t1.cle = t2.cle` joint deux tables ; une sous-requête entre parenthèses peut être jointe comme une table (alias obligatoire) ; `UNION` entre deux `SELECT` concatène leurs résultats en éliminant les doublons. Ici, la table `amis` n'est pas orientée : le couple (A, B) n'apparaît qu'une fois, donc pour trouver tous les amis du membre 1 il faut les deux directions (membre1=1 ou membre2=1).

### Q22
> [!INDICATION]
> Sélectionner la colonne `Ida` de la table `activite` pour les lignes dont le propriétaire `Idm` vaut 1.

#### Solution

```sql
SELECT Ida FROM activite WHERE Idm = 1;
```

### Q23
> [!INDICATION]
> Filtrer `Idm = 1` et `Type = 'course'` ; la distance est en mètres et le temps en secondes, donc la vitesse en km/h s'obtient en multipliant le rapport Distance/Temps (m/s) par 3,6. Le kilométrage s'exprime en km (diviser par 1000).

#### Solution

```sql
SELECT Date, Distance/1000.0 AS Kilometrage_km, 3.6*Distance/Temps AS Vitesse_moyenne_km_h
FROM activite
WHERE Idm = 1 AND Type = 'course';
```

`Distance` et `Temps` sont des entiers : les constantes réelles `1000.0` et `3.6` évitent une division entière, qui tronquerait le résultat dans plusieurs systèmes (SQLite, PostgreSQL).

### Q24
> [!INDICATION]
> Décomposer la requête en blocs : que construit la sous-requête `amis1` (penser aux deux rôles possibles du membre 1 dans la table `amis`, et au rôle de `UNION`) ? Que fait la jointure `ON activite.idm = amis1.idam1` ? Que filtre le `WHERE` ?

> [!INDICATION]
> Conclure sur le résultat : quels `Ida` sont renvoyés ?

#### Solution

Instruction par instruction :

- `SELECT activite.Ida FROM activite` : on ne sélectionne que l'identifiant `Ida` des activités ;
- la sous-requête `(SELECT membre1 AS idam1 FROM amis WHERE membre2=1 UNION SELECT membre2 AS idam1 FROM amis WHERE membre1=1) AS amis1` construit la liste `idam1` des identifiants des **amis du membre 1** : la première branche prend les lignes où le membre 1 est `membre2` (l'ami est alors `membre1`), la seconde celles où il est `membre1` (l'ami est alors `membre2`) ; `UNION` élimine les doublons éventuels ;
- `JOIN ... ON activite.idm = amis1.idam1` : jointure entre `activite` et `amis1` sur le propriétaire de l'activité ; seules sont conservées les activités dont le propriétaire (`idm`) est un ami du membre 1 ;
- `WHERE Type='marche'` : filtre sur le type d'activité « marche ».

**La requête renvoie la liste des identifiants `Ida` des activités de type « marche » appartenant aux amis du membre 1.**

> [!METHODE]
> Relation symétrique non orientée (table `amis`) : pour obtenir tous les partenaires d'un membre, réunir par `UNION` les deux sélections (`membre1 = x` et `membre2 = x`), puis joindre.

#### Compléments de cours — Partie III (SQL)

**Modèle relationnel.** Table `activite(Ida, Idm, Date, Type, Distance, Temps, Fichier)` : `Ida` identifie l'activité, `Idm` son propriétaire, `Distance` en mètres, `Temps` en secondes. Table `amis(Idl, Membre1, Membre2)` : une ligne par lien d'amitié, sans doublon (si (A,B) existe, (B,A) n'existe pas).

**Requêtes utiles.** `SELECT ... WHERE ...` (Q22) ; expressions dans le `SELECT` (calcul de vitesse en km/h : $3{,}6 \times D/T$, Q23) ; jointure avec sous-requête et `UNION` pour une relation symétrique (Q24). L'alias de table (`AS amis1`) nomme la sous-requête pour la désigner dans le `ON` ; l'alias de colonne (`AS idam1`) donne le même nom à la colonne dans les deux branches de l'`UNION`.

## Bilan

**Méthodes à retenir** :

- **Parsing de trames textuelles** : `split('\n')` puis `split(',')`, suppression du `'$'` initial et du champ vide avant la somme de contrôle ; localisation d'une trame par boucle `while` renvoyant la longueur de la liste en cas d'absence (Q1–Q3) ;
- **Contrôle de validité** : champs non vides, coefficient de précision < 5, somme de contrôle = XOR des codes ASCII entre `$` et `*`, comparée en hexadécimal sans préfixe (Q4–Q6) ;
- **Conversions** : horaire `hhmmss.ss` → secondes ; angle `ddmm.mmmmm` → degrés + minutes/60, signé selon la direction (Q7–Q9) ;
- **Taille mémoire** : compter les octets par ligne (38 o ici), multiplier par la fréquence et la durée (136 800 o/h, ≈ 27 Mo pour 200 h), puis proposer le binaire (18 o/point → ≈ 13 Mo < 20 Mo) ou la compression (Q10–Q11) ;
- **Filtrage** : discrétisation par trapèzes d'un passe-bas du premier ordre, récurrence $s_{k+1} = \frac{(1-G)s_k + G(e_{k+1}+e_k)}{1+G}$, $G = \pi f_c/f_e$ (Q12–Q13) ;
- **Détection de pics** : fenêtre glissante de 3 s, premier pic supérieur aux voisins et au seuil ; fréquence cardiaque = 60/période moyenne en bpm (Q14–Q15) ;
- **TFD** : $S(k) = \sum s_n e^{-2i\pi kn/N}$ aux fréquences $k f_e/N$ ; $S(0)$ = somme des échantillons (composante continue) ; restriction à la bande cardiaque [0,5 ; 3,67] Hz ; fenêtre de 12 s glissant de 1 s ; fenêtrage de Hann pour réduire les lobes secondaires (Q16–Q21) ;
- **SQL** : `SELECT/WHERE`, calcul de vitesse $3{,}6 D/T$, jointure avec sous-requête `UNION` pour la relation d'amitié symétrique (Q22–Q24).

**Pré-requis à revoir** : chaînes et listes Python (`split`, slicing, `in`), `ord`/`hex` et XOR, tableaux numpy (`zeros`, `exp` complexe), méthode des trapèzes, définition de la TFD, fenêtrage, bases de données (jointure, sous-requête, `UNION`).

**Questions classiques transposables à d'autres sujets** : Q2 (recherche dans une liste de chaînes), Q6 (somme de contrôle XOR), Q7–Q8 (conversions d'unités), Q10–Q11 (taille mémoire texte vs binaire), Q12–Q13 (filtre passe-bas discrétisé), Q14–Q15 (détection de pics), Q16–Q18 (TFD et bande de fréquences), Q19 (fenêtre glissante), Q20–Q21 (fenêtrage de Hann), Q22–Q24 (SQL de base et relation symétrique).
