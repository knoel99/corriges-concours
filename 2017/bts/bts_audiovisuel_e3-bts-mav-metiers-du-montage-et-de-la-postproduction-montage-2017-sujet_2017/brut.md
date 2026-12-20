# BTS Audiovisuel — e3 bts mav metiers du montage et de la postproduction — montage 2017 sujet 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commits/master/2017/bts/bts_audiovisuel_e3-bts-mav-metiers-du-montage-et-de-la-postproduction-montage-2017-sujet_2017/brut.md) |

## Présentation du sujet

L’épreuve U3 de physique et technologie des équipements et supports (6 h, coefficient 3) porte sur la fabrication du journal télévisé d’une chaîne franco-allemande. Les reportages et le montage partagent un format de production, le **1080/50i en AVC-Intra 100**.

La première copie traite de l’acquisition sur P2 et de la postproduction sur Avid ISIS (Q1 à Q35). La seconde porte sur les écrans, l’alimentation, le cadrage, la commande DMX et le contrôle du son (Q36 à Q63). Le repère imprimé du sujet accompagne chaque réponse. Les calculs emploient les multiples décimaux de l’octet.

## Première partie — Technologie des équipements et supports

## 1. Étude des équipements de reportage

## 1.1. Étude des caractéristiques des caméscopes

### Q1

#### Solution

**1.1.1. Filtres optiques et balance des blancs**

Les deux caméscopes ont un barillet de **filtres neutres ND** à quatre positions. La première est claire et les trois autres transmettent 1/4, 1/16 ou 1/64 du flux incident.

- **AJ-PX5000G** (annexe 1). Un second barillet de filtres de conversion de couleur CC propose 3 200, 4 300, 5 600 et 6 300 K. Il permet une précorrection optique avant l’équilibrage des voies.
- **AG-HPX610** (annexe 2). La fiche indique une correction électronique de la balance des blancs, sans filtre CC répertorié. Elle propose le suivi automatique ATW, son verrouillage, les mémoires A et B, les préréglages à 3 200 et 5 600 K et le réglage variable de 2 400 à 9 900 K.

### Q2

#### Solution

**1.1.2. Capteurs et définition**

L’AJ-PX5000G utilise **trois capteurs MOS de type 2/3 de pouce, de 2,2 millions de pixels chacun**. L’AG-HPX610 utilise **un seul MOS de type 2/3 de pouce**. Sa fiche ne précise pas le nombre de pixels du capteur.

La définition active d’une image HD complète exige, par plan de couleur,

$$N_{\mathrm{HD}}=N_H N_V$$

$$N_{\mathrm{HD}}=1\,920\times1\,080$$

$$\boxed{N_{\mathrm{HD}}=2\,073\,600\ \text{pixels}}$$

L’effectif annoncé pour chaque MOS de l’AJ dépasse ce nombre. **Il est suffisant pour le 1080/50i** au regard du critère demandé.

### Q3

#### Solution

**1.1.3. Sensibilité en 1080/50i**

Les mesures se rapportent à 2 000 lx, 3 200 K et une cible de réflectance 89,9 %.

| Caméscope | Mode indiqué | Diaphragme |
|---|---|---|
| AJ-PX5000G | NORMAL | F10 |
| AJ-PX5000G | HIGH SENS | F13 |
| AG-HPX610 | LOW LIGHT, renvoi 3 de l’annexe 2 | F13 |

À éclairement et niveau vidéo identiques, l’appareil qui permet de fermer davantage le diaphragme est le plus sensible. **L’AG en LOW LIGHT est plus sensible que l’AJ en NORMAL** et égale l’AJ en HIGH SENS. L’annexe 2 ne donne aucune mesure en mode NORMAL pour l’AG. **On ne peut donc pas départager les deux appareils dans ce seul mode.**

### Q4

#### Solution

**1.1.4. Rapport signal sur bruit**

L’annexe 1 donne **62 dB** pour l’AJ-PX5000G et l’annexe 2 **59 dB** pour l’AG-HPX610, les deux valeurs étant relevées en mode standard. Le rapport le plus élevé correspond au bruit le plus faible à signal égal. **L’AJ a l’avantage de 3 dB sur les valeurs publiées.**

### Q5

#### Solution

**1.1.5. Compatibilité avec la production**

Pour chacun des deux modèles, les annexes 1 et 2 indiquent le **1080/50i** parmi les signaux enregistrables et l’**AVC-Intra 100** dans la liste des codecs. L’annexe 5 confirme l’association du codec au 50i sur P2. **Les deux caméscopes enregistrent directement au format de la chaîne.**

### Q6

#### Solution

**1.1.6. Fonction Pre Rec**

En attente, le caméscope garde en mémoire tampon circulaire les dernières secondes **d’image et de son**. La durée dépend du modèle et du mode (annexe 5). Au déclenchement, il inscrit sur la carte la séquence mémorisée puis la suite de la prise. **Le début d’une action imprévue ou les premiers mots d’une déclaration sont ainsi conservés** malgré le délai de réaction du cadreur.

### Q7

#### Solution

**1.1.7. Choix en reportage**

**Je retiens l’AJ-PX5000G pour les reportages soumis à de forts changements d’éclairage.** Ses filtres CC et ND permettent d’adapter la couleur et l’exposition, son mode haute sensibilité atteint F13 et ses trois MOS assurent la définition requise. Il présente aussi le meilleur rapport signal sur bruit annoncé.

