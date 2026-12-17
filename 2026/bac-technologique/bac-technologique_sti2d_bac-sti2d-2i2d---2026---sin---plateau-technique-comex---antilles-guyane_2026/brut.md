# Bac technologique STI2D — Bac STI2D-2I2D - 2026 - SIN - Plateau technique COMEX - Antilles Guyane 2026 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/7150fe301d5e1eeef21c4995a7d569af8b2e0530#diff-ef80e7ccd966986fdfd65c75344b6062cb07c26f6ec5ba5a4ca33427d62abca7) |

## Présentation du sujet

L’épreuve 26-2D2IDSINAG1 dure 3 h 30 et comporte 42 questions réparties entre deux parties indépendantes, à traiter sur des copies séparées. La partie commune (14 points) étudie la gestion de l’eau des petits bassins, la caméra rapide, le pont roulant et le radier. La partie spécifique SIN (6 points) porte sur l’adressage du réseau invités, l’acquisition de la pression d’un caisson hyperbare et la transmission de ses mesures vers un serveur.

## Partie commune — Plateau technique d’essais et d’entraînement de la Compagnie Maritime d’Expertises (COMEX)

## Partie 1 — Quelle est la meilleure solution pour valoriser l’eau des petits bassins ?

### Q1.1

#### Solution

DT1 donne une longueur de 8 m et une largeur de 4 m. Pour un petit bassin, on multiplie ces deux cotes par la hauteur d’eau de 3,75 m.

$$
V = L \times l \times h
$$

$$
\boxed{V = 120\,\mathrm{m^3}}
$$

### Q1.2

#### Solution

Le coût d’un remplissage est le produit du volume par le prix unitaire.

$$
C_{\text{remplissage}} = V \times c_{\text{eau}}
$$

$$
C_{\text{remplissage}} = 531{,}60\,\text{euros}
$$

Le volume représente 120 000 L. Avec un facteur d’émission de 0,13 g par litre, on obtient

$$
m_{\text{remplissage}} = 120\,000 \times 0{,}13\,\mathrm{g}
$$

$$
m_{\text{remplissage}} = 15{,}6\,\mathrm{kg}
$$

À raison d’un remplissage par essai et de deux essais par an, le coût et la masse de $\mathrm{CO_2}$ par bassin sont

$$
\boxed{C_{\text{an}} = 1\,063{,}20\,\text{euros}}
$$

$$
\boxed{m_{\text{an}} = 31{,}2\,\mathrm{kg}}
$$

### Q1.3

#### Solution

Pour chaque mois, on repère la tranche de traitement de DT3 qui contient la température moyenne donnée par DT2. En avril et en novembre, les températures de 14,2 °C et 17,3 °C conduisent à **2 cycles par jour**. En juillet et en septembre, celles de 21,8 °C et 21,6 °C conduisent à **3 cycles par jour**.

| Cycles par jour | Mois correspondants |
| ---: | --- |
| 1 | Janvier, février, mars |
| 2 | Avril, mai, juin, octobre, novembre, décembre |
| 3 | Juillet, août, septembre |

### Q1.4

#### Solution

DT1 donne une puissance de pompe de **1,5 kW**. Pour $n$ cycles par jour, de 4 h chacun, sur 30 jours, la consommation mensuelle est

$$
E_{\text{mois}} = P\,t_{\text{cycle}}\,n\,N_{\text{jours}}
$$

$$
E_{\text{mois}} = 180\,n\,\mathrm{kW\cdot h}
$$

| Case à compléter dans DR1 | Énergie (kW·h) |
| --- | ---: |
| Mars | **180** |
| Mai | **360** |
| Août | **540** |
| Décembre | **360** |

### Q1.5

#### Solution

Les mois restant à additionner sont mars, mai, juin, août, octobre et décembre.

$$
E_{\text{six autres mois}} = (180 + 360 + 360 + 540 + 360 + 360)\,\mathrm{kW\cdot h}
$$

$$
E_{\text{six autres mois}} = 2\,160\,\mathrm{kW\cdot h}
$$

On ajoute les 2 160 kW·h des six mois dont le sous-total est fourni.

$$
\boxed{E_{\text{an}} = 4\,320\,\mathrm{kW\cdot h}}
$$

### Q1.6

#### Solution

Pour le chiffrage, l’énoncé fixe $E_{\text{an}}$ à 4 500 kW·h par bassin. Avec un tarif de 0,20 € par kW·h, la dépense électrique annuelle de la pompe vaut

