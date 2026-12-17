# Bac technologique STI2D — Polynésie 2023 · École (EE) · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/ffba439cb248087acff6f84d91319aa964c55070#diff-ff9cf1f8d8c801f549c30acef15b7ec53df7264f12ad83412ed80e1b0c8d228e) |

## Présentation du sujet

L’épreuve d’Ingénierie, innovation et développement durable, spécialité Énergies et environnement, dure 4 h. L’étude porte sur la rénovation de l’école maternelle Charles de Gaulle à Mons-en-Barœul. Les deux parties sont indépendantes. La partie commune vaut 12 points et demande environ 2 h 30. Elle étudie les déperditions d’une classe puis l’éclairage de la salle de jeux. La partie spécifique vaut 8 points et demande environ 1 h 30. Il faut dimensionner un chauffe-eau solaire pour la cantine, puis expliquer sa commande avec appoint électrique.

Les calculs de résistance thermique, d’éclairement et de chaleur sont courts dès que les données et les unités sont repérées. Les conclusions sur la réglementation, Dialux et CALSOL demandent davantage de lecture. Prévoir un passage sur les documents réponses pour reporter les valeurs, les blocs et les flux demandés. Les seuils et lectures graphiques des solutions proviennent des pages correspondantes du PDF du sujet.

## Partie commune — Analyse thermique et gestion de l’éclairage d’une école

## Partie 1 — L’isolation des bâtiments anciens par l’extérieur (ITE) constitue-t-elle un bon investissement ?

Le calcul de la résistance d’un mur renseigne sur ses déperditions. La validation de la rénovation mobilise aussi des indicateurs à l’échelle du bâtiment et une comparaison de scénarios de travaux. Repérer l’échelle de chaque document facilite les questions Q1.3, Q1.7 et Q1.9.

### Q1.1

> [!INDICATION]
> Dans le diagramme, chercher un bénéfice pour les ressources, un bénéfice pour les usagers et un effet sur les dépenses de l’école.

#### Solution

- **Environnement.** L’isolation limite les déperditions. L’école aura besoin de moins de chaleur pour maintenir la température intérieure, ce qui réduit la consommation de ressources liée au chauffage.
- **Société.** Le cahier des charges prévoit que les personnes à mobilité réduite puissent accéder au réfectoire depuis l’école. L’argument porte sur l’accès au service de restauration.
- **Économie.** Le projet vise à faire baisser de 30 à 50 % la facture énergétique de l’école. Il réduit ainsi les charges de fonctionnement si l’objectif est atteint.

### Q1.2

> [!INDICATION]
> Partir de la branche du DT2 correspondant à une rénovation. Relever dans le DT1 la période de construction, la surface de plancher et le coût des travaux rapporté à la valeur du bâtiment.

#### Solution

L’école existe déjà et le DT1 indique qu’elle a été construite après 1948. Sa surface de plancher est de 1 500 m², supérieure au seuil de 1 000 m². Le coût des travaux dépasse 25 % de la valeur du bâtiment. En suivant successivement ces branches du DT2, on aboutit à la **RT globale de l’existant**, que le dossier rattache à l’arrêté du 13 juin 2008.

> [!METHODE]
> Pour justifier une lecture d’organigramme réglementaire, écrire la donnée du projet, le seuil associé, puis la branche suivie. Les trois décisions sont nécessaires ici.

### Q1.3

> [!INDICATION]
> Distinguer les indicateurs du bâti, de la consommation d’énergie primaire et du confort d’été.

> [!INDICATION]
> Pour chaque scénario, vérifier les deux comparaisons de consommation séparément. Repérer aussi les lignes portant sur l’isolation, les garde-fous et la température d’été.

#### Solution

Le $B_{\mathrm{bio}}$ caractérise les besoins de chauffage, de rafraîchissement et d’éclairage liés à la conception du bâti. La conception doit limiter ces besoins. Dans les tableaux du DT4, le coefficient $U_{\text{bât}}$ évalue l’isolation globale de l’enveloppe. Pour les deux projets, il vaut 0,576 W·m⁻²·K⁻¹, sous le maximum de 0,934 W·m⁻²·K⁻¹.

Le $C_{\mathrm{ep}}$ totalise les consommations d’énergie primaire du chauffage, du refroidissement, de la ventilation, de l’éclairage, de l’ECS et des auxiliaires. Pour une baisse d’au moins 30 %, la première condition est

$$C_{\mathrm{ep,proj}}\leq0{,}70C_{\mathrm{ep,init}}$$

Le DT3 demande une consommation inférieure à la référence calculée pour le scénario. Le tableau du DT4 utilise le test suivant, qui admet l’égalité.

