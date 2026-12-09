# CCINP PC — Physique 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de Physique du concours CCINP, filière PC, session 2015 (durée 4 h, calculatrice autorisée). Le sujet comporte **trois problèmes indépendants** et **37 questions** :

- **Problème A (Q1–Q16)** : thermohydraulique du combustible nucléaire d'un REP — conduction dans une plaque de combustible (équation de la chaleur, profils de température), solide composite à deux matériaux, puis pertes de charge dans le canal de refroidissement (conservation locale de la masse, bilan d'enthalpie, bilan de quantité de mouvement, nombre de Reynolds et frottement) ;
- **Problème B (Q17–Q21)** : lunette astronomique — réglage afocal, grossissement, pupille de sortie, champ de pleine lumière, aberration chromatique ;
- **Problème C (Q22–Q37)** : récupération d'énergie vibratoire ambiante — oscillateur masse-ressort résonant (fonction de transfert, facteur de qualité), transduction électrostatique (théorème de Gauss, condensateur plan, cycle de récupération) puis électromagnétique (loi de Faraday).

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les schémas (figures 1 à 16) sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée, la limite étant signalée dans la revue.

## Problème A — Thermohydraulique du combustible nucléaire d'un REP

### Q1 (A.1.1)
#### Solution
Volume de combustible : $V = 2e \cdot l \cdot H = 4{,}0\times10^{-3} \times 7{,}5\times10^{-2} \times 1{,}0 = 3{,}00\times10^{-4}\ \text{m}^3 = 300\ \text{cm}^3$.

$$P_{th} = \phi_v \cdot V$$

$$P_{th} = 500\ \text{W·cm}^{-3} \times 300\ \text{cm}^3 = 1{,}5\times10^{5}\ \text{W}$$

$$\boxed{P_{th} = 150\ \text{kW}}$$

### Q2 (A.1.2)
#### Solution
En régime permanent, la conduction étant unidirectionnelle selon $x$, l'équation de la chaleur se réduit à :

$$\lambda\frac{d^2T}{dx^2} + \phi_v = 0$$

Deux intégrations, avec $T(-e) = T_1$ et $T(e) = T_2$, donnent :

$$T(x) = -\frac{\phi_v}{2\lambda}x^2 + \frac{T_2-T_1}{2e}x + \frac{T_1+T_2}{2} + \frac{\phi_v e^2}{2\lambda}$$

Le maximum est atteint pour $dT/dx = 0$ :

$$x_{max} = \frac{\lambda(T_2-T_1)}{2e\phi_v}$$

$$T_{max} = T(x_{max}) = \frac{T_1+T_2}{2} + \frac{\phi_v e^2}{2\lambda} + \frac{\lambda(T_2-T_1)^2}{8e^2\phi_v}$$

En inversant l'expression de $x_{max}$ :

$$\boxed{\lambda = \frac{2e\phi_v\,x_{max}}{T_2-T_1}}$$

### Q3 (A.1.3)
#### Solution
$T_1 = T_2 = 540$ K : par symétrie, $x_{max} = 0$. Avec $\phi_v = 500\ \text{W·cm}^{-3} = 5{,}0\times10^{8}\ \text{W·m}^{-3}$ et $e = 2{,}0\times10^{-3}$ m :

$$\Delta T = \frac{\phi_v e^2}{2\lambda} = \frac{5{,}0\times10^{8}\times(2{,}0\times10^{-3})^2}{2\times3{,}65} = \frac{2000}{7{,}30} \approx 274\ \text{K}$$

$$T(x) = 540 + \frac{\phi_v}{2\lambda}(e^2 - x^2)$$

$$\boxed{x_{max} = 0}$$

$$\boxed{T_{max} = 540 + 274 \approx 814\ \text{K}}$$

**Profil** : parabole symétrique, $T(\pm e) = 540$ K, sommet $T_{max} \approx 814$ K en $x = 0$.

### Q4 (A.1.4)
#### Solution
$T_1 = 580$ K, $T_2 = 540$ K :

