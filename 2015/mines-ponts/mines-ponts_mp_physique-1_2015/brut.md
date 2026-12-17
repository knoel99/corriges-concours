# Mines-Ponts MP — Physique 1 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Physique I du concours Mines-Ponts, filière MP, session 2015 (durée 3 h, calculatrice autorisée). Le sujet, intitulé « Aspects de la propulsion spatiale », comporte **30 questions** réparties en **quatre parties très largement indépendantes** :

- **Partie I — Généralités** : cinématique de la fusée (système à masse variable, équation de Tsiolkovski, fusées à étages, masse de carburant) et aspect énergétique (rendement propulsif) ;
- **Partie II — Limites de la propulsion chimique** : premier principe appliqué à une tranche de fluide en écoulement permanent, vitesse maximale d'éjection dans une tuyère adiabatique ;
- **Partie III — Moteur plasma micro-ondes** : propagation d'une onde électromagnétique dans un plasma non collisionnel (pulsation plasma, résonance cyclotron), puis poussée du moteur ionique (loi de Child-Langmuir admise) ;
- **Partie IV — Application au maintien d'un satellite en orbite basse** : énergie mécanique en orbite circulaire, pertes par frottement atmosphérique, compensation par le moteur ionique.

Notions mobilisées : principe fondamental de la dynamique pour un système ouvert, thermodynamique des écoulements en régime permanent, équations de Maxwell dans un plasma, mouvement d'une charge dans un champ magnétique, gravitation képlérienne. Applications numériques à 3 chiffres significatifs.

**Limite de la source** : les figures 1 (fusée au décollage) et 2 (schéma du moteur ionique) sont des images non lisibles dans l'extraction texte. Aucune question ne dépend de leur contenu graphique : les données géométriques utiles sont dans le texte, et la méthode est donnée partout.

## Partie I.A — Généralités : aspect cinétique, lois de vitesse

### Q1
#### Solution
La fusée a pour quantité de mouvement, à l'instant $t$ :

$$\vec{p_f}(t) = m(t)\,v(t)\,\vec{u_z}$$

et à l'instant $t+dt$, sa masse étant $m(t)-D_m\,dt$ et sa vitesse $v+dv$ :

$$\vec{p_f}(t+dt) = \bigl(m(t)-D_m\,dt\bigr)\bigl(v+dv\bigr)\,\vec{u_z}$$

