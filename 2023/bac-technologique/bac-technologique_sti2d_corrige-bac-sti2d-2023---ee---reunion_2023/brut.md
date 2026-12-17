# Bac technologique STI2D — Le Trambus du Pays Basque · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/09cf2218f59ae4a7ead262ff5996c74a6351c1ee#diff-f2478cd85bcf9367d005af7d755c0511815af27cf71cbd6f428cd3d24b04d8ff) |

## Présentation du sujet

Le **Trambus du Pays Basque** relie Bayonne, Anglet et Biarritz par deux lignes de bus électriques. Peut-il réduire la circulation automobile et assurer tous les trajets du vendredi avec les seules batteries qui tiennent sur le toit ?

L’épreuve de 4 h comprend une partie commune de 2 h 30 (12 points) et une partie spécifique **Énergies et environnement** de 1 h 30 (8 points). La première étudie les besoins de mobilité, les émissions, les coûts et les conditions d’exploitation. La seconde vérifie la puissance de traction, l’effet du freinage sur l’autonomie et les caractéristiques de la station de recharge.

**Repérage des questions.** Le PDF fourni est la correction de la session 2022 (code 22-2D2IDEEME2C). Les réponses ci-dessous suivent ses repères. L’énoncé de La Réunion 2023 (code 23-2D2IDEELR1) porte sur le même cas d’étude. Il donne les repères QA.1 et QB.1 pour les travaux du DRS1 et du DRS2. Le tableau indique les différences entre les deux documents.

| Travail | Énoncé Réunion 2023 | Présent corrigé |
|---|---|---|
| Poids de la borne | Q5.2 | Q5.3 |
| Bras de levier | Q5.3 | Q5.4 |
| Liaison avec le sol | Q5.4 | Q5.5 |
| Réseau embarqué | Seul le plan DT7 est fourni | Q6.1 à Q6.4 |
| Synthèse sur le développement durable | Q6.1 | Q7.1 |

## Partie commune — Le Trambus du Pays Basque

L’étude porte sur l’intérêt du projet pour l’agglomération et sur les moyens techniques nécessaires au service quotidien.

## Partie 1 — Le Trambus est-il pertinent d’un point de vue sociétal ?

### Q1.1

#### Solution

Sans nouvelle offre de transport, le DT1 prévoit **30 % de voitures supplémentaires en dix ans**. Les voies risquent de saturer, en particulier l’été lorsque la population présente augmente fortement.

Le Trambus doit limiter les embouteillages, le bruit et la pollution. Il doit offrir une **alternative fiable et à coût maîtrisé**, même aux heures de pointe et en haute saison, et favoriser la complémentarité du bus, du vélo et de la marche.

### Q1.2

#### Solution

Pendant la première quinzaine d’août, le DT1 recense 365 274 personnes dans l’agglomération contre 160 000 hors saison. L’augmentation et son taux valent

$$
\begin{aligned}
\Delta N &= N_{\text{août}}-N_{\text{hors saison}} \\
&= 365\,274-160\,000 \\
&= \boxed{205\,274\ \text{personnes}} \\
t &= \frac{\Delta N}{N_{\text{hors saison}}} \\
&\approx \boxed{128{,}3\,\%}
\end{aligned}
$$

D’après le DT1, **81 % des touristes viennent en voiture**. C’est le mode d’arrivée majoritaire.

### Q1.3

#### Solution

Sur le DR1, je place le quatrième parc **à l’entrée sud-ouest de l’agglomération, près de la gare de Biarritz**, sur l’axe venant de Saint-Jean-de-Luz par Guéthary et Bidart. Le DT1 y indique le flux le plus important, de l’ordre de **30 000 véhicules par jour**.

Les trois parcs entourés sur le DR1 desservent des flux d’environ 15 000 véhicules par jour chacun. Tarnos Mairie capte les arrivées du nord, Navarre celles du nord-est et Harguin celles du sud, près de Bassussarry. Le quatrième permet aux automobilistes du sud-ouest de rejoindre le Trambus avant de traverser le centre.

### Q1.4

#### Solution

**Le projet est pertinent sur le plan sociétal.** Alors que la population fait plus que doubler début août et que la voiture domine les arrivées, les parcs relais donnent aux usagers la possibilité de terminer leur trajet en bus. Ce report peut réduire l’encombrement des centres et les nuisances subies par les riverains.

## Partie 2 — Le Trambus en agglomération est-il pertinent d’un point de vue écologique ?

