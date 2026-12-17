# ENS PC — Physique C 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L'épreuve dure six heures, sans calculatrice. Le formulaire donne des constantes arrondies et demande des valeurs à un chiffre significatif. Avec 81 questions, les calculs littéraux et les contrôles de signe priment sur la précision arithmétique. L'exercice préliminaire fournit l'expression de l'impulsion associée au champ, reprise dans les deux premières parties.

- **Q1–Q8.** La symétrie du solénoïde et les formes intégrales des équations de Maxwell suffisent à calculer le champ induit et l'impulsion qu'il transmet.
- **Q9–Q33.** La propagation paraxiale donne la figure de Young, puis les longueurs des deux trajets expliquent la période des franges. Le flux magnétique introduit ensuite une phase supplémentaire qui déplace les franges ou module la résistance d'un anneau.
- **Q34–Q72.** La force de Lorentz fixe les orbites classiques, que l'on quantifie dans un semi-conducteur puis dans le graphène. Le courant de Hall se calcule par intégration de la dérive des électrons à travers une section.
- **Q73–Q81.** Les composantes circulaires traversent le matériau avec des indices différents. Leur recombinaison fait apparaître une rotation de la polarisation.

Les questions de cours Q1–Q4, Q9–Q11 et Q34–Q36 permettent de poser rapidement les conventions. En cas de blocage sur l'intégrale de Q17 ou sur les trajectoires avec désordre, les formules intermédiaires données dans l'énoncé permettent de reprendre à la question suivante. Les trois parties peuvent aussi être abordées indépendamment en utilisant les résultats fournis par le sujet.

## Exercice préliminaire — Quantité de mouvement portée par le champ électromagnétique

**Rappel de cours.** Le théorème de Stokes relie la circulation d'un champ au flux de son rotationnel à travers une surface orientée. On choisit la normale et le sens de parcours ensemble, selon la règle de la main droite. La loi d'Ampère compte le courant traversant la surface et celle de Faraday mesure la variation du flux magnétique. Pour passer du champ électrique induit à la quantité de mouvement acquise, il faut intégrer la force pendant la coupure.

### Q1

> [!INDICATION]
> Partir de l'équation de Maxwell-Ampère et appliquer Stokes à une surface bordée par le contour choisi.

#### Solution

En régime stationnaire, le courant de déplacement est nul. L'équation locale est

$$\nabla\times\mathbf B=\mu_0\mathbf j.$$

Pour une surface fixe $S$ de bord orienté $C$, le théorème de Stokes donne

$$\oint_C\mathbf B\cdot\mathrm d\boldsymbol\ell=\iint_S(\nabla\times\mathbf B)\cdot\mathrm d\mathbf S.$$

Le flux de $\mathbf j$ est le courant algébrique enlacé $I_{\rm enl}$, compté positivement dans le sens de la normale à $S$. D'où

$$\boxed{\oint_C\mathbf B\cdot\mathrm d\boldsymbol\ell=\mu_0 I_{\rm enl}.}$$

> [!PIEGE]
> Le courant enlacé est algébrique. Un courant traversant la surface dans le sens opposé à la normale contribue avec un signe moins.

### Q2

> [!INDICATION]
> Remplacer l'enroulement idéal par une nappe de courant azimutale. Examiner les translations axiales, les rotations et la réflexion dans un plan perpendiculaire à l'axe.

#### Solution

Dans le modèle du solénoïde infini idéal, la nappe est électriquement neutre, avec une densité surfacique de courant $nI\mathbf u_\theta$. La distribution est invariante par translation le long de $Oz$ et rotation autour de cet axe. Les composantes des champs dans la base cylindrique ne dépendent donc que de $r$.

Un plan perpendiculaire à $Oz$ conserve la distribution de courant. Le champ magnétique, vecteur axial, est perpendiculaire à ce plan. Le champ électrostatique, vecteur polaire, appartient aux plans de symétrie de la distribution de charge qui passent par le point considéré. Le plan transverse et le plan méridien lui imposeraient une direction radiale. Dans le modèle neutre il est nul en régime stationnaire.

$$\boxed{\mathbf B(r)=B_z(r)\mathbf u_z.}$$

> [!METHODE]
> Une réflexion conserve la composante normale d'un vecteur axial et les composantes tangentielles d'un vecteur polaire. Pour exploiter cette règle, choisir un plan passant par le point d'observation.

### Q3

> [!INDICATION]
> Rappeler le champ propre du solénoïde infini idéal et préciser la convention de signe de $I$.

#### Solution

En comptant $I$ positivement dans le sens de $\mathbf u_\theta$, le champ propre du solénoïde idéal vaut

$$\boxed{B=\mu_0 nI.}$$

À l'intérieur du solénoïde,

$$\boxed{\mathbf B=B\mathbf u_z}$$

À l'extérieur,

$$\boxed{\mathbf B=\mathbf 0}$$

Le champ électrique est nul de part et d'autre de la nappe.

$$\boxed{\mathbf E=\mathbf 0}$$

À la nappe idéale $r=R$, on utilise les valeurs limites intérieure et extérieure, car la composante tangentielle de $\mathbf B$ est discontinue.

### Q4

> [!INDICATION]
> Appliquer Stokes à l'équation locale qui contient la dérivée temporelle de $\mathbf B$.

#### Solution

L'équation de Maxwell-Faraday s'écrit

$$\nabla\times\mathbf E=-\frac{\partial\mathbf B}{\partial t}.$$

Sur une surface $S$ fixe, la dérivée commute avec l'intégrale de flux. Par Stokes,

$$\boxed{\oint_C\mathbf E\cdot\mathrm d\boldsymbol\ell=-\frac{\mathrm d}{\mathrm dt}\iint_S\mathbf B\cdot\mathrm d\mathbf S.}$$

La condition $\nabla\cdot\mathbf B=0$ assure que le flux est le même pour deux surfaces de même bord orienté, en appliquant le théorème de la divergence à la surface fermée obtenue en les réunissant avec les orientations opposées.

### Q5

> [!INDICATION]
> Choisir un contour passant par la charge et enlacé avec la bobine. Quel effet la coupure a-t-elle sur le flux à travers ce contour ?

#### Solution

La coupure diminue le flux magnétique à travers un cercle coaxial extérieur au solénoïde. Elle engendre un champ électrique azimutal au niveau de la charge. **La force électrique $q\mathbf E$ met la particule en mouvement**, même si le champ magnétique du modèle est nul à sa position.

> [!PIEGE]
> Au départ la force magnétique est nulle puisque la charge est au repos. C'est le champ électrique induit par la variation du flux qui fournit l'impulsion.

### Q6

> [!INDICATION]
> Prendre pour contour un cercle de rayon $r$ centré sur l'axe et distinguer l'aire du disque de l'aire réellement traversée par le champ magnétique.

#### Solution

Dans l'approximation du solénoïde idéal pendant la coupure, on conserve le profil spatial de Q3 en remplaçant $B$ par $B(t)$. La réflexion dans un plan méridien inverse la nappe de courant azimutale, donc aussi le champ électrique induit. Au point d'observation du plan, ce vecteur polaire est normal au plan et le champ induit est azimutal. En orientant le cercle de rayon $r>R$ selon $\mathbf u_\theta$, le flux dépend de la section $\pi R^2$ du solénoïde. On obtient

$$2\pi rE_\theta=-\pi R^2\frac{\mathrm d B}{\mathrm dt}.$$

$$\boxed{\mathbf E(r,t)=-\frac{R^2}{2r}\frac{\mathrm d B}{\mathrm dt}\mathbf u_\theta.}$$

> [!METHODE]
> Le rayon $r$ intervient dans la longueur du contour et le rayon $R$ dans le flux. Si $B>0$ décroît, la circulation est positive autour de $\mathbf u_z$, ce qui fournit un contrôle du signe.

### Q7

> [!INDICATION]
> Intégrer la deuxième loi de Newton pendant la coupure. Préciser quelles grandeurs liées à la position peuvent être prises constantes pendant une coupure très brève.

#### Solution

Dans la limite d'une coupure brève à l'échelle du mouvement, on évalue le champ électrique à la position initiale. Le champ magnétique extérieur est nul dans le modèle. L'intégrale de la force électrique entre le début et la fin de la coupure donne

$$m\mathbf v_{\rm f}=-\frac{qR^2}{2r}\bigl[B_{\rm f}-B_{\rm i}\bigr]\mathbf u_\theta.$$

Comme $B_{\rm i}=B$ et $B_{\rm f}=0$, la particule, libre après la coupure, conserve l'impulsion

$$\boxed{\mathbf g_{\rm em}=qB\frac{R^2}{2r}\mathbf u_\theta.}$$

> [!METHODE]
> Une force qui croît lorsque la durée de coupure diminue peut fournir une impulsion finie. Ici l'intégrale de $\mathrm dB/\mathrm dt$ ne dépend que des deux valeurs de $B$.

### Q8

> [!INDICATION]
> Appliquer la loi de Faraday sur un cercle à l'intérieur du solénoïde. Comparer les impulsions des deux termes de la force de Lorentz lorsque la durée de coupure tend vers zéro.

#### Solution

Pour $r<R$, tout le disque de rayon $r$ est traversé par le champ axial et le flux vaut $\pi r^2 B(t)$. On obtient

$$\mathbf E(r,t)=-\frac r2\frac{\mathrm dB}{\mathrm dt}\mathbf u_\theta.$$

La vitesse acquise reste finie et $B(t)$ reste borné. L'intégrale de $q\mathbf v\times\mathbf B$ tend vers zéro avec la durée de coupure. En intégrant la force électrique à position fixée,

$$\boxed{\mathbf g_{\rm em}=qB\frac r2\mathbf u_\theta.}$$

> [!PIEGE]
> À l'intérieur, la force magnétique peut agir pendant la coupure dès que la particule a acquis une vitesse. Son impulsion est négligeable dans la limite de coupure rapide parce que cette force reste bornée.

## Première partie — Interférences d'ondes de matière et effet d'Aharonov-Bohm

**1 — Interférences d'ondes de matière sur des particules neutres**

**Rappel de cours.** À énergie fixée, une onde de matière libre suit une équation de Helmholtz pour sa partie spatiale. Le principe du calcul de diffraction consiste à décomposer la transmission de l'ouverture en ondes planes, puis à faire évoluer leurs phases jusqu'à l'écran. En champ lointain, l'amplitude observée donne la transformée de Fourier de l'ouverture, à un facteur de phase près. Le théorème de superposition s'applique aux amplitudes complexes. La densité s'obtient à la fin en prenant le module carré.

### Q9

> [!INDICATION]
> Calculer le produit de la fonction d'onde et de sa conjuguée.

