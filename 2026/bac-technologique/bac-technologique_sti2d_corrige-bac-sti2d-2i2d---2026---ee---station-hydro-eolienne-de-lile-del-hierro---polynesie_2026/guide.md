# Bac technologique STI2D — Corrigé Bac STI2D-2I2D - 2026 - EE - Station hydro-éolienne de l’île d’El Hierro - Polynésie 2026 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/8c7e38789aabeb1124e65b1a1883bc2e8202e7ec#diff-7d2ae8441e8eaba01382f1b421973247c3c99b835a53771aba8650ebb0e28c25) |

## Présentation du sujet

À El Hierro, le vent peut souffler très fort quand l’île consomme peu. À l’inverse, une pointe de demande peut survenir quand les éoliennes tournent au ralenti. **Comment décaler dans le temps l’utilisation de l’électricité produite ?** La station de transfert d’énergie par pompage (STEP) stocke de l’eau en altitude. Les véhicules électriques offrent une autre possibilité de stockage.

L’épreuve dure **3 h 30**. Les deux parties sont indépendantes, à traiter sur des copies séparées. Tous les documents réponses sont à rendre.

| Partie | Temps indicatif | Travail à prévoir |
|---|---|---|
| Commune, 14 points | 2 h 30 | Vérifier les besoins en eau, la puissance et l’autonomie de la STEP. Calculer un bilan carbone, étudier le véhicule-réseau et décoder une mesure. |
| Énergies et environnement, 6 points | 1 h | Choisir turbines et pompes sur des abaques. Exploiter les courbes du véhicule sur un cycle urbain. |

Sur les **32 questions**, plusieurs se traitent par lecture directe, notamment 1.1, 1.2, 3.1, 5.1 et B.3. La difficulté principale est le choix des données. Certaines questions fixent une nouvelle valeur pour poursuivre le raisonnement. En partie B, réserver du temps aux trois documents DRS3 à DRS5, qui décrivent le même véhicule sous trois angles différents.

## Partie commune (14 points)

## Partie 1 — Pourquoi la station hydro-éolienne s’inscrit-elle dans une démarche de développement durable ?

L’eau dessalée est stockée en hauteur. Elle sert à l’irrigation et participe au stockage d’énergie. La question est de savoir si la capacité obtenue après terrassement suffit encore à l’agriculture.

**Rappel de cours.** Un diagramme d’exigences indique ce que le système doit réaliser. Les sous-exigences précisent les critères mesurables. Un diagramme de définition de blocs décrit les composants et leurs caractéristiques.

### Q1.1

> [!INDICATION]
> Dans le DT1, lire les cinq exigences rattachées à l’autonomie de l’île. Chercher celle qui concerne un rejet, celle qui concerne le service rendu aux habitants et celle qui concerne une dépense.

#### Solution

Un argument par pilier suffit. Le lien entre l’exigence et son effet sur l’île justifie le classement.

| Pilier | Repère du DT1 | Justification |
|---|---|---|
| Environnemental | **1.1** | Produire une partie de l’électricité grâce au vent limite la combustion de diesel et les émissions de CO₂. |
| Sociétal | **1.2** | Disposer d’eau douce en altitude permet aux agriculteurs d’irriguer leurs terres. |
| Économique | **1.4** | Réduire les importations de diesel diminue les frais d’acheminement du combustible jusqu’à l’île. |

Le développement des énergies renouvelables, exigence **1.3**, convient aussi pour le pilier environnemental.

### Q1.2

> [!INDICATION]
> Relever dans le DT2 l’attribut « Volume » du réservoir relié à l’irrigation. Dans le DT1, descendre d’un niveau sous l’exigence d’autonomie en eau douce.

#### Solution

Le DT2 annonce **556 000 m³** pour le réservoir haut. L’exigence 1.2.1 du DT1 chiffre à 350 000 m³ les besoins annuels de l’agriculture. La différence représente la marge disponible si le bassin est plein.

$$
\begin{aligned}
\Delta V_{\text{prévue}} &= V_{\text{prévu}}-V_{\text{besoin}}\\
&= (556\,000-350\,000)\ \mathrm{m^3}\\
&= \boxed{206\,000\ \mathrm{m^3}}
\end{aligned}
$$

Le réservoir prévu peut donc contenir l’équivalent de toute l’eau nécessaire à une année d’irrigation.

### Q1.3

> [!INDICATION]
> Les photographies du DT3 donnent deux dimensions différentes. Déterminer d’abord l’aire de la surface libre dans le modèle rectangulaire.

> [!INDICATION]
> Pour conclure, choisir entre les deux volumes de la question précédente celui qui sert de seuil à satisfaire.

#### Solution

La première mesure donne la longueur de 264,19 m et la seconde la largeur de 113,78 m. On assimile le bassin à un pavé droit de profondeur 12 m.

$$
\begin{aligned}
S &= L\ell\\
&= 264{,}19\times113{,}78\ \mathrm{m^2}\\
&\approx 30\,060\ \mathrm{m^2}\\
V_{\text{sup}} &= L\ell h\\
&= 264{,}19\times113{,}78\times12\ \mathrm{m^3}\\
&\approx \boxed{360\,714\ \mathrm{m^3}}
\end{aligned}
$$

La capacité estimée dépasse le besoin agricole d’environ 10 714 m³, soit une marge d’environ 3,1 %. **L’exigence 1.2.1 reste satisfaite dans ce modèle.**

> [!METHODE]
> Pour juger un dimensionnement, distinguer la valeur prévue, la valeur obtenue et le besoin. Ici, le terrassement réduit fortement la capacité et laisse une marge positive. La forme irrégulière visible sur le DT3 explique pourquoi cette marge reste une estimation.

## Partie 2 — La centrale hydroélectrique de la station répond-elle aux appels de puissance électrique de l’île ?

La STEP se comporte comme une réserve rechargeable. Il faut vérifier séparément la durée pendant laquelle elle peut fournir de l’énergie et la puissance qu’elle peut délivrer à un instant donné.

**Rappel de cours.** Une masse $m$ qui descend d’une hauteur $h$ perd une énergie potentielle $mgh$. À puissance constante, l’énergie transférée est $E=P\Delta t$. Une puissance en MW multipliée par une durée en heures donne une énergie en MWh.

### Q2.1

> [!INDICATION]
> Suivre l’eau du bassin amont jusqu’à la turbine. À partir de la turbine, suivre ce qui tourne, puis ce qui transporte l’électricité.

> [!INDICATION]
> Sur le DR1, la flèche entre les deux cases « Convertir » porte déjà la mention « énergie mécanique ». Quelle machine reçoit cette énergie et la transforme en électricité ?

#### Solution

En turbinage, l’eau quitte le réservoir supérieur. Sous l’effet de la différence d’altitude, elle circule dans la conduite forcée, entraîne la turbine et fait tourner l’alternateur.