Pour un long tournage à l’épaule, l’AG-HPX610 a pour atouts le suivi ATW et un boîtier nu plus léger (2,8 kg contre 3,4 kg). La consommation annoncée est aussi plus basse (18 W contre 29 W pour l’AJ dans les conditions de sa fiche). **L’AG convient particulièrement au reportage mobile** tout en conservant le format commun.

## 1.2. Étude des caractéristiques des supports d’enregistrement

### Q8

#### Solution

**1.2.1. Débit audio et débit total**

La ligne AVC-Intra 100 de l’annexe 3 permet de retenir **quatre canaux PCM à 48 kHz, codés sur 24 bits par échantillon**. Avec $c$ canaux, une fréquence $f_e$ et une quantification sur $b$ bits, le débit audio vaut

$$D_a=c f_e b$$

$$D_a=4\times48\,000\times24\ \mathrm{bit/s}$$

$$\boxed{D_a=4{,}608\ \mathrm{Mbit/s}}$$

On ajoute les 100 Mbit/s nominaux de vidéo.

$$D_{\mathrm{total}}=D_v+D_a$$

$$\boxed{D_{\mathrm{total}}=104{,}608\ \mathrm{Mbit/s}}$$

Ce débit net exclut les données d’encapsulation.

### Q9

#### Solution

**1.2.2. Support commun**

L’AJ-PX5000G accepte les cartes P2 et microP2. L’AG-HPX610 indique la carte P2. Le support commun est donc **la carte P2 au format standard**. L’annexe 5 valide les séries **R, A, E et F** pour l’AVC-Intra 100 en 50i. On peut notamment retenir la **P2 série F**.

### Q10

#### Solution

**1.2.3. Vitesse d’ingestion**

L’annexe 5 donne les débits maximaux de lecture suivants.

| Série P2 | R | A | E | F |
|---|---:|---:|---:|---:|
| Lecture (Mbit/s) | 640 | 800 | 1 200 | 1 200 |

Pour un transfert de tous les rushs avec les quatre canaux audio,

$$n=\frac{D_{\mathrm{lecture}}}{D_{\mathrm{total}}}$$

$$n=\frac{1\,200}{104{,}608}$$

Les séries **E et F** permettent théoriquement **11,47 fois le temps réel**. Si l’on rapporte la lecture à la seule vidéo à 100 Mbit/s, le facteur est **12**.

### Q11

#### Solution

**1.2.4. Volume de 64 minutes de rushs**

Les 64 minutes représentent 3 840 s. Pour la vidéo AVC-Intra 100 et les quatre voies PCM, 48 kHz, 24 bits, le volume en octets vaut

$$V=\frac{(D_v+D_a)t}{8}$$

$$V=\frac{104\,608\,000\times3\,840}{8}\ \mathrm{o}$$

$$\boxed{V=50\,211\,840\,000\ \mathrm{o}}$$

Les **50,21 Go utiles** tiennent sur 64 Go. L’annexe 3 annonce environ 64 min par carte de 64 Go. Le calcul net donne donc un volume inférieur à la capacité nominale associée à cette durée. Les 100 Mbit/s sont un débit vidéo nominal. L’encapsulation des pistes, les métadonnées et l’espace réservé au système de fichiers réduisent la durée disponible par rapport au calcul sur les seuls échantillons utiles. La fiche signale aussi l’effet du découpage en clips. Ces indications ne permettent pas de chiffrer séparément les causes de l’écart.

### Q12

#### Solution

**1.2.5. Proxys et compression**

Les modes de l’annexe 4 changent **la définition, le codec ou son profil et le débit cible**. Pour une source 1080i, l’AVC-G6 est en H.264 High, 1 920 × 1 080 à 6 Mbit/s. Le SHQ 2CH MOV passe à 960 × 540 à 3,5 Mbit/s, le HQ à 640 × 360 à 1,5 Mbit/s et le LOW en H.264 Baseline à 480 × 270 à 0,8 Mbit/s. Le STD 2CH MP4 emploie le MPEG-4 Simple Profile en 320 × 240 à 1,5 Mbit/s.

En 4:2:2, deux pixels actifs partagent deux échantillons de chrominance et portent deux échantillons de luminance. Sur 10 bits, cela représente 20 bits par pixel en moyenne. En 50i, on compte 25 images complètes par seconde.

$$D_{\mathrm{HD,net}}=N_H N_V f_{\mathrm{image}}\,b_{\mathrm{pixel}}$$

$$D_{\mathrm{HD,net}}=1\,920\times1\,080\times25\times20\ \mathrm{bit/s}$$

$$\boxed{D_{\mathrm{HD,net}}=1\,036{,}8\ \mathrm{Mbit/s}}$$

On compare les seuls débits vidéo par $C=D_{\mathrm{HD,net}}/D_{\text{codé}}$.

| Mode | Calcul du facteur | Facteur de compression | Débit conservé |
|---|---:|---:|---:|
| SHQ 2CH MOV | $1\,036{,}8/3{,}5$ | **296,2 pour 1** | 0,338 % |
| AVC-Intra 100 | $1\,036{,}8/100$ | **10,37 pour 1** | 9,65 % |

Les réductions du débit vidéo sont respectivement de **99,66 %** et **90,35 %**.

### Q13

#### Solution

**1.2.6. Pertinence du couple AVC-Intra 100 et P2**

**L’AVC-Intra 100 sur P2 associe qualité d’image et rapidité de montage.** Le 4:2:2 sur 10 bits garde une bonne précision pour les raccords de couleur. La compression intra-image rend chaque image décodable indépendamment, ce qui facilite la recherche d’un point de coupe. Le stockage requis pour l’image est divisé par plus de dix par rapport à la HD active non comprimée.