#### Solution

Pour une pulsation réelle, le facteur temporel est de module unité. Ainsi,

$$\boxed{|\psi(\mathbf r,t)|^2=|\phi(\mathbf r)|^2.}$$

La densité est donc indépendante du temps.

### Q10

> [!INDICATION]
> Faire agir séparément la dérivée temporelle et le laplacien sur l'onde plane.

#### Solution

Le membre de gauche de l'équation de Schrödinger vaut $\hbar\omega\psi$. Comme $\Delta\psi=-k^2\psi$, le membre de droite vaut $\hbar^2 k^2\psi/(2m)$. On en déduit

$$\boxed{\omega(\mathbf k)=\frac{\hbar k^2}{2m}.}$$

> [!METHODE]
> La quantité $\hbar\omega$ représente l'énergie cinétique de la particule libre. La relation quadratique entre $\omega$ et $k$ révèle la dispersion d'un paquet d'ondes.

### Q11

> [!INDICATION]
> Utiliser la périodicité spatiale pour la norme et calculer la vitesse de groupe pour la direction.

#### Solution

La périodicité spatiale correspond à une variation de phase de $2\pi$, donc

$$\boxed{k=\frac{2\pi}{\lambda_{\rm dB}}.}$$

En utilisant la relation de dispersion, la vitesse de groupe du paquet est $\nabla_{\mathbf k}\omega$. On retrouve la relation de de Broglie vectorielle

$$\boxed{\mathbf v=\frac{\hbar}{m}\mathbf k.}$$

> [!PIEGE]
> La vitesse de la particule est la vitesse de groupe. La vitesse de phase $\omega/k$ vaut ici la moitié de sa norme.

### Q12

> [!INDICATION]
> Relier l'ouverture angulaire du lobe de diffraction à la largeur d'une seule fente, puis préciser où l'on observe sur l'écran.

#### Solution

Le premier zéro de diffraction d'une fente de largeur $l$ correspond à $l|\sin\vartheta|=\lambda_{\rm dB}$. Pour concentrer la diffraction autour de $Ox$, il faut donc

$$\boxed{l\gg\lambda_{\rm dB}.}$$

Les fentes distinctes ont $d\ge l$, ce qui assure aussi que l'échelle angulaire des franges $\lambda_{\rm dB}/d$ est petite. À l'écran on se place à $|y|\ll L$. La diffraction selon $z$ est négligée conformément à l'énoncé.

### Q13

> [!INDICATION]
> Écrire l'équation stationnaire pour $\phi$, puis développer le laplacien du produit $A e^{ikx}$.

#### Solution

Q10 donne l'équation stationnaire $\Delta\phi+k^2\phi=0$. Or

$$\Delta(Ae^{ikx})=e^{ikx}\left(\Delta A+2ik\frac{\partial A}{\partial x}-k^2A\right).$$

Après compensation des termes proportionnels à $k^2A$,

$$\boxed{2ik\frac{\partial A}{\partial x}+\Delta A=0.}$$

> [!PIEGE]
> À ce stade le résultat est exact. L'approximation paraxiale apparaît lorsqu'on néglige ensuite $\partial_x^2 A$ devant $2ik\partial_xA$.

### Q14

> [!INDICATION]
> Substituer (8) dans (7), puis comparer le terme quadratique en $k_x$ au terme linéaire en $k_x$.

#### Solution

L'équation de l'enveloppe impose

$$2kk_x+k_x^2+k_y^2+k_z^2=0.$$

Sur la branche proche de $k_x=0$, le rapport $|k_x|/(2k)$ est petit. Il vient

$$\boxed{k_x\simeq-\frac{k_y^2+k_z^2}{2k}.}$$

La composante axiale du vecteur d'onde complet est $k+k_x$.

> [!METHODE]
> La même approximation découle de la conservation de la norme du vecteur d'onde total en milieu libre. Une composante transverse réduit sa projection longitudinale.

### Q15

> [!INDICATION]
> Évaluer la superposition d'ondes planes à la sortie immédiate des fentes.

#### Solution

À $x=0^+$, le facteur $e^{ik_x x}$ tend vers 1. La condition de transmission impose alors

$$\boxed{t(y)=\int_{\mathbb R}c(k_y)e^{ik_yy}\,\mathrm dk_y.}$$

### Q16

> [!INDICATION]
> Calculer la transformée pour une fente centrée en zéro, puis appliquer le décalage spatial aux deux fentes.

#### Solution

On prend les centres des fentes à $\pm d/2$. La transmission vaut 1 sur les deux intervalles de largeur $l$ et 0 ailleurs. En translatant chacune des intégrales au centre de sa fente,

$$c(k_y)=\frac{e^{ik_yd/2}+e^{-ik_yd/2}}{2\pi}\int_{-l/2}^{l/2}e^{-ik_yu}\,\mathrm du.$$

Avec $\operatorname{sinc} u=\sin u/u$ prolongée par 1 en zéro,

$$\boxed{c(k_y)=\frac{l}{\pi}\operatorname{sinc}\left(\frac{k_yl}{2}\right)\cos\left(\frac{k_yd}{2}\right).}$$

> [!METHODE]
> Dans une transformée de Fourier, déplacer une fente modifie la phase de son amplitude diffractée. Deux fentes symétriques donnent deux facteurs de phase conjugués.

### Q17

> [!INDICATION]
> Remplacer $c(k_y)$ par l'intégrale de la transmission. Intégrer d'abord sur $k_y$ avec la gaussienne oscillante fournie.

> [!INDICATION]
> Développer le carré de la distance transverse. Quel terme dépend de la coordonnée d'ouverture et peut être négligé uniformément lorsque $L$ devient grand ?

#### Solution

On insère (11) dans (10) avec $k_x=-k_y^2/(2k)$. L'intégrale interne en $k_y$ a pour paramètres gaussiens $a=L/(2k)$ et $b=u-y$, avec $u$ la coordonnée sur l'ouverture. Il en résulte

$$A(L,y,z)=\frac{e^{-i\pi/4}}{2\pi}\sqrt{\frac{2\pi k}{L}}\int_{\mathbb R}t(u)\exp\left(\frac{ik(y-u)^2}{2L}\right)\mathrm du.$$

Le terme de phase $ku^2/(2L)$ est négligeable sur l'ouverture si

$$\boxed{\frac{k(d+l)^2}{8L}\ll 1.}$$

C'est une condition suffisante de Fraunhofer, soit $L\gg\pi(d+l)^2/(4\lambda_{\rm dB})$. La partie linéaire en $u$ restitue la transformée (11) évaluée en $ky/L$ et la partie indépendante de $u$ se factorise. On trouve

$$\boxed{A(L,y,z)\simeq e^{-i\pi/4}\sqrt{\frac{2\pi k}{L}}\exp\left(\frac{iky^2}{2L}\right)c\left(\frac{ky}{L}\right).}$$

> [!PIEGE]
> Le terme croisé en $yu$ fixe la variable de Fourier sondée par l'écran. Le supprimer en même temps que le terme quadratique en $u$ effacerait la dépendance transverse de la figure.

### Q18

> [!INDICATION]
> Distinguer le facteur d'amplitude dû à chaque fente et celui dû à leur séparation. Pour tracer, chercher d'abord les zéros de chacun des deux facteurs.

#### Solution

Le carré du module de Q17 donne, en notant $n_0=n(0,0)$,

$$\boxed{n(y,z)=n_0\operatorname{sinc}^{2}\left(\frac{kly}{2L}\right)\cos^2\left(\frac{kdy}{2L}\right).}$$

La densité est indépendante de $z$ dans le modèle. En posant $u=kdy/(2\pi L)$ et $l=d/5$, on trace la courbe normalisée

$$\frac{n(y,0)}{n_0}=\operatorname{sinc}^2\left(\frac{\pi u}{5}\right)\cos^2(\pi u).$$

Elle est paire, avec des zéros de franges pour $u=m+\tfrac12$ avec $m$ entier et des zéros d'enveloppe pour les multiples non nuls de 5. Son lobe central, entre $u=-5$ et $u=5$, a l'allure suivante.

```text
n / n₀
1,00 |                                        *
0,95 |
0,90 |                                *               *
0,85 |                                       * *
0,80 |
0,75 |                                 *             *
0,70 |                               *                 *
0,65 |
0,60 |
0,55 |                        *                               *
0,50 |                         *            *   *            *
0,45 |                       *          *           *          *
0,40 |                              *                   *
0,35 |                          *                           *
0,30 |
0,25 |                **    *                                   *    **
0,20 |               *                                                 *
0,15 |                  *                * *     * *                *
0,10 |              *            * *                     * *            *
0,05 |       ****        * *                                     * *        ****
0,00 |*******    ***      *       *       *       *       *       *      ***    *******
     ++-------+-------+-------+-------+-------+-------+-------+-------+-------+-------+
      -5      -4      -3      -2      -1      0       1       2       3       4       5  u
```

Le tracé donne la densité aux points espacés de $1/8$ en $u$, arrondie à la graduation verticale la plus proche. Les faibles lobes latéraux sont compris sous la même enveloppe de diffraction.

> [!METHODE]
> Tracer d'abord l'enveloppe carrée de la fente simple. Placer ensuite les minima d'interférence à mi-chemin entre les positions de phase constructive en conservant la symétrie autour de l'axe.

### Q19

> [!INDICATION]
> Rechercher la période du facteur oscillant et la traduire en distance sur l'écran.

#### Solution

L'argument du facteur $\cos^2$ varie de $\pi$ entre deux franges de même phase. Ainsi,

$$i_{\rm f}=\frac{2\pi L}{kd}$$

$$\boxed{i_{\rm f}=\frac{\lambda_{\rm dB}L}{d}}$$

> [!PIEGE]
> L'interfrange est la période de la modulation. Les sommets exacts du produit peuvent être légèrement décalés lorsque l'enveloppe varie sensiblement entre deux franges.

### Q20

> [!INDICATION]
> Former la quantité de mouvement non relativiste à partir de la masse du neutron et de la vitesse moyenne.

#### Solution

La longueur d'onde de de Broglie vaut $\lambda_{\rm dB}=h/(m_nv)$. Avec les données du formulaire et $v=200\,\mathrm{m\,s^{-1}}$,

$$\boxed{\lambda_{\rm dB}\simeq 2\times 10^{-9}\,\mathrm m.}$$

### Q21

> [!INDICATION]
> Calculer la période prédite en évitant un arrondi intermédiaire. Sur un tracé gradué, mesurer de préférence la distance couvrant plusieurs franges.

#### Solution

La prédiction de champ lointain est

$$i_{\rm f}=\frac{hL}{m_nvd}.$$