| Fonction | Constituant | Énergie en sortie |
|---|---|---|
| Stocker et alimenter | Réservoir supérieur | Potentielle de pesanteur |
| Distribuer | Conduite forcée | Hydraulique |
| Convertir | Turbine | Mécanique de rotation |
| Convertir | Alternateur | Électrique |
| Transmettre | Réseau électrique | Électrique vers les usagers |

Dans le **DR1**, les quatre étiquettes entre constituants sont, dans l’ordre, **potentielle, hydraulique, mécanique, électrique**.

> [!PIEGE]
> Les pompes servent à reconstituer la réserve pendant les périodes de surplus éolien. Elles ne figurent pas sur le trajet de l’énergie en turbinage.

### Q2.2

> [!INDICATION]
> La même quantité d’eau doit pouvoir quitter le réservoir haut et être accueillie dans le réservoir bas. Comparer leurs capacités.

> [!INDICATION]
> Le produit masse volumique × volume donne une masse. Pour convertir ensuite des joules en MWh, combiner le nombre de secondes dans une heure avec le préfixe méga.

#### Solution

L’eau passe de l’altitude 714 m à l’altitude 54 m d’après le DT2. Seule la différence intervient.

$$
\begin{aligned}
h &= z_{\text{sup}}-z_{\text{inf}}\\
&= (714-54)\ \mathrm{m}\\
&= \boxed{660\ \mathrm{m}}
\end{aligned}
$$

Même après les travaux, le réservoir supérieur peut contenir plus d’eau que le bassin inférieur. La capacité du bassin inférieur, **150 000 m³**, fixe donc le volume maximal turbinable.

$$
\begin{aligned}
m &= \rho V_{\text{inf}}\\
&= 1\,000\times150\,000\ \mathrm{kg}\\
&= 1{,}50\times10^8\ \mathrm{kg}\\
W_{p,\max} &= mgh\\
&= 1{,}50\times10^8\times9{,}81\times660\ \mathrm{J}\\
&= 9{,}7119\times10^{11}\ \mathrm{J}
\end{aligned}
$$

Un watt correspond à un joule par seconde. Un mégawattheure représente donc $10^6\times3\,600$ joules.

$$
\begin{aligned}
W_{p,\max} &= \frac{9{,}7119\times10^{11}}{3{,}6\times10^9}\ \mathrm{MWh}\\
&= \boxed{269{,}775\ \mathrm{MWh}}
\end{aligned}
$$

> [!METHODE]
> Pour contrôler la conversion, repartir du résultat en MWh. En multipliant par 3,6 milliards, on doit retrouver l’énergie en joules.

### Q2.3

> [!INDICATION]
> Identifier ce que la STEP reçoit de l’eau et ce qu’elle fournit au réseau. Écrire le rendement comme un rapport entre ces deux énergies.

#### Solution

La chute de l’eau fournit l’énergie d’entrée. La production électrique est l’énergie utile. Le rendement vaut

$$
\eta=\frac{W_{e,\max}}{W_{p,\max}}
$$

Il suffit de multiplier les deux membres par l’énergie potentielle pour isoler la production électrique.

$$
\begin{aligned}
W_{e,\max} &= \eta W_{p,\max}\\
&= 0{,}85\times269{,}775\ \mathrm{MWh}\\
&\approx \boxed{229{,}3\ \mathrm{MWh}}
\end{aligned}
$$

La différence, environ 40,5 MWh, représente les pertes du turbinage.

### Q2.4

> [!INDICATION]
> Mettre la consommation annuelle et la réserve dans la même unité. Quelle fraction de la consommation annuelle représente une journée moyenne ?

#### Solution

L’île consomme 42 GWh par an, soit 42 000 MWh. Une journée moyenne exige donc

$$
\begin{aligned}
E_{\text{jour}} &= \frac{E_{\text{an}}}{365}\\
&= \frac{42\,000}{365}\ \mathrm{MWh}\\
&\approx 115{,}1\ \mathrm{MWh}
\end{aligned}
$$

La suite de l’énoncé retient 230 MWh pour la réserve. Le nombre de journées moyennes couvertes vaut

$$
\begin{aligned}
n_{\text{jours}} &= \frac{W_{e,\max}}{E_{\text{jour}}}\\
&\approx \frac{230}{115{,}1}\\
&\approx \boxed{2{,}0}
\end{aligned}
$$

**Deux jours de consommation moyenne** peuvent être couverts à partir d’une réserve pleine, sans nouvel apport éolien.

### Q2.5

> [!INDICATION]
> La donnée du bloc « Turbine » du DT2 concerne une machine. Chercher la multiplicité indiquée sur la liaison de ce bloc avec la centrale.

#### Solution

Les quatre groupes alimentent le même réseau. Leurs puissances électriques s’additionnent.

$$
\begin{aligned}
P_{\max} &= nP_{\text{unitaire}}\\
&= 4\times2{,}83\ \mathrm{MW}\\
&= \boxed{11{,}32\ \mathrm{MW}}
\end{aligned}
$$

L’appel de puissance maximal est de 7,5 MW. La marge de 3,82 MW permet à la STEP de **répondre à la pointe de demande** lorsque l’eau est disponible.

> [!METHODE]
> Pour savoir combien de temps durerait la réserve si la pointe se prolongeait, diviser 230 MWh par 7,5 MW. On trouve 30,7 h environ. La différence avec les deux journées précédentes vient de l’augmentation de la puissance appelée.

## Partie 3 — La station hydro-éolienne permet-elle d’atteindre les objectifs fixés par les exploitants ?

Deux objectifs figurent dans le DT1. L’un porte sur la fraction d’électricité renouvelable, l’autre sur une quantité de CO₂ évitée. Les deux critères peuvent conduire à des conclusions différentes.

**Rappel de cours.** Une proportion se calcule en divisant la partie par le tout sur une même période. Une intensité carbone donne la masse de gaz à effet de serre, exprimée en équivalent CO₂, associée à une unité d’énergie produite.

### Q3.1

> [!INDICATION]
> Placer une séparation entre décembre 2023 et janvier 2024 sur le DT4. Repérer, dans chaque année, le point le plus haut et le point le plus bas, puis comparer les deux années.

#### Solution

Chaque point correspond à un mois, même lorsque son nom n’est pas imprimé sur l’axe. Pour 2024, les valeurs exactes sont disponibles dans la dernière colonne du DT5.

| Année | Production éolienne la plus forte | Production éolienne la plus faible |
|---|---|---|
| 2023 | Août, environ 3 750 MWh | Octobre, environ 650 MWh |
| 2024 | Août, 5 371 MWh | Novembre, 367 MWh |

Pour les 24 mois réunis, on retient **août 2024 au maximum et novembre 2024 au minimum**.

### Q3.2

> [!INDICATION]
> Recopier dans le DR2 les valeurs des deux colonnes utiles du DT5. Pour la ligne de l’année, réfléchir au poids respectif d’un mois où la production est forte et d’un mois où elle est faible.

