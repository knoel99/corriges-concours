# Bac technologique STI2D — bac STI2D 2I2D ITEC 2025 - Bateau nettoyeur 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/87e7d2852ffa25756d3e41d1736520d30be329c4#diff-63c69db81b5689f452000bdcf9327a555dab2ccadea17d7b6ac687ebd4b840ae) |

## Présentation du sujet

Cette épreuve de quatre heures étudie le Manta, un bateau conçu pour collecter et valoriser les déchets marins. L’énoncé autorise la calculatrice en mode examen ou la calculatrice sans mémoire. Les 32 questions sont réparties entre deux parties indépendantes à rédiger sur des copies séparées.

- **Partie commune (12 points, 2 h 30 indicatives).** Les questions 1.1 à 1.4 évaluent l’intérêt de la dépollution. Les questions 2.1 à 2.5 comparent la collecte et le traitement. Les questions 3.1 à 3.9 dressent un bilan énergétique puis financier. Les questions 4.1 et 4.2 portent sur le choix d’un matériau à partir d’un tableau de critères.
- **Partie spécifique ITEC (8 points, 1 h 30 indicative).** Les questions A.1 à A.8 font passer du bilan des actions mécaniques au choix d’un vérin. Les questions B.1 à B.4 utilisent une simulation pour vérifier la résistance du bras télescopique et calculer sa charge admissible.

Les questions de collecte et d’énergie enchaînent des conversions et des produits de grandeurs. Les relevés directs comme Q2.1, Q3.3 ou Q4.1 permettent d’avancer rapidement. En statique, repérer les points B et C ainsi que les droites d’action sur le document réponse avant de mesurer les flèches.

## Partie 1 — Comment agir durablement sur la dépollution des océans ?

Le DT1 documente les conséquences de la pollution plastique, tandis que le DT2 décrit ce que le bateau doit pouvoir faire. Le calcul d’un ordre de grandeur mondial permet ensuite de situer sa contribution.

### Q1.1

> [!INDICATION]
> Dans le DT1, relever séparément des effets sur les êtres vivants, sur les populations et sur les activités qui supportent un coût. Chercher deux éléments distincts dans chaque groupe.

#### Solution

| Pilier | Premier argument | Second argument |
| --- | --- | --- |
| Environnemental | Le DT1 attribue environ 1,5 million de morts animales par an à la pollution plastique. Retirer les déchets flottants réduit l’exposition de la faune aux débris. | Le document recense 3 800 espèces touchées. La dépollution contribue à protéger la biodiversité des milieux concernés. |
| Social | Le DT1 décrit une exposition humaine aux microparticules par l’alimentation, l’eau et l’air. Agir sur la pollution limite les sources d’exposition. | Le plastique aggrave les difficultés d’accès à l’eau potable et de contrôle des maladies, particulièrement pour les communautés peu équipées pour gérer les déchets. |
| Économique | Le DT1 évalue à 13 milliards d’euros le coût de la pollution plastique pour le tourisme et la pêche. Réduire la pollution préserve ces activités. | Le DT1 prévoit en 2040 un risque financier annuel de 670 milliards de dollars pour les entreprises et les gouvernements qui devront payer la gestion des déchets. |

> [!METHODE]
> Pour justifier un projet à partir d’un dossier, associer à chaque argument un effet précis et sa donnée ou son constat d’origine.

### Q1.2

> [!INDICATION]
> Convertir une année en minutes pour passer d’un débit massique au tonnage annuel. Utiliser ensuite deux masses exprimées sur la même période.

#### Solution

On prend une année de 365 jours. En passant des jours aux heures puis des heures aux minutes, sa durée est

$$t_{\mathrm{an}}=525\,600\ \mathrm{min}$$

En supposant un débit constant $\dot m$ de 17 tonnes par minute, la masse de plastique rejetée sur un an vaut

$$M_{\mathrm{rejets}}=\dot m\,t_{\mathrm{an}}$$

$$\boxed{M_{\mathrm{rejets}}=8\,935\,200\ \mathrm{t}}$$

Le Manta vise une masse $M_{\mathrm{Manta}}$ de 500 t au cours de la même durée. Sa part du tonnage mondial est

$$p=\frac{M_{\mathrm{Manta}}}{M_{\mathrm{rejets}}}$$

$$\boxed{p\approx 0{,}0056\,\%}$$

> [!PIEGE]
> Le quotient des masses donne une proportion sous forme décimale. Pour l’exprimer en pourcentage, on multiplie sa valeur numérique par 100.

### Q1.3

> [!INDICATION]
> Partir du bloc « Dépolluer les océans » dans le DT2. Relever les branches qui restent une fois les blocs « Collecter les déchets » et « Traiter les déchets » écartés.

#### Solution

