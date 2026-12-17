# X-ENS PC — Physique B 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures, sans calculatrice, comprend deux problèmes indépendants. Elle demande des applications numériques à un seul chiffre significatif. La numérotation des questions reprend à 1 dans le deuxième problème, comme dans l'énoncé.

- **I. Trajectoire d’un volant de badminton.** On établit la trajectoire sans air, puis on sépare le freinage initial, le raccord et la chute terminale. La chronophotographie permet de comparer la demi-vitesse et la portée calculées aux observations. Les outils mobilisés sont la mécanique du point, le nombre de Reynolds, une équation différentielle séparable et l'analyse dimensionnelle.
- **II. Mesure de la masse du photon.** Une modification de l'équation d'onde mène à une dispersion testée sur un pulsar. Une autre mesure exploite un champ électrostatique dans une cavité sphérique. Les outils mobilisés sont les ondes planes, la vitesse de groupe, le développement limité et le théorème de Gauss.

Les débuts des deux problèmes se prêtent à une résolution rapide et leurs résultats sont réutilisés. Dans le premier, distinguer d'emblée la vitesse initiale et la vitesse de chute limite. Dans le second, garder le calcul littéral du retard avant l'application numérique. Réserver du temps aux questions de synthèse I.17 à I.19 et II.13, qui demandent de comparer des échelles ou des seuils.

Pour travailler une question bloquante, ouvrir la première indication et reprendre le calcul. La seconde indication, lorsqu'elle est présente, précise comment exploiter le résultat intermédiaire.

## I. Trajectoire d’un volant de badminton

Les questions I.1 à I.3 donnent le repère balistique. Les questions I.4 à I.13 établissent l'équation avec traînée et confrontent deux de ses régimes à la figure. Les questions I.14 à I.19 évaluent le raccord entre ces régimes.

**Rappels de cours.** Pour un point matériel de masse constante dans un référentiel galiléen, la somme des forces donne $m\vec a$. En base tangentielle et normale, une accélération uniquement tangentielle modifie la norme de la vitesse en gardant sa direction. Le nombre de Reynolds compare l'inertie liée à l'écoulement à la diffusion visqueuse de quantité de mouvement.

**Lecture de la figure 1.** Les annotations et les points ont été relevés dans la version PDF locale. Les écarts graphiques sont mesurés entre les centres des points successifs. L'échelle horizontale est fournie par la flèche de portée, et la légende donne le pas de temps commun.

### Q1

> [!INDICATION]
> Choisir un axe horizontal et un axe vertical ascendant. Quelles composantes de l'accélération subsistent lorsqu'on garde le poids seul ?

> [!INDICATION]
> Intégrer avec les composantes de la vitesse initiale. Éliminer ensuite $t$ pour la forme de la trajectoire et utiliser la seconde intersection avec le sol pour la portée.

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

> [!METHODE]
> Le temps est un bon paramètre pour appliquer les conditions initiales. L'éliminer sert à tracer la courbe. Pour déterminer une portée, garder le temps et résoudre directement l'équation de retour à l'altitude du lancer.

### Q2

> [!INDICATION]
> Calculer l'unité du quotient construit avec $U_0^2$ et $g$. Pour les cas limites, examiner séparément la vitesse horizontale et le temps passé en l'air.

#### Solution

Le sinus est sans dimension et $U_0^2/g$ est homogène à une longueur. **La portée tend vers zéro** si $U_0$ tend vers zéro, si le tir depuis le sol devient horizontal (le temps de vol tend vers zéro) ou s'il devient vertical (la vitesse horizontale tend vers zéro).

### Q3

> [!INDICATION]
> Réduire le problème à la maximisation d'une fonction trigonométrique de l'angle double sur l'intervalle des tirs vers l'avant.

#### Solution

Pour $0\leqslant\theta_0\leqslant\pi/2$, le sinus de $2\theta_0$ est maximal et vaut 1 lorsque $2\theta_0=\pi/2$. Ainsi,

$$\boxed{\theta_0=\frac{\pi}{4}}$$

> [!METHODE]
> L'angle optimal résulte d'un compromis entre vitesse horizontale et durée du vol. À angle élevé, le temps augmente pendant que la composante horizontale diminue. La symétrie des portées entre $\theta_0$ et $\pi/2-\theta_0$ est propre au modèle balistique à altitudes de départ et d'arrivée égales.

### Q4

> [!INDICATION]
> Comparer la dimension de $\rho S U^2$ à celle de la force. Dans la limite visqueuse, rapprocher l'écriture du sujet de la loi de Stokes.

> [!INDICATION]
> Sur le croquis, faire apparaître une zone inertielle et la transition de la couche limite sur la sphère. Examiner séparément la couche limite et le sillage.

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

