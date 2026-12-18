# CCINP PSI — Informatique 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 18/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f83aee404c54c9407935fb17852f4d2f010285bf#diff-1f9c207f967205fe2c2c3a4aff917ea6611ba487671cfdf14bf07c2480a370a2) |

## Présentation du sujet

Épreuve d'Informatique du concours CCINP, filière PSI, session 2021 (épreuve mutualisée avec E3A-Polytech, code PSI5IN, durée 3 h, calculatrices interdites). Le sujet est à traiter en **Python** (`from numpy import *` et `from matplotlib.pyplot import *` supposés). Il porte sur les **montres multisports** et comporte trois parties indépendantes et **24 questions** :

- **Partie I — Acquisition et traitement des données GPS (Q1 à Q11)** : découpage de trames NMEA 0183 (chaînes de caractères, `split`), localisation de la trame GPGGA, contrôle de validité (champs présents, coefficient de précision, somme de contrôle en XOR), conversion de l'horaire et des angles, taille mémoire du fichier d'une activité ;
- **Partie II — Acquisition du rythme cardiaque (Q12 à Q21)** : filtre passe-bas (équation différentielle, discrétisation par la méthode des trapèzes), détection de pics sur fenêtre glissante, transformée de Fourier discrète (TFD) et fenêtrage de Hann ;
- **Partie III — Partage des activités (Q22 à Q24)** : requêtes SQL sur une base à deux tables (`activite`, `amis`).

Le document réponse fournit des fonctions ou ébauches (`recupererGPGGA`, `testCS`, `recupDonnees`, `detectionPics`, `pulsationCardiaque`) et les quatre courbes de la Q20 ; l'énoncé donne le programme de la Q19 et la fonction `Hann`.

## Partie I — Acquisition et traitement des données GPS

### Q1
#### Solution

La fonction donnée sur le document réponse :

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

### Q2
#### Solution

```python
def indice_GPGGA(listeChaine):
    i = 0
    while i < len(listeChaine) and '$GPGGA' not in listeChaine[i]:
        i = i + 1
    return i
```

La boucle `while` avance tant que la ligne courante ne contient pas `'$GPGGA'` ; si aucune ligne ne convient, `i` atteint `len(listeChaine)`, et c'est cette longueur qui est renvoyée.

### Q3
#### Solution

```python
listeGPGGABrute = recupererGPGGA(donneesGPS)
```

### Q4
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

### Q5
#### Solution

Le coefficient de précision est le champ d'indice 8 :

```python
def testPrecision(trame):
    return float(trame[8]) < 5
```

`float(trame[8])` convertit la chaîne (par exemple `'2.61'`) en réel ; la fonction renvoie **True** si la précision est strictement inférieure à 5, **False** sinon (`'99.99'` donne False).

### Q6
#### Solution

Pour `trame = ['GPG', '*A0']` : `somme = trame[-1][1:] = 'A0'`, et la double boucle calcule le « ou exclusif » des codes ASCII des caractères de `'GPG'` :

$$
cs = \operatorname{ord}('G') \oplus \operatorname{ord}('P') \oplus \operatorname{ord}('G') = 71 \oplus 80 \oplus 71 = 80
$$

$$
csHex = \texttt{hex(80)[2:]} = \texttt{'50'}
$$

**`csHex` vaut `'50'`** et `testSC` renvoie **False**, car `'50' != 'A0'`.

### Q7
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
#### Solution

Les minutes d'angle occupent toujours les 8 derniers caractères (virgule comprise), les degrés le début de la chaîne (2 ou 3 caractères) :

```python
def convAngle(chAngle, chCard):
    degres = int(chAngle[:-8])
    minutes = float(chAngle[-8:])
    angle = degres + minutes/60
    if chCard == 'S' or chCard == 'E':
        angle = -angle
    return angle
```

Signes retenus (énoncé I.4) : Nord positif, Sud négatif ; Ouest positif, Est négatif. Application numérique :

$$
47 + \frac{54{,}68988}{60} = 47{,}911498°
$$

$$
1 + \frac{54{,}69147}{60} = 1{,}9115245°
$$

la longitude étant négative ici puisque la trame indique E.

### Q9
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
#### Solution

