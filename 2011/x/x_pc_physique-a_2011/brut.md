# X PC — Physique A 2011 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L'épreuve dure quatre heures, sans calculatrice. Elle établit la force entre deux dipôles, puis l'utilise pour étudier l'agrégation de colloïdes dans l'eau, la compression d'un gel et la rotation d'un dimère sous champ magnétique.

Les repères Q1–Q5, Q6–Q15, Q16–Q20 et Q21–Q25 correspondent respectivement aux questions I.1–I.5, II.1–II.10, III.1–III.5 et IV.1–IV.5 de l'énoncé.

## Partie I — Interaction dipôle-dipôle

### Q1
#### Solution

On pose $\vec r=\overrightarrow{OM}$, $r=\|\vec r\|$ et $\vec e_r=\vec r/r$. On note $\varepsilon_0$ la permittivité du vide et on choisit le potentiel nul à l'infini. La loi de Coulomb donne, pour $r>0$,

$$\boxed{V(M)=\frac{q}{4\pi\varepsilon_0r}}$$

$$\boxed{\vec E(M)=\frac{q}{4\pi\varepsilon_0r^2}\vec e_r}$$

Dans un plan passant par $O$, on trace des cercles concentriques pour les équipotentielles et des demi-droites issues de $O$ pour les lignes de champ. Les flèches vont de $O$ vers l'extérieur si $q>0$, et vers $O$ si $q<0$. Dans l'espace, les équipotentielles sont des sphères.

Coupe schématique pour $q>0$, avec champ radial et deux équipotentielles.

~~~text
                   ↑
             ╭─────┼─────╮
           ╱       │       ╲
          │    ╭───┼───╮    │
     ←────┼────┼───O───┼────┼────→
          │    ╰───┼───╯    │
           ╲       │       ╱
             ╰─────┼─────╯
                   ↓
~~~

### Q2
#### Solution

L'angle polaire $\theta$ se mesure depuis $+Oz$ et $\phi$ est l'azimut. Les deux charges donnent exactement

$$V(M)=\frac{q}{4\pi\varepsilon_0}\left(\frac{1}{\sqrt{r^2-2r\delta\cos\theta+\delta^2}}-\frac{1}{r}\right)$$

Au premier ordre en $\delta/r$, l'inverse de la distance à la charge positive se développe selon

$$\frac{1}{|\vec r-\delta\vec e_z|}=\frac1r+\frac{\delta\cos\theta}{r^2}+O\left(\frac{\delta^2}{r^3}\right)$$

Le terme monopolaire s'annule. Avec $p=q\delta$, il vient

$$\boxed{V(M)\simeq\frac{p\cos\theta}{4\pi\varepsilon_0r^2}}$$

Le potentiel est indépendant de $\phi$. Les dérivées radiale et polaire donnent

$$\boxed{\vec E(M)\simeq\frac{p}{4\pi\varepsilon_0r^3}\left(2\cos\theta\,\vec e_r+\sin\theta\,\vec e_\theta\right)}$$

Dans chaque demi-plan méridien, le déplacement tangent à une ligne a pour composantes $\mathrm dr$ et $r\,\mathrm d\theta$. Leur rapport est celui des composantes du champ.

$$\frac{\mathrm dr}{r\,\mathrm d\theta}=2\cot\theta$$

$$r=C\sin^2\theta$$

Pour tracer ces lignes, on choisit plusieurs constantes $C>0$. Chaque arc quitte le voisinage de l'origine du côté $+Oz$, traverse le plan équatorial à $r=C$, puis revient vers l'origine du côté $-Oz$. Le tracé est interrompu près de l'origine, où l'approximation dipolaire cesse d'être valable pour les deux charges à distance finie. Pour $p>0$, les flèches pointent vers le bas à l'équateur. Sur l'axe, le champ est dirigé selon $+\vec e_z$ des deux côtés.

