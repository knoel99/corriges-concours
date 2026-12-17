# Bac technologique STI2D — remplacement Bac Spécialité 2I2D/STI2D AC 2026 - Métropole, Réunion et Mayotte - Grand Paris Express 2026 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/604087a2c737b77a620d8494bd25f16212ff1a79#diff-661ef8be4a92bd823f2a4158b37038acaf544869396db1f910f78ee6460aa1c4) |

## Présentation du sujet

L’épreuve dure 3 h 30. La partie commune (14 points) traite des bénéfices de la ligne 15 Sud pour les usagers et les riverains, de l’empreinte carbone des parois moulées, de l’éclairage des trains et de la consommation des escaliers mécaniques. La partie Architecture et construction (6 points) vérifie le confort acoustique du quai direction Défense et le comportement d’un buton en compression.

## Partie commune

## Partie 1 — Quel est l’intérêt de la ligne 15 Sud du Grand Paris Express pour les usagers et les riverains ?

### Q1.1

#### Solution

| Pilier | Argument d’après le DT1 |
|---|---|
| Environnemental | En exploitation, le métro favorise le report de trajets automobiles vers les transports collectifs, moins émetteurs de gaz à effet de serre par voyageur. |
| Sociétal | Des heures de chantier sont réservées à des personnes en insertion professionnelle. |
| Économique | Le recours à des groupements d’entreprises du territoire pour une partie des travaux soutient l’activité économique locale. |

### Q1.2

#### Solution

Pour chaque trajet, on multiplie la distance parcourue par le facteur d’émission du DT2. Le trajet combiné se calcule tronçon par tronçon.

| Mode actuel | Calcul en g éq. CO₂ par voyageur | Émissions par voyageur |
|---|---:|---:|
| Métro + RER | $13\times 3{,}8 + 26\times 6{,}6$ | **221 g éq. CO₂** |
| Bus | $32\times 89$ | **2 848 g éq. CO₂** |
| Voiture | $30\times 134$ | **4 020 g éq. CO₂** |

**Le trajet métro + RER est le moins carboné des trois trajets actuels.**

### Q1.3

#### Solution

On applique le facteur d’émission du métro aux 33 km de la ligne 15 Sud.

$$G_{15} = d_{15}\,f_{\text{métro}}$$

$$G_{15} = 33\times 3{,}8\ \mathrm{g\,CO_2e}$$

$$\boxed{G_{15} = 125{,}4\ \mathrm{g\,CO_2e}\text{ par voyageur}}$$

Le trajet actuel métro + RER sert de référence pour le calcul de la réduction.

$$r = \frac{G_{\text{métro + RER}}-G_{15}}{G_{\text{métro + RER}}}\times 100\%$$

$$r = \frac{221-125{,}4}{221}\times 100\%$$

$$\boxed{r \approx 43{,}3\,\%}$$

### Q1.4

#### Solution

Le DT3 indique 50 min sans la ligne 15 Sud et 10 min 45 s avec celle-ci pour le trajet Arcueil-Cachan → Pont de Sèvres.

$$\Delta t = 50\ \mathrm{min} - 10\ \mathrm{min}\,45\ \mathrm{s}$$

$$\boxed{\Delta t = 39\ \mathrm{min}\,15\ \mathrm{s}}$$

### Q1.5

#### Solution

Le DT4 situe les pointes de 8 h à 10 h et de 17 h à 19 h, soit 240 min par jour. On divise ce total par l’intervalle de 2 min pour trouver le nombre de passages par sens.

$$n = \frac{240}{2}$$

$$n = 120$$

Les deux trains offrent ensemble 2 000 places. Le nombre moyen d’entrées ou de sorties comptabilisées pour un passage dans chaque sens est de 20 % de ce total, soit 400.

$$N_{\mathrm{pointe}} = n\times 0{,}20\times 2\times 1\,000$$

$$\boxed{N_{\mathrm{pointe}} = 48\,000\text{ voyageurs par jour}}$$

### Q1.6

#### Solution

Les 45 000 voyageurs des heures normales s’ajoutent aux 48 000 des heures de pointe.

$$N_{\mathrm{jour}} = N_{\mathrm{normale}}+N_{\mathrm{pointe}}$$

$$\boxed{N_{\mathrm{jour}} = 93\,000\text{ voyageurs par jour}}$$

L’estimation est **inférieure de 2 000 voyageurs à la prévision de 95 000**, soit un écart d’environ 2,1 % par rapport à cette prévision.

