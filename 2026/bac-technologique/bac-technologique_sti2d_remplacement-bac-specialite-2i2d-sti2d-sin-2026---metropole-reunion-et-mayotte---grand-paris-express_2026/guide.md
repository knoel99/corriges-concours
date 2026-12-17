# Bac technologique STI2D — remplacement Bac Spécialité 2I2D/STI2D SIN 2026 - Métropole, Réunion et Mayotte - Grand Paris Express 2026 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/50dd59a08f80fd0375ed08c05877225527fc0a20#diff-b91e380da22edb59b730de3b01456ef44d70a2f96ca1da74a4477ccca78c74c6) |

## Présentation du sujet

L’épreuve 2I2D de remplacement dure 3 h 30. Les deux parties sont indépendantes, se traitent sur des copies séparées et utilisent des documents-réponses à rendre avec la copie. La calculatrice autorisée est celle indiquée sur la page de garde.

- **Partie commune (14 points, 2 h 30 indicatives).** La ligne 15 Sud et la gare Arcueil-Cachan servent à étudier les émissions et la fréquentation des transports, l’empreinte des parois en béton, la commande d’éclairage et la chaîne de puissance d’un escalier mécanique.
- **Partie spécifique SIN (6 points, 1 h indicative).** Les données de comptage sont codées en hexadécimal, envoyées vers la gare puis utilisées pour l’affichage. Les questions mobilisent la lecture d’une trame, l’adressage IPv4 et les conditions en JavaScript.

Les calculs d’émissions, de puissances, de débit et de durée sont accessibles dès qu’on a repéré les unités. Garde du temps pour les questions qui demandent de rapprocher un graphique et un document-réponse, notamment Q3.4 et Q3.5. Les indications sont à lire une par une après un premier essai.

## Partie commune — Grand Paris Express, ligne 15 Sud, gare Arcueil-Cachan

Les calculs portent successivement sur un trajet, un chantier, une rame et un escalier. Écris l’objet auquel se rapporte le résultat à côté de l’unité, par exemple « par voyageur » ou « par rame et par jour ». Cela aide à choisir quels facteurs de multiplication utiliser.

## Partie 1 — Quel est l’intérêt de la ligne 15 Sud du Grand Paris Express pour les usagers et les riverains ?

Le DT1 fournit les arguments sur le développement durable. Les DT2 à DT5 permettent ensuite de vérifier des effets chiffrés sur les trajets et la fréquentation. Un facteur d’émission se multiplie par la quantité à laquelle il s’applique. Pour un taux d’évolution, on divise l’écart par la valeur qui sert de référence.

### Q1.1

> [!INDICATION]
> Dans le DT1, relève trois actions dont les effets principaux sont différents. Cherche un effet sur le milieu, un effet sur la population ou l’insertion, et un effet sur l’activité des entreprises.

#### Solution

- **Environnemental.** La ligne facilite le report de la voiture vers les transports collectifs et donc la réduction des émissions de gaz à effet de serre (DT1).
- **Sociétal.** Une part des heures de chantier est réservée à des personnes en insertion (DT1).
- **Économique.** Confier une partie des travaux à des groupements d’entreprises du territoire soutient l’activité économique locale (DT1).

> [!METHODE]
> Pour classer un argument, nomme d’abord le bénéficiaire ou la grandeur affectée. La réduction des GES relève de l’environnement, l’accès à l’emploi ou l’insertion concerne les personnes, et les commandes aux entreprises soutiennent l’activité locale.

### Q1.2

> [!INDICATION]
> Le tableau donne des émissions pour un kilomètre. Utilise la distance correspondant à chaque moyen de transport.

> [!INDICATION]
> Pour le trajet détaillé en deux tronçons, calcule d’abord la contribution de chaque tronçon avec son propre facteur, puis additionne.

#### Solution

Pour chaque tronçon, les émissions d’un voyageur sont le produit de la distance $d$ par le facteur d’émission $f$. Les contributions s’additionnent sur un trajet qui combine des modes.

$$E_{\mathrm{trajet}} = \sum_i d_i f_i$$

| Mode actuel | Calcul en g CO₂e par voyageur | Émissions par voyageur |
| --- | ---: | ---: |
| Métro + RER | $13 \times 3{,}8 + 26 \times 6{,}6$ | **221 g CO₂e** |
| Bus | $32 \times 89$ | **2 848 g CO₂e** |
| Voiture | $30 \times 134$ | **4 020 g CO₂e** |

**Le trajet métro + RER est le moins carboné des trois trajets actuels.**

> [!METHODE]
> Vérifie l’unité avant de comparer. Le produit d’une distance en kilomètres par un facteur en g CO₂e par voyageur-kilomètre donne des g CO₂e par voyageur. La distance totale du trajet combiné ne suffit pas à déterminer la valeur sans le détail des deux tronçons.

### Q1.3

> [!INDICATION]
> Repère le mode de la ligne 15 Sud et prends la longueur de son itinéraire pour appliquer le facteur du DT2.