~~~text
                       +z ↑
                          │
           ╭────────╮     │     ╭────────╮
         ╭─╯        ╰──╮  ↑  ╭──╯        ╰─╮
         │             ╰╴ │ ╶╯             │
         ↓                O                ↓
         │             ╭╴ │ ╶╮             │
         ╰─╮        ╭──╯  ↑  ╰──╮        ╭─╯
           ╰────────╯     │     ╰────────╯
~~~

### Q3
#### Solution

Si $\vec E$ dérive d'un potentiel extérieur $V_{\rm ext}$, la somme des énergies des deux charges développée au premier ordre est $\vec p\cdot\vec\nabla V_{\rm ext}$. Ainsi,

$$\boxed{U=-\vec p\cdot\vec E}$$

L'énergie est minimale en orientation quand $\vec p$ est parallèle et de même sens que $\vec E$. Deux dipôles libres peuvent se placer bout à bout, avec leurs moments parallèles à la droite des centres et de même sens. Le pôle positif de l'un fait alors face au pôle négatif de l'autre. Dans cette disposition, le champ de l'un est parallèle au moment de l'autre et sa norme augmente lorsque la distance diminue. Le rapprochement abaisse donc l'énergie et favorise l'agrégation.

### Q4
#### Solution

Les deux moments sont dirigés selon $\vec e_z$. La droite des centres fait l'angle $\theta$ avec cet axe. En utilisant $\vec e_z=\cos\theta\,\vec e_r-\sin\theta\,\vec e_\theta$, on trouve la projection du champ du premier dipôle sur $\vec e_z$.

$$\vec E_1\cdot\vec e_z=\frac{p}{4\pi\varepsilon_0r^3}(2\cos^2\theta-\sin^2\theta)$$

L'énergie mutuelle de la paire s'obtient par $U=-p\,\vec E_1\cdot\vec e_z$.

$$\boxed{U(r,\theta)=\frac{p^2}{4\pi\varepsilon_0r^3}(1-3\cos^2\theta)}$$

Pour le dipôle en $\vec r$, on dérive $U$ à orientations fixées. Les composantes radiale et polaire du gradient donnent

$$F_r=-\frac{\partial U}{\partial r}$$

$$F_\theta=-\frac1r\frac{\partial U}{\partial\theta}$$

$$\boxed{F_r=\frac{3p^2}{4\pi\varepsilon_0r^4}(1-3\cos^2\theta)}$$

$$\boxed{F_\theta=-\frac{3p^2}{2\pi\varepsilon_0r^4}\cos\theta\sin\theta}$$

$$F_\phi=0$$

### Q5
#### Solution

Un moment magnétique a pour unité $\mathrm{A\,m^2}$ et $B/\mu_0$ s'exprime en $\mathrm{A\,m^{-1}}$. La polarisabilité $\alpha_m$ a donc la dimension d'un volume. À champ et matériau fixés, le moment total est l'aimantation moyenne multipliée par le volume. Pour des sphères semblables, la réponse de l'aimantation au champ ne fait intervenir aucun autre rapport de longueurs dans ce modèle. On obtient ainsi la dépendance en $a^3$.

Avec la polarisabilité donnée pour une sphère très magnétisable,

$$\boxed{\vec m=\frac{4\pi a^3B_0}{\mu_0}\vec e_z}$$

La substitution de $m$ dans les expressions magnétiques de l'énoncé donne

$$\boxed{F_r=\frac{12\pi a^6B_0^2}{\mu_0r^4}(1-3\cos^2\theta)}$$

$$\boxed{F_\theta=-\frac{24\pi a^6B_0^2}{\mu_0r^4}\cos\theta\sin\theta}$$

$$F_\phi=0$$

## Partie II — Cinétique d’agrégation entre deux particules

### Q6
#### Solution

Le poids et la poussée d'Archimède se compensent puisque la masse volumique des sphères est celle du liquide. Le champ extérieur uniforme ne produit pas de force de translation sur un dipôle. Dans le modèle déterministe, il reste sur la sphère $i$ la force dipolaire de l'autre sphère et la force de frottement du fluide. Dans le référentiel du laboratoire supposé galiléen,

