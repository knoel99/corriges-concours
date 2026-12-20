# Bac technologique STI2D — Corrigé — sti2d nc nov2017 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/64ee7489f726f986e50f9877afecf6ad5c1e6ba8#diff-1fc0e670c2fa3a64f07eddcff44bae2ed6d5eaa4bd8cbe8a696837867c8a6892) |

## Présentation du sujet

Épreuve d'enseignements technologiques transversaux du baccalauréat STI2D, session 2017 (17ET2D, 4 h, coefficient 8, calculatrice autorisée). Elle porte sur la surveillance de la qualité de l'air extérieur par une station fixe. La première partie étudie les missions de surveillance, le garde-corps, le maintien en température et l'analyse du dioxyde de soufre. La seconde, indépendante, étudie le ruban de capture des particules PM10 et son entraînement.

## Partie 1 — La surveillance de l'air extérieur

### Étude 1 — L'exigence globale de protection de la santé publique est-elle respectée ?

### Q1.1

#### Solution

| Domaine | Deux effets de la pollution de l'air |
| --- | --- |
| Environnement | Pluies acides et contribution à l'effet de serre. |
| Économie | Dépenses pour soigner les maladies et baisse de la productivité agricole. |
| Santé | Altération de la fonction respiratoire et maladies cardiovasculaires. |

La maîtrise des polluants protège les milieux, limite les coûts et préserve la santé de la population. **Elle répond aux trois piliers du développement durable, environnemental, économique et social.**

### Q1.2

#### Solution

Les associations agréées pour la surveillance de la qualité de l'air (AASQA) doivent **surveiller** les concentrations pour détecter les dépassements des seuils réglementaires, **prévoir** leur évolution pour préparer les actions adaptées, **informer** le public 24 h sur 24 et 365 jours par an et **assister** les entreprises et collectivités en les conseillant à leur demande.

### Q1.3

#### Solution

Le barème du DT3 donne les sous-indices suivants.

| Polluant | Teneur en µg/m³ | Classe du barème en µg/m³ | Sous-indice |
| --- | ---: | --- | --- |
| NO₂ | 3,5 | 0 à 29 | **1, très bon** |
| O₃ | 121,3 | 105 à 129 | **5, moyen** |
| PM10 | 20 | 20 à 29 | **3, bon** |

L'agglomération compte 79 849 habitants, sous le seuil de 100 000 du DT3, et suit trois des quatre polluants de l'indice ATMO. Elle peut publier l'indice simplifié IQa. On retient le plus grand des trois sous-indices, soit **un IQa de 5, qualité de l'air moyenne**.

### Q1.4

#### Solution

On compare chaque moyenne horaire de NO₂ aux seuils du DT4. Un dépassement du seuil de 200 µg/m³ déclenche une information/recommandation. L'alerte est déclenchée si la moyenne horaire atteint 400 µg/m³ ou si un dépassement de 200 µg/m³ est relevé chaque jour pendant trois jours consécutifs. Dans ce second cas, elle part au premier dépassement du troisième jour. Ici, c'est la répétition sur trois jours qui déclenche l'alerte.

| Date | Message déclenché | Type | Heure de publication |
| --- | --- | --- | --- |
| 3 avril | Oui | **Information/recommandation** | 18 h et 19 h |
| 4 avril | Oui | **Information/recommandation** | 17 h, 18 h, 19 h et 20 h |
| 5 avril | Oui | **Alerte** | 20 h |

### Q1.5

#### Solution

Les relevés et la publication des indices ou des messages mettent en jeu les missions de surveillance et d'information. Pour valider l'exigence globale de protection de la santé publique, il reste à étudier les missions **prévoir et assister**.

### Étude 2 — Quelle solution constructive adopter pour protéger les intervenants sur les toits des stations fixes ?

### Q1.6

#### Solution

**On retient le mode 1** : il applique une charge horizontale répartie de $300\,\mathrm{N\,m^{-1}}$ sur la lisse supérieure, qui sert de main courante. Le mode 2 applique une force ponctuelle de $300\,\mathrm N$, alors que la résultante de la charge répartie sur 3 m vaut $300\times 3=900\,\mathrm N$. Le mode 3 charge la lisse intermédiaire et le mode 4 un élément vertical : les modes 2, 3 et 4 sont donc écartés.

### Q1.7

#### Solution

Les montants sont encastrés en pied. La charge horizontale transmise par la lisse supérieure est perpendiculaire à leur axe vertical et produit un moment de flexion au pied. La sollicitation demandée est la **flexion simple**.

### Q1.8

#### Solution

Le DT5 donne une limite d'élasticité $R_e=150\,\mathrm{MPa}$ et une contrainte maximale de von Mises $\sigma_{\max}\approx 67{,}45\,\mathrm{MPa}$. Avec le coefficient de sécurité $s=2$, la contrainte admissible vaut $R_e/s=75\,\mathrm{MPa}$.

