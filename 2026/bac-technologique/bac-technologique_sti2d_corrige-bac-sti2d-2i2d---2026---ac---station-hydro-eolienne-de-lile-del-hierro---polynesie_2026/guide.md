# Bac technologique STI2D — 2I2D, architecture et construction — Station hydro-éolienne de l’île d’El Hierro, Polynésie 2026 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/38d3f8794a600a830cdeff21ac8fa6d6716cdc8f#diff-f99eac0dc096241218aed7023767c2d2ecd54a6f1e7efdfce64b1fdb6220d251) |

## Présentation du sujet

À El Hierro, les excédents d’électricité éolienne alimentent une station de transfert d’énergie par pompage (STEP). Que peut-elle fournir aux habitants lorsque le vent tombe ? Il faut distinguer le volume stocké, l’énergie que la chute d’eau restitue et la puissance que les machines délivrent simultanément.

L’épreuve de **3 h 30** comprend deux parties indépendantes à traiter sur des copies séparées. La calculatrice en mode examen ou de type collège sans mémoire est autorisée. Les documents réponses DR1 et DR2 sont à rendre avec la copie.

| Temps indicatif | Travail à mener | Points de vigilance |
|---|---|---|
| 2 h 30 pour la partie commune, 14 points | Eau, turbinage, production renouvelable, véhicules et supervision du parc | Passer des volumes aux énergies, puis aux durées. Conserver la même période pour les comparaisons. |
| 1 h pour l’architecture et la construction, 6 points | Isolation de la salle des turbines et flexion des poutres | Distinguer les critères du mur et lire les unités du catalogue des profilés. |

Les relevés en Q1.1, Q3.1, Q5.1 et QA.1 se traitent rapidement. Garder du temps pour les conversions en Q3.3 et QB.4. Plusieurs questions fournissent une nouvelle valeur de travail. Elle permet de reprendre le calcul même si la question précédente a posé problème.

**Mode d’emploi.** Chercher d’abord avec les documents techniques. En cas de blocage, lire une indication, reprendre le calcul, puis vérifier la solution et la conclusion sur l’exigence.

## Partie commune (14 points) — Station hydro-éolienne de l’île d’El Hierro

## Partie 1 — Pourquoi la station hydro-éolienne s’inscrit-elle dans une démarche de développement durable ?

L’eau dessalée peut irriguer les terres agricoles. Il faut comparer le besoin des exploitants à la capacité prévue, puis à celle que permet le terrain après les travaux.

### Q1.1
> [!INDICATION]
> Dans le DT1, partir des cinq branches directement rattachées à l’autonomie de l’île. Associer chaque pilier à une conséquence pour le milieu, la population ou les dépenses.

#### Solution

On peut retenir trois branches du DT1.

| Pilier | Repère du DT1 | Effet de la station |
|---|---|---|
| **Environnemental** | 1.1 | Quand le vent remplace une partie de la production diesel, les émissions de CO₂ diminuent. |
| **Sociétal** | 1.2 | L’eau douce conservée en altitude est disponible pour les agriculteurs qui irriguent leurs terres. |
| **Économique** | 1.4 | La centrale a besoin de moins de combustible importé, ce qui réduit le coût de transport du diesel vers l’île. |

L’exigence 1.3 sur la production d’énergies renouvelables convient aussi pour le pilier environnemental.

> [!METHODE]
> Lire le texte sous l’intitulé de chaque exigence pour préciser à qui profite la mesure et comment.

### Q1.2
> [!INDICATION]
> Repérer le bloc du réservoir haut dans le DT2. Chercher ensuite la valeur chiffrée qui précise le besoin en eau douce dans le DT1.

#### Solution

Le DT2 indique une capacité initialement prévue de **556 000 m³**. Le besoin agricole annuel est de **350 000 m³** (DT1, 1.2.1).

$$
\begin{aligned}
\Delta V_{\text{prévu}} &= V_{\text{prévu}}-V_{\mathrm{agriculture}} \\
&= (556\,000-350\,000)\ \mathrm{m^3} \\
&= 206\,000\ \mathrm{m^3}.
\end{aligned}
$$

La capacité prévue couvre une année d’irrigation avec **206 000 m³ de marge**.

### Q1.3
> [!INDICATION]
> Le DT3 présente deux mesures du même bassin. Déterminer ce que représente chaque segment avant d’utiliser la profondeur.

> [!INDICATION]
> Former l’aire du plan d’eau dans le modèle demandé. Après le calcul du volume, choisir la valeur du DT1 à laquelle le comparer.

#### Solution

Le DT3 donne une longueur $L$ de 264,19 m et une largeur $\ell$ de 113,78 m. On assimile le bassin à un pavé droit de profondeur $p$ égale à 12 m.

$$
\begin{aligned}
S &= L\ell \\
&= 264{,}19\times113{,}78\ \mathrm{m^2} \\
&= 30\,059{,}5382\ \mathrm{m^2} \\
V_{\mathrm{sup}} &= Sp \\
&= 30\,059{,}5382\times12\ \mathrm{m^3} \\
&\approx 360\,714\ \mathrm{m^3}.
\end{aligned}
$$

La diminution de capacité laisse une marge de $360\,714-350\,000$ mètres cubes, soit environ **10 714 m³** ou 3,1 % du besoin. **Le réservoir satisfait encore l’exigence agricole** dans le modèle rectangulaire.

> [!PIEGE]
> Les décimales facilitent les calculs intermédiaires. Le contour irrégulier du bassin limite toutefois la précision du modèle rectangulaire.

## Partie 2 — La centrale hydroélectrique de la station répond-elle aux appels de puissance électrique de l’île ?

**Rappel de cours.** Une puissance mesure le rythme d’un transfert d’énergie. À puissance constante, $E=P\Delta t$. Avec des MW et des heures, l’énergie s’exprime en MWh. Cette distinction permet de traiter séparément l’autonomie et la pointe de consommation.

