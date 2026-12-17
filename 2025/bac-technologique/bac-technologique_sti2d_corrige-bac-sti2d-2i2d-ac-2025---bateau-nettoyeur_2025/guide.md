# Bac technologique STI2D — Corrigé — bac STI2D 2I2D AC 2025 - Bateau nettoyeur 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/387c1eda223c0a1c1d6e07fd37bec615845e9e83#diff-d5fed43620ba112adcd9bc2336bf3160dba2ea02abd8df5e7bc4ee781225057c) |

## Présentation du sujet

Le Manta est un projet de catamaran capable de récupérer les plastiques flottants, puis de les trier et de les valoriser à bord. À quai, le bateau reçoit aussi du public. Comment évaluer l’effet réel de la collecte et vérifier que le bateau peut assurer ces missions ?

L’épreuve de 2I2D, enseignement spécifique Architecture et construction, dure **4 h**. Les **35 questions** se répartissent en deux ensembles indépendants, à traiter sur des copies séparées, dans l’ordre de son choix. Les documents réponses sont à rendre avec la copie. La calculatrice en mode examen ou de type collège est autorisée.

| Ensemble | Travail demandé | Temps indicatif |
|---|---|---|
| Partie commune, 12 points | Évaluer l’effet du projet, calculer des masses et des énergies, estimer la rentabilité, choisir la coque | 2 h 30 |
| Partie spécifique, 8 points | Vérifier l’accès à bord, modéliser la passerelle et calculer les apports de chaleur dans une cabine | 1 h 30 |

La difficulté principale est de savoir **quelles données garder d’une question à l’autre**. On étudie d’abord les filets seuls, puis les quatre moyens de collecte réunis. De même, la charge d’exploitation et la charge de calcul d’un profilé interviennent à des étapes différentes.

Les lectures du DT4 en Q2.1, du DT3 en Q3.3 et du DTS1 en QA.1 et QA.2 sont de bons points de départ. Prévoir du temps pour compléter les tableaux et les tracés. En cas de blocage, les valeurs fournies pour la suite permettent de reprendre en Q2.4, Q3.7, QB.4, QB.5 ou QC.3.

## Partie commune — Le bateau nettoyeur des mers

Les documents techniques DT1 à DT5 présentent les besoins, les équipements et les matériaux. Les trois documents réponses DR1 à DR3 servent respectivement à lire la capacité de traitement, à établir le bilan énergétique et à comparer les matériaux.

## Partie 1 — Comment agir durablement sur la dépollution des océans ?

On évalue le projet à deux échelles, celle de la zone où intervient le bateau et celle de l’ensemble des océans. Le calcul de la part collectée permet ensuite de discuter l’intérêt des autres missions.

### Q1.1

> [!INDICATION]
> Dans le DT1, repérer ce qui concerne les activités économiques, les conditions de vie des personnes et les espèces animales. Chercher deux faits distincts par catégorie.

#### Solution

Le développement durable conduit à examiner les conséquences économiques, sociales et environnementales d’un projet. Les six constats suivants, tirés du DT1, justifient la lutte contre la pollution plastique.

| Pilier | Premier argument | Deuxième argument |
|---|---|---|
| **Économique** | La pêche et le tourisme supportent un coût estimé à 13 milliards d’euros. | À l’horizon 2040, les volumes à gérer pourraient faire peser sur les entreprises et les États un risque annuel de 670 milliards de dollars américains. |
| **Social** | Une personne ingère ou inhale environ 121 000 microparticules de plastique par an. | Dans les communautés peu équipées, cette pollution menace l’accès à l’eau potable et complique la lutte contre les maladies. |
| **Environnemental** | Environ 3 800 espèces animales sont touchées. | La pollution plastique entraîne la mort d’environ 1,5 million d’animaux par an. |

> [!METHODE]
> Conserver le contexte du chiffre. Un coût estimé pour deux secteurs et un risque annuel projeté pour 2040 sont deux arguments différents. Leur addition n’aurait pas de sens.

### Q1.2

> [!INDICATION]
> Ramener les deux masses à une période commune. Combien y a-t-il de minutes dans une année de 365 jours ?

> [!INDICATION]
> Pour le pourcentage, identifier la masse qui représenterait 100 % si l’on récupérait tout ce qui est rejeté pendant cette année.

#### Solution

**Rappel de cours.** À débit massique constant $D$, la masse écoulée pendant la durée $t$ vaut $M=Dt$. Le débit annoncé est de 17 tonnes par minute. Il faut donc exprimer la durée en minutes.

$$t=365\times24\times60\ \mathrm{min}$$

Une année compte ainsi 525 600 minutes. La masse rejetée est

$$M_{\mathrm{rejets}}=17\times525\,600\ \mathrm t$$

$$\boxed{M_{\mathrm{rejets}}=8\,935\,200\ \mathrm t}$$

La mise en situation fixe un objectif de 500 t par an. On rapporte cette quantité à la masse rejetée pendant la même année.

$$r=\frac{M_{\mathrm{objectif}}}{M_{\mathrm{rejets}}}$$

$$r=\frac{500}{8\,935\,200}\simeq 0{,}000056$$

$$\boxed{r\simeq 0{,}0056\,\%}$$

> [!PIEGE]
> Pour écrire le rapport en pourcentage, multiplier sa valeur décimale par 100 puis ajouter le signe %. Pour contrôler l’ordre de grandeur, calculer la masse rejetée en une demi-heure. Elle est déjà voisine de la collecte annuelle visée.

### Q1.3

> [!INDICATION]
> Partir de l’exigence « Dépolluer les océans » du DT2. Suivre les branches qui restent après avoir écarté la collecte et le traitement. Relier ensuite chaque mission aux personnes accueillies à bord.

#### Solution

Trois autres exigences apparaissent au premier niveau du DT2.

- **Naviguer en haute mer** pour rejoindre les lieux d’intervention en utilisant le moins d’énergie possible.
- **Limiter l’empreinte carbone** en exploitant le vent et en produisant de l’électricité à bord.
- **Sensibiliser les populations** en accueillant du public à quai pour des conférences et des activités pédagogiques.