> [!INDICATION]
> Relire la fin de l’exigence 1.3.1. Sur quelle durée faut-il garantir le taux annoncé ?

#### Solution

Dans le bilan du DT5, l’éolien est la source renouvelable. L’eau remontée grâce au vent restitue une partie de l’énergie déjà produite. Ajouter l’électricité de turbinage à l’éolien conduirait à compter deux fois une partie de la production.

La part renouvelable est le rapport suivant, à exprimer en pourcentage.

$$
r=\frac{E_{\text{éolien}}}{E_{\text{total}}}
$$

Pour juillet, on obtient par exemple

$$
\begin{aligned}
r_{\text{juillet}} &= \frac{4\,911}{6\,119}\\
&\approx 0{,}8026\\
&= 80{,}26\ \%
\end{aligned}
$$

En procédant de la même façon sur les deux autres lignes, on complète le **DR2**.

| Période | Production totale (MWh) | Éolien (MWh) | Part renouvelable |
|---|---:|---:|---:|
| Juillet 2024 | 6 119 | 4 911 | 80,26 % |
| Décembre 2024 | 4 560 | 1 921 | 42,13 % |
| Année 2024 | 63 677 | 31 845 | 50,01 % |

Les valeurs arrondies au pourcentage entier sont **80 %, 42 % et 50 %**. En juillet le seuil est franchi de peu. Décembre suffit à montrer que **les 80 % exigés tout au long de l’année ne sont pas atteints**.

> [!PIEGE]
> Le pourcentage annuel s’obtient avec les deux totaux annuels. Une moyenne simple des douze pourcentages donnerait le même poids à tous les mois, alors que les quantités d’électricité produites diffèrent.

### Q3.3

> [!INDICATION]
> Pour chaque filière, écrire côte à côte son énergie annuelle du DT5 et son intensité carbone du DT6. Vérifier les préfixes des unités avant de multiplier.

> [!INDICATION]
> Calculer d’abord la masse émise pour 1 MWh. Quelle masse en kilogrammes obtient-on avec une intensité exprimée en grammes par kWh ?

#### Solution

Le DT6 donne **956 g éq. CO₂/kWh pour le diesel** et **13 g éq. CO₂/kWh pour l’éolien**. Ces nombres expriment aussi les masses en kilogrammes pour 1 MWh, puisque 1 MWh contient 1 000 kWh et que 1 kg contient 1 000 g.

Pour obtenir des tonnes à partir des MWh du DT5, il reste à diviser le produit par 1 000.

$$
m\ (\mathrm{t})=\frac{E\ (\mathrm{MWh})\times i\ (\mathrm{g/kWh})}{1\,000}
$$

Pour la production diesel,

$$
\begin{aligned}
m_{\text{diesel}} &= \frac{31\,832\times956}{1\,000}\ \mathrm{t}\\
&= 30\,431{,}392\ \mathrm{t}
\end{aligned}
$$

Pour la production éolienne,

$$
\begin{aligned}
m_{\text{éolien}} &= \frac{31\,845\times13}{1\,000}\ \mathrm{t}\\
&= 413{,}985\ \mathrm{t}
\end{aligned}
$$

L’addition donne le bilan annuel.

$$
\begin{aligned}
m_{\text{2024}} &= m_{\text{diesel}}+m_{\text{éolien}}\\
&= 30\,845{,}377\ \mathrm{t}
\end{aligned}
$$

La production électrique de l’île représente donc **environ 30 845 t éq. CO₂** en 2024.

> [!METHODE]
> Un contrôle rapide consiste à arrondir la production éolienne à 32 000 MWh. À 13 kg par MWh, on attend 416 000 kg, soit un peu plus de 400 t. Ce calcul repère facilement un décalage de virgule.

### Q3.4

> [!INDICATION]
> Pour que la comparaison soit équitable, conserver la quantité totale d’électricité produite en 2024. Seule son origine change.

> [!INDICATION]
> On peut contrôler le gain en se demandant combien de grammes de CO₂ sont évités chaque fois que 1 kWh éolien remplace 1 kWh diesel.

#### Solution

Dans le scénario tout-diesel, chaque kWh du total annuel a l’intensité carbone de la production thermique.

$$
\begin{aligned}
m_{\text{tout diesel}} &= \frac{E_{\text{total}}i_{\text{diesel}}}{1\,000}\\
&= \frac{63\,677\times956}{1\,000}\ \mathrm{t}\\
&= 60\,875{,}212\ \mathrm{t}
\end{aligned}
$$

On soustrait les émissions réellement associées aux deux filières de 2024.

$$
\begin{aligned}
\Delta m &= m_{\text{tout diesel}}-m_{\text{2024}}\\
&= (60\,875{,}212-30\,845{,}377)\ \mathrm{t}\\
&= 30\,029{,}835\ \mathrm{t}
\end{aligned}
$$

Le gain d’environ **30 030 t éq. CO₂** est supérieur aux 17 500 t annuelles du DT1. **L’exigence 1.1.1 est satisfaite**, même si la part d’énergies renouvelables reste inférieure à l’objectif.

> [!METHODE]
> Chaque kWh éolien remplace un kWh diesel et fait économiser 943 g éq. CO₂. Multiplier les 31 845 MWh éoliens par 943 kg/MWh redonne directement la masse évitée, en kilogrammes.

## Partie 4 — La technologie V2G peut-elle répondre à l’accroissement de l’autonomie énergétique de l’île ?

Le véhicule-réseau, ou V2G, permet de restituer au réseau une partie de l’énergie stockée dans les voitures. Il faut d’abord retrancher l’énergie du déplacement et préserver la charge minimale de chaque batterie.

**Rappel de cours.** À vitesse constante en ligne droite, les forces se compensent. Quand la force motrice et la vitesse ont même direction et même sens, leur produit donne la puissance mécanique. La durée intervient ensuite pour passer à l’énergie.

### Q4.1

> [!INDICATION]
> Une pente de 5 % correspond à un dénivelé de 5 m pour 100 m parcourus horizontalement. Quelle fonction trigonométrique fait intervenir ces deux côtés du triangle ?

> [!INDICATION]
> Projeter le poids sur la pente. Dans le sens de la montée, quelles autres forces faut-il compenser pour conserver la vitesse ?

#### Solution

Le pourcentage de pente fixe la tangente de l’angle. On en déduit

$$
\begin{aligned}
\tan\alpha &= \frac{5}{100}\\
\alpha &= \arctan(0{,}05)\\
&\approx 2{,}86^\circ
\end{aligned}
$$

Le poids est dirigé verticalement vers le bas. Dans le bilan fourni, $P_x$ désigne la valeur positive de la force qui s’oppose à la montée. Avec la masse du véhicule et du pilote du DT7,

$$
\begin{aligned}
P_x &= mg\sin\alpha\\
&= 1\,500\times9{,}81\times\sin(\arctan(0{,}05))\ \mathrm{N}\\
&\approx \boxed{734{,}8\ \mathrm{N}}
\end{aligned}
$$

