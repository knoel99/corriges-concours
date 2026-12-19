# Mines-Ponts MP — Physique 1 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Opus 5.5 | max · standard | 19/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c52245ef4d18da9cd5f6b619cbb2866429566a10#diff-f8e0ff4c06e5d5aebfaa47742f4fe4b0dd344b5333064bfd48ac9e40540fc3c6) |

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

Oscillateur harmonique ; le frottement du pivot étant faible, la pseudo-période se confond avec la période propre $\tau_{osc} = 2\pi\sqrt{I/(m B_h)}$, d'où :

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

Dans l'hémisphère nord ($\lambda > 0$) : **$D < 0$** (le champ plonge vers le sol). La courbe $D(\lambda) = -\arctan(2\tan\lambda)$ décroît de $+90°$ (pôle sud, $\lambda = -90°$) à $-90°$ (pôle nord, $\lambda = +90°$), en passant par $0$ à l'équateur. Elle est impaire, de pente $dD/d\lambda = -2/(\cos^2\lambda + 4\sin^2\lambda)$. Cette pente vaut $-2$ à l'équateur et $-1/2$ aux pôles : la courbe est plus raide que la seconde bissectrice au centre, plus plate aux extrémités.

Près des pôles, la composante horizontale $B_h = |\vec{B}|\cos D$ tend vers 0 : le couple de rappel $m B_h\sin\theta$ devient négligeable devant les frottements et les perturbations, l'aiguille n'est plus guidée — **les boussoles « s'affolent » à proximité des pôles**.

