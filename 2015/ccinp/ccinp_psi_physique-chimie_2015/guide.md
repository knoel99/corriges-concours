# CCINP PSI — Physique-chimie 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de la filière PSI, session 2015, durée 4 h, calculatrices autorisées. Deux parties indépendantes, 38 questions au total (numérotation de l'énoncé reprise telle quelle, Q1 à Q38) :

- **Partie physique — Orage et foudre (85 % du barème), Q1–Q31**. La partie A (35 % du barème) suit la formation d'un cumulonimbus : équilibre de l'atmosphère (modèle isotherme, puis gradient de température), condensation de la vapeur d'eau, chute des gouttelettes. La partie B (50 % du barème) décrit la décharge : condensateur sphérique Terre–ionosphère, champ et énergie par beau temps, claquage nuage–sol, canal de foudre modélisé par une ligne électrique (ondes de d'Alembert), échauffement du canal, puis protection par prise de terre (tension de pas).
- **Partie chimie — Le nickelage (15 % du barème), Q32–Q38** : électrolyse d'une solution de sulfate de nickel à pH = 5 (réactions aux électrodes, tension minimale, surtensions, loi de Faraday, rendement faradique, courbes intensité–potentiel).

**Notions du programme mobilisées** : gaz parfait et statique des fluides, détente adiabatique réversible, pression de vapeur saturante, théorème de Gauss, condensateur sphérique, équations de d'Alembert sur une ligne, loi d'Ohm locale et conduction radiale, électrolyse (loi de Faraday, surtensions, courbes I–E).

**Difficulté et gestion du temps** : 4 h pour 38 questions, soit environ 6 minutes par question en moyenne — il faut avancer sans s'arrêter. Les questions de calcul direct rapportent vite : Q1, Q3–Q4, Q9–Q11, Q16–Q17, Q20–Q21, Q23, Q27–Q28, Q30–Q31, Q34–Q36. Les questions « image » (Q13, Q15, Q33, Q38a, figures non OCRisées) se traitent par la méthode et les données du texte. **Questions abordables à ne pas laisser passer** : Q2–Q4 (loi barométrique), Q9–Q10 (vitesse limite de Stokes), Q16–Q17 (ordres de grandeur du condensateur Terre), Q20–Q21 (énergie de la foudre), Q23 (célérité sur la ligne), Q29 (tension de pas), Q34–Q36 (électrolyse et loi de Faraday).

**Limite de la source** : extraction texte sans OCR ; les figures 1 à 10 sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte, la limite étant signalée dans la revue.

## Partie physique — Orage et foudre (85 % du barème)

**A — Formation et stabilité du nuage (35 % du barème).** Cette partie enchaîne un modèle d'atmosphère en équilibre mécanique (Q1–Q5), le profil de température d'une colonne d'air humide montante et la condensation (Q6–Q7), puis la chute des gouttelettes (Q8–Q12).

**Rappel de cours** : pour un fluide au repos, la statique des fluides donne $\mathrm{d}P/\mathrm{d}z = -\rho g$ ; avec la loi des gaz parfaits $P = \rho R T/M$, à $T$ uniforme on obtient la loi barométrique exponentielle, et avec un profil $T(z)$ linéaire on intègre $\mathrm{d}P/P = -(Mg/R)\,\mathrm{d}z/T(z)$. Une détente adiabatique réversible d'un gaz parfait vérifie $T^{\gamma}P^{(1-\gamma)/\gamma} = \text{const}$. La condensation intervient quand la pression partielle de vapeur atteint la pression de vapeur saturante $P_{sat}(T)$.

### Q1
> [!INDICATION]
> Quels sont les deux gaz majoritaires de l'air, et quelles sont leurs proportions molaires usuelles ?

> [!INDICATION]
> La masse molaire de l'air est la moyenne des masses molaires, pondérée par les fractions molaires.

#### Solution
Les deux principaux constituants de l'air sont le diazote $\mathrm{N_2}$ (environ 78 %) et le dioxygène $\mathrm{O_2}$ (environ 21 %), en proportions molaires.

$$\boxed{M_{air} = 0{,}78 \times 28 + 0{,}21 \times 32 \approx 28{,}6\ \text{g/mol} \approx 29\ \text{g/mol}}$$

### Q2
> [!INDICATION]
> Isoler une tranche d'air d'altitude $z$, d'épaisseur $\mathrm{d}z$ et de section $S$, et écrire la condition d'équilibre (résultante des forces de pression et du poids nulle).

#### Solution
$$P(z)S - P(z+\mathrm{d}z)S - \rho_{air}\,g\,S\,\mathrm{d}z = 0$$

$$\boxed{\frac{\mathrm{d}P}{\mathrm{d}z} = -\rho_{air}\,g}$$

> [!METHODE]
> Dès qu'un fluide est au repos, penser « loi fondamentale de la statique des fluides » : la différence de pression entre deux altitudes équilibre le poids de la tranche.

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

$$\boxed{\left.\frac{\mathrm{d}P}{\mathrm{d}z}\right|_{z=0} \approx -11{,}4\ \text{Pa/m} \approx -12\ \text{Pa/m}}$$

### Q4
> [!INDICATION]
> L'« épaisseur » du modèle exponentiel est l'altitude où la pression serait nulle par extrapolation linéaire : $H = P_0/|\mathrm{d}P/\mathrm{d}z|_0$.

#### Solution
L'échelle de hauteur vaut :

$$H = \frac{P_0}{\rho_{air}\,g} = \frac{R\,T_0}{M_{air}\,g} \approx \frac{8{,}314 \times 300}{0{,}029 \times 9{,}81} \approx 8{,}8\ \text{km}$$

**Ordre de grandeur de l'épaisseur de l'atmosphère : $10^4$ m (environ 9 km pour ce modèle).**

