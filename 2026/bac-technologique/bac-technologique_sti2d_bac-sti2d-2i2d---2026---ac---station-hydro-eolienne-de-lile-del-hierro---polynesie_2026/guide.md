# Bac technologique STI2D — Bac STI2D-2I2D - 2026 - AC - Station hydro-éolienne de l’île d’El Hierro - Polynésie 2026 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a9efa7c88f1948c8296b1927a217db4a20b7c003#diff-7965e7ab26b1948a7a7815ec23c1a8b6f50680c6a4e3935a01986a4dbec934dc) |

## Présentation du sujet

En 2026, l’épreuve de spécialité de STI2D dure **3 h 30**. À El Hierro, un parc éolien alimente un réseau insulaire et peut fournir l’électricité nécessaire au pompage entre deux réservoirs. La partie commune vérifie les performances de cette installation et examine un complément de stockage par les batteries de véhicules. La partie Architecture et Construction étudie la salle qui abrite les machines de turbinage.

| Partie | Points et durée indicative | Travail demandé |
| --- | --- | --- |
| Commune | 14 points, 2 h 30 | Lire les exigences, quantifier l’énergie de turbinage, exploiter un bilan de production, estimer la contribution du V2G et interpréter des données de supervision. |
| Architecture et Construction | 6 points, 1 h | Vérifier l’isolation du mur et la résistance des poutres qui supportent les machines. |

Les deux parties se rendent sur des copies séparées. Prévoyez une relecture du DR1 et du DR2, qui sont à joindre à la copie. Les questions de lecture directe et de conversion, comme Q1.1, Q3.1, Q5.1 et A.2, permettent d’avancer rapidement. Gardez du temps pour les bilans de Q3 et la vérification en flexion, qui demandent de recouper plusieurs documents.

## Partie commune — Station hydro-éolienne de l’île d’El Hierro

## Partie 1 — Pourquoi la station hydro-éolienne s’inscrit-elle dans une démarche de développement durable ?

Le diagramme d’exigences associe à un objectif général des critères que l’on peut vérifier, par exemple un seuil de capacité. Pour une forme rectangulaire de profondeur uniforme, le volume se déduit de l’aire de la base et de la profondeur.

### Q1.1

> [!INDICATION]
> Dans le DT1, repérez les exigences du premier niveau. Pour chacune, identifiez l’effet sur l’environnement, la réponse à un besoin collectif ou l’incidence sur les coûts.

#### Solution

| Pilier | Exigence du DT1 | Argument |
| --- | --- | --- |
| Environnemental | **1.1** | Réduire les émissions de CO₂ liées à la production d’électricité. |
| Sociétal | **1.2** | Assurer l’accès à l’eau douce pour l’agriculture locale. |
| Économique | **1.4** | Réduire les coûts de transport du diesel vers l’île. |

### Q1.2

> [!INDICATION]
> Cherchez la capacité dans le bloc du réservoir haut du DT2, puis le besoin chiffré dans la branche du DT1 qui concerne l’eau douce.

#### Solution

Le réservoir haut du DT2 est prévu pour **556 000 m³**. Le DT1 chiffre le besoin annuel en eau douce pour l’agriculture à **350 000 m³** (id 1.2.1). Le volume prévu dépasse le besoin de **206 000 m³**.

### Q1.3

> [!INDICATION]
> Utilisez les deux mesures de distance portées sur le DT3 comme dimensions du rectangle. Multipliez l’aire obtenue par la profondeur donnée.

#### Solution

Le DT3 donne une longueur de 264,19 m et une largeur de 113,78 m. Avec la profondeur de 12 m et le modèle rectangulaire demandé, le volume s’écrit $V_{\mathrm{Sup}}=L\ell h$.

$$V_{\mathrm{Sup}}=264{,}19\times113{,}78\times12$$

$$\boxed{V_{\mathrm{Sup}}\approx 360\,714\ \mathrm{m^3}}$$

**L’exigence est satisfaite** avec ce modèle. Le volume estimé dépasse le besoin de 350 000 m³ d’environ 10 700 m³.

> [!METHODE]
> Pour conclure sur une exigence chiffrée, écrivez les deux valeurs dans la même unité et indiquez le sens de la comparaison.

## Partie 2 — La centrale hydroélectrique de la station répond-elle aux appels de puissance électrique de l’île ?

