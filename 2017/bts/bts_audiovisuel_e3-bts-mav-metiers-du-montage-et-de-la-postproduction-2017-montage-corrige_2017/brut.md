# BTS Audiovisuel — e3 bts mav metiers du montage et de la postproduction — 2017 montage corrige 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commits/master/2017/bts/bts_audiovisuel_e3-bts-mav-metiers-du-montage-et-de-la-postproduction-2017-montage-corrige_2017/brut.md) |

## Présentation du sujet

L’épreuve U3 de physique et technologie des équipements et supports (session 2017, coefficient 3) porte sur la production quotidienne d’un journal télévisé franco-allemand en 1080/50i. Les six heures se partagent entre technologie et physique, à raison de trois heures par partie, sur copies séparées. Une calculatrice autonome est autorisée. Le document réponse n° 1 est à rendre avec la copie de physique.

La première partie examine les caméscopes de reportage et leurs supports, le dimensionnement du stockage partagé et du réseau, puis la qualification des stations de montage. La deuxième partie étudie la colorimétrie du plateau, son alimentation électrique, la prise de vue, la commande des projecteurs en DMX et l’acoustique de la salle d’écoute.

## Première partie — Technologie des équipements et supports

**1. Étude des équipements de reportage**

**1.1. Étude des caractéristiques des caméscopes**

### Q1.1.1

#### Solution

Les deux modèles disposent d’une roue de filtres neutres ND (clair, 1/4, 1/16, 1/64) pour réduire le flux lumineux sans modifier volontairement sa couleur. L’**AJ-PX5000G** offre en plus une roue de conversion colorimétrique avec des positions 3 200, 4 300, 5 600 et 6 300 K. L’**AG-HPX610** adapte électroniquement la balance des blancs, avec notamment des préréglages à 3 200 K (tungstène) et 5 600 K (lumière du jour).

### Q1.1.2

#### Solution

L’AJ-PX5000G utilise trois capteurs MOS de type 2/3 de pouce, de 2,2 mégapixels chacun. L’AG-HPX610 utilise un seul capteur MOS de type 2/3 de pouce. Son nombre de pixels n’est pas indiqué à l’annexe 2 : la valeur de 2,2 mégapixels retenue ici ne se lit pas dans le sujet.

Une image HD de la chaîne contient le nombre suivant de pixels actifs.

$$N = 1\,920 \times 1\,080$$

$$N = 2\,073\,600\ \text{pixels}$$

**Les 2,2 mégapixels par capteur de l’AJ-PX5000G suffisent** pour la définition de production.

### Q1.1.3

#### Solution

En 1080/50i, en mode normal et sous 2 000 lx, l’AJ-PX5000G est donné pour **F/10** et l’AG-HPX610 pour **F/13**. À éclairement égal, l’AG-HPX610 peut travailler avec une ouverture plus petite pour le niveau vidéo de référence. **C’est le caméscope le plus sensible des deux.**

### Q1.1.4

#### Solution

Le rapport signal sur bruit est de **62 dB pour l’AJ-PX5000G** et de **59 dB pour l’AG-HPX610**. L’AJ-PX5000G est donc le meilleur sur ce critère.

### Q1.1.5

#### Solution

Les fiches techniques prévoient toutes deux l’**enregistrement en AVC-Intra 100 en 1080/50i**, soit 50 trames entrelacées par seconde pour une image de 1 920 × 1 080 pixels. Les deux caméscopes conviennent au format de production.

### Q1.1.6

#### Solution

En veille, le Pre Rec conserve en continu les dernières secondes d’image et de son dans une mémoire tampon. Au déclenchement, le caméscope écrit cette séquence sur le support, puis poursuit l’enregistrement. En reportage, on récupère ainsi le début d’une action qui s’est produite avant la réaction de l’opérateur.

### Q1.1.7

#### Solution

**L’AG-HPX610 est le choix le plus adapté au reportage courant.** À 2 000 lx, son F/13 traduit une meilleure sensibilité. Le boîtier de 2,8 kg est aussi plus léger que celui de l’AJ-PX5000G (3,4 kg). Il enregistre au format de la chaîne et assure le préenregistrement. L’AJ-PX5000G garde l’avantage en rapport signal sur bruit et offre des filtres supplémentaires de conversion colorimétrique.

