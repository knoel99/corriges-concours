# Bac technologique STI2D — Bac STI2D AC 2024 Polynésie - Complexe International Multisports et Escalade CIME 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1a7c2ab37b9a472b38127382a944b15aff79c896#diff-b70633e44e9505195e525d166b46b11b115d711b2f4120a80f382cda6daebbb6) |

## Présentation du sujet

L’épreuve de spécialité Ingénierie, innovation et développement durable, enseignement spécifique Architecture et construction, dure 4 heures. Les deux parties sont obligatoires et se traitent sur des copies séparées. La partie commune (12 points) étudie le transport d’une délégation, un poteau porteur, le renouvellement d’air, le plancher lumineux et le réseau du CIME. La partie spécifique (8 points) traite de l’isolation thermique et de l’impact carbone, du risque de condensation et de l’accessibilité d’un vestiaire.

## Partie commune (12 points)

## Partie 1 — Comment le projet du complexe sportif « CIME » s’inscrit-il dans une démarche de développement durable ?

### Q1.1

#### Solution

- **Environnement** — L’approvisionnement en circuits courts réduit les distances de transport des matériaux et les émissions associées.
- **Société** — L’aire multisports et les aménagements accessibles développent la pratique du handisport. Les tribunes comprennent notamment 50 places adaptées aux personnes à mobilité réduite.
- **Économie** — L’accueil de stages et de compétitions soutient l’activité locale, notamment l’hébergement et la restauration.

### Q1.2

#### Solution

Pour un véhicule, la consommation sur le trajet est le produit de la consommation pour 100 km par $d/(100\,\mathrm{km})$. Pour $d=186\,\mathrm{km}$, on obtient **56,73 L de gazole par car** et **38,688 kWh d’électricité par van**.

### Q1.3

#### Solution

Le nombre de véhicules s’obtient en divisant 91 par le nombre de places puis en arrondissant à l’entier supérieur. Il faut **2 cars** de 61 places ou **13 vans** de 7 places.

Le coût est le produit du nombre de véhicules, de la consommation unitaire sur le trajet et du prix unitaire de l’énergie.

$$C_{\mathrm{cars}}=2\times56{,}73\times1{,}90$$

$$\boxed{C_{\mathrm{cars}}\simeq215{,}57\ \text{euros}}$$

$$C_{\mathrm{vans}}=13\times38{,}688\times0{,}2062$$

$$\boxed{C_{\mathrm{vans}}\simeq103{,}71\ \text{euros}}$$

### Q1.4

#### Solution

En notant $c_{\mathrm{gazole}}$ la consommation en litres par kilomètre, $e_{\mathrm{gazole}}$ le contenu énergétique d’un litre et $\eta_{\mathrm{raff}}$ le rendement de raffinage, l’énergie primaire par kilomètre du car est donnée par

$$e_{\mathrm{p,car}}=\frac{c_{\mathrm{gazole}}e_{\mathrm{gazole}}}{\eta_{\mathrm{raff}}}$$

$$e_{\mathrm{p,car}}=\frac{0{,}305\times9{,}82}{0{,}94}\ \mathrm{kWh_{ep}\,km^{-1}}$$

$$\boxed{e_{\mathrm{p,car}}\simeq3{,}19\ \mathrm{kWh_{ep}\,km^{-1}}}$$

On divise la consommation des véhicules par le nombre de passagers qu’ils transportent.

| Remplissage | Car(s), en kWhₑₚ par passager et par km | Van(s), en kWhₑₚ par passager et par km |
|---|---:|---:|
| Véhicule plein | $3{,}1863/61\simeq0{,}0522$ | $0{,}71/7\simeq0{,}101$ |
| Moyenne pour les 91 personnes, avec 2 cars ou 13 vans | $2\times3{,}1863/91\simeq0{,}0700$ | $13\times0{,}71/91\simeq0{,}101$ |

