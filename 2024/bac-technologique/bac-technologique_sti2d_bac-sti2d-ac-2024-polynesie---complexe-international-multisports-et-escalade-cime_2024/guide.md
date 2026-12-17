# Bac technologique STI2D — Bac STI2D AC 2024 Polynésie - Complexe International Multisports et Escalade CIME 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1a7c2ab37b9a472b38127382a944b15aff79c896#diff-1c63a1f39c4721e406647f3a18ce6c0c48975b64d5c50b1824315559640c9809) |

## Présentation du sujet

L’épreuve de spécialité Ingénierie, innovation et développement durable, enseignement spécifique Architecture et construction, dure 4 heures. Les deux parties sont obligatoires et indépendantes. Le sujet conseille 2 h 30 pour la partie commune (12 points) et 1 h 30 pour la partie spécifique (8 points). Il faut rendre deux copies séparées et les documents réponses. La calculatrice est autorisée dans les conditions de la page de garde.

Le fil conducteur est la conception et l’exploitation du CIME à Troyes. Dans la partie commune, la comparaison du transport prépare une décision multicritère. L’étude se poursuit avec le choix d’un poteau, le dimensionnement du traitement d’air, le pilotage d’un marquage lumineux et les communications IPv4. Dans la partie spécifique, on calcule l’isolation d’un mur, on repère une zone où la condensation est possible, puis on revoit le plan d’un vestiaire.

Les calculs de consommation, le tableau des masses, le dimensionnement des rubans et les résistances thermiques s’appuient sur des relations directes. Les changements d’unité et le passage des textes aux schémas demandent davantage d’attention. Repérez au début de chaque partie les tableaux et tracés à rendre. Gardez du temps dans la partie spécifique pour reporter la température de rosée, les cotes du plan et les dégagements. Cherchez d’abord chaque réponse, ouvrez une indication si vous bloquez, puis reprenez le calcul ou le tracé avant de consulter la solution.

## Partie commune (12 points)

La partie commune demande des calculs, des décisions argumentées et le report de résultats sur les documents DR1 à DR6.

## Partie 1 — Comment le projet du complexe sportif « CIME » s’inscrit-il dans une démarche de développement durable ?

Pour comparer deux modes de transport, on garde la même distance, le même effectif et le même périmètre de comparaison. **Rappel de cours** — Une consommation s’exprime en quantité d’énergie, tandis qu’une émission s’exprime en masse d’équivalent CO₂. Une donnée par kilomètre peut être exprimée par véhicule ou par passager selon le besoin.

### Q1.1

> [!INDICATION]
> Pour chacun des trois piliers, associez un fait propre au CIME à un effet sur le territoire ou sur les usagers.

#### Solution

- **Environnement** — L’approvisionnement en circuits courts réduit les distances de transport des matériaux et les émissions associées.
- **Société** — L’aire multisports et les aménagements accessibles développent la pratique du handisport. Les tribunes comprennent notamment 50 places adaptées aux personnes à mobilité réduite.
- **Économie** — L’accueil de stages et de compétitions soutient l’activité locale, notamment l’hébergement et la restauration.

### Q1.2

> [!INDICATION]
> Calculez la consommation par kilomètre, puis appliquez-la à la distance de l’aller.

#### Solution

Pour un véhicule, la consommation sur le trajet est le produit de la consommation pour 100 km par $d/(100\,\mathrm{km})$. Pour $d=186\,\mathrm{km}$, on obtient **56,73 L de gazole par car** et **38,688 kWh d’électricité par van**.

### Q1.3

> [!INDICATION]
> Vérifiez qu’après l’arrondi toutes les personnes ont une place. Calculez ensuite le prix pour un véhicule, puis pour l’ensemble des véhicules de ce type.

#### Solution

Le nombre de véhicules s’obtient en divisant 91 par le nombre de places puis en arrondissant à l’entier supérieur. Il faut **2 cars** de 61 places ou **13 vans** de 7 places.

Le coût est le produit du nombre de véhicules, de la consommation unitaire sur le trajet et du prix unitaire de l’énergie.

$$C_{\mathrm{cars}}=2\times56{,}73\times1{,}90$$

$$\boxed{C_{\mathrm{cars}}\simeq215{,}57\ \text{euros}}$$

$$C_{\mathrm{vans}}=13\times38{,}688\times0{,}2062$$

$$\boxed{C_{\mathrm{vans}}\simeq103{,}71\ \text{euros}}$$

> [!PIEGE]
> Un quotient décimal avec une partie fractionnaire indique qu’il faut un véhicule supplémentaire, même si les places de ce dernier sont en partie vides. Calculez le prix avec la consommation entière de chacun des véhicules mobilisés.

### Q1.4

> [!INDICATION]
> Distinguez l’énergie contenue dans le carburant livré de l’énergie utilisée en amont pour l’obtenir.

> [!INDICATION]
> Sur un kilomètre, convertissez les litres de gazole en kilowattheures de carburant. Utilisez la définition du rendement, puis précisez le nombre de passagers retenu au dénominateur.

#### Solution

En notant $c_{\mathrm{gazole}}$ la consommation en litres par kilomètre, $e_{\mathrm{gazole}}$ le contenu énergétique d’un litre et $\eta_{\mathrm{raff}}$ le rendement de raffinage, l’énergie primaire par kilomètre du car est donnée par

$$e_{\mathrm{p,car}}=\frac{c_{\mathrm{gazole}}e_{\mathrm{gazole}}}{\eta_{\mathrm{raff}}}$$

$$e_{\mathrm{p,car}}=\frac{0{,}305\times9{,}82}{0{,}94}\ \mathrm{kWh_{ep}\,km^{-1}}$$

$$\boxed{e_{\mathrm{p,car}}\simeq3{,}19\ \mathrm{kWh_{ep}\,km^{-1}}}$$

On divise la consommation des véhicules par le nombre de passagers qu’ils transportent.

| Remplissage | Car(s), en kWhₑₚ par passager et par km | Van(s), en kWhₑₚ par passager et par km |
|---|---:|---:|
| Véhicule plein | $3{,}1863/61\simeq0{,}0522$ | $0{,}71/7\simeq0{,}101$ |
| Moyenne pour les 91 personnes, avec 2 cars ou 13 vans | $2\times3{,}1863/91\simeq0{,}0700$ | $13\times0{,}71/91\simeq0{,}101$ |

> [!METHODE]
> Le rendement est le quotient de l’énergie obtenue en sortie par l’énergie fournie en entrée. Un raffinage avec des pertes nécessite donc davantage d’énergie en amont que celle contenue dans le litre de carburant obtenu. Pour les vans, le tableau donne directement la consommation d’énergie primaire par kilomètre.
>
> Pour comparer des véhicules pleins, le dénominateur est le nombre de places par véhicule. Pour comparer le service réellement assuré, calculez la dépense de toute la flotte et divisez par l’effectif réel. Le nombre de places inutilisées explique l’écart entre les deux résultats pour les cars.

### Q1.5

> [!INDICATION]
> Repartez des consommations primaires par kilomètre et par véhicule. Déterminez combien de kilomètres sont parcourus au total dans chaque scénario.

