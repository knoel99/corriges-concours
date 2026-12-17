# Bac technologique STI2D — Bac STI2D 2023 - EE - Réunion 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/8357ec93639f1d8c316938f7afe6b76a2962fa54#diff-bc150beefaf216e0092afdcb1b9a0cbc9cacd074f3653300e48f4e6e26abbd75) |

## Présentation du sujet

L’épreuve de quatre heures étudie le Trambus électrique du Pays Basque, un réseau de bus à haut niveau de service. Le fil directeur est le choix d’une solution de transport collectif, puis la vérification de son fonctionnement dans les conditions les plus sévères.

- **Partie commune, 12 points et 2 h 30 indicatives.** Les parties 1 à 3 comparent les effets sur les déplacements, l’empreinte carbone et le coût par voyageur. La partie 4 vérifie le service quotidien avec les recharges rapides. La partie 5 étudie la stabilité de la borne et la partie 6 rassemble les conclusions.
- **Partie spécifique Énergies et Environnement, 8 points et 1 h 30 indicatives.** La partie A suit la puissance de la batterie jusqu’aux roues. La partie B compare deux modes de conduite et fait le bilan de l’énergie récupérée. La partie C vérifie les caractéristiques électriques de la borne.

Les conversions de distance et de durée, les relevés des fiches techniques et l’identification des blocs sont abordables dès la première lecture. Réserver davantage de temps aux deux bilans de recharge et à l’interprétation des graphiques. Les deux parties se traitent sur des copies séparées et tous les documents réponses sont à rendre.

## Partie 1 — Le Trambus est-il pertinent d’un point de vue sociétal ?

Le **report modal** est le passage d’un mode de déplacement à un autre. Un parc relais permet de laisser sa voiture à proximité d’un arrêt et de continuer en transport collectif. Pour juger son implantation, croiser deux informations, le flux routier à capter et la proximité d’une ligne desservant les destinations recherchées.

### Q1.1

> [!INDICATION]
> Relever dans le DT1 la prévision concernant les voitures et l’effet qu’elle aurait sur les voies de circulation.

> [!INDICATION]
> Repérer ensuite les objectifs portant sur la qualité de vie, la régularité du service et le coût des déplacements.

#### Solution

D’après le DT1, sans évolution de l’offre de transport, le nombre de voitures sur le territoire augmenterait de **30 % en dix ans**, avec un risque d’engorgement des voies. La fréquentation estivale accentue la pression sur le réseau.

Le programme vise à **favoriser le report de la voiture vers les transports collectifs**. Il doit préserver la qualité de vie en réduisant bruit, pollution et embouteillages, offrir un trajet fiable aux heures de pointe et en été, puis maîtriser le budget de déplacement en facilitant les correspondances avec le bus, le vélo et la marche.

### Q1.2

> [!INDICATION]
> Dans l’histogramme du DT1, repérer les deux effectifs à comparer. Dans le diagramme circulaire, associer le plus grand secteur au pictogramme correspondant.

#### Solution

Le DT1 indique 365 274 personnes présentes du 1er au 15 août et 160 000 hors saison. L’augmentation est l’écart entre ces deux effectifs.

$$\Delta N=N_{\text{août}}-N_{\text{hors saison}}$$

$$\boxed{\Delta N=205\,274\ \text{personnes}}$$

Cela représente une hausse d’environ **128 %** par rapport à la population hors saison. La **voiture** est le mode privilégié pour venir dans l’agglomération, avec **81 %** des touristes.

Pour exprimer la hausse en proportion, l’effectif hors saison sert de référence.

$$\frac{\Delta N}{N_{\text{hors saison}}}\simeq 128{,}3\ \%$$

Le pourcentage du diagramme circulaire se rapporte aux touristes de l’enquête.

### Q1.3

> [!INDICATION]
> Comparer le tracé en site propre et les parcs déjà entourés sur le DR1 avec les flèches de circulation du DT1.

> [!INDICATION]
> Chercher où intercepter le flux principal à un endroit où les usagers peuvent poursuivre leur trajet en transport collectif.

#### Solution

Sur le DR1, placer le quatrième parc relais **près de la gare de Biarritz**, à l’entrée sud-ouest de l’agglomération, là où l’on peut rejoindre le tracé en site propre. Le DT1 y indique le flux le plus important, de l’ordre de **30 000 véhicules par jour** sur l’axe de Bidart, Guéthary et Saint-Jean-de-Luz.

Les parcs repérés à Tarnos Mairie, à Navarre et au nord de Bassussarry interceptent respectivement des flux venant du nord, du nord-est et du sud, représentés chacun par une flèche de l’ordre de **15 000 véhicules par jour**. Le quatrième parc permettrait aux automobilistes de l’axe sud-ouest de poursuivre en transport collectif avant d’atteindre les secteurs les plus encombrés.

> [!METHODE]
> Une implantation se justifie par un couple accès routier et desserte collective. Relever le flux marqué sur la carte, puis expliquer comment l’usager passe de sa voiture à la ligne.

### Q1.4

> [!INDICATION]
> Citer un bénéfice pour les habitants et un effet possible du transfert de déplacements vers le transport collectif.

#### Solution

**Le projet est pertinent sur le plan sociétal.** Le Trambus donne aux habitants et aux visiteurs une solution de déplacement collectif, y compris en été. Les parcs relais et les correspondances facilitent le report modal et peuvent réduire la circulation automobile et les nuisances qui l’accompagnent.

## Partie 2 — Le Trambus en agglomération est-il pertinent d’un point de vue écologique ?

Une **analyse du cycle de vie** couvre les émissions liées à la fabrication, à l’utilisation et à la fin de vie du véhicule. L’équivalent CO₂ exprime l’effet de différents gaz à effet de serre dans une même unité. Pour passer d’un facteur par kilomètre à une masse totale, on le multiplie par le kilométrage avant de convertir les grammes en tonnes.

