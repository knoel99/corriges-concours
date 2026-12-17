# Bac technologique STI2D — Bac STI2D 2026 - EE - Centre Hospitalier Sens - Métropole Réunion Mayotte 2026 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/62f204cdf1aa3629c626e9287f0d6e6904ebeda9#diff-b9600cfe47a6430fadb62920faaaa8ec043bc4688abea9c2b8254ea543292ddc) |

## Présentation du sujet

L’épreuve de 3 h 30 étudie l’hélistation et le transport des patients au centre hospitalier de Sens. Les deux parties sont indépendantes et se traitent sur des copies séparées. Le sujet demande de rendre les documents réponses, même vierges.

- La **partie commune** compte 25 questions pour 14 points, avec 2 h 30 indicatives. Elle va du choix d’une trajectoire et du rôle des feux aux calculs de consommation et d’autonomie. La lecture du signal radio demande de vérifier successivement les fréquences, l’ordre des bits puis la table ASCII.
- L’**enseignement spécifique Énergie et environnement** compte 13 questions pour 6 points, avec 1 h indicative. Il combine une comparaison de solutions, une lecture de données sur un ascenseur et le dimensionnement d’un secours photovoltaïque sur batteries.

Les questions de repérage dans les tableaux et de calcul direct (Q1.4, Q2.4 à Q2.6, QA.1 à QA.2 et QC.1) permettent d’avancer pendant qu’une lecture graphique demande un second passage. Avec le sujet sous les yeux, essayer chaque question avant d’ouvrir son indication, puis refaire le raisonnement avant de consulter la solution.

## Partie commune

L’étude traite de la trajectoire d’approche, du balisage, de l’identification radio de l’hélicoptère et de l’autonomie du dispositif d’immobilisation Hélilock.

## Partie 1 — Quelle trajectoire doit suivre l’hélicoptère pour limiter les nuisances sonores causées aux riverains ?

Identifier d’abord le service rendu et les personnes concernées, puis comparer les trajectoires à partir du bruit et de l’exposition. Les trois piliers du développement durable concernent l’environnement, les personnes et les ressources économiques. Dans un diagramme de cas d’utilisation, les ovales représentent les services du système et les traits pleins relient ces services aux acteurs concernés.

### Q1.1

> [!INDICATION]
> Relever dans la charte du chantier une action sur l’environnement, un bénéfice pour les personnes et un choix qui agit sur les dépenses du projet.

#### Solution

- **Environnemental.** Le tri des déchets du chantier favorise leur valorisation.
- **Social.** L’hélistation sur le toit et la circulation verticale facilitent l’accès rapide des patients aux services d’urgence.
- **Économique.** Le choix de matériaux durables réduit les besoins de remplacement au cours de la vie du bâtiment.

### Q1.2

> [!INDICATION]
> Formuler le service attendu par les patients nécessitant un transport héliporté.

> [!INDICATION]
> Dans le DR1, partir de l’acteur Patient. Repérer ensuite l’ovale qui inclut deux autres fonctions et celui qui est associé à l’accès et à la stabilité.

#### Solution

Le besoin fondamental est d’**assurer le service médical d’urgence en accueillant les hélicoptères du SAMU et en permettant le transfert rapide et sécurisé des patients**.

Sur le DR1, l’ovale supérieur relié au patient reçoit le **n° 2 « Accueillir les patients »**. L’ovale central, qui inclut l’accueil et la sécurité, reçoit le **n° 1 « Assurer le service médical d’urgence »**. L’ovale inférieur, au-dessus des cas d’accès sécurisé et de stabilité, reçoit le **n° 3 « Assurer la sécurité »**.

### Q1.3

> [!INDICATION]
> Se placer du point de vue d’un riverain pendant une approche ou un départ. Relier ce qu’il perçoit à la grandeur mesurée dans les données opérationnelles.

#### Solution

L’approche, l’atterrissage et le décollage de l’hélicoptère génèrent une **nuisance sonore**, principalement due aux rotors et à la motorisation. Les rotations peuvent se produire de nuit.

### Q1.4

> [!INDICATION]
> Comparer les niveaux sonores du DT1 et identifier les personnes ou les usages exposés pour chaque trajectoire. Les avantages d’un trajet pour le pilote éclairent aussi le choix.

#### Solution

| Trajectoire (DT1) | Niveau sonore | Exposition et contraintes |
|---|---:|---|
| A | 81 dB | Approche dégagée qui évite le quartier résidentiel. Elle survole l’école et la maison de retraite, soit environ 330 personnes sensibles. |
| B | 79 dB | Trajet direct et court survolant une zone résidentielle dense d’environ 500 habitations, avec des nuisances possibles en soirée et la nuit. |
| C | 75 dB | Passage au-dessus de la zone commerciale, aligné sur le vent dominant. Parcours un peu plus long, avec une proximité relative de l’école. |

