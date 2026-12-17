# Bac technologique STI2D — Énergies et environnement 2024 — Parc photovoltaïque flottant · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/20dcf680ca494783087d39e7c4f6e90123a1c03a#diff-8de9cc218d1b2f634b86b5f5ae225a319cd638e7a591be30e666cb041c974467) |

## Présentation du sujet

Au lac du Vignoble, à Saint-Élix-le-Château, deux îlots photovoltaïques occupent 12 ha sur les 27,6 ha du plan d’eau. La partie commune étudie leur impact, la disposition des panneaux, la flottaison, l’ancrage et le réseau de supervision. La partie spécifique Énergies et environnement porte sur la production, le raccordement et la détection d’un défaut.

L’épreuve dure **4 h** et comporte **50 questions**. Les deux études sont indépendantes. La première conserve 34 000 panneaux. La seconde évalue une centrale d’environ 13 MWc, avec 30 590 panneaux en partie A puis un effectif adapté aux lignes complètes en partie B.

## Partie commune — 2 h 30, 12 points

## Partie 1 — Le parc photovoltaïque flottant permet-il de réduire l’impact environnemental ?

### Q1.1

#### Solution

Dans le mix français de 2021 du DT1, les trois filières dont le facteur d’émission est non nul sont **le charbon, le fioul et le gaz**.

### Q1.2

#### Solution

Pour une production annuelle $P$ de 15 450 MWh, on note $p_i$ la part de chaque filière exprimée en fraction. Son facteur d’émission est noté $f_i$. On calcule successivement l’énergie et la masse d’équivalent CO₂ de chaque filière.

$$
\begin{aligned}
W_i &= p_i P \\
M_i &= f_i W_i
\end{aligned}
$$

**DR1 — Émissions annuelles pour une production égale à celle du parc**

```text
Filière   Part  MWh/an  t éq. CO₂/MWh  t éq. CO₂/an
-------  -----  ------  -------------  ------------
Gaz      6,3 %  973,35          0,429        417,57
Charbon  0,7 %  108,15          0,986        106,64
Fioul    0,4 %   61,80          0,777         48,02
```

La masse annuelle totale est la somme des masses calculées sans arrondi.

$$
M_{\mathrm{mix}}=15\,450(0{,}063 \times 0{,}429+0{,}007 \times 0{,}986+0{,}004 \times 0{,}777)\ \mathrm{t/an}
$$

$$
\boxed{M_{\mathrm{mix}}\simeq 572{,}2\ \text{t éq.}\ \mathrm{CO_2/an}}
$$

Le DT1 attribue un facteur nul au solaire. À production identique, le parc permet donc d’éviter **environ 572,2 tonnes équivalent CO₂ par an** dans ce modèle.

### Q1.3

#### Solution

La surface des deux îlots comprend les panneaux et les flotteurs. Le taux de couverture du lac vaut

$$
\begin{aligned}
t &= \frac{S_{\text{îlots}}}{S_{\mathrm{lac}}} \\
  &= \frac{12}{27{,}6} \\
  &\simeq 0{,}435 \\
  &\simeq 43{,}5\,\%
\end{aligned}
$$

**L’exigence de couverture strictement inférieure à 50 % est respectée.** La lumière atteint encore les 15,6 ha découverts, soit environ 56,5 % du lac, et y permet la photosynthèse.

### Q1.4

#### Solution

On suppose que chaque hectare de parc au sol produit autant d’électricité qu’à Cintegabelle (DT2). La surface nécessaire pour obtenir 15 450 MWh par an se déduit par proportionnalité.

$$
\begin{aligned}
S_{\mathrm{sol}} &= S_{\mathrm{Cintegabelle}}\frac{E_{\text{Saint-Élix}}}{E_{\mathrm{Cintegabelle}}} \\
&= 7{,}19 \times \frac{15\,450}{6\,700}\ \mathrm{ha} \\
&\simeq 16{,}58\ \mathrm{ha}
\end{aligned}
$$

**DR2 — Comparaison à production égale**

```text
Grandeur                   Cintegabelle       Saint-Élix
-------------------------  ------------  ---------------
Surface occupée                 7,19 ha  12 ha sur l’eau
Énergie par an                6 700 MWh       15 450 MWh
Terres pour 15 450 MWh/an      16,58 ha             0 ha
```

