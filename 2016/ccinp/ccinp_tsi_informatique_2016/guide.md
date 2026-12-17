# CCINP TSI — Informatique 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique d'informatique de la filière TSI du concours CCINP, session 2016 (jeudi 5 mai 2016, 14 h – 17 h, durée **3 h** ; calculatrices autorisées). Les réponses se rédigent directement sur le Document Réponse ; le langage — **Python ou Scilab** — est choisi une fois pour toutes les questions. Dans ce corrigé, le langage retenu est **Python** ; les variantes Scilab sont données entre parenthèses lorsqu'elles diffèrent notablement.

Le sujet porte sur la **gestion informatique de déchetteries** d'un SIVOM : un pont-bascule muni d'un peson, des lecteurs RFID, des feux et des barrières commandés par un ordinateur industriel (MOXA), un ordinateur bureautique, et une gestion centralisée au SIVOM (base de données, facturation, statistiques). Quatre parties indépendantes, de proportions très inégales (répartition indicative du sujet : partie 1 : 9 %, partie 2 : 31 %, partie 3 : 34 %, partie 4 : 26 %), soit **25 questions** :

- **Partie 1 (Q1)** — étude du système : compléter l'algorithme de la tâche d'entrée `entreeUtilisateur()` (applicatif multitâche avec exclusion mutuelle) à partir des fonctions imposées ;
- **Partie 2 (Q2–Q10)** — authentification par lecteur RFID sur liaison série RS485 half duplex : structure de la trame et checksum (Ou Exclusif), programme d'interrogation du lecteur (pyserial / Serial Communication Toolbox), architecture 2-tiers client/serveur, tri par insertion (trace, variant de boucle, complexité) et recherche dichotomique (récursif / itératif, place en pile) ;
- **Partie 3 (Q11–Q19)** — bloc logiciel de traitement du signal intégré au peson : fréquence minimale d'échantillonnage (théorème de Shannon), signal synthétique (réponse indicielle d'un premier ordre + trois harmoniques), bruit gaussien (Box-Muller), produit de convolution d'un filtre RIF, coefficients d'un filtre gaussien ;
- **Partie 4 (Q20–Q25)** — base de données centralisée du SIVOM : flux entre déchetteries et SIVOM, modèle relationnel (clés primaires, clés étrangères, contrainte référentielle) et requêtes SQL (SELECT, INSERT, agrégats `count()`/`sum()`, alias, `GROUP BY`, `TIMESTAMP`).

**Gestion du temps** : 3 h pour 25 questions, soit environ 7 minutes par question en moyenne, mais les parties 2 et 3 concentrent 65 % des points — ne pas rester bloqué plus de quelques minutes sur une question (Q1, Q6, Q17 sont les plus longues). **Questions abordables à ne pas manquer** : Q2 (vérification du checksum par le calcul), Q5 (client/serveur), Q7–Q8 (variant et complexité), Q11 (Shannon), Q13–Q17 (formules et code directs), Q20, Q22–Q25 (SQL classique).

**Rappel de cours général** : en programmation embarquée, une ressource partagée (ici le pont-bascule) ne doit être accédée que si toutes les conditions de garde sont réunies — c'est le rôle de l'exclusion mutuelle ; côté réseau, une trame série comporte des délimiteurs et un octet de contrôle qui détecte les erreurs de transmission.

**Limite de la source** : le fichier texte du sujet est une extraction sans OCR ; les pages 10–11 et 14–15 (introduction de la partie 3, énoncés des Q11, Q18, Q19) et les figures des DT (notamment la figure 6 de DT4 détaillant la trame RFID octet par octet, et la figure 11 du fichier des badges) sont des images sans texte. Pour ces questions, la méthode est donnée et la réponse déductible du texte ; la limite est détaillée dans la revue.

## Partie 1 — Étude du système

Cette partie modélise le comportement de la tâche d'entrée sur le pont-bascule d'une déchetterie, dans un applicatif multitâche avec exclusion mutuelle. **Rappel de cours** : en exclusion mutuelle, l'accès à une ressource partagée est gardé par une condition portant sur l'état de la ressource (libre/occupée) et sur les autorisations (badge reconnu, capacité non atteinte) ; la séquence nominale s'obtient en déroulant le texte de l'énoncé étape par étape. Codages imposés : `commanderBarriere(numéro, ordre)` avec ordre 1 = « ouvrir », 0 = « fermer » ; `commanderFeu(numéro, couleur)` avec couleur 0 = « vert », 1 = « orange », 2 = « rouge » (le cas orange n'est pas traité ici).

### Q1
> [!INDICATION]
> Relire l'énoncé de la séquence de fonctionnement (étapes b, c, d) : quelles sont les trois conditions qui doivent être réunies pour ouvrir la barrière d'entrée ?

> [!INDICATION]
> La troisième condition porte sur l'état du pont-bascule : quelle fonction disponible teste la présence d'un véhicule sur le pont ?

> [!INDICATION]
> Dans le bloc « alors », dérouler les étapes b à d dans l'ordre : ouvrir la barrière 3, incrémenter le nombre d'usagers, attendre que le véhicule monte sur le pont, fermer la barrière, peser et mémoriser, passer le feu 5 au vert, attendre que le véhicule quitte le pont, repasser le feu 5 au rouge.

#### Solution

La troisième condition du test est que le pont-bascule ne soit pas occupé par un véhicule (en entrée ou en sortie) :

$$
\boxed{\text{condition complétée : } \texttt{NON détecterPrésencePontPesage()}}
$$

Le bloc « alors » déroule la séquence nominale b)–d) de l'énoncé :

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

> [!METHODE]
> Pour compléter un algorithme de commande embarquée : écrire d'abord la condition de garde complète (toutes les contraintes de l'énoncé), puis dérouler la séquence nominale dans l'ordre temporel, en n'appelant que les fonctions fournies, avec leurs codages exacts.

> [!PIEGE]
> Ne pas inverser les couleurs des feux : 0 = vert (autorisation de passer après la pesée), 2 = rouge (pont libéré). Ne pas oublier l'incrémentation du nombre d'usagers, qui conditionne la capacité (`nbUtilisateur < NbMax`).

## Partie 2 — Étude de l'authentification de l'utilisateur de la déchetterie

Cette partie étudie la chaîne d'authentification : lecture du badge par le lecteur RFID sur liaison série RS485, vérification de la trame reçue, recherche du badge dans le fichier des badges autorisés. **Rappels de cours** :