$$C_{\mathrm{ep,proj}}\leq C_{\mathrm{ep,ref}}$$

La température opérative $T_{\mathrm{ic}}$, calculée un jour chaud pendant l’occupation, doit rester inférieure à sa valeur de référence. Des garde-fous imposent des performances minimales aux composants du bâtiment.

| Vérification dans le DT4 | Scénario 1 | Scénario 2 |
| --- | --- | --- |
| Baisse du $C_{\mathrm{ep}}$ initial | 32,58 % | 60,81 % |
| $C_{\mathrm{ep}}$ du projet, en kWh d’énergie primaire par m² et par an | 171,04 | 99,43 |
| $C_{\mathrm{ep}}$ de référence, dans la même unité | 144,26 | 133,47 |
| Isolation globale, garde-fous et confort d’été | Conformes | Conformes |

Le scénario 1 satisfait la baisse minimale de 30 %, mais il échoue à la comparaison avec la référence. **Le scénario 2 est conforme à toutes les conditions.** Il complète l’isolation des murs et de la toiture et le remplacement des menuiseries par une VMC double flux et un éclairage rénové.

### Q1.4

> [!INDICATION]
> Pour chaque ligne du DR1, repérer l’épaisseur, vérifier son unité et la diviser par la conductivité du matériau.

#### Solution

L’épaisseur $e$ est exprimée en mètres et la conductivité $\lambda$ en W·m⁻¹·K⁻¹. Pour une couche homogène, la résistance surfacique est

$$R=\frac{e}{\lambda}$$

| Couche | Application numérique | Résistance à reporter en m²·K·W⁻¹ |
| --- | --- | --- |
| Béton plein armé | $0{,}20/2{,}3$ | **0,087** |
| Polystyrène expansé | $0{,}05/0{,}05$ | **1,00** |
| Panneau sandwich en mousse rigide | $0{,}14/0{,}022$ | **6,36** |

À épaisseur égale, une faible conductivité donne une résistance élevée. Le DR1 écarte la lame d’air et le parement en brique de la somme, puisque l’ensemble est faiblement ventilé et présente une non-étanchéité à l’air.

### Q1.5

> [!INDICATION]
> Suivre la traversée de la paroi de l’air intérieur à l’air extérieur. Repérer les couches qui comptent et les deux résistances données aux interfaces.

#### Solution

Dans le modèle du DR1, le flux traverse les couches successivement. Les résistances sont donc en série. Les termes $R_i$ et $R_e$ rendent compte des échanges entre l’air et les surfaces du mur.

$$R_{\mathrm{therm}}=R_i+R_{\text{béton}}+R_{\text{polystyrène}}+R_{\mathrm{panneau}}+R_e$$

$$R_{\mathrm{therm}}\simeq(0{,}13+0{,}087+1{,}00+6{,}36+0{,}04)\ \mathrm{m^2\cdot K\cdot W^{-1}}$$

$$\boxed{R_{\mathrm{therm}}\simeq7{,}62\ \mathrm{m^2\cdot K\cdot W^{-1}}}$$

Le DT5 fixe la résistance minimale à 2,3 m²·K·W⁻¹ pour le mur rénové. **La valeur obtenue respecte le seuil de la colonne rénovation.** Ce contrôle porte sur une paroi. La vérification globale du projet mobilise les autres critères du DT4.

### Q1.6

> [!INDICATION]
> Chercher successivement le bloc qui reçoit la température extérieure, le bloc qui délivre la chaleur et celui dans lequel la température intérieure est mesurée.

#### Solution

- **A, cadre inférieur.** La température extérieure imposée est représentée par le signal variable. Elle est reliée au bloc de la paroi, dont les paramètres fixent les déperditions.
- **B, cadre supérieur gauche.** Le chauffage et sa commande sont regroupés dans cette zone. La commande reçoit la température intérieure en retour. Elle démarre la chauffe sous 18 °C et la coupe à 20 °C.
- **C, cadre supérieur droit.** Ce cadre regroupe la capacité thermique de l’air de la classe et la mesure de sa température. Cette mesure alimente la boucle de régulation.

| Ligne à renseigner sur le DR2 | Type | Justification |
| --- | --- | --- |
| Conductivité thermique de la paroi | **Interne** | Paramètre du composant paroi |
| Épaisseur de la paroi | **Interne** | Paramètre géométrique de la paroi |
| Variations de la température extérieure | **Externe** | Sollicitation imposée par l’environnement |
| Variations de la température intérieure | **Interne** | État de la salle calculé par le modèle |

### Q1.7

> [!INDICATION]
> Compter les plateaux au niveau 1 sur chacune des courbes de commande du DT6. Utiliser la durée moyenne d’un plateau.

