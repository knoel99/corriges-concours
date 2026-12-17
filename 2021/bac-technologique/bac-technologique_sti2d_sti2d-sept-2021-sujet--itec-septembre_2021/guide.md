# Bac technologique STI2D — Innovation technologique et éco-conception (ITEC), septembre 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/e76d112f016a5f551632c50aedc727ebc3738993#diff-440ade9505c2160cd7acdac3be676500b0137807e432f2da2ca8ee729b3f25bd) |

## Présentation du sujet

L’épreuve d’ingénierie, innovation et développement durable dure quatre heures. Les deux parties se traitent sur des copies séparées. La durée indicative est de 2 h 30 pour la partie commune (12 points) et de 1 h 30 pour la partie ITEC (8 points). Dans cette dernière, choisissez A ou B, puis traitez C et D. Les deux options figurent dans ce corrigé.

Les trois premiers volets communs passent des données environnementales à la consommation d’un logement. Le dernier relie la consigne de température au chauffage de l’eau, au dosage des granulés puis au débit d’air. En ITEC, l’option A mobilise la statique et la résistance des matériaux, l’option B la transmission par chaîne et les débits. La partie C demande une construction à l’échelle et la partie D met en relation les résultats avec les besoins de l’installation.

Les pondérations (Q1.3, Q2.2 et Q2.3) et les bilans d’énergie (Q3.2, Q3.3) sont des calculs courts une fois les unités posées. Réservez du temps pour le DR1, les deux conditions du DR2 et le tracé du convoyeur sur le DRS2. Essayez chaque question avant d’ouvrir son indication.

## Partie commune · Partie 1 — Le chauffage au bois permet-il de réduire les émissions de gaz à effet de serre ?

Le facteur d’émission rapporte une masse de gaz à effet de serre, exprimée en équivalent CO₂, à l’énergie thermique utile. L’analyse de cycle de vie prend en compte les étapes indiquées dans le DT1, dont la préparation et le transport du combustible. Dans le calcul de Q1.3, le facteur propre à chaque énergie est pondéré par sa part dans le tableau de l’énoncé.

### Q1.1

> [!INDICATION]
> Comparez les longueurs des barres du DT1 pour un même MWh utile. Lisez ensuite la valeur inscrite au bout de la barre retenue.

#### Solution

Le DT1 donne pour le **fioul** le facteur d’émission le plus élevé, soit **466 kg éq. CO₂ par MWh utile**.

### Q1.2

> [!INDICATION]
> Repérez la plus grande valeur du tableau de répartition des énergies utilisées par les foyers.

#### Solution

L’**électricité** est la source d’énergie la plus utilisée pour le chauffage des foyers français, avec **35,1 %** d’après le DT1.

### Q1.3

> [!INDICATION]
> Reprenez le calcul donné en exemple pour le gaz. Les facteurs viennent du graphique et les parts du tableau.

> [!INDICATION]
> Écrivez chaque pourcentage comme une fraction de 1 avant de multiplier. Comparez ensuite les contributions obtenues.

#### Solution

La contribution $c_i$ de chaque énergie est le produit de sa part $p_i$, exprimée en fraction, par son facteur d’émission $e_i$.

$$c_i=p_i e_i$$

| Énergie | Gaz | Électricité | Fioul | Bois (moyenne) |
| --- | ---: | ---: | ---: | ---: |
| Part des foyers | 28,6 % | 35,1 % | 15,4 % | 17,3 % |
| Facteur en kg éq. CO₂ par MWh utile | 222 | 180 | 466 | 37 |
| Contribution en kg éq. CO₂ par MWh utile selon la pondération demandée | 63,5 | 63,2 | 71,8 | 6,4 |

Le **fioul** a la plus forte contribution des quatre énergies comparées, avec **71,8 kg éq. CO₂ par MWh utile** selon cette pondération.

> [!METHODE]
> Une pondération compare des contributions dans une même base. Le résultat demandé utilise les parts du tableau du DT1. Pour un inventaire réel des émissions à partir de facteurs par MWh, il faudrait connaître la chaleur utile livrée par chaque énergie.

### Q1.4

> [!INDICATION]
> Comparez les facteurs d’émission pour une même quantité de chaleur livrée au logement. Utilisez la valeur moyenne du DT1 pour le bois.

#### Solution

Il faut remplacer le fioul par un **chauffage au bois**. Pour la même chaleur utile, le facteur moyen du bois vaut 37 kg éq. CO₂ par MWh, contre 466 pour le fioul d’après le DT1.

## Partie commune · Partie 2 — Quel est l’impact du chauffage au bois sur les émissions de particules fines ?

Pour calculer la part d’une sous-catégorie dans un total, multipliez sa part dans la catégorie par la part de la catégorie dans le total. Quand on remplace les appareils, il faut préciser le total employé comme dénominateur, car les émissions totales varient elles aussi.

### Q2.1

> [!INDICATION]
> Suivez le lien entre la taille des particules, la possibilité de les inhaler et les effets sanitaires rapportés par le DT1.

#### Solution

Le diamètre des PM10 est inférieur à $10\,\mathrm{\mu m}$. Leur petite taille leur permet de pénétrer dans les voies respiratoires. Certaines contiennent des métaux lourds et des hydrocarbures cancérigènes. L’exposition augmente notamment les risques de cancer du poumon, d’accident cardiaque et d’accident vasculaire cérébral.

### Q2.2

> [!INDICATION]
> Partez du total représenté par le disque. Repérez d’abord la part du résidentiel, puis la part du bois à l’intérieur de ce secteur.

#### Solution

En Île-de-France en 2010, le résidentiel représente 29 % des émissions totales de PM10 et le bois cause 80 % des émissions résidentielles.

$$p_{\mathrm{bois}}=p_{\text{résidentiel}}\,p_{\mathrm{bois}\mid\text{résidentiel}}$$

$$p_{\mathrm{bois}}=0{,}29\times0{,}80$$

$$\boxed{p_{\mathrm{bois}}=23{,}2\,\%}$$

La combustion de bois par les ménages représente **23,2 % du total**, une part légèrement inférieure aux **25 % du trafic routier**.