> [!METHODE]
> La loi de Stokes s'écrit en norme $F=3\pi\eta\ell_{\mathrm v}U$ avec la viscosité dynamique $\eta=\rho\nu$. En utilisant $S=\pi\ell_{\mathrm v}^2/4$ dans la définition du coefficient, on retrouve la pente de l'asymptote sur un graphique logarithmique. Le plateau correspond à une force approximativement quadratique en vitesse.

### Q5

> [!INDICATION]
> Utiliser le diamètre comme taille de référence et les deux vitesses portées sur la figure. Placer les ordres de grandeur trouvés sur la courbe de la question précédente.

#### Solution

La figure 1 indique $U_0=58\,\mathrm{m\,s^{-1}}$ et $U_\infty=6{,}7\,\mathrm{m\,s^{-1}}$. Avec la taille et la viscosité cinématique données,

$$\mathrm{Re}=\frac{U\ell_{\mathrm v}}{\nu}$$

$$\boxed{\mathrm{Re}_0\simeq 2\times10^5}$$

$$\boxed{\mathrm{Re}_\infty\simeq 3\times10^4}$$

Ces valeurs correspondent à **un régime inertiel à sillage turbulent**. Le lancer est proche du domaine de la crise de traînée d'une sphère lisse. On adopte ensuite un coefficient $C_x$ constant, correspondant au modèle du plateau.

> [!METHODE]
> Le nombre de Reynolds compare inertie et viscosité dans l'écoulement. La courbe de la sphère sert à fixer un régime de modélisation. La forme réelle du volant et la proximité de la crise peuvent affecter la valeur effective de $C_x$.

### Q6

> [!INDICATION]
> Écrire la seconde loi de Newton. Quand l'accélération s'annule, quelle direction et quel sens la traînée doit-elle avoir ?

> [!INDICATION]
> Une fois les directions fixées, égaler les normes en utilisant la vitesse constante recherchée.

#### Solution

Le poids et la force de traînée donnent

$$m\frac{\mathrm d\vec U}{\mathrm dt}=-mg\vec e_y-\frac12\rho S C_x U\vec U$$

À vitesse constante, les deux forces se compensent. La traînée est alors dirigée vers le haut, ce qui impose $\vec U=-U_\infty\vec e_y$. L'égalité des normes donne

$$\boxed{U_\infty=\sqrt{\frac{2mg}{\rho S C_x}}}$$

### Q7

> [!INDICATION]
> Dans le coefficient du terme quadratique, substituer la relation obtenue par l'équilibre à vitesse limite. Repérer ce qui reste vectoriel.

#### Solution

La Q6 donne $\rho S C_x/(2m)=g/U_\infty^2$. L'équation du mouvement devient

$$\boxed{\frac{\mathrm d\vec U}{\mathrm dt}=-g\left(\vec e_y+\frac{U}{U_\infty}\frac{\vec U}{U_\infty}\right)}$$

### Q8

> [!INDICATION]
> Former le rapport de la force de freinage au poids. Dans l'approximation qui en résulte, décomposer l'accélération suivant la tangente et la normale.

> [!INDICATION]
> Après projection dans la direction du mouvement, chercher quelle fonction simple de $U$ a une dérivée constante.

#### Solution

Le rapport de la norme de la traînée à celle du poids est $(U/U_\infty)^2$. On peut négliger le poids devant la traînée lorsque **$U\gg U_\infty$**. L'accélération est alors antiparallèle à la vitesse, dont la direction reste fixe. La trajectoire suit la droite de direction initiale, inclinée de $\theta_0$ sur l'horizontale.

$$\frac{\mathrm dU}{\mathrm dt}=-\frac{g}{U_\infty^2}U^2$$

On intègre $\mathrm d(1/U)/\mathrm dt=g/U_\infty^2$ avec la condition initiale $U(0)=U_0$.

$$\boxed{U(t)=\frac{U_0}{1+gU_0t/U_\infty^2}}$$

### Q9

> [!INDICATION]
> Imposer la demi-vitesse dans la loi de ralentissement, puis comparer l'instant calculé aux instants des clichés.

> [!INDICATION]
> Former une vitesse moyenne sur l'intervalle qui contient cet instant. Étalonner l'écart horizontal avec la flèche de portée et utiliser l'inclinaison locale pour revenir à la norme de la vitesse.

#### Solution

Le dénominateur de $U(t)$ vaut 2 à l'instant recherché. En utilisant les vitesses de la figure 1,

$$t_{1/2}=\frac{U_\infty^2}{gU_0}$$

