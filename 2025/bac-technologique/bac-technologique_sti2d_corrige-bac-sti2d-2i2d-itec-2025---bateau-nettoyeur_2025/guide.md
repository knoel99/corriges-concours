# Bac technologique STI2D — 2I2D ITEC 2025 · Le bateau nettoyeur des mers · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/133df8a10591949d0bdb424da51abeff981fe70c#diff-debeb832a5d08202c58ca2452ba66f641a0d15a97e241cfb82b092fb1b0a3b1f) |

## Présentation du sujet

Le **Manta** collecte les déchets plastiques en mer, en transforme une partie en énergie et accueille des visiteurs et des chercheurs. Deux questions traversent l’étude. À quelle échelle un tel bateau peut-il agir sur la pollution des océans ? Quelles limites sa conception impose-t-elle à son utilisation ?

L’épreuve dure **4 h**. Les deux parties sont indépendantes et se traitent sur des copies séparées. Il faut rendre les documents réponses. La calculatrice en mode examen ou de type collège est autorisée.

| Partie | Temps indicatif | Travail à organiser |
|---|---:|---|
| Commune, 12 points, 20 questions | 2 h 30 | Justifier les missions du navire, calculer les flux de déchets, établir un bilan énergétique et financier, puis comparer des matériaux. |
| Spécifique ITEC, 8 points, 12 questions | 1 h 30 | Isoler les éléments de la grue, tracer un triangle des forces, choisir un vérin et interpréter une simulation de flexion. |

Les questions Q1.1, Q2.1 et Q4.1 se traitent directement avec les documents techniques (DT). Les principales difficultés viennent des changements de durée dans les bilans et des changements de solide en statique. Garder du temps pour les tracés sur les documents réponses (DR). En cas de blocage sur le triangle, on peut reprendre à QA.6 avec l’effort donné.

## Partie commune (12 points)

Pour chaque bilan, repérer le système étudié, la durée et l’unité demandée. Sur une même journée, la durée du traitement diffère de celle de la collecte.

## Partie 1 — Comment agir durablement sur la dépollution des océans ?

Il s’agit d’évaluer l’intérêt du projet à partir des dommages dus au plastique et de l’ordre de grandeur de la collecte.

**Rappel de cours.** Les trois piliers du développement durable concernent la viabilité économique, les conditions de vie des populations et la préservation de l’environnement. Une exigence fonctionnelle décrit un service que le système doit rendre.

### Q1.1

> [!INDICATION]
> Répartir les conséquences citées dans le DT1 selon ce qui est touché. Chercher deux exemples distincts dans chaque famille.

> [!INDICATION]
> Pour les chiffres économiques, vérifier la devise et distinguer les secteurs professionnels des acteurs qui financeront la gestion future des déchets.

#### Solution

| Pilier | Premier argument du DT1 | Deuxième argument du DT1 |
|---|---|---|
| **Économique** | La pêche et le tourisme subissent des pertes estimées à 13 milliards d’euros. | D’ici à 2040, les entreprises et les pouvoirs publics pourraient encourir un risque annuel de 670 milliards de dollars américains pour gérer ces déchets. |
| **Social** | Une personne ingère ou inhale environ 121 000 microparticules de plastique par an, avec des effets encore mal connus sur la santé. | Dans les communautés disposant de peu de moyens, cette pollution menace l’accès à l’eau potable et rend la lutte contre les maladies plus difficile. |
| **Environnemental** | La pollution plastique affecte 3 800 espèces. | Elle cause la mort d’environ 1,5 million d’animaux chaque année. |

Ces données justifient à la fois la récupération de déchets déjà présents en mer et les actions de prévention du Manta.

### Q1.2

> [!INDICATION]
> Ramener les rejets et l’objectif de collecte à la même période avant de calculer une proportion.

> [!INDICATION]
> Combien y a-t-il de minutes dans une année de 365 jours ? Pour le pourcentage, placer au dénominateur la masse qui représenterait 100 %.

#### Solution

Le débit massique $q_m$ indique la masse rejetée par unité de temps. Comme il est exprimé en tonnes par minute, on compte les minutes de l’année.

$$\Delta t=365\times 24\times 60\ \mathrm{min}$$

On obtient 525 600 minutes. À raison de 17 tonnes par minute, la masse annuelle vaut $M_{\mathrm{rejets}}=q_m\,\Delta t$.

$$\boxed{17\times525\,600\ \mathrm{t}=8\,935\,200\ \mathrm{t}}$$

Le Manta vise une collecte de 500 t sur la même période. La fraction correspondante vaut $p=M_{\mathrm{collecte}}/M_{\mathrm{rejets}}$.

$$p=\frac{500}{8\,935\,200}$$

$$\boxed{p\approx 0{,}0056\,\%}$$

> [!PIEGE]
> Pour passer de la fraction à la valeur en pourcentage, multiplier par 100 avant d’arrondir. L’arrondi au centième de pour cent est trop grossier ici. La comparaison porte sur les nouveaux rejets d’une année. Le stock déjà présent en mer reste inconnu.

### Q1.3

> [!INDICATION]
> Suivre les branches du DT2 qui restent une fois écartés la collecte et le traitement. Relier les lieux d’accueil prévus à bord aux personnes qui les utilisent.

#### Solution

Le DT2 précise que le navire doit **informer et sensibiliser les populations**. Il reçoit du public à quai pour des conférences et des activités pédagogiques. Il doit également pouvoir **naviguer en haute mer** en consommant peu d’énergie et **limiter son empreinte carbone** en utilisant le vent pour sa propulsion et en produisant l’électricité de ses équipements.

