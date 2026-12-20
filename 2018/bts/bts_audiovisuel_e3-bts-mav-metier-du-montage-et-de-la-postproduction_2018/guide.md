# BTS Audiovisuel — e3 bts mav metier du montage et de la postproduction 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/fc8004d787623e8c115e8aeef1e18818a510e626#diff-9cd2bb7900778b99845260736ba17039b0422afe5cf6e93de0a54f6947bf4cf9) |

## Présentation du sujet

L’épreuve U3 de physique et technologie des équipements et supports (MVPTESM) porte sur la couverture du tour cycliste Vendée Poitou Charente, avec captation de la course en direct, sujets montés dans la journée et émission de plateau après l’étape. La calculatrice est autorisée. L’épreuve dure six heures, avec trois heures par partie et deux copies distinctes. Joignez les trois documents réponses à la copie de physique.

La première partie suit un trajet de production. Vous vérifiez le microphone et la caméra au tournage, puis vous dimensionnez les cartes, le réseau et le stockage du car de postproduction. Vous examinez enfin comment lire les sujets en régie et composer le signal programme. Les comparaisons entre fiches demandent de vérifier les mêmes paramètres aux deux extrémités d’une liaison.

La deuxième partie combine des calculs courts et des constructions sur le diagramme CIE. Elle mobilise le grandissement, la photométrie, les niveaux acoustiques, le débit de modulation et la séparation entre définition, résolution et profondeur de codage d’une image. Les six thèmes offrent plusieurs points d’entrée. Les questions de focales, d’éclairement et de taille d’image peuvent se traiter sans avoir fini les autres thèmes.

En technologie, notez au brouillon votre débit total avec son unité dès que vous l’avez calculé. Il sert aux cartes SxS, au temps de transfert et aux durées de stockage. En physique, placez dès la première lecture les repères que vous utiliserez sur le DR-PHYS 1 et gardez un créneau pour vérifier les coordonnées et remplir les tableaux HF. Avec 40 questions de technologie et 38 de physique, avancez sur les relevés simples en gardant du temps pour les raisonnements en plusieurs étapes.

Le PDF local rend lisibles la plupart des annexes et figures absentes de l’extraction texte. La fiche T2 (DT 11) et le tableau ETSI (DT 16) restent indisponibles. Les réponses qui en dépendent exploitent les données vérifiables et donnent le calcul ou la vérification à mener.

## Première partie - Technologie des équipements et supports

### 1 - Tournage des sujets

Le DT 02 décrit le premier maillon de la prise de son. Le DT 04 permet ensuite de suivre le signal de la console au rack, puis aux caméras. Les données d’enregistrement du DT 01 servent à dimensionner les supports.

**Rappels de cours.** Un diagramme polaire se lit en angles autour de l’axe du micro. Une réponse en fréquence se lit sur l’axe des fréquences, pour une direction donnée. Sur la courbe de niveau, un écart de −3 dB correspond à environ 0,71 de l’amplitude de référence. La prise de son dépend donc à la fois de l’orientation et du spectre.

Le débit d’un flux numérique non comprimé est le produit du nombre d’échantillons par seconde et du nombre de bits par échantillon. Pour plusieurs flux enregistrés ensemble, additionnez leurs débits avant de multiplier par la durée. Un octet contient huit bits.

### Q1.1

> [!INDICATION]
> Relevez les angles de captage dans les variantes du DT 02. Pensez à l’ouverture devant la capsule, de part et d’autre de son axe.

> [!INDICATION]
> Comparez la tolérance aux mouvements de la tête et la captation des bruits venant du reste de la salle. Une capsule à lobe arrière mérite aussi attention.

#### Solution

Le DT 02 indique les angles de captage suivants.

| Suffixe des MX412SE et MX418SE | Directivité | Angle de captage |
| --- | --- | ---: |
| /C | Cardioïde | 130° à −3 dB |
| /S | Supercardioïde | 115° à −3 dB |
| /O | Omnidirectionnelle | 360° |

**La capsule cardioïde /C convient.** Son secteur avant d’environ ±65° laisse plus de latitude aux mouvements latéraux que celui de la supercardioïde (±57,5°). Elle atténue les sons provenant des côtés et de l’arrière, alors que l’omnidirectionnelle capte sur tout l’horizon.

> [!METHODE]
> L’angle à −3 dB est l’ouverture totale. Pour un cône symétrique, divisez par deux pour évaluer l’écart admissible de part et d’autre de l’axe. Hors de cet angle, la voix est progressivement atténuée.

### Q1.2

> [!INDICATION]
> Sur la courbe de la capsule choisie, partez du niveau de référence dans le médium puis tracez l’horizontale 3 dB plus bas.

> [!INDICATION]
> Lisez les deux abscisses d’intersection sur l’échelle logarithmique. Comparez l’intervalle ainsi obtenu aux fréquences importantes pour la parole.

#### Solution

Sur la courbe « C » du DT 02, les intersections avec −3 dB par rapport au plateau à 0 dB se situent **vers 150 Hz et 16 kHz**. Cette bande couvre l’essentiel des fréquences utiles à l’intelligibilité de la voix. Les composantes les plus graves de la voix et les bruits de très basse fréquence sont atténués.

> [!PIEGE]
> La plage générale 50 Hz–17 kHz donnée dans la fiche et la bande mesurée sur une courbe avec un seuil à −3 dB répondent à deux spécifications différentes. Sur la courbe, une même distance horizontale représente un même rapport de fréquences.

### Q1.3

> [!INDICATION]
> Repérez le type de microphone et la présence d’un préamplificateur. Cherchez ensuite comment l’entrée micro de la console peut alimenter ces éléments au moyen du câble audio.

#### Solution

Le microphone électrostatique et son préamplificateur en ligne nécessitent une alimentation continue. Le DT 02 indique une alimentation duplex de **11 à 52 V, 2,0 mA**. La console doit fournir l’**alimentation fantôme +48 V** sur l’entrée micro symétrique utilisée. La même tension continue est appliquée aux deux conducteurs du signal par rapport à la masse, et l’entrée récupère l’audio en différentiel.

> [!METHODE]
> Le préampli de la console se règle sur l’entrée micro du premier maillon. Au départ vers la caméra, choisissez le réglage adapté au signal reçu. La tension fantôme est utile sur la liaison du microphone électrostatique.

### Q1.4

> [!INDICATION]
> Comparez les sorties des cartes du rack avec les entrées de la caméra. Pour chaque paire, vérifiez le type de signal, le niveau ou la norme, puis le connecteur.

> [!INDICATION]
> Partez du signal MADI qui entre dans le rack. Repérez la liaison qui permet de conserver sa nature jusqu’à l’enregistrement.

