# Bac technologique STI2D — 2I2D SIN 2025 · Le bateau nettoyeur des mers · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/5a18960419fdb4ca42beec5ac1fca167e1d7b703#diff-5e03bf353f86e7b17ab588df6314df0ced6e3edec02c1ca86d17fab345b0ef5b) |

## Présentation du sujet

L’épreuve 2I2D SIN 2025 dure quatre heures et comporte 38 questions. La partie commune, sur 12 points, étudie les missions du Manta, la collecte et le traitement des déchets, la production d’énergie renouvelable et le choix du matériau de la coque. La partie spécifique, sur 8 points, porte sur le démarrage de la turbine de l’unité WECU, la mesure de la température des gaz et la lecture des échanges Modbus/TCP.

## Partie commune — Le bateau nettoyeur des mers

## Partie 1 — Comment agir durablement sur la dépollution des océans ?

### Q1.1

#### Solution

| Pilier | Deux arguments tirés du DT1 |
|---|---|
| **Environnemental** | La pollution plastique entraîne la mort d’environ 1,5 million d’animaux chaque année. Elle touche environ 3 800 espèces. |
| **Social** | Les populations sont exposées aux microparticules de plastique par l’eau, les aliments et l’air. La pollution aggrave les inégalités d’accès à l’eau potable, notamment dans les communautés mal équipées pour gérer les déchets. |
| **Économique** | Le coût de la pollution plastique pour le tourisme et la pêche est estimé à 13 milliards d’euros. Le DT1 annonce d’ici à 2040 un risque financier annuel de 670 milliards de dollars pour les entreprises et les gouvernements qui devront gérer ces déchets. |

### Q1.2

#### Solution

Le débit de rejet $D$ vaut 17 tonnes par minute et une année de 365 jours compte $60\times 24\times 365$ minutes.

$$M_{\mathrm{rejets}} = D\,\Delta t$$

$$M_{\mathrm{rejets}} = 17 \times 60 \times 24 \times 365\ \mathrm{t}$$

$$\boxed{M_{\mathrm{rejets}} \simeq 8{,}9 \times 10^6\ \mathrm{t\ par\ an}}$$

L’objectif annuel du Manta est de retirer 500 tonnes de plastique.

$$p = \frac{M_{\mathrm{Manta}}}{M_{\mathrm{rejets}}}\times 100$$

$$\boxed{p \simeq 0{,}0056\ \%}$$

### Q1.3

#### Solution

Trois exigences du DT2 complètent la collecte et le traitement.

- **Naviguer en haute mer** en utilisant le moins d’énergie possible (1.3).
- **Limiter l’empreinte carbone** du bateau (1.4), en exploitant la force du vent pour la propulsion et en produisant de l’électricité pour les équipements de bord.
- **Sensibiliser les populations** à l’état de l’océan (1.5), notamment en recevant le public à quai pour des conférences et des activités pédagogiques.

La mise en situation prévoit aussi **l’accueil de missions scientifiques** pour quantifier, caractériser et localiser les nappes de déchets plastiques. Le laboratoire destiné aux chercheurs figure dans le DT3.

### Q1.4

#### Solution

Les 500 tonnes visées chaque année représentent environ **0,0056 % des rejets mondiaux annuels**. L’effet direct sur le total mondial est donc très faible, même si la collecte cible les zones les plus polluées. À cette action locale s’ajoutent la sensibilisation du public, la diffusion de solutions de gestion des déchets et l’accueil de missions scientifiques. **Le projet associe dépollution locale, prévention et étude de la pollution.**

## Partie 2 — En quoi les 4 modes de collecte permettent une récupération suffisante des déchets ?

### Q2.1

#### Solution

Le DT4 présente **les tapis roulants inclinés entre les coques, les deux bateaux Mobula, le système de collecte de surface à filets traînés et la grue arrière**. Les Mobula interviennent dans les zones étroites ou peu profondes et la grue extrait les gros débris.

### Q2.2

#### Solution

