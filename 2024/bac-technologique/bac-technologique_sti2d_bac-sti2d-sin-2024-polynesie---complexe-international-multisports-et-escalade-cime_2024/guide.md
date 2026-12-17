# Bac technologique STI2D — Bac STI2D SIN 2024 Polynésie - Complexe International Multisports et Escalade CIME 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c084f23f82cf25fd5525a04efdf671ce4256af3c#diff-5c2222568f165b1257031cc4b20c6d12d80d8d88d44879d85a76c7e1b3b49138) |

## Présentation du sujet

Le Complexe International Multisports et Escalade (CIME), dans l’Aube, combine une structure d’escalade de niveau international et une aire multisports adaptée au handisport. L’épreuve d’ingénierie, innovation et développement durable demande de valider des choix concrets à partir de données techniques. Elle dure quatre heures. Les deux parties sont obligatoires, indépendantes et traitées sur des copies séparées. Les documents-réponses sont à rendre.

- **Partie commune, 12 points, durée indicative de 2 h 30.** Les questions 1.1 à 5.5 vont du bilan énergétique d’un trajet à la mise en réseau des équipements. La plupart des résultats tiennent dans une formule suivie d’une comparaison avec un seuil. Les questions sur le poteau, la ventilation et le plancher lumineux alimentent chacune un tableau de synthèse.
- **Partie spécifique SIN, 8 points, durée indicative de 1 h 30.** La partie A suit la mesure de température depuis le capteur jusqu’à l’organe de réglage de la CTA. La partie B suit un message de maintenance depuis le microcontrôleur jusqu’au terminal GSM. Les points qui demandent le plus de soin sont le codage du CAN, l’ordre des bits dans une trame et le tracé après le XOR.

Pour avancer dans le temps imparti, compléter en priorité les tableaux dont les données se lisent directement dans les DT, puis revenir aux tracés. Aux questions de lecture, repérer d’abord le port, le champ ou la courbe demandé. Aux questions de dimensionnement, noter l’unité et le critère de validation avant de calculer. Les repères graphiques proviennent du PDF local du sujet. Les valeurs et les niveaux donnés ci-dessous permettent de compléter les documents-réponses.

## Partie 1 — Comment le projet du complexe sportif « CIME » s’inscrit-il dans une démarche de développement durable ?

Les deux modes transportent les mêmes 91 personnes sur le même trajet. Le **rendement énergétique** est le quotient de l’énergie utile par l’énergie fournie. Pour remonter en amont d’une transformation, on divise donc l’énergie reçue à la sortie par le rendement.

### Q1.1

> [!INDICATION]
> Relier un choix de construction ou d’exploitation à chacun des trois effets recherchés. Utiliser la mise en situation pour le chantier et le DT1 pour les usages.

#### Solution

- **Environnemental** — Le recours à des circuits courts pour approvisionner le chantier limite les émissions liées au transport des matériaux.
- **Sociétal** — L’aire multisports et les installations accessibles permettent aux personnes en situation de handicap de pratiquer et de suivre des activités sportives.
- **Économique** — Les stages et les compétitions attirent des équipes et des visiteurs qui font travailler l’hébergement et la restauration du territoire.

> [!METHODE]
> Relier chaque action à son effet. Pour le pilier sociétal, préciser le public qui bénéficie de l’aménagement et le besoin auquel il répond.

### Q1.2

> [!INDICATION]
> Repérer la distance de référence du tableau. Quel coefficient permet de passer de cette distance à celle de l’aller Troyes–Le Bourget ?

#### Solution

La consommation pour un véhicule s’obtient en multipliant sa consommation aux 100 km par le rapport entre la distance parcourue et 100 km. Pour les 186 km de l’aller, on trouve

$$C_{\mathrm{car}}=\frac{186}{100}\times 30{,}5\ \mathrm{L}$$

$$\boxed{C_{\mathrm{car}}=56{,}73\ \mathrm{L}}$$

$$C_{\mathrm{van}}=\frac{186}{100}\times 20{,}8\ \mathrm{kWh}$$

$$\boxed{C_{\mathrm{van}}=38{,}688\ \mathrm{kWh}}$$

> [!PIEGE]
> Conserver l’unité du tableau pour chaque véhicule. On peut déjà calculer le prix du carburant à partir des litres. La conversion des litres de gazole en kilowattheures sera utile pour le bilan d’énergie primaire.

### Q1.3

> [!INDICATION]
> Tester la capacité offerte par l’entier immédiatement inférieur au quotient. Pour le prix, partir de la consommation par véhicule obtenue en Q1.2.

#### Solution

Avec $N=\lceil n_{\mathrm{personnes}}/n_{\mathrm{places}}\rceil$, il faut **2 cars** ($\lceil91/61\rceil$) ou **13 vans** ($\lceil91/7\rceil$). Le coût en énergie est le produit du nombre de véhicules, de la consommation par véhicule et du prix unitaire.

$$K_{\mathrm{cars}}=2\times 56{,}73\times 1{,}90\ \text{euros}$$

$$\boxed{K_{\mathrm{cars}}\simeq 215{,}57\ \text{euros}}$$

$$K_{\mathrm{vans}}=13\times 38{,}688\times 0{,}2062\ \text{euros}$$

$$\boxed{K_{\mathrm{vans}}\simeq 103{,}71\ \text{euros}}$$

Un car laisse 30 personnes sans place et douze vans offrent 84 places. Les nombres de véhicules retenus se vérifient donc directement par la capacité totale. Pour les vans, le calcul du coût emploie 38,688 kWh par véhicule. Garder cette valeur jusqu’à l’arrondi final au centime.

### Q1.4

> [!INDICATION]
> Établir un bilan par kilomètre pour un véhicule. Commencer par trouver son énergie finale en kilowattheures.

> [!INDICATION]
> Pour remonter à l’énergie qu’il a fallu fournir en raffinerie, identifier le membre du quotient qui représente l’entrée. Pour la valeur moyenne par voyageur, prendre ensuite la flotte correspondant à la délégation.

#### Solution

Le car consomme $30{,}5/100$ L par kilomètre. Le gazole délivre $9{,}82\ \mathrm{kWh}$ par litre, et le rendement de la raffinerie vaut $0{,}94$. Il faut donc diviser l’énergie délivrée par ce rendement.

$$e_{\mathrm{car}}=\frac{(30{,}5/100)\times 9{,}82}{0{,}94}\ \mathrm{kWh_{ep}\cdot km^{-1}}$$

$$\boxed{e_{\mathrm{car}}\simeq 3{,}186\ \mathrm{kWh_{ep}\cdot km^{-1}}}$$

Pour la délégation, on divise l’énergie primaire par kilomètre de la flotte par 91 voyageurs.

| Mode | Calcul par passager transporté | Consommation par passager et par kilomètre |
|---|---:|---:|
| Cars | $2e_{\mathrm{car}}/91$ | **$0{,}0700\ \mathrm{kWh_{ep}\cdot km^{-1}}$** |
| Vans | $13\times 0{,}71/91$ | **$0{,}1014\ \mathrm{kWh_{ep}\cdot km^{-1}}$** |

À pleine capacité, le chiffre du car serait de $e_{\mathrm{car}}/61$, soit $0{,}0522\ \mathrm{kWh_{ep}}$ par place et par kilomètre. Les vans roulent pleins dans le scénario étudié.

