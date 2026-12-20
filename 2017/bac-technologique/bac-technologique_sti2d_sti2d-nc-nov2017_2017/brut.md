# Bac technologique STI2D — sti2d nc nov2017 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a4adb0ed9ce0e59ca84ad2f3a5aad1fbff5e3dcc#diff-42965f42167c0667a2aa417bb41dcc51fbe883dc71fc2695e9b9f2d3ba4ed3cb) |

## Présentation du sujet

L’épreuve d’enseignements technologiques transversaux de Nouvelle-Calédonie porte sur la **surveillance de la qualité de l’air extérieur**. Elle dure 4 h, avec calculatrice autorisée. Les deux parties sont indépendantes.

La première partie (3 h) étudie les messages adressés au public, le garde-corps d’une station fixe, la régulation de la température du local et l’analyse du dioxyde de soufre. La seconde (1 h) vérifie l’autonomie et l’avance du ruban filtrant d’un analyseur de particules PM10.

## Partie 1 — La surveillance de l’air extérieur

## Étude 1 — L’exigence globale de protection de la santé publique est-elle respectée ?

### Q1.1
#### Solution

Le DT1 fournit les exemples suivants pour le DR1.

| Catégorie | Premier impact | Second impact |
|---|---|---|
| Environnementale | Le dioxyde de soufre participe aux pluies acides. | L’ozone contribue à l’effet de serre. |
| Économique | Le traitement des maladies liées à la pollution augmente les dépenses de santé. | La pollution réduit la productivité agricole. |
| Sociale | Les particules altèrent la fonction respiratoire. | Le dioxyde d’azote augmente la sensibilité des bronches des enfants aux infections. |

Le suivi des concentrations permet de prévenir les populations exposées et d’orienter les actions de réduction des émissions. Il contribue ainsi à **protéger la santé, à préserver les milieux pour les générations futures et à limiter les coûts collectifs**.

### Q1.2
#### Solution

Le DT2 associe quatre exigences fonctionnelles à la mission de protection des associations agréées de surveillance de la qualité de l’air (AASQA).

- **Surveiller** les polluants pour détecter les dépassements des seuils réglementaires.
- **Prévoir** l’évolution des concentrations pour adapter les actions à mener.
- **Informer** le public 24 h sur 24, 365 jours par an.
- **Assister** les entreprises et les collectivités en les conseillant à leur demande.

### Q1.3
#### Solution

La lecture de chaque colonne du DT3 donne les indices suivants.

| Polluant | Concentration en $\mu\mathrm{g}\cdot\mathrm{m}^{-3}$ | Classe du DT3 dans la même unité | Indice |
|---|---:|---|---:|
| $\mathrm{NO_2}$ | 3,5 | 0 à 29 | **1** |
| $\mathrm{O_3}$ | 121,3 | 105 à 129 | **5** |
| PM10 | 20 | 20 à 29 | **3** |

Avec 79 849 habitants, l’agglomération se situe sous le seuil de 100 000 habitants. Le DT3 autorise alors un IQa fondé sur un à trois polluants. Seuls trois des quatre polluants nécessaires à l’indice ATMO sont mesurés ici.

L’indice publié est le plus grand des trois indices. L’ozone fixe donc **l’IQa à 5**, avec le qualificatif **« Moyen »**.

### Q1.4
#### Solution

D’après le DT4, une moyenne horaire supérieure à 200 et inférieure à $400\ \mu\mathrm{g}\cdot\mathrm{m}^{-3}$ entraîne un message d’information et de recommandation, sauf si le critère d’alerte sur trois jours est rempli. L’alerte se déclenche dès que la moyenne atteint 400 dans cette unité ou dès le premier dépassement du seuil d’information le troisième jour consécutif.

| Date du DR2 | Message déclenché | Type de message | Heures de publication |
|---|---|---|---|
| 3 avril 2017 | Oui | Information/recommandation | **18 h et 19 h** |
| 4 avril 2017 | Oui | Information/recommandation | **17 h, 18 h, 19 h et 20 h** |
| 5 avril 2017 | Oui | Alerte | **20 h** |

