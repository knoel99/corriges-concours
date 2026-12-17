# Bac technologique STI2D — Corrigé — Bac STI2D 2024 - Architecture et Construction - Téléo 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/9887ca8873a844b9c84f18cd613fe5b0b15b2f92#diff-e4a1e818a4d8eb86bf44a419d78396f008e1b15c758d8ca7780a3e733ef73e9c) |

## Présentation du sujet

Téléo relie l’université Paul Sabatier (UPS) à l’Oncopole (ONC) par le CHU de Rangueil. Les **43 questions** portent sur le service rendu par cette ligne de 3 km et sur la conception de la station UPS.

La **partie commune** (12 points, 2 h 30 conseillées) étudie la mobilité, l’entraînement du câble, l’accessibilité, la vidéoprotection et la ventilation des cabines. La **partie spécifique Architecture et Construction** (8 points, 1 h 30 conseillée) traite de l’éclairage du local vigie, des performances thermiques du garage-atelier et de la tenue d’une traverse de toiture.

## Partie 1 — Le téléphérique de Toulouse Téléo est-il une solution de mobilité urbaine durable et environnementale ?

### Q1.1

#### Solution

En 2019, **la voiture reste majoritaire** en France métropolitaine avec 63 % des déplacements. D’après DT2, sa part passe de 65 % en 2008 à 63 % en 2019, soit **une baisse de 2 points**. Celle des transports en commun passe de 8 % à 9 %, soit **une hausse de 1 point**.

### Q1.2

#### Solution

L’exigence 11 de DT1 prévoit **1 500 voyageurs par heure et par sens**, avec passage possible à **2 000** par ajout de cabines. La vitesse maximale doit atteindre **7,5 m·s⁻¹** sur les **3 km** entre UPS et l’Oncopole.

D’après DT3, seule la **télécabine tricâble 3S** atteint les 3 000 m demandés. Le bicâble est limité à 1 500 m et les solutions monocâbles présentées couvrent des distances inférieures. Le 3S accepte jusqu’à 4 500 voyageurs par heure et par sens à une vitesse maximale de 7,5 m·s⁻¹. Ses deux câbles porteurs supportent les cabines et le troisième assure la traction.

### Q1.3

#### Solution

En notant $d$ la distance parcourue par la cabine et $t_a$ le temps d’arrêt au CHU, on obtient

$$
\begin{aligned}
t &= \frac{d}{v}+t_a \\
t &= \frac{3\,000}{7{,}5}+20 \\
t &= 420\ \mathrm{s}.
\end{aligned}
$$

Le trajet dure donc **7 min**. Le gain vaut $t_{\mathrm{voiture}}-t$.

| Circulation | Voiture | Gain avec Téléo | Durée du trajet en cabine |
|---|---:|---:|---|
| Normale | 14 min | **7 min** | Moitié du temps en voiture |
| Heure de pointe | 28 min | **21 min** | Quart du temps en voiture |

### Q1.4

#### Solution

Pour un kilomètre parcouru par un passager, DT4 indique 300 g de CO₂ en voiture et 10 g en téléphérique. Le rapport demandé est

$$
\begin{aligned}
r &= \frac{e_{\mathrm{voiture}}}{e_{\text{Téléo}}} \\
r &= \frac{300}{10} \\
r &= 30.
\end{aligned}
$$

**Les émissions par passager-kilomètre sont divisées par 30**, ce qui confirme le facteur annoncé par Tisséo dans DT5.

### Q1.5

#### Solution

**Téléo offre une liaison rapide et peu émettrice entre les trois pôles.** Le trajet dessert le CHU sans emprunter la rocade, avec un gain pouvant atteindre 21 min en pointe dans le scénario étudié. Si des automobilistes choisissent cette liaison, le trafic sur la rocade peut diminuer. Le téléphérique présente aussi le plus faible facteur d’émission des modes comparés dans DT4. Ce report de la voiture vers Téléo contribue donc à réduire les émissions de gaz à effet de serre.

## Partie 2 — Quelles solutions mettre en œuvre pour optimiser la consommation énergétique du téléphérique ?

### Q2.1

#### Solution

À la gare UPS, l’entraînement principal comporte **deux moteurs**, M1 et M2. Le câble tracteur touche **trois poulies**, dont **deux peuvent être motrices**. La troisième est une poulie de déviation mobile qui maintient la tension et favorise l’adhérence du câble.