> [!PIEGE]
> Le pourcentage interne à un secteur est calculé avec les émissions de ce seul secteur au dénominateur. Il faut le multiplier par le poids du secteur avant de le comparer à une part du total régional.

### Q2.3

> [!INDICATION]
> Utilisez la part des foyers ouverts dans les émissions du bois. Appliquez-la à la fraction de l’ensemble des PM10 obtenue à la question précédente.

#### Solution

Les foyers ouverts causent la moitié des émissions dues au chauffage au bois.

$$p_{\mathrm{ouvert}}=p_{\mathrm{bois}}\times0{,}50$$

$$\boxed{p_{\mathrm{ouvert}}=11{,}6\,\%}$$

### Q2.4

> [!INDICATION]
> Prenez le total initial comme base 100. Isolez les émissions des foyers ouverts et appliquez-leur le rapport des émissions des deux appareils.

> [!INDICATION]
> Remplacez la contribution des foyers ouverts dans le total. Pour une part dans le nouveau total, utilisez comme dénominateur les émissions après remplacement.

#### Solution

À chauffage comparable, les inserts à granulés émettent un huitième des particules des foyers ouverts. En prenant le total initial comme base, les nouveaux inserts émettraient donc **1,45 %** de cette base au lieu de **11,6 %**.

$$p_{\mathrm{inserts/base}}=\frac{p_{\mathrm{ouvert}}}{8}$$

$$p_{\mathrm{inserts/base}}=\frac{11{,}6\,\%}{8}$$

$$\boxed{\frac{T-T_{\mathrm{nouveau}}}{T}=10{,}15\,\%}$$

Ici, $T$ désigne le total initial. À autres émissions constantes, on passe de 100 à 89,85 sur cette base. Le total baisse donc d’environ **10,2 %**. Dans le nouveau total, les inserts de remplacement représentent environ **1,6 %** (1,45 rapporté à 89,85). L’ensemble du chauffage au bois représente alors environ **14,5 %** (13,05 rapporté à 89,85).

Sur une base de 100 unités de PM10, les foyers ouverts en produisaient 11,6. Après remplacement, les autres appareils à bois en produisent toujours 11,6 et les nouveaux inserts en produisent 1,45. Leur somme donne les 13,05 unités de PM10 attribuées au chauffage au bois après remplacement.

> [!METHODE]
> Sur une base 100 initiale, retranchez la contribution des appareils supprimés et ajoutez celle des appareils de remplacement. Rapportez ensuite chaque contribution restante au total recalculé si vous cherchez une nouvelle répartition.

## Partie commune · Partie 3 — Comment évaluer la consommation annuelle en granulés ?

Le PCI indique l’énergie libérée par unité de combustible. Le rendement vaut $\eta=E_{\mathrm{utile}}/E_{\mathrm{combustible}}$. Une fois la masse de combustible obtenue, sa masse volumique apparente permet de calculer le volume de stockage en tenant compte des vides entre les granulés.

### Q3.1

> [!INDICATION]
> Au DT2, associez chaque valeur de PCI à l’unité de combustible inscrite dans la même ligne.

#### Solution

D’après le DT2, le PCI vaut **9,97 kWh par litre** de fioul domestique et **4 600 kWh par tonne** de granulés de bois, soit **4,6 kWh par kilogramme**.

### Q3.2

> [!INDICATION]
> Le PCI et le volume donnent l’énergie que le fioul libère. Repérez ensuite la fraction de cette énergie que l’ancienne chaudière fournit à l’habitation.

#### Solution

L’ancienne chaudière fournit à l’habitation la fraction $\eta_{\mathrm{f}}$ de l’énergie libérée par le volume annuel $V_{\mathrm{f}}$ de fioul.

$$E_T=\eta_{\mathrm{f}}V_{\mathrm{f}}\,\mathrm{PCI}_{\mathrm{f}}$$

$$E_T=0{,}75\times1\,380\times9{,}97\ \mathrm{kWh}$$

$$\boxed{E_T\simeq1{,}03\times10^4\ \mathrm{kWh}}$$

> [!METHODE]
> Conservez les chiffres du résultat intermédiaire jusqu’au calcul final. Le tableau donne l’énergie libérée par la combustion. La chaleur utile au niveau du logement se calcule en multipliant par le rendement.

### Q3.3

> [!INDICATION]
> Choisissez la ligne du DT3 correspondant à la charge partielle. Écrivez le bilan qui lie le besoin de chaleur utile à la masse de granulés, puis isolez cette masse.

#### Solution

Le DT3 indique un rendement à charge partielle de **91 %**. Pour restituer la même énergie thermique, la masse de granulés doit vérifier $E_T=\eta_{\mathrm{g}}m_{\mathrm{g}}\,\mathrm{PCI}_{\mathrm{g}}$.

$$m_{\mathrm{g}}=\frac{E_T}{\eta_{\mathrm{g}}\,\mathrm{PCI}_{\mathrm{g}}}$$

$$m_{\mathrm{g}}=\frac{10\,318{,}95}{0{,}91\times4{,}6}\ \mathrm{kg}$$

$$\boxed{m_{\mathrm{g}}\simeq2{,}47\times10^3\ \mathrm{kg}}$$

Une tonne de granulés libère 4 600 kWh d’après le DT2. Avec le rendement à charge partielle, chaque kilogramme permet de restituer environ 4,19 kWh à l’habitation. C’est cette énergie utile par kilogramme qui permet de retrouver la masse de la saison à partir de la demande thermique.

### Q3.4

> [!INDICATION]
> La masse volumique est la masse par unité de volume. Utilisez celle du DT4, puis comparez le volume calculé aux capacités du silo du DT5.

#### Solution

La masse volumique donnée par le DT4 vaut $600\,\mathrm{kg\,m^{-3}}$.

$$V_{\mathrm{g}}=\frac{m_{\mathrm{g}}}{\rho_{\mathrm{g}}}$$

$$V_{\mathrm{g}}\simeq\frac{2\,465}{600}\ \mathrm{m^3}$$

$$\boxed{V_{\mathrm{g}}\simeq4{,}11\ \mathrm{m^3}}$$

