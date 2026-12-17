# CCINP MP — Physique-chimie 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b2685ad7df32e3a18e86d65410161769f1792583#diff-69d676d8e2513a3179f73c0a68cfa8b84d448b53ea58c7e3f6acadaee0bd107a) |

## Présentation du sujet

Épreuve spécifique de Physique-Chimie de la filière MP (MP2PC), session 2022 : durée 4 h, calculatrices autorisées. Le sujet s'articule autour de la première sortie extravéhiculaire d'Alexeï Leonov (18 mars 1965, vaisseau Voskhod-2) et comporte **neuf parties indépendantes**, pour **21 questions** (Q1 à Q21, avec sous-questions). C'est un sujet de révision très complet, qui balaie presque tout le programme de physique-chimie de MP.

**Découpage et notions mobilisées** :

- **Parties I–III (mécanique)** : poids apparent en référentiel non galiléen, force d'inertie centrifuge, vol parabolique (Q1–Q3) ; gravitation képlérienne (ellipse, vitesse et période sur orbite circulaire, énergie de mise en orbite avec rotation terrestre, durée de visibilité), équation de fusée avec pesanteur, loi des aires et problème de rendez-vous orbital (Q4–Q9) ;
- **Partie IV (physico-chimie)** : loi de Henry, maladie de décompression, pression de vapeur saturante et ébullition des liquides biologiques (Q10) ;
- **Partie V (électromagnétisme)** : onde plane dans un plasma (conductivité complexe, relation de dispersion, filtre passe-haut, vitesse de groupe, dispersion en modulation de fréquence), réseau d'antennes et formule des réseaux (Q11–Q12) ;
- **Parties VI–VII (thermodynamique)** : résistances thermiques (conduction, convection-rayonnement, série/parallèle) et bilan de puissance du corps humain ; diffusion thermique dans le sol, onde thermique amortie, pergélisol (Q13–Q16) ;
- **Parties VIII–IX (chimie)** : Lewis, thermochimie des combustions du méthane, bilan isobare adiabatique ; allotropie du carbone, cristallographie CFC, procédé Mond (équilibre chimique, van't Hoff, Le Chatelier) (Q17–Q21).

**Difficulté et gestion du temps** : 4 h pour 21 questions (plusieurs à sous-parties), soit environ 11 min par question en moyenne. Les questions de calcul direct (Q2, Q3b, Q4, Q6, Q7b–c, Q11g–h, Q13, Q16d–e, Q17c–d, Q19, Q20a, Q21) rapportent vite des points : les faire en priorité. Les questions de raisonnement (Q1, Q5b, Q7a, Q8, Q9, Q10, Q11a–f, Q12, Q14, Q18, Q21b) demandent des justifications courtes mais rigoureuses. **Questions abordables à ne pas laisser passer** : Q3b (formule de chute libre), Q4 (vitesse et période circulaires), Q11g (application numérique directe), Q13a–b (définitions de résistances thermiques), Q17c (enthalpie de réaction), Q19 (moyenne pondérée), Q20a (maille CFC).

## Partie I — Préparation des cosmonautes

Cette partie (Q1–Q3) introduit le poids apparent en référentiel non galiléen, puis l'entraînement des cosmonautes : centrifugeuse (rotation uniforme) et vol parabolique (chute libre). **Rappel de cours** : dans un référentiel R′ en translation accélérée par rapport à un référentiel galiléen R, le PFD s'écrit $m\vec{a}_{R'} = \sum\vec{F} - m\vec{\Upsilon}_e$ ; le terme $-m\vec{\Upsilon}_e$ est la force d'inertie d'entraînement, et en rotation uniforme la force d'inertie centrifuge vaut $m\omega^2r\,\vec{u}_r$. En chute libre ($\vec{a} = \vec{g_0}$), le poids est exactement compensé par la force d'inertie dans le référentiel de l'avion : apesanteur.

### Q1
> [!INDICATION]
> Dans R galiléen, une seule force de gravitation s'exerce : l'exprimer avec le champ de pesanteur $\vec{g_0}$.

> [!INDICATION]
> Dans R′ accéléré, réécrire le PFD en faisant apparaître l'accélération d'entraînement. Quelle force s'ajoute alors au poids dans ce référentiel ?

#### Solution
**Poids.** Dans le référentiel terrestre R supposé galiléen, la force de poids (force de gravitation exercée par la Terre) appliquée à une masse m est

$$\vec{P} = m\,\vec{g_0}$$

avec $\vec{g_0}$ champ de pesanteur terrestre, de norme $g_0 = 9{,}81\ \mathrm{m\cdot s^{-2}}$ au sol.

**Force d'inertie.** Si le référentiel R′ est en translation par rapport à R avec l'accélération $\vec{\Upsilon}_e$, le PFD dans R′ (non galiléen) s'écrit $m\vec{a}_{R'} = \sum\vec{F}_{\text{réelles}} - m\vec{\Upsilon}_e$ : la force d'inertie d'entraînement est

$$\vec{F}_{ie} = -m\,\vec{\Upsilon}_e$$

Pour un point fixe dans un référentiel tournant, la même expression s'applique avec l'accélération d'entraînement locale. La force de Coriolis est alors nulle.

**Poids apparent.** Dans R′, on définit le poids apparent comme la résultante du poids et de la force d'inertie d'entraînement :

$$\vec{P}_{\mathrm{app}} = \vec{P} + \vec{F}_{ie} = m\left(\vec{g_0} - \vec{\Upsilon}_e\right)$$

L'« accélération subie » au sens de l'énoncé est le vecteur $\vec{g_0} - \vec{\Upsilon}_e$ : une accélération subie de $4g_0$ au départ donne $\vec{P}_{\mathrm{app}} = 4mg_0\,\vec{u}$, et une décélération de $-10g_0$ à la rentrée donne $\vec{P}_{\mathrm{app}} = -10mg_0\,\vec{u}$, conformément à la remarque de l'énoncé.

> [!METHODE]
> À l'équilibre sur une balance, écrire la somme vectorielle du poids apparent et de la réaction du support. Une balance mesure la composante normale de l'effort de contact.

### Q2
> [!INDICATION]
> En rotation uniforme autour d'un axe, quelle est la force d'inertie (centrifuge) subie par un point à la distance r de l'axe ?

> [!INDICATION]
> Sur la balançoire, le poids apparent est la somme du poids et de la force centrifuge : où sa norme est-elle maximale, où minimale ?

> [!INDICATION]
> Imposer la valeur demandée au point où les deux forces ont même sens.

#### Solution
**Force d'inertie centrifuge.** Dans le référentiel tournant à la vitesse angulaire $\omega$ autour de l'axe fixe $\Delta$, un point M situé à la distance r de l'axe subit la force d'inertie centrifuge

$$\vec{F}_{ic} = m\,\omega^2 r\,\vec{u}_r$$

(opposée à l'accélération d'entraînement $-\omega^2 r\,\vec{u}_r$).

**Poids apparents extrêmes.** Sur la balançoire (centre de masse à r = 2 m de l'axe horizontal), le poids apparent est $\vec{P}_{\mathrm{app}} = m\vec{g_0} + m\omega^2 r\,\vec{u}_r$. Sa norme est maximale en bas de la trajectoire ($\vec{u}_r$ de même sens que $\vec{g_0}$) :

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
> À quel instant la vitesse verticale s'annule-t-elle ? Utiliser la symétrie de la parabole pour estimer la durée entre l'entrée et le retour à la même altitude.

#### Solution
**a)** Pendant la manœuvre parabolique, la résultante des forces utiles s'exerçant sur l'avion se réduit à son poids (la poussée des réacteurs compense la traînée) : son accélération dans le référentiel terrestre est $\vec{g_0}$. Dans le référentiel de l'avion, la force d'inertie $-m\vec{g_0}$ compense exactement le poids : le poids apparent y est nul, d'où l'**apesanteur** ressentie à bord.

**b)** La portion parabolique est la parabole de chute libre de même sommet. En notant $V_0 = 685\ \mathrm{km\cdot h^{-1}} = 190{,}3\ \mathrm{m\cdot s^{-1}}$ et $\alpha = 50°$ l'inclinaison de la vitesse au début du mouvement parabolique, le sommet est atteint après $t_s = V_0\sin\alpha/g_0$ ; en supposant les deux extrémités de la phase de chute libre symétriques par rapport à la verticale du sommet, la durée d'apesanteur vaut

$$\Delta t = \frac{2V_0\sin\alpha}{g_0}$$

$$\boxed{\Delta t = \frac{2\times 190{,}3\times \sin 50°}{9{,}81} \approx 29{,}7\ \mathrm{s} \approx 30\ \mathrm{s}}$$

conforme à la valeur annoncée sur la figure 2 (30 s).

> [!METHODE]
> Pour le vol zéro-g, convertir la vitesse en m/s (diviser par 3,6). Du lancement au retour à l'altitude initiale, la durée de chute libre vaut $2V_0\sin\alpha/g_0$.

#### Compléments de cours — Partie I (référentiels non galiléens, apesanteur)

**Poids apparent.** Dans un référentiel R′ en translation par rapport à un référentiel galiléen R, le PFD s'écrit $m\vec{a}_{R'} = \sum\vec{F} + \vec{F}_{ie}$ avec $\vec{F}_{ie} = -m\vec{\Upsilon}_e$ ($\vec{\Upsilon}_e$ : accélération de R′ par rapport à R). Le poids apparent $\vec{P}_{\mathrm{app}} = m\vec{g_0} + \vec{F}_{ie}$ est l'opposé de la réaction du support lorsque celui-ci immobilise à lui seul la masse dans R′. Une balance horizontale en mesure la norme si le poids apparent est vertical et dirigé vers le bas. En chute libre ($\vec{\Upsilon}_e = \vec{g_0}$), il est nul : apesanteur.

