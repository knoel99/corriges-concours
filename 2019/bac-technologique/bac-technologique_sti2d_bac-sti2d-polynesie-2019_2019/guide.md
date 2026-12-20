# Bac technologique STI2D — Enseignements technologiques transversaux 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/0b32633d393833cfbba1946a8a1efb24effd2aee#diff-5b0440ee3f5de6c016914751258ecff91674f768efaf62da0b6d1ef3ed178dd8) |

## Présentation du sujet

Enseignements technologiques transversaux, session 2019 (19ET2D, 4 h, coefficient 8, calculatrice autorisée). Le refuge du Goûter, à 3 835 m d’altitude, doit produire son eau et son énergie sur place, rester surveillable depuis la vallée et résister aux conditions de haute montagne.

- La première partie (3 h, Q1.1.1 à Q1.4.6) combine transferts thermiques, bilans de production et de consommation, lecture de signaux, décodage d’une trame et dimensionnement d’une cogénération.
- La seconde (1 h, Q2.1 à Q2.8) compare les matériaux de l’ossature par leurs déformations, leur tenue au feu et leur bilan carbone, puis vérifie la résistance d’une barre de contreventement.

Les calculs de résistance thermique, la conversion de la mesure de température et le bilan de carburant se traitent directement à partir des données. Pour les questions de lecture, rapproche chaque DT de la question et du DR correspondant. Difficulté moyenne : les calculs sont élémentaires, c’est la lecture des documents (organigramme, graphes, trames) qui demande du soin. Longueur : 31 questions pour 4 h. Questions abordables à ne pas laisser passer : Q1.1.3, Q1.2.5, Q1.3.2, Q1.4.1, Q1.4.4, Q2.1 et Q2.7, qui demandent peu de calcul une fois les données repérées. Gestion du temps : le sujet fixe 3 h à la partie 1 et 1 h à la partie 2 ; les deux parties étant indépendantes, leur ordre est libre. Les DR1 à DR6 sont à rendre avec la copie.

Cherche chaque question à partir de ses documents. En cas de blocage, lis une indication, reprends le calcul ou la lecture, puis vérifie ta démarche dans la solution.

## Partie 1 — Comment tendre vers un refuge autonome ?

La conception associe la réduction des besoins, la production locale d’énergie et la supervision des équipements.

## 1.1 — Comment choisir l’enveloppe du refuge afin de limiter les déperditions thermiques ?

La compacité est le volume par unité de surface extérieure. À écart de température fixé, le flux thermique traversant une paroi homogène augmente avec sa surface et diminue quand sa résistance thermique surfacique augmente. Dans le modèle de couches en série du DR2, on calcule chaque résistance par $R=e/\lambda$ avant de faire la somme.

### Q1.1.1

> [!INDICATION]
> Décompose la surface du parallélépipède en bases et faces latérales. Le texte précise quelles faces sont en contact avec l’extérieur.

> [!INDICATION]
> Lis les cotes sur le DR1 et conserve le volume commun indiqué dans le tableau pour calculer les deux compacités.

#### Solution

Pour le parallélépipède de base carrée de côté $a$ et de hauteur $h$, on compte les deux bases, dont le sol, et les quatre faces latérales. Le cube de côté $b$ compte six faces de même aire.

$$S_{\mathrm{par}} = 2a^2+4ah$$

$$S_{\mathrm{cube}} = 6b^2$$

Le DR1 donne $a=11{,}10\,\mathrm{m}$, $h=13\,\mathrm{m}$ et $b=11{,}70\,\mathrm{m}$. On retient le volume commun de $1\,600\,\mathrm{m^3}$ indiqué dans le tableau, puis on calcule $C=V/S$.

| Cellule à compléter dans le DR1 | Parallélépipède | Cube |
|---|---:|---:|
| Surface extérieure $S$ | **823,62 m²** | **821,34 m²** |
| Compacité $C$ | **1,94 m** | **1,95 m** |

> [!PIEGE]
> Le rapport du volume à la surface s’exprime en mètres. Le volume nominal à conserver est celui du DR1. Les cotes données ont leur propre arrondi.

### Q1.1.2

> [!INDICATION]
> À volume fixé, relie une compacité plus élevée à la surface par laquelle la chaleur s’échappe.

#### Solution

À volume égal, l’ovoïde présente la plus petite surface extérieure, 640 m², et la plus forte compacité, 2,50 m. Son enveloppe offre environ 22 % de surface d’échange en moins que celle du cube. **À isolation comparable, la forme ovoïde réduit les déperditions thermiques.**

### Q1.1.3

> [!INDICATION]
> Repère l’épaisseur et la conductivité de la laine de roche sur la coupe. Convertis l’épaisseur dans l’unité de la formule du DR2.

> [!INDICATION]
> Pour traverser la paroi, la chaleur rencontre les couches les unes après les autres. Prends aussi en compte la ligne « Autres éléments de la paroi ».

#### Solution

