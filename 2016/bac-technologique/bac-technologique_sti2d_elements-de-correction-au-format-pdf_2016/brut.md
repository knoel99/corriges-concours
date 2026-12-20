# Bac technologique STI2D — Enseignements technologiques transversaux 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c9f64677908258c2b20128d6ca2207ad25875617#diff-36b0d08102008ec0c72e7723ee595d1ff02a48ace5dacdbe11401b81957a048b) |

## Présentation du sujet

L’épreuve 16ET2D d’enseignements technologiques transversaux (4 h, coefficient 8, calculatrice autorisée) étudie le théâtre du centre culturel des Quinconces au Mans. La première partie vérifie les engagements du chantier, notamment sur les émissions liées au ciment. La seconde examine l’éclairage scénique et sa commande DMX, la réverbération de la salle et le dimensionnement du monte-orchestre.

## Partie 1 — Impacts environnementaux de la construction du centre culturel

### Q1.1

#### Solution

Le DT1 prévoit une **formation qualifiante de 20 personnes au métier de coffreur-bancheur** et le **recours à des entreprises locales par la sous-traitance**. Ces deux mesures favorisent respectivement l’accès à l’emploi et l’activité économique locale pendant le chantier.

### Q1.2

#### Solution

La **décarbonatation représente 60 % des émissions** de fabrication d’après le DT2. La combustion liée à la cuisson en représente 40 %. Pour réduire les émissions de combustion, le fabricant augmente la part des combustibles alternatifs, qui atteint **30 % des combustibles utilisés**, et diminue celle des combustibles fossiles. Pour réduire les émissions de décarbonatation par tonne de ciment, il réduit la proportion de clinker et augmente celle des ajouts, tels que les laitiers ou les cendres.

### Q1.3

#### Solution

Le DT2 indique 2 800 m³ de béton pour le radier et 12 200 m³ pour les voiles et planchers.

$$
V_{\mathrm{total}}=(2\,800+12\,200)\ \mathrm{m^3}
$$

Le volume total est de **15 000 m³ de béton**, réalisé avec du ciment **CEM II/B-L 42,5 R** pour les deux ensembles.

### Q1.4

#### Solution

On multiplie le volume de béton par le dosage de ciment de 300 kg/m³.

$$
m_{\mathrm{ciment}}=300\times15\,000\ \mathrm{kg}
$$

La masse obtenue est de 4 500 000 kg, soit 4 500 t. Pour chaque ciment, le total des émissions est le produit de cette masse en tonnes par le facteur lu dans le DT2.

| Grandeur du DR1 | CEM I | CEM II/B-L |
|---|---:|---:|
| Masse de ciment (t) | 4 500 | 4 500 |
| Facteur d’émission (kg éq. CO₂/t de ciment) | 866 | 648 |
| Émissions totales (kg éq. CO₂) | 866 × 4 500 = 3 897 000 | 648 × 4 500 = 2 916 000 |

$$
\Delta M_{\mathrm{CO_2}}=(3\,897\,000-2\,916\,000)\ \text{kg éq. } \mathrm{CO_2}
$$

Le choix du CEM II/B-L évite **981 000 kg éq. CO₂** pour la quantité de ciment considérée.

### Q1.5

#### Solution

On rapporte l’économie d’émissions au total obtenu avec le CEM I.

$$
R=\frac{981\,000}{3\,897\,000}\times100\,\%
$$

La réduction est de **25,17 %**, soit 3,17 points de plus que l’objectif de 22 % du DT1. **L’engagement est respecté** sur le périmètre du calcul.

### Q1.6

#### Solution

Employer un CEM III/A compatible avec les exigences du chantier réduirait les émissions liées au ciment (461 kg éq. CO₂/t selon le DT2).  
Choisir des matériaux disponibles à proximité réduirait les trajets de livraison.  
Trier les déchets de chantier pour les valoriser limiterait les quantités envoyées en élimination.

## Partie 2 — Adaptation des infrastructures en fonction de la demande

