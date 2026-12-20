# Bac technologique STI2D — Le sujet STI2D de Polynésie Juin 2015 au format Pdf 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commits/master/2015/bac-technologique/bac-technologique_sti2d_le-sujet-sti2d-de-polynesie-juin-2015-au-format-pdf_2015/guide.md) |

## Présentation du sujet

Comment assurer une traversée toutes les cinq minutes sans faire demi-tour, puis permettre l’embarquement quand la mer baisse ? L’épreuve d’enseignements technologiques transversaux **15ET2D** étudie la navette maritime électro-solaire du Vieux-Port de Marseille. Elle dure **4 h**, avec un coefficient 8. La calculatrice est autorisée, les documents personnels sont interdits.

Les **32 questions** se répartissent en deux parties indépendantes. Les repères du sujet figurent sous chaque numéro.

- **Partie I, 3 h, Q1 à Q26.** On compare les navires, puis on dimensionne l’alimentation et on étudie la commande des propulseurs. Les calculs les plus longs demandent de rapprocher le tableau des horaires, les relevés de puissance et les caractéristiques des batteries.
- **Partie II, 1 h, Q27 à Q32.** On modélise les liaisons du ponton, puis on vérifie la pente et la déformation de la passerelle. Il faut savoir choisir un rapport trigonométrique et convertir une charge en unités du système international.

Les questions de lecture directe Q2, Q3, Q11 et Q27 permettent de prendre rapidement des repères. Pour gagner du temps, compléter les documents réponses au fil des questions. Le **DR1** sert deux fois, pour les bateaux puis pour les manœuvres. Le **DR2** réunit le graphe et le bilan journalier. Le **DR3** concerne les deux postes de commande. Les trois feuilles sont à rendre avec la copie.

## Partie I

La navette électrique de 2010 reprend le service du « César » de 1953. Pour juger cette évolution, on conserve la même liaison et la même capacité d’accueil.

## I.1 — Comment moderniser la navette maritime ?

Une contrainte d’exploitation peut dicter la forme du bateau. Les photographies et les données du DT1 permettent de distinguer ce que les concepteurs ont conservé de ce qu’ils ont modifié.

### Q1

**I.1.1 — Parcours et conception**

> [!INDICATION]
> Représenter deux trajets successifs. Une fois la première traversée terminée, dans quelle direction doit repartir la navette ?

> [!INDICATION]
> Chercher dans le DT1 la propriété commune aux deux navires qui raccourcit la manœuvre à quai.

#### Solution

Le bateau effectue des allers-retours sur une liaison très courte de 283 m entre les deux rives du Vieux-Port. Le départ suivant se fait en sens inverse. Avec une traversée toutes les cinq minutes, chargement et déchargement compris, un demi-tour répété prendrait une part importante du temps disponible.

Les deux navires sont **amphidromes**. Leur avant et leur arrière sont symétriques. L’extrémité arrière à l’aller peut ainsi servir d’avant au retour. La coque conserve son orientation et le bateau gagne du temps et de l’espace de manœuvre.

### Q2

**I.1.2 — Continuité esthétique**

> [!INDICATION]
> Comparer les photographies du DT1 en partant de la silhouette, puis suivre les contours du toit et des baies.

#### Solution

Le « Ferry-boat » reprend **les proportions et les dimensions du « César », sa silhouette symétrique, ses couleurs, la forme de son toit et ses grandes surfaces vitrées**. Les photographies illustrent ces correspondances. Les matériaux peuvent donc changer tout en préservant l’apparence d’ensemble.

### Q3

**I.1.3 — Caractéristiques des deux navires, DR1**

> [!INDICATION]
> Remplir d’abord les lignes du DR1 renseignées par le texte du DT1. Dans le diagramme de définition de blocs (BDD) du DT3, lire ensuite le bloc du navire entier et les deux branches de propulsion.

#### Solution

Le bloc principal « Ferry Boat » du DT3 porte la masse à vide. La puissance est inscrite séparément sur chacun des deux blocs « Moteur propulsion ». Les deux moteurs peuvent fonctionner ensemble, d’où une puissance installée de $2\times15\ \mathrm{kW}$.

| Caractéristique | « César » (1953) | « Ferry-boat » (2010) |
|---|---|---|
| Motorisation de propulsion | Diesel de 45 ch (33 kW) | Deux moteurs électriques sans balais de 15 kW chacun, soit 30 kW |
| Longueur × largeur | 13 m × 4,70 m | 13 m × 4,70 m |
| Masse | 30 t | 11 t à vide |
| Coque | Chêne | Catamaran en composite PVC et fibres de verre |
| Pont | Chêne | Teck |
| Baies vitrées | Verre | Plexiglas, baies latérales courbes et coulissantes |

> [!METHODE]
> Dans un diagramme de définition de blocs, repérer l’objet auquel appartient chaque valeur. Ici, une puissance concerne un moteur et la masse concerne le bateau entier.

### Q4

**I.1.4 — Impacts en phase d’utilisation**

