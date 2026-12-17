# Mines-Ponts PC — Physique 1 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Physique I de la filière PC du concours Mines-Ponts, session 2015 (durée 3 h, calculatrice autorisée). Le sujet « Aspects de la propulsion spatiale » comporte **30 questions** en quatre parties largement indépendantes :

- **Partie I — Généralités** (Q1–Q11) : dynamique de la fusée (poussée, équation du mouvement, impulsion spécifique, formule de Tsiolkovski, intérêt des étages) puis bilan énergétique et rendement propulsif ;
- **Partie II — Limites de la propulsion chimique** (Q12–Q14) : premier principe en régime permanent dans une tuyère, vitesse maximale d'éjection des gaz H₂/O₂ ;
- **Partie III — Moteur plasma micro-ondes** (Q15–Q27) : modèle du plasma froid non collisionnel (conductivité complexe, pulsation plasma, équation de dispersion), résonance cyclotron et densité maximale, puis poussée du moteur ionique (loi de Child-Langmuir, application numérique) ;
- **Partie IV — Maintien en orbite basse** (Q28–Q30) : énergie d'un satellite en orbite circulaire, perte d'altitude par frottement, compensation par le moteur ionique.

Applications numériques à 3 chiffres significatifs avec les données de l'énoncé. Les figures 1 (fusée) et 2 (schéma du moteur) sont des schémas de principe sans donnée chiffrée exploitable ; aucune question ne dépend de leur lecture détaillée.

## Partie I — Généralités

### I.A — Aspect cinétique — Lois de vitesse

### Q1
#### Solution
À l'instant $t$, la fusée a pour masse $m(t)$ et pour vitesse $\vec{v} = v\,\vec{u}_z$ :

$$\vec{p_f}(t) = m\,v\,\vec{u}_z$$

À l'instant $t+dt$, sa masse est $m+dm$ (avec $dm<0$) et sa vitesse $v+dv$ :

$$\vec{p_f}(t+dt) = (m+dm)(v+dv)\,\vec{u}_z$$

Le gaz éjecté pendant $dt$ a pour masse $-dm>0$ ; sa vitesse dans le référentiel terrestre est $v-u$ selon $\vec{u}_z$ (éjection à $-u\,\vec{u}_z$ par rapport à la fusée) :

$$\vec{p_g}(t+dt) = -dm\,(v-u)\,\vec{u}_z$$

### Q2
#### Solution
Principe fondamental de la dynamique appliqué à l'ensemble {fusée + gaz}, soumis à la seule résultante extérieure du poids $-mg\,\vec{u}_z$ :

$$\frac{d}{dt}\left(\vec{p_f}+\vec{p_g}\right) = -mg\,\vec{u}_z$$

Avec la définition de la dérivée et les résultats de Q1 :

$$\frac{(m+dm)(v+dv) - dm\,(v-u) - mv}{dt}\,\vec{u}_z = -mg\,\vec{u}_z$$

Le numérateur se développe en $m\,dv + u\,dm$ (terme du second ordre $dm\,dv$ négligé) :

$$m\frac{dv}{dt} + u\frac{dm}{dt} = -mg$$

Comme $D_m = -dm/dt$ :

$$\boxed{m\frac{dv}{dt} = D_m\,u - mg}$$

### Q3
#### Solution
Dans le second membre de l'équation (1), l'intensité de la force de poussée est :

$$\boxed{F = D_m\,u}$$

La fusée décolle si la poussée excède le poids initial :

$$\boxed{D_m\,u > m_0\,g}$$

### Q4
#### Solution
Pendant la durée $I_s$, la masse $m$ d'ergol est consommée : $m = D_m I_s$. La poussée $D_m u$ doit être équivalente au poids $mg$ ressenti à la surface de la Terre :

$$D_m\,u = m g = D_m\,I_s\,g$$

$$\boxed{I_s = \frac{u}{g}}$$

### Q5
#### Solution
De $m\,dv/dt = D_m u - mg = -u\,dm/dt - mg$ :

$$dv = -u\,\frac{dm}{m} - g\,dt$$

Intégration entre $t=0$ ($m=m_0$, $v=0$) et $t$ :

$$\boxed{v(t) = u\ln\frac{m_0}{m(t)} - gt}$$

