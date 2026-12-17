# CCINP PSI — Physique-chimie 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/681b6332adaceb14426a998e6837a804d725bb7d#diff-33a8ecf846337a3e02e27f7082b0f58c81a12aa2ae0e7253e503765928fb6bda) |

## Présentation du sujet

Épreuve spécifique de la filière PSI, durée 4 h, calculatrices autorisées. Le sujet comporte deux parties indépendantes, regroupées en 38 questions numérotées de 1 à 38 dans l'énoncé :

- **Partie physique — Orage et foudre (85 % du barème), Q1 à Q31** : la partie A (35 % du barème) étudie la formation et la stabilité d'un nuage d'orage (équilibre de l'atmosphère, modèle isotherme puis gradient de température, condensation de la vapeur d'eau, chute des gouttelettes) ; la partie B (50 % du barème) étudie la foudre (condensateur sphérique Terre–électrosphère, champ et énergie par beau temps, claquage nuage–sol, propagation d'ondes sur une ligne électrique frappée par la foudre, échauffement du câble, protection par prise de terre et tension de pas).
- **Partie chimie — Le nickelage (15 % du barème), Q32 à Q38** : électrolyse d'une solution de sulfate de nickel (réactions aux électrodes, tension minimale, surtensions et chute ohmique, loi de Faraday, rendement faradique, courbes intensité–potentiel).

Notions mobilisées : gaz parfait et statique des fluides, détente adiabatique, pression de vapeur saturante, théorème de Gauss, condensateur sphérique, équations de d'Alembert sur une ligne, conduction radiale dans le sol, électrolyse (loi de Faraday, surtensions, courbes I–E).

## Partie physique — Orage et foudre (85 % du barème)

**A — Formation et stabilité du nuage (35 % du barème).** On modélise l'atmosphère comme un gaz parfait de masse molaire $M_{air}$, avec $P_0 = 1{,}0\times10^5$ Pa et $T_0 = 300$ K à la surface de la Terre, $g = 9{,}81$ m·s⁻², $R = 8{,}314$ J·K⁻¹·mol⁻¹.

## A.1 — Équilibre isotherme de l'atmosphère

### Q1
#### Solution
Les deux principaux constituants de l'air sont le diazote $\mathrm{N_2}$ (environ 78 %) et le dioxygène $\mathrm{O_2}$ (environ 21 %), en proportions molaires.

En ne conservant que ces deux gaz, on ramène la somme de leurs fractions molaires à 1.

$$\boxed{M_{air} = \frac{78 \times 28 + 21 \times 32}{78+21}\ \mathrm{g\,mol^{-1}} \approx 28{,}85\ \mathrm{g\,mol^{-1}}}$$

On retient $M_{air} \approx 29\ \mathrm{g\,mol^{-1}}$ pour la suite.

### Q2
#### Solution
On isole une tranche d'air d'altitude $z$, d'épaisseur $\mathrm{d}z$ et de section $S$. À l'équilibre, la résultante des forces de pression et du poids est nulle :

$$P(z)S - P(z+\mathrm{d}z)S - \rho_{air}\,g\,S\,\mathrm{d}z = 0$$

$$\boxed{\frac{\mathrm{d}P}{\mathrm{d}z} = -\rho_{air}\,g}$$

### Q3
#### Solution
L'air est un gaz parfait : $P = \rho R T / M_{air}$, avec $T = T_0$ uniforme. L'équation de Q2 devient :

$$\frac{\mathrm{d}P}{\mathrm{d}z} = -\frac{M_{air}\,g}{R\,T_0}\,P$$

$$\boxed{P(z) = P_0\,\exp\!\left(-\frac{M_{air}\,g\,z}{R\,T_0}\right)}$$

En $z = 0$ : $\mathrm{d}P/\mathrm{d}z|_0 = -P_0 M_{air} g/(R T_0) = -\rho_0 g$, avec $\rho_0 = P_0 M_{air}/(R T_0) \approx 1{,}16$ kg·m⁻³, cohérent avec $\rho_{air} = 1{,}2$ kg·m⁻³ donné.

$$\boxed{\left.\frac{\mathrm{d}P}{\mathrm{d}z}\right|_{z=0} \approx -11{,}4\ \text{Pa/m}}$$

### Q4
#### Solution
L'épaisseur caractéristique du modèle isotherme est l'échelle de hauteur :

$$H = \frac{P_0}{\rho_0\,g} = \frac{R\,T_0}{M_{air}\,g} \approx \frac{8{,}314 \times 300}{0{,}029 \times 9{,}81} \approx 8{,}8\ \text{km}$$

**Ordre de grandeur de l'épaisseur de l'atmosphère : $10^4$ m (environ 9 km pour ce modèle).**

## A.2 — Équilibre de l'atmosphère caractérisée par un gradient de température et formation de la base du nuage

### Q5
#### Solution
**a)** Avec le profil $T(z) = T_0 - \lambda z$ ($\lambda = 0{,}007$ K·m⁻¹), l'équation de Q2 donne

$$\frac{\mathrm{d}P}{P} = -\frac{M_{air}\,g}{R\,(T_0 - \lambda z)}\,\mathrm{d}z$$

$$\boxed{P(z) = P_0\left(1 - \frac{\lambda z}{T_0}\right)^{\frac{M_{air}\,g}{R\,\lambda}}}$$