- **Liaison série asynchrone** : elle se paramètre par un débit (bauds), un nombre de bits de données, un nombre de bits de stop et une parité ; ici 19 200 bauds, 8 bits de données, 2 bits de stop, parité aucune (`'N'`). En Python (pyserial) : `serial.Serial(port, baudrate, bytesize=8, parity='N', stopbits=2)`, puis `open()`, `write(octets)`, `read(n)`, `close()`. En Scilab : `openserial(port, "19200, parity='N', bytesize=8, stopbits=2")`, `writeserial(h, buff)`, `readserial(h, n)`, `closeserial(h)`.
- **Contrôle d'erreur par checksum** : le checksum est le Ou Exclusif (XOR) des octets de contenu ; le XOR est associatif et commutatif, et son élément neutre est `00` — on peut donc accumuler `CS = CS ^ octet` dans une boucle. En Python `^` ; en Scilab `bitxor(a,b)`.
- **Architecture 2-tiers client/serveur** : le serveur héberge les données et reste à l'écoute en permanence ; c'est le client qui initie la communication (connexion, puis requête).
- **Tri par insertion** : à l'itération $i$, l'élément `tab[i]` est inséré à sa place dans `tab[1..i-1]` déjà trié, par décalages successifs ; un **variant de boucle** est un entier positif qui décroît strictement à chaque itération (il prouve la terminaison) ; la complexité se lit sur le pire des cas (tableau en ordre inverse : $\sum (i-1) = n(n-1)/2$ opérations, soit $O(n^2)$).
- **Recherche dichotomique** : dans un tableau **trié**, on compare l'élément cherché au milieu de l'intervalle de recherche et on ne conserve que la moitié pertinente ; chaque étape divise l'intervalle par deux, d'où une profondeur de récursion en $O(\log n)$ — la version récursive empile les appels (place mémoire $O(\log n)$), la version itérative n'utilise que des variables locales (place $O(1)$).

### Q2
> [!INDICATION]
> Une trame = délimiteur de début `AA` + octets de contenu + checksum + délimiteur de fin `BB` ; la remarque de DT4 dit que `AA` et `BB` sont exclus du calcul du checksum.

> [!INDICATION]
> Identifie chaque octet de `<AA|50|03|25|26|01|51|BB>` : l'adresse du lecteur est son identifiant `$50` ; `03` compte les octets qui suivent avant le checksum — combien y en a-t-il ?

> [!INDICATION]
> Le dernier octet de contenu (`51`) est le checksum : calcule le XOR de `50`, `03`, `25`, `26`, `01` bit à bit (figure 7 : `C = A^B`).

#### Solution

D'après le protocole du lecteur (DT4) : une trame comporte un octet de début `AA`, des octets de contenu, un octet de contrôle et un octet de fin `BB`, et « les octets de début de trame (hexa AA) et de fin de trame (hexa BB) ne sont pas pris en compte dans le calcul de l'octet de contrôle ». La trame se justifie octet par octet :

- `AA` : début de trame ; `BB` : fin de trame (exclus du checksum) ;
- `50` (hexadécimal) : adresse du lecteur, égale à son identifiant `$50` donné dans la configuration ;
- `03` : nombre d'octets de commande/données qui suivent avant le checksum — il y en a bien trois (`25`, `26`, `01`) ;
- `25`, `26`, `01` : octets de commande (code de la commande « lire le badge » et paramètres ; le détail octet par octet figure sur la figure 6 de DT4, image non extraite) ;
- `51` : checksum = Ou Exclusif de tous les octets situés entre `AA` et `BB`.

Vérification du XOR bit à bit :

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

> [!METHODE]
> Pour justifier un checksum XOR : poser le calcul bit à bit (ou octet par octet en hexadécimal) ; le XOR de deux octets se fait colonne par colonne sur les 8 bits.

### Q3
> [!INDICATION]
> La trame réponse est stockée dans `trameRéponseBadge[]` (indices à partir de 1) : que contient le 3e octet, et où se trouve l'octet de contrôle reçu ?

> [!INDICATION]
> Première boucle (`Pour i de 2 à Nb_octet+2`) : quels octets parcourt-elle, et pourquoi commencer à l'indice 2 (et pas 1) ?

> [!INDICATION]
> Seconde boucle (`Pour i de 5 à Nb_octet+2`) : à quoi sert l'exposant `j ← Nb_octet+2−i` dans `num_badge ← num_badge + trameRéponseBadge[i]*16^j` ? (penser au codage big endian : poids fort en premier.)

#### Solution

Commentaires de l'algorithme (indices commençant à 1), en s'attardant sur les deux itérations :

- `Nb_octet ← trameRéponseBadge[3]` : le 3e octet de la trame réponse indique le nombre d'octets de données (même rôle que l'octet `03` de la trame de commande) ;
- **première itération** (`Pour i de 2 à Nb_octet+2 inclus`) : `checksum ← checksum OUEX trameRéponseBadge[i]` recalcule l'octet de contrôle par XOR successif de tous les octets d'indices 2 à `Nb_octet+2`, c'est-à-dire de tous les octets situés entre le délimiteur `AA` (indice 1) et l'octet de contrôle : adresse, champ de longueur et données sont couverts, `AA` et `BB` exclus (remarque DT4). Le checksum est initialisé à `00`, élément neutre du XOR ;
- `si (checksum = trameRéponseBadge[3+Nb_octet])` : compare le checksum recalculé à l'octet de contrôle reçu, situé juste avant le délimiteur de fin `BB` (indice `3+Nb_octet`) ; l'égalité caractérise une communication intègre ;
- **seconde itération** (`Pour i de 5 à Nb_octet+2 inclus`) : reconstruit le numéro de badge à partir de ses octets (indices 5 à `Nb_octet+2`, l'octet d'indice 4 étant un octet de statut/commande) ; le codage est big endian (octet de poids fort en première position, d'après DT4) : l'exposant `j ← Nb_octet+2−i` décroît quand `i` croît, de sorte que `num_badge ← num_badge + trameRéponseBadge[i]*16^j` accorde la puissance de 16 la plus élevée au premier octet du badge — c'est bien la conversion big endian ;
- `sinon` : checksum incorrect, trame corrompue → affichage de « votre badge n'est pas reconnu ».

**Bilan de la question** : la première boucle vérifie l'intégrité de la trame (checksum recalculé sur les octets de contenu, délimiteurs exclus), la seconde extrait le numéro de badge par lecture big endian de ses octets.

> [!PIEGE]
> Ne pas inclure `AA` (indice 1) ni `BB` dans le calcul du checksum : la remarque de DT4 l'interdit explicitement. Ne pas confondre l'indice de l'octet de contrôle reçu (`3+Nb_octet`) avec la fin du tableau.

### Q4
> [!INDICATION]
> Constituer la trame de commande `Demande` comme une suite d'octets (en Python : `bytes([0xAA, 0x50, ...])`).

> [!INDICATION]
> Configurer la liaison avec les paramètres du lecteur (19 200 bauds, 8 bits, 2 bits de stop, parité 'N') sur le port `COM1`, ouvrir le canal, envoyer la trame, lire 10 octets de réponse.

> [!INDICATION]
> Reprendre la logique de Q3 en indices 0-based de Python : `reponse[2]` joue le rôle de `trameRéponseBadge[3]`, l'octet de contrôle est `reponse[2+Nb_octet]`, et les octets du badge commencent à l'indice 4.

#### Solution

Programme Python (liaison RS485 sur `COM1`) :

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

Variante Scilab (indices 1-based) :

```scilab
// les variables
Demande = [hex2dec("AA") hex2dec("50") hex2dec("03") hex2dec("25") ...
           hex2dec("26") hex2dec("01") hex2dec("51") hex2dec("BB")]
CS = 0
// configuration de la liaison (19200 bauds, 8 bits, parite N, 2 bits de stop)
Ser = openserial("COM1", "19200, parity='N', bytesize=8, stopbits=2")
// envoi de la requete
writeserial(Ser, Demande)
sleep(1000)
// reception de la reponse (10 octets)
reponse = readserial(Ser, 10)
// calcul du checksum : XOR des octets d'indices 2 a Nb_octet+2
Nb_octet = reponse(3)
for i = 2:Nb_octet+2
    CS = bitxor(CS, reponse(i))
end
// numero de badge si le checksum correspond
if CS == reponse(3+Nb_octet) then
    num_badge = 0
    for i = 5:Nb_octet+2
        j = Nb_octet+2-i
        num_badge = num_badge + reponse(i)*16^j
    end
    disp(num_badge)
else
    disp("votre badge n'est pas reconnu")
end
```

> [!METHODE]
> Toujours faire correspondre les indices du pseudo-langage (1-based) et ceux du langage cible (0-based en Python, 1-based en Scilab) avant d'écrire les boucles.

> [!PIEGE]
> En Python 3, `Ser.read(10)` renvoie un `bytes` dont les éléments sont des entiers : `CS ^= reponse[i]` fonctionne directement. Ne pas oublier `parity='N'` et `stopbits=2`, sinon la trame reçue est illisible.

### Q5
> [!INDICATION]
> Relire la remarque de DT6 : « un serveur est toujours à l'écoute ; un client initie la communication ». Qui initie la mise à jour nocturne du fichier des badges ?

> [!INDICATION]
> D'où vient le fichier des badges autorisés à jour ? (le SIVOM fournit à chaque déchetterie la liste des usagers autorisés, via l'ordinateur bureautique relié en ADSL). Qui héberge donc la donnée servie ?