### Q1.7

#### Solution

- **Usagers.** Le trajet Arcueil-Cachan → Pont de Sèvres est raccourci de 39 min 15 s par rapport à la solution actuelle.
- **Riverains.** Le report d’une partie des trajets en voiture vers le métro peut réduire la circulation et le bruit routier aux abords de la gare.

## Partie 2 — Comment les solutions technologiques envisagées limitent les impacts environnementaux lors de la construction de la gare ?

### Q2.1

#### Solution

Le béton du DT6 est composé d’**eau, de ciment, de sable et de graviers**. Sable et graviers forment les granulats. Le **ciment** représente 98 % de l’empreinte carbone de fabrication des constituants selon le DT6.

### Q2.2

#### Solution

D’après le DT7, la **décarbonatation du calcaire lors de la fabrication du clinker** est la principale source, avec environ 60 % des émissions de CO₂ du ciment. On réduit la proportion de clinker en le remplaçant en partie par des ajouts tels que les **laitiers** et les **cendres**. L’emploi de combustibles alternatifs à la place d’une partie des combustibles fossiles agit sur l’autre source, liée à l’énergie de cuisson.

### Q2.3

#### Solution

Le DT6 donne une surface de parois de 30 000 m² et une épaisseur uniforme de 122 cm, soit 1,22 m.

$$V = S_{\mathrm{parois}}\,e$$

$$V = 30\,000\times 1{,}22\ \mathrm{m^3}$$

$$\boxed{V = 36\,600\ \mathrm{m^3}}$$

### Q2.4

#### Solution

À raison de 385 kg, soit 0,385 t de ciment par m³, la masse de ciment est la même pour les deux variantes.

$$m_{\mathrm{ciment}} = V\times 0{,}385\ \mathrm{t\,m^{-3}}$$

$$m_{\mathrm{ciment}} = 14\,091\ \mathrm{t}$$

L’émission totale est le produit de cette masse par le facteur d’émission par tonne du DT7.

| Ligne du DR1 | CEM I | CEM III/A |
|---|---:|---:|
| Masse de ciment (t) | 14 091 | 14 091 |
| Facteur d’émission (kg éq. CO₂ par t de ciment) | 866 | 461 |
| Émissions totales (kg éq. CO₂) | 12 202 806 | **6 495 951** |

On calcule la différence dans le sens CEM III/A moins CEM I.

$$\Delta G = G_{\mathrm{CEM\,III/A}}-G_{\mathrm{CEM\,I}}$$

$$\boxed{\Delta G = -5\,706\,855\ \mathrm{kg\,CO_2e}}$$

Cela représente **5 706 855 kg éq. CO₂ évités**.

### Q2.5

#### Solution

Le pourcentage de réduction se calcule en rapportant l’économie aux émissions du CEM I.

$$r = \frac{G_{\mathrm{CEM\,I}}-G_{\mathrm{CEM\,III/A}}}{G_{\mathrm{CEM\,I}}}\times 100\%$$

$$r = \frac{866-461}{866}\times 100\%$$

$$\boxed{r \approx 46{,}8\,\%}$$

Pour la dernière ligne du DR1, cela correspond à une variation de **−46,8 %**.

### Q2.6

#### Solution

Le ciment retenu réduit de 46,8 % les émissions associées à la quantité de ciment employée dans les parois. On applique la part de 98 % du DT6 au béton de référence et on suppose que l’empreinte des autres constituants reste constante. La réduction de l’empreinte de fabrication du béton s’obtient alors en pondérant la réduction liée au ciment.

$$r_{\text{béton}} \approx 0{,}98\times 46{,}77\,\%$$

$$r_{\text{béton}} \approx 45{,}8\,\%$$

**L’exigence d’au moins 40 % est satisfaite pour le béton des parois moulées dans cette comparaison.**

## Partie 3 — Comment réduire l’énergie consommée par l’éclairage d’un train ?

### Q3.1

#### Solution

On multiplie le nombre d’éclairages de chaque type par leur puissance unitaire. Pour les latéraux, le DT5 fournit une puissance par mètre.

| Ligne du DR2 | Latéraux | Centraux | Seuils de porte |
|---|---:|---:|---:|
| Calcul pour une voiture, en W | $2\times 18\times 8$ | $3\times 25$ | $6\times 5$ |
| Puissance pour une voiture, en W | **288** | **75** | **30** |

### Q3.2

#### Solution