**Rotation uniforme.** En rotation à $\omega$ autour d'un axe fixe, la force d'inertie centrifuge est $\vec{F}_{ic} = m\omega^2r\,\vec{u}_r$ (r : distance à l'axe). Dans un manège à axe horizontal, le poids apparent vaut $m\vec{g_0} + m\omega^2r\,\vec{u}_r$ : maximal en bas, minimal en haut.

**Parabole de chute libre.** Un projectile lancé à la vitesse $V_0$ inclinée de $\alpha$ décrit une parabole symétrique par rapport à la verticale de son sommet ; la durée entre le lancement et le retour à la même altitude est $2V_0\sin\alpha/g_0$ — c'est la durée du vol zéro-g (Q3 : ≈ 30 s).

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

Par la suite, on assimile l'orbite au cercle de rayon a. La projection radiale du principe fondamental de la dynamique donne $v^2/a=GM_T/a^2$. Avec $GM_T = g_0R_T^2$, la vitesse circulaire vaut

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
> Pour b), quels autres éléments la fusée doit-elle accélérer ? Quelles forces freinent sa montée ?

#### Solution
**a)** Dans le référentiel géocentrique, l'énergie mécanique du satellite sur l'orbite circulaire de rayon a vaut $E_{\mathrm{orb}} = -\dfrac{mg_0R_T^2}{2a}$. Au sol à Baïkonour (latitude $\lambda$), avant le lancement, le satellite possède l'énergie potentielle $-\dfrac{mg_0R_T^2}{R_T}$ et l'énergie cinétique due à la rotation terrestre $\frac{1}{2}m(\omega_T R_T\cos\lambda)^2$. L'énergie à fournir est donc

$$\Delta E = E_{\mathrm{orb}} - E_{\mathrm{sol}} = mg_0R_T\left(1 - \frac{R_T}{2a}\right) - \frac{1}{2}m\omega_T^2R_T^2\cos^2\lambda$$

Avec $\lambda = 45^\circ 57^{\prime}53^{\prime\prime}$ (soit $\cos\lambda \approx 0{,}695$) et $m = 1000$ kg :

$$\boxed{\Delta E \approx 1000\times 9{,}81\times 6{,}37\times10^{6}\times\left(1 - \frac{6370}{13382}\right) - \frac{1000}{2}\times(7{,}29\times10^{-5}\times 6{,}37\times10^{6}\times 0{,}695)^2 \approx 3{,}27\times10^{10}\ \mathrm{J}}$$

**b)** En réalité, l'énergie à fournir à la fusée est beaucoup plus grande : pertes par frottement dans l'atmosphère pendant la traversée des basses couches ; pertes « par gravité » (la poussée s'exerce pendant toute la montée, en luttant contre la pesanteur, au lieu d'une impulsion instantanée idéale) ; et surtout énergie nécessaire pour accélérer la masse du carburant et de la structure eux-mêmes (rendement de la fusée, équation de Tsiolkovski).

> [!PIEGE]
> La rotation terrestre apporte déjà une énergie cinétique de $\frac12m\omega_T^2R_T^2\cos^2\lambda \approx 5{,}21\times10^7\ \mathrm{J}$ pour 1 000 kg, soit $5{,}21\times10^4\ \mathrm{J\cdot kg^{-1}}$.

### Q6
> [!INDICATION]
> À l'apparition en A, la droite BA est tangente à la Terre en B : le triangle CBA est rectangle en B. Exprimer cos φ (angle au centre ACB) avec R_T et a.

> [!INDICATION]
> La durée de visibilité correspond à l'arc AQD d'angle au centre 2φ parcouru à la vitesse angulaire 2π/T.

#### Solution
Le vaisseau est visible de B tant qu'il est au-dessus de l'horizon de B. À l'apparition en A (et à la disparition en D), la droite BA (resp. BD) est tangente à la Terre en B : le triangle CBA est rectangle en B. Avec $\varphi = \widehat{ACB}$ :

$$\cos\varphi = \frac{CB}{CA} = \frac{R_T}{a}$$

Le vaisseau décrit l'arc AQD, d'angle au centre $2\varphi$, à la vitesse angulaire $2\pi/T$. La durée de visibilité $\theta$ vérifie donc

$$\frac{\theta}{T} = \frac{2\varphi}{2\pi} = \frac{\arccos(R_T/a)}{\pi}$$

$$\boxed{\frac{\theta}{T} = \frac{\arccos(6370/6691)}{\pi} = \frac{0{,}311}{\pi} \approx 0{,}099}$$

soit environ 540 s ≈ 9 min de visibilité par révolution.

> [!METHODE]
> Visibilité d'un satellite depuis le sol : tangente à la Terre au point d'observation, triangle rectangle, θ/T = arccos(R_T/a)/π.

### Q7
> [!INDICATION]
> Exprimer la poussée à partir du débit de gaz éjectés. À quelle force la comparer au décollage ?

> [!INDICATION]
> Phase 1 : diviser l'équation du mouvement par m(t) et intégrer (poser m(t) = m₀ − m_comb α t) ; phase 2 : plus de poussée, seul le poids agit.

> [!INDICATION]
> Pour h, intégrer v(t) entre 0 et t₁ (le résultat est donné dans l'énoncé). Pour t₂, annuler v en phase 2. Pour H, appliquer le TEC entre t₁ et t₂.

#### Solution
On oriente l'axe vertical ascendant. Le PFD appliqué à la fusée (système ouvert) dans le référentiel géocentrique, avec la poussée $-u\,\mathrm{d}m/\mathrm{d}t$ et sans frottement, s'écrit

$$m\frac{\mathrm{d}v}{\mathrm{d}t} = -mg_0 - u\frac{\mathrm{d}m}{\mathrm{d}t}$$

C'est l'équation (1) de l'énoncé.

**a)** Au départ, $v(0)=0$. Pour avoir une accélération initiale strictement positive, la poussée doit dépasser le poids initial, soit

$$-u\frac{\mathrm{d}m}{\mathrm{d}t}\Big|_{0} > m_0 g_0$$

Le débit massique éjecté $D=-\mathrm{d}m/\mathrm{d}t$ doit donc dépasser le seuil

$$\boxed{D_{\min}=\frac{m_0g_0}{u}=392{,}4\ \mathrm{kg\cdot s^{-1}}}$$

À l'égalité, l'accélération initiale est nulle. Avec les données de b), $D=\alpha m_{\mathrm{comb}}=450\ \mathrm{kg\cdot s^{-1}}$, ce qui permet le décollage.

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

$$\frac{1}{2}Mv^2(t_2) - \frac{1}{2}Mv_1^2 = -Mg_0(H - h)$$

Comme $v(t_2) = 0$, il vient $H = h + \dfrac{v_1^2}{2g_0}$ :

$$\boxed{H = 126\,541 + \frac{(2197)^2}{2\times 9{,}81} \approx 3{,}73\times10^{5}\ \mathrm{m} \approx 373\ \mathrm{km}}$$

**Discussion de l'hypothèse d'uniformité du champ de pesanteur** : à 373 km d'altitude, $g = g_0\left(\dfrac{R_T}{R_T+H}\right)^2 \approx 8{,}8\ \mathrm{m\cdot s^{-2}}$, soit environ 11 % de moins que $g_0$.

À $h$ et $v_1$ fixés, le modèle uniforme surestime le freinage gravitationnel et sous-estime donc $H$. L'écart relatif sur $g$ au sommet ne mesure pas directement l'erreur sur $H$. L'ordre de grandeur reste correct.

**d)** La combustion s'achève à $h\simeq127\ \mathrm{km}$, sous le périgée (167 km). Le sommet $H\simeq373\ \mathrm{km}$ dépasse l'altitude de l'orbite circulaire équivalente (321 km) et reste sous l'apogée (475 km). La montée prend quelques centaines de secondes ($t_2\simeq424\ \mathrm{s}$, soit **environ 7 min** jusqu'au sommet). C'est un ordre de grandeur du délai de mise en orbite. Le tir vertical seul ne permet aucune satellisation, car il manque la vitesse tangentielle de $7{,}71\ \mathrm{km\cdot s^{-1}}$ calculée en Q4.

> [!METHODE]
> Fusée en champ uniforme : v = u ln(m₀/m) − g₀t (Tsiolkovski + perte par gravité) ; altitude par intégration ; apogée par TEC en phase balistique, H = h + v₁²/(2g₀).

> [!PIEGE]
> À 373 km, $g$ a diminué d'environ 11 %. Le champ uniforme suffit pour une estimation de l'altitude.

### Q8
> [!INDICATION]
> Relever l'heure de lancement sur la figure 4. Retrancher la durée de montée de Q7d au temps écoulé jusqu'au début de la sortie, puis comparer à la période de Q4.

> [!INDICATION]
> Sur la figure 5, repérer la date et les premiers ordres de descente manuelle. Distinguer les tours effectués depuis la sortie et ceux effectués depuis la mise en orbite.

#### Solution
**Première proposition.** La figure 4 situe le lancement le 18 mars à 7 h 00 TU et le début de la sortie à 8 h 30 TU. En retranchant les quelque 7 min de montée (Q7d), on obtient $90-7=83$ min en orbite, soit $83/90{,}8\simeq0{,}91$ tour (Q4). La sortie débute donc bien **vers la fin de la première orbite**.

**Seconde proposition.** Le 19 mars, la figure 5 signale les premiers ordres de descente manuelle vers 7 h 15 TU. Depuis le début de la sortie, il s'est écoulé 22 h 45 min, soit $1365/90{,}8\simeq15{,}0$ tours. Depuis la mise en orbite, vers 7 h 07 la veille, on compte $1448/90{,}8\simeq15{,}9$ tours. **Une quinzaine de tours** est donc un bon ordre de grandeur. Le rétrofreinage lui-même intervient plus tard, vers 8 h 35 TU.

#### Compléments de cours — Partie II (gravitation, fusée)

**Lois de Kepler et orbites circulaires.** Pour un satellite de masse m en orbite circulaire de rayon a : $v = \sqrt{GM_T/a}$, $T = 2\pi\sqrt{a^3/GM_T}$, énergie mécanique $E = -GM_Tm/(2a)$, énergie cinétique $E_c = +GM_Tm/(2a)$ (en remplaçant $v^2$ dans $mv^2/2$).

Ellipse de foyer C : $r_{\min} = a(1-e)$, $r_{\max} = a(1+e)$, d'où $2a = r_{\min}+r_{\max}$.

**Mise en orbite.** L'énergie à fournir depuis le sol (latitude λ) vaut $\Delta E = mg_0R_T(1 - R_T/2a) - \frac{1}{2}m\omega_T^2R_T^2\cos^2\lambda$ : le terme de rotation terrestre (lancement vers l'est) diminue l'énergie à fournir.