### Q2.1

#### Solution

Avec 200 km par jour pendant douze années de 365 jours, la distance parcourue par un bus est

$$
\begin{aligned}
D &= d_{\text{jour}}\times n_{\text{jours par an}}\times n_{\text{années}} \\
&= 200\times365\times12\ \mathrm{km} \\
&= \boxed{876\,000\ \mathrm{km}}
\end{aligned}
$$

### Q2.2

#### Solution

Pour le diesel, le DT2 donne **1 544 g CO₂e par kilomètre**. En notant $f_{\text{D}}$ ce facteur en grammes par kilomètre, la masse en tonnes vaut

$$
\begin{aligned}
M_{\text{D}} &= \frac{f_{\text{D}}D}{10^6} \\
&= \frac{1\,544\times876\,000}{10^6}\ \mathrm{t\ CO_2e} \\
&\approx \boxed{1\,352{,}5\ \mathrm{t\ CO_2e}}
\end{aligned}
$$

### Q2.3

#### Solution

Pour le véhicule électrique à batteries (VEB), le DT2 donne **244 g CO₂e par kilomètre**. Sur la même durée de vie,

$$
\begin{aligned}
M_{\text{VEB}} &= \frac{f_{\text{VEB}}D}{10^6} \\
&= \frac{244\times876\,000}{10^6}\ \mathrm{t\ CO_2e} \\
&\approx \boxed{213{,}7\ \mathrm{t\ CO_2e}}
\end{aligned}
$$

### Q2.4

#### Solution

Pour un bus remplacé, la masse d’émissions évitées sur douze ans est

$$
\begin{aligned}
\Delta M &= \frac{(f_{\text{D}}-f_{\text{VEB}})D}{10^6} \\
&= \frac{(1\,544-244)\times876\,000}{10^6}\ \mathrm{t\ CO_2e} \\
&= \boxed{1\,138{,}8\ \mathrm{t\ CO_2e}}
\end{aligned}
$$

Le passage à l’électrique évite donc environ **1 139 tonnes de CO₂e par bus**. L’économie de 1 300 g CO₂e par kilomètre représente environ **84 %** des 1 544 g CO₂e par kilomètre du diesel.

### Q2.5

#### Solution

En circulation, le VEB ne rejette pas de CO₂ à l’échappement. Sa motorisation est plus silencieuse et améliore le confort. La baisse des nuisances sonores et de la pollution locale réduit aussi les coûts associés pour la collectivité.

**Le choix électrique est écologiquement pertinent** dans les conditions du DT2. Même en intégrant la fabrication et la fourniture d’électricité, le bilan sur douze ans est inférieur d’environ 84 % à celui du diesel.

## Partie 3 — Le Trambus est-il la meilleure solution d’un point de vue économique ?

### Q3.1

#### Solution

Avec huit millions de voyageurs par an, la moyenne quotidienne est

$$
\begin{aligned}
N_{\text{jour}} &= \frac{N_{\text{an}}}{365} \\
&= \frac{8\,000\,000}{365} \\
&\approx \boxed{21\,918\ \text{voyageurs par jour}}
\end{aligned}
$$

Sur le DR2, placer cette abscisse entre 18 000 et 36 000, à un peu plus d’un cinquième de l’intervalle depuis 18 000.

### Q3.2

#### Solution

À l’abscisse 21 918, la verticale coupe la courbe orange du **tramway vers 3,40 € par voyageur** et la courbe bleue du **Trambus vers 2,90 € par voyageur**. Ce sont des lectures approchées du DR2.

### Q3.3

#### Solution

Pour l’agglomération, l’économie par voyageur, exprimée en euros, vaut

$$
\begin{aligned}
\Delta c &= c_{\text{tramway}}-c_{\text{Trambus}} \\
&\approx 3{,}40-2{,}90 \\
&\approx \boxed{0{,}50}
\end{aligned}
$$

À la fréquentation prévue, **le Trambus coûte environ 0,50 € de moins par voyageur que le tramway**.

## Partie 4 — Les apports d’énergie électrique sont-ils suffisants pour que les véhicules puissent effectuer les trajets aller-retour quotidiens ?

### Q4.1

#### Solution

Pour un intervalle régulier, on divise la durée de la plage par le temps entre deux départs. Le vendredi, le DT4 donne le décompte suivant depuis un terminus.

