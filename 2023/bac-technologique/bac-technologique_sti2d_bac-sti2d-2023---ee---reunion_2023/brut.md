# Bac technologique STI2D — Bac STI2D 2023 - EE - Réunion 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/8357ec93639f1d8c316938f7afe6b76a2962fa54#diff-64b9a81224ab1be385aba494b812f7c80de122576a7645c8ba5aafe4891d1d83) |

## Présentation du sujet

L’épreuve de quatre heures porte sur le Trambus électrique du Pays Basque. La partie commune, sur 12 points, examine la mobilité, le bilan carbone, le coût par voyageur, l’autonomie et la stabilité de la borne. La partie spécifique Énergies et Environnement, sur 8 points, vérifie le dimensionnement de la motorisation, des batteries et de la station de charge.

## Partie 1 — Le Trambus est-il pertinent d’un point de vue sociétal ?

### Q1.1

#### Solution

D’après le DT1, sans évolution de l’offre de transport, le nombre de voitures sur le territoire augmenterait de **30 % en dix ans**, avec un risque d’engorgement des voies. La fréquentation estivale accentue la pression sur le réseau.

Le programme vise à **favoriser le report de la voiture vers les transports collectifs**. Il doit préserver la qualité de vie en réduisant bruit, pollution et embouteillages, offrir un trajet fiable aux heures de pointe et en été, puis maîtriser le budget de déplacement en facilitant les correspondances avec le bus, le vélo et la marche.

### Q1.2

#### Solution

Le DT1 indique 365 274 personnes présentes du 1er au 15 août et 160 000 hors saison. L’augmentation est l’écart entre ces deux effectifs.

$$\Delta N=N_{\text{août}}-N_{\text{hors saison}}$$

$$\boxed{\Delta N=205\,274\ \text{personnes}}$$

Cela représente une hausse d’environ **128 %** par rapport à la population hors saison. La **voiture** est le mode privilégié pour venir dans l’agglomération, avec **81 %** des touristes.

### Q1.3

#### Solution

Sur le DR1, placer le quatrième parc relais **près de la gare de Biarritz**, à l’entrée sud-ouest de l’agglomération, là où l’on peut rejoindre le tracé en site propre. Le DT1 y indique le flux le plus important, de l’ordre de **30 000 véhicules par jour** sur l’axe de Bidart, Guéthary et Saint-Jean-de-Luz.

Les parcs repérés à Tarnos Mairie, à Navarre et au nord de Bassussarry interceptent respectivement des flux venant du nord, du nord-est et du sud, représentés chacun par une flèche de l’ordre de **15 000 véhicules par jour**. Le quatrième parc permettrait aux automobilistes de l’axe sud-ouest de poursuivre en transport collectif avant d’atteindre les secteurs les plus encombrés.

### Q1.4

#### Solution

**Le projet est pertinent sur le plan sociétal.** Le Trambus donne aux habitants et aux visiteurs une solution de déplacement collectif, y compris en été. Les parcs relais et les correspondances facilitent le report modal et peuvent réduire la circulation automobile et les nuisances qui l’accompagnent.

## Partie 2 — Le Trambus en agglomération est-il pertinent d’un point de vue écologique ?

### Q2.1

#### Solution

Sur douze années, avec $d_j$ la distance par jour, la distance totale est

$$d=12\times 365\times d_j$$

$$\boxed{d=876\,000\ \mathrm{km}}$$

### Q2.2

#### Solution

La barre « VTH Diesel » du DT2 indique **1 544 g d’équivalent CO₂ par kilomètre**. Avec $e_{\mathrm{diesel}}$ le facteur d’émission et $1\ \mathrm{t}=10^6\ \mathrm{g}$, le bilan est

$$M_{\mathrm{diesel}}=\frac{e_{\mathrm{diesel}}\,d}{10^6}$$

$$\boxed{M_{\mathrm{diesel}}\simeq 1\,353\ \mathrm{t\,CO_2e}}$$

