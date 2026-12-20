# Bac technologique STI2D — Le sujet de Nouvelle Calédonie STI2D au format Pdf pour une lecture rapide 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commits/master/2015/bac-technologique/bac-technologique_sti2d_le-sujet-de-nouvelle-caledonie-sti2d-au-format-pdf-pour-une-lecture-rapide_2015/guide.md) |

## Présentation du sujet

L’épreuve d’enseignements technologiques transversaux (coefficient 8) étudie l’automatisation de la traite de 250 vaches par le robot Astronaut A3 et l’installation de panneaux photovoltaïques sur un bâtiment de stockage du fourrage.

Les **24 questions** se répartissent en deux parties indépendantes. L’épreuve dure 4 h, calculatrice autorisée. Le sujet prévoit **3 h pour la partie 1** et **1 h pour la partie 2**.

- La première partie associe lecture de diagrammes, équilibre d’une plateforme, adressage IP et décodage de trames. L’étude énergétique mobilise les caractéristiques électriques d’un module solaire, la commande d’une pompe et les échanges thermiques.
- La seconde partie demande de répartir le poids des panneaux sur la charpente et de comparer deux simulations.

Les questions de repérage dans les documents DT1 à DT4 et les calculs de Q1.4.7 et Q2.1.1 sont accessibles indépendamment des lectures graphiques. Les changements d’unité sont la difficulté principale. Garder dix minutes par partie pour vérifier les calculs et les **documents réponses DR1 à DR4** des deux dernières pages.

## Partie 1 — Augmenter la productivité de la ferme tout en limitant les impacts environnementaux

La vache entre librement dans le box. Le robot doit la reconnaître, repérer ses trayons et adapter ses mouvements.

## 1.1 Utilisation d’un robot de traite, comment préserver la qualité du lait ?

**Rappel de cours.** Un diagramme d’exigences décrit les objectifs à atteindre. Un lien « satisfy » relie une solution technique à l’exigence qu’elle satisfait. Le diagramme de définition de blocs décrit, lui, la composition du système.

### Q1.1.1

> [!INDICATION]
> Dans le DT1, suivre d’abord la branche 1.2 jusqu’aux exigences les plus détaillées. Lire ensuite le texte du bloc 1.3.

> [!INDICATION]
> Pour chaque cause de dégradation du lait, relever ce qu’il faut éviter pendant son trajet du pis au tank.

#### Solution

Pour **préserver la qualité du lait**, le DT1 distingue deux risques.

| Exigence | Mesures à prendre |
|---|---|
| Réduire l’indice de lipolyse | Atténuer les chocs thermiques lors du refroidissement jusqu’à 4 °C, limiter les chocs mécaniques dans les tubulures et sécher les conduites après rinçage pour éviter l’apport d’eau. |
| Réduire l’apparition de germes pathogènes | Éliminer les résidus de lait dans les conduites par lavage. Nettoyer et désinfecter les mamelles et les manchons trayeurs. |

La lipolyse libère des acides gras qui altèrent la saveur du lait. Le DT1 vise un refroidissement progressif entre la sortie de traite, à environ 30 °C, et le stockage à 4 °C.

Il faut aussi **éviter la contamination d’une vache à l’autre** par la désinfection des manchons et **assurer le suivi individuel de chaque animal**, notamment par l’enregistrement des pesées.

### Q1.1.2

> [!INDICATION]
> Partir du bloc central du DT2 et suivre un seul niveau de décomposition. Pour les pièces visibles, utiliser la légende de la vue de détail du DT3.

#### Solution

Les six ensembles directement reliés au robot dans le DT2 sont **le box, le bras de traite, l’unité de traite, l’armoire de commande, le traitement du lait et le nettoyage**.

L’unité de traite porte le repère 9 sur la vue générale. La vue de détail du DT3 utilise sa propre numérotation.

| Repère | Partie de l’unité de traite |
|---:|---|
| 1 | Capot du bras inférieur |
| 2 | Bras |
| 3 | Capot du bras |
| 4 | Brosses |
| 5 | Capot de traite |
| 6 | Bec pulvérisateur des trayons |
| 7 | Quatre gobelets trayeurs |
| 8 | Système de détection des trayons TDS |

D’après le DT2, les brosses servent aux soins avant la traite et le bec à la désinfection après la traite. Le laser TDS repère les trayons. La pompe à vide est associée aux quatre gobelets.

> [!METHODE]
> Garder un seul niveau de décomposition. Par exemple, la plateforme de pesage est déjà comptée dans le box.

## 1.2 Comment rendre autonome la traite d’une vache ?

**Rappel de cours.** Une glissière autorise une translation et un pivot une rotation. À l’équilibre, le bilan des forces donne ici le poids de l’animal. Le bilan des moments permet de localiser sa ligne d’action.

### Q1.2.1

> [!INDICATION]
> Lire la notation 2/1 comme « mouvement de la pièce 2 observé depuis la pièce 1 ». Repérer les liaisons en A et B sur la vue de côté du DT4.