$$
C_{\text{électricité}} = E_{\text{an}}\,c_{\text{électricité}}
$$

$$
\boxed{C_{\text{électricité}} = 900\,\text{euros}}
$$

L’ajout de 750 € de produits de traitement donne

$$
\boxed{C_{\text{traitement annuel}} = 1\,650\,\text{euros}}
$$

### Q1.7

#### Solution

Pour chaque mois, on multiplie la consommation du DR1 par le facteur d’émission mensuel de DT4.

$$
m_{\text{mois}} = E_{\text{mois}}\,e_{\text{mois}}
$$

Les cases à compléter sont juin et octobre. En juin, $360 \times 11$ donne **3 960 g**. En octobre, $360 \times 12$ donne **4 320 g**.

| Mois | Cycles par jour | Énergie (kW·h) | Masse de CO₂ (g) |
| --- | ---: | ---: | ---: |
| Janvier | 1 | 180 | 2 520 |
| Février | 1 | 180 | 2 160 |
| Mars | 1 | 180 | 1 980 |
| Avril | 2 | 360 | 3 240 |
| Mai | 2 | 360 | 2 520 |
| Juin | 2 | 360 | **3 960** |
| Juillet | 3 | 540 | 7 020 |
| Août | 3 | 540 | 8 640 |
| Septembre | 3 | 540 | 6 480 |
| Octobre | 2 | 360 | **4 320** |
| Novembre | 2 | 360 | 5 760 |
| Décembre | 2 | 360 | 4 680 |
| **Total annuel** | | **4 320** | **53 280** |

$$
\boxed{m_{\text{an}} = 53{,}28\,\mathrm{kg}}
$$

### Q1.8

#### Solution

| Solution pour un bassin | Coût annuel | Émissions annuelles calculées |
| --- | ---: | ---: |
| Renouveler l’eau à chaque essai | 1 063,20 € | 31,2 kg de CO₂ |
| Traiter l’eau par recirculation | 1 650 € | 53,28 kg de CO₂ |

**Le renouvellement suivi du recyclage est le plus économique et le moins émetteur de CO₂ dans le bilan proposé.** DT1 prévoit de transférer l’eau après l’essai dans une citerne afin de la mettre à la disposition des pompiers en cas d’incendie.

## Partie 2 — La caméra mise à disposition est-elle adaptée pour réaliser des séquences vidéo à haute vitesse ?

### Q2.1

#### Solution

Le nombre de pixels est le produit des deux dimensions de l’image. Les trois couleurs codées sur 12 bits chacune occupent 36 bits par pixel. Pour une image de $H$ pixels par $V$ pixels et une fréquence $f$ d’images par seconde, le débit brut vaut

$$
D = H\,V \times 36 \times f
$$

| Résolution | Pixels par image | Images/s | Bits par pixel | Débit (bit·s⁻¹) |
| --- | ---: | ---: | ---: | ---: |
| 2 560 × 1 600 | **4 096 000** | 800 | 36 | **117 964 800 000** |
| 1 920 × 1 080 | 2 073 600 | 1 540 | 36 | 114 960 384 000 |
| 1 280 × 720 | **921 600** | 3 270 | 36 | **108 490 752 000** |
| 640 × 480 | 307 200 | 8 430 | 36 | 93 229 056 000 |

### Q2.2

#### Solution

Le mode **2 560 × 1 600 à 800 images/s** produit le plus grand débit. Un gigabit vaut $10^9$ bits.

$$
\boxed{D_{\max} = 117{,}9648\,\mathrm{Gbit\cdot s^{-1}}}
$$

Cela représente environ **118 Gbit·s⁻¹**.

### Q2.3

#### Solution

La taille brute $S$ est le produit du débit par la durée. Avec le débit imposé de 118 Gbit·s⁻¹ et une durée de 7,5 s, on obtient

$$
S = D\,t
$$

$$
\boxed{S = 885\,\mathrm{Gbit}}
$$

Un octet contient huit bits.

$$
\boxed{S = 110{,}625\,\mathrm{Go}}
$$

### Q2.4

#### Solution

La RAM intégrée contient 72 Go (DT5). En définissant le taux de compression comme la fraction de taille supprimée, on obtient le taux minimal quand la taille compressée occupe exactement cette capacité.

$$
\tau_{\min} = 1 - \frac{S_{\text{RAM}}}{S_{\text{brute}}}
$$