#### Solution

Avec $n$ véhicules, la consommation du trajet est $E_{\mathrm p}=n\,d\,e_{\mathrm p}$. En conservant les valeurs intermédiaires avant arrondi, on obtient

$$\boxed{E_{\mathrm{p,cars}}\simeq1\,185{,}3\ \mathrm{kWh_{ep}}}$$

$$\boxed{E_{\mathrm{p,vans}}=1\,716{,}78\ \mathrm{kWh_{ep}}}$$

> [!METHODE]
> Vous pouvez retrouver le même total à partir de la dépense moyenne par passager réellement transporté. Multipliez-la par la distance et par les 91 personnes en gardant les valeurs avant arrondi. Cette vérification permet de repérer une confusion entre un trajet de véhicule et le déplacement de la délégation.

### Q1.6

> [!INDICATION]
> Remplissez trois colonnes séparées, en euros, en énergie primaire et en émissions d’utilisation. Repérez le scénario favorable dans chaque colonne.

> [!INDICATION]
> Pour les émissions, appliquez le facteur par kilomètre à la flotte entière et convertissez les grammes en kilogrammes.

#### Solution

En phase d’utilisation, les deux cars émettent environ **524 kg éq. CO₂**. On multiplie le facteur de 1 409 g éq. CO₂/km du tableau par 186 km et par 2. Les vans ont un bilan de **0 kg éq. CO₂ sur cette phase**, d’après les données du sujet.

**Les vans électriques sont les moins chers et émettent le moins de GES en phase d’utilisation. Les cars consomment moins d’énergie primaire sur le trajet.** Le choix des vans se justifie si l’on privilégie le coût et les émissions directes. Un trajet principal en train avec une navette mutualisée, un meilleur remplissage des véhicules ou une réduction de la distance parcourue peuvent réduire les impacts du transport.

> [!METHODE]
> Lorsqu’un classement dépend du critère, donnez d’abord les résultats par critère puis annoncez celui qui motive le choix final. La phase « utilisation » du tableau fixe le périmètre de comparaison des émissions. Le bilan des véhicules et de l’électricité sur leur cycle de vie demanderait d’autres données.

## Partie 2 — Comment choisir, dans une démarche d’éco-conception, les matériaux afin de réduire l’impact environnemental de la construction du bâtiment « CIME » ?

On vérifie d’abord que le matériau permet de réaliser le poteau, puis on contrôle les contraintes avant de comparer les solutions. **Rappel de cours** — La masse volumique relie masse et volume. La contrainte moyenne en compression simple est l’effort normal divisé par l’aire de la section.

### Q2.1

> [!INDICATION]
> Dans le DT2, cherchez la caractéristique qui fixe une borne directement comparable à la longueur du poteau.

#### Solution

D’après le DT2, le pin massif permet de réaliser des poteaux de 7 m au maximum, tandis que le pin lamellé collé permet d’atteindre 45 m. **Le lamellé collé permet de réaliser le poteau de 12 m d’un seul tenant.**

### Q2.2

> [!INDICATION]
> Le volume est celui d’un prisme. Vérifiez l’unité de la section du DR1 avant de multiplier par la longueur.

#### Solution

Le volume se calcule par $V=SL$ avec la section en mètres carrés et $L=12\,\mathrm m$. La masse se calcule par $m=\rho V$.

| Matériau | Section (m²) | Volume (m³) | Masse (kg) |
|---|---:|---:|---:|
| Bois lamellé collé | 0,120 | **1,44** | **619,2** |
| Acier de construction | 0,008 | **0,096** | **753,6** |
| Béton armé ultra haute performance | 0,160 | **1,92** | **4 800** |

> [!PIEGE]
> Le passage de millimètres carrés en mètres carrés fait intervenir le carré du facteur de conversion des longueurs. Un mètre carré contient un million de millimètres carrés. Pour le profilé HEA, utilisez l’aire de métal donnée au tableau.

### Q2.3

> [!INDICATION]
> Choisissez la section du poteau qui supporte le plus de poids. Identifiez les deux contributions à l’effort normal à cet endroit.

> [!INDICATION]
> Le poids propre se déduit de la masse déterminée en Q2.2. Choisissez ensuite l’unité de section qui donne directement des MPa.

#### Solution

La compression est maximale au pied du poteau. Elle résulte de la charge verticale appliquée $F=19\,600\,\mathrm N$ (figure 3) et du poids propre $mg$. Avec $g=9{,}81\,\mathrm{N\,kg^{-1}}$, on applique

$$\sigma=\frac{F+mg}{S}$$

La section $S$ est exprimée en millimètres carrés pour obtenir la contrainte en MPa.

| Matériau | Poids propre (N) | Effort au pied (N) | Contrainte (MPa) |
|---|---:|---:|---:|
| Bois lamellé collé | 6 074 | 25 674 | **0,214** |
| Acier de construction | 7 393 | 26 993 | **3,37** |
| Béton armé ultra haute performance | 47 088 | 66 688 | **0,417** |

> [!METHODE]
> Pour visualiser les efforts, imaginez une coupe horizontale près du pied. La partie au-dessus de la coupe transmet la charge de tête et le poids de presque tout le poteau. Au pied, le modèle donne la somme de la charge de tête et du poids entier.
>
> Un newton par millimètre carré vaut un mégapascal. Si vous utilisez une section en mètres carrés, le même calcul donne des pascals. Le contrôle d’unité évite un écart d’un facteur un million.

### Q2.4

> [!INDICATION]
> Abaissez la limite élastique pour intégrer la marge de sécurité. Comparez chaque matériau à sa propre contrainte calculée.

#### Solution

Avec le coefficient de sécurité de 2, la condition est $\sigma\leq\sigma_{\mathrm{adm}}$. La contrainte admissible se calcule par

$$\sigma_{\mathrm{adm}}=\frac{R_{\mathrm e}}{2}$$

| Matériau | Contrainte de l’étude (MPa) | Contrainte admissible (MPa) | Compression vérifiée |
|---|---:|---:|:---:|
| Bois lamellé collé | 0,214 | 16 | Oui |
| Acier de construction | 3,37 | 147,5 | Oui |
| Béton armé ultra haute performance | 0,417 | 30 | Oui |

**Les trois solutions satisfont le critère de résistance en compression du modèle.** La masse, l’impact carbone, le prix et la mise en œuvre comptent aussi dans le choix du poteau.

> [!METHODE]
> Vous pouvez aussi multiplier la contrainte de service par le coefficient de sécurité et comparer le produit à la limite élastique. Les deux écritures traduisent la même condition et le coefficient intervient une seule fois. La vérification porte ici sur la compression simple fixée par l’énoncé.

### Q2.5

> [!INDICATION]
> Pour chaque colonne du DR2, décidez si la valeur la plus élevée ou la plus faible est avantageuse. Attribuez ensuite les points colonne par colonne.

#### Solution

On privilégie la masse la plus faible, la contrainte admissible la plus élevée pour la performance mécanique et le bilan carbone par tonne le plus faible (DR1). Le classement du DR2 donne les points suivants.

