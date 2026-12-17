# Bac technologique STI2D — 2I2D ITEC — Centrale photovoltaïque, Mayotte 2022 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/82b7e217e5fdebe54ef881d6e41ed3d034569559#diff-1d778ce74690fb872dce2e0c5d11752ef08a185fd7fe0c25be16ce7f0bc433b4) |

## Présentation du sujet

La centrale de Porette de Nérone, en Corse, produit de l’électricité pour le réseau d’Aléria. L’étude porte sur le choix du site, l’orientation et le raccordement des panneaux, puis sur la mise à l’horizontale des lignes par grand vent et la tenue de leurs supports.

L’épreuve dure **4 h**. La partie commune vaut **12 points** en 2 h 30, avec les parties 1, 2, 3 et 6 obligatoires et **une seule partie au choix entre 4 et 5**. Les parties A, B et C de l’enseignement spécifique ITEC sont obligatoires et valent **8 points** en 1 h 30. Les deux options sont corrigées ici.

## Partie 1 — Pourquoi implanter la centrale à Porette de Nérone ?

### Q1.1

#### Solution

Trois caractéristiques du site justifient son choix d’après la mise en situation et le DT1.

- Le **fort ensoleillement** du climat méditerranéen favorise la production photovoltaïque.
- La **proximité d’un poste source**, à moins de 5 km, facilite le raccordement au réseau qui dessert Aléria.
- Le **maintien du pâturage** entre et sous les panneaux préserve un usage agricole des terres.

### Q1.2

#### Solution

La **tonne équivalent pétrole** (tep) permet de comparer les énergies fournies par des sources différentes. Une tep représente 11,63 MWh. Pour la production annuelle annoncée dans la présentation,

$$
\begin{aligned}
E_{\mathrm{PV}} &= \frac{E_{\mathrm{MWh}}}{11{,}63}\\
&= \frac{5\,700}{11{,}63}\\
&\approx \boxed{490\ \mathrm{tep/an}}.
\end{aligned}
$$

### Q1.3

#### Solution

En affectant les 7,8 ha aux biocarburants de deuxième génération, on obtient au maximum, pour une productivité annuelle $p$ de 7,5 tep par hectare,

$$
\begin{aligned}
E_{\mathrm{bio,max}} &= S\,p\\
&= 7{,}8\times 7{,}5\\
&= \boxed{58{,}5\ \mathrm{tep/an}}.
\end{aligned}
$$

### Q1.4

#### Solution

Une production de 5 700 MWh représente 5 700 000 kWh sur un an. Avec une consommation moyenne de 2 300 kWh par personne et par an,

$$
\begin{aligned}
N &= \frac{E_{\mathrm{annuelle}}}{e_{\mathrm{habitant}}}\\
&= \frac{5\,700\,000}{2\,300}\\
&\approx \boxed{2\,478\ \text{habitants}}.
\end{aligned}
$$

**La production couvre en bilan annuel les besoins moyens des 1 957 habitants d’Aléria.** Le surplus équivaut à la consommation annuelle d’environ 521 personnes.

### Q1.5

#### Solution

Le DR1 distingue les trois dépenses initiales des deux charges annuelles. L’investissement initial $I_0$ vaut, en euros,

$$
\begin{aligned}
I_0 &= I_{\mathrm{construction}}+I_{\mathrm{compensation}}+I_{\mathrm{ligne}}\\
&= 11\,800\,000+110\,000+390\,000\\
&= \boxed{12\,300\,000\ \text{euros}}.
\end{aligned}
$$

Pour le rachat par EDF, la moyenne précisée dans l’énoncé financier est de 5 680 MWh par an. Avec un tarif $p$ de 0,15 € par kWh,

$$
\begin{aligned}
R_{\mathrm{an}} &= E_{\mathrm{an}}\,p\\
&= 5\,680\,000\times 0{,}15\\
&= 852\,000\ \text{euros}.
\end{aligned}
$$

Chaque montant annuel est multiplié par 20. Le **DR1** complété en euros donne les valeurs suivantes.

