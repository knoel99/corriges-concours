# Bac général Terminale — Sciences de l'ingénieur (spécialité) — 26-SCIPCJ1ME1 2026 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/de370d71eb98a3c6626a50a988aebc7bb2fe38b3#diff-47687e6c9dd383a7c0e131e3ff806da9a33235981ce1c75f1b0c9febbea0f0fe) |

## Présentation du sujet

L’épreuve de 3 h 30 comporte deux parties obligatoires, à traiter sur des copies séparées. La partie de sciences de l’ingénieur, prévue pour 2 h 30, étudie le vol, l’autonomie et la direction d’un catamaran électrique à foils. Les documents réponses DR1 à DR3 sont à rendre. La partie de sciences physiques, prévue pour 1 h, étudie un mouvement sur un plan incliné et le bilan thermique d’un avion en croisière.

## Partie 1 — Sciences de l’ingénieur

**Catamaran électrique à foils**

## Sous-partie 1 — Capacité de vol du catamaran et stabilité

### Q1.1

#### Solution

La figure 3 annonce un déjaugeage à $8\ \mathrm{nd}$. On multiplie cette valeur par $1{,}852$ pour l’exprimer en kilomètres par heure, puis on la divise par $3{,}6$ pour l’exprimer en mètres par seconde.

$$
\boxed{V_\mathrm{annonce}\simeq4{,}12\ \mathrm{m\,s^{-1}}}
$$

La masse du bateau est de 100 kg et celle du pilote de 90 kg, soit une **masse totale de 190 kg**.

### Q1.2

#### Solution

Sur le DR1, l’axe $\vec x$ pointe vers l’avant, à gauche, et $\vec z$ vers le haut. On trace les actions suivantes sur l’ensemble formé par le bateau et son pilote.

$$
\begin{array}{c|l|c}
\text{Point} & \text{Action sur l’ensemble} & \text{Sens sur le DR1} \\ \hline
G & \text{Poids } \vec P & \downarrow\ (-\vec z) \\
A & \text{Portance des deux foils avant } 2\vec F_{z,\mathrm{avant}} & \uparrow\ (+\vec z) \\
A & \text{Traînée des deux foils avant } 2\vec F_{x,\mathrm{avant}} & \rightarrow\ (-\vec x) \\
B & \text{Portance du foil arrière } \vec F_{z,\text{arrière}} & \uparrow\ (+\vec z) \\
B & \text{Traînée du foil arrière } \vec F_{x,\text{arrière}} & \rightarrow\ (-\vec x) \\
C & \text{Poussée de l’eau sur l’hélice } \vec F_{\mathrm{eau}\to\mathrm{bateau}}\ (1\,200\ \mathrm N) & \leftarrow\ (+\vec x)
\end{array}
$$

Dans le modèle de vol coque hors de l’eau, les portances équilibrent le poids à vitesse constante. La projection du théorème de la résultante dynamique sur $\vec z$ donne

$$
2F_{z,\mathrm{avant}}+F_{z,\text{arrière}}-(m_B+m_P)g=0
$$

Chaque foil fournit une portance de norme $\frac12\gamma S C_z V^2$. On obtient

$$
\gamma C_z\left(S_\mathrm{avant}+\frac12 S_\text{arrière}\right)V_\text{déj}^{\,2}=(m_B+m_P)g
$$

$$
\boxed{V_\text{déj}=\sqrt{\frac{(m_B+m_P)g}{\gamma C_z\left(S_\mathrm{avant}+\frac12 S_\text{arrière}\right)}}}
$$

Avec $\gamma\simeq1{,}0\times10^3\ \mathrm{kg\,m^{-3}}$ pour l’eau et les données géométriques des foils, on trouve

$$
V_\text{déj}\simeq4{,}08\ \mathrm{m\,s^{-1}}
$$

$$
V_\text{déj}\simeq7{,}93\ \mathrm{nd}
$$