#### Solution

Les DT 01 et 03 font apparaître trois liaisons audio possibles entre le rack et la caméra.

- **Analogique symétrique au niveau ligne** entre une carte de sorties analogiques et l’entrée XLR de la caméra en mode LINE.
- **Numérique AES/EBU (AES3)** entre une carte de sorties AES/EBU et l’entrée audio compatible AES3 du PXW-X400.
- **Numérique SDI à audio embarqué** entre la carte HD-SDI du rack et l’entrée SDI du PXW-X400 (normes SMPTE ST 292 et ST 259, 4 canaux audio).

**L’AES/EBU est préférable pour la caméra spécifiée.** Le signal issu de la console et transporté en MADI jusqu’au rack reste numérique, ce qui évite une conversion numérique-analogique puis analogique-numérique. La liaison SDI supposerait d’insérer le son dans un flux vidéo SDI, que le synoptique du DT 04 ne montre pas : elle est écartée.

> [!PIEGE]
> Un connecteur XLR peut transporter un signal analogique ou AES3. La caméra doit être réglée pour la norme effectivement reçue. Sur une sortie ligne, choisissez le niveau de référence qui correspond à celui du rack et réglez le gain pour garder de la marge avant l’écrêtage.

### Q1.5

> [!INDICATION]
> Attribuez une sortie physique à chaque caméscope. Utilisez le nombre de sorties par carte du DT 03 et arrondissez le nombre de cartes dans le sens qui satisfait la demande.

#### Solution

**Oui.** La console reçoit le microphone et envoie le son par MADI au SD-Mini Rack. Le rack distribue une copie du signal à chaque caméra. Avec une liaison par caméra et des modules de huit sorties (DT 03), l’entier supérieur du quotient vaut

$$
N_{\mathrm{modules}}=\left\lceil\frac{10}{8}\right\rceil.
$$

**Deux modules** à huit départs offrent 16 liaisons, dont dix sont nécessaires. Deux cartes de sorties AES/EBU à huit prises permettent ce câblage, en cohérence avec le choix numérique de Q1.4 ; deux cartes analogiques conviendraient aussi pour une liaison en niveau ligne.

### Q1.6

> [!INDICATION]
> Dans le DT 01, relevez la définition effective de l’image puis le mode auquel se rapporte la résolution horizontale annoncée.

#### Solution

Le DT 01 donne **1 920 pixels effectifs en horizontal et 1 080 en vertical** sur les capteurs Full HD de 2/3 pouce. La résolution horizontale est annoncée à **1 000 lignes TV ou plus** en mode 1 920 × 1 080i. La caméra capte donc au format Full HD.

### Q1.7

> [!INDICATION]
> Identifiez la technologie dans le DT 01. Pour la comparer au CCD, suivez le trajet des charges du photosite jusqu’au circuit de lecture.

#### Solution

La caméra utilise **trois capteurs CMOS Exmor**. Un capteur CMOS comporte une électronique de conversion et d’adressage au niveau ou à proximité des photosites, avec lecture par lignes ou colonnes. Dans un CCD, les charges sont transférées successivement de cellule en cellule vers le registre et l’amplificateur de sortie. L’architecture CMOS permet notamment d’intégrer davantage de fonctions de lecture sur la puce et de limiter la consommation.

### Q1.8

> [!INDICATION]
> Reliez le temps d’intégration à la lumière reçue et à la distance parcourue par un sujet mobile pendant la pose. Appliquez ce compromis aux gestes d’un intervenant.

#### Solution

La caractéristique est le **temps de pose**, ou temps d’exposition. L’obturateur électronique (*shutter*) règle la durée pendant laquelle le capteur accumule les charges dues à la lumière pour former une trame ou une image. Une pose courte réduit le flou de mouvement et la quantité de lumière reçue. Les mouvements ordinaires d’un orateur ne justifient pas un obturateur rapide. En 50i, le DT 01 propose des vitesses de **1/60 s à 1/2000 s** : la plus lente, **1/60 s**, laisse entrer le plus de lumière et suffit aux gestes d’un intervenant ; une vitesse rapide ne se justifie pas ici.

### Q1.9

> [!INDICATION]
> Déterminez ce que mesurent les deux dimensions et ce que mesure la valeur en mégabits par seconde. Expliquez à quel moment du dérushage cette copie peut servir.

#### Solution

Le **proxy** est une copie vidéo allégée utilisée pour le dérushage ou le montage hors ligne. **640 × 360** indique sa définition en pixels, largeur puis hauteur, au rapport 16/9. **3 Mbit/s** est le débit binaire cible de cette vidéo compressée en AVC/H.264 Long GOP et à débit variable, selon le DT 01.

### Q1.10

> [!INDICATION]
> Imaginez que le monteur accède à une image précise au milieu d’un clip. Demandez-vous quelles autres images doivent être décodées dans chacun des deux modes.

#### Solution

**I** signifie *Intra*. Chaque image est comprimée indépendamment. **L** signifie *Long GOP*. Le codage utilise les ressemblances entre plusieurs images d’un groupe et des dépendances entre images de référence. **Le XAVC-I est le plus commode au montage** pour l’accès à une image quelconque, le déplacement dans les rushes et la lecture de plusieurs pistes, au prix d’un débit de stockage plus élevé.

### Q1.11

> [!INDICATION]
> Dans les lignes XAVC Intra et XAVC Long du DT 01, relevez le nom commun de la compression vidéo. Les lettres I et L qualifient son usage.

#### Solution

Les deux modes utilisent le codec **MPEG-4 AVC, aussi désigné H.264** (DT 01). Ils diffèrent par la structure du codage des images.

### Q1.12

> [!INDICATION]
> Repérez la ligne vidéo du mode XAVC-I dans le DT 01. Conservez l’unité et précisez si le constructeur annonce une valeur cible ou maximale.

#### Solution

Le DT 01 annonce **112 Mbit/s au maximum pour la vidéo en XAVC-I**, en mode CBG (*Constant Bytes per GOP*, nombre d’octets constant par groupe d’images).

### Q1.13

> [!INDICATION]
> Comptez les échantillons de luma et de chroma pour deux pixels voisins sur une ligne. Ramenez ce total à un pixel avant d’appliquer la quantification.

> [!INDICATION]
> Repérez ce que cadence le nombre 50 dans 50i. Faites le calcul en trames, ou convertissez la cadence en images complètes avant de multiplier par les 1 080 lignes actives.

#### Solution

En 4:2:2, deux pixels apportent deux échantillons de luminance et deux échantillons de chrominance au total, soit 20 bits par pixel en moyenne à 10 bits par échantillon. En 50i, les 50 trames équivalent à 25 images complètes par seconde. Pour les seuls pixels actifs,

