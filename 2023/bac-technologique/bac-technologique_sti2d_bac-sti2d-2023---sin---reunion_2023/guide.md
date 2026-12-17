# Bac technologique STI2D — Bac STI2D 2023 - SIN - Réunion 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | Claude Opus 5.5 | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/74d3e69286058d88986e2b0b74ff8d79c62d7bfe#diff-49d93c6d51eadd16e419feebddf150374ee90db48be1e3b36baf973ed34290f2) |

## Présentation du sujet

**Nature de l'épreuve.** Épreuve d'enseignement de spécialité « Ingénierie, innovation et développement durable » du baccalauréat STI2D, enseignement spécifique Systèmes d'information et numérique (SIN), session 2023, sujet de La Réunion (23-2D2IDSINLR1). Durée 4 h, calculatrice autorisée, 32 pages. Les deux parties sont indépendantes, se traitent dans l'ordre choisi et se rédigent sur des copies séparées ; tous les documents réponses sont à rendre, même vierges.

**Support.** Le Trambus du Pays Basque : deux lignes (25,2 km) entre Bayonne, Anglet et Biarritz, desservies par des bus à haut niveau de service (BHNS) 100 % électriques, les ie_tram d'Irizar. Leurs batteries sont rechargées la nuit au dépôt, puis pendant 5 minutes à chaque terminus par une borne de 500 kW et un pantographe : c'est le « biberonnage ». Problématique générale : comment le Trambus s'inscrit-il dans une démarche de développement durable ?

**Découpage.**

- **Partie commune (12 points, 2 h 30 indicatives), 25 questions.** Les parties 1 à 3 examinent les trois piliers du développement durable : sociétal (Q1.1 à Q1.4 : mobilité, tourisme, parcs relais), écologique (Q2.1 à Q2.5 : empreinte carbone sur le cycle de vie) et économique (Q3.1 à Q3.3 : coût par voyageur). La partie 4 (Q4.1 à Q4.8) établit le bilan énergétique d'un véhicule et montre pourquoi le biberonnage est indispensable. La partie 5 (Q5.1 à Q5.4) traite la statique de la borne de recharge. La partie 6 (Q6.1) fait la synthèse.
- **Partie spécifique SIN (8 points, 1 h 30), 12 questions.** La partie A (QA.1 à QA.3) étudie la chaîne d'information du capteur intelligent de batterie IBS et la précision de sa mesure de courant. La partie B (QB.1 à QB.6) porte sur le bus LIN : longueur et durée d'une trame, décodage d'une trame réelle, bits de parité. La partie C (QC.1 à QC.3) traduit en équation logique puis en pseudo-code la décision de recharger au terminus.

**Notions mobilisées.** Lecture de documents et de graphiques, proportions et pourcentages, conversions d'unités (g et t, min et h, kW et kWh) ; énergie, puissance et consommation spécifique ; poids, représentation d'une force à l'échelle, moment d'une force, liaisons mécaniques ; chaîne d'information, signaux analogiques et numériques, quantum d'un convertisseur ; liaison série asynchrone, codage binaire, OU exclusif ; logique combinatoire, algorigramme et pseudo-code.

**Difficulté et gestion du temps.** Le sujet est d'un niveau classique et très guidé. La partie commune compte environ 6 minutes par question, la partie spécifique environ 7. Les difficultés tiennent surtout à la lecture des documents graphiques (carte des flux, histogramme, vue de dessus du véhicule, schéma de la borne, trame LIN) et à la rigueur des conclusions, qui doivent s'appuyer sur les résultats obtenus.

**Questions abordables à ne pas laisser passer.** Q1.2, Q2.1 à Q2.4, Q3.1, Q4.1 à Q4.4, Q4.6, Q5.2, Q5.3, QA.2, QA.3, QB.1, QB.2, QB.4, QB.6 et QC.3 se traitent en quelques lignes avec les données de l'énoncé.

**Mode d'emploi.** Chercher chaque question seul, lire la première indication en cas de blocage, réessayer, puis la seconde indication si besoin ; ne lire la solution qu'ensuite.

## Partie 1 — Le Trambus est-il pertinent d'un point de vue sociétal ?

Cette partie s'appuie sur l'étude de mobilité de 2015 (DT1) pour justifier le besoin d'un nouveau transport en commun, puis sur une carte des flux de véhicules pour placer les parcs relais.

**Rappel de cours.** Le développement durable repose sur trois piliers : **social** (ou sociétal : qualité de vie, accès de tous aux services, santé), **environnemental** (émissions, ressources, biodiversité) et **économique** (coûts, emplois, budget de la collectivité). Le **report modal** consiste à faire passer des usagers d'un mode de transport à un autre, ici de la voiture individuelle vers les transports collectifs. Un **parc relais** est un parking situé en entrée d'agglomération, relié à une ligne de transport en commun : l'automobiliste y laisse sa voiture et finit son trajet en bus ou en tramway.

### Q1.1

> [!INDICATION]
> Deux listes sont demandées : les arguments d'urgence, puis les enjeux. Le premier paragraphe du DT1 fournit les arguments, la liste à puces les enjeux.

> [!INDICATION]
> Pour les arguments, cherchez une prévision chiffrée et sa conséquence sur la circulation ; les deux graphiques du DT1 apportent un argument saisonnier.

#### Solution

**Arguments montrant l'urgence d'augmenter l'offre de transport en commun (DT1) :**

- si rien n'est fait, le territoire de l'agglomération bayonnaise comptera **30 % de voitures en plus dans 10 ans** ;
- cette hausse conduira inéluctablement, d'ici quelques années, à l'**engorgement des voies de circulation** automobile ;
- la voiture est le mode de déplacement quasi unique (logique du « tout voiture »), source de congestion urbaine, de bruit, de pollution et d'embouteillages ;
- la saison touristique aggrave la situation : la population passe de 160 000 personnes hors saison à 365 274 début août, et 81 % des touristes arrivent en voiture.

**Enjeux du programme Trambus :**

- maintenir la **qualité de vie**, atout du territoire, en luttant contre les nuisances de la voiture (bruit, pollution, embouteillages) ;
- proposer une **solution de déplacement alternative et fiable**, même aux heures de pointe et en pleine saison estivale ;
- offrir une solution de déplacement **à budget maîtrisé** et favoriser la **complémentarité des modes alternatifs** (bus, vélo, marche à pied) ;
- plus largement, favoriser le **report modal** de la voiture vers les transports collectifs et instaurer une autre culture du déplacement.

> [!METHODE]
> « Relever » signifie reprendre fidèlement les informations du document, reformulées brièvement, sans les commenter. Une liste à puces claire vaut mieux qu'un long paragraphe.

### Q1.2

> [!INDICATION]
> Les deux populations sont écrites dans les barres de l'histogramme du DT1 : l'augmentation est leur différence.

> [!INDICATION]
> Pour le mode de transport, lisez le diagramme circulaire : la plus grande part est associée à une icône.

#### Solution

D'après l'histogramme du DT1, l'agglomération compte 365 274 personnes entre le 1er et le 15 août et 160 000 hors saison.

$$\Delta N = N_{\text{août}} - N_{\text{hors saison}}$$

$$\Delta N = 365\,274 - 160\,000$$

$$\boxed{\Delta N = 205\,274\ \text{personnes}}$$

En valeur relative :

$$\frac{\Delta N}{N_{\text{hors saison}}} = \frac{205\,274}{160\,000}$$

$$\frac{\Delta N}{N_{\text{hors saison}}} \approx 1{,}28$$

La population augmente de 128 % : elle fait plus que doubler pendant la première quinzaine d'août.