### Q2.3

#### Solution

La barre « VEB » du DT2 indique **244 g d’équivalent CO₂ par kilomètre**. Avec le même kilométrage,

$$M_{\mathrm{VEB}}=\frac{e_{\mathrm{VEB}}\,d}{10^6}$$

$$\boxed{M_{\mathrm{VEB}}\simeq 214\ \mathrm{t\,CO_2e}}$$

### Q2.4

#### Solution

Le gain est calculé avec les facteurs d’émission du DT2 avant arrondi des bilans.

$$\Delta M=\frac{(e_{\mathrm{diesel}}-e_{\mathrm{VEB}})\,d}{10^6}$$

$$\boxed{\Delta M=1\,138{,}8\ \mathrm{t\,CO_2e}}$$

Le gain représente environ **84 %** du bilan du bus diesel sur douze ans.

### Q2.5

#### Solution

Le VEB réduit l’empreinte carbone sur le cycle de vie. Sa motorisation électrique évite les rejets à l’échappement en circulation et réduit le bruit de motorisation. La baisse de ces nuisances limite aussi les coûts sanitaires évoqués dans le DT2. **Le choix du Trambus est écologiquement pertinent dans la comparaison avec un bus diesel.**

## Partie 3 — Le Trambus est-il la meilleure solution d’un point de vue économique ?

### Q3.1

#### Solution

Le nombre moyen de voyageurs par jour est le total annuel divisé par le nombre de jours.

$$N_j=\frac{N_{\mathrm{an}}}{365}$$

$$\boxed{N_j\simeq 21\,918\ \text{voyageurs par jour}}$$

Sur le DR2, repérer cette valeur en abscisse, à environ un cinquième de l’intervalle entre 18 000 et 36 000 voyageurs par jour.

### Q3.2

#### Solution

Tracer la verticale à l’abscisse de la Q3.1. Projeter les intersections avec les deux courbes sur l’axe des ordonnées. Les coûts lus sur le DR2 sont d’environ **3,4 € par voyageur pour le tramway** et **2,9 € par voyageur pour le Trambus**.

### Q3.3

#### Solution

Pour la fréquentation prévue, le Trambus coûte à l’agglomération environ **0,50 € de moins par voyageur** que le tramway. **Il est donc préférable sur le critère économique étudié.**

## Partie 4 — Les apports d’énergie électrique sont-ils suffisants pour que les véhicules puissent effectuer les trajets aller-retour quotidiens ?

### Q4.1

#### Solution

Le vendredi, on applique les horaires « Du lundi au vendredi » du DT4. Pour chaque sens, on divise la durée de chaque tranche par l’intervalle entre départs, en comptant chaque changement de tranche une seule fois.

| Tranche | Intervalle entre départs | Départs par sens |
|---|---:|---:|
| De 6 h à 7 h | 20 min | 3 |
| De 7 h à 19 h | 15 min | 48 |
| De 19 h à minuit | 30 min | 10 |

Les 61 départs dans chaque sens correspondent à **61 allers-retours pour la flotte**, soit une soixantaine.

### Q4.2

#### Solution

Pour dimensionner le service, on divise les 61 allers-retours par les huit véhicules et on arrondit le quotient à l’entier supérieur.

$$n=\left\lceil\frac{N_{\mathrm{AR}}}{N_{\mathrm{bus}}}\right\rceil$$

$$\boxed{n=8}$$

Chaque aller-retour représente deux fois la distance $d_{\mathrm{aller}}$ de 13,3 km.

$$d_j=2n\,d_{\mathrm{aller}}$$

$$\boxed{d_j=212{,}8\ \mathrm{km}}$$

### Q4.3

#### Solution

Le DT5 donne une consommation $e_j$ de 3,7 kWh par kilomètre pour un véhicule à pleine charge par plus de 35 °C. Pour les 200 km fixés dans la suite de l’énoncé,