$$\boxed{t_{1/2}\simeq 8\times10^{-2}\,\mathrm{s}}$$

Cet instant est compris entre les clichés 1 et 2, près du milieu de l'intervalle de $50$ à $100\,\mathrm{ms}$. Leur écart horizontal vaut environ $0{,}09$ fois la flèche de $9\,\mathrm m$. Cet écart divisé par $50\,\mathrm{ms}$ estime la composante horizontale de la vitesse près du milieu de l'intervalle. La trajectoire est encore presque rectiligne, avec une inclinaison proche de $\theta_0$.

$$v_{\mathrm{mes}}\simeq \frac{0{,}09\times 9\,\mathrm m}{50\,\mathrm{ms}\,\cos\theta_0}$$

$$\boxed{v_{\mathrm{mes}}\simeq 3\times10^1\,\mathrm{m\,s^{-1}}}$$

La mesure et la moitié de $U_0$ coïncident à un chiffre significatif.

> [!METHODE]
> Le quotient d'un déplacement par le pas des images donne une vitesse moyenne. Attribuer ici cette estimation au milieu de l'intervalle, vers $75\,\mathrm{ms}$, la rend comparable au temps calculé. L'intervalle 0–1 est déjà parcouru en ralentissant et sa vitesse moyenne diffère sensiblement de la valeur initiale annotée.

### Q10

> [!INDICATION]
> Projeter la vitesse sur l'horizontale et intégrer depuis le lancer. Identifier la primitive de l'inverse d'une fonction affine.

#### Solution

On intègre $\dot x=U(t)\cos\theta_0$ depuis $x(0)=0$.

$$\boxed{x(t)=\frac{U_\infty^2}{g}\cos\theta_0\ln\left(1+\frac{gU_0t}{U_\infty^2}\right)}$$

> [!METHODE]
> Comme contrôle, dériver le logarithme puis vérifier sa valeur à l'origine. Aux tout premiers instants, le développement de $\ln(1+u)$ à l'ordre 1 doit redonner une distance proportionnelle à $U_0\cos\theta_0\,t$.

### Q11

> [!INDICATION]
> Repérer le même facteur dépendant de $t$ dans les expressions de $x(t)$ et de $U(t)$. Résoudre l'une de ces relations pour le remplacer dans l'autre.

#### Solution

L'argument du logarithme dans $x(t)$ vaut $U_0/U(t)$ d'après la Q8. Ainsi,

$$\boxed{x(U)=\frac{U_\infty^2}{g}\cos\theta_0\ln\left(\frac{U_0}{U}\right)}$$

### Q12

> [!INDICATION]
> Projeter la force de freinage sur l'axe vertical pendant la montée. Examiner son sens avant d'écrire l'égalité en valeur absolue.

> [!INDICATION]
> Exprimer le poids à l'aide de la vitesse limite, puis utiliser $x(U)$ au moment défini par ce critère.

#### Solution

Sur la portion rectiligne montante, la composante verticale de la traînée est dirigée vers le bas. On compare sa norme au poids.

$$\frac12\rho S C_x U_*^2\sin\theta_0=mg$$

Pour un angle de tir strictement compris entre 0 et $\pi/2$, l'expression de $U_\infty$ donne la vitesse $U_*$ du raccord.

$$\boxed{U_*=\frac{U_\infty}{\sqrt{\sin\theta_0}}}$$

On reporte cette vitesse dans l'expression de la Q11.

$$\boxed{L=\frac{U_\infty^2}{g}\cos\theta_0\ln\left(\frac{U_0\sqrt{\sin\theta_0}}{U_\infty}\right)}$$

Le raccord est postérieur au départ dans ce modèle si $U_0>U_*$.

> [!PIEGE]
> Sur la montée, le poids et la composante verticale de la traînée ont le même sens. L'égalité adoptée indique que le poids est devenu comparable au freinage vertical. Pendant la chute terminale de la Q6, les forces sont opposées et leur résultante s'annule.

### Q13

> [!INDICATION]
> À pas de temps constant, quels indices géométriques indiquent une vitesse approximativement constante ? Utiliser aussi la direction prédite à la Q6.

#### Solution

**Le régime limite est approché sur les derniers clichés, au voisinage du point 40 et au-delà.** Les points sont presque alignés verticalement et leurs écarts successifs sont presque constants alors que les intervalles de temps sont égaux. Le pas horizontal est de l'ordre du dixième du pas vertical. En prenant une même échelle dans les deux directions, l'écart entre clichés, de l'ordre de $0{,}03$ fois la flèche de $9\,\mathrm m$, correspond à une vitesse descendante d'environ $6\,\mathrm{m\,s^{-1}}$ pour un pas de $50\,\mathrm{ms}$. La vitesse est donc proche de la vitesse limite donnée par la figure.