**Équation de la fusée.** Système ouvert, poussée $F = -u\,\mathrm{d}m/\mathrm{d}t$ ; en champ uniforme, avec axe ascendant : $m\,\mathrm{d}v/\mathrm{d}t = -mg_0 - u\,\mathrm{d}m/\mathrm{d}t$, qui s'intègre en $v = u\ln(m_0/m) - g_0t$. Pour une accélération initiale positive, $-u\,\mathrm{d}m/\mathrm{d}t > m_0g_0$ au départ. En phase balistique (plus de combustion), TEC : $H = h + v_1^2/(2g_0)$.

## Partie III — Début de la sortie

**Rappel de cours** : dans le référentiel géocentrique (galiléen), tout corps soumis à la seule gravitation terrestre a un mouvement képlérien : le moment cinétique par unité de masse h est conservé, et la **loi des aires** dit que la vitesse aréolaire $\mathrm{d}A/\mathrm{d}t = h/2$ est constante. Une impulsion **radiale** ne change pas la composante orthoradiale de la vitesse, donc ne change pas h.

### Q9
> [!INDICATION]
> L'impulsion est radiale : quelle composante de la vitesse est modifiée, quelle composante est conservée ? En déduire le moment cinétique par unité de masse $h$ du capuchon.

> [!INDICATION]
> Comparer les vitesses aréolaires des deux corps. Quelle grandeur faut-il encore comparer pour connaître le rapport des périodes ?

> [!INDICATION]
> Aux distances extrêmes, la vitesse radiale du capuchon est nulle. Utiliser l'énergie à ces deux points pour trouver les axes de l'ellipse, puis examiner l'effet d'une très faible impulsion.

#### Solution
Le surcroît de vitesse $\vec{v_0}$ est dans le plan orbital et orthogonal à la trajectoire, donc radial : il ne modifie pas la composante orthoradiale de la vitesse. Le moment cinétique par unité de masse du capuchon est donc celui du vaisseau :

$$h_{\mathrm{cap}}=h_{\mathrm{vaisseau}}=a\,v_c$$

Par la **loi des aires**, les deux corps ont la même vitesse aréolaire $h/2$, où $h=a\,v_c=\sqrt{GM_Ta}$. Le rapport de leurs périodes est donc celui des aires de leurs orbites. Il reste à comparer ces aires.

Posons $\varepsilon=v_0/v_c\ll1$ avec $v_c^2=GM_T/a$. L'énergie mécanique par unité de masse du capuchon vaut $(v_c^2+v_0^2)/2-GM_T/a$. Aux distances extrêmes $r_-$ et $r_+$, la vitesse est purement orthoradiale, de norme $h/r$. La conservation de l'énergie donne

$$\frac{h^2}{2r^2}-\frac{GM_T}{r}=-\frac{v_c^2}{2}(1-\varepsilon^2)$$

En divisant par $v_c^2/2$, on obtient $(a/r-1)^2=\varepsilon^2$, donc $r_-=a/(1+\varepsilon)$ et $r_+=a/(1-\varepsilon)$.

Le demi-grand axe vaut $a'=(r_++r_-)/2=a/(1-\varepsilon^2)$. À l'une des extrémités du petit axe, les distances aux deux foyers sont égales et leur somme vaut $2a'$. Chacune vaut donc $a'$. Par Pythagore, avec $b'$ le demi-petit axe, $b'^2=a'^2-[(r_+-r_-)/2]^2=r_+r_-$.

La surface délimitée par l'ellipse se déduit du disque unité par deux dilatations de facteurs $a'$ et $b'$. Il vient donc

$$\frac{T_{\mathrm{cap}}}{T}=\frac{\pi a'b'}{\pi a^2}=(1-\varepsilon^2)^{-3/2}\simeq 1+\frac32\varepsilon^2$$

Quand le capuchon repasse au point de lâcher, le vaisseau ne l'a dépassé que d'un arc de longueur $2\pi a(T_{\mathrm{cap}}/T-1)\simeq3\pi a\varepsilon^2$. **La récupération est donc possible après environ un tour si l'impulsion est assez faible pour que cet écart reste à portée.** Le retour simultané n'est exact qu'au premier ordre.

> [!METHODE]
> La loi des aires fixe la durée d'un tour quand on connaît à la fois l'aire de l'orbite et la vitesse aréolaire. Ici, la première varie au second ordre et la seconde reste inchangée.

## Partie IV — Difficultés du retour dans le vaisseau

**Rappel de cours** : pour un équilibre de dissolution A(dissous) ⇌ A(gaz), la constante d'équilibre relie l'activité du gaz (pression partielle) à celle du soluté (concentration), d'où la loi de Henry $c = k_H\,p_{\mathrm{gaz}}$. Si la pression partielle du gaz dissous au-dessus du liquide diminue brutalement, une solution initialement à l'équilibre devient sursaturée et des bulles peuvent apparaître. Par ailleurs, un liquide bout quand sa pression de vapeur saturante atteint la pression extérieure : à 37 °C, $P_{\mathrm{sat}}(\mathrm{eau}) = 60$ hPa.

### Q10
> [!INDICATION]
> Écrire $K^\circ(T)$ avec les activités du gaz et du soluté. Quelle borne la pression totale donne-t-elle sur la pression partielle finale de diazote ?

> [!INDICATION]
> Que se passe-t-il pour l'eau du corps si la pression ambiante tombe sous sa pression de vapeur saturante à 37 °C ?

#### Solution
**a)** Pour l'équilibre $\mathrm{N_2(dissous)}\rightleftharpoons\mathrm{N_2(g)}$ en solution diluée, $K^\circ=(p_{\mathrm{N_2}}/p^\circ)/(c_{\mathrm{N_2}}/c^\circ)$. On en tire la loi de Henry

$$c_{\mathrm{eq}}=\frac{c^\circ}{K^\circ}\frac{p_{\mathrm{N_2}}}{p^\circ}$$

La pression partielle initiale du diazote n'est pas précisée. Supposons par exemple le sang initialement à l'équilibre avec de l'air à 1 bar, soit $p_{\mathrm{N_2}}\simeq0{,}79\ \mathrm{bar}$. Avec $K^\circ=1640$, $p^\circ=1\ \mathrm{bar}$ et $c^\circ=1\ \mathrm{mol\cdot L^{-1}}$, on trouve $c_i\simeq4{,}8\times10^{-4}\ \mathrm{mol\cdot L^{-1}}$.

Après détente, $p_{\mathrm{N_2}}\leq 0{,}270\ \mathrm{bar}$, donc $c_{\mathrm{eq}}\leq1{,}65\times10^{-4}\ \mathrm{mol\cdot L^{-1}}$. Si la baisse de pression est rapide, le sang n'a pas le temps d'éliminer l'excès de diazote. Cette **sursaturation** peut entraîner la formation de bulles et provoquer la maladie de décompression.

**b)** À 37 °C, la pression de vapeur saturante de l'eau vaut $P_{\mathrm{sat}}=60\ \mathrm{hPa}$. Dans le vide, l'eau des liquides corporels exposés à la pression ambiante entrerait en ébullition à cette température. Il faut donc **maintenir la pression au-dessus de 60 hPa** pour éviter ce phénomène. À 270 hPa, cette condition est satisfaite, même si le risque de dégazage du diazote subsiste.

> [!PIEGE]
> Distinguer l'ébullition de l'eau et le dégagement de diazote dissous. À 270 hPa, on est au-dessus de la pression de vapeur saturante de l'eau à 37 °C, mais la solubilité du diazote peut avoir fortement diminué.

#### Compléments de cours — Partie IV (loi de Henry, ébullition)

**Loi de Henry.** Pour un gaz dissous à l'équilibre avec sa phase gazeuse, $p_{\mathrm{gaz}}/p° = K°\,c/c°$ : la concentration dissoute est proportionnelle à la pression partielle du gaz au-dessus du liquide. Une baisse rapide de cette pression peut entraîner une sursaturation et un dégazage (bulles de N₂ dans le sang : maladie de décompression des plongeurs et des cosmonautes).

