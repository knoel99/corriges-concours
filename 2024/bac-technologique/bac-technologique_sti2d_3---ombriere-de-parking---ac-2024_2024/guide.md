# Bac technologique STI2D — 3 - Ombrière de parking - AC 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/df669c6cdacf9a862fa191e8d519317abfc307cf#diff-5d304c4e76a858515d2c8be5135a42afa5e96faf60e04c2a70097a2a4604f56e) |

## Présentation du sujet

Cet oral de contrôle d’ingénierie, innovation et développement durable, enseignement spécifique Architecture et construction, porte sur le parking d’un supermarché du Mans. Le dossier 2024-30-AC prévoit une heure de préparation, puis vingt minutes d’interrogation dont dix minutes d’exposé. La calculatrice est autorisée.

Les Q1 à Q6 traitent des fonctions de l’ombrière, de la réglementation donnée dans le dossier, du bilan photovoltaïque et de l’adressage IPv4. Les Q7 à Q10 étudient le chargement d’un poteau et l’intérêt du projet pour le supermarché. Les calculs sont courts. Les points délicats sont le comptage des zones sur le plan, le choix du bon panneau et la distinction entre surface de toiture et section du poteau.

Pendant la préparation, répondre d’abord aux lectures directes, comme les fonctions de l’ombrière en Q1 et l’irradiation annuelle en Q3. Pour l’exposé, relever sur une feuille les résultats qui répondent aux décisions du propriétaire, notamment le seuil de couverture, les émissions évitées, la place disponible sur le réseau et la résistance du poteau.

## Partie relative aux enseignements communs

Le dossier associe des données de nature différente. Le plan donne des dimensions, le diagramme des exigences fixe la puissance crête des panneaux et les tableaux fournissent les valeurs à utiliser pour les calculs d’énergie et de CO₂.

### Q1

> [!INDICATION]
> Repérer dans les cas d’utilisation le service rendu au client et la conversion d’énergie. Dans le diagramme des exigences, suivre les liaisons de l’exigence « Supporter les panneaux solaires ».

#### Solution

Le diagramme des cas d’utilisation du DTR1 relie le client à la fonction **abriter son véhicule**. La toiture lui apporte de l’ombre et le protège des intempéries. L’ombrière valorise aussi l’espace du parking en produisant de l’électricité pour le supermarché. Les **panneaux photovoltaïques** réalisent cette conversion de l’énergie lumineuse en énergie électrique.

Le diagramme des exigences identifie deux éléments porteurs. La **charpente métallique** soutient les panneaux en toiture et transmet leurs charges aux **poteaux en béton**.

> [!METHODE]
> Pour relever une fonction et sa solution technique dans un dossier SysML, lire d’abord le service demandé à l’objet, puis les éléments reliés à l’exigence correspondante.

### Q2

> [!INDICATION]
> Décomposer le plan de masse en rectangles cotés. Regrouper les zones qui ont les mêmes dimensions de part et d’autre de l’allée.

> [!INDICATION]
> Dans l’article 40, repérer le seuil qui déclenche l’obligation puis le taux de couverture demandé pour un parking qui dépasse ce seuil.

#### Solution

Les cotes de la figure 5 du DTR2 sont en mètres. Les six rectangles se répartissent ainsi sur le plan.

| Emplacement sur le plan | Nombre de zones | Longueur (m) | Largeur (m) |
| --- | ---: | ---: | ---: |
| Deux bandes en haut du plan, de part et d’autre de l’allée | 4 | 24,10 | 11,20 |
| Bande en bas du plan, de part et d’autre de l’allée | 2 | 21,70 | 11,20 |

Le produit longueur par largeur donne l’aire d’un rectangle. En notant $L$ et $\ell$ les deux longueurs et $b$ leur largeur commune, on additionne les six aires.

$$S_{\mathrm{parking}}=b(4L+2\ell)$$

$$S_{\mathrm{parking}}=11{,}20(4\times24{,}10+2\times21{,}70)\ \mathrm{m^2}$$

$$\boxed{S_{\mathrm{parking}}=1\,565{,}76\ \mathrm{m^2}}$$

L’article 40 reproduit dans le DTR3 vise les parcs extérieurs de superficie strictement supérieure à $1\,500\ \mathrm{m^2}$. Le dossier ne signale aucun des cas d’exemption prévus au II de cet article. **Le parking est donc concerné dans le cas étudié.** La superficie minimale à couvrir avec des ombrières intégrant un procédé de production d’énergies renouvelables s’obtient en prenant la moitié de la superficie calculée.

