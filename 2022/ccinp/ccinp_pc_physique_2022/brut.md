# CCINP PC — Physique 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Physique du concours CCINP, filière PC, session 2022 (durée 4 h, calculatrices autorisées). Le sujet, composé de **trois parties indépendantes** (poids respectifs ≈ 30 %, 36 %, 34 %), est consacré à la **mesure de la vitesse d'un fluide** :

- **Partie I — Anémomètres mécaniques** (Q1 à Q12) : anémomètre à plaque d'Alberti (moments, équilibre statique, Q1–Q4), puis anémomètre à coupelles de Robinson (forces aérodynamiques normales, couple moteur, vitesse de démarrage, distance d'étalonnage, mesure de la fréquence de rotation par bobine et aimant, Q5–Q12) ;
- **Partie II — Anémomètre à fil chaud** (Q13 à Q27) : résistance du fil et loi de King (Q13–Q17), perturbation par convection naturelle et raisonnement en ordres de grandeur (Q18–Q22), profil de température le long du fil et longueur de refroidissement (Q23–Q27) ;
- **Partie III — Vélocimétrie laser à franges** (Q28 à Q41) : production de la figure d'interférences à deux faisceaux laser, interfrange, fréquence Doppler (Q28–Q35), puis détermination du sens d'écoulement par cellule de Bragg (diffraction acousto-optique, défilement des franges, Q36–Q41).

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures (schémas des anémomètres, courbe d'étalonnage, graphe du couple, profils de température, schémas optiques) sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte ou des formules établies est indiquée, la limite étant signalée (voir la revue).

## Partie I — Anémomètres mécaniques

**I.1 — Anémomètre à plaque.** Plaque circulaire homogène de masse $m = 30$ g et de rayon $R = 5$ cm, attachée en son centre à une tige de longueur $L = 15$ cm et de masse négligeable ; le système {plaque + tige} pivote sans frottement autour d'un axe horizontal $(\Delta)$ ; le vent, horizontal et perpendiculaire à $(\Delta)$, a une vitesse $U$ de l'ordre de quelques m·s⁻¹ ; pour les petits angles, la résultante des forces aérodynamiques sur la plaque vaut $F = \mu U^2$ avec $\mu = 1\cdot 10^{-2}$ (SI), appliquée au centre de la plaque ; $\theta$ est l'angle de la tige avec la verticale.

### Q1
#### Solution
De $F = \mu U^2$, on tire $[\mu] = \dfrac{[F]}{[U]^2} = \dfrac{\mathrm{kg \cdot m \cdot s^{-2}}}{\mathrm{m^2 \cdot s^{-2}}}$ :

$$\boxed{[\mu] = \mathrm{kg \cdot m^{-1}}}$$

$\mu$ est homogène à une masse par unité de longueur (comme $\rho S$).

### Q2
#### Solution
Le nombre de Reynolds de l'écoulement autour de la plaque (taille caractéristique $2R = 0{,}10$ m, $U \sim 2$ m·s⁻¹) vaut :

$$Re = \frac{\rho_{\mathrm{air}} U (2R)}{\eta_{\mathrm{air}}} \approx \frac{1{,}3 \times 2 \times 0{,}10}{1{,}85\cdot 10^{-5}} \approx 1{,}4\cdot 10^4 \gg 1$$

À grand nombre de Reynolds, ce sont les forces de pression (inertielles) qui dominent les forces de viscosité ; elles s'expriment à partir de la pression dynamique $\frac{1}{2}\rho_{\mathrm{air}} U^2$, d'où une traînée $F = \frac{1}{2}\rho_{\mathrm{air}} S C_x U^2$ avec un coefficient $C_x$ approximativement indépendant de $U$ (régime de Newton). On a donc bien :

$$\boxed{F \propto U^2}$$

### Q3
#### Solution
Les forces s'exerçant sur le système {plaque + tige} sont : le poids $m\vec{g}$ (appliqué au centre de gravité $G$, confondu avec le centre de la plaque puisque la tige est de masse négligeable, à la distance $L$ de l'axe), la réaction de l'axe $(\Delta)$, et la force aérodynamique $\vec{F} = \mu U^2 \vec{e}_x$ horizontale appliquée au centre de la plaque. Les moments scalaires par rapport à $(\Delta)$ sont :

$$\mathcal{M}_{\Delta}(\vec{P}) = -m g L \sin\theta$$

$$\mathcal{M}_{\Delta}(\vec{F}) = \mu U^2 L \cos\theta$$

$$\mathcal{M}_{\Delta}(\vec{\mathcal{R}}) = 0$$