**Le résultat est cohérent avec le déjaugeage annoncé à 8 nœuds.**

### Q1.3

#### Solution

**On choisit le correcteur 3.** Sur la figure 7, sa courbe en tirets rejoint la cote cible de $-0{,}30\ \mathrm m$ avec un transitoire peu oscillant. Le foil reste immergé. Le correcteur 1 fait franchir la surface au foil puis tend vers cette surface. Le correcteur 2 présente plusieurs oscillations et se stabilise vers $-0{,}35\ \mathrm m$, à une immersion supérieure à celle visée.

### Q1.4

#### Solution

Le signe d’immersion du DR1 suit la cote verticale. Lorsque les deux portances diminuent, le bateau descend, conformément au signe « − » déjà inscrit. Quand elles augmentent, le bateau monte et la variation de cote est positive. Une augmentation à l’avant combinée à une diminution à l’arrière fait monter le nez du bateau, placé à gauche. Cette rotation est horaire, donc négative selon le DR1. La combinaison inverse donne une rotation antihoraire, donc positive.

$$
\begin{array}{c|c|c|c}
\Delta\text{ portance arrière} & \Delta\text{ portance avant} & \Delta\text{ cote} & \text{Basculement}\\ \hline
- & - & - & \blacksquare \\
- & + & \blacksquare & \boldsymbol{-} \\
+ & - & \blacksquare & \boldsymbol{+} \\
+ & + & \boldsymbol{+} & \blacksquare
\end{array}
$$

### Q1.5

#### Solution

**Le modèle valide le déjaugeage vers 8 nœuds et la stabilisation à 300 mm d’immersion avec le correcteur 3.** En agissant dans le même sens sur les portances avant et arrière, on règle la hauteur de vol. Une action différentielle permet de redresser l’assiette en produisant une rotation dans le sens voulu.

## Sous-partie 2 — Autonomie du bateau

### Q1.6

#### Solution

D’après la figure 3, l’autonomie attendue à 10 nœuds est de **2 h**. La batterie de tension nominale 48 V stocke **5,7 kWh**.

### Q1.7

#### Solution

À 8 nœuds, le bateau déjauge. Les foils soutiennent le bateau et la coque sort de l’eau. La traînée diminue, ce qui explique la chute de puissance nécessaire à la propulsion. La lecture de la figure 8 à 10 nœuds donne une puissance d’environ **2,0 kW**.

### Q1.8

#### Solution

On dispose de 80 % de l’énergie nominale $E_\mathrm{bat}$.

$$
E_\mathrm{utile}=0{,}80\,E_\mathrm{bat}
$$

$$
E_\mathrm{utile}=4{,}56\ \mathrm{kWh}
$$

À la puissance $P_{10}$ relevée à 10 nœuds, en négligeant l’énergie de déjaugeage, on obtient

$$
t_\mathrm{aut}=\frac{E_\mathrm{utile}}{P_{10}}
$$

$$
\boxed{t_\mathrm{aut}\simeq2{,}28\ \mathrm h}
$$

Cela représente environ 2 h 17 min. **L’exigence de 2 h à 10 nœuds est satisfaite dans les conditions du calcul.**

### Q1.9

#### Solution

Le courant absorbé par l’entrée du CAN est nul dans le modèle de la figure 11. Les deux résistances, $R_1$ de $22\ \mathrm{k\Omega}$ et $R_2$ de $2\ \mathrm{k\Omega}$, sont donc traversées par le même courant. La tension de sortie du diviseur est prise aux bornes de $R_2$.

$$
U_\mathrm{CAN}=\frac{R_2}{R_1+R_2}\,U_\mathrm{BAT}
$$

$$
U_\mathrm{CAN}=\frac{1}{12}\,U_\mathrm{BAT}
$$

$$
U_\mathrm{CAN}\simeq0{,}083\,U_\mathrm{BAT}
$$

