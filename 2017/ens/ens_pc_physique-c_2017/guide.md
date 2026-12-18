# ENS PC — Physique C 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de six heures, avec calculatrice, comporte 69 questions sur les **ondes de surface**. Le sujet suit deux forces de rappel, la pesanteur et la tension superficielle, depuis les oscillations d'un volume de liquide jusqu'à la propagation et à l'interaction des vagues.

- **Q1 à Q26.** Les bilans d'énergie font apparaître les pulsations propres du tube en U et d'une goutte. La difficulté augmente à partir de la conservation du volume de la goutte. Pour l'énergie, une correction du rayon moyen du deuxième ordre compte autant que le carré de la pente du contour.
- **Q27 à Q53.** En eau profonde, le potentiel des vitesses donne accès au mouvement des particules et aux moyennes d'énergie. En eau peu profonde, le fond modifie la célérité. Le bilan du flux d'énergie et le raccordement des phases permettent d'en déduire l'amplitude et la direction des vagues.
- **Q54 à Q69.** Les équations de Maxwell et le carré d'une somme de champs expliquent l'apparition d'une onde à la fréquence somme. Dans la dernière sous-partie, la relation de dispersion et un triangle de vecteurs d'onde décident si l'interaction peut être résonante.

Les parties sont indépendantes. On peut prévoir environ une heure et demie pour la première, deux heures pour la deuxième et deux heures pour la troisième, avec le temps restant pour relire les raisonnements et vérifier les unités. Q1 à Q8, Q27 à Q30, Q39 à Q41 et Q65 à Q69 fournissent des points d'entrée directs. Si le calcul de la goutte ralentit, ses énergies sont données dans l'énoncé et permettent de reprendre à Q23. La relation de dispersion des vagues est rappelée au début de la partie 3.2.

## Partie I — Oscillations d’un volume de fluide

> [!METHODE]
> Une énergie de la forme $E=\tfrac12 M\dot q^2+\tfrac12 Kq^2$ décrit un oscillateur de pulsation $\sqrt{K/M}$ dans un modèle sans dissipation. La coordonnée $q$ peut être une hauteur de liquide ou l’amplitude d’une déformation. La masse mise en mouvement dans le tube reste la même, tandis que l’inertie associée à la déformation de la goutte dépend du mode étudié.

### 1.1 — Oscillations d’un liquide dans un tube en U sous l’effet de la gravité

### 1.1.1 — Détermination de la pulsation propre du système

### Q1

> [!INDICATION]
> En comparant les niveaux libres, déterminez le sens du premier mouvement. Décrivez ensuite ce qui se passe au passage par l’équilibre.

#### Solution

Le liquide placé au-dessus de son niveau d’équilibre dans la branche gauche descend pendant que le liquide de droite monte. Au passage par l’équilibre, la vitesse est maximale. L’inertie fait alors descendre le liquide de gauche sous son niveau d’équilibre. Le mouvement s’inverse à l’extrémité de la course, puis se répète en l’absence de dissipation. **La surface libre oscille autour de $z=0$.**

### Q2

> [!INDICATION]
> Convertissez le déplacement de chaque surface libre en variation de volume. Appliquez ensuite la conservation du débit dans le tube.

#### Solution

En mesurant chaque déplacement à partir de son niveau d’équilibre, la conservation du volume impose $S\eta+S\eta_{\rm d}=0$. La surface de droite se déplace donc de $-\eta$. L’incompressibilité et l’imperméabilité des parois imposent le même débit à travers toutes les sections. Dans le modèle unidimensionnel, où la vitesse axiale est uniforme sur une section, sa norme est la même en tout point puisque $S$ est constante. Dans la branche gauche, la vitesse de la surface est $\dot\eta$ selon $\vec e_z$, d’où

$$\boxed{\vec v_{\mathrm{g}}(t)=\dot\eta(t)\,\vec e_z}$$

> [!PIEGE]
> La conservation du volume fixe le débit, donc la vitesse axiale moyenne sur la section. L’assimilation de cette moyenne à la vitesse locale relève du modèle unidimensionnel utilisé ensuite pour l’énergie cinétique.

### Q3

> [!INDICATION]
> Choisissez le système entier et utilisez le résultat de débit pour identifier la vitesse de chaque élément de masse.

#### Solution

Dans tout le tube, la norme de la vitesse vaut $|\dot\eta|$. La masse totale en mouvement vaut $\rho SL$. Ainsi

$$\boxed{E_c=\frac12\rho SL\,\dot\eta^2}$$

> [!METHODE]
> Le changement de direction de la vitesse dans le coude préserve son carré. Les deux branches et le coude contribuent donc à la même intégrale d’énergie.

### Q4

> [!INDICATION]
> Prenez la configuration d’équilibre comme référence et calculez les deux intégrales de $\rho gz$ dans les tranches de liquide transférées.

#### Solution

Les surfaces libres ont la même altitude à l’équilibre puisque les deux branches communiquent et débouchent à la même pression. Avec l’équilibre comme référence d’énergie, les variations des deux branches se calculent par des intégrales orientées. La partie qui demeure remplie a une contribution constante.

$$E_g=\rho g S\int_0^{\eta}z\,\mathrm dz+\rho g S\int_0^{-\eta}z\,\mathrm dz$$

$$\boxed{E_g=\rho g S\eta^2}$$

> [!PIEGE]
> Du côté où le niveau baisse, on retire du liquide situé à une altitude négative par rapport à l’équilibre. La contribution à la variation d’énergie est donc positive des deux côtés.

### Q5

> [!INDICATION]
> Dérivez l’énergie mécanique par rapport au temps, puis appliquez les deux conditions initiales à la solution générale.

#### Solution

La pression atmosphérique identique aux deux extrémités fournit une puissance totale nulle, car les débits aux deux surfaces sont opposés. Les parois fixes ne fournissent aucun travail dans le modèle sans frottement. La conservation de l’énergie donne

$$0=\rho S\dot\eta\bigl(L\ddot\eta+2g\eta\bigr)$$

Sur les intervalles où le liquide est en mouvement, on obtient l’équation suivante, qui se prolonge aux instants de rebroussement par continuité.

$$\boxed{\ddot\eta+\frac{2g}{L}\eta=0}$$

La surface est lâchée à $\eta(0)=\eta_0$ avec $\dot\eta(0)=0$. La composante en sinus s’annule.

$$\boxed{\eta(t)=\eta_0\cos\!\left(t\sqrt{\frac{2g}{L}}\right)}$$

### Q6

> [!INDICATION]
> Identifiez le coefficient caractéristique de l’oscillateur et convertissez la pulsation en période.

#### Solution

$$\boxed{\omega^2=\frac{2g}{L}}$$

$$T=2\pi\sqrt{\frac{L}{2g}}$$

Pour $L=2\,\mathrm m$,

$$\boxed{T=2{,}01\,\mathrm s}$$

> [!PIEGE]
> Le coefficient de $\eta$ dans l’équation différentielle est une pulsation au carré. Il faut en prendre la racine, puis utiliser le facteur $2\pi$ pour obtenir la période.

### Q7

> [!INDICATION]
> Jugez la facilité d’observer la période trouvée. Distinguez ensuite les effets qui dissipent l’énergie et ceux qui modifient la forme ou le mouvement du liquide.

#### Solution

**L’expérience est réalisable** avec un tube en U transparent. Une période de l’ordre de deux secondes suffit pour observer le mouvement directement. La viscosité du liquide, les frottements aux parois et les pertes accrues dans le coude amortissent les oscillations. Les ménisques et leur interaction avec la paroi peuvent modifier la différence de pression entre les colonnes ou gêner le déplacement de la ligne de contact, surtout si le tube est étroit. Des mouvements transversaux ou des déformations des surfaces libres peuvent apparaître si la géométrie ou l’amplitude éloigne l’écoulement du modèle unidimensionnel.

> [!METHODE]
> Pour juger une expérience, confrontez le résultat à une échelle observable puis reliez chaque écart au modèle à un effet mesurable, par exemple la décroissance de l’amplitude au cours du temps.

### 1.1.2 — Approche historique des vagues de gravité par Newton

### Q8

> [!INDICATION]
> Rappelez l’équation du pendule simple aux petits angles. Comparez les coefficients de rappel des deux équations.

#### Solution

Un pendule simple de longueur $\ell$ a pour pulsation aux petits angles

$$\omega_{\rm p}=\sqrt{\frac{g}{\ell}}$$

En prenant $\ell=L/2$, on retrouve la pulsation $\sqrt{2g/L}$ du liquide. **Les périodes sont égales**, comme l’énonce Newton.

### Q9

> [!INDICATION]
> Repérez dans le temps les deux états extrêmes opposés de l’oscillateur. Repérez ensuite dans l’espace la distance dont le profil de vague s’est déplacé.

#### Solution

Les états extrêmes opposés des tubes fictifs sont séparés d’une demi-période. Pour $L=\lambda/2$, le temps $\Delta t=T/2$ vaut

$$\boxed{\Delta t=\frac{\pi}{2}\sqrt{\frac{\lambda}{g}}}$$

A et B étant une crête et un creux successifs, cela correspond à un déplacement des crêtes de $\lambda/2$. La vitesse de phase $c_\phi=\lambda/(2\Delta t)$ est donc

$$\boxed{c_\phi=\frac{\sqrt{g\lambda}}{\pi}}$$

**La vitesse est proportionnelle à $\sqrt{\lambda}$.**

> [!PIEGE]
> La demi-période décrit le changement de signe de l’élévation en un lieu fixe. Le décalage du profil correspondant se lit en suivant une crête sur une demi-longueur d’onde.

### Q10

> [!INDICATION]
> Faites apparaître le nombre d’onde à l’aide de la définition de la longueur d’onde, puis utilisez la vitesse de phase.

#### Solution

En utilisant $\omega=kc_\phi$ et $\lambda=2\pi/k$, le modèle de Newton donne

$$\boxed{\omega^2=\frac{2}{\pi}gk}$$