**Ébullition.** Un liquide bout lorsque sa pression de vapeur saturante atteint la pression extérieure. À 37 °C, $P_{\mathrm{sat}}(\mathrm{eau}) = 60$ hPa : en dessous de cette pression (limite d'Armstrong), l'eau exposée à cette pression entre en ébullition — d'où la pressurisation obligatoire des scaphandres.

## Partie V — Communications entre le vaisseau et le centre terrestre

Cette partie étudie la propagation d'une onde électromagnétique plane dans l'ionosphère modélisée par un plasma d'électrons (Q11), puis un réseau d'antennes (Q12). **Rappel de cours** : équations de Maxwell ; en notation complexe, pour une onde plane progressive selon z, $\vec{\nabla}\wedge\vec{E} = -ik\,\vec{e_z}\wedge\vec{E}$ et $\partial/\partial t \to i\omega$. Dans un plasma peu dense, on néglige ici le courant ionique ; le PFD linéarisé donne une conductivité complexe purement imaginaire, d'où une relation de dispersion du type $k^2c^2 = \omega^2 - \omega_p^2$. Pour un réseau de N antennes cohérentes de pas d, la formule des réseaux est $d\cos\theta = m\lambda$.

### Q11
> [!INDICATION]
> Pour a) et b), lire la phase et la polarisation, puis comparer le mouvement des électrons à celui des ions. Relier la vitesse électronique au courant.

> [!INDICATION]
> Pour c) à e), écrire les quatre équations de Maxwell avec $\vec j=\gamma\vec E$, éliminer $\vec B$ et examiner le signe de $k^2$. Dériver la relation de dispersion pour obtenir la vitesse de groupe.

> [!INDICATION]
> Pour f), distinguer la fréquence du son et les fréquences radio qui le transportent. Pour g) et h), relever la fréquence de la balise sur la figure 5 et la comparer aux coupures pour les trois densités données.

#### Solution
**a)** $\vec{E}_{\mathrm{phys}} = E_0\cos(\omega t - kz)\,\vec{e_x}$ est une **onde plane harmonique progressive** : polarisée rectilignement suivant $\vec{e_x}$, se propageant vers les z croissants (forme $\omega t - kz$), de pulsation $\omega$ et de vecteur d'onde $\vec{k} = k\vec{e_z}$, de vitesse de phase $v_\varphi = \omega/k$ (égale à c dans le vide).

Le champ magnétique associé est transverse, $\vec B_{\mathrm{phys}}=(k/\omega)\vec e_z\wedge\vec E_{\mathrm{phys}}$ (voir c). Dans le vide, $k/\omega=1/c$. L'onde est transverse électromagnétique (TEM).

**b)** Les ions, beaucoup plus lourds que les électrons, contribuent très peu au courant à cette fréquence. On néglige les collisions sur une période dans ce plasma dilué, ainsi que le poids. On suppose les oscillations faibles et non relativistes. Pour l'onde propagative, le rapport des forces magnétique et électrique est de l'ordre de $vB/E=v/v_\varphi\leq v/c\ll1$. Au premier ordre, le PFD sur un électron s'écrit

$$m_e\frac{\mathrm{d}\vec{v}}{\mathrm{d}t} = -e\vec{E}$$

En notation complexe, $\vec{v} = \dfrac{ie}{m_e\omega}\vec{E}$. La densité de courant $\vec{j} = -ne\vec{v}$ donne alors

$$\vec{j} = -\frac{ine^2}{m_e\omega}\vec{E}$$

$$\boxed{\gamma = -\frac{i\,ne^2}{m_e\omega}}$$

**c)** On utilise les équations de Maxwell du vide avec les sources du plasma. Pour cette onde transverse, le plasma reste localement neutre ($\rho=0$) et $\vec j=\gamma\vec E$. La constante $\mu_0$ est la perméabilité du vide.

$$\vec{\nabla}\cdot\vec{E} = 0$$

$$\vec{\nabla}\cdot\vec{B} = 0$$

$$\vec{\nabla}\wedge\vec{E} = -\frac{\partial\vec{B}}{\partial t}$$

$$\vec{\nabla}\wedge\vec{B} = \mu_0\varepsilon_0\frac{\partial\vec{E}}{\partial t} + \mu_0\gamma\vec{E}$$

Avec la convention $e^{i(\omega t-kz)}$, on remplace $\vec\nabla$ par $-ik\vec e_z$ et $\partial_t$ par $i\omega$. Les divergences nulles imposent des champs transverses. Maxwell-Faraday donne

$$\vec B=\frac{k}{\omega}\vec e_z\wedge\vec E=\frac{k}{\omega}E_0e^{i(\omega t-kz)}\vec e_y$$

Ainsi, $\vec E$, $\vec B$ et $\vec e_z$ forment un trièdre direct pour $k>0$ réel. En reportant dans Maxwell-Ampère, on obtient

$$-ik\vec e_z\wedge\vec B=\frac{ik^2}{\omega}\vec E=\left(\frac{i\omega}{c^2}+\mu_0\gamma\right)\vec E$$

D'où, avec $\mu_0\varepsilon_0=1/c^2$,

$$k^2 = \frac{\omega^2}{c^2} - i\omega\mu_0\gamma$$

Dans le vide sans courant, on retrouve $k=\omega/c$ pour la propagation vers les $z$ croissants. Dans le plasma, en injectant l'expression de $\gamma$ :

$$\boxed{k^2 = \frac{\omega^2 - \omega_c^2}{c^2}}$$

avec $\omega_c^2 = \dfrac{ne^2}{m_e\varepsilon_0} = \left(\dfrac{2\pi c}{\lambda_c}\right)^2$.

**d)** La propagation suppose $k^2 > 0$, soit $\omega > \omega_c$ : le plasma se comporte comme un **filtre passe-haut**, de pulsation de coupure

$$\boxed{\omega_c = \sqrt{\frac{ne^2}{m_e\varepsilon_0}} = \frac{2\pi c}{\lambda_c}}$$

**e)** On note $\lambda=2\pi c/\omega$ la longueur d'onde dans le vide. $\omega > \omega_c$ équivaut à $\dfrac{2\pi c}{\lambda} > \dfrac{2\pi c}{\lambda_c}$, soit

$$\boxed{\lambda < \lambda_c}$$

La vitesse de phase $v_\varphi = \omega/k = c\,\omega/\sqrt{\omega^2 - \omega_c^2}$ dépend de $\omega$ : **le plasma est dispersif** dans la bande passante. La vitesse de groupe vaut $v_g = \mathrm{d}\omega/\mathrm{d}k = c^2k/\omega$, soit

$$\boxed{v_g = c\sqrt{1 - \frac{\omega_c^2}{\omega^2}} = c\sqrt{1 - \left(\frac{\lambda}{\lambda_c}\right)^2}}$$

**f)** La vitesse $v_g$ croît avec la fréquence **électromagnétique**. Si l'on associait à chaque son une onde radio distincte de fréquence d'autant plus élevée que le son est aigu, les aigus arriveraient en premier. Or une modulation de fréquence (FM) utilise une porteuse commune. Par exemple, pour un son de pulsation $\Omega$ et un faible indice de modulation $b$, le signal s'écrit au premier ordre

$$\cos(\omega_0t+b\sin\Omega t)\simeq\cos(\omega_0t)+\frac b2\left[\cos((\omega_0+\Omega)t)-\cos((\omega_0-\Omega)t)\right]$$

Un même son produit donc des composantes de part et d'autre de la porteuse. En bande étroite, $k(\omega)\simeq k(\omega_0)+(\omega-\omega_0)/v_g(\omega_0)$, donc sur une distance $L$ toute la modulation subit le même retard $L/v_g(\omega_0)$. **Graves et aigus arrivent ensemble à cette approximation.** Au-delà, la dispersion peut déformer le signal sans imposer d'ordre général d'arrivée.

**g)** $f_c = \dfrac{1}{2\pi}\sqrt{\dfrac{ne^2}{\varepsilon_0 m_e}}$. Le jour ($n = 10^{12}\ \mathrm{m^{-3}}$) :

$$\boxed{f_{c,\mathrm{jour}} = \frac{1}{2\pi}\sqrt{\frac{10^{12}\times(1{,}60\times10^{-19})^2}{8{,}85\times10^{-12}\times 9{,}11\times10^{-31}}} \approx 9{,}0\times10^{6}\ \mathrm{Hz} = 9{,}0\ \mathrm{MHz}}$$

La nuit ($n = 2\times10^{10}\ \mathrm{m^{-3}}$) :

$$\boxed{f_{c,\mathrm{nuit}} \approx 1{,}3\times10^{6}\ \mathrm{Hz} \approx 1{,}3\ \mathrm{MHz}}$$

La figure 5 indique une fréquence de balise $f=19{,}996\ \mathrm{MHz}$, soit $\lambda=c/f\simeq15{,}0\ \mathrm{m}$. Cette fréquence dépasse les deux fréquences de coupure. Les ondes réfléchies faute de propagation ont $f<f_c$, soit $\lambda>\lambda_c=c/f_c$. Avec les valeurs non arrondies des fréquences, le seuil vaut **33,5 m le jour** et **237 m la nuit**. À la coupure elle-même, $k=0$. La fréquence indiquée est donc **bien choisie** de jour comme de nuit dans ce modèle.

**h)** Pendant la rentrée, $n_p \geq 10^{15}\ \mathrm{m^{-3}}$ :

$$f_{c,p} \geq \frac{1}{2\pi}\sqrt{\frac{10^{15}\times(1{,}60\times10^{-19})^2}{8{,}85\times10^{-12}\times 9{,}11\times10^{-31}}} \approx 2{,}84\times10^{8}\ \mathrm{Hz} = 284\ \mathrm{MHz}$$

