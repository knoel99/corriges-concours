# CCINP PSI — Physique-chimie 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/681b6332adaceb14426a998e6837a804d725bb7d#diff-94f8bf67f4caa7575125eda39fccd61edee59be016f873cf398d0d4d7748b08e) |

## Présentation du sujet

Épreuve spécifique de la filière PSI, session 2015, durée 4 h, calculatrices autorisées. Deux parties indépendantes, 38 questions au total (numérotation de l'énoncé reprise telle quelle, Q1 à Q38) :

- **Partie physique — Orage et foudre (85 % du barème), Q1–Q31**. La partie A (35 % du barème) suit la formation d'un cumulonimbus : équilibre de l'atmosphère (modèle isotherme, puis gradient de température), condensation de la vapeur d'eau, chute des gouttelettes. La partie B (50 % du barème) décrit la décharge : condensateur sphérique Terre–électrosphère, champ et énergie par beau temps, claquage nuage–sol, propagation sur une ligne électrique frappée par la foudre (ondes de d'Alembert), échauffement du câble, puis protection par prise de terre (tension de pas).
- **Partie chimie — Le nickelage (15 % du barème), Q32–Q38** : électrolyse d'une solution de sulfate de nickel à pH = 5 (réactions aux électrodes, tension minimale, surtensions, loi de Faraday, rendement faradique, courbes intensité–potentiel).

**Notions du programme mobilisées** : gaz parfait et statique des fluides, détente adiabatique réversible, pression de vapeur saturante, théorème de Gauss, condensateur sphérique, équations de d'Alembert sur une ligne, loi d'Ohm locale et conduction radiale, électrolyse (loi de Faraday, surtensions, courbes I–E).

**Difficulté et gestion du temps** : 4 h pour 38 questions, soit environ 6 minutes par question en moyenne — il faut avancer sans s'arrêter. Les questions de calcul direct rapportent vite : Q1, Q3–Q4, Q9–Q11, Q16–Q17, Q20–Q21, Q23, Q27–Q28, Q30–Q31, Q34–Q36. Le sujet conseille de consacrer au plus 15 minutes à l'étude thermique des Q24 à Q26. **Questions abordables à ne pas laisser passer** : Q2–Q4 (loi barométrique), Q9–Q10 (vitesse limite de Stokes), Q16–Q17 (ordres de grandeur du condensateur Terre), Q20–Q21 (énergie de la foudre), Q23 (célérité sur la ligne), Q29 (tension de pas), Q34–Q36 (électrolyse et loi de Faraday).

## Partie physique — Orage et foudre (85 % du barème)

**A — Formation et stabilité du nuage (35 % du barème).** Cette partie enchaîne un modèle d'atmosphère en équilibre mécanique (Q1–Q5), le profil de température d'une colonne d'air humide montante et la condensation (Q6–Q7), puis la chute des gouttelettes (Q8–Q12).

**Rappel de cours** : pour un fluide au repos, la statique des fluides donne $\mathrm{d}P/\mathrm{d}z = -\rho g$ ; avec la loi des gaz parfaits $P = \rho R T/M$, à $T$ uniforme on obtient la loi barométrique exponentielle, et avec un profil $T(z)$ linéaire on intègre $\mathrm{d}P/P = -(Mg/R)\,\mathrm{d}z/T(z)$.

Une détente adiabatique réversible d'un gaz parfait vérifie $T^\gamma P^{1-\gamma} = \text{constante}$ avant condensation, pour $\gamma$ constant. La condensation intervient quand la pression partielle de vapeur atteint la pression de vapeur saturante $P_{sat}(T)$.

## A.1 — Équilibre isotherme de l'atmosphère

### Q1
> [!INDICATION]
> Quels sont les deux gaz majoritaires de l'air, et quelles sont leurs proportions molaires usuelles ?

> [!INDICATION]
> La masse molaire de l'air est la moyenne des masses molaires, pondérée par les fractions molaires.

#### Solution
Les deux principaux constituants de l'air sont le diazote $\mathrm{N_2}$ (environ 78 %) et le dioxygène $\mathrm{O_2}$ (environ 21 %), en proportions molaires.

En ne conservant que ces deux gaz, on ramène la somme de leurs fractions molaires à 1.

$$\boxed{M_{air} = \frac{78 \times 28 + 21 \times 32}{78+21}\ \mathrm{g\,mol^{-1}} \approx 28{,}85\ \mathrm{g\,mol^{-1}}}$$

On retient $M_{air} \approx 29\ \mathrm{g\,mol^{-1}}$ pour la suite.

### Q2
> [!INDICATION]
> Isoler une tranche d'air d'altitude $z$, d'épaisseur $\mathrm{d}z$ et de section $S$, et écrire la condition d'équilibre (résultante des forces de pression et du poids nulle).

#### Solution
On isole une tranche d'air d'altitude $z$, d'épaisseur $\mathrm{d}z$ et de section $S$. À l'équilibre, la résultante des forces de pression et du poids est nulle :

$$P(z)S - P(z+\mathrm{d}z)S - \rho_{air}\,g\,S\,\mathrm{d}z = 0$$

$$\boxed{\frac{\mathrm{d}P}{\mathrm{d}z} = -\rho_{air}\,g}$$

> [!METHODE]
> La différence entre les pressions sur les faces inférieure et supérieure, multipliée par la section $S$, équilibre le poids de la tranche.

### Q3
> [!INDICATION]
> Fermer l'équation de Q2 avec la loi des gaz parfaits à température uniforme $T_0$, puis intégrer.

> [!INDICATION]
> En $z = 0$, $\mathrm{d}P/\mathrm{d}z$ se retrouve aussi directement comme $-\rho_0 g$ avec $\rho_0 = P_0 M_{air}/(R T_0)$.

#### Solution
L'air est un gaz parfait : $P = \rho R T/M_{air}$, avec $T = T_0$ uniforme. L'équation de Q2 devient :

$$\frac{\mathrm{d}P}{\mathrm{d}z} = -\frac{M_{air}\,g}{R\,T_0}\,P$$

$$\boxed{P(z) = P_0\,\exp\!\left(-\frac{M_{air}\,g\,z}{R\,T_0}\right)}$$