**1.2. Étude des caractéristiques des supports d’enregistrement**

### Q1.2.1

#### Solution

Avec quatre canaux PCM à 48 kHz et 24 bits, le débit audio net vaut, pour $n$ canaux de fréquence d’échantillonnage $f_e$ et de résolution $b$ bits par échantillon,

$$D_{\mathrm{audio}} = n f_e b$$

$$D_{\mathrm{audio}} = 4{,}608\ \mathrm{Mbit/s}$$

Pour la vidéo AVC-Intra 100 à 100 Mbit/s, le débit net cumulé vaut

$$D_{\mathrm{total}} = D_{\mathrm{vidéo}} + D_{\mathrm{audio}}$$

$$\boxed{D_{\mathrm{total}} = 104{,}608\ \mathrm{Mbit/s}}$$

### Q1.2.2

#### Solution

L’AJ-PX5000G prend en charge les cartes **P2 et microP2**. La fiche de l’AG-HPX610 indique les cartes **P2**. La **carte P2 série F** est un choix commun pour l’AVC-Intra 100. La série E est également compatible et offre le même débit de lecture maximal.

### Q1.2.3

#### Solution

L’annexe 5 donne des débits de lecture maximaux de 640 Mbit/s en série R, 800 Mbit/s en série A et **1,2 Gbit/s** en séries E et F. Pour les seuls médias vidéo, le facteur théorique sur la série F est

$$n = \frac{D_{\mathrm{lecture}}}{D_{\mathrm{vidéo}}}$$

$$n = \frac{1\,200}{100}$$

$$\boxed{n = 12}$$

Ce débit correspond à un ingest pouvant atteindre **douze fois le temps réel** dans des conditions idéales.

### Q1.2.4

#### Solution

Les rushs comportent une vidéo à 100 Mbit/s et quatre canaux PCM à **48 kHz et 24 bits**. Les deux débits s’appliquent à toute la durée $t$. On convertit les bits en octets en divisant par 8.

$$V = \frac{(D_{\mathrm{vidéo}} + D_{\mathrm{audio}})t}{8}$$

$$V = \frac{104\,608\,000 \times 64 \times 60}{8}$$

$$\boxed{V = 50\,211\,840\,000\ \mathrm{octets}}$$

L’estimation des seuls flux utiles est de **50,21 Go** en unités décimales, ce qui ne correspond pas à l’annonce : le constructeur donne environ 64 minutes d’AVC-Intra 100 pour une carte de capacité nominale 64 Go. Le temps annoncé tient compte du format d’enregistrement et de sa gestion (encapsulation, métadonnées, timecode, données de gestion et de protection, éventuels proxys), ainsi que de la capacité effectivement utilisable. Les données fournies n’en détaillent pas le surcoût.

### Q1.2.5

#### Solution

Le tableau des proxys fait varier le codec ou son profil (H.264/AVC High ou Baseline, ou MPEG-4 Simple), la définition de l’image et la cadence ou le mode de balayage (progressif ou entrelacé). Le mode **SHQ 2ch MOV** utilise le profil H.264 High en 960 × 540 avec **3 500 kbit/s de vidéo**, soit 3,5 Mbit/s.

En HD entrelacée, les 50 trames par seconde représentent 25 images complètes par seconde. En 4:2:2 sur 10 bits, deux pixels possèdent deux échantillons de luminance et une paire d’échantillons de chrominance, soit 20 bits par pixel en moyenne. Le débit net de l’image active vaut

$$D_{\mathrm{HD}} = 1\,920 \times 1\,080 \times 25 \times 20\ \mathrm{bit/s}$$

$$D_{\mathrm{HD}} = 1\,036{,}8\ \mathrm{Mbit/s}$$

Le taux de compression, défini comme le rapport du débit non comprimé au débit comprimé, donne

$$T_{\mathrm{SHQ}} = \frac{1\,036{,}8}{3{,}5}$$

$$\boxed{T_{\mathrm{SHQ}} \simeq 296:1}$$