$$x_{max} = \frac{3{,}65\times(540-580)}{2\times2{,}0\times10^{-3}\times5{,}0\times10^{8}} = -7{,}3\times10^{-5}\ \text{m}$$

$$T_{max} = \frac{580+540}{2} + 274 + \frac{3{,}65\times(540-580)^2}{8\times(2{,}0\times10^{-3})^2\times5{,}0\times10^{8}}$$

$$\boxed{x_{max} \approx -73\ \mu\text{m}}$$

$$\boxed{T_{max} \approx 834\ \text{K}}$$

**Profil** : parabole inclinée, $T(-e) = 580$ K, $T(+e) = 540$ K, maximum $\approx 834$ K situé à 73 µm du côté du fluide le plus chaud ($x < 0$).

### Q5 (A.2.1)
#### Solution
En régime permanent et sans source dans les deux solides, la conservation de l'énergie impose un flux thermique uniforme : $q = -\lambda\,dT/dx = \text{cste}$. Les profils sont donc **linéaires par morceaux**, **continus** en $x = e_1$ (pas de résistance de contact), avec le rapport des pentes :

$$\frac{(dT/dx)_B}{(dT/dx)_A} = \frac{\lambda_A}{\lambda_B}$$

- profil rectiligne (pente unique) : possible **seulement si** $\lambda_A = \lambda_B$ ;
- profils brisés continus en $e_1$ : **possibles**, la pente étant la plus forte dans le solide le moins conducteur (plus raide dans A si $\lambda_A < \lambda_B$, dans B si $\lambda_B < \lambda_A$) ;
- profil présentant un **saut de température** en $e_1$ : **impossible** (il faudrait une résistance de contact ou une source surfacique).

Sens du vecteur densité de flux : du côté chaud vers le côté froid ($+x$ si $T_0 > T_2$, $-x$ sinon), avec :

$$q = \frac{T_0-T_2}{\dfrac{e_1}{\lambda_A}+\dfrac{e_2}{\lambda_B}}$$

Température à l'interface (continuité du flux) :

$$\boxed{T(e_1) = T_0 - q\,\frac{e_1}{\lambda_A} = \frac{T_0\,\dfrac{e_2}{\lambda_B} + T_2\,\dfrac{e_1}{\lambda_A}}{\dfrac{e_1}{\lambda_A}+\dfrac{e_2}{\lambda_B}}}$$

(La figure 3 étant une image, les quatre profils y sont classés par ce critère de pente ; limite signalée dans la revue.)

### Q6 (A.2.2)
#### Solution
À cote $z$ fixée, le profil radial est : **parabolique dans l'UO2** (source $\phi_v$, maximum sur le plan médian), **linéaire dans la gaine** (pas de source), continu à l'interface combustible-gaine, la température de paroi étant celle du fluide à la cote $z$. Comme l'eau s'échauffe en montant dans le canal, tout le profil est **translaté vers le haut quand $z$ augmente**, l'amplitude $(T_{max} - T_{paroi})$ restant constante (source uniforme).

Schéma (texte) : courbes $T(r)$ en $z=0$ et $z=H$ identiques à une translation verticale près ; parabole dans le combustible, segments de droite dans les deux gaines.

### Q7 (A.3.1)
#### Solution
Conservation locale de la masse :

$$\frac{\partial\rho}{\partial t} + \overrightarrow{\mathrm{div}}(\rho\vec{v}) = 0$$

En écoulement unidirectionnel selon $z$ :

$$\frac{\partial\rho}{\partial t} + \frac{\partial(\rho v)}{\partial z} = 0$$

En régime permanent, $\partial\rho/\partial t = 0$, donc $\partial(\rho v)/\partial z = 0$ : $\rho(z)v(z)$ est indépendant de $z$, et par suite :

$$\boxed{G = \rho(z)\,v(z) \ \text{indépendant de } z}$$

$$\boxed{D_m = \rho(z)\,S\,v(z) \ \text{indépendant de } z}$$