Les autres branches principales du DT2 sont les suivantes.

- **1.3 — Naviguer en hauturière.** Le Manta doit naviguer en haute mer en utilisant le moins d’énergie possible et rejoindre sa zone d’intervention.
- **1.4 — Être le plus écologique possible.** Le bateau doit limiter son empreinte carbone. Deux exigences en découlent, utiliser au maximum la force du vent pour se propulser et produire de l’électricité pour ses équipements.
- **1.5 — Sensibiliser les populations.** Le bateau doit informer le public sur l’état de l’océan. Quand il est à quai, il reçoit du public pour des conférences et des activités pédagogiques.

> [!METHODE]
> Dans un diagramme d’exigences, le titre d’un bloc indique la fonction attendue. Les blocs rattachés la précisent, parfois par une performance chiffrée comme une vitesse ou une capacité.

### Q1.4

> [!INDICATION]
> Utiliser le pourcentage calculé pour juger l’action mondiale, puis reprendre les autres missions du bateau pour expliquer en quoi son effet peut dépasser le tonnage retiré.

#### Solution

Environ 0,0056 % des nouveaux rejets mondiaux pourraient être retirés chaque année par le Manta. Même à l’objectif de 500 t, son effet quantitatif se concentre donc sur les zones littorales où il intervient. Dans ces zones, il retire des nappes de déchets et montre des solutions de collecte et de valorisation. Les actions d’éducation et l’accueil de scientifiques aident à prévenir les rejets et à mieux caractériser la pollution.

**Le Manta contribue à la dépollution locale et à la prévention. À l’échelle mondiale, la réduction durable des rejets passe aussi par une action à la source.**

## Partie 2 — En quoi les 4 modes de collecte permettent une récupération suffisante des déchets ?

En une heure, la distance parcourue multipliée par la largeur de collecte donne la surface ratissée. Une densité exprimée en masse par unité de surface permet de passer de cette surface au tonnage récolté.

### Q2.1

> [!INDICATION]
> Dans le DT4, relever les intitulés des quatre modes et repérer le type de déchet ou de zone auquel chacun est adapté.

#### Solution

| Moyen de collecte | Utilisation décrite dans le DT4 |
| --- | --- |
| Tapis roulants inclinés | Collecter au milieu du bateau, entre les deux coques. |
| Système de collecte de surface à filets traînés | Ratisser l’eau à l’arrière du Manta pour récupérer les déchets flottants. |
| Deux bateaux annexes Mobula | Accéder aux zones étroites et peu profondes pour recueillir macro-déchets, micro-déchets et hydrocarbures. |
| Grue arrière | Extraire de l’eau les gros débris. |

### Q2.2

> [!INDICATION]
> Employer le facteur donné pour convertir les nœuds en kilomètres par heure. Avant d’appliquer la relation de surface, prendre la même unité de longueur pour l’envergure et pour la distance parcourue en une heure.

#### Solution

Pour la valeur en nœuds $V_{\text{nœuds}}$ et le facteur de conversion $k$ donnés par l’énoncé,

$$V_C=kV_{\text{nœuds}}$$

$$V_C=2{,}5\times 1{,}857\ \mathrm{km\cdot h^{-1}}$$

$$\boxed{V_C=4{,}6425\ \mathrm{km\cdot h^{-1}}}$$

L’envergure $L_m$ du système de surface vaut 58 m dans le DT3, soit 0,058 km. La zone parcourue pendant une heure est assimilée à une bande de largeur $L_m$. Son aire par heure vaut

$$S_R=L_mV_C$$

$$S_R=0{,}058\times 4{,}6425\ \mathrm{km^2\cdot h^{-1}}$$

$$\boxed{S_R\approx 0{,}269\ \mathrm{km^2\cdot h^{-1}}}$$

### Q2.3

> [!INDICATION]
> Multiplier la surface ratissée en une heure par la densité surfacique des déchets. Pour passer à la journée, chercher dans le DT4 la durée de fonctionnement des filets.

#### Solution

Dans le modèle du sujet, la densité $\sigma_d$ vaut 250 kg par kilomètre carré dans la zone ratissée. Pour une durée de collecte $\Delta t$ d’une heure, la surface parcourue est $S_R\Delta t$.

$$M_h=\sigma_d S_R\Delta t$$

$$\boxed{M_h\approx 67{,}3\ \mathrm{kg}}$$

Les filets collectent pendant 20 h sur une journée. Pour une durée journalière $t_j$, on a

$$M_j=M_h\frac{t_j}{\Delta t}$$

$$M_j\approx 1\,346\ \mathrm{kg}$$

$$\boxed{M_j\approx 1{,}35\ \mathrm{t}}$$

