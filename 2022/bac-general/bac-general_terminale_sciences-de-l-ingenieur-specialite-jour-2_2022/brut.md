# Bac général Terminale — Sciences de l'ingénieur (spécialité) — jour 2 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/e96a7e53089f46d239059be42eadd01225151123#diff-fc0c5faab1e1e5678b73397c3b0b104ca700551762ce7b4a4510eaf0dbbd3847) |

## Présentation du sujet

L’épreuve du 12 mai 2022 dure quatre heures. Les sciences de l’ingénieur occupent trois heures à titre indicatif et les sciences physiques une heure. Les deux parties se rendent sur des copies séparées. En sciences de l’ingénieur, le candidat traite la sous-partie 1 et choisit l’option A ou B de la sous-partie 2. En sciences physiques, il traite deux des trois exercices. Le corrigé couvre toutes les options.

## Partie 1 — Sciences de l’ingénieur

Le simulateur de pente remplace la roue avant d’un vélo sur home-trainer. L’étude porte sur la plage et la résolution d’inclinaison, puis sur la mise en mouvement ou la commande et la communication du simulateur.

## Sous-partie 1 — Garantir une inclinaison précise de l’ensemble {vélo + cycliste}

### Q1.1

#### Solution

L’exigence 2 impose d’atteindre **au moins +20 % en montée et −10 % en descente**, avec une précision de **0,2 point de pourcentage** de déclivité.

### Q1.2

#### Solution

La figure 9 définit la déclivité décimale $\delta$ comme le dénivelé signé rapporté à la distance parcourue sur la pente. Le triangle donne $\delta=\sin\alpha$.

$$
\boxed{\alpha=\arcsin\delta}
$$

Les bornes théoriques sont $\arcsin(-0{,}10)$ et $\arcsin(0{,}20)$, soit **−5,74° en bas et +11,54° en haut**.

### Q1.3

#### Solution

Le cadre tourne autour du point fixe $A$. Sur le DR1, tracer **l’arc de cercle de centre $A$ et de rayon $AB$** passant par le point $B$ de référence. L’arc est du côté avant du vélo.

Depuis la demi-droite horizontale $[AB)$, tracer une demi-droite à **+11,54°** pour placer $B_1$ et une autre à **−5,74°** pour placer $B_2$, à leurs intersections avec l’arc. À l’échelle $1/5$, le rayon correspondant à l’empattement de 1 010 mm vaut 202 mm.

### Q1.4

#### Solution

Sur le DR1, tracer deux horizontales à 49,4 mm et 108,2 mm au-dessus du sol à l’échelle $1/5$. Elles représentent les altitudes réelles de 247 mm et 541 mm. Leur intersection avec l’arc, du côté de $B$, donne les deux positions mesurées.

Avec $h=390\ \mathrm{mm}$ et $e=1\,010\ \mathrm{mm}$, la projection verticale de $\overrightarrow{AB}$ donne, pour l’altitude $y_B$,

$$
\delta=\frac{y_B-h}{e}
$$

Les angles s’en déduisent par $\alpha=\arcsin\delta$.

| Position mesurée | Dénivelé par rapport à $A$ | Déclivité | Inclinaison |
|---|---:|---:|---:|
| Basse | $-143\ \mathrm{mm}$ | **−14,2 %** | **−8,14°** |
| Haute | $+151\ \mathrm{mm}$ | **+15,0 %** | **+8,60°** |

### Q1.5

#### Solution

L’altitude théorique d’une butée de déclivité $\delta_{\rm cible}$ se calcule avec

$$
y_{\rm th}=h+e\,\delta_{\rm cible}
$$

On lit les écarts sur le DR1 en mesurant verticalement, puis en multipliant la longueur du dessin par 5. Le calcul donne **42 mm en position basse** entre 289 mm et 247 mm, et **51 mm en position haute** entre 592 mm et 541 mm.

### Q1.6

#### Solution

