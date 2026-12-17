# Centrale-Supélec MP — Physique-chimie 1 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/cc4a2a4d507c49f826b209f91b8688bf46a9da98#diff-baebeb8cbb89fb0d92767856fbe95af49abb022ee65b43a9df6d66e466aa83d8) |

## Présentation du sujet

L'épreuve dure 4 h, calculatrice autorisée. Les 41 questions forment deux parties indépendantes : l'installation d'un écran solaire spatial (Q1 à Q24) et la rénovation énergétique d'une résidence (Q25 à Q41).

## Partie I — Installer un écran solaire dans l'espace ?

**I.A – Préliminaires**

### Q1
#### Solution

On assimile la Terre à son disque interceptant le rayonnement, et la lumière incidente à un faisceau parallèle à l'axe, d'éclairement uniforme. On choisit une lentille **divergente**, sans absorption, et on néglige diffraction et étendue angulaire du Soleil. Un rayon incident à la hauteur $b$ ressort avec une pente $-b/f'$ ; à la distance $l$, sa hauteur est $b(1-l/f')$.

Le faisceau entré dans la lentille s'étale donc sur un disque de rayon $R_T(1-l/f')$. Les rayons extérieurs à la lentille ne touchent pas la Terre dans ce modèle. Par conservation de la puissance du faisceau, la fraction reçue par la Terre vaut