Pour $d=104\,\mu\mathrm m$ et $L=5\,\mathrm m$, les constantes du sujet donnent

$$\boxed{i_{\rm f}\simeq 8\times10^{-5}\,\mathrm m.}$$

Si les abscisses de deux maxima séparés de $N$ intervalles sont $y_a$ et $y_b$, la valeur expérimentale à comparer est $(y_b-y_a)/N$. **L'extraction textuelle n'indique ni les positions des maxima ni la graduation**, donc la comparaison numérique avec la mesure ne peut pas être effectuée à partir de cette source.

> [!METHODE]
> Une comparaison quantitative requiert un interfrange mesuré et l'unité de l'abscisse. Plusieurs périodes améliorent la précision de la lecture. Avec les données du jet, le paramètre suffisant de Fraunhofer de Q17 est de l'ordre de l'unité. Si l'on souhaite calculer le profil plus finement, on peut reprendre l'intégrale de Q17 en gardant le terme quadratique en la coordonnée d'ouverture.

**2 — Interférences d'ondes de matière avec des particules chargées : effet d'Aharonov-Bohm**

**Rappel de cours.** Une différence de phase se calcule en soustrayant les phases de deux amplitudes qui se recombinent. La contribution magnétique dans le modèle de l'énoncé se calcule par une circulation sur un contour fermé, avec le parcours inverse du second bras. Le flux est conservé lorsqu'on déforme le contour en gardant le solénoïde à l'intérieur. Dans un anneau, la périodicité résulte du fait que le signal d'interférence est inchangé si la phase varie d'un multiple de $2\pi$.

### Q22

> [!INDICATION]
> Exprimer l'intégrale sur chaque trajectoire en fonction de la longueur du segment correspondant, puis rationaliser la différence des deux longueurs.

#### Solution

La vitesse est tangente à la trajectoire rectiligne et $mv/\hbar=k$. La différence de phase vaut donc $k(D_1-D_2)$. Pour le signe positif de (14), on prend les fentes de départ de $C_1$ et $C_2$ aux ordonnées $-d/2$ et $d/2$. On a alors

$$D_1-D_2=\frac{(y+d/2)^2-(y-d/2)^2}{\sqrt{L^2+(y+d/2)^2}+\sqrt{L^2+(y-d/2)^2}}.$$

Pour $L\gg d$ et $|y|\ll L$, le dénominateur est voisin de $2L$ et

$$\boxed{\delta\phi(y)\simeq\frac{kdy}{L}.}$$

> [!PIEGE]
> Intervertir les fentes inverse le signe du déphasage. Sous champ, il faut conserver le même ordre des bras pour comparer deux contributions à la phase.

### Q23

> [!INDICATION]
> Écrire la condition constructive pour deux entiers consécutifs et soustraire les deux équations.

#### Solution

La condition $\delta\phi(y_m)=2\pi m$ donne

$$y_m=\frac{2\pi m L}{kd}.$$

Ainsi,

$$\boxed{i_{\rm f}=\frac{\lambda_{\rm dB} L}{d}.}$$

On retrouve l'interfrange de Q19.

### Q24

> [!INDICATION]
> Délimiter les faisceaux par les lobes principaux issus des deux fentes. Comparer l'écart entre leurs bords au diamètre du tube.

#### Solution

Le solénoïde doit rester en dehors des deux lobes de diffraction principaux. Pour un axe médian à l'abscisse $x_s$ et un demi-angle de diffraction $\vartheta_{\rm dif}\simeq\lambda_{\rm dB}/l$, une condition géométrique suffisante est

$$R+(x_s+R)\tan\vartheta_{\rm dif}<\frac{d-l}{2}.$$

Pour un tube placé immédiatement après l'écran avec une ouverture angulaire négligeable à sa distance, on peut prendre **$2R\ll d-l$**. Le critère limite le recouvrement dans le modèle géométrique. Une exclusion stricte de l'onde suppose un obstacle imperméable, car les amplitudes diffractées ne sont pas bornées aux lobes principaux.

> [!METHODE]
> L'entrefer libre juste à la sortie de l'écran vaut $d-l$. La marge requise augmente si l'on éloigne le solénoïde, puisque l'étalement angulaire des faisceaux élargit les zones éclairées.

### Q25

> [!INDICATION]
> Évaluer séparément les contributions électrique et magnétique de la force de Lorentz sur les deux trajectoires.

#### Solution

Le champ est statique et sa partie magnétique est confinée au solénoïde. À l'extérieur, sur $C_1$ et $C_2$, les champs électrique et magnétique du solénoïde sont nuls. **Les deux trajectoires classiques restent les mêmes.**

### Q26

> [!INDICATION]
> Compléter les bras en une boucle orientée et déformer cette boucle dans la région extérieure au solénoïde.

> [!INDICATION]
> Choisir un cercle coaxial comme contour de calcul. Quelle orientation donne le signe de (16) ?

#### Solution

On calcule la phase relative pour la boucle physique formée par les deux bras, fermée du côté de la préparation de l'onde incidente. Cette fermeture inclut la référence de phase entre les fentes, puisque les seuls segments fente-écran de (15) ont des origines distinctes. À l'extérieur du solénoïde,

$$\mathbf g_{\rm em}=\frac{qBR^2}{2r}\mathbf u_\theta.$$

Son rotationnel y est nul. Stokes appliqué entre deux contours enlacés de même orientation permet de les déformer l'un en l'autre tant que la surface intermédiaire évite le solénoïde. Dans l'orientation de flux de (16), la boucle tourne une fois dans le sens horaire vue depuis $+z$. Sur un cercle coaxial, $\mathrm d\boldsymbol\ell$ est alors dirigé selon $-\mathbf u_\theta$. Il vient

$$\oint\mathbf g_{\rm em}\cdot\mathrm d\boldsymbol\ell=-qB\pi R^2.$$

En divisant par $\hbar$,

$$\boxed{\delta\phi_{\rm AB}=-\frac{q}{\hbar}B\pi R^2.}$$

Ce résultat est indépendant de $y$ tant que la déformation liée au changement du point d'observation ne fait pas traverser le solénoïde par un des bras. Échanger les bras inverse le signe de la circulation.

> [!PIEGE]
> Un rotationnel nul à l'extérieur du solénoïde laisse possible une circulation finie sur une boucle qui l'enlace. Toute surface bordée par cette boucle traverse la région exclue. La différence entre les intégrales de deux bras ouverts dépend en outre du choix des phases à leurs points de départ.

### Q27

> [!INDICATION]
> Ajouter le déphasage constant à la phase géométrique, puis déterminer ce que devient la condition d'interférence constructive.

#### Solution

La modulation dépend de $\delta\phi(y)+\delta\phi_{\rm AB}$. La condition de phase constructive est

$$\frac{kdy_m(B)}L+\delta\phi_{\rm AB}=2\pi m.$$

Le déplacement des franges, dans la convention des phases prescrites par (14) et (16), est donc

$$\boxed{y_m(B)-y_m(0)=-\frac{L\,\delta\phi_{\rm AB}}{kd}.}$$

En notant $\Phi=B\pi R^2$, le déplacement en nombre d'interfranges vaut

$$\boxed{\frac{y_m(B)-y_m(0)}{i_{\rm f}}=\frac{q\Phi}{h}}$$

**L'interfrange est inchangé** et l'enveloppe de diffraction des fentes reste la même dans le modèle où le tube n'occulte pas les faisceaux.

> [!METHODE]
> Une addition constante à la phase translate le facteur de franges. La période varie seulement si la pente de la phase en fonction de $y$ change. La translation du facteur oscillant laisse l'enveloppe centrée sur l'axe.

### Q28

> [!INDICATION]
> Identifier où les amplitudes se séparent, par où elles passent et où elles se retrouvent.

#### Solution

La borne d'entrée joue le rôle de source. L'amplitude électronique se sépare entre les deux bras de l'anneau, analogues aux deux chemins via les fentes, puis se recombine à l'autre borne. Le flux à travers l'anneau modifie la phase relative et donc l'interférence entre amplitudes transmises. **La résistance $Z$ remplace ici la densité de particules sur l'écran comme grandeur mesurée.**

### Q29

> [!INDICATION]
> Écrire la variation du flux pour un accroissement du champ. De quel déphasage supplémentaire le signal d'interférence est-il périodique ?

#### Solution

Pour un champ perpendiculaire uniforme, la phase d'Aharonov-Bohm est proportionnelle à $B$. Augmenter le flux de $h/e$ change la phase de $2\pi$ en valeur absolue. Les interférences se reproduisent lorsque le champ varie de la quantité correspondante. **La contribution cohérente à $Z(B)$ est périodique en $B$.**

> [!PIEGE]
> L'énoncé fixe les maxima de résistance pour une phase multiple de $2\pi$. La périodicité résulte de la périodicité en phase, indépendamment de l'identification des maxima et des minima.

### Q30

> [!INDICATION]
> Exprimer la variation de flux engendrée par une augmentation du champ égale à une période.

#### Solution

La variation de flux à travers le disque de l'anneau est $\pi R^2\Delta B$. En l'identifiant à $h/e$,

$$\boxed{\Delta B=\frac{h}{e\pi R^2}.}$$

### Q31

> [!INDICATION]
> Convertir le rayon en mètres. Sur la courbe, mesurer la variation de champ correspondant à plusieurs oscillations, si l'échelle est disponible.

#### Solution

Avec $R=270\,\mathrm{nm}$ et les constantes du formulaire,

$$\boxed{\Delta B\simeq 2\times10^{-2}\,\mathrm T.}$$

Il faudrait comparer cette valeur à l'écart moyen entre maxima successifs de la composante oscillante de $Z(B)$. **Aucune abscisse de ces extrema n'est fournie par le texte extrait.** La comparaison chiffrée avec la mesure reste indéterminée.

### Q32

> [!INDICATION]
> Commencer par former une énergie thermique. Chercher ensuite une quantité de mouvement à partir de cette énergie et de la masse.

#### Solution

Comme $k_BT$ a la dimension d'une énergie, $\sqrt{m_e k_BT}$ a celle d'une quantité de mouvement. Le rapport avec $\hbar$ a la dimension d'une longueur. À un facteur numérique près, on peut prendre

$$\boxed{l_{\rm th}=\frac{\hbar}{\sqrt{m_e k_BT}}.}$$

Les constantes du formulaire donnent

$$\boxed{l_{\rm th}(300\,\mathrm K)\simeq 2\,\mathrm{nm}.}$$

$$\boxed{l_{\rm th}(1\,\mathrm K)\simeq 3\times10^{1}\,\mathrm{nm}.}$$

