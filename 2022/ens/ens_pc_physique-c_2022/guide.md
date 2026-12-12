# ENS PC — Physique C 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Physique C du concours ENS, filière PC, session 2022 (jeudi 28 avril 2022, 08h00–14h00, **calculatrice interdite**, 6 h). Le sujet, « Effets géométriques et topologiques en physique », comporte 11 pages et **59 questions** en cinq parties essentiellement indépendantes (seules les questions de fin de partie supposent les précédentes) :

- **Partie I — Pendule de Foucault (Q1–Q13)** : mécanique du point en référentiel tournant (force de Coriolis), oscillateur harmonique, rotation du plan d'oscillation, non-holonomie = angle solide balayé ;
- **Partie II — Fibre optique (Q14–Q22)** : optique géométrique guidée (ouverture numérique, modes, monomode), enroulement hélicoïdal, rotation du plan de polarisation ;
- **Partie III — Mécanique quantique (Q23–Q35)** : décomposition sur les états stationnaires, approximation adiabatique, connexion et phase de Berry ;
- **Partie IV — Monopole magnétique (Q36–Q40)** : électromagnétisme, flux, théorème de Stokes, potentiels de Dirac Nord/Sud ;
- **Partie V — Ondes dans l'atmosphère (Q41–Q59)** : fluide parfait en couche mince avec Coriolis, ondes de Rossby/inertie-gravité, sphère des paramètres, nombre de Chern $C = 2$ et ondes équatoriales (Yanaï, Kelvin).

**Difficulté et gestion du temps** : 6 h pour 59 questions, soit environ 6 minutes par question — avancer sans s'arrêter. Les questions de calcul direct (Q3, Q5, Q10, Q14, Q16, Q17, Q19, Q40, Q51, Q58) rapportent vite des points. Les tableaux d'analogie (Q22, Q35, Q59) se préparent au brouillon. Ne pas bloquer sur les questions de fin de partie (Q13, Q20, Q34, Q39–Q40, Q56–Q59) : elles valent beaucoup mais supposent le reste.

**Questions abordables à ne pas manquer** : Q1–Q4 (ordres de grandeur, projection), Q7–Q10 (variable complexe, résultat classique du pendule de Foucault), Q14–Q17 (fibre, formules directes), Q23–Q24, Q31–Q33 (Schrödinger, phases), Q36–Q38, Q41–Q48 (mise en équations, ondes), Q51 (déterminant 3×3), Q54–Q58 (sphère des paramètres, calcul analogue à la partie IV).

**Fil conducteur** : dans chaque partie, un système décrit un **cycle fermé** $\gamma$ (parallèle terrestre, parallèle de la sphère des $\vec{k}$, boucle de paramètres, sphère réelle, sphère des paramètres) et revient « presque » à son état initial : l'holonomie (rotation du plan d'oscillation, rotation de la polarisation, phase de Berry, flux du monopole, nombre de Chern) s'exprime comme l'intégrale d'une courbure sur la surface balayée.

**Limite de la source** : extraction texte sans OCR ; les figures 1 à 6 sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte, la limite étant signalée (voir la revue).

## Partie I — Pendule de Foucault

Cette partie passe du pendule simple (Q1–Q4) à l'effet de la force de Coriolis (Q5–Q12), puis interprète la rotation du plan d'oscillation comme une non-holonomie géométrique (Q13). **Rappel de cours** : en référentiel tournant, $\vec{a}_{R} = \vec{a}_{Rg} - 2\vec{\Omega}\wedge\vec{v}_{R} - \vec{\Omega}\wedge(\vec{\Omega}\wedge\vec{r})$ ; la force de Coriolis est $-2m\vec{\Omega}\wedge\vec{v}$. En base locale à la latitude $\lambda$ ($\vec{e_z}$ verticale ascendante, $\vec{e_y}$ vers le nord) : $\vec{\Omega} = \Omega(\cos\lambda\,\vec{e_y} + \sin\lambda\,\vec{e_z})$. Pendule plan : $\vec{a} = \ell(\ddot{\alpha}\vec{e_\alpha} - \dot{\alpha}^2\vec{e_r})$ ; petits angles : $\omega_0 = \sqrt{g/\ell}$, $T_0 = 2\pi\sqrt{\ell/g}$.

### Q1
> [!INDICATION]
> Comparer la force d'inertie d'entraînement $m\Omega^2 R_T$ au poids $mg$ : quel est leur rapport numérique ?

> [!INDICATION]
> Cette force est presque constante et verticale : pourquoi la verticale locale (fil à plomb) l'absorbe-t-elle, et quel angle résiduel reste-t-il entre verticale radiale et verticale locale ?

#### Solution
$\vec{F}_{ie} = -m\vec{\Omega}\wedge(\vec{\Omega}\wedge\vec{r})$, de norme $\leq m\Omega^2 R_T$. Numériquement :

$$\frac{\Omega^2 R_T}{g} = \frac{(7{,}27\cdot10^{-5})^2 \times 6{,}4\cdot10^{6}}{9{,}81} \approx 3{,}4\cdot10^{-3} \ll 1$$

: la force d'entraînement est négligeable devant le poids. Elle est de plus quasi constante à l'échelle du laboratoire et verticale, donc absorbée dans la définition de la verticale locale ; l'écart angulaire résiduel entre direction radiale et verticale locale est au plus $\Omega^2 R_T/(2g) \approx 1{,}7\cdot10^{-3}\ \mathrm{rad} \approx 0{,}1°$, négligeable. On prend donc le poids parallèle à $Oz$.

> [!METHODE]
> Ordre de grandeur systématique en référentiel tournant : comparer $\Omega^2 R$ à $g$ (entraînement) et $\Omega v$ aux accélérations du problème (Coriolis).

### Q2
> [!INDICATION]
> Écrire le PFD dans le référentiel terrestre (Coriolis négligée) : quelles sont les deux forces ? Exprimer l'accélération en coordonnées polaires du plan d'oscillation ($\vec{r} = \ell\vec{e_r}$).

> [!INDICATION]
> Projeter sur $\vec{e_r}$ et $\vec{e_\alpha}$ en exprimant $\vec{e_z}$ dans la base mobile : $\vec{e_z} = -\cos\alpha\vec{e_r} + \sin\alpha\vec{e_\alpha}$.

#### Solution
PFD : $m\vec{a} = -T\vec{e_r} - mg\vec{e_z}$, avec $\vec{a} = \ell(\ddot{\alpha}\vec{e_\alpha} - \dot{\alpha}^2\vec{e_r})$ et $\vec{e_z} = -\cos\alpha\vec{e_r} + \sin\alpha\vec{e_\alpha}$. Projection :

$$-m\ell\dot{\alpha}^2 = -T + mg\cos\alpha \qquad \text{(radial, donne la tension)}$$

$$m\ell\ddot{\alpha} = -mg\sin\alpha \qquad \text{(tangentiel, équation du mouvement)}$$

### Q3
> [!INDICATION]
> Linéariser l'équation tangentielle aux petits angles : quelle équation obtient-on ? Quelle est la période, et sa valeur numérique avec $\ell = 67$ m ?

#### Solution
$\sin\alpha \approx \alpha$ donne $\ddot{\alpha} + \frac{g}{\ell}\alpha = 0$ : oscillateur harmonique de pulsation :

$$\boxed{\omega_0 = \sqrt{\frac{g}{\ell}}}$$

et de période :

$$T_0 = 2\pi\sqrt{\frac{\ell}{g}} = 2\pi\sqrt{\frac{67}{9{,}81}} \approx \boxed{16{,}4\ \mathrm{s}}$$

### Q4
> [!INDICATION]
> Exprimer la cote $z$ de la masse en fonction de $\alpha$ et dériver : à quel ordre en $\alpha$ varie-t-elle ?