> [!INDICATION]
> Dans le DT4, prendre le même usage avant et après travaux et le scénario déclaré conforme en Q1.3. Comparer le périmètre de ce tableau à celui du DR2.

#### Solution

Avant comme après rénovation, la température intérieure évolue entre 18 et 20 °C. L’écart entre les deux seuils forme une hystérésis. Entre les seuils, la commande conserve son état précédent. Le DT6 montre des refroidissements plus lents après rénovation et un premier démarrage retardé à environ 20 000 s.

Le signal de commande présente 23 impulsions avant travaux et 5 après. Avec une durée moyenne de 305 s, cela donne **7 015 s** et **1 525 s** de chauffe.

$$R_t=\frac{t_{\mathrm{avant}}}{t_{\text{après}}}$$

$$R_t=\frac{23\times305}{5\times305}$$

$$\boxed{R_t=4{,}60}$$

Pour le scénario 2 du DT4, on relève 188,176 à l’état initial et 53,841 pour le projet, dans la seule colonne « Chauffage », en kWh d’énergie primaire par m² et par an.

$$R_c=\frac{188{,}176}{53{,}841}$$

$$\boxed{R_c\simeq3{,}50}$$

Ces rapports correspondent à une baisse d’environ 78 % de la durée de chauffe dans le modèle de la salle et de 71 % de l’énergie primaire de chauffage du bâtiment dans l’étude annuelle. Avec la même puissance de chauffage dans le DR2, la diminution du temps de marche entraîne une diminution proportionnelle de l’énergie délivrée.

Le DR2 résume la classe à la capacité thermique de l’air et aux pertes à travers la paroi. Il utilise un profil extérieur sur 12 h entre 6,5 et 14,5 °C. Les échanges par ventilation ou infiltration, les apports solaires et humains et l’inertie du mobilier et des matériaux y sont omis. Le DT4 couvre le bâtiment entier sur une année avec plusieurs travaux, dont la réfection de la toiture, le changement des menuiseries et la VMC double flux. Ces différences de modèle et de périmètre expliquent que les deux rapports diffèrent.

> [!METHODE]
> À puissance constante, l’énergie délivrée se calcule en multipliant la puissance par le temps de marche. Pour comparer ce résultat à une énergie primaire annuelle, vérifier aussi les pertes, les usages et la période couverte.

### Q1.8

> [!INDICATION]
> Éliminer d’abord le panneau qui dépasse la surcharge autorisée. Pour confirmer le choix, comparer l’indicateur de changement climatique sur la même unité fonctionnelle, puis raisonner à épaisseur égale.

#### Solution

Le DT1 limite la charge additionnelle due à l’isolation à 10 kg·m⁻². Les deux panneaux sont comparés sur 1 m² de paroi pendant 50 ans dans le DT7.

| Panneau | Masse en kg·m⁻² | Changement climatique en kg éq. CO₂ par unité fonctionnelle | Conductivité en W·m⁻¹·K⁻¹ |
| --- | --- | --- | --- |
| Laine de roche et acier | 19,5 | 47,7 | 0,043 |
| Mousse rigide et aluminium | 4,48 | 6,99 | 0,022 |

**Le panneau en mousse rigide à parements en aluminium est le seul qui respecte la surcharge demandée.** Il présente aussi le plus faible impact sur le changement climatique. À 14 cm, la résistance de la mousse est de 6,36 m²·K·W⁻¹, alors qu’une couche de laine de roche de la même épaisseur donnerait environ 3,26 m²·K·W⁻¹ avec la conductivité du DT7. La mousse permet ainsi à la paroi du DR1 de dépasser la résistance exigée.

### Q1.9

> [!INDICATION]
> Reprendre les critères déjà vérifiés. Pour chiffrer l’effet de l’isolant sur les pertes du mur seul, comparer les deux résistances à surface et écart de température fixés.

#### Solution

La paroi initiale comprend le béton, le polystyrène et les deux résistances de surface.

$$R_{\mathrm{avant}}\simeq1{,}26\ \mathrm{m^2\cdot K\cdot W^{-1}}$$

Après travaux, la résistance atteint environ 7,62 m²·K·W⁻¹. À surface et écart de température identiques, la puissance traversant le mur est inversement proportionnelle à sa résistance surfacique.

$$\frac{P_{\text{paroi, après}}}{P_{\text{paroi, avant}}}=\frac{R_{\mathrm{avant}}}{R_{\text{après}}}$$

$$\frac{P_{\text{paroi, après}}}{P_{\text{paroi, avant}}}\simeq0{,}165$$

