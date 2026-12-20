# Bac technologique STI2D — Enseignements technologiques transversaux - Bac STI2D - Métropole septembre 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commits/master/2018/bac-technologique/bac-technologique_sti2d_enseignements-technologiques-transversaux---bac-sti2d---metropole-septembre-2018_2018/guide.md) |

## Présentation du sujet

L'épreuve 18ET2DMLR3 dure quatre heures. Elle comporte 29 questions et deux parties indépendantes. La première étudie l'écoconception de la Glazboard (Q1.1 à Q1.5). La seconde prend pour exemple la rénovation du musée de Paimpont. Elle aborde la gestion du flux de visiteurs (Q2.1 à Q2.10), le chauffage des bâtiments publics (Q2.11 à Q2.18), puis la déformation et le renforcement des planchers (Q2.19 à Q2.24).

Suivre la répartition du sujet donne environ une heure pour le paddle et trois heures pour le bâtiment. Dans la seconde partie, les calculs d'adresses, d'apports thermiques et de flèches sont accessibles dès que les données sont repérées. Les questions sur la monotone et le plancher sous-tendu demandent de rapprocher plusieurs documents. Garder quelques minutes pour vérifier les unités et les réponses des DR1 à DR9, à remettre avec la copie.

## Partie 1 — Stand up paddle

L'analyse du cycle de vie étudie les impacts depuis les matières premières jusqu'à la fin de vie. Un radar présente plusieurs indicateurs sur des axes distincts. Sur chaque axe du graphique du sujet, l'éloignement du centre indique un impact plus élevé.

La **masse volumique** relie la masse au volume. Avec une masse volumique en kg/m³ et un volume en m³, le produit donne des kg. Les limites de masse et de volume peuvent intervenir séparément dans un problème de chargement.

### Q1.1

> [!INDICATION]
> Suivre le trajet de chaque constituant sur le DT1. Distinguer la matière d'origine, sa transformation pour la planche et son traitement une fois la planche démontée.

#### Solution

À reporter dans les cases du DR1 pour la Glazboard.

| Étape | Contenu |
| --- | --- |
| Matières premières | Bois pour les fibres de cellulose, lin pour les fibres de la peau, végétaux et pétrole pour la résine partiellement biosourcée, pétrole pour la mousse de polystyrène. Le DT1 situe la filière cellulose en Europe et les filières lin, résine et mousse en France. |
| Fabrication | Planche fabriquée en France, avec une âme en fibres de cellulose, une peau en fibres de lin et résine époxy à 50 % d'origine végétale, et un noyau en PSE. |
| Distribution | Europe. |
| Utilisation | Impact nul dans le périmètre du diagramme. |
| Fin de vie | Séparation des constituants, compostage du lin et de la cellulose, recyclage du PSE. |

> [!METHODE]
> Pour remplir un cycle de vie, partir du constituant posé sur le produit puis remonter jusqu'à sa matière première. Traiter la distribution et la fin de vie comme des étapes distinctes, même si les deux comportent du transport.

### Q1.2

> [!INDICATION]
> Comparer les tracés sur chaque rayon du radar. Repérer le critère pour lequel l'écart est dans l'autre sens.

> [!INDICATION]
> Relier l'origine agricole des fibres de lin aux éléments nutritifs dont parle le DT2.

#### Solution

Le tracé du lin est plus proche du centre du radar pour huit des neuf critères, notamment le réchauffement de la planète et l'acidification. Sur l'axe de l'eutrophisation, le tracé du lin dépasse celui du verre. **Les fibres de lin sont donc préférables au regard de la plupart des impacts représentés.**

Les fibres proviennent de la tige du lin cultivé. Des éléments nutritifs apportés à la culture, notamment l'azote des fertilisants, peuvent être entraînés vers les eaux par ruissellement ou lessivage. Cet enrichissement favorise la prolifération des algues et explique l'impact élevé sur l'eutrophisation.

> [!PIEGE]
> Chaque rayon représente un impact différent. Lire les tracés critère par critère. Un score environnemental unique demanderait une pondération explicite.

### Q1.3

> [!INDICATION]
> Déterminer, dans chaque cas, quelle limite est atteinte en premier, la charge utile du camion ou le volume de la caisse.

> [!INDICATION]
> Calculer la masse de PSE correspondant à la caisse pleine. Si elle dépasse la charge utile, calculer le volume correspondant à la masse maximale autorisée.

#### Solution

Pour une masse volumique $\rho$ et un volume chargé $V$, la masse transportée s'obtient par la relation suivante.

$$m = \rho V$$

Le PSE non compacté occupe les 92 m³ du camion pour une masse de $16\times92$ kg. Pour le PSE broyé et compacté, la charge utile de 24 t est atteinte avec le volume suivant.

$$V = \frac{m}{\rho}$$

