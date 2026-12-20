# BTS Audiovisuel — e3 bts mav metier du montage et de la postproduction 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/fc8004d787623e8c115e8aeef1e18818a510e626#diff-c7ce3c312c8fa0ebc052569b807cd08991ff0fc7e75498d270781e0c585665c3) |

## Présentation du sujet

L’épreuve U3 de physique et technologie des équipements et supports (MVPTESM) étudie la couverture télévisée du tour cycliste Vendée Poitou Charente. Les six heures se répartissent entre la technologie et la physique, à raison de trois heures chacune, sur deux copies. La calculatrice est autorisée. Les documents DR-PHYS 1 à 3 sont à joindre à la copie de physique.

La technologie suit le signal du tournage jusqu’à la réalisation en direct en passant par le montage. La physique étudie le cadrage, l’éclairage, la chromaticité des écrans, la sonorisation, la transmission HF et le titrage.

## Première partie - Technologie des équipements et supports

### 1 - Tournage des sujets

### Q1.1

#### Solution

Le DT 02 indique les angles de captage suivants.

| Suffixe des MX412SE et MX418SE | Directivité | Angle de captage |
| --- | --- | ---: |
| /C | Cardioïde | 130° à −3 dB |
| /S | Supercardioïde | 115° à −3 dB |
| /O | Omnidirectionnelle | 360° |

**La capsule cardioïde /C convient.** Son secteur avant d’environ ±65° laisse plus de latitude aux mouvements latéraux que celui de la supercardioïde (±57,5°). Elle atténue les sons provenant des côtés et de l’arrière, alors que l’omnidirectionnelle capte sur tout l’horizon.

### Q1.2

#### Solution

Sur la courbe « C » du DT 02, les intersections avec −3 dB par rapport au plateau à 0 dB se situent **vers 150 Hz et 16 kHz**. Cette bande couvre l’essentiel des fréquences utiles à l’intelligibilité de la voix. Les composantes les plus graves de la voix et les bruits de très basse fréquence sont atténués.

### Q1.3

#### Solution

Le microphone électrostatique et son préamplificateur en ligne nécessitent une alimentation continue. Le DT 02 indique une alimentation duplex de **11 à 52 V, 2,0 mA**. La console doit fournir l’**alimentation fantôme +48 V** sur l’entrée micro symétrique utilisée. La même tension continue est appliquée aux deux conducteurs du signal par rapport à la masse, et l’entrée récupère l’audio en différentiel.

### Q1.4

#### Solution

Les DT 01 et 03 font apparaître trois liaisons audio possibles entre le rack et la caméra.

- **Analogique symétrique au niveau ligne** entre une carte de sorties analogiques et l’entrée XLR de la caméra en mode LINE.
- **Numérique AES/EBU (AES3)** entre une carte de sorties AES/EBU et l’entrée audio compatible AES3 du PXW-X400.
- **Numérique SDI à audio embarqué** entre la carte HD-SDI du rack et l’entrée SDI du PXW-X400 (normes SMPTE ST 292 et ST 259, 4 canaux audio).

**L’AES/EBU est préférable pour la caméra spécifiée.** Le signal issu de la console et transporté en MADI jusqu’au rack reste numérique, ce qui évite une conversion numérique-analogique puis analogique-numérique. La liaison SDI supposerait d’insérer le son dans un flux vidéo SDI, que le synoptique du DT 04 ne montre pas : elle est écartée.

### Q1.5

#### Solution

**Oui.** La console reçoit le microphone et envoie le son par MADI au SD-Mini Rack. Le rack distribue une copie du signal à chaque caméra. Avec une liaison par caméra et des modules de huit sorties (DT 03), l’entier supérieur du quotient vaut

$$
N_{\mathrm{modules}}=\left\lceil\frac{10}{8}\right\rceil.
$$

**Deux modules** à huit départs offrent 16 liaisons, dont dix sont nécessaires. Deux cartes de sorties AES/EBU à huit prises permettent ce câblage, en cohérence avec le choix numérique de Q1.4 ; deux cartes analogiques conviendraient aussi pour une liaison en niveau ligne.

### Q1.6

#### Solution

Le DT 01 donne **1 920 pixels effectifs en horizontal et 1 080 en vertical** sur les capteurs Full HD de 2/3 pouce. La résolution horizontale est annoncée à **1 000 lignes TV ou plus** en mode 1 920 × 1 080i. La caméra capte donc au format Full HD.

### Q1.7

#### Solution

La caméra utilise **trois capteurs CMOS Exmor**. Un capteur CMOS comporte une électronique de conversion et d’adressage au niveau ou à proximité des photosites, avec lecture par lignes ou colonnes. Dans un CCD, les charges sont transférées successivement de cellule en cellule vers le registre et l’amplificateur de sortie. L’architecture CMOS permet notamment d’intégrer davantage de fonctions de lecture sur la puce et de limiter la consommation.

### Q1.8

#### Solution

