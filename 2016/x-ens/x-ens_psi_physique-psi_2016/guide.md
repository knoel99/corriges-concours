# X-ENS PSI — Physique PSI 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Le sujet « La vie d’une étoile : un long fleuve tranquille ? » suit une étoile de la formation du nuage aux oscillations de ses couches externes. L’épreuve dure quatre heures, sans calculatrice, et compte 50 questions. On note $\mathcal R$ la constante molaire des gaz parfaits pour la distinguer du rayon $R$.

- **Q1 à Q8**. Le critère de Jeans s’obtient en linéarisant les équations d’un gaz autogravitant. Il relie la stabilité à la taille des perturbations.
- **Q9 à Q17**. Le théorème de Gauss et la statique des fluides permettent d’estimer les conditions au centre du Soleil et de discuter le modèle homogène.
- **Q18 à Q27**. Une orbite presque circulaire prépare le raisonnement énergétique sur une étoile. L’intégration de l’équilibre hydrostatique fait apparaître le théorème du viriel.
- **Q28 à Q31**. Une marche aléatoire fournit le nombre d’étapes de réémission, puis l’ordre de grandeur de la durée de transport radiatif.
- **Q32 à Q44**. La description des coquilles sert à construire un mode d’oscillation radial et à vérifier sa loi d’échelle sur une simulation et sur des observations.
- **Q45 à Q50**. Les équations de Maxwell dans un plasma donnent une fréquence de coupure. Le bilan du travail sur un cycle explique comment une couche partiellement ionisée peut alimenter une pulsation.

Les questions Q1–Q2, Q11–Q15, Q18–Q20 et Q32–Q35 mobilisent directement des résultats du cours. Pour répartir les quatre heures, garder du temps pour les comparaisons numériques de Q38–Q44 et pour Q45–Q50, qui redémarrent à partir de Maxwell. Établir d’abord les expressions littérales simplifie les calculs sans calculatrice. Les courbes se lisent sur le PDF du sujet, car l’extraction texte omet les tracés.

Chercher chaque question, puis ouvrir une indication en cas de blocage. Reprendre le calcul avant de lire la solution permet de repérer l’étape qui posait problème.

## I. Critère de Jeans pour la formation stellaire

**Rappel de cours.** Une perturbation de densité crée à la fois un gradient de pression, qui s’oppose à la compression, et un champ de gravitation, qui peut l’amplifier. Pour linéariser, on compte l’ordre des perturbations avant de simplifier les produits. L’écriture en mode de Fourier transforme ensuite les dérivées en facteurs algébriques.

### Q1

> [!INDICATION]
> Repérer le flux qui traverse la frontière d’un petit volume dans (2). Pour (4), partir de la loi usuelle reliant la pression au nombre de moles.

#### Solution

L’équation (2) traduit la **conservation locale de la masse**. La divergence du flux massique $\rho\vec v$ donne le débit massique net sortant par unité de volume. L’équation (4) est **l’équation d’état du gaz parfait** de masse molaire $\mu$, à la température imposée $T_0$. Le coefficient $v_s^2$ est la dérivée isotherme de $P$ par rapport à $\rho$.

### Q2

> [!INDICATION]
> Raisonner sur un kilogramme de mélange. Convertir séparément les deux masses en nombres de moles avant de former la masse molaire du mélange.

#### Solution

Dans une masse $m$, les quantités de matière des constituants valent $Xm/\mu_1$ et $Ym/\mu_{\rm He}$. La masse molaire du mélange est $m$ divisé par la somme. Pour le nuage, $\mu_1=2\mu_{\rm H}$, tandis que le modèle atomique de l’étoile donne $\mu_1=\mu_{\rm H}$.

$$\mu=\left(\frac{X}{2\mu_{\rm H}}+\frac{Y}{\mu_{\rm He}}\right)^{-1}$$

$$\mu_\odot=\left(\frac{X}{\mu_{\rm H}}+\frac{Y}{\mu_{\rm He}}\right)^{-1}$$

On trouve **$\mu\simeq 2{,}31\ \mathrm{g\,mol^{-1}}$** dans le nuage et **$\mu_\odot\simeq 1{,}25\ \mathrm{g\,mol^{-1}}$** dans l’étoile. La dissociation du dihydrogène augmente le nombre de particules à masse fixée et réduit la masse molaire moyenne.

> [!PIEGE]
> Les fractions $X$ et $Y$ portent sur la masse. Une moyenne arithmétique des masses molaires conviendrait à des fractions molaires. Ici chaque contribution au nombre de moles est inversement proportionnelle à la masse molaire du constituant.

### Q3

> [!INDICATION]
> Insérer les décompositions dans les équations, puis séparer l’ordre zéro et l’ordre un. Déterminer l’ordre du terme convectif et celui de la correction au flux massique.

#### Solution

Le fond homogène est pris comme état de référence. Dans la prescription de Jeans, on conserve le champ gravitationnel créé par les fluctuations. Un milieu homogène infini au repos ne satisfait pas simultanément les équations d’Euler et de Poisson au niveau du fond, puisque $P_0$ uniforme imposerait un champ nul.

Le terme convectif est d’ordre deux. Le gradient de pression au premier ordre vient de $P_1$, donc son produit par la perturbation de $1/\rho$ est d’ordre deux. Dans le flux de masse, seul $\rho_0\vec v_1$ est du premier ordre. L’équation de Poisson et l’équation d’état sont linéaires.

$$\frac{\partial\vec v_1}{\partial t}=-\frac{1}{\rho_0}\nabla P_1-\nabla\Phi_1$$

$$\frac{\partial\rho_1}{\partial t}+\rho_0\nabla\cdot\vec v_1=0$$

$$\Delta\Phi_1=4\pi G\rho_1$$

$$P_1=v_s^2\rho_1$$

À l’ordre zéro, Euler exige $\nabla\Phi_0=\vec 0$. Poisson demanderait en même temps $\Delta\Phi_0=4\pi G\rho_0$. Dans le modèle de perturbations, Poisson est appliquée à l’excès de masse volumique $\rho-\rho_0$. Un nuage de taille finie demanderait aussi de tenir compte de l’équilibre du fond.

### Q4

> [!INDICATION]
> Regarder la direction des gradients et projeter Euler perpendiculairement à $Ox$. Distinguer une perturbation évoluant dans le temps d’une perturbation stationnaire.

#### Solution

Les gradients de $P_1$ et de $\Phi_1$ sont selon $\vec e_x$, puisque les grandeurs ne dépendent spatialement que de $x$. La composante transverse de l’équation d’Euler impose $j\omega\widehat{\vec v}_{\perp}=\vec 0$. Pour un mode de pulsation non nulle, on obtient