**La trajectoire C est retenue.** Elle présente le niveau sonore le plus faible des trois et évite le survol direct des zones sensibles.

> [!METHODE]
> Appuyer la décision sur le niveau sonore et sur la sensibilité de la zone survolée. Le DT1 exprime l’exposition de A en personnes et celle de B en habitations. Comparer les usages des zones évite de traiter ces deux effectifs comme des mesures directement comparables.

### Q1.5

> [!INDICATION]
> Placer le relevé de 65 dB entre deux graduations du DT2 et lire le nom de la bande. Tenir compte des horaires possibles des rotations pour préciser la gêne.

#### Solution

Sur l’échelle du DT2, 65 dB se situe entre 60 et 70 dB, dans la zone **« fatigue »**. Les passages peuvent causer de la gêne et de la fatigue et perturber le repos, notamment la nuit. Cette valeur est inférieure aux 85 dB à partir desquels le DT2 indique une zone de haut risque.

Le DT2 situe le niveau sonore mesuré. Pour apprécier la gêne sur la durée, la fréquence des passages, leur durée et le moment de la journée complètent cette lecture.

## Partie 2 — Comment la sécurité des usagers de la plateforme de l’héliport est assurée tout en réduisant son impact énergétique ?

**Rappel de cours.** Le périmètre d’un cercle est $2\pi r$. Pour une puissance constante, l’énergie est le produit de la puissance par la durée.

$$E=Pt$$

La puissance en kilowatts et la durée en heures donnent une énergie en kilowattheures. Dans cette partie, on calcule une énergie annuelle en multipliant l’énergie consommée par nuit par le nombre de nuits.

### Q2.1

> [!INDICATION]
> Distinguer les repères placés sur le pourtour et les feux qui rendent la surface visible. Préciser l’information apportée au pilote par chacun.

#### Solution

Les **balises périphériques vertes**, fixes et omnidirectionnelles, matérialisent les limites de l’aire de prise de contact et d’envol. Les **projecteurs à LED** éclairent sa surface pour permettre au pilote d’apprécier son état et de détecter un obstacle ou un dépôt, tout en évitant de l’éblouir.

### Q2.2

> [!INDICATION]
> Utiliser le rayon pour calculer la longueur du contour.

> [!INDICATION]
> Compter l’intervalle qui ramène de la dernière balise à la première. Choisir le sens de l’arrondi qui respecte la distance maximale, puis vérifier le minimum indiqué au DT3.

#### Solution

Le périmètre de l’aire de rayon $r$ vaut

$$L=2\pi r$$

Pour $r=9{,}8\ \mathrm{m}$, on obtient

$$\boxed{L\approx 61{,}6\ \mathrm{m}}$$

Sur le cercle, $n$ balises délimitent $n$ intervalles. Pour que chacun soit au plus de 3 m, il faut

$$n\geq \frac{L}{3\ \mathrm{m}}$$

Le quotient vaut environ 20,53. On retient l’entier supérieur, qui dépasse aussi le minimum de dix balises énoncé au DT3.

$$\boxed{n_{\min}=21}$$

> [!PIEGE]
> Le quotient 20,53 donne une borne. Avec 20 balises régulières, le dernier intervalle est compté aussi et chacun mesure environ 3,08 m. Il faut donc passer à 21.

### Q2.3

> [!INDICATION]
> Comparer les deux effectifs installés aux minima. Pour l’espacement, répartir uniformément les balises sur la longueur calculée.

#### Solution

Les 26 balises dépassent le minimum de 21 calculé. Si elles sont régulièrement réparties, l’écart entre deux balises successives vaut

$$s=\frac{L}{26}$$

$$s\approx 2{,}37\ \mathrm{m}$$

L’écart est inférieur à 3 m et les six projecteurs atteignent l’effectif minimal. **L’installation satisfait les critères du DT3 sous l’hypothèse d’une répartition régulière des balises.**

Pour vérifier le tracé réel, on mesurerait le plus grand espacement entre voisins. Le quotient du périmètre par l’effectif fournit l’espacement moyen, égal à chaque espacement sous l’hypothèse de régularité.

### Q2.4

> [!INDICATION]
> Multiplier les puissances unitaires du DT4 par leurs effectifs respectifs. Convertir la puissance totale et calculer le nombre annuel d’heures d’utilisation avant de les multiplier.

#### Solution

La puissance totale maximale est la somme des puissances absorbées par les balises et les projecteurs.

$$P_{\max}=26P_{\text{balise}}+6P_{\text{projecteur}}$$

Les balises absorbent 260 W et les projecteurs 270 W, soit

$$P_{\max}=0{,}530\ \mathrm{kW}$$

Avec $N$ nuits par an et $t_{100}$ heures par nuit à pleine puissance, l’énergie annuelle vaut

$$E_{100}=P_{\max}Nt_{100}$$

