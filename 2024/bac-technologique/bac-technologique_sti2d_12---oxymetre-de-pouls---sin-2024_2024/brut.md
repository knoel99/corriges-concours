# Bac technologique STI2D — 12 - Oxymètre de pouls - SIN 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f5a75fc4726ed51b19634568680af40b7bea2d7a#diff-fa3c48a9db3c28557134e9dc6eb1005129f1cd6fa5e9ae570b2a751a9b8bb3cf) |

## Présentation du sujet

Cet oral de contrôle d’ingénierie, innovation et développement durable, dans l’enseignement spécifique SIN, comporte une heure de préparation et vingt minutes d’interrogation, dont dix pour l’exposé. Les questions 1 à 4 portent sur la chaîne d’information, l’autonomie et la pression exercée par la pince. Les questions 5 à 10 suivent les mesures de l’oxymètre jusqu’au serveur local, du décodage BCI à la lecture d’une requête HTTP.

## Partie relative aux enseignements communs

### Q1
#### Solution

| Cadre | Terme | Justification |
| --- | --- | --- |
| 1 | **Photodiode** | Le récepteur acquiert la lumière rouge et infrarouge qui a traversé le doigt et la convertit en signal électrique. |
| 2 | **Traiter** | Le microcontrôleur exploite le signal pour déterminer la saturation en oxygène et la fréquence du pouls. |
| 3 | **Communiquer** | L’oxymètre présente les résultats à l’utilisateur ou les transmet à un autre système. |
| 4 | **Bluetooth** | La liaison BLE transmet les mesures à un autre appareil, tandis que l’écran OLED les affiche. |

### Q2
#### Solution

Le DTR2 indique une capacité de **1 000 mAh** par accumulateur AAA. Pour la capacité disponible $C$ retenue dans le calcul, l’autonomie au courant moyen $I$ vaut

$$
t = \frac{C}{I}
$$

En prenant $40\,\mathrm{mA}$ comme majorant du courant en fonctionnement, on obtient

$$
t \geq \frac{1\,000\,\mathrm{mAh}}{40\,\mathrm{mA}}
$$

L’autonomie est donc **d’au moins 25 h** dans les conditions du sujet.

### Q3
#### Solution

L’exigence d’autonomie 1.4 du DTR4 demande **24 h en fonctionnement continu**. Le calcul garantit au moins 25 h, soit une marge d’au moins une heure. **Le choix des accumulateurs satisfait l’exigence.**

### Q4
#### Solution

La figure 3 donne une force normale maximale de $1{,}5\,\mathrm{N}$ sur l’appui du capteur. L’aire de cet appui est de $4\,\mathrm{cm^2}$.

$$
S = 4 \times 10^{-4}\,\mathrm{m^2}
$$

La pression uniforme est le rapport de la force normale à la surface sur laquelle elle s’exerce.

$$
p_{\max} = \frac{F_{\max}}{S}
$$

$$
p_{\max} = \frac{1{,}5\,\mathrm{N}}{4 \times 10^{-4}\,\mathrm{m^2}}
$$

$$
\boxed{p_{\max} = 3{,}75\,\mathrm{kPa}}
$$

L’exigence 1.2.1.1 du DTR4 impose une pression strictement inférieure à $5\,\mathrm{kPa}$. **La pression maximale calculée respecte ce seuil.**

## Partie relative à l'enseignement spécifique

### Q5
#### Solution

Le DTR5 place la SpO₂ dans les bits 0 à 6 du cinquième octet. Le cinquième octet de la trame fournie est `0x62`. Son bit 7, réservé à la synchronisation, vaut zéro. Les sept bits utiles codent donc la valeur décimale $6\times16 + 2$.

$$
\boxed{\mathrm{SpO}_2 = 98\,\%}
$$

### Q6
#### Solution

Sur le DTR6, l’interface locale du routeur porte l’adresse `192.168.1.1/24`. Le masque `255.255.255.0` réserve les trois premiers octets au réseau et le dernier à l’hôte. Les bits hôte valent tous zéro pour l’adresse réseau et tous un pour la diffusion.

- **Adresse réseau** `192.168.1.0/24`
- **Adresse de diffusion** `192.168.1.255`

### Q7
#### Solution

Dans la figure 4 de la page 5, l’EtherType `08 00` annonce un datagramme IPv4 après les 14 octets d’en-tête Ethernet II. D’après le DTR7, l’adresse source occupe quatre octets à partir du décalage 12 dans l’en-tête IPv4. L’adresse destination occupe les quatre octets suivants. Le premier octet de la trame est au décalage zéro.

| Champ IPv4 | Décalages hexadécimaux dans la trame | Octets en hexadécimal |
| --- | --- | --- |
| Source | `0x1A` à `0x1D` | **`C0 A8 01 19`** |
| Destination | `0x1E` à `0x21` | **`C0 A8 01 14`** |

### Q8
#### Solution

La passerelle BLE est le client et émet la requête HTTP. Le serveur local de données en est le destinataire. Avec les adresses décimales fournies, on attribue donc **`192.168.1.25` à la passerelle BLE** et **`192.168.1.20` au serveur local de données**.

### Q9
#### Solution

On décode les octets encadrés de la figure 4 avec la table ASCII du DTR8.

| Paramètre | Octets hexadécimaux | Caractères lus successivement | Valeur transmise |
| --- | --- | --- | --- |
| SpO₂ | `39 38` | `9` puis `8` | **98 %** |
| PR | `36 38` | `6` puis `8` | **68 battements par minute** |

Le corps de la requête contient `SpO2=98&PR=68`.

### Q10
#### Solution

- **Batteries**. La durée calculée est d’au moins 25 h pour 24 h requises en continu. Les accumulateurs conviennent.
- **Confort**. La pince exerce au maximum $3{,}75\,\mathrm{kPa}$ sur l’appui du capteur. Le seuil de $5\,\mathrm{kPa}$ est respecté.
- **Acheminement des mesures**. L’oxymètre émet en BLE. La passerelle décode le message BCI et envoie les mesures chaque seconde par HTTP sur le réseau local. La capture montre une requête de la passerelle vers le serveur, contenant les valeurs attendues. La SpO₂ de 98 % est celle de la Q5. Pour le PR, le bit 6 du troisième octet `0x0C` vaut zéro et les sept bits utiles du quatrième octet `0x44` valent 68. **La structure permet d’acheminer les deux mesures au serveur, chargé de leur enregistrement en base.**

## Bilan

La validation électrique et mécanique utilise deux cas défavorables, le courant majorant et la force maximale. La vérification de la transmission s’appuie sur les adresses IPv4 pour identifier les équipements et sur le décodage des données pour suivre les mesures du message BCI à la requête HTTP.