$$E_j=e_j\,d_j$$

$$\boxed{E_j=740\ \mathrm{kWh}}$$

### Q4.4

#### Solution

Chaque batterie stocke 50 kWh. Pour stocker l’énergie de toute la journée, on divise 740 kWh par 50 kWh et on arrondit le quotient à l’entier supérieur.

$$N_{\mathrm{bat}}=\left\lceil\frac{E_j}{E_{\mathrm{bat}}}\right\rceil$$

$$\boxed{N_{\mathrm{bat}}=15}$$

### Q4.5

#### Solution

Sur le DT6, on reporte le gabarit de la batterie à la même échelle dans la zone 5. À la précision du dessin, on place **trois batteries** côte à côte, leur grand côté dans la largeur du bus. L’aire représentée de la zone est inférieure à celle de quatre gabarits.

L’énergie stockable à bord atteint donc **150 kWh**. Les quinze batteries requises pour parcourir la distance journalière sur la seule charge initiale dépassent la place disponible. **Il faut recharger en cours de service par biberonnage.**

### Q4.6

#### Solution

Avec $P_{\mathrm{borne}}$ la puissance fournie et $\Delta t$ la durée de l’arrêt,

$$E_{\mathrm{ch}}=P_{\mathrm{borne}}\,\Delta t$$

$$E_{\mathrm{ch}}=500\times\frac{5}{60}\ \mathrm{kWh}$$

$$\boxed{E_{\mathrm{ch}}\simeq 41{,}7\ \mathrm{kWh}}$$

La consommation étant de 47 kWh par trajet, **la recharge laisse environ 5,3 kWh à prélever sur la charge initiale à chaque trajet suivi d’une recharge**.

### Q4.7

#### Solution

Huit allers-retours donnent seize trajets simples. Avec une recharge après chacun, en gardant la valeur exacte $E_{\mathrm{ch}}=\frac{125}{3}\ \mathrm{kWh}$,

$$E_{\mathrm{fin}}=E_0-16(E_{\mathrm{trajet}}-E_{\mathrm{ch}})$$

$$E_{\mathrm{fin}}=\left[150-16\left(47-\frac{125}{3}\right)\right]\ \mathrm{kWh}$$

$$\boxed{E_{\mathrm{fin}}\simeq 64{,}7\ \mathrm{kWh}}$$

À l’arrivée du seizième trajet, avant le dernier biberonnage, il reste **23 kWh**. Ce dernier montant est le solde de fin de journée si le véhicule rejoint le dépôt sans recharge au dernier terminus.

### Q4.8

#### Solution

Les soldes à l’arrivée diminuent d’environ 5,3 kWh à chaque trajet. Le plus bas, atteint au seizième trajet avant recharge, vaut encore 23 kWh. **Les huit allers-retours sont donc réalisables avec la charge nocturne et les biberonnages prévus.**

## Partie 5 — Le design de la borne suffit-il à sa propre stabilité ?

### Q5.1

#### Solution

Sur le DR3, reporter l’abscisse 1 830 mm et l’ordonnée 2 090 mm à partir de $O$. **Le point correspondant est $G_1$**, à gauche de la verticale de $A$ et à une hauteur intermédiaire.

### Q5.2

#### Solution

La masse totale est la somme des masses de l’enveloppe et des éléments internes.

$$P=(m_{\mathrm{enveloppe}}+m_{\mathrm{interne}})\,g$$

$$P=(144+120)\times 9{,}81\ \mathrm{N}$$

$$\boxed{P\simeq 2\,590\ \mathrm{N}}$$

Sur le DR3, tracer le vecteur poids **appliqué en $G_1$, vertical et dirigé vers le bas**. Avec $s$ l’échelle des efforts de 500 N par centimètre, sa longueur s’obtient par

$$\ell=\frac{P}{s}$$

$$\boxed{\ell\simeq 5{,}18\ \mathrm{cm}}$$

