# Mines-Ponts PSI — Physique 2 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Physique II du concours Mines-Ponts 2017, filière PSI (durée 4 h, calculatrice et tout dispositif électronique interdits), consacrée à la **mission spatiale Rosetta** et à la comète 67P Churyumov–Gerasimenko (« Churry »). Le sujet comporte **trois parties totalement indépendantes** et **32 questions** :

- **Partie I (Q1–Q7)** — mécanique du point en champ newtonien central : troisième loi de Kepler, moment cinétique, énergie potentielle effective, vitesse aréolaire, assistance gravitationnelle ;
- **Partie II (Q8–Q15)** — interaction entre le rayonnement solaire et les grains de poussière de la chevelure : vecteur de Poynting, pression de radiation, rayon critique d'un grain, effet Poynting–Robertson ;
- **Partie III (Q16–Q32)** — moteur synchrone diphasé à aimants permanents de la foreuse de Philae et son alimentation par onduleur à commande MLI : essais préalables, diagramme vectoriel, couple électromagnétique, puis commande MLI (créneaux, spectre, élimination d'harmoniques, surmodulation).

Les résultats numériques sont demandés en ordres de grandeur (au plus un chiffre significatif). Données en fin d'énoncé : G = 6,7×10⁻¹¹ m³·kg⁻¹·s⁻², c = 3×10⁸ m·s⁻¹, M⊙ = 2×10³⁰ kg, L⊙ = 4×10²⁶ W, 1 ua = 1,5×10¹¹ m ; pour Churry : rmin = 1,30 ua, rmax = 5,70 ua.

**Limite de la source** : l'extraction texte ne comporte pas les figures (fig. 1 à 8 illisibles). Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée ; les limites sont détaillées dans la revue.

## Partie I — Étude de la comète 67P Churyumov–Gerasimenko

### Q1
#### Solution
Orbite circulaire de rayon R autour du Soleil (masse M⊙) : le PFD s'écrit, en projection sur la direction centripète,

$$
m\frac{v^{2}}{R} = \frac{GM_{\odot}m}{R^{2}}
$$

avec $v = 2\pi R/T$, d'où la troisième loi de Kepler pour le cercle :

$$
\boxed{T^{2} = \frac{4\pi^{2}R^{3}}{GM_{\odot}}}
$$

Pour l'ellipse, cette relation se généralise en remplaçant R par le demi-grand axe a :

$$
\boxed{T^{2} = \frac{4\pi^{2}a^{3}}{GM_{\odot}}}
$$

Application numérique : $a = (r_{\max}+r_{\min})/2 = (5{,}70+1{,}30)/2 = 3{,}50$ ua $= 5{,}25\times10^{11}$ m.

$$
T_{c}^{2} = \frac{4\pi^{2}\,(5{,}25\times10^{11})^{3}}{(6{,}7\times10^{-11})(2\times10^{30})} \approx 4\times10^{16}\ \text{s}^{2}
$$

$$
\boxed{T_{c} \approx 2\times10^{8}\ \text{s} \approx 6\ \text{ans}}
$$

### Q2
#### Solution
Moment cinétique de la comète par rapport au Soleil :

$$
\vec{\sigma}_{S} = \vec{r}\wedge m\vec{v}
$$

La force est centrale, donc $\vec{\sigma}_{S}$ est constant ; comme $\vec{r}\cdot\vec{\sigma}_{S} = 0$, la trajectoire est contenue dans le **plan perpendiculaire à $\vec{\sigma}_{S}$ et passant par le Soleil**. Dans ce plan, en coordonnées polaires $(r,\theta)$ d'axe $\vec{e}_{z} = \vec{\sigma}_{S}/C$ :

$$
\vec{\sigma}_{S} = m\,r^{2}\dot{\theta}\,\vec{e}_{z}
$$

$$
\boxed{C = \lVert\vec{\sigma}_{S}\rVert = m\,r^{2}\dot{\theta}}
$$

### Q3
#### Solution
L'énergie mécanique s'écrit, avec $C = mr^{2}\dot{\theta}$ :

$$
E_{m} = \frac{1}{2}m\dot{r}^{2} + \frac{C^{2}}{2mr^{2}} - \frac{GM_{\odot}m}{r}
$$

soit

$$
\frac{1}{2}m\dot{r}^{2} = E_{m} - E_{\mathrm{eff}}(r)
$$

avec l'énergie potentielle effective

$$
\boxed{E_{\mathrm{eff}}(r) = \frac{C^{2}}{2mr^{2}} - \frac{GM_{\odot}m}{r}}
$$

Allure de $E_{\mathrm{eff}}(r)$ : elle tend vers $+\infty$ en $r\to 0$, passe par un minimum en $r_{0}$, puis tend vers $0^{-}$ par valeurs négatives quand $r\to\infty$. La droite horizontale $E_{m} < 0$ coupe la courbe en deux points $r_{\min}$ et $r_{\max}$ où $\dot{r} = 0$ (aphélie et périhélie) :

```text
E_eff
  +∞ |\
     | \
     |  \              _
   0 |---\------------/----------→ r
     |    \__________/ r0
 Em  |-----●---------●---------  (Em < 0 coupe en rmin et rmax)
     |    rmin      rmax
```

### Q4
#### Solution
La trajectoire circulaire $r = r_{\min} = r_{\max} = r_{0}$ correspond au minimum de $E_{\mathrm{eff}}$ :

$$
\frac{dE_{\mathrm{eff}}}{dr}(r_{0}) = 0 \ \Rightarrow\ \boxed{r_{0} = \frac{C^{2}}{Gm^{2}M_{\odot}}}
$$

L'énergie mécanique vaut alors $E_{0} = E_{\mathrm{eff}}(r_{0})$ :

$$
\boxed{E_{0} = -\frac{GM_{\odot}m}{2r_{0}}}
$$

À cette distance, $E_{c}(r_{0}) = C^{2}/(2mr_{0}^{2}) = GM_{\odot}m/(2r_{0})$ et $E_{p}(r_{0}) = -GM_{\odot}m/r_{0}$, d'où la relation (théorème du viriel) :

$$
\boxed{E_{c}(r_{0}) = -\frac{1}{2}E_{p}(r_{0})}
$$

### Q5
#### Solution
Aux points tournants ($\dot{r} = 0$), $E_{m} = E_{\mathrm{eff}}(r)$, soit l'équation du second degré en r :

$$
E_{m}\,r^{2} + GM_{\odot}m\,r - \frac{C^{2}}{2m} = 0
$$

Ses racines sont $r_{\min}$ et $r_{\max}$. La somme des racines donne $r_{\min}+r_{\max} = 2a$, d'où :

$$
\boxed{E_{m} = -\frac{GM_{\odot}m}{2a}}
$$

Le discriminant $\Delta = (GM_{\odot}m)^{2} + \dfrac{2E_{m}C^{2}}{m}$ est positif pour toute orbite liée ($E_{m}<0$ et $e<1$). Le produit des racines vaut $r_{\min}r_{\max} = a^{2}(1-e^{2}) = -\dfrac{C^{2}}{2mE_{m}}$, d'où la relation liant l'excentricité :

$$
\boxed{e^{2} = 1 + \frac{2E_{m}C^{2}}{G^{2}m^{3}M_{\odot}^{2}}}
$$

### Q6
#### Solution
La vitesse aréolaire est **constante** (deuxième loi de Kepler), identifiée par **Johannes Kepler** :

$$
\frac{dS}{dt} = \frac{1}{2}r^{2}\dot{\theta} = \frac{C}{2m} = \mathrm{cte}
$$

La période vaut $T = S/(dS/dt)$, avec l'aire de l'ellipse $S = \pi a^{2}\sqrt{1-e^{2}}$ :

$$
T = \frac{2\pi m a^{2}\sqrt{1-e^{2}}}{C}
$$

En utilisant $C^{2} = Gm^{2}M_{\odot}a(1-e^{2})$ (Q5), on retrouve :

$$
\boxed{T^{2} = \frac{4\pi^{2}a^{3}}{GM_{\odot}}}
$$

**Commentaire** : la période ne dépend que du demi-grand axe a, ni de l'excentricité e ni de la masse m de la comète — c'est la troisième loi de Kepler.

### Q7
#### Solution
L'**assistance gravitationnelle** consiste à faire passer la sonde à proximité d'une planète (ici la Terre ou Mars) : dans le référentiel de la planète, la rencontre est assimilable à une collision élastique (trajectoire hyperbolique) — la norme de la vitesse relative est conservée, seule sa direction est tournée. Dans le référentiel héliocentrique, la vitesse de la sonde devient $\vec{v}_{\mathrm{out}} = \vec{v}_{\mathrm{in}} + 2\vec{U}$ au mieux (retournement complet de la vitesse relative en passant « derrière » la planète), où $\vec{U}$ est la vitesse de la planète : la sonde gagne de l'énergie cinétique, empruntée à la planète.

```text
référentiel héliocentrique          référentiel de la planète
                                    (planète immobile, vitesse nulle)
   planète → U⃗                       v_rel,in = v_in − U⃗
      ●──→                                 ↷  hyperbole (norme conservée)
   v_in ↘  sonde                          v_rel,out = −v_rel,in (retournement)
      ↙ hyperbole                         v_out = v_rel,out + U⃗ = v_in ... + 2U⃗
   v_out ↗  (v_out = v_in + 2U⃗ si retournement total)
```

## Partie II — Étude de la chevelure et de la queue de la comète

**II.A — Taille critique d'un grain dans la chevelure**

### Q8
#### Solution
Le vecteur de Poynting est

$$
\vec{\Pi} = \frac{1}{\mu_{0}}\,\vec{E}\wedge\vec{B}
$$

et son flux à travers une surface orientée $S$ vaut $\Phi_{\Pi} = \iint_{S} \vec{\Pi}\cdot d\vec{S}$ (en watts). La pression de radiation s'écrit $P_{r} = \langle\Pi\rangle^{\alpha}/c^{\beta}$ avec, pour une surface parfaitement absorbante :

$$
\boxed{\alpha = 1}
$$
$$
\boxed{\beta = 1}
$$

**Interprétation** : les photons transportent une impulsion $p = E/c$ ; leur absorption par la surface transfère cette impulsion, créant une pression égale au flux d'impulsion, soit $\langle\Pi\rangle/c$ (doublée pour un réflecteur parfait).

### Q9
#### Solution
Par définition de la brillance (flux radiant à la distance r), la luminosité isotrope se répartit sur la sphère de rayon r :

$$
B(r) = \frac{L_{\odot}}{4\pi r^{2}}
$$

L'onde étant localement plane et radiale, la valeur moyenne du vecteur de Poynting vaut la brillance :

$$
\langle\Pi\rangle = B(r)
$$

La force de pression de radiation sur un grain de section $\sigma = \pi R^{2}$ vaut $F_{r} = P_{r}\sigma$ :

$$
\boxed{F_{r} = \frac{\sigma L_{\odot}}{4\pi r^{2}c}}
$$

### Q10
#### Solution
Par symétrie sphérique et théorème de Gauss, le champ gravitationnel créé par le Soleil à l'extérieur de celui-ci est :

$$
\vec{g} = -\frac{GM_{\odot}}{r^{2}}\,\vec{e}_{r}
$$

Le grain, de masse $m = \frac{4}{3}\pi R^{3}\rho$, subit donc

$$
F_{g} = \frac{GM_{\odot}m}{r^{2}}
$$

Le rapport s'écrit :

$$
\boxed{\nu = \frac{F_{g}}{F_{r}} = \frac{16\pi}{3}\,\frac{GM_{\odot}c\,\rho\,R}{L_{\odot}}}
$$

**Commentaire** : $\nu$ est proportionnel au rayon R du grain — les petits grains sont dominés par la pression de radiation, les gros par la gravitation ; il existe un rayon critique où les deux forces se compensent.

### Q11
#### Solution
Le rayon critique $R_{c}$ annule $\nu$ :

$$
\boxed{R_{c} = \frac{3L_{\odot}}{16\pi GM_{\odot}c\,\rho}}
$$

Application numérique avec $\rho = 3\ \mathrm{g\cdot cm^{-3}} = 3\times10^{3}\ \mathrm{kg\cdot m^{-3}}$ et $\pi G = 21\times10^{-11}\ \mathrm{m^{3}\cdot kg^{-1}\cdot s^{-2}}$ :

$$
R_{c} = \frac{3\times4\times10^{26}}{16\times21\times10^{-11}\times2\times10^{30}\times3\times10^{8}\times3\times10^{3}} \approx 2\times10^{-7}\ \mathrm{m}
$$

$$
\boxed{R_{c} \approx 2\times10^{-7}\ \mathrm{m} \approx 0{,}2\ \mu\mathrm{m}}
$$

Sur la photo 2 : les grains de rayon $R < R_{c}$, dominés par la pression de radiation, sont repoussés à l'opposé du Soleil et forment la **queue** ; les grains de rayon $R > R_{c}$, dominés par la gravitation, restent sur l'orbite de la comète et forment la **traînée de poussière** qui trace l'orbite. **La direction du Soleil sur la photo est l'opposé de la direction de la queue.**

### Q12
#### Solution
Le grain absorbe toute la puissance reçue et la réémet en totalité, donc sa « luminosité » (puissance réémise) vaut la puissance absorbée :

$$
L_{\mathrm{grain}} = \sigma B(r) = \frac{\sigma L_{\odot}}{4\pi r^{2}} = \frac{R^{2}L_{\odot}}{4r^{2}}
$$

Application numérique : $R = 1\ \mathrm{cm} = 10^{-2}$ m, $r = 5\times10^{8}\ \mathrm{km} = 5\times10^{11}$ m.

$$
L_{\mathrm{grain}} = \frac{(10^{-2})^{2}\times4\times10^{26}}{4\times(5\times10^{11})^{2}} \approx 4\times10^{-2}\ \mathrm{W}
$$

$$
\boxed{L_{\mathrm{grain}} \approx 4\times10^{-2}\ \mathrm{W}}
$$

**II.B — Effet Poynting–Robertson**

### Q13
#### Solution
Bilan de moment cinétique entre t et t + dt : le grain absorbe et réémet l'énergie

$$
dE = \frac{\sigma L_{\odot}}{4\pi r^{2}}\,dt
$$

Les photons réémis emportent une impulsion $dE/c$ ; à cause de l'aberration (le grain est en mouvement), la réémission est dirigée principalement suivant $\vec{v}$, ce qui communique au grain une impulsion de recul

$$
d\vec{p} = -\frac{dE}{c}\,\frac{\vec{v}}{c}
$$

Le moment cinétique orbital $\vec{L} = \vec{r}\wedge m\vec{v}$ vérifie alors $d\vec{L}/dt = \vec{r}\wedge d\vec{p}/dt$, soit en norme, avec $L = mvr$ :

$$
\boxed{\dot{L} = -\frac{\sigma L_{\odot}}{4\pi m r^{2}c^{2}}\,L}
$$

(avec $\sigma = \pi R^{2}$, $\dot{L} = -\dfrac{R^{2}L_{\odot}}{4mr^{2}c^{2}}L$).

### Q14
#### Solution
Tant que la décroissance est très lente, le grain reste sur une orbite quasi circulaire, où $L^{2} = Gm^{2}M_{\odot}r$. En séparant les variables dans l'équation de Q13 :

$$
L^{3}\,dL = -\frac{\sigma L_{\odot}G^{2}m^{3}M_{\odot}^{2}}{4\pi c^{2}}\,dt
$$

L'intégration de $L_{0}$ (distance initiale r très grande devant $r_{\odot}$) à 0 donne $L_{0}^{4}/4 = \dfrac{\sigma L_{\odot}G^{2}m^{3}M_{\odot}^{2}}{4\pi c^{2}}\,t_{\odot}$, avec $L_{0}^{2} = Gm^{2}M_{\odot}r$, d'où :

$$
t_{\odot} = \frac{\pi m r^{2}c^{2}}{\sigma L_{\odot}}
$$

$$
\boxed{t_{\odot} = \frac{4\pi\rho R\,c^{2}r^{2}}{3L_{\odot}}}
$$

### Q15
#### Solution
Le plus gros grain ayant pu spiraler jusqu'au Soleil depuis la formation du système solaire vérifie $t_{\odot} = 4{,}5\times10^{9}$ ans $\approx 1{,}4\times10^{17}$ s (ordre de grandeur $10^{17}$ s) :

$$
R = \frac{3L_{\odot}\,t}{4\pi\rho c^{2}r^{2}}
$$

Application numérique avec $r \approx 2{,}25\times10^{11}$ m (distance moyenne de Mars, $\approx 1{,}5$ ua) et $\rho = 3\times10^{3}\ \mathrm{kg\cdot m^{-3}}$ :

$$
R = \frac{3\times4\times10^{26}\times1{,}4\times10^{17}}{4\pi\times3\times10^{3}\times9\times10^{16}\times(2{,}25\times10^{11})^{2}} \approx 1\ \mathrm{m}
$$

$$
\boxed{R \approx 1\ \mathrm{m}}
$$

## Partie III — Étude de la motorisation de la foreuse du robot Philae

**III.A — Essais préalables**

### Q16
#### Solution
La condition de synchronisme $\omega = p\Omega$ avec $p = 4$ paires de pôles et $\Omega = 2\pi n/60 = 50\pi$ rad·s⁻¹ à $n = 1500$ tr·min⁻¹ donne $\omega = 200\pi$ rad·s⁻¹, soit :

$$
\boxed{f = \frac{\omega}{2\pi} = p\,\frac{n}{60} = 4\times25 = 100\ \mathrm{Hz}}
$$

### Q17
#### Solution
Essai n° 1 (à vide, $I \approx 0$) à 1500 tr·min⁻¹ : $V = E = 57$ V, donc la f.c.e.m. vaut $E = 57$ V à cette vitesse. Essai n° 2 : $\psi = 0$ (courant en phase avec E), $I = I_{M} = 185$ A, $V = 72$ V. Le modèle par phase en convention récepteur s'écrit $\vec{V} = \vec{E} + R\vec{I} + jL\omega\vec{I}$ ; avec $\vec{I} \parallel \vec{E}$, le diagramme est un triangle rectangle :

$$
V^{2} = (E + RI)^{2} + (L\omega I)^{2}
$$

$$
L\omega I = \sqrt{72^{2} - (57 + 0{,}03\times185)^{2}} \approx 36\ \mathrm{V}
$$

$$
L = \frac{36}{185\times200\pi} \approx 3\times10^{-4}\ \mathrm{H}
$$

$$
\boxed{L \approx 3\times10^{-4}\ \mathrm{H}}
$$

### Q18
#### Solution
$E = \Phi_{0}\omega$ : $\Phi_{0}$ s'exprime en V·s/rad, c'est-à-dire en **weber (Wb)**. $\Phi_{0}$ représente le **flux maximal du champ magnétique créé par les aimants permanents du rotor à travers un enroulement statorique** ; il dépend de l'induction rémanente des aimants, du nombre de spires de l'enroulement et de la géométrie de la machine (surface des pôles, entrefer).

Avec $\omega = p\Omega$ : $E = p\Phi_{0}\Omega = A\Omega$, donc

$$
A = p\Phi_{0} = \frac{E}{\Omega} = \frac{57}{2\pi\times25} \approx 0{,}36\ \mathrm{Wb}
$$

$$
\boxed{A \approx 0{,}36\ \mathrm{Wb}\ (=\mathrm{V\cdot s})}
$$

### Q19
#### Solution
En négligeant la chute ohmique, $\vec{V} = \vec{E} + jL\omega\vec{I}$. En projetant sur la direction perpendiculaire à $\vec{E}$ (le vecteur $jL\omega\vec{I}$ fait l'angle $\psi + \pi/2$ avec $\vec{E}$), il vient la relation entre V, E, $\phi$ et $\psi$ :

$$
\boxed{V\sin(\phi-\psi) = L\omega I\cos\psi}
$$

(et sur la direction de $\vec{E}$ : $V\cos(\phi-\psi) = E + L\omega I\sin\psi$).

### Q20
#### Solution
Puissance électrique absorbée par phase :

$$
P_{a} = VI\cos\phi
$$

Comme $\vec{V} = \vec{E} + jL\omega\vec{I}$, le produit $VI\cos\phi = \mathrm{Re}(\underline{V}\underline{I}^{*})$ ne retient que la partie réelle, d'où :

$$
\boxed{P_{a} = EI\cos\psi}
$$

Les pertes ohmiques, fer et mécaniques étant négligées, toute la puissance absorbée est transmise au rotor :

$$
\boxed{P_{m} = P_{a}}
$$

### Q21
#### Solution
Le couple électromagnétique vaut $C = P_{m}/\Omega$, avec $E = A\Omega$ et $P_{m} = EI\cos\psi$ :

$$
\boxed{C = A\,I\cos\psi}
$$

Pour une intensité I donnée, le couple est maximal quand $\cos\psi = 1$, c'est-à-dire **ψ = 0** ; le couple vaut alors $C = AI$ et ne dépend plus que de I : ce fonctionnement rappelle celui d'un **moteur à courant continu** (couple proportionnel au courant).

### Q22
#### Solution
Au point $\psi = 0$, $I = I_{N} = 155$ A, $n = 1500$ tr·min⁻¹ :

$$
C = A\,I_{N} = 0{,}36\times155 \approx 5\times10^{1}\ \mathrm{N\cdot m}
$$

$$
\boxed{C \approx 6\times10^{1}\ \mathrm{N\cdot m}}
$$

Diagramme vectoriel : $\vec{E}$ et $\vec{I}$ colinéaires ($\psi = 0$), $jL\omega\vec{I}$ perpendiculaire, $\vec{V} = \vec{E} + jL\omega\vec{I}$ hypoténuse du triangle rectangle :

$$
V = \sqrt{E^{2} + (L\omega I_{N})^{2}} = \sqrt{57^{2} + (0{,}19\times155)^{2}} \approx 64\ \mathrm{V}
$$

$$
\boxed{V \approx 6\times10^{1}\ \mathrm{V}}
$$

$$
\tan\phi = \frac{L\omega I_{N}}{E} = \frac{29{,}9}{57}
$$

$$
\boxed{\phi \approx 3\times10^{1}\ {}^{\circ}}
$$

**III.B — Étude simplifiée de la logique de commande MLI**

### Q23
#### Solution
VT est un signal triangulaire de période T, à valeurs dans $[+V_{T,m}, -V_{T,m}]$ ; VC est constant. Le comparateur 1 délivre $V_{13} = +V_{cc}$ lorsque $V_{T} > V_{C}$, et $V_{24} = -V_{13}$ (comparateur 2, connexion opposée). Sur la rampe descendante, $V_{T}(t) = V_{T,m}(1 - 4t/T)$ ; l'intersection avec $V_{C}$ a lieu à la date

$$
\boxed{t_{1} = \frac{T}{4}\left(1 - \frac{V_{C}}{V_{T,m}}\right)}
$$

$V_{13}$ vaut $+V_{cc}$ sur $[0,t_{1}]$ et $[T-t_{1},T]$ ; $V_{24}$ est le signal complémentaire.

### Q24
#### Solution
La tension de charge $v_{ch} = V_{13} - V_{24}$ est un **créneau à deux niveaux** $\pm 2V_{cc}$, de période T, haut ($+2V_{cc}$) pendant la fraction

$$
\boxed{\alpha = \frac{2t_{1}}{T} = \frac{1}{2}\left(1 - \frac{V_{C}}{V_{T,m}}\right)}
$$

de la période. Sa valeur moyenne vaut $\langle v_{ch}\rangle = 2V_{cc}(2\alpha-1)$, soit $\langle v_{ch}\rangle = -2V_{cc}\,V_{C}/V_{T,m}$.

**Inconvénient** : ce signal est un créneau d'amplitude fixe, dont le spectre contient tous les harmoniques impairs (en 1/n) — la commande ne règle que la valeur moyenne via $V_{C}$ et n'élimine aucun harmonique gênant.

### Q25
#### Solution
Par symétrie de demi-onde ($v_{ch}(\theta+\pi) = -v_{ch}(\theta)$, les angles de $[\pi,2\pi]$ se déduisant de ceux de $[0,\pi]$), seuls les harmoniques de rangs impairs figurent dans le spectre. Le développement en série de Fourier de $v_{ch}(\theta) = \pm E$ à six angles de commutation $\alpha_{1}<\dots<\alpha_{6}$ dans $[0,\pi]$ donne, pour n impair :

$$
b_{n} = \frac{4E}{n\pi}\left[1 + \sum_{i=1}^{6}(-1)^{i}\cos(n\alpha_{i})\right]
$$

La valeur efficace du **fondamental** (c'est elle qui fixe le flux dans la machine, d'où la contrainte $V_{ch,\mathrm{eff}}/f = \mathrm{cte}$) vaut $V_{ch,\mathrm{eff}} = |b_{1}|/\sqrt{2}$ :

$$
\boxed{V_{ch,\mathrm{eff}} = \frac{2\sqrt{2}\,E}{\pi}\left|1 + \sum_{i=1}^{6}(-1)^{i}\cos\alpha_{i}\right|}
$$

(La valeur efficace totale de $v_{ch}$ vaut E puisque $|v_{ch}| = E$ en permanence ; ce sont les angles $\alpha_{i}$ qui règlent le spectre.)

### Q26
#### Solution
Par symétrie de demi-onde, **seuls les harmoniques de rangs impairs** figurent dans le spectre : les quatre premiers sont aux **rangs 1, 3, 5 et 7**. Les six paramètres $\alpha_{1},\dots,\alpha_{6}$ permettent de régler l'amplitude du fondamental ($b_{1}$) et d'annuler cinq harmoniques ($b_{3} = b_{5} = b_{7} = b_{9} = b_{11} = 0$) : six équations pour six inconnues. Le premier harmonique d'amplitude non nulle après le fondamental est donc d'**ordre 13**.

**III.C — Étude d'une commande MLI numérique, précalculée**

### Q27
#### Solution
Chaque signal de base $m_{i}(\theta)$ vaut $+1$ sur $[0,\alpha_{i}]$, $-1$ sur $[\alpha_{i},\pi]$, avec la symétrie de demi-onde ; son développement ne contient que les harmoniques impairs :

$$
m_{i}(\theta) = -\frac{4}{\pi}\sum_{k\geq0}\frac{\cos\big((2k+1)\alpha_{i}\big)}{2k+1}\sin\big((2k+1)\theta\big)
$$

Sur $[0,\pi]$ : $m_{1} - m_{2}$ vaut 0 sur $[0,\alpha_{1}]$, $-2$ sur $[\alpha_{1},\alpha_{2}]$, 0 sur $[\alpha_{2},\pi]$ — c'est une impulsion de largeur $\alpha_{2}-\alpha_{1}$. La tension de la figure 6 se reconstruit par

$$
\boxed{v_{ch}(\theta) = E\left[1 + m_{1} - m_{2} + m_{3} - m_{4} + m_{5} - m_{6}\right](\theta)}
$$

### Q28
#### Solution
L'harmonique d'ordre 5 de $v_{ch}$ est proportionnel à $1 + \sum_{i=1}^{6}(-1)^{i}\cos(5\alpha_{i})$ (Q25 et Q27). La condition d'élimination de l'harmonique 5 est donc :

$$
\boxed{1 - \cos(5\alpha_{1}) + \cos(5\alpha_{2}) - \cos(5\alpha_{3}) + \cos(5\alpha_{4}) - \cos(5\alpha_{5}) + \cos(5\alpha_{6}) = 0}
$$

**III.D — Utilisation de la technique de surmodulation**

### Q29
#### Solution
D(t) vaut 1 pendant la fraction $\eta$ de la période et 0 sinon, donc sa valeur moyenne (composante continue de Fourier) est :

$$
\boxed{A_{0} = \eta}
$$

### Q30
#### Solution
$v_{ch,F^{*}}^{*}(t) = v_{ch}^{*}(t)\times D(t)$ : en fréquence, le spectre de $v_{ch}^{*}$ est convolué par celui de D. La composante de fréquence nulle de D ($A_{0} = \eta$) multiplie le fondamental de $v_{ch}^{*}$ ; les autres composantes de D déplacent le spectre de $v_{ch}^{*}$ autour des multiples $k\omega_{d}$ de la fréquence de découpage. Le fondamental du signal résultant vaut donc $\eta$ fois celui de $v_{ch}^{*}$ :

$$
v_{ch,F^{*}}^{*}(t) \simeq \eta\,v_{ch,1}(t)
$$

$$
\boxed{V_{ch,F,\mathrm{eff}} = \eta\,V_{ch,\mathrm{eff}} = \frac{2\sqrt{2}\,\eta E}{\pi}\left|1 + \sum_{i=1}^{6}(-1)^{i}\cos\alpha_{i}\right|}
$$

### Q31
#### Solution
La surmodulation permet de régler continûment l'amplitude du fondamental (via le rapport cyclique η) **jusqu'à la valeur maximale correspondant au créneau complet (η = 1)**, c'est-à-dire d'exploiter toute la tension du bus continu E — au-delà de la zone linéaire de la MLI classique — tout en rejetant les harmoniques vers les hautes fréquences autour de $f_{d} \gg f$, où l'inductance du moteur les filtre.

### Q32
#### Solution
Le spectre de $v_{ch,F^{*}}^{*}$ comporte une raie au fondamental f (amplitude $\eta b_{1}$) et des raies groupées autour de chaque multiple $k f_{d}$ de la fréquence de découpage (composantes $kf_{d} \pm nf$). Comme $f_{d} \gg f$, toutes les harmoniques sont rejetées en haute fréquence : **le courant dans le moteur, filtré par son inductance, est pratiquement sinusoïdal de fréquence f** — la machine ne « voit » que le fondamental $\eta\,v_{ch,1}$.

## Bilan

- **Partie I (mécanique céleste)** : PFD en champ central → $T^{2} = 4\pi^{2}a^{3}/(GM_{\odot})$ ; $T_{c} \approx 2\times10^{8}$ s $\approx 6$ ans pour Churry ($a = 3{,}50$ ua). Moment cinétique $C = mr^{2}\dot{\theta}$ = 2m × vitesse aréolaire ; énergie potentielle effective $E_{\mathrm{eff}} = C^{2}/(2mr^{2}) - GM_{\odot}m/r$ ; orbite circulaire : $r_{0} = C^{2}/(Gm^{2}M_{\odot})$, $E_{0} = -GM_{\odot}m/(2r_{0})$, $E_{c}(r_{0}) = -E_{p}(r_{0})/2$ ; ellipse : $E_{m} = -GM_{\odot}m/(2a)$, $e^{2} = 1 + 2E_{m}C^{2}/(G^{2}m^{3}M_{\odot}^{2})$. Assistance gravitationnelle : $v_{\mathrm{out}} = v_{\mathrm{in}} + 2U$ au mieux.
- **Partie II (chevelure et queue)** : $P_{r} = \langle\Pi\rangle/c$ ; $B(r) = L_{\odot}/(4\pi r^{2})$ ; $F_{r} = \sigma L_{\odot}/(4\pi r^{2}c)$ ; $\nu = F_{g}/F_{r} = (16\pi/3)GM_{\odot}c\rho R/L_{\odot}$ ; rayon critique $R_{c} \approx 2\times10^{-7}$ m : queue = grains $R < R_{c}$ (anti-solaire), traînée = grains $R > R_{c}$ (orbite). Effet Poynting–Robertson : $\dot{L} = -\sigma L_{\odot}L/(4\pi m r^{2}c^{2})$ ; temps de chute $t_{\odot} = 4\pi\rho R c^{2}r^{2}/(3L_{\odot})$ ; plus gros grain depuis l'orbite de Mars : $R \approx 1$ m.
- **Partie III (machine synchrone et MLI)** : $f = pn/60 = 100$ Hz ; $L \approx 3\times10^{-4}$ H, $A = p\Phi_{0} \approx 0{,}36$ Wb ; $V\sin(\phi-\psi) = L\omega I\cos\psi$ ; $P_{a} = VI\cos\phi = EI\cos\psi = P_{m}$ ; $C = AI\cos\psi$ (max à $\psi = 0$, $C = AI$, comme un moteur à courant continu) ; point nominal : $C \approx 6\times10^{1}$ N·m, $V \approx 6\times10^{1}$ V, $\phi \approx 3\times10^{1\circ}$. MLI simple : $t_{1} = (T/4)(1-V_{C}/V_{T,m})$, $\alpha = \frac{1}{2}(1-V_{C}/V_{T,m})$, créneau $\pm2V_{cc}$ riche en harmoniques. MLI précalculée : rangs impairs seuls, $b_{n} = (4E/(n\pi))[1+\sum(-1)^{i}\cos(n\alpha_{i})]$, 6 angles pour régler le fondamental et tuer les rangs 3 à 11 (premier harmonique utile : 13) ; $v_{ch} = E[1+m_{1}-m_{2}+m_{3}-m_{4}+m_{5}-m_{6}]$. Surmodulation : $A_{0} = \eta$, $V_{ch,F,\mathrm{eff}} = \eta V_{ch,\mathrm{eff}}$, harmoniques rejetées autour de $kf_{d} \gg f$, courant quasi sinusoïdal.
- **Limites** : figures 1 à 8 non OCRisées (diagrammes vectoriels, chronogrammes, spectres décrits en texte ; méthodes données, réponses déductibles du texte) — voir la revue.