### Q2.1

> [!INDICATION]
> Calculer le nombre de jours de fonctionnement sur la durée de vie, puis utiliser le kilométrage journalier.

#### Solution

Sur douze années, avec $d_j$ la distance par jour, la distance totale est

$$d=12\times 365\times d_j$$

$$\boxed{d=876\,000\ \mathrm{km}}$$

### Q2.2

> [!INDICATION]
> Lire l’étiquette de la barre correspondant au diesel. Après multiplication par la distance, repérer le facteur de conversion des grammes en tonnes.

#### Solution

La barre « VTH Diesel » du DT2 indique **1 544 g d’équivalent CO₂ par kilomètre**. Avec $e_{\mathrm{diesel}}$ le facteur d’émission et $1\ \mathrm{t}=10^6\ \mathrm{g}$, le bilan est

$$M_{\mathrm{diesel}}=\frac{e_{\mathrm{diesel}}\,d}{10^6}$$

$$\boxed{M_{\mathrm{diesel}}\simeq 1\,353\ \mathrm{t\,CO_2e}}$$

> [!PIEGE]
> La conversion de grammes en tonnes divise par un million. Une division par mille donnerait des kilogrammes.

### Q2.3

> [!INDICATION]
> Identifier la barre VEB à l’aide du glossaire du DT2 et appliquer le même kilométrage que pour le diesel.

#### Solution

La barre « VEB » du DT2 indique **244 g d’équivalent CO₂ par kilomètre**. Avec le même kilométrage,

$$M_{\mathrm{VEB}}=\frac{e_{\mathrm{VEB}}\,d}{10^6}$$

$$\boxed{M_{\mathrm{VEB}}\simeq 214\ \mathrm{t\,CO_2e}}$$

### Q2.4

> [!INDICATION]
> Pour comparer deux véhicules qui font la même distance, former d’abord l’écart entre leurs facteurs d’émission.

#### Solution

Le gain est calculé avec les facteurs d’émission du DT2 avant arrondi des bilans.

$$\Delta M=\frac{(e_{\mathrm{diesel}}-e_{\mathrm{VEB}})\,d}{10^6}$$

$$\boxed{\Delta M=1\,138{,}8\ \mathrm{t\,CO_2e}}$$

Le gain représente environ **84 %** du bilan du bus diesel sur douze ans.

> [!METHODE]
> Garder les valeurs du DT2 jusqu’à la dernière étape. Pour exprimer le gain en pourcentage, prendre l’empreinte du diesel comme valeur de référence.

### Q2.5

> [!INDICATION]
> Rapprocher la comparaison sur douze ans des effets observables lorsqu’un bus circule en ville.

#### Solution

Le VEB réduit l’empreinte carbone sur le cycle de vie. Sa motorisation électrique évite les rejets à l’échappement en circulation et réduit le bruit de motorisation. La baisse de ces nuisances limite aussi les coûts sanitaires évoqués dans le DT2. **Le choix du Trambus est écologiquement pertinent dans la comparaison avec un bus diesel.**

> [!PIEGE]
> Le DT2 évalue une empreinte sur la vie entière du véhicule. L’absence de rejets à l’échappement en circulation concerne seulement l’usage.

## Partie 3 — Le Trambus est-il la meilleure solution d’un point de vue économique ?

Sur le DR2, le nombre de voyageurs par jour est en abscisse et le coût par voyageur en ordonnée. Une valeur intermédiaire se lit à l’aide des graduations voisines. La précision d’une lecture graphique dépend de l’espacement entre ces graduations.

### Q3.1

> [!INDICATION]
> Ramener la fréquentation annuelle à une journée moyenne, puis repérer l’axe gradué dans cette unité.

#### Solution

Le nombre moyen de voyageurs par jour est le total annuel divisé par le nombre de jours.

$$N_j=\frac{N_{\mathrm{an}}}{365}$$

$$\boxed{N_j\simeq 21\,918\ \text{voyageurs par jour}}$$

Sur le DR2, repérer cette valeur en abscisse, à environ un cinquième de l’intervalle entre 18 000 et 36 000 voyageurs par jour.

### Q3.2

> [!INDICATION]
> Faire une lecture verticale depuis l’abscisse de la Q3.1. Reporter chaque intersection horizontalement vers l’axe des coûts.

#### Solution

Tracer la verticale à l’abscisse de la Q3.1. Projeter les intersections avec les deux courbes sur l’axe des ordonnées. Les coûts lus sur le DR2 sont d’environ **3,4 € par voyageur pour le tramway** et **2,9 € par voyageur pour le Trambus**.

Le point cherché est entre les deux premières abscisses, assez près de la graduation 18 000. C’est le segment tracé entre les points qui donne l’estimation. Il suffit de lire les coûts au dixième d’euro environ.

> [!METHODE]
> Indiquer sur le document la verticale de la fréquentation et les deux horizontales de lecture. Elles justifient les ordres de grandeur annoncés sur la copie.

### Q3.3

> [!INDICATION]
> Comparer les deux coûts à fréquentation identique et préciser qui supporte ce coût.

#### Solution

Pour la fréquentation prévue, le Trambus coûte à l’agglomération environ **0,50 € de moins par voyageur** que le tramway. **Il est donc préférable sur le critère économique étudié.**

## Partie 4 — Les apports d’énergie électrique sont-ils suffisants pour que les véhicules puissent effectuer les trajets aller-retour quotidiens ?

La puissance est l’énergie transférée par unité de temps. Une puissance exprimée en kilowatts qui s’exerce pendant une durée exprimée en heures donne une énergie en kilowattheures. Pour suivre la réserve d’une batterie, chaque consommation est un débit et chaque recharge un apport. L’ordre de ces deux opérations détermine le niveau minimal atteint au cours du service.

### Q4.1

> [!INDICATION]
> Dans le DT4, sélectionner la colonne du vendredi et découper le comptage selon les changements de fréquence.

