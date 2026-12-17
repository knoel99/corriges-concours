# Mines-Ponts MP — Physique 2 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Dans « L’indice et le froid », deux grandeurs très différentes se mesurent à partir d’un effet collectif : l’indice de l’air traduit le déplacement des électrons de ses molécules ; l’aimantation d’un sel traduit la répartition de ses ions entre des orientations d’énergies différentes.

- **Q1–Q10, optique et électromagnétisme.** Il faut passer d’un comptage de franges à une pente expérimentale, puis retrouver cette pente à partir d’un oscillateur forcé et des équations de Maxwell. Les deux points de géométrie à distinguer sont la projection des anneaux à l’infini et le double passage dans la cuve.
- **Q11–Q20, magnétisme et thermodynamique.** On construit le moment d’un ion, sa moyenne de Boltzmann, puis l’entropie du solide. Les calculs utilisent une somme géométrique, un développement limité et l’égalité des dérivées croisées. Ce dernier outil permet aussi de déceler une incompatibilité dans les hypothèses de Q18.

**Gestion des trois heures.** On peut consacrer environ 80 minutes à la première partie, 85 à la seconde et 15 aux schémas, unités et vérifications. Q1, Q3–Q4 et Q11–Q14 sont de bons points d’entrée. Si l’équation de propagation bloque, reprendre en Q9 avec la permittivité fournie. De même, la fin de la partie II peut être abordée directement avec la loi de Curie donnée.

## Partie I — Vérification de la loi de Gladstone-Dale

La première moitié de la partie détermine expérimentalement comment l’indice varie. La seconde explique pourquoi, dans un gaz dilué et loin d’une résonance optique, cette variation suit celle de la masse volumique.

### Q1
> [!INDICATION]
> Quelle équation d’état relie la masse de gaz contenue dans un volume à sa pression et à sa température ? Préciser ce qu’il faut garder fixe dans un mélange de gaz.

#### Solution

Soit $\mathcal M$ la masse molaire moyenne de l’air. En assimilant le mélange à un gaz parfait, une masse $m_{\rm gaz}$ contenue dans le volume $V$ vérifie $pV=(m_{\rm gaz}/\mathcal M)RT$. En divisant par $V$, on obtient la masse volumique :

$$\rho=\frac{\mathcal M p}{RT}$$

À composition et longueur d’onde fixées, le coefficient $K$ de la loi de Gladstone-Dale $n-1=K\rho$ est le même pour les deux états. Il en va donc de même pour $a=K\mathcal M/R$. La loi s’écrit

$$\boxed{n-1=a\frac{p}{T}}$$

Les deux états à comparer sont $(p,T_0)$ et $(p_0,T_0)$. La soustraction élimine le terme constant de l’indice :

$$\boxed{n-n_0=\frac{a}{T_0}(p-p_0)}$$

> [!PIEGE]
> Dans l’équation d’état, utiliser la pression absolue. C’est seulement **après soustraction** que la surpression lue au manomètre suffit.

### Q2
> [!INDICATION]
> Déplier l’interféromètre en remplaçant un miroir par son image dans la séparatrice. Quelle géométrie donne des franges ne dépendant que de l’inclinaison ?

> [!INDICATION]
> Comparer les phases sur un même front d’onde émergent. Pour numéroter les anneaux, partir du centre et suivre la variation de l’ordre, plutôt que de chercher sa grande valeur absolue.

#### Solution

Voici un montage possible, les deux lentilles étant convergentes :

```text
                           M2
                        ───────
                           ↕
S étendue → (Lécl) ─────── / ─────── │ M1
                           ↓
                         (Lproj)
                           ↓ f′
                          écran
```

Le trait oblique représente la séparatrice. **À l’entrée**, la source étendue est dans le plan focal objet de la lentille d’éclairage. Le faisceau issu de chacun de ses points est collimaté, mais les différents points fournissent différentes inclinaisons. **À la sortie**, la lentille de projection rassemble en un point de son plan focal image les rayons parallèles d’une même direction. C’est là qu’il faut mettre l’écran pour voir les anneaux localisés à l’infini.

Les bras étant à angle droit, les miroirs physiques $M_1$ et $M_2$ sont perpendiculaires. En revanche, $M_1$ et le miroir virtuel $M'_2$ sont parallèles. Notons $d$ leur distance : ils délimitent la lame d’air équivalente. Pour un rayon d’inclinaison $\theta$, la réflexion sur le miroir le plus éloigné introduit un aller-retour de longueur $2d/\cos\theta$. Les points d’émergence des deux rayons sont décalés transversalement de $2d\tan\theta$. La projection de ce décalage sur la direction émergente est à retrancher :

$$\begin{aligned}
\delta(\theta)&=n_0\left(\frac{2d}{\cos\theta}-2d\tan\theta\sin\theta\right)\\
&=2n_0d\cos\theta.
\end{aligned}$$

Choisissons le signe tel que $\delta_0=2n_0d>0$. La différence de marche diminue lorsqu’on s’écarte du centre. Le centre étant brillant, le premier anneau brillant est atteint lorsque la différence de marche a **diminué d’une longueur d’onde**, quelle que soit la phase constante propre à la sortie choisie. Au rang $k$,

