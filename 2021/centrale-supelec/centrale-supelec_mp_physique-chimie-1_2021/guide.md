# Centrale-Supélec MP — Physique-chimie 1 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | Claude Sonnet 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f4e3fb807d50761822288847fafe4c8fd9218ae0#diff-10340873d4e96b930ca5a440d371a90b52f3aadfe0aa5d4dda4873ccb268c1e9) |

## Présentation du sujet

**La ruée vers l’or** relie trois propriétés d’une même nanoparticule à trois mesures : un taux d’occupation de surface, une élévation de température et un spectre d’absorption. L’épreuve dure 4 heures, calculatrice autorisée.

- **I, Q1–Q12 :** distinguer les conditions favorables à l’équilibre de celles qui accélèrent la réaction ; construire une isotherme d’adsorption de deux façons et la tester sur des mesures.
- **II, Q13–Q23 :** passer d’un bilan local dans le gel à un bilan global pour la sphère. La difficulté est de distinguer température de surface, moyenne temporelle et moyenne volumique.
- **III, Q24–Q33 :** linéariser le modèle de Drude, puis éliminer le courant entre la dynamique des électrons et les équations de Maxwell. Les deux pentes de la figure 3 ont des significations et des unités différentes.
- **IV, Q34–Q41 :** calculer le champ de rappel, puis la réponse d’un oscillateur forcé. La question finale demande de confronter la prédiction aux propriétés observées, et non de supposer l’accord acquis.

**Organisation possible :** 10 min de lecture, 60 min pour I, 45 min pour II, 60 min pour III, 50 min pour IV et 15 min de vérifications. Les questions de cinétique Q6–Q7 et les bilans Q13–Q19 sont accessibles indépendamment du calcul statistique. En cas de blocage sur l’équation de propagation, (III.3) permet de reprendre à Q31. La figure 3 se lit à une dizaine de pourcents près (une pente par graphe) ; la maille de l’or donne une estimation indépendante à comparer à cette lecture.

## Partie I — Utilisation des nanoparticules d’or en catalyse hétérogène

Le taux de conversion porte sur les molécules **transformées chimiquement**, le taux d’occupation sur les sites **portant une molécule adsorbée**. Ils ne décrivent pas le même équilibre.

**I.A – Influences de la température, de la pression et de la composition du mélange gazeux sur l’oxydation du monoxyde de carbone**

### Q1
> [!INDICATION]
> Fixer d’abord le coefficient du dioxygène comme demandé. Combien de molécules de CO peuvent recevoir chacune un atome d’oxygène supplémentaire ?

#### Solution

La transformation de CO en $\mathrm{CO_2}$ conserve un atome de carbone et ajoute un atome d’oxygène par molécule. Une molécule de dioxygène fournit deux de ces atomes. En précisant les phases :

$$\boxed{2\,\mathrm{CO(g)}+\mathrm{O_2(g)}\rightleftharpoons2\,\mathrm{CO_2(g)}}$$

> [!PIEGE]
> Écrire la réaction pour une mole de CO serait chimiquement correct, mais changerait la constante demandée en Q2 : diviser tous les coefficients par deux revient à prendre la racine carrée de la constante.

### Q2
> [!INDICATION]
> Calculer séparément les sommes « produits moins réactifs » pour les enthalpies et pour les entropies.

> [!INDICATION]
> Relier l’enthalpie libre standard à la constante par un logarithme. Avant l’application numérique, choisir une seule unité d’énergie.

#### Solution

La loi de Hess appliquée aux enthalpies de formation donne, pour la réaction écrite, à 298 K :

$$\Delta_{\mathrm r}H^\circ=2(-393{,}5)-2(-110{,}6)=-565{,}8\ \mathrm{kJ\,mol^{-1}}.$$

Le dioxygène est le corps simple de référence de l’oxygène : son enthalpie standard de formation est nulle, **pas son entropie**. Pour les entropies molaires, on trouve

$$\Delta_{\mathrm r}S^\circ=2(213{,}7)-2(197{,}6)-204{,}8=-172{,}6\ \mathrm{J\,mol^{-1}\,K^{-1}}.$$

L’entropie diminue, ce qui est cohérent avec la diminution de la quantité totale de gaz. On utilise ensuite

$$\begin{aligned}
\Delta_{\mathrm r}G^\circ&=\Delta_{\mathrm r}H^\circ-T\Delta_{\mathrm r}S^\circ\\
&\simeq-5{,}144\times10^5\ \mathrm{J\,mol^{-1}},\\
\ln K^\circ&=-\frac{\Delta_{\mathrm r}G^\circ}{RT}\simeq207{,}7.
\end{aligned}$$

D’où **$K^\circ(298\ \mathrm K)\simeq1{,}6\times10^{90}$**, sans unité. C’est une indication sur la position de l’équilibre, pas sur le temps nécessaire pour l’atteindre.

### Q3
> [!INDICATION]
> Prendre comme unité de quantité de matière la quantité initiale de CO. Le taux de conversion fixe alors directement une case du tableau d’avancement.

> [!INDICATION]
> Recalculer le nombre total de moles avant de passer aux pressions partielles. Il ne reste pas constant.

#### Solution

Soit $n_0$ la quantité initiale de CO. L’avancement $\xi$ vérifie $2\xi=\alpha n_0$. Écrivons toutes les quantités en unités de $n_0$ :

| État | CO | $\mathrm{O_2}$ | $\mathrm{CO_2}$ | Total |
|---|---:|---:|---:|---:|
| Initial | $1$ | $\sigma$ | $0$ | $1+\sigma$ |
| Conversion $\alpha$ | $1-\alpha$ | $\sigma-\alpha/2$ | $\alpha$ | $1+\sigma-\alpha/2$ |

Le quotient réactionnel est construit avec les activités $p_i/P^\circ$. On peut le factoriser en laissant apparaître un rapport de pressions partielles :

$$Q_{\rm r}=\left(\frac{p_{\mathrm{CO_2}}}{p_{\mathrm{CO}}}\right)^2\frac{P^\circ}{p_{\mathrm{O_2}}}.$$

Le premier rapport vaut $\alpha/(1-\alpha)$. Pour le dioxygène, on applique la loi de Dalton : $p_{\mathrm{O_2}}=P(\sigma-\alpha/2)/(1+\sigma-\alpha/2)$. À l’équilibre, $Q_{\rm r}=K^\circ(T)$ ; la relation recherchée est donc

$$\boxed{\frac{\alpha_e^2(1+\sigma-\alpha_e/2)}{(1-\alpha_e)^2(\sigma-\alpha_e/2)}=K^\circ(T)\frac{P}{P^\circ}}$$

Elle détermine $\alpha_e$ entre $0$ et $\min(1,2\sigma)$ pour un mélange initial contenant les deux réactifs.

> [!METHODE]
> Pour contrôler la puissance de $P/P^\circ$ dans un quotient réactionnel de gaz parfaits, sommer les coefficients stœchiométriques algébriques des gaz. Ici leur somme vaut $-1$.