> [!INDICATION]
> Pour le pourcentage, rapporte la quantité évitée à celle du trajet actuel en métro + RER.

#### Solution

L’émission $E_{15}$ d’un voyageur est le produit de la distance par le facteur d’émission du métro. On multiplie 33 km par $3{,}8\ \mathrm{g\,CO_2e}$ par voyageur et par kilomètre.

$E_{15} = d_{15} f_{\text{métro}}$

$\boxed{E_{15} = 125{,}4\ \mathrm{g\,CO_2e}}$

Le taux de réduction $r$ est rapporté aux émissions $E_{\mathrm{actuel}}$ du trajet métro + RER.

$r = \frac{E_{\mathrm{actuel}}-E_{15}}{E_{\mathrm{actuel}}}$

$$r = \frac{221-125{,}4}{221}$$

**La ligne 15 Sud réduit les émissions de ce trajet d’environ 43,3 %.**

> [!METHODE]
> La baisse absolue vaut 95,6 g CO₂e par voyageur. Le rapport sans unité associé est d’environ 0,433. Pour passer à un pourcentage, on multiplie ce nombre par 100.

### Q1.4

> [!INDICATION]
> Dans les trajets du DT3, repère la destination Pont de Sèvres. Compare les deux durées de la même colonne.

> [!INDICATION]
> Écris les deux durées en secondes si la soustraction des minutes et des secondes te gêne.

#### Solution

Le DT3 indique 50 min sans le Grand Paris Express et 10 min 45 s avec lui pour rejoindre Pont de Sèvres depuis Arcueil-Cachan. Le gain $\Delta t$ est la différence entre ces deux durées.

$$\boxed{\Delta t = 39\ \mathrm{min}\ 15\ \mathrm{s}}$$

> [!METHODE]
> 50 min correspondent à 3 000 s et 10 min 45 s à 645 s. L’écart de 2 355 s correspond à 39 minutes complètes et à un reste de 15 secondes.

### Q1.5

> [!INDICATION]
> Identifie le flux de voyageurs associé à un arrêt dans chaque sens. Le pourcentage porte sur la capacité cumulée des deux rames.

> [!INDICATION]
> Convertis les plages de pointe en minutes et compte les intervalles de passage. Associe à chacun le flux correspondant aux deux sens.

#### Solution

Avec deux trains de capacité $C$, la part $p$ de voyageurs en échange donne $n = 2Cp$ par paire d’arrêts. Cela représente $2 \times 1\,000 \times 0{,}20$, soit 400 voyageurs.

Les deux plages de pointe du DT4 cumulent 240 min. Le nombre $N$ de paires de passages s’obtient en rapportant cette durée $T$ à l’intervalle $\Delta t$ de 2 min.

$$N = \frac{T}{\Delta t}$$

$$N = 120$$

Le nombre de voyageurs en échange est $Nn$, soit **48 000 voyageurs pendant les quatre heures de pointe**.

> [!METHODE]
> Dans chacune des deux plages de 2 h, l’intervalle de 2 min donne 60 passages par sens. Le regroupement en 60 paires permet d’appliquer directement le pourcentage à la capacité cumulée des deux rames.

### Q1.6

> [!INDICATION]
> Additionne les flux sur les plages horaires disjointes, puis compare la somme à la prévision. Pour un écart relatif, prends la prévision comme base.

#### Solution

La fréquentation journalière est la somme de celle des heures de pointe et de celle des heures normales.

$$N_{\mathrm{jour}} = N_{\mathrm{pointe}} + N_{\mathrm{normales}}$$

$$\boxed{N_{\mathrm{jour}} = 93\,000\ \text{voyageurs par jour}}$$

La somme de 48 000 et 45 000 donne un résultat **inférieur de 2 000 voyageurs** aux 95 000 prévus, soit un écart d’environ 2,1 % par rapport à la prévision.

### Q1.7

> [!INDICATION]
> Choisis un résultat chiffré qui intéresse directement les voyageurs. Appuie-toi sur le DT1 pour relier un changement de mode à un effet pour les riverains.

#### Solution

- **Pour les usagers**, le trajet Arcueil-Cachan – Pont de Sèvres est raccourci de 39 min 15 s.
- **Pour les riverains**, la ligne offre une alternative à la voiture. Le report d’une partie du trafic automobile vers le métro peut réduire la circulation routière et les émissions qui en résultent.

> [!METHODE]
> Une réponse de conclusion s’appuie sur un mécanisme précis. Le report vers le métro peut réduire le trafic et les émissions routières si des voyageurs abandonnent effectivement leur voiture pour ce trajet.

## Partie 2 — Comment les solutions technologiques envisagées limitent les impacts environnementaux lors de la construction de la gare ?

La fabrication du ciment intervient dans l’empreinte carbone du béton. On va de la géométrie de la paroi au volume de béton, puis du dosage à la masse de ciment, et enfin de la masse aux émissions de fabrication. Repère les deux périmètres des données. Le DT6 donne la répartition entre constituants du béton et le DT7 des facteurs d’émission par tonne de ciment.

