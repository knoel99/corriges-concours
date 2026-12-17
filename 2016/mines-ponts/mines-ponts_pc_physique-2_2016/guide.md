# Mines-Ponts PC — Physique 2 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Pourquoi les roches du tunnel de Fréjus restent-elles chaudes en toute saison ? Pourquoi deux noyaux qui émettent des particules $\alpha$ d'énergies voisines peuvent-ils avoir des demi-vies très différentes ? Les deux parties du sujet répondent à ces questions par des modèles indépendants.

- **Q1 à Q17 — Thermique.** On établit l'équation de la chaleur, puis on distingue trois effets : un forçage périodique dans le temps, des sources internes stationnaires et une condition de surface périodique dans l'espace. La difficulté est de choisir, pour chacun, la bonne condition en profondeur.
- **Q18 à Q34 — Physique quantique.** Les états stationnaires et les courants de probabilité permettent de caractériser une barrière rectangulaire. On passe ensuite de la transmission à travers une barrière coulombienne à une loi de décroissance radioactive. Le point délicat est de distinguer une probabilité par tentative d'un taux d'émission.

**Organisation possible des 4 heures, calculatrice autorisée :** environ 1 h 45 pour la thermique, 2 h pour la partie quantique et 15 min réparties entre lecture et vérifications. Les bilans de Q1 à Q7 et le cours de Q18 à Q26 peuvent être traités sans avoir résolu les questions de modélisation qui les suivent. Pour les applications numériques, conserver les constantes fournies et arrondir seulement le résultat.

## Partie I — Température dans le tunnel de Fréjus

L'axe $z$ descend dans la roche. Le flux de chaleur montant y aura donc une composante négative, alors qu'un gradient de température positif signifiera que la température augmente avec la profondeur.

### I.A. — Évolutions saisonnières de la température dans le sol

### Q1
> [!INDICATION]
> Distinguer les trois grandeurs que sont la valeur moyenne, l'amplitude et l'écart entre les deux extrêmes. Pour la moyenne, intégrer sur un cycle complet.

#### Solution

Avec $\mathcal P=2\pi/\omega$, la moyenne se calcule par

$$\langle T(0,t)\rangle=\frac{1}{\mathcal P}\int_0^{\mathcal P}\big(\theta_0+T_0\cos(\omega t)\big)\,dt$$

La contribution périodique s'annule : **la température moyenne est $\theta_0=0\,{}^\circ\mathrm C$**. Pour $T_0\geq0$, le maximum vaut $\theta_0+T_0$ et le minimum $\theta_0-T_0$. Une amplitude annuelle de l'ordre de $10\,\mathrm K$ est un choix plausible : cela représente une excursion totale de $20\,\mathrm K$, entre $-10\,{}^\circ\mathrm C$ et $+10\,{}^\circ\mathrm C$. Il s'agit d'une estimation, non d'une mesure sur le site.

### Q2
> [!INDICATION]
> Orienter l'élément de surface. Se demander si la grandeur définie dans la question doit être comptée en joules ou en watts.

#### Solution

Choisissons la normale $\hat n$ dans le sens où l'énergie qui traverse la surface sera comptée positivement. Seule la projection du courant de chaleur sur cette normale contribue à la traversée. L'énoncé appelant $d\phi_Q$ l'**énergie** transférée, on écrit

$$\boxed{d\phi_Q=\vec j_Q\cdot\hat n\,dS\,dt}$$

Ainsi $j_Q$ s'exprime en $\mathrm{J\,s^{-1}\,m^{-2}}$, c'est-à-dire en $\mathrm{W\,m^{-2}}$. Sa dimension est $\mathsf{M\,T^{-3}}$.

> [!PIEGE]
> Si l'on emploie « flux thermique » au sens de puissance, l'expression correspondante est $\vec j_Q\cdot\hat n\,dS$, sans $dt$. C'est la définition donnée dans la question qui fixe ici la présence de $dt$.

### Q3
> [!INDICATION]
> Identifier la direction du gradient de température, puis celle du transfert spontané de chaleur. En déduire le signe de la loi avant d'en chercher les unités.

#### Solution

La loi de Fourier modélise le transfert **conductif**. Elle suppose qu'une température locale est définie et que le flux répond linéairement au gradient, aux échelles où le milieu peut être traité comme continu. Dans un matériau isotrope, la conductivité est un scalaire positif :

$$\boxed{\vec j_Q=-\kappa\vec\nabla T}$$

Le gradient pointe vers le chaud, le flux vers le froid. On divise l'unité de $j_Q$ par celle du gradient, $\mathrm{K\,m^{-1}}$ : on trouve $\mathrm{W\,m^{-1}\,K^{-1}}$ pour $\kappa$, soit $\mathsf{M\,L\,T^{-3}\,\Theta^{-1}}$. La suite supposera $\kappa$ uniforme pour le calcul de la divergence du flux.

### Q4
> [!INDICATION]
> Faire l'inventaire des faces de la tranche. Utiliser la même direction de référence pour le flux en $z$ et en $z+dz$.

#### Solution

Dans le modèle unidimensionnel, le courant est vertical : les quatre faces latérales d'une tranche à base rectangulaire, par exemple, ne contribuent pas. Appelons $j_Q$ la composante selon $+\hat e_z$. Un flux positif en $z$ entre dans la tranche, tandis qu'un flux positif en $z+dz$ en sort. D'où

$$\delta Q=S\,dt\,[j_Q(z,t)-j_Q(z+dz,t)]$$

On développe la seconde valeur autour de $z$, à $t$ fixé :

$$\boxed{\delta Q=-S\,dz\,dt\,\partial_z j_Q(z,t)}$$

Le signe se vérifie sans calcul : si le courant sortant dépasse le courant entrant, la tranche perd de l'énergie.

### Q5
> [!INDICATION]
> Quelles seraient les difficultés avec un système réduit à quelques atomes ? Et avec une tranche aussi épaisse que toute la couche de sol étudiée ?

#### Solution

L'échelle mésoscopique permet de satisfaire deux conditions simultanées :

- la tranche contient beaucoup de constituants microscopiques, de sorte que les fluctuations ne compromettent pas la définition d'une température locale ;
- elle est suffisamment petite devant la longueur caractéristique de variation de $T$ et de $j_Q$ pour que l'on puisse associer une valeur locale à ces champs et développer le flux à l'ordre un.

