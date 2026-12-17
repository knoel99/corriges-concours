# CCINP PC — Physique 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6406a5170571e6e9c5500335277968f557f9f8af#diff-3b7a3e87e495553769125494bb89aacbbc5b1c290ad86188b133f146744a7636) |

## Présentation du sujet

Épreuve de Physique du concours CCINP, filière PC, session 2022 (durée 4 h, calculatrices autorisées). Le sujet, composé de **trois parties indépendantes** (poids respectifs ≈ 30 %, 36 %, 34 %), est consacré à la **mesure de la vitesse d'un fluide** :

- **Partie I — Anémomètres mécaniques** (Q1 à Q12) : anémomètre à plaque d'Alberti (moments, équilibre statique, Q1–Q4), puis anémomètre à coupelles de Robinson (forces aérodynamiques normales, couple moteur, vitesse de démarrage, distance d'étalonnage, mesure de la fréquence de rotation par bobine et aimant, Q5–Q12) ;
- **Partie II — Anémomètre à fil chaud** (Q13 à Q27) : résistance du fil et loi de King (Q13–Q17), perturbation par convection naturelle et raisonnement en ordres de grandeur (Q18–Q22), profil de température le long du fil et longueur de refroidissement (Q23–Q27) ;
- **Partie III — Vélocimétrie laser à franges** (Q28 à Q41) : production de la figure d'interférences à deux faisceaux laser, interfrange, fréquence Doppler (Q28–Q35), puis détermination du sens d'écoulement par cellule de Bragg (diffraction acousto-optique, défilement des franges, Q36–Q41).

## Partie I — Anémomètres mécaniques

**I.1 — Anémomètre à plaque.** Plaque circulaire homogène de masse $m = 30$ g et de rayon $R = 5$ cm, attachée en son centre à une tige de longueur $L = 15$ cm et de masse négligeable ; le système {plaque + tige} pivote sans frottement autour d'un axe horizontal $(\Delta)$.

Le vent, horizontal et perpendiculaire à $(\Delta)$, a une vitesse $U$ de l'ordre de quelques m·s⁻¹ ; pour les petits angles, la résultante des forces aérodynamiques sur la plaque vaut $F = \mu U^2$ avec $\mu = 1\cdot 10^{-2}$ (SI), appliquée au centre de la plaque ; $\theta$ est l'angle de la tige avec la verticale.

### Q1
#### Solution
De $F = \mu U^2$, on tire $[\mu] = \dfrac{[F]}{[U]^2} = \dfrac{\mathrm{kg \cdot m \cdot s^{-2}}}{\mathrm{m^2 \cdot s^{-2}}}$ :

$$\boxed{[\mu] = \mathrm{kg \cdot m^{-1}}}$$

$\mu$ est homogène à une masse par unité de longueur (comme $\rho S$).

### Q2
#### Solution
Le nombre de Reynolds de l'écoulement autour de la plaque (taille caractéristique $2R = 0{,}10$ m, $U \sim 2$ m·s⁻¹) vaut :

$$Re = \frac{\rho_{\mathrm{air}} U (2R)}{\eta_{\mathrm{air}}} \approx \frac{1{,}3 \times 2 \times 0{,}10}{1{,}85\cdot 10^{-5}} \approx 1{,}4\cdot 10^4 \gg 1$$

À ce nombre de Reynolds, l'inertie domine les effets visqueux à l'échelle de la plaque. La différence de pression entre ses faces est de l'ordre de la pression dynamique $\frac{1}{2}\rho_{\mathrm{air}} U^2$, d'où une traînée $F = \frac{1}{2}\rho_{\mathrm{air}} S C_x U^2$ avec un coefficient $C_x$ approximativement indépendant de $U$ (régime de Newton). On a donc bien :

$$\boxed{F \propto U^2}$$

### Q3
#### Solution
Les forces s'exerçant sur le système {plaque + tige} sont : le poids $m\vec{g}$ (appliqué au centre de gravité $G$, confondu avec le centre de la plaque puisque la tige est de masse négligeable, à la distance $L$ de l'axe), la réaction de l'axe $(\Delta)$, et la force aérodynamique $\vec{F} = \mu U^2 \vec{e}_x$ horizontale appliquée au centre de la plaque. Les moments scalaires par rapport à $(\Delta)$ sont :

$$\mathcal{M}_{\Delta}(\vec{P}) = -m g L \sin\theta$$

$$\mathcal{M}_{\Delta}(\vec{F}) = \mu U^2 L \cos\theta$$

$$\mathcal{M}_{\Delta}(\vec{\mathcal{R}}) = 0$$

Le pivot sans frottement ne transmet aucun moment selon son axe. Aux petits angles, $\cos\theta \approx 1$.

