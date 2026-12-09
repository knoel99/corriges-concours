# CCINP MP — Physique-chimie 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de Physique-Chimie de la filière MP (MP2PC), session 2022 : durée 4 h, calculatrices autorisées. Le sujet s'articule autour de la première sortie extravéhiculaire d'Alexeï Leonov (18 mars 1965, vaisseau Voskhod-2) et comporte **neuf parties indépendantes**, pour **21 questions** (Q1 à Q21, avec sous-questions). C'est un sujet de révision très complet, qui balaie presque tout le programme de physique-chimie de MP.

**Découpage et notions mobilisées** :

- **Parties I–III (mécanique)** : poids apparent en référentiel non galiléen, force d'inertie centrifuge, vol parabolique (Q1–Q3) ; gravitation képlérienne (ellipse, vitesse et période sur orbite circulaire, énergie de mise en orbite avec rotation terrestre, durée de visibilité), équation de fusée avec pesanteur, loi des aires et problème de rendez-vous orbital (Q4–Q9) ;
- **Partie IV (physico-chimie)** : loi de Henry, maladie de décompression, pression de vapeur saturante et ébullition des liquides biologiques (Q10) ;
- **Partie V (électromagnétisme)** : onde plane dans un plasma (conductivité complexe, relation de dispersion, filtre passe-haut, vitesse de groupe, dispersion en modulation de fréquence), réseau d'antennes et formule des réseaux (Q11–Q12) ;
- **Parties VI–VII (thermodynamique)** : résistances thermiques (conduction, convection-rayonnement, série/parallèle) et bilan de puissance du corps humain ; diffusion thermique dans le sol, onde thermique amortie, pergélisol (Q13–Q16) ;
- **Parties VIII–IX (chimie)** : Lewis, thermochimie des combustions du méthane, bilan isobare adiabatique ; allotropie du carbone, cristallographie CFC, procédé Mond (équilibre chimique, van't Hoff, Le Chatelier) (Q17–Q21).

**Difficulté et gestion du temps** : 4 h pour 21 questions (plusieurs à sous-parties), soit environ 11 min par question en moyenne. Les questions de calcul direct (Q2, Q3b, Q4, Q6, Q7b–c, Q11g–h, Q13, Q16d–e, Q17c–d, Q19, Q20a, Q21) rapportent vite des points : les faire en priorité. Les questions de raisonnement (Q1, Q5b, Q7a, Q8, Q9, Q10, Q11a–f, Q12, Q14, Q18, Q21b) demandent des justifications courtes mais rigoureuses. **Questions abordables à ne pas laisser passer** : Q3b (formule de chute libre), Q4 (vitesse et période circulaires), Q11g (application numérique directe), Q13a–b (définitions de résistances thermiques), Q17c (enthalpie de réaction), Q19 (moyenne pondérée), Q20a (maille CFC).

**Limite de la source** : extraction texte sans OCR ; les figures 3 à 8 (orbite, relevés de positions des figures 4 et 5, trajectoires de la figure 6, réseau d'antennes figure 7, sol figure 8) sont des images sans texte. Pour les questions qui s'y appuient (Q6, Q8, Q9, Q11g, Q12), la méthode est donnée et la réponse déductible du texte, avec la limite signalée.

## Partie I — Préparation des cosmonautes

Cette partie (Q1–Q3) introduit le poids apparent en référentiel non galiléen, puis l'entraînement des cosmonautes : centrifugeuse (rotation uniforme) et vol parabolique (chute libre). **Rappel de cours** : dans un référentiel R′ en translation accélérée par rapport à un référentiel galiléen R, le PFD s'écrit $m\vec{a}_{R'} = \sum\vec{F} - m\vec{\Upsilon}_e$ ; le terme $-m\vec{\Upsilon}_e$ est la force d'inertie d'entraînement, et en rotation uniforme la force d'inertie centrifuge vaut $m\omega^2r\,\vec{u}_r$. En chute libre ($\vec{a} = \vec{g_0}$), le poids est exactement compensé par la force d'inertie dans le référentiel de l'avion : apesanteur.

### Q1
> [!INDICATION]
> Dans R galiléen, une seule force de gravitation s'exerce : l'exprimer avec le champ de pesanteur $\vec{g_0}$.

> [!INDICATION]
> Dans R′ accéléré (accélération $\vec{\Upsilon}_e$ par rapport à R), réécrire le PFD : faire apparaître la force d'inertie d'entraînement, puis définir le poids apparent comme poids + force d'inertie.

#### Solution
**Poids.** Dans le référentiel terrestre R supposé galiléen, la force de poids (force de gravitation exercée par la Terre) appliquée à une masse m est

$$\vec{P} = m\,\vec{g_0}$$

avec $\vec{g_0}$ champ de pesanteur terrestre, de norme $g_0 = 9{,}81\ \mathrm{m\cdot s^{-2}}$ au sol.

**Force d'inertie.** Si le référentiel R′ est en translation par rapport à R avec l'accélération $\vec{\Upsilon}_e$, le PFD dans R′ (non galiléen) s'écrit $m\vec{a}_{R'} = \sum\vec{F}_{\mathrm{réelles}} - m\vec{\Upsilon}_e$ : la force d'inertie d'entraînement est

$$\vec{F}_{ie} = -m\,\vec{\Upsilon}_e$$

**Poids apparent.** Dans R′, on définit le poids apparent comme la résultante du poids et de la force d'inertie d'entraînement :

$$\vec{P}_{\mathrm{app}} = \vec{P} + \vec{F}_{ie} = m\left(\vec{g_0} - \vec{\Upsilon}_e\right)$$

L'« accélération subie » au sens de l'énoncé est le vecteur $\vec{g_0} - \vec{\Upsilon}_e$ : une accélération subie de $4g_0$ au départ donne $\vec{P}_{\mathrm{app}} = 4mg_0\,\vec{u}$, et une décélération de $-10g_0$ à la rentrée donne $\vec{P}_{\mathrm{app}} = -10mg_0\,\vec{u}$, conformément à la remarque de l'énoncé.

> [!METHODE]
> Poids apparent = poids + forces d'inertie d'entraînement : c'est la grandeur que « mesure » une balance embarquée dans le référentiel non galiléen.

### Q2
> [!INDICATION]
> En rotation uniforme autour d'un axe, quelle est la force d'inertie (centrifuge) subie par un point à la distance r de l'axe ?

> [!INDICATION]
> Sur la balançoire, le poids apparent est la somme du poids et de la force centrifuge : où sa norme est-elle maximale, où minimale ?

> [!INDICATION]
> Pour obtenir 4 mg₀ au maximum, égaler g₀ + ω²r à 4g₀ et isoler ω.

#### Solution
**Force d'inertie centrifuge.** Dans le référentiel tournant à la vitesse angulaire $\omega$ autour de l'axe fixe $\Delta$, un point M situé à la distance r de l'axe subit la force d'inertie centrifuge

$$\vec{F}_{ic} = m\,\omega^2 r\,\vec{u}_r$$

(opposée à l'accélération d'entraînement $-\omega^2 r\,\vec{u}_r$).

**Poids apparents extrêmes.** Sur la balançoire (centre de masse à r = 2 m de l'axe horizontal), le poids apparent est $\vec{P}_{\mathrm{app}} = m\vec{g_0} + m\omega^2 r\,\vec{u}_r$. Sa norme est maximale en bas de la trajectoire ($\vec{u}_r$ colinéaire à $\vec{g_0}$) :

$$P_{\mathrm{app,max}} = m\left(g_0 + \omega^2 r\right)$$

et minimale en haut :

$$P_{\mathrm{app,min}} = m\left|\omega^2 r - g_0\right|$$

**Application.** Pour $P_{\mathrm{app,max}} = 4mg_0$ :

$$g_0 + \omega^2 r = 4g_0$$

$$\boxed{\omega = \sqrt{\frac{3g_0}{r}} = \sqrt{\frac{3\times 9{,}81}{2}} \approx 3{,}84\ \mathrm{rad\cdot s^{-1}}}$$

(soit environ 37 tr/min).

> [!PIEGE]
> Ne pas oublier le poids terrestre : le poids apparent maximal n'est pas mω²r mais m(g₀ + ω²r).

### Q3
> [!INDICATION]
> Pendant la manœuvre parabolique, quelle est l'accélération de l'avion dans le référentiel terrestre ? Que vaut alors le poids apparent à bord ?

> [!INDICATION]
> La parabole de chute libre de sommet S a pour vitesse initiale V₀ inclinée de α : le temps de montée au sommet est V₀ sin α / g₀. Par symétrie de la parabole, quelle est la durée totale entre deux points de même altitude ?

#### Solution
**a)** Pendant la manœuvre parabolique, la résultante des forces utiles s'exerçant sur l'avion se réduit à son poids (la poussée des réacteurs compense la traînée) : son accélération dans le référentiel terrestre est $\vec{g_0}$. Dans le référentiel de l'avion, la force d'inertie $-m\vec{g_0}$ compense exactement le poids : le poids apparent y est nul, d'où l'**apesanteur** ressentie à bord.

**b)** La portion parabolique est la parabole de chute libre de même sommet. En notant $V_0 = 685\ \mathrm{km\cdot h^{-1}} = 190{,}3\ \mathrm{m\cdot s^{-1}}$ et $\alpha = 50°$ l'inclinaison de la vitesse au début du mouvement parabolique, le sommet est atteint après $t_s = V_0\sin\alpha/g_0$ ; la parabole étant symétrique par rapport à son sommet, la durée totale d'apesanteur (même altitude en entrée et en sortie) vaut

$$\Delta t = \frac{2V_0\sin\alpha}{g_0}$$

$$\boxed{\Delta t = \frac{2\times 190{,}3\times \sin 50°}{9{,}81} \approx 29{,}7\ \mathrm{s} \approx 30\ \mathrm{s}}$$

conforme à la valeur annoncée sur la figure 2 (30 s).

> [!METHODE]
> Vol zéro-g : convertir la vitesse en m/s (diviser par 3,6) et utiliser la durée de chute libre entre deux points de même altitude, 2V₀ sin α / g₀.

#### Compléments de cours — Partie I (référentiels non galiléens, apesanteur)

**Poids apparent.** Dans un référentiel R′ en translation par rapport à un référentiel galiléen R, le PFD s'écrit $m\vec{a}_{R'} = \sum\vec{F} + \vec{F}_{ie}$ avec $\vec{F}_{ie} = -m\vec{\Upsilon}_e$ ($\vec{\Upsilon}_e$ : accélération de R′ par rapport à R). Le poids apparent $\vec{P}_{\mathrm{app}} = m\vec{g_0} + \vec{F}_{ie}$ est la force que doit exercer un support pour immobiliser la masse dans R′ : c'est ce que mesure une balance embarquée. En chute libre ($\vec{\Upsilon}_e = \vec{g_0}$), il est nul : apesanteur.

