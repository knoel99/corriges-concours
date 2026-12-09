# Mines-Ponts PSI — Physique 2 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Physique II du concours Mines-Ponts 2018, filière PSI (durée 4 h, calculatrice et tout dispositif électronique interdits). Le sujet, intitulé « Étude d'un transducteur électrodynamique », étudie le haut-parleur électrodynamique en trois parties largement indépendantes, pour 32 questions au total :

- **Partie I — Calcul du champ magnétique dans l'entrefer (Q1–Q10)** : relation entre $\vec{B}$, $\vec{H}$, $\vec{M}$, milieux magnétiques linéaires, cycle d'hystérésis idéalisé d'un aimant permanent, conditions de passage à l'interface fer/air, conservation du flux et théorème d'Ampère dans le circuit magnétique, calcul du champ dans l'entrefer ;
- **Partie II — Équations mécanique et électrique dans le cadre d'un modèle linéaire (Q11–Q16)** : force de Laplace sur la bobine, loi de la résultante dynamique, bilan d'énergie et f.e.m. induite, régime sinusoïdal forcé, impédance motionnelle et fréquence de résonance ;
- **Partie III — Influence du rayonnement du haut-parleur (Q17–Q32)** : acoustique linéaire et équation de d'Alembert, sphère pulsante et monopôle, disque encastré et facteur de directivité, impédance de rayonnement, enceinte close, diagramme asymptotique de la puissance rayonnée et bande passante.