> [!METHODE]
> Le produit $m_e k_BT$ a la dimension du carré d'une impulsion. Diviser une action par cette impulsion donne une longueur. L'analyse dimensionnelle fixe la décroissance en $T^{-1/2}$, à une constante sans dimension près.

### Q33

> [!INDICATION]
> Comparer l'échelle de cohérence trouvée en Q32 à une dimension caractéristique du trajet dans les bras.

#### Solution

À température ambiante, l'ordre de grandeur nanométrique de $l_{\rm th}$ est très inférieur aux dimensions de l'anneau. Pour observer une modulation, les amplitudes issues des deux bras doivent conserver une phase relative bien définie jusqu'à leur recombinaison. **Le refroidissement réduit le brouillage thermique et allonge la cohérence.** L'estimation de Q32 croît quand $T$ baisse, mais reste inférieure à $R$ à $1\,\mathrm K$ avec le préfacteur choisi. Le refroidissement est nécessaire dans ce raisonnement. La température suffisante dépend de l'échelle de cohérence effective de l'échantillon.

> [!PIEGE]
> La longueur de Q32 est une échelle obtenue par analyse dimensionnelle avec la masse de l'électron. Une longueur de cohérence de phase mesurée dans un conducteur dépend aussi du matériau et des mécanismes de déphasage.

## Deuxième partie — Effet Hall quantique

**3 — Quantification du mouvement d’un électron dans un champ magnétique**

**Orbites cyclotron classiques**

Pour un champ uniforme, le produit vectoriel de la force de Lorentz sépare le mouvement en une composante parallèle libre et un mouvement transverse à vitesse constante en norme. Cette décomposition fournit le rayon classique auquel appliquer la règle de quantification.

### Q34

> [!INDICATION]
> Appliquer la partie magnétique de la force de Lorentz en tenant compte du signe de la charge.

#### Solution

Pour un électron de charge $-e$,

$$\boxed{\vec F=-e\,\vec v\times\vec B}$$

La force est perpendiculaire à $\vec v$ et ne fournit aucune puissance.

### Q35

> [!INDICATION]
> Projeter l’équation de Newton dans le repère cartésien. Quelle composante de vitesse est conservée ?

> [!INDICATION]
> Dans le plan transverse, dériver une des équations du premier ordre, puis imposer la vitesse initiale suivant $x$.

#### Solution

On prend $B>0$ et on note $\omega_c=eB/m$. L’équation de Newton donne $\dot v_x=-\omega_c v_y$, $\dot v_y=\omega_c v_x$ et $\dot v_z=0$. Notons $v_x(0)=v_x$ et $v_z(0)=v_z$ les composantes initiales de l’énoncé. La vitesse transverse tourne à la pulsation $\omega_c$ avec $v_x(t)=v_x\cos(\omega_c t)$ et $v_y(t)=v_x\sin(\omega_c t)$. En intégrant à partir de l’origine,

$$x(t)=\frac{v_x}{\omega_c}\sin(\omega_c t)$$

$$y(t)=\frac{v_x}{\omega_c}\bigl[1-\cos(\omega_c t)\bigr]$$

$$z(t)=v_z t$$

**La trajectoire est une hélice** d’axe parallèle à $Oz$ passant par le point $(0,v_x/\omega_c,0)$, de rayon $|v_x|/\omega_c$ et de pas algébrique $2\pi v_z/\omega_c$. Elle se réduit à un cercle si $v_z=0$ et à un mouvement rectiligne uniforme selon $Oz$ si $v_x=0$.

> [!METHODE]
> Le signe de la rotation se contrôle à l’instant initial. Pour $v_x>0$, le produit $\vec u_x\times\vec u_z$ pointe vers $-y$, donc l’électron accélère d’abord vers $+y$.

### Q36

> [!INDICATION]
> Supprimer le mouvement selon $z$ et identifier la courbure du mouvement transverse.

#### Solution

Le confinement impose $z=0$. Pour $v_x\ne 0$, la projection circulaire de Q35 constitue alors la trajectoire entière. La force magnétique, de norme $eB|v_x|$, fournit l’accélération centripète de norme $v_x^2/R$. Il en découle le rayon et la fréquence de rotation,

$$\boxed{R=\frac{m|v_x|}{eB}}$$

$$\boxed{\frac{\omega_c}{2\pi}=\frac{eB}{2\pi m}}$$

> [!PIEGE]
> La vitesse s’exprime en mètres par seconde, la pulsation en radians par seconde et la fréquence en hertz. Le rayon dépend de la vitesse initiale alors que toutes les orbites classiques ont ici la même période.

**Quantification du mouvement cyclotron**

La règle de Bohr–Sommerfeld fournie dans l’énoncé porte sur la circulation de l’impulsion canonique. Dans les coordonnées polaires centrées sur une orbite circulaire, sa composante tangentielle est constante. Multiplier cette composante par le périmètre suffit donc à calculer la circulation.

### Q37

> [!INDICATION]
> Dans une base polaire centrée sur l’orbite, exprimer la vitesse tangentielle en fonction du rayon.

> [!INDICATION]
> Former ensuite l’impulsion complète donnée par le sujet et injecter sa norme dans la condition de quantification.

#### Solution

L’électron tourne dans le sens de $\vec u_\theta$ pour $\vec B=B\vec u_z$ avec $B>0$. Par Q36, sa vitesse vaut $\omega_c R_n\vec u_\theta$. Les deux contributions à l’impulsion sont tangentielles et opposées. Comme $m\omega_c=eB$, l’impulsion sur l’orbite est

$$\vec p=\frac{eBR_n}{2}\,\vec u_\theta$$

L’équation (17), multipliée par $p$, s’écrit

$$2\pi R_n p=(n+\gamma)h$$

On en tire $\pi eBR_n^2=(n+\gamma)h$, d’où

$$\boxed{l_B=\sqrt{\frac{\hbar}{eB}}}$$

$$\boxed{R_n=\sqrt{2(n+\gamma)}\,l_B}$$

> [!PIEGE]
> Le terme dû au champ est de l’ordre de l’impulsion mécanique sur l’orbite. L’omettre change le coefficient de quantification du rayon et, par suite, l’espacement des niveaux.

### Q38

> [!INDICATION]
> Écrire l’énergie cinétique en fonction de $R_n$, puis utiliser la longueur magnétique obtenue à la question précédente.

#### Solution

La vitesse mécanique sur l’orbite est de norme $\omega_c R_n$. L’énergie vaut donc

$$E_n=\frac12m\omega_c^2R_n^2$$

En insérant le rayon quantifié,

$$E_n=(n+\gamma)\frac{m\omega_c^2\hbar}{eB}$$

Le facteur $m\omega_c/(eB)$ vaut un, d’où

$$\boxed{E_n=(n+\gamma)\hbar\omega_c}$$

> [!PIEGE]
> Pour calculer l’énergie cinétique, utiliser la vitesse mécanique. L’impulsion canonique intervient dans la sélection des orbites, puis la vitesse sur chaque orbite fixe son énergie.

### Q39

> [!INDICATION]
> Convertir la pulsation obtenue en Q36 en fréquence et utiliser les constantes du formulaire.

#### Solution

$$f_c=\frac{eB}{2\pi m_e}$$

Pour $B=1\,\mathrm T$, l’application numérique avec le formulaire du sujet donne

$$\boxed{f_c\simeq 4\times10^{10}\,\mathrm{Hz}}$$

### Q40

> [!INDICATION]
> Comparer l’espacement énergétique des niveaux à l’échelle énergétique introduite par la température.

#### Solution

L’espacement cyclotron vaut $\hbar\omega_c$. La constante $k_B$ s’exprime en $\mathrm{J\,K^{-1}}$ et convertit cet espacement en une température,

$$\boxed{T_0=\frac{\hbar\omega_c}{k_B}}$$

Pour $B=1\,\mathrm T$, avec $\omega_c=eB/m_e$, le formulaire donne

$$\boxed{T_0\simeq 2\,\mathrm K}$$

> [!METHODE]
> Dans une distribution de Boltzmann, le rapport des populations de deux niveaux séparés par $\hbar\omega_c$ contient le facteur $\exp(-T_0/T)$. Il devient très petit lorsque $T\ll T_0$, ce qui justifie la préparation des électrons au niveau inférieur dans le régime dilué du sujet.

### Q41

> [!INDICATION]
> Écrire la conservation de l’énergie lors de l’absorption d’un photon, en prenant comme état initial l’orbite $n=0$.

#### Solution

À faible température et faible densité, les électrons occupent le niveau $n=0$. La transition au niveau $n=1$ requiert

$$E_1-E_0=\hbar\omega_c$$

Un photon de pulsation $\omega$ apporte l’énergie $\hbar\omega$. L’énergie requise est disponible exactement pour

$$\boxed{\omega=\omega_c}$$

Pour une lumière dont le champ électrique comporte une composante transverse à $\vec B$, le champ optique peut exciter le mouvement cyclotron. **On attend donc une raie d’absorption à la pulsation cyclotron.**

> [!METHODE]
> Passer d’un spectre d’énergie à un spectre d’absorption demande de comparer l’énergie du photon à une différence d’énergies des niveaux. Ici le décalage $\gamma$ disparaît de cette différence.

### Q42

> [!INDICATION]
> Utiliser le couple longueur d’onde–champ de résonance donné en toutes lettres et comparer les deux fréquences qu’il permet de calculer.

#### Solution

À la résonance, la fréquence mesurée est celle du laser,

$$f_{\mathrm{mes}}=\frac{c}{\lambda}$$

Pour $\lambda=96\,\mathrm{\mu m}$ à $B=8\,\mathrm T$, elle vaut

$$f_{\mathrm{mes}}\simeq 3\times10^{12}\,\mathrm{Hz}$$

La prédiction de Q36 avec la masse de l’électron libre est

$$f_{\mathrm{libre}}=\frac{eB}{2\pi m_e}$$

Ce calcul donne à $8\,\mathrm T$

$$f_{\mathrm{libre}}\simeq 3\times10^{11}\,\mathrm{Hz}$$

**La fréquence de l’électron libre est trop faible d’environ un facteur dix.** Pour comparer également la forme des courbes, il faudrait lire les points de la figure de droite et vérifier la proportionnalité de $\hbar\omega_c$ à $B$. Le seul point fourni dans le texte suffit à vérifier le désaccord sur le coefficient de proportionnalité prédit avec $m_e$.

> [!METHODE]
> Distinguer le test de la loi en $B$ et celui de sa pente. Plusieurs couples $(B,f)$ permettent de contrôler la linéarité. Un seul couple bien renseigné permet déjà de tester la pente du modèle imposée par $e$ et $m_e$.

### Q43