**Rotation uniforme.** En rotation à $\omega$ autour d'un axe fixe, la force d'inertie centrifuge est $\vec{F}_{ic} = m\omega^2r\,\vec{u}_r$ (r : distance à l'axe). Dans un manège, le poids apparent vaut $m\vec{g_0} + m\omega^2r\,\vec{u}_r$ : maximal en bas, minimal en haut.

**Parabole de chute libre.** Un projectile lancé à la vitesse $V_0$ inclinée de $\alpha$ décrit une parabole symétrique par rapport à son sommet ; la durée entre deux points de même altitude (entrée et sortie de la parabole) est $2V_0\sin\alpha/g_0$ — c'est la durée du vol zéro-g (Q3 : ≈ 30 s).

## Partie II — Mise en orbite de Voskhod-2

Cette partie enchaîne la mécanique képlérienne (Q4, Q6, Q9), le bilan énergétique de la mise en orbite (Q5), puis le modèle de fusée à poussée continue en champ uniforme (Q7) et la lecture des relevés orbitaux (Q8). **Rappel de cours** : pour un satellite de masse m en orbite circulaire de rayon a autour de la Terre, $v = \sqrt{GM_T/a} = \sqrt{g_0R_T^2/a}$ et $T = 2\pi a/v$ ; l'énergie mécanique vaut $E = -GM_Tm/(2a)$. Pour une ellipse de foyer C (centre de la Terre), $r_{\min} + r_{\max} = 2a$. L'équation de la fusée (système ouvert, poussée $-u\,\mathrm{d}m/\mathrm{d}t$) s'intègre en $v = u\ln(m_0/m) - g_0t$ en champ uniforme.

### Q4
> [!INDICATION]
> Les distances minimale et maximale au foyer d'une ellipse sont r_min = a(1−e) et r_max = a(1+e) : en déduire 2a.

> [!INDICATION]
> Sur le cercle de rayon a, écrire l'égalité entre la force de gravitation et m v²/a (ou l'énergie), avec GM_T = g₀R_T².

#### Solution
Les distances au foyer (centre C de la Terre) sont $r_{\min} = R_T + 167\ \mathrm{km} = 6537\ \mathrm{km}$ et $r_{\max} = R_T + 475\ \mathrm{km} = 6845\ \mathrm{km}$. Pour une ellipse, $r_{\min} + r_{\max} = 2a$ :

$$\boxed{a = \frac{6537 + 6845}{2} = 6691\ \mathrm{km} \approx 6{,}69\times10^{6}\ \mathrm{m}}$$

Par la suite, on assimile l'orbite au cercle de rayon a. Avec $GM_T = g_0R_T^2$, la vitesse circulaire vaut

$$v = \sqrt{\frac{g_0R_T^2}{a}}$$

$$\boxed{v = \sqrt{\frac{9{,}81\times(6{,}37\times10^{6})^2}{6{,}691\times10^{6}}} \approx 7{,}71\times10^{3}\ \mathrm{m\cdot s^{-1}} \approx 2{,}78\times10^{4}\ \mathrm{km\cdot h^{-1}}}$$

La période vaut

$$T = \frac{2\pi a}{v}$$

$$\boxed{T = \frac{2\pi\times 6{,}691\times10^{6}}{7{,}713\times10^{3}} \approx 5{,}45\times10^{3}\ \mathrm{s} \approx 1{,}51\ \mathrm{h}\ (\approx 1\ \mathrm{h}\ 31\ \mathrm{min})}$$

> [!METHODE]
> Orbite circulaire : v = √(GM_T/a) et T = 2π√(a³/GM_T) = 2πa/v — à savoir par cœur, avec GM_T = g₀R_T².

### Q5
> [!INDICATION]
> Écrire l'énergie mécanique sur l'orbite circulaire (cinétique + potentielle) et celle au sol à Baïkonour dans le référentiel géocentrique : ne pas oublier l'énergie cinétique de rotation terrestre ½m(ω_T R_T cos λ)².

> [!INDICATION]
> L'énergie à fournir est la différence des deux énergies mécaniques. Pour la question b), penser aux pertes réelles d'un lancement : frottement de l'air, pertes par gravité, masse du carburant à accélérer.

#### Solution
**a)** Dans le référentiel géocentrique, l'énergie mécanique du satellite sur l'orbite circulaire de rayon a vaut $E_{\mathrm{orb}} = -\dfrac{mg_0R_T^2}{2a}$. Au sol à Baïkonour (latitude $\lambda$), avant le lancement, le satellite possède l'énergie potentielle $-\dfrac{mg_0R_T^2}{R_T}$ et l'énergie cinétique due à la rotation terrestre $\frac{1}{2}m(\omega_T R_T\cos\lambda)^2$. L'énergie à fournir est donc

$$\Delta E = E_{\mathrm{orb}} - E_{\mathrm{sol}} = mg_0R_T\left(1 - \frac{R_T}{2a}\right) - \frac{1}{2}m\omega_T^2R_T^2\cos^2\lambda$$

Avec $\lambda = 45°57′53″$ (soit $\cos\lambda \approx 0{,}695$) et $m = 1000$ kg :

$$\boxed{\Delta E \approx 1000\times 9{,}81\times 6{,}37\times10^{6}\times\left(1 - \frac{6370}{13382}\right) - \frac{1000}{2}\times(7{,}29\times10^{-5}\times 6{,}37\times10^{6}\times 0{,}695)^2 \approx 3{,}27\times10^{10}\ \mathrm{J}}$$

**b)** En réalité, l'énergie à fournir à la fusée est beaucoup plus grande : pertes par frottement dans l'atmosphère pendant la traversée des basses couches ; pertes « par gravité » (la poussée s'exerce pendant toute la montée, en luttant contre la pesanteur, au lieu d'une impulsion instantanée idéale) ; et surtout énergie nécessaire pour accélérer la masse du carburant et de la structure eux-mêmes (rendement de la fusée, équation de Tsiolkovski).

> [!PIEGE]
> Ne pas oublier le terme de rotation terrestre (la Terre « aide » le lancement vers l'est) : il retire environ ½mω_T²R_T²cos²λ ≈ 5×10⁷ J/kg à l'énergie à fournir.

### Q6
> [!INDICATION]
> À l'apparition en A, la droite BA est tangente à la Terre en B : le triangle CBA est rectangle en B. Exprimer cos φ (angle au centre ACB) avec R_T et a.

> [!INDICATION]
> La durée de visibilité correspond à l'arc ADA d'angle au centre 2φ parcouru à la vitesse angulaire 2π/T.

#### Solution
Le vaisseau est visible de B tant qu'il est au-dessus de l'horizon de B. À l'apparition en A (et à la disparition en D), la droite BA (resp. BD) est tangente à la Terre en B : le triangle CBA est rectangle en B. Avec $\varphi = \widehat{ACB}$ :

$$\cos\varphi = \frac{CB}{CA} = \frac{R_T}{a}$$

Le vaisseau décrit l'arc ADA, d'angle au centre $2\varphi$, à la vitesse angulaire $2\pi/T$. La durée de visibilité $\theta$ vérifie donc

$$\frac{\theta}{T} = \frac{2\varphi}{2\pi} = \frac{\arccos(R_T/a)}{\pi}$$

$$\boxed{\frac{\theta}{T} = \frac{\arccos(6370/6691)}{\pi} = \frac{0{,}311}{\pi} \approx 0{,}099}$$

soit environ 540 s ≈ 9 min de visibilité par révolution.

> [!METHODE]
> Visibilité d'un satellite depuis le sol : tangente à la Terre au point d'observation, triangle rectangle, θ/T = arccos(R_T/a)/π.

### Q7
> [!INDICATION]
> Pour décoller, la poussée −u dm/dt doit dépasser le poids m₀g₀ au départ : en déduire le débit massique minimal.

> [!INDICATION]
> Phase 1 : diviser l'équation du mouvement par m(t) et intégrer (poser m(t) = m₀ − m_comb α t) ; phase 2 : plus de poussée, seul le poids agit.

> [!INDICATION]
> Pour h, intégrer v(t) entre 0 et t₁ (le résultat est donné dans l'énoncé). Pour t₂, annuler v en phase 2. Pour H, appliquer le TEC entre t₁ et t₂.

#### Solution
On oriente l'axe vertical ascendant. Le PFD appliqué à la fusée (système ouvert) dans le référentiel géocentrique, avec la poussée $-u\,\mathrm{d}m/\mathrm{d}t$ et sans frottement, s'écrit

$$m\frac{\mathrm{d}v}{\mathrm{d}t} = -mg_0 - u\frac{\mathrm{d}m}{\mathrm{d}t}$$

(équation (1) de l'énoncé, à la convention de signe sur v près).

**a)** Au décollage, $v = 0$ et il faut $\mathrm{d}v/\mathrm{d}t \geq 0$, soit

$$-u\frac{\mathrm{d}m}{\mathrm{d}t}\Big|_{0} \geq m_0 g_0$$

Le débit massique doit donc dépasser

$$\boxed{D_{\min} = \frac{m_0g_0}{u} = \frac{(30+90)\times10^{3}\times 9{,}81}{3000} \approx 3{,}9\times10^{2}\ \mathrm{kg\cdot s^{-1}}}$$

**b)** Phase 1 (combustion, $0 \leq t \leq t_1 = 1/\alpha$, avec $m(t) = m_0 - m_{\mathrm{comb}}\alpha t$ et $\mathrm{d}m/\mathrm{d}t = -\alpha m_{\mathrm{comb}}$) :

$$m\frac{\mathrm{d}v}{\mathrm{d}t} = -mg_0 + u\alpha m_{\mathrm{comb}}$$

En divisant par m(t) et en intégrant avec $v(0) = 0$ :

$$v(t) = u\ln\frac{m_0}{m(t)} - g_0t$$

À $t_1 = 1/\alpha = 200$ s, $m(t_1) = M = 30$ t et $m_0 = 120$ t :

$$\boxed{v_1 = u\ln\frac{m_0}{M} - \frac{g_0}{\alpha} = 3000\ln 4 - 9{,}81\times 200 \approx 2{,}20\times10^{3}\ \mathrm{m\cdot s^{-1}}}$$

L'altitude atteinte à $t_1$ vaut $h = \int_0^{t_1}v(t)\,\mathrm{d}t$, ce qui redonne la formule de l'énoncé :

$$\boxed{h = \frac{u}{\alpha}\left(1 - \frac{M}{m_{\mathrm{comb}}}\ln\frac{m_0}{M}\right) - \frac{g_0}{2\alpha^2} \approx 1{,}27\times10^{5}\ \mathrm{m} \approx 127\ \mathrm{km}}$$

Phase 2 ($t > t_1$, masse constante M, plus de combustion) :

$$M\frac{\mathrm{d}v}{\mathrm{d}t} = -Mg_0$$

**c)** La vitesse s'annule à l'instant $t_2$ tel que $0 = v_1 - g_0(t_2 - t_1)$ :