Les cartes résistent aux chocs et aux vibrations. L’accès direct aux fichiers et la lecture accélérée raccourcissent le délai avant montage. Les rushs sont déjà dans le format commun aux postes Avid, ce qui évite un transcodage systématique au retour de reportage.

## 2. Analyse du workflow

## 2.1. Analyse du serveur SAN ISIS 7500

### Q14

#### Solution

**2.1.1. Débit d’un flux**

Dans l’annexe 6, à l’intersection de la ligne AVC-Intra 100 en 1080i 50 et de la colonne « 1 », on lit **14 Mo/s par flux**, soit **112 Mbit/s**. Cette estimation Avid inclut une provision pour l’audio.

### Q15

#### Solution

**2.1.2. Lecture simultanée des vingt postes**

Les douze postes Media Composer lisent quatre flux chacun et les huit News Cutter deux chacun.

$$N_f=12\times4+8\times2$$

$$N_f=64$$

Le débit demandé au SAN est donc

$$D_{\mathrm{SAN}}=N_f D_{\mathrm{flux}}$$

$$D_{\mathrm{SAN}}=64\times14\ \mathrm{Mo/s}$$

$$\boxed{D_{\mathrm{SAN}}=896\ \mathrm{Mo/s}}$$

Les postes Media Composer mobilisent 672 Mo/s et les News Cutter 224 Mo/s. L’ensemble représente **7,168 Gbit/s**.

### Q16

#### Solution

**2.1.3. Nombre de châssis imposé par le débit**

Un Engine fournit **400 Mo/s** d’après l’annexe 7. En supposant les lectures réparties entre les châssis,

$$n_{\min}=\left\lceil\frac{D_{\mathrm{SAN}}}{D_{\mathrm{Engine}}}\right\rceil$$

$$n_{\min}=\left\lceil\frac{896}{400}\right\rceil$$

$$\boxed{n_{\min}=3}$$

Deux châssis ne fournissent que 800 Mo/s. **Trois châssis** fournissent 1 200 Mo/s et couvrent les lectures demandées.

### Q17

#### Solution

**2.1.4. Protection des espaces de travail**

L’annexe 8 décrit deux protections.

| Protection | Principe et avantage | Contrepartie |
|---|---|---|
| **Miroir** (*Mirrored*) | Deux copies sur des éléments distincts. Une panne est tolérée et la copie restante est directement lisible. | La moitié de la capacité brute sert à la copie. Deux pannes peuvent détruire les deux copies d’un bloc. |
| **RAID 6** | Les données sont réparties avec deux parités indépendantes. Deux pannes dans le groupe sont tolérées. | Les parités occupent de l’espace et leur calcul alourdit les écritures et la reconstruction. Une troisième panne dépasse la protection. |

Le mode *Un-protected* ne comporte aucune redondance. La défaillance d’un seul élément peut alors faire perdre l’espace de travail.

### Q18

#### Solution

**2.1.5. Capacités brutes extrêmes**

L’annexe 7 annonce **32 To à environ 3 Po**. Un Engine comporte 16 lames ISB et le système peut réunir 24 Engines, soit jusqu’à 384 lames. L’annexe 9 propose 2, 4 ou 8 To **par lame**.

$$C_{\mathrm{brute}}=n_{\text{châssis}}\,n_{\text{lames/châssis}}\,C_{\mathrm{lame}}$$

Au minimum, un châssis reçoit les lames de plus faible capacité.

$$C_{\min}=1\times16\times2\ \mathrm{To}$$

$$\boxed{C_{\min}=32\ \mathrm{To}}$$

Au maximum, les 24 châssis reçoivent les lames de 8 To.

$$C_{\max}=24\times16\times8\ \mathrm{To}$$

$$\boxed{C_{\max}=3\,072\ \mathrm{To}}$$

Ce maximum représente 3,072 Po décimaux, arrondis à 3 Po sur la fiche.

### Q19

#### Solution

**2.1.6. Capacité de l’installation en miroir**

Les huit châssis comportent chacun 16 lames i2000 de 2 To.

$$C_{\mathrm{brute}}=8\times16\times2\ \mathrm{To}$$

Sur les **256 To bruts**, chaque bloc est écrit deux fois.

$$C_{\mathrm{utile}}=\frac{C_{\mathrm{brute}}}{2}$$

$$\boxed{C_{\mathrm{utile}}=128\ \mathrm{To}}$$

Il s’agit de la capacité utile théorique avant les éventuelles réserves du système de fichiers.

### Q20

#### Solution

**2.1.7. Durée de conservation**

La colonne « GB/Hr » de l’annexe 6 donne **50 Go par heure** en AVC-Intra 100, 1080i 50. La capacité disponible est de 128 000 Go.

$$T_{\max}=\frac{C_{\mathrm{utile}}}{V_{\mathrm{horaire}}}$$

$$T_{\max}=\frac{128\,000}{50}\ \mathrm{h}$$

$$\boxed{T_{\max}=2\,560\ \mathrm{h}}$$

Il suffit de 75 To utiles pour 1 500 h. **L’objectif est atteint**, avec une marge théorique de 1 060 h d’après ce tableau.

## 2.2. Étude du réseau de postproduction

### Q21

#### Solution

**2.2.1. Rôle d’un VLAN**

Un **VLAN** est un réseau local virtuel qui regroupe logiquement des ports, éventuellement sur plusieurs commutateurs, en un domaine de diffusion Ethernet. Une trame de diffusion du VLAN 10 reste dans ce VLAN. **Le trafic de diffusion est ainsi isolé** de celui du VLAN 20, ce qui sépare les deux chemins d’accès au SAN.