Aucune moyenne n’atteint 400. Le 5 avril à 20 h, le dépassement de 200 est le premier de la journée et valide le critère des **trois jours consécutifs**.

### Q1.5
#### Solution

Les exemples vérifient le calcul d’un indice et le déclenchement de messages pour le $\mathrm{NO_2}$. Restent à étudier **la prévision**, par analyse des données et modélisation des tendances, et **l’assistance** aux entreprises et collectivités. Il faut aussi vérifier que la surveillance et les procédures couvrent tous les polluants suivis et que **la publication est continue** toute l’année.

## Étude 2 — Quelle solution constructive adopter pour protéger les intervenants sur les toits des stations fixes ?

### Q1.6
#### Solution

Le **mode 1** est le seul qui répartit une charge horizontale de $300\ \mathrm{N}\cdot\mathrm{m}^{-1}$ sur toute la lisse supérieure. Pour une longueur de 3 m, la résultante a pour intensité $F=fL$.

$$\boxed{F=900\ \mathrm{N}}$$

### Q1.7
#### Solution

Chaque montant est encastré à sa base et reçoit en partie haute un effort transversal. Il se courbe comme le montre la déformée du DT5. Il est sollicité en **flexion simple**.

### Q1.8
#### Solution

Pour l’alliage d’aluminium, le DT5 indique une limite élastique de $150\,000\,000\ \mathrm{Pa}$ et une contrainte maximale de $67\,448\,000\ \mathrm{Pa}$, soit respectivement **150 MPa** et **67,448 MPa**.

Avec le coefficient de sécurité $s=2$, la contrainte admissible vaut $R_e/s$.

$$\sigma_{\mathrm{adm}}=\frac{150}{2}\ \mathrm{MPa}$$

$$67{,}448\ \mathrm{MPa}<75\ \mathrm{MPa}$$

Sur le DR3, entourer **« Respectée »** dans la colonne de l’alliage d’aluminium.

### Q1.9
#### Solution

La masse du garde-corps vaut $m=\rho V$. Avec les données du DR3, on obtient

$$m=2\,700\times 5{,}69\times 10^{-3}\ \mathrm{kg}=15{,}363\ \mathrm{kg}$$

On multiplie la masse de calcul de 15,363 kg par l’énergie primaire massique de $200\ \mathrm{MJ/kg}$ et par l’empreinte de 13 kg de $\mathrm{CO_2}$ par kilogramme d’alliage. On arrondit les résultats pour le DR3.

| Grandeur du DR3 | Acier | Alliage d’aluminium | Composite |
|---|---:|---:|---:|
| Masse (kg) | 38 | **15,4** | 12,6 |
| Énergie de production primaire (MJ) | 1 026 | **3 073** | 2 016 |
| Empreinte de production primaire (kg de $\mathrm{CO_2}$) | 72,2 | **199,7** | 126 |

Pour les deux indicateurs de production primaire, **l’acier a le plus faible impact, suivi du composite puis de l’alliage d’aluminium**.

### Q1.10
#### Solution

Les trois solutions satisfont au critère de résistance. L’acier dépasse la limite de 20 kg. Parmi les deux autres solutions, le composite consomme moins d’énergie primaire et émet moins de $\mathrm{CO_2}$ à la production. On retient **le garde-corps en composite fibre de verre et polyester de 12,6 kg**.

## Étude 3 — La température de fonctionnement des équipements d’une station fixe est-elle garantie toute l’année ?

### Q1.11
#### Solution

La résistance thermique surfacique d’une couche est $R=e/\lambda$. Pour les 40 mm de polystyrène extrudé,

$$R=\frac{0{,}040}{0{,}035}\ \mathrm{m^2\cdot K\cdot W^{-1}}$$

$$\boxed{R\approx 1{,}14\ \mathrm{m^2\cdot K\cdot W^{-1}}}$$

Les résistances des quatre couches traversées successivement s’ajoutent.