$$\boxed{M\frac{\mathrm d\vec v_i}{\mathrm dt}=\vec F_{{\rm mag},i}+\vec F_{{\rm visc},i}}$$

Ici $M$ désigne la masse d'une sphère et le liquide est au repos loin des particules.

### Q7
#### Solution

Dans le régime où l'inertie du fluide est négligeable, les grandeurs disponibles sont $\eta$, $a$ et la norme de la vitesse relative $v$. Comme $\eta$ est homogène à $\mathrm{kg\,m^{-1}\,s^{-1}}$, le produit $\eta av$ a la dimension d'une force. Avec le préfacteur donné et un signe opposé à la vitesse, la loi de Stokes s'écrit

$$\boxed{\vec F_{\rm visc}=-6\pi\eta a\,\vec v}$$

Elle s'applique à une sphère isolée, en fluide newtonien, en régime rampant, avec adhérence du fluide à la sphère. L'estimation du nombre de Reynolds par $\mathrm{Re}=\rho_f av/\eta$ doit être très inférieure à un. Ici $\rho_f$ est la masse volumique du fluide.

### Q8
#### Solution

On repère les centres par $z_1<z_2$ et on note $r=z_2-z_1$. Sur l'axe, la force est attractive. L'équilibre instantané des forces sur la sphère supérieure donne

$$\boxed{6\pi\eta a\,\dot z_2=-\frac{24\pi a^6B_0^2}{\mu_0r^4}}$$

Sur la sphère inférieure, le membre de droite change de signe. L'équation avec inertie a pour temps de relaxation celui de la décroissance libre de la vitesse sous l'effet du frottement. En notant $\rho_p$ la masse volumique des sphères,

$$\tau_v=\frac{M}{6\pi\eta a}$$

$$\boxed{\tau_v=\frac{2\rho_p a^2}{9\eta}}$$

Il faut se placer après le transitoire initial et avoir $\tau_v$ très inférieur au temps local de variation de la force magnétique. Puisque la force varie comme $r^{-4}$, ce temps vaut $r/(4|\dot r|)$.

### Q9
#### Solution

Les deux sphères se déplacent en sens opposés avec des vitesses de même norme. En soustrayant leurs vitesses, on obtient

$$\dot r=-\frac{8a^5B_0^2}{\mu_0\eta r^4}$$

On sépare les variables et on intègre entre $r_0$ et $r(t)$.

$$\int_{r_0}^{r(t)}s^4\,\mathrm ds=-\frac{8a^5B_0^2}{\mu_0\eta}\int_0^t\mathrm du$$

$$\boxed{1-\frac{r(t)^5}{r_0^5}=\frac{t}{\tau_b}}$$

$$\boxed{\tau_b=\frac{\mu_0\eta}{40B_0^2}\left(\frac{r_0}{a}\right)^5}$$

Pour $a=1\,\mathrm{\mu m}$, $r_0=10\,\mathrm{\mu m}$ et $B_0=10\,\mathrm{mT}$,

$$\boxed{\tau_b\simeq 3\times10^{-2}\,\mathrm s}$$

Dans ce modèle, le contact a lieu à $r=2a$, au temps $\tau_b[1-(2a/r_0)^5]$, très proche de $\tau_b$ lorsque $r_0\gg a$.

### Q10
#### Solution

Le volume par particule est $1/n$ et la distance typique entre voisines est de l'ordre de sa racine cubique.

$$\boxed{r_0\sim n^{-1/3}}$$

En évaluant le temps du modèle à deux sphères à cette distance, on obtient

$$\boxed{\tau\sim\frac{\mu_0\eta}{40B_0^2a^5}\,n^{-5/3}}$$

Le coefficient $1/40$ provient de la paire axiale. Le passage de $r_0$ à $n$ fixe la loi d'échelle de la suspension.

### Q11
#### Solution

