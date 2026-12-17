# ENS PC — Physique PC2 2010 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L’épreuve commune aux ENS de Lyon et de Cachan dure cinq heures, sans calculatrice. Elle étudie la limite de résolution d’un microscope et deux façons de la dépasser. La partie A établit la limite de diffraction. La partie B décrit les échanges d’énergie entre le rayonnement et la matière. La partie C étudie la déplétion de fluorescence par émission stimulée (STED) et la partie D la localisation de molécules photoactivées (PALM).

Les quarante-quatre questions sont présentées dans l’ordre de l’épreuve avec leur repère d’origine.

Pour une première lecture, les calculs Q1 à Q4 fixent les conventions optiques, et Q14 à Q16 installent le modèle d’oscillateur. Les questions Q5 et Q7 demandent davantage de soin géométrique. Les parties sont suffisamment indépendantes pour avancer sur la photoactivation et les estimations de la partie D pendant une reprise des calculs d’optique. Les relations de puissance utiles au STED sont rappelées dans son énoncé. Pour travailler avec ce corrigé, chercher une réponse, ouvrir une indication en cas de blocage, puis reprendre le calcul avant de consulter la solution.

## Partie A — Diffraction et formation d’une image

La partie A part du profil de la tache produite par une source ponctuelle. Elle aboutit à la plus petite séparation discernable, mesurée dans le plan où se trouvent les sources.

**Rappel de cours.** Dans l’approximation de Fraunhofer, le champ diffracté est la somme des champs élémentaires issus de la pupille, pondérés par leur phase. Une lentille convergente permet d’observer cette diffraction dans son plan focal image. Pour une onde plane incidente, chaque position focale représente une direction. L’inclinaison de l’onde incidente ajoute une rampe de phase qui déplace le centre de la figure. Sur une ouverture rectangulaire, l’intégrale se sépare selon les deux axes. Avec une pupille circulaire, le premier zéro fait un anneau et l’énoncé fournit sa position angulaire.

**Rappel de cours.** Le chemin optique est l’intégrale de l’indice le long du trajet d’un rayon. Les rayons sont orthogonaux aux fronts d’onde, et le trajet géométrique est stationnaire au premier ordre. Pour une lentille utilisée à grande ouverture, les rayons marginaux peuvent faire un grand angle même lorsque le point image reste proche de l’axe. Dans le critère de Rayleigh adopté par le sujet, on compare en un même plan la séparation de deux centres et le rayon d’un disque central.

### Q1

**A.1.1.a — Intensité dans le plan focal**

> [!INDICATION]
> Au foyer d’une lentille, associer une direction d’observation à chaque couple $(X,Y)$. Écrire le déphasage relatif apporté par un point quelconque de la pupille.

> [!INDICATION]
> Ajouter la phase de l’onde incidente inclinée. Grâce aux côtés parallèles aux axes, l’intégrale sur la pupille se sépare en deux intégrales élémentaires.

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

> [!METHODE]
> Le plan focal image associe une position à une direction. Le calcul revient à mesurer la transformée spatiale du champ dans la pupille. Le choix de la convention de phase peut conjuguer toute l’amplitude, avec le même résultat pour l’intensité.

### Q2

**A.1.1.b — Frontière de la tache centrale**

> [!INDICATION]
> Repérer d’abord le point où les deux facteurs de l’intensité prennent leur valeur maximale.

> [!INDICATION]
> Chercher les premiers zéros de chaque facteur de part et d’autre de ce point, puis construire le contour qui l’entoure.

#### Solution

Le maximum est atteint quand les deux arguments des sinus cardinaux s’annulent. Ses coordonnées sont

$$
(X_0,Y_0)=(f'\alpha_i,f'\beta_i).
$$

De part et d’autre du centre, le premier zéro de chaque facteur survient pour un argument de valeur absolue $\pi$. La frontière noire est donc le périmètre d’un carré centré en $(X_0,Y_0)$, dont les côtés sont parallèles aux axes. Sa largeur dans chacune des deux directions vaut