Le maximum de tension de la batterie est de 56 V à pleine charge sur la figure 10. À l’entrée du CAN, cela donne

$$
U_{\mathrm{CAN,max}}\simeq4{,}67\ \mathrm V
$$

**La tension d’entrée reste inférieure à la référence de 5 V.**

### Q1.10

#### Solution

Sur 10 bits, le CAN fournit 1 024 codes. Un découpage en 1 024 intervalles égaux donne un quantum de $5/2^{10}\ \mathrm V\simeq4{,}88\ \mathrm{mV}$. Pour le tableau du DR2, on adopte l’étalonnage qui associe 0 V au code 0 et 5 V au code 1023. Le pas entre deux codes vaut alors

$$
q=\frac{5\ \mathrm V}{2^{10}-1}
$$

$$
\boxed{q\simeq4{,}89\times10^{-3}\ \mathrm V}
$$

Avec les $4{,}66\ \mathrm V$ inscrits sur le DR2 à pleine charge, le quotient $U_\mathrm{CAN}/q$ vaut $953{,}436$, soit 953 après arrondi. En gardant la tension exacte de $56/12\ \mathrm V$ jusqu’au calcul du code, on obtiendrait $954{,}8$, soit 955. On conserve la ligne fournie.

La figure 10 donne environ 50 V à 50 % et 49 V à 30 %. On utilise le rapport $1/12$ du pont diviseur, puis on arrondit $U_\mathrm{CAN}/q$ à l’entier le plus proche, avec la demi-unité arrondie à l’entier supérieur. Les codes issus de la lecture graphique sont des estimations.

$$
\begin{array}{c|c|c|c}
\text{Charge} & U_\mathrm{BAT} & U_\mathrm{CAN} & N_\mathrm{CAN} \\ \hline
100\ \%\ \text{(ligne fournie)} & 56\ \mathrm V & 4{,}66\ \mathrm V & 953 \\
50\ \% & \simeq 50\ \mathrm V & \simeq 4{,}17\ \mathrm V & \simeq 853 \\
30\ \% & \simeq 49\ \mathrm V & \simeq 4{,}08\ \mathrm V & \simeq 835
\end{array}
$$

### Q1.11

#### Solution

Quand la batterie se décharge, sa tension diminue et le code du CAN baisse. On teste d’abord le seuil le plus bas, puis le seuil de 50 %.

```python
def testBatterie():
    Ncan = can.read()
    if Ncan <= N30:
        afficherMessage("Charge inférieure à 30 %")
    elif Ncan <= N50:
        afficherMessage("Charge inférieure ou égale à 50 %")
    else:
        afficherMessage("Batterie suffisamment chargée")
```

**À chaque mesure, le programme distingue les deux niveaux d’alerte et l’état de charge suffisant.** Les tests incluent le code de chaque seuil. Le message « Charge inférieure à 30 % », imposé par le DR2, s’affiche donc aussi lorsque `Ncan == N30`.

## Sous-partie 3 — Contrôle de la direction

### Q1.12

#### Solution

Entre $-45^\circ$ et $+45^\circ$, le volant parcourt $90^\circ$. Le rapport multiplicateur de 10 porte la rotation du codeur à $900^\circ$, soit 2,5 tours. À 100 impulsions par tour, le nombre d’impulsions vaut

$$
N_\mathrm{imp}=100\,\frac{10\times90^\circ}{360^\circ}
$$

$$
\boxed{N_\mathrm{imp}=250}
$$

En prenant 0 à la première butée, le compteur doit représenter les valeurs 0 à 250. Un compteur non signé sur 7 bits s’arrête à 127 et un compteur sur 8 bits va jusqu’à 255. **Le compteur 8 bits convient.**

### Q1.13

#### Solution

La figure 12 fixe une précision de **1°**. Le pas angulaire au volant est l’angle total parcouru divisé par le nombre d’impulsions.

$$
\delta\alpha=\frac{90^\circ}{250}
$$