### Q2.2

#### Solution

Les quatre cases du **DR1** se remplissent de gauche à droite comme suit.

| Case | Nature du flux | Emplacement |
|---|---|---|
| 1 | Énergie électrique | Entrée des deux variateurs |
| 2 | Énergie électrique modulée | Du variateur à chaque moteur |
| 3 | Énergie mécanique de rotation | Du moteur asynchrone au réducteur du système 1 |
| 4 | Énergie mécanique de rotation adaptée | Sortie du réducteur du système 1 ou sortie directe du moteur sans balais du système 2 |

Dans le système 2, **le moteur fournit directement la rotation adaptée à la poulie**.

### Q2.3

#### Solution

Les rendements des étages en série se multiplient. Pour le système 1 avec réducteur,

$$
\begin{aligned}
r_1 &= \eta_{\mathrm{var}}\eta_{\mathrm{asyn}}\eta_{\text{réd}} \\
r_1 &= 0{,}97\times0{,}96\times0{,}92 \\
r_1 &\approx 85{,}67\,\%.
\end{aligned}
$$

Pour le système 2 en prise directe,

$$
\begin{aligned}
r_2 &= \eta_{\mathrm{var}}\eta_{\mathrm{mot}} \\
r_2 &= 0{,}97\times0{,}95 \\
r_2 &= 92{,}15\,\%.
\end{aligned}
$$

**Le système 2, dit Direct Drive, est préférable.** Malgré le rendement légèrement inférieur du moteur seul, l’absence de réducteur apporte un gain global d’environ 6,48 points. À puissance utile égale, la consommation électrique diminue.

### Q2.4

#### Solution

Le trajet de référence en voiture dure $14\times60$ secondes, soit **840 s**. Pour la vitesse 2, on lit sur DT7 la vitesse maximale et la durée du trajet. Les valeurs de la vitesse 1 sont déjà inscrites sur le DR3.

| Grandeur | Vitesse 1, heures normales | Vitesse 2, heures de pointe |
|---|---:|---:|
| Vitesse maximale | 6,0 m·s⁻¹ | **6,8 m·s⁻¹** |
| Durée jusqu’à ONC | 560 s | **Entre 500 et 510 s** |
| Comparaison avec 840 s | Inférieure | **Inférieure** |

Aux deux vitesses, le trajet reste plus court qu’en voiture en circulation normale.

### Q2.5

#### Solution

Le diamètre $D$ de la poulie vaut 4,55 m. Son rayon $R=D/2$ vaut donc 2,275 m. Sans glissement, $v_2=R\omega_2$. On en déduit

$$
\begin{aligned}
\omega_2 &= \frac{v_2}{R} \\
\omega_2 &= \frac{6{,}8}{2{,}275}\ \mathrm{rad\,s^{-1}} \\
\omega_2 &\approx 2{,}99\ \mathrm{rad\,s^{-1}}.
\end{aligned}
$$

On reporte **2,99 rad·s⁻¹** dans la colonne vitesse 2 du DR3.

### Q2.6

#### Solution

La puissance mécanique en rotation est le produit du couple par la vitesse angulaire. Avec un couple de **307 kN·m** et la valeur non arrondie de $\omega_2$,

$$
\begin{aligned}
P_2 &= C\omega_2 \\
P_2 &= 307\times\frac{6{,}8}{2{,}275}\ \mathrm{kW} \\
P_2 &\approx 917{,}6\ \mathrm{kW}.
\end{aligned}
$$

**La valeur de 917,6 kW est vérifiée.**

### Q2.7

#### Solution

Pour les deux plages d’exploitation, l’énoncé fixe le rendement de l’ensemble variateur-moteur à 95 %. La puissance utile vaut $P_2=\eta P_{a2}$, d’où

$$
\begin{aligned}
P_{a2} &= \frac{P_2}{\eta} \\
P_{a2} &\approx \frac{917{,}6}{0{,}95}\ \mathrm{kW} \\
P_{a2} &\approx 965{,}9\ \mathrm{kW}.
\end{aligned}
$$

La puissance électrique à inscrire sur DR3 est **965,9 kW**.

### Q2.8

#### Solution

La vitesse 2 est utilisée 2 h par jour. À puissance absorbée constante sur cette plage,