```text
Investissement initial  Montant (€)
----------------------  -----------
Construction             11 800 000
Compensation                110 000
Enfouissement (5 km)        390 000
Total investi            12 300 000

Exploitation (€)         Par an  Sur 20 ans
----------------------  -------  ----------
Taxe locale             106 500   2 130 000
Maintenance              83 500   1 670 000
Total des dépenses      190 000   3 800 000
Recettes du rachat EDF  852 000  17 040 000
```

Avec la production arrondie de **5 700 MWh** retenue dans le DR1 corrigé, les recettes s’élèvent à **855 000 € par an**, soit **17 100 000 € en vingt ans**. Les dépenses sont inchangées.

### Q1.6

#### Solution

Le coût cumulé sur vingt ans comprend l’investissement et les frais d’exploitation.

$$
\begin{aligned}
D_{\mathrm{total}} &= I_0+20D_{\mathrm{an}}\\
&= 12\,300\,000+3\,800\,000\\
&= 16\,100\,000\ \text{euros}.
\end{aligned}
$$

$$
\begin{aligned}
G_{20} &= 20R_{\mathrm{an}}-D_{\mathrm{total}}\\
&= 17\,040\,000-16\,100\,000\\
&= \boxed{940\,000\ \text{euros}}.
\end{aligned}
$$

Avec 5 700 MWh par an, le même calcul donne **1 000 000 € de gain**. **La centrale est rentable dans les deux hypothèses**, pour les seuls postes du DR1 et sans actualisation.

## Partie 2 — Comment optimiser la position des panneaux photovoltaïques ?

### Q2.1

#### Solution

Sur le **DR2**, le Soleil à 9 h est à droite, côté est. Tracer la demi-droite issue du repère **9 h**, passant par le bord supérieur **A du panneau 1**, puis la prolonger vers la gauche et vers le bas. On note $I$ son intersection avec le panneau 2.

### Q2.2

#### Solution

Notons $H$ le bord haut du panneau 2 et $B$ son bord bas. Hachurer **la partie comprise entre $I$ et $B$**, du côté du panneau 1. La partie $HI$ reste éclairée. La largeur de la rangée étant constante, la fraction éclairée se mesure le long du panneau incliné sur le DR2.

$$
\begin{aligned}
\frac{S_{\text{éclairée}}}{S_{\mathrm{totale}}} &= \frac{HI}{HB}\\
&\approx \boxed{40\,\%}.
\end{aligned}
$$

**Environ 60 % de la surface est à l’ombre** à 9 h. Cette occultation réduit la production du panneau 2.

### Q2.3

#### Solution

Pour une inclinaison de 45°, le dernier point à sortir de l’ombre est le bord inférieur $B$ du panneau 2. La droite passant par $B$ et A, prolongée vers l’est, rencontre la trajectoire solaire au repère **10 h**. C’est l’heure de disparition de l’ombre.

### Q2.4

#### Solution

Sur le **DR3**, choisir la même orientation pour les deux panneaux. Depuis le point 9 h, faire passer le rayon par le bord haut du panneau 1 dans chaque position envisagée. À la limite de l’ombrage, ce rayon effleure le bord bas du panneau 2. La position en pointillés correspondante donne

$$\boxed{\alpha\approx -20^\circ}$$

### Q2.5

#### Solution

Le matin, pendant la production, le système fonctionne en **backtracking avant 10 h**, puis en **tracking à partir de 10 h**. Sur une journée symétrique autour de 14 h, le suivi solaire s’étend de **10 h à 18 h**. Le backtracking reprend après 18 h tant que les panneaux reçoivent le soleil.

## Partie 3 — Comment répartir les panneaux photovoltaïques sur le terrain ?

### Q3.1

#### Solution

Chaque bloc comporte neuf lignes de treize panneaux.

$$
\begin{aligned}
n_{\mathrm{bloc}} &= n_{\mathrm{lignes}}\,n_{\text{par ligne}}\\
&= 9\times 13\\
&= \boxed{117\ \text{panneaux}}.
\end{aligned}
$$