La résistance thermique surfacique d’une couche est $R=e/\lambda$. Pour la laine de roche, les cases du DR2 reçoivent **$e=0{,}030\,\mathrm{m}$** et **$\lambda=0{,}041\,\mathrm{W\,m^{-1}\,K^{-1}}$**.

$$R_{\mathrm{roche}} = \frac{0{,}030}{0{,}041}\,\mathrm{m^2\,K\,W^{-1}}$$

$$\boxed{R_{\mathrm{roche}} \approx 0{,}73\,\mathrm{m^2\,K\,W^{-1}}}$$

Les résistances du DR2 s’additionnent dans le modèle de la paroi. La ligne « Autres éléments » représente déjà la contribution des couches que le tableau ne détaille pas.

$$R_{\mathrm{globale}} = (1{,}82+5{,}26+0{,}73+0{,}10)\,\mathrm{m^2\,K\,W^{-1}}$$

$$\boxed{R_{\mathrm{globale}} \approx 7{,}91\,\mathrm{m^2\,K\,W^{-1}}}$$

### Q1.1.4

> [!INDICATION]
> Repère le seuil le plus élevé du tableau et compare-lui la résistance globale calculée.

#### Solution

La résistance de $7{,}91\,\mathrm{m^2\,K\,W^{-1}}$ dépasse les trois seuils du tableau, respectivement 2,5, 3 et $4\,\mathrm{m^2\,K\,W^{-1}}$. Elle vaut presque deux fois le seuil le plus élevé, celui du type RT 2012. **La performance d’isolation de la paroi est supérieure aux trois références du sujet.**

> [!METHODE]
> Pour vérifier plusieurs seuils minimaux portant sur la même grandeur, commence par le plus élevé. Le tableau compare ici des résistances de paroi.

### Q1.1.5

> [!INDICATION]
> Distingue l’effet de la géométrie sur la surface totale et celui de l’isolant sur la chaleur qui traverse un mètre carré.

#### Solution

La compacité de l’ovoïde réduit la surface totale d’échange et l’isolation limite le flux thermique qui traverse chaque mètre carré de paroi. **Ces deux effets diminuent le besoin de chauffage et donc la consommation énergétique du refuge.**

## 1.2 — Comment tendre vers une autonomie énergétique totale ?

Un bilan énergétique se fait sur une durée définie et pour un type d’énergie donné. Dans le DR3, une production supérieure à la consommation fournit un excédent instantané. Sur une journée, l’énergie se déduit de l’accumulation de la puissance au cours du temps. Le stockage permet de mettre de côté un excédent et de le restituer au moment d’un déficit.

### Q1.2.1

> [!INDICATION]
> Pour chaque point du DT1, observe l’entrée ou la sortie du composant voisin. À l’entrée de la cogénération, aide-toi du principe dessiné dans le DT12.

> [!INDICATION]
> Pour le DR3, demande-toi ce que fait chaque constituant au flux d’énergie. Peut-il différer son utilisation, modifier sa forme électrique ou changer le type d’énergie ?

#### Solution

| Point de l’IBD du DT1 | Type d’énergie | Flux correspondant |
|---|---|---|
| 1 | **Chimique** | Combustible à l’entrée de l’unité de cogénération |
| 2 | **Solaire** | Rayonnement reçu par les modules photovoltaïques |
| 3 | **Électrique** | Sortie des modules vers les régulateurs MPPT |
| 4 | **Électrique** | Échange entre les régulateurs et les batteries |
| 5 | **Thermique** | Chaleur récupérée de la cogénération |

Cases à cocher sur le DR3.

| Constituant | Convertir l’énergie | Stocker l’énergie | Adapter l’énergie |
|---|:---:|:---:|:---:|
| Onduleur | | | ✓ |
| Capteur solaire thermique | ✓ | | |
| Batterie électrique | | ✓ | |
| Pompes des circuits hydrauliques d’eau froide | ✓ | | |

L’onduleur adapte l’énergie électrique en produisant de l’alternatif à partir du continu. Le capteur transforme le rayonnement solaire en chaleur, la batterie met de l’énergie en réserve et les pompes fournissent de l’énergie hydraulique à partir d’énergie électrique.

> [!METHODE]
> Lis le type d’énergie sur une liaison entre deux blocs, puis la fonction à l’échelle d’un bloc. Par exemple, un courant peut transporter une énergie électrique qu’un récepteur convertira ensuite en énergie d’un autre type.

### Q1.2.2

> [!INDICATION]
> Remonte chacune des flèches qui arrivent à l’échangeur du fondoir, puis calcule le volume d’eau consommé par l’ensemble des occupants.

> [!INDICATION]
> La donnée est en litres d’eau liquide. Convertis ce volume en masse et utilise le DT2 pour distinguer le chauffage de la glace, le changement d’état et le chauffage de l’eau.

#### Solution

L’échangeur du fondoir reçoit **la chaleur des capteurs solaires thermiques, la chaleur récupérée sur la cogénération et la chaleur des occupants de la salle commune récupérée par les ventilo-convecteurs** (DT1).

$$V_{\mathrm{jour}} = 120\times 11{,}6\,\mathrm{L}$$