La caractéristique est le **temps de pose**, ou temps d’exposition. L’obturateur électronique (*shutter*) règle la durée pendant laquelle le capteur accumule les charges dues à la lumière pour former une trame ou une image. Une pose courte réduit le flou de mouvement et la quantité de lumière reçue. Les mouvements ordinaires d’un orateur ne justifient pas un obturateur rapide. En 50i, le DT 01 propose des vitesses de **1/60 s à 1/2000 s** : la plus lente, **1/60 s**, laisse entrer le plus de lumière et suffit aux gestes d’un intervenant ; une vitesse rapide ne se justifie pas ici.

### Q1.9

#### Solution

Le **proxy** est une copie vidéo allégée utilisée pour le dérushage ou le montage hors ligne. **640 × 360** indique sa définition en pixels, largeur puis hauteur, au rapport 16/9. **3 Mbit/s** est le débit binaire cible de cette vidéo compressée en AVC/H.264 Long GOP et à débit variable, selon le DT 01.

### Q1.10

#### Solution

**I** signifie *Intra*. Chaque image est comprimée indépendamment. **L** signifie *Long GOP*. Le codage utilise les ressemblances entre plusieurs images d’un groupe et des dépendances entre images de référence. **Le XAVC-I est le plus commode au montage** pour l’accès à une image quelconque, le déplacement dans les rushes et la lecture de plusieurs pistes, au prix d’un débit de stockage plus élevé.

### Q1.11

#### Solution

Les deux modes utilisent le codec **MPEG-4 AVC, aussi désigné H.264** (DT 01). Ils diffèrent par la structure du codage des images.

### Q1.12

#### Solution

Le DT 01 annonce **112 Mbit/s au maximum pour la vidéo en XAVC-I**, en mode CBG (*Constant Bytes per GOP*, nombre d’octets constant par groupe d’images).

### Q1.13

#### Solution

En 4:2:2, deux pixels apportent deux échantillons de luminance et deux échantillons de chrominance au total, soit 20 bits par pixel en moyenne à 10 bits par échantillon. En 50i, les 50 trames équivalent à 25 images complètes par seconde. Pour les seuls pixels actifs,

$$
D_{\mathrm{net}}=1\,920\times1\,080\times25\times20~\mathrm{bit/s}.
$$

$$
\boxed{D_{\mathrm{net}}=1\,036{,}8~\mathrm{Mbit/s}}
$$

### Q1.14

#### Solution

En rapportant uniquement les débits vidéo,

$$
C=\frac{D_{\mathrm{net}}}{D_{\mathrm{XAVC-I}}}.
$$

$$
\boxed{C\simeq 9{,}26}
$$

Le débit vidéo comprimé vaut environ **10,8 % du débit net**, soit une réduction d’environ 89 %. L’enregistrement et le transfert demandent ainsi beaucoup moins de capacité tout en conservant une définition HD et l’accès indépendant aux images.

### Q1.15

#### Solution

Le DT 01 indique quatre canaux LPCM, à 48 kHz et 24 bits. Leur débit est

$$
D_{\mathrm{audio}}=4\times 48\,000\times24~\mathrm{bit/s}.
$$

$$
D_{\mathrm{audio}}=4{,}608~\mathrm{Mbit/s}.
$$

Avec le débit maximal vidéo annoncé et le débit cible du proxy vidéo, on obtient

$$
D_{\mathrm{total}}=(112+4{,}608+3)~\mathrm{Mbit/s}.
$$

$$
D_{\mathrm{total}}=119{,}608~\mathrm{Mbit/s}.
$$

En unités décimales, pour 10 800 s et hors surdébit du conteneur,

$$
V=\frac{D_{\mathrm{total}}t}{8}.
$$

$$
V=\frac{119{,}608\times10^6\times10\,800}{8}~\mathrm{octets}.
$$

$$
\boxed{V\simeq161{,}5~\mathrm{Go}}
$$

Deux cartes offrent 128 Go et trois en offrent 192 Go. Il faut **trois cartes SxS de 64 Go**.

### Q1.16

#### Solution

**Le XAVC-I répond au cahier des charges.** Il permet d’enregistrer en HD sur SxS à débit très inférieur au débit net, avec un proxy plus léger pour les opérations de dérushage et de montage hors ligne. L’indépendance des images comprimées facilite le montage rapide dans la journée. Le dimensionnement de Q1.15 permet d’enregistrer les trois heures demandées.

### 2 - La post-production

### Q2.1

#### Solution

| Repère du DT 09 | Signification pour le Lenovo P910 |
| --- | --- |
| 1 | Deux processeurs, chacun de 8 à 16 cœurs. |
| 2 | Fréquence d’horloge du processeur d’au moins 2,1 GHz. |
| 3 | Processeurs Intel de génération v4, de la famille Xeon dans la configuration du P910. |
| 4 | 32 ou 64 Go de mémoire vive de type DDR4. |
| 5 | Classe de vitesse DDR4-2400, correspondant à 2 400 mégatransferts par seconde. |

### Q2.2

#### Solution

