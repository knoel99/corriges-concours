# CCINP TSI — Informatique 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique d'informatique de la filière TSI, session 2015 (TSIIN07, durée 3 heures, calculatrices interdites, réponses à rendre sur un document réponse de 12 pages). Le sujet porte sur l'**acquisition et l'exploitation d'un déplacement à partir d'un récepteur GPS** : réception de trames NMEA 0183 de type GPRMC sur une liaison série RS-232C, enregistrement dans un fichier texte, extraction des champs (latitude, longitude, vitesse), stockage dans un tas binaire, puis lissage des vitesses, codage couleur et tracé du parcours sur une carte. Problématique annoncée : *comment afficher sur une carte le parcours d'un véhicule ainsi que sa vitesse moyenne à partir de la latitude, de la longitude et de la vitesse extraites de trames GPS ?*

**21 questions** en cinq parties :

- **Partie 1 — Acquisition des trames NMEA via une liaison série (Q1–Q6)** : décompte d'octets, débit RS-232C (bits start/stop), initialisation du port, caractère de fin de trame, lecture trame par trame (`lireTrame`), enregistrement dans un fichier texte en boucle infinie ;
- **Partie 2 — Exploitation du fichier de trames (Q7–Q11)** : recherche d'un caractère dans une chaîne, extraction du contenu entre `$` et `*`, indexation des champs à longueurs fixes, structure de la mesure `[latitude, longitude, vitesse]`, affichage console avec tabulations ;
- **Partie 3 — Structure avancée de données : tas binaire (Q12–Q14)** : implémentation tableau d'un tas-max, clé = vitesse, insertion avec remontée, accès au maximum ;
- **Partie 4 — Interface graphique (Q15–Q20)** : moyenne glissante sur 4 points, code couleur linéaire 0–255, tracé des points et segments colorés sur une carte ;
- **Partie 5 — Synthèse des activités (Q21)**.

**Langage retenu pour ce corrigé** : Python (le sujet autorise Python ou Scilab au choix, question par question) ; les spécificités Scilab (indexation commençant à 1) sont indiquées quand elles changent la réponse.

**Précision sur la source** : le fichier texte du sujet est une extraction sans OCR ; les noms propres (noms de fichier, de variables, de fonctions des tables 1, 2, 4 à 7, 10, 11 et des annexes) y sont illisibles. Les noms descriptifs utilisés ci-dessous remplacent ces blancs ; les fonctions des annexes 3 à 5 dont la description textuelle est lisible (`chr`, `ord`, `open`, `readline`, `write`, `close`, `mopen`, `mclose`…) sont celles du standard Python/Scilab. La limite est signalée dans la revue.

## Partie 1 — Acquisition des trames NMEA via une liaison série

### Q1
#### Solution
D'après l'annexe 1, les champs de l'exemple sont : latitude `4639.8232` au format `ddmm.mmmm` (9 caractères), complétée par l'orientation `N`/`S` (1 caractère), soit **10 octets** ; longitude `00021.6810` au format `dddmm.mmmm` (10 caractères), complétée par `E`/`W` (1 caractère), soit **11 octets** ; vitesse en nœuds `8.95`, soit **4 octets**. Les séparateurs (virgules) étant exclus du décompte :

$$\boxed{10 + 11 + 4 = 25 \text{ octets}}$$

### Q2
#### Solution
1. Sur le bus RS-232C, chaque octet est transmis sur 10 bits (1 bit de start + 8 bits de données + 1 bit de stop). Une trame de 76 caractères représente donc :

$$76 \times 10 = 760 \text{ bits}$$

$$\boxed{t = \frac{760}{57\,600} \approx 13{,}2 \times 10^{-3}\ \text{s} \approx 13{,}2\ \text{ms}}$$

2. Le décodeur émet une trame par seconde (fréquence de 1 Hz). La durée d'émission (≈ 13,2 ms) est très inférieure à la période d'émission (1 s) : le taux d'occupation du bus vaut environ $13{,}2/1000 \approx 1{,}32\,\%$.