**b)** Avec $M_{air} = 29\ \mathrm{g\,mol^{-1}}$, l'exposant $M_{air}g/(R\lambda)$ vaut $4{,}89$. On compare $P_{iso}(z) = P_0 e^{-z/H}$ à la pression tabulée, avec $H \approx 8{,}77$ km. L'écart relatif est rapporté à la valeur du tableau.

$$
\begin{array}{r|r|r|r}
z\ (\mathrm{km}) & P_{\mathrm{tab}}\ (\mathrm{Pa}) & P_{\mathrm{iso}}\ (\mathrm{Pa}) & \text{Écart relatif absolu}\\
\hline
0{,}5 & 94\,500 & 94\,457 & 0{,}05\,\%\\
2 & 79\,300 & 79\,603 & 0{,}38\,\%\\
5 & 54\,800 & 56\,535 & 3{,}2\,\%\\
8 & 36\,700 & 40\,153 & 9{,}4\,\%\\
11 & 23\,700 & 28\,517 & 20\,\%\\
14 & 14\,600 & 20\,253 & 39\,\%
\end{array}
$$

**Le modèle isotherme donne la pression à moins de 1 % près jusqu'à 2 km et à environ 3 % près à 5 km.** L'écart atteint près de 10 % à 8 km.

## A.3 — Profil de température au sein d'une colonne d'air humide à toutes les altitudes, formation du nuage

### Q6
#### Solution
Avant condensation, pour $\gamma = C_p/C_v$ constant, les trois équations sont

- l'équilibre mécanique $\mathrm{d}P/\mathrm{d}z = -\rho g$,
- l'équation du gaz parfait $P = \rho R T/M_{air}$,
- la loi de Laplace pour la détente adiabatique réversible $T^\gamma P^{1-\gamma} = T_0^\gamma P_0^{1-\gamma}$.

On a $P(0)=P_0$ et $T(0)=T_0$. La différentiation de la loi de Laplace donne

$$\frac{\mathrm{d}T}{\mathrm{d}z} = \frac{\gamma-1}{\gamma}\frac{T}{P}\frac{\mathrm{d}P}{\mathrm{d}z} = -\frac{\gamma-1}{\gamma}\frac{M_{air}g}{R}.$$

On retrouve donc le profil annoncé.

$$\boxed{T(z) = T_0\left(1 - \frac{z}{z_2}\right)}$$

$$\boxed{z_2 = \frac{\gamma R T_0}{(\gamma-1) M_{air} g}}$$

Application numérique ($\gamma = 1{,}4$, $M_{air} = 29$ g/mol) :

$$z_2 \approx \frac{1{,}4 \times 8{,}314 \times 300}{0{,}4 \times 0{,}029 \times 9{,}81} \approx 3{,}1\times10^4\ \text{m} \approx 31\ \text{km}$$

### Q7
#### Solution
**a)** Le profil de la colonne montante de Q6 donne, à $z = 500$ m,

$$T(500\ \mathrm{m}) = 300\left(1-\frac{500}{30\,685}\right)\mathrm{K} \approx 295{,}1\ \mathrm{K}.$$

La température vaut donc environ $21{,}96\,^\circ\mathrm{C}$. Les valeurs à 20 et 25 °C encadrent cette température. Il s'agit donc d'une interpolation linéaire dans le tableau.

$$\boxed{P_{sat} \approx \left(2\,340 + \frac{21{,}96-20}{5}(3\,170-2\,340)\right)\mathrm{Pa} \approx 2{,}67\times10^3\ \mathrm{Pa}}$$

**b)** La loi de Laplace de Q6 donne dans la colonne

$$P(500\ \mathrm{m}) = P_0\left(\frac{T(500\ \mathrm{m})}{T_0}\right)^{\gamma/(\gamma-1)} \approx 9{,}44\times10^4\ \mathrm{Pa}.$$

Si toute l'eau restait à l'état de vapeur, sa pression partielle vaudrait

$$p_v = 0{,}04\,P(500\ \mathrm{m}) \approx 3{,}78\ \mathrm{kPa} > P_{sat}.$$

**À l'équilibre, la liquéfaction devrait donc déjà avoir commencé en dessous de 500 m.** En fait, à 300 K (26,85 °C), l'interpolation entre 25 et 30 °C donne $P_{sat} \approx 3{,}57$ kPa. La fraction molaire imposée conduit à $0{,}04 P_0 = 4{,}00$ kPa. La vapeur serait ainsi sursaturée dès le sol si elle ne se condensait pas.

**c)** Ce phénomène de métastabilité est la **sursaturation** : en l'absence de germes de condensation (aérosols, ions), la vapeur peut rester au-dessus de $P_{sat}$ sans se condenser (nucléation difficile). La liquéfaction est alors retardée pendant l’ascension. Pour un liquide très pur refroidi au-dessous de sa température de solidification sans cristalliser, le phénomène analogue s'appelle la **surfusion**.

## A.4 — Stabilité du nuage

### Q8
#### Solution
**a)** Bilan des forces sur la gouttelette (rayon $r = 0{,}01$ mm, masse $m = \frac{4}{3}\pi r^3 \rho_{eau}$, tombant à la vitesse $v$) :