$$R_{\mathrm{mp}}=\left(\frac{0{,}040}{0{,}035}+2\times 0{,}0065+0{,}0277\right)\mathrm{m^2\cdot K\cdot W^{-1}}$$

$$\boxed{R_{\mathrm{mp}}\approx 1{,}18\ \mathrm{m^2\cdot K\cdot W^{-1}}}$$

### Q1.12
#### Solution

Le DT6 donne une longueur de 3 m, une largeur de 2 m et une hauteur de 2,40 m. La porte est incluse dans le mur. Pour le DR4, la surface des murs est le périmètre multiplié par la hauteur, et celle du plafond est le produit de la longueur par la largeur.

$$S_{\mathrm{mur}}=2(3+2)\times 2{,}40\ \mathrm{m^2}$$

$$S_{\mathrm{plafond}}=3\times 2\ \mathrm{m^2}$$

L’écart de température vaut $21-(-10)$, soit **31 K**. Sur l’abaque, on part de 31 K, on rejoint horizontalement la droite de résistance $1{,}2\ \mathrm{m^2\cdot K\cdot W^{-1}}$ puis on remonte jusqu’aux droites des surfaces considérées (la droite de 24 m² n’est pas tracée : on l’interpole entre celles de 20 et 25 m²). La lecture des flux se fait vers la gauche. Elle concorde avec $\phi=S\Delta T/R_{\mathrm{mp}}$.

| Paroi | Surface extérieure | Flux de déperdition |
|---|---:|---:|
| Murs | **24 m²** | **620 W** |
| Plafond | **6 m²** | **155 W** |
| Plancher | — | 90 W (donné) |

$$\phi_{\mathrm{local}}=\phi_{\mathrm{mur}}+\phi_{\mathrm{plafond}}+\phi_{\mathrm{plancher}}$$

$$\boxed{\phi_{\mathrm{local}}\approx 865\ \mathrm{W}}$$

### Q1.13
#### Solution

La puissance utile des pompes est $P_u=\eta P_a$. On applique le rendement de 0,8 aux 1 525 W absorbés.

$$\boxed{P_u=1\,220\ \mathrm{W}}$$

La différence entre puissance absorbée et puissance utile donne les pertes.

$$P_{\mathrm{perdue}}=P_a-P_u$$

$$\boxed{P_{\mathrm{perdue}}=305\ \mathrm{W}}$$

### Q1.14
#### Solution

Les pompes et les autres appareils dissipent de la chaleur dans le local.

$$\phi_{\text{élec}}=P_{\mathrm{perdue}}+385\ \mathrm{W}$$

$$\boxed{\phi_{\text{élec}}=690\ \mathrm{W}}$$

### Q1.15
#### Solution

En régime permanent, la pompe à chaleur (PAC) compense les pertes des parois et du renouvellement d’air, déduction faite des apports électriques.

$$P_{\mathrm{chauffage}}=\phi_{\mathrm{local}}+\phi_{\mathrm{air}}-\phi_{\text{élec}}$$

$$P_{\mathrm{chauffage}}=(865+475-690)\ \mathrm{W}$$

$$\boxed{P_{\mathrm{chauffage}}\approx 650\ \mathrm{W}}$$

### Q1.16
#### Solution

| Mode | Besoin maximal | Puissance maximale restituée (DT7) |
|---|---:|---:|
| Chauffage à −10 °C | 650 W | 2 300 W |
| Réfrigération | 1 635 W | 3 600 W |

Les deux puissances disponibles dépassent les besoins. **La PAC peut maintenir le local près de 21 °C toute l’année dans les conditions de dimensionnement du sujet.**

## Étude 4 — L’appareil de mesure de la teneur en SO₂ respecte-t-il les contraintes de précision et d’affichage du résultat de la mesure ?

### Q1.17
#### Solution

Sur le trajet indiqué en rouge dans le DR5, l’air extérieur entre par B dans V3 et ressort par AB. V3 est donc au repos. L’air passe ensuite de A vers AB dans V2, qui doit être active.

| Phase | V1 | V2 | V3 | V4 |
|---|---:|---:|---:|---:|
| Mesure d’un échantillon d’air | 0 | **1** | **0** | 0 |