### Q2.1
> [!INDICATION]
> Suivre le sens de circulation de l’eau lorsque les éoliennes ne couvrent plus la demande. Sur le DR1, distinguer les cases des constituants et les flèches des énergies.

> [!INDICATION]
> Partir de la turbine déjà placée. Quel fluide la met en mouvement ? Quel élément reçoit la rotation de son arbre ?

#### Solution

L’eau située en hauteur constitue la réserve. En descendant dans la conduite forcée, elle transmet de l’énergie à la turbine. La turbine entraîne l’alternateur, qui alimente le réseau.

| Fonction du DR1 | Constituant | Énergie transmise au constituant suivant |
|---|---|---|
| Stocker / Alimenter | Réservoir supérieur | Potentielle de pesanteur |
| Distribuer | Conduite forcée | Hydraulique |
| Convertir | Turbine | Mécanique de rotation |
| Convertir | Alternateur | Électrique |
| Transmettre | Réseau électrique | — |

**Les quatre flèches du DR1** portent donc, dans l’ordre, les énergies potentielle, hydraulique, mécanique et électrique. Le transfert mécanique entre les deux convertisseurs est celui de l’arbre en rotation.

> [!PIEGE]
> Les pompes remontent l’eau pendant la recharge. Elles restent hors de la chaîne de turbinage.

### Q2.2
> [!INDICATION]
> Tracer mentalement le trajet d’un mètre cube d’eau. Repérer son altitude au départ et à l’arrivée, puis vérifier quel bassin limite la quantité d’eau transférable.

> [!INDICATION]
> L’expression de l’énergie potentielle fait intervenir une masse. Utiliser la masse volumique avant de convertir les joules en mégawattheures.

#### Solution

Les altitudes du DT2 sont mesurées à partir du même niveau de référence. Seule leur différence intervient dans la chute.

$$
\begin{aligned}
h &= z_{\mathrm{sup}}-z_{\mathrm{inf}} \\
&= (714-54)\ \mathrm{m} \\
&= 660\ \mathrm{m}.
\end{aligned}
$$

Le réservoir inférieur doit recueillir toute l’eau turbinée. Sa capacité de 150 000 m³ limite le transfert, même si le réservoir supérieur contient jusqu’à 360 714 m³ dans notre modèle.

$$
\begin{aligned}
m &= \rho V_{\mathrm{inf}} \\
&= 1\,000\times150\,000\ \mathrm{kg} \\
&= 1{,}50\times10^8\ \mathrm{kg} \\
W_{\mathrm{p,max}} &= mgh \\
&= 1{,}50\times10^8\times9{,}81\times660\ \mathrm{J} \\
&= 9{,}7119\times10^{11}\ \mathrm{J}.
\end{aligned}
$$

Une heure dure 3 600 secondes. Fournir un mégawatt pendant une heure représente donc $10^6\times3\,600$ joules. Il faut diviser l’énergie en joules par cette quantité pour obtenir des MWh.

$$
\begin{aligned}
W_{\mathrm{p,max}} &= \frac{9{,}7119\times10^{11}}{3{,}6\times10^9}\ \mathrm{MWh} \\
&= 269{,}775\ \mathrm{MWh}.
\end{aligned}
$$

**Une chute de 660 m donne une réserve d’énergie potentielle d’environ 270 MWh.**

> [!METHODE]
> Comparer le volume que l’on peut prélever et celui que l’on peut recevoir. Le plus petit fixe le transfert maximal.

### Q2.3
> [!INDICATION]
> Placer l’énergie potentielle et l’énergie électrique de part et d’autre du convertisseur. Laquelle constitue l’entrée du système en turbinage ?

#### Solution

Le turbinage convertit en électricité une fraction de l’énergie potentielle. Cette fraction est le rendement.

$$
\begin{aligned}
\eta &= \frac{W_{\mathrm{e,max}}}{W_{\mathrm{p,max}}} \\
W_{\mathrm{e,max}} &= \eta W_{\mathrm{p,max}} \\
&= 0{,}85\times269{,}775\ \mathrm{MWh} \\
&\approx 229{,}3\ \mathrm{MWh}.
\end{aligned}
$$

**La STEP fournit au maximum environ 229,3 MWh électriques.** La différence avec les 269,775 MWh disponibles représente environ 40,5 MWh de pertes.

### Q2.4
> [!INDICATION]
> Exprimer la consommation annuelle et la réserve électrique dans la même unité. Ramener ensuite la consommation à une journée moyenne.

#### Solution

La question impose une réserve arrondie à **230 MWh**. L’île consomme 42 GWh en une année, soit 42 000 MWh. Sur 365 jours,

$$
\begin{aligned}
E_{\mathrm{jour}} &= \frac{E_{\mathrm{an}}}{365} \\
&= \frac{42\,000}{365}\ \mathrm{MWh} \\
&\approx 115{,}07\ \mathrm{MWh}.
\end{aligned}
$$

Le nombre de journées moyennes couvertes est le quotient de la réserve par la consommation d’une journée.

$$
\begin{aligned}
n &= \frac{W_{\mathrm{disponible}}}{E_{\mathrm{jour}}} \\
&= \frac{230}{42\,000/365} \\
&\approx 2{,}00.
\end{aligned}
$$

La réserve équivaut à **environ deux jours de consommation moyenne** si la STEP assure seule l’alimentation.

> [!PIEGE]
> La réserve s’épuise plus vite lorsque la consommation dépasse la moyenne.

### Q2.5
> [!INDICATION]
> Sur le DT2, distinguer le nombre de turbines de celui des pompes et des éoliennes. Identifier la puissance d’une seule machine en turbinage.

#### Solution

Les quatre turbines Pelton du DT2 développent chacune 2,83 MW. À pleine charge, leurs puissances s’additionnent.

