# Bac technologique STI2D — Boiséo 2022 STI2D EE 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f0b2fe6c5978ad69711be88e7ee8b807210b175a#diff-0de2d525a91cae9c5de7a7cc93c6d2395b16b11f33f1a6bce40957a2cad0229f) |

## Présentation du sujet

Cette épreuve de quatre heures, passée le 12 mai 2022, étudie le complexe aquatique Boiséo à La Broque. Elle demande de justifier des choix d’aménagement, de chauffage et de protection à partir de plans, de documents techniques et de données d’exploitation. La calculatrice est autorisée dans les conditions indiquées par le sujet.

| Épreuve | Organisation | Notions mobilisées |
|---|---|---|
| Partie commune (12 points, 2 h 30 indicatives) | Parties 1, 2, 5 et 6 obligatoires. Choisir la partie 3 ou la partie 4. | Lecture de diagramme d’exigences, échelle et pente, compression axiale ou adressage et logique, bilans de puissance et d’énergie. |
| Énergies et Environnement (8 points, 1 h 30 indicative) | Parties A, B et C obligatoires. | Conversion solaire thermique, COP et SCOP, schéma électrique et choix des protections. |

Les deux options sont corrigées ci-dessous. Pour choisir à l’épreuve, parcourir d’abord le DT4 et le DR1. Les questions de lecture directe et les calculs courts sont de bons points d’entrée. Les passages les plus sensibles demandent de choisir le bon repère dans un document ou la bonne hypothèse de calcul, notamment pour le plan à l’échelle, le tableau de la PAC et le circuit électrique. Garder quelques minutes pour remplir les documents réponses et vérifier les unités.

## Partie 1 — Pourquoi le savoir-nager est-il un enjeu sociétal préoccupant ?

Le DT1 est un graphique statistique, le DT2 un diagramme d’exigences. Dans le premier, la légende identifie la grandeur commune à tous les points d’une courbe. Dans le second, les numéros d’exigence et leurs liens permettent de retrouver une donnée ou de rattacher une sous-exigence à un objectif.

### Q1.1

> [!INDICATION]
> Identifiez dans la légende la courbe des noyades totales. Repérez les sommets annotés et la signification de la zone grisée.

#### Solution

Les annotations de la courbe des **noyades accidentelles totales** désignent les trois premiers week-ends de juillet et les deuxième et troisième week-ends d’août. Le maximum atteint environ 67 noyades le premier week-end de juillet. L’été 2018 se distingue par **une canicule, de la fin juillet au début août**. Dans la zone grisée du DT1, le deuxième pic le plus élevé atteint environ 60 noyades le **premier week-end d’août**, vers le 5 août.

> [!METHODE]
> Les dates portées sous l’axe sont les repères des vendredis. Pour nommer un week-end, lisez d’abord les annotations attachées aux sommets.

### Q1.2

> [!INDICATION]
> Recherchez le cartouche du DT2 qui décrit le territoire de la communauté de communes et repérez le sous-ensemble demandé parmi ses habitants.

#### Solution

Dans le DT2, le cartouche 1.7.2 mentionne 26 communes et 21 338 habitants, dont **3 265 scolaires**. Ce dernier effectif répond à la question.

### Q1.3

> [!INDICATION]
> Cherchez la capacité dans le cartouche « Affluence ». Vérifiez les deux bornes de la catégorie dans le tableau de l’énoncé.

#### Solution

L’exigence « Affluence » du DT2 fixe une capacité maximale de **700 personnes**. La catégorie 3 inclut les effectifs allant de 301 à 700 personnes. **Boiséo est donc un ERP de catégorie 3.** L’énoncé fait commencer la catégorie 2 à 701 personnes.

### Q1.4

> [!INDICATION]
> Partez du cartouche d’identifiant 1 et relevez les exigences directement rattachées. Aidez-vous de leurs sous-exigences pour préciser le besoin couvert.

> [!INDICATION]
> Pour chaque exigence, demandez-vous si elle vise principalement les personnes, l’activité de la vallée ou les effets sur l’environnement.

#### Solution

On peut classer les exigences du « Bassin de vie » d’après leur finalité principale.

| Catégorie | Exigences et justification |
|---|---|
| Sociale | **1.1 Nager santé** organise l’apprentissage de la natation, le sport et la détente. **1.3 Accessibilité** permet à tous d’accéder à l’équipement. **1.6 Respecter les normes sanitaires** couvre la qualité de l’eau et de l’air. **1.8 Gestion de la sécurité** protège les usagers contre l’incendie et la noyade. |
| Économique | **1.7 Développement économique** vise l’attractivité de la vallée et s’appuie notamment sur une grande amplitude d’ouverture. |
| Environnementale | **1.2 Implanté local** réduit les trajets en bus. **1.4 Enveloppe** demande une insertion dans le paysage et la prise en compte des aléas naturels. **1.5 Gestion de l’énergie** vise une consommation raisonnée. |

Certains objectifs intéressent deux catégories. Pour 1.6, le contrôle de la qualité de l’air et de l’eau répond à un enjeu de santé, et la réduction de l’impact énergétique inscrite dans le cartouche relève de l’environnement.

### Q1.5

> [!INDICATION]
> Reliez les périodes à risque du graphique, la compétence que l’équipement doit développer en priorité et le public visé.

#### Solution