Le silo ECO200P du DT5 peut atteindre $4{,}6\,\mathrm{m^3}$, soit $2{,}76\,\mathrm{t}$ à cette masse volumique. **Le silo convient dans une configuration offrant au moins $4{,}11\,\mathrm{m^3}$.**

> [!PIEGE]
> Pour un silo réglable, la capacité dépend de la configuration. Le volume maximal suffit pour vérifier qu’une configuration peut convenir. Le volume minimal permet de vérifier si toutes conviennent.

### Q3.5

> [!INDICATION]
> À l’abscisse 2019, repérez les extrémités des courbes de consommation et de production. La graduation « K » se lit en milliers de tonnes.

> [!INDICATION]
> Comparez aussi les extrémités des courbes d’importations et d’exportations. Elles indiquent dans quel sens le commerce extérieur agit sur le bilan français.

#### Solution

À la dernière graduation du DT6, correspondant à 2019, on lit environ **1,66 million de tonnes produites** et **1,80 million de tonnes consommées**. L’écart est de l’ordre de **0,14 million de tonnes**. Les importations dépassent les exportations. Ce solde positif permet de compléter la production nationale.

> [!METHODE]
> À stocks constants, la consommation intérieure correspond à la production augmentée des importations et diminuée des exportations. Pour des courbes lues graphiquement, conservez une précision cohérente avec les graduations et l’épaisseur des traits.

### Q3.6

> [!INDICATION]
> Divisez une quantité disponible sur l’année par la quantité consommée sur la même période par un seul foyer. Choisissez la courbe du DT6 correspondant à l’origine des granulés demandée.

#### Solution

On rapporte la production française $M_{\mathrm{prod}}$ au besoin annuel $m_{\mathrm{foyer}}$ d’un foyer.

$$N=\frac{M_{\mathrm{prod}}}{m_{\mathrm{foyer}}}$$

$$N\simeq\frac{1{,}66\times10^6}{2{,}5}$$

$$\boxed{N\simeq6{,}6\times10^5\ \text{foyers}}$$

### Q3.7

> [!INDICATION]
> Trouvez pour chacun des trois volets du développement durable un résultat ou un fait du dossier à relier au fonctionnement de la chaudière.

#### Solution

- **Environnement.** Les granulés valorisent des résidus de bois et réduisent le recours au fioul. Le facteur d’émission moyen de la filière bois est plus faible que celui du fioul dans le DT1. Remplacer des foyers ouverts par des appareils à granulés réduit aussi les émissions de PM10.
- **Économie.** La fabrication et la distribution de granulés valorisent les résidus de l’industrie du bois et soutiennent une filière française. Les importations complètent la production lorsque la demande intérieure la dépasse.
- **Social.** La réduction des PM10 diminue l’exposition des habitants. L’approvisionnement automatisé et le silo dimensionné pour une saison limitent les opérations de manutention.

## Partie commune · Partie 4 — Comment optimiser le fonctionnement de la chaudière ?

La loi d’eau du DT7 associe à la température extérieure une température de départ pour chaque consigne intérieure. Le bilan thermique donne ensuite la chaleur à fournir, puis la puissance moyenne sur la durée de chauffe. Pour la combustion, comparez à chaque étape des masses entre elles ou des volumes par unité de temps. La commande du ventilateur agit sur l’arrivée d’air en changeant l’extraction.

### Q4.1

> [!INDICATION]
> Cherchez l’origine et la destination d’une consigne ou d’une mesure de température. Suivez ensuite physiquement les granulés depuis leur entrée.

> [!INDICATION]
> Le diagramme nomme aussi le transfert thermique entre la combustion et l’eau du circuit. Repérez les blocs entre lesquels il s’effectue.

#### Solution

| Couleur | Traits à repasser sur le DR1 |
| --- | --- |
| **Bleu** | Consigne de température vers le tableau de commande, mesure de la sonde extérieure vers la carte gestion chauffage, mesure de la sonde d’eau de départ vers cette même carte. Suivre aussi la transmission des données de température sur l’eBUS reliant le tableau et les cartes. |
| **Vert** | Arrivée des granulés dans le stockage journalier, puis granulés bois → vis de dosage → vis anti-retour de flammes → chambre de combustion. |
| **Rouge** | Liaison « Chaleur » de la chambre de combustion vers l’échangeur. L’eau chauffée à la sortie de l’échangeur emporte cette énergie vers le circuit de chauffage. |

> [!METHODE]
> Dans un diagramme de blocs internes, identifiez un flux avec son libellé et les blocs qu’il relie. Par exemple, la liaison qui sort de la sonde d’eau transmet une mesure à la carte. La liaison entre le circuit et l’entrée de la sonde représente le point où cette mesure est effectuée.

### Q4.2

> [!INDICATION]
> Sur le programme horaire, identifiez le niveau de consigne juste après 5 h. Ce niveau sélectionne une courbe du DT7.

> [!INDICATION]
> Partez de l’abscisse correspondant à la température extérieure et relevez l’ordonnée au croisement. Attention au sens de l’arrondi demandé.

#### Solution

Après 5 h, la consigne intérieure est de $20\,^\circ\mathrm{C}$. Sur le DT7, on prend l’ordonnée de la courbe correspondant à cette consigne pour $\theta_{\mathrm{ext}}=7\,^\circ\mathrm{C}$. La lecture est comprise entre 42 et $43\,^\circ\mathrm{C}$.

$$\boxed{\theta_{\mathrm{edc}}=43\,^\circ\mathrm{C}}$$

> [!PIEGE]
> La température de départ donnée dans la mise en situation correspond au régime réduit juste avant 5 h. Gardez la température extérieure et changez de courbe lorsque la consigne intérieure change.

### Q4.3

> [!INDICATION]
> Le DT3 donne la contenance de la chaudière. Convertissez-la en masse d’eau, puis utilisez comme écart thermique la différence entre départ souhaité et retour.

#### Solution

Pour les 90 L d’eau contenus dans la chaudière (DT3), on a une masse de 90 kg. L’écart entre départ et retour vaut $20\,^\circ\mathrm{C}$.

$$Q_E=\rho_{\mathrm{eau}}V_{\mathrm{eau}}C(\theta_{\mathrm{edc}}-\theta_{\mathrm{retour}})$$