### Q8 (A.3.2)
#### Solution
Premier principe pour un système ouvert en régime permanent, appliqué au volume fixe $dV = S\,dz$ (pas de pièce mobile ; variations d'énergie cinétique et de potentiel négligées) :

$$D_m\bigl[h(z+dz) - h(z)\bigr] = \phi_L\,dz$$

$$\boxed{D_m\,\frac{dh}{dz} = \phi_L}$$

### Q9 (A.3.3)
#### Solution
Bilan enthalpique sur toute la conduite ($H = 1{,}0$ m, $\phi_L = 150$ kW·m$^{-1}$, $D_m = 1$ kg·s$^{-1}$) :

$$h_s = h_e + \frac{\phi_L H}{D_m} = 872 + \frac{150\times1{,}0}{1{,}0} = 1022\ \text{kJ·kg}^{-1}$$

À 6,89 MPa, l'enthalpie du liquide saturé vaut $h' = 1260$ kJ·kg$^{-1}$ ($T_{sat} = 558$ K). Comme $h_s < h'$ :

$$\boxed{h_s \approx 1{,}02\ \text{MJ·kg}^{-1} < h' = 1{,}26\ \text{MJ·kg}^{-1}}$$

$$\boxed{T_s < T_{sat} = 558\ \text{K}}$$

**L'écoulement reste monophasé liquide.** On retient $\rho_s = 806$ kg·m$^{-3}$ en sortie.

### Q10 (A.3.4)
#### Solution
Bilan de quantité de mouvement sur le volume fixe $dV$, projeté sur $z$, en régime permanent (la masse volumique est constante au cours du temps) :

$$\frac{dP}{dz} = -\frac{d(\rho v^2)}{dz} - \rho g - \frac{f\,G^2}{2D_H\,\rho}$$

- 1er terme : perte de charge par **accélération** (variation convective de la quantité de mouvement) ;
- 2e terme : perte par **gravité** (poids de la tranche de fluide) ;
- 3e terme : perte par **frottement** visqueux.

En intégrant de $0$ à $H$ :

$$\Delta P_{acc} = \int_0^H \frac{d(\rho v^2)}{dz}\,dz = \rho_s v_s^2 - \rho_e v_e^2$$

$$\Delta P_{grav} = \int_0^H \rho g\,dz = \bar{\rho}\,g\,H$$

### Q11 (A.3.5.a)
#### Solution
En intégrant le bilan de Q10 entre l'entrée ($z_e = 0$, pression $P_e$) et la sortie ($z_s = H$, pression $P_s$) :

$$\boxed{\Delta P = P_s - P_e = -(\Delta P_{acc} + \Delta P_{grav} + \Delta P_{frott})}$$

avec

$$\Delta P_{frott} = \int_0^H \frac{f\,G^2}{2D_H\,\rho(z)}\,dz$$

### Q12 (A.3.5.b)
#### Solution
$S = l\cdot d = 7{,}5\times10^{-2}\times5{,}0\times10^{-3} = 3{,}75\times10^{-4}\ \text{m}^2$. Avec $D_m = 1$ kg·s$^{-1}$ :

$$G = \frac{D_m}{S} = \frac{1}{3{,}75\times10^{-4}} \approx 2{,}67\times10^{3}\ \text{kg·m}^{-2}\text{·s}^{-1}$$

$$\Delta P_{acc} = G^2\left(\frac{1}{\rho_s}-\frac{1}{\rho_e}\right) = (2{,}67\times10^{3})^2\left(\frac{1}{806}-\frac{1}{858}\right)$$

$$\boxed{\Delta P_{acc} \approx 5{,}3\times10^{2}\ \text{Pa} \approx 0{,}53\ \text{kPa}}$$

### Q13 (A.3.5.c)
#### Solution
$$\bar{\rho} = \frac{\rho_e+\rho_s}{2} = \frac{858+806}{2} = 832\ \text{kg·m}^{-3}$$

$$\Delta P_{grav} = \bar{\rho}\,g\,H = 832\times9{,}81\times1{,}0$$

$$\boxed{\Delta P_{grav} \approx 8{,}16\times10^{3}\ \text{Pa} \approx 8{,}2\ \text{kPa}}$$

### Q14 (A.3.5.d)
#### Solution
Périmètre mouillé $P_M = 2l$, donc le diamètre hydraulique vaut :

$$D_H = \frac{4S}{P_M} = \frac{4ld}{2l} = 2d = 1{,}0\times10^{-2}\ \text{m}$$

$$Re = \frac{\rho v D_H}{\mu} = \frac{G\,D_H}{\mu} = \frac{2{,}67\times10^{3}\times1{,}0\times10^{-2}}{1{,}35\times10^{-4}} \approx 1{,}98\times10^{5}$$

$Re > 2500$ : régime turbulent, relation de Blasius :

$$f = 0{,}316\,Re^{-1/4} = 0{,}316\times(1{,}98\times10^{5})^{-1/4}$$

$$\boxed{Re \approx 2{,}0\times10^{5}}$$

$$\boxed{f \approx 1{,}5\times10^{-2}}$$

### Q15 (A.3.5.e)
#### Solution
Vitesse moyenne $\bar{v} = G/\bar{\rho} \approx 3{,}2$ m·s$^{-1}$, puis :

$$\Delta P_{frott} = f\,\frac{H}{D_H}\,\frac{\bar{\rho}\bar{v}^2}{2} = \frac{f\,G^2 H}{2D_H\bar{\rho}} \approx \frac{1{,}5\times10^{-2}\times(2{,}67\times10^{3})^2\times1{,}0}{2\times1{,}0\times10^{-2}\times832} \approx 6{,}4\times10^{3}\ \text{Pa}$$

Bilan : $\Delta P_{acc} \approx 0{,}53$ kPa, $\Delta P_{grav} \approx 8{,}2$ kPa, $\Delta P_{frott} \approx 6{,}4$ kPa, donc :

$$\boxed{\Delta P_t = P_e - P_s \approx 15{,}1\ \text{kPa}}$$

Puissance hydraulique associée : $(D_m/\bar{\rho})\Delta P_t \approx 15100/832 \approx 18{,}2$ W, cohérente avec $W_{pompe} = 18$ W : **la pompe compense exactement les pertes de charge du canal**. Surtout, $\Delta P_t \approx 15$ kPa $\ll 6{,}89$ MPa (environ 0,2 %) : l'hypothèse de pression constante faite en A.3.1–A.3.3 est justifiée.

### Q16 (A.3.5.f)
#### Solution
Les canaux d'un assemblage sont montés **en parallèle** : ils sont soumis à la même différence de pression, donc

$$\boxed{\Delta P_{coeur} = \Delta P_t \ \text{(à pertes singulières d'entrée/sortie près)}}$$

Le débit massique total du cœur est la somme des débits des $N$ canaux, $D_m^{coeur} = N\,D_m$, et la pompe fournit la puissance hydraulique :

$$W_{pompe} = \frac{D_m^{coeur}}{\bar{\rho}}\,\Delta P_{coeur}$$

## Problème B — Lunette astronomique

### Q17 (B.1.1)
#### Solution
Sans accommodation, l'œil au repos voit net un objet à l'infini : l'image intermédiaire doit donc être rejetée à l'infini, c'est-à-dire placée dans le plan focal objet de l'oculaire. La condition est :

$$\boxed{F_1' = F_2}$$

Le système est alors **afocal** (réglage normal) : c'est la **lunette astronomique**.

### Q18 (B.1.2)
#### Solution
**Conditions de Gauss** : milieux transparents, homogènes et isotropes ; système centré ; lentilles minces ; rayons paraxiaux (petits angles autour de l'axe optique).

**Schéma (décrit en texte, figure 7 étant une image)** : les rayons issus de B (objet ponctuel à l'infini, direction $\theta$) remplissent l'objectif O1 et convergent au point B1 du plan focal image de O1, avec $F_1'B_1 = -f_1'\tan\theta$ ; comme $F_1' = F_2$, B1 appartient aussi au plan focal objet de O2, et les rayons émergent de O2 **parallèles entre eux**, sous l'angle $\theta'$ tel que :

$$\tan\theta' = -\frac{f_1'}{f_2'}\tan\theta$$

L'image d'un objet à l'infini est à l'infini : le système est **afocal**. Le grossissement vaut $G = f_1'/f_2' = 1000/20 = 50$.

Lorsque $\theta$ (donc $\theta'$) devient trop important, l'approximation paraxiale cesse d'être valable : les rayons traversent les lentilles loin de leurs centres, les rayons émergents ne sont plus rigoureusement parallèles (aberrations géométriques) et l'image se dégrade.

### Q19 (B.2)
#### Solution
Le faisceau issu d'un point objet à l'infini **sur l'axe** a pour diamètre $D_1 = 10$ cm à l'objectif ; après O1 il converge vers le foyer commun $F = F_1' = F_2$, puis diverge vers O2. Par les triangles semblables en F, le faisceau émergent, parallèle, a pour diamètre :

$$D = D_1\,\frac{f_2'}{f_1'} = \frac{D_1}{G}$$

$$D = 10\ \text{cm}\times\frac{20\ \text{mm}}{1000\ \text{mm}} = 2{,}0\ \text{mm}$$

$$\boxed{D = 2{,}0\ \text{mm}}$$

C'est le diamètre de la pupille de sortie de la lunette ; il doit être adapté à celui de l'œil de l'observateur.

### Q20 (B.3)
#### Solution
Quand $\theta$ augmente, l'image intermédiaire B1 s'éloigne de l'axe dans le plan focal de O1 ($F_1'B_1 = -f_1'\tan\theta$) : le cône de rayons qui doit traverser l'oculaire est de plus en plus désaxé. Au-delà d'un angle de champ limité par le diamètre de l'oculaire,

$$\tan\theta_{max} \approx \frac{D_2/2}{f_2'} = \frac{3\ \text{mm}}{20\ \text{mm}} \approx 0{,}15 \quad (\theta_{max} \approx 8{,}6°)$$

les rayons sont **vignettés** (ils frappent la monture de O2 au lieu de la traverser) : l'image s'assombrit puis disparaît ; hors de l'axe, les aberrations dégradent en outre la netteté de l'image.

### Q21 (B.4)
#### Solution
L'aberration chromatique vient de la **dispersion** du verre : l'indice $n$ dépend de la longueur d'onde (loi de Cauchy, $n$ décroît quand $\lambda$ augmente), donc la distance focale image du maker :

$$\frac{1}{f'(\lambda)} = (n(\lambda)-1)\left(\frac{1}{R_1}-\frac{1}{R_2}\right)$$

dépend de la couleur : le bleu focalise plus près de la lentille que le rouge, et l'image d'un point blanc est une tache irisée. En physique, c'est une **aberration géométrique** (aberration de chromaticité), que l'on corrige par un **doublet achromatique** (verres crown et flint d'indices et dispersions choisis).

## Problème C — Récupération d'énergie vibratoire

### Q22 (C.1.1)
#### Solution
Limites d'un récupérateur d'énergie vibratoire ambiante : puissance disponible très faible (µW à mW) ; vibrations ambiantes souvent faibles, irrégulières et de spectre large (difficulté d'accorder la résonance) ; masse et encombrement ajoutés à la structure hôte ; fatigue mécanique ; rendement limité de la transduction et du stockage.

### Q23 (C.1.2)
#### Solution
Avantage : l'amplitude du déplacement croît avec l'accélération, $Z_{vib} = a_{max}/\omega^2$, et l'énergie cinétique $\frac{1}{2}mv^2 = \frac{1}{2}m\,a_{max}^2/\omega^2$ croît comme $a^2$ : plus l'accélération est forte, plus l'énergie récupérable est grande. Risque : le déplacement croît lui aussi ($Z \propto a$) — chocs contre les butées, comportement non linéaire, fatigue voire rupture de la structure.

### Q24 (C.1.3)
#### Solution
Le modèle (figure 11) est un **oscillateur masse-ressort amorti** : boîtier vibrant $z_{vib}(t) = Z_{vib}\sin(\omega t)$, masse $m$, raideur $k$, frottement visqueux $\vec{F} = -\lambda\vec{v}$. En notations complexes ($Z_{vib}(j\omega)$, $Z(j\omega)$), la fonction de transfert donnée est :

$$H(j\omega) = \frac{Z(j\omega)}{Z_{vib}(j\omega)} = \frac{\omega_0^2}{\omega_0^2 - \omega^2 + j\,\dfrac{\omega\,\omega_0}{Q}}$$

La résonance ($\omega = \omega_0$) amplifie la réponse d'un facteur $Q$ : c'est elle qui permet d'estimer une énergie récupérable significative malgré les 3 µm de déplacement du boîtier.

### Q25 (C.1.4)
#### Solution
$a_{max} = \omega^2 Z_{vib}$, donc :

$$Z_{vib} = \frac{a_{max}}{\omega^2} = \frac{5}{(2\pi\times200)^2} = \frac{5}{1{,}58\times10^{6}} \approx 3{,}2\times10^{-6}\ \text{m}$$

$$\boxed{Z_{vib} \approx 3\ \mu\text{m}}$$

Énergie cinétique maximale d'une masse $m = 1$ g, avec $v_{max} = \omega Z_{vib} = a_{max}/\omega$ :

$$E = \frac{1}{2}m v_{max}^2 = \frac{1}{2}m\,\frac{a_{max}^2}{\omega^2} = \frac{1}{2}\times10^{-3}\times\frac{25}{1{,}58\times10^{6}} \approx 7{,}9\times10^{-9}\ \text{J}$$

$$\boxed{E \approx 8\times10^{-9}\ \text{J} \ \text{(ordre de grandeur } 10^{-8}\ \text{J, soit quelques nJ)}}$$

### Q26 (C.2.1)
#### Solution
Sans vibration, équilibre de la masse suspendue au ressort (longueur $l$ à l'équilibre) :

$$k(l - l_0) = mg$$

$$\boxed{l_0 = l - \frac{mg}{k}}$$

### Q27 (C.2.2)
#### Solution
PFD sur la masse $m$ : ressort accroché au boîtier vibrant, frottement visqueux $\vec{F} = -\lambda\vec{v}$ (les termes de pesanteur se compensent avec la longueur à vide) :

$$m\ddot{z} = -k(z - z_{vib}) - \lambda\dot{z}$$

$$\boxed{m\ddot{z} + \lambda\dot{z} + k\,z = k\,z_{vib}(t)}$$

### Q28 (C.2.3)
#### Solution
En régime sinusoïdal forcé, $z_{vib} = Z_{vib}\,e^{j\omega t}$ et $z = Z\,e^{j\omega t}$ :

$$(-m\omega^2 + j\lambda\omega + k)Z = k\,Z_{vib}$$

$$\boxed{H(j\omega) = \frac{Z(j\omega)}{Z_{vib}(j\omega)} = \frac{\omega_0^2}{\omega_0^2 - \omega^2 + j\,\dfrac{\omega\omega_0}{Q}} = \frac{1}{1 - r^2 + j\,\dfrac{r}{Q}}}$$

avec $r = \omega/\omega_0$. C'est un **filtre passe-bas du second ordre** : gain statique $H(0) = 1$ ; si $Q > 1/\sqrt{2}$, il présente une résonance au voisinage de $r = 1$, où $|H| \approx Q$.

### Q29 (C.2.4)
#### Solution
$$\boxed{\omega_0 = \sqrt{\frac{k}{m}}}$$

Le terme d'amortissement s'écrit $\lambda/m = \omega_0/Q$, donc :

$$\boxed{Q = \frac{m\omega_0}{\lambda} = \frac{\sqrt{km}}{\lambda}}$$

### Q30 (C.2.5)
#### Solution
À la résonance $\omega = \omega_0$, on a $|H(j\omega_0)| = Q$ : l'amplitude du déplacement de la masse est amplifiée d'un facteur $Q$ par rapport au déplacement du boîtier. C'est au voisinage de $\omega_0$ que l'énergie cinétique de la masse — donc la puissance récupérable — est maximale. **Il faut accorder la fréquence propre du résonateur sur la fréquence des vibrations ambiantes** (ici 200 Hz).

### Q31 (C.3.1.a)
#### Solution
Par le bilan de Q10–Q11 :

$$\boxed{\Delta P = P_s - P_e = -(\Delta P_{acc} + \Delta P_{grav} + \Delta P_{frott})}$$

Avec les valeurs de A.3.5 ($D_m = 1$ kg·s$^{-1}$) : $\Delta P \approx -(0{,}53 + 8{,}2 + 6{,}4)$ kPa, soit $\Delta P \approx -15$ kPa.

### Q32 (C.3.1.b)
#### Solution
**Théorème de Gauss** : le flux de $\vec{E}$ à travers toute surface fermée $S$ vaut la charge intérieure divisée par $\varepsilon_0$ :

$$\oiint_S \vec{E}\cdot d\vec{S} = \frac{Q_{int}}{\varepsilon_0}$$

Plan infini uniformément chargé ($+\sigma$) : par symétrie, $\vec{E}$ est normal au plan et a même norme des deux côtés ; le flux à travers un cylindre de section $S$ donne :

$$\vec{E}_{+} = \frac{\sigma}{2\varepsilon_0}\vec{e_z}\quad(z>0)$$

$$\vec{E}_{-} = -\frac{\sigma}{2\varepsilon_0}\vec{e_z}\quad(z<0)$$

Deux plans infinis parallèles P1 ($+\sigma$, $z=0$) et P2 ($-\sigma$, $z=e$) : par superposition, **entre les plans** :

$$\boxed{\vec{E} = \frac{\sigma}{\varepsilon_0}\vec{e_z}}$$

(dirigé de la plaque positive vers la plaque négative), et **à l'extérieur** $\vec{E} = \vec{0}$.

### Q33 (C.3.1.c)
#### Solution
Pour un condensateur plan réel, loin des bords (effets de bord négligés), le champ est **uniforme entre les armatures**, dirigé de l'armature positive vers la négative : $\vec{E} = (U/e)\vec{e_z}$. Capacité :

$$\boxed{C = \frac{\varepsilon_0 S}{e}}$$

Énergie électrostatique emmagasinée :

$$\boxed{W = \frac{1}{2}C U^2 = \frac{1}{2}\varepsilon_0 E^2\,S e}$$

### Q34 (C.3.2)
#### Solution
$e(t) = d + z(t)$ avec $z(t) = Z\sin(\omega t + \phi)$, donc $C(z) = \varepsilon_0 S/(d+z)$, comprise entre $C_{min}$ et $C_{max}$ atteintes pour $z = +Z$ et $z = -Z$ :

$$\boxed{C_{max} = \frac{\varepsilon_0 S}{d - Z}}$$

$$\boxed{C_{min} = \frac{\varepsilon_0 S}{d + Z}}$$

### Q35 (C.3.3.a)
#### Solution
Densité volumique d'énergie d'un condensateur plan dans le diélectrique (air, permittivité $\varepsilon_0$) :

$$\boxed{\omega = \frac{1}{2}\varepsilon_0 E^2}$$

L'énergie emmagasinée vaut $W = \omega\cdot(Se) = \frac{1}{2}CU^2$. Sur un cycle, le condensateur chargé sous la tension continue $U$ passe de $C_{max}$ à $C_{min}$ : l'énergie échangée avec le circuit récupérateur vaut, par période :

$$W = \frac{1}{2}(C_{max} - C_{min})U^2$$

### Q36 (C.3.3.b)
#### Solution
Aux deux positions extrêmes, à tension $U$, les énergies stockées sont $\frac{1}{2}C_{max}U^2$ et $\frac{1}{2}C_{min}U^2$ ; la différence, transférée au circuit CGE à chaque aller-retour, vaut par période $T$ :

$$\boxed{W = \frac{1}{2}(C_{max}-C_{min})U^2 = \frac{\varepsilon_0 S U^2}{2}\left(\frac{1}{d-Z}-\frac{1}{d+Z}\right) = \frac{\varepsilon_0 S U^2 Z}{d^2 - Z^2}}$$

### Q37 (C.4)
#### Solution
Principe (figure 16) : l'**aimant permanent**, solidaire de l'armature mobile qui vibre à $z_{vib}(t)$, se déplace devant la **bobine fixe** solidaire du boîtier. Le flux magnétique $\Phi(t)$ à travers la bobine varie, ce qui y crée une f.é.m. d'induction (**loi de Faraday**) :

$$e = -\frac{d\Phi}{dt}$$

Si la bobine est fermée sur une charge, un courant $i$ circule et dissipe de l'énergie électrique : l'énergie cinétique de la masse est convertie en énergie électrique. Réciproquement, d'après la **loi de Lenz**, le courant induit s'oppose au mouvement (force de freinage de la forme $-\lambda v$), ce qui justifie le modèle de frottement visqueux utilisé en C.2.

## Bilan

- **Problème A** : conduction 1D avec source, $T(x)$ parabolique, $T_{max} = \frac{T_1+T_2}{2} + \frac{\phi_v e^2}{2\lambda} + \frac{\lambda(T_2-T_1)^2}{8e^2\phi_v}$ (814 K pour $T_1=T_2=540$ K ; 834 K pour 580/540 K, max décalé à $-73$ µm) ; $P_{th} = 150$ kW. Pertes de charge : $\Delta P = P_s - P_e = -(\Delta P_{acc}+\Delta P_{grav}+\Delta P_{frott})$ avec $\Delta P_{acc} \approx 0{,}53$ kPa, $\Delta P_{grav} \approx 8{,}2$ kPa, $\Delta P_{frott} \approx 6{,}4$ kPa ($Re \approx 2\times10^5$, Blasius $f\approx0{,}015$, $D_H = 2d$), soit $\Delta P_t \approx 15$ kPa $\ll 6{,}89$ MPa — d'où la validité de l'hypothèse de pression constante ; $h_s \approx 1022$ kJ/kg $< h' = 1260$ kJ/kg : écoulement monophasé liquide ; cohérence pompe : $(D_m/\bar\rho)\Delta P_t \approx 18$ W $= W_{pompe}$.
- **Problème B** : lunette afocale ($F_1' = F_2$), $G = f_1'/f_2' = 50$, pupille de sortie $D = D_1/G = 2{,}0$ mm, champ limité par l'oculaire ($\theta_{max} \approx 8{,}6°$), aberration chromatique = aberration géométrique due à la dispersion $n(\lambda)$.
- **Problème C** : $Z_{vib} = a_{max}/\omega^2 \approx 3$ µm à 200 Hz pour $5$ m·s$^{-2}$ ; énergie $\sim 10^{-8}$ J pour 1 g. Oscillateur : $m\ddot{z}+\lambda\dot{z}+kz = k z_{vib}$, $H(j\omega) = \omega_0^2/(\omega_0^2-\omega^2+j\omega\omega_0/Q)$ (passe-bas d'ordre 2), $\omega_0 = \sqrt{k/m}$, $Q = \sqrt{km}/\lambda$, résonance à accorder sur la source. Transduction électrostatique : $E = \sigma/\varepsilon_0$ entre plans, $C = \varepsilon_0 S/e$, $C_{max/min} = \varepsilon_0 S/(d\mp Z)$, $W = \frac{1}{2}(C_{max}-C_{min})U^2$ par période, $\omega = \frac{1}{2}\varepsilon_0 E^2$. Transduction électromagnétique : loi de Faraday $e = -d\Phi/dt$.
- **Limites** : figures du sujet non OCRisées (profils figure 3, schémas optiques, figures 11, 15, 16) → méthodes données, réponses déductibles du texte, limites détaillées dans la revue.