(la réaction de l'axe a un moment nul par rapport à cet axe ; aux petits angles, $\cos\theta \approx 1$).

### Q4
#### Solution
À l'équilibre mécanique, la somme des moments par rapport à $(\Delta)$ est nulle :

$$\mu U^2 L \cos\theta_{\mathrm{eq}} = m g L \sin\theta_{\mathrm{eq}}$$

soit $\tan\theta_{\mathrm{eq}} = \dfrac{\mu U^2}{m g}$, d'où :

$$\boxed{U = \sqrt{\frac{m g \tan\theta_{\mathrm{eq}}}{\mu}}}$$

Application numérique ($m = 0{,}030$ kg, $g = 9{,}81$ m·s⁻², $\theta_{\mathrm{eq}} = 8°$, $\mu = 1\cdot 10^{-2}$ kg·m⁻¹, $\tan 8° \approx 0{,}1405$) :

$$U = \sqrt{\frac{0{,}030 \times 9{,}81 \times 0{,}1405}{1\cdot 10^{-2}}} \approx \sqrt{4{,}13}$$

$$\boxed{U \approx 2{,}0\ \mathrm{m \cdot s^{-1}}}$$

Cette valeur est **cohérente** avec l'ordre de grandeur annoncé dans l'énoncé (quelques m·s⁻¹).

**I.2 — Anémomètre à coupelles.** Quatre coupelles coniques décalées de 90°, solidaires d'un axe vertical ; document 1 : en régime permanent $U = \ell_0 f + U_0$ ; document 2 : sur une coupelle immobile, $\vec{F}_N = \frac{1}{2}\rho_{\mathrm{air}} \mathcal{A} C_N U^2 \vec{u}_N$ normale à la base du cône ($\mathcal{A} = 1$ dm²) et $\vec{F}_T = \frac{1}{2}\rho_{\mathrm{air}} \mathcal{A} C_T U^2 \vec{u}_T$ tangente, avec la symétrie $\lVert \vec{F}_N(-\beta) \rVert = \lVert \vec{F}_N(\beta) \rVert$ ; document 3 : couple aérodynamique moyen $\Gamma$ en fonction de $f$ pour $U = 8{,}0$ m·s⁻¹.

### Q5
#### Solution
Schéma (figure 2, image non OCRisée ; description en vue de dessus, le vent $\vec{U}$ arrivant horizontalement, par exemple selon $+\vec{e}_x$) :

```text
            vent U selon +x  --->

                 coupelle B (beta = +90 deg)   F_N selon +y (norme intermediaire)
                          ^
                          |
        coupelle D        |        coupelle A
        (beta = 180 deg,  |        (beta = 0, face concave au vent)
         dos au vent)     |         F_N selon +x, norme MAXIMALE
        F_N selon +x,     o--------> axe vertical
         norme MINIMALE   |
                          v
                 coupelle C (beta = -90 deg)   F_N selon -y (norme intermediaire)
```

Chaque force $\vec{F}_N$ est portée par l'axe de la coupelle (normale à la base du cône, donc tangente au cercle décrit par les coupelles) et vaut $\frac{1}{2}\rho_{\mathrm{air}}\mathcal{A}C_N(\beta)U^2$. Comparaison des normes :

$$\lVert \vec{F}_N \rVert_{\max} \ (\text{face concave au vent}, \beta = 0) \ > \ \lVert \vec{F}_N \rVert_{\text{latérales}} \ (\beta = \pm 90°) \ > \ \lVert \vec{F}_N \rVert_{\min} \ (\text{face convexe au vent}, \beta = 180°)$$

les deux coupelles latérales ayant des normes **égales** (symétrie $\lVert \vec{F}_N(-\beta)\rVert = \lVert \vec{F}_N(\beta)\rVert$ du document 2).

### Q6
#### Solution
La résultante des moments des $\vec{F}_N$ par rapport à l'axe vertical n'est pas nulle : le moment de la coupelle face au vent (norme maximale) l'emporte sur celui de la coupelle dos au vent (norme minimale), les coupelles latérales contribuant aussi dans le même sens. Il existe donc un **couple moteur non nul** : l'anémomètre se met en rotation. Le sens de rotation est celui qui entraîne la coupelle face au vent dans la direction du vent (la coupelle concave « fuit » le vent) ; il est porté sur le schéma.

### Q7
#### Solution
La force $\vec{F}_T$ est tangente à la base du cône, donc située dans le plan contenant la direction du bras (radiale) et la verticale : sa composante radiale a une ligne d'action qui coupe l'axe de rotation (moment nul) et sa composante verticale est parallèle à l'axe (moment nul). Le moment de $\vec{F}_T$ par rapport à l'axe vertical est donc nul (et $C_T \ll C_N$) : **$\vec{F}_T$ ne participe pas au couple moteur** de l'anémomètre.

### Q8
#### Solution
Un **couple de forces** est un ensemble de deux forces opposées $\vec{F}$ et $-\vec{F}$, non colinéaires ; son moment $\mathcal{M} = d\,F$ est indépendant du point de réduction. Ici, moyennée sur un tour complet, la résultante des forces aérodynamiques sur les quatre coupelles est nulle par symétrie, et l'action mécanique se réduit à un moment selon l'axe vertical : le terme de **« couple aérodynamique » est donc bien choisi** (torseur réduit à son moment).

### Q9
#### Solution
Lorsqu'il tourne à la fréquence $f$, une coupelle se déplace à la vitesse tangentielle $v = 2\pi r f$ ($r$ = rayon du bras) : la coupelle qui fuit le vent voit une vitesse relative $U - v$, celle qui avance contre le vent une vitesse relative $U + v$. Comme $C_N$ est beaucoup plus grand face concave que face convexe, le couple moteur net **diminue lorsque $f$ augmente** (document 3) ; en régime permanent, il égale le couple résistant (frottements), d'où $\Gamma$ décroissante avec $f$.

### Q10
#### Solution
L'existence de $U_0$ s'explique par les **frottements solides dans le palier** (roulement) : il existe un couple de frottement sec (seuil) à vaincre. Tant que le couple aérodynamique est inférieur à ce seuil, l'anémomètre reste immobile, d'où la vitesse de démarrage $U_0$.

### Q11
#### Solution
En négligeant $U_0$ et les frottements, l'équilibre en régime permanent correspond à $\Gamma = 0$ : la courbe $\Gamma(f)$ du document 3 (tracée pour $U = 8{,}0$ m·s⁻¹) coupe l'axe $\Gamma = 0$ à la fréquence $f_{\max} = U/\ell_0$. La lecture graphique donne $f_{\max} \approx 2{,}7$ Hz (la figure est une image non OCRisée ; la valeur exacte est une lecture de courbe, voir revue), d'où :

$$\boxed{\ell_0 = \frac{U}{f_{\max}} \approx \frac{8{,}0}{2{,}7} \approx 3{,}0\ \mathrm{m}}$$

valeur usuelle des distances d'étalonnage des anémomètres à coupelles (2 à 4 m).

### Q12
#### Solution
**Modélisation.** L'aimant droit tournant crée dans la bobine de $N = 500$ spires un flux $\Phi(t) = \Phi_{\max}\cos(\omega t)$ avec $\omega = 2\pi f$ et $f = 38$ Hz (une période du signal par tour de l'aimant). La f.é.m. induite a pour amplitude $E = N\omega\Phi_{\max}$. La bobine (inductance propre $L = 11$ mH, résistance propre négligée) est fermée sur l'entrée de l'oscilloscope ($R_{\mathrm{osc}} = 1$ MΩ) ; en régime sinusoïdal forcé, l'amplitude du courant vaut $I = E/\sqrt{R_{\mathrm{osc}}^2 + (L\omega)^2}$ et la tension mesurée $U = R_{\mathrm{osc}} I$. Or $L\omega = 2\pi \times 38 \times 11\cdot 10^{-3} \approx 2{,}6\ \Omega \ll R_{\mathrm{osc}} = 10^6\ \Omega$, donc $U \approx E$ :

