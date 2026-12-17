# ENS de Lyon PC — Physique-chimie 2011 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de cinq heures suit un même phénomène, le changement de configuration sous l'effet d'une commande extérieure. La physique et la chimie se rédigent sur deux copies distinctes. La calculatrice est autorisée. Les 67 titres Q suivent l'ordre de l'énoncé, dont les repères complets figurent sous les titres. Les subdivisions d'une question conservent leurs lettres et leurs chiffres.

- **I, Q1 à Q28.** La bille d'un cerceau tournant sert à étudier la stabilité, la bifurcation, le ralentissement critique et la réponse à une force. Les deux outils de départ sont le bilan de puissance et le théorème du moment cinétique.
- **II, Q29 à Q53.** La loi de population part du décompte des micro-états à pression et température imposées. L'interaction entre voisins fait apparaître la métastabilité dans le second modèle.
- **III, Q54 à Q64.** La protection d'un phénol, les substitutions nucléophiles et la condensation des imines construisent un macrocycle. La suite relie les géométries de coordination et les diagrammes électroniques aux états de spin.
- **IV, Q65 à Q67.** La loi de Boltzmann appliquée à un oscillateur harmonique estime la contribution d'un mode vibrationnel à l'entropie de transition.

Les bilans de Q5 à Q11 et la construction de l'enthalpie libre de Q35 à Q41 fournissent les expressions à réutiliser dans les études d'équilibre. En chimie, Q56 est longue et gagne à être traitée par étapes du schéma de synthèse. Les questions de décompte (Q29, Q31, Q54, Q57 et Q60) et les débuts de la partie IV restent abordables si une étape organique bloque. Sur cinq heures, on peut réserver environ deux heures et demie à la physique, deux heures à la chimie et une demi-heure à la relecture des signes, des unités et des repères. Chercher chaque question, ouvrir une indication en cas de blocage, puis reprendre le calcul avant d'ouvrir la solution.

## Première partie — Physique

Les deux situations s'étudient à l'aide d'une grandeur scalaire dont les minima déterminent les équilibres stables. Le cerceau demande de combiner le bilan de puissance et celui du moment cinétique du système entraîné. La seconde se déduit du second principe avec des réservoirs.

## I — Transition de comportement dans un système mécanique

Le mobile a une coordonnée libre $\theta$ et l'opérateur impose la rotation du cerceau. Le potentiel effectif permet d'utiliser la méthode des petites oscillations même lorsque l'énergie mécanique galiléenne totale varie.

## I.A — Préliminaires

**Rappel de cours.** L'énergie d'un solide est la somme de l'énergie de translation de son centre de masse et de l'énergie de rotation autour de ce centre. Le moment cinétique axial se conserve pour l'ensemble choisi lorsque le moment résultant des forces extérieures sur cet axe est nul.

### Q1

**I.A..1**

> [!INDICATION]
> Distinguer la rotation propre de la sphère et le mouvement de son centre. Écrire les deux énergies avec des vitesses définies dans le même référentiel.

> [!INDICATION]
> Une sphère homogène de rayon $b$ a pour moment d'inertie $2mb^2/5$. Demander quelle hypothèse relie éventuellement sa vitesse angulaire propre à $\dot\theta$.

#### Solution

À $\Omega=0$, la vitesse du centre de la sphère vaut $a|\dot\theta|$ dans le modèle ponctuel. Le moment d'inertie propre de la sphère homogène vaut $2mb^2/5$. Si $\omega_s$ désigne sa vitesse angulaire propre, on obtient

$$\frac{E_{c,\mathrm{rot}}}{E_{c,\mathrm{trans}}}=\frac{2}{5}\left(\frac{b\omega_s}{a\dot\theta}\right)^2$$

L'approximation demande **$b\lvert\omega_s\rvert\ll a\lvert\dot\theta\rvert$** pendant le mouvement. Si $\omega_s$ est de l'ordre de $\lvert\dot\theta\rvert$, elle découle de $b\ll a$. Dans le modèle du glissement sans frottement, une sphère initialement sans rotation propre le reste.

> [!PIEGE]
> En roulement sans glissement, $b|\omega_s|=a|\dot\theta|$ au premier ordre et le rapport vaut $2/5$, même pour une très petite sphère. Le petit rayon justifie de négliger la rotation si sa vitesse angulaire ne croît pas comme $1/b$, ou si la rotation est absente dans le modèle de contact.

### Q2

**I.A..2**

> [!INDICATION]
> Chercher un critère expérimental à partir de deux maxima successifs du déplacement, ou de l'énergie perdue sur un cycle.

#### Solution

La dissipation est négligeable si **l'énergie perdue pendant une oscillation est petite devant l'énergie de l'oscillation**. Le temps d'amortissement doit donc être grand devant la période et, pour négliger la décroissance de l'amplitude sur plusieurs cycles, devant la durée d'observation.

### Q3

**I.A..3**

> [!INDICATION]
> Écrire une grandeur conservée par l'ensemble cerceau–mobile si le moteur est coupé. Repérer la grandeur géométrique qui change quand le mobile monte.

#### Solution

En l'absence de couple extérieur autour de $Oz$, le moment cinétique axial $J(\theta)\Omega$ est conservé. Lorsque la distance $|r|$ du mobile à l'axe varie, $J$ varie. **La vitesse $\Omega$ varie donc en général.**

> [!METHODE]
> Le théorème du moment cinétique s'applique à l'ensemble pour que les actions réciproques entre le cerceau et le mobile se compensent. Il s'applique à la composante axiale même si les autres composantes du moment cinétique varient.

### Q4

**I.A..4**

> [!INDICATION]
> Imaginer comment mesurer la vitesse instantanée puis corriger l'écart avec une vitesse de consigne.

#### Solution

Un **moteur asservi en vitesse**, piloté à partir d'un capteur de rotation, applique le couple nécessaire pour maintenir $\Omega$ à la consigne. Ce couple compense la variation du moment cinétique axial due au déplacement du mobile.

## I.B — Premier potentiel mécanique

**Rappel de cours.** La puissance d'un couple vaut le produit scalaire de son moment par la vitesse angulaire. Pour deux forces de contact opposées, la somme des puissances s'obtient avec la vitesse relative de leurs points d'application. Un contact sans frottement peut exercer une force non nulle tout en donnant une somme de puissances nulle.

### Q5

**I.B..1**

> [!INDICATION]
> Décomposer la vitesse du mobile en vitesse de glissement et vitesse d'entraînement. Préciser l'angle à partir duquel l'altitude est mesurée.

> [!INDICATION]
> La projection horizontale du rayon est $r$. La vitesse azimutale du mobile est celle du point du cerceau où il se trouve à cet instant.

#### Solution

La vitesse galiléenne du mobile comporte les deux composantes orthogonales $a\dot\theta\,\vec u_\theta$ et $r\Omega\,\vec u_\varphi$. Son altitude au-dessus de $O$ vaut $a(1-\cos\theta)$. À une constante près pour l'énergie du cerceau,

$$\boxed{E=\frac12 ma^2\dot\theta^2+\frac12 J(\theta)\Omega^2+mga(1-\cos\theta)}$$

Avec l'angle compté à partir de la verticale basse, $\overrightarrow{AM}$ a une projection horizontale $a\sin\theta$ et une projection verticale $-a\cos\theta$. La rotation de $\vec x_1$ produit la vitesse azimutale et la dérivation par rapport à $\theta$ produit la vitesse tangentielle. Ces contributions étant perpendiculaires, leur produit croisé ne figure pas dans la norme au carré.

### Q6

**I.B..2**

> [!INDICATION]
> Identifier la seule direction de déplacement relatif autorisé. Utiliser la condition de puissance nulle de la liaison idéale dans ce déplacement.

#### Solution

La liaison glissante sans frottement ne transmet aucune composante tangentielle selon $\vec u_\theta$. La force $\vec F_{1/2}$ appartient au **plan engendré par $\vec u_r$ et $\vec u_\varphi$**.

### Q7

**I.B..3**

> [!INDICATION]
> Pour le bilan de puissance, distinguer un couple d'entraînement, les forces conservatives et les deux forces du contact mobile–cerceau.

> [!INDICATION]
> Pour le théorème du moment cinétique, faire l'inventaire des moments projetés sur $Oz$. Examiner séparément les forces appliquées sur l'axe et celles parallèles à l'axe.

#### Solution

**a)** La vitesse de glissement est dirigée selon $\vec u_\theta$, d'où une puissance totale nulle pour les actions réciproques de contact. Le poids est déjà compté dans $E$ et le support idéal ne fournit aucune puissance. Le couple moteur fournit

$$\boxed{\frac{\mathrm dE}{\mathrm dt}=C\Omega}$$

**b)** Le support est sur l'axe et les poids sont parallèles à l'axe. Leur moment axial est nul. Les actions internes se compensent et le moment cinétique axial vaut $J\Omega$. On a donc

$$\boxed{\frac{\mathrm d(J\Omega)}{\mathrm dt}=C}$$

> [!PIEGE]
> Le travail d'une seule des deux réactions de contact peut être non nul dans le référentiel du laboratoire. C'est la somme de leurs puissances sur l'ensemble qui s'annule, car leur direction est orthogonale à la vitesse de glissement.

### Q8

**I.B..4**

> [!INDICATION]
> Multiplier l'équation du moment cinétique par la vitesse imposée et la combiner au bilan de puissance. À quel moment utilise-t-on l'uniformité de la rotation ?

#### Solution

Puisque $\Omega$ est imposée constante, la puissance $C\Omega$ peut s'écrire comme la dérivée de $J\Omega^2$. En retranchant les deux termes du bilan de puissance, on trouve

$$\boxed{\frac{\mathrm d}{\mathrm dt}\bigl(E-J\Omega^2\bigr)=0}$$

> [!METHODE]
> Quand le moteur applique le couple qui impose une vitesse, son travail est déjà décrit par le bilan. Soustraire $\Omega$ fois le moment cinétique axial permet de regrouper ce travail dans une dérivée totale.

### Q9

**I.B..5**

> [!INDICATION]
> Dans l'expression de $E-J\Omega^2$, isoler tout ce qui varie avec $\dot\theta$ à angle fixé.

#### Solution

La décomposition de $\Phi^0$ donne

$$\boxed{E_c(\dot\theta)=\frac12 ma^2\dot\theta^2}$$

$$\boxed{U(\theta)=mga(1-\cos\theta)-\frac12 J(\theta)\Omega^2}$$

> [!PIEGE]
> Le terme azimutal apparaît positivement dans l'énergie cinétique galiléenne. Après la soustraction imposée par le bilan, la contribution dépendant de $\theta$ entre avec un signe négatif dans le potentiel effectif.

### Q10

**I.B..6**

> [!INDICATION]
> Développer $J(\theta)$ et isoler la partie dont la dérivée par rapport à $\theta$ est identiquement nulle.

#### Solution

Dans $J$, le terme $I$ est indépendant de $\theta$. En ajoutant la constante $I\Omega^2/2$ au potentiel, on choisit $U(0)=0$ et l'on obtient

$$\boxed{U(\theta)=mga(1-\cos\theta)-\frac12 ma^2\Omega^2\sin^2\theta}$$

### Q11

**I.B..7**

> [!INDICATION]
> Vérifier que $a/g$ a la dimension d'un temps au carré, puis exprimer le coefficient de $\sin^2\theta$ sans dimension.

#### Solution

**a)** En divisant par $mga$ avec l'origine précédente,

$$\boxed{\Phi^\star(\dot\theta,\theta)=\frac12\left(\frac{\dot\theta}{\omega_0}\right)^2+1-\cos\theta-\frac12\lambda^2\sin^2\theta}$$