### Q4
> [!INDICATION]
> Séparer trois effets : celui de la température sur $K^\circ$, celui de la pression sur le quotient réactionnel et celui du catalyseur sur la vitesse.

#### Solution

La loi de van ’t Hoff s’écrit

$$\frac{\mathrm d\ln K^\circ}{\mathrm dT}=\frac{\Delta_{\mathrm r}H^\circ}{RT^2}.$$

L’oxydation étant exothermique, $K^\circ$ augmente lorsqu’on refroidit. À température fixée, une compression ne change pas $K^\circ$, mais divise le quotient réactionnel par le facteur d’augmentation de la pression, à composition instantanément inchangée. Partant de l’équilibre, on a alors $Q_{\rm r}<K^\circ$ : la réaction évolue dans le sens direct. **Basse température et forte pression favorisent donc l’oxydation.**

La basse température est cependant défavorable à la vitesse. Un catalyseur fournit un chemin réactionnel de plus faible barrière d’activation. Il permet de consommer le CO plus rapidement, notamment lorsque les gaz sont encore froids, sans modifier la limite thermodynamique de conversion.

### Q5
> [!INDICATION]
> Sur la figure 1, quelle grandeur reste représentée par une horizontale quand on change la composition initiale à température et pression fixées ?

> [!INDICATION]
> Pour éviter toute ambiguïté de lecture, isoler le facteur de $F$ qui contient $\sigma$ et étudier son sens de variation.

#### Solution

Le niveau à atteindre est $K^\circ P/P^\circ$, indépendant de $\sigma$. À conversion fixée, le facteur qui varie est

$$\frac{1+\sigma-\alpha/2}{\sigma-\alpha/2}=1+\frac{1}{\sigma-\alpha/2}.$$

Il diminue lorsque $\sigma$ augmente. Or, à $\sigma$ fixé, ce facteur et le facteur $\alpha^2/(1-\alpha)^2$ sont tous deux croissants en $\alpha$ sur le domaine physique. Si l’on augmente $\sigma$, il faut donc aller **plus à droite** pour rejoindre l’horizontale : $\alpha_e$ augmente.

Il faut **favoriser un excès de dioxygène**. Le seuil stœchiométrique est $\sigma=0{,}5$, non $\sigma=1$. En dessous de ce seuil, même la consommation de tout le dioxygène ne suffirait pas à convertir tout le CO. Sur la figure 1, les courbes $\sigma=5$ et $\sigma=10$ sont presque confondues : au-delà de quelques fois le seuil, augmenter $\sigma$ n’apporte plus grand-chose, car $F\to[\alpha/(1-\alpha)]^2$ quand $\sigma\to\infty$.

**I.B – Modèle de Langmuir de l’adsorption**

**I.B.1) Modèle cinétique**

### Q6
> [!INDICATION]
> Un événement d’adsorption et un événement de désorption ont des effets opposés sur le nombre de sites occupés. Pour chacun, identifier la population de sites disponible.

#### Solution

L’adsorption nécessite à la fois une molécule de CO dans le gaz et un site vacant ; les ordres imposés conduisent au terme $k_ap(1-\theta)$. La désorption ne peut se produire que sur un site occupé et contribue avec le signe opposé. Il en résulte

$$\boxed{\dot\theta=k_a p(1-\theta)-k_d\theta}$$

Cette loi a le bon comportement aux bornes : pour une surface vide, elle ne permet que l’adsorption, et pour une surface pleine, seulement la désorption.

### Q7
> [!INDICATION]
> À l’équilibre les échanges microscopiques ne s’arrêtent pas. Quelle égalité doivent vérifier leurs vitesses ?

#### Solution

Les deux vitesses se compensent. En rassemblant les termes en $\theta$, on trouve $(k_ap+k_d)\theta=k_ap$. La solution, avec $K=k_a/k_d$, est

$$\boxed{\theta_{\rm eq}=\frac{Kp}{1+Kp}}$$

**Lecture de l’isotherme.** Pour $Kp\ll1$, l’occupation est proportionnelle à la pression. Pour $Kp\gg1$, le nombre fini de sites impose la saturation à $\theta=1$. La demi-occupation est obtenue à $p=1/K$. Si $p$ est exprimée en pascals, $K$ s’exprime en $\mathrm{Pa^{-1}}$ : il ne s’agit pas du $K^\circ$ sans dimension de la réaction d’oxydation.

**I.B.2) Modèle statistique**

### Q8
> [!INDICATION]
> Distinguer l’énergie associée au nombre d’occupants et le nombre de choix possibles pour leurs emplacements.

#### Solution

Chaque site vacant apporte zéro, chaque site occupé apporte $-\varepsilon$, sans terme d’interaction entre sites. L’énergie est donc **$E(n)=-n\varepsilon$**.

Les sites sont équivalents du point de vue énergétique. On peut néanmoins occuper tel emplacement plutôt que tel autre. Il faut choisir les $n$ emplacements sans les ordonner, d’où

$$\boxed{g_n=\frac{N!}{n!(N-n)!}}$$

En particulier, il n’y a qu’une réalisation de la surface vide et une seule de la surface pleine.

### Q9
> [!INDICATION]
> Le facteur de Boltzmann porte sur une réalisation. La question porte sur toutes les réalisations qui ont le même $n$.

#### Solution

Les $g_n$ réalisations ont le même poids $e^{-\beta E(n)}$. La somme des poids de tous les arrangements de la surface est précisément $Z$, donc

$$\boxed{P(n)=\frac{g_n e^{-\beta E(n)}}{Z}}$$

La somme des $P(n)$ sur $0\le n\le N$ vaut bien 1. Le signe de l’énergie est important : le poids d’une réalisation à $n$ occupants est ici $e^{+\beta n\varepsilon}$.

### Q10
> [!INDICATION]
> Chercher comment faire descendre le facteur $n$ devant l’exponentielle dans la somme définissant $Z$.

#### Solution

À $\varepsilon$ et $N$ fixés, on peut dériver chaque terme de la somme finie. On obtient

$$\frac{\partial Z}{\partial\beta}=\varepsilon\sum_{n=0}^N n\,g_n e^{\beta n\varepsilon}.$$

Pour faire apparaître $P(n)$, il manque la normalisation par $Z$. Or diviser la dérivée de $Z$ par $Z$ revient à dériver $\ln Z$. Ainsi $\partial_\beta\ln Z=\varepsilon\sum_n nP(n)$, et

$$\boxed{\langle n\rangle=\frac{1}{\varepsilon}\frac{\partial\ln Z}{\partial\beta}}$$

> [!METHODE]
> Le même raisonnement donne en général $-\partial_\beta\ln Z=\langle E\rangle$ à niveaux fixés. Ici l’énergie mesure directement le nombre d’occupants, avec un facteur négatif.

### Q11
> [!INDICATION]
> Réécrire le poids à $n$ occupants comme la puissance $n$ d’un poids élémentaire, puis reconnaître un binôme.

> [!INDICATION]
> Faire la dérivation de Q10 avant d’identifier le poids élémentaire à une fonction de la pression.

#### Solution