$$S_{\min}=\frac{S_{\mathrm{parking}}}{2}$$

$$\boxed{S_{\min}=782{,}88\ \mathrm{m^2}}$$

> [!METHODE]
> Le seuil s’applique à la surface du parking. Si le parking dépasse ce seuil et ne bénéficie d’aucune exemption, le taux de couverture s’applique à l’ensemble de cette surface.

### Q3

> [!INDICATION]
> Dans le tableau du DTR4, chercher la colonne correspondant à la période demandée. Utiliser l’unité de l’irradiation pour trouver comment passer à une énergie totale.

#### Solution

La simulation donne l’énergie reçue par unité de surface dans le plan étudié au Mans. Pour une année, on relève la valeur de la colonne « Année ».

$$\boxed{\mathrm{IGP}=1\,358\ \mathrm{kWh\,m^{-2}}}$$

**Rappel de cours.** Une irradiation de $1\ \mathrm{kWh\,m^{-2}}$ correspond à une énergie reçue de $1\ \mathrm{kWh}$ sur un mètre carré pendant la durée considérée. La multiplication par la surface d’ombrière fait disparaître le mètre carré au dénominateur. Avec $S_{\mathrm{omb}}=1\,200\ \mathrm{m^2}$, on obtient

$$E_{\mathrm{sol}}=\mathrm{IGP}\,S_{\mathrm{omb}}$$

$$E_{\mathrm{sol}}=1\,358\times1\,200\ \mathrm{kWh}$$

$$\boxed{E_{\mathrm{sol}}=1\,629\,600\ \mathrm{kWh}\ \text{en un an}}$$

Le total annuel explicite sert de référence. La somme des valeurs mensuelles affichées est inférieure de $1\ \mathrm{kWh\,m^{-2}}$.

### Q4

> [!INDICATION]
> Trouver dans le diagramme des exigences la caractéristique qui permet de sélectionner une colonne du DTR5.

> [!INDICATION]
> Écrire le rendement comme rapport de l’énergie utile sur l’énergie reçue et isoler l’énergie électrique.

#### Solution

Le DTR1 spécifie une puissance crête de **390 Wc par panneau**. Il faut donc lire le rendement dans la colonne 390 Wc du tableau du DTR5, ce qui donne **20,40 %**.

Le rendement $\eta$ est le rapport de l’énergie électrique produite à l’énergie solaire reçue. Il s’écrit $0{,}2040$ sous forme décimale. En appliquant ce rendement à l’énergie reçue par les $1\,200\ \mathrm{m^2}$ supposés couverts de panneaux, on obtient

$$E_{\mathrm{elec}}=\eta E_{\mathrm{sol}}$$

$$E_{\mathrm{elec}}=0{,}2040\times1\,629\,600\ \mathrm{kWh}$$

$$\boxed{E_{\mathrm{elec}}\approx332\,400\ \mathrm{kWh}\ \text{en un an}}$$

L’estimation dépasse légèrement l’objectif de $327\,000\ \mathrm{kWh}$ par an inscrit dans le DTR1. Elle repose sur le rendement des modules et le captage estimé en Q3. La Q5 fixe une production de référence de $327\,000\ \mathrm{kWh}$ pour le calcul d’émissions.

### Q5

> [!INDICATION]
> Comparer les deux modes de production pour la même énergie annuelle. Relever dans le DTR6 le facteur du réseau français et celui du solaire.

> [!INDICATION]
> Faire le calcul en grammes de CO₂, puis convertir les deux masses dans une unité adaptée à l’échelle du projet.

#### Solution

Le dossier demande de comparer l’achat et la production sur place de $327\,000\ \mathrm{kWh}$ sur un an. Un facteur d’émission $f$ en grammes de CO₂ par kilowattheure s’applique en multipliant cette valeur par l’énergie $E$.

$$m=Ef$$

Pour l’achat au fournisseur, on utilise la moyenne RTE indiquée pour 2022, soit $60\ \mathrm{g/kWh}$. Une tonne correspond à un million de grammes.

$$m_{\mathrm{reseau}}=\frac{327\,000\times60}{10^6}\ \mathrm{t}$$

$$\boxed{m_{\mathrm{reseau}}=19{,}62\ \mathrm{t}}$$

Pour la production par l’ombrière, on utilise le facteur photovoltaïque de $45\ \mathrm{g/kWh}$ sur le cycle de vie donné dans le DTR6.