### Q3.2

#### Solution

L’emprise au sol d’un bloc est celle d’un rectangle de 50 m sur 15 m.

$$
\begin{aligned}
S_{\mathrm{bloc}} &= L\,\ell\\
&= 50\times 15\\
&= \boxed{750\ \mathrm{m^2}}.
\end{aligned}
$$

Sur les 78 000 m² annoncés, le nombre théorique est

$$
\begin{aligned}
N_{\mathrm{th}} &= \frac{S_{\mathrm{terrain}}}{S_{\mathrm{bloc}}}\\
&= \frac{78\,000}{750}\\
&= \boxed{104\ \text{blocs}}.
\end{aligned}
$$

### Q3.3

#### Solution

On réserve 10 m de circulation sur chaque bord. La longueur utile de la première bande est donc de 510 m sur les 530 m du terrain. On place les blocs côte à côte, à raison de 15 m par bloc, dans des bandes de 50 m de profondeur, de droite à gauche à partir du bloc 001. Le côté oblique fait perdre 55 m par bande. Le décrochement à droite retire encore 180 m à la dernière.

```text
Bande        Longueur utile (m)  Blocs  Repères
-----  ------------------------  -----  ---------
    1        530 − 2 × 10 = 510     34  001 à 034
    2            510 − 55 = 455     30  035 à 064
    3        510 − 2 × 55 = 400     26  065 à 090
    4  510 − 3 × 55 − 180 = 165     11  091 à 101
```

On divise chaque longueur disponible par 15 m et on garde la partie entière. On obtient **34 + 30 + 26 + 11, soit 101 blocs**.

### Q3.4

#### Solution

Le nombre de modules de la centrale est

$$
\begin{aligned}
N_{\mathrm{PV}} &= N_{\mathrm{blocs}}\,n_{\mathrm{bloc}}\\
&= 101\times 117\\
&= \boxed{11\,817\ \text{panneaux}}.
\end{aligned}
$$

**Le total coïncide avec la multiplicité du bloc « Module solaire » du DT2.**

## Partie 4 — Comment assurer l’ancrage des portiques en cas de vent extrême ?

### Q4.1

#### Solution

Les treize actions du vent sur les panneaux du portique ont même direction et même sens. Avec $F_a$ égal à 1 kN par panneau,

$$
\begin{aligned}
F_p &= n\,F_a\\
&= 13\times 1\\
&= \boxed{13\ \mathrm{kN}}.
\end{aligned}
$$

### Q4.2

#### Solution

Le poteau intermédiaire reprend la moitié de l’action totale.

$$
\begin{aligned}
F_{am} &= \frac{F_p}{2}\\
&= \boxed{6{,}5\ \mathrm{kN}}.
\end{aligned}
$$

L’action est dirigée à 45° sous l’horizontale, vers la droite. Avec $x$ positif vers la droite et $y$ positif vers le haut,

$$
\begin{aligned}
F_t &= F_{am}\cos 45^\circ\\
&\approx \boxed{+4{,}60\ \mathrm{kN}}\\
F_v &= -F_{am}\sin 45^\circ\\
&\approx \boxed{-4{,}60\ \mathrm{kN}}.
\end{aligned}
$$

L’intensité de chaque composante est de **4,60 kN**.

### Q4.3

#### Solution

Avec le vent de face, la composante verticale est descendante. Le poteau travaille en **compression** et tend à s’enfoncer. Quand le vent vient de l’arrière, l’action normale au panneau s’inverse. La composante verticale sollicite le poteau en **traction** et tend à l’arracher du sol.

### Q4.4

#### Solution

La ligne d’action de $F_t$ passe par O, à la hauteur $h$ de 1,5 m au-dessus de E. La force vers la droite tend à faire tourner le poteau dans le sens horaire, opposé au sens positif choisi.

$$
\begin{aligned}
M_E &= -hF_t\\
&\approx -1{,}5\times 4{,}60\\
&\approx \boxed{-6{,}9\ \mathrm{kN\cdot m}}.
\end{aligned}
$$