Il faut ajouter la traînée de l’air et la résistance au roulement.

$$
\begin{aligned}
F_{\text{motrice}} &= F_{\text{traînée}}+F_{\text{roulement}}+P_x\\
&\approx (55{,}5+178+734{,}8)\ \mathrm{N}\\
&\approx \boxed{968{,}3\ \mathrm{N}}
\end{aligned}
$$

> [!PIEGE]
> Arrondir l’angle à 3° avant de calculer le sinus conduit à environ 770 N. Conserver la valeur de l’arctangente en mémoire évite cette erreur. Un contrôle simple est que le sinus de cet angle aigu doit être légèrement inférieur à sa tangente, qui vaut 0,05.

### Q4.2

> [!INDICATION]
> Relever la force fixée juste avant la question. Quelle unité de vitesse donne des watts quand on la multiplie par des newtons ?

> [!INDICATION]
> L’électricité entre dans la chaîne et le mouvement est obtenu aux roues. Identifier la plus grande des deux puissances avant d’utiliser le rendement.

#### Solution

La question impose de prendre **1 000 N**. Comme 1 km contient 1 000 m et 1 h contient 3 600 s, on divise la vitesse en km/h par 3,6.

$$
\begin{aligned}
v &= \frac{40}{3{,}6}\ \mathrm{m/s}\\
&\approx 11{,}11\ \mathrm{m/s}\\
P &= Fv\\
&= 1\,000\times\frac{40}{3{,}6}\ \mathrm{W}\\
&\approx \boxed{11{,}1\ \mathrm{kW}}
\end{aligned}
$$

Seulement 80 % de la puissance prélevée à la batterie est disponible aux roues.

$$
\begin{aligned}
\eta &= \frac{P}{P_e}\\
P_e &= \frac{P}{\eta}\\
&= \frac{1\,000\times40}{3{,}6\times0{,}80}\ \mathrm{W}\\
&\approx \boxed{13{,}9\ \mathrm{kW}}
\end{aligned}
$$

L’écart d’environ 2,8 kW correspond aux pertes dans la chaîne de puissance.

### Q4.3

> [!INDICATION]
> Pour l’aller, utiliser la puissance moyenne mesurée et exprimer la durée en heures. Traduire ensuite « 35 % de moins » par un coefficient multiplicateur.

> [!INDICATION]
> Dans les 41 kWh disponibles au départ, réserver d’abord la fraction qui doit rester dans la batterie. Répartir le reste entre le déplacement et le réseau.

#### Solution

La mesure imposée pour le trajet vaut 14 000 W, soit 14 kW. La durée de 25 min est une fraction d’heure.

$$
\begin{aligned}
W_{\text{aller}} &= P_{\text{moy}}\,\Delta t\\
&= 14\times\frac{25}{60}\ \mathrm{kWh}\\
&\approx \boxed{5{,}83\ \mathrm{kWh}}
\end{aligned}
$$

La récupération d’énergie réduit la dépense au retour. Il reste à fournir 65 % de ce qui a été consommé à l’aller.

$$
\begin{aligned}
W_{\text{retour}} &= (1-0{,}35)W_{\text{aller}}\\
&= 0{,}65\times14\times\frac{25}{60}\ \mathrm{kWh}\\
&\approx \boxed{3{,}79\ \mathrm{kWh}}
\end{aligned}
$$

L’énergie consommée sur l’aller-retour, calculée avant tout arrondi, vaut 9,625 kWh. La décharge maximale autorise à prélever 80 % de l’énergie initiale. Il faut donc laisser 8,2 kWh dans la batterie.

$$
\begin{aligned}
W_{\text{rest}} &= 0{,}80\,W_{\text{batterie}}-W_{\text{aller}}-W_{\text{retour}}\\
&= (0{,}80\times41-9{,}625)\ \mathrm{kWh}\\
&= 23{,}175\ \mathrm{kWh}
\end{aligned}
$$

Le véhicule peut donc restituer au réseau **environ 23,18 kWh**.

> [!PIEGE]
> Au retour, la batterie contient encore 31,375 kWh. Sur cette quantité, 8,2 kWh doivent rester en réserve. Appliquer 80 % à la charge restante changerait la définition du seuil, qui porte sur la capacité totale.

### Q4.4

> [!INDICATION]
> Isoler les deux journées supplémentaires. Exprimer la puissance de l’île en kW pour travailler dans la même unité d’énergie que celle des voitures.

> [!INDICATION]
> Tester l’entier immédiatement inférieur au nombre de voitures calculé. La flotte fournit-elle encore toute l’énergie demandée ?

#### Solution

La puissance de 5,2 MW représente 5 200 kW. Deux journées comptent 48 heures. La quantité d’énergie à apporter est donc

$$
\begin{aligned}
W_{\text{supp}} &= P_{\text{moy}}\,\Delta t\\
&= 5\,200\times48\ \mathrm{kWh}\\
&= \boxed{249\,600\ \mathrm{kWh}}
\end{aligned}
$$

Avec la valeur moyenne imposée de 23 kWh par voiture, on obtient

$$
\begin{aligned}
\frac{W_{\text{supp}}}{W_{\text{voiture}}} &= \frac{249\,600}{23}\\
&\approx 10\,852{,}17
\end{aligned}
$$

Une flotte de 10 852 véhicules fournirait 249 596 kWh. Il manquerait 4 kWh. Il faut donc **au moins 10 853 voitures**.

Pour une population de 11 000 habitants, il faudrait presque une voiture électrique par personne, chaque voiture étant disponible et raccordée avec la réserve prévue. **Compter uniquement sur le V2G pour fournir deux jours supplémentaires paraît irréaliste.**

> [!METHODE]
> Quand une installation doit couvrir un besoin minimal, arrondir le nombre d’unités par excès. Pour un nombre de trajets réalisables avec une batterie donnée, on fera l’inverse, car on ne peut pas dépasser la charge utilisable.

## Partie 5 — Comment le système d’information permet-il la supervision du parc éolien ?

Les éoliennes échangent des données avec le centre de contrôle. Il faut identifier la bonne interface réseau, vérifier que toutes les machines peuvent disposer d’une adresse, puis interpréter l’octet envoyé par un capteur.

**Rappel de cours.** Une adresse IPv4 comporte 32 bits regroupés en quatre octets. Le nombre écrit après la barre oblique est la longueur du préfixe commun au réseau. Les bits restants identifient les machines à l’intérieur de ce réseau.

### Q5.1

> [!INDICATION]
> Repérer le serveur exploitant sur le DT8. Suivre le type de trait qui le relie à l’éolienne 5, puis lire l’étiquette de l’interface correspondante.

#### Solution

L’éolienne a deux interfaces. Le trait en tirets rejoint le réseau exploitant `172.16.32.0/20`. L’adresse de l’éolienne sur cette liaison est **`172.16.32.25/20`**. L’adresse `172.16.16.42/20` appartient à la liaison installateur.