La mise en situation et le laboratoire du DT3 indiquent que le Manta doit aussi **accueillir des équipes scientifiques** pour localiser les nappes de déchets, mesurer leur importance et en déterminer la composition.

> [!METHODE]
> Une exigence décrit ce que le bateau doit permettre. Un équipement indique comment il le permet. La salle de conférence, par exemple, sert la mission de sensibilisation.

### Q1.4

> [!INDICATION]
> Utiliser le pourcentage précédent pour apprécier l’effet direct. Chercher ensuite ce qui peut agir sur les futurs rejets, même lorsque le Manta reste à quai.

#### Solution

Même si le bateau atteint 500 t par an, il récupère à peine **0,006 % des rejets mondiaux annuels**. Sa collecte peut avoir un effet local dans une nappe dense, mais un bateau seul modifie très peu le bilan mondial.

Les missions scientifiques aident à cibler les zones d’intervention. À quai, l’éducation du public et la démonstration de solutions de traitement peuvent contribuer à limiter les rejets futurs. **L’intérêt global du Manta tient à l’association du nettoyage, de la recherche et de la prévention.**

## Partie 2 — En quoi les 4 modes de collecte permettent une récupération suffisante des déchets ?

Pour les filets, le déplacement du bateau permet de calculer une aire, puis une masse. Il faut ensuite vérifier que l’usine embarquée peut suivre le rythme de l’ensemble des moyens de collecte.

### Q2.1

> [!INDICATION]
> Dans le DT4, classer les moyens selon la position des déchets par rapport au bateau, leur encombrement et la profondeur de la zone d’intervention.

#### Solution

| Moyen de collecte | Utilisation |
|---|---|
| **Tapis roulants inclinés** | Ils remontent les déchets qui passent entre les coques, sous la plateforme. |
| **Système de collecte de surface à filets** | Les filets traînés à l’arrière balaient une bande de 58 m et récupèrent les déchets flottants jusqu’à 1 m de profondeur. |
| **Grue arrière** | Elle soulève les débris trop volumineux pour les autres dispositifs. |
| **Deux bateaux polyvalents Mobula** | Ils récupèrent des déchets de différentes tailles et des hydrocarbures dans les endroits étroits ou peu profonds où le Manta manœuvre difficilement. |

Les deux Mobula remplissent la même fonction et constituent un seul des quatre moyens demandés.

### Q2.2

> [!INDICATION]
> Imaginer la bande de mer couverte en une heure. Relever sa largeur dans le bloc « Système de collecte de surface » du DT3 et déterminer sa longueur avec la conversion de l’énoncé.

#### Solution

Le sujet donne un facteur $k$ de 1,857 km/h par nœud. Pour une vitesse $v_{\mathrm{nd}}$ de 2,5 nœuds, on obtient

$$V_C=k\,v_{\mathrm{nd}}$$

$$V_C=1{,}857\times2{,}5\ \mathrm{km\,h^{-1}}$$

$$\boxed{V_C\simeq 4{,}64\ \mathrm{km\,h^{-1}}}$$

En une heure, le bateau parcourt 4,6425 km. L’envergure de 58 m correspond à une largeur de 0,058 km. L’aire d’un rectangle étant le produit de sa longueur par sa largeur, la surface balayée par unité de temps vaut

$$S_R=L_m V_C$$

$$S_R=0{,}058\times4{,}6425\ \mathrm{km^2\,h^{-1}}$$

$$\boxed{S_R\simeq 0{,}269\ \mathrm{km^2\,h^{-1}}}$$

> [!PIEGE]
> La profondeur du filet serait utile pour calculer un volume d’eau. La densité de déchets est ici donnée par kilomètre carré. Seule la surface horizontale intervient.

### Q2.3

> [!INDICATION]
> La densité indique la masse présente sur un kilomètre carré. Quelle fraction de ce kilomètre carré les filets couvrent-ils en une heure ?

> [!INDICATION]
> Rechercher dans le DT4 la durée effective de fonctionnement des filets pendant une journée. Convertir la masse en tonnes à la fin du calcul.

#### Solution

**Rappel de cours.** Pour une densité surfacique uniforme $\sigma_d$, la masse disponible sur l’aire $S$ vaut $\sigma_d S$. Pendant une durée $\Delta t$ exprimée en heures, le système couvre l’aire $S_R\Delta t$.

$$M=\sigma_d S_R\Delta t$$

Avec la densité de 250 kg/km² et la surface horaire arrondie de Q2.2, on obtient en une heure

$$M_h\simeq 250\times0{,}269\times1\ \mathrm{kg}$$

$$\boxed{M_h\simeq 67{,}3\ \mathrm{kg}}$$

Les filets fonctionnent 20 h sur 24. En gardant les 67,25 kg obtenus avant l’arrondi au dixième, la masse quotidienne en tonnes est

$$M_j\simeq\frac{67{,}25\times20}{1\,000}\ \mathrm t$$

$$\boxed{M_j\simeq 1{,}345\ \mathrm t}$$

Le calcul avec 0,269265 km²/h donne 67,31625 kg en une heure et 1,346325 t en vingt heures. Dans les deux cas, **les filets seuls récupèrent environ 1,35 t par jour**.

### Q2.4

> [!INDICATION]
> Distinguer le temps de fonctionnement des filets du temps pendant lequel l’usine est disponible. Sur le DR1, partir de la durée de fonctionnement de l’usine.

> [!INDICATION]
> Projeter le point d’intersection avec la droite sur l’axe des masses. Pour conclure, chercher dans l’énoncé la collecte journalière de l’ensemble du bateau.

#### Solution

L’unité de conversion s’arrête pour maintenance et fonctionne **22 h par jour**. Sur le DR1, on trace la verticale passant par 22 h jusqu’à la droite de traitement. On revient horizontalement à gauche vers l’axe des tonnes. Il faut conserver ces deux traits de construction.