Les week-ends et la canicule favorisent la pratique de la baignade et peuvent augmenter le nombre de personnes exposées. Une aptitude insuffisante à nager accroît la vulnérabilité dans l’eau. Le DT1 date les événements à l’échelle de la population, tandis que la mise en situation présente le besoin d’apprentissage des scolaires. **Boiséo fait de l’apprentissage de la natation par les scolaires sa mission prioritaire** et offre aux élèves de la vallée un équipement de proximité. L’exigence de sécurité prévoit en plus un dispositif anti-noyade.

## Partie 2 — Comment faciliter l’accès des bassins aux personnes à mobilité réduite (P.M.R.) ?

Suivez le trajet d’un usager depuis sa place de stationnement jusqu’aux bassins. L’échelle convertit une longueur mesurée sur le dessin en longueur réelle. Une pente en pourcentage compare une dénivelée à une distance horizontale exprimée dans la même unité.

### Q2.1

> [!INDICATION]
> Examinez l’extrait de parking au bas du DT3. Repérez ce qui est dessiné à l’intérieur de chaque place et ce que désigne la flèche à côté.

#### Solution

Le **marquage au sol** est le pictogramme d’un fauteuil roulant visible sur chacune des places adaptées. La **signalisation verticale** prend la forme d’un panneau circulaire barré d’une croix et d’un panonceau portant le pictogramme du fauteuil roulant, à côté des emplacements. Ces deux indices aident à repérer les places réservées depuis l’accès au parking.

### Q2.2

> [!INDICATION]
> Identifiez les places destinées au public, puis appliquez le pourcentage et la règle d’arrondi prescrits par le DT3.

#### Solution

Le DT3 demande au minimum 2 % des places de stationnement pour le public. Pour les 120 places du parking automobile, le produit vaut

$$
0{,}02\times120=2{,}4
$$

Deux places resteraient sous le minimum demandé. On prend l’entier supérieur, soit **3 places adaptées**. Si l’on inclut aussi les 3 places de bus et les 8 emplacements de motos, on compte 131 places hors parc à vélos. Le produit $0{,}02\times131=2{,}62$ donne le même minimum après arrondi.

### Q2.3

> [!INDICATION]
> Mesurez les deux côtés d’un emplacement sur le plan à son format d’origine. Traduisez l’échelle en une correspondance entre millimètres sur le plan et mètres en réalité.

#### Solution

Sur le DT3 au format d’origine, la mesure donne environ **29 mm dans le sens de la longueur** et **19,6 mm dans le sens de la largeur**. À l’échelle $1/180$, un millimètre dessiné représente 180 mm réels, soit 0,18 m. La conversion générale est

$$
d_{\text{réel}}=180\,d_{\text{plan}}
$$

Après conversion des mesures du plan en mètres, la longueur vaut environ **5,2 m** ($180\times0{,}029$) et la largeur environ **3,5 m** ($180\times0{,}0196$).

> [!PIEGE]
> Une mesure à la règle sur une impression redimensionnée dépend du facteur d’impression. Imprimez le plan à sa taille d’origine pour appliquer l’échelle indiquée.

### Q2.4

> [!INDICATION]
> Comparez séparément longueur et largeur aux seuils du DT3, en mètres.

#### Solution

La longueur lue à l’échelle réelle, environ 5,2 m, dépasse le minimum de 5 m. La largeur, environ 3,5 m, dépasse celui de 3,30 m. **Les deux dimensions vérifient les minima** de l’arrêté cités dans le DT3. La conclusion porte sur les dimensions relevées.

### Q2.5

> [!INDICATION]
> Lisez les cotes aux deux extrémités de la zone 3 et relevez sa longueur. Calculez la dénivelée en faisant la différence des altitudes.

> [!INDICATION]
> Comparez ensuite les altitudes des deux extrémités de la zone 4 et repérez où cette zone se situe par rapport aux plans inclinés.

#### Solution

On monte de **325,18 m** à **325,62 m** sur **9,16 m**. La différence de niveau vaut 0,44 m. Pour la pente, on multiplie le rapport de cette dénivelée à la distance horizontale par 100.

$$
p=100\,\frac{z_{\mathrm{haut}}-z_{\mathrm{bas}}}{L_{\mathrm{h}}}
$$

$$
p=100\,\frac{0{,}44}{9{,}16}
$$

On obtient **4,8 %**, sous la limite usuelle de 5 %. Aux deux extrémités de la zone 4, le DT3 indique la même altitude, 325,62 m. Cette zone de 2 m de long est **le palier horizontal en haut de la zone 3 et en bas de la zone 5**. Il donne à l’usager la possibilité de s’arrêter à la transition entre les rampes. Le DT3 impose des paliers aux deux extrémités de chaque plan incliné et, à partir de 4 % de pente, tous les 10 m. La zone 3 mesure moins de 10 m entre ses deux paliers.

### Q2.6

> [!INDICATION]
> Relevez la longueur du trajet dans le pédiluve. Pour un tour de roue sans glissement, utilisez son périmètre en partant du diamètre fourni.

#### Solution

Le trajet dans le pédiluve mesure **4,29 m**. La roue arrière a pour diamètre 610 mm, soit 0,610 m. En deux tours, elle parcourt la distance suivante.

$$
d_{2}=2\pi D
$$

$$
d_{2}=2\pi\times0{,}610\ \mathrm{m}
$$

Il faut environ 3,83 m pour effectuer deux tours. **Les 4,29 m permettent deux rotations complètes** et satisfont donc le critère de nettoyage de l’énoncé.

## Partie 3 — Comment protéger les usagers contre les éléments climatiques ?

