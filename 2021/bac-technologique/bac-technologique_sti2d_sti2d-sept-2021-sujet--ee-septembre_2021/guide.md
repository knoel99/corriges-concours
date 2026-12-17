# Bac technologique STI2D — Ingénierie, innovation et développement durable, Énergies et environnement · Septembre 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/078a247148100a1edc181b3d0c281cf50e85d8ca#diff-44bfc40e9f9d4a3155baa0b633442f4c6aea3ad8cde4b3aeba24d37759ac7120) |

## Présentation du sujet

L’épreuve d’ingénierie, innovation et développement durable, enseignement spécifique Énergies et environnement, dure 4 heures. Le sujet suit une chaudière à granulés depuis le choix du combustible jusqu’à l’alimentation électrique de secours.

La partie commune (12 points, 2 h 30 indicatives) compare les émissions des chauffages, estime le besoin de granulés et règle la combustion. Elle mobilise la lecture de graphiques, les pourcentages, le pouvoir calorifique, la masse volumique et un algorigramme de régulation. Les lectures de DT1 à DT5 et les conversions des Q3.1 à Q3.4 permettent d’avancer rapidement avant les calculs en chaîne de la partie 4.

La partie spécifique (8 points, 1 h 30 indicative) vérifie une simulation du motoréducteur, établit un bilan énergétique et étudie le secours électrique. A et B sont obligatoires. Les deux choix sont corrigés ici. Le jour de l’épreuve, traiter **C ou D**. Le choix C mobilise la lecture de tensions et les caractéristiques d’un convertisseur. Le choix D mobilise le rendement de l’onduleur et le calcul d’autonomie.

Les deux ensembles sont indépendants. Préparer une copie pour chacun et rendre les documents réponses demandés. Pour s’entraîner, tenter chaque question puis ouvrir l’indication en cas de blocage. Après la résolution, contrôler l’unité et la référence au document technique.

## Partie commune — Chaudière à granulés

## Partie 1 — Le chauffage au bois permet-il de réduire les émissions de gaz à effet de serre ?

Les facteurs du DT1 rapportent les émissions de gaz à effet de serre à une même quantité de chaleur utile. **Rappel de cours.** Une part exprimée en pourcentage se convertit en fraction pour effectuer une pondération. Dans cette partie, on passe du facteur d’émission de chaque énergie à sa contribution dans la répartition étudiée.

### Q1.1

> [!INDICATION]
> Repérer l’unité du graphique du DT1 et comparer les longueurs des barres.

#### Solution

Selon le DT1, **le fioul** présente le facteur d’émission le plus élevé, à **466 kg éq. CO₂ par MWh utile**.

Le MWh utile désigne la chaleur obtenue chez l’usager. Le graphique permet donc de comparer les émissions des énergies pour un même service de chauffage.

### Q1.2

> [!INDICATION]
> Dans le DT1, lire la ligne qui décrit les usages des foyers français et en rechercher la plus grande valeur.

#### Solution

**L’électricité** est l’énergie la plus utilisée pour le chauffage des foyers français, avec **35,1 %** dans le DT1.

### Q1.3

> [!INDICATION]
> Passer des pourcentages aux fractions et reprendre le calcul donné pour le gaz sur chacune des autres colonnes.

#### Solution

Pour chaque énergie, la contribution demandée est le produit de la part d’utilisation (en fraction) par le facteur d’émission par MWh utile.

| Énergie | Calcul | Contribution (kg éq. CO₂/MWh utile) |
| --- | --- | ---: |
| Gaz | $0{,}286 \times 222$ | 63,5 |
| Électricité | $0{,}351 \times 180$ | 63,2 |
| Fioul | $0{,}154 \times 466$ | **71,8** |
| Bois (en moyenne) | $0{,}173 \times 37$ | 6,4 |

**Le fioul apporte la contribution la plus élevée parmi les quatre énergies comparées.**

> [!METHODE]
> On obtient une contribution en multipliant deux termes. Une énergie fréquemment utilisée peut avoir un facteur d’émission inférieur et peser tout de même lourd dans le total. Pour classer les contributions, comparer les produits avec le même arrondi.

### Q1.4

> [!INDICATION]
> Comparer les facteurs d’émission des solutions possibles en conservant la même quantité de chaleur utile.

#### Solution

**Il faut remplacer le fioul par du bois**, par exemple des granulés. Pour une même chaleur utile, le facteur moyen de la filière bois du DT1 est de 37 kg éq. CO₂/MWh, contre 466 pour le fioul.

Le DT1 retient une analyse de cycle de vie. Elle tient compte des activités qui vont de la production du combustible à son usage, dont le conditionnement et le transport. La moyenne de 37 concerne la filière bois dans le graphique.

## Partie 2 — Quel est l’impact du chauffage au bois sur les émissions de particules fines ?

Cette partie utilise les statistiques de PM10 de l’Île-de-France en 2010. **Rappel de cours.** Lorsque des proportions sont emboîtées, on multiplie les fractions successives pour les rapporter au total. Après une modification des émissions, le nouveau total sert de dénominateur aux nouvelles parts.

### Q2.1

> [!INDICATION]
> Relier le diamètre indiqué dans le DT1 à l’endroit où les particules peuvent pénétrer, puis relever les risques décrits.

#### Solution

Le diamètre des PM10 est inférieur à 10 µm selon le DT1. Leur petite taille leur permet de pénétrer dans l’appareil respiratoire. Elles peuvent transporter des métaux lourds et des hydrocarbures cancérigènes. L’exposition à ces particules augmente notamment **les risques d’accidents cardiaques et vasculaires cérébraux et de certains cancers, dont celui du poumon**.

### Q2.2

> [!INDICATION]
> Appliquer la proportion liée au bois à la part du résidentiel dans le diagramme circulaire. Vérifier sur quelle base est donnée la part du trafic routier.

#### Solution

Le résidentiel représente 29 % des PM10 d’Île-de-France en 2010. Le bois représente 80 % des émissions de ce secteur.

$$p_{\mathrm{bois}} = p_{\text{résidentiel}} \times p_{\mathrm{bois}\mid\text{résidentiel}}$$

$$\boxed{0{,}29 \times 0{,}80 = 23{,}2\,\%}$$

**Le chauffage domestique au bois représente 23,2 % des émissions totales**, contre **25 %** pour le trafic routier, soit 1,8 point de moins.

Sur 100 unités de PM10, 29 viennent du résidentiel. On prend 80 % de ces 29 unités. Le résultat ainsi ramené à 100 a le même dénominateur que la part de la route.