### Q5.3

#### Solution

La cote demandée est l’écart entre les abscisses 2 500 mm et 1 830 mm.

$$\Delta x=x_A-x_G$$

$$\boxed{\Delta x=670\ \mathrm{mm}}$$

Sur le DR3, projeter $G_1$ sur l’axe $x$ et tracer une ligne de cote horizontale de cette projection à $A$, annotée **670 mm**.

### Q5.4

#### Solution

Dans le repère du DR3, en prenant le sens antihoraire positif, le poids exerce en $A$ un moment de valeur

$$M_{A,z}(\vec P)=(x_A-x_G)\,P$$

$$M_{A,z}(\vec P)\simeq 1{,}74\ \mathrm{kN\,m}$$

Le sol doit exercer une force verticale vers le haut et un moment de sens opposé. **Une liaison encastrement** au pied de la borne peut transmettre ces deux actions et empêcher la rotation de la borne.

## Partie 6 — Le Trambus s’inscrit-il dans une démarche de développement durable ?

### Q6.1

#### Solution

**Le Trambus répond aux trois dimensions du développement durable étudiées.** Les parcs relais et les correspondances favorisent l’accès au transport collectif et le report modal. L’afficheur embarqué et le poste de supervision du DT7 contribuent à l’information des voyageurs et au suivi du service. Le bus électrique réduit le bruit de motorisation et le bilan carbone par rapport au diesel. Le coût par voyageur est inférieur à celui du tramway pour la fréquentation prévue.

**Le biberonnage permet d’assurer le service avec trois batteries embarquées.** Les apports aux terminus, pendant des arrêts de cinq minutes, complètent la charge nocturne. Ils évitent d’embarquer la capacité totale nécessaire pour une journée, limitant ainsi le besoin de place et la masse des batteries sur le toit.

## Partie A — La puissance du moteur est-elle suffisante pour déplacer le véhicule dans les conditions les plus sévères ?

### QA.1

#### Solution

- **En rouge sur le DRS1** — des batteries au variateur, puis du variateur à l’entrée du moteur.
- **En vert sur le DRS1** — de la sortie du moteur à la boîte de vitesses, puis de la boîte aux essieux et roues, jusqu’au déplacement du véhicule.

Le moteur réalise la conversion de puissance électrique en puissance mécanique.

### QA.2

#### Solution

Les rendements de la boîte de vitesses et de l’ensemble essieux-roues s’appliquent après la sortie mécanique du moteur.

$$P_{\mathrm{roues}}=P_{\mathrm{u,mot}}\,\eta_{\mathrm{bv}}\,\eta_{\mathrm{er}}$$

$$P_{\mathrm{roues}}=240\times 0{,}90\times 0{,}94\ \mathrm{kW}$$

$$\boxed{P_{\mathrm{roues}}\simeq 203\ \mathrm{kW}}$$

Reporter cette valeur en sortie du bloc « essieux et roues ».

### QA.3

#### Solution

On remonte la chaîne à partir de la puissance utile de 240 kW, avec les rendements de 95 % pour le moteur et de 98 % pour le variateur.

$$P_{\mathrm{a,mot}}=\frac{P_{\mathrm{u,mot}}}{\eta_{\mathrm{mot}}}$$

$$\boxed{P_{\mathrm{a,mot}}\simeq 252{,}6\ \mathrm{kW}}$$

$$P_{\mathrm{batt}}=\frac{P_{\mathrm{u,mot}}}{\eta_{\mathrm{var}}\eta_{\mathrm{mot}}}$$

$$\boxed{P_{\mathrm{batt}}\simeq 257{,}8\ \mathrm{kW}}$$

Sur le DRS1, reporter environ 253 kW entre le variateur et le moteur, et environ 258 kW entre les batteries et le variateur.

### QA.4

#### Solution