Cette option étudie le chemin des charges, du toit de l’auvent jusqu’au sol. Une charge en kN par mètre carré multipliée par une surface donne une force en kN. En compression axiale, la valeur absolue de la contrainte moyenne se calcule en divisant la force par la section résistante.

### Q3.1

> [!INDICATION]
> Repérez la surface de toit surlignée et déterminez par quel élément ses charges rejoignent le sol.

#### Solution

Le DT4 délimite une surface de toiture attribuée au poteau. Le poteau **soutient cette partie de l’auvent**. Il reprend le poids des éléments ainsi que la charge de neige correspondante et transmet les efforts à son appui au sol.

### Q3.2

> [!INDICATION]
> Vérifiez si les deux flèches du modèle sont axiales et si elles tendent à rapprocher ou à éloigner les extrémités du poteau.

#### Solution

La charge s’exerce vers le bas au sommet du poteau et la réaction d’appui vers le haut à sa base. Ces deux actions sont alignées sur l’axe et poussent les extrémités l’une vers l’autre. Le poteau subit donc une **compression axiale**.

### Q3.3

> [!INDICATION]
> Transformez chacune des deux charges surfaciques en une force sur la surface reprise, puis appliquez la combinaison pondérée du DT4.

#### Solution

Les charges par mètre carré sont $g$ pour le poids des éléments et $s_n$ pour la neige. Toutes deux s’expriment en kN·m⁻². On utilise la même aire reprise $S$ pour les deux actions.

$$
G=gS
$$

$$
S_n=s_nS
$$

Sur 34,76 m², les produits $0{,}28\times34{,}76$ et $0{,}45\times34{,}76$ donnent **$G\approx9{,}73\ \mathrm{kN}$** et **$S_n\approx15{,}64\ \mathrm{kN}$**. L’effort de calcul tient compte des coefficients affectés à chaque action.

$$
F=1{,}35G+1{,}5S_n
$$

En conservant les valeurs intermédiaires complètes, on obtient **$F\approx36{,}6\ \mathrm{kN}$**.

### Q3.4

> [!INDICATION]
> Divisez la force imposée, convertie en newtons, par la section du tube en millimètres carrés. Comparez la contrainte à la limite élastique par un rapport.

#### Solution

La force de 37 kN vaut 37 000 N. La section d’acier donnée vaut 2 703 mm². Avec la convention usuelle en traction, la contrainte de compression est négative. On utilise sa valeur absolue pour la comparaison.

$$
|\sigma|=\frac{F}{A}
$$

$$
|\sigma|=\frac{37\,000\ \mathrm{N}}{2\,703\ \mathrm{mm^2}}
$$

On obtient **13,7 MPa**, puisque 1 N·mm⁻² correspond à 1 MPa. Le coefficient de sécurité compare la limite d’élasticité de 235 MPa à l’amplitude de la contrainte obtenue.

$$
s=\frac{R_e}{|\sigma|}
$$

Le rapport donne **$s\approx17{,}2$**. La contrainte de calcul reste sous la limite d’élasticité. **La section du tube satisfait au critère de compression simple.**

> [!METHODE]
> Identifiez la section perpendiculaire à l’effort. La surface de toiture sert à calculer la charge. La section d’acier du tube sert à calculer la contrainte.

## Partie 4 — Comment contrôler l’accès à la piscine Boiséo ?

Cette option relie l’identification des équipements au fonctionnement de l’alarme. En IPv4, le masque sert à séparer le préfixe du réseau et les bits d’hôte. Pour l’alarme, les opérateurs ET, OU et NON permettent de traduire les cas de passage et l’acquittement.

### Q4.1

> [!INDICATION]
> Déterminez, avec le masque, quelle partie des adresses déjà inscrites doit être conservée. Réservez un dernier octet valide et distinct à chaque case grisée.

#### Solution

Le masque 255.255.255.0 fixe les trois premiers octets. Les adresses indiquées sur le DR1 donnent le préfixe **200.128.10**. Pour le dernier octet, on choisit parmi 1 à 254, en écartant 1, 2 et 20 déjà affectés. Voici une affectation possible.

| Client | Adresse proposée |
|---|---|
| Poste gestion 1 | **200.128.10.3** |
| Poste gestion bassin - piscine | **200.128.10.4** |
| Poste caisse 1 | **200.128.10.19** |
| Tourniquet 1 | **200.128.10.21** |
| Tourniquet 2 | **200.128.10.22** |

Le dernier octet peut prendre d’autres valeurs libres. Le masque est commun à tous les postes du DR1.

### Q4.2

> [!INDICATION]
> Comptez les combinaisons de bits d’hôte. Retirez les deux adresses réservées puis comptez tous les équipements qui occupent déjà une adresse.

#### Solution

Le dernier octet est composé de 8 bits, soit 256 combinaisons. Dans ce sous-réseau, 200.128.10.0 sert d’adresse de réseau et 200.128.10.255 d’adresse de diffusion. Il reste 254 adresses utilisables. Les deux postes de gestion, les deux caisses, les deux tourniquets, le serveur et le routeur en utilisent huit.

$$
N_{\mathrm{ajout}}=2^8-2-8
$$

Il reste **246 adresses** pour de nouveaux clients.

> [!PIEGE]
> Comptez aussi le serveur et l’interface locale du routeur dans les adresses déjà utilisées, même si leurs cases sont préremplies.

### Q4.3

> [!INDICATION]
> Interprétez chacun des deux produits logiques comme un cas où le passage est opposé au sens demandé.