$$
D_{\mathrm{net}}=1\,920\times1\,080\times25\times20~\mathrm{bit/s}.
$$

$$
\boxed{D_{\mathrm{net}}=1\,036{,}8~\mathrm{Mbit/s}}
$$

> [!PIEGE]
> Dans le calcul du débit net, on travaille avec les pixels actifs. Le débit d’une liaison de transport HD-SDI inclut en plus les intervalles de suppression et d’autres données. Pour le 50i, on compte 50 trames de moitié moins de lignes qu’une image complète.

### Q1.14

> [!INDICATION]
> Formez un rapport entre les débits du même signal vidéo avant et après compression. Vous pouvez aussi donner la fraction du débit d’origine que représente le fichier comprimé.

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

> [!INDICATION]
> Calculez d’abord le débit du LPCM à partir du nombre de canaux, de la fréquence d’échantillonnage et de la quantification. Ajoutez la vidéo principale et le proxy.

> [!INDICATION]
> Convertissez les heures en secondes et le volume de bits en octets. Déterminez ensuite combien de cartes sont nécessaires pour dépasser le volume obtenu.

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

> [!METHODE]
> Le débit cumulé représente environ 53,8 Go/h. Une carte de 64 Go offre ainsi environ 71 min de rushes dans le modèle de calcul, ce qui permet de vérifier rapidement l’arrondi à trois cartes.

### Q1.16

> [!INDICATION]
> Vérifiez les exigences de définition, de support et de durée. Ajoutez le bénéfice du codage image par image au moment du montage.

#### Solution

**Le XAVC-I répond au cahier des charges.** Il permet d’enregistrer en HD sur SxS à débit très inférieur au débit net, avec un proxy plus léger pour les opérations de dérushage et de montage hors ligne. L’indépendance des images comprimées facilite le montage rapide dans la journée. Le dimensionnement de Q1.15 permet d’enregistrer les trois heures demandées.

### 2 - La post-production

Le DT 05 montre quels équipements partagent le réseau. La station et le commutateur ont leurs propres caractéristiques dans les DT 06 et 07. Les DT 08 et 09 renseignent la compatibilité avec le stockage et le logiciel.

**Rappels de cours.** Sur un trajet série, le débit du tronçon le plus lent borne le débit de bout en bout. Le lien qui dessert un serveur partagé peut transporter en même temps des transferts provenant de plusieurs postes. Une durée de transfert ou de stockage est un volume divisé par un débit, avec une même unité de quantité de données.

En IPv4, les bits à 1 du masque correspondent au préfixe du réseau. Les bits d’hôte tous à 0 désignent le réseau et les bits d’hôte tous à 1 donnent l’adresse de diffusion pour le sous-réseau étudié.

### Q2.1

> [!INDICATION]
> Lisez les expressions soulignées dans la ligne Lenovo P910 du DT 09. Classez les repères par famille de composant puis développez les termes anglais.

#### Solution

| Repère du DT 09 | Signification pour le Lenovo P910 |
| --- | --- |
| 1 | Deux processeurs, chacun de 8 à 16 cœurs. |
| 2 | Fréquence d’horloge du processeur d’au moins 2,1 GHz. |
| 3 | Processeurs Intel de génération v4, de la famille Xeon dans la configuration du P910. |
| 4 | 32 ou 64 Go de mémoire vive de type DDR4. |
| 5 | Classe de vitesse DDR4-2400, correspondant à 2 400 mégatransferts par seconde. |

### Q2.2

> [!INDICATION]
> Sur la ligne du disque, distinguez capacité, interface, débit et vitesse mécanique. Sur celle de la carte graphique, repérez modèle, mémoire embarquée et bus.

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

> [!INDICATION]
> Mettez les lignes DT 06 et DT 09 en regard. Comparez la fréquence et les cœurs par processeur, puis la RAM et le modèle exact du GPU.

#### Solution

**Oui.** Pour le P910, le DT 09 qualifie Media Composer à partir de la version 8.5 et accepte l’accès à NEXIS. Les deux Xeon E5-2690 v4 du DT 06 ont chacun **14 cœurs à 2,6 GHz**, dans la plage 8–16 cœurs et au-dessus du seuil de 2,1 GHz. Les **64 Go de DDR4-2400** correspondent à une configuration admise. La **NVIDIA M6000** figure parmi les GPU qualifiés.

### Q2.4

> [!INDICATION]
> Relevez la ligne « Ports » du DT 07 en associant à chaque famille de prises les vitesses qu’elle peut négocier.

#### Solution

Le DT 07 donne **24 ports Ethernet cuivre RJ45 à 10, 100 ou 1 000 Mbit/s** et **deux ports SFP+ à 10 Gbit/s**.

### Q2.5

> [!INDICATION]
> Convertissez en bit/s le débit de stockage annoncé en Mo/s et comparez-le aux ports du switch. Le lien du serveur doit transporter les accès concurrents des différents postes.

#### Solution

**Raccorder le NEXIS à un port 10 GbE SFP+** du Dell avec des interfaces adaptées aux deux extrémités. Le serveur annonce jusqu’à 600 Mo/s, soit **4,8 Gbit/s**. Une liaison à 1 Gbit/s limiterait les transferts simultanés des postes même si le serveur pouvait fournir davantage. Le Dell N2024 est qualifié pour le NEXIS Pro (DT 08).

> [!METHODE]
> Un Mo contient huit mégabits. Le total servi par le NEXIS peut dépasser le débit d’un seul poste, même si chaque station est raccordée en Gigabit.

### Q2.6

> [!INDICATION]
> Déterminez le nombre de bits d’hôte à partir du masque. Repérez dans quel bloc du dernier octet se trouve l’adresse du contrôleur.

> [!INDICATION]
> Identifiez les deux adresses extrêmes réservées au réseau et à la diffusion, puis les adresses encore attribuables.

#### Solution

L’adresse du contrôleur est **169.254.10.10** (DT 08). Avec le masque 255.255.255.224, le préfixe est de 27 bits et le bloc contient 32 adresses. Le dernier octet 10 appartient au bloc de 0 à 31.

| Usage | Adresse |
| --- | --- |
| Sous-réseau | 169.254.10.0/27 |
| Diffusion | 169.254.10.31 |
| Hôtes | 169.254.10.1 à 169.254.10.30 |

Pour les autres équipements, **réserver .10 au NEXIS** et attribuer des adresses distinctes dans la plage. Le poste d’ingest peut par exemple utiliser 169.254.10.20.

### Q2.7

> [!INDICATION]
> Suivez le trajet du poste d’ingest au serveur sur le DT 05 et comparez les vitesses de tous les tronçons utilisés.

