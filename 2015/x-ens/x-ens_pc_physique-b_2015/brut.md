# X-ENS PC — Physique B 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures, sans calculatrice, comprend deux problèmes indépendants. Le premier étudie la trajectoire d'un volant de badminton, du tir parabolique au modèle avec traînée quadratique, puis confronte ce modèle à une chronophotographie. Le second teste l'hypothèse d'un photon massif par la dispersion d'impulsions lumineuses et par une mesure de potentiel dans une cavité conductrice. Les réponses numériques sont données à un chiffre significatif. La numérotation des questions reprend à 1 dans le deuxième problème, comme dans l'énoncé.

## I. Trajectoire d’un volant de badminton

### Q1

#### Solution

On repère le volant par son abscisse horizontale $x$ et son altitude $y$, avec l'origine au point de lancement. En l'absence de traînée, la seconde loi de Newton donne une accélération verticale vers le bas de norme $g$. Après intégration,

$$x(t)=U_0\cos\theta_0\,t$$

$$y(t)=U_0\sin\theta_0\,t-\frac{gt^2}{2}$$

Pour un tir oblique vers l'avant, on élimine $t$ pour obtenir un **arc de parabole concave vers le bas**.

$$y(x)=x\tan\theta_0-\frac{gx^2}{2U_0^2\cos^2\theta_0}$$

```text
y
^
|        .---.
|     .-'     '-.
|  .-'           '-.
O-------------------*--> x
                    L0
```

L'impact a lieu à la racine non nulle de $y(t)$, au temps $2U_0\sin\theta_0/g$. En reportant dans $x(t)$,

$$\boxed{L_0=\frac{U_0^2}{g}\sin(2\theta_0)}$$

### Q2

#### Solution

Le sinus est sans dimension et $U_0^2/g$ est homogène à une longueur. **La portée tend vers zéro** si $U_0$ tend vers zéro, si le tir depuis le sol devient horizontal (le temps de vol tend vers zéro) ou s'il devient vertical (la vitesse horizontale tend vers zéro).

### Q3

#### Solution

Pour $0\leqslant\theta_0\leqslant\pi/2$, le sinus de $2\theta_0$ est maximal et vaut 1 lorsque $2\theta_0=\pi/2$. Ainsi,

$$\boxed{\theta_0=\frac{\pi}{4}}$$

### Q4

#### Solution

Le produit $\rho S U^2$ a la dimension d'une force, donc **$C_x$ est sans dimension**. On prend pour $\ell_{\mathrm v}$ le diamètre de la sphère et pour $S$ sa section frontale. Le nombre de Reynolds est $\mathrm{Re}=U\ell_{\mathrm v}/\nu$.

À faible Reynolds, la force de Stokes est proportionnelle à $U$ et le coefficient vaut approximativement $24/\mathrm{Re}$. Quand l'inertie devient dominante, $C_x$ se stabilise vers quelques dixièmes. Pour une sphère lisse, il chute lors de la crise de traînée vers quelques $10^5$, puis peut remonter lentement.

```text
log Cx
^
|\
| \
|  \___________
|              \
|               \____/
+----------------------> log Re
   Stokes     crise
```

L'écoulement est laminaire aux faibles Reynolds. Sur le plateau, le sillage peut être turbulent alors que la couche limite est encore laminaire avant décollement. **La transition de cette couche limite vers la turbulence** retarde le décollement lors de la crise.

### Q5

#### Solution

La figure 1 indique $U_0=58\,\mathrm{m\,s^{-1}}$ et $U_\infty=6{,}7\,\mathrm{m\,s^{-1}}$. Avec la taille et la viscosité cinématique données,

$$\mathrm{Re}=\frac{U\ell_{\mathrm v}}{\nu}$$

$$\boxed{\mathrm{Re}_0\simeq 2\times10^5}$$

$$\boxed{\mathrm{Re}_\infty\simeq 3\times10^4}$$

Ces valeurs correspondent à **un régime inertiel à sillage turbulent**. Le lancer est proche du domaine de la crise de traînée d'une sphère lisse. On adopte ensuite un coefficient $C_x$ constant, correspondant au modèle du plateau.

### Q6

#### Solution

Le poids et la force de traînée donnent

$$m\frac{\mathrm d\vec U}{\mathrm dt}=-mg\vec e_y-\frac12\rho S C_x U\vec U$$

À vitesse constante, les deux forces se compensent. La traînée est alors dirigée vers le haut, ce qui impose $\vec U=-U_\infty\vec e_y$. L'égalité des normes donne

$$\boxed{U_\infty=\sqrt{\frac{2mg}{\rho S C_x}}}$$

