# Bac technologique STI2D — STI2D sept-2021-sujet -SIN (septembre) 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/18d24641bada09845f33cfec07a9c974920295e2#diff-2e61d871a7e42efe450dae1af18529f25ba2fca5d3babdb0799a13265cd30d48) |

## Présentation du sujet

L’épreuve de spécialité d’ingénierie, innovation et développement durable, enseignement spécifique systèmes d’information et numérique (SIN), dure quatre heures. La calculatrice en mode examen ou sans mémoire est autorisée. L’étude porte sur une chaudière à granulés de bois, de son impact environnemental jusqu’à l’affichage de la consommation.

- **Partie commune, 12 points et 2 h 30 indicatives.** Les parties 1 et 2 exploitent les données d’émissions. La partie 3 dimensionne le silo. La partie 4 enchaîne la lecture d’une courbe de chauffe, des bilans d’énergie et de débit, puis le réglage de l’apport d’air.
- **Partie spécifique, 8 points et 1 h 30 indicative.** A étudie la résolution du pesage. B porte sur la transmission au serveur en HTTP et C sur le bus interne de la chaudière. D exploite les relevés et E dimensionne l’archivage.

Le sujet demande deux copies séparées. Dans la partie spécifique, A, D et E sont obligatoires et **le candidat choisit B ou C**. Les deux choix sont proposés ici pour l’entraînement. Les questions de lecture directe et de conversion peuvent être traitées rapidement. Gardez du temps pour renseigner les documents réponses, en particulier les tests du DR2 et les champs du DRS3 ou de la trame Ethernet. Pour chaque question, essayez la piste proposée avant d’ouvrir la solution.

## Partie commune — Chaudière à granulés

Les parties 1 à 4 s’appuient sur les documents techniques DT1 à DT9 et sur les documents réponses DR1 et DR2.

## Partie 1 — Le chauffage au bois permet-il de réduire les émissions de gaz à effet de serre ?

**Rappel de cours.** Un facteur d’émission par MWh utile rapporte les émissions à la quantité de chaleur livrée au logement. Pour estimer la contribution d’une énergie au chauffage des foyers, on pondère ce facteur par sa fréquence d’utilisation. Convertir les pourcentages en fractions avant de multiplier.

### Q1.1

> [!INDICATION]
> Relevez la barre la plus longue du graphique du DT1 et lisez son unité sur l’axe des abscisses.

#### Solution

La barre la plus longue du DT1 est celle du **fioul domestique**, à **466 kg équivalent CO₂ par MWh de chaleur utile**.

### Q1.2

> [!INDICATION]
> Cherchez le plus grand pourcentage dans le tableau de répartition des énergies de chauffage du DT1.

#### Solution

La part la plus élevée dans le tableau du DT1 est celle de **l’électricité**, qui représente **35,1 %** des énergies utilisées pour le chauffage des foyers français.

### Q1.3

> [!INDICATION]
> Reprenez le calcul d’exemple pour le gaz et appliquez-le à chaque colonne. Le tableau donne les parts d’utilisation et le graphique donne les facteurs d’émission.

#### Solution

Pour chaque énergie, on multiplie son facteur d’émission par sa part d’utilisation exprimée en fraction.

| Énergie | Part d’utilisation | Facteur (kg éq. CO₂ par MWh utile) | Contribution (kg éq. CO₂ par MWh utile) |
|---|---:|---:|---:|
| Gaz | 28,6 % | 222 | $0{,}286 \times 222 \approx 63{,}5$ |
| Électricité | 35,1 % | 180 | $0{,}351 \times 180 \approx 63{,}2$ |
| Fioul | 15,4 % | 466 | $0{,}154 \times 466 \approx 71{,}8$ |
| Bois (moyenne) | 17,3 % | 37 | $0{,}173 \times 37 \approx 6{,}4$ |

**Le fioul apporte la contribution la plus élevée des quatre énergies comparées.**

> [!PIEGE]
> Multiplier par la part écrite en pourcentage exige de la diviser par 100. La contribution ainsi obtenue concerne l’ensemble du chauffage des foyers. Le facteur d’émission de l’énergie considérée garde sa valeur propre.

### Q1.4

> [!INDICATION]
> Pour la substitution d’un combustible, comparez les facteurs d’émission à service rendu égal, en prenant la même quantité de chaleur utile.

#### Solution

À chaleur utile égale, **remplacer le fioul par le bois** limite le plus les émissions parmi les énergies proposées. Le DT1 donne en moyenne **37 kg éq. CO₂ par MWh utile** pour la filière bois contre **466** pour le fioul.

> [!METHODE]
> Le DT1 raisonne sur le cycle de vie. La moyenne de la filière bois inclut des émissions liées à la préparation et à la distribution du combustible. Le faible facteur d’émission est donc une donnée de comparaison pour la chaleur utile livrée.

## Partie 2 — Quel est l’impact du chauffage au bois sur les émissions de particules fines ?

**Rappel de cours.** Une part est toujours rapportée à un ensemble. Lorsque le bois représente une fraction des émissions résidentielles, elles-mêmes une fraction des émissions totales, le produit des deux fractions donne la part du bois dans le total. Dans un scénario de remplacement, le total peut changer et il faut préciser le total auquel chaque part se rapporte.

### Q2.1

> [!INDICATION]
> Reliez le diamètre de ces particules à leur pénétration dans l’organisme, puis examinez les substances qu’elles peuvent transporter.

#### Solution

Leur diamètre, inférieur à $10\,\mathrm{\mu m}$ selon le DT1, permet aux PM10 de pénétrer dans les voies respiratoires. Elles peuvent contenir des métaux lourds et des hydrocarbures cancérogènes. **Leur inhalation accroît notamment les risques de cancer du poumon et de maladies cardiovasculaires.**

### Q2.2

> [!INDICATION]
> Identifiez d’abord la part du secteur résidentiel dans le diagramme circulaire. Sur quel ensemble porte ensuite le pourcentage donné dans le paragraphe sur le chauffage au bois ?

#### Solution

En Île-de-France en 2010, le secteur résidentiel émet $29\,\%$ des PM10 et le chauffage au bois représente $80\,\%$ des émissions résidentielles.

$$p_{\mathrm{bois}} = 0{,}29 \times 0{,}80$$

$$\boxed{p_{\mathrm{bois}} = 23{,}2\,\%}$$

Le trafic routier représente **25 %** du total. Le chauffage au bois des ménages émet donc une part comparable, inférieure de **1,8 point de pourcentage**.

> [!METHODE]
> En prenant 100 unités de PM10 totales, 29 viennent du résidentiel, puis 80 % de ces 29 viennent du bois. Les 25 unités du trafic routier se lisent directement dans le diagramme sectoriel.

### Q2.3