Le mode de transport privilégié par les touristes pour venir sur l'agglomération est **la voiture, avec 81 %** des arrivées, loin devant le train (8 %).

> [!PIEGE]
> La question demande l'**augmentation**, pas la population d'août. Ne confondez pas non plus « augmente de 128 % » et « est multipliée par 1,28 » : ici la population est multipliée par 2,28.

### Q1.3

> [!INDICATION]
> Sur la carte du DT1 2/2, l'épaisseur et la couleur des flèches codent le nombre de véhicules par jour. Repérez la flèche la plus épaisse et sa provenance.

> [!INDICATION]
> Comparez avec le DR1 : les trois parcs relais existants sont entourés. Quels flux interceptent-ils, et quel grand flux n'est intercepté par aucun ?

#### Solution

**Implantation proposée sur le DR1 :** au **sud-ouest** de l'agglomération, à l'entrée côté Bidart et Biarritz (secteur de la gare de Biarritz), sur l'axe littoral qui arrive de Saint-Jean-de-Luz et de l'Espagne, au contact d'une ligne de transport en commun en site propre.

**Justification à l'aide du DT1 :** les trois parcs relais existants, entourés sur le DR1, sont placés aux entrées de l'agglomération, sur les principaux flux de véhicules entrants. Ils captent les voitures avant les zones congestionnées et proposent la fin du trajet en transport en commun.

| Parc relais existant | Trafic de l'axe desservi (DT1 2/2) |
|---|---|
| Au nord, à Tarnos | axe des Landes par Tarnos et Ondres, environ 15 000 véhicules par jour |
| Au nord-est, à Navarre | axe de Saint-Martin-de-Seignanx, environ 15 000 véhicules par jour |
| Au sud, entre Bassussarry et Villefranque | axe d'Ustaritz, environ 15 000 véhicules par jour |

Les flèches du DT1 sont à double sens, sans détail par sens de circulation. L'axe du sud-ouest (Saint-Jean-de-Luz, côte basque) est le plus fréquenté, avec **environ 30 000 véhicules par jour**. Le quatrième parc relais permettrait d'y capter les automobilistes à l'entrée de l'agglomération. Toute implantation au sud-ouest, sur cet axe et reliée au réseau en site propre, répond à la question.

> [!METHODE]
> Pour justifier une implantation, croisez deux documents : celui qui donne le besoin (les flux) et celui qui donne l'existant (les parcs et les lignes). La justification doit citer des valeurs lues, ici les nombres de véhicules par jour.

> [!PIEGE]
> Un parc relais placé au centre de Bayonne serait inutile : les voitures auraient déjà traversé les zones encombrées. Il se place en **entrée** d'agglomération, sur le trajet des automobilistes.

### Q1.4

> [!INDICATION]
> Une conclusion « sociétale » reprend les besoins des habitants et des visiteurs relevés en Q1.1 à Q1.3, puis tranche par oui ou par non.

#### Solution

Le Trambus offre une alternative fiable à la voiture face à la saturation annoncée (30 % de voitures en plus en 10 ans) et au doublement estival de la population. Les parcs relais placés sur les grands flux entrants permettent aux automobilistes de laisser leur véhicule aux portes de l'agglomération. En réduisant le bruit, la pollution et les embouteillages, le projet préserve la qualité de vie des habitants. **Le Trambus est donc pertinent d'un point de vue sociétal.**

> [!METHODE]
> Une bonne conclusion tient en trois temps : rappel des résultats chiffrés, lien avec la question posée, réponse nette en gras ou soulignée.

## Partie 2 — Le Trambus en agglomération est-il pertinent d'un point de vue écologique ?

On compare les émissions de CO₂ d'un bus diesel et d'un bus électrique sur toute leur durée de vie, à partir des données d'une analyse du cycle de vie (DT2).

**Rappel de cours.** L'**analyse du cycle de vie** (ACV) comptabilise les impacts d'un produit de l'extraction des matières premières à la fin de vie : fabrication, utilisation, recyclage. L'unité **gCO₂e/km** (grammes d'équivalent CO₂ par kilomètre) ramène tous les gaz à effet de serre à la quantité de CO₂ qui aurait le même effet, puis divise par la distance parcourue. Pour passer des grammes aux tonnes : 1 t = 1 000 kg = 10⁶ g.

### Q2.1

> [!INDICATION]
> La distance totale est le produit de la distance journalière par le nombre de jours de service.

#### Solution

$$d = 200 \times 365 \times 12$$

$$\boxed{d = 876\,000\ \text{km}}$$

### Q2.2

> [!INDICATION]
> Lisez la valeur imprimée au-dessus de la barre « VTH Diesel ».

> [!INDICATION]
> Masse émise = émission par kilomètre × distance de la Q2.1. Le résultat sort en grammes : convertissez-le en tonnes.

#### Solution

Sur le graphique du DT2, un bus diesel (VTH Diesel) émet **1 544 gCO₂e/km** sur sa durée de vie.

$$m_{\text{diesel}} = 1\,544 \times 876\,000$$

$$m_{\text{diesel}} = 1\,352\,544\,000\ \text{g}$$

$$\boxed{m_{\text{diesel}} \approx 1\,352{,}5\ \text{t}}$$

> [!PIEGE]
> Pour passer des grammes aux tonnes, on divise par 10⁶, pas par 10³ : diviser par 1 000 donne des kilogrammes.

### Q2.3

> [!INDICATION]
> Même démarche qu'en Q2.2 avec la barre « VEB ».

#### Solution

Sur le graphique du DT2, un bus électrique à batteries (VEB) émet **244 gCO₂e/km**.

$$m_{\text{VEB}} = 244 \times 876\,000$$

$$m_{\text{VEB}} = 213\,744\,000\ \text{g}$$

$$\boxed{m_{\text{VEB}} \approx 213{,}7\ \text{t}}$$

### Q2.4

> [!INDICATION]
> Le gain en non-émission est l'écart entre les deux masses calculées. Donnez-le aussi en pourcentage des émissions du diesel : l'ordre de grandeur parle davantage.

#### Solution

$$\Delta m = m_{\text{diesel}} - m_{\text{VEB}}$$

$$\Delta m = 1\,352{,}5 - 213{,}7$$

$$\boxed{\Delta m \approx 1\,139\ \text{t}}$$

Rapporté aux émissions du bus diesel :

$$\frac{\Delta m}{m_{\text{diesel}}} = \frac{1\,544 - 244}{1\,544}$$

$$\frac{\Delta m}{m_{\text{diesel}}} \approx 84\ \%$$

Sur son cycle de vie, un bus VEB évite environ **1 139 t de CO₂e**, soit 84 % des émissions d'un bus diesel.

> [!METHODE]
> Un pourcentage de réduction se calcule par rapport à la situation de référence (ici le diesel) : (référence − nouvelle valeur) / référence. Comme la distance est la même, le rapport des émissions par kilomètre suffit.

### Q2.5

> [!INDICATION]
> Le graphique du DT2 fournit un avantage chiffré ; le texte qui le suit en fournit plusieurs autres, dont la citation de l'analyste.

> [!INDICATION]
> Pour conclure, appuyez-vous sur le résultat de la Q2.4 et sur la comparaison avec les autres motorisations du graphique.

#### Solution

**Avantages du bus électrique VEB (DT2) :**

- la plus faible empreinte carbone des six solutions comparées sur la durée de vie : 244 gCO₂e/km, soit 6,3 fois moins que le diesel (1 544), et moins que le bioGNC (360) ou que l'hydrogène (438 en France, 274 avec 100 % d'énergies renouvelables) ;
- aucune émission directe de CO₂ à l'échappement en phase de roulage. Les 244 gCO₂e/km proviennent des autres étapes du cycle de vie, comme la fabrication du véhicule et de ses batteries ou la production de l'électricité ;
- un véhicule silencieux, confortable et économique ;
- un coût pour la collectivité plus avantageux que celui du diesel dès que l'on compte les coûts sanitaires des pollutions atmosphérique et sonore et l'impact sur le climat.