Posons $x=e^{\beta\varepsilon}$. En comptant les configurations de même occupation, on a

$$Z=\sum_{n=0}^N\binom Nn x^n=(1+x)^N.$$

On dérive $\ln Z=N\ln(1+x)$ en utilisant $\partial_\beta x=\varepsilon x$. La relation de Q10 donne $\langle n\rangle=Nx/(1+x)$ : chaque site a donc une probabilité d’occupation $x/(1+x)$.

En appliquant la proportionnalité admise $x=C(T)p$, on trouve

$$\theta=\frac{C(T)p}{1+C(T)p}.$$

L’identification avec la loi cinétique à toute pression impose **$C(T)=K=k_a/k_d$**.

> [!PIEGE]
> À température et énergie de liaison fixées, le seul nombre $e^{\beta\varepsilon}$ ne peut pas varier avec la pression. Le postulat final du sujet représente le **poids relatif effectif** d’un site occupé en contact avec le gaz. La disponibilité d’une molécule dans le gaz intervient en plus du gain énergétique d’adsorption.

**I.B.3) Confrontation de mesures expérimentales au modèle de Langmuir**

### Q12
> [!INDICATION]
> L’isotherme s’inverse : calculer à partir de chaque couple mesuré la valeur de $K$ qu’il exigerait.

> [!INDICATION]
> Estimer $K$ avec les premiers points seulement. Pour tester l’extrapolation, réutiliser ensuite cette même valeur sans la réajuster.

#### Solution

À très faible pression, la pente à l’origine est $K$. Pour tenir compte du fait que $\theta$ n’est pas strictement négligeable aux premiers points, on inverse la formule exacte :

$$K_{\rm app}(p)=\frac{\theta}{p(1-\theta)}.$$

| $p$ (Pa) | $\theta$ mesuré | $K_{\rm app}$ ($\mathrm{Pa^{-1}}$) |
|---:|---:|---:|
| 5,6 | 0,06 | 0,0114 |
| 11,1 | 0,09 | 0,0089 |
| 16,7 | 0,15 | 0,0106 |

La dispersion n’empêche pas de retenir **$K\simeq0{,}010\ \mathrm{Pa^{-1}}$**. À pression plus élevée, testons directement les taux d’occupation :

| $p$ (Pa) | Prévision avec ce $K$ | Mesure |
|---:|---:|---:|
| 266,6 | 0,73 | 0,50 |
| 533,3 | 0,84 | 0,59 |
| 1336,0 | 0,93 | 0,79 |

Les écarts sont dans le même sens et beaucoup plus grands que les petites fluctuations des premiers points. **Le paramètre de basse pression fait saturer la surface trop vite.** La tendance croissante des mesures ne suffit donc pas à valider l’isotherme à paramètre unique sur tout l’intervalle.

## Partie II — Imagerie des nanoparticules d’or

On traite deux systèmes : le **gel**, dans lequel la température est un champ, et la **sphère**, dont la température est supposée uniforme. Le flux de puissance qui sort du second entre dans le premier.

**II.A – Équation de la diffusion thermique en géométrie sphérique**

### Q13
> [!INDICATION]
> Examiner la géométrie, l’état initial et la condition à la surface. Le gel « voit-il » la direction du faisceau qui fournit la puissance à l’or ?

#### Solution

Une rotation autour du centre laisse inchangés le gel homogène infini et la sphère. Elle laisse aussi inchangée la température initiale uniforme. Enfin, le chauffage laser n’intervient pour le gel que par la température uniforme de la surface $T_s(t)$. Il n’y a donc pas de direction distinguée dans les données de l’équation thermique. Par symétrie, deux points à la même distance du centre ont la même température : **$T=T(r,t)$.**

### Q14
> [!INDICATION]
> Choisir un système de gel délimité par deux surfaces sur lesquelles la température est uniforme.

> [!INDICATION]
> Faire le bilan avec des puissances orientées vers les $r$ croissants aux deux rayons. Leurs surfaces ne sont pas identiques.

#### Solution

Dans le gel, la loi de Fourier donne la densité de flux radial $j_r=-\kappa\,\partial_rT$. La puissance orientée vers les $r$ croissants est $\Phi(r,t)=4\pi r^2j_r(r,t)$.

Prenons la couche fixe de rayon intérieur $r$ et d’épaisseur $\mathrm dr$. Elle ne contient pas de source. Sa capacité thermique vaut $C_g4\pi r^2\mathrm dr$ au premier ordre. La puissance qui lui reste est $\Phi(r,t)-\Phi(r+\mathrm dr,t)$, d’où, pendant $\mathrm dt$,

$$C_g4\pi r^2\mathrm dr\,\partial_tT\,\mathrm dt=-\partial_r\Phi(r,t)\,\mathrm dr\,\mathrm dt.$$

En remplaçant $\Phi$ et en simplifiant :

$$\boxed{C_g\,\partial_tT=\frac{\kappa}{r^2}\partial_r\!\left(r^2\partial_rT\right)}$$

> [!PIEGE]
> Si l’on fait la différence des seules densités de flux, on oublie l’augmentation de l’aire avec le rayon et l’on retrouve, à tort, l’équation de diffusion plane.

**II.B – Température dans le milieu en régime stationnaire**

### Q15
> [!INDICATION]
> Utiliser la forme de l’équation portant sur $rT$. Deux constantes d’intégration appellent deux conditions aux limites.

#### Solution

En régime stationnaire, il ne s’accumule plus d’énergie dans la couche. L’équation équivaut à $\mathrm d^2(rT)/\mathrm dr^2=0$. Ainsi $rT=Ar+B$. Lorsque $r$ tend vers l’infini, le gel reste à la température du milieu lointain, donc $A=T_0$. Le contact parfait en $a$ impose $B=a(T_s-T_0)$. Finalement,

$$\boxed{T(r)-T_0=(T_s-T_0)\frac{a}{r}}$$

La décroissance en $1/r$ concerne **l’écart** à la température lointaine, non la température absolue.

### Q16
> [!INDICATION]
> Calculer la puissance et non la densité de flux. Choisir la normale sortant de la sphère.

#### Solution

Un écart positif $\delta T_s=T_s-T_0$ impose un gradient radial négatif. Le flux est donc sortant. En insérant la dérivée du profil de Q15 dans la loi de Fourier intégrée sur une sphère, on trouve

$$\begin{aligned}
\Phi(r)&=-4\pi r^2\kappa\frac{\mathrm dT}{\mathrm dr}\\
&=4\pi a\kappa\,\delta T_s.
\end{aligned}$$

Cette puissance est indépendante du rayon : en régime stationnaire, tout ce qui sort de l’or traverse chaque sphère extérieure. En particulier,

$$\boxed{P_{\rm sph\to milieu}=4\pi a\kappa\,\delta T_s}$$

> [!METHODE]
> Lire la relation sous la forme « puissance = conductance thermique × écart de température ». Ici la conductance du gel vu depuis la sphère est $G=4\pi a\kappa$, en $\mathrm{W\,K^{-1}}$.