### Q1.5

#### Solution

Avec $n$ véhicules, la consommation du trajet est $E_{\mathrm p}=n\,d\,e_{\mathrm p}$. En conservant les valeurs intermédiaires avant arrondi, on obtient

$$\boxed{E_{\mathrm{p,cars}}\simeq1\,185{,}3\ \mathrm{kWh_{ep}}}$$

$$\boxed{E_{\mathrm{p,vans}}=1\,716{,}78\ \mathrm{kWh_{ep}}}$$

### Q1.6

#### Solution

En phase d’utilisation, les deux cars émettent environ **524 kg éq. CO₂**. On multiplie le facteur de 1 409 g éq. CO₂/km du tableau par 186 km et par 2. Les vans ont un bilan de **0 kg éq. CO₂ sur cette phase**, d’après les données du sujet.

**Les vans électriques sont les moins chers et émettent le moins de GES en phase d’utilisation. Les cars consomment moins d’énergie primaire sur le trajet.** Le choix des vans se justifie si l’on privilégie le coût et les émissions directes. Un trajet principal en train avec une navette mutualisée, un meilleur remplissage des véhicules ou une réduction de la distance parcourue peuvent réduire les impacts du transport.

## Partie 2 — Comment choisir, dans une démarche d’éco-conception, les matériaux afin de réduire l’impact environnemental de la construction du bâtiment « CIME » ?

### Q2.1

#### Solution

D’après le DT2, le pin massif permet de réaliser des poteaux de 7 m au maximum, tandis que le pin lamellé collé permet d’atteindre 45 m. **Le lamellé collé permet de réaliser le poteau de 12 m d’un seul tenant.**

### Q2.2

#### Solution

Le volume se calcule par $V=SL$ avec la section en mètres carrés et $L=12\,\mathrm m$. La masse se calcule par $m=\rho V$.

| Matériau | Section (m²) | Volume (m³) | Masse (kg) |
|---|---:|---:|---:|
| Bois lamellé collé | 0,120 | **1,44** | **619,2** |
| Acier de construction | 0,008 | **0,096** | **753,6** |
| Béton armé ultra haute performance | 0,160 | **1,92** | **4 800** |

### Q2.3

#### Solution

La compression est maximale au pied du poteau. Elle résulte de la charge verticale appliquée $F=19\,600\,\mathrm N$ (figure 3) et du poids propre $mg$. Avec $g=9{,}81\,\mathrm{N\,kg^{-1}}$, on applique

$$\sigma=\frac{F+mg}{S}$$

La section $S$ est exprimée en millimètres carrés pour obtenir la contrainte en MPa.

| Matériau | Poids propre (N) | Effort au pied (N) | Contrainte (MPa) |
|---|---:|---:|---:|
| Bois lamellé collé | 6 074 | 25 674 | **0,214** |
| Acier de construction | 7 393 | 26 993 | **3,37** |
| Béton armé ultra haute performance | 47 088 | 66 688 | **0,417** |

### Q2.4

#### Solution

Avec le coefficient de sécurité de 2, la condition est $\sigma\leq\sigma_{\mathrm{adm}}$. La contrainte admissible se calcule par

$$\sigma_{\mathrm{adm}}=\frac{R_{\mathrm e}}{2}$$

| Matériau | Contrainte de l’étude (MPa) | Contrainte admissible (MPa) | Compression vérifiée |
|---|---:|---:|:---:|
| Bois lamellé collé | 0,214 | 16 | Oui |
| Acier de construction | 3,37 | 147,5 | Oui |
| Béton armé ultra haute performance | 0,417 | 30 | Oui |

**Les trois solutions satisfont le critère de résistance en compression du modèle.** La masse, l’impact carbone, le prix et la mise en œuvre comptent aussi dans le choix du poteau.

### Q2.5

#### Solution