**Conclusion :** avec 84 % d'émissions de CO₂e en moins sur le cycle de vie, une motorisation plus silencieuse et aucun gaz d'échappement en ville, le choix du Trambus électrique est **pertinent d'un point de vue écologique**. Pour les huit véhicules de la ligne T2, l'économie dépasse 9 000 t de CO₂e sur 12 ans.

> [!PIEGE]
> Un bus électrique n'est pas « zéro émission » sur son cycle de vie : il ne rejette pas de CO₂ à l'échappement, mais sa fabrication et l'électricité consommée ont une empreinte, que le DT2 chiffre à 244 gCO₂e/km.

## Partie 3 — Le Trambus est-il la meilleure solution d'un point de vue économique ?

On compare le coût par voyageur d'un tramway et d'un Trambus pour la fréquentation attendue, à partir d'un graphique fourni sur le DR2.

**Rappel de cours.** Le coût par voyageur d'un réseau de transport est le coût total (investissement amorti et exploitation) divisé par le nombre de voyageurs. Comme une grande partie des coûts est fixe, il **diminue quand la fréquentation augmente**, d'où l'allure décroissante des courbes du DR2. Entre deux points connus d'un graphique, on lit une valeur par **interpolation linéaire** : on suppose la courbe rectiligne entre les deux points.

### Q3.1

> [!INDICATION]
> Passez d'un nombre annuel à un nombre journalier.

> [!INDICATION]
> Sur l'axe horizontal du DR2, repérez les deux graduations qui encadrent la moyenne journalière, puis placez-la au prorata de l'écart.

#### Solution

$$N_{\text{jour}} = \frac{8\,000\,000}{365}$$

$$\boxed{N_{\text{jour}} \approx 21\,900\ \text{voyageurs par jour}}$$

Sur le DR2, cette valeur se reporte sur l'axe horizontal « Voyageurs / jour », entre les graduations 18 000 et 36 000. Sa position dans l'intervalle vaut :

$$\frac{21\,918 - 18\,000}{36\,000 - 18\,000} \approx 0{,}22$$

Le point se place donc à environ 22 % de l'intervalle à partir de 18 000 (les graduations sont espacées d'environ 18 000 voyageurs).

### Q3.2

> [!INDICATION]
> Tracez la verticale passant par le point reporté en Q3.1 ; ses intersections avec les deux courbes donnent les deux coûts sur l'axe vertical.

#### Solution

On trace la verticale d'abscisse 21 900 jusqu'aux deux courbes, puis on lit les ordonnées sur l'axe « € / voyageur ».

| Mode de transport | Coût d'un voyageur pour l'agglomération |
|---|---|
| Tramway | ≈ 3,45 € |
| Trambus | ≈ 2,95 € |

Lecture graphique à 0,05 € près. Aux points voisins, le tramway coûte environ 3,7 € à 18 000 voyageurs par jour et 2,5 € à 36 000 ; le Trambus environ 3,15 € et 2,2 €. L'interpolation linéaire confirme la lecture : pour le tramway, 3,7 − 0,22 × (3,7 − 2,5) ≈ 3,44 €.

> [!PIEGE]
> Ne lisez pas les coûts au point 18 000 : la fréquentation attendue est plus élevée, et le coût par voyageur décroît vite dans cette zone.

### Q3.3

> [!INDICATION]
> Comparez les deux coûts, puis multipliez l'écart par le nombre annuel de voyageurs pour obtenir un ordre de grandeur parlant.

> [!INDICATION]
> Regardez aussi la position relative des deux courbes sur toute la plage de fréquentation.

#### Solution

Pour 21 900 voyageurs par jour, le Trambus coûte environ 0,5 € de moins par voyageur que le tramway, soit environ 15 % de moins. Sur une année :

$$\Delta C \approx 0{,}5 \times 8\,000\,000$$