$$V_{\mathrm{jour}} = 1\,392\,\mathrm{L}$$

Un litre d’eau liquide a une masse voisine d’un kilogramme, donc la consommation journalière représente environ $1\,392\,\mathrm{kg}$ d’eau. La même masse passe de l’état solide à l’état liquide. La fusion absorbe de l’énergie à température constante. L’énergie massique $q$ additionne le chauffage de la glace de $-10$ à $0\,^\circ\mathrm{C}$, sa fusion et le chauffage de l’eau de $0$ à $10\,^\circ\mathrm{C}$.

$$q = (5{,}72+92{,}5+11{,}7)\,\mathrm{Wh\,kg^{-1}}$$

$$E_{\mathrm{jour}} = m_{\mathrm{jour}}q$$

$$\boxed{E_{\mathrm{jour}} \approx 153\,\mathrm{kWh\,jour^{-1}}}$$

> [!PIEGE]
> L’unité Wh/kg dans le DT2 indique déjà une énergie par kilogramme. Multiplier par la masse donne des Wh. Divise par 1 000 pour les exprimer en kWh.

### Q1.2.3

> [!INDICATION]
> Compare la courbe de production photovoltaïque et la courbe de consommation dans chacune des zones grisées, en dehors des points de croisement.

> [!INDICATION]
> Chaque comparaison correspond au premier test du DT3. En cas de déficit, utilise la charge de départ pour choisir la branche du second test.

#### Solution

| Zone vide du DR3, de gauche à droite | Comparaison et décision du DT3 | Signe |
|---|---|:---:|
| De 5 h à environ 9 h | La production est insuffisante et la charge initiale est de 29 %. La cogénération démarre. | **=** |
| D’environ 9 h à midi | La production excède la consommation et la batterie peut emmagasiner le surplus. | **+** |
| D’environ 13 h à 16 h | La production redevient excédentaire et la batterie peut encore se charger. | **+** |

Entre les deux périodes de charge, le **−** déjà inscrit correspond à la décharge pendant le déficit photovoltaïque autour de midi. Dans cette branche du DT3, la charge atteinte est d’au moins 30 %. Les heures de changement de zone se lisent aux intersections des courbes.

> [!METHODE]
> Dans un organigramme, les tests se lisent dans l’ordre des branches. Une décision de mise en marche de la cogénération peut assurer l’alimentation des équipements tout en laissant les batteries au repos.

### Q1.2.4

> [!INDICATION]
> Lis les deux graphes à des heures identiques. Repère les moments où l’effectif total évolue et ceux où les occupants changent de zone.

> [!INDICATION]
> Compare en particulier la fin de soirée et le début de nuit à une heure où la salle commune est très occupée, pour un même effectif total.

#### Solution

De 15 h à 18 h, l’effectif total augmente et la salle commune atteint 120 occupants vers 18–19 h. Le DR3 présente un pic de consommation proche de 14 kW vers 19 h. Les documents n’attribuent pas ce pic à une pièce : l’éclairage, la cuisine et la ventilation de la salle commune en sont des causes plausibles.

En soirée, les occupants passent dans les dortoirs. L’effectif reste de 120 personnes, tandis que la puissance appelée retombe vers 5 à 6 kW. Vers 2–3 h, environ 96 occupants sont de nouveau dans la salle commune et la puissance remonte vers 11 kW. Elle redescend à l’approche de 5 h, au moment où la salle commune se vide et où l’effectif total baisse. **À effectif égal, la répartition entre dortoirs et salle commune modifie la demande électrique.**

> [!METHODE]
> À chaque heure retenue, relève l’effectif total, l’effectif de chaque pièce et la puissance appelée sur le graphe correspondant. La comparaison à effectif total fixé permet d’apprécier l’effet de l’usage des différents locaux.

### Q1.2.5

> [!INDICATION]
> Additionne les lignes de consommation électrique de la colonne « Beau temps », puis compare la somme à la production photovoltaïque.

> [!INDICATION]
> Suis l’état de charge au début et à la fin de la journée type du DR3 pour déterminer ce que les batteries apportent au bilan quotidien.

#### Solution

Le DT5 conduit à additionner les cinq postes de consommation électrique. La production photovoltaïque du jour vaut $69\,\mathrm{kWh}$.

$$E_{\mathrm{cons}} = (7+6+30+8+41)\,\mathrm{kWh\,jour^{-1}}$$

$$\boxed{E_{\mathrm{cons}} = 92\,\mathrm{kWh\,jour^{-1}}}$$

$$E_{\mathrm{appoint}} = E_{\mathrm{cons}}-E_{\mathrm{PV}}$$

$$\boxed{E_{\mathrm{appoint}} = 23\,\mathrm{kWh\,jour^{-1}}}$$

Pour une journée type avec le même état de charge au début et à la fin, les batteries décalent l’utilisation de l’énergie solaire dans le temps et leur variation de stock sur la journée est nulle. Les pertes éventuelles du stockage augmenteraient l’énergie d’appoint nécessaire. **Les 23 kWh manquants doivent donc être fournis chaque jour par la cogénération, même par beau temps.**