$$
\tau_{\min} = 1 - \frac{72}{110{,}625}
$$

$$
\boxed{\tau_{\min} \simeq 34{,}9\,\%}
$$

### Q2.5

#### Solution

DT5 donne le mode **2 560 × 1 600 à 800 images/s**, la profondeur de **12 bits par couleur RVB** et une durée annoncée de **7,5 s** pour ce mode avec la mémoire maximale. Le document prévoit des formats compressés. Une réduction de 35 % suffit pour loger la séquence dans les 72 Go de RAM. Elle reste sous le maximum de 60 % de DT1. **La caméra est adaptée au service demandé avec un enregistrement compressé.**

## Partie 3 — Le pont roulant respecte-t-il la norme NF EN 15011 ?

### Q3.1

#### Solution

DT1 impose **une capacité nominale de 5 tonnes** et la possibilité de **manutentionner l’équipement spécifique de 4 800 kg**.

### Q3.2

#### Solution

On additionne la masse de la charge utile et celle des élingues, conformément au périmètre de calcul demandé.

$$
m_{\text{suspendue}} = m_{\text{charge utile}} + m_{\text{élingues}}
$$

$$
m_{\text{suspendue}} = 4\,820\,\mathrm{kg}
$$

La capacité nominale de 5 000 kg laisse une marge de 180 kg à ce stade. **La charge utile est compatible dans les conditions de cette vérification.**

### Q3.3

#### Solution

La masse du câble de 20 m est le produit de sa longueur $L$ par sa masse linéique $\lambda$ de 0,8 kg·m⁻¹.

$$
m_{\text{câble}} = \lambda L
$$

$$
\boxed{m_{\text{câble}} = 16\,\mathrm{kg}}
$$

### Q3.4

#### Solution

La CMU doit atteindre au moins 4 800 kg. Dans DT6, le premier crochet compatible est le **13-8**, de CMU **5 300 kg**. Sa masse est **4,8 kg**.

### Q3.5

#### Solution

La charge d’essai statique doit dépasser le seuil donné par

$$
\mathrm{CES} > 1{,}25\,m_N + m_{\text{crochet}} + m_{\text{câble}}
$$

$$
\mathrm{CES} > (1{,}25 \times 5\,000 + 4{,}8 + 16)\,\mathrm{kg}
$$

$$
\boxed{\mathrm{CES} > 6\,270{,}8\,\mathrm{kg}}
$$

Une charge de **6 271 kg** convient si on arrondit au kilogramme entier supérieur. La suite de l’étude fixe la charge d’essai à 6 300 kg.

### Q3.6

#### Solution

La masse totale appliquée au rail comprend la charge d’essai de 6 300 kg et le chariot.

$$
\mathrm{CT} = \mathrm{CES} + m_{\text{chariot}}
$$

$$
\boxed{\mathrm{CT} = 6\,450\,\mathrm{kg}}
$$

Le poids correspondant vaut

$$
F_g = \mathrm{CT}\,g
$$

$$
\boxed{F_g = 63\,274{,}5\,\mathrm{N}}
$$

Cela représente environ 63,3 kN.

### Q3.7

#### Solution

La poutre est sollicitée principalement en **flexion**. L’effort ponctuel vertical est transversal à l’axe du rail. Le rail repose sur des appuis espacés (DT7) et se courbe sous la charge (DT8).

### Q3.8

#### Solution

Le maximum de l’échelle de déplacement de la simulation de la portée 4 (DT8) donne **une flèche $f_4$ de 5,966 mm**.

### Q3.9

#### Solution

DT7 donne 6 496 mm pour la portée 1 et 6 275 mm pour la portée 4. On divise 6 496 par 5 pour la portée 1 et 6 275 par 6 pour la portée 4, conformément aux déplacements fixés dans cette question.

$$
I_s = \frac{L}{\delta_{\text{stat}}}
$$

$$
\boxed{I_{s1} = 1\,299{,}2}
$$

$$
\boxed{I_{s4} \simeq 1\,045{,}8}
$$

**Les deux indices dépassent la borne supérieure de 1 000.** Sur les deux portées, la faible flèche favorise le positionnement de la charge. Le rail présente une rigidité supérieure à la plage recommandée, ce qui indique un surdimensionnement au regard de ce critère.

## Partie 4 — Quelle épaisseur de radier faut-il choisir pour assurer la stabilité structurelle des petits bassins ?

### Q4.1

#### Solution