### 2.1 Étude de l’éclairage scénique

### Q2.1.1

#### Solution

À 5 m en lumière blanche, les diamètres lus dans le DT3 sont de 1,40 m pour le projecteur à LED et de 2,16 m pour l’halogène. On modélise la tache éclairée par un disque.

$$
S=\frac{\pi D^2}{4}
$$

$$
S_{\mathrm{LED}}=\frac{\pi\times1{,}40^2}{4}\ \mathrm{m^2}
$$

$$
S_{\mathrm{hal}}=\frac{\pi\times2{,}16^2}{4}\ \mathrm{m^2}
$$

On applique le modèle d’éclairement uniforme du DR1.

$$
F=ES
$$

$$
F_e=\frac{F}{P}
$$

| Projecteur | $P$ (W) | $S$ (m²) | $E$ (lx) | $F$ (lm) | $F_e$ (lm/W) |
|---|---:|---:|---:|---:|---:|
| LED PAR64 | 21 | 1,54 | 150 | 150 × 1,54 = 231 | 231 / 21 = 11 |
| Halogène PAR64 500 W MFL | 500 | 3,66 | 947 | 947 × 3,66 ≈ 3 466 | 3 466 / 500 ≈ 6,93 |

Les flux sont évalués avec les surfaces arrondies à deux décimales comme dans le DR1. **Le projecteur à LED délivre davantage de lumens par watt.**

### Q2.1.2

#### Solution

**Le projecteur à LED est le choix le plus favorable au regard des critères de durabilité étudiés.** Il délivre environ 11 lm/W contre 6,93 lm/W pour l’halogène. Sa durée de vie annoncée de 20 000 h, contre 1 000 h, divise par vingt la fréquence de remplacement à durée d’utilisation égale.

### Q2.1.3

#### Solution

À chaque intervalle du DR1, on soustrait la tension de Data− à celle de Data+.

$$
U_{\mathrm{diff}}=U_+-U_-
$$

Le chronogramme donne **sept plateaux**, dans l’ordre suivant.

| Plateau | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| $U_{\mathrm{diff}}$ (V) | +5 | −5 | +5 | −5 | +5 | −5 | +5 |

Pendant le parasite du deuxième plateau, les tensions sont −1 V sur Data+ et 4 V sur Data−. La différence reste −5 V. Pendant le parasite du cinquième, les tensions sont 6 V et 1 V. La différence reste +5 V. Les fronts sont donc ceux des basculements logiques du DR1.

### Q2.1.4

#### Solution

Un parasite commun $p$ s’ajoute de la même façon aux deux tensions.

$$
(U_++p)-(U_-+p)=U_+-U_-
$$

**La lecture différentielle élimine une perturbation identique sur les deux fils.** Les niveaux logiques sont ainsi préservés sur le chronogramme du DR1.

### Q2.1.5

#### Solution

Les DIP 1 à 9 codent l’adresse avec des poids successifs de 1 à 256.

$$
13=8+4+1
$$

On place les **DIP 1, 3 et 4 sur ON**, les DIP 2 et 5 à 9 sur OFF. Le **DIP 10 est sur OFF** pour le mode Black-Out, qui éteint le projecteur en l’absence de signal DMX.

### Q2.1.6

#### Solution

Le rouge et le bleu sont à zéro. La consigne verte de 50 % correspond idéalement à la valeur suivante sur l’échelle de 0 à 255.

$$
V_{\mathrm{vert,idéal}}=0{,}50\times255
$$

Le résultat de 127,5 est codé par **127** dans le DR2. Pour la luminosité globale, le mode de variation occupe l’intervalle 0 à 189 d’après le DT5. Sa borne supérieure, **189**, correspond à 100 %.

| Canal du projecteur | 1 · Rouge | 2 · Vert | 3 · Bleu | 4 · Luminosité |
|---|---:|---:|---:|---:|
| Valeur à envoyer | **0** | **127** | **0** | **189** |

### Q2.1.7