### Q2.1

> [!INDICATION]
> Lis les parts du diagramme de composition, puis repère le constituant dominant dans l’autre diagramme du DT6.

#### Solution

Le béton est constitué **d’eau, de ciment, de sable et de graviers**. Le DT6 attribue **98 % de l’empreinte carbone des constituants au ciment**, qui représente 12 % de la masse du béton.

### Q2.2

> [!INDICATION]
> Le DT7 distingue la combustion qui chauffe le four et la réaction chimique qui a lieu pendant la cuisson. Compare les deux contributions.

> [!INDICATION]
> Dans la légende du DT7, associe les actions au phénomène qui explique la plus grande part des émissions.

#### Solution

La **décarbonatation du calcaire lors de la cuisson du clinker** est la principale source de CO₂, avec 60 % des émissions d’après le DT7. Pour la réduire, on **diminue la proportion de clinker dans le ciment et on augmente la part d’ajouts** tels que les laitiers ou les cendres.

> [!METHODE]
> Le DT7 associe environ 40 % des émissions au combustible et 60 % à la décarbonatation. Employer davantage de combustibles alternatifs agit sur la consommation de combustibles fossiles. Diminuer la quantité de clinker agit sur la quantité de matière à décarbonater.

### Q2.3

> [!INDICATION]
> Pour passer d’une surface de paroi à un volume, multiplie-la par la dimension perpendiculaire à cette surface. Vérifie l’unité de l’épaisseur.

#### Solution

Le DT6 donne une surface totale de parois $S$ de 30 000 m² et une épaisseur $e$ de 122 cm, soit 1,22 m.

$$V = Se$$

$$\boxed{V = 36\,600\ \mathrm{m^3}}$$

> [!PIEGE]
> Convertis 122 cm en mètres avant de multiplier. La cohérence dimensionnelle donne des mètres cubes à partir des mètres carrés multipliés par des mètres.

### Q2.4

> [!INDICATION]
> Utilise le volume trouvé et le dosage pour obtenir la masse totale de ciment.

> [!INDICATION]
> Lis l’unité des facteurs du DT7. Convertis la masse dans l’unité attendue avant de multiplier par chacun des deux facteurs.

#### Solution

Le dosage $d$ de 385 kg de ciment par mètre cube correspond à $0{,}385\ \mathrm{t\,m^{-3}}$. La masse est $m = Vd$. Elle vaut 14 091 t pour chacun des deux ciments. Pour un facteur d’émission $f$, les émissions de fabrication du ciment sont $E = mf$.

| DR1 | CEM I | CEM III/A |
| --- | ---: | ---: |
| Masse de ciment (t) | 14 091 | 14 091 |
| Facteur d’émission (kg CO₂e/t de ciment, DT7) | 866 | 461 |
| Émissions totales du ciment (kg CO₂e) | **12 202 806** | **6 495 951** |

$$\Delta E = E_{\mathrm{CEM\,I}} - E_{\mathrm{CEM\,III/A}}$$

Le CEM III/A évite **5 706 855 kg CO₂e** pour le ciment des parois moulées.

> [!METHODE]
> Le facteur de 461 kg CO₂e/t s’applique à une tonne de ciment. On peut aussi calculer la masse en kilogrammes, puis la diviser par 1 000 avant d’utiliser ce facteur.

### Q2.5

> [!INDICATION]
> Dans un taux de réduction, le dénominateur correspond à la situation de référence. Repère le ciment choisi comme référence.

#### Solution

$$r = \frac{\Delta E}{E_{\mathrm{CEM\,I}}}$$

$$r = \frac{5\,706\,855}{12\,202\,806}$$

La ligne en pourcentage du DR1 indique **une réduction de 46,8 %** avec le CEM III/A.

> [!METHODE]
> Comme les deux ciments sont employés à la même masse, celle-ci se simplifie dans le rapport. Le calcul avec 866 et 461 kg CO₂e/t retrouve donc le pourcentage du DR1.

### Q2.6

> [!INDICATION]
> Le seuil concerne le béton et le calcul précédent concerne son ciment. Utilise le partage de l’empreinte donné par le DT6 pour relier les deux résultats.

#### Solution

La réduction de 46,8 % porte sur les émissions liées au ciment. Dans le modèle des DT6 et DT7, à dosage identique et à empreinte inchangée pour les autres constituants, la réduction de l’empreinte des constituants du béton vaut $r_{\text{béton}} = 0{,}98\,r$, soit **environ 45,8 %**. **L’exigence d’au moins 40 % est donc satisfaite pour le béton des parois moulées dans ce modèle.**

> [!METHODE]
> Sur une base de 100 unités d’empreinte pour les constituants du béton de référence, 98 concernent le ciment. La baisse s’applique à ces 98 unités. L’hypothèse de formulation comparable borne la conclusion au béton des parois étudiées.

## Partie 3 — Comment réduire l’énergie consommée par l’éclairage d’un train ?