#### Solution

Le fichier des badges autorisés est tenu à jour par la gestion centralisée du SIVOM, qui fournit à chaque déchetterie la liste des usagers autorisés ; cette liste arrive sur l'ordinateur bureautique (relié au SIVOM par ADSL), lequel la transmet à l'ordinateur industriel par la liaison Ethernet TCP/IP. C'est donc **l'ordinateur bureautique qui héberge la donnée à jour et joue le rôle de serveur** (à l'écoute en permanence), et **l'ordinateur industriel qui initie la communication la nuit pour aller chercher la mise à jour de son fichier** :

$$
\boxed{\text{ordinateur industriel (MOXA) : client ; ordinateur bureautique : serveur}}
$$

> [!METHODE]
> En architecture 2-tiers, repérer d'abord où résident les données servies : côté serveur. Ensuite, qui initie la communication : côté client (cohérent avec la remarque de DT6).

### Q6
> [!INDICATION]
> Exécuter l'algorithme pas à pas sur `[12020501, 12020508, 12020506, 12020502, 12020504]` : à l'itération `i`, `x = tab[i]` est inséré dans la partie triée `tab[1..i-1]` par décalages tant que `tab[j] > x`.

> [!INDICATION]
> Compter les déplacements (tours de la boucle Tant que) à chaque itération, et recopier le tableau après chaque itération externe.

> [!INDICATION]
> Une fois la trace obtenue, reconnaître l'algorithme classique et compléter sa spécification (fonction, entrée, sortie).

#### Solution

Trace de `travail_sur_tableau` sur les cinq premières valeurs de la figure 11 de DT6 (indices à partir de 1) :

| $i$ | Tours de la boucle Tant que (déplacements) | Tableau à la fin de l'itération |
|---|---|---|
| état initial | — | 12020501, 12020508, 12020506, 12020502, 12020504 |
| 2 | 0 | 12020501, 12020508, 12020506, 12020502, 12020504 |
| 3 | 1 | 12020501, 12020506, 12020508, 12020502, 12020504 |
| 4 | 2 | 12020501, 12020502, 12020506, 12020508, 12020504 |
| 5 | 2 | 12020501, 12020502, 12020504, 12020506, 12020508 |

(La ligne pré-remplie du Document Réponse — « 1 boucle », liste `12020501, 12020506, 12020508, …` — correspond à la première itération comportant un déplacement.)

Spécification complétée : fonction permettant de **trier par ordre croissant** le tableau `tab` ; entrée : `tab[]`, tableau contenant les valeurs des badges ; sortie : `tab[]` trié par ordre croissant (tri en place).

$$
\boxed{\texttt{travail\_sur\_tableau(tab)} \text{ : tri par insertion, trie } tab \text{ par ordre croissant}}
$$

> [!METHODE]
> Pour tracer un algorithme de tri : une ligne par itération de la boucle externe, en notant le nombre de décalages (tours de la boucle interne) et l'état du tableau.

> [!PIEGE]
> Ne pas confondre « nombre de tours de la boucle Tant que » (déplacements effectués) et « nombre d'évaluations de la condition » (un de plus, le test final étant faux).

### Q7
> [!INDICATION]
> Un variant de boucle est un entier positif qui décroît strictement à chaque itération. Quelle quantité vaut 0 quand la boucle doit s'arrêter (`i > n`) et diminue de 1 à chaque tour ?

#### Solution

Le variant de la boucle externe est **$n - i$** (ou, de manière équivalente, la variable $i$ elle-même) : à chaque itération, $i ← i+1$, donc $n-i$ est un entier qui décroît strictement de 1 en 1 et qui reste positif tant que la boucle tourne ($i \leq n$). La boucle s'arrête dès que $i > n$ ; comme $i$ part de 2, elle termine en au plus $n-1$ itérations :

$$
\boxed{\text{variant } n-i \geq 0 \text{, strictement décroissant } \Rightarrow \text{ la boucle externe termine toujours}}
$$

> [!METHODE]
> Preuve de terminaison d'une boucle `Tant que` : exhiber un variant — entier positif au départ, strictement décroissant à chaque itération.

### Q8
> [!INDICATION]
> La complexité se lit sur le pire des cas : quelle entrée initiale fait exécuter le maximum de décalages à la boucle interne ?

> [!INDICATION]
> À l'itération `i`, combien de décalages au pire ? Sommer de `i = 2` à `n`, et reconnaître la classe de complexité.

#### Solution

Dans le pire des cas (tableau initialement trié en ordre décroissant), la boucle interne exécute $i-1$ décalages à l'itération $i$ ; le nombre total d'opérations est :

$$
\sum_{i=2}^{n}(i-1) = \frac{n(n-1)}{2}
$$

$$
\boxed{\text{classe de complexité dans le pire des cas : quadratique, } O(n^2)}
$$

(Dans le meilleur des cas — tableau déjà trié — chaque test échoue aussitôt : complexité linéaire $O(n)$.)

> [!METHODE]
> Classes usuelles : $O(1)$ constante, $O(\log n)$ logarithmique, $O(n)$ linéaire, $O(n\log n)$ linéarithmique, $O(n^2)$ quadratique, $O(n^3)$ cubique. Ici, deux boucles imbriquées dépendant de $n$ → quadratique au pire.

### Q9
> [!INDICATION]
> Observer la structure de `recherche` : la fonction s'appelle elle-même sur un intervalle deux fois plus petit — quel algorithme classique reconnaît-on ?

> [!INDICATION]
> Quelles conditions doivent remplir `tab`, `m` et `n` pour que l'algorithme soit correct (penser à l'appel initial et aux indices commençant à 1) ?