| Matériau | Masse | Performances mécaniques | Bilan carbone | Total |
|---|---:|---:|---:|---:|
| Bois lamellé collé | 3 | 1 | 3 | **7** |
| Acier de construction | 2 | 3 | 1 | **6** |
| Béton armé ultra haute performance | 1 | 2 | 2 | **5** |

> [!METHODE]
> Le tableau met sur un pied d’égalité trois critères mesurés dans des unités différentes. Pour la colonne mécanique, le classement présenté repose sur la contrainte admissible. On pourrait aussi comparer des poteaux dimensionnés par leur taux de sollicitation, quotient de la contrainte de service par la contrainte admissible, en précisant ce changement de critère.

### Q2.6

> [!INDICATION]
> Associez le total du DR2 à une vérification chiffrée du critère mécanique.

#### Solution

**Le bois lamellé collé est le meilleur compromis parmi les trois solutions.** Il obtient le meilleur score, donne le poteau le plus léger et présente le bilan carbone le plus bas d’après le DR1. Sa contrainte de service de 0,214 MPa est largement inférieure aux 16 MPa admissibles.

## Partie 3 — Comment assurer efficacement le renouvellement d’air dans le bâtiment « CIME » ?

On part du nombre d’occupants pour dimensionner la centrale de traitement d’air (CTA). **Rappel de cours** — Le débit volumique est le volume qui traverse une section par unité de temps. Son rapport à la section donne la vitesse moyenne de l’air. Le filtre doit laisser passer le débit nécessaire tout en retenant la poussière.

### Q3.1

> [!INDICATION]
> Repérez dans le DT3 le débit par sportif hors piscine et le débit par spectateur. Utilisez le cas du tennis déjà rempli dans le DR3 comme exemple de mise en tableau.

> [!INDICATION]
> Pour un match, identifiez les occupants à compter des deux côtés du terrain. Le débit de projet dépend de la configuration la plus exigeante.

#### Solution

Le débit total est la somme des débits pour les sportifs et les spectateurs.

$$q_v=25\,n_{\mathrm{sportifs}}+18\,n_{\mathrm{spectateurs}}$$

On inclut les joueurs et les remplaçants des deux équipes de basket ou de handball. On retient la configuration à quatre joueurs pour le tennis, comme sur le DR3.

| Sport | Sportifs | Débit sportifs (m³/h) | Spectateurs | Débit spectateurs (m³/h) | Débit total (m³/h) |
|---|---:|---:|---:|---:|---:|
| Tennis | 4 au maximum | 100 | 500 | 9 000 | 9 100 |
| Basket | 34 | 850 | 500 | 9 000 | 9 850 |
| Handball | 28 | 700 | 500 | 9 000 | 9 700 |
| Escalade | 4 | 100 | 3 000 | 54 000 | **54 100** |

Le DT3 laisse implicite le fait que les effectifs de basket et de handball sont par équipe. Si ses nombres sont reportés comme des effectifs totaux, on compte 17 sportifs au basket et 14 au handball. Les débits pour les sportifs sont alors de 425 et 350 m³/h, pour des totaux de 9 425 et 9 350 m³/h. **Le dimensionnement retient dans les deux cas 54 100 m³/h**, pour la compétition d’escalade.

> [!METHODE]
> Dans le tableau DR3, les quantités intitulées « volume d’air renouvelé » sont en mètres cubes par heure. Ce sont des débits. Multipliez le débit unitaire par l’effectif de chaque catégorie puis additionnez les deux débits. Les spectateurs apportent la contribution prépondérante dans le cas de l’escalade.

### Q3.2

> [!INDICATION]
> Cherchez le plus grand débit unitaire du DT4. Comparez le débit que ce modèle permet avec deux appareils puis avec le premier nombre entier suffisant.

#### Solution

Le SIE20 a le débit nominal unitaire maximal du DT4, soit 20 000 m³/h. Deux caissons peuvent fournir au plus 40 000 m³/h. Pour atteindre 60 000 m³/h, il faut **trois caissons SIE20 en parallèle**, chacun parcouru par un tiers du débit total.

> [!METHODE]
> Lorsque des caissons sont en parallèle et que le débit se répartit entre leurs branches, le débit de la centrale est la somme des débits de branche. Si les mêmes appareils sont traversés successivement, chacun est parcouru par le débit de la conduite.

### Q3.3

> [!INDICATION]
> Travaillez sur un seul caisson. Ramenez son débit à la seconde et calculez l’aire réellement ouverte au passage de l’air.

> [!INDICATION]
> Cherchez la colonne « Salle de sport » dans le DT5 pour interpréter le résultat.

#### Solution

La section de passage est $S=2{,}550\times0{,}935\,\mathrm{m^2}$. La vitesse moyenne dans un caisson se calcule en divisant son débit, converti en mètres cubes par seconde, par sa section interne.

$$v=\frac{q_v}{S}$$

$$v=\frac{20\,000/3\,600}{2{,}550\times0{,}935}\ \mathrm{m\,s^{-1}}$$

$$\boxed{v\simeq2{,}33\ \mathrm{m\,s^{-1}}}$$

Cette vitesse est inférieure aux 4 m/s indiqués pour une salle de sport dans le DT5. **Le critère de vitesse lié à la gêne sonore est respecté.**

> [!PIEGE]
> Pour la vitesse dans un caisson, prendre le débit de toute la CTA reviendrait à faire passer le débit des trois branches dans une seule. La section utile est obtenue à partir des dimensions intérieures, après conversion en mètres.

### Q3.4

> [!INDICATION]
> Passez en revue les dimensions, le débit, la capacité de filtration et la perte de charge. Un seul critère dépassé suffit à écarter une référence.

> [!INDICATION]
> Parmi les filtres qui ont la bonne largeur et la bonne hauteur, cherchez la coupure adaptée à la poussière décrite puis appliquez le plafond de perte de charge.

#### Solution

**Le filtre A7 est retenu.** Ses dimensions de face (2 550 × 935 mm) correspondent à celles du caisson. Son débit nominal de 22 500 m³/h couvre les 20 000 m³/h par caisson et sa perte de charge initiale de 85 Pa est inférieure au maximum de 100 Pa.

Sa classe PM2,5, au sens des seuils donnés par le DT6, couvre la fraction des particules de magnésie située entre 2,5 et 10 µm. Le filtre A5, classé PM10, présente un seuil de filtration de 10 µm selon le DT6. Pour le filtre UF7 de classe PM1, la perte de charge indiquée est de 120 Pa.

> [!METHODE]
> L’efficacité de rétention et la perte de charge sont deux caractéristiques distinctes. Le dimensionnement utilise la perte de charge initiale indiquée au catalogue. La classe de filtration retenue couvre une plage de tailles selon le DT6. Pour quantifier la rétention de particules plus fines, il faudrait disposer des performances détaillées du filtre.

### Q3.5

> [!INDICATION]
> Résumez les résultats du dimensionnement dans l’ordre du besoin d’air neuf, du passage dans les caissons et de la filtration.

#### Solution

