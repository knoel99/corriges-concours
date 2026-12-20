# Bac technologique STI2D — Enseignements technologiques transversaux - Bac STI2D - Polynésie - Juin 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commits/master/2018/bac-technologique/bac-technologique_sti2d_enseignements-technologiques-transversaux---bac-sti2d---polynesie---juin-2018_2018/brut.md) |

## Présentation du sujet

L’épreuve dure quatre heures. La première partie étudie l’autonomie du Solar Impulse 2, de la production électrique au choix de la structure du fuselage. La seconde, indépendante, vérifie la masse du hangar gonflable et le dimensionnement de ses câbles anti-soulèvement.

## Partie 1 — Comment rendre un avion autonome en énergie sur une distance illimitée par bonnes conditions météorologiques ?

### Q1.1

#### Solution

| Ligne du DR1 | Exigence du DT1 |
| --- | --- |
| 1 | **Aucune émission de CO₂ pendant le fonctionnement**, soit 0 kg de CO₂ par kilomètre en utilisation. |
| 4 | **Voler en autonomie énergétique indéfiniment** en bonnes conditions climatiques. |
| 5 | **Masse totale strictement inférieure à 2 500 kg.** |

### Q1.2

#### Solution

| Critère du DR1 | Diamond DA42 – VI | X-57 de la Nasa | Ehang 184 | Solar Impulse 2 |
| --- | ---: | ---: | ---: | ---: |
| Empreinte CO₂ nulle en utilisation | -1 | -1 | -1 | +1 |
| Distance de 9 000 km sans atterrissage | -1 | -1 | -1 | +1 |
| Absence de consommation d’énergie fossile en vol | -1 | +1 | +1 | +1 |
| Autonomie énergétique en vol | -1 | -1 | -1 | +1 |
| Masse totale inférieure à 2 500 kg | +1 | +1 | +1 | +1 |
| **Total** | **-3** | **-1** | **-1** | **+5** |

Le DT2 attribue une empreinte CO₂ positive au Diamond, au X-57 et à l’Ehang. Leurs autonomies de 2 250, 160 et 30 km sont inférieures à 9 000 km. Le Diamond consomme du gazole. Le X-57 et l’Ehang utilisent une réserve électrique chargée avant le vol. Le Solar Impulse 2 capte l’énergie solaire pendant le vol et recharge ses batteries. Les quatre masses indiquées dans le DT2 sont sous le seuil.

### Q1.3

#### Solution

**Le Solar Impulse 2 est le seul à satisfaire les cinq critères du DR1**, avec un total de **+5** dans les conditions météorologiques prévues.

### Q1.4

#### Solution

Le jour, les cellules photovoltaïques fournissent l’énergie nécessaire pour monter de 5 000 m à 10 000 m tout en rechargeant les batteries. La montée accroît l’**énergie potentielle de pesanteur** de l’avion, que la descente restitue en partie. Au début de la nuit, la descente en vol plané jusqu’à 5 000 m permet de maintenir le vol avec des moteurs au ralenti. **Cette phase réduit l’énergie prélevée sur les batteries** avant le retour au vol en palier.

### Q1.5

#### Solution

Avec $p_{\mathrm{s}}$ la puissance solaire surfacique moyenne et $S_{\mathrm{cel}}$ la surface totale des cellules, l’énergie électrique produite pendant la journée vaut

$$
E_{\mathrm{cel}}=p_{\mathrm{s}}S_{\mathrm{cel}}\Delta t_{\mathrm{j}}\eta_{\mathrm{cel}}
$$

$$
\boxed{E_{\mathrm{cel}}\simeq 381{,}7\ \mathrm{kWh}}
$$

On a utilisé $p_{\mathrm{s}}=0{,}520\ \mathrm{kW\,m^{-2}}$, $S_{\mathrm{cel}}=269{,}5\ \mathrm{m^2}$ et une durée de 12 h au rendement de 22,7 %.

En notant $e_{\mathrm{bat}}$ l’énergie stockable par unité de masse,

$$
C_{\mathrm{bat}}=m_{\mathrm{bat}}e_{\mathrm{bat}}
$$

Avec 633 kg et $e_{\mathrm{bat}}=0{,}260\ \mathrm{kWh\,kg^{-1}}$ d’après le DT3,

$$
\boxed{C_{\mathrm{bat}}\simeq 164{,}6\ \mathrm{kWh}}
$$

### Q1.6

#### Solution

L’énergie nécessaire au vol de jour vaut

$$
E_{\mathrm{c-j}}=\overline{P}_{\mathrm{j}}\Delta t_{\mathrm{j}}
$$

$$
\boxed{E_{\mathrm{c-j}}=154{,}56\ \mathrm{kWh}}
$$

Le vol de jour et la recharge des batteries initialement vides demanderaient au total