> [!INDICATION]
> La vue de côté montre le plan $(y,z)$. Utiliser le dessin en perspective pour identifier l’axe perpendiculaire à ce plan et la direction du guidage du chariot.

#### Solution

Le rail solidaire du bâti guide le chariot horizontalement. Les points A et B sont les centres des deux articulations visibles dans le plan $(y,z)$. Les deux axes de pivot sont donc parallèles à $x$.

| Mouvement demandé | Liaison et mouvement | Commande |
|---|---|---|
| Chariot 1 par rapport au bâti 0 | Glissière, translation rectiligne horizontale suivant $x$ | **V1** |
| Bras supérieur 2 par rapport au chariot 1 | Pivot en A, rotation autour de l’axe $(A,\vec{x})$ | **Deux vérins V2** |
| Bras 3 par rapport au bras supérieur 2 | Pivot en B, rotation autour de l’axe $(B,\vec{x})$ | **V3** |

Les deux vérins V2 agissent sur le bras supérieur aux points $D_1$ et $D_2$. Le vérin V3 agit sur le bras 3 en F et modifie son orientation par rapport au bras supérieur.

> [!PIEGE]
> Une tige de vérin coulisse dans le corps du vérin. Son effort peut faire tourner une pièce articulée lorsqu’il s’exerce à distance de l’axe du pivot.

### Q1.2.2

> [!INDICATION]
> Isoler l’ensemble plateforme et vache. Choisir le sens positif vers le haut et tenir compte des indications des capteurs lorsque la plateforme est vide.

#### Solution

La tare compense le poids propre de la plateforme. À l’équilibre, il reste quatre efforts vers le haut et le poids de l’animal vers le bas. La projection sur l’axe vertical donne

$$P_1+P_2+P_3+P_4-P=0$$

Le poids de la vache a donc pour norme

$$\boxed{P=P_1+P_2+P_3+P_4}$$

> [!METHODE]
> Les capteurs sont étalonnés en newtons. Une division par l’intensité de la pesanteur servirait à obtenir la masse en kilogrammes.

### Q1.2.3

> [!INDICATION]
> Sur la plateforme, placer l’origine en $C_4$. Repérer les deux coins éloignés de l’axe $y$, puis les deux coins éloignés de l’axe $x$.

> [!INDICATION]
> Dans chaque formule, la fraction représente la part du poids portée par un bord.

#### Solution

Le dénominateur commun aux deux relations de la page 5 est le poids calculé à partir des quatre capteurs.

$$
\begin{aligned}
P&=P_1+P_2+P_3+P_4\\
&=(1\,670+1\,770+1\,425+1\,520)\ \mathrm{N}\\
&=6\,385\ \mathrm{N}
\end{aligned}
$$

Les contributions à chaque coordonnée se lisent sur le schéma de la page 4.

| Coordonnée | Coins dont la coordonnée est non nulle | Distance à l’axe opposé | Somme des efforts |
|---|---|---:|---:|
| $X_v$ | $C_1$ et $C_3$ | 2 500 mm | 3 095 N |
| $Y_v$ | $C_1$ et $C_2$ | 880 mm | 3 440 N |

On obtient l’abscisse en multipliant la longueur de la plateforme par la part du poids portée par le bord opposé à l’axe $y$.

$$
\begin{aligned}
X_v&=2\,500\,\frac{P_1+P_3}{P}\ \mathrm{mm}\\
&=2\,500\,\frac{3\,095}{6\,385}\ \mathrm{mm}\\
&\approx\boxed{1\,212\ \mathrm{mm}}
\end{aligned}
$$

Pour l’ordonnée, le même raisonnement s’applique dans la largeur.

$$
\begin{aligned}
Y_v&=880\,\frac{P_1+P_2}{P}\ \mathrm{mm}\\
&=880\,\frac{3\,440}{6\,385}\ \mathrm{mm}\\
&\approx\boxed{474\ \mathrm{mm}}
\end{aligned}
$$

**Contrôle.** Le premier bord porte moins de la moitié du poids. L’abscisse doit donc être inférieure à 1 250 mm. Le second en porte plus de la moitié, ce qui confirme une ordonnée supérieure à 440 mm.

### Q1.2.4

> [!INDICATION]
> Étudier séparément le numérateur et le dénominateur de l’expression de $X_v$. Chercher ensuite dans le DT4 la liaison qui permet de déplacer toute l’unité suivant cet axe.

#### Solution

À poids total constant, les efforts $P_1$ et $P_3$ augmentent ensemble. La fraction portée par l’avant augmente, donc **$X_v$ augmente**.

Le **vérin V1** déplace le chariot suivant $x$. Ce chariot porte l’ensemble du bras. En suivant l’avance de la vache, il maintient l’unité sous le pis.

### Q1.2.5

> [!INDICATION]
> Comment passer du repérage global de l’animal à la mise en place des gobelets ?

#### Solution