| Plage | Durée (min) | Intervalle (min) | Départs |
|---|---:|---:|---:|
| 6 h à 7 h | 60 | 20 | 3 |
| 7 h à 19 h | 720 | 15 | 48 |
| 19 h à minuit | 300 | 30 | 10 |

On ne compte pas de départ à minuit. À chaque aller correspond un retour.

$$
\begin{aligned}
N_{\text{AR}} &= 3+48+10 \\
&= \boxed{61}
\end{aligned}
$$

L’ensemble des véhicules assure donc **61 allers-retours le vendredi**.

### Q4.2

#### Solution

Le nombre moyen d’allers-retours par véhicule vaut

$$
\begin{aligned}
\overline n &= \frac{N_{\text{AR}}}{N_{\text{bus}}} \\
&= \frac{61}{8} \\
&= 7{,}625
\end{aligned}
$$

L’arrondi supérieur fixe la journée de référence à **8 allers-retours par bus**, soit 16 trajets de 13,3 km. La distance quotidienne atteint environ **213 km**.

$$
\begin{aligned}
d_{\text{jour}} &= 2n\,d_{\text{trajet}} \\
&= 2\times8\times13{,}3\ \mathrm{km} \\
&= \boxed{212{,}8\ \mathrm{km}}
\end{aligned}
$$

### Q4.3

#### Solution

À pleine charge et au-dessus de 35 °C, le DT5 indique 3,7 kWh par kilomètre. Pour les 200 km retenus dans la suite de l’étude, le besoin sans recharge est

$$
\begin{aligned}
E_{\text{jour}} &= c\,d \\
&= 3{,}7\times200\ \mathrm{kWh} \\
&= \boxed{740\ \mathrm{kWh}}
\end{aligned}
$$

### Q4.4

#### Solution

Chaque batterie stocke 50 kWh. Le rapport du besoin à l’énergie unitaire vaut

$$
\begin{aligned}
\frac{E_{\text{jour}}}{E_{\text{unitaire}}} &= \frac{740}{50} \\
&= 14{,}8
\end{aligned}
$$

Il faut donc **15 batteries**, qui stockeraient 750 kWh.

### Q4.5

#### Solution

Sur la vue de dessus du DT6, le grand côté du gabarit occupe la largeur utile de la zone 5. On peut juxtaposer **trois batteries au maximum** le long du bus. La zone représente un peu plus de trois fois l’aire d’un gabarit et moins de quatre fois. Une quatrième batterie ne peut donc pas y tenir.

$$
\begin{aligned}
E_{\max} &= n_{\max} E_{\text{unitaire}} \\
&= 3\times50\ \mathrm{kWh} \\
&= \boxed{150\ \mathrm{kWh}}
\end{aligned}
$$

Les 15 batteries nécessaires pour rouler sans recharge ne tiennent pas sur le toit. **Il faut recharger en cours de journée**, d’où le biberonnage aux terminus.

### Q4.6

#### Solution

À puissance constante pendant cinq minutes, la borne apporte

$$
\begin{aligned}
E_{\text{recharge}} &= P_{\text{borne}}\,\Delta t \\
&= 500\times\frac{5}{60}\ \mathrm{kWh} \\
&\approx \boxed{41{,}7\ \mathrm{kWh}}
\end{aligned}
$$

Un trajet exige 47 kWh. **La recharge laisse un déficit d’environ 5,3 kWh** par trajet suivi d’un arrêt.

### Q4.7

#### Solution

Le véhicule part avec 150 kWh. À la fin du seizième trajet, il n’a bénéficié que de quinze recharges. En gardant la valeur non arrondie de Q4.6, le stock à cette dernière arrivée vaut

$$
\begin{aligned}
E_{\text{arrivée}} &= E_0-16E_{\text{trajet}}+15E_{\text{recharge}} \\
&= \left(150-16\times47+15\times\frac{125}{3}\right)\mathrm{kWh} \\
&= \boxed{23\ \mathrm{kWh}}
\end{aligned}
$$

Après la dernière recharge au terminus, il reste

$$
\begin{aligned}
E_{\text{fin}} &= E_{\text{arrivée}}+E_{\text{recharge}} \\
&= \left(23+\frac{125}{3}\right)\mathrm{kWh} \\
&\approx \boxed{64{,}7\ \mathrm{kWh}}
\end{aligned}
$$

Avec l’arrondi de 41,7 kWh à chaque recharge, les seize trajets, recharges comprises, prélèvent 84,8 kWh sur la réserve initiale. On retrouve alors **23,5 kWh avant** et **65,2 kWh après** le dernier biberonnage.

