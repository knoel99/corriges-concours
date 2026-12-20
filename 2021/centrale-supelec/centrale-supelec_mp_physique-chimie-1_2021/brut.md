# Centrale-Supélec MP — Physique-chimie 1 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | Claude Sonnet 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f4e3fb807d50761822288847fafe4c8fd9218ae0#diff-57a39f18cea0bcfd578d70870a940e9c8739d73a44dd355997fd0e697c2ae059) |

## Présentation du sujet

**La ruée vers l’or** est une épreuve de 4 heures, calculatrice autorisée. Les 41 questions portent successivement sur l’oxydation catalytique de CO, le chauffage d’une nanoparticule dans un gel, le modèle de Drude de l’or massif et la résonance plasmon d’une sphère d’or. Les données tabulées de la figure 2 sont exploitables ; les deux droites Au de la figure 3 se lisent à une dizaine de pourcents près.

## Partie I — Utilisation des nanoparticules d’or en catalyse hétérogène

**I.A – Influences de la température, de la pression et de la composition du mélange gazeux sur l’oxydation du monoxyde de carbone**

### Q1
#### Solution

Pour une mole de dioxygène consommée, la conservation du carbone et de l’oxygène donne :

$$\boxed{2\,\mathrm{CO(g)}+\mathrm{O_2(g)}\rightleftharpoons 2\,\mathrm{CO_2(g)}}$$

### Q2
#### Solution

L’enthalpie standard de formation du dioxygène est nulle. Pour la réaction de Q1, à 298 K :

$$\begin{aligned}
\Delta_{\mathrm r}H^\circ &= 2(-393{,}5+110{,}6)=-565{,}8\ \mathrm{kJ\,mol^{-1}},\\
\Delta_{\mathrm r}S^\circ &= 2(213{,}7)-2(197{,}6)-204{,}8=-172{,}6\ \mathrm{J\,K^{-1}\,mol^{-1}},\\
\Delta_{\mathrm r}G^\circ &=\Delta_{\mathrm r}H^\circ-T\Delta_{\mathrm r}S^\circ\simeq-514{,}4\ \mathrm{kJ\,mol^{-1}}.
\end{aligned}$$

Comme $\ln K^\circ=-\Delta_{\mathrm r}G^\circ/(RT)$, on obtient $\ln K^\circ\simeq207{,}7$, soit

$$\boxed{K^\circ(298\ \mathrm K)\simeq1{,}6\times10^{90}}$$

### Q3
#### Solution

Notons $n_0$ la quantité initiale de CO. La quantité consommée est $\alpha n_0$, donc l’avancement est $\alpha n_0/2$. Les quantités de CO, de dioxygène et de dioxyde de carbone, divisées par $n_0$, valent respectivement $1-\alpha$, $\sigma-\alpha/2$ et $\alpha$. Leur somme est $1+\sigma-\alpha/2$.

L’activité du gaz parfait $i$ est $a_i=(n_i/n_{\rm tot})P/P^\circ$. En écrivant $K^\circ=a_{\mathrm{CO_2}}^2/(a_{\mathrm{CO}}^2a_{\mathrm{O_2}})$ à l’équilibre, il vient

$$\boxed{K^\circ(T)=\frac{P^\circ}{P}\frac{\alpha_e^2(1+\sigma-\alpha_e/2)}{(1-\alpha_e)^2(\sigma-\alpha_e/2)}}$$

Pour $\sigma>0$ et une constante finie strictement positive, la racine physique vérifie $0<\alpha_e<\min(1,2\sigma)$.

### Q4
#### Solution

La réaction est exothermique. D’après la loi de van ’t Hoff, $\mathrm d\ln K^\circ/\mathrm dT=\Delta_{\mathrm r}H^\circ/(RT^2)<0$ : **une baisse de température favorise l’oxydation**. La réaction fait passer de trois à deux moles gazeuses ; **une augmentation de pression par compression favorise également l’oxydation**.

À basse température, la transformation peut être lente malgré un équilibre très favorable. **Le catalyseur accélère l’évolution sans modifier $K^\circ$ ni la composition d’équilibre.**

### Q5
#### Solution