$$\Delta C \approx 4\ \text{millions d'euros par an}$$

La courbe du Trambus reste sous celle du tramway quelle que soit la fréquentation, et l'écart est le plus grand aux faibles fréquentations, ce qui est le cas de l'agglomération. **Le Trambus est la solution la plus économique** et répond à l'enjeu d'un budget maîtrisé.

## Partie 4 — Les apports d'énergie électrique sont-ils suffisants pour les trajets aller-retour quotidiens ?

La partie suit une démarche de dimensionnement : nombre de trajets, distance, énergie nécessaire, nombre de batteries, place disponible, puis bilan énergétique avec biberonnage.

**Rappel de cours.** L'énergie est le produit d'une puissance par une durée :

$$E = P \times \Delta t$$

Avec P en kW et Δt en heures, E s'exprime en kWh. Une **consommation spécifique** en kWh/km multipliée par une distance donne une énergie. Un **bilan énergétique** s'écrit : énergie finale = énergie initiale − énergies consommées + énergies apportées. Quand on compte des objets (batteries, trajets), on arrondit à l'entier **supérieur** si l'on cherche ce qui est nécessaire, à l'entier **inférieur** si l'on cherche ce qui tient dans une place donnée.

### Q4.1

> [!INDICATION]
> Dans le tableau du DT4, colonne « Du lundi au vendredi », chaque tranche horaire a sa propre fréquence : comptez les départs tranche par tranche.

> [!INDICATION]
> Nombre de départs d'une tranche = durée de la tranche / intervalle entre deux départs. Comptez les départs dans un seul sens pour éviter de compter les retours une deuxième fois.

#### Solution

On compte les départs du vendredi depuis un seul terminus (DT4). La fréquence est la même dans les deux sens. À chaque aller correspond donc un retour depuis l'autre terminus.

| Tranche horaire | Durée | Fréquence | Nombre de départs |
|---|---|---|---|
| 6 h à 7 h | 60 min | toutes les 20 min | 60 / 20 = 3 |
| 7 h à 19 h | 720 min | toutes les 15 min | 720 / 15 = 48 |
| 19 h à 0 h | 300 min | toutes les 30 min | 300 / 30 = 10 |

$$N_{AR} = 3 + 48 + 10$$

$$\boxed{N_{AR} = 61}$$

L'ensemble des véhicules effectue bien **une soixantaine de trajets aller-retour** le vendredi.

> [!PIEGE]
> De 6 h à 7 h, il y a 3 départs (6 h, 6 h 20, 6 h 40) et non 4 : le départ de 7 h appartient à la tranche suivante. Compter les bornes deux fois ajoute un départ par tranche.

### Q4.2

> [!INDICATION]
> Les 61 allers-retours sont répartis entre les 8 véhicules ; l'énoncé impose l'arrondi.

> [!INDICATION]
> Un aller-retour, c'est deux fois la distance entre les terminus Bayonne Marrac et Tarnos Garròs.

#### Solution

$$n = \frac{61}{8}$$

$$n \approx 7{,}6$$

Pour dimensionner un véhicule, on arrondit à l'entier supérieur et on retient **8 trajets aller-retour**. Un aller-retour mesure 2 × 13,3 km.

$$D = 8 \times 2 \times 13{,}3$$

$$\boxed{D = 212{,}8\ \text{km}}$$

Une répartition équilibrée des 61 allers-retours donne 8 allers-retours à cinq véhicules et 7 aux trois autres. La suite de l'énoncé impose de retenir 200 km pour la Q4.3.

### Q4.3

> [!INDICATION]
> Choisissez dans le DT5 la colonne qui correspond aux conditions les plus sévères, puis multipliez la consommation par kilomètre par la distance journalière imposée.

#### Solution

Dans les conditions climatiques les plus sévères (température supérieure à 35 °C et pleine charge), le DT5 donne 3,7 kWh/km.

$$E = 200 \times 3{,}7$$

$$\boxed{E = 740\ \text{kWh}}$$

> [!METHODE]
> Un dimensionnement se fait toujours dans le **cas le plus défavorable** : si le système fonctionne dans les pires conditions (chaleur et climatisation, véhicule plein), il fonctionnera dans les autres.

### Q4.4

> [!INDICATION]
> Divisez l'énergie à stocker par l'énergie d'une batterie, puis réfléchissez au sens de l'arrondi.

#### Solution

$$N_{\text{bat}} = \frac{740}{50}$$

$$N_{\text{bat}} = 14{,}8$$

Le nombre de batteries s'arrondit à l'entier supérieur : **il faudrait 15 batteries** de 50 kWh.

> [!PIEGE]
> Arrondir à 14 batteries ne fournirait que 700 kWh : le véhicule tomberait en panne avant la fin de son service.

### Q4.5

> [!INDICATION]
> Sur le DT6, comparez les dimensions de la zone 5 avec celles de la batterie dessinée à la même échelle, en essayant les deux orientations possibles.

> [!INDICATION]
> Calculez l'énergie que les batteries logeables permettent d'embarquer et comparez-la au besoin de la Q4.3 ; déduisez-en la distance que le bus peut parcourir sans recharge.

#### Solution

Sur le DT6, la zone 5 réservée aux batteries de traction mesure environ trois largeurs de batterie dans le sens de la longueur du véhicule, et sa profondeur correspond à la longueur d'une batterie. Les batteries n'étant pas superposables, on peut en placer **au maximum 3**, côte à côte. Couchées dans l'autre sens, on n'en placerait que 2.

$$E_{\max} = 3 \times 50$$

$$E_{\max} = 150\ \text{kWh}$$

150 kWh est très inférieur aux 740 kWh nécessaires : embarquer toute l'énergie de la journée (15 batteries) est **irréalisable**. Avec 150 kWh, l'autonomie en conditions sévères vaut :

$$d_{\max} = \frac{150}{3{,}7}$$

$$d_{\max} \approx 40\ \text{km}$$

soit environ 3 trajets de 13,3 km (1,5 aller-retour) pour 8 allers-retours à assurer. **Le biberonnage est indispensable** : les batteries doivent être rechargées au cours de la journée, à chaque terminus.

> [!METHODE]
> « Conclure sur la faisabilité » exige une comparaison chiffrée : ce dont on dispose (150 kWh) face à ce dont on a besoin (740 kWh). La suite de l'énoncé confirme le résultat : 150 kWh sont stockés en début de journée.

### Q4.6

> [!INDICATION]
> L'énergie apportée par la borne est le produit de sa puissance par la durée de l'arrêt. Attention à l'unité de temps.

#### Solution

$$E_{\text{bib}} = P \times \Delta t$$

$$E_{\text{bib}} = 500 \times \frac{5}{60}$$

$$E_{\text{bib}} = \frac{125}{3}\ \text{kWh}$$

$$\boxed{E_{\text{bib}} \approx 41{,}7\ \text{kWh}}$$

Un trajet consomme 47 kWh : la recharge au terminus ne compense qu'environ 89 % de la consommation d'un trajet.

$$\Delta E = 47 - \frac{125}{3}$$

$$\Delta E \approx 5{,}3\ \text{kWh}$$

Chaque trajet suivi d'un biberonnage fait baisser l'énergie stockée d'environ 5,3 kWh.

> [!PIEGE]
> 5 min ne valent pas 0,5 h ni 0,05 h, mais 5/60 ≈ 0,083 h. Écrire 500 × 5 = 2 500 kWh donne un résultat absurde, plus grand que toute la capacité du véhicule.

### Q4.7

> [!INDICATION]
> Comptez les trajets d'un terminus à l'autre pour huit allers-retours, puis le nombre de recharges au terminus.

> [!INDICATION]
> Écrivez le bilan : énergie de départ − consommation de tous les trajets + apport de toutes les recharges. Vérifiez aussi que l'énergie reste positive en cours de journée.

#### Solution

Huit allers-retours représentent 16 trajets d'un terminus à l'autre, chacun suivi d'une recharge de 5 min au terminus d'arrivée.

$$E_{\text{fin}} = E_0 - 16 \times 47 + 16 \times \frac{125}{3}$$

$$E_{\text{fin}} = 150 - 752 + \frac{2\,000}{3}$$

$$\boxed{E_{\text{fin}} \approx 64{,}7\ \text{kWh}}$$

Il reste environ 65 kWh, soit 43 % de l'énergie stockée en début de journée. Chaque recharge est entièrement absorbée : après le premier trajet, l'énergie remonte à 144,7 kWh, sous la capacité de 150 kWh. Le niveau le plus bas est atteint à l'arrivée du dernier trajet, juste avant la dernière recharge : 150 − 752 + 15 × (125/3) = 23 kWh, toujours positif. Si l'on ne compte pas de recharge après le dernier trajet (retour au dépôt), il reste 23 kWh en fin de journée, ce qui ne change pas la conclusion.

> [!METHODE]
> Un bilan cumulé ne suffit pas toujours : il faut vérifier que le stock ne devient jamais négatif en cours de route et qu'il ne dépasse jamais la capacité. Ici, l'énergie juste avant la k-ième recharge vaut 150 − 47 k + (125/3) × (k − 1) en kWh. Elle décroît d'environ 5,33 kWh par trajet jusqu'à 23 kWh pour k = 16.

### Q4.8

> [!INDICATION]
> Concluez à partir du signe de l'énergie restante et de son niveau le plus bas, puis interrogez la robustesse : que se passe-t-il si une recharge est manquée ?

#### Solution

Avec les **47 kWh par trajet** fixés par l'énoncé, l'énergie stockée reste positive pendant toute la journée. **Les véhicules peuvent assurer leurs huit allers-retours quotidiens grâce au biberonnage.** Une seule recharge manquée avant le dernier trajet ferait toutefois perdre 41,7 kWh, plus que les 23 kWh de marge à la dernière arrivée. La surveillance des recharges est donc nécessaire.

Cette conclusion dépend de la consommation retenue. Au taux maximal du DT5, les 212,8 km non arrondis demanderaient 212,8 × 3,7 = 787,36 kWh. Seules 15 recharges sont utilisables avant la dernière arrivée, soit 150 + 15 × (125/3) = 775 kWh disponibles en comptant la charge initiale. Il manquerait alors 12,36 kWh.

## Partie 5 — Le design de la borne suffit-il à sa propre stabilité ?

On étudie l'équilibre de la borne de recharge, dont la forme en crosse place le centre de gravité à côté de son pied.

**Rappel de cours.** Le **poids** d'un solide est P = m g, force verticale vers le bas appliquée au centre de gravité. Pour représenter une force à l'échelle, on divise son intensité par la valeur d'un centimètre (ici 500 N par cm). Le **moment** d'une force par rapport à un point A vaut M = F × d, où d est le bras de levier, distance de A à la droite d'action de la force. Un solide est en équilibre si la somme des forces et la somme des moments sont nulles. Chaque **liaison** transmet certaines actions : un appui simple ne transmet qu'une force de contact, une articulation (pivot) ne transmet aucun moment autour de son axe, un **encastrement** transmet forces et moments dans toutes les directions.

### Q5.1

> [!INDICATION]
> Convertissez les coordonnées de G en distances sur le dessin à l'aide de l'échelle 1/20, puis mesurez la position des trois points proposés.

> [!INDICATION]
> Comparez l'abscisse de chaque point à celle de A, puis vérifiez sa hauteur par rapport à l'axe horizontal.

#### Solution

À l'échelle 1/20 du DR3, le centre de gravité G (1 830 ; 2 090) se trouve à 1 830 / 20 = 91,5 mm à droite de O et à 2 090 / 20 = 104,5 mm au-dessus de l'axe x, soit à 33,5 mm à gauche de la verticale passant par A, à mi-hauteur du mât courbé. Seul le point **G1** occupe cette position : G2 est trop à gauche et trop haut, sous la tête de la borne, et G3 est presque au niveau du sol. **Le centre de gravité de la borne est G1.**

> [!PIEGE]
> On pourrait croire G sous la tête de la borne, partie la plus massive en apparence : la masse du long mât et des équipements internes le ramène vers le pied.

### Q5.2

> [!INDICATION]
> La masse de la borne complète est la somme des deux masses données. Calculez le poids, puis la longueur de la flèche avec l'échelle des forces.

> [!INDICATION]
> Une force se représente par son point d'application, sa direction, son sens et sa longueur.

#### Solution

$$P = (m_{\text{enveloppe}} + m_{\text{internes}}) \times g$$

$$P = (144 + 120) \times 9{,}81$$

$$\boxed{P \approx 2\,590\ \text{N}}$$

Représentation sur le DR3 : vecteur **appliqué en G1, vertical, orienté vers le bas**, de longueur

$$\ell = \frac{2\,590}{500}$$

$$\ell \approx 5{,}2\ \text{cm}$$

> [!PIEGE]
> Le DR3 utilise deux échelles différentes : 1/20 pour les longueurs, 1 cm pour 500 N pour les forces. Ne les mélangez pas.

### Q5.3

> [!INDICATION]
> La cote cherchée est l'écart entre les abscisses de G et de A ; sur le dessin, elle se trace horizontalement entre deux verticales.

#### Solution

$$d = x_A - x_G$$

$$d = 2\,500 - 1\,830$$

$$\boxed{d = 670\ \text{mm}}$$

Sur le DR3, à l'échelle 1/20, la cote mesure 670 / 20 = 33,5 mm. Elle se trace horizontalement entre la verticale passant par G1 et la verticale passant par A (trait interrompu « projection du point de fixation »).

### Q5.4

> [!INDICATION]
> Le poids ne passe pas par A : calculez son moment par rapport à A avec la cote de la Q5.3.

> [!INDICATION]
> L'action du sol doit compenser à la fois une force et un moment. Quelle liaison est capable de transmettre un moment dans toutes les directions ?

#### Solution

Le poids ne passe pas par le pied A de la borne : il crée en A un moment qui tend à la faire basculer.

$$M_A = P \times d$$

$$M_A = 2\,590 \times 0{,}670$$

$$M_A \approx 1\,735\ \text{N}\cdot\text{m}$$

Pour l'équilibre, l'action du sol sur la borne en A doit comporter une force verticale de 2 590 N dirigée vers le haut **et** un moment de 1 735 N·m de sens opposé à celui du poids. Seule une **liaison encastrement** (liaison complète, qui supprime tout mouvement) transmet à la fois des forces et des moments dans toutes les directions : la borne doit être encastrée dans le sol, par exemple par une platine boulonnée sur des tiges d'ancrage scellées dans un massif en béton. Un simple appui ou une articulation laisserait la borne basculer. **Le design de la borne ne suffit donc pas à sa stabilité : il faut l'encastrer.**

> [!METHODE]
> Pour choisir une liaison, listez les actions que l'équilibre impose (ici une force verticale et un moment), puis retenez la liaison qui les transmet toutes. La question de la partie appelle une réponse nette : le décalage de 670 mm entre G et le pied interdit la stabilité sans encastrement.

## Partie 6 — Le Trambus s'inscrit-il dans une démarche de développement durable ?

**Rappel de cours.** Une synthèse « développement durable » reprend les conclusions des trois piliers (sociétal, environnemental, économique), puis évalue l'apport d'une solution technique précise. Elle s'appuie sur les résultats déjà établis, sans nouveau calcul long.

### Q6.1

> [!INDICATION]
> Pour le bus électrique, regroupez les conclusions des parties 1, 2 et 3 sous les trois piliers.

> [!INDICATION]
> Pour le biberonnage, comparez la situation avec et sans recharge en ligne (partie 4), puis voyez ce que le réseau du DT7 permet entre le véhicule et le poste de supervision.

#### Solution

**Bien-fondé du bus électrique : les trois piliers du développement durable sont satisfaits.**

- **Pilier social (sociétal)** : alternative fiable à la voiture face à la saturation annoncée et au doublement estival de la population, parcs relais aux entrées de l'agglomération, meilleure qualité de vie (partie 1).
- **Pilier environnemental** : environ 1 139 t de CO₂e évitées par bus sur 12 ans (84 % de moins qu'un diesel), aucune émission de CO₂ à l'échappement et moins de bruit de motorisation (partie 2).
- **Pilier économique** : coût par voyageur inférieur d'environ 0,5 € à celui du tramway, soit environ 4 millions d'euros par an (partie 3).

**Plus-value du biberonnage :**

- le biberonnage divise par cinq le nombre de batteries à embarquer. Les 3 batteries du toit (150 kWh) suffisent avec les recharges de la Q4.7. Sans recharge en ligne, il faudrait 15 batteries de 50 kWh, soit 750 kWh de capacité pour les 740 kWh nécessaires en Q4.3.
- réduire le nombre de batteries allège le véhicule et limite les besoins en matières premières. Cela peut aussi réduire la consommation, le coût d'achat des batteries et leur empreinte carbone de fabrication.
- la recharge de 5 min s'effectue pendant l'arrêt prévu au terminus : le véhicule reste en service toute la journée sans retour au dépôt ;
- le réseau informatique du Trambus (DT7) relie l'ordinateur de bord, la badgeuse et l'afficheur au poste de supervision par un modem Wi-Fi et des antennes relais. Cette liaison permet de transmettre régulièrement l'état des batteries au poste de supervision. En cas de recharge manquée, celui-ci peut prévenir le conducteur et organiser une intervention.

**Le Trambus électrique à biberonnage s'inscrit donc pleinement dans une démarche de développement durable.**

> [!METHODE]
> Une synthèse se construit à partir des conclusions intermédiaires : relisez vos réponses Q1.4, Q2.5, Q3.3 et Q4.8 et citez leurs chiffres clés plutôt que des généralités.

## Partie A (SIN) — Comment détecter une défaillance des batteries ?

L'état de chaque bloc de batteries est mesuré par un capteur intelligent IBS (DTS1), qui transmet l'état de charge (SoC) et l'état de santé (SoH) à l'ordinateur de bord.

**Rappel de cours.** Une **chaîne d'information** comprend les fonctions **acquérir** (capter une grandeur physique et la traduire en signal), **traiter** (calculer, décider), **communiquer** (transmettre vers d'autres systèmes) ; une fonction **adapter** désigne la mise en forme d'un signal, comme la conversion analogique/numérique. Un signal **analogique** varie de façon continue ; un signal **numérique** ne prend qu'un nombre fini de valeurs codées en binaire. Un convertisseur analogique/numérique (CAN) de n bits et de pleine échelle PE a pour **quantum** (ou résolution)

$$q = \frac{PE}{2^n}$$

soit la largeur d'un intervalle de tension associé à un code du CAN idéal. La loi d'Ohm pour un shunt s'écrit U = R × I.

### QA.1

> [!INDICATION]
> Suivez le trajet de l'information dans le DRS1 de gauche à droite : mesure, conversion, calcul, transmission. Chaque bloc correspond à l'un des quatre mots proposés, un même mot pouvant servir plusieurs fois.

> [!INDICATION]
> Repérez le bloc qui change la nature de l'information. Sous quelle forme reçoit-il la mesure et sous quelle forme la transmet-il au contrôleur ?

#### Solution

**Fonctions (DRS1) :**

| Bloc du capteur IBS | Fonction |
|---|---|
| Résistance shunt (mesure de courant) | Acquérir |
| Pont diviseur de tension (mesure de la tension) | Acquérir |
| Capteur de température | Acquérir |
| Convertisseur analogique/numérique | Adapter |
| Contrôleur | Traiter |
| Émetteur/récepteur LIN | Communiquer |

**Nature de l'information (parties grisées du DRS1) :**

| Emplacement | Nature |
|---|---|
| Grandeurs mesurées en entrée (courant, tension, température de la batterie) | Analogique |
| Signaux entre les capteurs et le convertisseur | Analogique |
| Données entre le convertisseur et le contrôleur | Numérique |
| Données entre le contrôleur et l'émetteur/récepteur LIN | Numérique |
| Trame sur le bus LIN | Numérique |

> [!PIEGE]
> Le convertisseur fait partie de la mesure, mais la liste impose quatre mots pour six blocs : le seul bloc qui transforme la nature du signal reçoit « Adapter ». Les trois capteurs reçoivent tous « Acquérir ».

### QA.2

> [!INDICATION]
> La valeur du shunt figure sur le schéma fonctionnel du DTS1. Calculez la tension à ses bornes pour le courant maximal.

> [!INDICATION]
> Comparez cette tension à la plage d'entrée du convertisseur : la plage est-elle entièrement parcourue ?

#### Solution

Le DTS1 donne $R_{\text{shunt}} = 12\ \text{m}\Omega$.

$$U_{I\max} = R_{\text{shunt}} \times I_{\max}$$

$$U_{I\max} = 12 \times 10^{-3} \times 400$$

$$\boxed{U_{I\max} = 4{,}8\ \text{V}}$$

La tension maximale de 4,8 V reste inférieure à 5 V : la plage du convertisseur **n'est pas utilisée dans toute son amplitude**, mais à 96 % (0,2 V restent inutilisés). Le choix est judicieux : la plage est presque entièrement exploitée, sans risque de saturation à 400 A.

> [!METHODE]
> Un capteur est bien adapté à son convertisseur quand le signal maximal approche la pleine échelle sans la dépasser : en dessous, on utilise moins de codes du convertisseur ; au-dessus, la mesure sature.

### QA.3

> [!INDICATION]
> Le quantum en tension se calcule à partir de la plage (5 V) et du nombre de bits. Calculez 2¹² avant de diviser.

> [!INDICATION]
> Pour passer du quantum en tension au quantum en courant, utilisez la relation du shunt donnée dans l'énoncé.

#### Solution

Quantum en tension d'un convertisseur 12 bits de plage 0 à 5 V :

$$q_U = \frac{5}{2^{12}}$$

$$q_U = \frac{5}{4\,096}$$

$$\boxed{q_U \approx 1{,}22\ \text{mV}}$$

Quantum en courant, par la relation du shunt :

$$q_I = \frac{q_U}{R_{\text{shunt}}}$$

$$q_I \approx \frac{1{,}22 \times 10^{-3}}{12 \times 10^{-3}}\ \text{A}$$

$$\boxed{q_I \approx 102\ \text{mA}}$$

Le pas de mesure de 102 mA est inférieur aux 500 mA exigés. **La résolution est suffisante dans le modèle du sujet.** Le quantum seul ne permet pas d'évaluer la précision globale du capteur. Certains ouvrages divisent par 2¹² − 1 = 4 095 ; le résultat ne change pas au centième de millivolt près.

> [!PIEGE]
> 2¹² vaut 4 096, pas 24. Et des millivolts divisés par des milliohms donnent des ampères : 1,22 mV / 12 mΩ ≈ 0,10 A.

## Partie B (SIN) — Comment communiquer les informations à l'ordinateur de bord ?

Les capteurs IBS répondent à l'ordinateur de bord par un bus LIN (DTS2) : on calcule la durée d'un échange, puis on décode une trame relevée (DRS2).

**Rappel de cours.** Le **bus LIN** fonctionne en **maître-esclave** : le maître envoie un en-tête (Break, Sync, identifiant), l'esclave désigné répond par ses données et un octet de contrôle (checksum). Hors Break, chaque octet est envoyé en **liaison série asynchrone** : un bit de start à 0, les 8 bits de données **poids faible en tête**, un bit de stop à 1, soit 10 bits par octet. La durée d'une trame vaut nombre de bits / débit. Le **OU exclusif** (⊕) vaut 1 quand ses deux entrées diffèrent ; enchaîné sur plusieurs bits, il vaut 1 si le nombre de 1 est impair : c'est un bit de **parité**. Poids des bits d'un octet, de b7 à b0 : 128, 64, 32, 16, 8, 4, 2, 1.

### QB.1

> [!INDICATION]
> Faites l'inventaire des champs de la trame dans le tableau du DTS2 et comptez les bits de chacun, start et stop compris.

> [!INDICATION]
> Le capteur renvoie deux octets de données (SoH puis SoC) : le champ Data compte donc deux octets encadrés chacun.

#### Solution

| Champ | Composition (DTS2) | Nombre de bits |
|---|---|---|
| Break | 13 bits à 0 et 1 bit à 1 | 14 |
| Sync | start, 1 octet, stop | 10 |
| Id | start, 6 bits d'identifiant, 2 bits de parité, stop | 10 |
| Data | 2 octets (SoH puis SoC), chacun avec start et stop | 20 |
| Checksum | start, 1 octet, stop | 10 |

$$N = 14 + 10 + 10 + 2 \times 10 + 10$$

$$\boxed{N = 64\ \text{bits}}$$

La trame du DRS2 permet de vérifier ce total : entre les deux périodes de repos, on compte bien 64 bits.

> [!PIEGE]
> Le Break ne suit pas le format série : il compte 14 bits sans start ni stop. Et chaque octet de données ajoute 10 bits, pas 8.

### QB.2

> [!INDICATION]
> Durée = nombre de bits / débit, avec 1 kbit/s = 1 000 bits par seconde.

> [!INDICATION]
> L'exigence porte sur les trois blocs, interrogés séparément : combien de trames faut-il ?

#### Solution

$$t_{\text{trame}} = \frac{N}{D}$$

$$t_{\text{trame}} = \frac{64}{1\,000}$$

$$\boxed{t_{\text{trame}} = 64\ \text{ms}}$$

L'ordinateur de bord interroge séparément les trois blocs, soit trois trames :

$$t_3 = 3 \times 64$$

$$t_3 = 192\ \text{ms}$$

Comme 192 ms < 500 ms, **l'état des trois blocs est obtenu dans le temps imposé : le cahier des charges est respecté**, avec une marge d'environ 300 ms pour les temps morts entre les trames.

> [!PIEGE]
> Comparer une seule trame (64 ms) aux 500 ms ne répond pas à l'exigence, qui porte sur les trois blocs.

### QB.3

> [!INDICATION]
> Le Break est déjà repéré sur le DRS2. Découpez la suite en paquets de 10 bits commençant chacun par un start à 0 et finissant par un stop à 1.

> [!INDICATION]
> Repérez dans le DTS2 les champs de l'en-tête et de la réponse. Pour les deux cases de données, retrouvez l'ordre d'envoi indiqué au début de la partie B.

#### Solution

Découpage de la trame du DRS2, bits lus de gauche à droite dans l'ordre d'émission :

```text
Ligne au repos : 11
Break          : 0000000000000 1   (13 bits à 0, puis le délimiteur à 1)
Sync           : 0 10101010 1      (start, octet 55 hexa émis poids faible en tête, stop)
Id             : 0 110101 ?? 1     (start, Id0 à Id5, P0 et P1, stop)
Data 1 (SoH)   : 0 11010010 1      (start, b0 à b7, stop)
Data 2 (SoC)   : 0 01001100 1      (start, b0 à b7, stop)
Checksum       : 0 10111110 1      (start, b0 à b7, stop)
Ligne au repos : 11
```

Les cinq cases grisées du DRS2 reçoivent, de gauche à droite : **Sync**, **Identifiant (Id)**, **Data 1 = SoH**, **Data 2 = SoC**, **Checksum**. Break, Sync et Id forment l'en-tête émis par le maître (l'ordinateur de bord) ; Data et Checksum forment la réponse émise par l'esclave (le capteur IBS).

