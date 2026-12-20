# Bac technologique STI2D — Corrigé — sti2d nc nov2017 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/64ee7489f726f986e50f9877afecf6ad5c1e6ba8#diff-bdf11a3a9ba4d39f559e59db0f7da59273701ce6c51d1a699f49e76e2428883b) |

## Présentation du sujet

Le sujet 17ET2D porte sur la surveillance de la qualité de l'air extérieur. L'épreuve d'enseignements technologiques transversaux du baccalauréat STI2D dure 4 heures, avec calculatrice autorisée. Les deux parties sont indépendantes.

- **Partie 1 — La surveillance de l'air extérieur (3 h).** On interprète des mesures de pollution, on choisit un garde-corps en comparant résistance, masse et impact de production, puis on dimensionne le chauffage et le refroidissement d'un local. La dernière étude suit la chaîne de mesure du SO₂ jusqu'à l'affichage, avec un calcul de résolution et un décodage ASCII.
- **Partie 2 — La capture des particules PM10 (1 h).** On détermine la capacité du ruban filtre, on étudie l'entraînement par poulies et courroie, puis on vérifie le déplacement mesuré par un codeur incrémental.

Les questions de bilan s'appuient sur les résultats des questions précédentes. Si une lecture de graphique te ralentit, avance sur les calculs dont les données sont directement fournies, par exemple le rendement des pompes, le nombre de codes du CAN ou la transmission de la bobine. Garde du temps pour reporter les réponses sur les documents DR1 à DR6.

## Partie 1 — La surveillance de l'air extérieur

### Étude 1 — L'exigence globale de protection de la santé publique est-elle respectée ?

Le DT2 décrit les fonctions confiées aux AASQA. Le DT3 répond à une autre question, celle de la publication d'un indice de qualité de l'air. Le DT4 sert à traiter les dépassements horaires. Pour chaque réponse, repère d'abord lequel de ces documents contient la règle utile.

### Q1.1

> [!INDICATION]
> Classe les conséquences selon le domaine touché. Sur DR1, choisis deux effets différents de l'exemple fourni pour le domaine environnemental.

#### Solution

| Domaine | Deux effets de la pollution de l'air |
| --- | --- |
| Environnement | Pluies acides et contribution à l'effet de serre. |
| Économie | Dépenses pour soigner les maladies et baisse de la productivité agricole. |
| Santé | Altération de la fonction respiratoire et maladies cardiovasculaires. |

La maîtrise des polluants protège les milieux, limite les coûts et préserve la santé de la population. **Elle répond aux trois piliers du développement durable, environnemental, économique et social.**

### Q1.2

> [!INDICATION]
> Dans le DT2, relève les fonctions reliées à l'exigence globale. Reformule chacune en précisant ce qu'elle apporte à la mission de protection.

#### Solution

Les associations agréées pour la surveillance de la qualité de l'air (AASQA) doivent **surveiller** les concentrations pour détecter les dépassements des seuils réglementaires, **prévoir** leur évolution pour préparer les actions adaptées, **informer** le public 24 h sur 24 et 365 jours par an et **assister** les entreprises et collectivités en les conseillant à leur demande.

### Q1.3

> [!INDICATION]
> Cherche chaque valeur dans la colonne du polluant correspondant. La taille de l'agglomération et le nombre de polluants suivis déterminent le cadre de publication.

#### Solution

Le barème du DT3 donne les sous-indices suivants.

| Polluant | Teneur en µg/m³ | Classe du barème en µg/m³ | Sous-indice |
| --- | ---: | --- | --- |
| NO₂ | 3,5 | 0 à 29 | **1, très bon** |
| O₃ | 121,3 | 105 à 129 | **5, moyen** |
| PM10 | 20 | 20 à 29 | **3, bon** |

L'agglomération compte 79 849 habitants, sous le seuil de 100 000 du DT3, et suit trois des quatre polluants de l'indice ATMO. Elle peut publier l'indice simplifié IQa. On retient le plus grand des trois sous-indices, soit **un IQa de 5, qualité de l'air moyenne**.

