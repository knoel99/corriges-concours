# Mines-Ponts PSI — Physique 1 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Première épreuve de physique du concours Mines-Ponts 2015, filière PSI (durée 3 h, calculatrice autorisée). Le sujet, « Aspects de la propulsion spatiale », comporte **30 questions** réparties en quatre parties très largement indépendantes :

- **Partie I — Généralités** : Q1–Q8 (cinétique de la fusée : poussée, équation du mouvement, impulsion spécifique, formule de Tsiolkovski, intérêt des étages, masse de carburant) et Q9–Q11 (bilan énergétique, rendement propulsif) ;
- **Partie II — Limites de la propulsion chimique** : Q12–Q14 (premier principe en régime permanent, détente adiabatique dans une tuyère, vitesse maximale d'éjection et impulsion spécifique d'un moteur H₂/O₂) ;
- **Partie III — Le moteur plasma micro-ondes** : Q15–Q22 (propagation d'une onde dans un plasma non collisionnel, conductivité complexe, pulsation plasma, résonance cyclotron, densité maximale, photo-ionisation) et Q23–Q27 (poussée du moteur ionique, loi de Child-Langmuir, application numérique, neutralisation du jet) ;
- **Partie IV — Maintien d'un satellite en orbite basse** : Q28–Q30 (énergie en orbite circulaire, effet paradoxal du frottement atmosphérique, poussée de compensation).

Données fournies en tête d'énoncé ($m_e$, $e$, $G$, $\varepsilon_0$, $N_A$, $R_T$, $M_T$, $g$, $k$, $h$, $R$) ; applications numériques à 3 chiffres significatifs. Les deux figures de l'énoncé sont des schémas de principe : aucune question ne demande d'y lire une grandeur.

## Partie I — Généralités

**I.A — Aspect cinétique (Q1–Q8).** Une fusée de masse $m(t)$ décolle verticalement ; les gaz sont éjectés à la vitesse relative $\vec{u} = -u\,\vec{u_z}$ ($u>0$) avec le débit de masse $D_m = -dm/dt > 0$ ; le champ de pesanteur $g$ est uniforme.

### Q1
#### Solution
À l'instant $t$, la fusée a pour masse $m$ et pour vitesse $\vec{v} = v\,\vec{u_z}$ :

$$\vec{p_f}(t) = m\,v\,\vec{u_z}$$

À l'instant $t+dt$, sa masse est $m+dm$ (avec $dm = -D_m\,dt < 0$) et sa vitesse $v+dv$ :

$$\vec{p_f}(t+dt) = (m+dm)(v+dv)\,\vec{u_z}$$

Le gaz éjecté pendant $dt$ a pour masse $-dm > 0$ ; sa vitesse dans le référentiel terrestre est la somme de sa vitesse d'éjection relative ($-u\,\vec{u_z}$) et de la vitesse de la fusée à $t+dt$ :

$$\vec{p_g}(t+dt) = (-dm)\,(v+dv-u)\,\vec{u_z}$$

### Q2
#### Solution
Le système {fusée + gaz} n'est soumis, à la résultante des forces extérieures près, qu'à son poids (la poussée en est une force interne) :

$$\frac{d(\vec{p_f}+\vec{p_g})}{dt} = -mg\,\vec{u_z}$$

Au premier ordre en $dt$ :

$$\vec{p_f}(t+dt)+\vec{p_g}(t+dt)-\vec{p_f}(t) = \big[m\,dv + u\,dm\big]\vec{u_z}$$

d'où, avec $dm/dt = -D_m$, l'équation (1) :

$$m\frac{dv}{dt} - D_m u = -mg$$

$$\boxed{m\frac{dv}{dt} = D_m u - mg}$$

### Q3
#### Solution
Dans le second membre de (1), l'intensité de la force de poussée est :

$$F = D_m\,u$$

La fusée décolle à $t=0$ si la poussée l'emporte sur le poids initial :

$$\boxed{D_m u > m_0 g}$$

### Q4
#### Solution
Pendant le temps $I_s$, la masse d'ergol consommée est $m = D_m I_s$ et la poussée vaut $F = D_m u$. Écrire que cette poussée équivaut au poids de la masse $m$ à la surface de la Terre, $F = mg$ :

$$D_m u = D_m I_s\, g$$

$$\boxed{I_s = \frac{u}{g}}$$

(En secondes ; pour $u = 4{,}00\ \text{km}\cdot\text{s}^{-1}$, $I_s \approx 408$ s.)

### Q5
#### Solution
On élimine le temps entre (1) et $dm/dt = -D_m$ : $dv = -u\,dm/m - g\,dt$. Intégration entre $0$ et $t$, avec $v(0)=0$ et $m(0)=m_0$ :

$$\boxed{v(t) = u\ln\frac{m_0}{m(t)} - gt}$$

### Q6
#### Solution
Hors attraction terrestre ($g=0$), sur une durée $\Delta t$ faisant passer la masse de $m_i$ à $m_f$ :

$$\boxed{\Delta V = v_f - v_i = u\ln\frac{m_i}{m_f}}$$

(relation de Tsiolkovski).

### Q7
#### Solution
$u = 4{,}00\ \text{km}\cdot\text{s}^{-1}$, calculs sans pesanteur.

**Premier étage** : combustion des 100 t d'ergols, la masse passe de 134 t à 34 t (la structure de 10 t de l'étage 1 est encore en place pendant la combustion) :