Les six voitures sont comptabilisées. La case des seuils de porte est neutralisée par le DR2.

| Ligne du DR2 | Latéraux | Centraux | Seuils de porte |
|---|---:|---:|---|
| Puissance consommée par l’éclairage du train | **1 728 W** | **450 W** | Négligée |

$$P_{\mathrm{train}} = 6(288+75)\ \mathrm{W}$$

$$\boxed{P_{\mathrm{train}} = 2\,178\ \mathrm{W}}$$

### Q3.3

#### Solution

La puissance imposée dans cette question est de 2,150 kW. La durée journalière de 19 h 45 vaut 19,75 h.

$$E_{\mathrm{plein}} = P\,t$$

$$E_{\mathrm{plein}} = 2{,}150\times 19{,}75\ \mathrm{kWh}$$

$$\boxed{E_{\mathrm{plein}} \approx 42{,}46\ \mathrm{kWh}\text{ par jour}}$$

### Q3.4

#### Solution

On teste d’abord l’ouverture des portes en gare. Si les portes sont fermées, on applique la ligne du tableau correspondant à l’heure.

| Condition du DR3 | Niveau latéral | Niveau central | Niveau des seuils |
|---|---:|---:|---:|
| Train en gare, portes ouvertes | 3 | 3 | 3 |
| Portes fermées, 5 h 30–6 h ou 21 h–1 h 15 le lendemain | **1** | **1** | **0** |
| Portes fermées, 6 h–9 h, 12 h–15 h ou 18 h–21 h | **2** | **2** | **0** |
| Portes fermées, 9 h–12 h ou 15 h–18 h | **3** | **3** | **0** |

Chaque branche d’action revient ensuite au test d’ouverture des portes.

### Q3.5

#### Solution

Le niveau 1 dure 30 min le matin et 4 h 15 le soir en comptant le passage à minuit. Le niveau 2 correspond à trois plages de 3 h et le niveau 3 à deux plages de 3 h. Pour chaque niveau, l’énergie vaut $E_i=P_i\,t_i$ avec la puissance en kW et la durée en heures.

| Ligne du DR4 | Niveau 1 | Niveau 2 | Niveau 3 |
|---|---:|---:|---:|
| Pourcentage de la puissance | 57 % | 76 % | 100 % |
| Puissance absorbée (W) | 1 225,5 | 1 634 | 2 150 |
| Durée (h) | **4,75** | **9** | **6** |
| Énergie consommée (kWh) | **5,821** | **14,706** | **12,900** |

### Q3.6

#### Solution

Sur le cycle horaire du DR4, on additionne les trois consommations.

$$E_{\mathrm{cycle}} = E_1+E_2+E_3$$

$$E_{\mathrm{cycle}} = (5{,}821125+14{,}706+12{,}900)\ \mathrm{kWh}$$

$$\boxed{E_{\mathrm{cycle}} \approx 33{,}43\ \mathrm{kWh}\text{ par jour}}$$

### Q3.7

#### Solution

L’économie journalière se calcule avec les énergies avant arrondi.

$$\Delta E = E_{\mathrm{plein}}-E_{\mathrm{cycle}}$$

$$\boxed{\Delta E \approx 9{,}04\ \mathrm{kWh}\text{ par jour}}$$

$$r = \frac{\Delta E}{E_{\mathrm{plein}}}\times 100\%$$

$$\boxed{r \approx 21{,}3\,\%}$$

**Le cycle circadien réduit la consommation en maintenant une puissance inférieure au maximum pendant certaines plages.** Le gain calculé correspond au programme horaire du DR4. Les remontées temporaires au niveau 3 à l’ouverture des portes peuvent diminuer l’économie réelle.

## Partie 4 — Comment réduire la consommation énergétique des escaliers mécaniques permettant d’accéder aux quais ?

### Q4.1

#### Solution

| Bloc indiqué dans le DR5 | Fonction |
|---|---|
| Coffret d’alimentation électrique et protections | **Alimenter** |
| Variateur de vitesse | **Distribuer** |
| Moteur asynchrone | **Convertir** |
| Réducteur | **Adapter** |
| Transmissions par chaînes | **Transmettre** |

### Q4.2

#### Solution

| Liaison indiquée dans le DR5 | Énergie |
|---|---|
| Variateur → moteur | **Électrique** |
| Moteur → frein mécanique | **Mécanique de rotation** |
| Frein mécanique → réducteur | **Mécanique de rotation** |
| Réducteur → transmissions par chaînes | **Mécanique de rotation** |
| Transmissions par chaînes → marches | **Mécanique de translation** |