À champ donné, $m$ décroît comme $a^3$ quand on réduit le rayon. La force dipolaire est d'ordre $a^6B_0^2/(\mu_0r^4)$. La dilution augmente la distance typique $r$ et réduit encore la force.

L'énergie d'interaction, d'ordre $a^6B_0^2/(\mu_0r^3)$, devient alors petite devant l'énergie thermique $kT$.

### Q12
#### Solution

On note $c(\vec r,t)$ la concentration en nombre et $\vec j$ le flux de particules. La loi de Fick s'écrit

$$\boxed{\vec j=-D\vec\nabla c}$$

Pour un volume fixe $\mathcal V$ de frontière $\partial\mathcal V$, en l'absence de source, le débit sortant est compté avec la normale extérieure $\vec n$.

$$\frac{\mathrm d}{\mathrm dt}\int_{\mathcal V}c\,\mathrm dV=-\int_{\partial\mathcal V}\vec j\cdot\vec n\,\mathrm dS$$

Le théorème de la divergence et le caractère arbitraire de $\mathcal V$ donnent la conservation locale.

$$\partial_t c+\vec\nabla\cdot\vec j=0$$

Pour $D$ uniforme, on trouve

$$\boxed{\partial_t c=D\,\Delta c}$$

Puisque $\Delta c$ est homogène à une concentration divisée par une longueur au carré, $D$ s'exprime en $\mathrm{m^2\,s^{-1}}$. Avec la relation d'Einstein,

$$D=\frac{kT}{6\pi\eta a}$$

$$\boxed{D\simeq 2{,}2\times10^{-13}\,\mathrm{m^2\,s^{-1}}}$$

### Q13
#### Solution

Pour une variation typique $\Delta c_{\rm typ}$ de concentration, les deux membres de l'équation de diffusion sont respectivement d'ordre $\Delta c_{\rm typ}/\tau_d$ et $D\Delta c_{\rm typ}/r_0^2$. On en déduit

$$\boxed{\tau_d\sim\frac{r_0^2}{D}}$$

Il s'agit du temps caractéristique pour que le déplacement quadratique moyen d'une particule soit d'ordre $r_0^2$. Pour une diffusion libre en trois dimensions, $\langle|\Delta\vec r|^2\rangle=6Dt$, ce qui donne la même échelle.

### Q14
#### Solution

À grande distance, le temps caractéristique de rapprochement par attraction croît comme $r^5$, tandis que celui de diffusion croît comme $r^2$. Lorsque la séparation initiale $r_0$ est grande devant la distance de capture $r_c$, atteinte quand les deux échelles deviennent comparables dans une configuration attractive, l'approche est d'abord brownienne. À plus faible séparation, la force croît rapidement et entraîne un rapprochement dirigé. Le terme « balistique » désigne ici cette phase déterministe et sa vitesse suit le bilan suramorti de Q8.

On trace un chemin irrégulier aux changements de direction fréquents, puis un dernier tronçon orienté vers la voisine dans la zone d'attraction. L'échelle de durée de l'approche diffusive est $\tau_d\sim r_0^2/D$ pour $r_c\ll r_0$. Si l'on prend ensuite une entrée axiale à $r_c$, la durée jusqu'au contact dans le modèle de Q9 est

$$\boxed{\tau_{\rm capture}=\frac{\mu_0\eta}{40B_0^2a^5}\left(r_c^5-(2a)^5\right)}$$

Pour $r_c\gg 2a$, la durée dirigée est donc d'ordre $\tau_b(r_c)$. À la transition, cette durée est du même ordre que $r_c^2/D$. Dans une suspension diluée, la durée diffusive à l'échelle $r_0$ est beaucoup plus grande. Si l'attraction domine dès $r_0$, la phase dirigée commence à cette séparation et dure environ $\tau_b(r_0)$.

~~~text
            ╭──╮
     départ ●  ╰─╮   ╭──╮
            ╭────╯   ╰─╮╰─●────────→● voisine
            ╰──────────╯  entrée en capture
