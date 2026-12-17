# Bac technologique STI2D — Polynésie 2023 — Architecture et construction · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/75e2d89cee7974a7d2c685c41d0e407bc1c79505#diff-aaf6b636c7503cd25978ea7454fbd6666a28835d86b93a553bc5c58648e1fdc9) |

## Présentation du sujet

L’étude porte sur la rénovation de l’école maternelle Charles de Gaulle à Mons-en-Barœul. La partie commune (12 points, 2 h 30) concerne les pertes de chaleur de la classe 1 et l’éclairage de la salle de jeux. La partie spécifique (8 points, 1 h 30) vérifie la fondation sous la toiture végétalisée puis la réverbération dans la classe 3. Ces deux parties sont indépendantes.

## Partie commune — Analyse thermique et gestion de l’éclairage d’une école

## Partie 1 — L’isolation des bâtiments anciens par l’extérieur (ITE) constitue-t-elle un bon investissement ?

### Q1.1

#### Solution

**La rénovation répond aux trois piliers du développement durable.**

- **Environnement.** L’isolation des parois limite les pertes de chaleur et réduit les besoins de chauffage.
- **Société.** Les personnes à mobilité réduite doivent pouvoir rejoindre le réfectoire depuis l’école.
- **Économie.** La commune vise une baisse de 30 à 50 % de la facture énergétique de l’école (DT1).

### Q1.2

#### Solution

Il s’agit d’un bâtiment existant construit après 1948. Sa surface de plancher de 1 500 m² dépasse 1 000 m² et les travaux de rénovation thermique coûtent plus de 25 % de la valeur du bâtiment. Cette succession de critères conduit, dans l’organigramme du DT2, à la **RT globale de l’existant, arrêté du 13 juin 2008**.

### Q1.3

#### Solution

D’après le DT3, le besoin bioclimatique $B_{\mathrm{bio}}$ caractérise les besoins de chauffage, de refroidissement et d’éclairage liés à la conception. Le DT2 indique qu’il doit rester sous sa valeur de référence. Le DT4 contrôle l’isolation globale en vérifiant que $U_{\text{bât}}$ ne dépasse pas sa valeur maximale. La consommation primaire $C_{\mathrm{ep}}$ doit diminuer d’au moins 30 % et respecter sa référence. La température intérieure maximale en période chaude $T_{\mathrm{ic}}$ doit rester sous sa référence. Des performances minimales sont également exigées pour les composants.

| Vérification du DT4 | Scénario 1 | Scénario 2 |  
|---|---:|---:|  
| $U_{\text{bât}}$ pour un maximum de 0,934 W/(m²·K) | 0,576 | 0,576 |  
| Baisse de la consommation primaire totale | 32,58 % | 60,81 % |  
| Consommation du projet en kWh d’énergie primaire par m² | 171,04 | 99,43 |  
| Référence respective dans la même unité | 144,26 | 133,47 |  
| Confort d’été et garde-fous | Conformes | Conformes |

La consommation du scénario 1 dépasse sa référence malgré une baisse supérieure à 30 %. **Seul le scénario 2 satisfait tous les critères.** Il ajoute une ventilation mécanique contrôlée (VMC) double flux et le remplacement de l’éclairage aux travaux sur les murs, la toiture et les menuiseries.

### Q1.4

#### Solution

Pour une couche homogène d’épaisseur $e$ et de conductivité $\lambda$, la résistance thermique surfacique vaut

$$R=\frac{e}{\lambda}$$

| Couche du DR1 | Épaisseur en m | Conductivité en W/(m·K) | Résistance en m²·K/W |  
|---|---:|---:|---:|  
| Béton plein armé | 0,20 | 2,3 | 0,087 soit **0,09** |  
| Polystyrène expansé | 0,05 | 0,05 | **1,00** |  
| Panneau sandwich en mousse rigide | 0,14 | 0,022 | 6,364 soit **6,36** |

Le DR1 exclut la lame d’air et la vêture en brique du calcul en raison du passage d’air.

### Q1.5

#### Solution