C'est **la séparation des échelles** qui permet d'appliquer la thermodynamique à un élément de milieu continu.

### Q6
> [!INDICATION]
> Écrire le premier principe pour la matière contenue entre les deux faces fixes. Évaluer ensuite la même variation d'énergie par calorimétrie.

#### Solution

La tranche n'échange pas de matière et ne fournit pas de travail mécanique. À ce stade il n'y a pas de production interne de chaleur. Le premier principe et Q4 donnent donc

$$dU=-S\,dz\,dt\,\partial_z j_Q$$

La capacité thermique de la tranche entière est $\rho_s c_s S\,dz$. Entre les deux instants, sa variation locale de température est $\partial_t T\,dt$, d'où une autre expression :

$$\boxed{dU=\rho_s c_s S\,dz\,\partial_t T\,dt}$$

> [!METHODE]
> Dans un bilan local, la différence des courants entre les faces fait apparaître une dérivée **spatiale**. Le stockage dans le volume fait apparaître une dérivée **temporelle**.

### Q7
> [!INDICATION]
> Égaler les deux expressions de Q6 avant de remplacer le flux par la loi constitutive du matériau.

#### Solution

Après simplification par $S\,dz\,dt$, le bilan local est $\rho_s c_s\partial_t T=-\partial_z j_Q$. La loi de Fourier en dimension un donne $j_Q=-\kappa\partial_zT$. Comme $\kappa$ est constante, on aboutit à

$$\boxed{\partial_tT=D\partial_z^2T}$$

Le coefficient $D=\kappa/(\rho_s c_s)$ est la diffusivité. Le membre de gauche est une température divisée par un temps ; la dérivée seconde du membre de droite est une température divisée par une longueur au carré. On retrouve donc $[D]=\mathsf{L^2\,T^{-1}}$, en $\mathrm{m^2\,s^{-1}}$.

### Q8
> [!INDICATION]
> Retrancher la moyenne et traiter uniquement la partie oscillante en notation complexe. Identifier les multiplicateurs correspondant aux dérivées de l'exponentielle.

> [!INDICATION]
> Pour sélectionner la racine de la relation de dispersion, examiner le module de la solution lorsque $z$ augmente, avec la convention de phase de l'énoncé.

#### Solution

On se place après extinction des transitoires : la surface force le sol à la pulsation $\omega$. Pour la perturbation en $e^{i(\omega t-kz)}$, la dérivée temporelle multiplie par $i\omega$ et la dérivée spatiale seconde par $-k^2$. La relation de dispersion est donc

$$k^2=-\frac{i\omega}{D}$$

Puisque $(1-i)^2=-2i$, la racine de partie réelle positive est

$$k=(1-i)\sqrt{\frac{\omega}{2D}}$$

Pour lire le sens physique, posons $\delta_t=\sqrt{2D/\omega}$. La phase est retardée de $k'z=z/\delta_t$ par rapport à la surface : les maxima arrivent plus tard en profondeur. Le module est multiplié par $e^{k''z}$, avec $k''=-1/\delta_t$. Il est donc divisé par $e$ à chaque profondeur supplémentaire $\delta_t$. L'autre racine donnerait une perturbation croissante dans le demi-espace. En prenant la partie réelle :

$$\boxed{T(z,t)=\theta_0+T_0e^{-z/\delta_t}\cos\!\left(\omega t-\frac z{\delta_t}\right)}$$

> [!PIEGE]
> Le signe d'une partie imaginaire associée à l'atténuation dépend de la convention d'exponentielle. La vérification physique porte sur le **module en profondeur**, pas sur un signe mémorisé pour $k''$.

### Q9
> [!INDICATION]
> Un seuil vérifié à tout instant impose une condition sur l'enveloppe du signal, non sur le cosinus à une date particulière.

> [!INDICATION]
> Préciser à quelle grandeur on rapporte le pourcentage. Exprimer la longueur de pénétration en fonction de la période pour utiliser une année en secondes.

#### Solution

L'écart maximal à la moyenne est $T_0e^{-z/\delta_{\rm an}}$. Prenons comme référence l'amplitude de l'oscillation imposée : il ne doit rester que $1\,\%$ de cette amplitude. Le calcul ne dépend alors pas de l'estimation climatique choisie en Q1.

On utilise la capacité thermique massique donnée, $8{,}50\times10^3\,\mathrm{J\,kg^{-1}\,K^{-1}}$. Avec les autres constantes, on trouve

$$
\begin{aligned}
D&=\frac{3{,}00}{(2{,}65\times10^3)(8{,}50\times10^3)}\,\mathrm{m^2\,s^{-1}}\\
&=1{,}33\times10^{-7}\,\mathrm{m^2\,s^{-1}}.
\end{aligned}
$$

Avec $\mathcal P_{\rm an}=365{,}25$ jours, la longueur $\delta_{\rm an}=\sqrt{D\mathcal P_{\rm an}/\pi}$ vaut $1{,}16\,\mathrm m$. La condition sur l'enveloppe est $e^{-z/\delta_{\rm an}}\leq 10^{-2}$. La première profondeur qui convient est

$$\boxed{z_e=\delta_{\rm an}\ln 100=5{,}33\,\mathrm m}$$

**Autre lecture du seuil.** On ne peut pas diviser un écart par la valeur numérique $0$ de la moyenne en degrés Celsius. Si le seuil visé est $1\,\%$ de la température absolue moyenne, l'écart toléré est $0{,}01\times273{,}15\,\mathrm K$. On aurait alors, pour $T_0=10\,\mathrm K$,

$$z_e=\delta_{\rm an}\ln\!\left(\frac{10}{2{,}7315}\right)=1{,}50\,\mathrm m$$

Dans les deux lectures, la couverture rocheuse au centre du tunnel est immense devant $z_e$. La roche n'y ressent pratiquement pas les saisons. Ce résultat explique une **stabilité**, et non la température moyenne élevée : dans ce premier modèle, la température profonde tendrait vers $\theta_0$.

### Q10
> [!INDICATION]
> Comparer les longueurs de pénétration de deux périodes différentes dans le même matériau. Quelle partie du spectre est la plus atténuée à profondeur donnée ?

#### Solution

En notant $\mathcal P_{\rm jour}$ la période quotidienne, on a