> [!METHODE]
> Le sous-indice qualifie une concentration dans le barème associé au polluant. L'indice public est le maximum de ces sous-indices. Le déclenchement d'un message horaire suit le diagramme d'états étudié dans la question suivante.

### Q1.4

> [!INDICATION]
> Lis les histogrammes de DR2 dans l'ordre des dates. Pour chaque jour, repère les moyennes horaires qui franchissent un seuil du DT4.

> [!INDICATION]
> Le diagramme d'états dépend aussi de l'historique. Avant de classer le dernier dépassement, regarde ce qui s'est passé les deux jours précédents.

#### Solution

On compare chaque moyenne horaire de NO₂ aux seuils du DT4. Un dépassement du seuil de 200 µg/m³ déclenche une information/recommandation. L'alerte est déclenchée si la moyenne horaire atteint 400 µg/m³ ou si un dépassement de 200 µg/m³ est relevé chaque jour pendant trois jours consécutifs. Dans ce second cas, elle part au premier dépassement du troisième jour. Ici, c'est la répétition sur trois jours qui déclenche l'alerte.

| Date | Message déclenché | Type | Heure de publication |
| --- | --- | --- | --- |
| 3 avril | Oui | **Information/recommandation** | 18 h et 19 h |
| 4 avril | Oui | **Information/recommandation** | 17 h, 18 h, 19 h et 20 h |
| 5 avril | Oui | **Alerte** | 20 h |

> [!PIEGE]
> Pour la règle des trois jours, un dépassement par jour suffit. Les créneaux des trois journées n'ont pas à se suivre d'une heure à l'autre, ni à tomber à la même heure.

### Q1.5

> [!INDICATION]
> Reprends les quatre missions de Q1.2. Quelles missions les relevés, les indices et les messages ont-ils permis de vérifier dans cette étude ?

#### Solution

Les relevés et la publication des indices ou des messages mettent en jeu les missions de surveillance et d'information. Pour valider l'exigence globale de protection de la santé publique, il reste à étudier les missions **prévoir et assister**.

### Étude 2 — Quelle solution constructive adopter pour protéger les intervenants sur les toits des stations fixes ?

**Rappels de cours** — Une charge linéique constante $f$, appliquée sur une longueur $L$, a pour résultante une force de norme $fL$. La limite élastique est une contrainte. Pour tenir compte d'un coefficient de sécurité $s$, on compare la contrainte maximale de service à $R_e/s$. Pour un matériau homogène, la masse du composant s'obtient par le produit $\rho V$.

### Q1.6

> [!INDICATION]
> Repère sur quel élément la charge agit et dans quelle direction. Vérifie aussi si chaque mode décrit une force ponctuelle ou une charge par unité de longueur.

#### Solution

**On retient le mode 1** : il applique une charge horizontale répartie de $300\,\mathrm{N\,m^{-1}}$ sur la lisse supérieure, qui sert de main courante. Le mode 2 applique une force ponctuelle de $300\,\mathrm N$, alors que la résultante de la charge répartie sur 3 m vaut $300\times 3=900\,\mathrm N$. Le mode 3 charge la lisse intermédiaire et le mode 4 un élément vertical : les modes 2, 3 et 4 sont donc écartés.

### Q1.7

> [!INDICATION]
> Compare la direction de l'effort à l'axe d'un montant. Demande-toi si l'effort exercé en hauteur crée un moment autour du pied encastré.

#### Solution

Les montants sont encastrés en pied. La charge horizontale transmise par la lisse supérieure est perpendiculaire à leur axe vertical et produit un moment de flexion au pied. La sollicitation demandée est la **flexion simple**.

> [!METHODE]
> Pour reconnaître la sollicitation, imagine l'effet sur la forme du montant. Une force transversale appliquée à distance de l'encastrement tend à courber le montant. La traction et la compression correspondent à un effort suivant son axe.

### Q1.8