La mise en situation mentionne aussi l’**accueil de scientifiques**. Le laboratoire représenté dans le DT3 leur permet d’étudier les déchets. Leurs missions consistent à localiser les nappes, à quantifier les déchets et à en déterminer la composition.

> [!METHODE]
> Dans un diagramme d’exigences, lire le verbe qui exprime le service attendu. Dans le diagramme de définition des blocs, chercher le moyen associé. Ici, la salle de conférence est le moyen qui permet d’informer le public.

### Q1.4

> [!INDICATION]
> Distinguer ce que la masse retirée change dès aujourd’hui de ce que les autres missions peuvent changer à plus long terme.

#### Solution

**L’effet direct est localisé.** En ciblant une zone côtière polluée, le Manta peut en retirer de gros débris et des plastiques flottants. À l’échelle mondiale, son objectif ne représente qu’environ 0,0056 % des rejets annuels. À lui seul, le bateau ne peut donc pas compenser les apports de plastique.

**Les autres missions élargissent la portée du projet.** Les scientifiques peuvent repérer les zones à traiter en priorité. Les actions pédagogiques et la diffusion de solutions de gestion des déchets peuvent contribuer à réduire les rejets futurs.

## Partie 2 — En quoi les 4 modes de collecte permettent une récupération suffisante des déchets ?

Les deux premiers calculs concernent uniquement les filets de surface. On examine ensuite la collecte de tout le navire pour vérifier que l’unité de conversion peut traiter les déchets au fur et à mesure.

**Rappel de cours.** Une surface balayée par heure s’obtient en multipliant la largeur de la bande par la distance parcourue en une heure. En multipliant la densité surfacique de déchets par cette surface horaire, on obtient un débit massique. Les unités de surface se simplifient dans le produit $(\mathrm{kg/km^2})\times(\mathrm{km^2/h})$.

### Q2.1

> [!INDICATION]
> Dans le DT4, repérer où chaque dispositif travaille et ce qu’il peut récupérer. Compter les types de dispositifs indépendamment du nombre d’exemplaires.

#### Solution

| Moyen de collecte | Utilisation |
|---|---|
| **Tapis roulants inclinés** | Récupérer les déchets qui passent entre les deux coques, sous la plateforme. |
| **Filets de surface** | Balayer une large bande à l’arrière du Manta et intercepter les déchets flottants jusqu’à 1 m de profondeur. |
| **Grue** | Sortir de l’eau les débris trop volumineux pour les autres dispositifs. |
| **Deux bateaux Mobula** | Récupérer des déchets et des hydrocarbures dans les zones étroites ou peu profondes où le Manta manœuvre difficilement. |

Les deux Mobula assurent la même fonction et comptent ensemble pour un mode de collecte.

### Q2.2

> [!INDICATION]
> Se représenter le rectangle parcouru par les filets en une heure. Les deux côtés de ce rectangle doivent être exprimés dans la même unité.

#### Solution

Le facteur de conversion $k$ fourni est de 1,857 km/h pour un nœud. Si $V_n$ est la vitesse en nœuds, la vitesse en km/h vaut $V_C=k V_n$.

$$2{,}5\times 1{,}857\ \mathrm{km\,h^{-1}}=4{,}6425\ \mathrm{km\,h^{-1}}$$

On retient donc une vitesse de collecte d’environ **4,64 km/h**. Le DT3 donne une envergure de 58 m, soit $L_m=0{,}058\ \mathrm{km}$. Le débit de surface vaut

$$S_R=L_m V_C.$$

$$S_R=0{,}058\times 4{,}6425\ \mathrm{km^2\,h^{-1}}$$

$$\boxed{S_R\approx 0{,}269\ \mathrm{km^2\,h^{-1}}}$$

> [!PIEGE]
> La profondeur d’immersion du filet sert à décrire ce qu’il peut capturer. L’introduire dans le calcul donnerait un volume balayé alors que la densité des déchets est fournie par unité de surface.

### Q2.3

> [!INDICATION]
> Calculer la masse présente sur la surface ratissée en une heure. Pour le passage à la journée, repérer dans le DT4 combien d’heures les filets travaillent réellement.

#### Solution

La masse sur une surface $S$ est $\sigma_d S$. Sur la durée $\Delta t$, le système balaie une surface $S_R\,\Delta t$. On a donc

$$M=\sigma_d S_R\,\Delta t.$$

Avec la densité de 250 kg par km² et le débit de surface arrondi à trois décimales, la récolte en une heure est

$$250\times 0{,}269\times 1\ \mathrm{kg}=67{,}25\ \mathrm{kg}.$$

Les filets rapportent ainsi **environ 67,3 kg par heure**. Le DT4 prévoit 20 heures de fonctionnement par jour.

$$M_j=20\,M_h$$

$$20\times 67{,}25\ \mathrm{kg}=1\,345\ \mathrm{kg}$$

$$\boxed{M_j=1{,}345\ \mathrm{t}}$$

Si l’on a conservé $S_R=0{,}269265\ \mathrm{km^2\,h^{-1}}$, on obtient 67,31625 kg en une heure et 1,346325 t dans la journée. Les deux calculs conduisent à **environ 1,35 t par jour**.

### Q2.4

> [!INDICATION]
> Chercher la durée de fonctionnement de l’unité de conversion dans le paragraphe qui suit Q2.3. Repérer aussi quelle masse regroupe les quatre moyens de collecte.

> [!INDICATION]
> Partir de l’axe des durées du DR1 et rejoindre la droite. Sur quel axe faut-il ensuite projeter le point obtenu ?

#### Solution