$$\Delta V_1 = u\ln\frac{134}{34} \approx 5{,}49\ \text{km}\cdot\text{s}^{-1}$$

**Largage de l'étage 1** (10 t de structure vide) : masse restante 24 t.

**Second étage** : combustion des 20 t d'ergols, de 24 t à 4 t :

$$\Delta V_2 = u\ln\frac{24}{4} = u\ln 6 \approx 7{,}17\ \text{km}\cdot\text{s}^{-1}$$

**Total** :

$$\Delta V = \Delta V_1 + \Delta V_2 \approx 12{,}7\ \text{km}\cdot\text{s}^{-1}$$

**Fusée à un seul étage** (14 t de structure + 120 t d'ergols, masse finale 14 t) :

$$\Delta V' = u\ln\frac{134}{14} \approx 9{,}04\ \text{km}\cdot\text{s}^{-1}$$

**Conclusion** : l'étagement fournit 12,7 km/s au lieu de 9,04 km/s. Le gain vient du largage de la structure vide de l'étage 1 (10 t), qui n'est pas accélérée pendant la combustion du second étage — si l'on oubliait ce largage, on retomberait sur $u\ln(134/14)$, identique au cas mono-étage.

### Q8
#### Solution
Tsiolkovski : $m_0/m_f = e^{\Delta V/u}$. Avec $m_f = m_u$ (structure du vaisseau négligée) et $m_0 = m_u + m_c$ :

$$m_c = m_u\left(e^{\Delta V/u}-1\right)$$

**Propulsion chimique** ($u = 4{,}00\ \text{km}\cdot\text{s}^{-1}$, $\Delta V/u = 1{,}25$) :

$$m_{c1} = 500\,(e^{1{,}25}-1) \approx 1{,}25\times10^{3}\ \text{kg}$$

**Propulsion ionique** ($u = 20{,}0\ \text{km}\cdot\text{s}^{-1}$, $\Delta V/u = 0{,}250$) :

$$m_{c2} = 500\,(e^{0{,}25}-1) \approx 142\ \text{kg}$$

**Conclusion** : pour la même charge utile et le même $\Delta V$, le moteur ionique économise environ 1,1 t de carburant.

**I.B — Aspect énergétique (Q9–Q11).** Le vaisseau se déplace à la vitesse $v$ dans le référentiel d'étude galiléen.

### Q9
#### Solution
Pendant $dt$, la masse de gaz éjectée est $dm = D_m\,dt$ ; sa vitesse dans le référentiel d'étude est $(v-u)\,\vec{u_z}$ (vecteur $\vec{v}+\vec{u}$), d'où son énergie cinétique :

$$dE_c = \frac{1}{2}\,dm\,(v-u)^2$$

La puissance cinétique contenue dans le jet vaut donc :

$$\boxed{P_{jet} = \frac{dE_c}{dt} = \frac{1}{2}D_m(v-u)^2}$$

La puissance reçue par le vaisseau de la part de la force de poussée $F = D_m u$ (qui le déplace à la vitesse $v$) est :

$$\boxed{P_{vaisseau} = F\,v = D_m u\,v}$$

### Q10
#### Solution
Le rendement propulsif est le rapport de la puissance cinétique gagnée par le vaisseau sur la puissance totale dépensée (conversion parfaite admise, donc $P_{totale} = P_{vaisseau} + P_{jet}$) :

$$\eta = \frac{D_m u v}{D_m u v + \frac{1}{2}D_m(v-u)^2}$$

En posant $x = v/u$ et en divisant numérateur et dénominateur par $u^2$ :

$$\eta = \frac{x}{x+\frac{1}{2}(x-1)^2} = \frac{2x}{1+x^2}$$

$$\boxed{\eta(x) = \frac{2x}{1+x^2}}$$

avec $x = \dfrac{v}{u}$.

### Q11
#### Solution
$$\eta'(x) = \frac{2(1-x^2)}{(1+x^2)^2}$$

Le rendement est maximal pour $x = 1$, avec $\eta_{max} = 1$ (c'est-à-dire $v = u$). Il est nul pour $x = 0$ (c'est-à-dire $v = 0$).

**Sans calcul** : $\eta = P_{vaisseau}/(P_{vaisseau}+P_{jet}) \le 1$, avec égalité si et seulement si $P_{jet} = 0$, soit $v = u$ (le gaz éjecté est alors immobile dans le référentiel d'étude : toute la puissance part dans le vaisseau) ; et $\eta = 0$ si et seulement si $P_{vaisseau} = 0$, soit $v = 0$.

## Partie II — Limites de la propulsion chimique

### Q12
#### Solution
En régime permanent, la tranche de fluide comprise entre les sections $S_1S_2$ à $t$ et $S_1'S_2'$ à $t+dt$ a la même énergie : le premier principe appliqué à cette tranche, pour la masse $dm$ qui la traverse, s'écrit $W + Q = \Delta U + \Delta E_c + \Delta E_p$, où le travail total $W = W' + W_{pression}$ comprend le travail des forces de pression $W_{pression} = dm\,(p_1 v_1 - p_2 v_2)$ ($v$ = volume massique). En regroupant $U + pV$ sous la forme de l'enthalpie massique $h = u + pv$ :

$$\boxed{w' + q = \Delta h + \Delta e_c + \Delta e_p}$$

(où $w' = W'/dm$ et $q = Q/dm$ sont les travaux et chaleur massiques reçus « sans les forces de pression »).

### Q13
#### Solution
Dans la tuyère : transit rapide donc $q = 0$ ; pas de travail autre que celui des forces de pression donc $w' = 0$ ; altitude constante donc $\Delta e_p = 0$. La relation de Q12 devient $h + v^2/2 = \text{constante}$. Le gaz est parfait : $h = c_p T$ avec $c_p = \dfrac{\gamma R}{(\gamma-1)M}$. Entre la chambre de combustion ($T_c$, $v_c = 0$) et la sortie ($T_s$, $v_s$), en négligeant $T_s$ devant $T_c$ :

$$\frac{v_{max}^2}{2} = c_p T_c$$

$$\boxed{v_{max} = \sqrt{\frac{2\gamma}{\gamma-1}\,\frac{R\,T_c}{M}}}$$

### Q14
#### Solution
La réaction stœchiométrique $\mathrm{H_2 + \tfrac{1}{2}O_2 \to H_2O}$ produit de la vapeur d'eau : $M = 18\ \text{g}\cdot\text{mol}^{-1} = 0{,}018\ \text{kg}\cdot\text{mol}^{-1}$. Avec $\gamma = 1{,}4$ et $T_c = 3{,}0\times10^{3}$ K :

$$v_{max} = \sqrt{\frac{2\times1{,}4}{0{,}4}\times\frac{8{,}31\times3{,}0\times10^{3}}{0{,}018}} = \sqrt{7\times1{,}385\times10^{6}}$$

$$\boxed{v_{max} \approx 3{,}11\times10^{3}\ \text{m}\cdot\text{s}^{-1} \approx 3{,}1\ \text{km}\cdot\text{s}^{-1}}$$

Impulsion spécifique correspondante :

$$\boxed{I_s = \frac{v_{max}}{g} \approx 317\ \text{s}}$$

## Partie III — Le moteur plasma micro-ondes

**III.A — Principe de fonctionnement (Q15–Q22).** Le plasma est neutre, de permittivité $\varepsilon_0$ et perméabilité $\mu_0$, avec $n$ ions Xe⁺ immobiles et $n$ électrons libres (masse $m_e$, charge $-e$) par unité de volume ; il est non collisionnel et non relativiste. L'onde micro-onde a pour champ électrique $\vec{E} = E_0\,e^{i(\omega t - kx)}\,\vec{u_y}$.

### Q15
#### Solution
Inventaire des forces sur un électron libre :

- son poids $m_e g \sim 9\times10^{-30}$ N, négligeable devant la force électrique $eE$ ;
- la **force électrique de l'onde**, $-e\vec{E}$ : terme dominant ;
- la force magnétique de l'onde, $-e\,\vec{v}\wedge\vec{B}$ : de l'ordre de $(v/c)\,eE \ll eE$ puisque $v \ll c$ (plasma non relativiste) ;
- les interactions avec les autres particules (chocs, champ coulombien des ions) : négligées, le plasma étant non collisionnel et globalement neutre (ions immobiles). Le champ magnétique statique $\vec{B_0}$ n'intervient qu'à partir de la Q19.

Bilan :

$$m_e\frac{d\vec{v_e}}{dt} = -e\vec{E}$$

### Q16
#### Solution
En régime de propagation établi, on cherche $\vec{v_e} = \vec{V}\,e^{i(\omega t - kx)}$ avec $\vec{E} = E_0 e^{i(\omega t-kx)}\vec{u_y}$ :

$$i\omega m_e \vec{V} = -eE_0\,\vec{u_y}$$

$$\vec{V} = \frac{i\,eE_0}{m_e\omega}\,\vec{u_y}$$

La densité de courant volumique est $\vec{j} = -ne\,\vec{v_e} = \sigma\vec{E}$, d'où :

$$\boxed{\sigma = -i\,\frac{ne^2}{m_e\omega}}$$

(avec la convention $e^{+i\omega t}$, la conductivité est purement imaginaire négative).

### Q17
#### Solution
L'onde étant transverse ($\vec{E}$ selon $\vec{u_y}$, propagation selon $x$), $\mathrm{div}\,\vec{E} = 0$ ; l'équation de Gauss $\mathrm{div}\,\vec{E} = \rho/\varepsilon_0$ donne donc $\rho = 0$ : le plasma reste localement neutre (les $n$ ions immobiles compensent les $n$ électrons).

En notation réelle, $E = E_0\cos(\omega t - kx)$ et $j = \dfrac{ne^2}{m_e\omega}E_0\sin(\omega t-kx)$. Des équations de Maxwell, $\mathrm{rot}\,\vec{E} = -\partial\vec{B}/\partial t$ et $\mathrm{rot}\,\vec{B} = \mu_0\vec{j} + \mu_0\varepsilon_0\,\partial\vec{E}/\partial t$, avec $\mathrm{rot}(\mathrm{rot}\,\vec{E}) = \mathrm{grad}(\mathrm{div}\,\vec{E}) - \Delta\vec{E} = -\Delta\vec{E}$ :

$$\Delta\vec{E} = \mu_0\frac{\partial\vec{j}}{partial t} + \mu_0\varepsilon_0\frac{\partial^2\vec{E}}{\partial t^2}$$

En projetant sur $\vec{u_y}$ et en utilisant $\partial j/\partial t = (ne^2/m_e)E$ :

$$-k^2E = \mu_0\frac{ne^2}{m_e}E - \frac{\omega^2}{c^2}E$$

$$\boxed{k^2c^2 = \omega^2 - \omega_p^2}$$

$$\boxed{\omega_p = \sqrt{\frac{ne^2}{\varepsilon_0 m_e}}}$$

### Q18
#### Solution
La propagation exige $k$ réel, donc :

$$\boxed{\omega > \omega_p}$$

Si $\omega < \omega_p$, $k$ est imaginaire pur : l'onde est évanescente (décroissance exponentielle, réflexion totale) — elle ne se propage pas dans le plasma. ($\omega = \omega_p$ est la fréquence de coupure.)

### Q19
#### Solution
Avec seulement $\vec{B_0} = B_0\,\vec{u_z}$ :

$$m_e\frac{d\vec{v}}{dt} = -e\,\vec{v}\wedge\vec{B_0}$$

soit, en posant $\omega_c = eB_0/m_e$ :

$$\frac{dv_x}{dt} = -\omega_c v_y$$

$$\frac{dv_y}{dt} = \omega_c v_x$$

D'où $\dfrac{d^2v_x}{dt^2} = -\omega_c^2 v_x$ : si la vitesse initiale est contenue dans le plan perpendiculaire à $\vec{B_0}$ ($v_z = 0$), le mouvement est **circulaire uniforme** dans ce plan, de rayon $r = v_\perp/\omega_c$ et de période $T = 2\pi/\omega_c$, **indépendante de la vitesse**.

$$\omega_c = \frac{eB_0}{m_e} = \frac{1{,}60\times10^{-19}\times0{,}20}{9{,}11\times10^{-31}} \approx 3{,}51\times10^{10}\ \text{rad}\cdot\text{s}^{-1}$$

(soit $f_c = \omega_c/2\pi \approx 5{,}59$ GHz).

### Q20
#### Solution
L'électron décrit un cercle à la pulsation $\omega_c$ dans le plan perpendiculaire à $\vec{B_0}$. Si le champ micro-onde $\vec{E}$, de pulsation $\omega \approx \omega_c$, est polarisé dans ce plan, sa composante circulaire tournant dans le même sens que l'électron reste en phase avec sa vitesse : le travail de la force électrique $-e\vec{E}\cdot\vec{v}$ est positif en moyenne à chaque tour, et la norme de la vitesse augmente — c'est la **résonance cyclotron électronique** (chauffage ECR).

### Q21
#### Solution
L'onde micro-onde doit se propager dans le plasma (Q18 : $\omega > \omega_p$) et l'on veut la résonance $\omega \approx \omega_c$ (Q20). La densité maximale correspond à $\omega_p = \omega_c$ :

$$n_{max} = \frac{\varepsilon_0 m_e\omega_c^2}{e^2} = \frac{\varepsilon_0 B_0^2}{m_e}$$

$$n_{max} = \frac{8{,}85\times10^{-12}\times(0{,}20)^2}{9{,}11\times10^{-31}} \approx 3{,}89\times10^{17}\ \text{m}^{-3}$$

### Q22
#### Solution
Un photon micro-onde à $\omega \approx \omega_c$ a pour énergie :

$$E_{ph} = \frac{h\omega_c}{2\pi} \approx \frac{6{,}62\times10^{-34}\times3{,}51\times10^{10}}{2\pi} \approx 3{,}70\times10^{-24}\ \text{J} \approx 2{,}3\times10^{-5}\ \text{eV}$$

Cette énergie est très inférieure à l'énergie de première ionisation du xénon (12,0 eV, soit un facteur $\sim 5\times10^{5}$) : **la photo-ionisation (voie c) est impossible** à cette fréquence, sa contribution est négligeable.

**III.B — Poussée (Q23–Q27).** On néglige la masse des électrons devant celle des ions, notée $\mu$.

### Q23
#### Solution
Chaque ion Xe⁺ (charge $+e$, masse $\mu$) transporte une charge $e$ ; le débit d'ions vaut donc $I/e$. Le débit de masse de gaz propulsif est :

$$\boxed{D_m = \mu\times\frac{I}{e} = \frac{\mu I}{e}}$$

### Q24
#### Solution
Les ions entrent dans la grille accélératrice avec une vitesse nulle ; la tension $V_a$ leur fournit l'énergie cinétique :

$$\frac{1}{2}\mu v_s^2 = eV_a$$

$$v_s = \sqrt{\frac{2eV_a}{\mu}}$$

La poussée est le flux de quantité de mouvement du jet, $F = D_m v_s$ (identifiée à la force de la Q3) :

$$\boxed{F = D_m v_s = I\sqrt{\frac{2\mu V_a}{e}}}$$

### Q25
#### Solution
Le jet total est la réunion des $N$ jets élémentaires de diamètre $D$ : section totale $S = N\pi D^2/4$, donc $I = jS$. Avec la loi de Child-Langmuir $j = \dfrac{4\varepsilon_0}{9}\sqrt{\dfrac{2e}{\mu}}\,\dfrac{V_a^{3/2}}{d^2}$ et le résultat de Q24 :

$$F = jS\sqrt{\frac{2\mu V_a}{e}} = \frac{4\varepsilon_0}{9}\sqrt{\frac{2e}{\mu}}\frac{V_a^{3/2}}{d^2}\cdot\frac{N\pi D^2}{4}\cdot\sqrt{\frac{2\mu}{e}}\,V_a^{1/2}$$

Les racines $\sqrt{2e/\mu}$ et $\sqrt{2\mu/e}$ se simplifient en 2, d'où :

$$\boxed{F = \frac{2\pi}{9}\,\varepsilon_0 N D^2\,\frac{V_a^2}{d^2}}$$

### Q26
#### Solution
Masse d'un ion xénon : $\mu = M/N_A = 0{,}131/(6{,}02\times10^{23}) \approx 2{,}18\times10^{-25}$ kg. Toutes les longueurs en SI.

**Poussée** :

$$F = \frac{2\pi}{9}\times8{,}85\times10^{-12}\times2{,}20\times10^{3}\times(2{,}00\times10^{-3})^2\times\frac{700^2}{(2{,}50\times10^{-3})^2} \approx 4{,}26\times10^{-3}\ \text{N}$$

**Vitesse de sortie des ions** :

$$v_s = \sqrt{\frac{2\times1{,}60\times10^{-19}\times700}{2{,}18\times10^{-25}}} \approx 3{,}21\times10^{4}\ \text{m}\cdot\text{s}^{-1}\quad(32{,}1\ \text{km/s})$$

**Masse de xénon consommée en 90 jours** : densité de courant $j \approx 14{,}1\ \text{A}\cdot\text{m}^{-2}$, courant total $I = jN\pi D^2/4 \approx 97{,}7$ mA, débit de masse $D_m = \mu I/e \approx 1{,}33\times10^{-7}\ \text{kg}\cdot\text{s}^{-1}$, d'où :

$$m_{Xe} = D_m\times90\times24\times3600 \approx 1{,}03\ \text{kg}$$

**Puissance cinétique transmise au jet** :

$$P = \frac{1}{2}D_m v_s^2 = I V_a \approx 68{,}4\ \text{W}$$

### Q27
#### Solution
Si le jet d'ions Xe⁺ n'est pas neutralisé, le vaisseau perd des charges positives et se charge négativement : il exerce alors sur les ions émis une force d'attraction qui annule la poussée (le jet est rappelé vers le vaisseau). Un canon à électrons injecte donc des électrons dans le jet pour que l'ensemble {vaisseau + gaz émis} reste globalement neutre.

## Partie IV — Application du moteur ionique au maintien d'un satellite en orbite basse

Satellite de masse $m_s = 250$ kg en orbite circulaire basse à l'altitude $h = 300$ km, freiné par les hautes couches de l'atmosphère.

### Q28
#### Solution
En orbite circulaire de rayon $r$ : $\dfrac{m_s v^2}{r} = \dfrac{GM_T m_s}{r^2}$, donc $m_s v^2 = \dfrac{GM_T m_s}{r}$, d'où $E_p = -\dfrac{GM_T m_s}{r} = -2E_c$ et :

$$E_m = E_c + E_p = -E_c$$

$$\boxed{E_c = -E_m}$$

Le frottement atmosphérique dissipe de l'énergie mécanique ($dE_m < 0$) : $dE_c = -dE_m > 0$ — **paradoxalement, le satellite accélère en perdant de l'altitude** (il rejoint une orbite plus basse, où la vitesse orbitale $v = \sqrt{GM_T/r}$ est plus grande).

### Q29
#### Solution
$E_m = -\dfrac{GM_T m_s}{2r}$ avec $r = R_T + h = 6{,}67\times10^{6}$ m. Une perte d'altitude $\Delta h = 20$ m par révolution ($dr = -\Delta h$) correspond à :

$$\Delta E_m = -\frac{GM_T m_s\,\Delta h}{2(R_T+h)^2}$$

$$\Delta E_m \approx -\frac{6{,}67\times10^{-11}\times5{,}97\times10^{24}\times250\times20}{2\times(6{,}67\times10^{6})^2} \approx -2{,}24\times10^{4}\ \text{J}$$

(soit environ $-22{,}4$ kJ par révolution).

### Q30
#### Solution
La force de frottement moyenne s'obtient en répartissant la perte d'énergie sur la longueur d'une révolution, $2\pi r$ :

$$F_f = \frac{|\Delta E_m|}{2\pi r} \approx \frac{2{,}24\times10^{4}}{2\pi\times6{,}67\times10^{6}} \approx 5{,}34\times10^{-4}\ \text{N}$$

(avec $v = \sqrt{GM_T/r} \approx 7{,}73\times10^{3}\ \text{m}\cdot\text{s}^{-1}$ et $T = 2\pi r/v \approx 5{,}42\times10^{3}$ s, on a aussi $F_f = P/v$ avec $P = |\Delta E_m|/T \approx 4{,}12$ W).

La poussée du moteur ionique étudié (Q26) vaut $F \approx 4{,}26\times10^{-3}$ N, soit environ 8 fois la force de frottement :

$$\boxed{\text{Oui, le moteur ionique permet de maintenir l'altitude du satellite}}$$

(il peut même ne fonctionner qu'une fraction du temps, ici environ 1/8 du temps).

## Bilan

- **Cinétique de la fusée** : PFD sur le système fermé {fusée + gaz éjecté}, avec $dm = -D_m dt < 0$ ; équation $m\,dv/dt = D_m u - mg$ ; poussée $F = D_m u$, décollage si $D_m u > m_0 g$ ; impulsion spécifique $I_s = u/g$ ; formule de Tsiolkovski $\Delta V = u\ln(m_i/m_f)$ ; l'intérêt de l'étagement est le **largage des structures vides** (Q7 : 12,7 km/s contre 9,04 km/s en mono-étage).
- **Rendement propulsif** : $P_{jet} = \frac{1}{2}D_m(v-u)^2$, $P_{vaisseau} = D_m u v$, $\eta = 2x/(1+x^2)$ avec $x = v/u$ ; maximum $\eta = 1$ pour $v = u$ (le gaz est alors au repos dans le référentiel d'étude).
- **Propulsion chimique** : premier principe en régime permanent $w' + q = \Delta h + \Delta e_c + \Delta e_p$ ; détente adiabatique $v_{max} = \sqrt{2\gamma R T_c/((\gamma-1)M)}$ ; pour H₂/O₂ stœchiométrique ($M = 18$ g/mol), $v_{max} \approx 3{,}1$ km/s et $I_s \approx 317$ s — d'où l'intérêt d'une vitesse d'éjection plus grande.
- **Plasma micro-ondes** : PFD de l'électron $m_e d\vec{v_e}/dt = -e\vec{E}$ ; conductivité $\sigma = -i ne^2/(m_e\omega)$ ; relation de dispersion $k^2c^2 = \omega^2 - \omega_p^2$ avec $\omega_p^2 = ne^2/(\varepsilon_0 m_e)$ ; propagation si $\omega > \omega_p$ ; pulsation cyclotron $\omega_c = eB_0/m_e \approx 3{,}51\times10^{10}$ rad/s pour $B_0 = 0{,}20$ T, résonance à $\omega \approx \omega_c$ ; densité maximale $n_{max} = \varepsilon_0 B_0^2/m_e \approx 3{,}89\times10^{17}$ m⁻³ ; les photons micro-ondes ($\sim 2\times10^{-5}$ eV) ne peuvent pas photo-ioniser le xénon (12,0 eV).
- **Moteur ionique** : $D_m = \mu I/e$, $v_s = \sqrt{2eV_a/\mu}$, $F = I\sqrt{2\mu V_a/e}$ ; loi de Child-Langmuir donnant $F = (2\pi/9)\,\varepsilon_0 N D^2 V_a^2/d^2 \approx 4{,}26$ mN, $v_s \approx 32$ km/s, $\approx 1{,}03$ kg de xénon en 90 jours, $P \approx 68$ W ; neutralisation indispensable du jet.
- **Orbite basse** : $E_c = -E_m$ en orbite circulaire, donc le frottement (qui diminue $E_m$) **augmente** la vitesse ; perte $\Delta E_m \approx -2{,}24\times10^{4}$ J par révolution pour $\Delta h = 20$ m ; force de frottement $\approx 5{,}34\times10^{-4}$ N, très inférieure à la poussée du moteur ionique : le maintien d'altitude est assuré.

**Pré-requis à revoir** : quantité de mouvement et PFD pour un système à masse variable, premier principe ouvert en régime permanent et enthalpie, détente adiabatique d'un gaz parfait, équations de Maxwell dans un plasma conducteur et relation de dispersion, mouvement d'une charge dans un champ magnétique (pulsation cyclotron), théorème de l'énergie mécanique en orbite circulaire.

**Limites de la source** : le sujet a été fourni en extraction texte (sans OCR) ; les figures 1 et 2 sont des schémas de principe sans grandeur à y lire, aucune réponse n'en dépend.