$$
\begin{aligned}
E_2 &= P_{a2}\Delta t_2 \\
E_2 &\approx 965{,}9\times2\ \mathrm{kWh} \\
E_2 &\approx 1\,931{,}8\ \mathrm{kWh}.
\end{aligned}
$$

La consommation quotidienne à vitesse 2 est donc **d’environ 1 932 kWh**.

### Q2.9

#### Solution

On soustrait la consommation avec modulation de vitesse de celle à vitesse maximale constante.

$$
\begin{aligned}
\Delta E &= E_{\mathrm{max}}-E_{\text{modulé}} \\
\Delta E &= (19\,200-15\,569)\ \mathrm{kWh} \\
\Delta E &= 3\,631\ \mathrm{kWh}.
\end{aligned}
$$

Avec le tarif TTC de 0,075 € par kWh, l’économie journalière vaut

$$
\begin{aligned}
G &= \Delta E\times p_{\mathrm{kWh}} \\
G &= 3\,631\times0{,}075\ \text{euros} \\
G &= 272{,}325\ \text{euros}.
\end{aligned}
$$

**L’économie est de 272,33 € TTC par jour** après arrondi au centime.

### Q2.10

#### Solution

**La prise directe réduit les pertes et la modulation de vitesse économise 3 631 kWh par jour** par rapport à la marche permanente à vitesse maximale. À couple constant, une baisse de vitesse réduit la puissance mécanique nécessaire.

En heures normales, le trajet dure environ 560 s, sous le seuil de 12 min (720 s). En pointe, il dure moins de 510 s, sous le seuil de 10 min (600 s). **Le service reste satisfaisant pour les temps de trajet.** Le téléphérique est plus rapide que la voiture dans les deux cas, puisqu’il faut 14 min par la route en heures normales et 28 min en pointe.

## Partie 3 — Comment faciliter l’accès du Téléo aux personnes à mobilité réduite (P.M.R.) ?

### Q3.1

#### Solution

Le minimum de places adaptées dans le parc principal est $N_{\min}=0{,}02N$, soit **10 places pour 500**. Le contrôle du DR4 donne les résultats suivants.

| Exigence | Conforme | Justification d’après DT8 |
|---|:---:|---|
| Situation | Oui | Les dix places adaptées sont proches des rampes d’accès au quai. |
| Repérage | Oui | Marquage au sol et panneaux verticaux sont prévus. |
| Nombre | Oui | Les deux rangées de cinq places couvrent les 2 % requis. L’arrêt minute possède une place adaptée supplémentaire. |
| Dévers | Oui | Le maximum de 1,75 % est inférieur à 2 %. |
| Largeur | Oui | Les 3,30 m prévus atteignent le minimum de 3,30 m. |
| Longueur | Oui | Les places mesurent 5 m. La place adaptée en épi de l’arrêt minute mesure 6,25 m, soit 1,25 m de plus que les 5 m de base. |
| Atteinte et usage | Oui | Aux accès, les interphones vidéo sur bornes basses permettent de voir le conducteur. |

**Les quatre rubriques à compléter sont validées**, ainsi que le repérage déjà renseigné. Pour la place en épi, la surlongueur dépasse les 1,20 m demandés.

### Q3.2

#### Solution

Entre les profils 1N et 6N, la dénivelée $H$ et la longueur horizontale $L$ valent, en mètres,

$$
\begin{aligned}
H &= 145{,}649-144{,}414 \\
H &= 1{,}235\ \mathrm{m} \\
L &= 7{,}310+4{,}700+7{,}680+4{,}700+7{,}680 \\
L &= 32{,}070\ \mathrm{m}.
\end{aligned}
$$

La **pente moyenne de la rampe** est le rapport de la dénivelée à la longueur horizontale.

$$
\begin{aligned}
p &= \frac{H}{L} \\
p &= \frac{1{,}235}{32{,}070} \\
p &\approx 0{,}0385 \\
p &\approx 3{,}85\,\%.
\end{aligned}
$$

### Q3.3

#### Solution

**La zone de stationnement et la rampe nord sont conformes pour les critères examinés.** Les cinq rubriques du DR4 sont satisfaites et la pente moyenne de 3,85 % est inférieure à la limite de 6 %. Il reste à contrôler sur des documents de détail les éventuels ressauts et la hauteur des garde-corps.

## Partie 4 — Comment identifier une personne à distance ?

### Q4.1

#### Solution

