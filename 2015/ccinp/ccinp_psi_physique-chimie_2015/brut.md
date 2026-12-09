# CCINP PSI — Physique-chimie 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de la filière PSI, durée 4 h, calculatrices autorisées. Le sujet comporte deux parties indépendantes, regroupées en 38 questions numérotées de 1 à 38 dans l'énoncé :

- **Partie physique — Orage et foudre (85 % du barème), Q1 à Q31** : la partie A (35 % du barème) étudie la formation et la stabilité d'un nuage d'orage (équilibre de l'atmosphère, modèle isotherme puis gradient de température, condensation de la vapeur d'eau, chute des gouttelettes) ; la partie B (50 % du barème) étudie la foudre (condensateur sphérique Terre–ionosphère, champ et énergie par beau temps, claquage nuage–sol, propagation d'ondes le long du canal modélisé comme une ligne électrique, échauffement du canal, protection par prise de terre et tension de pas).
- **Partie chimie — Le nickelage (15 % du barème), Q32 à Q38** : électrolyse d'une solution de sulfate de nickel (réactions aux électrodes, tension minimale, surtensions et chute ohmique, loi de Faraday, rendement faradique, courbes intensité–potentiel).

Notions mobilisées : gaz parfait et statique des fluides, détente adiabatique, pression de vapeur saturante, théorème de Gauss, condensateur sphérique, équations de d'Alembert sur une ligne, conduction radiale dans le sol, électrolyse (loi de Faraday, surtensions, courbes I–E).

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures 1 à 10 sont des images sans texte. Pour les questions qui s'y appuient (Q13, Q15, Q33, Q38a), la méthode est donnée et la réponse déductible du texte est indiquée, la limite étant signalée dans la revue.

## Partie physique — Orage et foudre (85 % du barème)

**A — Formation et stabilité du nuage (35 % du barème).** On modélise l'atmosphère comme un gaz parfait de masse molaire $M_{air}$, avec $P_0 = 1{,}0\times10^5$ Pa et $T_0 = 300$ K à la surface de la Terre, $g = 9{,}81$ m·s⁻², $R = 8{,}314$ J·K⁻¹·mol⁻¹.

### Q1
#### Solution
Les deux principaux constituants de l'air sont le diazote $\mathrm{N_2}$ (environ 78 %) et le dioxygène $\mathrm{O_2}$ (environ 21 %), en proportions molaires.

$$\boxed{M_{air} = 0{,}78 \times 28 + 0{,}21 \times 32 \approx 28{,}6\ \text{g/mol} \approx 29\ \text{g/mol}}$$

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

$$\boxed{\left.\frac{\mathrm{d}P}{\mathrm{d}z}\right|_{z=0} \approx -11{,}4\ \text{Pa/m} \approx -12\ \text{Pa/m}}$$

### Q4
#### Solution
L'épaisseur caractéristique du modèle isotherme est l'échelle de hauteur :

$$H = \frac{P_0}{\rho_{air}\,g} = \frac{R\,T_0}{M_{air}\,g} \approx \frac{8{,}314 \times 300}{0{,}029 \times 9{,}81} \approx 8{,}8\ \text{km}$$

**Ordre de grandeur de l'épaisseur de l'atmosphère : $10^4$ m (environ 9 km pour ce modèle).**

### Q5
#### Solution
**a)** Avec le profil $T(z) = T_0 - \lambda z$ ($\lambda = 0{,}0007$ K·m⁻¹) et l'équation de Q2 :

$$\frac{\mathrm{d}P}{P} = -\frac{M_{air}\,g}{R\,(T_0 - \lambda z)}\,\mathrm{d}z$$

$$\boxed{P(z) = P_0\left(1 - \frac{\lambda z}{T_0}\right)^{\frac{M_{air}\,g}{R\,\lambda}}}$$

**b)** Le tableau de l'énoncé (94 500 Pa à 0,5 km ; 79 300 Pa à 2 km ; 54 800 Pa à 5 km ; 36 700 Pa à 8 km ; 23 700 Pa à 11 km ; 14 600 Pa à 14 km) correspond à ce profil, d'exposant $M_{air} g/(R\lambda) \approx 48{,}9$. En comparant au modèle isotherme $P_{iso}(z) = P_0 e^{-z/H}$ avec $H \approx 8{,}8$ km : à 0,5 km, 94 530 Pa contre 94 500 Pa ; à 2 km, 79 850 Pa contre 79 300 Pa (écart 0,7 %) ; à 5 km, 5,66×10⁴ Pa contre 5,48×10⁴ Pa (3 %) ; à 14 km, 2,04×10⁴ Pa contre 1,46×10⁴ Pa (environ 40 %).