En $z = 0$ : $\mathrm{d}P/\mathrm{d}z|_0 = -P_0 M_{air} g/(R T_0) = -\rho_0 g$, avec $\rho_0 = P_0 M_{air}/(R T_0) \approx 1{,}16$ kg·m⁻³, cohérent avec $\rho_{air} = 1{,}2$ kg·m⁻³ donné.

$$\boxed{\left.\frac{\mathrm{d}P}{\mathrm{d}z}\right|_{z=0} \approx -11{,}4\ \text{Pa/m}}$$

### Q4
> [!INDICATION]
> Repérer dans l'exponentielle de Q3 l'altitude pour laquelle la pression a été divisée par $e$.

#### Solution
L'échelle de hauteur vaut :

$$H = \frac{P_0}{\rho_0\,g} = \frac{R\,T_0}{M_{air}\,g} \approx \frac{8{,}314 \times 300}{0{,}029 \times 9{,}81} \approx 8{,}8\ \text{km}$$

**Ordre de grandeur de l'épaisseur de l'atmosphère : $10^4$ m (environ 9 km pour ce modèle).**

## A.2 — Équilibre de l'atmosphère caractérisée par un gradient de température et formation de la base du nuage

### Q5
> [!INDICATION]
> Avec $T(z) = T_0 - \lambda z$, reprendre l'équation de Q2 avec la loi des gaz parfaits : $\mathrm{d}P/P = -(M_{air}g/R)\,\mathrm{d}z/(T_0 - \lambda z)$, puis intégrer entre 0 et $z$.

> [!INDICATION]
> Comparer les pressions du tableau à $P_0 e^{-z/H}$ altitude par altitude. Conserver la valeur non arrondie de $H$ pour calculer les écarts relatifs.

#### Solution
**a)** Avec le profil $T(z) = T_0 - \lambda z$ ($\lambda = 0{,}007$ K·m⁻¹), l'équation de Q2 donne

$$\frac{\mathrm{d}P}{P} = -\frac{M_{air}\,g}{R\,(T_0 - \lambda z)}\,\mathrm{d}z$$

En intégrant entre $0$ et $z$, on obtient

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

> [!PIEGE]
> Ne pas conclure que le modèle isotherme est « faux » au-delà de 2 km : il reste valable localement, c'est l'extrapolation sur toute la colonne qui diverge.

## A.3 — Profil de température au sein d'une colonne d'air humide à toutes les altitudes, formation du nuage

### Q6
> [!INDICATION]
> Trois équations ferment le problème : équilibre mécanique, gaz parfait, et caractère adiabatique réversible de la colonne montante.

> [!INDICATION]
> Écrire la loi de Laplace avec les variables $T$ et $P$, puis prendre sa différentielle logarithmique pour éliminer la pression.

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
> [!INDICATION]
> Calculer $T(500\ \text{m})$ avec le profil de la colonne montante en A.3, convertir en °C, puis interpoler linéairement le tableau de $P_{sat}$ de l'énoncé.

> [!INDICATION]
> Avant liquéfaction, appliquer la loi de Dalton dans la colonne. Comparer la pression partielle obtenue à la pression de vapeur saturante à 500 m, puis au sol.

> [!INDICATION]
> Métastabilité de la vapeur : quel nom donne-t-on à un liquide très pur refroidi sous sa température de solidification sans cristalliser ?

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

**c)** Ce phénomène de métastabilité est la **sursaturation**. En l'absence de germes de condensation (aérosols, ions), la vapeur peut rester au-dessus de $P_{sat}$ sans se condenser (nucléation difficile). La liquéfaction est alors retardée pendant l’ascension. Pour un liquide très pur refroidi au-dessous de sa température de solidification sans cristalliser, le phénomène analogue s'appelle la **surfusion**.

## A.4 — Stabilité du nuage

**Rappel de cours**. Pour une gouttelette de rayon $r$ tombant dans l'air, le PFD s'écrit avec le poids et la traînée de Stokes $-6\pi\eta r v$ ; la poussée d'Archimède se compare au poids par le rapport des masses volumiques. En régime permanent, la vitesse limite s'obtient en annulant la résultante. Le temps caractéristique se déduit de l’équation du mouvement.

### Q8
> [!INDICATION]
> Distinguer les actions dues à la pesanteur, à la pression de l'air et au mouvement de la gouttelette.

> [!INDICATION]
> Comparer poussée d'Archimède et poids par le rapport $\rho_{air}/\rho_{eau}$.

> [!INDICATION]
> Écrire le PFD sur l'axe vertical descendant, en négligeant la poussée d'Archimède.

#### Solution
**a)** Forces sur la gouttelette (rayon $r = 0{,}01$ mm, masse $m = \frac{4}{3}\pi r^3 \rho_{eau}$) : poids $m g$ (descendant), poussée d'Archimède $\frac{4}{3}\pi r^3 \rho_{air} g$ (ascendante), traînée de Stokes $-6\pi\eta_{air} r v$ (opposée au mouvement).

**b)** Le rapport vaut $\rho_{air}/\rho_{eau} \approx 1{,}2\times10^{-3} \ll 1$ : **la poussée d'Archimède est négligeable**.

**c)** Sur l'axe $O'z'$ orienté vers le bas, on écrit $\vec v = v\,\vec e_{z'}$. La deuxième loi de Newton donne

$$\frac{4}{3}\pi r^3 \rho_{eau}\,\frac{\mathrm{d}v}{\mathrm{d}t} = \frac{4}{3}\pi r^3 \rho_{eau}\,g - 6\pi\eta_{air} r\,v$$

### Q9
> [!INDICATION]
> Résoudre l'équation de Q8c en tenant compte de la vitesse initiale, puis étudier la limite de $v(t)$.

> [!INDICATION]
> Justifier la loi de Stokes a posteriori par le nombre de Reynolds $Re = \rho_{air} v r/\eta_{air}$.

#### Solution
Avec $\tau = m/(6\pi\eta_{air}r)>0$, l'équation de Q8c s'écrit $\mathrm{d}v/\mathrm{d}t + v/\tau = g$. Comme $v(0)=0$,