On privilégie la masse la plus faible, la contrainte admissible la plus élevée pour la performance mécanique et le bilan carbone par tonne le plus faible (DR1). Le classement du DR2 donne les points suivants.

| Matériau | Masse | Performances mécaniques | Bilan carbone | Total |
|---|---:|---:|---:|---:|
| Bois lamellé collé | 3 | 1 | 3 | **7** |
| Acier de construction | 2 | 3 | 1 | **6** |
| Béton armé ultra haute performance | 1 | 2 | 2 | **5** |

### Q2.6

#### Solution

**Le bois lamellé collé est le meilleur compromis parmi les trois solutions.** Il obtient le meilleur score, donne le poteau le plus léger et présente le bilan carbone le plus bas d’après le DR1. Sa contrainte de service de 0,214 MPa est largement inférieure aux 16 MPa admissibles.

## Partie 3 — Comment assurer efficacement le renouvellement d’air dans le bâtiment « CIME » ?

### Q3.1

#### Solution

Le débit total est la somme des débits pour les sportifs et les spectateurs.

$$q_v=25\,n_{\mathrm{sportifs}}+18\,n_{\mathrm{spectateurs}}$$

On inclut les joueurs et les remplaçants des deux équipes de basket ou de handball. On retient la configuration à quatre joueurs pour le tennis, comme sur le DR3.

| Sport | Sportifs | Débit sportifs (m³/h) | Spectateurs | Débit spectateurs (m³/h) | Débit total (m³/h) |
|---|---:|---:|---:|---:|---:|
| Tennis | 4 au maximum | 100 | 500 | 9 000 | 9 100 |
| Basket | 34 | 850 | 500 | 9 000 | 9 850 |
| Handball | 28 | 700 | 500 | 9 000 | 9 700 |
| Escalade | 4 | 100 | 3 000 | 54 000 | **54 100** |

Le DT3 laisse implicite le fait que les effectifs de basket et de handball sont par équipe. Si ses nombres sont reportés comme des effectifs totaux, on compte 17 sportifs au basket et 14 au handball. Les débits pour les sportifs sont alors de 425 et 350 m³/h, pour des totaux de 9 425 et 9 350 m³/h. **Le dimensionnement retient dans les deux cas 54 100 m³/h**, pour la compétition d’escalade.

### Q3.2

#### Solution

Le SIE20 a le débit nominal unitaire maximal du DT4, soit 20 000 m³/h. Deux caissons peuvent fournir au plus 40 000 m³/h. Pour atteindre 60 000 m³/h, il faut **trois caissons SIE20 en parallèle**, chacun parcouru par un tiers du débit total.

### Q3.3

#### Solution

La section de passage est $S=2{,}550\times0{,}935\,\mathrm{m^2}$. La vitesse moyenne dans un caisson se calcule en divisant son débit, converti en mètres cubes par seconde, par sa section interne.

$$v=\frac{q_v}{S}$$

$$v=\frac{20\,000/3\,600}{2{,}550\times0{,}935}\ \mathrm{m\,s^{-1}}$$

$$\boxed{v\simeq2{,}33\ \mathrm{m\,s^{-1}}}$$

Cette vitesse est inférieure aux 4 m/s indiqués pour une salle de sport dans le DT5. **Le critère de vitesse lié à la gêne sonore est respecté.**

### Q3.4

#### Solution

**Le filtre A7 est retenu.** Ses dimensions de face (2 550 × 935 mm) correspondent à celles du caisson. Son débit nominal de 22 500 m³/h couvre les 20 000 m³/h par caisson et sa perte de charge initiale de 85 Pa est inférieure au maximum de 100 Pa.

Sa classe PM2,5, au sens des seuils donnés par le DT6, couvre la fraction des particules de magnésie située entre 2,5 et 10 µm. Le filtre A5, classé PM10, présente un seuil de filtration de 10 µm selon le DT6. Pour le filtre UF7 de classe PM1, la perte de charge indiquée est de 120 Pa.