La CTA réversible assure le renouvellement de l’air, le chauffage et le rafraîchissement. **Les trois caissons SIE20 équipés de filtres A7** assurent un débit nominal de 60 000 m³/h avec la marge demandée sur les 54 100 m³/h du cas le plus chargé. La vitesse dans chaque caisson satisfait le critère acoustique du DT5 et la filtration PM2,5 respecte le seuil de perte de charge initiale.

## Partie 4 — Comment matérialiser sur l’aire multisports du bâtiment « CIME » un marquage au sol adapté au handisport ?

On dimensionne l’éclairage par aire, puis on suit le signal depuis le bouton jusqu’au traitement de la commande. **Rappel de cours** — Pour un équipement caractérisé par une puissance par mètre, la puissance électrique mobilisée augmente avec la longueur utilisée. Dans un programme, un test sélectionne une branche et une affectation change l’état mémorisé.

### Q4.1

> [!INDICATION]
> Comparez ce que voit un sportif lorsque les tracés sont superposés et lorsqu’une seule discipline est affichée.

#### Solution

**Le plancher lumineux affiche uniquement les lignes du sport choisi.** Les tracés des autres disciplines s’éteignent, ce qui rend l’aire de jeu plus lisible pour les sportifs et les spectateurs. Le plancher diffuse la lumière des DEL sans éblouir les joueurs.

### Q4.2

> [!INDICATION]
> Identifiez les deux données qui s’appliquent à chaque mètre installé, puis les deux capacités qui fixent un nombre entier de composants.

> [!INDICATION]
> Utilisez la longueur installée pour les DEL et la puissance. Arrondissez les nombres de rubans achetés et de blocs à l’entier supérieur.

#### Solution

Pour une longueur installée $L$ en mètres, le DT7 donne 320 DEL par mètre et des rubans de 5 m découpables. Les lois de calcul sont

$$N_{\mathrm{DEL}}=320L$$

$$N_{\mathrm{rubans}}=\left\lceil\frac{L}{5}\right\rceil$$

$$P=8L$$

$$N_{\mathrm{blocs}}=\left\lceil\frac{P}{400}\right\rceil$$

La notation $\lceil x\rceil$ désigne le plus petit entier supérieur ou égal à $x$. La puissance en watts repose sur la longueur réellement posée.

| Aire de jeu | Longueur (m) | Nombre de DEL | Rubans de 5 m | Puissance (W) | Blocs 24 V / 400 W |
|---|---:|---:|---:|---:|---:|
| Foot fauteuil électrique | 156 | **49 920** | **32** | **1 248** | **4** |
| Basket fauteuil | 258 | **82 560** | **52** | **2 064** | **6** |
| Hand fauteuil | 217 | **69 440** | **44** | **1 736** | **5** |
| Tennis fauteuil | 147 | **47 040** | **30** | **1 176** | **3** |

> [!METHODE]
> Par exemple, le tracé Foot consomme la puissance correspondant aux 156 m posés. On achète 32 rubans, soit 160 m, et on découpe les longueurs utiles. Les blocs répondent à la puissance des rubans alimentés. Avec le plafond de courant du DT8, 16,5 A sous 24 V correspondent à 396 W par bloc. Un calcul des quotients avec 396 W conduit aux mêmes nombres de blocs que le dimensionnement demandé à 400 W.

### Q4.3

> [!INDICATION]
> Sur le DT10, suivez les fils reliés au nœud « Sortie Stop ». Étudiez d’abord le contact ouvert, puis le contact fermé.

#### Solution

Dans le DT10, la résistance de rappel R1 relie la sortie Stop au +5 V. Le bouton la relie à la masse quand il est fermé.

| État de BP Stop | État du contact | $V_{\mathrm{Stop}}$ | $\mathrm{NL}_{\mathrm{Stop}}$ |
|---|---|---:|---:|
| Relâché | Ouvert | **5 V** | **1** |
| Appuyé | Fermé | **0 V** | **0** |

> [!METHODE]
> La résistance de rappel impose l’état haut lorsque le contact ouvert laisse l’entrée reliée uniquement au +5 V par la résistance. À l’appui, le contact court et direct vers la masse impose l’état bas. La résistance limite alors le courant entre l’alimentation et la masse. La transition à l’appui est un front descendant.

### Q4.4

> [!INDICATION]
> Transformez chaque test du DT11 en losange du DR5. Pour chaque réponse, repérez l’action qui suit ou le prochain test.

> [!INDICATION]
> Suivez la valeur de `X` depuis le démarrage jusqu’à l’appui sur Stop. Reportez le programme d’interruption dans son algorigramme distinct.

#### Solution

**Programme principal.** Après l’extinction initiale des rubans, l’affectation de 0 à `X` et l’autorisation des interruptions, le losange de la boucle infinie conduit au test `X = 0 ?`. La branche « non » de ce test revient à la boucle infinie. La branche « oui » conduit au test Foot, puis les réponses « non » enchaînent les tests ci-dessous.

| Losange | Branche « oui » | Branche « non » |
|---|---|---|
| BP Foot appuyé ? | Allumer le voyant Foot, allumer les rubans Foot fauteuil, affecter 1 à `X` | Tester BP Basket |
| BP Basket appuyé ? | Allumer le voyant Basket, allumer les rubans Basket fauteuil, affecter 1 à `X` | Tester BP Hand |
| BP Hand appuyé ? | Allumer le voyant Hand, allumer les rubans Hand fauteuil, affecter 1 à `X` | Tester BP Tennis |
| BP Tennis appuyé ? | Allumer le voyant Tennis, allumer les rubans Tennis fauteuil, affecter 1 à `X` | Revenir au test `X = 0 ?` |

Chaque branche d’activation revient au test `X = 0 ?` après l’affectation. Ainsi, un seul tracé reste actif jusqu’à l’interruption.

**Programme d’interruption.** À l’appui sur BP Stop, éteindre tous les voyants, éteindre les rubans de toutes les aires, affecter 0 à `X`, puis revenir au programme principal.

> [!METHODE]
> Le test écrit `X = 0 ?` lit l’état courant. Les rectangles d’affectation le changent. Simulez un appui sur Basket alors que le système attend un choix, puis suivez les chemins lors d’un appui sur Foot pendant l’affichage Basket et enfin lors d’un appui sur Stop. Ce parcours vérifie que la boucle attend l’arrêt avant de rechercher un nouveau tracé.

### Q4.5

> [!INDICATION]
> Pour les alimentations, revenez à la formule de puissance du tracé. Pour l’interface, identifiez les commandes qu’un opérateur doit pouvoir retrouver.

#### Solution

On peut **diminuer la puissance par mètre** des rubans à visibilité de marquage suffisante. La puissance totale du tracé diminue, ce qui peut permettre d’utiliser moins de blocs de 400 W. Un **écran tactile** proposant les quatre sports et une commande d’arrêt peut piloter le plancher lumineux.

