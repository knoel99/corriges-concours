# BTS Audiovisuel — e3 bts mav metiers du montage et de la postproduction — montage 2017 sujet 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commits/master/2017/bts/bts_audiovisuel_e3-bts-mav-metiers-du-montage-et-de-la-postproduction-montage-2017-sujet_2017/guide.md) |

## Présentation du sujet

Comment passer d’une prise de vues en reportage à un sujet prêt à diffuser, puis filmer la présentatrice devant un mur d’images sans rupture de couleur ni de luminosité ? Le dossier fait suivre ces deux étapes de la fabrication d’un journal télévisé en **1080/50i**, avec l’**AVC-Intra 100** comme format de travail.

L’épreuve U3 dure **6 h**, coefficient 3. La calculatrice est autorisée. Le sujet demande deux copies séparées, avec trois heures pour chacune, et le document réponse 1 à joindre. La numérotation Q1 à Q63 est continue. Le numéro placé sous chaque titre reprend celui de la copie concernée.

| Copie | Étapes proposées | Temps indicatif |
|---|---|---:|
| Technologie | Caméscopes et cartes P2, Q1 à Q13 | 60 min |
| Technologie | Débits, stockage, protection et VLAN, Q14 à Q26 | 70 min |
| Technologie | Station HP, qualification Avid et relecture, Q27 à Q35 | 50 min |
| Physique | Blancs de référence et luminance, Q36 à Q42 | 50 min |
| Physique | Puissances et zoom, Q43 à Q48 | 40 min |
| Physique | Télécommande DMX, Q49 à Q56 | 40 min |
| Physique | Écoute 5.1, vérification des calculs et du document réponse, Q57 à Q63 | 50 min |

La difficulté tient surtout au changement de référence entre deux questions. Par exemple, la carte et le serveur expriment leurs débits dans des unités différentes. En physique, le niveau d’une enceinte change après le réglage de sensibilité. Les lectures directes de fiches en Q5, Q14, Q27, Q43 et Q59 permettent de reprendre le fil même après un calcul difficile.

Pour travailler une question, relever d’abord l’unité et la condition de mesure dans l’énoncé ou l’annexe. En cas de blocage, essayer une première indication avant de consulter la solution.

## Première partie — Technologie des équipements et supports

Le sujet suit un reportage depuis le caméscope jusqu’au poste de montage. Les annexes 1 à 5 concernent les prises de vues, les annexes 6 à 11 le stockage partagé et le réseau, les annexes 12 à 16 la station de montage.

## 1. Étude des équipements de reportage

On cherche à rapporter des images exploitables malgré les variations de lumière, puis à remettre rapidement les rushs à la rédaction. Les deux contraintes interviennent dans le choix du matériel.

## 1.1. Étude des caractéristiques des caméscopes

**Rappel de cours.** L’exposition règle la quantité de lumière reçue. La balance des blancs ajuste les contributions des trois voies pour qu’une surface neutre reste neutre sous l’éclairage de la scène. Pour comparer deux caméscopes, il faut aussi relever les conditions dans lesquelles le constructeur a fait ses mesures.

### Q1

**1.1.1. Filtres optiques et balance des blancs**

> [!INDICATION]
> Comparer les rubriques « ND Filter », « CC Filter » et « Color Temperature Settings ». Quelles valeurs traduisent une transmission et lesquelles décrivent la couleur de la lumière ?

#### Solution

Les deux caméscopes ont un barillet de **filtres neutres ND** à quatre positions. La première est claire et les trois autres transmettent 1/4, 1/16 ou 1/64 du flux incident.

- **AJ-PX5000G** (annexe 1). Un second barillet de filtres de conversion de couleur CC propose 3 200, 4 300, 5 600 et 6 300 K. Il permet une précorrection optique avant l’équilibrage des voies.
- **AG-HPX610** (annexe 2). La fiche indique une correction électronique de la balance des blancs, sans filtre CC répertorié. Elle propose le suivi automatique ATW, son verrouillage, les mémoires A et B, les préréglages à 3 200 et 5 600 K et le réglage variable de 2 400 à 9 900 K.

À l’extérieur, passer de la position claire à 1/4 divise le flux par quatre, soit deux diaphragmes. Ce réglage permet de garder une ouverture choisie pour la profondeur de champ. Si le cadreur entre ensuite dans une pièce éclairée au tungstène, il doit également adapter la balance des blancs.

> [!PIEGE]
> Un réglage exprimé en kelvins dans un menu ne prouve pas la présence d’un filtre optique. Chercher la ligne consacrée au filtre pour faire cette distinction.

### Q2

**1.1.2. Capteurs et définition**

> [!INDICATION]
> Lire « Pickup Device » sur les deux fiches. Distinguer la dimension optique, le nombre de capteurs et leur définition.

> [!INDICATION]
> À partir de la définition de l’image HD, combien de positions différentes faut-il échantillonner pour chaque composante de couleur ?

#### Solution

L’AJ-PX5000G utilise **trois capteurs MOS de type 2/3 de pouce, de 2,2 millions de pixels chacun**. L’AG-HPX610 utilise **un seul MOS de type 2/3 de pouce**. Sa fiche ne précise pas le nombre de pixels du capteur.

La définition active d’une image HD complète exige, par plan de couleur,

$$N_{\mathrm{HD}}=N_H N_V$$

$$N_{\mathrm{HD}}=1\,920\times1\,080$$

$$\boxed{N_{\mathrm{HD}}=2\,073\,600\ \text{pixels}}$$

L’effectif annoncé pour chaque MOS de l’AJ dépasse ce nombre. **Il est suffisant pour le 1080/50i** au regard du critère demandé.

Les trois MOS de l’AJ voient le même cadre dans trois bandes de couleur. Additionner leurs effectifs compterait trois fois chaque position.

> [!PIEGE]
> Une caméra peut délivrer un format HD après traitement du signal. La seule liste des formats de sortie ne permet donc pas de reconstituer l’effectif des photosites de l’AG.

### Q3

**1.1.3. Sensibilité en 1080/50i**

> [!INDICATION]
> Rechercher la bonne cadence dans « Sensitivity » et lire le renvoi associé à cette ligne.

> [!INDICATION]
> Pour une même scène, quel appareil peut donner le même niveau vidéo avec le moins de lumière traversant l’objectif ?

#### Solution

Les mesures se rapportent à 2 000 lx, 3 200 K et une cible de réflectance 89,9 %.

| Caméscope | Mode indiqué | Diaphragme |
|---|---|---|
| AJ-PX5000G | NORMAL | F10 |
| AJ-PX5000G | HIGH SENS | F13 |
| AG-HPX610 | LOW LIGHT, renvoi 3 de l’annexe 2 | F13 |

À éclairement et niveau vidéo identiques, l’appareil qui permet de fermer davantage le diaphragme est le plus sensible. **L’AG en LOW LIGHT est plus sensible que l’AJ en NORMAL** et égale l’AJ en HIGH SENS. L’annexe 2 ne donne aucune mesure en mode NORMAL pour l’AG. **On ne peut donc pas départager les deux appareils dans ce seul mode.**

**Rappel de cours.** À temps de pose et transmission comparables, l’éclairement au capteur varie comme l’inverse du carré du nombre d’ouverture. À F13, le capteur reçoit environ 59 % de la lumière qu’il recevrait à F10. C’est cette différence qui donne son sens à la comparaison.

### Q4

**1.1.4. Rapport signal sur bruit**

> [!INDICATION]
> Repérer « Image S/N » et « Video S/N ». Identifier au numérateur la grandeur que l’on veut conserver.

#### Solution

L’annexe 1 donne **62 dB** pour l’AJ-PX5000G et l’annexe 2 **59 dB** pour l’AG-HPX610, les deux valeurs étant relevées en mode standard. Le rapport le plus élevé correspond au bruit le plus faible à signal égal. **L’AJ a l’avantage de 3 dB sur les valeurs publiées.**

Pour des amplitudes efficaces, le rapport en décibels vaut $20\log_{10}(S/B)$. À signal utile égal, les 3 dB d’écart correspondent à un rapport d’amplitudes de bruit d’environ $10^{3/20}$, soit 1,41. Le gain de sensibilité d’un mode de prise de vues peut s’accompagner de davantage de bruit.

### Q5

**1.1.5. Compatibilité avec la production**

> [!INDICATION]
> Vérifier séparément le mode de balayage et le codec. Faire le rapprochement avec la colonne du tableau des cartes P2 consacrée à cette cadence.

#### Solution

Pour chacun des deux modèles, les annexes 1 et 2 indiquent le **1080/50i** parmi les signaux enregistrables et l’**AVC-Intra 100** dans la liste des codecs. L’annexe 5 confirme l’association du codec au 50i sur P2. **Les deux caméscopes enregistrent directement au format de la chaîne.**

Dans 1080/50i, le nombre 50 désigne les trames entrelacées par seconde. Il y a donc 25 images complètes par seconde. Le 1080/50p enregistre deux fois plus d’images complètes et occupe une autre colonne de l’annexe 5.

### Q6

**1.1.6. Fonction Pre Rec**

> [!INDICATION]
> Dans l’annexe 5, suivre ce qui se passe en attente puis au moment de l’appui sur la touche d’enregistrement.

