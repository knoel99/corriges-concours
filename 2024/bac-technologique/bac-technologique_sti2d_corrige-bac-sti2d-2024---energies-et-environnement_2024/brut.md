# Bac technologique STI2D — Énergies et Environnement 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f2b494d08048c225e40470464068368cdd46dc29#diff-fc8aaf597a8d90d31de0541174d9876e1f061b561603d71914bd5e3465a5d978) |

## Présentation du sujet

Téléo relie l’université Paul-Sabatier (UPS) à l’Oncopole en desservant le CHU de Rangueil. L’étude porte sur les performances de cette liaison de 3 km et sur le fonctionnement du téléphérique lorsque la traction ou l’alimentation électrique principale fait défaut.

L’épreuve dure **4 heures**. Les parties 1 à 5 forment la partie commune (29 questions, 12 points). Elles traitent de la mobilité, de l’énergie de traction, de l’accessibilité, de la vidéoprotection et du confort thermique. Les parties A à D constituent la spécialité Énergies et Environnement (21 questions, 8 points). Elles portent sur le retour en gare, les deux stockages embarqués et le balisage solaire.

## Partie 1 — Le téléphérique de Toulouse est-il une solution de mobilité urbaine durable et environnementale ?

### Q1.1

#### Solution

En 2019, **la voiture reste majoritaire** en France métropolitaine avec 63 % des déplacements. Selon le DT2, sa part passe de 65 % en 2008 à 63 % en 2019, soit **une baisse de 2 points**. Celle des transports en commun progresse de 8 % à 9 %, soit **une hausse de 1 point**.

### Q1.2

#### Solution

L’exigence 11 du DT1 fixe un débit de **1 500 voyageurs par heure et par sens**, extensible à **2 000** par ajout de cabines. La vitesse maximale doit atteindre **7,5 m/s** sur les **3 km** entre l’UPS et l’Oncopole.

Dans le DT3, seule la **télécabine tricâble 3S** atteint 3 000 m. Elle accepte 7,5 m/s et jusqu’à 4 500 voyageurs par heure et par sens. La solution bicâble, pourtant compatible avec la vitesse, est limitée à 1 500 m. Téléo utilise donc deux câbles porteurs et un câble tracteur.

### Q1.3

#### Solution

Le temps de parcours comprend le déplacement et un arrêt au CHU.

$$t=\frac{d}{v}+t_{\text{arrêt}}$$

$$t=\left(\frac{3\,000}{7{,}5}+20\right)\,\mathrm{s}$$

Les 420 s représentent **7 min**. Le gain vaut $t_{\mathrm{voiture}}-t$.

| Circulation | Durée en voiture | Gain en téléphérique |
|---|---:|---:|
| Normale | 14 min | **7 min** |
| Heure de pointe | 28 min | **21 min** |

La durée est donc divisée par deux en circulation normale et par quatre en pointe.

### Q1.4

#### Solution

Le DT4 donne 300 g de CO₂ par passager et par kilomètre en voiture et 10 g en téléphérique.

$$r=\frac{e_{\mathrm{voiture}}}{e_{\text{téléphérique}}}$$

$$r=\frac{300}{10}$$

$$\boxed{r=30}$$

**Le facteur 30 par passager-kilomètre confirme la valeur annoncée par Tisséo dans le DT5.**

### Q1.5

#### Solution

**Téléo offre une liaison plus rapide et moins émettrice.** Il dessert les trois gares sans subir les embouteillages de la rocade et fait gagner jusqu’à 21 min sur le trajet étudié. Le téléphérique présente les émissions par passager-kilomètre les plus faibles des modes comparés dans le DT4. Le report de trajets automobiles vers Téléo contribue donc à réduire les émissions et le trafic routier.

## Partie 2 — Quelles solutions mettre en œuvre pour optimiser la consommation énergétique du téléphérique ?

### Q2.1

#### Solution

Le DT6 montre **deux moteurs**, M1 et M2, et **trois poulies** en contact avec le câble tracteur. **Deux poulies peuvent être motrices**. La troisième, mobile, dévie le câble pour régler sa tension et assurer son adhérence.