À 12 km/h, la vitesse vaut $\frac{12}{3{,}6}\ \mathrm{m\,s^{-1}}$. La force de traction est dans le sens du mouvement.

$$P_{\mathrm{roue,max}}=F_{\mathrm{traction}}\,v$$

$$P_{\mathrm{roue,max}}=53\,150\times\frac{12}{3{,}6}\ \mathrm{W}$$

$$\boxed{P_{\mathrm{roue,max}}\simeq 177{,}2\ \mathrm{kW}}$$

### QA.5

#### Solution

Les roues peuvent recevoir environ 203 kW, pour un besoin de 177,2 kW. La marge vaut environ **26 kW**. **La motorisation satisfait le critère de puissance pour la montée à 18 % à pleine charge et à 12 km/h.**

## Partie B — Les caractéristiques des batteries sélectionnées admettent-elles une conduite saccadée dans les conditions les plus sévères ?

### QB.1

#### Solution

Le tableau du DRS2 se complète avec les données du DTS1.

| Technologie | Avantages | Inconvénients |
|---|---|---|
| Plomb-acide | Faible autodécharge, 5 % par mois. | Faible énergie massique, 30 à 50 Wh/kg. Puissance de pointe de 700 W/kg et durée de vie de 400 à 1 200 recharges. |
| Lithium-ion | Énergie massique élevée, 150 à 190 Wh/kg. Puissance de pointe de 1 500 W/kg. | Autodécharge de 10 % par mois et durée de vie de 500 à 1 000 recharges. |
| Lithium-titanate | Puissance de pointe de 3 000 W/kg, jusqu’à 30 000 recharges et aptitude à la recharge rapide à fort courant. | Énergie massique de 80 Wh/kg, inférieure à celle du lithium-ion. Autodécharge de 10 % par mois. |

### QB.2

#### Solution

**Le lithium-titanate est adapté aux recharges partielles de cinq minutes** grâce à sa capacité à supporter des courants élevés et à sa stabilité thermique. Ses 30 000 cycles supportent la répétition des recharges et sa puissance massique de pointe élevée répond aux appels de puissance à l’accélération.

### QB.3

#### Solution

Sur le DTS3, la courbe de vitesse présente les phases suivantes, à reporter sur le DRS3.

| Phase | Action du véhicule |
|---|---|
| 1 | Arrêt à une station, au départ puis à l’arrivée. |
| 2 | Démarrage et accélération. |
| 3 | Déplacement à vitesse constante, voisine de 50 km/h. |
| 4 | Décélération avec récupération d’énergie jusqu’à l’arrêt. |

### QB.4

#### Solution

À pleine charge, la masse totale est la somme des masses maximales portées par les trois essieux du DTS2.

$$m_{\max}=m_{\mathrm{avant}}+m_{\mathrm{milieu}}+m_{\text{arrière}}$$

$$m_{\max}=(8\,200+10\,000+13\,000)\ \mathrm{kg}$$

$$\boxed{m_{\max}=31\,200\ \mathrm{kg}}$$

### QB.5

#### Solution

À l’arrêt, l’énergie cinétique vaut zéro. L’énergie à restituer ou à dissiper est celle du bus au début du freinage, à $\frac{50}{3{,}6}\ \mathrm{m\,s^{-1}}$.

$$E_C=\frac12 m_{\max}v^2$$

$$E_C=\frac12\times31\,200\times\left(\frac{50}{3{,}6}\right)^2\ \mathrm{J}$$

$$\boxed{E_C\simeq 3{,}01\times10^6\ \mathrm{J}}$$

Avec $1\ \mathrm{Wh}=3\,600\ \mathrm{J}$, on obtient **environ 836 Wh**.

### QB.6

#### Solution

En conduite souple, 93 % de l’énergie cinétique parviennent à la chaîne de puissance.

$$E_{C,\mathrm{souple}}=0{,}93\,E_C$$

$$\boxed{E_{C,\mathrm{souple}}\simeq 777\ \mathrm{Wh}}$$