L’implantation des îlots sur le lac épargne donc **16,58 ha de terres cultivables**.

### Q1.5

#### Solution

**DR3 — Évaluation des deux implantations**. Le signe $+$ indique un effet favorable, le signe $-$ un effet défavorable et $0$ un effet neutre dans la grille.

```text
Critère                    Flottant  Au sol
-------------------------  --------  ------
Température et production     +        −
Surfaces cultivables          +        −
Faune et flore                0        0
Impact visuel                 +        −
Maintenance                   −        +
```

**Commentaire sur les surfaces cultivables.** À production identique de 15 450 MWh par an, les îlots occupent le plan d’eau et préservent les 16,58 ha de terres nécessaires au sol.

L’eau limite l’échauffement des cellules et améliore leur production à éclairement égal. Les îlots dépassent l’eau de 44 cm au plus, ce qui les rend plus discrets que les grands panneaux au sol inclinés à 30°. Les nuisances pour la faune et la flore sont limitées et compensées dans les deux cas, notamment par des haies et des nichoirs. L’accès par des passerelles flottantes en milieu humide complique cependant les interventions.

**Le parc flottant est le moins impactant selon cette grille.** Il présente trois avantages, un critère neutre et un inconvénient lié à la maintenance.

### Q1.6

#### Solution

**Le projet réduit les émissions de fonctionnement et préserve les terres cultivables.** Pour 15 450 MWh par an, les 572,2 t éq. CO₂ évitées par rapport au mix du DT1 dépassent l’objectif de réduction de 12 t éq. CO₂ par an fixé dans le DT3. Face à une centrale au sol comparable, il épargne près de 16,6 ha. Le recouvrement limité du lac maintient une zone éclairée. Ces résultats concernent les impacts étudiés et ne constituent pas un bilan du cycle de vie complet.

## Partie 2 — Comment optimiser la production d’énergie électrique dans l’espace disponible du plan d’eau ?

### Q2.1

#### Solution

Le DT5 donne une puissance crête unitaire de 425 Wc pour la référence SPR-MAX3-425. Avec les 34 000 panneaux installés,

$$
\begin{aligned}
P_c &= N P_{\mathrm{module}} \\
&= 34\,000 \times 425\ \mathrm{Wc} \\
&= 14{,}45\ \mathrm{MWc}
\end{aligned}
$$

**La puissance crête installée atteint 14,45 MWc**, soit 1,45 MWc de plus que les 13 MWc annoncés.

### Q2.2

#### Solution

Le DT4 garantit au minimum 92 % de la puissance initiale à 25 ans. La puissance garantie est donc

$$
\begin{aligned}
P_{C25} &= 0{,}92 P_c \\
&= 0{,}92 \times 14{,}45\ \mathrm{MWc} \\
&= 13{,}294\ \mathrm{MWc}
\end{aligned}
$$

**Les 13,294 MWc garantis à 25 ans respectent l’exigence du DT3**, avec une marge de 294 kWc sur le seuil de 13 MWc.

### Q2.3

#### Solution

De jour, le parc injecte de l’énergie sur le réseau. Le **DR4** se complète dans le sens de cette injection.

**Chaîne de panneaux → onduleur → transformateur 400 V/20 kV → poste de livraison → réseau de distribution 20 kV.**

À la sortie des panneaux, puis à l’entrée et à la sortie de l’onduleur, du transformateur et du poste de livraison, les flèches pointent vers la droite. La dernière flèche descend dans le bloc du réseau. La nuit, le réseau alimente les auxiliaires par le poste de livraison.

### Q2.4

#### Solution

Les trois étiquettes du **DR4** s’inscrivent dans l’ordre du trajet de l’énergie.

- **DC BT** entre les panneaux et l’onduleur, en courant continu basse tension.
- **AC BT** entre l’onduleur et le transformateur, en courant alternatif basse tension à 400 V sur le schéma.
- **AC HTA** à la sortie du transformateur, au poste de livraison puis jusqu’au réseau, en courant alternatif à 20 kV.

**L’onduleur convertit le courant continu des panneaux en courant alternatif synchronisé avec le réseau.** Le transformateur élève ensuite la tension à 20 kV.

### Q2.5

#### Solution

La simulation concerne une rangée de vingt modules SPR-MAX3-425, installés sans intégration à un bâtiment.