> [!INDICATION]
> Relier chaque modification à un effet observable au départ ou pendant la traversée. Se limiter à la période d’exploitation demandée.

#### Solution

À vitesse égale, l’énergie cinétique à communiquer au navire croît avec sa masse.

$$E_{\mathrm{c}}=\frac{1}{2}mv^2$$

L’allègement est donc favorable sur une ligne où les départs se succèdent. La propulsion électrique supprime la combustion de gazole à bord et les gaz d’échappement associés. Le DT1 signale aussi une réduction des odeurs et du bruit.

**Les nuisances locales diminuent** à capacité de transport inchangée, soit 45 passagers. Les panneaux du toit couvrent une partie de la consommation électrique et réduisent ainsi la recharge nécessaire au quai. L’électricité achetée au réseau garde un impact que l’on évaluera avec le DT8.

> [!PIEGE]
> Les puissances nominales de 33 et 30 kW ne donnent pas à elles seules l’économie d’énergie par traversée. Il faudrait connaître la puissance effectivement absorbée au cours du temps.

## I.2 — Valider le choix d’une solution « tout électrique »

**Rappel de cours.** Une puissance traduit un débit d’énergie. Pendant une durée $t$, la puissance moyenne $P_{\mathrm{moy}}$ et l’énergie $E$ vérifient

$$E=P_{\mathrm{moy}}t$$

Des watts multipliés par des heures donnent des wattheures. Pour décider si un service est réalisable, on comparera des énergies sur la même durée et pour le même usage, ici la propulsion.

### Q5

**I.2.1 — Besoin en énergie, conversion de la vitesse**

> [!INDICATION]
> La mise en situation et le bloc « Ferry Boat » du DT3 donnent deux vitesses différentes. Relever celle qui s’applique à la traversée du port.

#### Solution

La vitesse autorisée est de **4 nœuds**. Les 7 nœuds du DT3 correspondent à la vitesse à pleine puissance. Chaque nœud représentant $1{,}852\ \mathrm{km\,h^{-1}}$, on multiplie par le facteur de conversion.

$$v=4\times1{,}852\ \mathrm{km\,h^{-1}}$$

$$\boxed{v=7{,}408\ \mathrm{km\,h^{-1}}}$$

### Q6

**I.2.2 — Temps de parcours théorique**

> [!INDICATION]
> Pour utiliser la distance de 283 m sans la convertir, commencer par exprimer la vitesse en mètres par seconde.

#### Solution

Une heure contient 3 600 s et un kilomètre 1 000 m. La valeur numérique de la vitesse en mètres par seconde s’obtient donc en divisant celle en kilomètres par heure par 3,6.

$$v=\frac{7{,}408}{3{,}6}\ \mathrm{m\,s^{-1}}$$

À vitesse constante, on isole le temps dans la relation entre distance et vitesse.

$$t=\frac{d}{v}$$

$$t=\frac{283\times3{,}6}{7{,}408}\ \mathrm{s}$$

$$\boxed{t\simeq137{,}5\ \mathrm{s}}$$

En retirant les 120 s de deux minutes, il reste 17,5 s environ. On trouve **2 min 18 s** à la seconde près.

### Q7

**I.2.3 — Phases et pics de puissance, DR2**

> [!INDICATION]
> Utiliser les deux cases déjà remplies du DR2 pour situer le passage de chaque ponton par rapport à la zone de turbulence.

> [!INDICATION]
> Regarder la grandeur portée en ordonnée. À l’approche du quai, quelle action sur l’eau permet de réduire rapidement la vitesse ?

#### Solution

Le bateau quitte le ponton 1, franchit la zone de turbulence, puis aborde le ponton 2. On complète les cases 1, 2 et 5 du DR2 dans cet ordre.

| Case de gauche à droite | Temps lu sur le DR2 (environ) | Phase |
|---:|---|---|
| 1 | 0 à 24 s | **Accélération** |
| 2 | 24 à 54 s | **Passage ponton 1** |
| 3 | 54 à 98 s | Zone de turbulence |
| 4 | 98 à 124 s | Passage ponton 2 |
| 5 | 124 à 152 s | **Ralentissement** |

- Vers **16 s**, la puissance absorbée atteint **18 kW** environ. La poussée des hélices doit vaincre la résistance de l’eau et accélérer le bateau.
- Vers **2 min 08 s**, la puissance remonte à **15 kW** environ. Les propulseurs exercent alors une poussée opposée au déplacement pour freiner le bateau et faciliter l’accostage.

> [!PIEGE]
> Le graphe représente la puissance électrique absorbée. Elle peut être positive pendant un freinage. Les hélices consomment de l’énergie pour créer la contre-poussée alors même que le bateau perd de la vitesse.

### Q8

**I.2.4 — Écart entre le modèle et le relevé**

> [!INDICATION]
> Lire l’abscisse finale du graphe n° 1. Examiner l’hypothèse de la Q6 aux deux extrémités du trajet.

#### Solution

