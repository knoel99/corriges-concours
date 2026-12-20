# BTS Audiovisuel — e3 bts mav metiers du montage et de la postproduction — 2017 montage corrige 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commits/master/2017/bts/bts_audiovisuel_e3-bts-mav-metiers-du-montage-et-de-la-postproduction-2017-montage-corrige_2017/guide.md) |

## Présentation du sujet

L’épreuve U3 de physique et technologie des équipements et supports (session 2017, coefficient 3) porte sur la production quotidienne d’un journal télévisé franco-allemand en 1080/50i. Les six heures se partagent entre technologie et physique, à raison de trois heures par partie, sur copies séparées. Une calculatrice autonome est autorisée. Le document réponse n° 1 est à rendre avec la copie de physique.

La première partie examine les caméscopes de reportage et leurs supports, le dimensionnement du stockage partagé et du réseau, puis la qualification des stations de montage. La deuxième partie étudie la colorimétrie du plateau, son alimentation électrique, la prise de vue, la commande des projecteurs en DMX et l’acoustique de la salle d’écoute.

Pour s’entraîner dans les conditions de l’épreuve, prévoir deux séances de trois heures. En technologie, les relevés sur les caméscopes et les stations peuvent être traités rapidement. Garder du temps pour vérifier le nombre de flux, la marge de stockage et les bornes des sous-réseaux. En physique, réserver quelques minutes au report des points sur le document réponse avant de passer aux calculs de focale et de niveaux acoustiques.

Chercher d’abord chaque réponse, puis ouvrir une indication si nécessaire. Pour les applications numériques, écrire la grandeur attendue et l’unité avant de prendre la calculatrice.

## Première partie — Technologie des équipements et supports

Les 35 questions suivent le parcours d’un sujet de JT, depuis la caméra de reportage jusqu’à la station de montage. Relier chaque réponse à une contrainte de production mesurable ou à une ligne précise d’une annexe.

### 1. Étude des équipements de reportage

### 1.1. Étude des caractéristiques des caméscopes

**Rappel de cours.** La réponse d’un caméscope dépend à la fois du flux qui atteint le capteur, du spectre de la lumière et des conditions de mesure. Une roue ND agit sur le flux. La balance des blancs agit sur les contributions chromatiques. Pour comparer des sensibilités, garder fixes le niveau vidéo de référence, l’éclairement et le mode de fonctionnement.

### Q1.1.1

> [!INDICATION]
> Dans les deux fiches, distinguer la roue de densité neutre du réglage de balance des blancs.

#### Solution

Les deux modèles disposent d’une roue de filtres neutres ND (clair, 1/4, 1/16, 1/64) pour réduire le flux lumineux sans modifier volontairement sa couleur. L’**AJ-PX5000G** offre en plus une roue de conversion colorimétrique avec des positions 3 200, 4 300, 5 600 et 6 300 K. L’**AG-HPX610** adapte électroniquement la balance des blancs, avec notamment des préréglages à 3 200 K (tungstène) et 5 600 K (lumière du jour).

### Q1.1.2

> [!INDICATION]
> Relever séparément la technologie, le nombre et la taille des capteurs. Comparer ensuite la définition d’un capteur à la définition d’une image complète.

#### Solution

L’AJ-PX5000G utilise trois capteurs MOS de type 2/3 de pouce, de 2,2 mégapixels chacun. L’AG-HPX610 utilise un seul capteur MOS de type 2/3 de pouce. Son nombre de pixels n’est pas indiqué à l’annexe 2 : la valeur de 2,2 mégapixels retenue ici ne se lit pas dans le sujet.

Une image HD de la chaîne contient le nombre suivant de pixels actifs.

$$N = 1\,920 \times 1\,080$$

$$N = 2\,073\,600\ \text{pixels}$$

**Les 2,2 mégapixels par capteur de l’AJ-PX5000G suffisent** pour la définition de production.

> [!PIEGE]
> Le total des échantillons fournis par trois capteurs couleur ne donne pas la définition spatiale d’une seule image. Comparer le nombre de photosites d’un capteur à celui des pixels actifs.

### Q1.1.3

> [!INDICATION]
> Comparer les nombres d’ouverture à éclairement et niveau de sortie identiques. Quel modèle peut davantage fermer son diaphragme ?

#### Solution

En 1080/50i, en mode normal et sous 2 000 lx, l’AJ-PX5000G est donné pour **F/10** et l’AG-HPX610 pour **F/13**. À éclairement égal, l’AG-HPX610 peut travailler avec une ouverture plus petite pour le niveau vidéo de référence. **C’est le caméscope le plus sensible des deux.**

> [!METHODE]
> Une ouverture F/13 est physiquement plus fermée que F/10 à focale égale. À niveau de sortie identique sous le même éclairage, pouvoir fermer davantage traduit une meilleure sensibilité.

### Q1.1.4

> [!INDICATION]
> Comparer les rapports en dB pour le même mode de prise de vue. Identifier ce qui augmente quand le bruit devient plus faible à signal fixé.

#### Solution

Le rapport signal sur bruit est de **62 dB pour l’AJ-PX5000G** et de **59 dB pour l’AG-HPX610**. L’AJ-PX5000G est donc le meilleur sur ce critère.

### Q1.1.5

> [!INDICATION]
> Vérifier simultanément le codec, la définition et le mode entrelacé dans la liste des enregistrements possibles.

#### Solution

Les fiches techniques prévoient toutes deux l’**enregistrement en AVC-Intra 100 en 1080/50i**, soit 50 trames entrelacées par seconde pour une image de 1 920 × 1 080 pixels. Les deux caméscopes conviennent au format de production.

### Q1.1.6

> [!INDICATION]
> Imaginer une action qui commence alors que le caméscope est en veille. Où peuvent être conservées les dernières secondes avant le déclenchement ?

#### Solution

En veille, le Pre Rec conserve en continu les dernières secondes d’image et de son dans une mémoire tampon. Au déclenchement, le caméscope écrit cette séquence sur le support, puis poursuit l’enregistrement. En reportage, on récupère ainsi le début d’une action qui s’est produite avant la réaction de l’opérateur.

### Q1.1.7

> [!INDICATION]
> Hiérarchiser les critères propres au reportage, notamment la lumière disponible et la maniabilité.

> [!INDICATION]
> Vérifier ensuite que le modèle pressenti accepte le format de la chaîne et identifier le critère sur lequel l’autre reste meilleur.

#### Solution