### Q2.2

#### Solution

Les flux à inscrire sur le DR1 sont les suivants, dans le sens de circulation de l’énergie.

| Emplacement | Système 1 | Système 2 |
|---|---|---|
| Entrée du variateur | Énergie électrique | Énergie électrique |
| Du variateur au moteur | Énergie électrique modulée | Énergie électrique modulée |
| Du moteur au réducteur | Énergie mécanique de rotation | Pas de réducteur |
| Vers la poulie | Énergie mécanique de rotation adaptée par le réducteur | Énergie mécanique de rotation adaptée dès la sortie du moteur |

**Le moteur sans balais du système 2 entraîne directement la poulie.**

### Q2.3

#### Solution

Le rendement global est le produit des rendements successifs.

$$r_1=\eta_{\mathrm{var}}\eta_{\mathrm{asynchrone}}\eta_{\text{réd}}$$

$$r_1=0{,}97\times0{,}96\times0{,}92$$

$$\boxed{r_1\approx85{,}7\,\%}$$

$$r_2=\eta_{\mathrm{var}}\eta_{\text{sans balais}}$$

$$r_2=0{,}97\times0{,}95$$

$$\boxed{r_2=92{,}15\,\%}$$

**Le système 2 en prise directe est préférable.** La suppression des pertes du réducteur compense le rendement légèrement inférieur de son moteur. À puissance utile identique, il absorbe moins de puissance électrique.

### Q2.4

#### Solution

Le dernier retour à une vitesse nulle sur le DT7 correspond à l’arrivée à l’Oncopole. La durée de référence en voiture est de 14 min, soit 840 s.

| DR3 | Vitesse 1, heures normales | Vitesse 2, heures de pointe |
|---|---:|---:|
| Vitesse maximale | 6 m/s | **6,8 m/s** |
| Durée du trajet | 560 s (donnée du DR3) | **Entre 500 et 510 s** (lecture du DT7) |
| Comparaison à 840 s | Inférieure | **Inférieure** |

### Q2.5

#### Solution

Le rayon de la poulie est la moitié de son diamètre de 4,55 m, soit 2,275 m. En l’absence de glissement, $v_2=R\omega_2$.

$$\omega_2=\frac{v_2}{R}$$

$$\omega_2=\frac{6{,}8}{2{,}275}\,\mathrm{rad\,s^{-1}}$$

$$\boxed{\omega_2\approx2{,}99\,\mathrm{rad\,s^{-1}}}$$

### Q2.6

#### Solution

En prise directe, le moteur fournit à la poulie un couple de 307 kN·m. On garde la valeur non arrondie de la vitesse angulaire.

$$P_2=C\omega_2$$

$$P_2=307\times\frac{6{,}8}{2{,}275}\,\mathrm{kW}$$

$$\boxed{P_2\approx917{,}6\,\mathrm{kW}}$$

La puissance annoncée est vérifiée.

### Q2.7

#### Solution

Pour les deux plages horaires, l’énoncé fixe le rendement de l’ensemble variateur-moteur à 95 %. La puissance absorbée par l’ensemble vaut donc

$$P_{a2}=\frac{P_2}{\eta}$$

$$P_{a2}\approx\frac{917{,}6}{0{,}95}\,\mathrm{kW}$$

$$\boxed{P_{a2}\approx965{,}9\,\mathrm{kW}}$$

### Q2.8

#### Solution

La marche à la vitesse 2 dure deux heures par jour.

$$E_2=P_{a2}\Delta t_2$$

$$E_2\approx965{,}9\times2\,\mathrm{kWh}$$

$$\boxed{E_2\approx1\,931{,}8\,\mathrm{kWh}}$$

Le tableau du DR3 rassemble les résultats pour le moteur actif.

| Grandeur | Vitesse 1 | Vitesse 2 |
|---|---:|---:|
| Vitesse angulaire de la poulie | 2,64 rad/s | 2,99 rad/s |
| Puissance mécanique | 809,67 kW | 917,6 kW |
| Puissance électrique absorbée | 852,28 kW | 965,9 kW |
| Énergie quotidienne de la plage | 13 636,55 kWh | 1 931,8 kWh |