$$\boxed{t_2 = t_1 + \frac{v_1}{g_0} = 200 + \frac{2197}{9{,}81} \approx 424\ \mathrm{s} \approx 7\ \mathrm{min}}$$

Théorème de l'énergie cinétique entre $t_1$ et $t_2$ (seul le poids travaille) :

$$\frac{1}{2}Mv^2(t_2) - \frac{1}{2}Mv_1^2 = -Mg(H - h)$$

Comme $v(t_2) = 0$, il vient $H = h + \dfrac{v_1^2}{2g_0}$ :

$$\boxed{H = 126\,541 + \frac{(2197)^2}{2\times 9{,}81} \approx 3{,}73\times10^{5}\ \mathrm{m} \approx 373\ \mathrm{km}}$$

**Discussion de l'hypothèse d'uniformité du champ de pesanteur** : à 373 km d'altitude, $g = g_0\left(\dfrac{R_T}{R_T+H}\right)^2 \approx 8{,}8\ \mathrm{m\cdot s^{-2}}$, soit environ 10 % de moins que $g_0$ ; en phase 2, l'hypothèse sous-estime donc H d'environ 10 % (les frottements atmosphériques, négligés ici, joueraient en sens inverse). L'ordre de grandeur reste correct.

**d)** h ≈ 127 km et H ≈ 373 km encadrent les altitudes de l'orbite réelle (167–475 km, altitude moyenne 321 km) : la fusée atteint bien le domaine de l'orbite. La durée entre le départ et la mise sur orbite est de l'ordre de $t_2 \approx 424$ s, soit **environ 7 minutes**, à comparer à la période de révolution $T \approx 1{,}51$ h.

> [!METHODE]
> Fusée en champ uniforme : v = u ln(m₀/m) − g₀t (Tsiolkovski + perte par gravité) ; altitude par intégration ; apogée par TEC en phase balistique, H = h + v₁²/(2g₀).

> [!PIEGE]
> L'hypothèse g = g₀ uniforme n'est valable qu'à quelques dizaines de km ; à 373 km, g a diminué d'environ 10 %.

### Q8
> [!INDICATION]
> Comparer la durée de la fenêtre de la figure 4 (20 min) à la période T ≈ 1,51 h, et la durée de montée (~7 min) à T.

> [!INDICATION]
> Pour la seconde proposition, diviser l'écart entre les relevés des figures 4 et 5 par la période T.

#### Solution
**Première proposition (sortie commencée à la fin de la première orbite).** La fenêtre de la figure 4 (8 h 30 – 8 h 50) dure environ 20 min, très inférieure à la période $T \approx 1{,}51$ h (Q4) : la sortie s'inscrit donc dans une seule orbite. La phase de montée durant environ 7 min (Q7d), la sortie commence moins d'une période après la fin de la montée : elle a bien lieu pendant la première orbite. **Proposition confirmée.**

**Seconde proposition (manœuvres de retour après une quinzaine de tours).** En divisant l'écart entre les relevés de la figure 4 (sortie) et ceux de la figure 5 (dernière orbite) par la période $T \approx 1{,}51$ h, on trouve environ 15 révolutions. **Proposition confirmée** (cohérent avec une durée totale de mission d'environ 26 h, soit 26/1,51 ≈ 17 orbites).

*Limite* : les figures 4 et 5 sont des images non OCRisées ; les heures exactes de lancement n'y sont pas lisibles en texte. Le contrôle repose sur les ordres de grandeur déductibles du texte (20 min ≪ T ; écart fig. 5 − fig. 4 ≈ 15 T).

#### Compléments de cours — Partie II (gravitation, fusée)

**Lois de Kepler et orbites circulaires.** Pour un satellite de masse m en orbite circulaire de rayon a : $v = \sqrt{GM_T/a}$, $T = 2\pi\sqrt{a^3/GM_T}$, énergie mécanique $E = -GM_Tm/(2a)$, énergie cinétique $E_c = +GM_Tm/(2a)$ (théorème du viriel). Ellipse de foyer C : $r_{\min} = a(1-e)$, $r_{\max} = a(1+e)$, d'où $2a = r_{\min}+r_{\max}$.

**Mise en orbite.** L'énergie à fournir depuis le sol (latitude λ) vaut $\Delta E = mg_0R_T(1 - R_T/2a) - \frac{1}{2}m\omega_T^2R_T^2\cos^2\lambda$ : le terme de rotation terrestre (lancement vers l'est) diminue l'énergie à fournir.

**Équation de la fusée.** Système ouvert, poussée $F = -u\,\mathrm{d}m/\mathrm{d}t$ ; en champ uniforme, avec axe ascendant : $m\,\mathrm{d}v/\mathrm{d}t = -mg_0 - u\,\mathrm{d}m/\mathrm{d}t$, qui s'intègre en $v = u\ln(m_0/m) - g_0t$. Condition de décollage : $-u\,\mathrm{d}m/\mathrm{d}t \geq m_0g_0$. En phase balistique (plus de combustion), TEC : $H = h + v_1^2/(2g_0)$.

## Partie III — Début de la sortie

**Rappel de cours** : dans le référentiel géocentrique (galiléen), tout corps soumis à la seule gravitation terrestre a un mouvement képlérien : le moment cinétique par unité de masse h est conservé, et la **loi des aires** dit que la vitesse aréolaire $\mathrm{d}A/\mathrm{d}t = h/2$ est constante. Une impulsion **radiale** ne change pas la composante orthoradiale de la vitesse, donc ne change pas h.

### Q9
> [!INDICATION]
> L'impulsion est radiale : quelle composante de la vitesse est modifiée, quelle composante est conservée ? En déduire le moment cinétique h du capuchon.

> [!INDICATION]
> Comparer h_capuchon et h_vaisseau, donc les vitesses aréolaires (loi des aires). Le paramètre de l'ellipse du capuchon vaut p = h²/GM_T : que vaut-il ici, et quelles sont les intersections des deux trajectoires ?

> [!INDICATION]
> À l'ordre 1 en v₀ (surplus très léger), grand axe et période de l'ellipse du capuchon sont ceux du cercle du vaisseau : conclure sur le retour du capuchon après une révolution.

#### Solution
Le surcroît de vitesse $\vec{v_0}$ est orthogonal à la trajectoire, donc radial : il ne modifie pas la composante orthoradiale de la vitesse. Le moment cinétique par unité de masse du capuchon est donc celui du vaisseau :

$$h_{\mathrm{cap}} = a\,v_c = h_{\mathrm{vaisseau}} = \sqrt{GM_Ta}$$

Par la **loi des aires**, les deux corps balaient des aires égales pendant des temps égaux (même vitesse aréolaire $h/2$). Le capuchon décrit une ellipse de paramètre $p = h^2/GM_T = a$, qui recoupe le cercle décrit par le vaisseau (les deux trajectoires fermées passent par le point de départ et par le point diamétralement opposé). À l'ordre 1 en $v_0$ (surplus « très léger »), cette ellipse a le même grand axe et la même période que le cercle : après une révolution — temps T pendant lequel le vaisseau a balayé l'aire $\pi a^2$ de son orbite et est revenu à son point de départ —, le capuchon a balayé la même aire et se retrouve à la position du vaisseau (dans le référentiel tournant du vaisseau, la trajectoire relative du capuchon est une ellipse fermée parcourue en une période).

$$\boxed{\text{Le cosmonaute peut récupérer le capuchon, après environ une révolution.}}$$

> [!METHODE]
> Impulsion radiale en orbite circulaire ⇒ même h ⇒ même vitesse aréolaire : c'est la loi des aires qui « synchronise » le capuchon et le vaisseau.

## Partie IV — Difficultés du retour dans le vaisseau

**Rappel de cours** : pour un équilibre de dissolution A(dissous) ⇌ A(gaz), la constante d'équilibre relie l'activité du gaz (pression partielle) à celle du soluté (concentration), d'où la loi de Henry $c = k_H\,p_{\mathrm{gaz}}$. Si la pression partielle du gaz dissous au-dessus du liquide diminue brutalement, la solution devient sursaturée et le gaz dégaze (bulles). Par ailleurs, un liquide bout quand sa pression de vapeur saturante atteint la pression extérieure : à 37 °C, $P_{\mathrm{sat}}(\mathrm{eau}) = 60$ hPa.

### Q10
> [!INDICATION]
> Écrire K°(T) avec les activités (p_N₂/p° au numérateur, c/c° au dénominateur) et en déduire la loi de Henry. Comparer la solubilité sous la pression initiale du scaphandre et sous 270 hPa.

> [!INDICATION]
> Que se passe-t-il pour l'eau du corps si la pression ambiante tombe sous sa pression de vapeur saturante à 37 °C ?

#### Solution
**a)** L'équilibre $\mathrm{N_2,dissous} \rightleftharpoons \mathrm{N_2,gaz}$ s'écrit, en solution diluée, avec $K°(T) = \dfrac{p_{\mathrm{N_2}}/p°}{c_{\mathrm{N_2,dissous}}/c°}$. On en tire la loi de Henry $c = c°\,\dfrac{p_{\mathrm{N_2}}}{K°p°}$. À 37 °C, $K° = 1640$ : le sang, saturé sous la pression initiale du scaphandre (pression partielle de N₂ voisine de 0,79 bar), contient une concentration de N₂ dissous bien supérieure à la solubilité d'équilibre sous 270 hPa ($p_{\mathrm{N_2}} \approx 0{,}79\times 0{,}27 \approx 0{,}21$ bar, solubilité divisée par 1000/270 ≈ 3,7). Le sang est en **sursaturation** : le diazote dissous dégaze et forme des bulles dans les vaisseaux et les tissus — c'est la **maladie de décompression**, d'autant plus grave que la baisse de pression est rapide.

**b)** À 37 °C, la pression de vapeur saturante de l'eau vaut $P_{\mathrm{sat}} = 60$ hPa. Si la pression dans le scaphandre tombait en dessous de 60 hPa, l'eau liquide de l'organisme (sang, alvéoles pulmonaires) entrerait en ébullition à la température corporelle. La **pressurisation au-dessus de 60 hPa est donc obligatoire** pour éviter l'ébullition des liquides biologiques (à 270 hPa, pas d'ébullition ; mais le problème du diazote dissous subsiste, d'où le risque de la question a).

> [!PIEGE]
> Deux phénomènes distincts : l'ébullition de l'eau (limite ~60 hPa à 37 °C) et le dégagement d'azote dissous (loi de Henry). Abaisser la pression de 1000 à 270 hPa évite l'ébullition mais provoque la maladie de décompression.

#### Compléments de cours — Partie IV (loi de Henry, ébullition)