#### Solution
$z = -\ell\cos\alpha$, donc $\dot{z} = \ell\alpha\dot{\alpha} = O(\alpha^2)$ : au premier ordre en $\alpha$, $\dot z \approx 0$. **Le mouvement est horizontal au premier ordre en $\alpha$.**

### Q5
> [!INDICATION]
> Calculer $\omega_0$ et $\Omega = 2\pi/T_{\text{jour}}$ ; conclure sur leur rapport.

#### Solution
$$\omega_0 = \sqrt{\frac{9{,}81}{67}} \approx 0{,}383\ \mathrm{rad\cdot s^{-1}}, \qquad \Omega = \frac{2\pi}{86400} \approx 7{,}27\cdot10^{-5}\ \mathrm{rad\cdot s^{-1}}$$

$$\boxed{\frac{\Omega}{\omega_0} \approx 1{,}9\cdot10^{-4} \ll 1}$$

### Q6
> [!INDICATION]
> Décomposer $\vec{e_3}$ (axe terrestre) dans la base locale : quelles composantes horizontale (nord) et verticale ? Calculer $-2m\vec{\Omega}\wedge\vec{v}$ pour $\vec{v}$ horizontal.

> [!INDICATION]
> Identifier la composante verticale de la force de Coriolis (absorbée par la tension) et la composante horizontale ; quel produit $\Omega\sin\lambda$ apparaît ?

#### Solution
$$\vec{e_3} = \cos\lambda\,\vec{e_y} + \sin\lambda\,\vec{e_z}$$

Pour $\vec{v} = \dot{x}\vec{e_x} + \dot{y}\vec{e_y}$, $-2\vec{\Omega}\wedge\vec{v}$ a pour composantes horizontales $2\Omega\sin\lambda\,\dot{y}\,\vec{e_x} - 2\Omega\sin\lambda\,\dot{x}\,\vec{e_y}$ et pour composante verticale $2\Omega\cos\lambda\,\dot{x}$ (négligée, absorbée par la tension). Avec $\vec{F} = -m\omega_0^2 x\vec{e_x} - m\omega_0^2 y\vec{e_y}$, on obtient (1) avec :

$$\boxed{\tilde{\Omega} = \Omega\sin\lambda \approx 5{,}5\cdot10^{-5}\ \mathrm{rad\cdot s^{-1}}}$$

> [!PIEGE]
> Seule la composante **verticale** de $\vec{\Omega}$ agit sur un mouvement horizontal : c'est $\Omega\sin\lambda$, pas $\Omega\cos\lambda$.

### Q7
> [!INDICATION]
> Poser $u = x + iy$ et combiner les deux équations de (1) (multiplier la seconde par $i$ et ajouter) : quelle équation du second ordre sur $u$ ?

> [!INDICATION]
> Résoudre l'équation caractéristique : quelles racines, et quelle solution générale à deux constantes $A$, $B$ ?

#### Solution
On obtient :

$$\ddot{u} + 2i\tilde{\Omega}\dot{u} + \omega_0^2 u = 0$$

Racines $r = -i\tilde{\Omega} \pm i\omega$ avec $\omega = \sqrt{\omega_0^2+\tilde{\Omega}^2}$ :

$$\boxed{u(t) = e^{-i\tilde{\Omega}t}\left(Ae^{i\omega t} + Be^{-i\omega t}\right)}$$

> [!METHODE]
> Deux équations couplées du premier ordre en $x, y$ → une équation complexe du second ordre en $u = x+iy$ : la rotation du plan apparaît comme un déphasage $e^{-i\tilde\Omega t}$.

### Q8
> [!INDICATION]
> Exprimer $u(0)$ et $\dot{u}(0)$ en fonction de $A$, $B$ ; résoudre le système $A+B = x_0$, $\dot u(0)=0$.

#### Solution
$u(0) = A+B = x_0$ et $\dot{u}(0) = i(\omega-\tilde\Omega)A - i(\omega+\tilde\Omega)B = 0$, d'où $A - B = \frac{\tilde\Omega}{\omega}x_0$ :

$$\boxed{u(t) = x_0 e^{-i\tilde\Omega t}\left[\cos(\omega t) + i\frac{\tilde\Omega}{\omega}\sin(\omega t)\right]}$$

### Q9
> [!INDICATION]
> Utiliser le résultat de Q5 ($\tilde\Omega \ll \omega_0$) pour simplifier $u(t)$ ; reconnaître la forme du résultat.

#### Solution
$\tilde\Omega/\omega \ll 1$ et $\omega \approx \omega_0$ :

$$\boxed{u(t) \approx x_0\cos(\omega_0 t)e^{-i\tilde\Omega t}}$$

**Interprétation** : oscillation rectiligne d'amplitude $x_0\cos(\omega_0 t)$ selon une direction faisant l'angle $-\tilde\Omega t$ avec $Ox$ : **le plan d'oscillation tourne à la vitesse $-\tilde\Omega = -\Omega\sin\lambda$** dans le référentiel terrestre (sens horaire vu du dessus dans l'hémisphère nord).

### Q10
> [!INDICATION]
> L'angle de rotation en un temps $t$ est $\psi = -\tilde\Omega t$ ; en 24 h, $t = 2\pi/\Omega$ : que vaut $\psi$ ? Pour quels points du globe a-t-on $\psi \equiv 0 \pmod{2\pi}$ ?

#### Solution
$$\psi = -\tilde\Omega \times 86400 = -2\pi\sin\lambda \approx -2\pi\sin 49° \approx \boxed{-272°}$$

Le plan revient à sa position initiale après 24 h si $\sin\lambda = 0$ : **uniquement à l'équateur**. Aux pôles, il tournerait de $\pm 360°$.

