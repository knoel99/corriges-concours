# BTS CIM — E4 : conception préliminaire d’un système microtechnique — 20-CDE4CP-ME1 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b75ab201598fbe88d379c78e82544db6148dbda4#diff-b83e2122715a96dcf3053be03f8478b92717d46205f2c9ce5e15705f3279312d) |

## Présentation du sujet

L’épreuve E4 de conception préliminaire d’un système microtechnique dure quatre heures et a un coefficient de 2. Elle porte sur une imprimante qui réalise par transfert thermique des étiquettes de 3,5 à 24 mm de largeur, à une vitesse nominale de 30 mm/s. Après l’impression sur le ruban translucide, l’assemblage avec le ruban adhésif protège l’encre, puis les lames découpent l’étiquette.

Les 34 questions étudient successivement l’identification de la cassette, l’avance des rubans et sa commande, le traitement de l’information, le choix et la motorisation du coupe-étiquette, le repérage de sa position initiale et l’autonomie. Les tracés et les lectures graphiques s’appuient sur le PDF du sujet, en complément de son extraction texte.

## Activité 1 — Conception de l’acquisition « couleur de cassette »

### Q1

#### Solution

Chaque détecteur fournit deux états. Avec $n$ détecteurs, on dispose de $2^n$ codes. Quatre détecteurs donnent 16 codes, cinq en donnent 32. **Cinq détecteurs sont nécessaires.**

### Q2

#### Solution

Sur le DR2, garder **ENTRÉE** et **LOGIQUE**. Le microcontrôleur lit chacun des deux états du contact sous la forme d’un niveau bas ou haut.

### Q3

#### Solution

Relier la résistance de rappel de $100\ \mathrm{k\Omega}$ entre **3V3 et PA0**, puis le détecteur entre **PA0 et la masse**.

| État du capot | Contact | Tension sur PA0 |
|---|---|---|
| Absence de puits | Fermé | $0\ \mathrm V$ |
| Présence d’un puits | Ouvert | $3{,}3\ \mathrm V$ |

## Activité 2 — Validation du moteur d’entraînement des rubans

### Q4

#### Solution

La dimension d’un élément chauffant dans le sens de l’avance est $b=0{,}180\ \mathrm{mm}$. Avec un taux de recouvrement $k$ de 20 %, la largeur commune aux colonnes vaut $\Delta s=kb$.

$$\boxed{\Delta s=0{,}036\ \mathrm{mm}}$$

L’écart entre deux impressions vaut $X_{\mathrm{dépl}}=b-\Delta s$.

$$\boxed{X_{\mathrm{dépl}}=0{,}144\ \mathrm{mm}}$$

### Q5

#### Solution

Sans glissement, le déplacement du ruban est la longueur de l’arc parcouru sur le galet de rayon $R_2=7\ \mathrm{mm}$. Pour le recouvrement $\Delta s$, l’angle en degrés vaut

$$\Delta\Theta_2=\frac{180}{\pi}\frac{\Delta s}{R_2}$$

$$\boxed{\Delta\Theta_2\simeq 0{,}295^\circ}$$

### Q6

#### Solution

Un pas moteur de $\Delta\Theta_m=15^\circ$ produit au galet le déplacement unitaire de la Q5. Le rapport en valeur absolue est donc

$$i_2=\frac{\Delta\Theta_2}{\Delta\Theta_m}$$

$$\boxed{i_2\simeq 0{,}0196}$$

Ce rapport est proche de $1/51$.

### Q7

#### Solution

L’avance utile imposée correspond à l’angle $\Theta_2=(180/\pi)X_{\mathrm{dépl}}/R_2$ en degrés.

$$\boxed{\Theta_2\simeq 1{,}179^\circ}$$

Le nombre de pas est $n=\Theta_2/\Delta\Theta_2$. Le rapport des arcs donne directement $n=0{,}144/0{,}036$. **Il faut quatre pas moteur entre deux colonnes imprimées.**

### Q8

#### Solution

Un tour du galet fait avancer le ruban de $\pi D_2$. Pour une vitesse $v$ exprimée en millimètres par seconde, la fréquence de rotation en tours par minute vaut

$$N_{\mathrm{galet\,2}}=\frac{60v}{\pi D_2}$$