**II.C – Température de surface de la nanosphère**

### Q17
> [!INDICATION]
> Changer de système : il s’agit maintenant du volume d’or entier. Distinguer la puissance absorbée du laser et celle évacuée vers le gel.

#### Solution

La sphère de volume $V=4\pi a^3/3$ est isotherme. Pendant $\mathrm dt$, elle reçoit $P_{\rm abs}\,\mathrm dt$ et cède $G\,\delta T_s\,\mathrm dt$ au gel, avec la conductance de Q16 dont le sujet admet ici l’usage instantané. Son bilan d’énergie est

$$VC_{\rm Au}\frac{\mathrm dT_s}{\mathrm dt}=P_{\rm abs}(t)-G\,\delta T_s.$$

La température $T_0$ est constante ; la dérivée de $T_s$ est donc aussi celle de $\delta T_s$. La division par $G$ donne

$$\boxed{\tau\,\dot{\delta T_s}+\delta T_s=\frac{P_{\rm abs}(t)}{4\pi\kappa a}}$$

La constante de temps est le rapport capacité thermique sur conductance :

$$\boxed{\tau=\frac{VC_{\rm Au}}{G}=\frac{a^2C_{\rm Au}}{3\kappa}}$$

Le quotient $\mathrm{(J/K)/(W/K)}$ vaut une seconde. La dépendance en $a^2$ vient de la capacité, proportionnelle à $a^3$, et de la conductance, proportionnelle à $a$.

### Q18
> [!INDICATION]
> La puissance est la somme d’un terme constant et d’un terme harmonique. Leur appliquer séparément l’équation du premier ordre.

> [!INDICATION]
> Pour estimer un retard dans une réponse harmonique, former le produit sans dimension de la pulsation par le temps de réponse.

#### Solution

Posons $D=P_0/(4\pi\kappa a)$. La composante constante de la solution est $D$. Pour la composante oscillante, le rapport de la réponse à sa valeur quasi statique est $1/(1+i\Omega\tau)$. En régime établi,

$$\delta T_s(t)=D\left[1+\frac{\cos(\Omega t-\arctan(\Omega\tau))}{\sqrt{1+(\Omega\tau)^2}}\right].$$

La constante de temps calculée avec le rayon de 10 nm vaut $1{,}39\times10^{-10}\ \mathrm s$. Il faut convertir la fréquence en pulsation : $\Omega=2\pi\times700\times10^3\ \mathrm{rad\,s^{-1}}$. Ainsi $\Omega\tau\simeq6{,}1\times10^{-4}$ : le gain est pratiquement égal à un et le retard de phase négligeable. Il reste

$$\boxed{T_s(t)\simeq T_0+D\bigl(1+\cos(\Omega t)\bigr)}$$

Cette formule ne décrit pas le très court transitoire en $e^{-t/\tau}$ qui dépend de l’état de la sphère à la mise en route.

### Q19
> [!INDICATION]
> La composante modulée a-t-elle une moyenne sur une période ? On peut aussi moyenner directement l’équation différentielle.

#### Solution

En régime périodique, la dérivée d’une grandeur périodique a une moyenne nulle. L’équation de Q17 donne donc la moyenne sans même exiger $\Omega\tau\ll1$ :

$$\overline{\delta T_s}=\frac{\langle P_{\rm abs}\rangle}{4\pi\kappa a}.$$

La moyenne du cosinus étant nulle, $\langle P_{\rm abs}\rangle=P_0$. Avec $P_0=0{,}375\times10^{-6}\ \mathrm W$, on en déduit

$$\boxed{\overline{\delta T_s}\simeq5{,}0\ \mathrm K}$$

Il s’agit de l’élévation moyenne, pas de l’élévation maximale, qui est pratiquement le double d’après Q18.

**II.D – Température du gel autour de la sphère**

### Q20
> [!INDICATION]
> Repérer séparément les dépendances en $r$ de l’amplitude et de la phase du terme oscillant.

#### Solution

L’amplitude de la partie modulée est proportionnelle à $r^{-1}\exp[-(r-a)/r_{\rm th}]$. Le facteur $1/r$ est géométrique ; **$r_{\rm th}$ est la distance sur laquelle l’enveloppe exponentielle est divisée par $e$**. La phase est en outre retardée de $(r-a)/r_{\rm th}$ radians. La partie constante ne subit pas cette décroissance exponentielle.

La même structure apparaît pour un champ électromagnétique harmonique dans un bon conducteur : son amplitude décroît sur une **épaisseur de peau** et sa phase varie avec la profondeur. Les deux longueurs de pénétration diminuent lorsque la fréquence augmente.

### Q21
> [!INDICATION]
> Évaluer la solution donnée pour le gel à la position où on connaît déjà la température.

#### Solution

En $r=a$, le facteur exponentiel vaut un et le déphasage est nul. On trouve $T(a,t)-T_0=(\alpha/a)(1+\cos(\Omega t))$. Au contact parfait, cette quantité est $\delta T_s(t)$. La comparaison avec Q18 fournit

$$\boxed{\alpha=a\overline{\delta T_s}=\frac{P_0}{4\pi\kappa}}$$

Cette constante a l’unité $\mathrm{K\,m}$, cohérente avec le terme de température $\alpha/r$. Elle n’est pas le taux de conversion noté $\alpha$ en partie I.

### Q22
> [!INDICATION]
> Effectuer la moyenne temporelle à rayon fixé avant d’intégrer sur les rayons.

> [!INDICATION]
> Une moyenne volumique n’est pas une moyenne uniforme en $r$. Quelle fraction du volume occupe une couche d’épaisseur $\mathrm dr$ ?

#### Solution

À $r$ fixé, même avec le déphasage spatial, la moyenne sur une période du terme en cosinus est nulle. L’élévation qui reste est $\alpha/r$. Le gel étudié occupe la région $a<r<r_{\rm th}$. En divisant par le volume de cette région, on trouve

$$\begin{aligned}
\overline{\delta T}
&=\frac{\int_a^{r_{\rm th}}(\alpha/r)\,4\pi r^2\,\mathrm dr}{(4\pi/3)(r_{\rm th}^3-a^3)}\\
&=\frac{3\alpha}{2}\frac{r_{\rm th}^2-a^2}{r_{\rm th}^3-a^3}.
\end{aligned}$$

Dans l’approximation demandée, retirer ou non le petit volume de la sphère d’or ne change pas le terme dominant. On remplace $\alpha$ par la valeur de Q21 :

$$\boxed{\overline{\delta T}\simeq\frac{3a}{2r_{\rm th}}\overline{\delta T_s}}$$

Numériquement, $r_{\rm th}=\sqrt{2\kappa/(\Omega C_g)}\simeq255\ \mathrm{nm}$. On a bien $a/r_{\rm th}\simeq0{,}039$. La moyenne vaut **environ $0{,}29\ \mathrm K$**. Elle est très inférieure à la valeur de surface, car la majeure partie du volume est éloignée de la particule.

### Q23
> [!INDICATION]
> Un indice modifié change le chemin optique sans nécessairement modifier sensiblement l’intensité du faisceau sonde. Comment rendre un déphasage observable ?