Pour tenir compte de la maintenance, l’unité traite les déchets pendant **22 h par jour**. Sur le DR1, on effectue le tracé suivant.

1. Repérer 22 h sur l’axe horizontal et tracer la verticale jusqu’à la droite bleue.
2. À partir de l’intersection, tracer l’horizontale vers l’axe des masses. Laisser ces deux traits visibles.
3. Lire l’ordonnée, soit **environ 1,75 t**.

La collecte de l’ensemble du bateau est estimée à 1,70 t par jour. La marge est la différence entre capacité et masse collectée.

$$\Delta M=M_{\mathrm{traitable}}-M_{\mathrm{tdr}}$$

$$\Delta M\approx 0{,}05\ \mathrm{t}$$

**La conversion peut absorber la collecte journalière**, avec environ 50 kg de marge.

> [!METHODE]
> Inscrire la fonction à côté de chaque durée. Pendant une même journée, les filets opèrent 20 h et l’unité de conversion 22 h. Les masses obtenues à la fin de la journée sont alors directement comparables.

### Q2.5

> [!INDICATION]
> Repérer le nombre de jours de collecte dans le dernier paragraphe du DT4. Pour calculer la récolte annuelle, retenir le débit journalier effectivement collecté par tous les moyens.

#### Solution

L’unité peut traiter chaque jour les 1,70 t apportées par les quatre dispositifs. La masse récoltée pendant les $N$ jours de collecte est

$$M_{\mathrm{tot}}=N M_{\mathrm{tdr}}.$$

Pour les 300 jours annoncés,

$$\boxed{300\times 1{,}70\ \mathrm{t}=510\ \mathrm{t}}$$

Le navire peut donc dépasser de 10 t l’objectif annuel de 500 t. **L’objectif est réalisable dans les conditions retenues.**

> [!PIEGE]
> En multipliant la capacité de 1,75 t par 300, on obtiendrait la masse maximale que l’unité pourrait traiter si elle était alimentée à pleine capacité. Le bateau lui apporte moins de déchets.

## Partie 3 — Comment quantifier et qualifier la rentabilité des équipements de production d’énergie renouvelable sur le Manta ?

Le DR2 sert à additionner les énergies produites pendant un transit de 21 jours. On calcule ensuite la quantité de fioul que l’on peut éviter d’acheter et le délai nécessaire pour récupérer l’investissement.

**Rappel de cours.** Pour une puissance moyenne $P$ sur une durée $t$, l’énergie vaut $E=Pt$. Avec des kilowatts et des heures, on obtient des kilowattheures. Une disponibilité de $a$ pour cent revient à utiliser la fraction $a/100$ de la puissance maximale.

### Q3.1

> [!INDICATION]
> Pour les panneaux, identifier la période de la journée pendant laquelle la puissance moyenne annoncée est disponible.

#### Solution

Le sujet donne une puissance photovoltaïque moyenne de 110 kW pendant les 6 heures d’ensoleillement de la journée type. L’énergie journalière se calcule sur cette durée.

$$E_{\mathrm{PV},j}=P_{\mathrm{moy}}\,t_{\mathrm{soleil}}$$

$$\boxed{110\ \mathrm{kW}\times 6\ \mathrm{h}=660\ \mathrm{kWh}}$$

> [!PIEGE]
> Le kW caractérise la puissance de l’installation. Le produit par une durée en heures donne une énergie en kWh. C’est cette dernière grandeur que l’on peut additionner d’une journée à l’autre.

### Q3.2

> [!INDICATION]
> Compter les journées types pendant le transit. Quelle durée a déjà été prise en compte dans le résultat précédent ?

#### Solution

L’énergie photovoltaïque du transit est le produit du nombre $N_j$ de journées par l’énergie d’une journée.

$$E_{\mathrm{PV}}=N_j E_{\mathrm{PV},j}$$

$$\boxed{21\times 660\ \mathrm{kWh}=13\,860\ \mathrm{kWh}}$$

On inscrit **13 860 kWh** dans la colonne de droite de la ligne « Panneaux photovoltaïques ». Les 6 h de soleil sont déjà comprises dans le résultat journalier. Les cases grisées de cette ligne restent libres.

### Q3.3

> [!INDICATION]
> Examiner les blocs de production du DT3 et rapprocher leurs noms des lignes déjà remplies dans le DR2. Le mot « total » à côté d’une puissance est important.

#### Solution

La ligne des panneaux est identifiée et celle de l’unité de valorisation est préremplie. On complète les deux autres lignes avec les valeurs du diagramme.

| Équipement embarqué | Puissance maximale de l’ensemble | Disponibilité |
|---|---:|---:|
| **Éoliennes à axe vertical** | 12 kW | 25 % |
| **Hydrogénérateurs** | 160 kW | 83 % |

Le DT3 fournit directement les 12 kW cumulés des deux éoliennes, soit deux fois 6 kW dans le DR2. La batterie sert au stockage. L’énergie qu’elle restitue a déjà été comptée à la production.

### Q3.4

> [!INDICATION]
> Écrire le rapport qui définit le taux de disponibilité. Isoler la puissance recherchée et vérifier qu’elle reste inférieure ou égale au maximum de la ligne.

#### Solution

Si $a$ désigne la valeur en pourcentage du taux de disponibilité, sa définition s’écrit

$$a=100\,\frac{P_{\mathrm{disp}}}{P_{\max}}.$$

On en tire la relation

$$P_{\mathrm{disp}}=P_{\max}\,\frac{a}{100}.$$

Pour les éoliennes,

$$\boxed{12\times 0{,}25\ \mathrm{kW}=3\ \mathrm{kW}}$$

Pour les hydrogénérateurs,

