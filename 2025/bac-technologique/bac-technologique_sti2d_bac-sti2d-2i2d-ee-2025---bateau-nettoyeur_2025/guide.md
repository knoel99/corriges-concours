# Bac technologique STI2D — bac STI2D 2I2D EE 2025 - Bateau nettoyeur 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/5f886f5abdbf7d636a467c22554d57502b2bfee4#diff-f5a8348c41a5e265cd85f821080f96098bf44a8593f3bc1b5722ceee68cd646a) |

## Présentation du sujet

Cette épreuve de 2I2D (Énergies et environnement) dure quatre heures. Elle prend pour support le Manta, un bateau conçu pour collecter, trier et valoriser les déchets plastiques en mer. Le sujet donne **2 h 30** pour la partie commune (12 points) et **1 h 30** pour la partie spécifique (8 points). Les parties sont indépendantes et sont à rédiger sur des copies séparées. Les documents réponses complétés sont à rendre.

- **Partie commune, Q1.1 à Q4.2.** Les questions relient l’impact de la collecte, les capacités du bateau, la production d’énergie en transit et le choix de la coque. Les calculs de surface, d’énergie et les tableaux de choix sont des points d’entrée directs.
- **Partie spécifique, QA.1 à QD.1.** On compare deux procédés de valorisation, puis on étudie une chaîne de propulsion et une régulation thermique. Les principales difficultés sont les lectures sur des graphes à plusieurs axes, le sens des transferts de puissance et le repérage des blocs.

Cherchez d’abord chaque question à partir du document indiqué. En cas de blocage, ouvrez une indication, puis tentez de reprendre le calcul ou le tracé. Pour les documents graphiques, repérez les axes et leurs unités avant de placer les points demandés.

## Partie commune — Le bateau nettoyeur des mers

## Partie 1 — Comment agir durablement sur la dépollution des océans ?

Le DT1 fournit des données sur les trois piliers du développement durable. Le DT2 se lit depuis l’exigence principale et permet de repérer les fonctions du bateau qui y contribuent.

### Q1.1

> [!INDICATION]
> Repérer à qui se rapporte chaque constat du DT1. Choisir deux éléments distincts pour chacun des trois piliers.

#### Solution

| Pilier | Deux arguments tirés du DT1 |
|---|---|
| Environnemental | Réduire la mortalité animale liée aux plastiques, estimée à 1,5 million d’animaux par an. Limiter l’ingestion de plastique, qui touche, selon le dossier, 30 % des poissons et 90 % des oiseaux marins au cours de leur vie. |
| Social | Limiter l’exposition humaine aux microparticules ingérées ou inhalées. Aider les populations qui disposent de peu de moyens pour gérer la pollution, laquelle met notamment en péril l’accès à l’eau potable. |
| Économique | Limiter les pertes pour la pêche et le tourisme, estimées à 13 milliards d’euros dans le dossier. Réduire le risque financier lié aux futurs coûts de gestion, estimé à 670 milliards de dollars US par an à l’horizon 2040. |

> [!METHODE]
> Un argument relie une conséquence mesurable de la pollution à l’intérêt d’une intervention. Ainsi, les chiffres sur la pêche et le tourisme illustrent un enjeu économique pour les activités côtières.

### Q1.2

> [!INDICATION]
> Mettre les deux masses en jeu sur la même durée. Commencer par déterminer combien de minutes contient une année ordinaire.

> [!INDICATION]
> Pour former le pourcentage, placer la masse potentiellement collectée au numérateur et la comparer au total des rejets.

#### Solution

Pour un débit de rejets $q$ exprimé en tonnes par minute, on multiplie par le nombre de minutes d’une année de 365 jours.

$$
M_{\mathrm{rejets}} = q \times 60 \times 24 \times 365
$$

$$
\boxed{M_{\mathrm{rejets}} = 8\,935\,200\ \mathrm{t}}
$$

Pour un objectif annuel $M_{\mathrm{Manta}}$ de 500 tonnes, le pourcentage récupérable est calculé par rapport aux rejets de la même année.

$$
p = \frac{M_{\mathrm{Manta}}}{M_{\mathrm{rejets}}}
$$

$$
\boxed{p \approx 0{,}0056\ \%}
$$

> [!PIEGE]
> La fraction de rejets récupérable vaut environ $5{,}6\times 10^{-5}$. En pourcentage, elle se lit $0{,}0056\ \%$.

### Q1.3

> [!INDICATION]
> Partir de la boîte principale du DT2, puis suivre les branches directement rattachées à cette boîte en gardant le périmètre de la question.

#### Solution

Le DT2 donne trois autres exigences principales.

- **Naviguer en haute mer** en consommant le moins d’énergie possible et rejoindre rapidement les zones d’intervention.
- **Limiter l’empreinte carbone** du bateau, en utilisant au maximum la force du vent pour la propulsion et en produisant de l’électricité à bord.
- **Sensibiliser les populations** à l’état des océans, notamment en recevant du public à quai pour des conférences et des activités pédagogiques.

La mise en situation précise aussi que le Manta doit **accueillir des scientifiques** pour localiser les nappes de déchets, les quantifier et les caractériser. Le DT3 prévoit à cet effet un laboratoire pour 8 à 10 chercheurs.

Les branches du DT2 associent des moyens et des critères aux exigences retenues. La navigation hauturière est précisée par une vitesse de transit de 12 nœuds et un objectif de rapidité d’intervention. La sensibilisation s’appuie sur l’accueil du public à quai.