$$
\begin{aligned}
P_{\text{rangée}} &= N_{\text{rangée}}P_{\mathrm{module}} \\
&= 20 \times 425\ \mathrm{Wc} \\
&= 8{,}5\ \mathrm{kWc}
\end{aligned}
$$

**DR5 — Paramètres à saisir dans PVGIS**

```text
Paramètre          Choix ou valeur
-----------------  -----------------------
Technologie (DT5)  Silicium monocristallin
Montage            À l’air libre
Puissance crête    8,5 kWc
Inclinaison        11°
Azimut             15°
```

Les deux cases à cocher sont **silicium monocristallin** et **à l’air libre**.

### Q2.6

#### Solution

Pour les vingt panneaux inclinés à 11°, la ligne « Total » de la colonne $E_m$ du DT8 donne la valeur à reporter dans le DR6.

$$
\boxed{E_{\mathrm{an}}=10\,002{,}5\ \mathrm{kWh}}
$$

Les douze valeurs mensuelles affichées totalisent 11 967,5 kWh. Pour la comparaison demandée, on conserve le total annuel imprimé.

### Q2.7

#### Solution

La figure 4 mesure le pas $D_p$ entre les bords de deux rangées successives, du même côté de chaque panneau. Les valeurs du DR6 sont donc 158 cm, 205 cm et 251 cm. On les convertit en mètres pour calculer le rapport

$$
R_A=\frac{E_{\mathrm{an}}}{D_p}
$$

À 11°, on obtient par exemple

$$
R_A(11^\circ)=\frac{10\,002{,}5}{1{,}58}\ \mathrm{kWh\,m^{-1}}
$$

**DR6 — Production annuelle d’une rangée de 20 panneaux**

```text
Inclinaison  Pas (m)  Énergie (kWh)  RA (kWh/m)
-----------  -------  -------------  ----------
        11°     1,58       10 002,5     6 330,7
        22°     2,05         12 673     6 182,0
        35°     2,51         13 053     5 200,4
```

### Q2.8

#### Solution

Une rangée isolée produit davantage à 35°, mais l’ombre qu’elle porte impose d’espacer les rangées. Une faible inclinaison limite cet ombrage et permet de placer davantage de rangées sur la même largeur de lac. **À surface disponible fixée, le meilleur des trois couples étudiés est donc 11° et 1,58 m**, avec la plus forte production annuelle par mètre, à pertes de conversion comparables.

## Partie 3 — Comment maintenir des modules photovoltaïques en surface d’un plan d’eau en toute sécurité et en minimisant les impacts environnementaux ?

### Q3.1

#### Solution

Les éléments en gras complètent le **DR7**. Chaque suite décrit le chemin de la charge des panneaux jusqu’à leur appui, d’après le DT9.

- Solution 1, sur flotteurs — Panneaux → fixations → flotteurs → plan d’eau.
- Solution 2, sur pilotis — Panneaux → fixations → plancher → **pilotis** → **fond de l’étang**.
- Solution 3, suspendue — Panneaux → fixations → **plancher** → câbles → **piliers** → rives gauche et droite.

### Q3.2

#### Solution

Le rectangle du DT10 a une longueur de 1 812 mm. Sa largeur est la somme des deux cotes de 1 046 mm et 758 mm. En convertissant les longueurs en mètres, on obtient

$$
\begin{aligned}
S &= L(l_1+l_2) \\
&= 1{,}812(1{,}046+0{,}758)\ \mathrm{m^2} \\
&= 3{,}268848\ \mathrm{m^2}
\end{aligned}
$$

Deux ouvertures de surface $S_1$ et quatre de surface $S_2$ laissent passer la lumière. La surface masquée par un ensemble est donc

$$
\begin{aligned}
S_m &= S-2S_1-4S_2 \\
&= (3{,}268848-2 \times 0{,}063248-4 \times 0{,}035140)\ \mathrm{m^2} \\
&= 3{,}001792\ \mathrm{m^2}
\end{aligned}
$$

Pour la centrale entière,

$$
\begin{aligned}
S_{mt} &= N S_m \\
&= 34\,000 \times 3{,}001792\ \mathrm{m^2} \\
&\simeq 102\,000\ \mathrm{m^2}
\end{aligned}
$$

**Un module masque environ 3,00 m² et l’ensemble du parc environ 10,2 ha.**

### Q3.3

#### Solution