La plateforme fournit à chaque instant la répartition du poids entre les quatre coins. La commande en déduit la position de la vache dans le plan horizontal. Le système laser TDS affine le repérage au niveau des trayons.

Le vérin V1 déplace l’ensemble suivant la longueur du box. Les deux vérins V2 et le vérin V3 font tourner les éléments du bras et ajustent la position de l’unité en largeur et en hauteur. **En actualisant les mesures et en commandant ces mouvements, le robot peut assurer automatiquement la pose des gobelets et suivre les déplacements de la vache pendant la traite.**

## 1.3 Comment gérer les différents outils de la ferme ?

Le réseau relie les appareils à la station de travail. L’unité de commande de l’éclairage communique avec les boîtiers des lampes par un bus de terrain.

**Rappel de cours.** Le préfixe IPv4 indique combien des 32 bits de l’adresse identifient le réseau. En ASCII, le code de chaque caractère peut s’écrire avec deux chiffres hexadécimaux.

### Q1.3.1

> [!INDICATION]
> Déterminer d’abord combien de robots il faut pour la totalité du troupeau. Dans le DT5, distinguer la plage réservée à ces robots de la ligne « Extension ».

> [!INDICATION]
> Regrouper les bits du masque par huit. Pour obtenir l’adresse du réseau, mettre à zéro tous les bits réservés à l’hôte.

#### Solution

Chaque robot peut traire 150 vaches. Il en faut donc **deux** pour le troupeau de 250. Dans la plage réservée de `10.4.1.2` à `10.4.1.10`, on peut retenir **`10.4.1.2` et `10.4.1.3`**.

Le préfixe `/24` correspond à trois octets de huit bits à 1, suivis d’un octet de huit bits à 0. Chaque octet de huit bits à 1 vaut 255 en décimal.

| Propriété | Valeur | Justification |
|---|---|---|
| Masque | **`255.255.255.0`** | 24 bits de réseau |
| Adresse du réseau | **`10.4.1.0`** | Dernier octet à zéro |
| Nature du réseau | **Privé** | Appartenance au bloc `10.0.0.0/8` du DT6 |
| Adresse de diffusion | `10.4.1.255` | Tous les bits d’hôte à 1 |

Les adresses jusqu’à `10.4.1.80` sont réservées à des usages déjà définis. Le DT5 prévoit pour les extensions la plage **`10.4.1.81` à `10.4.1.254`**. Les quatre caméras peuvent recevoir `10.4.1.81`, `10.4.1.82`, `10.4.1.83` et `10.4.1.84`.

> [!PIEGE]
> Le masque définit le réseau. La ligne « Extension » du DT5 précise quelles adresses restent disponibles pour de nouveaux usages.

### Q1.3.2

> [!INDICATION]
> Dans la capture de la page 6, suivre la trame sélectionnée. Repérer l’en-tête IPv4, la ligne qui détaille les ports puis la zone des données encadrée en rouge.

> [!INDICATION]
> Utiliser la table du DT5 pour lire chaque octet séparément. Le premier chiffre hexadécimal indique la ligne et le second la colonne.

#### Solution

La trame 10 présente un segment **TCP** transportant les données HTTP. Dans l’en-tête IPv4, le champ `Src` contient **`109.27.63.109`**. Le champ `Dst` contient l’adresse de destination `192.168.1.14`.

À la ligne `0220`, on lit `32 34 32` dans la colonne hexadécimale, en face des trois points d’interrogation.

| Position | Code hexadécimal | Caractère ASCII |
|---|---|---|
| Centaines | `32` | `2` |
| Dizaines | `34` | `4` |
| Unités | `32` | `2` |

Le nombre transmis est donc **242 vaches**. L’effectif de 250 vaches donné dans l’énoncé sert au dimensionnement de l’exploitation.

> [!METHODE]
> Pour retrouver le code ASCII d’un chiffre, ajouter sa valeur au code hexadécimal `30` du caractère `0`.

### Q1.3.3

> [!INDICATION]
> Quelle grandeur exprime la quantité de lumière fournie pour chaque watt consommé ? Vérifier quelles données du DT7 permettent de la calculer.

> [!INDICATION]
> Pour DR1, lire le nombre de caractères de chaque champ sur le schéma de trame. Rechercher chacun de ces caractères dans la table ASCII du DT5.

#### Solution

**Choix du projecteur.** Le flux lumineux $\Phi$ s’exprime en lumens. La puissance électrique active $P$ s’exprime en watts. L’efficacité lumineuse en lumens par watt est

$$\eta_{\mathrm{lum}}=\frac{\Phi}{P}$$

Le 400 W est le plus efficace si

$$\frac{\Phi_{400}}{400}>\frac{\Phi_{250}}{250}$$

En multipliant les deux membres par 400, on obtient le seuil de comparaison

$$\boxed{\Phi_{400}>1{,}6\,\Phi_{250}}$$