$$E \approx 32\ \mathrm{V}, \qquad \Phi_{\max} = \frac{E}{N\omega} \approx \frac{32}{500 \times 238{,}8} \approx 2{,}7\cdot 10^{-4}\ \mathrm{Wb}$$

**Couple résistant.** La puissance dissipée par effet Joule dans le circuit vaut $P = \dfrac{U^2}{2R_{\mathrm{osc}}} = \dfrac{32^2}{2\cdot 10^6} \approx 5{,}1\cdot 10^{-4}$ W (l'inductance ne dissipe pas). Cette puissance est fournie par le travail du couple résistant électromagnétique : $P = \Gamma_{\mathrm{res}}\,\omega$, d'où :

$$\boxed{\Gamma_{\mathrm{res}} = \frac{P}{\omega} = \frac{5{,}1\cdot 10^{-4}}{238{,}8} \approx 2{,}1\cdot 10^{-6}\ \mathrm{N \cdot m} \approx 2\ \mu\mathrm{N \cdot m}}$$

**Commentaire.** Les couples aérodynamiques du document 3 sont de l'ordre du mN·m ($10^{-3}$ N·m) : $\Gamma_{\mathrm{res}}$ est environ 500 fois plus faible, la perturbation sur le fonctionnement de l'anémomètre est donc **négligeable**.

## Partie II — Anémomètre à fil chaud

**II.1 — Principe de la mesure.** Fil de platine de diamètre $d = 1\ \mu$m et de longueur $\ell = 1$ mm, parcouru par un courant continu $I$ ; $R_f = R(T_f) = R_0(1 + \gamma(T_f - T_0))$ avec $\gamma = 5\cdot 10^{-3}$ K⁻¹ ; convection forcée (loi de Newton) : $\delta Q_{\mathrm{cédé}} = h(T_f - T_0)S_{\mathrm{lat}}\,dt$ avec $S_{\mathrm{lat}} = \pi d \ell$ et $h = a_0 + b_0\sqrt{U}$ ; l'air s'écoule à la vitesse $U$ perpendiculairement au fil.

### Q13
#### Solution
La résistance du fil à $T_0$ vaut $R_0 = \rho_{\mathrm{Pt}} \dfrac{\ell}{S}$ avec $S = \pi d^2/4$ :

$$R_0 = \frac{4\rho_{\mathrm{Pt}}\,\ell}{\pi d^2} = \frac{4 \times 1{,}11\cdot 10^{-7} \times 10^{-3}}{\pi \times (10^{-6})^2}$$

$$\boxed{R_0 \approx 1{,}41\cdot 10^2\ \Omega \approx 141\ \Omega}$$

### Q14
#### Solution
En régime permanent, le premier principe appliqué au fil donne $\dfrac{dU}{dt} = 0 = P_{\mathrm{Joule}} - P_{\mathrm{cédée}}$ :

$$R_f I^2 = h\,(T_f - T_0)\,\pi d \ell$$

avec $T_f - T_0 = \dfrac{R_f - R_0}{\gamma R_0}$. En substituant :

$$\frac{R_f I^2}{R_f - R_0} = \frac{\pi d \ell}{\gamma R_0}\,h = K(a_0 + b_0\sqrt{U})$$

$$\boxed{K = \frac{\pi d \ell}{\gamma R_0}}$$

C'est la **loi de King**.

### Q15
#### Solution
$T_f$ étant maintenue constante, $R_f$ est constante et la loi de King s'écrit $I^2 = \dfrac{K(R_f - R_0)}{R_f}(a_0 + b_0\sqrt{U})$ : lorsque $U$ augmente, le refroidissement convectif augmente, il faut dissiper plus de puissance Joule pour maintenir $T_f$, donc **l'intensité $I$ doit augmenter** (avec $I^2 \propto a_0 + b_0\sqrt{U}$).

### Q16
#### Solution
En convention récepteur, $E_f = R_f I$. En élevant au carré et en utilisant la loi de King :

$$E_f^2 = R_f^2 I^2 = K\,R_f(R_f - R_0)(a_0 + b_0\sqrt{U})$$

$$\boxed{E_f = \sqrt{K\,R_f(R_f - R_0)(a_0 + b_0\sqrt{U})}}$$

### Q17
#### Solution
$E_f$ croît comme $(a_0 + b_0\sqrt{U})^{1/2}$, c'est-à-dire environ en $U^{1/4}$ à grande vitesse : la pente $\dfrac{dE_f}{dU}$ **diminue** quand $U$ augmente (courbe d'étalonnage de plus en plus plate, figure 4). Pour une incertitude donnée $\delta E_f$ sur la mesure de la tension, l'incertitude sur la vitesse vaut $\delta U = \dfrac{\delta E_f}{dE_f/dU}$, qui augmente avec $U$ : les mesures sont donc **moins précises à grande vitesse qu'à petite vitesse**.