$$
E_{\mathrm{c-j}}+C_{\mathrm{bat}}\simeq 319{,}1\ \mathrm{kWh}
$$

**La production d’environ 381,7 kWh couvre les deux besoins** avec une marge d’environ 62,6 kWh dans le bilan du sujet.

### Q1.7

#### Solution

L’énergie nécessaire au vol de nuit vaut

$$
E_{\mathrm{c-n}}=\overline{P}_{\mathrm{n}}\Delta t_{\mathrm{n}}
$$

$$
\boxed{E_{\mathrm{c-n}}=110{,}4\ \mathrm{kWh}}
$$

$$
C_{\mathrm{bat}}-E_{\mathrm{c-n}}\simeq 54{,}2\ \mathrm{kWh}
$$

**La batterie chargée au début de la nuit couvre les douze heures de vol de nuit.**

### Q1.8

#### Solution

Les cellules permettent de voler le jour et de reconstituer la réserve des batteries. Celle-ci couvre le vol jusqu’au jour suivant. **Le cycle de 24 h peut se répéter en autonomie énergétique** dans les conditions météorologiques favorables et pour le profil de vol décrits par le DT3.

### Q1.9

#### Solution

Le sommet de la courbe du DT5 se lit à $\gamma_{\mathrm{opt}}\simeq 0{,}050$. Le DT1 donne la vitesse moyenne de 70 km/h et le diamètre d’hélice de 3,50 m. Dans les unités imposées par l’énoncé,

$$
N_{\mathrm{h,opt}}=\frac{V_{\mathrm a}}{d\,\gamma_{\mathrm{opt}}}
$$

$$
\boxed{N_{\mathrm{h,opt}}\simeq 400\ \mathrm{tr\,min^{-1}}}
$$

L’ordonnée au sommet donne le rendement associé.

$$
\boxed{\eta_{\mathrm{h,max}}\simeq 0{,}80}
$$

### Q1.10

#### Solution

Pour un réducteur, on note $r$ le rapport de la vitesse d’entrée à la vitesse de sortie. Le rapport idéal est

$$
r_{\mathrm{id}}=\frac{N_{\mathrm{m,opt}}}{N_{\mathrm{h,opt}}}
$$

$$
r_{\mathrm{id}}\simeq 10
$$

Le rapport disponible le plus proche dans le DT6 est **9:1, référence DHE008-9**. À 4 000 tr/min en entrée, l’hélice tourne à

$$
N_{\mathrm h}=\frac{N_{\mathrm m}}{r}
$$

$$
\boxed{N_{\mathrm h}\simeq 444\ \mathrm{tr\,min^{-1}}}
$$

Les deux vitesses restent sous les limites du réducteur, respectivement 5 000 tr/min en entrée et 555,5 tr/min en sortie. Les deux optima simultanés demanderaient un rapport de 10:1.

### Q1.11

#### Solution

Dans la chaîne en série du DT4, le rendement global est le produit des quatre rendements.

$$
\eta_{\mathrm{glob}}=\eta_{\mathrm{contrôleur}}\eta_{\mathrm{moteur}}\eta_{\mathrm{réducteur}}\eta_{\mathrm{hélice}}
$$

Avec les rendements de 0,99, 0,91, 0,92 et 0,80 aux points de référence,

$$
\boxed{\eta_{\mathrm{glob,opt}}\simeq 0{,}663}
$$

**Les 66 % ainsi calculés dépassent les 65 % spécifiés dans le DT1.**

### Q1.12

#### Solution

**Le calcul aux rendements optimaux satisfait l’exigence de 65 %.** Avec le DHE008-9 à 4 000 tr/min, l’hélice travaille vers $\gamma\simeq 0{,}045$. Le DT5 donne alors environ 0,78 pour son rendement et le produit des rendements donne environ 0,646 pour la chaîne. **Au point de fonctionnement du montage retenu, la chaîne reste légèrement sous 65 %** (environ 64,6 % selon cette lecture) : la conformité est acquise au rendement optimal de l’hélice, mais pas démontrée à 444 tr/min sans une lecture plus précise du rendement de l’hélice à ce régime.

### Q1.13

#### Solution

Pour des éléments identiques montés en série, les tensions à vide s’additionnent et le courant de court-circuit reste celui d’un élément. Dans deux branches identiques en parallèle, la tension à vide est commune et les courants de court-circuit s’additionnent.

| Ensemble du DR2 | Tension à vide | Courant de court-circuit |
| --- | --- | --- |
| Module, 36 cellules en série | $V_{\mathrm{MOC}}=36V_{\mathrm{OC}}$ soit **21,6 V** | $I_{\mathrm{MCC}}=I_{\mathrm{CC}}$ soit **7,64 A** |
| String, 29 modules en série | $V_{\mathrm{SOC}}=29V_{\mathrm{MOC}}$ soit **626,4 V** | $I_{\mathrm{SCC}}=I_{\mathrm{MCC}}$ soit **7,64 A** |
| Panneau, deux strings en parallèle | $V_{\mathrm{POC}}=V_{\mathrm{SOC}}$ soit **626,4 V** | $I_{\mathrm{PCC}}=2I_{\mathrm{SCC}}$ soit **15,28 A** |