**Le modèle isotherme est pertinent jusqu'à environ 2 km d'altitude (P ≈ 79 kPa) ; au-delà, il faut tenir compte du gradient de température.**

### Q6
#### Solution
Le système d'équations est :

- équilibre mécanique : $\mathrm{d}P/\mathrm{d}z = -\rho g$ ;
- gaz parfait : $P = \rho R T/M_{air}$ ;
- détente adiabatique réversible de la colonne montante : $T^{\gamma} P^{(1-\gamma)/\gamma} = \text{constante}$ (avec $\gamma = C_p/C_v$).

La résolution aboutit à :

$$\boxed{T(z) = T_0\left(1 - \frac{z}{z_2}\right)}$$

$$\boxed{z_2 = \frac{\gamma R T_0}{(\gamma-1) M_{air} g}}$$

Application numérique ($\gamma = 1{,}4$, $M_{air} = 29$ g/mol) :

$$z_2 \approx \frac{1{,}4 \times 8{,}314 \times 300}{0{,}4 \times 0{,}029 \times 9{,}81} \approx 3{,}1\times10^4\ \text{m} \approx 31\ \text{km}$$

### Q7
#### Solution
**a)** À $z = 500$ m : $T = 300 - 0{,}0007 \times 500 = 299{,}65$ K, soit environ 26,7 °C. Par interpolation linéaire du tableau de pression de vapeur saturante entre 25 °C (3 170 Pa) et 30 °C (4 240 Pa) :

$$\boxed{P_{sat}(500\ \text{m}) \approx 3\,170 + \frac{1{,}65}{5} \times 1\,070 \approx 3{,}5\times10^3\ \text{Pa}}$$

**b)** D'après Q5a, $P(500\ \text{m}) = 10^5 \times (1 - 0{,}0007\times500/300)^{48{,}9} \approx 9{,}45\times10^4$ Pa. La vapeur d'eau, bien mélangée à la fraction molaire de 4 %, a pour pression partielle à 500 m :

$$p_v(500\ \text{m}) = 0{,}04 \times 9{,}45\times10^4 \approx 3{,}8\times10^3\ \text{Pa}$$

Aux incertitudes d'interpolation du tableau près, $p_v(500\ \text{m}) \approx P_{sat}(500\ \text{m})$ : **la vapeur atteint sa pression de vapeur saturante vers $z \approx 500$ m, d'où la condensation** (apparition des gouttelettes et base du nuage).

**c)** Ce phénomène de métastabilité est la **sursaturation** : en l'absence de germes de condensation (aérosols, ions), la vapeur peut rester au-dessus de $P_{sat}$ sans se condenser (nucléation difficile). Pour un liquide très pur refroidi au-dessous de sa température de solidification sans cristalliser, le phénomène analogue s'appelle la **surfusion**.

### Q8
#### Solution
**a)** Bilan des forces sur la gouttelette (rayon $r = 0{,}01$ mm, masse $m = \frac{4}{3}\pi r^3 \rho_{eau}$, tombant à la vitesse $v$) :

- poids : $m g = \frac{4}{3}\pi r^3 \rho_{eau}\,g$, vertical descendant ;
- poussée d'Archimède : $\frac{4}{3}\pi r^3 \rho_{air}\,g$, verticale ascendante ;
- frottement fluide de Stokes : $-6\pi\eta_{air} r\,v$ (opposé au mouvement).

**b)** Le rapport poussée d'Archimède / poids vaut $\rho_{air}/\rho_{eau} \approx 1{,}2/1000 \approx 1{,}2\times10^{-3} \ll 1$ : **la poussée d'Archimède est négligeable devant le poids.**

**c)** Principe fondamental de la dynamique sur l'axe vertical descendant :

$$\frac{4}{3}\pi r^3 \rho_{eau}\,\frac{\mathrm{d}v}{\mathrm{d}t} = \frac{4}{3}\pi r^3 \rho_{eau}\,g - 6\pi\eta_{air} r\,v$$

### Q9
#### Solution
En régime permanent ($\mathrm{d}v/\mathrm{d}t = 0$) :

$$\boxed{v_{lim} = \frac{2\,\rho_{eau}\,g\,r^2}{9\,\eta_{air}}}$$

Application numérique ($r = 10^{-5}$ m, $\eta_{air} = 1{,}8\times10^{-5}$ Pa·s) :

$$v_{lim} = \frac{2 \times 1000 \times 9{,}81 \times 10^{-10}}{9 \times 1{,}8\times10^{-5}} \approx 1{,}2\times10^{-2}\ \text{m/s} \approx 1{,}2\ \text{cm/s}$$