- poids : $m g = \frac{4}{3}\pi r^3 \rho_{eau}\,g$, vertical descendant ;
- poussée d'Archimède : $\frac{4}{3}\pi r^3 \rho_{air}\,g$, verticale ascendante ;
- frottement fluide de Stokes : $-6\pi\eta_{air} r\,v$ (opposé au mouvement).

**b)** Le rapport poussée d'Archimède / poids vaut $\rho_{air}/\rho_{eau} \approx 1{,}2/1000 \approx 1{,}2\times10^{-3} \ll 1$ : **la poussée d'Archimède est négligeable devant le poids.**

**c)** Sur l'axe $O'z'$ orienté vers le bas, on écrit $\vec v = v\,\vec e_{z'}$. La deuxième loi de Newton donne

$$\frac{4}{3}\pi r^3 \rho_{eau}\,\frac{\mathrm{d}v}{\mathrm{d}t} = \frac{4}{3}\pi r^3 \rho_{eau}\,g - 6\pi\eta_{air} r\,v$$

### Q9
#### Solution
Avec $\tau = m/(6\pi\eta_{air}r)>0$, l'équation de Q8c s'écrit $\mathrm{d}v/\mathrm{d}t + v/\tau = g$. Comme $v(0)=0$,

$$\vec v(t) = g\tau\left(1-e^{-t/\tau}\right)\vec e_{z'}.$$

L'exponentielle tend vers zéro. La vitesse tend donc vers

$$\boxed{\vec v_{lim} = \frac{2\,\rho_{eau}\,g\,r^2}{9\,\eta_{air}}\,\vec e_{z'}}$$

Application numérique ($r = 10^{-5}$ m, $\eta_{air} = 1{,}8\times10^{-5}$ Pa·s) :

$$v_{lim} = \frac{2 \times 1000 \times 9{,}81 \times 10^{-10}}{9 \times 1{,}8\times10^{-5}} \approx 1{,}2\times10^{-2}\ \text{m/s} \approx 1{,}2\ \text{cm/s}$$

Validité de la loi de Stokes : $Re = \rho_{air} v_{lim} r/\eta_{air} \approx 1{,}2 \times 1{,}2\times10^{-2} \times 10^{-5}/(1{,}8\times10^{-5}) \approx 8\times10^{-3} \ll 1$.

### Q10
#### Solution
D'après Q9, l'écart relatif à la vitesse limite vaut $e^{-t/\tau}$ avec

$$\tau = \frac{m}{6\pi\eta_{air} r} = \frac{2\,\rho_{eau}\,r^2}{9\,\eta_{air}}$$

$$\tau \approx \frac{2 \times 1000 \times 10^{-10}}{9 \times 1{,}8\times10^{-5}} \approx 1{,}2\times10^{-3}\ \text{s}$$

Après $5\tau \approx 6$ ms, l'écart relatif est inférieur à 1 %. **Quelques millisecondes suffisent** pour atteindre pratiquement la vitesse limite.

### Q11
#### Solution
Pendant les cinq premières constantes de temps, la gouttelette parcourt au plus $5\tau v_{lim} \approx 7{,}5\times10^{-5}$ m. Cette distance est négligeable devant $h = 2000$ m. On peut donc assimiler la chute à un mouvement uniforme à la vitesse limite.

$$t_{chute} \approx \frac{h}{v_{lim}} = \frac{2000}{1{,}2\times10^{-2}} \approx 1{,}7\times10^5\ \text{s}$$

**Soit environ 46 h (ordre de grandeur $10^5$ s, près de deux jours).**

### Q12
#### Solution
En descendant sous la base du nuage, les gouttelettes rencontrent un air plus chaud et sous-saturé. **L'évaporation** réduit leur rayon et donc leur vitesse limite, proportionnelle à $r^2$ d'après Q9. Elles peuvent disparaître avant d'atteindre le sol. La condensation de vapeur dans le nuage renouvelle les gouttelettes et permet à la base de rester à peu près stationnaire.

## B — La foudre (50 % du barème)

La Terre (rayon $R_T = 6370$ km, conductrice, chargée négativement) et l'électrosphère (coquille conductrice à environ 80 km d'altitude) forment un condensateur sphérique d'air ($\varepsilon \approx \varepsilon_0$). Par beau temps, le champ au sol vaut 100–120 V/m vers le sol et un faible courant de fuite décharge le condensateur. Sous un cumulonimbus (base vers 2 km, sommet vers 15 km, pôle inférieur négatif), le champ nuage–sol peut atteindre 20 kV/m et provoque le claquage.

## B.1 — Étude d'un condensateur sphérique

### Q13
#### Solution
Soient $O$ le centre commun des armatures et $M$ un point entre elles. Tout plan contenant la droite $(OM)$ est un plan de symétrie des charges. Le champ électrique en $M$ appartient à chacun de ces plans, donc à leur intersection, la droite $(OM)$.

Les rotations de centre $O$ laissent la distribution de charges inchangée. La composante radiale est donc la même en tout point d'une sphère centrée en $O$.

$$\boxed{\vec E(M)=E(r)\,\vec e_r}$$

### Q14
#### Solution
**a)** Pour $R_1 < r < R_2$, la sphère de centre $O$ et de rayon $r$ n'enferme que la charge $Q$. D'après Q13, le champ est radial et sa composante radiale est uniforme sur cette sphère. Le théorème de Gauss donne

$$E(r)\,4\pi r^2 = \frac{Q}{\varepsilon_0}$$

$$\boxed{\vec E(r) = \frac{Q}{4\pi\varepsilon_0 r^2}\,\vec e_r}$$

**b)** Avec $E(r) = -\mathrm{d}V/\mathrm{d}r$, on obtient