On choisirait donc **le 400 W au-dessus de ce seuil et le 250 W en dessous**. À égalité, les deux donnent le même flux par watt. Le DT7 fournit 1,3 A pour le 250 W et 2,3 A pour le 400 W sous 230 V. Ces données électriques ne permettent pas de déduire les flux lumineux. **Le choix d’un modèle précis reste indéterminé.**

**Trame de la lampe 18.** Le DT7 donne `:` pour le départ et deux caractères pour le numéro du boîtier. Le caractère `:` se lit à la ligne 3, colonne A de la table. Les deux caractères du numéro imprimé sont `1` et `8`. On reporte les codes en hexadécimal sur le **DR1**.

| START | Adresse | Fonction | Données | LCR | END |
|---|---|---|---|---|---|
| **`3A`** | **`31 38`** | `XXXX` | `XXXX` | `XXXX` | `0D0A` |

> [!PIEGE]
> La plus grande puissance électrique ne garantit pas la meilleure efficacité. Il faut comparer les lumens produits pour chaque watt absorbé.

### Q1.3.4

> [!INDICATION]
> Donner un exemple d’extension du réseau et deux décisions que l’éleveur peut prendre à partir des mesures disponibles.

#### Solution

La plage d’extension compte 174 adresses. L’installation de quatre caméras en laisse 170 si elle était initialement libre. Les robots disposent de leur propre plage. **L’architecture permet donc d’étendre l’équipement de la ferme.**

Le suivi individuel de la production et du poids aide à adapter le complément alimentaire et les intervalles de traite. L’éleveur peut surveiller le troupeau à distance et partager les données utiles avec les partenaires autorisés.

La programmation par emplacement et le capteur de luminosité limitent les allumages inutiles. **L’éclairage peut ainsi favoriser la production tout en maîtrisant la dépense électrique.** Le gain de 6 à 10 % cité est une moyenne liée à une bonne luminosité. Le gain de cette ferme reste à mesurer.

## 1.4 Comment diminuer l’empreinte carbone du fonctionnement de la ferme ?

**Mise en place d’un champ solaire**

On compare le module à son modèle, puis on étudie l’effet de l’ombre et la commande du refroidissement.

**Rappel de cours.** À circuit ouvert, l’intensité est nulle. En court-circuit, la tension est nulle. Dans les deux cas la puissance fournie, produit de la tension par l’intensité en courant continu, est nulle. Le maximum se trouve entre ces extrémités.

### Q1.4.1

> [!INDICATION]
> Relever les champs de la fenêtre du DT11 dans l’ordre et rechercher les paramètres correspondants dans le DT8, dans la rubrique de mesure demandée.

> [!INDICATION]
> Pour chaque irradiance du DR2, suivre la même courbe jusqu’aux deux axes. Vérifier le pas des graduations sur chacun des deux graphiques avant de comparer.

#### Solution

**Paramètres du modèle.** On relève les caractéristiques du FD135GH-2P à $1\,000\ \mathrm{W\,m^{-2}}$. La température des cellules figure sur le relevé constructeur et dans la fenêtre du DT11.

| Champ du DT11 | Valeur |
|---|---:|
| Courant de court-circuit | 8,37 A |
| Tension à circuit ouvert | 22,1 V |
| Tension à puissance maximale | 17,7 V |
| Intensité à puissance maximale | 7,63 A |
| Nombre de cellules | 36 |
| Température | 25 °C |

Un contrôle consiste à retrouver la puissance nominale du DT8 à l’aide des deux valeurs mesurées au même point de fonctionnement.

$$
\begin{aligned}
P_{\max}&=U_{\mathrm{m}} I_{\mathrm{m}}\\
&=17{,}7\times7{,}63\ \mathrm{W}\\
&\approx135\ \mathrm{W}
\end{aligned}
$$

**Comparaison sur DR2.** On lit $I_{\mathrm{cc}}$ sur l’axe vertical au début du palier et $U_{\mathrm{co}}$ sur l’axe horizontal à la fin de la chute de courant. Sur le DT11, on prolonge légèrement les tracés jusqu’aux axes.

| Irradiance en W/m² | DT8 $I_{\mathrm{cc}}$ | DT8 $U_{\mathrm{co}}$ | Simulation $I_{\mathrm{cc}}$ | Simulation $U_{\mathrm{co}}$ |
|---:|---:|---:|---:|---:|
| 1 000 | 8,4 A | 22 V | 8,5 A | 22,5 V |
| 600 | 5,0 A | 21,7 V | 5,0 A | 21,7 V |
| 200 | 1,7 A | 20,5 V | 1,7 A | 20,6 V |

La première ligne est celle du DR2. Les lectures suivantes sont approchées. À 600 W/m², par exemple, le troisième tracé en partant du haut a un palier à 5 A et coupe l’axe des tensions un peu avant 22 V.

Sur la ligne déjà remplie, on rapporte les écarts aux valeurs du constructeur.

$$
\begin{aligned}
\varepsilon_I&=100\,\frac{8{,}5-8{,}4}{8{,}4}\\
&\approx1{,}2\,\%
\end{aligned}
$$

