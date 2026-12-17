# Bac technologique STI2D — Bac STI2D 2024 - Architecture et Construction - Téléo 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/d6e8b07ab7d2e3fb1f85406602fb70684a8a1752#diff-f67ca41af5f2eee46f86d5522d1f7ce6850624189a48b82667e6546fc5a71df3) |

## Présentation du sujet

L’épreuve d’Ingénierie, innovation et développement durable dure quatre heures. Elle étudie Téléo, le téléphérique urbain de Toulouse qui relie l’Université Paul Sabatier (UPS) à l’Oncopole en passant par le CHU de Rangueil. La partie commune (12 points, 2 h 30 indicatives) porte sur la mobilité, l’entraînement du câble, l’accessibilité, la vidéoprotection et la ventilation des cabines. La partie spécifique Architecture et Construction (8 points, 1 h 30 indicative) étudie l’éclairage du local vigie, les performances thermiques du garage-atelier et la traverse de toiture.

## Partie 1 — Le téléphérique de Toulouse Téléo est-il une solution de mobilité urbaine durable et environnementale ?

### Q1.1

#### Solution

En 2019, **la voiture** est le mode majoritaire en France métropolitaine avec **63 % des déplacements**. De 2008 à 2019, sa part passe de 65 % à 63 %, soit une baisse de **2 points de pourcentage**. La part des transports en commun passe de 8 % à 9 %, soit une hausse de **1 point de pourcentage** (DT2).

### Q1.2

#### Solution

Le DT1 demande **1 500 voyageurs par heure et par sens**, avec la possibilité d’atteindre **2 000 voyageurs par heure et par sens** par ajout de cabines. Le même bloc fixe une vitesse maximale possible de **7,5 m/s** sur les **3 km** de parcours.

La circulation continue permet d’espacer régulièrement les départs et d’augmenter le débit en ajoutant des cabines. Le **tricâble 3S** atteint, d’après le DT3, 4 500 voyageurs par heure et par sens, 35 places par cabine, 7,5 m/s et 3 000 m de longueur de câble. La capacité par cabine est compatible avec les 34 places du projet. Dans le comparatif, seul le 3S présente une longueur de 3 km.

### Q1.3

#### Solution

À la vitesse indiquée, le temps de trajet est la durée de déplacement augmentée de l’arrêt au CHU.

$$t_{\text{Téléo}}=\frac{d}{v}+t_{\text{arrêt}}$$

$$t_{\text{Téléo}}=\frac{3\,000\,\mathrm{m}}{7{,}5\,\mathrm{m\,s^{-1}}}+20\,\mathrm{s}$$

On obtient **420 s, soit 7 min**. Le téléphérique fait gagner **7 min en temps normal** (14 min moins 7 min) et **21 min en heure de pointe** (28 min moins 7 min).

### Q1.4

#### Solution

Le DT4 donne 300 g de CO₂ par kilomètre et par passager pour la voiture et 10 g pour le téléphérique, à unité identique.

$$\frac{e_{\mathrm{voiture}}}{e_{\text{Téléo}}}=\frac{300}{10}$$

**Le rapport vaut 30**, en accord avec l’annonce de Tisséo au DT5, interprétée sur l’indicateur d’émissions du DT4.

### Q1.5

#### Solution

Téléo dessert **les trois pôles UPS, CHU et Oncopole**. Son tracé de 3 km et son temps de parcours calculé de 7 min en font une alternative à la voiture, surtout aux heures où le réseau routier est saturé. L’installation est électrique et, selon le DT4, **ses émissions de CO₂ par voyageur-kilomètre sont trente fois plus faibles** que celles de la voiture.

## Partie 2 — Quelles solutions mettre en œuvre pour optimiser la consommation énergétique du téléphérique ?

### Q2.1

#### Solution

Le système principal comprend **deux moteurs**, M1 et M2, et **trois poulies** en contact avec le câble tracteur. **Deux poulies peuvent être motrices**, chacune entraînée par son moteur. La troisième dévie le câble et permet d’en contrôler la tension (DT6).

### Q2.2

#### Solution

Les quatre cartouches du DR1 se complètent de gauche à droite comme suit.