> [!INDICATION]
> Examinez l’effet de l’acquittement sur le résultat après avoir combiné les deux cas de mauvais sens.

#### Solution

Le terme $\mathrm{SD}\land\mathrm{SED}$ détecte une sortie demandée avec rotation dans le sens d’entrée. Le terme $\mathrm{ED}\land\mathrm{SSD}$ détecte l’inverse. Leur OU est validé seulement quand AA vaut 0, ce qui se traduit par le dernier ET.

$$
\mathrm{ALARME}=((\mathrm{SD}\land\mathrm{SED})\lor(\mathrm{ED}\land\mathrm{SSD}))\land\lnot\mathrm{AA}
$$

La table du DR1 complétée est la suivante. Les quatre valeurs de la sortie ALARME à reporter sont en gras.

| SD | SED | ED | SSD | AA | ALARME |
|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 | 0 | **0** |
| 1 | 1 | 0 | 0 | 0 | **1** |
| 0 | 0 | 1 | 1 | 0 | **1** |
| 0 | 0 | 0 | 0 | 1 | **0** |
| 1 | 0 | 0 | 0 | 1 | 0 |
| 1 | 1 | 0 | 0 | 1 | 0 |
| 0 | 0 | 1 | 1 | 1 | 0 |

Par exemple, avec SD et SED à 1 et AA à 0, la première condition suffit à déclencher l’alarme. Dès que l’acquittement vaut 1, l’entrée inversée du dernier ET vaut 0 et force la sortie à 0.

### Q4.4

> [!INDICATION]
> Construisez le schéma de l’intérieur des parenthèses vers l’extérieur. Faites aboutir les deux tests de sens à un même bloc.

#### Solution

Les portes `&` sur SD et SED, puis sur ED et SSD, calculent les deux situations de mauvais sens. La porte `≥1` réunit leurs sorties. La troisième porte `&` prend le résultat du OU et la sortie inversée du bloc `1` alimenté par AA.

```text
SD  ──┐
      [&]───┐
SED ──┘     │
            [≥1]───┐
ED  ──┐     │      │
      [&]───┘      [&]── ALARME
SSD ──┘            │
AA  ──[1]▷─────────┘
```

On retrouve bien l’effet de l’acquittement sur les deux sens de passage.

## Partie 5 — Comment estimer les possibilités de récupération d’énergie solaire sur le toit de la piscine Boiséo et gérer le chauffage des bassins ?

Un rayonnement quotidien exprimé en kWh par mètre carré et par jour donne, une fois multiplié par la surface, une énergie par jour. Le rendement donne la fraction transformée en chaleur utile. Le document réponse introduit ensuite la commande d’un appoint en fonction d’une différence de températures.

### Q5.1

> [!INDICATION]
> Repérez les zones orange du DT5 et lisez les deux cotes correspondant à chacune. Calculez leurs aires avant de les additionner.

#### Solution

Le DT5 cote les deux surfaces exploitables. La terrasse 1 est assimilée à un rectangle de 23,79 m sur 10,48 m. Le rectangle de la terrasse 2, tourné sur le dessin, mesure 15,07 m sur 8,25 m.

$$
S_t=L_1\ell_1+L_2\ell_2
$$

$$
S_t=(23{,}79\times10{,}48+15{,}07\times8{,}25)\ \mathrm{m^2}
$$

Les contributions sont environ 249,32 m² et 124,33 m². Leur somme vaut environ **373,65 m²**, soit **374 m²** au mètre carré près.

### Q5.2

> [!INDICATION]
> Dans le tableau, repérez la colonne du rayonnement quotidien sur un plan horizontal. Cherchez la ligne qui regroupe l’année entière.

#### Solution

Le DT6 indique, à l’intersection de « Annuel » et de « Rayonnement solaire quotidien horizontal », **3,05 kWh·m⁻²·jour⁻¹**. C’est une énergie solaire moyenne reçue par mètre carré au cours d’un jour. Le tableau donne aussi les valeurs mensuelles, utiles pour apprécier la variation saisonnière.

### Q5.3

> [!INDICATION]
> Multipliez une énergie reçue par unité de surface par la surface imposée dans cette question. Vérifiez l’unité obtenue.

#### Solution

On applique les valeurs imposées par cette question, soit 3 kWh·m⁻²·jour⁻¹ et 350 m².

$$
W_{tq}=I\,S_t
$$

$$
W_{tq}=(3\times350)\ \mathrm{kWh\,jour^{-1}}
$$

Le résultat vaut **1 050 kWh·jour⁻¹**. Les mètres carrés se simplifient. Cette énergie correspond au rayonnement reçu avant conversion par les panneaux.

### Q5.4

> [!INDICATION]
> Écrivez le rendement comme une fraction de l’énergie reçue et reprenez la valeur de $W_{tq}$ donnée ici.

#### Solution

Pour 80 % de rendement, chaque kWh incident fournit en moyenne 0,80 kWh thermique. Le rendement s’identifie au quotient de l’énergie utile par l’énergie reçue, d’où

$$
W_{\mathrm{psth}}=\eta W_{tq}
$$

$$
W_{\mathrm{psth}}=(0{,}80\times1\,000)\ \mathrm{kWh\,jour^{-1}}
$$

L’énergie récupérée par les panneaux vaut **800 kWh·jour⁻¹** avec la valeur imposée.

### Q5.5