### Q1.14

#### Solution

Sur le DR3, tracer la verticale à l’abscisse **304,5 V** et projeter son intersection avec la caractéristique sur l’axe des courants. On lit environ **15 A**. En branchement direct, avec la tension du pack prise égale à la valeur de référence de l’énoncé,

$$
P_{\mathrm{direct}}=U_{\mathrm{bat}}I_{\mathrm{direct}}
$$

$$
\boxed{P_{\mathrm{direct}}\simeq 4{,}57\ \mathrm{kW}}
$$

### Q1.15

#### Solution

Le pack impose au panneau une tension de fonctionnement proche de 304,5 V. À ce point, la puissance est d’environ 4,57 kW, alors que la puissance maximale indiquée sur le DR3 est de 6,96 kW. **Le branchement direct laisse environ 2,4 kW disponibles sur le panneau inexploités** dans les conditions représentées. Il réduit ainsi l’énergie récupérable pour le vol et la recharge des batteries.

### Q1.16

#### Solution

Les projections du point repéré $P_{\mathrm{MPP}}$ sur les axes du DR3 donnent

$$
\boxed{V_{\mathrm{MPP}}\simeq 500\ \mathrm V}
$$

$$
\boxed{I_{\mathrm{MPP}}\simeq 13{,}9\ \mathrm A}
$$

Ce sont les grandeurs **aux bornes du panneau**. Le courant lu est cohérent avec $I_{\mathrm{MPP}}=P_{\mathrm{MPP}}/V_{\mathrm{MPP}}$ pour la puissance repérée de **6 960 W**.

### Q1.17

#### Solution

**Le module MPPT maintient le panneau au voisinage de son point de puissance maximale** et adapte la tension à celle du pack. Sur le DR3, la puissance récupérable côté panneau passe d’environ 4,57 kW en branchement direct à 6,96 kW au point optimal. La puissance transmise tient compte des pertes du convertisseur.

### Q1.18

#### Solution

Le DT1 limite le déplacement de l’empennage au deux-centième de la longueur $L_{\mathrm f}$ de la partie étudiée.

$$
\delta_{\mathrm{lim}}=\frac{L_{\mathrm f}}{200}
$$

$$
\delta_{\mathrm{lim}}=0{,}0665\ \mathrm m
$$

**Pour 13,3 m de fuselage, la limite arrondie vaut 0,067 m.**

### Q1.19

#### Solution

Sur le DT8, on suit les droites d’indice $E/\rho$ croissant. Parmi les matériaux identifiés, **le composite renforcé de fibres de carbone (CFRP)** se situe sur les plus hauts indices. Il offre le meilleur compromis entre rigidité et masse pour le critère retenu.

### Q1.20

#### Solution

| Géométrie étudiée dans le DT7 | Déplacement maximal | Masse |
| --- | ---: | ---: |
| Tube en carbone HR | 0,062 m | 246,3 kg |
| Treillis en carbone HR | 0,062 m | 101,6 kg |

Les deux variantes respectent la flèche limite. Avec $\Delta m=m_{\mathrm{tube}}-m_{\mathrm{treillis}}$, le gain est de **144,7 kg**, soit **environ 59 %** de la masse du tube. **Le treillis est retenu.**

### Q1.21

#### Solution

Pour le chargement étudié, **le treillis allège le fuselage tout en conservant la même flèche maximale**. La masse économisée réduit les besoins énergétiques du vol.

## Partie 2 — Comment abriter le Solar Impulse 2 entre les étapes ?

### Q2.1

#### Solution

La surface extérieure développée est celle du demi-cylindre courbe. Le DT9 donne un rayon extérieur de 11 m et une longueur de 8,5 m.

$$
S_{\mathrm{ext}}=\pi R_{\mathrm{ext}}L
$$

$$
\boxed{S_{\mathrm{ext}}\simeq 293{,}7\ \mathrm{m^2}}
$$

En ajoutant la soufflerie à la masse d’enveloppe, avec $\mu=0{,}9\ \mathrm{kg\,m^{-2}}$ et $m_{\mathrm{soufflerie}}=52\ \mathrm{kg}$,

$$
m_{1/2}=\mu S_{\mathrm{ext}}+m_{\mathrm{soufflerie}}
$$

$$
\boxed{m_{1/2}\simeq 316{,}4\ \mathrm{kg}}
$$

$$
P_{1/2}=m_{1/2}g
$$

Avec $g\simeq 10\ \mathrm{N\,kg^{-1}}$, on retrouve la valeur demandée.