$$\boxed{160\times 0{,}83\ \mathrm{kW}=132{,}8\ \mathrm{kW}}$$

Le DR2 arrondit la seconde puissance à **133 kW**. Pendant un transit à la voile, l’unité de valorisation a une disponibilité nulle et fournit **0 kW**, même si sa puissance maximale atteint 57 kW.

### Q3.5

> [!INDICATION]
> Calculer la durée totale de navigation. Pour chaque ligne du tableau, décider si cette durée s’applique ou si une autre durée a déjà servi au calcul.

> [!INDICATION]
> Vérifier que le taux de disponibilité n’intervient qu’une fois, puis additionner les résultats de la dernière colonne.

#### Solution

La durée de navigation vaut $t_{\mathrm{nav}}=N_j t_j$.

$$21\times 20\ \mathrm{h}=420\ \mathrm{h}$$

Les éoliennes et les hydrogénérateurs fournissent leur puissance disponible sur ces 420 h. Les panneaux ont bénéficié de 6 h de soleil par jour. On remplit le DR2 avec $E_i=P_{\mathrm{disp},i}\,t_i$ et l’arrondi de Q3.4 pour la puissance des hydrogénérateurs.

| Équipement | Maximum (kW) | Disponibilité | Puissance disponible (kW) | Calcul en kWh | Énergie (kWh) |
|---|---:|---:|---:|---:|---:|
| Panneaux photovoltaïques | — | — | — | $110\times 6\times 21$ | 13 860 |
| Éoliennes | 12 | 25 % | 3 | $3\times 420$ | 1 260 |
| Hydrogénérateurs | 160 | 83 % | 133 | $133\times 420$ | 55 860 |
| Unité de valorisation | 57 | 0 % | 0 | $0\times 420$ | 0 |

Les tirets correspondent aux cases grisées du DR2. La somme des productions donne

$$E_{\mathrm{DR2}}=(13\,860+1\,260+55\,860+0)\ \mathrm{kWh}.$$

$$\boxed{E_{\mathrm{DR2}}=70\,980\ \mathrm{kWh}}$$

**Contrôle de l’arrondi.** Avec 132,8 kW, les hydrogénérateurs produisent 55 776 kWh et la somme vaut **70 896 kWh**. L’écart de 84 kWh correspond aux 0,2 kW d’arrondi pendant 420 h. Dans les deux cas, on trouve environ 71 MWh.

### Q3.6

> [!INDICATION]
> Imaginer que les générateurs diesel assurent seuls la propulsion. Quelle énergie doivent-ils produire ? Utiliser ensuite la consommation spécifique pour passer de l’énergie à une masse.

> [!INDICATION]
> Le prix est donné par tonne et la consommation par kilowattheure. Écrire les conversions avant la multiplication finale.

#### Solution

Le besoin global de 110 MWh représente **110 000 kWh**. Pour chaque kilowattheure produit, les générateurs consomment en moyenne 215 g de fioul. En notant $c$ cette consommation spécifique, la masse nécessaire vaut

$$m_f=E_{\mathrm{gl}}c.$$

$$110\,000\times 215\ \mathrm{g}=23\,650\,000\ \mathrm{g}$$

Une tonne contient un million de grammes. Il faut donc 23,65 t de fioul. Le montant à payer au prix $C_f$ de 1 000 € par tonne est $D=m_f C_f$.

$$\boxed{23{,}65\times 1\,000\ \text{euros}=23\,650\ \text{euros}}$$

> [!METHODE]
> Si plusieurs questions demandent un coût de production, calculer le coût unitaire. Ici, 1 000 € la tonne correspondent à 0,001 € le gramme. À raison de 215 g par kWh, le fioul revient à **0,215 € par kWh** produit.

### Q3.7

> [!INDICATION]
> Relire la donnée introduite juste après Q3.6. Pour calculer un taux de couverture, quelle énergie représente l’ensemble du besoin ?

#### Solution

L’énoncé fixe pour cette nouvelle comparaison **une production embarquée de 72 MWh**. Cette donnée prend le relais du calcul du DR2. Les deux énergies étant exprimées en MWh, on peut former directement leur rapport.

$$p=\frac{E_{\mathrm{emb}}}{E_{\mathrm{gl}}}$$

$$\boxed{p=\frac{72}{110}\times 100\,\%\approx 65{,}5\,\%}$$

La part fournie par les équipements embarqués est supérieure à 40 % et inférieure à 75 %. **Le transit étudié est compatible avec l’annonce initiale.** Le complément à fournir représente 38 MWh.

### Q3.8

> [!INDICATION]
> Pour calculer une économie, se demander combien de kilowattheures les groupes diesel auraient dû produire en plus sans les équipements embarqués.

#### Solution

Les 72 MWh fournis à bord évitent de produire 72 000 kWh à partir de fioul. La masse correspondante est $m_{\text{économisée}}=E_{\mathrm{emb}}c$.

$$72\,000\times 215\ \mathrm{g}=15\,480\,000\ \mathrm{g}$$

Cela représente 15,48 t. L’économie est $G=m_{\text{économisée}}C_f$.

$$\boxed{15{,}48\times 1\,000\ \text{euros}=15\,480\ \text{euros}}$$

**Vérification par différence.** Pour les 38 000 kWh restant à produire au diesel, la dépense est de 8 170 € au tarif de 0,215 € par kWh. La différence avec les 23 650 € de Q3.6 redonne bien 15 480 €.

### Q3.9

> [!INDICATION]
> Diviser le coût initial par l’économie d’un transit. Identifier l’unité du quotient avant de passer aux années.