L’énergie finale par kilomètre d’un car vaut $2{,}9951\ \mathrm{kWh\cdot km^{-1}}$. L’énergie primaire obtenue en divisant par 0,94 dépasse ce chiffre, ce qui traduit les pertes de transformation.

> [!PIEGE]
> Les deux cars offrent 122 places pour 91 personnes. Diviser par 61 donne la consommation par place à plein chargement. Pour comparer l’aller réellement étudié, utiliser le nombre de personnes transportées.

### Q1.5

> [!INDICATION]
> Faire apparaître dans le calcul le nombre de kilomètres parcourus par chaque véhicule et le nombre de véhicules en circulation. Vérifier l’unité qui reste au produit.

#### Solution

L’énergie primaire de la flotte vaut $E_{\mathrm{ep}}=Nde$, avec $e$ la consommation par véhicule et par kilomètre.

$$E_{\mathrm{cars}}=2\times 186\times\frac{(30{,}5/100)\times 9{,}82}{0{,}94}\ \mathrm{kWh_{ep}}$$

$$\boxed{E_{\mathrm{cars}}\simeq 1\,185{,}3\ \mathrm{kWh_{ep}}}$$

$$E_{\mathrm{vans}}=13\times 186\times 0{,}71\ \mathrm{kWh_{ep}}$$

$$\boxed{E_{\mathrm{vans}}=1\,716{,}78\ \mathrm{kWh_{ep}}}$$

> [!METHODE]
> Pour contrôler le total, multiplier aussi l’énergie moyenne par passager-kilomètre par les 91 passagers et les 186 km. Utiliser la valeur intermédiaire avant arrondi.

### Q1.6

> [!INDICATION]
> Dresser une ligne par critère. Pour les émissions de GES, repérer la phase du cycle de vie à laquelle correspondent les chiffres fournis.

#### Solution

Les deux cars émettent $2\times186\times1\,409$ g éq. CO₂, soit **524,1 kg éq. CO₂** sur le trajet. Le tableau attribue aux vans **0 kg éq. CO₂ en phase d’utilisation**. Les vans coûtent **103,71 €** en énergie pour l’aller, contre **215,57 €** pour les cars. Les cars consomment moins d’énergie primaire (**1 185,3 kWhₑₚ** contre **1 716,8 kWhₑₚ**).

**Les vans sont le choix le moins coûteux et le moins émetteur en circulation.** Si le critère environnemental retenu est la seule consommation d’énergie primaire, les cars sont préférables. Le bilan global dépend aussi de la production d’électricité, de la fabrication des véhicules et de leur taux de remplissage. Réduire les trajets à vide, organiser des départs groupés ou utiliser le train sur le tronçon principal peut réduire l’impact du déplacement.

> [!METHODE]
> Dans une étude multicritère, indiquer pour chaque choix le périmètre des données utilisées. Le zéro du tableau porte sur la circulation des vans. La consommation électrique et les transformations en amont sont comptées dans l’énergie primaire et nécessiteraient d’autres données pour chiffrer leurs émissions.

## Partie 2 — Comment choisir, dans une démarche d’éco-conception, les matériaux afin de réduire l’impact environnemental de la construction du bâtiment « CIME » ?

Les trois poteaux ont la même longueur et des sections différentes. La **masse volumique** relie la masse au volume, le poids vaut $mg$ et la contrainte moyenne sur une section vaut l’effort divisé par l’aire. Avec des newtons et des millimètres carrés, le quotient est directement en mégapascals.

### Q2.1

> [!INDICATION]
> Comparer la longueur imposée avec la valeur limite de chaque solution dans le DT2. Une valeur maximale de fabrication est un critère de faisabilité.

#### Solution

Le DT2 donne une longueur maximale de **7 m en pin massif** et de **45 m en pin lamellé collé**. **Un poteau de 12 m peut être réalisé en lamellé collé.** L’assemblage des lamelles dans le sens des fibres permet d’atteindre la longueur requise.

### Q2.2

> [!INDICATION]
> Dans le produit section par longueur, commencer par convertir la section dans l’unité cohérente avec la longueur et la masse volumique.

#### Solution

Pour $L=12\ \mathrm{m}$, le volume est $V=SL$ avec $S$ en $\mathrm{m^2}$. La masse vaut $m=\rho V$. On utilise $1\ \mathrm{mm^2}=10^{-6}\ \mathrm{m^2}$.

| Poteau (DR1) | Section convertie (m²) | Masse volumique (kg·m⁻³) | Volume (m³) | Masse (kg) |
|---|---:|---:|---:|---:|
| Bois lamellé collé | 0,120 | 430 | **1,44** | **619,2** |
| Acier de construction | 0,008 | 7 850 | **0,096** | **753,6** |
| Béton armé ultra haute performance | 0,160 | 2 500 | **1,92** | **4 800** |

> [!PIEGE]
> La conversion porte sur une aire. Il faut mettre au carré le rapport de conversion des longueurs. Pour le poteau en bois, $120\,000\ \mathrm{mm^2}$ correspondent à $0{,}120\ \mathrm{m^2}$.

### Q2.3

> [!INDICATION]
> Isoler la section du poteau la plus chargée. Dresser le bilan des efforts verticaux qu’elle reprend.

> [!INDICATION]
> Calculer le poids du poteau en newtons à partir de la masse trouvée en Q2.2. Choisir l’unité de section qui donnera la contrainte directement en MPa.

#### Solution

La section au pied reprend l’effort extérieur $F=19\,600\ \mathrm{N}$ (figure 3) et le poids propre du poteau. Avec $g=9{,}81\ \mathrm{m\cdot s^{-2}}$ et $S$ en $\mathrm{mm^2}$, la contrainte de compression en valeur absolue s’écrit

$$\sigma=\frac{F+mg}{S}$$

| Poteau (DR1) | Poids propre (N) | Effort total au pied (N) | Contrainte (MPa) |
|---|---:|---:|---:|
| Bois lamellé collé | 6 074 | 25 674 | **0,214** |
| Acier de construction | 7 393 | 26 993 | **3,374** |
| Béton armé ultra haute performance | 47 088 | 66 688 | **0,417** |

Le béton donne l’effort au pied le plus grand. L’acier présente la plus forte contrainte, car sa section est beaucoup plus petite. Chaque ligne du DR1 doit donc utiliser la section du poteau concerné.

### Q2.4

> [!INDICATION]
> Appliquer le coefficient de sécurité à la limite du matériau. Comparer ensuite la contrainte calculée à la limite corrigée pour chacun des trois poteaux.

#### Solution

Pour chaque matériau, la contrainte admissible est la limite élastique $R_e$ divisée par le coefficient de sécurité $s$.

$$\sigma_{\mathrm{adm}}=\frac{R_e}{s}$$

| Poteau | Contrainte calculée (MPa) | Contrainte admissible avec $s=2$ (MPa) | Vérification |
|---|---:|---:|:---:|
| Bois lamellé collé | 0,214 | 16 | Conforme |
| Acier de construction | 3,374 | 147,5 | Conforme |
| Béton armé ultra haute performance | 0,417 | 30 | Conforme |

**Les trois poteaux satisfont le critère de résistance en compression** du modèle. La masse, le bilan carbone, le coût et la mise en œuvre peuvent donc aussi guider le choix.

