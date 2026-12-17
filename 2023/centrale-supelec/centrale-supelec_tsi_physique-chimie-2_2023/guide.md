# Centrale-Supélec TSI — Physique-chimie 2 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2bbe14bdad937f9bfe7157bce33fc33b7e303216#diff-97085fc6735f65c2987c6832756a61509ab022e55c92683a78aafcd2bb1dfa6a) |

## Présentation du sujet

Comment mettre une aiguille en mouvement périodique, obtenir une couleur à partir d'un solide, puis déposer de l'énergie dans ce solide plutôt que dans la peau ? Ces trois problèmes successifs constituent les 38 questions de l'épreuve (4 heures, calculatrice autorisée).

- **I — Dermographe, Q1 à Q14.** Magnétostatique du solénoïde, force de Laplace, mécanique de rotation. La difficulté n'est pas de résoudre deux équations d'oscillateur, mais de les raccorder avec la bonne vitesse.
- **II — Pigments, Q15 à Q19.** Comptage cristallin, degrés d'oxydation, loi de Hess et relation de Van't Hoff. C'est une partie courte, indépendante, à ne pas laisser de côté.
- **III — Détatouage, Q20 à Q38.** Propagation d'une onde, atténuation, bilans de puissance et diffusion thermique. Il faut distinguer trois grandeurs : un flux surfacique, une puissance volumique et une fluence.

Une répartition possible est de consacrer 75 minutes à la partie I, 25 minutes à la partie II et 120 minutes à la partie III, en gardant 20 minutes pour les vérifications. Si le calcul d'onde bloque, les résultats fournis en Q31 et Q34 permettent de reprendre le problème. Les lois de cours de Q20 et Q33 ainsi que les ordres de grandeur de Q32 et Q35 sont directement accessibles.

## Partie I — Le dermographe, machine à tatouer électrique

Le solénoïde fournit d'abord le champ. Dans le modèle mécanique, ce champ exerce une action sur la tige **seulement tant que le courant la parcourt**. On étudiera donc le même solide dans deux régimes de couple différents.

### I.A – Champ magnétique créé par une bobine

### Q1
> [!INDICATION]
> Remplacer mentalement les spires serrées par une nappe cylindrique de courant. Quels déplacements laissent cette distribution inchangée ?

> [!INDICATION]
> Considérer aussi le plan qui coupe l'axe à angle droit au niveau du point d'observation. Quelle est la propriété d'un champ magnétique sur un plan de symétrie des courants ?

#### Solution

Prenons un point $M$ de coordonnées cylindriques $(r,\varphi,z)$. Une translation selon l'axe laisse l'enroulement infini inchangé ; une rotation autour de l'axe le laisse également inchangé. Les composantes cylindriques du champ ne dépendent donc ni de $z$ ni de $\varphi$.

Le plan passant par $M$ et perpendiculaire à l'axe est un plan de symétrie de la distribution des courants : une spire et son image portent le même courant azimutal. Or le champ magnétique est un vecteur axial ; sur un tel plan il lui est **perpendiculaire**. Le courant étant permanent, on obtient

$$\boxed{\vec B(M)=B_z(r)\,\vec u_z}.$$

Schéma en coupe, pour un enroulement dont le champ intérieur est orienté vers $+z$ :

```text
        courants vers le lecteur
     …   ⊙   ⊙   ⊙   ⊙   ⊙   …
                   M            base en M : ↑ u_r, ⊙ u_φ, → u_z
 Oz  ─────────────→────────────  z
               B intérieur
     …   ⊗   ⊗   ⊗   ⊗   ⊗   …
        courants fuyant le lecteur
```

En refermant les doigts de la main droite dans le sens du courant, le pouce donne le sens du champ à l'intérieur. Inverser le courant inverse ce sens.

> [!PIEGE]
> L'invariance en $z$ ne prouve pas l'uniformité du champ. Une dépendance en $r$ reste possible à ce stade.

### Q2
> [!INDICATION]
> Choisir un contour d'Ampère pour lequel une seule portion contribue à la circulation. Compter les spires traversant une surface bordée par ce contour.

#### Solution

Prenons un rectangle dans un plan contenant l'axe. Un côté de longueur $h$ est intérieur, à la distance $r$ de l'axe, orienté selon le champ ; son opposé est extérieur. Les deux autres côtés sont radiaux, donc perpendiculaires au champ. La circulation sur le contour vaut $hB_z(r)$ puisque le retour se fait dans une région de champ nul.

La surface du rectangle est traversée par un seul brin de chacune des $nh$ spires enlacées. Dans le sens de parcours choisi, le théorème d'Ampère donne

$$hB_z(r)=\mu_0(nh)i.$$

Le résultat ne contient plus $r$ : **le champ intérieur est uniforme**. Pour l'orientation du schéma,

$$\boxed{\vec B_{\mathrm{int}}=\mu_0 n i\,\vec u_z}.$$

> [!METHODE]
> Les symétries déterminent la forme possible du champ. C'est le théorème d'Ampère, avec la condition sur le champ extérieur, qui en fixe ici la valeur.

### Q3
> [!INDICATION]
> Tracer d'abord quelques lignes au centre de la bobine. Dans le cas fini, que deviennent-elles lorsqu'elles sortent de l'enroulement ?

#### Solution

Une ligne de champ est tangente à $\vec B$ en chacun de ses points. On représente un champ uniforme par des droites parallèles de même espacement. Voici des coupes de principe ; les retours extérieurs de la bobine finie sont schématisés.

```text
      Infinie                           Finie
 … ⊙ ⊙ ⊙ ⊙ ⊙ ⊙ …                   ╭─────────←─────────╮
 … ──────→────── …                  │  ⊙  ⊙  ⊙  ⊙  ⊙   │
 … ──────→────── …                  ╰─────────→─────────╯
 … ──────→────── …               ─────────────→───────────── axe
 … ⊗ ⊗ ⊗ ⊗ ⊗ ⊗ …                   ╭─────────→─────────╮
                                   │  ⊗  ⊗  ⊗  ⊗  ⊗   │
                                   ╰─────────←─────────╯
```

Pour la **bobine infinie**, le résultat de Q2 vaut partout à l'intérieur et il n'y a pas de champ à tracer à l'extérieur. Pour la **bobine finie**, il subsiste, si elle est assez longue, une région centrale de champ presque uniforme. Les lignes s'écartent à l'approche d'une extrémité. Comme $\nabla\cdot\vec B=0$ et qu'aucun flux ne traverse la paroi d'un tube de lignes, le flux reste le même à travers chaque section du tube. Quand celle-ci augmente, le champ moyen normal à la section diminue. Les lignes qui sortent d'un côté reviennent vers l'autre par l'extérieur, où le champ est non uniforme et tend vers zéro loin de la bobine.