Le paramètre à modifier est **$h$, la hauteur de l’axe arrière $A$**. L’abaisser décale la plage vers des déclivités plus positives à altitudes de butée fixées. Le home-trainer à entraînement direct abaisse $h$ de 50 mm, de 390 mm à 340 mm. En reportant les deux altitudes mesurées à titre d’estimation, les déclivités iraient de **−9,2 % à +19,9 %** avec ce montage.

Avec le montage à transmission par roue, la montée plafonne à +15,0 %. Avec l’entraînement direct, la borne haute est proche de la cible et la borne basse estimée reste à 0,8 point de la cible. **L’atteinte des deux bornes pour les deux types de home-trainer n’est donc pas validée.** Pour un même empattement et des altitudes de butée inchangées, leur écart de 294 mm est inférieur aux 303 mm nécessaires pour couvrir 30 points de déclivité.

### Q1.7

#### Solution

Le CAN idéal répartit la plage de 5 V en $2^8$ pas. Son quantum est

$$
q=\frac{V_{\rm ref}}{2^{\rm Res}}
$$

Le premier pas non nul correspond à **une tension $V_S=q\simeq19{,}5\ \mathrm{mV}$**.

### Q1.8

#### Solution

Sur la plage donnée, 5 V correspondent à un déplacement angulaire de $11/12$ de tour. La proportionnalité donne

$$
\theta_s=\frac{V_S}{5\ \mathrm{V}}\times\frac{11}{12}\times 2\pi
$$

Pour un quantum, **$\theta_s\simeq 0{,}0225\ \mathrm{rad}$**. Le rapport du réducteur à engrenage vaut $r=24/100$ en sortie sur entrée.

$$
\theta_e=\frac{\theta_s}{r}
$$

On obtient **$\theta_e\simeq 0{,}0937\ \mathrm{rad}$**. La courroie parcourt une longueur d’arc de la poulie de diamètre $D_{\rm poulie}$.

$$
d=\frac{D_{\rm poulie}}{2}\,\theta_e
$$

Avec $D_{\rm poulie}=35{,}65\ \mathrm{mm}$, on trouve **$d\simeq 1{,}67\ \mathrm{mm}$**.

### Q1.9

#### Solution

La figure 14 ajuste la déclivité par la fonction suivante, avec $x$ en mm et $f(x)$ lu en pourcentage.

$$
f(x)=10^{-5}x^2+0{,}1061x+0{,}0158
$$

Au premier pas de 1,7 mm à partir de $x=0$, l’ajustement donne **$f(1{,}7)\simeq0{,}196\,\%$**. Comme $f(0)=0{,}0158\,\%$, la variation mesurable vaut

$$
\Delta f=f(1{,}7)-f(0)
$$

On trouve **environ 0,18 point de déclivité**. Pour un pas de 1,7 mm à partir d’une position quelconque $x$, on obtient

$$
f(x+1{,}7)-f(x)=0{,}1803989+0{,}000034x
$$

Sur le domaine de la figure 14, $x\leq250\ \mathrm{mm}$, donc cet écart reste inférieur à 0,19 point. **La résolution respecte le seuil de 0,2 point sur toute la plage étudiée.** D’après Q1.6, les deux déclivités extrêmes ne sont toutefois pas garanties avec les deux montages.

## Sous-partie 2 (choix A) — Assurer la mise en mouvement de l’ensemble {vélo + cycliste}

### Q1.10

#### Solution

La figure 6 fixe **une masse maximale de 113 kg** pour l’ensemble vélo et cycliste (exigence 3) et **un temps maximal de 1 s pour une variation de 4°** (exigence 1.2.2.3).

### Q1.11

#### Solution

Sur le DR2, reporter les paramètres de la chaîne de puissance de la figure 7.

| Bloc | Désignation et caractéristiques |
|---|---|
| 1 | Réducteur roue et vis sans fin, rapport $1/60$ et rendement $0{,}30$ |
| 2 | Système poulies-courroie, diamètre de poulie $35{,}65\ \mathrm{mm}$ |

