# Centrale-Supélec PC — Physique 1 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

**Océans, atmosphère et communications** — Épreuve de 4 heures, calculatrices autorisées. Les deux parties sont indépendantes. La première relie le mouvement des électrons dans le champ magnétique terrestre à la dispersion des siffleurs ionosphériques. La seconde établit les lois de l’acoustique sous-marine, puis détermine la trajectoire et le temps de parcours du son dans le canal SOFAR.

## Partie I — Particules chargées dans l’atmosphère

**I.A – Particule chargée en mouvement dans un champ magnétique**

### Q1
#### Solution

La force de Lorentz donne $m\dot{\vec v}=q\vec v\times B_0\vec e_z$. Ainsi,

$$
\begin{aligned}
\dot v_x&=\frac{qB_0}{m}v_y,\\
\dot v_y&=-\frac{qB_0}{m}v_x,\\
\dot v_z&=0.
\end{aligned}
$$

Donc **$v_z(t)=v_\parallel$**. La force magnétique étant orthogonale à la vitesse, sa puissance est nulle : l’énergie cinétique est constante, d’où **$\vec v^{\,2}(t)=v_\perp^2+v_\parallel^2$**.

### Q2
#### Solution

En posant $\vec w=\vec v-v_\parallel\vec e_z$ et en orientant les angles de $\vec e_x$ vers $\vec e_y$, on obtient

$$\boxed{\dot{\vec w}=\Omega_c\,\vec e_z\times\vec w}$$

avec $\Omega_c=-qB_0/m$. Comme $\vec w$ est transverse, une seconde dérivation donne $\ddot{\vec w}=-\Omega_c^2\vec w$.

### Q3
#### Solution

Avec la condition initiale, $\vec w(t)=v_\perp(\cos(\Omega_ct)\vec e_x+\sin(\Omega_ct)\vec e_y)$. Si $\vec r_\perp$ est la position projetée, le vecteur $\vec r_\perp+\vec e_z\times\vec w/\Omega_c$ est constant : sa dérivée vaut $\vec w-\vec w$. Il définit donc un centre fixe, distant de la particule de $|\vec w|/|\Omega_c|$.

**Le mouvement projeté est circulaire uniforme**, de rayon et de vitesse angulaire algébrique

$$\boxed{\rho_c=\frac{m|v_\perp|}{|qB_0|}}$$

$$\boxed{\Omega_c=-\frac{qB_0}{m}}$$

Pour $v_\perp=0$, la projection se réduit à un point.

### Q4
#### Solution

Le champ terrestre est de l’ordre de quelques dizaines de microteslas. Pour $B_0=5\times10^{-5}\ \mathrm T$,

$$
\begin{aligned}
\Omega_{c,e}&=\frac{eB_0}{m_e}\simeq +8{,}8\times10^6\ \mathrm{rad\,s^{-1}},\\
\Omega_{c,p}&=-\frac{eB_0}{m_p}\simeq -4{,}8\times10^3\ \mathrm{rad\,s^{-1}}.
\end{aligned}
$$

**Électron et proton tournent en sens opposés.**

**I.B – Particule chargée en mouvement dans des champs électrique et magnétique croisés**

### Q5
#### Solution

Il faut ajouter $qE_1\vec e_x$ à la force magnétique. Avec la convention de Q2,

$$
\begin{aligned}
\dot v_x&=\frac{qE_1}{m}-\Omega_c v_y,\\
\dot v_y&=\Omega_c v_x,\\
\dot v_z&=0.
\end{aligned}
$$

Ici $v_z(0)=0$ : **le mouvement reste plan**.

### Q6
#### Solution

Pour une vitesse constante, la deuxième équation impose $v_x=0$, puis la première impose $E_1+B_0v_y=0$. Avec $v_z=0$, la solution est unique :

$$\boxed{\vec V_d=-\frac{E_1}{B_0}\vec e_y}$$

C’est la vitesse $\vec E_1\times\vec B_0/B_0^2$, indépendante de la masse et de la charge.

### Q7
#### Solution

Comme $\vec E_1+\vec V_d\times\vec B_0=\vec 0$, la vitesse relative $\vec u=\vec v-\vec V_d$ vérifie