$$\boxed{V_1 - V_2 = \int_{R_1}^{R_2} E(r)\,\mathrm{d}r = \frac{Q}{4\pi\varepsilon_0}\left(\frac{1}{R_1} - \frac{1}{R_2}\right)}$$

**c)** Par définition $C = Q/(V_1 - V_2)$ :

$$\boxed{C = \frac{4\pi\varepsilon_0 R_1 R_2}{R_2 - R_1}}$$

### Q15
#### Solution
Dans un diélectrique homogène légèrement conducteur, la loi d'Ohm locale donne $\vec j_v=\sigma\vec E$ avec $\sigma>0$. D'après Q14a, les **lignes de courant sont radiales**, dirigées de l'armature intérieure vers l'armature extérieure pour $Q>0$, avec $j_v(r)\propto 1/r^2$.

Coupe par un plan passant par le centre, pour $Q>0$

```text
             .-----------.          −Q (R₂)
          .-'      ↑      '-.
        .'    ↖    │    ↗    '.
       /        .-----.        \
      |        /       \        |
      |  ←────|   +Q    |────→  |
      |        \       /        |
       \        '-----'        /
        '.    ↙    │    ↘    .'
          '-.      ↓      .-'
             '-----------'
```

## B.2 — Analyse du préambule

### Q16
#### Solution
L'épaisseur $h = R_2 - R_1 \approx 80$ km est très petite devant $R_1$ : le condensateur est quasi plan, de surface $S = 4\pi R_1^2$ :

$$C \approx \frac{\varepsilon_0 S}{h} = \frac{4\pi\varepsilon_0 R_1^2}{h}$$

$$C \approx \frac{4\pi \times 8{,}85\times10^{-12} \times (6{,}37\times10^6)^2}{8\times10^4} \approx 5{,}6\times10^{-2}\ \text{F}$$

**Soit $C \approx 0{,}06$ F.**

### Q17
#### Solution
On note $E_s=|E(R_1^+)|$ la norme du champ juste au-dessus du sol. On prend $E_s \approx 110$ V/m par beau temps. D'après Q14a,

$$|Q| = 4\pi\varepsilon_0 R_1^2 E_s \approx 5{,}0\times10^5\ \text{C}$$

La tension entre armatures vaut $U = |V_1 - V_2| = |Q|/(4\pi\varepsilon_0)(1/R_1 - 1/R_2) = E_s R_1 h/R_2 \approx E_s\,h$ :

$$U \approx 110 \times 8\times10^4 \approx 9\times10^6\ \text{V} \quad (\text{ordre } 10^7\ \text{V})$$

L'énergie stockée vaut $W = \frac{1}{2} C U^2$ :

$$W \approx \frac{1}{2} \times 5{,}6\times10^{-2} \times (9\times10^6)^2 \approx 2\times10^{12}\ \text{J}$$

**Ordre de grandeur de l'énergie stockée en permanence : $10^{12}$ J.**

### Q18
#### Solution
Par beau temps, le champ à la surface est dirigé **vers le sol** (Terre négative, électrosphère positive). Sous l'orage, le pôle inférieur négatif du nuage induit des charges positives au sol (figure 3). Le champ au sol est alors dirigé **vers le haut**, en sens opposé au champ de beau temps. Il peut atteindre environ 20 kV/m.

### Q19
#### Solution
**a)** C'est **l'éclair intranuageux** qui correspond au claquage entre les deux pôles du nuage. La foudre correspond à une décharge entre le nuage et le sol.

**b)** Non : il existe aussi des **coups de foudre ascendants**, amorcés au sol (structures élevées, objets pointus). La majorité des coups nuage–sol sont descendants, mais la foudre n'est pas toujours descendante.

### Q20
#### Solution
Juste avant la foudre, le champ entre le nuage et le sol est supposé uniforme et atteint $E_{crit} \approx 20$ kV/m sur une distance $d \approx 2$ km (altitude de la base) :

$$U \approx E_{crit}\,d = 2\times10^4 \times 2\times10^3 = 4\times10^7\ \text{V}$$

**Ordre de grandeur : quelques dizaines de MV ($10^7$–$10^8$ V).**

### Q21
#### Solution
Énergie véhiculée par le coup de foudre ($I = 50\,000$ A, $\Delta t \approx 10$ ms) :

$$W = U\,I\,\Delta t \approx 4\times10^7 \times 5\times10^4 \times 10^{-2} = 2\times10^{10}\ \text{J}$$

**L'énergie est de l'ordre de $10^{10}$ J. Sa récupération est peu judicieuse.** Un coup de foudre est bref et imprévisible. Il faudrait pouvoir absorber une puissance de l'ordre de $UI \approx 2\times10^{12}$ W pendant quelques millisecondes pour stocker cette énergie.

## B.3 — Coup de foudre sur une ligne électrique

**Aspect dynamique**

### Q22
#### Solution
**a)** On désigne par $L$ l'inductance linéique et par $C$ la capacité linéique (respectivement $l$ et $c$ sur la figure 7).

