# Mines-Ponts PSI — Physique 1 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Première épreuve de physique du concours Mines-Ponts 2015, filière PSI (durée 3 h, calculatrice autorisée). Le sujet, « Aspects de la propulsion spatiale », comporte **30 questions** en quatre parties **très largement indépendantes** — on peut les traiter dans l'ordre ou commencer par celles où l'on est le plus à l'aise :

- **Partie I — Généralités** (Q1–Q11) : mécanique de la fusée (poussée, équation du mouvement, Tsiolkovski, étages, carburant) puis rendement propulsif. Notions mobilisées : PFD sur un système de masse variable, bilan de puissance.
- **Partie II — Limites de la propulsion chimique** (Q12–Q14) : premier principe en régime permanent, détente adiabatique d'un gaz parfait dans une tuyère, application numérique H₂/O₂. Notions : enthalpie, gaz parfait.
- **Partie III — Le moteur plasma micro-ondes** (Q15–Q27) : propagation d'une onde EM dans un plasma non collisionnel (conductivité complexe, pulsation plasma), résonance cyclotron dans $B_0$, puis poussée du moteur ionique (Child-Langmuir, bilan numérique). Notions : équations de Maxwell, mouvement d'une charge dans $\vec{B}$, loi de Child-Langmuir admise.
- **Partie IV — Maintien d'un satellite en orbite basse** (Q28–Q30) : énergie en orbite circulaire, effet du frottement atmosphérique, poussée de compensation. Notions : gravitation, énergie mécanique.

