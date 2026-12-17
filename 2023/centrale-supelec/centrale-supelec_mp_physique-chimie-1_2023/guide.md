# Centrale-Supélec MP — Physique-chimie 1 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/cc4a2a4d507c49f826b209f91b8688bf46a9da98#diff-54f78fb12a2f6b4894d1e6b2c28d67e3ab7af7d8f225329a0c7aed7921834196) |

## Présentation du sujet

**41 questions, 4 heures, calculatrice autorisée.** Les deux parties sont indépendantes. La première demande si une diminution de $1{,}8\,\%$ du rayonnement intercepté par la Terre pourrait être obtenue par des modules placés entre la Terre et le Soleil. Il faut successivement déterminer ce que ferait la lumière, où se placerait un module, s'il y resterait et quelle masse lancer. La seconde prend comme critère le confort des occupants d'une résidence : on ne peut compter comme économie de chauffage une économie obtenue en laissant certains appartements trop froids.

**Parcours conseillé.** Dans la partie I, Q2–Q5, Q10–Q14 et Q18–Q20 s'appuient sur des outils de cours : symétrie sphérique, changement de référentiel, oscillateur, Euler, maille, électrolyse. La stabilité des points triangulaires en Q6 ne doit pas bloquer la suite. Dans la partie II, conserver le résultat de Q25, puis le profil obtenu en Q28 : ils resservent respectivement pour dimensionner l'isolation et la PAC, et pour étudier l'équilibrage. Avec moins de six minutes en moyenne par question, une lecture graphique gagne à être donnée avec la précision permise par les graduations.

Les indications peuvent se lire avant d'ouvrir chaque solution.

## Partie I — Installer un écran solaire dans l'espace ?

L'écran n'a pas besoin d'absorber l'énergie : il peut dévier les rayons hors du disque terrestre. Sa conception doit donc satisfaire deux conditions différentes : agir sur la lumière et rester à une position appropriée malgré l'action de cette même lumière.

**I.A – Préliminaires**

### Q1
> [!INDICATION]
> Suivre un rayon qui entre dans la lentille à une hauteur quelconque. Où coupe-t-il le plan du disque terrestre ?

> [!INDICATION]
> Si toutes les hauteurs sont multipliées par un même facteur, chercher par quel facteur est multipliée la surface éclairée. La lentille transparente ne réduit pas la puissance totale du faisceau.

#### Solution

Prenons une Terre vue comme un disque de rayon $R_T$ et un faisceau solaire parallèle à l'axe, uniforme sur ce disque. Une lentille mince divergente dévie les rayons vers l'extérieur ; on néglige les pertes, la diffraction et la taille apparente du Soleil. Pour un rayon entrant à la hauteur $b$, l'angle de sortie, en approximation paraxiale, est $-b/f'$. La hauteur dans le plan terrestre est donc