> [!METHODE]
> Avec la puissance nominale retenue en Q4.2, trois blocs suffisent pour le foot dès que la puissance demandée est inférieure ou égale à 1 200 W. Si l’on tient compte de la limite de 16,5 A, le seuil est de 1 188 W. Une économie trop faible pour atteindre ce seuil réduit la consommation sans diminuer le nombre de blocs. Sur l’écran de commande, le choix du sport et l’arrêt doivent rester identifiables.

## Partie 5 — Comment le réseau informatique contribue-t-il au fonctionnement des différents systèmes pluri technologiques du bâtiment « CIME » ?

Les adresses IPv4 servent à reconnaître les équipements et leurs sous-réseaux. **Rappel de cours** — Une adresse IPv4 contient quatre octets. Le masque fixe le partage entre les bits de réseau et ceux réservés aux hôtes. Une trame contient aussi des adresses MAC, qui concernent la liaison Ethernet.

### Q5.1

> [!INDICATION]
> Repérez les bits de réseau imposés par le masque. Faites varier seulement les bits hôte et veillez à l’unicité des adresses retenues.

#### Solution

Les six équipements reçoivent des adresses distinctes dans le sous-réseau `172.16.3.0/24`, toutes avec le masque `255.255.255.0`. Une affectation possible est la suivante.

| Équipement | Adresse IPv4 |
|---|---|
| Automate de traitement de l’air | `172.16.3.1` |
| Automate de chauffage | `172.16.3.2` |
| Automate du plancher lumineux | `172.16.3.3` |
| Automate d’éclairage | `172.16.3.4` |
| Automate de contrôle d’accès | `172.16.3.5` |
| Console de supervision des automates | `172.16.3.6` |

### Q5.2

> [!INDICATION]
> Comptez les combinaisons des bits hôte, retirez les adresses réservées, puis les adresses des équipements déjà comptés.

#### Solution

Un masque `/24` laisse 8 bits pour la partie hôte et donc $2^8$ adresses. On réserve `172.16.3.0` pour le réseau et `172.16.3.255` pour la diffusion. Après les six attributions précédentes, le nombre d’adresses disponibles est

$$\boxed{N_{\mathrm{libres}}=2^8-2-6}$$

Il reste **248 adresses utilisables**, de `172.16.3.7` à `172.16.3.254` pour le plan proposé.

### Q5.3

> [!INDICATION]
> Lisez une adresse d’équipement de sécurité sur le DT12. Appliquez le masque en modifiant uniquement la partie hôte.

#### Solution

La caméra de l’accueil du sous-réseau sécurité a pour adresse `172.16.2.1/24` d’après le DT12. On met les 8 bits hôte à zéro pour le réseau et à un pour la diffusion. **L’adresse réseau est `172.16.2.0` et l’adresse de diffusion est `172.16.2.255`.**

> [!METHODE]
> L’adresse de réseau a tous ses bits hôte à zéro, et l’adresse de diffusion les a tous à un. Avec un masque fixé sur un nombre entier d’octets, l’opération s’effectue directement sur le ou les octets restants.

### Q5.4

> [!INDICATION]
> Déterminez si la capture contient une requête ou une réponse. Le synoptique du DT13 permet ensuite de repérer les octets de l’émetteur.

> [!INDICATION]
> Comptez bien les positions en hexadécimal dans chaque ligne. Pour la conversion IPv4, traitez les quatre octets indépendamment.

#### Solution

Le type ICMP `08` (offset `0x0022`) indique la requête émise par le portable vers l’imprimante. On lit donc les champs source du DT13.

- **Adresse MAC source** (6 octets, offsets `0x0006` à `0x000B`) — `54:BF:64:87:72:97`.
- **Adresse IPv4 source en hexadécimal** (offsets `0x001A` à `0x001D`) — `AC 10 01 0A`. Les quatre octets valent respectivement $10\times16+12$, 16, 1 et 10 en décimal, d’où **`172.16.1.10`**.

> [!METHODE]
> Pour passer de l’hexadécimal au décimal, multipliez le chiffre de gauche de l’octet par 16 et ajoutez celui de droite. Les lettres A à F codent les valeurs 10 à 15. Dans le DT13, comptez six octets par adresse MAC et quatre par adresse IPv4, même si une adresse se poursuit sur la ligne suivante.

### Q5.5

> [!INDICATION]
> Inscrivez le sous-réseau de chaque équipement en marge du DR6. Examinez chaque couple ligne-colonne à la lumière du rapport d’expertise.

#### Solution

Selon le rapport d’expertise, les équipements partagent le segment Ethernet et aucun équipement n’assure le routage. Deux équipements de cette matrice peuvent alors communiquer en IPv4 s’ils appartiennent au même sous-réseau `/24`.

| DR6 | Ordinateur - Accueil | Console de supervision vidéo | Console de supervision des automates |
|---|:---:|:---:|:---:|
| Imprimante | **OUI** | NON | NON |
| Serveur de stockage vidéo | NON | **OUI** | NON |
| Automate dédié à l’éclairage | NON | NON | **OUI** |

> [!METHODE]
> Un commutateur relie des équipements au niveau Ethernet. Une communication IPv4 entre sous-réseaux demande un équipement qui achemine les paquets entre eux. Pour cette question, les conditions données par le technicien définissent la configuration à utiliser.

## Partie spécifique (8 points)

Cette partie suit l’ordre de la conception du bâtiment, du choix de l’isolant au tracé d’un aménagement accessible.

## Partie A — Quels matériaux choisir pour respecter la Réglementation Environnementale (RE 2020) ?

L’étude de la paroi combine une cible de résistance thermique et une comparaison environnementale des isolants. **Rappel de cours** — L’épaisseur et la conductivité déterminent la résistance d’une couche. Les résistances successives s’ajoutent dans le modèle de la paroi.

### QA.1

> [!INDICATION]
> Relevez les épaisseurs sur la coupe du DTS1, puis convertissez-les en mètres. Regroupez les deux couches de laine de roche sur la ligne prévue du DRS1.

> [!INDICATION]
> Vérifiez ce que le sujet demande de prendre en compte pour les membranes, la lame d’air et le bardage.

#### Solution

La résistance thermique surfacique d’une couche homogène d’épaisseur $e$ en mètres et de conductivité thermique $\lambda$ se calcule par

$$R=\frac{e}{\lambda}$$

Les épaisseurs de laine de roche du DTS1 sont 100 mm et 80 mm. Le DRS1 les regroupe sur une ligne. Les résistances superficielles $R_{\mathrm{se}}$ et $R_{\mathrm{si}}$ sont données.

| Constituant du DRS1 | Épaisseur (m) | $\lambda$ (W·m⁻¹·K⁻¹) | $R$ (m²·K·W⁻¹) |
|---|---:|---:|---:|
| Surface extérieure | — | — | 0,04 |
| Laine de roche (deux couches) | 0,180 | 0,034 | **5,294** |
| OSB | 0,010 | 0,144 | **0,0694** |
| Pin | 0,010 | 0,13 | **0,0769** |
| Surface intérieure | — | — | 0,13 |

Les deux couches de laine de roche valent individuellement environ 2,94 et 2,35 m²·K·W⁻¹. Le DTS1 prescrit de négliger le pare-vapeur, le pare-pluie, la lame d’air ventilée et le bardage pour ce calcul.