Les résistances des couches et les résistances superficielles intérieure et extérieure s’ajoutent.

$$R_{\mathrm{therm}}=R_i+\sum_j\frac{e_j}{\lambda_j}+R_e$$

$$R_{\mathrm{therm}}=\left(0{,}13+\frac{0{,}20}{2{,}3}+\frac{0{,}05}{0{,}05}+\frac{0{,}14}{0{,}022}+0{,}04\right)\mathrm{m^2\,K/W}$$

$$\boxed{R_{\mathrm{therm}}\approx 7{,}62\ \mathrm{m^2\,K/W}}$$

**Le mur rénové est conforme** au minimum de 2,3 m²·K/W indiqué pour les murs en rénovation dans le DT5.

### Q1.6

#### Solution

Sur le DR2, on place **B en haut à gauche** (régulateur et radiateur), **C en haut à droite** (capacité thermique de l’air et mesure de température) et **A en bas à droite** (température extérieure et pertes par la paroi). Le descriptif de B prévoit un démarrage sous 17 °C et un arrêt à 20 °C.

| Grandeur du DR2 | Type | Rôle |  
|---|---|---|  
| Conductivité thermique de la paroi | Interne | Propriété du matériau |  
| Épaisseur de la paroi | Interne | Paramètre géométrique |  
| Variation de la température extérieure | Externe | Entrée imposée par le climat |  
| Variation de la température intérieure | Externe | Sortie mesurée et transmise au régulateur |

### Q1.7

#### Solution

Sur les 12 h du DT6, l’air de la pièce refroidit plus lentement après rénovation. La température intérieure oscille entre environ 18 et 20 °C sur les courbes, même si le DR2 décrit une mise en marche sous 17 °C. On compte 23 impulsions avant les travaux et 5 après. Pour une durée moyenne $\tau$ de 305 s, le temps de marche vaut $t=n\tau$.

$$t_{\mathrm{avant}}=7\,015\ \mathrm{s}$$

$$t_{\text{après}}=1\,525\ \mathrm{s}$$

$$R_t=\frac{t_{\mathrm{avant}}}{t_{\text{après}}}$$

$$\boxed{R_t=4{,}60}$$

Le temps de marche et donc l’énergie délivrée à puissance constante sont **divisés par 4,6**. Pour le seul poste chauffage du scénario 2 du DT4, les consommations initiale et projetée valent respectivement 188,176 et 53,841 kWh d’énergie primaire par m².

$$R_c=\frac{C_{\mathrm{ep,chauffage,avant}}}{C_{\text{ep,chauffage,après}}}$$

$$R_c=\frac{188{,}176}{53{,}841}$$

$$\boxed{R_c\approx 3{,}50}$$

**Le modèle de la classe donne un gain plus élevé.** Il se limite aux pertes par les murs extérieurs avec une température extérieure entre 6,5 et 14,5 °C sur une demi-journée. L’étude du bâtiment intègre aussi les planchers, la toiture, les vitrages, le renouvellement d’air et des conditions climatiques et d’occupation plus variées.

### Q1.8

#### Solution

L’unité fonctionnelle du DT7 correspond à 1 m² de paroi pendant 50 ans.

| Critère | Laine de roche et acier | Mousse rigide et aluminium |  
|---|---:|---:|  
| Masse surfacique en kg/m² | 19,5 | 4,48 |  
| Changement climatique en kg éq. CO₂ par unité fonctionnelle | 47,7 | 6,99 |  
| Conductivité en W/(m·K) | 0,043 | 0,022 |

**Le panneau en mousse rigide à parements aluminium** est le seul à respecter la surcharge maximale de 10 kg/m². Son impact climatique est d’environ 15 % de celui du panneau en laine de roche, soit une division par 6,8. À épaisseur égale, sa résistance thermique est environ 1,95 fois celle de l’autre panneau, car elle varie en raison inverse de la conductivité.

### Q1.9

#### Solution

**L’ITE de 14 cm en mousse rigide convient à l’école.** Elle respecte les limites de charge et de résistance thermique, présente le plus faible impact climatique des deux panneaux et espace les appels de chauffage.