### Q4
#### Solution
À l'équilibre mécanique, la somme des moments par rapport à $(\Delta)$ est nulle :

$$\mu U^2 L \cos\theta_{\mathrm{eq}} = m g L \sin\theta_{\mathrm{eq}}$$

soit $\tan\theta_{\mathrm{eq}} = \dfrac{\mu U^2}{m g}$, d'où :

$$\boxed{U = \sqrt{\frac{m g \tan\theta_{\mathrm{eq}}}{\mu}}}$$

Application numérique ($m = 0{,}030$ kg, $g = 9{,}81$ m·s⁻², $\theta_{\mathrm{eq}} = 8^\circ$, $\mu = 1\cdot 10^{-2}$ kg·m⁻¹, $\tan 8^\circ \approx 0{,}1405$) :

$$U \approx \sqrt{\frac{0{,}030 \times 9{,}81 \times \tan 8^\circ}{1\cdot 10^{-2}}}\ \mathrm{m\cdot s^{-1}} \approx \sqrt{4{,}14}\ \mathrm{m\cdot s^{-1}}$$

$$\boxed{U \approx 2{,}0\ \mathrm{m \cdot s^{-1}}}$$

Cette valeur est **cohérente** avec l'ordre de grandeur annoncé dans l'énoncé (quelques m·s⁻¹).

**I.2 — Anémomètre à coupelles.** Quatre coupelles coniques décalées de 90°, solidaires d'un axe vertical ; document 1 : en régime permanent $U = \ell_0 f + U_0$ ; document 2 : sur une coupelle immobile, $\vec{F}_N = \frac{1}{2}\rho_{\mathrm{air}} \mathcal{A} C_N U^2 \vec{u}_N$ normale à la base du cône ($\mathcal{A} = 1$ dm²) et $\vec{F}_T = \frac{1}{2}\rho_{\mathrm{air}} \mathcal{A} C_T U^2 \vec{u}_T$ tangente, avec la symétrie $\lVert \vec{F}_N(-\beta) \rVert = \lVert \vec{F}_N(\beta) \rVert$.

Document 3 : couple aérodynamique moyen $\Gamma$ en fonction de $f$ pour $U = 8{,}0$ m·s⁻¹.

### Q5
#### Solution
Dans la vue de dessus de la figure 2, les bras sont inclinés de $45^\circ$ sur la direction du vent. On note $A$ et $B$ les coupelles du haut, $C$ et $D$ celles du bas, de gauche à droite. Les flèches obliques représentent les forces normales, tangentes aux cercles décrits par les coupelles.

$$
\begin{array}{ccccc}
A\,\bullet^{\nearrow} & & & & \bullet_{\searrow}\,B \\
 & \diagdown & & \diagup & \\
\vec U\longrightarrow & & O\ \circlearrowleft & & \\
 & \diagup & & \diagdown & \\
C\,\bullet\!\searrow & & & & \bullet\!\nearrow\,D
\end{array}
$$

Les incidences sont respectivement $-135^\circ$, $+135^\circ$, $-45^\circ$ et $+45^\circ$. D'après le document 2, $C_N(45^\circ)\simeq 1{,}6$ et $C_N(135^\circ)\simeq -0{,}2$. Par symétrie, les mêmes coefficients s'appliquent aux incidences opposées. Les forces sont donc dirigées vers la pointe du cône en bas et en sens inverse en haut.

En notant $F_A,\ldots,F_D$ les normes, proportionnelles à $\lvert C_N\rvert$, on obtient

$$\boxed{F_C=F_D\gg F_A=F_B}$$

### Q6
#### Solution
Les quatre forces ont le même bras de levier $r$, distance de l'axe au centre d'une coupelle. En comptant positivement dans le sens antihoraire, leur moment total vaut

$$\mathcal M = r(F_C+F_D-F_A-F_B)=2r(F_D-F_B)>0.$$

Les deux forces du bas l'emportent sur celles du haut. L'anémomètre démarre donc dans le **sens antihoraire**, indiqué sur le schéma de Q5.

### Q7
#### Solution
La force $\vec{F}_T$ est tangente à la base du cône, donc située dans le plan contenant la direction du bras (radiale) et la verticale : sa composante radiale a une ligne d'action qui coupe l'axe de rotation (moment nul) et sa composante verticale est parallèle à l'axe (moment nul). Le moment de $\vec{F}_T$ par rapport à l'axe vertical est donc nul : **$\vec{F}_T$ ne participe pas au couple moteur** de l'anémomètre.

### Q8
#### Solution
Un **couple de forces** est formé de deux forces opposées $\vec F$ et $-\vec F$ de droites d'action distinctes. Sa résultante est nulle et son moment, indépendant du point choisi, a pour norme $Fd$, où $d$ est la distance entre ces droites.