### Q14

> [!INDICATION]
> Prolonger le premier régime jusqu'à son abscisse de raccord, puis représenter la direction du dernier régime dès ce point.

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

> [!PIEGE]
> Le sommet anguleux représente un changement instantané de régime dans le tracé. Il résume un raccord pendant lequel la direction de la vitesse change progressivement dans l'expérience.

### Q15

> [!INDICATION]
> Quelle abscisse garde le volant au cours de la chute dans le modèle à deux segments ? Diviser alors la portée par celle du tir sans traînée.

> [!INDICATION]
> Introduire le rapport entre la vitesse de lancement et la vitesse du raccord. Exprimer le quotient des portées à l'aide de cette seule variable.

#### Solution

La chute verticale s'effectue à abscisse constante. **La portée est donc la distance $L$ obtenue à la Q12.** Posons $\chi=U_0\sqrt{\sin\theta_0}/U_\infty$. Pour $\chi>1$ et un tir oblique non vertical, on trouve

$$\frac{L}{L_0}=\frac{\ln\chi}{2\chi^2}$$

Ce rapport est strictement inférieur à 1, puisque $\ln\chi<\chi-1$ pour $\chi>1$. À angle et projectile fixés, la portée du modèle avec traînée augmente logarithmiquement avec $U_0$, tandis que $L_0$ augmente comme $U_0^2$.

### Q16

> [!INDICATION]
> Relever les paramètres du tir sur la figure. Estimer séparément le facteur de dimension longueur et l'argument du logarithme, puis comparer à la flèche de portée.

#### Solution

Les indications de la figure et les approximations de l'énoncé donnent $U_0\sqrt{\sin\theta_0}/U_\infty\simeq 8$. Avec $g\simeq 10\,\mathrm{m\,s^{-2}}$,

$$L\simeq\frac{(6{,}7\,\mathrm{m\,s^{-1}})^2}{10\,\mathrm{m\,s^{-2}}}\times 0{,}6\times 2$$

$$\boxed{L\simeq 5\,\mathrm m}$$

La figure donne une portée expérimentale de **$9\,\mathrm m$**. Le modèle retrouve l'ordre de grandeur et sous-estime la portée.

> [!METHODE]
> Les approximations numériques sont celles proposées dans l'énoncé. Le résultat reste inférieur à la portée observée avec les valeurs non arrondies. Sur la figure, la portion intermédiaire supprimée par le modèle couvre une distance horizontale visible.

### Q17

> [!INDICATION]
> Égaler en ordre de grandeur les trois termes de l'équation du mouvement. En tirer une échelle de vitesse et une échelle d'accélération.

> [!INDICATION]
> Construire une distance à partir de ces échelles et former son rapport à la distance parcourue dans le premier régime.

#### Solution

Lorsque poids, traînée et terme d'inertie sont comparables, la vitesse est de l'ordre de $U_\infty$ et l'accélération de l'ordre de $g$. Le temps caractéristique de variation de la vitesse est donc de l'ordre de $U_\infty/g$. La distance correspondante est

$$\boxed{d_{\mathrm{int}}\sim\frac{U_\infty^2}{g}}$$

L'excursion horizontale de ce régime est au plus de cet ordre. Pour qu'elle soit petite devant la portée estimée à la Q12, il suffit que $\cos\theta_0\ln\chi\gg1$. **À angle oblique fixé, le modèle à deux segments se justifie lorsque $U_0/U_\infty$ est suffisamment grand.**

> [!METHODE]
> Une fois le mouvement ramené à des vitesses de l'ordre de $U_\infty$, les estimations de la transition font intervenir les paramètres locaux du mouvement. La mémoire de la vitesse initiale reste dans la longueur du premier segment, via le logarithme. À angle fixé, l'échelle $U_\infty^2/g$ devient aussi petite devant la hauteur du raccord. Pour des angles proches de $0$ ou $\pi/2$, examiner séparément les projections horizontale et verticale.

### Q18

> [!INDICATION]
> Identifier le rapport sans dimension qu'il faut augmenter. Chercher comment la vitesse de lancement, la masse et la section du projectile le modifient.

> [!INDICATION]
> Reprendre ensuite l'estimation de la taille relative du raccord pour évaluer sa vitesse de décroissance.

#### Solution

À angle fixé, une vitesse de lancement plus grande augmente $U_0/U_\infty$. On augmente aussi ce rapport en choisissant **un projectile plus léger à traînée donnée**, ou **une section frontale ou un coefficient de traînée plus grands à masse donnée**, ce qui abaisse $U_\infty$. Ces comparaisons supposent que le modèle de traînée quadratique reste applicable. La taille relative du raccord décroît comme l'inverse du logarithme de $U_0/U_\infty$ à angle fixé. **La convergence est lente.**