### Q6
#### Solution
Hors attraction terrestre ($g=0$), avec $m(0)=m_i$, $v(0)=v_i$, $m(\Delta t)=m_f$, $v(\Delta t)=v_f$ :

$$\boxed{\Delta V = v_f - v_i = u\ln\frac{m_i}{m_f}}$$

(relation de Tsiolkovski).

### Q7
#### Solution
Première poussée : masse initiale $134$ t, masse finale $34$ t (les $100$ t d'ergols du premier étage sont brûlés ; la structure de $10$ t est larguée avec l'étage) :

$$\Delta V_1 = 4{,}00\ln\frac{134}{34} = 5{,}49\ \text{km}\cdot\text{s}^{-1}$$

Seconde poussée : de $24$ t à $4$ t :

$$\Delta V_2 = 4{,}00\ln\frac{24}{4} = 7{,}17\ \text{km}\cdot\text{s}^{-1}$$

$$\Delta V_{\text{2 étages}} = 12{,}7\ \text{km}\cdot\text{s}^{-1}$$

Fusée mono-étage (14 t de structure, 120 t d'ergols) : de $134$ t à $14$ t :

$$\Delta V_{\text{1 étage}} = 4{,}00\ln\frac{134}{14} = 9{,}04\ \text{km}\cdot\text{s}^{-1}$$

**Conclusion** : l'étagement fournit $12{,}7$ km/s au lieu de $9{,}04$ km/s, soit environ 40 % de plus.

### Q8
#### Solution
D'après Tsiolkovski, $m_0 = m_u + m_c = m_u\,e^{\Delta V/u}$, donc $m_c = m_u\left(e^{\Delta V/u}-1\right)$.

Propulsion chimique ($u = 4{,}00$ km/s) :

$$m_{c1} = 500\left(e^{5{,}00/4{,}00}-1\right) = 500\left(e^{1{,}25}-1\right) = 1{,}25\times10^{3}\ \text{kg}$$

Propulsion ionique ($u = 20{,}0$ km/s) :

$$m_{c2} = 500\left(e^{0{,}25}-1\right) = 142\ \text{kg}$$

**À ∆V égal, le moteur ionique économise un facteur ≈ 8,8 de carburant** ($1245/142$).

### I.B — Aspect énergétique — Rendement propulsif du moteur fusée

### Q9
#### Solution
Dans le référentiel galiléen, le gaz éjecté pendant $dt$ (masse $dm = D_m\,dt$) a la vitesse $v-u$ ; son énergie cinétique est :

$$dE_c = \frac{1}{2}dm\,(v-u)^2$$

La puissance cinétique contenue dans le jet vaut donc :

$$\boxed{P_{\text{jet}} = \frac{1}{2}D_m\,(v-u)^2}$$

La puissance reçue par le vaisseau de la part de la poussée $F = D_m u$ est :

$$\boxed{P_{\text{vaisseau}} = F\,v = D_m\,u\,v}$$

### Q10
#### Solution
La puissance totale dépensée (conversion parfaite) est $P_{\text{jet}} + P_{\text{vaisseau}}$ :

$$P_{\text{tot}} = \frac{1}{2}D_m(v-u)^2 + D_m u v = \frac{1}{2}D_m\left(u^2+v^2\right)$$

Le rendement propulsif est :

$$\eta = \frac{P_{\text{vaisseau}}}{P_{\text{tot}}} = \frac{2uv}{u^2+v^2}$$

En posant $x = v/u$ :

$$\boxed{\eta(x) = \frac{2x}{1+x^2}}$$

### Q11
#### Solution
$$\eta'(x) = \frac{2(1-x^2)}{(1+x^2)^2}$$

Le rendement est maximal pour $x=1$, c'est-à-dire $v=u$, avec :

$$\eta_{\max} = \eta(1) = 1$$

Il est nul pour $x=0$ ($v=0$) et tend vers 0 quand $x\to\infty$.

Sans calcul : $P_{\text{jet}} = \frac12 D_m (v-u)^2$ s'annule si et seulement si $v=u$ (toute l'énergie va alors au vaisseau) ; à $v=0$, le vaisseau ne gagne aucune puissance cinétique ; et $2uv \le u^2+v^2$ (inégalité AM-GM, égalité si et seulement si $u=v$) assure $\eta\le 1$.