Pour 365 nuits de 8 h, les balises consomment 759,2 kWh et les projecteurs 788,4 kWh.

$$\boxed{E_{100}=1\,547{,}6\ \mathrm{kWh}}$$

La durée annuelle à pleine puissance est de 2 920 h. Ce calcul est équivalent à celui d’une consommation quotidienne de 4,24 kWh multipliée par 365.

### Q2.5

> [!INDICATION]
> Reprendre la puissance totale du scénario classique, puis appliquer le taux de puissance et la durée du scénario piloté.

#### Solution

À 25 % de la puissance maximale pendant $t_{25}$ heures par nuit, l’énergie annuelle vaut

$$E_{25}=0{,}25P_{\max}Nt_{25}$$

Pour 365 nuits de 3 h, les balises consomment environ 71,2 kWh et les projecteurs 73,9 kWh.

$$\boxed{E_{25}\approx 145{,}1\ \mathrm{kWh}}$$

> [!METHODE]
> Pour retrouver la proportion d’énergie consommée, faire le produit de la fraction de puissance et du rapport des durées.

$$\frac{E_{25}}{E_{100}}=0{,}25\frac{3}{8}$$

Le mode piloté consomme donc environ 9,4 % de l’énergie annuelle du fonctionnement classique.

### Q2.6

> [!INDICATION]
> Soustraire les deux consommations annuelles. Utiliser l’unité du tarif pour déterminer l’opération qui donne une somme en euros.

#### Solution

L’énergie économisée est

$$\Delta E=E_{100}-E_{25}$$

$$\boxed{\Delta E\approx 1\,402{,}5\ \mathrm{kWh}}$$

Avec le prix unitaire $c$ du kilowattheure, l’économie financière est

$$\Delta C=c\Delta E$$

Au tarif de 0,20 € par kWh, l’économie annuelle est d’environ **280,50 €**.

### Q2.7

> [!INDICATION]
> Reprendre le rôle de chaque dispositif lumineux et les deux paramètres de la commande qui modifient la consommation.

#### Solution

Le balisage délimite l’aire de manœuvre et les projecteurs rendent la surface et ses obstacles visibles. La commande radio ou GSM permet d’activer l’éclairage et d’ajuster son intensité selon les besoins. Dans le scénario étudié, la durée d’utilisation et la puissance moyenne diminuent, ce qui **réduit d’environ 90,6 % la consommation annuelle**.

$$\frac{\Delta E}{E_{100}}\approx 0{,}906$$

## Partie 3 — Comment identifier l’hélicoptère pour lui permettre d’accéder à l’hélistation en toute sécurité ?

**Rappel de cours.** En FSK, chaque fréquence porte une valeur logique. Une fois les bits extraits, leur rang fixe leur poids dans l’octet, puis chaque groupe de quatre bits fournit un chiffre hexadécimal. ASCII associe le code obtenu à un caractère.

### Q3.1

> [!INDICATION]
> Découper le signal du DR2 en intervalles à l’aide des traits verticaux. Comparer le nombre d’oscillations sur des intervalles de même durée.

> [!INDICATION]
> Utiliser le DT6 pour passer des deux fréquences aux états logiques, puis contrôler les cases de début et de fin de chaque bloc.

#### Solution

Entre deux traits du DR2, les oscillations serrées correspondent à 29 kHz, donc à `0` d’après le DT6. Les oscillations espacées correspondent à 9 kHz, donc à `1`. On lit de gauche à droite les vingt cases de la trame.

| Bloc du DR2 | Start | `b0` | `b1` | `b2` | `b3` | `b4` | `b5` | `b6` | `b7` | Stop |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Premier | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 1 |
| Second | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 |

> [!METHODE]
> Parcourir les cases temporelles dans l’ordre, amplitude constante. Sur le dessin, une oscillation environ correspond à la fréquence basse et trois à la fréquence haute. Vérifier ensuite que les cases de début et de fin donnent respectivement zéro et un dans chaque bloc.

### Q3.2

> [!INDICATION]
> Isoler les huit données utiles dans chacun des deux blocs reçus.

> [!INDICATION]
> Vérifier dans le DT6 quel poids est transmis en premier, puis écrire chaque octet en plaçant les poids décroissants de gauche à droite.

#### Solution

On retire les bits de début et de fin. Les huit données de chaque bloc arrivent de `b0` à `b7`. Pour écrire l’octet avec le poids fort à gauche, on les place de `b7` à `b0`. Le DR3 se complète ainsi dans l’ordre des blocs lus.

| Octet 1 | Octet 2 |
|---|---|
| **`01001000`** | **`01000001`** |

Les deux blocs restent dans l’ordre de réception. L’inversion concerne seulement les huit positions de données de chaque bloc. Par exemple, dans le second bloc, le bit de début vaut `0`, puis vient le premier bit de données, `b0`, qui vaut `1`. On retrouve bien ce `1` à droite de `01000001`.