Sur la tranche $[x,x+\mathrm{d}x]$, la bobine est traversée par $I(x,t)$ et la tension aux bornes du condensateur est $V(x+\mathrm{d}x,t)$. Les lois des mailles et des nœuds donnent

$$\begin{aligned}
V(x,t)-V(x+\mathrm{d}x,t)&=L\,\mathrm{d}x\,\frac{\partial I}{\partial t}(x,t),\\
I(x,t)-I(x+\mathrm{d}x,t)&=C\,\mathrm{d}x\,\frac{\partial V}{\partial t}(x+\mathrm{d}x,t).
\end{aligned}$$

En divisant par $\mathrm{d}x$ et en passant à la limite, on obtient

$$\boxed{\begin{aligned}
\frac{\partial V}{\partial x} &= -L\,\frac{\partial I}{\partial t},\\
\frac{\partial I}{\partial x} &= -C\,\frac{\partial V}{\partial t}.
\end{aligned}}$$

**b)** En dérivant la première par $x$ et la seconde par $t$ (et inversement) et en combinant :

$$\boxed{\frac{\partial^2 V}{\partial x^2} = L C\,\frac{\partial^2 V}{\partial t^2}}$$

$$\boxed{\frac{\partial^2 I}{\partial x^2} = L C\,\frac{\partial^2 I}{\partial t^2}}$$

Ce sont des **équations de d'Alembert** : $V$ et $I$ se propagent sans déformation à la célérité $v = 1/\sqrt{LC}$.

### Q23
#### Solution
**a)** $L = 1{,}5$ mH/km $= 1{,}5\times10^{-6}$ H/m et $C = 10$ nF/km $= 10^{-11}$ F/m :

$$v = \frac{1}{\sqrt{LC}} = \frac{1}{\sqrt{1{,}5\times10^{-6} \times 10^{-11}}} \approx 2{,}6\times10^8\ \text{m/s}$$

(soit environ $0{,}86\,c_0$).

**b)** D'après la figure 6, deux ondes partent du point d'impact, une dans chaque sens le long de la ligne. Au bout de $\Delta t = 1$ ms, chacune atteint, de son côté, la distance

$$\boxed{d=v\,\Delta t=\frac{\Delta t}{\sqrt{LC}}}$$

**c)** Pour $\Delta t = 1$ ms :

$$d = 2{,}6\times10^8 \times 10^{-3} = 2{,}6\times10^5\ \text{m} \approx 260\ \text{km}$$

**Un coup de foudre se fait ressentir jusqu'à environ 260 km le long de la ligne 1 ms après son impact.**

**Aspect thermique**

### Q24
#### Solution
On isole un **tronçon de la ligne en almélec**, cylindrique, homogène, de longueur $\ell$ et de section $S=\pi R^2$. Le courant $I_{\mathrm{ligne}}=I/2$ est supposé constant et uniformément réparti dans la section.

Pendant les 10 ms de la décharge, on néglige les échanges thermiques avec l'extérieur. Toute l'énergie dissipée par effet Joule dans ce tronçon élève sa température. On suppose les propriétés du métal constantes.

### Q25
#### Solution
Grandeurs nécessaires, avec leurs unités :

- Le courant dans le tronçon vaut $I_{\mathrm{ligne}}=25\,000$ A pendant $\Delta t=10^{-2}$ s.
- Le rayon vaut $R=3{,}0\times10^{-2}$ m. La longueur $\ell$ s'exprime en m et la section $S$ en m².
- Pour l'almélec, il faut la résistivité électrique $\rho_{\mathrm{el}}$ en $\Omega\cdot\mathrm{m}$, la masse volumique $\mu$ en kg·m⁻³ et la capacité thermique massique $c_m$ en J·kg⁻¹·K⁻¹.
- L'élévation de température cherchée $\Delta T_{foudre}$ s'exprime en K.

### Q26
#### Solution
La masse du tronçon vaut $m=\mu S\ell$ et sa résistance électrique $R_{\mathrm{el}}=\rho_{\mathrm{el}}\ell/S$. Le bilan d'énergie s'écrit

$$\mu S\ell\,c_m\,\Delta T_{foudre}=\frac{\rho_{\mathrm{el}}\ell}{S}\,I_{\mathrm{ligne}}^2\,\Delta t.$$

La longueur se simplifie. Avec $S=\pi R^2$, on obtient

$$\boxed{\Delta T_{foudre}=\frac{\rho_{\mathrm{el}}\,(I/2)^2\,\Delta t}{\mu\,c_m\,\pi^2 R^4}}$$

L'énoncé ne fournit pas les propriétés de l'almélec nécessaires à une évaluation numérique.

## B.4 — Protection contre la foudre et prise de terre

### Q27
#### Solution
**a)** $j(r)$ est une densité de courant : elle s'exprime en **A·m⁻²**.

**b)** Le courant $I$ traverse l'hémisphère de rayon $r$, de surface $2\pi r^2$ :

$$I = 2\pi r^2\,j(r)$$

$$\boxed{j(r) = \frac{I}{2\pi r^2}}$$

### Q28
#### Solution
**a)** Loi d'Ohm locale $\vec{j} = \gamma_{sol}\vec{E}$ :

$$\boxed{E(r) = \frac{j(r)}{\gamma_{sol}} = \frac{I}{2\pi\gamma_{sol} r^2}}$$

**b)** Avec $\vec{E} = -\mathrm{d}V/\mathrm{d}r\,\vec{u_r}$ et $V(\infty) = 0$ :