$$
\begin{aligned}
P_{\max} &= nP_{\mathrm{unitaire}} \\
&= 4\times2{,}83\ \mathrm{MW} \\
&= 11{,}32\ \mathrm{MW}.
\end{aligned}
$$

La pointe vaut 7,5 MW, ce qui laisse **3,82 MW de marge**. **La STEP est assez puissante pour répondre à la pointe** tant qu’elle dispose d’eau à turbiner.

> [!METHODE]
> Si la demande se maintenait à 7,5 MW, les 230 MWh dureraient seulement $230/7{,}5$ heures, soit environ 30,7 h.

## Partie 3 — La station hydro-éolienne permet-elle d’atteindre les objectifs fixés par les exploitants ?

Le DT4 permet de repérer les variations de production. Le DT5 donne les énergies à utiliser dans les calculs et le DT6 associe à chaque kilowattheure produit une masse de gaz à effet de serre exprimée en équivalent CO₂.

### Q3.1
> [!INDICATION]
> Repérer les points extrêmes sur les deux années, puis compter les intervalles mensuels à partir des dates inscrites en abscisse.

#### Solution

Le DT4 indique une date tous les trois mois. En 2024, le sommet suit juillet et le creux le plus marqué suit octobre.

| Période étudiée | Mois du maximum | Mois du minimum |
|---|---|---|
| 2023 | Août 2023 | Octobre 2023 |
| 2024 | Août 2024 | Novembre 2024 |

Sur les deux années réunies, le maximum est donc **août 2024** et le minimum **novembre 2024**. Le DT5 précise les deux énergies correspondantes, **5 371 MWh** et **367 MWh**.

### Q3.2
> [!INDICATION]
> Pour chaque ligne du DR2, relever l’énergie d’origine éolienne et toute l’énergie produite pendant la même période.

> [!INDICATION]
> Relire la fin de l’exigence 1.3.1. Quelle est la portée d’un seul mois favorable pour vérifier une exigence valable toute l’année ?

#### Solution

Le DT5 distingue diesel et éolien. Ajouter l’électricité turbinée à la production éolienne compterait deux fois une partie de l’énergie passée par le stockage.

On applique le rapport des productions à la ligne de juillet pour obtenir la part renouvelable en pourcentage.

$$
\begin{aligned}
r &= 100\,\frac{E_{\text{éolien}}}{E_{\mathrm{totale}}} \\
r_{\mathrm{juillet}} &= 100\times\frac{4\,911}{6\,119} \\
&\approx 80{,}26.
\end{aligned}
$$

On procède de même pour décembre et pour les cumuls de l’année entière.

| Période du DR2 | Production totale (MWh) | Production éolienne (MWh) | Part renouvelable |
|---|---:|---:|---:|
| Juillet 2024 | 6 119 | 4 911 | 80,26 % |
| Décembre 2024 | 4 560 | 1 921 | 42,13 % |
| Année 2024 | 63 677 | 31 845 | 50,01 % |

Le seuil de 80 % est franchi en juillet et manqué en décembre. Sur l’année, les éoliennes fournissent environ la moitié de la production. **L’exigence 1.3.1 n’est pas respectée.**

> [!PIEGE]
> Diviser les cumuls annuels. Une simple moyenne des pourcentages mensuels donnerait autant de poids à décembre qu’à juillet, où la production est plus élevée.

### Q3.3
> [!INDICATION]
> Le DT6 porte sur un kilowattheure alors que les productions du DT5 sont en mégawattheures. Écrire les conversions d’énergie et de masse séparément.

> [!INDICATION]
> Calculer la contribution de chaque filière avec son propre facteur. Vérifier d’abord que les deux énergies reconstituent le total du DT5.

#### Solution

Les productions annuelles sont de 31 832 MWh au diesel et de 31 845 MWh pour les éoliennes. Leur somme donne bien 63 677 MWh. Le DT6 attribue au diesel **956 g éq. CO₂/kWh** et à l’éolien **13 g éq. CO₂/kWh**.

**Rappel de cours.** Une intensité carbone indique la masse émise par unité d’énergie produite. Un MWh contient 1 000 kWh et une tonne contient un million de grammes. Avec $E$ en MWh et $i$ en g éq. CO₂/kWh, la masse en tonnes équivalent CO₂ s’écrit

$$
\begin{aligned}
m &= \frac{E\times10^3\times i}{10^6} \\
&= \frac{Ei}{1\,000}.
\end{aligned}
$$

Chaque MWh représente ainsi 0,956 t éq. CO₂ au diesel et 0,013 t éq. CO₂ pour l’éolien. Les masses annuelles, en tonnes équivalent CO₂, valent

$$
\begin{aligned}
m_{\mathrm{diesel}} &= 31\,832\times0{,}956 \\
&= 30\,431{,}392 \\
m_{\text{éolien}} &= 31\,845\times0{,}013 \\
&= 413{,}985 \\
m_{\mathrm{2024}} &= m_{\mathrm{diesel}}+m_{\text{éolien}} \\
&= 30\,845{,}377.
\end{aligned}
$$

**Le bilan annuel s’établit à environ 30 845 t éq. CO₂.**

> [!METHODE]
> Vérifier l’ordre de grandeur. Chaque tranche de 1 000 MWh éoliens représente 13 tonnes. Près de 32 000 MWh doivent donc représenter un peu plus de 400 tonnes.

### Q3.4
> [!INDICATION]
> Imaginer que le diesel fournisse toute la production de 2024. Quelle grandeur doit rester identique pour que les deux scénarios soient comparables ?

> [!INDICATION]
> Isoler les mégawattheures qui changent de filière. Quel gain obtient-on pour chacun d’eux ?

#### Solution

On garde les **63 677 MWh produits en 2024**. Au diesel seul, les émissions en tonnes équivalent CO₂ auraient été