### Q7

#### Solution

La Q6 donne $\rho S C_x/(2m)=g/U_\infty^2$. L'équation du mouvement devient

$$\boxed{\frac{\mathrm d\vec U}{\mathrm dt}=-g\left(\vec e_y+\frac{U}{U_\infty}\frac{\vec U}{U_\infty}\right)}$$

### Q8

#### Solution

Le rapport de la norme de la traînée à celle du poids est $(U/U_\infty)^2$. On peut négliger le poids devant la traînée lorsque **$U\gg U_\infty$**. L'accélération est alors antiparallèle à la vitesse, dont la direction reste fixe. La trajectoire suit la droite de direction initiale, inclinée de $\theta_0$ sur l'horizontale.

$$\frac{\mathrm dU}{\mathrm dt}=-\frac{g}{U_\infty^2}U^2$$

On intègre $\mathrm d(1/U)/\mathrm dt=g/U_\infty^2$ avec la condition initiale $U(0)=U_0$.

$$\boxed{U(t)=\frac{U_0}{1+gU_0t/U_\infty^2}}$$

### Q9

#### Solution

Le dénominateur de $U(t)$ vaut 2 à l'instant recherché. En utilisant les vitesses de la figure 1,

$$t_{1/2}=\frac{U_\infty^2}{gU_0}$$

$$\boxed{t_{1/2}\simeq 8\times10^{-2}\,\mathrm{s}}$$

Cet instant est compris entre les clichés 1 et 2, près du milieu de l'intervalle de $50$ à $100\,\mathrm{ms}$. Leur écart horizontal vaut environ $0{,}09$ fois la flèche de $9\,\mathrm m$. Cet écart divisé par $50\,\mathrm{ms}$ estime la composante horizontale de la vitesse près du milieu de l'intervalle. La trajectoire est encore presque rectiligne, avec une inclinaison proche de $\theta_0$.

$$v_{\mathrm{mes}}\simeq \frac{0{,}09\times 9\,\mathrm m}{50\,\mathrm{ms}\,\cos\theta_0}$$

$$\boxed{v_{\mathrm{mes}}\simeq 3\times10^1\,\mathrm{m\,s^{-1}}}$$

La mesure et la moitié de $U_0$ coïncident à un chiffre significatif.

### Q10

#### Solution

On intègre $\dot x=U(t)\cos\theta_0$ depuis $x(0)=0$.

$$\boxed{x(t)=\frac{U_\infty^2}{g}\cos\theta_0\ln\left(1+\frac{gU_0t}{U_\infty^2}\right)}$$

### Q11

#### Solution

L'argument du logarithme dans $x(t)$ vaut $U_0/U(t)$ d'après la Q8. Ainsi,

$$\boxed{x(U)=\frac{U_\infty^2}{g}\cos\theta_0\ln\left(\frac{U_0}{U}\right)}$$

### Q12

#### Solution

Sur la portion rectiligne montante, la composante verticale de la traînée est dirigée vers le bas. On compare sa norme au poids.

$$\frac12\rho S C_x U_*^2\sin\theta_0=mg$$

Pour un angle de tir strictement compris entre 0 et $\pi/2$, l'expression de $U_\infty$ donne la vitesse $U_*$ du raccord.

$$\boxed{U_*=\frac{U_\infty}{\sqrt{\sin\theta_0}}}$$

On reporte cette vitesse dans l'expression de la Q11.

$$\boxed{L=\frac{U_\infty^2}{g}\cos\theta_0\ln\left(\frac{U_0\sqrt{\sin\theta_0}}{U_\infty}\right)}$$

Le raccord est postérieur au départ dans ce modèle si $U_0>U_*$.

### Q13

#### Solution

**Le régime limite est approché sur les derniers clichés, au voisinage du point 40 et au-delà.** Les points sont presque alignés verticalement et leurs écarts successifs sont presque constants alors que les intervalles de temps sont égaux. Le pas horizontal est de l'ordre du dixième du pas vertical. En prenant une même échelle dans les deux directions, l'écart entre clichés, de l'ordre de $0{,}03$ fois la flèche de $9\,\mathrm m$, correspond à une vitesse descendante d'environ $6\,\mathrm{m\,s^{-1}}$ pour un pas de $50\,\mathrm{ms}$. La vitesse est donc proche de la vitesse limite donnée par la figure.

### Q14

#### Solution

On prolonge **le segment de montée incliné de $\theta_0$** depuis l'origine jusqu'au point de raccord, d'abscisse $L$. À partir de ce point, **la descente est verticale**, à vitesse $U_\infty$. Le sommet du tracé est à la hauteur $h=L\tan\theta_0$.