Ici, le vent exerce aussi une traînée sur le rotor. En Q5, par exemple, les quatre forces normales ont une composante dans le sens du vent. La rotation ne change pas le sens du vent et aucune symétrie n'impose l'annulation de la traînée moyenne. Le mot « couple » est donc **impropre au sens strict**. Dans le document 3, $\Gamma$ désigne le **moment moyen des forces aérodynamiques par rapport à l'axe**.

### Q9
#### Solution
À la fréquence $f$, la vitesse tangentielle d'une coupelle vaut $v=2\pi r f$. Considérons les deux positions où cette vitesse est parallèle au vent, pour $v<U$.

La coupelle qui fuit le vent, face concave exposée, voit un vent relatif de vitesse $U-v$. Sa force motrice diminue donc quand $f$ augmente. Sur la coupelle opposée, le vent relatif de vitesse $U+v$ renforce au contraire le freinage. Ces deux effets expliquent la **décroissance du moment aérodynamique moyen**.

### Q10
#### Solution
L'existence de $U_0$ s'explique par les **frottements solides dans le palier** (roulement) : il existe un couple de frottement sec (seuil) à vaincre. Tant que le couple aérodynamique est inférieur à ce seuil, l'anémomètre reste immobile, d'où la vitesse de démarrage $U_0$.

### Q11
#### Solution
En régime permanent, le moment cinétique du rotor retrouve la même valeur après un tour. Le théorème du moment cinétique impose donc un moment résultant moyen nul. En négligeant les frottements, on obtient $\Gamma=0$.

Pour $U=8{,}0$ m·s⁻¹, la courbe du document 3 coupe l'axe des abscisses à $f_{\mathrm{eq}}\approx 6{,}1$ Hz. En négligeant $U_0$, la relation du document 1 donne alors

$$\boxed{\ell_0 \approx \frac{U}{f_{\mathrm{eq}}} \approx \frac{8{,}0}{6{,}1}\ \mathrm{m} \approx 1{,}3\ \mathrm{m}}$$

### Q12
#### Solution
**Modélisation.** On suppose la rotation uniforme et le flux de l'aimant à travers chaque spire sinusoïdal, $\Phi(t)=\Phi_{\max}\cos(\omega t)$. L'aimant droit produit une période par tour. Avec $f=38$ Hz, on a $\omega=2\pi f\approx 238{,}8$ rad·s⁻¹.

Pour $N=500$ spires, la loi de Faraday donne $e=-N\,d\Phi/dt$, de valeur crête $E=N\omega\Phi_{\max}$.

On néglige la résistance de la bobine devant celle de l'oscilloscope $R_{\mathrm{osc}}=1$ MΩ. Avec une inductance $L=11$ mH, l'amplitude du courant est $I=E/\sqrt{R_{\mathrm{osc}}^2+(L\omega)^2}$ et celle de la tension mesurée $U_m=R_{\mathrm{osc}}I=32$ V.

Comme $L\omega\approx 2{,}6\ \Omega\ll R_{\mathrm{osc}}$, on a $U_m\approx E$ et donc

$$\Phi_{\max}=\frac{E}{N\omega}\approx\frac{32}{500\times 238{,}8}\ \mathrm{Wb}\approx 2{,}7\cdot 10^{-4}\ \mathrm{Wb}.$$

**Couple résistant.** L'inductance ne dissipe pas d'énergie. En moyenne sur un tour, la puissance prélevée sur le rotor est donc la puissance Joule dissipée dans l'oscilloscope. En notant $\Gamma_{\mathrm{res}}$ la valeur absolue du moment moyen, opposé à la rotation, on obtient

$$P=\Gamma_{\mathrm{res}}\omega=\frac{U_m^2}{2R_{\mathrm{osc}}}.$$

$$\boxed{\Gamma_{\mathrm{res}}=\frac{U_m^2}{4\pi f R_{\mathrm{osc}}}}$$

Numériquement, $P=5{,}12\cdot10^{-4}$ W et $\Gamma_{\mathrm{res}}\approx 2{,}1\cdot10^{-6}\ \mathrm{N\cdot m}$.

**Commentaire.** Ce moment est environ 500 fois plus faible que le mN·m, ordre de grandeur des variations de $\Gamma$ dans le document 3. La perturbation paraît donc **négligeable**. Cette comparaison reste indicative, le document 3 concerne un vent de 8,0 m·s⁻¹ et ne donne pas le moment à 38 Hz.

## Partie II — Anémomètre à fil chaud

**II.1 — Principe de la mesure.** Fil de platine de diamètre $d = 1\ \mu$m et de longueur $\ell = 1$ mm, parcouru par un courant continu $I$ ; $R_f = R(T_f) = R_0(1 + \gamma(T_f - T_0))$ avec $\gamma = 5\cdot 10^{-3}$ K⁻¹.