### Q3.5

#### Solution

La CTA réversible assure le renouvellement de l’air, le chauffage et le rafraîchissement. **Les trois caissons SIE20 équipés de filtres A7** assurent un débit nominal de 60 000 m³/h avec la marge demandée sur les 54 100 m³/h du cas le plus chargé. La vitesse dans chaque caisson satisfait le critère acoustique du DT5 et la filtration PM2,5 respecte le seuil de perte de charge initiale.

## Partie 4 — Comment matérialiser sur l’aire multisports du bâtiment « CIME » un marquage au sol adapté au handisport ?

### Q4.1

#### Solution

**Le plancher lumineux affiche uniquement les lignes du sport choisi.** Les tracés des autres disciplines s’éteignent, ce qui rend l’aire de jeu plus lisible pour les sportifs et les spectateurs. Le plancher diffuse la lumière des DEL sans éblouir les joueurs.

### Q4.2

#### Solution

Pour une longueur installée $L$ en mètres, le DT7 donne 320 DEL par mètre et des rubans de 5 m découpables. Les lois de calcul sont

$$N_{\mathrm{DEL}}=320L$$

$$N_{\mathrm{rubans}}=\left\lceil\frac{L}{5}\right\rceil$$

$$P=8L$$

$$N_{\mathrm{blocs}}=\left\lceil\frac{P}{400}\right\rceil$$

La notation $\lceil x\rceil$ désigne le plus petit entier supérieur ou égal à $x$. La puissance en watts repose sur la longueur réellement posée.

| Aire de jeu | Longueur (m) | Nombre de DEL | Rubans de 5 m | Puissance (W) | Blocs 24 V / 400 W |
|---|---:|---:|---:|---:|---:|
| Foot fauteuil électrique | 156 | **49 920** | **32** | **1 248** | **4** |
| Basket fauteuil | 258 | **82 560** | **52** | **2 064** | **6** |
| Hand fauteuil | 217 | **69 440** | **44** | **1 736** | **5** |
| Tennis fauteuil | 147 | **47 040** | **30** | **1 176** | **3** |

### Q4.3

#### Solution

Dans le DT10, la résistance de rappel R1 relie la sortie Stop au +5 V. Le bouton la relie à la masse quand il est fermé.

| État de BP Stop | État du contact | $V_{\mathrm{Stop}}$ | $\mathrm{NL}_{\mathrm{Stop}}$ |
|---|---|---:|---:|
| Relâché | Ouvert | **5 V** | **1** |
| Appuyé | Fermé | **0 V** | **0** |

### Q4.4

#### Solution

**Programme principal.** Après l’extinction initiale des rubans, l’affectation de 0 à `X` et l’autorisation des interruptions, le losange de la boucle infinie conduit au test `X = 0 ?`. La branche « non » de ce test revient à la boucle infinie. La branche « oui » conduit au test Foot, puis les réponses « non » enchaînent les tests ci-dessous.

| Losange | Branche « oui » | Branche « non » |
|---|---|---|
| BP Foot appuyé ? | Allumer le voyant Foot, allumer les rubans Foot fauteuil, affecter 1 à `X` | Tester BP Basket |
| BP Basket appuyé ? | Allumer le voyant Basket, allumer les rubans Basket fauteuil, affecter 1 à `X` | Tester BP Hand |
| BP Hand appuyé ? | Allumer le voyant Hand, allumer les rubans Hand fauteuil, affecter 1 à `X` | Tester BP Tennis |
| BP Tennis appuyé ? | Allumer le voyant Tennis, allumer les rubans Tennis fauteuil, affecter 1 à `X` | Revenir au test `X = 0 ?` |

Chaque branche d’activation revient au test `X = 0 ?` après l’affectation. Ainsi, un seul tracé reste actif jusqu’à l’interruption.