> [!PIEGE]
> Chaque étiquette donne aussi une adresse physique en hexadécimal. L’adresse IPv4 recherchée se reconnaît à ses quatre nombres décimaux séparés par des points.

### Q5.2

> [!INDICATION]
> Écrire 20 bits à 1, puis compléter le masque jusqu’à 32 bits par des zéros. Où la séparation entre réseau et machines se trouve-t-elle dans le troisième octet ?

> [!INDICATION]
> Conserver les bits du préfixe. Pour trouver les deux bornes du bloc, faire varier tous les bits réservés aux hôtes, y compris ceux du troisième octet.

#### Solution

Le DT1 prévoit jusqu’à 2 500 machines par réseau. Avec 11 bits d’hôte, les deux adresses réservées laissent $2^{11}-2$, soit 2 046 adresses utilisables. Il faut donc au moins 12 bits d’hôte. C’est ce que fournit le préfixe `/20` relevé sur le DT8.

Le masque du réseau exploitant s’obtient en regroupant les bits par huit.

| Octet | Écriture binaire du masque | Valeur décimale |
|---|---|---:|
| 1 | `11111111` | 255 |
| 2 | `11111111` | 255 |
| 3 | `11110000` | 240 |
| 4 | `00000000` | 0 |

Dans le troisième octet, la somme des poids des bits à 1 vaut $128+64+32+16$, soit 240. Le masque est donc **`255.255.240.0`**.

Le nombre 32 s’écrit `00100000` en binaire. Ses quatre premiers bits `0010` sont fixés. Les quatre derniers peuvent aller de `0000` à `1111`. Le troisième octet va donc de 32 à 47 et le quatrième de 0 à 255.

| Rôle | Adresse | Construction |
|---|---|---|
| Réseau | `172.16.32.0` | Tous les bits d’hôte à 0 |
| Première machine | **`172.16.32.1`** | Adresse qui suit celle du réseau |
| Dernière machine | **`172.16.47.254`** | Adresse qui précède la diffusion |
| Diffusion | **`172.16.47.255`** | Tous les bits d’hôte à 1 |

> [!METHODE]
> Le pas des blocs dans le troisième octet vaut $256-240$, soit 16. Le bloc qui commence à 32 s’arrête juste avant celui qui commence à 48. Le DT8 montre justement le réseau de gestion `172.16.48.0/20`.

### Q5.3

> [!INDICATION]
> Compter les positions laissées libres par le masque. Parmi les combinaisons possibles, lesquelles ont un rôle collectif dans ce réseau ?

#### Solution

Il reste $32-20$, soit 12 bits d’hôte. Chacun peut prendre deux valeurs. Les combinaisons tout à zéro et tout à un sont occupées par les adresses de réseau et de diffusion.

$$
\begin{aligned}
N_{\text{hôtes}} &= 2^{12}-2\\
&= 4\,096-2\\
&= \boxed{4\,094}
\end{aligned}
$$

L’exigence 1.5.1 prévoit jusqu’à 2 500 machines connectées par réseau. **La capacité d’adressage est suffisante**, avec 1 594 adresses de marge.

### Q5.4

> [!INDICATION]
> Inscrire les puissances de deux au-dessus des huit bits, en plaçant le poids 1 à droite. Ne retenir que les colonnes dont le bit vaut 1.

> [!INDICATION]
> Sur le DT9, partir de la valeur décimale en abscisse et remonter jusqu’à la droite. On peut vérifier la lecture grâce à la pente de la droite.

#### Solution

| Poids | 128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Bit reçu | 0 | 1 | 1 | 0 | 0 | 1 | 1 | 1 |

$$
\begin{aligned}
d &= 64+32+4+2+1\\
&= \boxed{103}
\end{aligned}
$$

La droite de conversion passe par l’origine. Le code 200 correspond à 100 °C, soit 0,5 °C par unité de code.

$$
\begin{aligned}
T &= 0{,}5\,d\ ^\circ\mathrm{C}\\
&= 0{,}5\times103\ ^\circ\mathrm{C}\\
&= 51{,}5\ ^\circ\mathrm{C}
\end{aligned}
$$

On lit ainsi **environ 52 °C** au réducteur. Le seuil de 80 °C n’est pas dépassé. **Aucun échauffement anormal n’est détecté au moment de la mesure.**

## Partie spécifique — Énergies et environnement (6 points)

## Partie A — Comment valider les solutions techniques en turbinage et en pompage de la centrale hydroélectrique ?

En turbinage, la hauteur de chute permet de produire de l’électricité. En pompage, il faut au contraire apporter de l’énergie pour remonter l’eau de 660 m. Les deux études utilisent le même dénivelé.

**Rappel de cours.** Un abaque de sélection relie les conditions de fonctionnement aux familles de machines. Sur une échelle logarithmique, deux graduations principales successives correspondant à des puissances de dix délimitent une décennie. Il faut lire les graduations intermédiaires avant de placer une valeur.

### QA.1

> [!INDICATION]
> Dans le DTS1, distinguer le débit d’une turbine du débit de vidange du bassin. Rechercher ensuite les axes qui portent le débit et la hauteur dans le DRS1.

#### Solution

Le bloc détaillé « Turbine » du DTS1 donne, pour **une seule machine**,

$$
Q_t=0{,}50\ \mathrm{m^3/s}
$$

$$
P_{\text{unitaire}}=2{,}83\ \mathrm{MW}
$$

Sur le DRS1, on procède en deux traits.

1. Sur l’axe horizontal des hauteurs, situer 660 m entre 500 et 700 m, près de 700 m. Tracer la verticale.
2. Sur l’axe vertical des débits, partir de la graduation 0,5 m³/s. Tracer l’horizontale jusqu’à la verticale précédente.

Le point obtenu tombe dans le domaine **Pelton**. Une grande hauteur de chute associée à un débit unitaire modéré convient à cette technologie.

Traits de construction sur un extrait du DRS1, en échelles logarithmiques.

```text
      Q (m³/s)
 1,00 ┤
      │
 0,50 ├────────────────────────────────────● Pelton
      │                                    │
      │                                    │
      │                                    │
      │                                    │
 0,10 └────────────────────────────────────┴───────┘ H (m)
     100                                  660    1 000
```

> [!METHODE]
> Le DTS1 donne aussi le débit de vidange du réservoir haut. Quatre débits unitaires de 0,50 m³/s donnent bien les 2 m³/s indiqués pour le réservoir. Ce contrôle permet de distinguer débit unitaire et débit total.

### QA.2

> [!INDICATION]
> Repérer le nombre de turbines sur le diagramme de définition de blocs. Comparer la somme de leurs puissances nominales à la demande la plus élevée.

#### Solution

Le DTS1 indique **quatre turbines** de 2,83 MW. Lorsqu’elles fonctionnent toutes à pleine puissance,