Une STEP stocke de l’énergie en relevant de l’eau lors du pompage. En turbinage, l’eau entraîne la turbine et l’alternateur restitue de l’électricité. La puissance mesure un débit d’énergie, en MW. L’énergie totale disponible, en MW·h, permet d’estimer une durée d’alimentation.

### Q2.1

> [!INDICATION]
> Suivez le trajet de l’eau depuis la réserve jusqu’à la turbine. Suivez ensuite la transmission de l’énergie jusqu’aux abonnés.

> [!INDICATION]
> Associez chaque rectangle du DR1 à un constituant et chaque flèche à l’énergie transportée. La flèche mécanique est déjà renseignée.

#### Solution

Le DR1 se complète de gauche à droite selon le tableau suivant.

| Fonction | Constituant | Énergie vers le bloc suivant |
| --- | --- | --- |
| Stocker / Alimenter | **Réservoir supérieur** | **Potentielle de pesanteur** |
| Distribuer | **Conduite forcée** | **Hydraulique** |
| Convertir | Turbine | Mécanique |
| Convertir | **Alternateur** | **Électrique** |
| Transmettre | **Réseau électrique** | — |

La turbine entraîne l’arbre de l’alternateur. Cette rotation transmet l’énergie mécanique entre les deux convertisseurs.

### Q2.2

> [!INDICATION]
> Calculez une différence d’altitude. Identifiez le réservoir qui limite la masse d’eau utilisable pendant un cycle.

> [!INDICATION]
> Travaillez en unités SI pour calculer l’énergie, puis convertissez les joules en MW·h en tenant compte du facteur million.

#### Solution

D’après le DT2, l’eau descend de 714 m d’altitude à 54 m. La hauteur de chute est la différence entre ces deux altitudes.

$$h=z_{\mathrm{haut}}-z_{\mathrm{bas}}$$

$$\boxed{h=660\ \mathrm m}$$

Le réservoir bas, qui doit pouvoir recevoir l’eau turbinée, limite le volume utilisable à 150 000 m³. La masse s’obtient par $m=\rho V_{\mathrm{bas}}$.

$$m=1{,}50\times10^8\ \mathrm{kg}$$

Cette masse d’eau perd de l’énergie potentielle en descendant.

$$W_{\mathrm{p,max}}=\rho V_{\mathrm{bas}}gh$$

Avec $\rho=1\,000\ \mathrm{kg\cdot m^{-3}}$ et $g=9{,}81\ \mathrm{m\cdot s^{-2}}$, on obtient $9{,}7119\times10^{11}\ \mathrm J$. On divise par $3{,}6\times10^9$ pour convertir les joules en mégawattheures.

$$\boxed{W_{\mathrm{p,max}}\approx 269{,}8\ \mathrm{MW\cdot h}}$$

### Q2.3

> [!INDICATION]
> Le rendement est le rapport de l’énergie utile à l’énergie reçue. Isolez l’énergie électrique produite.

#### Solution

$$W_{\mathrm{e,max}}=\eta W_{\mathrm{p,max}}$$

Le rendement de 0,85 signifie que 85 % de l’énergie potentielle disponible est restituée sous forme électrique. On multiplie l’énergie de la question 2.2 par 0,85.

$$\boxed{W_{\mathrm{e,max}}\approx 229{,}3\ \mathrm{MW\cdot h}}$$

### Q2.4

> [!INDICATION]
> Convertissez la consommation annuelle en MW·h, puis ramenez-la à un jour moyen. Pour estimer la durée couverte, comparez la réserve à cette consommation quotidienne.

#### Solution

On divise la consommation annuelle par le nombre de jours de l’année.

$$W_{\mathrm{jour}}=\frac{W_{\mathrm{annuel}}}{365}$$

$$\boxed{W_{\mathrm{jour}}\approx 115\ \mathrm{MW\cdot h}}$$

L’application numérique utilise 42 000 MW·h par an. En passant d’une énergie journalière à une durée, on obtient

$$t=\frac{230\ \mathrm{MW\cdot h}}{115\ \mathrm{MW\cdot h\cdot j^{-1}}}$$

Le rapport correspond à **environ deux jours de consommation moyenne**. La durée réelle dépend de la demande pendant la période de turbinage.

### Q2.5

> [!INDICATION]
> Relevez le nombre de turbines et la puissance nominale d’une turbine. Comparez leur puissance cumulée au plus fort appel du réseau.

#### Solution

Le DT2 indique quatre turbines Pelton de 2,83 MW chacune. Leurs puissances s’ajoutent.