La fréquence de $19{,}996\ \mathrm{MHz}$ est alors très inférieure à la fréquence de coupure du plasma dense. L'onde est évanescente, ce qui explique la **coupure des communications** pendant le freinage atmosphérique.

> [!METHODE]
> La relation de dispersion donne $v_\varphi v_g=c^2$. En FM, calculer le retard du signal en bande étroite à la fréquence de la porteuse.

### Q12
> [!INDICATION]
> Deux antennes distantes de d ont, dans la direction θ, un déphasage kd cos θ. Quelles directions rendent la somme des amplitudes maximale (formule des réseaux) ? Quel est l'intérêt de N grand ?

> [!INDICATION]
> Avec $d=\lambda/2$, sommer les amplitudes puis calculer le module au carré. Distinguer le maximum absolu des maxima locaux en étudiant l'intensité en fonction de $\cos\varphi$.

#### Solution
**a)** À grande distance, la différence de marche entre deux antennes voisines est, au signe près, la projection $d\cos\theta$ de leur séparation sur la direction d'observation (figure 7). Pour les $N$ antennes identiques excitées en phase, on pose $\varphi=kd\cos\theta$ avec $k=2\pi/\lambda$.

En numérotant les sources dans l'ordre des trajets croissants pour $\cos\theta>0$, l'amplitude complexe résultante est proportionnelle à $\sum_{j=0}^{N-1}e^{-ij\varphi}$. Son module atteint $N$ fois celui d'une antenne lorsque tous les termes sont en phase, soit $\varphi=2m\pi$. On obtient la **formule des réseaux** ($m$ entier relatif)

$$\boxed{d\cos\theta = m\lambda}$$

L'avantage d'un très grand nombre d'antennes est la sélectivité. Au maximum principal, l'amplitude est proportionnelle à $N$ et l'intensité à $N^2$.

D'après la somme géométrique de b), les premiers zéros de part et d'autre du maximum correspondent à un décalage de phase de $2\pi/N$, soit un écart de $\lambda/(Nd)$ en $\cos\theta$. Au voisinage de $\pi/2$, c'est aussi l'ordre de grandeur de la largeur angulaire du pic, qui diminue quand $N$ augmente.

**b)** Avec $d=\lambda/2$, on a $\varphi=\pi\cos\theta$. Hors des maxima principaux, la somme des amplitudes complexes rapportée à celle de la première antenne vaut $(1-e^{-iN\varphi})/(1-e^{-i\varphi})$. En prenant le module au carré et en utilisant $|1-e^{-iu}|^2=4\sin^2(u/2)$, on obtient

$$\frac{I_N}{I_1}=\frac{\sin^2(N\varphi/2)}{\sin^2(\varphi/2)}$$

Pour $N=4$, la formule de l'angle double donne, par continuité en $\varphi=0$, $I_4/I_1=16\cos^2(\varphi/2)\cos^2\varphi$. Ce rapport tend vers 16 au voisinage de $\theta=\pi/2$ et vaut exactement, dans cette direction,

$$\boxed{\frac{I_4}{I_1} = 4^2 = 16}$$

Les maxima principaux vérifient $\cos\theta=2m$. Seul $m=0$ est réalisable, donc **le maximum absolu est unique en angle polaire**, à $\theta=\pi/2$. Il correspond à toutes les directions perpendiculaires à l'axe.

Le réseau rayonne aussi ailleurs. En posant $x=\cos\varphi$, on a $I_4/I_1=8x^2(1+x)$ pour $-1\leq x\leq 1$. La dérivée $8x(2+3x)$ s'annule en $x=0$ (minimum) et $x=-2/3$ (maximum local).

On trouve donc **deux maxima secondaires**, pour $\theta=\arccos[\arccos(-2/3)/\pi]\simeq42{,}9^\circ$ et son supplémentaire $137{,}1^\circ$. Leur intensité vaut seulement $32I_1/27$, contre $16I_1$ au maximum principal.

> [!PIEGE]
> L'intensité croît en N² (16 pour 4 antennes), pas en N : les amplitudes s'ajoutent en phase au maximum.

#### Compléments de cours — Partie V (plasma, réseaux d'antennes)

**Onde plane dans un plasma.** PFD sur les électrons (la force magnétique est négligeable) : $\vec{v} = \frac{ie}{m_e\omega}\vec{E}$, d'où $\vec{j} = \gamma\vec{E}$ avec $\gamma = -\frac{ine^2}{m_e\omega}$. Maxwell donne alors $k^2 = \frac{\omega^2-\omega_c^2}{c^2}$ avec $\omega_c^2 = \frac{ne^2}{m_e\varepsilon_0}$ (pulsation plasma).

Propagation seulement si $\omega > \omega_c$ (filtre passe-haut, $\lambda < \lambda_c$) ; $v_\varphi = \omega/k > c$ et $v_g = c\sqrt{1-(\lambda/\lambda_c)^2} < c$, avec $v_\varphi\,v_g = c^2$. Le milieu est dispersif : $v_g$ croît avec la fréquence radio. En FM à bande étroite, le retard de la modulation est fixé au premier ordre par la porteuse. Applications : fréquences de coupure de l'ionosphère (≈ 9 MHz le jour, ≈ 1,3 MHz la nuit) et black-out de rentrée (plasma à n ≥ 10¹⁵ m⁻³, seuil minimal voisin de 284 MHz).

**Réseau d'antennes.** Somme géométrique des amplitudes déphasées de φ = kd cos θ : $I_N = I_1\frac{\sin^2(N\varphi/2)}{\sin^2(\varphi/2)}$. Maxima principaux : $d\cos\theta = m\lambda$ (formule des réseaux) ; largeur des pics en cos θ de l'ordre de λ/(Nd) ; intensité maximale ∝ N². Pour d = λ/2, un seul maximum principal à θ = π/2 et, pour quatre antennes, deux lobes secondaires.

## Partie VI — Difficile survie sur Terre à cause du froid

**Rappel de cours** : en régime permanent, un milieu conducteur de conductivité λ, d'épaisseur e, de surface S, traversé par un flux thermique, se comporte comme une résistance thermique $R = e/(\lambda S)$ ; en convection-rayonnement, $\Phi = \alpha S\,\Delta T$ donne $R = 1/(\alpha S)$. Les résistances en série s'ajoutent, les résistances en parallèle se combinent par l'inverse. Bilan de puissance du corps : $P_m - P_e = \Delta T/R_{\mathrm{tot}}$.

### Q13
> [!INDICATION]
> Appliquer la loi de Fourier au derme et la loi d'échange à sa surface. Comparer les puissances traversant chacune des deux résistances en régime permanent.

> [!INDICATION]
> Écrire le bilan de puissance en incluant les pertes respiratoires. Comparer le résultat à 150 W.

> [!INDICATION]
> Avec le scaphandre, distinguer les surfaces couverte et découverte. Sont-elles traversées par le même flux ou soumises au même écart de température ?

#### Solution
**a)** En régime permanent, le flux thermique traversant le derme (épaisseur e, conductivité λ, surface S) est uniforme. Par la loi de Fourier en géométrie plane, il vaut $\Phi=\lambda S(T_{\mathrm{eq}}-T_h)/e$. On définit la résistance par $\Phi = \dfrac{T_{\mathrm{eq}} - T_h}{R_{\mathrm{diff}}}$ avec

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

Sur les 10 % de peau nue, on néglige aussi la résistance du derme comme l'autorise l'énoncé. Il reste $R_{\mathrm{nu}}=1/(0{,}1\alpha S)\simeq0{,}741\ \mathrm{K\cdot W^{-1}}$. Les deux branches sont soumises au même écart de température, donc en parallèle.

$$\frac{1}{R_{\mathrm{eq}}}=\frac{1}{R_{\mathrm{scaph}}}+\frac{1}{R_{\mathrm{nu}}}=2{,}70\ \mathrm{W\cdot K^{-1}}$$

$$\boxed{R_{\mathrm{eq}}\simeq0{,}370\ \mathrm{K\cdot W^{-1}}}$$

À $T_{\mathrm{ext}}=263\ \mathrm{K}$, il faut par cosmonaute