| Cartouche | Nature du flux | Emplacement |
|---|---|---|
| 1 | Énergie électrique | Entrée du variateur dans les deux systèmes |
| 2 | Énergie électrique modulée | Du variateur au moteur dans les deux systèmes |
| 3 | Énergie mécanique de rotation | Du moteur asynchrone au réducteur, système 1 |
| 4 | Énergie mécanique de rotation adaptée | Sortie du réducteur, système 1, et sortie directe du moteur brushless, système 2 |

### Q2.3

#### Solution

Le rendement d’une chaîne est le produit des rendements de ses éléments. Les données du DR1 donnent les résultats suivants.

$$r_1=0{,}97\times0{,}96\times0{,}92$$

$$\boxed{r_1\simeq85{,}67\,\%}$$

$$r_2=0{,}97\times0{,}95$$

$$\boxed{r_2=92{,}15\,\%}$$

**Le système 2 en prise directe est le plus avantageux.** Pour la même puissance mécanique utile, il absorbe moins de puissance électrique.

### Q2.4

#### Solution

Sur le graphe Vitesse 2 (DT7), le plateau est à 6,8 m/s et l’arrivée à l’Oncopole se lit vers 500 s. Le repère pour la voiture est de 14 min, soit 840 s. Les trois premières lignes du DR3 se complètent ainsi.

| Grandeur | Vitesse 1 | Vitesse 2 |
|---|---:|---:|
| Vitesse maximale | 6 m/s | **6,8 m/s** |
| Durée du trajet | 560 s | **environ 500 s** |
| Comparaison au temps normal en voiture | $<$ | **$<$** |

### Q2.5

#### Solution

Le câble suit la périphérie de la poulie sans glissement. Pour le diamètre $D$ de 4,55 m, on a

$$\omega_2=\frac{2V_2}{D}$$

$$\boxed{\omega_2\simeq2{,}99\,\mathrm{rad\,s^{-1}}}$$

Cette valeur est à reporter dans le DR3.

### Q2.6

#### Solution

Le moteur en prise directe fournit à la poulie de couple $C$ la puissance mécanique suivante.

$$P_2=C\omega_2$$

$$P_2=307\,\mathrm{kN\,m}\times\frac{2\times6{,}8\,\mathrm{m\,s^{-1}}}{4{,}55\,\mathrm{m}}$$

$$\boxed{P_2\simeq917{,}6\,\mathrm{kW}}$$

### Q2.7

#### Solution

Avec le rendement global de 0,95 donné pour cette étude, la puissance absorbée par l’ensemble variateur-moteur vaut

$$P_{a2}=\frac{P_2}{\eta_{\mathrm{global}}}$$

$$P_{a2}=\frac{917{,}6\,\mathrm{kW}}{0{,}95}$$

$$\boxed{P_{a2}\simeq965{,}9\,\mathrm{kW}}$$

### Q2.8

#### Solution

La contribution journalière des deux heures à V2 s’obtient avec la puissance électrique absorbée.

$$E_2=P_{a2}\Delta t_2$$

$$E_2=\frac{917{,}6\,\mathrm{kW}}{0{,}95}\times2\,\mathrm{h}$$

$$\boxed{E_2\simeq1\,931{,}8\,\mathrm{kW\,h}}$$

### Q2.9

#### Solution

L’économie d’énergie journalière est la différence entre les deux consommations données.

$$\Delta E=19\,200\,\mathrm{kW\,h}-15\,569\,\mathrm{kW\,h}$$

$$\Delta E=3\,631\,\mathrm{kW\,h}$$

Pour le tarif $p$ de 0,075 € par kWh, le gain journalier vaut

$$G=\Delta E\,p$$

$$\boxed{G\simeq272{,}33\,\text{euros par jour}}$$

### Q2.10

#### Solution

La prise directe améliore le rendement de l’entraînement. En heures normales, la vitesse réduite à 6 m/s diminue la puissance requise à couple fixé. Avec la gestion à deux vitesses, l’économie est de 3 631 kWh par jour, soit environ **18,9 %** par rapport au fonctionnement à vitesse maximale. Le trajet à V1 dure **9 min 20 s**, encore inférieur aux 14 min en voiture en temps normal. La vitesse V2 maintient un trajet d’environ **8 min 20 s** en pointe. Les deux durées respectent les plafonds correspondants du DT1, 12 min en faible affluence et 10 min en pointe.