> [!PIEGE]
> Les 20 h du DT4 définissent la durée de collecte par les filets. Les 22 h utilisées ensuite définissent la durée de traitement par l’unité de conversion.

### Q2.4

> [!INDICATION]
> Repérer la durée de traitement en abscisse. Construire la lecture sur les deux axes, puis comparer la capacité lue à la collecte des quatre dispositifs.

#### Solution

Sur le DR1, placer le départ de la construction à 22 h sur l’axe horizontal. Tracer la verticale jusqu’à la droite de traitement. Depuis le point obtenu, tracer l’horizontale jusqu’à l’axe des tonnages, en laissant les deux traits apparents.

~~~text
Masse traitée (t)
        |
   1,76 +<--------------●  Point sur la droite de traitement
        |               ^
        |               |
        +---------------+--------> Durée de traitement (h)
                       22
~~~

L’ordonnée est légèrement supérieure à la graduation de 1,75 t.

$$\boxed{M_{\mathrm{traitable}}(22\ \mathrm{h})\approx 1{,}76\ \mathrm{t}}$$

La collecte avec les quatre modes est estimée à 1,7 t. **L’unité dispose de la capacité nécessaire pendant les 22 h de traitement**, avec une marge d’environ 0,06 t sur cette journée type.

### Q2.5

> [!INDICATION]
> Utiliser la masse totale d’une journée et le nombre de jours effectifs de collecte. Relier le résultat annuel à la capacité journalière vérifiée juste avant.

#### Solution

Le nombre annuel de jours de collecte $N_j$ est 300 selon le DT4. Les quatre moyens rapportent quotidiennement $M_{\mathrm{tdr}}$, évaluée à 1,7 t.

$$M_{\mathrm{tot}}=N_j M_{\mathrm{tdr}}$$

$$\boxed{M_{\mathrm{tot}}=510\ \mathrm{t}}$$

Le tonnage récolté présente une marge de 10 t sur l’objectif de 500 t. À raison de 22 h de fonctionnement par jour de collecte, le traitement peut absorber les 1,7 t journalières d’après le DR1. **L’objectif annuel est atteignable avec les durées et les tonnages de l’étude.**

## Partie 3 — Comment quantifier et qualifier la rentabilité des équipements de production d’énergie renouvelable sur le Manta ?

Une puissance en kilowatts multipliée par une durée en heures fournit une énergie en kilowattheures. Pour chiffrer l’économie de fioul, on convertit ensuite l’énergie produite en masse de combustible évitée, puis cette masse en euros.

### Q3.1

> [!INDICATION]
> Identifier l’intervalle pendant lequel s’applique la puissance photovoltaïque moyenne. Multiplier cette puissance par la durée de cet intervalle.

#### Solution

Pour une puissance moyenne, l’énergie est le produit de cette puissance par la durée sur laquelle elle est définie. Le sujet associe les 110 kW aux six heures d’ensoleillement de la journée type.

$$E_{\mathrm{PV},j}=P_{\mathrm{PV,moy}}t_{\mathrm{soleil}}$$

$$\boxed{E_{\mathrm{PV},j}=660\ \mathrm{kW\cdot h}}$$

### Q3.2

> [!INDICATION]
> Le transit est composé de journées types identiques dans le modèle. Additionner leurs contributions photovoltaïques.

#### Solution

Sur les 21 jours du transit, chacune des journées types contribue pour 660 kW·h. On note $N_j$ le nombre de jours.

$$E_{\mathrm{PV,tr}}=N_j E_{\mathrm{PV},j}$$

$$\boxed{E_{\mathrm{PV,tr}}=13\,860\ \mathrm{kW\cdot h}}$$

Inscrire ce résultat sur la ligne « Panneaux photovoltaïques » et dans la dernière colonne du DR2.

### Q3.3

> [!INDICATION]
> Suivre les liaisons partant du bloc « Systèmes de production d’énergie » du DT3. Le DR2 a déjà réservé deux lignes aux panneaux et à la valorisation des déchets.

#### Solution

Le DT3 indique pour les deux lignes à compléter les données suivantes.

| Équipement de production d’énergie embarqué | Puissance maximale disponible (kW) | Taux de disponibilité (%) |
| --- | ---: | ---: |
| Éoliennes à axe vertical | 12 | 25 |
| Hydro-générateur | 160 | 83 |

Le bloc des éoliennes indique une puissance de 12 kW **au total**. Cette valeur s’applique directement à la ligne « Éoliennes à axe vertical » du DR2.

### Q3.4

> [!INDICATION]
> Écrire le taux comme une fraction de 1, puis isoler la puissance réelle dans la définition du taux de disponibilité.

#### Solution

Si $\tau$ est le taux de disponibilité sous forme décimale, la définition donnée conduit à

$$P_{\text{réelle}}=\tau P_{\max}$$