| Terme du DT 06 | Signification |
| --- | --- |
| 1 TB | Capacité nominale du disque système, soit 1 To en notation française. |
| SATA-II | Interface Serial ATA de deuxième génération qui relie le disque à la carte mère. |
| 3 Gb/s | Débit binaire nominal de la liaison SATA-II. |
| 7 200 RPM | Vitesse de rotation des plateaux, en tours par minute. |
| NVIDIA M6000 | Marque et modèle du processeur graphique de la carte vidéo. |
| 12 GB | Capacité de la mémoire dédiée de la carte graphique, soit 12 Go. |
| PCI-e video board | Carte graphique reliée par le bus d’extension PCI Express. |

### Q2.3

#### Solution

**Oui.** Pour le P910, le DT 09 qualifie Media Composer à partir de la version 8.5 et accepte l’accès à NEXIS. Les deux Xeon E5-2690 v4 du DT 06 ont chacun **14 cœurs à 2,6 GHz**, dans la plage 8–16 cœurs et au-dessus du seuil de 2,1 GHz. Les **64 Go de DDR4-2400** correspondent à une configuration admise. La **NVIDIA M6000** figure parmi les GPU qualifiés.

### Q2.4

#### Solution

Le DT 07 donne **24 ports Ethernet cuivre RJ45 à 10, 100 ou 1 000 Mbit/s** et **deux ports SFP+ à 10 Gbit/s**.

### Q2.5

#### Solution

**Raccorder le NEXIS à un port 10 GbE SFP+** du Dell avec des interfaces adaptées aux deux extrémités. Le serveur annonce jusqu’à 600 Mo/s, soit **4,8 Gbit/s**. Une liaison à 1 Gbit/s limiterait les transferts simultanés des postes même si le serveur pouvait fournir davantage. Le Dell N2024 est qualifié pour le NEXIS Pro (DT 08).

### Q2.6

#### Solution

L’adresse du contrôleur est **169.254.10.10** (DT 08). Avec le masque 255.255.255.224, le préfixe est de 27 bits et le bloc contient 32 adresses. Le dernier octet 10 appartient au bloc de 0 à 31.

| Usage | Adresse |
| --- | --- |
| Sous-réseau | 169.254.10.0/27 |
| Diffusion | 169.254.10.31 |
| Hôtes | 169.254.10.1 à 169.254.10.30 |

Pour les autres équipements, **réserver .10 au NEXIS** et attribuer des adresses distinctes dans la plage. Le poste d’ingest peut par exemple utiliser 169.254.10.20.

### Q2.7

#### Solution

Le poste d’ingest rejoint le switch sur l’un des ports RJ45 Gigabit (DT 05 et 07). Le tronçon switch–NEXIS à 10 Gbit/s et le débit de stockage annoncé à 4,8 Gbit/s sont supérieurs. Le débit retenu de bout en bout est **1 Gbit/s**.

$$
t_{\mathrm{transfert}}=\frac{D_{\mathrm{total}}t_{\mathrm{rushes}}}{D_{\mathrm{liaison}}}.
$$

$$
t_{\mathrm{transfert}}=\frac{119{,}608\times10\,800}{1\,000}~\mathrm{s}.
$$

$$
\boxed{t_{\mathrm{transfert}}\simeq1\,292~\mathrm{s}}
$$

Le transfert demande **environ 21 min 32 s** selon l’hypothèse de débit réel de l’énoncé.

### Q2.8

#### Solution

Un NEXIS Pro 20TB offre **20 To** nominaux. Le DT 08 autorise jusqu’à quatre unités au total. Quatre unités de 20 To fournissent **80 To**. Avec quatre unités de 40 To, on atteint le **maximum de 160 To** annoncé pour la gamme.

### Q2.9

#### Solution

Les rushes de Q1.15 occupent **53,8236 Go par heure** avec les débits retenus. Pour une capacité nominale de $C_{\mathrm{Go}}$ Go, la durée en heures est

$$
t_{\mathrm{h}}=\frac{C_{\mathrm{Go}}}{53{,}8236}.
$$

| Configuration | Capacité | Durée approchée |
| --- | ---: | ---: |
| Une unité de 20 To | 20 000 Go | **372 h** |
| Quatre unités de 20 To | 80 000 Go | **1 486 h** |
| Maximum de la gamme, quatre unités de 40 To | 160 000 Go | **2 973 h** |

### Q2.10

#### Solution

$$
t_{\mathrm{semaine}}=4\times4\times7~\mathrm{h}.
$$

$$
t_{\mathrm{semaine}}=112~\mathrm{h}.
$$

$$
V_{\mathrm{semaine}}=112\times 53{,}8236~\mathrm{Go}.
$$

$$
\boxed{V_{\mathrm{semaine}}\simeq6{,}03~\mathrm{To}}
$$

**Un seul NEXIS de 20 To suffit** pour ces rushes.

### 3 - Étude du direct (réalisation de l’émission)

### Q3.1

#### Solution