~~~

### Q15
#### Solution

Le croisement des temps se fait à une même séparation, notée $r^\ast$. En conservant les lois d'échelle des deux durées, la condition $\tau_b\sim\tau_d$ s'écrit

$$\frac{\mu_0\eta(r^\ast)^5}{a^5B_0^2}\sim\frac{\eta a(r^\ast)^2}{kT}$$

$$\boxed{r^\ast\sim\left(\frac{a^6B_0^2}{\mu_0kT}\right)^{1/3}}$$

$$\boxed{n^\ast\sim\frac{\mu_0 kT}{a^6 B_0^2}}$$

Pour $n\ll n^\ast$, le rapprochement commence en régime diffusif. Pour $n\gg n^\ast$, il peut être dirigé dès la distance interparticulaire typique. Avec $a=1\,\mathrm{\mu m}$, $B_0=10\,\mathrm{mT}$ et $T=300\,\mathrm K$, l'évaluation d'échelle donne

$$\boxed{n^\ast\sim 5\times10^{13}\,\mathrm{m^{-3}}}$$

$$\boxed{r^\ast\sim 3\times10^{-5}\,\mathrm m}$$

Cette distance est de l'ordre de quelques dizaines de micromètres et dépasse largement le diamètre $2a=2\,\mathrm{\mu m}$.

## Partie III — Mesure de propriétés élastiques à l’échelle submicronique

### Q16
#### Solution

Entre les deux centres se trouvent deux demi-hauteurs de cylindre et la lamelle. La distance entre centres vaut $d=h+\delta$. Les moments sont coaxiaux et de même sens. Avec le modèle dipolaire imposé, la force sur le cylindre supérieur vaut

$$\boxed{\vec F_{\rm mag}=-\frac{24\pi a^6B_0^2}{\mu_0(h+\delta)^4}\vec e_z}$$

La force sur le cylindre inférieur est opposée.

### Q17
#### Solution

La contrainte normale moyenne de compression vaut $\sigma=F_c/(\pi R^2)$. Le module d'Young $Y$ est le rapport de la contrainte normale à la déformation relative axiale dans le régime élastique linéaire.

$$\boxed{Y=\frac{\sigma}{\epsilon}}$$

La déformation $\epsilon$ est sans dimension. **Le module d'Young s'exprime en pascals**, c'est-à-dire en newtons par mètre carré.

### Q18
#### Solution

À l'équilibre, la répulsion de la lame comprimée compense l'attraction magnétique. Avec $R=a$,

$$\pi a^2 Y\epsilon=\frac{24\pi a^6B_0^2}{\mu_0d^4}$$

La mesure à champ nul donne $d_0=h+\delta_0$. Une mesure à champ non nul donne alors $\epsilon=(d_0-d)/\delta_0$, puis

$$\boxed{Y=\frac{24 B_0^2}{\mu_0\epsilon}\left(\frac{a}{d}\right)^4}$$

Pour exploiter plusieurs mesures, on trace $\epsilon d^4$ en fonction de $B_0^2$. La loi prévoit une droite passant par l'origine, de pente $24a^4/(\mu_0Y)$.

### Q19
#### Solution

La déformation relative mesurée se calcule par le rapport $(100-80)/100$.

$$\epsilon=0{,}20$$

Le modèle à distance finie donne

$$Y=\frac{24B_0^2}{\mu_0\epsilon\,(\beta+\delta/a)^4}$$

Comme $\delta\ll a$ et $h=\beta a$, on a $d\simeq\beta a$. L'estimation du module est donc

$$Y\simeq\frac{24B_0^2}{\mu_0\epsilon\,\beta^4}$$

Pour $B_0=10\,\mathrm{mT}$, la pression caractéristique $B_0^2/\mu_0$ vaut environ $80\,\mathrm{Pa}$.

$$\boxed{Y\simeq 9{,}5\times10^3\,\beta^{-4}\,\mathrm{Pa}}$$