$$k\lambda=\delta_0(1-\cos\theta_k)$$

À l’ordre demandé, $1-\cos\theta_k\simeq\theta_k^2/2$. L’écran convertit cet angle en une distance $R_k=f'\tan\theta_k\simeq f'\theta_k$. Ainsi

$$\boxed{R_k\simeq f'\sqrt{\frac{2k\lambda}{\delta_0}}}$$

> [!METHODE]
> Le test géométrique est que $R_k^2$ doit être proportionnel à $k$. Les anneaux successifs ne sont donc pas équidistants : ils se resserrent vers l’extérieur.

### Q3
> [!INDICATION]
> Dessiner le trajet du rayon axial pendant un aller-retour dans le bras modifié. La photodiode ne mesure pas une distance : elle compte les périodes d’une variation d’éclairement.

#### Solution

Le rayon situé au centre de la figure est en incidence normale. Dans le bras contenant la cuve, la longueur géométrique modifiée est $L$ à l’aller et $L$ au retour. À la pression $p$, le trajet optique correspondant est $2nL$, au lieu de $2n_0L$ à l’ambiante. Les autres trajets sont inchangés. En choisissant le bras de la cuve avec le signe positif,

$$\Delta\delta(p)=2L(n-n_0)$$

Pendant la fuite, cette contribution passe de $\Delta\delta(p)$ à zéro. La phase relative varie en valeur absolue de $2\pi|\Delta\delta(p)|/\lambda$. Chaque tour de phase correspond à une période d’éclairement, donc au passage d’une frange brillante. En utilisant Q1 pour la surpression positive, on obtient

$$\boxed{N=\frac{2La}{\lambda T_0}(p-p_0)}$$

Un comptage entier de maxima ne mesure pas la fraction de période aux extrémités. L’expression donne le nombre d’ordres parcourus, auquel on assimile le nombre de franges.

> [!PIEGE]
> Le signe de la variation pendant la fuite dépend du bras choisi pour définir la différence de marche. Le facteur deux d’aller-retour et la valeur positive du nombre de franges n’en dépendent pas.

### Q4
> [!INDICATION]
> Identifier la pente de $N$ en fonction de la surpression. Pour une estimation à la main, choisir deux points très éloignés ; pour exploiter toute la série, choisir un critère d’ajustement.

#### Solution

Posons $X=p-p_0$ et notons $b$ la pente de $N=bX$. En isolant l’inconnue dans Q3,

$$a=\frac{\lambda T_0}{2L}\,b$$

Le modèle fixe le point $(0,0)$. La dernière mesure est particulièrement utile à la main : un écart d’une frange sur $111$ pèse proportionnellement bien moins que sur $17$. Avec $1\ \mathrm{bar}=10^5\ \mathrm{Pa}$, l’estimation par les extrémités est

$$b\simeq\frac{111}{2{,}5\times10^5}\ \mathrm{Pa^{-1}}$$

D’autre part, $\lambda T_0/(2L)$ vaut environ $2{,}0\times10^{-3}\ \mathrm K$. En effectuant la multiplication avant l’arrondi final,

$$\boxed{a\simeq8{,}8\times10^{-7}\ \mathrm{K\,Pa^{-1}}}$$

**Avec un outil numérique.** On tracerait d’abord le nuage de points. Minimiser $\sum_i(N_i-bX_i)^2$ par rapport à $b$ donne

$$b=\frac{\sum_i X_iN_i}{\sum_i X_i^2}$$

Si les abscisses sont prises en bars, le rapport numérique vaut $1085{,}2/24{,}46$, soit environ $44$ franges par bar. La valeur de $a$ en est inchangée à deux chiffres significatifs. On examinerait aussi les écarts $N_i-bX_i$ : une série d’écarts de même signe aux petites pressions invite à tester une ordonnée à l’origine libre. Sans incertitudes instrumentales, on ne peut pas attribuer avec certitude ces écarts à une cause particulière.

### Q5
> [!INDICATION]
> Écrire la deuxième loi de Newton en conservant le signe de la charge. Pour comparer les forces de Lorentz électrique et magnétique, utiliser le rapport des amplitudes des champs d’une onde plane.

> [!INDICATION]
> En régime sinusoïdal forcé, résoudre d’abord pour le déplacement, puis passer à la vitesse avec la convention temporelle du sujet.

#### Solution

Dans le référentiel où le noyau est pris fixe, les forces retenues sont le rappel $-m_e\omega_0^2\vec r$, le frottement $-m_e\Gamma\dot{\vec r}$ et la force électrique $-e\vec E$. Pour une onde plane dans l’air, l’amplitude du champ magnétique est de l’ordre de $nE/c$. Même dans l’orientation qui maximise la force magnétique, le rapport à la force électrique ne dépasse donc pas $nv/c$. Il est petit pour le mouvement non relativiste étudié. On a ainsi

$$\boxed{\ddot{\vec r}+\Gamma\dot{\vec r}+\omega_0^2\vec r=-\frac{e}{m_e}\vec E}$$

Le champ imposé varie comme $e^{i\omega t}$. Chercher la réponse forcée avec le même facteur revient à remplacer la première dérivée par $i\omega$ et la seconde par $-\omega^2$. Posons

$$D(\omega)=\omega_0^2-\omega^2+i\Gamma\omega$$

L’équation du déplacement complexe est $D(\omega)\underline{\vec r}=-(e/m_e)\underline{\vec E}$. En multipliant par $i\omega$,

$$\boxed{\underline{\vec v}=-\frac{e}{m_e}\frac{i\omega}{D(\omega)}\,\underline{\vec E}}$$

> [!METHODE]
> À fréquence nulle, un champ constant décale la position d’équilibre, mais n’entretient pas de vitesse. Le facteur $\omega$ au numérateur de la réponse en vitesse est donc nécessaire.

### Q6
> [!INDICATION]
> Partir de la densité de courant d’une population de porteurs. Que compte exactement $n^\ast$ dans cette partie ?

#### Solution

À l’échelle d’une période optique, les noyaux, beaucoup plus massifs, ont une accélération et un déplacement négligeables par rapport à ceux des électrons actifs. Dans ce modèle, ce sont donc ces électrons qui portent le courant variable.

Pour des porteurs identiques, la densité de courant s’obtient en multipliant leur densité numérique par leur charge et par leur vitesse. Or $n^\ast$ compte des **molécules** ; il y a $2n^\ast$ électrons actifs par unité de volume. D’où

$$\underline{\vec j}=(2n^\ast)(-e)\underline{\vec v}$$

En substituant la vitesse de Q5, les deux facteurs de charge négatifs se multiplient. La conductivité complexe est définie par $\underline{\vec j}=\gamma\underline{\vec E}$ et vaut

$$\boxed{\gamma=\frac{2n^\ast e^2}{m_e}\frac{i\omega}{D(\omega)}}$$

On identifie **$\kappa=2$**. Ce courant est un courant de charges **liées** oscillant autour de leur position d’équilibre, pas un courant permanent de conduction dans le gaz.

### Q7
> [!INDICATION]
> Étudier les limites du module à basse et à haute fréquence. Pour repérer son maximum, réécrire le dénominateur de manière que sa partie réelle soit constante.

> [!INDICATION]
> Utiliser une pulsation réduite. Sur le diagramme de Bode, distinguer la valeur exacte à la résonance de l’intersection des asymptotes.

#### Solution

Posons $C=\kappa n^\ast e^2/m_e$. Diviser numérateur et dénominateur de $\gamma$ par $i\omega$ donne, pour les pulsations positives,

$$|\gamma|=\frac{C}{\sqrt{\Gamma^2+(\omega-\omega_0^2/\omega)^2}}$$

Le terme au carré diverge aux deux extrémités du spectre et s’annule à $\omega_0$. On reconnaît un **passe-bande du second ordre**. Son maximum est

$$\boxed{\gamma_0=\frac{\kappa n^\ast e^2}{m_e\Gamma}}$$

Pour mettre en évidence les paramètres du filtre, posons $y=\omega/\omega_0$. La quantité qui mesure le désaccord à la résonance est $\omega_0(y-1/y)$. Après division de $\gamma$ par $\gamma_0$,

$$\boxed{H=\frac{1}{1+iQ(y-1/y)}}$$

$$\boxed{Q=\frac{\omega_0}{\Gamma}}$$

Le diagramme de gain a pour ordonnée $20\log_{10}|H|$, soit

$$G=-10\log_{10}\!\left[1+Q^2(y-1/y)^2\right]$$

À basse fréquence, $|H|\simeq y/Q$ : la pente est $+20\ \mathrm{dB/décade}$. À haute fréquence, $|H|\simeq1/(Qy)$ : la pente est opposée. Voici l’allure pour $Q=100$, l’abscisse étant logarithmique :

```text
G (dB)
   0 |                    ●
 −20 |                    │
 −40 |                  ╱   ╲
 −60 |          ╱                     ╲
 −80 |╱                                       ╲
     +-----------------------------------------→ log10(ω/ω0)
      −2        −1        0         1         2
```

Les deux droites asymptotiques se coupent à $-20\log_{10}Q$, soit $-40\ \mathrm{dB}$. Mais au centre le désaccord est rigoureusement nul : le gain exact est $0\ \mathrm{dB}$. Pour fixer la largeur du pic, les points à demi-puissance vérifient $|y-1/y|=1/Q$. Les deux solutions positives ont pour différence $1/Q$ ; la largeur en pulsation vaut donc $\omega_0/Q$, ici seulement un centième de $\omega_0$.

### Q8
> [!INDICATION]
> Choisir une seule façon de compter le courant de polarisation : soit explicitement dans Maxwell-Ampère, soit en l’incorporant à la permittivité.

> [!INDICATION]
> Prendre le rotationnel de Maxwell-Faraday. Quel terme de l’identité du double rotationnel disparaît dans le volume neutre ?

#### Solution

Écrivons les équations avec les charges totales et le courant électronique explicite. Dans le volume homogène traversé par l’onde, il n’y a pas de densité de charge résultante. Le milieu est traité comme non magnétique :

$$\begin{aligned}
\nabla\cdot\vec E&=0,\\
\nabla\cdot\vec B&=0,\\
\nabla\times\vec E&=-\partial_t\vec B,\\
\nabla\times\vec B&=\mu_0\vec j+\mu_0\epsilon_0\partial_t\vec E.
\end{aligned}$$

Pour un champ complexe comportant le facteur $e^{i\omega t}$, le dernier membre de Maxwell-Ampère est $\mu_0(\gamma+i\omega\epsilon_0)\underline{\vec E}$. On veut l’écrire $i\omega\mu_0\epsilon_0\epsilon_r\underline{\vec E}$. L’identification donne

$$\begin{aligned}
\epsilon_r&=1+\frac{\gamma}{i\omega\epsilon_0}\\
&=1+\frac{\kappa n^\ast e^2}{m_e\epsilon_0(\omega_0^2-\omega^2+i\Gamma\omega)}.
\end{aligned}$$

Prenons maintenant le rotationnel de Maxwell-Faraday. À gauche, le terme gradient de la divergence est nul ; il reste $-\Delta\underline{\vec E}$. À droite, on obtient l’opposé de la dérivée temporelle de $\nabla\times\underline{\vec B}$. Avec l’expression effective de Maxwell-Ampère, il vient

$$\boxed{\Delta\underline{\vec E}=\mu_0\epsilon_0\epsilon_r(\omega)\,\partial_t^2\underline{\vec E}}$$

> [!PIEGE]
> Cette écriture avec une constante complexe $\epsilon_r(\omega)$ vaut pour **une fréquence donnée**. Elle n’autorise pas à employer la même valeur de $\epsilon_r$ pour toutes les composantes d’une impulsion.

### Q9
> [!INDICATION]
> Il y a deux approximations successives : l’une porte sur le dénominateur de la réponse électronique, l’autre sur la racine carrée donnant l’indice.

#### Solution

Supprimer le frottement élimine $i\Gamma\omega$. À une pulsation très inférieure à la pulsation propre, le rapport $\omega^2/\omega_0^2$ est négligeable devant l’unité. La permittivité devient réelle et vaut

$$\boxed{\epsilon_r\simeq1+\frac{\kappa e^2 n^\ast}{m_e\epsilon_0\omega_0^2}}$$

Pour retrouver le lien avec l’indice, on peut introduire une onde plane de nombre d’onde $k_{\rm onde}$. L’équation de Q8 impose $k_{\rm onde}^2=\epsilon_r\omega^2/c^2$. Or, par définition de la vitesse de phase, $k_{\rm onde}=n\omega/c$. On a donc **$n^2=\epsilon_r$** puisque la perméabilité relative vaut un.

Le petit paramètre du gaz dilué est maintenant $\epsilon_r-1$, et non plus le rapport des pulsations. Comme $\sqrt{1+u}=1+u/2+O(u^2)$ et que $\kappa=2$,

$$\boxed{n\simeq1+\frac{e^2 n^\ast}{m_e\epsilon_0\omega_0^2}}$$

> [!PIEGE]
> Le facteur deux des électrons actifs n’a pas disparu du modèle : il se compense avec le facteur $1/2$ du développement de la racine.

### Q10
> [!INDICATION]
> Utiliser la loi des gaz parfaits écrite avec un nombre de molécules, non avec une quantité de matière. Pour commenter une pulsation propre, la comparer à une pulsation lumineuse et non à une fréquence en hertz.

#### Solution

Pour $N_{\rm moléc}$ molécules dans un volume $V$, la loi des gaz parfaits donne $pV=N_{\rm moléc}k_BT$. Le nombre volumique à introduire dans Q9 est par conséquent

$$n^\ast=\frac{p}{k_BT}$$

Cela ferme la chaîne entre la réponse d’un électron et l’expérience de pression :

$$n-1\simeq\frac{e^2}{m_e\epsilon_0 k_B\omega_0^2}\frac{p}{T}$$

En comparant à Q1 et en résolvant pour la pulsation inconnue,

$$\boxed{a=\frac{e^2}{m_e\epsilon_0 k_B\omega_0^2}}$$

$$\omega_0=\sqrt{\frac{e^2}{a m_e\epsilon_0 k_B}}$$

Avec le $a$ de travail indiqué dans l’énoncé, le radicand est voisin de $2{,}3\times10^{32}\ \mathrm{s^{-2}}$. Ainsi

$$\boxed{\omega_0\simeq1{,}5\times10^{16}\ \mathrm{rad\,s^{-1}}}$$

Cette pulsation correspond à une fréquence $\omega_0/(2\pi)\simeq2{,}4\times10^{15}\ \mathrm{Hz}$, donc à une résonance électronique dans l’ultraviolet. À la longueur d’onde de l’expérience, $\omega=2\pi c/\lambda$ vaut environ $3{,}6\times10^{15}\ \mathrm{rad\,s^{-1}}$. C’est bien le carré du rapport, environ $0{,}057$, qui a été négligé dans le dénominateur : l’approximation est raisonnable pour un ordre de grandeur, sans séparation de plusieurs décades entre les pulsations.

## Partie II — Refroidissement par désaimantation adiabatique

Le champ favorise certaines orientations et l’agitation thermique tend à les rendre équiprobables. Pour calculer leur résultante, il faut distinguer le moment d’un ion, sa **projection moyenne** et l’aimantation par unité de volume. Le symbole $\gamma$ désigne désormais le coefficient de Curie, sans rapport avec la conductivité de la partie I.

### Q11
> [!INDICATION]
> Un couple nul donne une position d’équilibre, mais pas sa stabilité. Examiner ensuite l’effet d’une petite rotation ou la courbure de l’énergie.

#### Solution

Soit $\theta$ l’angle entre $\vec\mu$ et $\vec B$. La norme du couple vaut $\mu B\sin\theta$. Pour des normes non nulles et $0\leq\theta\leq\pi$, il y a donc deux équilibres possibles : les deux vecteurs sont de même sens ou de sens opposés.

L’énergie $E_m=-\mu B\cos\theta$ croît de $-\mu B$ à $+\mu B$ en passant par zéro en $\pi/2$ :

```text
Em
 +μB |                 ╭──●
     |              ╭──╯
   0 |           ╱
     |      ╭───╯
 −μB | ●────╯
     +---------------------→ θ
       0        π/2       π
```

Au voisinage de zéro, un petit écart angulaire augmente l’énergie de $\mu B\theta^2/2$ au premier ordre non nul : le couple est de rappel. Au voisinage de $\pi$, un écart abaisse au contraire l’énergie ; le couple éloigne le moment de l’orientation antiparallèle. **L’équilibre aligné est stable, l’équilibre anti-aligné instable.**

### Q12
> [!INDICATION]
> Le courant est la charge qui franchit un point de l’orbite par période. Orienter la surface avec le mouvement de l’électron pour déterminer ensuite le signe du courant.

#### Solution

Le rayon et la vitesse sont orthogonaux, donc la norme de $\vec r\times m_e\vec v$ est $L=m_e r v$. L’électron parcourt une circonférence en une période $\tau=2\pi r/v$. Le courant a pour **intensité en valeur absolue**

$$|I|=\frac{ev}{2\pi r}$$

Choisissons la normale $\vec u$ dans le sens de $\vec L$. Le sens positif de parcours est alors le sens de déplacement de l’électron ; mais la charge transportée est $-e$, si bien que $I=-|I|$. La multiplication par le vecteur surface donne

$$\begin{aligned}
\vec\mu&=-\frac{ev}{2\pi r}\,\pi r^2\vec u\\
&=-\frac{e}{2m_e}\vec L.
\end{aligned}$$

Le rapport des deux vecteurs est indépendant de $r$ et de $v$. La quantification $L=p\hbar$ entraîne donc celle de la norme $\mu=p\mu_B$. Pour ne pas arrondir deux fois, on peut prendre $\hbar=h/(2\pi)$ et n’arrondir qu’à la fin :

$$\boxed{\mu_B=\frac{e\hbar}{2m_e}\simeq9\times10^{-24}\ \mathrm{J\,T^{-1}}}$$

> [!METHODE]
> Deux contrôles indépendants : le signe négatif vient de la charge, tandis que l’unité $\mathrm{J\,T^{-1}}$ se relit dans l’énergie $-\vec\mu\cdot\vec B$. Elle équivaut à $\mathrm{A\,m^2}$, unité de $IS$.

### Q13
> [!INDICATION]
> Écrire le poids thermique d’un état et vérifier quel signe doit favoriser le moment orienté selon le champ.

#### Solution

À l’équilibre thermique, la probabilité d’un état d’énergie $E_k$ est proportionnelle à $\exp[-E_k/(k_BT)]$. Or une projection positive du moment abaisse l’énergie dans le champ choisi : $E_k=-kg\mu_B B$. Les deux signes négatifs se compensent. En définissant

$$\boxed{x=\frac{g\mu_B B}{k_BT}}$$

on obtient

$$\boxed{P_k=\frac{e^{kx}}{Z}}$$

Le facteur commun $Z$ rend la somme des probabilités égale à un. Le paramètre $x$ compare l’écart énergétique entre deux projections successives à l’énergie thermique : un faible $x$ signifie que le champ distingue peu ces états.

### Q14
> [!INDICATION]
> Décaler l’indice pour que le premier terme soit de rang zéro. Compter les termes avant d’appliquer la formule de la somme géométrique.

> [!INDICATION]
> Pour faire apparaître un sinus hyperbolique dans une différence d’exponentielles, factoriser l’exponentielle de l’argument moyen.

#### Solution

La normalisation donne $Z=\sum_{k\in\mathcal M}e^{kx}$. De $-m$ à $m$ par pas d’une unité, il y a $2m+1$ termes. Pour un demi-entier aussi, $j=k+m$ prend toutes les **valeurs entières** de $0$ à $2m$. Si $x\ne0$,

$$\begin{aligned}
Z&=e^{-mx}\sum_{j=0}^{2m}(e^x)^j\\
&=e^{-mx}\frac{e^{(2m+1)x}-1}{e^x-1}.
\end{aligned}$$

L’identité $e^u-1=2e^{u/2}\sinh(u/2)$ s’applique au numérateur et au dénominateur. Les facteurs exponentiels se compensent avec $e^{-mx}$, d’où

$$\boxed{Z=\frac{\sinh[(m+\tfrac12)x]}{\sinh(x/2)}}$$

Si $x=0$, il est plus simple de revenir à la définition : chaque terme vaut un, donc $Z(0)=2m+1$. C’est aussi la limite du quotient, car $\sinh t\sim t$ à l’origine.

### Q15
> [!INDICATION]
> Comparer le numérateur de la moyenne de $k$ à la dérivée de $Z$. Pour passer à l’aimantation, se demander si la grandeur obtenue concerne un ion ou une unité de volume.

#### Solution

Dans l’état $k$, la projection d’un moment est $kg\mu_B$. Sa moyenne est une somme pondérée, pas le produit de la projection maximale par un nombre d’ions :

$$\begin{aligned}
\langle\mu_z\rangle&=g\mu_B\sum_k kP_k\\
&=g\mu_B\frac{\sum_k k e^{kx}}{Z}\\
&=g\mu_B\frac{d\ln Z}{dx}.
\end{aligned}$$

La symétrie de rotation autour de $Oz$ exclut une projection moyenne transverse. Pour obtenir $M$ selon $Oz$, on multiplie donc cette dernière expression par $n^\ast$, qui désigne ici le nombre d’ions par unité de volume.

Dériver le logarithme du quotient de Q14 revient à faire la différence des dérivées logarithmiques des deux sinus hyperboliques. Comme $(\ln\sinh t)'=\coth t$ pour $t>0$, il vient

$$\boxed{M=M_\infty\left[\left(m+\tfrac12\right)\coth\!\left((m+\tfrac12)x\right)-\tfrac12\coth(x/2)\right]}$$

Le facteur dimensionné dans l’écriture demandée est

$$\boxed{M_\infty=n^\ast g\mu_B}$$

> [!PIEGE]
> Le nom $M_\infty$ suggère une valeur à saturation. Vérifier la normalisation du sujet : quand chaque ion prend la projection maximale, il apporte **$m$ fois** $g\mu_B$.

### Q16
> [!INDICATION]
> Inverser le développement de $\tanh t$ donné en annexe. Garder le terme suivant le terme dominant : les deux contributions de la formule de Brillouin doivent être combinées avant de passer à la limite.

#### Solution

Écrivons $\tanh t=t(1-t^2/3+O(t^4))$. En inversant ce développement,

$$\coth t=\frac1t+\frac{t}{3}+O(t^3)$$

Pour suivre les facteurs numériques, posons $A=m+1/2$ et $b=1/2$. Le développement de $A\coth(Ax)$ commence par $1/x+A^2x/3$ ; celui de $b\coth(bx)$ par $1/x+b^2x/3$. La divergence apparente disparaît dans la différence. On obtient

$$\frac{M}{M_\infty}=\frac{A^2-b^2}{3}x+O(x^3)$$

La différence de carrés vaut $m(m+1)$. Enfin, le préfacteur $M_\infty$ contient déjà un facteur $g\mu_B$, et $x$ en apporte un second. D’où $M\simeq\gamma B/T$ avec

$$\boxed{\gamma=\frac{n^\ast(g\mu_B)^2m(m+1)}{3k_B}}$$

> [!METHODE]
> Le coefficient est positif : c’est une réponse paramagnétique. À champ donné, augmenter la température réduit l’aimantation, ce qui vérifie le sens physique du développement.

### Q17
> [!INDICATION]
> Étudier les populations, plutôt que la différence de deux fonctions presque singulières. Quels états comptent à température très élevée ? À très fort champ positif ?

> [!INDICATION]
> Pour le contrôle numérique, distinguer concentration molaire et nombre d’ions par unité de volume. Pour tracer la courbe, exploiter les quatre poids explicites du cas $m=3/2$.

#### Solution

À $x=0$, tous les états ont le même poids. Les projections opposées se compensent deux à deux, donc $f(0)=0$. Pour $x$ grand et positif, le rapport du poids d’un état $k<m$ à celui de $m$ vaut $e^{-(m-k)x}$ et tend vers zéro. Tous les ions tendent ainsi vers leur plus grande projection possible. L’aimantation ne peut plus croître au-delà : **$f(+\infty)=m=3/2$** au sens de la limite.

On peut tracer la courbe sans soustraction de grandes quantités. Pour les quatre projections $-3/2,-1/2,1/2,3/2$,

$$\begin{aligned}
Z&=2\cosh(3x/2)+2\cosh(x/2)\\
 &=4\cosh x\,\cosh(x/2).
\end{aligned}$$

En dérivant $\ln Z$, on trouve $f(x)=\tanh x+\tfrac12\tanh(x/2)$. Les deux termes croissent avec une pente qui décroît sur $x\geq0$. La tangente initiale a pour pente $1+1/4=5/4$, conformément à Q16.

```text
 f
3/2 | · · · · · · · · · · · · · ·  asymptote
    |               _____________
    |          ____/
    |       __/
    |    __/
    |  _/
  0 |●/
    +----------------------------→ x
```

Pour la susceptibilité à température ambiante, on utilise la pente de faible champ, pas le plateau. Avec la définition du sujet,

$$\chi=\frac{\mu_0 n^\ast(g\mu_B)^2m(m+1)}{3k_BT}$$

Le millier de moles par mètre cube représente environ $10^3N_A$, soit $6{,}0\times10^{26}$ ions par mètre cube. Le facteur $g^2m(m+1)/3$ vaut $5$. À $300\ \mathrm K$, avec $\mu_B=eh/(4\pi m_e)$ non arrondi avant la fin,

$$\boxed{\chi\simeq7{,}9\times10^{-5}}$$

La susceptibilité est sans dimension. L’accord avec $1{,}0\times10^{-4}$ est celui demandé : un ordre de grandeur, la concentration n’étant elle-même qu’approchée.

### Q18
> [!INDICATION]
> Dans une différentielle d’énergie, identifier le travail reçu. Puis différencier tout le produit $BM$ : lequel de ses deux termes est déjà présent dans $du$ ?

> [!INDICATION]
> Distinguer une relation admise à champ fixé d’une relation supposée vraie pour toute transformation. Cette distinction va compter pour le contrôle de cohérence.

#### Solution

Lorsqu’un gaz est comprimé de manière réversible, son volume diminue et il reçoit du travail. L’analogue de $B\,dM$ dans la différentielle de l’énergie totale du gaz est donc **$-p\,dV$** (ou $-p\,dv$ pour l’énergie massique, $v$ étant le volume massique).

Pour le sel, toutes les grandeurs énergétiques sont volumiques. Le changement de fonction d’état échange le terme en $dM$ contre un terme en $dB$ :

$$\begin{aligned}
dh&=du-B\,dM-M\,dB\\
  &=T\,ds-M\,dB.
\end{aligned}$$

Appliquons d’abord la consigne du sujet telle qu’elle est écrite : $dh=c_B\,dT$, même lorsque $B$ varie. Il faut ajouter $M\,dB$ aux deux membres pour isoler $T\,ds$, puis remplacer $M$ par $\gamma B/T$. Cela donne

$$\boxed{ds=\frac{c_B}{T}\,dT+\frac{\gamma B}{T^2}\,dB\qquad\text{(calcul prescrit)}}$$

**Point à vérifier.** À $B$ fixé, la relation $dh=c_B\,dT$ définit bien une capacité. En revanche, en faire une différentielle totale sans terme en $dB$ impose que $h$ ne dépende que de $T$, donc que $c_B$ aussi ne dépende que de $T$. Il faut conserver cette observation pour tester le résultat de Q19.

### Q19
> [!INDICATION]
> Identifier dans $ds$ les deux dérivées partielles de $s(T,B)$ et croiser leurs dérivations. La condition à $B=0$ fixe la fonction d’intégration.

> [!INDICATION]
> Pour contrôler le modèle indépendamment, partir de la différentielle exacte de $h-Ts$ : ses deux coefficients sont des grandeurs connues ou accessibles par la loi de Curie.

#### Solution

**1. Calcul suivant la prescription de Q18.** Le coefficient de $dT$ dans $ds$ est $(\partial s/\partial T)_B$, celui de $dB$ est $(\partial s/\partial B)_T$. En dérivant le premier par rapport à $B$ et le second par rapport à $T$, le théorème de Schwarz impose

$$\frac{1}{T}\left(\frac{\partial c_B}{\partial B}\right)_T=-\frac{2\gamma B}{T^3}$$

Ainsi **$\eta=2$** dans le calcul demandé. L’intégration se fait à **température fixée** ; on ajoute donc la variation calculée entre $0$ et $B$ à la valeur $c_B(T,0)=\alpha/T^2$ :

$$\boxed{c_B(T,B)=\frac{\alpha-\gamma B^2}{T^2}\qquad\text{(résultat formel)}}$$

La difficulté n’est pas un signe perdu dans la dérivation. Si $h=h(T)$, alors $c_B=h'(T)$ et sa dérivée en $B$ est nulle, contrairement à ce que l’on vient d’obtenir pour $\gamma B\ne0$. Il n’existe pas de fonction d’état $h$ ayant toutes les propriétés demandées. En outre, pour $\alpha=0$, le résultat formel est négatif au lieu de décrire la capacité d’un sel paramagnétique stable.

**2. Correction thermodynamique.** Conservons l’identité de départ, la loi de Curie et la définition usuelle $c_B=(\partial h/\partial T)_B$. Retirons uniquement l’affirmation que $h$ est indépendant de $B$. La fonction $\phi=h-Ts$ a pour différentielle

$$d\phi=-s\,dT-M\,dB$$

L’égalité des dérivées croisées de $\phi$ donne une relation entre deux grandeurs mesurables :

$$\left(\frac{\partial s}{\partial B}\right)_T
=\left(\frac{\partial M}{\partial T}\right)_B
=-\frac{\gamma B}{T^2}$$

Le signe négatif exprime bien qu’à température fixée, le champ ordonne les moments et réduit l’entropie. À champ fixé, $dh=T\,ds$, si bien que le coefficient de $dT$ dans $ds$ reste $c_B/T$. On a maintenant

$$ds=\frac{c_B}{T}\,dT-\frac{\gamma B}{T^2}\,dB$$

En croisant cette fois les dérivées de **$s$**, on trouve $(\partial c_B/\partial B)_T=+2\gamma B/T^2$, soit $\eta=-2$ avec le signe moins imprimé dans la question. L’intégration donne

$$\boxed{c_B(T,B)=\frac{\alpha+\gamma B^2}{T^2}\qquad\text{(version cohérente)}}$$

> [!METHODE]
> Pour localiser l’hypothèse fautive, reconstituer $dh=T\,ds-M\,dB$ avec cette dernière expression de $ds$. On trouve $dh=c_B\,dT-2M\,dB$ : c’est précisément le terme en $dB$ qui manquait. La définition de la capacité **à champ fixé**, elle, n’a pas à être modifiée.

### Q20
> [!INDICATION]
> Quelle grandeur se conserve si la transformation est à la fois adiabatique et réversible ? Introduire dans sa différentielle la capacité obtenue en Q19.

> [!INDICATION]
> Chercher une différentielle totale faisant intervenir $T^{-2}$. Dans le cas simplifié, vérifier le résultat en revenant au paramètre qui gouverne les populations de Boltzmann.

#### Solution

L’isolation supprime l’échange de chaleur ; la réversibilité supprime la création d’entropie. L’entropie du sel est donc constante. Ce n’est pas une transformation isotherme.

**Calcul formel demandé.** Avec les signes de la prescription du sujet, on reconnaît

$$\begin{aligned}
ds&=\frac{\alpha-\gamma B^2}{T^3}\,dT+\frac{\gamma B}{T^2}\,dB\\
  &=-\frac12\,d\!\left(\frac{\alpha-\gamma B^2}{T^2}\right).
\end{aligned}$$

La quantité entre parenthèses a la même valeur aux deux extrémités de l’adiabatique. En prenant la racine positive pour une température absolue, sur un trajet où le rapport est défini et positif,

$$\boxed{T_f=T_i\sqrt{\frac{\alpha-\gamma B_f^2}{\alpha-\gamma B_i^2}}\qquad\text{(calcul prescrit)}}$$

**Version thermodynamiquement cohérente.** Avec la différentielle corrigée de Q19, $ds$ est cette fois $-\tfrac12\,d[(\alpha+\gamma B^2)/T^2]$. Le même raisonnement donne

$$\boxed{T_f=T_i\sqrt{\frac{\alpha+\gamma B_f^2}{\alpha+\gamma B_i^2}}\qquad\text{(version cohérente)}}$$

**Application numérique commune.** Pour $\alpha=0$, le signe devant $\gamma$ s’élimine dans le rapport. Puisque les deux champs sont positifs, il reste $T_f/T_i=B_f/B_i$. Le champ est divisé par dix ; il en va de même pour la température :

$$\boxed{T_f=350\ \mathrm{mK}\times\frac{2{,}0\ \mathrm{mT}}{20\ \mathrm{mT}}=35\ \mathrm{mK}}$$

> [!METHODE]
> Dans le modèle purement magnétique, les populations dépendent de $B/T$. Diminuer le champ réduit les écarts d’énergie ; diminuer la température dans la même proportion conserve leurs poids de Boltzmann, donc l’entropie des ions. Cela explique le refroidissement sans l’attribuer à une fuite de chaleur.

## Bilan

- **Mesurer une faible variation d’indice.** Le plan focal sélectionne une direction ; la frange centrale sélectionne l’incidence normale. On peut alors convertir le nombre de périodes observées en chemin optique, puis en pente par rapport à la pression.
- **Passer du microscopique au macroscopique.** En optique, il faut multiplier la vitesse par la charge et par le **nombre de porteurs**. En magnétisme, il faut prendre la moyenne d’une **projection**, puis la multiplier par le nombre d’ions. Ces deux comptages déterminent les facteurs numériques.
- **Contrôler les limites.** Vitesse électronique nulle en régime statique, indice proche de un pour un gaz dilué, aimantation nulle sans champ et bornée à fort champ : ces tests permettent de retrouver un facteur ou de repérer un signe erroné.
- **Respecter les variables fixées.** Une capacité est une dérivée partielle ; elle ne détermine pas à elle seule toute la différentielle de l’enthalpie. Ici, ce contrôle est indispensable pour la formule générale de $T_f$, bien que la température de **$35\ \mathrm{mK}$** pour $\alpha=0$ soit la même dans les deux calculs.