> [!PIEGE]
> Le DR3 présente des puissances instantanées en W. Le DT5 donne des énergies journalières en kWh. Dans un bilan d’énergie, utilise des valeurs rapportées à la même durée.

### Q1.2.6

> [!INDICATION]
> Organise ta conclusion autour des besoins, des sources et de leur pilotage. Examine l’origine de l’énergie qui assure l’appoint quotidien.

#### Solution

L’enveloppe limite les besoins de chauffage. Le photovoltaïque fournit 69 des 92 kWh d’électricité de la journée de beau temps, et le solaire thermique ainsi que la récupération de chaleur alimentent notamment le fondoir. Les batteries restituent le surplus photovoltaïque aux heures de déficit. L’automate déclenche la cogénération si l’apport solaire est insuffisant et que les batteries sont chargées à moins de 30 %. **Le refuge fonctionne en site isolé grâce à ces moyens locaux. Une autonomie énergétique totale demanderait de couvrir aussi l’appoint assuré par le combustible livré.**

## 1.3 — Quel est l’intérêt d’avoir une gestion technique à distance du refuge ?

Une grandeur analogique peut varier continûment dans sa plage. Un signal tout ou rien représente deux états, par exemple marche et arrêt. Les réseaux numériques transportent des données sous forme de bits regroupés en octets. Le codage d’une mesure, l’adresse d’un appareil et le format du message remplissent chacun un rôle distinct.

### Q1.3.1

> [!INDICATION]
> Dans le DT6, repère la liaison de mesure à tension variable, les signaux de commande ou de défaut, et les liaisons qui véhiculent des données codées.

> [!INDICATION]
> Compare la portée maximale des cinq solutions du DT7 à la distance indiquée. Examine aussi le type de données à transmettre.

#### Solution

| Point du DT6 | Type de signal | Justification |
|---|---|---|
| 1 | **Analogique** | La tension de la sonde varie sur la plage 0–10 V. |
| 2 | **Numérique** | Le réseau IP transporte des données codées. |
| 3 | **Tout ou rien** | La commande de pompe et l’indication de défaut ont chacune deux états. |
| 4 | **Numérique** | Le bus Modbus RS485 transmet des trames codées. |

Le **GPRS/2G+** est le seul moyen du DT7 dont la portée maximale annoncée (12 km) couvre la distance de 10 km du scénario. Son débit de 50 kbit/s est adapté aux messages de mesure et d’alarme, sous réserve de couverture radio effective.

### Q1.3.2

> [!INDICATION]
> Établis deux proportionnalités successives avec les valeurs de pleine échelle, de la température vers la tension puis de la tension vers la variable interne.

> [!INDICATION]
> Décompose la valeur décimale de la variable en une somme de puissances de deux pour obtenir son écriture binaire.

#### Solution

La sonde associe linéairement les températures de 0 à $50\,^\circ\mathrm{C}$ aux tensions de 0 à 10 V, avec origine commune.

$$U = \frac{7}{50}\times 10\,\mathrm{V}$$

$$\boxed{U = 1{,}4\,\mathrm{V}}$$

Le codage de l’automate est linéaire sur la même plage de tension, de 0 à 1 000. Pour la valeur entière $N$ de la variable, on obtient

$$N = \frac{1{,}4}{10}\times 1\,000$$

$$\boxed{N = (140)_{10}}$$

Les positions binaires de poids 128, 8 et 4 portent un 1. Les autres positions portent un 0.

$$140 = 2^7+2^3+2^2$$

$$\boxed{(140)_{10} = (10001100)_2}$$

> [!METHODE]
> Sur une échelle linéaire à origine commune, la fraction de pleine échelle se conserve entre la grandeur d’entrée et celle de sortie. Vérifie les deux valeurs extrêmes pour contrôler le sens du rapport.

### Q1.3.3

> [!INDICATION]
> Compte les bits disponibles pour numéroter les hôtes après le préfixe /24. Identifie les deux combinaisons réservées puis compare la capacité obtenue au nombre d’équipements du DT6.

#### Solution

Le masque **255.255.255.0** fixe les 24 premiers bits. L’adresse de réseau est `10.121.33.0` et celle de diffusion est `10.121.33.255`. **Les adresses attribuables vont de `10.121.33.1` à `10.121.33.254`, bornes incluses.**

$$N_{\mathrm{hotes}} = 2^8-2$$

Les **254 adresses** disponibles suffisent pour les trois automates, l’interface de communication et le poste local de GTB visibles sur le réseau du DT6.

### Q1.3.4

> [!INDICATION]
> Aligne la requête et la réponse avec les deux formats du DT9, en tenant compte de la longueur de chaque champ.

> [!INDICATION]
> Dans la réponse, le champ qui annonce le nombre d’octets permet de repérer la longueur de la donnée qui suit.

#### Solution

En appliquant le découpage des trames du DT9, les repères à reporter sur le DR4 sont les suivants.