$$\frac{\delta_{\rm jour}}{\delta_{\rm an}}=\sqrt{\frac{\mathcal P_{\rm jour}}{\mathcal P_{\rm an}}}$$

La longueur quotidienne ne vaut que $6{,}05\,\mathrm{cm}$. À $z_e=\delta_{\rm an}\ln100$, l'amplitude quotidienne, rapportée à sa propre valeur de surface, est

$$\exp\!\left(-\ln(100)\sqrt{\frac{\mathcal P_{\rm an}}{\mathcal P_{\rm jour}}}\right)\simeq5{,}98\times10^{-39}$$

Même à la profondeur alternative de $1{,}50\,\mathrm m$, le facteur n'est que de l'ordre de $10^{-11}$. Les variations quotidiennes sont donc a fortiori imperceptibles. À $z>0$ fixé, le gain tend vers un à basse fréquence et vers zéro à haute fréquence : **le sol se comporte en passe-bas**. Il n'est pas nécessaire de l'assimiler à un filtre du premier ordre.

### I.B. — Température d'origine géophysique

On change de problème : la température étudiée est désormais une moyenne stationnaire. La source $P(z)$ est une puissance **par unité de volume**, alors que la donnée au niveau du manteau est une puissance **par unité de surface**.

### Q11
> [!INDICATION]
> Reprendre la tranche de Q4 et ajouter l'énergie produite dans son volume. Que devient le terme de stockage en régime stationnaire ?

#### Solution

Pendant $dt$, la conduction apporte $[j_z(z)-j_z(z+dz)]S\,dt$. La radioactivité apporte $P(z)S\,dz\,dt$, terme positif. La stationnarité impose que leur somme soit nulle, d'où

$$\boxed{\frac{dj_z}{dz}=P(z)}$$

La loi de Fourier transforme ce bilan en $T''(z)=-P(z)/\kappa$. Il ne faut pas annuler $j_z$ : un régime stationnaire autorise le passage permanent de chaleur. À la base, le manteau fournit un courant vers le haut, soit $j_z(L_c)=-j_m$.

### Q12
> [!INDICATION]
> Commencer par intégrer l'équation du flux depuis la face où le flux est connu. N'intégrer la loi de Fourier qu'ensuite, depuis la face où la température est connue.

#### Solution

Entre la profondeur $z$ et le manteau, le bilan donne

$$j_z(L_c)-j_z(z)=\int_z^{L_c}P_0e^{-u/H}\,du$$

Il vient

$$j_z(z)=-j_m-P_0H\left(e^{-z/H}-e^{-L_c/H}\right)$$

La chaleur remonte : le module du courant à la cote $z$ comprend ce qui vient du manteau et ce qui a été produit **sous** cette cote. Pour passer au profil thermique, on écrit

$$T_g(z)-\theta_0=-\frac{1}{\kappa}\int_0^z j_z(u)\,du$$

Le terme constant du flux produit un terme linéaire et le terme exponentiel s'intègre sur la longueur $H$. Finalement,

$$\boxed{T_g(z)=\theta_0+\frac{j_m-P_0He^{-L_c/H}}{\kappa}\,z+\frac{P_0H^2}{\kappa}(1-e^{-z/H})}$$

> [!METHODE]
> Vérifier les deux conditions différentes : en $0$, le profil redonne la température imposée ; en $L_c$, c'est sa **dérivée** qui redonne le flux imposé. Ces tests détectent notamment une erreur sur le signe du terme en $e^{-L_c/H}$.

### Q13
> [!INDICATION]
> Imaginer un bilan sur la croûte entière. Où doit ressortir la chaleur si elle ne peut pas s'accumuler ?

#### Solution

La puissance par unité de surface qui sort au sommet vaut $j_m+\int_0^{L_c}P(z)\,dz$. C'est un **module**. La normale de sortie au sommet est $-\hat e_z$. L'expression vectorielle est par conséquent

$$\boxed{\vec j_S=-\left[j_m+P_0H(1-e^{-L_c/H})\right]\hat e_z}$$

On retrouve $j_z(0)$ de Q12. Le terme $P_0H$ a bien les unités d'un flux surfacique.

### Q14
> [!INDICATION]
> Dans le profil de température, isoler les deux contributions exactement proportionnelles à $z$. Comparer leurs coefficients dans la même unité de flux.

#### Solution

Le coefficient mantellique provient de $j_m=35{,}0\,\mathrm{mW\,m^{-2}}$. Le coefficient qu'on lui retranche provient de

$$P_0He^{-L_c/H}=0{,}278\,\mathrm{mW\,m^{-2}}$$

Le rapport est de $0{,}794\,\%$. On néglige donc ce second coefficient, **sans négliger l'échauffement radiogénique** :

$$T_g(z)\simeq\theta_0+\frac{j_mz}{\kappa}+\frac{P_0H^2}{\kappa}(1-e^{-z/H})$$

Pour $z=1{,}70\,\mathrm{km}$, les deux élévations de température sont respectivement $19{,}8\,\mathrm K$ et $13{,}0\,\mathrm K$. Leur somme, avant arrondi, donne **$32{,}9\,{}^\circ\mathrm C$** pour la température. Le profil non simplifié donne $32{,}7\,{}^\circ\mathrm C$. Un modèle plan de croûte stationnaire rend donc déjà compte de l'ordre de grandeur observé.

Enfin, Q13 donne **$j_S=-59{,}7\,\mathrm{mW\,m^{-2}}$** ; l'approximation qui néglige $e^{-L_c/H}$ donne $-60{,}0\,\mathrm{mW\,m^{-2}}$.

### I.C. — Prise en compte du relief

Cette fois, ce n'est pas le temps qui sélectionne une longueur de pénétration : c'est la longueur d'onde **horizontale** de la condition imposée à la surface.

### Q15
> [!INDICATION]
> Retirer la valeur moyenne de surface pour chercher un mode séparé. La dépendance selon $x$ est fixée par les données, et non par une condition à déterminer en profondeur.

> [!INDICATION]
> Une fois les solutions verticales trouvées, appliquer la condition à l'infini et comparer la longueur obtenue aux $1{,}70\,\mathrm{km}$ de couverture.

#### Solution

L'équation stationnaire sans source est celle de Laplace :

