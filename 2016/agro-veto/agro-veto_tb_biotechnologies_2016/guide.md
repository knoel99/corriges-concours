# Agro-Véto TB — Biotechnologies 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

## Périmètre

26 éléments entièrement traités sur 32. Questions non traitées : Q25, Q26, Q27, Q28, Q29, Q30.

## Aborder le sujet

Dans une courbe de liaison, séparez affinité et nombre de sites. Pour les courbes de vitesse, vérifiez l’unité de concentration avant de calculer une efficacité catalytique.

## I — Propriétés des protéines G

### Q1 — Chromatographie d’affinité

> [!INDICATION]
> Suivez la protéine entre phase mobile, fixation et élution.

#### Solution

Une chromatographie sépare les constituants grâce à des interactions différentes avec une phase stationnaire et une phase mobile. En chromatographie d’affinité, un ligand immobilisé reconnaît spécifiquement une protéine ou son étiquette. L’équilibration établit un milieu favorable à la liaison. Lors du dépôt, la cible se fixe, tandis que des molécules non reconnues traversent la colonne. Le lavage retire les espèces faiblement retenues. Une compétition avec un ligand soluble ou une modification adaptée du milieu provoque l’élution. On collecte les fractions, puis on contrôle pureté, rendement et activité. Un exemple courant associe une étiquette polyhistidine à une résine portant un ion métallique. Une forte sélectivité peut concentrer la cible et réduire le nombre d’étapes. La capacité et le coût de la résine, les fixations non spécifiques, les pertes et une possible interférence de l’étiquette avec la fonction limitent cependant le gain industriel.

### Q2 — Relation de Scatchard

> [!INDICATION]
> Éliminez les sites libres à l’aide du bilan de conservation.

#### Solution

À l’équilibre, $K_A=[RL]/([R][L])$ et $[R]_T=[R]+[RL]$. En remplaçant $[R]$, on obtient $[RL]/[L]=K_A[R]_T-K_A[RL]$. La pente est $-K_A$ et l’abscisse à ordonnée nulle est la concentration totale en sites.

### Q3 — Mesurer spécifiquement une liaison

> [!INDICATION]
> Distinguez l’équilibre de fixation et la transformation ultérieure du GTP.

#### Solution

La protéine purifiée, initialement dépourvue de nucléotide, expose ses sites de liaison. Un analogue du GTP non hydrolysable évite que la mesure reflète aussi la formation de GDP. Le marquage distingue le ligand des autres constituants. Le tampon définit pH, force ionique et teneur en Mg²⁺. Une fois l’équilibre établi, l’arrêt puis la séparation sur filtre distinguent les complexes retenus du ligand libre éliminé par lavage. Le signal retenu et la quantité totale connue permettent d’estimer les fractions libre et liée. Le témoin sans fixation spécifique révèle le fond.

### Q4 — Constantes d’association et de dissociation

> [!INDICATION]
> La pente et l’inverse de la constante ne sont pas la même opération.

#### Solution

La pente est −3,5162 pour une abscisse en µmol·L⁻¹. Ainsi $K_A=3{,}52$ L·µmol⁻¹, soit $3{,}52\times10^6$ L·mol⁻¹, et $K_D=1/K_A\simeq0{,}284$ µmol·L⁻¹.

### Q5 — Effet du magnésium

> [!INDICATION]
> Comparez le même ligand aux deux extrêmes du tableau.

#### Solution

Pour l’analogue du GTP, $K_D$ diminue de 3,37 à 0,28 µmol·L⁻¹ entre 0,01 et 5 mmol·L⁻¹ de Mg²⁺. Pour GDP il reste voisin de 1 à 2 µmol·L⁻¹. Le nombre de sites estimé reste compatible avec environ un par protéine. Le Mg²⁺ stabilise donc surtout le complexe avec l’analogue du GTP.

### Q6 — Rapport substrat sur enzyme

> [!INDICATION]
> Convertissez d’abord la quantité d’enzyme en concentration.

#### Solution

Douze picomoles dans 60 µL donnent une concentration de 0,2 µmol·L⁻¹ en enzyme. Avec 0,2 à 15 µmol·L⁻¹ de substrat, le rapport S/E va de 1 à 75. Au premier point, le substrat n’est pas en large excès devant l’enzyme, ce qui fragilise l’approximation usuelle de substrat libre voisin du substrat ajouté.

### Q7 — Séparation des nucléotides

> [!INDICATION]
> Repérez la charge du support et le nombre de phosphates.

#### Solution

Le changement de milieu dissocie les nucléotides de la protéine. Les nucléotides anioniques interagissent avec la polyéthylèneimine chargée positivement. Leurs charges et leurs affinités diffèrent selon leur nombre de phosphates. La phase mobile entraîne donc les composés sur des distances différentes et les produits marqués peuvent être quantifiés séparément.