| Liaison du DR2 | Nature de l’énergie transférée | Grandeurs de puissance |
|---|---|---|
| ① du moteur au réducteur | Mécanique de rotation | Couple et vitesse angulaire |
| ② du réducteur à la poulie | Mécanique de rotation | Couple et vitesse angulaire |
| ③ de la courroie à l’axe de fixation | Mécanique de translation | Force et vitesse linéaire |

### Q1.12

#### Solution

Le simulateur seul, de poids négligé, subit la force de la fourche en $B$ et la réaction du sol en $C$. Le théorème de la résultante statique donne

$$
\vec F_{\mathrm{fourche}\to\mathrm{simulateur}}+\vec C_{\mathrm{sol}\to E}=\vec 0
$$

Les deux forces ont la même intensité et des sens opposés. Le moment statique nul en $B$ impose que la droite d’action de la force en $C$ passe par $B$. **La réaction du sol a pour support la droite $(CB)$**, conformément au DR3, et est orientée de $C$ vers $B$.

### Q1.13

#### Solution

Sur le DR3, tracer les trois actions extérieures.

- En $G$, tracer $\vec P$ verticalement vers le bas.
- En $C$, tracer $\vec C_{\mathrm{sol}\to E}$ vers le haut sur $(CB)$.
- En $D$, tracer $\vec D_{\mathrm{sol}\to E}$ vers le haut sur le support oblique indiqué, côté arrière.

Le moment de la réaction en $D$ est nul autour de $D$. Les bras de levier perpendiculaires valent 0,450 m pour le poids et 0,830 m pour la réaction en $C$. En prenant positifs les moments dans le sens antihoraire, l’équilibre donne

$$
\lVert\vec C_{\mathrm{sol}\to E}\rVert\,0{,}830-(M_1+M_2)g\,0{,}450=0
$$

$$
\lVert\vec C_{\mathrm{sol}\to E}\rVert=(M_1+M_2)g\,\frac{0{,}450}{0{,}830}
$$

Avec $g=9{,}81\ \mathrm{m}\cdot\mathrm{s}^{-2}$, l’intensité vaut **$6{,}91\times 10^2\ \mathrm{N}$**, arrondie à 700 N pour la suite.

### Q1.14

#### Solution

Le bloc 3 représente un **effort résistant de 700 N**. L’action de la fourche sur l’axe mobile en $B$ est opposée à la réaction du sol en $C$ (Q1.12). En prenant la montée de l’axe comme sens positif, **la force signée à appliquer sur l’axe mobile vaut −700 N**.

### Q1.15

#### Solution

La figure 17 représente la position $x_B$ en millimètres en fonction de l’inclinaison $\alpha$ en degrés.

$$
x_B=16{,}196\,\alpha-0{,}9883
$$

Le bloc 5 doit effectuer la conversion inverse.

$$
\boxed{\alpha=\frac{x_B+0{,}9883}{16{,}196}}
$$

Le bloc 4 multiplie la position fournie en mètres par **1 000** avant son passage au bloc 5.

### Q1.16

#### Solution

Les curseurs de la figure 18 donnent $t_{4^\circ}\simeq0{,}948\ \mathrm{s}$ et $t_{8^\circ}\simeq1{,}911\ \mathrm{s}$.

$$
\Delta t=t_{8^\circ}-t_{4^\circ}
$$

La variation de 4° prend **0,963 s environ**. Avec l’effort résistant de 700 N correspondant à la charge maximale de 113 kg pour l’ensemble vélo et cycliste, **la durée simulée respecte la limite de 1 s**.

## Sous-partie 2 (choix B) — Communiquer avec le home-trainer et utiliser ses ordres de commande

### Q1.17

#### Solution

Le diviseur de tension a pour résistance totale $R_1+R_2=P$. Comme $R_2=kP$,

$$
\boxed{U_{\rm INC}=kV_{\rm REF}}
$$

On suppose que $k$ varie de façon affine avec la déclivité, de 0 à 0,176 sur 30 points. Pour une augmentation d’un point,

$$
\Delta U_{\rm INC}=V_{\rm REF}\,\frac{0{,}176}{30}
$$