$$\boxed{N_{\mathrm{galet\,2}}\simeq 40{,}9\ \mathrm{tr/min}}$$

### Q9

#### Solution

Avec le rapport imposé $i_2=1/51$, on obtient

$$N_{\mathrm{moteur}}=\frac{N_{\mathrm{galet\,2}}}{i_2}$$

$$\boxed{N_{\mathrm{moteur}}\simeq 2\,087\ \mathrm{tr/min}}$$

Le moteur effectue $n_{\mathrm{tr}}=24$ pas par tour.

$$f_{\mathrm{pas}}=\frac{n_{\mathrm{tr}}N_{\mathrm{moteur}}}{60}$$

$$\boxed{f_{\mathrm{pas}}\simeq 835\ \mathrm{pas/s}}$$

### Q10

#### Solution

Le rendement $\eta_{g2}$ est le rapport de la puissance utile du galet 2 à la puissance que le moteur fournit à cette branche. En utilisant la valeur absolue du rapport de vitesses, il vient

$$C_{\mathrm{moteur},2}=\frac{C_{\mathrm{galet\,2}}\,i_2}{\eta_{g2}}$$

$$\boxed{C_{\mathrm{moteur},2}\simeq 1{,}57\ \mathrm{mN\,m}}$$

Le calcul utilise $C_{\mathrm{galet\,2}}=56\ \mathrm{mN\,m}$ et $\eta_{g2}=0{,}7$.

### Q11

#### Solution

Sur le DR2, placer le point d’abscisse **835 pas/s** et d’ordonnée **40** sur l’échelle de gauche, car le couple total imposé de $4\ \mathrm{mN\,m}$ représente 40 unités de $10^{-4}\ \mathrm{N\,m}$. Le point est sous la courbe *pull-in*, qui indique environ $12\ \mathrm{mN\,m}$ à cette fréquence, et sous la courbe *pull-out*. **Le moteur convient en régime établi et au démarrage ou à l’arrêt selon le diagramme fourni.**

## Activité 3 — Conception de la commande du moteur d’entraînement des rubans

### Q12

#### Solution

Les sorties du microcontrôleur délivrent des signaux logiques à $3{,}3\ \mathrm V$ sous $4\ \mathrm{mA}$ au maximum. Les phases nécessitent une alimentation de puissance de $9\ \mathrm V$ et un courant de $210\ \mathrm{mA}$ chacune. **Le BD6380 reçoit la commande logique et commute l’alimentation moteur.** Ses ponts en H inversent le courant dans les bobinages et sa régulation en limite l’amplitude.

### Q13

#### Solution

Le DT16 donne les broches du BD6380. Le DT10 identifie les fils du moteur. Sur le DR3, réaliser les connexions suivantes.

| Broche | Signal | Connexion |
|---|---|---|
| 9 | VM1 | VH, alimentation moteur 9 à 12 V |
| 10 | OUT1A | A1, fil noir |
| 11 | OUT1B | A3, fil marron |
| 14 | OUT2B | B3, fil jaune |
| 15 | OUT2A | B1, fil orange |
| 16 | VM2 | VH, alimentation moteur 9 à 12 V |
| 24 | VCC | Alimentation logique 3,3 V |
| 23 | VREF | En l’air |

### Q14

#### Solution

Sur le DR3, chaque résistance de mesure vaut $R_{\mathrm{sense}}=0{,}68\ \mathrm{\Omega}$. Au seuil de régulation, la tension SENSE égale la consigne commune aux entrées VLIM1 et VLIM2.

$$U_{\mathrm{MCU\_VREF}}=R_{\mathrm{sense}}I_{\mathrm{phase}}$$

$$\boxed{U_{\mathrm{MCU\_VREF}}\simeq 0{,}143\ \mathrm V}$$

### Q15

#### Solution

Utiliser **une sortie analogique en tension**, fournie par un convertisseur numérique-analogique, pour établir la consigne de $0{,}143\ \mathrm V$. Le sujet ne décrit pas ce convertisseur : le microcontrôleur n’annonce que des sorties logiques à 3,3 V. S’il n’en possède pas, une **sortie MLI (PWM)** de rapport cyclique $0{,}143/3{,}3\approx 4{,}3\ \%$, lissée par un filtre passe-bas RC, donne la même tension moyenne.