Validité de la loi de Stokes : $Re = \rho_{air} v_{lim} r/\eta_{air} \approx 1{,}2 \times 1{,}2\times10^{-2} \times 10^{-5}/(1{,}8\times10^{-5}) \approx 8\times10^{-3} \ll 1$.

### Q10
#### Solution
La solution de l'équation de Q8c, avec $v(0) = 0$, est $v(t) = v_{lim}(1 - e^{-t/\tau})$ avec :

$$\tau = \frac{m}{6\pi\eta_{air} r} = \frac{2\,\rho_{eau}\,r^2}{9\,\eta_{air}}$$

$$\tau \approx \frac{2 \times 1000 \times 10^{-10}}{9 \times 1{,}8\times10^{-5}} \approx 1{,}2\times10^{-3}\ \text{s}$$

**Durée pour atteindre la vitesse limite : quelques $\tau$, soit un ordre de grandeur de $10^{-3}$ s (quelques millisecondes).**

### Q11
#### Solution
Comme $\tau \approx 1$ ms est négligeable devant la durée de chute, la gouttelette tombe pratiquement à $v_{lim}$ pendant toute la chute depuis $h = 2000$ m :

$$t_{chute} = \frac{h}{v_{lim}} = \frac{2000}{1{,}2\times10^{-2}} \approx 1{,}7\times10^5\ \text{s}$$

**Soit environ 46 h (ordre de grandeur $10^5$ s, près de deux jours).**

### Q12
#### Solution
C'est **l'évaporation des gouttelettes dans l'air sous-saturé situé sous la base du nuage** (vaporisation endothermique : absorption de la chaleur latente de vaporisation) : les gouttelettes s'évaporent avant d'atteindre le sol, ce qui maintient la base du nuage nette même en l'absence de courants ascendants suffisants. La métastabilité (sursaturation, Q7c) y contribue également.

### Q13
#### Solution
Par invariance par rotation autour de $O$ et symétrie sphérique, le champ ne dépend que de $r$ et est radial : $\vec{E} = E(r)\,\vec{u_r}$. Le théorème de Gauss appliqué à la sphère de rayon $r$ ($R_1 \leq r \leq R_2$), qui n'entoure que la charge intérieure $Q$, donne :

$$E(r)\,4\pi r^2 = \frac{Q}{\varepsilon_0}$$

$$\boxed{\vec{E}(r) = \frac{Q}{4\pi\varepsilon_0 r^2}\,\vec{u_r}}$$

### Q14
#### Solution
**a)** Avec $E = -\mathrm{d}V/\mathrm{d}r$ et la convention $V(R_1) = 0$ :

$$\boxed{V(r) = \frac{Q}{4\pi\varepsilon_0}\left(\frac{1}{r} - \frac{1}{R_1}\right)}$$

**b)**

$$\boxed{V_1 - V_2 = V(R_1) - V(R_2) = \frac{Q}{4\pi\varepsilon_0}\left(\frac{1}{R_1} - \frac{1}{R_2}\right)}$$

**c)** Par définition $C = Q/(V_1 - V_2)$ :

$$\boxed{C = \frac{4\pi\varepsilon_0 R_1 R_2}{R_2 - R_1}}$$

**B — La foudre (50 % du barème).** La Terre (rayon $R_T = 6370$ km, conducteur, charge négative) et l'ionosphère (coquille conductrice à environ 80 km d'altitude) forment un condensateur sphérique rempli d'air ($\varepsilon \approx \varepsilon_0$). Par beau temps, le champ à la surface de la Terre vaut environ 100 à 120 V/m et est dirigé vers le sol ; l'air, légèrement conducteur (radioactivité cosmique), se décharge lentement. Un cumulonimbus a sa base vers 2 km et son sommet vers 15 km d'altitude ; sa partie inférieure, chargée négativement, fait régner entre elle et le sol un champ pouvant atteindre 20 kV/m, qui provoque la décharge (foudre).

### Q15
#### Solution
Le diélectrique imparfait laisse circuler un courant de fuite : les **lignes de courant sont radiales**, dirigées de la sphère interne vers la coquille externe si $Q > 0$ (et en sens inverse si $Q < 0$), avec une densité $j(r) \propto 1/r^2$. (Schéma décrit en texte ; la figure 5 est une image non OCRisée.)

### Q16
#### Solution
L'épaisseur $h = R_2 - R_1 \approx 80$ km est très petite devant $R_1$ : le condensateur est quasi plan, de surface $S = 4\pi R_1^2$ :

$$C \approx \frac{\varepsilon_0 S}{h} = \frac{4\pi\varepsilon_0 R_1^2}{h}$$