> [!INDICATION]
> Écrivez l’écart comme la température du fluide diminuée de celle de l’eau des bassins, puis isolez la température du fluide du côté gauche comme dans le losange.

> [!INDICATION]
> Pour choisir l’état de la PAC, reprenez le texte du DR2 à la fois quand l’écart dépasse le seuil et quand il vaut exactement le seuil.

#### Solution

Le losange teste le cas où l’écart dépasse 50 °C.

$$
T_{\mathrm{cps}}-T_b>50\,^\circ\mathrm{C}
$$

Dans la forme du DR2, ce test s’écrit

$$
T_{\mathrm{cps}}>T_b+50\,^\circ\mathrm{C}
$$

On inscrit donc **$T_b+50\,^\circ\mathrm{C}$** dans la case du losange.

- **OUI** — ChPC prend la valeur **« ARRÊT »**, car l’apport solaire est considéré comme suffisant.
- **NON** — ChPC prend la valeur **« MARCHE »**, aussi bien sous le seuil qu’à l’égalité.

La boucle reprend avec une nouvelle lecture des deux températures. Le DR2 réserve le gaz à la mise en chauffe initiale des bassins dans cette logique de commande.

## Partie 6 — Comment optimiser la gestion des énergies pour le chauffage de l’eau des bassins, de l’eau chaude sanitaire et des locaux ?

Une puissance mesure un débit d’énergie. Pour une puissance constante, l’énergie est le produit de la puissance par la durée. Un bilan de puissance permet de dimensionner un appoint. Un bilan d’énergie permet d’évaluer ce qu’exige la mise en température du volume d’eau.

### Q6.1

> [!INDICATION]
> Relevez les trois apports dans la branche « Gestion de l’énergie » du DT2. Pour chacun, demandez-vous si l’énergie provient directement d’une ressource ou si elle est issue d’une conversion.

#### Solution

Une énergie primaire est disponible dans une ressource naturelle. Une énergie secondaire est obtenue après conversion d’une énergie primaire. Le caractère renouvelable renseigne sur le renouvellement de la ressource à l’échelle humaine.

| Apport du DT2 | Classification | Justification |
|---|---|---|
| **Rayonnement solaire** | **Primaire et renouvelable** | Le rayonnement est capté directement et sa disponibilité se renouvelle. |
| **Gaz** (supposé naturel) | **Primaire et non renouvelable** | C’est une ressource fossile. |
| **Électricité** | **Secondaire** | Elle provient d’une conversion. Sa part d’origine renouvelable dépend des sources primaires utilisées, que le DT2 ne précise pas. |

Le diagramme identifie l’électricité pour des usages tels que le chauffage et l’éclairage. Une PAC utilise cette électricité pour transférer de la chaleur du milieu source vers l’eau.

### Q6.2

> [!INDICATION]
> Cherchez l’apport qui peut être mobilisé directement pour chauffer l’eau et indiquez l’effet sur les consommations d’appoint.

#### Solution

Les capteurs transforment le rayonnement en chaleur pour l’eau des bassins. **Le solaire thermique est prioritaire quand il fournit de la chaleur utile**. Il exploite une ressource renouvelable sans combustion de gaz. Chaque apport solaire utile diminue le besoin couvert par les autres systèmes.

### Q6.3

> [!INDICATION]
> Identifiez les trois puissances thermiques fournies simultanément. Vérifiez si la valeur annoncée pour les PAC est unitaire ou totale.

#### Solution

Les 75 kW représentent déjà la puissance totale des trois PAC. On additionne cette valeur aux 45 kW des panneaux solaires et aux 700 kW de la chaudière.

$$
P_{\max}=P_{\mathrm{sol}}+P_{\mathrm{PAC}}+P_{\mathrm{ch,max}}
$$

$$
P_{\max}=(45+75+700)\ \mathrm{kW}
$$

La puissance thermique maximale atteint **820 kW** dans les conditions indiquées.

### Q6.4

> [!INDICATION]
> Couvrez d’abord la demande avec les deux apports prioritaires, puis calculez la puissance qu’il reste à fournir et la réserve de la chaudière.

#### Solution

Dans le bilan nominal de la Q6.4, la demande est de 300 kW et les deux apports prioritaires fournissent ensemble 120 kW. La chaudière complète la différence.

$$
P_{\mathrm{ch}}=P_{\mathrm{besoin}}-P_{\mathrm{sol}}-P_{\mathrm{PAC}}
$$

Le calcul $300-45-75$ donne une puissance de **180 kW** pour la chaudière. Sa marge se calcule à partir des 700 kW qu’elle peut fournir au maximum.

$$
P_{\mathrm{marge}}=P_{\mathrm{ch,max}}-P_{\mathrm{ch}}
$$

Le calcul $700-180$ donne **520 kW** de marge. Le bilan tient compte du besoin nominal global présenté dans la partie 6. Le DR2 décrit la commande des sources pour l’eau des bassins dans la partie 5.

### Q6.5

> [!INDICATION]
> Convertissez le volume d’eau en masse grâce à la masse volumique donnée. Calculez l’écart entre température de consigne et température d’arrivée.

> [!INDICATION]
> Pour passer des joules aux kilowattheures, trouvez l’énergie que fournit 1 kW pendant 3 600 s.

#### Solution

La masse d’eau se calcule avec la masse volumique $\rho$ et le volume $V$.

$$
m=\rho V
$$

Le produit $1\,000\times660$ donne **660 000 kg**. La hausse de température vaut 16 °C, de 12 à 28 °C. Le produit de la masse, de la capacité thermique massique et de cette différence donne