À $T,P$ fixées, on cherche l’intersection avec le niveau $F=K^\circ P/P^\circ$. Or

$$F(\alpha)=\left(\frac{\alpha}{1-\alpha}\right)^2\left(1+\frac{1}{\sigma-\alpha/2}\right).$$

Sur le domaine physique, $F$ croît avec $\alpha$ mais décroît avec $\sigma$ à $\alpha$ fixé. L’intersection se déplace donc vers les conversions plus élevées lorsqu’on **augmente la proportion initiale de dioxygène**. Un excès par rapport à la stœchiométrie correspond à $\sigma>1/2$ ; pour $\sigma<1/2$, la conversion est limitée par la borne $2\sigma$. Sur la figure 1, les courbes $\sigma=5$ et $\sigma=10$ sont presque confondues : le gain sature, car $F\to[\alpha/(1-\alpha)]^2$ quand $\sigma\to\infty$, et un excès de quelques fois la stœchiométrie suffit.

**I.B – Modèle de Langmuir de l’adsorption**

**I.B.1) Modèle cinétique**

### Q6
#### Solution

Le taux de sites vacants vaut $1-\theta$. La vitesse nette est la différence entre les vitesses d’adsorption et de désorption :

$$\boxed{\frac{\mathrm d\theta}{\mathrm dt}=k_a p(1-\theta)-k_d\theta}$$

### Q7
#### Solution

À l’équilibre, $k_a p(1-\theta)=k_d\theta$. En posant $K=k_a/k_d$, on obtient l’isotherme de Langmuir :

$$\boxed{\theta=\frac{Kp}{1+Kp}}$$

Le produit $Kp$ est sans dimension.

**I.B.2) Modèle statistique**

### Q8
#### Solution

Les énergies des sites s’ajoutent. Les sites sont équivalents, mais chaque choix de $n$ emplacements occupés parmi $N$ réalise l’état d’énergie considéré. Ainsi,

$$\boxed{E(n)=-n\varepsilon}$$

$$\boxed{g_n=\binom{N}{n}}$$

### Q9
#### Solution

Le poids de chacun des $g_n$ arrangements est $\exp[-\beta E(n)]$. Après normalisation :

$$\boxed{P(n)=\frac{g_n\exp[-\beta E(n)]}{Z}}$$

### Q10
#### Solution

En dérivant la somme de définition de $Z$ à niveaux d’énergie fixés :

$$\begin{aligned}
\frac{\partial\ln Z}{\partial\beta}
&=\frac{1}{Z}\sum_{n=0}^N n\varepsilon\,g_n e^{\beta n\varepsilon}\\
&=\varepsilon\sum_{n=0}^N nP(n).
\end{aligned}$$

Par définition de la moyenne,

$$\boxed{\langle n\rangle=\frac{1}{\varepsilon}\frac{\partial\ln Z}{\partial\beta}}$$

### Q11
#### Solution

La formule du binôme donne $Z=(1+e^{\beta\varepsilon})^N$, donc $\partial_\beta\ln Z=N\varepsilon\,e^{\beta\varepsilon}/(1+e^{\beta\varepsilon})$. Avec Q10, le taux d’occupation vaut :

$$\theta=\frac{\langle n\rangle}{N}=\frac{e^{\beta\varepsilon}}{1+e^{\beta\varepsilon}}.$$

Avec la proportionnalité postulée $e^{\beta\varepsilon}=C(T)p$, la comparaison avec Q7 donne

$$\boxed{C(T)=\frac{k_a}{k_d}=K}$$

On retrouve donc $\theta=Kp/(1+Kp)$. C’est le **poids d’occupation effectif**, incluant la disponibilité des molécules de CO, qui doit être compris comme proportionnel à $p$.

**I.B.3) Confrontation de mesures expérimentales au modèle de Langmuir**

### Q12
#### Solution

Dans le modèle, chaque couple $(p,\theta)$ donne $K_{\rm app}=\theta/[p(1-\theta)]$. Les mesures à $5{,}6$, $11{,}1$ et $16{,}7\ \mathrm{Pa}$ donnent respectivement $1{,}14\times10^{-2}$, $0{,}89\times10^{-2}$ et $1{,}06\times10^{-2}\ \mathrm{Pa^{-1}}$. On retient à faible pression