### Q2.3

> [!INDICATION]
> Prendre pour base les émissions du chauffage domestique au bois obtenues à la question précédente et appliquer la proportion attribuée aux foyers ouverts.

#### Solution

Les foyers ouverts émettent la moitié des particules dues au chauffage domestique au bois.

$$p_{\mathrm{ouvert}} = p_{\mathrm{bois}} \times p_{\mathrm{ouvert}\mid\mathrm{bois}}$$

$$\boxed{0{,}232 \times 0{,}50 = 11{,}6\,\%}$$

Le calcul peut se vérifier directement en suivant les trois niveaux du DT1, du résidentiel au bois puis aux foyers ouverts.

$$0{,}29 \times 0{,}80 \times 0{,}50 = 0{,}116$$

### Q2.4

> [!INDICATION]
> Partir de 100 unités de PM10 avant remplacement. Évaluer la nouvelle contribution des appareils remplacés avec le facteur donné par le DT1.

> [!INDICATION]
> Conserver les émissions des autres appareils et secteurs pour recalculer le total. Choisir ce total si l’on demande une part après remplacement.

#### Solution

À service de chauffage égal, le remplacement des foyers ouverts par des foyers fermés à granulés divise les émissions de ces appareils par huit. On prend les émissions totales initiales comme base 100.

$$p_{\text{remplacés}} = \frac{p_{\mathrm{ouvert}}}{8}$$

$$p_{\text{remplacés}} = 1{,}45\,\%\ \text{du total initial}$$

$$\Delta p = p_{\mathrm{ouvert}} - p_{\text{remplacés}}$$

$$\boxed{\Delta p = 10{,}15\,\%\ \text{du total initial}}$$

Les autres émissions restant identiques, le total passe de 100 à 89,85. Les nouveaux appareils représentent alors $1{,}45/89{,}85$, soit **environ 1,6 % du nouveau total**. Le chauffage domestique au bois dans son ensemble représente $(11{,}6+1{,}45)/89{,}85$, soit **environ 14,5 % du nouveau total**. Le remplacement réduit fortement la pollution particulaire due aux foyers ouverts.

| Poste d’émission | Avant, sur la base initiale de 100 | Après, sur la même base |
| --- | ---: | ---: |
| Appareils remplacés | 11,60 | 1,45 |
| Autres appareils de chauffage au bois | 11,60 | 11,60 |
| Autres émissions | 76,80 | 76,80 |
| Total | 100,00 | 89,85 |

> [!PIEGE]
> La division par huit porte sur les émissions des foyers ouverts étudiés. La baisse de 87,5 % pour ces appareils se traduit par une baisse de 10,15 % pour le total régional, dans l’hypothèse du remplacement étudié.

## Partie 3 — Comment évaluer la consommation annuelle en granulés ?

On dimensionne un silo pour assurer le même service de chauffage qu’avec l’installation au fioul. **Rappel de cours.** Le PCI donne l’énergie libérée par unité de produit. La chaudière transmet une fraction de cette énergie, son rendement, sous forme de chaleur utile. La masse volumique lie ensuite la masse de combustible au volume de stockage.

### Q3.1

> [!INDICATION]
> Lire avec la valeur de chaque PCI la quantité de produit à laquelle elle se rapporte, puis préparer la conversion pour travailler en kilogrammes.

#### Solution

Selon le DT2, le PCI du **fioul est de 9,97 kWh par litre** et celui des **granulés de 4 600 kWh par tonne**, soit 4,60 kWh par kilogramme.

Les unités du PCI préparent les calculs suivants. Multiplier un PCI donné en kWh/L par un volume en L donne une énergie en kWh. Avec un PCI en kWh/kg, le facteur à multiplier est une masse en kg.

### Q3.2

> [!INDICATION]
> Calculer l’énergie libérée par le fioul sur l’année, puis utiliser le rendement pour isoler la chaleur produite par la chaudière.

#### Solution

L’énergie thermique produite est l’énergie du fioul consommé multipliée par le rendement de l’ancienne chaudière.

$$E_T = V_{\mathrm{fioul}} \times PCI_{\mathrm{fioul}} \times \eta_{\mathrm{fioul}}$$

$$\boxed{1\,380 \times 9{,}97 \times 0{,}75\,\mathrm{kWh} \simeq 10\,319\,\mathrm{kWh}}$$

La combustion libère 13 758,6 kWh sur l’année. L’ancienne chaudière en transmet les trois quarts comme chaleur utile. L’énergie produite est donc inférieure à l’énergie chimique apportée.

### Q3.3

> [!INDICATION]
> Choisir dans le DT3 la ligne qui correspond au régime demandé. Écrire ensuite l’énergie utile en fonction du PCI par kilogramme et de la masse.

#### Solution

Le DT3 donne un rendement à charge partielle de **91 %**. Pour produire la même énergie utile, la masse de granulés nécessaire est donnée par

$$m_{\text{granulés}} = \frac{E_T}{\eta_{\text{granulés}} \times PCI_{\text{granulés}}}$$

$$\boxed{\frac{10\,319}{0{,}91 \times 4{,}60}\,\mathrm{kg} \simeq 2\,465\,\mathrm{kg}}$$

Le produit du PCI par 0,91 donne environ 4,19 kWh utiles pour un kilogramme de granulés. Diviser le besoin de chaleur annuel par cette quantité donne la masse nécessaire.

### Q3.4

> [!INDICATION]
> Utiliser la masse volumique pour remonter au volume occupé. Comparer ce volume à la plage de capacité du silo.

#### Solution

La masse volumique donnée au DT4 est de $600\ \mathrm{kg\,m^{-3}}$.

$$V_{\text{granulés}} = \frac{m_{\text{granulés}}}{\rho_{\text{granulés}}}$$

$$\boxed{\frac{2\,465}{600}\,\mathrm{m^3} \simeq 4{,}11\,\mathrm{m^3}}$$

Le DT5 indique un volume utile réglable de 3,2 à 4,6 m³ pour le silo ECO200P. **Le silo convient avec un réglage donnant au moins 4,11 m³.** À sa capacité maximale, il peut contenir $2\,760\ \mathrm{kg}$ avec la masse volumique du DT4.

> [!METHODE]
> Pour dimensionner un stockage, comparer des volumes utiles. Le volume annoncé par le fabricant tient compte de la géométrie du silo. À 3,2 m³, le silo ne suffirait pas pour la saison. Le réglage qui donne 4,6 m³ laisse environ 0,49 m³ de marge.