### Q2.9

#### Solution

Les bilans journaliers fournis pour les deux stratégies donnent l’économie d’énergie suivante.

$$\Delta E=E_{\text{vitesse maximale}}-E_{\text{deux vitesses}}$$

$$\Delta E=(19\,200-15\,569)\,\mathrm{kWh}$$

On économise **3 631 kWh par jour**. Pour un prix unitaire TTC $p$ de 0,075 €/kWh, le gain journalier vaut

$$G=p\,\Delta E$$

$$G=0{,}075\times3\,631\,\text{euros}$$

Le produit vaut 272,325 €. Au centime près, l’économie réalisée est donc de **272,33 € par jour**.

### Q2.10

#### Solution

**La prise directe réduit les pertes de transmission et la modulation de vitesse réduit l’énergie consommée aux heures creuses.** L’économie liée à la modulation représente environ 18,9 % des 19 200 kWh de référence. Les parcours durent 560 s en heures normales et entre 500 et 510 s en pointe. Ils respectent les limites respectives de 12 et 10 min du DT1 et restent plus courts que les 14 min en voiture en circulation normale.

## Partie 3 — Comment faciliter l’accès du Téléo aux personnes à mobilité réduite (P.M.R.) ?

### Q3.1

#### Solution

Le plan du parking de l’Oncopole (DT8) permet de compléter le DR4.

| Exigence | Conforme | Justification |
|---|:---:|---|
| Situation | Oui | Les dix places adaptées sont proches de la rampe d’accès au quai. |
| Repérage | Oui | Le marquage au sol et les panneaux verticaux sont indiqués. |
| Nombre | Oui | $500\times0{,}02=10$ places requises et présentes, plus une place à l’arrêt minute. |
| Dévers | Oui | Le maximum de 1,75 % est inférieur à 2 %. |
| Largeur | Oui | Les places ont la largeur minimale de 3,30 m. |
| Longueur | Oui | Elles mesurent 5 m. La place en épi de l’arrêt minute mesure 6,25 m, soit une surlongueur de 1,25 m pour 1,20 m requis. |
| Atteinte et usage | Oui | Les bornes basses disposent d’un interphone vidéo permettant de voir le conducteur. |

**Les cinq familles d’exigences sont satisfaites.**

### Q3.2

#### Solution

Entre les profils 1N et 6N, la dénivelée est la différence des altitudes et la distance horizontale est la somme des cinq intervalles du DT9.

$$H=(145{,}649-144{,}414)\,\mathrm{m}$$

$$L=(7{,}310+4{,}700+7{,}680+4{,}700+7{,}680)\,\mathrm{m}$$

La pente moyenne en pourcentage vaut

$$p=100\frac{H}{L}$$

$$p=100\frac{1{,}235}{32{,}070}$$

$$\boxed{p\approx3{,}85\,\%}$$

### Q3.3

#### Solution

Les cinq rubriques du DR4 sont validées et la pente moyenne de la rampe nord, 3,85 %, reste inférieure au maximum de 6 %. **La zone est conforme pour les critères étudiés.** Le profil simplifié ne permet pas de vérifier d’éventuels ressauts ni la hauteur des garde-corps.

## Partie 4 — Comment identifier une personne à distance ?

### Q4.1

#### Solution

Le masque `255.255.0.0` conserve les deux premiers octets du réseau `172.20.0.0/16`. On peut compléter le DR2 avec **quatre adresses distinctes et libres**.

| Caméra | Adresse IPv4 et préfixe |
|---|---|
| V_CHU01 | `172.20.0.31/16` |
| V_CHU02 | `172.20.0.32/16` |
| V_CHU03 | `172.20.0.33/16` |
| V_CHU04 | `172.20.0.34/16` |

### Q4.2

#### Solution

Le préfixe `/16` laisse 16 bits sur 32 pour les hôtes. On retire l’adresse du réseau et celle de diffusion.

$$N=2^{32-16}-2$$

$$\boxed{N=65\,534\ \text{hôtes}}$$

**Le masque convient aux 280 caméras** et laisse de la place pour le routeur, le serveur et le poste de vigie.