> [!INDICATION]
> Exprime la contrainte maximale et la limite d'élasticité dans la même unité. Utilise le coefficient de sécurité pour déterminer la contrainte admissible avant de comparer.

#### Solution

Le DT5 donne une limite d'élasticité $R_e=150\,\mathrm{MPa}$ et une contrainte maximale de von Mises $\sigma_{\max}\approx 67{,}45\,\mathrm{MPa}$. Avec le coefficient de sécurité $s=2$, la contrainte admissible vaut $R_e/s=75\,\mathrm{MPa}$.

$$\boxed{\sigma_{\max}<\frac{R_e}{s}}$$

La condition de résistance de l'alliage d'aluminium est **respectée**. Celle de l'acier et celle du composite ont été validées lors de l'étude préliminaire.

> [!PIEGE]
> Le coefficient de sécurité réduit la contrainte admissible. Avec une simulation en pascals, divise les deux données de contrainte par un million pour obtenir leurs valeurs en mégapascals.

### Q1.9

> [!INDICATION]
> Calcule la masse de l'objet complet à partir du volume. Les deux indicateurs du matériau sont donnés par kilogramme. Comment les ramener à l'échelle du garde-corps ?

#### Solution

La masse se calcule par $m=\rho V$. Avec $V=5{,}69\times10^{-3}\,\mathrm{m^3}$ et $\rho=2\,700\,\mathrm{kg\,m^{-3}}$, la masse du garde-corps en alliage d'aluminium vaut **15,4 kg** au dixième près. On multiplie cette masse par l'énergie primaire massique ($200\,\mathrm{MJ\,kg^{-1}}$) et par l'empreinte massique ($13$ kg de CO₂ par kg de matériau).

| Solution | Masse du garde-corps | Énergie de production primaire | Empreinte de production primaire |
| --- | ---: | ---: | ---: |
| Acier | 38 kg | 1 026 MJ | 72,2 kg de CO₂ |
| Alliage d'aluminium | 15,4 kg | 3 080 MJ | 200,2 kg de CO₂ |
| Composite verre-polyester | 12,6 kg | 2 016 MJ | 126 kg de CO₂ |

Pour les deux indicateurs de production primaire, **l'acier a l'impact le plus faible, suivi du composite, puis de l'alliage d'aluminium**.

> [!METHODE]
> Les indicateurs du tableau s'appliquent à la production primaire. Un matériau très énergivore par kilogramme peut donner un garde-corps léger. Pour comparer les deux effets, ramène chaque indicateur à l'objet complet.

### Q1.10

> [!INDICATION]
> Utilise d'abord la résistance et la masse pour déterminer quelles solutions peuvent être retenues. Applique ensuite le critère environnemental aux solutions admissibles.

#### Solution

Les trois solutions respectent l'exigence de résistance. Le cahier des charges demande une masse strictement inférieure à 20 kg. Les 38 kg de l'acier écartent cette solution. L'alliage d'aluminium et le composite satisfont le critère de masse. Parmi ces deux solutions, le composite demande moins d'énergie primaire et présente une empreinte CO₂ plus faible. **On retient le composite verre-polyester.**

### Étude 3 — La température de fonctionnement des équipements d'une station fixe est-elle garantie toute l'année ?

**Rappels de cours** — En conduction à travers plusieurs couches traversées successivement, les résistances surfaciques s'additionnent. Pour une paroi de surface $S$, le quotient $\Delta T/R$ donne la puissance perdue par mètre carré. Le bilan d'une pièce inclut également les échanges d'air et les sources de chaleur intérieures.

### Q1.11

> [!INDICATION]
> Convertis l'épaisseur en mètres avant de la diviser par la conductivité. Compte toutes les couches que la chaleur traverse successivement.

#### Solution

Pour une couche homogène, $R=e/\lambda$. Avec une épaisseur de $40\times10^{-3}\,\mathrm m$ et une conductivité de $0{,}035\,\mathrm{W\,m^{-1}\,K^{-1}}$, le polystyrène extrudé donne