$$
\begin{aligned}
m_{\text{réf}} &= \frac{E_{\mathrm{totale}}\,i_{\mathrm{diesel}}}{1\,000} \\
&= 63\,677\times0{,}956 \\
&= 60\,875{,}212.
\end{aligned}
$$

Le gain est la différence entre les émissions du scénario de référence et celles du parc en 2024.

$$
\begin{aligned}
\Delta m &= m_{\text{réf}}-m_{\mathrm{2024}} \\
&= 60\,875{,}212-30\,845{,}377 \\
&= 30\,029{,}835.
\end{aligned}
$$

On retrouve ce résultat en multipliant les 31 845 MWh éoliens par la différence d’intensité $0{,}956-0{,}013$ exprimée en tonnes équivalent CO₂ par MWh.

**Les quelque 30 030 t éq. CO₂ évitées dépassent le seuil de 17 500 tonnes.** L’exigence 1.1.1 est donc respectée, même si celle sur la part des renouvelables ne l’est pas.

> [!PIEGE]
> Les 42 GWh de la partie 2 décrivent la consommation annuelle de l’île. La comparaison des émissions porte ici sur la production électrique recensée dans le DT5.

## Partie 4 — La technologie V2G peut-elle répondre à l’accroissement de l’autonomie énergétique de l’île ?

Le V2G permet à une voiture électrique de restituer de l’énergie au réseau. Il faut déduire de sa capacité l’énergie des trajets et la réserve à conserver dans la batterie.

### Q4.1
> [!INDICATION]
> Une pente exprime le dénivelé rapporté à la distance horizontale. Retrouver l’angle sans le confondre avec le nombre affiché en pourcentage.

> [!INDICATION]
> Observer le mouvement à vitesse constante. Recenser les forces orientées vers le bas de la pente et celles dues au déplacement.

#### Solution

D’après la relation entre la pente $p$ en pourcentage et l’angle de la route,

$$
\begin{aligned}
\tan\alpha &= \frac{p}{100} \\
\alpha &= \arctan(0{,}05) \\
&\approx 2{,}86^\circ.
\end{aligned}
$$

La composante du poids parallèle à la route s’oppose à la montée. On compte sa valeur positive dans la somme des résistances. Avec les données du DT7,

$$
\begin{aligned}
P_x &= mg\sin\alpha \\
&= 1\,500\times9{,}81\times\sin(\arctan(0{,}05))\ \mathrm{N} \\
&\approx 734{,}8\ \mathrm{N}.
\end{aligned}
$$

La vitesse étant constante sur cette portion rectiligne, la résultante suivant la pente est nulle. À la composante du poids s’ajoutent la traînée et la résistance au roulement.

$$
\begin{aligned}
F_{\mathrm{motrice}} &= F_{\text{traînée}}+F_{\mathrm{roulement}}+P_x \\
&\approx (55{,}5+178+734{,}8)\ \mathrm{N} \\
&\approx 968{,}3\ \mathrm{N}.
\end{aligned}
$$

Il faut donc **environ 968 N de traction**, dont **735 N** compensent l’effet de la pente.

> [!METHODE]
> Garder l’angle en mémoire. À cette faible pente, arrondir au degré avant de prendre le sinus modifie sensiblement le résultat.

### Q4.2
> [!INDICATION]
> Relever la force donnée juste avant la question et convertir la vitesse dans l’unité compatible avec le newton et le watt.

> [!INDICATION]
> Situer l’entrée et la sortie de la chaîne. De quel côté mesure-t-on la puissance utile ?

#### Solution

La question fixe désormais la force à **1 000 N**. En une heure, la voiture parcourt 40 000 m, soit $40\,000/3\,600$ mètres par seconde. La force motrice est parallèle à la vitesse.

$$
\begin{aligned}
P &= F_{\mathrm{motrice}}v \\
&= 1\,000\times\frac{40}{3{,}6}\ \mathrm{W} \\
&\approx 11\,111\ \mathrm{W}.
\end{aligned}
$$

La puissance aux roues est la puissance utile. Elle représente 80 % de la puissance électrique absorbée.

$$
\begin{aligned}
\eta &= \frac{P}{P_e} \\
P_e &= \frac{P}{\eta} \\
&= \frac{1\,000\times40}{3{,}6\times0{,}80}\ \mathrm{W} \\
&\approx 13\,889\ \mathrm{W}.
\end{aligned}
$$

La voiture prélève donc **13,89 kW électriques** pour fournir **11,11 kW mécaniques**.

> [!PIEGE]
> En Q2.3, l’énergie d’entrée était connue. Ici, la puissance utile est connue et on remonte à l’entrée. Dans les deux situations, le rendement est le rapport de la sortie utile à l’entrée.

### Q4.3
> [!INDICATION]
> Partir de la puissance moyenne mesurée lors du trajet aller. Choisir les unités de puissance et de durée pour obtenir directement des kWh.

> [!INDICATION]
> Une fois la voiture rentrée, quelle fraction de la charge initiale doit rester dans la batterie ?

#### Solution

La mesure donne une puissance de 14 000 W, soit 14 kW. Les 25 minutes du trajet représentent $25/60$ d’heure. Le retour consomme 35 % de moins que l’aller, donc 65 % de l’énergie de l’aller.

$$
\begin{aligned}
W_{\mathrm{aller}} &= \overline{P_e}\,\Delta t \\
&= 14\times\frac{25}{60}\ \mathrm{kWh} \\
&\approx 5{,}83\ \mathrm{kWh} \\
W_{\mathrm{retour}} &= (1-0{,}35)W_{\mathrm{aller}} \\
&= 0{,}65\times14\times\frac{25}{60}\ \mathrm{kWh} \\
&\approx 3{,}79\ \mathrm{kWh}.
\end{aligned}
$$