$$Q_E=90\times4\,185\times(43-23)\ \mathrm{J}$$

$$\boxed{Q_E\simeq7{,}53\times10^6\ \mathrm{J}}$$

Dans le modèle du sujet, on chauffe la contenance du DT3. Les 90 L représentent $0{,}090\,\mathrm{m^3}$, puis on multiplie cette valeur par la masse volumique de l’eau. Comme il s’agit d’une différence de températures, les $20\,^\circ\mathrm{C}$ d’écart valent aussi 20 K.

### Q4.4

> [!INDICATION]
> Écrivez la puissance comme une énergie par unité de temps. Le joule et le watt imposent une durée exprimée en secondes.

#### Solution

La montée en température doit durer 10 minutes, soit 600 s.

$$P_c=\frac{Q_E}{\Delta t}$$

$$P_c=\frac{7\,533\,000}{600}\ \mathrm{W}$$

$$\boxed{P_c\simeq12\,600\ \mathrm{W}}$$

> [!METHODE]
> Un watt est un joule par seconde. Si l’énergie est exprimée en kWh et la durée en heures, le quotient donne directement la puissance moyenne en kW.

### Q4.5

> [!INDICATION]
> Convertissez séparément le kilogramme en grammes et le mètre cube en millimètres cubes.

> [!INDICATION]
> Reliez ensuite le volume utile d’un tour à la masse qu’il peut contenir à l’aide de cette masse volumique.

#### Solution

Un kilogramme vaut $10^3\,\mathrm{g}$ et un mètre cube vaut $10^9\,\mathrm{mm^3}$. Avec le DT4, on obtient la masse volumique en unités cohérentes avec le volume utile d’un tour.

$$\boxed{\rho_{\mathrm{g}}=6{,}00\times10^{-4}\ \mathrm{g\,mm^{-3}}}$$

$$m_{\mathrm{tour}}=\rho_{\mathrm{g}}V_{\mathrm{tour}}$$

$$m_{\mathrm{tour}}=(6{,}00\times10^{-4})\times125\,000\ \mathrm{g}$$

$$\boxed{m_{\mathrm{tour}}=75\ \mathrm{g}}$$

### Q4.6

> [!INDICATION]
> Relevez la vitesse en sortie du motoréducteur. Multipliez-la par la durée d’un cycle exprimée en minutes.

#### Solution

Le DT8 donne la vitesse de sortie du motoréducteur, soit $3\,\mathrm{tr\,min^{-1}}$. Un cycle d’alimentation dure un tiers de minute.

$$n_{\mathrm{tour}}=N_{\mathrm{vis}}\Delta t_{\mathrm{cycle}}$$

$$n_{\mathrm{tour}}=3\times\frac{20}{60}\ \mathrm{tr}$$

$$\boxed{n_{\mathrm{tour}}=1\ \mathrm{tr}}$$

### Q4.7

> [!INDICATION]
> Un débit moyen en grammes par seconde, multiplié par le temps de chauffe en secondes, donne la masse demandée.

> [!INDICATION]
> Comparez cette masse à ce que la vis peut apporter en un cycle complet. Décidez comment compter une fraction de cycle.

#### Solution

Pour un débit massique moyen $\dot m$ durant $\Delta t=600\,\mathrm{s}$, la masse demandée vaut

$$m=\dot m\Delta t$$

$$m=0{,}7\times600\ \mathrm{g}$$

$$\boxed{m=420\ \mathrm{g}}$$

Un cycle où la vis tourne pendant 20 s apporte au maximum 75 g.

$$n_{\mathrm{cycles}}=\frac{m}{m_{\mathrm{cycle}}}$$

$$n_{\mathrm{cycles}}=\frac{420}{75}$$

Il faut l’équivalent de **5,6 cycles pleins**, soit **6 cycles** en arrondissant par excès. À pleine capacité, six cycles de 20 s délivrent 450 g. Après cinq cycles pleins, il manque 45 g pour atteindre les 420 g demandés. À débit constant, il faudrait pouvoir limiter la sixième alimentation à $20\times45/75=12\,\mathrm{s}$.

> [!PIEGE]
> Le débit moyen concerne les dix minutes entières. Le débit de la vis pendant qu’elle tourne est déterminé par la masse par tour et la vitesse en fonctionnement. Le quotient par la masse d’un cycle plein donne une durée équivalente de fonctionnement en nombre de cycles.

### Q4.8

> [!INDICATION]
> Placez la valeur de référence sur l’axe horizontal du DT9. L’ordonnée à l’intersection avec la droite donne une quantité d’air par unité de masse de granulés.

> [!INDICATION]
> Mettez les masses en kilogrammes avant d’utiliser la masse volumique de l’air.

#### Solution

À $\lambda_{\text{réf}}=1{,}3$, le DT9 donne un rapport de masses $A/G$ d’environ **7,7**. On prend $m_{\mathrm{g}}=0{,}075\,\mathrm{kg}$ par cycle.

$$m_{\mathrm{air}}=\frac{A}{G}\,m_{\mathrm{g}}$$

$$m_{\mathrm{air}}\simeq7{,}7\times0{,}075\ \mathrm{kg}$$

$$\boxed{m_{\mathrm{air}}\simeq0{,}58\ \mathrm{kg}}$$

$$V_{\mathrm{air}}=\frac{m_{\mathrm{air}}}{\rho_{\mathrm{air}}}$$

$$V_{\mathrm{air}}\simeq\frac{0{,}5775}{1{,}204}\ \mathrm{m^3}$$

$$\boxed{V_{\mathrm{air}}\simeq0{,}48\ \mathrm{m^3}}$$

> [!METHODE]
> Un rapport de masses est sans dimension. Il peut se lire comme des kilogrammes d’air par kilogramme de combustible. Diviser la masse d’air par une masse volumique en kg/m³ donne ensuite le volume en m³.

### Q4.9

> [!INDICATION]
> Rapportez le volume calculé à la durée d’un cycle exprimée en heures. Placez le débit obtenu et le débit maximal du DT3 dans les mêmes unités.

#### Solution

Le volume précédent est renouvelé en 20 s, soit $20/3\,600$ heure.