$$\boxed{\vec v_1(x,t)=\hat v\,\mathrm e^{j(\omega t-kx)}\vec e_x}$$

Le mode de compression est **longitudinal**. Les composantes transverses éventuelles sont stationnaires et découplées.

### Q5

> [!INDICATION]
> Appliquer les opérateurs de dérivation au facteur exponentiel commun. Pour le laplacien, appliquer deux fois la dérivée selon $x$.

#### Solution

Sur le facteur exponentiel, les opérateurs $\partial_t$ et $\partial_x$ agissent respectivement comme $j\omega$ et $-jk$. Pour les amplitudes complexes, le système devient

$$j\omega\hat v=jk\left(\frac{\hat P}{\rho_0}+\hat\Phi\right)$$

$$j\omega\hat\rho=jk\rho_0\hat v$$

$$-k^2\hat\Phi=4\pi G\hat\rho$$

$$\hat P=v_s^2\hat\rho$$

### Q6

> [!INDICATION]
> Utiliser la continuité pour éliminer la vitesse. Remplacer ensuite la pression et le potentiel par leurs expressions en fonction de l’amplitude de masse volumique.

#### Solution

On multiplie l’équation de masse par $\omega$, puis on y remplace $\omega\hat v$ par son expression dans l’équation d’Euler.

$$\omega^2\hat\rho=k^2\hat P+\rho_0 k^2\hat\Phi$$

En utilisant Poisson et l’équation d’état, un mode de compression non nul vérifie

$$\boxed{\omega^2=v_s^2 k^2-4\pi G\rho_0}$$

> [!METHODE]
> Éliminer les inconnues sans diviser par la pulsation. La démarche reste valable au seuil où celle-ci s’annule.

### Q7

> [!INDICATION]
> Une pulsation complexe peut donner une exponentielle temporelle. Tester les deux signes de la racine quand $\omega^2$ est négatif.

> [!INDICATION]
> Passer à la longueur d’onde et examiner la compétition entre pression et gravitation quand $|k|$ diminue.

#### Solution

Si $v_s^2k^2<4\pi G\rho_0$, on pose $s=\sqrt{4\pi G\rho_0-v_s^2k^2}$. La racine $\omega=-js$ donne une amplitude temporelle proportionnelle à $\mathrm e^{st}$. En utilisant $\lambda=2\pi/|k|$, le critère de croissance exponentielle devient

$$\boxed{\lambda>\lambda_J}$$

$$\boxed{\lambda_J=\sqrt{\frac{\pi v_s^2}{G\rho_0}}}$$

Les modes de courte longueur d’onde ont une pulsation réelle. À la longueur de Jeans, le terme de rappel s’annule et le mode critique peut contenir un terme linéaire en temps selon la dérivée temporelle initiale de la perturbation de masse volumique.

### Q8

> [!INDICATION]
> Associer à la masse disponible un volume qui dépend d’une seule longueur. Se placer au seuil pour estimer cette longueur.

> [!INDICATION]
> Calculer la vitesse du son dans le mélange moléculaire, puis remplacer la masse volumique dans la longueur caractéristique.

#### Solution

On suppose que le nuage initial a une masse de l’ordre de $M_\odot$ et qu’au seuil sa taille $L$ est comparable à $\lambda_J$. En écrivant son volume à l’ordre de grandeur $L^3$, on élimine $\rho_0$ par $\rho_0\sim M_\odot/L^3$.

$$v_s^2=\frac{\mathcal R T_0}{\mu}$$

$$\boxed{L\sim\frac{GM_\odot}{\pi v_s^2}}$$

Le carré de la vitesse du son vaut environ $3{,}6\times10^4\ \mathrm{m^2\,s^{-2}}$ et l’on trouve **$L\sim 1{,}2\times10^{15}\ \mathrm m$**. Cette taille correspond à environ $8\times10^3\ \mathrm{UA}$, soit $0{,}12$ année-lumière et environ 80 fois la taille actuelle du système solaire. Si l’on prend un nuage sphérique de diamètre $L$ et impose $L=\lambda_J$, le coefficient $1/\pi$ devient $6/\pi^2$. Le résultat reste de l’ordre de $10^{15}\ \mathrm m$.

Le remplacement dans la longueur de Jeans s’écrit au seuil

$$L^2\sim\frac{\pi v_s^2L^3}{GM_\odot}$$

L’année-lumière est le produit de $c$ par la durée de l’année, soit environ $9{,}5\times10^{15}\ \mathrm m$. Pour une sphère de volume $\pi L^3/6$, la même démarche donne une taille marginale d’environ $2{,}3\times10^{15}\ \mathrm m$, soit $0{,}24$ année-lumière. La géométrie et la masse choisies influent sur l’estimation.

## II. Équilibre hydrostatique

**Rappel de cours.** En symétrie sphérique, le flux du champ gravitationnel à travers une sphère ne dépend que de la masse qu’elle renferme. Le gradient de pression équilibre la force volumique de gravitation. La condition à la surface fixe la constante d’intégration.

### Q9

> [!INDICATION]
> Comparer les forces par unité de volume. Estimer le champ gravitationnel, le gradient de pression et la masse volumique avec les seules échelles données.

#### Solution

Le gradient caractéristique $P_C/R$ équilibre une force volumique de l’ordre de $\rho GM/R^2$. Comme $\rho$ est d’ordre $M/R^3$, avec une pression externe négligeable, on obtient

$$\boxed{P_C\sim\frac{GM^2}{R^4}}$$

Pour le Soleil, cette échelle de pression vaut **$1{,}1\times10^{15}\ \mathrm{Pa}$**.

> [!METHODE]
> Pour un ordre de grandeur hydrostatique, multiplier la masse volumique caractéristique par l’accélération de la pesanteur et par la profondeur. Le produit est homogène à une pression.

### Q10

> [!INDICATION]
> Employer l’équation d’état au centre. Dans la balance des forces, conserver la même échelle de masse volumique que dans le gaz parfait.

#### Solution

Dans la sphère homogène, $P_C=\rho\mathcal R T_C/\mu$. En reprenant la balance de Q9 sous la forme $P_C/\rho\sim GM/R$, la masse volumique s’élimine.

$$\boxed{T_C\sim\frac{\mu GM}{\mathcal R R}}$$

Pour le Soleil, la masse molaire de Q2 donne une estimation de **$3\times10^7\ \mathrm K$**.

Le facteur numérique reste indéterminé à ce stade, car le champ varie au cours de l’intégration. Q16 le calculera dans la boule homogène. L’ionisation modifierait de son côté le nombre de particules par unité de masse et donc $\mu$.