```text
y
^
|             * sommet du modele
|          /  |
|       /     | chute verticale
|    /        v
O-------------*------> x
              L
```

### Q15

#### Solution

La chute verticale s'effectue à abscisse constante. **La portée est donc la distance $L$ obtenue à la Q12.** Posons $\chi=U_0\sqrt{\sin\theta_0}/U_\infty$. Pour $\chi>1$ et un tir oblique non vertical, on trouve

$$\frac{L}{L_0}=\frac{\ln\chi}{2\chi^2}$$

Ce rapport est strictement inférieur à 1, puisque $\ln\chi<\chi-1$ pour $\chi>1$. À angle et projectile fixés, la portée du modèle avec traînée augmente logarithmiquement avec $U_0$, tandis que $L_0$ augmente comme $U_0^2$.

### Q16

#### Solution

Les indications de la figure et les approximations de l'énoncé donnent $U_0\sqrt{\sin\theta_0}/U_\infty\simeq 8$. Avec $g\simeq 10\,\mathrm{m\,s^{-2}}$,

$$L\simeq\frac{(6{,}7\,\mathrm{m\,s^{-1}})^2}{10\,\mathrm{m\,s^{-2}}}\times 0{,}6\times 2$$

$$\boxed{L\simeq 5\,\mathrm m}$$

La figure donne une portée expérimentale de **$9\,\mathrm m$**. Le modèle retrouve l'ordre de grandeur et sous-estime la portée.

### Q17

#### Solution

Lorsque poids, traînée et terme d'inertie sont comparables, la vitesse est de l'ordre de $U_\infty$ et l'accélération de l'ordre de $g$. Le temps caractéristique de variation de la vitesse est donc de l'ordre de $U_\infty/g$. La distance correspondante est

$$\boxed{d_{\mathrm{int}}\sim\frac{U_\infty^2}{g}}$$

L'excursion horizontale de ce régime est au plus de cet ordre. Pour qu'elle soit petite devant la portée estimée à la Q12, il suffit que $\cos\theta_0\ln\chi\gg1$. **À angle oblique fixé, le modèle à deux segments se justifie lorsque $U_0/U_\infty$ est suffisamment grand.**

### Q18

#### Solution

À angle fixé, une vitesse de lancement plus grande augmente $U_0/U_\infty$. On augmente aussi ce rapport en choisissant **un projectile plus léger à traînée donnée**, ou **une section frontale ou un coefficient de traînée plus grands à masse donnée**, ce qui abaisse $U_\infty$. Ces comparaisons supposent que le modèle de traînée quadratique reste applicable. La taille relative du raccord décroît comme l'inverse du logarithme de $U_0/U_\infty$ à angle fixé. **La convergence est lente.**

### Q19

#### Solution

Dans le modèle à deux segments, le temps de montée est celui nécessaire pour passer de $U_0$ à $U_*$ dans la loi de la Q8.

$$\boxed{t_{\mathrm m}=\frac{U_\infty}{g}\left(\sqrt{\sin\theta_0}-\frac{U_\infty}{U_0}\right)}$$

La chute verticale se fait sur la hauteur $L\tan\theta_0$ à la vitesse $U_\infty$.

$$\boxed{t_{\mathrm d}=\frac{U_\infty}{g}\sin\theta_0\ln\chi}$$

Dans le régime intermédiaire, sa durée caractéristique s'obtient en divisant une variation de vitesse d'ordre $U_\infty$ par une accélération d'ordre $g$.

$$\boxed{t_{\mathrm{int}}\sim\frac{U_\infty}{g}}$$

À angle oblique fixé lorsque $U_0/U_\infty$ tend vers l'infini, **le régime intermédiaire et la montée sont du même ordre de durée**. La descente dure beaucoup plus longtemps que chacun des deux.

## II. Mesure de la masse du photon

### A. Modification des équations de Maxwell

### Q1

#### Solution

On cherche une onde plane en $\exp[\mathrm i(\vec k\cdot\vec r-\omega t)]$ avec $k=\lVert\vec k\rVert$. Le laplacien multiplie le champ par $-k^2$ et la dérivée temporelle seconde par $-\omega^2$. L'équation (1) donne

$$\boxed{\omega^2=c^2(k^2+\mu^2)}$$

La relation de Maxwell dans le vide est retrouvée pour $\mu=0$. Elle est approchée sur la branche positive lorsque $k\gg\mu$.

### Q2

#### Solution

Sur la branche de pulsation positive, la dérivée de $\omega(k)$ donne la norme de la vitesse de groupe.