**Limite de la source** : le sujet a été extrait en texte sans OCR des figures ; les figures 1 à 10 sont des images. Partout où la méthode et la réponse sont déductibles du texte (c'est le cas de la quasi-totalité des questions), la solution est complète ; les questions qui s'appuieraient sur une lecture de courbe (figures 6, 8, 9) sont traitées par le calcul ou par la limite énoncée dans le texte, et la revue signale ces limites.

## Partie I — Calcul du champ magnétique dans l'entrefer

### Q1
#### Solution
En tout point P d'un milieu magnétique quelconque :

$$
\vec{B} = \mu_0(\vec{H} + \vec{M})
$$

Unités : $\vec{B}$ en tesla (T), $\vec{H}$ et $\vec{M}$ en ampères par mètre (A·m⁻¹).

### Q2
#### Solution
Un milieu magnétique est **linéaire** lorsque son aimantation est proportionnelle à l'excitation magnétique : $\vec{M} = \chi\vec{H}$, où $\chi$ est la susceptibilité magnétique (sans unité). On a alors :

$$
\vec{B} = \mu_0(1+\chi)\vec{H} = \mu_0\mu_r\vec{H}
$$

La **perméabilité relative** est $\mu_r = 1+\chi$ ; elle est sans unité (adimensionnée). Si $\mu_r \to \infty$ à $\vec{B}$ fini :

$$
\vec{H} = \frac{\vec{B}}{\mu_0\mu_r} \to \vec{0}
$$

Dans le modèle où $\mu_r$ est infinie, **l'excitation magnétique est nulle dans le matériau ferromagnétique**.

### Q3
#### Solution
$H_1$ est le **champ coercitif** et $M_1$ l'**aimantation rémanente** (à saturation) de l'aimant. lorsque $H_a = 0$, les valeurs possibles de $B_a$ sont :

$$
B_a = \pm\mu_0 M_1
$$

Ce sont les deux **inductions rémanentes** $\pm B_r$, avec $B_r = \mu_0 M_1$. Le cycle se décrit ainsi : lorsque $H_a$ croît au-delà de $+H_1$, $M_a$ saute de $-M_1$ à $+M_1$ ; lorsque $H_a$ décroît en dessous de $-H_1$, $M_a$ saute de $+M_1$ à $-M_1$ ; entre les deux, $M_a$ conserve la valeur acquise (hystérésis). On ne peut pas définir de perméabilité relative pour ce matériau : la relation $B(H)$ n'est ni linéaire ni univoque. Avec $\vec{M} = -M_1\vec{u}_x$ en fonctionnement nominal, la relation (1) est :

$$
B_a = \mu_0(H_a - M_1)
$$

### Q4
#### Solution
À l'interface entre le matériau ferromagnétique et l'air, les lignes de champ sont **perpendiculaires à la surface** du fer. Les conditions de passage (en l'absence de courant surfacique) sont la continuité de la composante normale de $\vec{B}$ et celle de la composante tangentielle de $\vec{H}$. Comme $\vec{H} = \vec{0}$ dans le fer ($\mu_r = \infty$), on a $H_{t,\text{air}} = 0$ à l'interface : dans l'air, $\vec{H}$ (donc $\vec{B} = \mu_0\vec{H}$) est normal à la surface, ce qui est compatible avec la continuité de $B_n$.

### Q5
#### Solution
Le circuit magnétique à très haute perméabilité canalise les lignes de champ (fig. 4) : il n'y a pas de fuite et le flux se conserve le long du circuit magnétique. Le flux $\phi_0$ (orienté par $\vec{u}_x$) à travers la section du noyau $S = \pi a^2$ traverse aussi la section de l'aimant $S_a$ et la surface cylindrique de rayon $R_b$ et de hauteur $\ell_e$ dans l'entrefer :

$$
\phi_0 = B_a S_a
$$

$$
\phi_0 = 2\pi R_b \ell_e B_e
$$

(dans l'entrefer, $e \ll R_b$ donc la composante radiale $B_e$ s'écarte très peu de sa valeur au niveau de la bobine). La relation (2) est :

$$
\boxed{B_a S_a = 2\pi R_b \ell_e B_e}
$$

### Q6
#### Solution
Théorème d'Ampère appliqué au contour (L) (fig. 2) orienté suivant une ligne de champ, sans courant enlacé ($i = 0$ dans cette partie) et avec $\vec{H} = \vec{0}$ dans le fer : seules comptent la traversée de l'aimant (longueur $\ell_a$, champ $H_a\vec{u}_x$) et la traversée radiale de l'entrefer (longueur $e$, champ $H_e\vec{u}_r$). La relation (3) est :

$$
\boxed{H_a\ell_a + H_e e = 0}
$$

### Q7
#### Solution
Dans l'air de l'entrefer, $B_e = \mu_0 H_e$. Des relations (2) et (3) :

$$
H_a = -\frac{B_e}{\mu_0}\frac{e}{\ell_a} = -\frac{B_a S_a e}{2\pi R_b\ell_e\mu_0\ell_a}
$$

En reportant dans la relation (1), $B_a = \mu_0(H_a - M_1)$ :

$$
B_a\left(1 + \frac{S_a e}{2\pi R_b\ell_e\ell_a}\right) = -\mu_0 M_1
$$

$$
\boxed{B_a = -\frac{\mu_0 M_1}{1 + \dfrac{S_a e}{2\pi R_b\ell_e\ell_a}}}
$$

Application numérique : $S_a = \pi(\rho'^2 - \rho^2) = 2{,}7\pi\times10^{-3}\ \text{m}^2$ ;

$$
\frac{S_a e}{2\pi R_b\ell_e\ell_a} = \frac{(\rho'^2-\rho^2)e}{2R_b\ell_e\ell_a} = \frac{2{,}7\times10^{-3}\times3\times10^{-3}}{2\times2\times10^{-2}\times6\times10^{-3}\times2\times10^{-2}} = 1{,}69
$$

et $\mu_0 M_1 = 16\pi\times10^{-2} \approx 0{,}50$ T (avec $16\pi \simeq 50$). Donc :

$$
\boxed{B_a \approx -0{,}19\ \text{T}}
$$

### Q8
#### Solution
D'après la relation (2) :

$$
B_e = \frac{B_a S_a}{2\pi R_b\ell_e} = B_a\,\frac{\rho'^2-\rho^2}{2R_b\ell_e} = 11{,}25\,B_a
$$

$$
\boxed{B_e \approx -2{,}1\ \text{T}}
$$

### Q9
#### Solution
Au point de fonctionnement nominal ($M = -M_1$), la relation (3) donne $H_a = -H_e e/\ell_a$, positif puisque $B_e < 0$ (car $H_e = B_e/\mu_0$). Sur le cycle idéalisé, l'état $M = -M_1$ exige $H_a < H_1$ (l'aimant n'a pas basculé au-delà du champ coercitif). La condition est donc :

$$
\boxed{H_1 > |H_a| = \frac{|B_e|\,e}{\mu_0\ell_a} \approx \frac{2{,}1\times3\times10^{-3}}{4\pi\times10^{-7}\times2\times10^{-2}} \approx 2{,}5\times10^{5}\ \text{A}\cdot\text{m}^{-1}}
$$

### Q10
#### Solution
Avec le courant $i$ dans la bobine, le théorème d'Ampère sur le contour (L) donne $H_a\ell_a + H_e e = Ni$. La fluctuation du champ dans l'entrefer due au courant est donc $\Delta B_e = \mu_0\Delta H_e = \mu_0 Ni/e$, soit une fluctuation relative :

$$
\frac{\Delta B_e}{|B_e|} = \frac{\mu_0 N i}{e|B_e|} \leq \frac{4\pi\times10^{-7}\times50\times1}{3\times10^{-3}\times2{,}1} \approx 10^{-2}
$$

Pour $|i| \leq 1$ A, le champ dans l'entrefer ne fluctue que d'environ **1 %** autour de sa valeur nominale : on pourra le considérer comme constant lorsque la bobine est alimentée.

## Partie II — Équations mécanique et électrique dans le cadre d'un modèle linéaire

### Q11
#### Solution
La force élémentaire de Laplace s'exerçant sur un conducteur filiforme parcouru par un courant d'intensité $i$ est $d\vec{F} = i\,d\vec{\ell}\wedge\vec{B}$ ; pour un conducteur de longueur $\ell$ placé dans un champ uniforme : $\vec{F} = i\vec{\ell}\wedge\vec{B}$. Sur une spire circulaire ($d\vec{\ell} = R_b\,d\theta\,\vec{u}_\theta$, $\vec{B} = B_e\vec{u}_r$) :

$$
\vec{F}_{\text{spire}} = i\int_0^{2\pi} R_b\,d\theta\,\vec{u}_\theta\wedge B_e\vec{u}_r = -2\pi R_b B_e\,i\,\vec{u}_x
$$

Pour les $N$ spires, avec $\ell = 2\pi N R_b$ :

$$
\boxed{\vec{F}_L = -\ell B_e\,i\,\vec{u}_x}
$$

### Q12
#### Solution
Loi de la résultante dynamique appliquée à l'équipage mobile, projetée sur $\vec{u}_x$ (le poids est supposé orthogonal à $\vec{u}_x$) : $m\ddot{x} = -Kx - h\dot{x} - \ell B_e i$. L'équation (4) est :

$$
\boxed{m\ddot{x} + h\dot{x} + Kx = -\ell B_e i}
$$

### Q13
#### Solution
Lorsque l'équipage se déplace, les spires de la bobine coupent les lignes de champ de l'entrefer : le flux magnétique à travers le circuit varie au cours du mouvement, donc d'après la loi de Faraday il apparaît une f.e.m. induite $e = -d\Phi/dt$ (équivalent : la force de Lorentz $q\vec{v}\wedge\vec{B}$ sur les porteurs, avec $\vec{v} = \dot{x}\vec{u}_x$, crée un champ électromoteur le long du fil).

### Q14
#### Solution
Bilan d'énergie du haut-parleur entre $t$ et $t+dt$, à température constante : l'énergie électrique reçue par le système, nette des pertes Joule dans $R$ (évacuées sous forme de chaleur pour maintenir $T$ constante), est $\delta W_{em} = -e\,i\,dt$ ; elle est convertie en travail de la force de Laplace $\delta W_L = F_L\dot{x}\,dt$ et stockée sous forme électromagnétique $dE_{em}$. D'où la relation (5) :

$$
\delta W_{em} = \delta W_L + dE_{em}
$$

### Q15
#### Solution
Avec $E_{em} \simeq \frac{1}{2}Li^2 + E_{em0}$, on a $dE_{em} = Li\,di$, et $\delta W_L = -\ell B_e i\dot{x}\,dt$. La relation (5) donne :

$$
-ei\,dt = -\ell B_e i\dot{x}\,dt + Li\,di
$$

$$
\boxed{e = \ell B_e\dot{x} - L\frac{di}{dt}}
$$

La loi d'Ohm généralisée $u = Ri - e$ donne l'équation électrique (6) :

$$
\boxed{u = Ri + L\frac{di}{dt} - \ell B_e\dot{x}}
$$

En régime sinusoïdal forcé de pulsation $\omega$ (représentations complexes soulignées) :

$$
\boxed{(K - m\omega^2 + jh\omega)\underline{x} = -\ell B_e\,\underline{i}} \qquad (4')
$$

$$
\boxed{\underline{u} = (R + jL\omega)\underline{i} - j\omega\ell B_e\,\underline{x}} \qquad (6')
$$

### Q16
#### Solution
En éliminant $\underline{x}$ entre (4′) et (6′) :

$$
\underline{u} = \left(R + jL\omega + \frac{j\omega(\ell B_e)^2}{K - m\omega^2 + jh\omega}\right)\underline{i}
$$

L'impédance motionnelle $Z_m = \dfrac{j\omega(\ell B_e)^2}{K-m\omega^2+jh\omega} = \dfrac{(\ell B_e)^2}{h + j(m\omega - K/\omega)}$ est celle d'un circuit RLC parallèle ($R_m = (\ell B_e)^2/h$, $L_m = (\ell B_e)^2/K$, $C_m = m/(\ell B_e)^2$) ; son module est maximal à la résonance $\omega_0 = 1/\sqrt{L_mC_m} = \sqrt{K/m}$, où $Z_m = R_m = (\ell B_e)^2/h \approx 25\ \Omega$. Comme $R_m \gg R = 10{,}4\ \Omega$ et $L\omega_0 \ll R_m$, $|Z| \approx R + |Z_m|$ est maximale en $\omega_0$. Avec $K/m = 2\times10^5\ \text{s}^{-2}$ et $\sqrt{K/m} \approx 450\ \text{rad/s}$ :

$$
\boxed{f_0 = \frac{1}{2\pi}\sqrt{\frac{K}{m}} \approx 71\ \text{Hz}}
$$

## Partie III — Influence du rayonnement du haut-parleur

**III.A — Champ rayonné par une sphère pulsante**

### Q17
#### Solution
Hypothèses de l'acoustique linéaire : perturbations de petite amplitude ($p \ll p_0$, $\rho' \ll \rho_0$, $v \ll c$), fluide non visqueux, transformations isentropiques, air assimilé à un gaz parfait au repos ($p_0$, $\rho_0$), gravité négligée. Les équations linéarisées sont : continuité $\partial\rho'/\partial t + \rho_0\,\mathrm{div}\,\vec{v} = 0$ ; Euler $\rho_0\partial\vec{v}/\partial t = -\mathrm{grad}\,p$ ; isentropie $p = \rho'/(\rho_0\chi_s)$. En dérivant la continuité par rapport au temps et en prenant la divergence d'Euler :

$$
\frac{\partial^2\rho'}{\partial t^2} = \Delta p
$$

$$
\rho_0\chi_s\frac{\partial^2 p}{\partial t^2} = \Delta p
$$

L'équation de d'Alembert s'écrit donc :

$$
\boxed{\Delta p - A\frac{\partial^2 p}{\partial t^2} = 0 \quad\text{avec}\quad A = \rho_0\chi_s}
$$

et la célérité des ondes acoustiques est :

$$
\boxed{c = \frac{1}{\sqrt{\rho_0\chi_s}}}
$$

### Q18
#### Solution
Pour un gaz parfait, $\chi_s = 1/(\gamma p_0)$ et $c = \sqrt{\gamma p_0/\rho_0} = \sqrt{\gamma R T_0/M}$ :

$$
c = \sqrt{\frac{1{,}4\times8{,}3\times300}{29\times10^{-3}}} \approx 3{,}5\times10^{2}\ \text{m/s}
$$

$$
\boxed{\lambda = \frac{c}{f} = \frac{347}{200} \approx 1{,}73\ \text{m}}
$$

### Q19
#### Solution
Pour $p = \dfrac{A_1}{r}e^{j[\omega t - k(r-R_0)]}$, le laplacien radial donne $\Delta p = \dfrac{1}{r}\dfrac{\partial^2(rp)}{\partial r^2} = -k^2 p$, et $\partial^2 p/\partial t^2 = -\omega^2 p$. L'équation de d'Alembert impose :

$$
\boxed{k = \frac{\omega}{c}}
$$

(onde sortante).

### Q20
#### Solution
L'équation d'Euler linéarisée, radiale, en représentation complexe : $j\omega\rho_0\underline{v} = -\partial\underline{p}/\partial r$. Avec $\underline{p} = \dfrac{A_1}{r}e^{j[\omega t-k(r-R_0)]}$, on a $\partial\underline{p}/\partial r = -(jk + 1/r)\underline{p}$. La relation (7) est :

$$
\boxed{j\omega\rho_0\underline{v} = \left(jk + \frac{1}{r}\right)\underline{p}}
$$

soit $\underline{v} = \dfrac{\underline{p}}{\rho_0 c}\left(1 - \dfrac{j}{kr}\right)$. L'impédance acoustique :

$$
Z_a = \frac{\underline{p}}{\underline{v}} = \frac{\rho_0 c}{1 - j/(kr)}
$$

Elle est réelle, égale à $\rho_0 c$, en champ lointain ($kr \gg 1$, comportement d'onde plane) ; en champ proche ($kr \ll 1$), $Z_a \approx j\omega\rho_0 r$, purement imaginaire (charge inertielle).

### Q21
#### Solution
Continuité de la vitesse en $r = R_0$ : $\underline{v}(R_0) = \dfrac{Q_0}{4\pi R_0^2}$, et $\underline{p}(R_0) = A_1/R_0$. Avec (7) :

$$
\frac{Q_0}{4\pi R_0^2} = \frac{A_1}{R_0\rho_0 c}\left(1 - \frac{j}{kR_0}\right)
$$

$$
\boxed{A_1 = \frac{\rho_0 c Q_0}{4\pi R_0\left(1 - \dfrac{j}{kR_0}\right)} = \frac{\rho_0\omega Q_0}{4\pi(kR_0 - j)}}
$$

d'où $\underline{p}(r,t) = \dfrac{A_1}{r}e^{j[\omega t - k(r-R_0)]}$. Pour un monopôle ($R_0 \ll \lambda$, soit $kR_0 \ll 1$) : $A_1 \approx \dfrac{j\omega\rho_0 Q_0}{4\pi}$, donc :

$$
\boxed{p(r,t) = \frac{j\omega\rho_0 Q_0}{4\pi r}\,e^{j(\omega t - kr)}}
$$

### Q22
#### Solution
D'après (7) avec le champ du monopôle :

$$
\underline{v} = \frac{\underline{p}}{\rho_0 c}\left(1-\frac{j}{kr}\right) = \frac{Q_0}{4\pi r^2}(1+jkr)\,e^{j(\omega t-kr)}
$$

On vérifie que $\vec{v} = -\mathrm{grad}\,\Phi$ avec :

$$
\boxed{\Phi(r,t) = \frac{Q_0}{4\pi r}\,e^{j(\omega t-kr)}}
$$

car $-\partial\Phi/\partial r = \dfrac{Q_0}{4\pi r^2}(1+jkr)e^{j(\omega t-kr)}$.

**III.B — Champ rayonné par un disque de rayon $R_d$ encastré dans un plan rigide infini**

### Q23
#### Solution
Le monopôle est une source ponctuelle à symétrie sphérique : sa pression ne dépend que de $r$, le rayonnement est isotrope. Le disque encastré est la superposition de monopôles élémentaires $dQ_0 = V\,dS$ répartis sur la surface : en un point $M$, les termes $e^{-jkr'}$ des différentes sources n'ont pas la même phase (les $r'$ dépendent de $\theta$), d'où des interférences selon $\theta$ : l'amplitude est modulée par le facteur de directivité $D(\theta)$ ($D = 2J_1(u)/u$, $u = kR_d\sin\theta$). La source est directive dès que $R_d$ n'est pas négligeable devant $\lambda$.

### Q24
#### Solution
À $f = 200$ Hz, $k = 2\pi f/c \approx 3{,}6\ \text{m}^{-1}$, donc $u \leq kR_d = 3{,}6\times0{,}10 = 0{,}36 \ll 1$ (le premier zéro de $J_1$ est à $u \approx 3{,}83$). Pour $u \ll 1$, $D(u) \approx 1 - u^2/8$ :

$$
|D-1| \leq \frac{(0{,}36)^2}{8} \approx 1{,}6\times10^{-2}
$$

Le disque est donc **très peu directif** à 200 Hz.

### Q25
#### Solution
La force de rayonnement $\underline{F}_{ra} = -Z_{ra}\underline{v}$ avec $Z_{ra} = \rho_0 c S_d(r_{ra} + jx_{ra})$ s'ajoute à (4′). En écrivant $\underline{v} = j\omega\underline{x}$, elle fait apparaître dans l'équation mécanique un terme de masse et un terme de frottement supplémentaires :

$$
m_{ra} = \frac{\rho_0 c S_d\,x_{ra}}{\omega} \qquad h_{ra}(\omega) = \rho_0 c S_d\,r_{ra}
$$

Avec $r_{ra} \simeq \alpha^2/2$ et $x_{ra} \simeq 8\alpha/(3\pi)$, $\alpha = kR_d$, et $\rho_0 = 1{,}2\ \text{kg}\cdot\text{m}^{-3}$ :

$$
m_{ra} = \frac{8}{3\pi}\rho_0 S_d R_d = \frac{8}{3}\rho_0 R_d^3 \approx 3{,}2\times10^{-3}\ \text{kg}
$$

$$
h_{ra}(\omega) = \frac{\pi}{2}\rho_0 c\,k^2R_d^4 = \frac{\pi\rho_0\omega^2R_d^4}{2c}
$$

(par exemple $h_{ra}(200\ \text{Hz}) \approx 0{,}86\ \text{N}\cdot\text{s}\cdot\text{m}^{-1}$). $m_{ra}$ est indépendante de $\omega$ ; $h_{ra}$ croît comme $\omega^2$. Dans le régime considéré ($\alpha < 0{,}5$, soit $f \lesssim f_2 \approx 280$ Hz), $m_{ra}/m \approx 5\ \%$ et $h_{ra}$ reste faible devant $h = 7\ \text{N}\cdot\text{s}\cdot\text{m}^{-1}$ aux fréquences utiles : **l'influence du rayonnement sur (4′) est faible**.

**III.C — Puissance rayonnée par un haut-parleur en enceinte close**

### Q26
#### Solution
$$
V(x) = V_0 - S_d x
$$

Compression isentropique du gaz parfait : $(p_0 + p_i)V^\gamma = p_0 V_0^\gamma$, linéarisée au premier ordre :

$$
\boxed{p_i = \gamma p_0\frac{S_d x}{V_0}}
$$

La surpression exerce sur la membrane (qui se déplace vers l'intérieur de l'enceinte pour $x > 0$) :

$$
\boxed{\vec{F}_i = -p_i S_d\,\vec{u}_x = -\frac{\gamma p_0 S_d^2}{V_0}\,x\,\vec{u}_x}
$$

### Q27
#### Solution
$\vec{F}_i$ a la forme d'une force de rappel : sa prise en compte dans (4′) revient à remplacer $K$ par $K_1 = K + K_i$ avec :

$$
K_i = \frac{\gamma p_0 S_d^2}{V_0}
$$

Application numérique ($S_d = \pi R_d^2 = 0{,}01\pi\ \text{m}^2$, $\pi^2 \approx 10$) :

$$
\boxed{K_i = \frac{1{,}4\times10^{5}\times10^{-4}\pi^2}{0{,}05} \approx 2{,}8\times10^{3}\ \text{N}\cdot\text{m}^{-1}}
$$

La courbe $|Z|(f)$ de la figure 6 conserve son allure, mais son maximum est déplacé vers les fréquences plus élevées :

$$
\boxed{f_1 = \frac{1}{2\pi}\sqrt{\frac{K+K_i}{m}} = \frac{1}{2\pi}\sqrt{\frac{14{,}4\times10^{3}}{58\times10^{-3}}} \approx 79\ \text{Hz}}
$$

### Q28
#### Solution
La figure 9 suggère de placer la transition à $\alpha_2 \approx 0{,}5$ (limite du développement limité indiquée en Q25) :

$$
f_2 = \frac{c\,\alpha_2}{2\pi R_d} = \frac{347\times0{,}5}{2\pi\times0{,}10}
$$

$$
\boxed{f_2 \approx 2{,}8\times10^{2}\ \text{Hz}}
$$

### Q29
#### Solution
$R + jL\omega \approx R$ dès que $L\omega \ll R$, soit :

$$
f \ll \frac{R}{2\pi L} = \frac{10{,}4}{2\pi\times10^{-3}} \approx 1{,}7\times10^{3}\ \text{Hz}
$$

L'impédance électrique de la bobine est assimilable à sa résistance pour $f \ll 1{,}7$ kHz (en pratique à quelques centaines de hertz).

### Q30
#### Solution
Avec $Z \approx R$ et $K_1 = K + K_i$ : $\underline{u} = R\underline{i} - j\omega\ell B_e\underline{x}$ et $(K_1 - m\omega^2 + jh\omega)\underline{x} = -\ell B_e\underline{i}$. En éliminant $\underline{i}$ et $\underline{x} = \underline{v}/(j\omega)$ :

$$
\boxed{\underline{v} = \frac{-j\omega\ell B_e\,\underline{u}}{R(K_1 - m\omega^2 + jh\omega) + j\omega(\ell B_e)^2}}
$$

### Q31
#### Solution
$$
|\underline{v}|^2 = \frac{\omega^2(\ell B_e)^2|\underline{u}|^2}{R^2(K_1-m\omega^2)^2 + \omega^2(Rh+(\ell B_e)^2)^2}
$$

- à basse fréquence ($\omega \ll \omega_1 = \sqrt{K_1/m}$) : $|\underline{v}|^2 \propto \omega^2$, pente **+20 dB/décade** ;
- au-delà de $f_1 = \dfrac{1}{2\pi}\sqrt{\dfrac{K_1}{m}} \approx 79$ Hz : $|\underline{v}|^2 \propto 1/\omega^2$, pente **−20 dB/décade** ;
- fréquence de coupure : $f_1 \approx 79$ Hz.

Pour $r_{ra}$ : $r_{ra} \simeq \alpha^2/2 \propto \omega^2$ pour $f < f_2$ (pente **+20 dB/décade**), constante pour $f > f_2$ (pente **0**) ; fréquence de coupure $f_2 \approx 280$ Hz.

### Q32
#### Solution
$P_{ra} = \dfrac{1}{2}\rho_0 c S_d r_{ra}|\underline{v}|^2$, donc $10\log P_{ra} = 10\log r_{ra} + 10\log|\underline{v}|^2 + \text{constante}$. Les pentes asymptotiques de $10\log P_{ra}$ en fonction de $\log f$ sont :

- $f < f_1$ : $+20 + 20 = \mathbf{+40}$ dB/décade ;
- $f_1 < f < f_2$ : $-20 + 20 = \mathbf{0}$ dB/décade (plateau) ;
- $f > f_2$ : $-20 + 0 = \mathbf{-20}$ dB/décade.

Les fréquences de coupure sont $f_1 \approx 79$ Hz et $f_2 \approx 280$ Hz. Le haut-parleur fonctionne correctement (puissance rayonnée plate) dans la bande passante :

$$
\boxed{f \in [f_1,\, f_2] \approx [80\ \text{Hz},\ 280\ \text{Hz}]}
$$

## Bilan

- **Partie I** : $\vec{B} = \mu_0(\vec{H}+\vec{M})$ ; $\vec{H} = \vec{0}$ dans un matériau de $\mu_r = \infty$, d'où des lignes de champ normales au fer ; conservation du flux et théorème d'Ampère sur le circuit magnétique donnent $B_a \approx -0{,}19$ T et $B_e \approx -2{,}1$ T ; condition $H_1 > 2{,}5\times10^{5}$ A·m⁻¹ ; la fluctuation du champ due au courant ($N = 50$, $|i| \leq 1$ A) est d'environ 1 %.
- **Partie II** : force de Laplace $\vec{F}_L = -\ell B_e i\,\vec{u}_x$ ; équations (4) $m\ddot{x}+h\dot{x}+Kx = -\ell B_e i$ et (6) $u = Ri + L\frac{di}{dt} - \ell B_e\dot{x}$ ; impédance motionnelle (RLC parallèle) et résonance $f_0 = \frac{1}{2\pi}\sqrt{K/m} \approx 71$ Hz.
- **Partie III** : acoustique linéaire ($\Delta p - \rho_0\chi_s\ddot{p} = 0$, $c = 1/\sqrt{\rho_0\chi_s} \approx 347$ m/s, $\lambda \approx 1{,}73$ m à 200 Hz) ; monopôle $p = \frac{j\omega\rho_0 Q_0}{4\pi r}e^{j(\omega t-kr)}$ ; disque très peu directif à 200 Hz ($kR_d \approx 0{,}36$) ; masse et frottement de rayonnement ajoutés ($m_{ra} \approx 3{,}2$ g, $h_{ra} \propto \omega^2$) ; enceinte close ($K_i \approx 2{,}8\times10^{3}$ N·m⁻¹, $f_1 \approx 79$ Hz) ; diagramme de $P_{ra}$ : +40 dB/déc, plateau, −20 dB/déc, bande passante $\approx [80, 280]$ Hz.
- **Limites** : figures du sujet non OCRisées ; Q28 (choix de $f_2$ sur la figure 9) traitée à partir de la limite $\alpha < 0{,}5$ énoncée en Q25 ; la valeur $\rho_0 = 1{,}2\ \text{kg}\cdot\text{m}^{-3}$ est restituée car la ligne de données est partiellement illisible dans l'extraction textuelle (voir revue).