Les panneaux ombragent une partie du lac. Les flotteurs blancs réfléchissent une partie du rayonnement solaire et limitent l’apport de chaleur à l’eau. Sous la structure, le vent renouvelle moins l’air humide au contact de l’eau. **La réduction de la surface exposée, de l’échauffement et du renouvellement de l’air freine l’évaporation.**

### Q3.4

#### Solution

L’ouverture centrale de la figure 5 est constituée d’un rectangle de dimensions $a$ et $d$ et de deux demi-disques qui forment un disque de diamètre $d$. La surface d’appui grisée vaut

$$
\begin{aligned}
S_a &= Ll-ad-\frac{\pi d^2}{4} \\
&= \left(1{,}890 \times 0{,}980-0{,}631 \times 0{,}315-\frac{\pi \times 0{,}315^2}{4}\right)\mathrm{m^2} \\
&\simeq 1{,}5755\ \mathrm{m^2}
\end{aligned}
$$

**La surface d’appui est d’environ 1,58 m².**

### Q3.5

#### Solution

On prend la surface d’appui imposée de **1,60 m²** pour $S_a$. Le volume d’eau déplacé vaut $S_a h_i$. L’eau a une masse volumique de 1 000 kg/m³ et l’ensemble chargé a une masse de 34,4 kg. À l’équilibre, la poussée d’Archimède compense le poids de l’ensemble.

$$
\begin{aligned}
\rho S_a h_i g &= mg \\
h_i &= \frac{m}{\rho S_a} \\
&= \frac{34{,}4}{1\,000 \times 1{,}60}\ \mathrm{m} \\
&= 0{,}0215\ \mathrm{m}
\end{aligned}
$$

$$
\boxed{h_i=21{,}5\ \mathrm{mm}}
$$

### Q3.6

#### Solution

Le flotteur a une épaisseur de 150 mm (figure 6). Sa hauteur émergée vaut

$$
\begin{aligned}
h_{\text{émergée}} &= e-h_i \\
&= (150-21{,}5)\ \mathrm{mm} \\
&= 128{,}5\ \mathrm{mm}
\end{aligned}
$$

**La structure flotte sous la charge étudiée.** La poussée de l’eau équilibre déjà le poids lorsque seule une faible partie de l’épaisseur du flotteur est immergée.

## Partie 4 — Comment stabiliser la position de la centrale sur le lac, éviter sa dérive ?

### Q4.1

#### Solution

La ligne « La rafale maximale de vent » de la fiche de Palaminy (DT11) donne le record de décembre 2011.

$$
\boxed{V_{\max}=33{,}7\ \mathrm{m\,s^{-1}}}
$$

### Q4.2

#### Solution

Sur le DT12, la verticale issue de l’abscisse 33,7 m/s coupe la courbe entre les niveaux 200 et 225 kN. La lecture de l’ordonnée donne, pour l’îlot sud soumis au vent de nord-ouest,

$$
\boxed{F_v\simeq 214\ \mathrm{kN}}
$$

### Q4.3

#### Solution

Dans le tableau du L5K-200 du DT13, le couple moyen mesuré de 6 700 N·m se situe entre 6 404 et 7 294 N·m. La capacité indiquée augmente avec le couple de vissage. On retient **le palier immédiatement inférieur, soit 6 404 N·m**, pour ne pas surestimer la résistance du pieu.

### Q4.4

#### Solution

Pour ce palier, la colonne « Capacité en tension » du DT13 donne la résistance à l’arrachement.

$$
\boxed{T_{A,\mathrm{L5K}}=47{,}3\ \mathrm{kN}}
$$

La valeur de 94,5 kN sur la même ligne correspond à la compression.

### Q4.5

#### Solution

L’axe du pieu fait un angle de 12° avec l’horizontale. Chaque pieu mobilise horizontalement

$$
\begin{aligned}
T_{H,\mathrm{L5K}} &= T_{A,\mathrm{L5K}}\cos 12^\circ \\
&= 47{,}3\cos 12^\circ\ \mathrm{kN} \\
&\simeq 46{,}3\ \mathrm{kN}
\end{aligned}
$$

Le nombre de pieux doit vérifier $nT_{H,\mathrm{L5K}}\geq F_v$. Avec la valeur arrondie,

$$
\begin{aligned}
\frac{F_v}{T_{H,\mathrm{L5K}}} &\simeq \frac{214}{46{,}3} \\
&\simeq 4{,}62
\end{aligned}
$$