$$1-\mu=\frac{1}{(1-l/f')^2}.$$

Ainsi,

$$\boxed{f'=\frac{l}{1-(1-\mu)^{-1/2}}\simeq-1{,}6\times10^{11}\ \mathrm m.}$$

### Q2
#### Solution

La symétrie sphérique impose $\vec{\mathcal G}=\mathcal G_r(r)\vec e_r$. Pour $r\ge R$, la sphère de Gauss de centre $O$ et de rayon $r$ contient toute la masse. Le théorème de Gauss gravitationnel donne $4\pi r^2\mathcal G_r=-4\pi GM$, d'où

$$\boxed{\vec{\mathcal G}(r)=-\frac{GM}{r^2}\vec e_r.}$$

Comme $\mathcal G_r=-\mathrm dV/\mathrm dr$ et $V(\infty)=0$,

$$\boxed{V(r)=-\frac{GM}{r}.}$$

### Q3
#### Solution

La gravitation fournit l'accélération centripète : $m r\omega^2=GMm/r^2$. Par conséquent,

$$\boxed{\omega=\sqrt{\frac{GM}{r^3}}.}$$

**I.B – Les points de Lagrange**

### Q4
#### Solution

À l'équilibre dans $\mathcal R$, la force de Coriolis est nulle. L'accélération centrifuge, $\omega^2(x\vec e_x+y\vec e_y)$, n'a pas de composante verticale. Si $z\ne0$, les deux attractions ont une composante verticale de même sens, vers le plan orbital : **l'équilibre impose $z=0$**.

Notons $d_T^2=(x-(1-a)D)^2+y^2$ et $d_S^2=(x+aD)^2+y^2$. On projette la somme des accélérations gravitationnelles et centrifuge, puis on divise par $GM$. Avec $\omega^2=GM/D^3$, on obtient bien (I.1) :

$$
\begin{cases}
-\dfrac{a(x-(1-a)D)}{d_T^3}-\dfrac{(1-a)(x+aD)}{d_S^3}+\dfrac{x}{D^3}=0,\\[4pt]
-\dfrac{ay}{d_T^3}-\dfrac{(1-a)y}{d_S^3}+\dfrac{y}{D^3}=0.
\end{cases}
$$

### Q5
#### Solution

Le changement $y\mapsto-y$ conserve la première équation et change le signe de la seconde, sans en changer les zéros. **À toute solution $(x,y,0)$ correspond la solution $(x,-y,0)$.**

### Q6
#### Solution

Les équilibres sont les points stationnaires du potentiel effectif. Sur la figure A, les cols sur l'axe se placent dans l'ordre **$L_3$, Soleil, $L_1$, Terre, $L_2$**. Les deux maxima hors de l'axe se repèrent à l'intérieur des courbes fermées de niveau le plus élevé.

Pour $y\ne0$, on retranche à la première équation de Q4 la seconde multipliée par $x/y$. On obtient $d_T=d_S$, puis $d_T=d_S=D$ par la seconde équation.

Les points $L_4$ et $L_5$ forment des triangles équilatéraux avec $S$ et $T$.

Pour placer les points sur la carte A, voici les coordonnées **calculées pour la carte**, soit $a=0{,}1$. Les trois abscisses colinéaires s'obtiennent en annulant le membre de gauche de la première équation de Q4 à $y=0$.

| Point | $x/D$ | $y/D$ |
|---|---:|---:|
| $L_3$ | $-1{,}04$ | $0$ |
| $L_1$ | $0{,}61$ | $0$ |
| $L_2$ | $1{,}26$ | $0$ |
| $L_4$ | $0{,}40$ | $+\sqrt{3}/2$ |
| $L_5$ | $0{,}40$ | $-\sqrt{3}/2$ |

Soit $H$ la matrice des dérivées secondes de $-E_p/m$ dans le plan. La force de Coriolis couple les écarts selon $x$ et $y$. Un mode en $e^{\lambda t}$ vérifie le système linéarisé

$$
\begin{pmatrix}
\lambda^2-H_{xx}&-2\omega\lambda-H_{xy}\\
2\omega\lambda-H_{xy}&\lambda^2-H_{yy}
\end{pmatrix}
\binom{X}{Y}=\binom{0}{0}.
$$

L'annulation du déterminant donne $\lambda^4+(4\omega^2-\operatorname{tr}H)\lambda^2+\det H=0$. Aux cols, $\det H<0$ donne une racine positive en $\lambda^2$, d'où **l'instabilité**. Aux points triangulaires, les dérivées des accélérations de Q4 donnent

$$
\begin{aligned}
H_{xx}&=\frac{3}{4}\omega^2,\\
H_{yy}&=\frac{9}{4}\omega^2,\\
H_{xy}&=\pm\frac{3\sqrt{3}}{4}(1-2a)\omega^2.
\end{aligned}
$$

Le polynôme devient alors

$$\lambda^4+\omega^2\lambda^2+\frac{27}{4}a(1-a)\omega^4=0.$$

Les deux racines en $\lambda^2$ sont négatives si $27a(1-a)<1$. Ainsi $L_4,L_5$ sont **linéairement stables pour le système Terre–Soleil réel**, mais **instables pour $a=0{,}1$**.

**I.C – Dynamique des flyers au voisinage de L1**

*I.C.1) Position de L1*

### Q7
#### Solution

$$\boxed{a=\frac{M_T}{M_S+M_T}\simeq3{,}0\times10^{-6}.}$$

À $a=0$, on supprime l'attraction terrestre dans (I.2). Avec $\epsilon=\varepsilon/D$, il reste $(1-\epsilon)^{-2}=1-\epsilon$, soit **$\varepsilon=0$**. C'est une dégénérescence : sans masse terrestre, tout le cercle d'orbite de rayon $D$ est en équilibre dans le repère tournant ; il n'y a plus de $L_1$ distinct de la Terre.

### Q8
#### Solution

L'équation réduite s'écrit

$$\frac{a}{\epsilon^2}=(1-a)\left[(1-\epsilon)^{-2}-1\right]+\epsilon.$$

Au premier ordre, le membre de droite vaut $(3-2a)\epsilon+O(\epsilon^2)$. Comme $a\ll1$,

$$\boxed{\varepsilon\simeq D\left(\frac a3\right)^{1/3}\simeq1{,}5\times10^9\ \mathrm m.}$$

Le rapport $\varepsilon/D\simeq0{,}010$ justifie le développement.

### Q9
#### Solution

Sur le zoom de la figure 2b, le **maximum axial situé juste à gauche du puits terrestre** est à $x_{L_1}/D\simeq0{,}990$. La Terre est à $x_T/D\simeq1{,}000$. On lit donc **$\varepsilon_{\text{graphe}}\simeq0{,}010D\simeq1{,}5\times10^9\ \mathrm m$**, en accord avec Q8.

*I.C.2) Dynamique des flyers au voisinage de L1*

### Q10
#### Solution

Le membre de gauche est l'accélération relative réduite suivant $x$. À droite :

- $4\pi v'$ est le terme de **Coriolis**, de signe positif pour une vitesse suivant $+\vec e_y$ ;
- $4\pi^2u$ est la variation de l'accélération **centrifuge** ;
- $8\pi^2au/\epsilon^3$ et $8\pi^2(1-a)u/(1-\epsilon)^3$ sont les variations au premier ordre des attractions de la **Terre** et du **Soleil**.

Les termes constants se compensent à $L_1$. Les primes désignent ici les dérivées en $\tau$.

### Q11
#### Solution

Avec $C=a/\epsilon^3+(1-a)/(1-\epsilon)^3>0$, on a $w''+4\pi^2 Cw=0$. Ainsi

$$w(\tau)=w(0)\cos(2\pi\sqrt C\,\tau)+\frac{w'(0)}{2\pi\sqrt C}\sin(2\pi\sqrt C\,\tau).$$

Le mouvement vertical est **harmonique, borné et découplé**, de période physique $2\pi/(\omega\sqrt C)$, soit environ **un demi-an** puisque $C\simeq4$. Cela ne garantit pas la stabilité dans le plan.

### Q12
#### Solution

Les équations du premier ordre, en temps réduit, sont

$$
\begin{aligned}
u'&=u_p,\\
v'&=v_p,\\
w'&=w_p,\\
u_p'&=4\pi v_p+4\pi^2Au,\\
v_p'&=-4\pi u_p+4\pi^2Bv,\\
w_p'&=-4\pi^2Cw.
\end{aligned}
$$

### Q13
#### Solution

Notons $Y=(u,v,w,u_p,v_p,w_p)$ et $F(Y)$ le second membre de Q12 dans cet ordre. À partir de l'état initial, le schéma d'Euler explicite est

$$\boxed{Y_{n+1}=Y_n+hF(Y_n).}$$

Les six pentes sont évaluées **au même instant $n$**. Le pas $h$ est ici un pas en $\tau$ ; pour un pas physique $\Delta t$, il vaut $\omega\Delta t/(2\pi)$.

### Q14
#### Solution

Avec la borne supérieure exclue dans la figure B, le pas à inscrire est $\tau_f/N$.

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

Le découpage `tau[:N]` élimine un éventuel point de trop dû aux arrondis flottants. Si l'on veut inclure $\tau_f$ avec $N\ge2$ points, il faut prendre ensemble `tau = np.linspace(0, tau_f, N)` et `h = tau_f / (N - 1)`.

### Q15
#### Solution

La figure 4 montre un départ depuis $L_1$ avec une vitesse non nulle. La coordonnée verticale $\gamma/\varepsilon$ atteint environ $3\times10^{-4}$ puis change de signe. Le flyer s'éloigne surtout dans le plan orbital, vers les $\alpha>0$ et $\beta<0$. À la fin du tracé, $\alpha/\varepsilon\simeq0{,}09$.

En posant $s=\omega t$, les modes plans proportionnels à $e^{ks}$ vérifient

$$(k^2-A)(k^2-B)+4k^2=0.$$

Comme $A>0$ et $B<0$, le produit des racines en $k^2$ est négatif : il existe un mode exponentiellement croissant et une paire de modes oscillants. Une vitesse initiale qui excite le mode croissant fait quitter le voisinage de $L_1$. Une vitesse purement verticale ne l'excite pas dans ce modèle.

### Q16
#### Solution

L'oscillation verticale sert d'horloge. Le flyer part de $\gamma=0$, passe par un maximum puis recoupe $\gamma=0$ après une demi-période. À la fin du tracé, le déplacement horizontal atteint environ $0{,}1\varepsilon$ et $\gamma$ approche de son premier minimum, atteint aux trois quarts d'une période. Comme $T_z\simeq6$ mois d'après Q11, le temps pour atteindre cet éloignement est **de l'ordre de quatre mois**.

*I.C.3) Effet de la pression de radiation*

### Q17
#### Solution

À l'ancien équilibre, la force supplémentaire est dirigée vers la Terre, suivant $+\vec e_x$. La force effective sans radiation a une dérivée axiale **positive** à $L_1$ (coefficient $A>0$). Pour qu'elle compense la radiation, il faut donc se placer à une abscisse plus petite. **L'équilibre se déplace vers le Soleil, donc plus loin de la Terre.** À masse et surface données, augmenter $R$ amplifie ce déplacement.

**I.D – Fabrication des flyers**

*I.D.1) Le dioxyde de titane*

