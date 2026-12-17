# Mines-Ponts PC — Physique 2 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

« Voyage au cœur du Soleil » comporte 26 questions en trois parties indépendantes : équilibre magnétique à la surface du Soleil, propagation et résonance des ondes à l'intérieur de l'étoile, puis détermination des conditions centrales par un modèle polytropique. L'épreuve dure quatre heures, sans calculatrice.

## Partie I — La surface du Soleil

### Q1
#### Solution

La luminosité est la puissance rayonnée par toute la surface de la sphère. Le flux surfacique étant uniforme dans ce modèle de corps noir,

$$\boxed{L_\odot=4\pi R_\odot^2\sigma T_s^4}$$

Avec le rayon et la température de l'énoncé, le flux vaut environ $6{,}3\times10^7\ \mathrm{W\,m^{-2}}$, d'où **$L_\odot\simeq3{,}9\times10^{26}\ \mathrm W$**.

## I.A — Les taches solaires

### Q2
#### Solution

La densité de courant est la somme des courants de convection :

$$\boxed{\vec j=\sum_{i=1}^N n_iq_i\vec v_i}$$

Dans la somme des forces de Lorentz, le terme électrique est nul puisque $\sum_i n_iq_i=0$. Il reste

$$\mathrm d\vec F=(\vec j\times\vec B)\,\mathrm d\tau.$$

En régime stationnaire, $\mu_0\vec j=\vec\nabla\times\vec B$. Pour le champ axial donné, $\vec j=-B'(r)\hat u_\theta/\mu_0$. Ainsi,