> [!INDICATION]
> Appliquez à la part obtenue en Q2.2 la fraction attribuée par le DT1 aux appareils à foyer ouvert.

#### Solution

Les foyers ouverts produisent la moitié des émissions du chauffage au bois résidentiel.

$$p_{\mathrm{ouvert}} = 0{,}50 \times 23{,}2\,\%$$

$$\boxed{p_{\mathrm{ouvert}} = 11{,}6\,\%}$$

### Q2.4

> [!INDICATION]
> Prenez comme référence la quantité totale de PM10 avant remplacement et isolez la contribution des appareils remplacés.

> [!INDICATION]
> Appliquez le facteur du DT1 à cette seule contribution. Reconstituez ensuite le total, en gardant les autres contributions constantes.

#### Solution

À usage de chauffage comparable, les appareils à granulés de remplacement émettent huit fois moins que les foyers ouverts. Rapportées au total initial, leurs émissions sont de $11{,}6\,\%/8$, soit **1,45 %**. Les autres émissions étant supposées constantes, le nouveau total vaut **89,85 % du total initial**.

$$\boxed{\text{Baisse des émissions totales de PM10} = 10{,}15\,\%}$$

Avec le nouveau total pour base, les appareils installés représentent **environ 1,61 %** des émissions. L’ensemble du chauffage au bois des ménages représente $13{,}05\,\%$ du total initial, en additionnant les $11{,}6\,\%$ des autres appareils à bois et les $1{,}45\,\%$ des appareils de remplacement. Cela correspond à **environ 14,5 % du nouveau total**. Le passage des foyers ouverts aux granulés réduit les émissions de particules.

Le calcul peut se poser sur une base de $100$ unités de PM10. On retire $11{,}6$ unités de foyers ouverts et on ajoute $1{,}45$ unité d’appareils à granulés. La combinaison donne $89{,}85$ unités au total.

> [!PIEGE]
> La part des seuls appareils de remplacement se calcule avec le rapport $1{,}45/89{,}85$. La baisse de $10{,}15\,\%$ se rapporte au total d’origine. Les $14{,}5\,\%$ décrivent la part de tout le chauffage résidentiel au bois dans le nouveau total.

## Partie 3 — Comment évaluer la consommation annuelle en granulés ?

**Rappel de cours.** Le PCi donne une énergie de combustion par unité de combustible. Le rendement est le quotient de l’énergie utile par l’énergie de combustion. Pour retrouver la masse de combustible à partir du besoin en chaleur, on divise le besoin par l’énergie utile fournie par un kilogramme. La relation $m=\rho V$ permet ensuite de dimensionner le stockage.

### Q3.1

> [!INDICATION]
> Repérez dans le DT2 la quantité de produit à laquelle correspond chaque valeur en kWh.

#### Solution

Le DT2 donne les pouvoirs calorifiques inférieurs suivants.

$$\boxed{PCi_{\mathrm{fioul}} = 9{,}97\,\mathrm{kWh\,L^{-1}}}$$

$$\boxed{PCi_{\text{granulés}} = 4\,600\,\mathrm{kWh\,t^{-1}}}$$

Par kilogramme de granulés, cela donne $4{,}6\,\mathrm{kWh\,kg^{-1}}$.

### Q3.2

> [!INDICATION]
> Calculez d’abord l’énergie de combustion du volume annuel de fioul. Utilisez le rendement pour en déduire la chaleur disponible pour le logement.

#### Solution

L’énergie thermique utile est l’énergie du combustible multipliée par le rendement de l’ancienne chaudière.

$$E_T = \eta_{\mathrm{fioul}}\,V_{\mathrm{fioul}}\,PCi_{\mathrm{fioul}}$$

$$E_T = 0{,}75 \times 1\,380 \times 9{,}97\,\mathrm{kWh}$$

$$\boxed{E_T \approx 10\,319\,\mathrm{kWh}\text{ par an}}$$

L’énergie libérée par le fioul avant prise en compte du rendement vaut $13\,758{,}6\,\mathrm{kWh}$ sur l’année. Les $75\,\%$ valorisés par l’ancienne chaudière donnent le besoin utile à reporter à la question suivante.

### Q3.3

> [!INDICATION]
> Dans le DT3, repérez le rendement correspondant au fonctionnement à charge partielle.

> [!INDICATION]
> Exprimez la chaleur utile fournie par un kilogramme de granulés. Utilisez-la pour retrouver la masse qui fournit le besoin annuel de la Q3.2.

#### Solution

Le DT3 indique un **rendement de 91 % à charge partielle**. On conserve le même besoin annuel en chaleur utile.

$$m_{\text{granulés}} = \frac{E_T}{\eta_{\text{granulés}}\,PCi_{\text{granulés}}}$$

$$m_{\text{granulés}} = \frac{10\,318{,}95}{0{,}91 \times 4{,}6}\,\mathrm{kg}$$

$$\boxed{m_{\text{granulés}} \approx 2\,465\,\mathrm{kg}}$$

> [!METHODE]
> Avec le rendement retenu, chaque kilogramme de granulés fournit $4{,}186\,\mathrm{kWh}$ utiles, car seule une fraction de son potentiel de combustion chauffe l’eau. Vérifiez que la division des kWh annuels par ces kWh par kilogramme donne une masse en kg.

### Q3.4

> [!INDICATION]
> Partez de la relation entre masse volumique, masse et volume. Comparez le résultat aux deux bornes de capacité du silo.

#### Solution

Avec la masse volumique de $600\,\mathrm{kg\,m^{-3}}$ du DT4, le volume à stocker vaut

$$V_{\text{granulés}} = \frac{m_{\text{granulés}}}{\rho_{\text{granulés}}}$$

$$V_{\text{granulés}} \approx \frac{2\,465}{600}\,\mathrm{m^3}$$

$$\boxed{V_{\text{granulés}} \approx 4{,}11\,\mathrm{m^3}}$$

Le silo ECO200P offre de $3{,}2$ à $4{,}6\,\mathrm{m^3}$ selon la hauteur de montage. **Il convient si sa configuration offre au moins $4{,}11\,\mathrm{m^3}$**, par exemple à la hauteur maximale de $2{,}30\,\mathrm{m}$. Le volume minimal est insuffisant.

À la capacité volumique maximale, la masse admissible selon la masse volumique de l’exercice est de $2\,760\,\mathrm{kg}$. La réserve de volume est voisine de $0{,}49\,\mathrm{m^3}$ pour la configuration à $2{,}30\,\mathrm m$.

> [!PIEGE]
> Le DT5 donne une plage de volumes. Le choix est justifié lorsque la capacité de la configuration installée est supérieure au besoin de la saison.

### Q3.5