$$b_T=b\left(1-\frac{l}{f'}\right).$$

Sans écran, la Terre recueille toute la puissance incidente sur un disque de rayon $R_T$. Avec écran, cette même puissance est répartie uniformément sur un disque de rayon $R_T(1-l/f')$, plus grand. Les rayons qui ne traversent pas le diaphragme continuent tout droit et restent hors du disque terrestre. Le rapport des puissances reçues est donc **l'inverse du rapport des aires** :

$$\frac{P}{P_0}=\left(1-\frac{l}{f'}\right)^{-2}.$$

En imposant $P/P_0=1-\mu$, on trouve

$$\boxed{f'=\frac{l}{1-1/\sqrt{1-\mu}}\simeq-1{,}6\times10^{11}\ \mathrm m.}$$

> [!METHODE]
> Vérifier à la fois le signe et l'échelle. Pour $\mu\ll1$, la focale est voisine de $-2l/\mu$ : une faible baisse de puissance exige seulement un très léger élargissement du faisceau. Le signe négatif correspond au modèle divergent choisi. Le rayon angulaire réel du Soleil, $R_S/D$, n'est pas négligeable devant $R_T/l$ ; la valeur obtenue n'est pas une prescription optique précise pour le nuage.

### Q2
> [!INDICATION]
> Séparer les deux rôles de la symétrie : fixer la direction du champ, puis permettre de le sortir de l'intégrale de flux.

#### Solution

Tout plan contenant $O$ et le point d'observation est un plan de symétrie de la distribution de masse. Le champ appartient à chacun de ces plans ; il est donc radial. Une rotation autour de $O$ laisse la distribution inchangée : la composante radiale ne dépend que de $r$.

Sur la sphère de rayon $r\ge R$, la normale sortante est $\vec e_r$. La loi de Gauss pour la gravitation donne

$$\oint\vec{\mathcal G}\cdot\mathrm d\vec S=-4\pi G M_{\text{intérieur}}.$$

Ici $M_{\text{intérieur}}=M$ et l'intégrale vaut $4\pi r^2\mathcal G_r$. Le signe négatif est celui d'une attraction. Pour le potentiel **par unité de masse**, on intègre la relation $\mathrm dV/\mathrm dr=-\mathcal G_r$, depuis l'infini. Finalement,

$$\boxed{\vec{\mathcal G}=-\frac{GM}{r^2}\vec e_r,}$$

$$\boxed{V=-\frac{GM}{r}.}$$

> [!PIEGE]
> La loi en $1/r^2$ avec la masse **totale** n'a été obtenue qu'à l'extérieur. Elle ne s'applique pas telle quelle au centre d'une planète.

### Q3
> [!INDICATION]
> En mouvement circulaire uniforme, comparer la composante normale de l'accélération au champ calculé en Q2.

#### Solution

Dans un référentiel galiléen où l'astre est supposé fixe, l'accélération d'un mobile sur l'orbite circulaire est dirigée vers le centre et a pour norme $r\omega^2$. La gravitation est sa seule cause. La masse $m$ du mobile s'élimine du principe fondamental :

$$r\omega^2=\frac{GM}{r^2}.$$

On obtient **$\omega=\sqrt{GM/r^3}$**. Dans la suite, c'est le mouvement relatif circulaire de deux masses qui fixe la vitesse du repère tournant : il faut alors employer la masse totale $M_S+M_T$ comme indiqué dans l'énoncé. La période de ce repère sera $2\pi/\omega$.

**I.B – Les points de Lagrange**

### Q4
> [!INDICATION]
> Un point immobile dans le repère tournant n'est pas immobile dans le repère galiléen. Faire le bilan dans un seul de ces deux repères.

> [!INDICATION]
> Examiner la composante verticale avant de développer les distances aux deux astres.

#### Solution

Dans le repère en rotation uniforme, un point au repos ne subit pas de force de Coriolis. Il faut en revanche tenir compte de la force d'inertie d'entraînement, dirigée vers l'extérieur de l'axe. Par unité de masse, elle vaut $\omega^2(x\vec e_x+y\vec e_y)$. Les deux attractions sont dirigées vers les astres, tous deux dans le plan $z=0$. Hors de ce plan, leurs composantes verticales s'ajoutent au lieu de se compenser. **Tout point de Lagrange appartient donc au plan orbital.**

Les vecteurs reliant les astres au point $L$ ont pour composantes horizontales $(x-(1-a)D,y)$ depuis la Terre et $(x+aD,y)$ depuis le Soleil.

Appelons $d_T$ et $d_S$ leurs normes. Le champ d'une masse $m_0$, à la position relative $\vec r$, est $-Gm_0\vec r/\|\vec r\|^3$. En projetant l'équilibre et en utilisant $\omega^2/(GM)=1/D^3$, on trouve

$$
\begin{aligned}
0&=-\frac{a(x-(1-a)D)}{d_T^3}-\frac{(1-a)(x+aD)}{d_S^3}+\frac{x}{D^3},\\
0&=-\frac{ay}{d_T^3}-\frac{(1-a)y}{d_S^3}+\frac{y}{D^3}.
\end{aligned}
$$

Ce sont les deux lignes de (I.1), puisque $d_T^2=(x-(1-a)D)^2+y^2$ et $d_S^2=(x+aD)^2+y^2$.

### Q5
> [!INDICATION]
> Réfléchir le point par rapport à la droite joignant les deux masses. Quelles distances changent ?

#### Solution

La réflexion envoie $(x,y)$ sur $(x,-y)$ sans déplacer ni la Terre ni le Soleil. Les dénominateurs de Q4 ne changent pas. Dans la projection sur $x$, rien d'autre ne change ; dans celle sur $y$, tous les termes sont multipliés par $-1$. Un zéro des deux équations est ainsi envoyé sur un zéro des deux équations. **L'ensemble des points est symétrique par rapport à $(Ax)$.**

Il ne faut pas en conclure qu'ils forment tous des paires distinctes : les points sur l'axe sont leurs propres symétriques. Il n'y a pas non plus de raison de trouver une symétrie échangeant les deux astres, de masses différentes.

### Q6
> [!INDICATION]
> Sur l'axe, chercher un point stationnaire dans chacun des trois intervalles séparés par les astres. Hors de l'axe, exploiter le fait que la deuxième équation peut être divisée par $y$.

> [!INDICATION]
> Pour la stabilité, se demander quelle force, nulle à l'équilibre, réapparaît dès qu'une perturbation met le mobile en mouvement. Bien distinguer les deux valeurs de $a$.

#### Solution

Les points recherchés annulent le gradient de l'énergie potentielle effective. Sur l'axe, entre deux singularités ou à l'extérieur des deux, la composante axiale de l'accélération effective est strictement croissante : le terme centrifuge a une pente positive et chaque terme gravitationnel axial aussi. Les limites aux bornes donnent un zéro par intervalle. Le zéro entre les deux astres est $L_1$ ; au-delà de la Terre, c'est $L_2$ ; de l'autre côté du Soleil, c'est $L_3$.

Hors de l'axe, soustraire de la première équation de Q4 la seconde multipliée par $x/y$ laisse un terme proportionnel à $d_T^{-3}-d_S^{-3}$. Les distances sont égales, puis la seconde équation donne leur valeur $D$. Les points forment des triangles équilatéraux de base $ST$. Leur abscisse est celle du milieu de $ST$, soit $(1/2-a)D$.

**Placement sur A.** Les cols se situent sur l'axe, de part et d'autre des deux puits du Soleil et de la Terre et entre eux. Pour $a=0{,}1$, les zéros calculés donnent les abscisses $x/D$ suivantes :

| Point | $L_3$ | $L_1$ | $L_2$ |
|---|---:|---:|---:|
| $x/D$ | $-1{,}04$ | $0{,}61$ | $1{,}26$ |

Les deux maxima hors de l'axe sont à l'intérieur des courbes fermées de plus haut niveau. Placer $L_4$ et $L_5$ à l'abscisse $0{,}40$, aux ordonnées respectives $+0{,}866$ et $-0{,}866$, en unités de $D$.

**Stabilité.** Les points colinéaires sont des cols du potentiel effectif. Les points triangulaires sont des maxima dans le plan. Pour préciser ce qu'implique cette géométrie en présence de Coriolis, notons $H$ la matrice des dérivées secondes de $-E_p/m$ par rapport à $x,y$. Les équations linéarisées pour un écart $(X,Y)$ sont

$$
\begin{aligned}
\ddot X-2\omega\dot Y&=H_{xx}X+H_{xy}Y,\\
\ddot Y+2\omega\dot X&=H_{xy}X+H_{yy}Y.
\end{aligned}
$$

En cherchant des écarts proportionnels à $e^{\lambda t}$, le déterminant donne le polynôme en $\lambda^2$ de terme constant $\det H$ et de coefficient de $\lambda^2$ égal à $4\omega^2-\operatorname{tr}H$.

À un col, $\det H<0$ : une racine en $\lambda^2$ est positive, d'où **instabilité**.

Au sommet équilatéral, la différentiation des champs de Q4 donne $H_{xx}=3\omega^2/4$, $H_{yy}=9\omega^2/4$ et $H_{xy}=\pm3\sqrt3(1-2a)\omega^2/4$. L'équation devient

$$\lambda^4+\omega^2\lambda^2+\tfrac{27}{4}a(1-a)\omega^4=0.$$

Pour le vrai système Terre–Soleil, $27a(1-a)<1$ : les deux valeurs de $\lambda^2$ sont négatives et les petites oscillations restent bornées. Pour la carte, $27a(1-a)=2{,}43>1$ : il existe des modes à partie réelle positive. **Les points triangulaires sont donc linéairement stables dans le système réel, pas dans celui de la carte.**

> [!PIEGE]
> « Maximum de potentiel donc instabilité » est un raccourci injustifié ici. Le potentiel repère les équilibres, mais ne contient pas la force de Coriolis, qui dépend de la vitesse et ne travaille pas.

**I.C – Dynamique des flyers au voisinage de L1**

*I.C.1) Position de L1*

### Q7
> [!INDICATION]
> Quand la masse terrestre est nulle, rechercher à quelle distance du Soleil un corps libre a exactement la vitesse angulaire du repère.

#### Solution

Le petit paramètre est le rapport entre la masse terrestre et la **somme** des masses. Numériquement,

$$a=\frac{5{,}98\times10^{24}}{1{,}99\times10^{30}+5{,}98\times10^{24}}\simeq3{,}0\times10^{-6}.$$

Supprimer la masse terrestre supprime son terme de champ dans (I.2). En posant $\epsilon=\varepsilon/D$, l'équation se réduit à $(1-\epsilon)^{-2}=1-\epsilon$. La racine physique est $\epsilon=0$. De fait, dans le champ du Soleil seul, c'est à la distance $D$ que le mouvement circulaire est synchrone avec le repère. **La position limite sur le segment est celle de la Terre ; il n'existe plus de point $L_1$ isolé.** Toute longitude sur ce même cercle conviendrait en l'absence de la Terre.

### Q8
> [!INDICATION]
> Regrouper les termes solaires avant de développer : leurs termes constants s'annulent.

> [!INDICATION]
> Garder le terme terrestre même si son numérateur est petit. Son dénominateur tend lui aussi vers zéro.

#### Solution

En multipliant (I.2) par $D^2$, on obtient une équation sans dimension :

$$\frac{a}{\epsilon^2}=(1-a)\big[(1-\epsilon)^{-2}-1\big]+\epsilon.$$

Le développement $(1-\epsilon)^{-2}=1+2\epsilon+O(\epsilon^2)$ donne à droite $(3-2a)\epsilon$ au premier ordre. On équilibre ce terme avec $a/\epsilon^2$. Il en résulte $\epsilon^3\simeq a/(3-2a)$. À la précision des hypothèses, la distance est

$$\boxed{\varepsilon\simeq D(a/3)^{1/3}\simeq1{,}5\times10^9\ \mathrm m=1{,}5\times10^6\ \mathrm{km}.}$$

> [!METHODE]
> La racine cubique a une origine physique : l'attraction de la Terre varie comme $1/\varepsilon^2$, tandis que l'écart entre l'attraction solaire et l'entraînement varie au premier ordre comme $\varepsilon$. Le résultat, $1\,\%$ de $D$, valide l'hypothèse de départ.

### Q9
> [!INDICATION]
> La grandeur demandée est une distance à la Terre et non l'abscisse du point de Lagrange. Identifier d'abord le bon côté du puits terrestre.

#### Solution

Sur la coupe axiale, la force effective s'annule là où la tangente à la courbe d'énergie est horizontale. $L_1$ est le maximum axial **du côté du Soleil**, juste avant le puits terrestre ; le maximum de l'autre côté serait $L_2$. On doit lire deux abscisses en unités de $D$ et prendre leur différence :

$$\varepsilon_{\rm graphe}=D\left[\left(\frac{x}{D}\right)_T-\left(\frac{x}{D}\right)_{L_1}\right].$$

Sur la figure 2b, le maximum de gauche est à $x_{L_1}/D\simeq0{,}990$ et le puits terrestre à $x_T/D\simeq1{,}000$. La différence donne **$\varepsilon_{\text{graphe}}\simeq0{,}010D\simeq1{,}5\times10^9\ \mathrm m$**, en accord avec Q8.

*I.C.2) Dynamique des flyers au voisinage de L1*

### Q10
> [!INDICATION]
> Trier les termes par ce dont ils dépendent : vitesse transverse, distance à l'axe de rotation, ou distance à l'un des deux astres.

#### Solution

L'équation exprime l'accélération relative suivant $x$, en variables réduites. Restaurons mentalement le temps physique : le terme de Coriolis est $-2\vec\omega\times\vec v_{\rm rel}$. Sa projection suivant $x$ est $+2\omega v_{{\rm rel},y}$ ; c'est le terme $4\pi v'$ une fois le temps exprimé en années orbitales.

Le reste est proportionnel au déplacement $u$. La partie **$4\pi^2u$** vient de la variation de la force centrifuge. Le gradient axial de l'attraction d'une masse située à une distance $d$ fait intervenir $2Gm_0/d^3$. On reconnaît ainsi la **Terre** dans $8\pi^2au/\epsilon^3$ et le **Soleil** dans $8\pi^2(1-a)u/(1-\epsilon)^3$. Les signes positifs sont cohérents : un déplacement axial positif rend la résultante gravitationnelle et centrifuge plus positive.

> [!PIEGE]
> L'équation ne contient pas les attractions entières évaluées à $L_1$, mais leurs **variations**. Les termes d'ordre zéro ont déjà servi à définir l'équilibre.

### Q11
> [!INDICATION]
> La troisième équation contient-elle $u$, $v$ ou une de leurs dérivées ? Identifier ensuite le signe du coefficient de rappel.

#### Solution

Posons $C=a/\epsilon^3+(1-a)/(1-\epsilon)^3$. Ce coefficient est positif. L'équation $w''+(2\pi\sqrt C)^2w=0$ est celle d'un oscillateur harmonique libre. Sa solution est la somme d'un cosinus et d'un sinus de pulsation réduite $2\pi\sqrt C$, avec des amplitudes fixées par $w(0)$ et $w'(0)$.

Une période en $\tau$ vaut $1/\sqrt C$. Comme $\tau=\omega t/(2\pi)$, la période **en secondes** vaut

$$\boxed{T_z=\frac{2\pi}{\omega\sqrt C}.}$$

Q8 donne $a/\epsilon^3\simeq3$, et le terme solaire est proche de 1. Par conséquent $T_z$ vaut environ la moitié de la période orbitale, soit **six mois**. Ce mouvement est borné, non amorti. La stabilité obtenue concerne une perturbation normale au plan, pas une perturbation arbitraire.

### Q12
> [!INDICATION]
> Prendre comme état les trois positions et les trois vitesses réduites ; le système est fermé si leurs six dérivées s'expriment par cet état seul.

#### Solution

Les trois premières équations définissent les vitesses ; les trois suivantes reprennent les accélérations de (I.3) :

$$
\begin{aligned}
\frac{\mathrm du}{\mathrm d\tau}&=u_p,\\
\frac{\mathrm dv}{\mathrm d\tau}&=v_p,\\
\frac{\mathrm dw}{\mathrm d\tau}&=w_p,\\
\frac{\mathrm du_p}{\mathrm d\tau}&=4\pi v_p+4\pi^2Au,\\
\frac{\mathrm dv_p}{\mathrm d\tau}&=-4\pi u_p+4\pi^2Bv,\\
\frac{\mathrm dw_p}{\mathrm d\tau}&=-4\pi^2Cw.
\end{aligned}
$$

Il faut donc six conditions initiales. Les couplages de Coriolis portent sur les **vitesses** et ont des signes opposés, ce qui fournit un contrôle avant le passage au code.

### Q13
> [!INDICATION]
> Pour une seule fonction, écrire le développement à l'ordre un entre deux instants. Appliquer la même construction aux six composantes.

#### Solution

Soit $Y_n$ l'approximation de l'état à $\tau_n$. Le développement local s'écrit $Y(\tau_n+h)=Y(\tau_n)+hY'(\tau_n)+O(h^2)$. Le système de Q12 fournit immédiatement la dérivée $F(Y_n)$. En abandonnant le reste, on obtient la suite

$$Y_{n+1}=Y_n+hF(Y_n).$$

Par exemple, on avance $u$ de $h u_{p,n}$ et $u_p$ de $h(4\pi v_{p,n}+4\pi^2Au_n)$. On fait de même pour $v,w,v_p,w_p$, **sans injecter une valeur déjà mise à jour dans un autre second membre**. L'initialisation est l'état donné à $\tau=0$.

Le pas employé dans ces formules est sans dimension. Pour des échantillons séparés par $\Delta t$ secondes, il faudrait utiliser $h=\omega\Delta t/(2\pi)$. Le schéma est d'ordre un : à durée d'intégration fixée, il faut vérifier que le résultat se stabilise lorsqu'on réduit le pas.

### Q14
> [!INDICATION]
> Dans le squelette imposé, `arange` exclut sa borne droite. Accorder le pas, le nombre d'échantillons et le dernier indice écrit par la boucle.

#### Solution

Pour $N$ points avec la convention de `np.arange(0, tau_f, h)` du document, le pas à inscrire est `tau_f / N`. Les instants vont de $0$ à $(N-1)h$.

```python
import numpy as np

def resol(init, tau_f, N):
    global A, B, C
    h = tau_f / N
    tau = np.arange(0, tau_f, h)
    u = np.zeros(N); v = np.zeros(N); w = np.zeros(N)
    up = np.zeros(N); vp = np.zeros(N); wp = np.zeros(N)
    u[0], v[0], w[0], up[0], vp[0], wp[0] = init
    tau = tau[:N]

    p = 4 * np.pi
    k = 4 * np.pi**2
    for i in range(N - 1):
        u[i+1] = u[i] + h * up[i]
        v[i+1] = v[i] + h * vp[i]
        w[i+1] = w[i] + h * wp[i]
        up[i+1] = up[i] + h * (p * vp[i] + k * A * u[i])
        vp[i+1] = vp[i] + h * (-p * up[i] + k * B * v[i])
        wp[i+1] = wp[i] - h * k * C * w[i]
    return tau, u, v, w, up, vp, wp
```

Les tableaux séparent les indices $i$ et $i+1$, ce qui impose naturellement une évaluation simultanée des pentes au sens de Q13. Le découpage `tau[:N]` élimine un éventuel point de trop dû aux arrondis flottants. Si la borne finale doit figurer parmi les $N$ points, choisir `tau = np.linspace(0, tau_f, N)` et `h = tau_f / (N - 1)` pour $N\ge2$.

> [!METHODE]
> Un test simple consiste à partir de six zéros : l'état doit rester nul. Un départ purement vertical doit laisser $u$ et $v$ nuls. Pour contrôler l'amplitude verticale, comparer à Q11 : Euler explicite peut amplifier artificiellement un oscillateur si l'on intègre longtemps.

### Q15
> [!INDICATION]
> Distinguer le départ du voisinage de l'équilibre d'une simple oscillation autour de celui-ci. Le comportement vertical a déjà été déterminé sans simulation.

#### Solution

La figure 4 montre un départ depuis $L_1$ avec une vitesse non nulle. La coordonnée verticale $\gamma/\varepsilon$ atteint environ $3\times10^{-4}$ puis change de signe. Le flyer s'éloigne surtout dans le plan orbital, vers les $\alpha>0$ et $\beta<0$. À la fin du tracé, $\alpha/\varepsilon\simeq0{,}09$.

Pour expliquer l'éloignement dans le plan, cherchons un mode $(u,v)=(U,V)e^{ks}$, où $s=\omega t=2\pi\tau$. Les deux équations planes deviennent un système homogène :

$$
\begin{aligned}
(k^2-A)U-2kV&=0,\\
2kU+(k^2-B)V&=0.
\end{aligned}
$$

Une solution non nulle existe lorsque $(k^2-A)(k^2-B)+4k^2=0$. Ce polynôme du second degré en $k^2$ a pour terme constant $AB<0$, puisque $C\simeq4$, $A=1+2C$ et $B=1-C$.

Une valeur de $k^2$ est donc positive, l'autre négative. On dispose d'une exponentielle croissante, d'une décroissante et d'une oscillation plane.

Le départ dans le plan s'explique par l'excitation du mode croissant, alors que le mouvement vertical demeure borné dans le modèle de Q11. La linéarisation décrit le mouvement tant que l'écart à $L_1$ reste petit devant la distance à la Terre.

### Q16
> [!INDICATION]
> La figure donne une trajectoire spatiale. Lequel des trois mouvements a une période connue grâce à Q11 ? Repérer son premier maximum et son retour à zéro.

#### Solution

Le flyer part de $\gamma=0$ en montant. Selon Q11, $\gamma(t)=\gamma_{\max}\sin(2\pi t/T_z)$. Le maximum positif est atteint à $T_z/4$ et le retour à zéro à $T_z/2$. La trajectoire s'arrête avant le premier minimum vertical, à environ $0{,}8$ fois l'amplitude du côté négatif. On estime la durée au bout du tracé par

$$t\simeq\frac{\pi+\arcsin(0{,}8)}{2\pi}\,T_z\simeq0{,}65\,T_z.$$

La période vaut environ six mois, ce qui donne **environ quatre mois**. Cette estimation correspond à un écart horizontal de l'ordre de $0{,}1\varepsilon$ à la fin de la portion représentée.

> [!PIEGE]
> Le temps pour quitter le voisinage dépend de l'écart choisi pour en marquer la sortie. Le temps de multiplication par $e$ du mode instable, $1/(k_+\omega)\simeq23$ jours, donne seulement son échelle de croissance.

*I.C.3) Effet de la pression de radiation*

### Q17
> [!INDICATION]
> Examiner d'abord la force à l'ancienne position d'équilibre, puis déterminer dans quel sens il faut se déplacer pour créer la force compensatrice.

#### Solution

Le rayonnement pousse le flyer dans le sens de propagation de la lumière, du Soleil vers la Terre. En l'ancien $L_1$, le bilan des forces n'est donc plus nul. Il faut chercher un point où, en l'absence de lumière, la résultante serait dirigée **vers le Soleil**.

Le coefficient de $u$ dans l'équation axiale est positif. Une petite translation vers les $x$ décroissants crée précisément cette force compensatrice : l'attraction solaire augmente, l'attraction terrestre diminue et l'entraînement centrifuge diminue. Ainsi, **le nouvel équilibre est plus près du Soleil et plus loin de la Terre**. Pour un rapport surface/masse donné, la poussée augmente avec $R$ ; le déplacement nécessaire augmente lui aussi.

> [!PIEGE]
> La direction de la poussée n'est pas celle du déplacement du **point d'équilibre**. Cette distinction est particulièrement importante autour d'un équilibre axial instable.

**I.D – Fabrication des flyers**

*I.D.1) Le dioxyde de titane*

### Q18
> [!INDICATION]
> Compter des fractions de sites appartenant à la maille, et non simplement les sphères qu'on verrait sur un dessin.

#### Solution

Un site de sommet est partagé entre huit mailles ; un site de face entre deux ; un site intérieur appartient en entier à la maille. Les titanes contribuent pour huit huitièmes aux sommets et un au centre, soit **deux titanes**. Pour le motif conventionnel du rutile, les oxygènes sont deux à l'intérieur et quatre sur les faces de base, d'où **quatre oxygènes** après partage.

La population peut s'écrire $\mathrm{Ti_2O_4}$ à l'échelle de la maille, mais la formule statistique, rapport entier minimal, est bien $\mathrm{TiO_2}$. Il y a donc deux unités de formule dans le volume qui servira en Q19.

### Q19
> [!INDICATION]
> Partir de la masse d'une mole d'unités de formule. Combien de ces unités, et non combien de moles, tient dans une maille ?

#### Solution

L'unité de formule a pour masse molaire $47{,}9+2\times16{,}0=79{,}9\ \mathrm{g\,mol^{-1}}$. On divise par la constante d'Avogadro pour obtenir la masse d'une seule unité, et l'on multiplie par deux pour obtenir celle de la maille. La maille n'est pas cubique : sa base est carrée et sa hauteur est $c$.

$$
\begin{aligned}
V_{\rm maille}&=(459{,}4\times10^{-12})^2(295{,}9\times10^{-12})\ \mathrm{m^3},\\
m_{\rm maille}&=\frac{2\times79{,}9\times10^{-3}}{\mathcal N_A}\ \mathrm{kg}.
\end{aligned}
$$

Le rapport donne **$\rho\simeq4{,}25\times10^3\ \mathrm{kg\,m^{-3}}$**, soit $4{,}25\ \mathrm{g\,cm^{-3}}$. C'est la masse volumique du **solide compact**, pas encore celle de la couche poreuse.

*I.D.2) Synthèse du dioxyde de titane par anodisation*

### Q20
> [!INDICATION]
> Le titane passe du métal à l'état d'oxydation $+\mathrm{IV}$. En déduire le sens du transfert électronique avant d'équilibrer eau et hydrogène.

#### Solution

L'électrode de titane est reliée à la borne positive du générateur, qui en retire des électrons. Le titane y est oxydé : c'est **l'anode**. La contre-électrode de platine est **la cathode**, où les électrons permettent la réduction avec formation de dihydrogène. On peut équilibrer les deux réactions avec l'eau et les ions hydroxyde :

$$\mathrm{Ti}+4\,\mathrm{OH^-}\longrightarrow\mathrm{TiO_2}+2\,\mathrm{H_2O}+4\,e^-,$$

$$4\,\mathrm{H_2O}+4\,e^-\longrightarrow2\,\mathrm{H_2}+4\,\mathrm{OH^-}.$$

En additionnant, les électrons et les ions hydroxyde disparaissent, ainsi que deux molécules d'eau communes aux deux membres. Le bilan est **$\mathrm{Ti}+2\,\mathrm{H_2O}\longrightarrow\mathrm{TiO_2}+2\,\mathrm{H_2}$**. Il associe quatre électrons transférés à la formation d'une unité de formule. Une écriture des demi-équations avec des protons aboutit au même bilan.

### Q21
> [!INDICATION]
> La grandeur demandée est une masse divisée par le volume **extérieur** de la couche, vides compris. Quelle mesure sur une vue de dessus remplace une mesure de volume pour des tubes droits ?

#### Solution

Supposons les tubes perpendiculaires au support, de hauteur uniforme $H$, avec des parois compactes assimilées au rutile. On néglige les fonds de tubes et la masse du fluide dans les vides. Si les parois occupent une fraction $\phi$ de l'aire en coupe, le volume solide sur une aire $S_v$ est $\phi S_vH$. La masse volumique apparente vaut donc

$$\boxed{\rho_{\rm nano}=\phi\,\rho.}$$

Une façon d'obtenir $\phi$ consiste à compter $n$ tubes sur $S_v$, en pondérant les tubes coupés par le bord de l'image. Pour des diamètres à peu près uniformes, la section solide d'un tube est celle d'une couronne, $\pi(d_o^2-d_i^2)/4$. On multiplie par $n$ et on divise par $S_v$.

Pour un réseau triangulaire de pas $p_t$, l'aire par tube serait $\sqrt3\,p_t^2/2$ et

$$\phi=\frac{\pi(d_o^2-d_i^2)}{2\sqrt3\,p_t^2}.$$

La figure 7 indique des diamètres intérieurs de $26$ à $36\ \mathrm{nm}$. On retient $d_i\simeq30\ \mathrm{nm}$. En comparant la largeur des tubes aux barres de $100\ \mathrm{nm}$, on estime $d_o\simeq150\ \mathrm{nm}$.

Pour des tubes jointifs en réseau triangulaire, on prend $p_t\simeq d_o$. Le modèle donne $\phi\simeq0{,}87$ et donc **$\rho_{\rm nano}\simeq3{,}7\times10^3\ \mathrm{kg\,m^{-3}}$**.

L'agencement et le contact des tubes sont des hypothèses de modélisation. Des interstices plus grands réduiraient la fraction solide et la masse volumique apparente.

### Q22
> [!INDICATION]
> Calculer d'abord la masse qui serait formée si tout le courant produisait de l'oxyde conservé dans la couche. La comparer à la masse déduite du volume apparent.

#### Solution

Pendant $900\ \mathrm s$ à $25\ \mathrm{mA}$, la charge fournie est $Q=22{,}5\ \mathrm C$. Une mole d'électrons transporte $F=\mathcal N_A e\simeq9{,}64\times10^4\ \mathrm{C\,mol^{-1}}$. Q20 montre qu'il faut $4F$ par mole de $\mathrm{TiO_2}$. À efficacité unité, on formerait

$$m_{\max}=\frac{Q}{4F}M_{\mathrm{TiO_2}}\simeq4{,}66\ \mathrm{mg}.$$

En réalité, la masse intégrée aux tubes est $\rho_{\rm nano}SH$, où $H$ doit se lire sur la vue en coupe. Le rapport des charges demandées est aussi le rapport de ces deux masses. En lisant $S=3{,}14\ \mathrm{cm^2}$, seule dimension compatible avec une surface,

$$\boxed{\theta=\frac{\rho\phi SH}{m_{\max}}=\frac{\phi H}{m_{\max}/(\rho S)}\simeq\frac{\phi H}{3{,}50\ \mathrm{\mu m}}.}$$

La figure 7 indique $H\simeq3{,}5\ \mathrm{\mu m}$. Avec la fraction solide de Q21, l'épaisseur **compacte équivalente** $\phi H$ vaut environ $3{,}0\ \mathrm{\mu m}$ et la masse déposée vaut environ $4{,}1\ \mathrm{mg}$. Le rapport donne **$\theta\simeq0{,}87$**, soit environ $90\,\%$ compte tenu de la géométrie supposée. Une efficacité inférieure à l'unité est compatible avec des réactions concurrentes ou la dissolution d'une partie de l'oxyde.

**I.E – Coût de la mise en orbite des flyers**

### Q23
> [!INDICATION]
> Raisonner en accélération de radiation, plutôt qu'en force seule. Dans quelle limite retrouve-t-on le problème de gravitation du début ?

#### Solution

La position classique est $L_1$, à $1{,}5$ million de kilomètres de la Terre. À cet endroit, gravitation et entraînement se compensent déjà. Pour un nuage de surface éclairée non nulle et de réflexion non nulle, la force de radiation ne peut donc pas être compensée à cette position.

En revanche, à surface donnée, la même force communique une accélération d'autant plus petite que la masse est grande. Dans la limite où cette accélération s'annule, toutes les courbes, quel que soit $R$, reviennent à la **même distance limite $\varepsilon$**. C'est le sens de l'asymptote verticale en masse : approcher arbitrairement la position sans radiation demanderait une inertie arbitrairement grande, toutes choses égales par ailleurs.

### Q24
> [!INDICATION]
> Les deux familles de courbes ne proposent pas deux réponses concurrentes. Le point recherché doit satisfaire simultanément une condition mécanique et une condition optique.

> [!INDICATION]
> Contrôler l'unité portée en ordonnée avant de multiplier par le prix du kilogramme transporté.

#### Solution

On utilise l'unité de masse surfacique de la légende de la figure 8. L'axe des masses est logarithmique et gradué en milliards de kilogrammes.

Les courbes $\rho_s=5\ \mathrm{g\,m^{-2}}$ et $R=3{,}2\,\%$ se croisent pour une distance à la Terre d'environ $1{,}7\times10^6\ \mathrm{km}$. On lit une ordonnée légèrement inférieure à 20, soit une masse d'environ $1{,}9\times10^{10}\ \mathrm{kg}$. Au tarif de 100 dollars par kilogramme,

$$\boxed{C_{\rm transport}\simeq1{,}9\times10^{12}\ \text{dollars}.}$$

Ce transport seul représente environ **$2\,\%$ du PIB mondial de 2021**. Il resterait à financer la fabrication et le maintien en position.

> [!METHODE]
> Un contrôle encore plus conservateur consiste à supposer que chaque watt intercepté par les flyers aurait atteint la Terre. Même ainsi, il faut une aire au moins égale à $\mu\pi R_T^2[(D-d)/D]^2$, soit environ $2{,}2\times10^{12}\ \mathrm{m^2}$. À la masse surfacique indiquée, le seul transport dépasse déjà mille milliards de dollars. Aucun prix de fabrication ou de maintien en position n'a été ajouté.

## Partie II — Agir sur Terre — Rénovation énergétique des bâtiments

Le fil conducteur est le bilan de puissance. À l'échelle de la résidence, on additionne les pertes vers l'extérieur ; à l'échelle d'un tronçon, on suit l'enthalpie de l'eau ; à l'échelle de la PAC, on distingue chaleur livrée et électricité achetée. La même température extérieure ne sert pas partout : $-7\,^\circ\mathrm C$ est une température de dimensionnement, $+7\,^\circ\mathrm C$ une condition de fonctionnement étudiée.

**II.A – L'existant**

*II.A.1) Puissance de chauffage nécessaire à la résidence*