Un **SSD** stocke les données dans de la mémoire électronique non volatile, généralement flash NAND. Un disque dur magnétique utilise des plateaux en rotation et une tête mobile pour lire et écrire.

### Q3.2

#### Solution

Le SSD a un **temps d’accès plus court** et résiste mieux aux chocs en fonctionnement grâce à l’absence de mécanique mobile. Son **coût par To est généralement plus élevé** et ses cellules supportent un nombre fini de cycles d’écriture.

### Q3.3

#### Solution

Le modèle à relever serait celui dont la documentation mentionne explicitement l’enregistrement d’une couche **alpha**, qui décrit l’opacité de chaque pixel avec la vidéo. Le DT 11 manque dans le dossier local, donc la référence ne peut pas être établie. **L’alpha est dispensable pour la lecture de sujets montés plein écran**. Il servirait si le T2 devait fournir un habillage transparent à superposer à une autre image.

### Q3.4

#### Solution

Le DT 11 est nécessaire pour attribuer à chaque modèle sa configuration de disques. Les procédés usuels à reconnaître dans la fiche sont les suivants.

| Procédé | Fonctionnement |
| --- | --- |
| RAID 0 | Les blocs sont répartis sur les disques. Tous contribuent au débit et à la capacité. La perte d’un disque rend l’ensemble illisible. |
| RAID 1 | Les données sont dupliquées en miroir. À deux disques identiques, un seul disque fournit la capacité utile et les données restent disponibles après la panne de l’autre. |
| RAID 5 | Les données et une parité répartie sont écrites sur plusieurs disques. L’équivalent d’un disque sert à la redondance et la grappe tolère une panne de disque. |
| RAID 6 | Une double parité mobilise l’équivalent de deux disques et permet de tolérer deux pannes de disque. |

### Q3.5

#### Solution

Comparer les configurations selon le **nombre de pannes de disques tolérées**, puis déterminer la capacité utile. Pour $n$ disques identiques de capacité $c$, un RAID 5 fournit $(n-1)c$ et un RAID 6 fournit $(n-2)c$, avant les réserves de formatage. Un miroir simple fournit $c$ avec deux disques. **La référence et la capacité numérique dépendent du DT 11 manquant.**

### Q3.6

#### Solution

Pour faire la vérification, il faut comparer la durée annoncée à la capacité utile $C_{\mathrm{utile}}$ convertie en bits, divisée par le débit total $D_{\mathrm{HQ}}$ du fichier Grass Valley HQ pris dans la configuration considérée.

$$
t_{\mathrm{HQ}}=\frac{8C_{\mathrm{utile}}}{D_{\mathrm{HQ}}}.
$$

La capacité est en octets et le débit en bit/s. Le DT 11 manque et la durée constructeur ne peut pas être vérifiée numériquement. À capacité égale, le rapport des durées vaut

$$
\frac{t_{\mathrm{XAVC-I}}}{t_{\mathrm{HQ}}}=\frac{D_{\mathrm{HQ}}}{D_{\mathrm{XAVC-I,total}}}.
$$

Avec 112 Mbit/s de vidéo et 4,608 Mbit/s de LPCM, la durée par To utile, sans proxy, serait

$$
t_{\mathrm{XAVC-I},1\,\mathrm{To}}=\frac{8\times10^{12}}{116{,}608\times10^6\times3\,600}~\mathrm{h}.
$$

On obtient **environ 19,1 h de XAVC-I par To**, si le serveur accepte ce format. Le flux qui a le plus grand débit occupe le plus d’espace pour une même durée.

### Q3.7

#### Solution

Il faut comparer, dans les spécifications d’import et de lecture du T2, le **codec et son profil, le conteneur et le format HD** du fichier exporté par Media Composer. Pour un export en XAVC-I, un support générique du H.264 ne suffit pas à garantir la prise en charge de ce profil et de ce conteneur. En l’absence du DT 11 et de paramètres d’export imposés par le sujet, **la compatibilité directe reste indéterminée**. Si l’export original ne figure pas parmi les formats pris en charge, il faut exporter ou transcoder vers un format HD explicitement accepté par le serveur.

### Q3.8

#### Solution

Le DT 05 prévoit bien le transfert réseau de la postproduction au serveur T2 pour la diffusion des sujets. **La compatibilité est conditionnée** par le choix d’un format de fichier accepté en HD, d’une sortie compatible avec le mélangeur et d’une configuration offrant la redondance et la capacité voulues. Un sujet plein écran ne demande pas de couche alpha. La fiche manquante empêche de valider le modèle et le format de livraison définitifs.

### Q3.9

#### Solution

**Oui.** L’entrée de référence BNC 75 Ω avec renvoi du DT 10 accepte une **synchronisation analogique HD à trois niveaux** (*tri-level sync*) ou un **black burst analogique**. Les appareils de la régie se verrouillent sur la même référence pour aligner les débuts de lignes et de trames.

### Q3.10

#### Solution

Pour le black burst PAL **625/50i**, la fréquence image est de 25 Hz.

$$
T_{\mathrm{ligne,SD}}=\frac{1}{625\times25}~\mathrm{s}.
$$