$$
\begin{aligned}
P_{\max} &= nP_{\text{unitaire}}\\
&= 4\times2{,}83\ \mathrm{MW}\\
&= \boxed{11{,}32\ \mathrm{MW}}
\end{aligned}
$$

**La centrale peut couvrir un appel de 7,5 MW.** Deux turbines fourniraient au plus 5,66 MW et trois pourraient en fournir 8,49. Il faut donc au minimum trois turbines disponibles pour cette pointe.

### QA.3

> [!INDICATION]
> Lire la note placée sous le DTS1 pour identifier l’ordre des deux débits. Sur le DRS2, vérifier quel axe représente la hauteur.

> [!INDICATION]
> Les deux débits sont compris dans la même décennie. Placer les deux points pour une même hauteur de refoulement et rechercher le domaine qui les contient tous les deux.

#### Solution

Dans le bloc « Pompe », le premier nombre est le débit maximal. En les classant par ordre croissant, on trouve

$$
Q_{p,\min}=0{,}138\ \mathrm{m^3/s}
$$

$$
Q_{p,\max}=0{,}46\ \mathrm{m^3/s}
$$

Le DRS2 porte le **débit en abscisse** et la **hauteur manométrique en ordonnée**. La hauteur de refoulement vaut 660 m de colonne d’eau.

- Entre 0,1 et 1 m³/s, tracer les deux verticales correspondant à 0,138 et 0,46 m³/s.
- Entre 100 et 1 000 m de colonne d’eau, tracer l’horizontale à 660 m.
- Lire le nom de la zone aux deux intersections. La plage de fonctionnement correspond aux **pompes centrifuges**.

Traits de construction sur un extrait du DRS2, en échelles logarithmiques.

```text
       H (m de colonne d’eau)
 1 000 ┤
   660 ├─────●──────────────────────●  Centrifuges
       │     │                      │
       │     │                      │
       │     │                      │
       │     │                      │
   100 └─────┴──────────────────────┴──────────────┘ Q (m³/s)
      0,1  0,138                  0,46             1
```

> [!PIEGE]
> Les axes du DRS2 sont inversés par rapport à ceux du DRS1. Sur chacun des deux graphiques, commencer par inscrire les unités au bout des traits de construction.

### QA.4

> [!INDICATION]
> Chercher la fraction de production éolienne encore disponible après l’alimentation directe des usagers. Le rendement des pompes interviendra à l’étape suivante.

#### Solution

Les cinq éoliennes délivrent ensemble 11,5 MW dans la situation étudiée. La part directement injectée sur le réseau vaut

$$
\begin{aligned}
P_{\text{directe}} &= 0{,}60\,P_{\text{éolien}}\\
&= 0{,}60\times11{,}5\ \mathrm{MW}\\
&= 6{,}9\ \mathrm{MW}
\end{aligned}
$$

Il reste pour le pompage

$$
\begin{aligned}
P_e &= P_{\text{éolien}}-P_{\text{directe}}\\
&= (11{,}5-6{,}9)\ \mathrm{MW}\\
&= \boxed{4{,}6\ \mathrm{MW}}
\end{aligned}
$$

Cette valeur est la puissance électrique que le parc peut consacrer aux pompes avec la répartition retenue.

### QA.5

> [!INDICATION]
> Faire un sous-total pour chaque famille de pompes. Vérifier que les deux sous-totaux couvrent bien les huit machines.

> [!INDICATION]
> Si les valeurs nominales désignent la puissance utile, de quel côté de l’ensemble moteur-pompe faut-il appliquer le rendement pour trouver la puissance électrique absorbée ?

#### Solution

On convertit les valeurs de la page 19 en MW. Les deux familles ont des puissances unitaires et des effectifs différents.

| Pompes | Nombre | Puissance unitaire | Sous-total |
|---|---:|---:|---:|
| Petites | 6 | 0,5 MW | 3,0 MW |
| Grandes | 2 | 1,5 MW | 3,0 MW |
| **Ensemble** | **8** | | **6,0 MW** |

Le bloc « Pompe » du DTS1 indique un rendement de **0,72**. En prenant les puissances nominales comme puissances utiles, on obtient

$$
\begin{aligned}
P_{\text{utile}} &= \eta P_{\text{abs}}\\
P_{\text{abs}} &= \frac{P_{\text{utile}}}{\eta}\\
&= \frac{6{,}0}{0{,}72}\ \mathrm{MW}\\
&\approx \boxed{8{,}33\ \mathrm{MW}}
\end{aligned}
$$

Avec 4,6 MW, il manque environ 3,73 MW électriques. **Le solde éolien ne peut pas faire fonctionner les huit pompes à pleine puissance simultanément.** Si les plaques indiquaient déjà les puissances électriques absorbées, il faudrait directement 6 MW, ce qui conduirait à la même conclusion.

> [!METHODE]
> On peut faire le calcul dans l’autre sens. Les 4,6 MW électriques disponibles permettent de fournir environ 3,31 MW utiles à 72 % de rendement. Cela suffit pour un groupe de 3 MW, par exemple les six petites pompes seules.

## Partie B — Comment caractériser la réversibilité de la chaîne de puissance d’un véhicule électrique lors d’un trajet urbain tout en évitant une décharge profonde de sa batterie ?

Le véhicule tire de l’énergie de sa batterie en traction et peut lui en restituer en freinage. Les courbes du DTS2 permettent d’observer ces échanges côté électrique et côté mécanique pendant le même trajet de 100 s.

**Rappel de cours.** À chaque liaison de puissance, une grandeur d’effort et une grandeur de flux ont pour produit une puissance. Son signe renseigne sur le sens du transfert si l’on conserve la même convention sur tout le trajet.

### QB.1

> [!INDICATION]
> Suivre les flèches du DRS3 à partir de la batterie. À quelle étape apparaît la rotation ? À quelle étape le rapport entre couple et vitesse est-il adapté aux roues ?

#### Solution

En marche motrice, la batterie est la source électrique. La commande du modulateur règle la puissance envoyée au moteur. Le moteur entraîne ensuite le réducteur, qui adapte la rotation aux roues.

| Fonction technique | Composant à inscrire entre parenthèses | Forme de puissance après le composant |
|---|---|---|
| **Alimenter** | (batterie) | Électrique |
| **Moduler** | (modulateur) | Électrique modulée |
| **Convertir** | (moteur) | Mécanique de rotation |
| **Transmettre** | (réducteur) | Mécanique de rotation adaptée |

Le réducteur modifie le couple et la vitesse. La puissance reste mécanique de part et d’autre du réducteur.

### QB.2

> [!INDICATION]
> Retrouver les deux facteurs de l’expression de la puissance dans chaque domaine. Lesquels jouent le même rôle que la force et la vitesse en translation ?

#### Solution

En électricité, l’effort est la tension et le flux est le courant. En rotation, l’effort est le couple et le flux est la vitesse angulaire. Les deux lignes du DRS3 se remplissent ainsi.