Avec le facteur de conversion donné dans le sujet, la vitesse exprimée en kilomètres par heure s’obtient en multipliant la valeur en nœuds par 1,857.

$$V_C = 2{,}5 \times 1{,}857\ \mathrm{km\,h^{-1}}$$

$$\boxed{V_C \simeq 4{,}64\ \mathrm{km\,h^{-1}}}$$

L’envergure de collecte est de 58 m, soit 0,058 km.

$$S_R = L_m V_C$$

$$S_R = 0{,}058 \times 4{,}6425\ \mathrm{km^2\,h^{-1}}$$

$$\boxed{S_R \simeq 0{,}269\ \mathrm{km^2\,h^{-1}}}$$

### Q2.3

#### Solution

La masse récoltée en une heure est le produit de la densité surfacique par la surface ratissée pendant une heure.

$$M_h = \sigma_d S_R \times 1\ \mathrm{h}$$

$$M_h = 250 \times 0{,}269265\ \mathrm{kg}$$

$$\boxed{M_h \simeq 67{,}3\ \mathrm{kg}}$$

Le DT4 donne 20 heures de collecte par jour pour ce système.

$$M_j = M_h \times 20$$

$$\boxed{M_j \simeq 1{,}35\ \mathrm{t}}$$

### Q2.4

#### Solution

Sur le DR1, tracer une verticale à l’abscisse 22 h jusqu’à la droite, puis une horizontale de l’intersection vers l’axe des ordonnées. L’ordonnée lue est d’environ **1,76 t**. Le total journalier récolté par les quatre modes est de 1,7 t. **L’unité a donc la capacité de traiter ce tonnage en 22 heures**, avec une marge d’environ 0,06 t par jour.

### Q2.5

#### Solution

Avec $n_j$ le nombre de jours de collecte donné dans le DT4, le total annuel vaut

$$M_{\mathrm{tot}} = M_{\mathrm{tdr}}\,n_j$$

$$M_{\mathrm{tot}} = 1{,}7 \times 300\ \mathrm{t}$$

$$\boxed{M_{\mathrm{tot}} = 510\ \mathrm{t\ par\ an}}$$

La collecte et la capacité de traitement journalière calculées permettent **d’atteindre l’objectif de 500 t/an dans le bilan de l’exercice**. La masse de 510 t porte sur l’ensemble des déchets récoltés. Le bilan de plastique seul dépend de la part de plastique issue du tri.

## Partie 3 — Comment quantifier et qualifier la rentabilité des équipements de production d’énergie renouvelable sur le Manta ?

### Q3.1

#### Solution

On multiplie la puissance moyenne en période ensoleillée par les six heures d’ensoleillement.

$$E_{\mathrm{PV,j}} = P_{\mathrm{moy}}\,t_{\mathrm{soleil}}$$

$$E_{\mathrm{PV,j}} = 110 \times 6\ \mathrm{kW\cdot h}$$

$$\boxed{E_{\mathrm{PV,j}} = 660\ \mathrm{kW\cdot h}}$$

### Q3.2

#### Solution

Avec $n_j$ le nombre de jours du transit, l’énergie photovoltaïque à inscrire au DR2 vaut

$$E_{\mathrm{PV}} = n_j E_{\mathrm{PV,j}}$$

$$E_{\mathrm{PV}} = 21 \times 660\ \mathrm{kW\cdot h}$$

$$\boxed{E_{\mathrm{PV}} = 13\,860\ \mathrm{kW\cdot h}}$$

### Q3.3

#### Solution

Les deux lignes à ajouter au DR2 se lisent dans le DT3.

| Équipement | Puissance maximale disponible (kW) | Taux de disponibilité |
|---|---:|---:|
| **Éoliennes à axe vertical** | 12 au total | 25 % |
| **Hydrogénérateur** | 160 | 83 % |

### Q3.4

#### Solution

Pour un taux de disponibilité $d$ exprimé sous forme décimale, la puissance réellement disponible vaut