L’aller-retour consomme au total $1{,}65\times14\times25/60$, soit **9,625 kWh** avant arrondi. Sur les 41 kWh initiaux, on ne peut prélever que 80 %. Les 20 % à préserver représentent 8,2 kWh.

$$
\begin{aligned}
W_{\mathrm{rest}} &= 0{,}80\,W_{\mathrm{batterie}}-(W_{\mathrm{aller}}+W_{\mathrm{retour}}) \\
&= (32{,}8-9{,}625)\ \mathrm{kWh} \\
&= 23{,}175\ \mathrm{kWh}.
\end{aligned}
$$

Sur les 31,375 kWh encore présents au retour, **environ 23,2 kWh sont disponibles pour le réseau**.

> [!METHODE]
> Refaire le bilan dans le sens inverse. Les trois parts de 9,625 kWh, 8,2 kWh et 23,175 kWh doivent reconstituer les 41 kWh de départ.

### Q4.4
> [!INDICATION]
> Isoler la durée supplémentaire demandée. Utiliser la puissance moyenne et l’énergie par voiture indiquées dans ce dernier scénario.

> [!INDICATION]
> Une fois le quotient obtenu, vérifier que le nombre entier de voitures retenu fournit réellement l’énergie nécessaire.

#### Solution

On cherche à couvrir **deux jours supplémentaires**, soit 48 h. Pour obtenir des kWh, on exprime les 5,2 MW de consommation moyenne en kilowatts.

$$
\begin{aligned}
W_{\mathrm{supp}} &= P_{\mathrm{moy}}\Delta t \\
&= 5\,200\times(2\times24)\ \mathrm{kWh} \\
&= 249\,600\ \mathrm{kWh}.
\end{aligned}
$$

La question retient 23 kWh mobilisables par véhicule. Le nombre de voitures doit donc vérifier

$$
\begin{aligned}
N W_{\mathrm{voiture}} &\geq W_{\mathrm{supp}} \\
N &\geq \frac{249\,600}{23}.
\end{aligned}
$$

Le quotient vaut environ 10 852,17. Avec 10 852 voitures, on ne dispose que de 249 596 kWh. Il manque 4 kWh. La voiture suivante porte le total à 249 619 kWh.

Les **10 853 voitures** requises représentent presque un véhicule disponible par habitant pour une population de 11 000 personnes. **Le V2G seul paraît peu réaliste pour couvrir les 48 h.**

## Partie 5 — Comment le système d’information permet-il la supervision du parc éolien ?

La supervision suppose de joindre la bonne interface de l’éolienne, puis de donner un sens physique à la donnée reçue. Le DT8 décrit les réseaux. Le DT9 associe à chaque code du capteur une température.

### Q5.1
> [!INDICATION]
> Sur le DT8, partir du serveur exploitant et suivre le type de trait utilisé jusqu’à l’éolienne 5. Elle possède plusieurs interfaces.

#### Solution

Le trait discontinu du réseau exploitant relie le serveur à l’une des interfaces de l’éolienne 5. Cette interface a pour adresse IPv4 **`172.16.32.25/20`**. L’adresse `172.16.16.42/20` correspond à l’autre liaison, celle du réseau installateur.

### Q5.2
> [!INDICATION]
> Une adresse IPv4 s’écrit sur quatre octets. Répartir les bits indiqués par le préfixe entre ces octets et repérer celui qui n’est que partiellement fixé.

> [!INDICATION]
> Écrire les adresses extrêmes en mettant les bits d’hôte d’abord tous à zéro, puis tous à un. En déduire les deux bornes utilisables par des machines.

#### Solution

**Rappel de cours.** Le nombre qui suit la barre oblique est le nombre de bits de réseau. Pour `/20`, on place vingt 1 en tête du masque puis douze 0.

| Octet du masque | Écriture binaire | Écriture décimale |
|---|---|---:|
| Premier | `11111111` | 255 |
| Deuxième | `11111111` | 255 |
| Troisième | `11110000` | 240 |
| Quatrième | `00000000` | 0 |

Dans le troisième octet, les bits de poids 128, 64, 32 et 16 valent 1. Leur somme justifie le 240 du masque **`255.255.240.0`**.

Le troisième octet du réseau est 32, soit `00100000` en binaire. Ses quatre premiers bits restent `0010`. Les quatre derniers varient de `0000` à `1111`. La valeur maximale de cet octet est donc `00101111`, soit 47. Le dernier octet est entièrement libre.

| Rôle | Adresse IPv4 |
|---|---|
| Réseau | `172.16.32.0` |
| Première machine | **`172.16.32.1`** |
| Dernière machine | **`172.16.47.254`** |
| Diffusion | **`172.16.47.255`** |

Les deux adresses extrêmes du bloc sont réservées. Les machines utilisent les adresses intermédiaires.

> [!PIEGE]
> Dans ce réseau, `172.16.32.255` est encore une adresse d’hôte. Pour reconnaître la diffusion, il faut vérifier la totalité des douze bits d’hôte.

### Q5.3
> [!INDICATION]
> Compter les bits qui peuvent changer d’une machine à l’autre. Combien de combinaisons faut-il écarter aux bornes du sous-réseau ?

#### Solution

Sur les 32 bits d’une adresse, le préfixe en fixe 20. Les 12 bits restants offrent chacun deux possibilités. Après retrait des adresses de réseau et de diffusion,

$$
\begin{aligned}
N_{\max} &= 2^{32-20}-2 \\
&= 4\,096-2 \\
&= 4\,094.
\end{aligned}
$$

Le DT1 prévoit jusqu’à 2 500 machines par réseau (1.5.1). **Les 4 094 adresses utilisables couvrent le besoin**, avec une marge de 1 594 adresses.

> [!METHODE]
> Contrôle par les bornes du réseau. Les seize valeurs du troisième octet et les 256 du quatrième donnent 4 096 adresses avant exclusions.