| Liaison | Grandeur d’effort | Grandeur de flux |
|---|---|---|
| Batterie vers modulateur | Tension (V) | Intensité (A) |
| Modulateur vers moteur | Tension modulée (V) | Intensité (A) |
| Moteur vers réducteur | Couple moteur (N·m) | Vitesse angulaire du moteur (rad/s) |
| Réducteur vers roues | Couple de sortie (N·m) | Vitesse angulaire de sortie (rad/s) |

Pour les deux premières liaisons, la puissance électrique instantanée est $p=ui$. Pour les deux suivantes, la puissance mécanique est $P=C\Omega$.

> [!PIEGE]
> Pour chaque produit, les deux grandeurs doivent appartenir à la même liaison. Par exemple, le couple moteur se multiplie par la vitesse du moteur, même si une autre vitesse de rotation est connue aux roues.

### QB.3

> [!INDICATION]
> Lire les sommets de la courbe du courant de batterie. Aux mêmes instants, regarder comment évolue la vitesse du véhicule sur le graphique du haut.

#### Solution

Sur le DTS2, l’intensité présente deux pointes bien marquées.

| Pic | Instant approximatif | Intensité approximative | Lecture de la vitesse |
|---|---:|---:|---|
| Premier | 13 s | 60 A | Elle augmente après le démarrage. |
| Second | 27 à 28 s | 175 A | Elle augmente à nouveau après un palier. |

Les deux appels de courant apparaissent **pendant les accélérations**. Le moteur doit alors fournir un couple supplémentaire pour augmenter l’énergie cinétique du véhicule. La vitesse la plus élevée du trajet est atteinte bien après ces deux pics.

### QB.4

> [!INDICATION]
> Sur la courbe « Capacité Ah », relever la charge au départ et à la fin du trajet indiqué par le DTS2. Le minimum de la courbe et la valeur finale correspondent-ils au même instant ?

> [!INDICATION]
> Calculer la perte nette en Ah sur un cycle. Pour vérifier la limite pendant le dernier trajet, tenir compte des cycles déjà terminés puis de la baisse maximale avant la récupération.

#### Solution

La profondeur de décharge, ou DoD, rapporte la charge prélevée à la capacité de la batterie pleine. Sur le DTS2, la batterie part pleine et les lectures au dixième d’Ah donnent les ordres de grandeur suivants.

| Moment du trajet | Charge disponible | Charge prélevée depuis le départ |
|---|---:|---:|
| Départ à 0 s | 123,5 Ah | 0 Ah |
| Passage à 30 s | 123,3 Ah | 0,2 Ah |
| Minimum vers 55 s | 122,9 Ah | 0,6 Ah |
| Fin à 100 s | 123,1 Ah | 0,4 Ah |

La récupération restitue environ 0,2 Ah après le minimum. La décharge nette sur un **trajet complet** vaut donc, en pourcentage,

$$
\begin{aligned}
\mathrm{DoD}_{\text{trajet}} &= \frac{Q_0-Q_{\text{fin}}}{Q_0}\\
&\approx \frac{123{,}5-123{,}1}{123{,}5}\\
&\approx 0{,}0032\\
&= \boxed{0{,}32\ \%}
\end{aligned}
$$

**Bilan en fin de trajet.** Le prélèvement total autorisé, au départ d’une batterie pleine, vaut

$$
\begin{aligned}
Q_{\text{utilisable}} &= 0{,}80\,Q_0\\
&\approx 0{,}80\times123{,}5\ \mathrm{Ah}\\
&\approx 98{,}8\ \mathrm{Ah}
\end{aligned}
$$

En supposant que les trajets se répètent à l’identique sans recharge extérieure, le quotient de 98,8 par 0,4 donne **247 trajets** si l’on contrôle la charge à la fin de chaque cycle.

**Vérification pendant le trajet.** Après $n-1$ cycles complets, le véhicule a prélevé environ $(n-1)\times0{,}4$ Ah. Sur le trajet suivant, il faut pouvoir prélever jusqu’à 0,6 Ah avant de récupérer de l’énergie. La condition devient

$$
\begin{aligned}
(n-1)\times0{,}4+0{,}6 &\leq 98{,}8\\
n &\leq 246{,}5
\end{aligned}
$$

Avec les lectures retenues, **246 trajets entiers** respectent le seuil à tout instant. Le 247ᵉ demanderait temporairement 99,0 Ah. La précision des courbes justifie surtout de retenir **environ 250 trajets**.

> [!PIEGE]
> À 30 s, les 0,2 Ah déjà prélevés représentent environ 0,16 % de la charge initiale. Diviser 80 par ce pourcentage arrondi conduirait à annoncer 500 trajets. Or il reste encore 70 s de trajet, avec une phase de consommation puis une récupération. Pour limiter l’effet des arrondis, calculer le nombre de cycles directement avec les charges en Ah.

### QB.5

> [!INDICATION]
> Pour les sept colonnes à compléter, suivre la verticale de chaque instant jusqu’à la courbe de fréquence de rotation du moteur. Le compteur de vitesse du véhicule donne une autre grandeur.

> [!INDICATION]
> Combien de radians comporte un tour ? Combien de secondes comporte une minute ? Une fois la vitesse angulaire calculée, reprendre le produit effort-flux de B.2.

#### Solution

Un tour représente $2\pi$ radians et une minute dure 60 secondes. Si $N$ est exprimée en tr/min, la vitesse angulaire en rad/s est

$$
\Omega=\frac{2\pi N}{60}
$$

Le produit d’un couple en N·m par une vitesse angulaire en rad/s donne des watts. On divise par 1 000 pour répondre en kW.

$$
P_{\text{méca}}\ (\mathrm{kW})=\frac{C\Omega}{1\,000}
$$

Les colonnes 1 et 3 fournies sur le DRS4 gardent la partie entière de la vitesse angulaire. On applique la même convention aux sept points à compléter.

**Exemple au point 4.** À 30 s, le moteur tourne à environ 3 190 tr/min et le couple vaut 78 N·m.

$$
\begin{aligned}
\Omega_4 &= \frac{2\pi\times3\,190}{60}\ \mathrm{rad/s}\\
&\approx 334\ \mathrm{rad/s}\\
P_4 &\approx \frac{78\times334}{1\,000}\ \mathrm{kW}\\
&\approx 26{,}1\ \mathrm{kW}
\end{aligned}
$$

**Exemple au point 7.** À 70 s, le moteur tourne toujours dans le même sens. Le couple devient négatif. Avec 371 rad/s reportés sur le tableau,

$$
\begin{aligned}
P_7 &\approx \frac{-17\times371}{1\,000}\ \mathrm{kW}\\
&\approx -6{,}3\ \mathrm{kW}
\end{aligned}
$$

Le **DRS4** complet se lit alors comme suit.