Quatre pieux reprennent environ 185 kN et cinq environ 231 kN. **Il faut donc au minimum cinq pieux pour l’îlot sud dans la direction étudiée.**

## Partie 5 — Comment structurer le réseau de communication ?

### Q5.1

#### Solution

Le message 2 du DT7 va de la centrale au logiciel de supervision SCADA. Il transporte **un flux d’informations numériques**, notamment les données de production destinées à l’exploitant.

### Q5.2

#### Solution

La station météo a l’adresse 172.16.64.6/27. Le masque 255.255.255.224 délimite ici le sous-réseau 172.16.64.0/27, dont les adresses d’hôtes vont de 172.16.64.1 à 172.16.64.30.

On peut proposer **172.16.64.5/27** pour la caméra 2, sous réserve que l’adresse soit libre. Elle est distincte de celles du serveur DNS, de la station et du routeur indiquées sur la figure 8.

### Q5.3

#### Solution

La figure 8 montre **trois clients**, les deux caméras et la station météo. En comptant aussi le serveur DNS, on obtient quatre équipements terminaux. Le routeur assure la liaison entre les réseaux.

- Le **LAN** est le réseau local Ethernet du site. Il relie les équipements pour collecter et consulter les données sur place.
- Le **WAN** est le réseau étendu, côté Internet. Il permet de consulter les informations du parc depuis l’extérieur.

## Enseignement spécifique — Énergies et environnement — 1 h 30, 8 points

## Partie A — Quelle quantité d’énergie peut produire la centrale photovoltaïque flottante ?

### QA.1

#### Solution

Pour les 30 590 panneaux de 425 Wc de cette étude,

$$
\begin{aligned}
P_{\mathrm{centrale}} &= N P_{\mathrm{module}} \\
&= 30\,590 \times 425\ \mathrm{Wc} \\
&= 13\,000\,750\ \mathrm{Wc}
\end{aligned}
$$

On retient **13 MWc, soit 13 000 kWc**, pour les estimations annuelles.

### QA.2

#### Solution

Le DRS1 de l’énoncé donne, pour l’installation terrestre inclinée à 38°, une production annuelle spécifique $e_T$ de 1 334,4 kWh par kWc installé. On obtient

$$
\begin{aligned}
E_{CT} &= P_{\mathrm{centrale}}e_T \\
&= 13\,000 \times 1\,334{,}4\ \mathrm{kWh}
\end{aligned}
$$

$$
\boxed{E_{CT}=17\,347\,200\ \mathrm{kWh}\ \text{sur un an}}
$$

### QA.3

#### Solution

Pour la puissance maximale, le DTS2 indique un coefficient de température de $-0{,}27\,\%$ par degré Celsius. Dans la formule du DTS1, $c=-0{,}27$ est la valeur du coefficient exprimée en pourcentage et $\Delta\theta=-2{,}5\ ^\circ\mathrm{C}$ la variation de température d’avril à novembre. Le facteur multiplicatif vaut

$$
\begin{aligned}
k &= 1+\frac{c}{100}\Delta\theta \\
&= 1+\frac{-0{,}27}{100} \times (-2{,}5) \\
&= 1{,}00675
\end{aligned}
$$

Ce facteur s’applique à la production mensuelle du parc flottant à 11°. Les quatre autres mois restent inchangés. Pour avril, par exemple,

$$
\begin{aligned}
e_{\mathrm{FR,avril}} &= k e_{\mathrm{F,avril}} \\
&= 1{,}00675 \times 122{,}7\ \mathrm{kWh/kWc} \\
&\simeq 123{,}5\ \mathrm{kWh/kWc}
\end{aligned}
$$

**DRS1 — Énergie mensuelle en kWh pour 1 kWc installé**

```text
Mois       Sol à 38°  Flottant à 11°  Refroidi à 11°
---------  ---------  --------------  --------------
Janvier         75,7            52,7            52,7
Février         89,2            69,6            69,6
Mars           118,9           104,5           104,5
Avril          125,4           122,7           123,5
Mai            125,0           131,6           132,5
Juin           136,7           137,8           138,7
Juillet        131,4           141,1           142,1
Août           135,5           133,5           134,4
Septembre      124,6           113,5           114,3
Octobre        109,2            88,1            88,7
Novembre        84,1            60,2            60,6
Décembre        78,8            52,1            52,1
---------  ---------  --------------  --------------
Total        1 334,5         1 207,4         1 213,7
```