#### Solution

En attente, le caméscope garde en mémoire tampon circulaire les dernières secondes **d’image et de son**. La durée dépend du modèle et du mode (annexe 5). Au déclenchement, il inscrit sur la carte la séquence mémorisée puis la suite de la prise. **Le début d’une action imprévue ou les premiers mots d’une déclaration sont ainsi conservés** malgré le délai de réaction du cadreur.

Si l’action commence avant la fenêtre encore mémorisée, sa partie la plus ancienne est déjà écrasée. Le déclenchement ne permet de remonter que dans cette fenêtre.

### Q7

**1.1.7. Choix en reportage**

> [!INDICATION]
> Départager les appareils sur les critères qui changent réellement la prise de vues. Quel compromis implique un tournage long à l’épaule ?

#### Solution

**Je retiens l’AJ-PX5000G pour les reportages soumis à de forts changements d’éclairage.** Ses filtres CC et ND permettent d’adapter la couleur et l’exposition, son mode haute sensibilité atteint F13 et ses trois MOS assurent la définition requise. Il présente aussi le meilleur rapport signal sur bruit annoncé.

Pour un long tournage à l’épaule, l’AG-HPX610 a pour atouts le suivi ATW et un boîtier nu plus léger (2,8 kg contre 3,4 kg). La consommation annoncée est aussi plus basse (18 W contre 29 W pour l’AJ dans les conditions de sa fiche). **L’AG convient particulièrement au reportage mobile** tout en conservant le format commun.

> [!METHODE]
> Dans un choix argumenté, associer chaque caractéristique à une conséquence observable sur le terrain. Une liste de valeurs seule ne définit aucune priorité.

## 1.2. Étude des caractéristiques des supports d’enregistrement

**Rappel de cours.** Un débit mesure un volume par unité de temps. Un octet contient huit bits. Les tableaux emploient des préfixes décimaux, avec un million de bits par mégabit et un milliard d’octets par gigaoctet. Une carte doit à la fois accepter l’écriture du format et permettre une relecture suffisamment rapide.

### Q8

**1.2.1. Débit audio et débit total**

> [!INDICATION]
> Sur la ligne du codec de production, rechercher la meilleure quantification disponible pour le nombre de pistes imposé.

> [!INDICATION]
> Compter les bits d’un échantillon simultané de toutes les pistes, puis les échantillons transmis en une seconde.

#### Solution

La ligne AVC-Intra 100 de l’annexe 3 permet de retenir **quatre canaux PCM à 48 kHz, codés sur 24 bits par échantillon**. Avec $c$ canaux, une fréquence $f_e$ et une quantification sur $b$ bits, le débit audio vaut

$$D_a=c f_e b$$

$$D_a=4\times48\,000\times24\ \mathrm{bit/s}$$

$$\boxed{D_a=4{,}608\ \mathrm{Mbit/s}}$$

On ajoute les 100 Mbit/s nominaux de vidéo.

$$D_{\mathrm{total}}=D_v+D_a$$

$$\boxed{D_{\mathrm{total}}=104{,}608\ \mathrm{Mbit/s}}$$

Ce débit net exclut les données d’encapsulation.

Le groupe des quatre canaux représente 96 bits à chaque instant d’échantillonnage. Le calcul fournit bien des bits par seconde. En divisant ensuite par huit, on trouve 0,576 Mo/s de son et 12,5 Mo/s d’image, soit 13,076 Mo/s de contenu utile.

> [!PIEGE]
> Les 10 bits indiqués dans la colonne « Quantizing » de l’annexe 3 concernent l’image. La profondeur audio se lit dans la colonne « Recording Audio Signal ».

### Q9

**1.2.2. Support commun**

> [!INDICATION]
> Croiser les lignes « Recording Media » des annexes 1 et 2 avec les coches de l’annexe 5. Vérifier aussi les restrictions de l’adaptateur.

#### Solution

L’AJ-PX5000G accepte les cartes P2 et microP2. L’AG-HPX610 indique la carte P2. Le support commun est donc **la carte P2 au format standard**. L’annexe 5 valide les séries **R, A, E et F** pour l’AVC-Intra 100 en 50i. On peut notamment retenir la **P2 série F**.

L’AG-HPX610 ne figure pas dans la liste des appareils compatibles avec l’adaptateur microP2 AJ-P2AD1G de l’annexe 5.

### Q10

**1.2.3. Vitesse d’ingestion**

> [!INDICATION]
> Écarter les supports qui ne sont pas communs aux deux appareils. Comparer ensuite deux débits exprimés dans la même unité.

#### Solution

L’annexe 5 donne les débits maximaux de lecture suivants.

| Série P2 | R | A | E | F |
|---|---:|---:|---:|---:|
| Lecture (Mbit/s) | 640 | 800 | 1 200 | 1 200 |

Pour un transfert de tous les rushs avec les quatre canaux audio,

$$n=\frac{D_{\mathrm{lecture}}}{D_{\mathrm{total}}}$$

$$n=\frac{1\,200}{104{,}608}$$

Les séries **E et F** permettent théoriquement **11,47 fois le temps réel**. Si l’on rapporte la lecture à la seule vidéo à 100 Mbit/s, le facteur est **12**.

Le temps minimal de copie d’une minute est d’environ $60/11{,}47$, soit 5,23 s. Ce chiffre suppose que le lecteur, la liaison et le stockage de destination suivent le débit maximal de la carte.

> [!PIEGE]
> Le débit de 2 Gbit/s appartient à la microP2 en lecture directe. L’utiliser ici reviendrait à changer le support retenu à la question précédente.

### Q11

**1.2.4. Volume de 64 minutes de rushs**

> [!INDICATION]
> Convertir les minutes en secondes, puis vérifier si le débit choisi est exprimé en bits ou en octets par seconde.

> [!INDICATION]
> Comparer le contenu utile calculé à ce que représente la durée approximative de la fiche pour une carte entière.

#### Solution

Les 64 minutes représentent 3 840 s. Pour la vidéo AVC-Intra 100 et les quatre voies PCM, 48 kHz, 24 bits, le volume en octets vaut

$$V=\frac{(D_v+D_a)t}{8}$$

$$V=\frac{104\,608\,000\times3\,840}{8}\ \mathrm{o}$$

$$\boxed{V=50\,211\,840\,000\ \mathrm{o}}$$

Les **50,21 Go utiles** tiennent sur 64 Go. L’annexe 3 annonce environ 64 min par carte de 64 Go. Le calcul net donne donc un volume inférieur à la capacité nominale associée à cette durée. Les 100 Mbit/s sont un débit vidéo nominal. L’encapsulation des pistes, les métadonnées et l’espace réservé au système de fichiers réduisent la durée disponible par rapport au calcul sur les seuls échantillons utiles. La fiche signale aussi l’effet du découpage en clips. Ces indications ne permettent pas de chiffrer séparément les causes de l’écart.

On peut vérifier le résultat séparément. L’image occupe 48 000 000 000 octets et le son 2 211 840 000 octets. Si l’on supposait que les 64 Go étaient tous écrits en 64 min, le débit moyen correspondant serait d’environ 133,3 Mbit/s. Cette estimation reste tributaire de l’arrondi du constructeur.

> [!PIEGE]
> L’écart de 13,79 Go avec la capacité inscrite sur la carte ne mesure pas directement le poids des métadonnées. L’annexe ne donne ni le volume réellement écrit ni le détail des données supplémentaires.

### Q12

**1.2.5. Proxys et compression**

> [!INDICATION]
> Repérer la colonne réservée au débit vidéo dans l’annexe 4. Pour la référence non comprimée, compter les échantillons d’un groupe de deux pixels actifs.

> [!INDICATION]
> Revenir au nombre d’images complètes par seconde et utiliser exactement le même débit de référence pour les deux modes.

#### Solution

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

**Rappel de cours.** En 4:2:2, une paire horizontale se décrit par deux valeurs de $Y$, une de $C_B$ et une de $C_R$. Le gain global du proxy comprend aussi la réduction spatiale. Ainsi, 960 × 540 représente le quart des pixels de l’image HD.

L’annexe 3 donne aussi des fréquences d’échantillonnage pour la ligne complète. Le calcul suivant inclut les intervalles de suppression.

$$D_{\mathrm{complet}}=(74{,}25+2\times37{,}125)\times10\ \mathrm{Mbit/s}$$

$$D_{\mathrm{complet}}=1\,485\ \mathrm{Mbit/s}$$

Cette autre référence conduirait à des facteurs de 424,3 et 14,85. La question précise « débit net HD », d’où le choix des seuls pixels actifs.

> [!METHODE]
> Quand on annonce un taux de compression, préciser le sens du quotient. Un facteur de compression est supérieur à un, la fraction de débit conservée est son inverse et l’économie est le complément à 100 %.

### Q13

**1.2.6. Pertinence du couple AVC-Intra 100 et P2**

> [!INDICATION]
> Suivre le trajet d’une interview depuis le lieu du tournage jusqu’à la première coupe. Chercher un avantage propre au codec et un autre propre au support.

#### Solution