```text
Masse traitée (t)
                          /
1,75 ├··················●
     │                / ⋮
     │              /   ⋮
     └──────────────────┴──── Durée (h)
                        22
```

La lecture donne environ **1,75 t en 22 h**. Les quatre modes de collecte réunis fournissent 1,70 t par jour. La marge quotidienne vaut donc

$$m_{\mathrm{marge}}=m_{\mathrm{traitable}}-M_{\mathrm{tdr}}$$

$$m_{\mathrm{marge}}\simeq 0{,}05\ \mathrm t$$

**L’unité suffit**, avec une marge d’environ 50 kg par jour.

> [!PIEGE]
> La valeur de 1,70 t inclut les déchets ramenés par les filets. Lui ajouter la masse de Q2.3 reviendrait à compter deux fois une partie des déchets.

### Q2.5

> [!INDICATION]
> Repérer à la fin du DT4 le nombre de jours effectivement consacrés à la collecte. Distinguer la masse qui arrive à l’usine de la masse maximale qu’elle pourrait accepter.

#### Solution

Le Manta collecte des déchets 300 jours par an. Pour une masse journalière $M_{\mathrm{tdr}}$ de 1,70 t, on obtient

$$M_{\mathrm{tot}}=N_{\mathrm{jours}}M_{\mathrm{tdr}}$$

$$M_{\mathrm{tot}}=300\times1{,}70\ \mathrm t$$

$$\boxed{M_{\mathrm{tot}}=510\ \mathrm t}$$

L’usine a la capacité de traiter toute cette masse d’après Q2.4. **L’objectif annuel de 500 t est dépassé de 10 t**, soit de 2 %.

> [!METHODE]
> Pour vérifier un objectif de production, examiner successivement l’approvisionnement et la capacité de traitement. Multiplier la capacité maximale par le nombre de jours ne suffit pas à établir qu’on disposera d’assez de matière.

## Partie 3 — Comment quantifier et qualifier la rentabilité des équipements de production d’énergie renouvelable sur le Manta ?

On complète d’abord le DR2 pour un transit de 21 jours. On évalue ensuite la dépense de fioul que la production embarquée permet d’éviter et le temps nécessaire pour récupérer l’investissement.

**Rappel de cours.** La puissance caractérise le rythme de production de l’énergie. Une puissance moyenne en kW multipliée par une durée en heures donne une énergie en kWh. Un MWh représente 1 000 kWh.

### Q3.1

> [!INDICATION]
> Associer la puissance moyenne photovoltaïque à la durée pendant laquelle l’ensoleillement permet de la produire.

#### Solution

Chaque journée comporte 6 h de production photovoltaïque à la puissance moyenne de 110 kW. L’énergie correspondante vaut

$$E_{\mathrm{PV},j}=P_{\mathrm{moy}}\,t_{\mathrm{soleil}}$$

$$E_{\mathrm{PV},j}=110\times6\ \mathrm{kWh}$$

$$\boxed{E_{\mathrm{PV},j}=660\ \mathrm{kWh}}$$

> [!PIEGE]
> Une puissance de 110 kW figure parmi les données. Le résultat du produit par six heures doit porter l’unité d’une énergie.

### Q3.2

> [!INDICATION]
> La valeur précédente couvre déjà une journée entière. Combien de fois cette journée type se répète-t-elle ?

#### Solution

Pour les 21 jours de transit, les panneaux produisent

$$E_{\mathrm{PV}}=N_{\mathrm{jours}}\,E_{\mathrm{PV},j}$$

$$E_{\mathrm{PV}}=21\times660\ \mathrm{kWh}$$

$$\boxed{E_{\mathrm{PV}}=13\,860\ \mathrm{kWh}}$$

Cette valeur occupe la dernière case de la ligne photovoltaïque du DR2. Les trois cases grisées restent vides. La durée quotidienne d’ensoleillement a déjà été prise en compte.

### Q3.3

> [!INDICATION]
> Comparer les blocs de production du DT3 aux lignes déjà renseignées du DR2. Regarder si une puissance est donnée par appareil ou pour l’installation entière.

#### Solution

Les lignes des panneaux et de la valorisation des déchets sont déjà identifiées. Le DT3 donne les deux autres lignes du DR2.

| Équipement embarqué | Puissance maximale disponible | Taux de disponibilité |
|---|---:|---:|
| **Éoliennes à axe vertical** | **12 kW** | **25 %** |
| **Hydrogénérateurs** | **160 kW** | **83 %** |

Les 12 kW indiqués « au total » englobent les deux machines.

### Q3.4

> [!INDICATION]
> Partir de la définition du taux de disponibilité. Isoler la puissance réellement disponible et penser à convertir le pourcentage en fraction.

#### Solution

Pour une disponibilité de $d$ pour cent, la fraction de puissance utilisable est $d/100$. La puissance à reporter est donc

$$P_{\mathrm{dispo}}=P_{\max}\frac{d}{100}$$

| Équipement | Calcul en kW | Puissance disponible |
|---|---:|---:|
| Éoliennes | 12 × 0,25 | **3 kW** |
| Hydrogénérateurs | 160 × 0,83 | **132,8 kW**, soit **133 kW** à l’unité près |
| Valorisation des déchets | 57 × 0 | **0 kW** |

La disponibilité nulle de la dernière ligne concerne le transit étudié. L’unité peut être utilisée lors des missions de collecte.

### Q3.5

> [!INDICATION]
> Dresser un bilan ligne par ligne. Associer à chaque puissance disponible la bonne durée, puis additionner les énergies.

#### Solution

La durée de navigation est le produit du nombre de jours par les 20 h de navigation quotidiennes.

$$t_{\mathrm{nav}}=21\times20\ \mathrm h$$

On obtient 420 h pour les éoliennes et les hydrogénérateurs. Les panneaux produisent pendant 126 h d’ensoleillement. Pour chaque source, l’énergie vaut

$$E=P_{\mathrm{dispo}}\,t$$