Pour cette étude, la masse d’eau d’un bassin vaut 158 t, soit 158 000 kg. Le poids supporté par le radier vaut

$$
F_g = m_{\text{eau}} g
$$

$$
F_g = 1\,549{,}98\,\mathrm{kN}
$$

On retient **1 550 kN**.

### Q4.2

#### Solution

L’effort normal fourni est de 1 550 kN et la surface extérieure imposée est de 40 m². La pression moyenne est

$$
p = \frac{N}{S}
$$

$$
\boxed{p = 38{,}75\,\mathrm{kPa}}
$$

### Q4.3

#### Solution

La pression de 38,75 kN·m⁻² appartient à la tranche supérieure à 35 kN·m⁻² et inférieure ou égale à 60 kN·m⁻². Dans DT9, la ligne « rocailleux » et cette colonne donnent **45 cm** d’épaisseur de béton armé.

### Q4.4

#### Solution

DT1 prévoit un radier de **47 cm**, soit 2 cm de plus que l’épaisseur de 45 cm obtenue avec DT9. Les deux bassins étant structurellement identiques, **l’épaisseur prévue satisfait le critère de stabilité du sujet pour chacun**.

## Enseignement spécifique — Systèmes d’information et numérique · Caisson hyperbare projetable

## Partie A — Comment configurer le réseau informatique de l’entreprise pour une clientèle de passage en formation sur une journée ?

### QA.1

#### Solution

Le réseau invités est `192.168.40.0/24` sur DTS1. Le masque contient 24 bits de poids fort à 1 puis 8 bits à 0.

- Masque binaire **`11111111.11111111.11111111.00000000`**.
- Masque décimal pointé **`255.255.255.0`**.

### QA.2

#### Solution

Les 8 bits de numéro d’hôte donnent $2^8$ combinaisons.

$$
\boxed{N_{\text{adresses}} = 256}
$$

On retire l’adresse de réseau `192.168.40.0` et l’adresse de diffusion `192.168.40.255`.

$$
\boxed{N_{\text{hôtes}} = 254}
$$

### QA.3

#### Solution

Une heure contient 3 600 secondes. On divise les 86 400 secondes du bail par 3 600.

$$
\boxed{t = 24\,\mathrm{h}}
$$

**Ce bail couvre la durée d’une formation sur une journée.** Une adresse dont le bail expire peut être réattribuée.

### QA.4

#### Solution

Le bloc `192.168.40.0/24` est distinct des trois autres sous-réseaux de DTS1, `192.168.10.0/28`, `192.168.30.0/28` et `192.168.100.0/22`. Les dix stations, l’imprimante, le NAS et l’interface du routeur occupent treize adresses réservées. On les retranche des 254 adresses d’hôtes.

$$
\boxed{N_{\text{disponibles}} = 241}
$$

**Le réseau peut donc accueillir au moins 200 appareils mobiles.** Il faut borner la distribution DHCP aux adresses d’hôtes disponibles et exclure les treize adresses réservées. Le bail de 24 h correspond à la durée d’utilisation prévue.

## Partie B — Comment acquérir la valeur de la pression dans le caisson ?

### QB.1

#### Solution

DTS2 indique notamment **la teneur en oxygène** et **la température de l’air**.

### QB.2

#### Solution

Dans DTS2, la ligne « Pression de service » de la colonne « Accident de décompression (classique) » indique la plage à couvrir, de **0 à 500 kPa**, soit **0 à 5 bar**. L’étendue minimale requise est donc de **500 kPa (5 bar)**.

### QB.3

#### Solution

Pour une consigne $p_0$ de 2,5 bar, la demi-largeur de la marge vaut

$$
\Delta p = 0{,}10\,p_0
$$

$$
\Delta p = 0{,}25\,\mathrm{bar}
$$

En retranchant puis en ajoutant cette marge à la consigne, on obtient

$$
\boxed{p_{\min} = 2{,}25\,\mathrm{bar}}
$$

$$
\boxed{p_{\max} = 2{,}75\,\mathrm{bar}}
$$

### QB.4

#### Solution

Sur le graphique de DTS3, la pression redescend de 2,5 bar à 1 bar. Pour la durée minimale de 25 minutes, la variation de pression par minute vaut

$$
v = \frac{p_f - p_i}{\Delta t}
$$

$$
v = \frac{1 - 2{,}5}{25}\,\mathrm{bar\cdot min^{-1}}
$$