Pour les éoliennes, on multiplie 12 kW par $25/100$.

$$\boxed{P_{\text{éoliennes}}=3{,}0\ \mathrm{kW}}$$

Pour l’hydro-générateur, on multiplie 160 kW par $83/100$.

$$\boxed{P_{\mathrm{hydro}}=132{,}8\ \mathrm{kW}}$$

Ces puissances complètent les deux lignes ouvertes du DR2. La puissance réelle de l’unité de valorisation est déjà renseignée à 0 kW. Les cases de puissance du photovoltaïque sont grisées sur le DR2, qui recueille l’énergie calculée en Q3.2.

### Q3.5

> [!INDICATION]
> Calculer le nombre d’heures de navigation du transit. Se servir de cette durée pour les deux équipements dont la puissance réelle vient d’être déterminée et reprendre la valeur déjà calculée pour les panneaux.

#### Solution

La durée de navigation est le produit du nombre de jours $N_j$ et de la durée de navigation par jour $t_{\mathrm{nav},j}$.

$$t_{\mathrm{nav}}=N_jt_{\mathrm{nav},j}$$

$$t_{\mathrm{nav}}=420\ \mathrm{h}$$

Les éoliennes et l’hydro-générateur produisent chacun une énergie égale au produit de leur puissance réelle par cette durée.

$$E=P_{\text{réelle}}t_{\mathrm{nav}}$$

| Équipement | Puissance maximale disponible (kW) | Taux de disponibilité (%) | Puissance réellement disponible (kW) | Énergie durant le transit (kW·h) |
| --- | ---: | ---: | ---: | ---: |
| Panneaux photovoltaïques | — | — | — | 13 860 |
| Éoliennes à axe vertical | 12 | 25 | 3,0 | 1 260 |
| Hydro-générateur | 160 | 83 | 132,8 | 55 776 |
| Unité de valorisation des déchets | 57 | 0 | 0 | 0 |

L’énergie totale est la somme des quatre énergies de la dernière colonne.

$$\boxed{E_{\mathrm{tot}}=70\,896\ \mathrm{kW\cdot h}}$$

> [!PIEGE]
> Les deux durées du sujet s’appliquent à des calculs différents. Les panneaux ont déjà fourni leur contribution sur six heures d’ensoleillement par jour. Le DR2 utilise vingt heures de navigation par jour pour les éoliennes et l’hydro-générateur.

### Q3.6

> [!INDICATION]
> Convertir le besoin du transit en kilowattheures pour utiliser la consommation spécifique. Convertir ensuite la masse de fioul en tonnes pour appliquer le tarif.

#### Solution

Les générateurs diesel devraient couvrir tout le besoin $E_{\mathrm{gl}}$ de 110 MW·h, soit 110 000 kW·h. On multiplie cette énergie par la consommation spécifique $\mathrm{Cons}_{\mathrm{moy}}$ de 215 g par kW·h.

$$m_{\mathrm{fioul}}=E_{\mathrm{gl}}\mathrm{Cons}_{\mathrm{moy}}$$

$$m_{\mathrm{fioul}}=23\,650\,000\ \mathrm{g}$$

Un million de grammes correspond à une tonne. Les générateurs consommeraient donc 23,65 t sur le transit, au prix $C_{\mathrm{fioul}}$ de 1 000 € par tonne.

$$\mathrm{Cons}_{\mathrm{fioul}}=m_{\mathrm{fioul}}C_{\mathrm{fioul}}$$

$$\boxed{\mathrm{Cons}_{\mathrm{fioul}}=23\,650\ \text{euros}}$$

### Q3.7

> [!INDICATION]
> Diviser l’énergie embarquée donnée pour la suite par le besoin de propulsion du même transit. Exprimer le quotient en pourcentage et le situer dans la plage annoncée.

#### Solution

L’énoncé fixe $E_{\mathrm{emb}}$ à 72 MW·h à partir de cette question. Le besoin de référence $E_{\mathrm{gl}}$ est 110 MW·h. Les deux grandeurs sont déjà exprimées dans la même unité.

$$p_{\mathrm{emb}}=\frac{E_{\mathrm{emb}}}{E_{\mathrm{gl}}}$$

$$\boxed{p_{\mathrm{emb}}\approx 65{,}5\,\%}$$

La mise en situation indique que le bateau peut couvrir de 40 % à 75 % de ses besoins par les renouvelables selon les opérations et la météo. **La valeur calculée pour ce transit se situe dans cet intervalle.** Les batteries servent à restituer une partie de l’énergie produite lorsque le besoin se présente.

### Q3.8

> [!INDICATION]
> Reprendre le calcul du coût du fioul en substituant à l’énergie totale le seul volume d’énergie que les renouvelables apportent.

#### Solution