$$T_{\mathrm{AVC\text{-}Intra\ 100}} = \frac{1\,036{,}8}{100}$$

$$\boxed{T_{\mathrm{AVC\text{-}Intra\ 100}} \simeq 10{,}37:1}$$

### Q1.2.6

#### Solution

L’AVC-Intra 100 conserve la définition HD et un échantillonnage 4:2:2 sur 10 bits, avec un débit compatible avec le stockage et le montage du JT. Chaque image est codée indépendamment, ce qui facilite l’accès précis aux images lors du montage. La carte P2 série F, commune aux deux caméscopes, permet un transfert des rushs plus rapide que le temps réel. **Le couple AVC-Intra 100 et P2 convient à la qualité et aux délais de production du journal.**

**2. Analyse du workflow**

**2.1. Analyse du serveur SAN ISIS 7500**

### Q2.1.1

#### Solution

L’annexe 6 donne **14 Mo/s par flux AVC-Intra 100 en 1080i/50** pour le dimensionnement du SAN. Ses conditions de test incluent jusqu’à huit pistes audio à 48 kHz et 16 bits. Le calcul sur débits nominaux donne

$$D_{\mathrm{test,net}} = 100 \times 10^6 + 8 \times 48\,000 \times 16$$

$$D_{\mathrm{test,net}} = 106{,}144\ \mathrm{Mbit/s}$$

Soit 13,268 Mo/s pour les flux utiles. Le dimensionnement se fait avec les **14 Mo/s** du tableau constructeur.

### Q2.1.2

#### Solution

Les 12 clients Media Composer demandent 48 flux et les 8 clients News Cutter en demandent 16. Le débit cumulé vaut

$$D_{\mathrm{SAN}} = (12 \times 4 + 8 \times 2) \times 14\ \mathrm{Mo/s}$$

$$\boxed{D_{\mathrm{SAN}} = 896\ \mathrm{Mo/s}}$$

### Q2.1.3

#### Solution

L’annexe 7 annonce **400 Mo/s par châssis**. En additionnant les bandes passantes des châssis pour le scénario prévu, le nombre minimal est

$$n_{\min} = \left\lceil \frac{896}{400} \right\rceil$$

$$\boxed{n_{\min} = 3\ \text{châssis}}$$

Deux châssis fourniraient 800 Mo/s. Trois châssis fournissent 1 200 Mo/s.

### Q2.1.4

#### Solution

- **Mirrored (miroir)** — chaque bloc est stocké en deux exemplaires sur des éléments de stockage distincts. Une panne d’élément est tolérée. La seconde copie mobilise la moitié de la capacité brute.
- **RAID 6** — les données et deux informations de parité sont réparties sur le groupe. Ce mode tolère deux pannes d’éléments dans le groupe, au prix du calcul et de l’écriture des parités. Pour $n$ éléments de même capacité, l’espace utile équivaut à $n-2$ éléments. Par exemple, un groupe de six conserve l’équivalent de quatre, contre trois en miroir.

**Avantages et inconvénients.** Le miroir ne demande aucun calcul de parité et tolère une panne, mais il divise la capacité utile par deux. Le RAID 6 tolère deux pannes et conserve davantage de capacité que le miroir, mais il impose le calcul et l’écriture des parités.

### Q2.1.5

#### Solution

Un Engine comprend 16 unités de stockage ISIS (blades), proposées en 2, 4 ou 8 To chacune. Le système admet de 1 à 24 Engines. Les capacités brutes extrêmes valent

$$C_{\min} = 1 \times 16 \times 2\ \mathrm{To}$$

$$\boxed{C_{\min} = 32\ \mathrm{To}}$$

$$C_{\max} = 24 \times 16 \times 8\ \mathrm{To}$$

$$\boxed{C_{\max} = 3\,072\ \mathrm{To}}$$

Le maximum correspond à **environ 3 Po**, conformément à l’ordre de grandeur annoncé.

### Q2.1.6

#### Solution

La configuration installée comporte huit châssis de 16 unités i2000 de 2 To. En miroir, la moitié de la capacité brute est disponible.

$$C_{\mathrm{utile}} = \frac{8 \times 16 \times 2\ \mathrm{To}}{2}$$

