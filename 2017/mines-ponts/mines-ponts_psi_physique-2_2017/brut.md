# Mines-Ponts PSI — Physique 2 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/48efda90f6f87e3b85ee1761d80a13ac874d3724#diff-18651f6a4f62f625ed581884dbc9a513a313eed0944e93ba9f7c7d2e038f0daf) |

## Présentation du sujet

Épreuve de Physique II du concours Mines-Ponts 2017, filière PSI (durée 4 h, calculatrice et tout dispositif électronique interdits), consacrée à la **mission spatiale Rosetta** et à la comète 67P Churyumov–Gerasimenko (« Churry »). Le sujet comporte **trois parties totalement indépendantes** et **32 questions** :

- **Partie I (Q1–Q7)** — mécanique du point en champ newtonien central : troisième loi de Kepler, moment cinétique, énergie potentielle effective, vitesse aréolaire, assistance gravitationnelle ;
- **Partie II (Q8–Q15)** — interaction entre le rayonnement solaire et les grains de poussière de la chevelure : vecteur de Poynting, pression de radiation, rayon critique d'un grain, effet Poynting–Robertson ;
- **Partie III (Q16–Q32)** — moteur synchrone diphasé à aimants permanents de la foreuse de Philae et son alimentation par onduleur à commande MLI : essais préalables, diagramme vectoriel, couple électromagnétique, puis commande MLI (créneaux, spectre, élimination d'harmoniques, surmodulation).

Les résultats numériques sont demandés en ordres de grandeur (au plus un chiffre significatif). Données en fin d'énoncé : G = 6,7×10⁻¹¹ m³·kg⁻¹·s⁻², c = 3×10⁸ m·s⁻¹, M⊙ = 2×10³⁰ kg, L⊙ = 4×10²⁶ W, 1 ua = 1,5×10¹¹ m ; pour Churry : rmin = 1,30 ua, rmax = 5,70 ua.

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

La force est centrale ($\vec{F}$ colinéaire à $\vec{r}$), donc $d\vec{\sigma}_{S}/dt = \vec{r}\wedge\vec{F} = \vec{0}$ : $\vec{\sigma}_{S}$ est constant ; comme $\vec{r}\cdot\vec{\sigma}_{S} = 0$, la trajectoire est contenue dans le **plan perpendiculaire à $\vec{\sigma}_{S}$ et passant par le Soleil**. Dans ce plan, en coordonnées polaires $(r,\theta)$ d'axe $\vec{e}_{z} = \vec{\sigma}_{S}/\lVert\vec{\sigma}_{S}\rVert$ :

$$
\vec{\sigma}_{S} = m\,r^{2}\dot{\theta}\,\vec{e}_{z}
$$

$$
\boxed{C = \frac{\lVert\vec{\sigma}_{S}\rVert}{m} = r^{2}\dot{\theta}}
$$

### Q3
#### Solution
L'énergie mécanique s'écrit, avec $C = r^{2}\dot{\theta}$ :

$$
E_{m} = \frac{1}{2}m\dot{r}^{2} + \frac{mC^{2}}{2r^{2}} - \frac{GM_{\odot}m}{r}
$$

soit

$$
\frac{1}{2}m\dot{r}^{2} = E_{m} - E_{\mathrm{eff}}(r)
$$

avec l'énergie potentielle effective

$$
\boxed{E_{\mathrm{eff}}(r) = \frac{mC^{2}}{2r^{2}} - \frac{GM_{\odot}m}{r}}
$$

Allure de $E_{\mathrm{eff}}(r)$ : elle tend vers $+\infty$ en $r\to 0$, passe par un minimum en $r_{0}$, puis tend vers $0^{-}$ par valeurs négatives quand $r\to\infty$. La droite horizontale $E_{m} < 0$ coupe la courbe en deux points $r_{\min}$ et $r_{\max}$ où $\dot{r} = 0$ (aphélie et périhélie) :

```text
E_eff
  +∞ |\
     | \
     |  \              
   0 |---\---------------------------------→ r
     |    \           _..---''''''''''''''
 Em  |-----●---------●---------  (Em < 0 coupe en rmin et rmax)
     |      \       /
  E0 |- - - -\_____/      (minimum E0 en r0)
     |    rmin      rmax
```

### Q4
#### Solution
La trajectoire circulaire $r = r_{\min} = r_{\max} = r_{0}$ correspond au minimum de $E_{\mathrm{eff}}$ : si $E_{m} = E_{0} = E_{\mathrm{eff}}(r_{0})$, la condition $\frac{1}{2}m\dot{r}^{2} = E_{m} - E_{\mathrm{eff}}(r) \geq 0$ impose $r = r_{0}$ à tout instant, avec :

$$
\frac{dE_{\mathrm{eff}}}{dr}(r_{0}) = 0 \ \Rightarrow\ \boxed{r_{0} = \frac{C^{2}}{GM_{\odot}}}
$$

L'énergie mécanique vaut alors $E_{0} = E_{\mathrm{eff}}(r_{0})$ :

$$
\boxed{E_{0} = -\frac{GM_{\odot}m}{2r_{0}} = -\frac{G^{2}M_{\odot}^{2}m}{2C^{2}}}
$$

À cette distance, $E_{c}(r_{0}) = mC^{2}/(2r_{0}^{2}) = GM_{\odot}m/(2r_{0})$ et $E_{p}(r_{0}) = -GM_{\odot}m/r_{0}$, d'où la relation (théorème du viriel) :

$$
\boxed{E_{c}(r_{0}) = -\frac{1}{2}E_{p}(r_{0})}
$$

### Q5
#### Solution
Aux points tournants ($\dot{r} = 0$), $E_{m} = E_{\mathrm{eff}}(r)$, soit l'équation du second degré en r :

$$
E_{m}\,r^{2} + GM_{\odot}m\,r - \frac{mC^{2}}{2} = 0
$$

Ses racines sont $r_{\min}$ et $r_{\max}$. La somme des racines donne $r_{\min}+r_{\max} = 2a$, d'où :

$$
\boxed{E_{m} = -\frac{GM_{\odot}m}{2a}}
$$

Le discriminant $\Delta = (GM_{\odot}m)^{2} + 2mC^{2}E_{m}$ est positif : comme $\frac{1}{2}m\dot{r}^{2}\geq 0$, on a $E_{m}\geq E_{\mathrm{eff}}(r)\geq E_{0} = -\dfrac{G^{2}M_{\odot}^{2}m}{2C^{2}}$ (Q4), donc $\Delta\geq 0$ (nul pour le cercle). Avec $GM_{\odot}m = -2aE_{m}$, il s'écrit $\Delta = 4a^{2}E_{m}^{2}\left(1 + \dfrac{mC^{2}}{2a^{2}E_{m}}\right)$ et les racines sont

$$
r_{\min,\max} = \frac{-GM_{\odot}m \pm\sqrt{\Delta}}{2E_{m}} = a\left(1 \mp \sqrt{1 + \frac{mC^{2}}{2a^{2}E_{m}}}\right)
$$

Or, sur la figure 1, $r_{\min} = a(1-e)$ et $r_{\max} = a(1+e)$, d'où la relation liant l'excentricité à $E_{m}$, C, a et m :

$$
\boxed{e^{2} = 1 + \frac{mC^{2}}{2a^{2}E_{m}}}
$$

(soit $C^{2} = GM_{\odot}a(1-e^{2})$).

### Q6
#### Solution
La vitesse aréolaire est **constante** (deuxième loi de Kepler), identifiée par **Johannes Kepler** :

$$
\frac{dS}{dt} = \frac{1}{2}r^{2}\dot{\theta} = \frac{C}{2} = \mathrm{cte}
$$

La période vaut $T = S/(dS/dt)$, avec l'aire de l'ellipse $S = \pi a^{2}\sqrt{1-e^{2}}$ :

$$
T = \frac{2\pi a^{2}\sqrt{1-e^{2}}}{C}
$$

En utilisant $C^{2} = GM_{\odot}a(1-e^{2})$ (Q5), on retrouve :

$$
\boxed{T^{2} = \frac{4\pi^{2}a^{3}}{GM_{\odot}}}
$$

**Commentaire** : la période ne dépend que du demi-grand axe a, ni de l'excentricité e ni de la masse m de la comète — c'est la troisième loi de Kepler.

### Q7
#### Solution
L'**assistance gravitationnelle** consiste à faire passer la sonde à proximité d'une planète (ici la Terre ou Mars) : dans le référentiel de la planète, la rencontre est assimilable à une collision élastique (trajectoire hyperbolique) — la norme de la vitesse relative est conservée, seule sa direction est tournée. Dans le référentiel héliocentrique, la vitesse de la sonde devient $\vec{v}_{\mathrm{out}} = 2\vec{U} - \vec{v}_{\mathrm{in}}$ (en norme $v_{\mathrm{out}} = v_{\mathrm{in}} + 2U$ si la sonde arrive face à la planète) au mieux (retournement complet de la vitesse relative en passant « derrière » la planète), où $\vec{U}$ est la vitesse de la planète : la sonde gagne de l'énergie cinétique, empruntée à la planète.

```text
référentiel héliocentrique          référentiel de la planète
                                    (planète immobile, vitesse nulle)
   planète → U⃗                       v_rel,in = v_in − U⃗
      ●──→                                 ↷  hyperbole (norme conservée)
   v_in ↘  sonde                          v_rel,out = −v_rel,in (retournement)
      ↙ hyperbole                         v_out = v_rel,out + U⃗ = −v_in + 2U⃗
   v_out ↗  (vecteurs : v_out = −v_in + 2U⃗ si retournement total)
```

## Partie II — Étude de la chevelure et de la queue de la comète

**II.A — Taille critique d'un grain dans la chevelure**

### Q8
#### Solution
Le vecteur de Poynting est

$$
\vec{\Pi} = \frac{1}{\mu_{0}}\,\vec{E}\wedge\vec{B}
$$

et son flux à travers une surface orientée $S$ vaut $\Phi_{\Pi} = \iint_{S} \vec{\Pi}\cdot d\vec{S}$ (en watts). La pression de radiation s'écrit $P_{r} = \langle\Pi\rangle^{\alpha}/c^{\beta}$ avec, par analyse dimensionnelle ($\langle\Pi\rangle$ en W·m⁻², donc $\langle\Pi\rangle/c$ en J·m⁻³ = Pa), pour une surface parfaitement absorbante :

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

**Commentaire** : $\nu$ ne dépend pas de la distance r au Soleil (les deux forces sont en $1/r^{2}$) et est proportionnel au rayon R du grain — les petits grains sont dominés par la pression de radiation, les gros par la gravitation ; il existe un rayon critique où les deux forces se compensent.

### Q11
#### Solution
Le rayon critique $R_{c}$ correspond à $\nu = 1$ (forces de même intensité) :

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

Sur la photo 2 : les grains de rayon $R < R_{c}$, dominés par la pression de radiation, sont repoussés à l'opposé du Soleil et forment la **queue** ; les grains de rayon $R > R_{c}$, dominés par la gravitation, restent sur l'orbite de la comète et forment la **traînée de poussière** qui trace l'orbite. **La direction du Soleil sur la photo est l'opposé de la direction de la queue** (la queue part de la chevelure vers la droite : le Soleil est vers la gauche de la photo).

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

Les photons réémis emportent la masse effective $dm_{\gamma} = dE/c^{2}$ ; émis par le grain en mouvement (aberration), ils emportent la quantité de mouvement $dm_{\gamma}\vec{v}$, ce qui communique au grain une impulsion de recul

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
Le plus gros grain ayant pu spiraler jusqu'au Soleil depuis la formation du système solaire vérifie $t_{\odot} = 4{,}5\times10^{9}$ ans, soit $t \approx 10^{17}$ s (valeur de l'énoncé) :