La vitesse de décompression en valeur absolue vaut, pour ces 25 minutes,

$$
\boxed{|v| = 0{,}06\,\mathrm{bar\cdot min^{-1}}}
$$

Pour la même chute de pression sur une durée plus longue, la vitesse moyenne en valeur absolue est plus faible.

### QB.5

#### Solution

Le schéma donne un convertisseur de 14 bits dont l’entrée couvre 0 à 5 V. Le quantum est la largeur de la plage de tension divisée par le nombre de codes.

$$
q_U = \frac{U_{\max}-U_{\min}}{2^{14}}
$$

$$
q_U = \frac{5}{16\,384}\,\mathrm V
$$

$$
\boxed{q_U \simeq 0{,}305\,\mathrm{mV}}
$$

### QB.6

#### Solution

La sortie du capteur évolue de 0 à 5 V pour une pression de 0 à 6 bar. Avec la loi de conversion linéaire du capteur, un pas de tension $q_U$ correspond à

$$
q_p = \frac{\Delta p_{\text{capteur}}}{\Delta U_{\text{capteur}}}\,q_U
$$

$$
q_p = \frac{6}{16\,384}\,\mathrm{bar}
$$

$$
\boxed{q_p \simeq 3{,}66\times 10^{-4}\,\mathrm{bar}}
$$

### QB.7

#### Solution

Le capteur couvre 0 à 6 bar, ce qui englobe les 0 à 5 bar de l’application et les seuils de 2,25 et 2,75 bar du plateau. Sa sortie de 0 à 5 V utilise la plage d’entrée du convertisseur. Le pas de 0,000366 bar est très inférieur à la marge de 0,25 bar. **La chaîne est adaptée aux exigences d’étendue et de résolution pour la mesure de pression.**

## Partie C — Comment transmettre les données du caisson au serveur ?

### QC.1

#### Solution

Les deux trames DRS1 transportent une requête HTTP `GET` de mesure à destination du port 80 (`00 50` en hexadécimal). Conformément à DTS4, la **source est la carte microcontrôleur** et la **destination est le serveur**.

### QC.2

#### Solution

Dans chacune des deux trames, on entoure les octets des adresses aux positions suivantes, comptées depuis le début de la trame en hexadécimal.

| Champ | Source | Destination |
| --- | --- | --- |
| Position MAC | `0006` à `000B` | `0000` à `0005` |
| Adresse MAC | `b8:a0:87:bd:de:2f` | `2a:cb:45:f9:ea:bb` |
| Position IPv4 | `001A` à `001D` | `001E` à `0021` |
| IPv4 en hexadécimal | `c0 a8 96 17` | `c0 a8 96 0a` |
| IPv4 en décimal pointé | **`192.168.150.23/22`** | **`192.168.150.10/22`** |

### QC.3

#### Solution

On entoure les cinq octets après le signe `=` de `pression=`, soit `005B` à `005F` dans chaque trame. DTS5 permet de décoder ces octets en caractères ASCII.

| Paquet | Clé | Octets à entourer | Chaîne ASCII | Valeur décimale |
| --- | --- | --- | --- | ---: |
| 1 | `pression` | `31 2e 36 36 37` | `1.667` | **1,667 bar** |
| 2 | `pression` | `31 2e 37 30 30` | `1.700` | **1,700 bar** |

### QC.4

#### Solution

En 20 secondes, la pression passe de 1,667 à 1,700 bar. Elle augmente et reste sous la limite basse de 2,25 bar du plateau. **Les deux trames ont été capturées pendant la phase de COMPRESSION.**

### QC.5

#### Solution

Avec le masque `255.255.252.0` correspondant au préfixe `/22`, les deux adresses de DRS1 appartiennent au réseau `192.168.148.0/22`. Les trames donnent la MAC du serveur comme destination Ethernet et son IPv4 comme destination du paquet. **La carte microcontrôleur et le serveur peuvent communiquer directement sur ce réseau autonome.** Les trames observées montrent l’envoi des mesures au serveur.

## Bilan

Le renouvellement suivi du recyclage présente le meilleur bilan annuel chiffré. La caméra satisfait le besoin avec compression et les 47 cm de radier répondent au critère de stabilité. Les deux portées étudiées ont une rigidité supérieure à la plage recommandée. En SIN, le plan d’adressage peut accueillir les visiteurs, le convertisseur permet de distinguer des variations bien inférieures à la marge de pression et les paquets capturés rendent compte de la phase de compression.