$$m_{\mathrm{solaire}}=\frac{327\,000\times45}{10^6}\ \mathrm{t}$$

$$\boxed{m_{\mathrm{solaire}}=14{,}715\ \mathrm{t}}$$

Le gain correspond à la masse d’émissions associée à l’achat diminuée de celle associée au photovoltaïque.

$$\Delta m=m_{\mathrm{reseau}}-m_{\mathrm{solaire}}$$

$$\boxed{\Delta m=4{,}905\ \mathrm{t}\ \text{de CO}_2\ \text{évitées par an}}$$

Cela représente environ **25 %** des émissions calculées pour l’achat de cette électricité. Cet ordre de grandeur est celui obtenu avec les facteurs du dossier.

### Q6

> [!INDICATION]
> Partir du préfixe indiqué sur les adresses du LAN pour déterminer le nombre de bits d’hôte. Parmi les combinaisons possibles, distinguer les adresses réservées et les adresses utilisables.

> [!INDICATION]
> Compter les équipements et interfaces qui possèdent déjà une adresse sur le LAN, y compris du côté privé du routeur.

#### Solution

Le préfixe **/24** du DTR7, équivalent au masque 255.255.255.0, fixe les trois premiers octets. Il reste huit bits d’hôte sur les 32 bits d’une adresse IPv4, soit $2^8$ combinaisons pour le dernier octet. L’adresse 192.168.200.0 identifie le réseau et 192.168.200.255 est son adresse de diffusion. Les adresses utilisables vont donc de 192.168.200.1 à 192.168.200.254.

$$N_{\mathrm{utilisables}}=2^8-2$$

$$N_{\mathrm{utilisables}}=254$$

Le routeur côté LAN utilise 192.168.200.1. Les deux stations de supervision utilisent les adresses terminant par .2 et .3, et la caméra du local celle terminant par .4. Chaque équipement ajouté demande une adresse disponible.

$$N_{\mathrm{ajout}}=N_{\mathrm{utilisables}}-4$$

$$\boxed{N_{\mathrm{ajout}}=250}$$

**L’adressage du LAN représenté est suffisant pour les dix caméras.** Dans cet inventaire, on peut par exemple leur attribuer les dix adresses de 192.168.200.5 à 192.168.200.14.

## Partie relative à l'enseignement spécifique

Le DTR8 isole le poteau le plus sollicité et la zone de toiture dont il reprend les charges. L’effort calculé à partir des charges surfaciques sert à vérifier la résistance à la compression du poteau.

### Q7

> [!INDICATION]
> Observer la droite d’action des deux forces sur la figure 10. Suivre le sens de chaque flèche par rapport aux extrémités du poteau.

#### Solution

Sur la figure 10, la force exercée en tête est verticale et dirigée vers le bas. En pied, la réaction est verticale et dirigée vers le haut. Leurs droites d’action coïncident avec l’axe du poteau, et chaque force pousse l’extrémité sur laquelle elle agit vers le centre. Le modèle retient donc **une compression axiale**.

**Rappel de cours.** Une compression centrée se reconnaît à un effort normal orienté vers l’intérieur de la pièce et appliqué dans son axe longitudinal. Dans ce modèle, la contrainte normale se calcule en divisant l’intensité de l’effort par l’aire de la section.

### Q8

> [!INDICATION]
> Multiplier chaque charge surfacique par la surface de toiture reprise par le poteau. Vérifier que les mètres carrés se simplifient.

> [!INDICATION]
> Appliquer ensuite à chacune des deux actions son coefficient de pondération indiqué dans le DTR8.

#### Solution

L’action permanente provient du poids des éléments de toiture. Dans le modèle du DTR8, la surface chargée est $S=26{,}16\ \mathrm{m^2}$ et la charge permanente par unité d’aire est $g=0{,}64\ \mathrm{kN\,m^{-2}}$.

$$G=gS$$

$$G=16{,}7424\ \mathrm{kN}$$

$$\boxed{G\approx16{,}74\ \mathrm{kN}}$$

Pour les charges d’exploitation, on conserve la même surface et on utilise $q=1{,}50\ \mathrm{kN\,m^{-2}}$.

$$Q=qS$$

$$\boxed{Q=39{,}24\ \mathrm{kN}}$$

Les coefficients de pondération majorent les deux actions pour former l’effort de calcul. On conserve la précision des valeurs intermédiaires.