| Trame | À entourer en bleu | À entourer en vert |
|---|---|---|
| Requête `11 03 00 81 00 01 25 3D` | Premier octet **`11`** | |
| Réponse `11 03 02 04 CD 02 8E` | Premier octet **`11`** | Octets de donnée **`04 CD`** |

La requête demande un mot (`00 01`) à l’adresse `00 81`. Dans la réponse, le premier `02`, après le code fonction `03`, indique que ce mot occupe deux octets.

> [!PIEGE]
> Le contrôle figure à la fin de la trame. La position et la longueur des champs donnent leur rôle, même si les mêmes chiffres réapparaissent dans des champs différents.

### Q1.3.5

> [!INDICATION]
> Convertis en décimal le numéro d’esclave pour choisir entre A, B et C. Utilise ensuite l’adresse du premier mot de la requête pour chercher la grandeur et son unité dans le tableau.

> [!INDICATION]
> Reconstitue la valeur de la réponse comme un entier hexadécimal sur deux octets. Le premier est celui de poids fort.

#### Solution

L’adresse d’esclave vaut

$$\left(11\right)_{16} = 1\times 16+1$$

Elle désigne donc le **compteur C, esclave n° 17**. L’adresse `00 81` correspond, dans le DT9, à la puissance active totale absorbée en watts. Les deux octets renvoyés se lisent dans l’ordre poids fort puis poids faible. L’octet `04` contribue au poids $16^2$ et les chiffres `C` et `D` de l’octet bas valent douze et treize.

$$\left(04\mathrm{CD}\right)_{16} = 4\times 16^2+12\times 16+13$$

$$\boxed{P_{\mathrm{active}} = 1\,229\,\mathrm{W}}$$

### Q1.3.6

> [!INDICATION]
> Choisis un exemple de pilotage pendant l’ouverture et un exemple de surveillance pendant la fermeture. Relie-les aux fonctions de la GTB listées dans le DT6.

#### Solution

**En période d’occupation**, la GTB permet de suivre les consommations et les productions, de détecter les défauts ou les surconsommations et d’ajuster la commande des équipements aux besoins. **En période de fermeture**, elle surveille les installations hors gel. Une température inférieure à $7\,^\circ\mathrm{C}$ dans la salle commune déclenche une alarme de l’automate A2 vers le poste distant. Depuis la vallée, l’exploitant peut ainsi décider d’une commande à distance ou d’une intervention sur place, selon le défaut constaté.

## 1.4 — Pourquoi choisir une unité de cogénération pour satisfaire les besoins énergétiques du refuge en cas de mauvais temps ?

L’alternateur produit l’électricité à partir de la puissance mécanique du moteur. Un échangeur récupère de la chaleur issue du même fonctionnement. Pour dimensionner la chaîne électrique, le rendement d’un étage s’écrit $\eta=P_{\mathrm{sortie}}/P_{\mathrm{entree}}$. Deux étages successifs se traduisent par un produit de rendements.

### Q1.4.1

> [!INDICATION]
> Repère la durée pendant laquelle l’alternateur produit l’énergie nécessaire à la journée. Avec quelles unités peux-tu obtenir directement des kilowatts ?

#### Solution

Le DR5 attribue à l’alternateur la fourniture des 94 kWh électriques pendant les 7 h de fonctionnement prévues.

$$P_{\mathrm{el,moy}} = \frac{E_{\mathrm{el}}}{t}$$

$$P_{\mathrm{el,moy}} = \frac{94}{7}\,\mathrm{kW}$$

La valeur à reporter sur le DR5 est

$$\boxed{P_{\mathrm{el,moy}} \approx 13{,}4\,\mathrm{kW}}$$

> [!METHODE]
> Pour une puissance moyenne exprimée en kW, rapporte l’énergie en kWh à la durée active en heures. La durée active fixe ici le rythme de production exigé.

### Q1.4.2

> [!INDICATION]
> Suis chaque courroie en partant du moteur. Identifie les deux poulies qui tournent avec l’arbre intermédiaire.

> [!INDICATION]
> La vitesse linéaire est la même de part et d’autre d’une courroie. Écris un rapport de vitesses pour chacune des deux transmissions.

#### Solution

Le DT11 donne **$2\,000\,\mathrm{tr\,min^{-1}}$** pour chacun des deux moteurs, diesel et gaz. Sur le DT13, la poulie motrice de 56 mm entraîne celle de 50 mm sur l’arbre intermédiaire. La poulie de 118 mm solidaire de cet arbre entraîne celle de 106 mm de l’alternateur. Sans glissement, le produit $nD$ est le même pour les deux poulies d’une même courroie.

$$n_{\mathrm{int}} = n_{\mathrm{mot}}\frac{56}{50}$$

$$n_{\mathrm{int}} = 2\,240\,\mathrm{tr\,min^{-1}}$$

Sur la deuxième courroie, la poulie de 118 mm est la menante. Il faut donc utiliser le rapport $118/106$ pour passer de la vitesse intermédiaire à celle de l’alternateur.