#### Solution

**Particularité** : l'algorithme est **récursif** (la fonction s'appelle elle-même) ; c'est la **recherche dichotomique** dans un tableau trié : à chaque appel, l'intervalle $[m,n]$ est coupé en deux en $k = \lfloor (m+n)/2 \rfloor$, et l'appel récursif porte sur la moitié pertinente ($[k+1,n]$ si `tab[k] < x`, sinon $[m,k]$) ; le cas terminal $m = n$ teste l'unique élément restant.

**Précautions sur $m$ et $n$ à l'appel** : il faut $1 \leq m \leq n \leq \text{longueur}(tab)$ — appel initial `recherche(x, tab, 1, longueur(tab))` — et le tableau `tab` doit être **trié par ordre croissant** (condition de validité de la dichotomie ; c'est le rôle de `travail_sur_tableau`).

> [!METHODE]
> Dichotomie = couper l'intervalle de recherche en deux à chaque étape ; elle exige un tableau trié et des bornes cohérentes avec les indices du tableau.

### Q10
> [!INDICATION]
> Remplacer les appels récursifs par une boucle `Tant que (m < n)` qui met à jour `m` ou `n` exactement comme la version récursive ; en sortie, `m = n` et il suffit de tester `tab[m]`.

> [!INDICATION]
> Pour la place en pile : compter les contextes d'exécution empilés dans chaque version (profondeur de récursion vs variables locales).

#### Solution

Forme itérative (indices commençant à 1) :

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

> [!METHODE]
> Toute récursion « de queue » (un seul appel récursif par branche, en dernière position) se réécrit en boucle `Tant que` avec les mêmes mises à jour d'état : la version itérative économise la pile d'appels.

#### Compléments de cours — Partie 2 (liaison série, tri, recherche)

**Trame série et checksum.** Un protocole série robuste délimite ses trames (`AA`…`BB`) et détecte les erreurs par un octet de contrôle, ici le XOR de tous les octets de contenu (les délimiteurs sont exclus du calcul). Le XOR (`^` en Python, `bitxor` en Scilab) est associatif, commutatif, et `x ^ x = 0`, `x ^ 0 = x` : on accumule donc `CS = CS ^ octet` à partir de `CS = 0`. Le codage big endian signifie « octet de poids fort en premier » : la valeur se reconstruit en accordant à chaque octet un poids décroissant.

**pyserial (Python).** `serial.Serial(port, baudrate, bytesize, parity, stopbits)` construit le manipulateur ; `open()` / `isOpen()` / `close()` gèrent le canal ; `write(b)` envoie des octets ; `read(n)` lit `n` octets. Les paramètres doivent correspondre exactement à ceux du périphérique (ici 19 200 bauds, 8 bits, 2 bits de stop, parité aucune `'N'`).