$$C \approx \frac{4\pi \times 8{,}85\times10^{-12} \times (6{,}37\times10^6)^2}{8\times10^4} \approx 5{,}6\times10^{-2}\ \text{F}$$

**Soit $C \approx 0{,}06$ F.**

### Q17
#### Solution
Le champ au sol par beau temps donne la charge de la Terre : $E(R_1) = |Q|/(4\pi\varepsilon_0 R_1^2) \approx 110$ V/m, d'où

$$|Q| = 4\pi\varepsilon_0 R_1^2 E(R_1) \approx 5{,}0\times10^5\ \text{C}$$

La tension entre armatures vaut $U = |V_1 - V_2| = |Q|/(4\pi\varepsilon_0)(1/R_1 - 1/R_2) = E(R_1) R_1 h/R_2 \approx E(R_1)\,h$ :

$$U \approx 110 \times 8\times10^4 \approx 9\times10^6\ \text{V} \quad (\text{ordre } 10^7\ \text{V})$$

L'énergie stockée vaut $W = \frac{1}{2} C U^2$ :

$$W \approx \frac{1}{2} \times 5{,}6\times10^{-2} \times (9\times10^6)^2 \approx 2\times10^{12}\ \text{J}$$

**Ordre de grandeur de l'énergie stockée en permanence : $10^{12}$ J.**

### Q18
#### Solution
Par beau temps, le champ à la surface est dirigé **vers le sol** (Terre négative, ionosphère positive). Sous un nuage d'orage dont la base est chargée négativement, le champ entre la base et le sol est dirigé **vers le haut** : **en sens opposé** au champ de beau temps ; il peut atteindre environ 20 kV/m au sol.

### Q19
#### Solution
**a)** Non : la foudre nuage–sol correspond au **claquage diélectrique de l'air entre la base du nuage et le sol** (gap externe), pas à un claquage interne au nuage.

**b)** Non : il existe aussi des **coups de foudre ascendants**, amorcés au sol (structures élevées, objets pointus). La majorité des coups nuage–sol sont descendants, mais la foudre n'est pas toujours descendante.

### Q20
#### Solution
Juste avant la foudre, le champ dans le gap nuage–sol atteint $E_{crit} \approx 20$ kV/m sur une distance $d \approx 2$ km (altitude de la base) :

$$U \approx E_{crit}\,d = 2\times10^4 \times 2\times10^3 = 4\times10^7\ \text{V}$$

**Ordre de grandeur : quelques dizaines de MV ($10^7$–$10^8$ V).**

### Q21
#### Solution
Énergie véhiculée par le coup de foudre ($I = 50\,000$ A, $\Delta t \approx 10$ ms) :

$$W = U\,I\,\Delta t \approx 4\times10^7 \times 5\times10^4 \times 10^{-2} = 2\times10^{10}\ \text{J}$$

**Ordre $10^{10}$ J. Récupérer cette énergie n'est pas judicieux** : la puissance $U I \approx 2\times10^{12}$ W est délivrée en quelques millisecondes, l'événement est rare et imprévisible, et une telle puissance n'est pas stockable en pratique.

### Q22
#### Solution
**a)** Sur la tranche $[x, x+\mathrm{d}x]$ de la ligne (inductance linéique $L$, capacité linéique $C$) :

- loi des mailles : $V(x,t) - V(x+\mathrm{d}x,t) = L\,\mathrm{d}x\,\dfrac{\partial I}{\partial t}$, d'où $\dfrac{\partial V}{\partial x} = -L\,\dfrac{\partial I}{\partial t}$ ;
- loi des nœuds : $I(x,t) - I(x+\mathrm{d}x,t) = C\,\mathrm{d}x\,\dfrac{\partial V}{\partial t}$, d'où $\dfrac{\partial I}{\partial x} = -C\,\dfrac{\partial V}{\partial t}$.

**b)** En dérivant la première par $x$ et la seconde par $t$ (et inversement) et en combinant :

$$\boxed{\frac{\partial^2 V}{\partial x^2} = L C\,\frac{\partial^2 V}{\partial t^2}}$$

$$\boxed{\frac{\partial^2 I}{\partial x^2} = L C\,\frac{\partial^2 I}{\partial t^2}}$$

Ce sont des **équations de d'Alembert** : $V$ et $I$ se propagent sans déformation à la célérité $v = 1/\sqrt{LC}$.

### Q23
#### Solution
**a)** $L = 1{,}5$ mH/km $= 1{,}5\times10^{-6}$ H/m et $C = 10$ nF/km $= 10^{-11}$ F/m :

$$v = \frac{1}{\sqrt{LC}} = \frac{1}{\sqrt{1{,}5\times10^{-6} \times 10^{-11}}} \approx 2{,}6\times10^8\ \text{m/s}$$