$$\boxed{K\simeq 1{,}0\times10^{-2}\ \mathrm{Pa^{-1}}}$$

À $533{,}3\ \mathrm{Pa}$, cette valeur prévoit $\theta\simeq0{,}84$ au lieu de $0{,}59$. À $1336\ \mathrm{Pa}$, elle prévoit $0{,}93$ au lieu de $0{,}79$. **L’ajustement aux faibles pressions surestime l’occupation aux fortes pressions.**

## Partie II — Imagerie des nanoparticules d’or

**II.A – Équation de la diffusion thermique en géométrie sphérique**

### Q13
#### Solution

Le gel est homogène, de conductivité scalaire, initialement isotherme et infini. La surface sphérique est imposée isotherme à tout instant. Toutes les données du problème thermique extérieur sont invariantes par rotation autour du centre : **$T$ ne dépend que de $r$ et de $t$.**

### Q14
#### Solution

La puissance thermique traversant vers l’extérieur la sphère de rayon $r$ est, d’après la loi de Fourier,

$$\Phi(r,t)=-4\pi r^2\kappa\,\partial_r T(r,t).$$

Dans la couche de gel comprise entre $r$ et $r+\mathrm dr$, sans source de chaleur, la variation d’énergie pendant $\mathrm dt$ est égale au flux entrant moins le flux sortant, intégré sur $\mathrm dt$ :

$$C_g\,4\pi r^2\mathrm dr\,\partial_tT\,\mathrm dt=[\Phi(r,t)-\Phi(r+\mathrm dr,t)]\,\mathrm dt.$$

En développant au premier ordre en $\mathrm dr$, on obtient

$$\boxed{C_g\,\partial_tT=\frac{\kappa}{r^2}\partial_r(r^2\partial_rT)}$$

**II.B – Température dans le milieu en régime stationnaire**

### Q15
#### Solution

En régime stationnaire, $(rT)''=0$, donc $T=A+B/r$. Les conditions $T(\infty)=T_0$ et $T(a)=T_s$ donnent

$$\boxed{T(r)=T_0+\frac{a}{r}(T_s-T_0)\qquad(r\geq a)}$$

### Q16
#### Solution

La puissance cédée au gel est le flux sortant en $r=a$. Comme $\mathrm dT/\mathrm dr=-a(T_s-T_0)/r^2$, ce flux est d’ailleurs le même pour tout rayon extérieur :

$$\boxed{P_{\rm sph\to milieu}=4\pi a\kappa\,\delta T_s}$$

**II.C – Température de surface de la nanosphère**

### Q17
#### Solution

La capacité thermique de la sphère isotherme est $C_{\rm sph}=4\pi a^3 C_{\rm Au}/3$. Avec la loi de transfert admise en régime variable, le bilan est $C_{\rm sph}\,\mathrm d(\delta T_s)/\mathrm dt=P_{\rm abs}-4\pi a\kappa\,\delta T_s$. Ainsi,

$$\boxed{\delta T_s+\tau\frac{\mathrm d(\delta T_s)}{\mathrm dt}=\frac{P_{\rm abs}(t)}{4\pi\kappa a}}$$

$$\boxed{\tau=\frac{a^2 C_{\rm Au}}{3\kappa}}$$

C’est le quotient d’une capacité en $\mathrm{J\,K^{-1}}$ par une conductance en $\mathrm{W\,K^{-1}}$, donc un temps.

### Q18
#### Solution

Pour la composante sinusoïdale, la réponse de Q17 est multipliée, par rapport à la réponse statique, par $1/(1+i\Omega\tau)$. Avec $a=10^{-8}\ \mathrm m$, on a $\tau\simeq1{,}4\times10^{-10}\ \mathrm s$ et $\Omega\tau\simeq6{,}1\times10^{-4}$. L’atténuation et le déphasage sont négligeables. Après le transitoire,

$$\boxed{T_s(t)\simeq T_0+\frac{P_0}{4\pi\kappa a}\bigl(1+\cos(\Omega t)\bigr)}$$

### Q19
#### Solution

La moyenne du cosinus est nulle. L’élévation moyenne est