**Loi de Henry.** Pour un gaz dissous à l'équilibre avec sa phase gazeuse, $p_{\mathrm{gaz}}/p° = K°\,c/c°$ : la concentration dissoute est proportionnelle à la pression partielle du gaz au-dessus du liquide. Toute baisse de cette pression rend la solution sursaturée → dégazage (bulles de N₂ dans le sang : maladie de décompression des plongeurs et des cosmonautes).

**Ébullition.** Un liquide bout lorsque sa pression de vapeur saturante atteint la pression extérieure. À 37 °C, $P_{\mathrm{sat}}(\mathrm{eau}) = 60$ hPa : en dessous de cette pression (limite d'Armstrong), les liquides du corps entrent en ébullition — d'où la pressurisation obligatoire des scaphandres.

## Partie V — Communications entre le vaisseau et le centre terrestre

Cette partie étudie la propagation d'une onde électromagnétique plane dans l'ionosphère modélisée par un plasma d'électrons (Q11), puis un réseau d'antennes (Q12). **Rappel de cours** : équations de Maxwell ; en notation complexe, pour une onde plane progressive selon z, $\vec{\nabla}\wedge\vec{E} = ik\,\vec{e_z}\wedge\vec{E}$ et $\partial/\partial t \to i\omega$. Dans un plasma peu dense, seuls les électrons sont mobiles ; le PFD linéarisé donne une conductivité complexe purement imaginaire, d'où une relation de dispersion du type $k^2c^2 = \omega^2 - \omega_p^2$. Pour un réseau de N antennes cohérentes de pas d, la formule des réseaux est $d\cos\theta = m\lambda$.

### Q11
> [!INDICATION]
> Onde E₀cos(ωt − kz)e_x : direction de propagation, polarisation, vitesse de phase, champ B associé (structure TEM).

> [!INDICATION]
> PFD sur un électron : négliger le poids et la force magnétique ; en complexe, v s'exprime en fonction de E ; en déduire j = −nev puis γ = j/E.

> [!INDICATION]
> Écrire les quatre équations de Maxwell avec j = γE, passer en notation complexe pour l'onde plane, et éliminer B pour obtenir la relation de dispersion k²(ω).

> [!INDICATION]
> Propagation si k² > 0 : en déduire la pulsation de coupure. La condition en longueur d'onde est λ < λ_c. La vitesse de groupe se calcule par v_g = dω/dk.

> [!INDICATION]
> En FM, chaque fréquence acoustique a sa propre v_g(ω) : comparer v_g pour les aigus et les graves. Pour g) et h), appliquer f_c = (1/2π)√(ne²/(ε₀m_e)) avec les densités données.

#### Solution
**a)** $\vec{E}_{\mathrm{phys}} = E_0\cos(\omega t - kz)\,\vec{e_x}$ est une **onde plane harmonique progressive** : polarisée rectilignement suivant $\vec{e_x}$, se propageant vers les z croissants (forme $\omega t - kz$), de pulsation $\omega$ et de vecteur d'onde $\vec{k} = k\vec{e_z}$, de vitesse de phase $v_\varphi = \omega/k$ (égale à c dans le vide). Le champ magnétique associé est transverse : $\vec{B} = \dfrac{1}{c}\vec{e_z}\wedge\vec{E} = \dfrac{E_0}{c}\cos(\omega t - kz)\,\vec{e_y}$ ; l'onde est TEM ($\vec{E} \perp \vec{B} \perp \vec{e_z}$).

**b)** PFD sur un électron du plasma, en négligeant le poids et la force magnétique $q\vec{v}\wedge\vec{B}$ (d'ordre $v/c$ devant la force électrique) :

$$m_e\frac{\mathrm{d}\vec{v}}{\mathrm{d}t} = -e\vec{E}$$

En notation complexe, $\vec{v} = \dfrac{ie}{m_e\omega}\vec{E}$. La densité de courant $\vec{j} = -ne\vec{v}$ donne alors

$$\vec{j} = -\frac{ine^2}{m_e\omega}\vec{E}$$

$$\boxed{\gamma = -\frac{i\,ne^2}{m_e\omega}}$$

**c)** Équations de Maxwell dans le plasma (milieu globalement neutre, $\rho = 0$, $\vec{j} = \gamma\vec{E}$) :

$$\vec{\nabla}\cdot\vec{E} = 0$$

$$\vec{\nabla}\cdot\vec{B} = 0$$

$$\vec{\nabla}\wedge\vec{E} = -\frac{\partial\vec{B}}{\partial t}$$

$$\vec{\nabla}\wedge\vec{B} = \mu_0\varepsilon_0\frac{\partial\vec{E}}{\partial t} + \mu_0\gamma\vec{E}$$

Pour une onde plane $\vec{E} = E_0e^{i(\omega t - kz)}\vec{e_x}$, la structure est $\vec{B} = B_0e^{i(\omega t - kz)}\vec{e_y}$ (onde TEM). En combinant les équations de Maxwell, on obtient la relation de dispersion :

$$k^2 = \frac{\omega^2}{c^2} - i\omega\mu_0\gamma$$

En injectant l'expression de $\gamma$ :

$$\boxed{k^2 = \frac{\omega^2 - \omega_c^2}{c^2}}$$

avec $\omega_c^2 = \dfrac{ne^2}{m_e\varepsilon_0} = \left(\dfrac{2\pi c}{\lambda_c}\right)^2$.

**d)** La propagation suppose $k^2 > 0$, soit $\omega > \omega_c$ : le plasma se comporte comme un **filtre passe-haut**, de pulsation de coupure

$$\boxed{\omega_c = \sqrt{\frac{ne^2}{m_e\varepsilon_0}} = \frac{2\pi c}{\lambda_c}}$$

**e)** $\omega > \omega_c$ équivaut à $\dfrac{2\pi c}{\lambda} > \dfrac{2\pi c}{\lambda_c}$, soit

$$\boxed{\lambda < \lambda_c}$$

La vitesse de phase $v_\varphi = \omega/k = c\,\omega/\sqrt{\omega^2 - \omega_c^2}$ dépend de $\omega$ : **le plasma est dispersif** dans la bande passante. La vitesse de groupe vaut $v_g = \mathrm{d}\omega/\mathrm{d}k = c^2k/\omega$, soit

$$\boxed{v_g = c\sqrt{1 - \frac{\omega_c^2}{\omega^2}} = c\sqrt{1 - \left(\frac{\lambda}{\lambda_c}\right)^2}}$$

**f)** En modulation de fréquence, chaque composante spectrale du signal acoustique module la porteuse à sa propre fréquence ; comme $v_g$ croît avec $\omega$, **les sons aigus (hautes fréquences) arrivent les premiers** à la réception, les graves en dernier.

**g)** $f_c = \dfrac{1}{2\pi}\sqrt{\dfrac{ne^2}{\varepsilon_0 m_e}}$. Le jour ($n = 10^{12}\ \mathrm{m^{-3}}$) :

$$\boxed{f_{c,\mathrm{jour}} = \frac{1}{2\pi}\sqrt{\frac{10^{12}\times(1{,}60\times10^{-19})^2}{8{,}85\times10^{-12}\times 9{,}11\times10^{-31}}} \approx 9{,}0\times10^{6}\ \mathrm{Hz} = 9{,}0\ \mathrm{MHz}}$$

La nuit ($n = 2\times10^{10}\ \mathrm{m^{-3}}$) :

$$\boxed{f_{c,\mathrm{nuit}} \approx 1{,}3\times10^{6}\ \mathrm{Hz} \approx 1{,}3\ \mathrm{MHz}}$$

La fréquence de la porteuse indiquée sur la figure 5 (image non OCRisée ; porteuse usuelle en VHF, quelques dizaines de MHz) est très supérieure à 9 MHz : la communication est possible le jour comme la nuit. Ondes réfléchies faute de pouvoir se propager : le jour, les longueurs d'onde $\lambda > \lambda_{c,\mathrm{jour}} = c/f_{c,\mathrm{jour}} \approx 33\ \mathrm{m}$ (soit $f < 9$ MHz) ; la nuit, $\lambda > \lambda_{c,\mathrm{nuit}} \approx 236\ \mathrm{m}$ (soit $f < 1{,}3$ MHz). Une fréquence supérieure à 9 MHz est donc un **bon choix** pour communiquer en permanence avec le vaisseau.

**h)** Pendant la rentrée, $n_p \geq 10^{15}\ \mathrm{m^{-3}}$ :

$$f_{c,p} = \frac{1}{2\pi}\sqrt{\frac{10^{15}\times(1{,}60\times10^{-19})^2}{8{,}85\times10^{-12}\times 9{,}11\times10^{-31}}} \approx 2{,}8\times10^{8}\ \mathrm{Hz} = 284\ \mathrm{MHz}$$

La porteuse (quelques dizaines de MHz) est alors inférieure à la fréquence de coupure du plasma dense : l'onde y est évanescente, elle ne s'y propage plus → **coupure des communications** pendant le freinage atmosphérique (black-out de rentrée).

> [!METHODE]
> Plasma = filtre passe-haut : ω_c = √(ne²/(ε₀m_e)) (pulsation plasma) ; propagation si λ < λ_c = 2πc/ω_c ; v_g = c√(1−(λ/λ_c)²) < c, et v_φ·v_g = c² ; en FM, v_g croît avec f donc les aigus arrivent d'abord.

### Q12
> [!INDICATION]
> Deux antennes distantes de d ont, dans la direction θ, un déphasage kd cos θ. Quelles directions rendent la somme des amplitudes maximale (formule des réseaux) ? Quel est l'intérêt de N grand ?

> [!INDICATION]
> Avec d = λ/2, écrire l'intensité totale de N antennes (somme géométrique de raison e^{−iφ}, φ = π cos θ) et l'évaluer pour θ = π/2. Chercher les autres maxima : cos θ = mλ/d = 2m n'a de solution que pour m = 0.