$$
\begin{aligned}
\varepsilon_U&=100\,\frac{22{,}5-22}{22}\\
&\approx2{,}3\,\%
\end{aligned}
$$

Les autres écarts sont de l’ordre de la précision de lecture. Dans les deux séries, le courant diminue beaucoup plus que la tension quand l’irradiance baisse. **Le modèle est satisfaisant pour les grandeurs testées.**

> [!PIEGE]
> La tension maximale supportée de 1 000 V est une limite électrique. Pour paramétrer le module, chercher la tension mesurée lorsque le courant est nul et celle qui correspond au maximum du produit $UI$.

### Q1.4.2

> [!INDICATION]
> Examiner toute la courbe puissance-tension du DT9. Comparer les hauteurs des sommets avant de projeter le point retenu sur les axes.

#### Solution

Sous l’ombrage représenté, le premier sommet est un peu à gauche de 10 V et légèrement au-dessus de 70 W. Le second se situe vers 20 V et 33 W. Le maximum global correspond donc au premier sommet.

$$\boxed{U_{\mathrm{m}}\approx9{,}5\ \mathrm{V}}$$

$$\boxed{P_{\max}\approx72\ \mathrm{W}}$$

L’algorithme **MPPT** adapte le point de fonctionnement électrique du champ pour en extraire la plus grande puissance disponible. Il doit renouveler cette recherche quand l’éclairement ou l’ombrage change.

> [!METHODE]
> Sur un graphique puissance-tension, on lit directement la puissance en ordonnée. Sur un graphique courant-tension, on calcule le produit des deux coordonnées pour obtenir la puissance.

### Q1.4.3

> [!INDICATION]
> Écrire séparément les trois conditions de départ du cycle. Dans le DT10, vérifier à quel état physique du réservoir correspond un signal de flotteur à 1.

> [!INDICATION]
> Suivre les flèches du DR3. Les deux décomptes se font dans des états successifs dont la durée totale est imposée.

#### Solution

On appelle $T$ le résultat du test de température $\mathrm{tst}>\mathrm{VseuilTemp}$.

On appelle $L$ le résultat du test de luminosité $\mathrm{pho}>\mathrm{VseuilLux}$.

Le flotteur indique `flo = 0` quand il reste de l’eau. Il faut donc prendre la négation de `flo` et la combiner par un ET logique avec les deux tests de seuil. La transition de départ du **DR3** porte la condition

$$\boxed{A=T\land L\land\overline{\mathrm{flo}}}$$

La pompe est active pendant le premier décompte. Le second correspond au reste du cycle.

$$
\begin{aligned}
t_2&=t_{\mathrm{cycle}}-t_1\\
&=(5\times60-90)\ \mathrm{s}\\
&=210\ \mathrm{s}
\end{aligned}
$$

| État | Action à inscrire sur le DR3 | Suite du cycle |
|---|---|---|
| Arrêt | Initialiser **`timer1` à 90 s** et **`timer2` à 210 s**. Garder `pmp = 0`. | Attendre que la condition d’activation soit vraie. |
| Marche cycle | **`pmp = 1`** | Décompter `timer1`, puis passer à « Arrêt cycle ». |
| Arrêt cycle | **`pmp = 0`** | Décompter `timer2`, puis revenir à « Arrêt ». |

> [!PIEGE]
> Pour contrôler le signe logique du flotteur, tester le cas d’une cuve vide avec deux seuils dépassés. Le départ doit rester impossible.

### Q1.4.4

> [!INDICATION]
> Partir de l’énergie reçue par mètre carré et par jour. Éliminer successivement les unités « par mètre carré » et « par jour ».

#### Solution

On interprète les 3,85 kWh/m² par jour comme l’énergie solaire $H$ reçue en une journée par mètre carré. La surface utile $S$ est de 74 m². On applique une seule fois le rendement global $\eta$ de 11,25 %, soit 0,1125.

La production électrique d’une journée moyenne vaut

$$
\begin{aligned}
E_{\mathrm{jour}}&=H S\eta\\
&=3{,}85\times74\times0{,}1125\ \mathrm{kWh}\\
&=32{,}05125\ \mathrm{kWh}
\end{aligned}
$$

Sur l’année, en gardant la valeur intermédiaire avant arrondi, on trouve

$$
\begin{aligned}
E_{\mathrm{PV}}&=365\,E_{\mathrm{jour}}\\
&=365\times32{,}05125\ \mathrm{kWh}\\
&\approx\boxed{11\,699\ \mathrm{kWh}}
\end{aligned}
$$

**La production annuelle est d’environ 11,7 MWh.** L’onduleur convertit l’électricité continue des modules en électricité alternative injectée sur le réseau.

> [!PIEGE]
> Le gain maximal annoncé pour OPALE est instantané. On ne peut pas l’appliquer à chaque heure de l’année.

## Mise en place d’un échangeur thermique

Le lait traverse l’échangeur puis entre dans le tank. Le groupe frigorifique assure le refroidissement complémentaire jusqu’à 4 °C.