### Q18
#### Solution

Les huit sommets et le centre donnent $8/8+1=2$ atomes de titane. Dans la maille conventionnelle du rutile, deux oxygènes sont intérieurs et quatre sont partagés par deux mailles sur les faces de base : $2+4/2=4$. La population est **$2\,\mathrm{Ti}$ et $4\,\mathrm O$**, soit deux unités $\mathrm{TiO_2}$.

### Q19
#### Solution

Le volume est $a^2c$ et la masse est celle de deux unités de formule, avec $M_{\mathrm{TiO_2}}=79{,}9\ \mathrm{g\,mol^{-1}}$. Donc

$$\boxed{\rho=\frac{2M_{\mathrm{TiO_2}}}{\mathcal N_A a^2c}\simeq4{,}25\times10^3\ \mathrm{kg\,m^{-3}}.}$$

*I.D.2) Synthèse du dioxyde de titane par anodisation*

### Q20
#### Solution

Le titane est l'**anode positive** où se produit l'oxydation. Le platine est la **cathode négative** où l'eau est réduite. Une écriture avec les ions hydroxyde est :

$$\mathrm{Ti}+4\,\mathrm{OH^-}\longrightarrow\mathrm{TiO_2}+2\,\mathrm{H_2O}+4\,e^-,$$