## Partie 3 — Comment faciliter l’accès du Téléo aux personnes à mobilité réduite (P.M.R.) ?

### Q3.1

#### Solution

Le DT8 permet de compléter les cases du DR4.

| Exigence | Conforme | Justification |
|---|---|---|
| Situation | **Oui** | Les places adaptées sont regroupées près de la gare et de l’accès aux rampes. |
| Nombre | **Oui** | Le minimum est de 2 % de 500, soit 10 places. Le plan en montre deux groupes de cinq dans le parking. |
| Dévers | **Oui** | Le maximum annoncé est de 1,75 %, inférieur à 2 %. |
| Largeur | **Oui** | Les places adaptées mesurent 3,30 m de large, la valeur minimale prévue. |
| Longueur | **Oui** | Elles mesurent 5,00 m de long, la valeur minimale prévue. |
| Atteinte et usage | **Oui** | Les entrées sont équipées d’interphones vidéo sur bornes basses qui permettent de visualiser le conducteur. |

### Q3.2

#### Solution

Les altitudes de tablier sont de 144,414 m en 1N et de 145,649 m en 6N. Le dénivelé est donc de 1,235 m. Les cinq cotes horizontales du DT9 donnent

$$L_{\mathrm{1N-6N}}=(7{,}310+4{,}700+7{,}680+4{,}700+7{,}680)\,\mathrm{m}$$

La distance horizontale vaut 32,070 m. La pente moyenne est le rapport du dénivelé à cette distance, exprimé en pourcentage.

$$p=\frac{H}{L}$$

$$\boxed{p\simeq3{,}85\,\%}$$

### Q3.3

#### Solution

La pente de la rampe nord sur le tronçon étudié est de **3,85 %**, inférieure au seuil de **6 %**. Avec les critères du DR4 vérifiés en Q3.1, **la zone « parking Oncopole » et cette rampe satisfont les exigences d’accessibilité contrôlées dans le sujet**.

## Partie 4 — Comment identifier une personne à distance ?

### Q4.1

#### Solution

Toutes les caméras appartiennent au réseau 172.20.0.0/16. Quatre adresses d’hôte distinctes et libres dans le DR2 conviennent, par exemple les suivantes.

| Caméra | Adresse et préfixe |
|---|---|
| V_CHU01 | **172.20.0.31/16** |
| V_CHU02 | **172.20.0.32/16** |
| V_CHU03 | **172.20.0.33/16** |
| V_CHU04 | **172.20.0.34/16** |

### Q4.2

#### Solution

Le préfixe fixe 16 des 32 bits d’une adresse IPv4. Parmi les $2^{16}$ adresses du sous-réseau, une identifie le réseau et une sert à la diffusion.

$$N_{\text{hôtes}}=2^{16}-2$$

$$\boxed{N_{\text{hôtes}}=65\,534}$$

Le masque **/16** offre donc assez d’adresses pour les **280 caméras** et les autres équipements indiqués.

### Q4.3

#### Solution

L’axe de la caméra divise le champ horizontal de 70° en deux angles de 35°. Le demi-champ et la distance axiale $d$ de 6 m sont les côtés opposé et adjacent du triangle rectangle. La largeur totale vaut

$$\ell=2d\tan\left(\frac{70^\circ}{2}\right)$$

$$\boxed{\ell\simeq8{,}40\,\mathrm{m}}$$

### Q4.4

#### Solution

Avec les 8,5 m retenus pour cette question, un pixel représente sur la largeur du champ

$$\ell_{\mathrm{pixel}}=\frac{\ell}{N_{\mathrm{pixels}}}$$

$$\ell_{\mathrm{pixel}}=\frac{850\,\mathrm{cm}}{2\,688}$$

$$\boxed{\ell_{\mathrm{pixel}}\simeq0{,}32\,\mathrm{cm}}$$

### Q4.5