La dépendance en $k$ est celle des ondes de gravité en eau profonde. Le préfacteur de $\omega$ est $\sqrt{2/\pi}$ fois celui de la loi $\omega=\sqrt{gk}$.

### 1.2 — Oscillations d’une goutte

### 1.2.1 — Introduction à la capillarité

### Q11

> [!INDICATION]
> Identifiez la grandeur fixée quand la goutte se déforme et celle qui détermine son énergie dans ce régime.

#### Solution

À masse volumique et masse fixées, le volume est constant. L’énergie dominante, $\gamma S$, diminue lorsque l’aire $S$ de l’interface diminue. **La sphère minimise l’aire à volume donné**, ce qui explique la forme d’équilibre lorsque le contact est négligeable et que la capillarité domine.

### Q12

> [!INDICATION]
> Pour la pesanteur, calculez l’altitude du centre de masse au-dessus du point de contact. En champ uniforme, toutes les contributions se regroupent dans cette seule altitude.

#### Solution

L’aire exposée est celle de la sphère puisque le contact est assimilé à un point.

$$\boxed{E_T=4\pi\gamma R^2}$$

Le point de contact fixe l’origine des altitudes. Le centre de masse se trouve à l’altitude $R$ et la masse vaut $4\pi\rho R^3/3$.

$$\boxed{E_g=\frac{4\pi}{3}\rho gR^4}$$

> [!METHODE]
> En pesanteur uniforme, $E_g=Mgz_G$ à une constante près. Cette formule vient de l’intégrale de $\rho gz$ sur le volume. La symétrie sphérique place ici $G$ au centre.

### Q13

> [!INDICATION]
> Formez un rapport sans dimension entre les deux énergies et cherchez quand il devient de l’ordre de l’unité.

#### Solution

$$\frac{E_g}{E_T}=\frac{\rho g R^2}{3\gamma}$$

En prenant l’égalité des énergies comme critère de comparaison,

$$\boxed{R_{\rm c}=\sqrt{3}\,L_c}$$

Pour l’eau, $R_{\rm c}=4{,}69\,\mathrm{mm}$. **La gravité est négligeable pour $R\ll R_{\rm c}$.** Le rayon trouvé fournit une échelle de déformation par la pesanteur.

> [!PIEGE]
> Le facteur $\sqrt 3$ vient du critère d’égalité appliqué à la sphère et de la référence d’énergie imposée. L’ordre de grandeur de la transition reste la longueur capillaire.

### 1.2.2 — Modes de vibration d’une goutte cylindrique

### Q14

> [!INDICATION]
> Intégrez l’aire des secteurs polaires puis développez la racine carrée à l’ordre requis pour la variation d’énergie.

#### Solution

À hauteur $h$ constante, la conservation du volume équivaut à celle de l’aire de la base.

$$\pi R_0^2=\frac12\int_0^{2\pi}\bigl(R_1+a_n\cos(n\theta)\bigr)^2\,\mathrm d\theta$$

Le terme linéaire en $\cos(n\theta)$ s’intègre à zéro. L’intégrale de $\cos^2(n\theta)$ vaut $\pi$. Avec $R_1>0$, il vient

$$R_1=\sqrt{R_0^2-\frac{a_n^2}{2}}$$

$$\boxed{R_1=R_0-\frac{a_n^2}{4R_0}+O\!\left(\frac{a_n^4}{R_0^3}\right)}$$

> [!PIEGE]
> Remplacer $R_1$ par $R_0$ est permis au premier ordre pour le champ de vitesse. Ce remplacement dans l’aire latérale manquerait une contribution d’ordre deux, précisément l’ordre de l’énergie capillaire.

### Q15

> [!INDICATION]
> Exprimez le déplacement le long du contour dans la base polaire et exploitez l’orthogonalité des deux composantes.

#### Solution

À temps fixé, le déplacement est $\mathrm dR\,\vec e_r+R\,\mathrm d\theta\,\vec e_\theta$. Sa norme, pour $\mathrm d\theta>0$, donne

$$\boxed{\mathrm dl=R\sqrt{1+\frac{1}{R^2}\left(\frac{\partial R}{\partial\theta}\right)^2}\,\mathrm d\theta}$$

### Q16

> [!INDICATION]
> Développez la racine de Q15. Dans la correction déjà quadratique en $\partial_\theta R$, quel ordre suffit pour le facteur qui dépend de $R$ ?
>
> Intégrez ensuite séparément l’effet du rayon moyen et celui de la pente du contour.

#### Solution

L’aire latérale vaut $h\int_0^{2\pi}\mathrm dl$. À l’ordre deux, pour $n$ fixé,

$$\mathrm dl\simeq\left[R+\frac{(\partial_\theta R)^2}{2R_0}\right]\mathrm d\theta$$

L’intégrale de $R-R_0$ vaut $2\pi(R_1-R_0)$ et celle de $(\partial_\theta R)^2$ vaut $\pi n^2a_n^2$. Avec Q14, la variation d’aire est donc

$$\boxed{\Delta S_{\rm lat}=\frac{\pi h a_n^2}{2R_0}\left(n^2-1\right)}$$

Les deux bases conservent leur aire. On mesure $E_T$ à partir de l’état circulaire.

$$\boxed{E_T=\frac{\gamma\pi h a_n^2}{2R_0}\left(n^2-1\right)}$$

> [!METHODE]
> Les deux corrections sont de même ordre. L’ondulation allonge le périmètre, tandis que la conservation du volume réduit le rayon moyen. Le développement suppose aussi une pente faible, soit $n|a_n|/R_0\ll1$ si le numéro du mode devient grand.

### Q17

> [!INDICATION]
> Prenez la divergence de la relation entre le potentiel et la vitesse. Quelle condition cinématique porte sur cette divergence ?

#### Solution

L’incompressibilité impose $\operatorname{div}\vec v=0$. Puisque $\vec v=-\operatorname{grad}\phi$,

$$\boxed{\Delta\phi=0}$$

> [!METHODE]
> L’irrotationnalité autorise le potentiel de vitesse dans le domaine simplement connexe. L’incompressibilité impose ensuite l’équation de Laplace pour ce potentiel.

### Q18

> [!INDICATION]
> Injectez le facteur angulaire dans le Laplacien cylindrique et essayez une puissance de $r$. Contrôlez le comportement à l’axe.

#### Solution

Avec $\phi=b_n(r,t)\cos(n\theta)$ et aucune dépendance en $z$, l’équation radiale est

$$\partial_r^2 b_n+\frac{1}{r}\partial_r b_n-\frac{n^2}{r^2}b_n=0$$

L’insertion de $r^p$ donne $p^2-n^2=0$. Comme le domaine contient son axe, on retient la branche régulière $p=n$.

$$\boxed{b_n(r,t)=c_n(t)r^n}$$

### Q19

> [!INDICATION]
> Traitez la surface comme une frontière matérielle. Pour linéariser sa condition cinématique, comparez l’ordre de la vitesse tangentielle à celui de la pente de l’interface.

#### Solution

Une particule du contour vérifie $r-R(t,\theta)=0$ tout au long de son mouvement. La dérivation le long de sa trajectoire fournit

$$v_r(R,\theta,t)=\partial_t R+\frac{v_\theta(R,\theta,t)}{R}\,\partial_\theta R$$

Au premier ordre, le terme tangentiel est quadratique en l’amplitude, et $\dot R_1$ l’est aussi. On évalue donc la vitesse sur le cylindre de rayon $R_0$.

$$v_r(R_0,\theta,t)=\dot a_n\cos(n\theta)$$

La vitesse radiale donnée par le potentiel vaut $-n c_n(t)R_0^{n-1}\cos(n\theta)$ sur ce cylindre. Par identification,

$$\boxed{\phi(r,\theta,t)=-\frac{\dot a_n(t)}{nR_0^{n-1}}\,r^n\cos(n\theta)}$$

> [!PIEGE]
> Avec la convention $\vec v=-\operatorname{grad}\phi$ du sujet, le signe du potentiel doit donner une vitesse radiale dirigée vers l’extérieur lorsque le rayon augmente.

### Q20

> [!INDICATION]
> Exprimez l’énergie cinétique d’un élément de volume à partir de la vitesse, puis remplacez celle-ci par le champ dérivé de $\phi$.

#### Solution

En notant $V(t)$ le domaine occupé par le liquide,

$$\boxed{E_c=\frac{\rho}{2}\iiint_{V(t)}\lvert\operatorname{grad}\phi\rvert^2\,\mathrm d\tau}$$

À l’ordre deux en l’amplitude, on peut intégrer sur le cylindre au repos, puisque l’intégrande est déjà quadratique.

### Q21

> [!INDICATION]
> Développez la divergence du produit et utilisez l’équation satisfaite par $\phi$.

#### Solution

$$\operatorname{div}(\phi\operatorname{grad}\phi)=\lvert\operatorname{grad}\phi\rvert^2+\phi\Delta\phi$$

L’équation de Laplace annule le dernier terme. Ainsi

$$\boxed{\lvert\operatorname{grad}\phi\rvert^2=\operatorname{div}(\phi\operatorname{grad}\phi)}$$

### Q22

> [!INDICATION]
> Appliquez Green-Ostrogradsky. Identifiez les morceaux de la frontière où le flux est nul et calculez la dérivée normale sur le reste de la frontière.

#### Solution

Le théorème de Green-Ostrogradsky appliqué sur le cylindre non déformé $V_0$ donne, à l’ordre deux,

$$E_c=\frac{\rho}{2}\iint_{\partial V_0}\phi\,\partial_\nu\phi\,\mathrm dS$$

Les bases ne contribuent pas puisque $\partial_z\phi=0$. Sur la paroi latérale, $\mathrm dS=R_0\,\mathrm d\theta\,\mathrm dz$ et $\partial_\nu=\partial_r$.

D’après Q19, $\phi(R_0,\theta,t)=-(R_0/n)\dot a_n\cos(n\theta)$ et $\partial_r\phi(R_0,\theta,t)=-\dot a_n\cos(n\theta)$.