$$4\,\mathrm{H_2O}+4\,e^-\longrightarrow2\,\mathrm{H_2}+4\,\mathrm{OH^-}.$$

Le bilan est

$$\boxed{\mathrm{Ti(s)}+2\,\mathrm{H_2O(l)}\longrightarrow\mathrm{TiO_2(s)}+2\,\mathrm{H_2(g)}.}$$

### Q21
#### Solution

On modélise la couche par des tubes droits, parallèles et de même hauteur, à parois compactes de masse volumique $\rho$ (Q19). On néglige la masse dans les vides et les fonds des tubes. On lit un diamètre intérieur typique $d_i\simeq30\ \mathrm{nm}$ sur la figure 7. Les barres d'échelle des vues détaillées donnent un diamètre extérieur de l'ordre de $d_o\simeq150\ \mathrm{nm}$.

En supposant les tubes tangents en réseau triangulaire, on divise l'aire de la couronne par l'aire $\sqrt{3}\,d_o^2/2$ attribuée à chaque tube. La fraction solide vaut

$$\phi=\frac{\pi}{2\sqrt3}\left[1-\left(\frac{d_i}{d_o}\right)^2\right]\simeq0{,}87.$$

$$\boxed{\rho_{\rm nano}=\rho\phi\simeq3{,}7\times10^3\ \mathrm{kg\,m^{-3}}.}$$

### Q22
#### Solution

Une mole d'oxyde correspond à quatre moles d'électrons. La charge totale $Q=I\Delta t$ vaut $22{,}5\ \mathrm C$. Avec $F=\mathcal N_Ae$, la masse maximale d'oxyde est

$$m_{\max}=\frac{M_{\mathrm{TiO_2}}Q}{4F}\simeq4{,}66\ \mathrm{mg}.$$