$$\boxed{\text{Le débit de 57\,600 bauds est suffisant pour un traitement en temps réel.}}$$

### Q3
#### Solution
En Python, avec la bibliothèque de gestion de la liaison série (table 1), l'instruction qui initialise le port numéroté « 0 » à 57 600 bauds et stocke l'identifiant du port dans une variable est :

```python
port = serial.Serial(0, 57600)
```

(En Scilab, l'équivalent est l'appel de la fonction d'ouverture de port de la table 2 avec le port 0 et le débit 57 600, l'identifiant étant stocké dans la variable demandée.)

### Q4
#### Solution
1. D'après l'annexe 1, la trame se termine par deux caractères : `<CR>` (code 13) puis `<LF>` (code 10). Le **dernier caractère de la trame est donc `<LF>` (saut de ligne)**, dont le code ASCII décimal est :

$$\boxed{10}$$

2. D'après l'annexe 3, la fonction `chr(i)` retourne le caractère dont le code (ASCII pour $i \leq 127$) est l'entier `i`. Pour obtenir `<LF>` à partir de son code décimal :

```python
c = chr(10)   # c est le caractere <LF>
```

(`ord` est la fonction réciproque : `ord(c)` retourne le code.)

### Q5
#### Solution
Traduction en Python de l'algorithme de la table 3, avec la signature et la spécification en commentaire juste après la signature :

```python
def lireTrame(port):
    """
    Lit et retourne une trame GPRMC recue sur un port serie ouvert.
    Entree : port : identifiant du port serie (ouvert et initialise a 57600 bauds)
    Sortie : trame (str) : trame lue, terminee par <CR><LF>
    """
    trame = ""                   # trame <- chaine de caracteres vide
    lu = 0
    while lu != 10:              # 10 = code ASCII de <LF>, caractere de fin de trame (Q4)
        lu = ord(port.read(1))   # lire l'octet -> code du caractere
        trame = trame + chr(lu)  # ajouter le caractere correspondant en fin de trame
    print(trame)                 # Afficher(trame)
    return trame
```

Sous Python 3, `port.read(1)` retourne un objet `bytes` d'un octet : remplacer la lecture par `lu = port.read(1)[0]`.