En reprenant l’arrondi à 133 kW du DR2 pour les hydrogénérateurs, le tableau se complète ainsi.

| Équipement | Calcul en kW × h | Énergie du transit (kWh) |
|---|---:|---:|
| Panneaux photovoltaïques | 110 × 126 | 13 860 |
| Éoliennes | 3 × 420 | 1 260 |
| Hydrogénérateurs | 133 × 420 | 55 860 |
| Valorisation des déchets | 0 × 420 | 0 |
| **Total** | | **70 980** |

En gardant 132,8 kW jusqu’au bout, on obtient 55 776 kWh pour les hydrogénérateurs et **70 896 kWh au total**. L’écart de 84 kWh s’explique par les 0,2 kW d’arrondi appliqués pendant 420 h.

> [!METHODE]
> Appliquer la disponibilité une seule fois. Si la puissance tient déjà compte du taux, on la multiplie par la durée totale de navigation.

### Q3.6

> [!INDICATION]
> Suivre les unités de la consommation spécifique. Elle indique une masse de fioul par unité d’énergie. Dans quelle unité faut-il exprimer cette énergie, puis la masse à facturer ?

#### Solution

Sans production renouvelable, les générateurs assurent l’intégralité des 110 MWh nécessaires au transit. Cela représente 110 000 kWh. En multipliant par la consommation moyenne de 215 g/kWh, on calcule la masse de fioul.

$$m_0=E_{\mathrm{gl}}\,\mathrm{Cons}_{\mathrm{moy}}$$

$$m_0=110\,000\times215\ \mathrm g$$

Il faut 23 650 000 g, soit 23,65 t puisque chaque tonne contient un million de grammes. Le prix à la tonne vaut 1 000 €.

$$C_0=m_0 C_{\mathrm{fioul}}$$

$$C_0=23{,}65\times1\,000\ \text{euros}$$

$$\boxed{C_0=23\,650\ \text{euros par transit}}$$

### Q3.7

> [!INDICATION]
> Relire les deux valeurs d’énergie données de part et d’autre de la Q3.6. Laquelle représente le besoin à couvrir ? Laquelle représente la contribution des équipements ?

#### Solution

À partir de cette question, l’énoncé donne **72 MWh** de production embarquée. On utilise cette nouvelle donnée pour calculer la part des 110 MWh qu’elle fournit. Les deux énergies sont dans la même unité.

$$\tau=\frac{E_{\mathrm{emb}}}{E_{\mathrm{gl}}}$$

$$\tau=\frac{72}{110}\simeq 0{,}655$$

$$\boxed{\tau\simeq 65{,}5\,\%}$$

La mise en situation annonce une couverture comprise entre 40 et 75 % selon les opérations et la météo. **Le transit étudié est compatible avec cette annonce.**

> [!PIEGE]
> Les batteries restituent une énergie emmagasinée précédemment. Compter l’électricité lors de sa production puis à nouveau lorsqu’elle sort des batteries surestimerait la production embarquée.

### Q3.8

> [!INDICATION]
> Reprendre le prix du kWh produit au fioul. Pour chiffrer l’économie, repérer la fraction de la production diesel que les équipements remplacent.

#### Solution

Pour produire un kWh, les générateurs auraient consommé 215 g de fioul. Chaque kWh fourni par les équipements évite cette consommation. À 1 000 € la tonne, un gramme coûte 0,001 €. Le coût de fioul évité par kWh est donc de 0,215 €.

$$\Delta C=E_{\mathrm{emb}}\,\mathrm{Cons}_{\mathrm{moy}}\,C_{\mathrm{fioul}}$$

$$\Delta C=72\,000\times215\times0{,}001\ \text{euros}$$

$$\boxed{\Delta C=15\,480\ \text{euros par transit}}$$

Pour vérifier, il reste 38 MWh à fournir au diesel, soit 8 170 € de fioul. Avec les 15 480 € économisés, on retrouve bien la dépense initiale de 23 650 €.

### Q3.9

> [!INDICATION]
> Calculer d’abord combien de fois l’économie d’un transit doit se répéter pour couvrir le coût des équipements.

> [!INDICATION]
> Le délai est demandé en années. Garder le nombre de transits non arrondi pour convertir la durée, puis lire la grille des investisseurs.

#### Solution

**Rappel de cours.** Le temps de retour simple est la durée au terme de laquelle les économies cumulées compensent l’investissement initial. Le quotient de deux montants, l’un en euros et l’autre en euros par transit, donne un nombre de transits.

$$n=\frac{C_{\mathrm{investissement}}}{\Delta C}$$

$$n=\frac{690\,000}{15\,480}$$

Il faut environ **44,57 transits équivalents**. En supposant des transits successifs au même rythme de 20 h de navigation par jour, chaque transit occupe 21 jours. Le temps de retour en années est

$$T=\frac{21n}{365}$$

$$T=\frac{690\,000\times21}{15\,480\times365}$$

$$\boxed{T\simeq 2{,}56\ \mathrm{ans}}$$

On atteint le seuil après environ 936 jours. Le délai est compris entre deux et trois ans. **Le projet est donc « discutable » pour les investisseurs** selon les critères fournis.

> [!PIEGE]
> Le seuil est franchi pendant le 45e transit. Attendre la fin de ce transit donnerait 945 jours. Le délai calculé suppose que les économies se poursuivent sans période d’arrêt entre les transits.

## Partie 4 — Comment choisir les matériaux les plus adéquats pour la construction de la coque ?

On compare quatre matériaux selon la même grille. Une propriété favorable pour une coque reçoit un point et une propriété défavorable en retire un.

### Q4.1

> [!INDICATION]
> Prendre la ligne du bois déjà remplie comme référence. Pour chaque colonne, se demander si une valeur élevée est recherchée ou si elle constitue une contrainte.

> [!INDICATION]
> Pour l’acier, relire séparément ce que dit le DT5 sur les impacts et sur la corrosion. Vérifier ensuite la somme des cinq notes.

#### Solution