#### Solution

Le DT1 impose **l’identification des personnes dans de bonnes conditions**. Le DT10 fixe alors un minimum de **40 pixels horizontaux sur la largeur du visage**.

### Q4.6

#### Solution

Pour un visage de largeur $b$ et un pixel représentant 0,32 cm, on obtient

$$N_{\mathrm{visage}}=\frac{b}{\ell_{\mathrm{pixel}}}$$

$$N_{\mathrm{visage}}=\frac{16\,\mathrm{cm}}{0{,}32\,\mathrm{cm}}$$

**50 pixels** couvrent le visage. Cette valeur étant supérieure aux **40 pixels** requis, **le critère d’identification dans de bonnes conditions est satisfait**.

## Partie 5 — Comment assurer le confort thermique des passagers d’une cabine ?

### Q5.1

#### Solution

Par temps chaud, le DT1 limite l’excès de la température intérieure sur la température extérieure à **2 °C en fonctionnement normal** et à **5 °C en arrêt prolongé**.

### Q5.2

#### Solution

Sur le DR5, en mode normal l’avant est à gauche, du côté où se déplace la cabine. Les flèches à ajouter dans les zones pointillées sont les suivantes.

| Zone | Normal avec passagers | Arrêt prolongé avec passagers |
|---|---|---|
| Grille haute avant | Extérieur → cabine | Extérieur → cabine |
| Grille haute arrière | Cabine → extérieur | Extérieur → cabine |
| Ventilateur bas avant | Extérieur → cabine | Extérieur → cabine |
| Ventilateur bas arrière | Extérieur → cabine | Extérieur → cabine |
| VEX en toiture | À l’arrêt | Cabine → extérieur, vers le haut |

Les flèches déjà tracées sur les **grilles basses** montrent l’entrée à l’avant et la sortie à l’arrière en mode normal. Elles montrent deux entrées en arrêt prolongé.

### Q5.3

#### Solution

Sur le DR5, la colonne complétée est **VB**. Les valeurs de VEX sont reprises pour situer les lignes.

| Fonctionnement | B1 | B0 | DP | VB | VEX |
|---|---:|---:|---:|---:|---:|
| Normal | 0 | 0 | 0 | **0** | 0 |
| Normal | 0 | 0 | 1 | **1** | 0 |
| Arrêt prolongé | 0 | 1 | 0 | **0** | 0 |
| Arrêt prolongé | 0 | 1 | 1 | **1** | 1 |
| Extraction | 1 | 0 | 0 | **1** | 1 |
| Extraction | 1 | 0 | 1 | **1** | 1 |
| Parking | 1 | 1 | 0 | **0** | 0 |
| Parking | 1 | 1 | 1 | **0** | 0 |

### Q5.4

#### Solution

Le DR6 teste successivement les modes normal, arrêt prolongé et extraction. Un test de présence figure sous les deux premiers modes. Les cases d’action se complètent ainsi.

| Branche | Action sur VB | Action sur VEX |
|---|---|---|
| Normal, présence | **Activer** | **Arrêter** |
| Normal, absence | **Arrêter** | **Arrêter** |
| Arrêt prolongé, présence | **Activer** | **Activer** |
| Arrêt prolongé, absence | **Arrêter** | **Arrêter** |
| Extraction | **Activer** | **Activer** |
| Parking, issu de « non » au test Extraction | **Arrêter** | **Arrêter** |

En normal, les deux branches de présence rejoignent la même case « Arrêter VEX ». Chaque branche revient ensuite au test initial.

### Q5.5

#### Solution

L’air extérieur est à 37,5 °C pendant les essais. On soustrait cette valeur à chaque température intérieure du DT11.

| Spoilers montés | Écart en normal | Écart en arrêt prolongé | Respect des deux limites |
|---|---:|---:|---|
| Aucun | 1,0 °C | 6,5 °C | Non |
| Arrière seul | 0,5 °C | 5,2 °C | Non |
| Avant seul | 1,0 °C | 5,2 °C | Non |
| Avant et arrière | 0,2 °C | 4,5 °C | **Oui** |