$$\boxed{V(r) = \int_r^\infty E(u)\,\mathrm{d}u = \frac{I}{2\pi\gamma_{sol} r}}$$

### Q29
#### Solution
**a)** On note $D$ la distance de $O$ au pied le plus proche. Le potentiel décroît avec $r$. Pour un écartement $a$ donné, la tension de pas est donc maximale lorsque le second pied est à la distance $D+a$, dans la direction radiale.

$$U_{pas} = V(D)-V(D+a) = \frac{I}{2\pi\gamma_{sol}}\frac{a}{D(D+a)}$$

Le courant dans le corps vaut $I_h=U_{pas}/R_h$. La condition de l'énoncé s'écrit

$$\frac{I\,a}{2\pi\gamma_{sol} R_h D(D+a)} \leq I_{max}.$$

L'égalité définit la distance minimale.

**b)** Si $D \gg a$ : $U_{pas} \approx \left|\frac{\mathrm{d}V}{\mathrm{d}r}\right| a = \frac{I\,a}{2\pi\gamma_{sol} D^2}$, donc à la limite $I_h = I_{max}$ :

$$\boxed{D \approx \sqrt{\frac{I\,a}{2\pi\gamma_{sol} R_h I_{max}}}}$$

**c)** Application numérique ($I = 5{,}0\times10^4$ A, $a = 1{,}0$ m, $R_h = 2{,}5$ kΩ, $I_{max} = 25$ mA, $\gamma_{sol} = 1{,}0\times10^{-2}$ S·m⁻¹) :

$$D \approx \sqrt{\frac{5\times10^4 \times 1}{2\pi \times 10^{-2} \times 2{,}5\times10^3 \times 2{,}5\times10^{-2}}} \approx \sqrt{1{,}27\times10^4} \approx 1{,}1\times10^2\ \text{m}$$

**d)** On vérifie bien que $D\gg a$ pour le pas humain. À distance et résistance comparables, **les grands animaux (vaches, chevaux)** sont plus exposés. L'écartement entre pattes avant et arrière est plus grand. Pour une même orientation radiale, la tension de pas est alors plus élevée et la distance seuil croît comme $\sqrt a$.

### Q30
#### Solution
**a)** Une coquille hémisphérique élémentaire, de rayon $r$ et d'épaisseur $\mathrm{d}r$, parcourue radialement, a pour section $2\pi r^2$ et pour résistance :

$$\boxed{\mathrm{d}R = \frac{\mathrm{d}r}{2\pi\gamma r^2}}$$

**b)** Par intégration de $R_{int}$ à $R_{ext}$ :

$$\boxed{R_c = \frac{1}{2\pi\gamma}\left(\frac{1}{R_{int}} - \frac{1}{R_{ext}}\right)}$$

### Q31
#### Solution
**a)** La prise de terre est la coquille métallique ($R_a \to R_b$, conductivité $\gamma_{m\acute{e}t}$) en série avec le sol ($R_b \to \infty$, conductivité $\gamma_{sol}$) :

$$\boxed{R_{glob} = \frac{1}{2\pi\gamma_{m\acute{e}t}}\left(\frac{1}{R_a} - \frac{1}{R_b}\right) + \frac{1}{2\pi\gamma_{sol} R_b}}$$

**b)** Pour $R_a = 0{,}010$ m et $R_b = 0{,}35$ m, on utilise la valeur $\gamma_{m\acute{e}t} = 6{,}0\ \mathrm{S\,m^{-1}}$ donnée dans la question.

$$\begin{aligned}
R_{m\acute{e}t} &= \frac{1}{2\pi \times 6}\left(\frac{1}{0{,}01} - \frac{1}{0{,}35}\right) \approx 2{,}6\ \Omega,\\
R_{sol} &= \frac{1}{2\pi \times 10^{-2} \times 0{,}35} \approx 45{,}5\ \Omega.
\end{aligned}$$

$$\boxed{R_{glob} \approx 48\ \Omega}$$

**c)** Comme $48\ \Omega > 25\ \Omega$, **la prise ne respecte pas le seuil fixé par l'énoncé**. Dans ce modèle, augmenter $R_b$ diminue la résistance globale, car $\gamma_{sol}<\gamma_{m\acute{e}t}$. Par exemple, avec $R_b=0{,}80$ m et $R_a$ inchangé, Q31a donne $R_{glob}\approx 22{,}5\ \Omega$.

Deux prises identiques au modèle initial, montées en parallèle, donneraient environ $24\ \Omega$ si elles étaient suffisamment éloignées pour que leur influence mutuelle soit négligeable.

## Partie chimie — Le nickelage (15 % du barème)

On revêt une pièce métallique d'une couche de nickel par électrolyse d'une solution de sulfate de nickel ($\mathrm{Ni^{2+}, SO_4^{2-}}$), de concentration $c = 1$ mol/L et de pH = 5. La cathode est la pièce (fer) et l'anode une électrode de platine inattaquable ; on utilise un générateur de f.é.m. $e$.

**Données**. $E^\circ(\mathrm{H^+/H_2}) = 0{,}000$ V/ESH ; $E^\circ(\mathrm{O_2/H_2O}) = 1{,}23$ V/ESH ; $E^\circ(\mathrm{Ni^{2+}/Ni}) = -0{,}23$ V/ESH.

