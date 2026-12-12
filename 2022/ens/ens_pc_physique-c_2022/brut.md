# ENS PC — Physique C 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Physique C du concours ENS, filière PC, session 2022 (jeudi 28 avril 2022, 08h00–14h00, calculatrice interdite). Le sujet, intitulé « Effets géométriques et topologiques en physique », comporte 11 pages et **59 questions** réparties en cinq parties essentiellement indépendantes :

- **Partie I — Pendule de Foucault (Q1–Q13)** : dynamique en référentiel terrestre tournant, force de Coriolis, rotation du plan d'oscillation, non-holonomie et angle solide balayé ;
- **Partie II — Rotation du plan de polarisation dans une fibre optique (Q14–Q22)** : guidage (ouverture numérique, modes, fibre monomode), enroulement hélicoïdal, rotation du plan de polarisation ;
- **Partie III — Évolution temporelle en mécanique quantique (Q23–Q35)** : approximation adiabatique, connexion et phase de Berry, boucle fermée de paramètres ;
- **Partie IV — Monopole magnétique (Q36–Q40)** : incompatibilité avec div B = 0, potentiels vecteur Nord/Sud, corde de Dirac, flux quantifié ;
- **Partie V — Ondes dans l'atmosphère terrestre (Q41–Q59)** : équations en couche mince avec Coriolis, ondes de Rossby et ondes d'inertie-gravité, nombre de Chern et ondes équatoriales (Yanaï, Kelvin).

Notions mobilisées : mécanique du point en référentiel non galiléen, optique géométrique et guidée, mécanique quantique adiabatique, électromagnétisme (flux, Stokes), fluide parfait en couche mince (équations d'Euler linéarisées, ondes de gravité). Le fil conducteur est la notion d'holonomie : après un cycle fermé, le système n'est pas revenu à son état initial (plan d'oscillation tourné, polarisation tournée, phase de Berry, flux de monopole).

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures 1 à 6 sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée, la limite étant signalée (voir la revue).

Données utiles : $g = 9{,}81\ \mathrm{m\cdot s^{-2}}$, $\Omega = 2\pi/86400 \approx 7{,}27\cdot10^{-5}\ \mathrm{rad\cdot s^{-1}}$, $\ell = 67\ \mathrm{m}$, $m = 36\ \mathrm{kg}$, latitude de Paris $\lambda = 49°$, $R_T = 6{,}4\cdot10^{6}\ \mathrm{m}$.

## Partie I — Pendule de Foucault

*Partie 1.1 — sans Coriolis (Q1–Q4).* On note $(\vec{e_x},\vec{e_y},\vec{e_z})$ la base locale (terrestre) avec $\vec{e_z}$ verticale ascendante, $\vec{e_y}$ horizontale vers le nord, et $(\vec{e_r},\vec{e_\alpha})$ la base mobile du plan d'oscillation : $\vec{e_r} = \sin\alpha\,\vec{n} - \cos\alpha\,\vec{e_z}$ et $\vec{e_\alpha} = \cos\alpha\,\vec{n} + \sin\alpha\,\vec{e_z}$, où $\vec{n}$ est le vecteur horizontal du plan d'oscillation.

### Q1
#### Solution
La force d'inertie d'entraînement vaut $\vec{F}_{ie} = -m\vec{\Omega}\wedge(\vec{\Omega}\wedge\vec{r})$, de norme au plus $m\Omega^2 R_T$. Or :

$$\frac{\Omega^2 R_T}{g} = \frac{(7{,}27\cdot10^{-5})^2 \times 6{,}4\cdot10^{6}}{9{,}81} \approx 3{,}4\cdot10^{-3} \ll 1$$

Elle est donc négligeable devant le poids. De plus, elle est pratiquement constante à l'échelle du laboratoire et dirigée suivant la verticale : elle est absorbée dans la définition de la verticale locale (la verticale « apparente », celle du fil à plomb, inclut déjà l'effet centrifuge) ; l'écart angulaire restant entre la direction radiale et la verticale locale est au plus $\Omega^2 R_T/(2g) \approx 1{,}7\cdot10^{-3}\ \mathrm{rad} \approx 0{,}1°$, négligeable. On peut donc prendre le poids parallèle à $Oz$.

### Q2
#### Solution
Équation du mouvement dans le référentiel terrestre (Coriolis négligée ici) :

$$m\vec{a} = \vec{T} + m\vec{g} = -T\vec{e_r} - mg\vec{e_z}$$

Avec $\vec{r} = \ell\vec{e_r}$ et $\vec{a} = \ell(\ddot{\alpha}\,\vec{e_\alpha} - \dot{\alpha}^2\vec{e_r})$, la projection dans la base mobile donne :

$$-m\ell\dot{\alpha}^2 = -T + mg\cos\alpha$$

$$m\ell\ddot{\alpha} = -mg\sin\alpha$$

### Q3
#### Solution
Aux petits angles ($\sin\alpha \approx \alpha$) : $\ddot{\alpha} + \frac{g}{\ell}\alpha = 0$ : oscillateur harmonique de pulsation propre :

$$\boxed{\omega_0 = \sqrt{\frac{g}{\ell}}}$$

Période :

$$T_0 = 2\pi\sqrt{\frac{\ell}{g}} = 2\pi\sqrt{\frac{67}{9{,}81}} \approx \boxed{16{,}4\ \mathrm{s}}$$

### Q4
#### Solution
La cote de la masse est $z = -\ell\cos\alpha$, donc $\dot{z} = \ell\,\alpha\,\dot{\alpha} = O(\alpha^2)$ : au premier ordre en $\alpha$, $\dot{z} \approx 0$ et $z \approx -\ell$ (constante). **Le mouvement est horizontal au premier ordre en $\alpha$.**

*Partie 1.2 — effet de la force de Coriolis (Q5–Q12).*

### Q5
#### Solution
$$\omega_0 = \sqrt{\frac{9{,}81}{67}} \approx 0{,}383\ \mathrm{rad\cdot s^{-1}}, \qquad \Omega = \frac{2\pi}{86400} \approx 7{,}27\cdot10^{-5}\ \mathrm{rad\cdot s^{-1}}$$

$$\boxed{\frac{\Omega}{\omega_0} \approx 1{,}9\cdot10^{-4} \ll 1}$$

### Q6
#### Solution
Le vecteur $\vec{e_3}$ de l'axe terrestre se décompose dans la base locale :

