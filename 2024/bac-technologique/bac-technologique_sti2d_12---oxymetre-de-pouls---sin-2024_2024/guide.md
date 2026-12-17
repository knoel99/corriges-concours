# Bac technologique STI2D — 12 - Oxymètre de pouls - SIN 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f5a75fc4726ed51b19634568680af40b7bea2d7a#diff-0837dab6f68e9af24af305e103bd93c3384d693b0361107b308df0f8903c0a09) |

## Présentation du sujet

L’oral de contrôle de SIN comporte une heure de préparation, puis vingt minutes d’interrogation, dont dix pour l’exposé. La calculatrice est autorisée.

Les Q1 à Q4 étudient la chaîne d’information, l’autonomie et la pression de la pince. Les Q5 à Q10 suivent les mesures de la trame BCI à la requête HTTP sur le réseau local.

Pendant la préparation, les Q1 à Q3 donnent des résultats rapides à établir. Repérer ensuite les octets utiles sur la capture pour Q7 et Q9. La Q10 fournit la conclusion de l’exposé.

## Partie relative aux enseignements communs

Après l’étude du signal du capteur, on vérifie l’autonomie et la pression dans les conditions les plus défavorables.

### Q1
> [!INDICATION]
> Pour chaque cadre, repérer si la figure attend un verbe qui nomme une fonction ou le nom d’un composant qui la réalise.

#### Solution

**Rappel de cours.** L’acquisition convertit une grandeur physique en signal. Le traitement en extrait une mesure. La communication rend les résultats accessibles.

La photodiode reçoit les lumières rouge et infrarouge transmises à travers le doigt. Le DTR1 lie la saturation à l’absorption de ces lumières et le pouls à la variation de l’absorption.

| Cadre | Terme | Rôle dans la figure 2 |
| --- | --- | --- |
| 1 | **Photodiode** | Elle transforme la lumière reçue en signal électrique. |
| 2 | **Traiter** | Le microcontrôleur calcule les valeurs à partir des signaux acquis. |
| 3 | **Communiquer** | Le système rend les valeurs disponibles sur l’écran et par transmission sans fil. |
| 4 | **Bluetooth** | La liaison BLE réalise la transmission vers un autre appareil, comme l’indique le cas d’utilisation du DTR3. |

### Q2
> [!INDICATION]
> Relever sur l’étiquette la capacité d’un accumulateur. Chercher ensuite à quelle extrémité de la plage de courant correspond l’autonomie la plus courte.

#### Solution

Le DTR2 indique **1 000 mAh** par accumulateur AAA. On prend cette capacité disponible $C$ pour le calcul demandé. Pour un courant moyen $I$ pendant la durée de décharge $t$, la charge prélevée vaut

$$
C = I t
$$

On en déduit

$$
t = \frac{C}{I}
$$

**Rappel d’unités.** Avec $C$ en mAh et $I$ en mA, le quotient est en heures. L’autonomie décroît quand le courant augmente. On calcule donc sa borne basse avec le courant majorant de $40\,\mathrm{mA}$.

$$
t \geq \frac{1\,000\,\mathrm{mAh}}{40\,\mathrm{mA}}
$$

On obtient **au moins 25 h**.

> [!METHODE]
> La capacité inscrite sur l’accumulateur est une valeur unitaire. En série, des accumulateurs identiques sont traversés par le même courant et la capacité en mAh reste celle d’un élément. Le nombre d’accumulateurs marqué sur l’emballage indique le contenu du lot.

### Q3
> [!INDICATION]
> Rechercher l’exigence d’autonomie dans le DTR4 et vérifier le mode de fonctionnement auquel elle s’applique. Comparer son seuil à la borne calculée.

#### Solution

L’exigence 1.4 « Autonomie » fixe **24 h en fonctionnement continu**. On la compare à la borne basse d’autonomie calculée à la Q2.

$$
25\,\mathrm{h} > 24\,\mathrm{h}
$$

**Les accumulateurs retenus conviennent**, avec une marge d’au moins une heure.

### Q4
> [!INDICATION]
> Sur la figure 3, associer la force normale à la surface précise sur laquelle on évalue la pression.

> [!INDICATION]
> Convertir la surface en mètres carrés pour obtenir la pression en pascals. Repérer ensuite l’exigence relative à une mesure non douloureuse.

#### Solution

La figure 3 indique une force maximale de $1{,}5\,\mathrm{N}$ sur l’appui du capteur et une aire de $4\,\mathrm{cm^2}$. Un centimètre vaut un centième de mètre, donc un centimètre carré vaut $10^{-4}\,\mathrm{m^2}$.

