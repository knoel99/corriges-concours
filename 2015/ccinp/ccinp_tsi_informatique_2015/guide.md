# CCINP TSI — Informatique 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique d'informatique de la filière TSI, session 2015 (TSIIN07, durée 3 heures, calculatrices interdites, réponses à rendre sur un document réponse de 12 pages). Le sujet déroule une **chaîne complète de traitement de données GPS embarquées** : réception de trames NMEA 0183 (type GPRMC) sur liaison série RS-232C, enregistrement dans un fichier texte, extraction des champs (latitude, longitude, vitesse), stockage dans un tas binaire, lissage des vitesses, codage couleur, puis tracé du parcours sur une carte. Problématique annoncée : *comment afficher sur une carte le parcours d'un véhicule ainsi que sa vitesse moyenne à partir de la latitude, de la longitude et de la vitesse extraites de trames GPS ?*

**Découpage et notions mobilisées** — 21 questions en cinq parties :

- **Partie 1 — Acquisition des trames NMEA via une liaison série (Q1–Q6)** : codage RS-232C (bits de start/stop, bauds), structure de la trame GPRMC (annexe 1), table ASCII (annexe 2), conversions `chr`/`ord` (annexe 3), bibliothèque de liaison série (tables 1–2), lecture trame par trame, fichier texte et boucle infinie (annexes 4–5) ;
- **Partie 2 — Exploitation du fichier de trames (Q7–Q11)** : traitement de chaînes en Python/Scilab (annexe 6 : indexation 0-based vs 1-based, extraction de sous-chaînes), recherche de première occurrence, extraction entre `$` et `*`, indexation des champs, structure de données `[latitude, longitude, vitesse]` ;
- **Partie 3 — Tas binaire (Q12–Q14)** : arbre binaire parfait, propriété de tas, implémentation tableau (racine à l'index absolu 1, fils $2i$ et $2i+1$, père $i/2$), remontée, insertion, complexité ;
- **Partie 4 — Interface graphique (Q15–Q20)** : moyenne glissante sur 4 points, recherche de min/max, application linéaire pour un code couleur 0–255, API graphique (annexe 7 : initialisation de la carte, tracé de points et de segments), paramètres par défaut ;
- **Partie 5 — Synthèse (Q21)**.

**Difficulté et gestion du temps** : 3 h pour 21 questions, soit environ 8 minutes par question — l'épreuve est régulière, avec beaucoup de questions courtes de programmation ou de calcul direct. **Questions abordables à ne pas laisser passer** : Q1–Q2 (calculs immédiats), Q4 (lecture d'annexe), Q10 (indexation soignée), Q14 (complexité O(1)), Q15–Q16 (moyenne glissante), Q18 (formule linéaire). Les questions de code (Q5, Q6, Q8, Q9, Q11, Q13, Q19, Q20) demandent surtout de recopier proprement l'algorithme en respectant la signature et la spécification demandées.

**Langage retenu pour ce corrigé** : Python (le sujet autorise Python ou Scilab au choix, question par question) ; les variantes Scilab (indexation 1-based) sont indiquées quand elles changent la réponse.

**Limite de la source** : le fichier texte du sujet est une extraction sans OCR ; les noms propres des tables et annexes (fichier de trames, variables, fonctions des bibliothèques) y sont illisibles. Les noms descriptifs utilisés remplacent ces blancs ; la méthode, elle, est certaine. Voir la revue.

## Partie 1 — Acquisition des trames NMEA via une liaison série