$$\boxed{\vec{e_3} = \cos\lambda\,\vec{e_y} + \sin\lambda\,\vec{e_z}}$$

La force de Coriolis $\vec{F}_C = -2m\vec{\Omega}\wedge\vec{v}$ avec $\vec{v} = \dot{x}\vec{e_x} + \dot{y}\vec{e_y}$ a pour composantes horizontales $2m\Omega\sin\lambda\,\dot{y}\,\vec{e_x} - 2m\Omega\sin\lambda\,\dot{x}\,\vec{e_y}$ (sa composante verticale $2m\Omega\cos\lambda\,\dot{x}\,\vec{e_z}$ est absorbée par la tension, le mouvement selon $Oz$ étant négligé). Avec $\vec{F} = -m\omega_0^2 x\,\vec{e_x} - m\omega_0^2 y\,\vec{e_y}$, on obtient bien (1) avec :

$$\boxed{\tilde{\Omega} = \Omega\sin\lambda \approx 7{,}27\cdot10^{-5} \times \sin 49° \approx 5{,}5\cdot10^{-5}\ \mathrm{rad\cdot s^{-1}}}$$

### Q7
#### Solution
En posant $u = x + iy$ et en combinant les deux équations de (1) :

$$\boxed{\ddot{u} + 2i\tilde{\Omega}\,\dot{u} + \omega_0^2 u = 0}$$

Équation caractéristique $r^2 + 2i\tilde{\Omega}r + \omega_0^2 = 0$, de racines $r = -i\tilde{\Omega} \pm i\omega$ avec $\omega = \sqrt{\omega_0^2 + \tilde{\Omega}^2}$ :

$$\boxed{u(t) = e^{-i\tilde{\Omega}t}\left(A e^{i\omega t} + B e^{-i\omega t}\right)}$$

### Q8
#### Solution
$u(0) = x_0$ et $\dot{u}(0) = 0$ donnent $A + B = x_0$ et $A - B = \frac{\tilde{\Omega}}{\omega}x_0$, soit :

$$\boxed{u(t) = x_0\, e^{-i\tilde{\Omega}t}\left[\cos(\omega t) + i\frac{\tilde{\Omega}}{\omega}\sin(\omega t)\right]}$$

### Q9
#### Solution
D'après Q5, $\tilde{\Omega}/\omega_0 \approx 1{,}9\cdot10^{-4} \ll 1$, donc $\omega \approx \omega_0$ et $\tilde{\Omega}/\omega \ll 1$ :

$$\boxed{u(t) \approx x_0\cos(\omega_0 t)\, e^{-i\tilde{\Omega}t}}$$

**Interprétation** : la masse oscille suivant un segment de droite, d'amplitude $x_0\cos(\omega_0 t)$, dont la direction fait l'angle $-\tilde{\Omega}t$ avec $Ox$ : le plan d'oscillation tourne à la vitesse angulaire $-\tilde{\Omega} = -\Omega\sin\lambda$ dans le référentiel terrestre (sens horaire vu du dessus dans l'hémisphère nord).

### Q10
#### Solution
En 24 h ($T = 86400\ \mathrm{s} = 2\pi/\Omega$) :

$$\psi = -\tilde{\Omega}T = -2\pi\sin\lambda \approx -2\pi\sin 49° \approx \boxed{-272°}$$

Le plan revient à sa position initiale après 24 h si $\psi \equiv 0 \pmod{2\pi}$, c'est-à-dire $\sin\lambda = 0$ : **uniquement à l'équateur** ($\lambda = 0$). (Aux pôles, le plan tournerait de 360° en 24 h.)

### Q11
#### Solution
La période $T_0 = 2\pi\sqrt{\ell/g}$ ne dépend pas de $m$ : une grande longueur $\ell = 67$ m donne une période longue ($T_0 \approx 16$ s), donc une rotation du plan par période $\tilde{\Omega}T_0 \approx 9\cdot10^{-4}\ \mathrm{rad} \approx 0{,}05°$, faible mais qui s'accumule (272° en 24 h) et devient mesurable. Une masse élevée $m = 36$ kg rend l'amortissement par frottement de l'air négligeable (le temps caractéristique d'amortissement est proportionnel à $m$), donc les oscillations persistent assez longtemps pour observer la rotation ; elle autorise aussi de grandes amplitudes.

### Q12
#### Solution
**Non, pas complètement.** La mesure de la vitesse de rotation du plan d'oscillation donne $\tilde{\Omega} = \Omega\sin\lambda$, donc la latitude $|\lambda|$ (le sens de rotation — horaire dans l'hémisphère nord — donne l'hémisphère). En revanche, rien ne dépend de la longitude : le pendule de Foucault ne permet pas de se repérer entièrement et de se diriger sur le globe, seulement de déterminer la latitude.

*Non-holonomie géométrique (Q13).*

### Q13
#### Solution
Schéma : $\gamma$ est le parallèle de latitude $\lambda$ (cercle de centre sur l'axe des pôles, de rayon $R_T\cos\lambda$), parcouru dans le sens est en 24 h par le point d'attache $R$. La surface « entourée » est la calotte nord au-dessus de $\gamma$ :

$$h(\gamma) = \frac{1}{4\pi R_T^2}\int_0^{2\pi}\!\!\int_0^{\pi/2-\lambda} R_T^2\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\phi$$

$$\boxed{h(\gamma) = \frac{1-\sin\lambda}{2} = \frac{\chi}{4\pi} \quad\text{avec}\quad \chi = 2\pi(1-\sin\lambda) \approx 1{,}54\ \mathrm{rad} \approx 88{,}3°}$$

Comparaison avec Q10 : $|\psi| = 2\pi\sin\lambda \approx 271{,}7° = 360° - 88{,}3°$, c'est-à-dire $\psi \equiv \chi \pmod{2\pi}$ (au signe près) : **l'angle de rotation du plan d'oscillation après un tour de la Terre est égal, modulo $2\pi$, à l'angle solide balayé par $\gamma$** — c'est la relation d'holonomie (Gauss–Bonnet sphérique).

## Partie II — Rotation du plan de polarisation dans une fibre optique

*Partie 2.1 — fibre à saut d'indice (Q14–Q16).* Cœur d'indice $n_1$, gaine d'indice $n_2 < n_1$, rayon du cœur $r$, air d'indice 1.

### Q14
#### Solution
Réfraction à l'entrée de la fibre (face perpendiculaire à l'axe) : $\sin\theta_{in} = n_1\sin\theta$, où $\theta$ est l'angle du rayon refracté avec l'axe. À l'interface cœur/gaine, l'angle d'incidence vaut $i = \frac{\pi}{2} - \theta$ ; la réflexion totale exige $\sin i > n_2/n_1$, soit $\cos\theta > n_2/n_1$, c'est-à-dire :