### Q5
> [!INDICATION]
> Avec $T(z) = T_0 - \lambda z$, reprendre l'équation de Q2 avec la loi des gaz parfaits : $\mathrm{d}P/P = -(M_{air}g/R)\,\mathrm{d}z/(T_0 - \lambda z)$, puis intégrer entre 0 et $z$.

> [!INDICATION]
> Pour la pertinence du modèle isotherme : comparer le tableau à $P_0 e^{-z/H}$ avec $H \approx 8{,}8$ km, altitude par altitude.

#### Solution
**a)** L'intégration donne :

$$\boxed{P(z) = P_0\left(1 - \frac{\lambda z}{T_0}\right)^{\frac{M_{air}\,g}{R\,\lambda}}}$$

**b)** Le tableau de l'énoncé (94 500 Pa à 0,5 km ; 79 300 Pa à 2 km ; 54 800 Pa à 5 km ; 36 700 Pa à 8 km ; 23 700 Pa à 11 km ; 14 600 Pa à 14 km) correspond à ce profil, d'exposant $M_{air} g/(R\lambda) \approx 48{,}9$. En comparant au modèle isotherme $P_{iso}(z) = P_0 e^{-z/H}$ avec $H \approx 8{,}8$ km : à 0,5 km, 94 530 Pa contre 94 500 Pa ; à 2 km, 79 850 Pa contre 79 300 Pa (écart 0,7 %) ; à 5 km, 5,66×10⁴ Pa contre 5,48×10⁴ Pa (3 %) ; à 14 km, 2,04×10⁴ Pa contre 1,46×10⁴ Pa (environ 40 %).

**Le modèle isotherme est pertinent jusqu'à environ 2 km d'altitude (P ≈ 79 kPa) ; au-delà, il faut tenir compte du gradient de température.**

> [!PIEGE]
> Ne pas conclure que le modèle isotherme est « faux » au-delà de 2 km : il reste valable localement, c'est l'extrapolation sur toute la colonne qui diverge.

### Q6
> [!INDICATION]
> Trois équations ferment le problème : équilibre mécanique, gaz parfait, et caractère adiabatique réversible de la colonne montante.

> [!INDICATION]
> La loi adiabatique $T^{\gamma}P^{(1-\gamma)/\gamma} = \text{const}$ jointe à $P = \rho RT/M$ et $\mathrm{d}P/\mathrm{d}z = -\rho g$ donne un profil linéaire en $z$. Exprimer $z_2$ avec $\gamma$, $R$, $T_0$, $M_{air}$, $g$.

#### Solution
Le système est : $\mathrm{d}P/\mathrm{d}z = -\rho g$ ; $P = \rho R T/M_{air}$ ; $T^{\gamma}P^{(1-\gamma)/\gamma} = \text{const}$. La résolution aboutit à :

$$\boxed{T(z) = T_0\left(1 - \frac{z}{z_2}\right)}$$

$$\boxed{z_2 = \frac{\gamma R T_0}{(\gamma-1) M_{air} g}}$$

Application numérique ($\gamma = 1{,}4$, $M_{air} = 29$ g/mol) :

$$z_2 \approx \frac{1{,}4 \times 8{,}314 \times 300}{0{,}4 \times 0{,}029 \times 9{,}81} \approx 3{,}1\times10^4\ \text{m} \approx 31\ \text{km}$$

### Q7
> [!INDICATION]
> Calculer $T(500\ \text{m})$ avec le profil de A.2, convertir en °C, puis interpoler linéairement le tableau de $P_{sat}$ de l'énoncé.

> [!INDICATION]
> La vapeur, bien mélangée (fraction molaire 4 %), a une pression partielle proportionnelle à la pression totale $P(z)$ de Q5a. La condensation a lieu quand cette pression partielle atteint $P_{sat}(T(z))$. Comparer les deux à 500 m.

> [!INDICATION]
> Métastabilité de la vapeur : quel nom donne-t-on à un liquide très pur refroidi sous sa température de solidification sans cristalliser ?

#### Solution
**a)** À $z = 500$ m : $T = 300 - 0{,}0007 \times 500 = 299{,}65$ K, soit environ 26,7 °C. Par interpolation entre 25 °C (3 170 Pa) et 30 °C (4 240 Pa) :

$$\boxed{P_{sat}(500\ \text{m}) \approx 3\,170 + \frac{1{,}65}{5} \times 1\,070 \approx 3{,}5\times10^3\ \text{Pa}}$$

**b)** D'après Q5a, $P(500\ \text{m}) = 10^5 \times (1 - 0{,}0007\times500/300)^{48{,}9} \approx 9{,}45\times10^4$ Pa, d'où la pression partielle de vapeur :

$$p_v(500\ \text{m}) = 0{,}04 \times 9{,}45\times10^4 \approx 3{,}8\times10^3\ \text{Pa}$$

Aux incertitudes d'interpolation du tableau près, $p_v(500\ \text{m}) \approx P_{sat}(500\ \text{m})$ : **la vapeur atteint sa pression de vapeur saturante vers $z \approx 500$ m, d'où la condensation** (formation des gouttelettes et base du nuage).

**c)** C'est la **sursaturation** de la vapeur en l'absence de germes de condensation ; pour un liquide très pur refroidi sous sa température de solidification sans cristalliser, le phénomène analogue s'appelle la **surfusion**.

**A.4 — Stabilité du nuage.** Rappel de cours : pour une gouttelette de rayon $r$ tombant dans l'air, le PFD s'écrit avec le poids et la traînée de Stokes $-6\pi\eta r v$ ; la poussée d'Archimède se compare au poids par le rapport des masses volumiques. En régime permanent, la vitesse limite s'obtient en annulant la résultante ; le temps caractéristique est $\tau = m/(6\pi\eta r)$.