$$
\boxed{\delta\alpha=0{,}36^\circ}
$$

Le pas obtenu est inférieur à 1°. **La résolution de la chaîne de mesure satisfait le critère.**

### Q1.14

#### Solution

Sur les chronogrammes de la figure 15, au front montant de $A$, **$B$ vaut 0 en sens antihoraire** et **$B$ vaut 1 en sens horaire**. La fonction appelée à chaque front montant de $A$ s’écrit

```python
def comptage_decomptage(N: int) -> int:
    B = pinB.value()
    if B == 0:
        N += 1
    else:
        N -= 1
    return N
```

### Q1.15

#### Solution

Sur chaque intervalle du DR3, quatre périodes correspondent à la fréquence haute et deux à la fréquence basse. On lit la donnée dans l’ordre de transmission suivant.

$$
\begin{array}{l|cccccccc}
\text{Rang transmis} & 1 & 2 & 3 & 4 & 5 & 6 & 7 & 8 \\ \hline
\text{Poids du bit} & 2^0 & 2^1 & 2^2 & 2^3 & 2^4 & 2^5 & 2^6 & 2^7 \\
\text{Nombre de périodes} & 4 & 2 & 4 & 4 & 2 & 4 & 2 & 4 \\
\text{Niveau logique} & 1 & 0 & 1 & 1 & 0 & 1 & 0 & 1
\end{array}
$$

En écrivant le bit de poids fort à gauche, la donnée est **$1010\,1101_2$**, soit **$\mathrm{AD}_{16}$**. Elle contient cinq bits à 1. **Le bit de parité est 1**, ce qui donne six bits à 1 au total.

### Q1.16

#### Solution

Pour un mot de 9 bits et un débit de $8\,000\ \mathrm{bit\,s^{-1}}$, la durée d’émission d’un mot vaut

$$
t_\mathrm{mot}=\frac{9\ \mathrm{bits}}{8\,000\ \mathrm{bit\,s^{-1}}}
$$

$$
t_\mathrm{mot}=1{,}125\ \mathrm{ms}
$$

Du début du premier mot à la fin du quatrième, la salve contient trois pauses de $10\ \mathrm{ms}$. Elle dure donc $34{,}5\ \mathrm{ms}$. La transmission étant continue, la quatrième pause sépare le dernier mot du premier de la salve suivante.

$$
T_\mathrm{cycle}=4t_\mathrm{mot}+4t_\mathrm{pause}
$$

$$
\boxed{T_\mathrm{cycle}=44{,}5\ \mathrm{ms}}
$$

$$
f=\frac1{T_\mathrm{cycle}}
$$

$$
\boxed{f\simeq22{,}5\ \mathrm{s^{-1}}}
$$

### Q1.17

#### Solution

La figure 12 exige l’envoi des informations **au moins 20 fois par seconde**. À raison d’un envoi de chaque information par cycle, la cadence de 22,5 envois par seconde et par information satisfait cette exigence, avec le débit spécifié de $8\ \mathrm{kbit\,s^{-1}}$.

## Partie 2 — Sciences physiques

## Exercice A — Mouvement sur un plan incliné

### Q1

#### Solution

$$
\begin{array}{l}
\quad\nearrow\,y\\[-2pt]
O\\[-2pt]
\quad\diagdown\\[-2pt]
\qquad\diagdown\quad\nearrow\,\vec R\\[-2pt]
\qquad\quad M\\
\qquad\quad\;\downarrow\;\diagdown\\
\qquad\quad\,\vec P\quad\diagdown\\[-1pt]
\qquad\qquad\quad {\scriptstyle\theta}\ \searrow\,x\\
\hline
\end{array}
$$

Le plan fait un angle $\theta=30^\circ$ avec l’horizontale. Au point $M$, on trace le **poids $\vec P$**, vertical et orienté vers le bas. La **réaction normale $\vec R$** est perpendiculaire à la pente et dirigée du plan vers le mobile, dans le sens positif de l’axe $Oy$.