### Q11

> [!INDICATION]
> Comparer les deux lois de force pour des sources ponctuelles. Quel signe doit avoir le flux d’un champ orienté vers la source ?

#### Solution

Les forces de Coulomb et de Newton sont centrales et en $1/r^2$. Les champs obéissent à la superposition et dérivent de potentiels. La correspondance formelle est $q\mapsto m$ et $1/(4\pi\varepsilon_0)\mapsto -G$, le signe moins traduisant l’attraction des masses positives. À partir du flux électrostatique $Q_{\rm int}/\varepsilon_0$, le flux gravitationnel à travers une surface fermée $S$ orientée vers l’extérieur devient

$$\boxed{\oiint_S\vec G\cdot\mathrm d\vec S=-4\pi G M_{\rm int}}$$

### Q12

> [!INDICATION]
> Choisir une surface de Gauss concentrique à l’étoile. La symétrie permet de sortir la composante radiale de l’intégrale de flux.

#### Solution

La symétrie sphérique impose un champ radial de composante constante sur la sphère de rayon $r$. Son flux vaut $4\pi r^2 G(r)$ et sa masse intérieure vaut $m(r)$.

$$\boxed{\vec G(r)=-\frac{Gm(r)}{r^2}\vec e_r}$$

### Q13

> [!INDICATION]
> Sur deux faces opposées, les forces de pression sont opposées. Développer leur différence au premier ordre en l’épaisseur, puis ajouter le poids.

#### Solution

Sur un petit volume $\mathrm dV$, la différence des forces de pression sur les faces opposées donne, en sommant les trois directions, une résultante $-\nabla P\,\mathrm dV$. Le poids est $\rho\vec G\,\mathrm dV$. À l’équilibre leur somme est nulle, d’où

$$\boxed{\nabla P=\rho\vec G}$$

Dans la direction $x$, la résultante est la pression de la face gauche moins celle de la face droite, multipliée par leur aire. Le développement de cette différence au premier ordre donne

$$\mathrm dF_{P,x}=-\frac{\partial P}{\partial x}\,\mathrm dV$$

Les deux autres composantes s’obtiennent de la même façon.

### Q14

> [!INDICATION]
> Projeter Q13 sur le rayon orienté du centre vers l’extérieur et reprendre le champ de Q12.

#### Solution

La pression dépend seulement de $r$. La projection radiale de l’équilibre donne

$$\frac{\mathrm dP}{\mathrm dr}=\rho(r)G(r)$$

$$\boxed{\frac{\mathrm dP}{\mathrm dr}=-\frac{G\rho(r)m(r)}{r^2}}$$

La pression décroît vers la périphérie.

### Q15

> [!INDICATION]
> En l’absence de membrane, comparer la pression du milieu extérieur à l’échelle intérieure trouvée en Q9.

#### Solution

La pression est continue avec celle du milieu extérieur à la surface d’une étoile entourée d’un milieu très dilué. La pression extérieure est négligeable devant la pression intérieure, d’où **$P(R)\simeq 0$**.

### Q16

> [!INDICATION]
> Exprimer la masse intérieure à partir du volume de la boule de rayon $r$. Intégrer depuis la surface avant d’employer l’équation d’état.

#### Solution

Pour la sphère homogène, la masse intérieure est $m(r)=4\pi\rho r^3/3$. En intégrant Q14 depuis la surface, on obtient

$$P(r)=\frac{2\pi}{3}G\rho^2(R^2-r^2)$$

En remplaçant $\rho$ par $3M/(4\pi R^3)$ et en appliquant l’équation d’état au centre,

$$\boxed{P_C=\frac{3GM^2}{8\pi R^4}}$$

$$\boxed{T_C=\frac{GM\mu}{2\mathcal R R}}$$

Pour le Soleil, on trouve **$P_C\simeq 1{,}3\times10^{14}\ \mathrm{Pa}$** et **$T_C\simeq 1{,}4\times10^7\ \mathrm K$**.

Dans la sphère homogène, le champ part de zéro au centre et augmente linéairement en module jusqu’à $GM/R^2$ à la surface. L’intégration du gradient de pression revient à utiliser le module moyen $GM/(2R^2)$ sur le rayon.

### Q17

> [!INDICATION]
> Repérer le point du tracé où la pression est maximale. Les deux axes sont logarithmiques.

> [!INDICATION]
> Comparer séparément les deux grandeurs et la forme du tracé. Quel lien donnerait l’équation d’état si la densité était constante ?

#### Solution

Le centre correspond à l’extrémité de forte pression du tracé du PDF. On y lit environ $(2\text{ à }3)\times10^{16}\ \mathrm{Pa}$ et $1{,}5\times10^7\ \mathrm K$. Les températures de Q10 et Q16 sont **du bon ordre de grandeur**. La pression numérique dépasse d’environ un facteur 20 l’estimation de Q9 et d’environ un facteur 200 le résultat de Q16. La concentration de la matière dans les régions centrales augmente la pression requise pour équilibrer la gravité. De plus, à densité et composition constantes, le modèle de gaz parfait donnerait $T\propto P$, ce que la courbe numérique de température en fonction de la pression totale ne suit pas sur tout le profil.

> [!METHODE]
> Sur un graphique logarithmique, lire d’abord la décade, puis le facteur compris entre deux graduations principales. Une pente d’unité correspond à une variation des deux grandeurs par le même facteur.

## III. Une capacité thermique négative : est-ce possible ?

**Rappel de cours.** Le potentiel gravitationnel est négatif si l’on fixe son origine à l’infini. Sa relation à l’énergie cinétique orbitale prépare le théorème du viriel hydrostatique, que l’on obtient en intégrant le gradient de pression sur l’ensemble du volume.

### Q18

> [!INDICATION]
> Projeter la deuxième loi de Newton vers le centre de l’orbite, puis faire le bilan des énergies cinétique et potentielle.

#### Solution

La gravitation fournit l’accélération centripète. Avec l’origine de l’énergie potentielle à l’infini, on obtient successivement

$$\frac{mv^2}{r}=\frac{GMm}{r^2}$$

$$\boxed{v=\sqrt{\frac{GM}{r}}}$$

$$E_{\rm p}=-\frac{GMm}{r}$$

$$\boxed{E_{\rm m}=-\frac{GMm}{2r}}$$

### Q19

> [!INDICATION]
> Remplacer le carré de la vitesse dans l’énergie cinétique. Garder la même référence d’énergie potentielle qu’en Q18.

#### Solution

L’énergie cinétique vaut $GMm/(2r)$ d’après Q18. On en déduit