#### Solution

Le débit binaire $D_b$ est l’inverse du temps $T_b$ nécessaire à l’envoi d’un bit.

$$
D_b=\frac{1}{T_b}
$$

$$
D_b=\frac{1}{4\times10^{-6}}\ \mathrm{bit/s}
$$

On obtient **250 000 bit/s**, le débit prescrit par le DT4 pour le DMX 512 : la vitesse de transmission est **conforme au protocole**.

### Q2.1.8

#### Solution

On lit les huit bits de données entre le bit de départ et les deux bits d’arrêt. Le DT4 les transmet du poids faible $D_0$ au poids fort $D_7$. Pour écrire l’octet en binaire usuel, on les place dans l’ordre inverse.

| Canal | Bits lus de $D_0$ à $D_7$ | Binaire usuel | Décimal |
|---|---|---|---:|
| 13 | 11001100 | **00110011** | **51** |
| 14 | 10011011 | **11011001** | **217** |

$$
V_{13}=2^0+2^1+2^4+2^5
$$

$$
V_{14}=2^0+2^3+2^4+2^6+2^7
$$

### Q2.1.9

#### Solution

À l’adresse 13, le premier canal reçu règle le rouge et le deuxième, le vert. Chaque composante varie sur l’échelle 0 à 255.

$$
I_{\mathrm{rouge}}=\frac{51}{255}\times100\,\%
$$

$$
I_{\mathrm{vert}}=\frac{217}{255}\times100\,\%
$$

Les consignes reçues sont **20 % pour le rouge** et **environ 85 % pour le vert**. La communication est conforme aux consignes vérifiées sur ces deux canaux.

### 2.2 Étude de la sonorisation de la salle

### Q2.2.1

#### Solution

Avec un temps de réverbération trop court, le son s’éteint vite et la salle paraît sourde. Avec un temps trop long, les réflexions prolongent le son et superposent les syllabes, ce qui dégrade l’intelligibilité. **Le réglage doit être adapté à l’usage**, la parole et la musique n’appelant pas la même réverbération.

### Q2.2.2

#### Solution

Le système actif CARMEN règle électroniquement les composantes acoustiques restituées dans la salle. Les préréglages permettent de passer rapidement d’un spectacle à l’autre, sans déplacer de panneaux ni modifier les parois à chaque changement. **Cette adaptation réduit le temps et le coût des reconfigurations entre spectacles.**

### Q2.2.3

#### Solution

Le microphone reçoit le son mesuré. La chaîne complétée du DR2 est la suivante.

| Fonction | Organe | Sortie |
|---|---|---|
| Capter | Microphone | Signal électrique analogique |
| Convertir | Convertisseur analogique/numérique (A/N) | Signal numérique |
| Traiter | Processeur numérique (DSP) | Signal numérique traité |
| Convertir | Convertisseur numérique/analogique (N/A) | Signal électrique analogique |
| Restituer | Haut-parleur | Son restitué simulant une réflexion |

### Q2.2.4

#### Solution

Le temps de réverbération est la durée nécessaire à une décroissance de 60 dB après l’arrêt de la source. Sur le relevé, la source est arrêtée vers 0,25 s à 80 dB et le niveau atteint environ 20 dB vers 1,75 s.

$$
T_R\approx(1{,}75-0{,}25)\ \mathrm{s}
$$

**Le temps de réverbération est d’environ 1,5 s**, ce qui correspond au préréglage **opéra** dans le DT7.

### 2.3 Étude du proscénium modulable (monte-orchestre)

### Q2.3.1

#### Solution

Le DT9 indique une hauteur disponible de **770 mm** pour loger le mécanisme de levée. Les deux bandes du Spiralift s’enroulent lorsque la colonne se rétracte. **Le faible encombrement en position repliée** permet de loger le système sous la plateforme tout en disposant d’une grande course verticale.

### Q2.3.2

#### Solution