**Rappel de cours.** Sans changement d’état, la chaleur échangée dépend de la masse, de la capacité thermique massique et de l’écart de température. Un écart a la même valeur numérique en kelvins et en degrés Celsius.

### Q1.4.5

> [!INDICATION]
> Suivre le lait sur le schéma de la page 9. Retenir les températures immédiatement à l’entrée et à la sortie du refroidisseur à plaques.

> [!INDICATION]
> La chaleur reçue par l’eau est positive. Utiliser la baisse de température du lait en valeur absolue, puis convertir le résultat en kilowattheures en tenant compte du préfixe « kilo ».

#### Solution

Le lait arrive à 35 °C et sort de l’échangeur à 20 °C. La baisse de température dans cet appareil est donc de 15 °C. La masse de lait produite en un an est de 1 751 000 kg. Le sujet donne une capacité thermique massique de $3\,750\ \mathrm{J\,kg^{-1}\,K^{-1}}$.

En supposant que toute la chaleur retirée au lait par l’échangeur passe à l’eau, on obtient

$$
\begin{aligned}
E_j&=m C\,\Delta\theta\\
&=1\,751\,000\times3\,750\times15\ \mathrm{J}\\
&=\boxed{98\,493\,750\,000\ \mathrm{J}}
\end{aligned}
$$

Une puissance de 1 000 W maintenue pendant 3 600 s correspond à un kilowattheure, soit $3{,}6\times10^6$ joules. Ainsi,

$$
\begin{aligned}
E_j&=\frac{98\,493\,750\,000}{3\,600\,000}\ \mathrm{kWh}\\
&\approx\boxed{27\,359\ \mathrm{kWh}}
\end{aligned}
$$

L’eau du réseau récupère **27,4 MWh de chaleur par an** environ. Elle peut servir au lavage ou aux abreuvoirs en hiver.

### Q1.4.6

> [!INDICATION]
> Comparer les températures d’entrée dans le tank, avant et après installation. La température de stockage reste la même.

> [!INDICATION]
> Utiliser la consommation du groupe frigorifique fournie en Wh par kilogramme et par degré. Calculer séparément les deux consommations permet de contrôler le gain.

#### Solution

Le tank consomme en moyenne 0,9 Wh par kilogramme refroidi d’un degré. On note $c_{\mathrm{tank}}$ cette consommation spécifique. Avec une masse annuelle $m$ en kilogrammes, la consommation électrique en kWh s’écrit

$$E_{\mathrm{tank}}=\frac{m\,c_{\mathrm{tank}}\,\Delta\theta_{\mathrm{tank}}}{1\,000}$$

| Situation | Parcours du lait dans le tank | Baisse à assurer | Électricité consommée sur l’année |
|---|---|---:|---:|
| Sans échangeur | De 35 °C à 4 °C | 31 °C | 48 852,9 kWh |
| Avec échangeur | De 20 °C à 4 °C | 16 °C | 25 214,4 kWh |

Le gain annuel est la différence entre ces deux consommations.

$$
\begin{aligned}
G_{\mathrm{tank}}&=E_{\mathrm{sans}}-E_{\mathrm{avec}}\\
&=(48\,852{,}9-25\,214{,}4)\ \mathrm{kWh}\\
&=\boxed{23\,638{,}5\ \mathrm{kWh}}
\end{aligned}
$$

> [!METHODE]
> Pour les mêmes 15 °C, la capacité thermique massique donne la chaleur transférée et la consommation spécifique du tank donne la dépense électrique évitée. Seule cette dernière intervient dans le bilan électrique.

## Synthèse

### Q1.4.7

> [!INDICATION]
> Vérifier à quel effectif et à quelle durée se rapporte la consommation supplémentaire annoncée en bas de la page 9.

#### Solution

Chaque vache entraîne une dépense supplémentaire annuelle de 365 kWh pour la traite robotisée. Pour l’effectif $N$ de la ferme et l’énergie annuelle $e$ par vache, on a

$$
\begin{aligned}
E_{\mathrm{sup}}&=N e\\
&=250\times365\ \mathrm{kWh}\\
&=\boxed{91\,250\ \mathrm{kWh}}
\end{aligned}
$$

Le surcoût énergétique est de **91 250 kWh par an** pour l’ensemble du troupeau de 250 vaches. La donnée par vache est déjà annuelle.

### Q1.4.8

> [!INDICATION]
> Identifier la quantité qui représenterait une compensation de 100 %. Pour le numérateur, reprendre l’estimation indiquée à la fin de la partie.

#### Solution

En conservant un chiffre après la virgule, la production photovoltaïque et l’économie électrique du tank donnent le bilan annuel suivant.

$$
\begin{aligned}
E_{\mathrm{total}}&=E_{\mathrm{PV}}+G_{\mathrm{tank}}\\
&\approx(11\,698{,}7+23\,638{,}5)\ \mathrm{kWh}\\
&\approx35\,337{,}2\ \mathrm{kWh}
\end{aligned}
$$