À reporter dans le DR2.

| Forme du PSE | Masse du chargement | Volume du chargement |
| --- | ---: | ---: |
| Non compacté | 1 472 kg | 92 m³ |
| Broyé et compacté | 24 000 kg | 80 m³ |

**Le broyage-compactage est avantageux.** Il permet d'emporter environ 16 fois plus de PSE par camion plein, ce qui réduit le nombre de trajets pour une même masse à collecter.

On peut vérifier le facteur limitant en comparant directement la masse d'une caisse pleine à la charge utile maximale $m_{\mathrm{utile}}$.

$$m_{\mathrm{charge}}=\min(\rho V_{\mathrm{caisse}},m_{\mathrm{utile}})$$

À 16 kg/m³, le volume limite le chargement. À 300 kg/m³, remplir les 92 m³ donnerait 27 600 kg, ce qui dépasse les 24 000 kg autorisés.

### Q1.4

> [!INDICATION]
> Ramener l'équivalence à une tonne transportée sur un kilomètre. Refaire le calcul pour chaque tronçon avec la masse et la distance correspondantes.

#### Solution

Le coefficient de transport est de $0{,}0125$ tep par tonne pour 50 km. Ramené à la tonne-kilomètre, ce coefficient vaut $k = 0{,}0125/50$, et l'énergie équivalente du transport d'une masse $m$ sur une distance $d$ vaut

$$E = kmd$$

$$k = 2{,}50\times10^{-4}\ \mathrm{tep}/(\mathrm{t}\cdot\mathrm{km})$$

Pour 24 t parcourant 400 km, puis 20 t parcourant 650 km, on calcule les deux contributions.

$$E_{\mathrm{tri\to recycleur}} = 2{,}40\ \mathrm{tep}$$

$$E_{\mathrm{recycleur\to usine}} = 3{,}25\ \mathrm{tep}$$

$$\boxed{E_{\mathrm{transport}} = 5{,}65\ \mathrm{tep}}$$

> [!METHODE]
> Dans un calcul de transport, passer par la tonne-kilomètre permet de vérifier d'un coup le rôle de la distance, du chargement et des unités. Additionner ensuite les contributions calculées avec leur chargement propre.

### Q1.5

> [!INDICATION]
> Confronter les avantages des matériaux et du traitement en fin de vie aux effets du transport et de la culture. Délimiter ce que cette étude permet de valider par rapport à l'objectif de performance.

#### Solution

**La Glazboard présente un intérêt environnemental pour les constituants étudiés.** Le lin réduit la plupart des impacts associés au renfort, la résine est partiellement biosourcée et le tri en fin de vie permet le compostage des fibres et le recyclage du PSE. Le compactage améliore le remplissage des camions de collecte. Le bilan reste à apprécier en tenant compte de l'eutrophisation liée à la culture et de l'énergie consommée par le transport. La validation des performances nautiques relève des essais de la planche.

## Partie 2 — Bâtiment éco-durable

**Gestion du flux de visiteurs**

Le ticket encode un numéro que la borne peut lire. Les informations de vente et de fréquentation circulent ensuite entre les postes et l'écran. Le DT4 décrit les actions possibles, tandis que le DR5 donne les exigences à satisfaire.

Une **adresse IPv4** comprend quatre octets, soit 32 bits. Le masque a des bits à 1 sur la partie réseau et à 0 sur la partie hôte. Le ET logique conserve un bit d'adresse en face d'un 1 du masque et le met à 0 en face d'un 0.

### Q2.1

> [!INDICATION]
> Repérer la règle horaire du DT4 applicable au mois d'août. Le nombre de places par séance figure dans le DT3.

> [!INDICATION]
> Écrire les premiers départs de chaque plage et compter les créneaux jusqu'au dernier horaire. Distinguer les intervalles entre départs et les départs eux-mêmes.

#### Solution

Sur une plage dont les deux bornes sont des départs, le nombre de départs est le nombre d'intervalles plus un. Avec $\Delta t$ l'intervalle entre les séances, on utilise

$$n = 1 + \frac{t_{\mathrm{dernier}}-t_{\mathrm{premier}}}{\Delta t}$$

En août, le DT4 indique une séance toutes les 20 min, entre 9 h 40 et 11 h 40 puis entre 14 h et 17 h. En comptant les départs aux deux bornes de chaque plage, les six intervalles du matin donnent sept séances et les neuf intervalles de l'après-midi donnent dix séances. Le DT3 fixe le maximum à 20 visiteurs par séance.

$$N_{\mathrm{max}} = n_{\mathrm{séances}}\,n_{\mathrm{groupe}}$$

$$\boxed{N_{\mathrm{max}} = 340\ \text{visiteurs par jour}}$$