$$
S = 4 \times 10^{-4}\,\mathrm{m^2}
$$

**Rappel de cours.** La pression uniforme est la force normale par unité de surface. Un newton par mètre carré correspond à un pascal. À aire fixée, la pression augmente avec la force.

$$
p_{\max} = \frac{F_{\max}}{S}
$$

$$
p_{\max} = \frac{1{,}5\,\mathrm{N}}{4 \times 10^{-4}\,\mathrm{m^2}}
$$

La valeur obtenue est de $3\,750\,\mathrm{Pa}$.

$$
\boxed{p_{\max} = 3{,}75\,\mathrm{kPa}}
$$

Le DTR4 impose une pression strictement inférieure à $5\,\mathrm{kPa}$ pour l’exigence 1.2.1.1. **La pince respecte le critère de confort demandé.**

> [!METHODE]
> Les deux flèches de la figure 3 représentent des forces appliquées sur des faces opposées du doigt. Pour calculer la pression au niveau d’un appui, prendre la force appliquée sur cet appui.

## Partie relative à l'enseignement spécifique

Les mesures passent de l’oxymètre à la passerelle en BLE. La passerelle extrait les valeurs selon le protocole BCI, puis les insère sous forme de texte dans une requête HTTP adressée au serveur local.

### Q5
> [!INDICATION]
> Repérer dans le DTR5 le numéro de l’octet et les positions des bits réservés au paramètre SpO₂.

> [!INDICATION]
> Séparer le bit de synchronisation des bits de donnée. Pour la conversion en décimal, utiliser les poids des deux chiffres hexadécimaux.

#### Solution

On compte les octets de la trame à partir de 1, comme dans le DTR5. Le paramètre est codé par les bits 0 à 6 de l’octet 5, ici `0x62`. En binaire, cela donne `0110 0010`. Le bit de poids fort, numéroté 7, sert à la synchronisation et vaut zéro. Les sept bits utiles ont donc la même valeur numérique que l’octet entier.

**Rappel de cours.** Dans un octet écrit sur deux chiffres hexadécimaux, celui de gauche compte les groupes de 16 et celui de droite les unités. Le champ donne donc $6\times 16 + 2$. Le DTR5 exprime cette valeur en pourcentage.

$$
\boxed{\mathrm{SpO}_2 = 98\,\%}
$$

### Q6
> [!INDICATION]
> Choisir une adresse du côté local du réseau sur le DTR6. Utiliser son préfixe pour déterminer quels bits constituent la partie hôte.

#### Solution

Sur le schéma, l’interface locale du routeur est `192.168.1.1/24`. Les 24 premiers bits constituent le préfixe réseau, ce qui correspond au masque `255.255.255.0`. Les trois premiers octets restent donc `192.168.1`. La partie hôte occupe les huit bits du dernier octet.

| Adresse à déterminer | Dernier octet en binaire | Résultat |
| --- | --- | --- |
| Réseau, tous les bits hôte à zéro | `00000000` | **`192.168.1.0/24`** |
| Diffusion, tous les bits hôte à un | `11111111` | **`192.168.1.255`** |

Le dernier octet de diffusion vaut $2^8-1$, soit 255 en décimal.

> [!METHODE]
> Un ET bit à bit entre l’adresse et le masque donne l’adresse réseau, y compris quand le préfixe se termine au milieu d’un octet. Pour calculer la diffusion du sous-réseau, mettre à un les bits hôte.

### Q7
> [!INDICATION]
> Repérer dans la capture l’emplacement du type Ethernet, puis compter les octets à partir du début du datagramme IP.

> [!INDICATION]
> S’aider des longueurs de champs données par le DTR7. Lire les octets dans l’ordre de la capture, y compris au passage à la ligne suivante.

#### Solution

En Ethernet II, les deux adresses MAC occupent chacune six octets, puis le type occupe deux octets. Dans la capture de la page 5, `08 00` indique IPv4. L’octet suivant, `45`, commence l’en-tête IPv4 au décalage décimal 14. Les décalages sont comptés à partir de zéro.

D’après le DTR7, on compte 12 octets dans l’en-tête IPv4 avant le début de l’adresse source. La source commence donc au décalage $14+12$ dans la trame, soit `0x1A`. Après les quatre octets de la source, la destination commence au décalage `0x1E`.

| Champ | Décalages hexadécimaux dans la trame | Adresse hexadécimale |
| --- | --- | --- |
| Source | `0x1A` à `0x1D` | **`C0 A8 01 19`** |
| Destination | `0x1E` à `0x21` | **`C0 A8 01 14`** |

