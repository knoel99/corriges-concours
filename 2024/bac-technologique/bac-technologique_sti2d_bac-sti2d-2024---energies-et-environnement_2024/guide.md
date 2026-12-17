# Bac technologique STI2D — Énergies et Environnement 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c0e55f3b805d0b1e113a70ad722cabe412656c7e#diff-edb3cf7fd8c883252b63fceea4796941aca9c2a4504ebebec1e26fd6bca71636) |

## Présentation du sujet

L’épreuve du 20 juin 2024 porte sur Téléo, le téléphérique qui relie l’Université Paul Sabatier (UPS) à l’Oncopole (ONC) par le CHU de Rangueil. Le câble tracteur met en mouvement les cabines et les deux câbles porteurs soutiennent leurs chariots. Le sujet suit le trajet des usagers avant d’étudier l’énergie nécessaire à l’exploitation et au secours.

- **Partie commune · 12 points, 2 h 30 indicatives.** Les 29 questions portent sur la mobilité, les rendements et la vitesse de l’entraînement, l’accessibilité, la vidéoprotection et le pilotage de la ventilation.
- **Partie spécifique · 8 points, 1 h 30 indicative.** Les 21 questions portent sur la redondance de l’entraînement, la super-capacité, les batteries embarquées et le balisage photovoltaïque.

Les deux parties sont indépendantes et se rendent sur des copies séparées. Repérez les documents associés à chaque question avant de commencer. Les relevés de données, la table de vérité et les premiers bilans de puissance offrent des points d’entrée rapides. Gardez du temps pour les tableaux et schémas des documents réponses, qui sont tous à rendre. Lorsqu’une valeur est fournie pour poursuivre, comme la largeur de champ à Q4.4, utilisez-la dans le calcul demandé.

## Partie commune — Téléo, le téléphérique urbain de Toulouse

L’étude s’appuie sur les documents techniques DT1 à DT11 et les documents réponses DR1 à DR6.

## Partie 1 — Le téléphérique de Toulouse Téléo est-il une solution de mobilité urbaine durable et environnementale ?

On confronte le besoin de mobilité aux caractéristiques des installations, puis on quantifie le gain de temps et l’écart d’émissions. Les unités « par heure et par sens » et « par kilomètre et par passager » donnent le sens des comparaisons.

### Q1.1

> [!INDICATION]
> Dans chacun des diagrammes du DT2, relevez la part de la voiture et celle des transports en commun. Pour exprimer leur évolution, comparez directement les parts en points de pourcentage.

#### Solution

En 2019, **la voiture** reste majoritaire en France métropolitaine avec 63 % des déplacements. Selon le DT2, sa part passe de 65 % à 63 % entre 2008 et 2019, soit **−2 points de pourcentage**. Celle des transports en commun passe de 8 % à 9 %, soit **+1 point**.

> [!METHODE]
> Soustraire deux proportions exprimées en pourcentage donne un écart en points. Le taux d’évolution relatif s’obtiendrait en rapportant cet écart à la proportion de départ.

### Q1.2

> [!INDICATION]
> Dans le DT1, repérez le bloc « Permettre un débit ». Relevez les chiffres de ce bloc avec leurs unités et leurs conditions.

> [!INDICATION]
> Dans le DT3, examinez aussi la vitesse et la longueur de câble. Une typologie doit satisfaire simultanément les critères du trajet.

#### Solution

Le DT1, dans l’exigence 11 « Permettre un débit », fixe **1 500 personnes par heure et par sens**, avec la possibilité de passer à **2 000 personnes par heure et par sens** en ajoutant des cabines. Il indique une vitesse maximale possible de **7,5 m/s** sur un parcours de **3 km** entre UPS et l’Oncopole.

Le mouvement continu permet le passage régulier des cabines et donc l’augmentation du débit par ajout de cabines. Parmi les solutions du DT3, le **tricâble 3S** réunit une capacité maximale de 4 500 voyageurs par heure et par sens, une vitesse admissible de 7,5 m/s et la longueur de 3 000 m. Il satisfait ainsi les critères simultanément.

> [!METHODE]
> Le débit mesure un nombre de voyageurs par heure et par sens. La capacité d’une cabine s’exprime en personnes par cabine. En circulation continue, ajouter des cabines augmente le nombre de passages par heure, à capacité unitaire identique.

### Q1.3

> [!INDICATION]
> Séparez le temps de déplacement du temps passé en gare. Mettez la distance et la vitesse dans des unités compatibles avant de calculer la durée.

> [!INDICATION]
> Pour déterminer un gain de temps, prenez comme référence le temps en voiture dans la plage horaire considérée.

#### Solution

La durée de trajet est la somme du temps de parcours à la vitesse imposée et du temps d’arrêt au CHU.

$$t_{\mathrm{trajet}}=\frac{d}{v}+t_{\text{arrêt}}$$

$$t_{\mathrm{trajet}}=\left(\frac{3\,000}{7{,}5}+20\right)\,\mathrm{s}$$

$$\boxed{t_{\mathrm{trajet}}=7\ \mathrm{min}}$$

Pour chaque situation, le gain est $t_{\mathrm{voiture}}-t_{\mathrm{trajet}}$. Il est de **7 min en temps normal** ($14-7$) et de **21 min en heure de pointe** ($28-7$).

> [!PIEGE]
> Avec des mètres et des mètres par seconde, la durée obtenue est en secondes. Ajoutez l’arrêt dans cette unité, puis divisez le total par 60 pour obtenir des minutes.

### Q1.4

> [!INDICATION]
> Vérifiez l’unité commune aux deux modes dans le DT4. L’ordre des termes du quotient est indiqué dans la question.

#### Solution

Le DT4 donne 300 g de CO₂ par kilomètre et par passager en voiture et 10 g pour le téléphérique, sur la même base.

$$R=\frac{e_{\mathrm{voiture}}}{e_{\text{téléphérique}}}$$

$$R=\frac{300}{10}$$

$$\boxed{R=30}$$

Ce facteur **30** correspond à celui annoncé par Tisséo dans le DT5 pour le téléphérique par rapport à la voiture.

> [!METHODE]
> Un quotient entre facteurs d’émission exprimés sur la même base est sans unité. Les facteurs du DT4 s’appliquent à un kilomètre parcouru par un passager.

### Q1.5

> [!INDICATION]
> Choisissez un résultat chiffré qui traduit le service rendu aux usagers et un résultat qui traduit l’effet sur les émissions. Reliez chacun à la situation toulousaine.

#### Solution