#### Solution

On peut séparer un faisceau sonde en deux bras d’un interféromètre, par exemple de Mach-Zehnder. L’un traverse le gel près de la nanoparticule chauffée, l’autre sert de référence. La variation de chemin optique dans le bras sonde crée le déphasage

$$\delta\varphi=\frac{2\pi}{\lambda_s}\int \delta n\,\mathrm dl,$$

où $\lambda_s$ est la longueur d’onde de la sonde dans le vide. On recombine sur un détecteur. En réglant le point de fonctionnement au milieu d’une frange, l’intensité varie **linéairement** avec le petit déphasage. La composante du signal à la fréquence de modulation du chauffage peut être extraite par détection synchrone.

> [!PIEGE]
> Se placer exactement au maximum d’une frange serait peu sensible : la dérivée de l’intensité par rapport à la phase y est nulle.

## Partie III — Propriétés optiques du métal or

On passe d’un modèle mécanique de la vitesse moyenne à un modèle électromagnétique du matériau. Dans cette partie, $\tau$ est le **temps de relaxation électronique**, sans lien avec le temps thermique de Q17. La convention temporelle est $e^{+i\omega t}$.

**III.A – Mouvement des électrons libres**

### Q24
> [!INDICATION]
> Développer le produit vectoriel de la force magnétique en termes d’ordre zéro et d’ordre un. Quelles grandeurs sont nulles au repos ?

#### Solution

La force de Lorentz est $-e(\vec E+\vec v\times\vec B)$. Dans le modèle de vitesse moyenne, $\vec v_0=\vec 0$ malgré l’agitation microscopique, et $\vec B_0=\vec 0$. Le seul produit magnétique restant est alors $\vec v_1\times\vec B_1$, d’ordre deux. **Aucun terme magnétique ne subsiste au premier ordre.** L’hypothèse non relativiste conduit au même constat : pour une onde plane, $\|\vec B_1\|$ est de l’ordre de $\|\vec E_1\|/c$ (au facteur d’indice près), donc la force magnétique vaut environ $\|\vec v_1\|/c\ll1$ fois la force électrique.

Cet argument tient à l’absence de champ magnétique statique. En présence d’un tel champ, le produit de la vitesse perturbée par le champ statique devrait être conservé.

### Q25
> [!INDICATION]
> Partir de la densité de courant d’une population de porteurs. Linéariser avant de dériver par rapport au temps.

#### Solution

Les ions du réseau, fixes, ne transportent pas de courant. Pour les électrons, $\vec j=-e n_e\vec v$. La vitesse moyenne non perturbée est nulle et $n_{e1}\vec v_1$ est du second ordre. Il reste

$$\boxed{\vec j_1=-e n_{e0}\vec v_1}$$

Le nombre $n_{e0}$ est constant. En multipliant (III.1) par $-e n_{e0}/m_e$, on transforme le membre de gauche en $\partial_t\vec j_1$. Le terme de frottement devient $-\vec j_1/\tau$, d’où

$$\boxed{\partial_t\vec j_1+\tau^{-1}\vec j_1=\frac{n_{e0}e^2}{m_e}\vec E_1}$$

Le signe du terme électrique est positif : si le champ est constant, le courant de dérive établi est dans le sens du champ, bien que les électrons se déplacent en sens inverse.

**III.B – Relation de dispersion**

### Q26
> [!INDICATION]
> Identifier successivement les surfaces d’égale phase, le sens dans lequel elles se déplacent et la direction que prend le champ électrique réel à un point donné.

#### Solution

Prenons $n=n'-i n''$ sur la branche physique. À une phase initiale près, le champ réel est proportionnel à

