# Mines-Ponts MP — Physique 2 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Seconde épreuve de physique du concours Mines-Ponts 2015, filière MP (durée 3 h, calculatrice autorisée), intitulée « Nature de la gravitation ». Le sujet comporte **trois parties indépendantes et 32 questions** :

- **Partie I — L'expérience d'Eötvös (Q1–Q10)** : pendule de torsion, mesure de la constante de torsion C, effet des forces d'inertie d'entraînement dans le référentiel terrestre non galiléen, précision de la mesure du rapport masse inerte / masse grave (principe d'équivalence faible) ;
- **Partie II — Corriger la gravitation classique ? (Q11–Q21)** : équations de la gravitation newtonienne (analogie électrostatique, équation de Poisson), courbes de rotation de la Voie lactée, halo de matière noire, théorie MOND de Milgrom ;
- **Partie III — Expérience Gbar (Q22–Q32)** : piège électrostatique quadripolaire, piège de Penning, rayonnement de Larmor et refroidissement, chute libre de l'antihydrogène et incertitude sur ḡ.

Notions mobilisées : principe fondamental de la dynamique, référentiels non galiléens, théorème du moment cinétique, oscillateur amorti, théorème de Gauss et équation de Poisson en gravitation, mouvement d'une charge dans un champ magnétique, rayonnement dipolaire (Larmor), statistique de Maxwell-Boltzmann, propagation des incertitudes.

**Limite de la source** : les figures 1 à 4 du sujet sont illisibles dans l'extraction texte. Lorsqu'une question s'appuie sur une figure, la méthode est donnée et la réponse déductible du texte est indiquée ; la limite est signalée dans la revue.

## Partie I — L'expérience d'Eötvös

**I.A — Mesure du coefficient de torsion du pendule**

### Q1
#### Solution
**Principe d'inertie** : dans un référentiel galiléen, un point matériel isolé (soumis à des forces qui se compensent) est au repos ou en mouvement rectiligne uniforme — son vecteur vitesse est constant.

**Principe fondamental de la dynamique** : dans un référentiel galiléen, la résultante des forces extérieures appliquées à un point matériel de **masse inerte** $m_i$ égale la dérivée de sa quantité de mouvement :

$$\vec{F}_{\text{ext}} = \frac{d\vec{p}}{dt}$$

$$\vec{F}_{\text{ext}} = m_i\,\vec{a}$$

### Q2
#### Solution
Schéma : deux points matériels $M_1$ et $M_2$, de masses graves $m_1$ et $m_2$, avec $\vec{r} = \overrightarrow{M_1M_2}$, $r = \lVert\vec{r}\rVert$ et $\vec{u}_r = \vec{r}/r$ :

```text
        M1 •----------->• M2
              r, u_r
```

La force de gravitation exercée par $M_1$ sur $M_2$ est attractive, dirigée suivant $-\vec{u}_r$ :

$$\vec{F}_{1\to 2} = -G\,\frac{m_1 m_2}{r^2}\,\vec{u}_r$$

et $\vec{F}_{2\to 1} = -\vec{F}_{1\to 2}$. Les grandeurs $m_1, m_2$ intervenant dans cette expression sont les **masses graves** (ou masses pesantes).

### Q3
#### Solution
Le couple $\mathcal{M}_0 = -C(\theta-\theta_0)$ dérive d'une énergie potentielle car sa puissance est $\mathcal{M}_0\dot{\theta} = -\dfrac{dE_p}{dt}$, soit :

$$dE_p = C(\theta-\theta_0)\,d\theta$$

Le choix $E_p(\theta_0) = 0$ fixe la constante, d'où :

$$\boxed{E_{p,S} = \frac{1}{2}C(\theta-\theta_0)^2}$$

L'énergie cinétique du solide S en rotation autour de $(Oz)$ :

$$E_{c,S} = \frac{1}{2}J\dot{\theta}^2$$

D'où l'énergie mécanique :

$$\boxed{E_{m,S} = \frac{1}{2}J\dot{\theta}^2 + \frac{1}{2}C(\theta-\theta_0)^2}$$

### Q4
#### Solution
Le théorème de l'énergie mécanique donne $\dfrac{dE_{m,S}}{dt} = P_{frot} = -\alpha\dot{\theta}^2$ (les autres actions sont conservatives ou nulles). En dérivant l'expression de $E_{m,S}$ :

$$J\ddot{\theta}\,\dot{\theta} + C(\theta-\theta_0)\dot{\theta} = -\alpha\dot{\theta}^2$$

Le couple de frottement vaut donc $\mathcal{M}_{frot} = -\alpha\dot{\theta}\lvert\dot{\theta}\rvert$, et l'équation du mouvement est :

$$\boxed{J\ddot{\theta} + \alpha\dot{\theta}\lvert\dot{\theta}\rvert + C(\theta-\theta_0) = 0}$$

### Q5
#### Solution
En régime très faiblement amorti, le mouvement est quasi sinusoïdal ; à l'ordre dominant en $\varepsilon$, le couple $-\alpha\dot{\theta}\lvert\dot{\theta}\rvert$ a le même effet qu'un couple linéarisé $-\alpha\dot{\theta}$, et l'équation se ramène à :

$$J\ddot{\theta} + \alpha\dot{\theta} + C(\theta-\theta_0) = 0$$

**Condition de régime pseudo-périodique** (discriminant strictement négatif) :

$$\alpha^2 < 4JC$$

En introduisant $\varepsilon = \dfrac{\alpha}{\sqrt{JC}}$, cette condition s'écrit :

$$\varepsilon < 2$$

**Forme de la solution** (A et B constantes d'intégration) :

$$\theta(t) = \theta_0 + e^{-t/\tau}\bigl[A\cos(\omega t) + B\sin(\omega t)\bigr]$$

avec $\tau = 2J/\alpha$ et $\omega = \omega_0\sqrt{1-\varepsilon^2/4}$, $\omega_0 = \sqrt{C/J}$. La valeur finale est :

$$\theta_\infty = \theta_0$$

La pseudo-période vaut $T = 2\pi/\omega$, soit :

$$T = \frac{T_0}{\sqrt{1-\varepsilon^2/4}}$$

soit, au premier ordre en $\varepsilon^2$ :

$$T \simeq T_0\left(1+\frac{\varepsilon^2}{8}\right)$$

L'erreur relative de l'approximation $T \simeq T_0$ est $\varepsilon^2/8$ ; elle est inférieure à 1 % si :

$$\boxed{\varepsilon < \sqrt{0{,}08} \approx 0{,}28}$$

### Q6
#### Solution
La pseudo-période mesurée est $T \simeq T_0$ avec $J = J_0 + 2J_1 + 2mL^2$, donc :

$$T^2 = \frac{4\pi^2}{C}\left(J_0 + 2J_1 + 2mL^2\right)$$

soit, en développant :

$$\boxed{T^2 = \frac{4\pi^2}{C}(J_0+2J_1) + \frac{8\pi^2 m}{C}\,L^2}$$

$T^2$ est affine de $L^2$, de pente $p = 8\pi^2 m/C$. Avec les mesures ($L^2 = 3{,}6\ ; 4{,}9\ ; 6{,}4 \times 10^{-3}\ \text{m}^2$ et $T^2 = 190\,096\ ; 259\,081\ ; 337\,561\ \text{s}^2$), la pente vaut $p \approx 5{,}3\times10^{7}\ \text{s}^2\cdot\text{m}^{-2}$, d'où :

$$C = \frac{8\pi^2 m}{p}$$

$$\boxed{C \approx 3{,}0\times10^{-7}\ \text{N}\cdot\text{m}\cdot\text{rad}^{-1}}$$

L'ordonnée à l'origine donne $J_0+2J_1 = C\,a/(4\pi^2) \approx 5\times10^{-9}\ \text{kg}\cdot\text{m}^2$, négligeable devant $2mL^2 \approx 1{,}4\times10^{-3}\ \text{kg}\cdot\text{m}^2$ (rapport $\sim 10^5$) : on peut donc écrire

$$\boxed{m \approx \frac{C\,T^2}{8\pi^2 L^2}}$$

Vérification numérique : $CT^2/(8\pi^2L^2) \approx 0{,}20\ \text{kg} = m$.

**I.B — Résultats et précision de l'expérience**

### Q7
#### Solution
Dans le référentiel terrestre $R_t$ (lié à G, supposé galiléen), le point O du laboratoire, à la latitude $\lambda$, est à la distance $R_t\cos\lambda$ de l'axe de rotation. On oriente la barre, normale au plan méridien, suivant $\pm\vec{u}_\lambda$ (base $(\vec{u}_\rho,\vec{u}_\lambda,\vec{u}_z)$ : $\vec{u}_z$ verticale locale, $\vec{u}_\rho$ dirigé vers l'axe terrestre dans le plan méridien). La sphère située en $+L\vec{u}_\lambda$ (S2, est) est à la distance vectorielle $\vec{\rho} = R_t\cos\lambda\,\vec{u}_\rho + L\vec{u}_\lambda$ de l'axe.

L'accélération d'entraînement est $\vec{a}_e = -\omega_t^2\vec{\rho}$, donc la **force d'inertie d'entraînement** $\vec{F}_{ie} = -m_i\vec{a}_e$ vaut :

$$\vec{F}_{ie}(m_{i2}) = m_{i2}\,\omega_t^2\left(R_t\cos\lambda\,\vec{u}_\rho + L\,\vec{u}_\lambda\right)$$

$$\vec{F}_{ie}(m_{i1}) = m_{i1}\,\omega_t^2\left(R_t\cos\lambda\,\vec{u}_\rho - L\,\vec{u}_\lambda\right)$$

(S1, ouest, est en $-L\vec{u}_\lambda$). La force de Coriolis est nulle puisque le système est au repos dans R.

### Q8
#### Solution
À l'équilibre dans le référentiel du laboratoire, le théorème du moment cinétique en O selon $(Oz)$ s'écrit : couple du fil + moments des forces d'inertie = 0 (le poids, de masse grave $m$ identique pour les deux sphères et dirigé selon $-\vec{u}_z$, a un moment nul selon $Oz$).

Le moment selon $Oz$ de $\vec{F}_{ie}$ pour une sphère de masse $m_i$ située en $\pm L\vec{u}_\lambda$ vaut $\mp L\,m_i\omega_t^2 R_t\cos\lambda$. Configuration 1 (S1 ouest, S2 est) :

$$-C(\theta_{\infty1}-\theta_0) + L\omega_t^2 R_t\cos\lambda\,(m_{i1}-m_{i2}) = 0$$

Configuration 2 (plateforme tournée de $\pi$, positions échangées) :

$$-C(\theta_{\infty2}-\theta_0) - L\omega_t^2 R_t\cos\lambda\,(m_{i1}-m_{i2}) = 0$$

En soustrayant :

$$\boxed{\Delta\theta = \theta_{\infty1}-\theta_{\infty2} = \frac{2L\,\omega_t^2 R_t\cos\lambda}{C}\,(m_{i1}-m_{i2})}$$

### Q9
#### Solution
Le miroir solidaire de la barre tourne de $\Delta\theta$ entre les deux configurations, donc le faisceau réfléchi tourne de $2\Delta\theta$ : le déplacement minimal détectable $1{,}0$ mm à $2{,}0$ m correspond à $2\Delta\theta_{min} = 5{,}0\times10^{-4}$ rad, soit $\Delta\theta_{min} = 2{,}5\times10^{-4}$ rad.

Avec $C \approx 8\pi^2 mL^2/T^2$ (Q6) et $\Delta\theta = 2L\omega_t^2R_t\cos\lambda\,\delta m\,m/C$ (Q8) :

En éliminant C et m entre Q6 et Q8, il vient $\delta m = \dfrac{C\,\Delta\theta_{min}}{2L\,\omega_t^2 R_t\cos\lambda\ m}$, soit :

Avec $\delta m = \lvert m_{i1}-m_{i2}\rvert/m$ :

$$\boxed{\delta m = \frac{4\pi^2 L\,\Delta\theta_{min}}{T^2\,\omega_t^2 R_t\cos\lambda}}$$

Application numérique ($\omega_t = 2\pi/86400 = 7{,}27\times10^{-5}$ rad/s, $L = 6{,}0$ cm, $T = 436$ s, $R_t = 6{,}4\times10^{6}$ m, $\lambda = 45°$) :

$$\boxed{\delta m \approx 1{,}3\times10^{-7}}$$

### Q10
#### Solution
La déviation observée étant nulle, on a seulement $|m_{i1}-m_{i2}|/m < \delta m \approx 1{,}3\times10^{-7}$ : pour les deux matériaux testés, **masse inerte et masse grave sont proportionnelles à mieux que $10^{-7}$ près**. C'est une validation du principe d'équivalence faible avec la précision $\sim 10^{-7}$ de l'expérience.

## Partie II — Corriger la gravitation universelle classique ?

**II.A — Gravitation newtonienne, matière noire**

### Q11
#### Solution
En électrostatique, les deux équations analogues à $\text{div}\,\vec{\Gamma} = -4\pi G\rho$ et $\text{rot}\,\vec{\Gamma} = \vec{0}$ sont :

$$\text{div}\,\vec{E} = \frac{\rho}{\varepsilon_0}$$

$$\text{rot}\,\vec{E} = \vec{0}$$

(avec $\vec{E} = -\text{grad}\,V$). **Pas d'analogie directe avec la magnétostatique** pour $\vec{\Gamma}$ : en magnétostatique $\text{div}\,\vec{B} = 0$ (pas de source), alors que $\text{div}\,\vec{\Gamma} = -4\pi G\rho \neq 0$ — toutes les masses sont positives, il n'existe pas de « charge gravitationnelle négative » ; $\vec{\Gamma}$ est un champ de flux analogue à $\vec{E}$ (avec $1/\varepsilon_0 \leftrightarrow -4\pi G$), pas à $\vec{B}$.

Comme $\text{rot}\,\vec{\Gamma} = \vec{0}$, il existe un potentiel $\varphi$ tel que $\vec{\Gamma} = -\text{grad}\,\varphi$ (convention force $= m\vec{\Gamma}$). Alors :

$$\text{div}\,\vec{\Gamma} = -\Delta\varphi$$

Égale à $-4\pi G\rho$ d'après (1), d'où l'équation de Poisson de la gravitation :

$$\boxed{\Delta\varphi = 4\pi G\rho}$$

Vérification du signe : pour une masse ponctuelle $M$, $\varphi = -GM/r$ et $\Delta(-GM/r) = 4\pi GM\,\delta^{(3)}(\vec{r}) = 4\pi G\rho$.

### Q12
#### Solution
Avec $\vec{\Gamma} = -\dfrac{d\varphi}{dr}\vec{u}_r$ (symétrie sphérique) :

$$\boxed{\vec{F} = m\vec{\Gamma} = -m\,\frac{d\varphi}{dr}\,\vec{u}_r}$$

La force est centrale (portée par $\vec{u}_r$), donc son moment en O est nul : $\vec{L}_O = \vec{OM}\wedge m\vec{v}$ est conservé, non nul, et le mouvement s'effectue dans le plan perpendiculaire à $\vec{L}_O$ (plan fixe). En coordonnées polaires $(r,\theta)$ dans ce plan, $r^2\dot{\theta} = \vec{L}_O\cdot\vec{u}_z/m$ est constant :

$$r^2\dot{\theta} = h \quad (h\ \text{constante})$$

C'est **deux fois la vitesse aréale** (constante des aires : $\dfrac{d\mathcal{A}}{dt} = \dfrac{h}{2}$).

### Q13
#### Solution
Sur l'orbite circulaire de rayon $r$, le point M est en mouvement circulaire uniforme : $\vec{a} = -\dfrac{v_c^2}{r}\vec{u}_r$. La relation fondamentale de la dynamique selon $\vec{u}_r$ donne $m\dfrac{v_c^2}{r} = m\dfrac{d\varphi}{dr}$ :

$$\boxed{\vec{v}_c(r) = \sqrt{r\,\frac{d\varphi}{dr}}\ \vec{u}_\theta}$$

### Q14
#### Solution
Avec $\varphi(r) = -GM_b/r$, on a $\dfrac{d\varphi}{dr} = \dfrac{GM_b}{r^2}$, donc :

$$\boxed{\vec{v}_c(r) = \sqrt{\frac{GM_b}{r}}\ \vec{u}_\theta}$$

Le modèle est qualifié de **keplerien** car on retrouve la loi $v_c \propto r^{-1/2}$ des orbites circulaires autour d'une masse ponctuelle, c'est-à-dire la troisième loi de Kepler (comme les planètes autour du Soleil).

### Q15
#### Solution
En dehors du bulbe ($r$ au-delà de quelques kpc), la figure 3 montre que $v_c = \lVert\vec{v}_c\rVert$ **reste approximativement constante** (plateau à $\approx 220$ km/s), alors que le modèle keplerien prévoit $v_c \propto r^{-1/2}$, décroissante. **Le modèle keplerien n'est donc pas valable** en périphérie : il faut une masse supplémentaire, invisible, répartie dans un halo.

### Q16
#### Solution
En symétrie sphérique, le théorème de Gauss gravitationnel donne $\vec{\Gamma}(r) = -\dfrac{GM(r)}{r^2}\vec{u}_r$ avec $M(r) = 4\pi\displaystyle\int_0^r \rho(r')\,r'^2\,dr'$, et $v_c^2 = r\dfrac{d\varphi}{dr} = \dfrac{GM(r)}{r}$. Avec $\rho(r) = \dfrac{C_0}{r_0^2+r^2}$ et l'intégrale fournie :

$$M(r) = 4\pi C_0\left[r - r_0\arctan\frac{r}{r_0}\right]$$

$$\boxed{v_c^2(r) = 4\pi G C_0\left[1 - \frac{r_0}{r}\arctan\frac{r}{r_0}\right]}$$

- à petit $r$ : $v_c \propto r$ (rotation solide du cœur) ;
- à grand $r$ ($r \gg r_0$) : $\arctan(r/r_0) \to \pi/2$ et $\dfrac{r_0}{r}\arctan\dfrac{r}{r_0} \to 0$, donc $v_c^2 \to 4\pi G C_0 = \text{constante}$ : **courbe de rotation plate**, conforme à l'observation.

La constante $r_0$ est le **rayon de cœur** du halo (échelle de transition entre $\rho \approx C_0/r_0^2$ au centre et $\rho \propto 1/r^2$ à l'extérieur). L'ajustement sur le plateau observé $v_c \approx 220$ km/s donne $C_0 = \dfrac{v_c^2}{4\pi G}$ :

$$C_0 = \frac{v_c^2}{4\pi G}$$

$$\boxed{C_0 \approx 5{,}8\times10^{19}\ \text{kg/m}}$$

soit environ $8{,}9\times10^{5}\ M_\odot/\text{pc}$.

### Q17
#### Solution
La masse du halo s'étendant jusqu'à $R_d = 30$ kpc est :

$$M_{halo} = 4\pi C_0\left[R_d - r_0\arctan\frac{R_d}{r_0}\right]$$

Comme $R_d \gg r_0$ :

$$M_{halo} \approx 4\pi C_0 R_d$$

$$M_{halo} \approx 4\pi \times 5{,}8\times10^{19} \times 30\times10^{3}\times3{,}1\times10^{16} \approx 6{,}7\times10^{41}\ \text{kg}$$

$$\boxed{M_{halo} \approx 3{,}4\times10^{11}\ M_\odot}$$

**Commentaire** : c'est environ **30 fois la masse visible** de la galaxie ($\sim 10^{10}\ M_\odot$) — la Voie lactée serait dominée par la matière noire.

**II.B — Gravitation modifiée (MOND)**

### Q18
#### Solution
$u = \dfrac{\lVert\text{grad}\,\varphi_m\rVert}{a_0}$ est sans dimension, donc $a_0$ a la dimension d'une **accélération** :

$$[a_0] = \text{m}\cdot\text{s}^{-2}$$

Pour $u$ non négligeable devant 1, on veut $\text{div}(\mu\,\text{grad}\,\varphi_m) = \text{div}(\text{grad}\,\varphi)$ avec $\varphi_m = \varphi$, ce qui impose $\mu = K = 1$ :

$$\boxed{K = 1}$$

### Q19
#### Solution
Les deux équations de Poisson donnent $\text{div}(\mu(u)\,\text{grad}\,\varphi_m) = 4\pi G\rho = \text{div}(\text{grad}\,\varphi)$. En posant :

$$\vec{h} = \mu(u)\,\text{grad}\,\varphi_m - \text{grad}\,\varphi$$

on a $\text{div}\,\vec{h} = 0$, d'où l'existence du vecteur $\vec{h}$ tel que :

$$\mu(u)\,\text{grad}\,\varphi_m = \text{grad}\,\varphi + \vec{h}$$

Avec l'hypothèse $\text{rot}\,\vec{h}$ négligeable devant $\text{grad}\,\varphi$ (et $\vec{h}$ nul à l'infini), on retiendra $\vec{h} \approx \vec{0}$, exact en symétrie sphérique.

### Q20
#### Solution
En symétrie sphérique, avec $\varphi(r) = -GM_b/r$ et $\vec{h} = \vec{0}$ : $\mu(u)\dfrac{d\varphi_m}{dr} = \dfrac{GM_b}{r^2}$. En régime $u \ll 1$, $\mu(u) \simeq u = \dfrac{1}{a_0}\dfrac{d\varphi_m}{dr}$, donc :

$$\left(\frac{d\varphi_m}{dr}\right)^2 = \frac{GM_b\,a_0}{r^2}$$

$$\frac{d\varphi_m}{dr} = \frac{\sqrt{GM_b a_0}}{r}$$

La vitesse circulaire (Q13 généralisée à $\varphi_m$) vaut $v_c^2 = r\dfrac{d\varphi_m}{dr} = \sqrt{GM_b a_0}$, soit :

$$\boxed{v_c \simeq (GM_b\,a_0)^{1/4}}$$

c'est-à-dire $v_c \simeq (GM_b a_0)^{1/n}$ avec $n = 4$.

La théorie MOND prévoit donc une **vitesse circulaire constante** en périphérie, comme observé.

### Q21
#### Solution
On ajuste $v_c \approx 220$ km/s avec $M_b \approx M_g \sim 10^{10}\ M_\odot = 2{,}0\times10^{40}$ kg :

$$a_0 = \frac{v_c^4}{GM_b}$$

$$\boxed{a_0 \approx 1{,}7\times10^{-9}\ \text{m}\cdot\text{s}^{-2}}$$

**Commentaire** : l'accélération subie par le Soleil (à $r = 8{,}5$ kpc $\approx 2{,}6\times10^{20}$ m) est $a_\odot = \dfrac{v_c^2}{r} \approx 1{,}8\times10^{-10}\ \text{m}\cdot\text{s}^{-2}$, donc $u = a_\odot/a_0 \approx 0{,}1 \ll 1$ : le Soleil est en **régime MOND profond**, ce qui explique la courbe plate. L'ordre de grandeur $a_0 \sim 10^{-9}\ \text{m/s}^2$ (valeur usuelle de MOND $\sim 1{,}2\times10^{-10}\ \text{m/s}^2$, voisin de $cH_0$) est celui des accélérations galactiques : c'est précisément à cette échelle que la gravitation newtonienne échoue.

## Partie III — Expérience Gbar : peser l'antimatière ?

**III.A — Piéger une particule**

### Q22
#### Solution
Le piège étant initialement vide de charge, le potentiel vérifie l'équation de **Laplace** $\Delta V = 0$. De $\vec{F} = q\vec{E} = -q\,\text{grad}\,V = a(x\vec{u}_x + y\vec{u}_y) + bz\vec{u}_z$ :

En coordonnées cartésiennes, $\Delta V$ s'annule (vide de charge) et chaque dérivée seconde de V vaut respectivement $-a/q$, $-a/q$, $-b/q$ ; il vient :

$$\Delta V = -\frac{2a+b}{q} = 0$$

$$\boxed{b = -2a}$$

$$\boxed{b = -2a}$$

En intégrant : $V(x,y,z) = \alpha + \beta(x^2+y^2-2z^2)$ avec $\beta = -a/(2q)$. Conditions aux limites $V(0,0,z_0) = 0$ et $V(x,y,0) = V_0$ pour $x^2+y^2 = r_0^2$ :

$$\alpha - 2\beta z_0^2 = 0$$

$$\alpha + \beta r_0^2 = V_0$$

Avec $2z_0 = \sqrt{2}\,r_0$ (soit $2z_0^2 = r_0^2$) :

$$\boxed{\alpha = \frac{V_0}{2}}$$

$$\boxed{\beta = \frac{V_0}{2r_0^2}}$$

### Q23
#### Solution
Équipotentielles $V = \text{constante}$, soit $x^2+y^2-2z^2 = \text{constante}$ :

- dans le plan $xOy$ ($z=0$) : des **cercles** centrés sur O ;
- dans le plan $xOz$ ($y=0$) : des **hyperboles** $x^2 - 2z^2 = \text{constante}$ (les électrodes en sont les cas particuliers $r_0^2$ et $-2z_0^2$).

Les lignes de champ $\vec{E} = -\text{grad}\,V = -2\beta(x\vec{u}_x + y\vec{u}_y - 2z\vec{u}_z)$ sont les trajectoires orthogonales : dans $xOy$, des **droites radiales** ; dans $xOz$, les courbes $x^2 z = \text{constante}$. Elles sont orientées des potentiels élevés vers les potentiels faibles, c'est-à-dire **de l'anneau E0 (à $V_0$) vers les coupelles E1, E2 (à la masse)**.

```text
        z
        |   E2 (V=0)
   -----+-----   coupelle (hyperboloïde, nappe sup.)
        |  lignes de champ : de l'anneau vers les coupelles
   E0 = anneau (V0)  →  équipotentielles hyperboliques en xOz
        |   cercles en xOy, champ radial
   -----+-----   coupelle E1 (V=0)
        |
```

### Q24
#### Solution
PFD sur la particule de masse $m$ et de charge $q$ : $m\vec{a} = q\vec{E} = -2q\beta(x\vec{u}_x + y\vec{u}_y - 2z\vec{u}_z)$, soit :

$$m\ddot{x} = -2q\beta x$$

$$m\ddot{y} = -2q\beta y$$

$$m\ddot{z} = +4q\beta z$$

En O $(0,0,0)$, la force est nulle : **O est une position d'équilibre**. Selon $x$ et $y$, la force est de rappel si $q\beta > 0$ ; selon $z$, elle est de rappel si $q\beta < 0$. Comme $\beta = V_0/(2r_0^2) > 0$, au moins une des trois directions est toujours instable, **quel que soit le signe de $q$** : l'équilibre en O est globalement instable.

**III.B — La trappe de Penning**

### Q25
#### Solution
Avec $\vec{B}_0 = B_0\vec{u}_z$, la force de Lorentz $\vec{F} = q(\vec{E} + \vec{v}\wedge\vec{B}_0)$ donne, pour l'antiproton ($q = -e$, masse $m_p$), avec $\omega_c = qB_0/m_p = -eB_0/m_p$ et $\omega_0^2 = eV_0/(m_p r_0^2) = 2e\beta/m_p$ :

$$\ddot{z} = -\frac{4e\beta}{m_p}z$$

$$\boxed{\ddot{z} + 2\omega_0^2 z = 0}$$

Pour $\zeta = x + iy$, en combinant les deux équations transverses ($
\ddot{x} = \omega_0^2 x + \omega_c\dot{y}$, $\ddot{y} = \omega_0^2 y - \omega_c\dot{x}$) :

$$\boxed{\ddot{\zeta} + i\omega_c\dot{\zeta} - \omega_0^2\zeta = 0}$$

En posant $\zeta \propto e^{i\omega t}$ : $\omega^2 + \omega_c\omega + \omega_0^2 = 0$. Les racines sont réelles (mouvement oscillant confiné) si $\omega_c^2 \geq 4\omega_0^2$, soit $B_0 \geq B_{min}$ avec :

$$B_{min} = \frac{2m_p\omega_0}{e}$$

c'est-à-dire, avec $\omega_0 = \sqrt{eV_0/(m_p r_0^2)}$ :

$$B_{min} = \frac{2}{r_0}\sqrt{\frac{m_p V_0}{e}}$$

Application numérique ($V_0 = 5{,}0$ V, $r_0 = 5{,}7$ mm) :

$$\boxed{B_{min} \approx 8{,}1\times10^{-2}\ \text{T}}$$

Comme $B_0 = 1{,}0$ T $\geq B_{min}$, l'antiproton est confiné.

### Q26
#### Solution
$$\omega_0 = \sqrt{\frac{eV_0}{m_p r_0^2}}$$

$$\omega_0 \approx 3{,}8\times10^{6}\ \text{rad/s}$$

$$\omega_c = -\frac{eB_0}{m_p}$$

$$\omega_c \approx -9{,}4\times10^{7}\ \text{rad/s}$$

Les racines de $\omega^2+\omega_c\omega+\omega_0^2=0$ sont $\omega_+ \approx \lvert\omega_c\rvert$ et $\omega_- \approx \omega_0^2/\lvert\omega_c\rvert$ (car $\lvert\omega_c\rvert \gg \omega_0$). Le mouvement confiné est la composition de **trois mouvements** :

- un mouvement **rapide**, cyclotron, de pulsation $\omega_+ \approx \lvert\omega_c\rvert \approx 9{,}4\times10^{7}$ rad/s ;
- un mouvement axial lent, de pulsation $\sqrt{2}\,\omega_0 \approx 5{,}4\times10^{6}$ rad/s ;
- un mouvement radial lent, **magnétron**, de pulsation $\omega_- \approx \omega_0^2/\lvert\omega_c\rvert \approx 1{,}5\times10^{5}$ rad/s.

### Q27
#### Solution
**Température d'entrée** : gaz monoatomique, $\frac{3}{2}k_B T = 5$ MeV $= 8{,}0\times10^{-13}$ J :

$$T = \frac{2E_c}{3k_B}$$

$$\boxed{T \approx 3{,}8\times10^{10}\ \text{K}}$$

**Rayonnement** : la puissance moyenne rayonnée (formule de Larmor) est $\langle P_{ray}\rangle_{T_0} = \dfrac{\mu_0 e^2}{6\pi c}\langle\ddot{z}^2\rangle$. Pour l'oscillation axiale de pulsation $\sqrt{2}\omega_0$, $\langle\ddot{z}^2\rangle = 2\omega_0^2\,E/m_p$ (où E est l'énergie mécanique), d'où $\dfrac{dE}{dt} = -\dfrac{E}{\tau}$ avec :

$$\boxed{\tau = \frac{3\pi m_p c}{\mu_0 e^2 \omega_0^2}}$$

$$\tau \approx 1{,}0\times10^{13}\ \text{s}$$

soit environ $3\times10^{5}$ ans.

Passer de 5 MeV à 150 eV (rapport $3{,}3\times10^{4}$) demanderait $t = \tau\ln(3{,}3\times10^{4}) \approx 10^{14}$ s $\approx 3\times10^{6}$ ans : le rayonnement seul est **inefficace**, il faut un refroidissement complémentaire (thermalisation par chocs élastiques sur un nuage d'électrons confinés).

**III.C — Principe de la mesure**

### Q28
#### Solution
Le gaz d'ions $\bar{H}^+$ à $T = 10\ \mu$K est un gaz parfait : $\frac{1}{2}m_p\langle v^2\rangle = \frac{3}{2}k_B T$. La vitesse initiale moyenne de l'antihydrogène produit (masse $\approx m_p$) est :

$$v_0 = \sqrt{\frac{3k_B T}{m_p}}$$

$$v_0 \approx 0{,}50\ \text{m/s}$$

L'écart-type d'une composante de la vitesse (distribution de Maxwell) est :

$$\boxed{\sigma_v = \sqrt{\frac{k_B T}{m_p}} \approx 0{,}29\ \text{m}\cdot\text{s}^{-1}}$$

### Q29
#### Solution
Égalité des masses inerte et grave admise (partie I) : l'antihydrogène de masse $m_p$ subit la force $m_p\bar{g}$ (intensité de pesanteur $\bar{g}$ inconnue, éventuellement négative). La chute sur la hauteur $h$ en un temps $t_c$ avec la vitesse initiale verticale $v_0$ s'écrit $h = v_0 t_c + \frac{1}{2}\bar{g}t_c^2$, donc :

$$\boxed{\bar{g} = \frac{2(h - v_0 t_c)}{t_c^2}}$$

### Q30
#### Solution
$h = 10{,}0$ cm $= 0{,}10$ m, $t_c = 0{,}143$ s, $v_0 = 0$ :

$$\bar{g} = \frac{2h}{t_c^2}$$

$$\boxed{\bar{g} \approx 9{,}8\ \text{m}\cdot\text{s}^{-2}}$$

C'est-à-dire $\bar{g} \approx g$.

L'antihydrogène tombe comme la matière : pas d'antigravité dans cette mesure.

### Q31
#### Solution
$\bar{g} = 2(h - v_0 t_c)/t_c^2$ dépend de $h$ (incertitude $\sigma_h$) et de $v_0$ (incertitude $\sigma_v$), indépendantes et gaussiennes. Pour une mesure :

$$\delta\bar{g}_1^2 = \left(\frac{2\sigma_h}{t_c^2}\right)^2 + \left(\frac{2\sigma_v}{t_c}\right)^2$$

Pour N antiatomes indépendants, l'écart-type sur la moyenne est divisé par $\sqrt{N}$ :

$$\delta\bar{g} = \frac{2}{t_c\sqrt{N}}\sqrt{\sigma_v^2 + \frac{\sigma_h^2}{t_c^2}}$$

Avec $\sigma_v^2 = k_B T/m_p$ (Q28) :

$$\boxed{\delta\bar{g} = \frac{2}{t_c\sqrt{N}}\sqrt{\frac{k_B T}{m_p} + \frac{\sigma_h^2}{t_c^2}}}$$

### Q32
#### Solution
On veut $\dfrac{\delta\bar{g}}{\bar{g}} < 1\%$ avec $\bar{g} = 2h/t_c^2$, $T = 10\ \mu$K, $\sigma_h = 100\ \mu$m, $t_c = 0{,}143$ s, $h = 0{,}10$ m. La condition s'écrit :

$$N > \left(\frac{t_c}{0{,}01\,h}\right)^2\left(\frac{k_B T}{m_p} + \frac{\sigma_h^2}{t_c^2}\right)$$

Numériquement : $\dfrac{k_B T}{m_p} = 8{,}2\times10^{-2}\ \text{m}^2\cdot\text{s}^{-2}$ et $\dfrac{\sigma_h^2}{t_c^2} = \left(\dfrac{10^{-4}}{0{,}143}\right)^2 \approx 4{,}9\times10^{-7}\ \text{m}^2\cdot\text{s}^{-2}$ (terme négligeable), d'où :

Numériquement, $N > (143)^2 \times 8{,}2\times10^{-2}$ :

$$\boxed{N \gtrsim 1{,}7\times10^{3}\ \text{antiatomes}}$$

## Bilan

- **Partie I (Eötvös)** : pendule de torsion, $E_m = \frac{1}{2}J\dot{\theta}^2 + \frac{1}{2}C(\theta-\theta_0)^2$ ; oscillateur faiblement amorti, pseudo-période $T \simeq T_0(1+\varepsilon^2/8)$ avec $\varepsilon = \alpha/\sqrt{JC}$ ; mesure de C par régression de $T^2$ en $L^2$ ($C \approx 3{,}0\times10^{-7}$ N·m/rad) ; forces d'inertie d'entraînement $\vec{F}_{ie} = m_i\omega_t^2\vec{\rho}$ ; $\Delta\theta = \dfrac{2L\omega_t^2R_t\cos\lambda}{C}(m_{i1}-m_{i2})$ ; précision $\delta m \approx 1{,}3\times10^{-7}$.
- **Partie II (matière noire, MOND)** : $\Delta\varphi = 4\pi G\rho$ ; $v_c^2 = r\,d\varphi/dr$ ; modèle keplerien $v_c = \sqrt{GM_b/r}$ non valable en périphérie (plateau à 220 km/s) ; halo $\rho = C_0/(r_0^2+r^2)$ donnant $v_c^2 \to 4\pi G C_0$ et $M_{halo}(30\ \text{kpc}) \approx 3{,}4\times10^{11}\ M_\odot$ ; MOND : $v_c = (GM_b a_0)^{1/4}$ avec $a_0 \approx 1{,}7\times10^{-9}$ m/s², régime $u \ll 1$ au Soleil.
- **Partie III (Gbar)** : piège quadripolaire $V = \frac{V_0}{2}\left[1 + \frac{x^2+y^2-2z^2}{r_0^2}\right]$, équilibre instable en O ; piège de Penning : $\ddot{z}+2\omega_0^2 z = 0$, $\ddot{\zeta}+i\omega_c\dot{\zeta}-\omega_0^2\zeta=0$, confinement si $B_0 \geq B_{min} \approx 0{,}08$ T ; pulsations $|\omega_c| \approx 9{,}4\times10^7$, $\sqrt{2}\omega_0 \approx 5{,}4\times10^6$, $\omega_0^2/|\omega_c| \approx 1{,}5\times10^5$ rad/s ; refroidissement radiatif $\tau \approx 10^{13}$ s insuffisant ; chute libre : $\bar{g} = 2(h-v_0t_c)/t_c^2$, mesure $\bar{g} \approx 9{,}8$ m/s², $\delta\bar{g} = \frac{2}{t_c\sqrt{N}}\sqrt{k_BT/m_p + \sigma_h^2/t_c^2}$, $N \gtrsim 1{,}7\times10^3$ pour 1 %.
- **Limites** : figures 1 à 4 illisibles dans la source texte ; les géométries utilisées (barre normale au méridien, Soleil à 8,5 kpc, plateau à 220 km/s) sont celles décrites dans le texte ; les schémas des Q2 et Q23 sont décrits en texte.