**Programme d’interruption.** À l’appui sur BP Stop, éteindre tous les voyants, éteindre les rubans de toutes les aires, affecter 0 à `X`, puis revenir au programme principal.

### Q4.5

#### Solution

On peut **diminuer la puissance par mètre** des rubans à visibilité de marquage suffisante. La puissance totale du tracé diminue, ce qui peut permettre d’utiliser moins de blocs de 400 W. Un **écran tactile** proposant les quatre sports et une commande d’arrêt peut piloter le plancher lumineux.

## Partie 5 — Comment le réseau informatique contribue-t-il au fonctionnement des différents systèmes pluri technologiques du bâtiment « CIME » ?

### Q5.1

#### Solution

Les six équipements reçoivent des adresses distinctes dans le sous-réseau `172.16.3.0/24`, toutes avec le masque `255.255.255.0`. Une affectation possible est la suivante.

| Équipement | Adresse IPv4 |
|---|---|
| Automate de traitement de l’air | `172.16.3.1` |
| Automate de chauffage | `172.16.3.2` |
| Automate du plancher lumineux | `172.16.3.3` |
| Automate d’éclairage | `172.16.3.4` |
| Automate de contrôle d’accès | `172.16.3.5` |
| Console de supervision des automates | `172.16.3.6` |

### Q5.2

#### Solution

Un masque `/24` laisse 8 bits pour la partie hôte et donc $2^8$ adresses. On réserve `172.16.3.0` pour le réseau et `172.16.3.255` pour la diffusion. Après les six attributions précédentes, le nombre d’adresses disponibles est

$$\boxed{N_{\mathrm{libres}}=2^8-2-6}$$

Il reste **248 adresses utilisables**, de `172.16.3.7` à `172.16.3.254` pour le plan proposé.

### Q5.3

#### Solution

La caméra de l’accueil du sous-réseau sécurité a pour adresse `172.16.2.1/24` d’après le DT12. On met les 8 bits hôte à zéro pour le réseau et à un pour la diffusion. **L’adresse réseau est `172.16.2.0` et l’adresse de diffusion est `172.16.2.255`.**

### Q5.4

#### Solution

Le type ICMP `08` (offset `0x0022`) indique la requête émise par le portable vers l’imprimante. On lit donc les champs source du DT13.

- **Adresse MAC source** (6 octets, offsets `0x0006` à `0x000B`) — `54:BF:64:87:72:97`.
- **Adresse IPv4 source en hexadécimal** (offsets `0x001A` à `0x001D`) — `AC 10 01 0A`. Les quatre octets valent respectivement $10\times16+12$, 16, 1 et 10 en décimal, d’où **`172.16.1.10`**.

### Q5.5

#### Solution

Selon le rapport d’expertise, les équipements partagent le segment Ethernet et aucun équipement n’assure le routage. Deux équipements de cette matrice peuvent alors communiquer en IPv4 s’ils appartiennent au même sous-réseau `/24`.

| DR6 | Ordinateur - Accueil | Console de supervision vidéo | Console de supervision des automates |
|---|:---:|:---:|:---:|
| Imprimante | **OUI** | NON | NON |
| Serveur de stockage vidéo | NON | **OUI** | NON |
| Automate dédié à l’éclairage | NON | NON | **OUI** |

## Partie spécifique (8 points)

## Partie A — Quels matériaux choisir pour respecter la Réglementation Environnementale (RE 2020) ?

### QA.1

#### Solution

La résistance thermique surfacique d’une couche homogène d’épaisseur $e$ en mètres et de conductivité thermique $\lambda$ se calcule par

$$R=\frac{e}{\lambda}$$

Les épaisseurs de laine de roche du DTS1 sont 100 mm et 80 mm. Le DRS1 les regroupe sur une ligne. Les résistances superficielles $R_{\mathrm{se}}$ et $R_{\mathrm{si}}$ sont données.