$$
\boxed{T_{\mathrm{ligne,SD}}=64~\mu\mathrm{s}}
$$

Sur une ligne ordinaire, le noir et le palier de suppression sont à 0 mV, le top horizontal descend à **−300 mV**, puis la salve de sous-porteuse PAL oscille à environ **±150 mV** autour du palier arrière, à 4,43 MHz. La partie utile reste au noir.

~~~text
Black burst PAL, une ligne ordinaire, de gauche à droite
                    top H       salve couleur           noir
   0 mV  ──────────┐     ┌──────── ~~~~~~ ─────────────────────────
−300 mV            └─────┘
         |<---------------------- 64 µs ------------------------>|
~~~

En **1080/50i**, les 1 125 lignes totales sont parcourues 25 fois par seconde.

$$
T_{\mathrm{ligne,HD}}=\frac{1}{1\,125\times25}~\mathrm{s}.
$$

$$
\boxed{T_{\mathrm{ligne,HD}}\simeq35{,}56~\mu\mathrm{s}}
$$

Le signal de référence HD part de 0 mV, passe par un lobe à **−300 mV**, puis par un lobe à **+300 mV** et revient à 0 mV jusqu’au top suivant.

~~~text
Tri-level sync HD, une ligne ordinaire, de gauche à droite
+300 mV                  ┌─────┐
   0 mV  ──────────┐     │     └──────────────────────────────────
−300 mV            └─────┘
         |<-------------------- 35,56 µs ----------------------->|
~~~

### Q3.11

#### Solution

Le fondu entre deux sources se fait dans un banc **Mix/Effet (M/E)**. Le MVS3000A possède **deux bancs M/E** (DT 10).

### Q3.12

#### Solution

Utiliser un **incrustateur** (*keyer*) pour superposer l’habillage au programme à l’aide d’une clé. Le mélangeur possède **huit keyers**, quatre par banc M/E.

### Q3.13

#### Solution

Un **keyer doté d’un resizer 2.5D** peut incruster une source, en réduire la taille et la déplacer. Deux fenêtres demandent deux de ces voies, une par source. **Le mélangeur en possède quatre au total**, dont deux sur chaque banc M/E. Un seul banc suffit au double fenêtrage et dispose encore d’autres keyers pour l’habillage.

### Q3.14

#### Solution

**Le MVS3000A convient à la réalisation.** Il accepte le 1080/50i et le verrouillage sur une référence commune. Ses deux bancs M/E permettent les coupes, fondus et volets. Les deux keyers avec resizer d’un même banc assurent le double fenêtrage et les autres keyers peuvent incruster le titrage ou l’habillage.

## Deuxième partie - Physique

### 1. Cadrage sur le plateau

### Q1.1

#### Solution

Avec $l_c$ la largeur du capteur, l’image des épaules mesure

$$
L' = 0{,}60\,l_c.
$$