$$\vec v(t) = g\tau\left(1-e^{-t/\tau}\right)\vec e_{z'}.$$

L'exponentielle tend vers zéro. La vitesse tend donc vers

$$\boxed{\vec v_{lim} = \frac{2\,\rho_{eau}\,g\,r^2}{9\,\eta_{air}}\,\vec e_{z'}}$$

$$v_{lim} = \frac{2 \times 1000 \times 9{,}81 \times 10^{-10}}{9 \times 1{,}8\times10^{-5}} \approx 1{,}2\times10^{-2}\ \text{m/s} \approx 1{,}2\ \text{cm/s}$$

Validité de Stokes : $Re = \rho_{air} v_{lim} r/\eta_{air} \approx 8\times10^{-3} \ll 1$.

> [!METHODE]
> Vitesse limite d'une sphère en chute dans un fluide visqueux : égaler poids (moins poussée d'Archimède) et traînée de Stokes, d'où $v_{lim} = 2(\rho_{eau}-\rho_{air}) g r^2/(9\eta)$.

### Q10
> [!INDICATION]
> Mettre l'équation de Q8c sous forme canonique $\mathrm{d}v/\mathrm{d}t = (v_{lim} - v)/\tau$ et identifier $\tau$.

#### Solution
D'après Q9, l'écart relatif à la vitesse limite vaut $e^{-t/\tau}$ avec

$$\tau = \frac{m}{6\pi\eta_{air} r} = \frac{2\,\rho_{eau}\,r^2}{9\,\eta_{air}} \approx 1{,}2\times10^{-3}\ \text{s}$$

Après $5\tau \approx 6$ ms, l'écart relatif est inférieur à 1 %. **Quelques millisecondes suffisent** pour atteindre pratiquement la vitesse limite.

### Q11
> [!INDICATION]
> Comparer la distance parcourue pendant le régime transitoire à la hauteur de chute. Quelle approximation sur la vitesse peut-on en déduire ?

#### Solution
Pendant les cinq premières constantes de temps, la gouttelette parcourt au plus $5\tau v_{lim} \approx 7{,}5\times10^{-5}$ m. Cette distance est négligeable devant $h = 2000$ m. On peut donc assimiler la chute à un mouvement uniforme à la vitesse limite.

$$t_{chute} \approx \frac{h}{v_{lim}} = \frac{2000}{1{,}2\times10^{-2}} \approx 1{,}7\times10^5\ \text{s}$$

**Soit environ 46 h (ordre $10^5$ s, près de deux jours).**

> [!PIEGE]
> La constante de temps est de l'ordre de 1 ms. La durée du régime transitoire dépend de la précision visée sur la vitesse limite.

### Q12
> [!INDICATION]
> Une gouttelette mettrait ~46 h pour tomber de 2 km : pourtant le nuage garde une base nette. Quel changement d'état, endothermique, subissent les gouttelettes dans l'air sous la base du nuage ?

#### Solution
En descendant sous la base du nuage, les gouttelettes rencontrent un air plus chaud et sous-saturé. **L'évaporation** réduit leur rayon et donc leur vitesse limite, proportionnelle à $r^2$ d'après Q9. Elles peuvent disparaître avant d'atteindre le sol. La condensation de vapeur dans le nuage renouvelle les gouttelettes et permet à la base de rester à peu près stationnaire.

## B — La foudre (50 % du barème)

La Terre (rayon $R_T = 6370$ km, conductrice, chargée négativement) et l'électrosphère (coquille conductrice à environ 80 km d'altitude) forment un condensateur sphérique d'air ($\varepsilon \approx \varepsilon_0$). Par beau temps, le champ au sol vaut 100–120 V/m vers le sol et un faible courant de fuite décharge le condensateur. Sous un cumulonimbus (base vers 2 km, sommet vers 15 km, pôle inférieur négatif), le champ nuage–sol peut atteindre 20 kV/m et provoque le claquage.

**Rappel de cours**. Pour exploiter le théorème de Gauss, chercher d'abord la direction du champ et une surface sur laquelle sa norme est constante. Pour deux armatures très proches, on pourra comparer la capacité à celle d'un condensateur plan.

## B.1 — Étude d'un condensateur sphérique

### Q13
> [!INDICATION]
> Quelles sont les invariances et symétries de la distribution de charges ? En déduire la direction et la dépendance en $r$ du champ.

#### Solution
Soient $O$ le centre commun des armatures et $M$ un point entre elles. Tout plan contenant la droite $(OM)$ est un plan de symétrie des charges. Le champ électrique en $M$ appartient à chacun de ces plans, donc à leur intersection, la droite $(OM)$.

Les rotations de centre $O$ laissent la distribution de charges inchangée. La composante radiale est donc la même en tout point d'une sphère centrée en $O$.

$$\boxed{\vec E(M)=E(r)\,\vec e_r}$$

### Q14
> [!INDICATION]
> Appliquer le théorème de Gauss à une sphère de rayon $r$ comprise entre les armatures. Quelle charge entoure-t-elle ?

> [!INDICATION]
> Intégrer le champ radial de $R_1$ à $R_2$ pour obtenir la différence de potentiel, puis utiliser la définition de la capacité.

#### Solution
**a)** Pour $R_1 < r < R_2$, la sphère de centre $O$ et de rayon $r$ n'enferme que la charge $Q$. D'après Q13, le champ est radial et sa composante radiale est uniforme sur cette sphère. Le théorème de Gauss donne

$$E(r)\,4\pi r^2 = \frac{Q}{\varepsilon_0}$$

$$\boxed{\vec E(r) = \frac{Q}{4\pi\varepsilon_0 r^2}\,\vec e_r}$$

**b)** Avec $E(r) = -\mathrm{d}V/\mathrm{d}r$, on obtient

$$\boxed{V_1 - V_2 = \int_{R_1}^{R_2} E(r)\,\mathrm{d}r = \frac{Q}{4\pi\varepsilon_0}\left(\frac{1}{R_1} - \frac{1}{R_2}\right)}$$

**c)** Par définition, $C = Q/(V_1 - V_2)$.

$$\boxed{C = \frac{4\pi\varepsilon_0 R_1 R_2}{R_2 - R_1}}$$

> [!PIEGE]
> Les charges extérieures à une surface fermée ont un flux électrique total nul à travers elle. Pour en déduire que l'armature externe crée un champ nul à l'intérieur, il faut aussi utiliser sa symétrie sphérique.