**Difficulté et gestion du temps** : 3 h pour 30 questions, soit ~6 min/question en moyenne. Les questions numériques directes (Q4, Q7, Q8, Q14, Q19, Q21, Q22, Q26, Q29, Q30) rapportent vite des points — ne pas les bâcler. Les questions de cours (Q12, Q15, Q18, Q27) demandent des phrases complètes. **Questions abordables à ne pas manquer** : Q3–Q6 (formules directes), Q10–Q11 (rendement), Q13 (détente), Q16–Q18 (plasma, très guidé par l'énoncé), Q24–Q26 (poussée), Q28–Q30 (orbite).

**Données** : toutes les constantes utiles sont données en tête d'énoncé ; applications numériques à **3 chiffres significatifs**.

**Limite de la source** : extraction texte du sujet sans OCR ; les figures 1 (fusée) et 2 (schéma du moteur) sont des schémas de principe, aucune grandeur n'y est à lire.

## Partie I — Généralités

Cette partie établit d'abord l'équation du mouvement de la fusée par un bilan de quantité de mouvement sur le système {fusée + gaz éjecté} (Q1–Q6), puis en déduit des conséquences pratiques (étages, carburant, Q7–Q8), et enfin le rendement propulsif par un bilan de puissance (Q9–Q11).

**Rappel de cours** : pour un système de masse variable, on applique le PFD au système **fermé** {fusée + gaz éjecté pendant $dt$} : les forces internes (poussée) n'interviennent pas. Le gaz éjecté pendant $dt$ a pour masse $-dm$ (avec $dm<0$) et pour vitesse, dans le référentiel terrestre, $\vec{v}(t+dt) + \vec{u}$. La formule de Tsiolkovski s'obtient en intégrant $dv = -u\,dm/m$. Côté énergie, la puissance reçue par un point d'application de la force $\vec{F}$ animé de la vitesse $\vec{v}$ est $\vec{F}\cdot\vec{v}$.

### Q1
> [!INDICATION]
> À l'instant $t+dt$, la fusée a pour masse $m+dm$ et pour vitesse $v+dv$ ; le gaz éjecté pendant $dt$ a pour masse $-dm$ (positive).

> [!INDICATION]
> Dans le référentiel terrestre, la vitesse du gaz éjecté est la composée de sa vitesse d'éjection par rapport à la fusée ($-u\,\vec{u_z}$) et de la vitesse de la fusée à $t+dt$. Tout projeter sur $\vec{u_z}$.

#### Solution
$$\vec{p_f}(t) = m\,v\,\vec{u_z}$$

$$\vec{p_f}(t+dt) = (m+dm)(v+dv)\,\vec{u_z}$$

$$\vec{p_g}(t+dt) = (-dm)\,(v+dv-u)\,\vec{u_z}$$

### Q2
> [!INDICATION]
> PFD sur le système fermé {fusée + gaz} : seules les forces extérieures comptent, ici le poids $-mg\,\vec{u_z}$. Écrire la différence $(\vec{p_f}+\vec{p_g})(t+dt) - (\vec{p_f}+\vec{p_g})(t)$ au premier ordre en $dt$.

> [!INDICATION]
> Utiliser $dm/dt = -D_m$ pour éliminer $dm/dt$.

#### Solution
$$\vec{p_f}(t+dt)+\vec{p_g}(t+dt)-\vec{p_f}(t) = \big[m\,dv + u\,dm\big]\vec{u_z}$$

Le PFD donne $m\,dv/dt + u\,dm/dt = -mg$, soit avec $dm/dt = -D_m$, l'équation (1) :

$$\boxed{m\frac{dv}{dt} = D_m u - mg}$$

> [!PIEGE]
> Le signe de $dm$ : la masse de la fusée **diminue**, $dm = -D_m dt < 0$. C'est ce qui fait apparaître $+D_m u$ (et non $-D_m u$) dans la poussée.

### Q3
> [!INDICATION]
> Lire directement l'intensité de la poussée dans le membre de droite de (1) ; la condition de décollage s'écrit à $t = 0$ avec la masse initiale $m_0$.

#### Solution
$$F = D_m\,u$$

$$\boxed{D_m u > m_0 g}$$

### Q4
> [!INDICATION]
> Pendant le temps $I_s$, la masse d'ergol consommée est $m = D_m I_s$ ; écrire que la poussée $F = D_m u$ égale le poids $mg$ de cette masse.

#### Solution
$$D_m u = D_m I_s\, g$$

$$\boxed{I_s = \frac{u}{g}}$$

(Unité : la seconde. Pour $u = 4{,}00\ \text{km}\cdot\text{s}^{-1}$, $I_s \approx 408$ s.)

### Q5
> [!INDICATION]
> Éliminer $dt$ entre (1) et $dm/dt = -D_m$ pour obtenir $dv$ en fonction de $dm$ et $dt$, puis intégrer de $0$ à $t$ avec $v(0)=0$, $m(0)=m_0$.

#### Solution
$$dv = -u\,\frac{dm}{m} - g\,dt$$

$$\boxed{v(t) = u\ln\frac{m_0}{m(t)} - gt}$$

> [!METHODE]
> Fusée avec pesanteur : la vitesse est la somme du terme de Tsiolkovski $u\ln(m_0/m)$ et du terme de chute libre $-gt$. Retenez la structure de la formule.

### Q6
> [!INDICATION]
> Reprendre l'intégration de Q5 avec $g = 0$, entre une masse initiale $m_i$ et une masse finale $m_f$.

#### Solution
$$\boxed{\Delta V = v_f - v_i = u\ln\frac{m_i}{m_f}}$$

(relation de Tsiolkovski).

### Q7
> [!INDICATION]
> Appliquer Tsiolkovski étage par étage. Attention : pendant la combustion de l'étage 1, sa structure (10 t) est encore en place ; elle n'est larguée qu'à la fin de la combustion.

> [!INDICATION]
> Masses : 134 t → 34 t pendant l'étage 1 (100 t brûlés) ; largage de 10 t ; puis 24 t → 4 t pendant l'étage 2 (20 t brûlés). Comparer à un seul étage de 134 t à 14 t.

#### Solution
$$\Delta V_1 = u\ln\frac{134}{34} \approx 5{,}49\ \text{km}\cdot\text{s}^{-1}$$

$$\Delta V_2 = u\ln\frac{24}{4} = u\ln 6 \approx 7{,}17\ \text{km}\cdot\text{s}^{-1}$$

$$\Delta V = \Delta V_1 + \Delta V_2 \approx 12{,}7\ \text{km}\cdot\text{s}^{-1}$$

Mono-étage (14 t structure + 120 t ergols) :

$$\Delta V' = u\ln\frac{134}{14} \approx 9{,}04\ \text{km}\cdot\text{s}^{-1}$$

**Conclusion** : l'étagement fournit 12,7 km/s au lieu de 9,04 km/s. Le gain vient du **largage de la structure vide de l'étage 1**, qui n'est pas accélérée pendant la seconde combustion. (Sans largage, on retomberait sur $u\ln(134/14)$ : c'est précisément le largage qui fait la différence.)

> [!PIEGE]
> Ne pas écrire $\Delta V_2 = u\ln(34/14)$ : après le largage, la masse de départ de l'étage 2 est 24 t, pas 34 t.

### Q8
> [!INDICATION]
> Inverser Tsiolkovski : $m_0/m_f = e^{\Delta V/u}$, avec $m_f = m_u$ et $m_0 = m_u + m_c$. Deux applications numériques ($u = 4{,}00$ puis $20{,}0$ km/s).

#### Solution
$$m_c = m_u\left(e^{\Delta V/u}-1\right)$$

$$m_{c1} = 500\,(e^{1{,}25}-1) \approx 1{,}25\times10^{3}\ \text{kg}\quad\text{(chimique)}$$

$$m_{c2} = 500\,(e^{0{,}25}-1) \approx 142\ \text{kg}\quad\text{(ionique)}$$

Le moteur ionique économise environ 1,1 t de carburant pour la même mission.

### Q9
> [!INDICATION]
> Dans le référentiel d'étude, la vitesse du gaz éjecté pendant $dt$ (masse $dm = D_m dt$) est $v-u$ : son énergie cinétique est $\frac{1}{2}dm(v-u)^2$, d'où $P_{jet} = dE_c/dt$.