**Téléo relie directement trois pôles urbains**, dont le CHU de Rangueil, par un trajet de 3 km au lieu des 7,4 km par la route entre les terminus. Le temps calculé de 7 min procure un gain qui atteint 21 min en heure de pointe. Le débit prévu de 1 500 personnes par heure et par sens peut être augmenté.

**Sur le plan environnemental**, la traction est électrique et les émissions de CO₂ par passager-kilomètre données par le DT4 sont trente fois plus faibles que pour la voiture. Téléo offre ainsi une solution de report des déplacements routiers sur ce trajet.

## Partie 2 — Quelles solutions mettre en œuvre pour optimiser la consommation énergétique du téléphérique ?

On suit la chaîne d’énergie jusqu’à la poulie motrice. Les calculs relient la vitesse du câble à la rotation de la poulie, puis la puissance à l’énergie et au coût sur une journée.

### Q2.1

> [!INDICATION]
> Suivez le câble tracteur sur la représentation schématique du DT6. Pour chaque poulie rencontrée, cherchez un moteur solidaire de son axe.

#### Solution

Le DT6 indique **deux moteurs**, M1 et M2. Le câble tracteur touche **trois poulies** dans l’entraînement principal. **Deux peuvent être motrices**, chacune associée à un moteur. La troisième est une poulie de déviation mobile.

### Q2.2

> [!INDICATION]
> Suivez les flèches de gauche à droite. Trouvez à quel bloc se fait le passage de l’énergie électrique à l’énergie mécanique.

> [!INDICATION]
> Repérez le flux en sortie du variateur, puis la fonction d’adaptation de la vitesse et du couple avant la poulie.

#### Solution

Les flux à inscrire sur le DR1 suivent l’ordre du transfert de l’énergie.

| Flux | Système 1 | Système 2 |
| --- | --- | --- |
| Entrée du variateur | Énergie électrique | Énergie électrique |
| Sortie du variateur, entrée du moteur | Énergie électrique modulée | Énergie électrique modulée |
| Sortie du moteur asynchrone, entrée du réducteur | Énergie mécanique de rotation | — |
| Sortie du système vers la poulie motrice | Énergie mécanique de rotation adaptée, fournie par le réducteur | Énergie mécanique de rotation adaptée, fournie directement par le moteur brushless |

> [!METHODE]
> Le variateur module l’énergie électrique disponible. Le moteur la convertit en énergie mécanique de rotation. La vitesse et le couple requis à la poulie sont obtenus par le réducteur ou directement par un moteur dimensionné pour la prise directe.

### Q2.3

> [!INDICATION]
> Écrivez le rendement d’un bloc comme le rapport de sa puissance utile à sa puissance reçue.

> [!INDICATION]
> La sortie d’un bloc devient l’entrée du suivant. Cherchez l’opération qui fait disparaître les puissances intermédiaires.

#### Solution

Pour les composants en cascade, les rendements se multiplient. Avec les rendements du DR1, on obtient

$$r_1=\eta_{\mathrm{variateur}}\eta_{\mathrm{asynchrone}}\eta_{\text{réducteur}}$$

$$r_1=0{,}97\times 0{,}96\times 0{,}92$$

$$\boxed{r_1\approx 85{,}7\,\%}$$

Pour l’entraînement direct,

$$r_2=\eta_{\mathrm{variateur}}\eta_{\mathrm{brushless}}$$

$$r_2=0{,}97\times 0{,}95$$

$$\boxed{r_2\approx 92{,}2\,\%}$$

**Le système 2, à entraînement direct, consomme moins d’énergie électrique à travail mécanique utile égal**, puisque son rendement global est supérieur.

> [!METHODE]
> À puissance utile identique, la puissance électrique nécessaire s’obtient en divisant la puissance utile par le rendement global. Une hausse de ce rendement réduit donc la puissance absorbée. Le DR1 donne des rendements de composants. La suite de la partie fixe un rendement global pour son propre modèle.

### Q2.4

> [!INDICATION]
> Sur le tracé V2, lisez l’ordonnée du palier puis l’abscisse du point d’arrivée repéré « gare ONC ».

> [!INDICATION]
> Convertissez le temps normal en voiture dans l’unité de l’axe des abscisses.

#### Solution

Pour V2, sur le DT7, le palier est à **6,8 m/s** et l’arrivée à l’Oncopole se lit à **500 s**. En voiture, le temps normal est de 14 min, soit 840 s. Les trois premières lignes du DR3 sont donc les suivantes.

| Critère du DR3 | Vitesse 1 | Vitesse 2 |
| --- | --- | --- |
| Vitesse maximale | 6 m/s | **6,8 m/s** |
| Durée du trajet | 560 s | **500 s** |
| Comparaison au temps normal en voiture | Inférieure | **Inférieure** |

En V2, le gain sur les 840 s du trajet en voiture est de **340 s**, soit **5 min 40 s**.

> [!PIEGE]
> La durée du trajet se lit entre le départ d’UPS et l’arrivée à l’Oncopole, arrêt au CHU inclus. La hauteur du palier donne une vitesse maximale.

### Q2.5

> [!INDICATION]
> Au bord de la poulie, reliez la vitesse tangentielle à la vitesse angulaire. Le DT6 fournit une dimension à convertir en rayon.

#### Solution

Sans glissement entre le câble et la poulie motrice, la vitesse linéaire est la vitesse tangentielle au rayon $D/2$.

$$\omega=\frac{2v}{D}$$

$$\boxed{\omega_2\approx 2{,}99\ \mathrm{rad/s}}$$

Le calcul utilise $v_2=6{,}8\ \mathrm{m/s}$ et $D=4{,}55\ \mathrm{m}$.

> [!METHODE]
> Un tour de poulie entraîne une longueur de câble égale à sa circonférence, $\pi D$, et correspond à $2\pi$ radians. Cela conduit à la relation $v=\omega D/2$ utilisée dans le calcul.

### Q2.6

> [!INDICATION]
> Pour un mouvement de rotation, identifiez la grandeur qui joue le rôle de la force et celle qui joue le rôle de la vitesse.

> [!INDICATION]
> Dans l’application numérique, reportez l’expression de la vitesse angulaire établie en Q2.5 afin de conserver la précision du calcul.

#### Solution

Pour l’entraînement direct, la puissance mécanique fournie à la poulie vaut

$$P_2=C\omega_2$$

$$P_2=307\ \mathrm{kN}\cdot\mathrm{m}\times\frac{2\times 6{,}8}{4{,}55}\ \mathrm{rad/s}$$

$$\boxed{P_2\approx 917{,}6\ \mathrm{kW}}$$

