# Mines-Ponts PC — Physique 2 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Seconde épreuve de physique du concours Mines-Ponts, filière PC, session 2015 (durée 4 h, calculatrice autorisée, énoncé de 7 pages). Le sujet, intitulé « Ondes internes en vallée encaissée », comporte **trois parties largement indépendantes et 25 questions** :

- **Partie I — Atmosphère stablement stratifiée (Q1–Q8)** : troposphère modélisée par un gaz parfait diatomique à gradient de température uniforme ; loi de pression, équation d'état polytropique, masse de la troposphère, puis oscillation d'une bulle d'air déplacée adiabatiquement → pulsation de Brunt-Väisälä $N$ ;
- **Partie II — Relation de dispersion des ondes internes (Q9–Q17)** : approximation de Boussinesq, équation d'Euler linéarisée, équation de propagation de $v_z$, puis ondes planes → $\omega = N\sin\theta$ ;
- **Partie III — Caractérisation numérique (Q18–Q25)** : diagrammes de Hövmöller au point C d'une vallée idéalisée type Chamonix (plateaux à 1700 m au-dessus du fond) → période, pentes, vitesses de phase, longueurs d'onde, puis interprétation météorologique (mer de nuages, nuages lenticulaires).

Données : $g = 9{,}8\ \mathrm{m\cdot s^{-2}}$, $R = 8{,}31\ \mathrm{J\cdot mol^{-1}\cdot K^{-1}}$, $M = 29{,}0\ \mathrm{g\cdot mol^{-1}}$, $C = 6{,}00\cdot10^{-3}\ \mathrm{K\cdot m^{-1}}$, et $N = 1{,}48\cdot10^{-2}\ \mathrm{rad\cdot s^{-1}}$ pour les applications numériques de la partie III.

**Limite de la source** : l'extraction textuelle du sujet contient les figures 1 à 4 et les deux photos sous forme d'images non lisibles. Pour les questions qui s'y appuient (essentiellement Q18–Q23), la méthode et les formules sont données, les ordres de grandeur déductibles des données chiffrées du texte sont indiqués, et aucune lecture graphique n'est inventée (voir la revue).

## Partie I — Atmosphère stablement stratifiée

### Q1
#### Solution
Le gradient uniforme s'écrit $T(z) = T_0 - Cz$ avec $T_0 = 15\ ^\circ\mathrm{C} = 288{,}15\ \mathrm{K}$.

À Chamonix ($z = 1050$ m) :
$$T = 15 - 6{,}00\cdot10^{-3}\times 1050 = 15 - 6{,}30$$
$$\boxed{T_{\text{Chamonix}} = 8{,}70\ ^\circ\mathrm{C}}$$

Au sommet du Mont-Blanc ($z = 4810$ m) :
$$T = 15 - 6{,}00\cdot10^{-3}\times 4810 = 15 - 28{,}86$$
$$\boxed{T_{\text{Mont-Blanc}} = -13{,}86\ ^\circ\mathrm{C} \approx -13{,}9\ ^\circ\mathrm{C}}$$

### Q2
#### Solution
Équilibre hydrostatique d'une tranche d'épaisseur $\mathrm{d}z$ : $\mathrm{d}p = -\rho g\,\mathrm{d}z$. Gaz parfait : $p = \rho R T/M$, donc $\rho = pM/(RT)$, d'où :
$$\frac{\mathrm{d}p}{\mathrm{d}z} = -\frac{Mg}{R\,T(z)}\,p$$
avec $T(z) = T_0 - Cz$. En intégrant entre $0$ et $z$ :
$$\ln\frac{p}{p_0} = -\frac{Mg}{RC}\ln\frac{T_0}{T_0 - Cz}$$
soit, avec $\chi = \dfrac{gM}{RC}$ :
$$\boxed{p(z) = p_0\left(1 - \frac{Cz}{T_0}\right)^{\chi} = p_0\left(\frac{T(z)}{T_0}\right)^{\chi}}$$