Les quatre essais satisfont la limite de 2 °C en normal. **Seule la cabine munie des deux spoilers respecte aussi la limite de 5 °C en arrêt prolongé.**

## Partie A — Comment assurer le confort visuel des utilisateurs du « local vigie » tout en optimisant l’efficacité énergétique de l’éclairage ?

### QA.1

#### Solution

La ligne 840 du DTS1 donne un IRC de **82 à 85**, dans la plage de confort indiquée de 80 à 100. La température de couleur est de **4 000 K** et l’éclairement réglementaire moyen du local vigie de **500 lx**. L’intersection de ces deux valeurs sur la courbe de Kruithof est en **zone B**, ce qui correspond à une ambiance lumineuse confortable.

### QA.2

#### Solution

Sur le plan utile, les isovaleurs extrêmes chiffrées du DTS2 sont **500 lx** dans les zones les moins éclairées repérées sur la carte et **600 lx** autour de la zone la plus éclairée. Elles donnent l’ordre de grandeur des extrema. La valeur tabulée sur le plan utile, **$U=0{,}759$**, dépasse le minimum de **0,6**.

À cette uniformité, l’éclairement moyen atteint 500 lx dès que le minimum vaut au moins 379,5 lx.

$$E_{\min,\,\mathrm{seuil}}=0{,}759\times500\,\mathrm{lx}$$

La courbe à 500 lx ne donne pas à elle seule le minimum. En quadrillant le plan utile du DTS2, on estime que plus de la moitié de sa surface reçoit au moins 550 lx et que les coins sous 500 lx en occupent moins d’un dixième. Pour obtenir une estimation basse de la moyenne sur le plan, on retient donc 550 lx sur la moitié de la surface, 500 lx sur 40 % supplémentaires et le minimum sur les 10 % restants.

$$E_{\mathrm{moy}}\geq 0{,}5\times 550\,\mathrm{lx}+0{,}4\times 500\,\mathrm{lx}+0{,}1 E_{\min}$$

En remplaçant $E_{\min}$ par $0{,}759 E_{\mathrm{moy}}$, on obtient une borne inférieure estimée pour la moyenne.

$$E_{\mathrm{moy}}\geq\frac{475\,\mathrm{lx}}{1-0{,}1\times 0{,}759}\simeq 514\,\mathrm{lx}$$

**L’éclairement moyen satisfait donc le seuil de 500 lx à la précision de la lecture graphique.** La conformité en uniformité est établie par la valeur tabulée. Une vérification numérique exacte de l’éclairement moyen demanderait le minimum ou la moyenne calculés sur le plan utile.

### QA.3

#### Solution

L’efficacité lumineuse est le flux émis divisé par la puissance électrique consommée.

$$\eta_v=\frac{\Phi}{P}$$

$$\eta_{\mathrm{lampe}}=\frac{5\,190\,\mathrm{lm}}{36{,}0\,\mathrm{W}}$$

$$\boxed{\eta_{\mathrm{lampe}}\simeq144{,}2\,\mathrm{lm\,W^{-1}}}$$

$$\eta_{\mathrm{luminaire}}=\frac{3\,992\,\mathrm{lm}}{36{,}0\,\mathrm{W}}$$

$$\boxed{\eta_{\mathrm{luminaire}}\simeq110{,}9\,\mathrm{lm\,W^{-1}}}$$

Le diffuseur opaque répartit la lumière. Le flux sortant est plus faible que celui des LED à cause des pertes optiques dans le luminaire, pour la même puissance consommée.

### QA.4

#### Solution

Par rapport à la lampe classique de référence d’efficacité 100 lm/W, le gain relatif de la lampe SMD est

$$g=\frac{\eta_{\mathrm{SMD}}-\eta_{\mathrm{classique}}}{\eta_{\mathrm{classique}}}$$

$$g\simeq\frac{144{,}17-100}{100}$$

$$\boxed{g\simeq44{,}2\,\%}$$

**Le choix est cohérent avec les contraintes étudiées.** Il présente le confort visuel de QA.1 et des résultats d’éclairage compatibles avec les niveaux demandés en QA.2. Le gain d’efficacité réduit la puissance électrique requise à flux lumineux de lampe identique.