On recherche une bonne résistance aux impacts, une forte capacité de charge et une bonne recyclabilité. On souhaite limiter l’entretien et la masse. En appliquant ces cinq critères au DT5, on obtient le tableau du DR3 suivant.

| Matériau | Résistance aux chocs | Entretien | Capacité de charge | Recyclabilité | Masse | Total |
|---|---:|---:|---:|---:|---:|---:|
| Bois | −1 | −1 | −1 | +1 | +1 | **−1** |
| Fibre de verre | −1 | −1 | −1 | −1 | +1 | **−3** |
| Aluminium | −1 | −1 | −1 | +1 | +1 | **−1** |
| Acier | +1 | −1 | +1 | +1 | −1 | **+1** |

Le bois et l’aluminium sont légers et recyclables. La fibre de verre est légère, mais son recyclage est complexe et énergivore. L’acier supporte de fortes charges et se recycle facilement, au prix d’une masse élevée.

Le DR3 corrigé attribue à l’acier −1 aux chocs et +1 à l’entretien. Les descriptions du DT5 conduisent à inverser ces deux cases. La résistance aux impacts sévères est un avantage, tandis que la surveillance de la corrosion impose un entretien régulier. **Le total reste de +1** dans les deux cas.

### Q4.2

> [!INDICATION]
> Comparer les sommes, puis justifier le classement à l’aide des charges que le Manta devra réellement porter.

#### Solution

**On retient l’acier**, seul matériau à obtenir un total positif. Il faut pouvoir porter les deux Mobula et le filet chargé de déchets tout en résistant aux impacts lors des interventions côtières. Dans la comparaison du DT5, l’acier est le seul des quatre matériaux à réunir ces deux qualités. Sa masse et la protection à prévoir contre la corrosion constituent ses deux inconvénients.

> [!METHODE]
> Une note globale sert à classer les solutions. Pour défendre le choix retenu, citer au moins une propriété en lien direct avec la mission de l’objet.

## Partie spécifique — Architecture et construction

Cette partie suit le trajet d’un visiteur qui embarque puis étudie les conditions de vie de l’équipage. Les données des documents DTS1 à DTS7 suffisent pour la traiter indépendamment de la partie commune.

## Partie A — Comment rendre accessible le Manta par les utilisateurs et les visiteurs ?

Pour la passerelle, on contrôle d’abord le passage dans le sens transversal, puis la pente dans le sens de la marche. La pente varie avec la marée.

### QA.1

> [!INDICATION]
> Dans le profil en travers du DTS1, identifier la largeur de passage normalement exigée. Comparer avec la cote transversale du DTS4, après conversion en mètres.

#### Solution

Le DTS1 prévoit une largeur libre d’obstacle d’au moins **1,40 m** pour permettre les croisements. La cote indiquée sur le DTS4 est de 1 500 mm, soit **1,50 m**. La marge par rapport au minimum est de 0,10 m, donc **la largeur prévue est conforme**.

### QA.2

> [!INDICATION]
> Lire le profil en long du DTS1 en tenant compte de la longueur à franchir. Dans quelles conditions les valeurs exceptionnelles sont-elles admises ?

#### Solution

Le DTS1 tolère exceptionnellement une pente de 8 % sur 2 m au plus et de 10 % sur 0,50 m au plus. La passerelle mesure 7,60 m. Sa longueur excède ces deux limites, de sorte que la règle générale s’applique.

$$\boxed{p_{\max}=5\,\%}$$

### QA.3

> [!INDICATION]
> Sur la seconde vue du DTS2, repérer le côté vertical et le côté horizontal du triangle formé avec la passerelle inclinée. Mettre les deux cotes dans la même unité.

#### Solution

**Rappel de cours.** La pente en pourcentage exprime le dénivelé pour 100 unités de déplacement horizontal. Pour un contrôle d’accessibilité, on retient la valeur absolue du dénivelé, quel que soit le sens de parcours.

$$p=\frac{|\Delta z|}{L_{\mathrm{horizontal}}}$$

Pour une variation de marée de 0,30 m, le dénivelé vaut 300 mm. Sur la seconde vue du DTS2, la projection horizontale de la passerelle mesure 7 552 mm.

$$p_{0{,}30}=\frac{300}{7\,552}\simeq 0{,}0397$$

$$\boxed{p_{0{,}30}\simeq 3{,}97\,\%}$$

On obtient environ 4 %, ce qui reste inférieur aux 5 % autorisés. **La condition de pente est respectée pour cette variation de marée.**

> [!PIEGE]
> La cote de 7 600 mm du premier dessin correspond à la passerelle horizontale. Utiliser la distance horizontale cotée dans la position étudiée. La vérification ne porte que sur le niveau d’eau indiqué.

## Partie B — Comment vérifier en déplacement et en contraintes la structure de la passerelle ?

Le modèle mécanique se construit à partir des mouvements autorisés aux deux extrémités. On calcule ensuite le moment fléchissant et la contrainte, puis on confronte la déformée simulée au déplacement admissible.

### QB.1

> [!INDICATION]
> Observer l’axe fixé au bateau et les roulettes sur le quai dans le DTS4. Imaginer ce qui se passe quand le bateau monte avec la marée.

> [!INDICATION]
> Pour chaque extrémité, examiner séparément les deux translations du plan et la rotation. Le DRS1 demande de choisir dans chaque colonne indépendamment.

#### Solution

**Rappel de cours.** Dans le plan du dessin, un solide libre possède trois mouvements possibles. On note $T_x$ la translation horizontale, $T_y$ la translation verticale et $R_z$ la rotation autour de l’axe perpendiculaire au dessin.

En A, l’axe solidaire du bateau maintient le point d’attache tout en laissant la passerelle pivoter par rapport au bateau. En B, les roulettes se déplacent le long du quai. Elles assurent l’appui vertical tout en laissant varier l’inclinaison.

| Repère | Nom à cocher | Symbole attendu | Libertés | Mouvements bloqués |
|---|---|---|---|---|
| **A** | Rotule, appui double | Triangle articulé sur base fixe | $R_z$ | $T_x$ et $T_y$ |
| **B** | Appui simple | Triangle articulé sur rouleaux | $T_x$ et $R_z$ | $T_y$ |