$$P_{\mathrm{disp}} = d P_{\mathrm{max}}$$

| Équipement | Puissance maximale (kW) | Taux de disponibilité | Puissance réellement disponible (kW) |
|---|---:|---:|---:|
| Panneaux photovoltaïques | 134 | 25 % | **33,5** |
| Éoliennes à axe vertical | 12 | 25 % | **3** |
| Hydrogénérateur | 160 | 83 % | **132,8** |
| Unité de valorisation des déchets | 57 | 0 % | **0** |

Sur le DR2, reporter les puissances des éoliennes et de l’hydrogénérateur. Les trois cases grisées de la ligne photovoltaïque restent vides. La valeur de 33,5 kW sert ici à la comparaison avec la journée type.

### Q3.5

#### Solution

Pour les éoliennes et l’hydrogénérateur, le temps de navigation $t_{\mathrm{nav}}$ est de 420 h, à raison de 20 h par jour pendant 21 jours.

$$E = P_{\mathrm{disp}}\,t_{\mathrm{nav}}$$

| Équipement | Calcul ou référence | Énergie du transit (kW·h) |
|---|---|---:|
| Panneaux photovoltaïques | Production de la journée type sur 21 jours (Q3.2) | **13 860** |
| Éoliennes à axe vertical | $3\times 420$ | **1 260** |
| Hydrogénérateur | $132{,}8\times 420$ | **55 776** |
| Unité de valorisation des déchets | Indisponible pendant le transit | **0** |
| **Total** | Somme des quatre lignes | **70 896** |

La production photovoltaïque de Q3.2 correspond à 33 kW en moyenne sur les 420 h de navigation, une valeur proche des 33,5 kW calculés à partir du DT3. La production totale calculée est d’environ **70,9 MW·h**. La suite du sujet fixe la production à **72 MW·h** pour le calcul des économies de fioul.

### Q3.6

#### Solution

L’énergie à fournir par les générateurs diesel serait de 110 000 kW·h. Leur consommation moyenne vaut 0,215 kg de fioul par kW·h.

$$m_{\mathrm{fioul}} = E_{\mathrm{gl}}\,\mathrm{Cons}_{\mathrm{moy}}$$

$$m_{\mathrm{fioul}} = 110\,000 \times 0{,}215\ \mathrm{kg}$$

$$m_{\mathrm{fioul}} = 23{,}65\ \mathrm{t}$$

$$C_{\mathrm{fioul,transit}} = m_{\mathrm{fioul}} C_{\mathrm{fioul}}$$

$$\boxed{C_{\mathrm{fioul,transit}} = 23\,650\ \text{euros}}$$

### Q3.7

#### Solution

$$p = \frac{E_{\mathrm{emb}}}{E_{\mathrm{gl}}}\times 100$$

$$p = \frac{72}{110}\times 100$$

$$\boxed{p \simeq 65{,}5\ \%}$$

Cette part se situe **dans l’intervalle de 40 à 75 %** indiqué dans la mise en situation. L’énergie restituée par les batteries provient des équipements qui les ont chargées.

### Q3.8

#### Solution

La production embarquée remplace 72 000 kW·h de production diesel. La masse de fioul économisée vaut

$$m_{\text{évitée}} = E_{\mathrm{emb}}\,\mathrm{Cons}_{\mathrm{moy}}$$

$$m_{\text{évitée}} = 72\,000 \times 0{,}215\ \mathrm{kg}$$

$$m_{\text{évitée}} = 15{,}48\ \mathrm{t}$$

$$C_{\mathrm{gain}} = m_{\text{évitée}} C_{\mathrm{fioul}}$$

$$\boxed{C_{\mathrm{gain}} = 15\,480\ \text{euros par transit}}$$

### Q3.9

#### Solution

Avec $I$ l’investissement et $n$ le nombre annuel de transits équivalents, le temps de retour simple s’écrit

$$t_{\mathrm{retour}} = \frac{I}{n C_{\mathrm{gain}}}$$