Une puissance mesure un transfert d’énergie par unité de temps. Le produit d’une puissance en kilowatts par une durée en heures s’exprime en kilowattheures. Quand la puissance prend plusieurs valeurs successives, on fait ce calcul sur chaque plateau du profil horaire avant d’additionner les énergies.

### Q3.1

> [!INDICATION]
> Repère le nombre d’éclairages de chaque type dans une voiture. Le DT5 indique si la valeur est donnée par appareil ou par mètre.

#### Solution

On multiplie la puissance unitaire du DT5 par le nombre d’éclairages. Pour les bandeaux latéraux, on multiplie aussi la puissance linéique par leur longueur.

| DR2 pour une voiture | Éclairages latéraux | Éclairages centraux | Seuils de porte |
| --- | ---: | ---: | ---: |
| Calcul | $2 \times 18\ \mathrm{m} \times 8\ \mathrm{W\,m^{-1}}$ | $3 \times 25\ \mathrm{W}$ | $6 \times 5\ \mathrm{W}$ |
| Puissance | **288 W** | **75 W** | **30 W** |

> [!METHODE]
> Le coefficient 8 W/m porte sur la longueur éclairée. Les deux bandeaux totalisent 36 m par voiture. Pour les éclairages centraux et de seuil, le DT5 donne directement des watts par appareil.

### Q3.2

> [!INDICATION]
> Passe de la voiture à la rame pour chacune des colonnes du DR2. Applique ensuite la consigne sur les seuils de porte.

#### Solution

Chaque puissance par voiture est multipliée par les six voitures de la rame. Les seuils sont négligés conformément à la consigne.

| DR2 pour le train | Éclairages latéraux | Éclairages centraux | Seuils de porte |
| --- | ---: | ---: | ---: |
| Puissance retenue | **1 728 W** | **450 W** | Négligée (0 W dans le calcul) |

$$\boxed{P_{\mathrm{rame}} = 2\,178\ \mathrm{W}}$$

> [!PIEGE]
> Le DR2 part des puissances unitaires du DT5. À partir de la Q3.3, prends la puissance de 2 150 W imposée par l’énoncé pour le modèle énergétique.

### Q3.3

> [!INDICATION]
> Relis la puissance et la durée fixées par l’énoncé pour cette question. Exprime les deux grandeurs dans des unités qui donnent des kWh.

#### Solution

Pour la suite, l’énoncé fixe la puissance à 2 150 W, soit 2,150 kW. Sur la durée quotidienne de 19,75 h, l’énergie consommée vaut $E = Pt$.

$\boxed{E_{\mathrm{constant}} \simeq 42{,}46\ \mathrm{kWh}\ \text{par jour}}$

> [!METHODE]
> Une heure se divise en 60 minutes. L’écriture décimale de 19 h 45 est donc 19,75 h. Cette conversion permet de multiplier directement par 2,150 kW.

### Q3.4

> [!INDICATION]
> Suis les losanges dans l’ordre à partir du début. Quelle information est testée avant les horaires ?

> [!INDICATION]
> Pour chaque branche horaire, lis la hauteur du plateau sur le graphique. Déduis aussi l’état des portes du chemin suivi jusque-là.

#### Solution

Dans le DR3, on teste d’abord l’ouverture des portes. Si le premier test donne « Non », l’horaire détermine lequel des trois autres blocs est exécuté. Les niveaux à inscrire sont les suivants.

| Branche « Oui » du DR3 | Éclairages latéraux | Éclairages centraux | Seuils de porte |
| --- | ---: | ---: | ---: |
| Train en gare, portes ouvertes | 3 | 3 | 3 |
| 5 h 30 à 6 h ou 21 h à 1 h 15 | **1** | **1** | **0** |
| 6 h à 9 h, 12 h à 15 h ou 18 h à 21 h | **2** | **2** | **0** |
| 9 h à 12 h ou 15 h à 18 h | **3** | **3** | **0** |

Les plages horaires se succèdent sans chevauchement en prenant leur début inclus et leur fin exclue. Après chaque affectation, l’algorigramme revient au test d’ouverture des portes.

> [!METHODE]
> Une plage qui traverse minuit se découpe en deux plages lorsqu’on compare des heures entre 0 h et 24 h. Ici, le test « 21 h à 1 h 15 » devient « au moins 21 h ou avant 1 h 15 ». Le test des portes reste prioritaire pendant le service.

### Q3.5

> [!INDICATION]
> Relève tous les intervalles associés à chaque niveau, même lorsqu’ils sont séparés sur le graphique.

> [!INDICATION]
> Détaille la plage nocturne de part et d’autre de minuit, puis multiplie les durées cumulées par les puissances du DR4.

#### Solution

La plage de niveau 1 qui traverse minuit dure 4 h 15, auxquelles s’ajoutent les 30 min du matin. Chacun des trois plateaux de niveau 2 et des deux plateaux de niveau 3 dure 3 h. Pour chaque niveau, l’énergie est $E_i = P_i t_i$, avec la puissance exprimée en kW.