### Q1.4

> [!INDICATION]
> Croiser l’ordre de grandeur du pourcentage de Q1.2 avec les missions décrites dans la mise en situation. Examiner les effets à l’échelle des zones d’intervention puis à l’échelle mondiale.

#### Solution

**Le Manta agit localement sur les côtes les plus polluées.** Son objectif de collecte représente environ $0{,}0056\ \%$ des rejets annuels mondiaux. À la collecte s’ajoutent la démonstration de solutions de traitement, la sensibilisation et l’étude scientifique des nappes de déchets. À l’échelle mondiale, ces actions complètent la réduction des rejets à la source.

## Partie 2 — En quoi les 4 modes de collecte permettent une récupération suffisante des déchets ?

La surface balayée pendant une heure est celle d’une bande dont la largeur est l’envergure des filets et la longueur est la distance parcourue en une heure. On calcule d’abord la récolte de ce système, puis on compare la récolte totale à la capacité de traitement.

### Q2.1

> [!INDICATION]
> Dans le DT4, relever chaque moyen de collecte et l’associer à son emplacement ou à son type d’intervention.

#### Solution

Les quatre moyens de collecte sont les **tapis roulants inclinés** entre les coques, les **deux bateaux Mobula** pour les zones étroites ou peu profondes, le **système de collecte de surface à filets traînés** à l’arrière et la **grue** pour extraire les gros débris.

### Q2.2

> [!INDICATION]
> Repérer l’envergure utile du dispositif de surface. Mettre cette largeur et la distance parcourue par heure dans des unités compatibles avec le résultat demandé.

#### Solution

On multiplie la valeur en nœuds par le facteur de conversion donné.

$$
V_C = 2{,}5 \times 1{,}857\ \mathrm{km\,h^{-1}}
$$

$$
\boxed{V_C \approx 4{,}64\ \mathrm{km\,h^{-1}}}
$$

L’envergure de collecte est de 58 m, soit $0{,}058\ \mathrm{km}$.

$$
S_R = L_m V_C
$$

$$
S_R = 0{,}058 \times 4{,}6425\ \mathrm{km^2\,h^{-1}}
$$

$$
\boxed{S_R \approx 0{,}269\ \mathrm{km^2\,h^{-1}}}
$$

> [!METHODE]
> On retrouve l’unité attendue en multipliant $\mathrm{km}$ par $\mathrm{km\,h^{-1}}$. Il s’agit d’un taux de surface balayée par heure. Garder la valeur de la vitesse avant arrondi pour la question suivante.

### Q2.3

> [!INDICATION]
> La densité donnée indique une masse de déchets par unité de surface. Multiplier cette densité par la surface balayée pendant une heure.

> [!INDICATION]
> Prendre dans le DT4 la durée quotidienne du système étudié. Convertir en tonnes après le calcul de la masse journalière.

#### Solution

Le produit de la densité surfacique $\sigma_d$ et de la surface ratissée par heure donne le débit massique $q_m$.

$$
q_m = \sigma_d S_R
$$

$$
q_m = 250 \times 0{,}269265\ \mathrm{kg\,h^{-1}}
$$

$$
M_h = q_m \times 1\ \mathrm{h}
$$

$$
\boxed{M_h \approx 67{,}3\ \mathrm{kg}}
$$

Le DT4 indique 20 h de collecte de surface par jour. En notant $t_c$ cette durée, le produit $q_m t_c$ donne la masse quotidienne en kilogrammes.

$$
M_j = q_m t_c
$$

$$
M_j = \frac{67{,}31625 \times 20}{1\,000}\ \mathrm{t}
$$

$$
\boxed{M_j \approx 1{,}35\ \mathrm{t}}
$$

> [!METHODE]
> La densité en $\mathrm{kg\,km^{-2}}$ transforme une surface en une masse. Avec une surface par heure, le produit donne donc une masse par heure. Les 20 h du DT4 concernent la collecte et les 22 h de la question suivante concernent le traitement.

### Q2.4

> [!INDICATION]
> Partir de la durée de fonctionnement de l’unité, puis aller vers l’ordonnée de la droite sur le DR1. Comparer cette masse à la récolte journalière totale.

#### Solution

Sur le DR1, tracer la verticale d’abscisse **22 h** jusqu’à la droite, puis l’horizontale de l’intersection vers l’axe des masses. Laisser visibles ces deux traits de construction. La capacité lue est d’environ **1,76 t par jour**, soit environ 1,75 t à la précision des graduations. Cette capacité dépasse les **1,7 t récoltées** en une journée par les quatre modes. **Le Manta peut traiter la masse journalière prévue.**

> [!METHODE]
> Les traits de construction matérialisent le couple lu sur la courbe. La marge de traitement est d’environ 0,06 t par journée d’opération. Le graphique permet ainsi de comparer les deux capacités à la précision utile.

### Q2.5

> [!INDICATION]
> Utiliser la masse journalière connue pour l’ensemble des dispositifs et le nombre de jours effectivement consacrés à la collecte. Relier le résultat à la conclusion de Q2.4.

#### Solution

On applique la masse journalière des quatre modes de collecte aux 300 jours annuels d’opération du DT4.

$$
M_{\mathrm{tot}} = M_{\mathrm{tdr}}\,n_{\mathrm{jours}}
$$

$$
M_{\mathrm{tot}} = 1{,}7 \times 300\ \mathrm{t}
$$