Pour $\beta=1$, cela correspond à environ $10^4\,\mathrm{Pa}$. La valeur numérique dépend de $\beta$, dont le sujet indique seulement l'ordre de grandeur.

### Q20
#### Solution

Chaque point du contour apporte une contrainte sur le centre et le rayon du cercle. Des points répartis autour de la sphère contraignent le centre dans les deux directions de l'image. L'ajustement sur l'ensemble du profil atténue les erreurs aléatoires de détection et l'effet de la pixellisation. La mesure entre deux points concentre l'incertitude sur deux localisations isolées, souvent dans la région où les contours sont les plus rapprochés. **L'ajustement rend la distance entre centres plus précise**, sous réserve des biais systématiques de l'image.

## Partie IV — Mouvement dans un champ tournant

### Q21
#### Solution

Les deux moments $\vec m$ sont parallèles au champ extérieur. En notant $\theta_B$ l'angle orienté de $Oz$ vers le champ autour de $+\vec e_y$, on prend $\varphi=\theta_B-\theta$, conformément au signe du couple donné dans l'énoncé. Les centres sont distants de $2a$. L'énergie d'interaction dépendant de l'orientation de l'axe vaut

$$\boxed{E_B=C(1-3\cos^2\varphi)}$$

$$C=\frac{\mu_0m^2}{4\pi(2a)^3}$$

L'énergie due au seul champ appliqué est constante lors d'une rotation du dimère, puisque les deux moments restent parallèles à ce champ et de norme fixe. Le couple projeté sur $\vec e_y$ vaut

$$\Gamma_B=\frac{\mathrm dE_B}{\mathrm d\varphi}$$

$$\boxed{\Gamma_B=\Gamma_0\sin(2\varphi)}$$

$$\Gamma_0=3C$$

$$\Gamma_0=\frac{3\pi a^3B_0^2}{2\mu_0}$$

La courbe est une sinusoïde de période $\pi$. Sur une période, elle passe par les points suivants.

| $\varphi$ | $0$ | $\pi/4$ | $\pi/2$ | $3\pi/4$ | $\pi$ |
|---|---:|---:|---:|---:|---:|
| $\Gamma_B/\Gamma_0$ | $0$ | $1$ | $0$ | $-1$ | $0$ |

~~~text
 ΓB/Γ0
   1 │         ╭─╮
     │     ╭───╯ ╰───╮
     │  ╭──╯         ╰──╮
   0 ●──╯───────────────╰─●───────────────────╭─●──→ ϕ
     │                    ╰──╮             ╭──╯
     │                       ╰───╮     ╭───╯
  −1 │                           ╰─────╯
     0         π/4       π/2       3π/4         π
~~~

Les positions alignées, $\varphi=0\pmod{\pi}$, sont stables, car ce sont des minima d'énergie. Les positions perpendiculaires, $\varphi=\pi/2\pmod{\pi}$, sont instables, car ce sont des maxima.

### Q22
#### Solution

Chaque centre est à distance $a$ du milieu du dimère. Il se déplace à la vitesse de norme $a|\dot\theta|$. La traînée est d'ordre $\eta a^2|\dot\theta|$. Son bras de levier est $a$, et les deux moments s'ajoutent dans le sens opposé à la rotation. Ainsi,

$$\boxed{\vec\Gamma_v\sim-\eta a^3\dot\theta\,\vec e_y}$$

La rotation propre des sphères et leurs interactions hydrodynamiques peuvent modifier le préfacteur. On prend le coefficient égal à un comme demandé.

### Q23
#### Solution

Le champ fait l'angle orienté $\omega t$ avec $Oz$. Le retard est donc $\varphi=\omega t-\theta$. Si $J$ est le moment d'inertie du dimère autour de l'axe de rotation, le théorème du moment cinétique donne

$$\boxed{J\ddot\theta+\eta a^3\dot\theta=\Gamma_0\sin\bigl(2(\omega t-\theta)\bigr)}$$