**L’AVC-Intra 100 sur P2 associe qualité d’image et rapidité de montage.** Le 4:2:2 sur 10 bits garde une bonne précision pour les raccords de couleur. La compression intra-image rend chaque image décodable indépendamment, ce qui facilite la recherche d’un point de coupe. Le stockage requis pour l’image est divisé par plus de dix par rapport à la HD active non comprimée.

Les cartes résistent aux chocs et aux vibrations. L’accès direct aux fichiers et la lecture accélérée raccourcissent le délai avant montage. Les rushs sont déjà dans le format commun aux postes Avid, ce qui évite un transcodage systématique au retour de reportage.

## 2. Analyse du workflow

Les stations lisent simultanément les mêmes ressources de stockage. Il faut vérifier la bande passante disponible à un instant donné, la durée de programme conservée et la possibilité de raccorder chaque équipement aux deux réseaux.

## 2.1. Analyse du serveur SAN ISIS 7500

**Rappel de cours.** Le débit d’un serveur s’exprime ici en Mo/s et sa capacité en To. Pour des lectures simultanées, on additionne les débits. Pour une conservation sur plusieurs heures, on cumule les volumes. La protection des données réduit la capacité utilisable.

### Q14

**2.1.1. Débit d’un flux**

> [!INDICATION]
> Dans le tableau de l’annexe 6, sélectionner le bon groupe de cadences puis la colonne correspondant à une seule lecture. Vérifier le sens du B majuscule.

#### Solution

Dans l’annexe 6, à l’intersection de la ligne AVC-Intra 100 en 1080i 50 et de la colonne « 1 », on lit **14 Mo/s par flux**, soit **112 Mbit/s**. Cette estimation Avid inclut une provision pour l’audio.

La note du tableau prévoit jusqu’à huit pistes sur 16 bits à 48 kHz. Le chiffre d’Avid sert au dimensionnement des lectures. Les 104,608 Mbit/s calculés pour les quatre pistes sur 24 bits décrivent le contenu net du reportage. On conserve pour le serveur la valeur issue de ses propres essais.

### Q15

**2.1.2. Lecture simultanée des vingt postes**

> [!INDICATION]
> Compter d’abord les lectures de chaque famille de stations. Les colonnes de l’annexe 6 permettent un second calcul par client.

#### Solution

Les douze postes Media Composer lisent quatre flux chacun et les huit News Cutter deux chacun.

$$N_f=12\times4+8\times2$$

$$N_f=64$$

Le débit demandé au SAN est donc

$$D_{\mathrm{SAN}}=N_f D_{\mathrm{flux}}$$

$$D_{\mathrm{SAN}}=64\times14\ \mathrm{Mo/s}$$

$$\boxed{D_{\mathrm{SAN}}=896\ \mathrm{Mo/s}}$$

Les postes Media Composer mobilisent 672 Mo/s et les News Cutter 224 Mo/s. L’ensemble représente **7,168 Gbit/s**.

L’annexe 6 donne directement 56 Mo/s pour quatre flux et 28 Mo/s pour deux flux. En multipliant ces deux valeurs par les nombres de stations correspondants, on retrouve le total. L’astérisque des quatre flux renvoie aux exigences minimales de plateforme et de mémoire.

> [!PIEGE]
> La colonne « 4-way » décrit un montage multicaméra. Le sujet demande quatre lectures ordinaires par client Media Composer.

### Q16

**2.1.3. Nombre de châssis imposé par le débit**

> [!INDICATION]
> Dans la rubrique « Performance », distinguer le débit d’un Engine de celui de l’ensemble maximal. Choisir un nombre entier qui couvre toute la demande.

#### Solution

Un Engine fournit **400 Mo/s** d’après l’annexe 7. En supposant les lectures réparties entre les châssis,

$$n_{\min}=\left\lceil\frac{D_{\mathrm{SAN}}}{D_{\mathrm{Engine}}}\right\rceil$$

$$n_{\min}=\left\lceil\frac{896}{400}\right\rceil$$

$$\boxed{n_{\min}=3}$$

Deux châssis ne fournissent que 800 Mo/s. **Trois châssis** fournissent 1 200 Mo/s et couvrent les lectures demandées.

Les huit châssis installés représentent ensemble 3 200 Mo/s théoriques. Les lectures étudiées n’occupent que 28 % de ce débit, ce qui laisse une marge pour les autres accès.

### Q17

**2.1.4. Protection des espaces de travail**

> [!INDICATION]
> Repérer, pour chaque colonne du tableau de l’annexe 8, la première ligne où les données ne sont plus garanties. Relier cette limite à ce qu’il faut stocker en plus.

#### Solution

L’annexe 8 décrit deux protections.

| Protection | Principe et avantage | Contrepartie |
|---|---|---|
| **Miroir** (*Mirrored*) | Deux copies sur des éléments distincts. Une panne est tolérée et la copie restante est directement lisible. | La moitié de la capacité brute sert à la copie. Deux pannes peuvent détruire les deux copies d’un bloc. |
| **RAID 6** | Les données sont réparties avec deux parités indépendantes. Deux pannes dans le groupe sont tolérées. | Les parités occupent de l’espace et leur calcul alourdit les écritures et la reconstruction. Une troisième panne dépasse la protection. |

Le mode *Un-protected* ne comporte aucune redondance. La défaillance d’un seul élément peut alors faire perdre l’espace de travail.

Dans un groupe RAID 6 classique de $m$ éléments identiques, la double parité occupe l’équivalent de deux éléments. Pour un groupe de plus de quatre éléments, la fraction utile dépasse donc la moitié. Le miroir simplifie en revanche la lecture d’une copie après une panne.

> [!PIEGE]
> La redondance assure la continuité après certaines pannes matérielles. Un effacement logique peut affecter toutes les copies. Il faut une sauvegarde distincte pour récupérer une version antérieure.

### Q18

**2.1.5. Capacités brutes extrêmes**

> [!INDICATION]
> Rassembler trois informations dispersées dans les annexes 7 et 9. Combien de châssis, combien de lames par châssis et combien d’octets par lame ?

#### Solution

L’annexe 7 annonce **32 To à environ 3 Po**. Un Engine comporte 16 lames ISB et le système peut réunir 24 Engines, soit jusqu’à 384 lames. L’annexe 9 propose 2, 4 ou 8 To **par lame**.

$$C_{\mathrm{brute}}=n_{\text{châssis}}\,n_{\text{lames/châssis}}\,C_{\mathrm{lame}}$$

Au minimum, un châssis reçoit les lames de plus faible capacité.

$$C_{\min}=1\times16\times2\ \mathrm{To}$$

$$\boxed{C_{\min}=32\ \mathrm{To}}$$

Au maximum, les 24 châssis reçoivent les lames de 8 To.

$$C_{\max}=24\times16\times8\ \mathrm{To}$$

$$\boxed{C_{\max}=3\,072\ \mathrm{To}}$$

Ce maximum représente 3,072 Po décimaux, arrondis à 3 Po sur la fiche.

La valeur de 9,6 Go/s pour la plus grande configuration donne un contrôle indépendant du nombre de châssis. En divisant 9 600 Mo/s par 400 Mo/s, on retrouve 24. La photographie de l’ISB montre deux disques, mais la capacité affichée concerne déjà l’ensemble de la lame.

### Q19

**2.1.6. Capacité de l’installation en miroir**

> [!INDICATION]
> Revenir à la configuration installée. Combien de fois un même octet utile occupe-t-il de l’espace dans un miroir ?

#### Solution

Les huit châssis comportent chacun 16 lames i2000 de 2 To.

$$C_{\mathrm{brute}}=8\times16\times2\ \mathrm{To}$$

Sur les **256 To bruts**, chaque bloc est écrit deux fois.

$$C_{\mathrm{utile}}=\frac{C_{\mathrm{brute}}}{2}$$

$$\boxed{C_{\mathrm{utile}}=128\ \mathrm{To}}$$

Il s’agit de la capacité utile théorique avant les éventuelles réserves du système de fichiers.

### Q20

**2.1.7. Durée de conservation**

> [!INDICATION]
> Chercher si le constructeur a déjà converti le débit en occupation horaire. Utiliser la capacité après protection.

#### Solution

La colonne « GB/Hr » de l’annexe 6 donne **50 Go par heure** en AVC-Intra 100, 1080i 50. La capacité disponible est de 128 000 Go.

$$T_{\max}=\frac{C_{\mathrm{utile}}}{V_{\mathrm{horaire}}}$$

$$T_{\max}=\frac{128\,000}{50}\ \mathrm{h}$$

$$\boxed{T_{\max}=2\,560\ \mathrm{h}}$$

Il suffit de 75 To utiles pour 1 500 h. **L’objectif est atteint**, avec une marge théorique de 1 060 h d’après ce tableau.

On peut refaire l’estimation à partir de 14 Mo/s. Une heure occupe alors $14\times3\,600$ Mo, soit 50,4 Go, et les 128 To offrent environ 2 540 h. L’écart entre les deux durées vient de l’arrondi des données du tableau. Les deux estimations donnent la même décision.

> [!METHODE]
> Les 64 lectures simultanées servent à vérifier la bande passante. La durée demandée mesure le stock total de programmes. Lire un clip depuis plusieurs postes ne crée pas une copie du clip par poste.

## 2.2. Étude du réseau de postproduction