Cette partie quantify la liaison série (Q1–Q2), puis fait écrire la lecture trame par trame (Q3–Q5) et le programme d'enregistrement (Q6). **Rappels de cours** : sur une liaison RS-232C, chaque octet est émis sur 10 bits (1 start + 8 données + 1 stop), et le débit en bauds est le nombre de bits transmis par seconde. Une trame NMEA 0183 de type GPRMC commence par `$GPRMC`, comporte 13 champs séparés par des virgules, une somme de contrôle précédée de `*`, et se termine par `<CR><LF>` (codes 13 et 10). Les fonctions `chr(i)` / `ord(c)` (annexe 3) convertissent entier ↔ caractère. Un fichier texte s'ouvre par `open(nom, mode)` : mode `"w"` pour écrire (le fichier est vidé s'il existe), `"r"` pour lire ; `readline()` lit une ligne, `write(s)` écrit, `close()` ferme.

### Q1
> [!INDICATION]
> Lire dans l'annexe 1 le format de chaque champ de l'exemple : `ddmm.mmmm` pour la latitude, `dddmm.mmmm` pour la longitude, plus le caractère d'orientation, et la vitesse en nœuds.

> [!INDICATION]
> Compter les caractères de l'exemple champ par champ, orientation comprise, sans les virgules (elles sont exclues du décompte).

#### Solution
D'après l'annexe 1, les champs de l'exemple sont : latitude `4639.8232` au format `ddmm.mmmm` (9 caractères), complétée par l'orientation `N`/`S` (1 caractère), soit **10 octets** ; longitude `00021.6810` au format `dddmm.mmmm` (10 caractères), complétée par `E`/`W` (1 caractère), soit **11 octets** ; vitesse en nœuds `8.95`, soit **4 octets**. Les séparateurs (virgules) étant exclus du décompte :

$$\boxed{10 + 11 + 4 = 25 \text{ octets}}$$

> [!METHODE]
> Pour décompter des octets dans une trame : prendre la trame exemple de l'annexe et compter les caractères champ par champ, sans les séparateurs.

### Q2
> [!INDICATION]
> Sur le bus RS-232C, combien de bits sont émis pour un octet (start + données + stop) ? La durée d'émission d'une trame est son nombre de bits divisé par le débit en bauds.

> [!INDICATION]
> Pour le temps réel : le récepteur émet une trame par seconde (1 Hz). Comparer la durée d'émission d'une trame à cette période de 1 s.

#### Solution
1. Chaque octet = 10 bits (1 start + 8 données + 1 stop). Une trame de 76 caractères représente :

$$76 \times 10 = 760 \text{ bits}$$

$$\boxed{t = \frac{760}{57\,600} \approx 13{,}2 \times 10^{-3}\ \text{s} \approx 13{,}2\ \text{ms}}$$

2. Le décodeur émet une trame par seconde. La durée d'émission (≈ 13,2 ms) est très inférieure à la période (1 s) : le taux d'occupation du bus vaut environ $13{,}2/1000 \approx 1{,}32\,\%$.

$$\boxed{\text{Le débit de 57\,600 bauds est suffisant pour un traitement en temps réel.}}$$

> [!PIEGE]
> Ne pas compter 8 bits par octet : les bits de start et de stop s'ajoutent, soit 10 bits par octet.

### Q3
> [!INDICATION]
> Consulter la table 1 (Python) : la fonction d'initialisation du port série prend le numéro du port et le débit ; stocker l'identifiant retourné dans la variable demandée.

#### Solution
En Python, avec la bibliothèque de gestion de la liaison série (table 1) :

```python
port = serial.Serial(0, 57600)   # port "0" a 57600 bauds ; identifiant stocke dans port
```

(En Scilab, l'équivalent est l'appel de la fonction d'ouverture de port de la table 2 avec le port 0 et le débit 57 600, l'identifiant étant stocké dans la variable demandée.)

> [!METHODE]
> Toujours stocker l'identifiant retourné par l'initialisation dans une variable : c'est lui que prennent ensuite toutes les fonctions de lecture/écriture sur le port.

### Q4
> [!INDICATION]
> Relire la fin de la trame dans l'annexe 1 : deux caractères `<CR><LF>` ; le dernier est `<LF>`. Chercher son code dans l'annexe 2 (table ASCII).

> [!INDICATION]
> Annexe 3 : quelle fonction fait correspondre à un entier son caractère (ASCII pour les codes ≤ 127) ?

#### Solution
1. La trame se termine par `<CR>` (code 13) puis `<LF>` (code 10) : le **dernier caractère est `<LF>` (saut de ligne)**, de code ASCII décimal :

$$\boxed{10}$$

2. D'après l'annexe 3, `chr(i)` retourne le caractère de code `i` :

```python
c = chr(10)   # c est le caractere <LF>
```

(`ord` est la réciproque : `ord(c)` donne le code.)

### Q5
> [!INDICATION]
> La table 3 boucle « tant que lu ≠ code du caractère de fin de trame » : utiliser le résultat de Q4 (code 10) et les fonctions `chr`/`ord` de l'annexe 3 ; la lecture d'un octet se fait par la fonction de lecture de la table 1.

> [!INDICATION]
> Ne pas oublier la spécification en commentaire juste après la signature (définition donnée dans l'énoncé), ni l'affichage avant le return.

#### Solution
Traduction en Python de l'algorithme de la table 3 :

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

Sous Python 3, `port.read(1)` retourne un `bytes` d'un octet : remplacer par `lu = port.read(1)[0]`.

Variante Scilab (même algorithme) :

```scilab
function trame = lireTrame(port)
    // Entree : port : identifiant du port serie ouvert
    // Sortie : trame : chaine lue, terminee par <CR><LF>
    trame = "";
    lu = 0;
    while lu <> 10 then
        lu = ascii(read(port, 1, 1));
        trame = trame + ascii(lu);
    end
    disp(trame);
endfunction
```

> [!PIEGE]
> La boucle s'arrête quand on vient de lire `<LF>` : la trame retournée contient donc aussi le `<CR><LF>` final (le caractère est ajouté avant le test suivant).

### Q6
> [!INDICATION]
> Ouvrir le fichier texte en mode écriture "w" (il est vidé s'il existait), puis boucler indéfiniment (`while True`) : lire une trame sur le port, l'écrire telle quelle dans le fichier.

#### Solution
Programme principal en Python (le nom du fichier, imposé par l'énoncé, est noté `trames.txt`) :

```python
import serial

port = serial.Serial(0, 57600)   # initialisation du port serie (Q3)
f = open("trames.txt", "w")      # ouverture en ecriture : fichier vide s'il existait
while True:                      # boucle infinie : arret uniquement par l'utilisateur
    trame = lireTrame(port)      # lecture d'une trame sur le port serie
    f.write(trame)               # enregistrement tel quel dans le fichier texte
```

Le mode `"w"` vide le fichier s'il existait déjà ; chaque trame est écrite telle qu'elle est reçue (elle se termine par `<CR><LF>`). Variante Scilab : boucle `while %t do ... end` avec `mopen("trames.txt", "w")`, `write(u, trame)` et `mclose(u)`.

> [!METHODE]
> « Programme sans fin » = `while True` (Python) ou `while %t` (Scilab) ; le fichier reste ouvert pendant toute la boucle et n'est fermé qu'à l'interruption.

## Partie 2 — Exploitation du fichier de trames

Cette partie fait écrire les fonctions de traitement de chaînes (Q7–Q9), l'extraction de la mesure à positions fixes (Q10) et le programme d'affichage (Q11). **Rappels de cours** (annexe 6) : en Python, les chaînes sont indexées à partir de 0 et la tranche `t[a:b]` exclut l'indice `b` ; en Scilab, indexation à partir de 1 et extraction par `part(t, a:b)`. Recherche linéaire d'un caractère : parcours avec une boucle, conclusion après la boucle. La trame extraite est le contenu strictement entre `$` et `*`.

### Q7
> [!INDICATION]
> Relire attentivement le corps de la table 4 : où se trouve le return ? Que se passe-t-il si le caractère recherché est présent, mais pas en première position ?

> [!INDICATION]
> Un test de présence doit parcourir toute la chaîne avant de conclure « absent » : le return « absent » doit être placé après la boucle.

#### Solution
1. La version de la table 4 comporte un **retour placé à l'intérieur de la boucle de parcours** : la fonction conclut dès le premier caractère examiné et ne teste en pratique que le premier caractère de la chaîne. Elle échoue aux tests de validation dès que le caractère est présent ailleurs qu'en première position.
2. Modification (numéros de lignes ceux de la table 4 du DR, image non extraite) : la ligne du retour « absent » est supprimée de l'intérieur de la boucle et réécrite en fin de fonction ; en Python :

```python
def contient(ch, c):
    # retourne True si le caractere c est present dans la chaine ch
    i = 0
    while i < len(ch) and ch[i] != c:   # parcours complet de la chaine
        i = i + 1
    return i < len(ch)                  # conclusion DESORMAIS hors de la boucle
```

> [!PIEGE]
> Erreur classique : `return False` (ou 0) à l'intérieur de la boucle « tant que » — la fonction ne regarde que le premier caractère.

### Q8
> [!INDICATION]
> Reprendre la boucle de parcours de Q7, mais retourner l'indice courant au lieu d'un booléen ; que renvoyer si la boucle atteint la fin de la chaîne sans avoir trouvé ?

> [!INDICATION]
> Choisir une valeur qui ne puisse jamais être un indice valide (les indices commencent à 0) et justifier ce choix.

#### Solution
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

**Choix et justification de −1** : les indices valides d'une chaîne Python sont les entiers $\geq 0$ ; −1 ne peut donc jamais désigner une position existante, le cas « absent » est non ambigu. C'est la convention usuelle (`str.find`). En Scilab (indexation à partir de 1), on convient par exemple de retourner 0 en cas d'absence.

> [!METHODE]
> Recherche linéaire : une boucle, une condition d'arrêt double (fin de chaîne ou caractère trouvé), une conclusion unique après la boucle.

### Q9
> [!INDICATION]
> Réutiliser `indice()` sur `'$'` et `'*'` : quelles conditions (présence + ordre) garantissent un contenu strictement entre les deux ?

> [!INDICATION]
> L'extraction est la tranche entre les deux positions : en Python `trame[i+1:j]` ; retourner une chaîne vide si les conditions ne sont pas remplies.

#### Solution
1. Conditions nécessaires et suffisantes : la chaîne contient au moins un `$` et au moins un `*`, et la première occurrence de `*` est strictement postérieure à celle de `$` :

$$i_\text{\textdollar} = \mathrm{indice}(ch, '\text{\textdollar}') \neq -1$$

$$i_* = \mathrm{indice}(ch, '*') \neq -1$$

$$i_* > i_\text{\textdollar}$$

2. Implémentation :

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

avec `G` en position 0 en Python (position 1 en Scilab), comme annoncé.

### Q10
> [!INDICATION]
> Compter les caractères de la trame extraite champ par champ (virgule comprise après chaque champ) pour trouver les index de début et de fin de la latitude (orientation comprise), de la longitude (orientation comprise) et de la vitesse.

> [!INDICATION]
> Attention aux conventions : en Python `t[a:b]` exclut `b` (fin incluse = b−1) et les index commencent à 0 ; en Scilab tout est décalé de +1.

#### Solution
1. Index de début et de fin (inclus) dans la trame extraite `GPRMC,071139.988,A,4639.8232,N,00021.6810,E,8.95,184.14,141014,1.1,W,A` :

| Champ | Python (début – fin) | Scilab (début – fin) |
|---|---|---|
| Latitude + orientation (`4639.8232,N`) | 19 – 29 | 20 – 30 |
| Longitude + orientation (`00021.6810,E`) | 31 – 42 | 32 – 43 |
| Vitesse (`8.95`) | 44 – 47 | 45 – 48 |

2. Fonction d'extraction de la mesure (hypothèse de l'énoncé : longueurs de champs identiques d'une trame à l'autre) :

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

En Scilab : `part(t, 20:30)`, `part(t, 32:43)`, `part(t, 45:48)`. L'autre méthode évoquée (comptage des séparateurs) s'adapte aux longueurs variables ; elle n'est pas retenue ici, l'énoncé fixant l'hypothèse de longueurs constantes.

> [!PIEGE]
> Ne pas oublier le caractère d'orientation (`N`/`S`, `E`/`W`) dans le champ latitude/longitude, et ne pas confondre indice de fin inclus (tableau) et indice exclu (tranche Python `t[a:b]`).

### Q11
> [!INDICATION]
> Relire le fichier ligne par ligne (`readline()` jusqu'à obtenir une chaîne vide), extraire la mesure de chaque ligne, et afficher les trois champs séparés par des tabulations `"\t"`.

#### Solution
Programme principal d'affichage (Python) ; chaque ligne de la console est de la forme `latitude<TAB>longitude<TAB>vitesse` :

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

> [!METHODE]
> Lecture d'un fichier texte ligne à ligne : `readline()` dans une boucle `while ligne != ""`, ou `for ligne in f` (itération directe sur le fichier).

## Partie 3 — Structure avancée de données : tas binaire

Cette partie fait stocker les points dans un tas binaire (tas-max) dont la clé est la vitesse (Q12–Q13) et accéder au maximum (Q14). **Rappels de cours** : un tas binaire est un arbre binaire **parfait** (tous les niveaux remplis, le dernier rempli de gauche à droite) vérifiant la **propriété de tas** (la clé d'un nœud est supérieure ou égale à celles de ses fils). Implémentation tableau : racine à l'index absolu 1 ; fils d'un nœud d'index absolu $i$ aux index $2i$ et $2i+1$ ; père du nœud $i>1$ à l'index $i/2$ (division entière). En Python (index 0-based), le nœud d'index absolu $i$ est à l'index $i-1$, son père à l'index $(i-1)//2$. Insertion : ajout à la prochaine position libre, puis **remontée** (échanges avec le père tant que la clé dépasse celle du père). Dans un tas-max, le maximum est à la racine.

### Q12
> [!INDICATION]
> Dans la table 7, quelles sont les lignes qui comparent les clés des éléments ? Remplacer la comparaison d'éléments entiers par la comparaison de la vitesse, position 2 en Python (position 3 en Scilab).

> [!INDICATION]
> L'échange, lui, porte sur les éléments entiers (les listes [lat, lon, vitesse]) : il ne change pas.

#### Solution
Les lignes de comparaison (lignes marquées d'un tiret dans le DR, lignes 4 et 7 en Python) sont barrées et réécrites avec l'indice de la clé :

```python
def remonter(tas, i):
    # i : index Python de l'element a remonter (index absolu = i + 1)
    # cle = vitesse = tas[k][2]
    while i > 0 and tas[i][2] > tas[(i-1)//2][2]:     # ligne modifiee : comparaison sur tas[...][2]
        tas[i], tas[(i-1)//2] = tas[(i-1)//2], tas[i]  # echange des elements entiers
        i = (i-1)//2
```

En Scilab (indexation 1-based, vitesse en position 3) : la comparaison devient `tas(i)(3) > tas((i+1)/2)(3)`, avec division entière pour l'index du père.

> [!PIEGE]
> On ne compare pas les listes entières (Python refuserait `<` entre listes de chaînes) : on compare la clé, c'est-à-dire la vitesse `tas[k][2]`.

### Q13
> [!INDICATION]
> Insérer le point à la prochaine position libre (dernier niveau, position la plus à gauche : `append`), puis appeler la fonction de remontée de la table 7 sur ce dernier élément.

#### Solution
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

> [!METHODE]
> Insertion dans un tas = ajout en dernière position + remontée : coût $O(\log n)$ (hauteur de l'arbre).

### Q14
> [!INDICATION]
> Propriété du tas-max : où se trouve le maximum ? La fonction ne modifie pas le tas : aucune remontée, aucun retrait.

> [!INDICATION]
> Complexité d'un accès direct à la racine d'un tableau ?

#### Solution
1. Le maximum est à la racine : la fonction retourne l'élément d'index 0 en Python (index 1 en Scilab), sans modifier le tas :

```python
def pointPlusRapide(tas):
    # tas : tas binaire (tas-max) non vide ; cle = vitesse (position 2)
    return tas[0]
```

2. Complexité : accès direct à la racine d'un tableau :

$$\boxed{O(1)}$$

> [!METHODE]
> Tas-max : accès au maximum en $O(1)$, insertion en $O(\log n)$ ; liste non triée : recherche du maximum en $O(n)$ à chaque consultation. C'est l'intérêt de la structure pour ce sujet.

## Partie 4 — Interface graphique

Cette partie fait calculer la moyenne glissante sur 4 points (Q15–Q16), associer un code couleur linéaire aux vitesses lissées (Q17–Q18), puis tracer le parcours sur une carte (Q19–Q20). **Rappels de cours** : moyenne glissante centrée en $i$ sur 4 points = moyenne des vitesses d'index $i-2$, $i-1$, $i$, $i+1$ ; pour $n$ vitesses, $i$ va de 3 à $n-1$ (index absolus), soit $n-3$ moyennes. Code couleur : entier de 0 à 255, linéaire en la vitesse, 0 pour le min et 255 pour le max (recherches de min et de max préalables). API graphique (annexe 7) : `initCarte(fichier image, échelle, latitude origine, longitude origine)` retourne un identifiant de carte ; `afficherCarte(id)` ; tracé d'un point rouge ; tracé d'un segment entre deux points avec une couleur 0–255 (255 par défaut). Conversion : 1° de latitude = 111 199,233 m ; 1° de longitude = $111\,199{,}233\cos(\text{latitude})$ m.

### Q15
> [!INDICATION]
> La moyenne centrée au point d'index absolu $i$ utilise les 4 vitesses d'index $i-2$, $i-1$, $i$, $i+1$. Quelles bornes pour $i$ avec des index absolus de 1 à 10 ?

> [!INDICATION]
> Compter les valeurs de $i$ entre ces bornes pour la table 8, puis généraliser à une liste de $n$ vitesses.

#### Solution
1. Il faut $i-2 \geq 1$ et $i+1 \leq 10$, soit :

$$\boxed{i \in [3\,;\,9] \text{ (index absolus)}}$$

2. Nombre de moyennes glissantes pour la table 8 :

$$\boxed{9 - 3 + 1 = 7}$$

3. Pour $n$ vitesses, $i$ varie de 3 à $n-1$ :

$$\boxed{n - 3 \text{ moyennes glissantes}}$$

### Q16
> [!INDICATION]
> `index_i_absolu_début` et `index_i_absolu_fin` sont les bornes trouvées en Q15 ; pour $j$, la fenêtre de 4 points dépend de $i$.

> [!INDICATION]
> Dans la boucle interne : accumuler `Som ← Som + vit[j]`, puis `Moy ← Som / 4` après la boucle interne.

#### Solution
1. Pour la table 8 (10 vitesses) :

$$\boxed{\text{index\_i\_absolu\_début} = 3, \qquad \text{index\_i\_absolu\_fin} = 9}$$

(en général `index_i_absolu_fin = n - 1` pour $n$ vitesses).

2. La fenêtre interne dépend de $i$ :

$$\boxed{\text{index\_j\_absolu\_début} = i - 2, \qquad \text{index\_j\_absolu\_fin} = i + 1}$$

3. Lignes complétées de la table 9 :

```text
Som ← Som + vit[j]
Moy ← Som / 4
```

### Q17
> [!INDICATION]
> Le code 0 est associé à la vitesse la plus faible, le 255 à la plus élevée : quelles opérations de recherche dans la liste des vitesses lissées faut-il faire au préalable ?

#### Solution
Il faut deux **parcours de recherche linéaire** dans la liste des vitesses lissées : la recherche du **minimum** $v_{min}$ (associé au code 0) et la recherche du **maximum** $v_{max}$ (associé au code 255).

### Q18
> [!INDICATION]
> Le code couleur est une fonction linéaire de la vitesse, nulle en $v_{min}$ et égale à 255 en $v_{max}$ : écrire la droite passant par ces deux points.

#### Solution
Par proportionnalité (échelle linéaire entre $(v_{min},0)$ et $(v_{max},255)$) :

$$\boxed{c(v) = \frac{255\,(v - v_{min})}{v_{max} - v_{min}}}$$

arrondi à l'entier le plus proche (entier entre 0 et 255). Cas limite $v_{max} = v_{min}$ (division par zéro) : toutes les vitesses lissées sont identiques, on convient de leur attribuer le code 0.

> [!PIEGE]
> Ne pas oublier de traiter le cas $v_{max} = v_{min}$ (division par zéro) ; ne pas inverser min et max (le code croît avec la vitesse).

### Q19
> [!INDICATION]
> Un paramètre par défaut (None) distingue le premier point (tracé en rouge, sans segment) des suivants (reliés au précédent par un segment coloré avec le code du second point).

> [!INDICATION]
> Appeler les fonctions de l'annexe 7 : point rouge pour le départ, segment avec couleur = code_couleur (position 3 du point) sinon.

#### Solution
Implémentation en Python (paramètre par défaut dans la signature) :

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

En Scilab, le paramètre par défaut est traité dans le corps de la fonction (test d'existence de l'argument). `tracerPointRouge` et `tracerSegment` sont les fonctions de l'annexe 7 (noms textuels illisibles dans l'extraction : noms descriptifs adoptés).

> [!METHODE]
> Paramètre par défaut = un seul code pour deux comportements (premier point vs suivants) : `def f(x, precedent=None)` puis `if precedent is None:`.

### Q20
> [!INDICATION]
> Saisir à la console le nom du fichier de trames, le nom de l'image de la carte, l'échelle et l'origine (latitude/longitude) ; initialiser la carte avec `initCarte` (annexe 7).

> [!INDICATION]
> Récupérer la liste des points lissés avec la fonction de la table 11, boucler en mémorisant le point précédent (passé à `tracerPointGPS`), puis afficher la carte.

#### Solution
Programme principal (Python) :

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

`lirePointsLisses` est la fonction de la table 11 (nom textuel illisible : nom descriptif adopté) : elle lit le fichier de trames, calcule les vitesses lissées (moyenne glissante, avec les conventions de bord : premier point à vitesse lissée nulle, second = moyenne des premier et troisième, dernier = avant-dernier) et le code couleur associé. La conversion degrés → mètres (1° de latitude = 111 199,233 m ; 1° de longitude = $111\,199{,}233\cos(\text{latitude})$ m) est réalisée dans les fonctions de projection de l'annexe 7.

## Partie 5 — Synthèse des activités

### Q21
> [!INDICATION]
> Reprendre la problématique initiale (afficher le parcours et la vitesse moyenne sur une carte) et énumérer, dans l'ordre, les traitements des parties 1 à 4 qui y répondent.

> [!INDICATION]
> Pour le tas binaire : comparer les coûts d'accès au maximum et d'insertion avec ceux d'une liste non triée.

#### Solution
La problématique est résolue en quatre étapes :

1. **Acquisition** (partie 1) : trames GPRMC reçues à 1 Hz sur RS-232C (57 600 bauds ; trame de 76 caractères émise en ≈ 13,2 ms, donc temps réel possible), lues par `lireTrame` et enregistrées telles quelles dans un fichier texte ;
2. **Exploitation** (partie 2) : relecture du fichier, extraction du contenu entre `$` et `*`, mesure `[latitude, longitude, vitesse]` extraite à positions fixes (conversion en minutes d'angle signées possible pour les calculs) ;
3. **Stockage** (partie 3) : insertion des points dans un **tas binaire (tas-max)** de clé = vitesse ;
4. **Affichage** (partie 4) : lissage par moyenne glissante sur 4 points, code couleur 0–255 linéaire, tracé du parcours sur la carte (premier point en rouge, segments colorés selon la vitesse du second point) ; la **vitesse moyenne** est la moyenne arithmétique des vitesses mesurées.

**Avantage du tas binaire** : accès au point de plus grande vitesse en $O(1)$ (la racine est le maximum) et insertion en $O(\log n)$, contre une recherche du maximum en $O(n)$ à chaque consultation sur une liste non triée. La structure est donc pertinente pour consulter fréquemment la vitesse maximale tout en insérant continûment de nouvelles mesures.

## Bilan

**Méthodes à retenir** :

- **Liaison série RS-232C** : 1 octet = 10 bits ; durée d'une trame = (nb caractères × 10)/débit ; temps réel si cette durée ≪ période d'émission (Q1–Q2 : 760 bits, ≈ 13,2 ms à 57 600 bauds, bus occupé à ≈ 1,3 % à 1 Hz).
- **Trames NMEA GPRMC** : `$GPRMC, ... *XX<CR><LF>` ; caractère de fin `<LF>` = code 10 ; conversions `chr`/`ord` (annexe 3) (Q3–Q5).
- **Fichiers texte** : `open(nom, "w")` vide le fichier existant, `readline()`/`write()`/`close()`, boucle infinie `while True` pour un programme sans fin (Q6, Q11).
- **Chaînes Python/Scilab** : indexation 0-based vs 1-based, tranche `t[a:b]` (Python, fin exclue) vs `part(t, a:b)` (Scilab) ; recherche de première occurrence avec retour −1 (Python) si absent ; extraction entre `$` et `*` si $i_\text{\textdollar} \neq -1$, $i_* \neq -1$, $i_* > i_{\text{\textdollar}}$ (Q7–Q10).
- **Tas binaire (tas-max)** : racine index absolu 1, fils $2i$, $2i+1$, père $i/2$ ; comparaison sur la clé (vitesse, position 2 Python / 3 Scilab) ; insertion = `append` + remontée en $O(\log n)$ ; maximum à la racine en $O(1)$ (Q12–Q14).
- **Moyenne glissante sur 4 points** : fenêtre $i-2..i+1$ centrée en $i$ ; $i \in [3, n-1]$, soit $n-3$ moyennes (Q15–Q16).
- **Code couleur** : min et max de la liste lissée, puis application linéaire $c(v) = 255(v-v_{min})/(v_{max}-v_{min})$ (Q17–Q18).
- **Carte graphique** : `initCarte` (image, échelle, origine), point de départ en rouge, segments colorés selon le code du second point, paramètre par défaut pour le premier point (Q19–Q20).

**Pré-requis à revoir** : liaison série et codage d'un octet, traitement de chaînes et indexation Python/Scilab, fichiers texte, arbres binaires et tas (implémentation tableau, remontée, complexités), moyenne glissante, proportionnalité.

**Questions classiques transposables à d'autres sujets** : Q2 (durée d'émission sur bus série), Q5 (lecture trame par trame avec caractère de fin), Q8–Q9 (recherche et extraction dans une chaîne), Q10 (indexation de champs à positions fixes), Q12–Q14 (tas binaire : clé dans une structure, insertion, accès au max), Q15–Q16 (moyenne glissante), Q18 (mise à l'échelle linéaire 0–255), Q19–Q20 (paramètre par défaut, tracé incrémental).

**Limites** : les noms propres des tables/annexes (fichier de trames, fonctions des bibliothèques, structure exacte du point lissé) sont des images non OCRisées dans l'extraction texte → noms descriptifs adoptés, méthode et réponses déductibles du texte ; la revue détaille ces limites. Aucune valeur de l'énoncé n'a été inventée.