$$
\begin{aligned}
\dot u_x&=-\Omega_c u_y,\\
\dot u_y&=\Omega_c u_x,\\
u_z&=0.
\end{aligned}
$$

Dans le référentiel en translation à $\vec V_d$, le mouvement est donc circulaire uniforme, de rayon $|\vec v_\perp-\vec V_d|/|\Omega_c|$. Dans le référentiel initial, **la trajectoire est une trochoïde** : le centre du cercle se translate à $\vec V_d$. On obtient notamment une cycloïde à points de rebroussement si $|\vec u(0)|=|\vec V_d|\ne0$, et une droite si $\vec u(0)=\vec 0$ et $\vec V_d\ne\vec 0$.

**I.C – Les siffleurs ionosphériques**

### Q8
#### Solution

L’échelle microscopique pertinente est le **rayon de giration** $\rho_g=|\vec u|/|\Omega_c|$ autour du centre mobile. À une échelle grande devant $\rho_g$, on décrit le transport par les centres de giration : la vitesse de rotation est de moyenne nulle sur un tour, ou sur une population de phases de giration réparties uniformément. Le courant électronique moyen est donc $-n^\star e\vec V_d$. Pour l’électron, $\Omega_c=eB_0/m$, d’où

$$\boxed{\vec j\simeq\gamma\,\vec e_z\times\vec E_1}$$

$$\boxed{\gamma=\frac{n^\star e}{B_0}=\frac{\epsilon_0\omega_p^2}{\Omega_c}}$$

### Q9
#### Solution

Avec les données ionosphériques,

$$
\begin{aligned}
\Omega_c&=\frac{eB_0}{m_e}\simeq 8{,}8\times10^6\ \mathrm{rad\,s^{-1}},\\
\omega_p&=\sqrt{\frac{n^\star e^2}{m_e\epsilon_0}}\simeq 5{,}6\times10^6\ \mathrm{rad\,s^{-1}},\\
a&\equiv\frac{\omega_p^2}{\Omega_c}\simeq 3{,}6\times10^6\ \mathrm{s^{-1}}.
\end{aligned}
$$

Or $\omega<2\pi\times10^4\ \mathrm{rad\,s^{-1}}$, soit $6{,}3\times10^4\ \mathrm{rad\,s^{-1}}$ au plus. **La pulsation VLF est petite devant les trois pulsations caractéristiques.** Le champ varie lentement sur un tour électronique ; avec la loi de Q8, le courant de déplacement est petit devant le courant du plasma, dans le rapport $\omega/a$.

### Q10
#### Solution

Pour une onde plane harmonique dans le vide, $E_1=cB_1$ et la moyenne du flux de Poynting vaut $I_0=\epsilon_0 c E_1^2/2$. Les amplitudes crête sont donc

$$\boxed{E_1=\sqrt{\frac{2I_0}{\epsilon_0 c}}}$$

$$\boxed{B_1=\sqrt{\frac{2\mu_0 I_0}{c}}}$$

La condition demandée est

$$\boxed{I_0\ll\frac{cB_0^2}{2\mu_0}\simeq 3{,}0\times10^5\ \mathrm{W\,m^{-2}}}$$

Cette intensité de comparaison est très élevée pour une onde radio naturelle reçue : négliger son champ magnétique devant le champ terrestre est raisonnable.

### Q11
#### Solution

Pour des amplitudes complexes de dépendance $\exp(i(kz-\omega t))$, les équations de Maxwell sont

$$
\begin{aligned}
i\vec k\cdot\vec E&=\rho/\epsilon_0,\\
i\vec k\cdot\vec B&=0,\\
i\vec k\times\vec E&=i\omega\vec B,\\
i\vec k\times\vec B&=\mu_0\vec j-i\frac{\omega}{c^2}\vec E.
\end{aligned}
$$

Comme $\vec j=\epsilon_0 a\,\vec e_z\times\vec E$, on a $j_z=0$. La projection de Maxwell-Ampère sur $\vec k$ donne alors $E_z=0$, pour $\omega\ne0$. Maxwell-Gauss impose $\rho=0$, et la conservation du flux magnétique impose $B_z=0$. **L’onde ne porte pas de densité de charge et ses deux champs sont transverses.**