### Q15
> [!INDICATION]
> Si le diélectrique fuit, dans quelle direction va le courant de fuite ? Quelle est la géométrie des lignes de courant ?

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
> [!INDICATION]
> L'épaisseur $h = R_2 - R_1$ (~80 km) est très petite devant $R_1$ : quel modèle de condensateur retrouve-t-on, avec $C = \varepsilon_0 S/e$ et $S = 4\pi R_1^2$ ?

#### Solution

L'épaisseur $h = R_2 - R_1 \approx 80$ km est très petite devant $R_1$ et le condensateur est quasi plan, de surface $S = 4\pi R_1^2$.

$$C \approx \frac{\varepsilon_0 S}{h} = \frac{4\pi\varepsilon_0 R_1^2}{h}$$

$$C \approx \frac{4\pi \times 8{,}85\times10^{-12} \times (6{,}37\times10^6)^2}{8\times10^4} \approx 5{,}6\times10^{-2}\ \text{F}$$

**Soit $C \approx 0{,}06$ F.**

### Q17
> [!INDICATION]
> Travailler avec la norme du champ au sol. Relier la charge à ce champ grâce à Q14a, puis la tension à la charge grâce à Q14b.

> [!INDICATION]
> L'énergie stockée est $W = \frac{1}{2}CU^2 = \frac{1}{2}|Q|U$. Donner seulement un ordre de grandeur.

#### Solution
On note $E_s=|E(R_1^+)|$ la norme du champ juste au-dessus du sol. On prend $E_s \approx 110$ V/m par beau temps. D'après Q14a,

$$|Q| = 4\pi\varepsilon_0 R_1^2 E_s \approx 5{,}0\times10^5\ \text{C}$$

Avec $h=R_2-R_1 \ll R_1$, la valeur absolue de la différence de potentiel de Q14b vaut

$$U = E_s R_1 h/R_2 \approx E_s\,h \approx 9\times10^6\ \text{V}.$$

$$W \approx \frac{1}{2} \times 5{,}6\times10^{-2} \times (9\times10^6)^2 \approx 2\times10^{12}\ \text{J}$$

**Ordre de grandeur de l'énergie stockée en permanence : $10^{12}$ J.**

### Q18
> [!INDICATION]
> Comparer les charges portées par le sol sur les figures 1 et 3. Quel sens du champ en déduit-on juste au-dessus du sol dans chaque cas ?

#### Solution
Par beau temps, le champ à la surface est dirigé **vers le sol** (Terre négative, électrosphère positive). Sous l'orage, le pôle inférieur négatif du nuage induit des charges positives au sol (figure 3). Le champ au sol est alors dirigé **vers le haut**, en sens opposé au champ de beau temps. Il peut atteindre environ 20 kV/m.

### Q19
> [!INDICATION]
> Distinguer les deux zones de claquage de la figure 3 et associer à chacune le phénomène correspondant.

> [!INDICATION]
> D'où un traceur peut-il partir à proximité d'une structure élevée ?

#### Solution
**a)** C'est **l'éclair intranuageux** qui correspond au claquage entre les deux pôles du nuage. La foudre correspond à une décharge entre le nuage et le sol.

**b)** Non : il existe aussi des **coups de foudre ascendants**, amorcés au sol (structures élevées, objets pointus).

### Q20
> [!INDICATION]
> Pour estimer la tension, assimiler le champ critique à un champ uniforme entre le sol et la base du nuage. Quelle distance les sépare ?

#### Solution
Juste avant la foudre, le champ entre le nuage et le sol est supposé uniforme et atteint $E_{crit} \approx 20$ kV/m sur une distance $d \approx 2$ km.

$$U \approx E_{crit}\,d = 2\times10^4 \times 2\times10^3 = 4\times10^7\ \text{V}$$

**Ordre de grandeur : quelques dizaines de MV ($10^7$–$10^8$ V).**

### Q21
> [!INDICATION]
> L'énergie d'un coup de foudre s'estime par $W = U I \Delta t$. L'ordre de grandeur suffit.

> [!INDICATION]
> Pour la récupération : penser puissance ($UI$), durée (~10 ms), fréquence et prévisibilité des coups.

#### Solution
$$W = U\,I\,\Delta t \approx 4\times10^7 \times 5\times10^4 \times 10^{-2} = 2\times10^{10}\ \text{J}$$

**L'énergie est de l'ordre de $10^{10}$ J. Sa récupération est peu judicieuse.** Un coup de foudre est bref et imprévisible. Il faudrait pouvoir absorber une puissance de l'ordre de $UI \approx 2\times10^{12}$ W pendant quelques millisecondes pour stocker cette énergie.

## B.3 — Coup de foudre sur une ligne électrique

**Aspect dynamique**

La figure 7 représente une portion de ligne idéale par une inductance en série et un condensateur relié à la masse. Les lois des mailles et des nœuds permettent d'étudier la propagation le long de cette ligne.

### Q22
> [!INDICATION]
> Sur une tranche $[x, x+\mathrm{d}x]$ : loi des mailles avec la f.e.m. d'induction $-L\,\mathrm{d}x\,\partial I/\partial t$ ; loi des nœuds avec le courant dérivé dans la capacité $C\,\mathrm{d}x\,\partial V/\partial t$.

> [!INDICATION]
> Dériver chaque équation par l'autre variable et combiner pour obtenir une équation de d'Alembert sur $V$, puis sur $I$.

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

**b)** On dérive la première équation par rapport à $x$, puis on permute les dérivées en $x$ et $t$ de $I$ pour utiliser la seconde. En échangeant les rôles des deux équations, on obtient celle de $I$.

$$\boxed{\frac{\partial^2 V}{\partial x^2} = L C\,\frac{\partial^2 V}{\partial t^2}}$$

$$\boxed{\frac{\partial^2 I}{\partial x^2} = L C\,\frac{\partial^2 I}{\partial t^2}}$$

$V$ et $I$ se propagent à la célérité $v = 1/\sqrt{LC}$.

### Q23
> [!INDICATION]
> Convertir $L = 1{,}5$ mH/km et $C = 10$ nF/km en unités SI (H/m et F/m) avant d'appliquer $v = 1/\sqrt{LC}$.

> [!INDICATION]
> Repérer sur la figure 6 le point de départ et les deux sens de propagation. Quelle distance chaque front parcourt-il en 1 ms ?