> [!METHODE]
> Le champ Sync sert de point de repère : 55 en hexadécimal s'écrit (01010101)₂ ; émis poids faible en tête et encadré par start et stop, il donne l'alternance 0101010101, facile à reconnaître juste après le Break.

### QB.4

> [!INDICATION]
> Dans chaque champ, retirez le start et le stop, puis remettez les bits utiles dans l'ordre du poids fort au poids faible. Combien de bits du champ Id appartiennent à l'identifiant lui-même ?

> [!INDICATION]
> Pour la conversion en décimal, additionnez les poids des bits à 1.

#### Solution

Après retrait des bits de start et de stop, on conserve les six bits de l'identifiant sans les deux bits de parité, et les huit bits de chaque donnée. Ils sont émis poids faible en tête. On les réécrit donc du poids fort au poids faible.

| Champ | Bits reçus après le start | Valeur binaire | Valeur décimale |
|---|---|---|---|
| Identifiant (Id0 à Id5) | 1 1 0 1 0 1 | (101011)₂ | 43 |
| SoH (b0 à b7) | 1 1 0 1 0 0 1 0 | (01001011)₂ | 75 |
| SoC (b0 à b7) | 0 1 0 0 1 1 0 0 | (00110010)₂ | 50 |

$$\text{SoH} = 2^6 + 2^3 + 2^1 + 2^0$$

