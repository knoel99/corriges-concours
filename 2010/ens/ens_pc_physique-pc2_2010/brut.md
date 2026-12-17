# ENS PC — Physique PC2 2010 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L’épreuve commune aux ENS de Lyon et de Cachan dure cinq heures, sans calculatrice. Elle étudie la limite de résolution d’un microscope et deux façons de la dépasser. La partie A établit la limite de diffraction. La partie B décrit les échanges d’énergie entre le rayonnement et la matière. La partie C étudie la déplétion de fluorescence par émission stimulée (STED) et la partie D la localisation de molécules photoactivées (PALM).

Les quarante-quatre questions sont présentées dans l’ordre de l’épreuve avec leur repère d’origine.

## Partie A — Diffraction et formation d’une image

### Q1

**A.1.1.a — Intensité dans le plan focal**

#### Solution

On pose $k=2\pi/\lambda$ et $\operatorname{sinc}(u)=\sin(u)/u$, prolongée par continuité en zéro. Dans le plan de la pupille, la phase incidente est $k(\alpha_i x+\beta_i y)$. Dans le plan focal image, le noyau de diffraction ajoute la phase $-k(Xx+Yy)/f'$, à une phase indépendante de $(x,y)$ près. L’amplitude complexe s’écrit avec un facteur $C$ indépendant de $(x,y)$, de module constant dans l’approximation paraxiale.