> [!INDICATION]
> Reprenez le volume des trois flux de Q1.15 dans une unité cohérente avec le débit de transfert, puis convertissez la durée obtenue en minutes.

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

> [!PIEGE]
> Pour ce trajet, le port d’ingest fournit au plus 125 Mo/s. Retenir le débit de 600 Mo/s du stockage donnerait une durée trop courte : ce débit ne traverse pas le port du poste d’ingest.

### Q2.8

> [!INDICATION]
> Distinguez la capacité d’une unité et l’extension maximale du système d’après le DT 08. Vérifiez combien d’unités peuvent être réunies au total.

#### Solution

Un NEXIS Pro 20TB offre **20 To** nominaux. Le DT 08 autorise jusqu’à quatre unités au total. Quatre unités de 20 To fournissent **80 To**. Avec quatre unités de 40 To, on atteint le **maximum de 160 To** annoncé pour la gamme.

### Q2.9

> [!INDICATION]
> Calculez le volume d’une heure de rushes avec l’audio et le proxy. Divisez chaque capacité, exprimée dans la même unité, par ce volume horaire.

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

> [!INDICATION]
> Calculez la durée cumulée produite par les équipes sur sept jours. Appliquez ensuite le volume horaire de Q2.9 et comparez au serveur réellement choisi.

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

Un sujet diffusé en régie passe par un transfert de fichier, une lecture par le serveur, puis un mélange vidéo. La validation de ces étapes mobilise les caractéristiques de stockage, de décodage et de référence vidéo.

**Rappels de cours.** Répartir des blocs sur plusieurs disques peut augmenter le débit. La redondance s’obtient avec des copies ou de la parité et se mesure au nombre de pannes de disques tolérées. La capacité utile dépend de ce qui est réservé à cette redondance.

Un banc M/E gère les transitions entre sources. Un incrustateur combine un avant-plan et un arrière-plan à partir d’une clé. Un redimensionneur change la taille et la position d’une source. Le *genlock* verrouille la cadence et la phase des signaux sur une référence commune.

### Q3.1

> [!INDICATION]
> Identifiez le principe physique utilisé pour mémoriser les données et la présence éventuelle de pièces mobiles selon le support.

#### Solution

Un **SSD** stocke les données dans de la mémoire électronique non volatile, généralement flash NAND. Un disque dur magnétique utilise des plateaux en rotation et une tête mobile pour lire et écrire.

### Q3.2

> [!INDICATION]
> Pour une utilisation en car, pensez au comportement lors des déplacements, à l’accès aux fichiers et au coût pour un même volume.

#### Solution

Le SSD a un **temps d’accès plus court** et résiste mieux aux chocs en fonctionnement grâce à l’absence de mécanique mobile. Son **coût par To est généralement plus élevé** et ses cellules supportent un nombre fini de cycles d’écriture.

### Q3.3

> [!INDICATION]
> Demandez-vous quel rôle joue l’alpha dans une image composée et si le fichier à lire doit laisser une autre image visible derrière lui. Pour choisir un modèle, repérez dans sa fiche la mention d’un support explicite de l’alpha.

#### Solution

Le modèle à relever serait celui dont la documentation mentionne explicitement l’enregistrement d’une couche **alpha**, qui décrit l’opacité de chaque pixel avec la vidéo. Le DT 11 manque dans le dossier local, donc la référence ne peut pas être établie. **L’alpha est dispensable pour la lecture de sujets montés plein écran**. Il servirait si le T2 devait fournir un habillage transparent à superposer à une autre image.

> [!METHODE]
> Une image de synthèse avec texte et fond transparent peut fournir deux informations au mélangeur. Le signal de remplissage porte les couleurs et la clé indique la transparence qui permet de les combiner au programme.

### Q3.4

> [!INDICATION]
> Pour chaque procédé d’agrégation, demandez-vous où sont écrits les blocs et quels éléments permettraient de les retrouver après une panne.

#### Solution

Le DT 11 est nécessaire pour attribuer à chaque modèle sa configuration de disques. Les procédés usuels à reconnaître dans la fiche sont les suivants.

| Procédé | Fonctionnement |
| --- | --- |
| RAID 0 | Les blocs sont répartis sur les disques. Tous contribuent au débit et à la capacité. La perte d’un disque rend l’ensemble illisible. |
| RAID 1 | Les données sont dupliquées en miroir. À deux disques identiques, un seul disque fournit la capacité utile et les données restent disponibles après la panne de l’autre. |
| RAID 5 | Les données et une parité répartie sont écrites sur plusieurs disques. L’équivalent d’un disque sert à la redondance et la grappe tolère une panne de disque. |
| RAID 6 | Une double parité mobilise l’équivalent de deux disques et permet de tolérer deux pannes de disque. |

### Q3.5

> [!INDICATION]
> Classez les configurations par tolérance à la panne. Pour celle qui offre la meilleure protection, identifiez la part des disques utilisée pour la redondance.

#### Solution

Comparer les configurations selon le **nombre de pannes de disques tolérées**, puis déterminer la capacité utile. Pour $n$ disques identiques de capacité $c$, un RAID 5 fournit $(n-1)c$ et un RAID 6 fournit $(n-2)c$, avant les réserves de formatage. Un miroir simple fournit $c$ avec deux disques. **La référence et la capacité numérique dépendent du DT 11 manquant.**

> [!PIEGE]
> Commencez le calcul avec la capacité d’un disque si la fiche détaille les disques individuels. Si elle indique déjà la capacité utile, celle-ci intègre la redondance et sert directement au calcul de durée.

### Q3.6

> [!INDICATION]
> Il faut d’abord disposer d’une capacité utile et d’un débit total du fichier Grass Valley HQ. Convertissez la capacité et le débit de façon à trouver une durée.

> [!INDICATION]
> À stockage fixé, faites varier le débit et observez l’évolution de la durée. Le même raisonnement s’applique au débit des fichiers XAVC-I destinés à être lus.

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

> [!INDICATION]
> Identifiez le format du fichier livré au serveur. Cherchez à la fois le nom du codec, ses variantes compatibles et son conteneur dans les possibilités d’import du T2.

#### Solution

Il faut comparer, dans les spécifications d’import et de lecture du T2, le **codec et son profil, le conteneur et le format HD** du fichier exporté par Media Composer. Pour un export en XAVC-I, un support générique du H.264 ne suffit pas à garantir la prise en charge de ce profil et de ce conteneur. En l’absence du DT 11 et de paramètres d’export imposés par le sujet, **la compatibilité directe reste indéterminée**. Si l’export original ne figure pas parmi les formats pris en charge, il faut exporter ou transcoder vers un format HD explicitement accepté par le serveur.