Avec une référence de 5 V, on obtient **environ 29,3 mV par point de déclivité**.

### Q1.18

#### Solution

Dans le modèle de cette sous-partie, un pas du CAN représente $q_B=4{,}88\ \mathrm{mV}$. Pour un point de déclivité,

$$
\Delta N=\frac{\Delta U_{\rm INC}}{q_B}
$$

Le quotient vaut 6,01, soit **environ 6 unités du CAN**.

### Q1.19

#### Solution

La figure 22 donne **$N_0=0$** à $-10\,\%$. La valeur numérique augmente de 6 unités par point de déclivité. Entre $-10\,\%$ et $+20\,\%$, l’écart est de 30 points.

$$
N_{\rm MAX}=N_0+30\times 6
$$

À l’inclinaison maximale, **$N_{\rm MAX}=180$**.

### Q1.20

#### Solution

Une impulsion demande un déplacement de 6 unités du CAN à partir de la lecture initiale. Les seuils de 0 et 180 arrêtent le moteur si une butée est atteinte avant la cible.

```text
Début
Tant que vrai
    val = lire_CAN()
    Si ↑bp_monter et val < 180
        Répéter
            Marche = 1
            Sens = 0
            new_val = lire_CAN()
        Jusqu’à new_val >= val + 6 OU new_val >= 180
        Marche = 0
    Sinon si ↑bp_descendre et val > 0
        Répéter
            Marche = 1
            Sens = 1
            new_val = lire_CAN()
        Jusqu’à new_val <= val - 6 OU new_val <= 0
        Marche = 0
    Sinon
        Marche = 0
    Fin si
Fin tant que
Fin
```

### Q1.21

#### Solution

Sur la figure 25, les huit bits utiles lus dans le temps sont **1 0 0 0 1 1 0 0**. Le bit de poids faible arrive en premier. En notation binaire usuelle, l’octet est **00110001**, soit **31 en hexadécimal**, correspondant au caractère ASCII **« 1 »**. Avec les bits de cadrage, la séquence est `0 | 1 0 0 0 1 1 0 0 | 1`.

### Q1.22

#### Solution

Chaque trame comprend un bit de départ, huit bits utiles et un bit d’arrêt.

$$
N_{\rm bits}=1+8+1
$$

Quatre trames enchaînées forment le message.

$$
N_{\rm tot}=4N_{\rm bits}
$$

Il faut **10 bits par caractère et 40 bits pour la valeur complète**.

### Q1.23

#### Solution

Pour un débit $D_b=57{,}6\times10^3\ \mathrm{bit}\cdot\mathrm{s}^{-1}$,

$$
t_{\rm trans}=\frac{N_{\rm tot}}{D_b}
$$

Le temps de transmission des quatre trames est **0,694 ms**. Il est inférieur à la limite de 1 ms de l’exigence 1.2.2.1 dans le modèle série de l’énoncé.

## Partie 2 — Sciences physiques

## Exercice A — Valoriser l’énergie cinétique d’une rame de métro

### Q1

#### Solution

La trajectoire donnée est rectiligne. Les trois segments de la figure 1 correspondent aux mouvements suivants.

| Phase | Lecture de la vitesse | Nature du mouvement |
|---|---|---|
| 1, de 0 à 10 s | Croît linéairement de 0 à $55\ \mathrm{km}\cdot\mathrm{h}^{-1}$ | Rectiligne uniformément accéléré |
| 2, de 10 à 160 s | Reste à $55\ \mathrm{km}\cdot\mathrm{h}^{-1}$ | Rectiligne uniforme |
| 3, de 160 à 175 s | Décroît linéairement jusqu’à zéro | Rectiligne uniformément ralenti |

### Q2

#### Solution

Sur la trajectoire horizontale, la récupération idéale au freinage correspond à l’énergie cinétique perdue entre la vitesse de palier $v_p$ et l’arrêt. La puissance moyenne maximale récupérable est

$$
P_{\text{récup}}=\frac{m v_p^{\,2}}{2\,\Delta t_{\rm frein}}
$$