> [!INDICATION]
> Conserver le quotient non arrondi pour convertir la durée. Puis repérer dans la grille de l’énoncé l’intervalle auquel appartient le résultat.

#### Solution

**Rappel de cours.** Le temps de retour simple est la durée nécessaire pour que les économies cumulées compensent le coût initial. On suppose ici que chaque transit procure la même économie de fioul.

L’investissement $K$ de 690 k€ vaut 690 000 €. Le nombre de transits équivalents est $n=K/G$.

$$\frac{690\,000}{15\,480}\approx 44{,}57$$

Chaque transit représente 21 jours de navigation à raison de 20 h par jour. En supposant les transits enchaînés sans interruption, le délai exprimé en années vaut

$$T=\frac{21}{365}\,\frac{K}{G}.$$

On trouve environ 936 jours, soit

$$\boxed{T\approx 2{,}56\ \mathrm{ans}}$$

La grille classe le projet comme validé en dessous de 2 ans, discutable entre 2 et 3 ans et rejeté au-delà de 3 ans. **Le projet est donc « discutable » avec les investisseurs.** Les éventuelles immobilisations prolongeraient le délai calendaire.

> [!PIEGE]
> Le seuil est franchi pendant le 45e transit. Compter 45 transits entiers donnerait 945 jours, durée nécessaire pour terminer le dernier transit. Pour dater le franchissement du seuil, on garde la fraction de transit.

## Partie 4 — Comment choisir les matériaux les plus adéquats pour la construction de la coque ?

La grille du DR3 attribue le même poids aux cinq critères. Il faut traduire chaque caractéristique du DT5 en avantage ou en inconvénient pour la coque du Manta.

### Q4.1

> [!INDICATION]
> Utiliser la ligne du bois comme exemple. Pour chaque colonne, décider si le constructeur cherche à augmenter ou à diminuer la grandeur décrite.

> [!INDICATION]
> Relire séparément les deux premières rubriques de la fiche de l’acier. Vérifier aussi le signe donné à la masse des matériaux légers.

#### Solution

Une résistance élevée aux chocs, une grande capacité de charge et une bonne recyclabilité sont favorables. Pour la masse et les besoins d’entretien, une valeur faible est préférable. On attribue $+1$ à un avantage et $-1$ à un inconvénient.

| Matériau | Résistance aux chocs | Entretien | Capacité de charge | Recyclabilité | Masse | Total |
|---|---:|---:|---:|---:|---:|---:|
| Bois | −1 | −1 | −1 | +1 | +1 | **−1** |
| Fibre de verre | −1 | −1 | −1 | −1 | +1 | **−3** |
| Aluminium | −1 | −1 | −1 | +1 | +1 | **−1** |
| Acier | +1 | −1 | +1 | +1 | −1 | **+1** |

Le bois et l’aluminium cumulent deux avantages sur cinq. Pour la fibre de verre, seule la faible masse est favorable. L’acier réunit trois avantages, d’où un total de $3-2=1$.

**Lecture de la ligne de l’acier.** Le DR3 déjà rempli indique −1 en résistance aux chocs et +1 en entretien. La fiche DT5 décrit pourtant une très forte résistance aux impacts et un entretien exigeant lié à la corrosion. Le tableau ci-dessus applique donc les signes **+1 puis −1**, ce qui conserve le même total.

### Q4.2

> [!INDICATION]
> Comparer les totaux, puis vérifier que les points forts du matériau retenu répondent à l’usage réel de la coque, en particulier lorsque le bateau transporte ses annexes.

#### Solution

**On choisit l’acier**, seul matériau ayant un total positif, avec +1. D’après le DT5, sa résistance aux chocs convient à la navigation le long des côtes. Sa capacité de charge permet d’embarquer les deux Mobula et de supporter le filet chargé. Il est également facile à recycler.

En contrepartie, sa masse volumique augmente la masse de la coque et il faut surveiller la corrosion. Ces deux inconvénients sont bien pris en compte dans le score.

## Partie spécifique (8 points) — Innovation technologique et éco-conception

La grue arrière remonte notamment les filets chargés. On étudie d’abord l’effort à fournir pour soutenir le bras, puis la capacité de ce bras à résister à la charge. Ces deux vérifications portent sur des composants différents.

## Partie A — Comment choisir le vérin de levage de la grue ?

Le socle (0) porte le bras télescopique (1) en A. Le vérin, composé du corps (2) et de la tige (3), est articulé en B sur le socle et en C sur le bras. L’étude est plane, les liaisons sont parfaites et le poids propre des pièces 1, 2 et 3 est négligé.

**Rappel de cours.** Pour dresser le bilan des actions mécaniques extérieures (BAME), isoler un système puis recenser les actions exercées par ce qui reste à l’extérieur. En équilibre, les forces se compensent et la somme de leurs moments en un même point est nulle.

### QA.1

> [!INDICATION]
> Entourer mentalement le corps et la tige d’une même frontière. Quelles liaisons traversent cette frontière ?

> [!INDICATION]
> Utiliser le cas d’un solide en équilibre soumis à deux forces. Pour choisir leur sens, se demander comment le vérin soutient le bras chargé.

#### Solution

En isolant le vérin entier $(2+3)$, on considère les efforts entre le corps et la tige comme internes. Il reste l’action du socle en B et celle du bras en C.

Pour que le moment résultant en B soit nul, la force exercée en C doit passer par B. Les deux forces ont donc pour support $(BC)$. Comme leur somme est nulle, leurs normes sont égales et leurs sens opposés. Le vérin pousse sur le bras pour contrer la descente de la charge. En retour, le bras comprime le vérin.