L’intégrale angulaire du carré du cosinus donne $\pi$ et l’intégrale en $z$ donne $h$.

$$\boxed{E_c=\frac{\rho\pi hR_0^2}{2n}\dot a_n^2}$$

> [!METHODE]
> Le passage au bord exploite à la fois l’équation de Laplace et la connaissance de la vitesse normale. Comme le produit $\phi\,\partial_\nu\phi$ est quadratique, les corrections de géométrie de la frontière n’interviennent pas à cet ordre.

### Q23

> [!INDICATION]
> Identifiez dans les deux énergies les coefficients associés à l’inertie et au rappel. Dérivez leur somme.

#### Solution

Avec les frottements et la dissipation négligés, $E_c+E_T$ est constante dans le modèle considéré. En dérivant les résultats de Q16 et Q22, on obtient

$$0=\dot a_n\left(\frac{\rho\pi hR_0^2}{n}\ddot a_n+\frac{\gamma\pi h}{R_0}(n^2-1)a_n\right)$$

L’équation du mode s’obtient sur les intervalles où $\dot a_n\ne0$ et se prolonge aux extrema par continuité.

$$\boxed{\ddot a_n+\omega_n^2 a_n=0}$$

$$\boxed{\omega_n^2=\frac{\gamma n(n^2-1)}{\rho R_0^3}}$$

> [!METHODE]
> L’épaisseur $h$ intervient dans l’inertie comme dans le coût de déformation. Elle se simplifie dans leur rapport pour ce modèle de mouvement horizontal à épaisseur fixe.

### Q24

> [!INDICATION]
> Convertissez le rayon et la tension superficielle en unités SI, puis passez de la pulsation à la fréquence.

#### Solution

$$f_n=\frac{1}{2\pi}\sqrt{\frac{\gamma n(n^2-1)}{\rho R_0^3}}$$

Avec $R_0=5{,}00\times10^{-3}\,\mathrm m$ et $\gamma=72\times10^{-3}\,\mathrm{N\,m^{-1}}$,

$$\boxed{f_3=18{,}7\,\mathrm{Hz}}$$

$$\boxed{f_7=70{,}0\,\mathrm{Hz}}$$

### Q25

> [!INDICATION]
> Passez de l’angle à l’abscisse curviligne sur le cercle au repos. Identifiez le terme qui multiplie cette abscisse dans la phase.

#### Solution

Sur le contour de référence, l’abscisse curviligne est $s=R_0\theta$. La phase spatiale vaut $n\theta$ et s’écrit $k_ns$. Il y a $n$ longueurs d’onde sur le périmètre $2\pi R_0$.

$$\boxed{k_n=\frac{n}{R_0}}$$

L’expression de Q23 devient

$$\boxed{\omega_n^2=\frac{\gamma}{\rho}\left(k_n^3-\frac{k_n}{R_0^2}\right)}$$

### Q26

> [!INDICATION]
> Traduisez la séparation entre la longueur d’onde et le périmètre en une condition sur le rang du mode. Comparez les deux termes de la dispersion.

#### Solution

L’hypothèse $\lambda_n\ll2\pi R_0$ signifie $n\gg1$. Le rapport de la correction en $k_n/R_0^2$ au terme principal en $k_n^3$ vaut $1/n^2$. Il reste

$$\boxed{\omega_n\simeq\sqrt{\frac{\gamma}{\rho}}\,k_n^{3/2}}$$

> [!METHODE]
> La loi obtenue est celle des ondes purement capillaires sur une interface plane en eau profonde. Au voisinage d’un point du bord, la longueur d’onde devient assez courte pour que l’effet de courbure soit faible, dans la limite des petites déformations.

## Partie II — Ondes de surface

> [!METHODE]
> La profondeur introduit une deuxième longueur à comparer à la longueur d’onde. En eau profonde, le mouvement décroît avant d’atteindre le fond. En eau peu profonde, le fond contrôle la célérité et la réfraction. La linéarisation suppose aussi une onde assez petite, condition distincte de ces deux régimes de profondeur.

### 2.1 — Vagues en régime d’eau profonde

### 2.1.1 — Cinématique

### Q27

> [!INDICATION]
> Dériver deux fois par rapport à $x$ multiplie la partie sinusoïdale par un facteur constant. Utiliser ensuite une condition physique quand $z$ tend vers $-\infty$, en plus de la normalisation en surface.

#### Solution

En reportant le potentiel de l’énoncé dans $\Delta\phi=0$ et en identifiant le facteur du cosinus, on obtient

$$f''-k^2f=0.$$

La solution générale est $C_+e^{kz}+C_-e^{-kz}$. Le second terme donnerait une vitesse divergente à grande profondeur, donc $C_-=0$. La condition $f(0)=1$ fixe $C_+=1$.

$$\boxed{f(z)=e^{kz}}$$

> [!METHODE]
> Les deux exponentielles satisfont l’équation différentielle. Le signe admissible se lit avec l’orientation de l’axe vertical. Ici, la profondeur augmente quand $z$ diminue.

### Q28

> [!INDICATION]
> La surface libre est une surface matérielle. Suivre une particule qui lui appartient et dériver l’égalité donnant sa cote.

#### Solution

Une particule de la surface vérifie $z_P(t)=\eta(x_P(t),t)$. En dérivant le long de son mouvement,

$$v_z(x,\eta,t)=\partial_t\eta+v_x(x,\eta,t)\partial_x\eta.$$

On note $\phi_x$ et $\phi_z$ les dérivées partielles du potentiel, évaluées au point indiqué. Comme $\mathbf v=-\nabla\phi$, il vient

$$\boxed{\partial_t\eta-\partial_x\eta\,\phi_x(x,\eta,t)=-\phi_z(x,\eta,t)}$$

> [!PIEGE]
> La dérivée $\partial_t\eta$ est prise à abscisse fixe. Une particule qui se déplace horizontalement sur une surface pentue change aussi d’altitude du fait de ce déplacement.

### Q29

> [!INDICATION]
> Développer le facteur vertical autour de la surface de repos. Comparer aussi la taille du terme de transport à celle des vitesses en surface.

#### Solution

La dépendance verticale trouvée en Q27 donne

$$\phi_z(x,\eta,t)=e^{k\eta}\phi_z(x,0,t).$$

Pour $ka\ll1$, on a $e^{k\eta}=1+O(ka)$ et $\partial_x\eta=O(ka)$. Les deux dérivées spatiales de $\phi$ sont de l’ordre de $kb$. Le terme de transport et la correction due au déplacement de la surface sont donc plus petits d’un facteur $ka$. À l’ordre linéaire,

$$\boxed{\partial_t\eta=-\phi_z(x,0,t)}$$

> [!METHODE]
> Pour linéariser uniformément sur une période, contrôler $ka$, le maximum de $|k\eta|$. Une surface passe par $\eta=0$ à chaque période, même lorsque sa pente est trop forte pour la théorie linéaire.

### Q30

> [!INDICATION]
> Avec $\eta=a\cos(\omega t-kx)$, la dérivée temporelle est en quadrature. Identifier séparément les coefficients du sinus et du cosinus.

#### Solution

En posant $\vartheta=\omega t-kx$, la condition de Q29 devient

$$a\omega\sin\vartheta=kb\cos(\vartheta+\psi).$$

Pour $b>0$, l’identification impose $\cos\psi=0$ et $\sin\psi=-1$. On trouve $b=a\omega/k$ et $\psi=-\pi/2$ modulo $2\pi$, d’où

$$\boxed{\phi(x,z,t)=\frac{a\omega}{k}e^{kz}\sin(\omega t-kx)}$$

### Q31

> [!INDICATION]
> Calculer les deux composantes de $-\nabla\phi$. À l’ordre linéaire, les évaluer au centre du mouvement, puis intégrer en temps.

> [!INDICATION]
> Pour trouver le sens du parcours, choisir l’instant où la particule est au sommet de sa trajectoire et déterminer le signe de sa vitesse horizontale.

#### Solution

Les composantes sont $v_x=a\omega e^{kz}\cos\vartheta$ et $v_z=-a\omega e^{kz}\sin\vartheta$. Elles sont déjà du premier ordre en $a$. Les évaluer au point fixe $M(x,z)$ au lieu de $P$ introduit donc une correction d’ordre supérieur. En intégrant les deux composantes et en choisissant $M$ comme position moyenne, il vient

$$\boxed{x_P=x+ae^{kz}\sin(\omega t-kx)}$$

$$\boxed{z_P=z+ae^{kz}\cos(\omega t-kx)}$$

La trajectoire linéaire est un **cercle de centre $M$ et de rayon $ae^{kz}$**. Au sommet, lorsque $\vartheta=0$ modulo $2\pi$, la vitesse est dirigée selon $+\mathbf e_x$.

Le parcours est donc **horaire** sur un tracé où $x$ augmente vers la droite et $z$ vers le haut.

> [!PIEGE]
> Le déplacement de la phase à la surface et le mouvement de matière sont deux observables distinctes. La crête progresse selon $x$, tandis que la particule revient à sa position initiale au premier ordre.

### 2.1.2 — Approche énergétique

### Q32

> [!INDICATION]
> La somme des carrés efface la phase. Intégrer d’abord sur $z$ et chercher à quel ordre intervient le déplacement de la borne supérieure.

#### Solution

Les deux composantes de vitesse étant en quadrature,

$$\|\mathbf v\|^2=a^2\omega^2e^{2kz}.$$

Il en résulte la densité volumique

$$e_c(z)=\frac{\rho a^2\omega^2}{2}e^{2kz}.$$

L’intégration verticale donne

$$E_c=\frac{\rho a^2\omega^2}{4k\lambda}\int_0^\lambda e^{2k\eta(x,t)}\,\mathrm dx.$$

Au premier ordre utile pour l’énergie, c’est-à-dire à l’ordre $a^2$, le facteur $e^{2k\eta}$ est remplacé par $1$. Ainsi

$$\boxed{\langle E_c\rangle=\frac{\rho a^2\omega^2}{4k}}$$