#### Solution
**a)** $L = 1{,}5\times10^{-6}$ H/m, $C = 10^{-11}$ F/m :

$$v = \frac{1}{\sqrt{LC}} = \frac{1}{\sqrt{1{,}5\times10^{-17}}} \approx 2{,}6\times10^8\ \text{m/s}$$

Soit environ $0{,}86\,c_0$.

**b)** D'après la figure 6, deux ondes partent du point d'impact, une dans chaque sens le long de la ligne. Au bout de $\Delta t = 1$ ms, chacune atteint, de son côté, la distance

$$\boxed{d=v\,\Delta t=\frac{\Delta t}{\sqrt{LC}}}$$

**c)** $d = 2{,}6\times10^8 \times 10^{-3} = 2{,}6\times10^5$ m : **environ 260 km 1 ms après l'impact.**

> [!PIEGE]
> Oublier la conversion km → m dans $L$ et $C$ fait perdre un facteur $10^3$ sur chaque grandeur linéique, donc $\sqrt{10^6} = 10^3$ sur la célérité.

**Aspect thermique**

Le sujet demande une équation pour l'échauffement du tronçon métallique. Le bilan porte sur l'énergie dissipée dans ce tronçon pendant le passage du courant.

### Q24
> [!INDICATION]
> Repérer sur la figure 6 le courant qui traverse un seul côté de la ligne. Quels échanges thermiques peut-on négliger pendant 10 ms ?

#### Solution
On isole un **tronçon de la ligne en almélec**, cylindrique, homogène, de longueur $\ell$ et de section $S=\pi R^2$. Le courant $I_{\mathrm{ligne}}=I/2$ est supposé constant et uniformément réparti dans la section.

Pendant les 10 ms de la décharge, on néglige les échanges thermiques avec l'extérieur. Toute l'énergie dissipée par effet Joule dans ce tronçon élève sa température. On suppose les propriétés du métal constantes.

### Q25
> [!INDICATION]
> Distinguer les grandeurs qui déterminent la résistance électrique du tronçon de celles qui déterminent sa capacité thermique. Donner l'unité de chaque grandeur.

#### Solution
- Le courant dans le tronçon vaut $I_{\mathrm{ligne}}=25\,000$ A pendant $\Delta t=10^{-2}$ s.
- Le rayon vaut $R=3{,}0\times10^{-2}$ m. La longueur $\ell$ s'exprime en m et la section $S$ en m².
- Pour l'almélec, il faut la résistivité électrique $\rho_{\mathrm{el}}$ en $\Omega\cdot\mathrm{m}$, la masse volumique $\mu$ en kg·m⁻³ et la capacité thermique massique $c_m$ en J·kg⁻¹·K⁻¹.
- L'élévation de température cherchée $\Delta T_{foudre}$ s'exprime en K.

### Q26
> [!INDICATION]
> Exprimer la masse et la résistance du même tronçon en fonction de sa longueur et de sa section. Égaler l'énergie dissipée par effet Joule à la variation d'énergie interne.

#### Solution
La masse du tronçon vaut $m=\mu S\ell$ et sa résistance électrique $R_{\mathrm{el}}=\rho_{\mathrm{el}}\ell/S$. Le bilan d'énergie s'écrit

$$\mu S\ell\,c_m\,\Delta T_{foudre}=\frac{\rho_{\mathrm{el}}\ell}{S}\,I_{\mathrm{ligne}}^2\,\Delta t.$$

La longueur se simplifie. Avec $S=\pi R^2$, on obtient

$$\boxed{\Delta T_{foudre}=\frac{\rho_{\mathrm{el}}\,(I/2)^2\,\Delta t}{\mu\,c_m\,\pi^2 R^4}}$$

L'énoncé ne fournit pas les propriétés de l'almélec nécessaires à une évaluation numérique.

> [!PIEGE]
> La figure 6 montre le partage du courant. Utiliser le courant total dans le calcul de la puissance Joule multiplierait l'échauffement par quatre.

## B.4 — Protection contre la foudre et prise de terre

On cherche comment le courant se répartit dans la coque et dans le sol. La loi d'Ohm locale permettra de passer de la densité de courant au champ électrique.

### Q27
> [!INDICATION]
> Rappeler l'unité d'une densité de courant (loi d'Ohm locale $\vec{j} = \gamma\vec{E}$).

> [!INDICATION]
> Le courant $I$ traverse l'hémisphère de rayon $r$ : écrire $I = j(r) \times \text{surface}$ avec la surface d'un hémisphère.

#### Solution
**a)** $j(r)$ s'exprime en **A·m⁻²**.

**b)** En régime stationnaire, le même courant $I$ traverse chaque hémisphère de centre $O$. Comme $\vec j$ est radial et de norme uniforme sur l'hémisphère, le flux vaut $I = 2\pi r^2 j(r)$. Ainsi,

$$\boxed{j(r) = \frac{I}{2\pi r^2}}$$

### Q28
> [!INDICATION]
> Loi d'Ohm locale dans le sol : $\vec{E} = \vec{j}/\gamma_{sol}$.

> [!INDICATION]
> Intégrer $E = -\mathrm{d}V/\mathrm{d}r$ de $r$ à l'infini avec $V(\infty) = 0$.

#### Solution
**a)** La loi d'Ohm locale dans le sol donne $\vec E=\vec j/\gamma_{sol}$. Le champ est donc radial et sa composante est

$$\boxed{E(r) = \frac{I}{2\pi\gamma_{sol} r^2}}$$

**b)** Avec $V(\infty)=0$, on intègre le champ selon le rayon.

$$\boxed{V(r) = \int_r^\infty E(u)\,\mathrm{d}u = \frac{I}{2\pi\gamma_{sol} r}}$$

> [!METHODE]
> Pour un courant radial injecté en un point d'un demi-espace conducteur, retenir $j = I/(2\pi r^2)$ et $V = I/(2\pi\gamma r)$ : la résistance du sol entre $r$ et l'infini vaut $1/(2\pi\gamma r)$.

### Q29
> [!INDICATION]
> Placer les pieds selon un rayon pour maximiser leur différence de potentiel. Utiliser Q28b puis la loi d'Ohm pour comparer le courant au seuil du sujet.