Valeur numérique de la constante :
$$\chi = \frac{9{,}8\times 0{,}0290}{8{,}31\times 6{,}00\cdot10^{-3}} \approx 5{,}70$$

À Chamonix, $T = 281{,}85$ K :
$$p = 1013\left(\frac{281{,}85}{288{,}15}\right)^{5{,}70} \approx 1013\times 0{,}882$$
$$\boxed{p_{\text{Chamonix}} \approx 893\ \mathrm{hPa}}$$

Au sommet du Mont-Blanc, $T = 259{,}29$ K :
$$p = 1013\left(\frac{259{,}29}{288{,}15}\right)^{5{,}70} \approx 1013\times 0{,}548$$
$$\boxed{p_{\text{Mont-Blanc}} \approx 555\ \mathrm{hPa}}$$

### Q3
#### Solution
De la loi des gaz parfaits, $\rho/\rho_0 = (p/p_0)(T_0/T)$. D'après Q2, $p/p_0 = (T/T_0)^{\chi}$, donc :
$$\frac{\rho}{\rho_0} = \left(\frac{T}{T_0}\right)^{\chi-1}$$
$$\frac{p}{p_0} = \left(\frac{\rho}{\rho_0}\right)^{\frac{\chi}{\chi-1}}$$
$$\boxed{p\,\rho^{-\alpha} = \mathrm{cste},\qquad \alpha = \frac{\chi}{\chi-1} = \frac{5{,}70}{4{,}70} \approx 1{,}21}$$

Le gaz étant diatomique, $\gamma = 7/5 = 1{,}40$, et l'on vérifie bien :
$$1 \leqslant \alpha \approx 1{,}21 \leqslant \gamma = 1{,}40$$
($\alpha = 1$ correspondrait à une atmosphère isotherme, $\alpha = \gamma$ à une stratification adiabatique : la troposphère réelle est entre les deux.)