| Constituant du DRS1 | Épaisseur (m) | $\lambda$ (W·m⁻¹·K⁻¹) | $R$ (m²·K·W⁻¹) |
|---|---:|---:|---:|
| Surface extérieure | — | — | 0,04 |
| Laine de roche (deux couches) | 0,180 | 0,034 | **5,294** |
| OSB | 0,010 | 0,144 | **0,0694** |
| Pin | 0,010 | 0,13 | **0,0769** |
| Surface intérieure | — | — | 0,13 |

Les deux couches de laine de roche valent individuellement environ 2,94 et 2,35 m²·K·W⁻¹. Le DTS1 prescrit de négliger le pare-vapeur, le pare-pluie, la lame d’air ventilée et le bardage pour ce calcul.

### QA.2

#### Solution

Les couches traversées successivement et les résistances superficielles s’ajoutent.

$$R_{\mathrm{paroi}}=R_{\mathrm{se}}+R_{\mathrm{laine}}+R_{\mathrm{OSB}}+R_{\mathrm{pin}}+R_{\mathrm{si}}$$

$$R_{\mathrm{paroi}}=0{,}04+\frac{0{,}180}{0{,}034}+\frac{0{,}010}{0{,}144}+\frac{0{,}010}{0{,}13}+0{,}13$$

$$\boxed{R_{\mathrm{paroi}}\simeq5{,}61\ \mathrm{m^2\,K\,W^{-1}}}$$

### QA.3

#### Solution

La valeur obtenue est inférieure au minimum simulé de 6,66 m²·K·W⁻¹. **Il manque environ 1,05 m²·K·W⁻¹.** On peut augmenter l’épaisseur de laine de roche, ajouter une couche isolante ou choisir un isolant de conductivité thermique plus faible à épaisseur égale.

### QA.4

#### Solution

On reprend la valeur de départ de 5,62 m²·K·W⁻¹ fixée pour la suite et l’épaisseur initiale totale de laine de roche $e_0=180\,\mathrm{mm}$. La différence de résistance doit être compensée par une épaisseur supplémentaire de laine de roche.

$$\Delta R=R_{\min}-R_{\mathrm{paroi,0}}$$

$$\Delta R=1{,}04\ \mathrm{m^2\,K\,W^{-1}}$$

$$\Delta e=\lambda_{\mathrm{laine}}\Delta R$$

$$\Delta e=35{,}36\ \mathrm{mm}$$

$$e_{\min}=e_0+\Delta e$$

$$\boxed{e_{\min}=215{,}36\ \mathrm{mm}}$$

**Il faut donc au moins 216 mm** d’isolant si l’épaisseur totale est choisie au millimètre entier. Deux couches de 110 mm satisfont également le critère.

### QA.5

#### Solution

L’indicateur **$I_{\mathrm{c\,construction}}$** mesure l’impact sur le changement climatique des contributions **composants** et **chantier**. Il intègre par analyse du cycle de vie les émissions de gaz à effet de serre associées aux produits de construction, aux équipements et à leur mise en œuvre. Il s’exprime en kg éq. CO₂ par mètre carré de surface de référence.

### QA.6

#### Solution

Le DTS3 donne **43 kg éq. CO₂ par unité fonctionnelle** pour la laine de roche. La laine de bois présente un bilan de **−4 kg éq. CO₂ par unité fonctionnelle**. Sa conductivité est de 0,038 W·m⁻¹·K⁻¹. Avec 250 mm de laine de bois, limite fixée par le sujet, la résistance de l’isolant est

$$R_{\mathrm{laine\ de\ bois}}=\frac{0{,}250}{0{,}038}$$

$$R_{\mathrm{laine\ de\ bois}}\simeq6{,}58\ \mathrm{m^2\,K\,W^{-1}}$$

Pour retrouver la résistance minimale de l’isolant, on divise l’épaisseur minimale de laine de roche calculée en QA.4 par sa conductivité.