$$\boxed{v_g=\frac{ck}{\sqrt{k^2+\mu^2}}}$$

Pour $\mu\ll k$, le développement de $(1+u)^{-1/2}$ avec $u=\mu^2/k^2$ donne

$$\boxed{c-v_g\simeq\frac{c}{2}\frac{\mu^2}{k^2}}$$

### Q3

#### Solution

Le laplacien d'un champ spatialement uniforme est nul. L'équation (1) devient celle d'un oscillateur harmonique.

$$\frac{\mathrm d^2\vec E}{\mathrm dt^2}+c^2\mu^2\vec E=\vec 0$$

$$\boxed{\omega_0=c\mu}$$

L'énergie du photon à $k=0$ est donnée par la relation de Planck–Einstein.

$$\boxed{E_0=\hbar c\mu}$$

Cette énergie est l'énergie de repos $mc^2$ dans le modèle proposé.

$$\boxed{m=\frac{\hbar\mu}{c}}$$

### B. Mesure astrophysique

### Q4

#### Solution

Si une même impulsion est émise simultanément dans les deux bandes, ses composantes parcourent la même distance à des vitesses de groupe légèrement différentes. **Les deux trains de signaux présentent alors un décalage temporel systématique.** Selon la Q2, la bande de plus grande longueur d'onde se propage moins vite et arrive plus tard.

### Q5

#### Solution

Pour des vitesses de groupe $v_1$ et $v_2$, l'écart des temps de vol sur la distance $L$ vaut

$$|\Delta t|=\frac{L\,\Delta v}{v_1v_2}$$

Lorsque les vitesses sont proches de $c$, un retard de l'ordre de la résolution $\delta t$ correspond à une dispersion relative minimale détectable de l'ordre de

$$\boxed{\delta(\Delta v/c)\simeq\frac{c\,\delta t}{L}}$$

### Q6

#### Solution

L'absence de retard détectable donne, avec les valeurs de $L$ et de $\delta t$ de l'énoncé,

$$\frac{\Delta v}{c}\lesssim\frac{(3\times10^8\,\mathrm{m\,s^{-1}})(2\times10^{-5}\,\mathrm s)}{6\times10^{19}\,\mathrm m}$$

$$\boxed{\frac{\Delta v}{c}\lesssim 10^{-16}}$$

Cette borne sur l'effet recherché suppose une émission simultanée dans les deux bandes et des retards supplémentaires négligeables à l'échelle de la résolution.

### Q7

#### Solution

Avec $k=2\pi/\lambda$, la Q2 donne, en notant $\lambda_{\mathrm r}$ et $\lambda_{\mathrm b}$ les longueurs d'onde du rouge et du bleu,

$$\frac{\Delta v}{c}\simeq\frac{\mu^2}{8\pi^2}\left(\lambda_{\mathrm r}^2-\lambda_{\mathrm b}^2\right)$$

En l'absence de valeurs spectrales précises dans l'énoncé, on prend comme valeurs représentatives $650\,\mathrm{nm}$ pour le rouge et $450\,\mathrm{nm}$ pour le bleu. La différence des carrés vaut environ $2\times10^{-13}\,\mathrm{m^2}$.

$$\mu\lesssim\sqrt{\frac{8\pi^2\times10^{-16}}{\lambda_{\mathrm r}^2-\lambda_{\mathrm b}^2}}$$

$$\boxed{\mu\lesssim 2\times10^{-1}\,\mathrm{m^{-1}}}$$

$$m\lesssim\frac{\hbar}{c}\sqrt{\frac{8\pi^2\times10^{-16}}{\lambda_{\mathrm r}^2-\lambda_{\mathrm b}^2}}$$

$$\boxed{m\lesssim 6\times10^{-44}\,\mathrm{kg}}$$

Le nombre d'onde optique est d'ordre $10^7\,\mathrm{m^{-1}}$, ce qui valide a posteriori l'hypothèse $\mu\ll k$.

### Q8

#### Solution

À dispersion donnée, **le retard augmente avec la distance de propagation**. Un pulsar lointain fournit en outre des impulsions répétées qui permettent de comparer les temps d'arrivée. Pour accroître le retard attendu à $\mu$ fixé, on augmente la différence des carrés des longueurs d'onde. **De grandes longueurs d'onde, par exemple dans le domaine radio avec deux bandes bien séparées**, favorisent ce test, à condition de maîtriser les décalages dus à l'émission et au milieu traversé.

### C. Une expérience d’électrostatique

### Q9

#### Solution