### Q3.5

> [!INDICATION]
> Suivre les deux courbes supérieures jusqu’à la graduation qui suit 2018. Examiner aussi les courbes d’échanges pour interpréter l’écart.

#### Solution

À l’abscisse 2019 du DT6, on lit une **production d’environ 1,67 million de tonnes** et une **consommation d’environ 1,80 million de tonnes**. Les importations dépassent les exportations. Ce solde positif permet de couvrir l’écart d’environ 0,13 million de tonnes.

Sous l’hypothèse d’une variation de stock négligeable, le bilan s’écrit sous la forme suivante.

$$m_{\text{consommation}} \simeq m_{\text{production}} + m_{\text{importations}} - m_{\text{exportations}}$$

À la précision du graphique, les importations sont de l’ordre de 0,31 Mt et les exportations de l’ordre de 0,19 Mt. L’écart entre ces deux flux est compatible avec l’écart lu entre production et consommation.

### Q3.6

> [!INDICATION]
> Diviser une quantité en tonnes par une quantité en tonnes par foyer. Sélectionner sur le graphique le tonnage correspondant à l’origine demandée.

#### Solution

On divise le tonnage produit en France par la consommation moyenne annuelle d’un foyer.

$$N_{\mathrm{foyers}} = \frac{m_{\mathrm{production}}}{m_{\mathrm{par\,foyer}}}$$

$$\boxed{\frac{1{,}67 \times 10^6}{2{,}5} \simeq 6{,}7 \times 10^5}$$

**La production française de 2019 aurait pu chauffer environ 670 000 foyers** sur une année.

### Q3.7

> [!INDICATION]
> Chercher un argument étayé pour chacun des trois volets. Réutiliser les comparaisons d’émissions, le bilan de consommation et les volumes de production.

#### Solution

- **Économie.** Les granulés valorisent des résidus de l’industrie du bois. La production française peut couvrir les besoins d’un grand nombre de foyers. Le rendement à charge partielle élevé limite la quantité de combustible nécessaire pour un besoin de chaleur donné.
- **Social.** La fabrication et la distribution des granulés soutiennent l’activité de la filière bois. Un foyer fermé à granulés réduit l’exposition aux particules par rapport à une cheminée ouverte. Le stockage saisonnier et l’alimentation automatisée facilitent l’usage.
- **Environnement.** Dans le DT1, la filière bois émet moins de gaz à effet de serre par MWh utile que le fioul. Remplacer les foyers ouverts par des appareils à granulés réduit aussi les PM10. La gestion de la ressource forestière et les émissions liées à la fabrication et au transport entrent dans le bilan.

## Partie 4 — Comment optimiser le fonctionnement de la chaudière ?

Les questions relient trois grandeurs successives, le besoin de chauffe, la dose de combustible et le débit d’air. **Rappel de cours.** Le produit de la masse, de la capacité thermique massique et de l’écart de température donne une énergie. Une puissance ou un débit rapporte une quantité à une durée. En fin de partie, la boucle de régulation agit sur le débit d’air en fonction de la mesure de la sonde lambda.

### Q4.1

> [!INDICATION]
> Partir des ports externes du DR1. Pour chaque trait, nommer ce qui circule et suivre ce flux jusqu’à son bloc destinataire.

#### Solution

| Couleur | Traits à repasser sur le DR1 |
| --- | --- |
| **Bleu** | Consigne de température jusqu’au tableau de commande, puis bus eBUS reliant ce tableau aux cartes. Mesure de température extérieure jusqu’à la carte de gestion du chauffage et sortie de la sonde de température d’eau de départ jusqu’à cette même carte. |
| **Vert** | Entrée des granulés dans le stockage journalier, puis liaisons du stockage à la vis de dosage, de la vis de dosage à la vis anti-retour de flammes et de celle-ci à la chambre de combustion. |
| **Rouge** | Liaison « Chaleur » de la chambre de combustion vers l’échangeur de chaleur. |

Le stockage journalier envoie la matière vers les deux vis. Les consignes de rotation adressées à ces vis sont des informations portant sur leur commande. Pour la mesure de température d’eau, repérer le piquage sur le départ et suivre le signal depuis la sortie de la sonde.

### Q4.2

> [!INDICATION]
> Lire d’abord la consigne intérieure au changement d’horaire. Choisir ensuite sa courbe dans le DT7 et partir de la température extérieure sur l’axe horizontal.

#### Solution

Après 5 h, la consigne intérieure est de 20 °C. Sur le DT7, à 7 °C de température extérieure, la courbe de consigne 20 °C donne environ 42,4 °C au départ. À l’entier supérieur,

$$\boxed{\theta_{\mathrm{edc}} = 43\,^\circ\mathrm{C}}$$

> [!METHODE]
> Une famille de courbes exige deux choix. La consigne intérieure fixe la courbe, puis la température extérieure de 7 °C fixe l’abscisse. La verticale à cette abscisse rencontre la courbe de confort et la projection horizontale donne la température d’eau demandée. L’arrondi à l’entier supérieur se fait après cette lecture.

### Q4.3

> [!INDICATION]
> Convertir la contenance en masse d’eau. Construire l’écart entre la température de retour donnée dans la question et la consigne calculée.

#### Solution

La contenance en eau de la chaudière est de 90 L d’après le DT3. Comme l’eau a une masse volumique de $1\,000\ \mathrm{kg\,m^{-3}}$, la masse d’eau chauffée est de 90 kg. L’élévation de température entre le retour à 23 °C et le départ à 43 °C est de 20 °C.

$$Q_E = m_{\mathrm{eau}}\, C\,(\theta_{\mathrm{edc}}-\theta_{\mathrm{retour}})$$

$$\boxed{90 \times 4\,185 \times 20\,\mathrm{J} = 7{,}533 \times 10^6\,\mathrm{J}}$$

La conversion des litres en mètres cubes donne $90\,\mathrm L$ sous la forme $0{,}090\,\mathrm{m^3}$. En multipliant par $1\,000\,\mathrm{kg\,m^{-3}}$, on obtient 90 kg. Le départ à 36 °C décrit la situation précédente. Le bilan demandé prend comme température initiale les 23 °C du retour.

### Q4.4

> [!INDICATION]
> Utiliser le lien entre une énergie en joules, une durée en secondes et une puissance en watts.

#### Solution

La montée en température doit s’effectuer en 600 s.

$$P_c = \frac{Q_E}{\Delta t}$$

$$\boxed{\frac{7{,}533 \times 10^6}{600}\,\mathrm{W} = 12\,555\,\mathrm{W}}$$