> [!INDICATION]
> La puissance reçue par le vaisseau de la poussée $F = D_m u$ est $P = F\,v$.

#### Solution
$$\boxed{P_{jet} = \frac{1}{2}D_m(v-u)^2}$$

$$\boxed{P_{vaisseau} = D_m u\,v}$$

### Q10
> [!INDICATION]
> $\eta = P_{vaisseau}/(P_{vaisseau}+P_{jet})$ (conversion parfaite). Poser $x = v/u$, diviser numérateur et dénominateur par $u^2$, simplifier.

#### Solution
$$\eta = \frac{D_m u v}{D_m u v + \frac{1}{2}D_m(v-u)^2} = \frac{x}{x+\frac{1}{2}(x-1)^2}$$

$$\boxed{\eta(x) = \frac{2x}{1+x^2}}$$

avec $x = \dfrac{v}{u}$.

### Q11
> [!INDICATION]
> Dériver $\eta(x)$ par rapport à $x$ pour le maximum. Pour les valeurs nulles, discuter directement $P_{jet} = 0$ et $P_{vaisseau} = 0$.

#### Solution
$$\eta'(x) = \frac{2(1-x^2)}{(1+x^2)^2}$$

Maximum en $x = 1$ ($v = u$) : $\eta_{max} = 1$. Nul en $x = 0$ ($v = 0$).