### Q11
> [!INDICATION]
> La période $T_0 = 2\pi\sqrt{\ell/g}$ ne dépend pas de $m$ : que vaut la rotation par période pour $\ell = 67$ m ? Et pourquoi une masse de 36 kg (amortissement de l'air) ?

#### Solution
$T_0 \approx 16$ s, donc une rotation par période $\tilde\Omega T_0 \approx 9\cdot10^{-4}$ rad $\approx 0{,}05°$, qui s'accumule en 272° par jour : grande longueur = rotation lente et mesurable. Masse élevée : amortissement par l'air négligeable (temps caractéristique $\propto m$), oscillations persistantes, grandes amplitudes possibles.

### Q12
> [!INDICATION]
> La vitesse de rotation du plan donne $\Omega\sin\lambda$ : quelle coordonnée du globe obtient-on ? Quelle coordonnée manque ?

#### Solution
**Non, pas complètement** : on obtient la latitude $|\lambda|$ (et l'hémisphère par le sens de rotation), mais **pas la longitude** — le pendule ne permet pas de se diriger entièrement sur le globe.

### Q13
> [!INDICATION]
> Schéma : $\gamma$ = parallèle de latitude $\lambda$. La surface entourée est la calotte nord ; écrire $h(\gamma)$ comme une intégrale double en coordonnées sphériques sur la sphère terrestre, avec la colatitude $\theta$ de 0 à $\pi/2 - \lambda$.

> [!INDICATION]
> Comparer $\chi$ à $\psi$ de Q10 modulo $2\pi$ : quelle relation d'holonomie ?

#### Solution
$$h(\gamma) = \frac{1}{4\pi R_T^2}\int_0^{2\pi}\!\!\int_0^{\pi/2-\lambda} R_T^2\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\phi = \frac{1-\sin\lambda}{2}$$

$$\boxed{h(\gamma) = \frac{\chi}{4\pi} \quad\text{avec}\quad \chi = 2\pi(1-\sin\lambda) \approx 88{,}3°}$$

Comparaison : $|\psi| = 2\pi\sin\lambda = 360° - \chi$, donc $\psi \equiv \chi \pmod{2\pi}$ au signe près : **l'angle de rotation du plan égale, modulo $2\pi$, l'angle solide balayé par $\gamma$** (holonomie = aire sur la sphère, en unités d'angle solide).

#### Compléments de cours — Partie I (référentiel tournant, pendule de Foucault)

**Forces d'inertie.** Dans un référentiel tournant à $\vec{\Omega}$, le PFD s'écrit $m\vec{a}_R = \vec{F} - 2m\vec{\Omega}\wedge\vec{v}_R - m\vec{\Omega}\wedge(\vec{\Omega}\wedge\vec{r})$. L'entraînement ($\propto \Omega^2 R$) est absorbé par la verticale locale ; la Coriolis ($\propto \Omega v$) dévie les mouvements horizontaux vers la droite dans l'hémisphère nord.

**Pendule de Foucault.** En posant $u = x+iy$, le système couplé se réduit à $\ddot u + 2i\tilde\Omega\dot u + \omega_0^2 u = 0$, de solution $u \approx x_0\cos(\omega_0 t)e^{-i\tilde\Omega t}$ quand $\tilde\Omega \ll \omega_0$ : le plan d'oscillation tourne à $-\Omega\sin\lambda$. En un jour sidéral, l'angle parcouru est $-2\pi\sin\lambda$, égal (mod $2\pi$) à l'angle solide balayé par le parallèle de latitude $\lambda$ — théorème de Gauss–Bonnet appliqué à la sphère des directions.

## Partie II — Rotation du plan de polarisation dans une fibre optique

Cette partie établit le guidage dans une fibre à saut d'indice (Q14–Q16), puis l'analogie géométrique : enroulée en hélice, la fibre fait tourner le plan de polarisation d'un angle égal à l'aire balayée par l'extrémité de $\vec{k}$ sur la sphère des ondes (Q17–Q22). **Rappel de cours** : réfraction (loi de Snell-Descartes), réflexion totale ($\sin i > n_2/n_1$), guidage : $ON = \sin\theta_c = \sqrt{n_1^2-n_2^2}$ ; onde plane dans le cœur : $k = n_1\omega/c = 2\pi n_1/\lambda$ ; sphère des $\vec{k}$ : aire d'une calotte de colatitude $\theta$ sur une sphère de rayon $k$ : $2\pi k^2(1-\cos\theta)$.

### Q14
> [!INDICATION]
> Loi de Snell-Descartes à l'entrée (air d'indice 1) : relier $\theta_{in}$ à l'angle interne $\theta$. Quelle est la condition de réflexion totale à l'interface cœur/gaine (angle d'incidence $\pi/2-\theta$) ?

#### Solution
$\sin\theta_{in} = n_1\sin\theta$ ; réflexion totale si $\cos\theta > n_2/n_1$, soit $\sin\theta_{in} < \sqrt{n_1^2-n_2^2}$ :

$$\boxed{ON = \sin\theta_c = \sqrt{n_1^2 - n_2^2}, \qquad \theta_{in} < \theta_c}$$

### Q15
> [!INDICATION]
> Dans le cœur, $k_y = n_1\frac{2\pi}{\lambda}\sin\theta$. Appliquer la condition $k_y\Delta y = 2p\pi$ avec $\Delta y = 2r$ (distance transverse entre deux réflexions successives, figure 3) : quels angles internes $\theta_p$, puis quels angles d'entrée $\theta_{in,p}$ ?

> [!INDICATION]
> Combiner avec la condition de guidage $\sin\theta_{in,p} < ON$ : combien de valeurs de $p$, et à quelle condition sur $r$ seul $p=0$ convient-il ?

#### Solution
$\sin\theta_p = \frac{p\lambda}{2n_1 r}$, donc $\sin\theta_{in,p} = n_1\sin\theta_p = \frac{p\lambda}{2r}$. Le guidage impose $p < \frac{2r\,ON}{\lambda}$ :

$$\boxed{N \approx \frac{2r\,ON}{\lambda} \ \text{modes} \quad\text{et}\quad r_c = \frac{\lambda}{2\,ON}}$$

(fibre monomode si $r < r_c$, seul $\theta_{in} = 0$ se propage).

> [!PIEGE]
> Ne pas oublier que la longueur d'onde $\lambda$ est celle dans l'air (indice 1) : dans le cœur, $k = 2\pi n_1/\lambda$.

### Q16
> [!INDICATION]
> Temps de parcours du paquet axial ($\theta_{in}=0$) : $t_0 = n_1\ell/c$. Pour $\theta_{in} = \theta_c$ : quel angle interne $\theta$, quel $\cos\theta$ (en fonction de $n_1, n_2$), et quel chemin total en zigzag ?

> [!INDICATION]
> Le débit maximal est l'inverse du décalage temporel (un bit par paquet).

#### Solution
Paquet axial : $t_0 = \frac{n_1\ell}{c}$. Paquet limite : $\cos\theta = \sqrt{1-\frac{ON^2}{n_1^2}} = \frac{n_2}{n_1}$, chemin $\ell/\cos\theta$, donc $t_c = \frac{n_1\ell}{c\cos\theta} = \frac{n_1^2\ell}{c\,n_2}$ :

$$\boxed{\Delta t = \frac{n_1\ell}{c\,n_2}(n_1-n_2) \approx \frac{\ell\,ON^2}{2c} \quad\text{et}\quad D_{max} = \frac{1}{\Delta t} \approx \frac{2c}{\ell\,ON^2}}$$

### Q17
> [!INDICATION]
> Dérouler un tour d'hélice : un triangle rectangle de côtés $p$ (axial) et $2\pi R$ (circonférence). Quelle hypoténuse, et quelle tangente de $\theta$ ?

#### Solution
$$\boxed{\ell = \sqrt{p^2 + (2\pi R)^2} \qquad \tan\theta = \frac{2\pi R}{p}}$$

### Q18
> [!INDICATION]
> Dans le cœur, $|\vec{k}| = k$ est-il constant ? $k_z$ est-il constant ? Quelle courbe décrit l'extrémité de $\vec{k}$ sur la sphère de rayon $k$ ?

#### Solution
$|\vec{k}| = n_1\frac{2\pi}{\lambda}$ et $k_z$ sont constants : l'extrémité de $\vec{k}$ décrit un **cercle de la sphère de rayon $k$ à $k_z$ fixé** (parallèle de colatitude $\theta$), parcouru une fois par tour d'hélice : c'est $\gamma$.

### Q19
> [!INDICATION]
> $\gamma$ est le parallèle de colatitude $\theta$ de la sphère de rayon $k$ (schéma : sphère, axe $Oz$, cercle $\gamma$ au-dessus de l'équateur). Quelle est l'aire de la calotte contenant le pôle nord ?

#### Solution
$$\boxed{S_\gamma = 2\pi k^2(1-\cos\theta) \quad\text{donc}\quad g_\gamma = \frac{S_\gamma}{k^2} = 2\pi(1-\cos\theta)}$$

### Q20
> [!INDICATION]
> Pour obtenir plusieurs points de la figure 5, quelles grandeurs a-t-on fait varier ($R$, $p$, nombre de tours → $\theta$ donc $g_\gamma$), et que mesure-t-on en sortie (analyseur) ?

> [!INDICATION]
> Les points s'alignent sur une droite passant par l'origine : quelle relation entre $\beta$ et $g_\gamma$, puis entre $\beta$ et $\theta$ ?

#### Solution
On a enroulé la fibre sur des cylindres de rayons $R$ ou de pas $p$ différents (voire nombre de tours différent), à fibre et $\lambda$ fixées, et mesuré $\beta$ en sortie à l'analyseur. Les données donnent une droite passant par l'origine, de pente $-1$ :

$$\boxed{\beta = -g_\gamma = -2\pi(1-\cos\theta) \pmod{2\pi}}$$

(soit $\beta \approx -\pi\theta^2$ pour $\theta$ petit). C'est la phase topologique de Berry observée par Tomita et Chiao (1986).

> [!METHODE]
> Rotation de la polarisation = aire balayée par $\vec{k}$ sur la sphère des ondes, divisée par $k^2$ : même holonomie que le pendule de Foucault (Q13).

### Q21
> [!INDICATION]
> $\gamma$ = équateur signifie $\theta = \pi/2$ : que vaut $g_\gamma$, et $\beta$ modulo $2\pi$ ?

#### Solution
$g_\gamma = 2\pi$, donc $\beta = -2\pi \equiv 0 \pmod{2\pi}$ : **aucune rotation observable du plan de polarisation** (fibre bouclée dans un plan perpendiculaire à l'axe).

### Q22
> [!INDICATION]
> Relire Q13 et Q18–Q20 : mettre en regard trajectoire, aire balayée, holonomie, paramètre de couplage, cas d'annulation.

#### Solution
| Pendule de Foucault (partie I) | Fibre optique (partie II) |
|---|---|
| $\gamma$ = parallèle de latitude $\lambda$ sur la sphère terrestre (point d'attache) | $\gamma$ = parallèle ($k_z$ = cte) sur la sphère de rayon $k$ (extrémité de $\vec{k}$) |
| aire balayée : calotte $2\pi R_T^2(1-\sin\lambda)$ | aire $S_\gamma = 2\pi k^2(1-\cos\theta)$ |
| holonomie : rotation du plan d'oscillation $\psi = -2\pi\sin\lambda$ en 24 h | holonomie : rotation de la polarisation $\beta = -S_\gamma/k^2$ |
| couplage : composante verticale $\Omega\sin\lambda$ de $\vec\Omega$ | couplage : angle $\theta$ de l'hélice |
| rotation nulle à l'équateur ($\lambda = 0$) | rotation nulle (mod $2\pi$) pour $\theta = \pi/2$ |

#### Compléments de cours — Partie II (optique guidée, phase de Berry optique)

**Guidage d'une fibre à saut d'indice.** $ON = \sqrt{n_1^2-n_2^2}$ ; la quantification transverse $k_y\cdot 2r = 2p\pi$ donne les modes $\sin\theta_{in,p} = p\lambda/(2r)$ ; nombre de modes $\approx 2r\,ON/\lambda$ ; monomode si $r < \lambda/(2ON)$. La dispersion modale limite le débit : $\Delta t \approx \ell\,ON^2/(2c)$, $D_{max} \approx 2c/(\ell\,ON^2)$.

**Holonomie optique.** Si la fibre est enroulée en hélice d'angle $\theta$, l'extrémité de $\vec{k}$ décrit un parallèle de la sphère des ondes ; l'aire balayée est $S_\gamma = 2\pi k^2(1-\cos\theta)$ et le plan de polarisation tourne de $\beta = -S_\gamma/k^2$ (phase de Berry pour la lumière, Tomita–Chiao 1986). Cas limite $\theta = \pi/2$ (boucle plane) : $\beta = -2\pi \equiv 0$.

## Partie III — Évolution temporelle en mécanique quantique

Cette partie construit l'approximation adiabatique (Q23–Q30) puis la phase de Berry (Q31–Q35). **Rappel de cours** : équation de Schrödinger $i\hbar\partial_t\psi = \hat{H}(\vec\lambda(t))\psi$ ; base orthonormée des états stationnaires $\phi_n$ ; règle de la chaîne $\frac{d\phi_n}{dt} = \dot{\vec\lambda}\cdot\vec\nabla_\lambda\phi_n$ ; produit scalaire $\langle\phi_m|\phi_n\rangle = \delta_{mn}$ ; $\langle\phi|\partial_i\phi\rangle$ imaginaire pur (dérivée de la norme 1).

### Q23
> [!INDICATION]
> $\vec\lambda$ = cste : que devient $\partial_t\phi_n$ ? Projeter $i\hbar\partial_t\psi = \sum c_n E_n\phi_n$ sur $\phi_p^*$ et utiliser l'orthonormalité.

#### Solution
$i\hbar\sum\dot c_n\phi_n = \sum c_n E_n\phi_n$, donc $i\hbar\dot c_p = E_p c_p$ :

$$\boxed{c_p(t) = c_p(0)e^{-iE_p t/\hbar} \quad\text{et}\quad \psi(x,t) = \sum_n c_n(0)e^{-iE_n t/\hbar}\phi_n(x;\vec\lambda)}$$

### Q24
> [!INDICATION]
> Si $c_n(0) = \delta_{np}$, que vaut $|\psi(x,t)|^2$ ?

#### Solution
$\psi = e^{-iE_p t/\hbar}\phi_p$, donc $|\psi|^2 = |\phi_p|^2$ **indépendante du temps** : état stationnaire, densité de probabilité constante.

### Q25
> [!INDICATION]
> Dériver $\psi = \sum c_n\phi_n$ avec la règle de la chaîne : quel terme supplémentaire apparaît dans $i\hbar\partial_t\psi$ ? Projeter sur $\phi_p^*$.

#### Solution
$i\hbar\partial_t\psi = i\hbar\sum_n\left(\dot c_n\phi_n + c_n\dot{\vec\lambda}\cdot\vec\nabla_\lambda\phi_n\right)$. Projection sur $\phi_p^*$ :

$$i\hbar\dot c_p = E_p c_p - \hbar\sum_n\alpha_{pn}c_n \quad\text{avec}\quad \boxed{\alpha_{pn}(t) = i\,\dot{\vec\lambda}\cdot\langle\phi_p|\vec\nabla_\lambda\phi_n\rangle}$$

### Q26
> [!INDICATION]
> Si $\vec\lambda$ = cste, reprendre Q23 et annuler l'exponentielle dynamique dans $d_n$.

#### Solution
$c_n = c_n(0)e^{-iE_n t/\hbar}$, donc $d_n(t) = c_n(0)$ : **indépendant du temps**.

### Q27
> [!INDICATION]
> Substituer $c_n = d_n e^{-\frac{i}{\hbar}\int E_n}$ dans (6) ; faire apparaître $\omega_{pn} = (E_p-E_n)/\hbar$ dans l'exponentielle.

#### Solution
$$\boxed{\dot d_p = i\sum_n \alpha_{pn}d_n\exp\left(i\int_0^t\omega_{pn}\,\mathrm{d}t'\right)}$$

### Q28
> [!INDICATION]
> Pour $p \neq \ell$, garder le premier ordre non nul dans la somme sur $n$ (les $d_n$ valent $\delta_{n\ell}$ à l'ordre 0, $d_\ell \approx 1$).

#### Solution
$$\boxed{\dot d_p = i\,\alpha_{p\ell}(t)\exp\left(i\int_0^t\omega_{p\ell}(t')\,\mathrm{d}t'\right)}$$

### Q29
> [!INDICATION]
> $\alpha_{p\ell}$ et $\omega_{p\ell}$ constants : intégrer directement entre 0 et $t$.

#### Solution
$$\boxed{d_p(t) = \frac{\alpha_{p\ell}}{\omega_{p\ell}}\left(e^{i\omega_{p\ell}t}-1\right) \quad\Rightarrow\quad |d_p| \leq \frac{2|\alpha_{p\ell}|}{|\omega_{p\ell}|}}$$

### Q30
> [!INDICATION]
> Le paramètre sans dimension qui contrôle $|c_p| \ll 1$ est le rapport de Q29 ; exprimer-le avec $\hbar$ et le gap $E_p - E_\ell$. Quelle condition sur la vitesse de variation de $\vec\lambda$ ?

#### Solution
$$\boxed{\frac{\hbar\,|\dot{\vec\lambda}\cdot\langle\phi_p|\vec\nabla_\lambda\phi_\ell\rangle|}{|E_p-E_\ell|} \ll 1}$$

Condition suffisante : $|\dot{\vec\lambda}|$ petit devant les fréquences de Bohr $(E_p-E_\ell)/\hbar$ (évolution lente des paramètres).

### Q31
> [!INDICATION]
> Dans (6) avec $p = \ell$, ne garder que le terme $n = \ell$ (adiabatique) : quelle équation pour $c_\ell$ ? Définir $\vec A_\ell$ pour obtenir (10).

> [!INDICATION]
> Montrer que $\langle\phi_\ell|\partial_i\phi_\ell\rangle$ est imaginaire pur en dérivant $\langle\phi_\ell|\phi_\ell\rangle = 1$.

#### Solution
$i\hbar\dot c_\ell = (E_\ell - \hbar\dot{\vec\lambda}\cdot\vec A_\ell)c_\ell$ avec $\vec A_\ell = i\hbar\langle\phi_\ell|\vec\nabla_\lambda\phi_\ell\rangle$, composantes $A_{\ell,i} = i\hbar\langle\phi_\ell|\partial_i\phi_\ell\rangle$. D'après $\partial_i\langle\phi_\ell|\phi_\ell\rangle = 0$, $\langle\phi_\ell|\partial_i\phi_\ell\rangle$ est imaginaire pur, donc **les composantes de $\vec A_\ell$ sont réelles**.

### Q32
> [!INDICATION]
> Poser $c_\ell = e^{i\Phi_\ell(t)}$ dans (10) : quelle équation scalaire pour $\dot\Phi_\ell$ ? Identifier les deux intégrales de (11) et réécrire la seconde comme une intégrale curviligne sur $\gamma$ (eq. (12)).

#### Solution
$-\hbar\dot\Phi_\ell = E_\ell - \dot{\vec\lambda}\cdot\vec A_\ell$, donc :

$$\boxed{\Phi_\ell(t) = \underbrace{-\frac{1}{\hbar}\int_0^t E_\ell\,\mathrm{d}t'}_{\Phi_{dyn}} + \underbrace{\frac{1}{\hbar}\int_0^t\vec A_\ell\cdot\dot{\vec\lambda}\,\mathrm{d}t'}_{\Phi_{geom} = \frac{1}{\hbar}\int_\gamma\vec A_\ell\cdot\mathrm{d}\vec\lambda}}$$

### Q33
> [!INDICATION]
> $|\psi|^2$ pour un état propre : le module de $c_\ell$ intervient-il ? Pour la superposition (13), développer $|\psi|^2$ : quel terme dépend de la différence des phases ?

#### Solution
État propre : $|\psi|^2 = |c_\ell|^2|\phi_\ell|^2 = |\phi_\ell|^2$ — **la phase géométrique n'a aucun effet** sur la densité de probabilité. Superposition (13) : $|\psi|^2 = \frac12(|\phi_\ell|^2+|\phi_{\ell'}|^2) + \mathrm{Re}[\phi_\ell^*\phi_{\ell'}e^{i(\Phi_{\ell'}-\Phi_\ell)}]$ : le terme d'interférence dépend de la différence des phases géométriques — **la phase de Berry déplace les interférences**.

### Q34
> [!INDICATION]
> $m = 3$ et $\gamma$ fermée : appliquer le théorème de Stokes à $\oint_\gamma\vec A_\ell\cdot\mathrm{d}\vec\lambda$.

#### Solution
$$\boxed{\Phi_{geom} = \frac{1}{\hbar}\oint_\gamma\vec A_\ell\cdot\mathrm{d}\vec\lambda = \frac{1}{\hbar}\int_S\vec B_\ell\cdot\mathrm{d}\vec S \quad\text{avec}\quad \vec B_\ell = \vec{\mathrm{rot}}\,\vec A_\ell}$$

### Q35
> [!INDICATION]
> Relire la partie I : paramètre, chemin fermé, « connexion », holonomie, effet local — dresser le tableau d'analogie.

#### Solution
| Pendule de Foucault (partie I) | Phase de Berry (partie III) |
|---|---|
| paramètre : position sur la sphère terrestre | paramètres $\vec\lambda \in \mathbb{R}^m$ |
| chemin fermé $\gamma$ = parallèle parcouru en 24 h | boucle fermée $\gamma$ dans l'espace des paramètres |
| « connexion » : terme de Coriolis $-2\vec\Omega\wedge\vec v$ | connexion de Berry $\vec A_\ell = i\hbar\langle\phi_\ell|\vec\nabla_\lambda\phi_\ell\rangle$ |
| holonomie = angle solide balayé → rotation du plan d'oscillation | holonomie = flux de $\vec B_\ell$ → phase géométrique |
| aucun effet local sur le mouvement dans le plan | aucun effet local sur $|\psi|^2$ pour un état propre |

#### Compléments de cours — Partie III (adiabatique, phase de Berry)

**Approximation adiabatique.** Si $\vec\lambda(t)$ varie lentement, un système initialement dans $\phi_\ell$ y reste (à $O(\hbar\dot\lambda/\Delta E)$ près) : $c_\ell(t) = e^{i\Phi_{dyn}+i\Phi_{geom}}$, avec $\Phi_{dyn} = -\frac1\hbar\int E_\ell\mathrm{d}t$ (phase dynamique) et $\Phi_{geom} = \frac1\hbar\int_\gamma\vec A_\ell\cdot\mathrm{d}\vec\lambda$ (phase de Berry, $\vec A_\ell = i\hbar\langle\phi_\ell|\vec\nabla_\lambda\phi_\ell\rangle$ connexion de Berry, réelle). Sur une boucle fermée en dimension 3, $\Phi_{geom} = \frac1\hbar\int\vec B_\ell\cdot\mathrm{d}\vec S$ (courbure de Berry $\vec B_\ell = \mathrm{rot}\,\vec A_\ell$). La phase de Berry n'affecte pas $|\psi|^2$ d'un état propre, mais les interférences d'une superposition — c'est l'analogue quantique de la rotation du plan du pendule de Foucault.

## Partie IV — Monopole magnétique

Cette partie montre qu'un champ radial $\propto 1/r^2$ viole $\mathrm{div}\,\vec B = 0$, qu'aucun potentiel vecteur global n'existe, et construit deux jauges locales Nord/Sud recollées sur l'équateur (Q36–Q40). **Rappel de cours** : $\vec{\mathrm{div}}\,\vec B = 0$ (Maxwell) ; théorème d'Ostrogradsky ; $\mathrm{div}\,\mathrm{rot} = 0$ ; théorème de Stokes ; en coordonnées sphériques, pour $\vec A = A_\phi(\theta)\vec e_\phi$ : $(\mathrm{rot}\,\vec A)_r = \frac{1}{r\sin\theta}\partial_\theta(\sin\theta A_\phi)$.

### Q36
> [!INDICATION]
> Décrire les lignes de champ (direction, norme). Calculer le flux de $\vec B_{mono}$ à travers $S_r$ ; que donnerait $\mathrm{div}\,\vec B = 0$ + Ostrogradsky ?

#### Solution
Lignes radiales issues de $O$, norme $\mu_0 q_m/(4\pi r^2)$. Flux :

$$\oint_{S_r}\vec B_{mono}\cdot\mathrm{d}\vec S = \mu_0 q_m \neq 0$$

alors que $\mathrm{div}\,\vec B = 0$ imposerait un flux nul sur toute surface fermée : **incompatible avec Maxwell global** (il faudrait $\mathrm{div}\,\vec B = \mu_0 q_m\delta(\vec r)$).

### Q37
> [!INDICATION]
> Si $\vec B = \mathrm{rot}\,\vec A$ partout, que vaut $\oint_{S_r}\vec B\cdot\mathrm{d}\vec S$ (Ostrogradsky + $\mathrm{div}\,\mathrm{rot}=0$) ? Conclure.

#### Solution
$\oint_{S_r}\mathrm{rot}\,\vec A\cdot\mathrm{d}\vec S = \int\mathrm{div}(\mathrm{rot}\,\vec A)\mathrm{d}V = 0 \neq \mu_0 q_m$ : **pas de potentiel vecteur global**.

### Q38
> [!INDICATION]
> Calculer $\mathrm{rot}\,\vec A_N$ avec la formule sphérique ci-dessus : que vaut $\partial_\theta(\sin\theta A_\phi)$ ? Où $\vec A_N$ (resp. $\vec A_S$) est-il singulier ?

#### Solution
$\sin\theta A_\phi = \frac{\mu_0 q_m}{4\pi}\frac{1-\cos\theta}{r}$, de dérivée $\frac{\mu_0 q_m}{4\pi}\frac{\sin\theta}{r}$, donc $(\mathrm{rot}\,\vec A_N)_r = \frac{\mu_0 q_m}{4\pi r^2}$ ; idem pour $\vec A_S$. **Les deux vérifient (15)**. $\vec A_N$ est défini sur $S_r$ privé du pôle nord ($\theta = 0$, corde de Dirac sur $+Oz$) ; $\vec A_S$ sur $S_r$ privé du pôle sud ($\theta = \pi$).

### Q39
> [!INDICATION]
> Découper $S_r$ en calottes nord et sud de frontière l'équateur ; appliquer Stokes à chaque morceau avec $\vec A_N$ (nord) et $\vec A_S$ (sud) ; quelles orientations sur l'équateur ?

#### Solution
$$\oint_{S_r}\vec B\cdot\mathrm{d}\vec S = \int_{S_N}\mathrm{rot}\,\vec A_N\cdot\mathrm{d}\vec S + \int_{S_S}\mathrm{rot}\,\vec A_S\cdot\mathrm{d}\vec S = \oint_{\text{équateur}}\vec A_N\cdot\mathrm{d}\vec\ell - \oint_{\text{équateur}}\vec A_S\cdot\mathrm{d}\vec\ell$$

**Le flux s'écrit comme la différence de deux intégrales le long de l'équateur.**

### Q40
> [!INDICATION]
> Calculer $\vec A_N - \vec A_S$ (les $-\cos\theta$ se compensent) ; évaluer sur l'équateur ($\theta = \pi/2$) et intégrer sur le cercle de rayon $r$. Retrouver Q36.

#### Solution
$$\vec A_N - \vec A_S = \frac{\mu_0 q_m}{2\pi r\sin\theta}\vec e_\phi \quad\Rightarrow\quad \oint_{\text{équateur}}(\vec A_N-\vec A_S)\cdot\mathrm{d}\vec\ell = \frac{\mu_0 q_m}{2\pi r}\times 2\pi r = \boxed{\mu_0 q_m}$$

On retrouve le flux de Q36 : la description à deux jauges est **cohérente** (tout le flux passe par la « couture » équatoriale).

#### Compléments de cours — Partie IV (monopole de Dirac)

Un monopole magnétique $q_m$ au centre crée $\vec B = \frac{\mu_0 q_m}{4\pi r^2}\vec e_r$, de flux total $\mu_0 q_m$ à travers toute sphère centrée : incompatible avec $\mathrm{div}\,\vec B = 0$ et avec un $\vec A$ global. Deux jauges $\vec A_N = \frac{\mu_0 q_m}{4\pi}\frac{1-\cos\theta}{r\sin\theta}\vec e_\phi$ (valence nord) et $\vec A_S = \frac{\mu_0 q_m}{4\pi}\frac{-1-\cos\theta}{r\sin\theta}\vec e_\phi$ (valence sud) engendrent chacune $\vec B$ hors d'une corde de Dirac ; leur différence sur l'équateur, $\frac{\mu_0 q_m}{2\pi r}\vec e_\phi$, porte exactement le flux $\mu_0 q_m$. La cohérence quantique (phase de Dirac) impose la quantification $\frac{\mu_0 q_m q_e}{2\pi\hbar} \in \mathbb{Z}$.

## Partie V — Ondes dans l'atmosphère terrestre

Cette partie établit les équations en couche mince avec Coriolis (Q41–Q45), les ondes linéaires (Q46–Q52), puis l'analogie topologique avec le monopole via la sphère des paramètres $(k_x, k_y, f_0)$ et le nombre de Chern (Q53–Q59). **Rappel de cours** : équation d'Euler en référentiel tournant ; $\vec f_{ic} = -2\rho\vec\Omega\wedge\vec v$ ; couche mince : $p = \rho g(h-z)$ ; bilan de masse $\partial_t h + \mathrm{div}(h\vec v) = 0$ ; linéarisation ; ondes planes $e^{i(\vec k\cdot\vec r-\omega t)}$ ; déterminant 3×3 ; coordonnées sphériques et rotationnel en sphériques.

### Q41
> [!INDICATION]
> Reprendre la décomposition $\vec\Omega = \Omega(\cos\lambda\vec e_y + \sin\lambda\vec e_z)$ de Q6 et calculer $-2\rho\vec\Omega\wedge\vec v$ pour $\vec v = (v_x, v_y, 0)$ : quelles composantes ?

#### Solution
$$\vec f_{ic} = \rho\left(2\Omega\sin\lambda\,v_y\vec e_x - 2\Omega\sin\lambda\,v_x\vec e_y + 2\Omega\cos\lambda\,v_x\vec e_z\right)$$

(composante verticale négligée ensuite).

### Q42
> [!INDICATION]
> Projeter (17) sur $\vec e_z$ avec $v_z = 0$ : quelle équation différentielle pour $p$ en $z$ ? Intégrer.

#### Solution
$0 = -\partial_z p - \rho g$, donc :

$$\boxed{p(x,y,z) = -\rho g z + p_2(x,y)}$$

### Q43
> [!INDICATION]
> $p = 0$ à la surface $z = h$ fixe $p_2$ : quelle pression hydrostatique $p = \rho g(h-z)$ ? Projeter (17) horizontalement et diviser par $\rho$ : quel $f$ fait apparaître $\vec f\wedge\vec v$ avec $\vec f = f\vec e_z$ ?

#### Solution
$p_2 = \rho g h$, donc $p = \rho g(h-z)$. Projection horizontale : $\rho(\partial_t\vec v + (\vec v\cdot\mathrm{grad})\vec v) = -\rho g\,\mathrm{grad}\,h - \rho f\vec e_z\wedge\vec v$ avec :

$$\boxed{f = 2\Omega\sin\lambda \quad\text{donc}\quad \partial_t\vec v + (\vec v\cdot\mathrm{grad})\vec v + \vec f\wedge\vec v = -g\,\mathrm{grad}\,h}$$

### Q44
> [!INDICATION]
> $\vec j = \rho\vec v$ ; bilan de masse sur la tranche $[x, x+\mathrm dx]$ de hauteur $h(x)$ : masse entrante moins masse sortante = accumulation.

#### Solution
$$\rho\partial_t h\,\mathrm{d}x = \rho h(x)v(x) - \rho h(x+\mathrm{d}x)v(x+\mathrm{d}x)$$

$$\boxed{\frac{\partial h}{\partial t} + \frac{\partial(hv)}{\partial x} = 0}$$

### Q45
> [!INDICATION]
> Généraliser en 2D : quel vecteur $\vec J$ en fonction de $h$ et $\vec v$ ?

#### Solution
$$\boxed{\vec J = h\vec v \quad\text{et}\quad \frac{\partial h}{\partial t} + \mathrm{div}\,\vec J = 0}$$

### Q46
> [!INDICATION]
> Linéariser (18)–(19) autour de $h = H + \eta$, $|\eta| \ll H$, $v$ petit : quels termes sont négligeables ?

#### Solution
$$\boxed{\partial_t\vec v + f\vec e_z\wedge\vec v = -g\,\mathrm{grad}\,\eta \qquad \partial_t\eta + H\,\mathrm{div}\,\vec v = 0}$$

### Q47
> [!INDICATION]
> Sans Coriolis : prendre la divergence de la première équation et éliminer $\mathrm{div}\,\vec v$ avec la seconde. Quelle équation pour $\eta$, et quelle célérité $c$ ?

#### Solution
$\partial_t(\mathrm{div}\,\vec v) = -g\Delta\eta$ et $\mathrm{div}\,\vec v = -H^{-1}\partial_t\eta$ donnent :

$$\boxed{\partial_t^2\eta = c^2\Delta\eta \quad\text{avec}\quad c = \sqrt{gH}}$$

équation de d'Alembert (ondes de gravité en couche mince).

### Q48
> [!INDICATION]
> Onde plane $\eta \propto e^{i(kx-\omega t)}$ : quelle relation $\omega(k)$ ? Le milieu est-il dispersif ? Que dire de la propagation d'une perturbation ?

#### Solution
$$\boxed{\omega(k) = \pm c\,k}$$

Relation affine : milieu **non dispersif** ($v_\phi = v_g = c$) — une perturbation se propage à $c$ sans se déformer.

### Q49
> [!INDICATION]
> Substituer $\eta = H\tilde\eta$, $\vec v = c\vec{\tilde v}$, $f = c f_0$ dans les équations de Q46 : quelles équations pour $\tilde\eta$, $\vec{\tilde v}$ ?

#### Solution
$$\boxed{\partial_t\vec{\tilde v} + f_0\vec e_z\wedge\vec{\tilde v} = -c\,\mathrm{grad}\,\tilde\eta \qquad \partial_t\tilde\eta + c\,\mathrm{div}\,\vec{\tilde v} = 0}$$

### Q50
> [!INDICATION]
> Insérer l'ansatz en ondes planes dans les équations de Q49 : écrire les trois équations scalaires reliant $\tilde\eta_0, \tilde v_{x,0}, \tilde v_{y,0}$ à $\omega$, puis identifier la matrice $M$.

#### Solution
$\omega\tilde\eta_0 = c(k_x\tilde v_{x,0} + k_y\tilde v_{y,0})$, $\omega\tilde v_{x,0} = c k_x\tilde\eta_0 + i c f_0\tilde v_{y,0}$, $\omega\tilde v_{y,0} = c k_y\tilde\eta_0 - i c f_0\tilde v_{x,0}$ :

$$\boxed{M(k_x,k_y,f_0) = c\begin{pmatrix}0 & k_x & k_y\\ k_x & 0 & i f_0\\ k_y & -i f_0 & 0\end{pmatrix}}$$

### Q51
> [!INDICATION]
> Calculer $\det(M - \omega I) = 0$ (développement par ligne, cf. formulaire) : quelles trois valeurs propres $\omega_j$ en fonction de $K = \sqrt{k^2+f_0^2}$ ?

#### Solution
Avec $\lambda = \omega/c$ : $\lambda(\lambda^2 - k^2 - f_0^2) = 0$, donc :

$$\boxed{\omega_1 = -cK, \quad \omega_2 = 0, \quad \omega_3 = +cK \quad (K = \sqrt{k_x^2+k_y^2+f_0^2})}$$

### Q52
> [!INDICATION]
> Tracer $\omega(k)$ : allure des branches $\pm c\sqrt{k^2+f_0^2}$ (minimum à $k=0$, asymptotes) et la branche nulle. Lien avec Q48 ($f_0 = 0$) ?

#### Solution
Deux branches $\omega = \pm c\sqrt{k^2+f_0^2}$ (minimum $|\omega| = cf_0$ à $k=0$, asymptotes $\pm ck$) et la branche $\omega = 0$. Pour $f_0 = 0$ on retrouve $\omega = \pm ck$ (Q48) ; Coriolis crée la branche nulle (mode géostrophique) et un gap $cf_0$ (fréquence d'inertie).

> [!PIEGE]
> Ne pas oublier la branche $\omega = 0$ : le déterminant a trois racines, pas deux.

### Q53
> [!INDICATION]
> Schéma : sphère de rayon $K$ dans l'espace $(k_x, k_y, f_0)$, axes nommés, pôle nord sur $+f_0$, angles $\theta$ (colatitude) et $\phi$ (longitude depuis $k_x$) ; écrire les coordonnées de $P$.

#### Solution
$P = (K\sin\theta\cos\phi,\ K\sin\theta\sin\phi,\ K\cos\theta)$ dans la base $(k_x, k_y, f_0)$, avec $\cos\theta = f_0/K$, $\sin\theta = k/K$, $\cos\phi = k_x/k$, $\sin\phi = k_y/k$ — c'est exactement (22).

### Q54
> [!INDICATION]
> Où $\sin\theta = 0$ sur $S_K$ ? Pourquoi $\tilde\Psi_3$ (qui dépend de $\phi$) n'y est-il pas unique ? Calculer $\tilde\Psi_3$ au pôle nord et multiplier par $e^{-i\phi}$.

#### Solution
Aux pôles ($
\theta = 0$ ou $\pi$), $\phi$ est indéfini et $\tilde\Psi_3$ n'a pas de valeur unique — ce sont les seuls points où $\sin\theta = 0$. Au pôle nord, $\tilde\Psi_3 = \frac{e^{i\phi}}{\sqrt2}(0,1,-i)^T$, donc :

$$\boxed{\Psi_N = e^{-i\phi}\tilde\Psi_3 \to \frac{1}{\sqrt2}\begin{pmatrix}0\\1\\-i\end{pmatrix} \quad \text{valeur unique}}$$

### Q55
> [!INDICATION]
> Au pôle sud, $\tilde\Psi_3 = \frac{e^{-i\phi}}{\sqrt2}(0,1,i)^T$ : quel facteur de jauge $e^{+i\phi}$ convient ?

#### Solution
$$\boxed{\Psi_S = e^{+i\phi}\tilde\Psi_3 \to \frac{1}{\sqrt2}\begin{pmatrix}0\\1\\+i\end{pmatrix}}$$

### Q56
> [!INDICATION]
> Calculer $\langle\tilde\Psi_3|\partial_\phi\tilde\Psi_3\rangle$ (résultat : $i\cos\theta$) ; en déduire $\langle\Psi_N|\partial_\phi\Psi_N\rangle = -i(1-\cos\theta)$ et $\langle\Psi_S|\partial_\phi\Psi_S\rangle = i(1+\cos\theta)$, puis $\vec A_N$, $\vec A_S$ par (23) et leur différence.

#### Solution
$$\boxed{\vec A_N = -\frac{1-\cos\theta}{K\sin\theta}\vec e_\phi \qquad \vec A_S = +\frac{1+\cos\theta}{K\sin\theta}\vec e_\phi \qquad \vec A_N - \vec A_S = -\frac{2}{K\sin\theta}\vec e_\phi}$$

(même structure que les potentiels de Dirac de la partie IV, avec $\frac{\mu_0 q_m}{4\pi} \leftrightarrow -\frac1K$).

### Q57
> [!INDICATION]
> Comme en Q38 : calculer $(\mathrm{rot}\,\vec A)_r = \frac{1}{K\sin\theta}\partial_\theta(\sin\theta A_\phi)$ pour $\vec A_N$ et $\vec A_S$.

#### Solution
Dans les deux cas $\partial_\theta(\sin\theta A_\phi) = -\frac{\sin\theta}{K}$, donc :

$$\boxed{\vec{\mathrm{rot}}\,\vec A_N = \vec{\mathrm{rot}}\,\vec A_S = \vec B = -\frac{1}{K^2}\vec e_r}$$

### Q58
> [!INDICATION]
> Méthode de la partie 4 (Q39–Q40) : calculer le flux de $\vec B$ à travers $S_K$ comme la différence des intégrales de $\vec A_N$ et $\vec A_S$ sur l'équateur, puis $C = -\frac{1}{2\pi}\int\vec B\cdot\mathrm{d}\vec S$. Que vaut $C$, et que signifie-t-il physiquement ?

#### Solution
$$\int_{S_K}\vec B\cdot\mathrm{d}\vec S = \oint_{\text{équateur}}(\vec A_N-\vec A_S)\cdot\mathrm{d}\vec\ell = -\frac{2}{K}\times 2\pi K = -4\pi$$

$$\boxed{C = -\frac{1}{2\pi}\int_{S_K}\vec B\cdot\mathrm{d}\vec S = 2}$$

**Deux types d'ondes** peuvent se propager près de l'équateur terrestre : l'onde de Kelvin et l'onde de Yanaï.

### Q59
> [!INDICATION]
> Relire la partie IV (Q36–Q40) et Q53–Q58 : sphère réelle vs sphère des paramètres, champ vs courbure, jauges, flux, entier.

#### Solution
| Monopole magnétique (partie IV) | Nombre de Chern (partie V) |
|---|---|
| sphère $S_r$ de l'espace réel $(r,\theta,\phi)$ | sphère $S_K$ de l'espace des paramètres $(k_x,k_y,f_0)$ |
| $\vec B_{mono} = \frac{\mu_0 q_m}{4\pi r^2}\vec e_r$ | $\vec B = -\frac{1}{K^2}\vec e_r$ (courbure de Berry) |
| $\vec A_N, \vec A_S$ : potentiels de Dirac | $\vec A_N, \vec A_S$ : connexions de Berry locales |
| flux $= \mu_0 q_m = \oint(\vec A_N-\vec A_S)\cdot\mathrm{d}\vec\ell$ | $\int\vec B\cdot\mathrm{d}\vec S = -4\pi = \oint(\vec A_N-\vec A_S)\cdot\mathrm{d}\vec\ell$ |
| quantification de Dirac de $q_m$ | $C = 2$ entier = nombre d'ondes équatoriales |

#### Compléments de cours — Partie V (ondes géophysiques, nombre de Chern)

**Couche mince tournante.** Avec $f = 2\Omega\sin\lambda$ (paramètre de Coriolis), les équations linéarisées $\partial_t\vec v + f\vec e_z\wedge\vec v = -g\mathrm{grad}\,\eta$, $\partial_t\eta + H\mathrm{div}\,\vec v = 0$ donnent, en ondes planes, le spectre $\omega = 0$ (mode géostrophique) et $\omega = \pm c\sqrt{k^2+f_0^2}$ (ondes d'inertie-gravité) ; sans Coriolis, $\omega = \pm ck$ avec $c = \sqrt{gH}$ (non dispersif).

**Topologie de la bande $\omega_3$.** Les paramètres $(k_x, k_y, f_0)$ forment une sphère $S_K$ ; le vecteur propre $\tilde\Psi_3$ n'est définissable globalement nulle part (obstruction topologique), d'où deux jauges $\Psi_N$, $\Psi_S$ et des connexions $\vec A_N$, $\vec A_S$ de même rotationnel $\vec B = -\vec e_r/K^2$. Le nombre de Chern $C = -\frac{1}{2\pi}\int_{S_K}\vec B\cdot\mathrm{d}\vec S = 2$ compte les ondes équatoriales (Kelvin + Yanaï) — même construction que le monopole de Dirac, avec la sphère des paramètres à la place de l'espace réel.

## Bilan

**Méthodes à retenir** :

- Référentiel tournant : órdenes de grandeur $\Omega^2 R/g \ll 1$ (entraînement absorbé par la verticale locale) et $\Omega/\omega_0 \ll 1$ ; seule compte la composante verticale $\Omega\sin\lambda$ ; variable complexe $u = x+iy$ pour découpler (Q1–Q10).
- Holonomie = aire balayée (mod $2\pi$) : pendule de Foucault ($\psi = -2\pi\sin\lambda$ vs angle solide $\chi = 2\pi(1-\sin\lambda)$), polarisation en fibre ($\beta = -2\pi(1-\cos\theta)$), phase de Berry ($\Phi_{geom} = \frac1\hbar\int\vec B\cdot\mathrm{d}\vec S$) (Q13, Q20, Q34).
- Optique guidée : $ON = \sqrt{n_1^2-n_2^2}$, modes $\sin\theta_{in,p} = p\lambda/(2r)$, monomode $r < \lambda/(2ON)$, $\Delta t \approx \ell\,ON^2/(2c)$ (Q14–Q16).
- Adiabatique quantique : $c_\ell = e^{i(\Phi_{dyn}+\Phi_{geom})}$, critère $\hbar|\dot\lambda|/\Delta E \ll 1$, connexion de Berry réelle $\vec A_\ell = i\hbar\langle\phi_\ell|\vec\nabla_\lambda\phi_\ell\rangle$ (Q25–Q32).
- Monopole / jauge locale : flux $\mu_0 q_m$ incompatible avec un $\vec A$ global ; deux jauges Nord/Sud, corde de Dirac, différence sur l'équateur (Q36–Q40) ; calcul identique pour la connexion de Berry sur $S_K$ (Q56–Q58).
- Fluide en couche mince : $p = \rho g(h-z)$, $f = 2\Omega\sin\lambda$, spectre $\{0, \pm cK\}$ avec $c = \sqrt{gH}$, $K = \sqrt{k^2+f_0^2}$ ; sans Coriolis, ondes non dispersives $\omega = \pm ck$ (Q41–Q52).
- Nombre de Chern : $C = -\frac{1}{2\pi}\int_{S_K}\vec B\cdot\mathrm{d}\vec S = 2$ → deux ondes équatoriales (Kelvin, Yanaï) (Q53–Q59).

**Pré-requis à revoir** : forces d'inertie et changement de référentiel, oscillateur harmonique, optique géométrique (réfraction, réflexion totale) et ondes guidées, équation de Schrödinger et base propre, théorèmes d'Ostrogradsky et de Stokes, équations d'Euler et ondes de gravité, coordonnées sphériques et rotationnel.

**Questions classiques transposables** : Q7–Q10 (Foucault, $u = x+iy$), Q13/Q19 (aire d'une calotte sphérique, holonomie), Q14–Q16 (fibre : ON, modes, débit), Q25–Q32 (adiabatique, phase de Berry), Q38/Q56 (rotationnel en sphériques, jauge Nord/Sud), Q51 (spectre d'une matrice 3×3), Q58 (nombre de Chern = flux normalisé).

**Limites** : les questions appuyées sur les figures 1–6 (images non OCRisées) ont été traitées par la méthode avec les réponses déductibles du texte ; les hypothèses de lecture (Q15 : $\Delta y = 2r$ ; Q20 : pente de la droite de la figure 5) sont signalées dans la revue. Aucune valeur non déduite de l'énoncé n'a été inventée.