> [!METHODE]
> À matériau identique, doubler l’épaisseur double la résistance thermique. À épaisseur identique, une conductivité plus faible donne une résistance plus forte. Les résistances superficielles sont des données d’échange aux deux faces. On les recopie directement dans le tableau.

### QA.2

> [!INDICATION]
> Parcourez la paroi de l’extérieur vers l’intérieur en suivant la coupe du DTS1. Ajoutez les résistances des couches traversées et celles des deux surfaces.

#### Solution

Les couches traversées successivement et les résistances superficielles s’ajoutent.

$$R_{\mathrm{paroi}}=R_{\mathrm{se}}+R_{\mathrm{laine}}+R_{\mathrm{OSB}}+R_{\mathrm{pin}}+R_{\mathrm{si}}$$

$$R_{\mathrm{paroi}}=0{,}04+\frac{0{,}180}{0{,}034}+\frac{0{,}010}{0{,}144}+\frac{0{,}010}{0{,}13}+0{,}13$$

$$\boxed{R_{\mathrm{paroi}}\simeq5{,}61\ \mathrm{m^2\,K\,W^{-1}}}$$

> [!PIEGE]
> L’addition concerne les résistances. Les conductivités du pin, de l’OSB et de l’isolant ont une autre unité et doivent d’abord être converties en résistances avec leur épaisseur. Gardez les résultats intermédiaires avec assez de chiffres avant d’arrondir le total.

### QA.3

> [!INDICATION]
> Vérifiez quelle valeur minimale concerne le mur, puis cherchez dans la formule de résistance les variables sur lesquelles la conception peut agir.

#### Solution

La valeur obtenue est inférieure au minimum simulé de 6,66 m²·K·W⁻¹. **Il manque environ 1,05 m²·K·W⁻¹.** On peut augmenter l’épaisseur de laine de roche, ajouter une couche isolante ou choisir un isolant de conductivité thermique plus faible à épaisseur égale.

### QA.4

> [!INDICATION]
> Calculez l’écart à combler avec la valeur de départ que cette question fixe. Transformez ce besoin de résistance en une épaisseur de laine.

> [!INDICATION]
> Demandez-vous si le résultat de la multiplication par la conductivité représente l’épaisseur totale ou celle à ajouter.

#### Solution

On reprend la valeur de départ de 5,62 m²·K·W⁻¹ fixée pour la suite et l’épaisseur initiale totale de laine de roche $e_0=180\,\mathrm{mm}$. La différence de résistance doit être compensée par une épaisseur supplémentaire de laine de roche.

$$\Delta R=R_{\min}-R_{\mathrm{paroi,0}}$$

$$\Delta R=1{,}04\ \mathrm{m^2\,K\,W^{-1}}$$

$$\Delta e=\lambda_{\mathrm{laine}}\Delta R$$

$$\Delta e=35{,}36\ \mathrm{mm}$$

$$e_{\min}=e_0+\Delta e$$

$$\boxed{e_{\min}=215{,}36\ \mathrm{mm}}$$

**Il faut donc au moins 216 mm** d’isolant si l’épaisseur totale est choisie au millimètre entier. Deux couches de 110 mm satisfont également le critère.

On peut vérifier la solution à deux couches de 110 mm en remplaçant l’isolant de 180 mm par 220 mm. La paroi gagne alors la résistance des 40 mm ajoutés.

$$R_{\mathrm{paroi,220}}=5{,}62+\frac{0{,}040}{0{,}034}$$

$$R_{\mathrm{paroi,220}}\simeq6{,}80\ \mathrm{m^2\,K\,W^{-1}}$$

> [!PIEGE]
> Lorsque l’énoncé fournit une valeur pour poursuivre, utilisez-la dans cette question même si votre calcul précédent donne quelques centièmes d’écart. Ici, la paroi de référence contient déjà l’isolant initial. L’arrondi au millimètre se fait ensuite vers le haut pour conserver une résistance suffisante.

### QA.5

> [!INDICATION]
> Localisez l’indicateur dans le DTS2 et relevez ses deux contributions ainsi que le périmètre sur lequel l’impact est évalué.

#### Solution

L’indicateur **$I_{\mathrm{c\,construction}}$** mesure l’impact sur le changement climatique des contributions **composants** et **chantier**. Il intègre par analyse du cycle de vie les émissions de gaz à effet de serre associées aux produits de construction, aux équipements et à leur mise en œuvre. Il s’exprime en kg éq. CO₂ par mètre carré de surface de référence.

> [!METHODE]
> Les indicateurs carbone du tableau partagent une unité, ce qui impose de lire leur définition. L’indicateur énergie décrit les émissions associées aux consommations lors du fonctionnement. L’indicateur construction couvre les composants et le chantier.

### QA.6

> [!INDICATION]
> Traduisez l’exigence thermique de la paroi en une résistance minimale de l’isolant. Consultez le DTS3 pour repérer les bilans carbone intéressants.

> [!INDICATION]
> Pour un candidat, calculez l’épaisseur qui donne la résistance visée. Confrontez-la au plafond de 250 mm.

#### Solution

Le DTS3 donne **43 kg éq. CO₂ par unité fonctionnelle** pour la laine de roche. La laine de bois présente un bilan de **−4 kg éq. CO₂ par unité fonctionnelle**. Sa conductivité est de 0,038 W·m⁻¹·K⁻¹. Avec 250 mm de laine de bois, limite fixée par le sujet, la résistance de l’isolant est

$$R_{\mathrm{laine\ de\ bois}}=\frac{0{,}250}{0{,}038}$$

$$R_{\mathrm{laine\ de\ bois}}\simeq6{,}58\ \mathrm{m^2\,K\,W^{-1}}$$

Elle dépasse les 6,33 m²·K·W⁻¹ requis pour l’isolant en conservant le reste de la paroi de la QA.4. Elle dépasse aussi les 6,47 m²·K·W⁻¹ de 220 mm de laine de roche. **La laine de bois convient donc sur les critères thermique et carbone étudiés ici.**

En gardant les autres couches, la résistance minimale de la couche isolante se calcule par

$$R_{\mathrm{isolant,min}}=6{,}66-\left(5{,}62-\frac{0{,}180}{0{,}034}\right)$$

$$R_{\mathrm{isolant,min}}\simeq6{,}334\ \mathrm{m^2\,K\,W^{-1}}$$

Pour la laine de bois, cette résistance correspond à une épaisseur d’environ 241 mm. L’exemple de 250 mm garde aussi une marge sur la résistance donnée par les deux couches de 110 mm de laine de roche du cas de la partie B.

> [!METHODE]
> Le plafond porte sur l’épaisseur totale d’isolant. Pour comparer le carbone, les valeurs du DTS3 sont exprimées par unité fonctionnelle. L’impact global du bâtiment nécessiterait notamment la quantité réellement mise en œuvre et les autres composants.

### QA.7

> [!INDICATION]
> Reliez le résultat thermique à l’efficacité énergétique de la paroi et le résultat carbone à l’une des contributions du DTS2.

#### Solution