### Q8
> [!INDICATION]
> Lister les trois forces (poids, poussée d'Archimède, traînée de Stokes) avec leurs expressions pour une sphère de rayon $r$.

> [!INDICATION]
> Comparer poussée d'Archimède et poids par le rapport $\rho_{air}/\rho_{eau}$.

> [!INDICATION]
> Écrire le PFD sur l'axe vertical descendant, en négligeant la poussée d'Archimède.

#### Solution
**a)** Forces sur la gouttelette (rayon $r = 0{,}01$ mm, masse $m = \frac{4}{3}\pi r^3 \rho_{eau}$) : poids $m g$ (descendant), poussée d'Archimède $\frac{4}{3}\pi r^3 \rho_{air} g$ (montant), traînée de Stokes $-6\pi\eta_{air} r v$ (opposée au mouvement).

**b)** Le rapport vaut $\rho_{air}/\rho_{eau} \approx 1{,}2\times10^{-3} \ll 1$ : **la poussée d'Archimède est négligeable**.

**c)**

$$\frac{4}{3}\pi r^3 \rho_{eau}\,\frac{\mathrm{d}v}{\mathrm{d}t} = \frac{4}{3}\pi r^3 \rho_{eau}\,g - 6\pi\eta_{air} r\,v$$

### Q9
> [!INDICATION]
> En régime permanent ($\mathrm{d}v/\mathrm{d}t = 0$), annuler la résultante de Q8c et isoler $v_{lim}$.

> [!INDICATION]
> Justifier la loi de Stokes a posteriori par le nombre de Reynolds $Re = \rho_{air} v r/\eta_{air}$.

#### Solution
En régime permanent :

$$\boxed{v_{lim} = \frac{2\,\rho_{eau}\,g\,r^2}{9\,\eta_{air}}}$$

$$v_{lim} = \frac{2 \times 1000 \times 9{,}81 \times 10^{-10}}{9 \times 1{,}8\times10^{-5}} \approx 1{,}2\times10^{-2}\ \text{m/s} \approx 1{,}2\ \text{cm/s}$$

Validité de Stokes : $Re = \rho_{air} v_{lim} r/\eta_{air} \approx 8\times10^{-3} \ll 1$.

> [!METHODE]
> Vitesse limite d'une sphère en chute dans un fluide visqueux : égaler poids (moins poussée d'Archimède) et traînée de Stokes, d'où $v_{lim} = 2(\rho_{eau}-\rho_{air}) g r^2/(9\eta)$.

### Q10
> [!INDICATION]
> Mettre l'équation de Q8c sous forme canonique $\mathrm{d}v/\mathrm{d}t = (v_{lim} - v)/\tau$ et identifier $\tau$.

#### Solution
La solution avec $v(0) = 0$ est $v(t) = v_{lim}(1 - e^{-t/\tau})$ avec :

$$\tau = \frac{m}{6\pi\eta_{air} r} = \frac{2\,\rho_{eau}\,r^2}{9\,\eta_{air}} \approx 1{,}2\times10^{-3}\ \text{s}$$

**Durée pour atteindre la vitesse limite : quelques $\tau$, ordre de grandeur $10^{-3}$ s (quelques millisecondes).**

### Q11
> [!INDICATION]
> Comparer $\tau$ (Q10) à la durée de chute : quelle approximation sur $v(t)$ est légitime ? En déduire $t_{chute} = h/v_{lim}$.

#### Solution
Comme $\tau \approx 1$ ms est négligeable devant la durée de chute, $v \approx v_{lim}$ pendant toute la chute depuis $h = 2000$ m :

$$t_{chute} = \frac{h}{v_{lim}} = \frac{2000}{1{,}2\times10^{-2}} \approx 1{,}7\times10^5\ \text{s}$$

**Soit environ 46 h (ordre $10^5$ s, près de deux jours).**

> [!PIEGE]
> Ne pas intégrer naïvement $h = \int v\,\mathrm{d}t$ sans remarquer que le régime transitoire dure 1 ms : la vitesse limite est atteinte quasiment instantanément à l'échelle de la chute.

### Q12
> [!INDICATION]
> Une gouttelette mettrait ~46 h pour tomber de 2 km : pourtant le nuage garde une base nette. Quel changement d'état, endothermique, subissent les gouttelettes dans l'air sous la base du nuage ?

#### Solution
C'est **l'évaporation des gouttelettes dans l'air sous-saturé sous la base du nuage** (vaporisation endothermique, chaleur latente de vaporisation absorbée) : les gouttelettes s'évaporent avant d'atteindre le sol, ce qui maintient la base du nuage nette même sans courants ascendants suffisants. La sursaturation métastable (Q7c) y contribue aussi.

**B — La foudre (50 % du barème).** La Terre (rayon $R_T = 6370$ km, conducteur, chargée négativement) et l'ionosphère (coquille conductrice à ~80 km) forment un condensateur sphérique d'air ($\varepsilon \approx \varepsilon_0$). Par beau temps, le champ au sol vaut 100–120 V/m vers le sol et un faible courant de fuite décharge le condensateur. Sous un cumulonimbus (base vers 2 km, sommet vers 15 km, base chargée négativement), le champ nuage–sol peut atteindre 20 kV/m et provoque le claquage.

**Rappel de cours** : théorème de Gauss sur une sphère pour une distribution à symétrie sphérique ; capacité d'un condensateur sphérique $C = 4\pi\varepsilon_0 R_1R_2/(R_2-R_1)$, approchée par $\varepsilon_0 S/e$ quand l'épaisseur $e$ est petite devant les rayons ; énergie d'un condensateur $W = \frac{1}{2}CU^2$. Pour une ligne électrique idéale (inductance linéique $L$, capacité linéique $C$), les équations couplées mènent aux équations de d'Alembert et à la célérité $v = 1/\sqrt{LC}$.

**B.1 — Condensateur sphérique.**