$$\partial_x^2T+\partial_z^2T=0$$

Pour un produit $X(x)Z(z)$, on a $X''/X=-Z''/Z$. En posant $\mu=2\pi/\lambda$, le mode $\cos(\mu x)$ de la surface donne $X''/X=-\mu^2$. L'équation verticale est donc $Z''=\mu^2Z$. Le mode $e^{\mu z}$ diverge en profondeur ; seul le mode décroissant convient. Pour la valeur moyenne, la solution verticale serait affine, donc constante par la même exigence de finitude. En ajustant les amplitudes à la surface, on trouve

$$\boxed{T(x,z)=T_s+T_1\cos(\mu x)e^{-\mu z}}$$

Ici $\delta_x=\lambda/(2\pi)=1{,}59\,\mathrm{km}$. Le rapport de l'amplitude au tunnel à celle de surface vaut $e^{-\mu z}=0{,}344$. Un tiers environ du contraste subsiste, ce qui justifie son étude.

### Q16
> [!INDICATION]
> Si l'on retranche un profil particulier qui tient déjà compte de la production interne, quelle équation vérifie la différence ? Quelle donnée de surface lui reste-t-il à satisfaire ?

#### Solution

L'équation est maintenant $\partial_x^2T+\partial_z^2T=-P(z)/\kappa$. Le profil $T_s+T_g(z)-\theta_0$ de Q12 est une solution particulière qui prend en surface la valeur constante $T_s$. Il reste à satisfaire la partie sinusoïdale de la condition en $z=0$. Elle ne doit pas produire une deuxième fois le terme source. On ajoute donc la solution de l'équation homogène, de moyenne nulle :

$$\boxed{T(x,z)=T_s+\frac{j_m-P_0He^{-L_c/H}}{\kappa}z+\frac{P_0H^2}{\kappa}(1-e^{-z/H})+T_1\cos(\mu x)e^{-\mu z}}$$

**Précision sur le manteau.** Cette formule traite la modulation comme dans un demi-espace. Si le flux au fond de la croûte doit être exactement uniforme, la dérivée verticale de la modulation doit y être nulle. La fonction qui remplace alors $e^{-\mu z}$ est

$$Z_{\rm rel}(z)=\frac{\cosh[\mu(L_c-z)]}{\cosh(\mu L_c)}$$

Elle vaut un à la surface et sa dérivée s'annule en $L_c$. Avec $\mu L_c=28{,}3$, la différence avec l'exponentielle est négligeable au tunnel.

### Q17
> [!INDICATION]
> La température de l'air est imposée sur la surface réelle $z=h(x)$, pas dans le plan de calcul $z=0$. Relier les deux valeurs à $x$ fixé par un développement limité.

> [!INDICATION]
> Dans le terme déjà multiplié par $h$, distinguer le gradient du profil moyen et celui de la perturbation créée par le relief. Identifier leur ordre en $h_0$.

#### Solution

Pour un relief de petite amplitude devant les longueurs verticales de variation, on reporte la condition de surface sur le plan de référence :

$$T(x,0)=T(x,h)-h\,\partial_zT(x,0)+O(h_0^2)$$

Dans Q16, la dérivée du profil moyen en surface s'obtient directement par la loi de Fourier. En incluant la modulation, on a

$$\partial_z T(x,0)=-\frac{j_S}{\kappa}-\mu T_1\cos(\mu x)$$

En l'absence de relief il n'y aurait pas de modulation dans cette question ; $T_1$ est donc lui-même du premier ordre en $h_0$. Le produit de $h$ par le dernier terme de la dérivée ne doit pas être retenu. Puisque la température à la surface réelle vaut $\theta_0+\beta h$, on obtient alors

$$T(x,0)=\theta_0+\left(\beta+\frac{j_S}{\kappa}\right)h(x)+O(h_0^2)$$

Le contraste utile est la **différence des gradients** : gradient de l'air $\beta$ moins gradient géothermique $-j_S/\kappa$. Par exemple, si ces deux gradients étaient égaux, déplacer la frontière ne nécessiterait aucune correction de premier ordre à l'intérieur de la roche.

Avec $h(x)=h_0\cos(2\pi x/\lambda)$, la moyenne de surface dans le plan équivalent est $\theta_0$ et l'amplitude est $c_3h_0$. La solution, au premier ordre, est

$$\boxed{T(x,z)=\theta_0+c_1z+c_2(1-e^{-z/H})+c_3h_0\cos\!\left(\frac{2\pi x}{\lambda}\right)e^{-z/\delta}}$$

où

$$
\begin{aligned}
c_1&=\frac{j_m-P_0He^{-L_c/H}}{\kappa},\\
c_2&=\frac{P_0H^2}{\kappa},\\
c_3&=\beta+\frac{j_S}{\kappa},\\
\delta&=\frac{\lambda}{2\pi}.
\end{aligned}
$$

Dans l'approximation de Q14, $c_1\simeq j_m/\kappa$. Les coefficients $c_1$ et $c_3$ sont des gradients, tandis que $c_2$ est un écart de température.

## Partie II — Radioactivité $\alpha$ et effet tunnel

Le coefficient essentiel de cette partie est $T$, qui désigne désormais une **probabilité de transmission**. Il sera d'abord obtenu comme rapport de courants, puis utilisé comme probabilité de sortie du noyau lors d'une tentative.

### II.A. — Le quanton libre

### Q18
> [!INDICATION]
> Distinguer la densité de probabilité de la probabilité attachée à un intervalle. C'est cette dernière qui est sans dimension.

#### Solution

Le postulat de Born associe à l'amplitude complexe une densité réelle et positive. Pour un état normalisé sur l'axe, la probabilité de trouver la particule dans $[x,x+dx]$ à l'instant $t$ s'écrit

$$\boxed{dP=\Psi^*(x,t)\Psi(x,t)\,dx=|\Psi(x,t)|^2dx}$$

Comme $dx$ est une longueur, la densité est en $\mathrm{m^{-1}}$. L'amplitude elle-même est en $\mathrm{m^{-1/2}}$, donc de dimension $\mathsf{L^{-1/2}}$.

### Q19
> [!INDICATION]
> Interpréter l'intégrale comme une somme de probabilités d'événements incompatibles couvrant toutes les positions possibles.

#### Solution

La condition