> [!PIEGE]
> Le nombre d'intervalles sous-estime le nombre de départs lorsque l'horaire de fin est lui-même un départ. Écrire les extrémités de chaque plage sur une frise lève ce doute.

### Q2.2

> [!INDICATION]
> Associer des fonctions décrites dans le DT5 à deux difficultés concrètes du musée, comme l'enchaînement des séances ou la gestion du nombre de places. Repartir du débit calculé en Q2.1.

#### Solution

Avec jusqu'à 17 séances et 340 visiteurs par jour, **la billetterie doit gérer rapidement les entrées tout en respectant les 20 places par séance**. L'offre d'IREC est adaptée pour plusieurs raisons.

- La vente et l'impression de billets horodatés à code-barres permettent d'associer chaque visiteur à une séance, puis de contrôler son titre à la borne.
- Le suivi des billets et la comptabilisation des entrées facilitent le contrôle de la jauge par séance et la mise à jour du nombre de places disponibles.
- Le paramétrage des droits et la traçabilité des opérations de caisse répondent aux besoins de gestion du personnel. Le DT3 prévoit aussi l'installation et la maintenance du matériel par IREC.

### Q2.3

> [!INDICATION]
> Examiner les caractères qui entourent le numéro sur le ticket. Chercher dans le DT7 le type de code qui utilise ces marqueurs.

#### Solution

Le numéro `351010036352` est encadré par deux astérisques sous les barres du DT6. Le DT7 attribue ces caractères de début et de fin au **Code 39**, compatible avec une suite de chiffres de longueur variable. Chaque symbole se lit en cinq barres et quatre espaces. Les autres codes du DT7 ne décrivent pas de délimiteurs « * », et un code EAN compte 13 chiffres avec sa clé de contrôle, alors que le ticket en porte 12.

> [!METHODE]
> Plusieurs familles peuvent coder un numéro. Pour les identifier, privilégier une signature du motif, telle que ses caractères de début et de fin ou le nombre d'éléments par symbole.

### Q2.4

> [!INDICATION]
> Partir du premier symbole, déjà renseigné dans le tableau. Lire chaque motif en alternant noir et blanc et distinguer le séparateur du symbole qui suit.

> [!INDICATION]
> Vérifier que le motif lu comporte neuf éléments, dont trois larges. Se servir des répétitions du même chiffre pour contrôler la lecture.

#### Solution

Sur le DR3, lire les cinq barres noires et les quatre espaces blancs de chaque symbole, à partir de sa première barre noire. La bande blanche étroite entre deux symboles sert de séparateur. Avec `E` pour étroite et `L` pour large, les séquences à reporter sont les suivantes.

| Chiffre | Neuf éléments dans l'ordre |
| --- | --- |
| 3 | **LELLEEEEE** |
| 5 | **LEELLEEEE** |

On peut se caler sur l'astérisque initial `ELEELELEE`, puis passer l'espace de séparation. Les motifs se vérifient en retrouvant le même chiffre plus loin sur le ticket et en contrôlant que chacun comporte bien trois éléments larges.

### Q2.5

> [!INDICATION]
> Exprimer en millimètres la distance au capteur et la hauteur du code. Avec un centrage, répartir la hauteur de part et d'autre de l'ordonnée zéro.

> [!INDICATION]
> Placer le segment représentant le code sur le DR4. Examiner sa position et sa marge par rapport à chacun des champs de détection.

#### Solution

Pour une distance de 70 mm et une hauteur de 20 mm centrée, le ticket occupe sur le DR4 le segment vertical d'ordonnées −10 à +10 mm à l'abscisse 70 mm. Ce segment se situe **sur le bord du champ de lecture à 0,2 mm**, alors qu'il est à l'intérieur du champ à 0,3 mm. Avec des bandes de 0,2 mm, un léger rapprochement du ticket peut empêcher la lecture et donc l'ouverture automatique du portail.

> [!METHODE]
> La zone de lecture dépend à la fois de la distance et de la position verticale. Tester le segment entier à la distance imposée, puis apprécier la marge de placement du ticket.

### Q2.6

> [!INDICATION]
> Chercher l'exigence qui décrit l'information reçue par le visiteur. S'aider du rôle de l'écran indiqué dans le diagramme des cas d'utilisation.

#### Solution

Sur le DR5, entourer en bleu **« Avertir de l'état des séances »**, identifiant **25.2.1.1**, en haut à droite. L'écran fournit aux visiteurs une information visuelle sur les places disponibles en temps réel.

> [!METHODE]
> Dans un diagramme d'exigences, la fonction visible par l'usager et le moyen de communication peuvent figurer dans des cases voisines. Le verbe de la case et son texte permettent de sélectionner la bonne exigence.

### Q2.7

> [!INDICATION]
> Identifier qui met à jour les données de fréquentation et qui les consulte. Pour la classe historique, observer le premier octet de l'adresse fournie.