**b)** En comptant le temps en unités de $1/\omega_0$, le potentiel et l'équation du mouvement ne dépendent plus que de **la commande sans dimension $\lambda^2$**. Les paramètres $m$, $a$ et $g$ ne fixent plus que les échelles dimensionnées.

> [!METHODE]
> Avec le temps réduit $\tau=\omega_0t$, la dérivée $\mathrm d\theta/\mathrm d\tau$ remplace $\dot\theta/\omega_0$. Cette mise à l'échelle permet de comparer deux cerceaux à même valeur de $\lambda$, même si leurs périodes dimensionnées diffèrent.

## I.C — Étude des positions d'équilibre relatif

**Rappel de cours.** Pour un système conservatif à un degré de liberté, un minimum strict du potentiel est stable au sens des petites perturbations. Si la dérivée seconde s'annule, on examine le premier terme non nul du développement autour du point stationnaire.

### Q12

**I.C..1**

> [!INDICATION]
> Factoriser la dérivée de $U^\star$. Traiter séparément les zéros de chaque facteur dans l'intervalle autorisé.

> [!INDICATION]
> Examiner le signe de la dérivée seconde en chaque zéro. Au point où ce test est indécis, chercher un terme d'ordre supérieur.

#### Solution

Posons $\ell=\lambda^2$. Les positions d'équilibre annulent

$$U^{\star\prime}(\theta)=\sin\theta(1-\ell\cos\theta)$$

Le point $\theta=0$ existe pour tout $\ell$ et sa courbure vaut $1-\ell$. Pour $\ell>1$, deux points distincts vérifient

$$\boxed{\theta_\pm=\pm\arccos(1/\ell)}$$

Leur courbure est positive et vaut $\ell\sin^2\theta_\pm$. Au seuil $\ell=1$, le potentiel vaut $(1-\cos\theta)^2/2$. Son terme dominant au voisinage de zéro est $\theta^4/8$, ce qui donne encore un minimum strict.

**L'origine est stable pour $\ell\le 1$ et instable au-delà. Les deux branches non nulles sont stables pour $\ell>1$.** Le seuil est **$\lambda_c=1$**, avec une bifurcation en fourche supercritique.

Pour $\ell>1$, la dérivée du facteur $1-\ell\cos\theta$ vaut $\ell\sin\theta$. Dans le calcul de $U^{\star\prime\prime}$ sur la branche non nulle, seul le terme où ce facteur est dérivé subsiste. Au seuil, on peut aussi obtenir directement la forme quartique en remplaçant $\sin^2\theta$ par $1-\cos^2\theta$.

### Q13

**I.C..2**

> [!INDICATION]
> Dessiner le potentiel de part et d'autre de zéro en exploitant sa parité. Utiliser la condition d'équilibre pour évaluer la hauteur des puits latéraux.

#### Solution

Le potentiel est pair. Pour $\ell<1$, il a un seul puits, quadratique près de zéro. Au seuil, le fond du puits devient quartique. Pour $\ell>1$, il a deux puits symétriques de même profondeur, séparés par le maximum en zéro.

$$\boxed{U^\star(0)=0}$$

$$\boxed{U^\star(\theta_\pm)=-\frac{(\ell-1)^2}{2\ell}}$$

> [!METHODE]
> La différence entre l'ordonnée du sommet central et celle d'un minimum donne l'énergie réduite minimale à fournir à partir du repos pour atteindre le sommet. La courbure au fond et la hauteur de la barrière caractérisent deux propriétés distinctes du puits.

### Q14

**I.C..3**

> [!INDICATION]
> Placer les points de jonction des branches, puis déterminer le sens de variation des deux solutions non nulles à partir de leur cosinus.

#### Solution

En abscisse $\ell$ et en ordonnée $\theta_{\mathrm{eq}}$, les branches stables ont l'allure suivante.

| Commande | Tracé des équilibres stables |
|---|---|
| $0\le\ell\le 1$ | Segment horizontal d'ordonnée nulle |
| $\ell>1$, branche supérieure | Croît depuis zéro et tend vers $+\pi/2$ |
| $\ell>1$, branche inférieure | Décroît depuis zéro et tend vers $-\pi/2$ |

La continuation horizontale au-delà de 1 est instable et se trace en pointillé si on la représente. **La déviation apparaît continûment au seuil et le sens du déplacement peut être choisi par une perturbation arbitrairement faible.**

### Q15

**I.C..4**

> [!INDICATION]
> Le cosinus a une dérivée nulle en zéro. Développer jusqu'au premier ordre qui dépend de l'angle, puis comparer les deux puissances de petites quantités.

#### Solution

Sur les deux branches, $1-\cos\theta_{\mathrm{eq}}=1-1/\ell$. Au voisinage de 1 par valeurs supérieures, le membre de gauche est équivalent à $\theta_{\mathrm{eq}}^2/2$ et le membre de droite à $\ell-1$. Ainsi,

$$\boxed{\theta_\pm\sim\pm\sqrt{2(\lambda^2-\lambda_c^2)}}$$

> [!METHODE]
> Le signe de l'angle est fixé après extraction de la racine carrée. Les deux signes décrivent les deux états symétriques et correspondent au même écart au seuil.

### Q16

**I.C..5**

> [!INDICATION]
> Dans la définition de $C$, repérer la variable indiquée après la barre d'évaluation. La remplacer seulement après la dérivation.

#### Solution

Le terme de $E_1/(mga)$ qui dépend explicitement de $\lambda^2$ est $\lambda^2\sin^2\theta/2$. À angle fixé, puis en se plaçant à l'équilibre,

$$C(\ell)=\frac12\sin^2\theta_{\mathrm{eq}}$$

**Sur les branches stables, $C=0$ pour $\ell\le 1$. Pour $\ell>1$**, on a

$$\boxed{C(\ell)=\frac12(1-\ell^{-2})}$$

La courbe est continue. Sa pente selon $\ell$ passe de 0 à 1 au seuil, puis décroît, et $C$ tend vers $1/2$.

> [!PIEGE]
> La dérivée le long de la courbe d'équilibre contiendrait aussi la variation de l'angle avec $\ell$. La dérivée partielle demandée fournit d'abord le coefficient de $\ell$ à géométrie fixée.

## I.D — Étude du temps caractéristique du système

Le développement de l'énergie autour d'une position stable donne la raideur locale. Comparer la dépendance de cette raideur au paramètre de commande des deux côtés du seuil permet de comprendre le changement de période.

### Q17

**I.D..1**

> [!INDICATION]
> Identifier le terme quadratique dans le potentiel puis comparer l'énergie développée à celle d'un oscillateur harmonique.

> [!INDICATION]
> Pour l'équivalent en $\lambda$, factoriser la différence de carrés qui apparaît dans la courbure.

#### Solution

**a)** Pour $\lambda^2<1$, $\theta=\epsilon$ et le premier ordre non nul du potentiel est quadratique.

$$\Phi^\star=\frac{\dot\epsilon^2}{2\omega_0^2}+\frac12(1-\lambda^2)\epsilon^2+O(\epsilon^4)$$

**b)** L'oscillateur linéaire a pour pulsation $\omega_0\sqrt{1-\lambda^2}$. Il vient

$$\boxed{\frac{T}{T_0}=\frac{1}{\sqrt{1-\lambda^2}}}$$

Lorsque $\lambda$ tend vers 1 par valeurs inférieures,

$$\boxed{\frac{T}{T_0}\sim\frac{1}{\sqrt{2(1-\lambda)}}}$$

**Rappel de cours.** Pour une petite oscillation près d'un minimum, la pulsation est déterminée par la courbure du potentiel et le coefficient inertiel. Avec un potentiel réduit et la variable $\epsilon$, elle vérifie

$$\omega^2=\omega_0^2 U^{\star\prime\prime}(\theta_{\mathrm{eq}})$$

On peut le retrouver en dérivant $\Phi^\star$ par rapport au temps et en isolant l'équation du mouvement sur les intervalles où $\dot\epsilon$ est non nul, puis en prolongeant aux points de rebroussement.

### Q18

**I.D..2**

> [!INDICATION]
> Réutiliser la courbure calculée aux minima non nuls. Les termes linéaires disparaissent en développant autour de la position stationnaire.

> [!INDICATION]
> Écrire la différence $\lambda^2-\lambda^{-2}$ au voisinage de $\lambda=1$ et comparer son échelle à celle de la question précédente.

#### Solution

**a)** Pour $\lambda^2>1$, la courbure de $U^\star$ en $\theta_\pm$ vaut $\lambda^2-\lambda^{-2}$. Ainsi,

$$\Phi^\star=U^\star(\theta_\pm)+\frac{\dot\epsilon^2}{2\omega_0^2}+\frac12(\lambda^2-\lambda^{-2})\epsilon^2+O(\epsilon^3)$$

**b)** La période linéaire est donnée par

$$\boxed{\frac{T}{T_0}=\frac{1}{\sqrt{\lambda^2-\lambda^{-2}}}}$$

Comme $\lambda^2-\lambda^{-2}\sim4(\lambda-1)$ au voisinage de $1^+$,

$$\boxed{\frac{T}{T_0}\sim\frac{1}{2\sqrt{\lambda-1}}}$$

### Q19

**I.D..3**

> [!INDICATION]
> Tracer les deux morceaux en prenant $\lambda^2$ pour abscisse. Calculer les limites à l'origine, de part et d'autre du seuil et à très grande rotation.

#### Solution

Le tracé de $T/T_0$ selon $\ell$ part de 1 à $\ell=0$ et croît jusqu'à la verticale $\ell=1$. À droite de l'asymptote, il décroît depuis $+\infty$ et tend vers zéro comme $\ell^{-1/2}$. **La période linéaire diverge des deux côtés du seuil**, où la courbure et la force de rappel linéaire s'annulent.

> [!PIEGE]
> Près du seuil, l'intervalle d'amplitudes pour lequel le terme quadratique domine se resserre. Au seuil même, le potentiel quartique peut encore rappeler le mobile, et la période d'une oscillation d'amplitude finie dépend alors de cette amplitude.

## I.E — Étude de la susceptibilité mécanique du système

Le nouveau terme dans le potentiel dépend du déplacement horizontal. Observer ce qu'il fait à la symétrie des puits, puis suivre chaque solution comme une fonction du champ extérieur.

## I.E.a — Second potentiel mécanique

### Q20

**I.E.a.1**

> [!INDICATION]
> Calculer le moment axial de la force et sa puissance séparément. Pour la puissance, chercher une primitive de la projection horizontale du déplacement.

#### Solution

$\vec F$ est radiale par rapport à l'axe $Oz$ en projection horizontale. Son moment axial est nul et sa puissance vaut $Fa\cos\theta\,\dot\theta$. Le bilan d'énergie devient

$$\frac{\mathrm d}{\mathrm dt}\bigl(E-Fa\sin\theta\bigr)=C\Omega$$

Le même bilan de moment axial qu'en Q7 permet de soustraire $J\Omega^2$. Avec le choix d'origine de Q10,

$$\boxed{\Psi^0=E_c(\dot\theta)+W(\theta)}$$

$$\boxed{W(\theta)=mga(1-\cos\theta)-\frac12 ma^2\Omega^2\sin^2\theta-Fa\sin\theta}$$

L'action est mobile dans le référentiel du laboratoire. On peut néanmoins intégrer sa puissance dans le modèle car $\vec F$ reste perpendiculaire à la vitesse azimutale et que son coefficient $F$ est constant. Le seul déplacement qui travaille est la variation de $a\sin\theta$.

### Q21

**I.E.a.2**

> [!INDICATION]
> Diviser chaque terme par la même unité d'énergie. Vérifier en particulier que le rapport obtenu pour la force est celui de deux forces.