> [!INDICATION]
> Convertir les durées des tranches en minutes, puis diviser chacune par l’intervalle de départ. Mettre en relation les comptages des deux sens.

#### Solution

Le vendredi, on applique les horaires « Du lundi au vendredi » du DT4. Pour chaque sens, on divise la durée de chaque tranche par l’intervalle entre départs, en comptant chaque changement de tranche une seule fois.

| Tranche | Intervalle entre départs | Départs par sens |
|---|---:|---:|
| De 6 h à 7 h | 20 min | 3 |
| De 7 h à 19 h | 15 min | 48 |
| De 19 h à minuit | 30 min | 10 |

Les 61 départs dans chaque sens correspondent à **61 allers-retours pour la flotte**, soit une soixantaine.

Par exemple, la tranche centrale dure douze heures, soit 720 minutes. On compte un départ à 7 h et le dernier départ de cette tranche à 18 h 45, soit 48 départs. Le départ de 19 h est compté dans la tranche suivante.

### Q4.2

> [!INDICATION]
> Répartir la charge de service entre les huit bus. Pour la distance, représenter un aller-retour par deux parcours identiques.

#### Solution

Pour dimensionner le service, on divise les 61 allers-retours par les huit véhicules et on arrondit le quotient à l’entier supérieur.

$$n=\left\lceil\frac{N_{\mathrm{AR}}}{N_{\mathrm{bus}}}\right\rceil$$

$$\boxed{n=8}$$

Chaque aller-retour représente deux fois la distance $d_{\mathrm{aller}}$ de 13,3 km.

$$d_j=2n\,d_{\mathrm{aller}}$$

$$\boxed{d_j=212{,}8\ \mathrm{km}}$$

Le quotient 61 sur 8 vaut 7,625. À titre de répartition arithmétique, cinq bus assurant huit allers-retours et trois bus en assurant sept couvriraient les 61 allers-retours. Le calcul de distance retient le service le plus chargé parmi ces deux cas.

### Q4.3

> [!INDICATION]
> Choisir la colonne du DT5 correspondant à la fois à la chaleur et à la pleine charge. Utiliser le kilométrage fixé pour la suite.

#### Solution

Le DT5 donne une consommation $e_j$ de 3,7 kWh par kilomètre pour un véhicule à pleine charge par plus de 35 °C. Pour les 200 km fixés dans la suite de l’énoncé,

$$E_j=e_j\,d_j$$

$$\boxed{E_j=740\ \mathrm{kWh}}$$

> [!PIEGE]
> La Q4.3 impose un parcours arrondi à 200 km et une consommation par kilomètre. Le bilan à partir de la Q4.6 utilise ensuite l’énergie par trajet simple donnée directement dans l’énoncé.

### Q4.4

> [!INDICATION]
> Former le quotient des deux énergies. Choisir un nombre entier de batteries dont le stockage cumulé atteint l’énergie à fournir.

#### Solution

Chaque batterie stocke 50 kWh. Pour stocker l’énergie de toute la journée, on divise 740 kWh par 50 kWh et on arrondit le quotient à l’entier supérieur.

$$N_{\mathrm{bat}}=\left\lceil\frac{E_j}{E_{\mathrm{bat}}}\right\rceil$$

$$\boxed{N_{\mathrm{bat}}=15}$$

Quatorze batteries stockeraient 700 kWh, un total inférieur aux 740 kWh requis. Le calcul donne le nombre de batteries pour l’hypothèse d’une unique charge initiale couvrant la journée.

### Q4.5

> [!INDICATION]
> Prendre le rectangle batterie comme gabarit et le reporter dans la zone repérée 5 sur le DT6.

> [!INDICATION]
> Chercher combien de gabarits tiennent côte à côte et comparer l’énergie qu’ils stockent au besoin de la Q4.4.

#### Solution

Sur le DT6, on reporte le gabarit de la batterie à la même échelle dans la zone 5. À la précision du dessin, on place **trois batteries** côte à côte, leur grand côté dans la largeur du bus. L’aire représentée de la zone est inférieure à celle de quatre gabarits.

L’énergie stockable à bord atteint donc **150 kWh**. Les quinze batteries requises pour parcourir la distance journalière sur la seule charge initiale dépassent la place disponible. **Il faut recharger en cours de service par biberonnage.**

### Q4.6

> [!INDICATION]
> Convertir le temps d’arrêt en fraction d’heure. Comparer ensuite deux énergies relatives au même trajet simple.

#### Solution

Avec $P_{\mathrm{borne}}$ la puissance fournie et $\Delta t$ la durée de l’arrêt,

$$E_{\mathrm{ch}}=P_{\mathrm{borne}}\,\Delta t$$

$$E_{\mathrm{ch}}=500\times\frac{5}{60}\ \mathrm{kWh}$$

$$\boxed{E_{\mathrm{ch}}\simeq 41{,}7\ \mathrm{kWh}}$$

La consommation étant de 47 kWh par trajet, **la recharge laisse environ 5,3 kWh à prélever sur la charge initiale à chaque trajet suivi d’une recharge**.

> [!METHODE]
> Utiliser la fraction de durée exacte pendant les calculs. La petite différence créée par un arrondi du biberonnage se répète une fois à chaque recharge.

### Q4.7

> [!INDICATION]
> Tracer sur un brouillon une succession de départs et d’arrivées. Associer à chaque parcours une consommation, puis une recharge à l’arrêt.

> [!INDICATION]
> Compter les consommations et les recharges pour le solde après le dernier biberonnage. Examiner aussi le solde à l’arrivée juste avant cet apport.

#### Solution

Huit allers-retours donnent seize trajets simples. Avec une recharge après chacun, en gardant la valeur exacte $E_{\mathrm{ch}}=\frac{125}{3}\ \mathrm{kWh}$,

$$E_{\mathrm{fin}}=E_0-16(E_{\mathrm{trajet}}-E_{\mathrm{ch}})$$