$$\boxed{R_{\text{polystyrène}}\approx 1{,}143\,\mathrm{m^2\,K\,W^{-1}}}$$

On additionne les résistances des couches successives, soit $6{,}5\times10^{-3}$ pour chacun des deux parements, $1{,}143$ pour le polystyrène et $27{,}7\times10^{-3}$ pour le contreplaqué dans la même unité.

$$\boxed{R_{\mathrm{mp}}\approx 1{,}184\,\mathrm{m^2\,K\,W^{-1}}}$$

### Q1.12

> [!INDICATION]
> Pour les murs, multiplie le périmètre au sol par la hauteur. Pour le plafond, utilise la longueur et la largeur du local.

> [!INDICATION]
> Sur l'abaque, pars de l'écart de température et utilise la résistance imposée dans cette question. Lis une puissance pour chacune des surfaces avant d'intégrer le plancher.

#### Solution

Avec une longueur de 3 m, une largeur de 2 m et une hauteur de 2,4 m, $S_{\text{murs}}=2(3+2)\times2{,}4$ et $S_{\text{plafond}}=3\times2$. La porte est incluse dans la surface des murs, car elle a la même composition. L'écart entre 21 °C et −10 °C vaut 31 K.

$$\boxed{S_{\text{murs}}=24\,\mathrm{m^2}}$$

$$\boxed{S_{\text{plafond}}=6\,\mathrm{m^2}}$$

Avec la résistance surfacique imposée de $1{,}2\,\mathrm{m^2\,K\,W^{-1}}$, on reporte $\Delta T=31\,\mathrm K$ jusqu'à la droite de résistance, puis on remonte verticalement jusqu'à la droite de la surface considérée. On lit le flux en watts sur l'axe vertical en reportant le point horizontalement. On retrouve les lectures de l'abaque avec $\phi=S\Delta T/R$, où $R=1{,}2\,\mathrm{m^2\,K\,W^{-1}}$ est la valeur imposée, et non le $R_{\mathrm{mp}}\approx 1{,}184$ calculé à la question précédente.

$$\boxed{\phi_{\text{murs}}=620\,\mathrm W}$$

$$\boxed{\phi_{\text{plafond}}=155\,\mathrm W}$$

En ajoutant les 90 W du plancher aux pertes des murs et du plafond, on obtient

$$\boxed{\phi_{\text{local}}=865\,\mathrm W}$$

> [!PIEGE]
> Pour la lecture de l'abaque, le sujet fixe une résistance de calcul de 1,2 m²·K/W. Un écart de 31 °C a la même valeur numérique que 31 K. Le flux total est une puissance exprimée en watts.

### Q1.13

> [!INDICATION]
> Écris le rendement comme rapport entre la puissance utile et celle qui est absorbée. Une fois la puissance utile isolée, fais le bilan de puissance.

#### Solution

Le rendement vérifie $\eta=P_{\mathrm u}/P_{\mathrm a}$. Avec $\eta=0{,}8$ et $P_{\mathrm a}=1\,525\,\mathrm W$, le produit $\eta P_{\mathrm a}$ donne

$$\boxed{P_{\mathrm u}=1\,220\,\mathrm W}$$

La puissance perdue est la différence $P_{\mathrm a}-P_{\mathrm u}$.

$$\boxed{P_{\text{perdue}}=305\,\mathrm W}$$

### Q1.14

> [!INDICATION]
> Recense uniquement les puissances dissipées sous forme de chaleur dans le local. Pour les pompes, utilise le bilan de la question précédente.

#### Solution

Le flux thermique d'origine électrique additionne les 305 W dissipés par les pompes et les 385 W dissipés par les autres appareils.

$$\boxed{\phi_{\text{élec}}=690\,\mathrm W}$$

### Q1.15

> [!INDICATION]
> Dans le bilan en régime permanent, mets les apports d'un côté et les déperditions de l'autre. Isole ensuite la puissance fournie par la PAC.

#### Solution