$$F=1{,}35G+1{,}5Q$$

$$F=(1{,}35\times16{,}7424+1{,}5\times39{,}24)\ \mathrm{kN}$$

$$\boxed{F\approx81{,}46\ \mathrm{kN}}$$

Cette valeur s’arrondit à $81{,}5\ \mathrm{kN}$ au dixième. Pour la question suivante, on utilise la valeur imposée de $81{,}50\ \mathrm{kN}$.

### Q9

> [!INDICATION]
> Choisir la surface sur laquelle la force se répartit à l’intérieur du poteau. Avec une aire en millimètres carrés, convertir la force en newtons.

> [!INDICATION]
> Comparer la contrainte de compression à la limite donnée. Former le rapport qui mesure de combien cette limite dépasse la contrainte calculée.

#### Solution

La contrainte normale se calcule sur la section du poteau, d’aire $A_{\mathrm{p}}=70\,686\ \mathrm{mm^2}$. Cette aire correspond au disque de diamètre 300 mm. L’effort fixé par l’énoncé vaut $81\,500\ \mathrm{N}$. En prenant la valeur absolue de la contrainte de compression, on a

$$\sigma=\frac{F}{A_{\mathrm{p}}}$$

$$\sigma=\frac{81\,500}{70\,686}\ \mathrm{N\,mm^{-2}}$$

Un newton par millimètre carré vaut un mégapascal.

$$\boxed{\sigma\approx1{,}15\ \mathrm{MPa}}$$

La limite $R_{\mathrm{e}}$ donnée pour le béton armé C25/30 vaut $25\ \mathrm{MPa}$. La contrainte calculée lui est inférieure. **Le poteau est correctement dimensionné au regard de la résistance en compression dans le modèle du DTR8.**

Le coefficient de sécurité rapporte la limite du matériau à la contrainte subie. Les deux grandeurs s’expriment en mégapascals, donc leur rapport est sans unité.

$$c_{\mathrm{s}}=\frac{R_{\mathrm{e}}}{\sigma}$$

$$\boxed{c_{\mathrm{s}}\approx21{,}7}$$

> [!METHODE]
> Repérer la surface associée à chaque opération. La surface de toiture sert à convertir les charges surfaciques en kN. La section transversale du poteau sert à convertir l’effort normal en MPa.

### Q10

> [!INDICATION]
> Appuyer chaque pilier du développement durable sur un effet concret de l’installation. Réutiliser un résultat chiffré de l’étude lorsqu’il éclaire cet effet.

#### Solution

- **Environnemental** — Le parking existant sert de support à la production d’électricité renouvelable. Pour $327\,000\ \mathrm{kWh}$ produits sur un an, les facteurs de la Q5 donnent un gain de l’ordre de **4,9 tonnes de CO₂** sur l’achat de la même quantité d’électricité.
- **Sociétal** — Les auvents abritent les véhicules du soleil et des intempéries et améliorent le confort des usagers. Le DTR1 fixe aussi l’exigence de conserver le nombre de places.
- **Économique** — Chaque kilowattheure produit et consommé sur place réduit la quantité d’électricité achetée. La couverture envisagée de $1\,200\ \mathrm{m^2}$ dépasse le minimum de la Q2. La rentabilité dépend du coût de l’installation, de son entretien et du volume d’électricité consommé par le magasin au moment de la production.

**L’ombrière présente donc un intérêt pour ce parking en améliorant le confort des usagers, en produisant de l’électricité sur place et en réduisant les émissions estimées.**

## Bilan

- **Lire un plan et appliquer une règle de couverture.** Délimiter les surfaces qui entrent dans le calcul, relever leurs dimensions, puis appliquer le seuil et le taux demandés.
- **Suivre les unités dans un bilan photovoltaïque.** Passer des kilowattheures par mètre carré à l’énergie captée par l’ensemble des panneaux. Appliquer ensuite le rendement et comparer les émissions sur une base énergétique commune.
- **Dimensionner un réseau ou vérifier un poteau.** En IPv4, partir du préfixe et déduire les adresses réservées et occupées. En mécanique, identifier la sollicitation, calculer l’effort total puis la contrainte avec la bonne section.

À l’oral, associer chaque conclusion à sa donnée de contrôle. Le plan et l’article justifient la couverture, le bilan de CO₂ éclaire l’intérêt environnemental, le décompte des adresses répond au besoin des caméras et la comparaison des contraintes valide le poteau dans le modèle fourni.