| Action extérieure sur le vérin (DRS1) | Point | Direction | Sens | Norme donnée |
|---|:---:|:---:|---|---:|
| $\vec B_{0\to(2+3)}$ | B | $(BC)$ | de B vers C | **437 500 N** |
| $\vec C_{1\to(2+3)}$ | C | $(BC)$ | de C vers B | **437 500 N** |

> [!METHODE]
> Sur le dessin d’un vérin comprimé, les deux flèches qui représentent les actions extérieures pointent l’une vers l’autre. La direction décrit la droite support et le sens précise l’orientation de chaque flèche sur cette droite.

### QA.2

> [!INDICATION]
> Convertir la masse en kilogrammes, puis appliquer la relation entre masse et poids avec la valeur de la pesanteur imposée dans le sujet.

> [!INDICATION]
> Pour obtenir la longueur sur le DRS3, diviser la norme en newtons par la force représentée par un centimètre.

#### Solution

Le filet chargé a une masse de 10 t, soit 10 000 kg. À l’équilibre, il exerce sur le bras une force verticale descendante dont la norme vaut

$$P=\lVert\vec P_{\mathrm{charge}\to 1}\rVert.$$

Avec $P=mg$ et une accélération de la pesanteur de 10 m par seconde carrée,

$$\boxed{10\,000\times 10\ \mathrm{N}=100\,000\ \mathrm{N}}$$

Pour l’échelle $k$ de 25 000 N par centimètre, la longueur vaut $\ell_P=P/k$.

$$\ell_P=\frac{100\,000}{25\,000}\ \mathrm{cm}$$

**Sur le DRS3, tracer depuis D une flèche verticale de 4 cm dirigée vers le bas.** L’origine de cette flèche est le point d’accrochage du filet.

### QA.3

> [!INDICATION]
> Isoler maintenant le bras. Pour l’action en C, comparer les indices du vecteur demandé à ceux du vecteur étudié sur le vérin.

> [!INDICATION]
> Prolonger les deux supports déjà connus jusqu’à leur intersection. Que dit l’équilibre d’un solide soumis à trois forces coplanaires non parallèles sur le troisième support ?

#### Solution

En C, le bras pousse sur le vérin et le vérin pousse sur le bras. Le principe des actions réciproques donne

$$\vec C_{(2+3)\to 1}=-\vec C_{1\to(2+3)}.$$

L’effort sur le bras est donc orienté de B vers C. Sa norme est déjà connue grâce au DRS1. Le poids de la charge passe par D et suit la verticale.

On prolonge $(BC)$ jusqu’à la verticale passant par D. On nomme **I** leur point de rencontre. Les deux forces ont un moment nul en I. Pour que la somme des moments soit nulle, la force exercée par le socle en A doit elle aussi passer par I. Comme le vérin pousse vers la gauche et que le poids est vertical, la réaction du socle est orientée vers la droite, de A vers I.

| Action extérieure sur le bras (DRS2) | Point | Direction | Sens | Norme à ce stade |
|---|:---:|:---:|---|---:|
| Vérin $\vec C_{(2+3)\to 1}$ | C | $(BC)$ | de B vers C | 437 500 N |
| Socle $\vec A_{0\to 1}$ | A | $(AI)$ | de A vers I | À lire sur le triangle |
| Charge $\vec P_{\mathrm{charge}\to 1}$ | D | $(DI)$ | de D vers I | 100 000 N |

> [!PIEGE]
> Le point C est commun aux deux bilans. Quand on passe du vérin au bras, la droite support et la norme restent identiques, mais le sens de la force s’inverse.

### QA.4

> [!INDICATION]
> Distinguer le dessin du bras et la zone de construction du triangle. Quelles caractéristiques d’un vecteur faut-il conserver pour le recopier ?

#### Solution

Dans la zone de construction du DRS3, partir de **E** et dessiner **une flèche verticale de 4 cm vers le bas**. On appelle F la pointe de cette flèche. Le vecteur allant de E vers F représente la même charge de 100 000 N que celui de QA.2.

E sert d’origine au triangle des forces. Le point d’application mécanique de la charge reste D, ce qui importe pour l’étude des moments.

### QA.5

> [!INDICATION]
> En équilibre, des vecteurs forces placés bout à bout forment un polygone fermé. Utiliser le premier côté construit en QA.4 et les directions du DRS2.

> [!INDICATION]
> Pour que la flèche du vérin revienne au point de départ, faire passer une parallèle à son axe par ce point. Quel support faut-il alors reporter par F ?

#### Solution

L’équilibre en translation du bras s’écrit

$$\vec P_{\mathrm{charge}\to 1}+\vec A_{0\to 1}+\vec C_{(2+3)\to 1}=\vec 0.$$

Pour construire le triangle, on procède en trois étapes.

1. Par F, extrémité du vecteur poids, suivre la parallèle à $(AI)$ vers le bas et la droite.
2. Par E, suivre la parallèle à $(BC)$. Nommer G le point où cette droite coupe la précédente.
3. Orienter le segment de F vers G pour la réaction du socle, puis de G vers E pour l’action du vérin. On revient bien au point de départ.

Avec le facteur d’échelle $k$, chaque force a pour norme $k\ell$ pour une longueur $\ell$ en centimètres. On mesure les longueurs sur le triangle du DRS3, puis on reporte les normes dans le DRS2.

| Parcours | Force | Longueur sur le DRS3 | Calcul en N | Norme à reporter dans le DRS2 |
|---|---|---:|---:|---:|
| E vers F | Charge | 4 cm | $4\times25\,000$ | 100 000 N |
| F vers G | Socle en A | ≈ 14,1 cm | $14{,}1\times25\,000$ | **≈ 352 500 N** |
| G vers E | Vérin en C | ≈ 17,5 cm | $17{,}5\times25\,000$ | **≈ 437 500 N** |