En régime permanent, le chauffage compense les déperditions à travers les parois et celles dues au renouvellement d'air, après déduction des apports électriques. La puissance requise vaut $P_{\text{chauffage}}=\phi_{\text{local}}+\phi_{\text{air}}-\phi_{\text{élec}}$. Avec 865 W, 475 W et 690 W respectivement, on obtient

$$\boxed{P_{\text{chauffage}}=650\,\mathrm W}$$

> [!METHODE]
> Un bilan en régime permanent traduit l'absence d'accumulation d'énergie dans le local. En hiver, les appareils dissipent de la chaleur et diminuent la puissance que la PAC doit fournir. Le renouvellement d'air ajoute une perte.

### Q1.16

> [!INDICATION]
> Dans le DT7, cherche les puissances utiles disponibles pour les conditions de l'étude. Compare-les aux besoins de chauffage et de refroidissement dans la même unité.

#### Solution

À −10 °C, la PAC restitue jusqu'à $2{,}3\,\mathrm{kW}$ en chauffage, pour un besoin de $0{,}650\,\mathrm{kW}$. En refroidissement, elle peut extraire jusqu'à $3{,}6\,\mathrm{kW}$, pour un besoin maximal de $1{,}635\,\mathrm{kW}$. **Dans les conditions étudiées, elle permet de maintenir le local à environ 21 °C dans les deux modes.**

> [!PIEGE]
> Dans la fiche constructeur, distingue puissance restituée et puissance absorbée. Pour comparer à un besoin de chaleur ou de froid, prends la puissance utile du bon mode et, en chauffage, de la bonne température extérieure.

### Étude 4 — L'appareil de mesure de la teneur en SO₂ respecte-t-il les contraintes de précision et d'affichage du résultat de la mesure ?

L'air est acheminé par les vannes jusqu'à la chambre d'analyse. Après conversion de la mesure en tension, le CAN représente cette tension par un entier. Ensuite, la carte transmet des caractères à l'afficheur. **Rappel de cours** — Un code binaire sur $n$ bits peut représenter $2^n$ valeurs distinctes. Un octet peut encoder un caractère ASCII, y compris un séparateur décimal.

### Q1.17

> [!INDICATION]
> Sur DR5, suis le trajet indiqué de l'échantillon. Pour chacune des vannes V2 et V3, repère le port d'entrée associé au port commun AB, puis consulte le mode de commande.

#### Solution

Sur DR5, le parcours de l'échantillon passe de B vers AB dans V3, puis de A vers AB dans V2. D'après la convention de commande donnée, V2 doit être active et V3 au repos. La ligne à compléter est donc **V1 = 0, V2 = 1, V3 = 0, V4 = 0**, dans cet ordre.

> [!METHODE]
> Sur le schéma, commence par repérer les lettres des ports. AB est commun aux deux positions. Le tableau de commande associe chaque trajet possible à une tension de bobine, puis à un état logique.

### Q1.18

> [!INDICATION]
> Lis les quatre commandes durant l'injection d'air zéro, puis durant celle du gaz étalon. Cherche la procédure dont les deux lignes correspondent à ces états.

#### Solution

Sur le chronogramme, pendant l'injection d'air zéro, V2, V3 et V4 sont à 1 et V1 reste à 0 ; pendant l'injection du gaz étalon, toutes les vannes sont à 0. Ces états sont ceux de la procédure automatique :

| Phase | V1 | V2 | V3 | V4 |
| --- | ---: | ---: | ---: | ---: |
| Injection d'air zéro | 0 | 1 | 1 | 1 |
| Injection du gaz étalon | 0 | 0 | 0 | 0 |

Le calibrage a donc été **automatique**. La procédure manuelle ne convient pas : elle impose V1 = 1 pendant le gaz étalon et V4 = 0 pendant l'air zéro.

### Q1.19

> [!INDICATION]
> Isole sur le chronogramme la durée d'admission d'air extérieur. Exprime cette durée dans une unité compatible avec le débit volumique.

#### Solution