#### Solution
**a)** Pour N antennes identiques, cohérentes (ondes en phase à l'émission), réparties avec le pas d le long de l'axe $\vec{e_z}$, l'onde émise dans la direction faisant l'angle $\theta$ avec cet axe subit d'une antenne à la suivante un déphasage $\varphi = kd\cos\theta$. L'amplitude totale est la somme géométrique $\sum_j e^{-ij\varphi}$, maximale quand $\varphi = 2m\pi$, d'où la **formule des réseaux** (m entier relatif) :

$$\boxed{d\cos\theta = m\lambda}$$

L'avantage d'un très grand nombre d'antennes est la sélectivité : au maximum, l'amplitude est proportionnelle à N (l'intensité à N²), et la largeur angulaire des pics est de l'ordre de $\lambda/(Nd)$, très étroite → forte directivité et gain de puissance.

**b)** Avec $d = \lambda/2$, on a $\varphi = \pi\cos\theta$. L'intensité émise par N antennes vaut $I_N = I_1\left|\sum_{j=0}^{N-1}e^{-ij\varphi}\right|^2 = I_1\dfrac{\sin^2(N\varphi/2)}{\sin^2(\varphi/2)}$. Au voisinage de $\theta = \pi/2$ ($\varphi \to 0$, toutes les ondes sont en phase) :

$$\boxed{\frac{I_4}{I_1} = 4^2 = 16}$$

Les autres directions de maximum vérifient $d\cos\theta = m\lambda$, soit $\cos\theta = 2m$ : seul $m = 0$ est réalisable, c'est-à-dire $\theta = \pi/2$. **Il n'existe donc pas d'autre direction de maximum** : avec un pas $d = \lambda/2$, le réseau rayonne uniquement perpendiculairement à son axe (pas de lobe de réseau), d'autant plus étroitement que N est grand.

> [!PIEGE]
> L'intensité croît en N² (16 pour 4 antennes), pas en N : les amplitudes s'ajoutent en phase au maximum.

#### Compléments de cours — Partie V (plasma, réseaux d'antennes)

**Onde plane dans un plasma.** PFD sur les électrons (la force magnétique est négligeable) : $\vec{v} = \frac{ie}{m_e\omega}\vec{E}$, d'où $\vec{j} = \gamma\vec{E}$ avec $\gamma = -\frac{ine^2}{m_e\omega}$. Maxwell donne alors $k^2 = \frac{\omega^2-\omega_c^2}{c^2}$ avec $\omega_c^2 = \frac{ne^2}{m_e\varepsilon_0}$ (pulsation plasma). Propagation seulement si $\omega > \omega_c$ (filtre passe-haut, $\lambda < \lambda_c$) ; $v_\varphi = \omega/k > c$ et $v_g = c\sqrt{1-(\lambda/\lambda_c)^2} < c$, avec $v_\varphi\,v_g = c^2$. Le milieu est dispersif : en FM, les hautes fréquences (v_g plus grandes) arrivent avant les basses. Applications : fréquences de coupure de l'ionosphère (≈ 9 MHz le jour, ≈ 1,3 MHz la nuit) et black-out de rentrée (plasma à n ≥ 10¹⁵ m⁻³, f_c ≈ 284 MHz).

**Réseau d'antennes.** Somme géométrique des amplitudes déphasées de φ = kd cos θ : $I_N = I_1\frac{\sin^2(N\varphi/2)}{\sin^2(\varphi/2)}$. Maxima : $d\cos\theta = m\lambda$ (formule des réseaux) ; largeur des pics ~ λ/(Nd) ; intensité maximale ∝ N². Pour d = λ/2, un seul lobe, à θ = π/2 (perpendiculaire au réseau) : pas de lobe de réseau.

## Partie VI — Difficile survie sur Terre à cause du froid

**Rappel de cours** : en régime permanent, un milieu conducteur de conductivité λ, d'épaisseur e, de surface S, traversé par un flux thermique, se comporte comme une résistance thermique $R = e/(\lambda S)$ ; en convection-rayonnement, $\Phi = \alpha S\,\Delta T$ donne $R = 1/(\alpha S)$. Les résistances en série s'ajoutent, les résistances en parallèle se combinent par l'inverse. Bilan de puissance du corps : $P_m - P_e = \Delta T/R_{\mathrm{tot}}$.

### Q13
> [!INDICATION]
> Loi de Fourier en régime permanent : Φ = λS(T_eq − T_h)/e, d'où R_diff = e/(λS).

> [!INDICATION]
> La perte de surface s'écrit Φ = αS(T_h − T_ext) : en déduire R_cr = 1/(αS), et voir que R_cr est en série avec R_diff.

> [!INDICATION]
> Bilan de puissance : P_m − P_e = (T_eq − T_ext)/(R_diff + R_cr). Comparer à 150 W.

> [!INDICATION]
> Avec le scaphandre (90 % de la surface, conduction seule à travers e′) : calculer R_scaph et R_nu (10 % restants), puis R_eq en parallèle, et refaire le bilan à −10 °C.

#### Solution
**a)** En régime permanent, le flux thermique traversant le derme (épaisseur e, conductivité λ, surface S) s'écrit $\Phi = \dfrac{T_{\mathrm{eq}} - T_h}{R_{\mathrm{diff}}}$ avec

$$R_{\mathrm{diff}} = \frac{e}{\lambda S}$$

$$\boxed{R_{\mathrm{diff}} = \frac{10^{-3}}{0{,}63\times 1{,}5} \approx 1{,}06\times10^{-3}\ \mathrm{K\cdot W^{-1}}}$$

**b)** La puissance perdue à la surface de la peau vaut $\Phi = \alpha S(T_h - T_{\mathrm{ext}})$, d'où la résistance de convection-rayonnement

$$R_{\mathrm{cr}} = \frac{1}{\alpha S}$$

$$\boxed{R_{\mathrm{cr}} = \frac{1}{9{,}0\times 1{,}5} \approx 7{,}41\times10^{-2}\ \mathrm{K\cdot W^{-1}}}$$

Elle est **en série** avec $R_{\mathrm{diff}}$ : la chaleur traverse d'abord le derme par conduction, puis quitte la peau par convection-rayonnement.

**c)** Bilan de puissance en régime permanent pour l'homme nu : la puissance métabolique $P_m$, diminuée de la perte respiratoire $P_e = 8$ W, est évacuée à travers la peau :

$$P_m - P_e = \frac{T_{\mathrm{eq}} - T_{\mathrm{ext}}}{R_{\mathrm{diff}} + R_{\mathrm{cr}}}$$

Avec $T_{\mathrm{ext}} = 263$ K (−10 °C) :

$$P_m = 8 + \frac{310 - 263}{1{,}06\times10^{-3} + 7{,}41\times10^{-2}}$$

$$\boxed{P_m \approx 8 + 626 \approx 6{,}3\times10^{2}\ \mathrm{W}}$$

C'est plus de quatre fois les 150 W que peut fournir le métabolisme d'un homme normalement nourri : **un homme nu ne peut pas survivre à −10 °C** (hypothermie inévitable).

**d)** Le scaphandre recouvre 90 % de la surface ; sur cette partie, il n'y a plus ni convection ni rayonnement, seulement conduction à travers $e' = 5$ cm et $\lambda' = 0{,}05\ \mathrm{W\cdot m^{-1}\cdot K^{-1}}$ (on néglige la conduction dans le derme) :

$$R_{\mathrm{scaph}} = \frac{e'}{\lambda'\,0{,}9S} = \frac{0{,}05}{0{,}05\times 1{,}35} \approx 0{,}741\ \mathrm{K\cdot W^{-1}}$$

Les 10 % de peau nue restants donnent $R_{\mathrm{nu}} = \dfrac{R_{\mathrm{diff}} + R_{\mathrm{cr}}}{0{,}1} \approx 0{,}751\ \mathrm{K\cdot W^{-1}}$. Les deux branches étant en parallèle :

$$\frac{1}{R_{\mathrm{eq}}} = \frac{1}{R_{\mathrm{scaph}}} + \frac{1}{R_{\mathrm{nu}}} = \frac{1}{0{,}741} + \frac{1}{0{,}751}$$

$$\boxed{R_{\mathrm{eq}} \approx 0{,}373\ \mathrm{K\cdot W^{-1}}}$$

À $T_{\mathrm{ext}} = 263$ K (−10 °C) :

$$P_m' = P_e + \frac{T_{\mathrm{eq}} - T_{\mathrm{ext}}}{R_{\mathrm{eq}}} = 8 + \frac{47}{0{,}373}$$

$$\boxed{P_m' \approx 1{,}34\times10^{2}\ \mathrm{W} \approx 134\ \mathrm{W} < 150\ \mathrm{W}}$$

**Commentaire** : habillés de leur scaphandre, les cosmonautes ont besoin d'environ 134 W, valeur inférieure aux 150 W fournis par le métabolisme : ils peuvent survivre à −10 °C.

> [!METHODE]
> Résistances thermiques : conduction R = e/(λS) (série si le flux traverse des couches successives), convection-rayonnement R = 1/(αS) ; branches en parallèle si plusieurs chemins de surface. Bilan : P_m − P_e = ΔT/R_tot.

> [!PIEGE]
> Ne pas oublier la perte respiratoire P_e = 8 W dans le bilan, et ne pas mettre R_scaph en série avec R_nu : ce sont deux chemins parallèles entre le corps et l'extérieur.

#### Compléments de cours — Partie VI (conduction thermique, bilan humain)

**Loi de Fourier et résistances thermiques.** Flux surfacique $\vec{J_Q} = -\lambda\,\overrightarrow{\mathrm{grad}}\,T$ ; en régime permanent à travers une paroi plane d'épaisseur e et de surface S : $\Phi = \frac{\lambda S}{e}\Delta T$, d'où $R_{\mathrm{cond}} = \frac{e}{\lambda S}$. En convection-rayonnement : $\Phi = \alpha S\,\Delta T$, d'où $R = \frac{1}{\alpha S}$. Série : $R_{\mathrm{tot}} = \sum R_i$ ; parallèle : $\frac{1}{R_{\mathrm{tot}}} = \sum \frac{1}{R_i}$.

**Bilan de puissance du corps humain.** En régime permanent, $P_m = P_e + \frac{T_{\mathrm{eq}} - T_{\mathrm{ext}}}{R_{\mathrm{tot}}}$ : la puissance métabolique couvre la perte respiratoire et le flux cutané. Application (Q13) : peau nue à −10 °C, il faudrait ≈ 630 W (impossible, max 150 W) ; avec un scaphandre couvrant 90 % de la surface (R_eq ≈ 0,373 K/W), il faut ≈ 134 W < 150 W : survie possible.

## Partie VII — Existence du pergélisol

**Rappel de cours** : l'équation de la diffusion thermique $\partial T/\partial t = D\,\partial^2T/\partial z^2$ (diffusivité $D = \lambda/(\mu c)$) admet des solutions harmoniques amorties $T = T_0 + \theta_0 e^{-z/\delta}e^{i(\omega t - z/\delta)}$ avec $\delta = \sqrt{2D/\omega}$ : onde thermique pénétrant sur la longueur δ, de vitesse de phase $v_\varphi = \omega\delta$. Toute variation périodique se décompose en harmoniques (Fourier), et la linéarité de l'équation permet de traiter chaque harmonique séparément.

### Q14
> [!INDICATION]
> Pourquoi une décomposition de Fourier de la température de surface est-elle légitime ici (linéarité de l'équation de diffusion) ?

#### Solution
Toute variation périodique de la température de surface se décompose en série de Fourier ; par **linéarité de l'équation de la diffusion thermique**, chaque harmonique se propage indépendamment des autres, et l'harmonique fondamentale (période annuelle, ou journalière) domine en profondeur. On peut donc se restreindre à une variation harmonique. $T_0$ est la **température moyenne** du sol (partie stationnaire) et $\theta_0$ l'**amplitude complexe** de la variation harmonique imposée à la surface, $T(0,t) = T_0 + \theta_0 e^{i\omega t}$ : le module de $\theta_0$ est l'amplitude de la variation et son argument rend compte du déphasage.

### Q15
> [!INDICATION]
> Appliquer le premier principe à la tranche [z, z+dz] : dU/dt = puissance reçue par conduction aux deux faces ; utiliser la loi de Fourier.

#### Solution
Premier principe appliqué à la tranche de sol comprise entre z et z + dz, de section S, sans source interne : $\mathrm{d}U = \delta Q$. Avec $U = \mu c S\,\mathrm{d}z\,T$ et la loi de Fourier $\vec{J_Q} = -\lambda\,\overrightarrow{\mathrm{grad}}\,T$ :

$$\mu c S\,\mathrm{d}z\,\frac{\partial T}{\partial t} = S\left[J_Q(z) - J_Q(z+\mathrm{d}z)\right] = S\lambda\frac{\partial^2 T}{\partial z^2}\,\mathrm{d}z$$

$$\boxed{\frac{\partial T}{\partial t} = D\frac{\partial^2 T}{\partial z^2}}$$

$$D = \frac{\lambda}{\mu c}$$

C'est l'équation de la diffusion thermique, de diffusivité $D$ (en m²/s).

### Q16
> [!INDICATION]
> Injecter T − T₀ = f(z)e^{iωt} dans l'équation de diffusion : quelle équation différentielle pour f(z) ? Quelle est la dimension de ω/(D) = ωcµ/λ ?

> [!INDICATION]
> f(z) = A exp(√(iω/D) z) + B exp(−√(iω/D) z) ; la température finie en z → ∞ impose A = 0. Avec √i = (1+i)/√2, faire apparaître δ = √(2D/ω).

> [!INDICATION]
> δ = √(2λ/(µcω)) et v_φ = ωδ. Application numérique annuelle (ω = 2π/1 an). Pour e), écrire T_max(z) = T₀ + |θ₀|e^{−z/δ} et résoudre T_max = 0.

#### Solution
**a)** Avec $T(z,t) - T_0 = f(z)e^{i\omega t}$, l'équation de diffusion donne