Convection forcée (loi de Newton) : $\delta Q_{\text{cédé}} = h(T_f - T_0)S_{\mathrm{lat}}\,dt$ avec $S_{\mathrm{lat}} = \pi d \ell$ et $h = a_0 + b_0\sqrt{U}$ ; l'air s'écoule à la vitesse $U$ perpendiculairement au fil.

### Q13
#### Solution
L'unité $\Omega\cdot\mathrm{m}$ indique que $\rho_{\mathrm{Pt}}$ est la **résistivité** du platine, malgré le terme « conductivité » de l'énoncé. La résistance du fil à $T_0$ vaut $R_0 = \rho_{\mathrm{Pt}} \dfrac{\ell}{S}$ avec $S = \pi d^2/4$ :

$$R_0 = \frac{4\rho_{\mathrm{Pt}}\,\ell}{\pi d^2} = \frac{4 \times 1{,}11\cdot 10^{-7} \times 10^{-3}}{\pi \times (10^{-6})^2}\ \Omega$$

$$\boxed{R_0 \approx 1{,}41\cdot 10^2\ \Omega \approx 141\ \Omega}$$

### Q14
#### Solution
En régime permanent, le premier principe appliqué au fil donne $\dfrac{dE_{\mathrm{int}}}{dt} = 0 = P_{\mathrm{Joule}} - P_{\text{cédée}}$ :

$$R_f I^2 = h\,(T_f - T_0)\,\pi d \ell$$

avec $T_f - T_0 = \dfrac{R_f - R_0}{\gamma R_0}$. En substituant :

$$\frac{R_f I^2}{R_f - R_0} = \frac{\pi d \ell}{\gamma R_0}\,h = K(a_0 + b_0\sqrt{U})$$

$$\boxed{K = \frac{\pi d \ell}{\gamma R_0}}$$

C'est la **loi de King**.

### Q15
#### Solution
$T_f$ étant maintenue constante, $R_f$ est constante et la loi de King s'écrit $I^2 = \dfrac{K(R_f - R_0)}{R_f}(a_0 + b_0\sqrt{U})$.

Lorsque $U$ augmente, le refroidissement convectif augmente, il faut dissiper plus de puissance Joule pour maintenir $T_f$, donc **l'intensité $I$ doit augmenter** (avec $I^2 \propto a_0 + b_0\sqrt{U}$).

### Q16
#### Solution
En convention récepteur, $E_f = R_f I$. En élevant au carré et en utilisant la loi de King :

$$E_f^2 = R_f^2 I^2 = K\,R_f(R_f - R_0)(a_0 + b_0\sqrt{U})$$

$$\boxed{E_f = \sqrt{K\,R_f(R_f - R_0)(a_0 + b_0\sqrt{U})}}$$

### Q17
#### Solution
$E_f$ croît comme $(a_0 + b_0\sqrt{U})^{1/2}$, c'est-à-dire environ en $U^{1/4}$ à grande vitesse : la pente $\dfrac{dE_f}{dU}$ **diminue** quand $U$ augmente (courbe d'étalonnage de plus en plus plate, figure 4).

Pour une incertitude donnée $\delta E_f$ sur la mesure de la tension, l'incertitude absolue sur la vitesse vaut au premier ordre $\delta U \simeq \dfrac{\delta E_f}{dE_f/dU}$, qui augmente avec $U$ : les mesures sont donc **moins précises à grande vitesse qu'à petite vitesse**.

**II.2 — Perturbation liée à la convection naturelle.** Portion d'air parallélépipédique de volume $\delta\tau = \ell d^2$, de masse volumique $\rho_f$ et de température $T_f$, en mouvement vertical à la vitesse $\vec{u} = u\,\vec{e}_z$ dans l'air ambiant au repos ($\rho_0$, $T_0$).

Forces de viscosité $\delta\vec{F}_v = \eta\,\Delta\vec{v}\,\delta\tau$.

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
D'après la figure 5, les échelles de variation de la vitesse sont $d$ selon $x$ et $z$, et $\ell$ selon $y$.

Les dérivées secondes de la composante verticale sont donc en valeur absolue de l'ordre de $u/d^2$ dans chacune des deux directions transverses et de $u/\ell^2$ le long du fil.

L'air environnant freine la portion ascendante. Avec $\delta\vec F_v=\eta_{\mathrm{air}}\,\Delta\vec v\,\ell d^2$, on estime ainsi, à des facteurs d'ordre un près,

$$\delta\vec F_v\sim -\eta_{\mathrm{air}}\,\ell d^2\,u\left(\frac{2}{d^2}+\frac{1}{\ell^2}\right)\vec e_z.$$