$$\sin\theta < \sqrt{1-\frac{n_2^2}{n_1^2}} \quad\Rightarrow\quad \sin\theta_{in} < \sqrt{n_1^2 - n_2^2}$$

$$\boxed{\theta_{in} < \theta_c \quad\text{avec}\quad ON = \sin\theta_c = \sqrt{n_1^2 - n_2^2}}$$

### Q15
#### Solution
Dans le cœur, $|\vec{k}| = n_1\frac{2\pi}{\lambda}$ et $k_y = n_1\frac{2\pi}{\lambda}\sin\theta$. La condition de quantification $k_y\Delta y = 2p\pi$ avec $\Delta y = 2r$ (distance transverse entre deux réflexions successives sur les faces opposées du cœur, d'après la figure 3) donne :

$$\sin\theta_p = \frac{p\lambda}{2n_1 r} \quad\Rightarrow\quad \boxed{\sin\theta_{in,p} = n_1\sin\theta_p = \frac{p\lambda}{2r}}$$

Le guidage impose $\sin\theta_{in,p} < ON$, donc $p < \frac{2r\,ON}{\lambda}$ : le nombre de modes propagatifs est

$$\boxed{N \approx \frac{2r\,ON}{\lambda}}$$

(p = 0, 1, …). Fibre monomode (seul $\theta_{in} = 0$, c'est-à-dire $p = 0$) si $\frac{2r\,ON}{\lambda} < 1$, soit :

$$\boxed{r < r_c = \frac{\lambda}{2\,ON} = \frac{\lambda}{2\sqrt{n_1^2-n_2^2}}}$$

### Q16
#### Solution
Paquet axial ($\theta_{in}=0$) : il parcourt la longueur $\ell$ à la vitesse $c/n_1$ :

$$t_0 = \frac{n_1\ell}{c}$$

Paquet à $\theta_{in} = \theta_c$ : angle interne $\theta$ avec $\cos\theta = \sqrt{1-\sin^2\theta_c/n_1^2} = n_2/n_1$ ; le chemin en zigzag vaut $\ell/\cos\theta$, parcouru à $c/n_1$ :

$$t_c = \frac{n_1\ell}{c\cos\theta} = \frac{n_1^2\ell}{c\,n_2}$$

Décalage temporel :

$$\boxed{\Delta t = t_c - t_0 = \frac{n_1\ell}{c\,n_2}(n_1-n_2) \approx \frac{\ell\,ON^2}{2c}}$$

(car $n_1 - n_2 = \frac{ON^2}{n_1+n_2}$ et $n_1 \approx n_2$). Chaque paquet encode un bit : il faut une période bit $\geq \Delta t$, d'où le débit maximal :

$$\boxed{D_{max} = \frac{1}{\Delta t} \approx \frac{2c}{\ell\,ON^2}}$$

*Partie 2.2 — propriétés géométriques de la lumière guidée (Q17–Q22).* Fibre monomode enroulée sur un cylindre de rayon $R$, un tour d'hélice de pas $p$.

### Q17
#### Solution
Un tour d'hélice est l'hypoténuse du « déroulé » (circonférence $2\pi R$, pas $p$) :

$$\boxed{\ell = \sqrt{p^2 + (2\pi R)^2}}$$

et l'angle $\theta$ entre l'axe du cylindre et la fibre vérifie :

$$\boxed{\tan\theta = \frac{2\pi R}{p}}$$

### Q18
#### Solution
Dans le cœur, $|\vec{k}| = k = n_1\frac{2\pi}{\lambda}$ est constant et $k_z$ est constant : l'extrémité de $\vec{k}$ décrit un **cercle de la sphère de rayon $k$ à $k_z$ fixé** (un « parallèle » de la sphère des $\vec{k}$), parcouru exactement une fois par tour d'hélice. C'est la courbe $\gamma$.

### Q19
#### Solution
Schéma : sphère de rayon $k$ centrée en $O$ dans l'espace $(k_x,k_y,k_z)$ ; $\gamma$ est le parallèle de colatitude $\theta$ (angle entre $\vec{k}$ et l'axe $Oz$), parcouru dans le sens direct. L'aire de la calotte contenant le pôle nord ($k_z = k$) est :

$$\boxed{S_\gamma = 2\pi k^2(1-\cos\theta)}$$

soit $g_\gamma = \frac{S_\gamma}{k^2} = 2\pi(1-\cos\theta)$.

### Q20
#### Solution
Pour balayer les valeurs de $g_\gamma$ à fibre et longueur d'onde fixées, on a fait varier l'angle $\theta$ de l'hélice — en enroulant la fibre sur des cylindres de rayons $R$ différents, ou avec des pas $p$ différents (ou un nombre de tours différent) — et on a mesuré l'angle de rotation $\beta$ du plan de polarisation en sortie (analyseur/polariseur tournant). Les points de la figure 5 s'alignent sur une droite passant par l'origine, de pente $-1$ :

$$\boxed{\beta = -g_\gamma = -2\pi(1-\cos\theta) \pmod{2\pi}}$$

(soit $\beta \approx -\pi\theta^2$ pour $\theta$ petit).

### Q21
#### Solution
Si $\gamma$ est l'équateur de la sphère ($\theta = \frac{\pi}{2}$, fibre bouclée dans un plan perpendiculaire à l'axe du cylindre), alors $g_\gamma = 2\pi$ et $\beta = -2\pi \equiv 0 \pmod{2\pi}$ : **aucune rotation observable du plan de polarisation** (la polarisation est inchangée entre l'entrée et la sortie).

### Q22
#### Solution
| Pendule de Foucault (partie I) | Fibre optique (partie II) |
|---|---|
| $\gamma$ = parallèle de latitude $\lambda$ sur la sphère terrestre (trajectoire du point d'attache) | $\gamma$ = parallèle ($k_z$ = cte) sur la sphère de rayon $k$ (trajectoire de l'extrémité de $\vec{k}$) |
| surface balayée : calotte d'aire $2\pi R_T^2(1-\sin\lambda)$ | aire $S_\gamma = 2\pi k^2(1-\cos\theta)$ |
| holonomie = rotation du plan d'oscillation, $\psi = -2\pi\sin\lambda$ en 24 h | holonomie = rotation du plan de polarisation, $\beta = -S_\gamma/k^2$ |
| couplage : composante verticale $\Omega\sin\lambda$ de la rotation terrestre | couplage : angle $\theta$ de l'hélice (géométrie de l'enroulement) |
| rotation nulle à l'équateur ($\lambda = 0$) | rotation nulle (mod $2\pi$) pour $\gamma$ = équateur ($\theta = \pi/2$) |