**Le panneau en mousse rigide convient au projet.** Il respecte les critères thermique et de masse vérifiés, avec un impact climatique inférieur à celui de l’autre panneau sur l’unité fonctionnelle du DT7. La réduction des pertes améliore la tenue de la température entre deux chauffes et diminue les besoins énergétiques. La baisse de 83,5 % calculée porte sur la transmission par ce mur. La baisse de la facture et le temps de retour de l’investissement dépendent des autres dépenses d’énergie et du coût des travaux.

## Partie 2 — L’investissement dans de nouveaux luminaires de technologie DEL est-il nécessaire ?

Le lumen mesure le flux lumineux émis et le lux, le flux reçu par mètre carré. Le rapport du flux émis à la puissance électrique, en lm·W⁻¹, donne l’efficacité lumineuse. Les courbes isolux, elles, indiquent comment l’éclairement se répartit dans la salle.

### Q1.10

> [!INDICATION]
> Lire le coût de la lampe au départ, puis le coût cumulé vers la dixième année. Examiner sur chaque courbe les marques de rachat.

#### Solution

La courbe DEL commence au-dessus de celles des deux autres technologies. Son coût augmente ensuite moins vite. Sur dix ans, la lecture graphique donne environ **20 € pour la DEL**, 25 € pour la fluocompacte et 78 € pour l’halogène. La DEL passe sous la fluocompacte au voisinage du rachat de celle-ci. Le DT8 montre plusieurs rachats pour l’halogène, un pour la fluocompacte et aucun pour la DEL sur la durée représentée.

La technologie DEL présente ainsi **le coût global le plus faible sur la période comparée**. Sa durée de service réduit les rachats et les interventions de remplacement.

> [!METHODE]
> Lire le coût global à une même date pour toutes les options. L’ordonnée combine le coût initial, la consommation et les renouvellements.

### Q1.11

> [!INDICATION]
> Relever dans le DT9 la ligne « Flux lumineux initial » et la ligne « Angle d’ouverture du faisceau de lumière ». Évaluer le cosinus du demi-angle en degrés.

#### Solution

Le flux initial vaut **2 200 lm** et le champ « Angle d’ouverture du faisceau de lumière » indique **120°**. Le plan utile se trouve à 2,8 m du luminaire. Le modèle prescrit par l’énoncé donne

$$E=\frac{\Phi\cos(\alpha/2)}{d^2}$$

$$E=\frac{2200\cos(60^\circ)}{2{,}8^2}\ \mathrm{lx}$$

$$\boxed{E\simeq140{,}3\ \mathrm{lx}}$$

> [!PIEGE]
> Le DT9 contient également la caractéristique « Faisceau du luminaire » de 90°. Le calcul demandé utilise les 120° de la ligne « Angle d’ouverture du faisceau de lumière ».

### Q1.12

> [!INDICATION]
> Isoler la surface dans la relation entre flux et éclairement. Garder l’éclairement de Q1.11 avant arrondi pour le quotient.

#### Solution

L’éclairement d’un lumen réparti sur un mètre carré vaut un lux. Le modèle assimile l’éclairement calculé à un éclairement moyen sur une surface équivalente.

$$S=\frac{\Phi}{E}$$

$$\boxed{S\simeq15{,}68\ \mathrm{m^2}}$$

Cette surface sert au calcul théorique du nombre de luminaires. Pour voir comment les zones éclairées se recouvrent réellement dans la salle, on utilise les isolux du DT10.

### Q1.13

> [!INDICATION]
> Identifier la valeur cible dans le DT1 et faire le quotient avec l’éclairement d’un seul luminaire.

> [!INDICATION]
> Dans le DT10, suivre les courbes au centre de la salle. Chercher à partir de quel plan le seuil est satisfait entre les luminaires aussi bien qu’à leur aplomb.

#### Solution

L’exigence du DT1 est de 300 lx sur les plans d’activité. Les 140,3 lx calculés pour un seul luminaire sont insuffisants. Les contributions des luminaires peuvent s’additionner sur le plan d’activité.

$$f=\frac{E_{\text{exigé}}}{E_{\mathrm{luminaire}}}$$

$$f\simeq\frac{300}{140{,}3}$$

$$\boxed{f\simeq2{,}14}$$

| Implantation du DT10 | Lecture de la zone centrale |
| --- | --- |
| 1, 19 luminaires | Les valeurs restent sous le seuil, avec des îlots à 240 lx. |
| 2, 29 luminaires | Des îlots atteignent 300 lx. Des zones intermédiaires descendent à 240 lx. |
| 3, 41 luminaires | L’isolux de 350 lx entoure une zone centrale continue. Les valeurs s’abaissent en périphérie. |
| 4, 54 luminaires | La zone centrale est davantage éclairée, avec un nombre d’appareils supérieur. |