> [!METHODE]
> Le test $\sigma\leq R_e/s$ revient à vérifier $s\sigma\leq R_e$. Choisir l’une des deux écritures pour la même vérification. Pour l’acier, la limite admissible de 147,5 MPa laisse une marge importante avec la contrainte de service de 3,374 MPa.

### Q2.5

> [!INDICATION]
> Fixer le sens de classement de chaque critère avant d’attribuer les points. Le coefficient de sécurité est commun aux trois matériaux.

#### Solution

Dans le DR2, la plus petite masse et le plus faible bilan carbone sont les mieux classés. Le critère mécanique est classé ici par contrainte admissible décroissante, à coefficient de sécurité identique. Les valeurs du DR1 donnent le même ordre de classement carbone, que l’on compare une tonne de chaque matériau ou les trois poteaux de masses différentes.

| Matériau (DR2) | Masse | Performances mécaniques | Bilan carbone | Total |
|---|---:|---:|---:|---:|
| Bois lamellé collé | 3 | 1 | 3 | **7** |
| Acier de construction | 2 | 3 | 1 | **6** |
| Béton armé ultra haute performance | 1 | 2 | 2 | **5** |

Si l’on ramène le bilan carbone du DR1 aux poteaux étudiés, on multiplie les valeurs par leurs masses exprimées en tonnes. On obtient environ −29,2 kg éq. CO₂ pour le bois, 763 kg pour le béton armé et 1 666 kg pour l’acier. Cela confirme l’ordre utilisé pour la colonne carbone.

> [!METHODE]
> Préciser l’indicateur mécanique retenu. La contrainte admissible caractérise le matériau. Un classement par réserve relative de chaque poteau dépendrait aussi de sa section et de son chargement.

### Q2.6

> [!INDICATION]
> Vérifier la faisabilité mécanique du gagnant du tableau, puis citer ses deux principaux avantages chiffrés.

#### Solution

**Le bois lamellé collé offre le meilleur compromis avec 7 points.** Le poteau pèse 619,2 kg, le moins des trois, et son bilan donné par le DR1 est de −47,2 kg éq. CO₂ par tonne. Sa contrainte de compression de $0{,}214\ \mathrm{MPa}$ reste très inférieure à la limite admissible de $16\ \mathrm{MPa}$. La résistance est donc suffisante dans le modèle de compression simple.

> [!METHODE]
> Le classement attribue au bois un point pour sa contrainte admissible. Pour établir la conformité du poteau, vérifier séparément le test de Q2.4.

## Partie 3 — Comment assurer efficacement le renouvellement d’air dans le bâtiment « CIME » ?

Le **débit volumique** est un volume par unité de temps. Pour une section donnée, la vitesse moyenne est le débit divisé par la section. Ces deux grandeurs permettent de vérifier le renouvellement d’air et le risque de nuisance sonore.

### Q3.1

> [!INDICATION]
> Déterminer le nombre de personnes de chaque catégorie avant d’utiliser le débit correspondant dans le DT3.

> [!INDICATION]
> Pour les sports collectifs, expliciter l’interprétation des effectifs du DT3. Comparer ensuite les totaux pour retenir le cas qui dimensionne l’installation.

#### Solution

Dans le DR3, le volume d’air renouvelé par heure est un débit. Le DT3 prescrit $25\ \mathrm{m^3\cdot h^{-1}}$ par sportif et $18\ \mathrm{m^3\cdot h^{-1}}$ par spectateur. Pour les sports collectifs, les effectifs de joueurs et remplaçants sont comptés pour les deux équipes. Pour le tennis, le DR3 retient le cas de quatre joueurs.

$$Q_{\mathrm{air}}=25n_{\mathrm{sportifs}}+18n_{\mathrm{spectateurs}}$$

| Sport (DR3) | Joueurs et remplaçants | Débit pour sportifs (m³/h) | Spectateurs | Débit pour spectateurs (m³/h) | Total (m³/h) |
|---|---:|---:|---:|---:|---:|
| Tennis, à quatre | 4 | 100 | 500 | 9 000 | **9 100** |
| Basket | $2(5+12)$ soit 34 | 850 | 500 | 9 000 | **9 850** |
| Handball | $2(7+7)$ soit 28 | 700 | 500 | 9 000 | **9 700** |
| Escalade | 4 | 100 | 3 000 | 54 000 | **54 100** |

**Le débit minimal retenu est de 54 100 m³/h**, imposé par l’escalade en configuration internationale. Si les effectifs du DT3 sont lus comme le total d’une rencontre, les lignes basket et handball donnent respectivement 9 425 et 9 350 m³/h. Le cas dimensionnant reste l’escalade.

Pour l’escalade, les 500 places des tribunes et les 2 500 sièges ajoutés sur l’aire multisports portent le débit pour les spectateurs à 54 000 m³/h. C’est donc le nombre total de spectateurs qui dimensionne l’installation.

> [!PIEGE]
> La colonne « Volume d’air renouvelé » donne un volume par heure. On cherche le maximum des débits parmi des configurations d’usage, chacune étudiée séparément.

### Q3.2

> [!INDICATION]
> Repérer le débit que le sujet impose pour le choix des caissons. Chercher dans la gamme le modèle qui offre le plus grand débit unitaire.

#### Solution

Le SIE20 est le modèle au plus grand débit du DT4, avec $20\,000\ \mathrm{m^3\cdot h^{-1}}$ par caisson.

$$N=\left\lceil\frac{60\,000}{20\,000}\right\rceil$$

**Trois caissons SIE20 en parallèle** assurent ensemble $60\,000\ \mathrm{m^3\cdot h^{-1}}$. Deux caissons fourniraient au maximum $40\,000\ \mathrm{m^3\cdot h^{-1}}$.

Dans un montage en parallèle, le débit total est la somme des débits des branches. Chacune reçoit ici le même débit.

### Q3.3

> [!INDICATION]
> Prendre le débit d’un seul caisson et les cotes utiles de son passage d’air. La limite à comparer est celle d’une salle de sport.

#### Solution

Pour un caisson, on utilise la section intérieure et le débit unitaire en $\mathrm{m^3\cdot s^{-1}}$.

$$S=2{,}550\times 0{,}935\ \mathrm{m^2}$$

$$v=\frac{Q_v}{S}$$

$$v=\frac{20\,000}{3\,600\times 2{,}550\times 0{,}935}\ \mathrm{m\cdot s^{-1}}$$

$$\boxed{v\simeq 2{,}33\ \mathrm{m\cdot s^{-1}}}$$

Cette vitesse est inférieure à la valeur maximale de **4 m/s** du DT5 pour une salle de sport. **Selon ce critère, la vitesse d’air est compatible avec les rencontres sportives.**

Une branche reçoit $20\,000/3\,600\simeq5{,}56\ \mathrm{m^3\cdot s^{-1}}$ pour une section de $2{,}38425\ \mathrm{m^2}$. Leur quotient donne une vitesse en $\mathrm{m\cdot s^{-1}}$.

> [!PIEGE]
> Le catalogue DT4 cote le caisson assemblé. La question donne les dimensions intérieures à utiliser dans le produit largeur par hauteur. Le débit total de l’installation correspond aux trois branches réunies.

### Q3.4