$$
\boxed{P_{1/2}\simeq 3{,}16\ \mathrm{kN}}
$$

### Q2.2

#### Solution

Le hangar comprend six demi-cylindres, deux quarts de sphère et un module central.

$$
m_{\mathrm{hangar}}=6m_{1/2}+2m_{1/4}+m_{\mathrm{central}}
$$

Avec les masses unitaires de 316,4 kg environ, 394 kg et 655 kg,

$$
\boxed{m_{\mathrm{hangar}}\simeq 3{,}34\ \mathrm t}
$$

**La masse est inférieure à la limite de 3,5 t**, en négligeant celle des câbles comme demandé.

### Q2.3

#### Solution

La conversion de la valeur numérique de la vitesse s’écrit

$$
V_{\mathrm{m/s}}=\frac{V_{\mathrm{km/h}}}{3{,}6}
$$

$$
\boxed{V\simeq 27{,}8\ \mathrm{m\,s^{-1}}}
$$

Le DT10 représente la projection latérale sur le plan vertical $(y,z)$ par un rectangle de hauteur 11 m et de largeur 8,5 m.

$$
S=R_{\mathrm{ext}}L
$$

$$
\boxed{S=93{,}5\ \mathrm{m^2}}
$$

À 10 °C, on lit $\rho\simeq 1{,}25\ \mathrm{kg\,m^{-3}}$. Avec $C_x=1$,

$$
F_{Vx}=\frac12\rho S C_x V^2
$$

$$
\boxed{F_{Vx}\simeq 45{,}1\ \mathrm{kN}}
$$

### Q2.4

#### Solution

À la limite du basculement, la réaction en A est nulle et le module est soumis à trois forces coplanaires non parallèles. À l’équilibre, leurs droites d’action concourent et leur somme vectorielle est nulle.

1. Sur le DR4, prolonger la droite de la résultante en G et celle de l’action des câbles en C. Nommer $J$ leur intersection. La réaction en B a pour droite d’action **$(BJ)$**.
2. Dans le triangle des forces, tracer $\overrightarrow{MN}$ dans le sens de la résultante en G, de longueur **4,52 cm** à l’échelle demandée. Faire passer une parallèle à la direction des câbles par $N$ et une parallèle à $(BJ)$ par $M$. Leur intersection $K$ ferme le triangle.
3. Le vecteur $\overrightarrow{NK}$ représente l’action des câbles vers l’ancrage au sol. Le vecteur $\overrightarrow{KM}$ représente la réaction d’appui, dirigée vers le haut et la gauche sur le DR4.

| Case du DR4 | Résultat du tracé à 1 cm pour 10 kN |
| --- | --- |
| $F_B$ | **Environ 43,3 kN** pour près de 4,33 cm |
| $F_C$ | **Environ 10,1 kN** pour près de 1,01 cm |
| État des câbles | **Tendus**, car l’action en C tire le module vers l’ancrage. |

### Q2.5

#### Solution

Les trois câbles sont supposés se partager également la traction totale de 10,1 kN, d’où

$$
F_{\mathrm{câble}}=\frac{F_C}{3}
$$

$$
F_{\mathrm{câble}}\simeq 3{,}37\ \mathrm{kN}
$$

La section résistante d’acier d’un EIE180 vaut $A_{\mathrm{acier}}=7{,}60\ \mathrm{mm^2}$. En divisant la force en newtons par la section en millimètres carrés, on obtient

$$
\sigma=\frac{F_{\mathrm{câble}}}{A_{\mathrm{acier}}}
$$

$$
\boxed{\sigma\simeq 443\ \mathrm{MPa}}
$$

Avec la limite élastique $R_{\mathrm e}=1\,560\ \mathrm{MPa}$,

$$
s=\frac{R_{\mathrm e}}{\sigma}
$$

$$
\boxed{s\simeq 3{,}52}
$$

**Les câbles EIE180 conviennent pour la traction calculée**, qui reste dans le domaine élastique avec un coefficient supérieur à 1.

### Q2.6

#### Solution

**Le hangar satisfait le critère de masse pour le transport** avec environ 3,34 t sur les 3,5 t autorisées. Sa construction en modules facilite le déplacement et le montage. **Les câbles anti-soulèvement des demi-cylindres conviennent pour le vent latéral de 100 km/h étudié**, avec un coefficient d’environ 3,5 vis-à-vis de la limite élastique.

## Bilan

Sous les conditions de vol du DT3, la production photovoltaïque couvre le vol de jour et la recharge, puis la réserve couvre la nuit. Le MPPT permet d’exploiter la puissance disponible du panneau et le treillis réduit la masse du fuselage à flèche égale. Le hangar respecte sa limite de masse et la vérification en traction valide le choix des câbles anti-soulèvement pour le vent étudié.