### Q1.18
#### Solution

Dans l’ordre V1, V2, V3, V4, le chronogramme donne **0 1 1 1** pour l’air zéro puis **0 0 0 0** pour le gaz étalon. V4 est active pendant l’envoi d’air zéro et V1 reste au repos pendant l’envoi du gaz étalon. Ces deux états caractérisent le **calibrage automatique**.

### Q1.19
#### Solution

Après le calibrage, V2 reste active pendant 8,25 s. Le volume prélevé est le produit du débit par la durée exprimée en minutes.

$$V=2\times\frac{8{,}25}{60}\ \mathrm{L}$$

$$\boxed{V=275\ \mathrm{mL}}$$

### Q1.20
#### Solution

D’après le DT8, le seuil d’alerte du $\mathrm{SO_2}$ est de $500\ \mu\mathrm{g}\cdot\mathrm{m}^{-3}$ en moyenne horaire pendant trois heures consécutives. La gamme s’étend de 0 à $524\ \mu\mathrm{g}\cdot\mathrm{m}^{-3}$. **Le seuil est mesurable**. Le déclenchement de l’alerte demande ensuite de vérifier la durée du dépassement.

### Q1.21
#### Solution

Sur 12 bits, le convertisseur analogique-numérique (CAN) fournit $2^{12}$ combinaisons, soit **4 096 valeurs distinctes**, de 0 à 4 095.

On associe les extrémités de la gamme aux codes 0 et 4 095. Le pas de concentration est donc

$$q=\frac{524}{4\,095}\ \mu\mathrm{g}\cdot\mathrm{m}^{-3}$$

$$\boxed{q\approx 0{,}128\ \mu\mathrm{g}\cdot\mathrm{m}^{-3}}$$

### Q1.22
#### Solution

Au code 271, la concentration vaut $271q$. Sa valeur en ppb s’obtient avec la même fraction de la pleine échelle de 200 ppb.

$$C=\frac{271\times 524}{4\,095}\ \mu\mathrm{g}\cdot\mathrm{m}^{-3}$$

$$\boxed{C\approx 34{,}68\ \mu\mathrm{g}\cdot\mathrm{m}^{-3}}$$

$$C_{\mathrm{ppb}}=\frac{271\times 200}{4\,095}\ \mathrm{ppb}$$

$$\boxed{C_{\mathrm{ppb}}\approx 13{,}24\ \mathrm{ppb}}$$

### Q1.23
#### Solution

D’après le DT9, on écarte les bits de départ et d’arrêt. Les huit bits reçus de B0 à B7 sont inscrits de B7 à B0 sur le DR6. Le DT10 fournit les caractères.

| DR6 | Octet 4 | Octet 3 | Octet 2 | Octet 1 |
|---|---|---|---|---|
| Bits reçus de B0 à B7 | `10001100` | `11001100` | `01110100` | `01001100` |
| Binaire de B7 à B0 | `00110001` | `00110011` | `00101110` | `00110010` |
| Hexadécimal | `31` | `33` | `2E` | `32` |
| ASCII | `1` | `3` | `.` | `2` |

Les quatre caractères donnent `13.2`. **La valeur affichée est 13,2 ppb**, en accord avec la mesure arrondie au dixième.

### Q1.24
#### Solution

| Exigence | Vérification |
|---|---|
| Précision de $0{,}15\ \mu\mathrm{g}\cdot\mathrm{m}^{-3}$ | Le pas de numérisation de $0{,}128\ \mu\mathrm{g}\cdot\mathrm{m}^{-3}$ est plus fin. |
| Échantillon d’au moins 250 mL | La pompe prélève 275 mL. |
| Seuil d’alerte accessible | Le seuil de 500 est inférieur au maximum de $524\ \mu\mathrm{g}\cdot\mathrm{m}^{-3}$. |
| Affichage en ppb à une décimale | La trame code 13,2 ppb. |

**Les quatre exigences sont satisfaites** dans le modèle du sujet, qui évalue la précision par le pas du CAN.