La figure donne $v_p=55\ \mathrm{km}\cdot\mathrm{h}^{-1}$, soit environ $15{,}3\ \mathrm{m}\cdot\mathrm{s}^{-1}$, et $\Delta t_{\rm frein}=15\ \mathrm{s}$. Avec $m=1{,}4\times10^5\ \mathrm{kg}$, on obtient **$P_{\text{récup}}\simeq1{,}1\ \mathrm{MW}$**. C’est de l’ordre de la puissance de 550 bouilloires électriques de 2 kW allumées ensemble.

### Q3

#### Solution

Le démarrage fait gagner la même énergie cinétique, en 10 s. Dans le modèle idéal,

$$
P_{\rm min}=\frac{m v_p^{\,2}}{2\,\Delta t_{\text{démarrage}}}
$$

$$
\frac{P_{\rm min}}{P_{\text{récup}}}=\frac{\Delta t_{\rm frein}}{\Delta t_{\text{démarrage}}}
$$

Le rapport vaut 1,5. **La puissance moyenne minimale de démarrage, environ 1,6 MW, est supérieure à la puissance moyenne maximale récupérable.**

### Q4

#### Solution

Pour stocker les $4{,}5\ \mathrm{kWh}$ indiqués, on divise cette énergie par l’énergie nominale d’un élément et on arrondit le nombre $n$ à l’entier supérieur. Le volume total vaut $nV_{\text{élément}}$.

| Stockage | Énergie par élément | Nombre d’éléments | Volume total |
|---|---:|---:|---:|
| Batterie Ni-Cd | 162 Wh | 28 | $42{,}3\ \mathrm{dm}^3$ |
| Supercondensateur | 4,37 Wh | 1 030 | $957{,}9\ \mathrm{dm}^3$ |
| Volant d’inertie | 400 Wh | 12 | $1\,980\ \mathrm{dm}^3$ |

**La batterie Ni-Cd est le stockage le moins encombrant pour ce seul critère de capacité énergétique.**

Si l’on impose aussi d’absorber la puissance moyenne du freinage, il faut que $nP_{\text{élément}}\geq P_{\text{récup}}$. On retient le plus grand des deux effectifs requis par l’énergie et par la puissance. Avec la valeur non arrondie de Q2, on obtient les volumes suivants.

| Stockage | Nombre d’éléments retenu | Volume total arrondi |
|---|---:|---:|
| Batterie Ni-Cd | 2 697 | 4 072 dm³ |
| Supercondensateur | 1 030 | 958 dm³ |
| Volant d’inertie | 34 | 5 610 dm³ |

**Les supercondensateurs sont les moins encombrants sous ces deux contraintes.** Ce calcul sur la puissance moyenne ne garantit pas l’absorption de la pointe de puissance en début de freinage.

### Q5

#### Solution

L’énergie du freinage est transférée en une quinzaine de secondes. La puissance est donc aussi un critère de dimensionnement. Un volant accepte **33 kW par élément**, contre 2,10 kW pour un supercondensateur et 0,404 kW pour un élément Ni-Cd. Les 28 éléments Ni-Cd de Q4 plafonnent ensemble à 11,3 kW. À la puissance moyenne calculée en Q2, il faut de l’ordre de **34 volants** pour absorber cette puissance, avec un rendement global de 0,88. Le nombre d’éléments à intégrer reste faible devant le millier de supercondensateurs requis par la capacité d’énergie. Cela fournit un motif possible du choix du volant.

### Q6

#### Solution

**Le schéma b** représente le ralentissement. La vitesse est tangente au cercle dans le sens de rotation. L’accélération possède une composante normale vers l’axe et une composante tangentielle opposée à $\vec v_A$ puisque la norme de la vitesse diminue.

### Q7

#### Solution

Dans le repère de Frenet, la composante normale est dirigée vers le centre de la trajectoire.

$$
a_{An}=\frac{v_A^2}{R}
$$