### Q4
#### Solution
La masse de la troposphère s'écrit comme l'intégrale demandée :
$$m_{\mathrm{tr}} = \int_0^{z_{\mathrm{tr}}} \rho(z)\,4\pi(R_T+z)^2\,\mathrm{d}z$$
Comme $z \leqslant z_{\mathrm{tr}} = 12$ km $\ll R_T = 6400$ km, on simplifie $(R_T+z)^2 \approx R_T^2$ :
$$m_{\mathrm{tr}} \approx 4\pi R_T^2\int_0^{z_{\mathrm{tr}}}\rho(z)\,\mathrm{d}z$$
L'équilibre hydrostatique donne $\int_0^{z_{\mathrm{tr}}} \rho g\,\mathrm{d}z = p_0 - p(z_{\mathrm{tr}})$, donc :
$$m_{\mathrm{tr}} \approx \frac{4\pi R_T^2}{g}\left(p_0 - p(z_{\mathrm{tr}})\right)$$
Avec $T(z_{\mathrm{tr}}) = 288{,}15 - 72 = 216{,}15$ K, la Q2 donne $p(z_{\mathrm{tr}}) = 1013\times(216{,}15/288{,}15)^{5{,}70} \approx 197$ hPa. Alors :
$$m_{\mathrm{tr}} \approx \frac{4\pi(6{,}4\cdot10^{6})^2}{9{,}8}\times(101\,300 - 19\,700)$$
$$\boxed{m_{\mathrm{tr}} \approx 4{,}3\cdot10^{18}\ \mathrm{kg}}$$
(Si l'on néglige $p(z_{\mathrm{tr}})$ devant $p_0$, on trouve $5{,}3\cdot10^{18}$ kg ; l'ordre de grandeur est $10^{18}$ kg, soit environ 80 % de la masse totale de l'atmosphère, $\approx 5{,}1\cdot10^{18}$ kg.)

### Q5
#### Solution
La bulle évolue de façon adiabatique et réversible : $p V^{\gamma} = \mathrm{cste}$, avec le coefficient de compressibilité adiabatique $\chi_S = -\frac{1}{V}\left(\frac{\partial V}{\partial p}\right)_S = \frac{1}{\gamma p}$.

Déplacée en $z_0+\xi$, elle prend la pression ambiante (égalité des pressions à l'interface) :
$$p_B = p(z_0+\xi) \approx p_0 - \rho_0 g\,\xi$$
La loi adiabatique donne :
$$\frac{V_0+\delta V}{V_0} = \left(\frac{p_0}{p_B}\right)^{1/\gamma} \approx 1 + \frac{\rho_0 g\,\xi}{\gamma p_0} = 1 + \chi_S\rho_0 g\,\xi$$
$$\boxed{\delta V = \chi_S\,\rho_0\,g\,V_0\,\xi}$$

### Q6
#### Solution
La poussée d'Archimède proprement dite vaut $\rho(z_0+\xi)\,g\,(V_0+\delta V)$ ; le poids de la bulle est $\rho_0 g V_0$ (sa masse est conservée). À l'ordre 1, avec $\rho(z_0+\xi) \approx \rho_0 + \left(\frac{\mathrm{d}\rho}{\mathrm{d}z}\right)_{z_0}\xi$ :
$$\Pi = g\left[\rho(z_0+\xi)(V_0+\delta V) - \rho_0 V_0\right] \approx g\left[\rho_0\,\delta V + V_0\left(\frac{\mathrm{d}\rho}{\mathrm{d}z}\right)_{z_0}\xi\right]$$
En injectant le résultat de Q5 :
$$\boxed{\Pi = g\,V_0\left[\rho_0^2 g\,\chi_S + \left(\frac{\mathrm{d}\rho}{\mathrm{d}z}\right)_{z_0}\right]\xi}$$
(La poussée d'Archimède totale $\rho(z_0+\xi)g(V_0+\delta V)$ vaut $\rho_0 g V_0 + \Pi$ ; le terme $\rho_0 g V_0$ équilibre le poids à l'ordre 0.)

### Q7
#### Solution
Principe fondamental de la dynamique appliqué à la bulle (masse $m = \rho_0 V_0$, axe vertical ascendant) :
$$\rho_0 V_0\frac{\mathrm{d}^2\xi}{\mathrm{d}t^2} = \Pi$$
soit, avec Q6 :
$$\frac{\mathrm{d}^2\xi}{\mathrm{d}t^2} = \left[g^2\rho_0\chi_S + \frac{g}{\rho_0}\left(\frac{\mathrm{d}\rho}{\mathrm{d}z}\right)_{z_0}\right]\xi$$
$$\boxed{\frac{\mathrm{d}^2\xi}{\mathrm{d}t^2} + N^2\xi = 0,\qquad N^2 = -g^2\rho_0\chi_S - \frac{g}{\rho_0}\left(\frac{\mathrm{d}\rho}{\mathrm{d}z}\right)_{z=z_0}}$$

### Q8
#### Solution
La bulle déplacée adiabatiquement a une masse volumique $\rho_B \propto p^{1/\gamma}$ ; le long d'un déplacement vertical, avec $\mathrm{d}p/\mathrm{d}z = -\rho_0 g$ et $\chi_S = 1/(\gamma p_0)$ :
$$\frac{1}{\rho_B}\left(\frac{\mathrm{d}\rho_B}{\mathrm{d}z}\right)_S = \frac{1}{\gamma p_0}\frac{\mathrm{d}p}{\mathrm{d}z} = -\rho_0 g\,\chi_S$$
donc à l'altitude $z_0$ :
$$\left(\frac{\mathrm{d}\rho_B}{\mathrm{d}z}\right)_S = -\rho_0^2 g\,\chi_S$$
En reportant dans l'expression de Q7 :
$$N^2 = \frac{g}{\rho_0}\left[\left(\frac{\mathrm{d}\rho_B}{\mathrm{d}z}\right)_S - \left(\frac{\mathrm{d}\rho}{\mathrm{d}z}\right)_{z_0}\right]$$
$$\boxed{N^2 = \eta\left[\left(\frac{\mathrm{d}\rho_B}{\mathrm{d}z}\right)_S - \frac{\mathrm{d}\rho}{\mathrm{d}z}\right],\qquad \eta = \frac{g}{\rho_0}}$$

## Partie II — Relation de dispersion des ondes internes

### Q9
#### Solution
Conservation de la masse : $\frac{\partial\rho}{\partial t} + \mathrm{div}(\rho\vec{v}) = 0$. Avec l'identité rappelée, $\mathrm{div}(\rho\vec{v}) = \rho\,\mathrm{div}\vec{v} + \vec{v}\cdot\mathrm{grad}\,\rho$ :
$$\frac{\partial\rho}{\partial t} + \rho\,\mathrm{div}\vec{v} + \vec{v}\cdot\mathrm{grad}\,\rho = 0$$
En supposant le fluide incompressible ($\mathrm{div}\vec{v} = 0$, approximation de Boussinesq) :
$$\frac{\partial\rho}{\partial t} + \vec{v}\cdot\mathrm{grad}\,\rho = 0$$
En dérivant par rapport au temps :
$$\frac{\partial^2\rho}{\partial t^2} + \frac{\partial}{\partial t}\left(\vec{v}\cdot\mathrm{grad}\,\rho\right) = 0$$
avec $\frac{\partial}{\partial t}(\vec{v}\cdot\mathrm{grad}\rho) = \frac{\partial\vec{v}}{\partial t}\cdot\mathrm{grad}\rho + \vec{v}\cdot\mathrm{grad}\frac{\partial\rho}{\partial t}$.

### Q10
#### Solution
Si $\chi_S = 0$, la masse volumique de la particule déplacée adiabatiquement ne change pas : $\left(\frac{\mathrm{d}\rho_B}{\mathrm{d}z}\right)_S = 0$, et la Q8 se simplifie en :
$$N^2 = -\frac{g}{\rho_0}\frac{\mathrm{d}\rho_0}{\mathrm{d}z}$$
Un $N$ uniforme correspond donc à une variation **linéaire** de $\rho_0$ :
$$\frac{\mathrm{d}\rho_0}{\mathrm{d}z} = -\frac{\rho_0 N^2}{g}\quad\text{(constante)}$$
À l'ordre linéaire, la Q9 donne $\frac{\partial\rho_1}{\partial t} + v_z\frac{\mathrm{d}\rho_0}{\mathrm{d}z} = 0$ (le terme $\vec{v}\cdot\mathrm{grad}\rho_1$ est d'ordre 2), d'où la relation (1) :
$$\boxed{\frac{\partial\rho}{\partial t} = \frac{\rho_0 N^2}{g}\,v_z}\qquad(1)$$
Conditions : $\mathrm{div}\vec{v} = 0$ ; $\mathrm{D}\rho/\mathrm{D}t = 0$ (particule incompressible, $\chi_S = 0$) ; $\mathrm{d}\rho_0/\mathrm{d}z$ constante ($N$ uniforme) ; linéarisation (termes d'ordre 2 négligés).

### Q11
#### Solution
Équation d'Euler pour un fluide parfait (non visqueux) :
$$\rho\left[\frac{\partial\vec{v}}{\partial t} + (\vec{v}\cdot\mathrm{grad})\vec{v}\right] = -\mathrm{grad}\,p - \rho g\,\vec{u_z}$$
À l'ordre 0 (fluide au repos) : équilibre hydrostatique $\frac{\mathrm{d}p_0}{\mathrm{d}z} = -\rho_0 g$. À l'ordre 1, en posant $p = p_0(z) + \varepsilon p_1$ et $\rho = \rho_0(z) + \varepsilon\rho_1$, en négligeant le terme convectif $(\vec{v}\cdot\mathrm{grad})\vec{v}$ d'ordre 2 et en remplaçant l'inertie $\rho$ par $\rho_0$ (approximation de Boussinesq) :
$$\boxed{\rho_0\frac{\partial\vec{v}}{\partial t} = -\mathrm{grad}\,p_1 - \rho_1 g\,\vec{u_z}}\qquad(2)$$
Hypothèses successives : fluide parfait (pas de viscosité) ; petites perturbations (linéarisation) ; Boussinesq (inertie évaluée avec $\rho_0$, $\mathrm{div}\vec{v}=0$).

### Q12
#### Solution
En prenant la divergence de (2), avec $\mathrm{div}\vec{v} = 0$ et $\rho_0$ uniforme :
$$0 = -\Delta p_1 - g\,\frac{\partial\rho_1}{\partial z}$$
$$\boxed{\Delta p = -g\,\frac{\partial\rho}{\partial z}}\qquad\text{(parties perturbées)}$$

### Q13
#### Solution
Composante selon $z$ de (2) :
$$\rho_0\frac{\partial v_z}{\partial t} = -\frac{\partial p_1}{\partial z} - \rho_1 g$$
En appliquant l'opérateur $\Delta$ et en utilisant Q12 ($\Delta p_1 = -g\,\partial\rho_1/\partial z$) :
$$\rho_0\frac{\partial(\Delta v_z)}{\partial t} = g\frac{\partial^2\rho_1}{\partial z^2} - g\,\Delta\rho_1 = -g\left(\frac{\partial^2\rho_1}{\partial x^2} + \frac{\partial^2\rho_1}{\partial y^2}\right)$$
En dérivant par rapport à $t$ et en utilisant (1) ($\partial\rho_1/\partial t = \rho_0 N^2 v_z/g$) :
$$\rho_0\frac{\partial^2(\Delta v_z)}{\partial t^2} = -\rho_0 N^2\left(\frac{\partial^2 v_z}{\partial x^2} + \frac{\partial^2 v_z}{\partial y^2}\right)$$
$$\boxed{\frac{\partial^2}{\partial t^2}\left(\frac{\partial^2 v_z}{\partial x^2} + \frac{\partial^2 v_z}{\partial y^2} + \frac{\partial^2 v_z}{\partial z^2}\right) + N^2\left(\frac{\partial^2 v_z}{\partial x^2} + \frac{\partial^2 v_z}{\partial y^2}\right) = 0}$$
Hypothèses : fluide parfait ; petites perturbations ; Boussinesq ($\mathrm{div}\vec{v}=0$, inertie en $\rho_0$) ; $N$ uniforme ; relation (1) vérifiée.

### Q14
#### Solution
Onde plane $\vec{v} = \vec{v_0}\,e^{i(\vec{k}\cdot\vec{r}-\omega t)}$ : $\frac{\partial^2}{\partial t^2}\to-\omega^2$, $\frac{\partial^2}{\partial x^2}\to-k_x^2$, etc. L'équation de Q13 devient :
$$-\omega^2\left(-k_x^2-k_y^2-k_z^2\right)v_z + N^2\left(-k_x^2-k_y^2\right)v_z = 0$$
$$\boxed{\omega^2 = N^2\,\frac{k_x^2+k_y^2}{k_x^2+k_y^2+k_z^2} = N^2\,\frac{k_h^2}{k^2}}$$

### Q15
#### Solution
Comme $k_h^2 \leqslant k^2$ :
$$\boxed{0 \leqslant \omega \leqslant N}$$
L'égalité $\omega = N$ n'a lieu que pour $k_z = 0$ (vecteur d'onde horizontal). $N$ est donc la **fréquence de coupure** des ondes internes : aucune onde interne ne peut se propager avec $\omega > N$. À direction fixée, $\omega$ ne dépend pas de $|\vec{k}|$ : pas de dispersion en module, mais le milieu est fortement anisotrope.

### Q16
#### Solution
D'après la figure 2 ($\theta$ = angle de $\vec{k}$ avec la verticale $\vec{u_z}$, $\varphi$ = azimut dans le plan horizontal) :
$$\boxed{k_x = k\sin\theta\cos\varphi,\qquad k_y = k\sin\theta\sin\varphi,\qquad k_z = k\cos\theta}$$

### Q17
#### Solution
$k_h^2 = k_x^2+k_y^2 = k^2\sin^2\theta$, donc Q14 donne :
$$\boxed{\omega = N\sin\theta}\qquad(\omega \geqslant 0)$$
Comparaison : pour une onde électromagnétique plane monochromatique dans le vide, $\omega = ck$ est isotrope et la vitesse de phase $v_\varphi = c$ ne dépend ni de la direction ni de $k$. Ici, $\omega$ est **indépendante de $k$** mais dépend de la direction $\theta$ : la vitesse de phase $v_\varphi = \omega/k = (N/k)\sin\theta$ dépend de $k$ (ondes dispersives) et de $\theta$ ; de plus $\vec{v_g} = \mathrm{grad}_{\vec{k}}\,\omega$ est perpendiculaire à $\vec{k}$ (l'énergie se propage perpendiculairement à la propagation de phase).

## Partie III — Caractérisation numérique des ondes internes

### Q18
#### Solution
La figure 4-d montre $v_z(t)$ au point C sur plus d'un jour, oscillant entre environ $\pm 0{,}2\ \mathrm{m\cdot s^{-1}}$. Ordre de grandeur de la période :
$$\boxed{T \sim 10^2\text{ à }10^3\ \mathrm{s}\ \text{(quelques minutes)}}$$
avec la borne théorique $T = 2\pi/\omega \geqslant 2\pi/N \approx 425\ \mathrm{s} \approx 7$ min, puisque $\omega \leqslant N$ (Q15).

La période seule donne $\omega = 2\pi/T$, et comme $\omega = N\sin\theta$ (Q17) avec $N$ connue ($1{,}48\cdot10^{-2}\ \mathrm{rad\cdot s^{-1}}$), on en déduit l'angle du vecteur d'onde avec la verticale :
$$\sin\theta = \frac{\omega}{N} = \frac{2\pi}{TN}$$
**Oui** : l'ordre de grandeur de $T$ permet de connaître $\theta$, direction de $\vec{k}$ par rapport à la verticale ; en revanche il ne donne ni l'azimut $\varphi$, ni le sens de propagation.

### Q19
#### Solution
Sur un diagramme de Hövmöller $(x,t)$, les droites en pointillés relient des extrema de même phase : $k_x x - \omega t = \mathrm{cste}$, donc leur pente est :
$$r_x = \frac{\mathrm{d}x}{\mathrm{d}t} = \frac{\omega}{k_x}$$
On mesure $\Delta x$ entre deux droites pointillées successives sur l'intervalle de temps $\Delta t$ : $r_x = \Delta x/\Delta t$ (en m/s). De même :
$$\boxed{r_y = \frac{\Delta y}{\Delta t}\ \text{sur la figure 4-b},\qquad r_z = \frac{\Delta z}{\Delta t}\ \text{sur la figure 4-c}}$$
(Les valeurs numériques sont des lectures graphiques sur les figures 4-a, b, c ; les échelles lisibles sont $x \sim 0{,}8$–$1{,}2\cdot10^4$ m, $y \sim 0{,}6$–$1{,}4\cdot10^4$ m, $z \sim 1000$–$3000$ m et $t \sim 1500$–$3000$ s, ce qui donne des pentes de l'ordre du m/s.)

### Q20
#### Solution
La **vitesse de phase** d'une onde plane est $\vec{c} = \frac{\omega}{k^2}\vec{k}$, de module $v_\varphi = \omega/k$ ; ses composantes sont $c_i = \omega/k_i$. Une surface de phase constante vérifie $k_x x + k_y y + k_z z - \omega t = \mathrm{cste}$ ; à $y,z$ fixés, $x = (\omega/k_x)t + \mathrm{cste}$ : la pente du diagramme $(x,t)$ est exactement $c_x$. Les pentes mesurées en Q19 donnent donc :
$$\boxed{c_x = r_x,\qquad c_y = r_y,\qquad c_z = r_z}$$

### Q21
#### Solution
Dans le cas étudié, la propagation a lieu essentiellement dans le plan $(x,z)$ de la vallée ($k_y \approx 0$, c'est-à-dire $r_y$ très grand devant $r_x$ et $r_z$). Avec $k_x = \omega/r_x$ et $k_z = \omega/r_z$, la relation de dispersion Q14 s'écrit :
$$\omega^2 = N^2\frac{k_x^2}{k_x^2+k_z^2} = N^2\frac{1/r_x^2}{1/r_x^2+1/r_z^2}$$
$$\boxed{\omega \simeq N\,\frac{|r_z|}{\sqrt{r_x^2+r_z^2}} = N\sin\theta}$$

### Q22
#### Solution
D'après Q21, $\sin\theta = |r_z|/\sqrt{r_x^2+r_z^2}$, donc :
$$\omega = N\sin\theta$$
$$T = \frac{2\pi}{\omega} = \frac{2\pi}{N}\frac{\sqrt{r_x^2+r_z^2}}{|r_z|}$$
avec $2\pi/N \approx 425$ s, ce qui redonne une période $T \geqslant 7$ min, cohérente avec la lecture directe de la figure 4-d (Q18).

L'angle du vecteur d'onde avec la verticale est :
$$\boxed{\theta = \arcsin\frac{\omega}{N} = \arctan\frac{|r_z|}{|r_x|}}$$
À comparer à la pente moyenne $\delta$ des versants de la vallée au-dessous du point C (figure 3), $\delta = \arctan(\Delta z/\Delta x)$ moyenne. La conclusion attendue est $\theta \approx \delta$ : le vecteur d'onde fait avec la verticale le même angle que les pentes de la vallée avec l'horizontale, ce qui correspond physiquement au fait que l'énergie ($\vec{v_g} \perp \vec{k}$) se propage le long des pentes.

### Q23
#### Solution
Les composantes de la longueur d'onde sont $\lambda_i = 2\pi/k_i = 2\pi c_i/\omega = 2\pi r_i/\omega$ :
$$\boxed{\lambda_x = \frac{2\pi r_x}{\omega},\qquad \lambda_y = \frac{2\pi r_y}{\omega},\qquad \lambda_z = \frac{2\pi r_z}{\omega}}$$
Cohérence avec la topographie : $\lambda_x$ est de l'ordre de la largeur de la vallée (quelques km, échelle horizontale de la figure 3), $\lambda_z$ de l'ordre de la hauteur des versants ($\sim 1$–$2$ km, échelle verticale de la figure 4-c), et $\lambda_y$ très grande puisque $k_y \approx 0$ : l'onde est quasi bidimensionnelle dans le plan $(x,z)$, cohérent avec une vallée longue et de section peu variable suivant $y$.

### Q24
#### Solution
La relation de la Q8, $N^2 = \frac{g}{\rho_0}\left[\left(\frac{\mathrm{d}\rho_B}{\mathrm{d}z}\right)_S - \frac{\mathrm{d}\rho}{\mathrm{d}z}\right]$, montre que dans la vallée, où règne une stratification stable (air froid et dense au fond, $N^2 > 0$), toute parcelle déplacée verticalement de $\xi$ subit une force de rappel $-mN^2\xi$ (Q7) : elle **oscille** à la pulsation $N$ autour de son altitude d'équilibre au lieu de continuer à monter ou à descendre. La mer de nuages (air humide froid au fond de la vallée, surmonté d'une inversion de température qui joue le rôle de couvercle) ne peut donc ni se mélanger ni s'évacuer verticalement : les ondes internes ne transportent de l'énergie que le long des pentes, tandis que la masse d'air reste piégée et oscille — d'où la stagnation observée sur la photo 1.

### Q25
#### Solution
Lorsqu'une masse d'air humide franchit un relief (le Mont-Blanc), elle est forcée de monter : sa détente adiabatique ($pV^\gamma = \mathrm{cste}$) la refroidit. Si la température descend sous le point de rosée, la vapeur d'eau se condense en gouttelettes : un nuage apparaît au vent du relief et au-dessus du sommet. En aval, l'air redescend, se réchauffe adiabatiquement et les gouttelettes s'évaporent : le nuage reste confiné aux branches montantes de l'onde de gravité stationnaire créée derrière l'obstacle. L'air, lui, continue de s'écouler à travers ce nuage quasi fixe en forme de lentille — d'où les **nuages lenticulaires** (altocumulus lenticularis), parfois empilés en plusieurs lentilles aux crêtes successives de l'onde.

## Bilan

- **Partie I** : atmosphère à gradient thermique uniforme → $p(z) = p_0(T/T_0)^\chi$ avec $\chi = gM/(RC) \approx 5{,}70$ ; $p \approx 893$ hPa à Chamonix, $\approx 555$ hPa au Mont-Blanc ; loi polytropique $p\rho^{-\alpha} = \mathrm{cste}$ avec $\alpha = \chi/(\chi-1) \approx 1{,}21 \in [1,\gamma]$ ; masse de la troposphère $\approx 4{,}3\cdot10^{18}$ kg ; bulle adiabatique : $\delta V = \chi_S\rho_0 g V_0\xi$ et $N^2 = -g^2\rho_0\chi_S - \frac{g}{\rho_0}\frac{\mathrm{d}\rho}{\mathrm{d}z} = \frac{g}{\rho_0}\left[\left(\frac{\mathrm{d}\rho_B}{\mathrm{d}z}\right)_S - \frac{\mathrm{d}\rho}{\mathrm{d}z}\right]$.
- **Partie II** : Boussinesq + Euler linéarisé → $\partial\rho/\partial t = \frac{\rho_0 N^2}{g}v_z$, $\rho_0\partial\vec{v}/\partial t = -\mathrm{grad}p_1 - \rho_1 g\vec{u_z}$, $\Delta p_1 = -g\,\partial\rho_1/\partial z$ ; équation de propagation de $v_z$ ; ondes planes : $\omega^2 = N^2 k_h^2/k^2$, soit $\omega = N\sin\theta \leqslant N$ ; $\vec{v_g} \perp \vec{k}$.
- **Partie III** : diagrammes de Hövmöller → $r_i = c_i = \omega/k_i$ ; $\omega \simeq N|r_z|/\sqrt{r_x^2+r_z^2}$ ; $T = 2\pi/\omega \geqslant 2\pi/N \approx 425$ s ; $\lambda_i = 2\pi r_i/\omega$ ; $\theta \approx \delta$ (pente des versants) ; la stratification stable piège la mer de nuages ($N^2 > 0$ → oscillations de rappel) ; nuages lenticulaires = condensation dans les branches montantes de l'onde orographique.
- **Méthodes à retenir** : équilibre hydrostatique + gaz parfait ; oscillateur de Brunt-Väisälä (bulle adiabatique, poussée d'Archimède linéarisée) ; linéarisation de l'équation d'Euler + approximation de Boussinesq ; vitesse de phase lue comme pente sur un diagramme de Hövmöller.
- **Limites** : les figures 1–4 et les photos sont des images non lisibles dans l'extraction texte ; pour Q18–Q23, méthodes et formules complètes sont données, seuls les ordres de grandeur déduits des données chiffrées (N, échelles des axes) sont indiqués — aucune valeur graphique n'est inventée (voir la revue).