> [!METHODE]
> Le rapport peut augmenter par hausse de son numérateur ou baisse de son dénominateur. Une modification du projectile peut aussi déplacer les nombres de Reynolds de l'expérience. Pour appliquer la même loi de freinage, il faut que le mouvement utile reste dans un domaine où la variation de $C_x$ est modérée.

### Q19

> [!INDICATION]
> Pour la première durée, inverser la loi de vitesse de Q8 au point de raccord. Pour la seconde, trouver la hauteur du raccord et la diviser par la vitesse terminale.

> [!INDICATION]
> Pour la transition, estimer la durée d'une variation de vitesse de l'ordre de la vitesse elle-même. Comparer les trois résultats à angle fixé.

#### Solution

Dans le modèle à deux segments, le temps de montée est celui nécessaire pour passer de $U_0$ à $U_*$ dans la loi de la Q8.

$$\boxed{t_{\mathrm m}=\frac{U_\infty}{g}\left(\sqrt{\sin\theta_0}-\frac{U_\infty}{U_0}\right)}$$

La chute verticale se fait sur la hauteur $L\tan\theta_0$ à la vitesse $U_\infty$.

$$\boxed{t_{\mathrm d}=\frac{U_\infty}{g}\sin\theta_0\ln\chi}$$

Dans le régime intermédiaire, sa durée caractéristique s'obtient en divisant une variation de vitesse d'ordre $U_\infty$ par une accélération d'ordre $g$.

$$\boxed{t_{\mathrm{int}}\sim\frac{U_\infty}{g}}$$

À angle oblique fixé lorsque $U_0/U_\infty$ tend vers l'infini, **le régime intermédiaire et la montée sont du même ordre de durée**. La descente dure beaucoup plus longtemps que chacun des deux.

> [!PIEGE]
> Comparer chaque durée en la divisant par $U_\infty/g$. Le temps de montée et celui de transition restent comparables, même si la longueur du raccord devient petite devant la portée. La descente domine le temps total parce que sa hauteur croît logarithmiquement tandis que sa vitesse reste fixée par l'équilibre des forces.

## II. Mesure de la masse du photon

L'équation proposée conduit à une vitesse de groupe qui dépend du nombre d'onde. Les deux expériences sondent le même paramètre $\mu$ par des observables différentes, un retard et une différence de potentiel.

### A. Modification des équations de Maxwell

**Rappels de cours.** Une onde plane harmonique de vecteur d'onde $\vec k$ a une pulsation $\omega$ reliée à $k$ par l'équation d'onde. Pour un paquet étroit en nombre d'onde, l'enveloppe se déplace à la vitesse de groupe $v_g=\mathrm d\omega/\mathrm dk$ dans la direction de propagation. La relation de Planck–Einstein donne une énergie $\hbar\omega$.

### Q1

> [!INDICATION]
> Tester une onde plane harmonique. Quels facteurs obtient-on après deux dérivations en temps et après application du laplacien ?

#### Solution

On cherche une onde plane en $\exp[\mathrm i(\vec k\cdot\vec r-\omega t)]$ avec $k=\lVert\vec k\rVert$. Le laplacien multiplie le champ par $-k^2$ et la dérivée temporelle seconde par $-\omega^2$. L'équation (1) donne

$$\boxed{\omega^2=c^2(k^2+\mu^2)}$$

La relation de Maxwell dans le vide est retrouvée pour $\mu=0$. Elle est approchée sur la branche positive lorsque $k\gg\mu$.

> [!METHODE]
> Le terme $\mu^2$ a la dimension de $k^2$. Ce contrôle impose une dimension inverse d'une longueur pour $\mu$ et fournit un test rapide de la relation de dispersion.

### Q2

> [!INDICATION]
> Choisir la branche à pulsation positive et différencier par rapport à $k$. Chercher le petit paramètre sans dimension avant le développement limité.

#### Solution

Sur la branche de pulsation positive, la dérivée de $\omega(k)$ donne la norme de la vitesse de groupe.

$$\boxed{v_g=\frac{ck}{\sqrt{k^2+\mu^2}}}$$

Pour $\mu\ll k$, le développement de $(1+u)^{-1/2}$ avec $u=\mu^2/k^2$ donne

$$\boxed{c-v_g\simeq\frac{c}{2}\frac{\mu^2}{k^2}}$$