$$\boxed{2E_{\rm c}+E_{\rm p}=0}$$

L’énergie potentielle est négative et son module est deux fois l’énergie cinétique.

### Q20

> [!INDICATION]
> Suivre l’énergie mécanique en fonction du rayon sur la famille des orbites circulaires, puis déterminer l’effet d’une perte d’énergie.

#### Solution

La dissipation lente fait évoluer le satellite le long d’une suite d’orbites presque circulaires. D’après Q18, $E_{\rm m}$ diminue quand $r$ diminue. **Le rayon orbital diminue et la vitesse orbitale augmente**, puisque celle-ci varie comme $r^{-1/2}$.

Sur le court terme, le frottement s’oppose à la vitesse. À l’échelle de l’évolution orbitale, le satellite descend vers un rayon où la vitesse circulaire requise est plus grande. La diminution d’énergie potentielle couvre le gain cinétique et la perte d’énergie totale.

### Q21

> [!INDICATION]
> Dans un gaz parfait, quelle énergie microscopique mesure la température ? Comparer la variation de l’énergie cinétique et celle de l’énergie totale sur les orbites.

#### Solution

Sur la suite d’orbites circulaires, $E_{\rm m}=-E_{\rm c}$. Le satellite gagne en énergie cinétique en perdant de l’énergie totale. Dans un gaz de composition fixée, l’énergie cinétique microscopique croît avec la température. Cette évolution orbitale illustre ainsi **l’échauffement d’un système lié par la gravitation qui perd de l’énergie**.

### Q22

> [!INDICATION]
> Imaginer l’assemblage depuis l’infini. Prendre le potentiel de la partie déjà assemblée à l’endroit où se place la nouvelle coquille.

#### Solution

On construit l’étoile par ajout de coquilles depuis l’infini. À la distance $r$, la masse intérieure déjà assemblée crée le potentiel $-Gm(r)/r$. En multipliant ce potentiel par $\mathrm dm$, on compte une seule fois l’interaction de chaque paire de coquilles. L’autoénergie de la coquille élémentaire est du second ordre en $\mathrm dm$.

$$\boxed{E_g=-\int_0^M\frac{Gm}{r(m)}\,\mathrm dm}$$

### Q23

> [!INDICATION]
> Compter les degrés de liberté de translation. Passer de l’énergie molaire à l’énergie par unité de masse, puis employer l’équation d’état.

#### Solution

Un gaz parfait monoatomique possède trois degrés de liberté de translation. Son énergie interne molaire vaut $3\mathcal R T/2$. En utilisant l’équation d’état,

$$\boxed{u=\frac{3\mathcal R T}{2\mu}}$$

$$\boxed{u=\frac{3P}{2\rho}}$$

Aux températures stellaires, les molécules sont dissociées. Les atomes, ou les ions et électrons libres en cas d’ionisation, sont traités comme particules ponctuelles, à composition fixée dans ce modèle.

### Q24

> [!INDICATION]
> Convertir $\mathrm dm$ en volume sphérique élémentaire. Chercher dans l’intégrale la combinaison de la loi hydrostatique.

> [!INDICATION]
> Intégrer par parties avant d’utiliser la condition de surface, puis reconnaître une intégrale sur le volume.

#### Solution

Avec $\mathrm dm=4\pi r^2\rho\,\mathrm dr$, la loi hydrostatique permet de remplacer le terme de gravitation par un gradient de pression.

$$E_g=4\pi\int_0^R r^3\frac{\mathrm dP}{\mathrm dr}\,\mathrm dr$$

Une intégration par parties, avec une pression finie au centre, donne

$$E_g=4\pi R^3P(R)-3\int P\,\mathrm dV$$

Or $U=(3/2)\int P\,\mathrm dV$ d’après Q23. La pression de surface étant négligeable,

$$\boxed{E_g+2U=0}$$

On trouve **$\zeta=2$**.

Le terme de bord au centre disparaît avec $r^3$ si la pression reste finie. Pour une pression externe uniforme significative, la même intégration donnerait, en notant $V$ le volume total,

$$E_g+2U=3P(R)V$$

Le terme de droite traduit le confinement exercé par l’extérieur.

### Q25

> [!INDICATION]
> Fixer le signe du flux sortant dans un bilan d’énergie. Relier énergie totale et température avec le viriel.

#### Solution

Pour une luminosité sortante $L>0$, le bilan radiatif s’écrit

$$\frac{\mathrm dE_{\rm tot}}{\mathrm dt}=-L$$

Le viriel impose $E_{\rm tot}=-U$. Pour une masse et une masse molaire constantes, si $\langle T\rangle_m$ désigne la température moyenne pondérée par la masse,

$$\boxed{\frac{\mathrm dE_{\rm tot}}{\mathrm d\langle T\rangle_m}=-\frac{3M\mathcal R}{2\mu}}$$

**L’étoile se réchauffe en rayonnant.** Son énergie de gravitation devient plus négative. Si le profil de densité conserve approximativement sa forme au cours de l’évolution, $E_g=-\alpha GM^2/R$ avec $\alpha>0$ approximativement constant. **L’étoile se contracte** dans ce modèle.

La dérivée est prise le long d’une suite d’équilibres hydrostatiques. Elle tient compte des changements de taille et de l’énergie de gravitation. Pour une sphère homogène, l’intégrale de Q22 donne $\alpha=3/5$, ce qui permet de voir directement que l’énergie totale décroît avec la contraction.

### Q26

> [!INDICATION]
> Partir d’un excès de production nucléaire et suivre successivement l’énergie totale, la taille, la température et le taux de fusion.

#### Solution

Le bilan net est donné par $P_{\rm nucl}-L$. Si les pertes dominent, l’étoile se contracte et s’échauffe. Le taux des réactions de fusion augmente fortement avec la température centrale, ce qui élève $P_{\rm nucl}$. Si la production excède les pertes, l’énergie totale augmente, l’étoile se détend et se refroidit, ce qui réduit la production. Ces effets constituent une **rétroaction stabilisatrice** autour de l’équilibre thermique lorsque la réponse de la production domine celle des pertes.

Pour une perturbation thermique lente, on peut écrire $C_{\rm eff}\,\mathrm d\langle T\rangle_m/\mathrm dt=P_{\rm nucl}-L$. Avec $C_{\rm eff}<0$, un bilan net qui augmente avec la température ramène une anomalie chaude vers l’équilibre. Cette condition résume le signe de la rétroaction.

### Q27

> [!INDICATION]
> Former le rapport entre la quantité totale de carburant et son rythme de consommation. Reprendre l’échelle de Q10 pour comparer les températures centrales.

#### Solution