> [!METHODE]
> Le produit d’un couple en $\mathrm{N}\cdot\mathrm{m}$ et d’une vitesse en $\mathrm{rad/s}$ donne une puissance en watts. Avec un couple exprimé en $\mathrm{kN}\cdot\mathrm{m}$, le résultat se lit directement en kilowatts.

### Q2.7

> [!INDICATION]
> Placez la puissance mécanique du côté utile et la puissance électrique du côté absorbé dans l’expression du rendement. Isolez la grandeur cherchée.

#### Solution

Le rendement global variateur-moteur de 95 % est donné pour cette étude. La puissance électrique absorbée à l’entrée de cet ensemble vaut

$$P_{\mathrm{a2}}=\frac{P_2}{\eta}$$

$$\boxed{P_{\mathrm{a2}}\approx 965{,}9\ \mathrm{kW}}$$

On divise les 917,6 kW du DR3 par 0,95.

> [!PIEGE]
> Pour tenir compte des pertes, la puissance absorbée doit être supérieure à la puissance utile. Ce contrôle d’ordre de grandeur permet de vérifier dans quel sens appliquer le rendement.

### Q2.8

> [!INDICATION]
> Le DR3 modélise la puissance comme constante lorsque la vitesse est fixée. Utilisez la durée quotidienne correspondant à la seule plage V2.

#### Solution

Le fonctionnement à V2 dure 2 h par jour.

$$E_2=P_{\mathrm{a2}}\Delta t_2$$

$$\boxed{E_2\approx 1\,931{,}8\ \mathrm{kWh}}$$

On multiplie une puissance d’environ 965,9 kW par 2 h.

> [!METHODE]
> Une puissance en kW multipliée par une durée en heures donne directement une énergie en kWh. Un calcul en watts et en secondes donnerait une énergie en joules.

### Q2.9

> [!INDICATION]
> Faites d’abord le bilan en kWh à partir des deux consommations journalières données. Appliquez ensuite le tarif à l’écart obtenu.

#### Solution

L’économie journalière est le prix unitaire $p$ multiplié par l’énergie économisée.

$$S=p\left(E_{\max}-E_{\text{deux vitesses}}\right)$$

$$S=(19\,200-15\,569)\times 0{,}075\ \text{euros}$$

$$\boxed{S\approx 272{,}33\ \text{euros par jour}}$$

> [!PIEGE]
> Le prix de 0,075 € s’applique à chaque kWh économisé. Gardez les décimales du prix lors de la multiplication et arrondissez le coût total au centime.

### Q2.10

> [!INDICATION]
> Expliquez l’effet du choix technologique et celui du réglage d’exploitation. Appuyez ensuite l’appréciation du service sur les temps de trajet.

> [!INDICATION]
> Convertissez les deux lectures du DT7 en minutes et confrontez chacune à la limite du DT1 correspondant à son régime.

#### Solution

**L’entraînement direct améliore le rendement** de la chaîne et **l’adaptation de la vitesse à l’affluence économise 3 631 kWh par jour** d’après les valeurs de l’énoncé, soit environ 19 % de l’énergie consommée à vitesse maximale. Dans le modèle, à couple constant, la baisse de vitesse réduit la puissance demandée.

Les trajets durent **9 min 20 s en régime normal** et **8 min 20 s en pointe**. Ces durées restent inférieures à celles exigées par le DT1, respectivement 12 min en faible affluence et 10 min en pointe. Elles sont aussi inférieures aux 14 min du trajet automobile en temps normal.

> [!METHODE]
> Pour juger une optimisation, comparez à la fois la consommation et le service obtenu. La réduction relative des kWh se calcule en rapportant les kWh économisés à la consommation du scénario de référence.

## Partie 3 — Comment faciliter l’accès du Téléo aux personnes à mobilité réduite (P.M.R.) ?

Le DR4 donne les critères à vérifier sur le plan de stationnement. Pour la rampe, la pente rapporte une dénivellation à une distance horizontale.

### Q3.1

> [!INDICATION]
> Pour chaque ligne vide du DR4, repérez le critère sur le plan, comptez les places marquées et confrontez les cotes aux minimums ou maximums prescrits.

> [!INDICATION]
> Examinez les deux côtés de l’allée près de l’accès piéton et localisez les bornes d’interphonie.

#### Solution

Le plan du DT8 permet de compléter les lignes du DR4.

| Exigence | Conforme | Justification |
| --- | --- | --- |
| Situation | Oui | Les places adaptées sont proches de l’accès piéton à la gare. |
| Nombre | Oui | Le plan montre deux rangées de cinq places adaptées. Le minimum de 2 % pour 500 places correspond à 10 places. La zone d’arrêt minute comporte aussi une place adaptée sur 27. |
| Caractéristiques dimensionnelles, dévers | Oui | Le dévers maximal de 1,75 % est inférieur au plafond de 2 %. |
| Caractéristiques dimensionnelles, largeur | Oui | Les places adaptées ont une largeur de 3,30 m, égale au minimum. |
| Caractéristiques dimensionnelles, longueur | Oui | Les places adaptées font 5 m de long dans le parking et 6,25 m à l’arrêt minute, pour un minimum de 5 m. |
| Atteinte et usage | Oui | Les bornes basses sont munies d’un interphone vidéo, qui permet de visualiser le conducteur. |

Le marquage au sol et la signalisation verticale sont également indiqués sur le plan.

> [!METHODE]
> Présenter une vérification de conformité demande trois éléments par ligne. Indiquez le seuil ou la condition, la valeur ou le détail lu sur le plan, puis la décision.

### Q3.2

> [!INDICATION]
> Prenez les altitudes au niveau de la passerelle aux deux profils demandés. Les longueurs entre profils se lisent sur la chaîne de cotes.

> [!INDICATION]
> Les deux grandeurs de la formule doivent être dans la même unité. Les cotes horizontales du DT9 sont en millimètres et les altitudes en mètres.

#### Solution

Entre 1N et 6N, les altitudes du DT9 sont 144,414 m et 145,649 m.

$$H=(145{,}649-144{,}414)\ \mathrm{m}$$

$$H=1{,}235\ \mathrm{m}$$

La distance horizontale est la somme des cinq intervalles cotés, convertis en mètres.

$$L=(7{,}310+4{,}700+7{,}680+4{,}700+7{,}680)\ \mathrm{m}$$

$$L=32{,}070\ \mathrm{m}$$

$$p=100\frac{H}{L}$$

$$\boxed{p\approx 3{,}85\,\%}$$

> [!PIEGE]
> La cote de 142,000 m désigne le niveau repéré au pied des supports. Pour calculer la pente de la passerelle, prenez les altitudes de la surface de circulation.