> [!INDICATION]
> À l’abscisse 2019, identifiez les deux courbes grâce aux flèches de la légende. Pour interpréter l’écart, regardez aussi les courbes d’importation et d’exportation.

#### Solution

À l’abscisse 2019 du DT6, on lit environ **1,65 million de tonnes produites** et **1,80 million de tonnes consommées**. L’écart est d’environ **150 000 tonnes**. Le graphique montre un solde des échanges importateur, avec davantage de granulés importés qu’exportés.

> [!METHODE]
> À variation de stock négligée, la consommation intérieure correspond à la production augmentée des importations et diminuée des exportations. Ici, le signe de l’écart sur le graphique concorde avec ce bilan. Les ordonnées sont des lectures approchées.

### Q3.6

> [!INDICATION]
> Exprimez la production nationale et le besoin par foyer dans la même unité de masse. Cherchez combien de fois le besoin d’un foyer tient dans la production lue.

#### Solution

On divise la production nationale de 2019 par la consommation moyenne annuelle d’un foyer.

$$N_{\mathrm{foyers}} = \frac{P_{\mathrm{2019}}}{m_{\mathrm{foyer}}}$$

$$N_{\mathrm{foyers}} \approx \frac{1\,650\,000}{2{,}5}$$

$$\boxed{N_{\mathrm{foyers}} \approx 660\,000}$$

### Q3.7

> [!INDICATION]
> Appuyez-vous sur les blocs de questions précédents et la mise en situation. Cherchez un argument concret pour chacun des trois piliers demandés.

#### Solution

- **Économie.** Les granulés valorisent les résidus de l’industrie du bois. La production française constitue une ressource pour remplacer une partie du fioul domestique. Un silo correctement dimensionné permet de concentrer l’approvisionnement sur une livraison par saison de chauffe.
- **Social.** Le dosage automatique et le stockage saisonnier facilitent l’usage du chauffage. Le remplacement des foyers ouverts réduit l’exposition aux particules, avec un bénéfice sanitaire.
- **Environnement.** Le bois présente un facteur d’émission de gaz à effet de serre bien inférieur à celui du fioul dans le DT1. L’usage de granulés dans un appareil adapté réduit aussi les PM10 par rapport au foyer ouvert. Le rendement de $91\,\%$ à charge partielle limite la quantité de combustible nécessaire.

## Partie 4 — Comment optimiser le fonctionnement de la chaudière ?

La température extérieure et la consigne intérieure déterminent la température d’eau demandée. La chaudière ajuste l’apport de granulés et d’air pour assurer la chauffe.

**Rappel de cours.** Une variation de température $\Delta\theta$ reçoit la même valeur numérique en degrés Celsius et en kelvins. L’énergie de chauffe s’exprime en joules avec la capacité thermique massique donnée. Pour obtenir des watts, on rapporte cette énergie à une durée en secondes. Un débit se calcule en divisant une masse ou un volume par la durée correspondante.

### Q4.1

> [!INDICATION]
> Suivez les flèches du DR1 de leur source à leur destination. Repérez les échanges de données de température, le trajet des granulés et la liaison qui exprime un transfert de chaleur.

#### Solution

Sur le DR1, les traits à repasser sont les suivants.

| Couleur | Trajet sur le diagramme |
|---|---|
| **Bleu** | Consigne de température vers le tableau de commande. Mesures de la sonde extérieure et de la sonde d’eau de départ chauffage vers la carte de gestion du chauffage. Échanges des données de température sur l’eBUS qui relie les cartes et le tableau. |
| **Vert** | Entrée des granulés dans le stockage journalier, puis transfert de ce stockage à la vis de dosage, à la vis anti-retour de flammes et enfin à la chambre de combustion. |
| **Rouge** | Liaison « Chaleur » de la chambre de combustion vers l’échangeur de chaleur. |

> [!METHODE]
> Suivez le signal de la sonde d’eau depuis la sortie de la sonde jusqu’à l’entrée de la carte de gestion du chauffage. Le départ d’eau de l’échangeur est le point où la sonde effectue sa mesure. Le même repérage source-destination s’applique aux autres flux.

### Q4.2

> [!INDICATION]
> Déterminez la consigne intérieure active juste après 5 h, puis sélectionnez la droite correspondante sur le DT7.

> [!INDICATION]
> Projetez l’abscisse de température extérieure sur cette droite puis sur l’axe vertical. Appliquez l’arrondi demandé à la lecture obtenue.

#### Solution

Après 5 h, la température de confort demandée est $20\,^\circ\mathrm{C}$. Dans le DT7, à l’abscisse $\theta_{\mathrm{ext}}=7\,^\circ\mathrm{C}$, la droite de consigne intérieure $20\,^\circ\mathrm{C}$ donne une température d’eau entre $42$ et $43\,^\circ\mathrm{C}$. En arrondissant à l’entier supérieur,

$$\boxed{\theta_{\mathrm{edc}} = 43\,^\circ\mathrm{C}}$$

> [!PIEGE]
> Le schéma du point initial illustre le fonctionnement juste avant 5 h, pendant la consigne réduite. La courbe à suivre dépend de la consigne intérieure de la période demandée. Le nombre $43\,^\circ\mathrm{C}$ inclut l’arrondi vers le haut demandé dans la question.

### Q4.3

> [!INDICATION]
> Dans le DT3, repérez le volume d’eau de la chaudière et convertissez-le en masse. Utilisez comme écart de température la différence entre le départ visé et le retour donné.

#### Solution

La contenance de $90\,\mathrm{L}$ du DT3 correspond à $90\,\mathrm{kg}$ d’eau. L’eau passe de $23$ à $43\,^\circ\mathrm{C}$.

La conversion du volume précède le bilan de chaleur.

$$V_{\mathrm{eau}} = 0{,}090\,\mathrm{m^3}$$

$$m_{\mathrm{eau}} = \rho_{\mathrm{eau}}\,V_{\mathrm{eau}}$$

$$Q_E = m_{\mathrm{eau}}\,C_{\mathrm{eau}}\,(\theta_{\mathrm{edc}}-\theta_{\mathrm{retour}})$$

$$Q_E = 90 \times 4\,185 \times (43-23)\,\mathrm{J}$$

$$\boxed{Q_E = 7\,533\,000\,\mathrm{J}}$$

La température du retour est celle de l’eau à réchauffer. L’écart de $20\,^\circ\mathrm{C}$ s’applique aux $90\,\mathrm{kg}$ de la contenance de la chaudière dans le modèle étudié.

### Q4.4

> [!INDICATION]
> Reliez la puissance à l’énergie à fournir et à la durée disponible. Quelle unité faut-il utiliser pour obtenir des watts ?

#### Solution

La montée en température doit durer $10\,\mathrm{min}$, soit $600\,\mathrm{s}$.

$$P_c = \frac{Q_E}{\Delta t}$$