$$q_{\mathrm{air}}=\frac{V_{\mathrm{air}}}{\Delta t_{\mathrm{cycle}}}$$

$$q_{\mathrm{air}}\simeq\frac{0{,}4797}{20/3\,600}\ \mathrm{m^3\,h^{-1}}$$

$$\boxed{q_{\mathrm{air}}\simeq86\ \mathrm{m^3\,h^{-1}}}$$

Le débit maximal annoncé par le DT3 est de $290\,\mathrm{m^3\,h^{-1}}$. **Le moto-ventilateur peut fournir le débit demandé.**

### Q4.10

> [!INDICATION]
> Projetez les deux bords de la bande grisée sur l’axe de lambda. Ces abscisses délimitent la plage de fonctionnement recherchée.

#### Solution

La bande grisée du DT9 délimite la zone idéale.

$$\boxed{\lambda_{\mathrm{mini}}=1{,}3}$$

$$\boxed{\lambda_{\mathrm{maxi}}=1{,}5}$$

### Q4.11

> [!INDICATION]
> Suivez la boucle depuis la sonde jusqu’au ventilateur. Demandez-vous comment le volume d’air frais varie si la consigne de vitesse est augmentée.

> [!INDICATION]
> La première branche à droite diminue la consigne. Associez-lui l’écart qu’une diminution de l’arrivée d’air doit corriger, puis faites le raisonnement symétrique pour la seconde.

#### Solution

Dans le DR2, initialiser $C_v$ à 512 et attendre 10 s. Tant que la chaudière est en marche, lire $\lambda$ puis compléter les deux losanges ainsi.

| Losange | Test | Branche vers la droite si vrai | Branche vers le bas si faux |
| --- | --- | --- | --- |
| Premier | $\lambda>\lambda_{\mathrm{maxi}}$ | $C_v\gets C_v-10$ | Passer au second test |
| Second | $\lambda<\lambda_{\mathrm{mini}}$ | $C_v\gets C_v+10$ | Conserver $C_v$ |

Au-dessus du maximum, réduire la vitesse du ventilateur diminue l’entrée d’air. Au-dessous du minimum, accroître sa vitesse augmente l’entrée d’air. Les deux seuils appartiennent à la zone où la consigne reste constante. Attendre **10 s** après chaque passage avant de revenir au début de la boucle.

À vitesse plus grande, le ventilateur extrait davantage de fumées. Le modèle assimile cette augmentation du volume extrait à une augmentation du volume d’air frais entrant. Sur le graphe du DT9, davantage d’air pour la même masse de granulés correspond à une valeur plus élevée de lambda. On peut ainsi vérifier que les deux branches ramènent la mesure vers la plage idéale.

> [!METHODE]
> Dans une boucle de correction, vérifiez le sens de l’action sur la grandeur mesurée. La correction doit ramener cette grandeur vers l’intervalle souhaité. L’intervalle entre les deux seuils permet de laisser la commande stable.

## Partie spécifique · Partie A (choix 1) — Comment adapter le stockage des granulés ?

Une charge linéique s’exprime en N/m. La force résultante d’une charge uniforme sur une longueur est le produit de la charge linéique et de cette longueur. En compression axiale, la contrainte normale moyenne a pour valeur absolue $F/S$. On lit dans les simulations la contrainte équivalente pour vérifier la résistance et le déplacement pour comparer les rigidités.

### QA.1

> [!INDICATION]
> Convertissez les litres en mètres cubes. Écartez les modèles dont le volume serait insuffisant, puis utilisez les colonnes d’emprise et de hauteur du DTS2.

#### Solution

Le besoin annuel de $5\,000\,\mathrm{L}$ correspond à $5{,}0\,\mathrm{m^3}$. Le silo **5.5** du DTS2 (référence 100996V) peut contenir $5{,}5\,\mathrm{m^3}$. Son encombrement au sol est le plus faible des modèles de capacité suffisante et correspond au cadre de 2,20 m de côté décrit dans l’énoncé.

Il faut une zone de **2,20 m sur 2,20 m** au sol, soit **4,84 m²**, et de **2,50 m** de hauteur pour le silo complet. Si la hauteur est la contrainte principale, le silo 5.6 du DTS2 n’exige que **2,15 m** de hauteur avec une emprise de **2,23 m sur 2,23 m**.

### QA.2

> [!INDICATION]
> Repérez sur quelles barres agit le poids de la poche pleine. Une charge en N/m s’obtient en divisant le poids en newtons par la longueur chargée.

#### Solution

La poche suspendue transmet le poids des granulés le long des quatre barres du cadre supérieur. Le modèle répartit uniformément ce poids sur le périmètre. Pour des côtés de longueur $a$ et avec $g=9{,}81\,\mathrm{N\,kg^{-1}}$, la charge linéique verticale est

$$q=\frac{Mg}{4a}$$

$$q=\frac{3\,000\times9{,}81}{4\times2{,}20}\ \mathrm{N\,m^{-1}}$$

$$\boxed{q\simeq3{,}34\times10^3\ \mathrm{N\,m^{-1}}}$$

### QA.3

> [!INDICATION]
> Isolez un pied et répartissez le poids total conformément à l’hypothèse. Repérez le sens de l’action du cadre et de la réaction du sol sur ce pied.

#### Solution

Dans l’hypothèse d’une répartition égale du poids sur les quatre pieds, l’effort axial transmis à chaque pied a pour valeur

$$F_{\mathrm{pied}}=\frac{Mg}{4}$$

$$F_{\mathrm{pied}}=\frac{3\,000\times9{,}81}{4}\ \mathrm{N}$$

$$\boxed{F_{\mathrm{pied}}\simeq7{,}36\ \mathrm{kN}}$$

Le cadre exerce cet effort vers le bas à la tête du pied et le sol exerce la réaction opposée à sa base. **Chaque pied est comprimé** dans le modèle axial.

### QA.4

> [!INDICATION]
> Avec une paroi de chaque côté, la dimension intérieure diffère de la dimension extérieure de deux épaisseurs. Déduisez l’aire du métal puis utilisez l’effort normal précédent.

#### Solution

Pour le profilé carré creux de côté extérieur $b$ et d’épaisseur $e$, l’aire résistante est