### Q3.3

> [!INDICATION]
> Former deux groupes de quatre bits dans chaque octet. Convertir les groupes en chiffres hexadécimaux, puis suivre la ligne des caractères du DT7.

#### Solution

On convertit séparément les groupes de quatre bits et on lit les caractères correspondants dans le DT7.

| Octet binaire | Hexadécimal à inscrire sur le DR4 | Caractère ASCII |
|---|---|---|
| `0100 1000` | `48` | H |
| `0100 0001` | `41` | A |

Les lettres H et A précèdent les lettres G et E déjà inscrites sur le DR4. **L’immatriculation est F-HAGE.**

Le groupe `0100` vaut 4. Placé à gauche dans les deux octets, ce chiffre hexadécimal a pour poids 16 et contribue donc pour 64 à la valeur de chaque octet. Dans le premier octet, `1000` vaut 8. Dans le second, `0001` vaut 1. La table ASCII transforme chaque paire entière en un seul caractère.

### Q3.4

> [!INDICATION]
> Associer le préfixe de l’immatriculation à sa catégorie dans le DT5. Relire la condition énoncée sous le tableau avant de conclure.

#### Solution

**Oui, selon le critère d’immatriculation de l’exercice.** D’après le DT5, la série F-H de F-HAGE désigne les aéronefs civils certifiés. La dernière phrase du DT5 réserve l’accès à la Sécurité civile et à la Gendarmerie. L’application de cette condition supplémentaire exige de connaître l’exploitant, une information absente du dossier.

## Partie 4 — La batterie du système Hélilock est-elle suffisamment dimensionnée ?

**Rappel de cours.** Le pas d’une vis est la distance d’avance en un tour. Une puissance de rotation est le produit du couple par la vitesse angulaire. Le rendement rapporte la puissance utile à la puissance reçue, ou les énergies correspondantes sur la même durée.

$$\eta=\frac{P_{\text{sortie}}}{P_{\text{entrée}}}$$

La chaîne du DR5 permet de repérer l’entrée et la sortie de chacun des trois blocs dont les pertes interviennent dans le calcul.

### Q4.1

> [!INDICATION]
> Suivre les flèches à partir de la batterie. Repérer l’organe qui met l’énergie électrique à disposition et l’endroit où elle change de nature.

#### Solution

Dans le sens des flèches du DR5, les trois blocs à compléter sont **Alimenter / Stocker**, **Distribuer** et **Convertir**. Le dernier bloc, déjà indiqué, est **Transmettre**.

### Q4.2

> [!INDICATION]
> Relier chaque bloc au composant qui accomplit sa fonction. Le couple et la vitesse angulaire donnent un indice sur la sortie du bloc de conversion.

#### Solution

| Fonction | Solution technique du DR5 |
|---|---|
| Alimenter / Stocker | Batterie de 24 V |
| Distribuer | Carte de commande |
| Convertir | Moteur électrique |
| Transmettre | Système vis–écrou à vis trapézoïdale qui déplace les mors |

### Q4.3

> [!INDICATION]
> Observer où l’énergie change de nature. Après ce changement, identifier le mouvement transmis à chaque étape.

#### Solution

| Flux du DR5 | Nature |
|---|---|
| De la batterie à la carte de commande | Électrique |
| De la carte au moteur ($P_1$) | Électrique |
| Du moteur au système vis–écrou ($P_2$) | Mécanique de rotation |
| Du système vis–écrou aux mors ($P_3$) | Mécanique de translation |

Le couple et la vitesse angulaire caractérisent le flux mécanique à l’entrée de la transmission. À la sortie, la puissance transmise aux mors s’exprime en fonction d’un effort et d’une vitesse linéaire.

### Q4.4

> [!INDICATION]
> Isoler la vitesse angulaire dans la relation fournie. Le facteur faisant intervenir pi correspond à l’angle d’un tour, en radians.

#### Solution

On isole la vitesse angulaire dans la relation du système vis–écrou.

$$\omega_2=\frac{2\pi v}{p}$$

Pour $v=0{,}010\ \mathrm{m\cdot s^{-1}}$ et $p=0{,}004\ \mathrm{m}$, on trouve

$$\boxed{\omega_2\approx 15{,}7\ \mathrm{rad\cdot s^{-1}}}$$

> [!METHODE]
> On peut aussi diviser la vitesse linéaire par le pas. Ici cela donne 2,5 tours par seconde, à multiplier par $2\pi$ radians par tour.

### Q4.5

> [!INDICATION]
> Utiliser le couple et la vitesse à la même sortie de la chaîne. Vérifier que la vitesse est exprimée en radians par seconde.

#### Solution

La puissance mécanique en rotation est

$$P_2=C_2\omega_2$$