Avec le masque **/16**, soit 255.255.0.0, les deux premiers octets sont communs aux équipements du réseau. On lit 172.20 sur le DR2. On peut donc attribuer les adresses suivantes.

| Caméra | Adresse IPv4 avec préfixe |
|---|---|
| V_CHU01 | 172.20.0.31/16 |
| V_CHU02 | 172.20.0.32/16 |
| V_CHU03 | 172.20.0.33/16 |
| V_CHU04 | 172.20.0.34/16 |

Ces adresses sont distinctes et libres sur le schéma. **Elles appartiennent toutes au réseau 172.20.0.0/16.**

### Q4.2

#### Solution

Le préfixe occupe 16 des 32 bits. Les 16 bits restants donnent $2^{16}$ combinaisons. On réserve 172.20.0.0 pour le réseau et 172.20.255.255 pour la diffusion.

$$
\begin{aligned}
N_{\text{hôtes}} &= 2^{32-16}-2 \\
N_{\text{hôtes}} &= 65\,534.
\end{aligned}
$$

**Le masque /16 convient aux 280 caméras** et laisse largement de la place aux autres équipements du site.

### Q4.3

#### Solution

L’axe optique partage l’angle horizontal $\alpha$ de 70° en deux angles de 35°. Si $d$ est la distance aux portes et $L$ la largeur totale,

$$
\begin{aligned}
\tan\left(\frac{\alpha}{2}\right) &= \frac{L/2}{d} \\
L &= 2d\tan\left(\frac{\alpha}{2}\right) \\
L &= 2\times6\tan(35^\circ)\ \mathrm{m} \\
L &\approx 8{,}40\ \mathrm{m}.
\end{aligned}
$$

**Le champ couvre environ 8,4 m de largeur** au niveau des portes.

### Q4.4

#### Solution

La largeur retenue pour la suite est de 8,5 m, soit 850 cm pour 2 688 pixels horizontaux. La largeur représentée par un pixel au niveau des portes est

$$
\begin{aligned}
\ell &= \frac{L}{N_x} \\
\ell &= \frac{850}{2\,688}\ \mathrm{cm/pixel} \\
\ell &\approx 0{,}316\ \mathrm{cm/pixel}.
\end{aligned}
$$

On retiendra **0,32 cm par pixel**.

### Q4.5

#### Solution

L’exigence 20 de DT1 demande une **identification dans de bonnes conditions**. DT10 fixe pour ce besoin un minimum de **40 pixels horizontaux sur la largeur d’un visage**.

### Q4.6

#### Solution

Pour un visage de largeur $l_v$ égale à 16 cm, on obtient

$$
\begin{aligned}
N_v &= \frac{l_v}{\ell} \\
N_v &= \frac{16}{0{,}32} \\
N_v &= 50\ \text{pixels}.
\end{aligned}
$$

**Les 50 pixels dépassent les 40 requis.** Le critère de résolution pour l’identification dans de bonnes conditions est satisfait à cette distance.

## Partie 5 — Comment assurer le confort thermique des passagers dans une cabine ?

### Q5.1

#### Solution

Par temps chaud, la surchauffe de la cabine est $\Delta T=T_{\mathrm{int}}-T_{\mathrm{ext}}$. Elle doit rester **au plus égale à 2 °C en fonctionnement normal et à 5 °C en arrêt prolongé**.

### Q5.2

#### Solution

Sur le DR5, l’avant est à gauche. VB désigne les ventilateurs bas et VEX l’extracteur en toiture. Avec des passagers, on oriente les flèches de chaque ouverture selon le tableau suivant.

| Ouverture ou appareil | Marche normale | Arrêt prolongé |
|---|---|---|
| Grilles avant, haute et basse | Air entrant | Air entrant |
| Grilles arrière, haute et basse | Air sortant | Air entrant |
| VB avant | Soufflage vers la droite, dans la cabine | Soufflage vers la droite, dans la cabine |
| VB arrière | Soufflage vers la gauche, dans la cabine | Soufflage vers la gauche, dans la cabine |
| VEX en toiture | À l’arrêt, croix sur le ventilateur | Extraction vers le haut, hors de la cabine |

**En marche, l’air ressort à l’arrière. À l’arrêt prolongé, il ressort par la toiture.**

### Q5.3

#### Solution