$$\boxed{C_{\mathrm{utile}} = 128\ \mathrm{To}}$$

### Q2.1.7

#### Solution

L’annexe 6 compte environ 50 Go par heure d’AVC-Intra 100. La durée estimée est le quotient de la capacité utile par le volume horaire.

$$t_{\max} = \frac{128\,000\ \mathrm{Go}}{50\ \mathrm{Go/h}}$$

$$\boxed{t_{\max} \simeq 2\,560\ \mathrm{h}}$$

**La chaîne dispose de la capacité requise**, puisque 2 560 h dépassent les 1 500 h demandées.

**2.2. Étude du réseau de postproduction**

### Q2.2.1

#### Solution

Un **VLAN** (*Virtual Local Area Network*) est un réseau local virtuel qui associe logiquement des ports ou des équipements au sein d’un même domaine de diffusion. Plusieurs VLAN peuvent partager une infrastructure physique. La séparation limite la diffusion des trames et facilite l’administration du réseau.

### Q2.2.2

#### Solution

Le masque des ISS-2 est **255.255.255.192**, soit **/26**. Le dernier octet du masque comporte deux bits à 1, ce qui laisse six bits d’hôte.

$$N_{\mathrm{hôtes}} = 2^6 - 2$$

$$\boxed{N_{\mathrm{hôtes}} = 62\ \text{par VLAN}}$$

Un ET bit à bit entre une adresse de la plage et le masque donne l’adresse réseau. Par exemple, le dernier octet 131 donne 128 après application du masque 192. La plage configurée dans l’annexe, de .131 à .181, contient 51 adresses et constitue une partie des 62 adresses utilisables du sous-réseau.

| VLAN | Adresse réseau | Hôtes utilisables | Diffusion |
| --- | --- | --- | --- |
| left | **10.105.36.128** | 10.105.36.129 à 10.105.36.190 | 10.105.36.191 |
| right | **10.105.37.128** | 10.105.37.129 à 10.105.37.190 | 10.105.37.191 |

### Q2.2.3

#### Solution

Une **passerelle par défaut** donne accès aux destinations hors du sous-réseau via un routeur ou un commutateur de niveau 3. Pour les échanges à l’intérieur de chacun des deux VLAN indépendants, les équipements communiquent directement. La passerelle, activée dans l’exemple de l’annexe 10, est nécessaire pour atteindre un autre sous-réseau en l’absence d’une route plus spécifique.

### Q2.2.4

#### Solution

Chaque Engine nécessite par VLAN une adresse pour chacune des **16 unités de stockage** et une adresse pour le **commutateur ISS** de ce VLAN. Il faut donc **17 adresses par VLAN**, soit 34 pour les deux VLAN.

### Q2.2.5

#### Solution

Les huit Engines nécessitent $8 \times 17$ adresses par VLAN, soit 136. Les autres équipements de la liste nécessitent chacun une adresse sur chaque VLAN.

$$N_{\mathrm{autres}} = 2 + 20 + 6 + 5 + 5 + 1 + 2 + 2 + 2 + 2 + 8 + 16$$

$$N_{\mathrm{autres}} = 71$$

Avec les 100 adresses de réserve prévues,

$$N_{\mathrm{VLAN}} = 136 + 71 + 100$$

$$\boxed{N_{\mathrm{VLAN}} = 307\ \text{adresses par VLAN}}$$

### Q2.2.6

#### Solution

Un /24 ne laisse que 254 adresses d’hôte. Avec neuf bits d’hôte, le /23 fournit

$$N_{\mathrm{hôtes}} = 2^9 - 2$$

$$N_{\mathrm{hôtes}} = 510$$

**Le masque le plus restrictif qui convient est 255.255.254.0 (/23).** On choisit deux réseaux distincts à troisième octet pair.

| VLAN | Réseau | Première adresse utilisable | Dernière adresse utilisable |
| --- | --- | --- | --- |
| 10 | 192.168.10.0/23 | **192.168.10.1** | **192.168.11.254** |
| 20 | 192.168.20.0/23 | **192.168.20.1** | **192.168.21.254** |

**3. Étude des équipements de post-production**