Pour le chauffage, la baisse relative est donnée par

$$g_{\mathrm{chauffage}}=1-\frac{53{,}841}{188{,}176}$$

Elle atteint **71,4 %**. Tous usages confondus, le scénario 2 réduit de **60,81 %** la consommation primaire du bâtiment. Cette évolution va dans le sens de l’objectif économique du DT1. Le montant économisé dépend des tarifs. Le calcul du temps de retour exige en outre le coût des travaux et la part des économies attribuable à l’ITE seule.

## Partie 2 — L’investissement dans de nouveaux luminaires de technologie LED est-il nécessaire ?

### Q1.10

#### Solution

La LED coûte davantage à l’achat mais sa courbe de coût global augmente le moins vite. Sur les dix ans du DT8, aucun rachat de LED n’apparaît. Il faut remplacer la lampe fluocompacte vers six ans et l’halogène environ tous les deux ans. À dix ans, les coûts cumulés sont respectivement d’environ 20 € pour la LED, 25 € pour la fluocompacte et 78 € pour l’halogène. **La LED est la plus économique sur cette durée.**

### Q1.11

#### Solution

La fiche du Philips CoreLine Downlight DN140B (DT9) indique un **flux initial de 2 200 lm** et un **angle d’ouverture de 120°**. Pour une hauteur $h$ de 2,8 m, l’estimation simplifiée de l’épreuve donne

$$E=\frac{\Phi\cos(\alpha/2)}{h^2}$$

$$E=\frac{2\,200\cos(60^\circ)}{2{,}8^2}\ \mathrm{lx}$$

$$\boxed{E\approx 140\ \mathrm{lx}}$$

### Q1.12

#### Solution

En supposant le flux uniformément réparti à l’éclairement calculé, la surface équivalente éclairée par un appareil vaut

$$S=\frac{\Phi}{E}$$

$$\boxed{S\approx 15{,}7\ \mathrm{m^2}}$$

### Q1.13

#### Solution

Le DT1 demande 300 lx sur le plan d’activité. **Un seul luminaire est insuffisant** avec environ 140 lx. Le facteur d’insuffisance vaut

$$f=\frac{E_{\text{exigé}}}{E}$$

$$f\approx\frac{300}{140}$$

$$\boxed{f\approx 2{,}14}$$

| Implantation du DT10 | Luminaires | Lecture des courbes isolux |  
|---|---:|---|  
| 1 | 19 | Le centre reste sous 300 lx, avec des courbes à 180 et 240 lx. |  
| 2 | 29 | Des zones à 240 lx subsistent entre les zones à 300 lx. |  
| 3 | 41 | Une large zone centrale atteint environ 350 lx. |  
| 4 | 54 | Environ 450 lx au centre, avec 13 appareils de plus que pour l’implantation 3. |

**On retient l’implantation 3 avec 41 luminaires.** Elle atteint le niveau demandé sur la zone centrale d’activité avec une répartition régulière et moins d’appareils que l’implantation 4.

### Q1.14

#### Solution

Pour 215 m² et le facteur imposé de 2,15, l’effectif théorique avant arrondi vaut

$$N_{\mathrm{th}}=\frac{S_{\mathrm{salle}}}{S}\,f$$

$$N_{\mathrm{th}}\approx\frac{215}{15{,}7}\times 2{,}15$$

On obtient environ 29,44 appareils. L’arrondi à l’entier supérieur donne **30 luminaires au minimum théorique**.

### Q1.15

#### Solution

Le DT9 donne une efficacité initiale de **107 lm/W**, contre 80 lm/W pour les anciens tubes. Le gain relatif d’efficacité lumineuse est

$$g=\frac{\eta_{\mathrm{LED}}-\eta_{\mathrm{tube}}}{\eta_{\mathrm{tube}}}$$

$$g=\frac{107-80}{80}$$

$$\boxed{g=33{,}75\,\%}$$

À flux égal, la puissance est inversement proportionnelle à l’efficacité. Sa baisse relative, $1-80/107$, est d’environ **25,2 %**.