DP vaut 1 en présence de passagers. Un ventilateur commandé à 1 est en marche. Le DR5 complété est le suivant.

| Mode | B1 | B0 | DP | VB | VEX |
|---|:---:|:---:|:---:|:---:|:---:|
| Normal | 0 | 0 | 0 | **0** | 0 |
| Normal | 0 | 0 | 1 | **1** | 0 |
| Arrêt prolongé | 0 | 1 | 0 | **0** | 0 |
| Arrêt prolongé | 0 | 1 | 1 | **1** | 1 |
| Extraction | 1 | 0 | 0 | **1** | 1 |
| Extraction | 1 | 0 | 1 | **1** | 1 |
| Parking | 1 | 1 | 0 | **0** | 0 |
| Parking | 1 | 1 | 1 | **0** | 0 |

**VB suit DP en mode normal et en arrêt prolongé.** En extraction, VB est toujours actif. En parking, il est toujours arrêté.

### Q5.4

#### Solution

Pour compléter le DR6, on place les actions **activer** et **arrêter** dans l’ordre suivant.

```text
Début
Répéter
    Si fonctionnement NORMAL alors
        Si présence de passagers alors
            Activer VB
        Sinon
            Arrêter VB
        Fin si
        Arrêter VEX
    Sinon si fonctionnement ARRÊT PROLONGÉ alors
        Si présence de passagers alors
            Activer VB
            Activer VEX
        Sinon
            Arrêter VB
            Arrêter VEX
        Fin si
    Sinon si fonctionnement EXTRACTION alors
        Activer VB
        Activer VEX
    Sinon
        Arrêter VB
        Arrêter VEX
    Fin si
Revenir au test du mode
```

La dernière branche correspond au **parking**.

### Q5.5

#### Solution

Pour une température extérieure de 37,5 °C, les températures intérieures limites valent 39,5 °C en marche et 42,5 °C en arrêt prolongé. Les écarts sont calculés par $\Delta T=T_{\mathrm{int}}-37{,}5$ avec les températures en degrés Celsius.

| Essai | Spoilers en place | Marche, mesure et écart | Arrêt prolongé, mesure et écart | Deux critères satisfaits |
|---|---|---|---|:---:|
| 1 | Aucun | 38,5 °C (+1,0 °C) | 44,0 °C (+6,5 °C) | Non |
| 2 | Arrière seul | 38,0 °C (+0,5 °C) | 42,7 °C (+5,2 °C) | Non |
| 3 | Avant seul | 38,5 °C (+1,0 °C) | 42,7 °C (+5,2 °C) | Non |
| 4 | Avant et arrière | 37,7 °C (+0,2 °C) | 42,0 °C (+4,5 °C) | **Oui** |

Les quatre essais respectent l’exigence en marche. À l’arrêt, seuls les deux spoilers réunis maintiennent l’écart sous 5 °C. **Seule la configuration de l’essai 4 convient dans les deux régimes.**

## Enseignement spécifique — Architecture et Construction

L’étude de la station UPS porte sur le local vigie, l’enveloppe du garage-atelier et une traverse intermédiaire de la toiture-terrasse.

## Partie A — Comment assurer le confort visuel des utilisateurs du « local vigie » tout en optimisant l’efficacité énergétique de l’éclairage ?

### QA.1

#### Solution

La LED SMD 840 possède un **IRC de 82 à 85**, supérieur au minimum de confort de 80 et inférieur au maximum de 100. DTS1 lui associe une température de couleur de **4 000 K**, de type lumière du jour. L’éclairement moyen requis pour le local vigie est de **500 lx**.

Sur le diagramme de Kruithof, le point d’abscisse 4 000 K et d’ordonnée 500 lx se situe dans la **zone B de confort visuel**. La teinte choisie convient donc au niveau d’éclairement visé.

### QA.2

#### Solution

Les courbes cotées du plan utile à 0,80 m du sol vont de **500 lx en périphérie à 600 lx vers le centre**, avec un niveau intermédiaire de 550 lx. Ce sont les valeurs extrêmes lisibles sur le dessin. Les extrema ponctuels exacts ne sont pas chiffrés.

Les niveaux repérés dépassent 500 lx sur la majeure partie du plan. Cette lecture est favorable à l’objectif de 500 lx en moyenne. Le DTS2 ne donne pas de moyenne chiffrée. Son tableau indique