Sans calcul : $\eta \le 1$ avec égalité ssi $P_{jet} = 0$ ssi $v = u$ (le gaz éjecté est alors immobile dans le référentiel d'étude) ; $\eta = 0$ ssi $P_{vaisseau} = 0$ ssi $v = 0$.

#### Compléments de cours — Partie I (fusée et rendement)

**Poussée et équation de la fusée.** Pour un système {fusée + gaz éjecté pendant $dt$}, le PFD s'écrit $d\vec{p}/dt = \vec{F}_{ext}$ ; avec $dm/dt = -D_m$ et vitesse d'éjection relative $\vec{u}$, on obtient $m\,d\vec{v}/dt = D_m\vec{u} + \vec{F}_{ext}$ (ici $\vec{F}_{ext} = -mg\,\vec{u_z}$). La poussée est $\vec{F} = D_m\vec{u}$ : elle vaut le débit de masse fois la vitesse d'éjection. L'impulsion spécifique $I_s = u/g$ est le temps pendant lequel 1 kg d'ergol fournit une poussée de 9,81 N.

**Tsiolkovski et étagement.** Sans pesanteur, $\Delta V = u\ln(m_i/m_f)$ : seule compte la **raison de masse**. L'étagement augmente le $\Delta V$ parce que la structure vide d'un étage largué n'est pas entraînée par les étages suivants — avec les masses de Q7, 12,7 km/s contre 9,04 km/s en mono-étage.

**Rendement propulsif.** Bilan de puissance dans le référentiel d'étude : le vaisseau reçoit $P_{vaisseau} = Fv = D_m u v$, le jet emporte $P_{jet} = \frac{1}{2}D_m(v-u)^2$. Le rendement $\eta = 2x/(1+x^2)$ ($x = v/u$) vaut 1 pour $v = u$ : le gaz éjecté est alors au repos dans le référentiel d'étude, aucune énergie cinétique n'est « perdue » dans le jet.

## Partie II — Limites de la propulsion chimique

Cette partie relie la vitesse d'éjection maximale d'un moteur chimique à la température de combustion, via le premier principe en régime permanent appliqué à l'écoulement dans la tuyère.

**Rappel de cours** : premier principe pour un écoulement en régime permanent à travers un volume de contrôle : $w' + q = \Delta h + \Delta e_c + \Delta e_p$ (formes massiques), où $h = u + pv$ est l'enthalpie massique et $w'$ le travail massique « sans les forces de pression » (le travail des forces de pression fait passer $u$ à $h$). Gaz parfait : $h = c_p T$, $c_p = \gamma R/((\gamma-1)M)$ ; détente adiabatique réversible : $T^{\gamma}p^{1-\gamma} = \text{cste}$, et le théorème de Bernoulli compressible s'écrit $h + v^2/2 = \text{cste}$.

### Q12
> [!INDICATION]
> Premier principe pour la tranche entre $t$ et $t+dt$ ; en régime permanent, son énergie ne change pas. Le travail des forces de pression aux sections d'entrée/sortie fait apparaître $p_1v_1 - p_2v_2$ par unité de masse, qu'on regroupe avec l'énergie interne pour former l'enthalpie $h = u + pv$.

#### Solution
Pour la masse $dm$ qui traverse, $W' + Q + dm(p_1v_1 - p_2v_2) = dm(\Delta u + \Delta e_c + \Delta e_p)$, d'où en massique :

$$\boxed{w' + q = \Delta h + \Delta e_c + \Delta e_p}$$

### Q13
> [!INDICATION]
> Dans la tuyère : $q = 0$ (transit rapide, adiabatique), $w' = 0$ (pas de pièce mobile), $\Delta e_p = 0$ (altitude constante). Il reste $h + v^2/2 = \text{cste}$. Entre la chambre ($T_c$, $v_c=0$) et la sortie, négliger $T_s$ devant $T_c$.

#### Solution
$$\frac{v_{max}^2}{2} = c_p T_c = \frac{\gamma R}{(\gamma-1)M}T_c$$

$$\boxed{v_{max} = \sqrt{\frac{2\gamma}{\gamma-1}\,\frac{R\,T_c}{M}}}$$

### Q14
> [!INDICATION]
> La réaction stœchiométrique H₂ + ½O₂ → H₂O donne de la vapeur d'eau : $M = 18$ g/mol. Calculer $v_{max}$ puis $I_s = v_{max}/g$.

#### Solution
$$v_{max} = \sqrt{\frac{2\times1{,}4}{0{,}4}\times\frac{8{,}31\times3{,}0\times10^{3}}{0{,}018}} = \sqrt{7\times1{,}385\times10^{6}}$$

$$\boxed{v_{max} \approx 3{,}11\times10^{3}\ \text{m}\cdot\text{s}^{-1} \approx 3{,}1\ \text{km}\cdot\text{s}^{-1}}$$

$$\boxed{I_s = \frac{v_{max}}{g} \approx 317\ \text{s}}$$

> [!METHODE]
> Ordre de grandeur à retenir : un moteur chimique (H₂/O₂, $T_c \sim 3000$ K) éjecte à ~3 km/s, soit $I_s \sim 300$ s. C'est cette limite qui motive les moteurs ioniques (Q24–Q26 : ~32 km/s).

#### Compléments de cours — Partie II (thermodynamique de l'écoulement)

**Premier principe ouvert en régime permanent.** Pour un écoulement permanent à travers un volume de contrôle, le premier principe s'écrit, en massique, $w' + q = \Delta h + \Delta e_c + \Delta e_p$ : le travail des forces de pression est « caché » dans l'enthalpie $h = u + pv$. C'est la forme directement utilisable en tuyère.

**Détente adiabatique d'un gaz parfait.** Avec $q = 0$, $w' = 0$, $\Delta e_p = 0$ : $h + v^2/2 = \text{cste}$, soit $c_p T + v^2/2 = \text{cste}$. La vitesse maximale (sortie à $T_s \approx 0$) vaut $v_{max} = \sqrt{2c_pT_c} = \sqrt{2\gamma R T_c/((\gamma-1)M)}$ — elle ne dépend que de la température de chambre et de la masse molaire des gaz brûlés.

## Partie III — Le moteur plasma micro-ondes

**III.A — Principe (Q15–Q22).** On étudie d'abord la réponse du plasma (électrons libres, ions immobiles) à l'onde micro-onde, puis l'effet du champ magnétique statique $\vec{B_0}$ (résonance cyclotron).

**Rappel de cours** : équations de Maxwell dans un milieu conducteur : $\mathrm{div}\,\vec{E} = \rho/\varepsilon_0$, $\mathrm{rot}\,\vec{E} = -\partial\vec{B}/\partial t$, $\mathrm{rot}\,\vec{B} = \mu_0\vec{j} + \mu_0\varepsilon_0\partial\vec{E}/\partial t$. En notation complexe avec la convention $e^{+i\omega t}$, une dérivée temporelle remplace $\partial_t$ par $i\omega$. Charge dans un champ magnétique : $m\,d\vec{v}/dt = q\vec{v}\wedge\vec{B}$, pulsation cyclotron $\omega_c = |q|B/m$, période $T = 2\pi/\omega_c$ indépendante de la vitesse. Énergie d'un photon : $E = h\nu = \hbar\omega$.

### Q15
> [!INDICATION]
> Inventaire : poids, force électrique de l'onde $-e\vec{E}$, force magnétique de l'onde $-e\vec{v}\wedge\vec{B}$, interactions avec les autres particules. Comparer les ordres de grandeur ($m_e g$ vs $eE$ ; $v/c$ pour la force magnétique ; hypothèse de plasma non collisionnel).

#### Solution
Seule la force électrique de l'onde est à retenir :

$$m_e\frac{d\vec{v_e}}{dt} = -e\vec{E}$$

(poids $\sim 9\times10^{-30}$ N négligeable ; force magnétique de l'onde $\sim (v/c)eE \ll eE$ car $v\ll c$ ; collisions négligées).

### Q16
> [!INDICATION]
> Régime établi : chercher $\vec{v_e} = \vec{V}e^{i(\omega t-kx)}$. Le PFD complexe donne $i\omega m_e\vec{V} = -e\vec{E}$. La densité de courant est $\vec{j} = -ne\vec{v_e}$ (les ions sont immobiles).

#### Solution
$$\vec{V} = \frac{i\,eE_0}{m_e\omega}\,\vec{u_y}$$

$$\boxed{\sigma = -i\,\frac{ne^2}{m_e\omega}}$$

> [!PIEGE]
> Avec la convention $e^{+i\omega t}$ de l'énoncé, $\sigma$ est imaginaire **négative** ($-i$). Avec la convention $e^{-i\omega t}$, le signe serait inversé.

### Q17
> [!INDICATION]
> L'onde est transverse ($\vec{E}$ selon $\vec{u_y}$, propagation selon $x$) donc $\mathrm{div}\,\vec{E}=0$ ; par Gauss, $\rho=0$ : le plasma reste neutre. Équation de propagation : combiner $\mathrm{rot}\,\vec{E} = -\partial_t\vec{B}$ et $\mathrm{rot}\,\vec{B} = \mu_0\vec{j}+\mu_0\varepsilon_0\partial_t\vec{E}$ via $\mathrm{rot}(\mathrm{rot}\,\vec{E}) = \mathrm{grad}(\mathrm{div}\,\vec{E})-\Delta\vec{E}$.

> [!INDICATION]
> En réel, $\partial j/\partial t = (ne^2/m_e)E$ ; projeter sur $\vec{u_y}$ pour obtenir la relation de dispersion, et identifier $\omega_p^2 = ne^2/(\varepsilon_0 m_e)$.

#### Solution
$$\Delta\vec{E} = \mu_0\frac{\partial\vec{j}}{\partial t} + \mu_0\varepsilon_0\frac{\partial^2\vec{E}}{\partial t^2}$$

$$-k^2E = \mu_0\frac{ne^2}{m_e}E - \frac{\omega^2}{c^2}E$$

$$\boxed{k^2c^2 = \omega^2 - \omega_p^2}$$

$$\boxed{\omega_p = \sqrt{\frac{ne^2}{\varepsilon_0 m_e}}}$$

### Q18
> [!INDICATION]
> La propagation suppose $k$ réel ; discuter selon le signe de $\omega^2 - \omega_p^2$. Que devient une onde pour laquelle $k$ est imaginaire pur ?

#### Solution
Propagation si :

$$\boxed{\omega > \omega_p}$$

Si $\omega < \omega_p$ : $k$ imaginaire pur, l'onde est évanescente (décroissance exponentielle, réflexion) — elle ne se propage pas dans le plasma. $\omega_p$ est la fréquence de coupure (pulsation plasma).

### Q19
> [!INDICATION]
> PFD avec $-e\,\vec{v}\wedge B_0\vec{u_z}$ ; poser $\omega_c = eB_0/m_e$ ; montrer que $v_x$ vérifie $d^2v_x/dt^2 = -\omega_c^2 v_x$. Si $v_z(0)=0$, le mouvement est circulaire uniforme : rayon $v_\perp/\omega_c$, période $T = 2\pi/\omega_c$ indépendante de $v$.

#### Solution
$$\frac{dv_x}{dt} = -\omega_c v_y$$

$$\frac{dv_y}{dt} = \omega_c v_x$$

$$\omega_c = \frac{eB_0}{m_e} = \frac{1{,}60\times10^{-19}\times0{,}20}{9{,}11\times10^{-31}} \approx 3{,}51\times10^{10}\ \text{rad}\cdot\text{s}^{-1}$$

(soit $f_c \approx 5{,}59$ GHz ; $T = 2\pi/\omega_c \approx 1{,}79\times10^{-10}$ s).

### Q20
> [!INDICATION]
> L'électron tourne à $\omega_c$ dans le plan $\perp\vec{B_0}$. Si $\omega \approx \omega_c$, la composante de $\vec{E}$ tournant dans le même sens que l'électron reste en phase avec sa vitesse : quel est le signe du travail de $-e\vec{E}$ à chaque tour ?

#### Solution
À la résonance $\omega \approx \omega_c$, le champ électrique tournant (composante co-rotative de l'onde polarisée dans le plan) fournit à chaque tour un travail positif : la norme de la vitesse de l'électron augmente — c'est le chauffage par résonance cyclotron électronique (ECR).

### Q21
> [!INDICATION]
> L'onde doit se propager (Q18 : $\omega_p < \omega$) et l'on veut $\omega \approx \omega_c$ (Q20). La densité maximale correspond à $\omega_p = \omega_c$ ; utiliser $\omega_c = eB_0/m_e$ pour éliminer $\omega_c$.

#### Solution
$$n_{max} = \frac{\varepsilon_0 m_e\omega_c^2}{e^2} = \frac{\varepsilon_0 B_0^2}{m_e}$$

$$n_{max} = \frac{8{,}85\times10^{-12}\times(0{,}20)^2}{9{,}11\times10^{-31}} \approx 3{,}89\times10^{17}\ \text{m}^{-3}$$

### Q22
> [!INDICATION]
> Énergie d'un photon micro-onde à $\omega \approx \omega_c$ : $E_{ph} = h\omega_c/(2\pi)$ ; convertir en eV ($1$ eV $= 1{,}60\times10^{-19}$ J) et comparer à 12,0 eV.

#### Solution
$$E_{ph} = \frac{h\omega_c}{2\pi} \approx \frac{6{,}62\times10^{-34}\times3{,}51\times10^{10}}{2\pi} \approx 3{,}70\times10^{-24}\ \text{J} \approx 2{,}3\times10^{-5}\ \text{eV}$$

$2{,}3\times10^{-5}$ eV $\ll 12{,}0$ eV (facteur $\sim 5\times10^{5}$) : **non**, la photo-ionisation (voie c) est impossible à cette fréquence ; sa contribution est négligeable.

**III.B — Poussée (Q23–Q27).** Les ions Xe⁺ (masse $\mu$, charge $+e$) sont accélérés par la grille portée à la tension $V_a$.

### Q23
> [!INDICATION]
> Le courant $I$ est le débit de charges : chaque ion apporte $e$, donc le débit d'ions vaut $I/e$. Chaque ion a la masse $\mu$.

#### Solution
$$\boxed{D_m = \frac{\mu I}{e}}$$

### Q24
> [!INDICATION]
> Énergie cinétique gagnée dans la grille : $\frac{1}{2}\mu v_s^2 = eV_a$. La poussée est le flux de quantité de mouvement du jet : $F = D_m v_s$. Combiner avec Q23.

#### Solution
$$v_s = \sqrt{\frac{2eV_a}{\mu}}$$

$$\boxed{F = D_m v_s = I\sqrt{\frac{2\mu V_a}{e}}}$$

### Q25
> [!INDICATION]
> Le courant total est $I = j \times S_{totale}$ avec $S_{totale} = N\pi D^2/4$ (N trous de diamètre $D$). Injecter la loi de Child-Langmuir et le Q24 ; les facteurs $\sqrt{2e/\mu}$ et $\sqrt{2\mu/e}$ se simplifient.

#### Solution
$$F = \frac{4\varepsilon_0}{9}\sqrt{\frac{2e}{\mu}}\frac{V_a^{3/2}}{d^2}\cdot\frac{N\pi D^2}{4}\cdot\sqrt{\frac{2\mu}{e}}\,V_a^{1/2}$$

$$\boxed{F = \frac{2\pi}{9}\,\varepsilon_0 N D^2\,\frac{V_a^2}{d^2}}$$

> [!PIEGE]
> Unités : passer mm en m **avant** le calcul ($D = 2{,}00\times10^{-3}$ m, $d = 2{,}50\times10^{-3}$ m).

### Q26
> [!INDICATION]
> $\mu = M/N_A$ avec $M = 131$ g/mol. Calculer $F$ (Q25), $v_s$ (Q24), puis $j$, $I = jN\pi D^2/4$, $D_m = \mu I/e$, la masse sur 90 jours ($90\times24\times3600$ s), et la puissance cinétique $P = \frac{1}{2}D_m v_s^2$.

#### Solution
$\mu \approx 2{,}18\times10^{-25}$ kg.

$$F \approx 4{,}26\times10^{-3}\ \text{N}$$

$$v_s = \sqrt{\frac{2\times1{,}60\times10^{-19}\times700}{2{,}18\times10^{-25}}} \approx 3{,}21\times10^{4}\ \text{m}\cdot\text{s}^{-1}\ (32{,}1\ \text{km/s})$$

$j \approx 14{,}1\ \text{A}\cdot\text{m}^{-2}$, $I \approx 97{,}7$ mA, $D_m \approx 1{,}33\times10^{-7}\ \text{kg}\cdot\text{s}^{-1}$ :

$$m_{Xe} = D_m\times90\times24\times3600 \approx 1{,}03\ \text{kg}$$

$$P = \frac{1}{2}D_m v_s^2 = I V_a \approx 68{,}4\ \text{W}$$

> [!METHODE]
> Astuce de vérification : $P = \frac{1}{2}D_m v_s^2 = \frac{1}{2}(\mu I/e)(2eV_a/\mu) = IV_a$ — la puissance cinétique du jet égale la puissance électrique $IV_a$ de la grille.

### Q27
> [!INDICATION]
> Sans neutralisation, quelles charges quittent le vaisseau ? Quelle charge le vaisseau acquiert-il, et quelle conséquence sur le jet émis ?

#### Solution
Les ions Xe⁺ emportent des charges positives : le vaisseau se charge **négativement** et exerce sur le jet une attraction qui annule la poussée. Le canon à électrons de neutralisation injecte des électrons dans le jet pour que l'ensemble {vaisseau + gaz émis} reste globalement neutre.

#### Compléments de cours — Partie III (plasma et moteur ionique)

**Onde dans un plasma froid non collisionnel.** PFD de l'électron $m_e\partial_t\vec{v_e} = -e\vec{E}$ ; en régime sinusoïdal, $\vec{j} = \sigma\vec{E}$ avec $\sigma = -i ne^2/(m_e\omega)$ (convention $e^{+i\omega t}$). L'équation de propagation $\Delta\vec{E} = \mu_0\partial_t\vec{j} + c^{-2}\partial_t^2\vec{E}$ donne la relation de dispersion $k^2c^2 = \omega^2 - \omega_p^2$ : le plasma est un **milieu passe-haut** de fréquence de coupure $f_p = \omega_p/2\pi$ ; en dessous, l'onde est évanescente (réflexion).

**Résonance cyclotron.** Dans $\vec{B_0}$, l'électron décrit un cercle à $\omega_c = eB_0/m_e$ (période indépendante de la vitesse). Une onde polarisée circulairement dans le plan, à $\omega \approx \omega_c$, reste en phase avec l'électron et l'accélère : c'est le chauffage ECR, qui justifie les aimants permanents du moteur. La condition de propagation $\omega_p < \omega \approx \omega_c$ borne la densité à $n_{max} = \varepsilon_0 B_0^2/m_e$. Les photons à $\omega_c$ ont une énergie $\hbar\omega_c \sim 10^{-5}$ eV, très inférieure aux 12 eV d'ionisation du xénon : pas de photo-ionisation micro-onde.

**Poussée du moteur ionique.** $D_m = \mu I/e$ ; accélération dans la grille : $v_s = \sqrt{2eV_a/\mu}$ ; poussée $F = D_m v_s = I\sqrt{2\mu V_a/e}$. Avec Child-Langmuir $j = (4\varepsilon_0/9)\sqrt{2e/\mu}\,V_a^{3/2}/d^2$ et $N$ trous de diamètre $D$ : $F = (2\pi/9)\varepsilon_0 N D^2 V_a^2/d^2$. Le jet d'ions doit être neutralisé (canon à électrons), sinon le vaisseau se charge et rappelle le jet.

## Partie IV — Application du moteur ionique au maintien d'un satellite en orbite basse

**Rappel de cours** : en orbite circulaire de rayon $r$ autour de la Terre, $v^2 = GM_T/r$ et $E_p = -GM_T m_s/r = -2E_c$, donc $E_m = -E_c$ et $E_m = -GM_T m_s/(2r)$. Un frottement dissipatif fait diminuer $E_m$ : le satellite descend, et sa vitesse augmente.

### Q28
> [!INDICATION]
> Écrire la relation entre $E_c$ et $E_p$ en orbite circulaire (loi des aires / PFD : $m_sv^2/r = GM_Tm_s/r^2$). En déduire $E_c = -E_m$, puis discuter le signe de $dE_c$ quand le frottement fait diminuer $E_m$.

#### Solution
$E_p = -2E_c$, donc $E_m = -E_c$ :

$$\boxed{E_c = -E_m}$$

Le frottement fait $dE_m < 0$, donc $dE_c = -dE_m > 0$ : **le freinage entraîne une augmentation de la vitesse** — le satellite « tombe » sur une orbite plus basse, où $v = \sqrt{GM_T/r}$ est plus grande.

### Q29
> [!INDICATION]
> $E_m = -GM_T m_s/(2r)$ avec $r = R_T + h$ ; une perte $\Delta h$ par révolution donne $dr = -\Delta h$ : linéariser (ou dériver) $E_m(r)$. Attention au signe.

#### Solution
$$\Delta E_m = -\frac{GM_T m_s\,\Delta h}{2(R_T+h)^2}$$

$$\Delta E_m \approx -\frac{6{,}67\times10^{-11}\times5{,}97\times10^{24}\times250\times20}{2\times(6{,}67\times10^{6})^2} \approx -2{,}24\times10^{4}\ \text{J}$$

(−22,4 kJ par révolution ; l'énergie mécanique **diminue** à cause du frottement.)

> [!PIEGE]
> Le signe : perdre de l'altitude ($dr<0$) sur $E_m = -GMm/(2r)$ (fonction croissante de $r$) fait diminuer $E_m$.

### Q30
> [!INDICATION]
> La force de frottement moyenne sur une révolution vaut $F_f = |\Delta E_m|/(2\pi r)$ (travail résistant sur la longueur de l'orbite). Comparer à la poussée du moteur ionique calculée en Q26.

#### Solution
$$F_f = \frac{2{,}24\times10^{4}}{2\pi\times6{,}67\times10^{6}} \approx 5{,}34\times10^{-4}\ \text{N}$$

(avec $v \approx 7{,}73\times10^{3}\ \text{m}\cdot\text{s}^{-1}$, $T \approx 5{,}42\times10^{3}$ s, $P = |\Delta E_m|/T \approx 4{,}12$ W, on a $F_f = P/v$).

Poussée du moteur (Q26) : $F \approx 4{,}26\times10^{-3}$ N, soit environ $8\,F_f$ :

$$\boxed{\text{Oui, le moteur ionique permet de maintenir l'altitude du satellite}}$$

(il peut même fonctionner par intermittence, ~1/8 du temps).

#### Compléments de cours — Partie IV (orbite basse et frottement)

**Énergie en orbite circulaire.** $E_c = GMm/(2r)$, $E_p = -GMm/r$, $E_m = -GMm/(2r) = -E_c$. Toute dissipation d'énergie fait diminuer $E_m$ : le rayon diminue et la vitesse $v = \sqrt{GMm/r}$ **augmente** — c'est le paradoxe du freinage orbital.

**Bilan par révolution.** Si le frottement fait perdre $\Delta h$ d'altitude par tour, la perte d'énergie mécanique vaut $|\Delta E_m| = GMm\,\Delta h/(2r^2)$, et la force de frottement moyenne $F_f = |\Delta E_m|/(2\pi r)$ (travail résistant sur un tour). Ici $F_f \approx 0{,}53$ mN, très inférieure à la poussée ~4,3 mN du moteur ionique : celui-ci compense largement la traînée atmosphérique.

## Bilan

**Méthodes à retenir** :

- **Fusée** : PFD sur le système fermé {fusée + gaz éjecté}, $dm = -D_m dt < 0$ ; poussée $F = D_m u$ (Q1–Q3) ; $I_s = u/g$ (Q4) ; intégration $v(t) = u\ln(m_0/m) - gt$ (Q5) ; Tsiolkovski $\Delta V = u\ln(m_i/m_f)$ (Q6) ; l'étagement gagne parce qu'on largue les structures vides (Q7) ; la masse de carburant se déduit de $e^{\Delta V/u}$ (Q8).
- **Rendement propulsif** : $P_{jet} = \frac{1}{2}D_m(v-u)^2$, $P_{vaisseau} = D_m u v$ ; $\eta = 2x/(1+x^2)$, $x = v/u$, maximum 1 pour $v = u$ (Q9–Q11).
- **Tuyère chimique** : $w'+q = \Delta h+\Delta e_c+\Delta e_p$ ; détente adiabatique $v_{max} = \sqrt{2\gamma RT_c/((\gamma-1)M)}$ ; H₂/O₂ stœchiométrique : $M = 18$ g/mol, $v_{max} \approx 3{,}1$ km/s, $I_s \approx 317$ s (Q12–Q14).
- **Plasma** : $\sigma = -ine^2/(m_e\omega)$ (convention $e^{+i\omega t}$) ; dispersion $k^2c^2 = \omega^2-\omega_p^2$, propagation si $\omega>\omega_p$ (Q15–Q18) ; cyclotron $\omega_c = eB_0/m_e$, résonance à $\omega\approx\omega_c$, $n_{max} = \varepsilon_0B_0^2/m_e \approx 3{,}89\times10^{17}$ m⁻³, photons à ~$10^{-5}$ eV : pas de photo-ionisation (Q19–Q22).
- **Moteur ionique** : $D_m = \mu I/e$, $v_s = \sqrt{2eV_a/\mu}$, $F = I\sqrt{2\mu V_a/e} = (2\pi/9)\varepsilon_0ND^2V_a^2/d^2$ (Child-Langmuir) ; valeurs Q26 : $F \approx 4{,}26$ mN, $v_s \approx 32$ km/s, 1,03 kg/90 j, $P = IV_a \approx 68$ W ; neutralisation du jet indispensable (Q23–Q27).
- **Orbite basse** : $E_c = -E_m$, le frottement accélère le satellite ; $F_f = |\Delta E_m|/(2\pi r) \approx 5{,}34\times10^{-4}$ N $\ll$ poussée du moteur : maintien d'altitude assuré (Q28–Q30).

**Pré-requis à revoir** : PFD et quantité de mouvement d'un système à masse variable ; premier principe ouvert (enthalpie) et gaz parfaits ; équations de Maxwell, ondes dans un plasma, relation de dispersion ; mouvement cyclotron d'une charge ; gravitation et énergie mécanique en orbite circulaire.

**Questions classiques transposables** : Q5–Q6 (formule de Tsiolkovski, dans tout problème de fusée) ; Q10–Q11 (rendement propulsif, discussion de $v=u$) ; Q13 (détente adiabatique en tuyère) ; Q16–Q18 (plasma : conductivité, pulsation plasma, coupure) ; Q19–Q21 (cyclotron et résonance ECR) ; Q24–Q26 (poussée ionique et Child-Langmuir) ; Q28–Q29 (orbite circulaire et frottement).

**Limites** : sujet en extraction texte sans OCR ; les figures 1–2 sont des schémas de principe, aucune grandeur n'y est lisible et aucune réponse n'en dépend.