### Q3.3

> [!INDICATION]
> Croisez le résultat des lignes du DR4 avec la comparaison entre la pente calculée et la pente autorisée par l’énoncé.

#### Solution

**Le parking de l’Oncopole et sa rampe d’accès nord satisfont les critères examinés.** Les exigences du DR4 sont remplies et la pente de 3,85 % entre 1N et 6N est inférieure à la limite de 6 %.

> [!METHODE]
> Formulez la conclusion à l’échelle des critères vérifiés. La pente longitudinale de la rampe et le dévers transversal des places correspondent à deux mesures distinctes.

## Partie 4 — Comment identifier une personne à distance ?

Cette partie associe l’adressage des équipements et la géométrie de prise de vue. La décision sur l’identification dépend du nombre de pixels occupés par le visage.

### Q4.1

> [!INDICATION]
> Écrivez ce que fixe le masque /16 dans chaque adresse. Repérez ensuite des valeurs libres parmi les adresses du DR2.

#### Solution

Le masque /16 fixe les deux premiers octets au préfixe du réseau, 172.20. Les adresses choisies pour le CHU sont distinctes de celles déjà attribuées sur le DR2. Une proposition est la suivante.

| Caméra | Adresse IPv4 et masque |
| --- | --- |
| V_CHU01 | **172.20.0.31/16** |
| V_CHU02 | **172.20.0.32/16** |
| V_CHU03 | **172.20.0.33/16** |
| V_CHU04 | **172.20.0.34/16** |

### Q4.2

> [!INDICATION]
> Combien de bits d’adresse restent libres après le préfixe ? À partir de ce nombre, comptez les combinaisons puis tenez compte des réservations usuelles.

#### Solution

Une adresse IPv4 contient 32 bits. Le masque /16 laisse 16 bits pour les hôtes. Les adresses de réseau et de diffusion sont réservées.

$$N_{\text{hôtes}}=2^{16}-2$$

$$\boxed{N_{\text{hôtes}}=65\,534}$$

**Le masque /16 convient aux 280 caméras**, avec une capacité restante pour les équipements du réseau.

> [!METHODE]
> Ici, les adresses réservées sont 172.20.0.0 pour le réseau et 172.20.255.255 pour la diffusion. Les 16 bits d’hôte parcourent deux octets. Le comptage porte donc sur tout le sous-réseau, au-delà du seul bloc 172.20.0.x visible dans le DR2.

### Q4.3

> [!INDICATION]
> Tracez mentalement le triangle rectangle formé par l’axe de visée, un bord du champ et la moitié de la largeur au niveau des portes.

> [!INDICATION]
> Identifiez le côté opposé et le côté adjacent à l’angle placé à la caméra.

#### Solution

L’axe de la caméra partage le champ horizontal en deux. À 6 m de la caméra, l’angle entre l’axe et un bord est de 35°. La tangente dans le demi-champ donne

$$L=2d\tan\left(\frac{\theta}{2}\right)$$

$$L=2\times 6\times\tan(35^\circ)\ \mathrm{m}$$

$$\boxed{L\approx 8{,}4\ \mathrm{m}}$$

> [!PIEGE]
> Le triangle rectangle correspond à la moitié du champ. Prenez le demi-angle dans la tangente, en mode degrés, et doublez la demi-largeur obtenue.

### Q4.4

> [!INDICATION]
> Utilisez la largeur de champ fournie dans cette question et convertissez-la en centimètres avant de la rapporter à la définition horizontale.

#### Solution

Pour cette question, l’énoncé donne une largeur de 8,5 m, soit 850 cm. La largeur représentée par un pixel est la largeur filmée divisée par le nombre $N$ de pixels horizontaux.

$$\ell_{\mathrm{pixel}}=\frac{L}{N}$$

$$\ell_{\mathrm{pixel}}=\frac{850}{2\,688}\ \mathrm{cm}$$

$$\boxed{\ell_{\mathrm{pixel}}\approx 0{,}32\ \mathrm{cm/pixel}}$$

> [!METHODE]
> La valeur obtenue représente une longueur réelle au niveau des portes pour un pixel de l’image. Elle dépend donc de la distance d’observation et du champ couvert.

### Q4.5

> [!INDICATION]
> Relevez le libellé du besoin opérationnel relié à la vidéoprotection dans le DT1. Cherchez ensuite le même libellé dans les colonnes du DT10.

#### Solution

L’exigence 20 du DT1 est **« Identifier dans de bonnes conditions »**. Le DT10 fixe pour ce besoin **40 pixels horizontaux au minimum sur la largeur d’un visage**.

### Q4.6

> [!INDICATION]
> Convertissez la largeur réelle du visage en nombre de pixels grâce à l’échelle fournie. Comparez ensuite avec le seuil de la question précédente.

#### Solution

Avec la largeur d’un pixel imposée par l’énoncé, le visage occupe

$$N_{\mathrm{visage}}=\frac{\ell_{\mathrm{visage}}}{\ell_{\mathrm{pixel}}}$$

$$N_{\mathrm{visage}}=\frac{16}{0{,}32}$$

**L’exigence d’identification dans de bonnes conditions est satisfaite**, avec 50 pixels horizontaux pour un minimum de 40.

> [!METHODE]
> À définition horizontale donnée, un champ plus large couvre davantage de centimètres par pixel. Un même visage occupe alors moins de pixels. C’est le nombre de pixels sur la cible qui détermine la conformité au DT10.

## Partie 5 — Comment assurer le confort thermique des passagers d’une cabine ?

Le DT11 montre les organes de ventilation. Les règles de fonctionnement décrivent d’abord des flux d’air, puis deviennent des états logiques et des commandes.

### Q5.1

> [!INDICATION]
> Dans le DT1, lisez l’exigence thermique et relevez la grandeur à comparer pour les deux modes par temps chaud.

#### Solution

D’après l’exigence 22 du DT1, par temps chaud, la température intérieure peut excéder la température extérieure de **2 °C au maximum en fonctionnement normal** et de **5 °C au maximum en arrêt prolongé**.

### Q5.2

> [!INDICATION]
> Repérez sur le DR5 les grilles d’aération et les emplacements des ventilateurs. Utilisez la flèche de déplacement pour distinguer l’avant de l’arrière.

> [!INDICATION]
> Pour chaque mode, lisez dans l’énoncé quand les ventilateurs fonctionnent et dans le DT11 quel est le sens de soufflage ou d’extraction.

#### Solution

Les directions à reporter sur le DR5, en présence de passagers, sont les suivantes. Le côté avant est à gauche sur la vue.