> [!INDICATION]
> Passer en revue le seuil de particules, la perte de charge, le débit et les dimensions. Éliminer les solutions qui échouent à l’un de ces critères.

#### Solution

**Le filtre A7 de classe PM2,5** correspond à la section de 2 550 mm × 935 mm. Il est donné pour 22 500 m³/h, au-dessus des 20 000 m³/h du caisson, et sa perte de charge initiale de 85 Pa respecte le plafond de 100 Pa. Le DT6 lui attribue la filtration des particules de plus de 2,5 µm. Il retient donc la fraction des particules de magnésie située au-dessus de ce seuil. Le filtre A5 de classe PM10 cible les particules de plus de 10 µm. Le filtre UF7, plus fin, dépasse la perte de charge autorisée avec 120 Pa.

Le filtre B7 est aussi de classe PM2,5, avec une largeur de 1 250 mm et un débit nominal de 11 000 m³/h. La référence A7 est la solution unitaire adaptée au passage du caisson SIE20. Le classement fourni par le DT6 permet de justifier la capture d’une fraction de la poussière, selon la taille des particules.

### Q3.5

> [!INDICATION]
> Reprendre une valeur qui valide chacune des fonctions étudiées. Relier le débit au nombre de personnes, la vitesse au bruit et la perte de charge à la filtration.

#### Solution

**La solution retient trois caissons SIE20 en parallèle, chacun équipé d’un filtre A7.** Le débit installé de 60 000 m³/h couvre le besoin maximal de 54 100 m³/h. La vitesse moyenne de 2,33 m/s respecte la valeur du DT5 et les 85 Pa du filtre A7 respectent le plafond fixé tout en permettant de retenir une partie des particules fines de magnésie.

Le débit de projet dépasse de 5 900 m³/h le besoin du scénario d’escalade. Le DT6 donne la perte de charge du filtre à l’état initial.

## Partie 4 — Comment matérialiser sur l’aire multisports du bâtiment « CIME » un marquage au sol adapté au handisport ?

Une **entrée numérique** associe un niveau logique à une tension. Un **organigramme** représente un test dans un losange et un traitement dans un rectangle. Une interruption exécute un traitement ponctuel, puis rend la main au programme principal.

### Q4.1

> [!INDICATION]
> Se placer du point de vue d’un joueur qui doit repérer la ligne du terrain utilisée au milieu de plusieurs marquages.

#### Solution

**Seul le tracé du sport pratiqué est allumé.** Les joueurs, notamment les sportifs malvoyants, repèrent plus facilement les limites utiles et risquent moins de confondre les lignes de différents terrains. La même aire reste utilisable pour plusieurs sports.

La surface diffusante du plancher rend le tracé visible en limitant l’éblouissement.

### Q4.2

> [!INDICATION]
> Associer à chaque colonne du DR4 la donnée du DT7 ou du DT8 qui lui correspond. Les matériels s’achètent par unités entières.

> [!INDICATION]
> Pour la puissance, partir de la longueur effectivement allumée. Pour le nombre de rubans, tenir compte de la longueur maximale livrée par rouleau.

#### Solution

Pour une longueur installée $L$ en mètres, le DT7 donne 320 DEL par mètre, 5 m par ruban et 8 W par mètre. Le DT8 donne 400 W par alimentation à 24 V. Les deux nombres d’équipements sont arrondis à l’entier supérieur.

$$n_{\mathrm{DEL}}=320L$$

$$n_{\mathrm{rubans}}=\left\lceil\frac{L}{5}\right\rceil$$

$$P=(8\ \mathrm{W\cdot m^{-1}})L$$

$$n_{\mathrm{blocs}}=\left\lceil\frac{P}{400\ \mathrm W}\right\rceil$$

| Sport (DR4) | Longueur installée (m) | Nombre de DEL | Rubans de 5 m | Puissance (W) | Blocs 24 V |
|---|---:|---:|---:|---:|---:|
| Foot fauteuil électrique | 156 | **49 920** | **32** | **1 248** | **4** |
| Basket fauteuil | 258 | **82 560** | **52** | **2 064** | **6** |
| Hand fauteuil | 217 | **69 440** | **44** | **1 736** | **5** |
| Tennis fauteuil | 147 | **47 040** | **30** | **1 176** | **3** |

Le DT8 limite aussi le courant de sortie à 16,5 A par bloc, soit $24\times16{,}5=396\ \mathrm W$. En divisant chaque puissance par 396 W et en arrondissant à l’entier supérieur, on retrouve **4, 6, 5 et 3 blocs**.

Pour le tennis, 147 m représentent 29,4 rubans de 5 m. On en achète 30 et on alimente 147 m de ruban posé, soit 1 176 W. Avec 49 m de ruban par bloc, chaque alimentation fournit 392 W, soit environ 16,33 A sous 24 V.

> [!PIEGE]
> La longueur achetée peut dépasser la longueur installée puisque les rubans sont découpables. Utiliser la longueur installée pour la puissance et le nombre de DEL. Les valeurs du DR4 sont obtenues à partir des longueurs totales indiquées pour les aires.

### Q4.3

> [!INDICATION]
> Suivre sur le DT10 la liaison entre la sortie Stop, la résistance et le bouton. Chercher quel potentiel fixe la sortie quand le contact est ouvert, puis quand il est fermé.

#### Solution

D’après le DT10, la résistance R1 de 10 kΩ relie la sortie Stop à +5 V. Le bouton est normalement ouvert et relie la sortie à la masse à l’appui.

| BP Stop | État du contact | $V_{\mathrm{Stop}}$ | $NL_{\mathrm{Stop}}$ |
|---|---|---:|---:|
| Relâché | Ouvert | **5 V** | **1** |
| Appuyé | Fermé | **0 V** | **0** |

La résistance R1 est une résistance de rappel vers l’alimentation. Au repos, avec une entrée numérique de très forte résistance, la chute de tension dans R1 est négligeable. À l’appui, le contact impose le potentiel de la masse sur la sortie et R1 limite le courant de la source. Un appui produit donc un niveau bas.

### Q4.4

> [!INDICATION]
> Traduire séparément les boucles, les tests emboîtés et les actions du DT11. Commencer par déterminer ce que représente la variable X.

> [!INDICATION]
> Suivre le chemin de chaque branche Oui et Non sur le DR5. Dans le programme d’interruption, reprendre les actions du DT11 dans leur ordre d’exécution.

#### Solution

Sur le DR5, après l’initialisation de la boucle principale, le premier losange vide demande **« X = 0 ? »**. Si oui, suivre les tests ci-dessous dans l’ordre. Si non, revenir à la boucle extérieure « Tant que 1 ».

| Losange suivant | Branche Oui, après l’allumage du voyant déjà indiqué | Branche Non |
|---|---|---|
| BP Foot appuyé ? | Allumer les rubans du foot fauteuil, puis affecter 1 à X. | Tester BP Basket. |
| BP Basket appuyé ? | Allumer les rubans du basket fauteuil, puis affecter 1 à X. | Tester BP Hand. |
| BP Hand appuyé ? | Allumer les rubans du hand fauteuil, puis affecter 1 à X. | Tester BP Tennis. |
| BP Tennis appuyé ? | Allumer les rubans du tennis fauteuil, puis affecter 1 à X. | Revenir au test de X. |