$$n_{\mathrm{alt}} = n_{\mathrm{mot}}\frac{56}{50}\frac{118}{106}$$

$$\boxed{n_{\mathrm{alt}} \approx 2\,494\,\mathrm{tr\,min^{-1}}}$$

Cela correspond à environ 41,6 tours par seconde.

> [!PIEGE]
> Les deux poulies solidaires de l’arbre intermédiaire ont la même vitesse de rotation. Les deux poulies d’une même courroie ont la même vitesse tangentielle au contact. Les 50 Hz du DT11 se rapportent à la tension électrique produite.

### Q1.4.3

> [!INDICATION]
> Remonte de la puissance électrique de sortie jusqu’à l’arbre du moteur. Écris les deux rendements comme des rapports de puissance utile à puissance reçue.

> [!INDICATION]
> Compare ton résultat aux puissances mécaniques nominales indiquées pour les deux moteurs du DT11.

#### Solution

Avec les rendements de la transmission et de l’alternateur donnés sur le DR5, la puissance mécanique à l’arbre du moteur vaut

$$P_{\mathrm{mot}} = \frac{P_{\mathrm{el}}}{\eta_1\eta_2}$$

$$P_{\mathrm{mot}} = \frac{13}{0{,}82\times 0{,}86}\,\mathrm{kW}$$

$$\boxed{P_{\mathrm{mot}} \approx 18{,}4\,\mathrm{kW}}$$

**L’unité diesel (21 kW) convient.** L’unité à gaz (17 kW) est sous-dimensionnée.

> [!PIEGE]
> Utilise ici les 13 kW nominaux imposés par la question. Pour remonter vers l’entrée d’un composant, divise la puissance utile par le rendement.

### Q1.4.4

> [!INDICATION]
> Calcule le volume consommé pendant la durée étudiée, puis exprime la masse volumique dans une unité compatible avec ce volume.

#### Solution

Pour une consommation volumique $q_v$ de $6{,}7\,\mathrm{L\,h^{-1}}$ pendant 7 h, on obtient

$$V_{\mathrm{jour}} = q_v t$$

$$V_{\mathrm{jour}} = 46{,}9\,\mathrm{L}$$

Un mètre cube contient 1 000 litres. La masse volumique de $850\,\mathrm{kg\,m^{-3}}$ vaut donc $0{,}850\,\mathrm{kg\,L^{-1}}$. Avec cette unité, le produit par le volume journalier en litres donne directement des kilogrammes.

$$m_{\mathrm{jour}} = \rho V_{\mathrm{jour}}$$

$$\boxed{m_{\mathrm{jour}} \approx 39{,}9\,\mathrm{kg}}$$

### Q1.4.5

> [!INDICATION]
> Divise la charge maximale par la consommation journalière. Quel entier représente le nombre de journées complètement couvertes ?

#### Solution

Le nombre $N$ de journées entières entre deux ravitaillements vérifie

$$Nm_{\mathrm{jour}} \leq 400\,\mathrm{kg}$$

Avec la masse journalière nominale, dix journées consomment environ 399 kg et onze journées environ 439 kg. **L’intervalle maximal est de 10 jours.**

> [!METHODE]
> Quand une quantité maximale borne un nombre de jours de fonctionnement, retiens un entier qui permet de couvrir la totalité de chaque journée. Vérifie le jour suivant en conservant les valeurs nominales avant arrondi.

### Q1.4.6

> [!INDICATION]
> Additionne les consommations du groupe et de la chaudière pour chacun des deux combustibles renseignés dans le DT10.

> [!INDICATION]
> Reprends la charge maximale de ravitaillement et compare les nombres de journées entières. Quelle utilisation de la chaleur explique l’écart ?

#### Solution

Pour une production équivalente d’électricité et de chaleur, le DT10 donne les consommations des groupes électrogènes et des chaudières ; la cogénération diesel reprend la masse journalière calculée à la question Q1.4.4. Les intervalles sont comptés en journées entières avec un apport maximal de 400 kg de combustible.

| Solution | Combustible par jour | Intervalle maximal |
|---|---:|---:|
| Cogénération diesel | 39,9 kg | 10 jours |
| Groupe électrogène et chaudière, au gaz | 38 + 10 = 48 kg | 8 jours |
| Groupe électrogène et chaudière, au diesel | 51 + 13 = 64 kg | 6 jours |

**La cogénération diesel consomme environ 24 kg de moins par jour que la combinaison au diesel, soit environ 38 % de gain, et environ 8 kg de moins que la combinaison au gaz.** La chaleur récupérée sur le moteur sert en même temps que la production d’électricité. Le choix du maître d’ouvrage réduit la consommation de combustible et espace les ravitaillements en hélicoptère.

## Partie 2 — Avec quel matériau construire la structure du refuge ?

Le DT14 donne les critères de comparaison. La dilatation relative est proportionnelle à l’écart de température. Au feu, la capacité portante est exprimée en pourcentage de sa valeur initiale. En mécanique, un effort axial $N$ réparti sur une section $S$ donne la contrainte normale moyenne $\sigma=N/S$. Un MPa correspond à un newton par millimètre carré.