#### Solution

Le réseau local commun permet aux postes de la billetterie, du directeur et de l'accueil de partager les données de fréquentation et d'alimenter l'écran en temps réel avec les horaires et les places restantes. Le premier octet de l'adresse vaut 192, dans l'intervalle de 192 à 223 qui définit la **classe C**. Le masque fourni fixe ici un préfixe de 25 bits.

### Q2.8

> [!INDICATION]
> Relever l'adresse auprès du directeur sur le DT3. Convertir chaque octet indépendamment, en utilisant les poids de 128 à 1.

> [!INDICATION]
> Aligner les deux écritures binaires et appliquer le ET colonne par colonne. Reconvertir le résultat en décimal pour le comparer à l'adresse du réseau.

#### Solution

Le DT3 donne `192.168.150.201` pour le poste du directeur. Le ET bit à bit avec le masque conserve les bits de réseau et met à zéro les bits d'hôte.

```text
IP directeur     11000000.10101000.10010110.11001001
Masque           11111111.11111111.11111111.10000000
Résultat du ET   11000000.10101000.10010110.10000000
```

Le résultat se lit **192.168.150.128**, l'adresse du réseau donné. L'adresse du directeur est une adresse d'hôte de ce réseau.

Par exemple, la conversion du dernier octet de l'adresse du directeur repose sur cette décomposition.

$$201 = 128+64+8+1$$

Le masque conserve uniquement le bit de poids 128 dans ce dernier octet. Les trois premiers octets sont conservés en entier.

### Q2.9

> [!INDICATION]
> Compter les bits laissés aux hôtes par le masque, puis penser aux deux combinaisons réservées. Choisir des adresses différentes pour chacun des appareils.

#### Solution

Le masque /25 laisse 7 bits d'hôte. Les combinaisons entièrement à zéro et entièrement à un donnent respectivement l'adresse de réseau et l'adresse de diffusion.

$$N_{\mathrm{hôtes}} = 2^{32-25}-2$$

$$\boxed{N_{\mathrm{hôtes}} = 126}$$

La plage des adresses d'hôte va de `192.168.150.129` à `192.168.150.254`. Si elles sont libres, on peut affecter **192.168.150.202** au poste de billetterie, **192.168.150.203** au poste d'accueil de l'office de tourisme et **192.168.150.204** à l'écran, tous avec le masque fourni.

> [!PIEGE]
> La taille d'un bloc d'adresses compte aussi l'identifiant du réseau et l'adresse de diffusion. Vérifier, pour chaque équipement, que l'adresse choisie est un hôte du bloc et qu'elle est disponible.

### Q2.10

> [!INDICATION]
> Suivre le parcours d'un visiteur depuis l'achat jusqu'à l'entrée dans la salle. Relier chaque équipement à une action ou à une information sur ce parcours.

#### Solution

**Les équipements répondent au besoin de gestion du flux.** La borne lit le billet et permet d'autoriser l'accès dans les cinq minutes qui précèdent la bonne séance. La billetterie gère les ventes et la jauge de 20 visiteurs par séance. Les postes du directeur et de l'accueil consultent la fréquentation. L'écran informe le public sur les séances et les places disponibles. Le personnel conserve la commande prioritaire du portail.

## Étude du confort thermique

On estime d'abord les apports et le besoin annuel du musée, puis on exploite les études de l'ensemble des bâtiments pour choisir la chaufferie.

À puissance constante, **l'énergie** s'obtient en multipliant la puissance par la durée. Des watts multipliés par des heures donnent des wattheures. Le kWh vaut 1 000 Wh. Le rendement s'applique entre deux énergies exprimées dans la même unité. La puissance maximale et le seuil de modulation se lisent ensuite en kW sur la monotone.

### Q2.11

> [!INDICATION]
> Calculer la durée de fonctionnement journalière du vidéoprojecteur en intégrant les deux quarts d'heure. Conserver la fraction de jours ouverts jusqu'à l'application numérique.

> [!INDICATION]
> Compléter la colonne « Matériel » d'avril avant de la sommer. Pour comparer les locaux, tenir aussi compte de l'éclairage.

#### Solution

La durée journalière de fonctionnement est de 5,5 h, les 15 min avant l'ouverture et les 15 min après la fermeture s'ajoutant aux 5 h d'ouverture. Le nombre moyen de jours ouverts en avril vaut $30\times6/7$, soit environ 25,71 jours. Pour un vidéoprojecteur de puissance $P$, l'énergie est donnée par

$$E_{\mathrm{vidéo}} = P\,t_{\mathrm{jour}}\,N_{\mathrm{jours}}$$

$$E_{\mathrm{vidéo}} = 250\times5{,}5\times\frac{180}{7}\ \mathrm{Wh}$$