| Point | Temps (s) | $C$ (N·m) | $N$ (tr/min) | $\Omega$ (rad/s) | $P_{\text{méca}}$ (kW) | Signe |
|---:|---:|---:|---:|---:|---:|:---:|
| 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 12,5 | 162 | 800 | 83 | 13,4 | + |
| 2 | 20 | 12,5 | 1 420 | 148 | 1,85 | + |
| 3 | 28 | 190 | 2 300 | 240 | 45,6 | + |
| 4 | 30 | 78 | 3 190 | 334 | 26,1 | + |
| 5 | 45 | 19 | 4 970 | 520 | 9,9 | + |
| 6 | 55 | 0 | 4 830 | 505 | 0 | 0 |
| 7 | 70 | −17 | 3 550 | 371 | −6,3 | − |
| 8 | 80 | −54 | 1 920 | 201 | −10,9 | − |

> [!METHODE]
> Contrôler la colonne des signes avant de tracer les points. Au point 6, la machine tourne encore vite mais le couple est nul. La puissance s’annule. Aux points 7 et 8, le signe négatif traduit un transfert d’énergie des roues vers la machine.

### QB.6

> [!INDICATION]
> Repérer la grandeur portée par l’axe horizontal du DRS4. Utiliser ensuite le tableau de B.5 pour placer chaque point sans confondre le numéro du point et son instant.

> [!INDICATION]
> Avant de nommer les quadrants à l’aide du DTS3, comparer la disposition de ses axes à celle du DRS4. Raisonner sur les signes du couple et de la vitesse.

#### Solution

Sur le DRS4, le couple est en abscisse et la vitesse angulaire en ordonnée. Une grande division représente 20 N·m horizontalement et 100 rad/s verticalement. Les points 1 et 3 sont déjà placés.

| Point à ajouter | Abscisse $C$ (N·m) | Ordonnée $\Omega$ (rad/s) |
|---|---:|---:|
| 0 | 0 | 0 |
| 2 | 12,5 | 148 |
| 4 | 78 | 334 |
| 5 | 19 | 520 |
| 6 | 0 | 505 |
| 7 | −17 | 371 |
| 8 | −54 | 201 |

Le point 6 est sur l’axe vertical, très près du point 5. Les points 7 et 8 sont à gauche de cet axe. Voici le placement schématique des neuf points, avec les ordonnées du tableau.

```text
Ω (rad/s)
520              │   5
505              6
371           7  │
334              │               4
240              │                                     3
201   8          │
148              │  2
 83              │                               1
  0 ─────────────0──────────────────────────────────────── C (N·m)
    −60          0         50        100       150       200
```

Pour nommer les quadrants, on utilise la convention du DTS3, qui place la vitesse en abscisse et le couple en ordonnée.

| Points | Signe de la vitesse | Signe du couple | Mode du DTS3 |
|---|---|---|---|
| 1 à 5 | Positif | Positif | **Q1, moteur en marche avant** |
| 7 et 8 | Positif | Négatif | **Q4, générateur en marche avant** |

Les points 0 et 6 sont sur les axes, à puissance mécanique nulle. Les quadrants parcourus sont donc **Q1 et Q4**.

> [!PIEGE]
> En haut à gauche du DRS4, la vitesse est positive et le couple négatif. Retrouver ces deux signes sur le DTS3 conduit à sa zone en bas à droite. Garder le nom du quadrant défini par le DTS3.

### QB.7

> [!INDICATION]
> Sur le DRS5, repérer le passage du courant par zéro après la seconde accélération. Comparer cet instant au début de la diminution de vitesse.

> [!INDICATION]
> Pendant le freinage, quel composant entraîne l’autre entre les roues et la machine électrique ? Suivre le sens de circulation de l’énergie jusqu’à la batterie.

#### Solution

La phase cherchée est la **décélération avec freinage récupératif**. Les roues entraînent la machine qui oppose un couple au mouvement. Le couple est négatif et la vitesse de rotation est positive. Le produit $C\Omega$ est donc négatif en mode générateur. La machine transforme une partie de l’énergie mécanique du véhicule en énergie électrique. Le courant change de signe et la charge de la batterie remonte.

Sur les deux lignes du **DRS5**, les intervalles sont approximatifs. On laisse en noir les segments où les échanges d’énergie sont nuls ou négligeables.

| DRS5 | 0 à 10 s | 10 à 55 s | 55 à 90 s | 90 à 100 s |
|---|:---:|:---:|:---:|:---:|
| Batterie | $\rule{1.4em}{0.2em}$ | $\textcolor{red}{\rule{6.3em}{0.2em}}$ | $\textcolor{green}{\rule{4.9em}{0.2em}}$ | $\rule{1.4em}{0.2em}$ |
| État | Repos | Décharge | Recharge | Repos |
| Motorisation | $\rule{1.4em}{0.2em}$ | $\textcolor{red}{\rule{6.3em}{0.2em}}$ | $\textcolor{green}{\rule{4.9em}{0.2em}}$ | $\rule{1.4em}{0.2em}$ |
| Mode | Inactive | Moteur | Générateur | Activité faible, puis arrêt |

- **En rouge**, entre environ 10 et 55 s, le courant est positif. La batterie se décharge et la machine fournit de l’énergie mécanique aux roues.
- **En vert**, entre environ 55 et 90 s, le courant est négatif. La machine fonctionne en générateur et la batterie se recharge.

La vitesse commence à décroître vers 50 s, tandis que le courant reste encore positif quelques secondes. Vers 90 s, le courant est presque nul. Le véhicule finit de ralentir et s’arrête vers 93 s.

> [!METHODE]
> Pour dater la recharge, vérifier que le courant change de signe et que la charge en Ah recommence à augmenter. La diminution de vitesse seule ne suffit pas à démontrer qu’une batterie reçoit de l’énergie.

## Bilan

| Pour vérifier… | Grandeurs à comparer | Conclusion à El Hierro |
|---|---|---|
| Le stockage | Énergie disponible et consommation journalière | Environ 230 MWh couvrent deux jours moyens. |
| La puissance de pointe | Puissance installée et demande maximale | Les 11,32 MW de turbinage couvrent 7,5 MW. |
| Le bilan environnemental | Part renouvelable et masse évitée, chacune face à son seuil | Environ 50 % de renouvelable et 30 030 t éq. CO₂ évitées. Seul le second objectif est atteint. |
| L’alimentation des pompes | Solde électrique et puissance absorbée | Les 4,6 MW ne permettent pas le fonctionnement simultané des huit pompes à pleine charge. |
| La réversibilité | Signe du couple, du courant et évolution de la charge | Le freinage restitue une partie de l’énergie à la batterie. |

Pour reprendre ces calculs sur un autre système, commencer par **délimiter ce que l’on étudie**, par exemple une machine ou toute la centrale. **Conserver les unités** pendant les conversions, en particulier de MWh en kWh et de tr/min en rad/s. Enfin, **vérifier la durée étudiée** avant de conclure sur l’autonomie ou la décharge. À El Hierro, une pointe de puissance, une journée moyenne et un cycle urbain appellent trois raisonnements différents.