Une ligne du fichier (exemple `34108,47.911498,001.911526,0084.3,105\n`) compte, caractère par caractère : 5 (horaire) + 1 (virgule) + 9 (latitude) + 1 + 10 (longitude) + 1 + 6 (altitude) + 1 + 3 (fréquence cardiaque) + 1 (saut de ligne) = **38 octets** (codage ASCII, 1 octet par caractère). Une mesure par seconde, soit 3600 points par heure :

$$
3600 \times 38 = 136\,800\ \text{octets} \approx 1{,}4 \times 10^{5}\ \text{octets}
$$

soit environ **0,14 Mo par heure** (ordre de grandeur $10^{5}$ octets). Pour 200 h d'activités :

$$
200 \times 136\,800 = 27\,360\,000\ \text{octets} \approx 2{,}7 \times 10^{7}\ \text{octets} \approx 27\ \text{Mo}
$$

### Q11
#### Solution

Le stockage de 200 h en texte représente ≈ 27 Mo, ce qui dépasse les 20 Mo de la mémoire de la montre. **Proposition : enregistrer les données en binaire plutôt qu'en ASCII** — horaire (entier 32 bits : 4 o), latitude et longitude (entiers 32 bits, en millionièmes de degré, ce qui conserve les 6 décimales : 4 o chacun), altitude (entier 32 bits, en décimètres : 4 o), fréquence cardiaque (entier 16 bits : 2 o), soit 18 octets par point :

$$
200 \times 3600 \times 18 = 12\,960\,000\ \text{octets} \approx 13\ \text{Mo} < 20\ \text{Mo}
$$

La solution binaire suffit donc à tenir dans la mémoire disponible. On peut aussi compresser le fichier texte (type zip) ou augmenter la période d'échantillonnage.

## Partie II — Acquisition du rythme cardiaque

### Q12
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

### Q13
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

### Q15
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

### Q16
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

`exp` (numpy) accepte un complexe ; `abs` renvoie le module du complexe. La fonction renvoie la liste des fréquences $f_k = k f_e/N$ et la liste des modules $|S(k)|$, avec $S(k) = \sum_{n=0}^{N-1} s_n e^{-2i\pi kn/N}$. Complexité $O(N^2)$.

### Q17
#### Solution

$$
S(0) = \sum_{n=0}^{N-1} s_n\,e^{0} = \sum_{n=0}^{N-1} s_n
$$

Le signal PPG comporte une composante continue élevée (valeur quasi constante ≈ 300 sur la figure 1 : absorption par les tissus, flux veineux et partie constante du flux artériel), donc $|S(0)| \approx 300\,N$ : pour $N = 300$ échantillons (6 s à 50 Hz), $|S(0)| \approx 9 \times 10^{4}$. C'est la composante continue (fréquence nulle) qui explique le pic très élevé observé à $f = 0$ sur la figure 2 (environ $1{,}1 \times 10^{5}$ : un peu plus que $300\,N$, car les pics relèvent la valeur moyenne du signal au-dessus de 300).

### Q18
#### Solution

Les fréquences cardiaques retenues sont $[30 ; 220]$ bpm, soit $[0{,}5\ \text{Hz} ; 3{,}67\ \text{Hz}]$. On ne calcule $S(k)$ que pour les $k$ tels que $f_k = k f_e/N$ appartient à cet intervalle :