Dans le modèle du sujet, produire à bord 72 MW·h évite de fournir ces 72 000 kW·h par les générateurs diesel. L’économie de combustible se calcule avec la même consommation spécifique qu’en Q3.6.

$$m_{\text{évitée}}=E_{\mathrm{emb}}\mathrm{Cons}_{\mathrm{moy}}$$

$$m_{\text{évitée}}=15\,480\,000\ \mathrm{g}$$

La masse évitée est de 15,48 t. Pour la valoriser au tarif du fioul,

$$C_{\text{éco}}=m_{\text{évitée}}C_{\mathrm{fioul}}$$

$$\boxed{C_{\text{éco}}=15\,480\ \text{euros par transit}}$$

### Q3.9

> [!INDICATION]
> Trouver d’abord combien de transits amortissent le prix d’achat. Pour exprimer ce résultat en années, expliciter la cadence de transits retenue.

#### Solution

L’investissement $C_{\mathrm{inv}}$ vaut 690 k€, soit 690 000 €. Chaque transit type procure $C_{\text{éco}}$, estimée à 15 480 €. Il faut donc l’équivalent de

$$N_{\mathrm{retour}}=\frac{C_{\mathrm{inv}}}{C_{\text{éco}}}$$

$$N_{\mathrm{retour}}\approx 44{,}57$$

En supposant des transits de 21 jours enchaînés toute l’année, on obtient environ 936 jours, d’où

$$T_{\mathrm{retour}}=N_{\mathrm{retour}}\,\frac{21}{365}\ \mathrm{ans}$$

$$\boxed{T_{\mathrm{retour}}\approx 2{,}56\ \mathrm{ans}}$$

**Le projet est « discutable » sous cette hypothèse**, puisque le temps de retour est compris entre 2 et 3 ans.

Si le Manta effectue $N_{\mathrm{an}}$ transits équivalents par an, le temps de retour en années est le quotient suivant.

$$T_{\mathrm{retour}}=\frac{C_{\mathrm{inv}}}{N_{\mathrm{an}}C_{\text{éco}}}$$

Il faut environ 14,86 transits équivalents par an pour atteindre le seuil des trois ans. Une cadence inférieure ferait dépasser ce seuil.

Le DT4 prévoit une semaine à terre après chaque mission. Si l’on assimile une mission de trois semaines à un transit type, on économise 15 480 € par cycle de 28 jours, en comptant une économie de propulsion nulle à quai.

On compte alors $365/28$ cycles par an, soit environ 13,04 transits équivalents.

$$\boxed{T_{\mathrm{retour}}\approx 3{,}42\ \mathrm{ans}}$$

**Avec cette cadence, le projet est « rejeté »**, car le délai dépasse 3 ans.

Les 300 jours annuels du DT4 décrivent la collecte. Si l’on suppose que chaque jour de collecte procure la même économie qu’un jour de transit, les 936 jours nécessaires représentent $936/300=3{,}12$ ans. Le projet serait également rejeté. Le sujet ne précise ni l’économie en phase de collecte ni la cadence annuelle des transits.

## Partie 4 — Comment choisir les matériaux les plus adéquats pour la construction de la coque ?

Le DR3 associe la même pondération à chacun des cinq critères. Le signe exprime le caractère favorable ou défavorable de la propriété pour la coque de ce bateau.

### Q4.1

> [!INDICATION]
> Pour chaque cellule, demander si le qualificatif du DT5 facilite la construction ou l’usage de la coque. S’aider de la ligne du bois pour vérifier le sens des critères de masse et d’entretien.

#### Solution

Une forte résistance aux chocs, une grande capacité de charge et une bonne recyclabilité valent chacune +1. Une masse faible vaut aussi +1. Un entretien élevé, des réparations difficiles ou la nécessité de traiter régulièrement la corrosion constituent un inconvénient.

| Matériau | Résistance aux chocs | Entretien | Capacité de charge | Recyclabilité | Masse | Total |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Bois | −1 | −1 | −1 | +1 | +1 | **−1** |
| Fibre de verre | −1 | −1 | −1 | −1 | +1 | **−3** |
| Aluminium | −1 | −1 | −1 | +1 | +1 | **−1** |
| Acier | +1 | −1 | +1 | +1 | −1 | **+1** |

La fibre de verre cumule quatre inconvénients selon le DT5. L’acier cumule trois avantages. La convention du DR3 donne le total en additionnant les cinq notes de la ligne.

### Q4.2

> [!INDICATION]
> Comparer les totaux et expliquer en quoi les avantages du matériau classé en tête répondent aux conditions de navigation et de collecte du Manta.

#### Solution