Les quatre branches Oui rejoignent également le test de X. Pour l’interruption provoquée par Stop, après **« Éteindre toutes les DEL »**, inscrire **« Éteindre les rubans DEL de toutes les aires »**, puis **« X ← 0 »** et revenir au programme principal.

Pour contrôler l’algorigramme, on peut le faire fonctionner sur trois événements.

| Événement | État et effet attendus |
|---|---|
| Appui sur Foot alors que X vaut 0 | Le voyant et les rubans Foot s’allument. X passe à 1. |
| Appui sur Basket alors que X vaut 1 | Le programme reste dans sa boucle d’attente. Le tracé Foot est maintenu. |
| Appui sur Stop | L’interruption éteint les voyants et les rubans, puis remet X à 0. À la reprise, la sélection est de nouveau possible. |

> [!METHODE]
> Dans les tests emboîtés du DT11, une nouvelle discipline est examinée après un test négatif seulement. Si deux boutons de sélection sont appuyés pendant l’attente, le premier dans l’ordre Foot, Basket, Hand, Tennis est traité.

### Q4.5

> [!INDICATION]
> Repartir de la relation entre la longueur, la puissance par mètre et la puissance totale. Pour l’IHM, penser aux actions que l’utilisateur doit pouvoir déclencher.

#### Solution

**Réduire la puissance électrique par mètre de ruban** diminue la puissance totale à fournir. On peut utiliser des rubans plus efficaces à luminosité de marquage suffisante. Une **tablette à interface tactile contrastée**, qui affiche les sports disponibles et une commande d’arrêt explicite, peut remplacer le pupitre de sélection.

Pour passer à trois blocs sur le tracé de foot de 156 m, les 400 W nominaux donnent un plafond de 1 200 W. La limite de courant du DT8 ramène ce plafond à $3\times396=1\,188\ \mathrm W$, soit $1\,188/156\simeq7{,}615\ \mathrm{W\cdot m^{-1}}$. Un ruban de 7,6 W par mètre conviendrait avec 52 m par bloc. Sur l’interface, on peut associer à chaque bouton de sélection le nom et le pictogramme du sport.

## Partie 5 — Comment le réseau informatique contribue-t-il au fonctionnement des différents systèmes pluri technologiques du bâtiment « CIME » ?

Une **adresse IPv4** comporte quatre octets. Le masque indique quels bits identifient le réseau. Une adresse MAC identifie une interface sur la liaison Ethernet. La trame du DT13 contient successivement les en-têtes Ethernet, IPv4 et ICMP.

### Q5.1

> [!INDICATION]
> Identifier les trois octets imposés par le masque. Choisir les identifiants d’hôtes en évitant les deux valeurs réservées et les doublons.

#### Solution

Dans le réseau `172.16.3.0/24`, les adresses d’hôtes vont de `172.16.3.1` à `172.16.3.254`. Voici une affectation avec le masque `255.255.255.0` et une adresse distincte par matériel.

| Matériel | Adresse IPv4 proposée |
|---|---|
| Automate de traitement de l’air | **`172.16.3.1`** |
| Automate de chauffage | **`172.16.3.2`** |
| Automate du plancher lumineux | **`172.16.3.3`** |
| Automate d’éclairage | **`172.16.3.4`** |
| Automate de contrôle d’accès | **`172.16.3.5`** |
| Console de supervision des automates | **`172.16.3.6`** |

### Q5.2

> [!INDICATION]
> À partir du nombre de bits d’hôtes, compter toutes les valeurs possibles. Repérer ensuite les valeurs réservées et les adresses déjà utilisées.

#### Solution

Le préfixe /24 laisse 8 bits d’hôte. Sur les $2^8$ adresses, on retire l’adresse du réseau, l’adresse de diffusion et les 6 adresses attribuées en Q5.1 aux équipements figurant au DT12.

$$\boxed{N_{\mathrm{libres}}=2^8-2-6}$$

**Il reste 248 adresses d’hôtes disponibles.**

Avec le plan de Q5.1, les suffixes disponibles vont de 7 à 254 inclus. Ce second comptage donne 248 valeurs et confirme le calcul. Le schéma associe aux équipements six adresses IP à attribuer dans ce sous-réseau.

### Q5.3

> [!INDICATION]
> Lire une adresse d’équipement sur le DT12. Appliquer le masque /24 pour trouver la partie commune et faire varier tous les bits d’hôte ensemble.

#### Solution

Les appareils de sécurité du DT12 portent des adresses `172.16.2.x`, comme la console vidéo `172.16.2.100`. Avec le masque /24, on met le dernier octet à 0 pour le réseau et à 255 pour la diffusion. **Réseau `172.16.2.0` et diffusion `172.16.2.255`.**

Les huit bits d’hôte à un donnent l’octet `11111111`, soit 255, pour la diffusion.

### Q5.4

> [!INDICATION]
> Repérer d’abord si le DT13 montre une demande de ping ou une réponse. Cela dit si le technicien apparaît dans les champs source ou destination.

> [!INDICATION]
> Utiliser le synoptique et les indices de colonne du tableau hexadécimal. Compter les octets à partir de l’adresse de début de ligne.

#### Solution

La capture DT13 contient une requête ICMP (type `08`). L’émetteur est donc l’ordinateur qui lance le ping.

| Champ source | Position en hexadécimal dans la trame | Valeur |
|---|---|---|
| Adresse MAC | `0006` à `000B` | **`54:BF:64:87:72:97`** |
| Adresse IPv4 | `001A` à `001D` | **`AC 10 01 0A`** |

On convertit les octets séparément. `AC` vaut $10\times16+12$, `10` vaut 16, `01` vaut 1 et `0A` vaut 10. L’adresse est **`172.16.1.10`**.

La MAC source débute après les six octets de la MAC de destination. Dans la ligne `0000`, on lit donc les colonnes 6 à B. Pour l’IPv4 source, on passe après l’en-tête Ethernet de 14 octets puis jusqu’au champ source, à 12 octets du début de l’en-tête IP. On arrive à l’octet numéro 26, dont la position s’écrit `001A` en hexadécimal.

> [!METHODE]
> Pour convertir une IPv4 en notation décimale pointée, convertir chaque octet individuellement. Pour un octet écrit sur deux chiffres hexadécimaux, le premier chiffre compte par paquets de 16 et le second par unités.

### Q5.5

> [!INDICATION]
> Rattacher chacun des six matériels du DR6 à son sous-réseau. Appliquer ensuite la règle de communication donnée par le scénario d’expertise.

#### Solution

Le scénario de l’expertise suppose l’absence de routeur. Les communications IPv4 sont donc possibles entre les équipements d’un même sous-réseau /24.

| DR6 | Ordinateur - Accueil | Console de supervision vidéo | Console de supervision des automates |
|---|:---:|:---:|:---:|
| Imprimante | **OUI** | NON | NON |
| Serveur de stockage vidéo | NON | **OUI** | NON |
| Automate dédié à l’éclairage | NON | NON | **OUI** |

> [!PIEGE]
> Les commutateurs rendent possible l’échange de trames Ethernet sur le segment. Pour cette question, le rapport d’expertise définit une configuration sans routeur malgré la passerelle représentée dans le schéma général. Les hôtes des différents /24 ont alors besoin d’un routage qui fait défaut dans ce scénario.

## Partie A — Comment élaborer une loi de commande permettant d’optimiser le confort thermique ?