Les trois cases d’avril, mai et juin valent respectivement **123,5 kWh, 132,5 kWh et 138,7 kWh** pour 1 kWc.

Les totaux imprimés du DRS1 de l’énoncé (1 334,4 et 1 207,5) diffèrent chacun de 0,1 kWh/kWc des sommes des mois affichés.

### QA.4

#### Solution

La somme des douze valeurs de la dernière colonne du DRS1 complété donne une production annuelle spécifique $e_{\mathrm{FR}}$ de 1 213,7 kWh/kWc. Pour la centrale flottante refroidie,

$$
\begin{aligned}
E_{CFR} &= P_{\mathrm{centrale}} e_{\mathrm{FR}} \\
&= 13\,000 \times 1\,213{,}7\ \mathrm{kWh}
\end{aligned}
$$

$$
\boxed{E_{CFR}=15\,778\,100\ \mathrm{kWh}\ \text{sur un an}}
$$

### QA.5

#### Solution

On conserve la référence terrestre de QA.2 et on compare les deux colonnes flottantes sur la base de leurs sommes mensuelles. Sans refroidissement,

$$
\begin{aligned}
E_{CF} &= P_{\mathrm{centrale}} e_F \\
&= 13\,000 \times 1\,207{,}4\ \mathrm{kWh} \\
&= 15\,696\,200\ \mathrm{kWh}
\end{aligned}
$$

La référence commune aux deux rapports est la production terrestre.

$$
\begin{aligned}
R_{FT} &= \frac{E_{CF}}{E_{CT}} \\
&= \frac{15\,696\,200}{17\,347\,200} \\
&\simeq 90{,}48\,\%
\end{aligned}
$$

$$
\begin{aligned}
R_{FRT} &= \frac{E_{CFR}}{E_{CT}} \\
&= \frac{15\,778\,100}{17\,347\,200} \\
&\simeq 90{,}95\,\%
\end{aligned}
$$

**Le refroidissement fait passer la production de 90,48 % à 90,95 % de la référence terrestre.**

### QA.6

#### Solution

La différence entre les deux productions flottantes mesure le gain annuel dû au refroidissement.

$$
\begin{aligned}
\Delta E &= E_{CFR}-E_{CF} \\
&= (15\,778\,100-15\,696\,200)\ \mathrm{kWh} \\
&= 81\,900\ \mathrm{kWh}
\end{aligned}
$$

On divise ce gain par la consommation annuelle moyenne d’un foyer, soit 4 679 kWh.

$$
\begin{aligned}
N_{\mathrm{foyers}} &= \frac{\Delta E}{E_{\mathrm{foyer}}} \\
&= \frac{81\,900}{4\,679} \\
&\simeq 17{,}5
\end{aligned}
$$

Le gain couvre **la consommation annuelle complète de 17 foyers moyens** et environ la moitié de celle d’un dix-huitième.

### QA.7

#### Solution

À puissance crête égale, la centrale flottante refroidie fournit environ 91 % de la production annuelle de la centrale terrestre. Elle valorise le plan d’eau, préserve les surfaces agricoles et reste discrète. Le refroidissement augmente la production flottante de

$$
\begin{aligned}
G &= \frac{\Delta E}{E_{CF}} \\
&= \frac{81\,900}{15\,696\,200} \\
&\simeq 0{,}52\,\%
\end{aligned}
$$

**Le gain de 81,9 MWh par an réduit en partie l’écart avec la centrale terrestre de référence, inclinée à 38°.** Il représente environ 0,47 point de pourcentage lorsqu’on rapporte les deux productions à cette référence.

## Partie B — Quel type d’onduleur et quelle association choisir pour raccorder la centrale au réseau de distribution ?

### QB.1

#### Solution

Le nombre minimal de panneaux pour atteindre 13 MWc est l’entier immédiatement supérieur au quotient de la puissance visée par la puissance unitaire.

$$
\begin{aligned}
N_{\min} &= \left\lceil\frac{P_{\text{visée}}}{P_{\mathrm{module}}}\right\rceil \\
&= \left\lceil\frac{13\,000\,000}{425}\right\rceil \\
&= 30\,589
\end{aligned}
$$

**Il faut au minimum 30 589 panneaux.** Avec 30 588 panneaux, il manquerait 100 Wc.