**L’implantation 3 est le meilleur choix pour la zone centrale d’activité.** Elle assure la continuité d’un éclairement d’au moins 300 lx dans cette zone avec le plus petit effectif parmi les implantations comparées qui y parviennent.

### Q1.14

> [!INDICATION]
> Calculer combien de surfaces élémentaires entrent dans la salle, puis appliquer le facteur prescrit. Choisir un arrondi qui préserve le minimum demandé.

#### Solution

La surface unitaire de Q1.12 vaut 15,68 m². Le quotient de 215 m² par cette surface donne le nombre théorique à éclairement unitaire. Multiplier par le facteur imposé de 2,15 modélise l’apport supplémentaire nécessaire.

$$N_{\mathrm{th}}=f\frac{S_{\mathrm{salle}}}{S}$$

$$N_{\mathrm{th}}\simeq29{,}48$$

Le plus petit entier suffisant est **30 luminaires**. Ce dimensionnement traite la salle comme une surface totale. Les courbes Dialux portent sur la distribution spatiale et peuvent conduire à un autre effectif pour garantir la couverture de la zone centrale.

### Q1.15

> [!INDICATION]
> Pour calculer une augmentation relative, rapporter l’écart entre les deux efficacités à la valeur de départ.

#### Solution

Le DT9 donne une efficacité lumineuse initiale de **107 lm·W⁻¹** pour le modèle Philips. Les anciens tubes sont à 80 lm·W⁻¹. En prenant l’efficacité des tubes pour référence, on obtient

$$g=\frac{\eta_{\mathrm{DEL}}-\eta_{\mathrm{tubes}}}{\eta_{\mathrm{tubes}}}$$

$$g=\frac{107-80}{80}$$

$$\boxed{g=33{,}75\,\%}$$

À flux donné, une efficacité plus élevée permet de fournir le même flux avec une puissance moindre. Le pourcentage calculé exprime la hausse du nombre de lumens par watt.

### Q1.16

> [!INDICATION]
> Transformer la puissance totale en kW et calculer le total d’heures d’ouverture. Déterminer ensuite la part de l’énergie initiale qui reste à consommer.

#### Solution

La puissance électrique absorbée est de 20,5 W par luminaire. On multiplie par l’effectif de 30 fixé dans cette question.

$$P_{\mathrm{totale}}=30\times20{,}5\ \mathrm{W}$$

$$P_{\mathrm{totale}}=0{,}615\ \mathrm{kW}$$

Les heures annuelles d’ouverture sont obtenues en multipliant les 5 jours hebdomadaires, les 10 h par jour et les 36 semaines.

$$t=1\,800\ \mathrm{h}$$

À pleine puissance pendant cette durée, l’énergie serait

$$E_0=P_{\mathrm{totale}}t$$

$$E_0=1\,107\ \mathrm{kWh}$$

La gestion économise 60 % de $E_0$. L’énergie consommée et le gain financier sont donc

$$E_{\text{gérée}}=0{,}40E_0$$

$$\boxed{E_{\text{gérée}}=442{,}8\ \mathrm{kWh}}$$

$$\Delta E=0{,}60E_0$$

$$\Delta E=664{,}2\ \mathrm{kWh}$$

$$\boxed{\text{Économie annuelle}=132{,}84\ \text{euros}}$$

> [!PIEGE]
> Les 60 % correspondent aux kWh évités. Le tarif de 0,20 € par kWh s’applique donc aux 664,2 kWh pour calculer l’économie.

### Q1.17

> [!INDICATION]
> Pour chaque exigence d’éclairage du DT1, associer une preuve du niveau lumineux ou un moyen de commande.

#### Solution

Pour le confort visuel, le DT1 prescrit **300 lx sur les plans d’activité**. Le luminaire à DEL atteint cet objectif avec l’implantation 3 sur la zone centrale étudiée. Pour la gestion, la fiche du DT9 indique une interface DALI et une capacité de gradation. On peut donc réduire l’éclairage artificiel quand les trois puits de lumière fournissent un apport suffisant, et commander l’allumage selon les horaires et la présence.

Le choix répond ainsi aux exigences d’éclairement et de gestion. L’économie de 60 % retenue pour le calcul de Q1.16 est une hypothèse sur la consommation d’éclairage pour le cas à 30 luminaires. L’évaluation de la facture de toute l’école demande aussi les consommations et coûts des autres postes.

## Partie spécifique — Des calories pour la restauration

## Partie A — Comment produire de l’eau chaude à partir de l’énergie solaire ?

On passe du service rendu, le volume d’eau chaude demandé, à l’énergie nécessaire et au choix d’une combinaison ballon-capteurs. Le taux de couverture solaire est la part des besoins énergétiques que les capteurs fournissent dans le scénario étudié.