> [!METHODE]
> L’effet d’une borne mobile se juge à partir de l’ordre de l’intégrande. L’intégrande est déjà quadratique ici. En Q37, il est linéaire et le déplacement de la borne produit justement le premier terme moyen non nul.

### Q33

> [!INDICATION]
> Comparer l’eau présente dans une colonne à celle de la même colonne au repos. Pour un creux, tenir compte du signe de l’énergie de la tranche retirée.

#### Solution

Avec l’origine à $z=0$, l’énergie de l’élément est $\rho gz\,\mathrm dx\,\mathrm dy\,\mathrm dz$, soit $e_p(z)=\rho gz$. On soustrait l’énergie de la colonne au repos avant d’intégrer en profondeur. Par unité de surface horizontale, la différence vaut

$$\int_0^{\eta(x,t)}\rho gz\,\mathrm dz=\frac{\rho g}{2}\eta(x,t)^2.$$

Ce résultat est positif pour une élévation comme pour un creux. Comme $\langle\cos^2\vartheta\rangle=1/2$,

$$\boxed{\langle E_g\rangle=\frac{\rho ga^2}{4}}$$

> [!PIEGE]
> L’énergie du fluide de profondeur infinie prise globalement dépend d’une intégrale divergente. L’intégrale de la différence entre la colonne perturbée et la colonne au repos est finie.

### Q34

> [!INDICATION]
> Dans la direction $x$, le petit côté de la surface est incliné. Dans la direction $y$, sa longueur est inchangée.

#### Solution

Les côtés tangents de l’élément d’interface sont $\mathrm dx\,\mathbf e_x+(\partial_x\eta)\mathrm dx\,\mathbf e_z$ et $\mathrm dy\,\mathbf e_y$. Ils sont orthogonaux. Leur produit de longueurs donne l’aire, dont on soustrait $\mathrm dx\,\mathrm dy$.

$$\boxed{\mathrm dS=\left(\sqrt{1+(\partial_x\eta)^2}-1\right)\mathrm dx\,\mathrm dy}$$

### Q35

> [!INDICATION]
> Développer la racine à l’ordre utile en pente, puis moyenner le carré de la dérivée spatiale.

#### Solution

Pour $ka\ll1$, la variation de surface rapportée à l’aire horizontale vaut $(\partial_x\eta)^2/2$ à l’ordre $a^2$. Ainsi

$$E_{\mathrm{cap}}=\frac{\gamma}{2}(\partial_x\eta)^2.$$

Avec $\partial_x\eta=ka\sin\vartheta$ et $\langle\sin^2\vartheta\rangle=1/2$,

$$\boxed{\langle E_{\mathrm{cap}}\rangle=\frac{\gamma k^2a^2}{4}}$$

### Q36

> [!INDICATION]
> Additionner les deux contributions à l’énergie potentielle, puis utiliser l’égalité des moyennes de l’énergie cinétique et de l’énergie potentielle.

#### Solution

L’équipartition du mouvement harmonique impose

$$\frac{\rho\omega^2a^2}{4k}=\frac{\rho ga^2}{4}+\frac{\gamma k^2a^2}{4}.$$

Pour $a\ne0$, on obtient la branche de pulsation positive

$$\boxed{\omega(k)=\sqrt{gk+\frac{\gamma}{\rho}k^3}}$$

> [!METHODE]
> Comparer $gk$ et $(\gamma/\rho)k^3$ permet de savoir quel rappel domine. Leur rapport capillarité sur gravité vaut $(kL_c)^2$, avec la longueur capillaire définie en Q13.

### Q37

> [!INDICATION]
> Découper l’intégrale verticale en une partie allant jusqu’au niveau au repos et une tranche allant du niveau au repos à la cote réelle de la surface.

> [!INDICATION]
> Dans la tranche mobile, évaluer d’abord $v_x$ à $z=0$. Observer le lien entre sa phase et celle de $\eta$.

#### Solution

On utilise le champ du premier ordre $v_x^{(1)}=a\omega e^{kz}\cos\vartheta$. Sa contribution intégrée de $-\infty$ à $0$ s’annule en moyenne temporelle. Dans le modèle d’une onde progressive périodique, sans courant moyen imposé, la correction à la vitesse eulérienne d’ordre deux ne contribue pas non plus en moyenne sur ce domaine fixe. En effet, le champ moyen est indépendant de $x$ et, par irrotationnalité, la composante horizontale moyenne est indépendante de $z$. Elle s’annule donc par la condition à grande profondeur.

La tranche comprise entre $0$ et $\eta$ contribue dès l’ordre $a^2$, à partir de $v_x^{(1)}(x,0,t)$. À cet ordre,

$$\langle\mathbf P\rangle=\rho\left\langle\eta\,v_x^{(1)}(x,0,t)\right\rangle\mathbf e_x.$$

Les deux facteurs oscillent en phase et la moyenne de leur produit vaut $a^2\omega/2$. Avec $c_\phi=\omega/k$,

$$\boxed{\langle\mathbf P\rangle=\frac{\rho c_\phi a^2 k}{2}\,\mathbf e_x}$$

> [!METHODE]
> Le signe se déduit aussi en suivant les colonnes fixe et mobile. Sous une crête, la tranche ajoutée a une vitesse horizontale positive. Sous un creux, on retire une tranche qui aurait eu une vitesse négative. Les deux situations donnent une contribution positive.

### Q38

> [!INDICATION]
> Reconstituer la grandeur à partir de l’énergie surfacique et de la pulsation. Identifier séparément l’unité d’action et le facteur lié à la surface.

#### Solution

La grandeur $\mathcal J=\rho c_\phi a^2/2$ vérifie

$$\boxed{\mathcal J=\frac{\langle E_m\rangle}{\omega}}$$

C’est une **action par unité de surface**, d’unité $\mathrm{J\,s\,m^{-2}}$, soit $\mathrm{kg\,s^{-1}}$. En mécanique, le coefficient constant $b$ d’un frein à force proportionnelle à la vitesse, $\mathbf F=-b\mathbf v$, a exactement cette dimension.

Pour une surface $S$ donnée, c’est l’action $S\mathcal J$ qui a la dimension de la constante de Planck $h_{\mathrm P}$ ou de la constante réduite $\hbar$.

> [!METHODE]
> Les deux relations s’écrivent $\langle E_m\rangle=\omega\mathcal J$ et $\langle\mathbf P\rangle=\mathbf k\mathcal J$. L’action surfacique commune fournit l’analogie employée en Q62.

### 2.2 — Vagues en régime d’eau peu profonde

### 2.2.1 — Effet d’une bathymétrie variable. Cas unidimensionnel

### Q39

> [!INDICATION]
> Faire le bilan sur une bande de largeur unité entre deux abscisses. Quelle quantité d’énergie franchit un bord pendant $\mathrm dt$ ?

#### Solution

En eau peu profonde, $\omega=ck$ et la vitesse de groupe égale $c$. Le flux d’énergie moyen par unité de largeur vaut donc $cE$. Le contenu de la bande $[x,x+\mathrm dx]$ reste constant en régime stationnaire. En l’absence de dissipation, la puissance entrante égale la puissance sortante, d’où

$$\boxed{\frac{\mathrm d}{\mathrm dx}(cE)=0}$$

> [!METHODE]
> La grandeur conservée en traversant la bande est la puissance par unité de largeur, en $\mathrm{W\,m^{-1}}$. L’énergie moyenne par unité de surface peut varier si la célérité change.

### Q40

> [!INDICATION]
> Écrire la profondeur comme l’opposé de l’altitude du fond. À fréquence fixe, relier la longueur d’onde locale à la célérité.

#### Solution

Dans le domaine immergé $0<x<x_s$, où $x_s=h_0/\tan\beta$, la profondeur est $h(x)=h_0-x\tan\beta$. Puisque $c(x)=\sqrt{gh(x)}$ et que $f$ se conserve,

$$\boxed{\lambda(x)=\frac{\sqrt{g(h_0-x\tan\beta)}}{f}}$$

**Les crêtes se rapprochent en allant vers la plage.**

### Q41

> [!INDICATION]
> Injecter la densité surfacique de l’équation (13) dans le flux conservé de Q39. Évaluer ce flux en $x=0$.

#### Solution

Comme $E=\rho ga^2/2$, le bilan donne $c(x)a(x)^2=c(0)a_0^2$. En utilisant $c\propto\sqrt h$,

$$\boxed{a(x)=a_0\left(\frac{h_0}{h_0-x\tan\beta}\right)^{1/4}}$$

**L’amplitude croît avec $x$** dans le domaine de validité du modèle. Chaque unité de surface porte davantage d’énergie quand le transport de cette énergie ralentit.

### Q42

> [!INDICATION]
> Comparer l’amplitude à la profondeur, et pas seulement la longueur d’onde à la profondeur. Représenter sur le même dessin le changement d’espacement et celui d’amplitude.

> [!INDICATION]
> Examiner ce que devient l’échelle $h/|\mathrm dh/\mathrm dx|$ par rapport à la longueur d’onde quand on approche du point où le fond atteint la surface au repos.

#### Solution

En approchant de $x_s$, le modèle donne

$$\frac{a(x)}{h(x)}=\frac{a_0}{h_0}\left(1-\frac{x}{x_s}\right)^{-5/4}.$$

**L’hypothèse $a\ll h$ finit par cesser d’être vérifiée**, ce qui rend les termes non linéaires importants. Le fond n’est plus non plus lentement variable à la limite du rivage, puisque $h/|h'|$ tend vers zéro plus vite que $\lambda$. En pratique, la houle se raidit, déferle et peut remonter sur la plage. Une grande partie de son énergie alimente la turbulence et finit par être dissipée en chaleur. Une fraction peut être réfléchie.

Pour construire le schéma à un instant donné, tracer la droite $z_f=-h_0+x\tan\beta$ jusqu’à sa rencontre avec la surface au repos. Dans le domaine linéaire, le profil à l’instant $t_0$ s’obtient en intégrant le nombre d’onde local pour calculer la phase, à une constante près.