$$E_{\mathrm{fin}}=\left[150-16\left(47-\frac{125}{3}\right)\right]\ \mathrm{kWh}$$

$$\boxed{E_{\mathrm{fin}}\simeq 64{,}7\ \mathrm{kWh}}$$

À l’arrivée du seizième trajet, avant le dernier biberonnage, il reste **23 kWh**. Ce dernier montant est le solde de fin de journée si le véhicule rejoint le dépôt sans recharge au dernier terminus.

Après le $n$-ième trajet, à l’arrivée et avant recharge, le véhicule a bénéficié de $n-1$ recharges. Le bilan général est

$$E_{n,\mathrm{arr}}=E_0-nE_{\mathrm{trajet}}+(n-1)E_{\mathrm{ch}}$$

Pour le dernier trajet de la journée, les quinze recharges représentent exactement 625 kWh. Avec les 150 kWh du départ et une dépense cumulée de 752 kWh, le solde à l’arrivée est bien de 23 kWh.

### Q4.8

> [!INDICATION]
> Chercher à quel moment la réserve est la plus basse, compte tenu de l’écart entre consommation et recharge.

#### Solution

Les soldes à l’arrivée diminuent d’environ 5,3 kWh à chaque trajet. Le plus bas, atteint au seizième trajet avant recharge, vaut encore 23 kWh. **Les huit allers-retours sont donc réalisables avec la charge nocturne et les biberonnages prévus.**

> [!PIEGE]
> Le bon contrôle porte sur la réserve à l’arrivée avant recharge. L’énergie reçue après le dernier trajet ne peut servir qu’à un trajet ultérieur.

## Partie 5 — Le design de la borne suffit-il à sa propre stabilité ?

Un solide en équilibre a une résultante des forces nulle et une somme des moments nulle. Le bras de levier est la distance perpendiculaire entre le point de calcul du moment et la ligne d’action de la force. Une liaison peut transmettre certaines forces ou certains moments selon les mouvements qu’elle bloque.

### Q5.1

> [!INDICATION]
> Partir de l’origine et utiliser les deux coordonnées de G. Comparer aussi chaque candidat à la verticale du point A.

#### Solution

Sur le DR3, reporter l’abscisse 1 830 mm et l’ordonnée 2 090 mm à partir de $O$. **Le point correspondant est $G_1$**, à gauche de la verticale de $A$ et à une hauteur intermédiaire.

### Q5.2

> [!INDICATION]
> Additionner les masses, puis multiplier la masse totale par l’accélération de la pesanteur pour obtenir le poids en newtons. Pour le tracé, diviser ce poids par le nombre de newtons que représente un centimètre.

#### Solution

La masse totale est la somme des masses de l’enveloppe et des éléments internes.

$$P=(m_{\mathrm{enveloppe}}+m_{\mathrm{interne}})\,g$$

$$P=(144+120)\times 9{,}81\ \mathrm{N}$$

$$\boxed{P\simeq 2\,590\ \mathrm{N}}$$

Sur le DR3, tracer le vecteur poids **appliqué en $G_1$, vertical et dirigé vers le bas**. Avec $s$ l’échelle des efforts de 500 N par centimètre, sa longueur s’obtient par

$$\ell=\frac{P}{s}$$

$$\boxed{\ell\simeq 5{,}18\ \mathrm{cm}}$$

> [!PIEGE]
> L’échelle géométrique sert à représenter des distances. Pour le vecteur poids, appliquer l’échelle en newtons par centimètre donnée dans la question.

### Q5.3

> [!INDICATION]
> Projeter le centre de gravité verticalement sur l’axe horizontal et comparer les abscisses.

#### Solution

La cote demandée est l’écart entre les abscisses 2 500 mm et 1 830 mm.

$$\Delta x=x_A-x_G$$

$$\boxed{\Delta x=670\ \mathrm{mm}}$$

Sur le DR3, projeter $G_1$ sur l’axe $x$ et tracer une ligne de cote horizontale de cette projection à $A$, annotée **670 mm**.

Sur un dessin reproduit à l’échelle 1/20, les 670 mm correspondent à 33,5 mm sur le papier. La cote portée sur le dessin reste la distance réelle.

### Q5.4

> [!INDICATION]
> Considérer les effets du poids en A, point où agit le sol.

> [!INDICATION]
> Se demander si la liaison au pied doit transmettre un moment en plus d’une force.

#### Solution

Dans le repère du DR3, en prenant le sens antihoraire positif, le poids exerce en $A$ un moment de valeur

$$M_{A,z}(\vec P)=(x_A-x_G)\,P$$

$$M_{A,z}(\vec P)\simeq 1{,}74\ \mathrm{kN\,m}$$

Le sol doit exercer une force verticale vers le haut et un moment de sens opposé. **Une liaison encastrement** au pied de la borne peut transmettre ces deux actions et empêcher la rotation de la borne.

La verticale qui porte le poids passe à 0,670 m à gauche de $A$. L’équilibre suivant la verticale impose $R_{A,y}=P$. L’équilibre en rotation impose au sol d’exercer un moment horaire.

$$M^{\mathrm{sol}}_{A,z}\simeq -1{,}74\ \mathrm{kN\,m}$$

Un pivot dans le plan de l’étude laisse libre la rotation. L’encastrement la bloque et peut donc reprendre ce moment.

## Partie 6 — Le Trambus s’inscrit-il dans une démarche de développement durable ?

Une conclusion de développement durable s’appuie ici sur trois critères. Il s’agit de l’accès au service et du report modal, des effets sur l’environnement, puis du coût pour la collectivité. La justification technique du biberonnage doit relier une contrainte d’encombrement à une condition de fonctionnement.

### Q6.1

> [!INDICATION]
> Choisir un résultat des parties 1, 2 et 3 pour étayer chacun des trois volets du bilan.

