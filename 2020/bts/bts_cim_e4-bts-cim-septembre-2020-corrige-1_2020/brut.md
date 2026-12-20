# BTS CIM — Épreuve E4 de septembre 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/d26118d37b0988116dc72cee9e2a4cb83da7c529#diff-0a43f4cfddb7fa96d4d91cf87fa9d82e5f44fd097f82ec4f9363022595a4b39a) |

## Présentation du sujet

L’épreuve E4 de conception préliminaire d’un système microtechnique (4 h, coefficient 2) porte sur une **imprimante d’étiquettes**. La cassette fournit le ruban encreur, le film translucide sur lequel l’encre se dépose et le ruban adhésif qui protège l’impression.

Les huit activités regroupent 34 questions. Les quatre premières portent sur l’identification de la cassette, l’avance des rubans et la commande électronique. Les trois suivantes traitent de la découpe et du retour en position initiale. La dernière vérifie l’autonomie sur piles.

## Activité 1 — Conception de l’acquisition « couleur de cassette »

### Q1

#### Solution

Chaque contact fournit un bit. Quatre contacts distinguent $2^4$ configurations, soit 16. Cinq en distinguent $2^5$, soit 32. Pour coder 26 types de cassettes, il faut donc **cinq détecteurs au minimum**.

### Q2

#### Solution

Le microcontrôleur reçoit l’état ouvert ou fermé de chaque contact. Sur le DR2, conserver **ENTRÉE** et **LOGIQUE**, rayer « sortie » et « analogique ».

### Q3

#### Solution

Relier PA0 au 3,3 V par la résistance de tirage de 100 kΩ et placer le détecteur entre PA0 et la masse.

```text
+3,3 V ──[ 100 kΩ ]──┬── PA0
                     │
                 contact
                     │
                    0 V
```

**Sans puits**, le contact fermé impose 0 V sur PA0. **Avec puits**, le contact ouvert laisse la résistance ramener PA0 à 3,3 V.

## Activité 2 — Validation du moteur d’entraînement des rubans

### Q4

#### Solution

La largeur $b$ de l’empreinte dans le sens de l’avance vaut 0,180 mm. Pour un taux de recouvrement $p$ de 20 %, la largeur commune aux deux empreintes vaut

$$\Delta s=p\,b$$

$$\boxed{\Delta s=0{,}036\ \mathrm{mm}}$$

L’avance entre deux chauffes vaut donc

$$X_{\text{dépl}}=b-\Delta s$$

$$\boxed{X_{\text{dépl}}=0{,}144\ \mathrm{mm}}$$

### Q5

#### Solution

Le galet 2 a un diamètre de 14 mm, donc un rayon $R$ de 7 mm. Sans glissement, la longueur d’arc correspondant au recouvrement donne l’angle en radians.

$$\Delta\Theta_2=\frac{\Delta s}{R}$$

$$\Delta\Theta_2\simeq 5{,}143\times10^{-3}\ \mathrm{rad}$$

La conversion en degrés par le facteur $180/\pi$ donne

$$\boxed{\Delta\Theta_2\simeq 0{,}295^\circ}$$

### Q6

#### Solution

L’angle $\alpha$ d’un pas moteur vaut 15°. Le rapport des vitesses du galet et du moteur est aussi celui de leurs rotations pendant un pas.

$$i_2=\frac{\omega_2}{\omega_m}$$

$$i_2=\frac{\Delta\Theta_2}{\alpha}$$

$$i_2\simeq 0{,}01964$$

Il faut théoriquement 50,9 tours du moteur par tour du galet. Le rapport retenu est donc

$$\boxed{i_2=\frac{1}{51}}$$

### Q7

#### Solution

Pour l’avance utile de 0,144 mm, la rotation du galet, exprimée en radians, est

$$\Theta_2=\frac{X_{\text{dépl}}}{R}$$

$$\Theta_2\simeq 0{,}02057\ \mathrm{rad}$$

$$\boxed{\Theta_2\simeq 1{,}179^\circ}$$

Avec le rapport retenu, le moteur doit tourner de $\Theta_2/i_2$, soit environ 60,11°. Le nombre de pas théorique vaut

$$n=\frac{\Theta_2}{i_2\,\alpha}$$

$$n\simeq 4{,}007$$

On commande **quatre pas entiers par ligne**, soit 60° au moteur. Le galet effectue alors $1/306$ de tour. L’avance correspondante confirme le choix à l’arrondi près.