### Q13
> [!INDICATION]
> Quelles sont les invariances et symétries de la distribution de charges ? En déduire la direction et la dépendance en $r$ du champ.

> [!INDICATION]
> Appliquer le théorème de Gauss à une sphère de rayon $r$ comprise entre les armatures : quelle charge est entourée ?

#### Solution
Par invariance par rotation autour de $O$ et symétrie sphérique, $\vec{E} = E(r)\,\vec{u_r}$. Le théorème de Gauss sur la sphère de rayon $r$ ($R_1 \leq r \leq R_2$), qui n'entoure que la charge intérieure $Q$, donne :

$$E(r)\,4\pi r^2 = \frac{Q}{\varepsilon_0}$$

$$\boxed{\vec{E}(r) = \frac{Q}{4\pi\varepsilon_0 r^2}\,\vec{u_r}}$$

> [!PIEGE]
> La charge $-Q$ de l'armature externe ne contributes pas au champ entre les armatures (théorème de Gauss : seules comptent les charges intérieures à la surface de Gauss).

### Q14
> [!INDICATION]
> Relier $E$ et $V$ par $E = -\mathrm{d}V/\mathrm{d}r$ ; intégrer de $R_1$ à $r$ avec la convention $V(R_1) = 0$.

> [!INDICATION]
> La capacité se définit par $C = Q/(V_1 - V_2)$.

#### Solution
**a)** Avec $V(R_1) = 0$ :

$$\boxed{V(r) = \frac{Q}{4\pi\varepsilon_0}\left(\frac{1}{r} - \frac{1}{R_1}\right)}$$

**b)**

$$\boxed{V_1 - V_2 = \frac{Q}{4\pi\varepsilon_0}\left(\frac{1}{R_1} - \frac{1}{R_2}\right)}$$

**c)**

$$\boxed{C = \frac{4\pi\varepsilon_0 R_1 R_2}{R_2 - R_1}}$$

**B.2 — Analyse du préambule.**

### Q15
> [!INDICATION]
> Si le diélectrique fuit, dans quelle direction va le courant de fuite ? Quelle est la géométrie des lignes de courant ?

#### Solution
Les **lignes de courant sont radiales**, dirigées de la sphère interne vers la coquille externe si $Q > 0$ (et en sens inverse si $Q < 0$), avec $j(r) \propto 1/r^2$. (Schéma décrit en texte ; la figure 5 est une image non OCRisée.)

### Q16
> [!INDICATION]
> L'épaisseur $h = R_2 - R_1$ (~80 km) est très petite devant $R_1$ : quel modèle de condensateur retrouve-t-on, avec $C = \varepsilon_0 S/e$ et $S = 4\pi R_1^2$ ?

#### Solution

$$C \approx \frac{\varepsilon_0 S}{h} = \frac{4\pi\varepsilon_0 R_1^2}{h}$$

$$C \approx \frac{4\pi \times 8{,}85\times10^{-12} \times (6{,}37\times10^6)^2}{8\times10^4} \approx 5{,}6\times10^{-2}\ \text{F}$$

**Soit $C \approx 0{,}06$ F.**

### Q17
> [!INDICATION]
> Le champ de beau temps au sol (100–120 V/m) fixe $|Q|$ via $E(R_1) = |Q|/(4\pi\varepsilon_0 R_1^2)$ ; la tension $U$ se déduit de Q14b (ou vaut environ $E(R_1)\,h$).

> [!INDICATION]
> L'énergie stockée est $W = \frac{1}{2}CU^2 = \frac{1}{2}|Q|U$. Donner seulement un ordre de grandeur.

#### Solution
$$|Q| = 4\pi\varepsilon_0 R_1^2 E(R_1) \approx 5{,}0\times10^5\ \text{C}$$

$$U \approx E(R_1)\,h \approx 110 \times 8\times10^4 \approx 9\times10^6\ \text{V} \quad (\text{ordre } 10^7\ \text{V})$$

$$W \approx \frac{1}{2} \times 5{,}6\times10^{-2} \times (9\times10^6)^2 \approx 2\times10^{12}\ \text{J}$$

**Ordre de grandeur de l'énergie stockée en permanence : $10^{12}$ J.**

### Q18
> [!INDICATION]
> Par beau temps, la Terre est chargée négativement : quel est le sens du champ au sol ? Sous le nuage, la base est chargée négativement : quel est alors le sens du champ entre base et sol ?

#### Solution
Par beau temps, le champ au sol est dirigé **vers le sol**. Sous un nuage d'orage de base négative, le champ entre la base et le sol est dirigé **vers le haut** : **en sens opposé** au champ de beau temps ; il peut atteindre environ 20 kV/m au sol.

### Q19
> [!INDICATION]
> Où se situe le claquage qui produit la foudre nuage–sol : dans le nuage ou dans l'air entre nuage et sol ?

> [!INDICATION]
> Un coup de foudre peut aussi être amorcé au sol : dans quel sens se propage alors le traceur ?

#### Solution
**a)** Non : la foudre nuage–sol correspond au **claquage de l'air entre la base du nuage et le sol** (gap externe).

**b)** Non : il existe aussi des **coups de foudre ascendants**, amorcés au sol (structures élevées, objets pointus).

### Q20
> [!INDICATION]
> La tension entre nuage et sol s'estime par $U \approx E_{crit} \times d$, avec $E_{crit} \approx 20$ kV/m et $d \approx 2$ km (base du nuage).

#### Solution
$$U \approx E_{crit}\,d = 2\times10^4 \times 2\times10^3 = 4\times10^7\ \text{V}$$

**Ordre de grandeur : quelques dizaines de MV ($10^7$–$10^8$ V).**

### Q21
> [!INDICATION]
> L'énergie d'un coup de foudre s'estime par $W = U I \Delta t$. L'ordre de grandeur suffit.