Ce moment **fléchit le poteau et tend à le renverser** autour de son pied.

### Q4.5

#### Solution

L’**ancrage de 1,5 m dans le sol** mobilise les réactions du terrain le long de la partie enterrée. Il s’oppose à l’enfoncement, à l’arrachement et, grâce aux réactions latérales, au basculement sous l’effet du moment de renversement.

## Partie 5 — Comment mesurer la vitesse du vent pour piloter le tracker ?

### Q5.1

#### Solution

La vitesse du vent doit être exprimée dans l’unité de l’axe horizontal du DR5.

$$
\begin{aligned}
v &= \frac{v_{\mathrm{km/h}}}{3{,}6}\\
&= \frac{90}{3{,}6}\\
&= 25\ \mathrm{m/s}.
\end{aligned}
$$

La verticale à cette abscisse coupe la droite à mi-hauteur de la plage de 0 à 10 V. La tension au seuil de mise en sécurité est **5 V**.

### Q5.2

#### Solution

Le mot de 8 bits code les entiers de 0 à 255. Les deux codes extrêmes correspondent à 0 et 10 V. Le pas de tension vaut

$$
\begin{aligned}
q_U &= \frac{U_{\max}-U_{\min}}{2^8-1}\\
&= \frac{10}{255}\ \mathrm{V}\\
&\approx \boxed{39{,}2\ \mathrm{mV}}.
\end{aligned}
$$

### Q5.3

#### Solution

La pleine échelle de 10 V correspond à 50 m/s. Un incrément de code représente donc la variation de vitesse

$$
\begin{aligned}
q_v &= \frac{v_{\max}-v_{\min}}{255}\\
&= \frac{50\times 3{,}6}{255}\ \mathrm{km/h}\\
&\approx \boxed{0{,}71\ \mathrm{km/h}}.
\end{aligned}
$$

Même un pas entier est inférieur à 3 km/h. **La résolution du convertisseur est suffisante pour la tolérance de ±3 km/h.**

### Q5.4

#### Solution

Le masque **255.255.255.0** fixe les 24 premiers bits de l’adresse IPv4. Il reste huit bits pour identifier les hôtes. On réserve l’adresse du réseau et celle de diffusion.

$$
\begin{aligned}
N_{\text{hôtes}} &= 2^{32-24}-2\\
&= \boxed{254\ \text{hôtes}}.
\end{aligned}
$$

### Q5.5

#### Solution

On applique l’opération ET logique bit à bit entre chaque adresse et le masque 255.255.255.0.

```text
Équipement            Adresse IPv4     Adresse réseau
--------------------  ---------------  --------------
Station météo 1       192.168.200.201  192.168.200.0
Contrôleur principal  192.168.200.100  192.168.200.0
```

Les deux adresses d’hôte sont distinctes et appartiennent au **même sous-réseau 192.168.200.0/24**. Les appareils peuvent donc **communiquer directement sur le réseau local**, sans passer par un routeur.

## Partie 6 — Comment assembler la chaîne de production d’énergie électrique ?

### Q6.1

#### Solution

Le **DR6** reprend les nombres de composants du DT2. Les sigles DC et AC désignent respectivement le courant continu et le courant alternatif.

```text
Composant                Nombre  Entrée   Sortie
-----------------------  ------  -------  ------
Modules photovoltaïques  11 817  —        DC
Onduleurs                     6  DC       AC
Transformateurs               3  AC       AC
```

**L’onduleur convertit le continu en alternatif.** Le transformateur élève ensuite la tension alternative pour alimenter le réseau.

### Q6.2

#### Solution

Le DT3 donne **1 559 mm de longueur, 1 046 mm de largeur et 46 mm d’épaisseur**. La surface de la face exposée est

$$
\begin{aligned}
S &= L\,\ell\\
&= 1{,}559\times 1{,}046\ \mathrm{m^2}\\
&\approx \boxed{1{,}63\ \mathrm{m^2}}.
\end{aligned}
$$

### Q6.3

#### Solution