### Q4.5

> [!INDICATION]
> Convertir séparément les kilogrammes en grammes et les mètres cubes en millimètres cubes, puis utiliser le volume utile par tour.

#### Solution

Un kilogramme vaut $10^3$ g et un mètre cube vaut $10^9\ \mathrm{mm^3}$. On obtient

$$\boxed{600 \times 10^{-6}\,\mathrm{g\,mm^{-3}} = 6{,}0 \times 10^{-4}\,\mathrm{g\,mm^{-3}}}$$

La masse maximale par tour correspond au remplissage du volume utile indiqué par le DT4.

$$m_{\mathrm{tour,max}} = \rho_{\text{granulés}} V_{\mathrm{tour}}$$

$$\boxed{6{,}0 \times 10^{-4} \times 125\,000\,\mathrm{g} = 75\,\mathrm{g}}$$

> [!PIEGE]
> Le facteur de conversion des longueurs est au cube pour les volumes. Le kilogramme donne un facteur $10^3$ au numérateur et le mètre cube un facteur $10^9$ au dénominateur. Au remplissage maximal, les unités de volume se simplifient et on trouve une masse par tour.

### Q4.6

> [!INDICATION]
> Lire la vitesse de sortie sur le DT8 et exprimer la durée d’un cycle dans l’unité de temps de cette vitesse.

#### Solution

Le DT8 indique 3 tr/min en sortie du motoréducteur. Pour un cycle de 20 s,

$$n_{\mathrm{tours}} = N_{\mathrm{vis}}\,t_{\mathrm{cycle}}$$

$$\boxed{3 \times \frac{20}{60} = 1\ \text{tour}}$$

### Q4.7

> [!INDICATION]
> Calculer d’abord la masse pour les dix minutes, puis la rapporter à ce que fournit un tour complet. Examiner comment interpréter la partie décimale de ce nombre.

#### Solution

$$m_{\mathrm{totale}} = \dot m_{\text{granulés}}\,\Delta t$$

$$\boxed{0{,}7 \times 600\,\mathrm{g} = 420\,\mathrm{g}}$$

Avec 75 g au maximum par cycle d’un tour,

$$n_{\text{équivalent}} = \frac{m_{\mathrm{totale}}}{m_{\mathrm{tour,max}}}$$

$$\frac{420}{75} = 5{,}6$$

Il faut **six déclenchements** pour atteindre la masse demandée. Cinq cycles au débit maximal apportent 375 g. Il reste 45 g à doser au sixième, ou bien six cycles complets apportent 450 g si la commande impose des cycles entiers.

> [!METHODE]
> Le débit moyen de 0,7 g/s porte sur toute la séquence de chauffe. Le cycle alimenté à pleine dose dure 20 s et délivre 75 g. Les 5,6 cycles équivalents correspondent à 112 s de marche du moteur sur 600 s si le dosage est proportionnel à la durée de marche.

### Q4.8

> [!INDICATION]
> Projeter la valeur de référence sur la courbe du DT9 et lire l’ordonnée. Appliquer ce rapport massique à la dose de granulés, puis revenir au volume avec la masse volumique de l’air.

#### Solution

Pour $\lambda_{\text{réf}}=1{,}3$, le DT9 donne un rapport massique **$A/G \simeq 7{,}7$**. La dose de granulés vaut 0,075 kg par cycle.

$$m_{\mathrm{air}} = \frac{A}{G}\,m_{\text{granulés}}$$

$$\boxed{7{,}7 \times 0{,}075\,\mathrm{kg} \simeq 0{,}58\,\mathrm{kg}}$$

$$V_{\mathrm{air}} = \frac{m_{\mathrm{air}}}{\rho_{\mathrm{air}}}$$

$$\boxed{\frac{7{,}7 \times 0{,}075}{1{,}204}\,\mathrm{m^3} \simeq 0{,}48\,\mathrm{m^3}}$$

### Q4.9

> [!INDICATION]
> Calculer combien de cycles de 20 s correspondent à une heure à ce rythme, puis comparer le débit obtenu au maximum du DT3.

#### Solution

Chaque cycle dure 20 s. Le débit horaire correspondant est

$$q_{V,\mathrm{air}} = \frac{V_{\mathrm{air}}}{t_{\mathrm{cycle}}}$$

$$\boxed{0{,}480 \times \frac{3\,600}{20}\,\mathrm{m^3\,h^{-1}} \simeq 86\,\mathrm{m^3\,h^{-1}}}$$

Le débit maximal est de $290\ \mathrm{m^3\,h^{-1}}$ d’après le DT3. **Le débit demandé est inférieur au débit maximal du moto-ventilateur.**

### Q4.10

> [!INDICATION]
> Projeter les deux bords de la bande grisée du DT9 sur l’axe des abscisses et utiliser les petites graduations.

#### Solution

La bande grisée du DT9 s’étend entre les deux limites suivantes.

$$\boxed{\lambda_{\mathrm{mini}} = 1{,}2}$$

$$\boxed{\lambda_{\mathrm{maxi}} = 1{,}4}$$

Sous la borne inférieure, le mélange est riche en combustible. Au-dessus de la borne supérieure, le mélange est pauvre. La zone idéale donne deux seuils au programme de régulation.

### Q4.11

> [!INDICATION]
> Déterminer comment une variation de la consigne de vitesse agit sur l’air admis puis sur la valeur mesurée de lambda.

> [!INDICATION]
> Observer quelle modification de la consigne suit la sortie latérale de chaque losange. Chercher la condition qui rend cette modification utile.

#### Solution

Une augmentation de la vitesse du moto-ventilateur augmente le débit d’air frais et la valeur de $\lambda$. Dans le DR2, les deux losanges sont des tests « Si ». La sortie de droite correspond à « Oui » et la sortie du bas à « Non ».

| Losange du DR2 | Condition | Branche vraie | Branche fausse |
| --- | --- | --- | --- |
| Premier | **$\lambda > 1{,}4$** | Diminuer $C_v$ de 10 | Passer au second test |
| Second | **$\lambda < 1{,}2$** | Augmenter $C_v$ de 10 | Conserver $C_v$ |

Après l’initialisation à 512 et la première pause de 10 s, lire $\lambda$ tant que la chaudière est en marche. Au terme de chaque passage, attendre 10 s avant la mesure suivante. Aux bornes de la zone idéale, la consigne reste constante.