La chaîne d’acquisition convertit la température en tension et adapte la tension à la pleine échelle du CAN. La **sensibilité** est donnée par la pente de la caractéristique. Le **quantum** est l’écart de tension associé à un pas de conversion. Le rapport cyclique du signal de commande est la durée à l’état haut divisée par la période.

### QA.1

> [!INDICATION]
> Lire la fiche du composant puis retrouver dans le DTS2 le bloc qui produit le signal s1. Appliquer sa sensibilité aux extrémités de la plage.

#### Solution

D’après les DTS1 et DTS2, l’acquisition utilise le capteur **LM35**. Son étendue de mesure va de **−50 °C à +150 °C**, sa précision indiquée à 25 °C est de **±0,5 °C** et sa sensibilité est de **10 mV/°C**.

$$\boxed{V_{s1}(T_{\mathrm{amb}})=(0{,}010\ \mathrm{V/{}^\circ C})T_{\mathrm{amb}}}$$

La tension croît de **−0,50 V** à −50 °C jusqu’à **+1,50 V** à 150 °C.

La caractéristique du LM35 passe par zéro à 0 °C. Dix millivolts par degré correspondent à un centième de volt par degré. Ainsi, une température négative donne une tension négative en sortie du capteur avec le montage indiqué dans le sujet. Le DTS1 donne la tolérance à 25 °C, une caractéristique distincte de la pente de conversion.

### QA.2

> [!INDICATION]
> Partir des caractéristiques du DTS3. Déterminer pour chaque tension les coordonnées de deux points assez éloignés pour placer la droite sans approximation graphique importante.

#### Solution

Le DTS3 donne l’expression de la sortie de l’adaptateur de dynamique.

$$V_{s2}=2{,}5V_{s1}+1{,}25\ \mathrm V$$

$$V_{s2}(T_{\mathrm{amb}})=(0{,}025\ \mathrm{V/{}^\circ C})T_{\mathrm{amb}}+1{,}25\ \mathrm V$$

Sur le DRS1, placer et relier les points des deux séries. Les deux courbes sont des segments de droite sur la plage de température étudiée.

| $T_{\mathrm{amb}}$ (°C) | −50 | 0 | 50 | 100 | 150 |
|---|---:|---:|---:|---:|---:|
| $V_{s1}$ (V) | **−0,50** | 0 | 0,50 | 1,00 | **1,50** |
| $V_{s2}$ (V) | **0** | 1,25 | 2,50 | 3,75 | **5,00** |

Schéma de repérage à reporter en traçant les segments de droite. Les chiffres 1 et 2 marquent des points des courbes de $V_{s1}$ et $V_{s2}$.

```text
V (V)
 5,0 |          :                             2
 4,5 |          :                         2
 4,0 |          :                     2
 3,5 |          :                 2
 3,0 |          :             2
 2,5 |          :         2
 2,0 |          :     2
 1,5 |          : 2                           1
 1,0 |        2 :                   1
 0,5 |    2     :         1
 0,0 |2---------1------------------------------> T (deg C)
-0,5 |1         :
      -50       0         50        100       150
```

> [!METHODE]
> La tension $V_{s1}$ parcourt une étendue de 2 V. Le gain de 2,5 porte cette étendue à 5 V. Le décalage remonte l’extrémité basse à 0 V. Le CAN exploite ainsi toute sa dynamique.

### QA.3

> [!INDICATION]
> Appliquer la formule du quantum fournie, puis chaîner les deux relations tension-température. Respecter la règle du sujet pour passer du quotient à l’entier.

> [!INDICATION]
> Pour la résolution en température, chercher combien de degrés font varier la tension d’un quantum. Comparer ensuite cette résolution au critère du cahier des charges.

#### Solution

Le CAN de 10 bits a une tension de pleine échelle de $5\ \mathrm V$. Selon la convention de l’énoncé, on utilise la partie entière du quotient par le quantum.

$$q=\frac{V_{\mathrm{ref}}}{2^{10}-1}$$

$$\boxed{q\simeq 4{,}888\ \mathrm{mV}}$$

$$N=\left\lfloor\frac{V_{s2}}{q}\right\rfloor$$

| $T_{\mathrm{amb}}$ (°C) | $V_{s1}$ (V) | $V_{s2}$ (V) | $N$ décimal | $N$ binaire sur 10 bits | $N$ hexadécimal |
|---|---:|---:|---:|---|---|
| 8 | 0,080 | 1,450 | **296** | `0100101000` | `128` |
| 18 | 0,180 | 1,700 | **347** | `0101011011` | `15B` |
| 23 | 0,230 | 1,825 | **373** | `0101110101` | `175` |

$$\Delta T=\frac{150-(-50)}{2^{10}-1}\ \mathrm{{}^\circ C}$$

$$\boxed{\Delta T\simeq 0{,}196\ \mathrm{{}^\circ C}}$$

**Le pas du CAN est compatible avec la précision demandée de ±0,5 °C.** Avec la troncature imposée, l’erreur de quantification seule est inférieure à un pas. Le LM35 tolère déjà ±0,5 °C d’erreur à 25 °C. En cumulant les erreurs, la précision de ±0,5 °C sur toute la chaîne reste à établir.

Pour 18 °C, le quotient vaut environ 347,82. La conversion retient 347. Pour l’écrire en hexadécimal, on décompose l’entier en puissances de 16.

$$347=1\times16^2+5\times16+11$$

Le dernier chiffre est donc `B`. En binaire, on complète à gauche pour obtenir exactement dix bits. Pour relier les unités, le gain de l’étage d’adaptation est déjà inclus dans la pente de 25 mV/°C. On retrouve $\Delta T$ en divisant les 4,888 mV d’un pas par cette pente.

> [!PIEGE]
> Avec la partie entière, la température numérique peut sous-estimer la valeur d’entrée de presque un pas. À 25 °C, la somme de la tolérance du capteur et du pas du CAN donne une borne d’environ 0,696 °C, avant même de caractériser l’adaptateur.

### QA.4

> [!INDICATION]
> Repérer sur le DTS4 les deux points qui bornent la zone oblique. Déterminer pour chaque température si elle est sur un palier ou dans cette zone.

#### Solution

En dessous de 15 °C, la commande est à 100 %. Entre 15 °C et la consigne de 18 °C, le rapport cyclique décroît linéairement. À partir de 18 °C, il vaut 0. Dans la bande proportionnelle, avec les températures exprimées en degrés Celsius,

$$\alpha=\frac{18-T_{\mathrm{amb}}}{3}$$

Le DTS4 associe $0\le\alpha\le1$ à une sortie $s_6$ de 0 à 10 V.

$$s_6=(10\ \mathrm V)\alpha$$

| $T_{\mathrm{amb}}$ (°C) | Rapport cyclique $\alpha$ (%) | Tension $s_6$ (V) |
|---|---:|---:|
| 14 | **100** | **10** |
| 16 | **66,7** | **6,67** |
| 18 | **0** | **0** |

À 16 °C, il manque 2 °C pour la consigne, dans une bande de largeur 3 °C. Le rapport cyclique vaut donc deux tiers. Avec une fréquence de 1 000 Hz, la période vaut 1 ms et l’impulsion haute de s3 dure environ 0,667 ms. Le tableau demande ensuite $s_6$, la tension analogique donnée par le convertisseur à pleine échelle de 10 V.