La dernière graduation indique **2 min 32 s**, soit 152 s. L’écart avec le calcul à vitesse constante vaut environ $152-137{,}5$ secondes, soit **14,5 s**. La vitesse moyenne correspondant au graphe est

$$v_{\mathrm{moy}}=\frac{283}{152}\times3{,}6\ \mathrm{km\,h^{-1}}$$

$$v_{\mathrm{moy}}\simeq6{,}70\ \mathrm{km\,h^{-1}}$$

Elle est inférieure aux 7,408 km/h autorisés, car les phases de départ et de freinage s’effectuent en partie à faible vitesse. Les perturbations exigent aussi des ajustements en cours de trajet. Le cycle commercial de cinq minutes inclut en plus les échanges de passagers.

### Q9

**I.2.5 — Consommation journalière, DR2**

> [!INDICATION]
> Distinguer la durée de navigation mesurée sur le graphe de la durée d’un cycle incluant l’escale. Calculer le nombre de trajets de chaque journée.

> [!INDICATION]
> Dans les légendes du DT6, sélectionner les deux données dont l’unité est déjà le wattheure par traversée.

#### Solution

À raison de 12 traversées par heure de service, une journée de $T$ heures comporte $N=12T$ trajets. Le graphe n° 1 donne 237 Wh par trajet en éco-conduite et le n° 2 donne 338 Wh sans éco-conduite. Dans chacun des deux cas,

$$E_{\mathrm{jour}}=N E_{\mathrm{trajet}}$$

Par exemple, pendant une journée de 8 h, on effectue $12\times8$ traversées. En éco-conduite, cela donne

$$E_{\mathrm{jour}}=96\times237\ \mathrm{Wh}$$

| Durée et mois | Traversées | Avec éco-conduite | Sans éco-conduite |
|---|---:|---:|---:|
| 8 h · janvier, février, novembre, décembre | 96 | **22 752 Wh** | **32 448 Wh** |
| 10 h · mars, avril, septembre, octobre | 120 | **28 440 Wh** | **40 560 Wh** |
| 18 h · mai, juin, juillet, août | 216 | **51 192 Wh** | **73 008 Wh** |

> [!METHODE]
> Diviser l’énergie de la journée par le nombre de traversées permet de retrouver la valeur du DT6. Multiplier les 5 600 W par toute la durée du service reviendrait à inclure les escales dans le temps de navigation.

> [!PIEGE]
> Sur le graphe n° 2, la durée affichée de 2 min 12 s et la puissance moyenne de 8 000 W donneraient environ 293 Wh. Le DT6 annonce pourtant 338 Wh par traversée. Pour compléter le DR2, on utilise l’énergie par traversée explicitement fournie, soit **338 Wh**.

### Q10

**I.2.6 — Apport en énergie solaire et autonomie**

> [!INDICATION]
> Vérifier l’unité de l’axe vertical du DT7. Les barres correspondent-elles à la production totale du mois ou à celle d’une journée ?

> [!INDICATION]
> Pour conclure sur les douze mois, essayer de comparer la barre la plus haute au plus petit besoin du DR2.

#### Solution

Pour que le Soleil suffise, il faudrait qu’au cours de la journée les panneaux de propulsion produisent au moins l’énergie consommée pendant les traversées. Le graphique du DT7 donne des productions **journalières** en kWh. La plus forte avoisine 18 kWh en juin. Le plus petit besoin en éco-conduite, pour 8 h de service, atteint déjà 22,752 kWh.

On peut aussi faire le bilan du seul mois de juin. Le service dure alors 18 h par jour.

$$E_{\mathrm{manquante}}=E_{\mathrm{jour}}-E_{\mathrm{PV}}$$

$$E_{\mathrm{manquante}}\simeq(51{,}192-18)\ \mathrm{kWh}$$

Il manque environ **33,2 kWh par jour en juin**. Même en éco-conduite, **aucun mois ne permet de fonctionner avec le seul apport solaire**. Les batteries devront fournir le complément.

### Q11

**I.2.7 — Nombre de panneaux par usage**

> [!INDICATION]
> Dans le DT3, suivre les deux branches partant du bloc « Alimentation électrique » vers les panneaux. Lire le nombre porté le long de chaque liaison.

#### Solution

Les nombres inscrits sur les liaisons du DT3 donnent les effectifs de chaque type de panneau. Le bateau utilise **16 panneaux pour la propulsion** et **8 panneaux pour le circuit de service**. Ces huit derniers chargent les batteries de 24 V destinées aux équipements du bord.

### Q12

**I.2.8 — Paramètres de la simulation**

> [!INDICATION]
> Lire les noms des deux entrées vides du modèle de la page 4. L’une se rapporte à l’installation entière, l’autre est une propriété des panneaux.

> [!INDICATION]
> Se placer sur la branche « Propulsion » du DT3. Se demander si doubler la surface en ajoutant des panneaux identiques change la fraction de lumière convertie.

#### Solution

Le modèle simule à Marseille la production de juillet, avec une orientation et une inclinaison réglées à zéro. Il manque la **puissance crête de l’installation** et le **rendement**. Un panneau de propulsion délivre une puissance crête de 220 Wc. Les puissances des 16 panneaux s’additionnent dans les mêmes conditions d’éclairement.