$$
\begin{aligned}
U &= \frac{E_{\min}}{E_{\mathrm{moy}}} \\
U &= 0{,}759.
\end{aligned}
$$

Cet indice dépasse le minimum de 0,60. **Le critère d’uniformité est vérifié.**

### QA.3

#### Solution

Pour un dispositif de puissance électrique $P$ émettant le flux $\Phi$, l’efficacité lumineuse est $\eta_v=\Phi/P$. Pour une lampe LED SMD 840,

$$
\begin{aligned}
\eta_{v,\mathrm{lampe}} &= \frac{5\,190}{36}\ \mathrm{lm\,W^{-1}} \\
\eta_{v,\mathrm{lampe}} &\approx 144{,}2\ \mathrm{lm\,W^{-1}}.
\end{aligned}
$$

Pour le luminaire équipé,

$$
\begin{aligned}
\eta_{v,\mathrm{luminaire}} &= \frac{3\,992}{36}\ \mathrm{lm\,W^{-1}} \\
\eta_{v,\mathrm{luminaire}} &\approx 110{,}9\ \mathrm{lm\,W^{-1}}.
\end{aligned}
$$

Le diffuseur et les autres éléments optiques absorbent une partie du flux et redistribuent la lumière. **À puissance identique, le luminaire délivre 1 198 lm de moins que la source** et toute la lumière émise ne parvient pas directement au plan utile.

### QA.4

#### Solution

On compare la lampe SMD à la lampe LED classique de référence, donnée pour 100 lm·W⁻¹. Le gain relatif d’efficacité vaut

$$
\begin{aligned}
g &= \frac{\eta_{\mathrm{SMD}}-\eta_{\text{réf}}}{\eta_{\text{réf}}} \\
g &\approx \frac{144{,}2-100}{100} \\
g &\approx 0{,}442.
\end{aligned}
$$

**Le choix du bureau d’études est justifié.** La source procure 44,2 % de flux supplémentaire à puissance égale. Même après les pertes optiques, le luminaire délivre environ 111 lm·W⁻¹. Le rendu des couleurs, l’ambiance et l’uniformité conviennent. La carte d’éclairement donne une appréciation favorable du niveau moyen, comme en A.2. À flux égal, une meilleure efficacité réduit la puissance nécessaire.

## Partie B — La performance thermique de la station UPS est-elle conforme à la réglementation ?

### QB.1

#### Solution

Pour chaque couche d’épaisseur $e_i$ exprimée en mètres, puis pour une paroi complète, on utilise les relations du DTS3.

$$
\begin{aligned}
R_i &= \frac{e_i}{\lambda_i} \\
R &= R_{si}+\sum_i R_i+R_{se} \\
U &= \frac{1}{R}.
\end{aligned}
$$

Le mur présente un flux horizontal et la toiture un flux ascendant. Les résistances de surface intérieures valent respectivement 0,13 et 0,10. La résistance extérieure vaut 0,04 dans les deux cas. On obtient le **DRS1** suivant, en négligeant les finitions.

| Résistance en m²·K·W⁻¹ | Mur extérieur | Toiture-terrasse |
|---|---:|---:|
| Béton armé de 20 cm | $0{,}20/0{,}800=0{,}25$ | $0{,}20/0{,}800=0{,}25$ |
| Laine minérale | $0{,}14/0{,}038\approx3{,}68$ | $0{,}20/0{,}038\approx5{,}26$ |
| $R_{si}+R_{se}$ | $0{,}13+0{,}04=0{,}17$ | $0{,}10+0{,}04=0{,}14$ |
| **Résistance totale** | **4,10** | **5,65** |

Les coefficients de transmission thermique sont alors

$$
\begin{aligned}
U_{\mathrm{mur}} &\approx \frac{1}{4{,}10}\ \mathrm{W\,m^{-2}\,K^{-1}} \\
U_{\mathrm{mur}} &\approx 0{,}24\ \mathrm{W\,m^{-2}\,K^{-1}} \\
U_{\mathrm{toit}} &\approx \frac{1}{5{,}65}\ \mathrm{W\,m^{-2}\,K^{-1}} \\
U_{\mathrm{toit}} &\approx 0{,}18\ \mathrm{W\,m^{-2}\,K^{-1}}.
\end{aligned}
$$

### QB.2

#### Solution

Les recommandations sont des plafonds pour $U$, exprimés en W·m⁻²·K⁻¹.