$$
\boxed{M_{\mathrm{tot}} = 510\ \mathrm{t}}
$$

Avec une capacité de traitement journalière supérieure à la récolte, l’objectif annuel de **500 t** est atteignable dans les conditions de l’étude.

On peut aussi estimer la capacité annuelle de traitement en multipliant la capacité quotidienne par le même nombre de jours. Elle est de l’ordre de 528 t dans le scénario du sujet, ce qui laisse une marge par rapport à la récolte estimée.

## Partie 3 — Comment quantifier et qualifier la rentabilité des équipements de production d’énergie renouvelable sur le Manta ?

Pour une puissance moyenne $P$ sur une durée $t$, l’énergie produite ou consommée est $E=P t$. Des kilowatts multipliés par des heures donnent des kilowattheures. Dans le DR2, la durée pertinente dépend de la source d’énergie. Le bilan de production permet ensuite d’estimer des économies de combustible et le temps de retour de l’investissement.

### Q3.1

> [!INDICATION]
> Repérer la durée pendant laquelle la puissance photovoltaïque moyenne de l’énoncé est définie. La multiplier par cette puissance.

#### Solution

La puissance photovoltaïque moyenne $P_{\mathrm{PV}}$ est de 110 kW sur les 6 h d’ensoleillement de la journée type.

$$
E_{\mathrm{PV,j}} = P_{\mathrm{PV}}\,t_{\mathrm{soleil}}
$$

$$
E_{\mathrm{PV,j}} = 110 \times 6\ \mathrm{kWh}
$$

$$
\boxed{E_{\mathrm{PV,j}} = 660\ \mathrm{kWh}}
$$

> [!METHODE]
> La puissance moyenne est associée à un intervalle donné. Le bon intervalle est celui pendant lequel la production solaire est décrite, ici les 6 h d’ensoleillement.

### Q3.2

> [!INDICATION]
> Prendre l’énergie d’une journée type comme unité de calcul et compter les journées de transit.

#### Solution

Sur $n_j$ journées identiques, l’énergie photovoltaïque est obtenue en multipliant l’énergie journalière par 21.

$$
E_{\mathrm{PV,transit}} = n_j E_{\mathrm{PV,j}}
$$

$$
E_{\mathrm{PV,transit}} = 21 \times 660\ \mathrm{kWh}
$$

**Énergie à reporter au DR2 pour les panneaux photovoltaïques**

$$
\boxed{E_{\mathrm{PV,transit}} = 13\,860\ \mathrm{kWh}}
$$

### Q3.3

> [!INDICATION]
> Chercher dans la rangée supérieure du DT3 les blocs correspondant aux deux lignes vides du DR2. Relever la valeur et l’unité de chaque puissance maximale, puis le taux associé.

#### Solution

Les valeurs du diagramme DT3 à reporter au DR2 sont les suivantes.

| Équipement embarqué | Puissance maximale disponible | Taux de disponibilité |
|---|---:|---:|
| Éoliennes à axe vertical | 12 kW au total | 25 % |
| Hydro-générateur | 160 kW | 83 % |

> [!PIEGE]
> Le DT3 donne 12 kW au total pour les éoliennes. Un total de groupe se reporte directement dans le DR2.

### Q3.4

> [!INDICATION]
> Écrire le taux de disponibilité comme un quotient de puissances, puis isoler la puissance disponible. Convertir le pourcentage avant de multiplier.

#### Solution

Le taux de disponibilité $d$ est utilisé sous forme décimale.

$$
P_{\mathrm{disp}} = d\,P_{\max}
$$

| Équipement | Application | Puissance réellement disponible à reporter |
|---|---:|---:|
| Éoliennes | $0{,}25 \times 12\ \mathrm{kW}$ | **3 kW** |
| Hydro-générateur | $0{,}83 \times 160\ \mathrm{kW}$ | **132,8 kW** |

Le DR2 donne **0 kW** pour l’unité de valorisation en transit. La contribution photovoltaïque est renseignée dans la colonne énergie à partir de Q3.2.

Le calcul peut se lire comme une estimation sur la durée du transit. Les 25 % signifient que les éoliennes apportent en moyenne un quart de leur puissance maximale sur la durée de navigation retenue pour le bilan.

### Q3.5

> [!INDICATION]
> Calculer la durée totale de navigation. S’appuyer sur elle pour les lignes à compléter et sur Q3.2 pour la ligne photovoltaïque.

> [!INDICATION]
> Une fois les énergies dans la même unité, faire la somme des valeurs de la dernière colonne.

#### Solution

La durée de navigation est $t_{\mathrm{nav}}$.

$$
t_{\mathrm{nav}} = 21 \times 20\ \mathrm{h}
$$

Pour les éoliennes et l’hydro-générateur, l’énergie produite est le produit de la puissance disponible et de ces 420 h.

$$
E = P_{\mathrm{disp}}\,t_{\mathrm{nav}}
$$

| Équipement | Calcul sur le transit | Énergie à reporter |
|---|---:|---:|
| Panneaux photovoltaïques | $21 \times 660\ \mathrm{kWh}$ | **13 860 kWh** |
| Éoliennes | $3 \times 420\ \mathrm{kWh}$ | **1 260 kWh** |
| Hydro-générateur | $132{,}8 \times 420\ \mathrm{kWh}$ | **55 776 kWh** |
| Unité de valorisation des déchets | $0 \times 420\ \mathrm{kWh}$ | **0 kWh** |