Les 104 spectateurs ont une masse moyenne de 90 kg chacun. Avec $g$ valant 9,81 m/s², le poids du public est calculé par le produit de sa masse totale par $g$.

$$
F_{\mathrm{public}}=104\times90\times9{,}81\ \mathrm{N}
$$

Cela donne 91 821,6 N, soit **9 182,16 daN**. La structure a une masse de 13 350 kg d’après le DT10. On ajoute son poids pour obtenir la charge totale en statique.

$$
F_{\mathrm{stat}}=(13\,350+104\times90)\times9{,}81\ \mathrm{N}
$$

La plateforme et son public exercent un poids total de **22 278,51 daN**.

### Q2.3.3

#### Solution

Dans le modèle de répartition de charge de la question, le nombre entier $n$ de colonnes doit vérifier la condition suivante.

$$
n\geq\frac{22\,278{,}51}{4\,450}
$$

Le quotient vaut environ 5,0064. Cinq colonnes ne peuvent reprendre que 22 250 daN, tandis que six peuvent reprendre 26 700 daN. **Six Spiralift sont nécessaires.**

### Q2.3.4

#### Solution

La colonne formée par les deux bandes d’acier se déploie ou se rétracte en **translation verticale**, selon l’axe $y$ du DR3.

### Q2.3.5

#### Solution

Le DR3 modélise la conversion de la rotation d’entraînement en translation de la colonne par une **liaison hélicoïdale d’axe vertical $y$**.

### Q2.3.6

#### Solution

Les cotes du DT9 entre le niveau de rangement RP2 et le niveau scène donnent la course verticale.

$$
d=(2\,570+300+2\,330+300+330+120)\ \mathrm{mm}
$$

La course est de **5 950 mm**, soit 5,950 m. À la vitesse constante de 0,05 m/s, la durée de levée vaut le quotient de la course par la vitesse.

$$
t=\frac{5{,}950}{0{,}05}\ \mathrm{s}
$$

**La montée dure 119 s**, soit 1 min 59 s. Le maximum de 3 min du DT10 est respecté.

### Q2.3.7

#### Solution

Les organes à identifier sur le DR3, dans l’ordre de la transmission pour une branche, sont les suivants.

- **Motoréducteur** constitué du moteur triphasé et de son réducteur.
- **Accouplement élastique** en sortie du motoréducteur.
- **Renvoi d’angle** de rapport 1.
- **Transmission par roues dentées et chaîne**, de la roue menante de 21 dents à la roue menée de 54 dents.
- **Spiralift**, qui transmet l’effort à la colonne d’élévation puis à la plateforme.

La chaîne globale comporte **deux motoréducteurs synchronisés et six Spiralift**.

### Q2.3.8

#### Solution

La levée a lieu sans public. La masse à déplacer comprend la structure de 13 350 kg et la charge maximale en mouvement de 10 000 kg. Dans le modèle de levée à vitesse constante, l’effort équivaut au poids de l’ensemble.

$$
F_{\mathrm{levée}}=(13\,350+10\,000)\times9{,}81\ \mathrm{N}
$$

L’effort vaut 229 063,5 N. La puissance utile en translation est le produit de l’effort et de la vitesse.

$$
P_{\mathrm{Mont\ orche}}=229\,063{,}5\times0{,}05\ \mathrm{W}
$$

Il faut reporter **11,45 kW** à la sortie des Spiralift, côté monte-orchestre, sur le DR3.

### Q2.3.9

#### Solution

Le rendement total entre les arbres de sortie des motoréducteurs et la plateforme est le produit des rendements du renvoi d’angle, de la transmission par chaîne et du Spiralift.

$$
\eta_{\mathrm{chaîne}}=0{,}98\times0{,}96\times0{,}70
$$

Il vaut 0,65856, soit environ 0,66. On ramène la puissance utile à l’entrée de cette chaîne.

$$
P_{2\mathrm{Motred}}=\frac{P_{\mathrm{Mont\ orche}}}{\eta_{\mathrm{chaîne}}}
$$