La récupération vers les batteries s’effectue avec le rendement global de 78 %.

$$E_{\mathrm{elec,bat,souple}}=\eta_{\mathrm{global}}\,E_{C,\mathrm{souple}}$$

$$\boxed{E_{\mathrm{elec,bat,souple}}\simeq 606\ \mathrm{Wh}}$$

### QB.7

#### Solution

En conduite saccadée, la chaîne de puissance reçoit 30 % de l’énergie cinétique.

$$E_{C,\text{saccadé}}=0{,}30\,E_C$$

$$\boxed{E_{C,\text{saccadé}}\simeq 251\ \mathrm{Wh}}$$

$$E_{\text{élec, bat, saccadé}}=\eta_{\mathrm{global}}\,E_{C,\text{saccadé}}$$

$$\boxed{E_{\text{élec, bat, saccadé}}\simeq 196\ \mathrm{Wh}}$$

### QB.8

#### Solution

En conduite souple, la dépense nette sur le trajet vaut 47 kWh après restitution de 14 kWh aux batteries. L’énergie délivrée pour la traction vaut donc

$$E_{\mathrm{traction}}=E_{\mathrm{trajet,souple}}+E_{\text{récup, souple}}$$

$$\boxed{E_{\mathrm{traction}}=61\ \mathrm{kWh}}$$

Dans la partie « conduite souple » du DRS4, reporter **61 kWh au pic**, **47 kWh au point final marqué d’une croix** et **14 kWh d’énergie récupérée** entre ces deux niveaux.

### QB.9

#### Solution

Le besoin de traction reste de 61 kWh. La restitution de 4,6 kWh ramène l’énergie nette nécessaire à

$$E_{\text{trajet, saccadé}}=E_{\mathrm{traction}}-E_{\text{récup, saccadé}}$$

$$\boxed{E_{\text{trajet, saccadé}}=56{,}4\ \mathrm{kWh}}$$

Dans la partie « conduite saccadée » du DRS4, reporter **61 kWh au pic**, **56,4 kWh au point final marqué d’une croix** et **4,6 kWh d’énergie récupérée** entre les deux.

### QB.10

#### Solution

En conduite saccadée, le besoin journalier est

$$E_{\mathrm{besoin}}=16\,E_{\text{trajet, saccadé}}$$

$$E_{\mathrm{besoin}}=902{,}4\ \mathrm{kWh}$$

Seules les recharges entre deux trajets peuvent servir à terminer les seize trajets. On peut donc compter au mieux sur la charge initiale et quinze recharges de 42 kWh.

$$E_{\mathrm{dispo}}=E_0+15\,E_{\mathrm{ch}}$$

$$E_{\mathrm{dispo}}=780\ \mathrm{kWh}$$

Il manque donc **au moins 122,4 kWh** pour terminer le service. **Les seize trajets sont impossibles en conduite saccadée avec cette recharge.**

On peut **adopter une conduite souple** pour ramener l’énergie nette à 47 kWh par trajet. Les 752 kWh nécessaires laissent alors 28 kWh à l’arrivée du seizième trajet. C’est le plus faible des soldes à l’arrivée, car chaque trajet consomme 5 kWh de plus que la recharge suivante.

Au départ du dernier trajet, il reste $150-15\times 5=75\ \mathrm{kWh}$. Même en prélevant les 61 kWh de traction avant toute récupération, on conserve une réserve de 14 kWh.

## Partie C — Les caractéristiques des composants constituant les stations de recharge aux terminus permettent-elles de délivrer la puissance de charge nécessaire ?

### QC.1

#### Solution

| Solution du DTS4 | Avantage | Inconvénient |
|---|---|---|
| Pantographe embarqué | En cas de panne d’un pantographe, seul le bus équipé est concerné. | Il faut équiper chaque bus d’un mécanisme de 80 kg, ce qui augmente la masse embarquée et le coût d’installation. |
| Pantographe inversé | Le bus porte seulement un connecteur de 4 kg. | Une panne du pantographe du terminus prive tous les bus de la recharge à ce terminus. |