La pompe prélève l'air extérieur durant $8{,}25\,\mathrm s$, avec un débit de $2\,\mathrm{L\,min^{-1}}$. Le volume vaut $V=Qt$ avec $t$ en minutes, ce qui donne $2\times 8{,}25/60=0{,}275\,\mathrm L$.

$$\boxed{V=275\,\mathrm{mL}}$$

### Q1.20

> [!INDICATION]
> Relève dans DT8 le seuil d'alerte du SO₂. Vérifie où il se situe par rapport aux bornes du réglage de l'analyseur.

#### Solution

Le DT8 fixe le seuil d'alerte pour le SO₂ à $500\,\mathrm{\mu g\,m^{-3}}$ en moyenne horaire pendant trois heures consécutives. Cette concentration appartient à la plage de mesure de 0 à $524\,\mathrm{\mu g\,m^{-3}}$. **Le réglage permet de mesurer une teneur atteignant le seuil d'alerte.**

### Q1.21

> [!INDICATION]
> Compte les combinaisons binaires possibles. Si les codes extrêmes représentent les deux bornes de la plage, combien d'intervalles les séparent ?

#### Solution

Un CAN à 12 bits produit $2^{12}$ codes, du code 0 au code 4095.

$$\boxed{N=4\,096}$$

En faisant correspondre les codes extrêmes aux deux bornes de la plage de mesure, le pas de quantification est $524/(4\,096-1)$ en µg/m³.

$$\boxed{q\approx 0{,}128\,\mathrm{\mu g\,m^{-3}}}$$

> [!PIEGE]
> Le pas de quantification mesure l'écart de concentration entre deux codes voisins. L'exactitude de l'ensemble de l'analyseur dépend aussi du capteur et du calibrage. Avec la convention qui divise l'étendue par le nombre de codes, le résultat arrondi au millième est identique.

### Q1.22

> [!INDICATION]
> Transforme d'abord le numéro du code en concentration massique avec le pas du CAN. Pour passer en ppb, utilise la correspondance entre les deux pleines échelles.

#### Solution

Le code 271 représente une concentration massique $C_m=271q$. En conservant le pas non arrondi, on obtient

$$\boxed{C_m\approx34{,}68\,\mathrm{\mu g\,m^{-3}}}$$

La pleine échelle de $524\,\mathrm{\mu g\,m^{-3}}$ correspond à $200\,\mathrm{ppb}$. Par proportionnalité, $C_{\mathrm{ppb}}=C_m\times200/524$ avec $C_m$ exprimée en µg/m³.

$$\boxed{C_{\mathrm{ppb}}\approx13{,}2\,\mathrm{ppb}}$$

### Q1.23

> [!INDICATION]
> Repère le début et la fin de chaque groupe transmis. Isole les huit bits de données entre Start et Stop.

> [!INDICATION]
> Vérifie quel bit arrive en premier, puis regroupe les bits par paquets de quatre après les avoir rangés du poids fort au poids faible. Utilise DT10 pour obtenir le caractère.

#### Solution

Pour chaque octet, on écarte les bits Start et Stop, puis on lit les huit bits de données. Le bit de poids faible est transmis en premier. On réécrit donc les bits de B7 à B0 pour lire le code en hexadécimal, puis on utilise la table ASCII du DT10.

| Octet | B7 à B0 | Hexadécimal | Caractère |
| --- | --- | --- | --- |
| 4 | $00110001$ | $\mathtt{31}$ | 1 |
| 3 | $00110011$ | $\mathtt{33}$ | 3 |
| 2 | $00101110$ | $\mathtt{2E}$ | point |
| 1 | $00110010$ | $\mathtt{32}$ | 2 |

L'extrait porte sur les octets 4 à 1, l'octet 5 étant donné égal à zéro. La chaîne affichée est **`13.2`**, soit **13,2 ppb**.

> [!METHODE]
> Pour vérifier ton décodage, retrouve le code ASCII de chaque caractère obtenu, puis réécris ses huit bits du poids faible au poids fort. Cette lecture inverse doit reproduire le signal entre Start et Stop.

### Q1.24