### Q2

#### Solution

Dans le référentiel terrestre supposé galiléen, le poids et la réaction normale sont les forces extérieures exercées sur le mobile. La deuxième loi de Newton donne

$$
\boxed{\vec P+\vec R=m\vec a_M}
$$

### Q3

#### Solution

Le modèle donne une composante transverse de l’accélération nulle et une composante $a_x$ positive. En appliquant la deuxième loi de Newton, on obtient

$$
\vec P+\vec R=m a_x\,\vec i
$$

**La résultante est dirigée selon $Ox$, vers le bas de la pente.**

### Q4

#### Solution

On utilise la loi horaire fournie par la modélisation.

$$
x(t)=\frac12 a_x t^2
$$

Avec $a_x$ valant $4{,}92\ \mathrm{m\,s^{-2}}$, on obtient

$$
x(0{,}3\ \mathrm s)=\frac12\times4{,}92\times(0{,}3)^2\ \mathrm m
$$

$$
\boxed{x(0{,}3\ \mathrm s)\simeq0{,}22\ \mathrm m}
$$

### Q5

#### Solution

À l’abscisse $0{,}3\ \mathrm s$ sur la figure 3a, le point de mesure se situe entre 0,18 m et 0,19 m, vers **0,185 m**. La position mesurée est inférieure d’environ 0,04 m à la position calculée en Q4.

### Q6

#### Solution

La vitesse croît presque linéairement. L’accélération est la pente de la droite qui représente la tendance des points.

$$
a_\mathrm{exp}\simeq\frac{\Delta v}{\Delta t}
$$

Avec environ $0{,}50\ \mathrm{m\,s^{-1}}$ à $0{,}10\ \mathrm s$ et $1{,}90\ \mathrm{m\,s^{-1}}$ à $0{,}40\ \mathrm s$, on obtient

$$
a_\mathrm{exp}\simeq\frac{1{,}90-0{,}50}{0{,}40-0{,}10}\ \mathrm{m\,s^{-2}}
$$

$$
\boxed{a_\mathrm{exp}\simeq4{,}7\ \mathrm{m\,s^{-2}}}
$$

### Q7

#### Solution

La lecture expérimentale donne une accélération **légèrement inférieure à la valeur modélisée de $4{,}92\ \mathrm{m\,s^{-2}}$**. Des frottements, négligés dans le modèle, peuvent expliquer cet écart. Orientés vers le haut de la pente, ils réduisent la force résultante selon $Ox$ et donc l’accélération.

## Exercice B — Bilan thermique d’un avion en altitude de croisière

### Q1

#### Solution

Le transfert thermique par conduction s’effectue **de l’intérieur vers l’extérieur**. La température de la paroi intérieure est de $20\,^\circ\mathrm C$ et celle de la paroi extérieure de $-53\,^\circ\mathrm C$. La chaleur passe de la face chaude à la face froide.

### Q2

#### Solution

Pour un flux positif de l’intérieur vers l’extérieur, la relation entre le flux de conduction et la différence de température est

$$
\Phi_\mathrm{cond}=\frac{T_\mathrm{int}-T_\mathrm{ext}}{R_\mathrm{th}}
$$

En remplaçant $R_\mathrm{th}$ par $\frac{e}{2\pi\lambda rL}$, on obtient bien

$$
\boxed{\Phi_\mathrm{cond}=(T_\mathrm{int}-T_\mathrm{ext})\frac{2\pi\lambda rL}{e}}
$$

### Q3

#### Solution

L’écart de température vaut 73 K. Avec les dimensions et la conductivité fournies,

$$
\Phi_\mathrm{cond}=\frac{73\times2\pi\times0{,}030\times2{,}8\times60}{0{,}30}\ \mathrm W
$$

$$
\boxed{\Phi_\mathrm{cond}\simeq7{,}7\ \mathrm{kW}}
$$