$$e^{-n''\omega x/c}\cos(\omega t-n'\omega x/c)\,\vec e_y.$$

À un instant donné, tous les points d’un plan $x$ constant ont le même champ : l’onde est **plane**. Un même état de phase se déplace vers les $x$ croissants pour $n'>0$ : c’est une onde **progressive**, même si son amplitude diminue en chemin. Le champ électrique oscille selon $y$, donc perpendiculairement à la propagation. Par Maxwell-Faraday, le champ magnétique harmonique est selon $z$ : l’onde est **transverse**. Enfin, au cours du temps, l’extrémité du champ électrique réel décrit un segment selon $y$ : la **polarisation est rectiligne**.

### Q27
> [!INDICATION]
> Avant d’écrire le théorème de Gauss local, calculer la charge nette en ajoutant ions et électrons, et non la seule charge des électrons.

#### Solution

La densité de charge des ions vaut $+e n_{e0}$ et ne varie pas. Les électrons apportent $-e(n_{e0}+n_{e1})$. La densité totale vaut donc $-e n_{e1}$. En décrivant explicitement le courant de conduction par $\vec j_1$, on utilise les équations de Maxwell suivantes :

$$\begin{aligned}
\nabla\cdot\vec E_1&=-\frac{e n_{e1}}{\varepsilon_0},\\
\nabla\cdot\vec B_1&=0,\\
\nabla\times\vec E_1&=-\partial_t\vec B_1,\\
\nabla\times\vec B_1&=\mu_0\vec j_1+\frac{1}{c^2}\partial_t\vec E_1.
\end{aligned}$$

Ici $1/c^2=\mu_0\varepsilon_0$. La réponse électronique est déjà contenue dans le courant : il ne faut pas la compter une deuxième fois en remplaçant aussi $\varepsilon_0$ par la permittivité de Drude.

### Q28
> [!INDICATION]
> Dans la divergence cartésienne, par rapport à quelle coordonnée dérive-t-on la composante selon $y$ ?

#### Solution

On a $\nabla\cdot\vec E_1=\partial_y E_{1y}$, car les autres composantes sont nulles. Or $E_{1y}$ ne dépend que de $x$ et de $t$. La divergence est donc nulle, même si le champ varie fortement avec $x$. Par Maxwell-Gauss,

$$\boxed{n_{e1}(M,t)=0}$$

Les électrons peuvent porter un courant transverse sans produire d’accumulation locale de charge dans cette onde.

### Q29
> [!INDICATION]
> Éliminer d’abord le champ magnétique par un double rotationnel. Ne pas supprimer le terme de courant.

> [!INDICATION]
> Une fois obtenue une équation contenant $\partial_t\vec j_1$, chercher l’opérateur temporel qui permet d’utiliser directement Q25.

#### Solution

Prenons le rotationnel de Maxwell-Faraday. D’après l’identité du formulaire et Q28, $\nabla\times(\nabla\times\vec E_1)=-\Delta\vec E_1$. Le membre de droite est $-\partial_t(\nabla\times\vec B_1)$ ; Maxwell-Ampère fournit donc

$$\Delta\vec E_1=\mu_0\partial_t\vec j_1+c^{-2}\partial_t^2\vec E_1.$$

Il reste à se débarrasser de $\vec j_1$. L’équation de Drude est $(\partial_t+\tau^{-1})\vec j_1=\varepsilon_0\omega_p^2\vec E_1$, où

$$\omega_p^2=\frac{n_{e0}e^2}{m_e\varepsilon_0}.$$

Puisque les coefficients sont constants, l’opérateur $\partial_t+\tau^{-1}$ commute avec la dérivée temporelle. En l’appliquant à l’équation d’onde multipliée par $c^2$, on trouve

$$\boxed{(\partial_t+\tau^{-1})(c^2\Delta-\partial_t^2)\vec E_1=\omega_p^2\partial_t\vec E_1}$$

> [!METHODE]
> Avec une loi d’évolution du courant, l’élimination par un opérateur différentiel évite d’introduire une intégrale temporelle et de devoir en fixer la constante.

### Q30
> [!INDICATION]
> Remplacer les dérivées par leurs multiplicateurs sur l’exponentielle choisie dans le sujet. Garder $n$ complexe pendant tout le calcul.

#### Solution

La dérivée temporelle donne $i\omega$. La dérivée spatiale seconde selon $x$ donne $-n^2\omega^2/c^2$ ; il n’y a pas de dépendance en $y,z$. Après simplification par le champ, l’équation de Q29 se réduit à

$$(i\omega+\tau^{-1})(1-n^2)\omega^2=i\omega\omega_p^2.$$

En divisant numérateur et dénominateur par $i$ dans la fraction donnant $1-n^2$, il vient

$$\boxed{n^2=1-\frac{\omega_p^2}{\omega^2-i\omega/\tau}}$$

> [!PIEGE]
> Le signe de la partie imaginaire dépend de la convention temporelle. Importer une formule établie avec $e^{-i\omega t}$ sans la conjuguer change le signe des pertes.

### Q31
> [!INDICATION]
> Introduire la fréquence de relaxation $1/\tau$ pour alléger l’algèbre. Rationaliser le dénominateur avant l’identification.

#### Solution

Notons $\gamma=1/\tau$. Pour $\omega>0$,

$$\begin{aligned}
\frac{1}{\omega^2-i\gamma\omega}
&=\frac{\omega^2+i\gamma\omega}{\omega^4+\gamma^2\omega^2}\\
&=\frac{1+i\gamma/\omega}{\omega^2+\gamma^2}.
\end{aligned}$$

La fraction étant soustraite à 1 dans (III.3), la partie imaginaire de $n^2$ est négative. Le sujet définit précisément $\varepsilon_2$ avec un signe moins. On lit ainsi

$$\boxed{\varepsilon_1=1-\frac{\omega_p^2}{\omega^2+\tau^{-2}}}$$

$$\boxed{\varepsilon_2=\frac{\omega_p^2}{\omega\tau(\omega^2+\tau^{-2})}}$$

Ces deux quantités sont sans dimension et $\varepsilon_2$ est positive.

### Q32
> [!INDICATION]
> Repérer le petit paramètre au dénominateur. Pour comparer les termes, distinguer $\varepsilon_1$ de la contribution des électrons à $\varepsilon_1$.

#### Solution

Écrivons $\omega^2+\tau^{-2}=\omega^2[1+(\omega\tau)^{-2}]$. Si $\omega\tau\gg1$, la correction dans le crochet est petite. En conservant le premier terme dissipatif, on obtient

$$\begin{aligned}
\varepsilon_1&\simeq1-\frac{\omega_p^2}{\omega^2},\\
\varepsilon_2&\simeq\frac{\omega_p^2}{\omega^3\tau}.
\end{aligned}$$

Les expressions exactes donnent $\varepsilon_2=(1-\varepsilon_1)/(\omega\tau)$. Ainsi $\varepsilon_2\ll1-\varepsilon_1$. Par exemple, dans le domaine métallique $\omega\ll\omega_p$ avec $\omega\tau\gg1$, la partie réelle est grande, négative, et **$|\varepsilon_1|\gg\varepsilon_2$**. Cette dernière comparaison ne vaut pas uniformément : près de la pulsation où $\varepsilon_1$ s’annule, une petite partie dissipative peut devenir prépondérante.

### Q33
> [!INDICATION]
> Remplacer la pulsation par la longueur d’onde dans les deux expressions de Q32. Identifier ce que mesure une **pente**, pas une ordonnée.

> [!INDICATION]
> Pour une vérification indépendante, compter les atomes effectivement contenus dans la maille et repérer sa ligne de contact entre voisins.

#### Solution

L’abscisse des deux graphes est $\lambda^2$, mais leurs ordonnées ne sont pas les mêmes. En remplaçant $\omega$ par $2\pi c/\lambda$ dans Q32, on trouve

$$\begin{aligned}
-\varepsilon_1&\simeq -1+\frac{\omega_p^2}{(2\pi c)^2}\lambda^2,\\
\frac{\varepsilon_2}{\lambda}&\simeq\frac{\omega_p^2}{(2\pi c)^3\tau}\lambda^2.
\end{aligned}$$

Soient $A$ et $B$ les pentes respectives des droites Au. On lit deux points éloignés sur chaque droite, puis on forme la différence des ordonnées divisée par celle des abscisses. Il faut convertir **les deux axes** en unités SI : $A$ est en $\mathrm{m^{-2}}$, $B$ en $\mathrm{m^{-3}}$. Le décalage vertical arbitraire du premier tracé est sans effet sur $A$. La première pente donne $\omega_p=2\pi c\sqrt A$, puis

$$\boxed{n_{e0}=\frac{m_e\varepsilon_0(2\pi c)^2}{e^2}A}$$

Le rapport des pentes élimine $\omega_p^2$ :

$$\boxed{\tau=\frac{A}{2\pi c B}}$$

**Lecture de la figure 3 (droites Au).** Sur (a), la droite s’élève d’environ $185$ quand $\lambda^2$ passe de $0$ à $3{,}7\ \mu\mathrm m^2$ : $A\simeq50\ \mu\mathrm m^{-2}=5\times10^{13}\ \mathrm{m^{-2}}$. Sur (b), la droite passe près de l’origine et atteint $\varepsilon_2/\lambda\simeq13\ \mu\mathrm m^{-1}$ pour $\lambda^2\simeq3{,}7\ \mu\mathrm m^2$ : $B\simeq3{,}5\ \mu\mathrm m^{-3}=3{,}5\times10^{18}\ \mathrm{m^{-3}}$. Ces lectures valent à une dizaine de pourcents près. On en tire $\omega_p=2\pi c\sqrt A\simeq1{,}33\times10^{16}\ \mathrm{rad\,s^{-1}}$ et

$$\boxed{n_{e0}\simeq5{,}6\times10^{28}\ \mathrm{m^{-3}}\qquad\tau\simeq8\times10^{-15}\ \mathrm s}$$

Le temps $\tau$ est de l’ordre de la dizaine de femtosecondes, et l’hypothèse $\omega\tau\gg1$ est cohérente avec la plage du graphe : $\omega\tau\gtrsim7$ pour $\lambda\lesssim2\ \mu\mathrm m$.

**Comparaison avec les données de l’énoncé.** Avec un électron libre $6s$ par atome, le nombre d’électrons libres par maille est le nombre d’atomes. Les huit sommets contribuent chacun pour $1/8$ et les six faces pour $1/2$, soit quatre atomes. Le contact sur la diagonale d’une face donne $\sqrt2\,d=4r_{\rm at}$ pour l’arête $d$. Avec $r_{\rm at}=135\ \mathrm{pm}$, il vient

$$\boxed{n_{e0}^{\rm crist}=\frac{4}{(2\sqrt2\,r_{\rm at})^3}\simeq7{,}2\times10^{28}\ \mathrm{m^{-3}}}$$

Les deux densités sont du même ordre de grandeur (rapport d’environ $0{,}8$) : l’écart d’environ 20 % est compatible avec les approximations (un électron libre par atome, rayon atomique approché, électrons liés ignorés par le modèle de Drude). Inversement, la maille prévoirait une pente $A$ d’environ $6{,}4\times10^{13}\ \mathrm{m^{-2}}$, soit $64\ \mu\mathrm m^{-2}$, à comparer aux $50\ \mu\mathrm m^{-2}$ lus ; cette valeur est une **prévision de la maille**, pas une lecture de la figure. La géométrie de la maille ne renseigne pas le temps de relaxation.

## Partie IV — Résonance plasmon des nanoparticules d’or

Dans le métal massif, une onde transverse peut entraîner un courant sans accumulation de charge. Dans une particule finie, le déplacement des électrons par rapport aux ions laisse apparaître des charges non compensées près de la surface. Leur champ produit le rappel collectif.

**IV.A – Pulsation propre d’une nanoparticule d’or**

### Q34
> [!INDICATION]
> Commencer par une seule boule uniformément chargée. Sur une surface de Gauss intérieure, seule une fraction de sa charge est enfermée.

> [!INDICATION]
> Superposer les deux champs au **même point** en faisant attention à leurs origines distinctes.

#### Solution

Considérons une boule de centre $C$ et de densité uniforme $\rho$. À la distance $u<R$, le champ est radial, de composante $E_u$ constante sur la sphère de rayon $u$. Le théorème de Gauss donne

$$4\pi u^2 E_u=\frac{4\pi u^3\rho}{3\varepsilon_0}.$$

En notation vectorielle, le champ intérieur vaut donc $\rho\,\overrightarrow{CM}/(3\varepsilon_0)$. Appliquons ce résultat aux ions de centre $O$ et de densité $+e n_{e0}$, puis aux électrons de centre $O_e$ et de densité opposée. Pour un point $M$ intérieur aux deux boules :

$$\vec E_{\rm int}(M)=\frac{e n_{e0}}{3\varepsilon_0}\left(\overrightarrow{OM}-\overrightarrow{O_eM}\right).$$

La différence des vecteurs est $\overrightarrow{OO_e}=\vec r(t)$ ; le point d’observation disparaît :

$$\boxed{\vec E_{\rm int}=\frac{e n_{e0}}{3\varepsilon_0}\vec r(t)}$$

Le champ est **uniforme dans la zone de recouvrement**, qui représente presque toute la sphère pour $\|\vec r\|\ll R$. Il est dans le sens du déplacement électronique, mais la charge d’un électron est négative : sa force est opposée au déplacement. Son coefficient de rappel divisé par la masse vaut $n_{e0}e^2/(3m_e\varepsilon_0)$, d’où la pulsation propre $\Omega=\omega_p/\sqrt3$ dans ce modèle.

> [!PIEGE]
> Dans la fine région qui n’appartient qu’à une seule des deux boules, on ne peut pas appliquer deux fois la formule du champ intérieur. L’uniformité établie est exacte dans leur intersection.

**IV.B – Modélisation de la réponse d’une nanoparticule à une excitation électromagnétique**

### Q35
> [!INDICATION]
> Appliquer la deuxième loi de Newton au nuage entier. La force d’entraînement est le produit de sa charge totale par le champ incident.

#### Solution

La charge totale du nuage est $-Ne$, où $N=(4\pi/3)R^3n_{e0}$, et sa masse est $Nm_e$. Le champ incident varie peu à son échelle ; on peut l’évaluer au centre $O$. Le champ de séparation calculé en Q34 produit, dans le modèle de petit déplacement, la force harmonique $-Nm_e\Omega^2\vec r$. En l’absence de pertes, l’équation mécanique est donc

$$Nm_e\ddot{\vec r}=-Nm_e\Omega^2\vec r-Ne\vec E_1(O,t).$$

Masse, rappel et charge sont tous proportionnels au nombre d’électrons. Après simplification,

$$\boxed{\ddot{\vec r}+\Omega^2\vec r=-\frac e{m_e}\vec E_1(O,t)}$$

### Q36
> [!INDICATION]
> Chercher la réponse à la fréquence imposée, et non le mouvement libre. Quel multiplicateur représente deux dérivations temporelles ?

#### Solution

Notons par un soulignement les représentations complexes avec le facteur temporel $e^{i\omega t}$. La dérivée seconde multiplie le déplacement par $(i\omega)^2$. En régime forcé, l’équation de Q35 devient $(\Omega^2-\omega^2)\underline{\vec r}=-(e/m_e)\underline{\vec E}_1$. Ainsi,

$$\boxed{\underline{\vec r}=-\frac{e\,\underline{\vec E}_1(O,t)}{m_e(\Omega^2-\omega^2)}}$$

Cette solution particulière ne contient pas l’oscillation libre dépendant des conditions initiales. À $\omega=\Omega$ le modèle sans pertes n’a pas de réponse forcée sinusoïdale bornée.

### Q37
> [!INDICATION]
> Prendre l’origine au centre des ions pour calculer le moment dipolaire. Quelle charge est située au centre déplacé ?

#### Solution

La contribution dipolaire de la boule ionique, centrée en $O$, est nulle par symétrie. Celle du nuage est sa charge totale multipliée par le vecteur position de son centre : $\vec p=-Ne\vec r$. Comme la nanoparticule est neutre, le résultat ne dépend pas du choix d’origine. En passant à la notation complexe et en utilisant Q36 :

$$\underline{\vec p}=\frac{Ne^2}{m_e(\Omega^2-\omega^2)}\,\underline{\vec E}_1.$$

Cela s’écrit bien $\underline{\vec p}=\varepsilon_0\alpha(\omega)\underline{\vec E}_1$, avec

$$\boxed{\alpha(\omega)=\frac{Ne^2}{\varepsilon_0m_e(\Omega^2-\omega^2)}}$$

À basse fréquence, le dipôle induit est dans le sens du champ ; le déplacement des électrons, lui, est en sens inverse.

### Q38
> [!INDICATION]
> Faire apparaître la densité électronique dans l’expression de Q37 et utiliser la définition de la pulsation plasma.

#### Solution

Le nombre de porteurs est le produit du volume par $n_{e0}$. La combinaison $n_{e0}e^2/(m_e\varepsilon_0)$ est précisément $\omega_p^2$. La polarisabilité s’écrit donc

$$\boxed{\alpha(\omega)=\frac{4\pi R^3}{3}\frac{\omega_p^2}{\Omega^2-\omega^2}}$$

C’est le produit d’un volume par un rapport sans dimension ; **$[|\alpha|]=L^3$**. La dénomination « complexe » renvoie à une relation entre représentations complexes ; dans ce premier modèle sans pertes, le coefficient est réel hors résonance.

### Q39
> [!INDICATION]
> Examiner la limite statique, les deux côtés de la pulsation propre et la limite à grande fréquence. Distinguer le signe de la réponse de son module.

#### Solution

Avec $\omega_p^2=3\Omega^2$, le module s’écrit

$$|\alpha(\omega)|=4\pi R^3\frac{\Omega^2}{|\Omega^2-\omega^2|}.$$

- En statique, $|\alpha|=4\pi R^3$ : le nuage se décale jusqu’à l’équilibre entre excitation et rappel.
- Pour $0<\omega<\Omega$, le dénominateur diminue : la réponse en phase croît jusqu’au pôle.
- Pour $\omega>\Omega$, $\alpha$ change de signe et le module décroît. À grande fréquence, l’inertie limite le déplacement et le module tend vers zéro en $1/\omega^2$.

Le pôle exprime une **résonance collective**, pas un moment physiquement infini. Un terme de frottement $\gamma\dot{\vec r}$ au membre de gauche de Q35 ajoute $i\gamma\omega$ au dénominateur. Il empêche ce dénominateur de s’annuler pour une pulsation réelle positive. Pour des pertes faibles, le pic reste marqué mais **fini, élargi et légèrement déplacé** ; le déphasage varie continûment au passage de la résonance.

### Q40
> [!INDICATION]
> Effectuer indépendamment les deux passages à la limite : milieu extérieur vide, puis indice du métal dans le modèle sans collisions.

#### Solution

Dans le vide, $n_0=1$. Pour retrouver l’oscillateur non amorti, prenons la limite sans pertes de (III.3), soit $n^2=1-\omega_p^2/\omega^2$. Le rapport intervenant dans (IV.1) devient

$$\begin{aligned}
\frac{n^2-1}{n^2+2}
&=\frac{-\omega_p^2/\omega^2}{3-\omega_p^2/\omega^2}\\
&=\frac{\omega_p^2/3}{\Omega^2-\omega^2}.
\end{aligned}$$

Après multiplication par $4\pi R^3$, on retrouve **exactement le résultat de Q38 hors du pôle**. Au voisinage immédiat du pôle, même une faible dissipation ne doit pas être supprimée si l’on veut calculer la hauteur d’un pic.

### Q41
> [!INDICATION]
> Repérer dans (IV.1) la condition qui rend le dénominateur petit, en conservant une perte non nulle pour parler d’absorption.

> [!INDICATION]
> Pour chiffrer le résultat, reprendre la densité d’électrons lue sur la figure 3 en Q33 ; la densité de la maille sert de contrôle. Comparer le domaine spectral calculé, et non seulement la formule, à l’observation citée.

#### Solution

Posons $h=n_0^2$. En prenant la partie imaginaire de (IV.1), on trouve en module

$$|\operatorname{Im}\alpha|=4\pi R^3\frac{3h\varepsilon_2}{(\varepsilon_1+2h)^2+\varepsilon_2^2}.$$

Pour de faibles pertes, la bande d’absorption est centrée approximativement là où $\varepsilon_1+2h$ s’annule. Avec $\varepsilon_1\simeq1-\omega_p^2/\omega^2$, cette condition donne $\omega_v=\omega_p/\sqrt{1+2h}$. Le verre décale donc le pic vers les grandes longueurs d’onde par rapport au vide.

**Précision sur le maximum.** L’annulation de la partie réelle n’est pas une condition exacte d’extremum à pertes finies. Avec les expressions complètes de $\varepsilon_1$ et $\varepsilon_2$ (Q31), un développement au voisinage de $\omega_v$ montre que le maximum de $|\operatorname{Im}\alpha|$ s’écarte de $\omega_v$ d’une quantité relative de l’ordre de $(\omega_v\tau)^{-2}$, soit moins de $10^{-3}$ ici, puisque $\omega_v\tau$ est de l’ordre de 40 d’après Q33. Le temps de relaxation n’intervient donc pas dans l’estimation au premier ordre en faibles pertes.

**Application.** La lecture de la figure 3 en Q33 donne $\omega_p=2\pi c\sqrt A\simeq1{,}33\times10^{16}\ \mathrm{rad\,s^{-1}}$. La couleur se repère par la fréquence, ou par la longueur d’onde correspondante **dans le vide**. Pour $n_0=1{,}5$, $1+2n_0^2=5{,}5$ et

$$\boxed{\lambda_{\rm abs}\simeq\frac{2\pi c}{\omega_p}\sqrt{1+2n_0^2}\simeq330\ \mathrm{nm}}$$

La densité de la maille, $\omega_p=\sqrt{n_{e0}^{\rm crist} e^2/(m_e\varepsilon_0)}\simeq1{,}51\times10^{16}\ \mathrm{rad\,s^{-1}}$, donnerait $293\ \mathrm{nm}$ : la conclusion est la même.

**Interprétation.** Ce pic calculé est ultraviolet : le résultat n’explique pas la sélection d’une couleur rouge dans la lumière visible transmise. Le texte indique en revanche une bande expérimentale vers 520–530 nm pour des particules d’or de 20 nm, une atténuation dans le vert et une apparence rouge. C’est l’extinction sélective réelle qui explique la teinte rubis des vitraux. L’oscillateur de Drude montre pourquoi une résonance existe et comment le milieu la déplace ; la permittivité de l’or dans le visible ne se réduit pas à celle de son seul gaz d’électrons libres.

> [!PIEGE]
> La longueur d’onde **dans** le verre serait divisée par $n_0$ ; ce n’est pas celle des tables de couleurs. Et la bande de 520–530 nm donnée dans le texte est une observation, pas une valeur à réinjecter pour forcer l’accord du calcul.

## Bilan

- **Équilibre ou vitesse ?** Un quotient réactionnel se construit avec des activités sans dimension. Une constante de vitesse ou un temps de relaxation répond à une autre question : celle du délai d’évolution.
- **Quel système pour le bilan ?** Une coquille de gel conduit à une équation locale et fait apparaître le facteur $r^2$. La sphère entière conduit à une équation du premier ordre, gouvernée par le rapport capacité thermique sur conductance.
- **Quelle approximation ?** $\Omega\tau\ll1$ en partie II justifie le suivi quasi instantané du chauffage. $\omega\tau\gg1$ en partie III autorise un développement de la permittivité, sans autoriser à supprimer toute dissipation pour calculer une absorption.
- **Quel test du modèle ?** En Q12, tester les prévisions sur des pressions qui n’ont pas servi à fixer $K$. En Q33, comparer une pente optique à un comptage cristallographique. En Q41, comparer la position calculée du pic à la bande effectivement observée. Ces comparaisons ont un sens même lorsqu’elles mettent en évidence une limite du modèle.