> [!INDICATION]
> Conserver la dépendance en champ du modèle et déterminer quelle masse rend compte du point de résonance renseigné.

#### Solution

Si les électrons du semi-conducteur se comportent comme des porteurs de masse effective $m^\ast$, la fréquence devient

$$f_c(B)=\frac{e}{2\pi m^\ast}B$$

La pente attendue sur le graphe de $\hbar\omega_c$ en fonction de $B$ est $\hbar e/m^\ast$. Au point de résonance renseigné, l’égalité de la fréquence cyclotron avec $c/\lambda$ donne

$$\boxed{m^\ast=\frac{eB\lambda}{2\pi c}}$$

Le calcul à partir de $B=8\,\mathrm T$ et de $\lambda=96\,\mathrm{\mu m}$ donne

$$\boxed{m^\ast\simeq 8\times10^{-32}\,\mathrm{kg}}$$

Cette masse, de l’ordre du dixième de la masse de l’électron libre, rend compte du décalage de fréquence. Elle doit donner la même valeur de $B/f_c$ pour tous les points expérimentaux. Cette vérification point par point demande de disposer du tracé.

> [!PIEGE]
> L’énergie exprimée dans l’unité électronvolt se déduit de $\hbar\omega_c$ exprimée en joules par division par la charge élémentaire. La pente lue sur un axe gradué en meV doit être convertie avant d’en déduire une masse en kilogrammes.

**Orbites cyclotron relativistes dans le graphène**

Le graphène est traité par analogie avec une particule de masse nulle. La norme de la vitesse est fixée par le modèle et la relation de dispersion relie l’énergie à l’impulsion. Le rayon et la pulsation doivent donc être déduits de la dynamique de l’impulsion, puis combinés à la quantification du rayon.

### Q44

> [!INDICATION]
> Distinguer les liaisons dans un feuillet de graphite et les interactions qui tiennent ensemble deux feuillets voisins.

#### Solution

Le graphite est constitué d’un empilement de feuillets parallèles, décalés alternativement dans la structure hexagonale usuelle (empilement AB). Chaque feuillet est un réseau plan en nid d’abeilles d’atomes de carbone. Un atome est lié par des liaisons covalentes à trois voisins du même plan. D’un plan à l’autre, les interactions sont bien plus faibles, essentiellement de van der Waals. Le clivage sépare les plans en préservant les liaisons internes. **L’exfoliation mécanique peut donc isoler un feuillet de graphène.**

### Q45

> [!INDICATION]
> Rappeler la relation entre célérité, pulsation et nombre d’onde pour une onde plane dans le vide.

#### Solution

Pour une pulsation positive, la relation de dispersion électromagnétique dans le vide est

$$\boxed{\omega=c\|\vec k\|}$$

### Q46

> [!INDICATION]
> Associer au photon son énergie de Planck et son impulsion à partir du vecteur d’onde.

#### Solution

Les relations quantiques sont

$$E=\hbar\omega$$

$$\vec p=\hbar\vec k$$

La loi de dispersion de Q45 donne, avec $p=\|\vec p\|$,

$$\boxed{E=cp}$$

### Q47

> [!INDICATION]
> Transposer le raisonnement pour le photon à la vitesse caractéristique introduite dans l’énoncé.

#### Solution

Sur la branche électronique considérée, avec l’origine des énergies au point où $p=0$, la dispersion est linéaire, avec $\bar c$ à la place de $c$. Elle donne

$$\boxed{E=\bar c\,p}$$

### Q48

> [!INDICATION]
> Examiner ce que le modèle impose à la vitesse lorsque l’énergie varie.

#### Solution

La norme de la vitesse est **fixée à $\bar c$ quelle que soit la norme $p$**. La vitesse peut donc rester la même en norme pour plusieurs valeurs distinctes de l’impulsion, auxquelles correspondent des énergies différentes.

> [!PIEGE]
> Écrire $p=mv$ avec une masse constante ferait disparaître l’impulsion si l’on posait $m=0$. Ici, il faut partir de la dispersion linéaire et travailler directement avec l’impulsion.

### Q49

> [!INDICATION]
> Faire le produit scalaire de l’équation du mouvement par $\vec p$ et exploiter l’alignement de $\vec p$ et $\vec v$.

> [!INDICATION]
> Après avoir isolé l’équation pour le vecteur unitaire $\vec u$, reconnaître une rotation uniforme dans le plan.

#### Solution

L’équation du mouvement donne

$$\frac{1}{2}\frac{\mathrm d(p^2)}{\mathrm dt}=-e\,\vec p\cdot(\vec v\times\vec B)$$

Le second membre s’annule puisque $\vec p$ et $\vec v$ sont colinéaires. La norme $p$ est constante. En écrivant $\vec p=p\vec u$ et $\vec v=\bar c\vec u$ pour $p>0$, on obtient

$$\frac{\mathrm d\vec u}{\mathrm dt}=\frac{e\bar c B}{p}\,\vec u_z\times\vec u$$

La vitesse tourne uniformément dans le plan du graphène. **Son intégration donne un cercle**, car l’intégrale d’un vecteur de norme constante qui tourne uniformément a des composantes sinusoïdales en quadrature de même amplitude, à une translation près.

> [!METHODE]
> Le calcul reste analogue à celui de Q35. Le champ courbe la trajectoire en faisant tourner l’impulsion. Le produit scalaire avec cette dernière est le moyen direct d’établir que sa norme est conservée.

### Q50

> [!INDICATION]
> Remplacer la norme de l’impulsion dans la pulsation obtenue en Q49. Relier vitesse, pulsation et rayon d’un cercle parcouru uniformément.

#### Solution

La pulsation lue en Q49 vaut $e\bar c B/p$. En utilisant $p=E/\bar c$, on trouve

$$\boxed{\omega_c=\frac{e\bar c^{\,2}B}{E}}$$

La fréquence de rotation est $\omega_c/(2\pi)$. La vitesse étant de norme $\bar c$, le rayon est donné par $\omega_cR=\bar c$, d’où

$$\boxed{R=\frac{E}{e\bar c B}}$$

> [!METHODE]
> La relation $p=eBR$ sert dans les deux modèles classiques étudiés si $p$ désigne l’impulsion mécanique. La différence entre les lois en énergie vient de la dispersion utilisée pour relier $p$ à $E$.

### Q51

> [!INDICATION]
> Écrire l’énergie comme fonction du rayon, puis remplacer celui-ci par $R_n$.

#### Solution

La relation de Q50 s’écrit $E=e\bar c BR$. La condition (18) donne

$$\boxed{E_n=\bar c\,\sqrt{2e\hbar B(n+\gamma)}}$$

> [!METHODE]
> Le même ensemble de rayons quantifiés peut produire deux spectres distincts. L’énergie est proportionnelle au carré du rayon dans Q38. Elle est proportionnelle au rayon dans le graphène, où l’écart entre niveaux successifs diminue lorsque $n$ augmente.

### Q52

> [!INDICATION]
> Examiner comment une variation de la tension modifie les énergies auxquelles un électron peut passer par effet tunnel.

#### Solution

La polarisation électrique règle le décalage relatif des énergies de l’électrode et du graphène. À faible température, pour une électrode dont la densité d’états et la transmission tunnel varient peu, $\mathrm dI/\mathrm dV$ sonde la densité d’états du graphène à l’énergie sélectionnée par la tension. Le champ magnétique concentre les états électroniques aux énergies cyclotron quantifiées $E_n$. **On observe donc des pics lorsque la tension rend ces niveaux accessibles aux électrons qui traversent la jonction.** Pour la branche tracée à tension croissante, les différences entre pics satisfont

$$e(V_n-V_0)=E_n-E_0$$

> [!PIEGE]
> Une tension absolue peut inclure un décalage de référence. Soustraire $V_0$ permet de comparer les écarts de tension mesurés aux écarts entre niveaux d’énergie.

### Q53

> [!INDICATION]
> Calculer $E_n-E_0$ avec le spectre de Q51 et comparer la dépendance en $n$ à celle de la droite donnée.

> [!INDICATION]
> Rationaliser la différence de racines pour décider quand le rapport $(V_n-V_0)/\sqrt{nB}$ est indépendant de $n$.

#### Solution

À partir de Q51 et Q52,

$$V_n-V_0=\bar c\sqrt{\frac{2\hbar B}{e}}\,\bigl(\sqrt{n+\gamma}-\sqrt{\gamma}\bigr)$$

Pour $n>0$, on divise par $\sqrt{nB}$ et on rationalise la différence de racines,

$$\frac{V_n-V_0}{\sqrt{nB}}=\frac{\bar c\sqrt{2\hbar/e}}{\sqrt{1+\gamma/n}+\sqrt{\gamma/n}}$$

Si $\gamma>0$, le dénominateur décroît strictement avec $n$ et le quotient ne peut être la même constante pour plusieurs indices distincts. Pour $\gamma=0$, le rapport est constant. **La loi expérimentale est donc compatible avec le modèle si et seulement si $\gamma=0$**, avec

$$\boxed{\alpha=\bar c\sqrt{\frac{2\hbar}{e}}}$$

> [!PIEGE]
> La dépendance en $\sqrt B$ à indice fixé subsiste pour toute valeur de $\gamma$. C’est la comparaison de plusieurs indices $n$ qui renseigne sur le décalage de quantification.

**4 — Propriétés de conduction d’un gaz d’électrons bidimensionnel**

**Trajectoires électroniques dans un conducteur parfait**

**Rappel de cours.** La force de Lorentz est la somme d’une force électrique et d’une force magnétique, laquelle reste perpendiculaire à la vitesse. Dans un champ électrique transverse et uniforme, le mouvement se décrit commodément dans un référentiel en translation. Lorsque le champ électrique varie peu à l’échelle de l’orbite cyclotron, ce résultat s’utilise localement pour décrire le mouvement moyen du centre de l’orbite.

### Q54

> [!INDICATION]
> Décomposer la vitesse de la particule en une vitesse relative et une vitesse d’entraînement constante. Appliquer la formule du double produit vectoriel à la vitesse d’entraînement proposée.

#### Solution

Soit $\vec v'$ la vitesse dans le référentiel en translation uniforme où $\vec v=\vec v'+\vec v_d$. L’accélération est la même dans les deux référentiels. L’équation de Lorentz se réécrit

$$m\frac{d\vec v'}{dt}=q\bigl[\vec E+\vec v_d\times\vec B+\vec v'\times\vec B\bigr].$$

Comme $\vec E\cdot\vec B=0$, le double produit vectoriel donne

$$(\vec E\times\vec B)\times\vec B=-B^2\vec E.$$

Pour $\vec v_d=\vec E\times\vec B/B^2$, les deux termes indépendants de $\vec v'$ se compensent. Il reste