### Q12
#### Solution

En éliminant $\vec B=\vec k\times\vec E/\omega$ et en utilisant la transversalité, on trouve, avec $D=c^2k^2-\omega^2$,

$$D\vec E=i a\omega\,\vec e_z\times\vec E.$$

Les projections donnent $D E_x=-i a\omega E_y$ et $D E_y=i a\omega E_x$. Pour une onde non nulle, $D=\pm a\omega$ et $E_y=\pm iE_x$, avec des signes correspondants. **La polarisation est circulaire, jamais rectiligne.**

Les deux valeurs de $c^2k^2$ sont $\omega^2\pm a\omega$. En VLF, $\omega\ll a$ : la branche « moins » est évanescente. Pour la branche qui se propage, $k$ est réel et

$$\boxed{c^2k^2\simeq\frac{\omega_p^2}{\Omega_c}\,\omega}$$

Le milieu est **transparent pour ce mode** en l’absence de dissipation, et **dispersif**, puisque $k$ varie comme $\sqrt{\omega}$ et non comme $\omega$.

### Q13
#### Solution

Pour la propagation selon $+z$, la relation VLF donne

$$
\begin{aligned}
v_\varphi&=\frac{\omega}{k}=c\sqrt{\frac{\omega}{a}},\\
v_g&=\frac{\mathrm d\omega}{\mathrm dk}=2c\sqrt{\frac{\omega}{a}}.
\end{aligned}
$$

Les composantes de haute fréquence d’une impulsion vont plus vite : **le signal reçu, converti en son, descend de l’aigu au grave**.

Pour une émission simultanée à $t_e$ et un parcours $L$ dans le plasma modélisé, le temps d’arrivée à la fréquence $\nu$ est $t_e+L/v_g(2\pi\nu)$. Deux points de la même trace, d’indices $b$ (basse fréquence) et $h$ (haute fréquence), donnent

$$\boxed{L=\frac{2c\sqrt{2\pi}}{\sqrt a}\,\frac{t_b-t_h}{\nu_b^{-1/2}-\nu_h^{-1/2}}}$$

En posant $X=(\nu/(1\ \mathrm{kHz}))^{-1/2}$, cela revient à multiplier la pente de $t$ en fonction de $X$ par $2{,}5\times10^4\ \mathrm{km\,s^{-1}}$. **La trace et ses coordonnées ne sont pas lisibles dans l’extrait de la figure 6 ; la distance propre à l’enregistrement ne peut pas être chiffrée.**

## Partie II — Ondes acoustiques sous-marines

**II.A – Ondes acoustiques dans l’eau**

### Q14
#### Solution

La variation de masse dans un volume fixe est l’opposé du débit massique sortant par sa frontière. En appliquant le théorème de la divergence, on obtient l’équation locale de **conservation de la masse** :

$$\boxed{\partial_t\rho+\nabla\cdot(\rho\vec v)=0}$$

### Q15
#### Solution

Au repos, $\nabla P_s=\rho_0\vec g$. À l’ordre un en perturbations, la continuité donne $\chi\partial_t p_a+\nabla\cdot\vec v=0$. L’équation d’Euler donne, après soustraction de l’équilibre,

$$\rho_0\partial_t\vec v=-\nabla p_a+\rho_0\chi p_a\vec g.$$

Le terme convectif est d’ordre deux. Le terme de pesanteur résiduel, rapporté au gradient de pression, est d’ordre $\rho_0\chi g\lambda_a$, soit $g\lambda_a/c_a^2\ll1$ avec la célérité obtenue en Q16. Ainsi, à l’approximation retenue,

$$\boxed{\nabla\cdot\vec v=-\chi\partial_t p_a}$$

$$\boxed{\rho_0\partial_t\vec v=-\nabla p_a}$$

### Q16
#### Solution

La divergence de l’équation de quantité de mouvement donne $\rho_0\partial_t(\nabla\cdot\vec v)=-\Delta p_a$. En utilisant la continuité linéarisée, on obtient l’équation de d’Alembert