### I.B – Fonctionnement du dermographe simplifié

### Q4
> [!INDICATION]
> Suivre le courant conventionnel depuis la borne positive. Pour placer la force, appliquer le produit vectoriel à un petit segment de tige orienté par ce courant.

> [!INDICATION]
> Tous les segments de même longueur subissent ici la même force. Où appliquer leur résultante pour retrouver le bon moment par rapport au pivot ?

#### Solution

Notons $P$ le palet, $\vec u_r$ la direction de $O$ vers $P$, et $\vec u_\theta=\vec u_z\times\vec u_r$ la tangente orientée vers les angles croissants.

Dans la tige, le courant va **du pivot au palet**. Il rejoint ensuite l'arc conducteur. On reprend le repère de la figure 2 avec $P_0$ la position du palet pour $\theta=0$.

```text
        ╭──────── −│+ ─────────────╮
        │                          │      ← u_x   ⊙ u_z
        ╰──╮                       │               ↓ u_y
          P₀ · · · · · · · · · · · O
           │                 θ  ╱
           │               ╱
           │        G ● ╱
           │      ╱    ↘ F_L
 palet P   ●  ↙ I
            ╲
             S               ⊗ B
```

Sur le segment $\mathrm dr\,\vec u_r$, la force de Laplace vaut

$$\mathrm d\vec F_{\mathrm L}=I\,\mathrm dr\,\vec u_r\times(-B\vec u_z).$$

Le produit vectoriel est dirigé selon $+\vec u_\theta$ : la force est tangente à la trajectoire, et non dirigée selon $\vec B$. L'intégration sur toute la longueur donne

$$\boxed{\vec F_{\mathrm L}=IB\ell\,\vec u_\theta}.$$

Comme le champ et le courant sont uniformes le long de la tige, la résultante a sa ligne d'action au **milieu $G$ de $OP$**.

### I.B.1) Situation initiale

### Q5
> [!INDICATION]
> Distinguer la condition cinématique « au repos » de la condition mécanique « en équilibre avant la mise sous tension ».

#### Solution

Il n'y a pas de courant avant la mise sous tension, donc pas de moment de Laplace. Le pivot et le contact idéal n'appliquent pas de couple axial moteur. Pour que la tige reste au repos, la somme des moments selon $Oz$ doit être nulle. Il reste $-K\theta(0^-)=0$.

**La position initiale est donc $\theta(0^-)=0$**, position non déformée du rappel, et la vitesse angulaire initiale est nulle.

### I.B.2) Mise sous tension (contact assuré)

### Q6
> [!INDICATION]
> Isoler la partie mobile. Faire l'inventaire des actions, même si certaines disparaîtront lors de la projection du théorème du moment cinétique.

#### Solution

Le support agit par la liaison pivot en $O$ et la lame exerce le couple $-K\theta\,\vec u_z$. L'arc assure un contact avec le palet. Enfin, dès que la tige est parcourue par $I$, elle subit l'action de Laplace distribuée sur sa longueur.

Pour la rotation étudiée :

- la réaction du pivot parfait ne fournit pas de moment selon l'axe du pivot ;
- sans frottement, le contact du palet ne fournit pas de force le long de sa trajectoire circulaire, donc pas de moment axial ;
- le poids ainsi que les frottements sont négligés par hypothèse.

**Les deux moments axiaux à conserver sont celui de Laplace, moteur, et celui de la lame, de rappel.**

### Q7
> [!INDICATION]
> La dynamique autour d'un axe fixe fait intervenir le moment de la force, pas la force seule. À quelle distance de l'axe se trouve un élément de tige ?

> [!INDICATION]
> On peut intégrer les moments élémentaires ou utiliser le point d'application de la résultante trouvé en Q4.

#### Solution

Un élément de longueur $\mathrm dr$ situé à la distance $r$ du pivot subit la force tangentielle $IB\,\mathrm dr$. Son moment selon $Oz$ est positif et vaut $IBr\,\mathrm dr$. L'intégrale donne

$$M_{\mathrm L}=\int_0^\ell IBr\,\mathrm dr=\frac{IB\ell^2}{2}.$$

On retrouve bien le produit de la force totale par le bras de levier $\ell/2$. Le moment cinétique axial de la tige est $J\dot\theta$. Sa dérivée est la somme des moments extérieurs :

$$J\ddot\theta=\frac{IB\ell^2}{2}-K\theta.$$

En divisant par $J$, on retrouve $\ddot\theta+\omega_0^2\theta=A$ avec

$$\boxed{\omega_0=\sqrt{\frac KJ}}$$

$$\boxed{A=\frac{IB\ell^2}{2J}}.$$

> [!PIEGE]
> Prendre le palet pour point d'application de toute la force doublerait le moment moteur, puis la raideur limite calculée en Q10.

### Q8
> [!INDICATION]
> Pour vérifier l'unité d'un produit contenant des teslas et des ampères, repartir de la loi de Laplace plutôt que des unités électriques de base.

#### Solution

La relation $F=IB\ell$ montre que $\mathrm{A\,T\,m}$ équivaut à $\mathrm N$. Le numérateur de $A$ a donc pour unité $\mathrm{N\,m}$. Une division par le moment d'inertie donne l'unité

$$\frac{\mathrm{N\,m}}{\mathrm{kg\,m^2}}=\mathrm{s^{-2}}.$$

**$A$ est bien homogène à une accélération angulaire**, exprimable en $\mathrm{rad\,s^{-2}}$. Le radian est le rapport de deux longueurs et ne change pas cette analyse.

### Q9
> [!INDICATION]
> Chercher d'abord une solution constante : autour de quelle position la tige oscillerait-elle si le contact ne s'ouvrait jamais ?

> [!INDICATION]
> Soustraire cette solution constante à l'angle, puis utiliser les deux conditions initiales sur l'angle réel et sur sa dérivée.

#### Solution

La solution particulière constante $\theta_e$ vérifie $\omega_0^2\theta_e=A$. C'est l'angle pour lequel le couple de la lame compenserait exactement le moment de Laplace :

$$\theta_e=\frac{IB\ell^2}{2K}.$$