### QB.2

#### Solution

À puissance maximale, le panneau fournit 70,0 V (DTS2). Les tensions s’ajoutent en série.

$$
\begin{aligned}
n_s &= \frac{U_{\mathrm{ligne}}}{U_{\mathrm{module}}} \\
&= \frac{560}{70{,}0} \\
&= 8
\end{aligned}
$$

**Une ligne comporte huit panneaux en série.**

### QB.3

#### Solution

Pour la suite, l’énoncé retient 30 592 panneaux afin de constituer des lignes complètes.

$$
\begin{aligned}
N_{\mathrm{lignes}} &= \frac{N}{n_s} \\
&= \frac{30\,592}{8}
\end{aligned}
$$

$$
\boxed{N_{\mathrm{lignes}}=3\,824}
$$

### QB.4

#### Solution

La centrale comporte **sept postes de transformation**. La division entière donne

$$
3\,824=7 \times 546+2
$$

Chaque poste reçoit 546 lignes et deux postes reçoivent chacun une ligne supplémentaire. La puissance crête d’un poste comportant $n$ lignes vaut

$$
P_{\mathrm{poste}}=n\,n_s P_{\mathrm{module}}
$$

- **Cinq postes de 546 lignes** ont chacun une puissance de $546 \times 8 \times 425\ \mathrm{Wc}$, soit **1 856,4 kWc**.
- **Deux postes de 547 lignes** ont chacun une puissance de $547 \times 8 \times 425\ \mathrm{Wc}$, soit **1 859,8 kWc**.

La puissance maximale à prendre en compte par poste est donc **environ 1,86 MWc**.

### QB.5

#### Solution

La configuration à 16 onduleurs du DTS3 accepte 1 760 kWc, ce qui est insuffisant pour 1 859,8 kWc. La première configuration convenable est **le conteneur SUNSYS Shelter de 2 200 kWc équipé de 20 onduleurs**.

### QB.6

#### Solution

Pour 20 onduleurs, la puissance photovoltaïque maximale cumulée en entrée vaut $P_{\mathrm{PV,max}}=20P_{\mathrm{PV,unitaire}}$. Les puissances d’entrée du DTS4 donnent les résultats suivants.

- Avec le **P66TL**, on dispose de $20 \times 80\ \mathrm{kW}$, soit **1 600 kW**.
- Avec le **P100TL**, on dispose de $20 \times 120\ \mathrm{kW}$, soit **2 400 kW**.

Le P66TL ne couvre pas la puissance crête de 1 859,8 kWc. **Le SUNSYS P100TL convient en puissance** et la tension de ligne de 560 V appartient à sa plage de suivi du point de puissance maximale, de 450 à 850 V. La limite de la configuration complète du DTS3 reste de 2 200 kWc.

## Partie C — Quelle est l’influence des câbles sur le bon fonctionnement des onduleurs ?

### QC.1

#### Solution

Au point de puissance maximale, le courant de chaque panneau est de 6,07 A (DTS2). Ce courant est commun aux huit panneaux en série d’une ligne. Les courants des seize lignes en parallèle s’ajoutent dans la boîte de jonction.

$$
\begin{aligned}
I_J &= n_{\parallel} I_{\mathrm{module}} \\
&= 16 \times 6{,}07\ \mathrm{A}
\end{aligned}
$$

$$
\boxed{I_J=97{,}12\ \mathrm{A}}
$$

### QC.2

#### Solution

Pour une température ambiante de 70 °C, le facteur de correction du DTS5 est de 1,00. En pose à l’air libre, la section de 10 mm² admet 89 A, ce qui est insuffisant. La section suivante admet 120 A. **La section minimale préconisée d’après le courant admissible est de 16 mm².**

### QC.3

#### Solution

À 90 °C, le DTS5 donne une résistance linéique $r$ de 1,587 Ω/km pour 16 mm². La longueur d’un conducteur est de 0,050 km.

$$
\begin{aligned}
R_{50} &= rL \\
&= 1{,}587 \times 0{,}050\ \Omega \\
&= 0{,}07935\ \Omega
\end{aligned}
$$

Pour **un seul conducteur**, la loi d’Ohm donne

$$
\begin{aligned}
\Delta U_c &= R_{50} I_J \\
&= 0{,}07935 \times 97{,}12\ \mathrm{V} \\
&= 7{,}706472\ \mathrm{V}
\end{aligned}
$$