$$\boxed{\sigma_{\max}<\frac{R_e}{s}}$$

La condition de résistance de l'alliage d'aluminium est **respectée**. Celle de l'acier et celle du composite ont été validées lors de l'étude préliminaire.

### Q1.9

#### Solution

La masse se calcule par $m=\rho V$. Avec $V=5{,}69\times10^{-3}\,\mathrm{m^3}$ et $\rho=2\,700\,\mathrm{kg\,m^{-3}}$, la masse du garde-corps en alliage d'aluminium vaut **15,4 kg** au dixième près. On multiplie cette masse par l'énergie primaire massique ($200\,\mathrm{MJ\,kg^{-1}}$) et par l'empreinte massique ($13$ kg de CO₂ par kg de matériau).

| Solution | Masse du garde-corps | Énergie de production primaire | Empreinte de production primaire |
| --- | ---: | ---: | ---: |
| Acier | 38 kg | 1 026 MJ | 72,2 kg de CO₂ |
| Alliage d'aluminium | 15,4 kg | 3 080 MJ | 200,2 kg de CO₂ |
| Composite verre-polyester | 12,6 kg | 2 016 MJ | 126 kg de CO₂ |

Pour les deux indicateurs de production primaire, **l'acier a l'impact le plus faible, suivi du composite, puis de l'alliage d'aluminium**.

### Q1.10

#### Solution

Les trois solutions respectent l'exigence de résistance. Le cahier des charges demande une masse strictement inférieure à 20 kg. Les 38 kg de l'acier écartent cette solution. L'alliage d'aluminium et le composite satisfont le critère de masse. Parmi ces deux solutions, le composite demande moins d'énergie primaire et présente une empreinte CO₂ plus faible. **On retient le composite verre-polyester.**

### Étude 3 — La température de fonctionnement des équipements d'une station fixe est-elle garantie toute l'année ?

### Q1.11

#### Solution

Pour une couche homogène, $R=e/\lambda$. Avec une épaisseur de $40\times10^{-3}\,\mathrm m$ et une conductivité de $0{,}035\,\mathrm{W\,m^{-1}\,K^{-1}}$, le polystyrène extrudé donne

$$\boxed{R_{\text{polystyrène}}\approx 1{,}143\,\mathrm{m^2\,K\,W^{-1}}}$$

On additionne les résistances des couches successives, soit $6{,}5\times10^{-3}$ pour chacun des deux parements, $1{,}143$ pour le polystyrène et $27{,}7\times10^{-3}$ pour le contreplaqué dans la même unité.

$$\boxed{R_{\mathrm{mp}}\approx 1{,}184\,\mathrm{m^2\,K\,W^{-1}}}$$

### Q1.12

#### Solution

Avec une longueur de 3 m, une largeur de 2 m et une hauteur de 2,4 m, $S_{\text{murs}}=2(3+2)\times2{,}4$ et $S_{\text{plafond}}=3\times2$. La porte est incluse dans la surface des murs, car elle a la même composition. L'écart entre 21 °C et −10 °C vaut 31 K.

$$\boxed{S_{\text{murs}}=24\,\mathrm{m^2}}$$

$$\boxed{S_{\text{plafond}}=6\,\mathrm{m^2}}$$

Avec la résistance surfacique imposée de $1{,}2\,\mathrm{m^2\,K\,W^{-1}}$, on reporte $\Delta T=31\,\mathrm K$ jusqu'à la droite de résistance, puis on remonte verticalement jusqu'à la droite de la surface considérée. On lit le flux en watts sur l'axe vertical en reportant le point horizontalement. On retrouve les lectures de l'abaque avec $\phi=S\Delta T/R$, où $R=1{,}2\,\mathrm{m^2\,K\,W^{-1}}$ est la valeur imposée, et non le $R_{\mathrm{mp}}\approx 1{,}184$ calculé à la question précédente.

$$\boxed{\phi_{\text{murs}}=620\,\mathrm W}$$

$$\boxed{\phi_{\text{plafond}}=155\,\mathrm W}$$

En ajoutant les 90 W du plancher aux pertes des murs et du plafond, on obtient

$$\boxed{\phi_{\text{local}}=865\,\mathrm W}$$

### Q1.13

#### Solution

Le rendement vérifie $\eta=P_{\mathrm u}/P_{\mathrm a}$. Avec $\eta=0{,}8$ et $P_{\mathrm a}=1\,525\,\mathrm W$, le produit $\eta P_{\mathrm a}$ donne

$$\boxed{P_{\mathrm u}=1\,220\,\mathrm W}$$

La puissance perdue est la différence $P_{\mathrm a}-P_{\mathrm u}$.

$$\boxed{P_{\text{perdue}}=305\,\mathrm W}$$