> [!INDICATION]
> Pour la récupération : penser puissance ($UI$), durée (~10 ms), fréquence et prévisibilité des coups.

#### Solution
$$W = U\,I\,\Delta t \approx 4\times10^7 \times 5\times10^4 \times 10^{-2} = 2\times10^{10}\ \text{J}$$

**Ordre $10^{10}$ J. La récupération n'est pas judicieuse** : puissance $UI \approx 2\times10^{12}$ W en quelques millisecondes, événement rare et imprévisible, puissance non stockable en pratique.

**B.3 — Coup de foudre sur une ligne électrique.** Rappel de cours : une ligne idéale (inductance linéique $L$, capacité linéique $C$) est décrite par $\partial V/\partial x = -L\,\partial I/\partial t$ et $\partial I/\partial x = -C\,\partial V/\partial t$, d'où les équations de d'Alembert et la célérité $v = 1/\sqrt{LC}$. En bout de ligne en court-circuit ($V = 0$), l'onde se réfléchit totalement.

### Q22
> [!INDICATION]
> Sur une tranche $[x, x+\mathrm{d}x]$ : loi des mailles avec la f.e.m. d'induction $-L\,\mathrm{d}x\,\partial I/\partial t$ ; loi des nœuds avec le courant dérivé dans la capacité $C\,\mathrm{d}x\,\partial V/\partial t$.

> [!INDICATION]
> Dériver chaque équation par l'autre variable et combiner pour obtenir une équation de d'Alembert sur $V$, puis sur $I$.

#### Solution
**a)** Loi des mailles : $\dfrac{\partial V}{\partial x} = -L\,\dfrac{\partial I}{\partial t}$ ; loi des nœuds : $\dfrac{\partial I}{\partial x} = -C\,\dfrac{\partial V}{\partial t}$.

**b)**

$$\boxed{\frac{\partial^2 V}{\partial x^2} = L C\,\frac{\partial^2 V}{\partial t^2}}$$

$$\boxed{\frac{\partial^2 I}{\partial x^2} = L C\,\frac{\partial^2 I}{\partial t^2}}$$

$V$ et $I$ se propagent à la célérité $v = 1/\sqrt{LC}$.

### Q23
> [!INDICATION]
> Convertir $L = 1{,}5$ mH/km et $C = 10$ nF/km en unités SI (H/m et F/m) avant d'appliquer $v = 1/\sqrt{LC}$.

> [!INDICATION]
> Au sol, la ligne est en court-circuit : que vaut le coefficient de réflexion en tension ? Dans quel sens repart l'onde réfléchie, et quelle distance parcourt-elle en $\Delta t = 1$ ms ?

#### Solution
**a)** $L = 1{,}5\times10^{-6}$ H/m, $C = 10^{-11}$ F/m :

$$v = \frac{1}{\sqrt{LC}} = \frac{1}{\sqrt{1{,}5\times10^{-17}}} \approx 2{,}6\times10^8\ \text{m/s} \quad (\approx 0{,}86\,c_0)$$

**b)** Au sol ($V = 0$, court-circuit), l'onde incidente se réfléchit totalement (coefficient $-1$ en tension) et l'onde réfléchie repart vers le nuage à la célérité $v$ ; en $\Delta t$ elle parcourt $d = v\,\Delta t$.

**c)** $d = 2{,}6\times10^8 \times 10^{-3} = 2{,}6\times10^5$ m : **environ 260 km 1 ms après l'impact.**

> [!PIEGE]
> Oublier la conversion km → m dans $L$ et $C$ fait perdre un facteur $10^3$ sur chaque grandeur linéique, donc $\sqrt{10^6} = 10^3$ sur la célérité.

**B.4 — Protection contre la foudre et prise de terre.** Rappel de cours : loi d'Ohm locale $\vec{j} = \gamma\vec{E}$ ; pour un courant radial dans un demi-espace, $j(r) = I/(2\pi r^2)$ et $V(r) = I/(2\pi\gamma r)$ ; la résistance d'une coquille hémisphérique élémentaire est $\mathrm{d}R = \mathrm{d}r/(\gamma\,2\pi r^2)$.

### Q24
> [!INDICATION]
> Modéliser le canal comme un cylindre d'air de rayon $R$ ; supposer que toute l'énergie Joule chauffe ce cylindre à volume constant.

#### Solution
**Modèle proposé** : canal de foudre = **cylindre d'air ionisé de rayon $R = 3$ cm** et de longueur $\ell \approx 2$ km ; l'énergie Joule dissipée pendant $\Delta t = 10$ ms chauffe ce cylindre à volume constant (pertes négligées) ; air = gaz parfait ($\rho_{air}$, $c_v$).

### Q25
> [!INDICATION]
> Lister ce dont on a besoin pour écrire un bilan d'énergie sur le canal : courant, durée, rayon, longueur ou champ, masse volumique, capacité thermique, et l'inconnue $\Delta T_{foudre}$ — avec les unités.

#### Solution
$I$ (A), $\Delta t$ (s), $R$ (m), $\ell$ (m) ou $E = U/\ell$ (V/m), $\rho_{air}$ (kg·m⁻³), $c_v = \frac{5}{2}R/M_{air}$ (J·kg⁻¹·K⁻¹), $\Delta T_{foudre}$ (K).

### Q26
> [!INDICATION]
> Bilan d'énergie sur une tranche $\mathrm{d}x$ : énergie Joule par unité de longueur $= E I \Delta t$ ; énergie reçue par l'air $= \rho_{air}\pi R^2 c_v \Delta T_{foudre}$ par unité de longueur.

#### Solution
$$\rho_{air}\,\pi R^2\,c_v\,\Delta T_{foudre} = E\,I\,\Delta t$$

$$\boxed{\Delta T_{foudre} = \frac{E\,I\,\Delta t}{\rho_{air}\,\pi R^2\,c_v}}$$