**Rappel de cours.** Un VLAN délimite les échanges Ethernet de niveau 2. Le plan d’adressage IPv4 organise ici un sous-réseau distinct sur chaque VLAN. Dans un sous-réseau ordinaire, deux adresses sont réservées, celle du réseau et celle de diffusion.

### Q21

**2.2.1. Rôle d’un VLAN**

> [!INDICATION]
> Suivre une trame de diffusion envoyée par un poste sur un seul des deux réseaux. Quels autres ports doivent la recevoir ?

#### Solution

Un **VLAN** est un réseau local virtuel qui regroupe logiquement des ports, éventuellement sur plusieurs commutateurs, en un domaine de diffusion Ethernet. Une trame de diffusion du VLAN 10 reste dans ce VLAN. **Le trafic de diffusion est ainsi isolé** de celui du VLAN 20, ce qui sépare les deux chemins d’accès au SAN.

Une station peut accéder à chaque VLAN par une interface distincte. Le passage de trafic IP entre les deux VLAN relève du routage.

### Q22

**2.2.2. Masque, nombre d’hôtes et adresses réseau des ISS-2**

> [!INDICATION]
> Lire les deux champs « Subnet Mask ». Écrire le dernier octet en binaire pour compter les positions laissées aux hôtes.

> [!INDICATION]
> Appliquer le masque à chacune des adresses de début de bloc. Ne pas confondre un bloc attribué au matériel et le sous-réseau qui le contient.

#### Solution

L’annexe 10 donne le même masque des deux côtés, **255.255.255.192**, soit **/26**. Le dernier octet du masque est $11000000_2$. Il reste six bits d’hôte.

$$N_{\text{hôtes}}=2^{32-26}-2$$

$$\boxed{N_{\text{hôtes}}=62\ \text{par VLAN}}$$

L’opération ET bit à bit entre 131 et 192 donne 128. On conserve les trois premiers octets de chaque adresse.

| VLAN | Début du bloc affiché | Adresse réseau | Diffusion |
|---|---|---|---|
| 10, gauche | 10.105.36.131 | **10.105.36.128/26** | 10.105.36.191 |
| 20, droit | 10.105.37.131 | **10.105.37.128/26** | 10.105.37.191 |

Les 62 adresses utilisables incluent celle de la passerelle éventuelle.

On peut poser l’opération sur le dernier octet.

```text
Adresse .131     10000011
Masque  .192     11000000
ET logique       10000000     soit .128
```

Les blocs de cette taille commencent à 0, 64, 128 ou 192. Ici les hôtes vont de .129 à .190. La fenêtre de configuration n’affecte que les adresses .131 à .181, soit 51 adresses dans ce bloc.

> [!PIEGE]
> La première adresse attribuée à un équipement n’est généralement pas l’adresse réseau. Les bits d’hôte de cette dernière sont tous à zéro.

### Q23

**2.2.3. Passerelle par défaut**

> [!INDICATION]
> Comparer les réseaux des destinations indiquées sous « Network » à ceux que l’on vient de calculer. Quelle destination obligerait le commutateur à sortir de son réseau IP ?

#### Solution

**La passerelle est nécessaire dans l’exemple de l’annexe 10 pour atteindre les serveurs de temps extérieurs aux deux sous-réseaux**, en l’absence de route spécifique. La synchronisation NTP est cochée et vise 10.101.5.41 et 10.101.5.26. Les passerelles indiquées sont **10.105.36.129 à gauche** et **10.105.37.129 à droite**.

Des échanges entre hôtes d’un même sous-réseau se font directement. Pour un SAN limité à ces échanges locaux, la passerelle serait facultative.

Lorsqu’il synchronise sa propre horloge, le commutateur devient lui-même un hôte IP. Sa passerelle appartient au réseau local, même si le serveur NTP se trouve sur un réseau distant.

### Q24

**2.2.4. Adresses nécessaires à un châssis**

> [!INDICATION]
> Dans chaque case de l’annexe 11, ne conserver que le côté étudié. Lire aussi la dernière ligne, en dessous des ISB.

#### Solution

Dans l’annexe 11, les lames ISB 0 à ISB 15 utilisent de chaque côté les adresses dont le dernier octet va de 10 à 25. Le commutateur correspondant emploie .26. Il faut donc **16 adresses de lames et une de commutateur, soit 17 adresses par VLAN et par châssis**.

Par exemple, le premier châssis occupe à gauche les adresses de 192.168.10.10 à 192.168.10.26 incluses. À droite, le troisième octet devient 20.

### Q25

**2.2.5. Besoin total par VLAN**

> [!INDICATION]
> Faire un décompte sur un seul côté du SAN. Séparer les châssis, les postes et les serveurs puis ajouter la réserve demandée.

#### Solution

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

Chaque station peut occuper à la fois une adresse à gauche et une adresse à droite. Diviser l’effectif par deux supposerait que les deux groupes sont exclusifs.

> [!METHODE]
> Traiter les adresses réservées pour l’extension comme de futurs hôtes. Les adresses réseau et diffusion sont décomptées séparément lors du choix du masque.

### Q26

**2.2.6. Masque le plus restrictif et plan d’adressage**

> [!INDICATION]
> Essayer successivement des nombres croissants de bits d’hôte. Conserver le plus long préfixe qui laisse assez de places.

> [!INDICATION]
> Dans le troisième octet, repérer la frontière de chaque réseau et vérifier que la totalité de sa plage reste indépendante de l’autre.

#### Solution

Le plus petit nombre $h$ de bits d’hôte doit vérifier

$$2^h-2\geq 307$$

Huit bits donnent 254 adresses utilisables, neuf en donnent 510. On conserve donc 23 bits de réseau. **Le masque est 255.255.254.0 (/23)**. Un plan qui garde les adresses du premier châssis de l’annexe 11 est le suivant.

| VLAN | Réseau | Premier hôte | Dernier hôte | Diffusion |
|---|---|---|---|---|
| 10 | 192.168.10.0/23 | **192.168.10.1** | **192.168.11.254** | 192.168.11.255 |
| 20 | 192.168.20.0/23 | **192.168.20.1** | **192.168.21.254** | 192.168.21.255 |

Les plages sont disjointes et chacune laisse **303 adresses libres** après affectation aux 207 interfaces recensées.

Le troisième octet du masque s’écrit $11111110_2$. Son bit de poids faible appartient à l’hôte. Un réseau peut donc s’étendre sur deux valeurs consécutives du troisième octet, la première étant paire. Par exemple, 192.168.10.255 et 192.168.11.0 sont toutes deux des adresses d’hôte valides dans le premier réseau.

> [!PIEGE]
> Les deux adresses exclues sont celles dont les neuf bits d’hôte valent tous zéro ou tous un. Exclure systématiquement toutes les terminaisons .0 et .255 enlèverait des adresses utilisables.

## 3. Étude des équipements de post-production

La fiche HP décrit les possibilités de la machine. Les tableaux Avid restreignent les choix aux configurations testées. Il faut croiser les deux pour évaluer le poste réellement décrit, jusqu’à la version du logiciel.

## 3.1. Analyser les performances matérielles des stations informatiques

**Rappel de cours.** Un cœur exécute des instructions, le cache réduit les accès à la mémoire principale et la RAM conserve les données en cours d’utilisation. Le débit des liaisons vers le stockage partagé constitue une autre limite, même avec un processeur rapide.

### Q27

**3.1.1. Processeur de la HP Z840**

> [!INDICATION]
> Identifier la référence complète dans la liste HP, y compris le suffixe de génération. Associer chaque unité à la grandeur qu’elle mesure.

#### Solution

La ligne Intel Xeon E5-2630 v3 de l’annexe 12 indique les caractéristiques suivantes **par processeur**.

| Caractéristique | Valeur | Rôle |
|---|---:|---|
| Cœurs physiques | **8** | Exécuter plusieurs tâches ou parties d’un traitement en parallèle. |
| Fréquence de base | **2,4 GHz** | Cadencer le fonctionnement du processeur, ici à 2,4 milliards de cycles par seconde. |
| Cache | **20 Mo** | Garder près des cœurs des instructions et données réutilisées pour limiter les attentes liées à la RAM. |

Une exportation peut répartir certains calculs entre les cœurs. Les traitements qui doivent attendre le résultat du calcul précédent profitent moins de cette répartition. La fréquence seule ne donne donc ni le nombre d’instructions exécutées par seconde ni la durée de l’export.

### Q28

**3.1.2. Qualification du Xeon par Avid**

> [!INDICATION]
> Lire le titre du groupe dans lequel figure le processeur. Que précise-t-il sur le nombre de processeurs installés ?

#### Solution

**La référence E5-2630 v3 à 2,4 GHz est bien qualifiée.** L’annexe 13 la classe sous « Dual Intel 8-Core Xeon Processors ». La configuration validée emploie **deux processeurs de huit cœurs**, soit seize cœurs physiques. Si la station décrite ne contient réellement qu’un processeur, la fiche ne permet pas de certifier cette configuration complète.

Pour cette référence, Avid précise aussi qu’une mémoire prévue pour 2 133 MHz fonctionne à 1 866 MHz du fait du contrôleur mémoire.

### Q29

**3.1.3. Capacité de mémoire vive**