**3.1. Analyser les performances matérielles des stations informatiques**

### Q3.1.1

#### Solution

Le **Xeon E5-2630 v3** comporte **8 cœurs**, fonctionne à **2,4 GHz** en fréquence de base et dispose de **20 Mo de cache**. Le processeur exécute les instructions des logiciels. Plusieurs cœurs peuvent traiter des tâches simultanément si la charge est parallélisable. La fréquence donne le nombre de cycles d’horloge par seconde. Le cache conserve à proximité du processeur des données et instructions récemment ou fréquemment utilisées pour réduire les accès à la RAM.

### Q3.1.2

#### Solution

**Le Xeon E5-2630 v3 à 2,4 GHz figure dans la configuration HP Z840 qualifiée par Avid** en annexe 13. Cette configuration prévoit deux processeurs de ce modèle.

### Q3.1.3

#### Solution

La station est équipée de **32 Go de RAM** et la HP Z840 peut accueillir **jusqu’à 1 To** selon les spécifications de l’annexe 12, avec une configuration adaptée (16 emplacements DIMM avec deux processeurs). Davantage de RAM permet de garder plus de données de travail et d’applications en mémoire vive. On limite ainsi le recours au fichier d’échange sur le stockage, plus lent.

### Q3.1.4

#### Solution

| Liaison client certifiée (annexe 16) | Débit nominal |
| --- | --- |
| ISIS Single 1 Gb Ethernet Client | **1 Gbit/s** |
| ISIS Dual 1 Gb Ethernet Client | **1 Gbit/s par lien**, soit deux liens à 1 Gbit/s |
| ISIS Hi-res (single 10 Gbit) Client | **10 Gbit/s** |

Le débit des deux liens du client Dual atteint 2 Gbit/s au total si la charge est répartie sur les deux liens.

### Q3.1.5

#### Solution

Le **slot PCIe n° 4** est l’emplacement prévu par le plan de configuration Avid de l’annexe 14 pour la carte réseau.

**3.2. Analyse des fonctionnalités logicielles**

### Q3.2.1

#### Solution

Le système d’exploitation gère les ressources de la machine (processeur, mémoire, fichiers et périphériques) et les droits d’accès. Il fournit les services et interfaces qui permettent de lancer, d’exécuter et de contrôler les applications.

### Q3.2.2

#### Solution

La fiche du dossier mentionne **Windows 10 Pro et Home (64 bits)**, **Windows 8.1 Pro (64 bits)** et **Windows 7 Pro (64 bits)**. La station prend également en charge **Linux**, par exemple Red Hat Enterprise Linux.

### Q3.2.3

#### Solution

Parmi les systèmes identifiés pour cette station, les versions qualifiées dans la configuration Avid du dossier sont **Windows 8.1 Pro 64 bits** et **Windows 7 Pro 64 bits avec Service Pack 1**.

### Q3.2.4

#### Solution

La version la plus récente du système qui permet d’exploiter **Media Composer 8.2.0** avec cette configuration qualifiée est **Windows 8.1 Pro 64 bits**.

## Deuxième partie — Physique

**1. Étude des écrans de diffusion et de l’éclairage du plateau**

**1.1. Étude du réglage colorimétrique**

### Q1.1.1

#### Solution

**D65 est un illuminant normalisé représentatif de la lumière du jour**, de température de couleur proximale d’environ **6 504 K**, couramment arrondie à 6 500 K. Cette température se réfère à la couleur du rayonnement d’un corps noir proche de celle de l’illuminant.

### Q1.1.2

#### Solution

Les trois coefficients de luminance sont strictement positifs et leur somme vaut 1. Avec des commandes comprises entre 0 et 1, la luminance de 100 % exige que **chacune des commandes $E_{R1}$, $E_{G1}$ et $E_{B1}$ vaille 1**.

### Q1.1.3

#### Solution

On remplace chacune des trois commandes par 1 dans les expressions données. Le dénominateur commun vaut 3,0395.

$$x = \frac{0{,}4123 + 0{,}3576 + 0{,}1805}{3{,}0395}$$

$$y = \frac{0{,}2126 + 0{,}7152 + 0{,}0722}{3{,}0395}$$