$$i\omega f = D f''$$

$$\boxed{f'' = \frac{i\omega}{D}f}$$

La quantité $\dfrac{\omega c\mu}{\lambda} = \dfrac{\omega}{D}$ a la dimension d'un **inverse de longueur au carré** (m⁻²).

**b)** Les solutions sont de la forme $f(z) = A\exp\left(\sqrt{i\omega/D}\,z\right) + B\exp\left(-\sqrt{i\omega/D}\,z\right)$ ; la température restant finie quand $z \to \infty$ impose A = 0. Avec $\sqrt{i} = (1+i)/\sqrt{2}$ et $\delta = \sqrt{2D/\omega}$ :

$$\boxed{T(z,t) = T_0 + \theta_0\,e^{-z/\delta}\,e^{i(\omega t - z/\delta)}}$$

C'est une **onde thermique amortie** (onde de diffusion) : exponentiellement atténuée sur la longueur δ et déphasée de $-z/\delta$.

**c)** Longueur de pénétration de l'onde :

$$\boxed{\delta = \sqrt{\frac{2D}{\omega}} = \sqrt{\frac{2\lambda}{\mu c\omega}}}$$

Vitesse de phase ($v_\varphi = \omega\delta$) :

$$\boxed{v_\varphi = \sqrt{2\omega D} = \sqrt{\frac{2\omega\lambda}{\mu c}}}$$

**d)** Variation annuelle : $\omega = \dfrac{2\pi}{365\times 24\times 3600} \approx 1{,}99\times10^{-7}\ \mathrm{rad\cdot s^{-1}}$. Avec $\lambda = 1{,}5\ \mathrm{W\cdot m^{-1}\cdot K^{-1}}$, $c = 9{,}0\times10^{2}\ \mathrm{J\cdot kg^{-1}\cdot K^{-1}}$, $\mu = 1{,}6\times10^{3}\ \mathrm{kg\cdot m^{-3}}$ :

$$\delta = \sqrt{\frac{2\times 1{,}5}{1{,}6\times10^{3}\times 9{,}0\times10^{2}\times 1{,}99\times10^{-7}}}$$

$$\boxed{\delta_{\mathrm{annuel}} \approx 3{,}2\ \mathrm{m}}$$

**e)** En été, la température maximale à la profondeur z vaut $T_{\max}(z) = T_0 + |\theta_0|\,e^{-z/\delta}$, avec $T_0 = -16\ °C$ et $|\theta_0| = 40\ °C$. Le sol reste gelé en été ($T_{\max} \leq 0\ °C$) si

$$-16 + 40\,e^{-z/\delta} \leq 0$$

$$\boxed{z \geq \delta\ln\frac{40}{16} = \delta\ln 2{,}5 \approx 3{,}2\times 0{,}916 \approx 3{,}0\ \mathrm{m}}$$

En dessous d'environ **3 m de profondeur**, le sol reste gelé toute l'année : c'est le pergélisol.

> [!METHODE]
> Onde thermique dans le sol : δ = √(2λ/(µcω)) ; le pergélisol existe là où l'amplitude résiduelle ne suffit plus à repasser au-dessus de 0 °C : z > δ ln(|θ₀|/|T₀|).

#### Compléments de cours — Partie VII (diffusion thermique dans le sol)

**Équation de la diffusion.** Premier principe sur une tranche + loi de Fourier : $\partial T/\partial t = D\,\partial^2T/\partial z^2$ avec $D = \lambda/(\mu c)$ (m²/s). En régime harmonique forcé, solution $T = T_0 + \theta_0 e^{-z/\delta}e^{i(\omega t - z/\delta)}$, $\delta = \sqrt{2D/\omega}$ : onde amortie, de vitesse de phase $v_\varphi = \omega\delta = \sqrt{2\omega D}$. L'onde annuelle (ω = 2π/an) pénètre de δ ≈ 3,2 m dans le sol sibérien ; en dessous de z ≈ δ ln(40/16) ≈ 3 m, la température ne repasse jamais au-dessus de 0 °C : pergélisol.

## Partie VIII — Thermokarst dû aux bulles de méthane

**Rappel de cours** : formules de Lewis (règle de l'octet) ; enthalpie standard de réaction $\Delta_rH° = \sum\nu_i\Delta_fH°_i$ ; gaz parfait $PV = nRT$ ; combustion isobare adiabatique : $\Delta H = 0$ (on chauffe les produits, en tenant compte d'une éventuelle vaporisation via $L_{\mathrm{vap}}$).

### Q17
> [!INDICATION]
> Configurations électroniques de H, C, O (règles de remplissage) ; formules de Lewis avec l'octet.

> [!INDICATION]
> Réaction 1 : CH₄ + 2 O₂ → CO₂ + 2 H₂O. Réaction 2 : CH₄ + (3/2) O₂ → CO + 2 H₂O. Enthalpies : produits − réactifs avec les Δ_fH° du tableau.

> [!INDICATION]
> Bulle sphérique de rayon 40 m : V = (4/3)πR³, puis n = PV/RT à 273 K, 1 bar. Énergie = n|Δ_rH°₁|. Air nécessaire : 2 mol O₂ par mol CH₄ et air à 20 % de O₂ → V_air = 10 V.

> [!INDICATION]
> Pour e), écrire ΔH = 0 = Δ_rH°₁ + 2L_vap + Σn_gaz C_p (T_f − 298) (compter l'azote de l'air si on inclut l'air de la question d) ; comparer à 300 °C.

#### Solution
**a)** Configurations électroniques : H : $1s^1$ ; C : $1s^2 2s^2 2p^2$ ; O : $1s^2 2s^2 2p^4$. Formules de Lewis : H₂O (deux liaisons O–H et deux doublets non liants sur O) ; CH₄ (quatre liaisons C–H) ; CO₂ : O=C=O (deux doubles liaisons) ; CO : C≡O (triple liaison, un doublet non liant sur chaque atome).

**b)** Combustion complète (réaction 1) :

$$\mathrm{CH_4(g) + 2\,O_2(g) \rightarrow CO_2(g) + 2\,H_2O(l)}$$

Combustion incomplète (réaction 2) :

$$\mathrm{CH_4(g) + \frac{3}{2}\,O_2(g) \rightarrow CO(g) + 2\,H_2O(l)}$$

**c)** $\Delta_rH° = \sum\nu_i\Delta_fH°_i$ (produits − réactifs), avec $\Delta_fH°(\mathrm{O_2,g}) = 0$. Réaction 1 :

$$\Delta_rH°_1 = -393{,}5 + 2\times(-285{,}8) - (-74{,}4)$$

$$\boxed{\Delta_rH°_1 = -890{,}7\ \mathrm{kJ\cdot mol^{-1}}}$$

Réaction 2 :

$$\Delta_rH°_2 = -111 + 2\times(-285{,}8) - (-74{,}4)$$

$$\boxed{\Delta_rH°_2 = -608{,}2\ \mathrm{kJ\cdot mol^{-1}}\ \text{(par mole de CH}_4\text{)}}$$

**d)** Bulle assimilée à une sphère de rayon R = 40 m, à 273 K et 1 bar :

$$V = \frac{4}{3}\pi R^3 = \frac{4}{3}\pi\times 40^3 \approx 2{,}68\times10^{5}\ \mathrm{m^3}$$

$$n_{\mathrm{CH_4}} = \frac{PV}{RT} = \frac{10^{5}\times 2{,}68\times10^{5}}{8{,}31\times 273}$$

$$\boxed{n_{\mathrm{CH_4}} \approx 1{,}18\times10^{7}\ \mathrm{mol}}$$

Énergie maximale libérée (oxydation complète, réaction 1) :

$$E_{\max} = n_{\mathrm{CH_4}}\,|\Delta_rH°_1|$$

$$\boxed{E_{\max} \approx 1{,}18\times10^{7}\times 890{,}7\times10^{3} \approx 1{,}05\times10^{13}\ \mathrm{J}}$$

Volume d'air nécessaire (air à 20 % de O₂ ; 2 mol de O₂ par mol de CH₄ ; à T et P identiques, les volumes sont proportionnels aux quantités de matière) :

$$\boxed{V_{\mathrm{air}} = \frac{2}{0{,}20}\,V \approx 10\times 2{,}68\times10^{5} \approx 2{,}7\times10^{6}\ \mathrm{m^3}}$$