L’échelle de la température centrale varie comme $M/R$. Sur la séquence principale, le rayon augmente en général moins vite que la masse sur le domaine considéré. Les étoiles plus massives ont donc un cœur plus chaud et une production d’énergie par unité de masse plus élevée, du fait de la sensibilité des réactions à la température. À fraction de masse consommable et énergie libérée par kilogramme de combustible comparables, l’énergie disponible est proportionnelle à $M$ et le temps de consommation à $M/L$. **Quand $L/M$ augmente, la durée de combustion diminue.**

Si $q$ est l’énergie libérée par unité de masse de carburant et $f$ la fraction de masse disponible, l’estimation s’écrit

$$t_{\rm combustion}\sim\frac{fMq}{L}$$

La comparaison s’applique à des étoiles à un stade d’évolution comparable. Une loi quantitative de luminosité en fonction de la masse demanderait un modèle de structure et des réactions nucléaires.

## IV. Production et transport de l’énergie

**Rappel de cours.** Pour des déplacements indépendants, isotropes et de même longueur, le déplacement moyen est nul et sa variance augmente avec le nombre de déplacements. Le temps de transport résulte du cumul des temps de vol et d’attente.

### Q28

> [!INDICATION]
> Calculer la densité moyenne et convertir séparément les centimètres carrés et les grammes dans l’opacité massique.

#### Solution

Avec la densité moyenne $\bar\rho=3M_\odot/(4\pi R_\odot^3)$, on obtient $\bar\rho\simeq 1{,}4\times10^3\ \mathrm{kg\,m^{-3}}$. L’opacité donnée vaut $0{,}10\ \mathrm{m^2\,kg^{-1}}$ en unités SI.

$$\ell=\frac{4\pi R_\odot^3}{3\kappa M_\odot}$$

$$\boxed{\ell\simeq 7{,}2\times10^{-3}\ \mathrm m}$$

> [!METHODE]
> Une opacité massique a la dimension d’une aire divisée par une masse. Multipliée par la masse volumique, elle donne l’inverse d’une longueur. Vérifier cette dimension avant l’application numérique.

### Q29

> [!INDICATION]
> Lire deux points espacés en échelle logarithmique et déterminer l’exposant de la loi.

> [!INDICATION]
> Pour expliquer cet exposant, développer le carré de la norme de la somme des déplacements et examiner les produits croisés.

#### Solution

Sur le graphe logarithmique du PDF, on lit environ $10^4$ pas pour $R/\ell=10^2$ et $10^6$ pas pour $R/\ell=10^3$. Le nombre moyen de pas suit donc une loi de pente deux. Dans une marche de pas isotropes indépendants, les produits croisés des déplacements ont une moyenne nulle. Après $N$ pas, le déplacement quadratique moyen vaut $N\ell^2$, d’où une distance de l’ordre de $R$ après un nombre de pas de l’ordre de $(R/\ell)^2$.

Le rapport solaire $R_\odot/\ell\simeq 9{,}7\times10^{10}$ est très au-delà des points du diagramme. En extrapolant la loi,

$$\boxed{\langle N\rangle\simeq 9{,}5\times10^{21}\ \text{pas}}$$

On peut justifier le résultat au moment de la sortie. À chaque pas, conditionnellement à la trajectoire déjà connue, l’augmentation moyenne du carré de la distance au centre vaut $\ell^2$. Dans la marche arrêtée à la sortie, cet incrément intervient seulement quand un pas reste à faire. En sommant les incréments moyens, on obtient

$$\mathbb E\!\left[|\vec r_{\rm sortie}|^2\right]=\ell^2\mathbb E[N]$$

Le rayon au premier franchissement est compris entre $R$ et $R+\ell$. Son carré est proche de $R^2$ pour un grand rapport $R/\ell$. Cela justifie la loi quadratique et son coefficient dans le modèle de pas fixes.

### Q30

> [!INDICATION]
> Multiplier le temps de vol d’un pas par le nombre moyen de trajets. Comparer à un vol direct.

#### Solution

Chaque trajet libre dure $\ell/c$. Dans l’hypothèse d’une réémission instantanée, le temps moyen de transport s’écrit

$$t_{\rm vol}\simeq\frac{R_\odot^2}{c\ell}$$

$$\boxed{t_{\rm vol}\simeq 72\ \text{siècles}}$$

La traversée directe durerait environ $2{,}3\ \mathrm s$. La durée calculée concerne le transport de l’énergie à travers une succession d’absorptions et d’émissions.

Le rapport du temps de marche au temps direct est d’ordre $R_\odot/\ell$. Le chemin cumule la longueur de tous les pas, tandis que leurs directions se compensent en grande partie. L’estimation dépend de la valeur représentative de $\ell$, alors que la densité et l’opacité varient dans l’étoile.

### Q31

> [!INDICATION]
> Comparer l’attente au temps de vol pour un seul pas. Les deux durées sont répétées au même ordre de grandeur du nombre de fois.

#### Solution

Le temps de vol par pas vaut environ $2{,}4\times10^{-11}\ \mathrm s$. Le délai $\tau=10^{-9}\ \mathrm s$ est environ 42 fois plus long. Pour $N$ pas, le modèle compte $N-1$ absorptions entre le départ et la sortie. Le délai d’absorption-réémission **domine donc le temps total**.

$$t_{\rm total}\simeq\langle N\rangle\left(\tau+\frac{\ell}{c}\right)$$

$$\boxed{t_{\rm total}\simeq 3{,}1\times10^5\ \text{ans}}$$

## V. Étoiles variables : relation période–masse volumique

**Rappel de cours.** Dans une description lagrangienne, $r_0$ désigne une coquille que l’on suit. Sa masse intérieure reste fixe, tandis que son rayon et son épaisseur changent. Les amplitudes complexes décrivent le module et la phase des variations relatives.

### Q32

> [!INDICATION]
> Utiliser le nombre de degrés de liberté de translation et la relation de Mayer.

#### Solution

Pour un gaz parfait monoatomique, $C_{V,m}=3\mathcal R/2$. La relation de Mayer donne $C_{P,m}=5\mathcal R/2$.

$$\boxed{\gamma=\frac53}$$

### Q33

> [!INDICATION]
> Projeter l’équation d’Euler sur un rayon et suivre la coquille de masse intérieure fixée.

> [!INDICATION]
> Le gradient physique se calcule en position instantanée. Écrire la règle de chaîne avec le paramètre $r_0$.

#### Solution

L’équation provient de la projection radiale d’Euler appliquée à une coquille que l’on suit au cours du mouvement. Son accélération est la dérivée seconde de $r(r_0,t)$ à $r_0$ fixé. Les forces massiques sont celles du gradient de pression et de la gravitation due à la masse intérieure $m$.