$$P_c = \frac{7\,533\,000}{600}\,\mathrm{W}$$

$$\boxed{P_c = 12\,555\,\mathrm{W}}$$

Il faut une puissance de chauffe d’environ **12,6 kW** dans le modèle du sujet.

> [!METHODE]
> En unités SI, un watt vaut un joule par seconde. Le résultat est une puissance moyenne sur la durée de montée en température. L’indication « 13 kW » de la suite du sujet correspond au même ordre de grandeur.

### Q4.5

> [!INDICATION]
> Pour convertir un volume cubique, élevez au cube le facteur de conversion des longueurs. Une fois la masse volumique exprimée en grammes par millimètre cube, utilisez le volume utile par tour.

#### Solution

Un kilogramme vaut $10^3\,\mathrm g$ et un mètre cube vaut $10^9\,\mathrm{mm^3}$.

$$\rho_{\text{granulés}} = \frac{600 \times 10^3}{10^9}\,\mathrm{g\,mm^{-3}}$$

$$\boxed{\rho_{\text{granulés}} = 6{,}0 \times 10^{-4}\,\mathrm{g\,mm^{-3}}}$$

Le volume utile par tour de la vis est de $125\,000\,\mathrm{mm^3}$.

$$m_{\mathrm{tour}} = \rho_{\text{granulés}}\,V_{\mathrm{tour}}$$

$$m_{\mathrm{tour}} = 6{,}0 \times 10^{-4} \times 125\,000\,\mathrm g$$

$$\boxed{m_{\mathrm{tour}} = 75\,\mathrm g}$$

> [!PIEGE]
> Le mètre cube vaut un milliard de millimètres cubes. Le facteur au dénominateur vient des trois dimensions du volume, tandis que le facteur au numérateur vient de la conversion de la masse.

### Q4.6

> [!INDICATION]
> Relevez la vitesse de sortie dans le DT8 et mettez le temps du cycle dans l’unité de temps de cette vitesse.

#### Solution

La vitesse de sortie du motoréducteur est de $3\,\mathrm{tr\,min^{-1}}$ d’après le DT8.

$$n_{\mathrm{tours}} = N_{\mathrm{vis}}\,t_{\mathrm{cycle}}$$

$$n_{\mathrm{tours}} = 3 \times \frac{20}{60}\,\mathrm{tr}$$

$$\boxed{n_{\mathrm{tours}} = 1\,\mathrm{tr}}$$

> [!METHODE]
> La vitesse du DT8 est celle du motoréducteur qui entraîne la vis. On peut également chercher le temps d’un tour en divisant $60\,\mathrm s$ par les trois tours réalisés en une minute.

### Q4.7

> [!INDICATION]
> Utilisez le débit moyen sur toute la durée pour obtenir la masse totale. Ramenez ensuite cette masse au nombre de doses de la Q4.5.

#### Solution

$$m_{\mathrm{total}} = \dot m\,t_{\mathrm{chauffe}}$$

$$m_{\mathrm{total}} = 0{,}7 \times 600\,\mathrm g$$

$$\boxed{m_{\mathrm{total}} = 420\,\mathrm g}$$

Un cycle complet amène $75\,\mathrm g$. Le nombre de cycles équivalents vaut

$$n_{\mathrm{eq}} = \frac{m_{\mathrm{total}}}{m_{\mathrm{cycle}}}$$

$$\boxed{n_{\mathrm{eq}} = 5{,}6}$$

Il faut **six mises en marche** pour atteindre $420\,\mathrm g$ si l’on fait cinq cycles complets et une dernière alimentation de $12\,\mathrm s$. Avec six cycles complets, la masse amenée serait de $450\,\mathrm g$.

Il y a $30$ créneaux de $20\,\mathrm s$ sur dix minutes. Un temps cumulé de mise sous tension de $112\,\mathrm s$ suffit dans le modèle de dosage. Cette durée s’obtient en multipliant le nombre de cycles équivalents par la durée d’un cycle.

### Q4.8

> [!INDICATION]
> À l’abscisse de référence du DT9, projetez l’intersection avec la droite sur l’axe du rapport des masses.

> [!INDICATION]
> Servez-vous de la masse de granulés fixée pour ce régime. Convertissez la masse d’air dans l’unité compatible avec la masse volumique.

#### Solution

À $\lambda_{\mathrm{réf}}=1{,}3$, le DT9 donne **$A/G \approx 7{,}8$** (la droite du DT9 suit $A/G \approx 6\lambda$). Pour $75\,\mathrm g$ de granulés, soit $0{,}075\,\mathrm{kg}$, on obtient

$$m_{\mathrm{air}} = \frac{A}{G}\,m_{\text{granulés}}$$

$$m_{\mathrm{air}} \approx 7{,}8 \times 0{,}075\,\mathrm{kg}$$

$$\boxed{m_{\mathrm{air}} \approx 0{,}585\,\mathrm{kg}}$$

Le volume d’air correspondant est donné par

$$V_{\mathrm{air}} = \frac{m_{\mathrm{air}}}{\rho_{\mathrm{air}}}$$

$$V_{\mathrm{air}} \approx \frac{0{,}585}{1{,}204}\,\mathrm{m^3}$$

$$\boxed{V_{\mathrm{air}} \approx 0{,}486\,\mathrm{m^3}}$$

> [!METHODE]
> Le rapport $A/G$ est sans dimension lorsque les deux masses sont dans la même unité. La Q4.8 fixe une dose de $75\,\mathrm g$ pour son propre point de fonctionnement. Avec la masse volumique de l’air en $\mathrm{kg\,m^{-3}}$, le passage par les kilogrammes donne directement un volume en $\mathrm{m^3}$.

### Q4.9

> [!INDICATION]
> Rapportez le volume d’air à la durée du cycle convertie en heures. Cherchez ensuite le débit maximal dans la fiche de la chaudière.

#### Solution

Le débit horaire s’obtient en rapportant ce volume à un cycle de $20\,\mathrm s$ exprimé en heures.

$$D_{\mathrm{air}} = \frac{V_{\mathrm{air}}}{t_{\mathrm{cycle}}}$$

$$D_{\mathrm{air}} \approx \frac{0{,}486}{20/3\,600}\,\mathrm{m^3\,h^{-1}}$$

$$\boxed{D_{\mathrm{air}} \approx 87\,\mathrm{m^3\,h^{-1}}}$$

Le maximum indiqué par le DT3 est $290\,\mathrm{m^3\,h^{-1}}$. **Le moto-ventilateur peut fournir le débit demandé.**

> [!METHODE]
> Un débit par heure peut aussi être calculé en comptant les cycles dans une heure. Comme il y a $180$ cycles de $20\,\mathrm s$ par heure, on multiplie le volume par cycle par $180$.