$$
E_{\mathrm{totale}} = E_{\mathrm{PV}} + E_{\text{éoliennes}} + E_{\mathrm{hydro}} + E_{\text{valorisation}}
$$

$$
\boxed{E_{\mathrm{totale}} = 70\,896\ \mathrm{kWh}}
$$

> [!METHODE]
> Le photovoltaïque a sa propre durée de calcul, soit 6 h d’ensoleillement pour chacune des 21 journées. Les 420 h se rapportent à la navigation. Pour comparer au besoin de la suite, on peut convertir le total en $70{,}896\ \mathrm{MWh}$.

### Q3.6

> [!INDICATION]
> La consommation spécifique est une masse de combustible par kilowattheure produit. Convertir le besoin énergétique dans cette unité de calcul.

> [!INDICATION]
> Vérifier le passage des grammes aux tonnes avant d’appliquer le prix d’une tonne.

#### Solution

Pour fournir $E_{\mathrm{gl}}$ de 110 000 kWh avec les générateurs diesel, on utilise la consommation spécifique $c$ de $215\ \mathrm{g\,kWh^{-1}}$. On convertit les grammes en tonnes avant de valoriser l’achat de fioul.

$$
m_{\mathrm{fioul}} = c\,E_{\mathrm{gl}}
$$

$$
m_{\mathrm{fioul}} = \frac{215 \times 110\,000}{10^6}\ \mathrm{t}
$$

Le coût au prix $C_{\mathrm{fioul}}$ de 1 000 € par tonne correspond à l’achat de 23,65 t.

$$
\mathrm{Cons}_{\mathrm{fioul}} = m_{\mathrm{fioul}}\,C_{\mathrm{fioul}}
$$

$$
\boxed{\mathrm{Cons}_{\mathrm{fioul}} = 23\,650\ \text{euros}}
$$

> [!METHODE]
> En convertissant dès le départ la consommation spécifique en $0{,}215\ \mathrm{kg\,kWh^{-1}}$, le premier produit donne 23 650 kg. La division par 1 000 donne alors 23,65 tonnes, auxquelles on applique le prix d’achat.

### Q3.7

> [!INDICATION]
> Identifier l’apport embarqué et le besoin total indiqués dans le paragraphe de cette question. Former leur rapport.

#### Solution

On prend les $72\ \mathrm{MWh}$ indiqués par l’énoncé pour cette question et la suite. Le stockage permet de décaler l’utilisation d’une partie de cette production.

$$
p_{\mathrm{emb}} = \frac{E_{\mathrm{emb}}}{E_{\mathrm{gl}}}
$$

$$
\boxed{p_{\mathrm{emb}} \approx 65{,}5\ \%}
$$

**Cette part est comprise dans l’intervalle de 40 à 75 %** annoncé dans la mise en situation.

> [!PIEGE]
> Le calcul de Q3.5 donne 70,896 MWh avec le détail du DR2. Les questions à partir de Q3.7 utilisent les 72 MWh fixés dans leur énoncé. Les batteries stockent une part de l’énergie produite, reprise ultérieurement dans le bilan des usages.

### Q3.8

> [!INDICATION]
> Reprendre la méthode de Q3.6 en prenant pour base la production que les générateurs diesel peuvent économiser.

#### Solution

Les 72 000 kWh apportés par les équipements embarqués correspondent à la production diesel évitée dans le bilan du sujet.

$$
m_{\text{évitée}} = c\,E_{\mathrm{emb}}
$$

$$
m_{\text{évitée}} = \frac{215 \times 72\,000}{10^6}\ \mathrm{t}
$$

L’économie par transit est calculée à partir des 15,48 t de fioul évitées.

$$
G_{\mathrm{transit}} = m_{\text{évitée}}\,C_{\mathrm{fioul}}
$$

$$
\boxed{G_{\mathrm{transit}} = 15\,480\ \text{euros}}
$$

### Q3.9

> [!INDICATION]
> Avec l’économie d’un transit et l’investissement initial, calculer d’abord une durée en nombre de transits.

> [!INDICATION]
> Pour obtenir une durée en années, expliciter la fréquence de réalisation des transits équivalents. Comparer ensuite aux seuils du sujet.

#### Solution

Le rapport entre l’investissement $I$ et l’économie par transit donne le nombre de transits équivalents nécessaires au remboursement.

$$
n_{\mathrm{retour}} = \frac{I}{G_{\mathrm{transit}}}
$$

$$
n_{\mathrm{retour}} \approx 44{,}6\ \text{transits}
$$

En supposant des transits équivalents de 21 jours répétés en continu, le temps de retour simple, exprimé en années, est le suivant.

$$
T_{\mathrm{retour}} = \frac{I}{G_{\mathrm{transit}}}\,\frac{21}{365}\ \mathrm{an}
$$

$$
\boxed{T_{\mathrm{retour}} \approx 2{,}56\ \mathrm{ans}}
$$

**Avec cette hypothèse, le projet est « discutable »**, car la durée est comprise entre 2 et 3 ans. Pour une cadence réelle de $n$ transits équivalents par an, le retour en années se calcule en divisant 44,6 par $n$.

En annualisant l’économie avec $365/21$ transits équivalents par an, on trouve environ 269 000 € économisés par an. Le rapport entre 690 000 € et ce montant annuel fournit la même estimation du temps de retour. Sur la base d’un nombre entier de transits, le cumul des gains franchit l’investissement au cours du 45ᵉ transit.