## Partie II — Limites de la propulsion chimique

### Q12
#### Solution
Premier principe appliqué à la tranche (système fermé) entre $t$ et $t+dt$ :

$$\Delta E = W + Q$$

avec $W = W' + W_{\text{pression}}$. En régime permanent, l'énergie contenue dans le volume fixe délimité par $S_1S_2$ est constante, donc :

$$\Delta E = D_m\,dt\,\Delta(e + e_c + e_p)$$

où $e$, $e_c$, $e_p$ sont les énergies massiques interne, cinétique et potentielle. Le travail des forces de pression aux sections d'entrée et de sortie vaut :

$$W_{\text{pression}} = \left(p_1S_1v_1 - p_2S_2v_2\right)dt = D_m\,dt\left(\frac{p_1}{\rho_1}-\frac{p_2}{\rho_2}\right)$$

D'où :

$$\boxed{W' + Q = D_m\,dt\,\Delta\!\left(h + e_c + e_p\right)}$$

avec $h = e + p/\rho$ enthalpie massique. Par unité de masse : $w' + q = \Delta(h + e_c + e_p)$.

### Q13
#### Solution
Dans la tuyère : régime permanent, $W'=0$, $Q=0$ (transit adiabatique), altitude constante ($\Delta e_p = 0$) :

$$\Delta h + \Delta e_c = 0$$

Gaz parfait : $h = c_p T$ avec $c_p = \frac{\gamma R}{(\gamma-1)M}$. Avec $v_c = 0$, température $T_c$, et $T_{\text{sortie}} \ll T_c$ négligée :

$$c_p T_c = \frac{v^2}{2}$$

$$\boxed{v_{\max} = \sqrt{\frac{2\gamma R T_c}{(\gamma-1)M}}}$$

### Q14
#### Solution
Combustion stœchiométrique $2\mathrm{H_2} + \mathrm{O_2} \to 2\mathrm{H_2O}$ : les gaz éjectés sont de la vapeur d'eau, $M = 18\times10^{-3}$ kg/mol. Avec $\gamma = 1{,}4$, $T_c = 3{,}0\times10^3$ K :

$$v_{\max} = \sqrt{\frac{2\times1{,}4\times8{,}31\times3{,}0\times10^3}{0{,}4\times18\times10^{-3}}} = 3{,}11\times10^{3}\ \text{m}\cdot\text{s}^{-1}$$

Impulsion spécifique :

$$I_s = \frac{v_{\max}}{g} = 317\ \text{s}$$

## Partie III — Le moteur plasma micro-ondes

### III.A — Principe de fonctionnement

### Q15
#### Solution
Bilan des forces sur un électron libre :

- son poids $m_e g$, négligeable devant les forces électromagnétiques ;
- la force de Lorentz $-e(\vec{E} + \vec{v}\wedge\vec{B})$ : dans l'onde, $B \sim E/c$, donc $\lVert\vec{v}\wedge\vec{B}\rVert \le vE/c \ll E$ puisque $v\ll c$ — la composante magnétique de l'onde est négligeable ;
- aucune force de choc (plasma non collisionnel).

Il reste :

$$m_e\frac{d\vec{v}}{dt} = -e\,\vec{E}$$

### Q16
#### Solution
En régime de propagation établi, avec $\underline{\vec{E}} = E_0 e^{i(\omega t - kx)}\vec{u}_y$ :

$$m_e\,i\omega\,\underline{\vec{v}}_e = -e\,\underline{\vec{E}}$$

$$\underline{\vec{v}}_e = \frac{ie}{m_e\omega}\,\underline{\vec{E}}$$

La densité de courant $\underline{\vec{j}} = -ne\,\underline{\vec{v}}_e = \sigma\underline{\vec{E}}$ donne :

$$\boxed{\sigma = -\frac{i\,ne^2}{m_e\omega}}$$

(conductivité purement imaginaire).

### Q17
#### Solution
$\underline{\vec{E}}$ est porté par $\vec{u}_y$ et ne dépend que de $x$, donc $\operatorname{div}\underline{\vec{E}} = 0$. La conservation de la charge $i\omega\underline{\rho} + \operatorname{div}\underline{\vec{j}} = 0$ avec $\underline{\vec{j}} = \sigma\underline{\vec{E}}$ donne :

$$\boxed{\underline{\rho} = 0}$$

En notation réelle, $\operatorname{div}\vec{E} = 0$ et $\vec{j} = \frac{ne^2E_0}{m_e\omega}\sin(\omega t - kx)\,\vec{u}_y$, d'où $\frac{\partial\vec{j}}{\partial t} = \frac{ne^2}{m_e}\vec{E}$. En combinant Maxwell-Faraday et Maxwell-Ampère avec l'identité $\operatorname{rot}\operatorname{rot}\vec{E} = \operatorname{grad}(\operatorname{div}\vec{E}) - \Delta\vec{E}$ :

$$\frac{\partial^2\vec{E}}{\partial x^2} = \frac{1}{c^2}\frac{\partial^2\vec{E}}{\partial t^2} + \mu_0\frac{\partial\vec{j}}{\partial t}$$

$$\frac{\partial^2\vec{E}}{\partial x^2} = \frac{1}{c^2}\frac{\partial^2\vec{E}}{\partial t^2} + \frac{\mu_0ne^2}{m_e}\vec{E}$$

Relation de dispersion (onde en $e^{i(\omega t-kx)}$) :

$$\boxed{k^2c^2 = \omega^2 - \omega_p^2}$$

avec la pulsation de plasma :

$$\omega_p = \sqrt{\frac{ne^2}{\varepsilon_0 m_e}}$$

### Q18
#### Solution
La propagation ($k$ réel) exige :

$$\boxed{\omega > \omega_p}$$

Si $\omega < \omega_p$, $k$ est imaginaire pur : l'onde est évanescente (amortie exponentiellement dans le plasma) et le plasma réfléchit totalement l'onde incidente.

### Q19
#### Solution
Équation du mouvement :

$$m_e\frac{d\vec{v}}{dt} = -e\,\vec{v}\wedge\vec{B}_0$$

En posant $\underline{v} = v_x + iv_y$, on obtient $d\underline{v}/dt = i\omega_c\underline{v}$ avec :

$$\boxed{\omega_c = \frac{eB_0}{m_e}}$$

Si $\vec{v}(0)$ est contenu dans le plan perpendiculaire à $\vec{B}_0$, le mouvement est circulaire uniforme de pulsation $\omega_c$, de rayon $v_\perp/\omega_c$ et de période :

$$T = \frac{2\pi}{\omega_c} = \frac{2\pi m_e}{eB_0}$$

indépendante de la vitesse. Application numérique ($B_0 = 0{,}20$ T) :

$$\omega_c = \frac{1{,}60\times10^{-19}\times0{,}20}{9{,}11\times10^{-31}} = 3{,}51\times10^{10}\ \text{rad}\cdot\text{s}^{-1}$$

### Q20
#### Solution
Le champ micro-onde possède une composante circulaire tournant dans le plan perpendiculaire à $\vec{B}_0$. Si $\omega \approx \omega_c$ et que le sens de rotation de $\vec{E}$ coïncide avec celui de la giration de l'électron, la force $-e\vec{E}$ reste constamment bien orientée par rapport à la vitesse : elle fournit un travail positif à chaque tour. La norme de la vitesse augmente : c'est la **résonance cyclotron** (chauffage des électrons).

### Q21
#### Solution
La propagation de l'onde micro-onde ($\omega \approx \omega_c$) exige $\omega_p < \omega_c$, soit $n < \frac{\varepsilon_0 m_e\omega_c^2}{e^2}$ :

$$\boxed{n_{\max} = \frac{\varepsilon_0 B_0^2}{m_e} = \frac{8{,}85\times10^{-12}\times(0{,}20)^2}{9{,}11\times10^{-31}} = 3{,}89\times10^{17}\ \text{m}^{-3}}$$

### Q22
#### Solution
Fréquence micro-onde : $f \approx \omega_c/2\pi = 5{,}59\times10^9$ Hz. Énergie du photon :

$$E_{\text{photon}} = hf = 6{,}62\times10^{-34}\times5{,}59\times10^9 = 3{,}70\times10^{-24}\ \text{J}$$

$$E_{\text{photon}} = \frac{3{,}70\times10^{-24}}{1{,}60\times10^{-19}} = 2{,}3\times10^{-5}\ \text{eV}$$

**Non** : $2{,}3\times10^{-5}$ eV est très inférieur à l'énergie de première ionisation du xénon ($12{,}0$ eV, facteur ≈ $5\times10^5$) — la photo-ionisation (voie c) est négligeable devant l'ionisation par choc électronique (voies a et b).

### III.B — Poussée

### Q23
#### Solution
Chaque ion Xe⁺ porte la charge $+e$ et la masse $\mu$ ; le débit de masse est le débit d'ions multiplié par $\mu$ :

$$\boxed{D_m = \frac{\mu I}{e}}$$

### Q24
#### Solution
Un ion accéléré depuis le repos par la tension $V_a$ :

$$\frac{1}{2}\mu v^2 = eV_a$$

$$\boxed{v = \sqrt{\frac{2eV_a}{\mu}}}$$

La poussée (analogue à $F = D_m u$ avec $u \to v$) :

$$F = D_m v = \frac{\mu I}{e}v$$

$$\boxed{F = I\sqrt{\frac{2\mu V_a}{e}}}$$

### Q25
#### Solution
Le courant total est $I = jS$ avec la section totale du jet $S = N\pi D^2/4$ :

$$S = \frac{N\pi D^2}{4}$$

$$I = \frac{4\varepsilon_0}{9}\sqrt{\frac{2e}{\mu}}\frac{V_a^{3/2}}{d^2}\,S$$

En reportant dans $F = I\sqrt{2\mu V_a/e}$ (le produit des deux racines vaut $2\sqrt{V_a}$) :

$$F = \frac{8\varepsilon_0}{9}\,S\,\frac{V_a^2}{d^2}$$

$$\boxed{F = \frac{2\pi\varepsilon_0}{9}\,\frac{N D^2 V_a^2}{d^2}}$$

### Q26
#### Solution
Masse d'un ion Xe⁺ : $\mu = M/N_A = 0{,}131/6{,}02\times10^{23} = 2{,}18\times10^{-25}$ kg.

Vitesse de sortie :

$$v = \sqrt{\frac{2eV_a}{\mu}} = \sqrt{\frac{2\times1{,}60\times10^{-19}\times700}{2{,}18\times10^{-25}}} = 3{,}21\times10^{4}\ \text{m}\cdot\text{s}^{-1}$$

Poussée :

$$F = \frac{2\pi\varepsilon_0 N D^2 V_a^2}{9d^2} = 4{,}26\times10^{-3}\ \text{N}$$

Débit de masse $D_m = F/v$ :

$$D_m = \frac{4{,}26\times10^{-3}}{3{,}21\times10^{4}} = 1{,}33\times10^{-7}\ \text{kg}\cdot\text{s}^{-1}$$

Masse consommée en 90 jours ($90\times86400 = 7{,}776\times10^6$ s) :

$$m = D_m\times7{,}776\times10^6 = 1{,}03\ \text{kg}$$

Puissance cinétique totale transmise au jet :

$$P = \frac{1}{2}D_m v^2 = \frac{1}{2}Fv = 68{,}4\ \text{W}$$

### Q27
#### Solution
Si le jet n'émettait que des ions positifs, le vaisseau perdrait continuellement de la charge positive et se chargerait négativement ; le champ électrique ainsi créé rappellerait les ions vers le vaisseau (ou bloquerait l'émission), et le jet resterait chargé (charge d'espace). **Il faut neutraliser le jet en y réinjectant des électrons** (canon à électrons de neutralisation) pour conserver la neutralité globale de l'ensemble {vaisseau + jet}.

## Partie IV — Application du moteur ionique au maintien d'un satellite en orbite basse

### Q28
#### Solution
En orbite circulaire de rayon $r$, $v^2 = GM_t/r$ :

$$E_c = \frac{1}{2}m_s\frac{GM_t}{r}$$

$$E_m = E_c + E_p = -\frac{GM_tm_s}{2r}$$

$$\boxed{E_c = -E_m}$$

Le frottement fait diminuer $E_m$ (elle devient plus négative) ; comme $E_c = -E_m$, l'énergie cinétique **augmente** : paradoxalement, le freinage accélère le satellite.

### Q29
#### Solution
$r = R_t + h = 6{,}37\times10^6 + 3{,}00\times10^5 = 6{,}67\times10^6$ m. La variation d'énergie mécanique par révolution (perte d'altitude $\Delta h = 20$ m, soit $\Delta r = -20$ m) :