### Q4.3

#### Solution

L’axe de la caméra partage l’angle de vue de 70° en deux angles de 35°. À la distance $d$ des portes, le côté opposé à ce demi-angle vaut la moitié de la largeur $L$.

$$L=2d\tan\left(\frac{\alpha}{2}\right)$$

$$L=2\times6\times\tan(35^\circ)\,\mathrm{m}$$

$$\boxed{L\approx8{,}40\,\mathrm{m}}$$

### Q4.4

#### Solution

La largeur imposée pour la suite est de 8,5 m, soit 850 cm. Pour $N$ pixels horizontaux, la largeur représentée par pixel est

$$\ell=\frac{L}{N}$$

$$\ell=\frac{850}{2\,688}\,\mathrm{cm/pixel}$$

$$\boxed{\ell\approx0{,}316\,\mathrm{cm/pixel}}$$

### Q4.5

#### Solution

L’exigence 20 du DT1 porte sur **l’identification dans de bonnes conditions**. Le DT10 impose alors **au moins 40 pixels horizontaux** sur la largeur du visage.

### Q4.6

#### Solution

Avec la valeur de 0,32 cm par pixel donnée pour cette question, un visage de largeur $l$ couvre horizontalement

$$n=\frac{l}{\ell}$$

$$n=\frac{16}{0{,}32}$$

**Le visage occupe 50 pixels**, soit 10 de plus que le minimum requis. Le critère d’identification dans de bonnes conditions est satisfait.

## Partie 5 — Comment assurer le confort thermique des passagers dans une cabine ?

### Q5.1

#### Solution

Par temps chaud, l’exigence 22 du DT1 limite la surchauffe $\Delta T=T_{\mathrm{int}}-T_{\mathrm{ext}}$ à **+2 °C en fonctionnement normal** et à **+5 °C en arrêt prolongé**.

### Q5.2

#### Solution

Sur le DR5, l’avant est à gauche. En présence de passagers, les **deux ventilateurs bas VB soufflent vers l’intérieur**.

| Flux à représenter | Fonctionnement normal | Arrêt prolongé |
|---|---|---|
| Grilles avant, haute et basse | Entrée → | Entrée → |
| Grilles arrière, haute et basse | Sortie → | Entrée ← |
| VB avant et arrière | Vers le centre → ← | Vers le centre → ← |
| Ventilateur de toit VEX | Arrêté, aucune flèche de sortie | Rejet vertical vers l’extérieur ↑ |

En marche, le déplacement assure le rejet à l’arrière. **À l’arrêt, VEX extrait l’air par le toit.**

### Q5.3

#### Solution

Avec 1 pour une présence détectée (DP) ou un ventilateur en marche, on obtient la table du DR5.

| Mode | B1 | B0 | DP | VB | VEX |
|---|---:|---:|---:|---:|---:|
| Normal | 0 | 0 | 0 | 0 | 0 |
| Normal | 0 | 0 | 1 | 1 | 0 |
| Arrêt prolongé | 0 | 1 | 0 | 0 | 0 |
| Arrêt prolongé | 0 | 1 | 1 | 1 | 1 |
| Extraction | 1 | 0 | 0 | 1 | 1 |
| Extraction | 1 | 0 | 1 | 1 | 1 |
| Parking | 1 | 1 | 0 | 0 | 0 |
| Parking | 1 | 1 | 1 | 0 | 0 |

**VB suit DP en mode normal et en arrêt prolongé.** Il fonctionne toujours en extraction et reste arrêté en parking.

### Q5.4

#### Solution

Les actions à placer sur les branches du DR6 sont données dans l’ordre des tests.

```text
Répéter
    Si mode NORMAL
        Si présence de passagers
            Activer VB
        Sinon
            Arrêter VB
        Fin si
        Arrêter VEX
    Sinon si mode ARRÊT PROLONGÉ
        Si présence de passagers
            Activer VB
            Activer VEX
        Sinon
            Arrêter VB
            Arrêter VEX
        Fin si
    Sinon si mode EXTRACTION
        Activer VB
        Activer VEX
    Sinon (mode PARKING)
        Arrêter VB
        Arrêter VEX
    Fin si
Fin répéter
```