$$\boxed{x \simeq 0{,}3127}$$

$$\boxed{y \simeq 0{,}3290}$$

On retrouve les coordonnées du blanc D65 aux arrondis du sujet.

### Q1.1.4

#### Solution

Sur le document réponse n° 1, porter chaque point à l’intersection de la verticale d’abscisse $x$ et de l’horizontale d’ordonnée $y$. Les cinq points à placer sont les suivants.

| Point | Abscisse $x$ | Ordonnée $y$ |
| --- | ---: | ---: |
| R | 0,640 | 0,330 |
| G | 0,300 | 0,600 |
| B | 0,150 | 0,060 |
| D65 | 0,3127 | 0,3290 |
| M (3 200 K) | 0,425 | 0,400 |

Le blanc d’équi-énergie E se trouve en $(1/3\,;\,1/3)$. La direction de E vers D65 pointe légèrement vers la zone bleu-cyan. Celle de E vers M va vers la zone jaune-orangée. **D65 apparaît légèrement froid par rapport à E et M nettement plus chaud.**

### Q1.1.5

#### Solution

Pour passer de D65 à M, on augmente la contribution du rouge **relativement** à celles du vert et du bleu. Le rouge étant déjà au maximum, on le maintient à 1 et on abaisse les commandes du vert et du bleu, le bleu davantage. Les commandes données à la question 1.2.2 (rouge à 1, vert à 0,51, bleu à 0,19) réalisent approximativement le déplacement voulu.

**1.2. Calcul du niveau d’éclairement**

### Q1.2.1

#### Solution

L’annexe 17 annonce une luminance nominale **$L_1 = 700\ \mathrm{cd/m^2}$**. Au blanc D65 de référence, le signal de luminance normalisé $E_{Y1}$ vaut 1. La relation fournie donne

$$k_L = \frac{L_1}{E_{Y1}}$$

$$\boxed{k_L = 700\ \mathrm{cd/m^2}}$$

### Q1.2.2

#### Solution

Pour les commandes données, le signal de luminance vaut

$$E_{Y3} = 0{,}2126 \times 1 + 0{,}7152 \times 0{,}51 + 0{,}0722 \times 0{,}19$$

$$E_{Y3} = 0{,}59107$$

La luminance réelle s’en déduit.

$$L_3 = k_L E_{Y3}$$

$$\boxed{L_3 \simeq 414\ \mathrm{cd/m^2}}$$

Elle représente environ 59,1 % de la valeur initiale (700 cd/m²). **Le réglage à 3 200 K réduit la luminance d’environ 41 %.**

**2. Étude de l’alimentation électrique du plateau**

### Q2.1

#### Solution

| Appareil | Puissance maximale consommée |
| --- | ---: |
| Écran Panasonic TH-55LFV70W | **330 W** |
| Projecteur Arri L7-TT | **220 W** |
| Projecteur Arri SkyPanel SPC 120 | **430 W** |

### Q2.2

#### Solution

On additionne les puissances des 20 écrans, des 4 L7-TT, des 3 SkyPanel, des autres projecteurs tungstène (6 000 W au total) et de l’amplificateur (1 100 W).

$$P_{\mathrm{totale}} = (20 \times 330 + 4 \times 220 + 3 \times 430 + 6\,000 + 1\,100)\ \mathrm{W}$$

$$\boxed{P_{\mathrm{totale}} = 15\,870\ \mathrm{W}}$$

### Q2.3

#### Solution

La puissance apparente d’un départ s’écrit $S = U I$. Sous 230 V, avec un courant de 16 A,

$$S = 230 \times 16\ \mathrm{VA}$$

$$S = 3\,680\ \mathrm{VA}$$

Dans le bilan simplifié de l’épreuve, cette valeur est assimilée à 3 680 W disponibles. On arrondit le quotient à l’entier supérieur.

$$n_{\min} = \left\lceil \frac{15\,870}{3\,680} \right\rceil$$

$$\boxed{n_{\min} = 5\ \text{circuits}}$$

Il faut répartir les appareils de façon à respecter le courant admissible de chaque départ.

**3. Étude de la prise de vue**

### Q3.1

#### Solution