**L’AG-HPX610 est le choix le plus adapté au reportage courant.** À 2 000 lx, son F/13 traduit une meilleure sensibilité. Le boîtier de 2,8 kg est aussi plus léger que celui de l’AJ-PX5000G (3,4 kg). Il enregistre au format de la chaîne et assure le préenregistrement. L’AJ-PX5000G garde l’avantage en rapport signal sur bruit et offre des filtres supplémentaires de conversion colorimétrique.

### 1.2. Étude des caractéristiques des supports d’enregistrement

**Rappel de cours.** Le débit est une quantité par unité de temps. Une fois tous les débits ramenés en bit/s, on additionne les flux simultanés. Une multiplication par la durée donne un nombre de bits. Une conversion par 8 donne les octets portés sur un support. Les annexes utilisent des préfixes décimaux.

### Q1.2.1

> [!INDICATION]
> Former le débit d’une voie audio à partir du nombre d’échantillons par seconde et de la taille de chaque échantillon.

> [!INDICATION]
> Passer aux quatre voies, puis additionner les débits audio et vidéo dans la même unité.

#### Solution

Avec quatre canaux PCM à 48 kHz et 24 bits, le débit audio net vaut, pour $n$ canaux de fréquence d’échantillonnage $f_e$ et de résolution $b$ bits par échantillon,

$$D_{\mathrm{audio}} = n f_e b$$

$$D_{\mathrm{audio}} = 4{,}608\ \mathrm{Mbit/s}$$

Pour la vidéo AVC-Intra 100 à 100 Mbit/s, le débit net cumulé vaut

$$D_{\mathrm{total}} = D_{\mathrm{vidéo}} + D_{\mathrm{audio}}$$

$$\boxed{D_{\mathrm{total}} = 104{,}608\ \mathrm{Mbit/s}}$$

### Q1.2.2

> [!INDICATION]
> Chercher le support que les deux caméscopes peuvent utiliser directement, puis vérifier dans le tableau qu’il accepte le codec et le format d’image.

#### Solution

L’AJ-PX5000G prend en charge les cartes **P2 et microP2**. La fiche de l’AG-HPX610 indique les cartes **P2**. La **carte P2 série F** est un choix commun pour l’AVC-Intra 100. La série E est également compatible et offre le même débit de lecture maximal.

### Q1.2.3

> [!INDICATION]
> Exprimer le débit de lecture maximal et le débit des médias vidéo dans la même unité. Relier leur quotient au temps de transfert d’un clip.

#### Solution

L’annexe 5 donne des débits de lecture maximaux de 640 Mbit/s en série R, 800 Mbit/s en série A et **1,2 Gbit/s** en séries E et F. Pour les seuls médias vidéo, le facteur théorique sur la série F est

$$n = \frac{D_{\mathrm{lecture}}}{D_{\mathrm{vidéo}}}$$

$$n = \frac{1\,200}{100}$$

$$\boxed{n = 12}$$

Ce débit correspond à un ingest pouvant atteindre **douze fois le temps réel** dans des conditions idéales.

> [!METHODE]
> Si un clip dure $t$ secondes, son flux vidéo occupe $D_{\mathrm{vidéo}}t$ bits. À débit de lecture constant, le temps de transfert est la taille divisée par le débit de lecture. On obtient ainsi le facteur de vitesse en divisant le temps réel par le temps de transfert. L’interface, les pistes audio et les autres données peuvent allonger le transfert.

### Q1.2.4

> [!INDICATION]
> Convertir la durée en secondes. L’image et les quatre voies audio occupent la carte pendant la même durée.

> [!INDICATION]
> Convertir ensuite le nombre de bits en octets et comparer les hypothèses du modèle au temps annoncé par le constructeur.

#### Solution

Les rushs comportent une vidéo à 100 Mbit/s et quatre canaux PCM à **48 kHz et 24 bits**. Les deux débits s’appliquent à toute la durée $t$. On convertit les bits en octets en divisant par 8.

$$V = \frac{(D_{\mathrm{vidéo}} + D_{\mathrm{audio}})t}{8}$$

$$V = \frac{104\,608\,000 \times 64 \times 60}{8}$$

$$\boxed{V = 50\,211\,840\,000\ \mathrm{octets}}$$

L’estimation des seuls flux utiles est de **50,21 Go** en unités décimales, ce qui ne correspond pas à l’annonce : le constructeur donne environ 64 minutes d’AVC-Intra 100 pour une carte de capacité nominale 64 Go. Le temps annoncé tient compte du format d’enregistrement et de sa gestion (encapsulation, métadonnées, timecode, données de gestion et de protection, éventuels proxys), ainsi que de la capacité effectivement utilisable. Les données fournies n’en détaillent pas le surcoût.

> [!PIEGE]
> La durée doit multiplier la somme des débits. Multiplier seulement le débit vidéo par la durée puis lui ajouter le débit audio mélange des bits et des bits par seconde.

### Q1.2.5

> [!INDICATION]
> Relever la ligne SHQ 2ch MOV et lire la colonne qui décrit le débit de la seule vidéo.

> [!INDICATION]
> Pour le débit HD non comprimé, compter les trames par paire et faire le bilan des échantillons Y, Cb et Cr pour deux pixels.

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

> [!METHODE]
> Le 4:2:2 conserve un échantillon Y par pixel. Un échantillon Cb et un échantillon Cr sont partagés entre deux pixels voisins. Sur deux pixels de 10 bits par échantillon, le groupe compte donc 40 bits.

### Q1.2.6

> [!INDICATION]
> Relier le choix au montage dans un délai court et à la conservation de la qualité d’image. Distinguer ce qui tient au codec de ce que permet la carte.

#### Solution

L’AVC-Intra 100 conserve la définition HD et un échantillonnage 4:2:2 sur 10 bits, avec un débit compatible avec le stockage et le montage du JT. Chaque image est codée indépendamment, ce qui facilite l’accès précis aux images lors du montage. La carte P2 série F, commune aux deux caméscopes, permet un transfert des rushs plus rapide que le temps réel. **Le couple AVC-Intra 100 et P2 convient à la qualité et aux délais de production du journal.**

### 2. Analyse du workflow

### 2.1. Analyse du serveur SAN ISIS 7500

**Rappel de cours.** Dimensionner le débit et l’espace de stockage exige deux calculs. Le débit doit absorber le maximum de flux demandés au même instant. La capacité utile fixe la durée du stock de médias. La redondance de protection diminue cette capacité utile.

### Q2.1.1