$$\int_{-\infty}^{+\infty}|\Psi(x,t)|^2dx=1$$

signifie qu'une mesure de position donne avec certitude un résultat appartenant à l'axe. Elle fixe la norme d'un état physique localisé. Elle ne dit pas que toutes les positions sont équiprobables : c'est la forme de $|\Psi|^2$ qui donne leur répartition.

### Q20
> [!INDICATION]
> Faire l'analogie avec un bilan local de charge sans source : si la probabilité dans un intervalle diminue, où est-elle passée ?

#### Solution

$\rho=|\Psi|^2$ est telle que son intégrale sur un intervalle donne la probabilité d'y détecter la particule. La conservation locale s'écrit

$$\boxed{\partial_t\rho+\vec\nabla\cdot\vec j=0}$$

Ici la particule se déplace sur un axe. En intégrant entre deux positions fixes $x_1$ et $x_2$, on trouve

$$\frac{d}{dt}\int_{x_1}^{x_2}\rho(x,t)\,dx=j_x(x_1,t)-j_x(x_2,t)$$

Le courant à gauche alimente l'intervalle ; le courant à droite le vide. En dimension un, $j_x$ représente une probabilité par unité de temps, avec un signe indiquant le sens de passage.

### Q21
> [!INDICATION]
> Comparer la vitesse caractéristique à la vitesse de la lumière. Puis insérer le produit $\varphi f$ dans l'équation et diviser par ce produit là où il est non nul.

#### Solution

Le régime non relativiste correspond à $v\ll c$, donc à une énergie **cinétique** petite devant $mc^2$. Le potentiel ne dépendant que de la position, la séparation conduit à