> [!INDICATION]
> Reprendre la contrainte sur le toit et le bilan de recharge pour expliquer le rôle des arrêts aux terminus.

#### Solution

**Le Trambus répond aux trois dimensions du développement durable étudiées.** Les parcs relais et les correspondances favorisent l’accès au transport collectif et le report modal. L’afficheur embarqué et le poste de supervision du DT7 contribuent à l’information des voyageurs et au suivi du service. Le bus électrique réduit le bruit de motorisation et le bilan carbone par rapport au diesel. Le coût par voyageur est inférieur à celui du tramway pour la fréquentation prévue.

**Le biberonnage permet d’assurer le service avec trois batteries embarquées.** Les apports aux terminus, pendant des arrêts de cinq minutes, complètent la charge nocturne. Ils évitent d’embarquer la capacité totale nécessaire pour une journée, limitant ainsi le besoin de place et la masse des batteries sur le toit.

## Partie A — La puissance du moteur est-elle suffisante pour déplacer le véhicule dans les conditions les plus sévères ?

Le rendement d’un composant est le rapport de sa puissance utile à la puissance qu’il absorbe. Dans une chaîne de puissance, la sortie d’un bloc alimente l’entrée du suivant. Pour comparer une puissance disponible à une puissance demandée, situer les deux valeurs au même endroit dans la chaîne.

### QA.1

> [!INDICATION]
> Chercher dans le DRS1 le bloc qui change la nature de l’énergie. Repérer de quel côté se trouve chaque type de flux.

#### Solution

- **En rouge sur le DRS1** — des batteries au variateur, puis du variateur à l’entrée du moteur.
- **En vert sur le DRS1** — de la sortie du moteur à la boîte de vitesses, puis de la boîte aux essieux et roues, jusqu’au déplacement du véhicule.

Le moteur réalise la conversion de puissance électrique en puissance mécanique.

### QA.2

> [!INDICATION]
> Partir du point où les 240 kW sont inscrits et suivre les deux derniers blocs vers les roues.

#### Solution

Les rendements de la boîte de vitesses et de l’ensemble essieux-roues s’appliquent après la sortie mécanique du moteur.

$$P_{\mathrm{roues}}=P_{\mathrm{u,mot}}\,\eta_{\mathrm{bv}}\,\eta_{\mathrm{er}}$$

$$P_{\mathrm{roues}}=240\times 0{,}90\times 0{,}94\ \mathrm{kW}$$

$$\boxed{P_{\mathrm{roues}}\simeq 203\ \mathrm{kW}}$$

Reporter cette valeur en sortie du bloc « essieux et roues ».

> [!METHODE]
> Prendre le rendement de chaque bloc placé entre le point de départ du calcul et le point demandé. Les 240 kW sont mesurés à la sortie du moteur, en aval des pertes du moteur.

### QA.3

> [!INDICATION]
> Remonter depuis la puissance utile du moteur. Pour chaque bloc, exprimer la puissance absorbée à partir de la puissance utile et du rendement.

#### Solution

On remonte la chaîne à partir de la puissance utile de 240 kW, avec les rendements de 95 % pour le moteur et de 98 % pour le variateur.

$$P_{\mathrm{a,mot}}=\frac{P_{\mathrm{u,mot}}}{\eta_{\mathrm{mot}}}$$

$$\boxed{P_{\mathrm{a,mot}}\simeq 252{,}6\ \mathrm{kW}}$$

$$P_{\mathrm{batt}}=\frac{P_{\mathrm{u,mot}}}{\eta_{\mathrm{var}}\eta_{\mathrm{mot}}}$$

$$\boxed{P_{\mathrm{batt}}\simeq 257{,}8\ \mathrm{kW}}$$

Sur le DRS1, reporter environ 253 kW entre le variateur et le moteur, et environ 258 kW entre les batteries et le variateur.

Les 252,6 kW absorbés à l’entrée du moteur correspondent à la puissance de sortie du variateur. Les batteries fournissent une puissance supérieure, car le variateur a lui aussi des pertes. Les deux puissances sont à écrire sur les liaisons électriques, de part et d’autre du variateur.

### QA.4

> [!INDICATION]
> Convertir la vitesse en mètres par seconde. Relier la puissance mécanique à la force de traction et à la vitesse.

#### Solution

À 12 km/h, la vitesse vaut $\frac{12}{3{,}6}\ \mathrm{m\,s^{-1}}$. La force de traction est dans le sens du mouvement.

$$P_{\mathrm{roue,max}}=F_{\mathrm{traction}}\,v$$

$$P_{\mathrm{roue,max}}=53\,150\times\frac{12}{3{,}6}\ \mathrm{W}$$

$$\boxed{P_{\mathrm{roue,max}}\simeq 177{,}2\ \mathrm{kW}}$$

> [!PIEGE]
> Une pente de 18 % est une condition du cahier des charges. La force donnée s’applique déjà dans cette côte. Le calcul demandé est le produit de cette force par la vitesse convertie.

### QA.5

> [!INDICATION]
> Comparer au même point de la chaîne la puissance requise par la côte et la puissance fournie par la motorisation.

#### Solution

Les roues peuvent recevoir environ 203 kW, pour un besoin de 177,2 kW. La marge vaut environ **26 kW**. **La motorisation satisfait le critère de puissance pour la montée à 18 % à pleine charge et à 12 km/h.**

## Partie B — Les caractéristiques des batteries sélectionnées admettent-elles une conduite saccadée dans les conditions les plus sévères ?

L’énergie massique détermine la masse nécessaire pour stocker une énergie donnée. La puissance massique de pointe caractérise la capacité à fournir une puissance momentanée. Lors d’un freinage régénératif, la chaîne de puissance convertit une partie de l’énergie mécanique en énergie électrique. Le rendement de cette conversion s’applique à l’énergie qui lui parvient.

### QB.1

> [!INDICATION]
> Comparer les trois lignes du DTS1 à partir des quatre colonnes et consulter la notice sur la recharge rapide.