Ce calcul confirme l’ordre de grandeur de l’estimation de 35 000 kWh donnée pour la synthèse. Avec cette estimation, le pourcentage compensé vaut

$$
\begin{aligned}
p&=100\,\frac{E_{\mathrm{apport}}}{E_{\mathrm{sup}}}\\
&=100\,\frac{35\,000}{91\,250}\\
&\approx\boxed{38{,}4\,\%}
\end{aligned}
$$

Le solde annuel à compenser vaut donc

$$
\begin{aligned}
E_{\mathrm{reste}}&=E_{\mathrm{sup}}-E_{\mathrm{apport}}\\
&=(91\,250-35\,000)\ \mathrm{kWh}\\
&=\boxed{56\,250\ \mathrm{kWh}}
\end{aligned}
$$

**Le projet présente un intérêt réel.** Il **compense un peu plus du tiers de la surconsommation** et va dans le sens de l’objectif de réduction de l’empreinte carbone de la ferme. Il laisse toutefois un solde de **56 250 kWh par an**. Seul le prérefroidissement réduit directement la consommation de la ferme. Toute la production solaire est injectée sur le réseau. Le pourcentage mesure une compensation annuelle en énergie.

## Partie 2 — La structure du bâtiment peut-elle supporter l’ajout des panneaux photovoltaïques ?

On compare le même portique avant et après la pose. Le DT12 donne les contraintes dans l’acier. Le DR4 donne les déplacements verticaux. Leurs maxima peuvent se trouver à des endroits différents.

## 2.1 Modélisation du bâtiment sans les panneaux photovoltaïques

**Rappel de cours.** Une contrainte se mesure en pascals, soit en newtons par mètre carré. La limite d’élasticité et la contrainte de von Mises permettent d’évaluer la marge avant déformation permanente.

### Q2.1.1

> [!INDICATION]
> Former le rapport qui indique combien de fois la contrainte maximale calculée tient dans la limite d’élasticité. Vérifier que les deux contraintes sont dans la même unité.

#### Solution

Sans panneaux, la contrainte maximale $\sigma_0$ est de 26 955 320 Pa, soit environ 27 MPa. La limite d’élasticité $R_e$ de l’acier est de 275 MPa. Le coefficient de sécurité est donc de l’ordre de dix. En conservant les valeurs du sujet en pascals, on obtient

$$
\begin{aligned}
s&=\frac{R_e}{\sigma_0}\\
&=\frac{275\times10^6}{26\,955\,320}\\
&\approx\boxed{10{,}2}
\end{aligned}
$$

Ce coefficient est sans unité. Dans la configuration initiale simulée, la sollicitation maximale reste très inférieure à la limite d’élasticité.

### Q2.1.2

> [!INDICATION]
> Sur la première vue du DR4, chercher la nuance de gris associée au déplacement le plus important en valeur absolue. Vérifier le signe des valeurs de l’échelle.

#### Solution

La légende $U_Z$ donne les déplacements en millimètres. La teinte la plus foncée correspond à la valeur la plus négative. Sur la figure supérieure du **DR4**, entourer **le faîtage et les extrémités des deux traverses qui s’y rejoignent**.

$$\boxed{U_{Z,0}=-5{,}835\ \mathrm{mm}}$$

Le signe indique un déplacement vers le bas. On inscrit **5,835 mm vers le bas** dans la case de déplacement maximal et on conserve cette amplitude comme flèche initiale $f_0$.

> [!PIEGE]
> L’échelle de déformation 30 amplifie la forme dessinée pour rendre le déplacement visible. Les valeurs en millimètres de la légende sont directement exploitables.

## 2.2 Ajout de panneaux photovoltaïques

**Rappel de cours.** Une masse s’exprime en kg. Son poids s’obtient en la multipliant par $g$. Pour une charge uniformément répartie, la charge linéique en N/m est la force divisée par la longueur sur laquelle elle s’applique.

### Q2.2.1

> [!INDICATION]
> Compter les panneaux dans les deux directions sur la figure de la page 12. Comparer les dimensions du DT8 avec la cote du versant de la page 10 pour vérifier leur orientation.

> [!INDICATION]
> Partir du pignon où commence le champ. Reporter les axes des sections de 2 m en 2 m. Compter les axes sous les panneaux, puis déterminer la longueur totale des traverses correspondantes sur le versant équipé.

#### Solution

**Masse et poids.** Avec 70 panneaux de masse unitaire 10,9 kg, on trouve

$$
\begin{aligned}
M&=70\,m_{\mathrm{panneau}}\\
&=70\times10{,}9\ \mathrm{kg}\\
&=\boxed{763\ \mathrm{kg}}
\end{aligned}
$$

$$
\begin{aligned}
P_{\mathrm{PV}}&=M g\\
&=763\times9{,}81\ \mathrm{N}\\
&=7\,485{,}03\ \mathrm{N}
\end{aligned}
$$