> [!INDICATION]
> Reprends le cahier des charges ligne par ligne. À quelle valeur mesurée, calculée ou décodée peux-tu associer chacune des exigences ?

#### Solution

La plage de mesure atteint $524\,\mathrm{\mu g\,m^{-3}}$, au-delà du seuil de $500\,\mathrm{\mu g\,m^{-3}}$. La résolution est d'environ $0{,}128\,\mathrm{\mu g\,m^{-3}}$, inférieure au pas maximal de $0{,}15\,\mathrm{\mu g\,m^{-3}}$. Le volume prélevé est de 275 mL pour un minimum de 250 mL, et le résultat est affiché en ppb avec une décimale. **L'analyseur satisfait les quatre exigences vérifiées.**

## Partie 2 — La capture des particules PM10

**Rappels de cours** — Pour une rotation d'angle $\theta$ mesuré en radians, la longueur de l'arc au rayon $R$ est $R\theta$. Pour un tour, elle vaut $2\pi R$. Sans glissement, cette longueur est aussi celle du ruban qui défile. Repère dans chaque question si la rotation concerne le galet ou la bobine.

### Q2.1

> [!INDICATION]
> Dessine les deux dépôts extrêmes sur la longueur utilisable. Calcule la distance disponible entre leurs centres en gardant leur contour à l'intérieur de la zone.

> [!INDICATION]
> Compte les intervalles de longueur 22 mm que tu peux placer dans cette distance. Une rangée de trois dépôts a combien d'intervalles entre les centres ?

#### Solution

La longueur utile du ruban est $L_{\mathrm u}=30-0{,}60=29{,}4\,\mathrm m$. Les dépôts ont un diamètre de 10 mm. En laissant un rayon à chacune des deux extrémités de la longueur utile, la distance maximale entre le premier et le dernier centre est $29{,}4-0{,}010=29{,}39\,\mathrm m$. Avec un entraxe de $0{,}022\,\mathrm m$, le nombre maximal d'intervalles vaut $\lfloor29{,}39/0{,}022\rfloor=1\,335$.

$$\boxed{N_{\text{mesures}}=1\,336}$$

Une mesure occupant 24 h, le ruban dure 1 336 jours, soit **environ 3,66 ans** sur la base de 365 jours par an.

### Q2.2

> [!INDICATION]
> Écris la vitesse tangentielle de chacune des deux poulies. Que devient le rapport des vitesses de rotation quand la courroie impose la même vitesse tangentielle ?

#### Solution

La courroie crantée impose la même vitesse tangentielle aux deux poulies. On a donc $d_1N_{1/0}=d_2N_{3/0}$, la poulie 2 étant solidaire de la bobine réceptrice. Le rapport des diamètres vaut $d_1/d_2=20/40$ et $N_{1/0}=1{,}8\,\mathrm{tr\,min^{-1}}$.

$$\boxed{N_{3/0}=0{,}9\,\mathrm{tr\,min^{-1}}}$$

### Q2.3

> [!INDICATION]
> Passe des tours par minute aux radians par seconde. Avec la même vitesse de rotation de la bobine, repère à quel rayon correspond chacune des vitesses extrêmes.

#### Solution

La vitesse d'avance est $V=(\pi/30)N_{3/0}r$, avec $N_{3/0}$ en tours par minute. Elle croît avec le rayon d'enroulement $r$. En prenant successivement 40 mm et 65 mm, on trouve

$$\boxed{V_{\min}\approx3{,}8\,\mathrm{mm\,s^{-1}}}$$

$$\boxed{V_{\max}\approx6{,}1\,\mathrm{mm\,s^{-1}}}$$

> [!METHODE]
> Pour une rotation d'un tour, le ruban avance d'une circonférence de la bobine. Comme cette circonférence augmente pendant l'enroulement, une temporisation fixe du moteur donnerait des avances différentes au début et à la fin du ruban.

### Q2.4

> [!INDICATION]
> Compare le rayon du galet à celui de la bobine au cours des mesures. À quel endroit une même rotation représente-t-elle toujours la même longueur de ruban ?