| Zone du DR5 | Fonctionnement normal | Arrêt prolongé |
| --- | --- | --- |
| Grilles avant, haute et basse | Extérieur → cabine | Extérieur → cabine |
| Grilles arrière, haute et basse | Cabine → extérieur | Extérieur → cabine |
| Deux ventilateurs bas VB | Extérieur → cabine, aux deux VB | Extérieur → cabine, aux deux VB |
| Ventilateur de toiture VEX | VEX à l’arrêt, sans flèche d’extraction | Cabine → extérieur, flèche vers le haut |

En fonctionnement normal, le déplacement chasse l’air vers l’arrière. À l’arrêt prolongé, VEX extrait l’air par le toit.

> [!METHODE]
> Sur un schéma de flux, placez la pointe de la flèche du côté où va l’air. Distinguez les flèches aux grilles, qui décrivent l’aération passive, et celles aux ventilateurs, qui décrivent le soufflage ou l’extraction.

### Q5.3

> [!INDICATION]
> Pour chaque paire B1 B0, lisez les deux lignes correspondant à DP. Repérez les modes où la présence change la commande des ventilateurs bas.

#### Solution

Les VB suivent la présence de passagers en mode normal et en arrêt prolongé. Ils tournent en permanence en extraction et sont arrêtés en mode parking.

| Mode | B1 | B0 | DP | VB | VEX |
| --- | --- | --- | --- | --- | --- |
| Normal | 0 | 0 | 0 | **0** | 0 |
| Normal | 0 | 0 | 1 | **1** | 0 |
| Arrêt prolongé | 0 | 1 | 0 | **0** | 0 |
| Arrêt prolongé | 0 | 1 | 1 | **1** | 1 |
| Extraction | 1 | 0 | 0 | **1** | 1 |
| Extraction | 1 | 0 | 1 | **1** | 1 |
| Parking | 1 | 1 | 0 | **0** | 0 |
| Parking | 1 | 1 | 1 | **0** | 0 |

### Q5.4

> [!INDICATION]
> Suivez chaque chemin depuis le début du DR6 jusqu’à une sortie. Transformez la valeur logique de chaque ventilateur en action.

> [!INDICATION]
> Repérez les branches qui fusionnent avant une commande commune.

#### Solution

Les cases du DR6 se complètent selon les branches suivantes. La case « arrêter VEX » est commune aux deux branches du fonctionnement normal.

| Branche du DR6 | Action sur VB | Action sur VEX |
| --- | --- | --- |
| Normal, présence détectée | Activer VB | Arrêter VEX |
| Normal, absence de passagers | Arrêter VB | Arrêter VEX |
| Arrêt prolongé, présence détectée | Activer VB | Activer VEX |
| Arrêt prolongé, absence de passagers | Arrêter VB | Arrêter VEX |
| Extraction | Activer VB | Activer VEX |
| Parking | Arrêter VB | Arrêter VEX |

> [!METHODE]
> Dans le DR6, les losanges portent les questions et les rectangles les actions. Pour vérifier l’algorigramme, faites défiler les cas de la table de vérité et vérifiez que chaque parcours produit les commandes prévues.

### Q5.5

> [!INDICATION]
> Calculez l’écart à l’extérieur dans chaque colonne du DT11. Appliquez la limite propre au fonctionnement de cette colonne.

> [!INDICATION]
> Recherchez une configuration qui satisfait simultanément les deux limites.

#### Solution

À $T_{\mathrm{ext}}=37{,}5\,^\circ\mathrm{C}$, on calcule l’écart $\Delta T=T_{\mathrm{int}}-T_{\mathrm{ext}}$ pour chaque essai du DT11.

| Spoilers installés | Écart en normal (limite 2 °C) | Écart en arrêt prolongé (limite 5 °C) |
| --- | --- | --- |
| Aucun | 1,0 °C | 6,5 °C |
| Arrière seul | 0,5 °C | 5,2 °C |
| Avant seul | 1,0 °C | 5,2 °C |
| Avant et arrière | **0,2 °C** | **4,5 °C** |

Les quatre configurations satisfont la limite en fonctionnement normal. **Seul le test avec les deux spoilers satisfait aussi la limite en arrêt prolongé**, avec 42,0 °C dans la cabine pour un maximum de 42,5 °C.

> [!METHODE]
> On peut également ajouter chaque écart maximal à la température extérieure pour obtenir les plafonds de température intérieure. Ici le plafond en arrêt prolongé vaut 42,5 °C. La limite de conformité se joue alors entre les essais à 42,7 °C et celui à 42 °C.

## Partie spécifique — Énergies et Environnement

L’étude s’appuie sur les documents techniques DTS1 à DTS9 et les documents réponses DRS1 à DRS3.

## Partie A — Comment ramener en gare les usagers lors d’une défaillance sur le système motorisé principal d’entraînement du câble tracteur ou d’un défaut d’alimentation en énergie électrique ?

Suivez les chemins mécanique et électrique du câble tracteur. La redondance apporte un chemin de remplacement lorsque l’entraînement ou sa source est indisponible.

### QA.1

> [!INDICATION]
> Dans le DTS1, lisez chaque ligne avec le repère de la poulie et les repères des moteurs. Pour L0, relevez les configurations expressément autorisées.

#### Solution

D’après le DTS1, les entraînements possibles sont les suivants.

| Mode | Moteurs entraînant le câble tracteur |
| --- | --- |
| L0, mode principal | **M1 seul, M2 seul ou M1 et M2 ensemble** à puissance réduite, en entraînement direct. |
| L1, secours | **M11 et M12**, motoréducteurs associés à la poulie motrice n° 1. |
| L2, secours | **M21 et M22**, motoréducteurs associés à la poulie motrice n° 2. |

### QA.2

> [!INDICATION]
> Dans le DTS2, partez des étiquettes « Source d’énergie » et suivez les lignes jusqu’aux branches des entraînements. Repérez aussi à quel mode chaque groupe électrogène est relié.

#### Solution

Les quatre sources identifiées sur le DTS2 sont **l’arrivée Enedis 1**, principale, **l’arrivée Enedis 2**, de secours, **le groupe électrogène GE1** et **le groupe électrogène GE2**. Les arrivées Enedis peuvent alimenter les entraînements via leurs transformateurs. GE1 est dédié au secours L1 et GE2 au secours L2.

> [!METHODE]
> Les arrivées et les groupes mettent l’énergie électrique à disposition. Les transformateurs adaptent la tension entre la source et les tableaux, d’où l’intérêt de remonter le schéma jusqu’à l’origine de l’alimentation.

### QA.3