> [!INDICATION]
> Comparer « Standard 32GB AVID memory configuration » à « Maximum Memory ». Relier ce second renseignement au nombre de logements mémoire.

#### Solution

Les **32 Go** installés correspondent à la configuration standard Avid de huit barrettes de 4 Go. Elle vise deux processeurs (annexe 13) ; avec un seul, comme le décrit l’énoncé, elle n’est pas prévue. La fiche HP annonce **jusqu’à 1 To de DDR4 ECC** pour la Z840. Elle indique huit logements mémoire avec un processeur et seize avec deux. Les 32 Go ne constituent donc pas le plafond de la gamme.

Davantage de RAM permet de conserver plus d’images, de tampons et de données d’effets en mémoire et de **réduire les échanges avec le disque** lorsque les applications saturent la mémoire disponible.

Le maximum annoncé pour la plateforme ne garantit ni la même capacité avec un seul processeur ni la qualification Avid de toutes les extensions.

### Q30

**3.1.4. Liaisons certifiées avec l’ISIS 7500**

> [!INDICATION]
> Filtrer les lignes de l’annexe 16 par famille de serveur, puis utiliser l’annexe 14 pour identifier les cartes. Distinguer débit par port et débit cumulé.

#### Solution

Les annexes 14 et 16 permettent les liaisons Ethernet suivantes pour les ISIS 7500/7000 v4.0.

| Client Avid | Débit nominal | Matériel indiqué |
|---|---:|---|
| Single 1Gb | **1 Gbit/s** | Intel PRO 1000 PF pour une liaison Gigabit |
| Dual 1Gb | **2 × 1 Gbit/s**, soit jusqu’à 2 Gbit/s cumulés | Deux interfaces Gigabit |
| Hi-res, un port 10Gb | **10 Gbit/s** | Myricom 10G-PCIE-8B-S |

Le mode Ultra Hi-res à deux ports de 10 Gbit/s est qualifié dans ce tableau pour les ISIS 5500/5000 v4.7. **La fiche ne le valide pas pour l’ISIS 7500.**

Un lien Gigabit représente théoriquement 125 Mo/s avant les surcharges de transmission. Les 56 Mo/s d’un poste lisant quatre flux restent sous ce plafond. La présence de deux liens ne garantit pas qu’un transfert unique bénéficie de leur somme, en particulier si les liens servent à la redondance.

### Q31

**3.1.5. Emplacement de la carte réseau**

> [!INDICATION]
> Chercher dans le plan des emplacements la ligne réservée à l’usage du stockage partagé et lire son numéro en début de ligne.

#### Solution

La ligne « Shared Storage Controllers » de l’annexe 14 affecte les contrôleurs ISIS au **slot 4, PCI Express génération 3, ×16 électrique et mécanique**. On y place par exemple la Myricom 10G-PCIE-8B-S.

La largeur mécanique décrit le connecteur et la largeur électrique le nombre de voies câblées. L’affectation précise du slot est indiquée dans la dernière colonne.

## 3.2. Analyse des fonctionnalités logicielles

**Rappel de cours.** La compatibilité dépend du matériel, de l’édition du système, de son architecture et de la révision de l’application. Les annexes 12, 13 et 15 donnent ces informations pour la configuration étudiée en 2017.

### Q32

**3.2.1. Système d’exploitation**

> [!INDICATION]
> Suivre la demande d’une application qui doit ouvrir un fichier, le charger en mémoire puis l’afficher. Qui répartit les ressources entre les applications ?

#### Solution

Le **système d’exploitation** (OS) gère les ressources matérielles, répartit le temps processeur et la mémoire entre les programmes, organise les fichiers et pilote les périphériques. Il fournit aux applications des services communs et à l’utilisateur une interface pour exploiter la station.

Lorsque Media Composer demande la lecture d’un rush, l’OS sollicite le système de fichiers et les pilotes concernés, puis met les données à disposition du logiciel. L’application de montage peut ainsi se concentrer sur le décodage et les opérations de montage.

### Q33

**3.2.2. Systèmes pris en charge par HP**

> [!INDICATION]
> Se limiter à la rubrique « Operating System » du constructeur de la station. Examiner ce que permet le kit d’installation mentionné en fin de liste.

#### Solution

L’annexe 12 indique **Windows 10 Pro, Windows 10 Home, Windows 7 Professional et Windows 8.1 Pro**, tous en 64 bits. Windows 7 Professional est proposé par rétrogradation depuis Windows 10 Pro. **Red Hat Enterprise Linux**, par exemple en version 7 avec le kit HP pour Linux, constitue un autre choix.

### Q34

**3.2.3. Systèmes communs à HP et à la qualification Avid**

> [!INDICATION]
> Faire l’intersection des listes de systèmes HP et Avid. Examiner la mention de mise à jour obligatoire et les noms précis des éditions.

#### Solution

Le recoupement des annexes 12, 13 et 15 donne **Windows 7 Professional 64 bits avec SP1** et **Windows 8.1 Pro 64 bits**. Avid accepte aussi Windows 8.1 Enterprise 64 bits, édition absente de la liste HP fournie. Windows 10 et Linux ne figurent pas dans la qualification Avid de ce dossier.

### Q35

**3.2.4. Choix pour Media Composer 8.2.0**

> [!INDICATION]
> Vérifier d’abord la ligne « Minimum Rev » de la bonne branche de Media Composer, puis classer les systèmes encore admissibles.

#### Solution

L’annexe 15 donne **8.2.0** comme révision minimale de la branche Media Composer 8.x. Cette condition est satisfaite. Le système le plus récent dans la sélection précédente est **Windows 8.1 Pro 64 bits**.

Windows 10 est plus récent dans le catalogue HP. Il reste hors de la liste de qualification utilisée pour cette version de Media Composer.

## Deuxième partie — Physique

Sur le plateau, la caméra filme des surfaces éclairées et des écrans qui émettent eux-mêmes de la lumière. Après le réglage des écrans, on étudie l’alimentation, le cadrage et la commande des projecteurs. La dernière étude porte sur l’écoute en régie.

## 1. Étude des écrans de diffusion et de l’éclairage du plateau

La couleur du blanc et sa luminance sont deux contraintes distinctes. Un écran peut avoir la bonne teinte tout en apparaissant trop clair ou trop sombre à l’image.

## 1.1. Étude du réglage colorimétrique

**Rappel de cours.** En synthèse additive, chaque primaire apporte une contribution positive à la lumière émise. Les coordonnées $x$ et $y$ décrivent la chromaticité. Multiplier les trois commandes linéaires par un même facteur positif modifie la luminance et conserve la chromaticité, tant qu’aucune commande ne sature.

### Q36

**1.1.1. Signification de D65**

> [!INDICATION]
> Relier la lettre à la famille d’illuminants et le nombre à une caractéristique physique de la lumière blanche.

#### Solution

**D65 est un illuminant normalisé de la CIE représentant la lumière du jour.** La lettre D vient de *daylight*. Le nombre 65 désigne une **température de couleur proximale d’environ 6 500 K**. Il s’agit du blanc de référence du réglage natif de l’écran.

La température de couleur décrit l’aspect chromatique du blanc par rapprochement avec le rayonnement d’un corps noir. Elle n’indique ni la température matérielle de la dalle ni son niveau lumineux.

### Q37

**1.1.2. Commandes pour le blanc à 100 %**

> [!INDICATION]
> Additionner les trois coefficients de luminance. Examiner ensuite la valeur maximale autorisée pour chaque signal.

#### Solution

Le signal de luminance normalisé est

$$E_Y=0{,}2126E_R+0{,}7152E_G+0{,}0722E_B$$

Les coefficients sont strictement positifs et leur somme vaut 1. Les commandes étant limitées à 1, diminuer une seule composante ferait descendre la luminance sous 100 %. Il faut donc

$$\boxed{(E_{R1},E_{G1},E_{B1})=(1,1,1)}$$

La contribution du vert est la plus forte. Ce sont les coefficients qui donnent cette pondération. Les appliquer une deuxième fois aux commandes changerait à la fois la teinte et le niveau du blanc.

### Q38

**1.1.3. Vérification des coordonnées de D65**

> [!INDICATION]
> Remplacer chaque commande par sa valeur en Q37. Calculer une seule fois le dénominateur commun et garder tous ses chiffres.

#### Solution

Avec les trois commandes à l’unité, le dénominateur commun des deux expressions de la page 11 vaut

$$S=0{,}6442+1{,}192+1{,}2033$$

$$S=3{,}0395$$

On obtient alors

$$x=\frac{0{,}4123+0{,}3576+0{,}1805}{S}$$

$$\boxed{x\simeq0{,}3127}$$

$$y=\frac{0{,}2126+0{,}7152+0{,}0722}{S}$$

$$\boxed{y\simeq0{,}3290}$$

Les deux coordonnées sont celles du **blanc D65** à la précision demandée.

Le numérateur de $x$ vaut 0,9504 et celui de $y$ vaut 1. Ce dernier est le signal normalisé de luminance de la question précédente. La division par $S$ explique que l’ordonnée du blanc soit inférieure à 1, même à pleine luminance.

### Q39

**1.1.4. Document réponse 1, placement dans le diagramme CIE xy**