### Q22

#### Solution

**2.2.2. Masque, nombre d’hôtes et adresses réseau des ISS-2**

L’annexe 10 donne le même masque des deux côtés, **255.255.255.192**, soit **/26**. Le dernier octet du masque est $11000000_2$. Il reste six bits d’hôte.

$$N_{\text{hôtes}}=2^{32-26}-2$$

$$\boxed{N_{\text{hôtes}}=62\ \text{par VLAN}}$$

L’opération ET bit à bit entre 131 et 192 donne 128. On conserve les trois premiers octets de chaque adresse.

| VLAN | Début du bloc affiché | Adresse réseau | Diffusion |
|---|---|---|---|
| 10, gauche | 10.105.36.131 | **10.105.36.128/26** | 10.105.36.191 |
| 20, droit | 10.105.37.131 | **10.105.37.128/26** | 10.105.37.191 |

Les 62 adresses utilisables incluent celle de la passerelle éventuelle.

### Q23

#### Solution

**2.2.3. Passerelle par défaut**

**La passerelle est nécessaire dans l’exemple de l’annexe 10 pour atteindre les serveurs de temps extérieurs aux deux sous-réseaux**, en l’absence de route spécifique. La synchronisation NTP est cochée et vise 10.101.5.41 et 10.101.5.26. Les passerelles indiquées sont **10.105.36.129 à gauche** et **10.105.37.129 à droite**.

Des échanges entre hôtes d’un même sous-réseau se font directement. Pour un SAN limité à ces échanges locaux, la passerelle serait facultative.

### Q24

#### Solution

**2.2.4. Adresses nécessaires à un châssis**

Dans l’annexe 11, les lames ISB 0 à ISB 15 utilisent de chaque côté les adresses dont le dernier octet va de 10 à 25. Le commutateur correspondant emploie .26. Il faut donc **16 adresses de lames et une de commutateur, soit 17 adresses par VLAN et par châssis**.

### Q25

#### Solution

**2.2.5. Besoin total par VLAN**

Les huit Engines mobilisent $8\times17$, soit **136 adresses par VLAN**. Les autres équipements se répartissent ainsi.

| Équipements | Effectif par VLAN |
|---|---:|
| System Director, montage, AirSpeed, Pro Tools, Video Satellite | $2+20+6+5+5$ soit 38 |
| Interplay Media Services Engine, Cluster, Media Indexer, Archive Provider, Capture | $1+2+2+2+2$ soit 9 |
| Interplay Transcode et Transfer | $8+16$ soit 24 |

Il faut donc 71 adresses complémentaires et **207 adresses occupées par VLAN**. Avec la réserve demandée,

$$N_{\min}=N_{\mathrm{SAN}}+N_{\mathrm{autres}}+N_{\text{réserve}}$$

$$N_{\min}=136+71+100$$

$$\boxed{N_{\min}=307\ \text{adresses utilisables par VLAN}}$$

### Q26

#### Solution

**2.2.6. Masque le plus restrictif et plan d’adressage**

Le plus petit nombre $h$ de bits d’hôte doit vérifier

$$2^h-2\geq 307$$

Huit bits donnent 254 adresses utilisables, neuf en donnent 510. On conserve donc 23 bits de réseau. **Le masque est 255.255.254.0 (/23)**. Un plan qui garde les adresses du premier châssis de l’annexe 11 est le suivant.

| VLAN | Réseau | Premier hôte | Dernier hôte | Diffusion |
|---|---|---|---|---|
| 10 | 192.168.10.0/23 | **192.168.10.1** | **192.168.11.254** | 192.168.11.255 |
| 20 | 192.168.20.0/23 | **192.168.20.1** | **192.168.21.254** | 192.168.21.255 |

Les plages sont disjointes et chacune laisse **303 adresses libres** après affectation aux 207 interfaces recensées.

## 3. Étude des équipements de post-production

## 3.1. Analyser les performances matérielles des stations informatiques

### Q27

#### Solution

**3.1.1. Processeur de la HP Z840**

La ligne Intel Xeon E5-2630 v3 de l’annexe 12 indique les caractéristiques suivantes **par processeur**.

| Caractéristique | Valeur | Rôle |
|---|---:|---|
| Cœurs physiques | **8** | Exécuter plusieurs tâches ou parties d’un traitement en parallèle. |
| Fréquence de base | **2,4 GHz** | Cadencer le fonctionnement du processeur, ici à 2,4 milliards de cycles par seconde. |
| Cache | **20 Mo** | Garder près des cœurs des instructions et données réutilisées pour limiter les attentes liées à la RAM. |

### Q28

#### Solution

**3.1.2. Qualification du Xeon par Avid**

**La référence E5-2630 v3 à 2,4 GHz est bien qualifiée.** L’annexe 13 la classe sous « Dual Intel 8-Core Xeon Processors ». La configuration validée emploie **deux processeurs de huit cœurs**, soit seize cœurs physiques. Si la station décrite ne contient réellement qu’un processeur, la fiche ne permet pas de certifier cette configuration complète.

### Q29

#### Solution

**3.1.3. Capacité de mémoire vive**

Les **32 Go** installés correspondent à la configuration standard Avid de huit barrettes de 4 Go. Elle vise deux processeurs (annexe 13) ; avec un seul, comme le décrit l’énoncé, elle n’est pas prévue. La fiche HP annonce **jusqu’à 1 To de DDR4 ECC** pour la Z840. Elle indique huit logements mémoire avec un processeur et seize avec deux. Les 32 Go ne constituent donc pas le plafond de la gamme.