> [!PIEGE]
> La vitesse de groupe correspond à la dérivée de la pulsation par rapport au nombre d'onde. Le quotient $\omega/k$ est la vitesse de phase. Dans le modèle proposé, les deux grandeurs diffèrent alors que leur limite aux grands nombres d'onde est commune.

### Q3

> [!INDICATION]
> Que devient le laplacien pour un champ uniforme ? Reconnaître l'équation temporelle, puis convertir la pulsation en énergie et l'énergie de repos en masse.

#### Solution

Le laplacien d'un champ spatialement uniforme est nul. L'équation (1) devient celle d'un oscillateur harmonique.

$$\frac{\mathrm d^2\vec E}{\mathrm dt^2}+c^2\mu^2\vec E=\vec 0$$

$$\boxed{\omega_0=c\mu}$$

L'énergie du photon à $k=0$ est donnée par la relation de Planck–Einstein.

$$\boxed{E_0=\hbar c\mu}$$

Cette énergie est l'énergie de repos $mc^2$ dans le modèle proposé.

$$\boxed{m=\frac{\hbar\mu}{c}}$$

> [!METHODE]
> La relation d'Einstein utilisée ici porte sur l'énergie du mode à $k=0$. L'emploi de $\hbar$ va avec une pulsation. L'énergie calculée a l'unité $\mathrm J$ puisque $c\mu$ a l'unité $\mathrm{s^{-1}}$.

### B. Mesure astrophysique

**Rappels de cours.** Pour une distance donnée, le temps de vol varie comme l'inverse de la vitesse. Une expérience qui compare deux signaux à l'arrivée est sensible à une différence de temps de vol. Sa résolution temporelle fournit l'échelle du plus petit retard accessible.

### Q4

> [!INDICATION]
> Suivre la même impulsion dans les deux bandes depuis son émission jusqu'au détecteur. Que peut-on comparer sur les deux enregistrements ?

#### Solution

Si une même impulsion est émise simultanément dans les deux bandes, ses composantes parcourent la même distance à des vitesses de groupe légèrement différentes. **Les deux trains de signaux présentent alors un décalage temporel systématique.** Selon la Q2, la bande de plus grande longueur d'onde se propage moins vite et arrive plus tard.

> [!METHODE]
> On compare les instants d'arrivée d'impulsions homologues, par exemple à l'aide de leurs maxima lorsque leur forme est bien conservée. Le caractère périodique permet d'examiner la répétition du même décalage sur plusieurs impulsions.

### Q5

> [!INDICATION]
> Écrire la différence des deux temps de vol comme une différence d'inverses de vitesses. À quel endroit peut-on ensuite remplacer les vitesses par $c$ ?

#### Solution

Pour des vitesses de groupe $v_1$ et $v_2$, l'écart des temps de vol sur la distance $L$ vaut

$$|\Delta t|=\frac{L\,\Delta v}{v_1v_2}$$

Lorsque les vitesses sont proches de $c$, un retard de l'ordre de la résolution $\delta t$ correspond à une dispersion relative minimale détectable de l'ordre de

$$\boxed{\delta(\Delta v/c)\simeq\frac{c\,\delta t}{L}}$$

> [!METHODE]
> Dans la différence des temps de parcours, garder l'écart de vitesses au numérateur jusqu'à la fin. Le remplacement par $c$ porte sur le produit au dénominateur, dont la variation est d'ordre relatif supérieur dans le calcul du retard.

### Q6

> [!INDICATION]
> Interpréter une absence de retard détecté à la résolution de l'instrument, puis calculer le quotient donné à la question précédente.

#### Solution

L'absence de retard détectable donne, avec les valeurs de $L$ et de $\delta t$ de l'énoncé,

$$\frac{\Delta v}{c}\lesssim\frac{(3\times10^8\,\mathrm{m\,s^{-1}})(2\times10^{-5}\,\mathrm s)}{6\times10^{19}\,\mathrm m}$$

$$\boxed{\frac{\Delta v}{c}\lesssim 10^{-16}}$$

Cette borne sur l'effet recherché suppose une émission simultanée dans les deux bandes et des retards supplémentaires négligeables à l'échelle de la résolution.

### Q7

> [!INDICATION]
> Appliquer le développement de la Q2 à deux nombres d'onde distincts. Exprimer leur différence de vitesses en longueurs d'onde dans le vide.

> [!INDICATION]
> Isoler $\mu$ et choisir des longueurs d'onde représentatives des couleurs indiquées. Utiliser ensuite le résultat énergétique de la Q3.

#### Solution

Avec $k=2\pi/\lambda$, la Q2 donne, en notant $\lambda_{\mathrm r}$ et $\lambda_{\mathrm b}$ les longueurs d'onde du rouge et du bleu,