$$X_4=\frac{2\pi R}{6\times51}$$

$$X_4\simeq 0{,}14373\ \mathrm{mm}$$

### Q8

#### Solution

Pour une vitesse d’avance $v$ de 30 mm/s, le roulement sans glissement impose

$$\omega_2=\frac{v}{R}$$

$$\omega_2\simeq 4{,}286\ \mathrm{rad/s}$$

La fréquence de rotation du galet en tours par minute est donc

$$N_2=\frac{60\,\omega_2}{2\pi}$$

$$\boxed{N_2\simeq 40{,}93\ \mathrm{tr/min}}$$

### Q9

#### Solution

Avec le rapport imposé de 1/51, la fréquence de rotation du moteur d’avance est

$$N_m=\frac{N_2}{i_2}$$

$$\boxed{N_m\simeq 2\,087\ \mathrm{tr/min}}$$

À raison de 15° par pas, un tour demande 24 pas. Pour une vitesse de 34,79 tr/s environ, la commande doit fournir

$$f_{\text{pas}}=\frac{24N_m}{60}$$

$$\boxed{f_{\text{pas}}\simeq 835\ \mathrm{pas/s}}$$

### Q10

#### Solution

Le galet 2 exige un couple $C_2$ de 56 mN·m. Le réducteur de rendement $\eta_2$ égal à 0,70 transmet la puissance selon

$$C_2\omega_2=\eta_2\,C_{m,2}\omega_m$$

La part du couple moteur nécessaire au seul galet 2 vaut donc

$$C_{m,2}=\frac{C_2\,i_2}{\eta_2}$$

$$C_{m,2}=\frac{56}{51\times0{,}70}\ \mathrm{mN\cdot m}$$

$$\boxed{C_{m,2}\simeq 1{,}57\ \mathrm{mN\cdot m}}$$

### Q11

#### Solution

Les deux galets et le dévidoir demandent ensemble 4 mN·m à l’arbre moteur. Placer sur le DR2 le point d’abscisse **835 pas/s** et d’ordonnée **40** sur l’échelle de gauche graduée en $10^{-4}\ \mathrm{N\cdot m}$.

```text
Couple en unités de 0,1 mN·m
 120 ┤             ○  seuil de démarrage
     │             │
  80 ┤             │
     │             │
  40 ┤             ×  point demandé
     │             │
   0 └─────────────┴────────────────── fréquence (pas/s)
                  835
```

À cette fréquence, la courbe de démarrage et d’arrêt (*pull-in*) donne environ 12 mN·m. Le point se situe au-dessous de cette limite. **Le moteur convient** pour démarrer, entraîner la bande et s’arrêter sans perte de pas dans les conditions du diagramme.

## Activité 3 — Conception de la commande du moteur d’entraînement des rubans

### Q12

#### Solution

Une sortie du microcontrôleur délivre 3,3 V sous 4 mA au maximum. Chaque phase demande 9 V et 210 mA, avec inversion du sens du courant. Le **double pont en H du BD6380** commande les deux enroulements bipolaires à partir des signaux logiques. L’alimentation moteur fournit la puissance et le circuit limite le courant par phase.

### Q13

#### Solution

Raccorder chaque enroulement entre les deux sorties d’un même pont. La correspondance des bornes du DT16 et des couleurs du DT10 donne le câblage suivant.

```text
Broche  Nom    Raccordement sur le DR3
──────  ─────  ───────────────────────────────────
     9  VM1    VH, alimentation moteur de 9 à 12 V
    10  OUT1A  A1, fil noir
    11  OUT1B  A3, fil marron
    14  OUT2B  B3, fil jaune
    15  OUT2A  B1, fil orange
    16  VM2    VH, commun à la broche 9
    23  VREF   Laisser en l’air
    24  VCC    3.3_VCC, logique à 3,3 V
```

La consigne externe `MCU_VREF` arrive sur VLIM1 et VLIM2, broches 3 et 22. La broche 23 est une **sortie** de référence.

### Q14

#### Solution

Les résistances de mesure R132 et R133 valent chacune 0,68 Ω. Au seuil de limitation, la tension mesurée sur chaque voie atteint la consigne commune.

$$U_{\text{consigne}}=R_{\text{mesure}}\,I_{\text{phase}}$$

Pour 210 mA par phase, on obtient 0,1428 V, soit