$$\boxed{\text{SoH} = 75}$$

$$\text{SoC} = 2^5 + 2^4 + 2^1$$

$$\boxed{\text{SoC} = 50}$$

À compléter sur le DRS2 : identifiant (101011)₂ ; SoH (01001011)₂, soit 75 ; SoC (00110010)₂, soit 50. L'identifiant lu est bien celui que l'énoncé impose ensuite, (101011)₂. L'octet de contrôle se lit (01111101)₂, soit 125. Le DTS2 ne donne pas sa règle de calcul. L'égalité 125 = 75 + 50 ne suffit donc pas à valider les données.

> [!PIEGE]
> Lire les bits dans l'ordre d'arrivée donnerait (11010010)₂ = 210 pour le SoH, valeur impossible pour un pourcentage. Un résultat supérieur à 100 doit alerter sur l'ordre des bits.

### QB.5

> [!INDICATION]
> Revenez aux définitions du DTS1 : le SoH compare la capacité actuelle à la capacité nominale, le SoC compare la charge présente à la capacité actuelle.

#### Solution

- **SoH = 75 %** : le bloc a perdu un quart de sa capacité nominale.
- **SoC = 50 %** : le bloc est chargé à la moitié de sa capacité actuelle, soit 0,75 × 0,50 = 37,5 % de sa capacité nominale.