$$\boxed{P'_m=P_e+\frac{T_{\mathrm{eq}}-T_{\mathrm{ext}}}{R_{\mathrm{eq}}}=8+47\times2{,}70\simeq135\ \mathrm{W}}$$

Si l'on conserve le derme sur la seule peau nue, $R_{\mathrm{nu}}=(R_{\mathrm{diff}}+R_{\mathrm{cr}})/0{,}1$ et l'on trouve $R_{\mathrm{eq}}\simeq0{,}373\ \mathrm{K\cdot W^{-1}}$ et $P'_m\simeq134\ \mathrm{W}$. Dans les deux cas, la puissance nécessaire reste inférieure à 150 W. **Le maintien de la température corporelle est possible à $-10\,^\circ\mathrm{C}$ dans ce modèle.**

> [!METHODE]
> Résistances thermiques : conduction R = e/(λS) (série si le flux traverse des couches successives), convection-rayonnement R = 1/(αS) ; branches en parallèle si plusieurs chemins de surface. Bilan : P_m − P_e = ΔT/R_tot.

> [!PIEGE]
> Ne pas oublier la perte respiratoire P_e = 8 W dans le bilan, et ne pas mettre R_scaph en série avec R_nu : ce sont deux chemins parallèles entre le corps et l'extérieur.

#### Compléments de cours — Partie VI (conduction thermique, bilan humain)

**Loi de Fourier et résistances thermiques.** Flux surfacique $\vec{J_Q} = -\lambda\,\overrightarrow{\mathrm{grad}}\,T$ ; en régime permanent à travers une paroi plane d'épaisseur e et de surface S : $\Phi = \frac{\lambda S}{e}\Delta T$, d'où $R_{\mathrm{cond}} = \frac{e}{\lambda S}$. En convection-rayonnement : $\Phi = \alpha S\,\Delta T$, d'où $R = \frac{1}{\alpha S}$.

Série : $R_{\mathrm{tot}} = \sum R_i$ ; parallèle : $\frac{1}{R_{\mathrm{tot}}} = \sum \frac{1}{R_i}$.

**Bilan de puissance du corps humain.** En régime permanent, $P_m = P_e + \frac{T_{\mathrm{eq}} - T_{\mathrm{ext}}}{R_{\mathrm{tot}}}$ : la puissance métabolique couvre la perte respiratoire et le flux cutané. Application (Q13) : peau nue à −10 °C, il faudrait ≈ 630 W (impossible, max 150 W) ; avec un scaphandre couvrant 90 % de la surface (R_eq ≈ 0,370 K/W), il faut ≈ 135 W < 150 W : survie possible.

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
> Parmi les deux exponentielles solutions, laquelle reste bornée quand la profondeur augmente ? Repérer dans l'exposant la décroissance de l'amplitude et le déphasage.

> [!INDICATION]
> Calculer la pulsation annuelle en unités SI. À une profondeur donnée, majorer la température sur toute l'année avant de chercher la limite du sol gelé.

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

**d)** Pour une période annuelle, $\omega=2\pi/(365\times24\times3600)\simeq1{,}99\times10^{-7}\ \mathrm{rad\cdot s^{-1}}$. La capacité thermique massique vaut $c=9{,}0\times10^2\ \mathrm{J\cdot kg^{-1}\cdot K^{-1}}$ (le $\mathrm{m^{-1}}$ imprimé à la place de $\mathrm{K^{-1}}$ est une coquille).

Avec $\mu=1{,}6\times10^3\ \mathrm{kg\cdot m^{-3}}$ et la conductivité imprimée $\lambda=1{,}5\times10^3\ \mathrm{W\cdot m^{-1}\cdot K^{-1}}$, il vient

$$\boxed{\delta=\sqrt{\frac{2\times1{,}5\times10^3}{1{,}6\times10^3\times9{,}0\times10^2\times1{,}99\times10^{-7}}}\simeq102\ \mathrm{m}}$$

Cette conductivité paraît très élevée pour un sol. Si le facteur $10^3$ est une coquille et que $\lambda=1{,}5\ \mathrm{W\cdot m^{-1}\cdot K^{-1}}$, la longueur de pénétration est divisée par $\sqrt{1000}$ et vaut alors $3{,}23\ \mathrm{m}$.

**e)** À la profondeur $z$, le maximum **annuel** de la température est $T_{\max}(z)=T_0+|\theta_0|e^{-z/\delta}$. Le déphasage modifie la date de ce maximum. Pour que le sol reste gelé toute l'année, il faut, en degrés Celsius,

$$-16+40\,e^{-z/\delta}\leq0$$

$$\boxed{z\geq z_*=\delta\ln(40/16)\simeq0{,}916\,\delta}$$

Le sol reste gelé **à partir d'environ 94 m de profondeur** avec la conductivité imprimée. Avec l'hypothèse $\lambda=1{,}5\ \mathrm{W\cdot m^{-1}\cdot K^{-1}}$, ce seuil serait de **3,0 m**.

> [!METHODE]
> Pour une température moyenne négative, le sol ne dégèle pas si l'amplitude résiduelle est au plus égale à $|T_0|$, soit $z\geq\delta\ln(|\theta_0|/|T_0|)$ lorsque les températures sont repérées en degrés Celsius.

#### Compléments de cours — Partie VII (diffusion thermique dans le sol)

**Équation de la diffusion.** Premier principe sur une tranche + loi de Fourier : $\partial T/\partial t = D\,\partial^2T/\partial z^2$ avec $D = \lambda/(\mu c)$ (m²/s). En régime harmonique forcé, solution $T = T_0 + \theta_0 e^{-z/\delta}e^{i(\omega t - z/\delta)}$, $\delta = \sqrt{2D/\omega}$ : onde amortie, de vitesse de phase $v_\varphi = \omega\delta = \sqrt{2\omega D}$.

Pour l'onde annuelle, $\delta\simeq102\ \mathrm{m}$ et le seuil du pergélisol vaut environ 94 m avec la conductivité imprimée. Ces valeurs deviennent 3,23 m et 3,0 m si $\lambda=1{,}5\ \mathrm{W\cdot m^{-1}\cdot K^{-1}}$.

## Partie VIII — Thermokarst dû aux bulles de méthane

**Rappel de cours** : formules de Lewis (règle de l'octet) ; enthalpie standard de réaction $\Delta_rH° = \sum\nu_i\Delta_fH°_i$ ; gaz parfait $PV = nRT$ ; combustion isobare adiabatique : $\Delta H = 0$ (on chauffe les produits, en tenant compte d'une éventuelle vaporisation via $L_{\mathrm{vap}}$).

### Q17
> [!INDICATION]
> Compter les électrons de valence. Vérifier le duet de H, l'octet de C et O et les charges formelles, en particulier pour CO.

> [!INDICATION]
> Équilibrer les combustions pour une mole de méthane. Utiliser les enthalpies de formation, puis relier la quantité de méthane au volume de la bulle et la quantité de dioxygène au volume d'air.

> [!INDICATION]
> Dans le bilan adiabatique, compter le diazote de l'air. Décomposer l'échauffement des produits en tenant compte du changement d'état de l'eau.

#### Solution
**a)** Configurations électroniques : H : $1s^1$ ; C : $1s^2 2s^2 2p^2$ ; O : $1s^2 2s^2 2p^4$. Formules de Lewis : H₂O (deux liaisons O–H et deux doublets non liants sur O) ; CH₄ (quatre liaisons C–H) ; CO₂ : O=C=O (deux doubles liaisons et deux doublets non liants sur chaque oxygène) ; CO : $\mathrm{C}^{-}\!\equiv\!\mathrm{O}^{+}$ (triple liaison, un doublet non liant sur chaque atome, charges formelles $-1$ sur C et $+1$ sur O).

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

**e)** Pour la combustion isobare adiabatique, $\Delta H=0$. On part de $T_i\simeq300\ \mathrm{K}$ (27 °C) avec la quantité d'air stœchiométrique de d). Par mole de méthane, l'air apporte 2 mol de dioxygène et 8 mol de diazote. La réaction à $T_i$ produit une mole de $\mathrm{CO_2}$ et deux moles d'eau liquide. Il y a donc 9 mol de gaz avant vaporisation de l'eau et 11 mol ensuite.

Les unités imprimées de $C'_p$ et $L_{\mathrm{vap}}$ sont incohérentes. On prend $C'_p=75\ \mathrm{J\cdot mol^{-1}\cdot K^{-1}}$ pour l'eau liquide et on interprète la chaleur de vaporisation comme $L_{\mathrm{vap}}=40{,}8\ \mathrm{kJ\cdot mol^{-1}}$ à $T_b\simeq373\ \mathrm K$ sous 1 bar.

On chauffe les produits jusqu'à $T_b$, on vaporise l'eau puis on chauffe les gaz jusqu'à $T_f$. Avec $C_p=21\ \mathrm{J\cdot mol^{-1}\cdot K^{-1}}$ et l'enthalpie de réaction supposée indépendante de la température, le bilan par mole de méthane est