$$\boxed{U_{\mathrm{MCU\_VREF}}\simeq 143\ \mathrm{mV}}$$

### Q15

#### Solution

La consigne est une tension réglable de faible amplitude. Utiliser une **sortie analogique** du microcontrôleur, pilotée par un **convertisseur numérique-analogique (CNA)**.

## Activité 4 — Conception de la communication et du traitement de l’information

### Q16

#### Solution

Pour l’étiquette de longueur $L$ égale à 72 mm et l’avance nominale de 0,144 mm par ligne,

$$N_{\text{ligne}}=\frac{L}{X_{\text{dépl}}}$$

$$\boxed{N_{\text{ligne}}=500}$$

Un octet non signé s’arrête à 255. Neuf bits suffiraient pour compter jusqu’à 500. Parmi les formats proposés, choisir **un entier de 16 bits**, de préférence non signé.

### Q17

#### Solution

On lit la séquence horaire du DT10, puis on range les états des fils dans l’ordre des bits de poids décroissant du port B. Le tableau du DR4 devient

```text
                 Phase B         Phase A
                PB3    PB2      PB1    PB0
                 B3     B1       A3     A1
 n   PB[n]    jaune  orange   marron   noir
───  ─────    ─────  ──────   ──────   ────
 0   1001        1      0        0      1
 1   0101        0      1        0      1
 2   0110        0      1        1      0
 3   1010        1      0        1      0
```

Au troisième pas, les fils orange et marron sont positifs, d’où **`0110`**. Au quatrième, les fils jaune et marron sont positifs, d’où **`1010`**.

### Q18

#### Solution

Avec des lignes numérotées de 1 à 500 et lues en ordre décroissant, compléter les trois cases du DR4 par **`n = 4 ?`**, **`Nligne ← Nligne - 1`** et **`Nligne = 0 ?`**.

```text
Nligne ← 500
Répéter
    n ← 0
    Répéter
        Écrire PB[n] sur PB3 à PB0 du port B
        n ← n + 1
        Attendre 1,15 ms
    Jusqu’à n = 4
    Imprimer LIGNE[Nligne]
    Nligne ← Nligne - 1
Jusqu’à Nligne = 0
```

Le premier « non » renvoie à l’écriture sur le port B. Le second renvoie à la remise à zéro de `n`. Les 500 impressions nécessitent **2 000 commandes de pas**.

Une numérotation croissante convient aussi. Initialiser `Nligne` à zéro, imprimer les lignes 0 à 499, incrémenter après l’impression et arrêter lorsque `Nligne` atteint 500.

### Q19

#### Solution

**`CMD_LED` doit être à 1.** Le niveau haut commande la saturation du transistor NPN. Le courant circule du 3,3 V vers la masse à travers la résistance, D1 et le transistor.

### Q20

#### Solution

Le transistor saturé étant assimilé à un court-circuit, la résistance supporte la différence entre la tension d’alimentation et la tension directe de D1, soit 1,1 V.

$$R=\frac{U_{\text{alim}}-V_f}{I_f}$$

Pour un courant direct de 15 mA et une tension directe de 2,2 V,

$$R=\frac{3{,}3-2{,}2}{0{,}015}\ \Omega$$

$$\boxed{R\simeq 73{,}3\ \Omega}$$

### Q21

#### Solution

Les deux valeurs voisines de la série E12 sont 68 Ω et 82 Ω. Avec la chute de tension de 1,1 V, le courant vaut $U_R/R$.

On retient **68 Ω**, valeur la plus proche, pour environ 16,2 mA. **82 Ω** convient aussi si l’on privilégie un courant inférieur à 15 mA, soit environ 13,4 mA.

### Q22

#### Solution

La puissance dissipée et la condition sur la puissance admissible du boîtier sont

$$P_R=\frac{U_R^2}{R}$$

$$P_{\text{adm}}\geq 2P_R$$

```text
Résistance  Puissance dissipée  Minimum admissible
──────────  ──────────────────  ──────────────────
      68 Ω             17,8 mW             35,6 mW
      82 Ω             14,8 mW             29,5 mW
```

Le plus petit boîtier du DT15, **0402**, admet 1/16 W, soit 62,5 mW. Il convient dans les deux cas.

## Activité 5 — Choix du système de coupe de l’étiquette

### Q23

#### Solution