$$S=b^2-(b-2e)^2$$

$$S=(80^2-72^2)\ \mathrm{mm^2}$$

$$S=1\,216\ \mathrm{mm^2}$$

Dans le modèle de compression axiale, en comptant la traction positivement, la contrainte normale est

$$\sigma=-\frac{F_{\mathrm{pied}}}{S}$$

$$\sigma\simeq-\frac{7\,357{,}5}{1\,216}\ \mathrm{N\,mm^{-2}}$$

$$\boxed{\sigma\simeq-6{,}05\ \mathrm{MPa}}$$

> [!PIEGE]
> Avec une force en newtons et une section en mm², on obtient la contrainte directement en MPa. Cette contrainte représente la moyenne sur la section dans le modèle axial. En cas de flexion, la contrainte varie d’un point à l’autre de la section.

### QA.5

> [!INDICATION]
> Imaginez la rotation des extrémités d’une barre du cadre qui fléchit sous la charge. Examinez quel mouvement relatif un encastrement autorise entre la barre et le pied.

#### Solution

Sous la charge répartie, les barres horizontales du cadre fléchissent et leurs extrémités tendent à tourner. La liaison rigide entre la barre et le pied impose une rotation commune au nœud et peut transmettre un moment. Ce moment **fait fléchir le pied en plus de le comprimer**, comme le montre le DTS4.

> [!METHODE]
> Une articulation idéale laisse les pièces tourner l’une par rapport à l’autre. Un encastrement impose la continuité de rotation et transmet un moment. Cette propriété permet d’expliquer les déformations d’un portique sous charge.

### QA.6

> [!INDICATION]
> Imaginez la déformation d’une face rectangulaire sous une poussée en tête. Examinez le rôle des diagonales entre le cadre et les pieds sur le DTS3.

#### Solution

Dans le modèle 1, une poussée horizontale en tête peut déporter le cadre, fléchir latéralement les pieds et déformer les faces rectangulaires de la structure. Dans le **modèle 2**, les diagonales **contreventent** les faces en les triangulant. Elles transmettent les efforts latéraux aux appuis par traction ou compression et limitent le déplacement du cadre.

### QA.7

> [!INDICATION]
> Relevez la borne supérieure de l’échelle de contrainte équivalente du DTS5. Comparez-la à la propriété mécanique du matériau donnée dans l’énoncé.

#### Solution

La simulation du DTS5 donne une contrainte équivalente maximale de von Mises d’environ $103{,}1\,\mathrm{MPa}$. La limite élastique du S235 est de $235\,\mathrm{MPa}$.

$$\boxed{\sigma_{\mathrm{eq,max}}<R_e}$$

Le rapport $R_e/\sigma_{\mathrm{eq,max}}$ vaut environ **2,28**. La structure du modèle 2 reste dans le domaine élastique sous la charge simulée.

> [!METHODE]
> Relevez la valeur maximale dans la légende de la carte des contraintes. La carte des déplacements, dont l’échelle est en millimètres, répond à la question de la déformabilité. La comparaison à la limite élastique porte sur le cas de charge simulé.

### QA.8

> [!INDICATION]
> Comparez les déplacements maximaux des deux simulations. Rapprochez ce résultat du rôle des diagonales et de la vérification à la limite élastique.

#### Solution

Le **modèle 2** accroît la rigidité latérale grâce au contreventement. Sous le poids maximal des granulés, le déplacement maximal passe d’environ 3,80 mm (DTS4) à 1,76 mm (DTS5), et le critère élastique est respecté. **Le modèle 2 est retenu pour le silo.**

## Partie spécifique · Partie B (choix 2) — Comment optimiser l’alimentation en granulés ?

Une chaîne entraîne chaque roue dentée en lui faisant parcourir le même nombre de maillons par minute. Une roue de grand nombre de dents tourne donc moins vite qu’une roue plus petite. Le débit de granulés dépend ensuite à la fois de la vitesse de rotation et du volume transporté à chaque tour.

### QB.1

> [!INDICATION]
> Repérez le point de chute des granulés sur la vis et le passage dans le sas sur le DTS6. Tenez compte du côté depuis lequel on observe la vis sur chaque document.

#### Solution

La vis de dosage (3) est à pas à droite. La roue (23), solidaire de cette vis, doit la faire tourner dans le sens qui amène les granulés de leur zone de chute sous le stockage journalier jusqu’à l’entrée du sas. La flèche du DTS6 est vue du côté opposé aux roues. Sur le DRS1, vu du côté de la chaîne, tracer une flèche **antihoraire** sur (23).

### QB.2

> [!INDICATION]
> Commencez par la vitesse tangentielle de la chaîne au contact de (23). Suivez le brin sur le DRS1, en regardant sur quel flanc il s’enroule autour de chaque roue.

#### Solution

Au contact de la roue (23) côté droit, l’orientation antihoraire impose la montée du brin oblique venant du pignon moteur (20). La chaîne contourne ensuite (23), descend au contact du flanc droit de (22), contourne (21) et revient vers (20) par le brin inférieur, de gauche à droite sur le DRS1.

| Organe | Sens de rotation vu côté chaîne sur le DRS1 |
| --- | --- |
| Pignon moteur (20) | **Antihoraire** |
| Roue de la vis de sécurité (21) | **Antihoraire** |
| Roue du sas (22) | **Horaire** |

> [!METHODE]
> Au point où elle engrène, la chaîne entraîne la périphérie de la roue dans sa propre direction. Remontez de la flèche sur le brin à la flèche autour du centre. Le même sens de circulation peut faire tourner deux roues en sens opposés selon leur position.

### QB.3

> [!INDICATION]
> Comparez au DTS7 les domaines de température et les propriétés de transmission. Localisez le mécanisme par rapport à la chambre de combustion.

#### Solution

Le mécanisme est proche de la chambre de combustion. Les trois types de courroies étudiés sont prévus pour des températures moyennes. Le DTS7 indique que la **chaîne** convient à des **températures de fonctionnement élevées** et transmet des couples importants. L’engrènement des maillons sur les pignons maintient le rapport de transmission entre les trois organes.

### QB.4