## Activité 4 — Conception de la communication et du traitement de l’information

### Q16

#### Solution

Le nombre de lignes vaut $N_{\mathrm{ligne}}=L_{\mathrm{étiquette}}/X_{\mathrm{dépl}}$.

$$\boxed{N_{\mathrm{ligne}}=500}$$

Parmi les formats proposés, **l’entier de 16 bits** est le plus petit qui représente 500. Un octet non signé s’arrête à 255.

### Q17

#### Solution

Dans l’ordre horaire du DT10, les combinaisons 3 et 4 complètent les lignes $n=2$ et $n=3$ du DR4. On code un signe positif par 1 et un signe négatif par 0, puis on range les bits suivant l’ordre du port B.

| $n$ | PB[n] | PB3 (B3, jaune) | PB2 (B1, orange) | PB1 (A3, marron) | PB0 (A1, noir) |
|---|---|---|---|---|---|
| 2 | **0110** | 0 | 1 | 1 | 0 |
| 3 | **1010** | 1 | 0 | 1 | 0 |

### Q18

#### Solution

Initialiser $N_{\mathrm{ligne}}$ à 500 à l’entrée de la tâche. Sur le DR4, compléter les trois cases de haut en bas.

| Case | Inscription | Effet |
|---|---|---|
| Test après la temporisation | **$n=4$ ?** | Après les quatre sorties PB[0] à PB[3], imprimer la ligne $N_{\mathrm{ligne}}$. Sinon, écrire PB[n] sur les quatre bits de poids faible. |
| Traitement après l’impression | **$N_{\mathrm{ligne}}\leftarrow N_{\mathrm{ligne}}-1$** | Décompter la ligne imprimée. |
| Test final | **$N_{\mathrm{ligne}}=0$ ?** | Terminer si oui. Sinon, remettre $n$ à zéro et passer à la ligne suivante. |

La simulation de cet algorigramme conserve la temporisation de **1,15 ms par pas** inscrite sur le DR4.

### Q19

#### Solution

Le schéma du TD5 présente un transistor NPN côté masse. Avec **CMD_LED à l’état logique 1**, il sature et permet au courant de circuler de 3V3_BV à la masse à travers $R$ et la DEL D1. **D1 est allumée à l’état haut.**

### Q20

#### Solution

À saturation, la tension collecteur-émetteur est supposée nulle. La loi des mailles donne

$$R=\frac{U_{\mathrm{3V3\_BV}}-V_f}{I_f}$$

À $3{,}3\ \mathrm V$ d’alimentation, $2{,}2\ \mathrm V$ de tension directe et $15\ \mathrm{mA}$ de courant, on obtient

$$\boxed{R\simeq 73{,}3\ \mathrm{\Omega}}$$

### Q21

#### Solution

Les valeurs E12 encadrant la résistance calculée sont $68\ \mathrm{\Omega}$ et $82\ \mathrm{\Omega}$. La valeur la plus proche est **$68\ \mathrm{\Omega}$**. Le courant obtenu avec le modèle du sujet est d’environ $16{,}2\ \mathrm{mA}$.

### Q22

#### Solution

La puissance dissipée avec la résistance normalisée vaut

$$P_R=\frac{(U_{\mathrm{3V3\_BV}}-V_f)^2}{R}$$

$$P_R\simeq 17{,}8\ \mathrm{mW}$$

En appliquant le facteur de sécurité, la puissance admissible du boîtier doit atteindre $2P_R$, soit $35{,}6\ \mathrm{mW}$. **Le boîtier 0402 convient.** C’est le plus petit du DT15 et il admet $62{,}5\ \mathrm{mW}$.

## Activité 5 — Choix du système de coupe de l’étiquette

### Q23

#### Solution

Les trois solutions utilisent le même réducteur jusqu’à la roue 3. Les efforts de coupe sont identiques dans les simulations du DT11 au DT13. Une notation argumentée sur quatre est la suivante.