#### Solution

Le tableau du DRS2 se complète avec les données du DTS1.

| Technologie | Avantages | Inconvénients |
|---|---|---|
| Plomb-acide | Faible autodécharge, 5 % par mois. | Faible énergie massique, 30 à 50 Wh/kg. Puissance de pointe de 700 W/kg et durée de vie de 400 à 1 200 recharges. |
| Lithium-ion | Énergie massique élevée, 150 à 190 Wh/kg. Puissance de pointe de 1 500 W/kg. | Autodécharge de 10 % par mois et durée de vie de 500 à 1 000 recharges. |
| Lithium-titanate | Puissance de pointe de 3 000 W/kg, jusqu’à 30 000 recharges et aptitude à la recharge rapide à fort courant. | Énergie massique de 80 Wh/kg, inférieure à celle du lithium-ion. Autodécharge de 10 % par mois. |

### QB.2

> [!INDICATION]
> Relier les caractéristiques techniques au courant nécessaire pendant un arrêt court et à la répétition des recharges.

#### Solution

**Le lithium-titanate est adapté aux recharges partielles de cinq minutes** grâce à sa capacité à supporter des courants élevés et à sa stabilité thermique. Ses 30 000 cycles supportent la répétition des recharges et sa puissance massique de pointe élevée répond aux appels de puissance à l’accélération.

> [!PIEGE]
> L’arrêt de cinq minutes correspond à un biberonnage partiel. La recharge complète s’effectue au dépôt.

### QB.3

> [!INDICATION]
> Sur le DTS3, distinguer les portions où la vitesse est nulle, croît, reste stable ou décroît. Examiner le signe du courant pendant le freinage.

#### Solution

Sur le DTS3, la courbe de vitesse présente les phases suivantes, à reporter sur le DRS3.

| Phase | Action du véhicule |
|---|---|
| 1 | Arrêt à une station, au départ puis à l’arrivée. |
| 2 | Démarrage et accélération. |
| 3 | Déplacement à vitesse constante, voisine de 50 km/h. |
| 4 | Décélération avec récupération d’énergie jusqu’à l’arrêt. |

Sur le DTS3, le courant devient négatif en phase 4 selon la convention du tracé. La courbe de l’énergie nette consommée descend au même moment. Ces deux indices confirment que l’énergie repart vers les batteries pendant la décélération.

### QB.4

> [!INDICATION]
> Le DTS2 donne la répartition de la masse du bus en charge sur ses trois essieux. Reconstituer la masse du véhicule entier.

#### Solution

À pleine charge, la masse totale est la somme des masses maximales portées par les trois essieux du DTS2.

$$m_{\max}=m_{\mathrm{avant}}+m_{\mathrm{milieu}}+m_{\text{arrière}}$$

$$m_{\max}=(8\,200+10\,000+13\,000)\ \mathrm{kg}$$

$$\boxed{m_{\max}=31\,200\ \mathrm{kg}}$$

### QB.5

> [!INDICATION]
> Utiliser la vitesse du bus au début de la phase de freinage avec les unités du système international. Convertir ensuite l’énergie en wattheures.

#### Solution

À l’arrêt, l’énergie cinétique vaut zéro. L’énergie à restituer ou à dissiper est celle du bus au début du freinage, à $\frac{50}{3{,}6}\ \mathrm{m\,s^{-1}}$.

$$E_C=\frac12 m_{\max}v^2$$

$$E_C=\frac12\times31\,200\times\left(\frac{50}{3{,}6}\right)^2\ \mathrm{J}$$

$$\boxed{E_C\simeq 3{,}01\times10^6\ \mathrm{J}}$$

Avec $1\ \mathrm{Wh}=3\,600\ \mathrm{J}$, on obtient **environ 836 Wh**.

> [!METHODE]
> La vitesse intervient au carré. La conversion en mètres par seconde doit être faite avant le calcul, puis la conversion des joules en wattheures intervient sur l’énergie obtenue.

### QB.6

> [!INDICATION]
> Repérer les deux étapes entre l’énergie cinétique initiale et le stockage dans la batterie. Appliquer successivement la fraction transférée et le rendement.

#### Solution

En conduite souple, 93 % de l’énergie cinétique parviennent à la chaîne de puissance.

$$E_{C,\mathrm{souple}}=0{,}93\,E_C$$

$$\boxed{E_{C,\mathrm{souple}}\simeq 777\ \mathrm{Wh}}$$

La récupération vers les batteries s’effectue avec le rendement global de 78 %.

$$E_{\mathrm{elec,bat,souple}}=\eta_{\mathrm{global}}\,E_{C,\mathrm{souple}}$$

$$\boxed{E_{\mathrm{elec,bat,souple}}\simeq 606\ \mathrm{Wh}}$$

Les deux fractions se multiplient. Au total, la batterie récupère environ 72,5 % de l’énergie cinétique disponible avant le freinage souple. La part dissipée au freinage mécanique et les pertes de conversion expliquent l’écart.

> [!PIEGE]
> La part dissipée directement dans les freins a déjà été retranchée lorsqu’on applique le rendement de la chaîne. Appliquer ce rendement à la part transférée.

### QB.7

> [!INDICATION]
> Reprendre le même raisonnement, en modifiant uniquement la part de l’énergie transmise à la chaîne au freinage.

#### Solution

En conduite saccadée, la chaîne de puissance reçoit 30 % de l’énergie cinétique.

$$E_{C,\text{saccadé}}=0{,}30\,E_C$$

$$\boxed{E_{C,\text{saccadé}}\simeq 251\ \mathrm{Wh}}$$

$$E_{\text{élec, bat, saccadé}}=\eta_{\mathrm{global}}\,E_{C,\text{saccadé}}$$

$$\boxed{E_{\text{élec, bat, saccadé}}\simeq 196\ \mathrm{Wh}}$$

