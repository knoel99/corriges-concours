# Bac général Terminale — Sciences de l'ingénieur (spécialité) — jour 1 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a865ed901f9829be06fcb5fb6b98c9db62744348#diff-7f2f0a5ccb5a000d3ec0c42b32d4f2f52287d33f7d1314a88f529137cb5f9f20) |

## Présentation du sujet

L’épreuve du 20 mars 2023 dure 4 heures. La partie sciences de l’ingénieur (3 heures indicatives) étudie la stabilité, l’élévation de la turbine et l’autonomie du robot anti-incendie TAF35. La partie sciences physiques (1 heure indicative) traite du mouvement d’un volant de badminton et de l’isolation thermique d’un méthanier. Les deux parties sont obligatoires et se composent sur des copies séparées, avec les documents réponses DR1 à DR3 pour la première et l’annexe de chronophotographie pour la seconde.

## Partie 1 — Sciences de l’ingénieur

## Sous-partie 1 — Comment assurer la stabilité du véhicule ?

### Q1.1

#### Solution

Le poids est vertical. Son bras de levier par rapport à $I$ est donc la distance horizontale entre $I$ et la verticale passant par $G$. La figure 3 donne $d_1=0{,}25\ \mathrm{m}$ en montée et $d_2=0{,}80\ \mathrm{m}$ en descente. La norme du moment est donnée par

$$
M_I=mgd.
$$

Avec $m=3\,900\ \mathrm{kg}$ et $g=9{,}81\ \mathrm{m\,s^{-2}}$, on obtient

$$
\boxed{M_{I1}\simeq9\,565\ \mathrm{N\,m}}
$$

$$
\boxed{M_{I2}\simeq30\,607\ \mathrm{N\,m}}
$$

La verticale du poids passe du côté de la surface d’appui dans les deux cas. Le poids s’oppose donc au basculement autour de $I$. **Le risque est plus grand en montée, où ce moment stabilisant est plus faible.**

### Q1.2

#### Solution

Entre −45° et +45°, la tension passe linéairement de 0 V à 5 V. La pente vaut 5/90 volt par degré et l’ordonnée à l’origine vaut 2,5 V. Pour $\theta$ exprimé en degrés, on a

$$
\boxed{U_S(\theta)=\left(2{,}5+\frac{\theta}{18}\right)\,\mathrm{V}}
$$

### Q1.3

#### Solution

| Point | Grandeur | Nature |
| --- | --- | --- |
| A | Angle de roulis $\theta_R$ | Analogique |
| B | Tension $U_S$ délivrée par l’inclinomètre | Analogique |
| C | Entier $N$ codé sur 10 bits | Numérique |

### Q1.4

#### Solution

Les extrémités de la plage $0$ à $5\ \mathrm{V}$ correspondent aux codes 0 et 1023. En utilisant les tensions arrondies du DR1, on obtient

$$
N=\operatorname{arrondi}\!\left(1023\,\frac{U_S}{5\ \mathrm{V}}\right).
$$

| Angle de roulis | $U_S$ en V | $N$ en décimal | $N$ sur 10 bits |
| --- | ---: | ---: | --- |
| $+45^\circ$ | 5,00 | 1023 | **1111111111** |
| $+15^\circ$ | 3,33 | 681 | **1010101001** |
| $+12^\circ$ | 3,17 | 649 | 1010001001 |
| $0^\circ$ | 2,50 | 512 | 1000000000 |
| $-12^\circ$ | 1,83 | 374 | 0101110110 |
| $-15^\circ$ | 1,67 | 342 | 0101010110 |
| $-45^\circ$ | 0,00 | 0 | **0000000000** |

Les trois codes binaires en gras sont ceux à inscrire dans les cases ouvertes du DR1.

### Q1.5

#### Solution

Les 1 024 codes délimitent 1 023 intervalles sur l’étendue de mesure de $90^\circ$. Le pas en angle vaut

$$
q_\theta=\frac{90^\circ}{1023}.
$$

**Le pas est d’environ $0{,}088^\circ$, inférieur à $0{,}1^\circ$.** La résolution de la numérisation satisfait le cahier des charges.

### Q1.6

#### Solution