$$-\frac{\hbar^2}{2m}\frac{\varphi''}{\varphi}+V(x)=i\hbar\frac{f'}{f}$$

Le membre de gauche ne dépend que de $x$ et celui de droite que de $t$. Leur valeur commune est une constante : c'est l'énergie $E$ de l'état stationnaire. On obtient l'équation spatiale

$$\boxed{-\frac{\hbar^2}{2m}\varphi''+V\varphi=E\varphi}$$

La solution temporelle est une exponentielle complexe, car $f'/f=-iE/\hbar$. Après absorption de sa constante multiplicative dans $\varphi$,

$$\boxed{\Psi(x,t)=\varphi(x)e^{-iEt/\hbar}}$$

L'énergie étant réelle, la phase évolue mais le module ne change pas. La probabilité $dP=|\varphi(x)|^2dx$ est stationnaire ; cela n'oblige pas le courant à être nul.

### Q22
> [!INDICATION]
> Examiner le signe du coefficient de $\varphi$ dans l'équation spatiale pour $V=0$. Pour interpréter les deux termes, suivre une phase constante lorsque le temps augmente.

#### Solution

Puisque $E>0$, on pose $k=\sqrt{2mE}/\hbar>0$. L'équation spatiale est $\varphi''+k^2\varphi=0$, d'où la solution générale

$$\varphi(x)=Ae^{ikx}+Be^{-ikx}$$

Les deux termes ont la même énergie et le même facteur temporel. En notant $\omega=E/\hbar$,

$$\boxed{\Psi(x,t)=Ae^{i(kx-\omega t)}+Be^{i(-kx-\omega t)}}$$

La phase du premier terme reste constante si $x$ augmente à la vitesse $\omega/k$. Pour le second, $x$ doit diminuer à cette même vitesse en module. Il s'agit donc de deux ondes planes de sens de propagation opposés, pas de deux énergies différentes.

### Q23
> [!INDICATION]
> Relier la pulsation spatiale à la longueur d'onde. Comparer ensuite les expressions classiques et quantiques de l'énergie libre.

#### Solution

Pour une onde plane, $\vec k$ a la direction de propagation et pour norme $2\pi/\lambda$. Ici il vaut $+k\hat u_x$ pour le terme en $A$ et $-k\hat u_x$ pour le terme en $B$. L'équation spatiale donne $E=\hbar^2k^2/(2m)$ ; l'énergie de la particule libre est aussi $p^2/(2m)$. La relation orientée associée à chaque onde est

$$\boxed{\vec p=\hbar\vec k}$$

C'est la relation de de Broglie, équivalente en norme à $\lambda=h/p$. Une superposition des deux ondes n'a pas en général une impulsion unique.

### II.B. — Effet tunnel

La barrière occupe un intervalle **fini**, $0<x<a$. Le type de solution dépend du signe de $E-V$, tandis que le choix des coefficients dans les régions extérieures dépend du sens de l'incidence.

### Q24
> [!INDICATION]
> Tester l'existence d'une trajectoire classique dans la barrière à l'aide de l'énergie cinétique locale.

#### Solution

Dans la région ii, il faudrait que l'énergie cinétique classique soit $E-V_0$, qui est négative. Une trajectoire réelle à cette énergie ne peut pas entrer dans la barrière. La particule repart vers les $x$ décroissants : **réflexion totale, transmission nulle**. Ce résultat ne dépend pas de la largeur $a$ en mécanique classique.

### Q25
> [!INDICATION]
> Réutiliser Q22 dans les deux régions de potentiel nul. Dans laquelle des deux régions l'une des ondes représenterait-elle une deuxième source de particules, absente de l'expérience ?

#### Solution

Dans les régions i et iii, le nombre d'onde est le même, $k=\sqrt{2mE}/\hbar$. À gauche il y a l'onde fournie par la source et une onde qui peut revenir de la barrière. À droite il ne peut y avoir qu'une onde qui s'éloigne de celle-ci. Avec le facteur commun $e^{-iEt/\hbar}$ sous-entendu, cela donne

$$
\begin{aligned}
\varphi_{\rm i}(x)&=Ae^{ikx}+Be^{-ikx},\\
\varphi_{\rm iii}(x)&=Fe^{ikx}.
\end{aligned}
$$

Le coefficient nul à droite serait celui de $e^{-ikx}$. Ce choix ne résulte pas d'une condition de finitude, mais de la préparation du faisceau.

### Q26
> [!INDICATION]
> Comparer le signe de $E-V_0$ à celui rencontré dans les régions libres. Les arguments de finitude à l'infini s'appliquent-ils à l'intérieur de la barrière ?

#### Solution

Pour $E<V_0$, le nombre $q=\sqrt{2m(V_0-E)}/\hbar$ est réel positif. L'équation spatiale prend la forme $\varphi''=q^2\varphi$. Sa solution générale est

$$\boxed{\varphi_{\rm ii}(x)=C_+e^{qx}+C_-e^{-qx}}$$

Ces exponentielles ne sont pas des ondes planes progressives à phase oscillante. Mais $e^{qx}$ reste fini pour $0\leq x\leq a$ : le supprimer a priori empêcherait en général de satisfaire les conditions aux deux bords.

### Q27
> [!INDICATION]
> Un saut fini du potentiel ne constitue pas une source singulière dans l'équation de Schrödinger. Quelles quantités faut-il donc raccorder ?

> [!INDICATION]
> Les équations de raccordement sont homogènes. Réfléchir à ce qui se passe si l'on multiplie toutes les amplitudes par le même nombre complexe.

#### Solution

La fonction d'onde est continue. Sa dérivée l'est aussi pour ce potentiel fini et cette masse constante : l'intégration de l'équation spatiale sur un intervalle de largeur tendant vers zéro ne produit pas de saut de $\varphi'$. On écrit donc, successivement, la continuité de $\varphi$ puis de $\varphi'$ en $0$ et en $a$ :

$$
\begin{aligned}
A+B&=C_++C_-,\\
ik(A-B)&=q(C_+-C_-),\\
C_+e^{qa}+C_-e^{-qa}&=Fe^{ika},\\
q(C_+e^{qa}-C_-e^{-qa})&=ikFe^{ika}.
\end{aligned}
$$

Les raccordements déterminent les amplitudes **relativement à l'amplitude incidente**. Il faut encore spécifier $A$, par exemple en fixant le flux du faisceau incident et en choisissant son origine de phase. On peut aussi choisir $A$ unité dans une normalisation conventionnelle de diffusion.

> [!PIEGE]
> La normalisation de Q19 convient à un paquet d'ondes. Elle ne s'applique pas sous cette forme à un état monochromatique dont l'amplitude transmise a un module constant jusqu'à $+\infty$.

### Q28
> [!INDICATION]
> Réécrire le courant donné dans l'énoncé à l'aide d'une partie imaginaire. Examiner les termes croisés de l'onde incidente et de l'onde réfléchie.

> [!INDICATION]
> Pour définir une transmission, choisir au dénominateur le courant qui arrive effectivement sur la barrière, et non le courant net à gauche.

#### Solution

Le facteur temporel disparaît du produit $\Psi^*\partial_x\Psi$. Le courant s'écrit donc

$$j_x=\frac{\hbar}{m}\operatorname{Im}(\varphi^*\varphi')$$

Une onde $Ae^{ikx}$ apporte le courant $(\hbar k/m)|A|^2$. Pour une onde en $e^{-ikx}$ le signe s'inverse. Dans la superposition à gauche, les termes croisés dans $\varphi^*\varphi'$ sont proportionnels à $ik$ fois la différence d'un nombre et de son conjugué : ils sont réels et n'affectent pas le courant. Ainsi,

$$
\begin{aligned}
\vec j_{\rm i}&=\frac{\hbar k}{m}\big(|A|^2-|B|^2\big)\hat u_x,\\
\vec j_{\rm iii}&=\frac{\hbar k}{m}|F|^2\hat u_x.
\end{aligned}
$$

À gauche, le premier terme représente le flux incident et le second le flux réfléchi. À droite, tout le flux est transmis. Les coefficients sont des rapports de **modules de courants** :

$$
\begin{aligned}
R&=\frac{|j_{\rm réfléchi}|}{j_{\rm incident}}=\left|\frac{B}{A}\right|^2,\\
T&=\frac{j_{\rm transmis}}{j_{\rm incident}}=\left|\frac{F}{A}\right|^2.
\end{aligned}
$$

Les facteurs de vitesse $\hbar k/m$ se simplifient car les potentiels sont les mêmes des deux côtés. La probabilité n'étant ni absorbée ni accumulée, le courant net à gauche égale celui à droite, donc $R+T=1$.

### Q29
> [!INDICATION]
> Pour le tableau, regarder d'abord ce que devient le coefficient de $\sinh^2(qa)$ lorsque le niveau d'énergie est à mi-hauteur de la barrière.

> [!INDICATION]
> Pour l'approximation générale, comparer $a$ à la longueur de décroissance d'une amplitude. Étudier ensuite le préfacteur en fonction de la variable sans dimension $E/V_0$.

#### Solution

Dans l'application numérique, $V_0-E=1{,}00\,\mathrm{eV}$ et le coefficient de $\sinh^2(qa)$ vaut un. L'identité $1+\sinh^2u=\cosh^2u$ donne $T=1/\cosh^2(qa)$. On convertit l'énergie en joules avant de calculer $q$. Avec $\hbar=1{,}05\times10^{-34}\,\mathrm{J\,s}$ et la valeur de la charge élémentaire fournie dans le sujet :

$$q=\frac{\sqrt{2m_e(V_0-E)}}{\hbar}=5{,}16\times10^9\,\mathrm{m^{-1}}$$

| Largeur $a$ (nm) | Épaisseur réduite $qa$ | Transmission $T$ |
|---:|---:|---:|
| $0{,}50$ | $2{,}58$ | $2{,}27\times10^{-2}$ |
| $1{,}00$ | $5{,}16$ | $1{,}32\times10^{-4}$ |
| $2{,}00$ | $10{,}3$ | $4{,}38\times10^{-9}$ |

La barrière est dite **épaisse pour l'énergie considérée** lorsque $a\gg1/q$. Alors $\sinh^2(qa)\simeq e^{2qa}/4$ et le terme exponentiel domine le dénominateur de la formule de transmission. Pour un rapport d'énergies quelconque dans $0<E<V_0$, cela donne

$$T\simeq\frac{16E(V_0-E)}{V_0^2}e^{-2qa}$$

Posons $u=E/V_0$. Le préfacteur $T_0=16u(1-u)$ a pour dérivée $16(1-2u)$ ; il croît puis décroît, avec un maximum égal à $4$ au milieu de l'intervalle et une limite nulle aux deux bords. À énergie fixée, en augmentant la largeur on augmente $2qa$ sans changer $\ln T_0$. Ainsi, à l'ordre exponentiel dominant,

$$\boxed{\ln T\simeq-2qa}$$

> [!PIEGE]
> C'est $\ln T_0$ qui est négligé devant $2qa$, et non $T_0$ qui serait nécessairement proche de un. Comme $\ln T_0$ tend vers $-\infty$ aux bords de l'intervalle, vérifier $|\ln T_0|\ll2qa$ si l'énergie varie elle aussi.

### II.C. — Radioactivité $\alpha$

À l'extérieur du puits nucléaire, le potentiel décroît avec la distance. Il faut donc déterminer **où finit** la barrière avant d'en estimer la transmission.

### Q30
> [!INDICATION]
> Après émission, quelle charge reste-t-il au noyau fils ? Utiliser le produit des charges en interaction, puis distinguer le bord nucléaire du point de rebroussement extérieur.

> [!INDICATION]
> Pour argumenter que la barrière est épaisse, on peut limiter l'étude à une partie de sa largeur sur laquelle $V-E$ est minoré par une quantité positive connue.

#### Solution

La particule $\alpha$ porte $2e$, le noyau fils $(Z-2)e$. La constante du problème est donc $K=2(Z-2)e^2$. Introduisons $\mathcal C=K/(4\pi\varepsilon_0)$ : c'est une énergie multipliée par une longueur. Le maximum du potentiel extérieur est atteint juste à la sortie du puits, en $x_0$. À l'autre extrémité de la région interdite, en $x_m$, l'énergie disponible égale le potentiel. On en déduit

$$
\begin{aligned}
V_0&=\frac{\mathcal C}{x_0},\\
x_m&=\frac{\mathcal C}{E}.
\end{aligned}
$$

Pour $Z=92$, le produit des charges vaut $180e^2$. On trouve $\mathcal C=4{,}19\times10^{-26}\,\mathrm{J\,m}$. Avec $x_0=3{,}50\,\mathrm{fm}$, le sommet est à **$74{,}4\,\mathrm{MeV}$**, donc très au-dessus des $4{,}00\,\mathrm{MeV}$ de la particule. La distance $x_m$ vaut $6{,}51\times10^{-14}\,\mathrm m$ et la largeur interdite **$x_m-x_0=6{,}16\times10^{-14}\,\mathrm m$**.

Pour tester l'épaisseur, on ne peut pas utiliser la valeur maximale de $q$ comme si elle régnait partout. En revanche, jusqu'à $x_m/2$, le potentiel est au moins $2E$. Sur $[x_0,x_m/2]$ on a donc la borne $q(x)\geq\sqrt{2m_\alpha E}/\hbar$. L'épaisseur réduite sur cette portion est au moins

$$\frac{\sqrt{2m_\alpha E}}{\hbar}\left(\frac{x_m}{2}-x_0\right)=25{,}6$$

Cette seule portion suffit à assurer une forte atténuation. Il est donc justifié de parler de **barrière épaisse**, sans prétendre que le voisinage immédiat de $x_m$ atténue fortement.

### Q31
> [!INDICATION]
> Suivre le facteur d'atténuation cumulé depuis l'entrée de la barrière jusqu'à une position variable $x$. Comment incorporer l'atténuation supplémentaire d'une tranche ?

> [!INDICATION]
> Distinguer l'exposant de décroissance d'une amplitude de celui d'une probabilité. Une grandeur logarithmique permet d'additionner les contributions successives.

#### Solution

On ne retient de Q29 que l'atténuation exponentielle de la probabilité. Sur une tranche où $q(x)$ est traité comme constant, elle conduit à la règle locale

$$T(x+dx)\simeq T(x)e^{-2q(x)dx}$$

Le facteur deux provient du passage de l'amplitude à la probabilité. Pour $q(x)dx\ll1$, le développement de l'exponentielle donne

$$T(x+dx)-T(x)\simeq-2q(x)T(x)\,dx$$

La variation relative est donc $d\ln T\simeq-2q(x)dx$. Le facteur cumulé à l'entrée est pris égal à un, puisque l'on compte uniquement l'atténuation lors de la traversée. On intègre jusqu'au point où $V=E$, avec $q(x)=\sqrt{2m_\alpha(V(x)-E)}/\hbar$ :

$$\boxed{\ln T\simeq-\frac{2}{\hbar}\int_{x_0}^{x_m}\sqrt{2m_\alpha\left(\frac{K}{4\pi\varepsilon_0x}-E\right)}\,dx}$$

> [!METHODE]
> Comprendre la construction comme la somme des **exposants locaux** pour une barrière globalement épaisse. Une tranche ne peut pas vérifier à la fois $q\,dx\gg1$ et $q\,dx\ll1$. Multiplier les transmissions exactes de petites barrières indépendantes ne serait pas une démonstration : les raccordements entre tranches ne sont pas indépendants.

### Q32
> [!INDICATION]
> Utiliser la condition définissant $x_m$ pour faire apparaître exactement la racine carrée de l'intégrale fournie.

> [!INDICATION]
> Après avoir appliqué l'approximation admise, remplacer tous les $x_m$ restants. L'un des deux termes ne doit plus dépendre de l'énergie.

#### Solution

Puisque $E=\mathcal C/x_m$, la différence sous la racine s'écrit $V(x)-E=E(x_m/x-1)$. La relation précédente devient

$$\ln T\simeq-\frac{2\sqrt{2m_\alpha E}}{\hbar}\int_{x_0}^{x_m}\sqrt{\frac{x_m}{x}-1}\,dx$$

L'approximation de l'énoncé conserve deux termes pour $x_0/x_m\ll1$. Le premier fait intervenir $\sqrt E\,x_m=\mathcal C/\sqrt E$. Dans le second apparaît $\sqrt{Ex_mx_0}=\sqrt{\mathcal C x_0}$, indépendant de $E$. On obtient ainsi

$$\boxed{\ln T\simeq a-\frac{b}{\sqrt E}}$$

avec

$$
\begin{aligned}
a&=\frac{4}{\hbar}\sqrt{2m_\alpha\mathcal C x_0},\\
b&=\frac{\pi}{\hbar}\mathcal C\sqrt{2m_\alpha},\\
\mathcal C&=\frac{2(Z-2)e^2}{4\pi\varepsilon_0}.
\end{aligned}
$$

Le coefficient $a$ est sans dimension et $b$ a la dimension d'une racine d'énergie. Le signe du terme en $b$ est essentiel : quand l'énergie diminue, la région interdite s'élargit et la transmission doit diminuer.

### Q33
> [!INDICATION]
> Séparer deux questions : combien de fois la particule se présente-t-elle devant la barrière par seconde, et quelle fraction de ces tentatives réussit ?

> [!INDICATION]
> Écrire un bilan sur les noyaux encore présents à l'instant $t$. La demi-vie porte sur cette population, pas sur le temps qui sépare deux tentatives individuelles.

#### Solution

Entre deux chocs sur la barrière extérieure, la particule parcourt une distance de l'ordre du diamètre $2x_0$. Avec l'estimation de vitesse $v\simeq\sqrt{2E/m_\alpha}$ proposée par l'énoncé,

$$
\begin{aligned}
t_m&\simeq\frac{2x_0}{v}=2x_0\sqrt{\frac{m_\alpha}{2E}},\\
\nu&=\frac{1}{t_m}\simeq\frac{1}{2x_0}\sqrt{\frac{2E}{m_\alpha}}.
\end{aligned}
$$

Pour l'exemple de l'uranium, la vitesse estimée vaut $1{,}39\times10^7\,\mathrm{m\,s^{-1}}$ : l'estimation est bien non relativiste. On trouve $t_m\simeq5{,}03\times10^{-22}\,\mathrm s$, soit $1{,}99\times10^{21}$ tentatives par seconde.

Le taux d'émission, pour un noyau qui a survécu, est $\Gamma\simeq\nu T$. En effet, après $n$ tentatives indépendantes, la probabilité de n'avoir pas traversé vaut $(1-T)^n$. Pour $T\ll1$ et $n\simeq t/t_m$, elle est proche de $\exp(-Tt/t_m)$. Ainsi :

- **conditionnellement à la survie à l'instant $t$**, la probabilité d'émission pendant $dt$ est $dp=\Gamma\,dt$, au premier ordre ;
- **depuis la préparation à l'instant zéro**, la probabilité que l'émission se produise entre $t$ et $t+dt$ est $e^{-\Gamma t}\Gamma\,dt$.

La demi-vie est atteinte quand la probabilité de survie vaut $1/2$. Il vient

$$\boxed{\tau_{1/2}=\frac{\ln2}{\Gamma}\simeq\frac{t_m\ln2}{T}}$$

Enfin, Q32 donne

$$\ln\!\left(\frac{\tau_{1/2}}{1\,\mathrm s}\right)\simeq\ln\!\left(\frac{t_m\ln2}{1\,\mathrm s}\right)-a+\frac{b}{\sqrt E}$$

Même si le temps des parcours varie un peu, il n'intervient que dans un logarithme. En le traitant comme presque constant, avec $a$ et $b$ peu variables pour les isotopes comparés, on obtient **une dépendance affine de $\ln\tau_{1/2}$ en $1/\sqrt E$**.

### Q34
> [!INDICATION]
> Identifier les deux changements de convention entre Q33 et le graphe : l'un concerne le logarithme, l'autre l'unité utilisée pour l'énergie.

> [!INDICATION]
> Comparer d'abord les isotopes d'un même élément. En passant ensuite à un autre élément, quel paramètre de la barrière coulombienne change ?

#### Solution

Notons $\epsilon_M=1\,\mathrm{MeV}$. L'abscisse est le nombre $X=(E/\epsilon_M)^{-1/2}$. Diviser la relation de Q33 par $\ln10$ permet de prédire l'ordonnée :

$$\log_{10}\!\left(\frac{\tau_{1/2}}{1\,\mathrm s}\right)\simeq A_Z+B_Z X$$

avec, pour une famille approximativement décrite par les mêmes paramètres,

$$
\begin{aligned}
A_Z&=\log_{10}\!\left(\frac{t_m\ln2}{1\,\mathrm s}\right)-\frac{a}{\ln10},\\
B_Z&=\frac{b}{\sqrt{\epsilon_M}\ln10}.
\end{aligned}
$$

La pente est positive. Aller vers la droite du graphique signifie **réduire** l'énergie : la particule rencontre une barrière plus large et attend plus longtemps avant une tentative réussie. La figure montre bien des alignements approximatifs par famille, sur de nombreux ordres de grandeur de demi-vie. On ne s'attend pas à une seule droite : la pente dépend de $Z-2$ par $b$, et l'ordonnée à l'origine dépend notamment de la limite interne $x_0$ par $a$.

On peut distinguer deux niveaux d'accord sans ajuster de droite sur le dessin. Pour l'uranium, la **pente calculée** est d'environ $156$ : une variation de $0{,}10$ de l'abscisse représente donc une quinzaine de décades selon le modèle. En revanche, si l'on prédit une **valeur absolue** avec $x_0=3{,}50\,\mathrm{fm}$ et $E=4{,}00\,\mathrm{MeV}$, Q32 donne $\ln T\simeq-127$. En reportant la valeur non arrondie dans Q33, on trouve une ordonnée voisine de $33{,}6$, alors que l'échelle représentée s'arrête à $20$. **La forme de la loi est mieux décrite que la demi-vie absolue** : la position de l'entrée de la barrière intervient jusque dans l'exponentielle.

## Bilan

- **Bilan local.** Choisir une direction positive une fois pour toutes, puis écrire « entrées moins sorties plus production égale stockage ». Pour le profil de la croûte, intégrer d'abord le flux depuis le manteau évite de chercher simultanément deux constantes d'intégration.
- **Pénétration d'une perturbation.** Une saison impose une période et donc une profondeur proportionnelle à $\sqrt{\mathcal P}$ ; un relief sinusoïdal impose une longueur d'onde et donc une profondeur proportionnelle à $\lambda$. Comparer chaque profondeur caractéristique à celle de l'observation avant de négliger un effet.
- **Transmission.** Partir de la forme spatiale de l'état stationnaire, imposer le sens de l'incidence, puis comparer des courants. Un rapport d'amplitudes n'est pas un rapport de probabilités.
- **Demi-vie.** Le passage de la barrière à la loi radioactive demande deux informations physiquement distinctes : la transmission par rencontre et le nombre de rencontres par seconde. C'est l'exponentielle de transmission qui rend la demi-vie si sensible à l'énergie.