Application numérique : $E I \Delta t = 5\times10^6$ J/m ; $\rho_{air}\pi R^2 \approx 3{,}4\times10^{-3}$ kg/m ; $c_v \approx 717$ J·kg⁻¹·K⁻¹ :

$$\Delta T_{foudre} \approx \frac{5\times10^6}{3{,}4\times10^{-3} \times 717} \approx 2\times10^6\ \text{K}$$

**Ordre de grandeur : $\Delta T_{foudre} \sim 10^6$ K.**

### Q27
> [!INDICATION]
> Rappeler l'unité d'une densité de courant (loi d'Ohm locale $\vec{j} = \gamma\vec{E}$).

> [!INDICATION]
> Le courant $I$ traverse l'hémisphère de rayon $r$ : écrire $I = j(r) \times \text{surface}$ avec la surface d'un hémisphère.

#### Solution
**a)** $j(r)$ s'exprime en **A·m⁻²**.

**b)** $I = 2\pi r^2\,j(r)$ :

$$\boxed{j(r) = \frac{I}{2\pi r^2}}$$

### Q28
> [!INDICATION]
> Loi d'Ohm locale dans le sol : $\vec{E} = \vec{j}/\gamma_{sol}$.

> [!INDICATION]
> Intégrer $E = -\mathrm{d}V/\mathrm{d}r$ de $r$ à l'infini avec $V(\infty) = 0$.

#### Solution
**a)**

$$\boxed{E(r) = \frac{I}{2\pi\gamma_{sol} r^2}}$$

**b)**

$$\boxed{V(r) = \frac{I}{2\pi\gamma_{sol} r}}$$

> [!METHODE]
> Pour un courant radial injecté en un point d'un demi-espace conducteur, retenir $j = I/(2\pi r^2)$ et $V = I/(2\pi\gamma r)$ : la résistance du sol entre $r$ et l'infini vaut $1/(2\pi\gamma r)$.

### Q29
> [!INDICATION]
> La tension de pas est $U_{pas} = V(D) - V(D+a)$ ; le courant dans le corps vaut $I_h = U_{pas}/R_h$. Écrire la condition de sécurité $I_h \leq I_{max}$.

> [!INDICATION]
> Si $D \gg a$, linéariser : $U_{pas} \approx |\mathrm{d}V/\mathrm{d}r|\,a$ en $r = D$.

> [!INDICATION]
> La distance de danger $D$ croît avec $\sqrt{a}$ : quels animaux ont la plus grande enjambée $a$ ?

#### Solution
**a)** $U_{pas} = \frac{I}{2\pi\gamma_{sol}}\frac{a}{D(D+a)}$ et $I_h = U_{pas}/R_h \leq I_{max}$ :

$$\frac{I\,a}{2\pi\gamma_{sol} R_h D(D+a)} \leq I_{max}$$

**b)** Si $D \gg a$ : $U_{pas} \approx \frac{I a}{2\pi\gamma_{sol} D^2}$, d'où à la limite :

$$\boxed{D = \sqrt{\frac{I\,a}{2\pi\gamma_{sol} R_h I_{max}}}}$$

**c)** $D = \sqrt{\frac{5\times10^4 \times 1}{2\pi \times 10^{-2} \times 2{,}5\times10^3 \times 2{,}5\times10^{-2}}} \approx 1{,}1\times10^2$ m.

**d)** Ce sont plutôt **les grands animaux (vache, cheval)** : $U_{pas} \propto a$ et $D \propto \sqrt{a}$, et leur enjambée (~1 m) est bien plus grande que celle d'un petit animal (quelques cm).

### Q30
> [!INDICATION]
> Une coquille hémisphérique d'épaisseur $\mathrm{d}r$ a pour section $2\pi r^2$ : écrire sa résistance élémentaire avec la loi de résistance $R = \rho L/S = \mathrm{d}r/(\gamma S)$.

> [!INDICATION]
> Intégrer de $R_{int}$ à $R_{ext}$.

#### Solution
**a)**

$$\boxed{\mathrm{d}R = \frac{\mathrm{d}r}{2\pi\gamma r^2}}$$

**b)**

$$\boxed{R_c = \frac{1}{2\pi\gamma}\left(\frac{1}{R_{int}} - \frac{1}{R_{ext}}\right)}$$

Application numérique : $R_c = \frac{1}{2\pi \times 6}(100 - 2{,}86) \approx 2{,}6\ \Omega$.

### Q31
> [!INDICATION]
> La prise de terre = coquille métallique en série avec le sol au-delà de $R_b$ : écrire $R_{glob}$ comme la somme des deux résistances (Q30 avec $\gamma_{m\acute{e}t}$, et résistance du sol de $R_b$ à l'infini avec $\gamma_{sol}$).

> [!INDICATION]
> La norme impose $R_{glob} < 25\ \Omega$ : si ce n'est pas le cas, que peut-on faire (parallèle, taille de l'électrode, conductivité du sol) ?

#### Solution
**a)**

$$\boxed{R_{glob} = \frac{1}{2\pi\gamma_{m\acute{e}t}}\left(\frac{1}{R_a} - \frac{1}{R_b}\right) + \frac{1}{2\pi\gamma_{sol} R_b}}$$

**b)** $R_{m\acute{e}t} \approx 2{,}6\ \Omega$, $R_{sol} \approx 45{,}5\ \Omega$ :

$$\boxed{R_{glob} \approx 48\ \Omega}$$

**c)** $48\ \Omega > 25\ \Omega$ : **la norme n'est pas respectée**. Remédier : plusieurs prises de terre en parallèle (résistance divisée par leur nombre), électrode plus grosse ou plus profonde (augmenter $R_b$), ou sol plus conducteur (arrosage, sels), pour obtenir $R_{glob} < 25\ \Omega$.