#### Solution

En divisant par $mga$, le terme de la force devient $-f\sin\theta$. Avec $\omega_0^2=g/a$,

$$\boxed{\Psi^\star=\frac12\left(\frac{\dot\theta}{\omega_0}\right)^2+1-\cos\theta-\frac12\lambda^2\sin^2\theta-f\sin\theta}$$

## I.E.b — Positions d'équilibre relatif

### Q22

**I.E.b.1**

> [!INDICATION]
> Revenir à la définition d'un équilibre relatif. Mettre la vitesse à zéro et annuler la résultante suivant la coordonnée libre.

#### Solution

La condition $W^{\star\prime}(\theta_{\mathrm{eq}})=0$ s'écrit

$$\boxed{\sin\theta_{\mathrm{eq}}(1-\lambda^2\cos\theta_{\mathrm{eq}})-f\cos\theta_{\mathrm{eq}}=0}$$

### Q23

**I.E.b.2**

> [!INDICATION]
> Faire apparaître le quotient sinus sur cosinus. Vérifier les points où le cosinus s'annule à partir de l'équation initiale.

#### Solution

Aux extrémités de l'intervalle de Q12, la dérivée de $W^\star$ est non nulle. Aux équilibres considérés, on peut diviser par $\cos\theta$. L'équation demandée est $\tan\theta=g(\theta)$, avec

$$\boxed{g(\theta)=\lambda^2\sin\theta+f}$$

### Q24

**I.E.b.3**

> [!INDICATION]
> Comparer les pentes en zéro pour $f=0$, puis voir quel graphe est translaté lorsque la force augmente.

> [!INDICATION]
> Pour identifier les minima et le maximum de $W^\star$, relier le signe de sa dérivée à l'ordre des deux courbes entre les intersections.

#### Solution

On trace $\tan\theta$ et la sinusoïde décalée $\ell\sin\theta+f$. De façon équivalente, les abscisses d'intersection sont celles du graphe $H(\theta)=\tan\theta-\ell\sin\theta$ avec l'horizontale d'ordonnée $f$.

Pour $\ell>1$, $H$ croît depuis $-\infty$ jusqu'à un maximum à angle négatif. Il décroît jusqu'à un minimum à angle positif, puis croît jusqu'à $+\infty$.

Le maximum et le minimum se situent aux angles $\mp\arccos(\ell^{-1/3})$ d'après l'annulation de $H'$. Si $f$ est compris strictement entre zéro et le maximum, les intersections sont dans l'ordre $\alpha_-<\alpha_0<0<\alpha_+$.

| Intervalle de $\theta$ | Allure de $W^\star$ |
|---|---|
| Avant $\alpha_-$ | décroît |
| De $\alpha_-$ à $\alpha_0$ | croît |
| De $\alpha_0$ à $\alpha_+$ | décroît |
| Après $\alpha_+$ | croît |

En effet, $W^{\star\prime}=\cos\theta\,(H-f)$. Les points extrêmes $\alpha_-$ et $\alpha_+$ sont des minima, séparés par le maximum $\alpha_0$. Pour tout angle positif, $W^\star(\theta)<W^\star(-\theta)$, puisque le seul terme impair est $-f\sin\theta$. **Le puits positif est le minimum global et le puits négatif est métastable.**

Pour localiser la fin du régime à trois solutions, on peut évaluer $H$ au maximum d'angle négatif, de cosinus $\ell^{-1/3}$. Pour $\ell>1$, l'ordonnée correspondante vaut

$$f_{\mathrm{lim}}=(\ell^{2/3}-1)^{3/2}$$

Quand $f$ atteint cette ordonnée, le zéro du puits négatif se confond avec celui de la barrière. Graphiquement, l'horizontale est tangente au graphe de $H$. Ce critère de fusion de deux équilibres se retrouve dans le modèle de spin avec interactions.

> [!METHODE]
> Pour départager les profondeurs, comparer la valeur à un angle négatif avec celle à son angle opposé. Cette comparaison suffit à montrer que le minimum global est à droite, même sans connaître les positions précises.

## I.E.c — Susceptibilité mécanique

**Rappel de cours.** La réponse statique à une force faible se calcule en dérivant l'équation d'équilibre. Cette opération est locale sur une branche déterminée et suppose que la dérivée de l'équation par rapport à l'angle ne s'annule pas.

### Q25

**I.E.c.1**

> [!INDICATION]
> Considérer $\alpha$ comme une fonction de $f$ à $\lambda$ fixé. Appliquer la dérivation d'une fonction composée à chacun des deux termes trigonométriques.

#### Solution

À $\lambda^2$ fixé, on dérive l'équation $\tan\alpha-\lambda^2\sin\alpha=f$ le long d'une branche régulière.

$$(\sec^2\alpha-\lambda^2\cos\alpha)\,\frac{\partial\alpha}{\partial f}=1$$

$$\boxed{K(\alpha,\lambda^2)=\frac{\cos^2\alpha}{1-\lambda^2\cos^3\alpha}}$$

On peut aussi partir de $W^{\star\prime}=0$. En dérivant à $\ell$ fixé, la dérivée explicite par rapport à $f$ vaut $-\cos\alpha$. Le coefficient qui multiplie $K$ est la courbure $W^{\star\prime\prime}(\alpha)$. Cette forme relie directement la réponse à la stabilité.

### Q26

**I.E.c.2**

> [!INDICATION]
> Traduire géométriquement la limite en regardant le graphe de l'angle d'équilibre en fonction de l'intensité de la force.

#### Solution

$\chi$ mesure **la réponse angulaire à une faible perturbation horizontale**, rapportée à la variation de $F/(mg)$. Sur une branche régulière, la variation d'équilibre est au premier ordre $\chi f$. Une grande valeur de $\chi$ traduit une faible raideur de rappel.

### Q27

**I.E.c.3**

> [!INDICATION]
> Pour chaque domaine de $\lambda^2$, reprendre la position d'équilibre que suit la branche lorsque $f$ devient petit.

> [!INDICATION]
> Si le dénominateur de $K$ tend vers zéro, développer l'équation de l'angle autour du point critique.

#### Solution

À $f\to0^+$, sur la branche stable, $\alpha$ tend vers zéro pour $\ell<1$.

Au-dessus du seuil, la branche stable globale tend vers $\theta_+$, et la branche métastable vers $\theta_-$. Les deux ont pour cosinus limite $1/\ell$.

En dessous du seuil,

$$\boxed{\chi(\ell)=\frac1{1-\ell}}$$

Au-dessus du seuil,

$$\boxed{\chi(\ell)=\frac1{\ell^2-1}}$$

Pour $\ell=1$, $\tan\alpha-\sin\alpha\sim\alpha^3/2$. L'équilibre vérifie $\alpha\sim(2f)^{1/3}$ et **$\chi(1)=+\infty$**.

> [!PIEGE]
> Pour $\ell>1$, il faut préciser quelle branche on suit. La réponse de la branche centrale instable s'obtiendrait avec $\alpha\to0$ et serait négative. Les deux minima ont une réponse locale positive, et la force positive sélectionne le puits de droite pour l'équilibre global.

### Q28

**I.E.c.4**

> [!INDICATION]
> Relever les limites et le sens de variation de chaque expression. Comparer ce graphe à celui de la période avec la courbure de $U^\star$ comme point de départ.

#### Solution

Le graphe de $\chi$ en fonction de $\ell$ monte de 1 vers l'infini en dessous du seuil. Au-dessus du seuil, il décroît depuis l'infini vers zéro, comme $\ell^{-2}$ à grande commande.

**L'asymptote verticale $\ell=1$ traduit l'annulation de la raideur au seuil.** Les divergences sont en $(1-\ell)^{-1}$ à gauche et en $[2(\ell-1)]^{-1}$ à droite.

> [!METHODE]
> La période varie comme l'inverse de la racine carrée de la courbure. La réponse statique peut diverger comme l'inverse de la courbure elle-même, si le couplage de la force à la coordonnée reste non nul au seuil.

## II — Transition de spin

On passe d'une coordonnée angulaire à une composition $x$. En solution, l'entropie de mélange tend à stabiliser des compositions intermédiaires. Les interactions du réseau modifient ensuite la courbure du potentiel de façon mesurable.

## II.A — Préliminaires

### Q29

**II.A..1**

> [!INDICATION]
> Sur le diagramme de la figure 2, compter pour chaque configuration les électrons sur le niveau haut et les orbitales doublement occupées.

> [!INDICATION]
> Pour calculer l'écart, prendre pour référence l'énergie de six électrons placés fictivement au niveau $E_B$ et ajouter les coûts des promotions et des paires.

#### Solution

Dans la figure 2, l'état BS a six électrons dans $t_{2g}$ formant trois paires. L'état HS a quatre électrons dans $t_{2g}$ et deux dans $e_g$, avec une seule paire. Avec $\Delta=E_H-E_B$, le passage à l'état HS coûte deux promotions de niveau et économise deux énergies d'appariement.

$$\boxed{\Delta E=2(\Delta-D)}$$

L'hypothèse $\Delta E>0$ revient à $\Delta>D$. Les deux états sont proches si les deux contributions se compensent presque.

### Q30

**II.A..2**

> [!INDICATION]
> Comparer le coût énergétique au poids statistique associé à chaque configuration. Quel terme augmente avec la température dans une différence d'enthalpie libre ?

#### Solution

Il faut que **l'écart énergétique puisse être compensé par l'effet de la température**. À poids statistiques comparables, les deux populations deviennent appréciables lorsque $k_BT$ est de l'ordre de $\Delta E$. Un état HS de plus grande entropie devient favorable lorsque le gain $T\Delta S$ par composé rivalise avec le surcoût enthalpique.

> [!METHODE]
> Pour le système macroscopique, la température de demi-conversion dépend du rapport entre l'écart d'enthalpie et l'écart d'entropie. Un ordre de grandeur de l'écart énergétique seul est suffisant seulement si l'on a aussi une idée des poids relatifs.

### Q31

**II.A..3**

> [!INDICATION]
> Dessiner trois cases en bas et deux cases en haut. Identifier où commence le choix entre faire une paire dans une case basse et occuper une case haute.

#### Solution

**La transition est envisageable pour quatre à sept électrons $d$.** Dans cette plage, on peut choisir entre peupler une orbitale $e_g$ et apparier un électron dans $t_{2g}$.

Jusqu'à trois électrons, on peut remplir $t_{2g}$ sans paire. À partir de huit, maximiser le spin ne permet plus d'épargner une paire par promotion supplémentaire vers $e_g$.

Pour quatre électrons, le choix apparaît dès le quatrième. Pour sept, on peut encore réduire le nombre de paires dans $t_{2g}$ en passant de une à deux occupations de $e_g$. Pour huit électrons, une occupation maximale de deux électrons célibataires est déjà accessible avec $t_{2g}$ plein et une occupation simple de chacune des deux orbitales $e_g$.

### Q32

**II.A..4**

> [!INDICATION]
> Somme des projections sur chacun des deux diagrammes d'occupation, puis pondération par les fractions BS et HS.

#### Solution

Avec les projections de spin de la figure 2, les trois paires de BS donnent un moment axial nul. En HS, cinq spins sont orientés vers le haut et un vers le bas. La moyenne par composé dans ce modèle vaut

$$\boxed{\langle m\rangle(x)=4mx}$$

> [!PIEGE]
> Le résultat direct utilise la projection représentée en figure 2. Dans une mesure réelle en champ faible, les sous-niveaux magnétiques de l'état HS peuvent être peuplés avec plusieurs projections. On étalonne alors la réponse par complexe HS dans les conditions de la mesure.