> [!METHODE]
> La correction agit dans le sens qui ramène la mesure vers l’intervalle visé. Un mélange trop pauvre correspond à un excès d’air. Le ventilateur ralentit alors. Pour un mélange riche, il accélère, ce qui augmente le débit d’air. Les comparaisons strictes maintiennent la consigne tant que la mesure appartient à la bande grisée, bords inclus.

## Partie spécifique — Énergies et environnement

## Partie A — Quelle est la consommation énergétique de la chaîne de puissance liée à la vis de dosage ?

Le réducteur et le moteur se contrôlent à partir de grandeurs différentes. **Rappel de cours.** Pour un arbre en rotation, la puissance mécanique vaut $P = C\omega$, avec $\omega$ en rad/s. Le rapport de transmission compare les vitesses et le rendement compare les puissances de sortie et d’entrée.

### QA.1

> [!INDICATION]
> Suivre le parcours entre la borne d’alimentation et la vis de dosage. Nommer la forme de l’énergie après chaque bloc.

#### Solution

Sur le DRS1, repasser en bleu **l’entrée 230 V AC jusqu’au contacteur de la vis de dosage**, puis la liaison électrique **du contacteur au motoréducteur** et la liaison d’énergie mécanique de rotation **du motoréducteur à la vis sans fin**. Le branchement commun à l’entrée est suivi jusqu’à la branche de la vis de dosage.

### QA.2

> [!INDICATION]
> Délimiter le réducteur entre l’arbre moteur et l’arbre de la vis. Relever une vitesse et une puissance de chaque côté de cette frontière.

> [!INDICATION]
> Utiliser deux rapports sortie sur entrée, l’un avec les vitesses et l’autre avec les puissances mécaniques.

#### Solution

Dans le DTS3, l’arbre moteur tourne à 2 914 tr/min et la vis à 2,914 tr/min. Les puissances mécaniques à l’entrée et à la sortie du réducteur sont respectivement 30,51 W et 6,102 W. D’après le DTS10,

$$r = \frac{N_{\mathrm{sortie}}}{N_{\text{entrée}}}$$

$$\boxed{\frac{2{,}914}{2\,914} = \frac{1}{1\,000}}$$

$$\eta_{\text{réducteur}} = \frac{P_{\text{méc,sortie}}}{P_{\text{méc,entrée}}}$$

$$\boxed{\frac{6{,}102}{30{,}51} = 20\,\%}$$

> [!METHODE]
> Les vitesses étant dans la même unité, on peut les diviser directement. L’afficheur de 41,16 W mesure une puissance électrique en amont du moteur. Pour obtenir le rendement du seul réducteur, la puissance d’entrée se lit sur l’arbre moteur. Le contrôle par les couples est possible puisque la puissance mécanique vaut $C\omega$.

$$\eta_{\text{réducteur}} = r\,\frac{C_{\mathrm{sortie}}}{C_{\text{entrée}}}$$

$$10^{-3} \times \frac{20}{0{,}10} = 0{,}20$$

### QA.3

> [!INDICATION]
> Vérifier séparément le rapport de vitesses et le rendement en utilisant les valeurs de la fiche constructeur.

#### Solution

Le DTS1 donne le rapport $1/1\,000$ et un rendement de 25 %. **Le rapport de réduction est conforme. Le rendement du modèle est inférieur de 5 points au rendement constructeur.** La modélisation du réducteur est donc validée pour la vitesse de rotation et sous-estime le rendement de conversion.

L’écart de rendement s’exprime en points quand on soustrait deux pourcentages. Pour analyser l’effet sur la simulation, à puissance mécanique d’entrée égale, un rendement plus faible donne une puissance de sortie plus faible.

### QA.4

> [!INDICATION]
> Repérer les afficheurs couplés au bloc moteur, l’un en sortie mécanique et l’autre à l’entrée électrique. Lire leurs unités.

#### Solution

Les afficheurs du DTS3 donnent **un couple moteur de 0,10 N·m** et **une intensité consommée de 238,6 mA**, soit **0,2386 A**.

Les 20 N·m du DTS3 se situent en sortie du réducteur. Le couple de l’arbre moteur se situe en amont. L’affichage du courant emploie les milliampères, d’où le facteur $10^{-3}$ lors du passage aux ampères.

### QA.5

> [!INDICATION]
> Sur chacun des deux graphiques, élever une verticale à l’abscisse demandée et projeter le point d’intersection sur l’axe des ordonnées.

#### Solution

À l’abscisse $N_{\mathrm{mot}} = 2\,900\ \mathrm{tr\,min^{-1}}$ sur les deux courbes du DTS2, la projection sur les axes verticaux donne **$C_{\mathrm{const}}\simeq 0{,}10\ \mathrm{N\,m}$** et **$I_{\mathrm{const}}\simeq 0{,}22\ \mathrm{A}$**.

Près de 2 900 tr/min, les deux courbes varient rapidement. Une petite erreur horizontale change sensiblement l’ordonnée. La précision des lectures reste de l’ordre de quelques centièmes d’ampère et du centième de N·m.

### QA.6

> [!INDICATION]
> Convertir les résultats du modèle et ceux du constructeur dans les mêmes unités. Examiner la vitesse de fonctionnement à laquelle chaque valeur correspond.

#### Solution

La simulation donne 0,10 N·m et environ 0,239 A à 2 914 tr/min. À 2 900 tr/min, le couple constructeur est du même ordre et l’intensité lue est d’environ 0,22 A. **Le modèle du moteur est cohérent au voisinage de ce point de fonctionnement**, compte tenu de la précision des courbes et du léger écart de vitesse. La comparaison du réducteur conserve l’écart de rendement relevé en QA.3.

L’écart de courant entre la lecture et l’afficheur est d’environ 0,02 A. L’écart de vitesse est de 14 tr/min. La comparaison vérifie l’ordre de grandeur et la cohérence au point étudié, avec la précision du DTS2.

### QA.7

> [!INDICATION]
> Choisir la courbe dont l’ordonnée est le nombre de tours de la vis et lire l’abscisse correspondant à un tour.

#### Solution

Sur la courbe « Nombre de tours de la vis de dosage » du DTS3, le curseur proche d’un tour (1,001 tour) donne $t=20{,}664\ \mathrm{s}$. **La durée d’un cycle simulé est d’environ 20,7 s.**

La simulation entière dure 25 s. Pour la vis tournant à 2,914 tr/min, le calcul approché $60/2{,}914$ donne environ 20,6 s par tour. La lecture du curseur du DTS3 est du même ordre et porte sur le premier tour simulé.

### QA.8