Les trois simulations concernent le même effort de coupe de 7 N. Les couples sur la roue 3 valent environ 372 mN·m pour l’engrenage (DT11), 80,6 mN·m pour le pignon-crémaillère (DT12) et de 33 à 41 mN·m pour l’excentrique (DT13).

L’engrenage entraîne directement la lame pivotante. La crémaillère impose un guidage en translation. Dans ces deux solutions, le retour exige d’inverser le moteur. Avec l’excentrique, le doigt coulisse dans la rainure du levier et un tour dans un seul sens réalise la coupe puis le retour.

Sur le DR5, on note chaque critère de 1 (mauvais) à 4 (très bon). La somme des trois notes donne le classement.

```text
Critère                Engrenage  Crémaillère  Excentrique
─────────────────────  ─────────  ───────────  ───────────
Retour sans inversion          2            2            4
Faible couple requis           1            2            4
Simplicité                     4            2            3
─────────────────────  ─────────  ───────────  ───────────
Total sur 12                   7            6           11
Classement                    2e           3e          1er
```

**On retient la solution 3, à excentrique et levier à rainure oblongue.** Elle demande le plus faible couple et évite l’inversion du moteur.

## Activité 6 — Choix de l’actionneur de la chaîne d’énergie du coupe-étiquette

### Q24

#### Solution

**24.1 — Effort en C sur la lame 4.** En négligeant le frottement, le doigt exerce un effort normal à la rainure. Son moment en B doit s’opposer à celui de l’effort de coupe en A. Sur les deux vues du DR6, tracer en C une flèche **vers le bas et légèrement vers la droite**, perpendiculaire à $BC$. Sur ces croquis de repérage, la rainure est ramenée à l’horizontale et la normale à la verticale.

```text
a   B ───────────────────── D ─── C     roue horaire
                                  ↓

b   B ─────────────── C ─── D           roue trigonométrique
                      │
                      ↓
```

**24.2 — Équilibre de la lame en B.** On note $F_C$ la norme de $\vec C_{3\to4}$. La réaction du pivot en B a un moment nul en B. Les deux autres moments s’équilibrent.

$$AB\,F_A-BC\,F_C=0$$

$$F_C=\frac{AB\,F_A}{BC}$$

Avec $AB$ de 34 mm et $F_A$ de 7 N, le moment résistant vaut 238 N·mm. Le bras de levier dépend de la position du doigt, avec $BD$ de 48 mm et une excentration $e$ de 9 mm.

- **Figure a.** Pour le doigt à droite de D, $BC$ vaut $BD+e$, soit 57 mm. La force de contact est donc de **4,18 N**.
- **Figure b.** Pour le doigt à gauche de D, $BC$ vaut $BD-e$, soit 39 mm. La force de contact est de **6,10 N**.

**24.3 — Équilibre de la roue 3 en D.** L’action de la lame sur le doigt est opposée à celle de la roue sur la lame. Son bras de levier en D vaut $e$. En valeur absolue,

$$C_{\text{red}}=e\,F_C$$

Le calcul sans arrondi intermédiaire donne

$$\boxed{C_{\text{red},a}\simeq 37{,}58\ \mathrm{mN\cdot m}}$$

$$\boxed{C_{\text{red},b}\simeq 54{,}92\ \mathrm{mN\cdot m}}$$

Le premier couple est proche des 37 mN·m de la simulation.

### Q25

#### Solution

Dans le cas a, le bras de levier de 57 mm réduit l’effort sur le doigt et le couple à fournir pendant la coupe. On gagne ainsi près de 32 % sur le couple demandé à la roue par rapport au cas b. On retient **la rotation horaire de la roue 3**. Les trois engrènements extérieurs inversent trois fois le sens de rotation. Le **moteur tourne donc dans le sens trigonométrique** sur la même vue.

### Q26

#### Solution

Le réducteur comporte trois engrènements de rendement unitaire 0,90 et trois pivots de rendement unitaire 0,95. Les rendements des transmissions successives se multiplient.

$$\eta_g=\eta_{\text{eng}}^3\,\eta_{\text{pivot}}^3$$

$$\eta_g=(0{,}90\times0{,}95)^3$$

$$\boxed{\eta_g\simeq 0{,}625}$$

### Q27

#### Solution

En prenant les vitesses en valeur absolue, le rapport de sortie sur entrée est le produit des rapports de dentures des roues menantes aux roues menées (DT13).