Davantage de RAM permet de conserver plus d’images, de tampons et de données d’effets en mémoire et de **réduire les échanges avec le disque** lorsque les applications saturent la mémoire disponible.

### Q30

#### Solution

**3.1.4. Liaisons certifiées avec l’ISIS 7500**

Les annexes 14 et 16 permettent les liaisons Ethernet suivantes pour les ISIS 7500/7000 v4.0.

| Client Avid | Débit nominal | Matériel indiqué |
|---|---:|---|
| Single 1Gb | **1 Gbit/s** | Intel PRO 1000 PF pour une liaison Gigabit |
| Dual 1Gb | **2 × 1 Gbit/s**, soit jusqu’à 2 Gbit/s cumulés | Deux interfaces Gigabit |
| Hi-res, un port 10Gb | **10 Gbit/s** | Myricom 10G-PCIE-8B-S |

Le mode Ultra Hi-res à deux ports de 10 Gbit/s est qualifié dans ce tableau pour les ISIS 5500/5000 v4.7. **La fiche ne le valide pas pour l’ISIS 7500.**

### Q31

#### Solution

**3.1.5. Emplacement de la carte réseau**

La ligne « Shared Storage Controllers » de l’annexe 14 affecte les contrôleurs ISIS au **slot 4, PCI Express génération 3, ×16 électrique et mécanique**. On y place par exemple la Myricom 10G-PCIE-8B-S.

## 3.2. Analyse des fonctionnalités logicielles

### Q32

#### Solution

**3.2.1. Système d’exploitation**

Le **système d’exploitation** (OS) gère les ressources matérielles, répartit le temps processeur et la mémoire entre les programmes, organise les fichiers et pilote les périphériques. Il fournit aux applications des services communs et à l’utilisateur une interface pour exploiter la station.

### Q33

#### Solution

**3.2.2. Systèmes pris en charge par HP**

L’annexe 12 indique **Windows 10 Pro, Windows 10 Home, Windows 7 Professional et Windows 8.1 Pro**, tous en 64 bits. Windows 7 Professional est proposé par rétrogradation depuis Windows 10 Pro. **Red Hat Enterprise Linux**, par exemple en version 7 avec le kit HP pour Linux, constitue un autre choix.

### Q34

#### Solution

**3.2.3. Systèmes communs à HP et à la qualification Avid**

Le recoupement des annexes 12, 13 et 15 donne **Windows 7 Professional 64 bits avec SP1** et **Windows 8.1 Pro 64 bits**. Avid accepte aussi Windows 8.1 Enterprise 64 bits, édition absente de la liste HP fournie. Windows 10 et Linux ne figurent pas dans la qualification Avid de ce dossier.

### Q35

#### Solution

**3.2.4. Choix pour Media Composer 8.2.0**

L’annexe 15 donne **8.2.0** comme révision minimale de la branche Media Composer 8.x. Cette condition est satisfaite. Le système le plus récent dans la sélection précédente est **Windows 8.1 Pro 64 bits**.

## Deuxième partie — Physique

## 1. Étude des écrans de diffusion et de l’éclairage du plateau

## 1.1. Étude du réglage colorimétrique

### Q36

#### Solution

**1.1.1. Signification de D65**

**D65 est un illuminant normalisé de la CIE représentant la lumière du jour.** La lettre D vient de *daylight*. Le nombre 65 désigne une **température de couleur proximale d’environ 6 500 K**. Il s’agit du blanc de référence du réglage natif de l’écran.

### Q37

#### Solution

**1.1.2. Commandes pour le blanc à 100 %**

Le signal de luminance normalisé est

$$E_Y=0{,}2126E_R+0{,}7152E_G+0{,}0722E_B$$

Les coefficients sont strictement positifs et leur somme vaut 1. Les commandes étant limitées à 1, diminuer une seule composante ferait descendre la luminance sous 100 %. Il faut donc

$$\boxed{(E_{R1},E_{G1},E_{B1})=(1,1,1)}$$

### Q38

#### Solution

**1.1.3. Vérification des coordonnées de D65**

Avec les trois commandes à l’unité, le dénominateur commun des deux expressions de la page 11 vaut

$$S=0{,}6442+1{,}192+1{,}2033$$

$$S=3{,}0395$$

On obtient alors

$$x=\frac{0{,}4123+0{,}3576+0{,}1805}{S}$$

$$\boxed{x\simeq0{,}3127}$$

$$y=\frac{0{,}2126+0{,}7152+0{,}0722}{S}$$

$$\boxed{y\simeq0{,}3290}$$

Les deux coordonnées sont celles du **blanc D65** à la précision demandée.

### Q39

#### Solution

**1.1.4. Document réponse 1, placement dans le diagramme CIE xy**

Le quadrillage de la page 35 a un pas de 0,05 sur chaque axe. Les deux dernières colonnes donnent le placement en carreaux, depuis l’origine, d’abord vers la droite puis vers le haut.

| Point | $x$ | $y$ | Droite | Haut |
|---|---:|---:|---:|---:|
| R | 0,640 | 0,330 | 12,8 | 6,6 |
| G | 0,300 | 0,600 | 6 | 12 |
| B | 0,150 | 0,060 | 3 | 1,2 |
| D65 | 0,3127 | 0,3290 | 6,254 | 6,58 |
| M | 0,425 | 0,400 | 8,5 | 8 |

Le blanc d’égale énergie E a pour coordonnées $(1/3,1/3)$. D65 se place un peu à gauche et très légèrement en dessous du point E. **Sa dominante relative est froide, bleu-cyan.** M est à droite et au-dessus du point E. **Sa dominante est chaude, jaune orangé.**