> [!INDICATION]
> Chercher la puissance du côté électrique du bloc moteur. Sur la courbe d’énergie, lire l’ordonnée au temps trouvé en QA.7.

> [!INDICATION]
> Pour convertir en wattheures, s’appuyer sur la relation entre une heure et le nombre de secondes qu’elle contient.

#### Solution

Le modèle du DTS3 affiche **une puissance électrique de 41,16 W**. La courbe d’énergie donne **839,3 J** à 20,664 s, au terme du cycle. Cette lecture correspond à une puissance moyenne sur le cycle d’environ $40{,}6\ \mathrm{W}$, proche de la valeur affichée. Pour convertir la valeur numérique de l’énergie des joules en wattheures, on divise par 3 600.

$$W_{\text{élec,Wh}} = \frac{W_{\text{élec,J}}}{3\,600}$$

$$\boxed{\frac{839{,}3}{3\,600}\,\mathrm{Wh} \simeq 0{,}233\,\mathrm{Wh}}$$

On peut vérifier l’afficheur de puissance active du moteur avec la tension, l’intensité et le facteur de puissance indiqués.

$$P_{\text{élec}} = U_{\mathrm{eff}} I_{\mathrm{eff}} \cos\varphi$$

$$230 \times 0{,}2386 \times 0{,}75\,\mathrm{W} \simeq 41{,}16\,\mathrm{W}$$

La courbe cumulée donne l’énergie du cycle. En supposant la puissance affichée constante pendant 20,664 s, le produit $P_{\text{élec}}\Delta t$ donne environ 851 J, de l’ordre de la valeur lue. La lecture de 839,3 J est retenue pour le cycle tracé.

## Partie B — Est-ce intéressant d’un point de vue de l’efficacité énergétique de remplacer la chaudière au fioul domestique par la chaudière à granulés « Euroclima » ?

La consommation des auxiliaires dépend de leur durée de fonctionnement. **Rappel de cours.** Un watt multiplié par une heure donne un wattheure. Un diagramme de Sankey répartit l’énergie reçue entre les sorties utiles et les pertes. Délimiter le système aide à choisir les termes du bilan.

### QB.1

> [!INDICATION]
> Convertir chaque durée en heures. Traiter les lignes « en continu » sur une journée entière avant de sommer les énergies.

#### Solution

Pour chaque chaîne, $W_{\mathrm{jour},i}=P_i t_i$ avec $P_i$ en watts et $t_i$ en heures. Le DRS2 se complète ainsi.

| Chaîne | Puissance (W) | Durée journalière (h) | Énergie (Wh) |
| --- | ---: | ---: | ---: |
| Turbine d’aspiration des granulés | 1 200 | 0,05 | 60 |
| Vis de dosage | 40 | 0,10 | 4 |
| Vis de sécurité | 40 | 0,10 | 4 |
| Vis de décendrage | 40 | 0,05 | 2 |
| Ventilateur d’extraction des fumées | 32 | 24 | 768 |
| Platine de régulation électronique | 11 | 24 | 264 |
| **Total** | | | **1 102** |

Pour la turbine, trois minutes valent $3/60$ h. Le calcul $1\,200 \times 3/60$ donne 60 Wh. Le ventilateur fonctionne pendant 24 h dans ce scénario, ce qui explique son poids dans le bilan malgré sa puissance nominale plus faible.

### QB.2

> [!INDICATION]
> Multiplier le total quotidien par la durée de chauffe donnée. Classer les chaînes avec la colonne des énergies du DRS2.

#### Solution

La saison de chauffe dure 182 jours selon l’énoncé.

$$W_{\text{année}} = 182\,W_{\mathrm{jour}}$$

$$\boxed{1\,102 \times 182\,\mathrm{Wh} = 200{,}564\,\mathrm{kWh}}$$

Les deux chaînes les plus consommatrices sont **le ventilateur d’extraction des fumées** et **la platine de régulation électronique**.

Les 768 Wh et les 264 Wh des deux charges continues représentent ensemble 1 032 Wh sur 1 102 Wh par jour. Leur classement s’explique par leur longue durée de fonctionnement.

### QB.3

> [!INDICATION]
> Prendre la ligne « T air moyen » sur les six mois utiles. Comparer le résultat aux paramètres climatiques et à la consigne de confort du DTS4.

#### Solution

On fait la moyenne des températures mensuelles de l’air de novembre à avril.

$$\overline{\theta}_{\mathrm{air}} = \frac{\theta_{\mathrm{nov}}+\theta_{\text{déc}}+\theta_{\mathrm{jan}}+\theta_{\text{fév}}+\theta_{\mathrm{mars}}+\theta_{\mathrm{avr}}}{6}$$

$$\boxed{\frac{6{,}6+4{,}0+2{,}6+4{,}1+6{,}7+9{,}5}{6}\,^\circ\mathrm{C} \simeq 5{,}58\,^\circ\mathrm{C}}$$

Cette valeur correspond à la température extérieure paramétrée dans le DTS4. La consigne normale de 19 °C correspond à la température de confort recommandée et la période simulée va bien du 1er novembre au 30 avril. **Le scénario est cohérent avec les données retenues.**

### QB.4

> [!INDICATION]
> Dans le DTS4, associer les intitulés du logiciel aux grandeurs demandées sur le DRS3. Écrire le bilan entrée, sortie utile et pertes de combustion.

#### Solution

L’« énergie consommée » du DTS4 est l’énergie finale de combustion. L’« énergie fournie » est la chaleur utile. La perte de combustion s’obtient par différence.

$$W_{\mathrm{perte,comb}} = W_{\mathrm{comb}} - W_{\mathrm{therm,utile}}$$

$$(4\,704-4\,147)\,\mathrm{kWh/an} = 557\,\mathrm{kWh/an}$$

| Grandeur du DRS3 | Énergie (kWh/an) |
| --- | ---: |
| Énergie finale par la combustion des granulés | **4 704** |
| Énergie thermique utile pour chauffer la maison | **4 147** |
| Énergie de combustion perdue | **557** |

L’énergie requise est de 4 147 kWh dans la simulation et correspond ici à l’énergie fournie. L’égalité signale que les besoins de chaleur du scénario sont couverts. La ligne à reporter comme chaleur utile est « énergie fournie ».

### QB.5

> [!INDICATION]
> Séparer les flèches entrantes, qui sont des apports, des flèches sortantes, qui répartissent les usages et les pertes. Reporter les résultats en kWh par an.

#### Solution

Sur le DRS4, renseigner les quatre flèches suivantes.