$$P_{\mathrm{c}}=nP_{\mathrm{c,unitaire}}$$

$$P_{\mathrm{c}}=16\times220\ \mathrm{Wc}$$

$$\boxed{P_{\mathrm{c}}=3\,520\ \mathrm{Wc}}$$

Le rendement est le rapport de la puissance électrique produite à la puissance lumineuse reçue. Ces deux puissances croissent dans la même proportion avec le nombre de panneaux. La valeur à reporter est celle du DT3.

$$\boxed{\eta=13{,}8\,\%}$$

> [!PIEGE]
> Les 220 Wc désignent déjà une puissance électrique. Appliquer encore une fois le rendement à cette valeur pour remplir la case « puissance crête » compterait deux fois la conversion.

### Q13

**I.2.9 — Effet de l’orientation et de l’inclinaison**

> [!INDICATION]
> Imaginer une feuille de papier éclairée par un faisceau parallèle. Dans quelle position intercepte-t-elle le plus de lumière ? Que change une rotation autour d’un axe vertical si elle est à plat ?

#### Solution

La face du panneau intercepte le plus de rayonnement direct quand les rayons lui sont perpendiculaires. Pour un panneau incliné, l’orientation détermine le côté vers lequel il regarde. À Marseille, une orientation vers le sud favorise l’exposition autour du midi solaire. L’inclinaison favorable dépend de la hauteur du Soleil, qui varie au cours de la journée et de l’année.

Sur le « Ferry-boat », le modèle indique une inclinaison de $0^\circ$. Même si le bateau pivote, la face horizontale reste tournée vers le ciel. Le réglage d’orientation à $0^\circ$ n’entraîne donc aucune pénalité liée au nord. **La position horizontale est un compromis judicieux sur un bateau**. Elle favorise la production quand le Soleil est haut, pendant la saison des services les plus longs, mais reçoit moins bien les rayons rasants de l’hiver.

### Q14

**I.2.10 — Stockage de l’énergie, montage des batteries**

> [!INDICATION]
> Le DT3 indique une tension pour les batteries, une autre pour les moteurs et une troisième pour le service. Identifier celle que doit délivrer un parc de propulsion.

> [!INDICATION]
> Relever la tension d’une seule batterie dans la colonne STM 5-140 MR du DT9. Choisir l’association qui additionne les tensions.

#### Solution

La tension nominale d’un parc est de **384 V**. Les 400 V triphasés sont indiqués sur les moteurs, après conversion par les variateurs. Une batterie fournit 6 V.

**Rappel de cours.** En série, le courant traverse successivement les batteries et leurs tensions s’ajoutent. En parallèle, des batteries identiques conservent la tension d’une seule batterie.

$$U_{\mathrm{parc}}=nU_{\mathrm{batterie}}$$

$$n=\frac{384}{6}$$

Il faut donc **64 batteries en série dans chaque coque**. Le bateau emporte deux parcs, soit 128 batteries pour la propulsion.

### Q15

**I.2.11 — Énergie utilisable dans les deux parcs**

> [!INDICATION]
> Chercher la ligne « Rated capacity » du DT9. Ne pas déduire la capacité du nom commercial de la batterie.

> [!INDICATION]
> Calculer l’énergie en Wh d’un parc, puis celle des deux parcs. Identifier ensuite la fraction que la consigne de décharge autorise à prélever.

#### Solution

**Rappel de cours.** Une capacité en ampères-heures mesure une charge électrique. En l’associant à la tension nominale en volts, on obtient une énergie en wattheures. En série, chaque batterie débite la même charge. La capacité de la série reste donc celle d’une batterie, ici **136 Ah**.

Pour un parc, on trouve

$$E_{\mathrm{parc}}=U_{\mathrm{parc}}C$$

$$E_{\mathrm{parc}}=384\times136\ \mathrm{Wh}$$

$$E_{\mathrm{parc}}=52\,224\ \mathrm{Wh}$$

On additionne les énergies des deux parcs.

$$E_{\mathrm{nom}}=2E_{\mathrm{parc}}$$

$$E_{\mathrm{nom}}=104\,448\ \mathrm{Wh}$$

Une décharge de 70 % laisse 30 % en réserve. À partir de la pleine charge, on peut donc utiliser

$$E_{\mathrm{disponible}}=0{,}70\times104\,448\ \mathrm{Wh}$$

$$\boxed{E_{\mathrm{disponible}}=73\,113{,}6\ \mathrm{Wh}}$$

> [!METHODE]
> On peut contrôler le résultat en partant d’une batterie. Ses 6 V et 136 Ah donnent 816 Wh. En multipliant cette énergie par 128, on retrouve le stock nominal des deux parcs.

### Q16

**I.2.12 — Réserve nécessaire et vieillissement**

> [!INDICATION]
> Choisir dans le DR2 la journée la plus exigeante. Pour vérifier que le service peut être assuré par mauvais temps, supposer d’abord que les panneaux ne fournissent rien.