$$\frac{\Delta v}{c}\simeq\frac{\mu^2}{8\pi^2}\left(\lambda_{\mathrm r}^2-\lambda_{\mathrm b}^2\right)$$

En l'absence de valeurs spectrales précises dans l'énoncé, on prend comme valeurs représentatives $650\,\mathrm{nm}$ pour le rouge et $450\,\mathrm{nm}$ pour le bleu. La différence des carrés vaut environ $2\times10^{-13}\,\mathrm{m^2}$.

$$\mu\lesssim\sqrt{\frac{8\pi^2\times10^{-16}}{\lambda_{\mathrm r}^2-\lambda_{\mathrm b}^2}}$$

$$\boxed{\mu\lesssim 2\times10^{-1}\,\mathrm{m^{-1}}}$$

$$m\lesssim\frac{\hbar}{c}\sqrt{\frac{8\pi^2\times10^{-16}}{\lambda_{\mathrm r}^2-\lambda_{\mathrm b}^2}}$$

$$\boxed{m\lesssim 6\times10^{-44}\,\mathrm{kg}}$$

Le nombre d'onde optique est d'ordre $10^7\,\mathrm{m^{-1}}$, ce qui valide a posteriori l'hypothèse $\mu\ll k$.

> [!METHODE]
> La quantité mesurée compare deux vitesses et dépend donc de la différence des carrés des deux longueurs d'onde. Un choix légèrement différent dans le rouge et le bleu change le coefficient de la borne. L'ordre de grandeur demeure celui d'un dixième d'inverse de mètre pour $\mu$ avec des bandes visibles bien séparées.

### Q8

> [!INDICATION]
> Identifier le facteur qui amplifie un petit écart de vitesses pendant la propagation. Pour choisir les bandes, examiner comment le signal dépend de leurs longueurs d'onde.

#### Solution

À dispersion donnée, **le retard augmente avec la distance de propagation**. Un pulsar lointain fournit en outre des impulsions répétées qui permettent de comparer les temps d'arrivée. Pour accroître le retard attendu à $\mu$ fixé, on augmente la différence des carrés des longueurs d'onde. **De grandes longueurs d'onde, par exemple dans le domaine radio avec deux bandes bien séparées**, favorisent ce test, à condition de maîtriser les décalages dus à l'émission et au milieu traversé.

> [!PIEGE]
> Un milieu dispersif peut produire lui aussi des retards dépendant de la longueur d'onde. Aux grandes longueurs d'onde, l'attribution d'un retard au terme de masse exige de quantifier la dispersion du milieu, notamment celle due au plasma sur la ligne de visée.

### C. Une expérience d’électrostatique

**Rappels de cours.** Le champ électrostatique est l'opposé du gradient du potentiel. La symétrie sphérique réduit le flux du champ à sa composante radiale multipliée par l'aire de la sphère. Le théorème de la divergence relie ce flux à l'intégrale volumique de la divergence, y compris quand l'équation de Gauss est modifiée.

### Q9

> [!INDICATION]
> En statique, exprimer le champ par le potentiel. Prendre le gradient de l'équation (2) et comparer avec le laplacien d'un champ irrotationnel.

#### Solution

En électrostatique, $\vec E=-\nabla V$. La commutation des dérivées cartésiennes donne $\Delta\vec E=-\nabla\Delta V$. Comme $\operatorname{div}\vec E=-\Delta V$, le gradient de (2) donne

$$\Delta\vec E=\frac{\nabla\rho}{\varepsilon_0}+\mu^2\vec E$$

Dans le vide sans charges, le premier terme est nul. **On retrouve alors l'équation (1) avec un champ indépendant du temps.**

> [!METHODE]
> L'identité $\Delta\vec E=\nabla(\operatorname{div}\vec E)-\nabla\times(\nabla\times\vec E)$ fait apparaître les conditions du rapprochement. Le rotationnel s'annule en électrostatique et le terme de densité de charge est constant dans le vide de la cavité.

### Q10

> [!INDICATION]
> Déduire la direction du champ de la symétrie, puis appliquer Gauss à une surface concentrique dans la cavité. Utiliser la valeur à la paroi pour fixer la constante du potentiel.

#### Solution

La symétrie sphérique donne $\vec E=E_r(r)\vec e_r$. Une sphère de Gauss de rayon $r<R$ est tracée dans le vide de la cavité. Pour $\mu=0$, son flux vaut zéro et $E_r(r)=0$. Le potentiel est uniforme et continu jusqu'à la paroi, où il vaut $V_0$.

$$\boxed{\vec E=\vec 0}$$

$$\boxed{V=V_0}$$

### Q11