> [!INDICATION]
> Repérer le pas du quadrillage entre deux graduations chiffrées. Utiliser les coordonnées des primaires de la page 10.

> [!INDICATION]
> Pour comparer un blanc à E, prolonger la demi-droite qui part de E et passe par ce blanc jusqu’à la région colorée correspondante.

#### Solution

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

Les deux blancs sont à l’intérieur du triangle RGB. Le point M se place exactement sur l’horizontale 0,400, à mi-chemin entre les verticales 0,400 et 0,450. Pour D65, le décalage horizontal par rapport à E est beaucoup plus visible que le décalage vertical.

### Q40

**1.1.5. Passage de D65 au blanc du plateau**

> [!INDICATION]
> Observer le déplacement de D65 vers M par rapport aux trois sommets. Tenir compte de la butée supérieure des commandes au départ.

#### Solution

M s’éloigne du sommet bleu et se rapproche du côté rouge-vert, avec un déplacement marqué vers le rouge. Il faut **renforcer le rouge relativement au vert et surtout au bleu**. Comme le rouge est déjà au maximum, on **maintient le rouge à 100 %, on diminue le vert et on diminue davantage le bleu**. La lumière obtenue est plus chaude.

Réduire seulement le bleu déplace le mélange vers le côté RG en conservant la proportion de rouge et de vert. Pour aller plus à droite sur le diagramme, il faut aussi augmenter la proportion de rouge dans ce couple. La diminution du vert reste donc moins forte que celle du bleu.

> [!PIEGE]
> Le diagramme indique des proportions de mélange. Pour en déduire le sens de variation des commandes, il faut préciser laquelle est maintenue à son maximum.

## 1.2. Calcul du niveau d’éclairement

**Rappel de cours.** L’éclairement en lux décrit la lumière reçue par une surface. La luminance, en candelas par mètre carré, caractérise la lumière émise ou renvoyée vers la caméra. C’est cette dernière grandeur que les deux questions demandent pour l’écran.

### Q41

**1.2.1. Luminance nominale et constante de l’écran**

> [!INDICATION]
> Reprendre la valeur du signal normalisé à pleine commande. Chercher dans l’annexe 17 la grandeur exprimée par unité de surface.

#### Solution

La ligne « Brightness » de l’annexe 17 donne pour le TH-55LFV70W une luminance nominale **$L_1=700\ \mathrm{cd/m^2}$**. Le modèle de l’écran est

$$L=k_L E_Y$$

Pour le blanc D65 à pleine commande, $E_{Y1}=1$. Le signal étant sans dimension,

$$\boxed{k_L=700\ \mathrm{cd/m^2}}$$

### Q42

**1.2.2. Luminance du blanc corrigé**

> [!INDICATION]
> Calculer d’abord le signal normalisé avec les nouveaux dosages. Passer ensuite à la grandeur photométrique avant de comparer les deux réglages.

#### Solution

Le réglage du plateau fixe les trois commandes à 1, 0,51 et 0,19 dans l’ordre rouge, vert, bleu.

$$E_3=0{,}2126E_{R3}+0{,}7152E_{G3}+0{,}0722E_{B3}$$

$$E_3=0{,}2126+0{,}7152\times0{,}51+0{,}0722\times0{,}19$$

$$\boxed{E_3=0{,}59107}$$

La luminance réelle devient

$$L_3=k_L E_3$$

$$L_3=700\times0{,}59107\ \mathrm{cd/m^2}$$

$$\boxed{L_3\simeq414\ \mathrm{cd/m^2}}$$

Le blanc corrigé ne conserve que **59,1 % de la luminance native**, soit une baisse de **40,9 %**. Pour une exposition identique, la feuille blanche doit présenter à la caméra une luminance voisine de 414 cd/m².

La composante verte pèse à elle seule plus de 70 % dans la formule donnée. La réduire presque de moitié explique l’essentiel de la baisse. On peut contrôler aussi la teinte en reportant les trois commandes dans les fractions de la page 11. On obtient environ $(0{,}4248,0{,}3992)$, voisin de M compte tenu des arrondis.

> [!PIEGE]
> La luminance cible de la feuille ne fixe pas son éclairement en lux à elle seule. Il faudrait connaître ses propriétés de réflexion pour faire cette conversion.

## 2. Étude de l’alimentation électrique du plateau

On considère le fonctionnement simultané de tous les appareils à puissance maximale. La puissance active se lit en watts et la puissance apparente en voltampères. Les distinguer permet de préciser la portée du calcul du nombre de départs.

### Q43

**2.1. Puissances maximales consommées**

> [!INDICATION]
> Dans les trois fiches, séparer la consommation maximale de la consommation moyenne ou nominale. Vérifier l’unité qui accompagne chaque valeur.

#### Solution

Les valeurs unitaires à retenir sont les suivantes.

| Appareil | Source | Puissance active maximale |
|---|---|---:|
| Écran Panasonic TH-55LFV70W | Annexe 17, « Power Consumption » | **330 W** |
| Fresnel ARRI L7-TT | Annexe 19, « Typical Power », valeur maximale | **220 W** |
| ARRI SkyPanel SPC 120, référencé S120-C sur la fiche | Annexe 20, « Power Consumption » | **430 W** |

Les projecteurs tungstène-halogène consomment ensemble **6 000 W** d’après l’énoncé.

Les 168 W de l’écran correspondent à une moyenne. Les 160 W du L7-TT et les 400 W du S120-C sont des valeurs nominales.

### Q44

**2.2. Puissance totale maximale**

> [!INDICATION]
> Reprendre l’inventaire complet de la page 12. Identifier les puissances déjà données pour tout un groupe et inclure la sonorisation.

#### Solution

On multiplie chaque puissance unitaire par l’effectif associé et on ajoute les deux consommations globales, dont les 1 100 W de l’amplificateur Nexo.

$$P_{\mathrm{totale}}=20P_{\text{écran}}+4P_{\mathrm{L7}}+3P_{\mathrm{SPC}}+P_{\text{tungstène}}+P_{\mathrm{ampli}}$$

$$P_{\mathrm{totale}}=(6\,600+880+1\,290+6\,000+1\,100)\ \mathrm{W}$$

$$\boxed{P_{\mathrm{totale}}=15\,870\ \mathrm{W}}$$

La puissance active maximale du plateau est donc de **15,87 kW**.

Le plan de feu de l’annexe 18 confirme les quatre Fresnel F1 à F4 et les trois panneaux P1 à P3. Pour les écrans, l’inventaire du plateau en compte vingt, y compris les trois en façade du bureau visibles page 3. Les douze écrans derrière la présentatrice ne forment qu’un des murs.

### Q45

**2.3. Nombre de départs de 16 A**

> [!INDICATION]
> Calculer d’abord le produit des valeurs efficaces de la tension et du courant. Sous quelle hypothèse cette valeur donne-t-elle aussi la puissance active disponible ?

#### Solution

Pour un départ monophasé, la puissance apparente disponible est

$$S_{\text{départ}}=U I$$

$$S_{\text{départ}}=230\times16\ \mathrm{VA}$$

$$\boxed{S_{\text{départ}}=3\,680\ \mathrm{VA}}$$

Avec un facteur de puissance égal à 1, cela correspond à **3 680 W** pour 230 V et 16 A. Dans cette approximation et pour des charges répartissables,

$$n_{\min}=\left\lceil\frac{P_{\mathrm{totale}}}{P_{\text{départ}}}\right\rceil$$

$$n_{\min}=\left\lceil\frac{15\,870}{3\,680}\right\rceil$$

$$\boxed{n_{\min}=5}$$

Quatre départs ne couvriraient que 14,72 kW. **Cinq départs constituent le minimum théorique**. La vérification de chaque départ dépend des courants efficaces absorbés par les appareils qu’il alimente.

Le quotient vaut 4,3125. Il faut donc arrondir à l’entier supérieur. On peut contrôler le résultat avec les 355 VA indiqués pour chacun des écrans. Si les autres charges sont assimilées à des charges de facteur de puissance unité, l’estimation passe à $20\times355+9\,270$ VA, soit 16 370 VA. Le minimum global reste de cinq dans ce calcul.

## 3. Étude de la prise de vue

On modélise le zoom de la caméra 4 par une lentille mince convergente. Le cadrage est imposé par la hauteur du visage et celle du capteur. Sur le schéma de profil, le point objet est A et le centre optique C.

### Q46

**3.1. Grandissement du gros plan**

> [!INDICATION]
> Choisir la dimension du capteur qui correspond au cadrage demandé. Convertir objet et image dans la même unité avant de former le rapport.

#### Solution

Pour cadrer une hauteur objet $H$ de 30 cm sur la hauteur $h$ de 5,4 mm du capteur,

$$\lvert\gamma\rvert=\frac{h}{H}$$

$$\lvert\gamma\rvert=\frac{5{,}4}{300}$$

$$\boxed{\lvert\gamma\rvert=0{,}018}$$

Le grandissement en valeur absolue est de **1,8 %**. En convention algébrique, l’image réelle renversée a un grandissement négatif.

### Q47

**3.2. Focale nécessaire**

> [!INDICATION]
> Repérer les extrémités du segment qui relie l’objectif au visage. Réduire la parenthèse de la formule du sujet au même dénominateur avant d’inverser.

#### Solution