**L’acier est le matériau sélectionné**, avec le meilleur total (+1). Il supporte des chocs importants en navigation côtière et permet le transport des charges lourdes décrites dans le DT5, qui évoque les deux bateaux annexes et le filet chargé. Le document lui attribue également une excellente recyclabilité. Le tableau tient compte de sa masse élevée et de l’entretien nécessaire pour maîtriser la corrosion.

## Partie A — Comment choisir le vérin de levage de la grue ?

Le bilan des actions mécaniques extérieures se fait successivement sur le vérin puis sur le bras. Pour un solide soumis à trois forces coplanaires non parallèles en équilibre, les droites d’action sont concourantes et la somme vectorielle est nulle. Ces deux propriétés servent à construire le triangle des forces.

### QA.1

> [!INDICATION]
> Isoler le corps et la tige ensemble et repérer les deux liaisons avec des pièces extérieures. Examiner comment le vérin doit agir sur le bras pour orienter les forces.

#### Solution

Le vérin est constitué du corps (2) et de la tige (3). Ses liaisons extérieures sont avec le socle en B et avec le bras en C. Son poids est négligé dans les hypothèses du sujet. Pour équilibrer l’ensemble, l’action du socle et celle du bras ont la même droite d’action $(BC)$, la même norme et des sens opposés.

Le vérin transmet un effort de poussée en C au bras. En retour, le bras exerce sur le vérin une action orientée vers B. Le DRS1 fournit les normes.

| Action mécanique sur le vérin | Point d’application | Direction | Sens | Norme (N) |
| --- | --- | --- | --- | ---: |
| Socle (0) sur le vérin | B | Droite $(BC)$ | De B vers C | 437 500 |
| Bras (1) sur le vérin | C | Droite $(BC)$ | De C vers B | 437 500 |

> [!METHODE]
> Pour deux forces équilibrées, leur somme nulle impose des vecteurs opposés. Leur moment résultant nul impose une droite commune passant par les deux points d’application.

### QA.2

> [!INDICATION]
> Convertir la masse en kilogrammes avant d’utiliser la relation du poids. Convertir ensuite les newtons obtenus en centimètres de flèche avec l’échelle du DRS3.

#### Solution

Le filet chargé a une masse $m$ de 10 t, soit 10 000 kg. L’accélération de la pesanteur $g$ vaut 10 m·s⁻². La norme de la force transmise au bras est

$$\lVert\vec P_{\mathrm{charge}\to1}\rVert=mg$$

$$\boxed{\lVert\vec P_{\mathrm{charge}\to1}\rVert=100\,000\ \mathrm{N}}$$

Sur la figure 1, l’axe vertical positif est dirigé vers le haut. Le vecteur du poids pointe donc vers le bas. En notant $k_{\text{tracé}}$ la force de 25 000 N représentée par un centimètre, la longueur à tracer vaut

$$L_P=\frac{\lVert\vec P_{\mathrm{charge}\to1}\rVert}{k_{\text{tracé}}}$$

$$\boxed{L_P=4{,}0\ \mathrm{cm}}$$

Sur le DRS3, placer l’origine en D, puis la pointe 4,0 cm à la verticale en dessous.

### QA.3

> [!INDICATION]
> Appliquer le principe des actions réciproques en C. Sur le DRS3, chercher le point commun aux supports du poids et de l’action du vérin pour compléter la direction de l’action en A.

#### Solution

Le vérin agit sur le bras en C. Cette action est opposée à celle du bras sur le vérin en QA.1, d’où la direction $(BC)$, le sens de B vers C et la même norme de 437 500 N.

La droite $(BC)$ et la verticale passant par D se coupent en I, près du bas du DRS3. La troisième force passe par A et par I. La poussée du vérin sur le bras a une composante horizontale vers la gauche. L’action du socle doit donc avoir une composante horizontale vers la droite pour équilibrer le bras, ce qui donne le sens de A vers I sur la droite $(AI)$.

| Action mécanique sur le bras | Point d’application | Direction | Sens | Norme (N) |
| --- | --- | --- | --- | ---: |
| Vérin $(2+3)$ sur le bras | C | Droite $(BC)$ | De B vers C | 437 500 |
| Socle (0) sur le bras | A | Droite $(AI)$ | De A vers I, vers le bas et la droite | À déterminer graphiquement |
| Charge sur le bras | D | Verticale | Vers le bas | 100 000 |

### QA.4

> [!INDICATION]
> Pour construire une somme de vecteurs, conserver la direction, le sens et la norme de la force tracée en D en changeant l’origine du dessin.

#### Solution

Reporter en E une flèche identique à celle de la QA.2. **L’origine est E, la direction est verticale, le sens est vers le bas et la longueur est de 4,0 cm.** Nommer F la pointe de la flèche obtenue. Sur le bras, la charge reste appliquée au point D. Le report en E sert à former la somme graphique des forces.