**Client/serveur (2-tiers).** Le serveur héberge les données (ici le fichier des badges autorisés, reçu du SIVOM) et attend les requêtes ; le client initie la connexion et formule la requête (ici la demande de mise à jour nocturne du fichier de l'ordinateur industriel).

**Tri par insertion.** Invariant : après l'itération $i$, `tab[1..i]` est trié. La boucle interne décale les éléments plus grands que `x` d'une position vers la droite, puis insère `x` en `tab[j+1]`. Complexité : $O(n)$ au mieux (tableau trié), $O(n^2)$ au pire (tableau en ordre inverse). Terminaison : variant $n-i$.

**Recherche dichotomique.** Tableau trié obligatoire ; à chaque étape, comparaison au milieu `k = ⌊(m+n)/2⌋` et réduction de l'intervalle à une moitié. Nombre d'étapes : $O(\log n)$. La version récursive consomme de la pile d'appels (un cadre par appel, profondeur $O(\log n)$) ; la version itérative utilise un nombre constant de variables.

## Partie 3 — Étude du bloc logiciel de traitement du signal intégré au peson

Cette partie construit un signal de test pour le peson (réponse indicielle d'un premier ordre + harmoniques), lui ajoute un bruit gaussien, puis le filtre par convolution. **Rappels de cours** :

- **Théorème de Shannon** : pour échantillonner sans perte un signal contenant une fréquence maximale $f_{max}$, il faut $f_e \geq 2 f_{max}$ (sinon repliement de spectre).
- **Système du premier ordre** : réponse indicielle $s(t) = x_f(1 - e^{-t/\tau})$ ; gain statique $x_f$ (valeur finale), constante de temps $\tau$ (à $t = \tau$ : 63 % de $x_f$ ; à $t = 5\tau$ : 99,3 % ; temps de réponse à 5 % $\approx 3\tau$).
- **Loi normale et Box-Muller** : si $U_1, U_2 \sim \mathcal{U}([0,1])$, alors $\sigma\sqrt{-2\ln U_1}\cos(2\pi U_2) \sim \mathcal{N}(0, \sigma^2)$.
- **Filtre RIF et convolution** : $y_n = \sum_{k=0}^{N-1} h_k x_{n-k}$ ; si l'entrée n'existe qu'à partir de l'indice 0, la première sortie disponible est $y_{N-1}$ ; la sortie a donc $n_x - N + 1$ valeurs.
- **Filtre gaussien** : réponse impulsionnelle $f(t) = \frac{1}{\sigma\sqrt{2\pi}} e^{-t^2/(2\sigma^2)}$ ; les coefficients numériques s'obtiennent en échantillonnant $f$ sur une fenêtre centrée, puis en normalisant (somme = 1) pour conserver la valeur moyenne (gain 1 en continu).

### Q11
> [!INDICATION]
> La question porte sur la fréquence minimale d'échantillonnage : quel théorème relie $f_e$ et la fréquence maximale du signal ?

> [!INDICATION]
> Quelles sont les fréquences présentes dans $x_1$ ? (trois harmoniques données dans le texte : 10, 20 et 50 Hz).

#### Solution

(Énoncé de Q11 sur une page image du sujet ; la question porte sur la fréquence minimale d'échantillonnage.) D'après le **théorème de Shannon**, $f_e \geq 2 f_{max}$. Le signal $x_1$ comporte trois harmoniques, de fréquences $f_1 = 10$ Hz, $f_2 = 20$ Hz et $f_3 = 50$ Hz, donc $f_{max} = 50$ Hz :

$$
\boxed{f_{e,min} = 2 f_{max} = 2 \times 50 = 100 \text{ Hz}}
$$

La fréquence retenue en Q16 ($f_e = 500$ Hz) respecte largement Shannon (pas de repliement de spectre).

> [!METHODE]
> Shannon : $f_e \geq 2 f_{max}$ — toujours identifier la fréquence la plus élevée du signal avant d'échantillonner.

### Q12
> [!INDICATION]
> $s(t) = x_f(1 - e^{-t/\tau})$ est la réponse indicielle de quel type de système ? Quels sont les deux paramètres caractéristiques et leur définition (valeur finale, constante de temps) ?

> [!INDICATION]
> Interpréter numériquement : que vaut $s(\tau)/x_f$ ? $s(5\tau)/x_f$ ? Quel temps de réponse à 5 % en déduire ?

#### Solution

Le terme $s(t) = x_f(1 - e^{-t/\tau})$ est la réponse indicielle d'un **système du premier ordre** de gain statique $x_f$ et de constante de temps $\tau$ :

- $x_f = 5320$ est la **valeur finale** : $s(t) \to x_f$ quand $t \to \infty$ ; c'est la pleine échelle de la pesée (masse maximale mesurée par le peson) ;
- $\tau = 500$ ms est la **constante de temps** : à $t = \tau$, $s(\tau) = x_f(1-e^{-1}) \approx 0{,}63\,x_f$ (63 % de la valeur finale) ; le régime permanent est pratiquement atteint à $t = 5\tau = 2{,}5$ s ($s(5\tau) \approx 0{,}993\,x_f$), et le temps de réponse à 5 % vaut $t_{r5\%} \approx 3\tau = 1{,}5$ s. Graphiquement, $\tau$ est l'abscisse du point où la tangente à l'origine coupe l'asymptote $x_f$.

$$
\boxed{x_f = 5320 \text{ (valeur finale, pleine échelle) ; } \tau = 500 \text{ ms } (t_{r5\%} \approx 3\tau = 1{,}5 \text{ s})}
$$

> [!METHODE]
> Premier ordre : deux paramètres à retenir, le gain statique (valeur finale de la réponse à un échelon) et la constante de temps $\tau$ (63 % à $t = \tau$, 95 % à $3\tau$, 99 % à $5\tau$).

### Q13
> [!INDICATION]
> $x_1$ est la somme de la réponse indicielle et de trois sinusoïdes $a_i \sin(2\pi f_i t + \varphi_i)$ : assembler les trois termes avec les valeurs numériques de l'énoncé ($x_f = 5320$, $\tau = 0{,}5$ s, $a_i = 200$, $f_i = 10, 20, 50$ Hz, $\varphi_i = 0, \pi/3, \pi/5$).

#### Solution

Le signal $x_1$ est la somme de la réponse indicielle et des trois harmoniques $a_i \sin(2\pi f_i t + \varphi_i)$ (l'énoncé écrit $a_1 \sin(2\pi f_1 + \varphi_1)$, le facteur $t$ étant sous-entendu) :

$$
\boxed{x_1(t) = 5320\left(1 - e^{-t/0{,}5}\right) + 200\sin(2\pi \cdot 10\, t) + 200\sin\left(2\pi \cdot 20\, t + \frac{\pi}{3}\right) + 200\sin\left(2\pi \cdot 50\, t + \frac{\pi}{5}\right)}
$$

> [!PIEGE]
> Les arguments des sinus sont en **radians** et comportent le temps $t$ : $2\pi f_i t + \varphi_i$. Ne pas oublier la constante de temps en secondes ($\tau = 0{,}5$ s, pas 500).

### Q14
> [!INDICATION]
> Écrire la fonction `signal(t)` qui évalue l'expression de Q13 : utiliser `numpy.exp` et `numpy.sin`, et `numpy.pi` pour $\pi$.

#### Solution

```python
import numpy as np

def signal(t):
    return (5320 * (1 - np.exp(-t / 0.5))
            + 200 * np.sin(2*np.pi*10*t)
            + 200 * np.sin(2*np.pi*20*t + np.pi/3)
            + 200 * np.sin(2*np.pi*50*t + np.pi/5))
```

Variante Scilab :

```scilab
function x1 = signal(t)
    x1 = 5320*(1 - exp(-t/0.5)) + 200*sin(2*%pi*10*t) ...
         + 200*sin(2*%pi*20*t + %pi/3) + 200*sin(2*%pi*50*t + %pi/5)
endfunction
```

> [!METHODE]
> Une fonction de signal vectorielle avec `numpy` accepte aussi bien un scalaire qu'un tableau : elle pourra être évaluée directement sur tout le vecteur temps en Q16.

### Q15
> [!INDICATION]
> L'énoncé donne le théorème de Box-Muller : avec $U_1, U_2$ uniformes sur $[0,1]$, quelle combinaison produit une loi normale centrée d'écart-type $\sigma$ ?

> [!INDICATION]
> En Python, `random.random()` renvoie un flottant uniforme sur $[0,1]$ ; assembler la formule avec `math.sqrt`, `math.log`, `math.cos` et `math.pi`.

#### Solution

Le théorème de l'énoncé est la transformation de **Box-Muller** :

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

Variante Scilab :

```scilab
function bruit = bruitGauss(sigma)
    rand("uniform")          // U1, U2 uniformes sur [0,1]
    U1 = rand()
    U2 = rand()
    bruit = sigma * sqrt(-2*log(U1)) * cos(2*%pi*U2)
endfunction
```

> [!PIEGE]
> En Scilab, `rand("normal")` réglerait le générateur sur une loi normale : les $U_1, U_2$ de Box-Muller doivent rester **uniformes** (mode `"uniform"`, qui est le mode par défaut) — c'est la transformation qui produit la gaussienne. En Python, ne pas oublier que `log` est le logarithme népérien.

### Q16
> [!INDICATION]
> Nombre d'échantillons : $N = f_e T$ ; période d'échantillonnage $t_e = 1/f_e$ ; vecteur temps `t[k] = k*te`.

> [!INDICATION]
> Le signal bruité est $x_2 = x_1 + b$ avec $b = \text{ampbruit} \times \text{bruitGauss}(\sigma)$ : remplir `x2[k] = signal(t[k]) + ampbruit*bruitGauss(sigma)` dans la boucle, puis tracer.

#### Solution

$N = f_e T = 500 \times 5 = 2500$ échantillons, $t_e = 1/f_e$ :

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

Variante Scilab (indices 1-based, `t(k) = (k-1)*te`) :

```scilab
fe = 500; T = 5.0
N = int(T*fe); te = 1/fe
x2 = zeros(1, N); t = zeros(1, N)
ampbruit = 500; sigma = 0.3
for k = 1:N
    t(k) = (k-1)*te
    x2(k) = signal(t(k)) + ampbruit*bruitGauss(sigma)
end
plot(t, x2)
xlabel("temps [s]"); ylabel("signal de test x2 [kg]"); xgrid()
title("le signal de test")
```

> [!METHODE]
> Échantillonnage : $N = f_e T$, $t_e = 1/f_e$, `t[k] = k*t_e` — toujours vérifier que $f_e$ respecte Shannon (Q11) avant de simuler.

> [!PIEGE]
> Le bruit ajouté est mis à l'échelle par `ampbruit` (500) : l'écart-type effectif du bruit est `ampbruit*sigma` = 150, à comparer à l'amplitude des harmoniques (200) et à la pleine échelle (5320).

### Q17
> [!INDICATION]
> La définition est $y_n = \sum_{k=0}^{N-1} h_k x_{n-k}$, mais l'entrée n'existe qu'à partir de l'indice 0 : quelle est la première valeur de sortie calculable, et combien de valeurs `y` renvoie-t-on au total ?

> [!INDICATION]
> Dans la double boucle `for n in range(ny): for k in range(N)`, quel indice de `x` faut-il lire pour que `y[n]` représente $y_{n+N-1}$ ?

#### Solution

La première valeur de sortie est $y_{N-1}$ (il faut $N$ éléments d'entrée) : on renvoie $n_y = n_x - N + 1$ valeurs, `y[n]` représentant $y_{n+N-1}$ :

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

Variante Scilab (1-based : `y(n) = y(n) + H(k)*x(n+N-k)` pour `n = 1:ny`, `k = 1:N`) :

```scilab
function y = convolution(H, x)
    N = size(H, "*")
    nx = size(x, "*")
    ny = nx - N + 1
    y = zeros(1, ny)
    for n = 1:ny
        for k = 1:N
            y(n) = y(n) + H(k)*x(n + N - k)
        end
    end
endfunction
```

Complexité : deux boucles imbriquées, soit $O(n_x N)$ opérations.

> [!METHODE]
> Convolution discrète « causal » : la sortie démarre à l'indice $N-1$ ; retourner un tableau de $n_x - N + 1$ valeurs évite les effets de bord.

> [!PIEGE]
> Ne pas écrire `y[n] += H[k]*x[n-k]` avec `n` parcourant `range(ny)` : les indices négatifs de `x` poseraient problème (en Python, `x[-1]` renverrait le dernier élément, source d'erreur silencieuse).

### Q18
> [!INDICATION]
> (Énoncé sur page image ; d'après la section 3.3, il s'agit des coefficients du filtre gaussien $f(t) = \frac{1}{\sigma\sqrt{2\pi}} e^{-t^2/(2\sigma^2)}$.) Comment obtient-on des coefficients de filtre à partir d'une réponse impulsionnelle continue ?

> [!INDICATION]
> Échantillonner $f$ sur une fenêtre **centrée** en 0 : $t_k = (k - \frac{N-1}{2}) t_e$. Pourquoi normaliser ensuite (somme des coefficients = 1) ?

#### Solution

(Énoncé de Q18 sur une page image du sujet ; d'après la section 3.3.) On échantillonne $f$ aux instants centrés $t_k = (k - \frac{N-1}{2})\,t_e$, puis on normalise pour que la somme des coefficients vaille 1 (gain unité en continu, donc conservation de la valeur moyenne du signal) :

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

> [!METHODE]
> Coefficients d'un filtre à partir d'une réponse impulsionnelle analogique : échantillonnage $h_k = f(k t_e)$ (fenêtre centrée pour un filtre symétrique), puis normalisation $\sum h_k = 1$ pour un gain unité en continu.

### Q19
> [!INDICATION]
> (Énoncé sur page image ; la suite logique de la section 3.3 est le filtrage du signal bruité.) Quelle fonction de Q17 applique le produit de convolution avec les coefficients `H` ?

> [!INDICATION]
> `y[n]` correspond à l'instant `t[N-1+n]` : quelles tranches de `t` et de `y` faut-il tracer ensemble ?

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

> [!METHODE]
> Après convolution, la sortie `y` est décalée de $N-1$ échantillons par rapport à l'entrée : tracer `t[N-1:]` avec `y` pour avoir l'échelle de temps correcte.

#### Compléments de cours — Partie 3 (échantillonnage, bruit, filtrage)

**Échantillonnage et Shannon.** Un signal échantillonné à $f_e$ ne peut représenter que les fréquences $< f_e/2$ ; au-delà, les fréquences se replient (repliement). D'où la condition $f_e \geq 2 f_{max}$. Ici $f_{max} = 50$ Hz → $f_{e,min} = 100$ Hz ; la simulation utilise $f_e = 500$ Hz, largement suffisant. Le nombre d'échantillons d'une simulation de durée $T$ est $N = f_e T$, les instants étant $t_k = k t_e$ avec $t_e = 1/f_e$.

**Réponse indicielle du premier ordre.** Pour un échelon d'amplitude $E$, $s(t) = x_f(1 - e^{-t/\tau})$ avec $x_f = E \times$ gain statique. Propriétés : $s(\tau) = 0{,}632\,x_f$, $s(3\tau) = 0{,}95\,x_f$ (d'où $t_{r5\%} \approx 3\tau$), $s(5\tau) = 0{,}993\,x_f$ ; la tangente à l'origine coupe l'asymptote en $t = \tau$.

**Bruit de mesure et Box-Muller.** Les erreurs aléatoires de mesure sont modélisées par un bruit gaussien centré, de densité $p(x) = \frac{1}{\sigma\sqrt{2\pi}} e^{-x^2/(2\sigma^2)}$, où $\sigma$ est l'écart-type (incertitude type). Pour simuler : deux uniformes $U_1, U_2$ sur $[0,1]$ donnent une normale centrée réduite par $b = \sqrt{-2\ln U_1}\cos(2\pi U_2)$, à multiplier par $\sigma$ (transformation de Box-Muller). En Python : `random.random()` ; en Scilab : `rand()` en mode `"uniform"` (attention à ne pas laisser le mode `"normal"`, qui fausserait $U_1, U_2$).

**Convolution discrète et filtres RIF.** Un filtre à réponse impulsionnelle finie (RIF) de coefficients $h_0 … h_{N-1}$ calcule $y_n = \sum_{k=0}^{N-1} h_k x_{n-k}$ : la sortie à l'instant $n$ est une combinaison linéaire de l'entrée présente et des $N-1$ entrées passées. Si l'entrée n'est connue qu'à partir de l'indice 0, la première sortie calculable est $y_{N-1}$. Complexité : $O(n_x N)$.

**Filtre gaussien numérique.** Réponse impulsionnelle analogique $f(t) = \frac{1}{\sigma\sqrt{2\pi}} e^{-t^2/(2\sigma^2)}$ ; coefficients numériques par échantillonnage centré $h_k = f((k - \frac{N-1}{2}) t_e)$ puis normalisation $h_k \leftarrow h_k / \sum_j h_j$ (gain 1 en continu). C'est un filtre passe-bas qui lisse le bruit blanc (Q16) sans déphaser les basses fréquences.

## Partie 4 — Étude de la base de données du SIVOM

Cette partie modélise la base de données centralisée du SIVOM et l'interroge en SQL. **Rappels de cours** :

- **Modèle relationnel** : une entité = une table ; chaque table a une **clé primaire** (identifiant unique, ex. `IDDepot`) ; une **clé étrangère** référence la clé primaire d'une autre table (ex. `DEPOTS.Utilisateurs_IDUtilisateur` → `UTILISATEURS.IDUtilisateur`) ; la **contrainte d'intégrité référentielle** impose que toute valeur de clé étrangère existe dans la table référencée (sinon l'insertion/modification est rejetée).
- **SQL — lecture** : `SELECT attributs FROM table WHERE condition ORDER BY attribut` ; jointure : `FROM A JOIN B ON A.cle_etrangere = B.cle_primaire` ; agrégats : `COUNT(*)`, `SUM(attribut)` avec `GROUP BY attribut` et alias `AS nom`.
- **SQL — écriture** : `INSERT INTO table (colonnes) VALUES (valeurs)`.
- **Dates** : ici stockées sous forme d'entiers (secondes depuis le 1/1/1970) ; la fonction `TIMESTAMP('jj/mm/aaaa')` renvoie l'entier correspondant, ce qui permet de filtrer sur une période : `Date >= TIMESTAMP('01/01/2015') AND Date < TIMESTAMP('01/01/2016')`.

### Q20
> [!INDICATION]
> Relire la présentation du système : quels échanges ont lieu entre l'ordinateur bureautique d'une déchetterie et la gestion centralisée du SIVOM, à quelle fréquence, et dans quel sens ?

#### Solution

Deux flux traversent la liaison ADSL entre une déchetterie et le SIVOM :

- **déchetterie → SIVOM, une fois par jour en fin de journée** : les données de fonctionnement de la journée enregistrées dans la base « locale » (pour chaque dépôt : usager, date, masse en kg, type de déchet ; statistiques de fréquentation), envoyées vers la gestion centralisée ;
- **SIVOM → déchetterie, périodiquement (mise à jour nocturne lors de la fermeture)** : la liste, transmise sous forme de fichier, des usagers autorisés à déposer dans la déchetterie (fichier des badges autorisés de la partie 2).

> [!METHODE]
> Pour les flux d'un système : lister chaque échange avec son **sens**, son **contenu** et sa **fréquence** (périodicité).

### Q21
> [!INDICATION]
> Un dépôt est caractérisé par sa date, son type et sa masse, et est réalisé par un usager dans une déchetterie : quelles clés étrangères faut-il ajouter à DEPOTS ?

> [!INDICATION]
> Une déchetterie a un identifiant, un nom, une rue, une commune, un téléphone, un responsable, une heure de synchronisation : compléter DECHETTERIES, et relier la commune à la table COMMUNES par clé étrangère.

> [!INDICATION]
> Recenser les clés primaires de toutes les tables du schéma et toutes les clés étrangères (celles déjà dessinées + celles à ajouter).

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

- **Identifiants (clés primaires)** : `DEPOTS.IDDepot` et `DECHETTERIES.IDDechetterie` (les autres tables ont déjà leur clé primaire : `UTILISATEURS.IDUtilisateur`, `COMMUNES.IDCommune`, `FACTURES_COMMUNES.IDFacturesCommunes`, `FACTURES_ARTISAN.IDFacturesArtisan`) ;
- **clés étrangères** : `DEPOTS.Utilisateurs_IDUtilisateur` → `UTILISATEURS.IDUtilisateur` et `DEPOTS.Dechetteries_IDDechetterie` → `DECHETTERIES.IDDechetterie` (un dépôt est réalisé par un usager dans une déchetterie), `DECHETTERIES.Communes_IDCommunes` → `COMMUNES.IDCommune`, ainsi que les clés étrangères déjà présentes : `UTILISATEURS.Communes_IDCommunes`, `FACTURES_COMMUNES.Communes_IDCommunes`, `FACTURES_ARTISAN.Utilsateurs_IDUtilisateurs`.

> [!METHODE]
> Modéliser une association « un dépôt est réalisé par un usager dans une déchetterie » : deux clés étrangères dans la table DEPOTS, une vers chaque table.

> [!PIEGE]
> Ne pas oublier de donner un **identifiant (clé primaire)** à chaque nouvelle entité ; une clé étrangère pointe toujours vers une clé primaire.

### Q22
> [!INDICATION]
> Sélectionner NOM, Prénom, Mail dans UTILISATEURS, avec la condition `Artisan = 'oui'` (attribut booléen de la table).

> [!INDICATION]
> Appliquer le filtre sur le contenu partiel fourni : quelles lignes ont `Artisan = 'oui'` ?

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

> [!METHODE]
> Requête de projection + sélection : `SELECT` les attributs utiles, `WHERE` la condition ; le résultat se déduit du contenu de table fourni.

### Q23
> [!INDICATION]
> Quelle contrainte référentielle porte sur `UTILISATEURS.Communes_IDCommunes` ? Que faut-il vérifier avant d'insérer une ligne avec `IDCommune = 15` ?

> [!INDICATION]
> Écrire le `INSERT INTO ... VALUES (...)` avec toutes les colonnes de la table ; M. DUPONT est autorisé (`'oui'`) et non artisan (`'non'`).

#### Solution

**Contrainte référentielle** : `UTILISATEURS.Communes_IDCommunes` est une clé étrangère référençant `COMMUNES.IDCommune` ; pour insérer M. DUPONT avec `IDCommune = 15`, il faut donc que **la commune 15 (VILLENEUVE SUR YONNE, code postal 89500) existe préalablement dans la table COMMUNES**, sinon l'insertion est rejetée par la contrainte d'intégrité référentielle.

```sql
INSERT INTO UTILISATEURS
    (IDUtilisateur, Communes_IDCommunes, NOM, Prénom, Rue, Tel, Mail, Autorisation, Artisan)
VALUES
    (121, 15, 'DUPONT', 'Christian', 'rue de la poste', NULL, NULL, 'oui', 'non');
```

(`121` : identifiant choisi hors des valeurs de l'extrait ; `Tel` et `Mail` non fournis → `NULL`.)

> [!METHODE]
> Intégrité référentielle : on ne peut insérer une ligne que si les valeurs de ses clés étrangères existent déjà dans les tables référencées — c'est ce qui garantit la cohérence de la base.

> [!PIEGE]
> Ne pas oublier les deux attributs booléens `Autorisation` et `Artisan` (ici `'oui'` et `'non'`), et ne pas inverser la contrainte : c'est la **commune** qui doit exister, pas l'inverse.

### Q24
> [!INDICATION]
> Joindre UTILISATEURS et COMMUNES (clé étrangère `Communes_IDCommunes`), filtrer sur la commune de SENS et sur `Autorisation = 'oui'`, trier par ordre alphabétique (`ORDER BY NOM`).

> [!INDICATION]
> Appliquer les filtres au contenu partiel : quelles lignes de SENS (`IDCommune` 12) ont `Autorisation = 'oui'` ?

#### Solution

```sql
SELECT U.NOM, U.Prénom, U.Mail
FROM UTILISATEURS U
JOIN COMMUNES C ON U.Communes_IDCommunes = C.IDCommune
WHERE C.Nom = 'SENS' AND U.Autorisation = 'oui'
ORDER BY U.NOM;
```

Résultat (SENS = `IDCommune` 12) :

| NOM | Prénom | Mail |
|---|---|---|
| DUPOND | Jean | Jean.dupond@mail.fr |
| PIERRE | Daniel | Daniel.pierre@mail.fr |

(LAPIERRE Michel habite SENS mais a `Autorisation = 'non'` : exclu. DURAND Daniel habite JOIGNY, commune 78 : exclu.)

> [!METHODE]
> Jointure + double filtre + tri : `JOIN ... ON`, `WHERE` sur la table jointe et sur l'attribut booléen, `ORDER BY` pour l'ordre alphabétique.

### Q25
> [!INDICATION]
> Agrégats par déchetterie : `GROUP BY Dechetteries_IDDechetterie`, `COUNT(*) AS nbDepotVert`, `SUM(Masse) AS masseTotaleVert` ; filtrer sur `Type = 'vert'` et sur l'année 2015 avec `TIMESTAMP`.

> [!INDICATION]
> La recette de la valorisation : par tonne, revente 60 € − frais 50 € = 10 €/t ; la masse étant en kg, diviser par 1000 pour passer en tonnes. Alias `recette`.

#### Solution

Pour chaque déchetterie, sur l'année 2015, avec les alias demandés ; la masse étant en kg, on passe en tonnes (÷ 1000), et la valorisation rapporte 10 € par tonne de déchet « vert » (revente 60 € − frais de collecte 50 €) :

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

`masseTotaleVert` est exprimée en kg et `recette` en euros. (Si l'on entend par « recette » la revente seule, remplacer `(60 - 50)` par `60` : 60 €/t.)

> [!METHODE]
> Requête d'agrégation : `SELECT` avec `COUNT`/`SUM` + alias, `WHERE` pour les filtres (type, période via `TIMESTAMP`), `GROUP BY` pour le regroupement par déchetterie.

> [!PIEGE]
> Filtrer l'année 2015 avec `Date >= TIMESTAMP('01/01/2015') AND Date < TIMESTAMP('01/01/2016')` (borne supérieure exclue, sinon le 1er janvier 2016 serait inclus) ; ne pas oublier la conversion kg → tonnes (÷ 1000) pour la recette en €/t.

#### Compléments de cours — Partie 4 (modèle relationnel et SQL)

**Clés et intégrité référentielle.** Chaque table possède une clé primaire (identifiant unique). Une clé étrangère d'une table A vers une table B pointe sur la clé primaire de B ; la contrainte d'intégrité référentielle interdit toute valeur de clé étrangère absente de B (les insertions et mises à jour sont alors rejetées). C'est elle qui oblige, en Q23, à ce que la commune 15 existe dans COMMUNES avant d'y rattacher M. DUPONT.

**Requêtes de lecture.** `SELECT ... FROM ... WHERE ... ORDER BY ...` ; jointure explicite `A JOIN B ON A.fk = B.pk` ; tri alphabétique par `ORDER BY colonne` (croissant par défaut). Les agrégats `COUNT(*)`, `SUM(colonne)` se combinent avec `GROUP BY colonne` pour des statistiques par groupe (ici par déchetterie), et prennent un alias avec `AS`.

**Requêtes d'écriture.** `INSERT INTO table (colonne1, ..., colonneN) VALUES (valeur1, ..., valeurN)` ; les colonnes omises prennent leur valeur par défaut (souvent `NULL`).

**Dates en entier.** Une date stockée comme nombre de secondes depuis le 1/1/1970 se filtre par comparaison d'entiers après conversion avec `TIMESTAMP('jj/mm/aaaa')` ; une période [début, fin[ s'écrit `Date >= TIMESTAMP('01/01/2015') AND Date < TIMESTAMP('01/01/2016')`.

## Bilan

**Méthodes à retenir** :

- **Commande embarquée (Q1)** : condition de garde complète sur la ressource partagée (exclusion mutuelle), puis séquence nominale déroulée dans l'ordre temporel avec les fonctions et codages imposés (barrière : 1 = ouvrir, 0 = fermer ; feu : 0 = vert, 2 = rouge).
- **Protocole série (Q2–Q4)** : trame = `AA` + contenu + checksum + `BB` ; checksum = XOR des octets de contenu (délimiteurs exclus), vérifiable bit à bit ; décodage big endian du numéro de badge (poids fort en premier) ; pyserial : `serial.Serial('COM1', 19200, bytesize=8, parity='N', stopbits=2)`, `write`, `read(n)` ; en Scilab `openserial`/`writeserial`/`readserial`/`bitxor`.
- **Architecture 2-tiers (Q5)** : le serveur héberge les données et reste à l'écoute ; le client initie (bureautique = serveur du fichier des badges, industriel = client pour la mise à jour nocturne).
- **Tri et recherche (Q6–Q10)** : tri par insertion (trace itération par itération, variant $n-i$, complexité $O(n^2)$ au pire) ; dichotomie dans un tableau trié, en récursif (pile $O(\log n)$) ou itératif (place $O(1)$) — l'itérium économise la pile ; précautions : $1 \leq m \leq n \leq$ longueur, tableau trié, appel initial `(x, tab, 1, n)`.
- **Traitement du signal (Q11–Q19)** : Shannon $f_e \geq 2 f_{max}$ (100 Hz ici, $f_e = 500$ Hz retenu) ; premier ordre $s(t) = x_f(1-e^{-t/\tau})$ (63 % à $\tau$, $t_{r5\%} \approx 3\tau$) ; Box-Muller $\sigma\sqrt{-2\ln U_1}\cos(2\pi U_2)$ avec $U_1, U_2$ **uniformes** ; échantillonnage $N = f_e T$, $t_k = k t_e$ ; convolution RIF $y_n = \sum h_k x_{n-k}$ avec sortie démarrant à $N-1$ ($n_y = n_x - N + 1$) ; filtre gaussien = échantillonnage centré de la densité gaussienne + normalisation (somme = 1).
- **Base de données (Q20–Q25)** : flux déchetterie ↔ SIVOM (données quotidiennes montantes, liste des badges descendante) ; clés primaires/étrangères, contrainte d'intégrité référentielle ; SQL : `SELECT/WHERE/ORDER BY`, `JOIN`, `INSERT INTO ... VALUES`, `COUNT`/`SUM` + `GROUP BY` + alias, `TIMESTAMP('jj/mm/aaaa')` pour les périodes.

**Pré-requis à revoir** : exclusion mutuelle et programmation événementielle embarquée ; liaison série asynchrone (paramètres, trame, checksum XOR, big endian) ; tris et recherches classiques (complexité, variant, récursivité et pile d'appels) ; échantillonnage (Shannon), réponses indicielles, lois de probabilité usuelles (uniforme, normale, Box-Muller), convolution discrète ; modèle relationnel (clés, intégrité référentielle) et SQL de base (sélection, jointure, agrégation, insertion).

**Questions classiques transposables à d'autres sujets** : Q2 (vérification d'un checksum XOR), Q5 (qui est client, qui est serveur), Q6–Q8 (trace, variant et complexité d'un tri), Q9–Q10 (dichotomie récursive vs itérative), Q11 (Shannon), Q15 (Box-Muller), Q17 (convolution RIF), Q22–Q25 (SQL : sélection filtrée, insertion avec contrainte référentielle, agrégation groupée).

**Limites** : les énoncés des Q11, Q18, Q19 et les figures des DT (trame RFID détaillée, liste des badges, schémas SysML) sont sur des pages image non extraites en texte — pour ces questions, la méthode est donnée et la réponse déductible du texte ; aucune valeur illisible n'est inventée. La revue détaille ces limites et les choix faits.