### Q25
> [!INDICATION]
> Ramener chaque ligne du tableau à des watts par kelvin. Peut-on alors additionner directement toutes les lignes ?

#### Solution

Les différentes parois perdent de la chaleur en parallèle sous le même écart de température. À chaque paroi de surface $S$ correspond une conductance $US$. Pour les ponts thermiques, le coefficient est linéique et la conductance est $\psi L$. Voici les contributions arrondies :

| Élément | Conductance en $\mathrm{W\,K^{-1}}$ |
|---|---:|
| Murs | $17\,854$ |
| Toiture | $2\,354$ |
| Ouvrants | $5\,791$ |
| Plancher | $4\,111$ |
| Ponts thermiques | $3\,877$ |

La somme est $K\simeq33\,988\ \mathrm{W\,K^{-1}}$. En régime stationnaire, il n'y a pas d'accumulation d'énergie thermique ; la chaudière doit fournir ce que perd la résidence, ici sous un écart de $19-(-7)=26\ \mathrm K$ :

$$\boxed{P_c\simeq8{,}84\times10^5\ \mathrm W.}$$

Le tableau porte déjà sur la résidence entière : il ne faut pas multiplier ce résultat par dix. La chaudière de $998\ \mathrm{kW}$ couvre le besoin de ce modèle avec environ $114\ \mathrm{kW}$ de marge nominale.