**Chaque branche fixe les deux commandes avant le retour au premier test.**

### Q5.5

#### Solution

Avec 37,5 °C à l’extérieur, les températures intérieures maximales sont de 39,5 °C en marche et de 42,5 °C à l’arrêt. Les essais du DT11 donnent les écarts suivants par rapport à l’extérieur.

| Essai | Spoilers en place | Écart en marche | Écart à l’arrêt | Deux exigences respectées |
|---|---|---:|---:|:---:|
| 1 | Aucun | +1,0 °C | +6,5 °C | Non |
| 2 | Arrière seul | +0,5 °C | +5,2 °C | Non |
| 3 | Avant seul | +1,0 °C | +5,2 °C | Non |
| 4 | Avant et arrière | +0,2 °C | +4,5 °C | Oui |

Les quatre configurations satisfont le critère en marche. **Seul l’essai 4, avec les deux spoilers, satisfait aussi le critère à l’arrêt** avec 42 °C pour un maximum de 42,5 °C.

## Partie A — Comment ramener en gare les usagers lors d’une défaillance sur le système motorisé principal d’entraînement du câble tracteur ou d’un défaut d’alimentation en énergie électrique ?

### QA.1

#### Solution

Le DTS1 distingue trois modes d’entraînement du câble tracteur.

| Mode | Moteurs en service | Transmission |
|---|---|---|
| L0, principal | **M1 seul, M2 seul ou les deux à puissance réduite** | M1 entraîne directement la poulie 1 et M2 la poulie 2. |
| L1, secours | **M11 et M12** | Les deux motoréducteurs entraînent la poulie 1 par pignons et couronne. |
| L2, secours | **M21 et M22** | Les deux motoréducteurs entraînent la poulie 2 par pignons et couronne. |

### QA.2

#### Solution

Le DTS2 identifie **quatre sources électriques**.

| Source | Utilisation possible |
|---|---|
| Arrivée Enedis 1, principale | L0 et alimentation des circuits de secours |
| Arrivée Enedis 2, de secours | L0 et alimentation des circuits de secours |
| Groupe électrogène principal GE1 | Secours L1 |
| Groupe électrogène de sécurité GE2 | Secours L2 |

Les modes L1 et L2 peuvent ainsi disposer chacun de leur propre groupe en cas d’indisponibilité du réseau.

### QA.3

#### Solution

En mode L0, les deux disjoncteurs d’arrivée sont verrouillés entre eux. DIS1 à DIS4 alimentent les variateurs de M1 et DIS5 à DIS8 ceux de M2. Le DRS1 se complète ainsi.

| Cas en L0 | DIS1_1 | DIS2_1 | DIS1 à DIS4 | DIS5 à DIS8 |
|---|---|---|---|---|
| M1 et M2 sur Enedis 1 | Fermé | Ouvert | Fermés | Fermés |
| M1 seul sur Enedis 1 | Fermé | Ouvert | Fermés | Ouverts |
| M2 seul sur Enedis 2 | Ouvert | Fermé | Ouverts | Fermés |

**Une seule arrivée alimente les départs des moteurs sélectionnés.**

### QA.4

#### Solution

Le besoin de service attendu est l’exigence **1.3 « Assurer une continuité de service »** du DTS3. Elle se décline en deux exigences de redondance, l’une pour l’alimentation électrique (18), l’autre pour la chaîne d’entraînement (19).

### QA.5

#### Solution

Si un moteur principal est indisponible, l’autre peut entraîner seul le câble. Si l’entraînement principal est hors service, les motoréducteurs de L1 ou de L2 peuvent ramener les cabines à vitesse réduite, à 1,5 m/s. Une défaillance d’alimentation peut être compensée par l’autre arrivée ou par le groupe du mode de secours retenu.

**La double redondance permet le retour en gare des usagers pour les défaillances envisagées**, même lorsque la vitesse normale ne peut plus être maintenue.

## Partie B — Comment déterminer la valeur de la super-capacité de stockage de l’énergie électrique à embarquer dans la cabine ?