Pour une couche de hauteur $H$ sur $S=3{,}14\ \mathrm{cm^2}$ (unité d'aire rétablie), on obtient

$$\boxed{\theta=\frac{\rho_{\rm nano}SH}{m_{\max}}\simeq\frac{\phi H}{3{,}50\ \mathrm{\mu m}}.}$$

La figure 7 donne $H\simeq3{,}5\ \mathrm{\mu m}$. On déduit de la fraction solide estimée en Q21 une masse d'oxyde d'environ $4{,}1\ \mathrm{mg}$ et **$\theta\simeq0{,}87$**, soit environ $90\,\%$ compte tenu du modèle géométrique. Une dissolution d'oxyde ou des réactions concurrentes peuvent expliquer une efficacité inférieure à l'unité.

**I.E – Coût de la mise en orbite des flyers**

### Q23
#### Solution

L'asymptote verticale est à la distance **$\varepsilon\simeq1{,}5\times10^6\ \mathrm{km}$ de la Terre**, position de $L_1$ sans radiation. Pour une surface éclairée donnée, l'accélération de radiation tend vers zéro lorsque la masse tend vers l'infini. Inversement, une masse finie réfléchissante ne peut être en équilibre exactement à $L_1$ sans autre force.

### Q24
#### Solution

On prend l'unité de masse surfacique indiquée en légende de la figure 8.

Les courbes $\rho_s=5\ \mathrm{g\,m^{-2}}$ et $R=3{,}2\,\%$ se croisent pour une distance à la Terre d'environ $1{,}7\times10^6\ \mathrm{km}$. On lit une ordonnée légèrement inférieure à 20, soit une masse d'environ $1{,}9\times10^{10}\ \mathrm{kg}$. Au tarif de 100 dollars par kilogramme,

$$\boxed{C_{\rm transport}\simeq1{,}9\times10^{12}\ \text{dollars}.}$$

Ce transport seul représente environ **$2\,\%$ du PIB mondial de 2021**. Il resterait à financer la fabrication et le maintien en position.

## Partie II — Agir sur Terre — Rénovation énergétique des bâtiments

**II.A – L'existant**

*II.A.1) Puissance de chauffage nécessaire à la résidence*

### Q25
#### Solution

La conductance totale de déperdition est $K=\sum_j U_jS_j+\psi L_{\rm ponts}$. Les contributions successives sont de 17 854, 2 354, 5 791, 4 111 et 3 877 watts par kelvin. Au total, $K\simeq33\,988\ \mathrm{W\,K^{-1}}$ pour toute la résidence. En régime stationnaire,

$$\boxed{P_c=K(T_{i,\rm ref}-T_{e,\rm ref})\simeq884\ \mathrm{kW}.}$$

Cette puissance est inférieure aux $998\ \mathrm{kW}$ de la chaudière.

*II.A.2) Chauffage au gaz naturel*

### Q26
#### Solution

La combustion complète d'une mole de méthane produit une mole de $\mathrm{CO_2}$ et deux moles d'eau. Avec l'eau liquide, l'enthalpie de combustion vaut $-393+2(-285)-(-75)=-888\ \mathrm{kJ\,mol^{-1}}$. Si l'eau sort en vapeur, on ajoute $2\Delta_vH$ : le pouvoir calorifique inférieur molaire est $806{,}6\ \mathrm{kJ\,mol^{-1}}$.

Pour $E=1\,900\ \mathrm{MWh}=6{,}84\times10^{12}\ \mathrm J$ de gaz sur cette base, on obtient

$$\boxed{m_{\mathrm{CO_2}}=\frac{E M_{\mathrm{CO_2}}}{|\Delta_cH|}\simeq3{,}73\times10^5\ \mathrm{kg},\ \text{soit }373\ \mathrm t.}$$

Sur la base du pouvoir calorifique supérieur, on trouverait $339\ \mathrm t$. Si $E$ désigne une chaleur utile, il faut diviser l'estimation par le rendement de chaudière exprimé sur la même base.

**II.B – Action à court terme : équilibrage du réseau de chauffage**

### Q27
#### Solution

Sur une tranche de longueur $\mathrm dx$, en régime stationnaire sans conduction longitudinale, la diminution du débit d'enthalpie de l'eau est la puissance cédée latéralement :

$$Q_m c\,[T(x)-T(x+\mathrm dx)]=g(T(x)-T_e)\,\mathrm dx.$$

D'où