L'écart $u=\theta-\theta_e$ vérifie l'équation homogène $\ddot u+\omega_0^2u=0$. La mise sous tension change le couple d'une quantité finie : elle ne provoque aucun saut de l'angle ni de la vitesse. Ainsi $u(0)=-\theta_e$ et $\dot u(0)=0$. Seul le terme en cosinus est nécessaire, d'où

$$\boxed{\theta(t)=\theta_e[1-\cos(\omega_0t)]}.$$

Pour raccorder les phases, on conserve également la vitesse :

$$\dot\theta(t)=\theta_e\omega_0\sin(\omega_0t).$$

> [!METHODE]
> Une excitation constante d'un oscillateur non amorti décale sa position d'équilibre. Changer l'origine de la coordonnée évite de recalculer une solution générale.

### Q10
> [!INDICATION]
> Imaginer l'arc prolongé au-delà de $S$. Comparer l'excursion maximale de cette trajectoire fictive à la position de $S$.

> [!INDICATION]
> Distinguer atteindre l'extrémité de l'arc et la franchir. Quelle est la vitesse si $S$ coïncide exactement avec le maximum de l'oscillation ?

#### Solution

Sous courant constant, le maximum de $1-\cos(\omega_0t)$ vaut 2. L'angle extrême que permettrait le contact maintenu est donc $2\theta_e$, et non $\theta_e$. Exiger $2\theta_e\geq\theta_S$ revient à exiger $IB\ell^2/K\geq\theta_S$.

L'insertion du noyau donne $B=\mu_0\mu_r nI$. La valeur seuil est

$$\boxed{K_{\mathrm{crit}}=\frac{\mu_0\mu_r nI^2\ell^2}{\theta_S}}.$$

Avec le courant usuel de $1\,\mathrm A$, on a $B\simeq1{,}26\,\mathrm T$. En utilisant $\ell=3{,}0\times10^{-2}\,\mathrm m$ et $\theta_S=\pi/60$, on trouve

$$K_{\mathrm{crit}}\simeq2{,}2\times10^{-2}\ \mathrm{N\,m\,rad^{-1}}.$$

À cette limite, le palet atteint $S$ sans vitesse. Pour poursuivre le mouvement **au-delà** de $S$, il faut une inégalité stricte. **La valeur $K=7\times10^{-3}\ \mathrm{N\,m\,rad^{-1}}$ est bien inférieure au seuil.**

> [!PIEGE]
> La condition « moment moteur supérieur au rappel en $S$ » n'est pas nécessaire pour atteindre $S$. Même si le rappel devient plus fort que le moteur, une tige ayant acquis de la vitesse peut continuer d'avancer.

### Q11
> [!INDICATION]
> Inverser la loi horaire de Q9 sur la première montée, et non sur toute une période.

#### Solution

L'ouverture a lieu à la première solution positive de $\theta_e[1-\cos(\omega_0t_1)]=\theta_S$. L'angle $\omega_0t_1$ appartient à $[0,\pi]$ ; c'est donc la branche principale de l'arccosinus qui convient :

$$\boxed{t_1=\sqrt{\frac JK}\,\arccos\!\left(1-\frac{\theta_S}{\theta_e}\right)}.$$

Numériquement, $\omega_0=\sqrt{0{,}007/(2\times10^{-6})}\simeq59{,}2\,\mathrm{rad\,s^{-1}}$. L'équilibre sous tension est à $\theta_e\simeq0{,}0808\,\mathrm{rad}$ et l'argument de l'arccosinus vaut environ $0{,}352$. Ainsi **$t_1\simeq2{,}05\times10^{-2}\,\mathrm s$**, soit environ $20\,\mathrm{ms}$.

### I.B.3) Rupture du contact fermant le circuit

### Q12
> [!INDICATION]
> Récrire le bilan des moments juste après l'ouverture. Laquelle des trois grandeurs angle, vitesse, accélération peut changer brusquement sous l'effet d'un saut de couple ?

> [!INDICATION]
> L'origine $t'=0$ est une nouvelle origine des temps, pas une nouvelle expérience où la tige partirait du repos.

#### Solution

Le courant cesse, donc le terme constant $A$ disparaît. La pulsation propre dépend seulement de $K$ et de $J$ ; elle est inchangée. L'équation devient

$$\ddot\theta+\omega_0^2\theta=0.$$

À l'ouverture, $\theta(0)=\theta_S$ en temps $t'$. La vitesse à utiliser est celle de la fin de la phase alimentée :

$$v_1=\theta_e\omega_0\sin(\omega_0t_1).$$