$$\frac{\mathrm d\vec F}{\mathrm d\tau}=-\frac{B(r)B'(r)}{\mu_0}\hat u_r=-\vec\nabla\epsilon,$$

avec, à une constante près, la **pression magnétique**

$$\boxed{\epsilon=\frac{B^2}{2\mu_0}}$$

### Q3
#### Solution

L'équilibre mécanique s'écrit $\vec\nabla(p+\epsilon)=\rho_s\vec g$. Le champ de pesanteur est normal à la surface : **$p+B^2/(2\mu_0)$ est uniforme à altitude fixée**. Cette uniformité ne s'étend pas en altitude si l'on conserve le poids.

Le champ est négligeable à l'extérieur. Au centre de la tache, la pression magnétique vaut environ $9{,}9\times10^4\ \mathrm{Pa}$. Par conséquent,

$$\boxed{p_{\rm int}=p_{\rm ext}-\frac{B_{\rm int}^2}{2\mu_0}\simeq3{,}1\times10^4\ \mathrm{Pa}}$$

La composition et la masse volumique du plasma étant uniformes, le nombre total de particules par unité de volume est le même aux deux endroits. Pour le gaz parfait, $p/T$ est donc le même :

$$\boxed{T_{\rm int}=T_s\frac{p_{\rm int}}{p_{\rm ext}}\simeq1{,}3\times10^3\ \mathrm K}$$

### Q4
#### Solution

La loi de Stefan appliquée aux deux surfaces donne

$$\frac{\phi_{\rm int}}{\phi_{\rm ext}}=\left(1-\frac{B_{\rm int}^2}{2\mu_0p_{\rm ext}}\right)^4.$$

**Le rapport est d'environ $3{,}0\times10^{-3}$** : à aire égale, le centre de la tache rayonne environ $0{,}30\,\%$ de la puissance d'une zone normale dans ce modèle. La tache est sombre par contraste.

## I.B — Les boucles magnétiques

### Q5
#### Solution

Comme $B>0$ décroît avec $r$, la pression magnétique décroît vers l'extérieur. La force volumique $-\vec\nabla\epsilon$ est donc **radiale sortante** : prise isolément, elle tend à dilater le tube.

### Q6
#### Solution

L'approximation du cylindre très long donne l'invariance par translation axiale et par rotation. Tout plan méridien est un plan de symétrie du courant ; le champ créé lui est normal. Sur le cercle d'Ampère de rayon $r$, le champ est donc orthoradial et de norme constante. Le théorème d'Ampère donne

$$\boxed{\vec B_t(r)=\frac{\mu_0 I(r)}{2\pi r}\hat u_\theta}$$

Le courant à travers la couronne comprise entre $r$ et $r+\mathrm dr$ vaut $I'(r)\mathrm dr=2\pi rj_t(r)\mathrm dr$. Comme $\hat u_z\times\hat u_\theta=-\hat u_r$, on obtient

$$\boxed{\mathrm d\vec F_t=-\frac{\mu_0 I(r)I'(r)}{4\pi^2r^2}\,\mathrm d\tau\,\hat u_r}$$

Pour un courant $I$ positif et croissant, cette force est **dirigée vers l'axe** : c'est un effet de pincement.

### Q7
#### Solution

Notons $B_z=B(r)$ et $B_\theta=\mu_0 I(r)/(2\pi r)$ les composantes du champ total. Le courant total a pour composantes $j_\theta=-B'(r)/\mu_0$ et $j_z=j_t(r)$. La seule composante de $\vec j_{\rm tot}\times\vec B_{\rm tot}$ est radiale. L'équilibre entre dilatation et pincement impose

$$\boxed{j_\theta B_z-j_z B_\theta=0}$$

Ainsi $\vec j_{\rm tot}\times\vec B_{\rm tot}=\vec 0$ : **le courant total est colinéaire au champ total**. Il s'agit de l'équilibre des deux actions magnétiques, et non d'une propriété de tout plasma en équilibre sous un gradient de pression.

### Q8
#### Solution

Il faut abandonner **le tube rectiligne invariant par translation suivant $z$**, dont le champ axial a partout la même orientation. Avec $B_z>0$, même une ligne de champ hélicoïdale ne peut revenir couper le plan de départ. L'axe du tube réel est courbe et le champ a des composantes normales de signes opposés aux deux pieds.

Un changement de direction du vecteur vitesse suffit à constituer une accélération ; une boucle peut donc être courbe sans être variable dans le temps. Si c'est la **norme** de la vitesse qui varie, la force magnétique seule ne l'explique pas : il faut une force qui travaille, par exemple une force électrique.

## Partie II — Modes de vibration des étoiles

## II.A — Ondes acoustiques dans un fluide à une dimension

### Q9
#### Solution

On suppose le fluide parfait, sans force volumique axiale, initialement homogène et au repos. La perturbation, unidimensionnelle, est de faible amplitude et isentropique. On pose $p=p_0+p_1$, $\rho=\rho_0+\rho_1$ et $v=v_1$. On néglige les produits de perturbations. Les trois relations sont :

- conservation de la masse, $\partial_t\rho+\partial_x(\rho v)=0$, d'où $\partial_t\rho_1+\rho_0\partial_xv_1=0$ ;
- équation d'Euler, $\rho(\partial_t v+v\partial_xv)=-\partial_xp$, d'où $\rho_0\partial_t v_1=-\partial_xp_1$ ;
- équation d'état sur l'isentrope passant par l'équilibre, d'où $\rho_1=\rho_0\chi_Sp_1$ au premier ordre.

On dérive la continuité en temps et l'équation d'Euler en espace pour éliminer $v_1$. Il vient

$$\boxed{\partial_x^2p_1-\rho_0\chi_S\,\partial_t^2p_1=0}$$

La célérité est donc **$c=1/\sqrt{\rho_0\chi_S}$**.

### Q10
#### Solution

La paroi rigide impose $v_1(0,t)=0$. À l'ouverture idéale, la pression est imposée par l'extérieur à la valeur $p_0$, donc $p_1(L,t)=0$.

On cherche les modes stationnaires de l'équation d'onde par séparation des variables. À la pulsation $\omega$, les facteurs temporel et spatial sont sinusoïdaux. Par choix de l'origine des temps, on peut écrire, avec $P$ une amplitude de perturbation,

$$p_1=P\cos(\omega t)\cos(kx+\phi).$$

La substitution dans l'équation d'onde donne $\omega^2=c^2k^2$. L'équation d'Euler intégrée en temps, sans écoulement permanent, donne

$$v_1=\frac{Pk}{\rho_0\omega}\sin(\omega t)\sin(kx+\phi).$$

La condition en $0$ impose $\sin\phi=0$ : on prend $\phi=0$ en absorbant un signe dans $P$. La condition en $L$ impose $kL=(n+1/2)\pi$. En numérotant le fondamental par $n=0$,

$$\boxed{f_n=\frac{(2n+1)c}{4L}\qquad(n=0,1,2,\ldots)}$$

Les fréquences sont les multiples impairs du fondamental. **L'écart est constant : $\Delta f=c/(2L)$.**

### Q11
#### Solution

Les profils spatiaux signés de pression et de vitesse sont respectivement $\cos(k_nx)$ et $\sin(k_nx)$. On les représente normalisés à leurs amplitudes spatiales, à un instant tel que $\omega_nt=\pi/4$ pour chaque mode. Chaque flèche du schéma représente un quart de sinusoïde ; le trait plein désigne la pression, le pointillé la vitesse.

```text
n = 1     (kL = 3π/2)
x/L       0           1/3         2/3          1
p        +1 ━━━↘━━━    0 ━━━↘━━━   −1 ━━━↗━━━    0
v         0 ┄┄┄↗┄┄┄   +1 ┄┄┄↘┄┄┄    0 ┄┄┄↘┄┄┄   −1

n = 2     (kL = 5π/2)
x/L       0           1/5         2/5         3/5         4/5          1
p        +1 ━━━↘━━━    0 ━━━↘━━━   −1 ━━━↗━━━    0 ━━━↗━━━   +1 ━━━↘━━━    0
v         0 ┄┄┄↗┄┄┄   +1 ┄┄┄↘┄┄┄    0 ┄┄┄↘┄┄┄   −1 ┄┄┄↗┄┄┄    0 ┄┄┄↗┄┄┄   +1
```

Un nœud de pression est un ventre de vitesse et réciproquement. Les facteurs temporels des deux ondes sont en quadrature.

## II.B — Ondes mécaniques dans une étoile

### Q12
#### Solution

Posons $f=\omega/(2\pi)$. Avec les définitions de l'énoncé, $2\pi S_\ell=ck_h$. Si $f\gg N$, le premier facteur entre parenthèses de $k_r^2$ se réduit à $1$ :

$$k_r^2\simeq\frac{\omega^2}{c^2}-k_h^2.$$

Dans la région de propagation, $k_r$ est la racine positive de cette expression. On retrouve la dispersion acoustique locale :

$$\boxed{\omega^2\simeq c^2k^2}$$

La dépendance radiale est localement oscillante si $k_r^2>0$, soit **$f>S_\ell$** dans ce régime. Elle est évanescente si $k_r^2<0$ ; un zéro séparant ces régions est un point de retournement.

Pour $f=1\ \mathrm{mHz}$ et $\ell=5$, on trace l'horizontale $f=10^{-3}\ \mathrm{Hz}$ sur la figure 2 et on retient la zone où elle est au-dessus de $S_5$ et de $N$ (branche acoustique). À une frontière fixée par Lamb, $S_5(r_i)=\sqrt{30}\,c(r_i)/r_i=f$. Si la zone atteint la surface, $r_2=R_\odot$. **Les abscisses des intersections ne sont pas lisibles dans l'extrait** : l'intervalle numérique ne peut pas être mesuré.

### Q13
#### Solution

Si $f\gg S_\ell$ et $f\gg N$, alors $k_r\simeq\omega/c(r)$. Définissons le temps de traversée radiale

$$\beta=\int_{r_1}^{r_2}\frac{\mathrm dr}{c(r)}.$$

La condition de résonance devient $\omega\beta\simeq\pi(n+\alpha_p)$, donc

$$\boxed{f_{n,p}\simeq\frac{n+\alpha_p}{2\beta}}$$

À cavité pratiquement inchangée, **$\Delta f_p\simeq1/(2\beta)$ est indépendant de $n$**. Cette loi est asymptotique : au voisinage d'un point de retournement, $k_r$ s'annule et l'un des rapports supposés petits ne l'est plus. Les bornes de la cavité peuvent aussi dépendre de la fréquence.

### Q14
#### Solution

Pour $f\ll S_\ell$ et $\ell\ne0$, l'expression donnée devient

$$k_r^2\simeq k_h^2\left(\frac{N^2}{f^2}-1\right).$$

Il faut donc **$f<N$ dans une région stable**, en plus de l'hypothèse sur $S_\ell$. Sur la figure 2, la cavité est la partie où le profil de $N$ est au-dessus de l'horizontale de fréquence choisie, sous réserve de la condition de Lamb. Elle se situe dans l'intérieur radiatif stable, et non dans l'enveloppe convective où la flottabilité n'assure pas ce rappel. Si $f$ augmente, la région admissible se réduit ; si $f\geq\max N$, il n'y a plus de propagation de ce type. Aucune borne chiffrée n'est lisible sur l'extrait.

Déplaçons vers l'extérieur une parcelle de volume $V$ d'une petite distance $\eta$. Elle suit une adiabatique tout en s'ajustant à la pression ambiante. Son excès de masse volumique sur le milieu d'arrivée vaut, au premier ordre,

$$\rho_{\rm par}-\rho_{\rm amb}=\rho_0\left(\frac{p_0'}{\gamma p_0}-\frac{\rho_0'}{\rho_0}\right)\eta.$$

La poussée de pression est dirigée vers l'extérieur, le poids vers l'intérieur ; leur résultante radiale vaut $-gV(\rho_{\rm par}-\rho_{\rm amb})$. Quand le terme entre parenthèses est positif, la parcelle soulevée est trop dense et redescend. **La flottabilité en milieu stratifié stable est la force de rappel.**

### Q15
#### Solution

Si l'on a de plus $f\ll N$, alors $k_r\simeq k_h N/f$. Posons

$$J_\ell=\int_{r_3}^{r_4}k_h(r)N(r)\,\mathrm dr.$$

La résonance impose $J_\ell/f_{n,g}\simeq\pi(n+\alpha_g)$. La fréquence varie comme $1/(n+\alpha_g)$, mais la période vaut

$$\boxed{T_{n,g}=\frac{1}{f_{n,g}}\simeq\frac{\pi(n+\alpha_g)}{J_\ell}}$$

À degré et cavité fixés, **ce sont les périodes qui sont régulièrement espacées**, avec

$$\boxed{\Delta T_g\simeq\frac{1}{2\sqrt{\ell(\ell+1)}\displaystyle\int_{r_3}^{r_4} N(r)\,\frac{\mathrm dr}{r}}}$$

### Q16
#### Solution

Dans un fluide parfait homogène, la force acoustique est le gradient de la surpression changé de signe. Pour une onde plane progressive, ce gradient est normal aux fronts d'onde. L'équation d'Euler donne, en amplitudes complexes, $\rho_0\omega\vec v_1=p_1\vec k$. **L'onde acoustique est longitudinale** : le fluide oscille suivant la direction de propagation de la phase.

### Q17
#### Solution

La dispersion de Q14 s'écrit localement $\omega\simeq 2\pi N k_h/k$. En dérivant par rapport aux composantes du vecteur d'onde à position fixée, on trouve

$$\vec v_g\simeq\frac{2\pi N k_r}{k^3}\left(-k_h\hat u_r+k_r\hat u_\theta\right).$$

Ainsi **$\vec v_g\cdot\vec k=0$** : le transport d'énergie est perpendiculaire à la propagation de la phase. Les ondes internes de gravité sont **transversales à l'ordre de l'approximation locale de basse fréquence** : le mouvement, très peu compressif à cet ordre, vérifie $\vec k\cdot\vec v_1\simeq0$. Cette dernière propriété concerne la polarisation du fluide ; en général, elle ne se déduit pas de la seule direction de la vitesse de groupe.

### Q18
#### Solution

On attend les **modes $p$ aux fréquences élevées**, notamment dans la fenêtre de quelques millihertz (graduations de $2$ à $4\ \mathrm{mHz}$), et les **modes $g$ aux basses fréquences**, telles celles de la fenêtre vers $2{,}2\times10^{-4}\ \mathrm{Hz}$. Les fenêtres détaillées ne sont pas des bornes universelles des deux familles.

**Les modes $p$ sont les plus visibles en surface** : leur cavité s'étend vers les couches externes. Les modes $g$, piégés dans l'intérieur stable, sont évanescents dans l'enveloppe convective et donnent un signal de surface beaucoup plus faible. La théorie rend ainsi compte de la différence de visibilité et prévoit un peigne approximativement régulier en fréquence pour les modes $p$ de même degré. Pour tester les modes $g$, il faudrait comparer des **périodes** de plusieurs modes identifiés. Les tracés du spectre ne sont pas conservés assez finement dans l'extrait pour mesurer un espacement ou identifier une raie $g$ avec certitude.

## Partie III — Modèle polytropique du Soleil

### Q19
#### Solution

Par symétrie sphérique, le champ gravitationnel est radial et sa norme $g(r)$ est constante sur une sphère centrée. Le théorème de Gauss pour la gravitation donne un flux sortant $-4\pi GM(r)$, d'où

$$\boxed{\vec g(r)=-\frac{GM(r)}{r^2}\hat u_r}$$

La statique des fluides, $\vec\nabla p=\rho\vec g$, s'écrit

$$\boxed{\frac{\mathrm dp}{\mathrm dr}=-\rho(r)\frac{GM(r)}{r^2}}$$

### Q20
#### Solution

En substituant $\rho=\rho_c\Psi^n$ dans $p=K\rho^{1+1/n}$, on obtient $p=K\rho_c^{1+1/n}\Psi^{n+1}$. Ainsi,

$$\boxed{p=p_c\Psi^{n+1}}$$

avec **$p_c=K\rho_c^{1+1/n}$**.

### Q21
#### Solution

La masse contenue dans la coquille sphérique de rayon $r$ et d'épaisseur $\mathrm dr$ est $4\pi r^2\rho(r)\,\mathrm dr$ au premier ordre. C'est l'accroissement de la masse intérieure, donc

$$\boxed{\frac{\mathrm dM}{\mathrm dr}=4\pi r^2\rho(r)}$$

### Q22
#### Solution

Pour $n>0$, **$\Psi(0)=1$** par définition de $\rho_c$ et **$\Psi(\xi_s)=0$** à la surface libre, où la pression et donc la densité s'annulent. La régularité au centre impose aussi $\Psi'(0)=0$.

On multiplie l'équation de Q19 par $r^2/\rho$, puis on dérive et on utilise Q21 :

$$\frac{1}{r^2}\frac{\mathrm d}{\mathrm dr}\left(\frac{r^2}{\rho}\frac{\mathrm dp}{\mathrm dr}\right)=-4\pi G\rho.$$

Or $(1/\rho)\,\mathrm dp/\mathrm dr=(n+1)K\rho_c^{1/n}\,\mathrm d\Psi/\mathrm dr$. Le passage à $r=r_0\xi$ fait apparaître un facteur $1/r_0^2$ devant l'opérateur différentiel. En prenant

$$\boxed{r_0=\left(\frac{(n+1)K}{4\pi G}\rho_c^{1/n-1}\right)^{1/2}}$$

on obtient l'équation de Lane-Emden :

$$\boxed{\frac{1}{\xi^2}\frac{\mathrm d}{\mathrm d\xi}\left(\xi^2\frac{\mathrm d\Psi}{\mathrm d\xi}\right)+\Psi^n=0}$$

### Q23
#### Solution

L'équilibre hydrostatique donne $M(r)=-r^2(\mathrm dp/\mathrm dr)/(G\rho)$. En utilisant la relation de Q22 et la définition de $r_0$,

$$M(r)=-4\pi r_0^3\rho_c\,\xi^2\Psi'(\xi).$$

À la surface, on égale cette masse à $(4\pi/3)(r_0\xi_s)^3\bar\rho$. Il vient

$$\boxed{\rho_c=-\frac{\xi_s}{3\Psi'_s}\bar\rho}$$

La pente $\Psi'_s$ est négative, comme l'exige la positivité de la masse.

### Q24
#### Solution

La masse volumique moyenne vaut $\bar\rho=3M_\odot/(4\pi R_\odot^3)\simeq1{,}4\times10^3\ \mathrm{kg\,m^{-3}}$. Le facteur de concentration fourni est $112$, d'où

$$\boxed{\rho_c=112\bar\rho\simeq1{,}6\times10^5\ \mathrm{kg\,m^{-3}}}$$

Pour $n=10/3$, l'exposant de la loi de pression est $1{,}3$. Il faut prendre l'ordonnée de la courbe $x^{1,3}$ de la figure 4 à l'abscisse $\rho_c$ en unités SI. La fonction étant connue, on peut évaluer cette ordonnée même sans son tracé : environ $5{,}6\times10^6$ avec la valeur non arrondie de $\rho_c$. Ainsi,

$$\boxed{p_c=K\rho_c^{1+1/n}\simeq2{,}3\times10^{16}\ \mathrm{Pa}}$$

### Q25
#### Solution

Les charges du proton, du noyau d'hélium et de l'électron sont respectivement $+e$, $+2e$ et $-e$. En divisant l'équation de neutralité par la charge élémentaire puis par le nombre total de particules, on trouve

$$\boxed{x_e=x_p+2x_{\rm He}}$$

Notons $\mathcal M$ la masse molaire du mélange. On néglige la masse des électrons et on assimile la masse d'un noyau d'hélium 4 à quatre masses de proton. Dans une mole de particules, la masse d'hélium est $4M_p x_{\rm He}=Y\mathcal M$ et celle d'hydrogène est $M_px_p=(1-Y)\mathcal M$. La somme des fractions en nombre, compte tenu de la neutralité, impose $1=2x_p+3x_{\rm He}$. Par substitution,

$$\boxed{\mathcal M=\frac{4M_p}{8-5Y}\simeq6{,}1\times10^{-4}\ \mathrm{kg\,mol^{-1}}}$$

L'équation du gaz parfait prend la forme $p_c=\rho_c RT_c/\mathcal M$. On en déduit

$$\boxed{T_c=\frac{\mathcal M K}{R}\rho_c^{1/n}\simeq1{,}1\times10^7\ \mathrm K}$$

### Q26
#### Solution

Ce sont des **réactions de fusion thermonucléaire**, dont le bilan est la transformation d'hydrogène en hélium avec libération d'énergie. La température centrale obtenue est inférieure à $20\ \mathrm{MK}$ : **la chaîne proton-proton (PP) domine dans le Soleil**.

## Bilan

Le modèle de surface relie le déficit de pression thermique d'une tache à la pression magnétique. À l'intérieur de l'étoile, deux lois de résonance se distinguent : espacement approximativement constant en **fréquence** pour les modes $p$, en **période** pour les modes $g$ de degré fixé. Le polytrope conduit à une température centrale de l'ordre de dix millions de kelvins, dans le domaine de prédominance de la chaîne PP.