Avec $C_2=7{,}3\ \mathrm{N\cdot m}$ et la vitesse angulaire trouvée, on obtient

$$\boxed{P_2\approx 115\ \mathrm{W}}$$

L’expression emploie bien la vitesse de l’arbre sur lequel le couple est appliqué. Le produit d’un couple en $\mathrm{N\cdot m}$ par une vitesse angulaire en $\mathrm{rad\cdot s^{-1}}$ s’exprime en watts.

### Q4.6

> [!INDICATION]
> Repérer les flèches d’entrée et de sortie du système vis–écrou. Orienter le rapport pour que les pertes donnent un résultat inférieur à un.

#### Solution

Le rendement du système vis–écrou est le rapport de sa puissance de sortie à sa puissance d’entrée.

$$\eta_3=\frac{P_3}{P_2}$$

Avec 40 W en sortie et environ 115 W en entrée,

$$\boxed{\eta_3\approx 0{,}35}$$

Sur 100 W reçus par le mécanisme dans ce modèle, environ 35 W sont disponibles à sa sortie. Un rapport supérieur à un signalerait une inversion des puissances.

### Q4.7

> [!INDICATION]
> Écrire les trois rendements avec les puissances de leurs blocs. Observer ce qui se simplifie quand on passe de l’entrée de la carte à la sortie de la transmission.

#### Solution

La carte, le moteur et le système vis–écrou se succèdent. Le rendement global est leur produit.

$$\eta=\eta_1\eta_2\eta_3$$

Le produit de 0,95, 0,90 et 0,35 donne

$$\boxed{\eta\approx 0{,}30}$$

En appelant $P_{\text{entrée}}$ la puissance électrique reçue par la carte, le calcul se lit directement sur le DR5.

$$\eta_1\eta_2\eta_3=\frac{P_1}{P_{\text{entrée}}}\frac{P_2}{P_1}\frac{P_3}{P_2}$$

Les puissances intermédiaires se simplifient. Le produit décrit la fraction de la puissance électrique d’entrée qui est disponible à la sortie mécanique.

### Q4.8

> [!INDICATION]
> Calculer l’énergie associée à vingt cycles. Utiliser le rendement pour remonter de l’énergie utile à celle que doit fournir l’alimentation.

#### Solution

L’énoncé ne précise pas où sont comptés les 60 Wh par cycle. Pour utiliser le rendement de 0,30 donné pour la suite, on suppose que ces 60 Wh représentent l’énergie utile en sortie du mécanisme. Pour vingt cycles,

$$E_{20\,\text{cycles}}=20E_{\text{cycle}}$$

$$\boxed{E_{20\,\text{cycles}}=1\,200\ \mathrm{Wh}}$$

L’énergie correspondante à fournir par les batteries tient compte du rendement global.

$$E_{\text{batteries}}=\frac{E_{20\,\text{cycles}}}{\eta}$$

$$\boxed{E_{\text{batteries}}=4\,000\ \mathrm{Wh}}$$

Le rendement de 0,30 signifie que 30 Wh utiles correspondent à 100 Wh fournis au départ de la chaîne. En remontant vers la batterie on divise donc par le rendement.

### Q4.9

> [!INDICATION]
> Comparer l’énergie à fournir à celle que peut stocker une batterie.

> [!INDICATION]
> Vérifier quel entier garantit que l’énergie cumulée des batteries couvre le besoin calculé.

#### Solution

Une batterie contient 960 Wh d’énergie nominale. On cherche le plus petit nombre entier de batteries dont l’énergie cumulée couvre le besoin.

$$n_{\min}=\left\lceil\frac{E_{\text{batteries}}}{E_{\text{une batterie}}}\right\rceil$$

Le quotient de 4 000 Wh par 960 Wh vaut environ 4,17. **Il faut au moins cinq batteries** sous l’hypothèse de la Q4.8.

Si les 60 Wh par cycle désignent déjà l’énergie électrique prélevée sur les batteries, les pertes sont incluses. Il faut alors fournir 1 200 Wh pour vingt cycles. Le quotient de 1 200 Wh par 960 Wh vaut 1,25, soit **deux batteries au minimum**.

**Les six batteries installées suffisent pour vingt cycles dans les deux cas.**

> [!METHODE]
> Pour un besoin de 4 000 Wh, contrôler les deux entiers voisins. Quatre batteries fournissent 3 840 Wh, ce qui est insuffisant. Cinq en fournissent 4 800 Wh, ce qui dépasse les 4 000 Wh requis. La capacité nominale des six batteries atteint 5 760 Wh dans ce calcul.

## Partie enseignement spécifique — Énergie et environnement

L’alimentation de secours étudiée doit faire fonctionner un ascenseur et le balisage en cas d’indisponibilité simultanée du réseau et des groupes électrogènes.

## Partie A — Comment choisir la source d’énergie renouvelable la plus adaptée au contexte hospitalier ?