$$
\boxed{\Delta U_c\simeq 7{,}71\ \mathrm{V}}
$$

### QC.4

#### Solution

Les deux conducteurs de 50 m forment l’aller et le retour. Leurs chutes de tension s’additionnent.

$$
\begin{aligned}
\Delta U_L &= 2\Delta U_c \\
&= 2 \times 7{,}706472\ \mathrm{V} \\
&\simeq 15{,}41\ \mathrm{V}
\end{aligned}
$$

Rapportée à la tension de départ de 560 V, la chute en pourcentage vaut

$$
\begin{aligned}
\delta_U &= \frac{\Delta U_L}{U_{\mathrm{ligne}}} \\
&= \frac{15{,}412944}{560} \\
&\simeq 2{,}75\,\%
\end{aligned}
$$

**La liaison fait perdre 15,41 V, soit environ 2,75 %.**

### QC.5

#### Solution

La puissance dissipée par effet Joule dans les deux conducteurs vaut

$$
\begin{aligned}
P_L &= 2R_{50}I_J^2 \\
&= 2 \times 0{,}07935 \times 97{,}12^2\ \mathrm{W} \\
&\simeq 1\,497\ \mathrm{W}
\end{aligned}
$$

**La perte est d’environ 1,50 kW.** L’abaque du DTS5 donne environ 15 W/m pour ce courant et cette section, soit 1 500 W sur 100 m de conducteur.

### QC.6

#### Solution

**La chute de 2,75 % est inférieure à la limite de 5 %.** Sur 560 V, la perte autorisée est de 28 V. Au point étudié, la tension à l’entrée de l’onduleur est

$$
\begin{aligned}
U_{\text{entrée}} &= U_{\mathrm{ligne}}-\Delta U_L \\
&\simeq (560-15{,}41)\ \mathrm{V} \\
&\simeq 544{,}6\ \mathrm{V}
\end{aligned}
$$

Cette tension appartient à la plage de 450 à 850 V du DTS4. Comme le courant est identique aux deux extrémités, la liaison dissipe aussi **2,75 % de la puissance de départ** à ce point de fonctionnement. Augmenter la section réduirait la résistance et les pertes.

Le DTS4 indique un courant maximal de 80 A par voie de suivi du point de puissance maximale et une section de raccordement en courant continu de 25 à 120 mm². Avec 97,12 A et une section de 16 mm², la liaison étudiée ne peut pas être raccordée directement à une seule voie du P100TL.

## Partie D — Comment identifier un défaut de production ?

### QD.1

#### Solution

Le 16 mars 2022, notamment vers midi, la production mesurée et mise à l’échelle passe nettement sous la prévision du DTS6. L’article signale une pluie de sable saharien. **Un dépôt de poussière sur les panneaux a pu réduire l’éclairement des cellules** et donc la puissance électrique produite.

### QD.2

#### Solution

Le 18 mars, les deux courbes se superposent presque. **Une pluie ayant rincé les panneaux ou un nettoyage manuel** a pu éliminer le dépôt et rétablir l’éclairement des cellules. Les courbes seules ne permettent pas de départager ces hypothèses.

### QD.3

#### Solution

**Comparer la production mesurée à la prévision permet de repérer rapidement une baisse anormale.** Un écart persistant justifie de contrôler les conditions météorologiques, l’état des panneaux et le fonctionnement de l’installation. L’exploitant peut ainsi intervenir pour limiter l’énergie perdue, puis vérifier sur les courbes le retour à la normale.

## Bilan

Sur le lac du Vignoble, les deux îlots couvrent **43,5 % du plan d’eau**. Avec les hypothèses de la partie commune, ils épargnent **16,58 ha de terres cultivables** et évitent **environ 572 t éq. CO₂ par an**. L’inclinaison de 11° donne la meilleure production par mètre disponible. La flottaison est assurée à l’équilibre et cinq pieux suffisent pour l’effort de vent modélisé sur l’îlot sud.

Dans l’étude spécifique à 13 MWc, la production annuelle avec refroidissement atteint **environ 15,78 GWh**. Les 3 824 lignes se répartissent sur sept postes. La chute de tension calculée reste admissible, mais les câbles dissipent de l’énergie. Le suivi à distance permet de repérer les pertes de production inhabituelles.