### Q4.8

#### Solution

Chaque recharge apporte moins d’énergie qu’un trajet n’en consomme. Les stocks à l’arrivée diminuent donc d’un terminus au suivant. Le minimum, atteint à la seizième arrivée, reste positif avec **23 kWh**. **Les huit allers-retours sont réalisables** avec les recharges prévues.

## Partie 5 — Le design de la borne suffit-il à sa propre stabilité ?

### Q5.1

#### Solution

Sur le DR3 annoté, on lit une abscisse de 1 830 mm et une ordonnée de 2 050 mm. L’intersection des deux lignes de projection désigne **le point $G_1$ comme centre de gravité de la borne**. L’ordonnée de 2 090 mm indiquée dans l’énoncé de 2023 conduit au même choix.

### Q5.3

#### Solution

L’enveloppe de 144 kg et les éléments internes de 120 kg donnent une masse totale de 264 kg. Le poids vaut

$$
\begin{aligned}
P &= (m_{\text{enveloppe}}+m_{\text{intérieur}})\,g \\
&= (144+120)\times9{,}81\ \mathrm{N} \\
&= \boxed{2\,589{,}84\ \mathrm{N}}
\end{aligned}
$$

On retient **2 590 N** pour la représentation. À raison de 500 N par centimètre, la longueur à tracer est

$$
\begin{aligned}
\ell &= \frac{P}{500\ \mathrm{N/cm}} \\
&\approx \boxed{5{,}2\ \mathrm{cm}}
\end{aligned}
$$

Sur le DR3, tracer **depuis $G_1$ une flèche verticale vers le bas**, de cette longueur, et la nommer $\vec P$.

### Q5.4

#### Solution

Le bras de levier du poids par rapport à $A$ est la différence des abscisses de la fixation et du centre de gravité.

$$
\begin{aligned}
d &= \lvert x_A-x_G\rvert \\
&= (2\,500-1\,830)\ \mathrm{mm} \\
&= \boxed{670\ \mathrm{mm}}
\end{aligned}
$$

Sur le DR3, tracer depuis $G_1$ une **cote horizontale à double flèche** jusqu’à la verticale en pointillés passant par $A$. L’inscription portée sur la cote est « 670 mm ».

### Q5.5

#### Solution

Le poids agit à gauche de la verticale de $A$. Son moment en ce point a pour valeur absolue

$$
\begin{aligned}
\lvert M_A(\vec P)\rvert &= P\,d \\
&= 2\,589{,}84\times0{,}670\ \mathrm{N\,m} \\
&\approx \boxed{1{,}74\ \mathrm{kN\,m}}
\end{aligned}
$$

Le sol doit exercer une force verticale ascendante et un moment opposé à celui du poids. **Une liaison encastrement réalisée par ancrage dans une fondation** permet cet équilibre.

## Partie 6 — Le réseau informatique du Trambus

### Q6.1

#### Solution

Le DT7 identifie **quatre équipements embarqués ayant une adresse IPv4**.

| Équipement | Adresse IPv4 |
|---|---|
| Modem Wi-Fi | 192.168.16.1 |
| Ordinateur de bord | 192.168.16.2 |
| Badgeuse | 192.168.16.9 |
| Afficheur | 192.168.16.10 |

### Q6.2

#### Solution

Le préfixe /24 fixe les trois premiers octets et laisse le dernier pour les hôtes. Le **masque est 255.255.255.0**. En annulant le dernier octet de l’adresse du modem, on obtient le **réseau 192.168.16.0/24**.

### Q6.3

#### Solution

Avec huit bits d’hôte, on dispose de 256 adresses. L’adresse du réseau 192.168.16.0 et l’adresse de diffusion 192.168.16.255 sont réservées. Il reste 254 adresses d’hôte, dont quatre sont déjà attribuées.

$$
\begin{aligned}
N_{\text{libres}} &= 2^{32-24}-2-N_{\text{équipements}} \\
&= 256-2-4 \\
&= \boxed{250}
\end{aligned}
$$

### Q6.4

#### Solution

À pleine charge, le bus transporte 155 passagers. À raison d’un appareil par personne, les 250 adresses libres permettent **d’attribuer une adresse à chaque passager**. La réserve est de

$$
\begin{aligned}
N_{\text{réserve}} &= N_{\text{libres}}-N_{\text{passagers}} \\
&= 250-155 \\
&= \boxed{95\ \text{adresses}}
\end{aligned}
$$