### Q5.4
> [!INDICATION]
> Écrire au-dessus des huit bits leurs poids en commençant à droite par l’unité. Additionner seulement ceux des bits à 1.

> [!INDICATION]
> Repérer les unités des deux axes du DT9. Utiliser deux points lisibles de la droite pour convertir le code en température.

#### Solution

| Poids | 128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Bit reçu | 0 | 1 | 1 | 0 | 0 | 1 | 1 | 1 |

$$
\begin{aligned}
(01100111)_2 &= 64+32+4+2+1 \\
&= 103.
\end{aligned}
$$

Le code **103** se place en abscisse. La droite passe par l’origine et atteint 100 °C pour le code 200. Une unité de code correspond donc à un demi-degré.

$$
\begin{aligned}
T &= \frac{100}{200}\times103\ ^\circ\mathrm{C} \\
&= 51{,}5\ ^\circ\mathrm{C}.
\end{aligned}
$$

Graphiquement, on lit **environ 52 °C**. Le seuil de 80 °C n’est pas franchi. **Le relevé ne signale aucun échauffement anormal du réducteur à cet instant.**

## Partie spécifique (6 points) — Architecture et construction · Salle des turbines

La salle abrite quatre groupes composés chacun d’une turbine et d’un alternateur. On vérifie d’abord le comportement d’un mur, puis celui des deux poutres qui portent une seule machine.

## Partie A — Comment vérifier la conformité aux exigences d’isolation thermique et acoustique de la salle des turbines ?

**Rappel de cours.** Une paroi freine le passage de la chaleur et atténue les sons. Une forte résistance thermique réduit la transmission de chaleur. En acoustique, un indice d’affaiblissement élevé traduit une meilleure atténuation à la fréquence considérée.

### QA.1
> [!INDICATION]
> Descendre jusqu’aux deux dernières cases de la branche « Isolation » du DTS1. Relever la grandeur, son unité et le sens de la comparaison.

#### Solution

Le DTS1 précise les objectifs de la salle et les seuils applicables au mur.

| Domaine | Objectif pour la salle | Critère du mur |
|---|---|---|
| Thermique | Maintenir la température intérieure entre 5 °C et 25 °C. | Le coefficient de transmission thermique vérifie $U\leq 0{,}36\ \mathrm{W\,m^{-2}\,K^{-1}}$ (1.4.1.1). |
| Acoustique | Limiter l’augmentation du niveau sonore à 5 dB le jour et 3 dB la nuit par rapport à la situation initiale. | L’indice d’affaiblissement acoustique vérifie $R>50\ \mathrm{dB}$ (1.4.2.1). |

On cherche ainsi à **réduire la transmission thermique** et à **augmenter l’affaiblissement sonore**.

### QA.2
> [!INDICATION]
> Imaginer le trajet de la chaleur à travers le mur. Relever les couches traversées et les deux résistances de surface dans le DTS2.

> [!INDICATION]
> Pour chaque matériau, diviser son épaisseur en mètres par sa conductivité thermique. Vérifier les unités avant d’additionner les contributions.

#### Solution

On néglige l’enduit et la finition (DTS2). Pour une couche d’épaisseur $e$ en mètres et de conductivité $\lambda$ en $\mathrm{W\,m^{-1}\,K^{-1}}$, on utilise

$$
R_{\mathrm{th}}=\frac{e}{\lambda}.
$$

Les 300 mm de béton correspondent à 0,300 m et les 50 mm d’isolant à 0,050 m. Les deux résistances de surface sont fournies directement.

| Contribution | Donnée ou calcul | Résistance (m²·K·W⁻¹) |
|---|---|---:|
| Surface extérieure | $R_{\mathrm{se}}$ du DTS2 | 0,04 |
| Béton porteur | $0{,}300/1{,}5$ | 0,20 |
| Isolant | $0{,}050/0{,}02$ | 2,50 |
| Surface intérieure | $R_{\mathrm{si}}$ du DTS2 | 0,13 |

Les quatre résistances sont en série.

$$
\begin{aligned}
R_{\mathrm{th,mur}} &= R_{\mathrm{se}}+R_{\text{béton}}+R_{\mathrm{isolant}}+R_{\mathrm{si}} \\
&= (0{,}04+0{,}20+2{,}50+0{,}13)\ \mathrm{m^2\,K\,W^{-1}} \\
&= 2{,}87\ \mathrm{m^2\,K\,W^{-1}}.
\end{aligned}
$$

**La résistance totale vaut 2,87 m²·K·W⁻¹.** Les 5 cm d’isolant contribuent à eux seuls pour 2,50 m²·K·W⁻¹ grâce à leur faible conductivité.

> [!PIEGE]
> Oublier les surfaces donnerait 2,70 m²·K·W⁻¹. Avec cette valeur, on trouverait un coefficient de transmission voisin de 0,37 W·m⁻²·K⁻¹, ce qui inverserait la conclusion.

### QA.3
> [!INDICATION]
> Comparer l’unité de la grandeur obtenue en A.2 à celle du seuil thermique. Utiliser la dernière relation du DTS2.

#### Solution

Le coefficient de transmission $U$ est l’inverse de la résistance thermique surfacique du mur. Il indique la puissance thermique transmise par mètre carré pour un écart de température d’un kelvin.

$$
\begin{aligned}
U &= \frac{1}{R_{\mathrm{th,mur}}} \\
&= \frac{1}{2{,}87}\ \mathrm{W\,m^{-2}\,K^{-1}} \\
&\approx 0{,}348\ \mathrm{W\,m^{-2}\,K^{-1}}.
\end{aligned}
$$

La valeur obtenue est légèrement inférieure à $0{,}36\ \mathrm{W\,m^{-2}\,K^{-1}}$. **Le mur satisfait le critère thermique 1.4.1.1.**