| Sens | Flèche | Énergie (kWh/an) |
| --- | --- | ---: |
| Entrée | Énergie finale de combustion | **4 704** |
| Entrée | Énergie électrique | **200,564** (environ 200) |
| Sortie | Énergie thermique utile | **4 147** |
| Sortie | Énergie de combustion perdue | **557** |

Les deux branches déjà chiffrées, 108 kWh/an de pertes électriques et mécaniques et 92 kWh/an d’énergie électrique utile, totalisent 200 kWh/an à la précision du diagramme.

### QB.6

> [!INDICATION]
> Identifier la chaleur utile parmi les sorties et recenser les deux apports d’énergie de la chaudière.

> [!INDICATION]
> Employer la même unité et la même période pour les deux termes du dénominateur.

#### Solution

L’énergie totale reçue par la chaudière est la somme de l’énergie finale de combustion et de l’énergie électrique annuelle.

$$\eta_{\text{énergétique}} = \frac{W_{\mathrm{therm,utile}}}{W_{\mathrm{comb}}+W_{\text{année}}}$$

$$\boxed{\frac{4\,147}{4\,704+200{,}564} \simeq 84{,}6\,\%}$$

> [!METHODE]
> Le périmètre englobe la chaudière et ses auxiliaires. L’électricité utilisée par les fonctions internes compte dans l’énergie consommée. Le numérateur mesure précisément la chaleur utile fournie à la maison.

### QB.7

> [!INDICATION]
> Comparer les deux efficacités à chaleur fournie identique. Traduire le sens de l’écart en énergie totale consommée.

#### Solution

**Le remplacement est intéressant du point de vue de l’efficacité énergétique.** Dans le scénario étudié, la chaudière à granulés atteint environ 84,6 %, contre 70 % pour la chaudière au fioul selon cette partie. À chaleur utile égale, la chaudière à granulés consomme donc moins d’énergie totale.

Pour fournir 100 kWh de chaleur utile, les efficacités données correspondent à environ 118 kWh consommés avec la chaudière à granulés et à 143 kWh avec celle au fioul. Cette comparaison porte sur le scénario et les rendements de la partie B.

## Partie C — Comment choisir le modulateur DC/DC du chargeur de l’alimentation de secours ? (choix 1)

On suit les conversions du réseau alternatif jusqu’à la batterie. **Rappel de cours.** Pour une sinusoïde, la valeur efficace vaut l’amplitude divisée par $\sqrt{2}$. Le courant de charge détermine la charge transférée par unité de temps. Le modulateur doit respecter en même temps les limites de tension, de courant et de puissance.

### QC.1

> [!INDICATION]
> Mettre le commutateur dans la position adaptée à la recharge et suivre le flux depuis la source d’énergie jusqu’à l’organe qui la stocke.

#### Solution

Sur le DRS5, en position « EDF », repasser en bleu le trajet **réseau 230 V AC → chargeur → commutateur → batterie**. Après le chargeur, suivre les deux traits **13,8 V DC** jusqu’à l’entrée de recharge de la batterie.

Dans le DRS5, la liaison « Niveau de charge » fournit une information au chargeur. Le trajet de puissance passe par les ports repérés avec des tensions.

### QC.2

> [!INDICATION]
> Sur le graphe de $V_{P2}$, lire la crête positive par rapport à zéro. Utiliser la relation donnée pour la valeur efficace.

#### Solution

Le maximum de la sinusoïde $V_{P2}$ sur le DTS6 est d’environ **17 V**. Sa valeur efficace est donnée par

$$V_{P2,\mathrm{eff}} = \frac{V_{P2,\mathrm{max}}}{\sqrt{2}}$$

$$\boxed{\frac{17}{\sqrt{2}}\,\mathrm{V} \simeq 12\,\mathrm{V}}$$

La tension lue est alternative et les crêtes positives et négatives ont sensiblement la même amplitude. L’écart entre les deux crêtes ferait environ 34 V. La relation du sujet utilise une seule amplitude.

### QC.3

> [!INDICATION]
> Après le début du transitoire, relever le niveau du plateau du DTS7 et le comparer aux deux valeurs obtenues en QC.2.

#### Solution

La courbe du DTS7 se stabilise vers **$V_{P3}\simeq 17\ \mathrm{V}$ en continu**. Cette tension est voisine de **$V_{P2,\mathrm{max}}$**. Le condensateur de filtrage se charge près de la tension de crête puis maintient la tension entre les crêtes.

### QC.4

> [!INDICATION]
> Avancer d’un bloc de conversion à l’autre. Identifier d’abord où la tension est alternative et où elle devient continue, puis reporter les valeurs.

#### Solution

Sur le DRS6, de gauche à droite, compléter ainsi.

| Liaison | Caractéristique |
| --- | --- |
| Réseau → modulateur AC/AC | **230 V AC** |
| Modulateur AC/AC → modulateur AC/DC | **12 V AC** |
| Modulateur AC/DC → modulateur DC/DC | **17 V DC** |

> [!METHODE]
> Pour les deux liaisons AC, reporter les valeurs efficaces. Pour la liaison DC qui suit le redresseur filtré, reporter le niveau du plateau.

### QC.5

> [!INDICATION]
> Avec la capacité en ampères-heures, exprimer la durée de recharge en heures et isoler le courant dans la relation de charge.

#### Solution

Le DTS9 donne **une capacité de 110 Ah** et **une tension nominale de 12 V**. Avec l’hypothèse d’un courant de recharge constant pendant 10 h,

$$I_{\mathrm{bat}} = \frac{Q_{\mathrm{bat}}}{t_{\mathrm{recharge}}}$$

$$\boxed{\frac{110}{10}\,\mathrm{A} = 11\,\mathrm{A}}$$

Le calcul donne un courant moyen de la recharge idéalisée. L’ampère-heure mesure la charge électrique disponible. Pour passer à une énergie, il faut en plus une tension.

### QC.6

> [!INDICATION]
> Contrôler les plages d’entrée et de sortie, puis comparer le courant calculé et la puissance demandée aux valeurs indiquées dans le DTS8. Distinguer le courant maximal du courant admissible en régime permanent lorsque les deux sont précisés.

#### Solution

Le modulateur reçoit environ 17 V DC et doit fournir les 13,8 V DC du DRS6 sous 11 A.

$$P_{\mathrm{sortie}} = U_{\mathrm{sortie}} I_{\mathrm{bat}}$$

$$13{,}8 \times 11\,\mathrm{W} = 151{,}8\,\mathrm{W}$$