## Partie 7 — Le Trambus s’inscrit-il dans une démarche de développement durable ?

### Q7.1

#### Solution

Le Trambus permet aux voyageurs de laisser leur voiture en périphérie et de poursuivre en transport collectif. Il peut ainsi limiter les encombrements. Sa motorisation réduit le bruit et supprime les rejets directs de CO₂ en circulation. Sur douze ans, chaque bus électrique évite environ **1 139 t de CO₂e** par rapport au diesel. À la fréquentation visée, il coûte aussi à l’agglomération environ **0,50 € de moins par voyageur** que le tramway.

Grâce au biberonnage, **trois batteries suffisent au lieu des quinze nécessaires sans recharge en ligne**. Cela réduit la quantité de batteries à fabriquer et la masse à déplacer, donc l’énergie nécessaire aux accélérations. Avec les recharges prévues et une conduite souple, les huit allers-retours sont assurés. **Le projet répond ainsi aux enjeux sociaux, environnementaux et économiques étudiés.**

## Enseignement spécifique — Énergies et environnement

Sur la ligne T2, le moteur doit assurer la montée à pleine charge et les stations de recharge doivent permettre aux véhicules de poursuivre leur service.

## Partie A — La puissance du moteur est-elle suffisante pour déplacer le véhicule dans les conditions les plus sévères ?

### QA.1

#### Solution

Sur le DRS1, repasser les flèches horizontales dans le sens de la traction.

| Couleur | Énergie transférée | Liaisons à repasser |
|---|---|---|
| **Rouge** | Électrique | Batteries → variateur → entrée du moteur |
| **Vert** | Mécanique | Sortie du moteur → boîte à vitesses → essieux et roues → déplacement du véhicule |

**Le moteur réalise la conversion électromécanique.**

### QA.2

#### Solution

En sortie du moteur, la puissance utile est de 240 kW. La boîte à vitesses transmet 90 % de cette puissance, puis les essieux et roues en transmettent 94 %.

$$
\begin{aligned}
P_{\text{roues}} &= P_{\text{utile moteur}}\,\eta_{\text{boîte}}\,\eta_{\text{essieux}} \\
&= 240\times0{,}90\times0{,}94\ \mathrm{kW} \\
&= \boxed{203{,}04\ \mathrm{kW}}
\end{aligned}
$$

Inscrire **203 kW** sur la flèche de sortie des roues du DRS1.

### QA.3

#### Solution

Avec les rendements de 95 % pour le moteur et de 98 % pour le variateur, on obtient

$$
\begin{aligned}
P_{\text{abs moteur}} &= \frac{P_{\text{utile moteur}}}{\eta_{\text{moteur}}} \\
&= \frac{240}{0{,}95}\ \mathrm{kW} \\
&\approx \boxed{252{,}6\ \mathrm{kW}} \\
P_{\text{batt}} &= \frac{P_{\text{utile moteur}}}{\eta_{\text{moteur}}\eta_{\text{variateur}}} \\
&= \frac{240}{0{,}95\times0{,}98}\ \mathrm{kW} \\
&\approx \boxed{257{,}8\ \mathrm{kW}}
\end{aligned}
$$

Sur le DRS1, inscrire **252,6 kW entre le variateur et le moteur** et **environ 258 kW entre les batteries et le variateur**.

### QA.4

#### Solution

À pleine charge, la force de traction de 53 150 N est dirigée dans le sens du déplacement. À la vitesse de 12 km/h, la puissance à développer aux roues est

$$
\begin{aligned}
P_{\text{roue max}} &= F_{\text{traction}}\,v \\
&= 53\,150\times\frac{12}{3{,}6}\ \mathrm{W} \\
&\approx \boxed{177{,}2\ \mathrm{kW}}
\end{aligned}
$$

### QA.5

#### Solution

Les roues peuvent fournir environ 203 kW pour un besoin de 177,2 kW. La marge, calculée avant arrondi des puissances, vaut

$$
\begin{aligned}
\Delta P &= P_{\text{roues}}-P_{\text{roue max}} \\
&\approx \boxed{25{,}9\ \mathrm{kW}}
\end{aligned}
$$

**La puissance du moteur est suffisante** pour atteindre 12 km/h en côte de 18 % à pleine charge dans les hypothèses de l’étude.

## Partie B — Les caractéristiques des batteries sélectionnées admettent-elles une conduite saccadée dans les conditions les plus sévères ?