*II.A.2) Chauffage au gaz naturel*

### Q26
> [!INDICATION]
> Passer de l'énergie au nombre de moles brûlées, puis du nombre de moles à la masse de $\mathrm{CO_2}$. Choisir l'état de l'eau dans les produits.

#### Solution

L'équation de combustion complète est

$$\mathrm{CH_4}+2\,\mathrm{O_2}\longrightarrow\mathrm{CO_2}+2\,\mathrm{H_2O}.$$

Chaque mole de combustible donne une mole de dioxyde de carbone. Par la loi de Hess, avec les données de formation et de l'eau liquide à la sortie, l'enthalpie de réaction est $-888\ \mathrm{kJ\,mol^{-1}}$. Si la vapeur formée n'est pas condensée pour récupérer sa chaleur, il faut ajouter l'enthalpie de vaporisation des **deux** moles d'eau. L'enthalpie de combustion devient $-806{,}6\ \mathrm{kJ\,mol^{-1}}$.

Sur cette dernière base, les $1\,900\ \mathrm{MWh}$ représentent $6{,}84\times10^{12}\ \mathrm J$, soit environ $8{,}48\times10^6$ moles de méthane. Multiplier ce nombre par $44{,}0\times10^{-3}\ \mathrm{kg\,mol^{-1}}$ donne **environ 373 tonnes de $\mathrm{CO_2}$**. Avec récupération intégrale de la chaleur de condensation, la valeur sur base PCS serait de **339 tonnes** pour la même énergie.