$$\eta(x,t_0)\simeq a(x)\cos\!\left(\omega t_0-\int_0^x k(u)\,\mathrm du\right)$$

Tracer autour de $z=0$ les deux enveloppes $\pm a(x)$, jusqu’à l’approche du déferlement. Entre elles, placer des crêtes d’espacement décroissant, de hauteur croissante. Terminer par une crête qui se raidit puis par une zone de déferlement avant $x_s$.

> [!PIEGE]
> La relation $\lambda\gg h$ est de mieux en mieux satisfaite d’après les lois trouvées près du rivage. Les deux contrôles qui échouent concernent l’amplitude relative et la variation locale du fond.

### 2.2.2 — Effet d’une bathymétrie variable. Cas général

### Q43

> [!INDICATION]
> Écrire la phase de part et d’autre de la marche en posant $x=0$. La continuité doit valoir pour toute abscisse le long de la marche et à tout instant.

#### Solution

À $x=0$, la partie spatiale de la phase dépend seulement de $y$. L’égalité des phases à une constante près, pour tout $y$ et tout $t$, impose une pulsation commune et la conservation de la composante tangentielle du vecteur d’onde.

$$\boxed{k_0\sin\alpha_0=k_1\sin\alpha_1}$$

Puisque $k_j=\omega/\sqrt{gh_j}$, les nombres d’onde et les angles vérifient les relations suivantes.

$$\frac{k_1}{k_0}=\sqrt{\frac{h_0}{h_1}}$$

$$\boxed{\sin\alpha_1=\sqrt{\frac{h_1}{h_0}}\sin\alpha_0}$$

Si $h_1<h_0$, le nombre d’onde augmente et la direction transmise se rapproche de la normale à la marche. L’incidence normale ne donne pas de déviation. C’est l’analogue de la **réfraction de Snell-Descartes** vers un milieu où la célérité est plus faible.

> [!METHODE]
> La symétrie par translation le long de l’interface laisse inchangée la composante tangentielle du vecteur d’onde. Le nombre d’onde change car la fréquence se conserve tandis que la célérité change.

### Q44

> [!INDICATION]
> Appliquer le raccord de phase de Q43 à chacune des interfaces fictives. Quelle direction reste tangente à toutes ces interfaces ?

#### Solution

Toutes les interfaces fictives, données par $x=\text{constante}$, ont pour direction tangentielle $\mathbf e_y$. Le raccord de phase impose à chacune d’elles l’égalité des composantes tangentielles des vecteurs d’onde. Ainsi, sur tout le rayon,

$$\boxed{k(x)\sin\alpha(x)=K}$$

Pour un rayon incident de nombre d’onde $k_0$ et d’angle $\alpha_0$, on a $K=k_0\sin\alpha_0$.

### Q45

> [!INDICATION]
> La pente du rayon est le quotient des composantes de son vecteur tangent. Expliciter la composante selon $x$ en choisissant le signe correspondant à la propagation vers la plage.

#### Solution