$$\boxed{\overline{\delta T_s}=\frac{P_0}{4\pi\kappa a}\simeq 5{,}0\ \mathrm K}$$

**II.D – Température du gel autour de la sphère**

### Q20
#### Solution

**$r_{\rm th}$ est la longueur de pénétration thermique de la modulation.** En plus de la décroissance géométrique en $1/r$, l’amplitude subit un facteur $e^{-1}$ sur cette distance ; le retard de phase augmente d’un radian. On retrouve une atténuation et un déphasage analogues dans **l’effet de peau électromagnétique** dans un bon conducteur.

### Q21
#### Solution

À la surface, la solution du gel donne $T(a,t)-T_0=(\alpha/a)(1+\cos(\Omega t))$. La continuité de la température et Q18 imposent

$$\boxed{\alpha=\frac{P_0}{4\pi\kappa}}$$

### Q22
#### Solution

La moyenne temporelle de $T(r,t)-T_0$ vaut $\alpha/r$, avec $\alpha=a\overline{\delta T_s}$. La moyenne sur le volume de gel entre $a$ et $r_{\rm th}$ est donc

$$\overline{\delta T}=\frac{3\alpha}{2}\frac{r_{\rm th}^2-a^2}{r_{\rm th}^3-a^3}.$$

Le volume de la particule est négligeable à l’échelle du volume considéré. Pour $a\ll r_{\rm th}$,

$$\boxed{\overline{\delta T}\simeq\frac{3a}{2r_{\rm th}}\overline{\delta T_s}}$$

Avec $r_{\rm th}=\sqrt{2\kappa/(\Omega C_g)}\simeq2{,}55\times10^{-7}\ \mathrm m$, on trouve **$\overline{\delta T}\simeq0{,}29\ \mathrm K$**.

### Q23
#### Solution

On peut utiliser un **interféromètre** : un faisceau sonde traverse le gel chauffé, un faisceau de référence traverse une zone non chauffée. La variation de phase relative vaut, pour une longueur d’onde dans le vide $\lambda_s$,

$$\delta\varphi=\frac{2\pi}{\lambda_s}\int_{\rm sonde}\delta n\,\mathrm dl.$$

Une recombinaison en quadrature convertit cette variation de phase en variation d’intensité au premier ordre. Une détection synchrone à $\Omega$ isole la composante modulée.

## Partie III — Propriétés optiques du métal or

**III.A – Mouvement des électrons libres**

### Q24
#### Solution

La force magnétique moyenne est $-e\,\vec v_1\times\vec B_1$ puisque la vitesse moyenne et le champ magnétique au repos sont nuls. **Elle est du second ordre** en la perturbation, contrairement à $-e\vec E_1$, et disparaît dans l’équation linéarisée. L’hypothèse non relativiste conduit au même constat : pour une onde plane, $\|\vec B_1\|$ est de l’ordre de $\|\vec E_1\|/c$ (au facteur d’indice près), donc la force magnétique vaut environ $\|\vec v_1\|/c\ll1$ fois la force électrique.

### Q25
#### Solution

Les ions sont fixes ; le produit $n_{e1}\vec v_1$ est négligeable au premier ordre. Par conséquent,

$$\boxed{\vec j_1=-e n_{e0}\vec v_1}$$

En multipliant l’équation du mouvement par $-e n_{e0}/m_e$, on obtient

$$\boxed{\partial_t\vec j_1+\frac{\vec j_1}{\tau}=\frac{n_{e0}e^2}{m_e}\vec E_1}$$

**III.B – Relation de dispersion**

### Q26
#### Solution

Écrivons $n=n'-i n''$ pour la branche physique vers $+x$. La phase est constante dans les plans $x=\text{constante}$ à un instant donné ; elle progresse selon $+x$ pour $n'>0$. Le facteur $e^{-n''\omega x/c}$ décrit l’atténuation. Le champ électrique est selon $\vec e_y$, et le champ magnétique, d’après Faraday, selon $\vec e_z$. Les champs sont perpendiculaires à $\vec e_x$ et la direction du champ électrique reste fixe : **onde plane, progressive, transverse et polarisée rectilignement selon $y$.**

### Q27
#### Solution