En électrostatique, $\vec E=-\nabla V$. La commutation des dérivées cartésiennes donne $\Delta\vec E=-\nabla\Delta V$. Comme $\operatorname{div}\vec E=-\Delta V$, le gradient de (2) donne

$$\Delta\vec E=\frac{\nabla\rho}{\varepsilon_0}+\mu^2\vec E$$

Dans le vide sans charges, le premier terme est nul. **On retrouve alors l'équation (1) avec un champ indépendant du temps.**

### Q10

#### Solution

La symétrie sphérique donne $\vec E=E_r(r)\vec e_r$. Une sphère de Gauss de rayon $r<R$ est tracée dans le vide de la cavité. Pour $\mu=0$, son flux vaut zéro et $E_r(r)=0$. Le potentiel est uniforme et continu jusqu'à la paroi, où il vaut $V_0$.

$$\boxed{\vec E=\vec 0}$$

$$\boxed{V=V_0}$$

### Q11

#### Solution

Dans la cavité vide, on intègre (2) sur la boule de rayon $r$, avec $E_r=-V'(r)$. Le théorème de la divergence et la symétrie sphérique donnent, après simplification par $-4\pi$,

$$r^2V'(r)=\mu^2\int_0^r s^2V(s)\,\mathrm ds$$

On dérive et on pose $W(r)=rV(r)$. Comme la dérivée de $r^2V'$ vaut $rW''$, on obtient

$$W''=\mu^2W$$

Le potentiel est fini au centre et vaut $V_0$ à la paroi. Les conditions $W(0)=0$ et $W(R)=RV_0$ donnent, avec prolongement par continuité au centre,

$$V(r)=V_0\frac{R\sinh(\mu r)}{r\sinh(\mu R)}$$

Pour $\mu R\ll1$, le développement de $\sinh$ justifie $V=V_0[1+O((\mu R)^2)]$ dans toute la cavité. On remplace donc $V$ par $V_0$ dans le terme déjà proportionnel à $\mu^2$.

Le flux sortant à travers la sphère de rayon $r$ est alors la divergence approchée, $-\mu^2V_0$, multipliée par son volume. Il vient, à l'ordre $\mu^2$,

$$\boxed{\vec E(r)\simeq-\frac{\mu^2V_0r}{3}\vec e_r}$$

En intégrant $E_r=-\mathrm dV/\mathrm dr$ et en imposant $V(R)=V_0$,

$$\boxed{V(r)\simeq V_0\left[1-\frac{\mu^2}{6}(R^2-r^2)\right]}$$

### Q12

#### Solution

Pour $V_0\neq0$, le module de la correction relative est maximal au centre et vaut $\mu^2R^2/6$ à l'ordre calculé. Le développement est valable uniformément si

$$\boxed{\mu R\ll1}$$

### Q13

#### Solution

Pour deux points de rayons $r_1$ et $r_2$, l'amplitude du signal prévu est

$$|V(r_2)-V(r_1)|\simeq\frac{\mu^2|V_0|}{6}|r_2^2-r_1^2|$$

Elle est maximale avec un point au centre et l'autre près de la paroi. Si $\delta V$ est le plus petit écart de potentiel détectable, le seuil obtenu dans cette géométrie est

$$\boxed{\mu_{\mathrm{seuil}}\simeq\frac{1}{R}\sqrt{\frac{6\,\delta V}{|V_0|}}}$$

**Oui, en principe**, si ce seuil est inférieur à la borne astrophysique. Dans un montage hypothétique, prenons $R=1\,\mathrm m$, $|V_0|=10^2\,\mathrm V$ et une résolution effective $\delta V=10^{-1}\,\mathrm V$. Le seuil serait alors d'environ **$8\times10^{-2}\,\mathrm{m^{-1}}$**. Il est inférieur au seuil de la Q7 et vérifie $\mu_{\mathrm{seuil}}R\ll1$. La borne réelle dépend de la géométrie et de la précision effective de la mesure.

## Bilan

Pour le volant, la vitesse limite donne les échelles $U_\infty/g$ en temps et $U_\infty^2/g$ en longueur. La trajectoire à deux segments prédit une dépendance logarithmique de la portée à la vitesse de lancer. Avec les approximations numériques demandées, elle donne environ $5\,\mathrm m$ pour les $9\,\mathrm m$ observés.

Pour le photon, l'absence de retard détectable dans le visible borne $\mu$ à environ $2\times10^{-1}\,\mathrm{m^{-1}}$ avec les longueurs d'onde retenues. La mesure électrostatique sonde le même paramètre par une variation spatiale du potentiel, proportionnelle à $\mu^2$ au premier ordre utile.