Le gaz éjecté pendant $dt$ a pour masse $D_m\,dt$ ; sa vitesse dans le référentiel terrestre galiléen est $\vec{v}-\vec{u} = (v-u)\,\vec{u_z}$ (la vitesse d'éjection relative $\vec{u}=-u\,\vec{u_z}$ se retranche). D'où, au premier ordre en $dt$ :

$$\boxed{\vec{p_g}(t+dt) = D_m\,dt\,(v-u)\,\vec{u_z}}$$

### Q2
#### Solution
Le poids est la seule force extérieure à l'ensemble {fusée + gaz} (la poussée est une force intérieure). Le principe fondamental de la dynamique s'écrit :

$$\frac{d\bigl(\vec{p_f}+\vec{p_g}\bigr)}{dt} = -m(t)\,g\,\vec{u_z}$$

avec

$$\vec{p_f}(t)+\vec{p_g}(t) = m\,v\,\vec{u_z}$$

et

$$\vec{p_f}(t+dt)+\vec{p_g}(t+dt) = \Bigl[\bigl(m-D_m\,dt\bigr)(v+dv) + D_m\,dt\,(v-u)\Bigr]\,\vec{u_z}$$

En développant et en négligeant le terme du second ordre $D_m\,dt\,dv$, la différence vaut $\bigl(m\,dv - D_m\,u\,dt\bigr)\,\vec{u_z}$. Par identification :

$$\boxed{m\frac{dv}{dt} = D_m\,u - m\,g}$$

### Q3
#### Solution
Dans le second membre de (1), le terme $D_m\,u$ est l'intensité de la **force de poussée** :

$$\boxed{F = D_m\,u}$$

Au décollage ($t=0$, masse $m_0$), la fusée décolle si la poussée dépasse le poids :

$$\boxed{D_m\,u > m_0\,g}$$

### Q4
#### Solution
Pendant la durée $I_s$, la masse d'ergol consommée est $m = D_m\,I_s$ et l'impulsion fournie vaut $F\,I_s = D_m\,u\,I_s = m\,u$. Cette impulsion doit égaler l'impulsion du poids de la masse $m$ pendant le même temps, soit $m\,g\,I_s$. Il vient $m\,u = m\,g\,I_s$, donc :

$$\boxed{I_s = \frac{u}{g}}$$

### Q5
#### Solution
Avec $D_m = -\dfrac{dm}{dt}$, l'équation (1) devient $m\dfrac{dv}{dt} = -u\dfrac{dm}{dt} - m\,g$, soit $dv = -u\,\dfrac{dm}{m} - g\,dt$. En intégrant de $0$ à $t$, avec $v(0)=0$ et $m(0)=m_0$ :

$$\boxed{v(t) = u\,\ln\frac{m_0}{m(t)} - g\,t}$$

### Q6
#### Solution
Hors attraction terrestre ($g=0$), l'intégration de $dv = -u\,dm/m$ entre l'état initial $(m_i, v_i)$ et l'état final $(m_f, v_f)$ donne la **relation de Tsiolkovski** :

$$\Delta V = v_f - v_i$$

$$\boxed{\Delta V = u\,\ln\frac{m_i}{m_f}}$$

### Q7
#### Solution
Premier étage : la masse passe de $134$ t à $134-100 = 34$ t.

$$\Delta V_1 = u\,\ln\frac{134}{34}$$

$$\boxed{\Delta V_1 = 5{,}49\ \text{km}\cdot\text{s}^{-1}}$$

Second étage : la masse passe de $34$ t à $34-20 = 14$ t.

$$\Delta V_2 = u\,\ln\frac{34}{14}$$

$$\boxed{\Delta V_2 = 3{,}55\ \text{km}\cdot\text{s}^{-1}}$$

soit au total $\Delta V_{\text{2 étages}} = 9{,}04\ \text{km}\cdot\text{s}^{-1}$.

Fusée mono-étage (14 t de structure + 120 t d'ergols) : la masse passe de $134$ t à $14$ t.

$$\Delta V_{\text{mono}} = u\,\ln\frac{134}{14}$$

$$\boxed{\Delta V_{\text{mono}} = 9{,}04\ \text{km}\cdot\text{s}^{-1}}$$

**Les deux valeurs sont identiques** : à vitesse d'éjection constante, l'intérêt du découpage en étages vient de la masse de structure larguée en cours de route ; ici la masse sèche totale est la même ($14$ t $= 10+4$ t), donc le gain est nul.

### Q8
#### Solution
Avec $m_f = m_u$ (charge utile) et $m_0 = m_u + m_c$, la relation de Tsiolkovski donne $m_c = m_u\bigl(e^{\Delta V/u}-1\bigr)$.

Propulsion chimique ($u = 4{,}00\ \text{km}\cdot\text{s}^{-1}$, $\Delta V/u = 1{,}25$) :

$$m_{c1} = 500\bigl(e^{1{,}25}-1\bigr)$$

$$\boxed{m_{c1} = 1{,}25\cdot 10^{3}\ \text{kg}}$$

Propulsion ionique ($u = 20{,}0\ \text{km}\cdot\text{s}^{-1}$, $\Delta V/u = 0{,}25$) :

$$m_{c2} = 500\bigl(e^{0{,}25}-1\bigr)$$

$$\boxed{m_{c2} = 142\ \text{kg}}$$

Le moteur ionique divise la masse de carburant par environ $8{,}8$.

## Partie I.B — Généralités : aspect énergétique, rendement propulsif

### Q9
#### Solution
Dans le référentiel galiléen, le gaz éjecté pendant $dt$ (masse $dm = D_m\,dt$) a la vitesse $v-u$ selon $\vec{u_z}$. Son énergie cinétique est :

$$dE_c = \frac{1}{2}\,D_m\,dt\,(v-u)^2$$

La **puissance cinétique contenue dans le jet** vaut donc :

$$\boxed{P_{jet} = \frac{1}{2}\,D_m\,(v-u)^2}$$

La **puissance reçue par le vaisseau** de la part de la force de poussée $\vec{F} = D_m\,u\,\vec{u_z}$ est $\mathcal{P} = \vec{F}\cdot\vec{v}$ :

$$\boxed{\mathcal{P}_{vaisseau} = D_m\,u\,v}$$

### Q10
#### Solution
La puissance totale dépensée est $P_{jet} + \mathcal{P}_{vaisseau}$ (conversion parfaite admise) :

$$P_{tot} = \frac{1}{2}D_m(v-u)^2 + D_m\,u\,v$$

$$P_{tot} = \frac{1}{2}D_m\,(u^2+v^2)$$

Le rendement propulsif est $\eta = \mathcal{P}_{vaisseau}/P_{tot}$ :

$$\eta = \frac{D_m\,u\,v}{\frac{1}{2}D_m\,(u^2+v^2)}$$

$$\eta = \frac{2uv}{u^2+v^2}$$

soit, avec $x = \dfrac{v}{u}$ :

$$\boxed{\eta(x) = \frac{2x}{1+x^2}}$$

### Q11
#### Solution
La dérivée $\eta'(x) = \dfrac{2(1-x^2)}{(1+x^2)^2}$ s'annule pour $x=1$ : le rendement est **maximal, égal à 1, pour $x=1$**, c'est-à-dire $v=u$. Il est **nul pour $x=0$** (vaisseau immobile : toute la puissance part dans le jet) et tend vers 0 quand $x\to\infty$. Allure : $\eta$ croît de 0 à 1 sur $[0,1]$, décroît ensuite vers 0.

Ces résultats se retrouvent sans calcul : $(u-v)^2 \geq 0$ donne $u^2+v^2 \geq 2uv$, donc $\eta \leq 1$ avec égalité si et seulement si $u=v$ ; et $\eta = 0$ dès que $v=0$.

## Partie II — Limites de la propulsion chimique

### Q12
#### Solution
Premier principe appliqué à la tranche de fluide entre les instants $t$ et $t+dt$ : $\Delta E = W + Q$, où $W = W' + W_{pression}$ avec $W_{pression} = p_1 S_1 v_1\,dt - p_2 S_2 v_2\,dt$ (travail des forces de pression amont et aval). En régime permanent, la tranche entre $S_1'$ et $S_2'$ à $t+dt$ a la même énergie que la tranche entre $S_1$ et $S_2$ à $t$, corrigée de la masse $dm = \rho_1 S_1 v_1\,dt = \rho_2 S_2 v_2\,dt$ qui entre en $S_1$ (énergie massique $e_1$) et sort en $S_2$ (énergie massique $e_2$), avec $e = u + \frac{1}{2}v^2 + gz$ :

$$\Delta E = dm\,(e_2 - e_1)$$

En divisant par $dm$, il vient la relation entre $W'$, $Q$ et les variations d'énergie massique :

$$w' + q = \bigl(e_2 + \tfrac{p_2}{\rho_2}\bigr) - \bigl(e_1 + \tfrac{p_1}{\rho_1}\bigr)$$

$$\boxed{w' + q = h_2 - h_1}$$

où $h = e + p/\rho$ est l'enthalpie massique.

### Q13
#### Solution
Dans la tuyère : écoulement permanent, altitude constante, pas de travail autre que celui des forces de pression ($w'=0$) et transferts thermiques négligés ($q=0$). La relation de Q12 donne $h_2 = h_c$, soit, pour un gaz parfait ($h = c_p T + \frac{1}{2}v^2$ avec $c_p = \dfrac{\gamma R}{(\gamma-1)M}$) :

$$c_p T_2 + \frac{1}{2}v_2^2 = c_p T_c$$

avec $v_c = 0$. D'où $v_2^2 = 2c_p(T_c - T_2) \approx 2c_p T_c$ en négligeant $T_2$ devant $T_c$ :

$$\boxed{v_{max} = \sqrt{\frac{2\gamma R T_c}{(\gamma-1)M}}}$$

### Q14
#### Solution
La réaction stœchiométrique $2\mathrm{H_2} + \mathrm{O_2} \to 2\mathrm{H_2O}$ produit de la vapeur d'eau : $M = 18\ \mathrm{g\cdot mol^{-1}} = 1{,}8\cdot 10^{-2}\ \mathrm{kg\cdot mol^{-1}}$. Avec $\gamma = 1{,}4$, $T_c = 3{,}0\cdot 10^{3}$ K :

$$v_{max} = \sqrt{\frac{2\times 1{,}4\times 8{,}31\times 3{,}0\cdot 10^{3}}{0{,}4\times 1{,}8\cdot 10^{-2}}}$$

$$\boxed{v_{max} = 3{,}11\cdot 10^{3}\ \text{m}\cdot\text{s}^{-1}}$$

L'impulsion spécifique correspondante est $I_s = v_{max}/g$ :

$$\boxed{I_s = 317\ \text{s}}$$

## Partie III.A — Moteur plasma micro-ondes : principe de fonctionnement

### Q15
#### Solution
Inventaire des forces sur un électron libre du plasma :

- le **poids** $m_e\vec{g}$, négligeable ($m_e g \approx 9\cdot 10^{-30}$ N) devant les forces électromagnétiques ;
- la **force électrique** $-e\vec{E}$ ;
- la **force magnétique** $-e\,\vec{v_e}\wedge\vec{B}$, négligeable devant la force électrique car $\|\vec{v_e}\| \ll c$ (le rapport des deux est de l'ordre de $v_e/c$) ;
- les **forces de collision**, nulles puisque le plasma est non collisionnel.

Il reste donc, en régime de propagation :

$$\boxed{m_e\frac{d\vec{v_e}}{dt} = -e\vec{E}}$$

### Q16
#### Solution
En représentation complexe (grandeurs en $e^{j\omega t}$), avec $\vec{E} = E_0\,e^{i(\omega t - kx)}\vec{u_y}$ :

$$j\omega\,m_e\,\vec{v_e} = -e\vec{E}$$

d'où

$$\boxed{\vec{v_e} = \frac{je}{m_e\omega}\,\vec{E}}$$

La densité de courant volumique $\vec{j} = -n e\,\vec{v_e}$ (les ions sont immobiles) donne $\vec{j} = \sigma\vec{E}$ avec la **conductivité complexe** :

$$\boxed{\sigma = -j\,\frac{n e^2}{m_e\omega}}$$

### Q17
#### Solution
L'onde étant plane, $\vec{E}$ ne dépend que de $x$ et est portée par $\vec{u_y}$, donc $\mathrm{div}\,\vec{E} = 0$ : la densité volumique de charge est nulle,

$$\rho = \varepsilon_0\,\mathrm{div}\,\vec{E}$$

$$\boxed{\rho = 0}$$

ce qui traduit la neutralité électrique du plasma. En notation réelle, l'équation de Maxwell-Ampère $\mathrm{rot}\,\vec{B} = \mu_0\vec{j} + \mu_0\varepsilon_0\,\partial\vec{E}/\partial t$ combinée à $\mathrm{rot}\,\mathrm{rot}\,\vec{E} = \mathrm{grad}(\mathrm{div}\,\vec{E}) - \Delta\vec{E} = -\Delta\vec{E}$ donne l'équation de propagation :

$$\Delta\vec{E} = \mu_0\frac{\partial\vec{j}}{\partial t} + \mu_0\varepsilon_0\frac{\partial^2\vec{E}}{\partial t^2}$$

En complexe, avec $\vec{j}=\sigma\vec{E}$ et $\vec{E}\propto e^{i(\omega t-kx)}$ (soit $\Delta\to -k^2$, $\partial_t\to j\omega$) :

$$-k^2 = j\omega\mu_0\sigma - \mu_0\varepsilon_0\omega^2$$

soit, avec $\sigma = -j\,ne^2/(m_e\omega)$ et $c^2 = 1/(\mu_0\varepsilon_0)$ :

$$\omega_p^2 = \frac{n e^2}{\varepsilon_0 m_e}$$

$$\boxed{k^2 c^2 = \omega^2 - \omega_p^2}$$

qui est l'équation de dispersion faisant apparaître la **pulsation plasma** $\omega_p$.

### Q18
#### Solution
La propagation (onde plane progressive, $k$ réel) exige :

$$\boxed{\omega > \omega_p}$$

Si $\omega < \omega_p$, $k$ est purement imaginaire : l'onde est **évanescente**, son amplitude décroît exponentiellement avec $x$ et elle ne transporte pas d'énergie sur une grande distance (le plasma se comporte comme un conducteur écrantageur).

### Q19
#### Solution
Soumis au seul champ $\vec{B_0} = B_0\vec{u_z}$, l'électron vérifie :

$$\boxed{m_e\frac{d\vec{v}}{dt} = -e\,\vec{v}\wedge\vec{B_0}}$$

En projection dans le plan $(x,y)$ perpendiculaire à $\vec{B_0}$ : $m_e\,\dot v_x = -eB_0 v_y$ et $m_e\,\dot v_y = eB_0 v_x$, d'où $\ddot v_x = -\omega_c^2 v_x$ avec la **pulsation cyclotron**

$$\boxed{\omega_c = \frac{eB_0}{m_e}}$$

Le mouvement est circulaire uniforme de pulsation $\omega_c$, de rayon $r = v_\perp/\omega_c$ ; la période $T = 2\pi/\omega_c$ est **indépendante de la vitesse**.

Application numérique ($B_0 = 0{,}20$ T) :

$$\omega_c = \frac{1{,}60\cdot 10^{-19}\times 0{,}20}{9{,}11\cdot 10^{-31}}$$

$$\boxed{\omega_c = 3{,}51\cdot 10^{10}\ \text{rad}\cdot\text{s}^{-1}}$$

soit $T = 1{,}79\cdot 10^{-10}$ s.

### Q20
#### Solution
Si le champ micro-onde $\vec{E}$ (dans le plan perpendiculaire à $\vec{B_0}$) tourne à la pulsation $\omega \approx \omega_c$ dans le même sens que l'électron, la force $-e\vec{E}$ reste à chaque instant quasiment tangente à la trajectoire circulaire et de même sens que $\vec{v}$ : elle fournit un travail moteur à chaque tour. La norme de la vitesse (donc l'énergie cinétique de l'électron) augmente : c'est la **résonance cyclotron**, qui permet d'entretenir l'ionisation par des électrons de plus en plus énergétiques.

### Q21
#### Solution
La propagation de l'onde micro-onde exige $\omega > \omega_p$, soit $n < \varepsilon_0 m_e\omega^2/e^2$. Avec $\omega = \omega_c = eB_0/m_e$, la densité particulaire maximale vaut :

$$n_{max} = \frac{\varepsilon_0 m_e\omega_c^2}{e^2}$$

$$\boxed{n_{max} = \frac{\varepsilon_0 B_0^2}{m_e}}$$

$$n_{max} = \frac{8{,}85\cdot 10^{-12}\times (0{,}20)^2}{9{,}11\cdot 10^{-31}}$$

$$\boxed{n_{max} = 3{,}89\cdot 10^{17}\ \text{m}^{-3}}$$

### Q22
#### Solution
À la pulsation cyclotron, le photon micro-onde a pour fréquence $f = \omega_c/(2\pi) = 5{,}59\cdot 10^{9}$ Hz et pour énergie $E_{photon} = hf = \hbar\omega_c$ :

$$E_{photon} = 3{,}70\cdot 10^{-24}\ \text{J}$$

$$\boxed{E_{photon} = 2{,}31\cdot 10^{-5}\ \text{eV}}$$

C'est environ $5\cdot 10^{5}$ fois moins que l'énergie de première ionisation du xénon ($12{,}0$ eV) : **la photo-ionisation (voie c) est négligeable** dans cette configuration.

## Partie III.B — Moteur plasma micro-ondes : poussée

### Q23
#### Solution
Le débit d'ions (masse $\mu$ par ion) vaut $D_m/\mu$ ions par seconde ; chaque ion porte la charge $e$. L'intensité du courant ionique est donc :

$$\boxed{I = \frac{e\,D_m}{\mu}}$$

avec $\mu \approx M/N_A$ (masse d'un ion $\mathrm{Xe}^+$).

### Q24
#### Solution
Un ion accéléré de 0 à $v$ par la tension $V_a$ (théorème de l'énergie cinétique, le poids étant négligeable) vérifie :

$$\frac{1}{2}\mu v^2 = eV_a$$

d'où la vitesse de sortie :

$$\boxed{v = \sqrt{\frac{2eV_a}{\mu}}}$$

La poussée, produit du débit de masse par la vitesse d'éjection (Q3), vaut $F = D_m v$ ; avec $D_m = \mu I/e$ (Q23) :

$$F = \frac{\mu I}{e}\,v$$

$$\boxed{F = I\sqrt{\frac{2\mu V_a}{e}}}$$

### Q25
#### Solution
Le courant total est $I = jS$ avec $S = N\pi D^2/4$ (section des $N$ trous de diamètre $D$). Avec la loi de Child-Langmuir admise, $j = \dfrac{4\varepsilon_0}{9}\sqrt{\dfrac{2e}{\mu}}\,\dfrac{V_a^{3/2}}{d^2}$, et l'expression de $F$ (Q24) :

$$F = jS\sqrt{\frac{2\mu V_a}{e}}$$

$$F = \frac{8\varepsilon_0}{9}\,\frac{V_a^2}{d^2}\,S$$

soit

$$\boxed{F = \frac{2\pi\varepsilon_0 N D^2 V_a^2}{9d^2}}$$

### Q26
#### Solution
Masse d'un ion $\mathrm{Xe}^+$ : $\mu = \dfrac{0{,}131}{6{,}02\cdot 10^{23}} = 2{,}18\cdot 10^{-25}\ \mathrm{kg}$.

Vitesse de sortie des ions :

$$v = \sqrt{\frac{2\times 1{,}60\cdot 10^{-19}\times 700}{2{,}18\cdot 10^{-25}}}$$

$$\boxed{v = 3{,}21\cdot 10^{4}\ \text{m}\cdot\text{s}^{-1}}$$

Poussée :

$$F = \frac{2\pi\times 8{,}85\cdot 10^{-12}\times 2{,}20\cdot 10^{3}\times (2{,}00\cdot 10^{-3})^2\times 700^2}{9\times (2{,}50\cdot 10^{-3})^2}$$

$$\boxed{F = 4{,}26\cdot 10^{-3}\ \text{N}}$$

Densité de courant $j = 14{,}1\ \mathrm{A\cdot m^{-2}}$, section totale $S = N\pi D^2/4 = 6{,}91\cdot 10^{-3}\ \mathrm{m^2}$, donc $I = 9{,}77\cdot 10^{-2}$ A. Le débit de masse vaut $D_m = \mu I/e = 1{,}33\cdot 10^{-7}\ \mathrm{kg\cdot s^{-1}}$, d'où la masse de xénon consommée en 90 jours ($7{,}78\cdot 10^{6}$ s) :

$$m_{Xe} = D_m\times 90\times 86400$$

$$\boxed{m_{Xe} = 1{,}03\ \text{kg}}$$

Puissance cinétique totale transmise au jet :

$$P_{cin} = \frac{1}{2}D_m v^2$$

$$P_{cin} = I\,V_a$$

$$\boxed{P_{cin} = 68{,}4\ \text{W}}$$

### Q27
#### Solution
Si le jet d'ions n'était pas neutralisé, le vaisseau perdrait des charges positives et se chargerait négativement. Le champ électrique créé attirerait alors les ions émis vers l'arrière : la poussée s'annulerait et le jet serait rappelé vers le vaisseau. Un vaisseau chargé électriquement subirait de plus des interactions parasites avec son environnement (arcs électriques, perturbations des instruments). Les canons à électrons de neutralisation rendent le gaz émis globalement neutre, ce qui est indispensable au fonctionnement du moteur.

## Partie IV — Application du moteur ionique au maintien d'un satellite en orbite basse

### Q28
#### Solution
En orbite circulaire de rayon $r$, $E_p = -\dfrac{GM_t m_s}{r}$ et $E_c = \dfrac{GM_t m_s}{2r}$, donc :

$$\boxed{E_c = -E_m}$$

Le frottement atmosphérique fait diminuer l'énergie mécanique ($E_m$ devient plus négative) ; comme $E_c = -E_m$, l'énergie cinétique **augmente**, donc la vitesse $v = \sqrt{2E_c/m_s}$ augmente : paradoxalement, le freinage accélère le satellite (qui perd en même temps de l'altitude).

### Q29
#### Solution
$E_m = -\dfrac{GM_t m_s}{2r}$ avec $r = R_t + h$. Une perte d'altitude $\Delta h$ ($dr = -\Delta h$) entraîne :

$$\boxed{\Delta E_m = -\frac{GM_t m_s\,\Delta h}{2r^2}}$$

Avec $GM_t = gR_t^2 = 3{,}98\cdot 10^{14}\ \mathrm{m^3\cdot s^{-2}}$, $r = 6{,}37\cdot 10^{6}+300\cdot 10^{3} = 6{,}67\cdot 10^{6}$ m :

$$\Delta E_m = -\frac{3{,}98\cdot 10^{14}\times 250\times 20}{2\times (6{,}67\cdot 10^{6})^2}$$

$$\boxed{\Delta E_m = -2{,}24\cdot 10^{4}\ \text{J}}$$

par révolution.

### Q30
#### Solution
Pour maintenir l'altitude, il faut fournir à chaque révolution le travail $|\Delta E_m| = 2{,}24\cdot 10^{4}$ J, sur la circonférence $2\pi r$. La poussée minimale requise est :

$$F_{min} = \frac{|\Delta E_m|}{2\pi r}$$

$$F_{min} = \frac{2{,}24\cdot 10^{4}}{2\pi\times 6{,}67\cdot 10^{6}}$$

$$F_{min} = 5{,}34\cdot 10^{-4}\ \text{N}$$

$$\boxed{F_{min} = 0{,}534\ \text{mN}}$$

Le moteur ionique étudié fournit $F = 4{,}26\cdot 10^{-3}$ N $= 4{,}26$ mN, soit environ **8 fois plus** que nécessaire.

**Oui, le moteur permet de maintenir l'altitude du satellite.** (Contrôle par les puissances : période $T = 2\pi\sqrt{r^3/(gR_t^2)} = 5{,}42\cdot 10^{3}$ s, puissance dissipée par frottement $P = |\Delta E_m|/T = 4{,}12$ W, contre une puissance disponible $F v = 4{,}26\cdot 10^{-3}\times 7{,}73\cdot 10^{3} = 32{,}9$ W.)

## Bilan

- **Partie I** : PFD appliqué au système ouvert {fusée + gaz} → $m\,dv/dt = D_m u - mg$ ; poussée $F = D_m u$ ; impulsion spécifique $I_s = u/g$ ; loi de Tsiolkovski $\Delta V = u\ln(m_i/m_f)$ ; à $u$ constant, le staging n'apporte un gain que par la masse de structure larguée (Q7 : aucun gain ici, masses sèches finales identiques) ; carburant $m_c = m_u(e^{\Delta V/u}-1)$ : 1,25 t chimique contre 142 kg ionique pour $\Delta V = 5$ km/s ; rendement propulsif $\eta = 2x/(1+x^2)$ ($x=v/u$), maximal égal à 1 pour $v=u$.
- **Partie II** : premier principe en écoulement permanent → $w'+q = \Delta h$ ; tuyère adiabatique → $v_{max} = \sqrt{2\gamma R T_c/((\gamma-1)M)}$ ; pour H2/O2 à 3000 K : $v_{max} = 3{,}11\ \text{km/s}$, $I_s = 317$ s — d'où l'intérêt d'une accélération extérieure (moteur ionique).
- **Partie III** : dans le plasma non collisionnel, $\sigma = -j\,ne^2/(m_e\omega)$ et $k^2c^2 = \omega^2-\omega_p^2$ ; propagation ssi $\omega > \omega_p$ ; résonance cyclotron $\omega_c = eB_0/m_e = 3{,}51\cdot 10^{10}\ \text{rad/s}$ (à 0,20 T), densité maximale $n_{max} = \varepsilon_0 B_0^2/m_e = 3{,}89\cdot 10^{17}\ \text{m}^{-3}$ ; les photons micro-ondes ($2{,}31\cdot 10^{-5}$ eV) ne peuvent pas photo-ioniser le xénon (12 eV). Poussée du moteur ionique : $F = I\sqrt{2\mu V_a/e} = \dfrac{2\pi\varepsilon_0 N D^2 V_a^2}{9d^2} = 4{,}26$ mN, $v_{ion} = 3{,}21\cdot 10^{4}$ m/s, consommation 1,03 kg de Xe en 90 jours, puissance cinétique 68,4 W ; la neutralisation du jet par des électrons est indispensable.
- **Partie IV** : en orbite circulaire $E_c = -E_m$ (le freinage accélère le satellite) ; perte de 20 m d'altitude par tour → $\Delta E_m = -2{,}24\cdot 10^{4}$ J ; poussée requise 0,534 mN ≪ 4,26 mN : le moteur ionique suffit à maintenir l'altitude.
- **Limites** : figures 1 et 2 illisibles dans la source texte, mais aucune question n'en dépend graphiquement ; toutes les valeurs numériques ont été calculées à 3 chiffres significatifs à partir des données de l'énoncé.