L’investissement de 690 000 € représente environ **44,6 transits équivalents** de 21 jours.

$$N_{\mathrm{transits}} = \frac{690\,000}{15\,480}$$

En prolongeant le profil du transit sur une année entière, on obtient $n = 365/21$ transits équivalents par an.

$$t_{\mathrm{retour}} = \frac{690\,000}{(365/21)\times 15\,480}\ \mathrm{ans}$$

$$\boxed{t_{\mathrm{retour}} \simeq 2{,}56\ \mathrm{ans}}$$

La qualification est alors **« Discutable »**, car le retour intervient entre deux et trois ans. Les **300 jours du DT4 concernent la collecte**. Si on pose l’hypothèse de 300 jours par an au régime du transit étudié, le retour passe à environ **3,12 ans**, soit **« Rejetée »**. La cadence annuelle des transits est nécessaire pour trancher entre ces scénarios.

## Partie 4 — Comment choisir les matériaux les plus adéquats pour la construction de la coque ?

### Q4.1

#### Solution

Un entretien léger et une masse faible donnent chacun un point. La résistance aux chocs, la capacité de charge et la recyclabilité donnent un point lorsqu’elles sont jugées favorables dans le DT5.

| Matériau | Résistance aux chocs | Entretien | Capacité de charge | Recyclabilité | Masse | Total |
|---|---:|---:|---:|---:|---:|---:|
| Bois | −1 | −1 | −1 | +1 | +1 | **−1** |
| Fibre de verre | −1 | −1 | −1 | −1 | +1 | **−3** |
| Aluminium | −1 | −1 | −1 | +1 | +1 | **−1** |
| Acier | +1 | −1 | +1 | +1 | −1 | **+1** |

### Q4.2

#### Solution

**L’acier est retenu** avec le meilleur total, +1. Il résiste aux chocs lors de la navigation côtière, supporte les charges lourdes du Manta et se recycle facilement. La comparaison tient compte de sa masse élevée et de l’entretien requis pour limiter la corrosion.

## Partie spécifique — Systèmes d’information et numérique

## Partie A — Comment contrôler de façon optimale la turbine à air chaud ?

### QA.1

#### Solution

Compléter le DRS1 de haut en bas dans l’ordre suivant.

| Emplacement | Action à inscrire |
|---|---|
| Premier rectangle après « Début » | **Mise en marche par l’opérateur** |
| Deuxième rectangle | **Démarrage et autotest** |
| Rectangle après l’alimentation en déchets plastiques | **Préchauffage turbine à air chaud et allumage incinérateur** |
| Branche prise au-delà du premier seuil | **Réglage ventilateur 50 %** |
| Branche prise au-delà du second seuil | **Réglage ventilateur 100 %** |

Le DTS1 donne l’ordre des actions. Pour le tracé demandé sur les documents réponses, le premier seuil est **250 °C**, valeur imprimée sur le DRS1. Le DTS1 indique 200 °C à cette étape. Le second seuil vaut **600 °C** sur les deux documents.

### QA.2

#### Solution

Sur le DRS2, reporter verticalement sur l’axe du temps les intersections de la courbe de température avec les niveaux 250 °C et 600 °C. Les intersections se situent environ aux troisième et sixième verticales pointillées après l’origine. Reproduire les deux instants sur le graphe de vitesse et tracer les paliers.

| Plage parcourue pendant le démarrage | Vitesse du ventilateur |
|---|---:|
| Jusqu’à 250 °C inclus | **0 %** |
| Au-delà de 250 °C et jusqu’à 600 °C inclus | **50 %** |
| Au-delà de 600 °C | **100 %** |

Les deux sauts sont verticaux. Le palier à 50 % se place à mi-hauteur entre 0 % et 100 %. L’axe du temps du DRS2 est dépourvu de graduations chiffrées.

## Partie B — Comment valider la chaîne d’acquisition de la température des gaz de combustion afin de contrôler la turbine à air chaud ?

### QB.1

#### Solution