$$P_{\max}=nP_{\mathrm{unitaire}}$$

$$\boxed{P_{\max}=11{,}32\ \mathrm{MW}}$$

**La STEP peut couvrir l’appel de pointe de 7,5 MW** en turbinage, tant que la réserve d’eau le permet.

> [!METHODE]
> Pour vérifier une pointe, comparez deux puissances. Pour vérifier une durée de couverture, utilisez la réserve d’énergie et la consommation sur la durée considérée.

## Partie 3 — La station hydro-éolienne permet-elle d’atteindre les objectifs fixés par les exploitants ?

Pour une période donnée, la part renouvelable est le quotient de l’énergie renouvelable par l’énergie totale. Dans un bilan carbone, chaque quantité d’électricité est pondérée par le facteur d’émission de sa filière. Une comparaison entre deux mix se fait à quantité totale d’électricité identique.

### Q3.1

> [!INDICATION]
> Séparez les deux années au niveau de janvier 2024. Repérez le point le plus haut et le plus bas de chaque tronçon, puis comptez les graduations mensuelles à partir d’un mois déjà nommé.

#### Solution

Les points extrêmes du DT4 se lisent pour chaque année.

| Année | Plus forte production éolienne | Plus faible production éolienne |
| --- | --- | --- |
| 2023 | **Août** | **Octobre** |
| 2024 | **Août** | **Novembre** |

La colonne éolienne du DT5 confirme le classement pour 2024, avec 5 371 MW·h en août et 367 MW·h en novembre.

### Q3.2

> [!INDICATION]
> Recopiez les productions des colonnes totale et éolienne pour les trois périodes désignées par le DR2.

> [!INDICATION]
> Pour chaque taux, faites le rapport avec la production totale de la même période. Vérifiez ce que signifie « tout au long de l’année » dans l’exigence.

#### Solution

Dans le bilan du DT5, la production renouvelable est comptée dans la colonne éolienne. La part renouvelable exprimée en pourcentage s’obtient par

$$p_{\mathrm{ren}}=100\frac{W_{\text{éolien}}}{W_{\mathrm{total}}}$$

| Période du DR2 | Production électrique totale (MW·h) | Production éolienne (MW·h) | Part renouvelable |
| --- | ---: | ---: | ---: |
| Juillet 2024 | 6 119 | 4 911 | **80,26 %** |
| Décembre 2024 | 4 560 | 1 921 | **42,13 %** |
| Année 2024 | 63 677 | 31 845 | **50,01 %** |

Le résultat annuel se calcule à partir des cumuls, ce qui pondère chaque mois par sa production. Le taux dépasse 80 % en juillet. Il est inférieur à ce seuil en décembre et sur l’ensemble de l’année. **L’objectif de maintenir 80 % tout au long de l’année (id 1.3.1) est manqué.**

### Q3.3

> [!INDICATION]
> Pour chaque mode du DT5, associez le facteur d’émission donné dans le DT6. Choisissez une unité d’énergie commune avant de multiplier puis d’additionner.

#### Solution

Le DT6 donne **956 g éq. CO₂ par kW·h pour le diesel** et **13 g éq. CO₂ par kW·h pour l’éolien**. Avec les énergies en MW·h, les facteurs valent respectivement 0,956 et 0,013 tonne d’équivalent CO₂ par MW·h.

$$m_{2024}=I_{\mathrm{diesel}}W_{\mathrm{diesel}}+I_{\text{éolien}}W_{\text{éolien}}$$

$$m_{2024}=0{,}956\times31\,832+0{,}013\times31\,845$$

Le diesel représente environ 30 431 t et les éoliennes 414 t, en équivalent CO₂.

$$\boxed{m_{2024}\approx 30\,845\ \text{t éq. CO}_2}$$

### Q3.4

> [!INDICATION]
> Conservez la production totale de 2024. Appliquez-lui le facteur du mode retenu dans le scénario de référence, puis comparez les deux bilans à production égale.

#### Solution

Pour produire les mêmes 63 677 MW·h uniquement au diesel, la masse émise serait

$$m_{\text{réf}}=I_{\mathrm{diesel}}W_{\mathrm{total}}$$

$$\boxed{m_{\text{réf}}\approx 60\,875\ \text{t éq. CO}_2}$$

Le gain est la différence entre cette référence et les émissions du mix réel.

$$\Delta m=m_{\text{réf}}-m_{2024}$$