Avec cette épaisseur de laine de bois, **la paroi atteint environ 6,90 m²·K·W⁻¹**, au-dessus des 6,66 m²·K·W⁻¹ visés. Ce niveau d’isolation limite les déperditions du mur. Le bilan carbone de l’isolant améliore la contribution des composants à l’$I_{\mathrm{c\,construction}}$ au regard du DTS3. Ces deux résultats contribuent à la validation, qui se vérifie à l’échelle du bâtiment et sur l’ensemble des indicateurs.

## Partie B — Comment limiter la condensation dans une paroi ?

Le diagramme de l’air humide donne une température, puis le profil thermique permet de retrouver une position dans le mur. **Rappel de cours** — Le point de rosée correspond à la saturation de l’air lors d’un refroidissement à teneur en vapeur constante. La vapeur peut se condenser si elle arrive dans une zone assez froide.

### QB.1

> [!INDICATION]
> Donnez au moins un effet sur les occupants et un effet sur les matériaux. Pensez aux conséquences de l’humidité qui se maintient dans le temps.

#### Solution

Chez les occupants, une humidité excessive dégrade le confort et favorise la prolifération de moisissures pouvant provoquer des irritations ou aggraver des troubles respiratoires. Dans l’ouvrage, la condensation peut altérer les revêtements, favoriser la corrosion, dégrader le bois et réduire la performance d’un isolant humidifié.

### QB.2

> [!INDICATION]
> Placez l’état initial à l’intersection de l’abscisse de température et de la courbe d’humidité relative donnée.

> [!INDICATION]
> Pendant le refroidissement qui précède la rosée, la quantité de vapeur d’eau reste constante. Repérez sur le diagramme la direction à suivre jusqu’à la saturation.

#### Solution

Sur le DRS2, monter verticalement depuis 18 °C jusqu’à la courbe d’humidité relative 50 %. Depuis l’intersection, aller horizontalement vers la courbe de saturation à 100 %, à teneur en vapeur d’eau constante. Redescendre à la verticale sur l’axe des températures.

**La température de rosée lue est d’environ 7 à 8 °C.**

Pour préparer le tracé, on peut nommer $A$ le point intérieur et $B$ son projeté horizontal sur la saturation. Le segment $AB$ part vers la gauche, car la température diminue. La verticale issue de $B$ coupe l’axe des températures entre les graduations de 5 et 10 °C, vers **7,5 °C**.

> [!METHODE]
> L’humidité relative indique la proximité de la saturation à la température de l’air. Lorsqu’on refroidit un air de teneur en eau donnée, son humidité relative augmente. Le point de rosée est atteint quand l’humidité relative atteint 100 %.

### QB.3

> [!INDICATION]
> Utilisez la température de rosée comme ordonnée du DRS3. Suivez l’intersection avec le profil jusqu’à la coupe et identifiez la couche grâce à son numéro.

#### Solution

Sur le DRS3, tracer l’horizontale à environ 7 à 8 °C et la projeter sur l’axe des épaisseurs à partir de son intersection avec le profil thermique. Elle rencontre **la couche extérieure de laine de roche (couche 5), près de l’OSB**. Cette position correspond au franchissement de la température de rosée de l’air intérieur dans le modèle graphique du sujet.

> [!PIEGE]
> Sur le DRS3, l’extérieur est à gauche et l’intérieur est à droite. Repérez la plaque OSB, qui sépare les deux couches de laine de roche. Le tracé indique où la température atteint un seuil. Pour prévoir une condensation réelle, il faut aussi considérer l’humidité locale, qui varie au travers des couches.

### QB.4

> [!INDICATION]
> D’où provient la vapeur d’eau ? Cherchez dans le DTS1 quel composant peut freiner son transfert vers l’isolant.

#### Solution

Si de la vapeur atteint une zone assez froide de l’isolant, elle peut s’y condenser. L’isolant humide perd de son efficacité et l’eau peut dégrader les matériaux voisins. **On pose un pare-vapeur continu du côté chaud, entre la finition intérieure en pin et la première couche d’isolant**, comme au DTS1. Les recouvrements, les jonctions et les traversées doivent être étanches pour limiter le transfert de vapeur.

> [!METHODE]
> Le pare-vapeur placé côté intérieur freine la diffusion depuis la salle. Une membrane mince peut être négligeable dans la somme des résistances thermiques et déterminante pour le transfert de vapeur. Sa continuité compte en particulier en périphérie et au droit des pénétrations.

### QB.5

> [!INDICATION]
> Commencez par retenir les isolants capables de satisfaire la cible thermique sous le plafond d’épaisseur.

> [!INDICATION]
> Classez ensuite les candidats selon leur résistance à la diffusion. Pour départager le meilleur groupe, comparez les bilans carbone du tableau.

#### Solution

Le paramètre du DTS3 est le **facteur de résistance à la diffusion de vapeur d’eau $\mu$**. Plus il est élevé, plus le matériau freine la diffusion, à épaisseur égale.

1. **Résistance thermique** — À 250 mm, les six matériaux peuvent atteindre la résistance minimale de l’isolant calculée en QA.6. Même les laines de bois et de chanvre, qui ont la conductivité la plus élevée du tableau, atteignent 6,58 m²·K·W⁻¹. Avec le seuil non arrondi de la QA.6, l’épaisseur minimale de polyuréthane vaut $0{,}021\times(0{,}21536/0{,}034)\ \mathrm{m}$, soit environ 133,016 mm. Au millimètre entier supérieur, il faut donc **134 mm de polyuréthane** ou **184 mm de polystyrène expansé**.
2. **Diffusion de vapeur** — Le polyuréthane et le polystyrène expansé sont les deux isolants du tableau à $\mu>200$. Les autres ont un $\mu$ de 1 ou 2.
3. **Bilan carbone** — Entre ces deux options, le polyuréthane présente le bilan le plus faible, soit 16 kg éq. CO₂ par unité fonctionnelle contre 22.

**Le polyuréthane répond le mieux à cet ordre de critères.**

Le tableau montre ce que donne le premier filtre pour chaque matériau, en gardant le reste du mur étudié et en arrondissant l’épaisseur minimale au millimètre supérieur.

$$e_{\mathrm{isolant,min}}=\lambda R_{\mathrm{isolant,min}}$$

| Matériau | Épaisseur minimale entière (mm) | Facteur $\mu$ | Bilan (kg éq. CO₂/UF) |
|---|---:|---:|---:|
| Polystyrène expansé | 184 | > 200 | 22 |
| Polyuréthane | 134 | > 200 | 16 |
| Laine de roche | 216 | 1 | 43 |
| Laine de verre | 203 | 1 | 12 |
| Laine de bois | 241 | 2 | −4 |
| Laine de chanvre | 241 | 1 | −1 |

> [!METHODE]
> Le tableau donne une borne pour les deux valeurs élevées de $\mu$. Le carbone peut départager ces deux matériaux au niveau de précision du DTS3. La partie A priorisait le carbone une fois l’isolation assurée. L’ordre de la partie B donne la priorité à la résistance à la diffusion après la vérification thermique.