Dans le régime suramorti, le temps de relaxation $J/(\eta a^3)$ est très court devant les temps de l'évolution angulaire. Comme $J$ est d'ordre $\rho_p a^5$, il s'agit d'un temps d'ordre $\rho_p a^2/\eta$. L'équation se réduit alors à

$$\boxed{\dot\theta=\frac{\Gamma_0}{\eta a^3}\sin\bigl(2(\omega t-\theta)\bigr)}$$

La condition initiale est $\theta(0)=0$.

### Q24
#### Solution

Un retard stationnaire $\varphi_s$ correspond à $\dot\theta=\omega$. Le couple visqueux compense alors le couple magnétique.

$$\sin(2\varphi_s)=\frac{\eta a^3\omega}{\Gamma_0}$$

Pour $\omega>0$ et en deçà du seuil, l'évolution suramortie depuis l'alignement initial sélectionne le retard $0<\varphi_s<\pi/4$. On obtient

$$\boxed{\varphi_s=\frac12\arcsin\left(\frac{2\mu_0\eta\omega}{3\pi B_0^2}\right)}$$

Pour une pulsation non nulle et un champ connus, on mesure le retard stationnaire et on en déduit la viscosité.

$$\boxed{\eta=\frac{3\pi B_0^2}{2\mu_0\omega}\sin(2\varphi_s)}$$

### Q25
#### Solution

La valeur maximale du couple magnétique fixe la pulsation de décrochage.

$$\boxed{\omega^\ast=\frac{\Gamma_0}{\eta a^3}}$$

$$\boxed{\omega^\ast=\frac{3\pi B_0^2}{2\mu_0\eta}}$$

Une solution à retard constant existe pour $|\omega|\leq\omega^\ast$. La pulsation $\omega^\ast$ s'exprime en radians par seconde et la fréquence correspondante en hertz vaut $\omega^\ast/(2\pi)$. Pour $0<\omega<\omega^\ast$, la branche de Q24 est stable, car une augmentation du retard accroît le couple moteur et réduit ensuite le retard. L'autre branche est instable. Au seuil positif, les branches se rejoignent à $\varphi_s=\pi/4$. Dans le modèle suramorti, ce point fixe est attractif par la gauche et répulsif par la droite. L'alignement initial mène à une approche asymptotique par la gauche.

Au-dessus du seuil et en régime suramorti,

$$\dot\varphi=\omega-\omega^\ast\sin(2\varphi)$$

La dérivée est toujours positive. Le champ gagne un demi-tour sur le dimère à chaque passage du retard d'un multiple de $\pi$ au suivant. Pour tracer $\theta(t)$, on part de $\theta(0)=0$ avec une tangente horizontale.

La courbe monte pendant la première moitié de la période angulaire du retard, jusqu'à $\varphi=\pi/2$. Elle descend pendant la seconde moitié, jusqu'à $\varphi=\pi$. Les tangentes sont horizontales à ces deux extrémités.

Le motif se répète à des angles croissants. En effet, à phases séparées de $\pi/2$, les vitesses du dimère ont des sens opposés et des normes égales, tandis que le retard avance moins vite pendant la montée. Le dimère avance donc davantage pendant la montée qu'il ne recule pendant la descente.

~~~text
     θ
     ↑                                  ╭──╮
     │                              ╭───╯  ╰─╮
     │                         ╭────╯        ╰─╴
     │            ╭──╮       ╭─╯
     │       ╭────╯  ╰─╮   ╭─╯
     │   ╭───╯         ╰───╯
     ●───╯──────────────────────────────────────→ t
~~~

## Bilan

L'énergie dipolaire varie comme $r^{-3}$ et sa dérivée spatiale fixe une force en $r^{-4}$. Cette force donne un temps de rapprochement suramorti en $r^5$, à comparer au temps diffusif en $r^2$. La force à l'équilibre fournit une mesure de raideur et le couple à retard constant une mesure de viscosité.