### QB.1

#### Solution

Lors du passage en gare, les tensions à reporter sur le DRS2 sont les suivantes. AC désigne une tension alternative et DC une tension continue.

| Convertisseur | Entrée | Sortie et utilisation |
|---|---|---|
| Redresseur en gare | 400 V AC monophasé | **69 V DC** aux rails, aux frotteurs et aux bornes de la super-capacité chargée |
| Régulateur de charge | 69 V DC au maximum | **27,2 V DC** pour la charge des batteries, l’éclairage et la ventilation |
| Régulateur de l’électronique | 27,2 V DC en fonctionnement normal | **24 V DC** pour les réseaux CRSE et RMS, le client Wi-Fi et l’automate |

### QB.2

#### Solution

À 5 m/s, le DTS4 indique 400 s entre l’Oncopole et le CHU et 186 s entre le CHU et l’UPS. **L’intervalle le plus long entre deux recharges est donc de 400 s, sur le tronçon Oncopole–CHU.**

### QB.3

#### Solution

D’après le DTS5, la ventilation et l’éclairage absorbent ensemble $8{,}75+1{,}9$ A sous 27,2 V. Les autres récepteurs absorbent $3{,}8+1{,}9$ A sous 24 V. On additionne les puissances des deux groupes.

$$E_1=(U_a I_a+U_b I_b)\Delta t$$

$$E_1=(27{,}2\times10{,}65+24\times5{,}7)\times400\,\mathrm{J}$$

$$\boxed{E_1=170{,}592\,\mathrm{kJ}}$$

### QB.4

#### Solution

À la consommation des récepteurs s’ajoutent les 6,74 kJ nécessaires à la recharge de la batterie.

$$E_{\mathrm{totale}}=E_1+E_2$$

$$E_{\mathrm{totale}}=(170{,}592+6{,}74)\,\mathrm{kJ}$$

$$\boxed{E_{\mathrm{totale}}=177{,}332\,\mathrm{kJ}}$$

### QB.5

#### Solution

Le DTS6 montre **deux supercondensateurs de 130 F en parallèle**. Ils sont soumis à la même tension et leurs capacités s’additionnent.

$$C_{\text{installée}}=C_1+C_2$$

$$\boxed{C_{\text{installée}}=260\,\mathrm{F}}$$

### QB.6

#### Solution

La capacité garantie pendant dix ans est au moins égale à 80 % de la valeur initiale.

$$C_{\min}=0{,}80\,C_{\text{installée}}$$

$$C_{\min}=0{,}80\times260\,\mathrm{F}$$

$$\boxed{C_{\min}=208\,\mathrm{F}}$$

Le bureau d’études impose 206 F. **La solution convient** avec une marge minimale de 2 F.

## Partie C — Comment justifier le choix des batteries embarquées dans la cabine ?

### QC.1

#### Solution

En mode secours, tous les récepteurs fonctionnent sous 24 V. La durée de 1 h 45 min représente 1,75 h.

$$Q_1=\left(\sum_i I_i\right)\Delta t$$

$$Q_1=(25{,}8+1{,}2+3{,}8+1{,}9)\times1{,}75\,\mathrm{Ah}$$

Le courant moyen de 32,7 A nécessite 57,225 Ah. En arrondissant à l’unité supérieure, on retient **58 Ah**.

### QC.2

#### Solution

Le client Wi-Fi et l’automate nécessitent encore 9 Ah pendant les 4 h 45 d’interruption d’exploitation.

$$Q_{\mathrm{totale}}=Q_1+Q_2$$

$$Q_{\mathrm{totale}}=(58+9)\,\mathrm{Ah}$$

$$\boxed{Q_{\mathrm{totale}}=67\,\mathrm{Ah}}$$

### QC.3

#### Solution

D’après le DTS6, chaque batterie LiFePO₄ présente une **tension nominale de 12 V continus et une capacité de 125 Ah**. En série, les tensions s’ajoutent.

$$U_{\mathrm{parc}}=U_1+U_2$$

$$\boxed{U_{\mathrm{parc}}=24\,\mathrm{V}}$$

La tension obtenue convient aux récepteurs en mode secours.