| Critère du DR5 | 1 — Engrenage cylindrique | 2 — Pignon-crémaillère | 3 — Excentrique et rainure oblongue |
|---|---|---|---|
| Inversion du moteur | **1**. L’inversion ramène la lame pivotante après la coupe. | **1**. L’inversion ramène la lame en translation après la coupe. | **4**. Un tour dans le même sens entraîne l’aller et le retour. |
| Couple sur la roue 3 | **1**. Environ $372\ \mathrm{mN\,m}$. | **3**. Environ $80{,}6\ \mathrm{mN\,m}$. | **4**. Maximum simulé d’environ $41{,}2\ \mathrm{mN\,m}$. |
| Complexité relative | **3**. La denture à intégrer à la lame s’ajoute à son guidage en pivot. | **2**. La crémaillère et le guidage en translation demandent de tenir l’alignement sur toute la course. | **3**. La lame est sur pivot, avec un axe excentré et une rainure oblongue à réaliser. |
| Somme | **5** | **6** | **11** |
| Classement | **3e** | **2e** | **1re** |

**Choix de la solution 3.** L’excentrique réalise le cycle dans un seul sens et demande le couple maximal le plus faible. La deuxième solution se classe devant la première grâce à son couple plus faible.

## Activité 6 — Choix de l’actionneur de la chaîne d’énergie du coupe étiquette

### Q24

#### Solution

**24.1 — Direction et sens de l’effort**

En modélisant le contact sans frottement, tracer en C sur le DR6 une flèche **perpendiculaire à la rainure, vers le bas et la droite, dans les deux cas**. L’excentrique est à droite et tourne dans le sens horaire sur la figure a. Il est à gauche et tourne dans le sens trigonométrique sur la figure b. Dans les deux configurations, son action tend à faire pivoter la lame dans le sens horaire et équilibre le moment de l’effort de coupe.

**24.2 — Effort exercé en C**

On isole la lame. L’action au pivot en B a un moment nul en B. L’effort en A est perpendiculaire à $BA$ et l’effort en C est perpendiculaire à $BC$ dans les positions étudiées. En prenant le sens trigonométrique positif, l’équilibre des moments en B s’écrit

$$F_A\,AB-\lVert\vec C_{3\to4}\rVert\,BC=0$$

On en déduit

$$\lVert\vec C_{3\to4}\rVert=\frac{F_A\,AB}{BC}$$

Dans la figure a, $BC$ vaut $BD+e$, soit $57\ \mathrm{mm}$.

$$\boxed{\lVert\vec C_{3\to4}\rVert_a\simeq 4{,}18\ \mathrm N}$$

Dans la figure b, $BC$ vaut $BD-e$, soit $39\ \mathrm{mm}$.

$$\boxed{\lVert\vec C_{3\to4}\rVert_b\simeq 6{,}10\ \mathrm N}$$

**24.3 — Couple d’entraînement de la roue**

Sur la roue isolée, l’action en C est l’opposée de $\vec C_{3\to4}$. Elle est perpendiculaire à $DC$, de longueur $e$. Le couple d’entraînement équilibre son moment en D.

$$\lvert C_{\mathrm{red}}\rvert=e\lVert\vec C_{3\to4}\rVert$$

$$\boxed{\lvert C_{\mathrm{red},a}\rvert\simeq 37{,}6\ \mathrm{mN\,m}}$$

$$\boxed{\lvert C_{\mathrm{red},b}\rvert\simeq 54{,}9\ \mathrm{mN\,m}}$$

Le couple d’entraînement est horaire en a et trigonométrique en b.

### Q25

#### Solution

La configuration a, **roue excentrique en sens horaire**, demande le plus faible couple. Les trois engrènements extérieurs du TD6 inversent chacun le sens de rotation. Vu du même côté des axes, **le moteur doit tourner en sens trigonométrique**.

### Q26

#### Solution

Le réducteur comprend trois engrènements et trois pivots, ceux des mobiles 1 et 2 et de la roue 3 par rapport au bâti. Le bilan va de l’arbre du moteur à la roue 3.

$$\eta_g=\eta_{\mathrm{eng}}^3\eta_{\mathrm{pivot}}^3$$

$$\boxed{\eta_g\simeq 0{,}625}$$

### Q27

#### Solution

Un engrènement extérieur donne l’opposé du quotient du nombre de dents du menant par celui du mené. Les roues et pignons d’un même mobile tournent ensemble. En orientant les trois axes d’engrènement de façon identique, le rapport de réduction algébrique est