$\frac{RT}{F}\ln x \approx 0{,}06\log x$, $M_{Ni} = 58{,}7$ g/mol et $F = 96\,500$ C/mol.

### Q32
#### Solution
Réactions redox susceptibles de se produire :

- **à la cathode (réduction)** : $\mathrm{Ni^{2+} + 2e^- \to Ni(s)}$ (dépôt de nickel, $E^\circ = -0{,}23$ V/ESH) ; réaction parasite : $\mathrm{2H^+ + 2e^- \to H_2(g)}$ (pH = 5) ;
- **à l'anode de platine (oxydation)** : $\mathrm{2H_2O \to O_2(g) + 4H^+ + 4e^-}$ (dégagement de dioxygène, $E^\circ(\mathrm{O_2/H_2O}) = 1{,}23$ V/ESH).

Bilan de l'électrolyse : $\mathrm{2Ni^{2+} + 2H_2O \to 2Ni + O_2 + 4H^+}$.

### Q33
#### Solution
La flèche de la f.é.m. $e$ du générateur $G$ pointe de la borne $-$ vers la borne $+$.

```text
                     ← e
          ┌───── (+) [ G ] (−) ─────┐
          │                         │
   I ↓    │ ↑ e⁻              e⁻ ↓  │    ↑ I
          │                         │
       anode Pt                cathode Fe
      │   │            I →          │   │
      │   │    solution de NiSO₄    │   │
      └─────────────────────────────────┘
```

La borne **+** du générateur est reliée à l'**anode** (platine) et la borne **−** à la **cathode** (pièce à nickeler). Le courant conventionnel $I$ circule de la borne + vers l'anode, traverse la solution de l'anode vers la cathode, et revient à la borne −. Les **électrons** circulent en sens inverse dans les fils, de la borne − vers la cathode (où ils sont captés par $\mathrm{Ni^{2+}}$) et de l'anode vers la borne +. Dans la solution, les cations ($\mathrm{Ni^{2+}}$, $\mathrm{H^+}$) migrent vers la cathode et les anions ($\mathrm{SO_4^{2-}}$) vers l'anode.

### Q34
#### Solution
On assimile les activités des espèces dissoutes à leurs concentrations rapportées à $1\ \mathrm{mol\,L^{-1}}$. On prend l'activité de l'eau égale à 1 et les pressions partielles des gaz égales à la pression standard. Les potentiels sont rapportés à l'électrode standard à hydrogène.

À l'anode, l'oxydation de l'eau libère quatre protons pour quatre électrons. À pH 5, la relation de Nernst appliquée au couple $\mathrm{O_2/H_2O}$ donne

$$E_{a,\mathrm{eq}} = E^\circ(\mathrm{O_2/H_2O})-0{,}06\,\mathrm{pH} = 0{,}93\ \mathrm{V}.$$

À la cathode, l'activité de $\mathrm{Ni^{2+}}$ vaut 1, donc

$$E_{c,\mathrm{eq}} = E^\circ(\mathrm{Ni^{2+}/Ni}) + \frac{0{,}06}{2}\log a(\mathrm{Ni^{2+}}) = -0{,}23\ \mathrm{V}.$$

Le seuil thermodynamique du dépôt est la différence entre ces deux potentiels d'équilibre.

$$\boxed{U_{min} = E_{a,\mathrm{eq}}-E_{c,\mathrm{eq}} = 1{,}16\ \mathrm{V}}$$

### Q35
#### Solution
**a)** $U_r = 0{,}15$ V est la **chute ohmique dans l'électrolyte** : $U_r = r\,I$, où $r$ est la résistance de la solution entre les électrodes ; ici $r = U_r/I = 0{,}15/1{,}8 \approx 8{,}3\times10^{-2}\ \Omega$.

**b)** À $1{,}8$ A, on ajoute les surtensions aux potentiels d'équilibre de Q34. La chute ohmique s'ajoute à la différence des potentiels des électrodes.

$$\begin{aligned}
U &= (E_{a,\mathrm{eq}}+\eta_a)-(E_{c,\mathrm{eq}}+\eta_c)+U_r\\
  &= (0{,}93+0{,}60)-(-0{,}23-0{,}10)+0{,}15.
\end{aligned}$$

$$\boxed{U=2{,}01\ \mathrm{V}}$$

### Q36
#### Solution
Loi de Faraday à la cathode (rendement faradique 100 %, $n = 2$ électrons par atome de Ni déposé) :

$$m = \frac{M_{Ni}}{2F}\,I\,t$$

$$m = \frac{58{,}7}{2 \times 96\,500} \times 1{,}8 \times 3600 \approx 1{,}97\ \text{g}$$

**On peut déposer environ 2,0 g de nickel en une heure avec un courant de 1,8 A.**

### Q37
#### Solution
La masse réelle déposée, 1,75 g, est inférieure aux 1,97 g prévus. Le **rendement faradique** vaut donc

$$\eta_F = \frac{m_{\text{mesurée}}}{m_{\text{théorique}}} \approx \frac{1{,}75}{1{,}97} \approx 89\ \%.$$

À pH 5, la relation de Nernst donne $E_{\mathrm{eq}}(\mathrm{H^+/H_2}) = -0{,}06\,\mathrm{pH} = -0{,}30$ V. Le potentiel d'équilibre du nickel, $-0{,}23$ V, est plus élevé. Le dépôt peut donc commencer avant le dégagement de dihydrogène.