## Partie B — La performance thermique de la station UPS est-elle conforme à la réglementation ?

### QB.1

#### Solution

Pour une couche d’épaisseur $e_i$ exprimée en mètres et de conductivité $\lambda_i$, on calcule sa résistance par

$$R_i=\frac{e_i}{\lambda_i}$$

On ajoute les deux résistances superficielles à la somme des résistances des couches, puis on inverse le total.

$$R=R_{\mathrm{si}}+\sum_iR_i+R_{\mathrm{se}}$$

$$U=\frac{1}{R}$$

Le DTS3 donne $R_{\mathrm{se}}=0{,}04$ dans les deux cas. Pour le mur, le flux est horizontal et $R_{\mathrm{si}}=0{,}13$. Pour le plancher haut, le flux est ascendant et $R_{\mathrm{si}}=0{,}10$. On obtient le DRS1 suivant.

| Paroi | Béton, $e/\lambda$ (m²·°C/W) | Laine, $e/\lambda$ (m²·°C/W) | $R_{\mathrm{si}}+R_{\mathrm{se}}$ (m²·°C/W) | $R$ (m²·°C/W) | $U$ (W/(m²·°C)) |
|---|---:|---:|---:|---:|---:|
| Mur extérieur | $0{,}20/0{,}800$ soit $0{,}250$ | $0{,}14/0{,}038$ soit $3{,}684$ | 0,17 | **4,104** | **0,244** |
| Toiture-terrasse | $0{,}20/0{,}800$ soit $0{,}250$ | $0{,}20/0{,}038$ soit $5{,}263$ | 0,14 | **5,653** | **0,177** |

### QB.2

#### Solution

Le **mur extérieur** respecte la recommandation fabricant, avec $0{,}244<0{,}25$ en W/(m²·°C). La **toiture-terrasse** dépasse le maximum recommandé, avec $0{,}177>0{,}125$ dans la même unité. Le DTS3 présente ces valeurs comme des recommandations par paroi. La comparaison réglementaire du projet porte sur les indicateurs globaux du DTS4.

### QB.3

#### Solution

La simulation du garage-atelier donne un Bbio de **239,4 pour un maximum de 240** et un Cep de **287,3 pour un maximum de 290**. Les deux indicateurs sont donc sous leurs plafonds avec de faibles écarts.

Les deux premiers postes sont le **chauffage (46 %)** et les **auxiliaires de ventilation (24 %)**, soit 70 % des consommations affichées. Pour réduire la consommation, on peut diminuer les déperditions de chauffage, notamment par la toiture, et améliorer l’efficacité ou le pilotage des ventilateurs en conservant le renouvellement d’air requis. L’éclairage et l’eau chaude sanitaire représentent chacun 11 %, et le refroidissement 7 %.

## Partie C — La structure porteuse de la station UPS garantit-elle la sécurité et le service attendus ?

### QC.1

#### Solution

On multiplie la charge surfacique $p_{\text{vég}}$ par l’entraxe $b$ de 1,922 m pour obtenir la charge linéique de la bande végétalisée.

$$q_{\text{vég}}=p_{\text{vég}}b$$

$$q_{\text{vég}}=1{,}18\,\mathrm{kN\,m^{-2}}\times1{,}922\,\mathrm{m}$$

$$\boxed{q_{\text{vég}}\simeq2{,}268\,\mathrm{kN\,m^{-1}}}$$

On ajoute le clos et couvert et le poids propre pour former $q_G$. La combinaison prépondérante du DTS6 donne

$$q_{\mathrm{ELU}}=1{,}35q_G+1{,}5q_S$$

Avec les valeurs arrondies du DRS2, on obtient les intensités descendantes suivantes.

| Zone de la traverse | Calcul en kN/m | Charge ELU en kN/m |
|---|---|---:|
| Extrémité côté A, 3,530 m | $1{,}35(1{,}442+0{,}750+0{,}127)+1{,}5\times0{,}692$ | **4,169** |
| Bande centrale, 9,000 m | $1{,}35(2{,}268+0{,}750+0{,}127)+1{,}5\times0{,}692$ | **5,284** |
| Extrémité côté D, 3,530 m | Même charge qu’à l’extrémité côté A | **4,169** |