> [!INDICATION]
> Dans l’annexe 6, repérer la ligne AVC-Intra 100 1080i/50 et la colonne par flux. Lire aussi les conditions audio de l’essai.

#### Solution

L’annexe 6 donne **14 Mo/s par flux AVC-Intra 100 en 1080i/50** pour le dimensionnement du SAN. Ses conditions de test incluent jusqu’à huit pistes audio à 48 kHz et 16 bits. Le calcul sur débits nominaux donne

$$D_{\mathrm{test,net}} = 100 \times 10^6 + 8 \times 48\,000 \times 16$$

$$D_{\mathrm{test,net}} = 106{,}144\ \mathrm{Mbit/s}$$

Soit 13,268 Mo/s pour les flux utiles. Le dimensionnement se fait avec les **14 Mo/s** du tableau constructeur.

### Q2.1.2

> [!INDICATION]
> Compter les flux pour chaque famille de stations avant d’appliquer le débit par flux.

#### Solution

Les 12 clients Media Composer demandent 48 flux et les 8 clients News Cutter en demandent 16. Le débit cumulé vaut

$$D_{\mathrm{SAN}} = (12 \times 4 + 8 \times 2) \times 14\ \mathrm{Mo/s}$$

$$\boxed{D_{\mathrm{SAN}} = 896\ \mathrm{Mo/s}}$$

### Q2.1.3

> [!INDICATION]
> Comparer le débit de l’ensemble des clients avec celui d’un seul châssis. Choisir l’arrondi qui garantit la capacité requise.

#### Solution

L’annexe 7 annonce **400 Mo/s par châssis**. En additionnant les bandes passantes des châssis pour le scénario prévu, le nombre minimal est

$$n_{\min} = \left\lceil \frac{896}{400} \right\rceil$$

$$\boxed{n_{\min} = 3\ \text{châssis}}$$

Deux châssis fourniraient 800 Mo/s. Trois châssis fournissent 1 200 Mo/s.

> [!METHODE]
> Pour vérifier l’arrondi, chiffrer les capacités juste en dessous et juste au-dessus de la demande. Cette vérification s’applique aussi aux départs électriques en physique.

### Q2.1.4

> [!INDICATION]
> Utiliser le tableau des pannes pour identifier les modes protecteurs. Comparer ensuite l’occupation du stockage et la manière dont les données manquantes sont retrouvées.

#### Solution

- **Mirrored (miroir)** — chaque bloc est stocké en deux exemplaires sur des éléments de stockage distincts. Une panne d’élément est tolérée. La seconde copie mobilise la moitié de la capacité brute.
- **RAID 6** — les données et deux informations de parité sont réparties sur le groupe. Ce mode tolère deux pannes d’éléments dans le groupe, au prix du calcul et de l’écriture des parités. Pour $n$ éléments de même capacité, l’espace utile équivaut à $n-2$ éléments. Par exemple, un groupe de six conserve l’équivalent de quatre, contre trois en miroir.

**Avantages et inconvénients.** Le miroir ne demande aucun calcul de parité et tolère une panne, mais il divise la capacité utile par deux. Le RAID 6 tolère deux pannes et conserve davantage de capacité que le miroir, mais il impose le calcul et l’écriture des parités.

> [!METHODE]
> Le miroir récupère les données à partir de leur seconde copie. Avec la double parité, le système reconstitue les données à partir des éléments restants et des informations de redondance. La parité consomme l’équivalent de deux éléments quelle que soit la taille du groupe.

### Q2.1.5

> [!INDICATION]
> Associer les valeurs minimale et maximale du nombre de châssis aux capacités minimale et maximale des unités de stockage.

#### Solution

Un Engine comprend 16 unités de stockage ISIS (blades), proposées en 2, 4 ou 8 To chacune. Le système admet de 1 à 24 Engines. Les capacités brutes extrêmes valent

$$C_{\min} = 1 \times 16 \times 2\ \mathrm{To}$$

$$\boxed{C_{\min} = 32\ \mathrm{To}}$$

$$C_{\max} = 24 \times 16 \times 8\ \mathrm{To}$$

$$\boxed{C_{\max} = 3\,072\ \mathrm{To}}$$

Le maximum correspond à **environ 3 Po**, conformément à l’ordre de grandeur annoncé.

### Q2.1.6

> [!INDICATION]
> Calculer la capacité physique de tous les châssis, puis déterminer la fraction utilisée par une seule copie des données.

#### Solution

La configuration installée comporte huit châssis de 16 unités i2000 de 2 To. En miroir, la moitié de la capacité brute est disponible.

$$C_{\mathrm{utile}} = \frac{8 \times 16 \times 2\ \mathrm{To}}{2}$$

$$\boxed{C_{\mathrm{utile}} = 128\ \mathrm{To}}$$

### Q2.1.7

> [!INDICATION]
> Repérer en annexe 6 le volume par heure et choisir des unités décimales cohérentes avec les To du constructeur.

#### Solution

L’annexe 6 compte environ 50 Go par heure d’AVC-Intra 100. La durée estimée est le quotient de la capacité utile par le volume horaire.

$$t_{\max} = \frac{128\,000\ \mathrm{Go}}{50\ \mathrm{Go/h}}$$

$$\boxed{t_{\max} \simeq 2\,560\ \mathrm{h}}$$

**La chaîne dispose de la capacité requise**, puisque 2 560 h dépassent les 1 500 h demandées.

> [!PIEGE]
> En unités décimales, 128 To valent 128 000 Go. Le volume horaire est une donnée approximative. L’estimation de la durée se confronte donc à l’exigence avec sa marge de 1 060 h.

### 2.2. Étude du réseau de postproduction

**Rappel de cours.** Un VLAN partitionne le domaine de diffusion Ethernet. Le plan IPv4 associe ensuite un sous-réseau à chaque VLAN. Dans les préfixes de l’exercice, le premier et le dernier numéro du bloc sont réservés au réseau et à la diffusion.

### Q2.2.1

> [!INDICATION]
> Se demander quels équipements reçoivent une trame de diffusion lorsqu’un même ensemble de commutateurs dessert plusieurs réseaux logiques.

#### Solution

Un **VLAN** (*Virtual Local Area Network*) est un réseau local virtuel qui associe logiquement des ports ou des équipements au sein d’un même domaine de diffusion. Plusieurs VLAN peuvent partager une infrastructure physique. La séparation limite la diffusion des trames et facilite l’administration du réseau.

### Q2.2.2