Chaque ligne du DRS1 comporte trois critères à noter séparément. Chaque critère favorable rapporte un point. En lisant les critères, repérer l’effet concret sur le vol, les services de soins ou la fiabilité du dispositif.

### QA.1

> [!INDICATION]
> Pour chaque critère, décider si l’effet annoncé favorise l’installation dans ce contexte. Lire jusqu’à la fin des phrases qui qualifient le bruit, les vibrations ou la visibilité.

#### Solution

Pondérations à reporter au DRS1, avec +1 pour un critère favorable et 0 pour un critère défavorable.

| Domaine | Solution éolienne | Solution photovoltaïque |
|---|---|---|
| Sécurité aérienne | C1.1 **0**, balisage rouge permanent | C2.1 **+1**, aucun obstacle aérien créé |
| Sécurité aérienne | C1.2 **+1**, turbulences sans incidence sur la stabilité | C2.2 **+1**, absence de parties mobiles et de perturbations associées |
| Sécurité aérienne | C1.3 **0**, effet stroboscopique | C2.3 **0**, reflets pouvant gêner les pilotes |
| Environnement hospitalier | C1.4 **+1**, faible bruit mécanique | C2.4 **+1**, fonctionnement silencieux |
| Environnement hospitalier | C1.5 **+1**, très faibles vibrations | C2.5 **+1**, absence de vibrations mécaniques |
| Environnement hospitalier | C1.6 **+1**, faible impact visuel | C2.6 **+1**, intégration discrète |
| Maintenance et fiabilité | C1.7 **0**, maintenance spécialisée | C2.7 **+1**, entretien réduit |
| Maintenance et fiabilité | C1.8 **+1**, fonctionnement sur une large gamme de vents | C2.8 **+1**, production prévisible à partir des données météorologiques |
| Maintenance et fiabilité | C1.9 **0**, usure et risque de panne des parties mobiles | C2.9 **+1**, durée de vie et dégradation prévisibles |

### QA.2

> [!INDICATION]
> Reporter les notes selon l’ordre des codes du DRS2. Additionner celles de chaque solution et relier le choix aux contraintes les plus importantes du site.

#### Solution

| Ligne du DRS2 | .1 | .2 | .3 | .4 | .5 | .6 | .7 | .8 | .9 | Total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Éolienne (C1) | 0 | +1 | 0 | +1 | +1 | +1 | 0 | +1 | 0 | **5** |
| Solaire (C2) | +1 | +1 | 0 | +1 | +1 | +1 | +1 | +1 | +1 | **8** |

On coche **« Solution solaire »** dans le DRS2. L’absence d’obstacle aérien favorise le solaire en sécurité aérienne (2 points contre 1). L’entretien réduit et la durée de vie prévisible lui donnent aussi l’avantage en maintenance et fiabilité (3 contre 1). Les deux solutions obtiennent 3 points pour l’environnement hospitalier. Les reflets restent le critère défavorable relevé.

Le score additionne des critères de même poids. La solution solaire gagne notamment sur la maintenance et la fiabilité, avec trois critères favorables sur ces trois lignes. Ce premier choix doit être complété par le calcul de la puissance et du stockage en partie C.

## Partie B — Quels sont les besoins énergétiques nécessaires au fonctionnement de l’ascenseur et du balisage de l’hélistation ?

**Rappel de cours.** Pour calculer l’énergie mécanique d’élévation, utiliser le dénivelé et la masse totale indiquée par le constructeur. Un wattheure correspond à une puissance d’un watt maintenue pendant une heure.

$$1\ \mathrm{Wh}=3\,600\ \mathrm{J}$$

La montée et la descente ont la même course. Leurs énergies électriques sont évaluées à partir des données propres à chaque sens de déplacement.

### QB.1

> [!INDICATION]
> Repérer dans le synoptique les accès aux deux niveaux extrêmes. Chercher une cabine qui les dessert tous deux et calculer l’écart des cotes.

#### Solution

Le synoptique du DTS1 montre que **MM2** dessert à la fois le niveau FATO, à 11,28 m, et le sous-sol, à −6,28 m. La course vaut la différence des cotes.

$$d_{\text{course max}}=z_{\text{FATO}}-z_{\text{sous-sol}}$$

$$\boxed{d_{\text{course max}}=17{,}56\ \mathrm{m}}$$

Le MM3 relie le FATO au rez-de-chaussée bas. Le MP1 dessert le sous-sol et son accès le plus haut se situe au niveau 1, à 3,73 m. Pour MM2, soustraire la cote négative du sous-sol revient à ajouter sa profondeur à la cote du FATO.

### QB.2

> [!INDICATION]
> Prendre la masse maximale du DTS2 et le dénivelé trouvé. Utiliser le lien entre joule et wattheure après le calcul mécanique.

#### Solution

