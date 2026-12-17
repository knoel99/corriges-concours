# Mines-Ponts MP — Physique 1 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Physique 1 du concours Mines-Ponts, filière MP, session 2019 (durée 3 h, calculatrice et tout dispositif électronique interdits), intitulée « Physique en arctique ». L'énoncé comporte 6 pages, deux parties indépendantes et 23 questions ; les notations, constantes et données numériques sont regroupées en fin d'énoncé (champ à l'équateur $B_E = 3{,}0\times10^{-5}$ T, rayon terrestre $R_T = 6{,}4\times10^{3}$ km), avec un formulaire sur les dipôles magnétiques. On utilise aussi $g_0 = 9{,}8$ m·s⁻², $\mu_0 = 4\pi\times10^{-7}$ H·m⁻¹ et $\ln 20 \simeq 3{,}0$. Applications numériques à 2 chiffres significatifs.

- **Partie I — Pôles géographiques et magnétiques** (Q1 à Q11) : modèle dipolaire du champ géomagnétique (boussole, composante horizontale mesurée par les oscillations, déclinaison magnétique) puis modèle autodynamo du noyau (forces de Laplace sur un disque tournant, équations couplées courant/vitesse, intégrale première $H$, stabilité des équilibres).
- **Partie II — La glace de la banquise** (Q12 à Q23) : mécanique du traîneau à chiens (transmission de la tension par une corde, pente, démarrage, régime permanent, virage circulaire) puis croissance hivernale de l'épaisseur de glace (équation de diffusion, régime quasi statique, résistances thermiques, schéma électrique équivalent, loi de croissance à deux régimes).

Notions mobilisées : électromagnétisme (dipôle magnétique, énergie potentielle et couple, champ créé par un dipôle, forces de Laplace, f.é.m. induite par rotation), mécanique (oscillateur harmonique, frottement de Coulomb, mouvement circulaire uniforme), thermique (loi de Fourier, équation de la diffusion, résistances thermiques en série, loi de Newton, chaleur latente de fusion).

Les figures de l'énoncé sont des schémas dont le texte fournit tous les éléments nécessaires ; chaque question est résoluble à partir du texte seul.

## Partie I — Pôles géographiques et magnétiques

**I.A — Boussole, champ géomagnétique et dipôle central**

### Q1
#### Solution
L'aiguille est un dipôle magnétique de moment $\vec{m}$ soumis au champ $\vec{B}$ par le couple $\vec{\Gamma} = \vec{m}\wedge\vec{B}$ et l'énergie potentielle $E_p = -\vec{m}\cdot\vec{B}$. Dans le plan horizontal, à l'équilibre, $\vec{m}$ s'aligne sur la projection horizontale de $\vec{B}$ ; dans l'hémisphère nord, cette composante horizontale pointe vers le nord (géographique, confondu ici avec le magnétique) : **la boussole indique le nord**.

Stabilité : avec $\theta$ écart angulaire dans le plan horizontal, $E_p = -m B_h \cos\theta$ où $B_h$ est la composante horizontale de $\vec{B}$. La dérivée seconde $E_p''(0) = m B_h > 0$ : $\theta = 0$ est un **minimum** d'énergie, l'équilibre est **stable** ($\theta = \pi$ est instable).

### Q2
#### Solution
Théorème du moment cinétique selon $(\Delta)$ pour les petites oscillations autour de l'équilibre :

$$I\frac{d^2\theta}{dt^2} = -m B_h \sin\theta \approx -m B_h\,\theta$$

Oscillateur harmonique de pseudo-période $\tau_{osc} = 2\pi\sqrt{I/(m B_h)}$, d'où :

$$\boxed{B_h = \frac{4\pi^2 I}{m\,\tau_{osc}^2}}$$

**On détermine la composante horizontale $B_h$ du champ géomagnétique** (sa projection dans le plan horizontal local).

### Q3
#### Solution
Champ créé par le dipôle $\vec{M} = M_0\vec{e_z}$ placé en O, au point P de la surface ($r = R_T$) :

$$\vec{B}(P) = \frac{\mu_0}{4\pi}\left(\frac{3(\vec{M}\cdot\vec{e_r})\vec{e_r} - \vec{M}}{R_T^3}\right)$$

avec $\vec{M}\cdot\vec{e_r} = M_0\cos\theta$, ce qui donne :

$$\boxed{\vec{B}(P) = \frac{\mu_0 M_0}{4\pi R_T^3}\left(2\cos\theta\,\vec{e_r} + \sin\theta\,\vec{e_\theta}\right)}$$