### Q2.1

> [!INDICATION]
> Dans les deux colonnes du DT15, cherche les extrêmes de l’ensemble du relevé. Soustrais la température la plus basse à la plus haute.

> [!INDICATION]
> Avec la formule fournie, le résultat est déjà exprimé en pourcentage. Quelle donnée change d’une ligne de matériau à l’autre ?

#### Solution

Le DT15 donne une température maximale de $5{,}6\,^\circ\mathrm{C}$ en juin et en août, et une température minimale de $-32{,}5\,^\circ\mathrm{C}$ en février.

$$\Delta T = 5{,}6-(-32{,}5)$$

$$\Delta T = 38{,}1\,^\circ\mathrm{C}$$

Avec les coefficients du DT16, on applique la formule donnée.

$$\frac{\Delta L}{L_0}\times 100 = 100\,\alpha\,\Delta T$$

| Matériau | Coefficient $\alpha$ en $\mathrm{^\circ C^{-1}}$ | Allongement relatif |
|---|---:|---:|
| Bois lamellé-collé | $4\times 10^{-6}$ | **0,0152 %** |
| Acier | $11\times 10^{-6}$ | **0,0419 %** |
| Béton armé | $10\times 10^{-6}$ | **0,0381 %** |

La longueur de 50 m permet de retrouver l’allongement absolu. Pour le bois, on utilise le rapport $0{,}0001524$ avant la conversion en pourcentage.

$$\Delta L = 0{,}0001524\times 50\,\mathrm{m}$$

$$\Delta L = 7{,}62\,\mathrm{mm}$$

> [!PIEGE]
> Le facteur 100 de la formule transforme le rapport sans unité en valeur exprimée en pourcentage. Pour revenir à une longueur, il faut utiliser le rapport avant multiplication par 100.

### Q2.2

> [!INDICATION]
> Repère l’exigence relative à la dilatation dans le DT14. Compare les trois pourcentages obtenus à la borne indiquée.

#### Solution

Le DT14 (exigence 004.2.1) impose une dilatation inférieure à 0,02 % de la longueur. L’allongement relatif de l’acier et celui du béton armé dépassent cette limite. **Seul le bois lamellé-collé respecte l’exigence avec 0,0152 %.**

### Q2.3

> [!INDICATION]
> Lis à la fois la durée d’exposition et la fraction minimale de capacité portante dans le DT14.

> [!INDICATION]
> Sur le DT17, place une horizontale à la fraction exigée et une verticale à la durée requise. Regarde si les courbes quittent la zone admissible avant cette durée.

#### Solution

Le DT14 (exigence 004.2.2) impose de conserver au moins 60 % de la capacité portante pendant une heure. Dans le DT17, le bois lamellé-collé reste au-dessus de 60 % sur les 60 premières minutes et se situe vers 65 % à une heure. Les courbes de l’acier et du béton franchissent le seuil avant une heure et atteignent 0 % vers 30 et 50 min respectivement. **Seul le bois lamellé-collé satisfait l’exigence dans la comparaison proposée.**

> [!METHODE]
> Une exigence de tenue pendant une durée se vérifie tout au long de l’intervalle. La courbe du matériau doit rester dans la zone qui respecte le seuil.

### Q2.4

> [!INDICATION]
> Relie la croissance de l’arbre au devenir du CO₂ atmosphérique. Comment le carbone présent dans le matériau intervient-il dans le bilan de production ?

#### Solution

Pendant sa croissance, l’arbre capte du CO₂ atmosphérique et fixe du carbone dans le bois. Dans le périmètre retenu par le DR6 pour l’extraction et la fabrication, le crédit lié à ce stockage est supérieur aux émissions de production. **Le bilan de cette étape est donc négatif.**

### Q2.5

> [!INDICATION]
> Pars de la masse linéique et de la longueur de la poutre. Utilise la charge maximale pour compter les voyages entiers.

> [!INDICATION]
> Repère les deux unités des facteurs d’émission du DR6 avant de les appliquer. Compare les totaux des trois solutions pour la même poutre.

#### Solution

Avec la masse linéique $\mu$ du lamellé-collé, la masse de la poutre de 50 m vaut

$$m = L_0\mu$$

$$m = 3\,000\,\mathrm{kg}$$

À raison de 500 kg par voyage aller-retour, le nombre de voyages vaut

$$N = \frac{3\,000}{500}$$

$$N = 6$$

Les émissions sont exprimées dans le DR6 en kg éq. CO₂. Chaque aller-retour en hélicoptère représente 184 kg éq. CO₂. La fabrication de 3 tonnes de lamellé-collé est comptabilisée à −917 kg éq. CO₂ par tonne.

| Case à compléter sur le DR6 | Bois lamellé-collé |
|---|---:|
| Masse de matériau | **3 000 kg** |
| Nombre de voyages | **6** |
| Transport ($6\times 184$) | **1 104 kg éq. CO₂** |
| Extraction et fabrication ($3\times(-917)$) | **−2 751 kg éq. CO₂** |
| Total | **−1 647 kg éq. CO₂** |