> [!METHODE]
> L’écart entre calendrier et durée d’utilisation compte. La durée de navigation de 20 h par jour sert au bilan énergétique. Le retour en années dépend des journées de calendrier et de la fréquence effective des transits. Les 300 jours annuels du DT4 décrivent l’activité de collecte.

## Partie 4 — Comment choisir les matériaux les plus adéquats pour la construction de la coque ?

Une grille de choix compare les matériaux sur les mêmes critères. Ici, chaque critère reçoit le même poids. C’est le caractère favorable ou défavorable à l’usage qui fixe le signe de chaque note.

### Q4.1

> [!INDICATION]
> S’aider de la ligne Bois pour comprendre le signe attendu. Se demander, pour chaque case, si la caractéristique facilite l’usage de la coque.

#### Solution

On donne $+1$ aux caractéristiques favorables à la coque, dont la faible masse et la facilité de recyclage. On additionne les cinq notes sans pondération.

| Matériau | Résistance aux chocs | Entretien | Capacité de charge | Recyclabilité | Masse | Total |
|---|---:|---:|---:|---:|---:|---:|
| Bois | −1 | −1 | −1 | +1 | +1 | **−1** |
| Fibre de verre | −1 | −1 | −1 | −1 | +1 | **−3** |
| Aluminium | −1 | −1 | −1 | +1 | +1 | **−1** |
| Acier | +1 | −1 | +1 | +1 | −1 | **+1** |

> [!METHODE]
> Le même mot peut conduire à deux notes différentes selon le critère. Une recyclabilité élevée est un avantage, tandis qu’un entretien élevé signifie ici que le matériau demande des interventions fréquentes ou coûteuses.

### Q4.2

> [!INDICATION]
> Comparer les sommes des cinq notes et justifier le choix par les critères sur lesquels le matériau retenu est favorable.

#### Solution

**L’acier est sélectionné.** Il obtient le meilleur total et répond favorablement aux critères de résistance aux chocs, de capacité de charge et de recyclabilité. Son emploi implique de tenir compte de sa masse et de prévoir un entretien contre la corrosion.

## Partie spécifique — Énergies et environnement

## Partie A — Comment valoriser énergétiquement les déchets plastiques ?

Le DRS1 compare deux procédés par une moyenne pondérée. Le DTS2 permet ensuite d’estimer les puissances de l’unité retenue en fonction de la quantité de déchets traitée par heure.

### QA.1

> [!INDICATION]
> Suivre dans le DTS1 les trois flèches qui partent des mentions « Exigence majeure ». Relier leurs cibles aux familles et sous-critères pondérés du DRS1.

#### Solution

Le DTS1 signale trois exigences majeures.

- **Respecter les normes et réglementations** européennes « terrestres » sur les émissions atmosphériques.
- **Être certifié pour la navigation** hauturière.
- **Produire le moins de résidus solides possible**.

Les familles **Risque** (35 points sur 100) et **Environnemental** (30 points) sont les plus pondérées. Le DTS1 fait de la sécurité à bord une priorité, ce qui justifie les 20 points de ce critère. Le recours à des équipements déjà certifiés (15) facilite l’obtention de la certification pour la navigation. La réduction des résidus solides justifie le poids de 15 accordé à leur absence. Les contraintes sur les émissions expliquent les 10 points accordés à l’absence de fumées, contre 5 pour l’adaptation aux déchets organiques. La technique (25) et l’économie (10) complètent la comparaison.

Les fumées traitées peuvent satisfaire la réglementation avec une note faible pour leur absence. Les exigences de conformité et la notation comparative ont donc chacune un rôle dans le choix.

### QA.2

> [!INDICATION]
> Pour le premier calcul, considérer uniquement les critères de la famille environnementale et leurs poids.

> [!INDICATION]
> Pour le niveau global, partir des quatre notes de famille, dont le niveau environnemental qui vient d’être calculé.

#### Solution

Le niveau environnemental de l’incinération propre est la moyenne pondérée de ses trois notes.

$$
N_3 = \frac{15 \times 9 + 10 \times 2 + 5 \times 5}{15+10+5}
$$

$$
\boxed{N_3 = 6}
$$

Le niveau global de l’incinération propre est obtenu par pondération des quatre familles. Avec le niveau de risque arrondi à 7,4 dans le DRS1, on obtient

$$
N_4 = \frac{10 \times 7 + 30 \times N_3 + 25 \times 7{,}2 + 35 \times 7{,}4}{100}
$$

$$
\boxed{N_4 \approx 6{,}9}
$$

**L’incinération propre est retenue** avec environ 6,9 contre 5,4 pour la pyrolyse.

> [!PIEGE]
> Pour le niveau d’une famille, diviser par la somme des poids de cette famille. Pour le niveau global, les quatre poids totalisent 100. L’égalité des deux notes environnementales laisse notamment le risque départager les procédés.

### QA.3

> [!INDICATION]
> Suivre le sens des flèches. Identifier les blocs où la forme d’énergie change et ceux qui servent à échanger de la chaleur.

> [!INDICATION]
> Pour les libellés des flux, repérer l’air réchauffé qui va vers la turbine, le fluide qui quitte l’échangeur air/eau et le lien entre la turbine et la sortie électrique.

#### Solution