$$\boxed{\Delta p_a-\frac{1}{c_a^2}\partial_t^2p_a=0}$$

avec

$$\boxed{c_a=\frac{1}{\sqrt{\rho_0\chi}}}$$

### Q17
#### Solution

Pour $p_a(\vec r,t)=\operatorname{Re}(\widehat p(\vec r)e^{-i\omega t})$, la dérivée temporelle seconde se traduit par le facteur $-\omega^2$. L’amplitude spatiale satisfait l’équation de Helmholtz :

$$\boxed{\Delta\widehat p+\frac{\omega^2}{c_a^2}\widehat p=0}$$

### Q18
#### Solution

Dans le sens $+\vec e_X$, l’onde plane progressive dépend de $t-X/c_a$. À pulsation fixée,

$$p_a(X,t)=p_m\cos(k_aX-\omega t+\varphi),\qquad k_a=\frac{\omega}{c_a}.$$

L’équation d’Euler donne $-i\omega\rho_0\widehat{\vec v}=-ik_a\widehat p\,\vec e_X$. La vitesse acoustique est longitudinale, en phase avec la pression :

$$\boxed{\vec v=\frac{p_a}{\rho_0 c_a}\,\vec e_X}$$

Avec l’écriture **$\vec v=Z_a p_a\vec e_X$ du sujet**, le coefficient est $Z_a=1/(\rho_0 c_a)$. L’impédance acoustique spécifique au sens usuel est le rapport inverse $p_a/v_X=\rho_0 c_a$.

### Q19
#### Solution

Pour l’onde sphérique sortante, $\partial_r\widehat p=(ik_a-1/r)\widehat p$. L’équation radiale d’Euler donne

$$\widehat v_r=\frac{\widehat p}{\rho_0 c_a}\left(1+\frac{i}{k_a r}\right).$$

On retrouve donc $\vec v\simeq Z_a p_a\vec e_r$ pour **$k_a r\gg1$**, c’est-à-dire $r\gg\lambda_a/(2\pi)$. C’est l’**approximation de champ lointain**, ou d’onde localement plane.

### Q20
#### Solution

Avec la normale orientée selon la convention de l’énoncé, la puissance élémentaire est $P\vec v\cdot\vec n\,\mathrm dS$. Le terme statique est nul en moyenne car $\langle\vec v\rangle=\vec 0$. La moyenne du produit acoustique vaut $\operatorname{Re}(\widehat p\,\widehat v_r^{\,*})/2$. Ainsi,

$$\boxed{\frac{\mathrm d\overline{\mathcal P}}{\mathrm dS}=I_a\,\vec n\cdot\vec e_r}$$

$$\boxed{I_a=\frac{|\widehat p|^2}{2\rho_0 c_a}=\frac{|A|^2}{2\rho_0 c_a r^2}}$$

### Q21
#### Solution

Avec $k=k'+ik''$, l’amplitude est proportionnelle à $e^{-k''r}/r$, et l’intensité à $e^{-2k''r}/r^2$. Le rapport en décibels vaut donc

$$P=20\log_{10}\!\left(\frac r{r_0}\right)+\frac{20k''}{\ln 10}(r-r_0).$$

Par identification, pour des distances en mètres,

$$\boxed{\alpha=\frac{20}{\ln 10}\,k''\quad\text{en }\mathrm{dB\,m^{-1}}}$$

Une atténuation correspond ici à $k''>0$.

### Q22
#### Solution

On prend $\rho_0=d_o\rho_{\mathrm{H_2O}}=1025\ \mathrm{kg\,m^{-3}}$ et la viscosité fournie à $4\,^\circ\mathrm C$. La valeur absolue du coefficient est

$$\kappa=|k''|=\frac{\eta}{2\rho_0 c_a}\left(\frac{2\pi\nu}{c_a}\right)^2.$$

**Le signe moins fourni en Q22 est incompatible avec l’amortissement pour l’exponentielle de Q21.** La formule fournie donne littéralement $k''=-\kappa$ ; pour l’onde décroissante écrite en Q21, il faut $k''=+\kappa$. Hors divergence géométrique, les longueurs de décroissance d’un facteur $e$ sont $\ell_p=1/\kappa$ en amplitude et $\ell_I=1/(2\kappa)$ en intensité.