## Partie III — Évolution temporelle en mécanique quantique

*Partie 3.1 — approximation adiabatique (Q23–Q30).* Particule dans $V(x;\vec{\lambda})$, états stationnaires $\phi_n(x;\vec{\lambda})$, énergies $E_n(\vec{\lambda})$.

### Q23
#### Solution
$\vec{\lambda}$ = cste, donc $\partial\phi_n/\partial t = 0$ et $i\hbar\partial\psi/\partial t = i\hbar\sum_n \dot{c}_n\phi_n$. La projection de l'équation de Schrödinger (5) sur $\phi_p^*$ (base orthonormée) donne :

$$i\hbar\dot{c}_p = E_p c_p \quad\Rightarrow\quad c_p(t) = c_p(0)e^{-iE_p t/\hbar}$$

$$\boxed{\psi(x,t) = \sum_{n} c_n(0)\, e^{-iE_n t/\hbar}\,\phi_n(x;\vec{\lambda})}$$

### Q24
#### Solution
Si $c_n(0) = \delta_{np}$ : $\psi(x,t) = e^{-iE_p t/\hbar}\phi_p(x;\vec{\lambda})$, donc $|\psi(x,t)|^2 = |\phi_p(x;\vec{\lambda})|^2$ : **la densité de probabilité de présence est indépendante du temps** (état stationnaire).

### Q25
#### Solution
Le membre de gauche de (5) s'écrit $i\hbar\sum_n\left(\dot{c}_n\phi_n + c_n\frac{d\phi_n}{dt}\right)$ avec $\frac{d\phi_n}{dt} = \dot{\vec{\lambda}}\cdot\vec{\nabla}_{\!\lambda}\phi_n$. En projetant sur $\phi_p^*$ :

$$i\hbar\dot{c}_p = E_p c_p - \hbar\sum_n \alpha_{pn}(t)c_n$$

avec :

$$\boxed{\alpha_{pn}(t) = i\,\dot{\vec{\lambda}}(t)\cdot\langle\phi_p|\vec{\nabla}_{\!\lambda}\phi_n\rangle = i\langle\phi_p|\tfrac{d\phi_n}{dt}\rangle}$$

### Q26
#### Solution
Si $\vec{\lambda}$ = cste, $c_n(t) = c_n(0)e^{-iE_n t/\hbar}$, donc :