### Q8 — Passer des cinétiques au graphe

> [!INDICATION]
> Deux graphiques successifs ont des abscisses différentes.

#### Solution

Pour une concentration initiale donnée de GTP, on suit le produit formé en fonction du temps, après séparation des espèces. La pente initiale donne la vitesse, rapportée à la quantité de protéine. On répète le calcul pour chaque concentration initiale, puis on trace ces vitesses en fonction de la concentration initiale de GTP.

### Q9 — Interpréter les trois constantes

> [!INDICATION]
> Distinguez valeur à demi-saturation, fréquence de catalyse et efficacité à faible substrat.

#### Solution

Le tableau donne pour la septine un $K_m=0{,}52\times10^{-6}$ mmol·L⁻¹, le plus faible des valeurs imprimées, et $k_{\rm cat}=2{,}7\times10^{-4}$ s⁻¹, très inférieur à celui des autres enzymes. La faible concentration de demi-saturation ne signifie donc pas une hydrolyse rapide. Le rapport calculé à partir de ces deux valeurs vaut environ $5{,}2\times10^2$ L·mmol⁻¹·s⁻¹. La dernière colonne indique $5{,}2\times10^5$, valeur numériquement compatible avec des L·mol⁻¹·s⁻¹. Les unités imprimées ne concordent pas pour cette ligne.

### Q10 — Régulation de la septine

> [!INDICATION]
> Reliez stabilité des complexes et vitesse d’hydrolyse.

#### Solution

Les deux nucléotides peuvent être retenus et l’hydrolyse intrinsèque est très lente. Des facteurs favorisant l’échange GDP contre GTP peuvent accélérer l’activation. D’autres, accélérant l’hydrolyse, peuvent faciliter l’inactivation. Les résultats expliquent l’intérêt de tels régulateurs sans les identifier directement.

## II — Structure du site de liaison

### Q11 — Niveaux de structure

> [!INDICATION]
> Donnez l’échelle pertinente à chaque niveau.

#### Solution

La structure primaire est la séquence des acides aminés reliés par des liaisons peptidiques. La secondaire décrit des motifs locaux comme hélices et feuillets. La tertiaire correspond au repliement tridimensionnel d’une chaîne. La quaternaire désigne l’association organisée de plusieurs sous-unités.

### Q12 — Nombre et nature des sous-unités

> [!INDICATION]
> Décomposez les préfixes.

#### Solution

Une protéine monomérique ne comprend qu’une chaîne fonctionnelle. Une protéine hétérotrimérique associe trois sous-unités de natures distinctes.

### Q13 — Lire le modèle 3D

> [!INDICATION]
> Identifiez rubans hélicoïdaux et flèches.

#### Solution

Les spirales ou rubans enroulés sont des hélices alpha, les flèches sont des brins bêta associés en feuillets et les segments de liaison sont des boucles. Les liaisons hydrogène entre C=O et N–H du squelette stabilisent l’hélice au sein d’une chaîne et le feuillet entre brins voisins.

### Q14 — Former un site dans l’espace

> [!INDICATION]
> La distance dans la séquence n’est pas la distance dans le volume.

#### Solution

Le repliement tertiaire rapproche les segments G1 à G5 dispersés dans la séquence. Leurs chaînes latérales et certaines fonctions du squelette forment ensemble une poche dont la géométrie et les propriétés chimiques reconnaissent le nucléotide.

### Q15 — Reconnaissance du nucléotide

> [!INDICATION]
> Comparez chaînes latérales chargées, polaires et apolaires aux groupes du GTP.

#### Solution

En G1, une lysine peut stabiliser un phosphate par interaction électrostatique, et sérine ou thréonine former une liaison hydrogène. En G2, le OH de la thréonine peut contribuer aux liaisons polaires. En G3, un aspartate peut participer à la coordination de Mg²⁺, tandis qu’une glutamine peut former des liaisons hydrogène. En G4 et G5, les résidus polaires peuvent reconnaître les donneurs et accepteurs de la guanine, et des résidus hydrophobes contribuer à son voisinage. La séquence seule ne suffit pas à attribuer un contact atomique certain.

## III — Bioluminescence et symbiose

### Q16 — Enveloppe d’un Gram négatif

> [!INDICATION]
> Placez le peptidoglycane entre les deux membranes.

#### Solution

Du cytoplasme vers l’extérieur se succèdent la membrane interne phospholipidique, le périplasme avec une mince couche de peptidoglycane puis la membrane externe. Le feuillet externe de cette dernière contient le lipopolysaccharide et elle porte des porines.

![Schéma des enveloppes](figures/enveloppe.svg)