**Répartition des panneaux.** Le champ occupe un seul versant. Les sept largeurs de module couvrent presque toute la longueur de la traverse de 5 m représentée sur la coupe.

| Direction | Nombre de panneaux | Dimension unitaire | Longueur couverte |
|---|---:|---:|---:|
| Du faîtage au bord du toit | 7 | 0,708 m | 4,956 m |
| Le long du bâtiment | 10 | 1,499 m | 14,99 m |

La première section se situe au pignon, à l’abscisse 0. Les suivantes sont à 2, 4, 6, 8, 10, 12 et 14 m. La section à 16 m se trouve au-delà de la zone couverte. Il y a donc **huit traverses sous le champ**, à raison d’une traverse par section sur le versant chargé.

**Charge linéique.** Dans le modèle de répartition uniforme, chaque traverse reçoit un huitième du poids sur sa longueur $\ell$ de 5 m. En prenant $n$ traverses, on obtient

$$
\begin{aligned}
q&=\frac{P_{\mathrm{PV}}}{n\ell}\\
&=\frac{7\,485{,}03}{8\times5}\ \mathrm{N\,m^{-1}}\\
&\approx\boxed{187\ \mathrm{N\,m^{-1}}}
\end{aligned}
$$

La charge s’exerce vers le bas. En multipliant 187 N/m par 40 m, on retrouve une force de 7 480 N, proche du poids total.

### Q2.2.2

> [!INDICATION]
> Utiliser les vues du bas des deux documents. Sur DT12, chercher l’étiquette « Max ». Sur DR4, relire la légende propre à cette seconde simulation.

#### Solution

Le détail de la jonction entre le poteau et la traverse sur le DT12 donne, avec les panneaux,

$$\boxed{\sigma_1=32\,988\,584\ \mathrm{N\,m^{-2}}}$$

Sur la figure inférieure du **DR4**, il faut entourer **la partie la plus sombre du toit au voisinage du faîtage**, là où les deux traverses se rejoignent. La graduation extrême vaut

$$\boxed{U_{Z,1}=-7{,}104\ \mathrm{mm}}$$

La case du DR4 reçoit donc **7,104 mm vers le bas**. Cette amplitude est la nouvelle flèche $f_1$.

> [!PIEGE]
> Le cercle déjà dessiné sur DT12 repère la zone à forte contrainte près du poteau. Sur DR4, la consigne porte sur l’endroit où le toit descend le plus.

### Q2.2.3

> [!INDICATION]
> Pour chaque grandeur, calculer la variation par rapport à la situation initiale. Pour les déplacements, comparer les amplitudes des flèches.

> [!INDICATION]
> Contrôler les deux calculs en multipliant chaque valeur initiale par le facteur correspondant à la hausse autorisée.

#### Solution

**Contrainte.** La référence est la contrainte maximale du portique sans panneaux.

$$
\begin{aligned}
p_\sigma&=100\,\frac{\sigma_1-\sigma_0}{\sigma_0}\\
&=100\,\frac{32\,988\,584-26\,955\,320}{26\,955\,320}\\
&\approx\boxed{22{,}38\,\%}
\end{aligned}
$$

**Flèche.** La toiture s’abaisse de 1,269 mm supplémentaires. La hausse se calcule par rapport aux 5,835 mm de départ.

$$
\begin{aligned}
p_f&=100\,\frac{f_1-f_0}{f_0}\\
&=100\,\frac{7{,}104-5{,}835}{5{,}835}\\
&\approx\boxed{21{,}75\,\%}
\end{aligned}
$$

On peut vérifier la décision en comparant directement les résultats aux plafonds, obtenus en multipliant les valeurs initiales par 1,25.

| Critère | Maximum autorisé par le sujet | Valeur simulée avec panneaux |
|---|---:|---:|
| Contrainte équivalente | 33 694 150 Pa | 32 988 584 Pa |
| Flèche | 7,294 mm environ | 7,104 mm |

Les deux augmentations sont inférieures à 25 %. **Le bâtiment peut recevoir les 70 panneaux dans les conditions de charge étudiées.**

## Bilan

- **Du capteur au mouvement.** Une somme d’efforts donne le poids. Leur répartition localise l’animal. Les liaisons indiquent ensuite quel actionneur peut corriger un déplacement.
- **Des données à la décision.** Pour décoder une trame, séparer les adresses, le protocole et les données. Pour choisir un projecteur, vérifier que la fiche fournit bien le flux en lumens nécessaire au calcul de l’efficacité.
- **De la puissance à l’énergie.** Distinguer le maximum instantané d’un module, la production annuelle du champ et l’économie du groupe frigorifique. Le bilan retient **38,4 % de compensation**.
- **De la simulation à la conclusion.** Lire chaque échelle avec son unité et conserver la même référence avant et après la modification. Les hausses de **22,38 %** pour la contrainte et **21,75 %** pour la flèche valident les deux critères.

Pour s’entraîner, refaire la Q1.2.3 avec quatre efforts identiques. La projection doit coïncider avec le centre de la plateforme.