$$r=\frac{\omega_{\text{red}}}{\omega_m}$$

$$r=\frac{14}{63}\times\frac{14}{76}\times\frac{14}{64}$$

$$\boxed{r\simeq \frac{1}{111{,}7}}$$

Avec des vitesses algébriques rapportées au même axe orienté, le rapport est négatif.

### Q28

#### Solution

La puissance mécanique en sortie du réducteur est la puissance reçue à l’entrée multipliée par son rendement.

$$C_{\text{red}}\,\omega_{\text{red}}=\eta_g\,C_m\,\omega_m$$

$$C_m=\frac{C_{\text{red}}\,r}{\eta_g}$$

Pour le couple de sortie de 37 mN·m prescrit au TD8,

$$C_m\simeq \frac{37}{111{,}7\times0{,}625}\ \mathrm{mN\cdot m}$$

$$\boxed{C_m\simeq 0{,}53\ \mathrm{mN\cdot m}}$$

Avec les 37,58 mN·m calculés pour la figure a de la Q24, on obtient **0,54 mN·m** au moteur.

### Q29

#### Solution

Le cahier des charges limite la durée d’un tour de roue excentrique à 2 s. Pour une durée maximale $t_{\max}$ exprimée en secondes, la fréquence minimale de sortie en tours par minute vaut

$$N_{\text{red,min}}=\frac{60}{t_{\max}}$$

$$N_{\text{red,min}}=30\ \mathrm{tr/min}$$

Il faut donc à l’entrée

$$N_{m,\min}=\frac{N_{\text{red,min}}}{r}$$

Avec les dentures exactes, le seuil est de 3 350,2 tr/min environ. On retient au minimum **3 351 tr/min** à l’entier supérieur.

### Q30

#### Solution

Le DR6 impose le point de comparaison à 0,50 N·mm, soit 0,50 mN·m. La puissance mécanique minimale à ce couple vaut

$$P_{\min}=C_m\frac{2\pi N_{m,\min}}{60}$$

$$P_{\min}\simeq 175\ \mathrm{mW}$$

Au couple de 0,00050 N·m, on lit les caractéristiques du RF-300EA-8Z485 sur les courbes à 6 V du DT14. Les valeurs des deux autres moteurs sont fournies sur le DR6. Une croix signale chaque critère satisfait.

```text
Moteur                   tr/min     mA     mW  Critères
──────────────────────  ───────  ─────  ─────  ────────
Mabuchi RF-300EA-1D390  5 780 ×  110    330 ×   2 sur 3
Mabuchi RF-300EA-8Z485  4 200 ×   70 ×  220 ×   3 sur 3
Maxon RE10-118387       5 900 ×  130    350 ×   2 sur 3
```

**Le Mabuchi RF-300EA-8Z485 est validé.** Lui seul reste sous la limite de 100 mA. Le DT14 indique un diamètre de 24,4 mm et une longueur de 12,8 mm depuis la face de fixation jusqu’à l’arrière du moteur. À 4 200 tr/min, la durée d’un tour de roue vérifie la contrainte de 2 s au maximum.

$$t_{\text{coupe}}=\frac{60}{r\,N_m}$$

$$t_{\text{coupe}}\simeq 1{,}60\ \mathrm{s}$$

À 0,54 mN·m, les lectures approchées de 4 150 tr/min et 80 mA confirment ce choix.

## Activité 7 — Recherche d’une solution pour actionner le détecteur « Fin de découpe »

### Q31

#### Solution

**Solution proposée sur le DR7.** Le microrupteur à lamelle du DT15 est fixe. Un levier coudé pivotant en O transmet le déplacement d’une came solidaire de la roue 3. Les deux vues de principe ci-dessous sont sans échelle.

Sur le DR7 à l’échelle 3/2, la longueur du corps de 12,8 mm occupe 19,2 mm. Les deux hauteurs de lamelle repérées depuis l’axe des trous sur le DT15 sont 8,7 et 6,8 mm. L’écart de 1,9 mm entre les deux positions représente 2,85 mm sur le dessin.

```text
Coupe A-A à l’origine            Vue de côté (axes horizontaux)
   O ●─────────┐                 Bâti │ épaulement │ levier │ arrêt
     │         ↓                      └────── axe O ─────────┘
     │    ────╱ lamelle
     │   [ o   o ] capteur       Bâti │ appui │ capteur │ vis
     └──╲      _____
         ╲   /       ╲           Patin          ┌───┐
  patin ← ◇<    D     )          Roue 3      ┃──┴───┘ piste
             ╲_______/                       ┃
           ↑
      bosse unique
```