> [!INDICATION]
> Calculez combien de dents du pignon moteur entraînent les maillons en une minute. Rapportez ce nombre au nombre de dents de chacune des trois roues menées.

> [!INDICATION]
> Associez (23) à la vis de dosage, (22) au sas et (21) à la vis de sécurité, avant de reporter les vitesses.

#### Solution

À chaque tour du pignon moteur, 13 dents entraînent la chaîne. Pour une roue menée $i$ à $Z_i$ dents, la vitesse en valeur absolue est

$$N_i=N_{20}\frac{Z_{20}}{Z_i}$$

$$\boxed{N_3=1{,}5\times\frac{13}{28}\ \mathrm{tr\,min^{-1}}}$$

$$\boxed{N_{13}=1{,}5\times\frac{13}{28}\ \mathrm{tr\,min^{-1}}}$$

$$\boxed{N_4=1{,}5\times\frac{13}{20}\ \mathrm{tr\,min^{-1}}}$$

La vis de dosage et le sas tournent à environ **0,696 tr/min** chacun. La vis de sécurité tourne à **0,975 tr/min**.

Le pignon moteur engage 19,5 dents par minute dans la chaîne. Les roues (23) et (22) engagent chacune 28 dents par tour. Le rapport donne donc la même vitesse en valeur absolue pour la vis de dosage et le sas. Leurs sens de rotation sont opposés d’après QB.2.

### QB.5

> [!INDICATION]
> Les valeurs en mm³ par tour du DTS6 sont des volumes transportés sur une rotation complète. Associez à chaque organe sa vitesse de QB.4.

> [!INDICATION]
> Comparez les capacités dans leur ordre de traversée par les granulés. Imaginez ce qui arrive quand un organe reçoit davantage qu’il peut évacuer.

#### Solution

Le débit volumique maximal $q_{v,i}$ est le produit du volume par tour $V_i$ fourni par le DTS6 et de la vitesse de rotation.

$$q_{v,i}=V_iN_i$$

| Organe | Volume par tour en mm³ | Débit maximal en mm³/min |
| --- | ---: | ---: |
| Vis de dosage (3) | 125 000 | **87 100** |
| Sas rotatif (13) | 150 000 | **104 000** |
| Vis de sécurité (4) | 250 000 | **244 000** |

Les capacités augmentent vers la chambre de combustion. Le sas peut reprendre le débit fourni par la vis de dosage et la vis de sécurité peut reprendre celui du sas. **Cette progression limite l’accumulation de granulés et le risque de bourrage.**

> [!PIEGE]
> Le volume indiqué par tour pour le sas comprend le passage de ses huit logements. Pour obtenir le débit, la seule multiplication à faire à ce stade est celle par la vitesse exprimée en tours par minute.

### QB.6

> [!INDICATION]
> Suivez un logement du rotor depuis son remplissage jusqu’à sa vidange. Examinez ce qui sépare l’orifice d’arrivée des granulés de celui qui donne vers la vis de sécurité.

#### Solution

Les **huit logements cloisonnés** du sas se remplissent côté vis de dosage puis se vident côté vis de sécurité. Un logement ouvert du côté de la vis de sécurité est isolé de l’arrivée des granulés par les cloisons et le carter. **Le sas interrompt le passage continu** qu’une flamme pourrait emprunter vers le stockage journalier.

### QB.7

> [!INDICATION]
> Sur le DTS8, filtrez les matériaux par température maximale admissible, puis par aptitude à l’assemblage de l’hélice et de l’axe.

#### Solution

Le DTS8 situe les **aciers inoxydables** vers $800\,^\circ\mathrm{C}$ en température maximale d’utilisation, au-dessus des $600\,^\circ\mathrm{C}$ demandés. L’aptitude au soudage est élevée, autour de 5 sur l’échelle du diagramme. **Un acier inoxydable adapté à cette température permet de souder l’hélice sur l’axe** et convient à la zone chaude de la vis de sécurité.

> [!METHODE]
> Un diagramme de choix de matériau croise plusieurs critères. Retenez une famille qui occupe une zone compatible avec les deux exigences. La température maximale d’utilisation présentée sur le DTS8 est distincte de la température de fusion.

### QB.8

> [!INDICATION]
> Reliez les risques de bourrage et de retour de flamme, ainsi que la température de la vis, aux solutions techniques vérifiées dans les questions précédentes.

#### Solution

Le motoréducteur et la **transmission par chaîne** entraînent les trois organes aux rapports voulus dans une zone chaude. Les capacités croissantes dans le sens du transport limitent les bourrages. Le sas **isole l’amont** d’un retour de flamme et l’acier inoxydable retenu répond aux contraintes de température et de soudage. Les choix satisfont donc les contraintes étudiées pour l’alimentation.

## Partie spécifique · Partie C — Comment assurer l’alimentation en granulés de façon autonome ?

Un raccordement circulaire est tangent à une droite lorsque le rayon au point de contact lui est perpendiculaire. Les deux tangentes sont ici imposées par la position du silo sous lequel le flexible démarre à l’horizontale, puis par la position d’arrivée et l’inclinaison prescrite.

### QC.1

> [!INDICATION]
> Repérez les trois traits de cote du DRS2. Identifiez les deux hauteurs par rapport au sol et la distance mesurée horizontalement.

#### Solution

| Cote sur le DRS2 | Valeur à reporter |
| --- | ---: |
| Horizontale, entre la verticale passant par A et l’axe du silo passant par D | **$d=4\,000\,\mathrm{mm}$** |
| Verticale côté silo, entre le sol et l’axe du tube en D | **$h=300\,\mathrm{mm}$** |
| Verticale côté chaudière, entre le sol et le point A | **$H=2\,200\,\mathrm{mm}$** |

### QC.2

> [!INDICATION]
> Le DTS9 fixe une densité maximale. Pour comparer cette limite à la caractéristique des granulés, rapportez leur masse volumique apparente à celle de l’eau.

#### Solution

Pour les granulés étudiés, la masse volumique de calcul est de $600\,\mathrm{kg\,m^{-3}}$ (DT4, valeur également obtenue avec 3 000 kg pour 5 000 L). La densité est le rapport de cette masse volumique à celle de l’eau.