### Q4.3

#### Solution

La hauteur $H$ est le côté opposé à l’angle de $30^\circ$ du triangle rectangle. La distance parcourue sur la pente est l’hypoténuse.

$$L_1 = \frac{H}{\sin(30^\circ)}$$

$$\boxed{L_1 = 14{,}8\ \mathrm{m}}$$

On divise la longueur de la partie inclinée par la vitesse de 0,5 m·s⁻¹ pour obtenir la durée de parcours.

$$t = \frac{L_1}{v}$$

$$\boxed{t = 29{,}6\ \mathrm{s}}$$

### Q4.4

#### Solution

Le DT8 indique **30 s** pour l’escalier entre le rez-de-chaussée et le niveau −1. Le résultat de **29,6 s** donne 30 s à la seconde près. Les deux valeurs concordent.

### Q4.5

#### Solution

Les deux plages de pointe du DT4 totalisent 4 h. La puissance moyenne d’un escalier sur ces plages vaut 12 kW.

$$E_{\mathrm{pointe}} = P_{\mathrm{pointe}}\,t_{\mathrm{pointe}}$$

$$E_{\mathrm{pointe}} = 12\times 4\ \mathrm{kWh}$$

$$\boxed{E_{\mathrm{pointe}} = 48\ \mathrm{kWh}\text{ par jour}}$$

### Q4.6

#### Solution

Un escalier absorbe **52 kWh aux heures normales contre 48 kWh aux heures de pointe**, soit **4 kWh de plus** sur la période normale, plus longue. Une détection de présence peut commander une marche à vitesse réduite en l’absence de voyageurs et rétablir la vitesse normale à l’approche d’un usager.

## Partie spécifique — Architecture et construction

## Partie A — Les aménagements permettent-ils d’offrir un confort acoustique adéquat aux voyageurs ?

### QA.1

#### Solution

On peut poser des **panneaux absorbants au plafond**. Ils absorbent davantage d’énergie acoustique à chaque réflexion. Le son décroît plus rapidement après l’émission et les syllabes des annonces se superposent moins.

### QA.2

#### Solution

Le DTS1 donne une surface au sol de 648 m² pour le quai direction Défense et une hauteur de 4 m en coupe. Le calcul prend cette hauteur sur l’ensemble du quai.

$$V = S_{\mathrm{sol}}\,h$$

$$V = 648\times 4\ \mathrm{m^3}$$

$$\boxed{V = 2\,592\ \mathrm{m^3}}$$

### QA.3

#### Solution

À 1 000 Hz, chaque paroi apporte une aire d’absorption égale à sa surface multipliée par son coefficient d’absorption. Le DRS1 donne directement les contributions des voyageurs et du mobilier.

| Élément du DRS1 | Surface (m²) | Coefficient d’absorption | Aire équivalente (m²) |
|---|---:|---:|---:|
| Sol | **648** | 0,03 | **19,44** |
| Murs en béton | 860 | 0,04 | 34,4 |
| Lattes de bois | 248 | 0,95 | **235,6** |
| Verre | 452 | 0,02 | 9,04 |
| Voyageurs | — | — | 55 |
| Mobilier de la gare | — | — | 10 |
| **Total** | | | **363,48** |

$$\boxed{A = 363{,}48\ \mathrm{m^2}}$$

### QA.4

#### Solution

L’aire d’absorption équivalente minimale vaut 25 % de la surface au sol selon le critère de l’énoncé.

$$A_{\min} = 0{,}25\,S_{\mathrm{sol}}$$

$$\boxed{A_{\min} = 162\ \mathrm{m^2}}$$

### QA.5

#### Solution

On utilise la formule de Sabine donnée au DTS2, avec le volume du quai en m³ et l’aire d’absorption équivalente à 1 000 Hz en m².

$$T_r = \frac{0{,}16\,V}{A}$$

$$T_r = \frac{0{,}16\times 2\,592}{363{,}48}\ \mathrm{s}$$

$$\boxed{T_r \approx 1{,}14\ \mathrm{s}}$$

### QA.6

#### Solution

Pour les quais, 1 000 Hz appartient à la bande de 500 à 4 000 Hz du DTS2. Le temps maximal correspondant est de 1,3 s.

$$363{,}48\ \mathrm{m^2} \geq 162\ \mathrm{m^2}$$

