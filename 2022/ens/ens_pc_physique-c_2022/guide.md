# ENS PC — Physique C 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b501806abb947db7d2ff237309b7af53f2986477#diff-2ff749d7e4d3c908e7d2e49201ce2edc1e810f7dc3c45f8caf4d05a85733eb9c) |

## Présentation du sujet

Épreuve de Physique C du concours ENS, filière PC, session 2022 (jeudi 28 avril 2022, 08h00–14h00, **calculatrice interdite**, 6 h). Le sujet, « Effets géométriques et topologiques en physique », comporte 11 pages et **59 questions** en cinq parties essentiellement indépendantes (seules les questions de fin de partie supposent les précédentes) :

- **Partie I — Pendule de Foucault (Q1–Q13)** : mécanique du point en référentiel tournant (force de Coriolis), oscillateur harmonique, rotation du plan d'oscillation, non-holonomie = angle solide balayé ;
- **Partie II — Fibre optique (Q14–Q22)** : optique géométrique guidée (ouverture numérique, modes, monomode), enroulement hélicoïdal, rotation du plan de polarisation ;
- **Partie III — Mécanique quantique (Q23–Q35)** : décomposition sur les états stationnaires, approximation adiabatique, connexion et phase de Berry ;
- **Partie IV — Monopole magnétique (Q36–Q40)** : électromagnétisme, flux, théorème de Stokes, potentiels de Dirac Nord/Sud ;
- **Partie V — Ondes dans l'atmosphère (Q41–Q59)** : fluide parfait en couche mince avec Coriolis, ondes de Rossby/inertie-gravité, sphère des paramètres, nombre de Chern $C = 2$ et ondes équatoriales (Yanaï, Kelvin).

**Difficulté et gestion du temps** : 6 h pour 59 questions, soit environ 6 minutes par question — prévoir du temps pour relire les calculs. Les questions de calcul direct (Q3, Q5, Q10, Q14, Q16, Q17, Q19, Q40, Q51, Q58) se prêtent à une vérification rapide. Les tableaux d'analogie (Q22, Q35, Q59) se préparent au brouillon. Ne pas bloquer sur les questions de fin de partie (Q13, Q20, Q34, Q39–Q40, Q56–Q59) : elles réutilisent des résultats antérieurs.

**Questions abordables à ne pas manquer** : Q1–Q4 (ordres de grandeur, projection), Q7–Q10 (variable complexe, résultat classique du pendule de Foucault), Q14–Q17 (fibre, formules directes), Q23–Q24, Q31–Q33 (Schrödinger, phases), Q36–Q38, Q41–Q48 (mise en équations, ondes), Q51 (déterminant 3×3), Q54–Q58 (sphère des paramètres, calcul analogue à la partie IV).

**Fil conducteur.** Dans les trois premières parties, le retour des paramètres à leur valeur initiale peut s'accompagner d'une rotation ou d'une phase géométrique. Les deux dernières parties relient le flux à travers une sphère aux circulations de deux champs définis chacun sur un hémisphère.

## Partie I — Pendule de Foucault

Cette partie passe du pendule simple (Q1–Q4) à l'effet de la force de Coriolis (Q5–Q12), puis interprète la rotation du plan d'oscillation comme une non-holonomie géométrique (Q13).

**Rappel de cours** : pour une rotation uniforme autour d'un axe fixe, avec $\vec r$ mesuré depuis un point fixe de cet axe, $\vec{a}_{R} = \vec{a}_{Rg} - 2\vec{\Omega}\wedge\vec{v}_{R} - \vec{\Omega}\wedge(\vec{\Omega}\wedge\vec{r})$ ; la force de Coriolis est $-2m\vec{\Omega}\wedge\vec{v}$.

En base locale à la latitude $\lambda$ ($\vec{e_z}$ verticale ascendante, $\vec{e_y}$ vers le nord) : $\vec{\Omega} = \Omega(\cos\lambda\,\vec{e_y} + \sin\lambda\,\vec{e_z})$.

Pendule plan : $\vec{a} = \ell(\ddot{\alpha}\vec{e_\alpha} - \dot{\alpha}^2\vec{e_r})$ ; petits angles : $\omega_0 = \sqrt{g/\ell}$, $T_0 = 2\pi\sqrt{\ell/g}$.

### Q1
> [!INDICATION]
> Comparer le majorant $m\Omega^2 R_T$ de la force d'inertie d'entraînement au poids $mg$ : quel est leur rapport numérique ?

> [!INDICATION]
> Quelle est la direction de la force centrifuge par rapport à l'axe des pôles ? Isoler sa composante horizontale pour estimer la déviation du fil à plomb.

#### Solution
Soit $\vec r_G$ la position géocentrique de la masse. On a $\vec{F}_{ie} = -m\vec{\Omega}\wedge(\vec{\Omega}\wedge\vec r_G)$, de norme $\leq m\Omega^2 R_T$. Numériquement :

$$\frac{\Omega^2 R_T}{g} = \frac{(7{,}27\cdot10^{-5})^2 \times 6{,}4\cdot10^{6}}{9{,}81} \approx 3{,}4\cdot10^{-3} \ll 1$$

La force d'entraînement est donc négligeable devant le poids. Dirigée perpendiculairement à l'axe des pôles et vers l'extérieur, elle a pour composante horizontale, en valeur absolue, $m\Omega^2R_T|\cos\lambda\sin\lambda|$. Au premier ordre, le fil à plomb s'écarte de la verticale radiale d'un angle au plus égal à $\Omega^2R_T/(2g)\approx 1{,}7\cdot10^{-3}\ \mathrm{rad}$. La direction radiale varie elle-même d'au plus $\ell/R_T\simeq 10^{-5}$ rad à l'échelle du pendule. On peut donc prendre le poids parallèle à $Oz$.

> [!METHODE]
> Ordre de grandeur systématique en référentiel tournant : comparer $\Omega^2 R$ à $g$ (entraînement) et $\Omega v$ aux accélérations du problème (Coriolis).

### Q2
> [!INDICATION]
> Écrire le PFD dans le référentiel terrestre (Coriolis négligée) : quelles sont les deux forces ? Exprimer l'accélération en coordonnées polaires du plan d'oscillation ($\vec{r} = \ell\vec{e_r}$).

> [!INDICATION]
> Projeter sur $\vec{e_r}$ et $\vec{e_\alpha}$ en exprimant $\vec{e_z}$ dans la base mobile à l'aide de la figure 1(b).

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
En prenant l'origine des cotes au point d'attache, $z=-\ell\cos\alpha=-\ell+\ell\alpha^2/2+O(\ell\alpha^4)$. La vitesse verticale $\dot z=\ell\sin\alpha\,\dot\alpha$ est également du second ordre en amplitude puisque $\alpha$ et $\dot\alpha$ sont du premier ordre. **Le mouvement est horizontal au premier ordre.**

### Q5
> [!INDICATION]
> Calculer $\omega_0$ et $\Omega = 2\pi/T_{\text{jour}}$ ; conclure sur leur rapport.

#### Solution
$$
\begin{aligned}
\omega_0 &= \sqrt{\frac{9{,}81}{67}} \approx 0{,}383\ \mathrm{rad\cdot s^{-1}},\\
\Omega &= \frac{2\pi}{86400} \approx 7{,}27\cdot10^{-5}\ \mathrm{rad\cdot s^{-1}}
\end{aligned}
$$

$$\boxed{\frac{\Omega}{\omega_0} \approx 1{,}9\cdot10^{-4} \ll 1}$$

### Q6
> [!INDICATION]
> Décomposer $\vec{e_3}$ (axe terrestre) dans la base locale : quelles composantes horizontale (nord) et verticale ? Calculer $-2m\vec{\Omega}\wedge\vec{v}$ pour $\vec{v}$ horizontale.

> [!INDICATION]
> Après projection sur le plan horizontal, quelle composante de la rotation terrestre intervient encore dans les équations du mouvement ?

#### Solution
$$\vec{e_3} = \cos\lambda\,\vec{e_y} + \sin\lambda\,\vec{e_z}$$

Pour $\vec{v} = \dot{x}\vec{e_x} + \dot{y}\vec{e_y}$, $-2\vec{\Omega}\wedge\vec{v}$ a pour composantes horizontales $2\Omega\sin\lambda\,\dot{y}\,\vec{e_x} - 2\Omega\sin\lambda\,\dot{x}\,\vec{e_y}$ et pour composante verticale $2\Omega\cos\lambda\,\dot{x}$ (négligée, absorbée par la tension). Avec $\vec{F} = -m\omega_0^2 x\vec{e_x} - m\omega_0^2 y\vec{e_y}$, on obtient (1) avec :

$$\boxed{\tilde{\Omega} = \Omega\sin\lambda \approx 5{,}5\cdot10^{-5}\ \mathrm{rad\cdot s^{-1}}}$$

> [!PIEGE]
> Seule la composante verticale $\Omega\sin\lambda$ de $\vec{\Omega}$ intervient dans les **équations horizontales**. La composante nord contribue à la force verticale.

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
> Deux équations couplées du second ordre en $x, y$ → une équation complexe du second ordre en $u = x+iy$ : la rotation du plan apparaît comme un déphasage $e^{-i\tilde\Omega t}$.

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