### Q33

**II.A..5**

> [!INDICATION]
> Identifier une grandeur mesurable dont la valeur est très différente pour un composé apparié et pour un composé possédant des spins non compensés.

#### Solution

Une **mesure magnétométrique** à température et champ fixés donne l'aimantation, d'où $x$ par étalonnage des réponses BS et HS. En champ faible, on peut mesurer la susceptibilité et corriger le fond BS pour déduire la fraction paramagnétique HS.

### Q34

**II.A..6**

> [!INDICATION]
> Appliquer le second principe à l'ensemble système–réservoir. Exploiter la température imposée pour exprimer le bilan d'entropie du réservoir à partir de la chaleur reçue par le système.

> [!INDICATION]
> Le travail des forces de pression s'écrit avec la pression extérieure. Éliminer la chaleur grâce au premier principe avant de regrouper les variations.

#### Solution

À $T_0$ et $P_0$ imposées, pour le seul travail de pression, la chaleur reçue par $D$ est $\mathrm dU+P_0\,\mathrm dV$. La variation d'entropie de $D_0$ est l'opposé de cette chaleur divisé par $T_0$. La croissance de l'entropie totale équivaut donc à la décroissance du potentiel

$$\boxed{\Phi^0=U+P_0V-T_0S}$$

Lorsque $D$ est en équilibre thermique et mécanique avec $D_0$, ce potentiel coïncide avec **l'enthalpie libre $G$**, à minimiser par rapport à $x$.

> [!METHODE]
> Pour une évolution dans un thermostat et un barostat, employer $T_0$ et $P_0$ dans le potentiel de départ. L'égalité avec $G$ du système utilise l'équilibre thermique et mécanique. La variation de la composition, elle, peut encore se poursuivre.

## II.B — Enthalpie libre du mélange

**Rappel de cours.** À température et pression fixées, la recherche d'équilibre minimise $G$. La formule de Boltzmann $S=k_B\ln W$ décrit le nombre de façons d'assigner des états internes à des sites, une fois précisée la composition.

### Q35

**II.B..1**

> [!INDICATION]
> Une fois les sites BS choisis, les sites HS sont déterminés. Chercher le coefficient binomial correspondant.

> [!INDICATION]
> Dans l'approximation de Stirling, remplacer $N_1$ et $N_2$ par les fractions de $N$. Les termes en $\ln N$ s'éliminent.

#### Solution

**a)** On choisit les $N_1$ sites BS parmi $N$. Le reste est en HS.

$$\boxed{W(x)=\binom{N}{(1-x)N}}$$

**b)** En appliquant Stirling à $N!$, $N_1!$ et $N_2!$,

$$\boxed{S_m(x)=-Nk_B\bigl[(1-x)\ln(1-x)+x\ln x\bigr]}$$

Aux extrémités, le facteur combinatoire vaut 1 et l'entropie de mélange est nulle, conformément au prolongement de $u\ln u$ en zéro.

Stirling donne d'abord, au premier ordre en $N$,

$$\ln W\simeq N\ln N-N_1\ln N_1-N_2\ln N_2$$

Les termes non logarithmiques disparaissent par conservation du nombre de sites. Dans le résultat, le maximum de $S_m$ est à $x=1/2$. Une composition équilibrée admet davantage d'affectations qu'une composition dominée par un seul état.

### Q36

**II.B..2**

> [!INDICATION]
> Se demander quelles entropies seraient présentes même si l'affectation des états BS et HS aux sites était fixée.

#### Solution

Sous l'hypothèse de contributions internes additives à composition fixée, on ajoute le terme de mélange aux deux contributions pondérées.

$$\boxed{S(x)=(1-x)S_1+xS_2+S_m(x)}$$

> [!PIEGE]
> La multiplicité interne d'un complexe de spin donné intervient dans $S_1$ ou $S_2$. Le terme $S_m$ compte les affectations des états aux sites. Il s'ajoute aux contributions internes.

### Q37

**II.B..3**

> [!INDICATION]
> Chercher ce qui pourrait faire dépendre l'énergie d'un complexe de l'état de spin adopté par les complexes qui l'entourent.

#### Solution

L'interpolation linéaire de $U$ correspond à **une énergie interne d'excès nulle**. Elle s'applique si les interactions intercomplexes sont négligeables, ou si leur contribution totale est déjà la moyenne pondérée des contributions dans les deux états purs.

## II.C — Premier modèle

L'équation d'équilibre donne directement la population HS. La pente au milieu, le plateau à haute température et la capacité calorifique exploitent trois propriétés différentes de cette même courbe.

### Q38

**II.C..1**

> [!INDICATION]
> Former séparément l'enthalpie par composé et l'entropie par composé. Vérifier le signe du terme provenant du mélange.

#### Solution

Dans le mélange idéal, on prend aussi le volume additif, donc l'enthalpie additive à pression fixée. En retranchant $TS$ à $H$ et en divisant par $N$,

$$\boxed{g(x)=(1-x)(h_1-Ts_1)+x(h_2-Ts_2)+k_BT\bigl[(1-x)\ln(1-x)+x\ln x\bigr]}$$

> [!METHODE]
> Contrôler les limites $x\to0$ et $x\to1$ pour retrouver les deux enthalpies libres pures. Pour $0<x<1$, le terme de mélange abaisse l'enthalpie libre, puisque ses deux logarithmes sont négatifs.

### Q39

**II.C..2**

> [!INDICATION]
> Dériver à pression et température constantes. Suivre les deux constantes qui apparaissent en dérivant les termes en $u\ln u$.

#### Solution

L'équilibre intérieur à température et pression fixées annule $g'(x)$, d'où

$$\boxed{h-Ts+k_BT\ln\frac{x}{1-x}=0}$$

### Q40

**II.C..3**

> [!INDICATION]
> Étudier la convexité sur tout l'intervalle, puis regarder le signe de la dérivée près des bords.

#### Solution

Pour $T>0$, la dérivée seconde est positive partout sur $]0,1[$.

$$g''(x)=\frac{k_BT}{x(1-x)}$$

Comme $g'$ va de $-\infty$ à $+\infty$ entre les deux extrémités, **le point stationnaire est unique et constitue le minimum global**.

### Q41

**II.C..4**

> [!INDICATION]
> Isoler le logarithme du rapport des populations, puis l'exponentier. Regrouper le taux enthalpique et le taux entropique dans l'argument de l'exponentielle.

#### Solution

En isolant le rapport $x/(1-x)$ dans Q39, on obtient

$$\boxed{x(T)=\frac{1}{1+\exp\varphi}}$$

$$\varphi=T_h\left(\frac1T-\frac1{T_{1/2}}\right)$$

$$\boxed{T_h=\frac{h}{k_B}}$$

$$\boxed{T_{1/2}=\frac{h}{s}}$$

> [!PIEGE]
> Un écart $h-Ts$ positif doit rendre $x$ inférieur à $1/2$. Ce test vérifie le signe de l'exponentielle et se contrôle aussi en faisant tendre $T$ vers zéro avec $h>0$.

### Q42

**II.C..5**

> [!INDICATION]
> Évaluer l'argument de l'exponentielle à la température introduite dans l'expression de $\varphi$.

#### Solution

À $T_{1/2}$, $h-Ts$ s'annule et $x=1/2$. **Les populations BS et HS sont égales** et les deux états purs ont la même enthalpie libre par composé.

### Q43

**II.C..6**

> [!INDICATION]
> Prendre les limites à froid et à chaud de l'argument de l'exponentielle puis déterminer le signe de sa dérivée.

> [!INDICATION]
> Examiner combien vaut $T_h/T_{1/2}$ dans le régime demandé. Ce rapport fixe la pente si l'on trace $x$ en fonction de $T/T_{1/2}$.

#### Solution

Sur le graphe de $x$ en fonction de $T$, la courbe part de zéro avec pente nulle, passe par $(T_{1/2},1/2)$ et s'aplatit vers

$$x_\infty=\frac{1}{1+e^{-s/k_B}}$$

**Pour $s/k_B\ge 10$, la montée est très marquée autour de $T_{1/2}$ et le plateau est pratiquement à 1.** La courbe reste croissante et continue.

### Q44

**II.C..7**

> [!INDICATION]
> Choisir une mesure de largeur locale autour de la demi-conversion. Une construction possible utilise une droite tangente et deux niveaux de population.

#### Solution

La pente locale provient de la dérivée de la loi de Q41.

$$x'(T_{1/2})=\frac{T_h}{4T_{1/2}^2}$$

En mesurant la largeur par les intersections de la tangente en $x=1/2$ avec les niveaux $x=0$ et $x=1$, on obtient

$$\boxed{\Delta T\simeq\frac{4T_{1/2}^2}{T_h}}$$

L'intervalle de montée est de l'ordre de $T_{1/2}^2/T_h$. Le coefficient dépend de la convention de largeur choisie.

Une autre convention prend les températures où la fraction HS atteint $p$ et $1-p$, avec $0<p<1/2$. En posant $b=\ln[(1-p)/p]$, ces seuils correspondent à $\varphi=b$ et $\varphi=-b$.

En linéarisant $1/T$ autour de $T_{1/2}$, on obtient

$$\Delta T_{p,1-p}\simeq \frac{2bT_{1/2}^2}{T_h}$$

La largeur 10–90 % a ainsi un coefficient $2\ln9$, proche de 4. L'estimation par seuils demande en outre que le plateau atteigne la population haute choisie. L'approximation locale suppose $bT_{1/2}/T_h$ petit.

### Q45

**II.C..8**

> [!INDICATION]
> La configuration majoritaire se lit en situant 300 K par rapport à la température de demi-population. Pour l'énergie, convertir d'abord la largeur en une température $T_h$.

> [!INDICATION]
> Écrire $x_\infty/(1-x_\infty)$ sans terme énergétique dépendant de $T$. Comparer l'encadrement obtenu à l'hypothèse de transition étroite.

#### Solution

**a)** À $300\ \mathrm K$, $T>T_{1/2}$, donc $x>1/2$. **HS est majoritaire.**

**b)** La largeur de tangente de Q44 donne $T_h\simeq 4T_{1/2}^2/\Delta T$, soit environ $450\ \mathrm K$.

$$\boxed{h\simeq\frac{4k_BT_{1/2}^2}{\Delta T}}$$

$$\boxed{h\simeq3{,}9\times10^{-2}\ \mathrm{eV\ par\ composé}}$$

$$\boxed{\frac{s}{k_B}\simeq\frac{4T_{1/2}}{\Delta T}}$$

$$\boxed{\frac{s}{k_B}\simeq 3}$$

**c)** L'énergie d'ionisation de l'hydrogène vaut $E_{\mathrm{ion}}=13{,}6\ \mathrm{eV}$. Le rapport $h/E_{\mathrm{ion}}$ vaut environ $2{,}9\times10^{-3}$. **Le changement de spin demande ici une énergie environ 350 fois plus faible.**

**d.1)** À haute température, $\varphi$ tend vers $-s/k_B$, d'où

$$\boxed{\frac{s}{k_B}=\ln\frac{x_\infty}{1-x_\infty}}$$

**d.2)** La fonction est croissante. L'encadrement est $\ln 4\le s/k_B\le\ln 9$, soit

$$\boxed{\frac{s}{k_B}\in[1{,}39\,;\,2{,}20]}$$

**d.3)** Le plateau confirme une entropie de quelques $k_B$ par composé, plus faible que la valeur 3 issue de la tangente. **La condition de transition étroite $s/k_B\ge10$ de Q44 est loin d'être satisfaite** et la largeur expérimentale n'est pas définie par des seuils. Si les $200\ \mathrm K$ désignent la largeur de tangente au sens strict, les deux estimations diffèrent au sein de ce modèle.