### QC.2

#### Solution

Pour l’IPE 140, la colonne du module plastique suivant l’axe fort $y$ donne **88,34 cm³** au DTS7. Un centimètre cube représente $10^3\,\mathrm{mm^3}$.

$$\boxed{W_{\mathrm{pl},y}=88\,340\,\mathrm{mm^3}}$$

### QC.3

#### Solution

Le diagramme ELU du DTS8 donne un maximum positif de 9,64 kN·m et un minimum de −14,12 kN·m sur les appuis intérieurs. La flexion dimensionnante est la plus grande valeur absolue.

$$\boxed{M_{\mathrm{Ed}}=14{,}12\,\mathrm{kN\,m}}$$

### QC.4

#### Solution

Le moment résistant de la traverse vaut

$$M_{\mathrm{c,Rd}}=\frac{W_{\mathrm{pl},y}f_y}{\gamma_{\mathrm{M0}}}$$

$$M_{\mathrm{c,Rd}}=\frac{88\,340\,\mathrm{mm^3}\times235\,\mathrm{N\,mm^{-2}}}{1}$$

Un kN·m correspond à $10^6\,\mathrm{N\,mm}$.

$$\boxed{M_{\mathrm{c,Rd}}\simeq20{,}76\,\mathrm{kN\,m}}$$

$$\frac{M_{\mathrm{Ed}}}{M_{\mathrm{c,Rd}}}\simeq0{,}680$$

Le rapport est inférieur à 1. **La résistance en flexion à l’ELU est vérifiée.**

### QC.5

#### Solution

Au droit de l’appui A, les charges linéiques portées sur les schémas du DRS2 sont de 4,169 kN/m à l’ELU et de 3,069 kN/m à l’ELS.

À l’ELS, la somme $G+S$ du tableau donne pourtant $1{,}442+0{,}750+0{,}127+0{,}692=3{,}011$ kN/m. L’écart dépasse les erreurs d’arrondi. Pour calculer $s$, on retient les deux valeurs directement indiquées sur les schémas à l’appui A.

$$s=\frac{q_{\mathrm{ELU},A}}{q_{\mathrm{ELS},A}}$$

$$s=\frac{4{,}169}{3{,}069}$$

$$\boxed{s\simeq1{,}36}$$

$$m=s-1$$

$$\boxed{m\simeq35{,}8\,\%}$$

La marge est **inférieure d’environ 14 points** à la valeur usuelle de 50 % citée dans le sujet.

### QC.6

#### Solution

Sur le diagramme de flèche à l’ELS du DTS8, le plus grand déplacement vertical vers le bas est de −15,53 mm avec la convention de signe du graphe. Sa valeur absolue donne

$$\boxed{f_{\max}=15{,}53\,\mathrm{mm}}$$

### QC.7

#### Solution

| Point vérifié | Comparaison | Conclusion |
|---|---|---|
| Résistance | 14,12 kN·m < 20,76 kN·m | **Flexion à l’ELU vérifiée.** |
| Sécurité de conception | Marge de 35,8 % contre environ 50 % usuellement | **Marge positive, inférieure à l’attendu usuel.** Le sujet donne 50 % comme repère de comparaison. |
| Déformation | 15,53 mm < 17 mm | **Flèche à l’ELS conforme** à la limite fixée pour l’écoulement des eaux pluviales. |

## Bilan

Téléo offre un trajet plus rapide que la voiture dans les conditions étudiées. La prise directe et la variation de vitesse réduisent la consommation. Les critères examinés pour l’accès PMR et la résolution d’identification sont satisfaits. Les deux spoilers sont nécessaires pour respecter les deux plafonds thermiques dans les essais.

Le local vigie atteint l’uniformité demandée et la lecture de la carte est compatible avec le niveau d’éclairement visé. Les indicateurs thermiques globaux simulés restent sous leurs plafonds malgré le dépassement de la recommandation pour la toiture. La traverse IPE 140 respecte les limites de flexion et de flèche, avec une marge de conception locale inférieure à la valeur usuelle citée.