$$\boxed{m\frac{d\vec v'}{dt}=q\vec v'\times\vec B}.$$

> [!METHODE]
> On peut retrouver la vitesse d’entraînement en cherchant une translation pour laquelle une particule immobile dans le nouveau référentiel subit une force résultante nulle. Dans le plan transverse à $\vec B$, cette condition détermine entièrement la vitesse recherchée.

### Q55

> [!INDICATION]
> Comparer le champ électrique à deux points distants d’un rayon cyclotron. Appliquer le résultat de la question précédente à l’échelle d’une orbite.

#### Solution

Sur une orbite de rayon de l’ordre de $l_B$, le champ électrique est presque constant si son échelle de variation est très supérieure à $l_B$. Dans le régime où il varie peu durant un tour, on l’évalue au centre instantané $\vec r_c$ de l’orbite. Le mouvement relatif reste presque circulaire et **son centre dérive localement à la vitesse**

$$\boxed{\frac{d\vec r_c}{dt}\simeq\vec v_d(\vec r_c)}.$$

> [!PIEGE]
> Pour un niveau élevé, la longueur à comparer à l’échelle de variation du champ est le rayon cyclotron effectif. C’est lui qui fixe la distance sur laquelle l’électron échantillonne le champ durant une révolution.

### Q56

> [!INDICATION]
> Calculer la dérivée temporelle de $V$ le long du déplacement moyen. Utiliser la direction du gradient dans un champ électrostatique.

#### Solution

Puisque $\vec E=-\nabla V$, la vitesse de dérive est perpendiculaire à $\nabla V$. Le long du mouvement du centre on a, dans l’approximation de Q55,

$$\frac{dV(\vec r_c)}{dt}=\nabla V(\vec r_c)\cdot\vec v_d(\vec r_c).$$

Le produit scalaire est nul. **Le centre de l’orbite suit donc une équipotentielle**, autour de laquelle l’électron effectue ses révolutions cyclotron.

> [!METHODE]
> Une courbe de niveau est tangente à tout vecteur perpendiculaire au gradient. En deux dimensions, la direction de dérive se lit ainsi directement sur une carte d’équipotentielles, une fois le sens du gradient et celui de $\vec B$ fixés.

### Q57

> [!INDICATION]
> Exploiter la dépendance du potentiel en une seule coordonnée. Distinguer les régions de variation et le fond plat.

#### Solution

**Les équipotentielles dans les deux bandes de bord sont des droites $y=\text{constante}$**, parallèles à $Ox$. Le potentiel varie rapidement d’une droite à l’autre près d’un bord. Le cœur, où le potentiel est uniforme, forme une région entière au même potentiel. Un schéma des niveaux est

```text
y = Ly  ┌──────────────────────────┐
        │──────────────────────────│
        │──────────────────────────│
        │       fond uniforme      │
        │──────────────────────────│
        │──────────────────────────│
y = 0   └──────────────────────────┘ → x
```

> [!METHODE]
> Si les niveaux tracés diffèrent d’une même valeur de potentiel, leur espacement mesure en sens inverse le module du champ électrique.

### Q58

> [!INDICATION]
> Relier l’énergie potentielle de l’électron au potentiel électrique. En déduire le signe du gradient à chaque bord, puis évaluer le produit vectoriel donnant la dérive.

#### Solution

L’énergie potentielle $U_{\text{bord}}=-eV_{\text{bord}}$ augmente en allant du cœur vers une paroi confinante. Le potentiel électrique est donc croissant en allant du bord inférieur vers le cœur, et décroissant en allant du cœur vers le bord supérieur. Pour $\vec B=B\vec u_z$ avec $B>0$, on obtient

$$\vec v_d=-\frac{V'_{\text{bord}}(y)}{B}\vec u_x.$$

La dérive est tangente aux bords et, sur chaque équipotentielle, la coordonnée transverse du centre est constante. **Les trajectoires de bord se propagent vers $-x$ près de $y=0$ et vers $+x$ près de $y=L_y$.** Elles sont confinées transversalement à une bande de largeur fixée par la variation du potentiel et par le rayon cyclotron.

> [!PIEGE]
> Pour une charge négative, un confinement qui élève l’énergie potentielle abaisse le potentiel électrique. Vérifier ce signe avant de choisir le sens des flèches.

### Q59

> [!INDICATION]
> Superposer la rotation cyclotron et le déplacement de son centre. Examiner ce que devient le mouvement du centre à mi-largeur.

#### Solution

Près du bord inférieur, dessiner une succession de boucles ou d’ondulations cyclotron dont le centre avance vers la gauche. Près du bord supérieur, le centre avance vers la droite. Dans le cœur $\vec E=\vec 0$, le centre est fixe et la trajectoire y est un cercle. Pour $B>0$, la rotation électronique est dans le sens trigonométrique dans le plan orienté $(x,y)$.

```text
y = Ly   ┌───────────────────────────┐
         │  ↺    ↺    ↺    ↺   →    │
         │           ↺               │
         │  ←    ↺    ↺    ↺    ↺   │
y = 0    └───────────────────────────┘ → x
```

Les flèches horizontales représentent le déplacement des centres. **Le mouvement est ouvert le long des bords et fermé dans le volume uniforme.**

> [!METHODE]
> Pour construire une trajectoire, placer d’abord quelques positions successives du centre et ajouter le mouvement circulaire avec le même sens de rotation à toutes ces positions. La forme des petites boucles dépend du rapport entre vitesse cyclotron et vitesse de dérive.

### Q60

> [!INDICATION]
> À chaque choc, décomposer la vitesse suivant la tangente et la normale au mur. Adapter ensuite le cercle cyclotron à la nouvelle vitesse.

#### Solution

Dans le volume, un arc sans rencontre avec une paroi se referme en cercle. À une paroi horizontale, le rebond conserve $v_x$ et inverse $v_y$. La position du centre de l’arc suivant vérifie $x_c=x-v_y/\omega_c$. Si le choc a lieu à l’abscisse $x_0$, la seconde intersection de ce cercle avec la même paroi se trouve donc en

$$x_1=x_0-\frac{2v_y}{\omega_c},$$

où $v_y$ désigne la composante juste après le rebond. En bas, $v_y>0$ et les impacts successifs avancent vers $-x$. En haut, $v_y<0$ et ils avancent vers $+x$. **La trajectoire de bord se prolonge en arcs cyclotron successifs dans le même sens que la dérive de Q59.** La portion exacte fournie sur le dessin se complète en conservant le rayon et en appliquant cette réflexion à chaque impact.

> [!METHODE]
> Pour placer le centre du cercle après un rebond, tracer la normale à la vitesse sortante du côté de la force magnétique. Un tracé à la même échelle vérifie ensuite la conservation du rayon, conséquence du rebond élastique et du travail nul de la force magnétique.

### Q61

> [!INDICATION]
> Ajouter le gradient du potentiel appliqué au gradient du potentiel de confinement. Déterminer les endroits où la pente totale est positive, négative ou nulle.

#### Solution

Le potentiel total reste fonction de $y$ seulement. Les équipotentielles restent donc parallèles à $Ox$ et la dérive vérifie

$$v_{d,x}(y)=-\frac{V'_{\text{bord}}(y)+V'_{\text{ext}}(y)}{B}.$$

Pour une rampe croissante de $-U_y/2$ à $+U_y/2$, la dérive due au champ appliqué est vers $-x$. Dans le cœur, le potentiel cesse d’être uniforme et les orbites typiques dérivent vers $-x$. Au bord inférieur, la rampe renforce la dérive de confinement. Au bord supérieur, elle la réduit. Si le confinement y garde la pente dominante, il subsiste une bande de dérive vers $+x$. On représente donc les lignes horizontales avec **centres dérivant vers la gauche au bord inférieur et dans le cœur, vers la droite dans la bande raide du bord supérieur**. Un niveau où la pente totale s’annule sépare les deux sens de dérive. Les lignes de niveau sont horizontales sur le schéma de principe suivant.

```text
y = Ly  ┌──────────────────────────────────┐
        │     ↺ →      ↺ →      ↺ →       │  bord supérieur
        │──────────────────────────────────│  niveau de dérive nulle
        │     ← ↺      ← ↺      ← ↺       │  cœur incliné
        │     ← ↺      ← ↺      ← ↺       │  bord inférieur
y = 0   └──────────────────────────────────┘ → x
```

> [!PIEGE]
> Le signe du déplacement électronique se lit sur la pente totale du potentiel. Les valeurs imposées aux deux extrémités fixent la pente moyenne du potentiel appliqué. Pour connaître la pente en chaque point, il faut préciser son profil, par exemple la rampe du schéma type.

### Q62

> [!INDICATION]
> Multiplier la vitesse moyenne par la charge totale des porteurs par unité de surface. Réécrire le produit vectoriel en utilisant le gradient du potentiel.

#### Solution

Le flux de porteurs est obtenu avec la vitesse moyenne $\vec v_d$, la vitesse cyclotron ayant une moyenne nulle sur une révolution. La charge par unité de surface vaut $-en$ et $\vec E=-\nabla V$. On en déduit

$$\boxed{\vec j(\vec r)=-en(\vec r)\vec v_d(\vec r)}.$$

La vitesse s’écrit

$$\boxed{\vec v_d(\vec r)=\frac{\vec B\times\nabla V(\vec r)}{B^2}}.$$

> [!PIEGE]
> Le courant conventionnel est dirigé à l’opposé de la dérive électronique. L’unité de cette densité surfacique de courant est $\mathrm{A\,m^{-1}}$, ce qui permet d’intégrer sur la largeur de l’échantillon.

### Q63

> [!INDICATION]
> Prendre l’inverse de l’aire attribuée à un électron. Exprimer cette densité à l’aide de $h$, puis intégrer la projection normale à la section.

#### Solution

La règle de remplissage donne

$$n=\frac{1}{2\pi l_B^2}.$$

Avec $l_B^2=\hbar/(eB)$, il vient

$$n=\frac{eB}{h}.$$

Le courant à travers une section orientée suivant $\vec u_x$ vaut

$$I_x(x)=\int_0^{L_y}\vec j(x,y)\cdot\vec u_x\,dy.$$

D’où

$$\boxed{I_x(x)=-\frac{e^2B}{h}\int_0^{L_y}\vec v_d(x,y)\cdot\vec u_x\,dy}.$$

> [!METHODE]
> Deux étapes donnent le courant dans un modèle bidimensionnel. Calculer la densité à partir de l’aire par porteur, puis intégrer le flux de charge sur la ligne de coupe, ici de longueur $L_y$.

### Q64

> [!INDICATION]
> Exprimer la composante $x$ de la vitesse de dérive en fonction d’une dérivée partielle de $V$. Utiliser les valeurs aux deux extrémités de la section.

#### Solution

Comme $v_{d,x}=-\partial_y V/B$, l’intégrale se réduit à la différence de potentiel aux extrémités de la section.

$$I_x(x)=\frac{e^2}{h}\bigl[V(x,L_y)-V(x,0)\bigr].$$

Le confinement symétrique des deux bords contribue par la même valeur aux deux extrémités et le potentiel appliqué y diffère de $U_y$. Ainsi

$$\boxed{I_x=\frac{e^2}{h}U_y}.$$

> [!METHODE]
> Si le confinement est représenté par des murs singuliers identiques, on peut calculer avec deux profils de hauteur finie égale, puis prendre la limite. La contribution commune s’annule avant le passage à la limite.

### Q65

> [!INDICATION]
> Repérer dans la matrice le coefficient qui relie le courant longitudinal à la tension transverse.

#### Solution

Pour $U_x=0$, la relation de Q64 identifie la conductance de Hall

$$\boxed{\sigma_{xy}=\frac{e^2}{h}}.$$

Avec les constantes du formulaire à un chiffre significatif,

$$\sigma_{xy}\simeq 6\times10^{-5}\ \mathrm{S}.$$

### Q66

> [!INDICATION]
> Regarder la direction du mouvement moyen dans le modèle sans désordre. Utiliser ensuite les symétries matricielles données.

#### Solution

Avec le potentiel fonction de $y$ seulement, la dérive selon $y$ est nulle. On obtient donc $I_y=0$ pour la tension transverse appliquée, ce qui impose $\sigma_{yy}=0$. Les symétries de l’énoncé donnent

$$\boxed{\boldsymbol\sigma=\frac{e^2}{h}\begin{pmatrix}0&1\\-1&0\end{pmatrix}}.$$

> [!METHODE]
> Dans $I_i=\sum_j\sigma_{ij}U_j$, le premier indice désigne la direction du courant et le second celle de la tension appliquée.

### Q67

> [!INDICATION]
> Inverser la matrice de conductance. Le carré de la matrice antisymétrique sans son facteur scalaire permet de trouver l’inverse directement.

#### Solution

Les deux lois matricielles impliquent $\boldsymbol\rho=\boldsymbol\sigma^{-1}$. On obtient

$$\boldsymbol\rho=\frac{h}{e^2}\begin{pmatrix}0&-1\\1&0\end{pmatrix}.$$

**Les résistances longitudinales $\rho_{xx}$ et $\rho_{yy}$ sont toutes deux nulles.**

> [!PIEGE]
> La relation entre résistance et conductance est une inversion de matrice. Même avec des termes diagonaux nuls, une réponse transverse non nulle suffit à rendre ces matrices inversibles.

**États de bord et rôle du désordre**

**Rappel de cours.** Dans le modèle des parois dures, la normale locale impose le changement de direction au choc. Dans le modèle continu, les lignes de niveau donnent les chemins des centres d’orbite et leur orientation se lit avec le gradient du potentiel. Dans les deux cas, l’étendue d’une trajectoire se juge en comparant son déplacement longitudinal à la taille de l’échantillon.

### Q68

> [!INDICATION]
> Utiliser les réflexions de Q60 sur les contours des obstacles. Comparer l’étendue d’un bord qui longe tout l’échantillon à celle d’un obstacle isolé.

#### Solution

À proximité du bord, tracer les arcs successifs de Q60 puis dévier la trajectoire aux points de rencontre avec le défaut, par réflexion sur ses normales locales. Après le contournement d’un défaut local, les arcs qui rejoignent le même bord reprennent leur sens de propagation initial. À chaque bord, le sens autorisé au loin reste fixé par $B$. **Une trajectoire de bord peut donc parcourir l’échantillon en longeant un bord malgré le défaut**, dans cette géométrie sans liaison vers le bord opposé.

Autour d’un îlot isolé, tracer les arcs qui rebondissent sur son contour. Tout arc issu d’un choc reste à une distance au plus égale à deux rayons cyclotron du point de choc. Une fois les chocs terminés, l’électron parcourt un cercle. **Les trajectoires associées à un îlot restent localisées au voisinage de cet îlot.** Le schéma de principe représente un défaut rattaché au bord supérieur et un îlot isolé.

```text
bord supérieur  ───────────┐     ┌──────────────
arcs cyclotron       ∪   ∪  └─∪─∪─┘   ∪   ∪  → x

volume                  ↺  [ îlot ]  ↺
```

> [!METHODE]
> Pour une paroi déformée, reconstruire chaque arc à partir de la normale au point d’impact. Pour établir la localisation autour d’un îlot, une borne géométrique sur la portée des arcs suffit, même si la trajectoire entière ne se ferme pas.

### Q69

> [!INDICATION]
> Dans le volume, chercher des courbes fermées autour d’extrema du potentiel. Aux bords, examiner l’effet d’une variation rapide du confinement dans la direction transverse.

#### Solution

Dans le modèle proposé, les **équipotentielles de bord** sont les lignes qui longent une paroi, ondulent sous l’effet de $V_{\text{imp}}$ et s’étendent le long de l’échantillon. Dans le cœur, les **équipotentielles de défaut isolé** sont des courbes fermées autour des bosses ou des creux du potentiel, avec des niveaux imbriqués. Pour identifier ces lignes sur le dessin, les suivre jusqu’à ce qu’elles se referment dans le volume ou qu’elles rejoignent les extrémités longitudinales. Le tracé précis n’est pas identifiable dans l’extraction textuelle.

> [!PIEGE]
> Dans un puits comme autour d’une bosse, les niveaux peuvent former des boucles. Le sens du gradient distingue les deux cas et permet d’orienter les flèches de dérive.

### Q70

> [!INDICATION]
> Poursuivre chaque début de trajectoire sur le niveau où il se trouve. À l’aide du gradient, orienter les tangentes dans le même sens que la dérive.

#### Solution

Les centres d’orbite suivent les lignes de niveau de Q69 avec la vitesse $\vec B\times\nabla V/B^2$. Sur une ligne de bord, la pente transverse du confinement domine les variations dues au désordre. Elle conserve donc le signe qui détermine $v_{d,x}$, et le centre **se propage le long du bord**, vers $-x$ en bas et vers $+x$ en haut avec le confinement de Q58. Un centre placé sur un niveau fermé du volume en fait le tour. L’électron reste dans son voisinage immédiat, à un rayon cyclotron près. **La trajectoire de volume est localisée.**

> [!METHODE]
> Pour orienter une boucle, pointer d’abord le côté des potentiels croissants. Pour $B>0$, la dérive s’obtient en tournant la direction de ce gradient d’un quart de tour dans le sens trigonométrique.

### Q71

> [!INDICATION]
> Imaginer la déformation des niveaux lorsqu’on ajoute un faible profil transverse. Identifier ceux qui peuvent transporter des électrons d’une extrémité de l’échantillon à l’autre.

#### Solution

Une faible tension incline le profil de potentiel. Un tracé typique comporte deux familles de lignes ondulées longeant les bords, dont les niveaux sont décalés par la tension, et des boucles déformées dans le cœur autour des extrema de $V_{\text{imp}}$.

```text
bord supérieur  ┌─────────────────────────┐
                │ ~~~~~~~~→~~~~~~~~~~~~~~ │
                │   ( ( ) )      ( )      │
                │ ~~~~~~~~~~~~~←~~~~~~~~~ │
bord inférieur  └─────────────────────────┘ → x
```

Tant que le désordre maintient les lignes du volume fermées aux niveaux considérés, ces boucles ne relient pas les contacts longitudinaux. **La conduction nette est portée par les trajectoires étendues des bords.**

> [!PIEGE]
> Une boucle dans le volume peut porter un courant local. Ses traversées d’une ligne de coupe dans les deux sens se compensent pour le transport à grande distance.

### Q72

> [!INDICATION]
> Appliquer à nouveau Q64 au potentiel total, y compris le désordre. Comparer les valeurs du potentiel sur les contacts.

#### Solution

Sous les hypothèses de validité de l’équation (22), le même calcul donne

$$I_x(x)=\frac{e^2}{h}\int_0^{L_y}\partial_y V(x,y)\,dy.$$

L’intégrale ne dépend que des potentiels aux deux contacts, respectivement $-U_y/2$ et $+U_y/2$. Ainsi

$$I_x=\frac{e^2}{h}U_y.$$

**La conductance de Hall garde la valeur $e^2/h$** dans ce modèle.

> [!METHODE]
> L’intégrale d’un gradient entre deux contacts dépend des valeurs de potentiel aux contacts. Cette réduction permet de conclure directement, même lorsque la distribution du courant local est difficile à tracer.

## Troisième partie — Effet Faraday dans un échantillon de Hall

**Rappel de cours.** Une onde plane transverse qui se propage selon $z$ possède deux composantes indépendantes. Lorsqu'un matériau couple $E_x$ et $E_y$ par des termes antisymétriques, les polarisations circulaires diagonalisent ce couplage. La partie réelle d'un nombre d'onde règle l'avance de phase, tandis que sa partie imaginaire positive entraîne une atténuation avec la convention $e^{i(kz-\omega t)}$. Ici la rotation s'obtient en recombinant les deux composantes après traversée de l'échantillon.

### Q73

> [!INDICATION]
> Écrire la matrice de réponse aux composantes du champ. Pour la polarisation droite, exprimer $E_y$ en fonction de $E_x$ et vérifier que le courant conserve cette même relation entre composantes.

#### Solution

Le champ circulaire droit vérifie $E_y=-iE_x$. Le tenseur de conductivité surfacique est

$$\boldsymbol{\sigma}=\begin{pmatrix}\sigma_{xx}&\sigma_{xy}\\-\sigma_{xy}&\sigma_{xx}\end{pmatrix}$$

Sa multiplication par le vecteur des composantes du champ donne

$$j_x=(\sigma_{xx}-i\sigma_{xy})E_x$$

$$j_y=-ij_x$$

Le courant surfacique est réparti uniformément sur l'épaisseur $d$.

$$\boxed{\mathbf j_{\mathrm{3D}}=\frac{\sigma_{xx}-i\sigma_{xy}}{d}\,\mathbf E}$$

> [!METHODE]
> Une polarisation propre est une direction complexe du champ que le tenseur laisse inchangée à un facteur près. En choisissant cette direction, on remplace le calcul matriciel par une conductivité scalaire.

### Q74

> [!INDICATION]
> Écrire les quatre équations locales de Maxwell. Utiliser la neutralité pour la source scalaire et conserver le courant de conduction et le courant de déplacement comme sources distinctes.

#### Solution

On note $\mathbf b$ le champ magnétique de l'onde. Le champ statique uniforme appliqué est déjà pris en compte dans $\boldsymbol{\sigma}$. La charge volumique est nulle selon le modèle et les équations sont

$$\nabla\cdot\mathbf E=0$$

$$\nabla\cdot\mathbf b=0$$

$$\nabla\times\mathbf E=-\frac{\partial\mathbf b}{\partial t}$$

$$\nabla\times\mathbf b=\mu_0\frac{\sigma_{xx}-i\sigma_{xy}}{d}\,\mathbf E+\mu_0\varepsilon_0\frac{\partial\mathbf E}{\partial t}$$

> [!PIEGE]
> La neutralité locale annule la densité de charge. Un déplacement collectif des porteurs peut tout de même produire un courant volumique.

### Q75

> [!INDICATION]
> Appliquer un rotationnel à Maxwell-Faraday puis remplacer le rotationnel de $\mathbf b$ par Maxwell-Ampère. Vérifier aussi les deux équations de divergence.

#### Solution

Le champ électrique est transverse et ne dépend spatialement que de $z$, donc sa divergence est nulle. Maxwell-Faraday donne

$$\mathbf b=\frac{k}{\omega}\,\mathbf u_z\times\mathbf E$$

Le champ $\mathbf b$ est lui aussi transverse et de divergence nulle. En prenant le rotationnel de Maxwell-Faraday, on obtient

$$\Delta\mathbf E-\frac{1}{c^2}\frac{\partial^2\mathbf E}{\partial t^2}=\mu_0\frac{\partial\mathbf j_{\mathrm{3D}}}{\partial t}$$

Sur l'onde plane, $\Delta$ agit comme la multiplication par $-k^2$ et $\partial_t$ par celle par $-i\omega$. Avec $\mu_0c^2=1/\varepsilon_0$, la condition de compatibilité restante est

$$\boxed{\left(\frac{kc}{\omega}\right)^2=1+\frac{i}{\omega\varepsilon_0}\frac{\sigma_{xx}-i\sigma_{xy}}{d}}$$

> [!METHODE]
> Avant de substituer l'onde plane, le double rotationnel se réduit à $-\Delta\mathbf E$ grâce à la neutralité. Le signe de $i$ dans la dispersion dépend ensuite de la convention temporelle. Ici $\sigma_{xx}>0$ produit bien une décroissance dans le sens de propagation.

### Q76

> [!INDICATION]
> Poser $k=n_+ k_0$ dans la dispersion et développer le carré de $n_+$ au voisinage de 1. Faire apparaître $1/(\varepsilon_0 c)$ dans le coefficient.

#### Solution

On retient la branche de l'indice proche de $1$, avec $k_0=\omega/c$. Au premier ordre en $\sigma_{ij}Z_0/(k_0d)$, la dispersion donne

$$\boxed{n_+\simeq 1+\frac{i\sigma_{xx}Z_0}{2k_0d}+\frac{\sigma_{xy}Z_0}{2k_0d}}$$

$$Z_0=\frac{1}{c\varepsilon_0}$$

$$\boxed{Z_0\simeq 4\times10^2\,\Omega}$$

> [!PIEGE]
> La petite quantité est la correction complexe à l'indice. Une faible épaisseur $d$, à conductivité surfacique et fréquence données, augmente cette correction.

### Q77

> [!INDICATION]
> Refaire l'action de la matrice pour le vecteur de polarisation orthogonal à la polarisation droite. Repérer quel terme change de signe.

#### Solution

Pour la polarisation gauche, $\boldsymbol\varepsilon_-=(\mathbf u_x+i\mathbf u_y)/\sqrt2$. Cette polarisation est aussi conservée par le tenseur.

$$\mathbf j_{\mathrm{3D}}=\frac{\sigma_{xx}+i\sigma_{xy}}{d}\,\mathbf E$$

Le même calcul d'onde plane donne la dispersion

$$n_-^2=1+\frac{i}{\omega\varepsilon_0}\frac{\sigma_{xx}+i\sigma_{xy}}{d}$$

Sur la branche proche de $1$, l'indice vaut au premier ordre

$$\boxed{n_-\simeq 1+\frac{i\sigma_{xx}Z_0}{2k_0d}-\frac{\sigma_{xy}Z_0}{2k_0d}}$$

> [!METHODE]
> Comparer les deux modes avant de calculer le champ total. Pour les conductivités réelles considérées ici, leurs indices ont la même partie imaginaire, tandis que leurs parties réelles diffèrent.

### Q78

> [!INDICATION]
> Décomposer $\mathbf u_x$ sur les deux polarisations circulaires. Propager séparément les composantes de $0$ à $d$ avant de les recombiner.

> [!INDICATION]
> Mettre en facteur la propagation dans le vide et l'atténuation commune. Identifier ensuite les parties paire et impaire des deux facteurs de phase restants.

#### Solution

Avec $\boldsymbol\varepsilon_+=(\mathbf u_x-i\mathbf u_y)/\sqrt2$, la décomposition à l'entrée est

$$\mathbf u_x=\frac{\boldsymbol\varepsilon_++\boldsymbol\varepsilon_-}{\sqrt2}$$

La composante $\boldsymbol\varepsilon_\pm$ acquiert le facteur $e^{ik_0n_\pm d}$. Avec les indices linéarisés, on pose

$$\boxed{\eta=\frac{\sigma_{xx}Z_0}{2}}$$

$$\boxed{\theta=\frac{\sigma_{xy}Z_0}{2}}$$

Les facteurs des deux modes se ramènent ainsi à la forme

$$e^{ik_0n_\pm d}=e^{ik_0d}e^{-\eta}e^{\pm i\theta}$$

La recombinaison donne

$$\frac{e^{i\theta}\boldsymbol\varepsilon_++e^{-i\theta}\boldsymbol\varepsilon_-}{\sqrt2}=\cos\theta\,\mathbf u_x+\sin\theta\,\mathbf u_y$$

D'où le champ en sortie dans le modèle de propagation de l'énoncé

$$\boxed{\mathbf E(d,t)=E_0e^{i(k_0d-\omega t)}e^{-\eta}\mathbf u_\theta}$$

> [!PIEGE]
> L'angle est la moitié du déphasage relatif entre les deux modes. Son signe se vérifie en recombinant leurs composantes suivant $\mathbf u_y$ avec la convention de polarisation droite donnée.

### Q79

> [!INDICATION]
> Extraire le champ réel. Chercher si la direction du vecteur électrique varie avec le temps à la sortie.

#### Solution

Les conductivités sont prises réelles dans le modèle de cette question. Les composantes selon $x$ et $y$ ont le même facteur complexe et un rapport réel. **La polarisation reste linéaire et sa direction est tournée de l'angle $\theta$ de $\mathbf u_x$ vers $\mathbf u_y$ si $\sigma_{xy}>0$.** L'amplitude est multipliée par $e^{-\eta}$.

> [!METHODE]
> À amplitudes circulaires égales, le déphasage relatif fixe l'orientation de la polarisation linéaire. Des atténuations circulaires inégales donneraient en général une polarisation elliptique.

### Q80

> [!INDICATION]
> Remplacer la conductance transverse par sa valeur quantifiée dans la formule de rotation. Réécrire $h$ à l'aide de $\hbar$.

#### Solution

Dans le régime de Hall indiqué, $\eta=0$ et

$$\theta=\frac{1}{2c\varepsilon_0}\frac{e^2}{h}$$

Comme $h=2\pi\hbar$, on obtient

$$\boxed{\theta=\alpha}$$

> [!METHODE]
> Le produit d'une impédance et d'une conductance est sans dimension. Ici la conductance quantifiée du matériau et l'impédance du vide suffisent à fixer l'angle en radians.

### Q81

> [!INDICATION]
> Repérer la zone de plateau sur le tracé de conductance, puis lire l'ordonnée de la rotation à la même abscisse. Pour juger un écart de l'ordre du milliradian, examiner la précision des constantes.

#### Solution

Le plateau de conductance est centré près de $nh/(eB)=1$. À cette abscisse, il faut relever $\theta$ sur le graphique de droite et comparer la hauteur du plateau d'angle à $\alpha$, exprimée en milliradians. Avec les valeurs arrondies du formulaire, la prédiction est de l'ordre de $10^{-2}\,\mathrm{rad}$. La valeur usuelle de la constante de structure fine, $\alpha\simeq 1/137$, donne environ $7\,\mathrm{mrad}$ à un chiffre significatif. Elle se situe dans la fenêtre graduée de $6{,}5$ à $8\,\mathrm{mrad}$ reproduite par le texte. **L'échelle d'angle est donc compatible avec la prédiction.** Le tracé lui-même manque à l'extraction, ce qui laisse l'ordonnée exacte et l'écart expérimental indéterminés.

> [!METHODE]
> La charge élémentaire intervient au carré. L'arrondi du formulaire se répercute donc fortement sur l'estimation de $\alpha$, même si l'expression de l'angle est exacte dans le modèle.

## Bilan

- **Choisir un contour adapté.** Dans Q1–Q8, le disque enlacé par un cercle fixe le flux qui varie. Dans Q26, une circulation autour d'un flux confiné dépend de l'orientation du contour et reste constante sous déformation du parcours dans la région sans champ.
- **Identifier l'origine d'une périodicité.** Les franges de Young séparent une modulation rapide, fixée par l'écartement des fentes, d'une enveloppe, fixée par leur largeur. Un déphasage uniforme décale la modulation. Dans l'anneau, une variation de flux d'un quantum rétablit la même phase relative.
- **Distinguer les deux impulsions.** Le rayon classique se déduit de la force de Lorentz et de l'impulsion mécanique. La quantification porte sur l'impulsion canonique. Pour en déduire les niveaux d'énergie, il faut encore préciser la dispersion des porteurs.
- **Suivre le centre-guide et intégrer avant de conclure.** La dérive est tangente aux équipotentielles. En intégrant la densité de courant de Hall entre les bords, on ramène une loi locale à une différence de potentiel. Des trajectoires fermées peuvent porter un courant local tout en donnant une contribution nette nulle entre contacts.
- **Propager dans la base propre.** Dans Q73–Q81, chaque composante circulaire acquiert sa phase. L'angle de rotation est la moitié de leur déphasage relatif. Une atténuation commune conserve une polarisation linéaire.

Pour reprendre ces méthodes, revoir Stokes et les conventions d'orientation, la diffraction de Fraunhofer, le mouvement cyclotron et les polarisations d'une onde plane. Q16–Q19, Q34–Q36, Q54–Q56 et Q73–Q78 sont des enchaînements que l'on peut refaire indépendamment.