> [!PIEGE]
> Il faut préciser où est comptée l'énergie. Si les MWh sont ceux du gaz consommé, le calcul est direct sur la base calorifique choisie. Si ce sont des MWh utiles livrés au bâtiment, il faut davantage de gaz d'un facteur $1/\eta_g$. Aucun rendement réel n'est donné.

**II.B – Action à court terme : équilibrage du réseau de chauffage**

### Q27
> [!INDICATION]
> Prendre pour système ouvert l'eau d'un tronçon compris entre $x$ et $x+\mathrm dx$. Distinguer les puissances transportées par l'eau de la puissance passant à travers la paroi.

#### Solution

La masse d'eau entrante par unité de temps est la même que la masse sortante. En négligeant la variation des énergies mécanique et cinétique, le débit d'énergie transporté varie comme $Q_mcT$. L'eau perd latéralement $g(T-T_e)\,\mathrm dx$ watts sur la tranche ; le facteur $\mathrm dx$ est indispensable, car $g$ est une conductance **linéique**. Sans diffusion longitudinale ni accumulation dans la tranche, on obtient

$$Q_mcT(x)=Q_mcT(x+\mathrm dx)+g[T(x)-T_e]\,\mathrm dx.$$

Développer $T(x+\mathrm dx)$ au premier ordre donne le résultat :

$$
\boxed{\begin{aligned}
\frac{\mathrm dT}{\mathrm dx}&=-\frac{T-T_e}{\xi},\\
\xi&=Q_mcr.
\end{aligned}}
$$

Le signe est cohérent : de l'eau plus chaude que l'extérieur refroidit en avançant. L'unité de $Q_mc$ est $\mathrm{W\,K^{-1}}$, celle de $r$ est $\mathrm{K\,m\,W^{-1}}$ ; $\xi$ est donc une longueur, et non un temps de refroidissement.

### Q28
> [!INDICATION]
> Chercher une solution pour l'écart à la température extérieure, laquelle est constante dans ce modèle.

#### Solution

Posons $\Delta(x)=T(x)-T_e$. L'équation précédente devient $\Delta'=-\Delta/\xi$. L'écart à la température extérieure décroît donc exponentiellement. La constante multiplicative est fixée par l'entrée du circuit :

$$\boxed{T(x)=T_e+(T_0-T_e)e^{-x/\xi}.}$$

À $x=0$, on retrouve bien $T_0$. Dans un tube arbitrairement long, l'eau tend vers $T_e$ sans passer en dessous. Une grande valeur de $\xi$ décrit donc un réseau dans lequel l'écart de température est mieux conservé, que ce soit en raison d'un fort débit ou de faibles échanges par unité de longueur.