> [!INDICATION]
> Si $D \gg a$, linéariser : $U_{pas} \approx |\mathrm{d}V/\mathrm{d}r|\,a$ en $r = D$.

> [!INDICATION]
> Quel rôle joue l'écartement des points de contact avec le sol dans la tension de pas ?

#### Solution
**a)** On note $D$ la distance de $O$ au pied le plus proche. Le potentiel décroît avec $r$. Pour un écartement $a$ donné, la tension de pas est donc maximale lorsque le second pied est à la distance $D+a$, dans la direction radiale.

$$U_{pas} = V(D)-V(D+a) = \frac{I}{2\pi\gamma_{sol}}\frac{a}{D(D+a)}$$

Le courant dans le corps vaut $I_h=U_{pas}/R_h$. La condition de l'énoncé s'écrit

$$\frac{I\,a}{2\pi\gamma_{sol} R_h D(D+a)} \leq I_{max}.$$

L'égalité définit la distance minimale.

**b)** Si $D \gg a$ : $U_{pas} \approx \frac{I a}{2\pi\gamma_{sol} D^2}$, d'où à la limite :

$$\boxed{D \approx \sqrt{\frac{I\,a}{2\pi\gamma_{sol} R_h I_{max}}}}$$

**c)** $D \approx \sqrt{\frac{5\times10^4 \times 1}{2\pi \times 10^{-2} \times 2{,}5\times10^3 \times 2{,}5\times10^{-2}}} \approx 1{,}1\times10^2$ m.

**d)** On vérifie bien que $D\gg a$ pour le pas humain. À distance et résistance comparables, **les grands animaux (vaches, chevaux)** sont plus exposés. L'écartement entre pattes avant et arrière est plus grand. Pour une même orientation radiale, la tension de pas est alors plus élevée et la distance seuil croît comme $\sqrt a$.

### Q30
> [!INDICATION]
> Dans $R=\rho L/S$, identifier la longueur traversée radialement et la surface de passage du courant. Relier la résistivité à la conductivité.

> [!INDICATION]
> Intégrer de $R_{int}$ à $R_{ext}$.

#### Solution
**a)** Le courant traverse une épaisseur $\mathrm{d}r$ sous la section $2\pi r^2$. La résistivité vaut $1/\gamma$.

$$\boxed{\mathrm{d}R = \frac{\mathrm{d}r}{2\pi\gamma r^2}}$$

**b)** Les coquilles élémentaires sont parcourues par le même courant et leurs tensions s'ajoutent. On intègre donc la résistance élémentaire de $R_{int}$ à $R_{ext}$.

$$\boxed{R_c = \frac{1}{2\pi\gamma}\left(\frac{1}{R_{int}} - \frac{1}{R_{ext}}\right)}$$

### Q31
> [!INDICATION]
> La prise de terre = coquille métallique en série avec le sol au-delà de $R_b$ : écrire $R_{glob}$ comme la somme des deux résistances (Q30 avec $\gamma_{m\acute{e}t}$, et résistance du sol de $R_b$ à l'infini avec $\gamma_{sol}$).

> [!INDICATION]
> Comparer la valeur obtenue au seuil de l'énoncé, puis examiner la dépendance des deux termes en $R_b$.

#### Solution
**a)** Le courant traverse successivement le métal entre $R_a$ et $R_b$, puis le sol entre $R_b$ et l'infini. Les deux résistances calculées avec Q30b sont en série.

$$\boxed{R_{glob} = \frac{1}{2\pi\gamma_{m\acute{e}t}}\left(\frac{1}{R_a} - \frac{1}{R_b}\right) + \frac{1}{2\pi\gamma_{sol} R_b}}$$

**b)** Pour $R_a = 0{,}010$ m et $R_b = 0{,}35$ m, on utilise la valeur $\gamma_{m\acute{e}t} = 6{,}0\ \mathrm{S\,m^{-1}}$ donnée dans la question.

$$\begin{aligned}
R_{m\acute{e}t} &= \frac{1}{2\pi \times 6}\left(\frac{1}{0{,}01} - \frac{1}{0{,}35}\right) \approx 2{,}6\ \Omega,\\
R_{sol} &= \frac{1}{2\pi \times 10^{-2} \times 0{,}35} \approx 45{,}5\ \Omega.
\end{aligned}$$

$$\boxed{R_{glob} \approx 48\ \Omega}$$

**c)** Comme $48\ \Omega > 25\ \Omega$, **la prise ne respecte pas le seuil fixé par l'énoncé**. Dans ce modèle, augmenter $R_b$ diminue la résistance globale, car $\gamma_{sol}<\gamma_{m\acute{e}t}$. Par exemple, avec $R_b=0{,}80$ m et $R_a$ inchangé, Q31a donne $R_{glob}\approx 22{,}5\ \Omega$.

Deux prises identiques au modèle initial, montées en parallèle, donneraient environ $24\ \Omega$ si elles étaient suffisamment éloignées pour que leur influence mutuelle soit négligeable.

> [!PIEGE]
> À $R_a$ fixé, augmenter $R_b$ accroît un peu la résistance du métal, mais réduit davantage celle du sol. Il faut comparer les variations des deux termes de Q31a.

## Partie chimie — Le nickelage (15 % du barème)

Cette partie étudie l'électrolyse d'une solution de sulfate de nickel ($\mathrm{Ni^{2+}, SO_4^{2-}}$, $c = 1$ mol/L, pH = 5) : la pièce à revêtir est la cathode, l'anode est en platine (inattaquable), et un générateur de f.é.m. $e$ alimente la cellule.

**Rappel de cours** : dans une électrolyse, l'anode est reliée à la borne + du générateur (oxydation) et la cathode à la borne − (réduction) ; le courant conventionnel circule de + vers − dans le circuit extérieur. La tension minimale à imposer vaut la différence des potentiels d'équilibre $E_{\acute{e}q}(anode) - E_{\acute{e}q}(cathode)$ ; en pratique s'y ajoutent les surtensions cinétiques $\eta$ et la chute ohmique $rI$.

Loi de Faraday : $m = M I t/(nF)$ ; le rendement faradique mesure la part du courant effectivement utilisée par la réaction visée.