$$
\boxed{\begin{aligned}
\frac{\mathrm dT}{\mathrm dx}+\frac{T}{\xi}&=\frac{T_e}{\xi},\\
\xi&=Q_mcr.
\end{aligned}}
$$

### Q28
#### Solution

L'écart $T-T_e$ vérifie l'équation homogène et vaut $T_0-T_e$ à l'entrée. Ainsi

$$\boxed{T(x)=T_e+(T_0-T_e)e^{-x/\xi}.}$$

### Q29
#### Solution

En l'absence de transfert entre logements et de stockage de chaleur, les flux linéiques à travers les deux résistances sont égaux : $(T-T_i)/r_1=(T_i-T_e)/r_2$. D'où

$$\boxed{T_i(x)=T_e+\frac{r_2}{r_1+r_2}[T(x)-T_e].}$$

Pour le transfert de l'eau vers l'extérieur, $r=r_1+r_2$.

### Q30
#### Solution

Posons $\kappa=r_2/r$. La température intérieure vaut $T_i(x)=T_e+\kappa(T_0-T_e)e^{-x/\xi}$ et décroît. L'entrée minimale est donc réglée par $T_i(L)=T_{\min}$. Avec $\xi=5{,}73\ \mathrm{km}$,

$$\boxed{T_0=T_e+\frac{T_{\min}-T_e}{\kappa}e^{L/\xi}\simeq79{,}85\,^\circ\mathrm C.}$$

Le premier logement est alors à environ $24{,}0\,^\circ\mathrm C$.

### Q31
#### Solution

Dans le réseau parfaitement équilibré, $P_{\rm eq}=L(T_{\min}-T_e)/r_2=75{,}0\ \mathrm{kW}$.

Dans le réseau en série réglé selon Q30, le profil intérieur vérifie $T_i(x)-T_e=(T_{\min}-T_e)e^{(L-x)/\xi}$. L'intégration des pertes $(T_i-T_e)\,\mathrm dx/r_2$ donne $P_{\text{série}}\simeq89{,}8\ \mathrm{kW}$ et

$$\boxed{\frac{P_{\text{série}}-P_{\rm eq}}{P_{\rm eq}}=\frac{e^{L/\xi}-1}{L/\xi}-1\simeq19{,}7\,\%.}$$

### Q32
#### Solution

Posons $Q_1=Q_m-Q_{m,2}$ et $\xi_1=Q_1cr$. Le circuit principal arrive en $J$ à $T_e+(T_0-T_e)e^{-x_J/\xi_1}$, la dérivation calorifugée à $T_0$. Par conservation du débit d'enthalpie lors du mélange,

$$\boxed{T(J^+)=T_e+(T_0-T_e)\left[\frac{Q_1}{Q_m}e^{-x_J/\xi_1}+\frac{Q_{m,2}}{Q_m}\right].}$$

### Q33
#### Solution

La figure 14 compare les fractions de débit dérivé 0, 0,4, 0,5 et 0,6. Pour $q=0{,}6$, la température juste avant $J$ tombe à environ $18\,^\circ\mathrm C$.

Avec $q=0{,}5$, elle atteint tout juste $19\,^\circ\mathrm C$ et le dernier logement reste à environ $19{,}2\,^\circ\mathrm C$. Avec $q=0{,}4$, le refroidissement de l'eau au retour est plus marqué, ce qui augmente les pertes totales à température d'entrée fixée. On retient **$Q_{m,2}=0{,}50\ \mathrm{kg\,s^{-1}}$**.

Pour le calcul des pertes à température d'entrée fixée, on utilise Q28, Q29 et Q32. Posons $q=Q_{m,2}/Q_m$, $b=L/(2\xi)$ et $E_b=e^{-b}$. Pour $x_J=L/2$, les écarts $T_i-T_e$, rapportés à $\kappa(T_0-T_e)$, ont pour minima sur les deux branches successives

$$
\begin{aligned}
p(q)&=e^{-b/(1-q)} &&\text{en }J^-,\\
g(q)&=E_b[(1-q)p(q)+q] &&\text{en }L.
\end{aligned}
$$