La relation de la page 13, avec les distances prises positives, est

$$\frac{1}{f'}=\frac{1}{AC}\left(\frac{1}{\lvert\gamma\rvert}+1\right)$$

On isole la focale et l’on exprime les 5,2 m en millimètres.

$$f'=\frac{AC\,\lvert\gamma\rvert}{1+\lvert\gamma\rvert}$$

$$f'=\frac{5\,200\times0{,}018}{1{,}018}\ \mathrm{mm}$$

$$\boxed{f'\simeq91{,}9\ \mathrm{mm}}$$

Le profil de la page 13 donne 7 m jusqu’aux écrans et 1,8 m du visage aux écrans. Leur différence confirme la distance objet. Pour retrouver la formule, la distance image $p'$ vaut $AC\,\lvert\gamma\rvert$. La conjugaison d’une lentille mince donne alors

$$\frac{1}{f'}=\frac{1}{AC}+\frac{1}{p'}$$

La distance image de 93,6 mm est un peu plus grande que la focale trouvée, comme attendu pour un objet réel à distance finie.

### Q48

**3.3. Compatibilité du Fujinon**

> [!INDICATION]
> Choisir la colonne correspondant à la référence complète du zoom, puis la ligne « Focal Length » dans sa configuration de base.

#### Solution

L’annexe 21 donne pour le **HA18×7.6BERD** une plage de **7,6 à 137 mm** sans multiplicateur, et de 15,2 à 274 mm avec le doubleur. La focale d’environ 92 mm appartient à la plage native. **Le gros plan est réalisable sans doubleur.**

Le rapport de zoom permet de contrôler la plage indiquée. Dix-huit fois 7,6 mm donnent 136,8 mm, ce qui explique les 137 mm de la fiche.

## 4. Étude de la télécommande des projecteurs du plateau TV

Le transport par Art-Net conserve les valeurs des canaux DMX. On commence par compter les adresses occupées par les projecteurs, puis on étudie la précision avec laquelle le réglage d’intensité permet d’approcher 500 lx.

## 4.1. Étude du protocole DMX-512 A

**Rappel de cours.** Un canal DMX porte un octet. Plusieurs octets peuvent former une seule commande numérique. Pour évaluer le pas de réglage, il faut préciser à quelles valeurs physiques correspondent le premier et le dernier code.

### Q49

**4.1.1. Canaux de température de couleur**

> [!INDICATION]
> Dans le tableau du mode demandé, suivre toute la hauteur de la case « Color temperature CCT » jusqu’à la colonne des canaux.

#### Solution

En mode 2, le tableau du L7-TT de l’annexe 19 affecte **deux canaux DMX** à la température de couleur CCT. Le canal relatif **3** transmet l’octet de poids fort (HI) et le **4** celui de poids faible (LO). L’ensemble commande la plage de 2 600 à 3 600 K.

Pour reconstituer le mot, on affecte à l’octet de poids fort un poids 256 fois supérieur à celui de l’octet de poids faible.

$$k=256\,k_{\mathrm{HI}}+k_{\mathrm{LO}}$$

### Q50

**4.1.2. Commande indépendante de F1 à F4**

> [!INDICATION]
> Recenser toutes les fonctions du L7-TT dans le même mode. Prévoir des adresses distinctes pour pouvoir modifier un seul projecteur à la fois.

#### Solution

Chaque projecteur emploie les canaux relatifs 1 et 2 pour l’intensité, 3 et 4 pour la température de couleur, 5 et 6 pour la correction vert-magenta. Il faut donc six canaux par appareil.

$$N_{\mathrm{DMX}}=n_{\mathrm{projecteurs}}\,n_{\text{canaux par projecteur}}$$

$$N_{\mathrm{DMX}}=4\times6$$

$$\boxed{N_{\mathrm{DMX}}=24}$$

On peut affecter les canaux 1 à 6 à F1, 7 à 12 à F2, 13 à 18 à F3 et 19 à 24 à F4.

Les adresses de départ sont alors 1, 7, 13 et 19. Les numéros du tableau constructeur sont relatifs au début du bloc. Ainsi la température de F2 s’ajuste aux adresses 9 et 10.

### Q51

**4.1.3. Nombre de réglages sur 8 bits**

> [!INDICATION]
> Chaque bit a deux états indépendants. Compter les combinaisons en pensant au mot entièrement nul.

#### Solution

Un mot non signé de $b$ bits peut prendre $2^b$ valeurs. Pour le dimmer sur huit bits, le nombre de possibilités est

$$N_8=2^8$$

$$\boxed{N_8=256\ \text{valeurs}}$$

Les codes décimaux vont **de 0 à 255 inclus**.

### Q52

**4.1.4. Décodage du mot 1000 0000**

> [!INDICATION]
> Numéroter les bits à partir de la droite en commençant par zéro. Pour passer aux lux, identifier le code que la fiche associe à l’ouverture complète.

#### Solution

Seul le bit de rang 7 est à un.

$$k=2^7$$

$$\boxed{k=128}$$

Le mode 1 de l’annexe 19 associe 0 et 255 à 0 et 100 %. En supposant la réponse linéaire entre 0 et 1 000 lx,

$$E(k)=E_{\max}\frac{k}{2^8-1}$$

$$E(128)=1\,000\times\frac{128}{255}\ \mathrm{lx}$$

$$\boxed{E(128)\simeq501{,}96\ \mathrm{lx}}$$

La consigne représente **50,20 %** de la pleine échelle, soit environ **502 lx**.

Le mot binaire est le premier code de la moitié supérieure de la plage. La convention approchée d’un quantum égal à la pleine échelle divisée par 256 donne 500 lx au code 128. Avec cette convention, le code 255 n’atteint plus exactement 1 000 lx. Le calcul retenu respecte les deux extrémités du tableau DMX.

### Q53

**4.1.5. Obtention de la consigne de 500 lx**

> [!INDICATION]
> Calculer le code théorique de la cible. Peut-on le représenter avec un entier ? Évaluer ensuite l’écart entre l’éclairement demandé et celui du code proposé.

#### Solution

Le code idéal de demi-échelle serait

$$k_{\mathrm{cible}}=255\,\frac{E_{\mathrm{cible}}}{E_{\max}}$$

$$k_{\mathrm{cible}}=127{,}5$$

Les codes 127 et 128 donnent environ 498,04 et 501,96 lx. **Le code 128 convient à la précision du réglage**, avec un excès de 1,96 lx, soit 0,39 %. **La valeur exacte de 500 lx est entre deux codes** sur cette échelle linéaire.

### Q54

**4.1.6. Nombre de réglages sur 16 bits**

> [!INDICATION]
> Pour une valeur fixée de l’octet de poids fort, combien de combinaisons peut-on former en faisant varier l’autre octet ?

#### Solution

Deux octets indépendants de 256 possibilités chacun donnent

$$N_{16}=2^{16}$$

$$\boxed{N_{16}=65\,536\ \text{valeurs}}$$

Les codes vont **de 0 à 65 535 inclus**.

Passer de huit à seize bits multiplie le nombre de valeurs par 256. La plage physique reste de 0 à 1 000 lx. C’est la finesse de réglage qui change.

### Q55

**4.1.7. Quanta d’éclairement**

> [!INDICATION]
> Dessiner une échelle à quelques codes seulement en incluant les bornes. Combien y a-t-il d’intervalles entre la première et la dernière valeur ?

#### Solution

Un changement d’une unité du code entier correspond à un pas de réglage. Sur une échelle linéaire incluant ses deux extrémités,

$$q(b)=\frac{E_{\max}-E_{\min}}{2^b-1}$$

En mode 1 sur huit bits,

$$q_1=\frac{1\,000}{255}\ \mathrm{lx}$$

$$\boxed{q_1\simeq3{,}92\ \mathrm{lx}}$$

En mode 2 sur seize bits,

$$q_2=\frac{1\,000}{65\,535}\ \mathrm{lx}$$

$$\boxed{q_2\simeq0{,}0153\ \mathrm{lx}}$$

Avec quatre codes numérotés de 0 à 3, on ferait trois pas pour passer du minimum au maximum. Le même raisonnement vaut pour les deux modes. Avec la convention de quantification par $2^b$ intervalles, les résultats seraient 3,90625 lx et environ 0,01526 lx. La conclusion perceptive resterait identique.

> [!PIEGE]
> Le LSB est le bit de poids faible du mot entier. En mode 2, il appartient à l’octet LO. Incrémenter l’octet HI seul ferait un saut de 256 pas.

### Q56

**4.1.8. Intérêt perceptif du réglage sur 16 bits**

> [!INDICATION]
> Exprimer le seuil relatif en lux à l’éclairement demandé. Comparer ce seuil au pas de chacun des deux réglages.

#### Solution

Le seuil de perception donné au voisinage de 500 lx vaut

$$\Delta E_{\mathrm{seuil}}=0{,}05\,E_{\mathrm{cible}}$$

$$\boxed{\Delta E_{\mathrm{seuil}}=25\ \mathrm{lx}}$$

Le pas de 3,92 lx en mode 1 et celui de 0,0153 lx en mode 2 sont tous deux inférieurs à 25 lx. **Pour ce réglage fixe à 500 lx, les huit bits suffisent.** Les seize bits améliorent la finesse de commande sans avantage visuel décelable selon le critère fourni.

Le pas le plus grand ne représente qu’environ 0,78 % de l’éclairement visé. À très faible niveau, un même pas absolu représenterait une fraction beaucoup plus élevée. La conclusion est liée au point de fonctionnement choisi.

## 5. Étude acoustique de la salle d’écoute

**Rappel de cours.** Le dBu mesure un niveau de tension et le dB SPL un niveau de pression acoustique. La sensibilité de l’enceinte relie les deux. Il faut ensuite distinguer l’atténuation due à la distance et l’addition des contributions de plusieurs enceintes.

### Q57

**5.1. Signification du format 5.1**

> [!INDICATION]
> Identifier sur le schéma de la page 15 les enceintes réparties sur le cercle et le rôle du canal supplémentaire.

#### Solution

Le **5** désigne cinq canaux principaux, gauche, centre, droite, surround gauche et surround droit, repérés G, C, D, AG et AD sur le schéma. Le **.1** désigne le canal d’effets à basses fréquences **LFE**, de bande passante limitée, destiné au caisson de graves. Seuls les cinq canaux principaux interviennent dans la suite.

### Q58

**5.2. Référence du dBu**

> [!INDICATION]
> On peut retrouver la référence historique en cherchant la tension efficace qui dissipe 1 mW dans une résistance de 600 Ω.

#### Solution

Pour une tension efficace $U$, le niveau en dBu est défini par

$$L_U=20\log_{10}\left(\frac{U}{U_0}\right)$$

La tension correspondant à 0 dBu est **775 mV efficaces**.

$$\boxed{U_0=0{,}775\ \mathrm{V}}$$

En effet, pour une résistance, la tension efficace correspondant à une puissance $P$ vaut

$$U=\sqrt{P R}$$

Avec 1 mW et 600 Ω, on retrouve environ 0,775 V. La mesure en dBu utilise cette référence de tension quelle que soit l’impédance d’entrée de l’enceinte.

Pour revenir à une tension, on inverse la relation logarithmique.

$$U=U_0\,10^{L_U/20}$$

Par exemple, le niveau de +4 dBu correspond à environ 1,23 V efficaces. La référence de 1 V efficace appartient au dBV.

### Q59

**5.3. Niveau à 1 m pour une entrée de −6 dBu**

> [!INDICATION]
> Chercher dans la fiche de l’enceinte la ligne qui associe une entrée analogique à une pression acoustique pour une distance donnée.

#### Solution

La ligne « Analog input level for 100 dB SPL at 1 m » de l’annexe 22 indique une entrée de −6 dBu. À la sensibilité de référence d’une Genelec 8240A, on obtient donc

$$\boxed{N(1)=100\ \text{dB SPL}}$$

La valeur de crête pour une paire d’enceintes concerne un autre essai. Ici, on lit la sensibilité d’une seule enceinte.

### Q60

**5.4. Niveau à 1 m pour une entrée de +4 dBu**

> [!INDICATION]
> Raisonner sur la différence des deux niveaux électriques à sensibilité constante. Quelle variation de pression en décibels lui correspond en régime linéaire ?

#### Solution

À gain constant en régime linéaire, le rapport des pressions acoustiques suit le rapport des tensions d’entrée. La variation de niveau en dB est donc la même.

$$\Delta L_U=L_{U,2}-L_{U,1}$$

$$\Delta L_U=[4-(-6)]\ \mathrm{dB}$$

Le niveau acoustique à 1 m augmente de 10 dB.

$$N'_1=N(1)+\Delta L_U$$

$$\boxed{N'_1=110\ \text{dB SPL}}$$

On retrouve la valeur demandée avant le réglage d’atténuation.

Pour obtenir ensuite les 86 dB SPL à 1 m imposés dans la deuxième phase, l’atténuation nécessaire est de 24 dB. La plage de réglage de l’annexe 22 le permet, par exemple avec 20 dB d’atténuation par commutateur et 4 dB supplémentaires au réglage rotatif.

> [!PIEGE]
> La variation de niveau se transporte d’une grandeur à l’autre en régime linéaire. Les niveaux absolus en dBu et en dB SPL ont des références physiques différentes.

### Q61

**5.5. Niveau de la voie centrale au point d’écoute**

> [!INDICATION]
> Repérer la nouvelle valeur à 1 m après réglage. Appliquer la loi de décroissance en champ libre à un rapport de distances.

#### Solution

Après réglage, chaque enceinte produit **86 dB SPL à 1 m**. En champ libre, la pression acoustique décroît comme l’inverse de la distance. Pour une distance de référence $r_0$ de 1 m et une distance d’écoute $r$ de 2,5 m, on obtient

$$N_c=N''(1)-20\log_{10}\left(\frac{r}{r_0}\right)$$

$$N_c=86-20\log_{10}(2{,}5)$$

$$\boxed{N_c\simeq78{,}04\ \text{dB SPL}}$$

Un doublement de la distance enlève environ 6 dB. À 2,5 m, on doit perdre un peu plus. La perte calculée vaut 7,96 dB, ce qui confirme le signe et l’ordre de grandeur du résultat.

### Q62

**5.6. Niveaux des quatre autres voies**

> [!INDICATION]
> Comparer les rayons du cercle d’écoute et les réglages de sensibilité. Le changement d’azimut modifie-t-il la distance de propagation ?

#### Solution

Le schéma place les cinq enceintes à la même distance de l’auditeur. Chacune fournit le même niveau à 1 m et subit la même atténuation en champ libre.

| Voie | Niveau au point d’écoute |
|---|---:|
| Gauche, $N_g$ | **78,04 dB SPL** |
| Droite, $N_d$ | **78,04 dB SPL** |
| Arrière gauche, $N_{ag}$ | **78,04 dB SPL** |
| Arrière droite, $N_{ad}$ | **78,04 dB SPL** |

### Q63

**5.7. Niveau acoustique total**

> [!INDICATION]
> Revenir à des grandeurs proportionnelles à l’énergie avant de sommer les contributions. Quel canal le sujet demande-t-il d’exclure ?

> [!INDICATION]
> Les cinq contributions étant égales, factoriser un seul terme avant de reprendre le logarithme.

#### Solution

Pour cinq sources supposées **non corrélées**, les moyennes des carrés des pressions acoustiques s’additionnent. Toutes les voies ayant le même niveau au point d’écoute,

$$N_T=10\log_{10}\left(5\times10^{N_c/10}\right)$$

$$N_T=N_c+10\log_{10}(5)$$

$$N_T=86-20\log_{10}(2{,}5)+10\log_{10}(5)$$

$$\boxed{N_T\simeq85{,}03\ \text{dB SPL}}$$

**La cible de 85 dB SPL est retrouvée à la précision du sujet.** La valeur non arrondie la dépasse d’environ 0,03 dB.

Le déplacement de 1 m à 2,5 m fait perdre 7,96 dB. Les cinq voies ensemble font regagner 6,99 dB par rapport à une seule. Le bilan est donc une baisse d’environ 1 dB par rapport aux 86 dB SPL de réglage. Pour respecter strictement un plafond de 85,00 dB SPL dans ce modèle, le niveau de chaque enceinte à 1 m devrait être au plus d’environ 85,97 dB SPL.

> [!PIEGE]
> Le facteur $20\log_{10}$ s’emploie pour un rapport d’amplitudes de pression. Pour des sources indépendantes, ce sont les carrés moyens qui s’ajoutent, d’où le terme $10\log_{10}(5)$. Une somme cohérente en phase demanderait une autre hypothèse.

## Bilan

Pour reprendre ce sujet sur une autre installation, quatre vérifications permettent de retrouver les résultats essentiels.

- **Relever les conditions de mesure.** Le renvoi LOW LIGHT en Q3 et la mention « Dual » en Q28 changent la portée des conclusions. Pour la station, vérifier successivement la référence, le nombre de processeurs, le système et la version du logiciel.
- **Choisir l’unité adaptée à la décision.** Pour copier les rushs, comparer les débits en Mbit/s. Pour servir les stations, additionner les lectures en Mo/s. Pour conserver les sujets, diviser les 128 To utiles par l’occupation horaire. Les Q8 à Q12 et Q14 à Q20 constituent deux exercices complémentaires de conversion.
- **Repérer ce qui reste constant.** Le rouge reste à pleine commande lors du changement de blanc, mais la luminance tombe à 59,1 % de sa valeur initiale. En optique, le cadre vertical fixe le rapport de tailles. En DMX, la plage d’éclairement reste fixe et le nombre d’intervalles change.
- **Contrôler l’ordre de grandeur.** Un réseau de 254 hôtes serait insuffisant pour les 307 adresses prévues. Le pas de 3,92 lx sur huit bits est déjà très inférieur aux 25 lx du seuil fourni. En acoustique, les 8 dB perdus avec la distance sont presque compensés par les 7 dB apportés par les cinq sources.

Pour s’entraîner, refaire les Q15 et Q16 avec un nombre différent de postes, puis les Q61 à Q63 avec un autre rayon d’écoute. Dans le premier cas, le débit varie proportionnellement au nombre de flux. Dans le second, la variation du niveau en décibels dépend du logarithme du rapport des distances.