> [!INDICATION]
> Convertir le dernier octet du masque en binaire et compter ses bits d’hôte.

> [!INDICATION]
> Appliquer le masque aux deux adresses. Distinguer les adresses possibles de celles effectivement configurées dans le tableau.

#### Solution

Le masque des ISS-2 est **255.255.255.192**, soit **/26**. Le dernier octet du masque comporte deux bits à 1, ce qui laisse six bits d’hôte.

$$N_{\mathrm{hôtes}} = 2^6 - 2$$

$$\boxed{N_{\mathrm{hôtes}} = 62\ \text{par VLAN}}$$

Un ET bit à bit entre une adresse de la plage et le masque donne l’adresse réseau. Par exemple, le dernier octet 131 donne 128 après application du masque 192. La plage configurée dans l’annexe, de .131 à .181, contient 51 adresses et constitue une partie des 62 adresses utilisables du sous-réseau.

| VLAN | Adresse réseau | Hôtes utilisables | Diffusion |
| --- | --- | --- | --- |
| left | **10.105.36.128** | 10.105.36.129 à 10.105.36.190 | 10.105.36.191 |
| right | **10.105.37.128** | 10.105.37.129 à 10.105.37.190 | 10.105.37.191 |

> [!METHODE]
> Un masque /26 découpe le dernier octet en blocs de 64. Les adresses du document tombent dans le bloc qui commence à .128. L’adresse de diffusion est le dernier numéro de ce bloc.

### Q2.2.3

> [!INDICATION]
> Distinguer une communication entre machines d’un même sous-réseau d’une communication vers une adresse extérieure.

#### Solution

Une **passerelle par défaut** donne accès aux destinations hors du sous-réseau via un routeur ou un commutateur de niveau 3. Pour les échanges à l’intérieur de chacun des deux VLAN indépendants, les équipements communiquent directement. La passerelle, activée dans l’exemple de l’annexe 10, est nécessaire pour atteindre un autre sous-réseau en l’absence d’une route plus spécifique.

### Q2.2.4

> [!INDICATION]
> Lire une seule colonne de l’annexe 11. Compter les adresses des unités de stockage et celle du commutateur.

#### Solution

Chaque Engine nécessite par VLAN une adresse pour chacune des **16 unités de stockage** et une adresse pour le **commutateur ISS** de ce VLAN. Il faut donc **17 adresses par VLAN**, soit 34 pour les deux VLAN.

### Q2.2.5

> [!INDICATION]
> Dénombrer les adresses des huit châssis et des équipements externes pour un seul VLAN. Ajouter la réserve à ce bilan.

#### Solution

Les huit Engines nécessitent $8 \times 17$ adresses par VLAN, soit 136. Les autres équipements de la liste nécessitent chacun une adresse sur chaque VLAN.

$$N_{\mathrm{autres}} = 2 + 20 + 6 + 5 + 5 + 1 + 2 + 2 + 2 + 2 + 8 + 16$$

$$N_{\mathrm{autres}} = 71$$

Avec les 100 adresses de réserve prévues,

$$N_{\mathrm{VLAN}} = 136 + 71 + 100$$

$$\boxed{N_{\mathrm{VLAN}} = 307\ \text{adresses par VLAN}}$$

### Q2.2.6

> [!INDICATION]
> Essayer les masques par ordre de taille croissante et retirer les adresses réseau et de diffusion à chaque essai.

> [!INDICATION]
> Une fois le préfixe choisi, vérifier l’alignement des blocs et leur absence de recouvrement.

#### Solution

Un /24 ne laisse que 254 adresses d’hôte. Avec neuf bits d’hôte, le /23 fournit

$$N_{\mathrm{hôtes}} = 2^9 - 2$$

$$N_{\mathrm{hôtes}} = 510$$

**Le masque le plus restrictif qui convient est 255.255.254.0 (/23).** On choisit deux réseaux distincts à troisième octet pair.

| VLAN | Réseau | Première adresse utilisable | Dernière adresse utilisable |
| --- | --- | --- | --- |
| 10 | 192.168.10.0/23 | **192.168.10.1** | **192.168.11.254** |
| 20 | 192.168.20.0/23 | **192.168.20.1** | **192.168.21.254** |

> [!METHODE]
> Avec un /23, le bloc d’adresses couvre deux valeurs successives du troisième octet. Un début sur un troisième octet pair garantit l’alignement. Le .255 du premier /24 apparent et le .0 du second appartiennent à l’intérieur du bloc /23.

### 3. Étude des équipements de post-production

### 3.1. Analyser les performances matérielles des stations informatiques

**Rappel de cours.** Lire les tableaux au niveau du composant puis au niveau de la configuration qualifiée. La référence d’un composant doit correspondre, et les autres contraintes de sa ligne, comme le nombre de processeurs et l’affectation des slots, doivent être vérifiées.

### Q3.1.1

> [!INDICATION]
> Repérer dans la fiche HP les paramètres distincts que sont les cœurs, les cycles par seconde et la mémoire au plus près du processeur.

#### Solution

Le **Xeon E5-2630 v3** comporte **8 cœurs**, fonctionne à **2,4 GHz** en fréquence de base et dispose de **20 Mo de cache**. Le processeur exécute les instructions des logiciels. Plusieurs cœurs peuvent traiter des tâches simultanément si la charge est parallélisable. La fréquence donne le nombre de cycles d’horloge par seconde. Le cache conserve à proximité du processeur des données et instructions récemment ou fréquemment utilisées pour réduire les accès à la RAM.

### Q3.1.2

> [!INDICATION]
> Chercher le suffixe exact du Xeon dans l’annexe 13 et lire la configuration complète de la ligne où il apparaît.

#### Solution

**Le Xeon E5-2630 v3 à 2,4 GHz figure dans la configuration HP Z840 qualifiée par Avid** en annexe 13. Cette configuration prévoit deux processeurs de ce modèle.

### Q3.1.3

> [!INDICATION]
> Comparer la capacité installée au maximum du constructeur. Quel type d’accès évite-t-on quand les données de travail restent en mémoire ?

#### Solution

La station est équipée de **32 Go de RAM** et la HP Z840 peut accueillir **jusqu’à 1 To** selon les spécifications de l’annexe 12, avec une configuration adaptée (16 emplacements DIMM avec deux processeurs). Davantage de RAM permet de garder plus de données de travail et d’applications en mémoire vive. On limite ainsi le recours au fichier d’échange sur le stockage, plus lent.

### Q3.1.4