### Q1.14

#### Solution

Le flux thermique d'origine électrique additionne les 305 W dissipés par les pompes et les 385 W dissipés par les autres appareils.

$$\boxed{\phi_{\text{élec}}=690\,\mathrm W}$$

### Q1.15

#### Solution

En régime permanent, le chauffage compense les déperditions à travers les parois et celles dues au renouvellement d'air, après déduction des apports électriques. La puissance requise vaut $P_{\text{chauffage}}=\phi_{\text{local}}+\phi_{\text{air}}-\phi_{\text{élec}}$. Avec 865 W, 475 W et 690 W respectivement, on obtient

$$\boxed{P_{\text{chauffage}}=650\,\mathrm W}$$

### Q1.16

#### Solution

À −10 °C, la PAC restitue jusqu'à $2{,}3\,\mathrm{kW}$ en chauffage, pour un besoin de $0{,}650\,\mathrm{kW}$. En refroidissement, elle peut extraire jusqu'à $3{,}6\,\mathrm{kW}$, pour un besoin maximal de $1{,}635\,\mathrm{kW}$. **Dans les conditions étudiées, elle permet de maintenir le local à environ 21 °C dans les deux modes.**

### Étude 4 — L'appareil de mesure de la teneur en SO₂ respecte-t-il les contraintes de précision et d'affichage du résultat de la mesure ?

### Q1.17

#### Solution

Sur DR5, le parcours de l'échantillon passe de B vers AB dans V3, puis de A vers AB dans V2. D'après la convention de commande donnée, V2 doit être active et V3 au repos. La ligne à compléter est donc **V1 = 0, V2 = 1, V3 = 0, V4 = 0**, dans cet ordre.

### Q1.18

#### Solution

Sur le chronogramme, pendant l'injection d'air zéro, V2, V3 et V4 sont à 1 et V1 reste à 0 ; pendant l'injection du gaz étalon, toutes les vannes sont à 0. Ces états sont ceux de la procédure automatique :

| Phase | V1 | V2 | V3 | V4 |
| --- | ---: | ---: | ---: | ---: |
| Injection d'air zéro | 0 | 1 | 1 | 1 |
| Injection du gaz étalon | 0 | 0 | 0 | 0 |

Le calibrage a donc été **automatique**. La procédure manuelle ne convient pas : elle impose V1 = 1 pendant le gaz étalon et V4 = 0 pendant l'air zéro.

### Q1.19

#### Solution

La pompe prélève l'air extérieur durant $8{,}25\,\mathrm s$, avec un débit de $2\,\mathrm{L\,min^{-1}}$. Le volume vaut $V=Qt$ avec $t$ en minutes, ce qui donne $2\times 8{,}25/60=0{,}275\,\mathrm L$.

$$\boxed{V=275\,\mathrm{mL}}$$

### Q1.20

#### Solution

Le DT8 fixe le seuil d'alerte pour le SO₂ à $500\,\mathrm{\mu g\,m^{-3}}$ en moyenne horaire pendant trois heures consécutives. Cette concentration appartient à la plage de mesure de 0 à $524\,\mathrm{\mu g\,m^{-3}}$. **Le réglage permet de mesurer une teneur atteignant le seuil d'alerte.**

### Q1.21

#### Solution

Un CAN à 12 bits produit $2^{12}$ codes, du code 0 au code 4095.

$$\boxed{N=4\,096}$$

En faisant correspondre les codes extrêmes aux deux bornes de la plage de mesure, le pas de quantification est $524/(4\,096-1)$ en µg/m³.

$$\boxed{q\approx 0{,}128\,\mathrm{\mu g\,m^{-3}}}$$

### Q1.22

#### Solution

Le code 271 représente une concentration massique $C_m=271q$. En conservant le pas non arrondi, on obtient

$$\boxed{C_m\approx34{,}68\,\mathrm{\mu g\,m^{-3}}}$$

La pleine échelle de $524\,\mathrm{\mu g\,m^{-3}}$ correspond à $200\,\mathrm{ppb}$. Par proportionnalité, $C_{\mathrm{ppb}}=C_m\times200/524$ avec $C_m$ exprimée en µg/m³.

$$\boxed{C_{\mathrm{ppb}}\approx13{,}2\,\mathrm{ppb}}$$

### Q1.23

#### Solution

Pour chaque octet, on écarte les bits Start et Stop, puis on lit les huit bits de données. Le bit de poids faible est transmis en premier. On réécrit donc les bits de B7 à B0 pour lire le code en hexadécimal, puis on utilise la table ASCII du DT10.

| Octet | B7 à B0 | Hexadécimal | Caractère |
| --- | --- | --- | --- |
| 4 | $00110001$ | $\mathtt{31}$ | 1 |
| 3 | $00110011$ | $\mathtt{33}$ | 3 |
| 2 | $00101110$ | $\mathtt{2E}$ | point |
| 1 | $00110010$ | $\mathtt{32}$ | 2 |