> [!INDICATION]
> Garder la même durée de service et modifier un seul paramètre à la fois. Comparer les décharges obtenues aux trois barres du DT9.

#### Solution

Un seul parc, limité à 70 % de décharge, fournirait 36 556,8 Wh. Même en éco-conduite, cela ne suffirait pas pour assurer 18 h de service sans soleil. Avec les deux parcs, on peut même examiner le cas le plus exigeant, soit 73 008 Wh sans éco-conduite ni soleil. La marge au seuil de 70 % vaut

$$M=E_{\mathrm{disponible}}-E_{\mathrm{jour}}$$

$$M=(73\,113{,}6-73\,008)\ \mathrm{Wh}$$

Il reste **105,6 Wh**, moins que le coût d’une seule traversée. Le stockage est donc justifié.

En prenant les parcs initialement chargés et l’apport solaire entièrement utilisable, on calcule la décharge nette de la journée en deux étapes.

$$E_{\text{prélevée}}=E_{\mathrm{jour}}-E_{\mathrm{PV}}$$

$$D=\frac{E_{\text{prélevée}}}{E_{\mathrm{nom}}}$$

Pour juillet, la sortie de la simulation de la page 4 est de 17,9 kWh par jour, soit 17 900 Wh. Les pourcentages du tableau sont obtenus en rapportant chaque prélèvement aux **104 448 Wh nominaux**.

| Journée de 18 h | Énergie prélevée sur le stock | Profondeur de décharge |
|---|---:|---:|
| Sans éco-conduite, sans soleil | 73 008 Wh | 69,9 % |
| Éco-conduite, sans soleil | 51 192 Wh | 49,0 % |
| Éco-conduite, production de juillet de 17,9 kWh | 33 292 Wh | 31,9 % |

Le DT9 associe une décharge de 70 % à environ **1 500 cycles**, une décharge de 50 % à **2 500 cycles** et une décharge de 30 % à **4 500 cycles**. L’éco-conduite rapproche le fonctionnement du deuxième cas. En juillet, le solaire le rapproche du troisième. **Ces deux mesures augmentent la durée de vie en limitant la décharge à chaque cycle.**

> [!PIEGE]
> La profondeur de décharge se calcule par rapport à l’énergie nominale. Diviser par l’énergie utilisable donnerait le pourcentage du budget quotidien consommé. Le DT9 ne fournit que trois repères, ce qui ne permet pas d’attribuer une durée de vie exacte à 31,9 %.

### Q17

**I.2.13 — Charge des batteries, nature des tensions**

> [!INDICATION]
> Sur le diagramme de blocs internes (IBD) du DT4, retrouver quel appareil fournit l’énergie à chaque point. Pour le chargeur, distinguer son entrée et sa sortie.

#### Solution

Le réseau du quai fournit une tension alternative. Le chargeur la convertit en tension continue adaptée à la recharge. Les cellules photovoltaïques et les batteries présentent une polarité fixe.

| Point | Liaison | Nature de la tension |
|---|---|---|
| 1 | Prise de quai vers les chargeurs | **Alternative** |
| 2 | Sortie des panneaux photovoltaïques de propulsion | **Continue** |
| 3 | Sortie du chargeur de propulsion vers le système de contrôle | **Continue** |
| 4 | Départ 384 V du parc de propulsion 1 | **Continue** |

Le DT5 situe les variateurs de propulsion après les parcs. La tension triphasée des moteurs apparaît à la sortie des variateurs.

### Q18

**I.2.14 — Décodage de la tension auxiliaire**

> [!INDICATION]
> Ouvrir le tableau du DT10 correspondant à l’identifiant reçu et numéroter les octets du champ DATA à partir de 1. Repérer le champ « Auxiliary battery voltage ».

> [!INDICATION]
> Convertir l’octet hexadécimal en un entier décimal, puis lire la colonne « Resolution ».

#### Solution

Le tableau de l’identifiant 612 désigne l’octet 4. Dans les huit octets reçus, on le repère ainsi.

| Rang | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Donnée hexadécimale | 00 | EC | 07 | **F3** | 83 | 1E | 01 | A6 |

En base 16, le chiffre F représente 15. Le premier chiffre compte les groupes de seize et le second les unités.

$$(\mathrm{F3})_{16}=15\times16+3$$

On obtient le code 243. Chaque unité de code vaut 0,1 V.

$$U_{\mathrm{aux}}=243\times0{,}1\ \mathrm{V}$$

$$\boxed{U_{\mathrm{aux}}=24{,}3\ \mathrm{V}}$$

Cette valeur appartient bien à la plage de 0 à 25 V du DT10.

### Q19

**I.2.15 — Taille du champ « Mains current maximum »**

> [!INDICATION]
> Passer au tableau de l’identifiant 618. Compter les valeurs que l’on peut demander en tenant compte du pas et des deux bornes.

#### Solution

De 0 à 50 A avec une résolution de 0,1 A, le code du maximum est