(soit environ $0{,}86\,c_0$).

**b)** Au sol, la ligne est en court-circuit ($V = 0$) : l'onde incidente s'y réfléchit totalement (coefficient $-1$ en tension, $+1$ en courant) et l'onde réfléchie repart vers le nuage à la même célérité $v$. Pendant $\Delta t$ après l'impact, la perturbation parcourt $d = v\,\Delta t$.

**c)** Pour $\Delta t = 1$ ms :

$$d = 2{,}6\times10^8 \times 10^{-3} = 2{,}6\times10^5\ \text{m} \approx 260\ \text{km}$$

**Un coup de foudre se fait ressentir jusqu'à environ 260 km le long de la ligne 1 ms après son impact.**

### Q24
#### Solution
**Modèle proposé** : le canal de foudre est un **cylindre d'air ionisé de rayon $R = 3$ cm** et de longueur $\ell \approx 2$ km (distance nuage–sol) ; toute l'énergie électrique dissipée par effet Joule pendant $\Delta t = 10$ ms chauffe ce cylindre d'air **à volume constant** (pertes négligées) ; l'air y est assimilé à un gaz parfait (masse volumique $\rho_{air}$, capacité thermique massique à volume constant $c_v$).

### Q25
#### Solution
Grandeurs nécessaires, avec leurs unités :

- $I = 25\,000$ A (intensité du courant de foudre) ;
- $\Delta t = 10$ ms (durée du passage du courant) ;
- $R = 3$ cm (rayon du canal) ;
- $\ell \approx 2$ km (longueur du canal), ou le champ dans le canal $E = U/\ell \approx 20$ kV/m, ou la tension $U \approx 4\times10^7$ V ;
- $\rho_{air} = 1{,}2$ kg·m⁻³ (masse volumique de l'air) ;
- $c_v = \frac{5}{2}\frac{R}{M_{air}} \approx 717$ J·kg⁻¹·K⁻¹ (capacité thermique massique à volume constant de l'air) ;
- $\Delta T_{foudre}$ (K), la variation de température cherchée.

### Q26
#### Solution
Bilan d'énergie sur une tranche de longueur $\mathrm{d}x$ du canal, chauffée à volume constant :

$$\rho_{air}\,\pi R^2\,\mathrm{d}x\;c_v\,\Delta T_{foudre} = E\,I\,\Delta t\,\mathrm{d}x$$

$$\boxed{\Delta T_{foudre} = \frac{E\,I\,\Delta t}{\rho_{air}\,\pi R^2\,c_v}}$$

Application numérique : $E\,I\,\Delta t = 2\times10^4 \times 2{,}5\times10^4 \times 10^{-2} = 5\times10^6$ J/m ; $\rho_{air}\pi R^2 = 1{,}2 \times \pi \times (0{,}03)^2 \approx 3{,}4\times10^{-3}$ kg/m. D'où :

$$\Delta T_{foudre} \approx \frac{5\times10^6}{3{,}4\times10^{-3} \times 717} \approx 2\times10^6\ \text{K}$$

**Ordre de grandeur : $\Delta T_{foudre} \sim 10^6$ K** (modèle sans pertes ; c'est un ordre de grandeur).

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

$$\boxed{V(r) = \frac{I}{2\pi\gamma_{sol} r}}$$

### Q29
#### Solution
**a)** La tension de pas entre les deux pieds, placés aux distances $D$ et $D+a$ du point d'impact O, vaut $U_{pas} = V(D) - V(D+a)$. Le courant dans le corps, de résistance $R_h$, vaut $I_h = U_{pas}/R_h$ ; la sécurité impose $I_h \leq I_{max}$. D'où la relation :

$$\frac{I}{2\pi\gamma_{sol} R_h}\,\frac{a}{D(D+a)} \leq I_{max}$$

**b)** Si $D \gg a$ : $U_{pas} \approx \left|\frac{\mathrm{d}V}{\mathrm{d}r}\right| a = \frac{I\,a}{2\pi\gamma_{sol} D^2}$, donc à la limite $I_h = I_{max}$ :

$$\boxed{D = \sqrt{\frac{I\,a}{2\pi\gamma_{sol} R_h I_{max}}}}$$

**c)** Application numérique ($I = 5{,}0\times10^4$ A, $a = 1{,}0$ m, $R_h = 2{,}5$ kΩ, $I_{max} = 25$ mA, $\gamma_{sol} = 1{,}0\times10^{-2}$ S·m⁻¹) :