Ce schéma donne les positions approchées dans le triangle des primaires. D désigne D65. Le tableau donne les valeurs exactes à reporter sur le document réponse.

```text
   y
0,60 | ·         ·         G         ·         ·         ·         ·
     | ·         ·        /·   \     ·         ·         ·         ·
     | ·         ·       / ·       \ ·         ·         ·         ·
     | ·         ·       / ·         ·\        ·         ·         ·
     | ·         ·      /  ·         ·    \    ·         ·         ·
0,45 | ·         ·     /   ·         ·        \·         ·         ·
     | ·         ·    /    ·         ·         ·  \      ·         ·
     | ·         ·   /     ·         ·  M      ·     \   ·         ·
     | ·         ·  /      ·         ·         ·         \         ·
0,33 | ·         · /       ·D E      ·         ·         ·   R     ·
0,30 | ·         · /       ·         ·         ·        /·         ·
     | ·         ·/        ·         ·         ·  /      ·         ·
     | ·         /         ·         ·       / ·         ·         ·
     | ·        /·         ·         · /       ·         ·         ·
     | ·       / ·         ·      /  ·         ·         ·         ·
0,15 | ·       / ·         ·/        ·         ·         ·         ·
     | ·      /  ·     /   ·         ·         ·         ·         ·
     | ·     /   /         ·         ·         ·         ·         ·
0,06 | ·    B    ·         ·         ·         ·         ·         ·
     | ·         ·         ·         ·         ·         ·         ·
0,00 | ·         ·         ·         ·         ·         ·         ·
     +-+---------+---------+---------+---------+---------+---------+-- x
      0,1       0,2       0,3       0,4       0,5       0,6       0,7
```

### Q40

#### Solution

**1.1.5. Passage de D65 au blanc du plateau**

M s’éloigne du sommet bleu et se rapproche du côté rouge-vert, avec un déplacement marqué vers le rouge. Il faut **renforcer le rouge relativement au vert et surtout au bleu**. Comme le rouge est déjà au maximum, on **maintient le rouge à 100 %, on diminue le vert et on diminue davantage le bleu**. La lumière obtenue est plus chaude.

## 1.2. Calcul du niveau d’éclairement

### Q41

#### Solution

**1.2.1. Luminance nominale et constante de l’écran**

La ligne « Brightness » de l’annexe 17 donne pour le TH-55LFV70W une luminance nominale **$L_1=700\ \mathrm{cd/m^2}$**. Le modèle de l’écran est

$$L=k_L E_Y$$

Pour le blanc D65 à pleine commande, $E_{Y1}=1$. Le signal étant sans dimension,

$$\boxed{k_L=700\ \mathrm{cd/m^2}}$$

### Q42

#### Solution

**1.2.2. Luminance du blanc corrigé**

Le réglage du plateau fixe les trois commandes à 1, 0,51 et 0,19 dans l’ordre rouge, vert, bleu.

$$E_3=0{,}2126E_{R3}+0{,}7152E_{G3}+0{,}0722E_{B3}$$

$$E_3=0{,}2126+0{,}7152\times0{,}51+0{,}0722\times0{,}19$$

$$\boxed{E_3=0{,}59107}$$

La luminance réelle devient

$$L_3=k_L E_3$$

$$L_3=700\times0{,}59107\ \mathrm{cd/m^2}$$

$$\boxed{L_3\simeq414\ \mathrm{cd/m^2}}$$

Le blanc corrigé ne conserve que **59,1 % de la luminance native**, soit une baisse de **40,9 %**. Pour une exposition identique, la feuille blanche doit présenter à la caméra une luminance voisine de 414 cd/m².

## 2. Étude de l’alimentation électrique du plateau

### Q43

#### Solution

**2.1. Puissances maximales consommées**

Les valeurs unitaires à retenir sont les suivantes.

| Appareil | Source | Puissance active maximale |
|---|---|---:|
| Écran Panasonic TH-55LFV70W | Annexe 17, « Power Consumption » | **330 W** |
| Fresnel ARRI L7-TT | Annexe 19, « Typical Power », valeur maximale | **220 W** |
| ARRI SkyPanel SPC 120, référencé S120-C sur la fiche | Annexe 20, « Power Consumption » | **430 W** |

Les projecteurs tungstène-halogène consomment ensemble **6 000 W** d’après l’énoncé.

### Q44

#### Solution

**2.2. Puissance totale maximale**

On multiplie chaque puissance unitaire par l’effectif associé et on ajoute les deux consommations globales, dont les 1 100 W de l’amplificateur Nexo.

$$P_{\mathrm{totale}}=20P_{\text{écran}}+4P_{\mathrm{L7}}+3P_{\mathrm{SPC}}+P_{\text{tungstène}}+P_{\mathrm{ampli}}$$

$$P_{\mathrm{totale}}=(6\,600+880+1\,290+6\,000+1\,100)\ \mathrm{W}$$

$$\boxed{P_{\mathrm{totale}}=15\,870\ \mathrm{W}}$$

La puissance active maximale du plateau est donc de **15,87 kW**.

### Q45

#### Solution

**2.3. Nombre de départs de 16 A**

Pour un départ monophasé, la puissance apparente disponible est

$$S_{\text{départ}}=U I$$

$$S_{\text{départ}}=230\times16\ \mathrm{VA}$$

$$\boxed{S_{\text{départ}}=3\,680\ \mathrm{VA}}$$

Avec un facteur de puissance égal à 1, cela correspond à **3 680 W** pour 230 V et 16 A. Dans cette approximation et pour des charges répartissables,