> [!INDICATION]
> Intégrer l'équation de divergence sur une boule, puis dériver la relation obtenue et poser $W=rV$. Quelles conditions imposent la régularité au centre et le potentiel fixé à la paroi ?

> [!INDICATION]
> Développer la solution quand $\mu R$ est petit. Utiliser ensuite l'équation de flux avec la divergence ainsi approchée, puis intégrer le champ radial.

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

> [!METHODE]
> Le développement du rapport exact fait intervenir $1+(\mu r)^2/6$ au numérateur après factorisation, et la même série en $\mu R$ au dénominateur. Les petits arguments sont contrôlés partout par $\mu R$. Une erreur relative d'ordre $(\mu R)^2$ sur $V$ dans le terme source se traduit par un effet d'ordre $(\mu R)^4$ sur le potentiel.

### Q12

> [!INDICATION]
> Évaluer l'écart relatif maximal entre le potentiel calculé et la valeur imposée. Quel paramètre sans dimension doit être petit dans toute la cavité ?

#### Solution

Pour $V_0\neq0$, le module de la correction relative est maximal au centre et vaut $\mu^2R^2/6$ à l'ordre calculé. Le développement est valable uniformément si

$$\boxed{\mu R\ll1}$$

### Q13

> [!INDICATION]
> Soustraire les deux valeurs du potentiel de Q11. Chercher les positions qui maximisent le signal pour une même valeur de $\mu$.

> [!INDICATION]
> Égaler ce signal à la résolution du voltmètre pour obtenir un seuil. Le comparer à l'ordre de grandeur astrophysique pour des paramètres de laboratoire explicitement choisis.

#### Solution

Pour deux points de rayons $r_1$ et $r_2$, l'amplitude du signal prévu est

$$|V(r_2)-V(r_1)|\simeq\frac{\mu^2|V_0|}{6}|r_2^2-r_1^2|$$

Elle est maximale avec un point au centre et l'autre près de la paroi. Si $\delta V$ est le plus petit écart de potentiel détectable, le seuil obtenu dans cette géométrie est

$$\boxed{\mu_{\mathrm{seuil}}\simeq\frac{1}{R}\sqrt{\frac{6\,\delta V}{|V_0|}}}$$

**Oui, en principe**, si ce seuil est inférieur à la borne astrophysique. Dans un montage hypothétique, prenons $R=1\,\mathrm m$, $|V_0|=10^2\,\mathrm V$ et une résolution effective $\delta V=10^{-1}\,\mathrm V$. Le seuil serait alors d'environ **$8\times10^{-2}\,\mathrm{m^{-1}}$**. Il est inférieur au seuil de la Q7 et vérifie $\mu_{\mathrm{seuil}}R\ll1$. La borne réelle dépend de la géométrie et de la précision effective de la mesure.

> [!METHODE]
> Deux points au même rayon ont exactement le même potentiel par symétrie. Augmenter la séparation radiale, la taille ou la tension imposée accroît le signal. En pratique la résolution effective doit inclure les perturbations de la sonde, les défauts de symétrie et la stabilité de la tension. Vérifier aussi $\mu_{\mathrm{seuil}}R\ll1$ avant d'utiliser le résultat perturbatif.

## Bilan

- **Trajectoire du volant.** Établir le rapport des forces avant de négliger l'une d'elles. La vitesse limite fournit les unités naturelles de temps et de longueur. Pour une trajectoire par morceaux, comparer la taille du raccord à la portée et sa durée à chacune des autres durées. Les questions I.8, I.12 et I.17 à I.19 reprennent ces trois démarches.
- **Chronophotographie.** Utiliser le déplacement entre deux clichés et le temps de leur intervalle pour estimer la vitesse près du milieu. Examiner aussi l'orientation et la régularité de plusieurs déplacements consécutifs. Les questions I.9 et I.13 illustrent les deux lectures.
- **Propagation dispersive.** Passer de la relation de dispersion à la vitesse de groupe puis à un retard différentiel. Vérifier, après l'estimation numérique, la petitesse du paramètre développé. Les questions II.2 et II.5 à II.8 se transposent aux mesures de dispersion en général.
- **Électrostatique perturbée.** Exploiter la symétrie et le potentiel imposé à la paroi. Repérer à quel ordre une correction au potentiel peut rétroagir dans l'équation, puis comparer le signal prévu à la résolution. Les questions II.11 à II.13 mettent en pratique cette estimation.

À revoir si nécessaire, la projection d'un vecteur sur la direction du mouvement, les développements de $(1+u)^{-1/2}$ et de $\sinh u$, ainsi que les liens entre divergence, flux et potentiel en symétrie sphérique.