> [!INDICATION]
> Sur le DTS2, associez chaque disjoncteur d’arrivée à sa source et chaque groupe de départs à son moteur.

> [!INDICATION]
> Pour chaque scénario, dessinez mentalement le seul trajet voulu entre la source et les variateurs. Vérifiez le verrouillage des arrivées.

#### Solution

Dans le DTS2, on ferme le disjoncteur de l’arrivée retenue ainsi que les disjoncteurs des modules variateurs des moteurs utilisés. Le verrouillage mécanique empêche la fermeture simultanée des deux disjoncteurs d’arrivée.

| Configuration représentée sur le DRS1 | DIS1_1 | DIS2_1 | DIS1 à DIS4 | DIS5 à DIS8 |
| --- | --- | --- | --- | --- |
| L0, M1 et M2 sur Enedis 1 | **Fermé** | **Ouvert** | Fermés | Fermés |
| L0, M1 seul sur Enedis 1 | **Fermé** | **Ouvert** | Fermés | Ouverts |
| L0, M2 seul sur Enedis 2 | **Ouvert** | **Fermé** | **Ouverts** | **Fermés** |

> [!METHODE]
> Un contact fermé assure la continuité électrique sur son trajet et un contact ouvert coupe ce trajet. Le verrouillage impose ici la sélection d’une seule arrivée. Les disjoncteurs de départ sélectionnent ensuite le ou les moteurs alimentés.

### QA.4

> [!INDICATION]
> Dans le DTS3, remontez des deux exigences opérationnelles portant sur la redondance jusqu’à leur « Besoin Service Attendu » commun.

#### Solution

La redondance répond au besoin de service attendu **« Assurer une continuité de service » (exigence 1.3 du DTS3)**. Les exigences 18 et 19 précisent la redondance de l’alimentation électrique et celle de la chaîne d’entraînement du câble tracteur.

> [!METHODE]
> Dans un diagramme d’exigences, le besoin de service décrit l’objectif pour les usagers. Les exigences opérationnelles précisent les fonctions à assurer pour atteindre cet objectif.

### QA.5

> [!INDICATION]
> Envisagez séparément une panne de l’entraînement principal et une perte d’alimentation. Pour chacune, identifiez le matériel qui permet de reprendre la fonction.

#### Solution

**La double redondance permet de ramener les passagers en gare.** Si un moteur principal est indisponible, l’autre peut assurer l’entraînement. Les motoréducteurs des modes L1 ou L2 offrent un autre entraînement à 1,5 m/s. Une autre arrivée Enedis peut relayer l’arrivée principale et, si les deux arrivées extérieures sont indisponibles, GE1 ou GE2 peut alimenter son mode de secours.

> [!METHODE]
> La redondance est vérifiée en associant à chaque panne envisagée un chemin d’entraînement et un chemin d’alimentation encore utilisables. En secours, le service visé est le retour des passagers en station à vitesse réduite.

## Partie B — Comment déterminer la valeur de la super-capacité de stockage de l’énergie électrique à embarquer dans la cabine ?

La cabine renouvelle sa réserve à chaque passage en gare. Le dimensionnement se fait donc sur le temps en ligne entre deux gares successives et sur le bilan des énergies à fournir.

### QB.1

> [!INDICATION]
> Suivez le transfert de l’arrivée en gare jusqu’aux équipements. Repérez quels nœuds du DRS2 ont la même tension.

> [!INDICATION]
> Identifiez le seul étage qui transforme la nature de la tension. Pour les autres étages, relevez le niveau de tension d’entrée et celui de sortie.

#### Solution

Les types de tension et les valeurs à porter sur le DRS2 sont les suivants.

| Bloc du DRS2 | Entrée | Sortie |
| --- | --- | --- |
| Redresseur en gare | **400 V AC** monophasé | **69 V DC** sur les rails, aux frotteurs et aux bornes de la super-capacité en charge |
| Régulateur de charge de la batterie | **69 V DC maximum** côté super-capacité | **27,2 V DC** sur le bus de charge de la batterie |
| Régulateur des équipements électroniques | **27,2 V DC** en mode normal, depuis ce bus | **24 V DC** régulés pour les équipements électroniques |

En mode normal, le bus à 27,2 V alimente aussi l’éclairage et la ventilation.

> [!METHODE]
> AC signifie alternatif et DC signifie continu. Le redresseur fournit du continu pour le stockage. Les deux régulateurs travaillent en continu et déterminent les niveaux disponibles pour la batterie et les équipements.

### QB.2

> [!INDICATION]
> Sélectionnez le schéma du DTS4 correspondant à la vitesse demandée. Comparez les durées des deux tronçons entre gares successives.

#### Solution

À 5 m/s, le DTS4 indique **400 s entre l’Oncopole et le CHU** et **186 s entre le CHU et UPS**. La durée la plus longue entre deux gares successives est donc **400 s**, soit 6 min 40 s, sur le tronçon Oncopole–CHU.

> [!METHODE]
> La super-capacité se recharge en gare. La durée à dimensionner correspond au tronçon le plus long sans apport d’énergie en ligne, ce qui explique la comparaison des tronçons successifs.

### QB.3

> [!INDICATION]
> Dans le DTS5, prenez les courants du mode normal. Repérez sous quelle tension chaque ligne est alimentée.

> [!INDICATION]
> Calculez d’abord la puissance de chaque groupe de récepteurs de même tension. Appliquez ensuite la durée maximale trouvée à la question précédente.

#### Solution

En mode normal, le DTS5 donne deux familles de récepteurs. La ventilation et l’éclairage sont alimentés sous 27,2 V. Le CRSE, le RMS, le client Wifi et l’automate sont alimentés sous 24 V. La puissance consommée est la somme des produits $UI$.

$$P_{\mathrm{rec}}=\bigl[27{,}2(8{,}75+1{,}9)+24(3{,}8+1{,}9)\bigr]\ \mathrm{W}$$

$$P_{\mathrm{rec}}=426{,}48\ \mathrm{W}$$

$$E_1=P_{\mathrm{rec}}\Delta t$$

$$E_1=426{,}48\times 400\ \mathrm{J}$$

$$\boxed{E_1\approx 170{,}6\ \mathrm{kJ}}$$

> [!PIEGE]
> Additionnez des puissances avant de multiplier par la durée. Le regroupement des courants est possible à tension commune. Les groupes consomment ici 289,68 W sous 27,2 V et 136,80 W sous 24 V. Le produit d’une puissance en watts par un temps en secondes donne des joules.

### QB.4

> [!INDICATION]
> Identifiez les deux services fournis simultanément par la super-capacité. Écrivez leurs énergies dans la même unité.