Pour A, le symbole est le deuxième du DRS1. Pour B, le DRS1 vierge présente deux fois le symbole d’encastrement et omet celui de l’appui simple. **Il faut représenter un appui sur rouleaux**, comme le premier symbole proposé dans la partie A du tableau. Le DRS1 corrigé le rétablit en première position pour B.

### QB.2

> [!INDICATION]
> Éliminer les schémas dont les appuis diffèrent de ceux de QB.1. Parmi les schémas restants, comparer la répartition des flèches de charge.

#### Solution

Le profilé repose sur une articulation en A et un appui mobile en B. Le sujet assimile les charges à une action verticale descendante répartie uniformément le long des 7,60 m. Ces conditions correspondent au **premier schéma du DRS2**.

```text
           charge répartie p
      ↓   ↓   ↓   ↓   ↓   ↓   ↓
    A ●───────────────────────● B
      △                       △
    ─────                    o o
                            ─────
```

Les deux appuis autorisent la rotation. La flèche maximale d’une telle poutre sous charge uniforme est située à mi-portée.

### QB.3

> [!INDICATION]
> Considérer une bande de platelage d’un mètre de long. Quelle surface de cette bande transmet sa charge à un seul des deux profilés ?

#### Solution

La largeur totale est de 1,50 m. Les deux profilés latéraux sont symétriques et chacun reprend une largeur de 0,75 m. La charge surfacique d’exploitation du DTS4 vaut 2,0 kN/m². En notant $\ell$ la largeur totale, la charge par mètre de chaque profilé est

$$q=p_s\frac{\ell}{2}$$

$$q=2{,}0\times\frac{1{,}50}{2}\ \mathrm{kN\,m^{-1}}$$

$$\boxed{q=1{,}50\ \mathrm{kN\,m^{-1}}}$$

> [!PIEGE]
> Le garde-corps et le platelage sont des charges permanentes. Seule la charge d’exploitation est demandée ici. La combinaison de charges à utiliser ensuite est donnée directement en QB.4.

### QB.4

> [!INDICATION]
> Relever la charge de calcul à l’état limite ultime, puis partager la portée en quatre intervalles égaux. Factoriser l’expression de $M_f$ avant les calculs.

> [!INDICATION]
> Comparer la valeur du produit $x(L-x)$ à deux points situés à la même distance du milieu. Utiliser cette symétrie pour contrôler le tableau et placer le sommet de la courbe.

#### Solution

La charge à l’état limite ultime (ELU) tient compte des charges permanentes et de l’exploitation. L’énoncé fixe $p_{\mathrm{ELU}}=3{,}00\ \mathrm{kN\,m^{-1}}$ sur chaque profilé. Pour une portée de 7,60 m, le moment en kN·m s’écrit, avec $x$ en mètres,

$$M_f(x)=\frac{p_{\mathrm{ELU}}}{2}\,x(L-x)$$

$$M_f(x)=1{,}50\,x(7{,}60-x)$$

Aux appuis, l’un des facteurs du produit s’annule. Au quart de portée, on multiplie 1,50 par 1,90 puis par 5,70. On obtient 16,245 kN·m avant arrondi. Aux trois quarts, les deux distances aux appuis s’échangent, ce qui donne le même moment.

| Position | A | Quart | Milieu | Trois quarts | B |
|---|---:|---:|---:|---:|---:|
| $x$ (m) | 0,00 | 1,90 | 3,80 | 5,70 | 7,60 |
| $M_f$ (kN·m) | 0,00 | 16,25 | 21,66 | 16,25 | 0,00 |

La courbe du DRS3 est une **parabole tournée vers le bas**. On relie ces points par une courbe régulière, avec une tangente horizontale au sommet.

```text
Mf (kN·m)
21,66 │                ····●····
      │            ····         ····
16,25 │          ●                   ●
      │       ··                       ··
      │    ··                             ··
      │  ·                                   ·
 0,00 │●─────────┬─────────┬─────────┬─────────●  x (m)
       0        1,90      3,80      5,70      7,60
```

Le maximum est à mi-portée, à 3,80 m de A. Remplacer $x$ par $L/2$ dans la formule donne

$$M_{f,\max}=\frac{p_{\mathrm{ELU}}L^2}{8}$$

$$M_{f,\max}=\frac{3{,}00\times7{,}60^2}{8}\ \mathrm{kN\,m}$$

$$\boxed{M_{f,\max}=21{,}66\ \mathrm{kN\,m}}$$

> [!METHODE]
> Contrôler l’unité par la formule. Une charge en kN/m multipliée par deux longueurs en mètres donne un moment en kN·m. C’est cette unité qu’il faut porter en ordonnée sur le DRS3.

### QB.5

> [!INDICATION]
> Sur la section du DTS4, distinguer la largeur de la hauteur. Repérer le milieu de la section, puis la distance qui le sépare de la fibre la plus sollicitée.

> [!INDICATION]
> Employer le moment arrondi fourni pour cette question et conserver les millimètres dans tout le calcul. Quelle unité obtient-on après division par le moment quadratique ?

#### Solution

Le plat rectangulaire est disposé sur chant. Il mesure 15 mm de large et 200 mm de haut. La fibre la plus éloignée de l’axe neutre se trouve à la moitié de la hauteur.

$$y=\frac{h}{2}$$

$$y=100\ \mathrm{mm}$$

Le moment quadratique de la section mesure la répartition de la matière autour de l’axe de flexion. Pour le rectangle,

$$I_{Gz}=\frac{bh^3}{12}$$

$$I_{Gz}=\frac{15\times200^3}{12}\ \mathrm{mm^4}$$

$$I_{Gz}=10^7\ \mathrm{mm^4}$$

On utilise maintenant le moment fourni de 22 kN·m. Le passage des kilonewtons aux newtons puis des mètres aux millimètres multiplie la valeur numérique par un million.