#### Solution

Le nombre d'impulsions du codeur incrémental est proportionnel à l'angle parcouru. Sans glissement, le déplacement du ruban vaut $d=R\theta$ pour un angle $\theta$ en radians. **Placé sur le galet de rayon constant, le codeur mesure le déplacement indépendamment du rayon d'enroulement sur la bobine.** Le mécanisme peut ainsi arrêter l'avance au nombre d'impulsions voulu.

### Q2.5

> [!INDICATION]
> Convertis le nombre d'impulsions en fraction de tour. Calcule l'arc de cercle balayé à la surface du galet pendant cette fraction de tour.

#### Solution

Le codeur émet 180 impulsions par tour. Les 63 impulsions correspondent à $n=63/180=0{,}35$ tour du galet. Sans glissement, la longueur parcourue vaut $d_{\text{th}}=2\pi Rn$, avec $R=10\,\mathrm{mm}$.

$$\boxed{d_{\text{th}}\approx22{,}0\,\mathrm{mm}}$$

> [!METHODE]
> Un tour du galet correspond à 180 impulsions et à une longueur de ruban égale à sa circonférence. Le quotient de cette circonférence par 180 donne directement le déplacement associé à une impulsion.

### Q2.6

> [!INDICATION]
> Calcule l'écart absolu entre la mesure et la longueur théorique avant de le rapporter à la valeur de référence. Garde les chiffres du calcul de longueur jusqu'au résultat final.

#### Solution

On rapporte l'écart absolu à la valeur théorique. Pour $d_{\text{réel}}=22{,}5\,\mathrm{mm}$ et $d_{\text{th}}=7\pi\,\mathrm{mm}$, le rapport $\lvert d_{\text{réel}}-d_{\text{th}}\rvert/d_{\text{th}}$ donne

$$\boxed{\varepsilon\approx 2{,}3\,\%}$$

> [!PIEGE]
> Dans un écart relatif, le dénominateur est la valeur de référence, ici la longueur théorique. Pour vérifier la conformité en Q2.7, l'intervalle de tolérance est centré sur la longueur nominale donnée par le cahier des charges.

### Q2.7

> [!INDICATION]
> Vérifie séparément la capacité, l'autonomie et l'entraxe. Transforme la tolérance relative du cahier des charges en limites de longueur, puis situe la mesure dans l'intervalle.

#### Solution

À l'entraxe nominal de 22 mm, le ruban permet **1 336 mesures**, au-delà des 1 200 exigées, et dure **environ 3,66 ans**, au-delà des trois ans demandés. Le codeur sur le galet permet de contrôler l'avance malgré la variation du rayon de la bobine. Le déplacement mesuré de 22,5 mm appartient à la plage autorisée de 20,9 à 23,1 mm autour de 22 mm. **La capacité calculée et l'avance mesurée satisfont le cahier des charges.**

## Bilan

Pour justifier une conclusion technique, reprends chaque exigence, donne la valeur obtenue et compare-la au seuil ou à l'intervalle du cahier des charges. L'étude conclut en faveur du garde-corps composite, de la pompe à chaleur dans les conditions étudiées, de l'analyseur de SO₂ et du système de capture des PM10. Il reste à vérifier les missions de prévision et d'assistance pour conclure sur la protection de la santé publique.

- **Transférer les méthodes de calcul.** Reprends Q1.8–Q1.10 pour comparer des solutions, Q1.11–Q1.16 pour établir un bilan thermique, et Q2.2–Q2.5 pour relier rotation et longueur parcourue.
- **Revoir les conventions de lecture.** En Q1.4, la décision dépend de la chronologie des dépassements. En Q1.23, le poids attribué à chaque bit dépend de l'ordre de transmission.
- **Justifier l'autonomie et la tolérance.** En Q2.1, le nombre de dépôts diffère du nombre d'intervalles. En Q2.7, une longueur acceptable se vérifie par rapport aux limites calculées à partir de l'entraxe nominal.