$$N_{\mathrm{max}}=\frac{50}{0{,}1}$$

Il faut représenter tous les entiers de 0 à 500, soit **501 valeurs**.

**Rappel de cours.** Un mot de $n$ bits admet $2^n$ combinaisons. Les 256 combinaisons d’un octet s’arrêtent au code 255, soit 25,5 A. Avec 9 bits, on dispose de 512 combinaisons. **Un octet est insuffisant. Les deux octets réservés par le protocole conviennent.**

### Q20

**I.2.16 — Impact écologique, indicateur moyen en 2013**

> [!INDICATION]
> Relever les nombres au-dessus des barres du DT8, y compris celle de décembre. Vérifier qu’il y a bien un nombre par mois.

#### Solution

Le DT8 donne, dans l’ordre de janvier à décembre, les valeurs 48, 54, 57, 41, 23, 19, 40, 34, 47, 50, 46 et 34, en grammes équivalent CO₂ par kWh. Leur somme est 493. Les quantités mensuelles d’électricité ne sont pas données. On calcule donc la moyenne arithmétique des douze indicateurs.

$$\overline{f}=\frac{f_1+\cdots+f_{12}}{12}$$

$$\overline{f}=\frac{493}{12}\ \mathrm{g}\,\text{éq.}\,\mathrm{CO_2/kWh}$$

$$\boxed{\overline{f}\simeq41{,}08\ \mathrm{g}\,\text{éq.}\,\mathrm{CO_2/kWh}}$$

### Q21

**I.2.17 — Masse annuelle d’émissions évitées**

> [!INDICATION]
> Chercher l’opération qui fait disparaître les kWh entre l’énergie annuelle et l’indicateur du DT8. Vérifier l’unité de masse restante.

#### Solution

Chaque kilowattheure photovoltaïque remplace ici un kilowattheure du réseau. En multipliant l’énergie économisée par le facteur moyen, on obtient une masse annuelle en grammes équivalent CO₂.

$$m=E_{\text{économisée}}\overline{f}$$

$$m=4\,400\times\frac{493}{12}\ \mathrm{g}\,\text{éq.}\,\mathrm{CO_2/an}$$

La division par 1 000 donne environ 180,77 kg par an. Au kilogramme près, le gain est

$$\boxed{m\simeq181\ \mathrm{kg}\,\text{éq.}\,\mathrm{CO_2/an}}$$

> [!METHODE]
> Garder la fraction de la Q20 jusqu’au résultat final évite d’arrondir le facteur d’émission avant de le multiplier par plusieurs milliers de kilowattheures.

### Q22

**I.2.18 — Synthèse sur le service quotidien**

> [!INDICATION]
> Construire la conclusion autour de trois points. Le stock suffit-il le jour le plus long ? Comment le reconstituer ? Quels effets de la nouvelle propulsion peut-on chiffrer ?

#### Solution

**Le service quotidien est assuré dans les conditions étudiées.** Les 216 traversées d’une journée de 18 h consomment 51,192 kWh en éco-conduite. Les deux parcs, chargés en début de journée, fournissent environ 73,114 kWh en respectant la limite de décharge. Le service reste donc possible même si la production solaire est nulle.

L’économie relative par rapport à une traversée ordinaire vaut

$$r=\frac{338-237}{338}$$

**La consommation baisse d’environ 30 %.** La production photovoltaïque réduit la sollicitation des batteries et évite environ 181 kg équivalent CO₂ par an sur la production électrique du réseau. Les moteurs suppriment les gaz d’échappement à bord et réduisent le bruit. La production du toit reste inférieure à la dépense quotidienne, ce qui justifie **la recharge de nuit sur la prise du quai**.

## I.3 — Vérifier la manœuvrabilité du « Ferry-boat »

Chaque pod associe un moteur de propulsion, qui entraîne l’hélice, et un moteur d’orientation, qui fait pivoter le propulseur autour d’un axe vertical. Le DT2 montre les effets des deux poussées. Le DR3 décrit le passage d’un poste de pilotage à l’autre.

### Q23

**I.3.1 — Transmission entre le moteur et le mât**

> [!INDICATION]
> Partir du repère 8 et suivre sur le DT2 l’organe souple jusqu’au repère 9. Relever la forme des surfaces des deux poulies.

#### Solution

La poulie motrice du moteur (8) entraîne une **courroie crantée**. Celle-ci entraîne la poulie réceptrice (9), liée au mât (4). Les dents de la courroie s’engagent dans les deux poulies et transmettent le mouvement sans glissement. L’ensemble oriente le pod.

### Q24

**I.3.2 — Tableau des manœuvres, DR1**

> [!INDICATION]
> Dessiner une flèche de poussée à chaque extrémité du bateau. Comparer d’abord les couples d’angles identiques, puis ceux dont les signes s’opposent.

> [!INDICATION]
> Pour des angles opposés, regarder s’il subsiste une poussée dans le sens de la longueur du bateau.

#### Solution