> [!METHODE]
> La mesure du plateau donne directement $s/k_B$ dans le modèle. En la combinant à $h=sT_{1/2}$, on estime ici $h$ entre $0{,}018$ et $0{,}028\ \mathrm{eV}$. Cette vérification donne l'échelle de l'incertitude liée à la largeur.
>
> Le seul décompte des projections de spin donnerait cinq états pour $S=2$ et un pour $S=0$, d'où une contribution $k_B\ln 5$ à l'écart d'entropie si ces projections sont dégénérées. Cette échelle concorde avec le plateau. D'autres degrés de liberté peuvent aussi contribuer à $s$.

### Q46

**II.C..9**

> [!INDICATION]
> La capacité calorifique est la dérivée de l'enthalpie à pression constante. Dériver aussi la composition qui pondère les enthalpies.

> [!INDICATION]
> Relier le domaine où $x$ varie rapidement à la forme de la contribution de conversion dans $c_P(T)$.

#### Solution

**a)** L'enthalpie par composé vaut $(1-x)h_1+xh_2$. À pression constante, la dérivation fait apparaître $h\,\mathrm dx/\mathrm dT$ en plus de la moyenne des deux capacités. En utilisant Q41,

$$\boxed{c_P=(1-x)c_{P1}+xc_{P2}+k_B\left(\frac{T_h}{T}\right)^2\frac{e^\varphi}{(1+e^\varphi)^2}}$$

**b)** Pour une conversion rapide, **un pic positif apparaît au voisinage de $T_{1/2}$**. Il se superpose à un fond qui monte de $c_{P1}$ à une valeur proche de $c_{P2}$. La contribution de conversion tend vers zéro loin de la transition.

Si $c_{P2}>c_{P1}$, alors $\mathrm dh/\mathrm dT=c_{P2}-c_{P1}>0$. On peut prendre $h$ approximativement constante dans l'expression de $x(T)$ sur l'intervalle étroit du pic.

**Rappel de cours.** Pour chaque état pur, $(\partial g_i/\partial T)_P=-s_i$. Par conséquent, $\mathrm d[(g_2-g_1)/T]/\mathrm dT=-h/T^2$. Ainsi, même si les deux capacités pures diffèrent, la dérivée locale de $\varphi$ s'exprime avec $T_h=h(T)/k_B$ évalué à cette température. En utilisant une valeur fixe de $T_h$ sur le pic, on suppose que la variation correspondante de $h$ est faible.

### Q47

**II.C..10**

> [!INDICATION]
> Partir de la définition de l'enthalpie. Identifier l'état dont le terme $PV$ croît le plus vite à composition pure lorsque la pression augmente.

#### Solution

**a)** L'enthalpie est la somme de l'énergie interne et du terme de pression. Avec l'écart microscopique de Q29,

$$\boxed{h=2(\Delta-D)+Pv}$$

**b)** À paramètres microscopiques et $s$ fixés, $T_{1/2}=h/s$ croît avec la pression car $v>0$. **À température fixée, une compression favorise BS**, l'état de moindre volume. Conformément au principe de Le Chatelier, le signe se lit dans le coût enthalpique $Pv$ du passage à HS.

> [!METHODE]
> Un contrôle de signe consiste à augmenter $P$ à température fixée. Le surcoût de l'état de plus grand volume augmente alors, ce qui donne le même sens de déplacement que l'expression de $T_{1/2}$.

## II.D — Second modèle

**Rappel de cours.** Un terme d'excès se mesure par rapport à la droite qui joint les valeurs dans les états purs. En traçant un potentiel à deux minima, on distingue l'égalité des profondeurs de la disparition de l'un des puits. Ces deux événements définissent des températures différentes dans la zone d'hystérésis.

### Q48

**II.D..1**

> [!INDICATION]
> Compter les voisins de chaque site, puis convertir ce nombre en nombre de paires physiques. Pour une paire mixte, énumérer les deux affectations possibles.

> [!INDICATION]
> Pour obtenir l'énergie d'excès, retrancher la droite reliant les deux énergies d'interaction dans les états purs.

#### Solution

**a)** Dans le cube simple, il y a $6N/2$ paires de voisins en négligeant les bords. Dans l'approximation d'occupations indépendantes, les probabilités des paires BS–BS, HS–HS et mixtes sont respectivement $(1-x)^2$, $x^2$ et $2x(1-x)$. D'où

$$\boxed{U_J(x)=3N\bigl[J_{11}(1-x)^2+J_{22}x^2+2J_{12}x(1-x)\bigr]}$$

**b)** Dans les états purs, $U_1=U_1^0+3NJ_{11}$ et $U_2=U_2^0+3NJ_{22}$. En retranchant l'interpolation des énergies pures à $U^0+U_J$, il reste

$$\boxed{\gamma(x)=Jx(1-x)}$$

$$\boxed{J=3(2J_{12}-J_{11}-J_{22})}$$

**c)** Les énergies de paire dépendent notamment de **la distance et de l'environnement des complexes**, donc de la concentration ou de la compacité. En solution diluée, le solvant sépare les complexes et le terme d'excès peut être faible. Dans le cristal, les voisins proches interagissent et les changements de taille lors de la conversion peuvent se transmettre par le réseau.

> [!PIEGE]
> Compter $6N$ liaisons de voisinage fait compter deux fois chaque paire. Les placer par paires non orientées laisse $3N$ interactions. En revanche, la probabilité d'un état mixte doit inclure les deux affectations, HS sur le premier site ou HS sur le second.

### Q49

**II.D..2**

> [!INDICATION]
> Déterminer la grandeur que la nouvelle hypothèse modifie dans $G=U+PV-TS$ et quelle expression de l'entropie est conservée.

#### Solution

On conserve l'entropie de mélange et l'additivité du volume du premier modèle. Le terme d'excès par composé s'ajoute à $g$.

$$\boxed{g(x)=(1-x)(h_1-Ts_1)+x(h_2-Ts_2)+k_BT\bigl[(1-x)\ln(1-x)+x\ln x\bigr]+Jx(1-x)}$$

### Q50

**II.D..3**

> [!INDICATION]
> Dériver le terme d'excès puis diviser l'équation stationnaire par une énergie par composé. Réunir les deux logarithmes du côté qui contient $T$.

#### Solution

L'annulation de $g'$ s'écrit

$$h-Ts+k_BT\ln\frac{x}{1-x}+J(1-2x)=0$$

En divisant par $h$, avec $s=k_B\ln A$, $Y=T/T_h$ et $\varepsilon=2T_J/T_h$, où $T_J=J/k_B$, on trouve

$$\boxed{Y\ln\frac{x}{A(1-x)}=\varepsilon x-\left(1+\frac{\varepsilon}{2}\right)}$$

> [!METHODE]
> Contrôler l'équation réduite en faisant tendre $J$ vers zéro. Elle doit reproduire la relation entre la population et la température obtenue pour le mélange idéal.

### Q51

**II.D..4**

> [!INDICATION]
> Interpréter le signe de la courbure de $g$ en un point stationnaire. Dans la dérivée seconde, repérer les contributions de l'entropie et de l'interaction.

#### Solution

L'équilibre doit être un minimum local de $g$. Sa courbure vaut

$$g''(x)=\frac{k_BT}{x(1-x)}-2J$$

En un point stationnaire non dégénéré, la condition de stabilité est **$g''(x)>0$**.

Une courbure négative caractérise un maximum. Si la courbure est nulle, il faut examiner les ordres supérieurs.

### Q52

**II.D..5**

> [!INDICATION]
> Dans la figure 3, placer un point sur la branche issue de basse température, puis augmenter l'abscisse. Répéter en partant de la branche haute et en diminuant l'abscisse.

> [!INDICATION]
> Pour dessiner $g$, utiliser le nombre de points stationnaires, leur nature, puis comparer les profondeurs près de la température d'échange des deux états.

#### Solution

**a)** Dans la figure 3, en chauffant depuis la branche basse, $x$ reste faible jusqu'au repli supérieur en température $Y_+\simeq 0{,}35$, puis monte brutalement sur la branche haute. En refroidissant, il suit cette branche jusqu'au repli $Y_-\simeq0{,}30$, puis retombe sur la branche basse. **Le cycle présente une hystérésis.**

**b)** Entre les replis, les branches basse et haute correspondent à deux minima locaux de $g$. La branche intermédiaire est un maximum. Si le système reste dans son puits après l'échange du minimum global, il suit un état métastable jusqu'à la disparition de ce puits à un repli.

**c)** En abscisse $x$ et en ordonnée $g$, les profils qualitatifs sont les suivants.

| Domaine de $Y$ | Profil de $g(x)$ |
|---|---|
| $Y<0{,}30$ | Un seul minimum à faible $x$ |
| $0{,}31\le Y\le0{,}34$ | Deux puits séparés par un maximum, avec un puits gauche plus profond au début et un puits droit plus profond à la fin |
| $Y>0{,}35$ | Un seul minimum à $x$ élevé |

Le basculement des profondeurs se produit à $h-Ts=0$. À cette température, $g(x)$ est symétrique autour de $x=1/2$.

**d)** La fenêtre bistable est **approximativement $0{,}30<Y<0{,}35$**, jusqu'aux limites de métastabilité données par les replis de la figure. Les compositions basse et haute, identifiables par leur réponse magnétique, peuvent **coder les deux états d'une mémoire** à température choisie dans la fenêtre.

La lecture des replis peut être contrôlée algébriquement. La disparition d'un puits demande simultanément la stationnarité et une courbure nulle. Cette dernière condition donne

$$Y=\varepsilon x(1-x)$$

En reportant cette expression dans l'équation réduite de Q50, on trouve $Y_-\simeq0{,}303$ à $x\simeq0{,}768$ et $Y_+\simeq0{,}349$ à $x\simeq0{,}288$. La température réduite de coexistence $1/\ln 20$ vaut environ $0{,}334$, à l'intérieur de la boucle.

> [!PIEGE]
> Suivre le minimum global à chaque température produirait un saut réversible à la coexistence. Le cycle dessiné suppose que les barrières ralentissent assez les conversions pour que l'état demeure dans un minimum local après l'échange des profondeurs.

### Q53

**II.D..6**

> [!INDICATION]
> Chercher où la contribution entropique à $g''$ est minimale. Comparer sa valeur à la courbure due à l'excès d'énergie.

> [!INDICATION]
> Lorsque les deux puits ont la même profondeur, exploiter la symétrie du potentiel en composition pour examiner l'équilibre central.

#### Solution

La contribution d'interaction doit suffire à vaincre la convexité due à l'entropie près de $x=1/2$. La courbure est minimale en $1/2$ et vaut

$$g''(1/2)=4k_BT-2J$$

À la température où les deux états purs sont de même enthalpie libre, $Y_*=1/\ln A$. Deux minima symétriques apparaissent à cette température si la courbure centrale est négative. La condition s'écrit

$$\boxed{\varepsilon>\frac{4}{\ln A}}$$

Pour $A=20$, le seuil correspondant vaut environ **$1{,}34$**. La valeur $1{,}7$ est suffisante et un double puits subsiste sur un intervalle de température autour de $Y_*$.

À la coexistence, la valeur limite du couplage donne une courbure centrale nulle. Le terme cubique s'annule par symétrie. En développant le terme entropique, le premier terme restant est $4k_BT(x-1/2)^4/3$, positif. Une augmentation du couplage rend le terme quadratique négatif et dédouble le minimum, de façon analogue au cerceau.

## Seconde partie — Chimie

Conserver les positions des substituants sur les cycles aromatiques tout au long du schéma de synthèse. Dans les complexes, faire séparément le bilan de charge, le nombre de donneurs et le décompte des électrons $d$.