En vue de derrière (figure 3), le côté aval est à gauche pour un roulis positif et à droite pour un roulis négatif. **SP1 fait tourner le véhicule à gauche** quand $\theta_R>15^\circ$. **SP2 le fait tourner à droite** quand $\theta_R<-15^\circ$.

### Q1.7

#### Solution

Programme principal du DR1, appelé toutes les 5 s.

```text
Début
    Lecture de N
    Si N > 681
        Alors exécuter SP1
    Sinon Si N < 342
        Alors exécuter SP2
    Fin Si
Fin
```

Le seuil de retour à $+12^\circ$ correspond au code 649 du DR1. Pour pivoter à gauche, la chenille gauche recule et la droite avance.

```text
Début SP1
    Com_Opérateur [1]
    Lecture « Pos_Turbine_Bas »
    Tant que Pos_Turbine_Bas = 0
        Faire Turbine [-1]
        Lecture « Pos_Turbine_Bas »
    Fin Tant que
    Répéter
        Chenille_Gauche [-1]
        Chenille_Droite [+1]
        Lecture de N
    Jusqu’à N ≤ 649
    Chenille_Gauche [0]
    Chenille_Droite [0]
    Com_Opérateur [0]
Fin
```

## Sous-partie 2 — Comment assurer l’élévation de la turbine ?

### Q1.8

#### Solution

Le bras inférieur 04 est en liaison pivot avec le châssis 01 en $B$. Son mouvement est une **rotation autour de l’axe $(B,\vec z)$**. Le point $I$ décrit un **arc de cercle de centre $B$ et de rayon $BI$**, dans le plan du schéma perpendiculaire à l’axe de rotation.

### Q1.9

#### Solution

Sur le DR2, tracer un arc de centre $B$ et de rayon $BI$. Tracer un second arc de centre $H'$ et de rayon $HI$. Le solide 04 conserve ces deux distances pendant la rotation.

Retenir l’intersection qui conserve le sens de parcours du triangle $BHI$ lorsqu’il devient $BH'I'$. **Cette intersection est $I'$**, à environ 31 mm à droite et 38 mm au-dessus de $B$ sur le document à sa taille d’origine.

### Q1.10

#### Solution

Le centre $C$ du pivot du corps du vérin reste fixe. Les longueurs du vérin dans les deux configurations sont $CI$ et $CI'$. Avec un schéma à l’échelle $1:20$, la course réelle vaut