> [!INDICATION]
> Dans l’annexe 16, relever les lignes qui mentionnent effectivement l’ISIS 7500. Distinguer la vitesse d’un port du débit cumulé des deux ports.

#### Solution

| Liaison client certifiée (annexe 16) | Débit nominal |
| --- | --- |
| ISIS Single 1 Gb Ethernet Client | **1 Gbit/s** |
| ISIS Dual 1 Gb Ethernet Client | **1 Gbit/s par lien**, soit deux liens à 1 Gbit/s |
| ISIS Hi-res (single 10 Gbit) Client | **10 Gbit/s** |

Le débit des deux liens du client Dual atteint 2 Gbit/s au total si la charge est répartie sur les deux liens.

> [!PIEGE]
> Les débits Ethernet sont exprimés en bits par seconde. La présence de deux interfaces ne fait pas passer un lien physique à 2 Gbit/s.

### Q3.1.5

> [!INDICATION]
> Chercher dans l’affectation des slots Avid la ligne qui mentionne les cartes Ethernet ISIS.

#### Solution

Le **slot PCIe n° 4** est l’emplacement prévu par le plan de configuration Avid de l’annexe 14 pour la carte réseau.

### 3.2. Analyse des fonctionnalités logicielles

**Rappel de cours.** La compatibilité se décide sur trois données du dossier de 2017. Le constructeur décrit les systèmes que la machine prend en charge, Avid qualifie des éditions précises, et la version de Media Composer impose ses propres conditions.

### Q3.2.1

> [!INDICATION]
> Distinguer les fonctions qui arbitrent l’accès au matériel de celles qu’effectue une application de montage.

#### Solution

Le système d’exploitation gère les ressources de la machine (processeur, mémoire, fichiers et périphériques) et les droits d’accès. Il fournit les services et interfaces qui permettent de lancer, d’exécuter et de contrôler les applications.

### Q3.2.2

> [!INDICATION]
> Lire la liste du constructeur de la station avant de chercher les restrictions imposées par Avid.

#### Solution

La fiche du dossier mentionne **Windows 10 Pro et Home (64 bits)**, **Windows 8.1 Pro (64 bits)** et **Windows 7 Pro (64 bits)**. La station prend également en charge **Linux**, par exemple Red Hat Enterprise Linux.

### Q3.2.3

> [!INDICATION]
> Faire l’intersection des listes HP et Avid, en tenant compte de l’édition, de l’architecture et du numéro de Service Pack.

#### Solution

Parmi les systèmes identifiés pour cette station, les versions qualifiées dans la configuration Avid du dossier sont **Windows 8.1 Pro 64 bits** et **Windows 7 Pro 64 bits avec Service Pack 1**.

### Q3.2.4

> [!INDICATION]
> Croiser les systèmes retenus avec la ligne Media Composer 8.x et choisir la version de Windows la plus récente dans ce dossier.

#### Solution

La version la plus récente du système qui permet d’exploiter **Media Composer 8.2.0** avec cette configuration qualifiée est **Windows 8.1 Pro 64 bits**.

> [!METHODE]
> Pour un exercice de qualification, la version la plus récente se trouve dans le tableau de qualification de l’annexe 15. La mention de Windows 10 dans la fiche HP établit uniquement la prise en charge par la station.

## Deuxième partie — Physique

Les 28 questions passent de la lumière émise par les écrans à celle reçue sur le plateau, puis au cadrage et à l’écoute. Trois modèles reviennent dans les calculs. Le signal de luminance est une somme pondérée, le dimmer est supposé linéaire et la propagation acoustique se fait en champ libre.

### 1. Étude des écrans de diffusion et de l’éclairage du plateau

### 1.1. Étude du réglage colorimétrique

**Rappel de cours.** Dans le plan CIE $xy$, la position représente la chromaticité. La synthèse additive des trois primaires donne des points à l’intérieur de leur triangle. La luminance correspond à une autre grandeur, liée à la quantité de lumière émise dans une direction.

### Q1.1.1

> [!INDICATION]
> Identifier ce que désignent la lettre D et le nombre dans le nom d’un illuminant de référence. Préciser l’unité de la grandeur associée.

#### Solution

**D65 est un illuminant normalisé représentatif de la lumière du jour**, de température de couleur proximale d’environ **6 504 K**, couramment arrondie à 6 500 K. Cette température se réfère à la couleur du rayonnement d’un corps noir proche de celle de l’illuminant.

### Q1.1.2

> [!INDICATION]
> Observer le signe des coefficients de luminance et la borne supérieure commune aux trois commandes.

#### Solution

Les trois coefficients de luminance sont strictement positifs et leur somme vaut 1. Avec des commandes comprises entre 0 et 1, la luminance de 100 % exige que **chacune des commandes $E_{R1}$, $E_{G1}$ et $E_{B1}$ vaille 1**.

### Q1.1.3

> [!INDICATION]
> Remplacer chaque commande par la valeur du blanc nominal. Calculer une fois le dénominateur qui sert aux deux coordonnées.

#### Solution

On remplace chacune des trois commandes par 1 dans les expressions données. Le dénominateur commun vaut 3,0395.

$$x = \frac{0{,}4123 + 0{,}3576 + 0{,}1805}{3{,}0395}$$

$$y = \frac{0{,}2126 + 0{,}7152 + 0{,}0722}{3{,}0395}$$

$$\boxed{x \simeq 0{,}3127}$$

$$\boxed{y \simeq 0{,}3290}$$

On retrouve les coordonnées du blanc D65 aux arrondis du sujet.

### Q1.1.4

> [!INDICATION]
> Reporter les coordonnées fournies avec les axes dans le bon ordre. Utiliser E comme origine de la comparaison des deux blancs.

> [!INDICATION]
> Prolonger mentalement les directions qui vont de E vers chaque point vers les régions colorées du diagramme.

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

> [!METHODE]
> Une fois les points primaires placés, relier R, G et B permet de contrôler que D65 et M sont tous deux à l’intérieur du triangle. Comparer les directions à partir de E pour qualifier la dominante, puis la longueur des déplacements pour expliquer pourquoi celle de D65 est faible.

### Q1.1.5

> [!INDICATION]
> Raisonner sur les proportions relatives des trois primaires et sur la borne supérieure des commandes au blanc nominal.

#### Solution