### QA.5

> [!INDICATION]
> À partir du vecteur déjà reporté, utiliser les deux directions trouvées en QA.3. L’intersection des deux parallèles fixe le dernier sommet du triangle.

> [!INDICATION]
> Orienter les côtés pour parcourir le triangle en boucle. Mesurer chaque côté et utiliser la force représentée par un centimètre.

#### Solution

On cherche un triangle orienté qui traduit l’équilibre des forces sur le bras.

$$\vec P_{\mathrm{charge}\to1}+\vec A_{0\to1}+\vec C_{(2+3)\to1}=\vec 0$$

À partir de la pointe F de la flèche du poids, suivre une parallèle à $(AI)$ vers le bas et la droite. Depuis E, construire une parallèle à $(BC)$. Leur intersection G ferme le triangle. Les côtés orientés se lisent ainsi sur le DRS3.

| Côté orienté | Action représentée | Longueur à l’échelle |
| --- | --- | ---: |
| E vers F | Charge sur le bras | 4,0 cm |
| F vers G | Socle sur le bras | Environ 14,0 cm |
| G vers E | Vérin sur le bras | Environ 17,5 cm |

La norme de chaque effort vaut la longueur du côté multipliée par 25 000 N/cm, d’où

$$\boxed{\lVert\vec C_{(2+3)\to1}\rVert\approx 437\,500\ \mathrm{N}}$$

$$\boxed{\lVert\vec A_{0\to1}\rVert\approx 350\,000\ \mathrm{N}}$$

> [!METHODE]
> Le schéma du bras donne les droites d’action. Le triangle des forces, tracé à une échelle en N/cm, permet de lire les normes.

### QA.6

> [!INDICATION]
> Isoler la surface dans la relation entre effort, pression et section. Identifier la valeur d’effort que l’énoncé demande d’utiliser à ce stade.

#### Solution

Pour le calcul hydraulique, l’énoncé fixe un effort $F$ de 425 000 N et une pression $P$ de 21,14 MPa. Une pression de 1 MPa correspond à 1 N/mm². Avec ces unités, la division fournit directement une aire en mm².

$$S_{\mathrm{piston}}=\frac{F}{P}$$

$$S_{\mathrm{piston}}=\frac{425\,000}{21{,}14}\ \mathrm{mm^2}$$

$$\boxed{S_{\mathrm{piston}}\approx 20\,104\ \mathrm{mm^2}}$$

> [!PIEGE]
> La valeur lue dans la construction statique et celle imposée pour le dimensionnement hydraulique sont deux données distinctes. Pour QA.6 et les questions qui en découlent, l’effort de référence est celui indiqué après QA.5.

### QA.7

> [!INDICATION]
> Exprimer l’aire du disque en fonction du diamètre, puis isoler le diamètre en prenant la racine carrée positive.

#### Solution

Pour une section circulaire, on peut écrire l’aire directement en fonction de son diamètre.

$$S_{\mathrm{piston}}=\frac{\pi d_{\mathrm{piston}}^2}{4}$$

$$d_{\mathrm{piston}}=\sqrt{\frac{4S_{\mathrm{piston}}}{\pi}}$$

La section étant en mm², le diamètre obtenu est en mm.

$$\boxed{d_{\mathrm{piston}}\approx 160\ \mathrm{mm}}$$

### QA.8

> [!INDICATION]
> Comparer les dimensions calculées aux diamètres et surfaces du DTS1. Retenir le plus petit modèle dont la force satisfait l’exigence.

#### Solution

Le modèle A4722ZQ a un diamètre de 140 mm. Sa force de catalogue de 385 kN est inférieure à l’effort requis de 425 kN. Le modèle ZGJ321B a un diamètre de 160 mm et une section de 20 106 mm². Cette section remplit la condition de QA.6. À la pression prescrite, sa force de poussée vaut

$$F_{\mathrm{ZGJ321B}}=21{,}14\times 20\,106\ \mathrm{N}$$

$$F_{\mathrm{ZGJ321B}}\approx 425\ \mathrm{kN}$$

Sa force de catalogue est de 503 kN. Le modèle ETYO21T de 250 mm offre une capacité supérieure, ce qui accroît le surdimensionnement pour l’effort étudié. **La référence retenue est ZGJ321B.**

## Partie B — Vérifier si le coefficient de sécurité adopté lors de la conception du bras télescopique convient

Le DTS2 fournit une carte de la contrainte et la limite élastique du matériau. La limite admissible pour le calcul se déduit de la limite élastique avec le coefficient de sécurité. Dans le modèle élastique linéaire, on peut ensuite calculer la masse admissible par proportionnalité.

### QB.1

> [!INDICATION]
> Sur le DTS2, repérer l’appui, la direction de la charge et la forme prise par le bras. Observer comment change l’axe longitudinal du bras.