$$\boxed{\Delta m\approx 30\,030\ \text{t éq. CO}_2}$$

On peut vérifier ce gain directement. Chaque MW·h d’éolien remplace un MW·h de diesel dans le scénario de référence, ce qui économise 0,943 t éq. CO₂ par MW·h sur les 31 845 MW·h éoliens.

**L’exigence de réduction annuelle supérieure à 17 500 t (id 1.1.1) est respectée.**

## Partie 4 — La technologie V2G peut-elle répondre à l’accroissement de l’autonomie énergétique de l’île ?

Une force et une vitesse prises dans la même direction donnent la puissance mécanique par leur produit. L’énergie se calcule en multipliant la puissance moyenne par la durée exprimée dans l’unité cohérente. Pour le V2G, l’énergie injectée sur le réseau dépend de la capacité encore mobilisable après les trajets.

### Q4.1

> [!INDICATION]
> La pente est un rapport exprimé en pourcentage. Retrouvez l’angle avec la relation qui fait intervenir la tangente.

> [!INDICATION]
> À vitesse constante en montée, repérez les trois efforts que la force motrice doit compenser le long de la pente.

#### Solution

Une pente de 5 % représente une élévation de 5 m pour une distance horizontale de 100 m. Avec la calculatrice en degrés, $\alpha=\arctan(5/100)$ donne environ 2,86°. On projette ensuite le poids des 1 500 kg du véhicule et de son pilote.

$$P_x=mg\sin\alpha$$

$$\boxed{P_x\approx 735\ \mathrm N}$$

Cette composante s’oppose à la montée. La force motrice compense aussi les résistances aérodynamique et de roulement.

$$F_{\mathrm{motrice}}=F_{\text{traînée}}+F_{\mathrm{roulement}}+P_x$$

Avec 55,5 N et 178 N pour les deux résistances, on obtient

$$\boxed{F_{\mathrm{motrice}}\approx 968\ \mathrm N}$$

### Q4.2

> [!INDICATION]
> Exprimez d’abord la vitesse en m·s⁻¹. Le rendement rapporte la puissance utile aux roues à la puissance électrique absorbée.

#### Solution

On utilise la force imposée de 1 000 N. Pour passer des kilomètres par heure aux mètres par seconde, on multiplie par 1 000 mètres par kilomètre et on divise par 3 600 secondes par heure. La vitesse vaut environ 11,11 m·s⁻¹.

$$P=Fv$$

$$\boxed{P\approx 11{,}1\ \mathrm{kW}}$$

Les pertes se traduisent par une puissance absorbée supérieure à la puissance utile aux roues. À partir du rendement donné de 0,80, la puissance électrique nécessaire vaut

$$P_{\mathrm e}=\frac{P}{\eta}$$

$$\boxed{P_{\mathrm e}\approx 13{,}9\ \mathrm{kW}}$$

### Q4.3

> [!INDICATION]
> Exprimez la durée en heures pour obtenir une énergie en kW·h. Traduisez la réduction annoncée pour le retour en coefficient multiplicateur.

> [!INDICATION]
> Calculez la part utilisable de la capacité totale, puis retirez l’énergie dépensée pour les deux trajets.

#### Solution

La durée du trajet aller vaut $25/60\ \mathrm h$ et la puissance moyenne mesurée vaut 14 kW.

$$W_{\mathrm{aller}}=P_{\mathrm{moy}}\,t_{\mathrm{aller}}$$

$$\boxed{W_{\mathrm{aller}}\approx 5{,}83\ \mathrm{kW\cdot h}}$$

$$W_{\mathrm{retour}}=(1-0{,}35)W_{\mathrm{aller}}$$

$$\boxed{W_{\mathrm{retour}}\approx 3{,}79\ \mathrm{kW\cdot h}}$$

La profondeur de décharge autorisée laisse une réserve minimale de 8,2 kW·h dans la batterie. On dispose donc de 32,8 kW·h pour l’ensemble des trajets et de la restitution au réseau. Les déplacements consomment ensemble 9,625 kW·h avant arrondi. La quantité injectable après les trajets vaut

$$W_{\mathrm{rest}}=0{,}80W_{\mathrm{batterie}}-W_{\mathrm{aller}}-W_{\mathrm{retour}}$$

$$\boxed{W_{\mathrm{rest}}\approx 23{,}2\ \mathrm{kW\cdot h}}$$

### Q4.4