| DR4 | Niveau 1 | Niveau 2 | Niveau 3 |
| --- | ---: | ---: | ---: |
| Durée totale (h) | **4,75** | **9** | **6** |
| Puissance (kW) | 1,2255 | 1,634 | 2,150 |
| Énergie (kWh, arrondie au Wh) | **5,821** | **14,706** | **12,900** |

La somme des trois durées est bien de 19,75 h.

> [!METHODE]
> Au niveau 1, on cumule 0,50 h le matin, 3 h avant minuit et 1,25 h après minuit. Le contrôle des 19,75 h sur les trois colonnes permet de repérer un créneau oublié ou compté deux fois.

### Q3.6

> [!INDICATION]
> Chaque énergie correspond à une portion de la journée. Additionne les valeurs du DR4 en conservant les décimales pendant le calcul.

#### Solution

$$E_{\mathrm{cycle}} = E_1 + E_2 + E_3$$

$\boxed{E_{\mathrm{cycle}} \simeq 33{,}43\ \mathrm{kWh}\ \text{par jour}}$

### Q3.7

> [!INDICATION]
> Compare les consommations journalières dans les deux modes et exprime l’économie en kWh puis en pourcentage.

> [!INDICATION]
> Repère l’événement qui peut imposer un retour temporaire à la puissance maximale.

#### Solution

L’économie $\Delta E$ est la différence entre les consommations à puissance constante et avec le cycle. On la rapporte à la consommation à puissance constante pour obtenir le taux d’économie.

$$\Delta E = E_{\mathrm{constant}} - E_{\mathrm{cycle}}$$

$$\Delta E \simeq 9{,}04\ \mathrm{kWh}$$

$$r = \frac{\Delta E}{E_{\mathrm{constant}}}$$

**Le cycle circadien économise environ 9,04 kWh par train et par jour dans le modèle du sujet, soit 21,3 %.** Le retour ponctuel au niveau 3 à l’ouverture des portes peut réduire cette économie. Les durées correspondantes ne sont pas fournies.

> [!METHODE]
> Les deux consommations se rapportent à la même durée de service. La différence provient des plages où la puissance est abaissée. Une ouverture au niveau 1 ou 2 augmenterait la puissance par rapport au plateau prévu.

## Partie 4 — Comment réduire la consommation énergétique des escaliers mécaniques permettant d’accéder aux quais ?

Le DR5 représente la chaîne de puissance de l’entraînement des marches. Dans une chaîne de puissance, on distingue l’alimentation, la distribution commandée, la conversion d’énergie, l’adaptation du mouvement et sa transmission. La durée d’utilisation et la puissance absorbée interviennent toutes deux dans la consommation.

### Q4.1

> [!INDICATION]
> Suis la chaîne de puissance du réseau jusqu’aux marches. Pour chaque case, identifie ce que le bloc fait à la puissance qui le traverse.

#### Solution

| Bloc du DR5 | Fonction |
| --- | --- |
| Coffret d’alimentation électrique et protections | **Alimenter** |
| Variateur de vitesse | **Distribuer** |
| Moteur asynchrone | **Convertir** |
| Réducteur | **Adapter** |
| Transmissions par chaînes | **Transmettre** |

> [!METHODE]
> Le variateur commande l’alimentation électrique du moteur. Le réducteur conserve une rotation en changeant la vitesse et le couple. La transmission par chaînes achemine le mouvement jusqu’aux marches.

### Q4.2

> [!INDICATION]
> Repère l’endroit où la nature de l’énergie change. Pour les liaisons mécaniques, précise le mouvement associé à la sortie de chaque bloc.

#### Solution

| Liaison repérée sur le DR5 | Énergie |
| --- | --- |
| Variateur → moteur | **Électrique** |
| Moteur → frein mécanique | **Mécanique de rotation** |
| Frein mécanique → réducteur | **Mécanique de rotation** |
| Réducteur → transmissions par chaînes | **Mécanique de rotation** |
| Transmissions par chaînes → marches | **Mécanique de translation des marches** |

### Q4.3

> [!INDICATION]
> Dans le triangle rectangle, identifie le côté opposé à l’angle de 30° et l’hypoténuse. Utilise la relation en sinus donnée dans le sujet.

> [!INDICATION]
> La vitesse est exprimée en mètres par seconde. Quel quotient donne un temps en secondes ?

#### Solution

La longueur inclinée $L_1$ est l’hypoténuse du triangle. La hauteur $H$ de 7,4 m est le côté opposé à l’angle de 30°.

$$L_1 = \frac{H}{\sin(30^\circ)}$$

$$\boxed{L_1 = 14{,}8\ \mathrm{m}}$$

Avec $v = 0{,}5\ \mathrm{m\,s^{-1}}$, le temps de parcours sur cette longueur est donné par le quotient suivant.

$$t = \frac{L_1}{v}$$

$$\boxed{t = 29{,}6\ \mathrm{s}}$$

### Q4.4

> [!INDICATION]
> Cherche sur le DT8 la durée inscrite le long du tronçon entre les deux niveaux étudiés. Arrondis ton calcul à la précision du schéma.