### Q1.16

#### Solution

Les 30 appareils de 20,5 W absorbent ensemble 0,615 kW. L’ouverture annuelle représente 36 semaines de 5 jours de 10 h, soit 1 800 h. Avec $p$ la puissance d’un appareil et $r$ la fraction économisée par la gestion, on obtient

$$E_0=Npt$$

$$E_0=0{,}615\times1\,800\ \mathrm{kWh}$$

Sans gestion, les luminaires consommeraient 1 107 kWh par an. La gestion en conserve 40 %.

$$E_{\text{gérée}}=(1-r)E_0$$

$$\boxed{E_{\text{gérée}}=442{,}8\ \mathrm{kWh/an}}$$

Les 60 % économisés représentent 664,2 kWh par an. Au prix $c$ de 0,20 €/kWh, le gain annuel est

$$\Delta C=c\,rE_0$$

$$\boxed{\Delta C=132{,}84\ \text{euros/an}}$$

### Q1.17

#### Solution

**L’implantation 3 et la gestion intelligente répondent aux deux exigences d’éclairage du DT1.** Au centre, les quelque 350 lx disponibles couvrent les 300 lx demandés. Une commande par horaires et présence évite d’éclairer une salle vide. La gradation par l’interface DALI du DT9 adapte le flux à l’apport des trois puits de lumière pour tenir la consigne.

La durée de vie et l’efficacité des LED réduisent le coût d’usage. Les 132,84 € économisés par an correspondent à l’hypothèse de 30 appareils de la question 1.16.

## Partie spécifique — Architecture et construction

## Partie A — Le dimensionnement des structures existantes sera-t-il suffisant pour accueillir une terrasse végétalisée ?

### QA.1

#### Solution

Le plancher bas est une dalle flottante sur terre-plein. Son poids s’exerce directement sur le sol sans passer par le poteau P1 (DTS1). **Le dallage du rez-de-chaussée ne charge donc pas la semelle S1.**

### QA.2

#### Solution

Sur le DRS1, le contour rouge est un rectangle parallèle aux murs, à mi-distance des porteurs voisins. Depuis l’axe de P1, ses limites sont à 2,575 m à gauche, 2,610 m à droite, 3,505 m vers le haut et 3,575 m vers le bas du plan. Les cotes horizontale et verticale sont respectivement 5,185 m et 7,08 m.

$$S_{\mathrm{influence}}=\frac{5{,}15+5{,}22}{2}\times\frac{7{,}01+7{,}15}{2}\ \mathrm{m^2}$$

$$\boxed{S_{\mathrm{influence}}\approx 36{,}71\ \mathrm{m^2}}$$

### QA.3

#### Solution

Mons-en-Barœul se situe en zone A1 du DTS4. À 30 m d’altitude, sous le seuil de 200 m, la charge caractéristique au sol est de 0,45 kN/m². La toiture-terrasse a un coefficient de forme de 0,8. Les coefficients d’exposition et thermique valent chacun 1.

$$S=S_k\,\mu\,C_e\,C_t$$

$$S=0{,}45\times0{,}8\times1\times1\ \mathrm{kN/m^2}$$

$$\boxed{S=0{,}36\ \mathrm{kN/m^2}}$$

### QA.4

#### Solution

D’après le DTS1, le diamètre de P1 est de 0,35 m et sa hauteur de 2,60 m. Le volume de ce poteau cylindrique vaut

$$V=\pi\left(\frac{D}{2}\right)^2H$$

$$V=\pi\times0{,}175^2\times2{,}60\ \mathrm{m^3}$$

$$\boxed{V\approx0{,}250\ \mathrm{m^3}}$$

Le poids du poteau se déduit du poids volumique $\gamma$ du béton armé.

$$P=\gamma V$$

Avec 25 kN/m³, on obtient **un poids de 6,25 kN**.

### QA.5

#### Solution