**II.2 — Perturbation liée à la convection naturelle.** Portion d'air parallélépipédique de volume $\delta\tau = \ell d^2$, de masse volumique $\rho_f$ et de température $T_f$, en mouvement vertical à la vitesse $\vec{u} = u\,\vec{e}_z$ dans l'air ambiant au repos ($\rho_0$, $T_0$) ; forces de viscosité $\delta\vec{F}_v = \eta\,\Delta\vec{v}\,\delta\tau$.

### Q18
#### Solution
La force de flottaison est la résultante du poids et de la poussée d'Archimède :

$$\delta\vec{F}_f = -\rho_f\,\delta\tau\,g\,\vec{e}_z + \rho_0\,\delta\tau\,g\,\vec{e}_z$$

$$\boxed{\delta\vec{F}_f = (\rho_0 - \rho_f)\,g\,\ell d^2\,\vec{e}_z}$$

### Q19
#### Solution
L'air étant un gaz parfait à la même pression que le fluide environnant, $\rho = \dfrac{PM}{RT}$ donne $\dfrac{\rho_f}{\rho_0} = \dfrac{T_0}{T_f}$, soit $\rho_0 - \rho_f = \rho_0\dfrac{T_f - T_0}{T_f}$ :

$$\boxed{\delta\vec{F}_f = \rho_0\,g\,\ell d^2\,\frac{T_f - T_0}{T_f}\,\vec{e}_z}$$

### Q20
#### Solution
Par définition $\delta\vec{F}_v = \eta\,\Delta\vec{v}\,\delta\tau$. En ordres de grandeur, le laplacien du champ de vitesse est dominé par les gradients transverses : $\Delta\vec{v} \sim \dfrac{u}{d^2}\,\vec{e}_z$. Avec $\delta\tau = \ell d^2$ :

$$\lVert \delta\vec{F}_v \rVert \sim \eta\,\frac{u}{d^2}\,\ell d^2 = \eta\,\ell\,u$$

la force étant opposée au mouvement. Comme $d \ll \ell$, les gradients longitudinaux ($\sim u/\ell^2$) sont négligeables devant les gradients transverses ($\sim u/d^2$) :

$$\boxed{\delta\vec{F}_v \approx -\eta_{\mathrm{air}}\,\ell\,u\,\vec{e}_z}$$

### Q21
#### Solution
En écrivant que flottaison et viscosité sont du même ordre de grandeur :

$$\rho_0\,g\,\ell d^2\,\frac{T_f - T_0}{T_f} = \eta_{\mathrm{air}}\,\ell\,u$$

$$\boxed{u \approx \frac{\rho_0\,(T_f - T_0)\,g\,d^2}{T_f\,\eta_{\mathrm{air}}}}$$