$$R_{\mathrm{isolant,min}}=\frac{0{,}21536}{0{,}034}\simeq6{,}334\ \mathrm{m^2\,K\,W^{-1}}$$

La résistance des 250 mm de laine de bois dépasse ce minimum et même les 6,47 m²·K·W⁻¹ de 220 mm de laine de roche. **La laine de bois convient donc sur les critères thermique et carbone étudiés ici.**

### QA.7

#### Solution

Avec cette épaisseur de laine de bois, **la paroi atteint environ 6,90 m²·K·W⁻¹**, au-dessus des 6,66 m²·K·W⁻¹ visés. Ce niveau d’isolation limite les déperditions du mur. Le bilan carbone de l’isolant améliore la contribution des composants à l’$I_{\mathrm{c\,construction}}$ au regard du DTS3. Ces deux résultats contribuent à la validation, qui se vérifie à l’échelle du bâtiment et sur l’ensemble des indicateurs.

## Partie B — Comment limiter la condensation dans une paroi ?

### QB.1

#### Solution

Chez les occupants, une humidité excessive dégrade le confort et favorise la prolifération de moisissures pouvant provoquer des irritations ou aggraver des troubles respiratoires. Dans l’ouvrage, la condensation peut altérer les revêtements, favoriser la corrosion, dégrader le bois et réduire la performance d’un isolant humidifié.

### QB.2

#### Solution

Sur le DRS2, monter verticalement depuis 18 °C jusqu’à la courbe d’humidité relative 50 %. Depuis l’intersection, aller horizontalement vers la courbe de saturation à 100 %, à teneur en vapeur d’eau constante. Redescendre à la verticale sur l’axe des températures.

**La température de rosée lue est d’environ 7 à 8 °C.**

### QB.3

#### Solution

Sur le DRS3, tracer l’horizontale à environ 7 à 8 °C et la projeter sur l’axe des épaisseurs à partir de son intersection avec le profil thermique. Elle rencontre **la couche extérieure de laine de roche (couche 5), près de l’OSB**. Cette position correspond au franchissement de la température de rosée de l’air intérieur dans le modèle graphique du sujet.

### QB.4

#### Solution

Si de la vapeur atteint une zone assez froide de l’isolant, elle peut s’y condenser. L’isolant humide perd de son efficacité et l’eau peut dégrader les matériaux voisins. **On pose un pare-vapeur continu du côté chaud, entre la finition intérieure en pin et la première couche d’isolant**, comme au DTS1. Les recouvrements, les jonctions et les traversées doivent être étanches pour limiter le transfert de vapeur.

### QB.5

#### Solution

Le paramètre du DTS3 est le **facteur de résistance à la diffusion de vapeur d’eau $\mu$**. Plus il est élevé, plus le matériau freine la diffusion, à épaisseur égale.

1. **Résistance thermique** — À 250 mm, les six matériaux peuvent atteindre la résistance minimale de l’isolant calculée en QA.6. Même les laines de bois et de chanvre, qui ont la conductivité la plus élevée du tableau, atteignent 6,58 m²·K·W⁻¹. Avec le seuil non arrondi de la QA.6, l’épaisseur minimale de polyuréthane vaut $0{,}021\times(0{,}21536/0{,}034)\ \mathrm{m}$, soit environ 133,016 mm. Au millimètre entier supérieur, il faut donc **134 mm de polyuréthane** ou **184 mm de polystyrène expansé**.
2. **Diffusion de vapeur** — Le polyuréthane et le polystyrène expansé sont les deux isolants du tableau à $\mu>200$. Les autres ont un $\mu$ de 1 ou 2.
3. **Bilan carbone** — Entre ces deux options, le polyuréthane présente le bilan le plus faible, soit 16 kg éq. CO₂ par unité fonctionnelle contre 22.

**Le polyuréthane répond le mieux à cet ordre de critères.**