$$d_n(t) = c_n(t)\,e^{\frac{i}{\hbar}\int_0^t E_n\mathrm{d}t'} = c_n(0) = \text{constante}$$

### Q27
#### Solution
En écrivant $c_n = d_n e^{-\frac{i}{\hbar}\int_0^t E_n}$ dans (6) et en simplifiant, avec $\omega_{pn} = \frac{E_p-E_n}{\hbar}$ :

$$\boxed{\dot{d}_p = i\sum_n \alpha_{pn}(t)\,d_n(t)\,\exp\left(i\int_0^t \omega_{pn}(t')\,\mathrm{d}t'\right)}$$

### Q28
#### Solution
Pour $p \neq \ell$, au premier ordre non nul ($d_n \approx \delta_{n\ell}$, $d_\ell \approx d_\ell(0) = 1$) :

$$\boxed{\dot{d}_p = i\,\alpha_{p\ell}(t)\,\exp\left(i\int_0^t \omega_{p\ell}(t')\,\mathrm{d}t'\right)}$$

### Q29
#### Solution
Si $\alpha_{p\ell}$ et $\omega_{p\ell}$ sont constants :

$$\boxed{d_p(t) = \frac{\alpha_{p\ell}}{\omega_{p\ell}}\left(e^{i\omega_{p\ell}t} - 1\right)}$$

et $|d_p| \leq \frac{2|\alpha_{p\ell}|}{|\omega_{p\ell}|}$.

### Q30
#### Solution
L'approximation (7) $|c_p| \ll 1$ ($p \neq \ell$) est contrôlée par le paramètre sans dimension :

$$\boxed{\frac{|\alpha_{p\ell}|}{|\omega_{p\ell}|} = \frac{\hbar\,|\dot{\vec{\lambda}}\cdot\langle\phi_p|\vec{\nabla}_{\!\lambda}\phi_\ell\rangle|}{|E_p - E_\ell|} \ll 1}$$

Condition suffisante : la variation de $\vec{\lambda}$ doit être lente devant les fréquences de Bohr, c'est-à-dire $|\dot{\vec{\lambda}}| \ll \frac{|E_p-E_\ell|}{\hbar\,|\langle\phi_p|\vec{\nabla}_{\!\lambda}\phi_\ell\rangle|}$ pour tout $p \neq \ell$.

*Partie 3.2 — phase de Berry (Q31–Q35).*

### Q31
#### Solution
Dans l'approximation adiabatique, $c_n \approx 0$ pour $n \neq \ell$, et (6) se réduit à :

$$i\hbar\dot{c}_\ell = \left(E_\ell - \hbar\,\dot{\vec{\lambda}}\cdot\vec{A}_\ell\right)c_\ell$$

avec la connexion de Berry $\vec{A}_\ell = i\hbar\langle\phi_\ell|\vec{\nabla}_{\!\lambda}\phi_\ell\rangle$, de composantes $A_{\ell,i} = i\hbar\langle\phi_\ell|\partial\phi_\ell/\partial\lambda_i\rangle$. Réalité : $\partial_i\langle\phi_\ell|\phi_\ell\rangle = 0$ donne $\langle\phi_\ell|\partial_i\phi_\ell\rangle^* = -\langle\phi_\ell|\partial_i\phi_\ell\rangle$ (imaginaire pur), donc **$A_{\ell,i}$ est réel**.

### Q32
#### Solution
Avec $c_\ell = e^{i\Phi_\ell(t)}$ : $-\hbar\dot{\Phi}_\ell = E_\ell - \dot{\vec{\lambda}}\cdot\vec{A}_\ell$, donc :

$$\boxed{\Phi_\ell(t) = \underbrace{-\frac{1}{\hbar}\int_0^t E_\ell(\vec{\lambda}(t'))\,\mathrm{d}t'}_{\Phi_{dyn}(t)} + \underbrace{\frac{1}{\hbar}\int_0^t \vec{A}_\ell(\vec{\lambda}(t'))\cdot\dot{\vec{\lambda}}(t')\,\mathrm{d}t'}_{\Phi_{geom}(t)}}$$

et $\Phi_{geom}(t) = \frac{1}{\hbar}\int_\gamma \vec{A}_\ell\cdot\mathrm{d}\vec{\lambda}$ (phase géométrique, ou phase de Berry).

### Q33
#### Solution
Pour un état propre unique, $|\psi|^2 = |c_\ell|^2|\phi_\ell|^2 = |\phi_\ell|^2$ : **la phase géométrique n'a aucun effet sur la densité de probabilité de présence**. Pour la superposition (13) :

$$|\psi|^2 = \frac{1}{2}\left(|\phi_\ell|^2 + |\phi_{\ell'}|^2\right) + \mathrm{Re}\left[\phi_\ell^*\phi_{\ell'}\,e^{i(\Phi_{\ell'}-\Phi_\ell)}\right]$$

le terme d'interférence dépend de la différence des phases, donc de la différence des phases géométriques : **la phase de Berry déplace les interférences**, elle est observable sur la densité de probabilité.

### Q34
#### Solution
$\vec{\lambda} \in \mathbb{R}^3$, boucle fermée $\gamma$ ($\vec{\lambda}(T) = \vec{\lambda}(0)$) : par le théorème de Stokes :

$$\boxed{\Phi_{geom} = \frac{1}{\hbar}\oint_\gamma \vec{A}_\ell\cdot\mathrm{d}\vec{\lambda} = \frac{1}{\hbar}\int_S \vec{B}_\ell\cdot\mathrm{d}\vec{S} \quad\text{avec}\quad \vec{B}_\ell = \vec{\mathrm{rot}}\,\vec{A}_\ell}$$

### Q35
#### Solution
| Pendule de Foucault (partie I) | Phase de Berry (partie III) |
|---|---|
| paramètre : position sur la sphère terrestre | paramètres $\vec{\lambda} \in \mathbb{R}^m$ |
| chemin fermé $\gamma$ = parallèle parcouru en 24 h | boucle fermée $\gamma$ dans l'espace des paramètres |
| « connexion » : terme de Coriolis $-2\vec{\Omega}\wedge\vec{v}$ | connexion de Berry $\vec{A}_\ell = i\hbar\langle\phi_\ell|\vec{\nabla}_{\!\lambda}\phi_\ell\rangle$ |
| holonomie = angle solide balayé → rotation du plan d'oscillation | holonomie = flux de $\vec{B}_\ell$ à travers $\gamma$ → phase géométrique |
| aucun effet local sur le mouvement dans le plan | aucun effet local sur $|\psi|^2$ pour un état propre |

## Partie IV — Monopole magnétique

### Q36
#### Solution
Schéma : lignes de champ radiales issues de $O$ dans toutes les directions, de norme $\frac{\mu_0 q_m}{4\pi r^2}$ (décroissance en $1/r^2$). Le flux à travers la sphère $S_r$ vaut :

$$\oint_{S_r} \vec{B}_{mono}\cdot\mathrm{d}\vec{S} = \frac{\mu_0 q_m}{4\pi r^2}\times 4\pi r^2 = \mu_0 q_m \neq 0$$

Or l'équation de Maxwell $\vec{\mathrm{div}}\,\vec{B} = 0$, via le théorème d'Ostrogradsky, impose un flux nul à travers toute surface fermée. **Ce champ n'est donc pas compatible avec les équations de Maxwell globales** : il faudrait $\mathrm{div}\,\vec{B} = \mu_0 q_m\delta^{(3)}(\vec{r})$.

### Q37
#### Solution
Si $\vec{B}_{mono} = \vec{\mathrm{rot}}\,\vec{A}$ existaient en tout point, on aurait :

$$\oint_{S_r}\vec{B}_{mono}\cdot\mathrm{d}\vec{S} = \oint_{S_r}\vec{\mathrm{rot}}\,\vec{A}\cdot\mathrm{d}\vec{S} = \int_{V_r}\vec{\mathrm{div}}(\vec{\mathrm{rot}}\,\vec{A})\,\mathrm{d}V = 0$$

(car $\mathrm{div}\,\mathrm{rot} = 0$), ce qui contredit $\mu_0 q_m \neq 0$. **Aucun potentiel vecteur global n'existe.**

### Q38
#### Solution
Pour un champ de la forme $A_\phi(\theta)\vec{e_\phi}$, $(\vec{\mathrm{rot}}\,\vec{A})_r = \frac{1}{r\sin\theta}\partial_\theta(\sin\theta A_\phi)$. Pour $\vec{A}_N$ : $\sin\theta A_\phi = \frac{\mu_0 q_m}{4\pi}\frac{1-\cos\theta}{r}$, donc $\partial_\theta(\sin\theta A_\phi) = \frac{\mu_0 q_m}{4\pi}\frac{\sin\theta}{r}$, d'où :

$$(\vec{\mathrm{rot}}\,\vec{A}_N)_r = \frac{\mu_0 q_m}{4\pi r^2}$$

et de même pour $\vec{A}_S$ (avec $-1-\cos\theta$, dont la dérivée est aussi $\sin\theta$) : **les deux champs vérifient (15)**. $\vec{A}_N$ est défini sur $S_r$ privé du pôle nord ($\theta = 0$, singularité sur le demi-axe $+Oz$ — corde de Dirac) ; $\vec{A}_S$ est défini sur $S_r$ privé du pôle sud ($\theta = \pi$).

### Q39
#### Solution
On découpe $S_r$ en calotte nord $S_N$ et calotte sud $S_S$, de frontière commune l'équateur. Alors :

$$\oint_{S_r}\vec{B}_{mono}\cdot\mathrm{d}\vec{S} = \int_{S_N}\vec{\mathrm{rot}}\,\vec{A}_N\cdot\mathrm{d}\vec{S} + \int_{S_S}\vec{\mathrm{rot}}\,\vec{A}_S\cdot\mathrm{d}\vec{S}$$

et par Stokes, avec des orientations compatibles le long de l'équateur :

$$\boxed{\oint_{S_r}\vec{B}_{mono}\cdot\mathrm{d}\vec{S} = \oint_{\text{équateur}}\vec{A}_N\cdot\mathrm{d}\vec{\ell} - \oint_{\text{équateur}}\vec{A}_S\cdot\mathrm{d}\vec{\ell}}$$

### Q40
#### Solution
$$\vec{A}_N - \vec{A}_S = \frac{\mu_0 q_m}{4\pi}\frac{(1-\cos\theta)-(-1-\cos\theta)}{r\sin\theta}\vec{e_\phi} = \frac{\mu_0 q_m}{2\pi r\sin\theta}\vec{e_\phi}$$

Sur l'équateur ($\theta = \pi/2$, $r = R$) : $\vec{A}_N - \vec{A}_S = \frac{\mu_0 q_m}{2\pi R}\vec{e_\phi}$, donc :

$$\oint_{\text{équateur}}(\vec{A}_N-\vec{A}_S)\cdot\mathrm{d}\vec{\ell} = \frac{\mu_0 q_m}{2\pi R}\times 2\pi R = \mu_0 q_m$$

On retrouve exactement le flux calculé en Q36 : **la description à deux potentiels Nord/Sud est cohérente avec l'existence de la charge magnétique** (tout le flux « fuit » par la couture équatoriale, où les deux jauges diffèrent).

## Partie V — Ondes dans l'atmosphère terrestre

*Partie 5.1 — équations de Navier-Stokes en couche mince (Q41–Q45).* Fluide parfait de masse volumique $\rho$ constante, hauteur $h(x,y)$, vitesse $\vec{v} = (v_x(x,y), v_y(x,y), 0)$ dans la base locale.

### Q41
#### Solution
Avec $\vec{\Omega} = \Omega(\cos\lambda\,\vec{e_y} + \sin\lambda\,\vec{e_z})$ et $\vec{v} = v_x\vec{e_x} + v_y\vec{e_y}$ :

$$\vec{f}_{ic} = -2\rho\vec{\Omega}\wedge\vec{v} = \rho\left(2\Omega\sin\lambda\,v_y\,\vec{e_x} - 2\Omega\sin\lambda\,v_x\,\vec{e_y} + 2\Omega\cos\lambda\,v_x\,\vec{e_z}\right)$$

La composante selon $\vec{e_z}$ est négligée dans la suite.

### Q42
#### Solution
Projection de (17) sur $\vec{e_z}$ ($v_z = 0$, composante verticale de $\vec{f}_{ic}$ négligée) :

$$0 = -\frac{\partial p}{\partial z} - \rho g \quad\Rightarrow\quad p(x,y,z) = -\rho g z + p_2(x,y)$$

avec $p_1(z) = -\rho g z$ (à une constante près).

### Q43
#### Solution
La pression nulle à la surface libre $z = h(x,y)$ donne $p_2(x,y) = \rho g h(x,y)$, donc $p = \rho g(h - z)$. La projection horizontale de (17), divisée par $\rho$, avec $\vec{f}_{ic,\,h} = -\rho f\vec{e_z}\wedge\vec{v}$ et $f = 2\Omega\sin\lambda$, donne bien (18) :

$$\boxed{\frac{\partial\vec{v}}{\partial t} + (\vec{v}\cdot\vec{\mathrm{grad}})\vec{v} + \vec{f}\wedge\vec{v} = -g\,\vec{\mathrm{grad}}\,h \quad\text{avec}\quad f = 2\Omega\sin\lambda}$$

### Q44
#### Solution
Vecteur densité de courant de masse : $\vec{j} = \rho\vec{v} = \rho v\,\vec{e_x}$. Bilan local de masse sur la tranche $[x, x+\mathrm{d}x]$ de hauteur $h(x)$ ($\rho$ constante) :

$$\rho\frac{\partial h}{\partial t}\mathrm{d}x = \rho h(x)v(x) - \rho h(x+\mathrm{d}x)v(x+\mathrm{d}x)$$

$$\boxed{\frac{\partial h}{\partial t} + \frac{\partial (hv)}{\partial x} = 0}$$

### Q45
#### Solution
Généralisation 2D :

$$\boxed{\vec{J} = h\vec{v} \quad\text{et}\quad \frac{\partial h}{\partial t} + \vec{\mathrm{div}}\,\vec{J} = 0}$$

*Partie 5.2 — ondes de Rossby (Q46–Q52).* $h = H + \eta$, $|\eta| \ll H$, vitesses petites.

### Q46
#### Solution
Linéarisation de (18) et (19) (on néglige $(v\cdot\mathrm{grad})v$ et on remplace $h$ par $H$ dans $\mathrm{div}(h\vec{v})$) :

$$\boxed{\frac{\partial\vec{v}}{\partial t} + f\vec{e_z}\wedge\vec{v} = -g\,\vec{\mathrm{grad}}\,\eta}$$

$$\boxed{\frac{\partial\eta}{\partial t} + H\,\vec{\mathrm{div}}\,\vec{v} = 0}$$

### Q47
#### Solution
Sans Coriolis ($f = 0$) : $\frac{\partial}{\partial t}(\mathrm{div}\,\vec{v}) = -g\Delta\eta$ et $\mathrm{div}\,\vec{v} = -\frac{1}{H}\frac{\partial\eta}{\partial t}$, d'où :

$$\boxed{\frac{\partial^2\eta}{\partial t^2} = c^2\Delta\eta \quad\text{avec}\quad c = \sqrt{gH}}$$

C'est l'**équation de d'Alembert** (ondes de gravité en eau peu profonde, célérité $c = \sqrt{gH}$).

### Q48
#### Solution
En onde plane $\eta \propto e^{i(\vec{k}\cdot\vec{r}-\omega t)}$ : $\omega^2 = c^2 k^2$, soit :

$$\boxed{\omega(k) = \pm c\,k}$$

Relation affine : le milieu est **non dispersif** ($v_\phi = v_g = c$) — une perturbation se propage à la vitesse $c$ sans se déformer.

### Q49
#### Solution
Avec $\tilde{\eta} = \eta/H$, $\tilde{v}_i = v_i/c$, $f_0 = f/c$, les équations de Q46 deviennent :

$$\boxed{\frac{\partial\vec{\tilde{v}}}{\partial t} + f_0\vec{e_z}\wedge\vec{\tilde{v}} = -c\,\vec{\mathrm{grad}}\,\tilde{\eta}}$$

$$\boxed{\frac{\partial\tilde{\eta}}{\partial t} + c\,\vec{\mathrm{div}}\,\vec{\tilde{v}} = 0}$$

### Q50
#### Solution
Avec l'ansatz $\tilde{v}_x = \tilde{v}_{x,0}e^{i(k_x x + k_y y - \omega t)}$ (idem pour $\tilde{v}_y$, $\tilde{\eta}$), le système Q49 s'écrit $M(\tilde{\eta}_0, \tilde{v}_{x,0}, \tilde{v}_{y,0})^T = \omega(\tilde{\eta}_0, \tilde{v}_{x,0}, \tilde{v}_{y,0})^T$ avec :

$$\boxed{M(k_x,k_y,f_0) = c\begin{pmatrix}0 & k_x & k_y\\ k_x & 0 & i f_0\\ k_y & -i f_0 & 0\end{pmatrix}}$$

### Q51
#### Solution
$\det(M - \omega I) = 0$ se ramène, avec $\lambda = \omega/c$, à $\lambda\left(\lambda^2 - k^2 - f_0^2\right) = 0$ où $k^2 = k_x^2 + k_y^2$. Les trois relations de dispersion, ordonnées, sont :

$$\boxed{\omega_1 = -cK, \qquad \omega_2 = 0, \qquad \omega_3 = +cK \quad\text{avec}\quad K = \sqrt{k^2 + f_0^2}}$$

### Q52
#### Solution
Schéma (axes $k$ horizontal, $\omega$ vertical) : les deux branches $\omega = \pm c\sqrt{k^2+f_0^2}$ forment des « hyperboles » de minimum $|\omega| = cf_0$ à $k = 0$, asymptotes $\omega = \pm ck$ à grande $k$ ; la troisième branche est la droite $\omega = 0$. Lien avec Q48 : pour $f_0 = 0$, on retrouve $\omega = \pm ck$ ; la force de Coriolis crée la **branche nulle** (mode géostrophique) et un **gap** $cf_0$ (fréquence d'inertie) au voisinage de $k = 0$ sur les deux autres branches.

*Partie 5.3 — ondes de Yanaï et Kelvin (Q53–Q59).* On introduit les coordonnées sphériques $(K, \theta, \phi)$ de l'espace des paramètres $(k_x, k_y, f_0)$, et le vecteur propre $\tilde{\Psi}_3$ associé à $\omega_3$ (équation (21)).

### Q53
#### Solution
Schéma : sphère $S_K$ de rayon $K$ centrée en $O$ dans l'espace $(k_x, k_y, f_0)$ ; pôle nord sur l'axe $+f_0$, pôle sud sur $-f_0$ ; $\theta$ = colatitude (angle entre $OP$ et $+f_0$), $\phi$ = longitude dans le plan $(k_x, k_y)$ mesurée depuis l'axe $k_x$. Un point $P$ s'écrit :

$$k_x = K\sin\theta\cos\phi, \qquad k_y = K\sin\theta\sin\phi, \qquad f_0 = K\cos\theta$$

### Q54
#### Solution
Aux pôles, $\sin\theta = 0$ donc $\phi$ n'est pas défini, et $\tilde{\Psi}_3$ (qui contient $\cos\phi$, $\sin\phi$) n'y admet pas de valeur unique — ce sont les seuls points de $S_K$ où $\sin\theta = 0$. Au pôle nord ($\theta = 0$) : $\tilde{\Psi}_3 = \frac{e^{i\phi}}{\sqrt{2}}(0, 1, -i)^T$, donc :

$$\boxed{\Psi_N = e^{-i\phi}\tilde{\Psi}_3 \xrightarrow[\theta=0]{} \frac{1}{\sqrt{2}}\begin{pmatrix}0\\1\\-i\end{pmatrix}}$$

valeur unique, indépendante de $\phi$.

### Q55
#### Solution
Au pôle sud ($\theta = \pi$) : $\tilde{\Psi}_3 = \frac{e^{-i\phi}}{\sqrt{2}}(0, 1, i)^T$. Le choix convenable est :

$$\boxed{\Psi_S = e^{+i\phi}\tilde{\Psi}_3 \xrightarrow[\theta=\pi]{} \frac{1}{\sqrt{2}}\begin{pmatrix}0\\1\\+i\end{pmatrix}}$$

### Q56
#### Solution
On calcule $\langle\tilde{\Psi}_3|\partial_\phi\tilde{\Psi}_3\rangle = i\cos\theta$. Alors $\langle\Psi_N|\partial_\phi\Psi_N\rangle = -i + i\cos\theta = -i(1-\cos\theta)$ et $\langle\Psi_S|\partial_\phi\Psi_S\rangle = +i + i\cos\theta = i(1+\cos\theta)$. D'où, d'après (23) :

$$\boxed{\vec{A}_N = -\frac{1-\cos\theta}{K\sin\theta}\vec{e_\phi} \qquad \vec{A}_S = \frac{1+\cos\theta}{K\sin\theta}\vec{e_\phi}}$$

$$\boxed{\vec{A}_N - \vec{A}_S = -\frac{2}{K\sin\theta}\vec{e_\phi}}$$

### Q57
#### Solution
Comme en partie IV, $(\vec{\mathrm{rot}}\,\vec{A})_r = \frac{1}{K\sin\theta}\partial_\theta(\sin\theta A_\phi)$. Pour $\vec{A}_N$ et $\vec{A}_S$, $\sin\theta A_\phi = \mp\frac{1\mp\cos\theta}{K}$ a pour dérivée $-\frac{\sin\theta}{K}$ dans les deux cas, donc :

$$\boxed{\vec{\mathrm{rot}}\,\vec{A}_N = \vec{\mathrm{rot}}\,\vec{A}_S = \vec{B} = -\frac{1}{K^2}\vec{e_r}}$$

### Q58
#### Solution
Par la méthode de la partie 4, le flux de $\vec{B}$ à travers $S_K$ s'obtient comme la différence des intégrales de $\vec{A}_N$ et $\vec{A}_S$ le long de l'équateur ($\theta = \pi/2$) :

$$\int_{S_K}\vec{B}\cdot\mathrm{d}\vec{S} = \oint_{\text{équateur}}(\vec{A}_N-\vec{A}_S)\cdot\mathrm{d}\vec{\ell} = -\frac{2}{K}\times 2\pi K = -4\pi$$

Donc :

$$\boxed{C = -\frac{1}{2\pi}\int_{S_K}\vec{B}\cdot\mathrm{d}\vec{S} = 2}$$

**On en déduit que deux types d'ondes distincts peuvent se propager près de l'équateur terrestre** (l'onde de Kelvin et l'onde de Yanaï), ce qui justifie l'observation expérimentale.

### Q59
#### Solution
| Monopole magnétique (partie IV) | Nombre de Chern (partie V) |
|---|---|
| sphère $S_r$ de l'espace réel $(r,\theta,\phi)$ | sphère $S_K$ de l'espace des paramètres $(k_x,k_y,f_0)$ |
| $\vec{B}_{mono} = \frac{\mu_0 q_m}{4\pi r^2}\vec{e_r}$ | $\vec{B} = -\frac{1}{K^2}\vec{e_r}$ (courbure de Berry) |
| $\vec{A}_N, \vec{A}_S$ : potentiels de Dirac, corde de Dirac | $\vec{A}_N, \vec{A}_S$ : connexions de Berry locales |
| flux $\oint\vec{B}\cdot\mathrm{d}\vec{S} = \mu_0 q_m = \oint(\vec{A}_N-\vec{A}_S)\cdot\mathrm{d}\vec{\ell}$ (équateur) | $\int\vec{B}\cdot\mathrm{d}\vec{S} = -4\pi = \oint(\vec{A}_N-\vec{A}_S)\cdot\mathrm{d}\vec{\ell}$ (équateur) |
| quantification de Dirac de la charge $q_m$ | $C = -\frac{1}{2\pi}\int\vec{B}\cdot\mathrm{d}\vec{S} = 2$ entier = nombre d'ondes équatoriales |

## Bilan

- **Partie I (pendule de Foucault)** : $\omega_0 = \sqrt{g/\ell} = 0{,}383\ \mathrm{rad/s}$, $T_0 \approx 16{,}4$ s, $\Omega/\omega_0 \approx 1{,}9\cdot10^{-4}$ ; avec $u = x+iy$, $\ddot{u} + 2i\tilde{\Omega}\dot{u} + \omega_0^2 u = 0$, $\tilde{\Omega} = \Omega\sin\lambda \approx 5{,}5\cdot10^{-5}\ \mathrm{rad/s}$ ; $u \approx x_0\cos(\omega_0 t)e^{-i\tilde{\Omega}t}$ : le plan d'oscillation tourne de $\psi = -2\pi\sin\lambda \approx -272°$ en 24 h à Paris, nul à l'équateur ; holonomie = angle solide balayé : $\chi = 2\pi(1-\sin\lambda) \approx 88{,}3° \equiv \psi \pmod{2\pi}$.
- **Partie II (fibre optique)** : $ON = \sqrt{n_1^2-n_2^2}$ ; modes discrets $\sin\theta_{in,p} = p\lambda/(2r)$, $N \approx 2r\,ON/\lambda$, monomode si $r < r_c = \lambda/(2ON)$ ; $\Delta t \approx \ell\,ON^2/(2c)$, $D_{max} \approx 2c/(\ell\,ON^2)$ ; hélice : $\ell = \sqrt{p^2+4\pi^2R^2}$, $\tan\theta = 2\pi R/p$ ; $S_\gamma = 2\pi k^2(1-\cos\theta)$ ; rotation de polarisation $\beta = -S_\gamma/k^2 = -2\pi(1-\cos\theta)$ (nulle mod $2\pi$ pour $\theta = \pi/2$).
- **Partie III (phase de Berry)** : $i\hbar\dot{c}_p = E_p c_p - \hbar\sum_n\alpha_{pn}c_n$ ; $\dot{d}_p = i\sum_n\alpha_{pn}d_n e^{i\int\omega_{pn}}$ ; critère adiabatique $\hbar|\dot{\vec{\lambda}}\cdot\langle\phi_p|\vec{\nabla}\phi_\ell\rangle| \ll |E_p-E_\ell|$ ; $c_\ell = e^{i(\Phi_{dyn}+\Phi_{geom})}$, $\Phi_{geom} = \frac{1}{\hbar}\int_\gamma\vec{A}_\ell\cdot\mathrm{d}\vec{\lambda}$, $\vec{A}_\ell = i\hbar\langle\phi_\ell|\vec{\nabla}\phi_\ell\rangle$ réelle ; boucle fermée : $\Phi_{geom} = \frac{1}{\hbar}\int\vec{B}_\ell\cdot\mathrm{d}\vec{S}$, $\vec{B}_\ell = \mathrm{rot}\,\vec{A}_\ell$ ; aucun effet sur $|\psi|^2$ pour un état propre, effet sur les interférences d'une superposition.
- **Partie IV (monopole)** : $\oint\vec{B}\cdot\mathrm{d}\vec{S} = \mu_0 q_m \neq 0$ contredit $\mathrm{div}\,\vec{B} = 0$ et l'existence d'un $\vec{A}$ global ; $\vec{A}_N$, $\vec{A}_S$ valides hors des pôles, $\vec{A}_N-\vec{A}_S = \frac{\mu_0 q_m}{2\pi r\sin\theta}\vec{e_\phi}$, et le flux se lit sur l'équateur : $\mu_0 q_m$.
- **Partie V (ondes atmosphériques)** : $f = 2\Omega\sin\lambda$ ; $p = \rho g(h-z)$ ; $\partial_t\vec{v} + \vec{f}\wedge\vec{v} = -g\,\mathrm{grad}\,\eta$, $\partial_t\eta + H\mathrm{div}\,\vec{v} = 0$ ; sans Coriolis : ondes de célérité $c = \sqrt{gH}$, $\omega = \pm ck$ (non dispersif) ; avec Coriolis : $\omega \in \{0, \pm cK\}$, $K = \sqrt{k^2+f_0^2}$ ; sphère des paramètres $S_K$, $\vec{A}_N-\vec{A}_S = -\frac{2}{K\sin\theta}\vec{e_\phi}$, $\vec{B} = -\vec{e_r}/K^2$, $C = 2$ → deux ondes équatoriales (Kelvin, Yanaï).
- **Limites** : questions appuyées sur les figures 1–6 (images non OCRisées) traitées par la méthode, réponses déductibles du texte ; hypothèses de lecture signalées dans la revue (Q15 : $\Delta y = 2r$ ; Q20 : pente de la figure 5).