$$\boxed{E_{\mathrm{vidéo}} \approx 35\,357\ \mathrm{Wh}}$$

En ajoutant les deux vidéoprojecteurs des espaces d'interprétation aux autres valeurs de la colonne « Matériel » du DT8, on obtient

$$E_{\mathrm{matériel}} = (59\,786+25\,714+25\,714+2\times35\,357+15\,429+95\,657)\ \mathrm{Wh}$$

$$\boxed{E_{\mathrm{matériel}} \approx 293\,014\ \mathrm{Wh}}$$

Matériel et éclairage réunis, **l'espace d'interprétation 2 est le plus émissif**, avec environ 313 388 Wh, devant l'administration (311 126 Wh). L'éclairage de cet espace fournit l'essentiel de l'apport, soit 278 031 Wh.

La comparaison entre les deux valeurs les plus proches s'effectue sur les sommes par local.

$$E_{\text{interprétation 2}}=(35\,357+278\,031)\ \mathrm{Wh}$$

$$E_{\mathrm{administration}}=(95\,657+215\,469)\ \mathrm{Wh}$$

L'administration émet davantage par son matériel. L'écart d'éclairage place finalement l'espace d'interprétation 2 en tête, mais de peu : sans le quart d'heure ajouté au vidéoprojecteur, l'administration passerait devant (311 126 Wh contre 310 174 Wh).

> [!PIEGE]
> Les durées de fonctionnement figurant derrière les cases renseignées du DT8 peuvent varier suivant les locaux. Utiliser les valeurs fournies pour ces cases et calculer les seules cases manquantes.

### Q2.12

> [!INDICATION]
> Dans le DT9, relever l'occupation moyenne et la durée de présence sur une journée. Réutiliser le nombre de jours d'avril donné par le tableau.

#### Solution

Pour l'espace d'interprétation 1, le DT9 donne une occupation moyenne de 10 personnes pendant 5 h par jour. Avec $P_{\mathrm{pers}}$ la puissance sensible par personne, $t_{\mathrm{ouv}}$ la durée journalière d'ouverture et $N_{\mathrm{jours}}$ le nombre moyen de jours ouverts, on obtient

$$E_{\mathrm{visiteurs}} = N_{\mathrm{pers}}\,P_{\mathrm{pers}}\,t_{\mathrm{ouv}}\,N_{\mathrm{jours}}$$

$$E_{\mathrm{visiteurs}} = 10\times108\times5\times\frac{180}{7}\ \mathrm{Wh}$$

$$\boxed{E_{\mathrm{visiteurs}} \approx 138{,}9\ \mathrm{kWh}}$$

> [!METHODE]
> Une occupation moyenne multipliée par un temps donne des personnes-heures. Multiplier par la puissance par personne donne des Wh. Ici, les quarts d'heure de fonctionnement du matériel n'augmentent pas la durée de présence des visiteurs.

### Q2.13

> [!INDICATION]
> Partager le besoin brut entre la chaleur déjà apportée aux locaux et celle qui doit venir du chauffage. Tous les termes sont exprimés par an.

#### Solution

Le chauffage fournit les besoins bruts diminués des apports du matériel, des personnes, de l'éclairage et du soleil.

$$E_{\mathrm{chauffage}} = E_{\mathrm{brut}} - E_{\mathrm{matériel}} - E_{\mathrm{personnes}} - E_{\mathrm{éclairage}} - E_{\mathrm{solaire}}$$

$$E_{\mathrm{chauffage}} = (74\,535-2\,061-3\,007-6\,886-4\,300)\ \mathrm{kWh/an}$$

$$\boxed{E_{\mathrm{chauffage}} = 58\,281\ \mathrm{kWh/an}}$$

Les apports internes réchauffent les locaux et couvrent ainsi une partie du besoin de chaleur à la température de confort.

> [!METHODE]
> Écrire le bilan dans le sens de l'équilibre thermique. La chaleur délivrée par le chauffage et les apports directement reçus dans les locaux couvrent ensemble le besoin brut.

### Q2.14

> [!INDICATION]
> Lire le sens de la chaîne énergétique du DT10. Écrire le rendement comme un rapport, puis isoler l'énergie située à l'entrée.

#### Solution

Le DT10 définit le rendement $\eta$ de la chaufferie et du réseau comme le rapport de l'énergie utile livrée à l'énergie primaire consommée. Il faut donc diviser le besoin global en chauffage et eau chaude sanitaire par ce rendement.

$$E_{\mathrm{primaire}} = \frac{E_{\mathrm{utile}}}{\eta}$$

$$E_{\mathrm{primaire}} = \frac{535\,222}{0{,}81}\ \mathrm{kWh/an}$$

$$\boxed{E_{\mathrm{primaire}} \approx 660\,768\ \mathrm{kWh/an}}$$