## Partie C — La règlementation pour l’accessibilité des personnes à mobilité réduite (PMR) est-elle respectée ?

### QC.1

#### Solution

Le DTS4 donne les dimensions de passage et de demi-tour pour le cabinet d’aisance. On les utilise ici comme repères pour l’accès au vestiaire et la circulation en fauteuil.

- Le DRS4 indique un passage d’entrée de **84,5 cm**, inférieur aux **90 cm** de passage pour fauteuil retenus par le DTS4.
- Les douches en place mesurent **1,00 m × 1,00 m** en plan. Le DTS4 impose **1,20 m × 0,90 m** au minimum au sol. Il manque donc un côté d’au moins 1,20 m.

### QC.2

#### Solution

Sur la page du plan en taille d’origine, la cote réelle de 600 cm mesure environ 19,8 cm. L’échelle est le rapport de la longueur sur le plan à la longueur réelle, dans la même unité.

$$\frac{L_{\mathrm{plan}}}{L_{\text{réel}}}\simeq\frac{19{,}8}{600}$$

**L’échelle est voisine de 1:30.**

On conserve la bande de douches de 1,00 m de profondeur et le dégagement de 1,50 m de large à côté. Le côté de 1,20 m se place donc dans la longueur de 3 m. Deux douches demandent au moins 2,40 m, trois demanderaient 3,60 m. **Deux douches sont réalisables dans la bande existante.**

Si l’on impose seulement la longueur de 3 m, trois douches de 0,90 m de façade et de 1,20 m de profondeur occupent 2,70 m hors cloisons. Le dégagement en face des douches se réduit alors à 1,30 m sur les 2,50 m de largeur du vestiaire. On retient deux douches pour pouvoir y inscrire le cercle de demi-tour de 1,50 m.

### QC.3

#### Solution

Sur le DRS4, **remplacer les trois douches par deux douches de 1,20 m × 1,00 m utiles**, le côté de 1,20 m disposé parallèlement à la cote de 3,00 m. Prévoir une hauteur libre d’au moins 1,80 m. Les 0,60 m restants sur la longueur permettent d’implanter les cloisons et de garder du dégagement.

Élargir à **1,00 m de passage utile** la porte d’entrée en conservant son ouverture vers l’extérieur. Fermer les douches par des rideaux pour éviter tout débattement dans le passage. Adosser les deux bancs aux murs opposés dans la zone des casiers, en retirant les casiers nécessaires pour libérer l’allée centrale. Placer un **cercle de manœuvre de 1,50 m de diamètre** dans le dégagement libre en face des douches. Au 1:30, chaque douche mesure environ 4,0 cm × 3,3 cm sur le dessin, et le cercle de manœuvre a un diamètre de 5,0 cm.

Croquis de la zone des douches du DRS4, vu de dessus.

```text
                              Vers les casiers
                                    ↑
┌─────────────────────┐                       │
│ Reste de la bande   │ Dégagement libre      │
│ cloisons comprises  │ largeur 1,50 m        │
├─────────────────────┤                       │
│ Douche 2              accès douche 2        │
│ 1,20 m × 1,00 m     │ cercle Ø 1,50 m       │
├─────────────────────┤                       │
│ Douche 1              accès douche 1          ← entrée
│ 1,20 m × 1,00 m     │                       │   passage 1,00 m
└─────────────────────┴───────────────────────┘
```

## Bilan

Le bois lamellé collé satisfait la vérification mécanique du poteau et offre le meilleur compromis sur les critères du DR2. Le dimensionnement de la ventilation couvre le cas de la compétition d’escalade. Le plancher lumineux sélectionne un tracé à la fois et le réseau permet les communications à l’intérieur de chaque sous-réseau dans la configuration expertisée. L’adaptation du bâtiment passe aussi par le renforcement de l’isolation, la maîtrise de la vapeur d’eau et la reprise des accès du vestiaire.