> [!PIEGE]
> La résistance du sol domine ici ($45{,}5\ \Omega$ contre $2{,}6\ \Omega$ pour le métal) : c'est sur le sol (ou sur le nombre d'électrodes en parallèle) qu'il faut agir, pas sur l'épaisseur de la coquille métallique.

## Partie chimie — Le nickelage (15 % du barème)

Cette partie étudie l'électrolyse d'une solution de sulfate de nickel ($\mathrm{Ni^{2+}, SO_4^{2-}}$, $c = 1$ mol/L, pH = 5) : la pièce à revêtir est la cathode, l'anode est en platine (inattaquable), et un générateur de f.é.m. $E$ alimente la cellule.

**Rappel de cours** : dans une électrolyse, l'anode est reliée à la borne + du générateur (oxydation) et la cathode à la borne − (réduction) ; le courant conventionnel circule de + vers − dans le circuit extérieur. La tension minimale à imposer vaut la différence des potentiels d'équilibre $E_{\acute{e}q}(anode) - E_{\acute{e}q}(cathode)$ ; en pratique s'y ajoutent les surtensions cinétiques $\eta$ et la chute ohmique $rI$. Loi de Faraday : $m = M I t/(nF)$ ; le rendement faradique mesure la part du courant effectivement utilisée par la réaction visée. Données : $E^\circ(\mathrm{H^+/H_2}) = 0$ V/ESH, $E^\circ(\mathrm{O_2/H_2O}) = 1{,}23$ V/ESH, $E^\circ(\mathrm{Ni^{2+}/Ni}) = -0{,}23$ V/ESH, $\frac{RT}{F}\ln x \approx 0{,}06\log x$, $M_{Ni} = 58{,}7$ g/mol, $F = 96\,500$ C/mol.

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
> Dans une électrolyse, la borne + du générateur va à l'anode et la borne − à la cathode. Préciser le sens du courant conventionnel dans les fils et dans la solution, et celui des électrons dans les fils.

#### Solution
Schéma (décrit en texte ; la figure 9 est une image non OCRisée) :

```
   borne + du générateur (E, r) ──► ANODE (platine) ──┐
                                                       │  solution de NiSO4 (c = 1 mol/L, pH = 5)
   borne − du générateur ◄── CATHODE (pièce à nickeler) ┘
        └────── courant conventionnel I ───────────────┘  (anode → solution → cathode)
```

Les **électrons** vont de la borne − vers la cathode (captés par $\mathrm{Ni^{2+}}$) et de l'anode vers la borne +. Dans la solution, $\mathrm{Ni^{2+}}$ et $\mathrm{H^+}$ migrent vers la cathode, $\mathrm{SO_4^{2-}}$ vers l'anode.

### Q34
> [!INDICATION]
> Condition thermodynamique : la tension imposée doit dépasser la f.c.e.m. de la cellule, différence des potentiels d'équilibre des électrodes. Quels couples utiliser ?

#### Solution
$$\boxed{U_{min} = E^\circ(\mathrm{O_2/H_2O}) - E^\circ(\mathrm{Ni^{2+}/Ni}) = 1{,}23 - (-0{,}23) = 1{,}46\ \text{V}}$$

### Q35
> [!INDICATION]
> $U_r$ n'est ni une surtension anodique ni cathodique : c'est la chute ohmique $rI$ dans la solution. Exprimer $r$.

> [!INDICATION]
> La tension totale vaut (potentiel d'anode réel) − (potentiel de cathode réel) + chute ohmique ; les surtensions s'ajoutent algébriquement ($+0{,}6$ V à l'anode, $-0{,}1$ V à la cathode).

#### Solution
**a)** $U_r = rI$ (chute ohmique dans l'électrolyte) ; $r = 0{,}15/1{,}8 \approx 8{,}3\times10^{-2}\ \Omega$.

**b)**

$$U = (1{,}23 + 0{,}6) - (-0{,}23 - 0{,}1) + 0{,}15 = 2{,}31\ \text{V}$$

$$\boxed{U \approx 2{,}3\ \text{V}}$$

### Q36
> [!INDICATION]
> Loi de Faraday : $m = M I t/(nF)$ avec $n = 2$ électrons pour $\mathrm{Ni^{2+} + 2e^- \to Ni}$.

#### Solution
$$m = \frac{M_{Ni}}{2F}\,I\,t = \frac{58{,}7}{2 \times 96\,500} \times 1{,}8 \times 3600 \approx 1{,}97\ \text{g}$$

**Environ 2,0 g de nickel par heure à 1,8 A.**

### Q37
> [!INDICATION]
> Comparer 1,75 g à la masse de Q36 : quel rendement faradique ? Quelle réaction parasite, favorisée thermodynamiquement ($E^\circ(\mathrm{H^+/H_2}) > E^\circ(\mathrm{Ni^{2+}/Ni})$), consomme une partie du courant à la cathode ?

#### Solution
Rendement faradique $\approx 1{,}75/1{,}97 \approx 89\ \%$ : la différence vient du **dégagement parasite de $\mathrm{H_2}$ à la cathode** ($\mathrm{2H^+ + 2e^- \to H_2}$), thermodynamiquement favorisé puisque $E^\circ(\mathrm{H^+/H_2}) = 0$ V $> E^\circ(\mathrm{Ni^{2+}/Ni}) = -0{,}23$ V.

### Q38
> [!INDICATION]
> Sur une courbe I–E, une branche avec $I > 0$ est anodique (oxydation), avec $I < 0$ cathodique (réduction). Quelles demi-équations obtient-on ici ? Le couple $\mathrm{H^+/H_2}$ à pH = 5 vaut environ $-0{,}06 \times 5 = -0{,}30$ V.

> [!INDICATION]
> Pour augmenter le rendement en nickel, faut-il augmenter ou diminuer la tension du générateur (et donc la surtension cathodique) ?

#### Solution
**a)** La figure 10 (image non OCRisée) montre trois branches : la branche **anodique** ($I > 0$) = oxydation de l'eau $\mathrm{2H_2O \to O_2 + 4H^+ + 4e^-}$ ; les deux branches **cathodiques** ($I < 0$) = $\mathrm{Ni^{2+} + 2e^- \to Ni}$ et $\mathrm{2H^+ + 2e^- \to H_2}$, la vague la moins négative correspondant au dépôt de Ni ($-0{,}23$ V) et la plus négative au $\mathrm{H_2}$ ($\approx -0{,}30$ V à pH 5, à surtensions près).