$$D = \sqrt{\frac{5\times10^4 \times 1}{2\pi \times 10^{-2} \times 2{,}5\times10^3 \times 2{,}5\times10^{-2}}} \approx \sqrt{1{,}27\times10^4} \approx 1{,}1\times10^2\ \text{m}$$

**d)** Ce sont plutôt **les grands animaux (vache, cheval)** : leur enjambée $a$ est grande (environ 1 m), la tension de pas $U_{pas} \propto a$ est donc beaucoup plus élevée, et la distance de danger $D \propto \sqrt{a}$ est plus grande. Un petit animal (lapin, renard), d'enjambée de quelques centimètres, est nettement moins exposé.

### Q30
#### Solution
**a)** Une coquille hémisphérique élémentaire, de rayon $r$ et d'épaisseur $\mathrm{d}r$, parcourue radialement, a pour section $2\pi r^2$ et pour résistance :

$$\boxed{\mathrm{d}R = \frac{\mathrm{d}r}{2\pi\gamma r^2}}$$

**b)** Par intégration de $R_{int}$ à $R_{ext}$ :

$$\boxed{R_c = \frac{1}{2\pi\gamma}\left(\frac{1}{R_{int}} - \frac{1}{R_{ext}}\right)}$$

Application numérique ($R_{int} = 1{,}0$ cm, $R_{ext} = 35$ cm, $\gamma_{m\acute{e}t} = 6{,}0$ S·m⁻¹) :

$$R_c = \frac{1}{2\pi \times 6}\left(\frac{1}{0{,}01} - \frac{1}{0{,}35}\right) \approx \frac{97{,}1}{37{,}7} \approx 2{,}6\ \Omega$$

### Q31
#### Solution
**a)** La prise de terre est la coquille métallique ($R_a \to R_b$, conductivité $\gamma_{m\acute{e}t}$) en série avec le sol ($R_b \to \infty$, conductivité $\gamma_{sol}$) :

$$\boxed{R_{glob} = \frac{1}{2\pi\gamma_{m\acute{e}t}}\left(\frac{1}{R_a} - \frac{1}{R_b}\right) + \frac{1}{2\pi\gamma_{sol} R_b}}$$

**b)** Application numérique ($R_a = 1{,}0$ cm, $R_b = 35$ cm, $\gamma_{m\acute{e}t} = 6{,}0$ S·m⁻¹, $\gamma_{sol} = 10^{-2}$ S·m⁻¹) : $R_{m\acute{e}t} \approx 2{,}6\ \Omega$ et $R_{sol} = \frac{1}{2\pi \times 10^{-2} \times 0{,}35} \approx 45{,}5\ \Omega$, d'où

$$\boxed{R_{glob} \approx 48\ \Omega}$$

**c)** $48\ \Omega > 25\ \Omega$ : **la norme de sécurité n'est pas respectée**. Pour y remédier : multiplier les prises de terre en parallèle (la résistance globale est divisée par leur nombre), utiliser une électrode plus grosse ou plus profonde (augmenter $R_b$), ou augmenter la conductivité du sol (arrosage, sels), de façon à obtenir $R_{glob} < 25\ \Omega$.

## Partie chimie — Le nickelage (15 % du barème)

On revêt une pièce métallique d'une couche de nickel par électrolyse d'une solution de sulfate de nickel ($\mathrm{Ni^{2+}, SO_4^{2-}}$), de concentration $c = 1$ mol/L et de pH = 5. La cathode est la pièce (fer) et l'anode une électrode de platine inattaquable ; on utilise un générateur de f.é.m. $E$. Données : $E^\circ(\mathrm{H^+/H_2}) = 0{,}000$ V/ESH ; $E^\circ(\mathrm{O_2/H_2O}) = 1{,}23$ V/ESH ; $E^\circ(\mathrm{Ni^{2+}/Ni}) = -0{,}23$ V/ESH ; $\frac{RT}{F}\ln x \approx 0{,}06\log x$ ; $M_{Ni} = 58{,}7$ g/mol ; $F = 96\,500$ C/mol.

### Q32
#### Solution
Réactions redox susceptibles de se produire :

- **à la cathode (réduction)** : $\mathrm{Ni^{2+} + 2e^- \to Ni(s)}$ (dépôt de nickel, $E^\circ = -0{,}23$ V/ESH) ; réaction parasite : $\mathrm{2H^+ + 2e^- \to H_2(g)}$ (pH = 5) ;
- **à l'anode de platine (oxydation)** : $\mathrm{2H_2O \to O_2(g) + 4H^+ + 4e^-}$ (dégagement de dioxygène, $E^\circ(\mathrm{O_2/H_2O}) = 1{,}23$ V/ESH).