> [!INDICATION]
> Calculez l’énergie d’une consommation constante sur la durée supplémentaire demandée. Divisez-la par l’énergie fournie par une seule voiture.

> [!INDICATION]
> Le résultat est un minimum. Choisissez l’arrondi qui garantit la quantité d’énergie requise.

#### Solution

Deux jours représentent 48 h, à une puissance moyenne de 5 200 kW.

$$W_{\mathrm{supp}}=P_{\mathrm{moy}}\,\Delta t$$

$$\boxed{W_{\mathrm{supp}}=249\,600\ \mathrm{kW\cdot h}}$$

Chaque voiture fournit 23 kW·h selon l’hypothèse retenue. On arrondit le quotient à l’entier supérieur.

$$N_{\min}=\left\lceil\frac{W_{\mathrm{supp}}}{W_{\mathrm{voiture}}}\right\rceil$$

$$\boxed{N_{\min}=10\,853}$$

Avec 10 852 voitures, on obtiendrait 249 596 kW·h, soit un déficit de 4 kW·h. Pour 11 000 habitants, le minimum de 10 853 voitures représente presque une voiture compatible et disponible par habitant. **Le V2G seul nécessiterait un parc de véhicules très difficile à mobiliser pour ces deux jours.**

## Partie 5 — Comment le système d’information permet-il la supervision du parc éolien ?

Dans une adresse IPv4, le préfixe fixe la partie commune aux interfaces d’un même sous-réseau. Les bits restants distinguent les hôtes. Pour la mesure de température, le réducteur est surveillé à partir d’une valeur codée qui doit être convertie en grandeur physique avant d’être comparée au seuil d’alerte.

### Q5.1

> [!INDICATION]
> Suivez sur le DT8 la liaison de l’éolienne 5 qui correspond au tracé du réseau exploitant. Lisez l’adresse IPv4 du côté de cette interface.

#### Solution

Le tracé à grands tirets du DT8 relie l’éolienne 5 au réseau exploitant. L’interface associée porte l’adresse **172.16.32.25**. Le préfixe /20 indique la longueur de la partie réseau de l’adresse.

### Q5.2

> [!INDICATION]
> Écrivez le masque en binaire avec le nombre de 1 dicté par le préfixe, puis convertissez-le octet par octet.

> [!INDICATION]
> Pour les bornes du bloc, conservez les bits réseau et faites varier les bits hôte. Repérez les deux adresses réservées avant de donner la plage attribuable.

#### Solution

Le préfixe /20 du DT8 fixe 20 bits à 1 dans le masque. Les deux premiers octets valent 255, le troisième est $(11110000)_2$ (240) et le dernier vaut 0. Le masque est donc **255.255.240.0**. Onze bits hôte donnent 2 046 adresses utilisables. Les 12 bits hôte du /20 permettent de couvrir les 2 500 machines mentionnées dans le DT1.

| Adresse | Valeur |
| --- | --- |
| Réseau | 172.16.32.0 |
| Première machine | **172.16.32.1** |
| Dernière machine | **172.16.47.254** |
| Diffusion | **172.16.47.255** |

Les 4 bits hôte du troisième octet donnent un bloc de 16 valeurs, de 32 à 47. Les 8 bits du dernier octet vont de 0 à 255. L’adresse réseau a tous ses bits hôte à 0 et l’adresse de diffusion les a tous à 1. La plage attribuable commence à l’adresse qui suit la première borne et s’arrête juste avant la seconde.

### Q5.3

> [!INDICATION]
> Comptez le nombre de positions qui peuvent varier. Retirez les deux combinaisons réservées aux fonctions du sous-réseau.

#### Solution

Les 12 bits hôte donnent $2^{12}$ adresses. On réserve l’adresse réseau et l’adresse de diffusion.

$$\boxed{N_{\text{hôtes}}=2^{12}-2}$$

**Le réseau peut adresser 4 094 machines.** Cette capacité suffit pour le maximum de 2 500 machines par réseau fixé par l’exigence 1.5.1. Pour vérifier le respect de ce plafond en exploitation, il faudrait connaître le nombre de machines effectivement connectées.

### Q5.4

> [!INDICATION]
> Numérotez les bits à partir du rang 0 à droite. Seuls les bits à 1 contribuent à la valeur décimale.

> [!INDICATION]
> Placez cette valeur en abscisse du DT9 et lisez son ordonnée. Pour affiner la lecture, utilisez deux points repérés sur la droite.

#### Solution

Les bits à 1 occupent les rangs 6, 5, 2, 1 et 0.