### Q3.8

> [!INDICATION]
> Réunissez les conditions de transfert, de décodage, de sortie vidéo, de capacité et de protection. Indiquez ce qui permet de valider chacune dans le dossier.

#### Solution

Le DT 05 prévoit bien le transfert réseau de la postproduction au serveur T2 pour la diffusion des sujets. **La compatibilité est conditionnée** par le choix d’un format de fichier accepté en HD, d’une sortie compatible avec le mélangeur et d’une configuration offrant la redondance et la capacité voulues. Un sujet plein écran ne demande pas de couche alpha. La fiche manquante empêche de valider le modèle et le format de livraison définitifs.

### Q3.9

> [!INDICATION]
> Cherchez la rubrique « Reference » dans le DT 10. Repérez l’interface de l’entrée et les formes de référence qu’elle reconnaît.

#### Solution

**Oui.** L’entrée de référence BNC 75 Ω avec renvoi du DT 10 accepte une **synchronisation analogique HD à trois niveaux** (*tri-level sync*) ou un **black burst analogique**. Les appareils de la régie se verrouillent sur la même référence pour aligner les débuts de lignes et de trames.

### Q3.10

> [!INDICATION]
> Retrouvez la période d’une ligne à partir de la cadence d’image complète et du nombre total de lignes de chaque format.

> [!INDICATION]
> Prenez le noir comme niveau de référence. Placez le motif de synchronisation horizontale et, pour la référence PAL, la salve de sous-porteuse sur le palier arrière.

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

> [!METHODE]
> Pour tracer la période, prenez deux positions homologues de la synchronisation, par exemple le début du lobe négatif de deux lignes consécutives. Sur le tri-niveau, la transition du lobe négatif au lobe positif fournit un passage par zéro bien défini.

### Q3.11

> [!INDICATION]
> Repérez dans le DT 10 le bloc qui traite une transition entre deux sources du programme, puis comptez les bancs qui le proposent.

#### Solution

Le fondu entre deux sources se fait dans un banc **Mix/Effet (M/E)**. Le MVS3000A possède **deux bancs M/E** (DT 10).

### Q3.12

> [!INDICATION]
> Pour un habillage superposé, distinguez l’image du graphisme et l’information qui définit où l’appliquer. Identifiez le bloc correspondant dans le DT 10.

#### Solution

Utiliser un **incrustateur** (*keyer*) pour superposer l’habillage au programme à l’aide d’une clé. Le mélangeur possède **huit keyers**, quatre par banc M/E.

### Q3.13

> [!INDICATION]
> Listez les opérations à appliquer à chaque fenêtre, puis vérifiez le nombre de voies qui peuvent les exécuter ensemble sur un même banc.

#### Solution

Un **keyer doté d’un resizer 2.5D** peut incruster une source, en réduire la taille et la déplacer. Deux fenêtres demandent deux de ces voies, une par source. **Le mélangeur en possède quatre au total**, dont deux sur chaque banc M/E. Un seul banc suffit au double fenêtrage et dispose encore d’autres keyers pour l’habillage.

> [!PIEGE]
> Le multiview sert au mur de contrôle de la régie. Pour composer des fenêtres à l’antenne, construisez le signal Programme sur le banc M/E avec incrustateurs et redimensionneurs.

### Q3.14

> [!INDICATION]
> Reprenez chaque demande du réalisateur et associez-lui une fonction documentée. Vérifiez que le mode HD et la référence de synchronisation sont utilisables dans ce car.

#### Solution

**Le MVS3000A convient à la réalisation.** Il accepte le 1080/50i et le verrouillage sur une référence commune. Ses deux bancs M/E permettent les coupes, fondus et volets. Les deux keyers avec resizer d’un même banc assurent le double fenêtrage et les autres keyers peuvent incruster le titrage ou l’habillage.

## Deuxième partie - Physique

### 1. Cadrage sur le plateau

Le plan serré impose une taille d’image au niveau des épaules. Le plan large impose une ouverture suffisante pour réunir les participants, à la même position de caméra.

**Rappels de cours.** Le grandissement absolu est le rapport taille de l’image sur taille de l’objet. Les rayons passant par le centre optique donnent deux triangles semblables. À grande distance, le capteur est dans un plan proche du plan focal. L’angle horizontal total ouvre de part et d’autre de l’axe, jusqu’aux deux bords du capteur.

### Q1.1

> [!INDICATION]
> Appliquez la fraction indiquée à la dimension horizontale du capteur. Conservez l’unité du capteur.

#### Solution

Avec $l_c$ la largeur du capteur, l’image des épaules mesure

$$
L' = 0{,}60\,l_c.
$$