## Partie C — La règlementation pour l’accessibilité des personnes à mobilité réduite (PMR) est-elle respectée ?

L’étude s’appuie sur les cotes de l’aménagement et sur les exigences reprises au DTS4. **Rappel de cours** — Une échelle est un rapport de longueurs exprimées dans la même unité. Pour vérifier un aménagement, on contrôle les dimensions utiles et le cheminement entre les équipements.

### QC.1

> [!INDICATION]
> Repérez les cotes d’entrée et des douches sur le DRS4. Vérifiez chaque exigence correspondante au sol à l’aide du DTS4.

#### Solution

Le DTS4 donne les dimensions de passage et de demi-tour pour le cabinet d’aisance. On les utilise ici comme repères pour l’accès au vestiaire et la circulation en fauteuil.

- Le DRS4 indique un passage d’entrée de **84,5 cm**, inférieur aux **90 cm** de passage pour fauteuil retenus par le DTS4.
- Les douches en place mesurent **1,00 m × 1,00 m** en plan. Le DTS4 impose **1,20 m × 0,90 m** au minimum au sol. Il manque donc un côté d’au moins 1,20 m.

> [!METHODE]
> Pour une douche de dimensions minimales données, les deux côtés doivent pouvoir être placés dans le rectangle disponible. La surface seule ne suffit pas à le vérifier. Pour une porte, comparez la largeur de passage disponible une fois la porte ouverte.

### QC.2

> [!INDICATION]
> Mesurez une grande cote sur le DRS4 à sa taille d’origine et exprimez la mesure et la cote réelle dans la même unité.

> [!INDICATION]
> Pour les douches, utilisez la profondeur de la bande au plan. Orientez les côtés du rectangle réglementaire avant de diviser la longueur disponible.

#### Solution

Sur la page du plan en taille d’origine, la cote réelle de 600 cm mesure environ 19,8 cm. L’échelle est le rapport de la longueur sur le plan à la longueur réelle, dans la même unité.

$$\frac{L_{\mathrm{plan}}}{L_{\text{réel}}}\simeq\frac{19{,}8}{600}$$

**L’échelle est voisine de 1:30.**

On conserve la bande de douches de 1,00 m de profondeur et le dégagement de 1,50 m de large à côté. Le côté de 1,20 m se place donc dans la longueur de 3 m. Deux douches demandent au moins 2,40 m, trois demanderaient 3,60 m. **Deux douches sont réalisables dans la bande existante.**

Si l’on impose seulement la longueur de 3 m, trois douches de 0,90 m de façade et de 1,20 m de profondeur occupent 2,70 m hors cloisons. Le dégagement en face des douches se réduit alors à 1,30 m sur les 2,50 m de largeur du vestiaire. On retient deux douches pour pouvoir y inscrire le cercle de demi-tour de 1,50 m.

> [!METHODE]
> Une grande cote réduit l’effet d’une erreur de lecture à la règle. La cote de largeur de 250 cm, qui mesure environ 8,2 cm sur la page d’origine, confirme la même échelle à l’arrondi près. Sur une reproduction agrandie ou réduite, il faut recalculer l’échelle à partir d’une cote réelle.

### QC.3

> [!INDICATION]
> Conservez le rectangle réservé aux douches et dessinez-y les deux volumes utiles. Tracez ensuite le parcours depuis la porte, en incluant un espace de demi-tour sans obstacle.

> [!INDICATION]
> Vérifiez que l’ouverture des portes et la disposition des bancs laissent le parcours libre.

#### Solution

Sur le DRS4, **remplacer les trois douches par deux douches de 1,20 m × 1,00 m utiles**, le côté de 1,20 m disposé parallèlement à la cote de 3,00 m. Prévoir une hauteur libre d’au moins 1,80 m. Les 0,60 m restants sur la longueur permettent d’implanter les cloisons et de garder du dégagement.

Élargir à **1,00 m de passage utile** la porte d’entrée en conservant son ouverture vers l’extérieur. Fermer les douches par des rideaux pour éviter tout débattement dans le passage. Adosser les deux bancs aux murs opposés dans la zone des casiers, en retirant les casiers nécessaires pour libérer l’allée centrale. Placer un **cercle de manœuvre de 1,50 m de diamètre** dans le dégagement libre en face des douches. Au 1:30, chaque douche mesure environ 4,0 cm × 3,3 cm sur le dessin, et le cercle de manœuvre a un diamètre de 5,0 cm.

Croquis de la zone des douches du DRS4, vu de dessus.

```text
                              Vers les casiers
                                    ↑
┌─────────────────────┐                       │
│ Reste de la bande   │ Dégagement libre      │
│ cloisons comprises  │ largeur 1,50 m        │
├─────────────────────┤                       │
│ Douche 2              accès douche 2        │
│ 1,20 m × 1,00 m     │ cercle Ø 1,50 m       │
├─────────────────────┤                       │
│ Douche 1              accès douche 1          ← entrée
│ 1,20 m × 1,00 m     │                       │   passage 1,00 m
└─────────────────────┴───────────────────────┘
```

Les cotes ci-dessous permettent de reporter le croquis à l’échelle du DRS4.

| Élément à reporter sur le DRS4 | Cote réelle proposée | Cote au 1:30 |
|---|---:|---:|
| Passage de la porte d’entrée | 100 cm | 3,3 cm |
| Longueur libre de chaque douche | 120 cm | 4,0 cm |
| Profondeur libre de chaque douche | 100 cm | 3,3 cm |
| Diamètre du cercle de manœuvre | 150 cm | 5,0 cm |

> [!METHODE]
> Sur un plan d’aménagement, les cotes d’usage sont à placer entre les faces utiles. Les cloisons et le mobilier occupent une partie de l’espace disponible. La hauteur minimale de la douche se note au plan, car elle se vérifie sur une coupe ou par une cote verticale.

## Bilan

- **Énergie et usage** — Définir le service rendu avant de comparer les modes de transport. Les questions Q1.3 à Q1.6 font travailler l’arrondi à l’entier supérieur, le rendement et le choix du périmètre d’un bilan.
- **Dimensionnement** — Relier une grandeur à une exigence. En Q2.3 et Q2.4, l’effort au pied permet la vérification d’une section. En Q3.3 et Q4.2, un débit est rapporté à sa branche et une puissance à la longueur réellement installée.
- **Information** — Relire un circuit dans chacun des états du contact, puis simuler un changement d’état dans les boucles du programme. Pour l’IPv4, vérifier l’appartenance à un sous-réseau et la présence éventuelle d’un routeur. Pour lire une trame, commencer par reconnaître qui l’émet.
- **Enveloppe du bâtiment** — Revoir la somme des résistances thermiques et le passage d’une résistance cible à une épaisseur. Les tracés QB.2 et QB.3 enchaînent la lecture d’un état d’air et celle d’un profil de température.
- **Accessibilité** — Utiliser des cotes utiles, calculer une échelle avec une cote de référence et tracer le dégagement avec les ouvertures et le mobilier. La démarche de QC.1 à QC.3 s’applique à d’autres plans d’aménagement.