$$
\boxed{L'=5{,}76~\mathrm{mm}}
$$

### Q1.2

#### Solution

Pour un objet à la distance $d$ grande devant la focale, l’image se forme approximativement dans le plan focal. Le grandissement absolu s’écrit

$$
|\gamma|\simeq\frac{f'}{d}.
$$

Par définition, $|\gamma|=L'/L$. On en déduit

$$
f'\simeq d\,\frac{L'}{L}.
$$

$$
f'\simeq4\,000\times\frac{5{,}76}{600}~\mathrm{mm}.
$$

$$
\boxed{f'\simeq38{,}4~\mathrm{mm}}
$$

### Q1.3

#### Solution

**Oui.** Le zoom FUJINON XA20s×8,5BRM couvre **8,5 à 170 mm** (DT 12). Il peut donc être réglé à environ 38,4 mm. La distance du présentateur (4 m) dépasse la distance minimale indiquée de 0,9 m.

### Q1.4

#### Solution

Le plan le plus large correspond à la focale minimale, **8,5 mm** (DT 12).

### Q1.5

#### Solution

La demi-largeur de 4,8 mm du capteur est le côté opposé au demi-angle de champ dans le triangle de la figure 2.

$$
\tan\left(\frac{\alpha_H}{2}\right)=\frac{l_c}{2f'}.
$$

$$
\alpha_H=2\arctan\left(\frac{4{,}8}{8{,}5}\right).
$$

$$
\boxed{\alpha_H\simeq58{,}9^\circ}
$$

### Q1.6

#### Solution

La figure 1 cote les deux limites à **2 m de part et d’autre de l’axe** au niveau du présentateur, à 4 m. L’ouverture nécessaire pour couvrir ces limites est

$$
\alpha_{\mathrm{nécessaire}}=2\arctan\left(\frac{2}{4}\right).
$$

$$
\alpha_{\mathrm{nécessaire}}\simeq53{,}1^\circ.
$$

À 4 m, le champ du zoom à 8,5 mm couvre environ 4,52 m en largeur pour les 4 m représentés. **Le plan large et le plan serré sont donc réalisables** avec cet objectif dans la configuration schématisée.

### 2. Éclairage du plateau

### Q2.1

#### Solution

Les éclairements s’ajoutent et les deux projecteurs identiques sont disposés symétriquement.

$$
E_{2P,\max}=E_T-E_j.
$$

$$
\boxed{E_{2P,\max}=2\,100~\mathrm{lx}}
$$

$$
E_{1P,\max}=\frac{E_{2P,\max}}{2}.
$$

$$
\boxed{E_{1P,\max}=1\,050~\mathrm{lx}}
$$

### Q2.2.1

#### Solution

Dans $E_\alpha=I\cos\alpha/d^2$, **$I$ est l’intensité lumineuse du projecteur dans la direction du visage, en candelas (cd)**. $d$ est la distance du projecteur à la surface éclairée, en mètres. $\alpha$ est l’angle d’incidence entre la normale à la surface et la direction qui relie la surface au projecteur.

### Q2.2.2

#### Solution

Pour $\alpha=0$, le rayon arrive **perpendiculairement à la surface**. À distance et intensité fixées, l’éclairement est maximal.

$$
E_0=\frac{I}{d^2}.
$$

### Q2.2.3

#### Solution

À même distance et à même intensité lumineuse,

$$
\boxed{E_\alpha=E_0\cos\alpha}
$$

### Q2.3

#### Solution

Au croisement de la ligne **L5-C, Spot 15°** et de la colonne **5 m, 5 600 K**, le DT 13 donne **$E_0=1\,210~\mathrm{lx}$**.

### Q2.4

#### Solution

La figure 3 donne $d=5~\mathrm{m}$ et $\alpha=30^\circ$. Pour l’un des projecteurs,

$$
E_\alpha=1\,210\cos(30^\circ)~\mathrm{lx}.
$$

$$
\boxed{E_\alpha\simeq1\,048~\mathrm{lx}}
$$

L’écart avec les 1 050 lx obtenus par mesure en Q2.1 est d’environ 2 lx. **Les deux valeurs concordent** à la précision des données.

### Q2.5

#### Solution

La consigne s’écrit $E'_T=E_j+2E_{1P}$. Il faut donc que chaque projecteur apporte

$$
E_{1P}=\frac{E'_T-E_j}{2}.
$$

$$
\boxed{E_{1P}=300~\mathrm{lx}}
$$

### Q2.6

#### Solution

En supposant l’éclairement proportionnel au réglage pour ce calcul,

$$
p=\frac{E_{1P}}{E_{1P,\max}}.
$$

$$
\boxed{p\simeq28{,}6\,\%}
$$

**Régler chaque dimmer à environ 29 %** et vérifier au luxmètre les 1 000 lx au visage.

### 3. Colorimétrie des écrans

### Q3.1

#### Solution

Sur le DR-PHYS 1, placer les points sur le lieu spectral aux repères de longueur d’onde. La lecture des graduations donne approximativement

| Point | Longueur d’onde | $x$ | $y$ |
| --- | ---: | ---: | ---: |
| $R_1$ | 620 nm | 0,69 | 0,31 |
| $V_1$ | 520 nm | 0,075 | 0,835 |
| $B_1$ | 470 nm | 0,124 | 0,058 |

### Q3.2

#### Solution

**Relier $R_1$, $V_1$ et $B_1$ et hachurer le triangle délimité.** Chaque côté représente les mélanges de deux LED, chaque sommet une LED seule et l’intérieur les mélanges additifs des trois LED.

### Q3.3

#### Solution

Dans le mélange additif, les contributions sont pondérées par $Y_i/y_i$. Les $Y_i$ étant proportionnels aux intensités lumineuses, on peut utiliser directement $w_i=I_i/y_i$ comme poids. Le bleu est éteint. Il vient

$$
x_{M_1}=\frac{w_R x_{R_1}+w_V x_{V_1}}{w_R+w_V}.
$$

$$
y_{M_1}=\frac{I_R+I_V}{w_R+w_V}.
$$

$$
x_{M_1}\simeq\frac{(22{,}7/0{,}31)\,0{,}69+(27{,}3/0{,}835)\,0{,}075}{22{,}7/0{,}31+27{,}3/0{,}835}.
$$

$$
y_{M_1}\simeq\frac{22{,}7+27{,}3}{22{,}7/0{,}31+27{,}3/0{,}835}.
$$

**Le point $M_1$ se situe vers $(0{,}50\,;\,0{,}47)$ sur le segment $[R_1V_1]$. Le mélange est jaune.**

### Q3.4

#### Solution

Placer **$D_{65}(0{,}3127\,;\,0{,}3290)$** d’après le DT 14. Tracer la demi-droite partant de $D_{65}$ et passant par $M_1$. Son intersection avec le lieu spectral, au-delà de $M_1$, donne une **longueur d’onde dominante voisine de 580 nm**.

### Q3.5

#### Solution

Placer les trois primaires BT.709 du DT 14 et relier les points pour tracer le gamut TVHD.

| Primaire | $x$ | $y$ |
| --- | ---: | ---: |
| Rouge | 0,640 | 0,330 |
| Vert | 0,300 | 0,600 |
| Bleu | 0,150 | 0,060 |

À $x=0{,}50$, le côté rouge–vert est vers $y=0{,}44$. **$M_1$, à $y\simeq0{,}47$, est en dehors du triangle**. Un point situé sur la même demi-droite issue de $D_{65}$ mais à l’intérieur du gamut donne un **jaune de teinte voisine et de pureté un peu plus faible**. Cette approximation conserve la couleur perçue comme jaune à la télévision.

### 4. Étude de la sonorisation de la salle de conférence de presse

### Q4.1

#### Solution

En champ libre, la puissance d’une source omnidirectionnelle se répartit sur une sphère. À 2,0 m,

$$
I_{2\,\mathrm{m}}=\frac{P_a}{4\pi d^2}.
$$

$$
I_{2\,\mathrm{m}}=\frac{12\times10^{-6}}{4\pi (2{,}0)^2}~\mathrm{W/m^2}.
$$

$$
\boxed{I_{2\,\mathrm{m}}\simeq2{,}4\times10^{-7}~\mathrm{W/m^2}}
$$

$$
L_{2\,\mathrm{m}}=10\log_{10}\left(\frac{I_{2\,\mathrm{m}}}{I_{\text{réf}}}\right).
$$

$$
\boxed{L_{2\,\mathrm{m}}\simeq53{,}8~\mathrm{dB}}
$$

### Q4.2

#### Solution

$$
L_{10\,\mathrm{m}}=L_{2\,\mathrm{m}}-20\log_{10}\left(\frac{10}{2{,}0}\right).
$$

La perte géométrique est de 14,0 dB. On obtient **$L_{10\,\mathrm{m}}\simeq39{,}8~\mathrm{dB\,SPL}$** dans le modèle de l’énoncé.

### Q4.3

#### Solution

**Une sonorisation est nécessaire.** La voix seule est environ 16 dB sous le bruit de 70 dB SPL au premier rang et 30 dB sous le bruit au dernier rang. Un microphone proche de l’orateur, relié à un système amplifié et à des enceintes orientées vers le public, doit porter la parole au-dessus du bruit ambiant jusque dans le fond de la salle.

### 5. Transmission vidéo

### Q5.1.1

#### Solution

Pour la ligne « Type de modulation » du DR-PHYS 2, l’ordre du DT 15 est **QPSK, 16-QAM, 64-QAM**.

### Q5.1.2

#### Solution

La QPSK utilise quatre phases. Les deux modulations QAM indiquent leur nombre d’états par leur nom. La ligne « Nombre de symboles » du DR-PHYS 2 contient **4, 16 et 64**, dans cet ordre.

### Q5.1.3

#### Solution

Reporter **B, E, F**. Dans le DT 15, B présente quatre points de même module et de phases distinctes, E une grille carrée de 4 × 4 points et F une grille carrée de 8 × 8 points.

### Q5.1.4

#### Solution

Un mot de $n$ bits a $2^n$ combinaisons distinctes. Pour une constellation de $M$ états,

$$
n=\log_2 M.
$$

Reporter **2, 4 et 6 bits par symbole** dans l’ordre QPSK, 16-QAM, 64-QAM.

### Q5.1.5

#### Solution

À cadence de symboles, garde et FEC identiques, le débit binaire croît avec le nombre de bits par symbole. **La 64-QAM** fournit le plus de bits et permet le débit maximal, **32 Mbit/s** annoncé par le DT 15 dans une bande de 8 MHz. Le débit disponible est donc maximal pour coder l’image en conditions idéales.

### Q5.2.1

#### Solution

À cadence de symboles, garde et FEC inchangés, les autres facteurs se simplifient dans le quotient demandé.

$$
R_d=\frac{D_{64\text{-QAM}}}{D_{16\text{-QAM}}}.
$$

$$
R_d=\frac{6}{4}.
$$

$$
\boxed{R_d=1{,}5}
$$

### Q5.2.2

#### Solution

$$
D'=\frac{D_{\max}}{R_d}.
$$

$$
D'=\frac{32}{1{,}5}~\mathrm{Mbit/s}.
$$

$$
\boxed{D'\simeq21{,}3~\mathrm{Mbit/s}}
$$

Cette valeur est à reporter dans la colonne **16-QAM, garde 1/32, FEC 7/8**. Elle dépasse le minimum de **10 Mbit/s** demandé.

### Q5.2.3

#### Solution

Le tableau DT 16 annoncé ne figure pas dans le dossier local. À garde et FEC inchangés, le débit normalisé de la deuxième colonne se déduit du débit normalisé de référence **31,7 Mbit/s**, imprimé sur le DR-PHYS 3.

$$
D'_{\mathrm{norm}}\simeq31{,}7\times\frac{4}{6}~\mathrm{Mbit/s}.
$$

On obtient **environ 21,1 Mbit/s**, à reporter dans la deuxième colonne. La différence avec 21,3 Mbit/s vient de la référence constructeur arrondie à 32 Mbit/s dans le calcul de Q5.2.2.

Pour la troisième colonne imprimée sur le DR-PHYS 3, à modulation et FEC identiques, un symbole dure $T_u(1+g)$ avec $g$ la garde relative. Le facteur de débit quand la garde passe de 1/32 à 1/8 est

$$
\frac{1+1/32}{1+1/8}=\frac{11}{12}.
$$

| Débit en Mbit/s | 64-QAM, garde 1/32 | 16-QAM, garde 1/32 | 16-QAM, garde 1/8 |
| --- | ---: | ---: | ---: |
| Calculé sur la référence constructeur | 32 | 21,3 | 19,6 |
| Sur la référence normalisée du DR | 31,7 | ≈ 21,1 | ≈ 19,4 |

### 6. Image numérique

### Q6.1

#### Solution

La fenêtre Photoshop indique 1 920 pixels de large et 1 080 pixels de haut.

$$
N=1\,920\times1\,080.
$$

$$
\boxed{N=2\,073\,600~\mathrm{pixels}}
$$

### Q6.2

#### Solution

La résolution indiquée est de **72 pixels par pouce**. Les dimensions associées, à cette densité, sont

$$
L=\frac{1\,920}{72}\times2{,}54~\mathrm{cm}.
$$

$$
\boxed{L\simeq67{,}73~\mathrm{cm}}
$$

$$
H=\frac{1\,080}{72}\times2{,}54~\mathrm{cm}.
$$

$$
\boxed{H=38{,}10~\mathrm{cm}}
$$

### Q6.3

#### Solution

Le mode est **RVB (RGB) à 8 bits par composante**, avec 256 codes possibles par primaire. Les trois composantes de couleur occupent **24 bits par pixel**, hors information de transparence.

### Q6.4

#### Solution

Les pixels sont carrés et le rapport des dimensions vaut

$$
\frac{1\,920}{1\,080}=\frac{16}{9}.
$$

**Le format 16/9 et les 8 bits par primaire** sont conformes à la charte.

### Q6.5

#### Solution

| Champ Photoshop | Valeur |
| --- | ---: |
| Teinte | 120° |
| Saturation | 80 % |
| Luminosité du sélecteur TSL | 100 % |
| Rouge | 51 |
| Vert | 255 |
| Bleu | 51 |

**Le fond est vert vif.** La composante verte est maximale, les composantes rouge et bleue sont égales et plus faibles. La valeur de 100 % lue dans le sélecteur est le réglage de luminosité, appelé « luminance » dans la question.

### Q6.6

#### Solution

Placer **$V_{T1}(0{,}30\,;\,0{,}54)$** et tracer la demi-droite $D_{65}V_{T1}$ jusqu’au bord du triangle BT.709. La référence de pureté est l’intersection $S_1$ avec ce bord, sur le côté bleu–vert, vers $(0{,}297\,;\,0{,}589)$.

$$
P_1=\frac{D_{65}V_{T1}}{D_{65}S_1}.
$$

On peut prendre le rapport des écarts d’ordonnées, puisque les points sont alignés.

$$
P_1\simeq\frac{0{,}540-0{,}329}{0{,}589-0{,}329}.
$$

**La pureté relative au gamut TVHD est d’environ 81 %, soit 80 % à la précision du tracé.**

### Q6.7

#### Solution

**La saturation respecte la charte**. Le sélecteur Photoshop affiche 80 %, et le tracé par rapport au bord du gamut TVHD fournit une pureté d’environ 80 %.

### Q6.8

#### Solution

La teinte et la saturation indiquées restent identiques. Dans le modèle de l’exercice, on assimile la baisse de luminosité à un facteur commun de 0,8 sur les contributions lumineuses, donc aussi sur les trois composantes tristimulus. Dans les coordonnées normalisées,

$$
x_2=\frac{0{,}8X_1}{0{,}8(X_1+Y_1+Z_1)}.
$$

$$
y_2=\frac{0{,}8Y_1}{0{,}8(X_1+Y_1+Z_1)}.
$$

**$V_{T2}$ coïncide donc avec $V_{T1}$, vers $(0{,}30\,;\,0{,}54)$, et $P_2=P_1\simeq80\,\%$.** Le fond est plus sombre et la teinte reste verte.

## Bilan

Le débit de dimensionnement de 119,608 Mbit/s donne environ 161,5 Go pour trois heures et 6,03 To pour la semaine. Le poste de montage et le mélangeur remplissent les exigences documentées. La qualification précise du serveur T2 dépend de sa fiche technique.

Le zoom permet les deux plans, le dimmer se règle autour de 29 % avec la lumière du jour mesurée et la sonorisation est nécessaire. La 16-QAM maintient le débit HF au-dessus de 10 Mbit/s. Le gamut BT.709 permet d’approcher le jaune du mur LED et le titrage respecte le rapport d’image, la profondeur de codage et la saturation demandés.