### QA.4
> [!INDICATION]
> Considérer un morceau de mur de surface 1 m². Quel volume de chaque matériau contient-il ? Choisir dans le DTS3 la masse volumique adaptée à l’orientation de la paroi.

#### Solution

Sur une surface d’un mètre carré, chaque couche occupe un volume égal à cette surface multipliée par son épaisseur. La masse rapportée à la surface vaut donc $M=\rho e$. On choisit le béton lourd pour parois verticales et la laine de verre de 5 cm.

| Couche | Masse volumique (kg/m³) | Épaisseur (m) | Masse surfacique (kg/m²) |
|---|---:|---:|---:|
| Béton | 2 300 | 0,300 | 690 |
| Laine de verre | 30 | 0,050 | 1,5 |

$$
\begin{aligned}
M_{\mathrm{mur}} &= \rho_{\text{béton}}e_{\text{béton}}+\rho_{\mathrm{isolant}}e_{\mathrm{isolant}} \\
&= (2\,300\times0{,}300+30\times0{,}050)\ \mathrm{kg\,m^{-2}} \\
&= 691{,}5\ \mathrm{kg\,m^{-2}}.
\end{aligned}
$$

**Un mètre carré du mur a une masse de 691,5 kg.** Le béton apporte presque toute cette masse, tandis que l’isolant fournissait l’essentiel de la résistance thermique.

### QA.5
> [!INDICATION]
> Relever la masse surfacique imposée juste avant la question. Dans la loi du DTS3, identifier la base du logarithme et l’unité attendue pour la fréquence.

#### Solution

La suite de l’étude retient **700 kg/m²**. À la fréquence de **500 Hz**, la loi de masse donne l’indice d’affaiblissement en décibels. On utilise le logarithme décimal.

$$
\begin{aligned}
R_{\mathrm{mur}} &= 20\log_{10}(f)+20\log_{10}(M_{\mathrm{mur}})-47 \\
&= 20\log_{10}(500)+20\log_{10}(700)-47 \\
&\approx 53{,}98+56{,}90-47 \\
&\approx 63{,}9.
\end{aligned}
$$

L’indice de **63,9 dB** dépasse de 13,9 dB le seuil de 50 dB. **Le critère d’isolation acoustique 1.4.2.1 est respecté à 500 Hz.**

> [!METHODE]
> Pour vérifier la variation du niveau sonore à l’extérieur, il faudrait comparer des mesures avant et après l’installation de la centrale.

## Partie B — Comment vérifier le choix des poutres supportant les machines électro-hydrauliques ?

**Rappel de cours.** Une charge linéique est une force par unité de longueur. Elle crée un moment fléchissant dans la poutre. Pour juger la résistance en flexion à l’état limite ultime (ELU), on calcule la contrainte sur les fibres les plus éloignées de l’axe neutre. La flèche relève ici de l’état limite de service (ELS).

### QB.1
> [!INDICATION]
> Isoler une machine sur le DTS4. Distinguer le nombre de poutres qui se partagent son poids et le nombre de supports sous ces poutres.

> [!INDICATION]
> Ramener le poids reçu par une poutre à un mètre de longueur. Dans la combinaison à l’ELU, déterminer le terme qui subsiste en l’absence de charge variable.

#### Solution

Chaque machine pèse 90 kN, soit 90 000 N. La plaque de poids négligeable partage cette charge entre deux poutres. Chacune reçoit donc 45 000 N répartis sur 5 000 mm, soit 5 m.

$$
\begin{aligned}
q_{\mathrm{poutre}} &= \frac{P_{\mathrm{machine}}}{2L} \\
&= \frac{90\,000}{2\times5}\ \mathrm{N\,m^{-1}} \\
&= 9\,000\ \mathrm{N\,m^{-1}}.
\end{aligned}
$$

Dans la combinaison de l’énoncé, $G$ désigne la charge permanente et $Q$ la charge variable. Seule la charge permanente due à la machine est prise en compte ici.

$$
\begin{aligned}
q_{\mathrm{tot,ELU}} &= 1{,}35G+1{,}5Q \\
&= (1{,}35\times9\,000+1{,}5\times0)\ \mathrm{N\,m^{-1}} \\
&= 12\,150\ \mathrm{N\,m^{-1}}.
\end{aligned}
$$

On trouve **9 000 N/m par poutre avant pondération** et **12 150 N/m à l’ELU**.

> [!METHODE]
> Pour contrôler le partage, multiplier la charge linéique avant pondération par 5 m, puis par deux poutres. On doit retrouver les 90 kN de la machine entière.

### QB.2
> [!INDICATION]
> Dans le DTS5, trier d’abord les schémas par type de liaison aux extrémités. Départager les modèles restants à l’aide de la répartition du poids.

#### Solution

Sur le DTS4, chaque poutre repose sur deux supports amortisseurs supposés rigides. Une articulation et un appui simple modélisent ces deux liaisons qui permettent la rotation des extrémités.

La plaque transmet le poids sur toute la longueur. Le seul schéma à deux appuis qui représente cette charge uniformément répartie est **le modèle 2 du DTS5**.

### QB.3
> [!INDICATION]
> Le DTS6 présente trois courbes de grandeurs différentes. Rechercher celle dont l’ordonnée porte l’unité d’un moment.

> [!INDICATION]
> Lire l’abscisse du sommet et convertir la notation scientifique de la graduation verticale en écriture décimale.

#### Solution

Le deuxième diagramme porte la mention « MOMENT FLECHISSANT » et s’exprime en N·m. La courbe est nulle aux deux appuis et symétrique par rapport au milieu. Son sommet se trouve à 2,50 m de l’appui gauche.

$$
\begin{aligned}
M_{fz,\max} &\approx 2{,}813\times10^4\ \mathrm{N\,m} \\
&\approx 28\,130\ \mathrm{N\,m}.
\end{aligned}
$$