### QA.1

> [!INDICATION]
> Dans le DTS1, chercher le type de cantine qui correspond à la remise en température de plats livrés. Calculer le volume d’eau nécessaire pour tous les repas de la journée, puis repérer la tranche correspondante dans le tableau du DTS2.

#### Solution

Une centrale prépare les plats, que le personnel réchauffe à l’école. Le cas « Cantine — Cuisine de réchauffage » du DTS1 demande **3 L d’eau à 60 °C par repas**. Un seul service fournit 120 repas.

$$V_{\mathrm{jour}}=120\times3\ \mathrm{L}$$

$$\boxed{V_{\mathrm{jour}}=360\ \mathrm{L}}$$

Le besoin appartient à la tranche 350 à 400 L par jour du DTS2, qui conduit à un **ballon de stockage de 500 L**.

| Technologie | Capteurs préconisés dans cette tranche du DTS2 |
| --- | --- |
| Vitosol 100, capteur plan | Trois SV1 ou trois SH1 |
| Vitosol 200, capteur à tubes | Un capteur de 2 m² et un de 3 m² |
| Vitosol 300, capteur à tubes | Un capteur de 2 m² et un de 3 m² |

Le texte du DTS2 donne aussi une règle indicative de 1,5 à 2 fois le besoin journalier pour viser 60 % de couverture, soit 540 à 720 L ici. Pour le choix concret demandé, on utilise le tableau par tranches, qui donne également les références des capteurs.

### QA.2

> [!INDICATION]
> Calculer la masse d’eau à partir du volume en m³. Le chauffage porte sur un écart de température.

> [!INDICATION]
> Après conversion en kWh, multiplier le besoin quotidien par le nombre donné de jours de service.

#### Solution

La masse d’eau est obtenue avec un volume de 0,360 m³ et une masse volumique de 1 000 kg·m⁻³.

$$m=\rho V$$

$$m=360\ \mathrm{kg}$$

L’écart entre 10 et 60 °C vaut 50 K. Avec la capacité thermique massique de l’eau ramenée à 4,185 kJ·kg⁻¹·K⁻¹, le besoin thermique quotidien est

$$Q_{\mathrm{jour}}=mC\Delta T$$

$$Q_{\mathrm{jour}}=75\,330\ \mathrm{kJ}$$

Un kilowattheure équivaut à 3 600 kJ.

$$Q_{\mathrm{jour}}=20{,}925\ \mathrm{kWh}$$

Le calendrier comprend cinq services par semaine pendant 35 semaines, soit 175 jours.

$$Q_{\mathrm{an}}=175Q_{\mathrm{jour}}$$

$$\boxed{Q_{\mathrm{an}}\simeq3\,662\ \mathrm{kWh}}$$

> [!METHODE]
> Dans $Q=mC\Delta T$, l’unité de $C$ fixe celle du résultat en joules ou en kilojoules. L’écart numérique est le même en kelvins et en degrés Celsius.

### QA.3

> [!INDICATION]
> À un même écart de température, comparer les trois ordonnées du DTS4. Vérifier si le classement change sur le domaine représenté.

#### Solution

Les trois rendements diminuent quand l’écart entre le capteur et l’air ambiant augmente. À éclairement solaire fixé, un capteur plus chaud perd davantage de chaleur vers l’extérieur. Dans le DTS4, **le Vitosol 200 a le rendement le plus élevé sur toute la plage tracée** et sa performance se maintient mieux que celle du capteur plan Vitosol 100 quand l’écart augmente. On retient donc le Vitosol 200 pour la suite.

### QA.4

> [!INDICATION]
> Relever les trois coefficients du Vitosol 200 dans le DTS3. Convertir le rendement optique au format décimal avant de soustraire les deux contributions de perte.

#### Solution

Le rendement optique est de 83,8 %, soit 0,838 en écriture décimale. Le coefficient $k_1$ vaut 1,18 W·m⁻²·K⁻¹ et $k_2$ vaut 0,0066 W·m⁻²·K⁻². L’irradiance de référence vaut 1 000 W·m⁻².

$$\eta=\eta_0-k_1\frac{\Delta T}{E_0}-k_2\frac{(\Delta T)^2}{E_0}$$

$$\eta(10\ \mathrm{K})=0{,}838-\frac{1{,}18\times10}{1000}-\frac{0{,}0066\times10^2}{1000}$$

$$\boxed{\eta(10\ \mathrm{K})=0{,}82554}$$

Reporter **0,82554** dans la colonne 10 du DRS1, soit environ 82,55 %. À écart nul, les deux termes de perte s’annulent et on retrouve 0,838. Le même calcul à 20 K donne 0,81176, ce qui vérifie la cohérence avec l’autre valeur du tableau.