| Paroi | Valeur obtenue | Maximum recommandé | Recommandation respectée |
|---|---:|---:|:---:|
| Mur extérieur | 0,24 | 0,25 | **Oui** |
| Toiture-terrasse | 0,18 | 0,125 | **Non** |

**Le mur convient. La toiture devrait être mieux isolée pour atteindre la recommandation.** Le DTS3 précise que la RT 2012 ne fixe pas ici de seuil individuel de transmission pour chaque paroi. Le dépassement en toiture ne suffit donc pas à conclure sur le bâtiment.

### QB.3

#### Solution

La simulation thermique du garage-atelier donne un **besoin bioclimatique Bbio de 239,4 points pour 240 autorisés** et une **consommation d’énergie primaire Cep de 287,3 pour un maximum de 290** en kWh d’énergie primaire par m² et par an. Les deux indicateurs respectent les limites étudiées, avec de faibles marges de 0,6 point et de 2,7 kWh par m² et par an.

Le chauffage représente 46 % des consommations et les auxiliaires de ventilation 24 %, soit **70 % à eux deux**. Les actions prioritaires consistent à renforcer l’isolation de la toiture, à améliorer le rendement et la régulation du chauffage et à adapter les débits de ventilation à l’occupation en maintenant le renouvellement d’air nécessaire.

## Partie C — La structure porteuse de la station UPS garantit-elle la sécurité et le service attendus ?

### QC.1

#### Solution

Pour une charge surfacique $p$ et un entraxe $a$ de 1,922 m, la charge linéique vaut $g=pa$. La bande végétalisée apporte donc

$$
\begin{aligned}
g_{\text{vég}} &= 1{,}18\times1{,}922\ \mathrm{kN\,m^{-1}} \\
g_{\text{vég}} &\approx 2{,}268\ \mathrm{kN\,m^{-1}}.
\end{aligned}
$$

On reprend les valeurs arrondies du DRS2. Le clos et le couvert apportent 0,750 kN·m⁻¹ et le poids propre de l’IPE 0,127 kN·m⁻¹ sur toute la longueur. La neige représente 0,692 kN·m⁻¹.

| Zone de la traverse | Charge permanente $G$ en kN·m⁻¹ | Total en kN·m⁻¹ |
|---|---|---:|
| Gravier aux deux extrémités | $1{,}442+0{,}750+0{,}127$ | 2,319 |
| Végétation au centre | $2{,}268+0{,}750+0{,}127$ | 3,145 |

La combinaison prépondérante de DTS6 donne

$$
\begin{aligned}
q_{\mathrm{ELU}} &= 1{,}35G+1{,}5S \\
q_{\mathrm{rives}} &= (1{,}35\times2{,}319+1{,}5\times0{,}692)\ \mathrm{kN\,m^{-1}} \\
q_{\mathrm{rives}} &\approx 4{,}169\ \mathrm{kN\,m^{-1}} \\
q_{\mathrm{centre}} &= (1{,}35\times3{,}145+1{,}5\times0{,}692)\ \mathrm{kN\,m^{-1}} \\
q_{\mathrm{centre}} &\approx 5{,}284\ \mathrm{kN\,m^{-1}}.
\end{aligned}
$$

Sur le schéma ELU du DRS2, les charges uniformes sont dirigées verticalement vers le bas.

| De A vers D | Longueur chargée | Intensité |
|---|---:|---:|
| De 0 à 3,530 m | 3,530 m | **4,169 kN·m⁻¹** |
| De 3,530 à 12,530 m | 9,000 m | **5,284 kN·m⁻¹** |
| De 12,530 à 16,060 m | 3,530 m | **4,169 kN·m⁻¹** |

### QC.2

#### Solution

Pour l’IPE 140, la colonne $W_{\mathrm{pl},y}$ du DTS7 donne **88,34 cm³**. Un centimètre cube vaut $10^3$ mm³. On obtient

$$
\begin{aligned}
W_{\mathrm{pl},y} &= 88{,}34\times10^3\ \mathrm{mm^3} \\
W_{\mathrm{pl},y} &= 88\,340\ \mathrm{mm^3}.
\end{aligned}
$$

### QC.3

#### Solution

À l’ELU, on lit dans DTS8 un maximum positif de 9,64 kN·m en travée et un moment de −14,12 kN·m sur les appuis intermédiaires B et C. **La flexion dimensionnante se situe sur ces appuis.** En valeur absolue,