**La lecture demandée sur le DTS6 est 28 130 N·m.** C’est le moment à reprendre pour calculer la contrainte correspondante.

**Contrôle de cohérence.** Sous une charge uniforme $q$ sur une longueur $L$, chaque réaction d’appui vaut $qL/2$ par symétrie. À mi-portée, la réaction gauche a un bras de levier de $L/2$. La charge sur la moitié gauche a pour résultante $qL/2$ appliquée au milieu de cette moitié, à $L/4$ de la coupe. Les deux moments sont de sens opposés.

$$
\begin{aligned}
M_{\mathrm{milieu}} &= \frac{qL}{2}\times\frac{L}{2}-\frac{qL}{2}\times\frac{L}{4} \\
&= \frac{qL^2}{8}.
\end{aligned}
$$

Pour 9 000 N/m et 5 m, on obtient 28 125 N·m, ce qui correspond à l’arrondi du graphique. Pour les **13 000 N/m** annoncés après B.2, on obtiendrait **40 625 N·m**. Ces deux données décrivent donc des chargements différents.

> [!PIEGE]
> Le premier diagramme donne l’effort tranchant en newtons, de −22 500 N à gauche à +22 500 N à droite. Sa valeur absolue à chaque extrémité donne une réaction d’appui de 22 500 N. Les réactions équilibrent une charge totale de 45 000 N sur 5 m.

### QB.4
> [!INDICATION]
> Sur la ligne IPE 140 du DTS7, repérer la hauteur et le moment quadratique autour de l’axe demandé. À quelle distance de l’axe neutre se trouvent les fibres extrêmes ?

> [!INDICATION]
> Pour convertir un moment quadratique, il faut élever à la puissance quatre le facteur de conversion d’une longueur.

#### Solution

En flexion, la contrainte normale augmente en valeur absolue avec la distance à l’axe neutre. Elle est maximale sur les faces supérieure et inférieure.

La hauteur du profilé est 140 mm, soit 0,140 m. Une fibre extrême est donc à 0,070 m de l’axe neutre. La colonne $I_z$ indique 541 cm⁴. Comme un centimètre vaut $10^{-2}$ m,

$$
\begin{aligned}
I_z &= 541\times(10^{-2})^4\ \mathrm{m^4} \\
&= 5{,}41\times10^{-6}\ \mathrm{m^4}.
\end{aligned}
$$

Avec le moment lu sur le DTS6,

$$
\begin{aligned}
\sigma_{\max} &= \frac{M_{fz,\max}}{I_z}\,\frac{h}{2} \\
&= \frac{28\,130\times0{,}070}{5{,}41\times10^{-6}}\ \mathrm{Pa} \\
&\approx 3{,}64\times10^8\ \mathrm{Pa} \\
&\approx 364\ \mathrm{MPa}.
\end{aligned}
$$

**La contrainte maximale associée à la simulation est de 364 MPa.** À section inchangée, la contrainte est proportionnelle au moment. Avec 40 625 N·m pour la charge annoncée de 13 000 N/m, on atteindrait environ **526 MPa**.

> [!METHODE]
> Le moment multiplié par une distance donne des N·m². La division par des m⁴ donne des N/m², donc des pascals. Un MPa vaut un million de pascals.

### QB.5
> [!INDICATION]
> Le tableau du DTS8 classe les aciers par nuance et par épaisseur. Repérer sur le dessin du DTS7 la cote à utiliser pour choisir la ligne.

> [!INDICATION]
> La vérification porte sur le risque de déformation permanente. Choisir la bonne limite sur la courbe de traction et la comparer à la contrainte précédente.

#### Solution

Le DTS7 donne une épaisseur de semelle $t$ de 6,9 mm pour l’IPE 140. On utilise donc la première ligne des limites élastiques du DTS8, celle où $t\leq16\ \mathrm{mm}$. Dans la colonne S275, on lit **$f_y=275\ \mathrm{MPa}$**.

La contrainte déduite de la simulation dépasse cette limite d’environ 89 MPa. La charge annoncée de 13 000 N/m donne une contrainte encore plus forte. **Les poutres IPE 140 en S275 ne satisfont pas la vérification de résistance en flexion.**

Le module de résistance $W_z=I_z/(h/2)$ regroupe les caractéristiques géométriques de la section. Comme la contrainte vaut $M_{fz,\max}/W_z$, on peut la réduire en augmentant ce module. Avec la même section en S355, la limite de 355 MPa resterait inférieure aux 364 MPa obtenus.

> [!PIEGE]
> Utiliser la hauteur pour la flexion et l’épaisseur de semelle pour la limite élastique. La rupture survient après le début des déformations permanentes.

## Bilan

**À retenir**

- **Autonomie et puissance.** Une réserve de 230 MWh couvre environ deux journées moyennes. La comparaison des 11,32 MW aux 7,5 MW de pointe répond à une autre question, celle de la capacité à alimenter simultanément les usagers.
- **Production et émissions.** Avec une part renouvelable proche de 50 %, l’objectif de 80 % reste hors d’atteinte en 2024. Le fort écart entre les intensités carbone explique pourtant les 30 030 t éq. CO₂ évitées. Chaque exigence mérite sa propre conclusion.
- **Conformité d’un ouvrage.** Le mur satisfait les deux critères étudiés. Les IPE 140 en S275 échouent au contrôle de flexion, que l’on parte de la lecture du DTS6 ou de la charge annoncée. Citer le cas retenu permet de retrouver la contrainte utilisée.

**Pour réviser**, reprendre la conversion des MWh en kWh et des grammes en tonnes, le sens d’un rendement, l’écriture binaire d’un masque IPv4 et la conversion des cm⁴ en m⁴. Pour s’entraîner, refaire la Q3.4 par différence d’intensités, puis vérifier la Q5.3 à partir des bornes du réseau et la QB.3 à partir des réactions d’appui.