### QA.5

> [!INDICATION]
> Identifier le terme constant et le coefficient linéaire dans la formule de rendement simplifiée. Pour le coloriage, fixer d’abord la frontière du système étudié.

#### Solution

En négligeant le terme quadratique, le rendement se réduit à son terme optique diminué des pertes linéaires.

$$\eta\simeq\eta_0-k_1\frac{\Delta T}{E_0}$$

Le DTS5 nomme le terme optique $B$ et le coefficient de pertes $K$. Pour le Vitosol 200, inscrire

$$\boxed{B=0{,}838}$$

$$\boxed{K=1{,}18\ \mathrm{W\cdot m^{-2}\cdot K^{-1}}}$$

| Couleur du DRS2 | Champs à entourer | Raison |
| --- | --- | --- |
| **Bleu** | Ville de Lille, masque réglé sur « non », albédo du sol 0,5 | Environnement et conditions d’ensoleillement |
| **Bleu** | Besoin de 360 L par jour à 60 °C | Demande imposée par l’usage |
| **Vert** | Inclinaison de 25°, orientation sud, surface de 5,28 m² | Géométrie de l’installation étudiée |
| **Vert** | $B$ et $K$ | Caractéristiques du capteur choisi |

On considère ici le champ de capteurs installé comme système. Son orientation et son inclinaison sont alors des réglages d’implantation propres à ce champ. Les 5,28 m² sont la surface renseignée dans CALSOL. Le tableau DTS2 servait à choisir des tailles nominales.

### QA.6

> [!INDICATION]
> Dans le DTS6, comparer apports et besoins pour l’année, puis pour un mois d’été et un mois d’hiver. Identifier ce qui doit fournir le solde.

> [!INDICATION]
> Comparer le calendrier de QA.2 au profil de consommation utilisé dans la simulation. Repérer à quelles références sont rattachés les gains économiques et climatiques.

#### Solution

La simulation indique des besoins annuels de **7 624 kWh** et des apports solaires de **3 158 kWh**.

$$\tau_{\mathrm{solaire}}=\frac{E_{\mathrm{solaire}}}{E_{\mathrm{besoins}}}$$

$$\boxed{\tau_{\mathrm{solaire}}\simeq41{,}4\,\%}$$

$$E_{\mathrm{appoint}}=E_{\mathrm{besoins}}-E_{\mathrm{solaire}}$$

$$\boxed{E_{\mathrm{appoint}}=4\,466\ \mathrm{kWh}}$$

L’installation reste sous le taux indicatif de 60 % mentionné au DTS2. La couverture mensuelle passe par exemple de 8,9 % en décembre à 76,8 % en juin. L’appoint reste nécessaire, surtout en hiver. La couverture annuelle se calcule avec les énergies cumulées, ce qui donne à chaque mois un poids proportionnel à ses besoins.

Dans ce scénario, CALSOL estime le coût annuel d’appoint évité à 316 €. Il donne un temps de retour brut de 8,4 ans et un temps de retour actualisé de 10,8 ans. Le tableau climatique applique différents facteurs d’émission à l’énergie évitée. Selon la référence retenue, on obtient par exemple 281 kg de CO₂ évités par an avec l’électricité moyenne française ou 641 kg avec le gaz naturel.

Le paramétrage utilise un climat de référence pour Lille, une orientation sud, une inclinaison de 25° et aucun masque. Les pertes du capteur sont modélisées de façon simplifiée. Le total des besoins est cohérent avec une demande d’environ 360 L chaque jour de l’année. Le service réel, calculé en QA.2, s’étale sur 175 jours et représente environ 3 662 kWh avec une eau entrante fixée à 10 °C. Le calendrier scolaire change à la fois la demande et la part des apports solaires réellement utilisables, en particulier l’été. Les estimations de retour et de CO₂ restent liées au coût et au facteur d’émission de l’énergie d’appoint.

## Partie B — Comment piloter une installation bi-énergie ?

Les capteurs solaires et la résistance électrique apportent de la chaleur au même ballon. Les sondes renseignent le régulateur sur le besoin de chauffe et sur la possibilité de récupérer de la chaleur dans le circuit solaire.

### QB.1

> [!INDICATION]
> Pour chaque flèche du DTS7, identifier le composant ou le flux désigné, puis indiquer son rôle dans le transfert d’énergie ou la commande.

#### Solution