$$0=\Delta_rH^\circ_1+(9C_p+2C'_p)(T_b-T_i)+2L_{\mathrm{vap}}+11C_p(T_f-T_b)$$

$$\boxed{T_f=373+\frac{890\,700-339\times73-2\times40\,800}{11\times21}\simeq3{,}77\times10^3\ \mathrm K}$$

Cette température théorique dépasse largement les $300\,^\circ\mathrm C$ (573 K) d'auto-inflammation des herbes sèches et brindilles. **Une combustion déjà amorcée peut donc enflammer la végétation** et entretenir un incendie. Ce bilan ne permet pas de conclure à l'auto-inflammation du méthane au contact de l'air. L'hypothèse de capacités thermiques constantes et l'absence de dissociation des produits limitent la précision du calcul.

> [!METHODE]
> Pour une combustion isobare adiabatique, choisir un chemin fictif qui fait apparaître la réaction à la température initiale, puis l'échauffement et les changements d'état des produits. Inclure les gaz inertes dans le bilan.

#### Compléments de cours — Partie VIII (thermochimie de la combustion)

**Bilan enthalpique.** $\Delta_rH° = \sum \nu_i \Delta_fH°_i$ (produits − réactifs, $\Delta_fH^\circ=0$ pour les corps simples dans leur état de référence). Combustion du méthane : complète CH₄ + 2 O₂ → CO₂ + 2 H₂O, $\Delta_rH° = -891$ kJ/mol ; incomplète (CO) : $-608$ kJ/mol. Gaz parfait : $n = PV/(RT)$.

Flamme adiabatique isobare : $\Delta H = 0$, le réactif part à 300 K, les produits montent à $T_f$ (avec vaporisation de l'eau, $L_{\mathrm{vap}} = 40{,}8$ kJ/mol). Application : bulle de méthane de 40 m → ~10¹³ J ; $T_f\simeq3{,}8\times10^3\ \mathrm K$ dans ce modèle, d'où un risque d'inflammation de la végétation.

## Partie IX — Ressources minières de la Sibérie

**IX.A — Le diamant.** **Rappel de cours** : potentiel chimique $\mu_i=(\partial G/\partial n_i)_{T,P,n_{j\ne i}}$ ; pour un corps pur condensé, $(\partial\mu/\partial P)_T = V_m$ ; la variété stable est celle de plus petit µ ; équilibre entre variétés à µ₁ = µ₂.

**IX.B — Le nickel.** **Rappel de cours** : structure CFC (4 atomes/maille, contact suivant la diagonale de face 4R = a√2, ρ = 4M/(N_Aa³)) ; sites interstitiels octaédriques (a/2 − R) et tétraédriques ; enthalpie libre de réaction $\Delta_rG° = \Delta_rH° - T\Delta_rS°$, $K = e^{-\Delta_rG°/RT}$, lois de van't Hoff (effet de T) et de Le Chatelier (effet de P).

### Q18
> [!INDICATION]
> En faisant varier $n_i$ dans l'enthalpie libre, quelles grandeurs maintenir constantes ? Comparer les potentiels des deux variétés à 298 K et 1 bar.

> [!INDICATION]
> Pour un corps pur, différencier $G=n\mu$ et comparer à la différentielle thermodynamique de $G$.

> [!INDICATION]
> Comment varie le potentiel chimique avec la pression à volume molaire constant ? Utiliser les masses volumiques pour comparer ces variations.

#### Solution
**a)** Le potentiel chimique d'un constituant $i$ est $\mu_i=\left(\dfrac{\partial G}{\partial n_i}\right)_{T,P,n_{j\ne i}}$ ; pour un corps pur, $\mu = G_m$ (enthalpie libre molaire). À 298 K et 1 bar, la variété thermodynamiquement stable est celle de plus petit potentiel chimique : $\mu°(\mathrm{graphite}) = 0 < \mu°(\mathrm{diamant}) = 2{,}88\times10^{3}\ \mathrm{J\cdot mol^{-1}}$, donc **le graphite est la variété stable** dans les conditions habituelles (le diamant est métastable).

**b)** Pour un corps pur en phase condensée, $G = n\mu$ et $\mathrm{d}G = V\,\mathrm{d}P - S\,\mathrm{d}T + \mu\,\mathrm{d}n$ donnent, par identification (Gibbs-Duhem pour un corps pur), $\mathrm{d}\mu = V_m\,\mathrm{d}P - S_m\,\mathrm{d}T$, d'où

$$\boxed{\left(\frac{\partial\mu}{\partial P}\right)_T = V_m}$$

**c)** À l'équilibre entre graphite et diamant à 298 K : $\mu_g(P) = \mu_d(P)$, avec $\mu_i(P) = \mu°_i + V_{m,i}(P - p°)$ (phases condensées incompressibles, $V_m$ constant). Avec $V_m = M/\rho$ et M = 12 g/mol :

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
L'énoncé annonce cinq isotopes stables mais imprime trois fois $^{60}\mathrm{Ni}$. On interprète les deux dernières occurrences comme $^{61}\mathrm{Ni}$ et $^{62}\mathrm{Ni}$. L'abondance restante de $^{64}\mathrm{Ni}$ est $100-(68{,}08+26{,}22+1{,}14+3{,}63)=0{,}93\,\%$.

En assimilant la masse de chaque isotope de nombre de masse $A$ à $A\,\mathrm u$, on obtient la masse atomique moyenne

$$\frac{\overline m}{\mathrm u} \simeq 0{,}6808\times 58 + 0{,}2622\times 60 + 0{,}0114\times 61 + 0{,}0363\times 62 + 0{,}0093\times 64$$

$$\boxed{\overline m\simeq58{,}76\ \mathrm u\simeq9{,}76\times10^{-26}\ \mathrm{kg}}$$

La masse molaire à utiliser ensuite vaut donc

$$\boxed{M \approx 58{,}76\ \mathrm{g\cdot mol^{-1}}}$$

### Q20
> [!INDICATION]
> Compter les atomes appartenant à une maille et repérer la direction de contact des voisins en CFC. Relier la masse d'une maille à son volume.

> [!INDICATION]
> Repérer les cavités entourées de six ou de quatre atomes. Pour la cavité octaédrique, comparer la distance au plus proche voisin à la somme des rayons. Où un atome de fer peut-il prendre place ?

#### Solution
**a)** En structure cubique à faces centrées (CFC), les atomes se touchent suivant la diagonale d'une face : $4R = a\sqrt{2}$, et la maille contient $8/8+6/2=4$ atomes, d'où $\rho = \dfrac{4M}{N_Aa^3}$. Donc

$$a = \left(\frac{4M}{N_A\rho}\right)^{1/3} = \left(\frac{4\times 58{,}76\times10^{-3}}{6{,}022\times10^{23}\times 8{,}9\times10^{3}}\right)^{1/3}$$

$$\boxed{a \approx 3{,}53\times10^{-10}\ \mathrm{m} = 353\ \mathrm{pm}}$$

$$\boxed{R = \frac{a\sqrt{2}}{4} = \frac{a}{2\sqrt{2}} \approx 125\ \mathrm{pm}}$$

**b)** Sites octaédriques : le centre de la maille et les milieux des 12 arêtes (4 sites par maille). Sites tétraédriques : les 8 sites de coordonnées (1/4, 1/4, 1/4) et équivalents. Rayon maximal d'un atome en site octaédrique (site central entouré de 6 atomes situés à la distance a/2) :

$$r_{\mathrm{oct}} + R = \frac{a}{2}$$

$$\boxed{r_{\mathrm{oct}} = \frac{a}{2} - R \approx 176{,}32 - 124{,}68 \approx 52\ \mathrm{pm}}$$

Le site tétraédrique (27,8 pm donné) est encore plus exigu. Comme R(Fe) = 124 pm est très voisin de R(Ni) = 125 pm mais très supérieur aux rayons des sites interstitiels, le fer se place sur les nœuds du réseau CFC à la place du nickel : les ferronickels sont des **alliages de substitution**.

> [!PIEGE]
> Alliage de substitution (rayons voisins, atome sur un nœud) ≠ alliage d'insertion (petit atome dans un site interstitiel) : comparer R(Fe) aux rayons des sites, pas seulement à R(Ni).

### Q21
> [!INDICATION]
> Calculer les grandeurs de réaction pour le carbonyle liquide, puis utiliser l'équilibre de vaporisation à 316 K pour passer au gaz. Relier l'enthalpie libre standard à la constante d'équilibre.

> [!INDICATION]
> Pour b) et c), étudier séparément les effets de la température et de la pression. Pour le refroidissement, relier la chaleur échangée à l'avancement. Écrire ensuite les pressions partielles en fonction de la fraction molaire cherchée.

> [!INDICATION]
> Pour d), appliquer la loi de van't Hoff à la vaporisation et comparer la pression de saturation à la pression totale. Pour e), tester la fraction proposée dans le quotient de réaction.

#### Solution
On considère la carbonylation : $\mathrm{Ni(s) + 4\,CO(g) \rightleftharpoons Ni(CO)_4(g)}$, au-dessus de 316 K (carbonyle gazeux).

**a)** Pour Ni(CO)₄ liquide, les données donnent $\Delta_rH° = -632 - 4\times(-111) - 0 = -188\ \mathrm{kJ\cdot mol^{-1}}$ et $\Delta_rS° = 320 - 4\times 198 - 30 = -502\ \mathrm{J\cdot mol^{-1}\cdot K^{-1}}$. Le passage à l'état gazeux à 316 K ajoute $\Delta_{\mathrm{vap}}H° = 30\ \mathrm{kJ\cdot mol^{-1}}$ et $\Delta_{\mathrm{vap}}S^\circ=\Delta_{\mathrm{vap}}H^\circ/T_{\mathrm{vap}}=30000/316\simeq94{,}9\ \mathrm{J\cdot mol^{-1}\cdot K^{-1}}$, car $\Delta_{\mathrm{vap}}G^\circ=0$ à cette température sous 1 bar. Pour le gaz :

$$\Delta_rH° = -188 + 30 = -158\ \mathrm{kJ\cdot mol^{-1}}$$

$$\Delta_rS° = -502 +\frac{30000}{316}\simeq -407\ \mathrm{J\cdot mol^{-1}\cdot K^{-1}}$$

$$\boxed{\Delta_rG°(T) = \alpha + \beta T \simeq -1{,}58\times10^{5} + 407\,T\ \ \mathrm{(J\cdot mol^{-1})}}$$

Température d'inversion $T_i$ ($\Delta_rG° = 0$) :

$$\boxed{T_i=\frac{158000}{\beta}\simeq\frac{158000}{407} \approx 388\ \mathrm{K}}$$

On calcule les constantes d'équilibre $K=\exp(-\Delta_rG^\circ/RT)$ en conservant la valeur non arrondie $\beta=502-30000/316$ en $\mathrm{J\cdot mol^{-1}\cdot K^{-1}}$.

À 50 °C = 323 K : $\Delta_rG° = -158000 + \beta\times 323 \approx -2{,}65\times10^{4}\ \mathrm{J\cdot mol^{-1}}$

$$\boxed{K(323\ \mathrm{K}) \simeq\exp\left(\frac{26519}{8{,}31\times 323}\right) \approx 2{,}0\times10^{4}}$$

À 160 °C = 433 K : $\Delta_rG° = -158000 + \beta\times 433 \approx +1{,}83\times10^{4}\ \mathrm{J\cdot mol^{-1}}$