$$
c=20\,(CI'-CI)_{\text{sur le DR2}}.
$$

Les longueurs mesurées sur le DR2 sont d’environ 37 mm en position basse et 61 mm en position haute. **La course est d’environ 480 mm.**

### Q1.11

#### Solution

On identifie chaque pivot d’après les deux solides qu’il relie.

| Point de la figure 10 | Solides reliés | Centre |
| --- | --- | --- |
| 1 | Châssis 01 et corps de vérin 07a | **C** |
| 2 | Tige de vérin 07b et bras inférieur 04 | **I** |
| 3 | Châssis 01 et bras inférieur 04 | **B** |
| 4 | Bras inférieur 04 et groupe de la turbine | **H** |
| 5 | Châssis 01 et bras supérieur 03 | **A** |
| 6 | Bras supérieur 03 et groupe de la turbine | **F** |

### Q1.12

#### Solution

Le bloc « Derivative » reçoit **la position relative $p_z$ de la tige par rapport au corps du vérin**, en mètres, selon l’axe de la liaison. Scope4 affiche **la vitesse relative de translation de la tige**, en $\mathrm{m\,s^{-1}}$.

$$
v_z=\frac{\mathrm{d}p_z}{\mathrm{d}t}
$$

### Q1.13

#### Solution

Sur les plateaux de la figure 12, l’axe de droite donne **$V\simeq0{,}15\ \mathrm{m\,s^{-1}}$** et l’axe de gauche donne **$F\simeq8\,750\ \mathrm{N}$**. La force et la vitesse étant colinéaires et de même sens, la puissance mécanique d’un vérin est

$$
P=FV.
$$

$$
\boxed{P\simeq1{,}31\ \mathrm{kW}}
$$

### Q1.14

#### Solution

La course nécessaire, d’environ $480\ \mathrm{mm}$, est inférieure à la course maximale de $500\ \mathrm{mm}$. En régime permanent, la puissance demandée à un vérin, d’environ $1{,}31\ \mathrm{kW}$, reste inférieure à la puissance nominale de $1{,}50\ \mathrm{kW}$. **Le choix des vérins est pertinent selon les deux critères étudiés.**

## Sous-partie 3 — L’autonomie du système est-elle assurée ?

### Q1.15

#### Solution

| Lien de puissance du DR3 | Grandeur d’effort | Grandeur de flux |
| --- | --- | --- |
| Alimentation hydraulique des actionneurs | Pression $p$ en Pa | Débit volumique $Q$ en $\mathrm{m^3\,s^{-1}}$ |
| Sortie des vérins d’élévation ou d’inclinaison | Force $F$ en N | Vitesse linéaire $v$ en $\mathrm{m\,s^{-1}}$ |
| Moteur hydraulique vers la turbine | Couple $C$ en $\mathrm{N\,m}$ | Vitesse angulaire $\omega$ en $\mathrm{rad\,s^{-1}}$ |
| Moteur hydraulique vers sa chenille | Couple $C$ en $\mathrm{N\,m}$ | Vitesse angulaire $\omega$ en $\mathrm{rad\,s^{-1}}$ |
| Sortie de chacune des deux chenilles | Force tangentielle de propulsion $T_{\mathrm{g}}$ ou $T_{\mathrm{d}}$ en N | Vitesse d’avance $V$ en $\mathrm{m\,s^{-1}}$ |

### Q1.16

#### Solution

En montée rectiligne, la force de propulsion totale a pour norme $T=T_{\mathrm{g}}+T_{\mathrm{d}}$. La vitesse est constante. On projette le théorème de la résultante dynamique sur $\vec{x}_1$, orienté vers le haut de la pente. La réaction normale a une projection nulle. La réaction tangentielle équilibre la composante du poids dirigée vers l’aval.

$$
T=mg\sin\alpha
$$

$$
\boxed{T\simeq1{,}31\times10^4\ \mathrm{N}}
$$

La vitesse de $3{,}6\ \mathrm{km\,h^{-1}}$ vaut $1{,}0\ \mathrm{m\,s^{-1}}$. La puissance utile à l’avancement vaut

$$
P_{\text{motrice}}=TV.
$$

$$
\boxed{P_{\text{motrice}}\simeq13\ \mathrm{kW}}
$$

### Q1.17

#### Solution

Les deux branches de propulsion ont le même rendement, produit des rendements du moteur hydraulique et de sa chenille en série. La puissance hydraulique totale fournie aux deux branches vaut donc

$$
P_{\text{hydrau-motrice}}=\frac{P_{\text{motrice}}}{\eta_{\text{moteur}}\eta_{\text{chenille}}}.
$$

Avec les rendements $0{,}80$ et $0{,}95$, on obtient **$P_{\text{hydrau-motrice}}\simeq17{,}2\ \mathrm{kW}$**, soit environ 17 kW.

### Q1.18

#### Solution

La puissance mécanique est le produit du couple fourni par le moteur et de la vitesse angulaire de la turbine.

$$
P_{\text{moteur-turbine}}=C_{\text{moteur-turbine}}\,\frac{2\pi N_{\text{turbine}}}{60}
$$

Pour $N_{\text{turbine}}=2\,000\ \mathrm{tr\,min^{-1}}$ et un couple de $77\ \mathrm{N\,m}$, on trouve **$P_{\text{moteur-turbine}}\simeq16{,}1\ \mathrm{kW}$**. Le moteur hydraulique a un rendement de $0{,}80$.

$$
P_{\text{hydrau-turbine}}=\frac{P_{\text{moteur-turbine}}}{\eta_{\text{moteur}}}
$$

$$
\boxed{P_{\text{hydrau-turbine}}\simeq20{,}2\ \mathrm{kW}}
$$

### Q1.19

#### Solution

Les quatre puissances hydrauliques de la figure 14 s’additionnent. La puissance à l’arbre du moteur diesel compense aussi les pertes dans la pompe.

$$
P_{\text{moteur-diesel}}=\frac{P_{\text{hydrau-motrice}}+P_{\text{hydrau-turbine}}+P_{\text{hydrau-élévation-turbine}}+P_{\text{hydrau-inclinaison-turbine}}}{\eta_{\text{pompe}}}
$$

$$
\boxed{P_{\text{moteur-diesel}}\simeq50{,}2\ \mathrm{kW}}
$$

Les puissances en sortie de pompe totalisent $41{,}2\ \mathrm{kW}$ et le rendement vaut $0{,}82$. **Les 53 kW disponibles suffisent** au fonctionnement simultané étudié.

### Q1.20

#### Solution

Le volume du réservoir plein est de $0{,}075\ \mathrm{m^3}$. La masse de gazole à bord vaut

$$
m_{\text{gazole}}=\rho_{\text{gazole}}V_{\text{réservoir}}.
$$

$$
\boxed{m_{\text{gazole}}=63\ \mathrm{kg}}
$$

La puissance maximale est délivrée à $3\,000\ \mathrm{tr\,min^{-1}}$. À ce régime, on lit un débit massique de gazole d’environ $12\ \mathrm{kg\,h^{-1}}$ sur la figure 15.

$$
t_{\text{autonomie}}=\frac{m_{\text{gazole}}}{\dot m_{\text{gazole}}}
$$

On trouve $5{,}25\ \mathrm{h}$, soit **environ 5 h 15 min à puissance maximale**. Les 7 heures annoncées supposent une consommation moyenne plus faible.

## Partie 2 — Sciences physiques

## Exercice A — Forces aérodynamiques sur un volant de badminton

### Q1

#### Solution

Les points $G_3$ et $G_5$ encadrent $G_4$ avec un intervalle total de $2\tau=0{,}080\ \mathrm{s}$. Sur l’annexe, l’étalon de 1,0 m mesure environ 14 mm et le segment $G_3G_5$ environ 20 mm. La distance réelle correspondante est donc d’environ $1{,}4\ \mathrm{m}$.

$$
v_4\simeq\frac{G_3G_5}{2\tau}
$$

$$
\boxed{v_4\simeq18\ \mathrm{m\,s^{-1}}}
$$

### Q2

#### Solution

Sur l’annexe, tracer **depuis $G_4$ une flèche d’environ 3,6 cm, parallèle à $(G_3G_5)$ et orientée de $G_3$ vers $G_5$**, vers le haut et la droite. Cette longueur correspond à $18\ \mathrm{m\,s^{-1}}$ à l’échelle de 1,0 cm pour $5{,}0\ \mathrm{m\,s^{-1}}$.

### Q3

#### Solution

Dans le référentiel terrestre supposé galiléen, le volant est uniquement soumis à son poids dans ce modèle. La deuxième loi de Newton donne

$$
\frac{\mathrm{d}\vec v}{\mathrm{d}t}=-g\,\vec e_y.
$$

L’accélération est nulle selon l’horizontale et vaut $-g$ selon la verticale ascendante. En intégrant chaque composante et en projetant la vitesse initiale sur les deux axes, on obtient

$$
\boxed{v_x(t)=v_0\cos\theta_0}
$$

$$
\boxed{v_y(t)=v_0\sin\theta_0-gt}
$$

### Q4

#### Solution

À $t=0{,}160\ \mathrm{s}$, on applique les expressions de Q3 avec $v_0=40\ \mathrm{m\,s^{-1}}$ et $\theta_0=60^\circ$.

$$
\boxed{v_x=20\ \mathrm{m\,s^{-1}}}
$$

$$
\boxed{v_y\simeq33{,}1\ \mathrm{m\,s^{-1}}}
$$

### Q5

#### Solution

Les axes étant orthogonaux, la norme se calcule par

$$
v_{\text{modèle}}=\sqrt{v_x^2+v_y^2}.
$$

$$
\boxed{v_{\text{modèle}}\simeq39\ \mathrm{m\,s^{-1}}}
$$

Cette valeur est plus du double des $18\ \mathrm{m\,s^{-1}}$ mesurés. **Le modèle sans action de l’air surestime fortement la vitesse.**

### Q6

#### Solution

La force de traînée est opposée à la vitesse. **Depuis $G_1$, tracer une flèche parallèle à $(G_0G_2)$, orientée de $G_2$ vers $G_0$**, vers le bas et la gauche. Le segment $[G_0G_2]$ fournit la direction approchée de la tangente en $G_1$.

### Q7

#### Solution

Pour la vitesse initiale, la norme de la traînée et celle du poids sont

$$
F_D=kv_0^2
$$

$$
P=mg
$$

On trouve $F_D\simeq2{,}2\ \mathrm{N}$ et $P\simeq0{,}052\ \mathrm{N}$, pour $m=5{,}3\times10^{-3}\ \mathrm{kg}$. **La traînée est environ 43 fois plus grande que le poids** au lancement. Il faut la prendre en compte.

### Q8

#### Solution

La figure 2 montre des hauteurs maximales voisines. Lors de la descente, le volant en plastique est plus éloigné horizontalement du point de départ à altitude égale. Cela suggère qu’il subit **une force de traînée plus faible que le volant en plume**, pour des masses et des vitesses comparables.

## Exercice B — Étude thermique d’un méthanier

### Q1

#### Solution

L’environnement extérieur à $39\,^\circ\mathrm{C}$ est plus chaud que le GNL à $-162\,^\circ\mathrm{C}$. **Le transfert thermique spontané s’effectue de l’environnement extérieur vers le GNL**, dans le sens de la flèche.

### Q2

#### Solution

Dans le modèle thermique de l’énoncé, la résistance des parois vaut

$$
R_{\mathrm{th}}=\frac{T_{\text{env}}-T_{\mathrm{GNL}}}{P_{\mathrm{GNL}}}.
$$

L’écart de température est de $201\ \mathrm K$ et la puissance reçue vaut $4{,}00\times10^5\ \mathrm W$.

$$
\boxed{R_{\mathrm{th}}\simeq5{,}0\times10^{-4}\ \mathrm{K\,W^{-1}}}
$$

### Q3

#### Solution

$$
\frac{R_{\mathrm{ce}}}{R_{\mathrm{th}}}\simeq2{,}8\times10^{-4}
$$

**La résistance de la coque externe est environ 3 600 fois plus petite que celle de l’ensemble des parois.** Sa contribution à la résistance totale est négligeable.

### Q4

#### Solution

Les coefficients $h$ modélisent **la convection** aux interfaces entre fluides et parois. Les conductivités $\lambda$ modélisent **la conduction** à travers les coques et l’isolant.

### Q5

#### Solution

À puissance reçue constante,

$$
Q_{\mathrm{GNL}}=P_{\mathrm{GNL}}\,\Delta t.
$$

Pour une journée, $\Delta t=86\,400\ \mathrm s$.

$$
\boxed{Q_{\mathrm{GNL}}\simeq3{,}46\times10^{10}\ \mathrm J}
$$

### Q6

#### Solution

Le changement d’état vérifie $Q_{\mathrm{GNL}}=m_{\text{vap}}\ell_{\text{vap}}$. La masse vaporisée correspond au volume liquide $V$ par $m_{\text{vap}}=\rho V$. Ainsi,

$$
V=\frac{Q_{\mathrm{GNL}}}{\rho\ell_{\text{vap}}}.
$$

Avec $\rho=430\ \mathrm{kg\,m^{-3}}$ et $\ell_{\text{vap}}=5{,}10\times10^5\ \mathrm{J\,kg^{-1}}$, on trouve **environ $1{,}6\times10^2\ \mathrm{m^3}$** de GNL vaporisé en une journée.

### Q7

#### Solution

Le BOR est la fraction du volume initial vaporisée en une journée, exprimée en pourcentage.

$$
\mathrm{BOR}=\frac{V}{V_{\mathrm{GNL}}}
$$

Pour $160\ \mathrm{m^3}$ vaporisés sur $1{,}2\times10^5\ \mathrm{m^3}$ initialement embarqués, **le BOR vaut environ 0,13 % par jour**. Il est supérieur aux 0,09 % par jour du LNG Endeavour. **L’isolation du méthanier étudié est donc moins performante selon ce critère.**

## Bilan

Le codage du roulis offre un pas inférieur à $0{,}1^\circ$. La course et la puissance en régime permanent valident le choix des vérins d’élévation. Le moteur diesel couvre les besoins simultanés des chaînes de puissance, avec environ 5 h 15 min d’autonomie à sa puissance maximale. La comparaison des vitesses du volant impose de tenir compte de la traînée. Le méthanier étudié présente un taux d’évaporation d’environ 0,13 % par jour.