$$(01100111)_2=2^6+2^5+2^2+2^1+2^0$$

$$\boxed{(01100111)_2=(103)_{10}}$$

Le graphique a la valeur décimale en abscisse et la température en ordonnée. La droite passe par l’origine et donne 100 °C pour 200 unités numériques. Sa pente vaut donc $100/200$ degré Celsius par unité numérique. Pour une valeur décimale $n$, la température en degrés Celsius vaut $T(n)=0{,}5n$.

$$\boxed{T(103)=51{,}5\ ^\circ\mathrm C}$$

**La température est inférieure au seuil de 80 °C.** La mesure n’indique aucun échauffement anormal à cet instant.

## Partie spécifique — Architecture et Construction — Salle des turbines

## Partie A — Comment vérifier la conformité aux exigences d’isolation thermique et acoustique de la salle des turbines ?

En conduction à travers un mur, les résistances des matériaux traversés en série s’additionnent avec celles des échanges aux surfaces. Le coefficient de transmission est l’inverse de cette résistance totale. Dans le modèle acoustique du sujet, on utilise la masse par unité de surface du mur et la fréquence du son.

### QA.1

> [!INDICATION]
> Descendez depuis la branche « Isolation » du DTS1 jusqu’aux exigences quantifiées de la paroi. Relevez les unités et le sens de chaque seuil.

#### Solution

| Exigence du DTS1 | Critère associé |
| --- | --- |
| Isolation thermique (id 1.4.1.1) | **Coefficient de transmission $U$ inférieur ou égal à 0,36 W·m⁻²·K⁻¹.** |
| Isolation acoustique (id 1.4.2.1) | **Indice d’affaiblissement $R$ strictement supérieur à 50 dB.** |

Les exigences générales correspondantes fixent une température intérieure entre 5 °C et 25 °C et une hausse maximale du niveau sonore de 5 dB le jour et de 3 dB la nuit par rapport à la situation initiale. Les questions suivantes évaluent la contribution de la paroi à ces objectifs avec les critères $U$ et $R$.

### QA.2

> [!INDICATION]
> Convertissez les épaisseurs en mètres, puis calculez la résistance de chaque couche retenue.

> [!INDICATION]
> Suivez le trajet de la chaleur à travers le mur. Incluez les deux résistances superficielles indiquées dans le DTS2.

#### Solution

Le béton et l’isolant sont en série. Le rapport de l’épaisseur à la conductivité donne 0,20 m²·K·W⁻¹ pour le béton de 300 mm et 2,50 m²·K·W⁻¹ pour l’isolant de 50 mm. La finition et l’enduit sont négligés. On ajoute les résistances superficielles, qui représentent les échanges entre la paroi et l’air sur ses deux faces.

$$R_{\mathrm{th,mur}}=R_{\mathrm{si}}+\frac{e_{\text{béton}}}{\lambda_{\text{béton}}}+\frac{e_{\mathrm{isolant}}}{\lambda_{\mathrm{isolant}}}+R_{\mathrm{se}}$$

$$R_{\mathrm{th,mur}}=0{,}13+\frac{0{,}300}{1{,}5}+\frac{0{,}050}{0{,}02}+0{,}04$$

$$\boxed{R_{\mathrm{th,mur}}=2{,}87\ \mathrm{m^2\cdot K\cdot W^{-1}}}$$

### QA.3

> [!INDICATION]
> Regardez l’unité du critère dans le DTS1. Utilisez la relation du DTS2 pour passer de la résistance calculée à la grandeur contrôlée.

#### Solution

$$U=\frac{1}{R_{\mathrm{th,mur}}}$$

$$\boxed{U\approx 0{,}348\ \mathrm{W\cdot m^{-2}\cdot K^{-1}}}$$

Ce coefficient est inférieur à 0,36 W·m⁻²·K⁻¹. **L’exigence d’isolation thermique du mur est respectée.** Le même seuil peut se lire comme une résistance minimale d’environ 2,78 m²·K·W⁻¹, obtenue en inversant la borne de $U$.

### QA.4

> [!INDICATION]
> Raisonnez sur un mètre carré de mur. Relevez la masse volumique adaptée à chaque couche et utilisez son épaisseur pour obtenir la masse correspondante.

#### Solution

On retient la masse volumique du béton des parois verticales (2 300 kg·m⁻³) et celle de la laine de verre (30 kg·m⁻³).