$$\Delta E_m = \frac{dE_m}{dr}\Delta r = \frac{GM_tm_s}{2r^2}\times(-20)$$

$$\Delta E_m = -\frac{6{,}67\times10^{-11}\times5{,}97\times10^{24}\times250}{2\times(6{,}67\times10^6)^2}\times20 = -2{,}24\times10^{4}\ \text{J}$$

### Q30
#### Solution
Période de révolution :

$$T = 2\pi\sqrt{\frac{r^3}{GM_t}} = 5{,}42\times10^{3}\ \text{s}$$

Puissance à fournir pour compenser les pertes par révolution :

$$P_{\text{pertes}} = \frac{|\Delta E_m|}{T} = \frac{2{,}24\times10^4}{5{,}42\times10^3} = 4{,}13\ \text{W}$$

Vitesse orbitale $v = \sqrt{GM_t/r} = 7{,}73\times10^3$ m/s, d'où la force de traînée équivalente :

$$F_{\text{traînée}} = \frac{P_{\text{pertes}}}{v} = \frac{4{,}13}{7{,}73\times10^3} = 5{,}34\times10^{-4}\ \text{N} = 0{,}534\ \text{mN}$$

La poussée du moteur étudié (Q26) vaut $F = 4{,}26$ mN : **oui, le moteur ionique permet de maintenir l'altitude du satellite** (marge d'un facteur ≈ 8 sur la traînée).