La part qui atteint finalement la batterie vaut 23,4 % de l’énergie cinétique. Un seul freinage saccadé rend ainsi environ 410 Wh de moins à la batterie qu’un freinage souple dans les mêmes conditions.

### QB.8

> [!INDICATION]
> Lire le DRS4 comme une courbe de l’énergie nette débitée. Retrouver le pic à partir du solde final et de la baisse pendant les décélérations.

#### Solution

En conduite souple, la dépense nette sur le trajet vaut 47 kWh après restitution de 14 kWh aux batteries. L’énergie délivrée pour la traction vaut donc

$$E_{\mathrm{traction}}=E_{\mathrm{trajet,souple}}+E_{\text{récup, souple}}$$

$$\boxed{E_{\mathrm{traction}}=61\ \mathrm{kWh}}$$

Dans la partie « conduite souple » du DRS4, reporter **61 kWh au pic**, **47 kWh au point final marqué d’une croix** et **14 kWh d’énergie récupérée** entre ces deux niveaux.

> [!METHODE]
> Sur une courbe d’énergie nette fournie par les batteries, une descente correspond à un apport lors du freinage. L’amplitude verticale de cette descente représente l’énergie récupérée.

### QB.9

> [!INDICATION]
> Sur le deuxième graphique du DRS4, conserver le pic de traction puis retrancher la récupération propre au deuxième mode de conduite.

#### Solution

Le besoin de traction reste de 61 kWh. La restitution de 4,6 kWh ramène l’énergie nette nécessaire à

$$E_{\text{trajet, saccadé}}=E_{\mathrm{traction}}-E_{\text{récup, saccadé}}$$

$$\boxed{E_{\text{trajet, saccadé}}=56{,}4\ \mathrm{kWh}}$$

Dans la partie « conduite saccadée » du DRS4, reporter **61 kWh au pic**, **56,4 kWh au point final marqué d’une croix** et **4,6 kWh d’énergie récupérée** entre les deux.

### QB.10

> [!INDICATION]
> Calculer le besoin des seize trajets avec l’énergie nette obtenue à la QB.9.

> [!INDICATION]
> Pour la réserve disponible avant l’arrivée finale, compter les recharges effectuées avant de terminer le parcours. Comparer ensuite l’effet des deux modes de conduite sur le bilan.

#### Solution

En conduite saccadée, le besoin journalier est

$$E_{\mathrm{besoin}}=16\,E_{\text{trajet, saccadé}}$$

$$E_{\mathrm{besoin}}=902{,}4\ \mathrm{kWh}$$

Seules les recharges entre deux trajets peuvent servir à terminer les seize trajets. On peut donc compter au mieux sur la charge initiale et quinze recharges de 42 kWh.

$$E_{\mathrm{dispo}}=E_0+15\,E_{\mathrm{ch}}$$

$$E_{\mathrm{dispo}}=780\ \mathrm{kWh}$$

Il manque donc **au moins 122,4 kWh** pour terminer le service. **Les seize trajets sont impossibles en conduite saccadée avec cette recharge.**

On peut **adopter une conduite souple** pour ramener l’énergie nette à 47 kWh par trajet. Les 752 kWh nécessaires laissent alors 28 kWh à l’arrivée du seizième trajet. C’est le plus faible des soldes à l’arrivée, car chaque trajet consomme 5 kWh de plus que la recharge suivante.

Au départ du dernier trajet, il reste $150-15\times 5=75\ \mathrm{kWh}$. Même en prélevant les 61 kWh de traction avant toute récupération, on conserve une réserve de 14 kWh.

Le contrôle départ par départ montre où s’arrête le service. Chaque trajet saccadé suivi d’un biberonnage diminue la réserve de 14,4 kWh. Après sept trajets et sept recharges, la réserve au départ du huitième serait

$$E_{8,\mathrm{dep}}=[150-7(56{,}4-42)]\ \mathrm{kWh}$$

$$E_{8,\mathrm{dep}}=49{,}2\ \mathrm{kWh}$$

Il faudrait 56,4 kWh pour ce huitième trajet. Avec une conduite souple, la perte sur la réserve après un trajet rechargé est ramenée à 5 kWh dans le modèle de la partie B.

## Partie C — Les caractéristiques des composants constituant les stations de recharge aux terminus permettent-elles de délivrer la puissance de charge nécessaire ?

Le système de recharge reçoit une alimentation alternative triphasée et fournit du courant continu à la batterie. Côté alternatif, la puissance apparente se compare en kVA. Côté continu, le produit de la tension par le courant donne la puissance en watts. La capacité en ampères-heures mesure la quantité d’électricité stockable à la tension de référence du modèle.

### QC.1

> [!INDICATION]
> Pour chaque modèle, repérer quel équipement est embarqué et à quels véhicules une panne peut retirer l’accès à la recharge.

#### Solution

| Solution du DTS4 | Avantage | Inconvénient |
|---|---|---|
| Pantographe embarqué | En cas de panne d’un pantographe, seul le bus équipé est concerné. | Il faut équiper chaque bus d’un mécanisme de 80 kg, ce qui augmente la masse embarquée et le coût d’installation. |
| Pantographe inversé | Le bus porte seulement un connecteur de 4 kg. | Une panne du pantographe du terminus prive tous les bus de la recharge à ce terminus. |

### QC.2

> [!INDICATION]
> Dans une flotte de huit bus, comparer la conséquence d’une panne d’un mécanisme embarqué et celle d’un mécanisme partagé.

#### Solution

Le service dépend des recharges répétées aux terminus. Avec un pantographe embarqué sur chacun des huit bus, la panne d’un pantographe affecte **un véhicule sur huit**. Les sept autres peuvent continuer à se recharger. La limitation de l’impact d’une panne justifie la solution embarquée malgré son surcoût et sa masse.

### QC.3