Bilan de l'électrolyse : $\mathrm{2Ni^{2+} + 2H_2O \to 2Ni + O_2 + 4H^+}$.

### Q33
#### Solution
Schéma de l'électrolyseur (décrit en texte ; la figure 9 est une image non OCRisée) :

```
   borne + du générateur (E, r) ──► ANODE (platine) ──┐
                                                       │  solution de NiSO4 (c = 1 mol/L, pH = 5)
   borne − du générateur ◄── CATHODE (pièce à nickeler) ┘
        ▲                                               │
        └────── courant conventionnel I ───────────────┘  (anode → solution → cathode)
```

La borne **+** du générateur est reliée à l'**anode** (platine) et la borne **−** à la **cathode** (pièce à nickeler). Le courant conventionnel $I$ circule de la borne + vers l'anode, traverse la solution de l'anode vers la cathode, et revient à la borne −. Les **électrons** circulent en sens inverse dans les fils : de la borne − vers la cathode (où ils sont captés par $\mathrm{Ni^{2+}}$) et de l'anode vers la borne +. Dans la solution, les cations ($\mathrm{Ni^{2+}}$, $\mathrm{H^+}$) migrent vers la cathode et les anions ($\mathrm{SO_4^{2-}}$) vers l'anode.

### Q34
#### Solution
Pour amorcer l'électrolyse, le générateur doit vaincre la force contre-électromotrice de la cellule, c'est-à-dire imposer une tension au moins égale à la différence des potentiels d'équilibre des deux électrodes :

$$\boxed{U_{min} = E_{\acute{e}q}(\text{anode}) - E_{\acute{e}q}(\text{cathode}) = E^\circ(\mathrm{O_2/H_2O}) - E^\circ(\mathrm{Ni^{2+}/Ni}) = 1{,}23 - (-0{,}23) = 1{,}46\ \text{V}}$$

### Q35
#### Solution
**a)** $U_r = 0{,}15$ V est la **chute ohmique dans l'électrolyte** : $U_r = r\,I$, où $r$ est la résistance de la solution entre les électrodes ; ici $r = U_r/I = 0{,}15/1{,}8 \approx 8{,}3\times10^{-2}\ \Omega$.

**b)** Tension délivrée par le générateur, en ajoutant les surtensions anodique ($+0{,}6$ V) et cathodique ($-0{,}1$ V) et la chute ohmique :

$$U = \bigl(E^\circ(\mathrm{O_2/H_2O}) + \eta_a\bigr) - \bigl(E^\circ(\mathrm{Ni^{2+}/Ni}) + \eta_c\bigr) + U_r$$

$$U = (1{,}23 + 0{,}6) - (-0{,}23 - 0{,}1) + 0{,}15 = 2{,}31\ \text{V}$$

$$\boxed{U \approx 2{,}3\ \text{V}}$$

### Q36
#### Solution
Loi de Faraday à la cathode (rendement faradique 100 %, $n = 2$ électrons par atome de Ni déposé) :

$$m = \frac{M_{Ni}}{2F}\,I\,t$$

$$m = \frac{58{,}7}{2 \times 96\,500} \times 1{,}8 \times 3600 \approx 1{,}97\ \text{g}$$

**On peut déposer environ 2,0 g de nickel en une heure avec un courant de 1,8 A.**

### Q37
#### Solution
La masse réelle déposée, 1,75 g, est inférieure aux 1,97 g prévus : le **rendement faradique vaut environ $1{,}75/1{,}97 \approx 89\ \%$**, inférieur à 100 %. La différence vient de la **réaction parasite à la cathode** : $\mathrm{2H^+ + 2e^- \to H_2(g)}$. Comme $E^\circ(\mathrm{H^+/H_2}) = 0$ V est supérieur à $E^\circ(\mathrm{Ni^{2+}/Ni}) = -0{,}23$ V, le dégagement de dihydrogène est thermodynamiquement favorisé ; une partie du courant produit du $\mathrm{H_2}$ au lieu de déposer du nickel.

### Q38
#### Solution
**a)** La figure 10 (image non OCRisée) présente trois branches sigmoïdes intensité–potentiel. La **branche anodique** ($I > 0$, potentiels élevés) correspond à l'oxydation de l'eau : $\mathrm{2H_2O \to O_2 + 4H^+ + 4e^-}$ (couple $\mathrm{O_2/H_2O}$, $E^\circ = 1{,}23$ V/ESH). Les **deux branches cathodiques** ($I < 0$) correspondent aux réductions $\mathrm{Ni^{2+} + 2e^- \to Ni}$ et $\mathrm{2H^+ + 2e^- \to H_2}$ ; à pH = 5, $E(\mathrm{H^+/H_2}) \approx -0{,}06 \times 5 = -0{,}30$ V (avec $\frac{RT}{F}\ln x \approx 0{,}06\log x$) et $E(\mathrm{Ni^{2+}/Ni}) \approx -0{,}23$ V : la vague cathodique la moins négative est le dépôt de nickel, la plus négative le dégagement de dihydrogène (à surtensions près ; c'est l'ordre lu sur la figure qui tranche).