Pour un éclairement énergétique $G$ de 1 000 W/m² et une température de cellule de 25 °C, la puissance solaire reçue vaut

$$
\begin{aligned}
P_{\mathrm{RP}} &= G\,S\\
&= 1\,000\times 1{,}559\times 1{,}046\ \mathrm{W}\\
&\approx \boxed{1\,631\ \mathrm{W}}.
\end{aligned}
$$

La puissance électrique nominale du module est de 320 W. Son rendement est donc

$$
\begin{aligned}
\eta_{\mathrm{PV}} &= \frac{P_{\text{élec}}}{P_{\mathrm{RP}}}\\
&\approx \frac{320}{1\,631}\\
&\approx \boxed{19{,}6\,\%}.
\end{aligned}
$$

### Q6.4

#### Solution

- **Figure 1 — Association en série.** La borne négative du premier module est reliée à la borne positive du second. Un même courant les traverse.
- **Figure 2 — Association en parallèle ou en dérivation.** Les bornes de même signe sont reliées entre elles. Les deux modules sont soumis à la même tension.

### Q6.5

#### Solution

Les tensions des treize modules en série s’additionnent. Les neuf chaînes en parallèle conservent cette tension et leurs courants s’additionnent.

$$
\begin{aligned}
U_{\mathrm{bloc}} &= 13\,U_{\mathrm{module}}\\
&= 13\times 54{,}7\ \mathrm{V}\\
&= \boxed{711{,}1\ \mathrm{V}}\\
I_{\mathrm{bloc}} &= 9\,I_{\mathrm{module}}\\
&= 9\times 5{,}86\ \mathrm{A}\\
&= \boxed{52{,}74\ \mathrm{A}}.
\end{aligned}
$$

### Q6.6

#### Solution

On répartit les blocs par division entière entre six onduleurs.

$$101=6\times16+5$$

Chaque onduleur reçoit seize blocs, puis chacun des cinq premiers reçoit un bloc supplémentaire. De haut en bas, le **DR7** porte donc **17, 17, 17, 17, 17 et 16 blocs**. L’écart entre les charges est limité à un bloc.

### Q6.7

#### Solution

Sur chacun des cinq onduleurs les plus chargés, les dix-sept blocs sont raccordés en parallèle. La tension reste de 711,1 V.

$$
\begin{aligned}
I_{\text{entrée}} &= n_{\max}\,I_{\mathrm{bloc}}\\
&= 17\times 52{,}74\ \mathrm{A}\\
&= \boxed{896{,}58\ \mathrm{A}}.
\end{aligned}
$$

$$
\begin{aligned}
P_{\text{entrée}} &= U_{\mathrm{bloc}}\,I_{\text{entrée}}\\
&= 711{,}1\times 896{,}58\ \mathrm{W}\\
&\approx \boxed{638\ \mathrm{kW}}.
\end{aligned}
$$

Les cinq onduleurs reliés à dix-sept blocs doivent accepter **environ 897 A et au moins 638 kW en entrée**, en arrondissant la puissance au kilowatt supérieur. Si les six onduleurs sont identiques, cette charge maximale dimensionne le modèle commun.

## Partie A — La chaîne de puissance permet-elle de manœuvrer l’ensemble des panneaux par grand vent ?

En enseignement spécifique ITEC, un motoréducteur entraîne les neuf lignes d’un bloc. On détermine d’abord l’action du vent sur un panneau, puis le couple à fournir à une ligne entière.

## Sous-partie A1 — Quels efforts exerce un vent de 90 km/h sur les panneaux photovoltaïques ?

### QA.1.1

#### Solution

Sur le DTS1, la courbe de l’effort aérodynamique est minimale au voisinage de **0°**, pour un panneau horizontal. L’effort y est d’environ 360 N, contre plus de 1 000 N à 45°. **La position horizontale réduit au minimum la prise au vent** et soulage les supports et la transmission.

### QA.1.2

#### Solution

À 45°, le DTS1 donne environ **750 N de traînée**, **750 N de portance** et **1 050 N de résultante aérodynamique**. Sur le DRS1, la traînée est dirigée vers la droite et la portance vers le bas. Au centre de poussée P, la résultante a un moment nul.