Variante Scilab (même algorithme, `ascii` pour les conversions, `disp` pour l'affichage) :

```scilab
function trame = lireTrame(port)
    // Entree : port : identifiant du port serie ouvert
    // Sortie : trame : chaine lue, terminee par <CR><LF>
    trame = "";
    lu = 0;
    while lu <> 10 then
        lu = ascii(read(port, 1, 1));   // lire un caractere -> code
        trame = trame + ascii(lu);      // ajouter le caractere en fin de trame
    end
    disp(trame);
endfunction
```

### Q6
#### Solution
Programme principal en Python (le nom du fichier, imposé par l'énoncé, est noté `trames.txt`) :

```python
import serial

port = serial.Serial(0, 57600)   # initialisation du port serie (Q3)
f = open("trames.txt", "w")      # ouverture en ecriture : le fichier est vide s'il existait
while True:                      # boucle infinie : programme sans fin, arret par l'utilisateur
    trame = lireTrame(port)      # lecture d'une trame sur le port serie
    f.write(trame)               # enregistrement tel quel dans le fichier texte
```

Le mode `"w"` vide le fichier s'il existait déjà ; chaque trame est écrite telle qu'elle est reçue (elle se termine par `<CR><LF>`). Variante Scilab : boucle `while %t do ... end` avec `mopen("trames.txt", "w")`, `write(u, trame)` et `mclose(u)` en sortie.

## Partie 2 — Exploitation du fichier de trames

### Q7
#### Solution
1. Dans la version de la table 4, le **retour est placé à l'intérieur de la boucle de parcours** : la fonction conclut dès le premier caractère examiné et ne teste donc en pratique que le premier caractère de la chaîne. Elle échoue aux tests de validation dès que le caractère recherché est présent ailleurs qu'en première position.
2. Modification : supprimer le retour de l'intérieur de la boucle et ne conclure qu'après le parcours complet de la chaîne. En Python :

```python
def contient(ch, c):
    # retourne True si le caractere c est present dans la chaine ch
    i = 0
    while i < len(ch) and ch[i] != c:   # parcours complet de la chaine
        i = i + 1
    return i < len(ch)                  # conclusion DESORMAIS hors de la boucle
```

Les lignes modifiées sont la ligne du retour « absent » (déplacée en fin de fonction, après la boucle) et la condition de boucle ; les numéros exacts sont ceux de la table 4 du document réponse (image non extraite dans le texte source).

### Q8
#### Solution
Fonction qui retourne l'indice de la première occurrence d'un caractère :

```python
def indice(ch, c):
    """
    Retourne l'indice de la premiere occurrence du caractere c dans la chaine ch.
    Retourne -1 si c n'est pas present dans ch.
    """
    i = 0
    while i < len(ch) and ch[i] != c:
        i = i + 1
    if i == len(ch):
        return -1
    return i
```

**Choix et justification de la valeur de retour en cas d'absence : −1.** Les indices valides d'une chaîne Python sont les entiers positifs ou nuls ; −1 ne peut donc jamais désigner une position existante, ce qui rend le cas « absent » non ambigu. C'est la convention usuelle (méthode `str.find`). En Scilab (indexation à partir de 1), on convient par exemple de retourner 0 en cas d'absence.

### Q9
#### Solution
1. Conditions nécessaires et suffisantes pour que le contenu d'une trame soit extractible : la chaîne contient au moins un `$` et au moins un `*`, et la première occurrence de `*` est strictement postérieure à celle de `$` :

$$i_\text{\textdollar} = \mathrm{indice}(ch, '\text{\textdollar}') \neq -1$$

$$i_* = \mathrm{indice}(ch, '*') \neq -1$$

$$i_* > i_\text{\textdollar}$$

2. Implémentation de la fonction d'extraction (entrée `trame`, sortie `contenu`, chaîne vide si extraction impossible) :

```python
def extraireTrame(trame):
    """
    Extrait et retourne le contenu d'une trame situe strictement entre '$' et '*'.
    Entree : trame (str) : trame brute
    Sortie : contenu de la trame (str), ou chaine vide si extraction impossible
    """
    i = indice(trame, '$')
    j = indice(trame, '*')
    if i == -1 or j == -1 or j <= i:
        return ""
    return trame[i+1:j]
```

Vérification sur l'exemple de l'annexe 1 : `extraireTrame("$GPRMC,071139.988,A,4639.8232,N,00021.6810,E,8.95,184.14,141014,1.1,W,A*65\r\n")` retourne :

```text
GPRMC,071139.988,A,4639.8232,N,00021.6810,E,8.95,184.14,141014,1.1,W,A
```

avec `G` en position 0 en Python (position 1 en Scilab), comme annoncé dans l'énoncé.

### Q10
#### Solution
1. Index de début et de fin (inclus) des champs dans la trame extraite `GPRMC,071139.988,A,4639.8232,N,00021.6810,E,8.95,184.14,141014,1.1,W,A` :

| Champ | Python (index de début – fin) | Scilab (index de début – fin) |
|---|---|---|
| Latitude + orientation (`4639.8232,N`) | 19 – 29 | 20 – 30 |
| Longitude + orientation (`00021.6810,E`) | 31 – 42 | 32 – 43 |
| Vitesse (`8.95`) | 44 – 47 | 45 – 48 |

2. Fonction d'extraction de la mesure (hypothèse de l'énoncé : toutes les trames ont des champs de longueurs identiques) :

```python
def extraireMesure(trame):
    """
    Extrait la mesure [latitude, longitude, vitesse] d'une trame GPRMC brute.
    Entree : trame (str) : trame brute (contenant $ ... *)
    Sortie : liste [latitude, longitude, vitesse] de chaines, ou [] si impossible
    """
    t = extraireTrame(trame)
    if t == "":
        return []
    latitude  = t[19:30]   # "4639.8232,N"
    longitude = t[31:43]   # "00021.6810,E"
    vitesse   = t[44:48]   # "8.95"
    return [latitude, longitude, vitesse]
```

En Scilab, l'extraction se fait par `part(t, 20:30)`, `part(t, 32:43)`, `part(t, 45:48)` (indexation 1-based). L'autre méthode évoquée dans l'énoncé (comptage des séparateurs) s'adapte aux longueurs variables ; elle n'est pas retenue ici puisque l'énoncé fixe l'hypothèse de longueurs constantes.

### Q11
#### Solution
Programme principal d'affichage sur la console (Python) ; chaque ligne affichée est de la forme `latitude<TAB>longitude<TAB>vitesse` (les espaces du cadre du DR sont des tabulations) :

```python
f = open("trames.txt", "r")
ligne = f.readline()
while ligne != "":                        # parcours du fichier jusqu'a la fin
    mesure = extraireMesure(ligne)
    print(mesure[0] + "\t" + mesure[1] + "\t" + mesure[2])
    ligne = f.readline()
f.close()
```

Variante plus directe : `for ligne in f: ...`.

## Partie 3 — Structure avancée de données : tas binaire

### Q12
#### Solution
Dans la fonction de remontée de la table 7, ce sont les **lignes de comparaison des clés** qui sont modifiées : la comparaison porte désormais sur la vitesse, stockée à la position 2 du point en Python (position 3 en Scilab). Les lignes marquées d'un tiret dans le document réponse (lignes 4 et 7 en Python) sont barrées et réécrites :

```python
def remonter(tas, i):
    # i : index Python de l'element a remonter (index absolu = i + 1)
    # cle = vitesse = tas[k][2]
    while i > 0 and tas[i][2] > tas[(i-1)//2][2]:     # ligne modifiee : comparaison sur tas[...][2]
        tas[i], tas[(i-1)//2] = tas[(i-1)//2], tas[i]  # echange des elements entiers
        i = (i-1)//2
```

Seules les comparaisons de clés changent ; l'échange porte sur les éléments entiers (listes `[latitude, longitude, vitesse]`) et reste inchangé. En Scilab, la comparaison devient `tas(i)(3) > tas((i+1)/2)(3)` avec indexation 1-based et division entière pour le père.

### Q13
#### Solution
Fonction d'insertion d'un point GPS dans le tas binaire (tas-max sur la vitesse) :

```python
def inserer(tas, point):
    """
    Insere un point GPS dans le tas binaire (tas-max, cle = vitesse).
    Entree : tas : liste representant le tas (index 0 = racine en Python)
             point : [latitude, longitude, vitesse]
    """
    tas.append(point)           # insertion a la prochaine position libre
    remonter(tas, len(tas)-1)   # remontee pour retablir la propriete de tas
```

### Q14
#### Solution
1. Dans un tas-max, le maximum est à la racine de l'arbre ; la fonction retourne donc l'élément d'index 0 en Python (index 1 en Scilab), **sans modifier le tas** (pas de retrait, pas de remontée) :

```python
def pointPlusRapide(tas):
    # tas : tas binaire (tas-max) non vide ; cle = vitesse (position 2)
    return tas[0]
```

2. Complexité : l'accès à la racine d'un tableau se fait en temps constant :

$$\boxed{\text{complexité de l'extraction du maximum : } O(1)}$$

## Partie 4 — Interface graphique

### Q15
#### Solution
1. La moyenne glissante sur 4 points, centrée au point d'index absolu $i$, utilise les vitesses d'index absolus $i-2$, $i-1$, $i$ et $i+1$. Pour la table 8 (10 valeurs, index absolus de 1 à 10), il faut $i-2 \geq 1$ et $i+1 \leq 10$, soit :

$$\boxed{i \in [3\,;\,9] \text{ (index absolus)}}$$

2. Nombre de moyennes glissantes pour la table 8 :

$$\boxed{9 - 3 + 1 = 7}$$

3. Pour une liste de $n$ vitesses, $i$ varie de 3 à $n-1$, soit :

$$\boxed{n - 3 \text{ moyennes glissantes}}$$

### Q16
#### Solution
1. Pour la table 8 (10 vitesses) :

$$\boxed{\text{index\_i\_absolu\_début} = 3, \qquad \text{index\_i\_absolu\_fin} = 9}$$

(en général `index_i_absolu_fin = n - 1` pour une liste de $n$ vitesses).

2. La fenêtre interne dépend de $i$ :

$$\boxed{\text{index\_j\_absolu\_début} = i - 2, \qquad \text{index\_j\_absolu\_fin} = i + 1}$$

3. Lignes complétées de la table 9 :

```text
Som ← Som + vit[j]
Moy ← Som / 4
```

### Q17
#### Solution
Pour associer le code couleur 0 (vitesse la plus faible) et le code couleur 255 (vitesse la plus élevée), il faut effectuer dans la liste des vitesses lissées deux **parcours de recherche linéaire** :

- la recherche du **minimum** $v_{min}$ (→ code 0) ;
- la recherche du **maximum** $v_{max}$ (→ code 255).

### Q18
#### Solution
Le code couleur évolue linéairement de 0 en $v_{min}$ à 255 en $v_{max}$ : c'est la droite passant par $(v_{min}, 0)$ et $(v_{max}, 255)$ :

$$\boxed{c(v) = \frac{255\,(v - v_{min})}{v_{max} - v_{min}}}$$

arrondi à l'entier le plus proche (entier entre 0 et 255). Cas limite $v_{max} = v_{min}$ (division par zéro) : toutes les vitesses lissées sont identiques, on convient de leur attribuer le code 0.

### Q19
#### Solution
Implémentation en Python de la fonction de tracé, avec un **paramètre par défaut** pour distinguer le premier point (tracé en rouge, sans segment) des suivants (reliés au précédent par un segment dont la couleur est le code couleur du second point) :

```python
def tracerPointGPS(idCarte, point, precedent=None):
    """
    Trace un point GPS sur la carte et le relie au point precedent par un segment.
    Entrees : idCarte   : int, identifiant de la carte
              point     : [lat, lon, vitesse_lissee, code_couleur]
              precedent : point precedent, ou None (valeur par defaut) si premier point
    """
    if precedent is None:
        tracerPointRouge(idCarte, point[0], point[1])   # point de depart affiche en rouge
    else:
        tracerSegment(idCarte, precedent[0], precedent[1],
                      point[0], point[1], point[3])      # couleur = code couleur du 2nd point
```

`initCarte`, `afficherCarte`, `tracerPointRouge` et `tracerSegment` sont les fonctions de l'annexe 7 (noms textuels illisibles dans l'extraction : noms descriptifs adoptés). En Scilab, le paramètre par défaut est traité dans le corps de la fonction (test d'existence de l'argument).

### Q20
#### Solution
Programme principal (Python) : saisie à la console du nom du fichier de trames, du fichier image de la carte, de l'échelle et de l'origine, initialisation de la carte, tracé de tous les points, affichage :

```python
nomFichier = input("Nom du fichier de trames : ")
nomCarte   = input("Nom du fichier image de la carte : ")
echelle    = float(input("Echelle de la carte (pixel/m) : "))
lat0       = float(input("Latitude de l'origine : "))
lon0       = float(input("Longitude de l'origine : "))

points  = lirePointsLisses(nomFichier)   # liste de points [lat, lon, v_lissee, code_couleur] (table 11)
idCarte = initCarte(nomCarte, echelle, lat0, lon0)

precedent = None
for p in points:
    tracerPointGPS(idCarte, p, precedent)   # premier point en rouge, puis segments colores
    precedent = p

afficherCarte(idCarte)
```

La conversion degrés → mètres (1° de latitude = 111 199,233 m ; 1° de longitude = $111\,199{,}233 \cdot \cos(\text{latitude})$ m) est réalisée dans les fonctions de projection de l'annexe 7. `lirePointsLisses` est la fonction de la table 11 (nom textuel illisible : nom descriptif adopté) : elle lit le fichier de trames, calcule les vitesses lissées (moyenne glissante, avec les conventions de bord : premier point à vitesse lissée nulle, second point = moyenne des premier et troisième, dernier = avant-dernier) et le code couleur associé.

## Partie 5 — Synthèse des activités

### Q21
#### Solution
La problématique initiale — afficher sur une carte le parcours d'un véhicule et sa vitesse moyenne à partir des trames GPS — est résolue en enchaînant quatre traitements :

1. **Acquisition** (partie 1) : les trames GPRMC reçues à 1 Hz sur la liaison série RS-232C (57 600 bauds ; une trame de 76 caractères est émise en ≈ 13,2 ms, ce qui rend le temps réel possible) sont lues une à une par `lireTrame` et enregistrées telles quelles dans un fichier texte ;
2. **Exploitation** (partie 2) : le fichier est relu ligne à ligne ; chaque trame est découpée (contenu extrait entre `$` et `*`), et la mesure `[latitude, longitude, vitesse]` est extraite à partir des positions fixes des champs ; les latitudes/longitudes peuvent être converties en minutes d'angle signées (convention N/Est positifs) pour les calculs ;
3. **Stockage** (partie 3) : les points sont insérés dans un **tas binaire (tas-max)** dont la clé est la vitesse ;
4. **Affichage** (partie 4) : les vitesses sont lissées par moyenne glissante sur 4 points, un code couleur 0–255 leur est associé linéairement, et chaque point est tracé sur la carte en étant relié au précédent par un segment de couleur dépendant de la vitesse du second point. La **vitesse moyenne** du véhicule se calcule par la moyenne arithmétique des vitesses mesurées.

**Avantage du tas binaire** : l'accès au point de plus grande vitesse se fait en temps constant $O(1)$ (la racine est le maximum) et l'insertion en $O(\log n)$ ; sur une simple liste non triée, chaque recherche du maximum coûterait $O(n)$. Le tas binaire est donc pertinent dès que l'on consulte fréquemment la vitesse maximale (statistiques, alertes, point le plus rapide du parcours) tout en continuant à insérer de nouvelles mesures.

## Bilan

- **Liaison série RS-232C** : 1 octet = 10 bits (start + 8 données + stop) ; durée d'une trame de 76 caractères à 57 600 bauds : $760/57\,600 \approx 13{,}2$ ms, ce qui rend le traitement en temps réel possible à 1 trame/s (Q1–Q2).
- **Lecture/écriture de trames** : caractère de fin `<LF>` (code 10), `chr`/`ord` (annexe 3), boucle `while lu != 10`, fichier ouvert en mode `"w"` (vidé s'il existait) puis écrit en boucle infinie (Q3–Q6).
- **Chaînes de caractères** : recherche de première occurrence (indice, −1 si absent), extraction entre `$` et `*` (conditions $i_\text{\textdollar} \neq -1$, $i_* \neq -1$, $i_* > i_{\text{\textdollar}}$), indexation 0-based Python / 1-based Scilab, extraction par tranches `t[a:b]` (Q7–Q11).
- **Tas binaire (tas-max)** : tableau avec racine à l'index absolu 1, fils $2i$ et $2i+1$, père $i/2$ (division entière) ; remontée par échanges tant que la clé (ici la vitesse, position 2 en Python / 3 en Scilab) dépasse celle du père ; insertion = ajout en dernière position + remontée, en $O(\log n)$ ; maximum à la racine, lu en $O(1)$ (Q12–Q14).
- **Lissage et code couleur** : moyenne glissante sur 4 points centrée en $i$ (fenêtre $i-2$ à $i+1$) : $n-3$ moyennes pour $n$ vitesses ; code couleur linéaire $c(v) = 255(v-v_{min})/(v_{max}-v_{min})$ après recherche du min et du max (Q15–Q18).
- **Interface graphique** : initialisation de la carte (fichier image, échelle, origine), premier point en rouge puis segments colorés selon le code du second point, géré par un paramètre par défaut (Q19–Q20).
- **Limites** : noms de fonctions/fichiers des tables et annexes illisibles dans l'extraction texte (images) → noms descriptifs adoptés, méthode certaine ; signalé dans la revue.