La charge ionique compense la charge électronique au repos ; la densité de charge perturbée est $\rho_1=-e n_{e1}$. Les équations de Maxwell sont

$$\begin{aligned}
\nabla\cdot\vec E_1&=-e n_{e1}/\varepsilon_0,\\
\nabla\cdot\vec B_1&=0,\\
\nabla\times\vec E_1&=-\partial_t\vec B_1,\\
\nabla\times\vec B_1&=\mu_0\vec j_1+c^{-2}\partial_t\vec E_1.
\end{aligned}$$

### Q28
#### Solution

Le champ n’a qu’une composante $E_{1y}$ qui ne dépend pas de $y$. Sa divergence est donc nulle. Par Maxwell-Gauss,

$$\boxed{n_{e1}=0}$$

### Q29
#### Solution

Le rotationnel de Maxwell-Faraday, avec $\nabla\cdot\vec E_1=0$, donne après utilisation de Maxwell-Ampère

$$(c^2\Delta-\partial_t^2)\vec E_1=\frac{1}{\varepsilon_0}\partial_t\vec j_1.$$

Appliquons l’opérateur $\partial_t+1/\tau$ et utilisons Q25. Avec $\omega_p^2=n_{e0}e^2/(m_e\varepsilon_0)$ :

$$\boxed{\left(\partial_t+\frac1\tau\right)(c^2\Delta-\partial_t^2)\vec E_1=\omega_p^2\,\partial_t\vec E_1}$$

### Q30
#### Solution

Sur l’onde de l’énoncé, $\partial_t$ agit par multiplication par $i\omega$ et $\Delta$ par $-n^2\omega^2/c^2$. L’équation de Q29 donne $(i\omega+1/\tau)(1-n^2)\omega^2=i\omega\omega_p^2$. D’où

$$\boxed{n^2=1-\frac{\omega_p^2}{\omega^2-i\omega/\tau}}$$

### Q31
#### Solution

Posons $\gamma=1/\tau$. En multipliant par le conjugué du dénominateur, on a $1/(\omega^2-i\gamma\omega)=(1+i\gamma/\omega)/(\omega^2+\gamma^2)$. L’identification à $\varepsilon_1-i\varepsilon_2$ donne

$$\boxed{\varepsilon_1=1-\frac{\omega_p^2}{\omega^2+\tau^{-2}}}$$

$$\boxed{\varepsilon_2=\frac{\omega_p^2}{\omega\tau(\omega^2+\tau^{-2})}}$$

### Q32
#### Solution

Pour $\omega\tau\gg1$, on néglige $\tau^{-2}$ devant $\omega^2$ au dénominateur :

$$\begin{aligned}
\varepsilon_1&\simeq1-\omega_p^2/\omega^2,\\
\varepsilon_2&\simeq\omega_p^2/(\omega^3\tau).
\end{aligned}$$

Exactement, $\varepsilon_2/(1-\varepsilon_1)=1/(\omega\tau)$. **La partie dissipative est petite devant la contribution électronique à la partie réelle.** Elle est aussi petite devant $|\varepsilon_1|$ hors du voisinage de l’annulation de $\varepsilon_1$.

### Q33
#### Solution

Avec $\lambda=2\pi c/\omega$, les lois de Q32 s’écrivent $-\varepsilon_1\simeq A\lambda^2-1$ et $\varepsilon_2/\lambda\simeq B\lambda^2$, où

$$\begin{aligned}
A&=\omega_p^2/(2\pi c)^2,\\
B&=\omega_p^2/[(2\pi c)^3\tau].
\end{aligned}$$

Il faut mesurer les pentes des deux droites **Au**, en unités SI, indépendamment du décalage vertical du premier tracé. On en déduit

$$\boxed{n_{e0}=\frac{m_e\varepsilon_0}{e^2}(2\pi c)^2 A}$$

$$\boxed{\tau=\frac{A}{2\pi c B}}$$