## III — Bistabilité magnétique

Les deux complexes de fer illustrent l'influence des ligands sur la géométrie et les états électroniques. Les questions sur l'hème prolongent le même décompte avec un ligand rédox, le dioxygène.

## III.A — Le ligand bipyridine (bipy)

### Q54

**III.A..1**

> [!INDICATION]
> Partir d'un cycle de pyridine. Numéroter l'azote en premier et compter les hydrogènes qui subsistent après avoir raccordé les deux cycles.

#### Solution

La 2,2′-bipyridine comporte deux cycles de pyridine reliés par la liaison simple C2–C2′. En numérotant à partir de l'azote, un cycle s'écrit `N1=C2-C3(H)=C4(H)-C5(H)=C6(H)-N1`. Le second porte les mêmes attaches avec les indices primés. Les positions 3, 4, 5 et 6 de chaque cycle portent chacune un H. La formule est **$\mathrm{C_{10}H_8N_2}$**.

### Q55

**III.A..2**

> [!INDICATION]
> Comparer le nombre de sites donneurs de chaque ligand et le nombre de molécules qu'il faut fixer pour occuper deux positions du métal.

#### Solution

La bipy est **bidentate** par les deux doublets des azotes pyridiniques et forme un cycle chélate avec le métal. Lors d'un échange, une seule molécule de bipy remplace deux pyridines monodentates. La libération de deux molécules pour une seule fixée contribue à l'effet chélate.

> [!METHODE]
> Distinguer la force d'une liaison individuelle et l'effet chélate sur l'équilibre de complexation. Un ligand fixé par l'un de ses donneurs place déjà son second donneur à proximité du métal.

## III.B — Synthèse de ligands pour des composés à transition de spin

**Rappel de cours.** Une synthèse de Williamson associe un nucléophile oxygéné à un carbone électrophile muni d'un groupe partant. Une imine résulte de la condensation d'une amine primaire avec un carbonyle et libère une molécule d'eau. Dans une macrocyclisation, la préparation d'une géométrie favorable rapproche les extrémités qui doivent réagir.

### Q56

**III.B..1**

> [!INDICATION]
> Pour a) à f), suivre séparément l'activation du diol et le sort des deux oxygènes phénoliques. Numéroter les substituants par rapport au formyle avant de choisir le site d'attaque.

> [!INDICATION]
> Pour g) à i), attribuer d'abord les signaux échangeables et vérifier l'intégration totale. Inventorier ensuite les couples de sites du bis-phénolate susceptibles d'attaquer les deux extrémités de 3.

> [!INDICATION]
> Pour j) et k), repérer les deux paires de fonctions qui peuvent condenser. Demander ce qui rapproche ces fonctions après la première condensation et comment extraire le cation une fois le cycle fermé.

#### Solution

Pour décrire les structures de la figure 7, on note $B$ le fragment divalent `-CH2-CH2-O-CH2-CH2-O-CH2-CH2-`. Le diol de départ est donc `HO-B-OH`. Sur chacun des cycles issus de **4**, C1 porte le groupe formyle, et C2 et C3 sont les carbones porteurs des oxygènes phénoliques.

**a) Synthèse de 3**

1. **3 est le ditosylate `TsO-B-OTs`**. Pour chaque extrémité, un doublet de l'oxygène alcoolique attaque le soufre électrophile de TsCl. Le chlorure part et la triéthylamine enlève le proton sur l'oxygène, ce qui forme l'ester sulfonique.
2. La triéthylamine est **une base qui capte l'acide libéré** sous la forme $\mathrm{Et_3NH^+Cl^-}$.
3. Les deux groupes OH sont ainsi convertis en **groupes partants tosylate**, adaptés aux substitutions sur les carbones primaires du pont.

**b) Étude de la réactivité de 4**

1. **4 est le 2,3-dihydroxybenzaldéhyde.**
2. Un tautomère cétonique est `C1(H)(CHO)-C2(=O)-C3(OH)=C4(H)-C5(H)=C6(H)-C1`, avec fermeture sur le même C1. Il résulte du transfert du H de O2 sur C1 et du déplacement de la liaison double vers O2.
3. Cette forme est très minoritaire, car la forme phénolique bénéficie de **l'aromaticité du cycle**.
4. Le **pentane-2,4-dione**, $\mathrm{CH_3COCH_2COCH_3}$, fournit un exemple. Son énol $\mathrm{CH_3COCH=C(OH)CH_3}$ prédomine notamment en milieu peu polaire, par conjugaison et liaison hydrogène intramoléculaire.
5. Le phénolate est stabilisé par délocalisation de la charge sur le système $\pi$ aromatique. Dans le cyclohexanolate, la charge reste localisée sur O. Cela rend la déprotonation du phénol plus favorable et son $pK_a$ plus faible.
6. **Le proton de l'OH en C2, ortho au formyle, est le plus acide** dans le raisonnement mésomère. Son phénolate possède une forme limite portant la charge sur l'oxygène du carbonyle. Cette délocalisation vers le formyle manque pour l'OH méta en C3.

**c) Synthèse de 5**

**1.** Le bilan de la monodéprotonation est

$$\boxed{\mathbf{4}+\mathrm{NaH}\longrightarrow\mathbf{5}+\mathrm{H_2}}$$

**5 est le phénolate de sodium en C2**, avec l'OH de C3 intact.

**2–3.** Dans la séquence expérimentale, l'hydrure arrache un H à un méthyle du DMSO et libère $\mathrm H_2$. **A est le sel de sodium de l'anion dimsyle** $\mathrm{[CH_3-S(=O)-CH_2]^-}$, chargé sur le carbone déprotoné dans la représentation principale.

**4.** Le carbone basique de A capte le proton de l'OH en C2. Le doublet de la liaison O–H reste sur O2, donnant **5** et régénérant le DMSO.

**d) Synthèse de 6.** Le phénolate de **5** attaque le carbone primaire porteur du brome dans $\mathrm{CH_2{=}CH{-}CH_2Br}$ suivant un mécanisme **$\mathrm{S_N2}$**, avec départ de $\mathrm{Br^-}$. **6 est le 2-(prop-2-én-1-yloxy)-3-hydroxybenzaldéhyde**, avec l'éther allylique en C2 et l'OH libre en C3.

**e) Synthèse de 7.** Le carbonate forme le phénolate à partir de l'OH libre en C3 de **6**. Deux substitutions $\mathrm{S_N2}$ aux extrémités de **3** donnent le pont `C3-O-B-O-C3'`, les deux C2 restant protégés. Le bilan formel, avec neutralisation des deux protons par le carbonate, est

$$\boxed{\mathbf{3}+2\,\mathbf{6}+\mathrm{K_2CO_3}\longrightarrow\mathbf{7}+2\,\mathrm{KOTs}+\mathrm{CO_2}+\mathrm{H_2O}}$$

**f) Synthèse de 8.** Le palladium sur carbone **catalyse la désallylation des deux éthers en C2 et C2′**. **8** conserve le pont `C3-O-B-O-C3'` et les deux formyles en C1 et C1′, et récupère les deux OH en C2 et C2′.

**g) RMN de 8**

1. Le singulet à $10{,}81\ \mathrm{ppm}$ correspond aux **deux OH phénoliques**, déblindés par liaison hydrogène intramoléculaire avec les carbonyles ortho. L'échange H/D avec $\mathrm{D_2O}$ efface leur signal en RMN du proton.
2. Les attributions concordent avec la symétrie de **8**.

| Déplacement chimique (ppm) | Multiplicité, intégration | Attribution |
|---|---|---|
| 10,81 | s, 2 H | OH phénoliques |
| 9,94 | s, 2 H | CH des deux aldéhydes équivalents |
| 7,3–6,8 | m, 6 H | Trois H aromatiques sur chacun des deux cycles |
| 4,2 | t, 4 H | Deux $\mathrm{CH_2}$ terminaux immédiatement voisins de $\mathrm{ArO}$ |
| 3,9 | t, 4 H | Deux $\mathrm{CH_2}$ voisins des précédents, côté oxygènes internes |
| 3,77 | s, 4 H | Motif central $\mathrm{OCH_2CH_2O}$, équivalence par symétrie |

Les deux triplets correspondent au couplage avec les deux H du $\mathrm{CH_2}$ adjacent. Les quatre protons du motif central sont équivalents en déplacement chimique et leur couplage mutuel ne donne pas de dédoublement résolu.

**h) IR de 8**

1. **$3300\ \mathrm{cm^{-1}}$** correspond à l'élongation O–H phénolique et **$1650\ \mathrm{cm^{-1}}$** à l'élongation C=O des aldéhydes.
2. La conjugaison du carbonyle avec le cycle aromatique abaisse l'ordre de liaison effectif du C=O. La liaison hydrogène avec l'OH ortho l'affaiblit aussi. Il en résulte une fréquence d'élongation plus basse.

**i) Accès direct à 8**

1. Les deux équivalents de NaH permettent la formation du bis-phénolate de **4**. O3 d'un dianion attaque un carbone terminal de **3** en chassant le tosylate, puis O3 d'un second dianion substitue l'autre tosylate. La protonation finale des deux phénolates O2 rend les deux OH de **8**.
2. Les deux autres produits de double substitution intermoléculaire ont les ponts **`C2-O-B-O-C2'`** et **`C2-O-B-O-C3'`**. Après protonation, les OH libres sont respectivement en C3 et C3′ pour le premier, en C3 et C2′ pour le second. Les formyles subsistent.
3. Le passage **4** vers **6** bloque temporairement O2 par allylation, imposant la réaction de O3. Le passage **7** vers **8** libère O2 pour la suite de la synthèse et pour la coordination du fer.
4. Dans le bis-phénolate, la délocalisation vers le formyle diminue la nucléophilie de O2. Il est aussi plus encombré, entre le formyle et le substituant oxygéné de C3. Une association de $\mathrm{Na^+}$ à O2 et au carbonyle peut renforcer la préférence pour O3. **L'alkylation en C3 est donc favorisée**, même en voie directe.

**j) Synthèse du ligand macrocyclique 2**

**1.** Notons $L$ le macrocycle neutre **2**. La double condensation de **8** avec l'éthylènediamine crée deux imines. Le bilan avec le sel de baryum est

$$\boxed{\mathbf{8}+\mathrm{H_2NCH_2CH_2NH_2}+\mathrm{Ba(ClO_4)_2}\longrightarrow[\mathrm{Ba}(L)](\mathrm{ClO_4})_2+2\,\mathrm{H_2O}}$$

Dans **9**, le pont polyéther relie toujours C3 à C3′ et la chaîne `-CH=N-CH2-CH2-N=CH-` relie C1 à C1′, ce qui ferme le macrocycle. Le baryum est complexé.

**2.** Un doublet d'une amine attaque un carbone aldéhydique. Des transferts de protons transforment l'adduit en carbinolamine. La protonation de son OH, le départ d'eau et la déprotonation de l'iminium donnent la première imine. La seconde amine condense sur l'autre aldéhyde selon la même séquence et ferme le cycle.

**3.** Sans le baryum, après la première condensation, le second bout amine peut attaquer l'aldéhyde d'une autre molécule de **8**. Les deux réactifs étant bifonctionnels, **des oligomères ou polyimines**, éventuellement cycliques à plus grande taille, concurrencent la fermeture recherchée.

**4.i.** Dans **8**, les **oxygènes des éthers, des aldéhydes et des phénols** portent des doublets donneurs. Un oxygène phénolate serait encore plus donneur si déprotonation il y a.