### QB.1

#### Solution

Le DRS2 se complète à partir des performances données dans le DTS1.

| Technologie | Avantages | Inconvénients |
|---|---|---|
| Plomb-acide | Faible autodécharge, 5 % par mois | Faible énergie massique, 30 à 50 Wh/kg. Pointe de 700 W/kg et durée de vie de 400 à 1 200 cycles. |
| Lithium-ion | Énergie massique élevée, 150 à 190 Wh/kg. Puissance de pointe intermédiaire, 1 500 W/kg. | 500 à 1 000 cycles seulement. Autodécharge de 10 % par mois. |
| Lithium-titanate | Forte puissance de pointe, 3 000 W/kg. Jusqu’à 30 000 cycles. | Énergie massique de 80 Wh/kg, inférieure à celle du lithium-ion. Autodécharge de 10 % par mois. |

### QB.2

#### Solution

Les recharges partielles sont fréquentes et durent chacune cinq minutes au terminus. D’après le DTS1, les accumulateurs **lithium-titanate** acceptent de forts courants de charge et des recharges rapides en moins de six minutes. Ils supportent jusqu’à **30 000 cycles de charge et de décharge**. Ces propriétés conviennent au biberonnage répété malgré une énergie massique inférieure à celle du lithium-ion.

### QB.3

#### Solution

Les quatre phases à reporter sur le DRS3 sont les suivantes.

| Phase | Action du bus | Indice sur le DTS3 |
|---|---|---|
| 1 | **Arrêt en station** | Vitesse et courant de traction nuls |
| 2 | **Accélération** | Vitesse croissante et courant positif important |
| 3 | **Déplacement à vitesse constante** | Vitesse en plateau, courant positif plus faible |
| 4 | **Décélération avec récupération d’énergie** | Vitesse décroissante, courant négatif et retour d’énergie vers les batteries |

Le cycle se termine par un nouvel arrêt en phase 1.

### QB.4

#### Solution

Les trois essieux supportent l’intégralité de la masse du véhicule chargé. Le DTS2 donne

$$
\begin{aligned}
m_{\max} &= m_{\text{avant}}+m_{\text{milieu}}+m_{\text{arrière}} \\
&= (8\,200+10\,000+13\,000)\ \mathrm{kg} \\
&= \boxed{31\,200\ \mathrm{kg}}
\end{aligned}
$$

### QB.5

#### Solution

À l’arrêt, l’énergie cinétique est nulle. L’énergie disponible lors de la décélération est donc l’énergie cinétique initiale.

$$
\begin{aligned}
E_{\text{c}} &= \frac{1}{2}m_{\max}v^2 \\
&= \frac{1}{2}\times31\,200\times\left(\frac{50}{3{,}6}\right)^2\ \mathrm{J} \\
&\approx \boxed{3{,}01\times10^6\ \mathrm{J}}
\end{aligned}
$$

Un wattheure vaut 3 600 joules. La conversion donne

$$
\begin{aligned}
E_{\text{c}}\ (\mathrm{Wh}) &= \frac{E_{\text{c}}\ (\mathrm{J})}{3\,600} \\
&\approx \boxed{836\ \mathrm{Wh}}
\end{aligned}
$$

### QB.6

#### Solution

En conduite souple, 93 % des 836 Wh de QB.5 passent dans la chaîne de puissance. Celle-ci restitue aux batteries 78 % de l’énergie reçue.

$$
\begin{aligned}
E_{\text{c, souple}} &= f_{\text{souple}}E_{\text{c}} \\
&= 0{,}93\times836\ \mathrm{Wh} \\
&\approx \boxed{777{,}5\ \mathrm{Wh}} \\
E_{\text{bat, souple}} &= \eta_{\text{global}}E_{\text{c, souple}} \\
&= 0{,}78\times0{,}93\times836\ \mathrm{Wh} \\
&\approx \boxed{606{,}4\ \mathrm{Wh}}
\end{aligned}
$$

### QB.7

#### Solution

En conduite saccadée, seuls 30 % de l’énergie cinétique atteignent la chaîne de puissance. Le rendement de récupération reste de 78 %.

$$
\begin{aligned}
E_{\text{c, saccadée}} &= f_{\text{saccadée}}E_{\text{c}} \\
&= 0{,}30\times836\ \mathrm{Wh} \\
&= \boxed{250{,}8\ \mathrm{Wh}} \\
E_{\text{bat, saccadée}} &= \eta_{\text{global}}E_{\text{c, saccadée}} \\
&= 0{,}78\times250{,}8\ \mathrm{Wh} \\
&\approx \boxed{195{,}6\ \mathrm{Wh}}
\end{aligned}
$$