La hauteur de sujet cadrée est de 300 mm et la hauteur utile d’image de 5,4 mm. La valeur absolue du grandissement vaut

$$|\gamma| = \frac{h_{\mathrm{image}}}{h_{\mathrm{objet}}}$$

$$\boxed{|\gamma| = 0{,}018}$$

L’image réelle étant renversée, le grandissement algébrique est $\gamma = -0{,}018$.

### Q3.2

#### Solution

La distance du centre optique au visage est $AC = 5{,}2\ \mathrm{m}$. La relation donnée dans l’énoncé s’écrit

$$\frac{1}{f'} = \frac{1}{AC}\left(\frac{1}{|\gamma|} + 1\right)$$

On en déduit la focale.

$$f' = \frac{AC |\gamma|}{1 + |\gamma|}$$

$$f' = \frac{5{,}2 \times 0{,}018}{1 + 0{,}018}\ \mathrm{m}$$

$$\boxed{f' \simeq 92\ \mathrm{mm}}$$

### Q3.3

#### Solution

Le Fujinon HA18 × 7,6BERD couvre, sans doubleur, les focales de **7,6 à environ 137 mm**.

$$f'_{\max} = 18 \times 7{,}6\ \mathrm{mm}$$

La focale de 92 mm est comprise dans cette plage. **Le zoom peut réaliser le gros plan demandé.**

**4. Étude de la télécommande des projecteurs du plateau TV**

**4.1. Étude du protocole DMX-512 A**

### Q4.1.1

#### Solution

En mode 2, le réglage de la température de couleur mobilise **deux canaux DMX**, les canaux 3 et 4. Ils portent respectivement les octets de poids fort et de poids faible du réglage.

### Q4.1.2

#### Solution

Chaque projecteur utilise deux canaux pour le dimmer, deux pour la température de couleur et deux pour la correction de saturation vert/magenta (équivalent filtre). Pour les quatre L7-TT, le total vaut

$$N_{\mathrm{canaux}} = 4 \times (2 + 2 + 2)$$

$$\boxed{N_{\mathrm{canaux}} = 24}$$

### Q4.1.3

#### Solution

Sur 8 bits, le réglage offre **256 codes**, de 0 à 255 inclus.

$$N_8 = 2^8$$

### Q4.1.4

#### Solution

Seul le bit de poids fort est à 1 dans $10000000_2$.

$$C = 2^7$$

$$C = 128$$

Dans le modèle linéaire à 256 pas, le code représente une moitié de la pleine échelle de 1 000 lx.

$$E = \frac{128}{256} \times 1\,000\ \mathrm{lx}$$

$$\boxed{E = 500\ \mathrm{lx}}$$

En prenant 255 comme code de pleine échelle, on obtient environ 502 lx.

### Q4.1.5

#### Solution

**Oui**, le code 128 donne l’éclairement recherché de 500 lx dans le modèle par pas de l’épreuve. Si l’on fixe exactement le code 255 à 1 000 lx, l’écart reste d’environ 2 lx.

### Q4.1.6

#### Solution

Deux canaux de 8 bits donnent un code à 16 bits. Le nombre de réglages vaut

$$N_{16} = 2^{16}$$

$$\boxed{N_{16} = 65\,536}$$

### Q4.1.7

#### Solution

Le bit de poids faible correspond à un pas de quantification. Avec une pleine échelle de 1 000 lx et $N$ pas, ce pas vaut $q = 1\,000\ \mathrm{lx}/N$.

$$q_1 = \frac{1\,000}{256}\ \mathrm{lx}$$

$$\boxed{q_1 \simeq 3{,}9\ \mathrm{lx}}$$

$$q_2 = \frac{1\,000}{65\,536}\ \mathrm{lx}$$

$$\boxed{q_2 \simeq 0{,}015\ \mathrm{lx}}$$

L’interpolation entre les deux codes extrêmes utilise 255 ou 65 535 intervalles et donne les mêmes ordres de grandeur.

### Q4.1.8

#### Solution

À 500 lx, le seuil de perception retenu vaut

$$\Delta E_{\mathrm{seuil}} = 0{,}05 \times 500\ \mathrm{lx}$$

$$\Delta E_{\mathrm{seuil}} = 25\ \mathrm{lx}$$

Les pas des deux modes sont inférieurs à 25 lx. **Pour ce réglage et le seuil donné, le codage 8 bits suffit.** Le mode 16 bits offre une résolution plus fine, sans gain perceptible selon le critère de l’épreuve.

**5. Étude acoustique de la salle d’écoute**

### Q5.1

#### Solution

Un système **5.1** comprend cinq canaux principaux (gauche, centre, droite, surround gauche et surround droit) et un canal d’effets de basses fréquences, LFE, restitué ici par un caisson. Les calculs suivants portent sur les cinq enceintes principales.

### Q5.2

#### Solution

Le niveau électrique en dBu a pour référence **0,775 V efficaces**. Cette tension correspond à 0 dBu.

### Q5.3

#### Solution

D’après le réglage de référence de l’entrée analogique des Genelec 8240A (annexe 22), l’entrée à **−6 dBu** correspond à **100 dB SPL à 1 m**.

### Q5.4

#### Solution

Le passage de −6 dBu à +4 dBu augmente le niveau électrique de 10 dB.

$$\Delta L_{\mathrm{entrée}} = 4 - (-6)$$

À gain constant dans le modèle linéaire, le niveau acoustique à 1 m augmente de 10 dB également.

$$\boxed{N'(1\,\mathrm{m}) = 110\ \mathrm{dB\ SPL}}$$

### Q5.5

#### Solution

Après le nouveau réglage, l’enceinte centrale donne 86 dB SPL à 1 m. En champ libre, la pression acoustique décroît comme l’inverse de la distance. La perte de niveau entre $r_0$ et $r$ s’écrit avec un facteur 20 devant le logarithme décimal du rapport des distances.

$$N_{\mathrm{c}}(r) = N_{\mathrm{c}}(r_0) - 20 \log_{10}(r/r_0)$$

$$N_{\mathrm{c}}(2{,}5\,\mathrm{m}) = \bigl(86 - 20 \log_{10}(2{,}5)\bigr)\ \mathrm{dB\ SPL}$$

$$\boxed{N_{\mathrm{c}}(2{,}5\,\mathrm{m}) \simeq 78{,}04\ \mathrm{dB\ SPL}}$$

### Q5.6

#### Solution

Les enceintes gauche, droite, arrière gauche et arrière droite sont chacune à la même distance du point d’écoute et réglées au même niveau de 86 dB SPL à 1 m. **Chacune contribue donc pour environ 78,04 dB SPL**, comme l’enceinte centrale. Ce sont respectivement les niveaux $N_{\mathrm{g}}$, $N_{\mathrm{d}}$, $N_{\mathrm{ag}}$ et $N_{\mathrm{ad}}$.

### Q5.7

#### Solution

Pour cinq contributions de même niveau $N_{\mathrm{c}}$ supposées non corrélées, les intensités s’additionnent. On obtient

$$N_{\mathrm{T}} = N_{\mathrm{c}} + 10 \log_{10}(5)$$

$$N_{\mathrm{T}} \simeq (78{,}04 + 6{,}99)\ \mathrm{dB\ SPL}$$

$$\boxed{N_{\mathrm{T}} \simeq 85{,}03\ \mathrm{dB\ SPL}}$$

À la précision des données, **le résultat correspond à la cible de 85 dB SPL**.

## Bilan

Les deux caméscopes produisent le format de la chaîne. L’AG-HPX610 est le plus sensible. Trois châssis suffisent pour le débit demandé et les huit châssis installés offrent environ 2 560 h de stockage en miroir. Le plan d’adressage nécessite un masque /23 par VLAN. La configuration Avid du dossier permet d’utiliser Media Composer 8.2.0 sous Windows 8.1 Pro 64 bits.

Le blanc à 3 200 K affiche environ 414 cd/m². Le bilan électrique conduit à cinq départs au minimum dans le modèle de l’épreuve. L’objectif couvre la focale de 92 mm et le dimmer 8 bits suffit au regard du seuil de perception donné. Les cinq enceintes atteignent ensemble environ 85 dB SPL au point d’écoute.