> [!PIEGE]
> Avec des pertes dans la chaîne, l'énergie demandée au combustible doit être supérieure à l'énergie utile. Vérifier le sens du calcul et convertir le rendement donné en pourcentage en un nombre décimal.

### Q2.15

> [!INDICATION]
> Chercher le début et la fin de la courbe des besoins. À une extrémité, lire une ordonnée en kW, à l'autre une abscisse en heures.

#### Solution

Sur le DT11, on lit la valeur initiale de la courbe des besoins pour la puissance maximale, puis l'abscisse où elle revient à zéro pour la durée annuelle de fonctionnement.

$$\boxed{P_{\mathrm{max}}\approx 330\ \mathrm{kW}}$$

$$\boxed{t_{\mathrm{chaufferie}}\approx 5\,100\ \mathrm{h/an}}$$

> [!METHODE]
> Une monotone classe les heures par besoin décroissant. L'ordonnée indique une puissance, la largeur d'une zone une durée, et l'aire sous la courbe une énergie pour le périmètre de la courbe.

### Q2.16

> [!INDICATION]
> Pour chaque chaudière bois, tracer mentalement l'horizontale au seuil minimal et projeter son intersection avec la courbe sur l'axe des heures.

> [!INDICATION]
> Pour la solution 1, examiner quelle portion du besoin reste découverte. Lire la plus forte demande sur cette portion et en mesurer la largeur sur l'axe du temps.

#### Solution

La durée de fonctionnement de chaque chaudière bois se lit à l'intersection de la monotone et de son seuil minimal. Le DT11 donne environ 4 000 h au seuil de 100 kW pour la chaudière de 350 kW, et environ 4 800 h au seuil de 50 kW pour celle de 200 kW.

Dans la solution 1, la chaudière de 350 kW couvre le pic de 330 kW. L'appoint prend le relais sous le seuil de 100 kW. La puissance maximale à fournir sur cette zone est donc d'environ 100 kW.

$$t_{\mathrm{appoint},1} = t_{\mathrm{chaufferie}}-t_{\mathrm{bois},1}$$

$$\boxed{t_{\mathrm{appoint},1}\approx 1\,100\ \mathrm{h/an}}$$

À reporter dans le DR6.

| Solution | Chaudière bois | Chaudière d'appoint |
| --- | --- | --- |
| 1 | 350 kW, environ 4 000 h/an | Environ 100 kW, environ 1 100 h/an |
| 2 | 200 kW, environ 4 800 h/an | 130 kW, 1 000 h + 300 h, donnés par le DR6 |

Avec la chaudière de 200 kW, deux plages justifient l'appoint du DR6. Environ les 1 000 premières heures, l'appoint complète la chaudière bois lorsque les besoins dépassent sa puissance nominale. Sur les 300 dernières heures, la demande devient inférieure à 50 kW et l'appoint fonctionne seul.

> [!PIEGE]
> Le choix de l'appoint passe par deux tests. Vérifier la puissance manquante quand le bois plafonne et la demande à satisfaire quand le bois s'arrête sous son seuil minimal.

### Q2.17

> [!INDICATION]
> Vérifier d'abord la puissance en pointe et la couverture des demandes faibles. Examiner ensuite le rôle de la chaudière existante.

> [!INDICATION]
> Comparer les offres sur plusieurs critères chiffrés du DT12, par exemple la part du bois, l'investissement, les émissions et le temps de retour.

#### Solution

**Je retiens la proposition 2 du DT12**, avec une chaudière à plaquettes de 200 kW et la chaudière fioul existante de 150 kW en appoint.

- Les **350 kW installés** couvrent le pic de 330 kW, alors que les propositions 1 et 3 n'en installent que 300 kW. L'appoint de 150 kW couvre l'écart maximal de 130 kW en pointe et prend le relais lorsque le besoin est trop faible pour la chaudière bois.
- Les **plaquettes fournissent environ 93 %** des 660 552 kWh/an indiqués pour cette offre. Les émissions du couple bois-fioul atteignent 21,7 t de CO₂ par an, contre 44,6 t pour la proposition 1 et 50,1 t pour la proposition 3.
- Les travaux s'élèvent à 103 800 € HT ; le **réemploi de la chaudière fioul existante**, commun aux propositions 1 à 3, limite l'investissement à réaliser. Le retour sur investissement annoncé est de 11,4 ans, le plus court du tableau.
- Les propositions 4 et 5 affichent chacune 8,6 t de CO₂ par an. Leurs travaux coûtent respectivement 205 600 € HT et 185 148 € HT. Leurs temps de retour annoncés sont de 55,7 ans et de plus de 100 ans.