**e)** Combustion isobare adiabatique : $\Delta H = 0$. On part de 27 °C = 300 K ; l'eau produite (2 mol) est vaporisée ($L_{\mathrm{vap}} = 40{,}8\ \mathrm{kJ\cdot mol^{-1}}$) et les gaz formés sont chauffés à $C_p = 21\ \mathrm{J\cdot mol^{-1}\cdot K^{-1}}$ (en comptant l'azote de l'air nécessaire, soit 8 mol de N₂ par mol de CH₄, 11 mol de gaz au total) :

$$0 = \Delta_rH°_1 + 2L_{\mathrm{vap}} + 11\,C_p\,(T_f - 298)$$

$$T_f = 298 + \frac{890\,700 - 2\times 40\,800}{11\times 21}$$

$$\boxed{T_f \approx 298 + 3503 \approx 3{,}8\times10^{3}\ \mathrm{K}}$$

(Sans compter l'azote de l'air, on trouverait $T_f \approx 1{,}3\times10^{4}$ K, encore plus élevé.) Dans tous les cas, $T_f$ dépasse de très loin la température d'auto-inflammation des herbes sèches et brindilles (≈ 300 °C) : le méthane des bulles **s'auto-enflamme** au contact de l'air, ce qui explique les feux de la taïga et les feux-follets au-dessus des marécages. Le modèle à $C_p$ constants et sans dissociation des produits surestime $T_f$ (réelle ≈ 2000–2300 K), mais la conclusion est robuste.

> [!METHODE]
> Combustion adiabatique isobare : ΔH = 0 = Δ_rH°(298) + [vaporisation éventuelle] + Σ n C_p (T_f − T_i). Toujours vérifier que T_f dépasse la température d'auto-inflammation du combustible ambiant (ici ≈ 300 °C).

#### Compléments de cours — Partie VIII (thermochimie de la combustion)

**Bilan enthalpique.** $\Delta_rH° = \sum \nu_i \Delta_fH°_i$ (produits − réactifs, $\Delta_fH°(\mathrm{corps\ purs\ simples}) = 0$). Combustion du méthane : complète CH₄ + 2 O₂ → CO₂ + 2 H₂O, $\Delta_rH° = -891$ kJ/mol ; incomplète (CO) : $-608$ kJ/mol. Gaz parfait : $n = PV/(RT)$. Flamme adiabatique isobare : $\Delta H = 0$, le réactif part à 300 K, les produits montent à $T_f$ (avec vaporisation de l'eau, $L_{\mathrm{vap}} = 40{,}8$ kJ/mol). Application : bulle de méthane de 40 m → ~10¹³ J ; T_f théorique ~3,8×10³ K ≫ 300 °C → auto-inflammation (feux de forêt, feux-follets).

## Partie IX — Ressources minières de la Sibérie

**IX.A — Le diamant.** **Rappel de cours** : potentiel chimique $\mu = (\partial G/\partial n)_{T,P}$ ; pour un corps pur condensé, $(\partial\mu/\partial P)_T = V_m$ ; la variété stable est celle de plus petit µ ; équilibre entre variétés à µ₁ = µ₂.

**IX.B — Le nickel.** **Rappel de cours** : structure CFC (4 atomes/maille, contact suivant la diagonale de face 4R = a√2, ρ = 4M/(N_Aa³)) ; sites interstitiels octaédriques (a/2 − R) et tétraédriques ; enthalpie libre de réaction $\Delta_rG° = \Delta_rH° - T\Delta_rS°$, $K = e^{-\Delta_rG°/RT}$, lois de van't Hoff (effet de T) et de Le Chatelier (effet de P).

### Q18
> [!INDICATION]
> Définir µ = (∂G/∂n)_{T,P} ; pour un corps pur µ = G_m. La variété stable à 298 K, 1 bar est celle de plus petit µ° : laquelle ?

> [!INDICATION]
> Pour un corps pur, dG = V dP − S dT + µ dn et G = nµ donnent dµ = V_m dP − S_m dT.

> [!INDICATION]
> Équilibre graphite/diamant : µ_g(P) = µ_d(P) avec µ_i(P) = µ°_i + V_{m,i}(P−p°), V_m = M/ρ. En déduire P.

#### Solution
**a)** Le potentiel chimique d'un constituant est $\mu = \left(\dfrac{\partial G}{\partial n}\right)_{T,P}$ ; pour un corps pur, $\mu = G_m$ (enthalpie libre molaire). À 298 K et 1 bar, la variété thermodynamiquement stable est celle de plus petit potentiel chimique : $\mu°(\mathrm{graphite}) = 0 < \mu°(\mathrm{diamant}) = 2{,}88\times10^{3}\ \mathrm{J\cdot mol^{-1}}$, donc **le graphite est la variété stable** dans les conditions habituelles (le diamant est métastable).

**b)** Pour un corps pur en phase condensée, $G = n\mu$ et $\mathrm{d}G = V\,\mathrm{d}P - S\,\mathrm{d}T + \mu\,\mathrm{d}n$ donnent, par identification (Gibbs-Duhem pour un corps pur), $\mathrm{d}\mu = V_m\,\mathrm{d}P - S_m\,\mathrm{d}T$, d'où

$$\boxed{\left(\frac{\partial\mu}{\partial P}\right)_T = V_m}$$

**c)** À l'équilibre entre graphite et diamant à 298 K : $\mu_g(P) = \mu_d(P)$, avec $\mu_i(P) = \mu°_i + V_{m,i}(P - p°)$ (phases condensées incompressibles, $V_m$ constante). Avec $V_m = M/\rho$ et M = 12 g/mol :

$$\mu°_d - \mu°_g = (V_{m,g} - V_{m,d})(P - p°)$$

$$P - p° = \frac{2880}{\frac{0{,}012}{2200} - \frac{0{,}012}{3500}} = \frac{2880}{2{,}03\times10^{-6}}$$

$$\boxed{P \approx 1{,}42\times10^{9}\ \mathrm{Pa} \approx 1{,}4\ \mathrm{GPa}\ (\approx 14\ \mathrm{kbar})}$$

**d)** Commentaire : à 298 K, il faut environ 1,4 GPa pour rendre le diamant stable, parce qu'il est plus dense ($V_m$ plus petit). Le diamant est donc **métastable** aux conditions ambiantes — la transition vers le graphite est cinétiquement bloquée — et on le trouve dans les zones d'impact de météorites, où règnent de très hautes pressions (accompagnées de hautes températures en profondeur terrestre).

> [!METHODE]
> Transition allotropique sous pression : égaler les potentiels chimiques, µ°_d − µ°_g = (V_{m,g} − V_{m,d})ΔP. La variété la plus dense est favorisée par la pression.

### Q19
> [!INDICATION]
> Masse atomique moyenne = somme des (abondance × masse de l'isotope) ; le dernier isotope (⁶⁴Ni) complète à 100 %.

#### Solution
Masse atomique moyenne à partir des cinq isotopes stables (⁵⁸Ni, ⁶⁰Ni, ⁶¹Ni, ⁶²Ni, ⁶⁴Ni ; le dernier complétant à 100 %, soit 0,93 %) :

$$M = 0{,}6808\times 58 + 0{,}2622\times 60 + 0{,}0114\times 61 + 0{,}0363\times 62 + 0{,}0093\times 64$$

$$\boxed{M \approx 58{,}76\ \mathrm{g\cdot mol^{-1}}}$$

### Q20
> [!INDICATION]
> En CFC, 4 atomes par maille et contact suivant la diagonale de face (4R = a√2) ; ρ = 4M/(N_A a³) donne a, puis R.

> [!INDICATION]
> Sites octaédriques : centre et milieux d'arêtes ; rayon max : r_oct + R = a/2. Comparer R(Fe) à r_oct et r_tet (27,8 pm) : substitution ou insertion ?

#### Solution
**a)** En structure cubique à faces centrées (CFC), les atomes se touchent suivant la diagonale d'une face : $4R = a\sqrt{2}$, et $\rho = \dfrac{4M}{N_Aa^3}$. Donc

$$a = \left(\frac{4M}{N_A\rho}\right)^{1/3} = \left(\frac{4\times 58{,}76\times10^{-3}}{6{,}022\times10^{23}\times 8{,}9\times10^{3}}\right)^{1/3}$$

$$\boxed{a \approx 3{,}53\times10^{-10}\ \mathrm{m} = 353\ \mathrm{pm}}$$

$$\boxed{R = \frac{a\sqrt{2}}{4} = \frac{a}{2\sqrt{2}} \approx 125\ \mathrm{pm}}$$

**b)** Sites octaédriques : le centre de la maille et les milieux des 12 arêtes (4 sites par maille). Sites tétraédriques : les 8 sites de coordonnées (1/4, 1/4, 1/4) et équivalents. Rayon maximal d'un atome en site octaédrique (site central entouré de 6 atomes situés à la distance a/2) :

$$r_{\mathrm{oct}} + R = \frac{a}{2}$$

$$\boxed{r_{\mathrm{oct}} = \frac{a}{2} - R \approx 176 - 125 \approx 52\ \mathrm{pm}}$$

Le site tétraédrique (27,8 pm donné) est encore plus exigu. Comme R(Fe) = 124 pm est très voisin de R(Ni) = 125 pm mais très supérieur aux rayons des sites interstitiels, le fer se place sur les nœuds du réseau CFC à la place du nickel : les ferronickels sont des **alliages de substitution**.

> [!PIEGE]
> Alliage de substitution (rayons voisins, atome sur un nœud) ≠ alliage d'insertion (petit atome dans un site interstitiel) : comparer R(Fe) aux rayons des sites, pas seulement à R(Ni).

### Q21
> [!INDICATION]
> Assembler les données : Δ_rH° et Δ_rS° de la réaction Ni(s) + 4 CO(g) → Ni(CO)₄(g) au-dessus de 316 K (passer du liquide au gaz avec Δ_vapH° et Δ_vapS° = Δ_vapH°/T_vap). Alors Δ_rG° = Δ_rH° − TΔ_rS° = α + βT.

> [!INDICATION]
> T_i = −α/β ; K = exp(−Δ_rG°/RT) à 323 K et 433 K. Signes de α et β : exothermique et diminution du nombre de moles de gaz. Effets de T (van't Hoff) et de P (Le Chatelier).

> [!INDICATION]
> c) : la carbonylation est exothermique → il faut refroidir ; Q = n|Δ_rH°| pour 1 tonne. x à l'équilibre : K = x/(1−x)⁴ à 1 bar.

> [!INDICATION]
> d) : loi de van't Hoff pour P_sat(T) du carbonyle à 433 K ; comparer à 20 bar. e) : x/(1−x)⁴ = K(P/p°)³ = 6,3×10⁻³×20³ ≈ 50 → x ≈ 0,66.

#### Solution
On considère la carbonylation : $\mathrm{Ni(s) + 4\,CO(g) \rightleftharpoons Ni(CO)_4(g)}$, au-dessus de 316 K (carbonyle gazeux).