### QB.8

#### Solution

En conduite souple, les batteries ont finalement fourni 47 kWh après avoir récupéré 14 kWh. L’énergie de traction délivrée avant récupération vaut donc

$$
\begin{aligned}
E_{\text{traction}} &= E_{\text{trajet, souple}}+E_{\text{récup, souple}} \\
&= (47+14)\ \mathrm{kWh} \\
&= \boxed{61\ \mathrm{kWh}}
\end{aligned}
$$

Sur le premier tracé du DRS4, inscrire **61 kWh au sommet**, **14 kWh sur la baisse** et **47 kWh à l’arrivée**.

### QB.9

#### Solution

L’énergie de traction reste de 61 kWh. En conduite saccadée, les batteries ne récupèrent que 4,6 kWh.

$$
\begin{aligned}
E_{\text{trajet, saccadée}} &= E_{\text{traction}}-E_{\text{récup, saccadée}} \\
&= (61-4{,}6)\ \mathrm{kWh} \\
&= \boxed{56{,}4\ \mathrm{kWh}}
\end{aligned}
$$

Sur le deuxième tracé du DRS4, inscrire **61 kWh au sommet**, **4,6 kWh sur la baisse** et **56,4 kWh à l’arrivée**.

### QB.10

#### Solution

**Les seize trajets ne sont pas réalisables en conduite saccadée avec des recharges de 42 kWh.** Chaque trajet suivi d’une recharge diminue le stock de

$$
\begin{aligned}
d &= E_{\text{trajet}}-E_{\text{recharge}} \\
&= (56{,}4-42)\ \mathrm{kWh} \\
&= 14{,}4\ \mathrm{kWh}
\end{aligned}
$$

Avant le trajet de rang $n$, le stock est

$$
\begin{aligned}
E_{\text{départ}}(n) &= E_0-(n-1)d \\
&= \bigl(150-(n-1)\times14{,}4\bigr)\ \mathrm{kWh}
\end{aligned}
$$

Le septième départ se fait avec 63,6 kWh, de quoi fournir les 61 kWh bruts de traction même avant toute récupération. Il reste 7,2 kWh à l’arrivée, puis 49,2 kWh après recharge. Ce stock est inférieur aux 56,4 kWh nets nécessaires au huitième trajet. **Le bus peut donc achever sept trajets.** Diviser la réserve de départ par le seul déficit net de 14,4 kWh donnerait dix trajets entiers, en comptant à tort des recharges que le bus ne peut plus atteindre.

Pour maintenir la conduite saccadée, on peut allonger les arrêts. Les quinze recharges utiles doivent compléter les 150 kWh initiaux. Le bilan à la dernière arrivée impose le seuil d’apport suivant par arrêt

$$
\begin{aligned}
E_{\text{seuil}} &= \frac{16E_{\text{trajet}}-E_0}{15} \\
&= \frac{16\times56{,}4-150}{15}\ \mathrm{kWh} \\
&= \boxed{50{,}16\ \mathrm{kWh}}
\end{aligned}
$$

On peut par exemple porter les arrêts à **6 min 30 s**. À 500 kW constants, chaque recharge apporterait

$$
\begin{aligned}
E_{\text{apport}} &= P_{\text{borne}}\,\Delta t \\
&= 500\times\frac{6{,}5}{60}\ \mathrm{kWh} \\
&\approx \boxed{54{,}2\ \mathrm{kWh}}
\end{aligned}
$$

Cet apport reste inférieur à la dépense nette d’un trajet. Le stock disponible au départ diminue donc après chaque trajet suivi d’une recharge. Il vaut encore 116,5 kWh au seizième départ, assez pour couvrir les 61 kWh bruts de traction. Les seize trajets seraient réalisables sans augmenter la capacité des batteries.

## Partie C — Les caractéristiques des composants constituant les stations de recharge aux terminus permettent-elles de délivrer la puissance de charge nécessaire ?

### QC.1

#### Solution

| Solution | Avantage | Inconvénient |
|---|---|---|
| **Pantographe embarqué** | Une panne du pantographe ne touche que le véhicule qui le porte. | Il faut équiper chaque bus, ce qui accroît le coût et ajoute 80 kg sur chaque toit. |
| **Pantographe inversé** | Le mécanisme reste au terminus. Le bus ne transporte qu’un connecteur de 4 kg, ce qui réduit la masse à déplacer. | La panne du pantographe commun prive tous les bus de la recharge à ce terminus. |