| Emplacement sur le DRS2 | Terme à inscrire |
|---|---|
| Bloc entre la sortie mécanique de la turbine et la sortie triphasée 400 V | **Convertir** |
| Flèche entre la turbine et ce bloc de conversion | **Énergie mécanique** |
| Bloc de l’échangeur air/air | **Transmettre** |
| Flèche de l’échangeur air/air vers l’entrée de la turbine, à côté du retour d’air à 180 °C | **Air comprimé chaud (680 °C)** |
| Sortie d’eau de l’échangeur air/eau, à côté de l’entrée d’eau froide | **Eau réchauffée** |

> [!METHODE]
> Un échangeur air/air transfère la chaleur des fumées vers l’air comprimé en conservant les deux circuits. L’alternateur change la forme de l’énergie fournie par la turbine, de mécanique à électrique.

### QA.4

> [!INDICATION]
> Partir de la puissance électrique cherchée et relever le débit sur la courbe correspondante. Garder ensuite la même abscisse.

> [!INDICATION]
> Au point de la courbe thermique de même abscisse, choisir l’échelle de puissance propre à cette courbe.

#### Solution

Sur le DTS2, partir de **57 kW** sur l’axe vertical gauche jusqu’à la courbe électrique bleue. La projection sur l’axe des abscisses donne le débit minimal. L’interpolation de la portion montante situe le point vers $60{,}6\ \mathrm{kg\,h^{-1}}$.

$$
\boxed{Q_D \approx 61\ \mathrm{kg\,h^{-1}}}
$$

À cette abscisse, se placer sur la courbe thermique en pointillés et projeter sur l’axe vertical droit.

$$
\boxed{P_{\mathrm{thermique}} \approx 270\ \mathrm{kW}}
$$

Pour préciser la lecture, la rampe bleue du DTS2 passe approximativement par 0 kW à $25\ \mathrm{kg\,h^{-1}}$ et 80 kW à $75\ \mathrm{kg\,h^{-1}}$. Une interpolation affine entre ces deux points donne

$$
Q_D \approx \left(25 + (75-25)\frac{57}{80}\right)\,\mathrm{kg\,h^{-1}}
$$

> [!PIEGE]
> Sur un graphique à deux ordonnées, une même hauteur représente deux valeurs différentes. La couleur et le type de trait de la légende indiquent à quelle courbe et à quel axe se référer.

### QA.5

> [!INDICATION]
> Le rapport des débits traités est égal au rapport des quantités collectées par jour. Écrire la proportion avec les deux valeurs maximales données.

#### Solution

La proportionnalité s’établit avec $Q_{\max}$ de $120\ \mathrm{kg\,h^{-1}}$ pour $N_{\max}$ de $3\ \mathrm{t\,j^{-1}}$.

$$
N_D = N_{\max}\,\frac{Q_D}{Q_{\max}}
$$

Avec la lecture interpolée de QA.4, on obtient

$$
\boxed{N_D \approx 1{,}52\ \mathrm{t\,j^{-1}}}
$$

Avec une lecture graphique arrondie à $60\ \mathrm{kg\,h^{-1}}$, on obtient $3 \times 60/120 = 1{,}5\ \mathrm{t\,j^{-1}}$. À cette précision, le seuil coïncide avec la **borne basse de la plage de collecte** de 1,5 à $3\ \mathrm{t\,j^{-1}}$. L’interpolation donne environ 56 kW à cette borne. Les 57 kW sont donc accessibles dès que la collecte dépasse légèrement le minimum prévu.

> [!METHODE]
> Les valeurs de $Q$ sont des débits du traitement en kilogrammes par heure. Les valeurs utilisées pour $N$ sont des quantités collectées par jour. Le sujet fournit l’équivalence entre les maxima de ces deux grandeurs. C’est cette équivalence qui fixe le coefficient de proportionnalité.

### QA.6

> [!INDICATION]
> Associer le classement des procédés à la capacité de répondre au besoin électrique et à la puissance thermique valorisable. Tenir compte de la plage journalière de collecte.

#### Solution

**L’incinération propre est le choix le mieux classé** par la grille, notamment sur les critères de risque et de technique. La courbe montre que l’installation peut fournir les 57 kW électriques visés avec un niveau de collecte proche de $1{,}5\ \mathrm{t\,j^{-1}}$, tout en fournissant environ 270 kW de chaleur récupérable à ce point. Ce choix permet de valoriser les déchets à la fois pour les usages électriques et pour le réseau de chaleur.

L’avantage de l’incinération propre vient de sa meilleure note globale malgré des fumées à traiter. La récupération de chaleur fournit un deuxième usage à l’énergie des déchets.

## Partie B — Comment assurer l’efficacité énergétique de la propulsion du bateau afin de réduire l’énergie nécessaire à son déplacement ?

À vitesse stabilisée, la propulsion compense la résistance à l’avancement. La puissance mécanique est le produit d’un effort par une vitesse. Pour remonter une chaîne de puissance, on divise la puissance utile par les rendements des maillons traversés.

### QB.1

> [!INDICATION]
> Sur le DRS3, lire la résistance correspondant à la vitesse imposée. Pour calculer une puissance en watts, écrire la vitesse en mètres par seconde et l’effort en newtons.

> [!INDICATION]
> Vérifier à quel endroit le DRS4 définit chacune des puissances et combien d’hélices se partagent la puissance utile.

#### Solution

Sur le DRS3, tracer la verticale à **8 nœuds**, marquer son intersection avec la courbe puis projeter vers l’axe des efforts. Le point de fonctionnement se situe vers **55 kN**. À vitesse constante, l’effort de propulsion $F_p$ compense cette résistance.