Le DRS3 retient 5,19 m pour la largeur et 7,08 m pour la longueur, d’où une aire de 36,7452 m². On multiplie chaque poids volumique par le volume correspondant et chaque charge surfacique par l’aire portée. Pour la poutre, seule la retombée sous la dalle s’ajoute au poids de celle-ci.

| Élément du DRS3 | Charge unitaire | Dimensions prises en compte en m | Poids en kN |  
|---|---:|---:|---:|  
| Terre végétale | 21 kN/m³ | 7,08 × 5,19 × 0,10 | 77,16 |  
| Couche filtrante et drainante | 0,10 kN/m² | 7,08 × 5,19 | 3,67 |  
| Étanchéité multicouche | 0,12 kN/m² | 7,08 × 5,19 | 4,41 |  
| Dalle en béton armé | 25 kN/m³ | 7,08 × 5,19 × 0,20 | 183,73 |  
| Retombée de poutre | 25 kN/m³ | 5,19 × 0,35 × 0,20 | 9,08 |  
| Poteau P1 | 25 kN/m³ | Diamètre 0,35 et hauteur 2,60 | 6,25 |  
| Semelle S1 | 25 kN/m³ | 1,20 × 1,20 × 0,40 | 14,40 |  
| **Total permanent** | | | **298,70** |  
| Entretien de la terrasse | 1,00 kN/m² | 7,08 × 5,19 | **36,74** |  
| Neige | 0,36 kN/m² | 7,08 × 5,19 | **13,23** |

On reprend les totaux du DRS3, qui additionne les poids permanents arrondis et tronque la charge d’exploitation à 36,74 kN.

À l’état limite ultime (ELU), le poids permanent $G$ est associé soit à la charge d’entretien $Q$, soit à la force totale due à la neige $S$. On compare les deux cas.

$$P_{u,Q}=1{,}35G+1{,}50Q$$

$$P_{u,Q}\approx458{,}36\ \mathrm{kN}$$

$$P_{u,S}=1{,}35G+1{,}50S$$

$$P_{u,S}\approx423{,}09\ \mathrm{kN}$$

**L’entretien est le cas le plus défavorable. La charge retenue sur l’assise est de 458,36 kN.**

### QA.6

#### Solution

On adopte la nouvelle hypothèse de 450 kN, soit 0,45 MN. La pression moyenne sur une surface $S_f$ doit rester inférieure ou égale à 0,4 MPa.

$$\frac{P_u}{S_f}\leq \sigma_{\mathrm{sol}}$$

$$S_{\min}=\frac{P_u}{\sigma_{\mathrm{sol}}}$$

$$S_{\min}=\frac{0{,}45}{0{,}40}\ \mathrm{m^2}$$

$$\boxed{S_{\min}=1{,}125\ \mathrm{m^2}}$$

### QA.7

#### Solution

Pour une semelle carrée de côté $a$, la longueur minimale du côté est

$$a_{\min}=\sqrt{S_{\min}}$$

$$a_{\min}\approx1{,}06066\ \mathrm{m}$$

Avec les deux dimensions du poteau fixées à 0,35 m, le DTS5 donne pour cette emprise

$$d_{\min}=\frac{a_{\min}-0{,}35\ \mathrm{m}}{4}$$

$$h_{\min}=d_{\min}+0{,}06\ \mathrm{m}$$

La hauteur utile minimale est d’environ 0,1777 m, soit 0,2377 m de hauteur totale. Un côté limité à 1,06 m ne donnerait que 1,1236 m². **Au centimètre supérieur, on retient 1,07 m × 1,07 m × 0,24 m.**

La semelle construite mesure 1,20 m × 1,20 m × 0,40 m. Pour sa largeur réelle, la hauteur requise est

$$h_{\mathrm{requis}}=\left(\frac{1{,}20-0{,}35}{4}+0{,}06\right)\mathrm{m}$$

Elle vaut 0,2725 m, en dessous des 0,40 m disponibles. Sous 450 kN, la pression sur 1,44 m² vaut 0,3125 MPa, inférieure aux 0,4 MPa admissibles. **S1 vérifie les deux conditions de l’étude avec la toiture végétalisée.**

## Partie B — Comment améliorer les ambiances acoustiques ?