### QC.2

#### Solution

Le **pantographe embarqué** privilégie la continuité du service. Si l’un des huit pantographes tombe en panne, les **sept autres bus** peuvent encore se recharger aux deux terminus. L’exploitant accepte donc le surcoût et la masse supplémentaire pour limiter les conséquences d’une panne du mécanisme de connexion.

### QC.3

#### Solution

Pour l’ensemble des batteries, l’énergie nominale est de 150 kWh sous 625 V. À partir de $E=U C$, on obtient

$$
\begin{aligned}
C_{\text{tot}} &= \frac{E_{\text{tot}}}{U_{\text{nom}}} \\
&= \frac{150\times10^3}{625}\ \mathrm{Ah} \\
&= \boxed{240\ \mathrm{Ah}}
\end{aligned}
$$

### QC.4

#### Solution

Au taux de 4C, le courant maximal théorique vaut

$$
\begin{aligned}
I_{4\mathrm{C}} &= 4\ \mathrm{h^{-1}}\times C_{\text{tot}} \\
&= 4\times240\ \mathrm{A} \\
&= \boxed{960\ \mathrm{A}}
\end{aligned}
$$

À la tension nominale du DTS2, la borne de 500 kW délivre

$$
\begin{aligned}
I_{\text{borne}} &= \frac{P_{\text{borne}}}{U_{\text{nom}}} \\
&= \frac{500\times10^3}{625}\ \mathrm{A} \\
&= \boxed{800\ \mathrm{A}}
\end{aligned}
$$

**Le courant est admissible**, avec une marge de 160 A par rapport à la limite de 4C.

### QC.5

#### Solution

**A2 est un redresseur.** Il convertit l’alimentation alternative triphasée issue du transformateur en une alimentation continue adaptée à la recharge des batteries par le pantographe.

### QC.6

#### Solution

Pour A2, le DTS6 donne une tension continue comprise **entre 450 et 875 V**, un courant maximal de **1 000 A** et une puissance nominale de **500 kW**. La tension de charge de 700 V appartient à cette plage. À cette tension, le courant nécessaire est

$$
\begin{aligned}
I_{\text{charge}} &= \frac{P_{\text{borne}}}{U_{\text{charge}}} \\
&= \frac{500\times10^3}{700}\ \mathrm{A} \\
&\approx \boxed{714\ \mathrm{A}}
\end{aligned}
$$

Cette intensité est inférieure aux 1 000 A du redresseur et aux 960 A admissibles par les batteries. **A2 convient pour fournir 500 kW sous 700 V.** Les 800 A de QC.4 correspondent à 625 V. Les maintenir sous 700 V demanderait 560 kW et dépasserait la puissance nominale.

### QC.7

#### Solution

**T2 est un transformateur triphasé abaisseur.** Il fait passer la tension alternative de 15 kV à 400 V triphasés pour alimenter l’entrée du redresseur A2.

### QC.8

#### Solution

Les DTS5 et DTS6 donnent les valeurs suivantes pour la station rapide.

| Interface | Tension alternative | Puissance apparente |
|---|---|---:|
| Sortie de T2 | 400 V triphasés | 650 kVA disponibles |
| Entrée de A2 | 400 V triphasés avec neutre | 550 kVA au maximum |

Les tensions concordent. La réserve de puissance apparente est

$$
\begin{aligned}
\Delta S &= S_{\text{T2}}-S_{\text{A2 max}} \\
&= (650-550)\ \mathrm{kVA} \\
&= \boxed{100\ \mathrm{kVA}}
\end{aligned}
$$

**T2 convient pour alimenter A2** au regard des tensions et des puissances demandées.

## Bilan

Au niveau de fréquentation envisagé, le Trambus coûte environ **0,50 € de moins par voyageur** que le tramway. Il évite environ **1 139 tonnes de CO₂e par bus** sur douze ans par rapport au diesel.

La puissance aux roues et les caractéristiques électriques de la borne répondent aux besoins étudiés. **La conduite détermine l’autonomie.** Avec trois batteries et cinq minutes d’arrêt à chaque terminus, une conduite souple permet les seize trajets. En conduite saccadée, le huitième trajet devient impossible sans augmenter l’énergie reçue aux arrêts.