## Partie 2 — La capture des particules PM10

### Q2.1
#### Solution

La longueur utilisable est la longueur totale diminuée des 60 cm neutralisés, soit **29 400 mm**. D’après le DT11, un dépôt occupe 10 mm et les centres de deux dépôts successifs sont distants de 22 mm. Pour $n$ dépôts, il faut donc

$$10+22(n-1)\leq 29\,400$$

Le premier dépôt tient sur le ruban et il reste de la place pour 1 335 intervalles complets. On peut réaliser **1 336 mesures**. À raison d’une mesure par jour, la durée de vie est de 1 336 jours.

$$D=\frac{1\,336}{365}\ \mathrm{ans}$$

$$\boxed{D\approx 3{,}66\ \mathrm{ans}}$$

### Q2.2
#### Solution

La courroie crantée impose une même vitesse périphérique aux deux poulies. La poulie 2 est solidaire de la bobine 3 (DT14). Avec les diamètres du DT12,

$$N_{3/0}=N_{1/0}\frac{d_1}{d_2}$$

$$N_{3/0}=1{,}8\times\frac{20}{40}\ \mathrm{tr/min}$$

$$\boxed{N_{3/0}=0{,}9\ \mathrm{tr/min}}$$

### Q2.3
#### Solution

Le DT13 donne $V=\pi N_{3/0}r/30$. À vitesse de rotation constante, la vitesse d’avance augmente avec le rayon d’enroulement.

| Rayon | Calcul en $\mathrm{m/s}$ | Vitesse d’avance |
|---|---|---|
| 40 mm | $\pi\times 0{,}9\times 0{,}040/30$ | **3,77 mm/s** au minimum |
| 65 mm | $\pi\times 0{,}9\times 0{,}065/30$ | **6,13 mm/s** au maximum |

### Q2.4
#### Solution

Une durée de marche fixe donnerait un déplacement croissant avec le remplissage de la bobine. Le codeur incrémental délivre un nombre d’impulsions proportionnel à l’angle parcouru. Sur le **galet de rayon constant de 10 mm**, chaque impulsion correspond, sans glissement, à une même longueur de ruban. Il suffit donc d’arrêter l’entraînement **au nombre d’impulsions fixé**, quel que soit le rayon de la bobine.

### Q2.5
#### Solution

Les 63 impulsions correspondent à $63/180$ de tour du galet. Le déplacement est la fraction correspondante de sa circonférence.

$$d_{\mathrm{th}}=2\pi R\frac{63}{180}$$

$$d_{\mathrm{th}}=7\pi\ \mathrm{mm}$$

$$\boxed{d_{\mathrm{th}}\approx 21{,}99\ \mathrm{mm}}$$

### Q2.6
#### Solution

En prenant le déplacement théorique comme référence, on obtient

$$\varepsilon=\frac{\lvert d_{\mathrm{mes}}-d_{\mathrm{th}}\rvert}{d_{\mathrm{th}}}\times 100\,\%$$

$$\varepsilon=\frac{22{,}5-7\pi}{7\pi}\times 100\,\%$$

$$\boxed{\varepsilon\approx 2{,}31\,\%}$$

### Q2.7
#### Solution

Le ruban autorise **1 336 mesures** au pas nominal, soit **3,66 ans** à un cycle par jour. Les minima de 1 200 mesures et de trois ans sont dépassés. Le codeur permet de régler l’avance malgré la variation du rayon de la bobine. Les **22,5 mm** mesurés s’écartent de 2,27 % des 22 mm prescrits et restent dans la plage de **20,9 à 23,1 mm** autorisée à 5 % près. **Le système permet donc la campagne prévue.**

## Bilan

La surveillance conduit à un **IQa de 5** et à une **alerte au dioxyde d’azote le 5 avril à 20 h** pour les relevés étudiés. Le garde-corps retenu est en **composite**. La PAC couvre les besoins en chaud et en froid. L’analyseur de dioxyde de soufre affiche **13,2 ppb** et le ruban de l’analyseur de PM10 satisfait aux critères de capacité et d’espacement.