$$\frac{\partial^2r}{\partial t^2}+\frac1\rho\frac{\partial P}{\partial r}=-\frac{Gm}{r^2}$$

La dérivée de pression est prise par rapport au rayon instantané. En fonction du rayon d’équilibre $r_0$,

$$\boxed{\frac{\partial P}{\partial r}=\frac{\partial P/\partial r_0}{\partial r/\partial r_0}}$$

Le dénominateur manque dans l’équation (5) imprimée. Il vaut un à l’équilibre, mais sa variation intervient dans la linéarisation qui conduit à (7).

> [!PIEGE]
> Une dérivée en temps à $r_0$ fixé suit la matière. Une dérivée spatiale en $r$ à temps fixé compare des coquilles séparées par leur distance actuelle. Garder cette distinction au premier ordre, même si les deux rayons coïncident à l’équilibre.

### Q34

> [!INDICATION]
> Dériver les deux intégrales de (6) par rapport à $r_0$. Développer séparément le carré du rayon, la masse volumique et le facteur d’épaisseur.

#### Solution

En dérivant (6) par rapport à $r_0$ à temps fixé, on exprime la conservation de la masse de chaque coquille élémentaire.

$$r^2\rho\frac{\partial r}{\partial r_0}=r_0^2\rho_0$$

Les perturbations relatives des trois facteurs sont $2\varepsilon_r$, $\varepsilon_\rho$ et $\varepsilon_r+r_0\partial_{r_0}\varepsilon_r$. Au premier ordre, leur somme est nulle.

$$\boxed{r_0\frac{\partial\varepsilon_r}{\partial r_0}+3\varepsilon_r+\varepsilon_\rho=0}$$

La masse d’une coquille mince dépend de son aire, de sa masse volumique et de son épaisseur. Le terme avec la dérivée de $\varepsilon_r$ vient de l’écart de dilatation entre deux coquilles voisines. Dans une dilatation homologue, cette dérivée s’annule et la variation relative de masse volumique vaut l’opposé de trois fois la variation relative de rayon.

### Q35

> [!INDICATION]
> Écrire l’invariant de Laplace pour la coquille et en prendre la différentielle logarithmique.

#### Solution

La loi de Laplace pour une transformation adiabatique quasistatique d’une coquille impose que $P\rho^{-\gamma}$ reste constant. Sa variation relative au premier ordre vaut $\varepsilon_P-\gamma\varepsilon_\rho$, d’où

$$\boxed{\varepsilon_P=\gamma\varepsilon_\rho}$$

Pour retrouver (7) à partir de (5) corrigée, notons $\eta=\varepsilon_r$ et $g_0=Gm/r_0^2$. Un prime désigne ici une dérivée en $r_0$. L’amplitude $\delta P$ de la perturbation de pression s’écrit