Avec deux angles identiques, les poussées ont même direction et même sens. Si les pods sont obliques, leur poussée latérale commune peut compenser celle du vent. Deux poussées transversales de même intensité et de sens contraires, appliquées aux deux extrémités, forment un couple qui fait pivoter le bateau.

| Manœuvre | $\beta_1$ | $\beta_2$ |
|---|---:|---:|
| Ligne droite, voyage aller | $0^\circ$ | $0^\circ$ |
| **Ligne droite, voyage retour** | $180^\circ$ | $180^\circ$ |
| **Rotation axiale sur place** | $-90^\circ$ | $+90^\circ$ |
| **Compensation de la dérive due au vent ou au courant** | $+20^\circ$ | $+20^\circ$ |
| **Trajectoire courbe** | $-45^\circ$ | $+45^\circ$ |

Pour la dernière ligne, les composantes transversales font tourner le bateau comme dans le cas à 90°, mais les composantes longitudinales le font aussi avancer. On obtient bien un virage.

### Q25

**I.3.3 — États manquants du DR3**

> [!INDICATION]
> Lire la flèche qui conduit à chaque case vide. À quel moment de la prise de commande le test du neutre est-il effectué ?

> [!INDICATION]
> Dans la dernière consigne de la notice, distinguer ce que voit le pilote de ce que peuvent faire les moteurs. Examiner ensuite la boucle qui sort de la case.

#### Solution

La rotation est terminée mais une manette du poste choisi est encore engagée. La commande doit rester indisponible jusqu’au retour au neutre. On inscrit dans les deux rectangles les actions suivantes.

| Case du DR3 | Actions à inscrire |
|---|---|
| Branche de la station A | **Clignotement lent du voyant « Commande active » A. Moteurs de propulsion à l’arrêt.** |
| Branche de la station B | **Clignotement lent du voyant « Commande active » B. Moteurs de propulsion à l’arrêt.** |

La boucle de chaque case ramène au test. Quand les manettes sont au neutre, on rejoint l’état central de la station correspondante. Son voyant devient fixe. Les moteurs restent arrêtés jusqu’à une nouvelle action du pilote sur une manette.

> [!PIEGE]
> Un flash avertit d’un défaut de neutre avant la demande. Le clignotement rapide accompagne la rotation. Le clignotement lent concerne l’attente après cette rotation. La position des cases dans le diagramme permet de choisir entre ces trois signaux.

### Q26

**I.3.4 — Sécurité de la prise de commande**

> [!INDICATION]
> Envisager deux risques lors du changement de poste. Que se passerait-il si les deux postes pouvaient agir simultanément, ou si une manette restait engagée ?

#### Solution

Les quatre manettes doivent rester au neutre avant et pendant le retournement. Un défaut initial est signalé par un flash. Pendant les 180° de rotation, la commande de vitesse est neutralisée sur les deux postes. Le voyant du poste demandé clignote rapidement, celui de l’autre s’éteint.

Après la rotation, une manette engagée provoque une attente signalée par le clignotement lent. Le voyant fixe confirme la prise de commande au neutre. **Le pilote identifie le seul poste actif et la navette ne peut pas repartir du seul fait du changement de poste.**

## Partie II — Accès à bord d’une personne en fauteuil roulant

Le niveau de la mer fait varier l’inclinaison de la passerelle. Le poids des passagers la fait fléchir. Ces effets donnent lieu à deux vérifications distinctes, l’une en degrés ou en pourcentage, l’autre en millimètres.

### Q27

**II.1 — Mobilités par rapport au quai**

> [!INDICATION]
> Prendre le quai comme référence fixe. Entre les deux dessins du DT11, observer le mouvement du ponton, puis celui de la passerelle à son extrémité côté quai.

#### Solution

**Rappel de cours.** Une liaison glissière autorise une translation suivant une direction. Une liaison pivot autorise une rotation autour d’un axe. Le ponton reste horizontal quand il change de hauteur. La passerelle change d’angle tout en restant articulée au même endroit sur le quai.

| Ensemble | Liaison | Fonction |
|---|---|---|
| Ponton flottant et quai | **Glissière verticale** | Guider la montée et la descente du ponton avec le niveau de la mer. |
| Passerelle inclinable et quai | **Pivot d’axe horizontal transversal** | Permettre à la passerelle de s’incliner pour suivre le ponton. |

### Q28

**II.2 — Lecture de l’extrait réglementaire**

> [!INDICATION]
> Dans l’encadré de la page 8, relever la longueur maximale de la portion sur laquelle une pente plus forte peut être tolérée et la comparer à la longueur de la rampe.

#### Solution

La rampe mesure 3 m. L’exception autorisant jusqu’à 12 % dans certains cas est limitée à 0,50 m. On conserve donc la règle générale du texte, **une pente inférieure à 5 %**. Le seuil de 4 % mentionné ensuite concerne la présence de paliers de repos.

### Q29

**II.3 — Conversion d’une pente en degrés**

> [!INDICATION]
> Dans l’exemple du sujet, placer la montée verticale et le déplacement horizontal sur un triangle rectangle. Quelle fonction trigonométrique relie ces deux côtés à l’angle avec l’horizontale ?