$$
V_{\mathrm{bateau}} = \frac{14{,}8}{3{,}6}\ \mathrm{m\,s^{-1}}
$$

La puissance utile est répartie entre les deux hélices.

$$
P_{\text{hélice}} = \frac{V_{\mathrm{bateau}}F_p}{2}
$$

$$
P_{\text{hélice}} \approx \frac{4{,}11 \times 55\,000}{2}\ \mathrm{W}
$$

La valeur obtenue justifie les **113 kW par hélice** donnés par le DRS4. On remonte ensuite la chaîne de puissance en divisant par les rendements.

$$
P_{\mathrm{moteur}} = \frac{P_{\text{hélice}}}{\eta_2\,\eta_{\text{hélice}}}
$$

$$
\boxed{P_{\mathrm{moteur}} \approx 165{,}6\ \mathrm{kW}}
$$

$$
P_{\mathrm{onduleur}} = \frac{P_{\mathrm{moteur}}}{\eta_{\mathrm{moteur}}}
$$

$$
\boxed{P_{\mathrm{onduleur}} \approx 172{,}5\ \mathrm{kW}}
$$

Ces puissances sont celles d’un seul ensemble moteur-hélice. Le point $P_{\mathrm{onduleur}}$ est à la sortie de l’onduleur, à l’entrée électrique du moteur.

> [!METHODE]
> Remonter la chaîne de droite à gauche. À la sortie d’une hélice, multiplier sa part de l’effort par la vitesse. En amont de la transmission, la puissance de l’arbre moteur doit compenser les pertes de la transmission et de l’hélice. En amont du moteur, la puissance électrique fournie par l’onduleur doit aussi compenser les pertes du moteur.

### QB.2

> [!INDICATION]
> Comparer la nature et le niveau des tensions des panneaux et du bus. Pour le symbole entouré, lire la nature de la tension de part et d’autre du convertisseur.

#### Solution

Les panneaux photovoltaïques délivrent une tension continue de 150 V sur le DRS5. Le **convertisseur DC/DC élévateur** adapte cette tension au niveau du **bus continu de 640 V**. Le constituant entouré en pointillés est l’**onduleur**, qui transforme la tension continue du bus en une alimentation alternative triphasée pour les moteurs.

Pour lire le synoptique, suivre le trajet panneaux → convertisseur → bus continu → onduleur → moteurs. Sur le symbole des convertisseurs, le trait de tension continue et le signe de tension alternative précisent la nature de chaque entrée et sortie.

### QB.3

> [!INDICATION]
> Rechercher les appareils capables d’interrompre les surintensités. Identifier le symbole du fusible et les protections sensibles à des courants trop élevés.

#### Solution

De gauche à droite, entourer le **symbole 2**, interrupteur-sectionneur à fusibles, et le **symbole 4**, disjoncteur magnétothermique. Les fusibles choisis doivent protéger à la fois contre les surcharges et les courts-circuits. Sur le disjoncteur, le déclenchement thermique protège contre les surcharges et le déclenchement magnétique contre les courts-circuits. Les appareils doivent être adaptés à la tension continue et aux courants du circuit. La fonction différentielle du symbole 3 ne suffit pas à assurer ces deux protections.

> [!METHODE]
> Une surcharge est un courant supérieur au courant de service qui peut durer et provoquer un échauffement. Un court-circuit peut entraîner un courant très élevé et exige une coupure rapide. Le tore du symbole différentiel signale la détection d’un courant de fuite, tandis que le fusible et le disjoncteur magnétothermique protègent ici contre les surintensités.

### QB.4

> [!INDICATION]
> Lire la classe du moteur dans le DTS3. Puis se demander quelle fraction de sa puissance électrique d’entrée est finalement disponible pour la propulsion d’après le DRS4.

#### Solution

Le moteur est de classe **IE3, « Rendement Premium »** selon le DTS3. Le rendement de $0{,}96$ utilisé dans le DRS4 traduit de faibles pertes électriques et mécaniques à son niveau. Le rendement de la chaîne aval entre son entrée électrique et la puissance utile à l’avancement est le produit des rendements du moteur, de la transmission et de l’hélice.

$$
\eta_{\text{chaîne}} = \eta_{\mathrm{moteur}}\,\eta_2\,\eta_{\text{hélice}}
$$

$$
\boxed{\eta_{\text{chaîne}} \approx 65{,}5\ \%}
$$

**Le moteur est efficace.** Sur cette chaîne, l’hélice est le maillon dont le rendement est le plus faible.

> [!PIEGE]
> Le facteur de puissance de 0,78 du DTS3 relie puissance active et puissance apparente en alternatif. Pour calculer la part de puissance active transformée en puissance mécanique, utiliser le rendement moteur de 0,96 donné dans le DRS4.

## Partie C — Comment gérer le chauffage des cabines pour en minimiser la consommation d’énergie ?

Dans une boucle de régulation, le capteur renvoie la grandeur mesurée au comparateur. L’écart obtenu alimente le correcteur puis la commande de l’actionneur. Dans le modèle thermique, la capacité de l’air intérieur représente son aptitude à stocker de la chaleur et les parois permettent un transfert vers l’extérieur ou depuis l’extérieur.

### QC.1

> [!INDICATION]
> Suivre d’abord la branche qui apporte la chaleur à l’air intérieur. Retrouver ensuite le bloc de commande sur le fil qui pilote cette branche.