$$
\boxed{\ell=\frac{2\lambda f'}{a}.}
$$

> [!PIEGE]
> Le premier zéro fixe une demi-largeur. Pour tracer la frontière, limiter les droites de zéros aux quatre segments qui entourent le maximum central.

### Q3

**A.1.1.c — Translation de la pupille**

> [!INDICATION]
> Ramener la pupille déplacée à la pupille initiale par un changement de variable dans l’intégrale.

> [!INDICATION]
> Pour la translation axiale, décomposer l’onde diffractée en directions de propagation et examiner le module de chaque composante au niveau de la lentille.

#### Solution

La translation de la pupille d’un vecteur transverse $\vec s_\perp$ multiplie l’amplitude par une phase. Avec $\vec k_{i,\perp}=k(\alpha_i,\beta_i)$ et $\vec k_\perp=k(X,Y)/f'$, ce facteur vaut

$$
e^{i(\vec k_{i,\perp}-\vec k_\perp)\cdot\vec s_\perp}.
$$

Une translation axiale ajoute une phase incidente uniforme et modifie, pour chaque direction diffractée, la phase de propagation jusqu’à la lentille. Ces facteurs sont de module un. **L’intensité et la largeur de la tache sont inchangées** dans ce modèle, tant que le faisceau transmis demeure admis par la lentille.

> [!METHODE]
> Une phase constante sur une composante donnée disparaît au calcul de son module carré. Si une monture coupe le faisceau après déplacement, l’ouverture effectivement éclairée doit être recalculée.

### Q4

**A.1.1.d — Pupille circulaire**

> [!INDICATION]
> Passer de l’angle de diffraction autour de la direction incidente à la distance correspondante au foyer image.

#### Solution

La demi-ouverture angulaire du premier anneau sombre est $1{,}22\lambda/D$. Sous Gauss, une petite déviation angulaire par rapport à la direction incidente donne un déplacement focal égal à cette déviation multipliée par $f'$. Le rayon autour de l’image géométrique est donc

$$
\boxed{r=1{,}22\frac{\lambda f'}{D}.}
$$

### Q5

**A.1.2.a — Focalisation avec une grande ouverture**

> [!INDICATION]
> Dans le faisceau incliné, repérer un front d’onde qui passe par $P$. Utiliser la projection $Q$ pour comparer les chemins depuis $O$ et $P$ jusqu’à $M$.

> [!INDICATION]
> Faire repartir les rayons de $M$ en sens inverse. Comparer leur chemin à celui des rayons issus de $F'$ en projetant le déplacement du point de départ sur chacune des directions initiales.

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

> [!METHODE]
> Pour vérifier le signe du terme marginal, partir de $M$ en sens inverse. Le déplacement a une composante dans le sens de propagation du rayon inverse et rapproche son point de départ de la lentille. La projection explique le raccourcissement du chemin.

### Q6

**A.1.2.b — Rayon du premier anneau noir**

> [!INDICATION]
> Reprendre la conversion de Q5, avec l’angle d’incidence remplacé par la déviation angulaire du premier zéro de la pupille circulaire.

> [!INDICATION]
> Chercher l’extrême accessible du facteur trigonométrique en conservant l’air comme milieu de propagation.

#### Solution

En reprenant Q5 à une hauteur quelconque dans la pupille, la variation du chemin optique près du foyer est proportionnelle à la projection de cette hauteur sur la direction de déplacement. On retrouve donc la rampe de phase de la diffraction par un disque, à l’angle équivalent $\beta\simeq 2r\sin\theta_m/D$. Le premier zéro correspond à $\beta_1\simeq 1{,}22\lambda/D$, petit puisque $\lambda\ll D$. Il vient

$$
\boxed{r\simeq\frac{0{,}61\lambda}{\sin\theta_m}.}
$$

Un stigmatisme conservé pour des rayons émergents fortement inclinés permet d’augmenter $\sin\theta_m$ et de rétrécir la tache. La borne idéale dans l’air correspond à $\sin\theta_m=1$.

$$
\boxed{r_{\min}=0{,}61\lambda.}
$$

> [!PIEGE]
> La petite déviation de la diffraction, de l’ordre de $\lambda/D$, coexiste avec un grand angle des rayons au bord de la lentille. Garder le sinus de l’angle marginal jusqu’au bout.

### Q7

**A.1.2.c — Profil de la face de sortie**

> [!INDICATION]
> Choisir comme références les rayons issus du même front d’onde, puis écrire leurs chemins jusqu’au point de convergence.

> [!INDICATION]
> Isoler le segment parcouru dans l’air après la lentille. Après avoir élevé l’équation au carré, compléter le carré en la coordonnée axiale.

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

> [!METHODE]
> Vérifier la branche choisie en revenant à l’équation avec la racine. L’expression du trajet en air y est positive et la coordonnée de sortie se raccorde au sommet axial de la lentille.

### Q8

**A.2.1.a — Tache d’un point axial**

> [!INDICATION]
> Déterminer successivement la forme du front d’onde après $L_1$, l’ouverture qui le limite et le rôle de $L_2$.

#### Solution

$L_1$ transforme l’onde issue de son foyer objet $A$ en onde plane axiale. Après la pupille circulaire, $L_2$ forme une **tache d’Airy** centrée au foyer image $A'$, avec un disque central lumineux et des anneaux concentriques alternés. Le premier anneau sombre a pour rayon

$$
\boxed{r=1{,}22\frac{\lambda f'_2}{D}.}
$$

### Q9

**A.2.1.b — Images de deux points**

> [!INDICATION]
> Pour le point $B$, tracer le rayon dirigé vers le centre de $L_1$. Il indique la direction du faisceau émergent.

> [!INDICATION]
> Utiliser ensuite le rayon passant par le centre de $L_2$ pour placer $B'$ dans son plan focal image. Reporter les bords des deux disques centraux sur un même axe.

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

> [!METHODE]
> Le foyer objet de la première lentille sert de repère pour l’inclinaison du faisceau entre les lentilles. Le foyer image de la seconde convertit cette inclinaison en un décalage et donne un grandissement transversal négatif.

### Q10

**A.2.1.c — Limite de résolution dans le plan objet**

> [!INDICATION]
> Appliquer le critère de séparation dans le plan image. Revenir au plan objet à l’aide de la relation de Q9.

#### Solution

À la limite du critère donné, le centre d’une tache tombe sur le premier anneau sombre de l’autre, soit $A'B'=r$. La séparation minimale ramenée au plan objet est

$$
\boxed{r_{\text{rés}}=1{,}22\frac{\lambda f'_1}{D}.}
$$

### Q11

**A.2.1.d — Lentille unique**

> [!INDICATION]
> Nommer les distances objet et image de la lentille unique. L’ouverture circulaire fixée à la lentille borne le cône de chaque côté.

> [!INDICATION]
> Diviser le rayon de la tache image par le grandissement absolu, puis relier le diamètre au demi-angle du cône objet.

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

> [!PIEGE]
> La tache se mesure côté image, et la résolution demandée côté objet. Le facteur qui les relie est le grandissement en valeur absolue. Le rayon de la pupille vaut $D/2$ dans le calcul de l’angle.

### Q12

**A.2.2 — Résolution hors de l’approximation de Gauss**

> [!INDICATION]
> Lire la relation de Q5 en sens inverse pour $L_1$. Quelle inclinaison du faisceau en sortie correspond à un petit déplacement du point objet ?

> [!INDICATION]
> Trouver avec $L_2$ l’inclinaison minimale qu’il faut séparer, puis ramener ce seuil au plan objet.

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

> [!METHODE]
> Pour un objectif travaillant dans l’air, l’ouverture numérique correspond à $\sin\theta_0$. À longueur d’onde fixée, la résolution s’améliore quand cette grandeur augmente. La limite du modèle paraxial retrouve l’expression de Q11.

### Q13

**A.2.3 — Ordres de grandeur à 500 nm**

> [!INDICATION]
> Faire l’application à la meilleure ouverture possible, puis conserver explicitement l’angle d’ouverture dans le cas de Gauss.

#### Solution

Avec une lentille stigmatique hors Gauss exploitée à très grande ouverture, on peut atteindre quelques dixièmes de micromètre.

$$
\boxed{r_{\text{rés,min}}\simeq 3{,}1\times10^{-7}\,\mathrm m.}
$$

En conditions de Gauss, $r_{\text{rés}}\simeq 0{,}61\lambda/\theta_0$ est très supérieur à $\lambda$. À titre d’exemple, avec $\theta_0\simeq 0{,}10\,\mathrm{rad}$, on trouve **environ $3\,\mathrm{\mu m}$**. La valeur dépend de l’ouverture, qui n’est pas chiffrée dans cette question.

## Partie B — L’interaction matière-rayonnement

La première moitié traite les transferts d’énergie avec un oscillateur classique, où la phase du mouvement intervient. La deuxième décrit des populations à plusieurs niveaux d’énergie, à partir de taux de transition fournis.

**Rappel de cours.** La fréquence de résonance est la fréquence propre d’un oscillateur. Sous excitation résonante maintenue, la réponse d’un oscillateur sans amortissement contient un terme d’amplitude proportionnelle à la durée d’excitation. Pendant une phase libre, l’énergie cinétique et l’énergie potentielle s’échangent, avec conservation de leur somme dans le modèle sans amortissement.

**Rappel de cours.** Une équation de population est un bilan entre les taux d’entrée et de sortie d’un état. L’absorption et l’émission stimulée sont induites par le champ et leurs taux contiennent son intensité. L’émission spontanée subsiste quand on coupe le champ. Pour convertir le taux de photons d’une raie en puissance, on multiplie ce taux par l’énergie d’un photon de cette raie.

### Q14

**B.1.1 — Équation du mouvement**

> [!INDICATION]
> Faire le bilan des forces qui agissent sur le nuage électronique et projeter la deuxième loi de Newton. La charge du nuage est négative.

#### Solution

Le nuage électronique porte la charge $-e$. La projection de la force électrique et de la force élastique selon $Oz$ donne

$$
\boxed{\ddot z+\omega_0^2z=-\frac em E(t).}
$$

### Q15

**B.1.2.a — Réponse à une impulsion résonante**

> [!INDICATION]
> Vérifier les conditions initiales de la solution particulière fournie. Après la coupure, revenir à l’équation libre.

> [!INDICATION]
> Choisir l’origine des temps en $t=\tau$ pour résoudre l’évolution libre et utiliser les deux conditions de raccordement.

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

> [!METHODE]
> Dans une réponse résonante, le terme proportionnel au temps traduit l’accumulation de l’excitation cycle après cycle. La solution qui suit la coupure peut être calculée directement en prenant le déplacement et la vitesse à la coupure comme conditions initiales.

### Q16

**B.1.2.b — Énergie après l’impulsion**

> [!INDICATION]
> Après extinction du champ, utiliser l’énergie mécanique de l’oscillateur libre. L’instant du raccordement évite de développer les expressions à un temps quelconque.

> [!INDICATION]
> Dans la vitesse au moment de la coupure, comparer l’ordre de grandeur des deux termes obtenus en dérivant le produit par $t$.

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

> [!METHODE]
> Pour un mouvement libre d’amplitude $a_{\rm osc}$, l’énergie peut être lue au maximum de déplacement, où la vitesse s’annule. Elle vaut $m\omega_0^2a_{\rm osc}^2/2$. On peut ainsi déduire l’amplitude initiale à utiliser dans Q17.

### Q17

**B.1.3 — Désexcitation par le même champ**

> [!INDICATION]
> Exploiter la linéarité. Comparer la phase de la réponse résonante avec celle de l’oscillation qui existe avant l’impulsion.

> [!INDICATION]
> Utiliser l’amplitude déduite de Q16 et étudier séparément les deux signes de $z_m$. Distinguer le terme dominant des termes de raccordement.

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

> [!PIEGE]
> Une annulation du terme dominant laisse généralement une vitesse résiduelle au raccord. Quand le déplacement dominant est annulé, calculer cette vitesse ou estimer le terme en $\alpha/\omega_0$ avant de conclure sur l’énergie.

### Q18

**B.1.4 — Désexcitation d’un atome isolé**

> [!INDICATION]
> Identifier le multipôle électrique le plus simple qui varie quand le nuage se déplace. Appliquer un bilan d’énergie à l’oscillateur isolé.

#### Solution

Le dipôle électrique de l’atome, de moment $-ez\,\vec e_z$, oscille. **Le dipôle rayonne.** Le champ émis emporte de l’énergie électromagnétique. La perte d’énergie mécanique correspond à un amortissement radiatif, qui réduit progressivement l’amplitude du mouvement libre.

> [!METHODE]
> Pour un oscillateur forcé, le travail du champ se lit dans la variation de son énergie mécanique. Pour l’oscillateur isolé qui rayonne, on inclut le flux électromagnétique sortant dans le bilan d’énergie.

### Q19

**B.1.5 — Sens des échanges d’énergie**

> [!INDICATION]
> Comparer les amplitudes avant et après l’excitation pour les deux premières expériences. Pour la troisième, prendre en compte le rayonnement du dipôle.

> [!INDICATION]
> Esquisser d’abord les enveloppes symétriques autour de $z=0$, puis dessiner une sinusoïde entre elles.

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

> [!INDICATION]
> Pour chaque transition, mettre un terme de gain dans l’équation du niveau d’arrivée et le terme de perte correspondant dans celle du niveau de départ.

> [!INDICATION]
> En régime permanent, compléter l’équation de balance par la conservation du nombre total d’atomes.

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

> [!METHODE]
> Les deux équations sont opposées car chaque transition conserve le nombre total d’atomes. Lorsque $I$ augmente fortement, chacun des deux niveaux tend vers la moitié de la population totale dans ce modèle à deux niveaux.

### Q21

**B.2.2.a — Bilan de population du niveau 3**

> [!INDICATION]
> Suivre sur la figure 6 les flèches qui peuplent ou vident $E_3$. Remplacer la cascade depuis $E_4$ par une arrivée directe au niveau 3.

> [!INDICATION]
> Examiner le sens de la transition stimulée qui subsiste dans la limite où la population de $E_2$ est négligeable.

#### Solution

Le pompage $E_0\to E_4$ alimente $E_3$ par la désexcitation rapide $E_4\to E_3$. Les deux émissions spontanées et l’émission stimulée $E_3\to E_2$ dépeuplent $E_3$. L’absorption depuis $E_2$ est négligeable sous l’hypothèse $N_2=0$.

$$
\boxed{\frac{\mathrm dN_3}{\mathrm dt}=\beta_{04} I_P N_0
-\bigl(A_{31}+A_{32}+\beta_{23}I_D\bigr)N_3.}
$$

> [!PIEGE]
> Même si le niveau intermédiaire $E_4$ a une population négligeable, le courant d’atomes qui le traverse alimente $E_3$. La rapidité de la transition sortante suffit à maintenir $N_4$ proche de zéro.

### Q22

**B.2.2.b — Puissance de fluorescence**

> [!INDICATION]
> Exprimer $N_0$ au moyen de $N$ et $N_3$, puis résoudre le bilan stationnaire.

> [!INDICATION]
> Identifier la flèche responsable de la raie observée. Calculer l’énergie de chaque photon de cette raie et normaliser par la puissance sans déplétion.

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

> [!METHODE]
> Le coefficient $A_{31}$ intervient dans la puissance de la raie que l’on détecte. $A_{32}$ intervient dans le bilan de population de $E_3$ parce qu’il ouvre un canal concurrent. La pente de $I_S$ en fonction de $I_P$ vaut $\beta_{04}/\beta_{23}$.

## Partie C — Microscopie STED

Le STED exploite le pouvoir de l’émission stimulée pour réduire la fluorescence hors de l’axe. On construit d’abord cette extinction au foyer en une dimension, puis avec un profil radial, avant de calculer la taille de la zone émettrice.

**Rappel de cours.** Des contributions lumineuses cohérentes s’additionnent en amplitude complexe avant le calcul de l’intensité. Un retard optique d’une demi-longueur d’onde met deux contributions en opposition de phase. La symétrie du montage permet alors de raisonner par paires au foyer axial, même lorsque l’amplitude décroît avec la distance à l’axe.

**Rappel de méthode.** Pour connaître la taille d’une zone définie par un seuil et située près d’un zéro d’intensité, développer le profil autour du zéro jusqu’à son premier terme non nul. Le développement donne une loi locale. L’ordre de grandeur du rayon obtenu doit ensuite être comparé au rayon caractéristique employé dans le développement.

### Q23

**C.1.1.a — Champ en sortie du déphaseur**

> [!INDICATION]
> Calculer le supplément de chemin optique dans le verre par rapport à la même épaisseur d’air, puis passer du chemin à la phase.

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

> [!PIEGE]
> Le trajet dans le verre remplace un trajet dans l’air. Le supplément de chemin utilise donc la différence d’indices $n-1$.

### Q24

**C.1.1.b — Profil diffracté par les deux demi-fentes**

> [!INDICATION]
> Intégrer séparément les amplitudes diffractées par les deux demi-fentes. Choisir un argument proportionnel à $X$ en repérant le déphasage sur une demi-fente.

> [!INDICATION]
> Après simplification, repérer les zéros puis dériver entre deux zéros. Au centre, développer le sinus avant d’évaluer le quotient.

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

> [!METHODE]
> Un champ de pupille antisymétrique donne une amplitude diffractée nulle sur l’axe. Près de ce zéro, l’amplitude commence au premier ordre en $X$. Le module carré produit la croissance quadratique de l’intensité.

### Q25

**C.1.1.c — Extinction au foyer**

> [!INDICATION]
> Associer les points de coordonnées opposées dans l’ouverture. Comparer leurs amplitudes et leurs phases au foyer axial.

#### Solution

Au foyer axial $A$, les contributions de deux abscisses opposées ont la même amplitude et le même chemin optique hors de la lame. La lame met ces contributions en opposition de phase. Leur somme s’annule paire par paire, donc **$I_D(0)=0$**.

### Q26

**C.1.2.a — Largeur du faisceau de pompage**

> [!INDICATION]
> Calculer le rapport $I_P(w_0)/I_P(0)$, puis comparer le rayon correspondant à l’échelle de diffraction obtenue à grande ouverture.

#### Solution

$w_0$ est le **rayon auquel l’intensité du faisceau de pompage vaut $I_0/\mathrm e$**. La largeur totale à ce niveau, mesurée sur un diamètre, est $2w_0$. Pour la grande ouverture utilisée ici, Q6 prévoit un rayon de tache de l’ordre de $\lambda_P$, avec une borne de $0{,}61\lambda_P$ pour le premier anneau noir. **La valeur $w_0=0{,}5\lambda_P$ est cohérente en ordre de grandeur**, les deux rayons étant définis à des niveaux d’intensité différents.

### Q27

**C.1.2.b — Déphaseur azimutal et extinction**

> [!INDICATION]
> Traduire la rampe de phase azimutale en une rampe de chemin optique. Choisir une grandeur géométrique de la lame que l’on peut faire varier.

> [!INDICATION]
> Dans le plan transverse, apparier deux points diamétralement opposés. Comparer leur déphasage modulo $2\pi$ et le poids de leur contribution.

#### Solution

On peut usiner une lame transparente d’indice $n$ dont l’épaisseur varie linéairement avec l’angle azimutal $\theta$. Par rapport à l’épaisseur de référence $e_{\rm ref}$, on choisit

$$
e(\theta)-e_{\rm ref}=\frac{\lambda_D}{2\pi(n-1)}\,\theta.
$$

Le saut d’épaisseur entre les deux bords de la lame correspond à un déphasage de $2\pi$. Deux points diamétralement opposés ont la même amplitude incidente, des chemins égaux vers le foyer axial hors de la lame et un déphasage de $\pi$. Les amplitudes se compensent sur l’axe, donc **$I_D(0)=0$**.

> [!METHODE]
> Une rampe d’épaisseur sur un tour complet induit un tour de phase. Les points opposés à rayon constant ont le même poids dans l’intégrale du champ au foyer. L’extinction repose sur l’égalité de ces poids et l’opposition de phase.

### Q28

**C.1.2.c — Profils radiaux des deux faisceaux**

> [!INDICATION]
> Examiner les valeurs à l’origine et loin de l’axe. Pour $I_D$, dériver par rapport au rayon, en conservant le facteur gaussien commun.

> [!INDICATION]
> À l’intersection des courbes, simplifier le facteur exponentiel avant de comparer les deux abscisses caractéristiques.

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

> [!PIEGE]
> $I_1$ fixe l’échelle du faisceau de déplétion. Le maximum de la courbe se lit après multiplication par son facteur exponentiel à $\rho=w$.

### Q29

**C.1.2.d — Comparaison avec le modèle à deux dimensions**

> [!INDICATION]
> Comparer avant tout la forme au voisinage du centre. Mettre ensuite en regard la position du premier lobe de la fente et le rayon maximal du profil radial.

#### Solution

Les deux modèles donnent **un zéro axial et une croissance quadratique près de l’axe**. En deux dimensions, l’abscisse du maximum principal est de l’ordre de $\lambda_D f'_1/a$. En trois dimensions, ce maximum est à $w_1$, de l’ordre de $\lambda_P$ ici. On retrouve une échelle de l’ordre de la longueur d’onde en extrapolant le modèle 2D à une ouverture de l’ordre de la focale et pour des longueurs d’onde comparables. Cette comparaison est qualitative, le modèle 2D étant calculé sous Gauss. Les lobes secondaires de la fente ne se retrouvent pas dans le profil radial gaussien donné.

### Q30

**C.2.1 — Rétrécissement de la zone fluorescente**

> [!INDICATION]
> Utiliser le graphe de Q28 pour repérer où le pompage est encore efficace et où la déplétion est déjà forte.

> [!INDICATION]
> Comparer la puissance avec et sans déplétion. Penser à la dépendance en $I_P$ de la puissance de référence quand on s’éloigne de l’axe.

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

> [!METHODE]
> Suivre les trois zones radiales. Au centre, les molécules pompées émettent librement. Dans la région encore pompée, la déplétion détourne les transitions vers la raie rejetée par le filtre. Dans les ailes, la diminution du pompage éteint le signal.

### Q31

**C.2.2 — Rayon du disque fluorescent**

> [!INDICATION]
> Développer l’exponentielle en conservant le produit par le facteur quadratique déjà présent.

> [!INDICATION]
> Chercher le premier franchissement du seuil en partant de l’axe, puis vérifier que le rayon obtenu appartient à la région de validité du développement.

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

> [!METHODE]
> Le profil de déplétion se creuse sur une échelle proportionnelle à l’inverse de la racine de son intensité. Dans l’approximation centrale, multiplier $I_1$ par quatre divise donc $r_F$ par deux.

### Q32

**C.2.3 — Application numérique et résolution moléculaire**

> [!INDICATION]
> Convertir le rayon obtenu en nanomètres et le comparer à un ordre de grandeur de taille moléculaire.

#### Solution

Pour $I_1/I_S=100$, le rayon vaut $2w_1/10$. On obtient

$$
\boxed{r_F\simeq 50\,\mathrm{nm}.}
$$

La zone active est beaucoup plus étroite que la tache de diffraction ordinaire, mais son rayon reste bien supérieur à quelques nanomètres. **Deux molécules ordinaires contiguës ne sont pas distinguées avec ces paramètres.**

## Partie D — Microscopie PALM

La PALM forme des images par séquences. À chaque séquence, seule une petite fraction de l’échantillon est rendue fluorescente, de sorte que les taches individuelles puissent être attribuées à des sources uniques.

**Rappel de cours.** L’énergie d’un photon de longueur d’onde $\lambda$ vaut $hc/\lambda$. Une densité surfacique $n$ fixe une surface caractéristique $1/n$ et donc une distance de l’ordre de $1/\sqrt n$. Les photons détectés dans la tache d’une molécule isolée échantillonnent le profil lumineux. Si les impacts sont indépendants, la précision sur le centre augmente avec le nombre de photons disponibles.

**Rappel de méthode.** On distingue le rayon de diffraction sur le détecteur, le même rayon ramené au plan objet par le grandissement, et le rayon de localisation statistique donné par le sujet. Les trois distances servent à des comparaisons différentes. Le calcul de durée, quant à lui, porte sur des groupes de molécules observées simultanément.

### Q33

**D.1 — Distance typique entre molécules**

> [!INDICATION]
> Associer à chaque molécule une surface moyenne, puis une longueur caractéristique de cette surface. Comparer à la résolution pour la longueur d’onde détectée.

#### Solution

La surface moyenne par molécule vaut $1/n$. Une estimation de l’espacement dans le plan est

$$
d\simeq n^{-1/2}.
$$

$$
\boxed{d\simeq 10\,\mathrm{nm}.}
$$

À $\lambda_F=600\,\mathrm{nm}$, une tache de diffraction ramenée à l’objet a un rayon de plusieurs centaines de nanomètres, même à forte ouverture. **Les images de deux molécules voisines se recouvrent et ne sont pas résolues** par un microscope optique standard.

> [!PIEGE]
> Pour une densité surfacique, l’inverse de la densité donne une aire par point. Prendre sa racine carrée pour obtenir une longueur.

### Q34

**D.2.1 — Nombre de photons UV incidents**

> [!INDICATION]
> Écrire l’énergie totale apportée par le faisceau à la surface pendant la durée donnée. La comparer à l’énergie d’un photon UV.

#### Solution

L’énergie qui traverse la surface orthogonale au faisceau pendant $T$ vaut $I_{\rm UV}S_0T$. Chaque photon a pour énergie $hc/\lambda_{\rm UV}$. Le nombre de photons est donc

$$
\boxed{N=\frac{I_{\rm UV}S_0T\lambda_{\rm UV}}{hc}.}
$$

### Q35

**D.2.2 — Nombre de molécules photoactivées**

> [!INDICATION]
> Compter les cibles, multiplier par leur section efficace et rapporter cette surface à la surface éclairée.

> [!INDICATION]
> Utiliser la faible durée d’exposition pour identifier le nombre moyen de photons efficaces au nombre moyen de molécules qui changent d’état.

#### Solution

L’échantillon contient $nS_0$ molécules. En additionnant leurs sections efficaces $\sigma$, l’aire totale des cibles est

$$
\boxed{S_1=nS_0\sigma.}
$$

Les cibles sont diluées, comme le confirme la valeur $n\sigma=10^{-4}$ avec les données numériques de Q36. La fraction des photons qui atteignent une cible est $S_1/S_0=n\sigma$. Dans le régime de faible activation, chaque impact utile touche pratiquement une molécule encore dans l’état A. Le nombre de molécules activées est estimé par

$$
\boxed{N_B\simeq\frac{n\sigma I_{\rm UV}S_0T\lambda_{\rm UV}}{hc}.}
$$

> [!METHODE]
> Le facteur $n\sigma$ est sans dimension. Pour une faible fraction activée, le nombre de nouveaux centres fluorescents est proportionnel au temps d’exposition. Cette approximation linéaire perd sa validité quand de nombreux photons UV visent une même molécule.

### Q36

**D.2.3 — Durée de l’éclairage UV**

> [!INDICATION]
> Passer à la fraction de molécules activées. Utiliser les centimètres carrés pour la section et l’intensité, puis exprimer séparément l’énergie d’un photon en joules.

#### Solution

Notons $n_B=N_B/S_0$ la densité activée. En isolant $T$ dans l’expression de Q35,

$$
T\simeq \frac{n_B}{n}\frac{hc}{\sigma I_{\rm UV}\lambda_{\rm UV}}.
$$

La fraction voulue est $10^{-6}$. Les unités d’aire s’annulent dans le produit $\sigma I_{\rm UV}$, qui vaut $10^{-19}\,\mathrm W$. L’énergie par photon vaut environ $7{,}9\times10^{-19}\,\mathrm J$. On trouve

$$
\boxed{T\simeq 8\,\mathrm{\mu s}.}
$$

> [!METHODE]
> Le produit de l’intensité UV par la section efficace est une puissance reçue par une cible. Le rapport entre l’énergie par photon et cette puissance donne une durée de référence. La multiplier par la fraction voulue rend compte de l’activation très brève.

### Q37

**D.2.4 — Distance entre molécules photoactivées**

> [!INDICATION]
> Refaire l’estimation géométrique de Q33 pour les seules molécules éclairées dans l’état fluorescent.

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

> [!INDICATION]
> Tracer une coupe par le centre du disque de diffraction. Se demander quel paramètre géométrique de la courbe permet de repérer la position de la source.

> [!INDICATION]
> Faire la comparaison dans un même plan en utilisant le grandissement pour passer du détecteur à l’objet.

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

> [!METHODE]
> À chaque impact s’ajoute une position possible tirée du même profil centré. Le centre peut être estimé par le barycentre des photons dans le modèle symétrique ou par ajustement du profil. Le rayon de la tache fournit l’échelle de dispersion des impacts individuels.

### Q39

**D.3.2 — Information portée par un unique photon**

> [!INDICATION]
> Écrire la condition géométrique satisfaite par le point où le photon est détecté, puis retourner la relation pour y lire le lieu des centres possibles.

#### Solution

Le point d’impact $A''$ est à l’intérieur de la tache centrée en $A'$, donc

$$
A'A''\le \rho_{\rm diff}.
$$

Par symétrie de la distance, **le centre inconnu $A'$ appartient au disque de centre $A''$ et de rayon $\rho_{\rm diff}=|\gamma|\lambda_F$**, dans le plan du détecteur. Ce rayon vaut $\lambda_F$ une fois ramené au plan objet.

> [!METHODE]
> Pour plusieurs impacts de la même molécule, le centre est compatible avec chaque disque construit autour d’un impact. La question suivante exploite en plus l’information portée par la densité des impacts.

### Q40

**D.3.3 — Répartition de nombreux photons**

> [!INDICATION]
> Diviser le détecteur en petites zones. Pour chacune, rapprocher le comptage de photons et l’intensité moyenne sur la zone.

#### Solution

La probabilité d’un impact dans une petite zone du détecteur est proportionnelle à l’intensité lumineuse intégrée sur cette zone. Lorsque $N$ est assez grand pour recueillir beaucoup de photons par zone de mesure utile, l’histogramme des impacts par unité d’aire approche le profil d’intensité, à une constante près. **Il faut donc un grand nombre de photons détectés.**

> [!PIEGE]
> C’est le comptage détecté qui détermine la précision. Une collecte partielle des photons émis diminue $N$ et augmente l’incertitude de localisation.

### Q41

**D.4 — Rayon d’incertitude de localisation**

> [!INDICATION]
> Appliquer la loi statistique fournie avec le nombre de photons effectivement détectés. Garder les nanomètres pour le calcul.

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

> [!INDICATION]
> Organiser la reconstruction en séquences. Une fois la fluorescence d’un sous-ensemble épuisée, déterminer comment acquérir les positions d’un nouveau groupe.

> [!INDICATION]
> Estimer le nombre de séquences à partir du rapport des densités, puis multiplier par le temps consacré à chacune.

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

> [!METHODE]
> Le photoblanchiment éteint le premier groupe et libère le champ pour un nouveau cycle. En fin d’acquisition, fixer la même dose UV donne moins de nouvelles activations car le réservoir de molécules encore disponibles a diminué. La durée calculée est celle du modèle à cadence constante.

### Q43

**D.6 — Séparation des molécules de l’échantillon**

> [!INDICATION]
> Comparer d’abord l’espacement dans une séquence à la tache de diffraction. Comparer ensuite l’espacement dans l’échantillon à l’incertitude sur les positions cumulées.

#### Solution

Les molécules détectées dans chaque cycle sont typiquement séparées de $10\,\mathrm{\mu m}$. Les taches correspondantes sont distinctes. Dans la carte cumulée, la distance typique entre deux molécules est de $10\,\mathrm{nm}$. Elle reste supérieure à deux rayons de localisation, soit $1{,}2\,\mathrm{nm}$. **La technique permet donc de distinguer les positions typiques des molécules de l’échantillon**, dans les conditions idéales de détection du sujet.

> [!METHODE]
> Deux longueurs contrôlent des étapes différentes. Le rayon de diffraction borne le recouvrement au sein d’une image, puis l’incertitude de localisation fixe la précision de la carte qui compile les centres.

### Q44

**D.7 — Contraintes sur l’échantillon**

> [!INDICATION]
> Reprendre les hypothèses utilisées pour transformer chaque tache en une position, puis celles qui permettent de réunir les positions obtenues à des instants différents.

#### Solution

L’échantillon doit contenir des molécules ou des marqueurs photoactivables donnant suffisamment de photons détectés avant photoblanchiment. L’activation doit rester assez clairsemée à chaque cycle pour isoler les taches, tandis que le marquage doit être assez dense pour représenter les détails visés. Le modèle étudié suppose **une couche mince, dans le plan focal**. Les positions doivent rester stables durant les acquisitions successives et leur recalage, à l’échelle de la précision recherchée.

## Bilan

- **Diffraction et imagerie.** Partir du champ dans la pupille et sommer les amplitudes. Lire les premiers zéros autour du maximum, puis ramener la taille pertinente au plan objet. Refaire Q5 à Q7 pour travailler le lien entre chemin optique, ouverture et profil d’une lentille.
- **Échanges matière-rayonnement.** Dans l’oscillateur classique, la phase initiale et le raccordement en position et vitesse gouvernent la réponse à l’impulsion. Pour les populations quantiques, chaque flèche fournit un gain et une perte. Refaire Q20 à Q22 en écrivant d’abord la conservation des populations et le canal dont on détecte les photons.
- **STED.** Le déphaseur crée un zéro d’intensité au foyer. L’émission stimulée supprime la fluorescence autour de ce zéro et la zone utile se rétrécit quand l’intensité de déplétion augmente. Q24 et Q31 entraînent à extraire l’échelle d’un minimum d’intensité par développement limité.
- **PALM.** La photoactivation rend les taches individuelles discernables à chaque acquisition. Le nombre de photons détectés fixe la précision avec laquelle on estime leurs centres. Q33 à Q37 font travailler les conversions entre unités d’aire, de longueur et de puissance, et Q38 à Q43 relient la diffraction, la localisation et la reconstruction de l’échantillon.

Les prérequis à revoir sont le chemin optique et la diffraction dans le plan focal, les conditions initiales d’un oscillateur harmonique, les bilans stationnaires et les ordres de grandeur de densité. Une vérification transposable consiste à annoter chaque longueur avec le plan où elle est mesurée avant toute comparaison.