Avec $v_A=280\ \mathrm{m}\cdot\mathrm{s}^{-1}$ et $R=0{,}35\ \mathrm{m}$, **$a_{An}\simeq2{,}2\times10^5\ \mathrm{m}\cdot\mathrm{s}^{-2}$**, soit environ **$2{,}3\times10^4\,g$**. Cette forte accélération centripète implique des contraintes mécaniques importantes dans le rotor.

## Exercice B — Intervalle entre les buses d’une tête d’impression

### Q1

#### Solution

Sur la rangée supérieure de la figure 1, mesurer du centre de la deuxième buse au centre de la douzième. Les dix intervalles couvrent environ 8,4 grandes divisions de 0,10 mm sur le micromètre, soit 0,84 mm.

$$
a_1=\frac{L_{10}}{10}
$$

On prend pour référence **$a_1\simeq0{,}084\ \mathrm{mm}$**, soit **84 µm**.

### Q2

#### Solution

Les raies verticales résultent des **interférences** des ondes lumineuses issues des différentes buses de la même rangée. Les raies brillantes correspondent à des interférences constructives.

### Q3

#### Solution

Sur la figure 2a, la flèche « 1 cm » repère une grande division du quadrillage. À mi-hauteur, la distance horizontale du centre de la première raie à celui de la septième vaut environ 0,80 fois la largeur de neuf grandes divisions. Ces six intervalles couvrent donc $L_6\simeq 0{,}80\times90\ \mathrm{mm}$, soit environ 72 mm sur l’écran.

$$
i_a=\frac{L_6}{6}
$$

Avec **$i_a\simeq12{,}0\ \mathrm{mm}$**, la relation d’interfrange donne

$$
a_2=\frac{\lambda D}{i_a}
$$

Pour $\lambda=532\ \mathrm{nm}$ et $D=1{,}900\ \mathrm{m}$, **$a_2\simeq84{,}2\ \mathrm{\mu m}$**.

### Q4

#### Solution

Sur la reproduction A4, une grande division de 1 cm sur l’écran mesure en moyenne 7,0 mm. Une marge de pointage de l’ordre de 1 mm sur la reproduction à chaque extrémité, modélisée par une loi uniforme, donne une incertitude-type de $1/\sqrt{3}\ \mathrm{mm}$ sur chaque pointé. En supposant ces lectures indépendantes et en utilisant le facteur d’échelle $10/7{,}0$, on obtient

$$
u(i_a)\simeq\frac{10}{7{,}0}\,\frac{\sqrt{2}}{6\sqrt{3}}\ \mathrm{mm}
$$

On trouve 0,19 mm, soit **0,2 mm** après arrondi. En prenant $u(\lambda)=3\ \mathrm{nm}$ et $u(D)=0{,}001\ \mathrm{m}$,

$$
u(a_2)=a_2\sqrt{\left(\frac{u(\lambda)}{\lambda}\right)^2+\left(\frac{u(D)}{D}\right)^2+\left(\frac{u(i_a)}{i_a}\right)^2}
$$

On obtient **$u(a_2)\simeq1{,}5\ \mathrm{\mu m}$**. La lecture de l’interfrange est la principale source d’incertitude.

### Q5

#### Solution

En prenant $a_1$ comme valeur de référence, on calcule l’écart normalisé

$$
z=\frac{\lvert a_2-a_1\rvert}{u(a_2)}
$$

En conservant les valeurs non arrondies de $a_2$ et de $u(a_2)$ calculées avec $i_a=12{,}0\ \mathrm{mm}$, on obtient **$z\simeq0{,}16$**, nettement inférieur au seuil usuel de 2. **La mesure interférentielle est compatible avec la référence de 84 µm.**

### Q6

#### Solution

Avec les deux rangées, les maxima s’organisent en **colonnes de taches lumineuses**. Les buses successives d’une même rangée produisent l’espacement horizontal des colonnes. La séparation verticale entre rangées produit des interférences supplémentaires et module la lumière selon la verticale. Comme les deux rangées sont plus éloignées que deux buses voisines d’une rangée, **le pas des taches selon la verticale est plus petit que l’interfrange horizontal**.

## Exercice C — Étude d’un système de refroidissement pour microprocesseur