**4.ii.** Le cation $\mathrm{Ba^{2+}}$ peut interagir avec plusieurs doublets oxygénés de **8**, en particulier ceux du trajet polyéther. La coordination rapproche et oriente les deux bras aldéhydiques. Après la première imination, cette préorganisation favorise la fermeture intramoléculaire du second bout. C'est **l'effet de matrice**, ou effet template.

**k) Obtention de 2.** Le sulfate de guanidinium apporte $\mathrm{SO_4^{2-}}$, qui piège le baryum sous forme d'un précipité blanc de **$\mathrm{BaSO_4}$**. Cette décomplexation libère le macrocycle **2**.

> [!METHODE]
> La stratégie de protection se suit en tenant un compte des fonctions libres. Le composé 6 a un seul OH phénolique disponible. Le composé 7 a consommé cet OH sur chaque cycle. Le composé 8 régénère les deux OH protégés. La formule de 8, $\mathrm{C_{20}H_{22}O_8}$, permet un contrôle indépendant par la somme des intégrations à 22 H.

> [!PIEGE]
> Lors de la double condensation, chaque aldéhyde fournit le carbone d'une imine et chaque amine en fournit l'azote. Enlever deux molécules d'eau correspond à deux imines. Vérifier ensuite que les liaisons nouvelles ferment bien un seul cycle avant d'ajouter le cation et ses contre-ions au bilan.

### Q57

**III.B..2**

> [!INDICATION]
> Compter les atomes reliés directement au fer sur la figure 6, puis écrire la charge du cation complexe à l'aide du contre-ion dessiné.

> [!INDICATION]
> Répartir les quatre molécules de pyridine selon leurs deux fonctions possibles. Pour la bande IR, repérer la liaison du macrocycle dont l'azote participe à la coordination.

#### Solution

**a)** Dans la figure 6, le fer est entouré de deux N iminiques et de deux O phénolate du macrocycle, ainsi que de deux pyridines opposées. Sa géométrie est **octaédrique, avec les pyridines en positions axiales trans**.

**b)** Le ligand macrocyclique perd ses deux protons phénoliques et porte alors la charge $-2$. Les pyridines sont neutres. Le cation complexe porte la charge $+1$, compensée par un perchlorate. Le fer est donc **au degré d'oxydation $+\mathrm{III}$**.

**c)** Deux équivalents de pyridine se fixent sur le fer. Deux autres peuvent **capter les deux protons** libérés lors de la formation des liaisons aux phénolates.

**d)** La bande est celle de l'élongation C=N des imines. La coordination de l'azote au fer modifie la répartition électronique et abaisse la constante de force effective du C=N, d'où le déplacement de **$1625$ à $1605\ \mathrm{cm^{-1}}$**.

**e)** Les **éthers-couronnes** permettent l'extraction sélective d'ions métalliques selon l'adéquation entre leur rayon et la taille de la cavité.

> [!METHODE]
> Une bande de vibration suit approximativement $\widetilde\nu\propto\sqrt{k/\mu}$, avec $k$ la constante de force et $\mu$ la masse réduite. Lors d'un déplacement de bande pour la même liaison, le changement de $k$ explique le sens de la variation.

## III.C — Étude de la transition de spin du complexe $\mathrm{Fe(bipy)_2(NCS)_2}$

**Rappel de cours.** Le degré d'oxydation s'obtient par bilan des charges formelles. Le nombre de coordination compte les atomes donneurs. Un ligand bidentate occupe deux sommets voisins de l'octaèdre et contraint la stéréoisomérie.

### Q58

**III.C..1**

> [!INDICATION]
> Faire le bilan des charges avant d'envisager une oxydation. Pour la précipitation, distinguer le complexe dissous de la même espèce sous forme solide.

#### Solution

**a)** Les deux bipy sont neutres et les deux $\mathrm{NCS^-}$ apportent une charge totale de $-2$. Le complexe neutre contient donc **$\mathrm{Fe^{II}}$**.

**b)** Le complexe formé a une faible solubilité dans le méthanol, compatible avec sa neutralité, ses cycles aromatiques et sa stabilisation dans le solide. **Lorsque sa concentration atteint la saturation, il précipite.**

**c)** **Une oxydation par le dioxygène de l'air est à envisager**, en particulier en solution, car le centre est au degré $+\mathrm{II}$ et peut passer à $+\mathrm{III}$. La stabilité effective dépend du potentiel du couple sous cette coordination et de la cinétique, qui ne sont pas fournis.

### Q59

**III.C..2**

> [!INDICATION]
> Écrire les formes mésomères avec C au milieu et calculer les charges formelles. La géométrie interne est gouvernée par les domaines autour du carbone.

> [!INDICATION]
> Fixer d'abord les deux monodentates aux sommets de l'octaèdre. Apparier ensuite les quatre sommets libres par paires adjacentes et regarder si une réflexion donne une disposition superposable.

#### Solution

**a)** Les deux formes de Lewis principales, reliées par mésomérie, sont **$\mathrm{{}^{-}S{-}C{\equiv}N}$** et **$\mathrm{S{=}C{=}N^{-}}$**. Dans la première, S a trois doublets libres et N en a un. Dans la seconde, S et N en ont deux chacun.

**b)** Le carbone a deux directions de liaison, sans doublet libre. **N–C–S est linéaire** d'après le modèle VSEPR.

**c)** La coordination se fait par le doublet de N. Le carbone reste entouré de deux domaines électroniques et **le fragment N–C–S demeure sensiblement linéaire**. L'angle Fe–N–C est un angle distinct.

**d)** En **spectroscopie IR**, on cherche la bande intense associée à l'élongation C–N, vers $2{,}1\times 10^3\ \mathrm{cm^{-1}}$, que l'on compare à celle de l'ion libre. Les autres bandes du motif NCS peuvent confirmer l'attribution.

**e)** Les quatre N des deux bipy et les deux N des thiocyanates donnent une **première sphère octaédrique**.

**f)** On place Fe à l'origine et ses six donneurs aux sommets $\pm x$, $\pm y$, $\pm z$ d'un octaèdre. Une paire dans la dernière colonne représente une bipy.

| Isomère | Sommets occupés par les NCS | Paires de sommets occupées par les bipy |
|---|---|---|
| trans | $+z$ et $-z$ | $(+x,+y)$ et $(-x,-y)$ |
| cis, une forme | $+z$ et $+x$ | $(-x,+y)$ et $(-y,-z)$ |
| cis, forme miroir | $+z$ et $+x$ | $(-x,-y)$ et $(+y,-z)$ |

Le trans est achiral. Les deux cis sont **les énantiomères $\Delta$ et $\Lambda$**, images par réflexion par rapport au plan $xz$ dans cette représentation.

**g)** Un isomère géométrique peut être favorisé par l'équilibre de complexation ou avoir une solubilité plus faible et être seul à atteindre la saturation. **Le précipité sélectionne alors cet isomère.** Les données ne permettent pas de déduire l'identité de l'isomère par un critère de solubilité. Si le solide est cis, une précipitation en milieu achiral peut réunir les deux énantiomères.

> [!PIEGE]
> Les préfixes cis et trans comparent les positions des deux thiocyanates. Dans le cas cis, le raccordement des deux bipy donne en plus une chiralité. L'observation d'un seul arrangement géométrique dans le solide ne caractérise pas une résolution des énantiomères.

### Q60

**III.C..3**

> [!INDICATION]
> Écrire la configuration de l'atome avant d'ioniser le fer. Vérifier quelle sous-couche externe perd ses électrons.

> [!INDICATION]
> Remplir les cases à partir du niveau bas dans un dessin, puis maximiser les spins parallèles dans un autre. Comparer le nombre de promotions et de paires.

#### Solution

**a)** Le fer neutre a la configuration **$[\mathrm{Ar}]\,3d^6\,4s^2$** et le centre ferreux **$[\mathrm{Ar}]\,3d^6$**.

**b)** Les deux électrons retirés à l'ionisation proviennent de la sous-couche $4s$. Le nombre d'électrons $3d$ reste donc **6** dans le décompte ionique.

**c)** L'état $t_{2g}^6e_g^0$ a trois paires, l'état $t_{2g}^4e_g^2$ en a une d'après Hund. Leur écart d'énergie est $2(\Delta-D)$ comme en Q29.

**Pour $\Delta>D$, BS est $t_{2g}^6e_g^0$. Pour $\Delta<D$, HS est $t_{2g}^4e_g^2$.**

Au seuil $\Delta=D$, les deux énergies coïncident dans ce modèle. Le remplissage $t_{2g}^5e_g^1$, à deux paires, a l'énergie moyenne des deux et n'est jamais seul de plus basse énergie.

**d)** Les six électrons sont appariés en BS, tandis que quatre sont célibataires de spins parallèles en HS. Ainsi, **$S_{\mathrm{BS}}=0$ et $S_{\mathrm{HS}}=2$**.

> [!METHODE]
> Le décompte $d^n$ du fer se fait dans l'approximation ionique. Dans un diagramme octaédrique, l'occupation de $e_g$ et le nombre de paires déterminent les énergies relatives du modèle. La somme des spins des électrons non appariés donne $S$ lorsqu'ils sont parallèles.

## III.D — Systèmes à transition de spin dans le milieu biologique : hémoglobine et myoglobine

**Rappel de cours.** Le diagramme d'orbitales moléculaires permet d'identifier les électrons célibataires et les orbitales occupées lors d'une réduction. L'indice de liaison est la demi-différence entre les nombres d'électrons liants et antiliants.

### Q61

**III.D..1**

> [!INDICATION]
> Suivre un circuit de conjugaison qui traverse les quatre unités pyrroliques et appliquer le critère de Hückel. Distinguer les deux types d'azote dans le macrocycle libre.

> [!INDICATION]
> Comparer le coût géométrique et le décompte des donneurs pour un ligand unique préorganisé et pour quatre petites molécules séparées.

#### Solution

**a)** Le circuit interne conjugué, sensiblement plan, passe par douze C, deux N iminiques et deux N pyrroliques. Les C et N iminiques apportent chacun un électron $\pi$, et chacun des deux N pyrroliques apporte un doublet. Le total de **18 électrons $\pi$** satisfait la règle de Hückel avec $n=4$. La porphyrine est aromatique.

**b)** La conjugaison étendue permet des transitions électroniques $\pi\to\pi^\star$ absorbant dans le visible, ce qui donne **une couleur intense**.

**c)** Après perte des deux H des N pyrroliques, la porphyrine sous forme dianionique **se coordonne par ses quatre N** équatoriaux autour de $\mathrm{Fe^{II}}$.

**d)** Le macrocycle préorganise quatre sites donneurs et stabilise la fixation par le cumul des **effets chélate et macrocyclique**. Le pyrrole neutre offre en outre un doublet engagé dans son aromaticité, donc peu disponible pour une coordination par N.

### Q62

**III.D..2**

> [!INDICATION]
> Compter les électrons de valence des deux atomes. Placer les orbitales liantes et antiliantes en gardant les paires $\pi$ dégénérées.

> [!INDICATION]
> Pour les dernières occupations, utiliser la règle de Hund. Le diagramme moléculaire doit rendre compte d'une propriété magnétique que la formule de Lewis seule ne montre pas.

#### Solution

**a)** La représentation de Lewis usuelle est **$\mathrm{O{=}O}$ avec deux doublets libres sur chaque O**.

**b)** Les électrons de cœur occupent les couches internes et participent peu aux liaisons. Les électrons de valence occupent les couches externes et interviennent dans les liaisons et réactions. Pour O, $1s^2$ est le cœur et $2s^22p^4$ la valence.

**c)** En prenant $z$ pour axe internucléaire, les orbitales de valence sont rangées ci-dessous du bas vers le haut en énergie. Les deux orbitales $\pi$ d'un même niveau sont dégénérées.