Pour passer de D65 à M, on augmente la contribution du rouge **relativement** à celles du vert et du bleu. Le rouge étant déjà au maximum, on le maintient à 1 et on abaisse les commandes du vert et du bleu, le bleu davantage. Les commandes données à la question 1.2.2 (rouge à 1, vert à 0,51, bleu à 0,19) réalisent approximativement le déplacement voulu.

> [!PIEGE]
> La distance dans le diagramme entre M et un sommet ne représente pas le dosage électrique de cette primaire. Les coordonnées dépendent des trois contributions et d’une normalisation commune.

### 1.2. Calcul du niveau d’éclairement

**Rappel de cours.** Les deux questions portent sur la luminance de l’écran, exprimée en cd/m². L’éclairement reçu par la feuille ou par la présentatrice s’exprime en lux. La conversion entre le signal de commande normalisé et la luminance physique passe ici par le coefficient $k_L$.

### Q1.2.1

> [!INDICATION]
> Relever la donnée « brightness » et utiliser la luminance normalisée du blanc D65. Identifier l’unité qu’impose ce rapport.

#### Solution

L’annexe 17 annonce une luminance nominale **$L_1 = 700\ \mathrm{cd/m^2}$**. Au blanc D65 de référence, le signal de luminance normalisé $E_{Y1}$ vaut 1. La relation fournie donne

$$k_L = \frac{L_1}{E_{Y1}}$$

$$\boxed{k_L = 700\ \mathrm{cd/m^2}}$$

### Q1.2.2

> [!INDICATION]
> Appliquer les coefficients de luminance aux nouvelles commandes. Comparer ensuite la luminance réelle obtenue à la luminance nominale.

#### Solution

Pour les commandes données, le signal de luminance vaut

$$E_{Y3} = 0{,}2126 \times 1 + 0{,}7152 \times 0{,}51 + 0{,}0722 \times 0{,}19$$

$$E_{Y3} = 0{,}59107$$

La luminance réelle s’en déduit.

$$L_3 = k_L E_{Y3}$$

$$\boxed{L_3 \simeq 414\ \mathrm{cd/m^2}}$$

Elle représente environ 59,1 % de la valeur initiale (700 cd/m²). **Le réglage à 3 200 K réduit la luminance d’environ 41 %.**

> [!METHODE]
> Le rapport des luminances est égal au rapport des signaux de luminance car le coefficient de conversion est inchangé. Le complément à 100 % de la luminance restante donne la perte.

### 2. Étude de l’alimentation électrique du plateau

**Rappel de cours.** En alternatif, le produit de la tension efficace par le courant efficace est une puissance apparente en VA. Les puissances consommées des annexes sont données en W pour le bilan actif demandé. Le modèle de l’épreuve assimile l’une à l’autre pour le calcul du nombre minimal de départs.

### Q2.1

> [!INDICATION]
> Chercher les maxima de puissance active dans les annexes 17, 19 et 20. Relever l’unité de la ligne choisie.

#### Solution

| Appareil | Puissance maximale consommée |
| --- | ---: |
| Écran Panasonic TH-55LFV70W | **330 W** |
| Projecteur Arri L7-TT | **220 W** |
| Projecteur Arri SkyPanel SPC 120 | **430 W** |

### Q2.2

> [!INDICATION]
> Multiplier chaque puissance unitaire par l’effectif correspondant, puis intégrer les deux puissances déjà données globalement.

#### Solution

On additionne les puissances des 20 écrans, des 4 L7-TT, des 3 SkyPanel, des autres projecteurs tungstène (6 000 W au total) et de l’amplificateur (1 100 W).

$$P_{\mathrm{totale}} = (20 \times 330 + 4 \times 220 + 3 \times 430 + 6\,000 + 1\,100)\ \mathrm{W}$$

$$\boxed{P_{\mathrm{totale}} = 15\,870\ \mathrm{W}}$$

### Q2.3

> [!INDICATION]
> Calculer le produit de la tension efficace et du courant admissible. Diviser la puissance totale par la puissance disponible dans le modèle du sujet, puis choisir un nombre entier de départs.

#### Solution

La puissance apparente d’un départ s’écrit $S = U I$. Sous 230 V, avec un courant de 16 A,

$$S = 230 \times 16\ \mathrm{VA}$$

$$S = 3\,680\ \mathrm{VA}$$

Dans le bilan simplifié de l’épreuve, cette valeur est assimilée à 3 680 W disponibles. On arrondit le quotient à l’entier supérieur.

$$n_{\min} = \left\lceil \frac{15\,870}{3\,680} \right\rceil$$

$$\boxed{n_{\min} = 5\ \text{circuits}}$$

Il faut répartir les appareils de façon à respecter le courant admissible de chaque départ.

> [!METHODE]
> L’arrondi supérieur fournit un minimum au bilan de puissance. La vérification d’une répartition précise se ferait départ par départ sur les courants des appareils effectivement raccordés.

### 3. Étude de la prise de vue

**Rappel de cours.** Le grandissement mesure le rapport entre la dimension de l’image et la dimension de l’objet dans la même direction. Pour cadrer un visage de hauteur donnée, c’est la hauteur utile du capteur qui compte. Le signe indique l’orientation de l’image dans le modèle de la lentille mince.

### Q3.1

> [!INDICATION]
> Utiliser les deux hauteurs exprimées dans la même unité et prendre la hauteur du capteur pour celle de l’image.

#### Solution

La hauteur de sujet cadrée est de 300 mm et la hauteur utile d’image de 5,4 mm. La valeur absolue du grandissement vaut

$$|\gamma| = \frac{h_{\mathrm{image}}}{h_{\mathrm{objet}}}$$

$$\boxed{|\gamma| = 0{,}018}$$

L’image réelle étant renversée, le grandissement algébrique est $\gamma = -0{,}018$.

### Q3.2

> [!INDICATION]
> Partir de la formule donnée en utilisant la valeur absolue du grandissement. Isoler la focale avant de convertir le résultat en millimètres.

#### Solution

La distance du centre optique au visage est $AC = 5{,}2\ \mathrm{m}$. La relation donnée dans l’énoncé s’écrit