#### Solution

Le DT8 indique **30 s** pour l’escalier entre le rez-de-chaussée et le niveau −1. La durée calculée de **29,6 s** s’arrondit à 30 s. Les deux valeurs sont cohérentes.

> [!PIEGE]
> Le DT8 comprend aussi des temps de marche sur les paliers. Pour la comparaison, prends les 30 s portées le long de l’escalier étudié.

### Q4.5

> [!INDICATION]
> Repère les deux plages de pointe du DT4. Calcule leur durée cumulée et utilise la puissance absorbée d’un seul escalier.

#### Solution

Les deux plages de pointe du DT4 totalisent 4 h. À la puissance moyenne absorbée de 12 kW par escalier, l’énergie vaut $E = Pt$.

$\boxed{E_{\mathrm{pointe}} = 48\ \mathrm{kWh}\ \text{par escalier et par jour}}$

### Q4.6

> [!INDICATION]
> Compare les deux énergies sur leurs plages cumulées. Quel bloc du DR5 permet d’agir sur la vitesse des marches quand l’escalier est vide ?

#### Solution

Sur une journée, un escalier absorbe 52 kWh aux heures normales contre 48 kWh aux heures de pointe. **Les heures normales représentent 4 kWh de plus** sur leur plage horaire cumulée.

On peut utiliser **un détecteur de présence couplé au variateur**. L’escalier ralentit en l’absence de voyageurs et revient à sa vitesse nominale lorsqu’une personne se présente.

> [!METHODE]
> Les heures normales du DT4 cumulent 15 h 45. En moyennant les 52 kWh sur cette fenêtre complète, on obtient environ 3,30 kW aux heures normales, contre 12 kW en pointe. Une énergie cumulée légèrement supérieure est compatible avec une puissance moyenne plus faible sur une durée bien plus longue.

## Partie spécifique — Systèmes d’information et numérique

On suit le nombre de passagers depuis la trame qui le transporte jusqu’à l’image affichée. Les trois compétences sont autonomes. Tu peux par exemple résoudre l’affichage à partir de ses seuls seuils.

## Partie A — Comment communiquer des informations entre le train et le quai ?

Pour décoder une trame, il faut connaître l’ordre, la taille et le sens des champs. Deux chiffres hexadécimaux occupent un octet, soit 8 bits. Le préfixe `0x` signale le type d’écriture. Lors d’une transmission, le débit en bits par seconde relie la taille de la trame à la durée d’émission.

### QA.1

> [!INDICATION]
> Compte les chiffres hexadécimaux présents dans le champ d’une voiture du DTS1. Déduis-en la largeur binaire.

> [!INDICATION]
> Dans un entier non signé codé sur cette largeur, quelle configuration des bits produit la valeur maximale ?

#### Solution

Le DTS1 code l’effectif d’une voiture sur deux chiffres hexadécimaux, soit un octet. Un effectif est un entier non signé. Sa valeur maximale est donc celle de l’octet `0xFF`.

$N_{\max} = 2^8-1$

**Le champ peut ainsi représenter jusqu’à 255 personnes par voiture.**

> [!METHODE]
> Huit bits donnent 256 valeurs distinctes en comptant zéro. Le champ d’effectif est interprété selon sa position dans la trame. L’octet `0xFF` situé dans le champ final joue le rôle de délimiteur.

### QA.2

> [!INDICATION]
> Localise le champ « Voiture 3 » dans l’exemple du DTS1, puis utilise les poids des deux chiffres en base 16.

#### Solution

Le DTS1 donne `0x79` dans le champ « Voiture 3 ». En base 16, la valeur de ce champ est $7 \times 16 + 9$, soit **121 personnes**.

### QA.3

> [!INDICATION]
> Le DTS1 donne des codes distincts pour la mission, la station courante et la direction. Relève chaque code dans sa propre liste.

> [!INDICATION]
> Écris l’effectif en base 16 par division euclidienne. Garde les valeurs déjà imprimées sur la trame du DRS1.

#### Solution

D’après le DTS1, le code du service Express est `0x03`, celui de la station Arcueil-Cachan `0x06` et celui de la direction Noisy-Champs `0x01`. La division de 197 par 16 donne un quotient de 12 et un reste de 5. Le chiffre hexadécimal de valeur 12 est `C`, d’où `0xC5` pour la voiture 3.

Les quatre champs à compléter, dans l’ordre, sont **`0x03`, `0x06`, `0x01` et `0xC5`**. La trame DRS1 complétée est la suivante.

```text
0xAA 0x06 0x06 0x03 0x06 0x01 0x7D 0x63 0xC5 0x21 0x42 0x78 0xFF
```

> [!PIEGE]
> Le code de la station courante indique l’arrêt du train. Le code de direction identifie le sens de circulation. Utilise la liste propre à chaque champ et conserve l’identifiant de train fourni sur le DRS1.

### QA.4

> [!INDICATION]
> Compte chaque champ jusqu’au délimiteur de fin, puis convertis le nombre d’octets en nombre de bits.