$$
W_{\mathrm{th}}=m C_p\Delta\theta
$$

$$
W_{\mathrm{th}}=660\,000\times4\,185\times16\ \mathrm{J}
$$

On obtient **$4{,}41936\times10^{10}\ \mathrm{J}$**. Pour la conversion, 1 kW correspond à 1 000 J reçus en une seconde. Maintenue une heure, cette puissance fournit 3 600 000 J.

$$
W_{\mathrm{th}}=\frac{44\,193\,600\,000}{3\,600\,000}\ \mathrm{kWh}
$$

Il faut donc **12 276 kWh**, de l’ordre de 12,3 MWh.

### Q6.6

> [!INDICATION]
> Isolez la durée dans la relation entre puissance et énergie. Utilisez la puissance disponible spécifiée pour chauffer l’eau.

#### Solution

L’énergie théorique à apporter est de 12 276 kWh. Pour une puissance constante de 500 kW, la division donne directement la durée en heures.

$$
t=\frac{W_{\mathrm{th}}}{P_{\mathrm{disponible}}}
$$

$$
t=\frac{12\,276\ \mathrm{kWh}}{500\ \mathrm{kW}}
$$

On trouve **24,552 h**, soit environ **24 h 33 min** après conversion de la partie décimale en minutes. À énergie fixée, la durée diminue lorsque la puissance disponible augmente. **La chaudière de 700 kW offre une réserve de puissance et permet une remise en température plus rapide**, notamment après le remplissage.

## Partie A — Quel est l’apport en énergie des nattes solaires ?

Dans la partie spécifique, on travaille sur les 300 m² effectivement posés. Le produit du flux solaire par cette surface donne une puissance incidente. Le rendement du capteur permet de calculer la puissance thermique dans les conditions indiquées.

### QA.1

> [!INDICATION]
> Relevez trois atouts du DTS1 qui répondent à des besoins du projet. Comparez ensuite la forme d’énergie en sortie d’une natte et d’un panneau photovoltaïque.

#### Solution

Trois caractéristiques du DTS1 répondent aux besoins de Boiséo.

- **Le rendement thermique et le débit élevés** permettent de chauffer une grande quantité d’eau. La notice annonce un rendement pouvant atteindre 87 %.
- **Les systèmes de fixation pour différents types de couverture** facilitent la pose des capteurs sur le toit.
- **L’apport de chaleur solaire abaisse les coûts d’exploitation** liés à l’énergie d’appoint.

Les nattes convertissent le rayonnement directement en chaleur pour le bassin. Un panneau photovoltaïque convertit environ 20 % du rayonnement en électricité, qui devrait alimenter un dispositif de chauffage pour remplir la même fonction. Les **nattes solaires thermiques** répondent directement au besoin de chaleur à basse température.

### QA.2

> [!INDICATION]
> Passez de la puissance reçue par mètre carré à celle reçue par toutes les nattes. Appliquez ensuite le rendement thermique du DTS1.

#### Solution

Le flux incident instantané est de 1 kW·m⁻². La surface des nattes est de 300 m².

$$
P_{\mathrm{abs}}=I\,S
$$

$$
P_{\mathrm{abs}}=(1\times300)\ \mathrm{kW}
$$

Les nattes reçoivent **300 kW**. Le rendement de 87 % annoncé par le fabricant conduit à la puissance thermique suivante.

$$
P_{\mathrm{th}}=\eta P_{\mathrm{abs}}
$$

$$
P_{\mathrm{th}}=(0{,}87\times300)\ \mathrm{kW}
$$

On obtient **261 kW** avec l’irradiance et le rendement de cette application.

> [!METHODE]
> Les unités distinguent les deux bilans solaires du sujet. Le DT6 donne une énergie par jour et par mètre carré. La QA.2 donne une puissance par mètre carré pour une situation d’ensoleillement donnée.

### QA.3

> [!INDICATION]
> Citez une situation où l’apport solaire cesse et deux facteurs qui font varier son intensité.

#### Solution

Une énergie est **intermittente** quand la ressource est disponible de façon variable, avec des périodes où elle peut cesser de fournir de l’énergie. La production des nattes dépend du rayonnement reçu. Celui-ci est nul la nuit et varie le jour avec l’heure, la saison et la couverture nuageuse. L’appoint peut alors prendre le relais quand l’apport solaire baisse.

## Partie B — Quel est l’apport en énergie renouvelable des pompes à chaleur ?

La pompe à chaleur reçoit de l’électricité pour transférer de la chaleur d’un milieu source vers l’eau. Sur la durée étudiée, le bilan de la PAC associe chaleur prélevée et électricité consommée. On peut exprimer sa performance en puissance à un point de fonctionnement ou en énergie sur une saison.

### QB.1

> [!INDICATION]
> Dans chaque quotient, repérez l’effet utile et l’énergie qu’il faut acheter pour le produire. Demandez-vous à quelle période se rapporte chaque indicateur.

#### Solution

Le **COP** en mode chauffage est le coefficient de performance pour des conditions de fonctionnement données.

$$
\mathrm{COP}=\frac{P_{\text{th. fournie}}}{P_{\text{élec. absorbée}}}
$$

Le paragraphe de droite du DTS3 inverse les termes du rapport. Pour retrouver leur ordre, on peut s’appuyer sur la formule du SCOP à gauche du document, qui place le besoin de chauffage au numérateur et la consommation au dénominateur.