Pour élever la masse maximale $m$ sur la course $h$, il faut

$$E_{\text{méca montée}}=mgh$$

Avec 1 850 kg, 17,56 m et $g=9{,}81\ \mathrm{m\cdot s^{-2}}$, on trouve environ $3{,}19\times 10^5\ \mathrm{J}$. En divisant par 3 600 pour convertir les joules en wattheures,

$$\boxed{E_{\text{méca montée}}\approx 88{,}5\ \mathrm{Wh}}$$

La masse employée est celle donnée pour la cabine et sa charge dans le DTS2. Le dénivelé et cette masse fixent l’énergie d’élévation. La vitesse servirait à calculer la durée de parcours ou la puissance, selon la question posée.

### QB.3

> [!INDICATION]
> Identifier le type d’entraînement de l’ascenseur SPNL2000 dans la figure 2. Lire la hauteur de la barre correspondante dans la figure 3.

> [!INDICATION]
> Le rendement global est le rapport de l’énergie mécanique obtenue à l’énergie électrique reçue. Isoler la grandeur électrique cherchée.

#### Solution

La figure 2 du DTS2 indique un entraînement **Gearless**. La barre correspondante de la figure 3 atteint **$\eta_G=0{,}80$**, à reporter dans le DRS3.

$$E_{\text{élec montée}}=\frac{E_{\text{méca montée}}}{\eta_G}$$

En conservant la valeur de QB.2 avant arrondi et en appliquant le rendement de 0,80, on obtient environ 110,7 Wh, soit **110 Wh** à la précision retenue dans l’énoncé.

> [!METHODE]
> Le rendement global de l’ordre de 0,80 implique une énergie électrique supérieure à l’énergie mécanique. Pour les questions suivantes, employer les 110 Wh fournis dans le DRS3, cohérents avec un résultat à deux chiffres significatifs.

### QB.4

> [!INDICATION]
> Reconstituer le rendement de deux conversions successives. Pour la nature de l’énergie entre les blocs, considérer ce que reçoit un moteur électrique piloté en vitesse.

#### Solution

Le rendement du groupement est le produit du rendement du variateur et de celui du moteur.

$$\eta_{\text{var}}=\frac{\eta_G}{\eta_{\text{moteur}}}$$

Avec les rendements 0,80 et 0,85,

$$\boxed{\eta_{\text{var}}\approx 0{,}94}$$

On inscrit **0,94** et **« énergie électrique à fréquence variable »** sur le DRS3. Cette énergie modulée est fournie par le variateur au moteur.

### QB.5

> [!INDICATION]
> Sélectionner la colonne à 100 % et repérer les deux lignes de courant en vitesse nominale. Isoler l’énergie de descente dans la relation fournie.

#### Solution

À 100 %, la figure 4 du DTS2 donne 26,5 A en montée et 17,9 A en descente. La proportionnalité donnée conduit à

$$E_{\text{élec descente}}=E_{\text{élec montée}}\frac{I_{\text{descente}}}{I_{\text{montée}}}$$

En partant des 110 Wh du DRS3,

$$\boxed{E_{\text{élec descente}}\approx 74{,}3\ \mathrm{Wh}}$$

La même figure donne une vitesse de 1 m par seconde dans chaque sens. Le sujet fournit la proportionnalité à utiliser. Avec les intensités lues, la descente mobilise environ 68 % de l’énergie électrique de la montée.

### QB.6

> [!INDICATION]
> Lister les deux consommations d’un aller-retour complet, puis appliquer le nombre de cycles du scénario.

#### Solution

Chaque cycle comporte une montée et une descente.

$$E_{\text{élec 10 cycles}}=10\left(E_{\text{élec montée}}+E_{\text{élec descente}}\right)$$

Avec 110 Wh à la montée et environ 74,3 Wh à la descente,

$$\boxed{E_{\text{élec 10 cycles}}\approx 1\,843\ \mathrm{Wh}}$$

Un cycle demande ici environ 184,3 Wh. La partie C fournit ensuite son besoin de dimensionnement propre, de 3 000 Wh par jour pour l’ascenseur et le balisage réunis.

## Partie C — Comment assurer l’autonomie énergétique de l’ascenseur et du balisage de l’hélistation en cas de défaillance majeure ?

**Rappel de cours.** Une irradiation est une énergie reçue par unité de surface. La puissance crête des modules s’exprime en kWc. Pour le stockage, le produit de la tension en volts par la capacité en ampères-heures donne une énergie nominale en wattheures. Le taux de décharge et le froid réduisent la fraction disponible de cette énergie.

### QC.1

> [!INDICATION]
> Parcourir les valeurs mensuelles de la ligne d’irradiation globale. Les lignes précédentes correspondent aux contributions déjà prises en compte par cette ligne.

#### Solution

Dans la ligne IGP du DTS3, le minimum des moyennes journalières mensuelles est atteint en **décembre**.