```python
def TFD(signal, Te):
    N = len(signal)
    fe = 1/Te
    fmin = 30/60     # 0,5 Hz
    fmax = 220/60    # 11/3 Hz environ 3,67 Hz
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

### Q19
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

### Q20
#### Solution

La fonction donnée vaut $h(0) = \frac{1}{2} - \frac{1}{2}\cos 0 = 0$, $h(T/2) = \frac{1}{2} - \frac{1}{2}\cos\pi = 1$ et $h(T) = \frac{1}{2} - \frac{1}{2}\cos 2\pi = 0$ (avec $T = t[-1]$) : c'est un **cosinus relevé**, nul aux deux extrémités de la fenêtre et maximal (égal à 1) au milieu.

**Il faut donc entourer la courbe en haut à droite du document réponse** : c'est la seule qui vaut 0 en $T_d$, monte à 1 au milieu de $[T_d, T_f]$ et redescend à 0 en $T_f$. Les trois autres sont exclues : celle en haut à gauche part de 1 et devient négative (cosinus), celle en bas à gauche est nulle aux bords mais devient négative (sinus), celle en bas à droite vaut 1/2 aux deux bords.

### Q21
#### Solution

Il faut multiplier chaque fenêtre extraite par la fenêtre de Hann **avant** d'appliquer la TFD, c'est-à-dire remplacer la ligne 67 par :

```python
partSignal = Hann(SignalFiltre[indDepart:indFin], fe)
freq, Sk = TFD(partSignal, fe)
```

La ligne 68 (TFD) et la suite du programme sont inchangées. Le fenêtrage atténue les valeurs aux bords de chaque fenêtre, ce qui réduit les lobes secondaires (fuites spectrales) de la TFD et améliore la précision de la fréquence dominante retenue, donc de la fréquence cardiaque mesurée.

## Partie III — Partage des activités

### Q22
#### Solution

```sql
SELECT Ida FROM activite WHERE Idm = 1;
```

### Q23
#### Solution

La distance est en mètres et la durée en secondes ; la vitesse moyenne en km/h vaut $3{,}6 \times \text{Distance}/\text{Temps}$ :

```sql
SELECT Date, Distance/1000.0 AS Kilometrage_km, 3.6*Distance/Temps AS Vitesse_moyenne_km_h
FROM activite
WHERE Idm = 1 AND Type = 'course';
```

`Distance` et `Temps` sont des entiers : les constantes réelles `1000.0` et `3.6` évitent une division entière, qui tronquerait le résultat dans plusieurs systèmes (SQLite, PostgreSQL).

### Q24
#### Solution

Instruction par instruction :

- `SELECT activite.Ida FROM activite` : on ne sélectionne que l'identifiant `Ida` des activités ;
- la sous-requête `(SELECT membre1 AS idam1 FROM amis WHERE membre2=1 UNION SELECT membre2 AS idam1 FROM amis WHERE membre1=1) AS amis1` construit la liste `idam1` des identifiants des **amis du membre 1** : la première branche prend les lignes où le membre 1 est `membre2` (l'ami est alors `membre1`), la seconde celles où il est `membre1` (l'ami est alors `membre2`) ; `UNION` élimine les doublons éventuels ;
- `JOIN ... ON activite.idm = amis1.idam1` : jointure entre `activite` et `amis1` sur le propriétaire de l'activité ; seules sont conservées les activités dont le propriétaire (`idm`) est un ami du membre 1 ;
- `WHERE Type='marche'` : filtre sur le type d'activité « marche ».

**La requête renvoie la liste des identifiants `Ida` des activités de type « marche » appartenant aux amis du membre 1.**

## Bilan

- **Partie I (GPS)** : découpage d'une chaîne multi-lignes (`split('\n')` puis `split(',')`, suppression du `'$'` et du champ vide précédant la somme de contrôle) ; localisation d'une trame par boucle `while` ; contrôles de validité (champs non vides, coefficient de précision < 5, somme de contrôle = XOR des codes ASCII entre `$` et `*`, exprimée en hexadécimal) ; conversions (horaire `hhmmss.ss` → secondes, degrés-minutes → degrés décimaux signés) ; taille mémoire d'un fichier texte ASCII (38 o/ligne → 136 800 o/h → ≈ 27 Mo pour 200 h) et passage en binaire (18 o/point → ≈ 13 Mo) pour tenir dans les 20 Mo de la montre.
- **Partie II (rythme cardiaque)** : discrétisation par la méthode des trapèzes d'un filtre passe-bas du premier ordre, donnant la récurrence $s_{k+1} = \frac{(1-G)s_k + G(e_{k+1}+e_k)}{1+G}$ avec $G = \pi f_c/f_e$ ; détection de pics sur des fenêtres glissantes de 3 s (150 points) ; TFD $S(k) = \sum_{n} s_n e^{-2i\pi kn/N}$ aux fréquences $f_k = k f_e/N$, le pic à $f=0$ provenant de la composante continue du signal ; restriction du spectre à $[0{,}5 ; 3{,}67]$ Hz (30–220 bpm) ; fenêtre de 12 s glissant de 1 s, fenêtrage de Hann (nul aux bords) pour limiter les lobes secondaires.
- **Partie III (SQL)** : `SELECT ... WHERE` simple, vitesse moyenne $3{,}6\,D/T$, jointure avec une sous-requête `UNION` pour exploiter la relation d'amitié symétrique.