À température d'entrée fixée, $g$ croît avec $q$, ce qui réduit la puissance soutirée. Le seuil de confort est $E_b^2$, atteint en $J^-$ pour $q=1/2$, en accord avec la figure.

### Q34
#### Solution

Les deux courbes de la figure 14 partent de la même température. La puissance fournie est $Q_mc[T_0-T(L)]$ et est proportionnelle à $1-g(q)$ à $T_0$ fixé. Au réglage retenu en Q33, l'économie relative au circuit initial est

$$\boxed{\frac{g(1/2)-E_b^2}{1-E_b^2}=\frac{E_b(1-E_b)}{2(1+E_b)}\simeq3{,}7\,\%.}$$

Une intégration graphique des aires sous les profils $q=0$ et $q=0{,}5$, mesurées à partir de la référence $T_e=7\,^\circ\mathrm C$ donne un gain du même ordre, entre $3$ et $4\,\%$.

**II.C – Actions à moyen terme**

*II.C.1) Isolation thermique par l'extérieur*

### Q35
#### Solution

Notons $f_m=U_m S_m/K\simeq0{,}525$ la part initiale des murs. Pour une épaisseur $e_i$ de conductivité $\lambda$, le nouveau coefficient est $U'_m=(1/U_m+e_i/\lambda)^{-1}$.

Seules les pertes murales changent. En imposant $S_m(U_m-U'_m)=\mu K$, on obtient, pour $\mu<f_m$,

$$\boxed{e_i=\frac{\lambda}{U_m}\frac{\mu}{f_m-\mu}.}$$

Pour $\mu=45\,\%$, on trouve $e_i\simeq0{,}070\ \mathrm m$.

**Une seule couche de 12 cm suffit.** Elle réduit les pertes totales de $47{,}9\,\%$, contre $50{,}1\,\%$ pour deux couches. Le gain supplémentaire n'est que de $2{,}2$ points pour environ $1{,}41$ million d'euros de panneaux en plus, hors pose : la seconde couche est peu intéressante dans ce modèle.

*II.C.2) Remplacement de la chaudière par une pompe à chaleur*

### Q36
#### Solution

Pour une pompe ditherme réversible, l'égalité de Clausius et le premier principe donnent

$$\boxed{\mathrm{COP}_{\rm rev}=\frac{T_h}{T_h-T_f}=\frac{343{,}15}{70-7}\simeq5{,}45.}$$

À $+7\,^\circ\mathrm C$ extérieur et $70\,^\circ\mathrm C$ en sortie d'eau, la figure D indique **$1{,}76$ en priorité COP et $1{,}80$ en priorité puissance**. Les deux performances réelles sont très inférieures à la borne réversible.

### Q37
#### Solution

Sur le diagramme, $h$ croît vers la droite et $p$ vers le haut. Le tracé fléché est le suivant :

| Trajet | Construction |
|---|---|
| $1\to2$ | Partir de $p_1=6\ \mathrm{bar}$, $T_1=10\,^\circ\mathrm C$, en vapeur surchauffée. Monter sur l'isentropique de 1 jusqu'à l'isotherme $90\,^\circ\mathrm C$ ; on obtient $p_2$. |
| $2\to3$ | Suivre l'horizontale $p_2$ vers la gauche jusqu'au **liquide saturé**, sur le bord gauche du domaine diphasé. |
| $3\to4$ | Descendre verticalement, à $h_4=h_3$, jusqu'à $6\ \mathrm{bar}$. |
| $4\to1$ | Revenir horizontalement vers la droite : vaporisation puis surchauffe. |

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

### Q38
#### Solution

En négligeant les variations d'énergie cinétique et potentielle, le compresseur adiabatique reçoit par unité de masse $h_2-h_1$, et le condenseur cède $h_2-h_3$. Ainsi

$$\boxed{\mathrm{COP}_{\rm cycle}=\frac{h_2-h_3}{h_2-h_1}.}$$