### Q4.10

> [!INDICATION]
> Lisez les abscisses des deux bords de la bande « Zone idéale ».

#### Solution

La bande grisée « Zone idéale » du DT9 est comprise entre les deux abscisses suivantes.

$$\boxed{\lambda_{\mathrm{mini}} = 1{,}2}$$

$$\boxed{\lambda_{\mathrm{maxi}} = 1{,}4}$$

### Q4.11

> [!INDICATION]
> Reliez le signe de l’écart de $\lambda$ au caractère riche ou pauvre du mélange.

> [!INDICATION]
> Observez comment la vitesse varie avec $C_v$. Associez chaque test de seuil à la branche qui corrige l’écart d’air.

#### Solution

Le premier losange du DR2 teste **$\lambda>\lambda_{\mathrm{maxi}}$**. Sur la branche « Oui », on soustrait $10$ à $C_v$, ce qui réduit l’extraction et l’arrivée d’air frais. Sur la branche « Non », on passe au second test.

Le second losange teste **$\lambda<\lambda_{\mathrm{mini}}$**. Sur la branche « Oui », on ajoute $10$ à $C_v$ pour accroître l’apport d’air. Sur la branche « Non », on garde la consigne. Pour les deux losanges, la branche « Oui » part vers la droite et la branche « Non » descend. Après une pause de $10\,\mathrm s$, la mesure reprend tant que la chaudière est en marche.

L’algorigramme complété correspond au pseudocode suivant.

```text
Cv ← 512
Attendre 10 s
Tant que la chaudière est en marche
    Lire lambda
    Si lambda > 1,4
        Cv ← Cv − 10
    Sinon si lambda < 1,2
        Cv ← Cv + 10
    Fin si
    Attendre 10 s
Fin tant que
```

> [!METHODE]
> Dans la zone idéale, les deux tests sont faux, y compris aux deux limites retenues. L’intervalle permet de garder la vitesse courante quand le mélange est acceptable. Le délai laisse agir la correction avant la mesure suivante.

## Partie spécifique — Systèmes d’information et numérique

Les documents techniques DTS1 à DTS8 et les documents réponses DRS1 à DRS6 accompagnent les parties A à E.

## Partie A — Peut-on obtenir 6 mesures de consommation différentes par jour pour un débit moyen de 0,7 g·s⁻¹ ?

**Rappel de cours.** La chaîne d’acquisition transforme une grandeur mécanique en tension, conditionne la tension, puis la convertit en un code. Le quantum est le pas de tension associé à un changement d’unité du code. En passant des volts aux kilogrammes, on peut comparer la résolution du pesage à la variation de masse entre deux relevés.

### QA.1

> [!INDICATION]
> Suivez la transformation de la charge mécanique en déformation, puis l’effet de cette déformation sur les résistances des jauges.

#### Solution

La charge déforme élastiquement le barreau et les jauges collées sur celui-ci. La résistance d’une jauge augmente en traction et diminue en compression. Les quatre jauges, montées en pont de Wheatstone alimenté, convertissent ces variations de résistance en une **tension différentielle proportionnelle à la charge** dans la plage de mesure.

> [!METHODE]
> Un pont de Wheatstone compare deux tensions produites à partir de résistances alimentées. Au repos, le pont est équilibré dans le modèle idéal. Quand le barreau se déforme, l’augmentation de résistance de certaines jauges et la diminution de celle des autres créent une tension de déséquilibre.

### QA.2

> [!INDICATION]
> Décomposez la charge sous le pied étudié entre la contribution de la structure et celle des granulés. Combien de pieds portent chacune de ces deux masses dans le cas défavorable ?

#### Solution

Un capteur placé sous l’un des deux pieds les plus chargés supporte la moitié de la masse des granulés et le quart de la masse propre de l’ensemble silo et structure.

$$C_{\mathrm{capteur}} = \frac{m_{\text{granulés}}}{2} + \frac{m_{\mathrm{silo}}}{4}$$

$$C_{\mathrm{capteur}} = \frac{3\,000}{2} + \frac{240}{4}\,\mathrm{kg}$$

$$\boxed{C_{\mathrm{capteur}} = 1\,560\,\mathrm{kg}}$$

> [!PIEGE]
> La masse propre contribue par $60\,\mathrm{kg}$ à chacun des quatre pieds. Les granulés contribuent par $1\,500\,\mathrm{kg}$ à chacun des deux pieds du cas défavorable. Le dimensionnement suit le pied le plus chargé.

### QA.3

> [!INDICATION]
> Comparez les capacités unitaires proposées à la charge déduite pour le pied le plus sollicité.

#### Solution

Parmi les capacités disponibles, **seule la capacité nominale de $2\,000\,\mathrm{kg}$ par capteur** couvre la charge maximale calculée sur un pied. On équipe chacun des quatre pieds d’un capteur de cette capacité pour pouvoir sommer toutes les charges et tenir compte des répartitions inégales.

### QA.4

> [!INDICATION]
> Parcourez le DRS1 du silo jusqu’au traitement. À quel endroit a-t-on un signal mécanique, où le signal est-il amplifié, et à partir de quand est-il codé ?

#### Solution

| Emplacement sur le DRS1 | Libellé à inscrire |
|---|---|
| Flèche de charge sur le silo | **Poids de l’ensemble** |
| Sorties des capteurs, aux entrées des amplificateurs | **Tension analogique** |
| Sorties $U_{01}$ à $U_{04}$ des amplificateurs, aux entrées des CAN | **Tension analogique amplifiée** |
| Sorties $N_1$ à $N_4$ des CAN, aux entrées du traitement | **Information numérique** |

### QA.5

> [!INDICATION]
> Choisissez la courbe selon la tension d’alimentation. Lisez la tension différentielle à l’abscisse de la capacité nominale.

#### Solution

Sur la droite en trait plein du DTS3, associée à $U_{\mathrm{alim}}=10\,\mathrm V$, l’abscisse $2\,000\,\mathrm{kg}$ donne

$$\boxed{(V_{\mathrm{IN+}}-V_{\mathrm{IN-}})_{\mathrm{nominal}} = 20\,\mathrm{mV}}$$

### QA.6

> [!INDICATION]
> Comparez l’amplitude délivrée à pleine charge à la plage du CAN. Dans la relation de gain, exprimez les deux tensions dans la même unité.

#### Solution

La tension issue du capteur utilise une faible fraction de la plage $0$ à $5\,\mathrm V$ du CAN. L’amplification exploite cette plage jusqu’à la pleine échelle à la charge nominale.

$$G = \frac{U_{0,\mathrm{nominal}}}{(V_{\mathrm{IN+}}-V_{\mathrm{IN-}})_{\mathrm{nominal}}}$$

$$G = \frac{5}{0{,}020}$$