$$\frac{1}{f'} = \frac{1}{AC}\left(\frac{1}{|\gamma|} + 1\right)$$

On en déduit la focale.

$$f' = \frac{AC |\gamma|}{1 + |\gamma|}$$

$$f' = \frac{5{,}2 \times 0{,}018}{1 + 0{,}018}\ \mathrm{m}$$

$$\boxed{f' \simeq 92\ \mathrm{mm}}$$

> [!PIEGE]
> L’expression contient l’inverse de la valeur absolue du grandissement. Avec un grandissement petit, la focale doit être très inférieure à 5,2 m. Le résultat se vérifie par l’estimation $5{,}2\,|\gamma|$ en mètres.

### Q3.3

> [!INDICATION]
> Chercher les deux bornes sans doubleur dans l’annexe. Vérifier le sens du premier nombre dans le nom de l’objectif.

#### Solution

Le Fujinon HA18 × 7,6BERD couvre, sans doubleur, les focales de **7,6 à environ 137 mm**.

$$f'_{\max} = 18 \times 7{,}6\ \mathrm{mm}$$

La focale de 92 mm est comprise dans cette plage. **Le zoom peut réaliser le gros plan demandé.**

### 4. Étude de la télécommande des projecteurs du plateau TV

### 4.1. Étude du protocole DMX-512 A

**Rappel de cours.** Un canal DMX transporte un octet. Un paramètre peut utiliser deux canaux, dont l’octet de poids faible affine la valeur portée par celui de poids fort. Pour relier ce codage à une grandeur physique, l’épreuve modélise la réponse du dimmer par une progression linéaire.

### Q4.1.1

> [!INDICATION]
> Lire la colonne du mode 2 et repérer toutes les lignes affectées à la température de couleur.

#### Solution

En mode 2, le réglage de la température de couleur mobilise **deux canaux DMX**, les canaux 3 et 4. Ils portent respectivement les octets de poids fort et de poids faible du réglage.

### Q4.1.2

> [!INDICATION]
> Compter les canaux par fonction et par projecteur. Chaque projecteur doit pouvoir être réglé indépendamment.

#### Solution

Chaque projecteur utilise deux canaux pour le dimmer, deux pour la température de couleur et deux pour la correction de saturation vert/magenta (équivalent filtre). Pour les quatre L7-TT, le total vaut

$$N_{\mathrm{canaux}} = 4 \times (2 + 2 + 2)$$

$$\boxed{N_{\mathrm{canaux}} = 24}$$

### Q4.1.3

> [!INDICATION]
> Compter les combinaisons possibles de huit bits, en incluant le mot tout à zéro.

#### Solution

Sur 8 bits, le réglage offre **256 codes**, de 0 à 255 inclus.

$$N_8 = 2^8$$

### Q4.1.4

> [!INDICATION]
> Identifier le poids du seul bit non nul. Rapporter ensuite le code décimal à l’échelle entière utilisée pour modéliser le dimmer.

#### Solution

Seul le bit de poids fort est à 1 dans $10000000_2$.

$$C = 2^7$$

$$C = 128$$

Dans le modèle linéaire à 256 pas, le code représente une moitié de la pleine échelle de 1 000 lx.

$$E = \frac{128}{256} \times 1\,000\ \mathrm{lx}$$

$$\boxed{E = 500\ \mathrm{lx}}$$

En prenant 255 comme code de pleine échelle, on obtient environ 502 lx.

> [!METHODE]
> 256 codes numérotés de 0 à 255 donnent 255 intervalles entre les extrémités. Une quantification par 256 pas et une interpolation qui impose le maximum au dernier code conduisent à des valeurs légèrement différentes. Indiquer la convention utilisée et la garder dans les calculs.

### Q4.1.5

> [!INDICATION]
> Comparer l’éclairement calculé pour ce code à la consigne. Si le maximum est associé au code le plus élevé, regarder l’ordre de grandeur de l’écart.

#### Solution

**Oui**, le code 128 donne l’éclairement recherché de 500 lx dans le modèle par pas de l’épreuve. Si l’on fixe exactement le code 255 à 1 000 lx, l’écart reste d’environ 2 lx.

### Q4.1.6

> [!INDICATION]
> Assembler les deux octets et compter les mots binaires distincts.

#### Solution

Deux canaux de 8 bits donnent un code à 16 bits. Le nombre de réglages vaut

$$N_{16} = 2^{16}$$

$$\boxed{N_{16} = 65\,536}$$

### Q4.1.7

> [!INDICATION]
> Interpréter le basculement du bit le moins significatif comme un déplacement d’un pas sur l’échelle d’éclairement.

#### Solution

Le bit de poids faible correspond à un pas de quantification. Avec une pleine échelle de 1 000 lx et $N$ pas, ce pas vaut $q = 1\,000\ \mathrm{lx}/N$.

$$q_1 = \frac{1\,000}{256}\ \mathrm{lx}$$

$$\boxed{q_1 \simeq 3{,}9\ \mathrm{lx}}$$

$$q_2 = \frac{1\,000}{65\,536}\ \mathrm{lx}$$

$$\boxed{q_2 \simeq 0{,}015\ \mathrm{lx}}$$

L’interpolation entre les deux codes extrêmes utilise 255 ou 65 535 intervalles et donne les mêmes ordres de grandeur.

### Q4.1.8

> [!INDICATION]
> Convertir le seuil relatif de 5 % en lux au point de fonctionnement, puis le comparer à chaque pas.

#### Solution

À 500 lx, le seuil de perception retenu vaut

$$\Delta E_{\mathrm{seuil}} = 0{,}05 \times 500\ \mathrm{lx}$$

$$\Delta E_{\mathrm{seuil}} = 25\ \mathrm{lx}$$

Les pas des deux modes sont inférieurs à 25 lx. **Pour ce réglage et le seuil donné, le codage 8 bits suffit.** Le mode 16 bits offre une résolution plus fine, sans gain perceptible selon le critère de l’épreuve.

> [!METHODE]
> Comparer l’écart physique en lux dû à un pas de commande au seuil perceptif en lux, au même point de fonctionnement.

### 5. Étude acoustique de la salle d’écoute

**Rappel de cours.** Le dBu décrit un niveau électrique d’entrée et le dB SPL un niveau de pression acoustique. Le niveau au point d’écoute dépend de la distance. Pour des signaux non corrélés, le niveau du système se déduit d’une somme de contributions énergétiques.

### Q5.1

> [!INDICATION]
> Distinguer les canaux qui localisent la scène sonore du canal spécialisé dans les effets de basses fréquences.

#### Solution

Un système **5.1** comprend cinq canaux principaux (gauche, centre, droite, surround gauche et surround droit) et un canal d’effets de basses fréquences, LFE, restitué ici par un caisson. Les calculs suivants portent sur les cinq enceintes principales.

### Q5.2

> [!INDICATION]
> Identifier la grandeur physique et sa valeur de référence dans la définition du dBu.

#### Solution

Le niveau électrique en dBu a pour référence **0,775 V efficaces**. Cette tension correspond à 0 dBu.

### Q5.3

> [!INDICATION]
> Chercher dans l’annexe 22 la ligne de sensibilité de l’entrée analogique, à la distance de référence.

#### Solution

D’après le réglage de référence de l’entrée analogique des Genelec 8240A (annexe 22), l’entrée à **−6 dBu** correspond à **100 dB SPL à 1 m**.

### Q5.4

> [!INDICATION]
> Soustraire les deux niveaux d’entrée. À gain fixe, quel est l’effet du même rapport sur la pression acoustique ?

#### Solution

Le passage de −6 dBu à +4 dBu augmente le niveau électrique de 10 dB.

$$\Delta L_{\mathrm{entrée}} = 4 - (-6)$$

À gain constant dans le modèle linéaire, le niveau acoustique à 1 m augmente de 10 dB également.

$$\boxed{N'(1\,\mathrm{m}) = 110\ \mathrm{dB\ SPL}}$$

> [!PIEGE]
> Les 110 dB SPL décrivent le calcul nominal avec le gain de référence. À partir de la question suivante, les enceintes ont un autre réglage et la nouvelle référence à 1 m vaut 86 dB SPL.

### Q5.5

> [!INDICATION]
> Repartir du niveau à 1 m après calibration et calculer la perte géométrique pour le rapport des distances.

#### Solution

Après le nouveau réglage, l’enceinte centrale donne 86 dB SPL à 1 m. En champ libre, la pression acoustique décroît comme l’inverse de la distance. La perte de niveau entre $r_0$ et $r$ s’écrit avec un facteur 20 devant le logarithme décimal du rapport des distances.

$$N_{\mathrm{c}}(r) = N_{\mathrm{c}}(r_0) - 20 \log_{10}(r/r_0)$$

$$N_{\mathrm{c}}(2{,}5\,\mathrm{m}) = \bigl(86 - 20 \log_{10}(2{,}5)\bigr)\ \mathrm{dB\ SPL}$$

$$\boxed{N_{\mathrm{c}}(2{,}5\,\mathrm{m}) \simeq 78{,}04\ \mathrm{dB\ SPL}}$$

> [!METHODE]
> Le facteur 20 apparaît pour un rapport de pressions. Le même affaiblissement s’obtient en utilisant le facteur 10 pour un rapport d’intensités, qui décroissent comme l’inverse du carré de la distance.

### Q5.6

> [!INDICATION]
> Comparer la distance et le niveau de calibration des quatre enceintes avec ceux de la centrale.

#### Solution

Les enceintes gauche, droite, arrière gauche et arrière droite sont chacune à la même distance du point d’écoute et réglées au même niveau de 86 dB SPL à 1 m. **Chacune contribue donc pour environ 78,04 dB SPL**, comme l’enceinte centrale. Ce sont respectivement les niveaux $N_{\mathrm{g}}$, $N_{\mathrm{d}}$, $N_{\mathrm{ag}}$ et $N_{\mathrm{ad}}$.

### Q5.7

> [!INDICATION]
> Passer à une grandeur additive avant de réunir les niveaux. Pour des contributions identiques, mettre l’intensité d’une enceinte en facteur.

#### Solution

Pour cinq contributions de même niveau $N_{\mathrm{c}}$ supposées non corrélées, les intensités s’additionnent. On obtient

$$N_{\mathrm{T}} = N_{\mathrm{c}} + 10 \log_{10}(5)$$

$$N_{\mathrm{T}} \simeq (78{,}04 + 6{,}99)\ \mathrm{dB\ SPL}$$

$$\boxed{N_{\mathrm{T}} \simeq 85{,}03\ \mathrm{dB\ SPL}}$$

À la précision des données, **le résultat correspond à la cible de 85 dB SPL**.

> [!PIEGE]
> Additionner cinq valeurs en dB donnerait un résultat sans signification physique. À niveau égal et en sommation énergétique, doubler le nombre de sources ajoute environ 3 dB.

## Bilan

Les deux caméscopes produisent le format de la chaîne. L’AG-HPX610 est le plus sensible. Trois châssis suffisent pour le débit demandé et les huit châssis installés offrent environ 2 560 h de stockage en miroir. Le plan d’adressage nécessite un masque /23 par VLAN. La configuration Avid du dossier permet d’utiliser Media Composer 8.2.0 sous Windows 8.1 Pro 64 bits.

Le blanc à 3 200 K affiche environ 414 cd/m². Le bilan électrique conduit à cinq départs au minimum dans le modèle de l’épreuve. L’objectif couvre la focale de 92 mm et le dimmer 8 bits suffit au regard du seuil de perception donné. Les cinq enceintes atteignent ensemble environ 85 dB SPL au point d’écoute.

**Méthodes à retenir**

- En vidéo (Technologie, Q1.2.1 à Q1.2.5), construire un débit à partir de la cadence et du nombre de bits utiles, puis additionner les flux. Pour obtenir un volume, multiplier par la durée avant de convertir en octets.
- Pour un dimensionnement (Technologie, Q2.1.2 à Q2.1.7 et Physique, Q2.3), calculer séparément le besoin et la capacité de chaque unité. Arrondir au supérieur pour un nombre d’unités. Pour une durée de stockage, employer la capacité réellement disponible.
- Pour un sous-réseau (Technologie, Q2.2.2 et Q2.2.6), repartir des bits d’hôte et contrôler les bornes du bloc. Une plage affectée à un dispositif peut n’occuper qu’une partie de ce bloc.
- En colorimétrie (Physique, Q1.1.3 à Q1.2.2), distinguer la position du blanc dans le plan $xy$ de la luminance. En DMX (Q4.1.3 à Q4.1.8), passer du code au pas en lux avant toute comparaison à un seuil perceptif.
- En acoustique (Physique, Q5.4 à Q5.7), identifier le réglage de référence, appliquer l’affaiblissement dû à la distance à chaque enceinte, puis sommer les contributions en intensité.

**Prérequis à revoir**

La définition et la cadence d’un signal entrelacé, l’échantillonnage PCM et 4:2:2, les unités de débit et de stockage, les masques IPv4, les coordonnées CIE, la lentille mince, la pondération binaire et les logarithmes décimaux.

Pour réutiliser ces méthodes, reprendre Q1.2.4 de technologie avec un autre nombre de pistes, Q2.2.6 avec une autre réserve d’adresses, et Q5.7 de physique avec des niveaux individuels différents.