**b)** Il faut **diminuer la tension délivrée** (en restant au-dessus de ~1,46 V + chutes) : on diminue la surtension cathodique, donc la part du courant consacrée à $\mathrm{H_2}$, et le rendement faradique en nickel augmente.

> [!PIEGE]
> Augmenter la tension augmente le courant total, mais surtout le courant parasite de $\mathrm{H_2}$ : le rendement en nickel diminue. Le rendement ne se règle pas « en montant la tension ».

## Bilan

**Méthodes à retenir** :

- **Statique des fluides + gaz parfait (Q2–Q5)** : $\mathrm{d}P/\mathrm{d}z = -\rho g$ ; à $T$ uniforme, loi barométrique $P = P_0 e^{-z/H}$ ($H = RT_0/(M g) \approx 8{,}8$ km) ; avec $T = T_0 - \lambda z$, $P = P_0(1-\lambda z/T_0)^{Mg/(R\lambda)}$. Le modèle isotherme suffit jusqu'à ~2 km.
- **Adiabatique et condensation (Q6–Q7)** : $T(z) = T_0(1 - z/z_2)$ avec $z_2 = \gamma R T_0/((\gamma-1)Mg) \approx 31$ km ; condensation quand la pression partielle de vapeur (fraction molaire × $P(z)$) atteint $P_{sat}(T)$, lue par interpolation dans le tableau.
- **Chute dans un fluide visqueux (Q8–Q12)** : PFD + traînée de Stokes ; poussée d'Archimède négligeable ($\rho_{air}/\rho_{eau} \ll 1$) ; $v_{lim} = 2\rho_{eau} g r^2/(9\eta)$, $\tau = 2\rho_{eau} r^2/(9\eta) \approx 1$ ms, $Re \ll 1$ ; chute de 2 km ≈ 46 h → évaporation sous le nuage.
- **Électrostatique sphérique (Q13–Q17)** : théorème de Gauss → $E = Q/(4\pi\varepsilon_0 r^2)$ ; $V(r)$, $V_1-V_2$, $C = 4\pi\varepsilon_0 R_1R_2/(R_2-R_1) \approx \varepsilon_0 S/h \approx 0{,}06$ F ; $|Q| \approx 5\times10^5$ C, $U \approx 10^7$ V, $W \approx 10^{12}$ J ; champ de beau temps vers le sol, inversé sous l'orage.
- **Ligne électrique et foudre (Q19–Q23)** : claquage du gap nuage–sol ($U \sim 4\times10^7$ V), $W \sim 10^{10}$ J par coup (non récupérable) ; équations de d'Alembert, $v = 1/\sqrt{LC} \approx 2{,}6\times10^8$ m/s, réflexion totale au sol, ~260 km en 1 ms.
- **Échauffement du canal (Q24–Q26)** : $\Delta T_{foudre} = E I \Delta t/(\rho_{air}\pi R^2 c_v) \sim 10^6$ K (ordre de grandeur, modèle sans pertes).
- **Prise de terre et tension de pas (Q27–Q31)** : $j = I/(2\pi r^2)$, $V = I/(2\pi\gamma_{sol} r)$, $U_{pas} \approx I a/(2\pi\gamma_{sol} D^2)$, $D \approx 110$ m pour $I = 50$ kA (grands animaux les plus exposés) ; $R_{glob} = R_{m\acute{e}t} + R_{sol} \approx 48\ \Omega > 25\ \Omega$ → non conforme, remédier par électrodes en parallèle / sol plus conducteur.
- **Électrolyse (Q32–Q38)** : cathode $\mathrm{Ni^{2+}/Ni}$, anode $\mathrm{O_2/H_2O}$ ; $U_{min} = 1{,}46$ V, $U \approx 2{,}3$ V ; loi de Faraday $m = M I t/(2F) \approx 2{,}0$ g/h ; rendement réel ~89 % (parasite $\mathrm{H_2}$) ; courbes I–E : $\mathrm{O_2}$ en anodique, Ni et $\mathrm{H_2}$ en cathodique ; diminuer la tension améliore le rendement.

**Pré-requis à revoir** : loi fondamentale de la statique des fluides et loi des gaz parfaits, détente adiabatique, théorème de Gauss et condensateurs, équations de d'Alembert, loi d'Ohm locale et résistances en géométrie sphérique, électrolyse (loi de Faraday, surtensions, courbes I–E).

**Questions classiques transposables** : Q3–Q4 (loi barométrique), Q9–Q10 (vitesse limite de Stokes), Q14 (condensateur sphérique), Q17 (énergie d'un condensateur), Q22–Q23 (ondes sur une ligne), Q29 (tension de pas), Q30–Q31 (résistance d'une coquille hémisphérique), Q36 (loi de Faraday), Q37 (rendement faradique).

**Limites** : les questions appuyées sur des figures non OCRisées (Q13, Q15, Q33, Q38a) ont été traitées par la méthode et les valeurs déduites du texte ; la valeur de $\lambda$ est utilisée telle qu'extraite (0,0007 K/m) et la comparaison de Q7b dépend de l'interpolation du tableau de $P_{sat}$ — voir la revue pour le détail.