- **Vue A-A.** Placer O au-dessus et à gauche de la roue. Former sur la face de la roue une piste circulaire centrée en D, avec une seule bosse à raccordements progressifs. Caler le début de la bosse pour que la fermeture du contact corresponde à la position initiale. La bosse repousse vers la gauche le patin du bras inférieur. Le bras supérieur bascule vers le bas et appuie sur la lamelle.
- **Vue de côté.** Positionner le corps du capteur en appui plan sur une patte du bâti. Pour la mise en position, engager dans les trous du capteur un pion rond et un pion dégagé dans la direction de l’entraxe. Pour le maintien, serrer deux vis munies de rondelles dans les pions taraudés. Guider le levier sur un axe épaulé parallèle à l’axe de la roue et le retenir axialement. Aligner le patin sur la piste, hors du passage de la denture, du doigt excentré et de la lame. Limiter la levée de la came à une course compatible avec la lamelle.

Un ressort de rappel maintient le patin contre la came. À l’origine, la lamelle est enfoncée et le contact normalement ouvert est donc fermé. Il s’ouvre au départ de la bosse et se referme à son retour. **L’arrêt est commandé à la première fermeture suivant une ouverture**, soit après un tour.

## Activité 8 — Validation de la contrainte d’autonomie

### Q32

#### Solution

Le modèle du DT17 concerne une étiquette de 24 mm sur 50 mm. L’éjection de la bande morte et l’impression sont chacune suivies d’une coupe. La charge de chaque phase est le produit du courant par sa durée.

```text
Phase                Durée (s)  I (mA)  Charge (mA·s)
───────────────────  ─────────  ──────  ─────────────
Éjection de 30 mm          1       600            600
Première coupe             2       120            240
Éjection 50 mm + impression 1,7     800          1 360
Seconde coupe              2       120            240
Repos                     10        60            600
───────────────────  ─────────  ──────  ─────────────
Cycle complet             16,7                  3 040
```

Le courant moyen, repos compris, vaut

$$I_{\text{moy}}=\frac{\sum_k I_k\,t_k}{T_{\text{cycle}}}$$

$$I_{\text{moy}}=\frac{3\,040}{16{,}7}\ \mathrm{mA}$$

$$\boxed{I_{\text{moy}}\simeq 182\ \mathrm{mA}}$$

### Q33

#### Solution

Un cycle complet donne une étiquette. Sa consommation est

$$Q_{\text{étiquette}}=I_{\text{moy}}\,T_{\text{cycle}}$$

$$\boxed{Q_{\text{étiquette}}=3\,040\ \mathrm{mA\cdot s}}$$

En divisant par les 3 600 secondes d’une heure,

$$\boxed{Q_{\text{étiquette}}\simeq 0{,}8444\ \mathrm{mA\cdot h}}$$

### Q34

#### Solution

Les six piles de 1,5 V en série fournissent 9 V. Le même courant traverse chaque pile. La capacité du jeu reste donc celle d’une pile, soit 3 000 mA·h. Le nombre de cycles complets est la partie entière du quotient de la capacité disponible par la charge d’un cycle.

$$N=\left\lfloor\frac{C_{\text{piles}}}{Q_{\text{étiquette}}}\right\rfloor$$

$$N=\left\lfloor\frac{3\,000\times3\,600}{3\,040}\right\rfloor$$

$$\boxed{N=3\,552\ \text{étiquettes}}$$

Pour 3 000 étiquettes, la charge nécessaire est d’environ 2 533 mA·h. **L’autonomie demandée est respectée** avec la capacité nominale de 3 000 mA·h.

## Bilan

Cinq entrées logiques identifient la cassette. Quatre pas par ligne et environ 835 pas/s assurent l’avance visée de 30 mm/s. Le moteur pas à pas dispose du couple de démarrage requis.

La roue excentrique réalise la coupe et le retour sans inversion. Avec le moteur **RF-300EA-8Z485**, la durée estimée est de 1,60 s pour un courant de 70 mA au point de comparaison. Le déclenchement du microrupteur repère la fin du tour. Le cycle de référence permet d’imprimer **3 552 étiquettes de 50 mm** sur un jeu de piles.