#### Solution

La trame contient six champs d’en-tête, dont `Start`, six champs d’effectif et le champ `Stop`. Les 13 champs occupent chacun un octet.

$$\boxed{N_{\mathrm{bits}} = 104\ \mathrm{bits}}$$

### QA.5

> [!INDICATION]
> Pour obtenir une durée, divise la taille de la trame par le débit. Exprime le débit en bits par seconde avant de convertir le résultat en millisecondes.

#### Solution

Le débit théorique du DTS2 est $D = 5\,500\ \mathrm{bit\,s^{-1}}$ pour le réseau propriétaire. Le temps de transmission des $N$ bits de la trame au débit indiqué est le quotient suivant.

$$t = \frac{N}{D}$$

$$t = \frac{104}{5\,500}\ \mathrm{s}$$

**La durée théorique de transmission est d’environ 18,9 ms.**

> [!METHODE]
> Dans le tableau des débits, le préfixe kilo vaut 1 000. En divisant un nombre de bits par un débit en bits par seconde, on obtient des secondes. Une seconde contient 1 000 millisecondes.

### QA.6

> [!INDICATION]
> Vérifie séparément la portée annoncée et le délai de transmission. Un réseau doit satisfaire les deux contraintes simultanément.

#### Solution

**Seul le réseau propriétaire peut satisfaire les deux critères d’après le DTS2.** Les 16,1 km se situent dans sa plage de portée typique annoncée de 15 à 20 km et les 18,9 ms calculées sont inférieures à 20 ms. Il faut vérifier que la portée effective atteint au moins 16,1 km, car 15 km ne suffiraient pas. Les autres technologies proposées ont une portée annoncée d’au plus 10 km.

> [!METHODE]
> Le calcul de la question A.5 mesure le temps d’émission au débit nominal. À titre d’estimation, la propagation radio sur 16,1 km à environ 300 000 km/s ajouterait 0,054 ms. La somme théorique reste inférieure à 20 ms. Le DTS2 indique des portées typiques et des débits théoriques.

## Partie B — Comment communiquer au sein du réseau informatique ?

Une adresse IPv4 compte 32 bits. Dans la notation CIDR, le nombre après la barre oblique donne la longueur du préfixe de réseau. Pour obtenir l’adresse du réseau, on met les autres bits à zéro. En adressage IPv4 usuel, l’adresse de réseau et l’adresse de diffusion sont réservées dans les sous-réseaux considérés ici.

### QB.1

> [!INDICATION]
> Un masque CIDR de longueur donnée commence par autant de bits à 1. Écris le masque par octet, puis annule les bits d’hôte de l’adresse de l’afficheur.

#### Solution

DRS2 donne `10.10.20.2/25` pour l’afficheur de la voiture 1. Le préfixe `/25` donne le masque **`255.255.255.128`**. Les 25 premiers bits sont conservés et les sept bits d’hôte sont mis à zéro. Le dernier octet, `2`, devient `0`. **L’adresse de réseau est `10.10.20.0/25`.**

> [!METHODE]
> Les 24 premiers bits du masque donnent trois octets à 255. Dans le quatrième octet, seul le bit de poids 128 est à 1. Un ET bit à bit avec le masque conserve exactement les 25 bits du préfixe.

### QB.2

> [!INDICATION]
> Garde le masque associé au préfixe de la caméra. Examine le dernier octet en binaire pour déterminer quel bit est conservé dans l’adresse de réseau.

#### Solution

La caméra 1 a l’adresse `10.10.20.129/25`. Son masque est donc **`255.255.255.128`**. Le dernier octet, `129`, vaut `10000001` en binaire. Le premier bit est conservé et les sept autres sont annulés, ce qui donne `128`. **L’adresse de réseau est `10.10.20.128/25`.**

> [!METHODE]
> Avec un /25, le quatrième octet est réparti en deux blocs de 128 valeurs. Les deux blocs commencent respectivement à 0 et à 128. On peut ainsi trouver la base du réseau à partir du bloc auquel appartient l’hôte.

### QB.3

> [!INDICATION]
> Compare les adresses obtenues après application des masques. La longueur du préfixe détermine la taille de chaque bloc.

#### Solution

**Les afficheurs et les caméras appartiennent à deux sous-réseaux différents.** Avec le même masque `/25`, les afficheurs appartiennent à `10.10.20.0/25` et les caméras à `10.10.20.128/25`.

### QB.4

> [!INDICATION]
> Repère les équipements de la branche de droite du DRS2 et les deux adresses déjà imprimées. Vérifie si les préfixes de réseau concordent.

> [!INDICATION]
> En partant de l’adresse imprimée du comptage, détermine le bloc `/27`. Choisis ensuite des adresses d’hôtes distinctes à l’intérieur de ce bloc.

#### Solution