- **A, apport solaire au capteur.** Le capteur absorbe le rayonnement et transmet la chaleur au fluide caloporteur. Le fluide circule vers l’échangeur du ballon.
- **B, résistance électrique.** Elle convertit l’énergie électrique du réseau en énergie thermique par effet Joule. Cette chaleur constitue l’appoint de l’eau chaude sanitaire.
- **C, régulateur.** Il reçoit les informations des sondes de température, les exploite avec la consigne et commande la pompe du circuit solaire ainsi que la distribution électrique à l’appoint.

### QB.2

> [!INDICATION]
> Suivre les deux trajets qui alimentent le ballon en chaleur. Identifier la forme de l’énergie avant et après chaque conversion.

#### Solution

Les quatre cases du DRS4 se complètent ainsi.

| Flux repéré | Forme de l’énergie |
| --- | --- |
| Entrée du capteur solaire | **Lumineuse**, ou rayonnante |
| Sortie de l’échangeur vers le ballon | **Thermique** |
| Sortie de « Distribuer » vers la résistance | **Électrique** |
| Sortie de la résistance vers le ballon | **Thermique** |

Entourer en bleu les deux trajets de la **chaîne de puissance**.

- Le capteur solaire reçoit le rayonnement et chauffe le caloporteur. La pompe met le fluide en circulation pour transporter l’énergie thermique jusqu’à l’échangeur, qui la transmet au ballon.
- Le réseau électrique alimente le bloc « Alimenter ». Le bloc « Distribuer » relie la source à la résistance sur ordre du régulateur. La résistance apporte la chaleur au ballon.

Les sondes et le régulateur constituent la chaîne d’information. Les ordres envoyés à la pompe et au bloc « Distribuer » sont des signaux de commande.

### QB.3

> [!INDICATION]
> Lire le signe de chaque entrée du premier comparateur. Vérifier la condition de demande de chauffe, puis examiner le rôle du second comparateur.

#### Solution

La consigne d’usine à inscrire sur le DRS3 est **60 °C**. Le premier comparateur calcule l’écart entre la consigne et la température de l’eau du ballon.

$$\varepsilon=T_{\mathrm{consigne}}-T_{\mathrm{ECS}}$$

$$\varepsilon=60\,^\circ\mathrm{C}-55\,^\circ\mathrm{C}$$

$$\boxed{\varepsilon=5\ \mathrm{K}}$$

La demande de chauffe est présente quand l’écart est positif. Dans la case $\varepsilon>\ldots$, la valeur à inscrire est donc **0 K**. L’écart calculé de 5 K satisfait ce premier test.

Le second comparateur évalue la possibilité de transmettre de la chaleur au ballon.

$$\Delta T_{\mathrm{solaire}}=T_{\mathrm{fluide}}-T_{\mathrm{ECS}}$$

Si le fluide est plus chaud que les 55 °C du ballon, inscrire **« activée »** dans la case de la pompe. Si sa température est de 55 °C ou moins, inscrire **« arrêtée »**. L’énoncé de la question B.3 donne la température de l’ECS et laisse celle du fluide indéterminée. L’activation suppose donc un apport solaire disponible.

### QB.4

> [!INDICATION]
> Distinguer l’information qui établit le besoin de chauffe de celle qui renseigne sur la disponibilité de l’énergie solaire.

#### Solution

La consigne fixe la température à atteindre. La sonde du ballon permet au régulateur de savoir si l’eau est trop froide. La sonde des capteurs indique si le circuit solaire peut transférer de la chaleur vers l’eau du ballon.

**Distribuer l’énergie électrique à la résistance si l’eau est sous la consigne et que l’apport solaire est absent ou insuffisant.** Lorsque les capteurs sont à une température inférieure ou égale à celle du ballon, ils ne peuvent pas le réchauffer par échange thermique. Si l’eau est encore sous la consigne dans ce cas, le régulateur demande l’appoint. Il coupe la demande à la consigne.

## Bilan

- **Isolation et chauffage.** Associer les résistances en série puis comparer le résultat au seuil applicable au mur. Pour juger l’ensemble d’une rénovation, examiner aussi l’énergie primaire, le confort d’été et les garde-fous. En Q1.7, la durée de marche et la consommation annuelle se rapportent à deux modèles distincts.
- **Éclairage.** Vérifier les unités photométriques et conserver la précision du calcul jusqu’au choix d’un nombre entier d’appareils. La carte d’isolux permet ensuite de vérifier si les plans d’activité reçoivent l’éclairement requis.
- **Production solaire.** Relier le volume d’ECS à l’énergie de chauffe, le rendement à l’écart de température et la couverture au calendrier d’utilisation. En QA.6, les cumuls annuels permettent de chiffrer le besoin d’appoint.
- **Régulation.** Sur un schéma-bloc, chaque comparateur répond à une question physique. Ici, il faut savoir si le ballon demande de la chaleur et si le fluide solaire est assez chaud pour lui en fournir.