#### Solution

La super-capacité doit alimenter les récepteurs et recharger la batterie pendant le même trajet.

$$E_{\mathrm{totale}}=E_1+E_2$$

$$E_{\mathrm{totale}}=(170{,}592+6{,}74)\ \mathrm{kJ}$$

$$\boxed{E_{\mathrm{totale}}\approx 177{,}3\ \mathrm{kJ}}$$

### QB.5

> [!INDICATION]
> Lisez la capacité d’un module dans la nomenclature du DTS6. Suivez ses bornes et celles du second module pour identifier leur association.

> [!INDICATION]
> Choisissez ensuite la relation entre capacités qui correspond au montage du sujet.

#### Solution

Le DTS6 indique **130 F par super-condensateur**, pour une tension maximale de 69 V. Les deux modules sont **en parallèle** sur l’architecture de stockage de la cabine. Leurs capacités s’additionnent.

$$C_{\text{installée}}=C_1+C_2$$

$$\boxed{C_{\text{installée}}=260\ \mathrm{F}}$$

> [!METHODE]
> En parallèle, les modules sont chargés à la même tension et leurs charges stockées s’additionnent. En série, la même charge traverse les deux composants et la capacité équivalente se calcule à partir des inverses.

### QB.6

> [!INDICATION]
> Appliquez la garantie de capacité minimale aux modules installés. Comparez le résultat au besoin du bureau d’études.

#### Solution

En appliquant la garantie de 80 % aux deux modules, on obtient

$$C_{\mathrm{min}}=0{,}80\,C_{\text{installée}}$$

$$C_{\mathrm{min}}=0{,}80\times 260\ \mathrm{F}$$

$$\boxed{C_{\mathrm{min}}=208\ \mathrm{F}}$$

**Le choix est conforme.** La capacité minimale garantie sur dix ans est supérieure de 2 F aux 206 F requis.

> [!METHODE]
> Pour vérifier un dimensionnement en fin de période de garantie, on compare le besoin à la valeur minimale garantie. Ici, la dégradation admise est de 20 % et la marge garantie sur le besoin vaut 2 F.

## Partie C — Comment justifier le choix des batteries embarquées dans la cabine ?

Le mode Secours utilise le parc batteries. Il faut distinguer la tension de service en volts, la capacité en ampères-heures et la majoration de dimensionnement.

### QC.1

> [!INDICATION]
> Relevez les quatre courants correspondant au mode Secours. Exprimez la durée dans l’unité qui conduit directement à des Ah.

> [!INDICATION]
> Appliquez le sens d’arrondi demandé après le calcul de la quantité de charge.

#### Solution

Les courants moyens du mode Secours s’additionnent, puisqu’ils correspondent tous à une alimentation sous 24 V.

$$I_{\mathrm{secours}}=(25{,}8+1{,}2+3{,}8+1{,}9)\ \mathrm{A}$$

$$I_{\mathrm{secours}}=32{,}7\ \mathrm{A}$$

La durée de 1 h 45 min vaut 1,75 h.

$$Q_1=I_{\mathrm{secours}}\Delta t$$

$$Q_1=57{,}225\ \mathrm{Ah}$$

**À l’unité supérieure, il faut 58 Ah.**

> [!PIEGE]
> Pour convertir 1 h 45 min, ajoutez 45/60 h à une heure. Une capacité en Ah est une quantité de charge disponible. Pour exprimer l’énergie à tension constante, on la multiplierait par la tension.

### QC.2

> [!INDICATION]
> Additionnez la capacité retenue pour le secours et celle demandée pour la consommation pendant l’interruption du service.

#### Solution

La capacité nécessaire couvre le secours et la consommation lors de l’interruption de l’exploitation.

$$Q_{\mathrm{besoin}}=Q_1+Q_2$$

$$Q_{\mathrm{besoin}}=(58+9)\ \mathrm{Ah}$$

$$\boxed{Q_{\mathrm{besoin}}=67\ \mathrm{Ah}}$$

Le calcul utilise les 58 Ah arrondis à la question C.1 et les 9 Ah donnés dans l’énoncé.

> [!METHODE]
> Pendant l’interruption de 4 h 45 min, le client Wifi et l’automate restent alimentés pour permettre la commande à distance. Le produit de leur courant moyen de 1,9 A par 4,75 h retrouve environ 9 Ah.

### QC.3

> [!INDICATION]
> Dans la nomenclature du DTS6, relevez les données d’une batterie. Identifiez ensuite la tension d’alimentation demandée par les équipements en secours.

#### Solution

Le DTS6 donne **12 V DC et 125 Ah** pour chaque batterie LiFePO₄. Le montage **en série** additionne les deux tensions et fournit la tension nominale de 24 V nécessaire à la cabine en mode Secours.

$$U_{\mathrm{parc}}=U_1+U_2$$

$$\boxed{U_{\mathrm{parc}}=24\ \mathrm{V}}$$

### QC.4

> [!INDICATION]
> Demandez-vous quelle intensité traverse chacune des batteries du montage et pendant combien de temps ce courant peut circuler.

#### Solution

Les deux batteries identiques en série sont traversées par le même courant. Le parc fournit donc la même quantité de charge que chacune des batteries sur une décharge.

$$\boxed{Q_{\mathrm{parc}}=125\ \mathrm{Ah}}$$

> [!METHODE]
> À courant donné, chaque batterie en série se décharge au même rythme. Le montage apporte davantage d’énergie à tension plus élevée avec la même capacité en Ah qu’une batterie.

### QC.5

> [!INDICATION]
> Traduisez la majoration en coefficient multiplicateur. Appliquez ce coefficient au besoin, puis comparez avec la capacité du parc.

#### Solution

La majoration de 50 % conduit à une capacité minimale de

$$Q_{\text{majorée}}=1{,}50\,Q_{\mathrm{besoin}}$$

$$\boxed{Q_{\text{majorée}}=100{,}5\ \mathrm{Ah}}$$

**Le parc installé convient.** Ses 125 Ah dépassent de 24,5 Ah le besoin de 100,5 Ah après majoration.

> [!PIEGE]
> Une majoration de 50 % ajoute la moitié du besoin au besoin initial. La capacité minimale à viser représente donc 150 % de la valeur calculée en C.2.

## Partie D — Comment fournir l’alimentation en énergie électrique de l’éclairage de sécurité installé sur les cavaliers servant de balisage de câbles ?

Les données constructeur paramètrent le modèle du panneau, de la batterie et de la lampe. Les courbes de simulation servent ensuite à vérifier la recharge et l’autonomie.