$$\delta P=-\gamma P_0(3\eta+r_0\eta')$$

L’inverse du produit $\rho\,\partial r/\partial r_0$ reçoit une variation relative de $2\eta$, d’après Q34. L’amplitude de la variation de la composante radiale de la gravitation vaut $2g_0\eta$. Avec la relation d’équilibre $P_0'=-\rho_0 g_0$, la projection radiale linéarisée devient

$$\frac{\delta P'}{\rho_0}=(\omega^2r_0+4g_0)\eta$$

En substituant la pression adiabatique,

$$\gamma P_0r_0\eta''+\gamma(4P_0+r_0P_0')\eta'+\rho_0[\omega^2r_0+(4-3\gamma)g_0]\eta=0$$

Dans la boule homogène, $g_0$ est proportionnel à $r_0$ et $P_0$ a le profil parabolique de Q16. Leur substitution et le passage à $\xi=r_0/R_0$ redonnent les coefficients de (7).

### Q36

> [!INDICATION]
> Comparer deux coquilles de rayons différents. Une amplitude relative identique donne-t-elle le même déplacement en mètres ?

#### Solution

**Toutes les coquilles se contractent et se dilatent en phase.** Le déplacement absolu est proportionnel au rayon d’équilibre. Le centre reste fixe, et chaque profil de rayons se déduit du profil d’équilibre par une même homothétie à un instant donné. Le mode n’a pas de nœud intérieur.

### Q37

> [!INDICATION]
> Insérer une amplitude relative constante et non nulle dans (7). Identifier le terme qui subsiste.

#### Solution

Pour $\varepsilon_r$ constant, les deux dérivées de (7) s’annulent. Pour un déplacement non nul et $0<\xi<1$, le terme restant impose **$A=0$**.

### Q38

> [!INDICATION]
> Isoler $\omega^2$ en utilisant le coefficient $A$. Repérer le signe qui permet une oscillation.

> [!INDICATION]
> Remplacer la masse volumique par la masse divisée par le volume pour l’application solaire.

#### Solution

On annule l’expression de $A$. Pour un mode oscillant, il faut $\gamma>4/3$.

$$\boxed{\omega_0^2=\frac{4\pi G\rho_0}{3}(3\gamma-4)}$$

Avec $\gamma=5/3$ et $\rho_0=3M_\odot/(4\pi R_\odot^3)$, la période solaire du modèle homogène s’écrit

$$T_0=2\pi\sqrt{\frac{R_\odot^3}{GM_\odot}}$$

$$\boxed{T_0\simeq 1{,}0\times10^4\ \mathrm s}$$

Cela représente environ **$2{,}8\ \mathrm h$**.

La grandeur $(G\rho_0)^{-1/2}$ est un temps caractéristique de la gravitation. Elle intervient aussi dans l’étude du nuage de Jeans. À $\gamma=4/3$, le terme de rappel du mode homologue s’annule. Pour un coefficient plus faible, le carré négatif de la pulsation indique une instabilité de ce mode.

### Q39

> [!INDICATION]
> Dans l’expression de la période, repérer le seul paramètre stellaire qui subsiste à coefficient de Laplace fixé.

#### Solution

Pour des étoiles décrites par le même $\gamma$, la période fondamentale ne dépend que de la masse volumique moyenne dans ce modèle.

$$\boxed{T_0\propto\bar\rho^{-1/2}}$$

Les étoiles de plus faible masse volumique moyenne ont des périodes plus longues.

### Q40

> [!INDICATION]
> Soustraire les expressions de $A$ pour les deux modes. Comparer d’abord les carrés des pulsations.

#### Solution

Le mode donné a $A=14$. En soustrayant la relation de Q38 de celle de ce mode, on trouve

$$\omega_1^2-\omega_0^2=\frac{28\pi G\rho_0\gamma}{3}$$

$$\frac{\omega_1}{\omega_0}=\sqrt{1+\frac{7\gamma}{3\gamma-4}}$$

Pour $\gamma=5/3$, le rapport vaut $\sqrt{38/3}$. **Ce mode oscille environ 3,6 fois plus vite que le fondamental.**

L’amplitude relative change de signe à $\xi=\sqrt{5/7}$. Les couches de part et d’autre de ce nœud oscillent en opposition de phase. La période de ce mode vaut environ $0{,}28$ fois la période fondamentale.

### Q41

> [!INDICATION]
> Sur le premier graphe, lire le rayon autour duquel l’étoile oscille avant la phase de grande amplitude. Utiliser la masse donnée.

> [!INDICATION]
> Sur le spectre, repérer le pic oscillant hors du voisinage de la fréquence nulle et convertir sa fréquence en période.

#### Solution

Dans la phase de faibles oscillations de la simulation, le rayon photosphérique vaut environ $1{,}4\times10^3 R_\odot$. Avec $M_*=21M_\odot$, le rapport des masses volumiques moyennes vaut environ $7{,}7\times10^{-9}$, d’après

$$\frac{\bar\rho_*}{\bar\rho_\odot}=\frac{M_*}{M_\odot}\left(\frac{R_\odot}{R_*}\right)^3$$

La relation de Q39 donne

$$T_*=T_{0,\odot}\sqrt{\frac{\bar\rho_\odot}{\bar\rho_*}}$$

On prévoit **$T_*\simeq 3{,}6\ \text{ans}$**. Le pic spectral autour de $0{,}26\ \mathrm{an^{-1}}$ correspond à une période d’environ $3{,}8\ \text{ans}$, compatible avec la prédiction du modèle.

La composante proche de zéro correspond à une valeur moyenne et à des variations lentes du rayon. L’accord entre les deux périodes se juge à la précision des lectures et du modèle. Le rayon varie au cours du temps et l’étoile simulée est stratifiée.

### Q42

> [!INDICATION]
> Comparer les amplitudes initiales et finales. La variation de rayon reste-t-elle petite devant le rayon moyen ?

#### Solution

La figure montre une forte croissance de l’amplitude. En fin de simulation, le rayon passe d’environ $2\,500R_\odot$ à $500R_\odot$ en quelques années. Les variations deviennent comparables au rayon moyen. Cette ampleur motive le qualificatif **cataclysmique** dans le contexte du sujet et signale la sortie du régime des petites perturbations.

L’écart entre les extrema montre que l’hypothèse linéaire $|\varepsilon_r|\ll 1$ cesse de s’appliquer à la fin de la courbe. Le qualificatif décrit ici l’ampleur du phénomène simulé. Une rupture de l’étoile ou une classification astrophysique demanderait d’autres informations.

### Q43

> [!INDICATION]
> Prendre le logarithme de la loi de Q39 et choisir deux points de la droite tracée pour calculer sa pente.

#### Solution

En prenant les logarithmes décimaux de la loi de Q39, pour des unités fixées,

$$\log_{10}\bar\rho=-2\log_{10}T_0+\mathrm{constante}$$

La droite tracée sur le diagramme de Payne passe approximativement par $(0;-2{,}2)$ et $(2;-6{,}2)$. Sa pente est donc voisine de $-2$. **La tendance est conforme à la loi d’échelle**, avec une dispersion des points autour de la droite.

### Q44

> [!INDICATION]
> La pente est indépendante des unités. Quelles unités donnent des durées plausibles sur la plage du graphe ?

> [!INDICATION]
> Choisir une abscisse simple et utiliser le modèle pour comparer les ordonnées attendues dans deux unités de masse volumique.

#### Solution

Une unité de période plausible est le **jour**, ce qui couvre sur la figure des périodes d’une fraction de jour à plusieurs centaines de jours. Pour $T_0=1\ \text{jour}$, la relation de Q38 avec $\gamma=5/3$ donne

$$\bar\rho=\frac{3\pi}{GT_0^2}$$

soit environ $19\ \mathrm{kg\,m^{-3}}$ ou $1{,}9\times10^{-2}\ \mathrm{g\,cm^{-3}}$. L’ordonnée de la droite à l’abscisse zéro est proche de $-2{,}2$, ce qui rend **le gramme par centimètre cube** plausible à l’ordre de grandeur. La pente est indépendante du choix des unités.

À un jour, l’ordonnée théorique est voisine de $+1{,}28$ en $\mathrm{kg\,m^{-3}}$ et de $-1{,}72$ en $\mathrm{g\,cm^{-3}}$. La seconde est plus proche de l’ordonnée observée. Une masse volumique exprimée en unités de masse volumique solaire donnerait une échelle voisine. La lecture reste donc un indice sur les unités.

## VI. Origine de l’oscillation, mécanisme κ

**Rappel de cours.** Le courant électronique lie les champs de Maxwell à la dynamique des charges. Il modifie la relation de dispersion et introduit un seuil de propagation. L’entretien d’une pulsation dépend ensuite du moment où la couche reçoit ou évacue l’énergie pendant un cycle.

### Q45

> [!INDICATION]
> Écrire Maxwell avec ses sources et préciser quels porteurs sont mobiles. Déterminer l’ordre des termes de la force de Lorentz.

#### Solution

Dans le plasma, $\rho_{\rm el}$ et $\vec J$ désignent la densité de charge et la densité de courant. Les équations de Maxwell en unités SI sont

$$\nabla\cdot\vec E=\frac{\rho_{\rm el}}{\varepsilon_0}$$

$$\nabla\cdot\vec B=0$$

$$\nabla\times\vec E=-\frac{\partial\vec B}{\partial t}$$

$$\nabla\times\vec B=\mu_0\vec J+\frac1{c^2}\frac{\partial\vec E}{\partial t}$$

On considère un plasma homogène, sans champ magnétique statique et sans collisions. Dans l’approximation du plasma froid, on néglige le gradient de pression électronique dans le mouvement des électrons. Le milieu est électriquement neutre au repos. Les ions, beaucoup plus lourds, sont pris fixes. Les électrons ont des vitesses perturbées non relativistes et la force magnétique liée à l’onde est du second ordre. Pour une perturbation transverse sans fluctuation de charge, $\nabla\cdot\vec E=0$.

La neutralité concerne d’abord l’état d’équilibre. La restriction à une onde transverse est un choix de mode. Le plasma admet aussi des perturbations longitudinales avec séparation locale de charge.

### Q46

> [!INDICATION]
> Prendre le rotationnel de Maxwell–Faraday, puis utiliser Maxwell–Ampère. Le caractère transverse simplifie le double rotationnel.

> [!INDICATION]
> Appliquer la deuxième loi de Newton à un électron pour obtenir la dérivée temporelle du courant.

#### Solution

L’équation du mouvement des électrons et la définition du courant donnent

$$m_e\frac{\partial\vec v_e}{\partial t}=-e\vec E$$

$$\vec J=-ne\vec v_e$$

$$\frac{\partial\vec J}{\partial t}=\frac{ne^2}{m_e}\vec E$$

En prenant le rotationnel de Maxwell–Faraday, puis en substituant Maxwell–Ampère, on obtient, puisque le champ est transverse,

$$\Delta\vec E-\frac1{c^2}\frac{\partial^2\vec E}{\partial t^2}=\mu_0\frac{\partial\vec J}{\partial t}$$

$$\boxed{\frac{\partial^2\vec E}{\partial t^2}-c^2\Delta\vec E+\omega_p^2\vec E=0}$$

On a utilisé $\omega_p^2=ne^2/(m_e\varepsilon_0)$.

Pour vérifier le signe du laplacien, on utilise

$$\nabla\times(\nabla\times\vec E)=\nabla(\nabla\cdot\vec E)-\Delta\vec E$$

Le premier terme à droite s’annule dans la branche transverse. Dans la réponse du courant électronique, la charge de l’électron intervient au carré.

### Q47

> [!INDICATION]
> Chercher une onde harmonique de pulsation imposée et examiner le signe du carré du nombre d’onde.

#### Solution

Pour une onde plane harmonique à pulsation réelle positive, l’équation de Q46 donne

$$k^2=\frac{\omega^2-\omega_p^2}{c^2}$$

**La propagation a lieu pour $\omega>\omega_p$**, avec un nombre d’onde réel non nul. Au seuil, $k=0$. En dessous, $k$ est imaginaire et le champ est évanescent avec une longueur de décroissance

$$\delta=\frac{c}{\sqrt{\omega_p^2-\omega^2}}$$

### Q48

> [!INDICATION]
> Compter les électrons libres par noyau selon l’état d’ionisation, à densité de noyaux fixée.

#### Solution

Dans la zone à hélium, l’ionisation fournit des électrons libres. À densité de noyaux fixée, passer de l’hélium simplement ionisé à l’hélium doublement ionisé multiplie $n$ par deux et $\omega_p$ par $\sqrt{2}$. En ionisation partielle, $n$ croît avec la fraction d’ions doublement ionisés. **La gamme de fréquences sous le seuil de propagation s’étend.** Les électrons libres peuvent aussi diffuser le rayonnement. Le seuil du plasma froid illustre un effet de l’ionisation sur la transmission. Une opacité radiative effective de la matière stellaire demande aussi les processus microscopiques d’absorption et de diffusion.

Pour une fraction $f$ de noyaux doublement ionisés, les autres étant simplement ionisés, on a $n=(1+f)n_{\rm He}$. Le seuil dépend ainsi de la fraction ionisée dans la couche, même à nombre de noyaux par unité de volume fixé.

### Q49

> [!INDICATION]
> Distinguer les conséquences de la dispersion sans collisions des conclusions d’un bilan énergétique pour une couche qui reçoit du rayonnement.

#### Solution

Sous le seuil, le champ décroît dans la zone opaque. Une interface idéale avec un plasma semi-infini sans collisions réfléchit le rayonnement incident, avec un champ évanescent et sans flux moyen transmis en profondeur. Dans la matière réelle, la dissipation peut absorber une partie de l’énergie. Si la couche reçoit de l’énergie de l’intérieur et que son flux sortant est réduit, elle accumule de l’énergie interne, ce qui peut élever sa température et sa pression. **Une fraction de l’énergie retenue peut servir à l’ionisation.**

Dans le modèle sans collisions, la dérivée temporelle du courant est proportionnelle au champ. En régime harmonique, le courant est donc en quadrature avec le champ électrique et la puissance moyenne $\langle\vec J\cdot\vec E\rangle$ est nulle. Dans l’étoile, la rétention d’énergie s’interprète à partir du bilan de flux et des échanges dissipatifs.

### Q50

> [!INDICATION]
> Suivre l’opacité pendant la compression et la détente. Repérer quand le flux entrant peut excéder le flux sortant.

> [!INDICATION]
> À volume donné, comparer la pression pendant les deux étapes. Tenir compte du signe de la variation de volume dans le travail.

#### Solution

Lors de la compression et du réchauffement d’une zone d’ionisation partielle, la densité d’électrons libres et l’opacité peuvent augmenter. L’évacuation du rayonnement est alors freinée. Si l’énergie retenue maintient une surpression pendant la détente, la coquille fournit plus de travail en se dilatant qu’elle n’en reçoit pendant la compression. Pendant la détente, la diminution d’opacité facilite l’évacuation de l’énergie, ce qui rétablit la possibilité d’un nouveau cycle.

$$\oint P\,\mathrm dV>0$$

Le mécanisme peut ainsi **entretenir un mode propre si l’apport compense ses pertes**, ou faire croître son amplitude si l’apport est supérieur. La proximité d’une pulsation propre favorise la réponse de l’étoile. Le déphasage et le bilan de travail déterminent la croissance.

> [!METHODE]
> Dans un diagramme pression–volume, comparer les pressions à volume égal. Si la pression pendant la détente dépasse celle de la compression, le travail moteur est l’aire entre les deux trajets. Comparer ce travail aux pertes sur le même cycle pour déterminer l’évolution de l’amplitude.

## Bilan

- **Établir une dispersion.** Linéariser par ordre, projeter selon les directions pertinentes et fixer la convention temporelle avant d’interpréter une pulsation complexe. Q3–Q7 et Q45–Q47 reprennent cette méthode pour deux milieux différents.
- **Passer du local au global.** Choisir la surface de Gauss, relier le gradient local au champ et repérer la condition de bord qui intervient dans le profil de pression et dans le viriel. Revoir Q11–Q16 et Q22–Q25 pour ces trois étapes.
- **Estimer un temps de transport.** Déterminer le nombre de pas et la durée d’un pas. Comparer ensuite les temps de vol et d’attente avant de cumuler les durées.
- **Décrire des oscillations matérielles.** Garder la masse d’une coquille fixe et distinguer son rayon d’équilibre de sa position instantanée. Confronter les lois d’échelle au graphique dans le régime de faible amplitude.
- **Distinguer fréquence propre et apport d’énergie.** La fréquence propre découle du rappel mécanique. L’entretien ou la croissance dépend du travail moteur et des pertes sur un cycle.