Hémisphère : avec la seule boussole à axe vertical décrite, **non** (la projection horizontale indique le nord dans les deux hémisphères). En revanche, si l'aiguille peut aussi s'incliner (boussole d'inclinaison), le signe de $D$ renseigne : $D < 0$ dans l'hémisphère nord (l'extrémité nord plonge vers le bas), $D > 0$ dans l'hémisphère sud.

**I.B — Modèle autodynamo et fluctuations du champ**

### Q6
#### Solution
Le champ est dû pour l'essentiel aux N spires ($N \gg 1$). Leur plan, qui contient P, est un plan de symétrie de ces courants : le champ magnétique y est perpendiculaire. En P :

$$\vec{B}(P) = B_z(r)\,\vec{e_z}$$

Avec le sens positif de $i$ cohérent avec le courant allant de A vers O dans le disque (règle de la main droite pour les spires), $B_z$ et $i$ sont de signes opposés, de sorte que $M_{r_{max}} = -\dfrac{1}{i}\displaystyle\int_0^{r_{max}} r\,\vec{e_z}\cdot\vec{B}(P)\,dr$ est positif :

$$\boxed{M_a > M_b > 0}$$

($M_a > M_b$ car l'intégrale s'étend de 0 à $a > b$ avec un intégrande de signe constant : à l'intérieur des spires, $B_z$ garde le signe du champ au centre. C'est ce signe de $M_b$ qui rend positives les constantes de Q9.)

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

**$H$ est une intégrale première** du système : elle reste constante au cours du mouvement, et les trajectoires dans le plan $(i,\omega)$ sont ses lignes de niveau. Elle joue le rôle d'une énergie (elle contient $\frac12 I\omega^2$ et $\frac12 Li^2$), mais ce n'est pas l'énergie du système, qui varie (couple moteur, effet Joule).

Points où $\nabla H = 0$ : $\partial H/\partial\omega = I\omega - IR/M_b = 0$ et $\partial H/\partial i = Li - L\Gamma_0/(M_b i) = 0$, soit deux points symétriques :

$$\boxed{\omega^* = \frac{R}{M_b}}$$

$$\boxed{i^* = \pm\sqrt{\frac{\Gamma_0}{M_b}}}$$

Ce sont exactement les points d'équilibre du système ($di/dt = d\omega/dt = 0$) : les **régimes permanents de la dynamo**, où le courant et la vitesse de rotation — donc le champ géomagnétique — sont constants. Le système et $H$ étant invariants par $i \to -i$, les deux équilibres ont même vitesse et des courants opposés : ce sont les **deux polarités possibles du champ géomagnétique** (normale et inversée).

### Q11
#### Solution
Avec $x = i/i^*$ et $y = \omega/\omega^*$ (où $i^* > 0$) :

$$H = \frac{L\Gamma_0}{M_b}\left(\frac{x^2}{2} - \ln x\right) + \frac{IR^2}{M_b^2}\left(\frac{y^2}{2} - y\right) + \text{cste}$$

À des facteurs d'échelle près sur chaque variable, c'est la structure de $f(x,y) = \frac{x^2}{2} + \frac{y^2}{2} - \ln x - y$ de la figure 3 (proportionnalité exacte si $L\Gamma_0 M_b = IR^2$). $f$ admet un unique point critique $(1,1)$, minimum strict (Hessienne $\mathrm{diag}(2,1) > 0$), avec $f(1,1) = 0$ ; les courbes de niveau tracées ($c = 0{,}01$ à $0{,}9$) sont des **ovales fermés** autour de ce minimum.

L'équilibre $(i^*, \omega^*)$ est donc un **centre** : il est **stable** (au sens de Lyapunov, mais pas asymptotiquement stable), entouré de trajectoires fermées. Sur la portion de plan de phase représentée (figure 3, $i > 0$), $i$ et $\omega$ **oscillent périodiquement autour de leurs valeurs d'équilibre** : le modèle autodynamo rend ainsi compte de **fluctuations périodiques du champ géomagnétique** autour d'une valeur moyenne. L'équilibre symétrique $(-i^*, \omega^*)$, hors de la portion représentée, est de même nature par invariance $i \to -i$ : le champ de polarité inversée est lui aussi stable. Il n'y a pas d'inversion du champ dans ce modèle : $H \to +\infty$ quand $i \to 0^+$, les trajectoires ne peuvent pas atteindre l'axe $i = 0$.

## Partie II — La glace de la banquise

**II.A — Un traîneau sur la glace**

### Q12
#### Solution
Considérons un élément de corde entre deux points voisins $P_1$ et $P_2$. Son poids est négligeable et il ne subit que les tensions $\vec{T}_1$ et $\vec{T}_2$ exercées par les parties voisines en $P_1$ et $P_2$. Sa masse étant nulle, sa quantité de mouvement et son moment cinétique le sont aussi :

- principe fondamental de la dynamique : $\vec{T}_1 + \vec{T}_2 = \vec{0}$, les deux tensions sont opposées et **de même norme** : la tension se transmet le long de la corde ;
- théorème du moment cinétique en $P_1$ : $\overrightarrow{P_1P_2}\wedge\vec{T}_2 = \vec{0}$, donc $\vec{T}_2$ (et $\vec{T}_1 = -\vec{T}_2$) est **colinéaire à $\overrightarrow{P_1P_2}$**, c'est-à-dire à la corde.

### Q13
#### Solution
Bilan sur le traîneau en projection sur la direction de la pente ascendante (traction $F$ parallèle à la pente, réaction normale $N = Mg\cos\alpha$, frottement $\mu_d N$ vers le bas de la pente) :

$$M\frac{dv}{dt} = F - Mg\sin\alpha - \mu_d Mg\cos\alpha$$

À l'horizontale, l'équation est $M\,dv/dt = F - \mu_d Mg$. Les deux ont la même forme, $M\,dv/dt = F - \mu'_d Mg$, avec :

$$\boxed{\mu'_d = \mu_d\cos\alpha + \sin\alpha}$$

soit, pour une faible pente ($\cos\alpha \simeq 1$, $\sin\alpha \simeq \alpha$), $\mu'_d \simeq \mu_d + \alpha$. Rapporté à la réaction réelle $N = Mg\cos\alpha$, le frottement effectif s'écrit aussi $(\mu_d + \tan\alpha)N$, ce qui revient au même au premier ordre en $\alpha$.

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

Pour que $T_g$ ne dépende pratiquement plus du temps, il faut attendre quelques fois la durée de diffusion sur toute l'épaisseur de glace, $\tau_d = \rho_g c_g z_g^2/\lambda_g = z_g^2/D_g$ : le régime transitoire est alors éteint. Le profil reste ensuite quasi statique si l'épaisseur varie peu pendant $\tau_d$, c'est-à-dire si $\tau_d$ est très petit devant le temps caractéristique de croissance $z_g/v_g$ :

$$\frac{z_g}{v_g} \gg \frac{z_g^2}{D_g} \iff v_g \ll \frac{D_g}{z_g}$$

« Assez lentes » signifie donc : croissance telle que $v_g z_g/D_g \ll 1$ — la diffusion est quasi instantanée à l'échelle de la variation d'épaisseur.

### Q19
#### Solution
En régime stationnaire (ou quasi statique), le flux $\Phi$ qui traverse une couche est uniforme et le profil de température y est affine. On définit la résistance thermique, comme en électricité, par $R_{th} = \Delta T/\Phi$, où $\Delta T$ est l'écart de température entre les deux faces. Pour une couche d'épaisseur $\ell$ et de conductivité $\lambda$, la loi de Fourier donne $\Phi = \lambda S\,\Delta T/\ell$. D'où, pour l'aire $S$ :

$$\boxed{R_g = \frac{z_g}{\lambda_g S}}$$

$$\boxed{R_e = \frac{e}{\lambda_e S}}$$

### Q20
#### Solution
Loi de Newton à l'interface air-glace : $|P_u| = h|T_s - T_2|$ par unité d'aire, soit $|\Phi| = hS\,|T_s - T_2|$ pour l'aire $S$. Par analogie ($\Phi$ = courant, $T$ = potentiel, $R = \Delta T/\Phi$) :

$$\boxed{R_i = \frac{1}{h S}}$$

### Q21
#### Solution
Analogie électrique (températures ↔ potentiels, flux thermiques ↔ courants) : en régime quasi permanent, chaque couche se comporte comme une résistance (Q19-Q20), traversée par un flux uniforme.

- L'eau refroidie, entre $T_1$ (en profondeur) et $T_0$ (base de la glace), conduit vers le haut le flux $\Phi_e = (T_1 - T_0)/R_e$.
- La glace puis l'interface air-glace, en série entre $T_0$ et $T_2$, évacuent vers l'air le flux $\Phi_g = (T_0 - T_2)/(R_g + R_i)$.
- La base de la glace est le siège d'un changement d'état : sa température est imposée, égale à $T_0 = 0$ °C. C'est le rôle du dipôle D, qui fixe ce « potentiel » sans débiter de courant.

Pendant $dt$, l'épaisseur croît de $dz_g$. La masse $dm = \rho_g S\,dz_g$ d'eau à $T_0$ se solidifie alors et libère l'enthalpie $l_f\,dm$. L'interface, sans épaisseur, ne stocke pas d'énergie : le flux qui repart vers l'air à travers la glace est la somme du flux reçu de l'eau et de la puissance libérée par la solidification :

$$\Phi_g = \Phi_e + \Phi$$

C'est la loi des nœuds au nœud $T_0$ de la figure 6, où le générateur de courant injecte la puissance libérée par la solidification :

$$\boxed{\Phi = \rho_g l_f S\,v_g}$$

avec $v_g = dz_g/dt$ (soit $\Phi = \rho_g l_f v_g$ pour une surface $S$ unité).

### Q22
#### Solution
La loi des nœuds de Q21, avec les résistances de Q19 et Q20, donne l'équation générale :

$$\rho_g l_f S\,\frac{dz_g}{dt} = \frac{T_0 - T_2}{R_g + R_i} - \frac{T_1 - T_0}{R_e}$$

soit, en divisant par $S$ :

$$\rho_g l_f\,\frac{dz_g}{dt} = \frac{T_0 - T_2}{\dfrac{z_g}{\lambda_g} + \dfrac{1}{h}} - \frac{\lambda_e\,(T_1 - T_0)}{e}$$

L'hypothèse $e/\lambda_e \gg z_g/\lambda_g + 1/h$ s'écrit $R_e \gg R_g + R_i$ : la couche d'eau refroidie oppose une forte résistance thermique et ne transmet qu'un flux négligeable devant celui qu'évacuent la glace et l'interface. L'écart $T_1 - T_0 = 4$ K étant de plus dix fois plus petit que $T_0 - T_2 = 40$ K, on néglige le terme dû à l'eau :

$$\boxed{\frac{dz_g}{dt} = \frac{\lambda_g h\,(T_0-T_2)}{\rho_g l_f\,(\lambda_g + h z_g)}}$$

Séparation des variables et intégration avec $z_g(0) = 0$ :

$$\lambda_g z_g + \frac{h}{2}z_g^2 = \frac{\lambda_g h (T_0-T_2)}{\rho_g l_f}\,t$$

soit :

$$z_g^2 + \frac{2\lambda_g}{h}\,z_g = \frac{2\lambda_g (T_0-T_2)}{\rho_g l_f}\,t$$

La forme demandée, $\tau_g\left[\ell_g z_g + z_g^2\right] = \ell_g^2\,t$, s'écrit $z_g^2 + \ell_g z_g = (\ell_g^2/\tau_g)\,t$. Par identification :

$$\boxed{\ell_g = \frac{2\lambda_g}{h}}$$

$$\boxed{\tau_g = \frac{2\rho_g l_f\,\lambda_g}{h^2\,(T_0-T_2)}}$$

$\ell_g$ est une longueur : l'épaisseur pour laquelle la résistance de conduction de la glace vaut deux fois celle de l'interface. $\tau_g$ est une durée, interprétée en Q23.

### Q23
#### Solution
Racine positive de l'équation du second degré de Q22 :

$$\boxed{z_g(t) = -\frac{\lambda_g}{h} + \sqrt{\left(\frac{\lambda_g}{h}\right)^2 + \frac{2\lambda_g(T_0-T_2)}{\rho_g l_f}\,t}}$$

soit, avec les grandeurs de Q22 :

$$z_g(t) = \frac{\ell_g}{2}\left(\sqrt{1 + \frac{4t}{\tau_g}} - 1\right)$$

Deux régimes successifs, séparés par la durée $\tau_g$ :

- **début** ($t \ll \tau_g$, glace mince) — croissance **linéaire**. La glace, encore mince, oppose peu de résistance : $R_g \ll R_i$, c'est l'échange à l'interface air-glace (loi de Newton) qui limite. Le flux évacué, $h(T_0 - T_2)$ par unité de surface, est constant, donc la vitesse de croissance aussi :

$$\boxed{z_g \simeq \frac{h(T_0-T_2)}{\rho_g l_f}\,t}$$

- **ensuite** ($t \gg \tau_g$, glace épaisse) — croissance **en racine carrée** du temps (loi de Stefan). La conduction dans la glace limite désormais : $R_g \gg R_i$. Plus la glace est épaisse, plus elle isole et plus sa croissance ralentit :

$$\boxed{z_g \simeq \sqrt{\frac{2\lambda_g(T_0-T_2)}{\rho_g l_f}\,t}}$$

Ces deux lois s'écrivent $z_g \simeq \ell_g t/\tau_g$ et $z_g \simeq \ell_g\sqrt{t/\tau_g}$ ; elles se coupent au point $(\tau_g, \ell_g)$.

Allure : la courbe part de l'origine avec la pente finie $h(T_0-T_2)/(\rho_g l_f)$ ; la droite du premier régime est sa tangente à l'origine. Elle est concave (sa pente décroît), reste sous cette tangente et rejoint une branche en $\sqrt{t}$, sans asymptote oblique : la vitesse de croissance tend vers zéro.

Remarque : la croissance sans fin vient de ce que l'on a négligé le flux venu de l'eau. Ce flux impose en réalité une épaisseur limite, pour laquelle la solidification cesse ($\Phi = 0$) et vers laquelle tend l'épaisseur. Elle vérifie $z_g/\lambda_g + 1/h = e(T_0 - T_2)/(\lambda_e(T_1 - T_0))$ et reste très supérieure aux épaisseurs étudiées ici, d'après l'hypothèse de Q22.

## Bilan

- **Partie I.A (dipôle terrestre)** : la boussole mesure la composante horizontale $B_h = 4\pi^2 I/(m\tau_{osc}^2)$ ; champ dipolaire $\vec{B} = \frac{\mu_0 M_0}{4\pi R_T^3}(2\cos\theta\vec{e_r} + \sin\theta\vec{e_\theta})$ avec $M_0 \approx -7{,}9\times10^{22}$ A·m², champ double aux pôles ($6{,}0\times10^{-5}$ T, vertical, plongeant au nord) ; déclinaison $\tan D = -2\tan\lambda$, négative au nord.
- **Partie I.B (autodynamo)** : $L = 2\pi N M_a$, couple de Laplace $\Gamma_L = -M_b i^2$, f.é.m. $e = M_b i\omega$ ; système $di/dt = i(\alpha\omega-\beta)$, $d\omega/dt = \gamma - \delta i^2$ avec $\alpha = M_b/L$, $\beta = R/L$, $\gamma = \Gamma_0/I$, $\delta = M_b/I$ ; $H$ intégrale première, équilibres $(\pm\sqrt{\Gamma_0/M_b}, R/M_b)$ (deux polarités du champ), centres stables → fluctuations périodiques sans inversion.
- **Partie II.A (traîneau)** : corde = transmission intégrale d'une tension colinéaire ; pente $\mu'_d = \mu_d\cos\alpha + \sin\alpha \simeq \mu_d + \alpha$ ; démarrage $F_{0,\min} = \mu_s Mg \approx 3{,}9\times10^{2}$ N ; $\beta = M\ln20/t_1 = 3{,}0\times10^{2}$ kg·s⁻¹, $F_0 \approx 1{,}1\times10^{3}$ N ; virage : $\tan\theta = v_0^2/(\mu_d g R)$, $T = \sqrt{(\mu_d Mg)^2 + (Mv_0^2/R)^2}$.
- **Partie II.B (glace)** : diffusion $\rho_g c_g\partial_t T_g = \lambda_g\partial_z^2 T_g$ ; quasi-statique si $v_g \ll D_g/z_g$ ; $R_g = z_g/(\lambda_g S)$, $R_e = e/(\lambda_e S)$, $R_i = 1/(hS)$ ; $\Phi = \rho_g l_f S v_g$ (loi des nœuds $\Phi_g = \Phi_e + \Phi$) ; flux de l'eau négligé ($R_e \gg R_g + R_i$), loi de croissance $\tau_g(\ell_g z_g + z_g^2) = \ell_g^2 t$ avec $\ell_g = 2\lambda_g/h$ et $\tau_g = 2\rho_g l_f\lambda_g/(h^2(T_0-T_2))$ — régime linéaire (interface limitante) puis régime de Stefan en $\sqrt{t}$ (conduction limitante).
- **Méthodes à retenir** : énergie potentielle d'un dipôle pour la stabilité ; oscillateur harmonique pour la mesure d'un champ ; loi des mailles + théorème du moment cinétique pour le couplage électromécanique ; intégrale première et portrait de phase pour la stabilité ; analogie électro-thermique pour la croissance de la glace.
- **Limites** : les figures (boussole, autodynamo, trajectoire, banquise, circuit équivalent, coordonnées) sont des schémas décrits par le texte ; toutes les réponses sont déduites du texte, rien n'a été inventé.