### QB.1

#### Solution

La surface verticale brute est le produit du périmètre par la hauteur.

$$S_{\mathrm{verticale}}=2(8+7)\times2{,}40\ \mathrm{m^2}$$

Les murs représentent 72 m² avant déduction des ouvertures. Les deux portes de 2,05 m sur 1 m occupent 4,10 m². Les trois fenêtres de 1 m de hauteur ont une largeur cumulée de 4,50 m, soit 4,50 m² de vitrage.

$$S_{\mathrm{murs}}=S_{\mathrm{verticale}}-S_{\mathrm{portes}}-S_{\text{fenêtres}}$$

$$\boxed{S_{\mathrm{murs}}=63{,}40\ \mathrm{m^2}}$$

Le sol et le plafond mesurent chacun 56 m². La somme des surfaces hors ouvertures vaut 175,40 m². Les portes et les vitrages participent aussi à l’acoustique du local.

$$S_{\mathrm{totale}}=(63{,}40+4{,}10+4{,}50+2\times56)\ \mathrm{m^2}$$

$$\boxed{S_{\mathrm{totale}}=184\ \mathrm{m^2}}$$

### QB.2

#### Solution

Pour la classe vide, l’aire équivalente d’absorption est la somme des surfaces pondérées par les coefficients du DTS6.

$$A=\sum_i\alpha_i S_i$$

| Paroi | Revêtement | Surface en m² | Coefficient $\alpha_i$ à 1 000 Hz | $\alpha_i S_i$ en m² |  
|---|---|---:|---:|---:|  
| Plafond | Plâtre peint | 56,00 | 0,03 | 1,680 |  
| Sol | Carrelage | 56,00 | 0,03 | 1,680 |  
| Portes | Bois | 4,10 | 0,09 | 0,369 |  
| Fenêtres | Vitrage courant | 4,50 | 0,12 | 0,540 |  
| Murs hors baies | Plâtre peint | 63,40 | 0,03 | 1,902 |  
| **Total** | | **184,00** | | **6,171** |

L’aire d’absorption à reporter sur le DRS2 vaut **6,17 m²** au centième. Le volume de la classe est le produit de la surface au sol par la hauteur, soit 134,40 m³. En conservant l’aire non arrondie, la formule de Sabine donne

$$T_r=0{,}16\,\frac{V}{A}$$

$$T_r=0{,}16\times\frac{134{,}40}{6{,}171}\ \mathrm{s}$$

$$\boxed{T_r\approx3{,}48\ \mathrm{s}}$$

**La classe est trop réverbérante** puisque la limite haute imposée est de 1,2 s.

### QB.3

#### Solution

Sur la courbe de la classe 3 du DTS7, la source s’arrête vers 0,2 s à un niveau de 80 dB. Une baisse de 60 dB conduit à 20 dB, niveau atteint vers 1,1 s.

$$T_r=t_{20\,\mathrm{dB}}-t_{80\,\mathrm{dB}}$$

$$\boxed{T_r\approx0{,}9\ \mathrm{s}}$$

Sur les 28 m² traités, les dalles de coefficient 0,66 recouvrent le plâtre de coefficient 0,03. L’aire d’absorption devient

$$A'=\bigl(6{,}171+28\times(0{,}66-0{,}03)\bigr)\ \mathrm{m^2}$$

Avec 23,811 m² d’absorption, le calcul donne environ 0,903 s, en accord avec la simulation. **La classe est conforme à 1 000 Hz.** La durée de réverbération se situe dans l’intervalle demandé de 0,8 à 1,2 s.

## Bilan

Le scénario 2 satisfait les critères thermiques du dossier. L’isolation extérieure en mousse rigide respecte la surcharge admissible. Dans la salle de jeux, la simulation conduit à 41 LED à commande intelligente pour assurer les 300 lx au centre.

La semelle S1 accepte les charges étudiées après végétalisation. Dans la classe 3, les dalles absorbantes posées sur 28 m² de plafond ramènent la réverbération d’environ 3,48 s à 0,9 s.