> [!INDICATION]
> Repérer la séparation intérieur/extérieur et identifier le bloc qui la traverse ainsi que celui qui représente l’air de la cabine.

#### Solution

| Repère | Bloc à entourer sur le DRS6 |
|---|---|
| **A** | Le bloc de chauffage avec le pictogramme de résistance et les ondes rouges, au centre du modèle. |
| **B** | Le bloc à pictogramme d’interrupteur juste en amont du chauffage, piloté par la sortie du correcteur à hystérésis. |
| **C** | Le bloc à pictogramme cylindrique situé à droite du chauffage, qui représente la capacité thermique de l’air intérieur. |
| **D** | Le bloc carré à cheval sur la séparation intérieur/extérieur, qui représente la conduction à travers les parois. |

Le thermomètre de mesure est raccordé au même nœud thermique que le volume d’air. Sa sortie repart vers le comparateur. Le lien entre l’intérieur et l’extérieur passe par le bloc de conduction et permet de modéliser les pertes de chaleur lorsque la cabine est plus chaude que l’air extérieur.

### QC.2

> [!INDICATION]
> Se servir des signes du comparateur pour calculer la différence entre la consigne et la mesure. Examiner ensuite les valeurs prises par le signal de pilotage sur le DTS4.

#### Solution

Inscrire **19 °C** en entrée positive du comparateur ($T_{\mathrm{cons}}$) et **18,1 °C** en entrée négative ($T_{\mathrm{int}}$).

$$
\varepsilon = T_{\mathrm{cons}} - T_{\mathrm{int}}
$$

$$
\boxed{\varepsilon = +0{,}9\ ^\circ\mathrm{C}}
$$

La commande n’admet que deux états dans le DTS4, **0** pour le chauffage à l’arrêt et **1** pour le chauffage à pleine puissance. **La régulation est de type Tout Ou Rien.**

> [!METHODE]
> Le comparateur produit un écart de température, de même valeur numérique en kelvins ou en degrés Celsius. Le correcteur à hystérésis utilise des seuils distincts pour la mise en marche et l’arrêt. Entre ces seuils, la commande conserve l’état précédent, ce qui limite les basculements rapprochés.

### QC.3

> [!INDICATION]
> Sur la courbe intérieure du DTS4, relever l’intervalle des oscillations en période de chauffe et le minimum sur toute la journée. Comparer ces deux observations aux deux exigences chiffrées.

#### Solution

La courbe de température intérieure oscille **entre environ 18 et 20 °C** pendant les cycles de chauffage. Sur les cycles du matin et du soir, les écarts de part et d’autre de 19 °C se compensent approximativement au cours du temps. On estime donc la moyenne en période de chauffe à **19 °C**. Le minimum journalier, voisin de 18 °C, est supérieur au seuil de **16 °C**. Autour de midi, le chauffage reste à l’arrêt pendant une période où la température extérieure est plus douce. **Les deux exigences sont satisfaites pour la journée d’hiver simulée**, à la précision du graphique.

> [!METHODE]
> Pour estimer la moyenne en période de chauffe, relever la température à intervalles réguliers lorsque le pilotage vaut 1, puis faire la moyenne des relevés. Le milieu des deux extrêmes peut être trompeur si la température reste plus longtemps près d’un seuil. Pour vérifier le minimum, examiner toute la courbe intérieure.

## Partie D — Conclusion

La synthèse relie les résultats sur la production d’énergie, la conversion de puissance et la maîtrise des besoins.

### QD.1

> [!INDICATION]
> Pour chaque sous-système, formuler le lien entre la solution technique et ce qu’elle économise, récupère ou rend disponible à bord.

#### Solution

La **valorisation des plastiques à bord** fournit de l’électricité aux usages du bateau, récupère de la chaleur et limite la masse de déchets à transporter. La **propulsion électrique** emploie des moteurs à haut rendement qui peuvent être alimentés par différentes sources embarquées, avec des batteries pour décaler l’usage d’une partie de la production. La chaleur récupérée des moteurs et de l’unité de conversion sert à **chauffer les cabines** et à sécher les déchets. La commande Tout Ou Rien adapte la durée de chauffe des cabines au besoin et la chaudière électrique assure l’appoint si la chaleur disponible est insuffisante.

## Bilan

**Méthodes à retenir**

- **Mettre les grandeurs sur la même base** avant de comparer des tonnages ou de former un pourcentage. Un débit par heure se multiplie par la durée de fonctionnement effective.
- **Construire un bilan par équipement** en associant à chaque puissance la bonne durée et, si nécessaire, son taux de disponibilité. Pour un temps de retour, identifier la fréquence à laquelle l’économie se répète.
- **Lire une courbe dans le sens de la question.** En QA.4, on part d’une puissance pour retrouver un débit, puis on utilise ce débit pour lire une autre puissance. En QB.1, on part de la vitesse pour lire la résistance et remonter la chaîne des rendements.
- **Vérifier séparément les critères d’un cahier des charges.** En QC.3, on estime la moyenne en période de chauffe et on vérifie le minimum sur toute la journée.

Avant un autre sujet de ce type, revoir les conversions de puissance et d’énergie, les moyennes pondérées, les chaînes de puissance et le schéma d’une boucle de régulation. Pour les réutiliser, reprendre Q3.3 à Q3.9 (bilan d’énergie et de coût), QA.2 (choix pondéré), QB.1 (lecture de courbe et rendements en cascade) et QC.2–QC.3 (boucle de chauffage et validation).