$$
\mathcal A(X,Y)=C\int_{-a/2}^{a/2} e^{ik(\alpha_i-X/f')x}\,\mathrm dx
\int_{-a/2}^{a/2} e^{ik(\beta_i-Y/f')y}\,\mathrm dy.
$$

En intégrant et en prenant le module carré, on obtient

$$
\boxed{I(X,Y)=I_0
\operatorname{sinc}^{2}\!\left[\frac{\pi a}{\lambda}\left(\frac{X}{f'}-\alpha_i\right)\right]
\operatorname{sinc}^{2}\!\left[\frac{\pi a}{\lambda}\left(\frac{Y}{f'}-\beta_i\right)\right].}
$$

### Q2

**A.1.1.b — Frontière de la tache centrale**

#### Solution

Le maximum est atteint quand les deux arguments des sinus cardinaux s’annulent. Ses coordonnées sont

$$
(X_0,Y_0)=(f'\alpha_i,f'\beta_i).
$$

De part et d’autre du centre, le premier zéro de chaque facteur survient pour un argument de valeur absolue $\pi$. La frontière noire est donc le périmètre d’un carré centré en $(X_0,Y_0)$, dont les côtés sont parallèles aux axes. Sa largeur dans chacune des deux directions vaut

$$
\boxed{\ell=\frac{2\lambda f'}{a}.}
$$

### Q3

**A.1.1.c — Translation de la pupille**

#### Solution

La translation de la pupille d’un vecteur transverse $\vec s_\perp$ multiplie l’amplitude par une phase. Avec $\vec k_{i,\perp}=k(\alpha_i,\beta_i)$ et $\vec k_\perp=k(X,Y)/f'$, ce facteur vaut

$$
e^{i(\vec k_{i,\perp}-\vec k_\perp)\cdot\vec s_\perp}.
$$

Une translation axiale ajoute une phase incidente uniforme et modifie, pour chaque direction diffractée, la phase de propagation jusqu’à la lentille. Ces facteurs sont de module un. **L’intensité et la largeur de la tache sont inchangées** dans ce modèle, tant que le faisceau transmis demeure admis par la lentille.

### Q4

**A.1.1.d — Pupille circulaire**

#### Solution

La demi-ouverture angulaire du premier anneau sombre est $1{,}22\lambda/D$. Sous Gauss, une petite déviation angulaire par rapport à la direction incidente donne un déplacement focal égal à cette déviation multipliée par $f'$. Le rayon autour de l’image géométrique est donc

$$
\boxed{r=1{,}22\frac{\lambda f'}{D}.}
$$

### Q5

**A.1.2.a — Focalisation avec une grande ouverture**

#### Solution

Notons $\mathcal L(U,V)$ le chemin optique du rayon de $U$ à $V$, et $\delta=\overline{F'M}$ le déplacement transversal orienté vers le haut sur la figure 2. Pour le faisceau incliné d’un angle signé $\beta$, $P$ et $Q$ appartiennent au même front d’onde. D’après le théorème de Malus,

$$
\mathcal L(O,M)-\mathcal L(P,M)=\overline{OQ}.
$$

La projection sur la direction incidente donne

$$
\overline{OQ}=\frac{D}{2}\sin\beta.
$$

À incidence normale, $\mathcal L(O,F')=\mathcal L(P,F')$. Par retour inverse, le premier ordre de variation du chemin quand on déplace le point de départ de $F'$ à $M$ est donné par sa projection sur le rayon initial en air. Le changement du tracé du rayon à extrémités fixées contribue seulement au second ordre, par stationnarité du chemin optique. Le rayon axial est orthogonal à $\overrightarrow{F'M}$, tandis que le rayon marginal donne la projection $F'N$ sur la figure.

$$
\mathcal L(O,M)=\mathcal L(O,F')+O(\beta^2).
$$

$$
\mathcal L(P,M)=\mathcal L(P,F')-\delta\sin\theta_m+O(\beta^2).
$$

Il vient, au premier ordre en $\beta$,

$$
\boxed{\delta\sin\theta_m\simeq\frac{D}{2}\beta.}
$$

### Q6

**A.1.2.b — Rayon du premier anneau noir**

#### Solution

En reprenant Q5 à une hauteur quelconque dans la pupille, la variation du chemin optique près du foyer est proportionnelle à la projection de cette hauteur sur la direction de déplacement. On retrouve donc la rampe de phase de la diffraction par un disque, à l’angle équivalent $\beta\simeq 2r\sin\theta_m/D$. Le premier zéro correspond à $\beta_1\simeq 1{,}22\lambda/D$, petit puisque $\lambda\ll D$. Il vient

$$
\boxed{r\simeq\frac{0{,}61\lambda}{\sin\theta_m}.}
$$

Un stigmatisme conservé pour des rayons émergents fortement inclinés permet d’augmenter $\sin\theta_m$ et de rétrécir la tache. La borne idéale dans l’air correspond à $\sin\theta_m=1$.

$$
\boxed{r_{\min}=0{,}61\lambda.}
$$

### Q7

**A.1.2.c — Profil de la face de sortie**

#### Solution

Les points $H$ et $K$ appartiennent à un même front d’onde incident. Le stigmatisme en $F'$ et le théorème de Malus imposent

$$
\mathcal L(H,F')=\mathcal L(K,F').
$$

L’entrée plane est franchie en incidence normale. Après suppression du trajet commun dans l’air avant cette face, le trajet axial et celui qui sort en $I(\rho,z)$ donnent

$$
ne+(\phi-e)=nz+\sqrt{(\phi-z)^2+\rho^2}.
$$

Posons $d=\phi-e>0$ et $u=e-z$. L’équation à satisfaire est

$$
\sqrt{(d+u)^2+\rho^2}=d+nu.
$$

En élevant au carré, puis en complétant le carré en $u$, on obtient

$$
\rho^2=(n-1)u\bigl[2d+(n+1)u\bigr].
$$

$$
\frac{\left(u+\dfrac{d}{n+1}\right)^2}{\left(\dfrac{d}{n+1}\right)^2}
-\frac{\rho^2}{d^2\dfrac{n-1}{n+1}}=1.
$$

La face de sortie est **la partie de la nappe de l’hyperboloïde de révolution à deux nappes qui passe par le sommet axial $z=e$**. Cette branche satisfait l’équation avant élévation au carré.

### Q8

**A.2.1.a — Tache d’un point axial**

#### Solution

$L_1$ transforme l’onde issue de son foyer objet $A$ en onde plane axiale. Après la pupille circulaire, $L_2$ forme une **tache d’Airy** centrée au foyer image $A'$, avec un disque central lumineux et des anneaux concentriques alternés. Le premier anneau sombre a pour rayon

$$
\boxed{r=1{,}22\frac{\lambda f'_2}{D}.}
$$

### Q9

**A.2.1.b — Images de deux points**

#### Solution

Choisissons un axe transverse orienté de $A$ vers $B$. Le faisceau collimaté par $L_1$ depuis $B$ a pour inclinaison $\beta_B\simeq-AB/f'_1$. $L_2$ le focalise dans son plan focal image, à l’ordonnée $f'_2\beta_B$. Les deux disques centraux ont le même rayon $r$.

| Plan | Repère axial | Point décentré | Disques centraux |
|---|---|---|---|
| Objet de $L_1$ | $A$ à l’ordonnée zéro | $B$ à l’ordonnée $AB$ | |
| Image de $L_2$ | $A'$ à l’ordonnée zéro | $B'$ à l’ordonnée $-f'_2 AB/f'_1$ | Un disque de rayon $r$ autour de chacun des points $A'$ et $B'$ |

Les intervalles ci-dessous sont les coupes des disques centraux sur le même axe transverse image. Leur éventuel recouvrement dépend de la séparation entre les centres.

```text
Disque de B′        |--- r ---B′--- r ---|
Disque de A′                      |--- r ---A′--- r ---|
Axe transverse  -------------------------------------------->
```

La séparation est

$$
\boxed{A'B'=\frac{f'_2}{f'_1}AB.}
$$

### Q10

**A.2.1.c — Limite de résolution dans le plan objet**

#### Solution

À la limite du critère donné, le centre d’une tache tombe sur le premier anneau sombre de l’autre, soit $A'B'=r$. La séparation minimale ramenée au plan objet est

$$
\boxed{r_{\text{rés}}=1{,}22\frac{\lambda f'_1}{D}.}
$$

### Q11

**A.2.1.d — Lentille unique**

#### Solution

La lentille unique donne la même structure d’imagerie paraxiale de deux plans conjugués avec une pupille circulaire limitante. Notons $p$ et $p'$ les distances positives du centre de la lentille à $A$ et à $A'$. Le rayon image vaut $1{,}22\lambda p'/D$ et le grandissement en valeur absolue vaut $p'/p$. Les choix $p=f'_1$ et $p'=f'_2$ reproduisent la tache et le grandissement du système à deux lentilles. La focale de la lentille unique est alors $pp'/(p+p')$. Le seuil dans le plan objet est

$$
r_{\text{rés}}=1{,}22\frac{\lambda p}{D}.
$$

Pour le rayon marginal côté objet,

$$
\tan\theta_0=\frac{D}{2p}.
$$

D’où, en conditions de Gauss,

$$
\boxed{r_{\text{rés}}\simeq\frac{0{,}61\lambda}{\theta_0}.}
$$

**Pour améliorer la résolution, on accroît l’ouverture angulaire côté objet ou on réduit $\lambda$.**

### Q12

**A.2.2 — Résolution hors de l’approximation de Gauss**

#### Solution

Par retour inverse dans $L_1$, un point $B$ séparé de $A$ de la distance $AB$ produit un faisceau collimaté d’inclinaison $\beta$. Si $\theta_0$ est l’angle du rayon marginal côté objet, Q5 donne

$$
|\beta|\simeq\frac{2AB\sin\theta_0}{D}.
$$

$L_2$ transforme cette inclinaison en un écart image $f'_2|\beta|$. Son disque central conserve le rayon trouvé en Q8, donc le seuil angulaire vaut $1{,}22\lambda/D$. Pour le système à deux lentilles et la lentille équivalente de même ouverture angulaire côté objet, il vient

$$
\boxed{r_{\text{rés}}\simeq\frac{0{,}61\lambda}{\sin\theta_0}.}
$$

La meilleure résolution accessible à ce modèle dans l’air tend vers $0{,}61\lambda$.

### Q13

**A.2.3 — Ordres de grandeur à 500 nm**

#### Solution

Avec une lentille stigmatique hors Gauss exploitée à très grande ouverture, on peut atteindre quelques dixièmes de micromètre.

$$
\boxed{r_{\text{rés,min}}\simeq 3{,}1\times10^{-7}\,\mathrm m.}
$$

En conditions de Gauss, $r_{\text{rés}}\simeq 0{,}61\lambda/\theta_0$ est très supérieur à $\lambda$. À titre d’exemple, avec $\theta_0\simeq 0{,}10\,\mathrm{rad}$, on trouve **environ $3\,\mathrm{\mu m}$**. La valeur dépend de l’ouverture, qui n’est pas chiffrée dans cette question.

## Partie B — L’interaction matière-rayonnement

### Q14

**B.1.1 — Équation du mouvement**

#### Solution

Le nuage électronique porte la charge $-e$. La projection de la force électrique et de la force élastique selon $Oz$ donne

$$
\boxed{\ddot z+\omega_0^2z=-\frac em E(t).}
$$

### Q15

**B.1.2.a — Réponse à une impulsion résonante**

#### Solution

Le mouvement est nul avant l’impulsion. Sur $[0,\tau]$, la solution particulière donnée satisfait déjà les deux conditions initiales. À $t=\tau$, la force reste bornée, de sorte que $z$ et $\dot z$ se raccordent continûment. Pour $t>\tau$, l’évolution libre à partir de ces deux valeurs donne

$$
z(t)=z(\tau)\cos\!\bigl[\omega_0(t-\tau)\bigr]
+\frac{\dot z(\tau)}{\omega_0}\sin\!\bigl[\omega_0(t-\tau)\bigr].
$$

Avec $\alpha=eE_0/(2m\omega_0)$, les trois expressions sont

$$
\boxed{
z(t)=
\begin{cases}
0 & t<0,\\
-\alpha t\sin(\omega_0t) & t\in[0,\tau],\\
-\alpha\tau\sin(\omega_0t)-\dfrac{\alpha}{\omega_0}\sin(\omega_0\tau)
 \sin\!\bigl[\omega_0(t-\tau)\bigr] & t>\tau.
\end{cases}}
$$

### Q16

**B.1.2.b — Énergie après l’impulsion**

#### Solution

Après la coupure, l’énergie mécanique est constante et s’évalue avec les valeurs atteintes en $\tau$.

$$
\mathcal E=\frac m2\bigl[\dot z(\tau)^2+\omega_0^2 z(\tau)^2\bigr].
$$

En posant $u=\omega_0\tau$, la substitution de la solution forcée donne

$$
\mathcal E=\frac{m\alpha^2}{2}\bigl[u^2+2u\sin u\cos u+\sin^2u\bigr].
$$

Les deux derniers termes sont d’ordres au plus $u$ et $1$. Pour $\omega_0\tau\gg 1$,

$$
\boxed{\mathcal E\simeq\frac12 m\omega_0^2\alpha^2\tau^2.}
$$

### Q17

**B.1.3 — Désexcitation par le même champ**

#### Solution

Par linéarité, on ajoute le mouvement libre initial $z_m\sin(\omega_0t)$ à la solution de Q15. Pendant l’impulsion,

$$
z(t)=(z_m-\alpha t)\sin(\omega_0t).
$$

L’énergie de Q16 correspond à une amplitude libre $|z_m|\simeq\alpha\tau$. Après l’impulsion, on a

$$
z(t)=(z_m-\alpha\tau)\sin(\omega_0t)-\frac{\alpha}{\omega_0}\sin(\omega_0\tau)
 \sin\!\bigl[\omega_0(t-\tau)\bigr].
$$

Pour $z_m>0$, le terme dominant s’annule. L’amplitude restante est d’ordre $\alpha/\omega_0$ au plus, au lieu d’être d’ordre $\alpha\tau$. **L’énergie redevient nulle à l’ordre dominant**, avec une fraction résiduelle d’ordre au plus $(\omega_0\tau)^{-2}$ de l’énergie initiale. Le retour au repos est exact lorsque $\sin(\omega_0\tau)=0$ et $z_m=\alpha\tau$.

Pour $z_m<0$, les amplitudes s’ajoutent en valeur absolue. L’amplitude double approximativement et l’énergie quadruple. Le signe de $z_m$ représente ici la phase de l’oscillation initiale par rapport à l’excitation.

### Q18

**B.1.4 — Désexcitation d’un atome isolé**

#### Solution

Le dipôle électrique de l’atome, de moment $-ez\,\vec e_z$, oscille. **Le dipôle rayonne.** Le champ émis emporte de l’énergie électromagnétique. La perte d’énergie mécanique correspond à un amortissement radiatif, qui réduit progressivement l’amplitude du mouvement libre.

### Q19

**B.1.5 — Sens des échanges d’énergie**

#### Solution

1. **Absorption.** L’atome initialement au repos reçoit de l’énergie du champ. La sinusoïde est d’abord absente, puis son amplitude croît pendant l’impulsion. Les oscillations libres qui suivent ont une amplitude constante dans le modèle sans amortissement.
2. **Émission stimulée.** L’atome excité rend de l’énergie au champ appliqué. Il oscille avant l’impulsion et son amplitude décroît pendant celle-ci jusqu’au voisinage de zéro.
3. **Émission spontanée.** En l’absence de champ appliqué, l’atome perd son énergie par rayonnement. La sinusoïde est amortie et son amplitude tend vers zéro.

Les croquis figurent des oscillations de part et d’autre de l’axe horizontal. Dans les deux premiers, les repères $0$ et $\tau$ délimitent l’action du champ. Le nombre de périodes dessinées est schématique et la faible oscillation résiduelle du cas (2) est omise.

```text
(1) Absorption
 z
|                                      *       *       *       *
|                              *      * *     * *     * *     * *
|                      *      * *
|              **     * *
|--------+***-*--------------------------+------------------------> t
|                 ***
|                         ***     * *
|                                  *      * *     * *     * *
|                                          *       *       *
         0                               τ

(2) Émission stimulée
 z
|  *       *       *
| * *     * *     * *      *
|                         * *      *
|                                 * *     **
|----------------+--------------------------*-***+----------------> t
|                                     ***
|                     * *     ***
|     * *     * *      *
|      *       *
                 0                               τ

(3) Émission spontanée
 z
|
| **
|   *     **
|           *     ***     **
|+--------------------------*-*-*-***-***-***-***-***-***-***-***-> t
|             * *     ***      *
|     * *      *
|      *
|
 0
```

### Q20

**B.2.1 — Populations de deux niveaux**

#### Solution

Une absorption fait passer un atome du niveau 1 au niveau 2. Les émissions spontanée et stimulée produisent le transfert inverse. Les équations couplées sont

$$
\dot N_1=-\beta I N_1+(A+\beta I)N_2.
$$

$$
\dot N_2=\beta I N_1-(A+\beta I)N_2.
$$

En régime permanent, on annule l’une des deux dérivées et l’on utilise $N_1+N_2=N$.

$$
\boxed{N_1=N\frac{A+\beta I}{A+2\beta I}.}
$$

$$
\boxed{N_2=N\frac{\beta I}{A+2\beta I}.}
$$

### Q21

**B.2.2.a — Bilan de population du niveau 3**

#### Solution

Le pompage $E_0\to E_4$ alimente $E_3$ par la désexcitation rapide $E_4\to E_3$. Les deux émissions spontanées et l’émission stimulée $E_3\to E_2$ dépeuplent $E_3$. L’absorption depuis $E_2$ est négligeable sous l’hypothèse $N_2=0$.

$$
\boxed{\frac{\mathrm dN_3}{\mathrm dt}=\beta_{04} I_P N_0
-\bigl(A_{31}+A_{32}+\beta_{23}I_D\bigr)N_3.}
$$

### Q22

**B.2.2.b — Puissance de fluorescence**

#### Solution

Avec $N_0=N-N_3$, la stationnarité donne

$$
\boxed{N_3=\frac{N\beta_{04}I_P}{\beta_{04}I_P+A_{31}+A_{32}+\beta_{23}I_D}.}
$$

La transition spontanée $E_3\to E_1$ produit $A_{31}N_3$ photons par unité de temps, chacun d’énergie $h\nu_{13}$.

$$
\mathcal P=h\nu_{13}A_{31}N_3.
$$

$$
\mathcal P_0=\frac{h\nu_{13}A_{31}N\beta_{04}I_P}{\beta_{04}I_P+A_{31}+A_{32}}.
$$

En normalisant par cette puissance sans déplétion, on obtient

$$
\boxed{\mathcal P=\mathcal P_0\frac{I_S}{I_S+I_D}.}
$$

$$
\boxed{I_S=\frac{\beta_{04}I_P+A_{31}+A_{32}}{\beta_{23}}.}
$$

Le laser de déplétion **vide le niveau $E_3$** par émission stimulée vers $E_2$ et réduit ainsi la puissance de la raie de fluorescence. À pompage fixé, $I_D=I_S$ divise cette puissance par deux.

## Partie C — Microscopie STED

### Q23

**C.1.1.a — Champ en sortie du déphaseur**

#### Solution

La lame introduit le supplément de chemin optique $(n-1)e=\lambda_D/2$. Le déphasage correspondant est $\pi$ et le facteur complexe vaut $-1$. Dans l’ouverture,

$$
\boxed{s_i(x,t)=
\begin{cases}
-s_0(t) & x\in(-a/2,0),\\
s_0(t) & x\in(0,a/2).
\end{cases}}
$$

La valeur sur la ligne séparant les deux moitiés est sans effet sur l’intégrale de diffraction.

### Q24

**C.1.1.b — Profil diffracté par les deux demi-fentes**

#### Solution

Posons $q=2\pi X/(\lambda_D f'_1)$. Dans le plan focal, à un facteur commun près, l’amplitude résulte de la différence des deux intégrales sur les demi-fentes.

$$
\mathcal A(X)\propto\int_0^{a/2}e^{-iqx}\,\mathrm dx
-\int_{-a/2}^{0}e^{-iqx}\,\mathrm dx.
$$

La différence vaut $-ia\sin^2(u)/u$, avec

$$
u(X)=\frac{\pi aX}{2\lambda_D f'_1}.
$$

Le module carré donne

$$
\boxed{I_D(X)=I_1\left(\frac{\sin^2 u(X)}{u(X)}\right)^2.}
$$

Le profil est pair. Il s’annule au centre et pour les abscisses $X=2m\lambda_D f'_1/a$, avec $m$ entier non nul. Les deux lobes principaux ont leurs sommets à $u=\pm u_*$, où $u_*$ est la racine de $\tan u_*=2u_*$ dans $(0,\pi/2)$. Ils sont ainsi situés vers $X=\pm 0{,}74\,\lambda_D f'_1/a$. Hors de ces lobes, les maxima secondaires décroissent sous une enveloppe proportionnelle à $1/u^2$.

```text
I_D
 |
 |                   **       **
 |                  *  *     *  *
 |
 |                 *             *
 |                      *   *
 |                *               *
 |     ***       *       * *       *       ***
 +---------*-------------*-------------*---------> X
         -2L             0             2L
```

L’échelle horizontale est fixée par $L=\lambda_D f'_1/a$. Près du centre, $\sin u\simeq u$, d’où

$$
\boxed{I_D(X)\simeq I_1\left(\frac{\pi a X}{2\lambda_D f'_1}\right)^2.}
$$

### Q25

**C.1.1.c — Extinction au foyer**

#### Solution

Au foyer axial $A$, les contributions de deux abscisses opposées ont la même amplitude et le même chemin optique hors de la lame. La lame met ces contributions en opposition de phase. Leur somme s’annule paire par paire, donc **$I_D(0)=0$**.

### Q26

**C.1.2.a — Largeur du faisceau de pompage**

#### Solution

$w_0$ est le **rayon auquel l’intensité du faisceau de pompage vaut $I_0/\mathrm e$**. La largeur totale à ce niveau, mesurée sur un diamètre, est $2w_0$. Pour la grande ouverture utilisée ici, Q6 prévoit un rayon de tache de l’ordre de $\lambda_P$, avec une borne de $0{,}61\lambda_P$ pour le premier anneau noir. **La valeur $w_0=0{,}5\lambda_P$ est cohérente en ordre de grandeur**, les deux rayons étant définis à des niveaux d’intensité différents.

### Q27

**C.1.2.b — Déphaseur azimutal et extinction**

#### Solution

On peut usiner une lame transparente d’indice $n$ dont l’épaisseur varie linéairement avec l’angle azimutal $\theta$. Par rapport à l’épaisseur de référence $e_{\rm ref}$, on choisit

$$
e(\theta)-e_{\rm ref}=\frac{\lambda_D}{2\pi(n-1)}\,\theta.
$$

Le saut d’épaisseur entre les deux bords de la lame correspond à un déphasage de $2\pi$. Deux points diamétralement opposés ont la même amplitude incidente, des chemins égaux vers le foyer axial hors de la lame et un déphasage de $\pi$. Les amplitudes se compensent sur l’axe, donc **$I_D(0)=0$**.

### Q28

**C.1.2.c — Profils radiaux des deux faisceaux**

#### Solution

Posons $w=w_0=w_1$. Le pompage part de $I_0$ à l’origine et décroît. La déplétion part de zéro, croît jusqu’à $\rho=w$, où son maximum vaut $I_1/\mathrm e$, puis décroît. À cette même abscisse, le pompage vaut $I_0/\mathrm e$. En simplifiant le facteur gaussien commun dans l’égalité des intensités, on trouve le point de croisement.

$$
\boxed{\rho_c=w\sqrt{\frac{I_0}{I_1}}.}
$$

Comme $\rho_c<w$, le croisement précède le maximum de déplétion. Tracé de principe pour $I_1>I_0$, illustré avec $I_1=2I_0$.

```text
Intensité                           P : pompage
|PPPPP                              D : déplétion
|     PPP
|        PP    DDDDDD
|          PxxD      DDD
|         DD  PP        DD
|       DD      PPP       DDD
|      D           PPP       DDD
|   DDD               PPPPPP    DDDDDD
+DDD------------|-----------PPPPPPPPPP-----------> ρ
0               w
```

### Q29

**C.1.2.d — Comparaison avec le modèle à deux dimensions**

#### Solution

Les deux modèles donnent **un zéro axial et une croissance quadratique près de l’axe**. En deux dimensions, l’abscisse du maximum principal est de l’ordre de $\lambda_D f'_1/a$. En trois dimensions, ce maximum est à $w_1$, de l’ordre de $\lambda_P$ ici. On retrouve une échelle de l’ordre de la longueur d’onde en extrapolant le modèle 2D à une ouverture de l’ordre de la focale et pour des longueurs d’onde comparables. Cette comparaison est qualitative, le modèle 2D étant calculé sous Gauss. Les lobes secondaires de la fente ne se retrouvent pas dans le profil radial gaussien donné.

### Q30

**C.2.1 — Rétrécissement de la zone fluorescente**

#### Solution

Au centre, la déplétion s’annule et le pompage est maximal. Autour du centre, l’intensité de déplétion croît et dépasse $I_S$ alors que le pompage est encore important. La fluorescence y est fortement réduite puisque $\mathcal P/\mathcal P_0=I_S/(I_S+I_D)$. Plus loin, le pompage s’éteint et la puissance de fluorescence devient également faible.

Pour expliciter les deux profils à comparer, posons $x=\rho/w_1$ et $A_\Sigma=A_{31}+A_{32}$. En substituant les deux profils d’intensité dans la puissance de Q22, puis en multipliant son numérateur et son dénominateur par $\mathrm e^{x^2}$, on obtient

$$
\frac{\mathcal P(\rho)}{\mathcal P(0)}
=\frac{A_\Sigma+\beta_{04}I_0}
{A_\Sigma\mathrm e^{x^2}+\beta_{04}I_0+\beta_{23}I_1 x^2}.
$$

Le dénominateur croît avec $x$. Le terme de déplétion en $x^2$ fait décroître la puissance normalisée beaucoup plus rapidement autour de l’axe que sans déplétion, à pompage fixé.

```text
Puissance de fluorescence normalisée
|**ssss                      s : sans déplétion
|      ssss                  d : avec déplétion
|  d       sss
|   d         sss
|    d           sss
|     dd            ss
|       dd            ssss
|         ddddddd         sssss
+----------------dddddddddddddd------------------> ρ
0
```

**Le signal provient ainsi d’un disque plus petit que la tache imposée par la diffraction en fonctionnement standard.** En déplaçant le point d’excitation sur l’échantillon, on associe le signal mesuré à la petite zone autour du point visé.

### Q31

**C.2.2 — Rayon du disque fluorescent**

#### Solution

Avec $x=\rho/w_1$, le développement au voisinage de l’axe donne

$$
I_D(\rho)=I_1x^2+O(I_1x^4).
$$

Le bord de la zone utile correspond au premier franchissement du seuil $4I_S$. Au premier ordre non nul,

$$
I_1\frac{r_F^2}{w_1^2}\simeq 4I_S.
$$

$$
\boxed{r_F\simeq 2w_1\sqrt{\frac{I_S}{I_1}}.}
$$

Comme $I_1\gg I_S$, on a bien $r_F\ll w_1$. Une intensité de déplétion faible dans les ailes ne recrée pas une zone fluorescente utile, car le pompage y est faible.

### Q32

**C.2.3 — Application numérique et résolution moléculaire**

#### Solution

Pour $I_1/I_S=100$, le rayon vaut $2w_1/10$. On obtient

$$
\boxed{r_F\simeq 50\,\mathrm{nm}.}
$$

La zone active est beaucoup plus étroite que la tache de diffraction ordinaire, mais son rayon reste bien supérieur à quelques nanomètres. **Deux molécules ordinaires contiguës ne sont pas distinguées avec ces paramètres.**

## Partie D — Microscopie PALM

### Q33

**D.1 — Distance typique entre molécules**

#### Solution

La surface moyenne par molécule vaut $1/n$. Une estimation de l’espacement dans le plan est

$$
d\simeq n^{-1/2}.
$$

$$
\boxed{d\simeq 10\,\mathrm{nm}.}
$$

À $\lambda_F=600\,\mathrm{nm}$, une tache de diffraction ramenée à l’objet a un rayon de plusieurs centaines de nanomètres, même à forte ouverture. **Les images de deux molécules voisines se recouvrent et ne sont pas résolues** par un microscope optique standard.

### Q34

**D.2.1 — Nombre de photons UV incidents**

#### Solution

L’énergie qui traverse la surface orthogonale au faisceau pendant $T$ vaut $I_{\rm UV}S_0T$. Chaque photon a pour énergie $hc/\lambda_{\rm UV}$. Le nombre de photons est donc

$$
\boxed{N=\frac{I_{\rm UV}S_0T\lambda_{\rm UV}}{hc}.}
$$

### Q35

**D.2.2 — Nombre de molécules photoactivées**

#### Solution

L’échantillon contient $nS_0$ molécules. En additionnant leurs sections efficaces $\sigma$, l’aire totale des cibles est

$$
\boxed{S_1=nS_0\sigma.}
$$

Les cibles sont diluées, comme le confirme la valeur $n\sigma=10^{-4}$ avec les données numériques de Q36. La fraction des photons qui atteignent une cible est $S_1/S_0=n\sigma$. Dans le régime de faible activation, chaque impact utile touche pratiquement une molécule encore dans l’état A. Le nombre de molécules activées est estimé par

$$
\boxed{N_B\simeq\frac{n\sigma I_{\rm UV}S_0T\lambda_{\rm UV}}{hc}.}
$$

### Q36

**D.2.3 — Durée de l’éclairage UV**

#### Solution

Notons $n_B=N_B/S_0$ la densité activée. En isolant $T$ dans l’expression de Q35,

$$
T\simeq \frac{n_B}{n}\frac{hc}{\sigma I_{\rm UV}\lambda_{\rm UV}}.
$$

La fraction voulue est $10^{-6}$. Les unités d’aire s’annulent dans le produit $\sigma I_{\rm UV}$, qui vaut $10^{-19}\,\mathrm W$. L’énergie par photon vaut environ $7{,}9\times10^{-19}\,\mathrm J$. On trouve

$$
\boxed{T\simeq 8\,\mathrm{\mu s}.}
$$

### Q37

**D.2.4 — Distance entre molécules photoactivées**

#### Solution

La même estimation que dans Q33 s’applique à la densité activée.

$$
d_B\simeq n_B^{-1/2}.
$$

$$
\boxed{d_B\simeq 10\,\mathrm{\mu m}.}
$$

Cette distance est très supérieure à la taille d’une tache ramenée au plan objet. **Les images des molécules activées sont donc typiquement distinctes.**

### Q38

**D.3.1 — Profil d’intensité et localisation d’une molécule**

#### Solution

Le profil sur une droite du plan du détecteur passant par $A'$ est symétrique autour de $A'$. Elle est maximale en $A'$ et décroît vers les bords de la tache. Le modèle de l’énoncé concentre les photons dans ce disque.

```text
I_F
|                      *****
|                   ***     ***
|                ***           ***
|             ***                 ***
|         ****                       ****
|    *****                               *****
+--*---------------------|---------------------*---> x
  -ρ_diff                A′                   +ρ_diff
```

En théorie, un profil continu exactement connu permet de repérer son centre de symétrie, ou d’ajuster un profil de diffraction centré en un point inconnu, avec une précision bien meilleure que la largeur du disque. Le grandissement permet de ramener ensuite la position au plan objet. **Il s’agit de localiser une source isolée**, dont on connaît la forme de l’image.

### Q39

**D.3.2 — Information portée par un unique photon**

#### Solution

Le point d’impact $A''$ est à l’intérieur de la tache centrée en $A'$, donc

$$
A'A''\le \rho_{\rm diff}.
$$

Par symétrie de la distance, **le centre inconnu $A'$ appartient au disque de centre $A''$ et de rayon $\rho_{\rm diff}=|\gamma|\lambda_F$**, dans le plan du détecteur. Ce rayon vaut $\lambda_F$ une fois ramené au plan objet.

### Q40

**D.3.3 — Répartition de nombreux photons**

#### Solution

La probabilité d’un impact dans une petite zone du détecteur est proportionnelle à l’intensité lumineuse intégrée sur cette zone. Lorsque $N$ est assez grand pour recueillir beaucoup de photons par zone de mesure utile, l’histogramme des impacts par unité d’aire approche le profil d’intensité, à une constante près. **Il faut donc un grand nombre de photons détectés.**

### Q41

**D.4 — Rayon d’incertitude de localisation**

#### Solution

Le modèle statistique fourni donne

$$
\rho_{\text{rés}}=\frac{\lambda_F}{\sqrt N}.
$$

Pour $\lambda_F=600\,\mathrm{nm}$ et $N=10^6$, on obtient

$$
\boxed{\rho_{\text{rés}}=0{,}60\,\mathrm{nm}.}
$$

### Q42

**D.5 — Reconstruction et durée d’acquisition**

#### Solution

On répète les cycles d’activation UV d’un sous-ensemble épars, puis d’excitation et de localisation jusqu’au photoblanchiment de ce sous-ensemble. Les positions obtenues au cours des cycles sont réunies sur une même carte. En prenant une densité traitée de $10^6\,\mathrm{cm^{-2}}$ par cycle et une durée d’environ une seconde par cycle, le nombre de cycles nécessaire est estimé par

$$
N_{\rm cycles}\sim \frac{10^{12}}{10^6}.
$$

La durée totale est donc d’ordre

$$
\boxed{T_{\rm total}\sim 10^6\,\mathrm s.}
$$

Cela représente **environ douze jours** dans cette estimation à cadence constante.

### Q43

**D.6 — Séparation des molécules de l’échantillon**

#### Solution

Les molécules détectées dans chaque cycle sont typiquement séparées de $10\,\mathrm{\mu m}$. Les taches correspondantes sont distinctes. Dans la carte cumulée, la distance typique entre deux molécules est de $10\,\mathrm{nm}$. Elle reste supérieure à deux rayons de localisation, soit $1{,}2\,\mathrm{nm}$. **La technique permet donc de distinguer les positions typiques des molécules de l’échantillon**, dans les conditions idéales de détection du sujet.

### Q44

**D.7 — Contraintes sur l’échantillon**

#### Solution

L’échantillon doit contenir des molécules ou des marqueurs photoactivables donnant suffisamment de photons détectés avant photoblanchiment. L’activation doit rester assez clairsemée à chaque cycle pour isoler les taches, tandis que le marquage doit être assez dense pour représenter les détails visés. Le modèle étudié suppose **une couche mince, dans le plan focal**. Les positions doivent rester stables durant les acquisitions successives et leur recalage, à l’échelle de la précision recherchée.

## Bilan

La diffraction limite la séparation de deux objets simultanément lumineux à une distance de l’ordre de la longueur d’onde, même à forte ouverture. Le STED réduit la zone qui émet à chaque position d’excitation grâce à un minimum d’intensité de déplétion. La méthode PALM isole les sources par groupes d’activation et reconstruit leurs positions à partir des centres des taches de fluorescence.