$$\sigma_{\max}=\frac{M_{f,\max}\,y}{I_{Gz}}$$

$$\sigma_{\max}=\frac{22\times10^6\times100}{10^7}\ \mathrm{N\,mm^{-2}}$$

Un newton par millimètre carré vaut un mégapascal. On trouve donc

$$\boxed{\sigma_{\max}=220\ \mathrm{MPa}}$$

Cette contrainte est inférieure à la limite d’élasticité de 235 MPa. **Le profilé satisfait au critère de résistance.** En régime élastique, il reprend sa forme après retrait de la charge. Une déformation plastique laisserait une déformation résiduelle.

### QB.6

> [!INDICATION]
> Lire la légende colorée de la simulation du DTS3 à l’endroit où la poutre descend le plus. Comparer des longueurs exprimées dans la même unité.

#### Solution

La zone de déplacement maximal se situe au milieu du profilé. Le rouge correspond à **41 mm** sur l’échelle du DTS3.

Le seuil du critère de flèche s’obtient avec la portée de 7 600 mm.

$$f_{\mathrm{lim}}=\frac{L}{200}$$

$$f_{\mathrm{lim}}=\frac{7\,600}{200}\ \mathrm{mm}$$

$$\boxed{f_{\mathrm{lim}}=38\ \mathrm{mm}}$$

La flèche doit rester strictement inférieure à cette limite. La simulation donne 3 mm de plus. **Le critère de déplacement n’est pas respecté.**

> [!PIEGE]
> Dans une simulation, les déplacements sont parfois amplifiés à l’écran pour rendre la déformation visible. Lire l’échelle de couleurs évite d’estimer la flèche à la règle sur le dessin.

### QB.7

> [!INDICATION]
> Distinguer les deux propriétés testées en QB.5 et QB.6. Dans la formule de flèche du DRS2, chercher sur quelle grandeur géométrique on peut agir à portée constante.

#### Solution

**La résistance est suffisante**, avec 220 MPa pour une limite de 235 MPa. **La rigidité est insuffisante**, avec 41 mm de flèche pour une limite de 38 mm. Les deux conditions doivent être satisfaites pour valider la passerelle.

Le premier schéma du DRS2 donne la flèche à mi-portée sous une charge uniforme $p$. La lettre $E$ désigne le module d’élasticité du matériau.

$$f_{\max}=\frac{5pL^4}{384EI_{Gz}}$$

À charge, portée et matériau identiques, augmenter le moment quadratique réduit la flèche. **On peut augmenter la hauteur des deux plats**, car cette dimension intervient au cube dans $I_{Gz}$. Il faut ensuite revérifier la contrainte et la flèche avec la nouvelle section et son poids propre.

> [!METHODE]
> Une pièce peut retrouver sa forme après déchargement tout en se déformant trop pendant l’utilisation. C’est pourquoi la vérification d’élasticité et celle de la flèche aboutissent parfois à des conclusions différentes.

## Partie C — Comment répondre aux critères de confort thermique dans les cabines de l’équipage ?

On étudie la paroi qui sépare la cabine du capitaine de l’extérieur. Après avoir vérifié son isolation, on additionne les apports de chaleur que la climatisation doit évacuer pour maintenir 22 °C.

### QC.1

> [!INDICATION]
> Suivre le contour extérieur de la cabine sur le plan du DTS5. Utiliser le repère de cette paroi pour choisir le bon groupe de trois matériaux dans le tableau.

> [!INDICATION]
> Avant de diviser chaque épaisseur par la conductivité correspondante, vérifier l’unité des épaisseurs et le nombre de zéros après la virgule dans les conductivités.

#### Solution

**Rappel de cours.** Pour chaque couche, la résistance thermique surfacique vaut $R_i=e_i/\lambda_i$. Plus la couche est épaisse et moins elle conduit la chaleur, plus sa résistance est élevée. Pour des couches traversées successivement par le flux thermique, les résistances s’additionnent.

Le plan indique la paroi **TH.1**. Le DTS6 précise que les résistances superficielles sont négligeables. Les épaisseurs du DTS5 sont converties en mètres.

| Couche de TH.1 | Épaisseur (m) | Conductivité (W/(m·K)) | Résistance (m²·K/W) |
|---|---:|---:|---:|
| Aluminium | 0,002 | 220 | 0,0000091 |
| Laine de roche | 0,150 | 0,04 | 3,75 |
| Fibre de verre | 0,003 | 0,03 | 0,10 |

$$R_{\mathrm{tot}}=\sum_i\frac{e_i}{\lambda_i}$$

$$R_{\mathrm{tot}}=\frac{0{,}002}{220}+\frac{0{,}150}{0{,}04}+\frac{0{,}003}{0{,}03}$$

$$\boxed{R_{\mathrm{tot}}\simeq 3{,}85\ \mathrm{m^2\,K\,W^{-1}}}$$

La laine de roche assure à elle seule l’essentiel de l’isolation.

Le corrigé fourni écrit 0,30 W/(m·K) pour la fibre de verre. Cela explique son résultat de 3,76 m²·K/W. Avec les 0,03 W/(m·K) du DTS5, cette couche apporte 0,10 m²·K/W à la résistance totale.

### QC.2

> [!INDICATION]
> Retrouver dans le DTS6 la relation entre le coefficient de transmission et la résistance totale. Pour limiter les échanges thermiques, dans quel sens faut-il comparer le coefficient à la valeur du cahier des charges ?

#### Solution

Le coefficient de transmission indique la puissance transmise par un mètre carré de paroi pour un écart de température d’un kelvin. Plus la paroi résiste au passage de la chaleur, plus ce coefficient est faible.

$$U_{\mathrm{tot}}=\frac{1}{R_{\mathrm{tot}}}$$

$$U_{\mathrm{tot}}\simeq\frac{1}{3{,}85}\ \mathrm{W\,m^{-2}\,K^{-1}}$$

$$\boxed{U_{\mathrm{tot}}\simeq 0{,}260\ \mathrm{W\,m^{-2}\,K^{-1}}}$$