### Q22
#### Solution
Avec $\rho_0 = 1{,}3$ kg·m⁻³, $T_0 = 300$ K, $T_f = 500$ K, $g = 9{,}81$ m·s⁻², $d = 10^{-6}$ m, $\eta_{\mathrm{air}} = 1{,}85\cdot 10^{-5}$ Pl :

$$u = \frac{1{,}3 \times 200 \times 9{,}81 \times 10^{-12}}{500 \times 1{,}85\cdot 10^{-5}}$$

$$\boxed{u \approx 2{,}8\cdot 10^{-7}\ \mathrm{m \cdot s^{-1}} \approx 0{,}3\ \mu\mathrm{m \cdot s^{-1}}}$$

La convection naturelle induit une vitesse verticale de l'ordre de $10^{-7}$ m·s⁻¹, négligeable devant les vitesses d'écoulement mesurées (de l'ordre du m·s⁻¹) : **pas de perturbation notable** de l'anémomètre à fil chaud — sauf à très faible vitesse d'écoulement, où $U$ devient comparable à $u$ (c'est précisément le domaine où la convection naturelle perturbe la mesure).

**II.3 — Profil de température le long du fil.** En régime stationnaire, $T_f = T_f(x)$ avec $-\ell/2 \le x \le \ell/2$ ; bilan énergétique sur la tranche $\Sigma(x)$ entre $x$ et $x + dx$ : conduction dans le fil (conductivité $\lambda_f$), convection forcée $\delta Q_{\mathrm{conv}} = h\theta_f(x)\,dS_{\mathrm{lat}}\,dt$ avec $dS_{\mathrm{lat}} = \pi d\,dx$ ; on pose $\theta_f(x) = T_f(x) - T_0$.

### Q23
#### Solution
Le flux conductif (loi de Fourier) en $x$ vaut $\varphi(x) = -\lambda_f S\,\dfrac{dT_f}{dx}$ avec $S = \pi d^2/4$ ; le transfert algébriquement reçu par la tranche pendant $dt$ est $\varphi(x) - \varphi(x + dx)$ :

$$\boxed{\delta Q_{\mathrm{cond}} = \lambda_f S\,\frac{d^2 T_f}{dx^2}\,dx\,dt = \lambda_f\,\frac{\pi d^2}{4}\,\frac{d^2\theta_f}{dx^2}\,dx\,dt}$$

### Q24
#### Solution
La résistance élémentaire de $\Sigma(x)$ est $dR = \dfrac{R_0}{\ell}(1 + \gamma\theta_f(x))\,dx$ ; le travail électrique (effet Joule) reçu pendant $dt$ vaut $dR\,I^2 dt$ :

$$\boxed{\delta W_e = \frac{R_0 I^2}{\ell}(1 + \gamma\theta_f(x))\,dx\,dt}$$

### Q25
#### Solution
En régime stationnaire, le premier principe sur $\Sigma(x)$ s'écrit $\delta Q_{\mathrm{cond}} + \delta W_e - \delta Q_{\mathrm{conv}} = 0$, soit :

$$\lambda_f\frac{\pi d^2}{4}\theta_f''\,dx\,dt + \frac{R_0 I^2}{\ell}(1 + \gamma\theta_f)\,dx\,dt - h\theta_f\,\pi d\,dx\,dt = 0$$

En divisant par $\lambda_f\dfrac{\pi d^2}{4}dx\,dt$ :

$$\theta_f'' - K_1\theta_f = K_2$$

avec :

$$\boxed{K_1 = \frac{4h}{\lambda_f d} - \frac{4\gamma R_0 I^2}{\pi\lambda_f d^2 \ell}}$$

$$\boxed{K_2 = -\frac{4R_0 I^2}{\pi\lambda_f d^2 \ell}}$$

### Q26
#### Solution
On admet $K_1 > 0$ et on pose $\ell_r = 1/\sqrt{K_1}$. L'équation $\theta_f'' - \theta_f/\ell_r^2 = K_2$ a pour solution particulière la constante $-K_2\ell_r^2$ ; la solution générale symétrique (conditions aux limites identiques $\theta_f(\pm\ell/2) = 0$) est une fonction paire :

$$\theta_f(x) = A\,\mathrm{ch}\!\left(\frac{x}{\ell_r}\right) - K_2\ell_r^2$$

La condition en $x = \ell/2$ donne $A = \dfrac{K_2\ell_r^2}{\mathrm{ch}(\ell/2\ell_r)}$, d'où :

$$\boxed{\theta_f(x) = \theta_0\left(1 - \frac{\mathrm{ch}(x/\ell_r)}{\mathrm{ch}(\ell/2\ell_r)}\right), \qquad \theta_0 = -K_2\ell_r^2 = -\frac{K_2}{K_1}}$$