**Lecture de la figure 3 (droites Au).** Sur (a), la droite s’élève d’environ $185$ quand $\lambda^2$ passe de $0$ à $3{,}7\ \mu\mathrm m^2$ : $A\simeq50\ \mu\mathrm m^{-2}=5\times10^{13}\ \mathrm{m^{-2}}$. Sur (b), la droite passe près de l’origine et atteint $\varepsilon_2/\lambda\simeq13\ \mu\mathrm m^{-1}$ pour $\lambda^2\simeq3{,}7\ \mu\mathrm m^2$ : $B\simeq3{,}5\ \mu\mathrm m^{-3}=3{,}5\times10^{18}\ \mathrm{m^{-3}}$. Ces lectures valent à une dizaine de pourcents près. Il vient $\omega_p=2\pi c\sqrt A\simeq1{,}33\times10^{16}\ \mathrm{rad\,s^{-1}}$, puis

$$\boxed{n_{e0}\simeq5{,}6\times10^{28}\ \mathrm{m^{-3}}\qquad\tau\simeq8\times10^{-15}\ \mathrm s}$$

L’hypothèse $\omega\tau\gg1$ est cohérente : $\omega\tau\gtrsim7$ pour $\lambda\lesssim2\ \mu\mathrm m$.

**Comparaison avec les données de l’énoncé.** En comptant l’électron $6s$ de chaque atome comme libre, la maille cubique à faces centrées contient quatre électrons libres. Pour un rayon atomique $r_{\rm at}$, l’arête est $d=2\sqrt2\,r_{\rm at}$ par contact sur la diagonale d’une face. Ainsi,

$$\boxed{n_{e0}^{\rm crist}=\frac{4}{(2\sqrt2\,r_{\rm at})^3}\simeq7{,}2\times10^{28}\ \mathrm{m^{-3}}}$$

Les deux densités sont du même ordre de grandeur (rapport d’environ $0{,}8$). L’écart d’environ 20 % reste compatible avec les approximations : un électron libre par atome, rayon atomique approché, électrons liés ignorés par le modèle de Drude.

## Partie IV — Résonance plasmon des nanoparticules d’or

**IV.A – Pulsation propre d’une nanoparticule d’or**

### Q34
#### Solution

Soient $O$ le centre de la boule positive, $O_e$ celui du nuage électronique et $\vec r=\overrightarrow{OO_e}$. D’après le théorème de Gauss, le champ intérieur d’une boule uniforme de densité $\rho$ et de centre $C$ vaut $\rho\,\overrightarrow{CM}/(3\varepsilon_0)$. Dans le volume commun aux deux boules,

$$\begin{aligned}
\vec E_{\rm int}(M)&=\frac{e n_{e0}}{3\varepsilon_0}\bigl(\overrightarrow{OM}-\overrightarrow{O_eM}\bigr)\\
&=\frac{e n_{e0}}{3\varepsilon_0}\vec r.
\end{aligned}$$

**Ce champ est uniforme et orienté comme le déplacement.** La force sur un électron est donc une force de rappel, $-m_e(\omega_p^2/3)\vec r$. Pour un petit déplacement, le volume commun représente l’essentiel de la particule ; la formule n’est pas un champ uniforme exact dans la couche de non-recouvrement.

**IV.B – Modélisation de la réponse d’une nanoparticule à une excitation électromagnétique**

### Q35
#### Solution

Le nuage contient $N=(4\pi/3)R^3 n_{e0}$ électrons. Sa masse est $Nm_e$, sa charge $-Ne$, et son rappel harmonique est $-Nm_e\Omega^2\vec r$, avec $\Omega^2=\omega_p^2/3$. Dans le champ extérieur uniforme, la deuxième loi de Newton donne, après division par la masse,

$$\boxed{\ddot{\vec r}+\Omega^2\vec r=-\frac e{m_e}\vec E_1(O,t)}$$

### Q36
#### Solution

En régime forcé à $\omega\ne\Omega$, la dérivée seconde multiplie la représentation complexe par $-\omega^2$. Ainsi,

$$\boxed{\underline{\vec r}=-\frac{e}{m_e(\Omega^2-\omega^2)}\,\underline{\vec E}_1(O,t)}$$

### Q37
#### Solution

Le moment du doublet de charges est dirigé du centre négatif vers le centre positif, donc $\underline{\vec p}=-Ne\,\underline{\vec r}$. Par Q36,