L'extrait porte sur les octets 4 à 1, l'octet 5 étant donné égal à zéro. La chaîne affichée est **`13.2`**, soit **13,2 ppb**.

### Q1.24

#### Solution

La plage de mesure atteint $524\,\mathrm{\mu g\,m^{-3}}$, au-delà du seuil de $500\,\mathrm{\mu g\,m^{-3}}$. La résolution est d'environ $0{,}128\,\mathrm{\mu g\,m^{-3}}$, inférieure au pas maximal de $0{,}15\,\mathrm{\mu g\,m^{-3}}$. Le volume prélevé est de 275 mL pour un minimum de 250 mL, et le résultat est affiché en ppb avec une décimale. **L'analyseur satisfait les quatre exigences vérifiées.**

## Partie 2 — La capture des particules PM10

### Q2.1

#### Solution

La longueur utile du ruban est $L_{\mathrm u}=30-0{,}60=29{,}4\,\mathrm m$. Les dépôts ont un diamètre de 10 mm. En laissant un rayon à chacune des deux extrémités de la longueur utile, la distance maximale entre le premier et le dernier centre est $29{,}4-0{,}010=29{,}39\,\mathrm m$. Avec un entraxe de $0{,}022\,\mathrm m$, le nombre maximal d'intervalles vaut $\lfloor29{,}39/0{,}022\rfloor=1\,335$.

$$\boxed{N_{\text{mesures}}=1\,336}$$

Une mesure occupant 24 h, le ruban dure 1 336 jours, soit **environ 3,66 ans** sur la base de 365 jours par an.

### Q2.2

#### Solution

La courroie crantée impose la même vitesse tangentielle aux deux poulies. On a donc $d_1N_{1/0}=d_2N_{3/0}$, la poulie 2 étant solidaire de la bobine réceptrice. Le rapport des diamètres vaut $d_1/d_2=20/40$ et $N_{1/0}=1{,}8\,\mathrm{tr\,min^{-1}}$.

$$\boxed{N_{3/0}=0{,}9\,\mathrm{tr\,min^{-1}}}$$

### Q2.3

#### Solution

La vitesse d'avance est $V=(\pi/30)N_{3/0}r$, avec $N_{3/0}$ en tours par minute. Elle croît avec le rayon d'enroulement $r$. En prenant successivement 40 mm et 65 mm, on trouve

$$\boxed{V_{\min}\approx3{,}8\,\mathrm{mm\,s^{-1}}}$$

$$\boxed{V_{\max}\approx6{,}1\,\mathrm{mm\,s^{-1}}}$$

### Q2.4

#### Solution

Le nombre d'impulsions du codeur incrémental est proportionnel à l'angle parcouru. Sans glissement, le déplacement du ruban vaut $d=R\theta$ pour un angle $\theta$ en radians. **Placé sur le galet de rayon constant, le codeur mesure le déplacement indépendamment du rayon d'enroulement sur la bobine.** Le mécanisme peut ainsi arrêter l'avance au nombre d'impulsions voulu.

### Q2.5

#### Solution

Le codeur émet 180 impulsions par tour. Les 63 impulsions correspondent à $n=63/180=0{,}35$ tour du galet. Sans glissement, la longueur parcourue vaut $d_{\text{th}}=2\pi Rn$, avec $R=10\,\mathrm{mm}$.

$$\boxed{d_{\text{th}}\approx22{,}0\,\mathrm{mm}}$$

### Q2.6

#### Solution

On rapporte l'écart absolu à la valeur théorique. Pour $d_{\text{réel}}=22{,}5\,\mathrm{mm}$ et $d_{\text{th}}=7\pi\,\mathrm{mm}$, le rapport $\lvert d_{\text{réel}}-d_{\text{th}}\rvert/d_{\text{th}}$ donne

$$\boxed{\varepsilon\approx 2{,}3\,\%}$$

### Q2.7

#### Solution

À l'entraxe nominal de 22 mm, le ruban permet **1 336 mesures**, au-delà des 1 200 exigées, et dure **environ 3,66 ans**, au-delà des trois ans demandés. Le codeur sur le galet permet de contrôler l'avance malgré la variation du rayon de la bobine. Le déplacement mesuré de 22,5 mm appartient à la plage autorisée de 20,9 à 23,1 mm autour de 22 mm. **La capacité calculée et l'avance mesurée satisfont le cahier des charges.**

## Bilan

L'étude valide le garde-corps en composite, le maintien du local à 21 °C dans les conditions retenues, les caractéristiques demandées à l'analyseur SO₂ et les critères de la campagne PM10. L'exigence globale de protection de la santé publique demande encore d'étudier les missions de prévision et d'assistance.