### QC.2

#### Solution

Le service dépend des recharges répétées aux terminus. Avec un pantographe embarqué sur chacun des huit bus, la panne d’un pantographe affecte **un véhicule sur huit**. Les sept autres peuvent continuer à se recharger. La limitation de l’impact d’une panne justifie la solution embarquée malgré son surcoût et sa masse.

### QC.3

#### Solution

Le DTS2 indique une énergie de 150 kWh, soit 150 000 Wh, sous une tension nominale de 625 V.

$$C_{\mathrm{tot}}=\frac{E_{\mathrm{nom}}}{U_{\mathrm{nom}}}$$

$$\boxed{C_{\mathrm{tot}}=240\ \mathrm{Ah}}$$

### QC.4

#### Solution

Au taux de 4C, le courant maximal théorique correspond à quatre fois la valeur de la capacité exprimée en ampères-heures.

$$I_{\mathrm{4C}}=4\,\frac{C_{\mathrm{tot}}}{1\ \mathrm{h}}$$

$$\boxed{I_{\mathrm{4C}}=960\ \mathrm{A}}$$

Avec les seules données du DTS2, on obtient à la tension nominale des batteries un courant de $500\,000/625=800\ \mathrm{A}$, inférieur à 960 A. Pour la charge, l’énoncé précise juste après la question C.4 que la borne de 500 kW délivre 700 V en courant continu.

$$I_{\mathrm{borne}}=\frac{P_{\mathrm{borne}}}{U_{\mathrm{charge}}}$$

$$\boxed{I_{\mathrm{borne}}\simeq 714\ \mathrm{A}}$$

Le courant correspond à environ 3C. **Il est inférieur à la limite de 960 A admise pour la recharge rapide.**

### QC.5

#### Solution

Le symbole du DTS5 identifie A2 comme **un redresseur**, intégré au chargeur. Il convertit l’alimentation triphasée alternative en courant continu pour la recharge des batteries.

### QC.6

#### Solution

Le redresseur de charge rapide du DTS6 fournit une tension de **450 à 875 V en continu**, pour un courant de sortie maximal de **1 000 A** et une puissance nominale de **500 kW**.

La tension de 700 V est dans la plage et le courant nécessaire de 714 A est inférieur à 1 000 A. **Le redresseur convient pour le point de fonctionnement de la recharge rapide.**

### QC.7

#### Solution

T2 est **un transformateur abaisseur triphasé**. Il ramène la tension du réseau de 15 kV à 400 V en courant alternatif pour alimenter le redresseur A2.

### QC.8

#### Solution

| Grandeur | Sortie de T2, DTS5 | Entrée de A2, DTS6 |
|---|---|---|
| Tension | 400 V triphasés | 400 V triphasés avec neutre |
| Puissance apparente | 650 kVA | 550 kVA au maximum |

La tension triphasée correspond à celle demandée et la marge en puissance apparente est de **100 kVA**. **T2 convient sur ces deux critères.** Le raccordement doit fournir le neutre précisé par la fiche d’A2.

## Bilan

Au trafic prévu, le Trambus favorise le report modal et réduit le coût par voyageur par rapport au tramway. Son bilan sur douze ans est inférieur d’environ 1 139 tonnes d’équivalent CO₂ à celui d’un bus diesel. L’encastrement au sol reprend le moment dû au poids excentré de la borne.

La chaîne de traction fournit environ 203 kW aux roues pour un besoin de 177 kW dans la côte étudiée. Avec trois batteries, la charge nocturne et le biberonnage permettent le service quotidien en conduite souple. Le freinage saccadé laisse trop peu d’énergie récupérée pour tenir les seize trajets. La station de recharge répond aux critères de tension, de courant et de puissance du sujet.