Le **SCOP** est le coefficient de performance saisonnier. On cumule les énergies produites et consommées sur toute la saison de chauffe puis on calcule leur rapport.

$$
\mathrm{SCOP}=\frac{W_{\text{th. fournie}}}{W_{\text{élec. consommée}}}
$$

Un rapport supérieur à 1 signifie qu’un kilowattheure électrique permet de livrer plus d’un kilowattheure thermique au bassin. La différence correspond à la chaleur captée dans le milieu source. **À chaleur utile égale, l’électricité nécessaire est moindre que pour un chauffage électrique direct.**

### QB.2

> [!INDICATION]
> Dans le DTS2, sélectionnez les machines qui assurent le chauffage. Parmi elles, repérez le régime d’eau pertinent pour porter un bassin à sa consigne.

#### Solution

La **30WG** présente un régime de chauffage à basse température, 30/35 °C, compatible avec la fourniture de chaleur à l’eau du bassin à 28 °C. Le DTS2 donne pour cette gamme un SCOP allant jusqu’à **6,37** à ce régime. La 61WG est prévue notamment pour la production d’eau à plus haute température, jusqu’à 65 °C. Son SCOP annoncé dans le DTS2 est donné au régime 47/55 °C. La 30WGA vise les applications de froid. Le besoin de chauffage à basse température conduit à **retenir la 30WG**.

### QB.3

> [!INDICATION]
> Suivez la colonne de la taille 025 dans le bloc « Chauffage ». Cherchez HW1 dans les performances à pleine charge, puis dans l’efficacité saisonnière.

#### Solution

La colonne 025 du DTS4 donne, en HW1, un **COP de 3,63** à pleine charge et un **SCOP de 5,45** au régime 30/35 °C. Ce sont des rapports sans unité. Le SCOP maximal annoncé dans la présentation de la gamme se rapporte à l’ensemble des tailles de la gamme.

### QB.4

> [!INDICATION]
> Isolez l’électricité consommée dans la définition du coefficient saisonnier. Comparez ensuite cette énergie à la chaleur livrée pour trouver la contribution du milieu source.

#### Solution

L’énergie thermique de 90 000 kWh est un total annuel. On applique le SCOP du modèle 025 en HW1.

$$
W_e=\frac{W_{\mathrm{th}}}{\mathrm{SCOP}}
$$

$$
W_e=\frac{90\,000}{5{,}45}\ \mathrm{kWh}
$$

La PAC consomme donc **environ 16 514 kWh électriques**. Dans le bilan énergétique, la chaleur prélevée est le complément de l’électricité consommée.

$$
W_{\mathrm{milieu}}=W_{\mathrm{th}}-W_e
$$

Le calcul donne **environ 73 486 kWh** prélevés, soit **environ 82 % de la chaleur livrée**. La PAC valorise de la chaleur renouvelable du milieu et limite la quantité d’électricité nécessaire.

### QB.5

> [!INDICATION]
> Formez le quotient des mesures annuelles à la sortie et à l’entrée des trois PAC. Comparez-le au SCOP donné pour la configuration étudiée.

#### Solution

Les deux mesures couvrent l’ensemble des trois PAC sur la même année. Le SCOP global est donc

$$
\mathrm{SCOP}_{2020}=\frac{W_{\text{th. 2020}}}{W_{\text{élec. 2020}}}
$$

$$
\mathrm{SCOP}_{2020}=\frac{310\,054}{70\,424}
$$

On trouve **4,40**. Le résultat est inférieur à la valeur constructeur de 5,45 en HW1 d’environ 19 %. Il est proche du SCOP de 4,37 établi en HW3. Les températures de source et de chauffage, ainsi que la charge réelle, influencent la performance. La mesure indique qu’en 2020, l’ensemble a livré **4,40 kWh thermiques par kWh électrique consommé**.

## Partie C — Comment peut-on installer un éclairage du bassin sportif en toute sécurité ?

Repérez d’abord le volume où se trouve l’appareil. Sur le schéma, le primaire des transformateurs est alimenté en 230 V et les projecteurs au secondaire en 12 V. Le différentiel surveille les défauts d’isolement, un disjoncteur de départ coupe les surintensités et l’indice IP renseigne sur l’enveloppe du matériel.

### QC.1

> [!INDICATION]
> Localisez les projecteurs par rapport aux parois du bassin. Lisez dans le DTS5 les limites de tension pour le volume correspondant.

#### Solution

Les projecteurs immergés appartiennent au **volume 0**, défini par l’intérieur du bassin et les parties accessibles de ses ouvertures. Le DTS5 fixe **12 V en courant alternatif** ou **30 V en courant continu** au maximum. L’alimentation est en **TBTS**, pour **très basse tension de sécurité**. Le document emploie l’expression « Très Basse Tension de Service » avec ce sigle.

### QC.2

> [!INDICATION]
> Comparez la tension des spots à la valeur maximale. Décodez séparément les deux chiffres de l’indice IP.

> [!INDICATION]
> Relevez la puissance active et la tension. Quelle hypothèse permet d’assimiler la puissance active à la puissance apparente ?

#### Solution

Le DTS6 indique **12 V alternatif**. Cette tension est à la limite autorisée en volume 0. Dans l’indice **IP68**, le 6 qualifie l’étanchéité aux poussières et le 8 l’aptitude à l’immersion suivant les conditions précisées par le constructeur. L’indice convient à un projecteur immergé dont le DTS6 indique l’usage en piscine.