Pour la proposition 2, le DT12 affiche 22 545 € HT de dépenses annuelles totales, tandis que les postes détaillés s'additionnent à 25 545 € HT. Des écarts apparaissent aussi pour les propositions 1, 3 et 5 : le total de la proposition 5 ne retient que les combustibles. Le choix repose donc d'abord sur la couverture de la demande, puis sur le retour annoncé.

La proposition 4 a une puissance nominale suffisante en pointe. Pour le régime décrit par le DT11, la chaudière bois de 350 kW s'arrête quand le besoin descend sous 100 kW. Couvrir aussi cette plage avec la proposition 4 demanderait un dispositif complémentaire.

### Q2.18

> [!INDICATION]
> Reconstituer les étapes depuis le bilan du musée jusqu'au dimensionnement de la chaufferie commune. Préciser ce que chacune permet de vérifier.

#### Solution

Les apports du matériel, de l'éclairage, des personnes et du soleil ramènent le besoin de chauffage du musée à 58 281 kWh/an. Pour l'ensemble des bâtiments, le rendement du réseau et des chaudières permet de remonter de l'énergie livrée à l'énergie primaire. La monotone sert ensuite à dimensionner les chaudières sur les fortes et les faibles demandes. **La chaufferie commune à bois avec appoint couvre ainsi la plage des besoins du projet pendant la période de chauffage.**

## Étude des planchers hauts du rez-de-chaussée du musée

La zone « arbre d'or » doit conserver autant que possible le chêne existant. La zone au-dessus de l'accueil requiert une ossature de remplacement, avec la même hauteur totale disponible.

Une poutre peut supporter les efforts sans rupture tout en se déformant au-delà de la **limite de service**. La contrainte s'exprime ici en MPa et la flèche en mm. Une structure triangulée offre un autre chemin aux efforts, par des barres sollicitées principalement dans leur axe.

### Q2.19

> [!INDICATION]
> Choisir la catégorie du DT14 selon l'usage du local porté par le plancher. Comparer ensuite les charges surfaciques et les densités de visiteurs associées.

#### Solution

Le plancher au-dessus de la boutique supporte l'espace d'interprétation « arbre d'or ». C'est donc l'usage de salle de musée qui détermine la ligne du DT14.

Le DT14 classe les salles de musée en **C3**, avec une charge d'exploitation surfacique de **4 kN/m²** et une indication de 1,5 personne par mètre carré. Le bureau d'études a retenu **2,5 kN/m²** dans le DT13, pour une personne par mètre carré. Cette valeur inférieure impose de réguler la fréquentation pour respecter l'hypothèse du calcul. Les groupes et leur espacement doivent être adaptés à la surface effectivement accessible. Un groupe complet de 20 personnes suppose au moins 20 m² accessibles à cette densité.

> [!PIEGE]
> Le DT14 donne aussi une charge concentrée en kN. Pour une charge rapportée à l'aire du plancher, lire la colonne en kN/m².

### Q2.20

> [!INDICATION]
> Comparer les deux tracés du DR7 à une même abscisse. Le dessin symétrique permet de repérer où l'écart vertical est le plus grand.

#### Solution

Sur le DR7, tracer **une flèche verticale au milieu de la portée**, du trait plein représentant la poutre avant chargement jusqu'au point le plus bas de la déformée en pointillés. La distance entre les deux tracés sur cette verticale est la flèche maximale $f$.

```text
Poutre avant chargement    ──────────┬──────────
                                     │ f
                                     ↓
Poutre sous chargement          ·····●·····
```

### Q2.21

> [!INDICATION]
> Convertir la portée en millimètres avant de calculer les seuils, en particulier celui qui contient un terme de 5 mm.

> [!INDICATION]
> Comparer chaque valeur calculée à sa limite dans la même ligne du tableau. Une contrainte admissible et une flèche admissible se vérifient indépendamment.

#### Solution

La portée commune vaut 5 900 mm. Les seuils du DT13, à inscrire sur le DR8, sont les suivants.

$$f_{\mathrm{tot,adm}} = \frac{L}{200}$$

$$\boxed{f_{\mathrm{tot,adm}} = 29{,}5\ \mathrm{mm}}$$

$$f_{\mathrm{nuis,adm}} = 5\ \mathrm{mm}+\frac{L}{1000}$$

$$\boxed{f_{\mathrm{nuis,adm}} = 10{,}9\ \mathrm{mm}}$$

| Critère | Limite du DR8 complété | Plancher mixte | Plancher bois classique |
| --- | ---: | --- | --- |
| Flèche totale | 29,5 mm | 6,0 mm · valide | 35,7 mm · non valide |
| Flèche nuisible aux cloisons et faux plafonds | 10,9 mm | 3,1 mm · valide | 21,3 mm · non valide |
| Contrainte normale dans le bois | 18,5 MPa | 4,7 MPa · valide | 17 MPa · valide |
| Contrainte dans le béton de la poutre mixte | 16,7 MPa | 3,9 MPa · valide | — |