$$r=-\frac{Z_{\mathrm{pignon\,moteur}}}{Z_{\mathrm{1roue}}}\frac{Z_{\mathrm{1pignon}}}{Z_{\mathrm{2roue}}}\frac{Z_{\mathrm{2pignon}}}{Z_{\mathrm{3roue}}}$$

$$r=-\frac{14}{63}\frac{14}{76}\frac{14}{64}$$

$$\boxed{r\simeq -0{,}00895}$$

Le rapport en valeur absolue est voisin de $1/112$.

### Q28

#### Solution

Le rapport des puissances mécaniques vaut $\eta_g$. Avec le couple de sortie imposé $C_{\mathrm{red}}=37\ \mathrm{mN\,m}$, le couple moteur en valeur absolue vaut

$$C_m=\frac{\lvert r\rvert C_{\mathrm{red}}}{\eta_g}$$

$$\boxed{C_m\simeq 0{,}530\ \mathrm{mN\,m}}$$

### Q29

#### Solution

Le DT6 impose un cycle de découpe d’au plus $t_{\max}=2\ \mathrm s$. Un tour en deux secondes impose à la roue une fréquence minimale de $30\ \mathrm{tr/min}$. La fréquence moteur minimale en tours par minute est

$$N_{m,\min}=\frac{60}{t_{\max}\lvert r\rvert}$$

$$\boxed{N_{m,\min}\simeq 3\,350\ \mathrm{tr/min}}$$

### Q30

#### Solution

On utilise $C_m=0{,}50\ \mathrm{mN\,m}$ comme demandé. À ce couple, la puissance mécanique minimale correspondant à la vitesse calculée en Q29 vaut

$$P_{\min}=C_m\frac{2\pi N_{m,\min}}{60}$$

$$P_{\min}\simeq 175\ \mathrm{mW}$$

À $U_m=6\ \mathrm V$, la lecture du DT14 au voisinage de $0{,}00050\ \mathrm{N\,m}$ donne environ $4\,250\ \mathrm{tr/min}$, $72\ \mathrm{mA}$ et $220\ \mathrm{mW}$ pour le RF-300EA-8Z485. Ce point est proche du point tabulé à $0{,}49\ \mathrm{mN\,m}$. Les autres valeurs sont celles du DR6.

| Caractéristique du DR6 | Mabuchi RF-300EA-1D390 | Mabuchi RF-300EA-8Z485 | DC-Maxon RE10-118387 |
|---|---|---|---|
| $N$, minimum $3\,350\ \mathrm{tr/min}$ | $5\,780\ \mathrm{tr/min}$ ✓ | $\approx 4\,250\ \mathrm{tr/min}$ ✓ | $5\,900\ \mathrm{tr/min}$ ✓ |
| $I$, maximum $100\ \mathrm{mA}$ | $110\ \mathrm{mA}$ | $\approx 72\ \mathrm{mA}$ ✓ | $130\ \mathrm{mA}$ |
| $P$, minimum $175\ \mathrm{mW}$ | $330\ \mathrm{mW}$ ✓ | $\approx 220\ \mathrm{mW}$ ✓ | $350\ \mathrm{mW}$ ✓ |

**Le Mabuchi RF-300EA-8Z485 est retenu.** Il fournit la vitesse nécessaire tout en respectant la limite de courant au point demandé. Le cycle prend environ 1,6 s selon $t=60/(\lvert r\rvert N_m)$.

## Activité 7 — Recherche d’une solution pour actionner le détecteur « Fin de découpe »

### Q31

#### Solution

Monter le microrupteur à levier du DT15 sur une équerre solidaire du bâti. Pour la **mise en position**, appuyer une face latérale du boîtier contre l’équerre et positionner son contour par un appui latéral et une butée d’extrémité. Pour le **maintien en position**, visser le boîtier à l’équerre par ses deux perçages.

Sur le DR7, ajouter à la roue 3 un **bossage de came unique à rampes**, sur une piste circulaire de sa face libre, à l’intérieur de la denture. Compléter les deux vues ainsi.