### Q1

#### Solution

```text
Capsule à 72 °C  →  pâte thermique  →  embase à 60 °C
```

Le transfert thermique spontané se fait **de la capsule chaude vers l’embase plus froide**.

### Q2

#### Solution

Le flux thermique $\Phi_{\rm cond}$ est compté positivement de la capsule vers l’embase.

$$
R_{\rm th}=\frac{T_{\rm capsule}-T_{\rm embase}}{\Phi_{\rm cond}}
$$

Avec un écart de 12 K et un flux de 65 W, **$R_{\rm th}\simeq0{,}18\ \mathrm{K}\cdot\mathrm{W}^{-1}$**.

### Q3

#### Solution

L’aire de contact est $S=1{,}104\times10^{-3}\ \mathrm{m}^2$, d’après les dimensions de la capsule.

$$
e=\lambda S R_{\rm th}
$$

En gardant la valeur de $R_{\rm th}$ avant arrondi, on obtient **$e\simeq0{,}61\ \mathrm{mm}$**. L’épaisseur calculée est faible devant les dimensions latérales de la capsule, ce qui est cohérent avec le modèle de couche mince. Une couche mince permet de remplir les irrégularités du contact tout en limitant sa résistance thermique.

### Q4

#### Solution

Lorsque le débit d’air augmente, la convection forcée évacue davantage d’énergie par unité de temps pour un même écart de température. La loi de Newton implique que **le coefficient $h$ augmente**.

### Q5

#### Solution

Le ventirad passif échange de la chaleur avec l’air. En l’absence de travail et d’alimentation thermique, son taux de variation d’énergie interne est le flux thermique entrant.

$$
\frac{\mathrm dU}{\mathrm dt}=\Phi_{\rm th}
$$

La température est homogène et la capacité thermique est $C$.

$$
C\frac{\mathrm dT}{\mathrm dt}=hS(T_{\rm air}-T)
$$

$$
\boxed{\frac{\mathrm dT}{\mathrm dt}=-\frac{hS}{C}(T-T_{\rm air})}
$$

### Q6

#### Solution

La dérivée $\mathrm dT/\mathrm dt$ s’exprime en $\mathrm{K}\cdot\mathrm{s}^{-1}$ et l’écart $T-T_{\rm air}$ en K. Le facteur $hS/C$ a donc pour unité $\mathrm{s}^{-1}$. **La grandeur $C/(hS)$ est en secondes.**

### Q7

#### Solution

Avec $\tau=C/(hS)$ et $T$ exprimée en degrés Celsius, la solution qui vérifie la condition initiale est

$$
T(t)=22+38\exp(-t/\tau)
$$

L’allure est celle d’une **courbe décroissante et convexe partant de 60 °C**, qui tend vers l’**asymptote horizontale à 22 °C**.

```text
T (°C)
   ↑
60 ●
   │ ╲
   │   ╲
   │     ╲___
   │         ╲________
22 ┆····························
   └───────────────────────────→ t
   0
```

### Q8

#### Solution

L’équation différentielle donne la pente initiale.

$$
T'(0)=-\frac{38\ \mathrm K}{\tau}
$$

Plus $\tau$ est grand, plus la pente en valeur absolue est faible et plus le refroidissement est lent. **$\tau=C/(hS)$ est la constante de temps thermique.** Au bout de $\tau$, l’écart à la température de l’air est divisé par $\exp(1)$ et vaut environ 37 % de sa valeur initiale.

## Bilan

Le simulateur atteint la résolution de mesure demandée. La plage de déclivité dépend de la hauteur de fixation arrière. La simulation mécanique satisfait le délai d’une seconde pour la variation de 4°, et la transmission des quatre trames satisfait le délai d’une milliseconde.

En physique, la puissance de freinage impose un critère distinct de la capacité énergétique du stockage. La mesure optique demande un étalonnage sur plusieurs intervalles et une comparaison tenant compte de l’incertitude. Le refroidissement passif est gouverné par le rapport entre la capacité thermique et la conductance d’échange.