Comme $d\ll\ell$, les termes transverses dominent. En ne retenant que l'ordre de grandeur, on obtient

$$\boxed{\delta\vec F_v\approx -\eta_{\mathrm{air}}\,\ell\,u\,\vec e_z}$$

### Q21
#### Solution
Les normes des forces de flottaison et de viscosité sont supposées du même ordre de grandeur.

$$\rho_0\,g\,\ell d^2\,\frac{T_f - T_0}{T_f} \sim \eta_{\mathrm{air}}\,\ell\,u$$

$$\boxed{u \approx \frac{\rho_0\,(T_f - T_0)\,g\,d^2}{T_f\,\eta_{\mathrm{air}}}}$$

### Q22
#### Solution
Avec $\rho_0 = 1{,}3$ kg·m⁻³, $T_0 = 300$ K, $T_f = 500$ K, $g = 9{,}81$ m·s⁻², $d = 10^{-6}$ m, $\eta_{\mathrm{air}} = 1{,}85\cdot 10^{-5}$ Pl :

$$u \approx \frac{1{,}3 \times 200 \times 9{,}81 \times 10^{-12}}{500 \times 1{,}85\cdot 10^{-5}}\ \mathrm{m\cdot s^{-1}}$$

$$\boxed{u \approx 2{,}8\cdot 10^{-7}\ \mathrm{m \cdot s^{-1}} \approx 0{,}3\ \mu\mathrm{m \cdot s^{-1}}}$$

La convection naturelle induit une vitesse verticale de l'ordre de $10^{-7}$ m·s⁻¹, négligeable devant les vitesses d'écoulement mesurées (de l'ordre du m·s⁻¹) : **pas de perturbation notable** de l'anémomètre à fil chaud — sauf à très faible vitesse d'écoulement, où $U$ devient comparable à $u$ (c'est précisément le domaine où la convection naturelle perturbe la mesure).

**II.3 — Profil de température le long du fil.** En régime stationnaire, $T_f = T_f(x)$ avec $-\ell/2 \le x \le \ell/2$. On pose $\theta_f(x) = T_f(x) - T_0$.

Bilan énergétique sur la tranche $\Sigma(x)$ entre $x$ et $x + dx$ : conduction dans le fil (conductivité $\lambda_f$), convection forcée $\delta Q_{\mathrm{conv}} = h\theta_f(x)\,dS_{\mathrm{lat}}\,dt$ avec $dS_{\mathrm{lat}} = \pi d\,dx$.

### Q23
#### Solution
Le flux conductif (loi de Fourier) en $x$ vaut $\varphi(x) = -\lambda_f S\,\dfrac{dT_f}{dx}$ avec $S = \pi d^2/4$ ; le transfert algébriquement reçu par la tranche pendant $dt$ est $[\varphi(x) - \varphi(x + dx)]\,dt \simeq -\varphi'(x)\,dx\,dt$, d'où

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
Avec $\ell_r=1/\sqrt{K_1}$, l'équation $\theta_f''-\theta_f/\ell_r^2=K_2$ admet la solution particulière constante $-K_2\ell_r^2$. La solution générale s'écrit

$$\theta_f(x) = A\,\mathrm{ch}(x/\ell_r)+B\,\mathrm{sh}(x/\ell_r)-K_2\ell_r^2.$$

En soustrayant les deux conditions $\theta_f(\pm\ell/2)=0$, on trouve $2B\,\mathrm{sh}(\ell/(2\ell_r))=0$, donc $B=0$. La condition en $\ell/2$ donne alors $A=K_2\ell_r^2/\mathrm{ch}(\ell/(2\ell_r))$, d'où

$$\boxed{\theta_f(x) = \theta_0\left(1 - \frac{\mathrm{ch}(x/\ell_r)}{\mathrm{ch}(\ell/(2\ell_r))}\right)}$$

$$\boxed{\theta_0 = -K_2\ell_r^2 = -\frac{K_2}{K_1}}$$

### Q27
#### Solution
Sur la figure 7, la courbe $\ell_r=\ell/20$ présente un large plateau proche de $\theta_f/\theta_0=1$, tandis que les profils pour $\ell_r=\ell/4$ et $\ell_r=\ell/2$ restent arrondis. Il faut donc **$\ell_r\ll\ell$** pour que la température soit quasi uniforme sur presque tout le fil. Aux deux extrémités, elle vaut nécessairement $T_0$.

**Sens physique.** La longueur $\ell_r$ caractérise la portée du refroidissement par conduction vers les broches froides. À une distance $s=\ell/2-|x|$ de la broche la plus proche, le rapport des cosinus hyperboliques de Q26 est voisin de $e^{-s/\ell_r}$ près de cette broche. L'écart au plateau devient donc faible au bout de quelques $\ell_r$.