| Vue du DR7 | Éléments à tracer |
|---|---|
| Coupe A-A | À droite, repérer le centre D de la roue 3 et tracer la piste concentrique. Au repère initial de l’excentrique, placer la rampe d’entrée du bossage au niveau de l’extrémité du levier. Dessiner le boîtier fixe et son équerre près du secteur supérieur droit, dégagé des autres roues. |
| Vue de côté | Reporter la piste et son relief sur la face de la roue, puis l’équerre et le capteur en vis-à-vis. Le levier se trouve à la hauteur de la piste et s’enfonce axialement sur le bossage. Ménager le jeu nécessaire avec les engrenages et la lame sur toute sa course. |

```text
Coupe A-A, en regard de la roue 3        Vue de côté, au niveau du capteur

                 équerre ── bâti                       bâti ── équerre
                    │                                              │
                 [capteur]                 roue 3 ║           [capteur]
                    ╲ levier                     ║▰ → levier
             .-------●--.                         ║
            (     ⊙ D    )              axe D ────╫──────────
             '----------'                         ║
            ● bossage sur la piste                ▰ relief axial
```

En utilisant le contact normalement ouvert, le bossage le ferme au repère initial. La rotation libère le levier et le contact s’ouvre. **La première refermeture après cette ouverture correspond au retour à la position initiale**, après un tour depuis le même front. Ce front commande l’arrêt du moteur.

## Activité 8 — Validation de la contrainte d’autonomie

### Q32

#### Solution

Le modèle de DT17 pour une étiquette de 50 mm donne les paliers suivants.

| Phase du cycle | Courant | Durée |
|---|---|---|
| Éjection de la bande morte | $600\ \mathrm{mA}$ | $1\ \mathrm s$ |
| Première coupe | $120\ \mathrm{mA}$ | $2\ \mathrm s$ |
| Éjection et impression | $800\ \mathrm{mA}$ | $1{,}7\ \mathrm s$ |
| Coupe finale | $120\ \mathrm{mA}$ | $2\ \mathrm s$ |
| Repos entre deux impressions | $60\ \mathrm{mA}$ | $10\ \mathrm s$ |

On calcule la moyenne pondérée par les durées des paliers.

$$I_{\mathrm{moy}}=\frac{\sum_k I_k\Delta t_k}{T_{\mathrm{cycle}}}$$

$$I_{\mathrm{moy}}=\frac{600\cdot1+120\cdot2+800\cdot1{,}7+120\cdot2+60\cdot10}{16{,}7}\ \mathrm{mA}$$

$$\boxed{I_{\mathrm{moy}}\simeq 182\ \mathrm{mA}}$$

### Q33

#### Solution

La quantité d’électricité consommée par étiquette dans le cycle de la Q32 est

$$Q_{\mathrm{étiquette}}=I_{\mathrm{moy}}T_{\mathrm{cycle}}$$

En utilisant la somme des aires des paliers, on obtient

$$\boxed{Q_{\mathrm{étiquette}}=3\,040\ \mathrm{mA\,s}}$$

Une heure valant $3\,600\ \mathrm s$, on en déduit

$$\boxed{Q_{\mathrm{étiquette}}\simeq 0{,}8444\ \mathrm{mA\,h}}$$

### Q34

#### Solution

Les six piles en série fournissent une tension nominale de $9\ \mathrm V$. Le même courant traverse toutes les piles, donc la capacité de l’ensemble reste $Q_{\mathrm{bat}}=3\,000\ \mathrm{mA\,h}$. Pour des étiquettes entières, et en conservant la valeur de charge non arrondie, on obtient

$$N_{\mathrm{étiquettes}}=\left\lfloor\frac{Q_{\mathrm{bat}}}{Q_{\mathrm{étiquette}}}\right\rfloor$$

$$\boxed{N_{\mathrm{étiquettes}}=3\,552}$$

**L’exigence de 3 000 étiquettes de 50 mm est satisfaite dans les conditions du modèle.**

## Bilan

L’avance des rubans et la coupe relèvent de deux chaînes distinctes. La première synchronise les colonnes chauffées avec les pas du moteur. La seconde assure un aller-retour de lame par tour d’excentrique et utilise le retour au repère pour arrêter la coupe. La capacité des piles couvre la consommation du cycle type, repos compris.
