# ENS PC — Physique C 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b501806abb947db7d2ff237309b7af53f2986477#diff-f4a367af436eddf03c5d7b4f9ab31378d85883794b82bf35bcb98df16450c4c8) |

## Présentation du sujet

Épreuve de Physique C du concours ENS, filière PC, session 2022 (jeudi 28 avril 2022, 08h00–14h00, calculatrice interdite). Le sujet, intitulé « Effets géométriques et topologiques en physique », comporte 11 pages et **59 questions** réparties en cinq parties essentiellement indépendantes :

- **Partie I — Pendule de Foucault (Q1–Q13)** : dynamique en référentiel terrestre tournant, force de Coriolis, rotation du plan d'oscillation, non-holonomie et angle solide balayé ;
- **Partie II — Rotation du plan de polarisation dans une fibre optique (Q14–Q22)** : guidage (ouverture numérique, modes, fibre monomode), enroulement hélicoïdal, rotation du plan de polarisation ;
- **Partie III — Évolution temporelle en mécanique quantique (Q23–Q35)** : approximation adiabatique, connexion et phase de Berry, boucle fermée de paramètres ;
- **Partie IV — Monopole magnétique (Q36–Q40)** : flux non nul à travers une sphère, potentiels vecteurs nord et sud, circulation sur l'équateur ;
- **Partie V — Ondes dans l'atmosphère terrestre (Q41–Q59)** : équations en couche mince avec Coriolis, ondes de Rossby et ondes d'inertie-gravité, nombre de Chern et ondes équatoriales (Yanaï, Kelvin).