**Interprétation** : oscillation rectiligne d'amplitude $|x_0|$ et d'élongation $x_0\cos(\omega_0 t)$ selon une direction faisant l'angle $-\tilde\Omega t$ avec $Ox$ : **le plan d'oscillation tourne à la vitesse $-\tilde\Omega = -\Omega\sin\lambda$** dans le référentiel terrestre (sens horaire vu du dessus dans l'hémisphère nord).

### Q10
> [!INDICATION]
> Calculer l'angle parcouru en une révolution terrestre. Quelle est la plus petite rotation qui ramène un plan vertical sur lui-même ?

#### Solution
$$\psi = -\tilde\Omega \times 86400 = -2\pi\sin\lambda \approx -2\pi\sin 49^\circ \approx \boxed{-272^\circ}$$

Un plan vertical **non orienté** revient sur lui-même dès que $\psi$ est un multiple de $\pi$, soit $2\sin\lambda\in\mathbb Z$. Cela se produit **à l'équateur, aux latitudes $\pm30^\circ$ et aux deux pôles**. Si l'on suit une direction orientée du plan, il faut un multiple de $2\pi$. Il reste alors l'équateur et les pôles.

### Q11
> [!INDICATION]
> La période $T_0 = 2\pi\sqrt{\ell/g}$ ne dépend pas de $m$ : que vaut la rotation par période pour $\ell = 67$ m ? Et pourquoi une masse de 36 kg (amortissement de l'air) ?

#### Solution
La vitesse de précession est indépendante de $\ell$ et de $m$. Un long fil donne une grande excursion horizontale à petit angle et augmente la rotation par oscillation. Pour $\ell=67\ \mathrm m$, celle-ci vaut en valeur absolue $\tilde\Omega T_0\approx9\cdot10^{-4}\ \mathrm{rad}\approx0{,}05^\circ$ à Paris. Une masse élevée réduit l'accélération due à une même force de frottement et permet de suivre la précession plus longtemps.

### Q12
> [!INDICATION]
> La vitesse de rotation du plan donne $\Omega\sin\lambda$ : quelle coordonnée du globe obtient-on ? Quelle coordonnée manque ?

#### Solution
**Non, pas complètement** : on obtient la latitude $|\lambda|$ (et l'hémisphère par le sens de rotation), mais **pas la longitude** — le pendule ne permet pas de se diriger entièrement sur le globe. Le plan initial dépend du lâcher et n'indique aucun cap. Avec le pendule tenu à la main de la figure 2, les mouvements du support masqueraient la précession, de l'ordre de $0{,}003^\circ$ par seconde à Paris.

### Q13
> [!INDICATION]
> Repérer la colatitude du point d'attache. Quel domaine de la sphère faut-il intégrer pour obtenir la calotte qui contient le pôle nord ?

> [!INDICATION]
> Comparer $\chi$ à $\psi$ de Q10 modulo $2\pi$ : quelle relation d'holonomie ?

#### Solution
$\gamma$ est le parallèle de latitude $\lambda$ (cercle de centre sur l'axe des pôles, de rayon $R_T\cos\lambda$), parcouru dans le sens est en 24 h par le point d'attache $R$.

```text
                    nord
                      ↑
                  .---+---.
                .' calotte '.
             γ ( - - -+- - - ● R
                '----→+----' / .
              /       |    /    \
             |        |  /       |
             |        |/  λ      |
             +--------O----------+ équateur
              \       |         /
               '.___  |  ____.'
                    sud
```

La surface entourée est la calotte nord. Sa fraction de la surface terrestre vaut

$$h(\gamma) = \frac{1}{4\pi R_T^2}\int_0^{2\pi}\!\!\int_0^{\pi/2-\lambda} R_T^2\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\phi = \frac{1-\sin\lambda}{2}$$

$$
\boxed{\begin{aligned}
h(\gamma) &= \frac{\chi}{4\pi},\\
\chi &= 2\pi(1-\sin\lambda) \approx 88{,}3^\circ
\end{aligned}}
$$

À Paris, l'angle solide de la calotte vaut environ $1{,}54\ \mathrm{sr}$. Sa valeur numérique donne l'angle de rotation en radians, modulo $2\pi$. En effet, avec le sens de Q10, **$\chi=\psi+2\pi$**, soit $88{,}3^\circ\simeq-271{,}7^\circ+360^\circ$.

#### Compléments de cours — Partie I (référentiel tournant, pendule de Foucault)

**Forces d'inertie.** Dans le référentiel terrestre en rotation uniforme, le PFD s'écrit $m\vec{a}_R = \vec{F} - 2m\vec{\Omega}\wedge\vec{v}_R - m\vec{\Omega}\wedge(\vec{\Omega}\wedge\vec{r})$. L'accélération centrifuge est incluse dans la pesanteur apparente ; la Coriolis ($\propto \Omega v$) dévie les mouvements horizontaux vers la droite dans l'hémisphère nord.

**Pendule de Foucault.** En posant $u = x+iy$, le système couplé se réduit à $\ddot u + 2i\tilde\Omega\dot u + \omega_0^2 u = 0$, de solution $u \approx x_0\cos(\omega_0 t)e^{-i\tilde\Omega t}$ quand $\tilde\Omega \ll \omega_0$ : le plan d'oscillation tourne à $-\Omega\sin\lambda$.

En un jour sidéral, l'angle parcouru est $-2\pi\sin\lambda$, égal (mod $2\pi$) à l'angle solide balayé par le parallèle de latitude $\lambda$ (Q13).

## Partie II — Rotation du plan de polarisation dans une fibre optique

Cette partie établit le guidage dans une fibre à saut d'indice (Q14–Q16), puis l'analogie géométrique : enroulée en hélice, la fibre fait tourner le plan de polarisation d'un angle donné en radians par l'angle solide délimité par le trajet de l'extrémité de $\vec{k}$ (Q17–Q22).

**Rappel de cours** : réfraction (loi de Snell-Descartes), réflexion totale ($\sin i > n_2/n_1$), guidage : $ON = \sin\theta_c = \sqrt{n_1^2-n_2^2}$ ; onde plane dans le cœur : $k = n_1\omega/c = 2\pi n_1/\lambda$.

Sur la sphère des $\vec{k}$, l'aire d'une calotte de colatitude $\theta$ sur une sphère de rayon $k$ vaut $2\pi k^2(1-\cos\theta)$.

### Q14
> [!INDICATION]
> Loi de Snell-Descartes à l'entrée (air d'indice 1) : relier $\theta_{in}$ à l'angle interne $\theta$. Quelle est la condition de réflexion totale à l'interface cœur/gaine (angle d'incidence $\pi/2-\theta$) ?

#### Solution
$\sin\theta_{in} = n_1\sin\theta$ ; réflexion totale si $\cos\theta > n_2/n_1$, soit $\sin\theta_{in} < \sqrt{n_1^2-n_2^2}$ :

$$
\boxed{\begin{aligned}
ON &= \sin\theta_c = \sqrt{n_1^2 - n_2^2},\\
\theta_{in} &< \theta_c
\end{aligned}}
$$

On suppose ici $\sqrt{n_1^2-n_2^2}\leq1$, comme l'exige l'existence de l'angle limite dans l'air. Au-delà, tout rayon d'entrée non rasant satisfait la condition de réflexion totale.

### Q15
> [!INDICATION]
> Suivre le rayon de J à K sur la figure 3. Combien de fois traverse-t-il le diamètre du cœur ? Relier ensuite $|k_y|$ à l'angle d'entrée par la loi de Snell-Descartes.

> [!INDICATION]
> Combiner avec la condition de guidage $\sin\theta_{in,p} < ON$ : combien de valeurs de $p$, et à quelle condition sur $r$ seul $p=0$ convient-il ?

#### Solution
Les points J et K sont tous deux sur la face supérieure. Entre eux, le rayon descend de $2r$ puis remonte de $2r$. La distance transverse cumulée est donc **$\Delta y=4r$**. Notons $\lambda$ la longueur d'onde dans l'air et $\lambda_1=\lambda/n_1$ celle dans le cœur. La quantification et la réfraction donnent

$$
\begin{aligned}
4r\,\frac{2\pi}{\lambda_1}\sin\theta &=2p\pi,\\
\sin\theta_{in,p} &=n_1\sin\theta=\frac{p\lambda}{4r}.
\end{aligned}
$$

En comptant les angles d'entrée positifs ou nuls, on retient les entiers $0\le p<X$ avec $X=4r\,ON/\lambda$. Ils vont de $0$ à $\lceil X\rceil-1$.

$$\boxed{N=\left\lceil\frac{4r\,ON}{n_1\lambda_1}\right\rceil=\left\lceil\frac{4r\,ON}{\lambda}\right\rceil}$$

Le premier mode oblique $p=1$ exige $X>1$. Ainsi, pour $r<r_c$ et même pour $r=r_c$, seul le mode axial est admis, avec

$$\boxed{r_c=\frac{n_1\lambda_1}{4\,ON}=\frac{\lambda}{4\,ON}}$$

> [!PIEGE]
> La borne supérieure est stricte. Par exemple, si $X=2$, seuls les modes $p=0$ et $p=1$ sont admis. Si l'on utilise la longueur d'onde dans le cœur, le facteur $n_1$ intervient lors du passage à l'angle d'entrée.

### Q16
> [!INDICATION]
> Temps de parcours du paquet axial ($\theta_{in}=0$) : $t_0 = n_1\ell/c$. Pour $\theta_{in} = \theta_c$ : quel angle interne $\theta$, quel $\cos\theta$ (en fonction de $n_1, n_2$), et quel chemin total en zigzag ?

> [!INDICATION]
> Quel intervalle entre deux émissions permet de distinguer les bits malgré la différence de temps de parcours ?

#### Solution
L'angle $\theta_c$ demandé en Q16 est pris comme limite géométrique. La condition stricte de Q14 l'exclut des modes de Q15.

Paquet axial : $t_0 = \frac{n_1\ell}{c}$. Paquet limite : $\cos\theta = \sqrt{1-\frac{ON^2}{n_1^2}} = \frac{n_2}{n_1}$, chemin $\ell/\cos\theta$, donc $t_c = \frac{n_1\ell}{c\cos\theta} = \frac{n_1^2\ell}{c\,n_2}$.

$$
\begin{aligned}
\Delta t &= \frac{n_1\ell}{c\,n_2}(n_1-n_2)\\
&= \frac{n_1\ell}{c}\left[\left(1-\frac{ON^2}{n_1^2}\right)^{-1/2}-1\right].
\end{aligned}
$$

Pour $ON\ll n_1$, le développement $(1-x)^{-1/2}\simeq1+x/2$ donne $\Delta t\simeq\ell\,ON^2/(2cn_1)$. Dans ce modèle, pour éviter le recouvrement des bits, il faut les espacer d'au moins $\Delta t$. Le débit maximal vaut donc, avec son approximation à faible ouverture,

$$\boxed{D_{\max}=\frac{1}{\Delta t}\simeq\frac{2cn_1}{\ell\,ON^2}}$$

### Q17
> [!INDICATION]
> Dérouler un tour d'hélice : un triangle rectangle de côtés $p$ (axial) et $2\pi R$ (circonférence). Quelle hypoténuse, et quelle tangente de $\theta$ ?

#### Solution
$$
\boxed{\begin{aligned}
\ell &= \sqrt{p^2 + (2\pi R)^2},\\
\tan\theta &= \frac{2\pi R}{p}
\end{aligned}}
$$

### Q18
> [!INDICATION]
> Dans le cœur, $|\vec{k}| = k$ est-il constant ? $k_z$ est-il constant ? Quelle courbe décrit l'extrémité de $\vec{k}$ sur la sphère de rayon $k$ ?

#### Solution
$|\vec{k}| = n_1\frac{2\pi}{\lambda}$ et $k_z$ sont constants.

L'extrémité de $\vec{k}$ décrit un **cercle de la sphère de rayon $k$ à $k_z$ fixé** (parallèle de colatitude $\theta$), parcouru une fois par tour d'hélice : c'est $\gamma$.

### Q19
> [!INDICATION]
> $\gamma$ est le parallèle de colatitude $\theta$ de la sphère de rayon $k$ (schéma : sphère, axe $Oz$, cercle $\gamma$ au-dessus de l'équateur). Quelle est l'aire de la calotte contenant le pôle nord ?

#### Solution
Sur la sphère de rayon $k$, $\gamma$ est le parallèle de colatitude $\theta$, de cote $k_z=k\cos\theta$ et de rayon $k\sin\theta$. Dans cette coupe méridienne, $k_\perp=\sqrt{k_x^2+k_y^2}$ du côté de P. Le segment pointillé représente la projection du parallèle.

```text
                k_z
                 ↑
              .--+--.
           γ ●···+···● P
            /    |  / \
           |     |θ/   |
           |     |/    |
           +-----O-----+ → k⊥
            \    |    /
             '.__|__.'
```

Comme en Q13, on intègre sur la calotte nord, de colatitude $0\leq u\leq\theta$.

$$S_\gamma=\int_0^{2\pi}\!\!\int_0^\theta k^2\sin u\,\mathrm du\,\mathrm d\phi=\boxed{2\pi k^2(1-\cos\theta)}$$

On obtient $g_\gamma = \frac{S_\gamma}{k^2} = 2\pi(1-\cos\theta)$.

### Q20
> [!INDICATION]
> D'après Q17, quelle combinaison du pas et du rayon fixe l'angle de l'hélice pour un tour ? Comment repérer la direction de la polarisation en sortie ?

> [!INDICATION]
> Les points s'alignent sur une droite passant par l'origine : quelle relation entre $\beta$ et $g_\gamma$, puis entre $\beta$ et $\theta$ ?

#### Solution
Pour un tour, on peut faire varier le rapport $p/R$, donc $\theta$. Si la longueur de fibre enroulée reste fixe, $p$ et $R$ sont liés par Q17. On relève la direction de polarisation avec un analyseur tournant. Sur la figure 5, la droite passe par l'origine et par le point de coordonnées voisines de $(4,4)$. Sa pente vaut donc **$+1$** à la précision des mesures.

$$\boxed{\beta\simeq g_\gamma=2\pi(1-\cos\theta)}$$

Pour $\theta$ petit, $\beta\simeq\pi\theta^2$. La figure donne la rotation suivie continûment. Une mesure isolée de l'axe de polarisation ne donne cet angle que modulo $\pi$.

> [!METHODE]
> Rotation de la polarisation = aire balayée par $\vec{k}$ sur la sphère des ondes, divisée par $k^2$ : même holonomie que le pendule de Foucault (Q13).

### Q21
> [!INDICATION]
> $\gamma$ = équateur signifie $\theta = \pi/2$ : que vaut $g_\gamma$, et $\beta$ modulo $2\pi$ ?

#### Solution
$g_\gamma = 2\pi$, donc $\beta = 2\pi \equiv 0 \pmod{2\pi}$ : **aucune rotation observable du plan de polarisation** (fibre bouclée dans un plan perpendiculaire à l'axe).

### Q22
> [!INDICATION]
> Relire Q13 et Q18–Q20 : mettre en regard trajectoire, aire balayée, holonomie, paramètre de couplage, cas d'annulation.

#### Solution
| Pendule de Foucault (partie I) | Fibre optique (partie II) |
|---|---|
| $\gamma$ = parallèle de latitude $\lambda$ sur la sphère terrestre (point d'attache) | $\gamma$ = parallèle ($k_z$ = cte) sur la sphère de rayon $k$ (extrémité de $\vec{k}$) |
| aire balayée : calotte $2\pi R_T^2(1-\sin\lambda)$ | aire $S_\gamma = 2\pi k^2(1-\cos\theta)$ |
| holonomie : rotation du plan d'oscillation $\psi = -2\pi\sin\lambda$ en 24 h | holonomie : rotation de la polarisation $\beta = S_\gamma/k^2$ |
| couplage : composante verticale $\Omega\sin\lambda$ de $\vec\Omega$ | couplage : angle $\theta$ de l'hélice |
| rotation nulle à l'équateur ($\lambda = 0$) | rotation nulle (mod $2\pi$) pour $\theta = \pi/2$ |

#### Compléments de cours — Partie II (optique guidée, phase de Berry optique)

**Guidage d'une fibre à saut d'indice.** $ON = \sqrt{n_1^2-n_2^2}$ ; la quantification transverse $|k_y|\cdot 4r = 2p\pi$ donne les modes $\sin\theta_{in,p} = p\lambda/(4r)$ ; nombre de modes $N = \lceil 4r\,ON/\lambda\rceil$ ; monomode si $r < \lambda/(4ON)$.

La dispersion modale limite le débit : pour $ON\ll n_1$, $\Delta t \approx \ell\,ON^2/(2cn_1)$, $D_{max} \approx 2cn_1/(\ell\,ON^2)$.

**Holonomie optique.** Si la fibre est enroulée en hélice d'angle $\theta$, l'extrémité de $\vec{k}$ décrit un parallèle de la sphère des ondes ; l'aire balayée est $S_\gamma = 2\pi k^2(1-\cos\theta)$ et le plan de polarisation tourne de $\beta = S_\gamma/k^2$ (phase de Berry pour la lumière, Tomita–Chiao 1986). Cas limite $\theta = \pi/2$ (boucle plane) : $\beta = 2\pi \equiv 0$.

## Partie III — Évolution temporelle en mécanique quantique

Cette partie construit l'approximation adiabatique (Q23–Q30) puis la phase de Berry (Q31–Q35). **Rappel de cours** : équation de Schrödinger $i\hbar\partial_t\psi = \hat{H}(\vec\lambda(t))\psi$ ; base orthonormée des états stationnaires $\phi_n$ ; règle de la chaîne $\frac{d\phi_n}{dt} = \dot{\vec\lambda}\cdot\vec\nabla_\lambda\phi_n$ ; produit scalaire $\langle u|v\rangle=\int_0^L u^*(x)v(x)\,\mathrm dx$ et orthonormalité $\langle\phi_m|\phi_n\rangle = \delta_{mn}$ ; $\langle\phi|\partial_i\phi\rangle$ imaginaire pur (dérivée de la norme 1).

### Q23
> [!INDICATION]
> $\vec\lambda$ = cste : que devient $\partial_t\phi_n$ ? Projeter $i\hbar\partial_t\psi = \sum c_n E_n\phi_n$ sur $\phi_p$ et utiliser l'orthonormalité.

#### Solution
Les $\phi_n$ sont fixes. On multiplie par $\phi_p^*$ puis on intègre sur $[0,L]$. Par orthonormalité, seul le terme d'indice $p$ subsiste dans chaque somme.

$i\hbar\sum\dot c_n\phi_n = \sum c_n E_n\phi_n$, donc $i\hbar\dot c_p = E_p c_p$ :

$$
\boxed{\begin{aligned}
c_p(t) &= c_p(0)e^{-iE_p t/\hbar},\\
\psi(x,t) &= \sum_n c_n(0)e^{-iE_n t/\hbar}\phi_n(x;\vec\lambda)
\end{aligned}}
$$

### Q24
> [!INDICATION]
> Si $c_n(0) = \delta_{np}$, que vaut $|\psi(x,t)|^2$ ?

#### Solution
$\psi = e^{-iE_p t/\hbar}\phi_p$, donc $|\psi|^2 = |\phi_p|^2$ **indépendante du temps** : état stationnaire, densité de probabilité constante.

### Q25
> [!INDICATION]
> Dériver $\psi = \sum c_n\phi_n$ avec la règle de la chaîne : quel terme supplémentaire apparaît dans $i\hbar\partial_t\psi$ ? Projeter sur $\phi_p$.

#### Solution
$i\hbar\partial_t\psi = i\hbar\sum_n\left(\dot c_n\phi_n + c_n\dot{\vec\lambda}\cdot\vec\nabla_\lambda\phi_n\right)$. Projection sur $\phi_p$ :

$$i\hbar\dot c_p = E_p c_p - \hbar\sum_n\alpha_{pn}c_n$$

$$\boxed{\alpha_{pn}(t) = i\,\dot{\vec\lambda}\cdot\langle\phi_p|\vec\nabla_\lambda\phi_n\rangle}$$

### Q26
> [!INDICATION]
> Si $\vec\lambda$ = cste, reprendre Q23 et annuler l'exponentielle dynamique dans $d_n$.

#### Solution
$c_n = c_n(0)e^{-iE_n t/\hbar}$, donc $d_n(t) = c_n(0)$ : **indépendant du temps**.

### Q27
> [!INDICATION]
> Substituer $c_n = d_n e^{-\frac{i}{\hbar}\int E_n}$ dans (6) ; faire apparaître $\omega_{pn} = (E_p-E_n)/\hbar$ dans l'exponentielle.

#### Solution
Posons $\Theta_n(t)=\hbar^{-1}\int_0^t E_n(\vec\lambda(t'))\,\mathrm dt'$. La dérivée du produit $d_p=c_p e^{i\Theta_p}$ donne

$$\dot d_p=e^{i\Theta_p}\left(\dot c_p+\frac{iE_p}{\hbar}c_p\right).$$

Le terme en $E_p$ s'annule grâce à (6). En remplaçant $c_n$ par $d_n e^{-i\Theta_n}$, il reste la différence de phases $\Theta_p-\Theta_n=\int_0^t\omega_{pn}(t')\,\mathrm dt'$ avec $\omega_{pn}=(E_p-E_n)/\hbar$.

$$\boxed{\dot d_p = i\sum_n \alpha_{pn}d_n\exp\left(i\int_0^t\omega_{pn}(t')\,\mathrm{d}t'\right)}$$

### Q28
> [!INDICATION]
> Pour $p \neq \ell$, garder le premier ordre non nul dans la somme sur $n$ (les $d_n$ valent $\delta_{n\ell}$ à l'ordre 0, $d_\ell \approx 1$).

#### Solution
Les exponentielles de phase sont de module un, donc $|d_n|=|c_n|$. D'après (7), on néglige les termes $n\ne\ell$ dans Q27. En suivant l'approximation supplémentaire de l'énoncé, on remplace $d_\ell(t)$ par $d_\ell(0)=1$. Pour $p\ne\ell$, au premier ordre non nul,

$$\boxed{\dot d_p = i\,\alpha_{p\ell}(t)\exp\left(i\int_0^t\omega_{p\ell}(t')\,\mathrm{d}t'\right)}$$

### Q29
> [!INDICATION]
> $\alpha_{p\ell}$ et $\omega_{p\ell}$ constants : intégrer directement entre 0 et $t$.

#### Solution
Comme $p\ne\ell$, $d_p(0)=0$. Si $\alpha_{p\ell}$ et $\omega_{p\ell}$ sont constants et $\omega_{p\ell}\ne0$, l'intégration de (8) donne

$$
\boxed{\begin{aligned}
d_p(t) &= \frac{\alpha_{p\ell}}{\omega_{p\ell}}\left(e^{i\omega_{p\ell}t}-1\right),\\
|d_p| &\leq \frac{2|\alpha_{p\ell}|}{|\omega_{p\ell}|}
\end{aligned}}
$$

Si $\omega_{p\ell}=0$, (8) donne directement $d_p(t)=i\alpha_{p\ell}t$.

### Q30
> [!INDICATION]
> Utiliser la majoration de Q29 et exprimer le rapport sans dimension à l'aide de l'écart d'énergie. Pour des paramètres variables, intégrer (8) par parties en dérivant l'exponentielle.

#### Solution
Puisque $|c_p|=|d_p|$, la borne de Q29 conduit, pour chaque $p\ne\ell$, au critère local

$$\boxed{\frac{|\alpha_{p\ell}|}{|\omega_{p\ell}|} = \frac{\hbar\,|\dot{\vec{\lambda}}\cdot\langle\phi_p|\vec{\nabla}_{\!\lambda}\phi_\ell\rangle|}{|E_p - E_\ell|} \ll 1}$$

Pour des coefficients variables, posons $a=\alpha_{p\ell}/\omega_{p\ell}$ et $\Theta(t)=\int_0^t\omega_{p\ell}(t')\,\mathrm dt'$. Au premier ordre, (8) s'écrit $\dot d_p=a\,\frac{\mathrm d}{\mathrm dt}e^{i\Theta}$. Une intégration par parties donne, pour $0\le t\le T$,

$$
\begin{aligned}
d_p(t)&=[a e^{i\Theta}]_0^t-\int_0^t\dot a(t')e^{i\Theta(t')}\,\mathrm dt',\\
|c_p(t)|&\le 2\max_{[0,T]}|a|+\int_0^T|\dot a(t')|\,\mathrm dt'.
\end{aligned}
$$

Il suffit à cet ordre que ce majorant soit très petit devant $1$ pour tout $p\ne\ell$. C'est le cas si l'on parcourt assez lentement un trajet fixé $\vec\lambda(t)=\vec\Lambda(t/T)$, avec des états et énergies propres réguliers et des écarts d'énergie minorés en valeur absolue par une constante positive.

En effet, $a(t)=b(t/T)/T$ avec $b$ et sa dérivée bornés indépendamment de $T$, donc les deux termes du majorant décroissent en $1/T$.

### Q31
> [!INDICATION]
> Dans (6) avec $p = \ell$, ne garder que le terme $n = \ell$ (adiabatique) : quelle équation pour $c_\ell$ ? Définir $\vec A_\ell$ pour obtenir (10).

> [!INDICATION]
> Dériver la condition de normalisation par rapport à $\lambda_i$. Que sait-on alors de la partie réelle de $\langle\phi_\ell|\partial_i\phi_\ell\rangle$ ?

#### Solution
En négligeant les termes $n\ne\ell$ dans (6), on trouve

$$
\begin{aligned}
i\hbar\dot c_\ell&=(E_\ell-\hbar\alpha_{\ell\ell})c_\ell\\
&=(E_\ell-\dot{\vec\lambda}\cdot\vec A_\ell)c_\ell.
\end{aligned}
$$

D'après Q25, $\vec A_\ell = i\hbar\langle\phi_\ell|\vec\nabla_\lambda\phi_\ell\rangle$, de composantes $A_{\ell,i} = i\hbar\langle\phi_\ell|\partial_i\phi_\ell\rangle$. En dérivant la normalisation par rapport à $\lambda_i$, on obtient

$$0=\partial_i\langle\phi_\ell|\phi_\ell\rangle=2\mathrm{Re}\langle\phi_\ell|\partial_i\phi_\ell\rangle.$$

Le produit scalaire est donc imaginaire pur. Le facteur $i\hbar$ assure que **les composantes de $\vec A_\ell$ sont réelles**.

### Q32
> [!INDICATION]
> Poser $c_\ell = e^{i\Phi_\ell(t)}$ dans (10) : quelle équation scalaire pour $\dot\Phi_\ell$ ? Identifier les deux intégrales de (11) et réécrire la seconde comme une intégrale curviligne sur $\gamma$ (équation (12)).

#### Solution
On prend $\Phi_\ell(0)=0$ puisque $c_\ell(0)=1$. En substituant $c_\ell=e^{i\Phi_\ell}$ dans (10), on trouve $-\hbar\dot\Phi_\ell = E_\ell - \dot{\vec\lambda}\cdot\vec A_\ell$, donc :

$$\boxed{\Phi_\ell(t) = \underbrace{-\frac{1}{\hbar}\int_0^t E_\ell\,\mathrm{d}t'}_{\Phi_{dyn}} + \underbrace{\frac{1}{\hbar}\int_0^t\vec A_\ell\cdot\dot{\vec\lambda}\,\mathrm{d}t'}_{\Phi_{geom} = \frac{1}{\hbar}\int_\gamma\vec A_\ell\cdot\mathrm{d}\vec\lambda}}$$

### Q33
> [!INDICATION]
> $|\psi|^2$ pour un état propre : la phase de $c_\ell$ intervient-elle ? Pour la superposition (13), développer $|\psi|^2$ : quel terme dépend de la différence des phases ?

#### Solution
État propre : $|\psi|^2 = |c_\ell|^2|\phi_\ell|^2 = |\phi_\ell|^2$ — **la phase géométrique n'a aucun effet** sur la densité de probabilité. Superposition (13) : $|\psi|^2 = \frac12(|\phi_\ell|^2+|\phi_{\ell'}|^2) + \mathrm{Re}[\phi_\ell^*\phi_{\ell'}e^{i(\Phi_{\ell'}-\Phi_\ell)}]$ : le terme d'interférence dépend de la différence des phases géométriques — **une phase géométrique relative peut déplacer les interférences** là où les deux états se recouvrent.

### Q34
> [!INDICATION]
> $m = 3$ et $\gamma$ fermée : appliquer le théorème de Stokes à $\oint_\gamma\vec A_\ell\cdot\mathrm{d}\vec\lambda$.

#### Solution
Soit $S$ une surface orientée de bord $\gamma$ dans l'espace des paramètres de dimension trois. Si $\vec A_\ell$ est régulière sur $S$, le théorème de Stokes donne

$$
\boxed{\begin{aligned}
\Phi_{geom} &= \frac{1}{\hbar}\oint_\gamma\vec A_\ell\cdot\mathrm{d}\vec\lambda = \frac{1}{\hbar}\int_S\vec B_\ell\cdot\mathrm{d}\vec S,\\
\vec B_\ell &= \vec{\mathrm{rot}}\,\vec A_\ell
\end{aligned}}
$$

### Q35
> [!INDICATION]
> Relier la rotation terrestre à la précession et l'évolution des paramètres à la phase de Berry. Quelles contributions dépendent du chemin suivi ?

#### Solution
| Pendule de Foucault (partie I) | Phase de Berry (partie III) |
|---|---|
| paramètre : position sur la sphère terrestre | paramètres $\vec\lambda \in \mathbb{R}^m$ |
| chemin fermé $\gamma$ = parallèle parcouru en 24 h | boucle fermée $\gamma$ dans l'espace des paramètres |
| Pour un déplacement en longitude $\mathrm d\phi=\Omega\,\mathrm dt$, $\mathrm d\psi=-\sin\lambda\,\mathrm d\phi$ | $\mathrm d\Phi_{geom}=\vec A_\ell\cdot\mathrm d\vec\lambda/\hbar$ |
| Après un tour, $\psi\equiv\chi\pmod{2\pi}$, où $\chi$ est l'angle solide de la calotte | Après un cycle, $\Phi_{geom}=\hbar^{-1}\int_S\vec B_\ell\cdot\mathrm d\vec S$ sous les hypothèses de Q34 |
| La rotation du plan se mesure par rapport à la base locale | Une phase relative se mesure par interférence entre deux états |

#### Compléments de cours — Partie III (adiabatique, phase de Berry)

**Approximation adiabatique.** Dans les conditions de Q30, le système initialement dans $\phi_\ell$ suit cet état propre instantané à une phase près : $c_\ell(t) = e^{i\Phi_{dyn}+i\Phi_{geom}}$, avec $\Phi_{dyn} = -\frac1\hbar\int E_\ell\mathrm{d}t$ (phase dynamique) et $\Phi_{geom} = \frac1\hbar\int_\gamma\vec A_\ell\cdot\mathrm{d}\vec\lambda$ (phase de Berry, $\vec A_\ell = i\hbar\langle\phi_\ell|\vec\nabla_\lambda\phi_\ell\rangle$ connexion de Berry, réelle).

Sous les hypothèses de Q34, $\Phi_{geom} = \frac1\hbar\int\vec B_\ell\cdot\mathrm{d}\vec S$ (courbure de Berry $\vec B_\ell = \mathrm{rot}\,\vec A_\ell$). La phase de Berry n'affecte pas $|\psi|^2$ d'un état propre, mais les interférences d'une superposition — c'est l'analogue quantique de la rotation du plan du pendule de Foucault.

## Partie IV — Monopole magnétique

Cette partie montre qu'le flux d'un champ radial en $1/r^2$ à travers une sphère centrée en $O$ contredit la loi globale de Maxwell, qu'aucun potentiel vecteur global n'existe, et construit deux jauges locales Nord/Sud recollées sur l'équateur (Q36–Q40). **Rappel de cours** : $\mathrm{div}\,\vec B = 0$ (Maxwell) ; théorème d'Ostrogradsky ; $\mathrm{div}\,\mathrm{rot} = 0$ ; théorème de Stokes ; en coordonnées sphériques, pour $\vec A = A_\phi(r,\theta)\vec e_\phi$ : $(\mathrm{rot}\,\vec A)_r = \frac{1}{r\sin\theta}\partial_\theta(\sin\theta A_\phi)$.

### Q36
> [!INDICATION]
> Décrire les lignes de champ (direction, norme). Calculer le flux de $\vec B_{mono}$ à travers $S_r$ ; que donnerait $\mathrm{div}\,\vec B = 0$ + Ostrogradsky ?

#### Solution
Les lignes de champ sont radiales. Dans toute coupe par $O$, les flèches sont sortantes pour $q_m>0$ (schéma) et entrantes pour $q_m<0$.

```text
          ↑
      ↖   │   ↗
        \ │ /
    ←──── O ────→
        / │ \
      ↙   │   ↘
          ↓
```

La norme vaut $\mu_0|q_m|/(4\pi r^2)$. Sur la sphère $S_r$ orientée vers l'extérieur, le champ a une composante normale constante.

$$\oint_{S_r} \vec{B}_{mono}\cdot\mathrm{d}\vec{S} = \frac{\mu_0 q_m}{4\pi r^2}\times 4\pi r^2 = \mu_0 q_m \neq 0$$

Pour $r>0$, $\mathrm{div}\,\vec B_{mono}=r^{-2}\partial_r(r^2 B_r)=0$. Le champ est singulier en $O$. Le flux non nul à travers une sphère entourant ce point **contredit la loi globale de Maxwell**, qui impose un flux magnétique nul à travers toute surface fermée.

### Q37
> [!INDICATION]
> Si $\vec B = \mathrm{rot}\,\vec A$ partout, que vaut $\oint_{S_r}\vec B\cdot\mathrm{d}\vec S$ (Ostrogradsky + $\mathrm{div}\,\mathrm{rot}=0$) ? Conclure.

#### Solution
Pour un potentiel régulier dans toute la boule $V_r$, le théorème d'Ostrogradski et l'identité du formulaire donnent

$$
\begin{aligned}
\oint_{S_r}\vec{B}_{mono}\cdot\mathrm{d}\vec{S} &= \oint_{S_r}\vec{\mathrm{rot}}\,\vec{A}\cdot\mathrm{d}\vec{S}\\
&= \int_{V_r}\mathrm{div}(\vec{\mathrm{rot}}\,\vec{A})\,\mathrm{d}V = 0
\end{aligned}
$$

Ce flux contredit Q36. **Il n'existe donc pas de potentiel vecteur global.** La contradiction subsiste si l'on suppose seulement que le potentiel est régulier sur toute la sphère. Par Stokes sur les deux hémisphères, les circulations de ce potentiel le long de l'équateur s'annuleraient, les orientations étant opposées.

### Q38
> [!INDICATION]
> Calculer $\mathrm{rot}\,\vec A_N$ avec la formule sphérique ci-dessus : que vaut $\partial_\theta(\sin\theta A_\phi)$ ? Où $\vec A_N$ (resp. $\vec A_S$) est-il singulier ?

#### Solution
$\sin\theta A_\phi = \frac{\mu_0 q_m}{4\pi}\frac{1-\cos\theta}{r}$, de dérivée $\frac{\mu_0 q_m}{4\pi}\frac{\sin\theta}{r}$, donc $(\mathrm{rot}\,\vec A_N)_r = \frac{\mu_0 q_m}{4\pi r^2}$. La dérivée de $-1-\cos\theta$ est aussi $\sin\theta$, donc la composante radiale est la même pour $\vec A_S$.

Pour les deux potentiels, la composante polaire du rotationnel est $-r^{-1}\partial_r(r A_\phi)=0$ et sa composante azimutale est nulle car $A_r=A_\theta=0$. **Les deux champs vérifient (15)** sur leurs domaines respectifs.

Pour étudier les pôles, on utilise

$$
\begin{aligned}
\frac{1-\cos\theta}{\sin\theta}&=\tan(\theta/2),\\
\frac{-1-\cos\theta}{\sin\theta}&=-\cot(\theta/2).
\end{aligned}
$$

Ainsi $\vec A_N$ se prolonge par zéro au nord et diverge au sud. Inversement, $\vec A_S$ se prolonge par zéro au sud et diverge au nord. Ces prolongements sont réguliers, car $\sin\theta\,\vec e_\phi=(-y,x,0)/r$ et l'on peut réécrire les deux facteurs sous les formes $\sin\theta/(1+\cos\theta)$ et $-\sin\theta/(1-\cos\theta)$.

**Sur $S_r$, seul le pôle sud est exclu pour $\vec A_N$, seul le pôle nord pour $\vec A_S$.**

### Q39
> [!INDICATION]
> Découper $S_r$ en calottes nord et sud de frontière l'équateur ; appliquer Stokes à chaque morceau avec $\vec A_N$ (nord) et $\vec A_S$ (sud) ; quelles orientations sur l'équateur ?

#### Solution
On sépare la sphère en deux hémisphères $S_N$ et $S_S$, chacun muni du potentiel régulier correspondant. Avec la normale sortante, le bord de $S_N$ est parcouru dans le sens des $\phi$ croissants et celui de $S_S$ dans le sens opposé. En orientant les deux intégrales selon $\vec e_\phi$, Stokes donne

$$
\begin{aligned}
\oint_{S_r}\vec B_{mono}\cdot\mathrm{d}\vec S
&=\int_{S_N}\vec{\mathrm{rot}}\,\vec A_N\cdot\mathrm{d}\vec S + \int_{S_S}\vec{\mathrm{rot}}\,\vec A_S\cdot\mathrm{d}\vec S\\
&=\oint_{\text{équateur}}\vec A_N\cdot\mathrm{d}\vec\ell - \oint_{\text{équateur}}\vec A_S\cdot\mathrm{d}\vec\ell .
\end{aligned}
$$

**Le flux s'écrit comme la différence de deux intégrales le long de l'équateur.**

### Q40
> [!INDICATION]
> Calculer $\vec A_N - \vec A_S$ (les $-\cos\theta$ se compensent) ; évaluer sur l'équateur ($\theta = \pi/2$) et intégrer sur le cercle de rayon $r$. Retrouver Q36.

#### Solution
$$
\begin{aligned}
\vec A_N - \vec A_S &= \frac{\mu_0 q_m}{2\pi r\sin\theta}\vec e_\phi,\\
\oint_{\text{équateur}}(\vec A_N-\vec A_S)\cdot\mathrm{d}\vec\ell &= \frac{\mu_0 q_m}{2\pi r}\times 2\pi r = \boxed{\mu_0 q_m}
\end{aligned}
$$

On retrouve le flux de Q36 : la description à deux jauges est **cohérente**. La différence des potentiels permet de calculer le flux sur la sphère entière par une circulation sur l'équateur.

#### Compléments de cours — Partie IV (monopole de Dirac)

Un monopole magnétique $q_m$ au centre crée $\vec B = \frac{\mu_0 q_m}{4\pi r^2}\vec e_r$, de flux total $\mu_0 q_m$ à travers toute sphère centrée : incompatible avec $\mathrm{div}\,\vec B = 0$ et avec un $\vec A$ global.

Deux jauges $\vec A_N = \frac{\mu_0 q_m}{4\pi}\frac{1-\cos\theta}{r\sin\theta}\vec e_\phi$ (régulière au nord) et $\vec A_S = \frac{\mu_0 q_m}{4\pi}\frac{-1-\cos\theta}{r\sin\theta}\vec e_\phi$ (régulière au sud) engendrent chacune $\vec B$ hors d'une corde de Dirac ; la circulation de leur différence sur l'équateur vaut exactement le flux $\mu_0 q_m$.

## Partie V — Ondes dans l'atmosphère terrestre

Cette partie établit les équations en couche mince avec Coriolis (Q41–Q45), les ondes linéaires (Q46–Q52), puis l'analogie topologique avec le monopole via la sphère des paramètres $(k_x, k_y, f')$ et le nombre de Chern (Q53–Q59). **Rappel de cours** : équation d'Euler en référentiel tournant ; $\vec f_{ic} = -2\rho\vec\Omega\wedge\vec v$ ; couche mince : $p = \rho g(h-z)$ ; bilan de masse $\partial_t h + \mathrm{div}(h\vec v) = 0$ ; linéarisation ; ondes planes $e^{i(\vec k\cdot\vec r-\omega t)}$ ; déterminant 3×3 ; coordonnées sphériques et rotationnel en sphériques.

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
> La condition $p = 0$ à la surface $z = h$ permet de déterminer $p_2$ : quelle pression hydrostatique en déduit-on ? Projeter (17) horizontalement et diviser par $\rho$ : quel $f$ fait apparaître $\vec f\wedge\vec v$ dans (18) ?

#### Solution
$p_2 = \rho g h$, donc $p = \rho g(h-z)$. Projection horizontale : $\rho(\partial_t\vec v + (\vec v\cdot\mathrm{grad})\vec v) = -\rho g\,\mathrm{grad}\,h - \rho f\vec e_z\wedge\vec v$ avec :

$$
\boxed{\begin{aligned}
f &= 2\Omega\sin\lambda,\\
\partial_t\vec v + (\vec v\cdot\mathrm{grad})\vec v + \vec f\wedge\vec v &= -g\,\mathrm{grad}\,h
\end{aligned}}
$$

### Q44
> [!INDICATION]
> Sur une tranche de largeur unité, quelle section le fluide traverse-t-il à chaque extrémité ? Relier la différence des débits de masse à la variation de masse de la tranche.

#### Solution
Vecteur densité de courant de masse : $\vec{j} = \rho\vec{v} = \rho v\,\vec{e_x}$. Bilan local de masse par unité de largeur sur la tranche $[x, x+\mathrm{d}x]$ de hauteur $h(x)$ ($\rho$ constante) :

$$\rho\partial_t h\,\mathrm{d}x = \rho h(x)v(x) - \rho h(x+\mathrm{d}x)v(x+\mathrm{d}x)$$

$$\boxed{\frac{\partial h}{\partial t} + \frac{\partial(hv)}{\partial x} = 0}$$

### Q45
> [!INDICATION]
> Généraliser en 2D : quel vecteur $\vec J$ en fonction de $h$ et $\vec v$ ?

#### Solution
$$
\boxed{\begin{aligned}
\vec J &= h\vec v,\\
\frac{\partial h}{\partial t} + \mathrm{div}\,\vec J &= 0
\end{aligned}}
$$

### Q46
> [!INDICATION]
> Linéariser (18)–(19) autour de $h = H + \eta$, $|\eta| \ll H$, $v$ petit : quels termes sont négligeables ?

#### Solution
Au premier ordre, on néglige les termes quadratiques $(\vec v\cdot\vec\nabla)\vec v$ et $\mathrm{div}(\eta\vec v)$. Comme $H$ est uniforme et constant, (18) et (19) deviennent

$$
\boxed{\begin{aligned}
\partial_t\vec v+f\vec e_z\wedge\vec v&=-g\,\mathrm{grad}\,\eta,\\
\partial_t\eta+H\,\mathrm{div}\,\vec v&=0.
\end{aligned}}
$$

### Q47
> [!INDICATION]
> Sans Coriolis : prendre la divergence de la première équation et éliminer $\mathrm{div}\,\vec v$ avec la seconde. Quelle équation pour $\eta$, et quelle célérité $c$ ?

#### Solution
$\partial_t(\mathrm{div}\,\vec v) = -g\Delta\eta$ et $\mathrm{div}\,\vec v = -H^{-1}\partial_t\eta$ donnent :

$$
\boxed{\begin{aligned}
\partial_t^2\eta &= c^2\Delta\eta,\\
c &= \sqrt{gH}
\end{aligned}}
$$

équation de d'Alembert (ondes de gravité en couche mince).

### Q48
> [!INDICATION]
> Onde plane $\eta \propto e^{i(kx-\omega t)}$ : quelle relation $\omega(k)$ ? Le milieu est-il dispersif ? Que dire de la propagation d'une perturbation ?

#### Solution
La substitution dans l'équation de d'Alembert donne $-\omega^2=-c^2 k^2$ avec $k=\|\vec k\|$.

$$\boxed{\omega(k) = \pm c\,k}$$

Pour $k=\|\vec k\|\geq0$, les branches sont deux demi-droites issues de l'origine, de pentes $+c$ et $-c$.

```text
       ω
       ↑       /  +ck
       |     /
       |   /
       | /
       O────────────→ k
         \
           \
             \
               \  −ck
```

Sur chaque branche, $\omega/k=\mathrm d\omega/\mathrm dk=\pm c$ pour $k>0$. Le milieu est **non dispersif**. Un paquet d'ondes planes se propageant dans une même direction conserve son profil à la célérité $c$.

### Q49
> [!INDICATION]
> Substituer $\eta = H\tilde\eta$, $\vec v = c\vec{\tilde v}$, $f = c f'$ dans les équations de Q46 : quelles équations pour $\tilde\eta$, $\vec{\tilde v}$ ?

#### Solution
On divise l'équation du mouvement par $c$ et celle de conservation par $H$. Comme $gH=c^2$ et $f=cf'$, on obtient

$$
\boxed{\begin{aligned}
\partial_t\vec{\tilde v} + c f'\vec e_z\wedge\vec{\tilde v} &= -c\,\mathrm{grad}\,\tilde\eta,\\
\partial_t\tilde\eta + c\,\mathrm{div}\,\vec{\tilde v} &= 0.
\end{aligned}}
$$

### Q50
> [!INDICATION]
> Insérer la forme d'onde plane dans les équations de Q49 : écrire les trois équations scalaires reliant $\tilde\eta_0, \tilde v_{x,0}, \tilde v_{y,0}$ à $\omega$, puis identifier la matrice $M$.

#### Solution
Les dérivées $\partial_t$, $\partial_x$, $\partial_y$ correspondent aux facteurs $-i\omega$, $ik_x$, $ik_y$. On trouve

$$
\begin{aligned}
\omega\tilde\eta_0 &= c(k_x\tilde v_{x,0}+k_y\tilde v_{y,0}),\\
\omega\tilde v_{x,0} &= c k_x\tilde\eta_0+i c f'\tilde v_{y,0},\\
\omega\tilde v_{y,0} &= c k_y\tilde\eta_0-i c f'\tilde v_{x,0}.
\end{aligned}
$$

C'est le système (20), avec

$$\boxed{M(k_x,k_y,f') = c\begin{pmatrix}0 & k_x & k_y\\ k_x & 0 & i f'\\ k_y & -i f' & 0\end{pmatrix}}$$

### Q51
> [!INDICATION]
> Calculer $\det(M - \omega I) = 0$ (développement par ligne, cf. formulaire) : quelles trois valeurs propres $\omega_j$ en fonction de $K = \sqrt{k^2+(f')^2}$ ?

#### Solution
Pour obtenir une solution non nulle, il faut $\det(M-\omega I)=0$. En posant $\lambda=\omega/c$ dans ce calcul et en développant selon la première ligne, on obtient

$$
\begin{aligned}
\det(M/c-\lambda I)
&=-\lambda(\lambda^2-(f')^2)+k_x(\lambda k_x+i f' k_y)+k_y(\lambda k_y-i f'k_x)\\
&=-\lambda\left(\lambda^2-k_x^2-k_y^2-(f')^2\right).
\end{aligned}
$$

Les termes imaginaires se compensent. Les trois racines donnent

$$
\boxed{\begin{aligned}
\omega_1 &= -cK,\\
\omega_2 &= 0,\\
\omega_3 &= +cK,\\
K &= \sqrt{k_x^2+k_y^2+(f')^2}
\end{aligned}}
$$

L'ordre est strict pour $K>0$. À l'origine $k_x=k_y=f'=0$, les trois pulsations s'annulent.

### Q52
> [!INDICATION]
> Pour $f'\ne0$, déterminer les ordonnées et les tangentes à $k=0$, puis les asymptotes. Que devient le spectre quand $f'$ s'annule ?

#### Solution
Pour $f\ne0$, les branches $\omega_{1,3}=\mp\sqrt{f^2+c^2k^2}$ ont une tangente horizontale à $k=0$ et pour asymptotes $\omega=\mp ck$. Leur minimum de $|\omega|$ vaut $c|f'|=|f|$.

La branche $\omega_2=0$ est confondue avec l'axe des abscisses.

```text
         ω
         ↑                       ╱  ω₃
         │                   ___╱
         │              ____╱
     |f| ├─────────────╯
         │
       0 ├─────────────────────────→ k   (ω₂ = 0)
         │
    −|f| ├─────────────╮
         │              ‾‾‾‾╲
         │                   ‾‾‾╲
         │                       ╲  ω₁
```

Les deux branches propagatives sont dispersives. Aucune pulsation ne vérifie $0<|\omega|<|f|$. Quand $f=0$, elles redeviennent les demi-droites de Q48.

**La branche stationnaire existe aussi sans Coriolis.** Pour $k>0$ et $f=0$, le système de Q50 admet à $\omega=0$ une vitesse transverse non nulle avec $\vec k\cdot\vec{\tilde v}_0=0$ et $\tilde\eta_0=0$. L'équation de Q48, qui porte sur la hauteur seule, ne détecte pas ce mode.

> [!PIEGE]
> Ne pas oublier la branche $\omega = 0$ : le polynôme caractéristique est de degré trois, y compris lorsque les racines se confondent.

### Q53
> [!INDICATION]
> Projeter le point de la sphère sur le plan $(k_x,k_y)$. Dans quels plans lit-on chacun des deux angles de (22) ?

#### Solution
À $K>0$ fixé, soit $H$ le projeté orthogonal de $P$ sur le plan $(k_x,k_y)$. On a $OP=K$ et $OH=k$.

L'angle $\theta$ se mesure de l'axe $+f'$ vers $OP$, et $\phi$ de l'axe $+k_x$ vers $OH$, dans le sens direct.

```text
      Coupe méridienne             Vue du dessus
              f′                         k_y
              ↑                          ↑
           .--+--.                       │      H
         .'   │   ● P                    │     ●
        /     │θ /│  \                   │   /
       |      │ / │   |                  │ / φ
       +──────O───H───+ → k              O──────────→ k_x
        \     │      /
         '.___│___.'
```

$P = (K\sin\theta\cos\phi,\ K\sin\theta\sin\phi,\ K\cos\theta)$ dans le repère $(k_x, k_y, f')$, avec $\cos\theta = f'/K$, $\sin\theta = k/K$.

Pour $k>0$, on a $\cos\phi = k_x/k$, $\sin\phi = k_y/k$ — c'est exactement (22).

### Q54
> [!INDICATION]
> Où $\sin\theta = 0$ sur $S_K$ ? Pourquoi $\tilde\Psi_3$ (qui dépend de $\phi$) n'y est-il pas unique ? Calculer $\tilde\Psi_3$ au pôle nord et multiplier par $e^{-i\phi}$.

#### Solution
Dans Q54, le $k_z$ du sujet désigne la troisième coordonnée $f'$. Hors des pôles, $k>0$ fixe sans ambiguïté $\cos\phi=k_x/k$ et $\sin\phi=k_y/k$ pour chaque point. L'expression (21) est donc unique.

Aux pôles, $k=0$ et les limites de (21) dépendent du méridien choisi. Pour $\phi$ fixé,

$$
\begin{aligned}
\lim_{\theta\to0}\tilde\Psi_3&=\frac{e^{i\phi}}{\sqrt2}(0,1,-i)^T,\\
\lim_{\theta\to\pi}\tilde\Psi_3&=\frac{e^{-i\phi}}{\sqrt2}(0,1,i)^T.
\end{aligned}
$$

Au nord, le facteur $e^{-i\phi}$ élimine la phase dépendant du méridien. Les termes restants en $\sin\theta$ et $1-\cos\theta$ tendent vers zéro uniformément en $\phi$.

$$\boxed{\Psi_N = e^{-i\phi}\tilde\Psi_3 \to \frac{1}{\sqrt2}\begin{pmatrix}0\\1\\-i\end{pmatrix} \quad \text{valeur unique}}$$

### Q55
> [!INDICATION]
> Quel facteur de phase compense la dépendance en $\phi$ de la seconde limite de Q54 ?

#### Solution
Au sud, la limite trouvée en Q54 contient la phase $e^{-i\phi}$. On la compense par le facteur inverse pour obtenir une limite indépendante du méridien.

$$\boxed{\Psi_S = e^{+i\phi}\tilde{\Psi}_3 \xrightarrow{\theta\to\pi} \frac{1}{\sqrt{2}}\begin{pmatrix}0\\1\\+i\end{pmatrix}}$$

### Q56
> [!INDICATION]
> Dériver les produits $e^{\mp i\phi}\tilde\Psi_3$ et utiliser la normalisation de (21). Quel terme commun disparaît dans la différence des deux connexions ?

#### Solution
Posons $u=(\cos\phi,\sin\phi)$ et $v=(-\sin\phi,\cos\phi)$. Ces vecteurs orthonormés vérifient $\partial_\phi u=v$ et $\partial_\phi v=-u$. Les deux dernières composantes de (21) forment le vecteur $(u-i\cos\theta\,v)/\sqrt2$. Ainsi

$$
\begin{aligned}
\tilde\Psi_3^*\cdot\tilde\Psi_3&=\tfrac12(\sin^2\theta+1+\cos^2\theta)=1,\\
\tilde\Psi_3^*\cdot\partial_\phi\tilde\Psi_3
&=\tfrac12(u+i\cos\theta\,v)\cdot(v+i\cos\theta\,u)=i\cos\theta.
\end{aligned}
$$

La dérivation des facteurs de phase ajoute respectivement $-i$ et $+i$ au second produit. Avec le signe $-i$ de (23), on obtient

$$
\begin{aligned}
\vec A_N&=\frac{-i\,\tilde\Psi_3^*\cdot\partial_\phi\tilde\Psi_3-1}{K\sin\theta}\,\vec e_\phi,\\
\vec A_S&=\frac{-i\,\tilde\Psi_3^*\cdot\partial_\phi\tilde\Psi_3+1}{K\sin\theta}\,\vec e_\phi.
\end{aligned}
$$

$$
\boxed{\begin{aligned}
\vec A_N&=-\frac{1-\cos\theta}{K\sin\theta}\,\vec e_\phi,\\
\vec A_S&=\frac{1+\cos\theta}{K\sin\theta}\,\vec e_\phi.
\end{aligned}}
$$

$$\boxed{\vec{A}_N - \vec{A}_S = -\frac{2}{K\sin\theta}\vec{e_\phi}}$$

On retrouve les potentiels de la partie IV en faisant correspondre $r$ à $K$ et $\mu_0q_m/(4\pi)$ à $-1$.

### Q57
> [!INDICATION]
> Comme en Q38 : calculer $(\mathrm{rot}\,\vec A)_r = \frac{1}{K\sin\theta}\partial_\theta(\sin\theta A_\phi)$ pour $\vec A_N$ et $\vec A_S$.

#### Solution
Dans les deux cas, $A_r=A_\theta=0$ et $K A_\phi$ est indépendant de $K$. Les composantes azimutale et polaire du rotationnel sont donc nulles, comme en Q38. Dans les deux cas $\partial_\theta(\sin\theta A_\phi) = -\frac{\sin\theta}{K}$, donc :

$$
\boxed{\begin{aligned}
\vec{\mathrm{rot}}\,\vec A_N &= \vec{\mathrm{rot}}\,\vec A_S\\
&= \vec B = -\frac{1}{K^2}\vec e_r
\end{aligned}}
$$

### Q58
> [!INDICATION]
> Méthode de la partie 4 (Q39–Q40) : calculer le flux de $\vec B$ à travers $S_K$ comme la différence des intégrales de $\vec A_N$ et $\vec A_S$ sur l'équateur, puis $C = -\frac{1}{2\pi}\int\vec B\cdot\mathrm{d}\vec S$. Que vaut $C$, et que signifie-t-il physiquement ?

#### Solution
$$
\begin{aligned}
\int_{S_K}\vec B\cdot\mathrm{d}\vec S &= \oint_{\text{équateur}}(\vec A_N-\vec A_S)\cdot\mathrm{d}\vec\ell\\
&= -\frac{2}{K}\times 2\pi K = -4\pi
\end{aligned}
$$

$$\boxed{C = -\frac{1}{2\pi}\int_{S_K}\vec B\cdot\mathrm{d}\vec S = 2}$$

**Deux types d'ondes** peuvent se propager près de l'équateur terrestre : l'onde de Kelvin et l'onde de Yanaï.

### Q59
> [!INDICATION]
> Comparer les rayons, les champs, leurs potentiels et les flux obtenus dans les deux espaces.

#### Solution
| Monopole magnétique (partie IV) | Nombre de Chern (partie V) |
|---|---|
| sphère $S_r$ de l'espace réel $(r,\theta,\phi)$ | sphère $S_K$ de l'espace des paramètres $(k_x,k_y,f')$ |
| $\vec B_{mono} = \frac{\mu_0 q_m}{4\pi r^2}\vec e_r$ | $\vec B = -\frac{1}{K^2}\vec e_r$ (courbure de Berry) |
| $\vec A_N, \vec A_S$ : potentiels de Dirac | $\vec A_N, \vec A_S$ : connexions de Berry locales |
| flux $= \mu_0 q_m = \oint(\vec A_N-\vec A_S)\cdot\mathrm{d}\vec\ell$ | $\int\vec B\cdot\mathrm{d}\vec S = -4\pi = \oint(\vec A_N-\vec A_S)\cdot\mathrm{d}\vec\ell$ |
| coefficient radial $\mu_0 q_m/(4\pi)$, libre dans ce modèle | coefficient radial $-1$, d'où $C=-(-4\pi)/(2\pi)=2$ |

#### Compléments de cours — Partie V (ondes géophysiques, nombre de Chern)

**Couche mince tournante.** Avec $f = 2\Omega\sin\lambda$ (paramètre de Coriolis), les équations linéarisées $\partial_t\vec v + f\vec e_z\wedge\vec v = -g\mathrm{grad}\,\eta$, $\partial_t\eta + H\mathrm{div}\,\vec v = 0$ donnent, en ondes planes, le spectre $\omega = 0$ (mode géostrophique) et $\omega = \pm c\sqrt{k^2+(f')^2}$ (ondes d'inertie-gravité).

Sans Coriolis, les branches propagatives redonnent $\omega = \pm ck$ avec $c = \sqrt{gH}$ (non dispersif).

**Topologie de la branche $\omega_3$.** À $K>0$ fixé, les paramètres $(k_x,k_y,f')$ décrivent la sphère $S_K$. En tout point il existe un vecteur propre normalisé, mais l'énoncé admet qu'on ne peut le choisir continûment sur toute la sphère.

On utilise donc deux jauges $\Psi_N$, $\Psi_S$ et des connexions $\vec A_N$, $\vec A_S$ de même rotationnel $\vec B = -\vec e_r/K^2$. Le nombre de Chern $C = -\frac{1}{2\pi}\int_{S_K}\vec B\cdot\mathrm{d}\vec S = 2$ compte les ondes équatoriales (Kelvin + Yanaï) — même construction que le monopole de Dirac, avec la sphère des paramètres à la place de l'espace réel.

## Bilan

**Méthodes à retenir** :

- Référentiel tournant : ordres de grandeur $\Omega^2 R/g \ll 1$ (faible déviation de la verticale) et $\Omega/\omega_0 \ll 1$ ; les équations horizontales ne font intervenir que la composante verticale $\Omega\sin\lambda$ ; variable complexe $u = x+iy$ pour découpler (Q1–Q10).
- Rotation ou phase géométrique le long d'une boucle : pendule de Foucault ($\psi = -2\pi\sin\lambda$, angle solide $\chi = 2\pi(1-\sin\lambda)$), polarisation en fibre ($\beta = 2\pi(1-\cos\theta)$), phase de Berry ($\Phi_{geom} = \frac1\hbar\int\vec B\cdot\mathrm{d}\vec S$) (Q13, Q20, Q34).
- Optique guidée : $ON = \sqrt{n_1^2-n_2^2}$, modes $\sin\theta_{in,p} = p\lambda/(4r)$, monomode $r < \lambda/(4ON)$, pour $ON\ll n_1$, $\Delta t \approx \ell\,ON^2/(2cn_1)$ (Q14–Q16).
- Adiabatique quantique : $c_\ell = e^{i(\Phi_{dyn}+\Phi_{geom})}$, critère local $|\alpha_{p\ell}/\omega_{p\ell}|\ll1$ pour $p\ne\ell$, connexion de Berry réelle $\vec A_\ell = i\hbar\langle\phi_\ell|\vec\nabla_\lambda\phi_\ell\rangle$ (Q25–Q32).
- Monopole / jauge locale : flux $\mu_0 q_m$ incompatible avec un $\vec A$ global ; deux jauges Nord/Sud, corde de Dirac, différence sur l'équateur (Q36–Q40) ; calcul identique pour la connexion de Berry sur $S_K$ (Q56–Q58).
- Fluide en couche mince : $p = \rho g(h-z)$, $f = 2\Omega\sin\lambda$, spectre $\{0, \pm cK\}$ avec $c = \sqrt{gH}$, $K = \sqrt{k^2+(f')^2}$ ; sans Coriolis, ondes non dispersives $\omega = \pm ck$ (Q41–Q52).
- Nombre de Chern : $C = -\frac{1}{2\pi}\int_{S_K}\vec B\cdot\mathrm{d}\vec S = 2$ → deux ondes équatoriales (Kelvin, Yanaï) (Q53–Q59).

**Pré-requis à revoir** : forces d'inertie et changement de référentiel, oscillateur harmonique, optique géométrique (réfraction, réflexion totale) et ondes guidées, équation de Schrödinger et base propre, théorèmes d'Ostrogradsky et de Stokes, équations d'Euler et ondes de gravité, coordonnées sphériques et rotationnel.

**Questions classiques transposables** : Q7–Q10 (Foucault, $u = x+iy$), Q13/Q19 (aire d'une calotte sphérique, holonomie), Q14–Q16 (fibre : ON, modes, débit), Q25–Q32 (adiabatique, phase de Berry), Q38/Q56–Q57 (rotationnel en sphériques, jauges nord et sud), Q51 (spectre d'une matrice 3×3), Q58 (nombre de Chern = flux normalisé).