$$
\mathcal{T}_{\mathrm{vent}\to\mathrm{panneau}}(P)=
\begin{pmatrix}
750 & 0\\
-750 & 0\\
0 & 0
\end{pmatrix}_{(x,y,z)}
$$

La première colonne donne les composantes de la force en N et la seconde celles du moment en N·m.

### QA.1.3

#### Solution

Placer **P au quart de AB en partant de A**, entre A et le pivot O. La distance réelle vaut

$$
\begin{aligned}
AP &= \frac{AB}{4}\\
&= \frac{1\,559}{4}\ \mathrm{mm}\\
&= \boxed{389{,}75\ \mathrm{mm}}.
\end{aligned}
$$

Les trois vecteurs partent de P. À l’échelle de 200 N par centimètre, la longueur en centimètres est $\ell=F/200$ pour $F$ exprimée en newtons.

- **Traînée** $\vec F_{\mathrm{tr}}$ de 3,75 cm à l’horizontale vers la droite.
- **Portance** $\vec F_{\mathrm{po}}$ de 3,75 cm à la verticale vers le bas.
- **Résultante** $\vec F_a$ d’environ 5,3 cm, perpendiculaire à AB, vers la droite et le bas.

La lecture directe de 1 050 N donne 5,25 cm pour la résultante. La diagonale tracée à partir des composantes arrondies mesure 5,30 cm.

### QA.1.4

#### Solution

Sur le second graphique du DTS1, à l’abscisse 45°, la courbe passe légèrement au-dessus de 400 N·m. Le couple résistant à vaincre pour **un panneau** vaut

$$\boxed{C_r\approx 410\ \mathrm{N\cdot m}}$$

### QA.1.5

#### Solution

Les treize panneaux d’une ligne ont la même inclinaison. Leurs couples résistants s’ajoutent autour de l’axe commun.

$$
\begin{aligned}
C_u &= n\,C_r\\
&\approx 13\times 410\ \mathrm{N\cdot m}\\
&\approx \boxed{5\,330\ \mathrm{N\cdot m}}.
\end{aligned}
$$

## Sous-partie A2 — Quelle est la puissance nécessaire pour déplacer les panneaux photovoltaïques par grand vent ?

### QA.2.1

#### Solution

La rotation imposée correspond à un huitième de tour en 30 s, soit une demi-minute. Pour une rotation uniforme, la vitesse minimale en tours par minute est

$$
\begin{aligned}
N_u &= \frac{\Delta\theta/360^\circ}{t_{\mathrm{min}}}\\
&= \frac{45/360}{30/60}\\
&= \boxed{0{,}25\ \mathrm{tr/min}}.
\end{aligned}
$$

La vitesse angulaire correspondante vaut

$$
\begin{aligned}
\omega_u &= \frac{2\pi N_u}{60}\\
&= \frac{2\pi\times 0{,}25}{60}\ \mathrm{rad/s}\\
&\approx \boxed{0{,}0262\ \mathrm{rad/s}}.
\end{aligned}
$$

### QA.2.2

#### Solution

Pour une ligne, à la vitesse minimale et avec le couple imposé de 5 330 N·m,

$$
\begin{aligned}
P_u &= C_u\,\omega_u\\
&\approx 5\,330\times 0{,}0262\ \mathrm{W}\\
&\approx \boxed{140\ \mathrm{W}}.
\end{aligned}
$$

### QA.2.3

#### Solution

Le secteur comporte 125 dents sur 90°. La roue complète équivalente porte donc $4\times125$ dents, soit 500 dents. La vis possède deux filets. D’après la colonne correspondante du DTS2,

$$
\begin{aligned}
R &= \frac{N_{\mathrm{sortie}}}{N_{\text{entrée}}}\\
&= \frac{n_{\mathrm{filets}}}{Z_{\mathrm{roue}}}\\
&= \frac{2}{500}\\
&= \boxed{\frac{1}{250}}.
\end{aligned}
$$