En fonctionnement, la cathode atteint $E_c=E_{c,\mathrm{eq}}+\eta_c=-0{,}33$ V d'après Q35. La réduction $\mathrm{2H^+ + 2e^- \to H_2(g)}$ est alors également possible. **Une partie du courant produit du dihydrogène** au lieu de déposer du nickel.

### Q38
#### Solution
**a)** Sur la figure 10, le courant est négatif sur les branches cathodiques et positif sur la branche anodique. En allant de A vers D, on rencontre d'abord la réduction dont le potentiel d'équilibre est le plus élevé dans ce bain (Q37).

- **AB** correspond au dépôt de nickel par $\mathrm{Ni^{2+}+2e^-\to Ni(s)}$.
- **CD** correspond au courant supplémentaire dû au dégagement de dihydrogène par $\mathrm{2H^++2e^-\to H_2(g)}$. Le dépôt de nickel se poursuit au courant limite du palier BC.
- **FG** correspond à l'oxydation de l'eau par $\mathrm{2H_2O\to O_2(g)+4H^++4e^-}$.

**b)** Il faut **diminuer légèrement la tension du générateur** pour ramener le point de fonctionnement de CD vers le palier BC. La valeur absolue du courant parasite diminue tandis que le courant de dépôt reste pratiquement constant. Le rendement faradique en nickel augmente.

## Bilan

- **Atmosphère (Q1–Q7)** : gaz parfait + statique des fluides → loi barométrique. Modèle isotherme $P = P_0 e^{-z/H}$ ($H \approx 8{,}8$ km), précis à 1 % jusqu'à 2 km, puis profil $T = T_0 - \lambda z$ avec $P = P_0(1-\lambda z/T_0)^{M_{air}g/(R\lambda)}$ ; colonne montante en détente adiabatique ($z_2 = \gamma R T_0/((\gamma-1)M_{air}g) \approx 31$ km) ; condensation quand la pression partielle de vapeur atteint $P_{sat}$ (interpolation du tableau de vapeur saturante), dès le sol à l'équilibre pour les 4 % de vapeur imposés.
- **Chute des gouttelettes (Q8–Q12)** : PFD avec traînée de Stokes (validée par $Re \ll 1$), vitesse limite $v_{lim} = 2\rho_{eau} g r^2/(9\eta_{air}) \approx 1{,}2$ cm/s, constante de temps $\tau = 2\rho_{eau} r^2/(9\eta_{air}) \approx 1$ ms ; chute depuis 2 km : environ 46 h sans évaporation. Sous la base du nuage, l'air sous-saturé favorise l'évaporation.
- **Électrostatique du beau temps (Q13–Q18)** : condensateur sphérique ($E = Q/(4\pi\varepsilon_0 r^2)$, $C = 4\pi\varepsilon_0 R_1R_2/(R_2-R_1) \approx \varepsilon_0 S/h \approx 0{,}06$ F), charge terrestre d'environ $-5\times10^5$ C, tension ~10⁷ V, énergie ~10¹² J ; champ de beau temps 100–120 V/m vers le sol, **inversé** sous l'orage (~20 kV/m).
- **La décharge et la ligne électrique (Q19–Q23)**. Le claquage entre nuage et sol sous $U \sim 4\times10^7$ V met en jeu une énergie de l'ordre de $10^{10}$ J par coup. Sur la ligne, les équations de d'Alembert donnent $v = 1/\sqrt{LC} \approx 2{,}6\times10^8$ m/s. L'onde atteint environ 260 km de chaque côté de l'impact en 1 ms.
- **Échauffement de la ligne (Q24–Q26)**. Pour un câble en almélec parcouru par $I/2$, le bilan d'énergie donne $\Delta T_{foudre}=\rho_{\mathrm{el}}\,(I/2)^2\,\Delta t/(\mu\,c_m\,\pi^2 R^4)$.
- **Prise de terre et tension de pas (Q27–Q31)**. Le courant radial impose $j = I/(2\pi r^2)$ et $V = I/(2\pi\gamma_{sol} r)$. Pour un pas radial court devant $D$, on a $U_{pas} \approx I a/(2\pi\gamma_{sol} D^2)$. Le modèle donne un seuil d'environ 110 m pour 50 kA. Les grands animaux sont les plus exposés.

  La résistance $R_{glob} = R_{m\acute{e}t} + R_{sol} \approx 48\ \Omega$ dépasse les 25 Ω fixés par le sujet. On peut augmenter le rayon extérieur ou associer des prises suffisamment éloignées en parallèle.
- **Électrolyse (Q32–Q38)**. Pour le nickelage à pH 5, le couple $\mathrm{Ni^{2+}/Ni}$ intervient à la cathode et le couple $\mathrm{O_2/H_2O}$ à l'anode. La tension minimale vaut 1,16 V. Avec les surtensions et la chute ohmique, elle atteint 2,01 V à 1,8 A.

  La loi de Faraday donne $m=M_{Ni}It/(2F)\approx 1{,}97$ g en une heure à 100 % de rendement. Le dépôt réel de 1,75 g correspond à un rendement de 89 %. Une légère baisse de tension réduit le dégagement parasite de dihydrogène (CD) tout en maintenant le courant de dépôt du palier BC.