### Q4

#### Solution

La masse de l’air est $\rho_\mathrm{air}V$. Sa capacité thermique vaut

$$
C_\mathrm{air}=\rho_\mathrm{air}V c_\mathrm{air}
$$

$$
C_\mathrm{air}=1{,}3\times1{,}4\times10^3\times1{,}0\times10^3\ \mathrm{J\,K^{-1}}
$$

$$
\boxed{C_\mathrm{air}\simeq1{,}8\times10^6\ \mathrm{J\,K^{-1}}}
$$

La valeur calculée avant arrondi est d’environ 4 % inférieure à la capacité globale donnée, $C$ de $1{,}9\times10^6\ \mathrm{J\,K^{-1}}$.

### Q5

#### Solution

On compte positivement les puissances reçues par l’air. Les passagers apportent $P_\mathrm{pass}$, le dispositif fournit algébriquement $P_\mathrm{CVC}$ et la conduction retire $\Phi_\mathrm{cond}$. Sans travail mécanique dans ce modèle, le premier principe appliqué sur une durée $\Delta t$ s’écrit

$$
\Delta U_\mathrm{air}=(P_\mathrm{pass}+P_\mathrm{CVC}-\Phi_\mathrm{cond})\,\Delta t
$$

En régime permanent, l’énergie interne de l’air reste constante. Il vient

$$
\boxed{P_\mathrm{CVC}=\Phi_\mathrm{cond}-P_\mathrm{pass}}
$$

### Q6

#### Solution

$$
P_\mathrm{CVC}\simeq(7{,}7-14)\ \mathrm{kW}
$$

$$
\boxed{P_\mathrm{CVC}\simeq-6{,}3\ \mathrm{kW}}
$$

**Le dispositif doit climatiser l’habitacle en retirant environ 6,3 kW à l’air.**

### Q7

#### Solution

Après la panne, les passagers continuent de chauffer l’air et la conduction reste supposée constante. D’après la Q4, l’air représente environ 96 % de la capacité thermique de l’habitacle. On néglige donc en première approximation l’énergie stockée par les autres éléments. Pour l’air seul, le bilan sur une heure s’écrit

$$
C_\mathrm{air}(T_\text{déf}-T_\mathrm{int})=(P_\mathrm{pass}-\Phi_\mathrm{cond})\,\Delta t
$$

$$
T_\text{déf}=T_\mathrm{int}+\frac{(P_\mathrm{pass}-\Phi_\mathrm{cond})\,\Delta t}{C_\mathrm{air}}
$$

La puissance nette reçue est d’environ $6{,}3\times10^3\ \mathrm W$ pendant $3\,600\ \mathrm s$. En conservant le flux non arrondi de la Q3 et la valeur $C_\mathrm{air}=1{,}82\times10^6\ \mathrm{J\,K^{-1}}$ de la Q4, on trouve une élévation de température d’environ $12{,}45\ \mathrm K$. On obtient

$$
\boxed{T_\text{déf}\simeq32\,^\circ\mathrm C}
$$

**L’habitacle se réchauffe sensiblement.** Les apports des passagers dépassent les pertes par conduction dans le modèle proposé.

Avec la capacité globale $C$ de l’habitacle supposé à température uniforme, le même bilan donne $31{,}9\,^\circ\mathrm C$, soit le même résultat au degré près.

## Bilan

Le catamaran déjauge vers 8 nœuds et le correcteur 3 stabilise le foil à l’immersion visée. À 10 nœuds, l’autonomie estimée dépasse 2 h. L’acquisition distingue deux seuils de charge et la transmission respecte la fréquence minimale requise. Sur le plan incliné, la mesure donne environ $4{,}7\ \mathrm{m\,s^{-2}}$. Dans l’avion, les passagers apportent plus de chaleur que le fuselage n’en perd par conduction, ce qui impose un refroidissement en régime permanent.