$$\boxed{E_i=1{,}21\ \mathrm{kWh\cdot m^{-2}\cdot j^{-1}}}$$

On vérifie la valeur de décembre en additionnant sa part directe, sa part diffuse et sa part réfléchie.

$$E_i=(0{,}68+0{,}52+0{,}01)\ \mathrm{kWh\cdot m^{-2}\cdot j^{-1}}$$

Le choix de la moyenne journalière du mois le moins irradié rend le dimensionnement plus exigeant que celui fondé sur la moyenne annuelle.

### QC.2

> [!INDICATION]
> Lire le ratio à l’intersection du mode de régulation et de la ventilation donnés.

> [!INDICATION]
> Employer le besoin journalier et l’irradiation journalière en unités d’énergie cohérentes dans la formule du DTS4.

#### Solution

Le DTS4 donne $PR=0{,}75$ pour des modules bien ventilés raccordés à un régulateur MPPT. Le besoin journalier vaut 3,0 kWh et l’éclairement de référence 1 kW par mètre carré.

$$P_{c,\min}=\frac{E_{\text{besoin}}P_i}{E_iPR}$$

Le calcul avec l’irradiation de décembre donne

$$\boxed{P_{c,\min}\approx 3{,}31\ \mathrm{kWc}}$$

> [!METHODE]
> Le quotient $E_i/P_i$ représente une durée journalière équivalente d’éclairement de référence. Le facteur $PR$ ramène la production théorique à la production utile. Une valeur plus faible de l’un de ces deux facteurs impose une puissance crête plus élevée.

### QC.3

> [!INDICATION]
> Utiliser la durée de réserve dans le tableau de décharge. Relever la température froide du site et chercher le coefficient sur la colonne correspondante.

#### Solution

Pour deux jours d’autonomie, le tableau 3 du DTS5 donne une **profondeur maximale de décharge de 50 %**. Le record de froid indiqué à Sens est de −10 °C. Le tableau 5 donne à cette température **$K_T=0{,}85$**.

Dans le modèle du DTS5, le produit des deux facteurs vaut 0,425. Il représente la part de la capacité nominale utilisable lorsqu’on limite la décharge à 50 % à la température de calcul.

### QC.4

> [!INDICATION]
> Calculer la quantité d’énergie que le parc doit restituer pendant la panne.

> [!INDICATION]
> Partir de la tension du parc et calculer la part de capacité utilisable avec la profondeur maximale de décharge et la correction de température.

#### Solution

Le parc de 48 V doit couvrir deux jours à 3 000 Wh par jour. Avec $PD=0{,}50$ et $K_T=0{,}85$, la capacité minimale est

$$C_{48,\min}=\frac{N_jE_{\text{besoin}}}{PD K_T U_{\text{bat}}}$$

$$\boxed{C_{48,\min}\approx 294{,}12\ \mathrm{Ah}}$$

Pour un choix à l’ampère-heure entier, il faut **au moins 295 Ah sous 48 V**.

L’énergie demandée pendant 48 h vaut 6 000 Wh. Chaque ampère-heure nominal procure 20,4 Wh dans le modèle, compte tenu des 48 V, du taux de décharge et du froid. On divise donc 6 000 par 20,4 et on arrondit la capacité installée vers le haut.

### QC.5

> [!INDICATION]
> Décrire le rôle des panneaux dans une journée d’hiver moyenne et le rôle des batteries si le réseau, les groupes électrogènes et l’apport solaire font défaut.

#### Solution

Le photovoltaïque est dimensionné pour un besoin de 3 kWh par jour avec l’irradiation journalière moyenne de décembre. Il peut alimenter les équipements et, selon la production, recharger le parc. En cas de panne du réseau et des groupes électrogènes, **le parc initialement chargé alimente seul le balisage et l’ascenseur pendant 48 heures sans apport solaire**, pour le besoin fixé.

## Bilan

- **Comparer les impacts.** Mettre en regard le niveau sonore et les personnes exposées. Pour une grille, justifier les notes par le sens concret de chaque critère.
- **Lire un signal et reconstruire l’octet.** Identifier le bit à partir de la fréquence, retirer les bits d’encadrement, rétablir l’ordre des poids puis appliquer la table ASCII.
- **Suivre les flux d’énergie.** Employer des puissances avec une durée pour le balisage, un couple et une vitesse angulaire pour Hélilock, une masse et un dénivelé pour l’ascenseur. En remontant d’un besoin utile à l’énergie à fournir, diviser par le rendement de la chaîne concernée.
- **Dimensionner une réserve.** Utiliser l’irradiation du mois le moins favorable pour la puissance crête. Pour les batteries, calculer l’énergie journalière à couvrir sur la durée fixée, puis appliquer la profondeur de décharge et la correction de température avant de retenir une capacité au moins égale à la borne.