Les totaux du DR6 sont de 5 446 kg éq. CO₂ pour l’acier et de 15 375 kg éq. CO₂ pour le béton armé. **Le lamellé-collé minimise le bilan carbone combiné de la poutre (exigence 002 du DT14).** Pour le transport seul (002.2), l’acier présente les émissions les plus faibles avec 920 kg éq. CO₂.

> [!PIEGE]
> Les facteurs de fabrication sont donnés par tonne, ceux du transport par aller-retour. Convertis la masse en tonnes pour le premier calcul et conserve le nombre de voyages pour le second.

### Q2.6

> [!INDICATION]
> Compare le signe de la contrainte normale dans les deux simulations. Dans le cas où les flèches d’extrémité sont dessinées, regarde si elles tirent la barre vers l’extérieur ou poussent vers son centre.

#### Solution

Avec deux articulations et le poids négligé, les efforts aux extrémités sont axiaux. Le signe de la contrainte normale uniforme sur le DT18 distingue les deux sollicitations.

| Cas | Contrainte normale | Sollicitation de AE |
|---|---:|---|
| N° 1, refuge occupé | −2,1 MPa | **Compression simple** |
| N° 2, refuge vide | +3,2 MPa | **Traction simple** |

### Q2.7

> [!INDICATION]
> Utilise la sollicitation identifiée dans le cas n° 2 pour choisir la contrainte limite adaptée parmi celles du DT18.

> [!INDICATION]
> Fais le rapport limite sur contrainte simulée, puis confronte le coefficient réel au minimum demandé.

#### Solution

En traction, on rapporte la contrainte limite du matériau à la contrainte normale simulée dans le cas n° 2.

$$s_{\mathrm{reel}} = \frac{\sigma_{\mathrm{lim,traction}}}{\lvert\sigma_{\mathrm{sim}}\rvert}$$

$$s_{\mathrm{reel}} = \frac{19{,}5}{3{,}2}$$

$$\boxed{s_{\mathrm{reel}} \approx 6{,}1}$$

On peut retrouver l’ordre de grandeur de la contrainte simulée à partir des efforts de liaison et de la section carrée du DT18.

$$\lvert\sigma_{\mathrm{N}}\rvert = \frac{184\,000}{240\times 240}\,\mathrm{N\,mm^{-2}}$$

$$\lvert\sigma_{\mathrm{N}}\rvert \approx 3{,}2\,\mathrm{MPa}$$

Le coefficient réel dépasse le minimum de 3. **La barre AE est correctement dimensionnée vis-à-vis de la contrainte normale de traction dans ce cas.**

> [!METHODE]
> On peut aussi vérifier le dimensionnement en divisant la contrainte limite par le coefficient minimal exigé. La valeur obtenue est la contrainte admissible à comparer à celle de la simulation.

### Q2.8

> [!INDICATION]
> Associe chaque résultat à une contrainte du site ou à une exigence de sécurité. Délimite le cas mécanique étudié et considère les postes d’émissions qui entrent dans le total carbone.

#### Solution

**Le bois lamellé-collé est adapté au site du refuge.** Sa faible dilatation limite les variations de longueur entre l’hiver et l’été. Dans le scénario d’incendie du DT17, sa capacité portante reste suffisante pendant l’heure requise, ce qui ménage le délai d’évacuation. Le contreventement AE satisfait la vérification en traction dans le cas n° 2. Enfin, la poutre réalisée en plusieurs éléments est compatible avec le montage par hélicoptère et présente le meilleur bilan carbone sur le périmètre extraction, fabrication et transport.

## Bilan

- **Bâti et énergie (Q1.1.1 à Q1.2.6).** Relie la surface de l’enveloppe et la résistance de la paroi au besoin de chauffage. Pour établir un bilan quotidien, place chaque énergie du bon côté du bilan et vérifie l’état du stockage au début et à la fin.
- **Transmission de l’information (Q1.3.1 à Q1.3.6).** Repère d’abord le support et la nature du signal. Enchaîne les conversions à partir des plages d’étalonnage et utilise les champs d’une trame pour associer une valeur à sa grandeur et à son unité.
- **Production d’appoint et logistique (Q1.4.1 à Q1.4.6).** Remonte la chaîne de puissance en appliquant les rendements. Pour le ravitaillement, calcule la masse par jour et retiens le plus grand nombre de jours compatible avec la charge de l’hélicoptère.
- **Structure (Q2.1 à Q2.8).** Associe chaque calcul à un seuil ou à un critère du diagramme. La vérification de la barre porte sur son mode de sollicitation, tandis que le bilan carbone porte sur les étapes de fabrication et de transport données par le DR6.

Les prérequis à revoir sont les conversions d’unités, la proportionnalité, la différence entre puissance et énergie, les écritures binaire et hexadécimale et la lecture de courbes. Les Q1.2.5, Q1.3.2, Q1.4.3 et Q2.7 fournissent des exercices courts pour réutiliser ces méthodes.