> [!PIEGE]
> Le signal MLI s3 commute entre 0 et 5 V. La tension de commande s6 est à une autre échelle, fixée par le DTS4. Lire sa valeur sur la caractéristique du convertisseur.

### QA.5

> [!INDICATION]
> Calculer le nombre d’intervalles de quinze minutes dans une journée et dans une année. Dans le DTS5, repérer la taille de l’en-tête et celle d’une ligne.

> [!INDICATION]
> Comparer la capacité physique de la carte et la limite d’un fichier annoncée dans le sujet. Tenir compte de l’en-tête avant d’arrondir en années entières.

#### Solution

Pour une année de 365 jours, il y a quatre sauvegardes par heure. Le DTS5 indique un en-tête unique de 45 octets et 28 octets par enregistrement, fins de ligne CR et LF incluses.

$$n_{\mathrm{an}}=365\times24\times\frac{60}{15}$$

$$\boxed{n_{\mathrm{an}}=35\,040}$$

$$M_1=45+28n_{\mathrm{an}}$$

$$\boxed{M_1=981\,165\ \text{octets}}$$

Le fichier unique est limité à 4 Go par FAT32, soit $4\times 10^9$ octets dans la convention du sujet. Pour $a$ années complètes, sa taille en octets est $45+28n_{\mathrm{an}}a$.

$$\boxed{a_{\max}=\left\lfloor\frac{4\times 10^9-45}{28\times35\,040}\right\rfloor}$$

**Le fichier peut contenir 4 076 années complètes** dans ce modèle de stockage.

Le DTS5 donne 43 octets de caractères pour l’en-tête et 26 par relevé. Chaque ligne compte aussi deux octets de fin de ligne. Une année ajoute 981 120 octets de données.

| Années de 365 jours | Taille, en-tête compris | Compatibilité avec la limite de 4 Go |
|---|---:|---|
| 4 076 | 3 999 045 165 octets | Oui |
| 4 077 | 4 000 026 285 octets | Non |

> [!METHODE]
> Pour un format fixe, additionner une seule fois les métadonnées du fichier et multiplier la taille d’un relevé par le nombre d’enregistrements. Un nombre maximal d’années complètes s’arrondit à l’entier inférieur.

### QA.6

> [!INDICATION]
> Sur le DTS6, comparer le comportement une fois la salle chauffée. Lire l’écart à la consigne et les variations de température pour chaque commande.

#### Solution

Le DTS6 montre qu’en régulation proportionnelle la puissance diminue progressivement quand la température se rapproche de la consigne. La température se stabilise vers **17,7 °C**, avec un écart statique de **0,3 °C**. En tout ou rien, la puissance alterne entre 0 % et 100 % et la température oscille entre environ 17 et 19 °C. **La loi proportionnelle améliore le confort en limitant ces fluctuations.**

L’intérêt se voit près du régime établi. Sur la courbe proportionnelle, la puissance se maintient autour de 10 % pour une température stable légèrement sous la consigne. Le tout ou rien donne des phases successives de pleine puissance et de coupure, et l’écart à 18 °C atteint environ 1 °C dans les deux sens. L’amélioration recherchée est la réduction de ces variations ressenties dans la salle.

## Partie B — Comment mettre en œuvre un système de communication fiable pour avertir le service de maintenance d’une défaillance technique ?

Sur une **liaison série asynchrone**, le bit de départ donne le repère temporel du caractère. Le débit fixe la durée de chaque bit. Un convertisseur de niveaux conserve les bits transmis et adapte leurs tensions à l’interface suivante.

### QB.1

> [!INDICATION]
> Lire la puissance d’émission dans le tableau constructeur et repérer sur quel côté du convertisseur de niveaux se trouvent TX3 et RX2.

#### Solution

Le terminal Siemens TC35i utilise **l’EGSM 900 MHz à 2 W** (classe 4) et **le GSM 1 800 MHz à 1 W** (classe 1). On le pilote par **des commandes AT**. Les signaux TX3 et RX2 du terminal transitent sur **une liaison série asynchrone RS-232**, d’après le DTS7.

Les puissances de 2 W et 1 W concernent l’émission radio du terminal, après la réception des commandes sur son port série.

### QB.2

> [!INDICATION]
> Associer chaque opération au nom de commande dans le DTS8. Repérer en particulier le réglage qui sélectionne le mode texte.

#### Solution

| Fonction demandée | Commande AT (DTS8) |
|---|---|
| Interroger l’état de la carte SIM et saisir son code PIN | **`AT+CPIN?`** puis, si nécessaire, **`AT+CPIN="1234"`** avec le code d’exemple du sujet |
| Régler le format du SMS | **`AT+CMGF=1`** pour le mode texte |
| Sélectionner le jeu de caractères | **`AT+CSCS="GSM"`** |
| Envoyer un SMS | **`AT+CMGS="+33xxxxxxxxx"`**, puis le texte du SMS et l’octet 26 pour valider |

### QB.3

> [!INDICATION]
> À partir du débit et du format série, déterminer la durée d’une cellule et le nombre de cellules par caractère.

> [!INDICATION]
> Écrire les bits des deux caractères en commençant par le poids faible. Encadrer chaque groupe par les bits de service, puis convertir ses niveaux en tensions des deux côtés du convertisseur.

#### Solution

Le caractère A est codé `0x41` et le caractère T `0x54` (DTS9). Pour chaque caractère, on transmet un bit de départ à 0, les huit bits de données du poids faible au poids fort, puis un bit d’arrêt à 1. Le DRS4 montre deux trames consécutives. La liaison est au repos au niveau logique 1, à 5 V sur TX1 et à −10 V sur TX2.

Chaque colonne fixe le niveau sur une durée $\Delta t_{\mathrm{bit}}$. Les tensions sont en volts. Tracer les paliers lus de gauche à droite pour A, puis pour T.

| Caractère et signal | Départ | $b_0$ | $b_1$ | $b_2$ | $b_3$ | $b_4$ | $b_5$ | $b_6$ | $b_7$ | Arrêt |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| A — TX1 | 0 | 5 | 0 | 0 | 0 | 0 | 0 | 5 | 0 | 5 |
| A — TX2 | +10 | −10 | +10 | +10 | +10 | +10 | +10 | −10 | +10 | −10 |
| T — TX1 | 0 | 0 | 0 | 5 | 0 | 5 | 0 | 5 | 0 | 5 |
| T — TX2 | +10 | +10 | +10 | −10 | +10 | −10 | +10 | −10 | +10 | −10 |

$$\Delta t_{\mathrm{bit}}=\frac{1}{9\,600}\ \mathrm s$$

$$\boxed{\Delta t_{\mathrm{bit}}\simeq 104{,}17\ \mathrm{\mu s}}$$

$$\Delta t_{\mathrm{trame\text{-}A}}=10\Delta t_{\mathrm{bit}}$$

$$\boxed{\Delta t_{\mathrm{trame\text{-}A}}\simeq 1{,}042\ \mathrm{ms}}$$

$$\Delta t_{\mathrm{commande\ AT}}=20\Delta t_{\mathrm{bit}}$$

$$\boxed{\Delta t_{\mathrm{commande\ AT}}\simeq 2{,}083\ \mathrm{ms}}$$