**a)** Pour Ni(CO)₄ liquide, les données donnent $\Delta_rH° = -632 - 4\times(-111) - 0 = -188\ \mathrm{kJ\cdot mol^{-1}}$ et $\Delta_rS° = 320 - 4\times 198 - 30 = -502\ \mathrm{J\cdot mol^{-1}\cdot K^{-1}}$. Le passage à l'état gazeux à 316 K ajoute $\Delta_{\mathrm{vap}}H° = 30\ \mathrm{kJ\cdot mol^{-1}}$ et $\Delta_{\mathrm{vap}}S° = 30000/316 \approx 94{,}9\ \mathrm{J\cdot mol^{-1}\cdot K^{-1}}$. Pour le gaz :

$$\Delta_rH° = -188 + 30 = -158\ \mathrm{kJ\cdot mol^{-1}}$$

$$\Delta_rS° = -502 + 94{,}9 = -407\ \mathrm{J\cdot mol^{-1}\cdot K^{-1}}$$

$$\boxed{\Delta_rG°(T) = \alpha + \beta T = -1{,}58\times10^{5} + 407\,T\ \ \mathrm{(J\cdot mol^{-1})}}$$

Température d'inversion $T_i$ ($\Delta_rG° = 0$) :

$$\boxed{T_i = \frac{158000}{407} \approx 388\ \mathrm{K}}$$

Constantes d'équilibre $K = \exp(-\Delta_rG°/RT)$.

À 50 °C = 323 K : $\Delta_rG° = -158000 + 407\times 323 \approx -2{,}65\times10^{4}\ \mathrm{J\cdot mol^{-1}}$

$$\boxed{K(323\ \mathrm{K}) = \exp\left(\frac{26520}{8{,}31\times 323}\right) \approx 2{,}0\times10^{4}}$$

À 160 °C = 433 K : $\Delta_rG° = -158000 + 407\times 433 \approx +1{,}83\times10^{4}\ \mathrm{J\cdot mol^{-1}}$

$$\boxed{K(433\ \mathrm{K}) = \exp\left(-\frac{18257}{8{,}31\times 433}\right) \approx 6{,}3\times10^{-3}}$$

**b)** Signes : $\alpha < 0$ (réaction **exothermique**) et $\beta = -\Delta_rS° > 0$ car $\Delta_rS° = -407\ \mathrm{J\cdot mol^{-1}\cdot K^{-1}} < 0$ (5 mol de gaz donnent 1 mol de gaz). Effet d'une augmentation **isobare** de température : $\Delta_rG°$ augmente, K diminue (loi de van't Hoff pour une réaction exothermique) → l'équilibre se déplace dans le sens de la **décomposition** de Ni(CO)₄, ce qui est le principe de la purification à 220–250 °C. Effet d'une augmentation **isotherme** de pression : Le Chatelier, $\Delta_rV_{\mathrm{gaz}} = -3$ mol < 0 → la haute pression favorise la **formation** de Ni(CO)₄.

**c)** À $T_1 = 316$ K et $p° = 1$ bar, la carbonylation est fortement exothermique : pour maintenir 50 °C (où K est grand et la réaction avancée), il faut évacuer la chaleur dégagée, d'où le refroidissement vigoureux à l'eau du four. Chaleur à évacuer pour une tonne de nickel ($n = 10^{6}/58{,}76 \approx 1{,}70\times10^{4}$ mol) :

$$\boxed{Q = n\,|\Delta_rH°| \approx 1{,}70\times10^{4}\times 1{,}58\times10^{5} \approx 2{,}7\times10^{9}\ \mathrm{J\ par\ tonne\ de\ Ni}}$$

Fraction molaire x de Ni(CO)₄ à l'équilibre à 316 K et 1 bar (phase gazeuse : CO + Ni(CO)₄, avec $x + x_{\mathrm{CO}} = 1$ et $K = \dfrac{x}{(1-x)^4}\left(\dfrac{p°}{P}\right)^{3} = \dfrac{x}{(1-x)^4}$ à 1 bar ; $K(316\ \mathrm{K}) = \exp\left(\dfrac{29369}{8{,}31\times 316}\right) \approx 7{,}2\times10^{4}$) :

$$\frac{x}{(1-x)^4} \approx 7{,}2\times10^{4}$$

$$\boxed{x \approx 0{,}94}$$

La réaction est bien très avancée dans le sens de l'écriture.

**d)** État physique à 433 K : par la loi de van't Hoff appliquée à l'équilibre liquide-vapeur du carbonyle, $\ln\dfrac{P_{\mathrm{sat}}(433)}{1\ \mathrm{bar}} = -\dfrac{30000}{8{,}31}\left(\dfrac{1}{433} - \dfrac{1}{316}\right) \approx 3{,}09$, soit $P_{\mathrm{sat}}(433\ \mathrm{K}) \approx 22$ bar. À P = 20 bar < 22 bar, le tétracarbonyle est **gazeux** (vapeur non saturée).

**e)** À 433 K et P = 20 bar : $K = \dfrac{x}{(1-x)^4}\left(\dfrac{p°}{P}\right)^{3}$, donc

$$\frac{x}{(1-x)^4} = K\left(\frac{P}{p°}\right)^{3} = 6{,}3\times10^{-3}\times 20^3 \approx 50$$

$$\boxed{x \approx 0{,}66}$$

Commentaire : malgré une constante d'équilibre défavorable à 433 K, la haute pression (20 bar) ramène la fraction molaire de carbonyle à environ 0,66, ce qui permet de carbonylner rapidement à haute température (cinétique favorable) ; c'est tout l'intérêt du procédé Mond.

> [!METHODE]
> Réaction gaz + solide : K = (p_carbonyle/p°)/(p_CO/p°)⁴ = x_carbonyle/x_CO⁴ × (p°/P)⁻³. Effet de P : le facteur (P/p°)³ favorise le côté à moins de moles de gaz quand on exprime x/(1−x)⁴.

#### Compléments de cours — Partie IX (allotropie, cristallographie, équilibre chimique)

**Allotropie du carbone.** µ = G_m ; stabilité = plus petit µ ; (∂µ/∂P)_T = V_m. Graphite stable à 298 K/1 bar (µ° = 0) ; diamant (µ° = 2,88 kJ/mol, plus dense) stable au-dessus de ≈ 1,4 GPa à 298 K, métastable à pression ambiante — d'où les diamants d'impact météoritique.

**Structure CFC.** 4 atomes/maille, 4R = a√2, ρ = 4M/(N_Aa³). Ni : a ≈ 353 pm, R ≈ 125 pm ; sites octaédriques (r_max = a/2 − R ≈ 52 pm) et tétraédriques (27,8 pm). Fe (124 pm) : alliage de substitution.

**Procédé Mond.** Ni(s) + 4 CO(g) ⇌ Ni(CO)₄(g) : Δ_rH° = −158 kJ/mol, Δ_rS° = −407 J·mol⁻¹·K⁻¹, Δ_rG° = −1,58×10⁵ + 407T, T_i ≈ 388 K. Exothermique (refroidir à 50 °C) et déplacée vers la décomposition à haute T (purification à 220–250 °C) ; haute pression favorise la formation (x ≈ 0,66 à 433 K, 20 bar). Changement d'état : P_sat(433 K) ≈ 22 bar > 20 bar → carbonyle gazeux.

## Bilan

**Méthodes à retenir** :

- Référentiels non galiléens : poids apparent $m(\vec{g_0}-\vec{\Upsilon}_e)$, force centrifuge $m\omega^2r$ ; apesanteur en chute libre ; vol zéro-g : $2V_0\sin\alpha/g_0$ (Q1–Q3).
- Gravitation : $2a = r_{\min}+r_{\max}$, $v=\sqrt{g_0R_T^2/a}$, $T=2\pi a/v$, énergie de mise en orbite avec terme de rotation terrestre, visibilité $\arccos(R_T/a)/\pi$, loi des aires pour le rendez-vous orbital (Q4–Q6, Q9).
- Fusée : décollage si $D \geq m_0g_0/u$ ; $v = u\ln(m_0/m)-g_0t$ ; apogée par TEC ; champ uniforme valable à ~10 % près à 400 km (Q7–Q8).
- Équilibres dissous/gaz : loi de Henry (maladie de décompression) ; ébullition si $P < P_{\mathrm{sat}}(T)$ (Q10).
- Ondes dans un plasma : $\gamma = -ine^2/(m_e\omega)$, $k^2c^2 = \omega^2-\omega_c^2$, filtre passe-haut ($\lambda<\lambda_c$), $v_g = c\sqrt{1-(\lambda/\lambda_c)^2}$, dispersion FM (aigus d'abord) ; réseaux : $d\cos\theta = m\lambda$, intensité ∝ N² (Q11–Q12).
- Thermique : résistances en série/parallèle, bilan $P_m - P_e = \Delta T/R$ ; diffusion : onde thermique amortie, $\delta = \sqrt{2\lambda/(\mu c\omega)}$ (Q13–Q16).
- Chimie : $\Delta_rH°$ par les enthalpies de formation, combustion adiabatique ($\Delta H = 0$), $(\partial\mu/\partial P)_T = V_m$ et transition allotropique sous pression, CFC ($4R=a\sqrt2$), $\Delta_rG° = \Delta_rH° - T\Delta_rS°$, $K = e^{-\Delta_rG°/RT}$, van't Hoff et Le Chatelier (Q17–Q21).

**Pré-requis à revoir** : PFD en référentiel non galiléen, lois de Kepler et énergie des orbites, équation de Tsiolkovski, équations de Maxwell et ondes planes, loi de Fourier et équation de la diffusion, thermochimie des combustions, potentiel chimique et changements d'état, cristallographie CFC et sites interstitiels, constantes d'équilibre et déplacement des équilibres.

**Questions classiques transposables à d'autres sujets** : Q3 (durée de chute libre parabolique), Q5 (énergie de mise en orbite), Q6 (visibilité d'un satellite), Q7 (fusée en champ uniforme), Q9 (loi des aires et rendez-vous), Q11 (plasma ionosphérique, filtre passe-haut), Q12 (réseau d'antennes), Q13 (résistances thermiques et bilan humain), Q16 (onde thermique, profondeur du pergélisol), Q17 (combustion du méthane), Q18 (transition allotropique sous pression), Q20 (maille CFC), Q21 (procédé Mond, effet de T et de P sur un équilibre).

**Limites** : les questions appuyées sur les figures 3 à 8 (images non OCRisées) — notamment Q8 (relevés des figures 4 et 5) et la fréquence de porteuse de la figure 5 en Q11g — ont été traitées par la méthode et les ordres de grandeur déductibles du texte ; les lectures exactes sont à confirmer sur le sujet original. Quelques données imprimées de façon ambiguë (conductivité du sol en partie VII, enthalpie de vaporisation en partie VIII, masses isotopiques en Q19) ont été interprétées au sens physiquement cohérent ; la revue détaille ces points.