> [!METHODE]
> Les repères `0010` et `0020` en marge sont les décalages hexadécimaux des premiers octets de ces lignes. À partir de `0x1E`, lire les deux derniers octets de la ligne `0010`, puis les deux premiers de la ligne `0020` pour terminer l’adresse de destination.

### Q8
> [!INDICATION]
> Repérer l’équipement qui prend l’initiative de la requête HTTP et l’équipement auquel la requête est adressée.

#### Solution

La capture contient une requête `POST /oxymeter`. La passerelle joue le rôle de client et porte donc l’adresse source de cette requête.

| Rôle dans la requête | Équipement | Adresse IPv4 |
| --- | --- | --- |
| Source | Passerelle BLE | **`192.168.1.25`** |
| Destination | Serveur local de données | **`192.168.1.20`** |

On peut contrôler les décimaux fournis avec la Q7. Les octets communs `C0 A8 01` donnent `192.168.1`. L’octet `19` donne $16+9$, soit 25, et l’octet `14` donne $16+4$, soit 20.

### Q9
> [!INDICATION]
> Dans le corps de la requête, associer chaque groupe d’octets encadrés au nom du paramètre placé juste avant.

> [!INDICATION]
> Dans le DTR8, prendre le premier chiffre hexadécimal de chaque octet comme numéro de ligne et le second comme numéro de colonne.

#### Solution

Les groupes encadrés contiennent les chiffres de `SpO2` et de `PR`. Pour `39`, la ligne 3 et la colonne 9 de la table ASCII donnent le caractère `9`. On procède ainsi pour chaque octet en conservant l’ordre.

| Champ | Octets | Caractères ASCII | Mesure transmise |
| --- | --- | --- | --- |
| `SpO2` | `39 38` | `9` puis `8` | **98 %** |
| `PR` | `36 38` | `6` puis `8` | **68 battements par minute** |

Le corps de la requête se lit `SpO2=98&PR=68`. Le caractère `&` sépare les deux paramètres.

> [!METHODE]
> Le format du message détermine le décodage. Dans la trame BCI de la Q5, un champ de bits code directement une valeur numérique. Dans le corps HTTP, chaque octet encadré code un caractère. Les caractères successifs donnent l’écriture décimale de la mesure.

### Q10
> [!INDICATION]
> Reprendre les vérifications d’autonomie et de pression. Pour la communication, suivre le trajet des données et chercher dans la capture deux indices qui établissent le destinataire et le contenu de la requête.

#### Solution

**Autonomie.** Avec le courant considéré dans le sujet, les batteries fournissent au moins 25 h d’autonomie. Le cahier des charges demande 24 h en continu. Le choix des batteries est donc validé.

**Confort.** La pression maximale calculée de $3{,}75\,\mathrm{kPa}$ reste sous le seuil strict de $5\,\mathrm{kPa}$. L’exigence relative à l’appui sur le doigt est satisfaite.

**Transmission.** L’oxymètre communique en BLE avec la passerelle. Celle-ci décode les trames BCI et envoie les mesures chaque seconde au serveur local par une requête HTTP sur le réseau du centre. Le serveur est chargé du stockage en base pour permettre le partage des mesures.

La capture confirme qu’une requête adressée au serveur `192.168.1.20` part de la passerelle `192.168.1.25` avec les deux valeurs attendues. La Q5 établit la SpO₂ de 98 %. Pour vérifier également le PR côté BCI, le DTR5 place son bit 7 dans le bit 6 de l’octet 3. Cet octet vaut `0x0C`, soit `0000 1100`, et son bit 6 est nul. Les bits 0 à 6 du PR viennent de l’octet 4, `0x44`. On retrouve donc $4\times16+4$, soit 68 battements par minute, comme dans le corps HTTP. **La structure informatique convient à l’acheminement des mesures étudiées.**

## Bilan

- Pour vérifier une autonomie ou une pression, choisir le cas défavorable, écrire la relation littérale, convertir les unités, puis comparer la valeur au seuil dans le bon sens.
- Pour identifier un destinataire, situer d’abord l’en-tête IPv4 dans la trame et lire les quatre octets du champ. Dans la requête HTTP, l’adresse de destination est celle du serveur. Dans la réponse, c’est celle du client.
- Pour vérifier que les données sont conservées au cours du transfert, lire la spécification de chaque format. Dans ce sujet, la même mesure passe d’un champ numérique BCI à une suite de caractères ASCII dans la requête.