La suite logique de A est `0 | 10000010 | 1` et celle de T est `0 | 00101010 | 1`. Les barres délimitent le départ, les données et l’arrêt. Le premier départ de T suit immédiatement le bit d’arrêt de A. Sur le DRS4, chaque changement de niveau se place à une frontière de cellule. Les repos initial et final prolongent le niveau logique 1.

> [!PIEGE]
> DTS9 présente les bits comme on écrit un nombre, avec le poids fort à gauche. Le premier bit de données transmis est $b_0$. Pour TX2, la polarité des tensions est opposée à celle qu’on pourrait déduire intuitivement des mots « haut » et « bas ». Suivre la correspondance du DTS7.

### QB.4

> [!INDICATION]
> Marquer les frontières où la séquence originale change de niveau. Déduire la valeur du XOR sur la cellule qui commence à chaque frontière.

> [!INDICATION]
> Sur le tracé d’exemple de la page 31, comparer le nombre d’alternances pour une cellule à 0 et une cellule à 1.

#### Solution

Sur le DRS5, on lit onze intervalles. Pour chacun, on forme le XOR du bit courant et du bit précédent, qui vaut 0 avant le premier intervalle. Pour le tracé modulé, le schéma de la page 31 associe au 0 une oscillation lente (L) et au 1 une oscillation rapide (R).

```text
Intervalle         1   2   3   4   5   6   7   8   9  10  11
Bit original       0   1   1   0   1   0   0   1   1   0   1
Après XOR          0   1   0   1   1   1   0   1   0   1   1
Fréquence          L   R   L   R   R   R   L   R   L   R   R
Demi-ondes         -  +-   +  -+  -+  -+   -  +-   +  -+  -+
```

**La suite modifiée est `01011101011`.** Chaque chiffre donne le palier sur l’intervalle correspondant. Pour reproduire le croquis du sujet avec la même phase initiale, partir de zéro vers $V_{\mathrm{MIN}}$. Tracer une demi-onde pour L et deux demi-ondes pour R, avec « + » vers $V_{\mathrm{MAX}}$ et « − » vers $V_{\mathrm{MIN}}$. Relier les demi-ondes lors des passages par zéro, sans saut de phase. Le document permet ce tracé de principe.

Au premier passage de 0 à 1 dans la séquence originale, le XOR vaut 1. Sur la cellule suivante, deux bits consécutifs valent tous deux 1, donc le XOR vaut 0. Au passage de 1 à 0, le XOR vaut de nouveau 1. Répéter cette règle sur chaque cellule en reprenant toujours les deux bits de la ligne originale. Sur le tracé de principe, conserver les mêmes amplitudes extrêmes tout en serrant les oscillations sur les cellules rapides.

### QB.5

> [!INDICATION]
> Retrouver dans l’algorithme du DTS11 les quatre étapes d’initialisation et les trois instructions exécutées lors d’un défaut.

> [!INDICATION]
> Différencier un argument de chaîne de caractères d’un octet envoyé directement. Vérifier comment inclure des guillemets dans la chaîne C++.

#### Solution

Dans `setup()`, les quatre cases du DRS6 reçoivent les arguments des appels suivants, dans cet ordre.

```cpp
TC35iSerial.println("AT");
TC35iSerial.println("AT+CPIN=\"1234\"");
TC35iSerial.println("AT+CMGF=1");
TC35iSerial.println("AT+CSCS=\"GSM\"");
```

Dans la branche déclenchée par le défaut, les trois cases se complètent par les appels suivants. Le numéro reste sous la forme du gabarit fourni.

```cpp
TC35iSerial.println("AT+CMGS=\"+33xxxxxxxxx\"");
TC35iSerial.println("Dysfonctionnement de la CTA");
TC35iSerial.write(26);
```

Les appels `updateTC35iSerial()` et le délai d’initialisation restent à leur place sur le DRS6. **L’octet 26 correspond à Ctrl+Z**, qui valide l’envoi.

Dans une chaîne C++, l’écriture `\"` permet d’inclure un guillemet dans le texte réellement envoyé au modem. Ainsi la sélection de l’encodage transmet bien `AT+CSCS="GSM"`. Les lignes `println` reprennent la structure du DRS6. L’appel `write` envoie la valeur 26 sous forme d’un seul octet.

> [!PIEGE]
> La chaîne `"26"` représenterait deux caractères ASCII. Pour valider le SMS, le terminal attend le caractère de contrôle de code décimal 26.

### QB.6

> [!INDICATION]
> Faire un bilan à deux niveaux. D’abord, regarder ce que le format de chaque caractère contrôle. Ensuite, examiner comment le programme sait que l’alerte est effectivement prise en compte.

#### Solution

Le réglage commun à 9 600 bit/s, avec 8 bits de données et un bit d’arrêt, convient à l’échange local de messages courts. Les niveaux RS-232 et les bits de départ et d’arrêt permettent de transmettre et de délimiter chaque caractère. Le réglage sans parité laisse certaines erreurs sur les données indétectables au niveau de la trame. L’absence de contrôle de flux permet une perte de caractères si le récepteur est saturé.

**Une fiabilité accrue est souhaitable pour une alerte de maintenance.** Le programme peut vérifier la réponse du modem après l’envoi, traiter les erreurs et réessayer après un délai borné. Un accusé de réception du service de maintenance permettrait de vérifier la prise en compte de l’alerte.

Dans le DRS6, les réponses du terminal sont recopiées vers le moniteur série. Pour décider de relancer l’envoi, il faut que le programme lise et interprète ces réponses. À chaque appel de `loop()`, le programme recrée la variable locale `stateDefaultCTA` et l’initialise en lisant l’entrée. Si celle-ci reste à 1, le programme déclenche un nouvel envoi malgré la remise à zéro effectuée lors de l’appel précédent. Mémoriser que le défaut a déjà été signalé permettrait de limiter ces répétitions tout en gérant les échecs de transmission.

## Bilan

- **Bilans d’énergie et choix multicritère.** Savoir choisir le dénominateur d’une grandeur moyenne et remonter d’une énergie utile à l’énergie primaire avec le rendement (Q1.4). Justifier une décision à partir de critères distincts (Q1.6, Q2.5 et Q2.6).
- **Dimensionnement.** Convertir une section pour calculer un volume, ajouter le poids propre au pied d’un poteau et comparer à la contrainte admissible (Q2.2 à Q2.4). Partir du cas d’occupation maximal pour choisir des caissons, puis vérifier la vitesse d’air et la perte de charge du filtre (Q3.1 à Q3.4). Pour les rubans et les blocs, arrondir les quantités d’appareils à l’entier supérieur (Q4.2).
- **Logique et réseau.** Lire une tension d’entrée en suivant le contact électrique et la résistance de rappel (Q4.3). Suivre l’ordre des tests et le rôle d’une interruption (Q4.4). À revoir pour d’autres sujets, le masque IPv4, la diffusion et la lecture des champs d’une trame (Q5.1 à Q5.5).
- **Chaîne d’information SIN.** Retrouver l’échelle du CAN et la distinguer de la précision du capteur (QA.1 à QA.3). Lire la saturation et la pente sur une commande proportionnelle (QA.4 et QA.6). Pour une liaison série, partir de l’ordre de transmission des bits avant de dessiner les tensions (QB.3) et vérifier le traitement de la réponse du modem pour une alerte (QB.6).