**Le modulateur n° 1 (Yosoo 200 W) convient selon le DTS8.** Il accepte 17 V en entrée, permet de régler la sortie à 13,8 V et admet jusqu’à 15 A et 200 W. Le modulateur n° 2 admet les tensions demandées, mais ne fournit que 1,5 A en régime permanent et 3 A au maximum. Ces deux valeurs sont inférieures aux 11 A nécessaires.

La tension de 12 V est la valeur nominale de la batterie. Le schéma donne 13,8 V au départ du convertisseur pour la recharge. Utiliser cette dernière valeur dans le calcul de la puissance nécessaire au modulateur.

## Partie D — Comment assurer une autonomie d’utilisation de la chaudière sur deux jours en cas de coupure de courant ? (choix 2)

Le dimensionnement de l’autonomie se fait sur la chaîne batterie, onduleur, chaudière. **Rappel de cours.** Le rendement d’un convertisseur est le rapport de l’énergie de sortie à celle d’entrée. Une capacité exprimée en ampères-heures correspond à une charge électrique. Son produit par la tension nominale donne une estimation de l’énergie stockée en wattheures.

### QD.1

> [!INDICATION]
> Placer le commutateur en situation de soutien du chauffage. Partir de l’énergie stockée et repérer le dernier convertisseur avant la chaudière.

#### Solution

Sur le DRS5, en position « secours », repasser en bleu le trajet **batterie → commutateur → modulateur DC/AC (onduleur) → chaudière**. Suivre les deux liaisons 12 V DC jusqu’à l’onduleur, puis la liaison 230 V AC en sortie.

### QD.2

> [!INDICATION]
> Repérer dans la partie D la consommation quotidienne quand les granulés sont transférés manuellement. L’appliquer à deux journées.

#### Solution

Dans ce scénario, l’approvisionnement manuel en granulés ramène la consommation électrique à 1 000 Wh pour 24 h.

$$W_{2\,\mathrm{jours}} = 2\,W_{24\,\mathrm{h}}$$

$$\boxed{W_{2\,\mathrm{jours}} = 2\,000\,\mathrm{Wh}}$$

### QD.3

> [!INDICATION]
> Situer sur le schéma la grandeur cherchée et la grandeur déjà calculée. Écrire le rendement comme un rapport sortie sur entrée.

#### Solution

L’onduleur restitue à la chaudière 95 % de l’énergie reçue de la batterie.

$$W_{\mathrm{conso}} = \frac{W_{2\,\mathrm{jours}}}{\eta_{\mathrm{onduleur}}}$$

$$\boxed{\frac{2\,000}{0{,}95}\,\mathrm{Wh} \simeq 2\,105\,\mathrm{Wh}}$$

> [!METHODE]
> Les pertes de l’onduleur exigent que la batterie fournisse davantage que l’énergie reçue par la chaudière. Ce contrôle d’ordre de grandeur confirme qu’il faut diviser par un rendement inférieur à un pour remonter à l’entrée.

### QD.4

> [!INDICATION]
> Relever les deux caractéristiques du DTS9. Utiliser la relation qui combine une tension et une capacité électrique.

#### Solution

La tension nominale de la batterie est de **12 V** et la capacité est de **110 Ah** (DTS9). L’énergie nominale stockée vaut

$$W_{\mathrm{bat}} = U_{\mathrm{bat}} Q_{\mathrm{bat}}$$

$$\boxed{12 \times 110\,\mathrm{Wh} = 1\,320\,\mathrm{Wh}}$$

Le produit volt par ampère donne le watt. Le produit volt par ampère-heure donne donc le wattheure. L’énergie ainsi calculée est nominale et la profondeur de décharge fixera ensuite la part disponible.

### QD.5

> [!INDICATION]
> Comparer sur le même côté de l’onduleur l’énergie disponible et l’énergie nécessaire. Utiliser la réserve qui respecte la profondeur de décharge.

#### Solution

La batterie ne peut délivrer que 1 100 Wh en respectant la limite de profondeur de décharge. Il en faut environ 2 105 Wh côté batterie. **La batterie initiale est insuffisante pour deux jours.** Elle ne livre que $0{,}95 \times 1\,100\ \mathrm{Wh}$ à la chaudière, soit 1 045 Wh et environ 25,1 h d’autonomie.

Les 1 100 Wh et les 2 105 Wh sont des énergies côté batterie. Le bilan peut aussi être effectué côté chaudière, à condition de comparer les 1 045 Wh après conversion aux 2 000 Wh du besoin.

### QD.6

> [!INDICATION]
> Appliquer le rendement à l’énergie disponible avec l’option, puis diviser par l’énergie requise sur une journée.

> [!INDICATION]
> Exprimer le résultat dans la même unité que le seuil de deux jours et calculer la marge.

#### Solution

L’énergie disponible pour la chaudière avec la batterie en option est

$$W_{\mathrm{utile,option}} = \eta_{\mathrm{onduleur}} W_{\mathrm{disp,option}}$$

$$0{,}95 \times 2\,208\,\mathrm{Wh} = 2\,097{,}6\,\mathrm{Wh}$$

Avec une consommation de 1 000 Wh par jour,

$$T = \frac{W_{\mathrm{utile,option}}}{W_{24\,\mathrm{h}}}\times 24\,\mathrm{h}$$

$$\boxed{T \simeq 50{,}34\,\mathrm{h}}$$

**La batterie en option à 320 € satisfait l’exigence de 48 h**, avec une marge d’environ 2 h 20.

Le quotient entre 2 097,6 Wh et 1 000 Wh par jour donne 2,0976 jours. Le passage en heures fait apparaître une marge d’environ 2,34 h. L’option satisfait donc le cahier des charges avec la consommation du scénario où les granulés sont transférés manuellement.

## Bilan

- En Q1.3 et Q2.2 à Q2.4, vérifier à quel ensemble se rapporte chaque pourcentage. Pour calculer une nouvelle part, actualiser le numérateur et le total.
- En Q3.2 à Q3.4, partir de la chaleur effectivement fournie. Passer de l’énergie au combustible avec le PCI et le rendement, puis de la masse au volume avec la masse volumique.
- En Q4.3 à Q4.9, écrire d’abord les durées et unités compatibles avec la grandeur cherchée. En Q4.11, prévoir l’effet de l’action sur la grandeur mesurée avant de remplir les tests.
- En QA.2, QB.6 et QD.3, délimiter l’organe étudié avant de former un rapport. En QC.6 et QD.6, vérifier les valeurs calculées contre chaque limite du cahier des charges.