### QC.4

#### Solution

Le même courant traverse les deux batteries en série pendant la même durée. **La capacité du parc reste de 125 Ah.**

### QC.5

#### Solution

On applique la réserve de 50 % à l’ensemble des besoins.

$$Q_{\mathrm{requise}}=(1+0{,}50)\,Q_{\mathrm{totale}}$$

$$Q_{\mathrm{requise}}=1{,}50\times67\,\mathrm{Ah}$$

$$\boxed{Q_{\mathrm{requise}}=100{,}5\,\mathrm{Ah}}$$

**Le parc de 24 V et 125 Ah convient.** Sa capacité dépasse de 24,5 Ah le besoin majoré pour les 1 h 45 de secours et les 4 h 45 d’alimentation du client Wi-Fi et de l’automate.

## Partie D — Comment fournir l’alimentation en énergie électrique de l’éclairage de sécurité installé sur les cavaliers servant de balisage de câbles ?

### QD.1

#### Solution

Les caractéristiques du module de 50 Wc (DTS8) donnent les huit paramètres du bloc photovoltaïque du DRS3.

| Paramètre | Valeur |
|---|---:|
| Puissance maximale | **50 W** |
| Cellules par module | 36 |
| Tension à vide $V_{\mathrm{oc}}$ | 21,8 V |
| Courant de court-circuit $I_{\mathrm{sc}}$ | 3,2 A |
| Tension au point de puissance maximale $V_{\mathrm{mp}}$ | 17,5 V |
| Courant au point de puissance maximale $I_{\mathrm{mp}}$ | 2,9 A |
| Coefficient de température de $V_{\mathrm{oc}}$ | −0,36 %/°C |
| Coefficient de température de $I_{\mathrm{sc}}$ | +0,05 %/°C |

### QD.2

#### Solution

La batterie du kit solaire est au **plomb-acide** (DTS7). Les valeurs à saisir dans le DRS3 sont **12 V** pour la tension nominale, **32 Ah** pour la capacité et **100 %** pour l’état de charge initial. Le temps de réponse déjà renseigné reste à 30 s.

### QD.3

#### Solution

La lampe allumée absorbe 250 mA, soit 0,25 A, sous 12 V. La loi d’Ohm donne la résistance équivalente à ce point de fonctionnement.

$$R=\frac{U}{I}$$

$$R=\frac{12}{0{,}25}\,\Omega$$

$$\boxed{R=48\,\Omega}$$

On choisit une **branche de type R** et on saisit **48** dans le champ de résistance du DRS3.

### QD.4

#### Solution

Le DTS9 donne **100 % de charge à 16 h au début de la simulation et 100 % à 16 h le lendemain**. Après la décharge nocturne, la batterie retrouve sa pleine charge au cours de la journée. **Le kit compense en 24 h la consommation de la nuit** dans les conditions défavorables simulées.

### QD.5

#### Solution

Pendant l’allumage de la lampe, l’état de charge passe de 100 % à environ 89 %. On retient par prudence une consommation de **12 % de la capacité par nuit**. Pour six nuits sans recharge et à consommation identique, la fraction consommée vaut

$$d_6=6\,d_{\mathrm{nuit}}$$

$$d_6=6\times12\,\%$$

$$\boxed{d_6=72\,\%}$$

Il reste donc environ **28 % de charge** en partant d’une batterie pleine. **L’autonomie minimale de six jours est respectée dans ce modèle.**

## Bilan

Téléo réduit la durée des trajets et les émissions par passager-kilomètre. La prise directe et l’adaptation de la vitesse aux heures d’affluence limitent la consommation. Le parking, la rampe et la résolution des caméras satisfont les critères contrôlés. Le maintien des deux spoilers est nécessaire pour respecter la limite thermique à l’arrêt.

Les entraînements de secours permettent de ramener les passagers en gare. Pour l’alimentation embarquée, les **208 F garantis** couvrent les 206 F requis et le parc de **125 Ah** dépasse les 100,5 Ah demandés avec réserve. Le kit solaire du balisage satisfait les deux critères étudiés de recharge et d’autonomie.