#### Solution

**Le bras est sollicité en flexion.** L’extrémité gauche est maintenue dans le modèle et la charge est transversale, dirigée vers le bas près de l’autre extrémité. La déformée du bras est incurvée sous cette charge.

### QB.2

> [!INDICATION]
> Lire la valeur supérieure de l’échelle de von Mises et la limite d’élasticité indiquée sous la figure. Convertir les deux valeurs dans la même unité avant de calculer le seuil pratique.

#### Solution

Le haut de l’échelle du DTS2 indique $3{,}630\times 10^8\ \mathrm{Pa}$, soit 363 MPa, pour une masse soulevée de 10 t. La limite élastique du matériau est $6{,}204\times 10^8\ \mathrm{Pa}$, soit 620,4 MPa.

La limite pratique se calcule avec le coefficient $C_s$ de 3.

$$\sigma_e=\frac{R_e}{C_s}$$

$$\boxed{\sigma_e=206{,}8\ \mathrm{MPa}}$$

Le seuil pratique est dépassé.

$$363\ \mathrm{MPa}>206{,}8\ \mathrm{MPa}$$

**La condition de résistance pour 10 t et un coefficient de sécurité de 3 est donc insatisfaite.**

> [!PIEGE]
> Le coefficient de sécurité fixe le seuil à utiliser pour cette vérification. Une contrainte de 363 MPa est inférieure à la limite élastique brute du matériau et dépasse la limite pratique imposée par l’étude.

### QB.3

> [!INDICATION]
> Garder le coefficient de sécurité fixé par le bureau d’études. Chercher deux moyens de réduire la contrainte dans le bras et un moyen d’augmenter la contrainte admissible.

#### Solution

Pour conserver le coefficient de sécurité de 3, le bureau d’études peut agir sur trois éléments.

1. **La charge** diminue si l’on limite la masse soulevée. Le bras est alors moins sollicité.
2. **La géométrie du bras** peut être modifiée, par exemple en renforçant sa section pour diminuer la contrainte maximale à charge identique.
3. **Le matériau** peut être remplacé par un autre dont la limite élastique $R_e$ est plus élevée. La contrainte admissible $\sigma_e$ augmente alors.

Diminuer $C_s$ augmenterait aussi la limite pratique, mais modifierait l’exigence de sécurité retenue pour le levage.

### QB.4

> [!INDICATION]
> À géométrie et chargement de même nature, utiliser la proportionnalité entre la masse soulevée et la contrainte calculée. Imposer la valeur admissible à la limite de charge.

#### Solution

La simulation de référence donne une contrainte maximale $\lvert\sigma_{\max,0}\rvert$ de 363 MPa pour la masse $M_0$ de 10 t. Dans le domaine élastique linéaire, à géométrie et position du bras identiques, la force de pesanteur croît proportionnellement à la masse et la contrainte évolue dans la même proportion.

$$\frac{\lvert\sigma_{\max}(M)\rvert}{\lvert\sigma_{\max,0}\rvert}=\frac{M}{M_0}$$

À la masse maximale, la contrainte vaut la limite pratique de 206,8 MPa. On isole cette masse.

$$M_{\max}=M_0\frac{\sigma_e}{\lvert\sigma_{\max,0}\rvert}$$

$$M_{\max}=10\,\frac{206{,}8}{363}\ \mathrm{t}$$

$$\boxed{M_{\max}\approx 5{,}70\ \mathrm{t}}$$

Le quotient vaut $5{,}696969\ldots\ \mathrm{t}$. L’arrondi à 5,70 t donne une estimation par excès. À cette masse, la contrainte atteindrait $363\times 5{,}70/10$, soit 206,91 MPa, au-dessus des 206,8 MPa admissibles. Pour fixer une limite au centième de tonne, on retient donc **5,69 t**.

## Bilan

- Un bilan se construit avec des grandeurs rapportées à la même durée. Ici, les rejets mondiaux sont donnés par minute, les filets opèrent 20 h par jour et le traitement dispose de 22 h par jour.
- La puissance moyenne s’applique à un intervalle précis. Les six heures d’ensoleillement et les vingt heures de navigation alimentent deux calculs d’énergie différents. Le temps de retour en années requiert ensuite une cadence annuelle de transits.
- En statique plane, repérer d’abord les points d’application et les droites d’action sur le mécanisme. Fermer ensuite le triangle à l’échelle pour obtenir les intensités. Le catalogue se lit avec les données fixées pour le dimensionnement hydraulique.
- Pour vérifier une pièce, calculer la contrainte admissible avec le coefficient de sécurité. La proportionnalité du modèle élastique linéaire permet ensuite de ramener la charge à ce seuil.