**Données**. $E^\circ(\mathrm{H^+/H_2}) = 0{,}000$ V/ESH ; $E^\circ(\mathrm{O_2/H_2O}) = 1{,}23$ V/ESH ; $E^\circ(\mathrm{Ni^{2+}/Ni}) = -0{,}23$ V/ESH.

$\frac{RT}{F}\ln x \approx 0{,}06\log x$, $M_{Ni} = 58{,}7$ g/mol et $F = 96\,500$ C/mol.

### Q32
> [!INDICATION]
> À la cathode a lieu une réduction : quelles espèces présentes peuvent être réduites (penser au couple du nickel et à celui de l'eau à pH = 5) ?

> [!INDICATION]
> À l'anode de platine (inerte), quelle espèce est oxydée (penser au couple $\mathrm{O_2/H_2O}$) ?

#### Solution
- **Cathode (réduction)** : $\mathrm{Ni^{2+} + 2e^- \to Ni(s)}$ ($E^\circ = -0{,}23$ V/ESH) ; parasite : $\mathrm{2H^+ + 2e^- \to H_2(g)}$.
- **Anode (oxydation)** : $\mathrm{2H_2O \to O_2(g) + 4H^+ + 4e^-}$ ($E^\circ(\mathrm{O_2/H_2O}) = 1{,}23$ V/ESH).

Bilan : $\mathrm{2Ni^{2+} + 2H_2O \to 2Ni + O_2 + 4H^+}$.

### Q33
> [!INDICATION]
> Quel pôle du générateur fournit les électrons nécessaires au dépôt ? Flécher la f.é.m. $e$ dans le sens des potentiels croissants et distinguer le courant du déplacement des électrons.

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
> [!INDICATION]
> Identifier les couples du dépôt de nickel et de l'oxydation de l'eau. Comment le pH du bain intervient-il dans la relation de Nernst pour chacun d'eux ?

#### Solution
On assimile les activités des espèces dissoutes à leurs concentrations rapportées à $1\ \mathrm{mol\,L^{-1}}$. On prend l'activité de l'eau égale à 1 et les pressions partielles des gaz égales à la pression standard. Les potentiels sont rapportés à l'électrode standard à hydrogène.

À l'anode, l'oxydation de l'eau libère quatre protons pour quatre électrons. À pH 5, la relation de Nernst appliquée au couple $\mathrm{O_2/H_2O}$ donne

$$E_{a,\mathrm{eq}} = E^\circ(\mathrm{O_2/H_2O})-0{,}06\,\mathrm{pH} = 0{,}93\ \mathrm{V}.$$

À la cathode, l'activité de $\mathrm{Ni^{2+}}$ vaut 1, donc

$$E_{c,\mathrm{eq}} = E^\circ(\mathrm{Ni^{2+}/Ni}) + \frac{0{,}06}{2}\log a(\mathrm{Ni^{2+}}) = -0{,}23\ \mathrm{V}.$$

Le seuil thermodynamique du dépôt est la différence entre ces deux potentiels d'équilibre.

$$\boxed{U_{min} = E_{a,\mathrm{eq}}-E_{c,\mathrm{eq}} = 1{,}16\ \mathrm{V}}$$

### Q35
> [!INDICATION]
> Quel élément de la cellule peut provoquer une chute de tension proportionnelle au courant, en dehors des interfaces électrode-solution ?

> [!INDICATION]
> La tension totale vaut (potentiel d'anode réel) − (potentiel de cathode réel) + chute ohmique ; les surtensions s'ajoutent algébriquement ($+0{,}6$ V à l'anode, $-0{,}1$ V à la cathode).

#### Solution
**a)** $U_r = rI$ (chute ohmique dans l'électrolyte) ; $r = 0{,}15/1{,}8 \approx 8{,}3\times10^{-2}\ \Omega$.

**b)** À $1{,}8$ A, on ajoute les surtensions aux potentiels d'équilibre de Q34. La chute ohmique s'ajoute à la différence des potentiels des électrodes.

$$\begin{aligned}
U &= (E_{a,\mathrm{eq}}+\eta_a)-(E_{c,\mathrm{eq}}+\eta_c)+U_r\\
  &= (0{,}93+0{,}60)-(-0{,}23-0{,}10)+0{,}15.
\end{aligned}$$

$$\boxed{U=2{,}01\ \mathrm{V}}$$

### Q36
> [!INDICATION]
> Convertir la durée en secondes et la charge transférée en quantité d'électrons. Quelle quantité de nickel peut-on alors déposer d'après Q32 ?

#### Solution
Chaque ion $\mathrm{Ni^{2+}}$ réduit consomme deux électrons. La charge $It$ correspond à $It/F$ moles d'électrons, donc à $It/(2F)$ moles de nickel pour un rendement de 100 %.

$$m = \frac{M_{Ni}}{2F}\,I\,t = \frac{58{,}7}{2 \times 96\,500} \times 1{,}8 \times 3600 \approx 1{,}97\ \text{g}$$

**Environ 2,0 g de nickel par heure à 1,8 A.**

### Q37
> [!INDICATION]
> Comparer la masse mesurée à celle de Q36. Quel autre couple de Q32 peut intervenir au potentiel réel de la cathode ? Tenir compte du pH.

#### Solution
La masse réelle déposée, 1,75 g, est inférieure aux 1,97 g prévus. Le **rendement faradique** vaut donc

$$\eta_F = \frac{m_{\text{mesurée}}}{m_{\text{théorique}}} \approx \frac{1{,}75}{1{,}97} \approx 89\ \%.$$

À pH 5, la relation de Nernst donne $E_{\mathrm{eq}}(\mathrm{H^+/H_2}) = -0{,}06\,\mathrm{pH} = -0{,}30$ V. Le potentiel d'équilibre du nickel, $-0{,}23$ V, est plus élevé. Le dépôt peut donc commencer avant le dégagement de dihydrogène.

En fonctionnement, la cathode atteint $E_c=E_{c,\mathrm{eq}}+\eta_c=-0{,}33$ V d'après Q35. La réduction $\mathrm{2H^+ + 2e^- \to H_2(g)}$ est alors également possible. **Une partie du courant produit du dihydrogène** au lieu de déposer du nickel.

### Q38
> [!INDICATION]
> Sur la figure 10, repérer les signes de $i$ puis parcourir la branche cathodique depuis A vers les potentiels décroissants. Comparer les potentiels d'équilibre obtenus en Q34 et Q37.

> [!INDICATION]
> Sur le palier BC, quelle réaction a atteint son courant limite ? Que devient la part du courant utile quand on s'éloigne de C vers D ?

#### Solution
**a)** Sur la figure 10, le courant est négatif sur les branches cathodiques et positif sur la branche anodique. En allant de A vers D, on rencontre d'abord la réduction dont le potentiel d'équilibre est le plus élevé dans ce bain (Q37).

- **AB** correspond au dépôt de nickel par $\mathrm{Ni^{2+}+2e^-\to Ni(s)}$.
- **CD** correspond au courant supplémentaire dû au dégagement de dihydrogène par $\mathrm{2H^++2e^-\to H_2(g)}$. Le dépôt de nickel se poursuit au courant limite du palier BC.
- **FG** correspond à l'oxydation de l'eau par $\mathrm{2H_2O\to O_2(g)+4H^++4e^-}$.

**b)** Il faut **diminuer légèrement la tension du générateur** pour ramener le point de fonctionnement de CD vers le palier BC. La valeur absolue du courant parasite diminue tandis que le courant de dépôt reste pratiquement constant. Le rendement faradique en nickel augmente.