$$
\boxed{L'=5{,}76~\mathrm{mm}}
$$

### Q1.2

> [!INDICATION]
> Construisez les deux triangles de part et d’autre du centre optique. Exprimez le grandissement en utilisant la distance caméra–sujet et la distance lentille–capteur.

> [!INDICATION]
> Utilisez l’hypothèse d’un sujet éloigné pour relier la distance lentille–capteur à la focale. Mettez toutes les longueurs dans la même unité.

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

> [!INDICATION]
> Relevez les deux limites de focale dans la colonne de la référence BRM et comparez avec le réglage calculé.

#### Solution

**Oui.** Le zoom FUJINON XA20s×8,5BRM couvre **8,5 à 170 mm** (DT 12). Il peut donc être réglé à environ 38,4 mm. La distance du présentateur (4 m) dépasse la distance minimale indiquée de 0,9 m.

### Q1.4

> [!INDICATION]
> Imaginez l’évolution de l’angle entre les deux rayons qui passent par les bords du capteur si celui-ci se rapproche du centre optique.

#### Solution

Le plan le plus large correspond à la focale minimale, **8,5 mm** (DT 12).

### Q1.5

> [!INDICATION]
> Sur la figure 2, isolez un triangle rectangle entre le centre optique, le milieu du capteur et l’un de ses bords. Quel angle et quelle largeur interviennent dans ce triangle ?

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

> [!PIEGE]
> Le triangle utilise la demi-largeur du capteur et donne le demi-angle. Le DT 12 fournit un contrôle indépendant, avec 58°51′ à 8,5 mm.

### Q1.6

> [!INDICATION]
> Utilisez les cotes de la figure 1 pour calculer l’angle nécessaire de part et d’autre de l’axe dans le plan du présentateur. Vérifiez la conclusion pour les deux plans demandés.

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

La mesure avec les deux projecteurs allumés fournit une référence pour le réglage. La fiche du projecteur et la géométrie du plateau permettent de vérifier cette mesure.

**Rappels de cours.** L’éclairement en lux est le flux lumineux reçu par unité de surface. À intensité fixée, il diminue comme l’inverse du carré de la distance. Pour une surface inclinée, le cosinus de l’angle d’incidence rend compte de sa projection. Les éclairements des sources s’ajoutent au point de mesure.

### Q2.1

> [!INDICATION]
> Identifiez ce que mesure le luxmètre quand les trois contributions sont présentes. Retirez la lumière du jour et exploitez la symétrie des deux projecteurs.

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

> [!INDICATION]
> Identifiez la grandeur lumineuse portée dans une direction, la distance de la source à la surface et la direction de référence de l’angle sur le schéma.

#### Solution

Dans $E_\alpha=I\cos\alpha/d^2$, **$I$ est l’intensité lumineuse du projecteur dans la direction du visage, en candelas (cd)**. $d$ est la distance du projecteur à la surface éclairée, en mètres. $\alpha$ est l’angle d’incidence entre la normale à la surface et la direction qui relie la surface au projecteur.

### Q2.2.2

> [!INDICATION]
> Visualisez une surface frappée de plein fouet par le rayon et une surface qu’il rase. Dans quel cas l’angle avec la normale est-il nul ?

#### Solution

Pour $\alpha=0$, le rayon arrive **perpendiculairement à la surface**. À distance et intensité fixées, l’éclairement est maximal.

$$
E_0=\frac{I}{d^2}.
$$

### Q2.2.3

> [!INDICATION]
> Écrivez la loi avec l’angle nul, puis faites apparaître le même facteur dans l’expression à l’angle quelconque.

#### Solution

À même distance et à même intensité lumineuse,

$$
\boxed{E_\alpha=E_0\cos\alpha}
$$

### Q2.3

> [!INDICATION]
> Les trois choix qui repèrent une case du tableau photométrique sont la mise au point du faisceau, la température de couleur et la distance.

#### Solution

Au croisement de la ligne **L5-C, Spot 15°** et de la colonne **5 m, 5 600 K**, le DT 13 donne **$E_0=1\,210~\mathrm{lx}$**.

> [!PIEGE]
> Le 15° indiqué dans la ligne Spot 15° est l’ouverture du faisceau du projecteur. L’angle d’incidence de la figure 3 est mesuré au visage et intervient dans le cosinus de la loi.

### Q2.4

> [!INDICATION]
> Relevez l’angle de la figure 3. Vérifiez que la distance correspond à celle de la case utilisée en Q2.3, puis corrigez l’éclairement par l’inclinaison.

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

> [!INDICATION]
> Repartez de l’addition des éclairements avec la nouvelle consigne et le même jour. Déterminez la contribution à fournir par chacun des deux appareils.

#### Solution

La consigne s’écrit $E'_T=E_j+2E_{1P}$. Il faut donc que chaque projecteur apporte

$$
E_{1P}=\frac{E'_T-E_j}{2}.
$$

$$
\boxed{E_{1P}=300~\mathrm{lx}}
$$

### Q2.6

> [!INDICATION]
> Comparez l’éclairement demandé à un projecteur à ce que ce projecteur produit lorsqu’il est réglé au maximum.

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

Le DR-PHYS 1 accueille les primaires de deux systèmes, le mélange du mur LED et le blanc D65. Vous utiliserez à nouveau le triangle BT.709 pour le fond de titrage.

**Rappels de cours.** La chromaticité donne les proportions normalisées des composantes tristimulus. Le lieu spectral décrit les lumières monochromatiques et le triangle de trois primaires décrit leurs mélanges par addition d’intensités positives. La direction partant du blanc vers une couleur permet de lire une dominante sur le lieu spectral. Pour une pureté relative à un écran, le point de référence est le bord du gamut de cet écran dans cette direction.

### Q3.1

> [!INDICATION]
> Cherchez les longueurs d’onde sur la courbe extérieure du DR-PHYS 1, puis projetez chaque point sur les axes. La grille permet une lecture approchée.

#### Solution

Sur le DR-PHYS 1, placer les points sur le lieu spectral aux repères de longueur d’onde. La lecture des graduations donne approximativement

| Point | Longueur d’onde | $x$ | $y$ |
| --- | ---: | ---: | ---: |
| $R_1$ | 620 nm | 0,69 | 0,31 |
| $V_1$ | 520 nm | 0,075 | 0,835 |
| $B_1$ | 470 nm | 0,124 | 0,058 |

### Q3.2

> [!INDICATION]
> Commencez par faire varier le mélange de deux LED. Demandez-vous quelle région devient accessible lorsque vous ajoutez progressivement la troisième.

#### Solution

**Relier $R_1$, $V_1$ et $B_1$ et hachurer le triangle délimité.** Chaque côté représente les mélanges de deux LED, chaque sommet une LED seule et l’intérieur les mélanges additifs des trois LED.

### Q3.3

> [!INDICATION]
> Écartez la LED dont l’intensité est nulle. Utilisez le rapport entre l’intensité et l’ordonnée chromatique pour pondérer les deux contributions restantes.

> [!INDICATION]
> Placez le résultat entre les deux primaires actives. Vous pourrez vérifier sa teinte en prolongeant la direction issue du blanc à la question suivante.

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

> [!METHODE]
> Les grandeurs tristimulus $X$, $Y$ et $Z$ s’additionnent quand deux lumières se superposent. Pour retrouver les coordonnées chromatiques, il faut diviser par leur somme. Le poids $Y_i/y_i$ représente précisément cette somme pour la source $i$.

### Q3.4

> [!INDICATION]
> Placez le blanc aux coordonnées du DT 14. Tracez dans le sens du blanc vers le mélange et poursuivez jusqu’à la courbe des couleurs monochromatiques.

#### Solution

Placer **$D_{65}(0{,}3127\,;\,0{,}3290)$** d’après le DT 14. Tracer la demi-droite partant de $D_{65}$ et passant par $M_1$. Son intersection avec le lieu spectral, au-delà de $M_1$, donne une **longueur d’onde dominante voisine de 580 nm**.

### Q3.5

> [!INDICATION]
> Tracez le triangle des primaires BT.709. Comparez la position du mélange à sa frontière et cherchez, sur la droite de teinte issue du blanc, une couleur affichable de teinte proche.

#### Solution

Placer les trois primaires BT.709 du DT 14 et relier les points pour tracer le gamut TVHD.

| Primaire | $x$ | $y$ |
| --- | ---: | ---: |
| Rouge | 0,640 | 0,330 |
| Vert | 0,300 | 0,600 |
| Bleu | 0,150 | 0,060 |

À $x=0{,}50$, le côté rouge–vert est vers $y=0{,}44$. **$M_1$, à $y\simeq0{,}47$, est en dehors du triangle**. Un point situé sur la même demi-droite issue de $D_{65}$ mais à l’intérieur du gamut donne un **jaune de teinte voisine et de pureté un peu plus faible**. Cette approximation conserve la couleur perçue comme jaune à la télévision.

> [!METHODE]
> Le blanc constitue le point de départ. Sur un même rayon, s’en rapprocher réduit la pureté. La première intersection avec le bord du triangle donne la limite de reproduction dans cette direction.

### 4. Étude de la sonorisation de la salle de conférence de presse

On compare à deux endroits le niveau d’une source en champ libre et celui du bruit mesuré dans la salle.

**Rappels de cours.** La puissance est l’énergie émise par unité de temps. Pour une source omnidirectionnelle, elle se répartit sur une sphère dont l’aire croît avec le carré de la distance. Un niveau d’intensité est dix fois le logarithme décimal du rapport à l’intensité de référence. Appliqué à la décroissance en inverse du carré, le logarithme fait apparaître le facteur 20 devant le logarithme du rapport des distances.

### Q4.1

> [!INDICATION]
> Répartissez la puissance acoustique sur la surface de la sphère de rayon égal à la distance au premier rang. Passez ensuite de l’intensité à son niveau logarithmique.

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

> [!INDICATION]
> Utilisez le rapport des deux distances dans l’atténuation géométrique. Le niveau doit diminuer lorsqu’on s’éloigne de l’orateur.

#### Solution

$$
L_{10\,\mathrm{m}}=L_{2\,\mathrm{m}}-20\log_{10}\left(\frac{10}{2{,}0}\right).
$$

La perte géométrique est de 14,0 dB. On obtient **$L_{10\,\mathrm{m}}\simeq39{,}8~\mathrm{dB\,SPL}$** dans le modèle de l’énoncé.

> [!METHODE]
> En champ libre, une distance doublée divise l’intensité par quatre et fait perdre environ 6 dB. Cette règle permet de vérifier l’ordre de grandeur de la perte entre 2 m et 10 m.

### Q4.3

> [!INDICATION]
> Comparez aux deux rangs le niveau de la parole seule et le niveau du bruit. La sonorisation doit rendre la parole intelligible même au rang le plus éloigné.

#### Solution

**Une sonorisation est nécessaire.** La voix seule est environ 16 dB sous le bruit de 70 dB SPL au premier rang et 30 dB sous le bruit au dernier rang. Un microphone proche de l’orateur, relié à un système amplifié et à des enceintes orientées vers le public, doit porter la parole au-dessus du bruit ambiant jusque dans le fond de la salle.

### 5. Transmission vidéo

Le DT 15 donne les modulations de l’émetteur et plusieurs constellations. Le DR-PHYS 3 permet ensuite de comparer les débits à partir du réglage initial.

**Rappels de cours.** Un point de constellation représente un symbole, c’est-à-dire un état du signal. Davantage d’états permet de transporter plus de bits par symbole. La garde apporte une marge contre les trajets multiples en allongeant le symbole transmis. Le FEC ajoute de la redondance pour corriger des erreurs. À modulation fixée, ces deux paramètres influent sur la fraction de temps ou de bits consacrée aux données utiles.

### Q5.1.1

> [!INDICATION]
> Lisez la ligne « Modulation » du DT 15. Le constructeur illustre en bas de page des constellations correspondant à plusieurs émetteurs.

#### Solution

Pour la ligne « Type de modulation » du DR-PHYS 2, l’ordre du DT 15 est **QPSK, 16-QAM, 64-QAM**.

### Q5.1.2

> [!INDICATION]
> Repérez le nombre d’états de phase en quadrature pour la PSK. Pour les QAM, interprétez le nombre qui précède leur nom.

#### Solution

La QPSK utilise quatre phases. Les deux modulations QAM indiquent leur nombre d’états par leur nom. La ligne « Nombre de symboles » du DR-PHYS 2 contient **4, 16 et 64**, dans cet ordre.

### Q5.1.3

> [!INDICATION]
> Comptez les points des constellations candidates puis examinez leur géométrie. Des arrangements circulaires et rectangulaires peuvent contenir le même nombre de points.

#### Solution

Reporter **B, E, F**. Dans le DT 15, B présente quatre points de même module et de phases distinctes, E une grille carrée de 4 × 4 points et F une grille carrée de 8 × 8 points.

> [!PIEGE]
> Le diagramme D a aussi seize points, répartis sur deux cercles. La 16-QAM carrée se reconnaît à la grille qui combine quatre niveaux en phase et quatre en quadrature.

### Q5.1.4

> [!INDICATION]
> Associez un mot binaire à chaque point. Quel nombre de mots différents peut-on former avec un bit supplémentaire ?

#### Solution

Un mot de $n$ bits a $2^n$ combinaisons distinctes. Pour une constellation de $M$ états,

$$
n=\log_2 M.
$$

Reporter **2, 4 et 6 bits par symbole** dans l’ordre QPSK, 16-QAM, 64-QAM.

### Q5.1.5

> [!INDICATION]
> À cadence donnée, comparez combien de bits de données une modulation peut transporter pendant la durée d’un symbole.

#### Solution

À cadence de symboles, garde et FEC identiques, le débit binaire croît avec le nombre de bits par symbole. **La 64-QAM** fournit le plus de bits et permet le débit maximal, **32 Mbit/s** annoncé par le DT 15 dans une bande de 8 MHz. Le débit disponible est donc maximal pour coder l’image en conditions idéales.

> [!METHODE]
> Pour une puissance moyenne comparable, une constellation plus dense rapproche les états. La 16-QAM laisse davantage de marge de décision dans le bruit, au prix d’un débit plus faible que la 64-QAM aux autres paramètres fixés.

### Q5.2.1

> [!INDICATION]
> Respectez l’ordre du quotient donné dans le sujet. Comparez les nombres de bits par symbole et expliquez quels autres facteurs sont communs.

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

> [!INDICATION]
> Utilisez le rapport de la question précédente pour partir du débit de la configuration 64-QAM. Comparez ensuite le résultat au seuil de l’organisateur.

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

> [!INDICATION]
> Le DR-PHYS 3 donne le débit de référence normalisé de la configuration initiale. Appliquez à cette référence le changement de modulation à garde et FEC constants.

> [!INDICATION]
> Pour remplir aussi la colonne à garde plus longue, calculez le rapport des durées totales des symboles. La part utile est d’autant plus faible que la garde s’allonge.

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

> [!METHODE]
> Le FEC est le rapport des bits d’information aux bits codés. L’intervalle de garde augmente la durée totale sans transporter de nouvelles données utiles. Avec un seul réglage modifié, prenez le rapport de ses facteurs et gardez les autres identiques.

### 6. Image numérique

La première fenêtre Photoshop renseigne la définition et le mode couleur. La seconde renseigne le fond. La conversion en largeur ou hauteur physique n’intervient que pour interpréter la résolution en pixels par pouce.

**Rappels de cours.** Avec des pixels carrés, le rapport largeur sur hauteur de la définition est le rapport de forme de l’image. Un codage 8 bits par primaire donne 256 niveaux pour chaque canal RVB. Dans le sélecteur de type HSV, la saturation règle l’écart relatif entre le plus grand et le plus petit code de couleur. Sur le diagramme CIE, la pureté relative est un rapport de distances déterminé pour une direction partant du blanc. Ces deux mesures de saturation sont à interpréter dans leurs modèles respectifs.

### Q6.1

> [!INDICATION]
> Identifiez les deux dimensions en pixels de la fenêtre Photoshop. Le nombre demandé porte sur le canevas entier.

#### Solution

La fenêtre Photoshop indique 1 920 pixels de large et 1 080 pixels de haut.

$$
N=1\,920\times1\,080.
$$

$$
\boxed{N=2\,073\,600~\mathrm{pixels}}
$$

### Q6.2

> [!INDICATION]
> Le champ de résolution donne une densité. Divisez chaque dimension en pixels par cette densité pour obtenir une longueur en pouces, puis changez d’unité.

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

> [!INDICATION]
> Dans la fenêtre Photoshop, identifiez les composantes du mode couleur et la profondeur d’une composante. Déduisez-en le nombre de bits pour décrire la couleur d’un pixel.

#### Solution

Le mode est **RVB (RGB) à 8 bits par composante**, avec 256 codes possibles par primaire. Les trois composantes de couleur occupent **24 bits par pixel**, hors information de transparence.

### Q6.4

> [!INDICATION]
> Lisez d’abord la forme des pixels. Comparez le rapport largeur sur hauteur à la charte, puis vérifiez la quantification sur chacune des primaires.

#### Solution

Les pixels sont carrés et le rapport des dimensions vaut

$$
\frac{1\,920}{1\,080}=\frac{16}{9}.
$$

**Le format 16/9 et les 8 bits par primaire** sont conformes à la charte.

### Q6.5

> [!INDICATION]
> Relevez les valeurs du groupe T, S, L et leurs unités. Pour identifier le fond, repérez la composante RVB dominante et lisez la teinte.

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

> [!PIEGE]
> L’interface montre un autre champ L dans le groupe Lab. Le champ demandé se lit dans le groupe TSL. Avec ce sélecteur de type HSV, la luminosité de 100 % indique que le canal maximal est au code 255.

### Q6.6

> [!INDICATION]
> Placez le fond et le blanc, puis prolongez le trait vers le bord du triangle TVHD déjà tracé.

> [!INDICATION]
> Pour calculer un rapport de longueurs sur cette droite, vous pouvez prendre les différences d’ordonnées sur l’axe vertical.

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

> [!METHODE]
> Le bord du gamut est orienté par les primaires BT.709. Vers le vert, la lecture approchée obtenue en mesurant jusqu’au sommet vert donne aussi environ 80 %. L’intersection avec le côté bleu–vert tient compte du léger écart d’alignement des coordonnées fournies.

### Q6.7

> [!INDICATION]
> Comparez au cahier des charges la valeur de l’interface et l’ordre de grandeur de la pureté mesurée sur le diagramme.

#### Solution

**La saturation respecte la charte**. Le sélecteur Photoshop affiche 80 %, et le tracé par rapport au bord du gamut TVHD fournit une pureté d’environ 80 %.

### Q6.8

> [!INDICATION]
> Isolez le paramètre qui est modifié dans le sélecteur. Dans le modèle proportionnel, demandez-vous comment un facteur appliqué à toutes les contributions intervient dans les rapports de chromaticité.

#### Solution

La teinte et la saturation indiquées restent identiques. Dans le modèle de l’exercice, on assimile la baisse de luminosité à un facteur commun de 0,8 sur les contributions lumineuses, donc aussi sur les trois composantes tristimulus. Dans les coordonnées normalisées,

$$
x_2=\frac{0{,}8X_1}{0{,}8(X_1+Y_1+Z_1)}.
$$

$$
y_2=\frac{0{,}8Y_1}{0{,}8(X_1+Y_1+Z_1)}.
$$

**$V_{T2}$ coïncide donc avec $V_{T1}$, vers $(0{,}30\,;\,0{,}54)$, et $P_2=P_1\simeq80\,\%$.** Le fond est plus sombre et la teinte reste verte.

> [!PIEGE]
> Le raisonnement sur les coordonnées $(x,y)$ suppose une variation proportionnelle des contributions lumineuses. Une multiplication des seuls codes RVB suivie d’un transfert non linéaire peut modifier légèrement leurs proportions en lumière. Pour prédire cet effet, il faudrait spécifier la conversion complète des codes vers l’écran.

## Bilan

- **Suivre un signal d’un appareil à l’autre.** Aux Q1.3 à Q1.5 de technologie, confrontez le besoin en alimentation et le signal de sortie aux entrées utilisables. Aux Q3.9 à Q3.14, identifiez séparément la référence de synchronisation, les ressources de transition et celles d’incrustation.
- **Garder une chaîne de calcul cohérente.** Faites le calcul du débit net en pixels actifs, ajoutez les flux enregistrés une fois comprimés, puis utilisez le débit cumulé pour les cartes, le transfert et le stockage. Les Q1.13 à Q1.15 et Q2.7 à Q2.10 de technologie se transposent directement à d’autres formats vidéo. Revoyez la distinction bit et octet, trame et image, débit d’une interface et débit de bout en bout.
- **Poser la géométrie avant l’application numérique.** Pour le zoom, construisez un triangle avec la demi-largeur du capteur. Pour les projecteurs, repérez la normale au visage et utilisez la distance réelle de la source. Les Q1.5 et Q2.4 de physique en sont deux applications.
- **Tracer sur le même diagramme les points qui seront comparés.** Les Q3.3 à Q3.5 puis Q6.6 de physique font utiliser successivement le mélange additif, la droite issue du blanc et le contour du gamut. Revoyez le lien entre tristimulus, chromaticité et pureté, ainsi que le rôle du profil couleur dans une conversion depuis des codes RVB.
- **Exploiter des rapports.** Le niveau acoustique change de façon logarithmique avec la distance et le débit HF change avec les bits par symbole et la garde. Aux Q4.2 et Q5.2 de physique, partez d’une situation de référence et appliquez le rapport correspondant avant de conclure sur le seuil imposé.