$$d_{\mathrm{g}}=\frac{\rho_{\mathrm{g}}}{\rho_{\mathrm{eau}}}$$

$$\boxed{d_{\mathrm{g}}=0{,}60}$$

Cette densité est inférieure au maximum de **0,70** (DTS9). Le MA40 convient donc aux granulés à cette masse volumique. Le DTS1 indique un minimum de $600\,\mathrm{kg\,m^{-3}}$ pour la catégorie A1. Pour un autre lot, le critère du convoyeur reste une masse volumique apparente de **$700\,\mathrm{kg\,m^{-3}}$ au plus**.

### QC.3

> [!INDICATION]
> Prolongez les deux zones rectilignes du DTS9 sur le DRS2. La première part de D à l’horizontale et la seconde passe par A avec l’inclinaison prescrite.

> [!INDICATION]
> Au point de tangence, la distance du centre de l’arc à la droite vaut le rayon. Utilisez deux parallèles pour construire ce centre.

#### Solution

Sur le DRS2, tracer l’horizontale passant par D vers la chaudière et, par A, une droite inclinée de **$45^\circ$** sur l’horizontale, montant de D vers A. Au changement de pente, remplacer le coin par un **arc de cercle de rayon 800 mm tangent aux deux droites**. On trouve son centre en croisant les deux parallèles décalées de 800 mm du côté intérieur de la courbe. Les pieds des perpendiculaires aux deux droites donnent les points de tangence. Suivre successivement le segment horizontal, l’arc et le segment incliné jusqu’à A. Coter le rayon sur l’arc et l’angle entre l’horizontale et la droite inclinée.

### QC.4

> [!INDICATION]
> Mesurez ou calculez séparément les deux segments et l’arc. L’angle de l’arc est le changement de direction entre les deux segments.

> [!INDICATION]
> Pour calculer les longueurs, projetez l’arc et le segment incliné sur les directions horizontale et verticale. Leurs projections sont contraintes par les cotes entre D et A.

#### Solution

On additionne les deux longueurs rectilignes et la longueur d’arc. Pour le tracé de QC.3, l’arc avance horizontalement de $R\sin\alpha$ et monte de $R(1-\cos\alpha)$. En mètres, le dénivelé total vaut $H-h=1{,}90\,\mathrm{m}$.

$$L_{\text{incliné}}=\frac{H-h-R(1-\cos\alpha)}{\sin\alpha}$$

$$L_{\text{incliné}}\simeq2{,}36\ \mathrm{m}$$

$$L_{\mathrm{horizontal}}=d-R\sin\alpha-L_{\text{incliné}}\cos\alpha$$

$$L_{\mathrm{horizontal}}\simeq1{,}77\ \mathrm{m}$$

$$L_{\mathrm{arc}}=R\,\alpha_{\mathrm{rad}}$$

Pour un angle de $45^\circ$, soit $\pi/4$ en radians, l’arc mesure environ $0{,}63\,\mathrm{m}$.

$$L_{\mathrm{tube}}=L_{\mathrm{horizontal}}+L_{\mathrm{arc}}+L_{\text{incliné}}$$

$$\boxed{L_{\mathrm{tube}}\simeq4{,}75\ \mathrm{m}}$$

La projection horizontale du rayon au second point de tangence vaut $R\sin\alpha$. Sa projection verticale vaut $R\cos\alpha$. Au premier point de tangence, la projection verticale est le rayon entier. La différence des deux projections verticales donne la montée pendant le virage. Il reste environ 1,67 m de dénivelé à rattraper sur le segment incliné.

> [!PIEGE]
> Pour calculer la longueur d’un arc par le produit du rayon et de l’angle, mettez l’angle en radians. Sur le DRS2, utilisez une cote connue pour retrouver l’échelle si vous mesurez les segments à la règle.

## Partie spécifique · Partie D — Synthèse

Reliez chaque solution au besoin qui la justifie. Pour A ou B, utilisez les résultats propres au choix traité. La vérification du convoyeur complète la conclusion dans les deux cas.

### QD.1

> [!INDICATION]
> Pour l’option choisie, citez les valeurs ou les arguments qui établissent la capacité de stockage ou la qualité de l’alimentation. Ajoutez dans les deux cas les éléments de validation du convoyeur.

#### Solution

- **Avec le choix A.** Le silo de 5,5 m³ couvre le besoin saisonnier de 5,0 m³. Le cadre contreventé, moins déformable, reste sous la limite élastique de l’acier à la charge étudiée.
- **Avec le choix B.** La chaîne entraîne les deux vis et le sas aux vitesses prévues. Les débits disponibles augmentent en aval et le sas interrompt le passage vers le stockage journalier en cas de retour de flamme. La vis de sécurité est réalisable en acier inoxydable adapté à la température.
- **Dans les deux cas.** Le convoyeur **MA40** accepte la densité étudiée. Le tracé respecte le rayon de 800 mm et l’inclinaison de 45° prévus dans le DTS9, qui donne **120 kg/h** à cette inclinaison. Un flexible d’environ **4,75 m** relie le silo à la chaudière et permet d’automatiser l’approvisionnement.

## Bilan

Pour comparer des systèmes de chauffage, fixez d’abord la base commune, ici le MWh utile pour les gaz à effet de serre et le total régional de PM10 pour les particules. Dans un calcul en cascade, gardez les valeurs intermédiaires puis donnez la réponse arrondie avec son unité. Les questions Q2.2 à Q2.4 entraînent à changer de base, et les questions Q3.2 à Q3.4 enchaînent rendement, pouvoir calorifique et masse volumique.

Pour expliquer la régulation, suivez l’effet de chaque correction depuis la grandeur mesurée jusqu’à la quantité d’air qui entre dans la chaudière. Q4.11 fournit un exemple de consigne ajustée par pas et conservée dans une plage de valeurs acceptables.

En ITEC, pour vérifier une structure, distinguez le modèle d’effort, le critère de résistance et le déplacement simulé. Pour étudier une transmission, suivez le trajet de la chaîne pour les sens et comptez les dents pour les vitesses. Pour dimensionner un flexible, tracez les tangentes imposées, puis construisez le raccordement circulaire. À la dernière question, associez chaque résultat à la contrainte qu’il permet de valider.