$$M_{\mathrm{mur}}=\rho_{\text{béton}}e_{\text{béton}}+\rho_{\mathrm{isolant}}e_{\mathrm{isolant}}$$

$$M_{\mathrm{mur}}=2\,300\times0{,}300+30\times0{,}050$$

Pour un mètre carré de paroi, le béton représente 690 kg et la laine de verre 1,5 kg.

$$\boxed{M_{\mathrm{mur}}=691{,}5\ \mathrm{kg\cdot m^{-2}}}$$

### QA.5

> [!INDICATION]
> Dans la loi de masse du DTS3, utilisez la fréquence mesurée et la masse surfacique fixée à cette question. Vérifiez la base des logarithmes.

#### Solution

On applique la loi de masse du DTS3 avec $f=500\ \mathrm{Hz}$ et la masse surfacique imposée de 700 kg·m⁻².

$$R_{\mathrm{mur}}=20\log_{10}(f)+20\log_{10}(M_{\mathrm{mur}})-47$$

$$R_{\mathrm{mur}}=20\log_{10}(500)+20\log_{10}(700)-47$$

$$\boxed{R_{\mathrm{mur}}\approx 63{,}9\ \mathrm{dB}}$$

L’indice est supérieur à 50 dB. **L’exigence d’isolation acoustique du mur est respectée à 500 Hz dans ce modèle.**

## Partie B — Comment vérifier le choix des poutres supportant les machines électro-hydrauliques ?

La charge linéique représente la force répartie par mètre de poutre. À l’ELU, la charge permanente est majorée pour vérifier la résistance. L’ELS correspond à une vérification en service, par exemple de la déformation. En flexion, le moment fléchissant et la géométrie de la section déterminent la contrainte aux fibres extrêmes.

### QB.1

> [!INDICATION]
> Déterminez la charge totale transmise à une poutre et identifiez la dimension du DTS4 qui s’étend le long de cette poutre.

> [!INDICATION]
> Dans la combinaison ELU, gardez la catégorie de charge demandée.

#### Solution

Le poids de la machine vaut déjà 90 000 N. La plaque, dont le poids est négligé, reporte 45 000 N sur chaque poutre. La dimension de 5 000 mm du DTS4 suit la longueur de la poutre, soit 5 m. La charge linéique due à la machine vaut

$$q_{\mathrm{poutre}}=\frac{P_{\mathrm{machine}}}{2L}$$

$$\boxed{q_{\mathrm{poutre}}=9\,000\ \mathrm{N\cdot m^{-1}}}$$

Pour cette charge permanente, le coefficient à l’ELU est 1,35.

$$q_{\mathrm{tot,ELU}}=1{,}35\,q_{\mathrm{poutre}}$$

$$\boxed{q_{\mathrm{tot,ELU}}=12\,150\ \mathrm{N\cdot m^{-1}}}$$

Ce calcul néglige le poids propre de la poutre. Si on l’inclut dans les charges permanentes, la masse linéique de 12,9 kg·m⁻¹ de l’IPE 140 (DTS7) conduit à

$$1{,}35\,(9\,000+12{,}9\times9{,}81)\approx 12\,321\ \mathrm{N\cdot m^{-1}}$$

### QB.2

> [!INDICATION]
> Repérez le nombre d’appuis et leur liberté de rotation. Dans le formulaire, cherchez aussi le schéma qui représente une charge répartie sur toute la portée.

#### Solution

Le **modèle 2 du DTS5** convient. La poutre repose sur deux amortisseurs modélisés par une articulation et un appui simple. L’articulation bloque les translations dans le plan du modèle et permet la rotation. L’appui simple fournit une réaction verticale et laisse le déplacement longitudinal libre. Le poids transmis par la plaque est uniformément réparti sur la portée.

### QB.3

> [!INDICATION]
> Repérez le graphique dont l’ordonnée est en N·m, puis lisez la cote de son sommet.

> [!INDICATION]
> Pour contrôler le tracé, calculez les réactions des deux appuis et écrivez le moment à mi-portée pour la charge imposée.

#### Solution

La courbe de moment fléchissant du DTS6, légendée « ELU », atteint son maximum à mi-portée, soit à 2,50 m.

$$\boxed{M_{\mathrm{fz,sim}}\approx 28\,130\ \mathrm{N\cdot m}}$$