La valeur en C concorde avec le DRS1. Le vérin agit près de l’articulation A, alors que la charge est suspendue loin de cette articulation. Son bras de levier plus court explique pourquoi l’effort à fournir est supérieur au poids de la charge.

> [!METHODE]
> Contrôler indépendamment les directions et les grandeurs. Sur le dessin de la grue, les trois droites d’action doivent se rencontrer en I. Sur le triangle, les trois flèches se suivent sans interruption et la dernière se termine en E.

### QA.6

> [!INDICATION]
> Repérer les deux données du paragraphe qui suit QA.5. Isoler la surface dans la relation entre la poussée et la pression.

#### Solution

Le calcul hydraulique porte sur le cas donné pour le levage. La poussée est de **425 000 N** et la pression dans la chambre de **21,14 MPa**. Les 437 500 N proviennent du bilan graphique précédent.

**Rappel de cours.** Une pression uniforme $p$ sur une surface plane $S$ donne une force normale de norme $F=pS$. Comme $1\ \mathrm{MPa}=1\ \mathrm{N\,mm^{-2}}$, on divise la force en newtons par la pression en MPa pour obtenir la section en mm².

$$S_{\mathrm{piston}}=\frac{F}{p}$$

$$S_{\mathrm{piston}}=\frac{425\,000}{21{,}14}\ \mathrm{mm^2}$$

$$\boxed{S_{\mathrm{piston}}\approx 20\,104{,}07\ \mathrm{mm^2}}$$

> [!PIEGE]
> Une conversion de la pression en pascals conduit à une aire en mètres carrés. Pour la comparer au catalogue, il faudrait alors la multiplier par un million.

### QA.7

> [!INDICATION]
> Écrire l’aire du disque en fonction du rayon. Remplacer ensuite le rayon par la moitié du diamètre avant d’isoler l’inconnue.

#### Solution

Le piston présente une section circulaire pleine. Son diamètre $d$ est le double du rayon, donc

$$S_{\mathrm{piston}}=\pi\left(\frac{d}{2}\right)^2.$$

On multiplie par 4, on divise par $\pi$ et on prend la racine positive.

$$d=\sqrt{\frac{4S_{\mathrm{piston}}}{\pi}}$$

$$d\approx\sqrt{\frac{4\times20\,104{,}07}{\pi}}\ \mathrm{mm}$$

$$\boxed{d\approx 160\ \mathrm{mm}}$$

Cette valeur correspond à un rayon d’environ 80 mm. C’est bien le diamètre du piston qu’il faudra chercher dans le DTS1, où une autre colonne indique le diamètre de la tige.

### QA.8

> [!INDICATION]
> Comparer les trois références en ramenant les forces à la même unité. Éliminer les vérins insuffisants, puis chercher celui qui limite le surdimensionnement.

#### Solution

La poussée de levage demandée est de 425 kN. La section requise à la pression imposée est d’environ 20 104 mm². Le DTS1 permet de comparer les trois modèles.

| Référence | Diamètre du piston | Section | Force du catalogue | Décision |
|---|---:|---:|---:|---|
| A4722ZQ | 140 mm | 15 400 mm² | 385 kN | Section et force insuffisantes |
| **ZGJ321B** | **160 mm** | **20 106 mm²** | **503 kN** | Plus petit modèle suffisant |
| ETYO21T | 250 mm | 49 080 mm² | 1 227 kN | Surdimensionné |

Pour le ZGJ321B, on peut vérifier l’effort à la pression étudiée à partir de la section du catalogue.

$$F_{\mathrm{levage}}=p S_{\mathrm{catalogue}}$$

$$21{,}14\times 20\,106\ \mathrm{N}\approx 425\,041\ \mathrm{N}$$

La section convient pour les 425 000 N sous 21,14 MPa. Le maintien du bras sous les 437,5 kN du bilan statique correspond, avec cette même section, à une autre pression.

$$p_{\mathrm{maintien}}=\frac{437\,500}{20\,106}\ \mathrm{MPa}\approx21{,}76\ \mathrm{MPa}$$

Cet effort de maintien est inférieur à la force de catalogue de 503 kN. **Le choix est donc le ZGJ321B.**

> [!METHODE]
> Séparer la force indiquée par le fabricant de la poussée obtenue à la pression de l’exercice. Pour une même section, la poussée varie avec la pression.

## Partie B — Vérifier si le coefficient de sécurité adopté lors de la conception du bras télescopique convient.

Le DTS2 représente une simulation du bras avec une charge de 10 t. On y lit une déformée, une contrainte maximale et une limite d’élasticité. Le bureau d’études impose un coefficient de sécurité de 3 pour le levage.

**Rappel de cours.** La limite élastique $R_e$ caractérise le matériau. La contrainte maximale dépend aussi de la géométrie et du chargement. La contrainte pratique admissible $\sigma_e$ tient compte de la marge exigée pour le projet.

### QB.1

> [!INDICATION]
> Sur le DTS2, observer la forme prise par l’axe du bras entre le socle et l’extrémité libre. Comment une charge transversale déforme-t-elle une poutre ?

#### Solution

Sur la simulation, l’extrémité gauche est maintenue et la charge agit vers le bas à l’extrémité droite. L’axe du bras s’incurve vers le bas. Cette déformée caractérise une **sollicitation de flexion**. Les fibres situées d’un côté du bras s’allongent tandis que celles du côté opposé se raccourcissent.

### QB.2