| Fréquence | $\kappa$ ($\mathrm{m^{-1}}$) | $\ell_p$ | $\ell_I$ |
|---|---:|---:|---:|
| $3\ \mathrm{kHz}$ | $7{,}8\times10^{-8}$ | $1{,}3\times10^7\ \mathrm m$ | $6{,}4\times10^6\ \mathrm m$ |
| $30\ \mathrm{kHz}$ | $7{,}8\times10^{-6}$ | $1{,}3\times10^5\ \mathrm m$ | $6{,}4\times10^4\ \mathrm m$ |

**II.B – Rayons acoustiques**

### Q23
#### Solution

La phase $k_0\mathcal L$ est sans dimension et $k_0$ est un inverse de longueur : **$\mathcal L$ est une longueur**. Son analogue est le **chemin optique** $\int n_{\mathrm{opt}}\,\mathrm ds$ le long du rayon.

### Q24
#### Solution

Il faut que $|\Delta\mathcal L|/k_0\ll|\nabla\mathcal L|^2$. Si $\ell$ est l’échelle de variation du vecteur d’onde local, cela demande $k_0n\ell\gg1$ : la longueur d’onde locale doit être petite devant les échelles d’inhomogénéité et de courbure des fronts. À l’ordre dominant, $|\nabla\mathcal L|^2=n^2$, donc

$$\boxed{\nabla\mathcal L=n\vec u,\qquad |\vec u|=1}$$

C’est l’approximation de l’**acoustique géométrique**, qui néglige la diffraction.

### Q25
#### Solution

Tout déplacement tangent à $\mathcal L=\mathrm{constante}$ vérifie $\nabla\mathcal L\cdot\mathrm d\vec r=0$. Les rayons, tangents à $\vec u$, sont donc **orthogonaux aux surfaces d’égal chemin acoustique**, qui sont les fronts d’onde. C’est le **théorème de Malus**.

### Q26
#### Solution

L’angle $\theta$ étant mesuré depuis la verticale descendante, l’invariant de Snell-Descartes donne $n(z)\sin\theta=\sin\theta_0$, soit

$$\sin\theta=(1+\Omega z)\sin\theta_0.$$

Au point le plus profond, $\theta=\pi/2$ et $z>0$. Comme $\sin\theta_0<1$, il faut **$\Omega>0$**. La remontée résulte d’une **réfraction continue**, équivalent en milieu stratifié continu d’une réflexion totale : le rayon tourne sans rencontrer de paroi.

### Q27
#### Solution

Soit $s$ l’abscisse curviligne. Comme $\mathrm dz/\mathrm ds=\cos\theta$, la dérivation de l’invariant donne

$$\cos\theta\,\frac{\mathrm d\theta}{\mathrm ds}=\Omega\sin\theta_0\cos\theta.$$

Ainsi $\mathrm d\theta/\mathrm ds=\Omega\sin\theta_0$, résultat prolongé par continuité au point de retournement. La tangente tourne proportionnellement à l’arc parcouru : la courbe plane est un **arc de cercle** de courbure constante, avec

$$\boxed{r_c|\Omega\sin\theta_0|=1}$$

### Q28
#### Solution

En $H$, le rayon franchit l’axe en montant. Dans la couche supérieure, le gradient s’inverse : le rayon décrit un arc de courbure opposée, passe par une tangente horizontale en $B$, puis revient en $K$ sur l’axe avec la direction initiale. Le tracé se répète.

```text
z < 0                    .--- B ---.
                       /             \
z = 0   S-------------H---------------K------------→ x
          \         /                   \
z > 0       '--- A'                       '--- ...
```

Le trait horizontal représente l’axe ; $A$ et $B$ sont les deux types de points de retournement. Les arcs se raccordent à tangente continue mais leurs rayons peuvent différer. **L’analogue optique est la fibre à gradient d’indice**, d’indice maximal sur l’axe.

### Q29
#### Solution

Sur l’arc inférieur $SH$, $\theta$ va de $\theta_0$ à $\pi-\theta_0$. On a $\mathrm ds=\mathrm d\theta/(\Omega_0\sin\theta_0)$ et $c_a=c_{a0}\sin\theta/\sin\theta_0$. Par conséquent,