**Retenir le plancher mixte bois-béton.** Les deux solutions vérifient la contrainte dans le bois, et seul le plancher mixte satisfait les deux critères de flèche.

> [!METHODE]
> Une flèche totale caractérise la déformation d'ensemble. Une limite spécifique protège les cloisons et les faux plafonds, dont la déformation tolérée après leur mise en place peut être plus faible.

### Q2.22

> [!INDICATION]
> Repérer sur les coupes si la dalle et la poutre peuvent participer ensemble à la résistance. Quel élément empêche leur mouvement relatif dans le cas mixte ?

#### Solution

Les deux planchers intègrent une dalle en béton armé de 68 mm pour l'acoustique. Dans le cas mixte, **des connecteurs lient la partie supérieure en béton à la poutre en chêne**. Ils limitent le glissement entre les matériaux et transmettent les efforts longitudinaux. La partie haute en béton reprend principalement la compression et les fibres inférieures du chêne sont tendues. Le fonctionnement solidaire augmente la rigidité en flexion. Dans le plancher classique, la dalle posée sur la couche résiliente est dissociée de la poutre porteuse, dont la section résistante reste en bois. Il en résulte des flèches plus importantes.

### Q2.23

> [!INDICATION]
> Observer la forme de l'attache dans le détail B. Modéliser la liberté qui permet au ridoir de s'orienter autour de l'axe de fixation.

> [!INDICATION]
> Une fois le ridoir isolé, utiliser l'équilibre d'une pièce soumise à deux forces. Déduire leur sens du rôle du ridoir pendant la mise en tension.

#### Solution

Le détail B du DT16 montre un assemblage articulé par axe. On modélise la liaison du ridoir (3) à l'axe à double platine (4) par **une liaison pivot**, autour de l'axe de l'articulation.

Dans le modèle plan du treillis, le poids du ridoir étant négligé, seules les attaches agissent sur lui : elles sont en $A$ et en $B$. À l'équilibre, leur somme vectorielle est nulle.

$$\vec{F}_A+\vec{F}_B=\vec{0}$$

Les deux forces ont donc même intensité et des sens opposés. Pour que le moment en $A$ soit nul, la droite d'action de la force appliquée en $B$ doit passer par $A$. L'effort de post-tension oriente les deux forces vers l'extérieur, le long de la droite $AB$.

```text
      Force en A                           Force en B
      ←───────── A●──────────────────────●B ─────────→
```

Le ridoir travaille en **traction axiale**.

### Q2.24

> [!INDICATION]
> Comparer les trois lignes du DR9 avec deux critères, la flèche après chargement et la hauteur de l'ossature.

> [!INDICATION]
> Suivre la forme du troisième plancher avant et après l'application de la charge. Relier son évolution au réglage des ridoirs.

#### Solution

À inscrire sur le DR9. Une ossature triangulée répartit les efforts entre les solives et les barres du treillis, ce qui limite la flexion des solives. Les solives seules du cas 1 résistent, avec une flèche excessive. Le système de sous-tension du cas 2 maîtrise la flèche avec un encombrement supérieur aux 60 cm imposés. **Le cas 3, treillis peu encombrant avec post-tension, répond aux deux exigences.** Les ridoirs créent avant chargement une contre-flèche ascendante qui compense la flèche descendante sous la charge prévue.

> [!METHODE]
> On peut compter la flèche vers le bas comme positive. La contre-flèche, orientée vers le haut, a alors le signe opposé. La compensation se règle pour le cas de charge prévu.

## Bilan

- **Comparer des solutions environnementales.** Suivre les constituants de la matière première à la fin de vie et conserver les impacts par critère. Sur un problème de transport, tester le volume, la masse utile et la distance avant de conclure.
- **Vérifier une chaîne d'information.** Suivre le trajet de la donnée depuis le ticket jusqu'à la décision d'ouverture et à l'affichage. Utiliser le ET binaire pour vérifier le réseau commun et compter les adresses disponibles d'après les bits d'hôte.
- **Dimensionner le chauffage.** Passer des puissances d'usage aux énergies avec les durées correspondant à chaque apport. Vérifier ensuite la consommation primaire, la puissance en pointe et la capacité des chaudières à fonctionner aux faibles besoins.
- **Vérifier un plancher.** Associer chaque limite à son état de charge. Les questions sur les planchers transposent deux méthodes utiles, comparer les flèches aux seuils de service et isoler une barre articulée pour déterminer les efforts qu'elle porte.

Pour reprendre le sujet en autonomie, refaire le comptage des créneaux (Q2.1), le masquage IPv4 (Q2.8 et Q2.9), la lecture de la monotone (Q2.15 et Q2.16) et les deux vérifications de flèche du DR8 (Q2.21).