Le DRS2 imprime `172.116.50.225/27` pour le routeur et `172.16.50.254/27` pour le système central de comptage. Un masque `/27` conserve intégralement les trois premiers octets. Ces deux adresses donnent donc deux réseaux différents. Pour adresser les équipements de la même branche dans un sous-réseau commun, on retient le préfixe `172.16.50.224/27` du comptage et on corrige le deuxième octet du routeur, dont l’adresse devient `172.16.50.225/27`.

Les adresses d’hôte vont de `172.16.50.225` à `172.16.50.254`. Une affectation possible est la suivante.

| Équipement | Adresse IP dans cette affectation |
| --- | --- |
| Stockage vidéo | **`172.16.50.226/27`** |
| Système central de comptage | **`172.16.50.254/27`** (déjà indiquée) |
| Système sonore (deuxième case du DRS2) | **`172.16.50.227/27`** |

> [!METHODE]
> Dans le dernier octet, un /27 laisse des blocs de 32 valeurs. L’octet 254 est dans le bloc 224 à 255. La première valeur désigne le réseau et la dernière la diffusion. Toute adresse d’hôte libre dans les valeurs intermédiaires peut convenir à l’équipement à renseigner.

### QB.5

> [!INDICATION]
> Combien de bits restent pour numéroter les hôtes ? Déduis du total les deux adresses réservées, puis toutes les adresses effectivement occupées dans le bloc retenu.

#### Solution

Le préfixe `/27` laisse cinq bits d’hôte. En retranchant l’adresse de réseau et l’adresse de diffusion, le nombre d’adresses utilisables est $2^5-2$, soit 30. Quatre sont occupées après l’affectation de la question B.4, par le routeur, le comptage, le stockage et le système sonore.

**Le sous-réseau peut accueillir 26 appareils supplémentaires** avec le plan d’adressage retenu.

> [!PIEGE]
> L’interface du routeur occupe elle aussi une adresse utilisable du sous-réseau. L’adresse de diffusion et l’adresse de réseau ont déjà été retranchées en passant des 32 valeurs aux 30 adresses d’hôte.

## Partie C — Comment sont affichées les informations des voitures sur le quai ?

L’élément image est déjà récupéré par le script du DRS3. Il suffit d’affecter à sa propriété `src` le nom du fichier correspondant à l’intervalle de fréquentation. Les opérateurs `<`, `>=` et `&&` permettent respectivement de tester une borne stricte, une borne incluse et la satisfaction simultanée de deux conditions.

### QC.1

> [!INDICATION]
> Relie les trois images aux trois intervalles définis par le texte. Vérifie le sort des valeurs exactement aux seuils.

> [!INDICATION]
> Le DRS3 utilise `<` pour la borne haute orange. Pour inclure le dernier entier de l’intervalle, cherche la borne stricte qui le suit.

#### Solution

Le nombre de passagers est entier. L’orange comprend donc les valeurs de 50 à 100 incluses et le rouge commence à 101. La fonction utilise `imageElement`, déjà défini dans le DRS3.

À la ligne 30 du DRS3, `else if ((` ouvre deux parenthèses. On inscrit `50)` dans la case qui suit `>=` pour fermer la première comparaison.

```javascript
function changerCouleurVoiture(nombreDePersonnes) {
    if (nombreDePersonnes < 50) {
        imageElement.src = "voiture1.jpg";
    } else if ((nombreDePersonnes >= 50) && nombreDePersonnes < 101) {
        imageElement.src = "voiture2.jpg";
    } else if (nombreDePersonnes >= 101) {
        imageElement.src = "voiture3.jpg";
    }
}
```

> [!METHODE]
> Teste des valeurs de part et d’autre de chaque seuil et sur le seuil lui-même. Ici, 49 sélectionne l’image verte, 50 et 100 l’orange, et 101 la rouge.

### QC.2

> [!INDICATION]
> Choisis un entier à l’intérieur de l’intervalle où la branche orange s’exécute.

#### Solution

**75 passagers**, par exemple, correspondent à un affichage orange, puisque 75 appartient à l’intervalle de 50 à 100 inclus.

## Bilan

- **Bilans et pourcentages.** Calcule une quantité par tronçon ou par constituant, additionne les contributions puis choisis la référence du pourcentage. La comparaison des trajets et celle des deux ciments utilisent cette même démarche.
- **Puissance, énergie et commandes.** Pour un fonctionnement en plusieurs régimes, découpe la durée en plages à puissance constante. Vérifie que la somme des durées couvre la fenêtre de service, même lorsqu’elle traverse minuit. Dans une chaîne de puissance, repère la conversion d’énergie et le mouvement de sortie de chaque transmission.
- **Information numérique.** Revois les conversions entre octets, bits et hexadécimal, puis l’application d’un masque IPv4. La portée et le débit se vérifient séparément. Pour programmer un classement, teste les valeurs aux frontières des intervalles, comme 50 et 100 passagers.

Les exercices de même type se vérifient avec trois contrôles simples. Pour les calculs physiques, suis les unités jusqu’au résultat. Pour un plan IPv4, vérifie le préfixe et les adresses occupées. Pour un algorithme, suis une entrée qui emprunte chacune des branches, y compris les cas de seuil.