Le **rendement vaut 0,64**, soit 64 %. Le mécanisme est **irréversible**. La vis entraîne la roue, mais la roue ne peut pas entraîner la vis.

### QA.2.4

#### Solution

Avec une transmission réversible, le vent pourrait faire pivoter les panneaux, entraîner la vis et agir sur l’arbre commun. **Le maintien de la position commandée ne serait plus garanti à moteur arrêté.** Une erreur d’orientation diminuerait la production et imposerait des corrections consommatrices d’énergie. Une inclinaison accrue augmenterait aussi l’effort aérodynamique et le couple à vaincre.

### QA.2.5

#### Solution

La puissance $P_m$ à fournir à l’entrée du réducteur d’une ligne se déduit du rendement.

$$
\begin{aligned}
\eta &= \frac{P_u}{P_m}\\
P_m &= \frac{P_u}{\eta}\\
&= \frac{140}{0{,}64}\ \mathrm{W}\\
&\approx \boxed{218{,}8\ \mathrm{W}}.
\end{aligned}
$$

### QA.2.6

#### Solution

Le motoréducteur fournit une puissance nominale de 3 kW, soit 3 000 W. À la vitesse minimale imposée, le nombre de lignes complètes qu’il peut entraîner vaut

$$
\begin{aligned}
n_{\max} &= \left\lfloor\frac{P_N}{P_m}\right\rfloor\\
&= \left\lfloor\frac{3\,000}{218{,}75}\right\rfloor\\
&= \boxed{13\ \text{lignes}}.
\end{aligned}
$$

### QA.2.7

#### Solution

L’arbre de sortie du motoréducteur entraîne la vis à 65 tr/min. La vitesse de la structure mobile est

$$
\begin{aligned}
N_s &= R\,N_N\\
&= \frac{65}{250}\ \mathrm{tr/min}\\
&= \boxed{0{,}26\ \mathrm{tr/min}}.
\end{aligned}
$$

Le retour de 45° à l’horizontale correspond à un huitième de tour. À vitesse constante, la durée en secondes vaut

$$
\begin{aligned}
t &= \frac{60}{N_s}\frac{45}{360}\\
&= \frac{60}{8\times 0{,}26}\ \mathrm{s}\\
&\approx \boxed{28{,}85\ \mathrm{s}}.
\end{aligned}
$$

### QA.2.8

#### Solution

À la vitesse minimale demandée, les neuf lignes nécessitent à l’entrée des réducteurs

$$
\begin{aligned}
P_9 &= 9\,P_m\\
&= 9\times 218{,}75\ \mathrm{W}\\
&\approx 1{,}97\ \mathrm{kW}.
\end{aligned}
$$

Quand la structure mobile tourne à 0,26 tr/min, on vérifie la puissance pour neuf lignes en conservant le couple maximal de 5 330 N·m par ligne sur la plage de manœuvre.

$$
\begin{aligned}
P_{9,\text{nom}} &= \frac{9C_u}{\eta}\,\frac{2\pi N_s}{60}\\
&= \frac{9\times 5\,330}{0{,}64}\,\frac{2\pi\times 0{,}26}{60}\ \mathrm{W}\\
&\approx 2{,}04\ \mathrm{kW}.
\end{aligned}
$$

**La motorisation peut manœuvrer les neuf lignes par un vent de 90 km/h.** Au régime nominal, les 2,04 kW nécessaires restent inférieurs aux 3 kW disponibles et le retour prend 28,85 s, sous la limite de 30 s.

## Partie B — La structure porteuse peut-elle résister aux conditions météorologiques extrêmes ?

### QB.1

#### Solution

On retient ici la résultante de **1 057 N par panneau** imposée pour la simulation. Le poteau central reprend la moitié de la charge des treize panneaux.

$$
\begin{aligned}
F_{\mathrm{centre}} &= \frac{13F_a}{2}\\
&= \frac{13\times 1\,057}{2}\ \mathrm{N}\\
&= 6\,870{,}5\ \mathrm{N}.
\end{aligned}
$$