### Q29
> [!INDICATION]
> Dans une tranche donnée, identifier le nœud thermique intermédiaire. Sans transfert entre logements, quelle puissance entre dans ce nœud et quelle puissance en sort ?

#### Solution

Le chemin thermique est « eau à $T$ — résistance $r_1$ — air du logement à $T_i$ — résistance $r_2$ — extérieur à $T_e$ ». En régime stationnaire, le logement ne stocke pas de chaleur. Les deux flux par unité de longueur sont donc égaux :

$$\frac{T-T_i}{r_1}=\frac{T_i-T_e}{r_2}.$$

On obtient le diviseur de température

$$\boxed{T_i=T_e+\frac{r_2}{r_1+r_2}(T-T_e).}$$

La résistance linéique de bout en bout est $r=r_1+r_2$. C'est elle qui doit figurer dans la longueur $\xi$ de l'eau. Un contrôle consiste à imaginer $r_2$ très grande : le logement bien isolé se rapproche de la température de l'eau, ce qui confirme que c'est bien $r_2$ qui apparaît au numérateur.

### Q30
> [!INDICATION]
> La contrainte « chaque logement » porte sur un minimum, non sur une moyenne. Localiser le logement le plus froid.

#### Solution

Avec $\kappa=r_2/(r_1+r_2)$, Q28 et Q29 donnent $T_i(x)-T_e=\kappa(T_0-T_e)e^{-x/\xi}$. La décroissance est monotone, donc le logement le plus défavorisé est à $x=L$. Pour un réglage minimal, on impose l'égalité $T_i(L)=T_{\min}$, d'où

$$T_0=T_e+\frac{T_{\min}-T_e}{\kappa}e^{L/\xi}.$$

Les données donnent $r=1{,}37\ \mathrm{K\,m\,W^{-1}}$, $\kappa\simeq0{,}234$ et $\xi=1{,}0\times4\,180\times1{,}37\ \mathrm m\simeq5\,727\ \mathrm m$. L'exposant $L/\xi$ vaut environ $0{,}349$.

Il faut donc chauffer l'eau à **$79{,}85\,^\circ\mathrm C$ à l'entrée**. Elle est encore à $58{,}4\,^\circ\mathrm C$ à la sortie, ce qui donne bien un dernier logement à $19\,^\circ\mathrm C$.

Ce réglage a un coût : le premier logement est à $T_e+(T_{\min}-T_e)e^{L/\xi}\simeq24{,}0\,^\circ\mathrm C$. C'est cette surchauffe des premiers logements que les questions suivantes cherchent à réduire.

### Q31
> [!INDICATION]
> On achète une puissance pour compenser les pertes de tous les logements. Intégrer les pertes locales vers l'extérieur, ou utiliser la chute d'enthalpie de l'eau entre entrée et sortie.

#### Solution

Pour un réseau idéalement équilibré, les pertes par unité de longueur sont constantes et valent $(T_{\min}-T_e)/r_2$. La puissance de référence est

$$P_{\rm eq}=\frac{L}{r_2}(T_{\min}-T_e)=75{,}0\ \mathrm{kW}.$$

Dans le réseau en série, le dernier logement est à $T_{\min}$. On peut donc réécrire le profil de Q30 sous la forme $T_i(x)-T_e=(T_{\min}-T_e)e^{(L-x)/\xi}$. L'intégration de ce profil donne

$$P_{\text{série}}=\frac{\xi}{r_2}(T_{\min}-T_e)(e^{L/\xi}-1).$$

On trouve $89{,}8\ \mathrm{kW}$. Le rapport $P_{\text{série}}/P_{\rm eq}$ vaut $(e^{L/\xi}-1)/(L/\xi)\simeq1{,}197$ : **le surcoût vaut donc $19{,}7\,\%$ du besoin équilibré**. Le même rapport vaut pour les énergies à durée identique.

> [!PIEGE]
> Si l'on demandait l'économie permise par un équilibrage parfait, rapportée cette fois à la consommation initiale, le dénominateur serait $P_{\text{série}}$. Les deux pourcentages ne sont pas interchangeables.

### Q32
> [!INDICATION]
> La dérivation change deux choses : la température de mélange en $J$, mais aussi le débit et donc la longueur caractéristique sur la portion principale **avant** $J$.

#### Solution

Écrivons $Q_1=Q_m-Q_{m,2}$. Dans la portion principale, le thermomètre juste avant la jonction indique

$$T(J^-)=T_e+(T_0-T_e)\exp\left(-\frac{x_J}{Q_1cr}\right).$$

L'eau dérivée est restée à $T_0$, car la canalisation est calorifugée. Pour le mélangeur supposé adiabatique, sans travail ni stockage, le débit d'enthalpie sortant est la somme des deux débits entrants. La capacité thermique étant commune aux deux arrivées d'eau, il reste

$$Q_mT(J^+)=Q_1T(J^-)+Q_{m,2}T_0.$$

Après substitution,

$$\boxed{T(J^+)=T_e+(T_0-T_e)\left[\frac{Q_1}{Q_m}e^{-x_J/(Q_1cr)}+\frac{Q_{m,2}}{Q_m}\right].}$$

Au-delà de $J$, le débit de la conduite principale est à nouveau $Q_m$ ; on applique Q28 à partir de $J^+$ avec la longueur caractéristique initiale $\xi$. La moyenne au mélangeur est une moyenne **pondérée par les débits**, pas une demi-somme sauf si les débits sont égaux.

### Q33
> [!INDICATION]
> Chercher les deux logements potentiellement les plus froids. Augmenter le débit dérivé a-t-il le même effet sur chacun d'eux ?

> [!INDICATION]
> Pour comparer les réglages à température de chaudière inchangée, éliminer d'abord ceux qui ne satisfont pas le seuil de confort. Parmi les autres, examiner la température de retour de l'eau.

#### Solution

La figure 14 compare les fractions de débit dérivé 0, 0,4, 0,5 et 0,6. Pour $q=0{,}6$, la température juste avant $J$ tombe à environ $18\,^\circ\mathrm C$.

Avec $q=0{,}5$, elle atteint tout juste $19\,^\circ\mathrm C$ et le dernier logement reste à environ $19{,}2\,^\circ\mathrm C$. Avec $q=0{,}4$, le refroidissement de l'eau au retour est plus marqué, ce qui augmente les pertes totales à température d'entrée fixée. On retient **$Q_{m,2}=0{,}50\ \mathrm{kg\,s^{-1}}$**.

Les températures décroissent sur chaque tronçon et remontent au mélangeur. Il suffit donc d'examiner le logement juste avant $J$ et celui en $L$. Posons $q=Q_{m,2}/Q_m$ et $b=L/(2\xi)\simeq0{,}175$. Notons $E_b=e^{-b}$. En unités de $\kappa(T_0-T_e)$, les deux écarts de température intérieure à l'extérieur sont respectivement

$$
\begin{aligned}
p(q)&=\exp[-b/(1-q)] &&\text{à la fin du premier tronçon},\\
g(q)&=E_b[(1-q)p(q)+q] &&\text{à la fin du second}.
\end{aligned}
$$

Lorsque $q$ augmente, $p$ diminue : le faible débit dans le premier tronçon laisse davantage refroidir l'eau.

Au contraire, $g$ augmente. En effet, avec $z=b/(1-q)>0$, la dérivée du crochet de $g$ vaut $1-(1+z)e^{-z}>0$. À $T_0$ fixé, ce retour plus chaud correspond à moins de chaleur soutirée à la chaudière.

Conservons le réglage de Q30. Le seuil de confort en unités réduites est $E_b^2$ : c'était la valeur en $L$ sans dérivation. Le second tronçon satisfait toujours cette contrainte, tandis que $p(q)\ge E_b^2$ exige $q\le1/2$. Le choix économe limite est **$Q_{m,2}=0{,}50\ \mathrm{kg\,s^{-1}}$** ; parmi des essais discrets, on retiendrait le plus grand débit admissible.

Si le but est de régler **aussi** la chaudière au plus bas, c'est le plus petit des deux écarts $p,g$ qu'il faut maximiser à $T_0$ donné. L'un décroît, l'autre croît : leur intersection réalise ce compromis. La résolution de $p(q)=g(q)$ donne **$q\simeq0{,}48$**. Les deux raisonnements préconisent une dérivation proche de la moitié du débit.

### Q34
> [!INDICATION]
> Comparer des puissances à confort prescrit. Sur la figure 14, mesurer les aires à partir de la référence $T_e=7\,^\circ\mathrm C$. Traiter séparément les deux tronçons de part et d'autre de $J$.