Le vecteur $(1,y_R')$ est colinéaire à $\mathbf k$, donc

$$\frac{\mathrm dy_R}{\mathrm dx}=\frac{k\sin\alpha}{k\cos\alpha}.$$

Sur la branche où la propagation se fait vers les $x$ croissants, $k\cos\alpha$ est positif. Sa valeur est $\sqrt{k^2-K^2}$, d’où

$$\boxed{\frac{\mathrm dy_R}{\mathrm dx}=\frac{K}{\sqrt{k^2-K^2}}}$$

> [!PIEGE]
> Le choix de la racine correspond à un choix de propagation. Une pente infinie traduirait un rayon dirigé suivant $y$, à la limite où $y_R$ ne pourrait plus être décrit localement comme une fonction de $x$.

### Q46

> [!INDICATION]
> Tracer le fond à partir de $z_f=-h$ dans le domaine mouillé. Exprimer $k$ en fonction de $h$, puis $K$ en fonction des données à gauche de $x=0$.

#### Solution

Dans le plan $Oxz$, le fond est horizontal à la cote $-h_0$ pour $x<0$. Pour $0<x<x_b$, il remonte suivant la parabole

$$z_f(x)=-h_0\left(1-\frac{x}{x_b}\right)^2.$$

Elle passe par $(0,-h_0)$, est concave vers le bas et atteint la surface au repos en $(x_b,0)$ avec une tangente horizontale. Elle se raccorde au fond horizontal avec un changement de pente en $x=0$.

En notant $k_0=\omega/\sqrt{gh_0}$, le nombre d’onde dans le domaine immergé vaut $k(x)=k_0/(1-x/x_b)$. Le résultat de Q45 avec $K=k_0\sin\alpha_0$ donne

$$\boxed{\frac{\mathrm dy_R}{\mathrm dx}=\frac{(1-x/x_b)\sin\alpha_0}{\sqrt{1-(1-x/x_b)^2\sin^2\alpha_0}}}$$

### Q47

> [!INDICATION]
> Différencier les deux nouvelles coordonnées. Vérifier le sens dans lequel varie $\xi$ quand $x$ croît.

#### Solution

Comme $\mathrm d\eta=\mathrm dy_R/x_b$ et $\mathrm d\xi=-\mathrm dx/x_b$, la nouvelle pente est l’opposée de l’ancienne. La substitution $1-x/x_b=\xi$ donne

$$\boxed{\frac{\mathrm d\eta}{\mathrm d\xi}=-\frac{\xi\sin\alpha_0}{\sqrt{1-\xi^2\sin^2\alpha_0}}}$$

### Q48

> [!INDICATION]
> Chercher une primitive contenant la racine du dénominateur. Isoler cette racine avant d’élever au carré pour faire apparaître l’équation du cercle.

#### Solution

Pour $s=\sin\alpha_0\ne0$, une primitive de la pente est $s^{-1}\sqrt{1-s^2\xi^2}$. En écrivant $C$ pour la constante d’intégration, on obtient

$$\eta-C=\frac{\sqrt{1-s^2\xi^2}}{s}.$$

Avec $y_c=x_b C$, l’équation s’écrit

$$\boxed{(x-x_b)^2+(y_R-y_c)^2=\frac{x_b^2}{\sin^2\alpha_0}}$$

Le centre est $(x_b,y_c)$ et le rayon vaut $x_b/|\sin\alpha_0|$, soit $x_b/\sin\alpha_0$ pour l’incidence positive du sujet. L’équation avant élévation au carré fixe l’arc. À incidence normale, Q45 donne directement un rayon rectiligne parallèle à $Ox$.

> [!PIEGE]
> L’équation du cercle contient deux branches. Le signe de $y_R-y_c$ se lit dans la primitive et le domaine immergé impose $0\le x\le x_b$.

### Q49

> [!INDICATION]
> Fixer la constante avec le point $(0,0)$. Utiliser l’expression avant élévation au carré pour choisir de quel côté du rayon se trouve le centre.

#### Solution

Avec $s=1/2$, le rayon est $r=x_b/s=2{,}00\ \mathrm{km}$ et l’arc choisi en Q48 vérifie $y_R-y_c>0$. La condition $y_R(0)=0$ donne

$$y_c=-\sqrt{r^2-x_b^2}.$$

On trouve $y_c=-1{,}73\ \mathrm{km}$. La cote à l’arrivée sur la plage est

$$y_R(x_b)=r-\sqrt{r^2-x_b^2}.$$

Pour tracer le rayon dans le plan $Oxy$, placer le centre $(1{,}00\ \mathrm{km},-1{,}73\ \mathrm{km})$ et le point de départ $O$.

Pour $x<0$, tracer la droite passant par $O$ et inclinée à $30^\circ$ au-dessus de l’axe $Ox$.

La prolonger par l’arc situé au-dessus du centre, entre $O$ et le point de la droite $x=x_b$ de cote $268\ \mathrm m$.

La pente décroît de $\tan 30^\circ$ à $0$ et la tangente finale est suivant $+\mathbf e_x$.

```text
    y ↑                ·······● arrivée
      │          ····´        │
      │      ···´             │ rivage
      │  ···´                 │
──────O·´─────────────────────┼────→ x
    ╱ │                       │
  ╱   │                       ● centre
 rayon incident               x = x_b
```

### Q50

> [!INDICATION]
> Utiliser la conservation de la composante tangentielle et la variation de $k$ lorsque la vitesse décroît. Distinguer vecteur d’onde et front d’onde.

#### Solution

Quand $h$ tend vers zéro dans le modèle, $k=\omega/\sqrt{gh}$ augmente sans borne. Comme $k\sin\alpha=K$ reste fini, $\sin\alpha$ tend vers zéro. **La propagation devient normale au rivage et les fronts de vagues deviennent parallèles à la plage.** La tendance est valable tant que la propagation locale en eau peu profonde dans un fond lentement variable est applicable.

> [!METHODE]
> Sur un schéma, marquer par des flèches les rayons et par des lignes les crêtes. Les rayons donnent le sens de déplacement des crêtes et leur sont perpendiculaires.

### Q51

> [!INDICATION]
> Comparer l’orientation des crêtes au large à celle des crêtes près de la plage. Relier les bandes d’écume, si elles sont visibles, à la limite du modèle linéaire.

#### Solution

La photographie de la figure 6 n’est pas restituée dans l’extraction texte. Sur le PDF local, les crêtes visibles au large sont obliques au rivage. Près de la côte, elles s’incurvent et s’orientent sensiblement parallèlement au bord. C’est la réfraction prévue par Q50 quand la célérité diminue en eau moins profonde. Les lignes d’écume proches du rivage signalent le déferlement, compatible avec la croissance du rapport $a/h$ étudiée en Q42. La comparaison est qualitative.

### Q52

> [!INDICATION]
> Tracer les isobathes du cône vues du dessus. Elles jouent le rôle d’interfaces courbes qui ralentissent l’onde en direction de l’île.

> [!INDICATION]
> Pour construire un front à temps fixé, comparer la distance parcourue par ses portions encore au large, sur le fond horizontal, et par celles entrées depuis un moment sur le flanc sous-marin.

#### Solution

Dans le plan horizontal, tracer deux cercles concentriques de rayons $R_b$ pour le rivage et $R$ pour le début de la pente sous-marine. Les isobathes intermédiaires sont également des cercles, et $c$ décroît vers l’intérieur de la couronne. À gauche de la couronne, dessiner des fronts incidents rectilignes, parallèles à $Oy$, qui se déplacent vers $+\mathbf e_x$.

Lorsqu’un front arrive sur la pente, sa partie centrale y entre d’abord et prend du retard sur ses extrémités. Vu de dessus, le milieu du front est alors en retrait vers l’amont. Prolonger le front par des arcs qui se courbent autour de la partie de l’île tournée vers l’arrivée des vagues.

Pour préciser leur orientation, on peut découper la pente en couronnes de profondeur constante. Sur un segment de rayon rectiligne, la distance de sa droite au centre de l’île vaut $r|\sin\alpha|$, où $\alpha$ est l’angle avec la direction radiale. Dans une couronne, $k$ est constant.

À la traversée d’un cercle, $r$ est le même des deux côtés et $k\sin\alpha$ se conserve par raccord de phase. Ainsi $rk|\sin\alpha|$ reste constant le long du rayon. Comme $r$ tend vers $R_b$ et que $k$ croît, les rayons qui atteignent le voisinage de la côte deviennent presque radiaux.

Tracer les fronts presque concentriques au cercle de rayon $R_b$, avec des crêtes plus rapprochées du côté peu profond. Le dessin est symétrique par rapport à l’axe d’incidence qui passe par le centre de l’île.

> [!PIEGE]
> Le ralentissement détermine le sens de la courbure. Dans la zone où le front vient d’aborder la pente, les portions qui avancent encore au large sont en avant de la portion centrale ralentie.

### Q53

> [!INDICATION]
> Faire l’analogie avec un obstacle de dimension comparable à la longueur d’onde en optique. Examiner surtout la région derrière l’île.

#### Solution

Lorsque $R$ n’est plus grand devant $\lambda$, l’approximation locale par des rayons devient insuffisante. Il faut tenir compte de la **diffraction** par l’île et les variations de profondeur. Les fronts diffractés s’étendent dans son sillage et y donnent un champ ondulatoire, y compris dans les régions que les rayons incidents directs n’atteignent pas.

## Partie III — Interactions non-linéaires entre ondes

**Rappel de cours.** Un produit de deux sinusoïdes contient des fréquences égales à la somme et à la différence de leurs fréquences. Pour des ondes progressives, la même addition ou soustraction porte sur leurs vecteurs d’onde. Le produit fournit donc un terme source dont il faut comparer la phase à celle d’un mode de propagation du milieu.

### 3.1 — Addition de fréquences en optique non-linéaire

### Q54

> [!INDICATION]
> Prendre le rotationnel de Maxwell-Faraday, puis remplacer le rotationnel de $\vec B$ par Maxwell-Ampère. Utiliser la géométrie d’une onde plane transverse pour simplifier le double rotationnel.

#### Solution

Le champ est polarisé selon $\vec e_y$ et dépend de $x$ et $t$. Sa divergence est nulle. Le double rotationnel obtenu à partir de Maxwell-Faraday et de Maxwell-Ampère donne alors

$$\Delta\vec E=\frac{1}{c^2}\partial_t^2\vec E+\mu_0\partial_t\vec j.$$

En projetant sur $\vec e_y$ puis en introduisant le courant de polarisation donné dans l’énoncé, on trouve

$$\boxed{\partial_x^2E-\frac{n^2(\omega)}{c^2}\partial_t^2E=\frac{\chi}{c^2}\partial_t^2(E^2).}$$

Dans le terme linéaire d’un champ polychromatique, l’indice $n(\omega)$ s’applique à chaque composante à sa propre pulsation.

> [!PIEGE]
> Le courant de polarisation figure dans Maxwell-Ampère même en l’absence de charges libres. La partie linéaire de ce courant se combine au terme de déplacement du vide pour donner le facteur $n^2$.

### Q55

> [!INDICATION]
> Dériver deux fois le produit de l’enveloppe $A_p$ et de l’exponentielle. Comparer la taille des termes à l’aide d’une longueur caractéristique de variation de $A_p$.

> [!INDICATION]
> Développer le carré du champ et repérer une fréquence créée qui ne figure pas parmi les trois pulsations retenues.

#### Solution

La propagation linéaire impose $k_p=n(\omega_p)\omega_p/c$. En posant $\phi_p=\omega_pt-k_px$ et en insérant l’écriture complexe de l’énoncé, on obtient, pour les indices $p$ et $q$ compris entre 1 et 3,

$$\sum_p\left(A_p''-2ik_pA_p'\right)e^{i\phi_p}=-\frac{\chi}{c^2}\sum_p\sum_q(\omega_p+\omega_q)^2A_pA_q e^{i(\phi_p+\phi_q)}.$$

Les termes linéaires en $A_p$ se compensent grâce à la dispersion linéaire. Le carré crée notamment des composantes de pulsation $2\omega_1$ et $2\omega_2$. Pour le champ réel, des composantes aux pulsations différences apparaissent également. **L’ensemble des trois ondes n’est pas fermé.**

La projection sur leurs pulsations est une troncature perturbative. Si $\ell_A$ désigne l’échelle spatiale de l’enveloppe, le rapport des ordres de grandeur de $A_p''$ et $2k_pA_p'$ est $1/(2k_p\ell_A)$. Il est petit lorsque $\ell_A\gg\lambda_p$.

> [!METHODE]
> Distinguer deux approximations. L’enveloppe lente permet d’abaisser l’ordre de l’équation spatiale. La faible conversion permet de garder les amplitudes des faisceaux incidents constantes au premier ordre en $\chi$.

### Q56

> [!INDICATION]
> Dans le carré écrit en Q55, isoler les deux produits qui oscillent à la pulsation somme. Factoriser ensuite la phase du mode libre 3.

#### Solution

Dans le carré complexe de l’énoncé, le terme à la pulsation somme est $2A_1A_2 e^{i(\phi_1+\phi_2)}$. En projetant Q55 sur cette pulsation, en négligeant $A_3''$ et en posant $\Delta k=k_1+k_2-k_3$, on obtient

$$-2ik_3A_3'=-\frac{2\chi\omega_3^2}{c^2}A_1A_2e^{-i\Delta kx}.$$

Il en résulte l’équation demandée

$$\boxed{A_3'=-\frac{i\chi\omega_3^2}{k_3c^2}A_1A_2e^{-i\Delta k x}.}$$

L’égalité des pulsations $\omega_3=\omega_1+\omega_2$ donnerait automatiquement $\Delta k=0$ dans un milieu non dispersif. **Dans le milieu dispersif, les trois indices dépendent de leurs pulsations** et les nombres d’onde ne s’additionnent généralement pas. Si $n$ est strictement croissant, les deux indices incidents sont inférieurs à $n(\omega_3)$ et $\Delta k<0$. Un indice strictement décroissant donne le signe inverse.

> [!PIEGE]
> Le facteur numérique est celui de l’équation Q56 imposée par l’énoncé. Avec des amplitudes de crête pour un champ physique pris comme partie réelle, le terme à la pulsation somme dans le carré réel s’écrit $\Re(A_1A_2e^{i(\phi_1+\phi_2)})$. Cette projection donnerait un coefficient deux fois plus petit. La suite utilise l’équation imposée.

### Q57

> [!INDICATION]
> À l’ordre considéré, sortir les amplitudes incidentes de l’intégrale. Centrer l’exponentielle sur le milieu du cristal pour faire apparaître une fonction paire.

#### Solution

On traite $A_1$ et $A_2$ comme constants. En intégrant Q56 entre $0$ et $L$, on trouve

$$\boxed{A_3(L)=-\frac{i\chi\omega_3^2}{k_3c^2}A_1A_2L\,e^{-i\Delta kL/2}\operatorname{sinc}\!\left(\frac{\Delta kL}{2}\right).}$$

La fonction $\operatorname{sinc}(u)$ désigne $\sin u/u$ et se prolonge par $1$ à l’origine. Pour $\Delta k\ne0$, l’expression équivaut à

$$A_3(L)=\frac{\chi\omega_3^2}{k_3c^2}A_1A_2\frac{e^{-i\Delta kL}-1}{\Delta k}.$$

### Q58

> [!INDICATION]
> Déduire le champ magnétique de Maxwell-Faraday pour une onde plane progressive. Calculer ensuite le flux moyen du vecteur de Poynting d’une composante.

> [!INDICATION]
> Pour le produit $A_3A_3^*$, isoler le module carré du facteur contenant $\Delta kL$, puis convertir les modules carrés des pompes en intensités.

#### Solution

On note $n_p=n(\omega_p)$. À l’ordre de l’enveloppe lente, le champ magnétique de l’onde $p$ est dirigé selon $\vec e_z$, avec une amplitude complexe $n_p A_p/c$ en phase avec le champ électrique. L’intensité est la moyenne de la composante suivant $\vec e_x$ du vecteur de Poynting. La moyenne du carré du champ réel vaut $|A_p|^2/2$, ce qui donne

$$\boxed{I_p=\frac12n_p\varepsilon_0c\,A_pA_p^*.}$$

Pour $\Delta k\ne 0$, le module carré de $e^{-i\Delta k L}-1$ vaut $2-2\cos(\Delta kL)$. Par l’identité trigonométrique donnée,

$$A_3A_3^*=\frac{4\chi^2\omega_3^4}{k_3^2c^4}|A_1|^2|A_2|^2\frac{\sin^2(\Delta kL/2)}{(\Delta k)^2}.$$

En remplaçant les modules des amplitudes incidentes par leurs intensités et en utilisant $k_3=n_3\omega_3/c$, on obtient, y compris à l’accord de phase par continuité,

$$\boxed{I_3(L)=\frac{2\chi^2\omega_3^2}{n_1n_2n_3\varepsilon_0c^3}\,I_1 I_2 L^2\operatorname{sinc}^2\!\left(\frac{\Delta k L}{2}\right).}$$

> [!METHODE]
> Le module carré transforme la croissance cohérente de l’amplitude en $L$ en une croissance de l’intensité en $L^2$. L’exponentielle de phase commune dans $A_3(L)$ disparaît du module.

### Q59

> [!INDICATION]
> Tracer le carré de la fonction sinus cardinal. Repérer la valeur à l’origine et les premiers zéros, puis comparer les largeurs et hauteurs des lobes.

#### Solution

À $L$ et préfacteur fixés, la courbe en fonction de $\Delta k$ est **paire**. Le lobe central culmine à $\Delta k=0$ et s’étend de $-2\pi/L$ à $2\pi/L$. Les lobes secondaires décroissent de part et d’autre sous une enveloppe en $1/(\Delta k)^2$.

Les zéros successifs correspondent aux valeurs suivantes, pour tout entier $m$ non nul.

$$\boxed{\Delta k=\frac{2m\pi}{L}.}$$

Repères du tracé, avec $I_{3,0}$ l’intensité obtenue pour $\Delta k=0$ au même $L$.

| $\lvert\Delta k\rvert L/(2\pi)$ | $I_3/I_{3,0}$ |
| --- | --- |
| $0$ | $1$ |
| $1/2$ | $4/\pi^2$ |
| $1$ | $0$ |
| $3/2$ | $4/(9\pi^2)$ |
| $2$ | $0$ |

La diffraction de Fraunhofer par une fente rectiligne uniforme donne une répartition analogue.

> [!METHODE]
> Dans les deux expériences, un sinus cardinal provient d’une intégration cohérente sur un intervalle fini. Le paramètre balayé mesure le déphasage par unité de longueur le long de cet intervalle.

### Q60

> [!INDICATION]
> Réécrire $L^2\operatorname{sinc}^2(\Delta kL/2)$ pour faire apparaître la dépendance entière en $L$ quand le désaccord est fixé.

#### Solution

Pour un désaccord fixé non nul, $I_3$ est proportionnelle à $\sin^2(|\Delta k|L/2)$. **Le tracé part de zéro, monte à un premier maximum, revient à zéro, puis reproduit le même motif** avec une période $2\pi/|\Delta k|$. Les maxima ont tous la même hauteur et se situent aux longueurs suivantes, pour $m$ entier naturel.

$$\boxed{L=\frac{(2m+1)\pi}{|\Delta k|}.}$$

Les minima nuls se situent à $L=2m\pi/|\Delta k|$.

| $\vert \Delta k\vert L/\pi$ | $0$ | $1$ | $2$ | $3$ | $4$ |
| --- | --- | --- | --- | --- | --- |
| $I_3/I_{3,\max}$ | $0$ | $1$ | $0$ | $1$ | $0$ |

> [!PIEGE]
> En Q59, on faisait varier le désaccord à longueur fixée, ce qui donnait des lobes décroissants. Ici le dénominateur dépend seulement du désaccord fixé et les maxima sont de même hauteur.

### Q61

> [!INDICATION]
> Utiliser d’abord la fréquence somme pour déterminer la longueur d’onde dans le vide de l’onde 3. Dans le calcul du désaccord, regrouper les contributions proportionnelles à $B$ avant d’arrondir les nombres d’onde.

> [!INDICATION]
> Majorer le facteur de phase à longueur fixée. Pour traduire la condition de faible conversion, poser $I_\mathrm{g}=\sqrt{I_1I_2}$ et exprimer le rapport $I_3/I_\mathrm{g}$.

#### Solution

Les longueurs d’onde $\lambda_p$ sont définies dans le vide. La somme des fréquences impose

$$\lambda_3^{-1}=\lambda_1^{-1}+\lambda_2^{-1}.$$

On obtient $\lambda_3=495\ \mathrm{nm}$ à trois chiffres significatifs. Les nombres d’onde dans le matériau sont calculés par

$$k_p=\frac{2\pi}{\lambda_p}\left(B+\frac{C}{\lambda_p^2}\right).$$

| Onde $p$ | $n_p-B$ | $k_p$ en $\mathrm{m^{-1}}$ |
| --- | --- | --- |
| 1 | $2{,}96\times10^{-3}$ | $7{,}26\times10^6$ |
| 2 | $7{,}81\times10^{-3}$ | $1{,}18\times10^7$ |
| 3 | $2{,}04\times10^{-2}$ | $1{,}93\times10^7$ |

Les termes proportionnels à $B$ s’annulent exactement dans la différence. On calcule donc, avec les valeurs de $n_p-B$ du tableau et les longueurs d’onde avant arrondi,

$$\Delta k=2\pi\left(\frac{n_1-B}{\lambda_1}+\frac{n_2-B}{\lambda_2}-\frac{n_3-B}{\lambda_3}\right).$$

$$\boxed{\Delta k=-1{,}83\times10^5\ \mathrm{m^{-1}}.}$$

À longueur fixée, le rapport est majoré par sa valeur à l’accord de phase. Avec $L=1{,}00\ \mathrm{mm}$ et le préfacteur des données, cette borne vaut

$$M_0=\frac{2\chi^2\omega_3^2 L^2}{n_1n_2n_3\varepsilon_0c^3}.$$

$$\boxed{M_0=1{,}72\times10^{-12}\ \mathrm{m^2\,W^{-1}}.}$$

Les faisceaux spécifiés sont désaccordés. L’inégalité $\sin^2(\Delta kL/2)\le1$ donne la borne d’enveloppe suivante.

$$M_{\text{dés}}=\frac{8\chi^2\omega_3^2}{n_1n_2n_3\varepsilon_0c^3(\Delta k)^2}.$$

$$M_{\text{dés}}=2{,}06\times10^{-16}\ \mathrm{m^2\,W^{-1}}.$$

À cette longueur, la valeur nominale du rapport obtenue en gardant les nombres d’onde non arrondis issus du tableau des indices est $4{,}39\times10^{-17}\ \mathrm{m^2\,W^{-1}}$. Elle est sensible à la précision de $\Delta kL$, dont la demi-valeur absolue est voisine de $91{,}6$.

On pose $I_\mathrm{g}=\sqrt{I_1I_2}$ et $F=I_3/(I_1I_2)$. Le critère demandé s’écrit $F I_\mathrm{g}\ll1$. En notant $M$ l’une des deux bornes, on a $I_3/I_\mathrm{g}\le M I_\mathrm{g}$. Une condition suffisante est donc $I_\mathrm{g}\ll 1/M$. Même à l’accord, elle est satisfaite pour

$$\boxed{\sqrt{I_1I_2}\ll 5{,}80\times10^{11}\ \mathrm{W\,m^{-2}}.}$$

Avec le désaccord imposé, l’inverse de la borne d’enveloppe atteint $4{,}86\times10^{15}\ \mathrm{W\,m^{-2}}$. Le désaccord rend la conversion particulièrement faible. Pour des faisceaux d’intensités très différentes, vérifier aussi $I_3\ll\min(I_1,I_2)$ si l’on veut garantir la faible conversion par rapport à chacun des deux faisceaux.

> [!METHODE]
> Pour une différence de grands nombres proches, annuler symboliquement la contribution commune avant l’application numérique. Une incertitude modeste sur le désaccord peut déplacer fortement la position dans un lobe d’intensité.

### 3.2 — Interactions résonantes à trois ondes des vagues

### Q62

> [!INDICATION]
> Construire la somme vectorielle avec la règle du parallélogramme. Puis chercher le facteur commun aux expressions de la quantité de mouvement et de l’énergie données en Q37 et Q38.

#### Solution

On place les vecteurs $\vec k_1=\overrightarrow{OA}$ et $\vec k_2=\overrightarrow{OC}$ à la même origine $O$ et on complète leur parallélogramme $OABC$. La diagonale $\overrightarrow{OB}$ donne $\vec k_3$. Elle se trouve entre les directions des deux ondes incidentes, plus proche de celle du vecteur de plus grande norme si les directions sont distinctes et non opposées. Les fronts de l’onde 3 sont perpendiculaires à cette diagonale.

```text
    C──────────B
   ╱        ╱ ╱
  ╱      ╱   ╱
 ╱   ╱      ╱
O──────────A
```

Posons $\mathcal A_p=\rho c_{\varphi,p}a_p^2/2$, l’action moyenne de l’onde $p$ par unité de surface. Les résultats de Q37 et Q38 donnent

$$\langle\vec P_p\rangle=\mathcal A_p\vec k_p.$$

$$\langle E_{m,p}\rangle=\mathcal A_p\omega_p.$$

La conservation de l’énergie et de la quantité de mouvement est donc compatible avec la perte d’une même quantité d’action par chacune des ondes 1 et 2 et le gain de cette quantité par l’onde 3. La perte totale des deux premières compense le gain de la troisième, pondérée par $\omega_p$ pour l’énergie et $\vec k_p$ pour la quantité de mouvement. Une faible viscosité permet aux ondes de rester présentes assez longtemps et sur une distance suffisante pour que le transfert résonant s’accumule.

**En optique, l’interprétation correspondante est la conversion d’un photon de chaque pompe en un photon à la fréquence somme.** Les relations de résonance expriment l’addition des énergies $\hbar\omega_p$ et celle des quantités de mouvement associées aux vecteurs d’onde $\hbar\vec k_p$.

> [!PIEGE]
> Les trois actions moyennes dépendent des amplitudes et peuvent être différentes. La comparaison avec un photon porte sur le facteur qui multiplie $\omega$ et $\vec k$, et sur les quantités échangées.

### Q63

> [!INDICATION]
> Identifier les fréquences injectées et leurs harmoniques. Pour les autres pics annotés, essayer des sommes obtenues en faisant interagir ces composantes.

#### Solution

Les pics à $15$ et $18\ \mathrm{Hz}$ correspondent aux excitations. Ceux à $30$ et $36\ \mathrm{Hz}$ sont leurs deuxièmes harmoniques. Le pic à $33\ \mathrm{Hz}$ est à $f_1+f_2$, la fréquence que la non-linéarité quadratique peut engendrer.

Les pics à $48$ et $51\ \mathrm{Hz}$ correspondent à $2f_1+f_2$ et $f_1+2f_2$. Ils peuvent provenir du mélange d’une fondamentale avec l’harmonique de l’autre onde, ou d’interactions successives.

**Le pic à $50\ \mathrm{Hz}$ est vraisemblablement un parasite électrique du secteur** capté par la chaîne de mesure.

> [!PIEGE]
> Le spectre temporel à un seul point indique les fréquences présentes. Pour vérifier toute la condition de résonance, il faut également des informations spatiales sur les vecteurs d’onde.

### Q64

> [!INDICATION]
> Comparer le terme gravitaire et le terme capillaire dans $\omega^2$. Convertir le seuil en fréquence, puis inverser la loi capillaire pour les trois fréquences.

#### Solution

On pose $k_c=\sqrt{\rho g/\gamma}$. Dans le régime capillaire, la dispersion devient

$$\omega=\sqrt{\frac{\gamma}{\rho}}\,k^{3/2}.$$

Ainsi, $k\gg k_c$ se traduit dans la loi capillaire par $f\gg f_c^\mathrm{cap}$, avec

$$f_c^\mathrm{cap}=\frac{1}{2\pi}\sqrt{\frac{\gamma}{\rho}}\, k_c^{3/2}.$$

$$\boxed{f_c^\mathrm{cap}=9{,}58\ \mathrm{Hz}.}$$

C’est une échelle de fréquence. Au point exact où les deux contributions sont égales dans la loi complète, la fréquence vaut $\sqrt{2}f_c^\mathrm{cap}$, soit $13{,}5\ \mathrm{Hz}$. Les nombres d’onde capillaires se calculent par

$$k_p=\left(\frac{\rho}{\gamma}(2\pi f_p)^2\right)^{1/3}.$$

Pour les fréquences du tracé demandé à la Q65, on obtient

| $f_p$ en $\mathrm{Hz}$ | $60$ | $70$ | $130$ |
| --- | --- | --- | --- |
| $k_p$ en $\mathrm{m^{-1}}$ | $1{,}25\times10^3$ | $1{,}39\times10^3$ | $2{,}10\times10^3$ |

Appliquée formellement aux fréquences $15$, $18$ et $33\ \mathrm{Hz}$ de la figure 9, la même formule donne respectivement $498$, $562$ et $842\ \mathrm{m^{-1}}$. Pour ces fréquences plus proches du seuil, la dispersion complète est préférable.

> [!METHODE]
> Le rapport du terme gravitaire au terme capillaire vaut $(k_c/k)^2$. Il permet d’évaluer l’approximation pour chaque onde du triplet, surtout pour celle de plus faible nombre d’onde.

### Q65

> [!INDICATION]
> Fixer arbitrairement la direction de $\vec k_1$. Construire deux cercles qui imposent à la fois la longueur de $\vec k_2$ et celle de la résultante.

#### Solution

Dans le plan $(k_x,k_y)$, on fixe $O$ à l’origine et on place $A=(k_1,0)$. L’extrémité $B$ de la résultante est sur le cercle de centre $O$ et de rayon $k_3$.

Pour que $\overrightarrow{AB}$ représente $\vec k_2$, le point $B$ doit aussi appartenir au cercle de centre $A$ et de rayon $k_2$.

Le triangle ci-dessous représente la construction pour l’intersection supérieure, avec les flèches orientées de $O$ vers $A$, de $A$ vers $B$ et de $O$ vers $B$.

```text
 k_y
  ↑                            B
  │                       ╱   ╱
  │                  k₃ ╱   ╱ k₂
  │                   ╱   ╱
  O───────── k₁ ────────A──────────→ k_x
```

Les fréquences fixent les trois rayons par la dispersion. Avec les valeurs de Q64, on a $|k_1-k_2|<k_3<k_1+k_2$. **Les deux intersections symétriques correspondent au même angle non orienté** entre $\overrightarrow{OA}$ et $\overrightarrow{AB}$. Sur le dessin, l’angle $\alpha$ est mesuré depuis la direction $+k_x$ jusqu’à la flèche $A\to B$.

> [!PIEGE]
> L’angle $\alpha$ est celui des deux vecteurs placés à la même origine. Dans le triangle $OAB$ dessiné bout à bout, l’angle intérieur au sommet $A$ est son supplémentaire.

### Q66

> [!INDICATION]
> Élever la norme de la somme vectorielle au carré. Pour l’application numérique, garder les nombres d’onde avant arrondi.

#### Solution

En développant le carré de la norme de $\vec k_1+\vec k_2$, on trouve

$$\boxed{\cos\alpha=\frac{k_3^2-k_1^2-k_2^2}{2k_1k_2}.}$$

La loi capillaire donne $\cos\alpha=0{,}260$ pour les fréquences de Q65, soit

$$\boxed{\alpha=75{,}0^\circ.}$$

### Q67

> [!INDICATION]
> Reprendre la dispersion en eau profonde sans le terme capillaire. Vérifier que le plus grand des nombres d’onde obtenus est bien inférieur au seuil de Q64.

#### Solution

Dans la limite gravitaire, $\omega^2=gk$. On utilise donc

$$k_p=\frac{(2\pi f_p)^2}{g}.$$

| $f_p$ en $\mathrm{Hz}$ | $1$ | $2$ | $3$ |
| --- | --- | --- | --- |
| $k_p$ en $\mathrm{m^{-1}}$ | $4{,}02$ | $16{,}1$ | $36{,}2$ |

Le plus grand nombre d’onde est inférieur d’environ un facteur dix à $k_c=369\ \mathrm{m^{-1}}$. Le terme capillaire est donc faible pour ce triplet.

### Q68

> [!INDICATION]
> Reprendre les deux cercles de Q65. Comparer la plus grande distance à $O$ des points du cercle de centre $A$ au rayon que doit avoir la résultante.

#### Solution

Dans le plan $(k_x,k_y)$, on place à nouveau $A=(k_1,0)$.

Le point $D$ du cercle de centre $A$ et de rayon $k_2$ le plus éloigné de $O$ est sur le demi-axe $k_x$ positif.

Sa distance à $O$ vaut

$$k_1+k_2\simeq20{,}1\ \mathrm{m^{-1}}.$$

Le point $C$ du cercle de rayon $k_3$ sur ce demi-axe est plus à droite.

```text
  O────A────────────────D───────────────C─────→ k_x
       k₁               k₁ + k₂         k₃
```

Le cercle de centre $A$ est donc entièrement à l’intérieur du cercle de centre $O$. **Il n’y a aucun point d’intersection**, donc aucune configuration satisfaisant la condition vectorielle. En régime gravitaire, $k$ est proportionnel à $f^2$, ce qui explique que $k_3$ dépasse la somme $k_1+k_2$ lorsque les fréquences s’ajoutent.

### Q69

> [!INDICATION]
> Appliquer d’abord la condition d’intersection des cercles. Exploiter la monotonie de la loi de dispersion pour traiter la condition sur la distance minimale.

> [!INDICATION]
> Exprimer la condition de fréquence somme à l’aide des $k_p^\beta$, puis diviser par $(k_1+k_2)^\beta$. Comparer les puissances de nombres de l’intervalle $]0,1[$.

#### Solution

La résonance temporelle équivaut à

$$k_3^\beta=k_1^\beta+k_2^\beta.$$

Pour $k_1$ et $k_2$ strictement positifs et $\beta>0$, on a $k_3>\max(k_1,k_2)$. L’inégalité $k_3\ge|k_1-k_2|$ est donc automatique. Il reste la condition géométrique

$$\boxed{k_3\le k_1+k_2.}$$

Avec $u=k_1/(k_1+k_2)$, cette condition équivaut à

$$u^\beta+(1-u)^\beta\le 1.$$

Les deux bases sont strictement comprises entre 0 et 1. Leur puissance est inférieure à la base pour $\beta>1$, égale pour $\beta=1$ et supérieure pour $0<\beta<1$.

**Un triplet résonant est donc géométriquement possible si et seulement si $\boldsymbol{\beta\ge1}$.** Le cas $\beta=1$ impose des vecteurs colinéaires et de même sens. Le cas $\beta>1$ admet des directions non colinéaires.

Le résultat est cohérent avec les vagues capillaires ($\beta=3/2$) et gravitaires ($\beta=1/2$).

> [!METHODE]
> Le critère est cinématique. Pour observer un échange d’énergie mesurable, il faut en plus un couplage effectif et des pertes assez faibles.

## Bilan

- **Bilan d'énergie.** Définir l'état de référence, écrire la variation de chaque énergie et repérer le premier ordre non nul. Pour la goutte, conserver la correction du rayon moyen jusqu'à l'ordre deux. Pour la houle, soustraire l'énergie de l'eau au repos avant de faire l'intégrale verticale.
- **Surface libre.** Partir d'une condition sur la vraie frontière mobile. Linéariser ensuite sur la frontière au repos. Lorsque la question porte sur une moyenne d'ordre deux, vérifier si le déplacement de la frontière contribue à cet ordre.
- **Propagation sur un fond variable.** Tester séparément le régime peu profond, la petitesse de l'amplitude et la lenteur relative de variation du fond. Pour l'amplitude, conserver le flux d'énergie dans le modèle sans pertes. Pour la direction, raccorder la phase le long des lignes de niveau et tracer le rayon perpendiculairement aux crêtes.
- **Couplage quadratique.** Isoler le terme de fréquence somme et comparer sa phase spatiale à celle de l'onde engendrée. Dans le cristal, l'intégrale sur la longueur donne la courbe d'accord de phase. Sur l'eau, avec la fréquence de sortie imposée, la fermeture du triangle des vecteurs d'onde fournit le test de résonance.
- **Applications numériques.** Convertir les longueurs en mètres et distinguer fréquence et pulsation. Calculer le désaccord optique avant d'arrondir les grands nombres d'onde. À la relecture, vérifier séparément la dimension du résultat, son ordre de grandeur et les hypothèses du régime employé.