On contrôle la lecture à l’aide de l’équilibre de la poutre. La réaction verticale $R_A$ de l’appui gauche vaut $qL/2$ par symétrie. Sur la moitié gauche, la résultante du chargement vaut $qL/2$ et s’applique à une distance $L/4$ de la section médiane. Le bilan des moments de cette moitié, pris par rapport à la section médiane, donne la valeur du moment à mi-portée.

$$M(L/2)=R_A\frac L2-\frac{qL}{2}\frac L4$$

$$M(L/2)=\frac{qL^2}{8}$$

Avec les 13 000 N·m⁻¹ imposés dans l’énoncé sur 5 m, on trouve

$$\boxed{M_{\mathrm{fz,ELU}}=40\,625\ \mathrm{N\cdot m}}$$

**La lecture de la simulation et le calcul sous la charge imposée diffèrent.** L’effort tranchant aux appuis affiché par le DTS6 a pour valeur absolue 22 500 N, soit la moitié de la charge totale répartie. Sur 5 m, cela conduit à 9 000 N·m⁻¹. Cette charge donne un moment maximal de 28 125 N·m, cohérent avec l’arrondi du graphique.

### QB.4

> [!INDICATION]
> Dans la relation de flexion, relevez la distance de l’axe neutre à la fibre extrême et le moment quadratique suivant le bon axe.

> [!INDICATION]
> Ramenez ces grandeurs en mètres et en mètres à la puissance quatre avant de convertir les pascals en mégapascals.

#### Solution

Pour l’IPE 140, le DTS7 donne $h=0{,}140\ \mathrm m$ et $I_z=541\ \mathrm{cm^4}$. La distance entre l’axe neutre et une fibre extrême vaut 0,070 m. Un cm⁴ correspond à $10^{-8}\ \mathrm{m^4}$, d’où $I_z=5{,}41\times10^{-6}\ \mathrm{m^4}$. La contrainte maximale de flexion est

$$\sigma_{\max}=\frac{|M_{\mathrm{fz}}|}{I_z}\frac{h}{2}$$

Avec le moment lu à la question B.3, on obtient

$$\boxed{\sigma_{\mathrm{sim}}\approx 364\ \mathrm{MPa}}$$

Avec le moment calculé sous la charge ELU de 13 000 N·m⁻¹, on obtient

$$\boxed{\sigma_{\mathrm{ELU}}\approx 526\ \mathrm{MPa}}$$

> [!PIEGE]
> La conversion de cm⁴ en m⁴ applique le facteur de conversion d’une longueur à la puissance quatre.

### QB.5

> [!INDICATION]
> Croisez la colonne de la nuance d’acier avec la ligne qui correspond à l’épaisseur de la semelle. Comparez la contrainte de flexion à la limite obtenue.

#### Solution

L’épaisseur de semelle de l’IPE 140 vaut 6,9 mm (DTS7). La ligne $t\le16\ \mathrm{mm}$ du DTS8 donne pour l’acier S275

$$\boxed{f_y=275\ \mathrm{MPa}}$$

La limite élastique marque le seuil d’apparition d’une déformation permanente dans le modèle du DTS8. Les contraintes de 364 MPa (moment lu) et de 526 MPa (charge ELU imposée) dépassent toutes deux cette limite. **Les poutres IPE 140 sont insuffisantes en flexion.**

## Bilan

- **Stockage et puissance.** Les Q2.2 à Q2.5 et Q4.2 à Q4.4 entraînent à manipuler les joules, les kW·h et les MW·h, puis à comparer des grandeurs de même nature. Pour refaire l’exercice, partez d’une durée et d’une puissance moyenne et exprimez la réserve dans la même unité que la consommation.
- **Production et émissions.** En Q3.2 à Q3.4, partez du tableau des énergies. Divisez les énergies pour obtenir une part et pondérez par les facteurs d’émission pour obtenir les masses. Le scénario de référence garde la production totale de l’année.
- **Supervision.** Les Q5.2 à Q5.4 demandent deux compétences réutilisables sur d’autres systèmes. Déduisez les bornes et la capacité d’un bloc IPv4 à partir de son préfixe, puis entraînez-vous à convertir une valeur binaire en mesure à l’aide d’un étalonnage.
- **Paroi et poutre.** En A.2 à A.5, distinguez la résistance thermique, le coefficient de transmission et l’affaiblissement acoustique. En B.1 à B.5, identifiez d’abord le chargement et le modèle d’appuis. Contrôlez la cohérence d’une simulation avec un calcul simple, puis comparez la contrainte maximale et la limite élastique dans la même unité.