#### Solution

L'énergie fournie pendant une même durée est proportionnelle à $\int_0^L(T_i-T_e)\,\mathrm dx/r_2$. Une autre méthode, plus courte ici, consiste à regarder l'eau retournant à la chaudière : tous les débits se sont rejoints avant $L$, de sorte que $P=Q_mc[T_0-T(L)]$.

À température de départ fixée, l'écart de température de retour à $T_e$ est $(T_0-T_e)g(q)$. Sans dérivation, $g(0)=E_b^2$. Pour $q=1/2$, le modèle donne $p=E_b^2$ et $g=E_b(1+E_b^2)/2$. Le gain relatif est donc

$$
\begin{aligned}
\frac{P(0)-P(1/2)}{P(0)}
&=\frac{g(1/2)-g(0)}{1-g(0)}\\
&=\frac{E_b(1-E_b)}{2(1+E_b)}.
\end{aligned}
$$

Avec $E_b\simeq0{,}840$, **l'économie pour l'essai retenu est d'environ $3{,}7\,\%$**.

Une estimation graphique le confirme. En approximant l'aire sur chaque tronçon par un trapèze, on obtient environ $2{,}9\times10^4\ \mathrm{K\,m}$ pour $q=0$ et $2{,}8\times10^4\ \mathrm{K\,m}$ pour $q=0{,}5$, soit un gain de l'ordre de $3$ à $4\,\%$.

Si, pour chaque $q$, on réduit $T_0$ jusqu'à ce que le plus froid soit exactement à $19\,^\circ\mathrm C$, l'écart de départ est proportionnel à $1/\min(p,g)$. Il faut alors comparer $(1-g)/\min(p,g)$ à sa valeur pour $q=0$.

Au réglage $q\simeq0{,}48$ qui égalise les minima, on obtient un gain d'environ **$4{,}7\,\%$**.

**II.C – Actions à moyen terme**

*II.C.1) Isolation thermique par l'extérieur*

### Q35
> [!INDICATION]
> La laine agit en série avec le mur, mais les murs perdent de la chaleur en parallèle avec les autres éléments du bâtiment. Appliquer ces deux règles à deux étapes différentes.

> [!INDICATION]
> Avant de calculer l'épaisseur, déterminer la réduction maximale accessible si les murs devenaient parfaitement isolants.

#### Solution

Les murs représentent initialement la fraction $f_m=U_mS_m/K\simeq0{,}525$ de la déperdition totale. Isoler les murs seuls ne peut donc donner plus de $52{,}5\,\%$ de réduction. L'objectif de $45\,\%$ est accessible mais demande de supprimer une grande partie de la contribution murale.

Pour une épaisseur $e_i$ de laine, la résistance surfacique passe de $1/U_m$ à $1/U_m+e_i/\lambda$. Le coefficient de transmission est donc divisé par $1+U_m e_i/\lambda$. Rapportée à la perte de la résidence, l'économie vaut

$$\mu=f_m\left(1-\frac{1}{1+U_m e_i/\lambda}\right).$$

En isolant l'épaisseur, on obtient

$$\boxed{e_i=\frac{\lambda}{U_m}\frac{\mu}{f_m-\mu}\simeq7{,}0\ \mathrm{cm}.}$$

Les plaques mesurant $12\ \mathrm{cm}$, **une couche suffit**. Pour décider s'il faut en poser deux, il convient de calculer le **gain marginal**. Avec 12 cm, l'économie vaut $47{,}9\,\%$ des pertes initiales ; avec 24 cm, $50{,}1\,\%$. La deuxième couche ne supprime que $2{,}2$ points de pertes initiales pour un coût de panneaux de $250\times5\,650=1\,412\,500$ euros, hors travaux. Il est peu intéressant de doubler cette isolation plutôt que de traiter d'autres pertes.

> [!METHODE]
> Quand l'expression de l'épaisseur diverge à l'approche de $f_m$, ce n'est pas un défaut du calcul. Le dénominateur traduit une limite physique : aucune épaisseur de laine sur les murs ne supprime les déperditions des fenêtres ou du plancher.

*II.C.2) Remplacement de la chaudière par une pompe à chaleur*

### Q36
> [!INDICATION]
> Sur un cycle réversible, relier les deux échanges thermiques par l'égalité de Clausius. Au numérateur du COP, choisir l'effet utile pour une machine de chauffage.

#### Solution

Notons $Q_h>0$ la chaleur **livrée** à la source chaude et $Q_f>0$ la chaleur prélevée à la source froide. Le travail reçu par cycle vaut $W=Q_h-Q_f$. Pour le fonctionnement ditherme réversible, $Q_h/T_h=Q_f/T_f$, avec les températures absolues. On en déduit

$$\mathrm{COP}_{\rm rev}=\frac{Q_h}{W}=\frac{T_h}{T_h-T_f}.$$

Ici $T_h=343{,}15\ \mathrm K$ et $T_f=280{,}15\ \mathrm K$. Le résultat est **$5{,}45$**.

Cherchons maintenant la bonne ligne de la figure D : extérieur à $+7\,^\circ\mathrm C$, eau en sortie à $70\,^\circ\mathrm C$. On y trouve **$1{,}76$ en priorité COP et $1{,}80$ en priorité puissance**, bien en dessous de la limite réversible.

> [!PIEGE]
> La différence de températures a la même valeur numérique en kelvins et en degrés Celsius ; ce n'est pas vrai du numérateur. Ne pas non plus comparer la borne à un COP de la fiche obtenu pour de l'eau à $35\,^\circ\mathrm C$.

### Q37
> [!INDICATION]
> Identifier le sens des isobares et des isenthalpes sur les axes fournis. Il n'y a aucune raison que la compression isentropique soit verticale sur ce diagramme.

> [!INDICATION]
> « Liquéfaction totale » sans sous-refroidissement spécifié fixe un point sur une frontière du domaine diphasé. Choisir la frontière où il ne reste plus de vapeur.

#### Solution

Sur le diagramme $(p,h)$, l'enthalpie est en abscisse et la pression en ordonnée. On peut reconstituer le tracé sans supposer de valeur de haute pression :

1. **Point 1.** Croiser l'isobare $6\ \mathrm{bar}$ avec l'isotherme $10\,^\circ\mathrm C$ dans la zone de vapeur surchauffée.
2. **Compression $1\to2$.** Remonter l'isentrope qui passe par 1. S'arrêter à l'isotherme $90\,^\circ\mathrm C$. L'ordonnée de l'intersection est $p_2$ ; l'abscisse augmente, car le fluide reçoit le travail du compresseur.
3. **Condenseur $2\to3$.** Aller horizontalement vers la gauche. On traverse successivement la zone de désurchauffe puis le domaine de liquéfaction. S'arrêter à son bord gauche, côté liquide saturé.
4. **Détendeur $3\to4$.** Descendre verticalement jusqu'à l'isobare $6\ \mathrm{bar}$. Le point 4 a la même enthalpie que 3 ; il est dans le domaine liquide-vapeur du cycle.
5. **Évaporateur $4\to1$.** Aller horizontalement vers la droite ; après vaporisation, poursuivre le long de l'isobare dans la zone de surchauffe jusqu'à 1.

La figure C donne les coordonnées approchées suivantes.

| Point | $p$ ($\mathrm{bar}$) | $h$ ($\mathrm{kJ\,kg^{-1}}$) |
|---|---:|---:|
| 1 | $6$ | $415$ |
| 2 | $32$ | $455$ |
| 3 | $32$ | $310$ |
| 4 | $6$ | $310$ |

Tracé fléché, hors échelle :

```text
p
^     3 <----------------------------- 2
|     |                              /
|     v                             /
|     4 -------------------------> 1
+---------------------------------------> h
```

Le R407C étant un mélange, une transformation diphasée à pression constante ne doit pas être tracée en supposant systématiquement la température constante.

### Q38
> [!INDICATION]
> Sur le diagramme enthalpique, chercher deux longueurs horizontales : l'une pour la chaleur livrée, l'autre pour le travail reçu. Elles ne correspondent pas aux mêmes organes.

#### Solution

Pour un composant en régime permanent, sans variation notable d'énergie cinétique ou potentielle, le premier principe par unité de masse s'écrit $\Delta h=q+w$, avec les transferts reçus par le fluide comptés positivement. Dans le compresseur supposé adiabatique, le travail reçu vaut $h_2-h_1$. Dans le condenseur sans travail, la chaleur reçue est négative ; la chaleur utile **livrée** est $h_2-h_3$. Le débit de masse est le même pour les deux organes et disparaît du rapport :