Sur le DTS2, suivre la conduite des gaz de combustion après la chambre de mélange et avant l’échangeur. L’afficheur placé sur cette conduite indique **800 °C** pour le capteur **TT-W2003**, désigné « TT W2003 » sur l’écran et référencé avec un tiret dans la nomenclature du DTS3.

### QB.2

#### Solution

Le capteur TT-W2003 est un **thermocouple de type K** d’après le DTS3. Sa plage couvre les 800 °C atteints à l’entrée de l’échangeur. La plage typique de la PT100 donnée par le sujet s’arrête à 600 °C. **Le thermocouple K est donc adapté à ce point de mesure.**

### QB.3

#### Solution

| Emplacement dans le DRS3 | Nature |
|---|---|
| Tension $V_{\mathrm{th}}$ à l’entrée de l’amplificateur | **Analogique** |
| Tension $V_e$ entre l’amplificateur et le convertisseur | **Analogique** |
| Mot $N$ entre le convertisseur et le registre | **Numérique** |

Les deux tensions varient continûment. Le convertisseur fournit un code entier sur 14 bits.

### QB.4

#### Solution

Un convertisseur de $n$ bits offre $2^n$ codes, à partir du code zéro.

$$N_{\mathrm{max}} = 2^n - 1$$

$$N_{\mathrm{max}} = 2^{14} - 1$$

$$\boxed{N_{\mathrm{max}} = 16\,383}$$

Une unité du code correspond à un dixième de degré Celsius.

$$T_{\mathrm{max}} = N_{\mathrm{max}} \times 0{,}1\,^\circ\mathrm{C}$$

$$\boxed{T_{\mathrm{max}} = 1\,638{,}3\,^\circ\mathrm{C}}$$

### QB.5

#### Solution

Pour représenter au dixième de degré la température maximale à l’entrée de l’échangeur (800 °C au capteur TT-W2003 du DTS2), le code requis est

$$N_{\mathrm{requis}} = \frac{T}{0{,}1\,^\circ\mathrm{C}}$$

$$N_{\mathrm{requis}} = 8\,000$$

Le code 8 000 est inférieur à 16 383. **Le convertisseur à 14 bits permet donc de coder les 800 °C au dixième de degré**, avec le réglage de gain prévu.

### QB.6

#### Solution

Sur le DRS4, tracer la verticale depuis 1 638 °C jusqu’au prolongement pointillé de la caractéristique du thermocouple K. Tracer l’horizontale depuis l’intersection jusqu’à l’axe des tensions. On lit environ **65 à 66 mV**, soit environ 65,5 mV.

Pour utiliser la pleine échelle du convertisseur, l’amplificateur doit fournir 10 V pour cette tension.

$$K = \frac{V_{e,\mathrm{max}}}{V_{\mathrm{th}}(T_{\mathrm{max}})}$$

$$K \simeq \frac{10}{0{,}0655}$$

$$\boxed{K \simeq 153}$$

### QB.7

#### Solution

**La chaîne est dimensionnée pour la mesure à 800 °C dans le modèle du sujet.** Le thermocouple K couvre cette température. Le gain d’environ 153 adapte la faible tension du capteur à l’entrée 0–10 V. Le convertisseur code au dixième de degré et le registre de 16 bits peut stocker ses 14 bits de sortie. Le dixième de degré désigne ici la résolution numérique. L’exactitude de la mesure dépend aussi des tolérances du capteur et du conditionnement.

## Partie C — Comment faire communiquer tous les éléments de contrôle et de pilotage du WECU ?

### QC.1

#### Solution

Le masque /24 conserve les trois premiers octets des adresses IPv4 du schéma. Le réseau est **192.168.110.0/24**. Les adresses se terminant par 0 et 255 sont réservées au réseau et à la diffusion.

$$N_{\text{hôtes}} = 2^{32-24}-2$$

$$N_{\text{hôtes}} = 254$$

$$N_{\mathrm{libres}} = N_{\text{hôtes}}-7$$