#### Solution

Le dénivelé est le côté opposé à l’angle. La distance horizontale est le côté adjacent. Pour une pente de 5 %, le dénivelé atteint 5 m sur 100 m horizontaux.

$$\tan\alpha_{\mathrm{lim}}=\frac{5}{100}$$

En mode degrés sur la calculatrice, la fonction réciproque donne

$$\alpha_{\mathrm{lim}}=\arctan(0{,}05)$$

$$\boxed{\alpha_{\mathrm{lim}}\simeq2{,}86^\circ}$$

### Q30

**II.4 — Angle à mer basse**

> [!INDICATION]
> Repérer ce que mesure la cote $h$ sur le DT11. Quelle est sa valeur alors même que la passerelle est horizontale ?

> [!INDICATION]
> L’extrémité articulée au quai est fixe. Calculer de combien descend l’autre extrémité, puis utiliser deux longueurs exprimées dans la même unité.

#### Solution

Sur le DT11, $h$ mesure la distance verticale entre le quai et la mer. En position moyenne, la passerelle est horizontale alors que cette distance vaut déjà 616 mm. À mer basse, seul l’abaissement supplémentaire du ponton crée le dénivelé.

$$\Delta h=h_{\mathrm{basse}}-h_{\mathrm{moy}}$$

$$\Delta h=(716-616)\ \mathrm{mm}$$

$$\Delta h=100\ \mathrm{mm}$$

La cote de 3 m du dessin est prise horizontalement, soit 3 000 mm. Le rapport du dénivelé à cette distance donne une pente d’environ **3,33 %**. On en déduit l’angle.

$$\alpha=\arctan\left(\frac{100}{3\,000}\right)$$

$$\boxed{\alpha\simeq1{,}91^\circ}$$

> [!METHODE]
> Si l’on prend pour longueur les 3 m mesurés le long de la rampe comme l’indique le texte, le côté connu est l’hypoténuse. On calcule alors $\arcsin(100/3\,000)$. Les deux lectures conduisent au même angle au centième de degré.

### Q31

**II.5 — Flèche sous charge répartie**

> [!INDICATION]
> La formule de la page 9 utilise des mètres et des pascals. Convertir la charge répartie de façon cohérente et vérifier l’exposant du moment quadratique.

> [!INDICATION]
> Repérer le sens positif de l’axe vertical. Quel signe doit avoir le déplacement du milieu de la passerelle ?

#### Solution

La flèche maximale se produit au milieu de la portée, à 1,50 m de chaque appui. Un décanewton vaut dix newtons. La charge répartie de 700 daN/m vaut donc **7 000 N/m**. Les autres données sont déjà en unités du système international. La portée est de 3 m, le module d’Young de 210 GPa et le moment quadratique de $863\times10^{-8}\ \mathrm{m^4}$.

La formule fournie pour la poutre sur deux appuis donne

$$y_C=-\frac{5p\ell^4}{384 E I_{Gz}}$$

$$y_C=-\frac{5\times7\,000\times3^4}{384\times210\times10^9\times863\times10^{-8}}\ \mathrm{m}$$

$$y_C\simeq-0{,}004074\ \mathrm{m}$$

$$\boxed{y_C\simeq-4{,}07\ \mathrm{mm}}$$

> [!PIEGE]
> La formule inclut déjà la répartition de la charge sur la portée. Remplacer la charge par mètre par le poids total multiplierait à tort le résultat par trois. Le signe négatif traduit la descente du milieu de la passerelle.

### Q32

**II.6 — Synthèse sur l’accessibilité**

> [!INDICATION]
> Associer à chaque exigence une valeur calculée exprimée dans la même unité. Pour la déformation, quelle grandeur mesure l’ampleur du déplacement ?

#### Solution

| Critère | Valeur obtenue | Limite de l’étude | Conclusion |
|---|---:|---:|---|
| Inclinaison à mer basse | 1,91° (3,33 %) | 2,86° (5 %) | Respectée |
| Flèche en valeur absolue | 4,07 mm | 10 mm | Respectée |

La pente reste même inférieure à 4 %, seuil indiqué pour les paliers de repos. La flèche laisse une marge d’environ 5,93 mm sous la charge étudiée. **La passerelle permet donc l’accès en fauteuil roulant à mer basse pour les deux critères vérifiés.**

## Bilan

- **Dimensionner une réserve.** Compter les trajets de la journée la plus longue, calculer l’énergie correspondante et la comparer à la fraction utilisable du stock. Une journée sur batteries reste possible même lorsque les panneaux ne produisent rien.
- **Lire un document technique.** Sur une trame, chercher le champ, son rang et sa résolution. Sur un diagramme d’états, lire la condition d’entrée, les actions et la condition de sortie.
- **Justifier une conformité.** Revenir aux grandeurs physiques du dessin. Le changement de niveau donne la pente, la valeur absolue du déplacement donne la flèche. Chacune doit être comparée à son propre seuil.