$$\boxed{G = 250}$$

Avec la sortie du capteur directement reliée au CAN, $20\,\mathrm{mV}$ à pleine charge correspondraient à environ quatre pas de conversion. Le gain calculé fait correspondre toute la plage de pesage à la plage d’entrée du CAN et rend accessibles beaucoup plus de codes.

### QA.7

> [!INDICATION]
> Repérez dans le DTS4 le code qui correspond à la pleine échelle. Quel écart de tension représente alors une seule unité sur l’axe des codes ?

#### Solution

Le DTS4 associe la pleine échelle à la valeur numérique maximale $2^n-1$. Le pas de tension pour un changement de code d’une unité vaut

$$q = \frac{U_{\mathrm{PE}}}{2^n-1}$$

$$q = \frac{5}{2^{10}-1}\,\mathrm V$$

$$\boxed{q \approx 4{,}89\,\mathrm{mV}}$$

> [!PIEGE]
> Le modèle du DTS4 compte $1\,024$ valeurs de code, de $0$ à $1\,023$, et donc $1\,023$ écarts entre les deux extrémités. On utilise le nombre d’écarts pour obtenir ce quantum.

### QA.8

> [!INDICATION]
> Transformez un pas de tension en pas de masse avec le coefficient imposé. Cumulez ensuite les pas des quatre voies suivant le modèle du sujet.

#### Solution

Avec la conversion de l’énoncé de $400\,\mathrm{kg\,V^{-1}}$, un quantum correspond pour un capteur à

$$m_{\mathrm{mini}} = 400\,q$$

$$\boxed{m_{\mathrm{mini}} \approx 1{,}955\,\mathrm{kg}}$$

Pour les quatre voies, en additionnant les quatre pas de masse comme dans l’estimation du sujet,

$$m_{\mathrm{4mini}} = 4\,m_{\mathrm{mini}}$$

$$\boxed{m_{\mathrm{4mini}} \approx 7{,}82\,\mathrm{kg}}$$

On obtient l’ordre de grandeur annoncé à la page suivante en ajoutant l’erreur de mesure des capteurs.

$$m_{\text{4mini,corrigée}} \approx (7{,}82+1{,}36)\,\mathrm{kg}$$

Cette addition cumule les contributions des voies dans l’estimation de l’énoncé.

### QA.9

> [!INDICATION]
> Utilisez la masse minimale incluant l’erreur des capteurs, puis exprimez la masse et le débit dans des unités compatibles.

#### Solution

On utilise ici la masse minimale corrigée de l’erreur des capteurs, soit $9{,}18\,\mathrm{kg}$. À $0{,}7\,\mathrm{g\,s^{-1}}$,

$$t = \frac{m_{\mathrm{4mini}}}{\dot m}$$

$$t = \frac{9\,180}{0{,}7 \times 3\,600}\,\mathrm h$$

$$\boxed{t \approx 3{,}64\,\mathrm h}$$

Cela correspond à environ **3 h 39 min**.

> [!PIEGE]
> La masse à considérer ici est la masse minimale de $9{,}18\,\mathrm{kg}$ donnée après intégration de l’erreur. Pour diviser par un débit en grammes par seconde, on l’exprime d’abord en grammes.

### QA.10

> [!INDICATION]
> Comparez le temps nécessaire à une variation détectable à l’intervalle visé entre deux mesures.

> [!INDICATION]
> Pour la précision, comparez les contributions de la quantification et des capteurs. Vérifiez aussi comment l’amplificateur occupe la plage du CAN.

#### Solution

Six mesures par jour correspondent à un intervalle de $24/6$, soit **4 h**. La masse consommée pendant cet intervalle vaut $0{,}7 \times 4 \times 3\,600\,\mathrm g$, soit **10,08 kg**, au-dessus du seuil de $9{,}18\,\mathrm{kg}$. **Les six relevés peuvent donc être distincts au débit moyen étudié.**

La résolution des CAN représente environ $7{,}82\,\mathrm{kg}$ dans l’estimation du seuil, contre $1{,}36\,\mathrm{kg}$ pour l’erreur des capteurs. Il faut modifier en priorité **les CAN**, en augmentant le nombre de bits pour réduire le quantum. Le gain actuel utilise déjà la pleine échelle à la charge nominale.

La marge à quatre heures est de $0{,}90\,\mathrm{kg}$ dans le cas étudié. Elle dépend du débit moyen sur l’intervalle. Si la pleine échelle est conservée, augmenter le nombre de bits rapproche les niveaux de code et réduit l’incertitude liée à la conversion.

## Partie B — Comment vérifier la bonne réception de la valeur de la masse de granulés par le serveur ? (choix 1)

**Rappel de cours.** La tare est la masse de l’ensemble vide. Pour alimenter le serveur, le client HTTP place le paramètre de la requête GET dans l’adresse demandée. La table ASCII permet de traduire les octets de cette requête en caractères lisibles.

### QB.1

> [!INDICATION]
> À la fin de la boucle, quelle est l’unité de « somme » ? Convertissez ce total avant de retirer la masse du silo vide.

#### Solution

À la ligne 17, convertir la somme des quatre codes en kilogrammes, puis soustraire la tare.

```text
masseGranulesFloat ← somme × NversM − tare
```

> [!METHODE]
> Le coefficient `NversM` est en kilogrammes par unité de code. Le produit avec `somme` donne la masse totale en kilogrammes. La tare est exprimée dans la même unité que cette masse.

### QB.2

> [!INDICATION]
> Exécutez la boucle d’addition avec les quatre valeurs fournies, puis les deux lignes de calcul qui la suivent.

#### Solution

$$\mathrm{somme} = 307+276+317+245$$

$$\mathrm{somme} = 1\,145$$

$$\mathrm{masseGranulesFloat} = 1\,145 \times 1{,}955 - 240$$

La masse nette calculée est de $1\,998{,}475\,\mathrm{kg}$. La fonction `INT` en prend la partie entière.

$$\boxed{\mathrm{masseGranulesInt} = 1\,998}$$

La valeur transmise représente **1 998 kg**.

> [!PIEGE]
> La variable `masseGranulesFloat` conserve la partie fractionnaire. `masseGranulesInt` contient seulement les chiffres de la partie entière en application de la ligne 18 du DRS2.

### QB.3

> [!INDICATION]
> Extrayez les quatre octets encadrés dans l’ordre de lecture de la capture, y compris à la ligne suivante. Cherchez un caractère ASCII pour chacun.

#### Solution

Dans la trame 310 du DTS7, les quatre octets encadrés après `masse=` sont `31 39 39 38` en hexadécimal. En ASCII, ils codent respectivement `1`, `9`, `9` et `8`. Le paramètre transmis est donc **`masse=1998`**, soit **1 998 kg**.