Notions mobilisées : mécanique du point en référentiel non galiléen, optique géométrique et guidée, mécanique quantique adiabatique, électromagnétisme (flux, Stokes), fluide parfait en couche mince (équations d'Euler linéarisées, ondes de gravité). Le fil conducteur est la notion d'holonomie : après un cycle fermé des paramètres, le plan d'oscillation, la polarisation ou la phase de l'état quantique peuvent avoir changé.

Données utiles : $g = 9{,}81\ \mathrm{m\cdot s^{-2}}$, $\Omega = 2\pi/86400 \approx 7{,}27\cdot10^{-5}\ \mathrm{rad\cdot s^{-1}}$, $\ell = 67\ \mathrm{m}$, $m = 36\ \mathrm{kg}$, latitude de Paris $\lambda = 49^\circ$, $R_T = 6{,}4\cdot10^{6}\ \mathrm{m}$.

## Partie I — Pendule de Foucault

*Partie 1.1 — sans Coriolis (Q1–Q4).* On note $(\vec{e_x},\vec{e_y},\vec{e_z})$ la base locale (terrestre) avec $\vec{e_z}$ verticale ascendante, $\vec{e_y}$ horizontale vers le nord, et $(\vec{e_r},\vec{e_\alpha})$ la base mobile du plan d'oscillation.

On a $\vec{e_r} = \sin\alpha\,\vec{n} - \cos\alpha\,\vec{e_z}$ et $\vec{e_\alpha} = \cos\alpha\,\vec{n} + \sin\alpha\,\vec{e_z}$, où $\vec{n}$ est le vecteur horizontal du plan d'oscillation.

### Q1
#### Solution
En notant $\vec r_G$ la position géocentrique de la masse, la force d'inertie d'entraînement vaut $\vec{F}_{ie} = -m\vec{\Omega}\wedge(\vec{\Omega}\wedge\vec r_G)$, de norme au plus $m\Omega^2 R_T$. Or :

$$\frac{\Omega^2 R_T}{g} = \frac{(7{,}27\cdot10^{-5})^2 \times 6{,}4\cdot10^{6}}{9{,}81} \approx 3{,}4\cdot10^{-3} \ll 1$$

La force d'entraînement est donc négligeable devant le poids. Dirigée perpendiculairement à l'axe des pôles et vers l'extérieur, elle a pour composante horizontale, en valeur absolue, $m\Omega^2R_T|\cos\lambda\sin\lambda|$. Au premier ordre, le fil à plomb s'écarte de la verticale radiale d'un angle au plus égal à $\Omega^2R_T/(2g)\approx 1{,}7\cdot10^{-3}\ \mathrm{rad}$. La direction radiale varie elle-même d'au plus $\ell/R_T\simeq 10^{-5}$ rad à l'échelle du pendule. On peut donc prendre le poids parallèle à $Oz$.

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
En prenant l'origine des cotes au point d'attache, $z=-\ell\cos\alpha=-\ell+\ell\alpha^2/2+O(\ell\alpha^4)$. La vitesse verticale $\dot z=\ell\sin\alpha\,\dot\alpha$ est également du second ordre en amplitude puisque $\alpha$ et $\dot\alpha$ sont du premier ordre. **Le mouvement est horizontal au premier ordre.**

*Partie 1.2 — effet de la force de Coriolis (Q5–Q13).*

### Q5
#### Solution
$$
\begin{aligned}
\omega_0 &= \sqrt{\frac{9{,}81}{67}} \approx 0{,}383\ \mathrm{rad\cdot s^{-1}},\\
\Omega &= \frac{2\pi}{86400} \approx 7{,}27\cdot10^{-5}\ \mathrm{rad\cdot s^{-1}}
\end{aligned}
$$

$$\boxed{\frac{\Omega}{\omega_0} \approx 1{,}9\cdot10^{-4} \ll 1}$$

### Q6
#### Solution
Le vecteur $\vec{e_3}$ de l'axe terrestre se décompose dans la base locale :

$$\boxed{\vec{e_3} = \cos\lambda\,\vec{e_y} + \sin\lambda\,\vec{e_z}}$$

La force de Coriolis $\vec{F}_C = -2m\vec{\Omega}\wedge\vec{v}$ avec $\vec{v} = \dot{x}\vec{e_x} + \dot{y}\vec{e_y}$ a pour composantes horizontales $2m\Omega\sin\lambda\,\dot{y}\,\vec{e_x} - 2m\Omega\sin\lambda\,\dot{x}\,\vec{e_y}$ (sa composante verticale $2m\Omega\cos\lambda\,\dot{x}\,\vec{e_z}$ est absorbée par la tension, le mouvement selon $Oz$ étant négligé). Avec $\vec{F} = -m\omega_0^2 x\,\vec{e_x} - m\omega_0^2 y\,\vec{e_y}$, on obtient bien (1) avec :

$$\boxed{\tilde{\Omega} = \Omega\sin\lambda \approx 7{,}27\cdot10^{-5} \times \sin 49^\circ \approx 5{,}5\cdot10^{-5}\ \mathrm{rad\cdot s^{-1}}}$$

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
D'après Q5, $\tilde{\Omega}/\omega_0 = (\Omega/\omega_0)\sin 49^\circ \approx 1{,}4\cdot10^{-4} \ll 1$, donc $\omega \approx \omega_0$ et $\tilde{\Omega}/\omega \ll 1$ :

$$\boxed{u(t) \approx x_0\cos(\omega_0 t)\, e^{-i\tilde{\Omega}t}}$$

**Interprétation** : la masse oscille suivant un segment de droite, d'amplitude $|x_0|$ et d'élongation $x_0\cos(\omega_0 t)$, dont la direction fait l'angle $-\tilde{\Omega}t$ avec $Ox$ : le plan d'oscillation tourne à la vitesse angulaire $-\tilde{\Omega} = -\Omega\sin\lambda$ dans le référentiel terrestre (sens horaire vu du dessus dans l'hémisphère nord).

### Q10
#### Solution
En 24 h ($T = 86400\ \mathrm{s} = 2\pi/\Omega$) :

$$\psi = -\tilde{\Omega}T = -2\pi\sin\lambda \approx -2\pi\sin 49^\circ \approx \boxed{-272^\circ}$$

Un plan vertical **non orienté** revient sur lui-même dès que $\psi$ est un multiple de $\pi$, soit $2\sin\lambda\in\mathbb Z$. Cela se produit **à l'équateur, aux latitudes $\pm30^\circ$ et aux deux pôles**. Si l'on suit une direction orientée du plan, il faut un multiple de $2\pi$. Il reste alors l'équateur et les pôles.

### Q11
#### Solution
La vitesse de précession est indépendante de $\ell$ et de $m$. Un long fil donne une grande excursion horizontale à petit angle et augmente la rotation par oscillation. Pour $\ell=67\ \mathrm m$, celle-ci vaut en valeur absolue $\tilde\Omega T_0\approx9\cdot10^{-4}\ \mathrm{rad}\approx0{,}05^\circ$ à Paris. Une masse élevée réduit l'accélération due à une même force de frottement et permet de suivre la précession plus longtemps.

### Q12
#### Solution
**Non, pas complètement.** La mesure de la vitesse de rotation du plan d'oscillation donne $\tilde{\Omega} = \Omega\sin\lambda$, donc la latitude $|\lambda|$ (le sens de rotation — horaire dans l'hémisphère nord — donne l'hémisphère). En revanche, rien ne dépend de la longitude : le pendule de Foucault ne permet pas de se repérer entièrement et de se diriger sur le globe, seulement de déterminer la latitude. Le plan initial dépend du lâcher et n'indique aucun cap. Avec le pendule tenu à la main de la figure 2, les mouvements du support masqueraient la précession, de l'ordre de $0{,}003^\circ$ par seconde à Paris.

*Non-holonomie géométrique (Q13).*

### Q13
#### Solution
$\gamma$ est le parallèle de latitude $\lambda$ (cercle de centre sur l'axe des pôles, de rayon $R_T\cos\lambda$), parcouru dans le sens est en 24 h par le point d'attache $R$.

```text
                    nord
                      ↑
                  .---+---.
                .' calotte '.
             γ ( - - -+- - - ● R
                '----→+----' / .
              /       |    /    \
             |        |  /       |
             |        |/  λ      |
             +--------O----------+ équateur
              \       |         /
               '.___  |  ____.'
                    sud
```

La surface entourée est la calotte nord. Sa fraction de la surface terrestre vaut

$$h(\gamma) = \frac{1}{4\pi R_T^2}\int_0^{2\pi}\!\!\int_0^{\pi/2-\lambda} R_T^2\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\phi$$

$$
\boxed{\begin{aligned}
h(\gamma) &= \frac{1-\sin\lambda}{2} = \frac{\chi}{4\pi},\\
\chi &= 2\pi(1-\sin\lambda) \approx 1{,}54\ \mathrm{rad} \approx 88{,}3^\circ
\end{aligned}}
$$

À Paris, l'angle solide de la calotte vaut environ $1{,}54\ \mathrm{sr}$. Sa valeur numérique donne l'angle de rotation en radians, modulo $2\pi$. En effet, avec le sens de Q10, **$\chi=\psi+2\pi$**, soit $88{,}3^\circ\simeq-271{,}7^\circ+360^\circ$.

## Partie II — Rotation du plan de polarisation dans une fibre optique

*Partie 2.1 — fibre à saut d'indice (Q14–Q16).* Cœur d'indice $n_1$, gaine d'indice $n_2 < n_1$, rayon du cœur $r$, air d'indice 1.

### Q14
#### Solution
Réfraction à l'entrée de la fibre (face perpendiculaire à l'axe) : $\sin\theta_{in} = n_1\sin\theta$, où $\theta$ est l'angle du rayon réfracté avec l'axe. À l'interface cœur/gaine, l'angle d'incidence vaut $i = \frac{\pi}{2} - \theta$ ; la réflexion totale exige $\sin i > n_2/n_1$, soit $\cos\theta > n_2/n_1$, c'est-à-dire :

$$\sin\theta < \sqrt{1-\frac{n_2^2}{n_1^2}} \quad\Rightarrow\quad \sin\theta_{in} < \sqrt{n_1^2 - n_2^2}$$

$$
\boxed{\begin{aligned}
\theta_{in} &< \theta_c,\\
ON &= \sin\theta_c = \sqrt{n_1^2 - n_2^2}
\end{aligned}}
$$

On suppose ici $\sqrt{n_1^2-n_2^2}\leq1$, comme l'exige l'existence de l'angle limite dans l'air. Au-delà, tout rayon d'entrée non rasant satisfait la condition de réflexion totale.

### Q15
#### Solution
On note $\lambda$ la longueur d'onde dans l'air et $\lambda_1=\lambda/n_1$ celle dans le cœur.

Sur la figure 3, J et K sont sur la même face. Le rayon descend de $2r$ puis remonte de $2r$, d'où **$\Delta y=4r$**. Comme $|k_y|=(2\pi/\lambda_1)\sin\theta$, la condition $|k_y|\Delta y=2p\pi$ donne pour les angles d'entrée

$$\boxed{\sin\theta_{in,p}=\frac{p n_1\lambda_1}{4r}=\frac{p\lambda}{4r}}$$

Le guidage impose $0\le p<X$ avec $X=4r\,ON/\lambda$. Les entiers admissibles vont de $0$ à $\lceil X\rceil-1$, soit

$$\boxed{N=\left\lceil\frac{4r\,ON}{n_1\lambda_1}\right\rceil=\left\lceil\frac{4r\,ON}{\lambda}\right\rceil}$$

Si $X\leq1$, seul $p=0$ convient. La fibre est donc monomode pour $r<r_c$ et même à l'égalité, la borne sur $p$ étant stricte, avec

$$\boxed{r_c=\frac{n_1\lambda_1}{4\,ON}=\frac{\lambda}{4\,ON}}$$

### Q16
#### Solution
L'angle $\theta_c$ demandé en Q16 est pris comme limite géométrique. La condition stricte de Q14 l'exclut des modes de Q15.

Paquet axial ($\theta_{in}=0$) : il parcourt la longueur $\ell$ à la vitesse $c/n_1$ :

$$t_0 = \frac{n_1\ell}{c}$$

Paquet à $\theta_{in} = \theta_c$ : angle interne $\theta$ avec $\cos\theta = \sqrt{1-\sin^2\theta_c/n_1^2} = n_2/n_1$ ; le chemin en zigzag vaut $\ell/\cos\theta$, parcouru à $c/n_1$ :

$$t_c = \frac{n_1\ell}{c\cos\theta} = \frac{n_1^2\ell}{c\,n_2}$$

Décalage temporel :

$$
\begin{aligned}
\Delta t &= \frac{n_1\ell}{c\,n_2}(n_1-n_2)\\
&= \frac{n_1\ell}{c}\left[\left(1-\frac{ON^2}{n_1^2}\right)^{-1/2}-1\right].
\end{aligned}
$$

Pour $ON\ll n_1$, le développement $(1-x)^{-1/2}\simeq1+x/2$ donne $\Delta t\simeq\ell\,ON^2/(2cn_1)$. Dans ce modèle, pour éviter le recouvrement des bits, il faut les espacer d'au moins $\Delta t$. Le débit maximal vaut donc, avec son approximation à faible ouverture,

$$\boxed{D_{\max}=\frac{1}{\Delta t}\simeq\frac{2cn_1}{\ell\,ON^2}}$$

*Partie 2.2 — propriétés géométriques de la lumière guidée (Q17–Q22).* Fibre monomode enroulée sur un cylindre de rayon $R$, un tour d'hélice de pas $p$.

### Q17
#### Solution
Un tour d'hélice est l'hypoténuse du « déroulé » (circonférence $2\pi R$, pas $p$) :

$$\boxed{\ell = \sqrt{p^2 + (2\pi R)^2}}$$

et l'angle $\theta$ entre l'axe du cylindre et la fibre vérifie :

$$\boxed{\tan\theta = \frac{2\pi R}{p}}$$

### Q18
#### Solution
Dans le cœur, $|\vec{k}| = k = n_1\frac{2\pi}{\lambda}$ et $k_z$ sont constants.

L'extrémité de $\vec{k}$ décrit un **cercle de la sphère de rayon $k$ à $k_z$ fixé** (un « parallèle » de la sphère des $\vec{k}$), parcouru exactement une fois par tour d'hélice. C'est la courbe $\gamma$.

### Q19
#### Solution
Sur la sphère de rayon $k$, $\gamma$ est le parallèle de colatitude $\theta$, de cote $k_z=k\cos\theta$ et de rayon $k\sin\theta$. Dans cette coupe méridienne, $k_\perp=\sqrt{k_x^2+k_y^2}$ du côté de P. Le segment pointillé représente la projection du parallèle.

```text
                k_z
                 ↑
              .--+--.
           γ ●···+···● P
            /    |  / \
           |     |θ/   |
           |     |/    |
           +-----O-----+ → k⊥
            \    |    /
             '.__|__.'
```

Comme en Q13, on intègre sur la calotte nord, de colatitude $0\leq u\leq\theta$.

$$S_\gamma=\int_0^{2\pi}\!\!\int_0^\theta k^2\sin u\,\mathrm du\,\mathrm d\phi=\boxed{2\pi k^2(1-\cos\theta)}$$

On obtient $g_\gamma = \frac{S_\gamma}{k^2} = 2\pi(1-\cos\theta)$.

### Q20
#### Solution
Pour un tour, on peut faire varier le rapport $p/R$, donc $\theta$. Si la longueur de fibre enroulée reste fixe, $p$ et $R$ sont liés par Q17. On relève la direction de polarisation avec un analyseur tournant. Sur la figure 5, la droite passe par l'origine et par le point de coordonnées voisines de $(4,4)$. Sa pente vaut donc **$+1$** à la précision des mesures.

$$\boxed{\beta\simeq g_\gamma=2\pi(1-\cos\theta)}$$

Pour $\theta$ petit, $\beta\simeq\pi\theta^2$. La figure donne la rotation suivie continûment. Une mesure isolée de l'axe de polarisation ne donne cet angle que modulo $\pi$.

### Q21
#### Solution
Si $\gamma$ est l'équateur de la sphère ($\theta = \frac{\pi}{2}$, fibre bouclée dans un plan perpendiculaire à l'axe du cylindre), alors $g_\gamma = 2\pi$ et $\beta = 2\pi \equiv 0 \pmod{2\pi}$ : **aucune rotation observable du plan de polarisation** (la polarisation est inchangée entre l'entrée et la sortie).

### Q22
#### Solution
| Pendule de Foucault (partie I) | Fibre optique (partie II) |
|---|---|
| $\gamma$ = parallèle de latitude $\lambda$ sur la sphère terrestre (trajectoire du point d'attache) | $\gamma$ = parallèle ($k_z$ = cte) sur la sphère de rayon $k$ (trajectoire de l'extrémité de $\vec{k}$) |
| surface balayée : calotte d'aire $2\pi R_T^2(1-\sin\lambda)$ | aire $S_\gamma = 2\pi k^2(1-\cos\theta)$ |
| holonomie = rotation du plan d'oscillation, $\psi = -2\pi\sin\lambda$ en 24 h | holonomie = rotation du plan de polarisation, $\beta = S_\gamma/k^2$ |
| couplage : composante verticale $\Omega\sin\lambda$ de la rotation terrestre | couplage : angle $\theta$ de l'hélice (géométrie de l'enroulement) |
| rotation nulle à l'équateur ($\lambda = 0$) | rotation nulle (mod $2\pi$) pour $\gamma$ = équateur ($\theta = \pi/2$) |

## Partie III — Évolution temporelle en mécanique quantique

*Partie 3.1 — approximation adiabatique (Q23–Q30).* Particule dans $V(x;\vec{\lambda})$, états stationnaires $\phi_n(x;\vec{\lambda})$, énergies $E_n(\vec{\lambda})$.

On note $\langle u|v\rangle=\int_0^L u^*(x)v(x)\,\mathrm dx$. Pour projeter sur $\phi_p$, on multiplie par $\phi_p^*$ puis on intègre sur $[0,L]$.

### Q23
#### Solution
$\vec{\lambda}$ = cste, donc $\partial\phi_n/\partial t = 0$ et $i\hbar\partial\psi/\partial t = i\hbar\sum_n \dot{c}_n\phi_n$. La projection de l'équation de Schrödinger (5) sur $\phi_p$ (base orthonormée) donne :

$$
\begin{aligned}
i\hbar\dot{c}_p &= E_p c_p,\\
c_p(t) &= c_p(0)e^{-iE_p t/\hbar}
\end{aligned}
$$

$$\boxed{\psi(x,t) = \sum_{n} c_n(0)\, e^{-iE_n t/\hbar}\,\phi_n(x;\vec{\lambda})}$$

### Q24
#### Solution
Si $c_n(0) = \delta_{np}$ : $\psi(x,t) = e^{-iE_p t/\hbar}\phi_p(x;\vec{\lambda})$, donc $|\psi(x,t)|^2 = |\phi_p(x;\vec{\lambda})|^2$ : **la densité de probabilité de présence est indépendante du temps** (état stationnaire).

### Q25
#### Solution
Le membre de gauche de (5) s'écrit $i\hbar\sum_n\left(\dot{c}_n\phi_n + c_n\frac{d\phi_n}{dt}\right)$ avec $\frac{d\phi_n}{dt} = \dot{\vec{\lambda}}\cdot\vec{\nabla}_{\!\lambda}\phi_n$. En projetant sur $\phi_p$ :

$$i\hbar\dot{c}_p = E_p c_p - \hbar\sum_n \alpha_{pn}(t)c_n$$

avec :

$$\boxed{\alpha_{pn}(t) = i\,\dot{\vec{\lambda}}(t)\cdot\langle\phi_p|\vec{\nabla}_{\!\lambda}\phi_n\rangle = i\langle\phi_p|\tfrac{d\phi_n}{dt}\rangle}$$

### Q26
#### Solution
Si $\vec{\lambda}$ = cste, $c_n(t) = c_n(0)e^{-iE_n t/\hbar}$, donc :

$$
\begin{aligned}
d_n(t) &= c_n(t)\,e^{\frac{i}{\hbar}\int_0^t E_n\mathrm{d}t'}\\
&= c_n(0) = \text{constante}
\end{aligned}
$$

### Q27
#### Solution
Posons $\Theta_n(t)=\hbar^{-1}\int_0^t E_n(\vec\lambda(t'))\,\mathrm dt'$. La dérivée du produit $d_p=c_p e^{i\Theta_p}$ donne

$$\dot d_p=e^{i\Theta_p}\left(\dot c_p+\frac{iE_p}{\hbar}c_p\right).$$

Le terme en $E_p$ s'annule grâce à (6). En remplaçant $c_n$ par $d_n e^{-i\Theta_n}$, il reste la différence de phases $\Theta_p-\Theta_n=\int_0^t\omega_{pn}(t')\,\mathrm dt'$ avec $\omega_{pn}=(E_p-E_n)/\hbar$.

$$\boxed{\dot{d}_p = i\sum_n \alpha_{pn}(t)\,d_n(t)\,\exp\left(i\int_0^t \omega_{pn}(t')\,\mathrm{d}t'\right)}$$

### Q28
#### Solution
Pour $p \neq \ell$, au premier ordre non nul ($d_n \approx \delta_{n\ell}$, $d_\ell \approx d_\ell(0) = 1$) :

$$\boxed{\dot{d}_p = i\,\alpha_{p\ell}(t)\,\exp\left(i\int_0^t \omega_{p\ell}(t')\,\mathrm{d}t'\right)}$$

### Q29
#### Solution
Comme $p\ne\ell$, $d_p(0)=0$. Si $\alpha_{p\ell}$ et $\omega_{p\ell}$ sont constants et $\omega_{p\ell}\ne0$, l'intégration de (8) donne

$$\boxed{d_p(t) = \frac{\alpha_{p\ell}}{\omega_{p\ell}}\left(e^{i\omega_{p\ell}t} - 1\right)}$$

et $|d_p| \leq \frac{2|\alpha_{p\ell}|}{|\omega_{p\ell}|}$.

Si $\omega_{p\ell}=0$, (8) donne directement $d_p(t)=i\alpha_{p\ell}t$.

### Q30
#### Solution
Puisque $|c_p|=|d_p|$, la borne de Q29 conduit, pour chaque $p\ne\ell$, au critère local

$$\boxed{\frac{|\alpha_{p\ell}|}{|\omega_{p\ell}|} = \frac{\hbar\,|\dot{\vec{\lambda}}\cdot\langle\phi_p|\vec{\nabla}_{\!\lambda}\phi_\ell\rangle|}{|E_p - E_\ell|} \ll 1}$$

Pour des coefficients variables, posons $a=\alpha_{p\ell}/\omega_{p\ell}$ et $\Theta(t)=\int_0^t\omega_{p\ell}(t')\,\mathrm dt'$. Au premier ordre, (8) s'écrit $\dot d_p=a\,\frac{\mathrm d}{\mathrm dt}e^{i\Theta}$. Une intégration par parties donne, pour $0\le t\le T$,

$$
\begin{aligned}
d_p(t)&=[a e^{i\Theta}]_0^t-\int_0^t\dot a(t')e^{i\Theta(t')}\,\mathrm dt',\\
|c_p(t)|&\le 2\max_{[0,T]}|a|+\int_0^T|\dot a(t')|\,\mathrm dt'.
\end{aligned}
$$

Il suffit à cet ordre que ce majorant soit très petit devant $1$ pour tout $p\ne\ell$. C'est le cas si l'on parcourt assez lentement un trajet fixé $\vec\lambda(t)=\vec\Lambda(t/T)$, avec des états et énergies propres réguliers et des écarts d'énergie minorés en valeur absolue par une constante positive.

En effet, $a(t)=b(t/T)/T$ avec $b$ et sa dérivée bornés indépendamment de $T$, donc les deux termes du majorant décroissent en $1/T$.

*Partie 3.2 — phase de Berry (Q31–Q35).*

### Q31
#### Solution
Dans l'approximation adiabatique, $c_n \approx 0$ pour $n \neq \ell$, et $\hbar\alpha_{\ell\ell}=\dot{\vec\lambda}\cdot\vec A_\ell$. L'équation (6) se réduit à

$$i\hbar\dot{c}_\ell = \left(E_\ell - \dot{\vec{\lambda}}\cdot\vec{A}_\ell\right)c_\ell$$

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

La différence des phases géométriques contribue à la phase relative. Elle **peut déplacer les interférences** là où les deux fonctions d'onde se recouvrent.

### Q34
#### Solution
Soit $S$ une surface orientée de bord $\gamma$ dans l'espace des paramètres de dimension trois. Si $\vec A_\ell$ est régulière sur $S$, le théorème de Stokes donne

$$
\boxed{\begin{aligned}
\Phi_{geom} &= \frac{1}{\hbar}\oint_\gamma \vec{A}_\ell\cdot\mathrm{d}\vec{\lambda} = \frac{1}{\hbar}\int_S \vec{B}_\ell\cdot\mathrm{d}\vec{S},\\
\vec{B}_\ell &= \vec{\mathrm{rot}}\,\vec{A}_\ell
\end{aligned}}
$$

### Q35
#### Solution
| Pendule de Foucault (partie I) | Phase de Berry (partie III) |
|---|---|
| paramètre : position sur la sphère terrestre | paramètres $\vec{\lambda} \in \mathbb{R}^m$ |
| chemin fermé $\gamma$ = parallèle parcouru en 24 h | boucle fermée $\gamma$ dans l'espace des paramètres |
| Pour un déplacement en longitude $\mathrm d\phi=\Omega\,\mathrm dt$, $\mathrm d\psi=-\sin\lambda\,\mathrm d\phi$ | $\mathrm d\Phi_{geom}=\vec A_\ell\cdot\mathrm d\vec\lambda/\hbar$ |
| Après un tour, $\psi\equiv\chi\pmod{2\pi}$, où $\chi$ est l'angle solide de la calotte | Après un cycle, $\Phi_{geom}=\hbar^{-1}\int_S\vec B_\ell\cdot\mathrm d\vec S$ sous les hypothèses de Q34 |
| La rotation du plan se mesure par rapport à la base locale | Une phase relative se mesure par interférence entre deux états |

## Partie IV — Monopole magnétique

### Q36
#### Solution
Les lignes de champ sont radiales. Dans toute coupe par $O$, les flèches sont sortantes pour $q_m>0$ (schéma) et entrantes pour $q_m<0$.

```text
          ↑
      ↖   │   ↗
        \ │ /
    ←──── O ────→
        / │ \
      ↙   │   ↘
          ↓
```

La norme vaut $\mu_0|q_m|/(4\pi r^2)$. Sur la sphère $S_r$ orientée vers l'extérieur, le champ a une composante normale constante.

$$\oint_{S_r} \vec{B}_{mono}\cdot\mathrm{d}\vec{S} = \frac{\mu_0 q_m}{4\pi r^2}\times 4\pi r^2 = \mu_0 q_m \neq 0$$

Pour $r>0$, $\mathrm{div}\,\vec B_{mono}=r^{-2}\partial_r(r^2 B_r)=0$. Le champ est singulier en $O$. Le flux non nul à travers une sphère entourant ce point **contredit la loi globale de Maxwell**, qui impose un flux magnétique nul à travers toute surface fermée.

### Q37
#### Solution
S'il existait un potentiel vecteur $\vec A$ régulier en tout point de l'espace, le théorème d'Ostrogradski appliqué à la boule $V_r$ donnerait

$$
\begin{aligned}
\oint_{S_r}\vec{B}_{mono}\cdot\mathrm{d}\vec{S} &= \oint_{S_r}\vec{\mathrm{rot}}\,\vec{A}\cdot\mathrm{d}\vec{S}\\
&= \int_{V_r}\mathrm{div}(\vec{\mathrm{rot}}\,\vec{A})\,\mathrm{d}V = 0
\end{aligned}
$$

(car $\mathrm{div}\,\mathrm{rot} = 0$), ce qui contredit $\mu_0 q_m \neq 0$. **Aucun potentiel vecteur global n'existe.**

La contradiction subsiste si l'on suppose seulement que le potentiel est régulier sur toute la sphère. Par Stokes sur les deux hémisphères, les circulations de ce potentiel le long de l'équateur s'annuleraient, les orientations étant opposées.

### Q38
#### Solution
Pour un champ de la forme $A_\phi(r,\theta)\vec{e_\phi}$, $(\vec{\mathrm{rot}}\,\vec{A})_r = \frac{1}{r\sin\theta}\partial_\theta(\sin\theta A_\phi)$. Pour $\vec{A}_N$ : $\sin\theta A_\phi = \frac{\mu_0 q_m}{4\pi}\frac{1-\cos\theta}{r}$, donc $\partial_\theta(\sin\theta A_\phi) = \frac{\mu_0 q_m}{4\pi}\frac{\sin\theta}{r}$, d'où :

$$(\vec{\mathrm{rot}}\,\vec{A}_N)_r = \frac{\mu_0 q_m}{4\pi r^2}$$

La dérivée de $-1-\cos\theta$ est aussi $\sin\theta$, donc la composante radiale est la même pour $\vec A_S$. Pour les deux potentiels, la composante polaire du rotationnel est $-r^{-1}\partial_r(r A_\phi)=0$ et sa composante azimutale est nulle car $A_r=A_\theta=0$. **Les deux champs vérifient (15)** sur leurs domaines respectifs.

Pour étudier les pôles, on utilise

$$
\begin{aligned}
\frac{1-\cos\theta}{\sin\theta}&=\tan(\theta/2),\\
\frac{-1-\cos\theta}{\sin\theta}&=-\cot(\theta/2).
\end{aligned}
$$

Ainsi $\vec A_N$ se prolonge par zéro au nord et diverge au sud. Inversement, $\vec A_S$ se prolonge par zéro au sud et diverge au nord. Ces prolongements sont réguliers, car $\sin\theta\,\vec e_\phi=(-y,x,0)/r$ et l'on peut réécrire les deux facteurs sous les formes $\sin\theta/(1+\cos\theta)$ et $-\sin\theta/(1-\cos\theta)$.

**Sur $S_r$, seul le pôle sud est exclu pour $\vec A_N$, seul le pôle nord pour $\vec A_S$.**

### Q39
#### Solution
On découpe $S_r$ en calotte nord $S_N$ et calotte sud $S_S$, de frontière commune l'équateur. Alors :

$$\oint_{S_r}\vec{B}_{mono}\cdot\mathrm{d}\vec{S} = \int_{S_N}\vec{\mathrm{rot}}\,\vec{A}_N\cdot\mathrm{d}\vec{S} + \int_{S_S}\vec{\mathrm{rot}}\,\vec{A}_S\cdot\mathrm{d}\vec{S}$$

Avec la normale sortante, le bord de $S_N$ est parcouru dans le sens des $\phi$ croissants et celui de $S_S$ dans le sens opposé. En orientant les deux intégrales selon $\vec e_\phi$, Stokes donne

$$\boxed{\oint_{S_r}\vec{B}_{mono}\cdot\mathrm{d}\vec{S} = \oint_{\text{équateur}}\vec{A}_N\cdot\mathrm{d}\vec{\ell} - \oint_{\text{équateur}}\vec{A}_S\cdot\mathrm{d}\vec{\ell}}$$

### Q40
#### Solution
$$\vec{A}_N - \vec{A}_S = \frac{\mu_0 q_m}{4\pi}\frac{(1-\cos\theta)-(-1-\cos\theta)}{r\sin\theta}\vec{e_\phi} = \frac{\mu_0 q_m}{2\pi r\sin\theta}\vec{e_\phi}$$

Sur l'équateur ($\theta = \pi/2$) : $\vec{A}_N - \vec{A}_S = \frac{\mu_0 q_m}{2\pi r}\vec{e_\phi}$, donc :

$$\oint_{\text{équateur}}(\vec{A}_N-\vec{A}_S)\cdot\mathrm{d}\vec{\ell} = \frac{\mu_0 q_m}{2\pi r}\times 2\pi r = \mu_0 q_m$$

On retrouve exactement le flux calculé en Q36 : **la description à deux potentiels Nord/Sud est cohérente avec l'existence de la charge magnétique**.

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

$$
\begin{aligned}
0 &= -\frac{\partial p}{\partial z} - \rho g,\\
p(x,y,z) &= -\rho g z + p_2(x,y)
\end{aligned}
$$

avec $p_1(z) = -\rho g z$ (à une constante près).

### Q43
#### Solution
La pression nulle à la surface libre $z = h(x,y)$ donne $p_2(x,y) = \rho g h(x,y)$, donc $p = \rho g(h - z)$. La projection horizontale de (17), divisée par $\rho$, avec $\vec{f}_{ic,\,h} = -\rho f\vec{e_z}\wedge\vec{v}$ et $f = 2\Omega\sin\lambda$, donne bien (18) :

$$
\boxed{\begin{aligned}
\frac{\partial\vec{v}}{\partial t} + (\vec{v}\cdot\vec{\mathrm{grad}})\vec{v} + \vec{f}\wedge\vec{v} &= -g\,\vec{\mathrm{grad}}\,h,\\
f &= 2\Omega\sin\lambda
\end{aligned}}
$$

### Q44
#### Solution
Vecteur densité de courant de masse : $\vec{j} = \rho\vec{v} = \rho v\,\vec{e_x}$. Bilan local de masse par unité de largeur sur la tranche $[x, x+\mathrm{d}x]$ de hauteur $h(x)$ ($\rho$ constante) :

$$\rho\frac{\partial h}{\partial t}\mathrm{d}x = \rho h(x)v(x) - \rho h(x+\mathrm{d}x)v(x+\mathrm{d}x)$$

$$\boxed{\frac{\partial h}{\partial t} + \frac{\partial (hv)}{\partial x} = 0}$$

### Q45
#### Solution
Généralisation 2D :

$$
\boxed{\begin{aligned}
\vec{J} &= h\vec{v},\\
\frac{\partial h}{\partial t} + \mathrm{div}\,\vec{J} &= 0
\end{aligned}}
$$

*Partie 5.2 — ondes de Rossby (Q46–Q52).* $h = H + \eta$, $|\eta| \ll H$, vitesses petites.

### Q46
#### Solution
Au premier ordre, on néglige les termes quadratiques $(\vec v\cdot\vec\nabla)\vec v$ et $\mathrm{div}(\eta\vec v)$. Comme $H$ est uniforme et constant, (18) et (19) deviennent

$$\boxed{\frac{\partial\vec{v}}{\partial t} + f\vec{e_z}\wedge\vec{v} = -g\,\vec{\mathrm{grad}}\,\eta}$$

$$\boxed{\frac{\partial\eta}{\partial t} + H\,\mathrm{div}\,\vec{v} = 0}$$

### Q47
#### Solution
Sans Coriolis ($f = 0$) : $\frac{\partial}{\partial t}(\mathrm{div}\,\vec{v}) = -g\Delta\eta$ et $\mathrm{div}\,\vec{v} = -\frac{1}{H}\frac{\partial\eta}{\partial t}$, d'où :

$$
\boxed{\begin{aligned}
\frac{\partial^2\eta}{\partial t^2} &= c^2\Delta\eta,\\
c &= \sqrt{gH}
\end{aligned}}
$$

C'est l'**équation de d'Alembert** (ondes de gravité en eau peu profonde, célérité $c = \sqrt{gH}$).

### Q48
#### Solution
En onde plane $\eta \propto e^{i(\vec{k}\cdot\vec{r}-\omega t)}$ : $\omega^2 = c^2 k^2$, soit :

$$\boxed{\omega(k) = \pm c\,k}$$

Pour $k=\|\vec k\|\geq0$, les branches sont deux demi-droites issues de l'origine, de pentes $+c$ et $-c$.

```text
       ω
       ↑       /  +ck
       |     /
       |   /
       | /
       O────────────→ k
         \
           \
             \
               \  −ck
```

Sur chaque branche, $\omega/k=\mathrm d\omega/\mathrm dk=\pm c$ pour $k>0$. Le milieu est **non dispersif**. Un paquet d'ondes planes se propageant dans une même direction conserve son profil à la célérité $c$.

### Q49
#### Solution
Avec $\tilde{\eta} = \eta/H$, $\tilde{v}_i = v_i/c$, $f' = f/c$, les équations de Q46 deviennent :

$$\boxed{\frac{\partial\vec{\tilde{v}}}{\partial t} + c f'\vec{e_z}\wedge\vec{\tilde{v}} = -c\,\vec{\mathrm{grad}}\,\tilde{\eta}}$$

$$\boxed{\frac{\partial\tilde{\eta}}{\partial t} + c\,\mathrm{div}\,\vec{\tilde{v}} = 0}$$

### Q50
#### Solution
Avec la forme d'onde plane $\tilde{v}_x = \tilde{v}_{x,0}e^{i(k_x x + k_y y - \omega t)}$ (idem pour $\tilde{v}_y$, $\tilde{\eta}$), on remplace $(\partial_t,\vec\nabla)$ par $(-i\omega,i\vec k)$. Le système de Q49 s'écrit

$$M(\tilde{\eta}_0, \tilde{v}_{x,0}, \tilde{v}_{y,0})^T = \omega(\tilde{\eta}_0, \tilde{v}_{x,0}, \tilde{v}_{y,0})^T$$

avec

$$\boxed{M(k_x,k_y,f') = c\begin{pmatrix}0 & k_x & k_y\\ k_x & 0 & i f'\\ k_y & -i f' & 0\end{pmatrix}}$$

### Q51
#### Solution
$\det(M - \omega I) = 0$ se ramène, avec $\lambda = \omega/c$, à $\lambda\left(\lambda^2 - k^2 - (f')^2\right) = 0$ où $k^2 = k_x^2 + k_y^2$. Les trois relations de dispersion, ordonnées, sont :

$$
\boxed{\begin{aligned}
\omega_1 &= -cK,\\
\omega_2 &= 0,\\
\omega_3 &= +cK,\\
K &= \sqrt{k^2 + (f')^2}
\end{aligned}}
$$

L'ordre est strict pour $K>0$. À l'origine $k_x=k_y=f'=0$, les trois pulsations s'annulent.

### Q52
#### Solution
Pour $f\ne0$, les branches $\omega_{1,3}=\mp\sqrt{f^2+c^2k^2}$ ont une tangente horizontale à $k=0$ et pour asymptotes $\omega=\mp ck$. Leur minimum de $|\omega|$ vaut $c|f'|=|f|$.

La branche $\omega_2=0$ est confondue avec l'axe des abscisses.

```text
         ω
         ↑                       ╱  ω₃
         │                   ___╱
         │              ____╱
     |f| ├─────────────╯
         │
       0 ├─────────────────────────→ k   (ω₂ = 0)
         │
    −|f| ├─────────────╮
         │              ‾‾‾‾╲
         │                   ‾‾‾╲
         │                       ╲  ω₁
```

Les deux branches propagatives sont dispersives. Aucune pulsation ne vérifie $0<|\omega|<|f|$. Quand $f=0$, elles redeviennent les demi-droites de Q48.

**La branche stationnaire existe aussi sans Coriolis.** Pour $k>0$ et $f=0$, le système de Q50 admet à $\omega=0$ une vitesse transverse non nulle avec $\vec k\cdot\vec{\tilde v}_0=0$ et $\tilde\eta_0=0$. L'équation de Q48, qui porte sur la hauteur seule, ne détecte pas ce mode.

*Partie 5.3 — ondes de Yanaï et Kelvin (Q53–Q59).* On introduit les coordonnées sphériques $(K, \theta, \phi)$ de l'espace des paramètres $(k_x, k_y, f')$, et le vecteur propre $\tilde{\Psi}_3$ associé à $\omega_3$ (équation (21)).

### Q53
#### Solution
À $K>0$ fixé, soit $H$ le projeté orthogonal de $P$ sur le plan $(k_x,k_y)$. On a $OP=K$ et $OH=k$.

L'angle $\theta$ se mesure de l'axe $+f'$ vers $OP$, et $\phi$ de l'axe $+k_x$ vers $OH$, dans le sens direct.

```text
      Coupe méridienne             Vue du dessus
              f′                         k_y
              ↑                          ↑
           .--+--.                       │      H
         .'   │   ● P                    │     ●
        /     │θ /│  \                   │   /
       |      │ / │   |                  │ / φ
       +──────O───H───+ → k              O──────────→ k_x
        \     │      /
         '.___│___.'
```

Les coordonnées de $P$ sont

$$
\begin{aligned}
k_x &= K\sin\theta\cos\phi,\\
k_y &= K\sin\theta\sin\phi,\\
f' &= K\cos\theta
\end{aligned}
$$

### Q54
#### Solution
Dans Q54, le $k_z$ du sujet désigne la troisième coordonnée $f'$. Hors des pôles, $k>0$ fixe sans ambiguïté $\cos\phi=k_x/k$ et $\sin\phi=k_y/k$ pour chaque point. L'expression (21) est donc unique.

Aux pôles, $k=0$ et les limites de (21) dépendent du méridien choisi. Pour $\phi$ fixé,

$$
\begin{aligned}
\lim_{\theta\to0}\tilde\Psi_3&=\frac{e^{i\phi}}{\sqrt2}(0,1,-i)^T,\\
\lim_{\theta\to\pi}\tilde\Psi_3&=\frac{e^{-i\phi}}{\sqrt2}(0,1,i)^T.
\end{aligned}
$$

Au nord, le facteur $e^{-i\phi}$ élimine la phase dépendant du méridien. Les termes restants en $\sin\theta$ et $1-\cos\theta$ tendent vers zéro uniformément en $\phi$.

$$\boxed{\Psi_N = e^{-i\phi}\tilde{\Psi}_3 \xrightarrow{\theta\to0} \frac{1}{\sqrt{2}}\begin{pmatrix}0\\1\\-i\end{pmatrix}}$$

valeur unique, indépendante de $\phi$.

### Q55
#### Solution
Au sud, la limite trouvée en Q54 contient la phase $e^{-i\phi}$. On la compense par le facteur inverse pour obtenir une limite indépendante du méridien.

$$\boxed{\Psi_S = e^{+i\phi}\tilde{\Psi}_3 \xrightarrow{\theta\to\pi} \frac{1}{\sqrt{2}}\begin{pmatrix}0\\1\\+i\end{pmatrix}}$$

### Q56
#### Solution
Posons $u=(\cos\phi,\sin\phi)$ et $v=(-\sin\phi,\cos\phi)$. Ces vecteurs orthonormés vérifient $\partial_\phi u=v$ et $\partial_\phi v=-u$. Les deux dernières composantes de (21) forment le vecteur $(u-i\cos\theta\,v)/\sqrt2$. Ainsi

$$
\begin{aligned}
\tilde\Psi_3^*\cdot\tilde\Psi_3&=\tfrac12(\sin^2\theta+1+\cos^2\theta)=1,\\
\tilde\Psi_3^*\cdot\partial_\phi\tilde\Psi_3
&=\tfrac12(u+i\cos\theta\,v)\cdot(v+i\cos\theta\,u)=i\cos\theta.
\end{aligned}
$$

La dérivation des facteurs de phase ajoute respectivement $-i$ et $+i$ au second produit. Avec le signe $-i$ de (23), on obtient

$$
\begin{aligned}
\vec A_N&=\frac{-i\,\tilde\Psi_3^*\cdot\partial_\phi\tilde\Psi_3-1}{K\sin\theta}\,\vec e_\phi,\\
\vec A_S&=\frac{-i\,\tilde\Psi_3^*\cdot\partial_\phi\tilde\Psi_3+1}{K\sin\theta}\,\vec e_\phi.
\end{aligned}
$$

$$
\boxed{\begin{aligned}
\vec A_N&=-\frac{1-\cos\theta}{K\sin\theta}\,\vec e_\phi,\\
\vec A_S&=\frac{1+\cos\theta}{K\sin\theta}\,\vec e_\phi.
\end{aligned}}
$$

$$\boxed{\vec{A}_N - \vec{A}_S = -\frac{2}{K\sin\theta}\vec{e_\phi}}$$

### Q57
#### Solution
Dans les deux cas, $A_r=A_\theta=0$ et $K A_\phi$ est indépendant de $K$. Les composantes azimutale et polaire du rotationnel sont donc nulles, comme en Q38.

Il reste $(\vec{\mathrm{rot}}\,\vec{A})_r = \frac{1}{K\sin\theta}\partial_\theta(\sin\theta A_\phi)$. Pour $\vec{A}_N$ et $\vec{A}_S$, $\sin\theta A_\phi = \mp\frac{1\mp\cos\theta}{K}$ a pour dérivée $-\frac{\sin\theta}{K}$ dans les deux cas, donc :

$$
\boxed{\begin{aligned}
\vec{\mathrm{rot}}\,\vec{A}_N &= \vec{\mathrm{rot}}\,\vec{A}_S\\
&= \vec{B} = -\frac{1}{K^2}\vec{e_r}
\end{aligned}}
$$

### Q58
#### Solution
Par la méthode de la partie 4, le flux de $\vec{B}$ à travers $S_K$ s'obtient comme la différence des intégrales de $\vec{A}_N$ et $\vec{A}_S$ le long de l'équateur ($\theta = \pi/2$) :

$$
\begin{aligned}
\int_{S_K}\vec{B}\cdot\mathrm{d}\vec{S} &= \oint_{\text{équateur}}(\vec{A}_N-\vec{A}_S)\cdot\mathrm{d}\vec{\ell}\\
&= -\frac{2}{K}\times 2\pi K = -4\pi
\end{aligned}
$$

Donc :

$$\boxed{C = -\frac{1}{2\pi}\int_{S_K}\vec{B}\cdot\mathrm{d}\vec{S} = 2}$$

**On en déduit que deux types d'ondes distincts peuvent se propager près de l'équateur terrestre** (l'onde de Kelvin et l'onde de Yanaï), ce qui justifie l'observation expérimentale.

### Q59
#### Solution
| Monopole magnétique (partie IV) | Nombre de Chern (partie V) |
|---|---|
| sphère $S_r$ de l'espace réel $(r,\theta,\phi)$ | sphère $S_K$ de l'espace des paramètres $(k_x,k_y,f')$ |
| $\vec{B}_{mono} = \frac{\mu_0 q_m}{4\pi r^2}\vec{e_r}$ | $\vec{B} = -\frac{1}{K^2}\vec{e_r}$ (courbure de Berry) |
| $\vec{A}_N, \vec{A}_S$ : potentiels de Dirac, corde de Dirac | $\vec{A}_N, \vec{A}_S$ : connexions de Berry locales |
| flux $\oint\vec{B}\cdot\mathrm{d}\vec{S} = \mu_0 q_m = \oint(\vec{A}_N-\vec{A}_S)\cdot\mathrm{d}\vec{\ell}$ (équateur) | $\int\vec{B}\cdot\mathrm{d}\vec{S} = -4\pi = \oint(\vec{A}_N-\vec{A}_S)\cdot\mathrm{d}\vec{\ell}$ (équateur) |
| coefficient radial $\mu_0 q_m/(4\pi)$, libre dans ce modèle | coefficient radial $-1$, d'où $C=-(-4\pi)/(2\pi)=2$ |

## Bilan

- **Partie I (pendule de Foucault)** : $\omega_0 = \sqrt{g/\ell} \approx 0{,}383\ \mathrm{rad/s}$, $T_0 \approx 16{,}4$ s, $\Omega/\omega_0 \approx 1{,}9\cdot10^{-4}$ ; avec $u = x+iy$, $\ddot{u} + 2i\tilde{\Omega}\dot{u} + \omega_0^2 u = 0$, $\tilde{\Omega} = \Omega\sin\lambda \approx 5{,}5\cdot10^{-5}\ \mathrm{rad/s}$.

  $u \approx x_0\cos(\omega_0 t)e^{-i\tilde{\Omega}t}$ : le plan d'oscillation tourne de $\psi = -2\pi\sin\lambda \approx -272^\circ$ en 24 h à Paris. Le plan retrouve son orientation à l'équateur, à $\pm30^\circ$ et aux pôles ; holonomie = angle solide balayé : $\chi = 2\pi(1-\sin\lambda) \equiv \psi \pmod{2\pi}$.
- **Partie II (fibre optique)** : $ON = \sqrt{n_1^2-n_2^2}$ ; modes discrets $\sin\theta_{in,p} = p\lambda/(4r)$, $N = \lceil 4r\,ON/\lambda\rceil$, monomode si $r < r_c = \lambda/(4ON)$.

  Pour $ON\ll n_1$, $\Delta t \approx \ell\,ON^2/(2cn_1)$, $D_{max} \approx 2cn_1/(\ell\,ON^2)$.

  Hélice : $\ell = \sqrt{p^2+4\pi^2R^2}$, $\tan\theta = 2\pi R/p$ ; $S_\gamma = 2\pi k^2(1-\cos\theta)$ ; rotation de polarisation $\beta = S_\gamma/k^2 = 2\pi(1-\cos\theta)$ (nulle mod $2\pi$ pour $\theta = \pi/2$).
- **Partie III (phase de Berry)** : $i\hbar\dot{c}_p = E_p c_p - \hbar\sum_n\alpha_{pn}c_n$ ; $\dot{d}_p = i\sum_n\alpha_{pn}d_n e^{i\int\omega_{pn}}$ ; critère adiabatique local $\hbar|\dot{\vec{\lambda}}\cdot\langle\phi_p|\vec{\nabla}_\lambda\phi_\ell\rangle| \ll |E_p-E_\ell|$.

  $c_\ell = e^{i(\Phi_{dyn}+\Phi_{geom})}$, $\Phi_{geom} = \frac{1}{\hbar}\int_\gamma\vec{A}_\ell\cdot\mathrm{d}\vec{\lambda}$, $\vec{A}_\ell = i\hbar\langle\phi_\ell|\vec{\nabla}_\lambda\phi_\ell\rangle$ réelle.

  Sous les hypothèses de Q34, $\Phi_{geom} = \frac{1}{\hbar}\int\vec{B}_\ell\cdot\mathrm{d}\vec{S}$, $\vec{B}_\ell = \mathrm{rot}\,\vec{A}_\ell$ ; aucun effet sur $|\psi|^2$ pour un état propre, effet sur les interférences d'une superposition.
- **Partie IV (monopole)** : $\oint\vec{B}\cdot\mathrm{d}\vec{S} = \mu_0 q_m \neq 0$ contredit $\mathrm{div}\,\vec{B} = 0$ et l'existence d'un $\vec{A}$ global.

  $\vec{A}_N$ régulier sauf au sud, $\vec{A}_S$ régulier sauf au nord, $\vec{A}_N-\vec{A}_S = \frac{\mu_0 q_m}{2\pi r\sin\theta}\vec{e_\phi}$, et le flux se lit sur l'équateur : $\mu_0 q_m$.
- **Partie V (ondes atmosphériques)** : $f = 2\Omega\sin\lambda$ ; $p = \rho g(h-z)$ ; $\partial_t\vec{v} + \vec{f}\wedge\vec{v} = -g\,\mathrm{grad}\,\eta$, $\partial_t\eta + H\mathrm{div}\,\vec{v} = 0$ ; sans Coriolis : ondes de célérité $c = \sqrt{gH}$, $\omega = \pm ck$ (non dispersif).

  Avec Coriolis : $\omega \in \{0, \pm cK\}$, $K = \sqrt{k^2+(f')^2}$.

  Sur la sphère des paramètres $S_K$, $\vec{A}_N-\vec{A}_S = -\frac{2}{K\sin\theta}\vec{e_\phi}$, $\vec{B} = -\vec{e_r}/K^2$, $C = 2$ → deux ondes équatoriales (Kelvin, Yanaï).