soit, avec la latitude $\lambda = \pi/2 - \theta$ : $2\cos\theta = 2\sin\lambda$ et $\sin\theta = \cos\lambda$.

### Q4
#### Solution
À l'équateur ($\theta = \pi/2$) : $\vec{B} = \dfrac{\mu_0 M_0}{4\pi R_T^3}\,\vec{e_\theta}$, horizontale. Cette composante doit être dirigée vers le nord géographique, c'est-à-dire selon $-\vec{e_\theta}$ (car $\vec{e_\theta}$ pointe vers le sud), avec la norme $B_E$ ; il faut donc $\dfrac{\mu_0 M_0}{4\pi R_T^3} = -B_E$, soit **$M_0 < 0$** :

$$\boxed{M_0 = -\frac{4\pi R_T^3 B_E}{\mu_0} = -10^{7}\,R_T^3 B_E \approx -7{,}9\times10^{22}\ \text{A·m}^2}$$

Aux pôles ($\theta = 0$ ou $\pi$) : $|\vec{B}| = 2 B_E$ :

$$\boxed{B_{\text{pôles}} = 2B_E = 6{,}0\times10^{-5}\ \text{T}}$$

Au pôle nord, $\vec{B}$ est vertical dirigé **vers le bas** (vers le sol) ; au pôle sud, vertical dirigé **vers le haut** (vers le ciel).

### Q5
#### Solution
Avec $C = \dfrac{\mu_0 M_0}{4\pi R_T^3} = -B_E < 0$ : composante verticale (vers le haut) $B_r = 2C\cos\theta$ et composante horizontale vers le nord $-B_\theta = -C\sin\theta$. La déclinaison $D$ (positive vers le haut) vérifie :

$$\tan D = \frac{B_r}{-B_\theta} = \frac{2C\cos\theta}{-C\sin\theta} = -2\cot\theta$$

$$\boxed{\tan D = -2\tan\lambda}$$

Dans l'hémisphère nord ($\lambda > 0$) : **$D < 0$** (le champ plonge vers le sol). La courbe $D(\lambda) = -\arctan(2\tan\lambda)$ décroît de $+90°$ (pôle sud, $\lambda = -90°$) à $-90°$ (pôle nord, $\lambda = +90°$), en passant par $0$ à l'équateur.

Près des pôles, la composante horizontale $B_h = |\vec{B}|\cos D$ tend vers 0 : le couple de rappel $m B_h\sin\theta$ devient négligeable devant les frottements et les perturbations, l'aiguille n'est plus guidée — **les boussoles « s'affolent » à proximité des pôles**.