$$
R = \frac{3L_{\odot}\,t}{4\pi\rho c^{2}r^{2}}
$$

Application numérique avec $r = \sqrt{5}\times10^{11}$ m, soit $r^{2} = 5\times10^{22}$ m² (l'énoncé écrit « $\sqrt{5}$ millions de km » ; Mars étant à environ $2{,}3\times10^{8}$ km du Soleil, il faut lire $\sqrt{5}\times10^{8}$ km ; la lecture littérale donnerait $R \approx 7$ km), $\dfrac{1}{45\pi} \approx 7\times10^{-3}$ et $\rho = 3\times10^{3}\ \mathrm{kg\cdot m^{-3}}$ :

$$
R = \frac{3\times4\times10^{26}\times10^{17}}{4\pi\times3\times10^{3}\times9\times10^{16}\times5\times10^{22}} = \frac{10^{2}}{45\pi} \approx 0{,}7\ \mathrm{m}
$$

$$
\boxed{R \approx 0{,}7\ \mathrm{m}}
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
$E = \Phi_{0}\omega$ : $\Phi_{0}$ s'exprime en V·s/rad, c'est-à-dire en **weber (Wb)**. $\Phi_{0}$ représente le **flux (en valeur efficace, comme E) du champ magnétique créé par les aimants permanents du rotor à travers un enroulement statorique** ; il dépend de l'induction rémanente des aimants, du nombre de spires de l'enroulement et de la géométrie de la machine (surface des pôles, entrefer).

Avec $\omega = p\Omega$ : $E = p\Phi_{0}\Omega = A\Omega$, donc

$$
A = p\Phi_{0} = \frac{E}{\Omega} = \frac{57}{2\pi\times25} \approx 0{,}36\ \mathrm{Wb}
$$

$$
\boxed{A \approx 0{,}36\ \mathrm{Wb}\ (=\mathrm{V\cdot s})}
$$

### Q19
#### Solution
En négligeant la chute ohmique, $\vec{V} = \vec{E} + jL\omega\vec{I}$. Diagramme (figure 3) : $\vec{E}$ pris comme origine des phases, $\vec{I}$ en avance de $\psi$ sur $\vec{E}$, $jL\omega\vec{I}$ en quadrature avance sur $\vec{I}$, $\vec{V}$ fermant le triangle ; $\phi$ est l'angle entre $\vec{V}$ et $\vec{I}$. Comme $jL\omega\vec{I}$ est perpendiculaire à $\vec{I}$, la projection sur la direction de $\vec{I}$ donne la relation entre V, E, $\phi$ et $\psi$ :

$$
\boxed{V\cos\phi = E\cos\psi}
$$

### Q20
#### Solution
Chaque phase absorbe $VI\cos\phi$ ; la machine est diphasée (deux enroulements identiques), donc :

$$
\boxed{P_{a} = 2VI\cos\phi}
$$

Comme $\vec{V} = \vec{E} + jL\omega\vec{I}$, on a $V\cos\phi = E\cos\psi$ (Q19 : le terme $jL\omega\underline{I}\,\underline{I}^{*}$ est imaginaire pur), d'où :

$$
\boxed{P_{a} = 2EI\cos\psi}
$$

Les pertes ohmiques, fer et mécaniques étant négligées, toute la puissance absorbée est transmise au rotor :

$$
\boxed{P_{m} = P_{a}}
$$

### Q21
#### Solution
Le couple électromagnétique vaut $C = P_{m}/\Omega$, avec $E = A\Omega$ et $P_{m} = 2EI\cos\psi$ :

$$
\boxed{C = 2A\,I\cos\psi}
$$

Pour une intensité I donnée, le couple est maximal quand $\cos\psi = 1$, c'est-à-dire **ψ = 0** ; le couple vaut alors $C = 2AI$ et ne dépend plus que de I : ce fonctionnement rappelle celui d'un **moteur à courant continu** (couple proportionnel au courant).

### Q22
#### Solution
Au point $\psi = 0$, $I = I_{N} = 155$ A, $n = 1500$ tr·min⁻¹ :

$$
C = 2A\,I_{N} = 2\times0{,}36\times155 \approx 1{,}1\times10^{2}\ \mathrm{N\cdot m}
$$

$$
\boxed{C \approx 1\times10^{2}\ \mathrm{N\cdot m}}
$$

Diagramme vectoriel : $\vec{E}$ et $\vec{I}$ colinéaires ($\psi = 0$), $jL\omega\vec{I}$ perpendiculaire, $\vec{V} = \vec{E} + jL\omega\vec{I}$ hypoténuse du triangle rectangle :

$$
V = \sqrt{E^{2} + (L\omega I_{N})^{2}} = \sqrt{57^{2} + (0{,}19\times155)^{2}} \approx 64\ \mathrm{V}
$$

$$
\boxed{V \approx 6\times10^{1}\ \mathrm{V}}
$$

$$
\tan\phi = \frac{L\omega I_{N}}{E} = \frac{29{,}9}{57} \approx \frac{1}{2} \simeq \frac{1}{\sqrt{3}}
$$

$$
\boxed{\phi \approx \frac{\pi}{6} = 30^{\circ}\ (\vec{V}\ \text{en avance sur}\ \vec{I})}
$$

**III.B — Étude simplifiée de la logique de commande MLI**

### Q23
#### Solution
VT est un signal triangulaire de période T, à valeurs dans $[+V_{T,m}, -V_{T,m}]$ ; VC est constant. D'après la figure 4, le comparateur du haut reçoit $V_{C}$ sur son entrée + et $V_{T}$ sur son entrée − : $V_{13} = +V_{cc}$ lorsque $V_{C} > V_{T}$ ; le second est câblé à l'inverse : $V_{24} = -V_{13}$. Sur la figure 5, $V_{T}$ part de 0 et croît : sur la première rampe, $V_{T}(t) = 4V_{T,m}\,t/T$ ; l'intersection avec $V_{C}$ a lieu à la date

$$
\boxed{t_{1} = \frac{T}{4}\,\frac{V_{C}}{V_{T,m}}}
$$

$V_{T}$ repasse par $V_{C}$ à la date $T/2 - t_{1}$ : $V_{13}$ vaut $+V_{cc}$ sur $[0,t_{1}]$ et $[T/2-t_{1},T]$, $-V_{cc}$ sur $[t_{1},T/2-t_{1}]$ ; $V_{24}$ est le signal complémentaire.

### Q24
#### Solution
Quand $V_{13} = +V_{cc}$, $T_{1}$ et $T_{3}$ sont fermés et $v_{ch} = +E$ ; quand $V_{24} = +V_{cc}$, $T_{2}$ et $T_{4}$ sont fermés et $v_{ch} = -E$. La tension $v_{ch}$ est donc un **créneau à deux niveaux** $\pm E$, de période T, haut ($+E$) pendant la durée $T/2 + 2t_{1}$, soit la fraction

$$
\boxed{\alpha = \frac{1}{2} + \frac{2t_{1}}{T} = \frac{1}{2}\left(1 + \frac{V_{C}}{V_{T,m}}\right)}
$$

de la période (avec le câblage inverse des comparateurs, on aurait $1-\alpha$). Sa valeur moyenne vaut $\langle v_{ch}\rangle = (2\alpha-1)E = E\,V_{C}/V_{T,m}$.

**Inconvénient** : $v_{ch}$ ne prend que les valeurs $\pm E$, donc sa valeur efficace vaut toujours E : la commande ne règle que la valeur moyenne (composante continue, sans intérêt pour un moteur synchrone) et le signal est riche en harmoniques de rang faible, mal filtrés par l'inductance du moteur (ondulations de courant et de couple, pertes).

### Q25
#### Solution
Sur la figure 6, $v_{ch}$ est un signal à trois niveaux : sur $[0,\pi/2]$ il vaut E sur $[\alpha_{1},\alpha_{2}]$, $[\alpha_{3},\alpha_{4}]$, $[\alpha_{5},\alpha_{6}]$ et 0 ailleurs ; le reste de la période s'en déduit par symétrie par rapport à $\pi/2$, puis par $v_{ch}(\theta+\pi) = -v_{ch}(\theta)$. Les quatre quarts de période contribuent donc également à la moyenne de $v_{ch}^{2}$ :

$$
\left(V_{ch}^{\mathrm{eff}}\right)^{2} = \frac{1}{2\pi}\int_{0}^{2\pi}v_{ch}^{2}\,d\theta = \frac{4E^{2}}{2\pi}\left[(\alpha_{2}-\alpha_{1})+(\alpha_{4}-\alpha_{3})+(\alpha_{6}-\alpha_{5})\right]
$$

$$
\boxed{V_{ch}^{\mathrm{eff}} = E\sqrt{\frac{2}{\pi}\left(\alpha_{2}-\alpha_{1}+\alpha_{4}-\alpha_{3}+\alpha_{6}-\alpha_{5}\right)}}
$$

### Q26
#### Solution
Par symétrie de demi-onde, **seuls les harmoniques de rangs impairs** figurent dans le spectre : les quatre premiers sont aux **rangs 1, 3, 5 et 7**. Les six paramètres $\alpha_{1},\dots,\alpha_{6}$ permettent d'imposer la valeur efficace $V_{ch}^{\mathrm{eff}}$ (une équation, Q25) et d'annuler cinq harmoniques, d'amplitudes $b_{n}$ explicitées en Q28 ($b_{3} = b_{5} = b_{7} = b_{9} = b_{11} = 0$) : six équations pour six inconnues. Le premier harmonique d'amplitude non nulle après le fondamental est donc d'**ordre 13**.

**III.C — Étude d'une commande MLI numérique, précalculée**

### Q27
#### Solution
Chaque signal de base $m_{i}(\theta)$ (figure 7) vaut $+E$ sur $[\alpha_{i},\pi-\alpha_{i}]$, $-E$ sur $[\pi+\alpha_{i},2\pi-\alpha_{i}]$ et 0 ailleurs, avec la symétrie de demi-onde ; son développement ne contient que les harmoniques impairs :

$$
m_{i}(\theta) = \frac{4E}{\pi}\sum_{k\geq0}\frac{\cos\big((2k+1)\alpha_{i}\big)}{2k+1}\sin\big((2k+1)\theta\big)
$$

Comme $\alpha_{1}<\alpha_{2}$, $m_{1} - m_{2}$ vaut $+E$ sur $[\alpha_{1},\alpha_{2}]$ et $[\pi-\alpha_{2},\pi-\alpha_{1}]$, $-E$ sur $[\pi+\alpha_{1},\pi+\alpha_{2}]$ et $[2\pi-\alpha_{2},2\pi-\alpha_{1}]$, 0 ailleurs : ce sont la première et la dernière impulsion de chaque alternance de la figure 6. La tension de la figure 6 se reconstruit par

$$
\boxed{v_{ch} = m_{1} - m_{2} + m_{3} - m_{4} + m_{5} - m_{6}}
$$

### Q28
#### Solution
Par linéarité (Q27), l'harmonique de rang n impair de $v_{ch}$ a pour amplitude $b_{n} = \dfrac{4E}{n\pi}\sum_{i=1}^{6}(-1)^{i+1}\cos(n\alpha_{i})$. La condition d'élimination de l'harmonique 5 est donc :

$$
\boxed{\cos(5\alpha_{1}) - \cos(5\alpha_{2}) + \cos(5\alpha_{3}) - \cos(5\alpha_{4}) + \cos(5\alpha_{5}) - \cos(5\alpha_{6}) = 0}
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
$v_{ch}^{*}(t) = v_{ch}(t)\times D(t) = A_{0}\,v_{ch}(t) + \sum_{k\geq1}A_{k}\sin(k\omega_{d}t+\varphi_{k})\,v_{ch}(t)$. Les produits de sinusoïdes ne donnent que des composantes de fréquences $kf_{d}\pm nf$, loin de f puisque $f_{d}\gg f$ : le fondamental de $v_{ch}^{*}$ est donc $A_{0} = \eta$ fois celui de $v_{ch}$ ($b_{1}$ de Q28) :

$$
v_{ch,F}^{*}(t) = \frac{4\eta E}{\pi}\left[\cos\alpha_{1}-\cos\alpha_{2}+\cos\alpha_{3}-\cos\alpha_{4}+\cos\alpha_{5}-\cos\alpha_{6}\right]\sin(\omega t)
$$

$$
\boxed{V_{ch,F}^{*,\mathrm{eff}} = \frac{2\sqrt{2}\,\eta E}{\pi}\left[\cos\alpha_{1}-\cos\alpha_{2}+\cos\alpha_{3}-\cos\alpha_{4}+\cos\alpha_{5}-\cos\alpha_{6}\right]}
$$

### Q31
#### Solution
La surmodulation permet de régler continûment l'amplitude du fondamental (via le rapport cyclique η) **sans modifier les angles $\alpha_{i}$**, précalculés une fois pour toutes pour éliminer les rangs 3 à 11 : on peut ainsi maintenir $V_{ch}^{\mathrm{eff}}/f$ constant quand la vitesse varie, tout en rejetant les raies dues au découpage vers les hautes fréquences autour de $f_{d} \gg f$, où l'inductance du moteur les filtre.

### Q32
#### Solution
Le spectre de $v_{ch}^{*}$ comporte une raie au fondamental f (amplitude $\eta b_{1}$), les harmoniques résiduels de $v_{ch}$ à partir du rang 13 (amplitudes $\eta b_{n}$, à 13f = 650 Hz et au-delà) et des raies groupées autour de chaque multiple $k f_{d}$ de la fréquence de découpage (composantes $kf_{d} \pm nf$). Comme $f_{d} \gg f$, toutes les harmoniques sont rejetées en haute fréquence : **le courant dans le moteur, filtré par son inductance, est pratiquement sinusoïdal de fréquence f** — la machine ne « voit » que le fondamental $\eta\,v_{ch,1}$.

## Bilan

- **Partie I (mécanique céleste)** : PFD en champ central → $T^{2} = 4\pi^{2}a^{3}/(GM_{\odot})$ ; $T_{c} \approx 2\times10^{8}$ s $\approx 6$ ans pour Churry ($a = 3{,}50$ ua). Moment cinétique $C = r^{2}\dot{\theta}$ = 2 × vitesse aréolaire ; énergie potentielle effective $E_{\mathrm{eff}} = mC^{2}/(2r^{2}) - GM_{\odot}m/r$ ; orbite circulaire : $r_{0} = C^{2}/(GM_{\odot})$, $E_{0} = -GM_{\odot}m/(2r_{0})$, $E_{c}(r_{0}) = -E_{p}(r_{0})/2$ ; ellipse : $E_{m} = -GM_{\odot}m/(2a)$, $e^{2} = 1 + mC^{2}/(2a^{2}E_{m})$. Assistance gravitationnelle : $v_{\mathrm{out}} = v_{\mathrm{in}} + 2U$ au mieux.
- **Partie II (chevelure et queue)** : $P_{r} = \langle\Pi\rangle/c$ ; $B(r) = L_{\odot}/(4\pi r^{2})$ ; $F_{r} = \sigma L_{\odot}/(4\pi r^{2}c)$ ; $\nu = F_{g}/F_{r} = (16\pi/3)GM_{\odot}c\rho R/L_{\odot}$ ; rayon critique $R_{c} \approx 2\times10^{-7}$ m : queue = grains $R < R_{c}$ (anti-solaire), traînée = grains $R > R_{c}$ (orbite). Effet Poynting–Robertson : $\dot{L} = -\sigma L_{\odot}L/(4\pi m r^{2}c^{2})$ ; temps de chute $t_{\odot} = 4\pi\rho R c^{2}r^{2}/(3L_{\odot})$ ; plus gros grain depuis l'orbite de Mars : $R \approx 0{,}7$ m.
- **Partie III (machine synchrone et MLI)** : $f = pn/60 = 100$ Hz ; $L \approx 3\times10^{-4}$ H, $A = p\Phi_{0} \approx 0{,}36$ Wb ; $V\cos\phi = E\cos\psi$ ; $P_{a} = 2VI\cos\phi = 2EI\cos\psi = P_{m}$ (deux phases) ; $C = 2AI\cos\psi$ (max à $\psi = 0$, $C = 2AI$, comme un moteur à courant continu) ; point nominal : $C \approx 1\times10^{2}$ N·m, $V \approx 6\times10^{1}$ V, $\phi \approx 3\times10^{1\circ}$. MLI simple : $t_{1} = (T/4)\,V_{C}/V_{T,m}$, $\alpha = \frac{1}{2}(1+V_{C}/V_{T,m})$, créneau $\pm E$ de valeur efficace E, riche en harmoniques. MLI précalculée : signal à trois niveaux, $V_{ch}^{\mathrm{eff}} = E\sqrt{(2/\pi)(\alpha_{2}-\alpha_{1}+\alpha_{4}-\alpha_{3}+\alpha_{6}-\alpha_{5})}$, rangs impairs seuls, $v_{ch} = m_{1}-m_{2}+m_{3}-m_{4}+m_{5}-m_{6}$, $b_{n} = (4E/(n\pi))\sum(-1)^{i+1}\cos(n\alpha_{i})$, 6 angles pour régler la valeur efficace et annuler les rangs 3 à 11 (premier harmonique : 13). Surmodulation : $A_{0} = \eta$, fondamental multiplié par η sans toucher aux angles, raies de découpage rejetées autour de $kf_{d} \gg f$, courant quasi sinusoïdal.
- **Points d'énoncé à signaler** : en Q15, « √5 millions de km » doit se lire √5×10⁸ km ; en Q23–Q24, le rapport cyclique dépend du câblage des comparateurs lu sur la figure 4 (câblage inverse : α devient 1 − α).