**Le bloc a vieilli et il est à mi-charge.** Le DTS1 ne fixe aucun seuil de remplacement. La décision de recharger le véhicule dépend aussi de l'état des deux autres blocs et du retard éventuel du Trambus.

> [!METHODE]
> Les deux indicateurs se combinent : la charge réellement disponible, rapportée à la capacité d'une batterie neuve, vaut SoC × SoH.

### QB.6

> [!INDICATION]
> Écrivez (101011)₂ sous la forme id5 id4 id3 id2 id1 id0 : le bit de gauche est id5.

> [!INDICATION]
> Appliquez les deux formules avec la table du OU exclusif, en remarquant la barre qui couvre toute l'expression de P1.

> [!INDICATION]
> Comparez vos valeurs à celles obtenues par l'ordinateur de bord.

#### Solution

L'identifiant (101011)₂ s'écrit id5 id4 id3 id2 id1 id0 :

| id5 | id4 | id3 | id2 | id1 | id0 |
|---|---|---|---|---|---|
| 1 | 0 | 1 | 0 | 1 | 1 |

$$P_0 = \mathrm{id}_0 \oplus \mathrm{id}_1 \oplus \mathrm{id}_2 \oplus \mathrm{id}_4$$

$$P_0 = 1 \oplus 1 \oplus 0 \oplus 0$$

$$\boxed{P_0 = 0}$$

$$P_1 = \overline{\mathrm{id}_1 \oplus \mathrm{id}_3 \oplus \mathrm{id}_4 \oplus \mathrm{id}_5}$$

$$P_1 = \overline{1 \oplus 1 \oplus 0 \oplus 1}$$

$$P_1 = \overline{1}$$

$$\boxed{P_1 = 0}$$

Les deux bits « ?? » du champ Id sur le DRS2 valent donc 0 et 0.

Les valeurs recalculées à la réception (P0 = 0 et P1 = 0) concordent avec les valeurs attendues. **Le contrôle de parité ne détecte aucune erreur sur l'identifiant.** Il ne garantit pas que l'identifiant est exact. Par exemple, si id0 et id2 s'inversent ensemble, P0 reste inchangé et ces bits n'interviennent pas dans P1. La parité de l'identifiant ne contrôle pas les octets SoH et SoC.

> [!PIEGE]
> Oublier la barre sur P1 donne P1 = 1 et conduit à conclure, à tort, à une erreur de transmission.

## Partie C (SIN) — Comment gérer le biberonnage ?

Le serveur central décide, au terminus, de recharger ou non le véhicule selon son retard et l'énergie de ses batteries. On écrit l'équation logique de cette décision, puis on complète le programme correspondant à l'algorigramme du DTS4.

**Rappel de cours.** En logique, « & » (ou ·) note le **ET**, « + » le **OU**, la barre le **NON** ; le ET est prioritaire sur le OU. Une comparaison (A < B) est une expression booléenne qui vaut 1 si elle est vraie et 0 sinon. Dans un algorigramme, un rectangle est une action, un losange un test ; une boucle « Tant que condition Faire » répète son corps tant que la condition, testée avant chaque passage, est vraie.

### QC.1

> [!INDICATION]
> L'énoncé donne deux cas de charge reliés par un OU ; le premier combine deux conditions par un ET, dont l'une porte sur le retard.

> [!INDICATION]
> « Chargées en moyenne » : la moyenne des trois états de charge se compare au seuil de 90 %. Traduisez soigneusement « ne sont pas chargées à plus de 90 % ».