$$\boxed{K(433\ \mathrm{K}) \simeq\exp\left(-\frac{18258}{8{,}31\times 433}\right) \approx 6{,}3\times10^{-3}}$$

**b)** On a $\alpha < 0$ (réaction **exothermique**) et $\beta = -\Delta_rS° > 0$ car $\Delta_rS° \simeq -407\ \mathrm{J\cdot mol^{-1}\cdot K^{-1}} < 0$ (4 mol de CO gazeux donnent 1 mol de carbonyle gazeux, le nickel étant solide). Effet d'une augmentation **isobare** de température : $\Delta_rG°$ augmente, K diminue (loi de van't Hoff pour une réaction exothermique) → l'équilibre se déplace dans le sens de la **décomposition** de Ni(CO)₄, ce qui est le principe de la purification à 220–250 °C.

Lors d'une compression **isotherme** à composition initialement inchangée, le quotient de réaction varie comme $P^{\Delta\nu_{\mathrm{gaz}}}$ avec $\Delta\nu_{\mathrm{gaz}}=1-4=-3$. Il devient inférieur à $K$, ce qui favorise la **formation** de Ni(CO)₄.

**c)** L'énoncé mentionne deux températures différentes, $T_1=316\ \mathrm K$ (environ 43 °C) et 50 °C (environ 323 K). Dans les deux cas, la carbonylation est fortement exothermique. Le refroidissement à l'eau évacue la chaleur dégagée pour maintenir la température et éviter de déplacer l'équilibre vers la décomposition. Chaleur à évacuer pour une tonne de nickel ($n = 10^{6}/58{,}76 \approx 1{,}70\times10^{4}$ mol) :

$$\boxed{Q = n\,|\Delta_rH°| \approx 1{,}70\times10^{4}\times 1{,}58\times10^{5} \approx 2{,}7\times10^{9}\ \mathrm{J\ par\ tonne\ de\ Ni}}$$

On suppose le nickel solide encore présent, d'activité unité, et les gaz parfaits. Si $x$ est la fraction molaire de carbonyle, sa pression partielle et celle du CO valent respectivement $xP$ et $(1-x)P$. À l'équilibre,

$$K=\frac{xP/p^\circ}{[(1-x)P/p^\circ]^4}=\frac{x}{(1-x)^4}\left(\frac{p^\circ}{P}\right)^3$$

À $T_1=316\ \mathrm K$ et $P=p^\circ=1\ \mathrm{bar}$, on obtient $K=\exp[29368/(8{,}31\times316)]$, donc

$$\frac{x}{(1-x)^4} \approx 7{,}2\times10^{4}$$

La réaction étant supposée très avancée, on remplace $x$ par 1 au numérateur, ce qui donne $1-x\simeq K^{-1/4}\simeq0{,}061$. Ainsi,

$$\boxed{x \approx 0{,}94}$$

La réaction est bien très avancée dans le sens de l'écriture. Si l'on retient plutôt 50 °C, la même équation donne $x\simeq0{,}917$ à 1 bar avec $K(323\ \mathrm K)\simeq1{,}95\times10^4$.

**d)** État physique à 433 K : par la loi de van't Hoff appliquée à l'équilibre liquide-vapeur du carbonyle, $\ln\dfrac{P_{\mathrm{sat}}(433)}{1\ \mathrm{bar}} = -\dfrac{30000}{8{,}31}\left(\dfrac{1}{433} - \dfrac{1}{316}\right) \approx 3{,}09$, soit $P_{\mathrm{sat}}(433\ \mathrm{K}) \approx 22$ bar. Puisque $xP\leq P=20\ \mathrm{bar}<P_{\mathrm{sat}}$, le tétracarbonyle est **gazeux** (vapeur non saturée).

**e)** À 433 K et P = 20 bar : $K = \dfrac{x}{(1-x)^4}\left(\dfrac{p°}{P}\right)^{3}$, donc

$$\frac{x}{(1-x)^4} = K\left(\frac{P}{p°}\right)^{3} = 6{,}3\times10^{-3}\times 20^3 \approx 50$$

Pour $x=0{,}66$, le rapport $0{,}66/0{,}34^4\simeq49{,}4$ est proche de 50. La fonction $x\mapsto x/(1-x)^4$ étant strictement croissante sur $[0,1[$, il y a une seule solution, voisine de $0{,}661$.

$$\boxed{x \approx 0{,}66}$$

Commentaire : malgré une constante d'équilibre défavorable à 433 K, la haute pression (20 bar) ramène la fraction molaire de carbonyle à environ 0,66, ce qui permet de réaliser la carbonylation à température plus élevée, où la pénétration du CO est plus rapide.

> [!METHODE]
> Pour la réaction entre le nickel solide et le CO, $K=\dfrac{x}{(1-x)^4}\left(\dfrac{p^\circ}{P}\right)^3$. En isolant le rapport $x/(1-x)^4$, on fait apparaître le facteur $(P/p^\circ)^3$ qui favorise la formation du carbonyle à haute pression.

#### Compléments de cours — Partie IX (allotropie, cristallographie, équilibre chimique)

**Allotropie du carbone.** µ = G_m ; stabilité = plus petit µ ; (∂µ/∂P)_T = V_m. Graphite stable à 298 K/1 bar (µ° = 0) ; diamant (µ° = 2,88 kJ/mol, plus dense) stable au-dessus de ≈ 1,4 GPa à 298 K, métastable à pression ambiante — d'où les diamants d'impact météoritique.

**Structure CFC.** 4 atomes/maille, 4R = a√2, ρ = 4M/(N_Aa³). Ni : a ≈ 353 pm, R ≈ 125 pm ; sites octaédriques (r_max = a/2 − R ≈ 52 pm) et tétraédriques (27,8 pm). Fe (124 pm) : alliage de substitution.

**Procédé Mond.** Ni(s) + 4 CO(g) ⇌ Ni(CO)₄(g) : Δ_rH° = −158 kJ/mol, Δ_rS° = −407 J·mol⁻¹·K⁻¹, Δ_rG° = −1,58×10⁵ + 407T, T_i ≈ 388 K. Exothermique (refroidir à 50 °C) et déplacée vers la décomposition à haute T (purification à 220–250 °C) ; haute pression favorise la formation (x ≈ 0,66 à 433 K, 20 bar). Changement d'état : P_sat(433 K) ≈ 22 bar > 20 bar → carbonyle gazeux.

## Bilan

**Méthodes à retenir** :

- Référentiels non galiléens : poids apparent $m(\vec{g_0}-\vec{\Upsilon}_e)$, force centrifuge $m\omega^2r$ ; apesanteur en chute libre ; vol zéro-g : $2V_0\sin\alpha/g_0$ (Q1–Q3).
- Gravitation : $2a = r_{\min}+r_{\max}$, $v=\sqrt{g_0R_T^2/a}$, $T=2\pi a/v$, énergie de mise en orbite avec terme de rotation terrestre, visibilité $\arccos(R_T/a)/\pi$, loi des aires pour le rendez-vous orbital (Q4–Q6, Q9).
- Fusée : accélération initiale positive si $D > m_0g_0/u$ ; $v = u\ln(m_0/m)-g_0t$ ; apogée par TEC ; champ uniforme valable à ~10 % près à 400 km (Q7–Q8).
- Équilibres dissous/gaz : loi de Henry (maladie de décompression) ; ébullition si $P < P_{\mathrm{sat}}(T)$ (Q10).
- Ondes dans un plasma : $\gamma = -ine^2/(m_e\omega)$, $k^2c^2 = \omega^2-\omega_c^2$, filtre passe-haut ($\lambda<\lambda_c$), $v_g = c\sqrt{1-(\lambda/\lambda_c)^2}$, retard de groupe à la porteuse en FM à bande étroite ; réseaux : $d\cos\theta = m\lambda$, intensité maximale ∝ N² (Q11–Q12).
- Thermique : résistances en série/parallèle, bilan $P_m - P_e = \Delta T/R$ ; diffusion : onde thermique amortie, $\delta = \sqrt{2\lambda/(\mu c\omega)}$ (Q13–Q16).
- Chimie : $\Delta_rH°$ par les enthalpies de formation, combustion adiabatique ($\Delta H = 0$), $(\partial\mu/\partial P)_T = V_m$ et transition allotropique sous pression, CFC ($4R=a\sqrt2$), $\Delta_rG° = \Delta_rH° - T\Delta_rS°$, $K = e^{-\Delta_rG°/RT}$, van't Hoff et Le Chatelier (Q17–Q21).

**Pré-requis à revoir** : PFD en référentiel non galiléen, lois de Kepler et énergie des orbites, équation de Tsiolkovski, équations de Maxwell et ondes planes, loi de Fourier et équation de la diffusion, thermochimie des combustions, potentiel chimique et changements d'état, cristallographie CFC et sites interstitiels, constantes d'équilibre et déplacement des équilibres.

**Questions classiques transposables à d'autres sujets** : Q3 (durée de chute libre parabolique), Q5 (énergie de mise en orbite), Q6 (visibilité d'un satellite), Q7 (fusée en champ uniforme), Q9 (loi des aires et rendez-vous), Q11 (plasma ionosphérique, filtre passe-haut), Q12 (réseau d'antennes), Q13 (résistances thermiques et bilan humain), Q16 (onde thermique, profondeur du pergélisol), Q17 (combustion du méthane), Q18 (transition allotropique sous pression), Q20 (maille CFC), Q21 (procédé Mond, effet de T et de P sur un équilibre).