### Q17 — Bases de la nutrition

> [!INDICATION]
> Distinguez source de carbone et ions minéraux.

#### Solution

SWTO et LBS apportent des composés organiques grâce aux peptones ou à la tryptone et aux extraits de levure. BGMYE contient notamment le glycérol comme source organique et un apport d’ammonium. Ces substrats peuvent fournir carbone, électrons et énergie chimique à la souche chimio-organo-hétérotrophe. Les sels contribuent à reproduire le milieu ionique marin.

### Q18 — Relation au sel

> [!INDICATION]
> La croissance en milieu salé démontre-t-elle une exigence absolue ?

#### Solution

La croissance dans les trois milieux salés montre une halotolérance et est compatible avec une bactérie marine halophile. L’exigence stricte de sel se testerait par comparaison avec un milieu approprié sans sel.

### Q19 — Organisation en opéron

> [!INDICATION]
> Identifiez l’unité transcrite.

#### Solution

Un opéron regroupe plusieurs gènes dont la transcription dépend d’un promoteur commun, donnant un ARN généralement polycistronique. Cette organisation permet de coordonner l’expression des protéines d’une même fonction.

### Q20 — Bilan de la lumière bactérienne

> [!INDICATION]
> Séparez réaction lumineuse et recyclage du cofacteur.

#### Solution

La luciférase LuxAB catalyse l’oxydation de FMNH₂ et d’un aldéhyde à longue chaîne par O₂, ce qui produit FMN, acide gras, eau et photon. LuxG réduit à nouveau FMN grâce à NADH. Les activités LuxCDE régénèrent l’aldéhyde à partir de l’acide gras en utilisant ATP et pouvoir réducteur NADPH. Le flux lumineux consomme donc à la fois oxygène, énergie et équivalents réducteurs.

### Q21 — Origine du pouvoir réducteur

> [!INDICATION]
> Cherchez des voies qui réduisent les coenzymes lors du catabolisme.

#### Solution

La glycolyse et plusieurs réactions du cycle de Krebs fournissent du NADH. La branche oxydative de la voie des pentoses phosphates produit du NADPH.

### Q22 — Exemple d’oxydoréduction métabolique

> [!INDICATION]
> Prenez une étape connue de la glycolyse.

#### Solution

La glycéraldéhyde-3-phosphate déshydrogénase catalyse la conversion du glycéraldéhyde-3-phosphate, avec phosphate inorganique et NAD⁺, en 1,3-bisphosphoglycérate, NADH et H⁺. L’oxydation du substrat fournit les électrons au NAD⁺.

### Q23 — Coût physiologique de la lumière

> [!INDICATION]
> Comment se répartissent les ressources entre entretien, croissance et luminescence ?

#### Solution

La production de lumière consomme oxygène et pouvoir réducteur et requiert de l’énergie pour recycler l’aldéhyde. Ces ressources sont alors moins disponibles pour la respiration et les biosynthèses. Une oxygénation locale limitante et ce coût peuvent ralentir l’augmentation de biomasse, même si les fonctions de maintenance continuent.

### Q24 — Croissance et luminescence

> [!INDICATION]
> Comparez les deux conditions à densité comparable avant d’en tirer une conclusion.

#### Solution

La courbe de croissance en présence d’inducteur atteint une densité un peu plus faible à 7 h. La lumière produite à densité comparable augmente nettement et le temps de doublement atteint environ 65 min contre 55 min sur la portion intermédiaire. Les observations sont compatibles avec un coût de la luminescence, mais ne séparent pas tous les effets du système naturel de régulation.

### Q31 — Contrôle du symbiote par l’animal

> [!INDICATION]
> Formulez des hypothèses en séparant la population et la lumière émise.

#### Solution

Le renouvellement du contenu des organes et l’apport de nutriments par l’hôte peuvent modifier la densité bactérienne. La lumière peut aussi dépendre de l’oxygène disponible. Le maintien de bactéries dans un espace limité favorise une réponse collective à la densité. Ces hypothèses rendent compatible l’association durable avec la variation quotidienne des besoins de contre-illumination du calmar.

### Q32 — Lire la densité optique sur le graphe

> [!INDICATION]
> Repérez l’entrée sur le plateau lumineux.

#### Solution

La courbe B présente une luminescence proche du maximum à une densité optique de l’ordre de 1, atteinte vers 6 h sur A. C’est une estimation du seuil opérationnel dans le modèle de l’énoncé, la comparaison directe avec l’éclairement naturel n’étant pas mesurée dans ces deux graphes.

## Sources

[Sujet officiel](https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/pdf_biotechnologies_tb_2016.pdf) · [Rapport du jury](https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/pdf_rapport-a_tb-2016_epreuve_de_biotechnologie.pdf)