> [!METHODE]
> La valeur du paramètre GET est une chaîne. Le premier octet se trouve à la fin de la ligne `0010` et les trois suivants au début de la ligne `0020`. On conserve cet ordre pour reconstituer la valeur décimale écrite dans la requête.

### QB.4

> [!INDICATION]
> Identifiez le sens de la trame 312 par les deux adresses IP et interprétez le code d’état HTTP.

#### Solution

Le serveur `192.168.0.23` répond au client Arduino `192.168.0.28` par **`HTTP/1.1 200 OK`** (trame 312). Ce statut confirme la bonne réception et le traitement HTTP de la requête. La valeur du paramètre relevée à la question B.3 correspond à la masse calculée en B.2.

## Partie C — Comment gérer la transmission d’information au sein de la chaudière ? (choix 2)

**Rappel de cours.** Une trame regroupe les adresses, des champs de contrôle et éventuellement des données utiles. En liaison série, le débit en bits par seconde s’applique à tous les bits émis. Le format de chaque caractère doit donc être pris en compte après avoir dénombré les octets de la trame.

### QC1

> [!INDICATION]
> Identifiez le nœud qui initie l’échange et celui qui lui répond. Placez chaque adresse dans le champ source ou destination de la trame correspondante.

> [!INDICATION]
> Complétez l’octet de température extérieure en hexadécimal. Laissez la consigne de départ en attente de la lecture du chronogramme.

#### Solution

La requête va de la carte de gestion chaudière (`0B`) vers la carte de gestion chauffage (`02`). Les adresses sont permutées dans la réponse. La température extérieure $7\,^\circ\mathrm{C}$ est codée `07`. Les octets à reporter dans l’ordre du DRS3 sont les suivants.

| Trame | Octets en hexadécimal |
|---|---|
| Requête (1) | `0B 02 05 00 01 AA 77 00 AA` |
| Réponse (2) | `02 0B 05 01 05 AA ?? 39 07 64 A2 00 AA` |

L’octet marqué `??` est la consigne d’eau de départ, à renseigner en C.2.

> [!METHODE]
> Repérez les champs qui changent de sens entre requête et réponse. Les adresses suivent le rôle de chaque émetteur. Les valeurs de contrôle données, y compris les CRC, se reportent dans leurs champs respectifs.

### QC.2

> [!INDICATION]
> Délimitez les huit données utiles sur le chronogramme en repérant le start et le stop.

> [!INDICATION]
> Pour écrire la valeur binaire usuelle, classez les données par poids. Regroupez ensuite les bits quatre par quatre pour passer en hexadécimal.

#### Solution

Après avoir écarté le bit de start et celui de stop, on lit les bits $D_0$ à $D_7$ dans l’ordre d’émission **`0 1 0 1 0 1 0 0`**. Du poids fort vers le poids faible, la valeur binaire est **`0010 1010`**, soit **`2A`** en hexadécimal.

$$\theta_{\mathrm{edc}} = (32+8+2)\,^\circ\mathrm{C}$$

$$\boxed{\theta_{\mathrm{edc}} = 42\,^\circ\mathrm{C}}$$

La trame de réponse (2) complétée est **`02 0B 05 01 05 AA 2A 39 07 64 A2 00 AA`**.

> [!METHODE]
> Pour la conversion, le groupe de quatre bits de gauche `0010` code le chiffre hexadécimal `2`. Le groupe de droite `1010` code `A`. La lecture du chronogramme demande d’abord de remettre les huit bits utiles dans l’ordre du poids fort au poids faible.

### QC3

> [!INDICATION]
> Comptez les bits d’encadrement ajoutés aux données de chaque octet. Pensez à la suite de la réponse qui apparaît sur une deuxième ligne dans le DRS3.

> [!INDICATION]
> Rapportez le total de bits effectivement transmis au débit en bits par seconde.

#### Solution

Un caractère occupe **10 bits transmis** avec le start, les huit bits utiles et le stop. En comptant tous les octets du DRS3, on obtient le tableau suivant.

| Trame | Octets | Bits transmis |
|---|---:|---:|
| Requête (1) | 9 | 90 |
| Réponse (2) | 13 | 130 |
| Fin de transmission (3) | 11 | 110 |
| **Total** | **33** | **330** |

Sans temps d’attente supplémentaire entre les trames, le temps de transmission vaut

$$t_{\mathrm{transmission}} = \frac{N_{\mathrm{bits}}}{d_{\mathrm{binaire}}}$$

$$t_{\mathrm{transmission}} = \frac{330}{2\,400}\,\mathrm s$$

$$\boxed{t_{\mathrm{transmission}} = 137{,}5\,\mathrm{ms}}$$

> [!PIEGE]
> Les champs d’adresse, de contrôle, d’acquittement et de relâchement figurent dans le comptage des octets. Le champ « nombre d’octets données » indique la quantité de données utiles et sert à identifier leur nombre dans la réponse.

### QC4

> [!INDICATION]
> Repérez les données utiles de la réponse dans le DRS3. Comparez le temps de leur échange au rythme auquel ces informations thermiques doivent être actualisées.

#### Solution

La réponse transporte **cinq octets de données utiles** pour le statut de chauffage, le départ chauffage, la consigne d’eau chaude sanitaire, la température extérieure et la performance de la chaudière. Un échange occupe environ **0,14 s** pour ces quelques paramètres de régulation thermique. **Le débit de l’eBUS convient à ces échanges périodiques**, dont les données sont peu volumineuses et évoluent lentement.

> [!METHODE]
> Pour juger la pertinence d’un débit, reliez la durée d’un échange de bout en bout au nombre de paramètres qu’il permet d’actualiser. Les températures d’un circuit de chauffage évoluent sur des durées bien plus longues qu’un échange de l’ordre du dixième de seconde.

## Partie D — Comment suivre la consommation énergétique du chauffage de l’habitation ?

**Rappel de cours.** Le diagramme de séquence donne l’ordre des messages le long des lignes de vie. Pour l’analyse d’une capture, la trame Ethernet contient l’en-tête du paquet IP. On repère les adresses MAC au niveau Ethernet et les adresses IP dans l’en-tête du paquet encapsulé.

### QD.1

> [!INDICATION]
> Lisez les flèches de haut en bas en identifiant le client, le serveur HTTP et la base de données. Qui répond à chacune des demandes ?

#### Solution

Les flèches du DRS4 se numérotent de haut en bas **2, 3, 1, 4**.

| Numéro | Émetteur → destinataire | Action |
|---|---|---|
| 2 | Client → serveur HTTP | Demande de la masse restante |
| 3 | Serveur HTTP → base de données | Interrogation de la base |
| 1 | Base de données → serveur HTTP | Retour des données |
| 4 | Serveur HTTP → client | Envoi de la page HTML |