L’arrondi au newton justifie le chargement de **6 871 N incliné à 45°**.

### QB.2

#### Solution

Le poteau est ancré dans le sol. Le modèle assimile cet ancrage à un **encastrement au pied du poteau**. La section de base ne peut ni se déplacer ni tourner, d’où la condition imposée « Fixe ».

### QB.3

#### Solution

La légende de la carte de von Mises du DTS5 est en N/m². Le maximum lu correspond à

$$
\begin{aligned}
\sigma_{\max} &= 8{,}459\times 10^7\ \mathrm{Pa}\\
&= \boxed{84{,}59\ \mathrm{MPa}}.
\end{aligned}
$$

Pour une limite d’élasticité $R_e$ de 204 MPa, le coefficient de sécurité vaut

$$
\begin{aligned}
C_{s,\mathrm{sim}} &= \frac{R_e}{\sigma_{\max}}\\
&= \frac{204}{84{,}59}\\
&\approx \boxed{2{,}41}.
\end{aligned}
$$

**Le coefficient obtenu dépasse le minimum de 2 exigé par le constructeur.** Le critère de résistance est satisfait.

### QB.4

#### Solution

Sur la carte des déplacements du DTS5, la flèche maximale se situe en tête du poteau.

$$\boxed{f_{\max}=4{,}317\ \mathrm{mm}}$$

La marge par rapport à la limite est

$$
\begin{aligned}
\Delta f &= f_{\mathrm{adm}}-f_{\max}\\
&= (5-4{,}317)\ \mathrm{mm}\\
&= 0{,}683\ \mathrm{mm}.
\end{aligned}
$$

**La flèche est inférieure à 5 mm. La rigidité est conforme et aucune modification n’est requise.**

### QB.5

#### Solution

**Pour le chargement simulé, le poteau satisfait les deux conditions du cahier des charges.** Le coefficient de sécurité de 2,41 dépasse 2 et la flèche de 4,317 mm reste inférieure à 5 mm. La structure résiste donc au cas de vent étudié tout en limitant la variation d’orientation des panneaux.

## Partie C — Comment minimiser l’impact environnemental de la structure porteuse et résister aux conditions météorologiques extrêmes ?

### QC.1

#### Solution

Sur le **DRS2**, entourer le groupe d’ellipses bleu-vert désigné par la légende **« Acier non allié »**. Il se trouve en haut à gauche du diagramme, entre les graduations 0,1 et 1 €/kg, au-dessus de 100 MPa de limite élastique.

### QC.2

#### Solution

Les quatre critères se lisent sur les axes des deux diagrammes.

- Sur le **DRS2**, le **prix** en €/kg figure en abscisse et la **limite élastique** en MPa en ordonnée.
- Sur le **DTS3**, l’**empreinte de CO₂ du recyclage** en kg de CO₂ par kg de matériau figure en abscisse et la **tenue en atmosphère marine** en ordonnée.

Le matériau doit combiner un prix et une empreinte carbone limités avec une résistance mécanique et une durabilité suffisantes.

### QC.3

#### Solution

La galvanisation améliore **la résistance à la corrosion en atmosphère marine**. La couche de zinc isole l’acier du milieu extérieur et se corrode préférentiellement. Elle prolonge la durée de service de la structure. Le DTS4 précise aussi que l’acier et le zinc sont séparables au recyclage.

## Bilan

La centrale réunit **11 817 modules sur 101 blocs**. Sa production annuelle couvre l’équivalent des besoins des habitants d’Aléria et le bilan financier est positif sur vingt ans. Le matin, réduire l’inclinaison évite l’ombre portée avant le passage au suivi solaire direct. Le raccordement le plus chargé impose de prévoir environ **638 kW en entrée d’onduleur**.

À 90 km/h, le motoréducteur peut ramener neuf lignes à l’horizontale en **moins de 30 s**. Dans le cas simulé, le poteau respecte à la fois le coefficient de sécurité minimal et la flèche maximale. La galvanisation protège l’acier en atmosphère marine.