$$\boxed{\underline{\vec p}=\frac{Ne^2}{m_e(\Omega^2-\omega^2)}\,\underline{\vec E}_1=\varepsilon_0\alpha(\omega)\,\underline{\vec E}_1}$$

### Q38
#### Solution

En substituant $N=(4\pi/3)R^3n_{e0}$ dans Q37, on trouve

$$\boxed{\alpha(\omega)=\frac{4\pi R^3}{3}\frac{\omega_p^2}{\Omega^2-\omega^2}}$$

Le quotient des pulsations au carré est sans dimension ; **$|\alpha|$ a la dimension d’un volume**, et s’exprime en $\mathrm{m^3}$.

### Q39
#### Solution

Puisque $\omega_p^2=3\Omega^2$, $|\alpha|$ part de $4\pi R^3$ à pulsation nulle, croît et diverge à l’approche de $\Omega$. Au-delà, il décroît vers zéro en $1/\omega^2$. Le dipôle passe d’une réponse en phase à une réponse en opposition de phase avec le champ. **La divergence marque la résonance de l’oscillateur idéal sans pertes.**

Un frottement proportionnel à la vitesse ajoute un terme $i\gamma\omega$ au dénominateur $\Omega^2-\omega^2$, avec $\gamma>0$. Pour un amortissement faible, **le pic est fini et élargi** et la réponse est déphasée.

### Q40
#### Solution

Dans le vide, $n_0=1$. À la limite sans pertes, $n^2=1-\omega_p^2/\omega^2$. La relation (IV.1) donne alors, hors du pôle,

$$\begin{aligned}
\alpha&=4\pi R^3\frac{-\omega_p^2}{3\omega^2-\omega_p^2}\\
&=\frac{4\pi R^3}{3}\frac{\omega_p^2}{\Omega^2-\omega^2}.
\end{aligned}$$

**On retrouve la polarisabilité de Q37–Q38.**

### Q41
#### Solution

Posons $h=n_0^2$. D’après (IV.1),

$$|\operatorname{Im}\alpha|=4\pi R^3\frac{3h\varepsilon_2}{(\varepsilon_1+2h)^2+\varepsilon_2^2}.$$

Pour de faibles pertes non nulles, le pic se situe à proximité de $\varepsilon_1=-2h$. Avec la partie réelle de Drude de Q32, la pulsation correspondante est $\omega_v=\omega_p/\sqrt{1+2h}$. La longueur d’onde repérée dans le vide vaut donc

$$\boxed{\lambda_{\rm abs}\simeq\frac{2\pi c}{\omega_p}\sqrt{1+2n_0^2}}$$

Avec la valeur de Q33 lue sur la figure 3, $\omega_p\simeq1{,}33\times10^{16}\ \mathrm{rad\,s^{-1}}$. Pour $n_0=1{,}5$, $1+2n_0^2=5{,}5$ et on obtient **$\lambda_{\rm abs}\simeq3{,}3\times10^{-7}\ \mathrm m$, dans l’ultraviolet proche**. La densité de la maille ($\omega_p\simeq1{,}51\times10^{16}\ \mathrm{rad\,s^{-1}}$) donnerait $2{,}93\times10^{-7}\ \mathrm m$ : même conclusion. Les pertes sont négligeables, car $\omega_v\tau$ est de l’ordre de 40.

**Le modèle d’électrons libres ainsi chiffré ne rend pas compte de la couleur rubis.** Le texte indique pour les nanoparticules réelles une bande vers 520–530 nm qui atténue le vert et une apparence rouge par transmission. Il faut distinguer cette observation de la prédiction de Drude, qui néglige notamment la réponse optique des électrons liés.

## Bilan

L’oxydation de CO est thermodynamiquement très favorable à 298 K ; l’intérêt du catalyseur est cinétique. Le modèle de Langmuir ajusté à basse pression surestime les occupations aux fortes pressions. Le chauffage moyen est d’environ 5 K à la surface mais seulement de 0,29 K en moyenne dans le volume de gel étudié. Enfin, le rappel électrostatique du nuage explique l’existence d’une résonance collective et son déplacement avec l’indice extérieur, sans suffire à en prédire la position réelle dans le visible.