On lit environ $145\ \mathrm{kJ\,kg^{-1}}$ de chaleur cédée et $40\ \mathrm{kJ\,kg^{-1}}$ de travail reçu. Le cycle donne donc **$\mathrm{COP}_{\rm cycle}\simeq3{,}6$**, contre $1{,}76$ et $1{,}80$ pour la machine documentée à $70\,^\circ\mathrm C$. La compression réelle n'est pas isentropique, des pertes de charge et des consommations auxiliaires s'ajoutent, et les conditions d'échange avec l'air et l'eau peuvent différer de celles du cycle modélisé.

### Q39
#### Solution

Le bilan de puissance au condenseur donne, en priorité puissance à $70\,^\circ\mathrm C$,

$$\boxed{D_m=\frac{P_{\rm chaud}}{h_2-h_3}\simeq\frac{58{,}70}{145}\ \mathrm{kg\,s^{-1}}\simeq0{,}40\ \mathrm{kg\,s^{-1}}.}$$

Ce débit total de frigorigène correspond à environ $1{,}5\times10^3\ \mathrm{kg\,h^{-1}}$, soit environ un cinquième du débit nominal d'eau de la fiche. Les $2\times5{,}5\ \mathrm{kg}$ désignent la masse de frigorigène présente dans la machine.

### Q40
#### Solution

Au nominal de la fiche, le nombre d'unités couvrant la puissance calculée en Q25 serait

$$\boxed{N=\left\lceil\frac{883{,}7}{58{,}70}\right\rceil=16.}$$

Quinze unités ne donnent que $880{,}5\ \mathrm{kW}$. **Réserve de dimensionnement :** les $58{,}70\ \mathrm{kW}$ sont annoncés à $+7\,^\circ\mathrm C$, tandis que la pointe est calculée à $-7\,^\circ\mathrm C$. Il faut la puissance unitaire à $-7\,^\circ\mathrm C$ pour garantir la couverture de cette pointe.

À $+7\,^\circ\mathrm C$, le besoin du bâtiment à $19\,^\circ\mathrm C$ est $12K\simeq408\ \mathrm{kW}$, soit sept unités nominales.

### Q41
#### Solution

Par MWh de chaleur utile, le coût électrique vaut $200/\mathrm{COP}$ euros, contre $90/\eta_g$ euros pour une chaudière de rendement $\eta_g$. À $\mathrm{COP}=1{,}80$, on paie **environ 111 euros contre 90 euros si $\eta_g=1$**. La PAC n'économise de l'argent sur l'énergie que si

$$\boxed{\mathrm{COP}>\frac{200}{90}\eta_g.}$$

À ce point nominal, il faudrait donc $\eta_g<0{,}81$ pour que la PAC soit moins chère, hors investissement et entretien.

La combustion du méthane émet environ $196\ \mathrm{kg}$ de $\mathrm{CO_2}$ par MWh de gaz sur PCI (Q26). Pour une électricité d'intensité carbone $I_e$ en $\mathrm{kg\,CO_2e/MWh}$, les émissions d'usage diminuent si

$$\boxed{\frac{I_e}{\mathrm{COP}}<\frac{196}{\eta_g}.}$$

À rendement gaz unité, le seuil est voisin de **$350\ \mathrm{kg\,CO_2e/MWh}$ électrique**. Le remplacement peut donc réduire les émissions avec une électricité peu carbonée, sans être rentable à $70\,^\circ\mathrm C$. Il faut aussi considérer le COP saisonnier et les fuites éventuelles de R407C : la charge complète d'une machine représente $19{,}5\ \mathrm t$ équivalent $\mathrm{CO_2}$ **si elle est entièrement relâchée**. L'isolation et l'abaissement de la température d'eau amélioreraient l'intérêt de la PAC.

## Bilan

La distance de $L_1$ à la Terre est bien de l'ordre de $1{,}5$ million de kilomètres, mais la stabilité verticale ne suffit pas au maintien du nuage, et son transport seul aurait un coût considérable. Pour la résidence, le modèle distingue trois gains de nature différente : quelques pour cent par dérivation hydraulique, près de la moitié des déperditions par une couche d'isolation murale, et un gain carbone conditionnel par électrification du chauffage. À eau très chaude, ce dernier n'implique pas un gain financier.