$$
\begin{aligned}
\delta t_0
&=\int_S^H\frac{\mathrm ds}{c_a}\\
&=\frac{1}{\Omega_0c_{a0}}\int_{\theta_0}^{\pi-\theta_0}\frac{\mathrm d\theta}{\sin\theta}.
\end{aligned}
$$

La primitive donnée conduit à

$$\boxed{\delta t_0=-\frac{2}{\Omega_0c_{a0}}\ln\tan\frac{\theta_0}{2}}$$

### Q30
#### Solution

La portée horizontale de l’arc inférieur est la corde $\delta x_0=2r_c\cos\theta_0$. Pour chacun des deux types d’arcs, indicés par $i=0,1$, on a donc

$$
\begin{aligned}
\delta x_i&=\frac{2\cot\theta_0}{|\Omega_i|},\\
\delta t_i&=-\frac{2}{|\Omega_i|c_{a0}}\ln\tan\frac{\theta_0}{2}.
\end{aligned}
$$

Le rapport durée/portée est identique dans les deux couches. En sommant sur les arcs complets, et en négligeant un éventuel arc incomplet sur une grande portée,

$$\boxed{\Delta t=\frac{\Delta x}{c_{a0}}f(\theta_0)}$$

$$\boxed{f(\theta_0)=-\tan\theta_0\ln\tan\frac{\theta_0}{2}}$$

### Q31
#### Solution

Pour $\varepsilon=\pi/2-\theta_0\to0^+$, on a $\tan\theta_0\sim1/\varepsilon$ et $-\ln\tan(\theta_0/2)\sim\varepsilon$. Ainsi **$f(\theta_0)\to1$** : le trajet tend vers un parcours horizontal sur l’axe à la célérité $c_{a0}$.

### Q32
#### Solution

Pour $0<\theta_0<\pi/2$,

$$
\int_{\theta_0}^{\pi/2}\frac{\mathrm d\theta}{\sin\theta}
<
\int_{\theta_0}^{\pi/2}\frac{\mathrm d\theta}{\sin^2\theta}
=\cot\theta_0.
$$

Le membre de gauche vaut $-\ln\tan(\theta_0/2)$, donc **$f(\theta_0)-1<0$**. Le trajet incliné est plus long que le trajet axial, mais il passe dans des eaux où le son se propage plus vite. Sur un arc complet, ce gain de célérité l’emporte sur le supplément de longueur.

### Q33
#### Solution

Considérons des rayons guidés émis jusqu’à $10^\circ$ de part et d’autre de l’horizontale, soit $\theta_0=80^\circ$ depuis la verticale pour le rayon extrême descendant. À la distance horizontale $D$, l’écart d’arrivée entre ce rayon et le rayon axial est

$$\delta t_{\mathrm{étal}}=\frac{D}{c_{a0}}[1-f(80^\circ)].$$

Pour distinguer les notes les plus courtes, de durée $\tau\sim1\ \mathrm s$ d’après l’annexe, demandons $\delta t_{\mathrm{étal}}\lesssim\tau$. Avec $f(80^\circ)\simeq0{,}9949$ et $c_{a0}\simeq1{,}5\times10^3\ \mathrm{m\,s^{-1}}$, il vient

$$\boxed{D_{\max}\sim\frac{c_{a0}\tau}{1-f(80^\circ)}\simeq3\times10^2\ \mathrm{km}}$$

Il s’agit d’un **ordre de grandeur de portée d’intelligibilité par trajets multiples**, non d’un seuil absolu d’audition ; ni le niveau émis, ni le bruit, ni la sensibilité du récepteur ne sont donnés.

## Bilan

Le courant transverse des électrons sélectionne une polarisation circulaire et donne une vitesse de groupe croissante avec la fréquence : une impulsion radio devient un sifflement descendant. Dans le canal SOFAR, la célérité a un minimum sur l’axe. Le son y est guidé par réfraction et, même sans dispersion en fréquence, un signal peut s’étaler parce que ses différents trajets ne prennent pas le même temps.