$$
\begin{aligned}
M_{Ed} &= 14{,}12\ \mathrm{kN\,m} \\
M_{Ed} &= 14\,120\,000\ \mathrm{N\,mm}.
\end{aligned}
$$

### QC.4

#### Solution

En prenant $f_y=235\ \mathrm{N\,mm^{-2}}$ et $\gamma_{M0}=1$, le moment résistant vaut

$$
\begin{aligned}
M_{c,Rd} &= \frac{W_{\mathrm{pl},y}f_y}{\gamma_{M0}} \\
M_{c,Rd} &= \frac{88\,340\times235}{1}\ \mathrm{N\,mm} \\
M_{c,Rd} &= 20\,759\,900\ \mathrm{N\,mm} \\
M_{c,Rd} &\approx 20{,}76\ \mathrm{kN\,m}.
\end{aligned}
$$

Le taux de travail en flexion est

$$
\begin{aligned}
\tau &= \frac{M_{Ed}}{M_{c,Rd}} \\
\tau &= \frac{14\,120\,000}{20\,759\,900} \\
\tau &\approx 0{,}68.
\end{aligned}
$$

Le taux de travail est inférieur à la limite de 1. **La résistance en flexion de l’IPE 140 est vérifiée à l’ELU.**

### QC.5

#### Solution

Au droit de l’appui A, dans la bande gravillonnée, le DRS2 indique 4,169 kN·m⁻¹ à l’ELU et 3,069 kN·m⁻¹ à l’ELS. Avec ces valeurs du schéma,

$$
\begin{aligned}
s &= \frac{q_{\mathrm{ELU}}(A)}{q_{\mathrm{ELS}}(A)} \\
s &= \frac{4{,}169}{3{,}069} \\
s &\approx 1{,}3584.
\end{aligned}
$$

La marge de conception est alors

$$
\begin{aligned}
m &= s-1 \\
m &\approx 0{,}3584.
\end{aligned}
$$

**La marge vaut environ 35,8 %**, soit 14,2 points de moins que les 50 % habituellement recherchés dans le sujet. Cette cible de conception n’est donc pas atteinte.

### QC.6

#### Solution

Le graphe de flèche à l’ELS donne un déplacement extrême de −15,53 mm dans les travées de rive AB et CD. Le signe négatif indique une déformation vers le bas. La flèche maximale en valeur absolue est donc

$$
\boxed{f_{\max}=15{,}53\ \mathrm{mm}}.
$$

### QC.7

#### Solution

Le bureau d’études retient une flèche limite de 17 mm. L’écart disponible en service est

$$
\begin{aligned}
\Delta f &= f_{\mathrm{limite}}-f_{\max} \\
\Delta f &= (17-15{,}53)\ \mathrm{mm} \\
\Delta f &= 1{,}47\ \mathrm{mm}.
\end{aligned}
$$

| Contrôle | Comparaison | Conclusion |
|---|---|---|
| Résistance en flexion à l’ELU | Taux de 0,68 inférieur à 1 | Vérifiée |
| Marge de conception en A | 35,8 % pour une cible de 50 % | Inférieure à l’attendu |
| Déformation à l’ELS | 15,53 mm sous la limite de 17 mm | Vérifiée |

**La traverse résiste et respecte le critère de flèche fixé pour l’écoulement de l’eau.** La marge de conception reste en deçà de la valeur usuelle indiquée. La validation de ces deux contrôles mécaniques ne suffit donc pas à garantir la marge souhaitée.

## Bilan

Téléo assure la liaison en **7 min** dans le modèle à vitesse maximale avec arrêt au CHU. Aux vitesses d’exploitation, les trajets restent sous les objectifs de durée et la modulation économise **3 631 kWh par jour**. Le parking et la rampe satisfont les critères étudiés. Les caméras donnent **50 pixels** par visage dans les conditions prévues. **Les deux spoilers** sont nécessaires pour valider les essais de confort thermique à l’arrêt.

À la station UPS, la simulation de l’éclairage est favorable et les deux indicateurs thermiques globaux respectent de peu leurs plafonds. **La toiture reste à améliorer** au regard de la recommandation des fabricants. La traverse IPE 140 satisfait les contrôles de résistance et de flèche, avec **une marge de conception inférieure à la cible usuelle**.