Hémisphère : avec la seule boussole à axe vertical décrite, **non** (la projection horizontale indique le nord dans les deux hémisphères). En revanche, si l'aiguille peut aussi s'incliner (boussole d'inclinaison), le signe de $D$ renseigne : $D < 0$ dans l'hémisphère nord (l'extrémité nord plonge vers le bas), $D > 0$ dans l'hémisphère sud.

**I.B — Modèle autodynamo et fluctuations du champ**

### Q6
#### Solution
Par symétrie de révolution du dispositif autour de $(O,\vec{e_z})$, le champ créé par les N spires en un point P du disque (situé dans le plan des spires) est porté par l'axe :

$$\vec{B}(P) = B_z(r)\,\vec{e_z}$$

Avec le sens positif de $i$ cohérent avec le courant allant de A vers O dans le disque (règle de la main droite pour les spires), $B_z$ et $i$ sont de signes opposés, de sorte que $M_{r_{max}} = -\dfrac{1}{i}\displaystyle\int_0^{r_{max}} r\,\vec{e_z}\cdot\vec{B}(P)\,dr$ est positif :

$$\boxed{M_a > M_b > 0}$$

($M_a > M_b$ car l'intégrale s'étend de 0 à $a > b$ avec un intégrande de signe constant.)

Le flux propre à travers les N spires vaut $\Phi = 2\pi N\displaystyle\int_0^a r\,(-B_z)\,dr = 2\pi N\, i\, M_a$, d'où l'inductance propre :

$$\boxed{L = \frac{\Phi}{i} = 2\pi N M_a}$$

### Q7
#### Solution
Élément de longueur $dr$ situé à la distance $r$ de O, parcouru de A vers O : $d\vec{\ell} = -dr\,\vec{e_r}$. Force de Laplace :

$$d\vec{F}_L = i\,d\vec{\ell}\wedge\vec{B} = i\,B_z(r)\,dr\,\vec{e_\phi}$$

Moment par rapport à O : $d\vec{\Gamma} = r\vec{e_r}\wedge d\vec{F}_L = r\,i\,B_z(r)\,dr\,\vec{e_z}$. Au total, avec $\displaystyle\int_0^b r B_z\,dr = -i M_b$ :

$$\boxed{\vec{\Gamma}_L = -M_b\, i^2\,\vec{e_z}}$$

soit $\Gamma_L = \vec{\Gamma}_L\cdot\vec{e_z} = -M_b i^2 < 0$ : **couple résistant** (il freine le disque), ce qui reste vrai pour une répartition arbitraire du courant de A vers O, comme admis par l'énoncé.

### Q8
#### Solution
Conservation de la puissance lors de la conversion électromécanique : la puissance électrique fournie par la f.é.m. induite égale la puissance mécanique du couple de Laplace (au signe près) :

$$e(t)\,i(t) = -\Gamma_L\,\omega(t) = M_b\,i^2\omega$$

$$\boxed{e(t) = M_b\, i(t)\,\omega(t)}$$

### Q9
#### Solution
Loi des mailles dans le circuit (f.é.m. induite $e$, résistance $R$, inductance $L$) :

$$L\frac{di}{dt} + R i = e = M_b\, i\,\omega$$

$$\boxed{\frac{di}{dt} = i\left(\frac{M_b}{L}\omega - \frac{R}{L}\right)}$$

Théorème du moment cinétique appliqué au disque selon $(O,\vec{e_z})$ (couple moteur $\Gamma_0$, couple de Laplace $\Gamma_L$) :

$$I\frac{d\omega}{dt} = \Gamma_0 + \Gamma_L = \Gamma_0 - M_b i^2$$

$$\boxed{\frac{d\omega}{dt} = \frac{\Gamma_0}{I} - \frac{M_b}{I}\,i^2}$$

D'où, toutes positives :

$$\boxed{\alpha = \frac{M_b}{L}}$$

$$\boxed{\beta = \frac{R}{L}}$$

$$\boxed{\gamma = \frac{\Gamma_0}{I}}$$

$$\boxed{\delta = \frac{M_b}{I}}$$

### Q10
#### Solution
$H(\omega,i) = \dfrac{I}{2}\omega^2 + \dfrac{L}{2}i^2 - \dfrac{L\Gamma_0}{M_b}\ln\dfrac{i}{i_0} - \dfrac{IR}{M_b}\omega$. En dérivant et en injectant les équations de Q9 ($\dot\imath/i = \alpha\omega - \beta = (M_b\omega - R)/L$, $\dot\omega = \gamma - \delta i^2 = (\Gamma_0 - M_b i^2)/I$), tous les termes se compensent :

$$\boxed{\frac{dH}{dt} = 0}$$

**$H$ est une intégrale première** du système : c'est la fonction « énergie » (hamiltonienne) de la dynamo, conservée au cours du mouvement.

Points où $\nabla H = 0$ : $\partial H/\partial\omega = I\omega - IR/M_b = 0$ et $\partial H/\partial i = Li - L\Gamma_0/(M_b i) = 0$, soit (pour $i > 0$) :

$$\boxed{\omega^* = \frac{R}{M_b}}$$

$$\boxed{i^* = \sqrt{\frac{\Gamma_0}{M_b}}}\quad (i > 0)$$

Ce sont exactement les points d'équilibre du système ($di/dt = d\omega/dt = 0$) : les **régimes permanents de la dynamo**, où le courant et la vitesse de rotation — donc le champ géomagnétique — sont constants.

### Q11
#### Solution
À un changement d'échelle près ($x \propto i$, $y \propto \omega - \omega^*$), $H$ a la même structure que $f(x,y) = \frac{x^2}{2} + \frac{y^2}{2} - \ln x - y$ de la figure 3. $f$ admet un unique point critique $(1,1)$, minimum strict (Hessienne $\mathrm{diag}(2,1) > 0$), avec $f(1,1) = 0$ ; les courbes de niveau tracées ($c = 0{,}0$ à $0{,}9$) sont des **ovales fermés** autour de ce minimum.

L'équilibre $(i^*, \omega^*)$ est donc un **centre** : il est **stable** (au sens de Lyapunov, mais pas asymptotiquement stable), entouré de trajectoires fermées. Sur la portion de plan de phase représentée (figure 3, $i > 0$), $i$ et $\omega$ **oscillent périodiquement autour de leurs valeurs d'équilibre** : le modèle autodynamo rend ainsi compte de **fluctuations périodiques du champ géomagnétique** autour d'une valeur moyenne. Il n'y a pas d'inversion du champ dans ce modèle : $H \to +\infty$ quand $i \to 0^+$, les trajectoires ne peuvent pas atteindre l'axe $i = 0$.

## Partie II — La glace de la banquise

**II.A — Un traîneau sur la glace**

### Q12
#### Solution
Considérons un élément de corde de masse nulle, entre deux points voisins. Le principe fondamental de la dynamique s'écrit $\sum\vec{F} = dm\,\vec{a} = \vec{0}$ : les deux tensions appliquées à ses extrémités (plus d'éventuelles actions de contact) sont opposées. La corde étant souple et tendue, ces tensions sont **colinéaires à la corde** (à sa tangente locale). La tension se transmet donc le long de la corde, **de même norme**, dirigée selon la corde.

### Q13
#### Solution
Bilan sur le traîneau en projection sur la direction de la pente ascendante (réaction normale $N = Mg\cos\alpha$, frottement $\mu_d N$) :

$$M\frac{dv}{dt} = F - Mg\sin\alpha - \mu_d Mg\cos\alpha = F - (\mu_d + \tan\alpha)\,Mg\cos\alpha$$

soit, avec $N = Mg\cos\alpha$ :

$$\boxed{\mu'_d = \mu_d + \tan\alpha}$$

Le mouvement sur la pente se ramène au mouvement horizontal ($M\,dv/dt = F - \mu'_d N$) avec $\mu_d$ remplacé par $\mu'_d$.

### Q14
#### Solution
Au démarrage (trajet horizontal, $\alpha = 0$), il faut vaincre le frottement statique maximal :

$$F_0 > \mu_s M g$$

$$\boxed{F_{0,\min} = \mu_s M g = 8{,}0\times10^{-2}\times 5{,}0\times10^{2}\times 9{,}8 \approx 3{,}9\times10^{2}\ \text{N}}$$

### Q15
#### Solution
Équation du mouvement horizontal : $M\,dv/dt = F_0 - \beta v - \mu_d M g$. Le régime permanent $v_0$ vérifie $F_0 = \beta v_0 + \mu_d M g$. Partant de $v(0) = 0$ : $v(t) = v_0\left(1 - e^{-\beta t/M}\right)$. La condition $v(t_1) = 0{,}95\,v_0$ donne $e^{-\beta t_1/M} = 0{,}05$, soit $\beta t_1/M = \ln 20$ :

$$\boxed{\beta = \frac{M\ln 20}{t_1} = \frac{5{,}0\times10^{2}\times 3{,}0}{5} = 3{,}0\times10^{2}\ \text{kg·s}^{-1}}$$

$$\boxed{F_0 = \beta v_0 + \mu_d M g = 3{,}0\times10^{2}\times 3 + 5{,}0\times10^{-2}\times5{,}0\times10^{2}\times9{,}8 \approx 1{,}1\times10^{3}\ \text{N}}$$

### Q16
#### Solution
En courbe à plat, à vitesse constante $v_0$ (cercle de rayon $R$, réaction normale $N = Mg$) : la composante tangentielle de la tension équilibre le frottement, la composante normale fournit la force centripète :

$$T\cos\theta = \mu_d M g$$

$$T\sin\theta = \frac{M v_0^2}{R}$$

D'où :

$$\boxed{\tan\theta = \frac{v_0^2}{\mu_d g R}}$$

$$\boxed{T = \sqrt{(\mu_d M g)^2 + \left(\frac{M v_0^2}{R}\right)^2}}$$

(En courbe, $T$ dépasse la valeur en ligne droite $F_0 - \beta v_0 = \mu_d Mg$ : les chiens doivent tirer plus fort pour maintenir $v_0$.)

**II.B — Croissance hivernale de l'épaisseur de glace**

### Q17
#### Solution
Bilan thermique de la tranche de glace comprise entre les altitudes $z$ et $z + \delta z$ (masse $\rho_g S\,\delta z$), avec le flux de Fourier $\Phi(z,t) = -\lambda_g S\,\partial T_g/\partial z$ :

$$\rho_g c_g S\,\delta z\,\frac{\partial T_g}{\partial t} = \Phi(z,t) - \Phi(z+\delta z,t) = -\frac{\partial\Phi}{\partial z}\,\delta z$$

$$\boxed{\rho_g c_g\,\frac{\partial T_g}{\partial t} = \lambda_g\,\frac{\partial^2 T_g}{\partial z^2}}$$

C'est l'équation de la **diffusion thermique**, de diffusivité $D_g = \lambda_g/(\rho_g c_g)$.

### Q18
#### Solution
Par analyse dimensionnelle (ou marche aléatoire), le temps de diffusion sur une hauteur $\Delta z$ est :

$$\boxed{\Delta t \sim \frac{(\Delta z)^2}{D_g} = \frac{\rho_g c_g (\Delta z)^2}{\lambda_g}}$$

Le profil dans la glace est quasi statique si le temps de diffusion à travers toute l'épaisseur, $\tau_d = z_g^2/D_g$, est très petit devant le temps caractéristique de croissance $z_g/v_g$ :

$$\frac{z_g}{v_g} \gg \frac{z_g^2}{D_g} \iff v_g \ll \frac{D_g}{z_g}$$

« Assez lentement » signifie donc : croissance telle que $v_g z_g/D_g \ll 1$ — la diffusion est quasi instantanée à l'échelle de la variation d'épaisseur.

### Q19
#### Solution
Résistance thermique d'une couche d'épaisseur $e$, de conductivité $\lambda$, pour une aire $S$ (loi de Fourier) :

$$\boxed{R_g = \frac{z_g}{\lambda_g S}}$$

$$\boxed{R_e = \frac{e}{\lambda_e S}}$$

### Q20
#### Solution
Loi de Newton à l'interface air-glace : $|P_u| = h|T_s - T_2|$ par unité d'aire, soit $|\Phi| = hS\,|T_s - T_2|$ pour l'aire $S$. Par analogie ($\Phi$ = courant, $T$ = potentiel, $R = \Delta T/\Phi$) :

$$\boxed{R_i = \frac{1}{h S}}$$

### Q21
#### Solution
Quand l'épaisseur de glace croît de $dz_g$ pendant $dt$, la masse $dm = \rho_g S\,dz_g$ d'eau à $T_0 = 0°$C cristallise et libère la chaleur latente $dQ = l_f\,dm$. Le flux de chaleur à évacuer à travers la glace est donc :

$$\boxed{\Phi = \frac{dQ}{dt} = \rho_g l_f S\, v_g}$$

$$\boxed{v_g = \frac{dz_g}{dt}}$$

C'est le « courant » $\Phi$ du générateur de courant du schéma électrique équivalent de la figure 6 (résistances $R_e$, $R_g$, $R_i$ entre les « potentiels » $T_1$, $T_0$, $T_s$, $T_2$ ; le dipôle D maintient le nœud de gel à $T_0$ sans appel de courant).

### Q22
#### Solution
En régime quasi permanent, le flux latent est évacué de la base de la glace (à $T_0$) vers l'air (à $T_2$) à travers $R_g$ et $R_i$ en série ; sous l'hypothèse de l'énoncé ($\lambda_e/e$ très supérieur à $\lambda_g/z_g + h$), la couche d'eau, très conductrice, maintient la base de la glace à $T_0$ sans intervenir dans le bilan :

$$\rho_g l_f S\,\frac{dz_g}{dt} = \frac{T_0 - T_2}{R_g + R_i} = \frac{S\,\lambda_g h\,(T_0-T_2)}{\lambda_g + h z_g}$$

$$\boxed{\frac{dz_g}{dt} = \frac{\lambda_g h\,(T_0-T_2)}{\rho_g l_f\,(\lambda_g + h z_g)}}$$

Intégration avec $z_g(0) = 0$ : $\lambda_g z_g + \dfrac{h}{2}z_g^2 = \dfrac{\lambda_g h (T_0-T_2)}{\rho_g l_f}\,t$, soit :

$$\boxed{z_g^2 + \frac{2\lambda_g}{h}\,z_g = \frac{2\lambda_g (T_0-T_2)}{\rho_g l_f}\,t}$$

sous la forme annoncée $z_g^2 + \tau_g\ell_g z_g = \ell_g^2 t$ avec $\ell_g^2 = \dfrac{2\lambda_g(T_0-T_2)}{\rho_g l_f}$ et $\tau_g\ell_g = \dfrac{2\lambda_g}{h}$ (soit $\tau_g = \dfrac{2\lambda_g}{h\,\ell_g}$).

### Q23
#### Solution
Racine positive de l'équation du second degré :

$$\boxed{z_g(t) = -\frac{\lambda_g}{h} + \sqrt{\left(\frac{\lambda_g}{h}\right)^2 + \frac{2\lambda_g(T_0-T_2)}{\rho_g l_f}\,t}}$$

Deux régimes successifs, de raccordement à $t^* = \dfrac{\lambda_g\rho_g l_f}{2h^2(T_0-T_2)}$ (où $z_g = \lambda_g/h$) :

- **début** ($z_g \ll \lambda_g/h$, $t \ll t^*$) — croissance en **racine carrée** (loi de Stefan) : la conduction dans la glace ($R_g$) domine, la résistance d'interface est négligeable ; tangente verticale à l'origine :

$$\boxed{z_g \approx \sqrt{\frac{2\lambda_g(T_0-T_2)}{\rho_g l_f}\,t}}$$

- **fin** ($z_g \gg \lambda_g/h$, $t \gg t^*$) — croissance **linéaire** en $t$ : c'est la résistance d'interface $R_i$ (loi de Newton) qui limite, la glace étant devenue très épaisse :

$$\boxed{z_g \approx \frac{h(T_0-T_2)}{\rho_g l_f}\,t - \frac{\lambda_g}{h}}$$

La courbe $z_g(t)$ est donc convexe, en racine à l'origine, et admet pour asymptote la droite de pente $\dfrac{h(T_0-T_2)}{\rho_g l_f}$.

## Bilan

- **Partie I.A (dipôle terrestre)** : la boussole mesure la composante horizontale $B_h = 4\pi^2 I/(m\tau_{osc}^2)$ ; champ dipolaire $\vec{B} = \frac{\mu_0 M_0}{4\pi R_T^3}(2\cos\theta\vec{e_r} + \sin\theta\vec{e_\theta})$ avec $M_0 \approx -7{,}9\times10^{22}$ A·m², champ double aux pôles ($6{,}0\times10^{-5}$ T, vertical, plongeant au nord) ; déclinaison $\tan D = -2\tan\lambda$, négative au nord.
- **Partie I.B (autodynamo)** : $L = 2\pi N M_a$, couple de Laplace $\Gamma_L = -M_b i^2$, f.é.m. $e = M_b i\omega$ ; système $di/dt = i(\alpha\omega-\beta)$, $d\omega/dt = \gamma - \delta i^2$ avec $\alpha = M_b/L$, $\beta = R/L$, $\gamma = \Gamma_0/I$, $\delta = M_b/I$ ; $H$ intégrale première, équilibre $(i^*, \omega^*) = (\sqrt{\Gamma_0/M_b}, R/M_b)$, centre stable → fluctuations périodiques sans inversion.
- **Partie II.A (traîneau)** : corde = transmission intégrale d'une tension colinéaire ; pente $\mu'_d = \mu_d + \tan\alpha$ ; démarrage $F_{0,\min} = \mu_s Mg \approx 3{,}9\times10^{2}$ N ; $\beta = M\ln20/t_1 = 3{,}0\times10^{2}$ kg·s⁻¹, $F_0 \approx 1{,}1\times10^{3}$ N ; virage : $\tan\theta = v_0^2/(\mu_d g R)$, $T = \sqrt{(\mu_d Mg)^2 + (Mv_0^2/R)^2}$.
- **Partie II.B (glace)** : diffusion $\rho_g c_g\partial_t T_g = \lambda_g\partial_z^2 T_g$ ; quasi-statique si $v_g \ll D_g/z_g$ ; $R_g = z_g/(\lambda_g S)$, $R_e = e/(\lambda_e S)$, $R_i = 1/(hS)$ ; $\Phi = \rho_g l_f S v_g$ ; loi de croissance $z_g^2 + (2\lambda_g/h)z_g = \frac{2\lambda_g(T_0-T_2)}{\rho_g l_f}t$ — régime de Stefan en $\sqrt{t}$ puis régime linéaire.
- **Méthodes à retenir** : énergie potentielle d'un dipôle pour la stabilité ; oscillateur harmonique pour la mesure d'un champ ; loi des mailles + théorème du moment cinétique pour le couplage électromécanique ; intégrale première et portrait de phase pour la stabilité ; analogie électro-thermique pour la croissance de la glace.
- **Limites** : les figures (boussole, autodynamo, trajectoire, banquise, circuit équivalent, coordonnées) sont des schémas décrits par le texte ; toutes les réponses sont déduites du texte, rien n'a été inventé.