> [!INDICATION]
> Lire séparément le haut de l’échelle des contraintes et la valeur de la limite d’élasticité sous cette échelle. Ramener les deux indications à la même unité.

> [!INDICATION]
> Avec le coefficient de sécurité demandé, quelle fraction de la limite élastique peut-on accepter comme contrainte maximale ?

#### Solution

La légende du DTS2 indique la contrainte équivalente de von Mises en pascals. Le maximum de l’échelle vaut

$$\sigma_{\max}=3{,}63\times10^8\ \mathrm{N\,m^{-2}}.$$

Le repère de limite d’élasticité indique

$$R_e=6{,}204\times10^8\ \mathrm{N\,m^{-2}}.$$

Comme un mégapascal vaut un million de pascals, on obtient **363 MPa** de contrainte maximale pour une limite élastique de **620,4 MPa**.

La condition demandée est $\lvert\sigma_{\max}\rvert\leqslant \sigma_e$. Avec $C_s=3$, la contrainte admissible est

$$\sigma_e=\frac{R_e}{C_s}.$$

$$\boxed{\frac{620{,}4}{3}\ \mathrm{MPa}=206{,}8\ \mathrm{MPa}}$$

Or 363 MPa dépassent 206,8 MPa. On peut aussi calculer le coefficient effectivement obtenu pour 10 t.

$$C_{\mathrm{eff}}=\frac{R_e}{\sigma_{\max}}$$

$$\boxed{\frac{620{,}4}{363}\approx 1{,}71}$$

Le coefficient obtenu est inférieur à 3. **Le bras ne satisfait donc pas la condition de résistance pour une charge de 10 t.**

> [!PIEGE]
> Vérifier seulement que 363 MPa restent inférieurs à 620,4 MPa reviendrait à prendre un coefficient de sécurité de 1. Pour cette grue, il faut comparer la contrainte au tiers de la limite élastique.

### QB.3

> [!INDICATION]
> Reprendre les deux membres de l’inégalité de résistance. Quel choix modifie la valeur admissible ? Quels changements peuvent diminuer la contrainte produite dans le bras ?

#### Solution

Le coefficient fixé par le bureau d’études est conservé. Trois modifications sont possibles.

| Élément modifiable | Exemple | Effet recherché |
|---|---|---|
| **Matériau** | Choisir un matériau dont la limite élastique est plus élevée. | Augmenter la contrainte admissible. |
| **Dimensions du bras** | Augmenter la hauteur de la section dans le plan de flexion. | Diminuer la contrainte maximale pour un même moment de flexion. |
| **Masse de la charge** | Limiter la quantité de déchets soulevée à chaque manœuvre. | Diminuer le poids en D et donc le moment qui fléchit le bras. |

Les trois solutions agissent sur la même condition de résistance. L’énoncé retient la troisième pour la suite.

### QB.4

> [!INDICATION]
> Dans le domaine élastique linéaire, comment varie la contrainte si l’on multiplie la charge par un facteur donné en conservant la même géométrie ?

> [!INDICATION]
> Former une proportion entre la simulation à 10 t et le cas limite. Au seuil recherché, la contrainte atteint la valeur admissible calculée en QB.2.

#### Solution

À portée constante, le moment de flexion dû à la charge est proportionnel à son poids. Dans le modèle élastique linéaire retenu, la contrainte maximale est donc proportionnelle à la masse $M$.

En prenant comme référence la simulation pour $M_0=10\ \mathrm{t}$, on écrit

$$\frac{\sigma_{\max}(M)}{\sigma_{\max}(M_0)}=\frac{M}{M_0}.$$

La plus grande masse admissible correspond à $\sigma_{\max}(M_{\max})=\sigma_e$. Il vient

$$M_{\max}=M_0\,\frac{\sigma_e}{\sigma_{\max}(M_0)}.$$

$$M_{\max}=10\,\frac{206{,}8}{363}\ \mathrm{t}$$

La valeur calculée est voisine de 5,697 t. Au dixième de tonne près,

$$\boxed{M_{\max}\approx 5{,}7\ \mathrm{t}}$$

**Contrôle de cohérence.** On ne peut conserver qu’environ 57 % de la masse initiale. La diminution de la charge augmente bien la marge de résistance. Cette valeur arrondie ne vaut que pour la configuration simulée.

## Bilan

**Pour refaire les bilans du Manta**, commencer par identifier le périmètre de chaque calcul. Les filets apportent environ 1,35 t par jour. Tous les dispositifs réunis apportent 1,70 t, à comparer aux 1,75 t que l’unité peut traiter. Avec 510 t par an, le bateau dépasse son objectif. Le calcul de Q1.2 montre la portée de cet objectif à l’échelle des océans.

**Pour évaluer une économie d’énergie**, multiplier les puissances disponibles par leurs durées propres avant d’additionner les énergies. Puis utiliser la consommation spécifique pour convertir les kilowattheures évités en masse de fioul et en euros. Avec les 72 MWh retenus pour le transit, le Manta couvre 65,5 % de ses besoins et économise 15 480 € de fioul.

**Pour vérifier un mécanisme**, identifier le solide isolé à chaque étape. Les supports des forces donnent les directions, le triangle fermé fournit les normes et la pression permet de dimensionner le piston. Le ZGJ321B répond au besoin hydraulique. Le contrôle de résistance du bras limite la charge à environ 5,7 t pour la portée simulée.

Pour réviser, deux exercices courts permettent de tester les points délicats. Refaire le DR2 en conservant les valeurs non arrondies, puis reconstruire le triangle du DRS3 à partir des seuls points d’application, de l’axe du vérin et du poids de la charge.