$$n_{\min}=\left\lceil\frac{P_{\mathrm{totale}}}{P_{\text{départ}}}\right\rceil$$

$$n_{\min}=\left\lceil\frac{15\,870}{3\,680}\right\rceil$$

$$\boxed{n_{\min}=5}$$

Quatre départs ne couvriraient que 14,72 kW. **Cinq départs constituent le minimum théorique**. La vérification de chaque départ dépend des courants efficaces absorbés par les appareils qu’il alimente.

## 3. Étude de la prise de vue

### Q46

#### Solution

**3.1. Grandissement du gros plan**

Pour cadrer une hauteur objet $H$ de 30 cm sur la hauteur $h$ de 5,4 mm du capteur,

$$\lvert\gamma\rvert=\frac{h}{H}$$

$$\lvert\gamma\rvert=\frac{5{,}4}{300}$$

$$\boxed{\lvert\gamma\rvert=0{,}018}$$

Le grandissement en valeur absolue est de **1,8 %**. En convention algébrique, l’image réelle renversée a un grandissement négatif.

### Q47

#### Solution

**3.2. Focale nécessaire**

La relation de la page 13, avec les distances prises positives, est

$$\frac{1}{f'}=\frac{1}{AC}\left(\frac{1}{\lvert\gamma\rvert}+1\right)$$

On isole la focale et l’on exprime les 5,2 m en millimètres.

$$f'=\frac{AC\,\lvert\gamma\rvert}{1+\lvert\gamma\rvert}$$

$$f'=\frac{5\,200\times0{,}018}{1{,}018}\ \mathrm{mm}$$

$$\boxed{f'\simeq91{,}9\ \mathrm{mm}}$$

### Q48

#### Solution

**3.3. Compatibilité du Fujinon**

L’annexe 21 donne pour le **HA18×7.6BERD** une plage de **7,6 à 137 mm** sans multiplicateur, et de 15,2 à 274 mm avec le doubleur. La focale d’environ 92 mm appartient à la plage native. **Le gros plan est réalisable sans doubleur.**

## 4. Étude de la télécommande des projecteurs du plateau TV

## 4.1. Étude du protocole DMX-512 A

### Q49

#### Solution

**4.1.1. Canaux de température de couleur**

En mode 2, le tableau du L7-TT de l’annexe 19 affecte **deux canaux DMX** à la température de couleur CCT. Le canal relatif **3** transmet l’octet de poids fort (HI) et le **4** celui de poids faible (LO). L’ensemble commande la plage de 2 600 à 3 600 K.

### Q50

#### Solution

**4.1.2. Commande indépendante de F1 à F4**

Chaque projecteur emploie les canaux relatifs 1 et 2 pour l’intensité, 3 et 4 pour la température de couleur, 5 et 6 pour la correction vert-magenta. Il faut donc six canaux par appareil.

$$N_{\mathrm{DMX}}=n_{\mathrm{projecteurs}}\,n_{\text{canaux par projecteur}}$$

$$N_{\mathrm{DMX}}=4\times6$$

$$\boxed{N_{\mathrm{DMX}}=24}$$

On peut affecter les canaux 1 à 6 à F1, 7 à 12 à F2, 13 à 18 à F3 et 19 à 24 à F4.

### Q51

#### Solution

**4.1.3. Nombre de réglages sur 8 bits**

Un mot non signé de $b$ bits peut prendre $2^b$ valeurs. Pour le dimmer sur huit bits, le nombre de possibilités est

$$N_8=2^8$$

$$\boxed{N_8=256\ \text{valeurs}}$$

Les codes décimaux vont **de 0 à 255 inclus**.

### Q52

#### Solution

**4.1.4. Décodage du mot 1000 0000**

Seul le bit de rang 7 est à un.

$$k=2^7$$

$$\boxed{k=128}$$

Le mode 1 de l’annexe 19 associe 0 et 255 à 0 et 100 %. En supposant la réponse linéaire entre 0 et 1 000 lx,

$$E(k)=E_{\max}\frac{k}{2^8-1}$$

$$E(128)=1\,000\times\frac{128}{255}\ \mathrm{lx}$$

$$\boxed{E(128)\simeq501{,}96\ \mathrm{lx}}$$

La consigne représente **50,20 %** de la pleine échelle, soit environ **502 lx**.

### Q53

#### Solution

**4.1.5. Obtention de la consigne de 500 lx**

Le code idéal de demi-échelle serait

$$k_{\mathrm{cible}}=255\,\frac{E_{\mathrm{cible}}}{E_{\max}}$$

$$k_{\mathrm{cible}}=127{,}5$$

Les codes 127 et 128 donnent environ 498,04 et 501,96 lx. **Le code 128 convient à la précision du réglage**, avec un excès de 1,96 lx, soit 0,39 %. **La valeur exacte de 500 lx est entre deux codes** sur cette échelle linéaire.

### Q54

#### Solution

**4.1.6. Nombre de réglages sur 16 bits**

Deux octets indépendants de 256 possibilités chacun donnent

$$N_{16}=2^{16}$$

$$\boxed{N_{16}=65\,536\ \text{valeurs}}$$

Les codes vont **de 0 à 65 535 inclus**.

### Q55

#### Solution

**4.1.7. Quanta d’éclairement**

Un changement d’une unité du code entier correspond à un pas de réglage. Sur une échelle linéaire incluant ses deux extrémités,

$$q(b)=\frac{E_{\max}-E_{\min}}{2^b-1}$$

En mode 1 sur huit bits,

$$q_1=\frac{1\,000}{255}\ \mathrm{lx}$$

$$\boxed{q_1\simeq3{,}92\ \mathrm{lx}}$$

En mode 2 sur seize bits,

$$q_2=\frac{1\,000}{65\,535}\ \mathrm{lx}$$

$$\boxed{q_2\simeq0{,}0153\ \mathrm{lx}}$$

### Q56

#### Solution

**4.1.8. Intérêt perceptif du réglage sur 16 bits**

Le seuil de perception donné au voisinage de 500 lx vaut

$$\Delta E_{\mathrm{seuil}}=0{,}05\,E_{\mathrm{cible}}$$

$$\boxed{\Delta E_{\mathrm{seuil}}=25\ \mathrm{lx}}$$

Le pas de 3,92 lx en mode 1 et celui de 0,0153 lx en mode 2 sont tous deux inférieurs à 25 lx. **Pour ce réglage fixe à 500 lx, les huit bits suffisent.** Les seize bits améliorent la finesse de commande sans avantage visuel décelable selon le critère fourni.

## 5. Étude acoustique de la salle d’écoute

### Q57

#### Solution

**5.1. Signification du format 5.1**

Le **5** désigne cinq canaux principaux, gauche, centre, droite, surround gauche et surround droit, repérés G, C, D, AG et AD sur le schéma. Le **.1** désigne le canal d’effets à basses fréquences **LFE**, de bande passante limitée, destiné au caisson de graves. Seuls les cinq canaux principaux interviennent dans la suite.

### Q58

#### Solution

**5.2. Référence du dBu**

Pour une tension efficace $U$, le niveau en dBu est défini par

$$L_U=20\log_{10}\left(\frac{U}{U_0}\right)$$

La tension correspondant à 0 dBu est **775 mV efficaces**.

$$\boxed{U_0=0{,}775\ \mathrm{V}}$$

### Q59

#### Solution

**5.3. Niveau à 1 m pour une entrée de −6 dBu**

La ligne « Analog input level for 100 dB SPL at 1 m » de l’annexe 22 indique une entrée de −6 dBu. À la sensibilité de référence d’une Genelec 8240A, on obtient donc

$$\boxed{N(1)=100\ \text{dB SPL}}$$

### Q60

#### Solution

**5.4. Niveau à 1 m pour une entrée de +4 dBu**

À gain constant en régime linéaire, le rapport des pressions acoustiques suit le rapport des tensions d’entrée. La variation de niveau en dB est donc la même.

$$\Delta L_U=L_{U,2}-L_{U,1}$$

$$\Delta L_U=[4-(-6)]\ \mathrm{dB}$$

Le niveau acoustique à 1 m augmente de 10 dB.

$$N'_1=N(1)+\Delta L_U$$

$$\boxed{N'_1=110\ \text{dB SPL}}$$

On retrouve la valeur demandée avant le réglage d’atténuation.

### Q61

#### Solution

**5.5. Niveau de la voie centrale au point d’écoute**

Après réglage, chaque enceinte produit **86 dB SPL à 1 m**. En champ libre, la pression acoustique décroît comme l’inverse de la distance. Pour une distance de référence $r_0$ de 1 m et une distance d’écoute $r$ de 2,5 m, on obtient

$$N_c=N''(1)-20\log_{10}\left(\frac{r}{r_0}\right)$$

$$N_c=86-20\log_{10}(2{,}5)$$

$$\boxed{N_c\simeq78{,}04\ \text{dB SPL}}$$

### Q62

#### Solution

**5.6. Niveaux des quatre autres voies**

Le schéma place les cinq enceintes à la même distance de l’auditeur. Chacune fournit le même niveau à 1 m et subit la même atténuation en champ libre.

| Voie | Niveau au point d’écoute |
|---|---:|
| Gauche, $N_g$ | **78,04 dB SPL** |
| Droite, $N_d$ | **78,04 dB SPL** |
| Arrière gauche, $N_{ag}$ | **78,04 dB SPL** |
| Arrière droite, $N_{ad}$ | **78,04 dB SPL** |

### Q63

#### Solution

**5.7. Niveau acoustique total**

Pour cinq sources supposées **non corrélées**, les moyennes des carrés des pressions acoustiques s’additionnent. Toutes les voies ayant le même niveau au point d’écoute,

$$N_T=10\log_{10}\left(5\times10^{N_c/10}\right)$$

$$N_T=N_c+10\log_{10}(5)$$

$$N_T=86-20\log_{10}(2{,}5)+10\log_{10}(5)$$

$$\boxed{N_T\simeq85{,}03\ \text{dB SPL}}$$

**La cible de 85 dB SPL est retrouvée à la précision du sujet.** La valeur non arrondie la dépasse d’environ 0,03 dB.

## Bilan

**Technologie.** Les deux caméscopes enregistrent le 1080/50i en AVC-Intra 100 sur P2. Les 64 lectures exigent 896 Mo/s. Les huit châssis installés couvrent ce besoin et offrent 128 To en miroir, soit environ 2 560 h pour 1 500 h demandées. Un /23 par VLAN assure la réserve d’adresses. La qualification Avid du Xeon suppose deux processeurs.

**Physique.** Le blanc adapté à 3 200 K atteint environ 414 cd/m². Les appareils totalisent 15,87 kW, soit cinq départs au minimum dans le modèle retenu. Le zoom couvre la focale de 92 mm. Les 24 canaux DMX commandent les quatre Fresnel en mode 2, même si huit bits suffisent pour le réglage visuel à 500 lx. Les cinq enceintes réglées à 86 dB SPL à 1 m produisent ensemble environ 85 dB SPL au point d’écoute.