## Partie III — Vélocimétrie laser à franges

**III.1 — Production de la figure d'interférences et résolution spatiale.** Deux faisceaux issus d'une même source laser ($\lambda_0 = 514{,}5$ nm dans l'air, fréquence $f_L$, pulsation $\omega_L$), inclinés de $\pm\alpha$ avec $\alpha = 6{,}0^\circ$ par rapport à l'axe $(Ox)$.

$\lVert \vec{k}_1 \rVert = \lVert \vec{k}_2 \rVert = 2\pi/\lambda_0$ ; champs $\vec{E}_1 = E_0\cos(\omega_L t - \vec{k}_1\cdot\vec{OM})\,\vec{e}_z$ et $\vec{E}_2 = E_0\cos(\omega_L t - \vec{k}_2\cdot\vec{OM})\,\vec{e}_z$.

### Q28
#### Solution
Les deux vecteurs d'onde sont dans le plan $(Oxy)$, tandis que les champs électriques restent dirigés selon $\vec e_z$. Chaque champ est donc perpendiculaire à sa direction de propagation et garde une direction fixe. Les deux ondes sont **transversales et polarisées rectilignement selon $\vec e_z$**.

### Q29
#### Solution
Le champ total est $\vec{E} = (\vec{E}_1 + \vec{E}_2)$ selon $\vec{e}_z$. L'éclairement $\mathcal{E} = \langle E^2 \rangle$ fait intervenir $\langle \cos(\omega_L t - \vec{k}_1\cdot\vec{OM})\cos(\omega_L t - \vec{k}_2\cdot\vec{OM}) \rangle$ ; avec $\cos a\cos b = \frac{1}{2}[\cos(a+b) + \cos(a-b)]$ (formulaire), le terme en $2\omega_L t$ a une moyenne nulle, donc :

$$\mathcal{E}(M) = \mathcal{E}_0 + \mathcal{E}_0 + E_0^2\cos\big((\vec{k}_1 - \vec{k}_2)\cdot\vec{OM}\big)$$

En posant $\mathcal E_0=E_0^2/2$, on retrouve

$$\boxed{\mathcal{E}(M) = 2\mathcal{E}_0\left(1 + \cos\big((\vec{k}_1 - \vec{k}_2)\cdot\vec{OM}\big)\right)}$$

### Q30
#### Solution
Sur la figure 9, le faisceau 1 descend et le faisceau 2 monte. Leurs vecteurs d'onde ont la même composante selon $x$ et des composantes opposées selon $y$. Ainsi,

$$\vec k_1-\vec k_2=-\frac{4\pi\sin\alpha}{\lambda_0}\vec e_y.$$

Pour une frange brillante, le cosinus vaut 1. En numérotant les franges dans le sens des $y$ croissants, on écrit $(\vec k_1-\vec k_2)\cdot\overrightarrow{OM}=-2p\pi$ avec $p\in\mathbb Z$. Les maxima forment donc des droites parallèles à $(Ox)$, d'équations

$$\boxed{y_p = p\,\frac{\lambda_0}{2\sin\alpha}}$$

L'interfrange vaut :

$$\Delta y = \frac{\lambda_0}{2\sin\alpha} = \frac{514{,}5\cdot 10^{-9}\ \mathrm{m}}{2\sin 6{,}0^\circ}$$

$$\boxed{\Delta y \approx 2{,}46\ \mu\mathrm{m}}$$

### Q31
#### Solution
Entre deux maxima successifs du signal, la particule parcourt un interfrange $\Delta y$ en une durée $1/f_d$. Ainsi,

$$\lvert v_y\rvert = f_d\,\Delta y \approx 2{,}45\cdot 10^6 \times 2{,}46\cdot 10^{-6}\ \mathrm{m\cdot s^{-1}}.$$

$$\boxed{\lvert v_y\rvert \approx 6{,}0\ \mathrm{m\cdot s^{-1}}}$$

Avec des franges fixes, les deux sens de parcours donnent la même fréquence. Le signe de $v_y$ reste indéterminé.

### Q32
#### Solution
Avant la lentille, le faisceau est quasi cylindrique, de diamètre $2W_0$. Après la lentille, son enveloppe se resserre jusqu'au foyer image $F'$, puis s'élargit symétriquement. La diffraction impose un rayon minimal $w_0$ non nul, mesuré de l'axe au bord du faisceau.

```text
              lentille
                 ^
   +-------------+---.                                 .---
   |             |    '----.                     .----'
   |             |         '----.           .----'
   |             |              '-----+-----'
2W0|             |                    | w0
   | ------------+--------------------+--------------------> x
   |             |                   F'
   |             |              .-----------.
   |             |         .----'           '----.
   |             |    .----'                     '----.
   +-------------+---'                                 '---
                 v
```

### Q33
#### Solution
Dans l'approximation des petits angles, le cône convergent a pour demi-ouverture $\varphi\simeq W_0/f'$. Par retour inverse de la lumière, cette ouverture est aussi celle que donne la diffraction à partir du rayon minimal $w_0$, soit, en ordre de grandeur, $\varphi\sim\lambda_0/w_0$. On en déduit

$$\boxed{w_0\sim\frac{\lambda_0 f'}{W_0}}$$

Sur la figure 9, la distance du point $(x,0)$ à chacun des axes des faisceaux est $|x|\sin\alpha$. Aux deux sommets du losange sur $(Ox)$, elle vaut $w_0$ et $|x|=\delta x/2$. Ainsi,

$$\boxed{\delta x=\frac{2w_0}{\sin\alpha}}$$

Pour $W_0=1$ mm et $f'=16$ cm, on estime $w_0\sim 82\ \mu\mathrm{m}$, d'où **$\delta x\sim 1{,}6\ \mathrm{mm}$**.

Le facteur numérique dépend de la définition du rayon. Si l'on précise le modèle en prenant les rayons d'un faisceau gaussien à $1/e^2$ de l'intensité sur l'axe, la demi-ouverture vaut $\lambda_0/(\pi w_0)$. Cette convention donne $w_0\approx 26\ \mu\mathrm{m}$ et $\delta x\approx 0{,}50\ \mathrm{mm}$.

Pour **augmenter la résolution spatiale** (diminuer $\delta x$) : augmenter l'angle $\alpha$, ou diminuer $w_0$ (distance focale $f'$ plus courte, ou faisceau incident $W_0$ plus large).

### Q34
#### Solution
- **Concentration trop faible** : les passages de particules sont rares, donc la mesure est intermittente et la puissance moyenne diffusée est faible.
- **Concentration trop élevée** : atténuation des faisceaux laser par diffusion (extinction), diffusion multiple, superposition des signaux de plusieurs particules présentes simultanément dans le volume de mesure (signal brouillé), voire modification de l'écoulement lui-même.

### Q35
#### Solution
Un **filtre interférentiel passe-bande** (ou, de manière équivalente, un **monochromateur à réseau de diffraction** associé à une fente) permet de sélectionner une longueur d'onde dans la lumière diffusée par la particule.

**III.2 — Détermination du sens d'écoulement du fluide.** Cellule de Bragg : céramique piézoélectrique émettant des ondes acoustiques planes de fréquence $f_S = 40$ MHz et de célérité $c_S = 4\,130$ m·s⁻¹ dans le cristal de GaP (indice $n_{\mathrm{GaP}} = 3{,}32$) ; le réseau acoustique de pas $\Lambda = c_S/f_S$ diffracte le faisceau laser (effet acousto-optique, réflexion sur des plans semi-réfléchissants).

### Q36
#### Solution
La fréquence du laser est conservée. Comme la célérité dans le cristal vaut $c/n_{\mathrm{GaP}}$, on obtient

$$\lambda = \frac{\lambda_0}{n_{\mathrm{GaP}}} = \frac{514{,}5\ \mathrm{nm}}{3{,}32}$$

$$\boxed{\lambda \approx 155\ \mathrm{nm}}$$

### Q37
#### Solution
Sur la figure 12, $\theta_B$ est mesuré par rapport aux plans du réseau. La projection de leur séparation $\Lambda$ sur chacun des deux trajets, à l'aller et au retour, donne un supplément de longueur $\Lambda\sin\theta_B$ pour le rayon réfléchi sur le plan le plus haut. La différence de marche optique à l'ordre 1 est donc

$$2n_{\mathrm{GaP}}\Lambda\sin\theta_B=\lambda_0.$$

Avec $\lambda=\lambda_0/n_{\mathrm{GaP}}$ et $\Lambda=c_S/f_S\approx 103\ \mu\mathrm{m}$, on en déduit

$$\sin\theta_B=\frac{\lambda}{2\Lambda}=\frac{\lambda f_S}{2c_S}.$$

Ainsi $\theta_B=\arcsin\!\left(\lambda f_S/(2c_S)\right)$. L'argument étant très petit, l'angle en radians est voisin de son sinus.

$$\theta_B \approx \frac{155\cdot 10^{-9} \times 40\cdot 10^6}{2 \times 4\,130} \approx 7{,}5\cdot 10^{-4}\ \mathrm{rad}$$

$$\boxed{\theta_B \approx 7{,}5\cdot 10^{-4}\ \mathrm{rad} \approx 0{,}043^\circ}$$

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

$$\frac{h}{\Lambda} = \frac{2h}{\lambda}\sin\theta_B$$

$$\boxed{\sin\theta_B = \frac{\lambda}{2\Lambda} = \frac{\lambda f_S}{2c_S}}$$

On retrouve bien l'expression de l'angle de Bragg de Q37.

### Q40
#### Solution
Avec la cellule de Bragg sur le trajet du premier faisceau, les deux ondes qui interfèrent ont pour fréquences $f_L' = f_L + f_S$ et $f_L$, d'où l'éclairement donné :

$$\mathcal{E}(M,t) = 2\mathcal{E}_0\left[1 + \cos\!\left(\frac{4\pi}{\lambda_0}\sin\alpha\left(y + \frac{\lambda_0 f_S}{2\sin\alpha}\,t\right)\right)\right]$$

Les franges brillantes vérifient $y_p(t) = p\dfrac{\lambda_0}{2\sin\alpha} - \dfrac{\lambda_0 f_S}{2\sin\alpha}\,t$ : elles **défilent selon $-\vec{e}_y$** à la vitesse :

$$\boxed{v_{\mathrm{franges}} = \frac{\lambda_0 f_S}{2\sin\alpha} = f_S\,\Delta y \approx 98{,}4\ \mathrm{m \cdot s^{-1}}}$$

### Q41
#### Solution
Pour $y(t)=y_0+v_y t$, la phase s'écrit $2\pi y_0/\Delta y+2\pi(f_S+v_y/\Delta y)t$. La fréquence mesurée est positive ou nulle, donc

$$\boxed{f_d=\left|f_S+\frac{v_y}{\Delta y}\right|}$$

Si $\lvert v_y\rvert<v_{\mathrm{franges}}=f_S\Delta y$, comme pour la vitesse de Q31, le terme entre barres est positif. **Le signe de $f_d-f_S$ est alors celui de $v_y$.**

- Si $f_d>f_S$, la particule va vers les $y$ croissants, à contresens des franges.
- Si $f_d<f_S$, elle va vers les $y$ décroissants, dans le sens des franges.
- Si $f_d=f_S$, sa composante $v_y$ est nulle.

Sans borne sur la vitesse, la valeur absolue peut rendre le sens ambigu.

## Bilan

- **Partie I (anémomètres mécaniques)** : moment d'une force et équilibre d'un solide pivotant (Q3–Q4, $U = \sqrt{mg\tan\theta_{\mathrm{eq}}/\mu} \approx 2{,}0$ m·s⁻¹) ; traînée en $U^2$ à grand nombre de Reynolds (Q2) ; couple aérodynamique d'un rotor à coupelles, vitesse de démarrage (frottement sec), distance d'étalonnage $\ell_0 \approx U/f_{\mathrm{eq}} \approx 1{,}3$ m (Q5–Q11) ; mesure de fréquence par bobine : $\Gamma_{\mathrm{res}} = \dfrac{U_m^2}{2R_{\mathrm{osc}}\omega} \approx 2\ \mu$N·m, négligeable (Q12).
- **Partie II (fil chaud)** : loi de King $\dfrac{R_f I^2}{R_f - R_0} = K(a_0 + b_0\sqrt{U})$ avec $K = \pi d\ell/(\gamma R_0)$, $R_0 \approx 141\ \Omega$ (Q13–Q16) ; la pente de $E_f(U)$ diminue à grande vitesse → précision moindre (Q17).

  Convection naturelle : $u \approx \rho_0(T_f-T_0)gd^2/(T_f\eta) \approx 2{,}8\cdot 10^{-7}$ m·s⁻¹, négligeable (Q18–Q22) ; profil de température $\theta_f(x) = \theta_0(1 - \mathrm{ch}(x/\ell_r)/\mathrm{ch}(\ell/(2\ell_r)))$, quasi uniforme si $\ell_r \ll \ell$ (Q23–Q27).
- **Partie III (vélocimétrie laser)** : interférences de deux ondes cohérentes polarisées parallèlement, interfrange $\Delta y = \lambda_0/(2\sin\alpha) \approx 2{,}46\ \mu$m, $\lvert v_y\rvert = f_d\Delta y \approx 6{,}0$ m·s⁻¹ (Q28–Q31) ; résolution spatiale $\delta x = 2w_0/\sin\alpha$ de l'ordre du millimètre avec $w_0$ de l'ordre de $\lambda_0 f'/W_0$ (Q32–Q33).

  Cellule de Bragg : $f_L' = f_L + f_S$, $\theta_B \approx \lambda f_S/(2c_S) \approx 7{,}5\cdot 10^{-4}$ rad, franges défilant à $v_{\mathrm{franges}} = f_S\Delta y \approx 98{,}4$ m·s⁻¹, le signe de $f_d - f_S$ donne le sens de l'écoulement pour $\lvert v_y\rvert<v_{\mathrm{franges}}$ (Q36–Q41).