> [!INDICATION]
> Prendre les données nominales du DTS2, convertir les kilowattheures en wattheures puis isoler la capacité dans la formule de l’énoncé.

#### Solution

Le DTS2 indique une énergie de 150 kWh, soit 150 000 Wh, sous une tension nominale de 625 V.

$$C_{\mathrm{tot}}=\frac{E_{\mathrm{nom}}}{U_{\mathrm{nom}}}$$

$$\boxed{C_{\mathrm{tot}}=240\ \mathrm{Ah}}$$

Les trois batteries sont chacune à 625 V. Chaque batterie de 50 kWh représente 80 Ah sous cette tension. En additionnant ces capacités à tension commune, on retrouve les 240 Ah.

### QC.4

> [!INDICATION]
> Appliquer le taux de recharge maximal à la capacité totale calculée.

> [!INDICATION]
> Pour la borne, utiliser la relation entre puissance, courant et tension en continu avec la tension pendant la charge.

#### Solution

Au taux de 4C, le courant maximal théorique correspond à quatre fois la valeur de la capacité exprimée en ampères-heures.

$$I_{\mathrm{4C}}=4\,\frac{C_{\mathrm{tot}}}{1\ \mathrm{h}}$$

$$\boxed{I_{\mathrm{4C}}=960\ \mathrm{A}}$$

Avec les seules données du DTS2, on obtient à la tension nominale des batteries un courant de $500\,000/625=800\ \mathrm{A}$, inférieur à 960 A. Pour la charge, l’énoncé précise juste après la question C.4 que la borne de 500 kW délivre 700 V en courant continu.

$$I_{\mathrm{borne}}=\frac{P_{\mathrm{borne}}}{U_{\mathrm{charge}}}$$

$$\boxed{I_{\mathrm{borne}}\simeq 714\ \mathrm{A}}$$

Le courant correspond à environ 3C. **Il est inférieur à la limite de 960 A admise pour la recharge rapide.**

> [!PIEGE]
> La tension nominale sert à calculer la capacité. Pour une puissance de charge donnée, prendre la tension effective de charge pour obtenir le courant.

### QC.5

> [!INDICATION]
> Observer les symboles de l’entrée et de la sortie du bloc A2, puis identifier la nature du courant requis par les batteries.

#### Solution

Le symbole du DTS5 identifie A2 comme **un redresseur**, intégré au chargeur. Il convertit l’alimentation triphasée alternative en courant continu pour la recharge des batteries.

### QC.6

> [!INDICATION]
> Choisir les spécifications du modèle de charge rapide. Situer le couple tension-courant demandé dans les limites de sortie.

#### Solution

Le redresseur de charge rapide du DTS6 fournit une tension de **450 à 875 V en continu**, pour un courant de sortie maximal de **1 000 A** et une puissance nominale de **500 kW**.

La tension de 700 V est dans la plage et le courant nécessaire de 714 A est inférieur à 1 000 A. **Le redresseur convient pour le point de fonctionnement de la recharge rapide.**

À 700 V, un courant de 1 000 A correspondrait à 700 kW, au-dessus de la puissance nominale de l’appareil. Pour vérifier un point de fonctionnement, il faut respecter en même temps la plage de tension, la limite de courant et la puissance disponible.

### QC.7

> [!INDICATION]
> Observer le symbole de T2 et les deux tensions indiquées. Déterminer si la tension augmente ou diminue en traversant ce composant.

#### Solution

T2 est **un transformateur abaisseur triphasé**. Il ramène la tension du réseau de 15 kV à 400 V en courant alternatif pour alimenter le redresseur A2.

### QC.8

> [!INDICATION]
> Mettre côte à côte les grandeurs nominales du secondaire de T2 et celles de l’entrée d’A2, sur le même côté alternatif de l’installation.

#### Solution

| Grandeur | Sortie de T2, DTS5 | Entrée de A2, DTS6 |
|---|---|---|
| Tension | 400 V triphasés | 400 V triphasés avec neutre |
| Puissance apparente | 650 kVA | 550 kVA au maximum |

La tension triphasée correspond à celle demandée et la marge en puissance apparente est de **100 kVA**. **T2 convient sur ces deux critères.** Le raccordement doit fournir le neutre précisé par la fiche d’A2.

> [!METHODE]
> Pour dimensionner l’alimentation en amont, comparer les puissances apparentes côté alternatif. Les 500 kW sont spécifiés côté continu, à la sortie du redresseur.

## Bilan

Les décisions du sujet se justifient chacune avec un résultat chiffré. L’empreinte sur le cycle de vie diminue d’environ 1 139 tonnes d’équivalent CO₂ par rapport au diesel. Le graphique économique est favorable au Trambus pour les quelque 22 000 voyageurs quotidiens prévus. Le bus dispose d’environ 203 kW aux roues alors que la montée étudiée en exige environ 177 kW.

Pour refaire les questions de dimensionnement, retenir trois démarches.

- **Suivre un transfert d’énergie.** Placer les grandeurs sur la chaîne. En traction, appliquer les rendements successifs. Au freinage, tenir compte de la part d’énergie envoyée vers la chaîne avant d’appliquer son rendement.
- **Faire un bilan par événement.** Suivre la batterie à chaque arrivée et après chaque recharge. Avec les 47 kWh du trajet de référence, les recharges prévues permettent de tenir la journée. La récupération plus faible en conduite saccadée augmente suffisamment le besoin net pour empêcher le service complet.
- **Vérifier une interface ou une liaison.** Pour la borne au sol, relever la ligne d’action du poids, calculer le moment et choisir une liaison qui le reprend. Pour la recharge, vérifier le point de fonctionnement en continu, puis la tension et la puissance apparente disponibles côté alternatif.

À revoir pour un autre sujet de ce type, les conversions entre joules, wattheures et kilowattheures, le calcul d’un moment avec un bras de levier, la lecture d’un graphique à deux courbes et l’usage du rendement dans les deux sens d’un calcul de puissance.