$$\boxed{N_{\mathrm{libres}} = 247}$$

### QC.2

#### Solution

Avec $h$ bits d’hôte, un sous-réseau fournit $2^h-2$ adresses attribuables. Trois bits donnent 6 adresses, quatre bits en donnent 14. **Le plus petit sous-réseau pour sept équipements, avec réadressage, est donc un /28, de masque 255.255.255.240.** Il reste sept adresses attribuables.

Les adresses du schéma doivent alors être regroupées dans un même bloc de 16 adresses. Si elles sont toutes imposées, **le /24 reste nécessaire**. En /25, elles se trouvent dans le bloc de 192.168.110.128 à 192.168.110.255, où l’adresse 192.168.110.128 du contrôleur CEMS deviendrait réservée au réseau. Un masque plus long séparerait les équipements en plusieurs sous-réseaux.

### QC.3

#### Solution

Sur la ligne 3 de la capture, la colonne source indique **192.168.110.131**, l’**IHM d’affichage des données**. La colonne destination indique **192.168.110.138**, le **contrôleur de la turbine à air chaud**.

### QC.4

#### Solution

La ligne 3 est marquée `Query`. Son émetteur est **l’IHM d’affichage des données**, qui joue le rôle de client Modbus. Le contrôleur de la turbine, serveur, répond à cette requête.

### QC.5

#### Solution

Les octets surlignés sont `00 D2 00 00 00 06 01 03 00 0C 00 01`. Le découpage suit les longueurs de champs données dans le DTS4.

| DRS5, tableau 1 | ID transaction | ID protocole | Longueur | ID unité | Code fonction | Adresse du premier registre | Nombre de registres |
|---|---|---|---|---|---|---|---|
| Hexa | `00 D2` | `00 00` | `00 06` | `01` | `03` | `00 0C` | `00 01` |
| Décimal | 210 | 0 | 6 | 1 | 3 | 12 | 1 |

La lecture porte sur un registre à l’adresse `0x000C`. D’après le DTS3, il correspond au capteur **TT-W2003**, qui mesure la température des gaz de combustion à l’entrée de l’échangeur air/gaz.

### QC.6

#### Solution

La réponse reprend l’ID de transaction et le code fonction. Son champ de longueur vaut cinq octets. Après l’ID d’unité et le code fonction, l’octet `02` annonce les deux octets de données.

| DRS5, tableau 2 | ID transaction | ID protocole | Longueur | ID unité | Code fonction | Nombre d’octets | Contenu du registre |
|---|---|---|---|---|---|---|---|
| Hexa | `00 D2` | `00 00` | `00 05` | `01` | `03` | `02` | **`19 3D`** |

### QC.7

#### Solution

Un octet, soit huit bits, peut coder un entier non signé jusqu’à 255. Le code du convertisseur peut atteindre 16 383, ce qui exige 14 bits. **Deux octets sont nécessaires** pour stocker ce code dans un registre de 16 bits.

### QC.8

#### Solution

Le registre contient `0x193D`. Le chiffre hexadécimal `D` vaut 13 en décimal.

$$N = 1\times16^3+9\times16^2+3\times16+13$$

$$N = 6\,461$$

$$T = N\times 0{,}1\,^\circ\mathrm{C}$$

$$\boxed{T = 646{,}1\,^\circ\mathrm{C}}$$

### QC.9

#### Solution

La température de 646,1 °C est inférieure de 153,9 °C au maximum admissible de 800 °C. **La contrainte est respectée pour la mesure transmise dans cette réponse Modbus.**

## Bilan

Le bilan de collecte donne environ 1,35 t par jour avec les filets seuls et 510 t par an avec les quatre moyens. Le budget de transit retient une économie de 15 480 € de fioul pour 21 jours. La notation du DR3 conduit à retenir l’acier pour la coque. Dans le WECU, le thermocouple K et le convertisseur à 14 bits couvrent le besoin de mesure étudié, et le registre lu dans l’échange Modbus indique 646,1 °C.