> [!PIEGE]
> Sur CD, augmenter la tension augmente surtout le courant parasite. Une intensité totale plus élevée ne garantit donc pas un dépôt plus rapide.

## Bilan

**Méthodes à retenir** :

- **Statique des fluides + gaz parfait (Q2–Q5)** : $\mathrm{d}P/\mathrm{d}z = -\rho g$ ; à $T$ uniforme, loi barométrique $P = P_0 e^{-z/H}$ ($H = RT_0/(M g) \approx 8{,}8$ km) ; avec $T = T_0 - \lambda z$, $P = P_0(1-\lambda z/T_0)^{Mg/(R\lambda)}$. L'écart au tableau reste inférieur à 1 % jusqu'à 2 km.
- **Adiabatique et condensation (Q6–Q7)** : $T(z) = T_0(1 - z/z_2)$ avec $z_2 = \gamma R T_0/((\gamma-1)Mg) \approx 31$ km ; condensation quand la pression partielle de vapeur (fraction molaire × $P(z)$) atteint $P_{sat}(T)$, lue par interpolation dans le tableau. Ici, avec 4 % de vapeur, le seuil est déjà dépassé au sol.
- **Chute dans un fluide visqueux (Q8–Q12)** : PFD + traînée de Stokes ; poussée d'Archimède négligeable ($\rho_{air}/\rho_{eau} \ll 1$) ; $v_{lim} = 2\rho_{eau} g r^2/(9\eta)$, $\tau = 2\rho_{eau} r^2/(9\eta) \approx 1$ ms, $Re \ll 1$ ; chute de 2 km en 46 h dans le modèle sans évaporation. Sous le nuage, l'air sous-saturé favorise l'évaporation.
- **Électrostatique sphérique (Q13–Q18)** : théorème de Gauss → $E = Q/(4\pi\varepsilon_0 r^2)$ ; $V(r)$, $V_1-V_2$, $C = 4\pi\varepsilon_0 R_1R_2/(R_2-R_1) \approx \varepsilon_0 S/h \approx 0{,}06$ F.

  Par beau temps, $|Q| \approx 5\times10^5$ C, $U \approx 10^7$ V, $W \approx 10^{12}$ J ; champ de beau temps vers le sol, inversé sous l'orage.
- **La décharge et la ligne électrique (Q19–Q23)**. Le claquage entre nuage et sol sous $U \sim 4\times10^7$ V met en jeu une énergie de l'ordre de $10^{10}$ J par coup. Sur la ligne, les équations de d'Alembert donnent $v = 1/\sqrt{LC} \approx 2{,}6\times10^8$ m/s. L'onde atteint environ 260 km de chaque côté de l'impact en 1 ms.
- **Échauffement de la ligne (Q24–Q26)**. Pour un câble en almélec parcouru par $I/2$, le bilan d'énergie donne $\Delta T_{foudre}=\rho_{\mathrm{el}}\,(I/2)^2\,\Delta t/(\mu\,c_m\,\pi^2 R^4)$.
- **Prise de terre et tension de pas (Q27–Q31)**. Le courant radial impose $j = I/(2\pi r^2)$ et $V = I/(2\pi\gamma_{sol} r)$. Pour un pas radial court devant $D$, on a $U_{pas} \approx I a/(2\pi\gamma_{sol} D^2)$. Le modèle donne un seuil d'environ 110 m pour 50 kA. Les grands animaux sont les plus exposés.

  La résistance $R_{glob} = R_{m\acute{e}t} + R_{sol} \approx 48\ \Omega$ dépasse les 25 Ω fixés par le sujet. On peut augmenter le rayon extérieur ou associer des prises suffisamment éloignées en parallèle.
- **Électrolyse (Q32–Q38)**. Pour le nickelage à pH 5, le couple $\mathrm{Ni^{2+}/Ni}$ intervient à la cathode et le couple $\mathrm{O_2/H_2O}$ à l'anode. La tension minimale vaut 1,16 V. Avec les surtensions et la chute ohmique, elle atteint 2,01 V à 1,8 A.

  La loi de Faraday donne $m=M_{Ni}It/(2F)\approx 1{,}97$ g en une heure à 100 % de rendement. Le dépôt réel de 1,75 g correspond à un rendement de 89 %. Une légère baisse de tension réduit le dégagement parasite de dihydrogène (CD) tout en maintenant le courant de dépôt du palier BC.

**Pré-requis à revoir** : loi fondamentale de la statique des fluides et loi des gaz parfaits, détente adiabatique, théorème de Gauss et condensateurs, équations de d'Alembert, loi d'Ohm locale et résistances en géométrie sphérique, électrolyse (loi de Faraday, surtensions, courbes I–E).

**Questions classiques transposables** : Q3–Q4 (loi barométrique), Q9–Q10 (vitesse limite de Stokes), Q14 (condensateur sphérique), Q17 (énergie d'un condensateur), Q22–Q23 (ondes sur une ligne), Q29 (tension de pas), Q30–Q31 (résistance d'une coquille hémisphérique), Q36 (loi de Faraday), Q37 (rendement faradique).