### QD.1

> [!INDICATION]
> Associez les libellés du bloc PV à ceux du tableau du DTS8. Distinguez les grandeurs à vide, en court-circuit et au point de puissance maximale.

> [!INDICATION]
> Vérifiez que chaque coefficient de température correspond à la bonne grandeur et conservez son signe.

#### Solution

Les huit champs du bloc PV du DRS3 se remplissent avec les données du DTS8.

| Paramètre | Valeur |
| --- | --- |
| Puissance maximale | **50 W** |
| Nombre de cellules par module | **36** |
| Tension à vide $V_{\mathrm{oc}}$ | **21,8 V** |
| Courant de court-circuit $I_{\mathrm{sc}}$ | **3,20 A** |
| Tension au point de puissance maximale $V_{\mathrm{mp}}$ | **17,5 V** |
| Courant au point de puissance maximale $I_{\mathrm{mp}}$ | **2,90 A** |
| Coefficient de température de $V_{\mathrm{oc}}$ | **−0,36 %/°C** |
| Coefficient de température de $I_{\mathrm{sc}}$ | **+0,05 %/°C** |

> [!METHODE]
> La tension à vide se lit à courant nul. Le courant de court-circuit se lit à tension nulle. Le point de puissance maximale est caractérisé par une tension et un courant qui forment un couple de valeurs distinct des deux cas limites.

### QD.2

> [!INDICATION]
> Utilisez le DTS7 pour les caractéristiques nominales de la batterie du balisage. L’état de charge initial est un réglage donné dans la question.

#### Solution

Le bloc batterie du DRS3 est de type **plomb-acide**. Le DTS7 donne une **tension nominale de 12 V** et une **capacité nominale de 32 Ah**. On saisit **100 %** pour l’état de charge initial, conformément à l’énoncé. Le temps de réponse affiché sur le DRS3 vaut 30 s.

> [!METHODE]
> Le SOC représente le niveau de charge rapporté à la capacité de la batterie. Un SOC de 100 % indique que la simulation démarre avec la totalité de la charge disponible dans le modèle.

### QD.3

> [!INDICATION]
> Isolez la résistance dans la loi d’Ohm. Prenez la tension et le courant nominaux indiqués pour la lampe allumée et convertissez le courant en ampères.

#### Solution

La lampe allumée est modélisée au point nominal, sous 12 V avec un courant de 250 mA, soit 0,250 A.

$$R=\frac{U}{I}$$

$$R=\frac{12}{0{,}250}\ \Omega$$

$$\boxed{R=48\ \Omega}$$

On renseigne **48 Ω** dans le champ « Resistance » du bloc de type R.

> [!METHODE]
> Le modèle résistif est choisi pour reproduire le fonctionnement nominal de la lampe. Avec la résistance trouvée, le calcul $P=U^2/R$ redonne 3 W sous 12 V.

### QD.4

> [!INDICATION]
> Dans le DTS9, sélectionnez la courbe de SOC. Comparez ses deux extrémités sur l’intervalle de vingt-quatre heures.

#### Solution

Sur la courbe du DTS9, le SOC est de **100 % à 16 h au début de la simulation** et de **100 % à 16 h le lendemain**, en fin de simulation. **Le kit solaire rétablit la charge consommée pendant la nuit**, pour la journée de janvier simulée. Le bilan quotidien demandé est donc satisfait.

> [!METHODE]
> Comparer les états de charge au même point du cycle journalier permet de vérifier que la recharge solaire compense la consommation nocturne. À titre de repère, la courbe rejoint le plateau à pleine charge au cours de la matinée.

### QD.5

> [!INDICATION]
> Utilisez la courbe du courant de la lampe pour délimiter l’intervalle d’allumage et reportez ces deux instants sur la courbe du SOC.

> [!INDICATION]
> Estimez la baisse de charge pendant cet intervalle. Projetez la même dépense sur six nuits successives à partir d’une batterie chargée.

#### Solution

Le courant de la lampe repère son intervalle d’allumage, d’environ 16 h 45 à 7 h 20 le lendemain. Sur ce même intervalle, le SOC passe de **100 % à environ 89 %**.

$$\Delta\mathrm{SOC}=\mathrm{SOC}_{\text{début}}-\mathrm{SOC}_{\mathrm{fin}}$$

Le SOC diminue d’environ **11 points**, soit 11 % de la capacité totale. En prenant six nuits comparables et une batterie initialement pleine, même sans recharge, la décharge cumulée est estimée à $6\times 11$, soit **66 % de la capacité**. Il reste environ 34 %. **L’autonomie minimale de six jours est satisfaite dans ces conditions.**

> [!METHODE]
> L’autonomie sur la réserve et le bilan d’une journée répondent à deux vérifications. La question D.4 utilise la recharge diurne. La question D.5 cumule la décharge nocturne en supposant six nuits comparables et une recharge nulle.

## Bilan

- **Lire une exigence et conclure sur le service.** Pour Q1.2, Q3.1 et Q5.5, associez chaque exigence à la donnée qui permet de la vérifier. Un verdict de conformité doit identifier la valeur mesurée, le seuil et le cas de fonctionnement correspondant.
- **Suivre les conversions d’énergie.** Pour Q2.2 à Q2.9, repérez l’entrée et la sortie de chaque bloc, multipliez les rendements en cascade et gardez les unités cohérentes. En rotation, la puissance s’obtient en multipliant le couple par la vitesse angulaire. Une durée en heures multiplie les kW pour donner les kWh.
- **Modéliser une mesure puis vérifier un seuil.** Q4.3 à Q4.6 enchaînent trigonométrie, changement d’échelle et comparaison en pixels. Le même raisonnement s’applique à un autre champ de caméra en recalculant la longueur couverte par pixel.
- **Traduire une règle en commande.** Q5.3 et Q5.4 lient une description textuelle, une table de vérité et un algorigramme. Pour vous vérifier, partez d’une combinaison d’entrées et retrouvez les mêmes sorties dans les trois représentations.
- **Dimensionner les réserves d’énergie.** En partie B, l’énergie combine les puissances sous plusieurs tensions et se compare aux besoins du trajet le plus long. En partie C, la capacité en Ah vient du courant moyen multiplié par le temps en heures. Retenez le rôle du montage en parallèle pour les super-condensateurs et celui du montage en série pour les batteries.
- **Vérifier deux aspects de l’autonomie solaire.** QD.4 examine le retour à l’état de charge de départ à la fin du cycle simulé. QD.5 examine la fraction de charge utilisée par nuit et la réserve nécessaire pour plusieurs nuits comparables.