La puissance électrique annoncée est de **12 W**. En alternatif, la puissance apparente vaut $S=UI$ et le facteur de puissance vaut $k=P/S$. Le DTS6 ne donne pas $k$, donc le courant exact reste inconnu. Pour le calcul, on suppose $k=1$, ce qui donne

$$
I_{\mathrm{proj}}=\frac{P_{\mathrm{proj}}}{U_{\mathrm{proj}}}
$$

Avec 12 W et 12 V, on obtient **1 A par projecteur** dans ce modèle.

### QC.3

> [!INDICATION]
> Comparez les symboles de Q10 et de Q100 sur le schéma. Repérez la fonction supplémentaire signalée par le tore et par la donnée en milliampères.

#### Solution

**Q10 est un disjoncteur différentiel tétrapolaire** placé en tête des trois départs. Le tore entoure les conducteurs actifs pour détecter un courant résiduel. Un défaut d’isolement peut créer un courant de fuite. La fonction différentielle coupe l’alimentation si le courant résiduel atteint le seuil de déclenchement. La fonction disjoncteur protège aussi contre les surintensités.

- **$I_n=10\ \mathrm{A}$** désigne le courant nominal du disjoncteur.
- **$I_{\Delta n}=30\ \mathrm{mA}$** désigne le courant différentiel résiduel assigné de déclenchement.

**Q100 est un disjoncteur magnétothermique phase et neutre** du départ T1. Il coupe le primaire du transformateur en cas de surcharge ou de court-circuit sur le circuit protégé. Le mécanisme thermique répond aux surcharges et le mécanisme magnétique aux fortes surintensités de court-circuit.

### QC.4

> [!INDICATION]
> Déterminez d’abord le courant total à fournir à neuf projecteurs sous 12 V. Convertissez ce courant en puissance apparente au secondaire.

> [!INDICATION]
> Pour calculer le courant nominal du primaire, repartez de la puissance assignée du transformateur et de sa tension primaire. Recherchez le premier calibre supérieur dans le DTS8.

#### Solution

Chaque projecteur reçoit 12 V au secondaire. Les neuf courants des projecteurs en parallèle s’ajoutent.

$$
I_{\mathrm{T1}}=9I_{\mathrm{proj}}
$$

Avec 1 A par projecteur, le courant secondaire vaut **9 A**. La puissance apparente demandée se calcule avec la tension et le courant efficaces.

$$
S_{\mathrm{dem}}=U_{\mathrm{s}}I_{\mathrm{T1}}
$$

Le produit $12\times9$ donne **108 VA**, ce qui est inférieur à la puissance assignée de 250 VA. **Le transformateur est suffisant** si le facteur de puissance vaut 1 comme on l’a supposé en QC.2.

Pour le courant au primaire à puissance nominale, on utilise la tension de 230 V.

$$
I_p=\frac{S_{\mathrm{n,T1}}}{U_p}
$$

$$
I_p=\frac{250\ \mathrm{VA}}{230\ \mathrm{V}}
$$

Il vaut **environ 1,09 A**. Le premier calibre qui dépasse ce courant dans le DTS8 est **2 A**. La référence proposée pour ce calibre est **MJT702**, disjoncteur phase et neutre, **courbe C**.

> [!PIEGE]
> Les 9 A circulent au secondaire. Le disjoncteur Q100 est sur le départ primaire, où la tension vaut 230 V. Son calibre se choisit à partir du courant nominal de ce côté.

### QC.5

> [!INDICATION]
> Rattachez chaque protection à l’effet qu’elle limite, du défaut d’isolement à la pénétration d’eau en passant par la surintensité.

#### Solution

Pour la **protection des personnes**, les projecteurs immergés reçoivent une TBTS de 12 V alternatif. Le DTS5 demande une source de sécurité avec séparation électrique, à placer hors des volumes 0, 1 et 2. La fonction différentielle de Q10, de sensibilité 30 mA, coupe les circuits primaires si le courant résiduel atteint son seuil de déclenchement.

Pour la **protection des biens**, Q10 assure une protection générale contre les surintensités. Q100, Q101 et Q102 protègent les départs des transformateurs contre les surcharges et les courts-circuits. L’enveloppe **IP68** protège les projecteurs de la pénétration des poussières et de l’eau dans les conditions d’immersion spécifiées. L’étanchéité limite aussi les défauts susceptibles de compromettre la sécurité électrique.

## Bilan

- **Exploiter un document** — relevez la courbe, le cartouche ou la colonne demandée et conservez ses conditions de lecture. Q1.3, Q5.2 et QB.3 en donnent trois exemples.
- **Vérifier un dimensionnement** — calculez à la bonne échelle, dans des unités cohérentes, puis comparez explicitement à chaque seuil. La méthode s’applique à la place adaptée, à la pente, au poteau et au calibre du disjoncteur.
- **Raisonner sur les états** — répartissez les cas de mauvais sens et l’acquittement dans les portes de Q4.4. Dans le test de Q5.5, vérifiez notamment le comportement à l’égalité.
- **Construire un bilan énergétique** — distinguez la puissance reçue de la puissance utile et l’énergie quotidienne de l’énergie annuelle. Le passage de la puissance à l’énergie fait intervenir une durée. Pour les PAC, reliez l’énergie thermique livrée à l’énergie électrique mesurée.
- **Lire un schéma électrique** — repérez la tension et le côté du transformateur concernés par chaque calcul. Associez la TBTS, la protection différentielle, les disjoncteurs et l’indice IP aux risques qu’ils limitent.