> [!METHODE]
> Le serveur HTTP reçoit une demande du client et devient à son tour demandeur auprès de la base. La base lui renvoie les données nécessaires à la construction de la page HTML.

### QD.2

> [!INDICATION]
> Repérez dans le DTS6 les champs MAC et le début de l’en-tête IP. Adaptez les positions au fait que le préambule et le SFD manquent dans la capture.

> [!INDICATION]
> Associez l’adresse source lue dans l’en-tête IP à l’un des appareils du DTS5 après avoir converti ses quatre octets en décimal.

#### Solution

Le préambule et le SFD étant absents, les six premiers octets sont l’adresse MAC de destination et les six suivants donnent la **MAC source `78:24:AF:82:EB:9A`**. Après les deux octets `08 00` d’EtherType, l’en-tête IPv4 débute à l’offset `0E`. L’IP source occupe les quatre octets à partir de l’offset `1A`.

| Représentation | Adresse IP source |
|---|---|
| Hexadécimal | **`C0 A8 00 1F`** |
| Décimal pointé | **`192.168.0.31`** |

Le DTS5 associe cette adresse au **PC 1**.

Le début de la trame capturée se compte depuis l’offset zéro. Les deux MAC occupent douze octets au total, suivis des deux octets indiquant IPv4. L’adresse IP source commence douze octets après le début de l’en-tête IPv4. Convertis séparément, `C0`, `A8`, `00` et `1F` donnent respectivement $192$, $168$, $0$ et $31$. L’adresse IP voisine `C0 A8 00 17` correspond au serveur `192.168.0.23`, destinataire de la requête.

### QD.3

> [!INDICATION]
> Le premier cadre convertit des kilogrammes en kilowattheures. Pour le second, choisissez le sens de la soustraction qui rend l’écart positif lorsque la consommation dépasse la référence.

#### Solution

Le premier cadre multiplie la masse mensuelle $C_n$ par le pouvoir calorifique inférieur de $4{,}6\,\mathrm{kWh\,kg^{-1}}$.

$$\boxed{E_n = C_n\,PCi}$$

Le deuxième cadre calcule l’écart signé entre la consommation réelle et la consommation de référence.

$$\boxed{\Delta E_n = E_n-E_{\mathrm{ref},n}}$$

> [!METHODE]
> Dans le DRS5, le PCi convertit la masse mensuelle en énergie libérée par la combustion. Le signe de l’écart indique de quel côté de la référence on se trouve et commande la couleur.

### QD.4

> [!INDICATION]
> Pour chaque mois, appliquez séparément le test de stock bas et celui de la couleur de l’écart. Les masses restantes et les écarts d’énergie interviennent à des étapes différentes.

#### Solution

Le rechargement est signalé si $G$ est strictement inférieur à $0{,}15 \times 3\,000\,\mathrm{kg}$, soit **450 kg**. L’écart est affiché en rouge s’il est strictement positif et en vert dans les autres cas.

| Mois | Mai | Décembre | Mars |
|---|---:|---:|---:|
| $G$ (kg) | 430 | 2 707 | 904 |
| Alerte de rechargement (O/N) | **O** | **N** | **N** |
| $E_n$ (kWh) | 197 | 2 487 | 863 |
| $E_{\mathrm{ref},n}$ (kWh) | 658 | 1 897 | 1 068 |
| $\Delta E_n$ (kWh) | **−461** | **+590** | **−205** |
| Couleur de $\Delta E_n$ | **Vert** | **Rouge** | **Vert** |

> [!PIEGE]
> L’alerte porte sur la masse restante et la couleur mensuelle porte sur l’écart d’énergie. À exactement $450\,\mathrm{kg}$, le test d’alerte est faux. Un écart nul suit la branche verte.

## Partie E — Conclusion

**Rappel de cours.** La taille minimale des champs stockés est le produit du nombre de relevés par la taille d’un relevé. Le nombre de relevés s’obtient ici à partir des jours de fonctionnement effectif.

### QE.1

> [!INDICATION]
> Calculez la taille d’une ligne de données et le nombre de lignes créées pendant une journée de fonctionnement. Étendez le comptage aux dix années.

#### Solution

Un relevé occupe $4+2+20$ octets, soit $26$ octets. Il y a $24/4$ relevés par jour de fonctionnement, soit $6$.

$$N_{\mathrm{relevés}} = 6 \times 245 \times 10$$

$$N_{\mathrm{relevés}} = 14\,700$$

$$M_{\mathrm{min}} = 14\,700 \times 26\,\text{octets}$$

$$\boxed{M_{\mathrm{min}} = 382\,200\,\text{octets}}$$

Cela représente **382,2 ko** avec $1\,\mathrm{ko}$ valant $1\,000$ octets, ou environ **373,24 Kio** avec $1\,\mathrm{Kio}$ valant $1\,024$ octets.

> [!METHODE]
> Le comptage se fait sur les $2\,450$ jours de fonctionnement répartis sur dix années. Les $26$ octets décrivent la taille d’un enregistrement dans le modèle du sujet, ce qui donne le volume minimal des champs demandés.

### QE.2

> [!INDICATION]
> Pour conclure, mobilisez les résultats sur l’intervalle de mesure, les informations consultables et le volume à archiver.

#### Solution

**Le suivi de consommation est viable au débit moyen étudié.** Les quatre capteurs et leur chaîne d’acquisition permettent de distinguer les changements de masse sur quatre heures. Le serveur conserve la masse restante horodatée, affiche les consommations des douze mois précédents, compare chaque mois à sa référence et signale un stock bas. Dix années de relevés occupent au minimum $382\,200$ octets pour les champs stockés.

## Bilan

- **Comparer les émissions.** Identifiez le dénominateur de chaque part et gardez le total initial comme base tant que le scénario de remplacement est en cours de calcul. La comparaison des facteurs par MWh utile et le calcul des parts de PM10 reposent sur des données différentes.
- **Dimensionner la chaudière et son stockage.** Gardez la même énergie utile lors d’un changement de combustible. Appliquez le rendement, le PCi et la masse volumique avec des unités cohérentes. Pour l’eau et l’air, distinguez énergie, puissance et débit. Lorsqu’un capteur pilote une action correctrice, vérifiez le sens de la correction dans les deux cas.
- **Évaluer la chaîne de mesure.** Le pas de tension du CAN devient un pas de masse. On peut alors comparer la masse consommée en quatre heures au seuil de détection et identifier le composant qui limite la précision.
- **Lire les trames et suivre les relevés.** Repérez le sens de l’échange, le codage et les champs utiles. Pour l’affichage, appliquez le seuil de stock et le signe de l’écart énergétique. Pour l’archivage, multipliez le volume d’une ligne par le nombre de relevés sur les jours d’activité.