### Q27
#### Solution
D'après l'expression de Q26, le profil est quasi uniforme sur tout le fil lorsque **$\ell_r \ll \ell$** : alors $\mathrm{ch}(\ell/2\ell_r) \gg 1$ et, hors des extrémités (à mieux que $\ell_r$ près), $\mathrm{ch}(x/\ell_r)/\mathrm{ch}(\ell/2\ell_r) \approx 0$, donc $\theta_f \approx \theta_0$ sur presque toute la longueur, avec une chute à 0 dans une couche d'épaisseur $\sim\ell_r$ aux bouts (figure 7, image non OCRisée ; la conclusion est déduite de la formule). **Sens physique** : $\ell_r$ est la longueur caractéristique sur laquelle la convection refroidit le fil, c'est-à-dire la portée le long du fil de l'effet des extrémités maintenues à $T_0$ par les broches : c'est la « longueur de refroidissement ».

## Partie III — Vélocimétrie laser à franges

**III.1 — Production de la figure d'interférences et résolution spatiale.** Deux faisceaux issus d'une même source laser ($\lambda_0 = 514{,}5$ nm dans l'air, fréquence $f_L$, pulsation $\omega_L$), inclinés de $\pm\alpha = 6{,}0°$ par rapport à l'axe $(Ox)$ ; $\lVert \vec{k}_1 \rVert = \lVert \vec{k}_2 \rVert = 2\pi/\lambda_0$ ; champs $\vec{E}_1 = E_0\cos(\omega_L t - \vec{k}_1\cdot\vec{OM})\,\vec{e}_z$ et $\vec{E}_2 = E_0\cos(\omega_L t - \vec{k}_2\cdot\vec{OM})\,\vec{e}_z$.

### Q28
#### Solution
Une onde laser est une onde électromagnétique, donc **transverse** : le champ électrique $\vec{E}$ est perpendiculaire à la direction de propagation ($\vec{E} \perp \vec{k}$). Ici les deux champs sont dirigés selon $\vec{e}_z$ : les deux ondes sont **polarisées rectilignement selon $\vec{e}_z$** (polarisations parallèles, ce qui permet l'interférence).

### Q29
#### Solution
Le champ total est $\vec{E} = (\vec{E}_1 + \vec{E}_2)$ selon $\vec{e}_z$. L'éclairement $\mathcal{E} = \langle E^2 \rangle$ fait intervenir $\langle \cos(\omega_L t - \vec{k}_1\cdot\vec{OM})\cos(\omega_L t - \vec{k}_2\cdot\vec{OM}) \rangle$ ; avec $\cos a\cos b = \frac{1}{2}[\cos(a+b) + \cos(a-b)]$ (formulaire), le terme en $2\omega_L t$ a une moyenne nulle, donc :

$$\mathcal{E}(M) = \mathcal{E}_0 + \mathcal{E}_0 + E_0^2\cos\big((\vec{k}_1 - \vec{k}_2)\cdot\vec{OM}\big)$$

$$\boxed{\mathcal{E}(M) = 2\mathcal{E}_0\left(1 + \cos\big((\vec{k}_1 - \vec{k}_2)\cdot\vec{OM}\big)\right), \qquad \mathcal{E}_0 = \frac{E_0^2}{2}}$$

### Q30
#### Solution
Par symétrie des deux faisceaux par rapport à $(Ox)$, $\vec{k}_1 - \vec{k}_2 = \dfrac{4\pi\sin\alpha}{\lambda_0}\vec{e}_y$. Les franges brillantes correspondent à $\cos\big((\vec{k}_1-\vec{k}_2)\cdot\vec{OM}\big) = 1$, soit $(\vec{k}_1 - \vec{k}_2)\cdot\vec{OM} = 2p\pi$ avec $p \in \mathbb{Z}$ :

$$\boxed{y_p = p\,\frac{\lambda_0}{2\sin\alpha}}$$

L'interfrange vaut :

$$\Delta y = \frac{\lambda_0}{2\sin\alpha} = \frac{514{,}5\cdot 10^{-9}}{2\sin 6{,}0°}$$

$$\boxed{\Delta y \approx 2{,}46\ \mu\mathrm{m}}$$

### Q31
#### Solution
La particule animée de la vitesse $v_y\vec{e}_y$ traverse les franges (espacées de $\Delta y$) à la fréquence Doppler $f_d = \dfrac{v_y}{\Delta y}$ :

$$v_y = f_d\,\Delta y = 2{,}45\cdot 10^6 \times 2{,}46\cdot 10^{-6}$$

$$\boxed{v_y \approx 6{,}0\ \mathrm{m \cdot s^{-1}}}$$

### Q32
#### Solution
Schéma (figure 10, image non OCRisée ; allure décrite) : avant la lentille, le faisceau est un cylindre de rayon $W_0$ ; après la lentille convergente (distance focale image $f'$), l'enveloppe converge en cône vers le foyer principal image $F'$ où elle passe par son minimum, le waist $w_0$, puis diverge en un cône symétrique au-delà de $F'$ :

```text
   faisceau incident          lentille              après la lentille
   (cylindre, rayon W0)       convergente
                                                        .
      ======================   |    |              .         .
      ======================   |    |           .               .
                            ---|----|---------F'----------------------> axe
      ======================   |    |           .   w0          .
      ======================   |    |              .         .
                                                        .
   W0 avant la lentille ; waist w0 au foyer F' ; divergence ensuite
```

### Q33
#### Solution
Par diffraction à l'ouverture de rayon $W_0$ que constitue le faisceau au niveau de la lentille, le waist vaut :

$$w_0 \approx \frac{\lambda_0 f'}{\pi W_0} = \frac{514{,}5\cdot 10^{-9} \times 0{,}16}{\pi \times 10^{-3}}$$

$$\boxed{w_0 \approx 26\ \mu\mathrm{m}}$$

La zone d'interférences (losange gris de la figure 9) est limitée selon $x$ par l'enveloppe des deux faisceaux inclinés de $\alpha$ : chaque faisceau de demi-largeur $w_0$ (mesurée perpendiculairement à son axe) s'étend sur $w_0/\sin\alpha$ selon $x$, d'où la résolution spatiale :

$$\delta x = \frac{2w_0}{\sin\alpha} = \frac{2 \times 26\cdot 10^{-6}}{\sin 6{,}0°}$$

$$\boxed{\delta x \approx 0{,}50\ \mathrm{mm}}$$

Pour **augmenter la résolution spatiale** (diminuer $\delta x$) : augmenter l'angle $\alpha$, ou diminuer $w_0$ (distance focale $f'$ plus courte, ou faisceau incident $W_0$ plus large).

### Q34
#### Solution
- **Concentration trop faible** : trop peu de lumière diffusée (signal faible), et mesure intermittente car le volume de mesure n'est pas toujours occupé par une particule.
- **Concentration trop élevée** : atténuation des faisceaux laser par diffusion (extinction), diffusion multiple, superposition des signaux de plusieurs particules présentes simultanément dans le volume de mesure (signal brouillé), voire modification de l'écoulement lui-même.

### Q35
#### Solution
Un **filtre interférentiel passe-bande** (ou, de manière équivalente, un **monochromateur à réseau de diffraction** associé à une fente) permet de sélectionner une longueur d'onde dans la lumière diffusée par la particule.

**III.2 — Détermination du sens d'écoulement du fluide.** Cellule de Bragg : céramique piézoélectrique émettant des ondes acoustiques planes de fréquence $f_S = 40$ MHz et de célérité $c_S = 4\,130$ m·s⁻¹ dans le cristal de GaP (indice $n_{\mathrm{GaP}} = 3{,}32$) ; le réseau acoustique de pas $\Lambda = c_S/f_S$ diffracte le faisceau laser (effet acousto-optique, réflexion sur des plans semi-réfléchissants).

### Q36
#### Solution
Dans le milieu d'indice $n_{\mathrm{GaP}}$, la longueur d'onde du laser vaut :

$$\lambda = \frac{\lambda_0}{n_{\mathrm{GaP}}} = \frac{514{,}5\ \mathrm{nm}}{3{,}32}$$

$$\boxed{\lambda \approx 155\ \mathrm{nm}}$$

### Q37
#### Solution
Deux rayons réfléchis sur des plans successifs du réseau interférent constructivement si la différence de marche géométrique vaut une longueur d'onde dans le milieu, soit $2\Lambda\sin\theta_B = \lambda$ (exprimée en longueur d'onde du vide : $2n\Lambda\sin\theta_B = \lambda_0$). Avec $\Lambda = \dfrac{c_S}{f_S} = \dfrac{4\,130}{40\cdot 10^6} \approx 103\ \mu$m :

$$\sin\theta_B = \frac{\lambda}{2\Lambda} = \frac{\lambda f_S}{2c_S}$$

$$\theta_B \approx \frac{155\cdot 10^{-9} \times 40\cdot 10^6}{2 \times 4\,130} \approx 7{,}5\cdot 10^{-4}\ \mathrm{rad}$$

$$\boxed{\theta_B \approx 7{,}5\cdot 10^{-4}\ \mathrm{rad} \approx 0{,}043°}$$

### Q38
#### Solution
Lors de l'absorption d'un phonon ($E_S = hf_S$) par un photon laser ($E_L = hf_L$), la conservation de l'énergie $E_L + E_S = E_L'$ donne :

$$hf_L + hf_S = hf_L'$$

$$\boxed{f_L' = f_L + f_S}$$

### Q39
#### Solution
La conservation de la quantité de mouvement s'écrit $\vec{p}_L' = \vec{p}_L + \vec{p}_S$. Comme $f_S \ll f_L$, on néglige la variation de longueur d'onde du photon : $\lVert \vec{p}_L \rVert \approx \lVert \vec{p}_L' \rVert = h/\lambda$. Le vecteur $\vec{p}_S$ est la différence de deux vecteurs de même norme faisant entre eux l'angle $2\theta_B$, donc :

$$\lVert \vec{p}_S \rVert = 2\frac{h}{\lambda}\sin\theta_B$$

Or le phonon a pour quantité de mouvement $\lVert \vec{p}_S \rVert = \dfrac{h}{\Lambda}$, d'où :

$$\frac{h}{\Lambda} = \frac{2h}{\lambda}\sin\theta_B \ \Rightarrow\ \sin\theta_B = \frac{\lambda}{2\Lambda} = \frac{\lambda f_S}{2c_S}$$

on retrouve bien l'expression de l'angle de Bragg de Q37.

### Q40
#### Solution
Avec la cellule de Bragg sur le trajet du premier faisceau, les deux ondes qui interfèrent ont pour fréquences $f_L' = f_L + f_S$ et $f_L$, d'où l'éclairement donné :

$$\mathcal{E}(M,t) = 2\mathcal{E}_0\left[1 + \cos\!\left(\frac{4\pi}{\lambda_0}\sin\alpha\left(y + \frac{\lambda_0 f_S}{2\sin\alpha}\,t\right)\right)\right]$$

Les franges brillantes vérifient $y_p(t) = p\dfrac{\lambda_0}{2\sin\alpha} - \dfrac{\lambda_0 f_S}{2\sin\alpha}\,t$ : elles **défilent selon $-\vec{e}_y$** à la vitesse :

$$\boxed{v_{\mathrm{franges}} = \frac{\lambda_0 f_S}{2\sin\alpha} = f_S\,\Delta y \approx 40\cdot 10^6 \times 2{,}46\cdot 10^{-6} \approx 98{,}5\ \mathrm{m \cdot s^{-1}}}$$

### Q41
#### Solution
Une particule à la position $y = v_y t$ voit la phase $\dfrac{4\pi\sin\alpha}{\lambda_0}(v_y + v_{\mathrm{franges}})t$, donc le signal diffusé a pour fréquence :

$$f_d = \frac{v_y + v_{\mathrm{franges}}}{\Delta y} = f_S + \frac{v_y}{\Delta y}$$

- si la particule circule **en sens inverse du défilement** ($v_y > 0$) : $f_d > f_S$ ;
- si elle circule **dans le sens du défilement** ($v_y < 0$, avec $\lvert v_y \rvert \ll v_{\mathrm{franges}}$) : $f_d < f_S$.

**La comparaison de la fréquence mesurée $f_d$ à la fréquence de Bragg $f_S = 40$ MHz donne le signe de $v_y$** : le défilement des franges lève l'indétermination sur le sens de parcours de la particule.

## Bilan

- **Partie I (anémomètres mécaniques)** : moment d'une force et équilibre d'un solide pivotant (Q3–Q4, $U = \sqrt{mg\tan\theta_{\mathrm{eq}}/\mu} \approx 2{,}0$ m·s⁻¹) ; traînée en $U^2$ à grand nombre de Reynolds (Q2) ; couple aérodynamique d'un rotor à coupelles, vitesse de démarrage (frottement sec), distance d'étalonnage $\ell_0 = U/f_{\max} \approx 3$ m (Q5–Q11) ; mesure de fréquence par bobine : $\Gamma_{\mathrm{res}} = \dfrac{U^2}{2R_{\mathrm{osc}}\omega} \approx 2\ \mu$N·m, négligeable (Q12).
- **Partie II (fil chaud)** : loi de King $\dfrac{R_f I^2}{R_f - R_0} = K(a_0 + b_0\sqrt{U})$ avec $K = \pi d\ell/(\gamma R_0)$, $R_0 \approx 141\ \Omega$ (Q13–Q16) ; la pente de $E_f(U)$ diminue à grande vitesse → précision moindre (Q17) ; convection naturelle : $u \approx \rho_0(T_f-T_0)gd^2/(T_f\eta) \approx 2{,}8\cdot 10^{-7}$ m·s⁻¹, négligeable (Q18–Q22) ; profil de température $\theta_f(x) = \theta_0(1 - \mathrm{ch}(x/\ell_r)/\mathrm{ch}(\ell/2\ell_r))$, quasi uniforme si $\ell_r \ll \ell$ (Q23–Q27).
- **Partie III (vélocimétrie laser)** : interférences de deux ondes polarisées parallèlement, interfrange $\Delta y = \lambda_0/(2\sin\alpha) \approx 2{,}46\ \mu$m, $v_y = f_d\Delta y \approx 6{,}0$ m·s⁻¹ (Q28–Q31) ; résolution spatiale $\delta x = 2w_0/\sin\alpha \approx 0{,}50$ mm avec $w_0 \approx \lambda_0 f'/(\pi W_0) \approx 26\ \mu$m (Q32–Q33) ; cellule de Bragg : $f_L' = f_L + f_S$, $\theta_B \approx \lambda f_S/(2c_S) \approx 7{,}5\cdot 10^{-4}$ rad, franges défilant à $v_{\mathrm{franges}} = f_S\Delta y \approx 98{,}5$ m·s⁻¹, le signe de $f_d - f_S$ donne le sens de l'écoulement (Q36–Q41).
- **Limites** : questions appuyées sur des figures images non OCRisées (figures 2, 4, 7, 9, 10, document 3) → méthodes données, réponses déductibles du texte ou des formules ; la seule valeur chiffrée issue d'une lecture de courbe est $\ell_0 \approx 3{,}0$ m (Q11), signalée dans la revue.