#### Solution

La charge est validée si le véhicule n'est pas en retard **et** si la charge moyenne des trois blocs ne dépasse pas 90 %, **ou** si l'énergie stockée est inférieure à l'énergie minimale nécessaire pour un trajet :

$$\overline{\mathrm{Retard}}\ \&\ \left(\frac{\mathrm{SOC1} + \mathrm{SOC2} + \mathrm{SOC3}}{3} \le 90\right) + \left(\mathrm{EBatt} < \mathrm{Emin}\right)$$

Le premier blanc reçoit (SOC1 + SOC2 + SOC3) / 3 ≤ 90 et le second EBatt. « & » désigne le ET logique, « + » le OU logique et la barre le NON. La condition sur la moyenne peut aussi s'écrire SOC1 + SOC2 + SOC3 ≤ 270 ; l'inégalité stricte (< 90) ne diffère que pour une moyenne exactement égale à 90 %.

> [!PIEGE]
> Tester chaque bloc séparément (SOC1 ≤ 90 & SOC2 ≤ 90 & SOC3 ≤ 90) ne traduit pas l'énoncé, qui parle de charge **moyenne**.

### QC.2

> [!INDICATION]
> Faites la liste des fonctions du DTS5 déjà présentes dans le DRS3 ; les lignes vides se complètent avec les autres.

> [!INDICATION]
> Associez chaque rectangle de l'algorigramme à une fonction : « Lecture état Trambus », « Estimation énergie batteries », les deux ordres « stopper ». Vérifiez les paramètres attendus par chaque fonction.

#### Solution

Les fonctions du DTS5 non encore utilisées sont donnerEtatTram, estimerEnergie, stopperCharge et stopperTram.

```text
1  Fonction gererBiberonnage( idTram ) :
2      SOH1, SOC1, SOH2, SOC2, SOH3, SOC3 = LectureDonnees( idTram )
3      tramFonctionnel = donnerEtatTram(SOH1, SOH2, SOH3)
4      Si tramFonctionnel alors :
5          Retard = horaireDepasse(idTram)
6          EBatt = estimerEnergie(SOH1, SOC1, SOH2, SOC2, SOH3, SOC3)
7          Tant que : (NON Retard ET (SOC1 + SOC2 + SOC3) / 3 <= 90) OU (EBatt < Emin) Faire :
8              demanderCharge(idTram)
9              Retard = horaireDepasse(idTram)
10             SOH1, SOC1, SOH2, SOC2, SOH3, SOC3 = LectureDonnees( idTram )
11             EBatt = estimerEnergie(SOH1, SOC1, SOH2, SOC2, SOH3, SOC3)
12         Fin Tant que
13         stopperCharge(idTram)
14     Sinon :
15         stopperTram(idTram)
16     Fin Si
```

Correspondance avec le DTS4 : la ligne 3 réalise « Lecture état Trambus », les lignes 6 et 11 « Estimation énergie batteries », la ligne 13 « Transmission ordre de stopper la charge » (sortie non du test « Activer la charge ? ») et la ligne 15 « Transmission ordre de stopper le Trambus » (sortie non du test « Trambus fonctionnel ? »).

> [!METHODE]
> Pour traduire un algorigramme, suivez-le case par case : chaque rectangle devient une instruction, chaque losange un Si ou un Tant que selon que la flèche revient en arrière (boucle) ou non. La mise à jour des variables testées (lignes 9 à 11) doit figurer dans la boucle, sinon la condition ne change jamais.

### QC.3

> [!INDICATION]
> Évaluez chaque terme de la condition de la ligne 7 avec les valeurs proposées, puis déterminez si la boucle continue ou s'arrête.

#### Solution

Avec Retard = vrai, EBatt > Emin et une charge moyenne de 50 % :

- $\overline{\mathrm{Retard}} = 0$ : le premier terme est faux, bien que la charge moyenne soit inférieure à 90 % ;
- la comparaison EBatt < Emin est fausse : le second terme est faux ;
- la condition du « Tant que » vaut 0 + 0 = 0 : la boucle s'arrête au test suivant.

Le programme exécute alors la ligne 13, stopperCharge(idTram) : **le chauffeur reçoit l'ordre de stopper la charge** et de reprendre la route. C'est le cas 2 du DTS5 : en retard, le véhicule n'est rechargé que jusqu'à disposer de l'énergie suffisante pour atteindre le prochain terminus.

> [!PIEGE]
> La charge moyenne de 50 % ne suffit pas à poursuivre la charge : elle n'intervient que si le véhicule est à l'heure.

## Bilan

**Résultats à retenir.**

- Sociétal : 205 274 personnes de plus début août, 81 % des touristes en voiture ; quatrième parc relais au sud-ouest, sur le flux de 30 000 véhicules par jour.
- Écologique : 876 000 km en 12 ans, 1 352,5 t de CO₂e en diesel contre 213,7 t en VEB, soit 1 139 t évitées (84 %).
- Économique : environ 21 900 voyageurs par jour, environ 3,45 € par voyageur en tramway contre 2,95 € en Trambus, près de 4 millions d'euros par an.
- Énergie : 61 allers-retours le vendredi, 8 retenus par véhicule pour le dimensionnement, 740 kWh nécessaires (15 batteries) contre 150 kWh logeables (3 batteries) ; 41,7 kWh apportés par biberonnage pour 47 kWh consommés par trajet ; 64,7 kWh restants après 8 allers-retours.
- Borne : G = G1, P ≈ 2 590 N (5,2 cm), d = 670 mm (33,5 mm sur le dessin), M ≈ 1 735 N·m, liaison encastrement.
- SIN : acquérir, adapter, traiter, communiquer ; 4,8 V sous 400 A ; quantum de 1,22 mV soit 102 mA ; trame de 64 bits, 64 ms, 192 ms pour trois blocs ; identifiant (101011)₂, SoH = 75 %, SoC = 50 %, P0 = 0 et P1 = 0 ; arrêt de la charge en cas de retard dès que l'énergie suffit.

**Méthodes à retenir.**

- Pour vérifier une exigence chiffrée, comparer le résultat à la valeur demandée et conclure sur le respect du cahier des charges.
- Dimensionner dans le cas le plus défavorable, arrondir vers le haut ce qui est nécessaire et vers le bas ce qui tient dans une place donnée.
- Écrire un bilan énergétique complet (stock, consommations, apports) et vérifier qu'il reste dans les bornes physiques à chaque étape.
- Pour les octets de cette trame LIN, retirer les bits de start et de stop, puis réécrire les bits utiles du poids fort au poids faible. Écarter les bits de parité pour lire l'identifiant.
- Traduire un cahier des charges en équation logique mot à mot : « et », « ou », « ne pas », « en moyenne », « plus de ».

**Prérequis à revoir.** Conversions d'unités d'énergie et de masse ; E = P × Δt ; poids, échelle de représentation des forces, moment d'une force et liaisons usuelles ; chaîne d'information et nature des signaux ; quantum d'un CAN ; binaire, hexadécimal et OU exclusif ; structures algorithmiques Si et Tant que.

**Questions transposables.** Le bilan énergétique avec recharge partielle (Q4.6 à Q4.8) peut se retrouver dans d'autres sujets sur les véhicules électriques ; le quantum d'une chaîne capteur et CAN (QA.2, QA.3), la durée d'une trame série (QB.1, QB.2) et le décodage poids faible en tête (QB.4) sont des classiques de l'enseignement SIN ; le choix d'une liaison d'après les actions à transmettre (Q5.4) se transpose à d'autres problèmes de statique.