Elle est positive, d'environ $4{,}5\,\mathrm{rad\,s^{-1}}$ pour les valeurs de Q11. Dans une solution $C\cos(\omega_0t')+D\sin(\omega_0t')$, la valeur initiale est $C$ et la dérivée initiale est $\omega_0D$. Par conséquent,

$$\boxed{\theta(t')=\theta_S\cos(\omega_0t')+\frac{v_1}{\omega_0}\sin(\omega_0t')}.$$

Cette formule n'est valable que tant que le palet reste hors de l'arc. Elle explique pourquoi l'angle continue d'augmenter après la suppression du courant.

### Q13
> [!INDICATION]
> Relier le déplacement du palet à la longueur du rayon et à l'écart angulaire entre les deux positions extrêmes. Apprécier la précision de l'approximation des petits angles.

#### Solution

La tige revient en $S$ à la vitesse $-v_1$ par conservation de l'énergie mécanique hors contact. La reprise du contact lui fait retracer la phase alimentée jusqu'au repos à $\theta=0$.

L'aiguille étant entraînée par l'extrémité de la tige, son excursion va ainsi de l'angle nul à l'angle $\theta_{\max}=0{,}096\,\mathrm{rad}$ donné par la question. La longueur d'arc parcourue vaut $\ell\theta_{\max}$ ; la projection sur la direction de déplacement initiale vaut $\ell\sin\theta_{\max}$. À un angle inférieur à $0{,}1\,\mathrm{rad}$, les deux sont pratiquement égales :

$$\boxed{\ell\sin\theta_{\max}\simeq 2{,}9\,\mathrm{mm}}.$$

Il s'agit de la **course entre les deux positions extrêmes**, et non d'une oscillation allant de $-0{,}096$ à $+0{,}096\,\mathrm{rad}$.

### I.B.4) Résumé

### Q14
> [!INDICATION]
> Identifier successivement la tangente au départ, la concavité juste avant l'ouverture, puis la concavité juste après. La coupure du courant produit-elle une pointe sur le graphe de l'angle ?

> [!INDICATION]
> Pour la descente, se demander quelle vitesse le mouvement libre redonne à la tige lorsqu'elle repasse en $S$.

#### Solution

Au départ, la pente est nulle, mais $\ddot\theta(0^+)=A>0$. Pendant le contact, $\ddot\theta=\omega_0^2(\theta_e-\theta)$ reste positive puisque $\theta_S\simeq0{,}0524\,\mathrm{rad}$ est inférieur à $\theta_e$. Le début de la courbe est **convexe**.

À l'ouverture, l'angle et sa pente sont conservés, mais l'accélération chute de $A$. Hors contact, $\ddot\theta=-\omega_0^2\theta$ est négative : la courbe est **concave**. La vitesse s'annule au sommet, puis devient négative. Sous l'action du seul rappel, la tige repasse en $S$ avec la vitesse $-v_1$ : à angle égal, l'énergie potentielle est la même et la norme de la vitesse aussi.

À la reprise de contact, la loi de Q9 est alors parcourue en sens inverse jusqu'à $\theta=0$, où la tige retrouve une vitesse nulle. **La courbe 1 de la figure 3 est la bonne.** Elle présente des bosses identiques entre zéro et un maximum positif, arrondies au sommet et au creux, avec continuité de pente et changement de courbure en $S$. Les pointes des courbes 2 et 4 exigeraient un saut de vitesse. Dans la courbe 3, les excursions de durées différentes sont incompatibles avec des départs successifs à angle et vitesse nuls.

## Partie II — Les pigments du tatouage

Le cristal fournit une proportion d'ions, non un nombre de « molécules » isolées dans la maille. Pour la production du pigment blanc, la réaction modélisée ne réduit pas le titane : on étudie la réduction sélective de l'oxyde de fer présent dans le minerai.

### Q15
> [!INDICATION]
> Dans un dessin de maille, pondérer chaque site par la fraction qui appartient à la maille. C'est le rapport des populations des deux espèces qui donne la formule.

#### Solution

Pour une maille cubique, un sommet compte pour $1/8$, un milieu d'arête pour $1/4$, un centre de face pour $1/2$ et un site intérieur pour 1. D'après les positions et la légende de la figure 4, le comptage s'organise ainsi :

| Espèce | Sites occupés | Population par maille |
|---|---|---:|
| Fer, disques noirs | Sommets et centres de faces | $8/8+6/2=4$ |
| Ions oxyde, disques clairs | Milieux d'arêtes et centre du cube | $12/4+1=4$ |

Il y a autant d'ions fer que d'ions oxyde. **La formule est $\mathrm{FeO}$.**

### Q16
> [!INDICATION]
> Utiliser l'électroneutralité et la charge de l'ion oxyde indiqué dans la légende.

#### Solution

L'ion oxyde est $\mathrm{O^{2-}}$. Dans une unité de formule $\mathrm{FeO}$ neutre, le nombre d'oxydation $x$ de Fe doit satisfaire $x-2=0$. **Le fer est donc à $+\mathrm{II}$**, ce qu'indique aussi l'adjectif « ferreux ».

### Q17
> [!INDICATION]
> Écrire la somme des enthalpies de formation avec les coefficients stœchiométriques algébriques. Pourquoi deux espèces de la réaction n'apparaissent-elles pas dans la table ?

#### Solution

La loi de Hess donne l'enthalpie standard de réaction comme la différence des sommes des enthalpies standard de formation, produits moins réactifs. Le fer solide et le carbone solide, pris dans leurs états standard de référence à $298\,\mathrm K$, ont chacun une enthalpie standard de formation nulle. Il reste donc

$$\Delta_r H^\circ=\Delta_f H^\circ(\mathrm{CO(g)})-\Delta_f H^\circ(\mathrm{FeO(s)}).$$

Le retrait d'un terme négatif explique le signe du résultat :

$$\boxed{\Delta_r H^\circ=(-110)-(-266)=+156\ \mathrm{kJ\,mol^{-1}}}.$$

**Le sens direct est endothermique.** Si la réaction se déroule dans les conditions standard à $298\,\mathrm K$, le système reçoit de la chaleur.

### Q18
> [!INDICATION]
> Intégrer la dérivée du logarithme entre les deux températures avant de passer à l'exponentielle. Vérifier le signe avec le caractère thermique trouvé en Q17.

#### Solution

Sous l'hypothèse d'une enthalpie standard de réaction constante, on la sort de l'intégrale de Van't Hoff :

$$
\ln K^\circ(T)-\ln K^\circ(T_0)
=\frac{\Delta_r H^\circ}{R}\int_{T_0}^{T}\frac{\mathrm dT'}{T'^2}.
$$

La primitive est $-1/T'$. En regroupant les logarithmes puis en prenant l'exponentielle, on obtient

$$\boxed{K^\circ(T)=K^\circ(T_0)\exp\!\left[\frac{\Delta_r H^\circ}{R}\left(\frac{1}{T_0}-\frac{1}{T}\right)\right]}.$$

> [!METHODE]
> Contrôle immédiat : pour une réaction endothermique, augmenter la température doit augmenter $K^\circ$. C'est bien le cas ici, car la parenthèse devient positive.

### Q19
> [!INDICATION]
> Calculer le logarithme de la constante à chaud. Veiller à employer la même unité d'énergie pour l'enthalpie de réaction et pour $R$.

#### Solution

L'enthalpie à introduire avec $R=8{,}314\,\mathrm{J\,mol^{-1}\,K^{-1}}$ est $156000\,\mathrm{J\,mol^{-1}}$. L'accroissement de $\ln K^\circ$ vaut

$$\frac{156000}{8{,}314}\left(\frac{1}{298}-\frac{1}{1300}\right)\simeq48{,}53.$$

Or $\ln(7\times10^{-19})\simeq-41{,}80$. À $1300\,\mathrm K$, on trouve donc $\ln K^\circ\simeq6{,}73$, soit

$$\boxed{K^\circ(1300\,\mathrm K)\simeq8{,}4\times10^2}.$$

Le chauffage a fait passer d'une constante minuscule à une constante très supérieure à 1. Pour les trois solides purs, les activités valent 1 ; le quotient de réaction se réduit à $p_{\mathrm{CO}}/p^\circ$ dans le modèle du gaz parfait. Pour une pression de CO de l'ordre de la pression standard, ce quotient est bien inférieur à $K^\circ$ : **le sens direct est thermodynamiquement favorisé**. Cela ne constitue pas à lui seul une prévision de vitesse de réaction.

## Partie III — Le détatouage par laser

La première étape est de suivre l'énergie lumineuse jusqu'au pigment. La seconde consiste à évaluer ce qu'elle devient pendant le tir. La convention de phase imposée, $e^{j(\omega t-kx)}$, fixe tous les signes ; la conserver évite d'obtenir une onde qui s'amplifierait dans un milieu absorbant.

### III.A – Absorption de l'énergie du laser par les pigments

### Q20
> [!INDICATION]
> Classer les quatre équations en deux équations de divergence et deux équations de rotationnel. Spécialiser à la région vide où l'onde se propage.

#### Solution

Les équations locales dans cette région sans charges ni courants sont :

| Nom | Équation | Signification ici |
|---|---|---|
| Maxwell-Gauss | $\nabla\cdot\vec E=0$ | Pas de charge électrique locale |
| Maxwell-flux (Gauss magnétique) | $\nabla\cdot\vec B=0$ | Flux magnétique conservatif |
| Maxwell-Faraday | $\nabla\times\vec E=-\partial_t\vec B$ | Induction par variation du champ magnétique |
| Maxwell-Ampère | $\nabla\times\vec B=\mu_0\varepsilon_0\,\partial_t\vec E$ | Couplage au champ électrique variable |

Dans l'écriture avec sources $\rho$ et $\vec j$, Maxwell-Gauss a pour second membre $\rho/\varepsilon_0$, et Maxwell-Ampère comporte en plus le terme $\mu_0\vec j$. **Ce sont les termes de sources matérielles qui sont nuls ici, pas les dérivées temporelles des champs.**

### Q21
> [!INDICATION]
> Chercher une équation ne contenant plus $\vec B$. Quelle dérivation spatiale de Maxwell-Faraday fait apparaître le membre de gauche de Maxwell-Ampère ?

> [!INDICATION]
> Dans l'identité du double rotationnel fournie, simplifier le gradient de la divergence avant de conclure sur le signe du laplacien.

#### Solution

On prend le rotationnel de l'équation de Maxwell-Faraday. Les dérivations spatiale et temporelle commutent pour les champs réguliers considérés :

$$\nabla\times(\nabla\times\vec E)=-\partial_t(\nabla\times\vec B).$$

Maxwell-Ampère transforme le membre de droite en $-\mu_0\varepsilon_0\,\partial_t^2\vec E$. À gauche, l'identité du formulaire donne $\nabla(\nabla\cdot\vec E)-\Delta\vec E$. Maxwell-Gauss annule le premier terme. Il vient donc $-\Delta\vec E=-\mu_0\varepsilon_0\,\partial_t^2\vec E$, soit

$$\boxed{\Delta\vec E-\frac{1}{c^2}\partial_t^2\vec E=\vec 0}.$$

On a reconnu la célérité $c=1/\sqrt{\mu_0\varepsilon_0}$.

### Q22
> [!INDICATION]
> Appliquer séparément les deux opérateurs de l'équation de propagation à l'exponentielle complexe. Donner ensuite un sens physique au choix du signe de $k$.

#### Solution

Le champ est uniforme dans un plan $x=\text{constante}$ : le laplacien se réduit à $\partial_x^2$.

Sur l'onde proposée, dériver par rapport à $x$ revient à multiplier par $-jk$ ; dériver par rapport à $t$ revient à multiplier par $j\omega$. Les dérivées secondes font donc apparaître $-k^2$ et $-\omega^2$.

L'équation de propagation exige $-k^2+\omega^2/c^2=0$ pour un champ non nul. Avec $\omega>0$, une phase $\omega t-kx$ qui se déplace vers $+x$ correspond à $k>0$. Ainsi,

$$\boxed{k=\frac{\omega}{c}}.$$

La vitesse de phase $\omega/k$ est bien la célérité dans le vide.

### Q23
> [!INDICATION]
> Travailler à pulsation fixée : quel coefficient de l'équation du vide est modifié par la réponse diélectrique ?

#### Solution

À la pulsation $\omega$, l'énoncé impose de remplacer $\varepsilon_0$ par $\varepsilon_0\varepsilon_r$ et de conserver $\mu_0$. Dans ce milieu homogène, l'équation harmonique devient

$$\Delta\underline{\vec E}+\mu_0\varepsilon_0\varepsilon_r\omega^2\underline{\vec E}=\vec 0.$$

Le calcul des dérivées de l'exponentielle ne suppose pas $k$ réel : on a encore $\partial_x^2\underline{\vec E}=-k^2\underline{\vec E}$. Puisque $\mu_0\varepsilon_0=1/c^2$, la relation de dispersion est

$$\boxed{k^2=\varepsilon_r\frac{\omega^2}{c^2}}.$$

> [!PIEGE]
> C'est le **carré complexe** $k^2$, et non le carré du module $|k|^2$, qui provient de la double dérivation.

### Q24
> [!INDICATION]
> Développer l'exposant $-jkx$ en remplaçant $k$ par la forme donnée. Séparer le facteur réel de celui qui ne fait que varier la phase.

#### Solution

Le produit $(-j)(-j)$ vaut $-1$. Par conséquent,

$$e^{j(\omega t-kx)}=e^{-k''x}e^{j(\omega t-k'x)}.$$

Le champ physique a une phase gouvernée par $k'$ et une amplitude $E_0e^{-k''x}$. Si $k''>0$, celle-ci est divisée par $e$ sur une distance $1/k''$. **L'onde est atténuée au cours de sa propagation vers $+x$.**

Le flux d'énergie étant quadratique en amplitude, son facteur d'atténuation est $e^{-2k''x}$. Dans le modèle de l'onde plane, il n'y a pas d'étalement géométrique du faisceau : la perte de flux correspond à de l'énergie transférée au milieu.

### Q25
> [!INDICATION]
> Comparer les parties imaginaires dans la relation de Q23, sans avoir à extraire une racine carrée complexe.

#### Solution

Le développement de $(k'-jk'')^2$ a pour partie réelle $k'^2-k''^2$ et pour partie imaginaire $-2k'k''$. Si $\varepsilon_r$ est réel positif, le membre de droite de Q23 est réel. Ainsi $k'k''=0$, et l'hypothèse stricte $k'>0$ impose

$$\boxed{k''=0}.$$

Le facteur d'atténuation de Q24 vaut alors 1 : **le milieu est transparent au sens de l'absence d'absorption à cette pulsation**. Il n'est pas pour autant identique au vide : la phase se propage à $c/\sqrt{\varepsilon_r}$, et une interface peut réfléchir une partie de l'onde.

### Q26
> [!INDICATION]
> Distinguer les deux milieux : dans lequel veut-on perdre le moins d'énergie possible, et dans lequel veut-on en déposer ? Quel est celui dont le coefficient est supposé peu sélectif en longueur d'onde ?

#### Solution

Le faisceau traverse les tissus avant de déposer de l'énergie dans le **pigment**. Puisque l'absorption du noir varie peu avec la longueur d'onde dans le domaine considéré, on cherche une **zone de faible absorption commune** à la mélanine, à l'oxyhémoglobine et à l'eau.

Dans le modèle d'une couche homogène d'épaisseur $d$, la fraction du flux transmise, en l'absence de réflexion, vaut $e^{-2k''_{\mathrm{peau}}d}$. La figure 5 indique comment les coefficients des différents constituants varient avec la longueur d'onde.

L'absorption de l'oxyhémoglobine chute vers $700\,\mathrm{nm}$. Celle de la mélanine diminue vers les grandes longueurs d'onde, tandis que celle de l'eau remonte nettement vers $1300\,\mathrm{nm}$. **On retient donc une fenêtre approximative de $700$ à $1300\,\mathrm{nm}$, avec un compromis favorable entre $1000$ et $1250\,\mathrm{nm}$.**

À $1064\,\mathrm{nm}$, les coefficients de la mélanine et de l'oxyhémoglobine sont de l'ordre de $10\,\mathrm{cm^{-1}}$ et celui de l'eau est de l'ordre de $1\,\mathrm{cm^{-1}}$. Le pigment noir reste fortement absorbant, avec $5\times10^4\,\mathrm{m^{-1}}=500\,\mathrm{cm^{-1}}$. Les courbes donnent un choix qualitatif de fenêtre. Une transmission chiffrée demanderait le coefficient effectif de la peau.

### Q27
> [!INDICATION]
> Un spectre d'absorption indique la lumière soustraite à la lumière blanche. Pour savoir ce que voit l'œil, faut-il chercher seulement le pic le plus élevé ?

#### Solution

Pour chaque jeu de la figure 6, on repère dans le visible les bandes fortement absorbées et celles que l'encre peut encore renvoyer sous lumière blanche. En première approximation, la teinte observée est complémentaire de la teinte absorbée.

| Jeu | Lecture des spectres | Teintes des encres |
|---|---|---|
| a | Pic dans le bleu, vers $450\,\mathrm{nm}$. Le vert et le rouge sont mieux préservés. | Jaune (P.Y.83, P.Y.106) et orange (P.O.13) |
| b | Forte absorption dans le bleu-vert ou le vert, vers $500$ à $550\,\mathrm{nm}$. Le rouge est peu absorbé au-delà de $600\,\mathrm{nm}$. | Rouge, jusqu'au magenta (P.R.122) |
| c | P.V.23 absorbe surtout dans le vert, autour de $520\,\mathrm{nm}$. Les trois autres courbes absorbent surtout dans l'orange et le rouge, entre environ $600$ et $730\,\mathrm{nm}$, et préservent davantage le bleu ou le vert. | Violet (P.V.23), vert (P.G.7) et bleu (P.B.15a, P.B.15b) |

Les références de pigments de la légende permettent de distinguer les teintes proches du jeu c, dont les bandes d'absorption se recouvrent en partie.

### Q28
> [!INDICATION]
> Comparer les exigences spectrales de deux pigments différents, puis ajouter la contrainte imposée par la peau.

#### Solution

Une longueur d'onde convenant pour un pigment peut se situer dans un minimum d'absorption d'un autre. Le premier reçoit alors de l'énergie tandis que le second est peu affecté. **Un tatouage multicolore peut donc nécessiter plusieurs longueurs d'onde**, ciblant successivement différents pigments. Chaque choix reste soumis à la contrainte de sélectivité par rapport aux tissus ; augmenter simplement l'énergie d'un faisceau mal absorbé par le pigment n'assure pas cette sélectivité.

### Q29
> [!INDICATION]
> Écrire la relation de structure en complexes avec le vecteur d'onde complet. Ne prendre la partie réelle qu'après avoir multiplié par $k'-jk''$.

> [!INDICATION]
> Vérifier séparément la direction du produit vectoriel et le signe du terme issu du produit de deux facteurs imaginaires.

#### Solution

Avec $\phi=\omega t-k'x$, le champ électrique complexe s'écrit $E_0e^{-k''x}e^{j\phi}\vec u_y$. La relation de structure, qui découle de Maxwell-Faraday, est

$$\underline{\vec B}=\frac{\underline{\vec k}\times\underline{\vec E}}{\omega}.$$

Le produit $\vec u_x\times\vec u_y$ donne $+\vec u_z$. On multiplie donc le champ scalaire par $(k'-jk'')/\omega$, puis on utilise

$$\operatorname{Re}\big[(k'-jk'')(\cos\phi+j\sin\phi)\big]=k'\cos\phi+k''\sin\phi.$$

Le champ réel vaut finalement

$$\vec B=e^{-k''x}\frac{E_0}{\omega}(k'\cos\phi+k''\sin\phi)\vec u_z.$$

En identifiant le coefficient de chaque fonction trigonométrique :

$$\boxed{\vec B_{0,1}=(E_0k'/\omega)\,\vec u_z}$$

$$\boxed{\vec B_{0,2}=(E_0k''/\omega)\,\vec u_z}.$$

Le terme en sinus est en quadrature avec le champ électrique ; il disparaît si le milieu est sans pertes.

### Q30
> [!INDICATION]
> Calculer le produit vectoriel des champs **réels**. Parmi les produits trigonométriques obtenus, lesquels ont une moyenne non nulle ?

#### Solution

Dans le modèle non magnétique du sujet, $\vec\Pi=\vec E\times\vec B/\mu_0$. La direction du produit est $\vec u_y\times\vec u_z=\vec u_x$. En regroupant les termes de Q29, la composante instantanée vaut

$$
\Pi_x=\frac{E_0^2}{\mu_0\omega}e^{-2k''x}
\left(k'\cos^2\phi+k''\sin\phi\cos\phi\right).
$$

À position fixée, la moyenne de $\cos^2\phi$ sur une période optique vaut $1/2$, celle de $\sin\phi\cos\phi$ vaut zéro. Il vient

$$\boxed{\langle\vec\Pi(x)\rangle=\frac{k'E_0^2}{2\mu_0\omega}e^{-2k''x}\,\vec u_x}.$$

Le flux moyen est positif dans le sens de propagation puisque $k'>0$. Sa norme, notée dans la suite $\mathcal I(x)$, s'exprime en $\mathrm{W\,m^{-2}}$.

> [!PIEGE]
> Il ne faut pas multiplier les moyennes des champs, toutes deux nulles. C'est la moyenne du **produit** qui mesure le transport net d'énergie.

### Q31
> [!INDICATION]
> Dessiner deux faces normales à $Ox$. La différence des flux est une puissance en watts ; par quelle grandeur faut-il la diviser pour obtenir le dépôt local demandé ?

#### Solution

Le cylindre a une section $S$ et une épaisseur $\mathrm dx$. La puissance moyenne qui franchit la face d'entrée est $S\mathcal I(x)$, et celle qui franchit la face de sortie $S\mathcal I(x+\mathrm dx)$. Le flux est tangent à la paroi latérale. Sur une période, l'énergie électromagnétique stockée dans le volume n'a pas de variation nette : la différence des puissances est cédée au pigment.

Au premier ordre en $\mathrm dx$,

$$p_v(x)S\,\mathrm dx=-S\frac{\mathrm d\mathcal I}{\mathrm dx}\,\mathrm dx.$$

La dérivée du facteur exponentiel fait apparaître $-2k''$. On obtient une relation utile indépendamment de l'expression du champ à l'entrée :

$$\boxed{p_v(x)=2k''\mathcal I(x)}.$$

En remplaçant $\mathcal I(x)$ par la norme trouvée en Q30, on retrouve bien

$$p_v(x)=\frac{k'k''}{\omega\mu_0}e^{-2k''x}E_0^2.$$

> [!METHODE]
> Le contrôle d'unité traduit le bilan : un coefficient en $\mathrm{m^{-1}}$ multiplié par un flux en $\mathrm{W\,m^{-2}}$ donne une source en $\mathrm{W\,m^{-3}}$. Le signe doit être positif dans un milieu absorbant.

### Q32
> [!INDICATION]
> Chercher la longueur sur laquelle le **flux d'énergie** est divisé par $e$. La comparer à l'épaisseur du pigment, plutôt qu'à la longueur d'onde du laser.

#### Solution

Selon Q31, $p_v(x)/p_v(0)=e^{-2k''x}$. La longueur d'atténuation de la puissance est donc $1/(2k'')$, soit $10\,\mu\mathrm m$ avec les données du laser à $1064\,\mathrm{nm}$. Le pigment n'en occupe qu'un dixième.

Plus précisément, $2k''L_p=0{,}10$ et $e^{-0{,}10}\simeq0{,}905$. **Le dépôt volumique à la face arrière diffère de moins de $10\,\%$ de celui à l'entrée.** On peut donc utiliser une source uniforme pour estimer la température, sans prétendre qu'elle est rigoureusement constante. Ce raisonnement concerne l'enveloppe d'énergie ; il n'exige pas que la phase du champ soit identique aux deux faces.

### III.B – Destruction du pigment noir

Le second bilan porte sur l'énergie **interne** du milieu. Le terme optique établi en Q31 devient un terme source pour la thermique. Il faut ensuite vérifier si l'énergie a le temps de diffuser pendant l'impulsion.

### Q33
> [!INDICATION]
> Identifier une densité de flux, et non une puissance totale. Vérifier le signe de la loi sur un exemple où la température croît avec $x$.

#### Solution

Dans un matériau isotrope, la densité de flux de chaleur est opposée au gradient de température. En géométrie unidimensionnelle,

$$\boxed{\vec j_{\mathrm{th}}=-\lambda_p\,\frac{\partial T}{\partial x}\,\vec u_x}.$$

| Grandeur | Interprétation | Unité SI |
|---|---|---|
| $\vec j_{\mathrm{th}}$ | Densité vectorielle de flux thermique | $\mathrm{W\,m^{-2}}$ |
| $\lambda_p$ | Conductivité thermique du pigment | $\mathrm{W\,m^{-1}\,K^{-1}}$ |
| $T$ | Température | $\mathrm K$ |
| $x$ | Abscisse | $\mathrm m$ |
| $\partial T/\partial x$ | Gradient de température selon $x$ | $\mathrm{K\,m^{-1}}$ |
| $\vec u_x$ | Vecteur unitaire de l'axe | Sans dimension |

Si la température croît vers $+x$, le côté droit est plus chaud et le flux pointe vers $-x$ : le signe négatif est nécessaire.

### Q34
> [!INDICATION]
> Reprendre la tranche de Q31, mais changer la grandeur stockée. Quels apports peuvent augmenter l'énergie interne de cette tranche ?

> [!INDICATION]
> La puissance laser est donnée par unité de **volume** ; le flux conductif est donné par unité de **surface**. Les convertir en watts avant de les additionner.

#### Solution

La tranche de section constante $S$ et d'épaisseur $\mathrm dx$ a une masse $\rho_p S\,\mathrm dx$. Pour le solide immobile aux propriétés constantes, sa variation d'énergie interne par unité de temps est $\rho_p c_p S\,\mathrm dx\,\partial_tT$.

Notons $j_x$ la composante axiale du flux thermique. En l'absence de flux latéral, la puissance thermique nette reçue par conduction vaut $Sj_x(x)-Sj_x(x+\mathrm dx)$. Il s'y ajoute la puissance lumineuse absorbée $p_vS\,\mathrm dx$. Après division par le volume et passage à la limite, on obtient

$$\rho_p c_p\,\partial_tT=-\partial_x j_x+p_v.$$

Avec $j_x=-\lambda_p\,\partial_xT$ et $\lambda_p$ uniforme :

$$\boxed{\rho_p c_p\,\partial_tT=\lambda_p\,\partial_x^2T+p_v}.$$

L'équation de l'énoncé comporte une coquille sur la masse volumique. Il faut lire $\rho_p$, notation des données pour la **masse volumique du pigment**. Tous les termes de cette équation sont des puissances volumiques.

### Q35
> [!INDICATION]
> Après le tir, supprimer la source. Estimer chaque dérivée par le rapport d'une variation typique à l'échelle de temps ou de longueur appropriée.

#### Solution

Après l'impulsion, l'équation devient $\partial_tT=D\,\partial_x^2T$, où la diffusivité vaut $D=\lambda_p/(\rho_p c_p)$.

Si la variation thermique caractéristique est $\Delta T$ sur une distance $d$, le terme temporel est d'ordre $\Delta T/\tau$ et le terme de diffusion d'ordre $D\Delta T/d^2$. L'amplitude $\Delta T$ s'élimine :

$$\boxed{\tau_{\mathrm{diff}}\sim\frac{d^2}{D}=\frac{\rho_p c_p d^2}{\lambda_p}}.$$

Avec $c_p=2{,}5\times10^3\,\mathrm{J\,kg^{-1}\,K^{-1}}$, la diffusivité vaut $2{,}0\times10^{-5}\,\mathrm{m^2\,s^{-1}}$. Pour $d=1\,\mu\mathrm m$, longueur caractéristique du grain, le temps est **de l'ordre de $50\,\mathrm{ns}$**.

> [!PIEGE]
> Il s'agit d'une échelle de diffusion, pas du temps exact pour perdre 50 % de l'énergie. Un temps de demi-refroidissement précis dépendrait aussi des conditions d'échange aux limites.

### Q36
> [!INDICATION]
> Comparer des temps caractéristiques ou, de façon équivalente, estimer la distance sur laquelle la chaleur diffuse pendant le tir.

#### Solution

La durée du tir est $\tau_{\mathrm{imp}}\sim1\,\mathrm{ns}$ contre $\tau_{\mathrm{diff}}\sim50\,\mathrm{ns}$. Leur rapport est d'environ $0{,}02$. De façon équivalente, la longueur de diffusion pendant le tir est de l'ordre de

$$\sqrt{D\tau_{\mathrm{imp}}}\sim 0{,}14\,\mu\mathrm m,$$

nettement plus petite que le grain. **L'énergie a peu de temps pour quitter le pigment pendant l'impulsion** : on peut négliger la diffusion pour estimer l'élévation de température à cet instant. Cela n'autorise pas à la négliger pour le refroidissement ultérieur.

### Q37
> [!INDICATION]
> Parmi les termes de l'équation de Q34, conserver pendant le tir le stockage d'énergie et le mécanisme qui l'alimente.

#### Solution

En négligeant le transport conductif sur cette courte durée, le bilan local se réduit à

$$\boxed{\rho_p c_p\,\partial_tT\simeq p_v}.$$

Selon Q32, $p_v$ peut être pris uniforme dans l'espace ; la température initiale est elle aussi uniforme. Tous les points subissent donc la même élévation de température dans le modèle. Pour un dépôt constant pendant $\tau_{\mathrm{imp}}$, elle vaut

$$\Delta T\simeq\frac{p_v\tau_{\mathrm{imp}}}{\rho_p c_p}.$$

Il reste à déterminer l'énergie **absorbée par unité de volume**, et non la seule énergie qui arrive par unité de surface.

### Q38
> [!INDICATION]
> Relier la fluence au flux de Poynting à l'entrée en intégrant sur la durée de l'impulsion. Utiliser Q31 sous la forme qui ne fait pas intervenir explicitement $E_0$.

> [!INDICATION]
> Distinguer « traverse la face d'entrée » et « est absorbé ». Un contrôle indépendant consiste à comparer l'énergie qui traverse la première face à celle qui ressort par la dernière.

#### Solution

Appelons $\mathcal F$ la fluence **entrant dans le pigment**. La définition donnée équivaut à

$$\mathcal F=\int_{\mathrm{impulsion}}\mathcal I(0,t)\,\mathrm dt.$$

En prenant $p_v$ égal à sa valeur à l'entrée, approximation de Q32, Q31 donne $p_v(t)\simeq2k''\mathcal I(0,t)$. On intègre ensuite l'équation thermique de Q37. Il vient

$$\boxed{\Delta T\simeq\frac{2k''\mathcal F}{\rho_p c_p}}.$$

La durée du tir n'apparaît plus : à fluence donnée, elle fixe la puissance pendant le tir, mais non l'énergie totale introduite. Elle a en revanche été essentielle pour justifier l'abandon de la diffusion.

Les conversions déterminantes sont $5\,\mathrm{J\,cm^{-2}}=5\times10^4\,\mathrm{J\,m^{-2}}$ et $\rho_p c_p=2{,}5\times10^6\,\mathrm{J\,m^{-3}\,K^{-1}}$. L'énergie déposée par unité de volume vaut approximativement $2k''\mathcal F\simeq5\times10^9\,\mathrm{J\,m^{-3}}$. On trouve **une élévation d'environ $2000\,\mathrm K$**. En ajoutant la température initiale de $30\,^\circ\mathrm C$ :

$$\boxed{T_f\simeq2030\,^\circ\mathrm C\ \text{soit environ }2300\,\mathrm K}.$$

**Contrôle par les deux faces.** Si l'on conserve l'exponentielle de Q31, la fraction d'énergie absorbée par le grain est $1-e^{-2k''L_p}\simeq0{,}095$. Pour une section $S$, la chaleur reçue est alors $S\mathcal F(1-e^{-2k''L_p})$ et la capacité thermique du grain est $\rho_p c_p SL_p$. Leur quotient donne une élévation moyenne d'environ $1900\,\mathrm K$, proche de l'estimation à source uniforme. Considérer que toute la fluence entrante est absorbée aurait en revanche surestimé l'échauffement d'environ un facteur dix.

**Portée du résultat.** La valeur calculée prend la fluence annoncée pour celle franchissant la face d'entrée du grain ; les pertes éventuelles dans la peau et à l'interface ne sont pas chiffrées. Surtout, à une telle température, le modèle d'un pigment intact, de propriétés indépendantes de $T$, sans changement d'état ni fragmentation, ne décrit plus fidèlement la cible. Le calcul met en évidence la concentration d'énergie, non une température clinique prédite. L'énoncé indique qu'une onde de choc liée à la formation d'un plasma joue souvent le rôle principal dans la destruction du pigment.

## Bilan

Trois démarches du sujet sont transposables :

1. **Résoudre un mouvement par phases.** Établir le moment moteur à partir de sa répartition réelle, résoudre jusqu'à l'événement géométrique, puis transmettre angle et vitesse à la phase suivante. L'équilibre statique ne donne ni le seuil dynamique ni la vitesse à la coupure.
2. **Tester le signe avant de calculer.** Une réaction endothermique doit voir sa constante augmenter avec $T$ ; un milieu absorbant doit recevoir une puissance volumique positive. Ces deux tests détectent respectivement un signe erroné dans Van't Hoff ou dans un bilan de flux.
3. **Comparer les échelles avant de simplifier.** $2k''L_p$ contrôle l'uniformité du dépôt lumineux ; $\tau_{\mathrm{imp}}/\tau_{\mathrm{diff}}$ contrôle le confinement thermique. Ces deux petits paramètres répondent à deux questions différentes. Ce n'est qu'après les avoir évalués que l'on peut passer du flux de Poynting à une température de grain.