Le résultat reste inférieur à la limite de 0,30 W/(m²·K). **L’isolation de la paroi est conforme.**

### QC.3

> [!INDICATION]
> Sur le plan, relever les deux longueurs au contact de l’extérieur. Chercher la hauteur dans le DTS6. Quelle surface obtiendrait-on en dépliant les deux pans de mur ?

> [!INDICATION]
> Séparer l’apport dû à la différence de température de celui dû au soleil. Pour ce dernier, croiser la couleur, le coefficient de transmission imposé, l’heure et l’orientation avec les deux tableaux et le graphique du DTS7.

#### Solution

**Surface d’échange.** Les deux longueurs extérieures de la cabine sont 2,30 m et 5,50 m. La hauteur commune est de 2,30 m. Le DTS6 autorise à négliger les hublots.

$$S=(\ell_1+\ell_2)h$$

$$S=(2{,}30+5{,}50)\times2{,}30\ \mathrm{m^2}$$

$$\boxed{S=17{,}94\ \mathrm{m^2}}$$

**Transmission par les parois verticales.** Pour cette étape, l’énoncé impose $U=0{,}30\ \mathrm{W\,m^{-2}\,K^{-1}}$. L’extérieur est à 35 °C et la cabine à 22 °C. Un écart de 13 °C a la même valeur numérique en kelvins. Le flux est dirigé vers l’intérieur.

$$\Phi_{\mathrm{paroi}}=US(T_{\mathrm{ext}}-T_{\mathrm{int}})$$

$$\Phi_{\mathrm{paroi}}=0{,}30\times17{,}94\times13\ \mathrm W$$

$$\boxed{\Phi_{\mathrm{paroi}}\simeq 69{,}97\ \mathrm W}$$

**Rayonnement solaire.** Dans le DTS7, on lit les trois données utiles.

- La surface extérieure blanche appartient aux surfaces très claires, avec une absorption $\alpha=0{,}40$.
- Sur le graphique, la verticale menée de l’abscisse 0,30 jusqu’à la droite donne $F=0{,}15$.
- À l’intersection de la ligne de midi et de la colonne O pour l’ouest, on lit $R_m=860\ \mathrm{W\,m^{-2}}$.

$$\Phi_{\mathrm{rayonnement}}=\alpha F S R_m$$

$$\Phi_{\mathrm{rayonnement}}=0{,}40\times0{,}15\times17{,}94\times860\ \mathrm W$$

$$\boxed{\Phi_{\mathrm{rayonnement}}\simeq 925{,}70\ \mathrm W}$$

**Transmission par le plafond.** Les informations complémentaires du DTS6 fournissent directement **90 W**. Il s’agit déjà du flux total transmis par le plafond.

### QC.4

> [!INDICATION]
> À température constante, quelle puissance la climatisation doit-elle retirer si les trois apports de chaleur sont simultanés ?

#### Solution

Pour maintenir la température de la cabine, il faut compenser les apports entrants. Le sol sépare deux locaux à la même température et la contribution des hublots est négligée. Il reste trois termes, tous en watts.

$$\Phi_{\mathrm{totale}}=\Phi_{\mathrm{paroi}}+\Phi_{\mathrm{plafond}}+\Phi_{\mathrm{rayonnement}}$$

$$\Phi_{\mathrm{totale}}=(69{,}97+90+925{,}70)\ \mathrm W$$

$$\boxed{\Phi_{\mathrm{totale}}=1\,085{,}67\ \mathrm W}$$

La puissance frigorifique nécessaire est donc d’environ **1,09 kW**. L’apport solaire domine nettement le bilan.

### QC.5

> [!INDICATION]
> Lire à quelle surface se rapporte la puissance maximale de la climatisation. Ramener la puissance nécessaire à cette même surface avant de comparer.

#### Solution

La puissance disponible est donnée par mètre carré de **plancher**. On utilise donc les 15,2 m² de la cabine. Les 17,94 m² de QC.3 correspondent aux murs extérieurs.

$$P_{\mathrm{surf}}=\frac{\Phi_{\mathrm{totale}}}{S_{\mathrm{cabine}}}$$

$$P_{\mathrm{surf}}=\frac{1\,085{,}67}{15{,}2}\ \mathrm{W\,m^{-2}}$$

$$\boxed{P_{\mathrm{surf}}\simeq 71{,}4\ \mathrm{W\,m^{-2}}}$$

La climatisation peut fournir 80 W/m². **Elle est suffisamment dimensionnée pour maintenir 22 °C dans les conditions étudiées.**

> [!METHODE]
> On peut aussi raisonner sur les puissances totales. Les 80 W/m² disponibles sur 15,2 m² représentent 1 216 W. Il reste environ 130 W de marge après compensation des apports.

## Bilan

Quatre réflexes permettent de reprendre les calculs sur un autre système.

- **Préciser ce que recouvre chaque grandeur.** En Q2.3 à Q2.5, distinguer les filets, le bateau entier et son usine. Chacun a sa propre durée de fonctionnement.
- **Vérifier les unités avant de multiplier.** En Q3.1 à Q3.9, passer des kW aux kWh, puis des kWh aux grammes de fioul et enfin aux euros. Dans le temps de retour, convertir les transits en années avant d’appliquer la grille.
- **Vérifier chaque critère indépendamment.** La contrainte de 220 MPa reste admissible, mais la flèche atteint 41 mm pour une limite de 38 mm. Pour revoir cette partie, repartir des libertés des appuis et de l’effet de la hauteur sur le moment quadratique.
- **Choisir la bonne surface.** Dans la cabine, l’aire des murs détermine les apports et l’aire du plancher sert à vérifier la climatisation. Les 71,4 W/m² nécessaires restent inférieurs aux 80 W/m² disponibles.

Pour s’entraîner, refaire le DR2 sans arrondir les puissances, reconstruire la courbe de QB.4 à partir des distances aux appuis, puis retrouver la marge de climatisation par les deux comparaisons de QC.5.