| Niveau moléculaire | Occupation |
|---|---|
| $\sigma_{2s}$ | ↑↓ |
| $\sigma_{2s}^{\star}$ | ↑↓ |
| $\sigma_{2p_z}$ | ↑↓ |
| $\pi_{2p_x}$ et $\pi_{2p_y}$ | ↑↓ dans chacune |
| $\pi_{2p_x}^{\star}$ et $\pi_{2p_y}^{\star}$ | ↑ dans chacune |
| $\sigma_{2p_z}^{\star}$ | vide |

Les deux électrons des $\pi_{2p}^{\star}$ suivent la règle de Hund. La configuration comporte en plus $(\sigma_{1s})^2(\sigma_{1s}^{\star})^2$ pour les électrons de cœur.

**d)** Les orbitales de cœur, liantes et antiliantes également occupées, ne contribuent pas à l'indice. Parmi les électrons de valence, il y en a huit liants et quatre antiliants.

$$\boxed{I_{\mathrm{O_2}}=\frac{8-4}{2}}$$

L'indice vaut **2**. Les deux électrons célibataires parallèles donnent **$S=1$**, donc un état fondamental triplet et paramagnétique.

> [!METHODE]
> Les niveaux de cœur peuvent être ajoutés par paires liante et antiliante entièrement occupées. Ils se compensent dans l'indice. Pour vérifier l'occupation de valence, sommer les effectifs du tableau et retrouver 12.

### Q63

**III.D..3**

> [!INDICATION]
> Procéder par ajout d'un électron à la fois dans les niveaux disponibles du dioxygène. L'ion oxyde se traite avec les orbitales d'un seul atome.

> [!INDICATION]
> Pour la réactivité, identifier dans chaque espèce une propriété exploitable, électron célibataire, liaison O–O ou basicité.

#### Solution

**a)** La réduction remplit progressivement les orbitales $\pi_{2p}^{\star}$ du dioxygène, l'occupation des niveaux inférieurs restant celle de Q62.

| Ion | Configuration électronique | Structure de Lewis |
|---|---|---|
| $\mathrm{O_2^{\bullet-}}$ | Trois électrons dans les deux $\pi_{2p}^{\star}$, avec une orbitale doublée et un électron célibataire | $\mathrm{{}^{\bullet}O{-}O^-}$ et sa forme miroir. Deux doublets sur O radicalaire et trois sur $\mathrm{O^-}$. |
| $\mathrm{O_2^{2-}}$ | Quatre électrons dans les deux $\pi_{2p}^{\star}$, tous appariés | $\mathrm{{}^{-}O{-}O^-}$, trois doublets sur chaque O. |
| $\mathrm{O^{2-}}$ | $1s^2\,2s^2\,2p^6$ | O de charge $-2$ avec quatre doublets libres. |

**b)** Chaque électron ajouté à une orbitale antiliante retire $1/2$ à l'indice. **L'indice est $3/2$ pour le superoxyde et 1 pour le peroxyde.**

**c)** Le superoxyde est un **radical**, susceptible de transferts monoélectroniques et de dismutation. Le peroxyde est à électrons appariés et sa liaison O–O d'indice 1 est susceptible de rupture, notamment dans des réactions d'oxydoréduction. L'oxyde est la forme monoatomique, à oxygène totalement réduit et **très fortement basique**. Dans l'eau, il capte un proton et forme deux ions hydroxyde. La comparaison dépend donc de la réaction considérée.

Par exemple, le superoxyde est à un électron de part et d'autre du dioxygène et du peroxyde dans le décompte d'oxydoréduction. Deux espèces superoxyde peuvent échanger un électron, ce qu'illustre le bilan en milieu protonant

$$2\,\mathrm{O_2^{\bullet-}}+2\,\mathrm{H^+}\longrightarrow\mathrm{H_2O_2}+\mathrm{O_2}$$

### Q64

**III.D..4**

> [!INDICATION]
> Dessiner d'abord les quatre donneurs équatoriaux puis situer le site axial où se fixe le ligand gazeux. Comparer les charges formelles avant et après la fixation.

#### Solution

**a)** Dans les deux schémas, Por désigne le dianion de porphyrine, qui présente quatre N au fer dans le plan équatorial. Dans les protéines, une histidine proximale complète la coordination d'un côté du plan.

```text
Désoxyhème                Oxyhème
                             O terminal
                            /
                          O lié au Fe
                          |
Fe(II) HS — Por           Fe(III) BS — Por
|                         |
N de His                  N de His
```

Dans le désoxyhème, Fe(II) est pentacoordonné dans la protéine et haut spin. Dans l'oxyhème, la coordination est complétée de l'autre côté par un O du dioxygène. Le motif Fe–O–O est coudé et Fe(III) est bas spin dans la description formelle du sujet.

**b)** La variation de degré d'oxydation du fer de II à III correspond au transfert formel d'un électron au ligand. L'espèce liée au fer est **le superoxyde $\mathrm{O_2^{\bullet-}}$**.

> [!METHODE]
> Le passage de Fe(II) à Fe(III) dans le modèle fixe le nombre d'électrons transférés au ligand. Le changement de spin du fer s'analyse séparément, à partir du champ de ligands et de l'état électronique du centre.

## IV — Contribution de l'entropie vibrationnelle à la transition de spin

On modélise une seule vibration collective par un oscillateur harmonique. Le poids de chaque niveau diminue géométriquement avec son énergie. Une diminution de la fréquence rapproche les niveaux et augmente le nombre de niveaux sensiblement occupés à température donnée.

### Q65

**IV...1**

> [!INDICATION]
> Relier la position d'une bande d'absorption à une différence entre deux énergies vibrationnelles. Chercher ce que la vibration doit modifier pour se coupler au champ électrique.

#### Solution

On mesure l'absorption des photons infrarouges en fonction du nombre d'onde. Un photon est absorbé si son énergie correspond à un écart entre niveaux vibrationnels et si **la vibration fait varier le moment dipolaire** de la molécule.

### Q66

**IV...2**

> [!INDICATION]
> Penser au domaine usuel des spectres IR et à la différence de raideur entre une liaison covalente légère et un mode collectif métal–ligand.

#### Solution

Les élongations des liaisons covalentes usuelles ont des nombres d'onde de l'ordre de **$10^3\ \mathrm{cm^{-1}}$**. Pour les modes plus souples d'une sphère de coordination, l'ordre de grandeur peut être **$10^2\ \mathrm{cm^{-1}}$**.

### Q67

**IV...3**

> [!INDICATION]
> Mettre à part le facteur du niveau fondamental. Identifier le rapport entre les poids statistiques de deux niveaux consécutifs.

> [!INDICATION]
> Dans la limite demandée, développer l'exponentielle du dénominateur et regarder le sens de variation de la fréquence lorsque des orbitales antiliantes métal–ligand sont occupées.

> [!INDICATION]
> Former le rapport des fonctions de partition pour comparer les entropies. Puis écrire la condition de coexistence à la température de transition en unités absolues.

#### Solution

**a)** À l'équilibre canonique, le facteur de Boltzmann est normalisé par $Z$.

$$\boxed{p_n=\frac{\exp[-\epsilon_n/(k_BT)]}{Z}}$$

**b)** La fréquence vérifie $\nu=c\widetilde\nu$. À $10^3\ \mathrm{cm^{-1}}$, avec $c\simeq3{,}0\times10^{10}\ \mathrm{cm\,s^{-1}}$, on trouve **$\nu\simeq3\times10^{13}\ \mathrm{Hz}$**. Un mode à $10^2\ \mathrm{cm^{-1}}$ correspond à environ $3\times10^{12}\ \mathrm{Hz}$.

**c)** On note $h_{\mathrm P}$ la constante de Planck et $u=h_{\mathrm P}\nu/(k_BT)$. Le facteur du niveau fondamental est $e^{-u/2}$ et les termes suivants forment une série géométrique de raison $e^{-u}$.

$$\boxed{Z=\frac{e^{-u/2}}{1-e^{-u}}}$$

**d)** Pour $u\ll1$, le numérateur tend vers 1 et le dénominateur est équivalent à $u$.

$$\boxed{Z\simeq\frac{k_BT}{h_{\mathrm P}\nu}}$$

**e)** En HS, le peuplement des orbitales $e_g$ antiliantes allonge et assouplit les liaisons métal–ligand. La fréquence du mode de respiration est plus basse, ce qui donne **$Z_{\mathrm{HS}}>Z_{\mathrm{BS}}$** à la même température.

**f)** Pour un abaissement de fréquence de 10 % de BS à HS, $\nu_{\mathrm{HS}}=0{,}90\,\nu_{\mathrm{BS}}$. Dans le modèle et la limite de Q67.d,

$$\Delta S_{\mathrm{vib}}\simeq R\ln\frac{\nu_{\mathrm{BS}}}{\nu_{\mathrm{HS}}}$$

Ainsi, avec $R\ln(1/0{,}90)$,

$$\boxed{\Delta S_{\mathrm{vib}}\simeq0{,}88\ \mathrm{J\,mol^{-1}\,K^{-1}}}$$

Une augmentation de 10 % donnerait $-R\ln(1{,}10)$, soit environ $-0{,}79\ \mathrm{J\,mol^{-1}\,K^{-1}}$.

**g)** À la température de transition, $\Delta G=0$. Si l'on retient uniquement la contribution entropique du mode étudié,

$$\Delta H\simeq T\,\Delta S_{\mathrm{vib}}$$

À $T=298{,}15\ \mathrm K$, pour l'abaissement de 10 %,

$$\boxed{\Delta H\simeq0{,}26\ \mathrm{kJ\,mol^{-1}}}$$

La limite $h_{\mathrm P}\nu\ll k_BT$ signifie que plusieurs niveaux vibrationnels sont peuplés. À $298\ \mathrm K$, le nombre d'onde thermique $k_BT/(h_{\mathrm P}c)$ vaut environ $207\ \mathrm{cm^{-1}}$. L'estimation convient donc mieux à un mode de respiration très souple qu'à une élongation à $10^3\ \mathrm{cm^{-1}}$.

> [!METHODE]
> On peut contrôler l'ordre de grandeur par le développement du logarithme. Pour une baisse relative petite de $\nu$, la variation d'entropie du mode est environ le produit de $R$ par cette baisse. Une baisse de 10 % donne ainsi près de $0{,}83\ \mathrm{J\,mol^{-1}\,K^{-1}}$ au premier ordre.

## Bilan

- **Mécanique.** Écrire ensemble le bilan de puissance et celui du moment cinétique permet de construire le potentiel à vitesse imposée. Développer ensuite au voisinage d'un minimum, puis vérifier si le premier terme non nul est quadratique ou d'ordre supérieur. Le même calcul de courbure explique la période et la sensibilité à une perturbation.
- **Thermodynamique.** Refaire le décompte de Stirling et la dérivation de $g$ avant d'étudier la courbe de population. Devant trois points stationnaires, identifier les deux minima, la barrière, l'égalité de profondeur et les deux limites de métastabilité.
- **Chimie.** Numéroter les cycles avant d'attribuer une régiosélectivité, vérifier le nombre de H par la RMN et compter séparément les charges et les donneurs. Réutiliser les diagrammes $d^6$ et de $\mathrm{O_2}$ pour retrouver les spins, les indices de liaison et le rôle des orbitales antiliantes.
- **Vibrations.** Vérifier l'échelle $h_{\mathrm P}\nu/(k_BT)$ avant un développement haute température. Pour passer de $\Delta S$ à $\Delta H$ au point de coexistence, employer la température en kelvins et préciser les contributions entropiques retenues.