**b)** Pour améliorer le rendement faradique, il faut **diminuer la tension délivrée par le générateur** (tout en restant au-dessus de la tension minimale d'électrolyse, 1,46 V + chutes) : on réduit ainsi la surtension cathodique, donc la part du courant consacrée au dégagement de $\mathrm{H_2}$, et la part déposant du nickel augmente. Augmenter la tension augmenterait au contraire surtout le courant parasite de $\mathrm{H_2}$.

## Bilan

- **Atmosphère (Q1–Q7)** : gaz parfait + statique des fluides → loi barométrique. Modèle isotherme $P = P_0 e^{-z/H}$ ($H \approx 8{,}8$ km), pertinent jusqu'à ~2 km, puis profil $T = T_0 - \lambda z$ avec $P = P_0(1-\lambda z/T_0)^{M_{air}g/(R\lambda)}$ ; colonne montante en détente adiabatique ($z_2 = \gamma R T_0/((\gamma-1)M_{air}g) \approx 31$ km) ; condensation quand la pression partielle de vapeur atteint $P_{sat}$ (interpolation du tableau de vapeur saturante), vers ~500 m pour une fraction molaire de 4 %.
- **Chute des gouttelettes (Q8–Q12)** : PFD avec traînée de Stokes (validée par $Re \ll 1$), vitesse limite $v_{lim} = 2\rho_{eau} g r^2/(9\eta_{air}) \approx 1{,}2$ cm/s, constante de temps $\tau = 2\rho_{eau} r^2/(9\eta_{air}) \approx 1$ ms ; chute depuis 2 km : ~46 h, d'où l'évaporation des gouttelettes sous le nuage.
- **Électrostatique du beau temps (Q13–Q18)** : condensateur sphérique ($E = Q/(4\pi\varepsilon_0 r^2)$, $C = 4\pi\varepsilon_0 R_1R_2/(R_2-R_1) \approx \varepsilon_0 S/h \approx 0{,}06$ F), charge terrestre ~5×10⁵ C, tension ~10⁷ V, énergie ~10¹² J ; champ de beau temps 100–120 V/m vers le sol, **inversé** sous l'orage (~20 kV/m).
- **La décharge (Q19–Q23)** : claquage du gap nuage–sol ($U \sim 4\times10^7$ V), énergie d'un coup ~10¹⁰ J (non récupérable en pratique) ; le canal se comporte comme une ligne ($L$, $C$) → équations de d'Alembert, célérité $v = 1/\sqrt{LC} \approx 2{,}6\times10^8$ m/s, réflexion totale au sol (court-circuit), ~260 km atteints 1 ms après l'impact.
- **Protection (Q24–Q31)** : échauffement du canal $\Delta T_{foudre} = E I \Delta t/(\rho_{air}\pi R^2 c_v) \sim 10^6$ K (ordre de grandeur) ; prise de terre : $j = I/(2\pi r^2)$, $V = I/(2\pi\gamma_{sol} r)$, tension de pas, distance de danger $D \approx 110$ m pour $I = 50$ kA (grands animaux les plus exposés) ; $R_{glob} \approx 48\ \Omega > 25\ \Omega$ : non conforme, remédier par plusieurs électrodes en parallèle ou un sol plus conducteur.
- **Chimie (Q32–Q38)** : électrolyse de $\mathrm{NiSO_4}$ (cathode $\mathrm{Ni^{2+}/Ni}$, anode $\mathrm{O_2/H_2O}$), tension minimale 1,46 V, tension réelle ~2,3 V (surtensions + chute ohmique) ; loi de Faraday $m = M_{Ni} I t/(2F) \approx 2{,}0$ g/h à 1,8 A ; rendement réel ~89 % à cause du dégagement parasite de $\mathrm{H_2}$ ; sur les courbes I–E, branche anodique = $\mathrm{O_2}$, vagues cathodiques = Ni et $\mathrm{H_2}$ ; diminuer la tension améliore le rendement.
- **Limites** : figures 1 à 10 non OCRisées (Q13, Q15, Q33, Q38a traitées par la méthode, réponses déductibles du texte) ; valeur de $\lambda$ utilisée telle qu'extraite (0,0007 K/m) ; comparaison de Q7b à l'interpolation du tableau près. Voir la revue pour le détail.