$$
P_{2\mathrm{Motred}}=\frac{11\,453{,}175}{0{,}65856}\ \mathrm{W}
$$

Dans le modèle symétrique, la puissance se répartit également entre les deux motoréducteurs synchronisés.

$$
P_{\mathrm{Motred}}=\frac{P_{2\mathrm{Motred}}}{2}
$$

Il faut **environ 17,39 kW au total**, soit **8,70 kW par arbre de sortie**.

### Q2.3.10

#### Solution

Un tour du pignon d’entraînement fait avancer la colonne de 52,9 mm. En utilisant des millimètres pour la vitesse linéaire et le pas, on obtient la fréquence de rotation en tours par seconde.

$$
N_{\mathrm{Spiralift}}=\frac{v}{p}
$$

$$
N_{\mathrm{Spiralift}}=\frac{50}{52{,}9}\ \mathrm{tr/s}
$$

On obtient **0,945 tr/s**. En multipliant par 60, la vitesse à reporter sur le DR3 est d’environ **56,7 tr/min**.

### Q2.3.11

#### Solution

Le renvoi d’angle a un rapport de 1. Pour la transmission par chaîne, le rapport de vitesse de la roue menée à la roue menante est le rapport inverse de leurs nombres de dents.

$$
r=\frac{Z_{\mathrm{menante}}}{Z_{\mathrm{menée}}}
$$

$$
r=\frac{21}{54}
$$

Le rapport est bien voisin de 0,39. On calcule la vitesse requise à la sortie du motoréducteur en gardant les valeurs intermédiaires non arrondies.

$$
N_{\mathrm{Motred}}=\frac{N_{\mathrm{Spiralift}}}{r}
$$

$$
N_{\mathrm{Motred}}=\frac{60\times50/52{,}9}{21/54}\ \mathrm{tr/min}
$$

La vitesse requise est d’environ **145,8 tr/min**.

### Q2.3.12

#### Solution

Chaque moteur fournit 11 kW au nominal. Le réducteur a un rendement de 0,90.

$$
P_{\mathrm{disponible}}=11\times0{,}90\ \mathrm{kW}
$$

La puissance nominale disponible en sortie est de **9,9 kW par motoréducteur**, au-dessus des 8,70 kW requis à la vitesse de référence. La vitesse nominale de **152 tr/min** en alimentation directe dépasse légèrement les quelque 146 tr/min requis. La vitesse de levée théorique à ce régime se déduit du rapport et du pas du DR3.

$$
v_{\mathrm{nom}}=\frac{152}{60}\times\frac{21}{54}\times0{,}0529\ \mathrm{m/s}
$$

Avec environ 0,0521 m/s, la montée prend environ 114 s à vitesse constante. La puissance par arbre, calculée en appliquant la relation de Q2.3.9 à cette vitesse, est d’environ 9,06 kW. **Les deux motoréducteurs sont dimensionnés pour lever la charge maximale en moins de 3 min.**

### 2.4 Synthèse partie 2

### Q2.4.1

#### Solution

**La salle adapte ses équipements à chaque spectacle.** Les LED PAR64 fournissent plus de lumens par watt et leurs remplacements sont moins fréquents. Le DMX permet de régler à distance les effets lumineux. Les cellules actives CARMEN changent rapidement la réverbération, ce qui évite de reconfigurer matériellement la salle entre les spectacles. Enfin, le Spiralift rend le proscénium modulable malgré le faible espace disponible sous la plateforme. Son faible bruit et son entretien limité conviennent au fonctionnement régulier du théâtre.

## Bilan

Le remplacement du CEM I par le CEM II/B-L réduit de 25,17 % les émissions associées au ciment étudié. Les LED offrent une efficacité lumineuse supérieure et le relevé DMX confirme le débit et les valeurs rouge et verte contrôlées. Le réglage acoustique mesuré correspond à l’opéra. Six colonnes sont nécessaires en statique et les deux motoréducteurs satisfont le dimensionnement de la levée sans public.