$$1{,}14\ \mathrm{s} \leq 1{,}3\ \mathrm{s}$$

**Le quai direction Défense satisfait les deux critères vérifiés à 1 000 Hz.**

## Partie B — Comment assurer la protection des travailleurs contre l’ensevelissement lors des travaux dans la partie enterrée de la gare ?

### QB.1

#### Solution

Le buton reçoit **les actions des appuis aux deux extrémités**, qui transmettent la poussée des terres exercée sur les parois moulées. Leurs composantes axiales, opposées et dirigées vers l’intérieur du buton, le compriment. Son poids propre est également un effort extérieur, vertical. La vérification qui suit porte sur l’effort axial.

### QB.2

#### Solution

Chaque buton est une pièce longue sollicitée en compression. Il risque le **flambement**, une instabilité qui se manifeste par une déformation latérale de la pièce sous effort axial.

### QB.3

#### Solution

La section d’acier est une couronne circulaire, de diamètre extérieur 1,676 m et de diamètre intérieur 1,631 m.

$$A = \frac{\pi}{4}\left(D_{\mathrm{ext}}^2-D_{\mathrm{int}}^2\right)$$

$$A = \frac{\pi}{4}\left(1{,}676^2-1{,}631^2\right)\ \mathrm{m^2}$$

$$\boxed{A \approx 0{,}117\ \mathrm{m^2}}$$

### QB.4

#### Solution

On prend la valeur absolue de l’effort normal de compression à l’ELU et l’aire de section imposée. Un MN par m² correspond à un MPa.

$$|\sigma| = \frac{|N_u|}{A}$$

$$|\sigma| = \frac{13{,}095}{0{,}117}\ \mathrm{MPa}$$

Le quotient vaut environ 111,923 MPa. On l’arrondit au MPa supérieur.

$$\boxed{|\sigma| \approx 112\ \mathrm{MPa}}$$

### QB.5

#### Solution

Le coefficient demandé est le rapport de la limite élastique à la valeur absolue de la contrainte de compression.

$$s = \frac{f_y}{|\sigma|}$$

$$s \approx \frac{440}{112}$$

$$\boxed{s \approx 3{,}93}$$

**La contrainte normale est inférieure à la limite élastique dans le modèle de compression axiale.**

### QB.6

#### Solution

En élasticité linéaire, la loi de Hooke relie les valeurs algébriques de la contrainte et de la déformation.

$$\boxed{\sigma_{\mathrm{ser}} = E\,\varepsilon}$$

L’allongement relatif est la variation de longueur rapportée à la longueur initiale.

$$\boxed{\varepsilon = \frac{\Delta L}{L}}$$

La contrainte et la variation de longueur sont négatives en compression.

### QB.7

#### Solution

À l’ELS, 90 MPa est la valeur absolue de la contrainte de compression. La valeur algébrique est −90 MPa.

$$\varepsilon = \frac{-90}{210\,000}$$

$$\boxed{\varepsilon \approx -4{,}29\times 10^{-4}}$$

On utilise la longueur initiale de 25 000 mm pour obtenir la variation en millimètres.

$$\Delta L = \varepsilon L$$

$$\boxed{\Delta L \approx -10{,}7\ \mathrm{mm}}$$

Le **raccourcissement est de 10,7 mm**. On l’applique à la longueur initiale pour déterminer la longueur sous l’effort normal.

$$L_{\text{chargé}} = L+\Delta L$$

$$\boxed{L_{\text{chargé}} \approx 24{,}9893\ \mathrm{m}}$$

### QB.8

#### Solution

La contrainte de compression à l’ELU représente environ un quart de la limite élastique. Le raccourcissement calculé à l’ELS est d’environ 10,7 mm. **Le calcul valide la résistance de la section en compression simple.** La sécurité des travailleurs reste conditionnée à la vérification du flambement des butons et de la stabilité de l’ensemble parois-butons en phase de travaux.

## Bilan

Le trajet Pont de Sèvres → Noisy-Champs sur la ligne 15 Sud émet environ 43,3 % de moins que le trajet actuel métro + RER. Le changement de ciment réduit d’environ 46,8 % les émissions liées au ciment des parois. Le programme d’éclairage étudié économise environ 9,04 kWh par jour et par train. Le quai direction Défense satisfait les critères acoustiques vérifiés à 1 000 Hz. La vérification du buton porte sur la compression axiale, avec un coefficient de sécurité de 3,93 par rapport à la limite élastique.