## Bilan

- **Dynamique de la fusée** : PFD sur le système ouvert {fusée + gaz} ; poussée $F = D_m u$ ; $m\,dv/dt = D_m u - mg$ ; $v(t) = u\ln(m_0/m) - gt$ ; Tsiolkovski $\Delta V = u\ln(m_i/m_f)$ ; impulsion spécifique $I_s = u/g$ (Q1–Q6). L'étagement augmente fortement le ∆V (Q7) et une vitesse d'éjection élevée réduit la masse de carburant (Q8).
- **Rendement propulsif** : $P_{\text{jet}} = \frac12 D_m(v-u)^2$, $P_{\text{vaisseau}} = D_m u v$, $\eta = \frac{2x}{1+x^2}$ avec $x = v/u$, maximal (= 1) pour $v = u$ (Q9–Q11).
- **Thermodynamique de la tuyère** : premier principe en régime permanent $w'+q = \Delta(h+e_c+e_p)$ ; vitesse max d'éjection $v_{\max} = \sqrt{2\gamma RT_c/((\gamma-1)M)}$ ; H₂/O₂ : ≈ 3,11 km/s, $I_s$ ≈ 317 s (Q12–Q14).
- **Plasma** : équation du mouvement de l'électron, conductivité $\sigma = -ine^2/(m_e\omega)$, $\rho = 0$, dispersion $k^2c^2 = \omega^2-\omega_p^2$ ; propagation si et seulement si $\omega>\omega_p$ ; résonance cyclotron $\omega_c = eB_0/m_e = 3{,}51\times10^{10}$ rad/s à 0,20 T ; $n_{\max} = \varepsilon_0B_0^2/m_e = 3{,}89\times10^{17}$ m⁻³ ; les photons micro-ondes ne peuvent pas ioniser le xénon (Q15–Q22).
- **Poussée ionique** : $D_m = \mu I/e$, $v = \sqrt{2eV_a/\mu}$, $F = I\sqrt{2\mu V_a/e}$ ; loi de Child-Langmuir $F = \frac{2\pi\varepsilon_0}{9}ND^2V_a^2/d^2$ ; application numérique : $F = 4{,}26$ mN, $v = 3{,}21\times10^4$ m/s, 1,03 kg en 90 jours, $P = 68{,}4$ W ; neutralisation du jet nécessaire (Q23–Q27).
- **Satellite en orbite basse** : $E_c = -E_m$ (le freinage accélère le satellite) ; perte ≈ 2,24×10⁴ J par révolution ; traînée équivalente 0,534 mN < 4,26 mN : le maintien est possible (Q28–Q30).
- **Limites de la source** : les figures 1 et 2 sont des schémas de principe illisibles à l'extraction ; aucune réponse n'en dépend.