$$\boxed{\mathrm{COP}_{\rm cycle}=\frac{h_2-h_3}{h_2-h_1}.}$$

Un contrôle équivalent est $\mathrm{COP}_{\rm cycle}=1+(h_1-h_4)/(h_2-h_1)$, car $h_4=h_3$. On peut prendre les enthalpies en $\mathrm{kJ\,kg^{-1}}$ sans conversion : seules des différences de même unité interviennent.

D'après les lectures de Q37, le condenseur livre environ $145\ \mathrm{kJ\,kg^{-1}}$ et le compresseur reçoit environ $40\ \mathrm{kJ\,kg^{-1}}$. Le rapport donne **$\mathrm{COP}_{\rm cycle}\simeq3{,}6$**. À $70\,^\circ\mathrm C$ en sortie d'eau, la fiche donne $1{,}80$ en priorité puissance et $1{,}76$ en priorité COP. La compression réelle est irréversible, les auxiliaires consomment de l'électricité et les pertes de charge affectent le cycle. La documentation concerne un écart de température entre l'air extérieur et la sortie d'eau. L'air, l'eau et le frigorigène suivent chacun leur propre évolution de température dans les échangeurs.

Même le cycle tracé n'est pas réversible dans son ensemble : une détente isenthalpique dans un détendeur n'est pas une détente isentropique fournissant du travail. Son COP n'est donc pas celui de Carnot de Q36.

### Q39
> [!INDICATION]
> Associer la puissance de chauffage de la documentation à l'organe qui fournit cette chaleur. Vérifier les unités du quotient puissance/enthalpie massique.

#### Solution

À $70\,^\circ\mathrm C$ en priorité puissance, le condenseur délivre $58{,}70\ \mathrm{kW}$ selon la fiche. Chaque kilogramme de fluide qui le traverse apporte $h_2-h_3$ de chaleur. Si cette différence spécifique est représentative du fonctionnement considéré, le débit total demandé est donc

$$\boxed{D_m=\frac{P_{\rm chaud}}{h_2-h_3}.}$$

Un kilowatt vaut un kilojoule par seconde. Avec $h_2-h_3\simeq145\ \mathrm{kJ\,kg^{-1}}$, on trouve **$D_m\simeq0{,}40\ \mathrm{kg\,s^{-1}}$**, soit environ $1{,}5\times10^3\ \mathrm{kg\,h^{-1}}$.

Le débit nominal d'eau chauffée de la fiche vaut $7\,900\ \mathrm{kg\,h^{-1}}$, environ cinq fois plus. L'eau subit une variation d'enthalpie par kilogramme plus faible que le fluide qui se liquéfie. Les $2\times5{,}5\ \mathrm{kg}$ indiquent la masse **présente** dans la machine, où le frigorigène circule en boucle.

### Q40
> [!INDICATION]
> Diviser une puissance utile nécessaire par une puissance utile fournie. Avant d'arrondir, contrôler le produit correspondant à l'entier immédiatement inférieur.

#### Solution

La résidence non isolée demande $883{,}7\ \mathrm{kW}$ à la pointe de Q25. À raison de $58{,}70\ \mathrm{kW}$ de chaleur fournie par machine, quinze unités ne fourniraient que $880{,}5\ \mathrm{kW}$, un peu trop peu. Le calcul nominal donne donc

$$\boxed{N_{\rm nominal}=\left\lceil883{,}7/58{,}70\right\rceil=16.}$$

Il s'agit d'un **dimensionnement indicatif**. Le besoin de Q25 concerne $-7\,^\circ\mathrm C$ à l'extérieur, la documentation de cette puissance concerne $+7\,^\circ\mathrm C$. La garantie de fonctionnement jusqu'à $-20\,^\circ\mathrm C$ ne garantit pas que la puissance de chauffage reste la même sur cette plage. Pour conclure sur la pointe, il faut consulter la puissance délivrée à $-7\,^\circ\mathrm C$ avec une sortie d'eau à $70\,^\circ\mathrm C$.

À titre de comparaison dans des conditions cohérentes, à $+7\,^\circ\mathrm C$ le besoin stationnaire sous $19\,^\circ\mathrm C$ intérieur n'est que $K(19-7)\simeq408\ \mathrm{kW}$. **Sept** machines suffiraient à ce point de fonctionnement ; cela ne dimensionne pas l'installation pour l'hiver.

### Q41
> [!INDICATION]
> Prendre comme unité commune un MWh de **chaleur livré aux logements**. Calculer d'un côté les euros nécessaires, de l'autre les émissions associées.

> [!INDICATION]
> Si l'intensité carbone de l'électricité n'est pas donnée, ne pas en supposer une : chercher sa valeur seuil. Distinguer également charge de frigorigène et fuite de frigorigène.

#### Solution

**Coût.** Pour livrer un MWh thermique, une PAC consomme $1/\mathrm{COP}$ MWh électrique et une chaudière de rendement $\eta_g$ consomme $1/\eta_g$ MWh de gaz. Les coûts variables sont donc $200/\mathrm{COP}$ et $90/\eta_g$ euros.

À $70\,^\circ\mathrm C$, en priorité puissance, on obtient environ **111 euros par MWh de chaleur** pour la PAC. Avec un rendement gaz pris égal à un, la chaudière revient à **90 euros**, soit un surcoût d'usage de la PAC d'environ $23\,\%$. Sur $1\,900\ \mathrm{MWh}$ utiles à ces performances constantes, l'écart serait de l'ordre de $40\,000$ euros.

La condition exacte d'économie est $\mathrm{COP}>(200/90)\eta_g$. Avec le COP nominal de $1{,}80$, cela ne favorise la PAC que pour une chaudière de rendement inférieur à environ $0{,}81$. En pratique, c'est le rapport annuel entre chaleur utile et énergie achetée qu'il faut comparer ; il faut encore financer l'installation.

**Émissions.** D'après Q26, sur base PCI, un MWh de méthane brûlé produit environ $196\ \mathrm{kg}$ de $\mathrm{CO_2}$. La chaudière émet donc $196/\eta_g$ kilogrammes par MWh utile. Si un MWh électrique produit $I_e$ kilogrammes équivalent $\mathrm{CO_2}$, la PAC en occasionne $I_e/\mathrm{COP}$ par MWh utile, hors fuites. Elle réduit les émissions d'usage lorsque

$$I_e<\frac{196\,\mathrm{COP}}{\eta_g}\ \mathrm{kg\,CO_2e/MWh},$$

où $196$ est pris comme valeur numérique en $\mathrm{kg/MWh}$. Pour $\eta_g=1$ et $\mathrm{COP}=1{,}80$, cela correspond à environ **$350\ \mathrm{g\,CO_2e/kWh}$ électrique**. Une électricité peu carbonée peut donc rendre le remplacement favorable au climat alors que le bilan financier nominal ne l'est pas.

Le fluide a un PRG de 1 774. Une machine contient 11 kg de R407C, soit un potentiel de $19\,514\ \mathrm{kg\,CO_2e}$ en cas de rejet intégral. **Ce n'est pas une émission annuelle** : seules les fuites et les pertes à la récupération doivent être imputées. Enfin, la fiche montre qu'abaisser la température de sortie d'eau améliore sensiblement le COP. Isoler d'abord, puis vérifier que les émetteurs peuvent chauffer suffisamment avec une eau moins chaude, change à la fois le nombre de machines, leur coût d'usage et leurs émissions.

## Bilan

- **Écran spatial :** distinguer puissance conservée dans le faisceau et puissance interceptée par une cible. Pour une orbite, distinguer position d'équilibre, stabilité dans chaque direction et temps de séjour après perturbation. Le calcul de $L_1$ repose sur la compensation de termes proches ; l'approximation doit porter sur leur différence.
- **Matériaux :** passer de la maille au solide compact, puis du solide compact au matériau apparent grâce à une fraction volumique. En électrolyse, le nombre d'électrons par unité de formule relie la charge mesurée à une masse maximale.
- **Chauffage :** additionner les conductances des chemins en parallèle et les résistances d'un même chemin en série. Pour une contrainte de confort, étudier le logement le plus froid ; pour une facture, intégrer les pertes de **tous** les logements.
- **Décision technique :** une borne réversible, un COP de cycle, un COP nominal et une performance annuelle ne sont pas interchangeables. Les comparaisons les plus utiles indiquent leur référence : température extérieure, température de livraison, énergie utile, dénominateur du gain relatif et périmètre des émissions.
