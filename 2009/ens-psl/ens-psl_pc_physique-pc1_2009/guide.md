# ENS-PSL PC — Physique PC1 2009 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

L’épreuve dure six heures, avec calculatrice. Les trois parties sont largement indépendantes et la première contient deux exercices distincts.

- **Q1 à Q18.** La statique des fluides fait apparaître le facteur de Boltzmann. Un modèle ferromagnétique illustre ensuite l’entropie de Boltzmann, l’énergie libre et la stabilité d’un équilibre.
- **Q19 à Q52.** On construit l’équation du son, puis on exploite les conditions au bord d’une sphère. Les résonances électromagnétiques donnent accès à son rayon. Le modèle du piston permet enfin de calculer le décalage dû à l’élasticité de la paroi.
- **Q53 à Q70.** La théorie cinétique et le facteur de Boltzmann donnent une vitesse thermique. Sa projection selon un faisceau élargit une raie par effet Doppler. La loi de Beer-Lambert permet de mesurer cet élargissement sur un graphe de transmission.

Les questions Q1 à Q9, Q19 à Q26 et Q53 à Q60 offrent trois entrées accessibles. Les calculs du double rotationnel et de la correction élastique demandent plus de place. Si l’un de ces calculs bloque, reprendre les relations données par l’énoncé pour traiter les questions qui suivent. Garder du temps pour distinguer les pulsations des fréquences et vérifier les conversions de volume et d’unités spectrales.

## Partie 1 — Deux illustrations des principes de Boltzmann

### 1.1 — Le facteur de Boltzmann

**Rappel de cours.** Dans un fluide immobile, la force volumique de pression est $-\nabla P$. Sur une tranche, elle provient de la différence entre les forces exercées sur les deux faces. Pour relier la description molaire à la description moléculaire, $RT$ est une énergie par mole et $k_{\mathrm B}T$ une énergie par molécule.

### Q1

> [!INDICATION]
> Isoler une tranche de fluide entre deux altitudes voisines. Orienter l’axe vertical vers le haut et distinguer les forces exercées sur les deux faces.

#### Solution

Isolons une tranche horizontale de section $S$ et d’épaisseur $\mathrm dz$. La résultante des forces pressantes a pour composante verticale $S[P(z)-P(z+\mathrm dz)]$. Le poids a pour composante $-\rho(z)g S\,\mathrm dz$. Leur somme s’annule à l’équilibre. À la limite,

$$
\boxed{\frac{\mathrm dP}{\mathrm dz}=-\rho(z)g}
$$

### Q2

> [!INDICATION]
> Appliquer la loi des gaz parfaits à un petit volume pris à l’altitude $z$. Exprimer la quantité de matière à partir de sa masse.

#### Solution

La quantité de matière par unité de volume vaut $\rho(z)/M$. La loi des gaz parfaits donne

$$
\boxed{P(z)=\frac{\rho(z)RT(z)}{M}}
$$

### Q3

> [!INDICATION]
> Éliminer la masse volumique entre l’équilibre mécanique et l’équation d’état. Utiliser la donnée en $z=0$ pour fixer la constante d’intégration.

#### Solution

Avec $T$ uniforme, l’équilibre hydrostatique donne

$$
\frac{\mathrm dP}{P}=-\frac{Mg}{RT}\,\mathrm dz
$$

En intégrant entre l’altitude nulle et $z$, on trouve

$$
\boxed{P(z)=P_0\exp\!\left(-\frac{Mgz}{RT}\right)}
$$

> [!METHODE]
> Intégrer la différentielle de $\ln P$ entre deux altitudes donne directement le rapport des pressions. La constante d’intégration est alors fixée par le niveau de référence.

### Q4

> [!INDICATION]
> Passer de la pression au nombre de molécules par unité de volume.

> [!INDICATION]
> Pour interpréter l’exponentielle, convertir les énergies qui apparaissent par mole en énergies par molécule.

#### Solution

L’équation d’état à l’échelle moléculaire donne $n(z)=P(z)/(k_{\mathrm B}T)$. La masse d’une molécule est $m_1=M/\mathcal N_{\mathrm A}$. Son énergie potentielle de pesanteur, prise nulle à l’origine, vaut $E_p(z)=m_1gz$. Comme $R=k_{\mathrm B}\mathcal N_{\mathrm A}$,

$$
\boxed{n(z)=n_0\exp\!\left(-\frac{E_p(z)}{k_{\mathrm B}T}\right)}
$$

La densité de référence est $n_0=P_0/(k_{\mathrm B}T)$.

### Q5

> [!INDICATION]
> Chercher la distance verticale sur laquelle l’argument de l’exponentielle varie d’une unité. Convertir la température et la masse molaire avant le calcul.

#### Solution

La pression et la densité sont divisées par $\mathrm e$ sur une hauteur $H$ telle que $MgH=RT$. Pour l’air à $293{,}15\,\mathrm K$,

$$
H=\frac{RT}{Mg}
$$

$$
\boxed{H\simeq 8{,}6\,\mathrm{km}}
$$

### Q6

> [!INDICATION]
> Examiner séparément l’équilibre mécanique, l’équation d’état, le champ de pesanteur et la température. Se demander quelles hypothèses restent valables sur plusieurs kilomètres.

#### Solution

L’équilibre hydrostatique et l’approximation du gaz parfait rendent compte de la décroissance de la pression et de son échelle kilométrique. On peut prendre $g$ constant à des altitudes faibles devant le rayon terrestre. La température varie sensiblement avec l’altitude, en particulier dans la troposphère. Le profil exponentiel isotherme est donc **une première approximation**, dont la précision se dégrade quand la température s’écarte de la valeur retenue. À très haute altitude, la variation de $g$ et les changements de composition comptent aussi.

> [!METHODE]
> Si seule l’hypothèse d’isothermie est relâchée, on remplace $z/T$ dans l’exposant par $\int_0^z \mathrm d\zeta/T(\zeta)$. Dans une couche où l’air refroidit vers le haut, sa pression décroît plus vite que dans la couche maintenue à la température de base.

### 1.2 — L’interprétation microscopique de l’entropie

**Rappel de cours.** Une configuration microscopique fixe chaque variable $\sigma_i$. Une valeur macroscopique d’aimantation regroupe plusieurs configurations. L’énergie libre $F=U-TS$ donne un poids à leur nombre par l’intermédiaire de l’entropie. Pour étudier les extrema d’une fonction paire, la demi-droite positive suffit. Aux bords, les extrema se caractérisent par leurs variations unilatérales.

### Q7

> [!INDICATION]
> Commencer par dénombrer les choix indépendants. Pour l’énergie, chercher une façon de factoriser la double somme.

> [!INDICATION]
> Comparer la valeur absolue de la somme des variables à la somme de leurs valeurs absolues.

#### Solution

Les $N$ variables binaires donnent **$2^N$ microétats**. On factorise la double somme.

$$
E(C)=-\frac{J}{2N}\left(\sum_{i=1}^N \sigma_i\right)^2
$$

Le carré atteint $N^2$ uniquement quand toutes les variables ont le même signe. Les deux états de minimum sont donc **l’état tout $+1$ et l’état tout $-1$**, d’énergie $-JN/2$.

### Q8

> [!INDICATION]
> Paramétrer une configuration par son nombre de variables positives. Réutiliser la factorisation de l’énergie.

#### Solution

Notons $j$ le nombre de variables positives. On retranche le nombre de variables négatives à $j$, puis on divise par $N$. Les aimantations permises sont

$$
\boxed{m_j=-1+\frac{2j}{N}}
$$

L’entier $j$ varie de $0$ à $N$. La factorisation de Q7 donne

$$
\boxed{E(C)=-\frac{JN}{2}\,m(C)^2}
$$

### Q9

> [!INDICATION]
> À $m$ fixé, identifier ce qui reste à choisir. Se demander si l’ordre dans lequel on sélectionne les sites crée de nouveaux états.

#### Solution

À aimantation permise $m$ fixée, le nombre de variables positives est $N_+=N(1+m)/2$. Un microétat est déterminé par le choix de leurs positions parmi les $N$ positions.

$$
\boxed{\Omega_m^N=\binom{N}{N_+}}
$$

> [!PIEGE]
> On compte des configurations de sites. Un même ensemble de sites choisis donne le même microétat quel que soit l’ordre suivi pour construire cet ensemble.

### Q10

> [!INDICATION]
> Prendre le logarithme du quotient de factorielles et écrire chaque effectif comme une fraction de $N$.

> [!INDICATION]
> Garder un reste assez petit après la compensation des termes dominants. Vérifier aussi les deux aimantations où un effectif est nul.

#### Solution

Posons $p_+=(1+m)/2$ et $p_-=(1-m)/2$. Si $|m|<1$, les deux effectifs $Np_+$ et $Np_-$ tendent vers l’infini.

Pour le quotient de factorielles, on conserve la précision $\ln(X!)=X\ln X-X+O(\ln X)$, que donne aussi l’encadrement de la somme des logarithmes par l’intégrale de $\ln x$. Les termes en $N\ln N$ et en $N$ se compensent entre le numérateur et les deux facteurs du dénominateur.

$$
\boxed{\lim_{N\to\infty}\frac{\ln\Omega_m^N}{N}=-p_+\ln p_+-p_-\ln p_-}
$$

La limite est prise le long d’aimantations admissibles tendant vers $m$. Pour $m=\pm1$, il n’y a qu’un microétat pour chacun des deux signes. On obtient bien zéro en prolongeant $x\ln x$ par continuité en zéro.

L’estimation du logarithme s’obtient en comparant la somme à une intégrale de la fonction croissante $\ln x$. Pour $X$ entier positif, le terme qu’on ajoute à la borne inférieure pour obtenir une borne supérieure est $\ln X$. L’intégrale vaut

$$
\int_1^X\ln x\,\mathrm dx=X\ln X-X+1
$$

Le quotient par $N$ absorbe donc l’erreur restante. En particulier, la compensation du terme $N\ln N$ est exacte puisque les deux effectifs totalisent $N$.

### Q11

> [!INDICATION]
> Appliquer la relation de Boltzmann aux seuls états compatibles avec la contrainte sur $m$. Puis former l’énergie libre et ramener chaque contribution à un degré de liberté.

#### Solution

À $m$ imposée, les microétats de cette classe ont tous la même énergie. L’énergie libre contrainte est

$$
F^*(N,T;m)=-\frac{JN}{2}\,m^2-Tk_{\mathrm B}\ln\Omega_m^N
$$

En divisant par $N$ et en passant à la limite,

$$
\boxed{f^*(T;m)=e(m)-Ts(m)}
$$

$$
e(m)=-\frac{J}{2}m^2
$$

$$
s(m)=-k_{\mathrm B}\left[\frac{1+m}{2}\ln\!\left(\frac{1+m}{2}\right)+\frac{1-m}{2}\ln\!\left(\frac{1-m}{2}\right)\right]
$$

### Q12

> [!INDICATION]
> Identifier le critère de stabilité thermodynamique pour un système en contact avec un thermostat. Quelle variable interne le système peut-il ajuster ici ?

#### Solution

À température fixée, la valeur d’équilibre **minimise globalement $f^*(T;m)$ sur $[-1,1]$**. Un minimum intérieur vérifie $\partial_m f^*=0$. Le signe de la dérivée de part et d’autre d’un point stationnaire permet d’écarter les maxima.

> [!PIEGE]
> La stationnarité fournit aussi les maxima. Comparer les valeurs des minima et tenir compte des bords dès que la variable est soumise à une contrainte d’intervalle.

### Q13

> [!INDICATION]
> Exploiter la symétrie des deux fonctions, puis calculer leurs pentes.

> [!INDICATION]
> Traiter à part les valeurs aux bornes et les limites des pentes quand on atteint les bornes depuis l’intérieur.

#### Solution

La contribution énergétique est une parabole concave et paire. À température positive, la contribution entropique est paire et strictement convexe à l’intérieur de l’intervalle. Les pentes y sont

$$
e'(m)=-Jm
$$

$$
(-Ts)'(m)=\frac{k_{\mathrm B}T}{2}\ln\!\left(\frac{1+m}{1-m}\right)
$$

Les pentes aux bornes sont leurs limites prises depuis l’intérieur de l’intervalle.

```text
e(m)
   0 ┤               ●
     │          ╭────┴────╮
     │       ╭──╯    │    ╰──╮
     │    ╭──╯       │       ╰──╮
−J/2 ┤    ●          │          ●
     └────┴──────────┴──────────┴─→ m
         −1          0          1
pente    +J          0         −J
```

```text
−Ts(m)
          0 ┤   ●          │          ●
            │   ╰╮         │         ╭╯
            │    ╰──╮      │      ╭──╯
            │       ╰────╮ │ ╭────╯
 −kBT ln(2) ┤            ╰─●─╯
            └───┴──────────┴──────────┴─→ m
               −1          0          1
pente          −∞          0         +∞
```

> [!METHODE]
> Pour les dérivées de l’entropie, les deux fractions de sites ont des variations opposées. Les termes constants issus de la dérivée de $x\ln x$ se compensent. Il reste la différence des deux logarithmes.

### Q14

> [!INDICATION]
> Dans chaque graphe, repérer l’aimantation qui abaisse le plus la contribution correspondante. Comparer ensuite les échelles d’énergie impliquées.

#### Solution

L’énergie est minimale pour **$m=\pm1$**. À température positive, la contribution entropique est minimale pour **$m=0$**. Les variations maximales des deux contributions valent $J/2$ et $k_{\mathrm B}T\ln 2$.

L’énergie domine à $k_{\mathrm B}T\ll J$, avec des minima proches de $\pm1$. L’entropie domine à $k_{\mathrm B}T\gg J$, avec un minimum en $0$.

### Q15

> [!INDICATION]
> Partir de la symétrie et du point stationnaire qu’elle impose. Déterminer comment la stabilité de ce point dépend de la température.

> [!INDICATION]
> Étudier la courbure sur la moitié positive du domaine, puis la limite de la pente près du bord pour compter les extrema.

#### Solution

La fonction $f^*$ est paire. Dans l’intervalle ouvert, sa courbure vaut

$$
\partial_m^2 f^*(T;m)=-J+\frac{k_{\mathrm B}T}{1-m^2}
$$

Pour $T>T_c$, cette courbure est positive sur tout l’intervalle. L’unique extremum intérieur est **le minimum en $m=0$**.

Pour $0<T<T_c$, la courbure est d’abord négative et change une seule fois de signe sur $(0,1)$. La pente part de zéro et finit par tendre vers $+\infty$ en $1$. Elle s’annule exactement une fois sur la moitié positive, en $m_*$, et par symétrie en $-m_*$.

On a donc **un maximum local en $0$ et deux minima de même énergie libre en $\pm m_*$**. Dans les deux régimes, les bornes $\pm1$ sont des maxima unilatéraux.

| Température | Allure de $f^*$ quand $m$ va de $-1$ à $1$ |
| --- | --- |
| $T>T_c$ | Descente jusqu’à $0$, puis remontée symétrique. |
| $0<T<T_c$ | Descente jusqu’à $-m_*$, remontée jusqu’à $0$, descente jusqu’à $m_*$, puis remontée. |

```text
f*                    f*
│ ●             ●     │ ●             ●
│  ╲           ╱      │  ╲    ╭╮     ╱
│   ╰────●────╯       │   ╰●──╯╰──●─╯
└──┴─────┴─────┴─→ m  └──┴──┴──┴──┴──┴─→ m
  −1     0     1        −1 −m* 0  m* 1
       T > Tc               0 < T < Tc
```

> [!METHODE]
> Lorsque la dérivée seconde change une seule fois de signe sur une moitié du domaine, on suit d’abord les variations de la pente, puis celles de la fonction. Cela permet de distinguer un point de courbure nulle d’un minimum.

### Q16

> [!INDICATION]
> Chercher la valeur du paramètre pour laquelle le terme quadratique du développement de $f^*$ autour de $m=0$ s’annule.

#### Solution

Le changement d’allure se produit lorsque la courbure en zéro s’annule.

$$
\partial_m^2 f^*(T;0)=k_{\mathrm B}T-J
$$

$$
\boxed{T_c=\frac{J}{k_{\mathrm B}}}
$$

Au voisinage de zéro, l’intégration du développement de la courbure donne

$$
f^*(T;m)-f^*(T;0)=\frac{k_{\mathrm B}T-J}{2}m^2+\frac{k_{\mathrm B}T}{12}m^4+O(m^6)
$$

Le terme d’ordre quatre est positif à $T_c$. Le minimum critique est donc plus plat que le minimum quadratique du régime $T>T_c$.

### Q17

> [!INDICATION]
> Écrire la condition de stationnarité pour un minimum intérieur.

> [!INDICATION]
> Réunir les deux logarithmes en un seul, puis exponentier pour isoler $m$.

#### Solution

Pour $0<T<T_c$, les minima sont intérieurs. La condition de stationnarité s’écrit

$$
Jm=\frac{k_{\mathrm B}T}{2}\ln\!\left(\frac{1+m}{1-m}\right)
$$

En exponentiant et en isolant $m$, on obtient

$$
\boxed{m=\tanh\!\left(\frac{Jm}{k_{\mathrm B}T}\right)}
$$

Les deux solutions non nulles sont les minima. La solution nulle est le maximum central dans ce régime.

### Q18

> [!INDICATION]
> Comparer ce que prévoit le modèle sans champ de part et d’autre de $T_c$.

> [!INDICATION]
> Raisonner ensuite sur le rôle d’un champ non uniforme, puis identifier les degrés de liberté du clou absents du modèle.

#### Solution

Sous la température de Curie, le modèle admet une aimantation spontanée. Dans le fer, le champ de l’aimant favorise les domaines aimantés dans son sens. Son gradient attire le clou vers la zone de champ plus intense. Au-dessus de $T_c$, l’agitation thermique détruit l’ordre ferromagnétique spontané. Le fer reste paramagnétique et une attraction induite faible peut subsister.

Le modèle à variables binaires à interaction uniforme décrit la disparition de l’ordre spontané. Il faudrait prendre en compte les interactions entre voisins, les domaines magnétiques et le champ non uniforme de l’aimant pour calculer la force sur le clou.

Pour rendre compte de l’aimantation induite au-dessus de $T_c$, on peut ajouter au modèle un terme d’énergie par degré de liberté $-hm$, où $h$ est proportionnel à la composante du champ suivant la direction des variables binaires. Pour un champ suffisamment faible et $T>T_c$, le bilan entre le terme quadratique de $f^*$ et le terme linéaire donne

$$
m\simeq\frac{h}{k_{\mathrm B}T-J}
$$

L’aimantation induite garde donc le signe du champ, même lorsqu’il n’existe plus d’aimantation spontanée.

## Partie 2 — Mesure acoustique de $R$

### 2.1 — Vitesse des ondes sonores dans un gaz parfait

**Rappel de cours.** L’acoustique linéaire développe les équations de la mécanique des fluides autour d’un état au repos. La masse volumique et la pression varient ensemble. La relation thermodynamique se choisit d’après la transformation suivie par une particule de fluide. Une évolution adiabatique et réversible conserve son entropie.

### Q19

> [!INDICATION]
> Reprendre l’équilibre hydrostatique sur la longueur verticale du dispositif. Comparer la variation de pression qui en résulte à la pression de repos.

#### Solution

Sur une longueur verticale $L$, l’équilibre hydrostatique donne une variation relative de pression d’ordre $\rho_0gL/P_0$. Pour un gaz parfait à température à peu près uniforme, c’est le rapport $L/H$, avec $H=RT/(Mg)$. La hauteur caractéristique est de plusieurs kilomètres pour un gaz comme l’air ou l’argon aux températures considérées. À l’échelle du mètre, la variation est de l’ordre de $10^{-4}$.

On peut prendre **$P_0$ et $\rho_0$ uniformes** dans le modèle acoustique. Après soustraction de l’équilibre hydrostatique, la pesanteur sur la perturbation, $\rho_1g$, est également petite devant le gradient de $P_1$ à l’échelle de l’onde, dans le rapport d’ordre $gL/c_a^2$.

### Q20

> [!INDICATION]
> Partir de la dynamique locale d’un fluide. Identifier les termes omis par les hypothèses physiques, puis compter les puissances de l’amplitude de la perturbation.

#### Solution

On néglige la viscosité et la pesanteur dans l’équation d’Euler. Le gaz est au repos en l’absence d’onde. On suppose $\vec v$, $P_1$ et $\rho_1$ petits et on ne garde que l’ordre linéaire. L’accélération convective $(\vec v\cdot\nabla)\vec v$ et le produit $\rho_1\partial_t\vec v$ sont du second ordre. La pression $P_0$ est uniforme.

$$
\boxed{\rho_0\,\partial_t\vec v=-\nabla P_1}
$$

> [!METHODE]
> Utiliser le temps de propagation sur la longueur considérée pour estimer les dérivées. À l’échelle d’une onde sonore, le rapport de l’accélération convective à l’accélération locale est de l’ordre de $|\vec v|/c_a$.

### Q21

> [!INDICATION]
> Utiliser la forme conservative avec le flux de masse pour écrire le bilan exact. Développer ensuite la masse volumique autour de l’état de repos.

#### Solution

L’équation locale de conservation de la masse s’écrit

$$
\partial_t(\rho_0+\rho_1)+\operatorname{div}\big[(\rho_0+\rho_1)\vec v\big]=0
$$

La masse volumique au repos est constante et le produit $\rho_1\vec v$ est du second ordre. Il reste

$$
\boxed{\partial_t\rho_1=-\rho_0\operatorname{div}\vec v}
$$

> [!PIEGE]
> Un son met en jeu un fluide compressible. Le terme $\operatorname{div}\vec v$ est précisément celui qui décrit la compression et la dilatation du gaz.

### Q22

> [!INDICATION]
> Suivre une particule de fluide de masse constante. Relier ses variations de masse volumique et de volume.

> [!INDICATION]
> Préciser quel chemin thermodynamique intervient dans la définition de $\chi_S$, puis revenir aux dérivées eulériennes au premier ordre.

#### Solution

Pour une particule de fluide de masse fixée, la variation relative de la masse volumique est l’opposée de celle du volume. L’évolution étant isentropique, la définition de $\chi_S$ donne $\mathrm d\rho=\rho\chi_S\,\mathrm dP$ le long du mouvement de la particule. À l’ordre linéaire, les termes d’advection sont du second ordre et $\chi_S$ est évaluée au repos.

$$
\partial_t\rho_1=\rho_0\chi_S\partial_tP_1
$$

En substituant dans la conservation de la masse, on obtient

$$
\boxed{\chi_S\partial_tP_1=-\operatorname{div}\vec v}
$$

La relation isentropique peut s’écrire directement avec la dérivée suivant la particule.

$$
\frac{\mathrm D\rho}{\mathrm Dt}=\rho\chi_S\frac{\mathrm DP}{\mathrm Dt}
$$

Par exemple, l’advection de la masse volumique vaut $\vec v\cdot\nabla\rho_1$ puisque le fond est uniforme. Elle contient le produit de deux perturbations, ce qui explique pourquoi les dérivées partielles suffisent au premier ordre.

### Q23

> [!INDICATION]
> Chercher à éliminer la vitesse entre la conservation de la masse et l’équation du mouvement.

> [!INDICATION]
> Appliquer une dérivée temporelle à l’une et une divergence à l’autre.

#### Solution

On dérive la relation de Q22 par rapport au temps. La divergence de l’équation d’Euler fournit $\operatorname{div}(\partial_t\vec v)=-\Delta P_1/\rho_0$. On obtient

$$
\Delta P_1-\rho_0\chi_S\,\partial_t^2P_1=0
$$

C’est l’équation d’onde avec

$$
\boxed{c_a=\frac{1}{\sqrt{\rho_0\chi_S}}}
$$

### Q24

> [!INDICATION]
> Écrire le premier principe sur une adiabatique réversible, puis éliminer $\mathrm dT$ grâce à l’équation d’état.

> [!INDICATION]
> Une fois la loi de Laplace obtenue, calculer la pente volume-pression le long de cette transformation.

#### Solution

Pour une quantité de matière $n_{\mathrm{mol}}$ fixée, le premier principe sur une adiabatique réversible donne

$$
n_{\mathrm{mol}}C_{V,m}\,\mathrm dT+P\,\mathrm dV=0
$$

On utilise $\mathrm dT/T=\mathrm dP/P+\mathrm dV/V$, tirée de l’équation d’état, et $P/(n_{\mathrm{mol}}C_{V,m}T)=R/C_{V,m}$. Par la relation de Mayer, le coefficient $1+R/C_{V,m}$ vaut $\gamma$.

$$
\frac{\mathrm dP}{P}+\gamma\,\frac{\mathrm dV}{V}=0
$$

En prenant $\gamma$ constant sur l’intervalle de température, ce qui suffit pour les petites perturbations acoustiques, on intègre cette relation.

$$
\boxed{PV^\gamma=\text{constante}}
$$

À l’état de repos, la pente sur l’adiabatique donne

$$
\boxed{\chi_S=\frac{1}{\gamma P_0}}
$$

Avec $P_0/\rho_0=RT/M$, la célérité devient

$$
\boxed{c_a=\sqrt{\frac{\gamma RT}{M}}}
$$

> [!PIEGE]
> À température imposée, on suivrait l’isotherme et on trouverait $\chi_T=1/P_0$. Ici, la compression échauffe aussi le gaz, ce qui accroît la variation de pression pour un même changement de volume.

### Q25

> [!INDICATION]
> Inventorier les degrés de liberté thermiquement actifs d’un gaz monoatomique dilué. Relier ensuite les capacités thermiques grâce à la relation de Mayer.

#### Solution

L’argon est un gaz noble, chimiquement inerte et monoatomique. Dans le régime dilué, seuls les trois degrés de liberté de translation contribuent à la capacité thermique. On a $C_{V,m}=3R/2$ et, par la relation de Mayer, $C_{P,m}=5R/2$.

$$
\boxed{\gamma=\frac{5}{3}}
$$

### Q26

> [!INDICATION]
> Utiliser $M/\gamma$ dans la formule de célérité. Vérifier les unités de la température absolue et de la masse molaire.

#### Solution

À $T=273{,}15\,\mathrm K$, on utilise le rapport molaire $M/\gamma$ en kilogrammes par mole.

$$
c_a=\sqrt{\frac{RT}{M/\gamma}}
$$

$$
\boxed{c_a\simeq 3{,}08\times10^2\,\mathrm{m\,s^{-1}}}
$$

### 2.2 — Résonances acoustiques dans une cavité sphérique

**Rappel de cours.** La réduction à une équation spatiale utilise un facteur harmonique commun. En symétrie sphérique, le laplacien donné dans le formulaire suggère de multiplier le champ scalaire par $r$. La régularité au centre et la condition à la paroi sélectionnent ensuite les fréquences propres.

### Q27

> [!INDICATION]
> Remplacer le laplacien radial par la formule du formulaire. Se demander quelle propriété physique de $P_1$ s’impose au centre.

#### Solution

Pour $r>0$, on remplace $\Delta P_1$ par $r^{-1}\partial_r^2(rP_1)$. On multiplie alors l’équation par $r$ et on utilise $\psi=rP_1$.

$$
\boxed{\partial_r^2\psi-\frac{1}{c_a^2}\partial_t^2\psi=0}
$$

La pression doit rester finie au centre, d’où la condition au bord du demi-axe.

$$
\boxed{\psi(0,t)=0}
$$

> [!METHODE]
> La condition de régularité porte sur le champ physique. Une solution seule en $\mathrm e^{ikr}/r$ correspondrait à une singularité au centre. Dans le problème de modes sans source ponctuelle, la combinaison radiale doit rester finie.

### Q28

> [!INDICATION]
> Appliquer la dérivée temporelle à la dépendance harmonique pour obtenir une équation spatiale. Choisir ensuite la combinaison qui satisfait la condition au centre.

#### Solution

Posons $k=\omega/c_a$ et $\psi(r,t)=\widehat\psi(r)\mathrm e^{-i\omega t}$. L’équation spatiale est

$$
\widehat\psi''(r)+k^2\widehat\psi(r)=0
$$

La solution générale combine $\sin(kr)$ et $\cos(kr)$. La condition $\widehat\psi(0)=0$ élimine le cosinus. Avec une amplitude complexe constante $C$,

$$
\boxed{P_1(r,t)=C\frac{\sin(kr)}{r}\mathrm e^{-i\omega t}}
$$

Au centre, le quotient se prolonge par la valeur $k$.

### Q29

> [!INDICATION]
> Utiliser l’équation du mouvement avec la même convention temporelle qu’à la question précédente.

> [!INDICATION]
> Dériver le profil de pression radial en gardant le facteur géométrique en $1/r$.

#### Solution

Pour le champ harmonique, l’équation d’Euler donne $\vec v=\nabla P_1/(i\rho_0\omega)$. Le gradient est radial.

$$
\boxed{\vec v(r,t)=\frac{C}{i\rho_0\omega}\frac{kr\cos(kr)-\sin(kr)}{r^2}\,\mathrm e^{-i\omega t}\,\vec u_r}
$$

Le champ tend vers zéro au centre, le numérateur étant d’ordre $r^3$.

### Q30

> [!INDICATION]
> Imposer l’imperméabilité de la paroi dans le référentiel où elle est immobile. Traduire la condition sur la vitesse à l’aide de l’équation d’Euler.

#### Solution

La paroi fixe et imperméable impose une vitesse normale nulle.

$$
\boxed{v_r(a,t)=0}
$$

Par l’équation d’Euler linéarisée, cela impose au champ de pression la condition

$$
\boxed{\partial_rP_1(a,t)=0}
$$

> [!PIEGE]
> Une paroi rigide produit un nœud de vitesse normale. Pour une onde stationnaire radiale, c’est la dérivée de la pression qui s’annule. La pression acoustique peut rester non nulle au bord.

### Q31

> [!INDICATION]
> Évaluer la condition au bord avec le champ de vitesse et introduire une variable sans dimension. Vérifier les valeurs qui pourraient disparaître au cours d’une division.

#### Solution

Pour avoir un mode radial harmonique non nul, la condition à la paroi impose, avec $z=ka$,

$$
z\cos z-\sin z=0
$$

Les zéros de $\cos z$ ne vérifient pas cette équation. Les racines strictement positives $z_p$, rangées par ordre croissant, sont donc les solutions de

$$
\boxed{\tan z=z}
$$

$$
\boxed{\omega_p=\frac{c_a}{a}\,z_p}
$$

La racine zéro de l’équation algébrique est exclue du spectre des oscillations.

### Q32

> [!INDICATION]
> Dessiner la droite et les branches pertinentes de la tangente sur l’axe positif. Étudier la monotonie de leur différence entre deux singularités.

> [!INDICATION]
> Pour le développement, repérer l’asymptote voisine de la $p$-ième racine et paramétrer l’écart à cette asymptote.

#### Solution

On trace la droite $y=z$ et les branches de la tangente. Sur une branche négative de la tangente, la droite reste au-dessus pour $z>0$. Sur $(0,\pi/2)$, $\tan z-z$ croît strictement à partir de zéro.

Pour chaque entier $p\geq1$, on examine l’intervalle $(p\pi,(p+\tfrac12)\pi)$. La différence croît de $-p\pi$ vers $+\infty$ et s’annule donc une fois.

Dans le schéma, les points fins tracent la tangente positive, les diagonales figurent la droite et les pointillés verticaux les asymptotes. Les points pleins marquent les intersections.

```text
y
↑
│          ·┆                      ·┆                      ·┆
│          ·┆                      ·┆                      ·┆
│          ·┆                      ·┆                    ╱╱●╱
│          ·┆                      ·┆              ╱╱╱╱╱╱╱ ·┆
│          ·┆                      ·┆        ╱╱╱╱╱╱╱       ·┆
│          ·┆                      ·┆  ╱╱╱╱╱╱╱             ·┆
│         ··┆                    ╱●╱╱╱╱╱                  ··┆
│         · ┆              ╱╱╱╱╱╱╱· ┆                     · ┆
│        ·· ┆        ╱╱╱╱╱╱╱     ·· ┆                    ·· ┆
│       ··  ┆  ╱╱╱╱╱╱╱          ··  ┆                   ··  ┆
│      ··╱╱╱╱╱╱╱               ··   ┆                  ··   ┆
│  ····╱╱╱  ┆              ·····    ┆              ·····    ┆
●··╱────────┆───────────····────────┆───────────····────────┆→ z
0          π/2          π         3π/2         2π         5π/2
```

Posons $\beta_p=(p+\tfrac12)\pi$ et $\varepsilon_p=\beta_p-z_p$. L’équation devient

$$
\cot\varepsilon_p=\beta_p-\varepsilon_p
$$

Comme $z_p$ tend vers l’infini et que $0<\varepsilon_p<\pi/2$, l’équation impose $\varepsilon_p\to0$. On peut écrire $\cot\varepsilon_p=1/\varepsilon_p+O(\varepsilon_p)$. Il en résulte $\varepsilon_p=\beta_p^{-1}+O(\beta_p^{-3})$, puis

$$
\boxed{z_p=\left(p+\tfrac12\right)\pi-\frac{1}{(p+\tfrac12)\pi}+O(p^{-3})}
$$

> [!METHODE]
> Pour une dichotomie numérique, on peut utiliser $z\cos z-\sin z$, continu jusqu’aux deux bornes du demi-intervalle repéré. Pour le calcul asymptotique, l’inverse de l’écart à l’asymptote fournit le terme dominant de la tangente.

### Q33

> [!INDICATION]
> Déduire le rayon du volume de la sphère. Repérer l’intervalle de la première racine non nulle avant de chercher sa valeur numérique.

#### Solution

Pour le volume $V=3\,\mathrm L$,

$$
a=\left(\frac{3V}{4\pi}\right)^{1/3}
$$

$$
a\simeq 8{,}95\,\mathrm{cm}
$$

La résolution de $\tan z=z$ sur $(\pi,3\pi/2)$ donne $z_1\simeq4{,}4934$.

$$
\nu_{\mathrm{ac},1}=\frac{c_a z_1}{2\pi a}
$$

$$
\boxed{\nu_{\mathrm{ac},1}\simeq 2{,}46\,\mathrm{kHz}}
$$

### 2.3 — Le problème de la mesure du volume de la cavité

**Rappel de cours.** Dans le vide, les équations de Maxwell couplent les rotationnels des champs. Une solution harmonique rend ces relations algébriques en temps. À la paroi, le choix des composantes à annuler découle des conditions de passage entre le vide et le métal.

### Q34

> [!INDICATION]
> Former une grandeur de dimension fréquence à partir des seules données du problème idéal.

> [!INDICATION]
> Exploiter le fait que les fréquences acoustiques et électromagnétiques dépendent de la même longueur.

#### Solution

Dans le vide, pour une sphère parfaitement conductrice, les seules grandeurs dimensionnées qui règlent les fréquences sont $a$ et $c$. Pour un mode $\lambda$,

$$
\boxed{\nu_{\mathrm{em},\lambda}=C_\lambda\frac{c}{a}}
$$

Le coefficient $C_\lambda$ est sans dimension. Pour la cavité de rayon $8{,}95\,\mathrm{cm}$, l’échelle $c/a$ vaut $3{,}4\times10^9\,\mathrm{Hz}$. Les premières fréquences sont de l’ordre du **gigahertz**, dans le domaine des micro-ondes.

Une fois $C_\lambda$ calculé et le mode identifié, on déduit $a=C_\lambda c/\nu_{\mathrm{em},\lambda}$ de sa fréquence mesurée. On peut aussi former un rapport de fréquences acoustique et électromagnétique pour évaluer $c_a$ en éliminant $a$.

### Q35

> [!INDICATION]
> Écrire les équations locales en tenant compte de l’absence de charges et de courants au cœur de la cavité.

#### Solution

En l’absence de charges et de courants dans la cavité, les équations de Maxwell s’écrivent

$$
\operatorname{div}\vec E=0
$$

$$
\operatorname{div}\vec B=0
$$

$$
\operatorname{rot}\vec E=-\partial_t\vec B
$$

$$
\operatorname{rot}\vec B=\mu_0\varepsilon_0\,\partial_t\vec E
$$

### Q36

> [!INDICATION]
> Appliquer un rotationnel aux deux équations qui couplent les champs, puis utiliser l’identité vectorielle du formulaire.

#### Solution

Le rotationnel du rotationnel d’un champ solénoïdal est l’opposé de son laplacien vectoriel. En prenant le rotationnel de Maxwell-Faraday et en utilisant Maxwell-Ampère, il vient

$$
\operatorname{rot}\operatorname{rot}\vec E=-\mu_0\varepsilon_0\,\partial_t^2\vec E
$$

L’ordre inverse, à partir de Maxwell-Ampère puis Maxwell-Faraday, donne le même résultat pour $\vec B$. Avec $c=(\mu_0\varepsilon_0)^{-1/2}$,

$$
\boxed{\Delta\vec E-\frac{1}{c^2}\partial_t^2\vec E=0}
$$

$$
\boxed{\Delta\vec B-\frac{1}{c^2}\partial_t^2\vec B=0}
$$

> [!METHODE]
> Écrire l’identité du double rotationnel avant de supprimer le terme $\nabla\operatorname{div}$. Les équations d’onde obtenues héritent ainsi explicitement des lois de Gauss.

### Q37

> [!INDICATION]
> Distinguer les composantes normale et tangentielle de chaque champ.

> [!INDICATION]
> Utiliser les continuités pertinentes et l’équation de Maxwell-Faraday dans le métal.

#### Solution

Le champ électrique est nul dans le conducteur parfait. Pour la partie oscillante, Maxwell-Faraday impose aussi un champ magnétique nul dans le métal. La continuité de la composante tangentielle de $\vec E$ et de la composante normale de $\vec B$ donne, côté cavité,

$$
\boxed{\vec u_r\times\vec E(a,\theta,\phi,t)=\vec 0}
$$

$$
\boxed{\vec u_r\cdot\vec B(a,\theta,\phi,t)=0}
$$

Des charges et des courants de surface peuvent soutenir une composante électrique normale et une composante magnétique tangentielle.

> [!PIEGE]
> Dans le métal parfait, Maxwell-Faraday fixe la dérivée temporelle du champ magnétique. La condition écrite ici concerne donc la composante harmonique étudiée pour les résonances.

### Q38

> [!INDICATION]
> Appliquer Gauss à une sphère intérieure centrée en $O$. Exploiter la valeur commune que le champ radial prend en norme sur cette sphère.

#### Solution

Pour un champ radial $E(r,t)\vec u_r$, le flux sur une sphère concentrique de rayon $r$ vaut $4\pi r^2 E(r,t)$. La sphère n’enferme aucune charge. Le théorème de Gauss impose donc $E(r,t)=0$ pour $0<r<a$, et la régularité impose la même valeur au centre. **Il n’existe pas de mode électrique radial non nul de cette forme.**

### Q39

> [!INDICATION]
> Remplacer les dérivées temporelles par le facteur issu de $\mathrm e^{-i\omega t}$. Vérifier le signe de la dérivée seconde dans l’équation d’onde.

#### Solution

Notons $\underline{\vec E}$ et $\underline{\vec B}$ les amplitudes complexes associées à $\mathrm e^{-i\omega t}$. La dérivée temporelle est remplacée par $-i\omega$.

$$
\operatorname{div}\underline{\vec E}=0
$$

$$
\operatorname{div}\underline{\vec B}=0
$$

$$
\operatorname{rot}\underline{\vec E}=i\omega\underline{\vec B}
$$

$$
\operatorname{rot}\underline{\vec B}=-\frac{i\omega}{c^2}\underline{\vec E}
$$

En posant $k=\omega/c$, les équations d’onde deviennent

$$
\boxed{\Delta\underline{\vec E}+k^2\underline{\vec E}=0}
$$

$$
\boxed{\Delta\underline{\vec B}+k^2\underline{\vec B}=0}
$$

### Q40

> [!INDICATION]
> Calculer deux rotationnels successifs avec les règles et les identités fournies.

> [!INDICATION]
> Après le premier, regrouper les contributions en $\cos\theta\,\vec u_r$ et en $\sin\theta\,\vec u_\theta$, chacune avec un coefficient radial.

#### Solution

Appliquons la règle du rotationnel d’un produit à $\underline{\vec E}=E(r)\sin\theta\,\vec u_\phi$. Comme $\vec u_r\times\vec u_\phi=-\vec u_\theta$, les deux composantes obtenues sont

$$
\operatorname{rot}\underline{\vec E}=\frac{2E}{r}\cos\theta\,\vec u_r-\left(E'+\frac{E}{r}\right)\sin\theta\,\vec u_\theta
$$

Pour le deuxième rotationnel, celui de $A(r)\cos\theta\,\vec u_r$ donne $A/r$ comme coefficient de $\sin\theta\,\vec u_\phi$. Celui de $D(r)\sin\theta\,\vec u_\theta$ donne $D'+D/r$.

En prenant $A=2E/r$ et $D=-E'-E/r$, on trouve

$$
\operatorname{rot}\operatorname{rot}\underline{\vec E}=\left(-E''-\frac{2}{r}E'+\frac{2}{r^2}E\right)\sin\theta\,\vec u_\phi
$$

Or les équations de Maxwell donnent $\operatorname{rot}\operatorname{rot}\underline{\vec E}=k^2\underline{\vec E}$ avec $k=\omega/c$.

$$
\boxed{E''+\frac{2}{r}E'+\left(k^2-\frac{2}{r^2}\right)E=0}
$$

> [!PIEGE]
> Dans la base sphérique, le vecteur unitaire $\vec u_\phi$ dépend de la position. Le double rotationnel tient compte de cette géométrie. Appliquer le laplacien d’une fonction radiale au seul coefficient $E(r)$ ferait perdre le terme en $2E/r^2$.

### Q41

> [!INDICATION]
> Comparer l’orientation du champ d’essai à la normale de la paroi.

> [!INDICATION]
> Pour le champ magnétique, reprendre le premier rotationnel déjà calculé. Regarder quelle composante intervient dans la condition au bord.

#### Solution

Le champ électrique d’essai est tangent à la sphère. Sa valeur doit s’annuler pour tout angle à la paroi, ce qui donne

$$
\boxed{E(a)=0}
$$

L’équation de Maxwell-Faraday et le premier rotationnel de Q40 donnent

$$
\boxed{\underline{\vec B}=\frac{1}{i\omega}\left[\frac{2E}{r}\cos\theta\,\vec u_r-\left(E'+\frac{E}{r}\right)\sin\theta\,\vec u_\theta\right]}
$$

La composante radiale est proportionnelle à $E(r)$. Elle s’annule donc à la paroi dès que $E(a)=0$.

### Q42

> [!INDICATION]
> Faire le changement de variable et compter les facteurs de $k$ dans les dérivées et dans chaque puissance de $r$.

#### Solution

On introduit $z=kr$. Les dérivées radiales de $E$ sont $k f'(z)$ et $k^2 f''(z)$. En divisant l’équation de Q40 par $k^2$, on obtient

$$
\boxed{f''(z)+\frac{2}{z}f'(z)+\left(1-\frac{2}{z^2}\right)f(z)=0}
$$

### Q43

> [!INDICATION]
> Évaluer la solution régulière donnée à la paroi, après avoir réduit ses termes au même dénominateur. Comparer l’équation obtenue à celle des modes acoustiques.

#### Solution

La solution régulière donnée par l’énoncé a pour numérateur $\sin z-z\cos z$ après réduction au dénominateur $z^2$. La condition $f(ka)=0$ impose donc $\tan(ka)=ka$ pour les modes de cette famille de pulsation non nulle. On retrouve les mêmes racines $z_p$ qu’en acoustique.

$$
\boxed{\omega_{\mathrm{em},p}=\frac{c}{a}z_p}
$$

Le rapport $\nu_{\mathrm{ac},p}/\nu_{\mathrm{em},p}$ donne $c_a/c$ dans les deux modèles idéaux.

En identifiant deux modes de même indice dans les familles calculées ici, le rayon disparaît du rapport. L’expression que l’on utiliserait dans le modèle idéal est

$$
R=\frac{Mc^2}{\gamma T}\left(\frac{\nu_{\mathrm{ac},p}}{\nu_{\mathrm{em},p}}\right)^2
$$

Ce calcul montre où interviennent les corrections expérimentales. Toute correction de fréquence doit être appliquée avant d’inférer la célérité.

### Q44

> [!INDICATION]
> Combiner le rayon déjà calculé, la première racine et la célérité électromagnétique. Passer de la pulsation à la fréquence.

#### Solution

Pour la cavité de Q33 et $z_1\simeq 4{,}4934$,

$$
\nu_{\mathrm{em},1}=\frac{cz_1}{2\pi a}
$$

$$
\boxed{\nu_{\mathrm{em},1}\simeq 2{,}4\,\mathrm{GHz}}
$$

### Q45

> [!INDICATION]
> Identifier quelle grandeur de propagation change dans le diélectrique. Vérifier si les conditions géométriques imposées au produit du nombre d’onde par le rayon changent.

#### Solution

Dans le gaz diélectrique homogène, supposé non magnétique, la célérité devient $c/\sqrt{\varepsilon_r}$. La géométrie et les conditions à la paroi imposent les mêmes valeurs de $ka$. Il vient

$$
\boxed{\omega_{\mathrm{em},p}=\frac{c}{a\sqrt{\varepsilon_r}}z_p}
$$

### 2.4 — Prise en compte de l’élasticité de la cavité acoustique

**Rappel de cours.** La réponse harmonique d’un oscillateur dépend de l’écart entre la pulsation imposée et sa pulsation propre. Une admittance compare la réponse en vitesse à l’excitation en pression. Quand une équation de modes contient un petit terme supplémentaire, le déplacement d’une racine se calcule en développant l’équation autour de la racine du problème idéal.

### Q46

> [!INDICATION]
> Choisir le sens positif de $x$ à partir de la figure, puis dresser le bilan des forces et convertir la masse surfacique en masse.

> [!INDICATION]
> Identifier le coefficient de $x$ dans l’équation du mouvement libre.

#### Solution

La figure 1 oriente $x$ vers la droite, du compartiment à pression $P_0+P_1$ vers celui à pression $P_0$. Le déplacement est compté depuis l’équilibre à surpression nulle. Le piston de masse $\mu S$ subit la force de pression $SP_1(t)$ et le rappel $-\kappa x$.

$$
\boxed{\ddot x+\omega_c^2x=\frac{P_1(t)}{\mu}}
$$

$$
\boxed{\omega_c=\sqrt{\frac{\kappa}{\mu S}}}
$$

### Q47

> [!INDICATION]
> Résoudre le mouvement forcé en notation complexe. Effectuer la dérivation temporelle avant de prendre le rapport avec la pression.

#### Solution

En convention $\mathrm e^{-i\omega t}$, le déplacement vérifie $(\omega_c^2-\omega^2)\widehat x=\widehat P_1/\mu$, et l’amplitude de vitesse vaut $-i\omega\widehat x$. Le rapport demandé est donc

$$
\boxed{Y(\omega)=\frac{-i\omega}{\mu(\omega_c^2-\omega^2)}}
$$

Cette expression est définie hors de la résonance du piston non amorti.

> [!METHODE]
> À très basse fréquence, la surpression déplace le piston presque comme lors d’un équilibre statique contre le ressort. L’admittance, qui porte sur la vitesse, tend alors vers zéro. Sa dimension est celle d’une vitesse divisée par une pression.

### Q48

> [!INDICATION]
> Égaler les vitesses normales du fluide et de la paroi à la surface au repos.

> [!INDICATION]
> Utiliser Euler pour convertir la vitesse en gradient de pression, puis insérer le profil radial régulier.

#### Solution

On évalue les champs à $r=a$, la position au repos de la paroi. La vitesse normale du fluide au bord est celle de la paroi, soit $\widehat v_r(a)=Y(\omega)\widehat P_1(a)$. Par l’équation d’Euler, cela se traduit par

$$
\partial_r\widehat P_1(a)=i\rho_0\omega Y(\omega)\widehat P_1(a)
$$

Avec $z=\omega a/c_a$ et la solution régulière de Q28, les nouvelles pulsations positives sont fixées par

$$
\boxed{(\omega_c^2-\omega^2)(z\cos z-\sin z)=\frac{a\rho_0\omega^2}{\mu}\sin z}
$$

Cette forme s’obtient aussi directement en combinant l’équation du piston avec celle du fluide avant toute division par $\omega_c^2-\omega^2$.

> [!METHODE]
> La vitesse à associer à $Y$ est positive dans le sens où la surpression dilate la cavité. Évaluer le champ à la position au repos de la paroi est cohérent au premier ordre, car la correction de position multiplie déjà un gradient de perturbation.

### Q49

> [!INDICATION]
> Développer l’équation du bord autour de la racine de la cavité rigide.

> [!INDICATION]
> Simplifier la dérivée du membre acoustique avec l’équation vérifiée par cette racine. Comparer l’ordre de la variation du membre élastique à celui de sa valeur.

#### Solution

Au voisinage d’une racine rigide $z_p$, on peut diviser par $\sin z$. L’équation devient

$$
z\cot z-1=\frac{a\rho_0\omega^2}{\mu(\omega_c^2-\omega^2)}
$$

Posons $G(z)=z\cot z-1$. On a $G(z_p)=0$ et $G'(z_p)=-z_p$, puisque $\cot z_p=1/z_p$.

Le décalage de $z$ vaut $a\Delta_p/c_a$. Hors du voisinage immédiat de la résonance de la paroi, on évalue le membre de droite à $\omega_p$ au premier ordre.

$$
-z_p\frac{a\Delta_p}{c_a}\simeq\frac{a\rho_0\omega_p^2}{\mu(\omega_c^2-\omega_p^2)}
$$

En utilisant $\omega_p=c_a z_p/a$, on trouve

$$
\boxed{\frac{\Delta_p}{\omega_p}\simeq-\frac{A}{1-(\omega_p/\omega_c)^2}}
$$

$$
\boxed{A=\frac{\rho_0 c_a^2}{\mu a\omega_c^2}}
$$

> [!PIEGE]
> Remplacer $\omega$ par $\omega_p$ dans le terme élastique suppose que le décalage soit petit devant la distance à la pulsation propre de paroi. Trop près de cette pulsation, la variation de l’admittance pendant le déplacement de la racine peut compter au même ordre.

### Q50

> [!INDICATION]
> Calculer la cinquième racine sur sa branche avant d’évaluer la correction.

> [!INDICATION]
> Comparer le signe et l’ordre de grandeur de la correction à l’objectif métrologique annoncé dans le sujet.

#### Solution

La cinquième racine vaut $z_5\simeq17{,}2208$. La fréquence rigide est donc

$$
\nu_5=\frac{c_a z_5}{2\pi a}
$$

$$
\nu_5\simeq 9{,}423\,\mathrm{kHz}
$$

Avec $\nu_c=13{,}58\,\mathrm{kHz}$ et $A=10^{-6}$,

$$
\delta\nu_5\simeq-\frac{A\nu_5}{1-(\nu_5/\nu_c)^2}
$$

$$
\boxed{\delta\nu_5\simeq-1{,}8\times10^{-2}\,\mathrm{Hz}}
$$

La paroi élastique abaisse la fréquence d’environ $1{,}9\times10^{-6}$ en valeur relative. Comme $R$ est proportionnel au carré de la célérité, ignorer cette correction sous-estimerait $R$ d’environ $3{,}9\times10^{-6}$ avec ce mode seul.

### Q51

> [!INDICATION]
> Repérer ce qui peut amplifier la correction élastique. Encadrer la fréquence de la paroi entre deux fréquences de la cavité rigide.

#### Solution

On écarte en priorité les modes les plus proches de $\nu_c$, car le dénominateur de la correction y est petit. Les modes 7 et 8 ont pour fréquences rigides $12{,}87$ et $14{,}59\,\mathrm{kHz}$. Ce sont les deux fréquences les plus proches de la résonance de la paroi, située à $13{,}58\,\mathrm{kHz}$.

**Les modes $p=7$ et $p=8$ sont les premiers à écarter.** Leurs corrections relatives sont respectivement de l’ordre de $-9{,}8\times10^{-6}$ et $+6{,}5\times10^{-6}$. L’étendue de la bande à écarter dépend de la précision visée et de l’incertitude sur la correction.

> [!METHODE]
> Pour trier par précision, on compare une fréquence corrigée et son incertitude à la précision visée. Si on exploite les fréquences brutes, la correction relative de Q49 elle-même doit être petite devant la tolérance sur la fréquence. Une précision donnée sur $R$ se traduit par une tolérance environ deux fois plus stricte sur la fréquence acoustique.

### Q52

> [!INDICATION]
> Reprendre les hypothèses sur le fluide, la géométrie et les champs électromagnétiques. Examiner lesquelles introduisent des effets sur la position ou la largeur des résonances.

#### Solution

Il faut considérer la viscosité et la conduction thermique du gaz, notamment dans les couches limites près de la paroi. Elles amortissent les modes et peuvent déplacer les résonances. La non-idéalité de l’argon à pression finie modifie $c_a$ et se traite en mesurant à plusieurs pressions puis en extrapolant vers la limite diluée. La composition du gaz et les écarts ou gradients de température interviennent dans la célérité. La dilatation thermique, les écarts à la sphéricité, les orifices et les transducteurs modifient la cavité effective. Pour l’étalonnage électromagnétique, la conductivité finie du métal et la permittivité du gaz résiduel peuvent également influer sur les fréquences.

## Partie 3 — Mesure optique de $R$

### 3.1 — Distribution des vitesses dans un gaz parfait

**Rappel de cours.** La pression mesure le transfert de quantité de mouvement par unité de temps et de surface. Pour une distribution de vitesses, un moment quadratique est une moyenne pondérée du carré de la vitesse. La vitesse quadratique moyenne est la racine de ce moment.

### Q53

> [!INDICATION]
> Pour une face précise, sélectionner les vitesses orientées vers elle. Déterminer de quelle épaisseur de gaz proviennent les chocs durant $\delta t$.

#### Solution

Parmi les six vitesses équiprobables, une seule pointe vers la paroi considérée. Les atomes correspondants qui atteignent $\delta S$ pendant $\delta t$ occupent une tranche de volume $\delta S\,v_0\delta t$. Le nombre de chocs vaut donc

$$
\boxed{\delta N=\frac{n}{6}\,\delta S\,v_0\delta t}
$$

> [!PIEGE]
> Le facteur de comptage s’applique à une face déterminée. Parmi les deux vitesses le long de sa normale, une seule correspond à des atomes incidents sur cette face.

### Q54

> [!INDICATION]
> Faire le bilan de la quantité de mouvement de l’atome avant et après réflexion. Utiliser l’action réciproque pour obtenir celle reçue par la paroi.

#### Solution

Soit $\vec n_{\mathrm{ext}}$ la normale à la paroi orientée du gaz vers l’extérieur. La réflexion inverse la vitesse de l’atome. La variation de sa quantité de mouvement est $-2mv_0\vec n_{\mathrm{ext}}$. L’impulsion reçue par la paroi est l’opposée.

$$
\boxed{\Delta\vec p_{\mathrm{paroi}}=2mv_0\vec n_{\mathrm{ext}}}
$$

### Q55

> [!INDICATION]
> Convertir le nombre de chocs et l’impulsion de chacun en force normale moyenne, puis rapporter cette force à la surface.

#### Solution

La pression est le flux de quantité de mouvement normale reçu par la paroi. On multiplie le nombre de chocs par l’impulsion par choc et on divise par $\delta S\,\delta t$.

$$
P=\frac{\delta N\,2mv_0}{\delta S\,\delta t}
$$

$$
\boxed{P=\frac{1}{3}nmv_0^2}
$$

### Q56

> [!INDICATION]
> Ramener l’équation d’état à la densité de molécules. Comparer le résultat à la loi tirée des chocs.

#### Solution

Avec $v_0^2=3k_{\mathrm B}T/m$, la pression du modèle est $P=nk_{\mathrm B}T$. La loi des gaz parfaits donne précisément ce résultat, car la concentration molaire vaut $n/\mathcal N_{\mathrm A}$ et $R=k_{\mathrm B}\mathcal N_{\mathrm A}$.

### Q57

> [!INDICATION]
> Décomposer l’énergie cinétique en contributions cartésiennes.

> [!INDICATION]
> Examiner ce que devient, après intégration sur la position, l’exponentielle d’une somme de termes dépendant chacun d’une composante.

#### Solution

Sans champ extérieur, l’énergie d’un atome est la somme des trois contributions cinétiques cartésiennes.

$$
E(\vec v)=\frac{m}{2}(v_x^2+v_y^2+v_z^2)
$$

L’intégration du facteur de Boltzmann sur la position donne un facteur constant. L’exponentielle de la somme se factorise selon les trois composantes.

$$
\mathrm d\mathbb P=g(v_x)g(v_y)g(v_z)\,\mathrm dv_x\,\mathrm dv_y\,\mathrm dv_z
$$

$$
\boxed{g(v)=\sqrt{\frac{m}{2\pi k_{\mathrm B}T}}\exp\!\left(-\frac{mv^2}{2k_{\mathrm B}T}\right)}
$$

La constante a été choisie de sorte que $g$ soit une densité normalisée sur la droite réelle.

> [!METHODE]
> Pour obtenir une densité d’une composante, intégrer les deux autres. Pour obtenir la loi de la norme de la vitesse, intégrer sur des coquilles sphériques dans l’espace des vitesses. Le facteur de volume en $v^2$ de ces coquilles change la forme de la densité.

### Q58

> [!INDICATION]
> Commencer par le moment d’une seule composante, avec l’identité intégrale proposée. Passer ensuite au carré de la norme.

#### Solution

Avec $\beta=m/(2k_{\mathrm B}T)$, l’identité donnée fournit pour chaque composante un moment quadratique égal à $k_{\mathrm B}T/m$. Le carré de la norme est la somme des carrés des trois composantes.

$$
\boxed{\sqrt{\langle v^2\rangle}=\sqrt{\frac{3k_{\mathrm B}T}{m}}}
$$

### Q59

> [!INDICATION]
> Écrire le rapport $g(v)/g(0)$ puis prendre son logarithme au niveau demandé.

> [!INDICATION]
> Utiliser $R$ et la masse molaire de l’ammoniac pour l’application numérique.

#### Solution

La densité $g$ est une gaussienne paire, maximale en $0$ et tendant vers zéro aux deux infinis. La relation $g(v_t)/g(0)=1/\mathrm e$ impose $mv_t^2/(2k_{\mathrm B}T)=1$.

```text
g(v)/g(0)
  1   ┤              ●
      │           ╭──┴──╮
 1/e  ┤··········●   │   ●··········
      │       ╭──╯   │   ╰──╮
      │  ─────╯      │      ╰─────
  0   └──────────┴───┴───┴──────────→ v
                −vt  0   vt
```

$$
\boxed{v_t=\sqrt{\frac{2k_{\mathrm B}T}{m}}}
$$

Pour l’ammoniac à $0\,^\circ\mathrm C$, $M=17\times10^{-3}\,\mathrm{kg\,mol^{-1}}$.

$$
v_t=\sqrt{\frac{2RT}{M}}
$$

$$
\boxed{v_t\simeq 5{,}17\times10^2\,\mathrm{m\,s^{-1}}}
$$

> [!METHODE]
> Pour une gaussienne, le niveau à $1/\mathrm e$ est atteint à $\sqrt 2$ fois l’écart type. Identifier le niveau de largeur demandé avant d’utiliser une formule tabulée.

### Q60

> [!INDICATION]
> À température donnée, relier la pression à la densité dans la limite diluée. Comparer alors la séparation moyenne des molécules à la portée de leur interaction.

#### Solution

À température fixée, **la limite des basses pressions est celle du gaz dilué**. La distance moyenne entre molécules devient grande devant la portée des interactions et le volume propre des molécules devient négligeable devant le volume occupé par le gaz. L’équation d’état tend vers celle du gaz parfait.

### 3.2 — Élargissement Doppler des raies d’absorption moléculaires

**Rappel de cours.** L’effet Doppler s’obtient en suivant la phase de l’onde le long de la trajectoire du récepteur. Pour une raie, les niveaux utilisés pour définir la largeur se mesurent sur le coefficient d’absorption. La transmission dépend exponentiellement de ce coefficient.

### Q61

> [!INDICATION]
> Évaluer la phase sur la trajectoire du récepteur et dériver par rapport au temps. Faire attention au signe fixé par la convention de l’onde incidente.

#### Solution

Le récepteur suit la trajectoire $\vec x_R(t)=\vec x_R(0)+\vec vt$. La phase échantillonnée en fonction du temps $t$ décroît au taux $\omega(1-\vec v\cdot\vec n/c)$. Dans l’approximation non relativiste utilisée ensuite pour les molécules,

$$
\boxed{\omega_{\mathrm{obs}}=\omega\left(1-\frac{\vec v\cdot\vec n}{c}\right)}
$$

Seule la projection de la vitesse selon la propagation intervient à cet ordre.

> [!METHODE]
> Un récepteur qui se déplace dans le sens de l’onde rencontre moins de fronts d’onde par unité de temps. Ce raisonnement permet de contrôler le signe de la projection de la vitesse.

### Q62

> [!INDICATION]
> Comparer ce que l’on entend lorsque la distance à une source sonore diminue, puis quand elle augmente. Chercher une situation familière où le changement s’entend.

#### Solution

Une sirène d’ambulance est perçue **plus aiguë à l’approche et plus grave à l’éloignement**. Le mouvement de la source par rapport à l’auditeur produit ce décalage Doppler acoustique.

### Q63

> [!INDICATION]
> Pour une fréquence de l’onde donnée, repérer la composante de vitesse longitudinale des molécules en résonance.

> [!INDICATION]
> L’absorption compte des molécules dans un petit intervalle. Convertir la largeur de l’intervalle de pulsations reçues en largeur de l’intervalle de vitesses.

#### Solution

Pour une pulsation incidente $\omega$, la composante longitudinale qui place la molécule en résonance avec la transition de pulsation $\omega_a$ est

$$
v_* = c\,\frac{\omega-\omega_a}{\omega}
$$

Un intervalle donné $\delta\omega$ de pulsations observées autour de $\omega_a$ correspond à un intervalle de largeur $c\,\delta\omega/\omega$ en vitesse longitudinale. La densité de molécules absorbantes est donc proportionnelle à $ng(v_*)c\,\delta\omega/\omega$, après intégration sur les vitesses transverses. On en déduit

$$
\boxed{\alpha(\omega)\propto\frac{1}{\omega}\exp\!\left[-\left(u\frac{\omega-\widehat\omega}{\omega}\right)^2\right]}
$$

$$
\widehat\omega=\omega_a
$$

$$
u=\frac{c}{v_t}
$$

Ainsi $u=c\sqrt{m/(2k_{\mathrm B}T)}$ est sans dimension.

> [!METHODE]
> Une condition de résonance sélectionne une classe de vitesses. Pour obtenir son poids, multiplier la densité au centre de cette classe par sa largeur. Le facteur issu du changement de largeur intervient même si les deux densités ont des profils très proches.

### Q64

> [!INDICATION]
> Examiner où le carré dans l’exposant s’annule. Pour le niveau à $1/\mathrm e$, considérer séparément les deux signes possibles avant de résoudre.

#### Solution

Notons $\Phi(\omega)$ l’exponentielle de Q63 seule. Pour les pulsations positives, elle croît jusqu’à $\omega_a$, où elle vaut $1$, puis décroît. Elle tend vers $0$ en $0^+$ et vers $\exp(-u^2)$ à l’infini.

Les deux intersections avec $1/\mathrm e$ vérifient $\lvert u(\omega-\omega_a)/\omega\rvert=1$. Pour $u>1$,

$$
\boxed{\omega_-=\frac{\omega_a}{1+1/u}}
$$

$$
\boxed{\omega_+=\frac{\omega_a}{1-1/u}}
$$

Le flanc de droite est plus large que celui de gauche. Le tracé près de la raie est schématique.

```text
Φ(ω)
  1   ┤                ●
      │              ╭─┴─╮
 1/e  ┤············●─╯ │ ╰──●············
      │         ╭──╯   │    ╰────╮
      │  ───────╯      │         ╰──────→ exp(−u²)
  0   └──┴─────────┴───┴────┴───────────→ ω
         0         ω−  ωa   ω+
```

### Q65

> [!INDICATION]
> Estimer l’échelle de $u$ à partir d’une vitesse thermique calculée précédemment.

> [!INDICATION]
> Comparer la variation de $\omega$ sur la raie à la pulsation centrale pour traiter le facteur multiplicatif.

#### Solution

Pour l’ammoniac à $0\,^\circ\mathrm C$, le rapport $c/v_t$ est de l’ordre de $10^6$.

$$
u\simeq 5{,}8\times10^5
$$

La demi-différence des pulsations de Q64 donne

$$
\Delta\omega=\frac{\omega_a u}{u^2-1}
$$

$$
\boxed{\Delta\omega\simeq\frac{\omega_a}{u}}
$$

Sur la raie, la variation relative du facteur $1/\omega$ est de l’ordre de $1/u$. On peut donc le remplacer par $1/\omega_a$ pour calculer la mi-largeur au premier ordre.

Le paramètre naturel dans la raie est $x=u(\omega-\omega_a)/\omega_a$, qui reste d’ordre un aux points où le profil d’absorption s’écarte sensiblement de son maximum. Pour une constante $C$ indépendante de $x$, le logarithme du profil complet se développe sous la forme

$$
\ln\alpha(\omega)=C-x^2+\frac{2x^3-x}{u}+O(u^{-2})
$$

Le terme dominant est gaussien. À l’ordre $1/u$, la correction de forme est impaire et déplace les deux bords dans le même sens. La demi-différence des deux positions est donc encore moins sensible que la position centrale au facteur $1/\omega$.

### Q66

> [!INDICATION]
> Écrire la largeur relative comme un rapport de vitesses et remonter à la température et à la masse molaire via la distribution thermique.

#### Solution

En combinant $\Delta\omega/\omega_a\simeq v_t/c$ et $v_t^2=2RT/M$,

$$
\boxed{R\simeq\frac{Mc^2}{2T}\left(\frac{\Delta\omega}{\omega_a}\right)^2}
$$

Le rapport des pulsations est aussi le rapport $\Delta\nu/\nu_a$ des fréquences.

### Q67

> [!INDICATION]
> Comparer les minima de transmission des cinq courbes. Relier l’absorption à la population de molécules à température fixée.

#### Solution

À température et longueur de cuve fixées, le modèle Doppler donne un coefficient d’absorption proportionnel à la densité moléculaire. La transmission au centre de la raie décroît lorsque l’absorption augmente. Sur la figure 2, son minimum s’abaisse de la courbe 1 à la courbe 5. **La pression augmente de 1 à 5.**

> [!METHODE]
> Dans le régime idéal, les profils de $-\ln\mathcal T$ à différentes pressions diffèrent par un facteur d’amplitude. Les comparer après normalisation permet de déceler un élargissement supplémentaire lié à la pression.

### Q68

> [!INDICATION]
> Transformer la condition sur $\alpha$ en une condition sur la transmission.

> [!INDICATION]
> Reporter ce niveau sur le graphe, puis mesurer l’écart entre les deux intersections avec la courbe 3.

#### Solution

Sur la courbe 3, le maximum d’absorption correspond au minimum de transmission, $\mathcal T_{\min}\simeq 0{,}30$. La loi de Beer-Lambert donne $\alpha=-\ln(\mathcal T)/L$. La transmission au bord de la mi-largeur vérifie donc

$$
\mathcal T_{\mathrm{bord}}=\mathcal T_{\min}^{1/\mathrm e}
$$

$$
\mathcal T_{\mathrm{bord}}\simeq0{,}64
$$

Sur le graphe, le niveau $0{,}64$ coupe la courbe 3 vers $\nu_-\simeq28\,953{,}644\,\mathrm{GHz}$ et $\nu_+\simeq28\,953{,}744\,\mathrm{GHz}$.

$$
\Delta\nu=\frac{\nu_+-\nu_-}{2}
$$

$$
\boxed{\Delta\nu\simeq50\,\mathrm{MHz}}
$$

> [!PIEGE]
> Le niveau $1/\mathrm e$ s’applique à $\alpha$. Diviser le minimum de $\mathcal T$ par $\mathrm e$ donnerait un niveau sous la courbe entière. Il faut d’abord prendre le logarithme de la transmission.

### Q69

> [!INDICATION]
> Lire la fréquence centrale dans l’unité indiquée sous la figure. Exprimer la largeur et la fréquence centrale dans la même unité avant de former leur rapport.

#### Solution

La lecture du centre de la raie donne $\nu_a\simeq28\,953{,}694\,\mathrm{GHz}$. Avec $\Delta\nu=49{,}9\,\mathrm{MHz}$ et $T=273{,}15\,\mathrm K$,

$$
R\simeq\frac{Mc^2}{2T}\left(\frac{\Delta\nu}{\nu_a}\right)^2
$$

$$
\boxed{R\simeq8{,}32\,\mathrm{J\,mol^{-1}\,K^{-1}}}
$$

La valeur est cohérente avec la donnée $8{,}314\,\mathrm{J\,mol^{-1}\,K^{-1}}$ à la précision des données.

> [!METHODE]
> Le rapport des fréquences est ici de l’ordre de $10^{-6}$. Pour cette application, une erreur d’un facteur mille sur les unités produit une erreur d’un facteur un million sur $R$, à cause du carré.

### Q70

> [!INDICATION]
> Distinguer les mécanismes qui limitent la cohérence de la transition et ceux liés à la mesure. Examiner comment la fréquence des collisions change quand on dilue le gaz.

#### Solution

**L’élargissement collisionnel** vient des interruptions de la cohérence de la transition par les collisions. À température fixée, il diminue avec la pression. La température peut aussi modifier la vitesse relative des molécules et l’efficacité des collisions.

**La largeur naturelle** résulte de la durée de vie finie des états de la transition. Elle subsiste à pression nulle. Pour une transition isolée, elle est essentiellement indépendante de la pression et de la température du gaz.

**La saturation** peut élargir la raie quand l’onde incidente est intense. On l’atténue à faible intensité. La largeur spectrale de la source et une résolution instrumentale finie peuvent aussi élargir le profil mesuré.

> [!METHODE]
> Comparer des spectres à différentes pressions, à intensité incidente constante, aide à isoler la contribution collisionnelle. Une variation d’intensité permet ensuite de tester l’effet de saturation.

## Bilan

**Équilibre et physique statistique.** S’entraîner à passer d’un bilan sur une tranche à une équation locale, puis à convertir une échelle molaire en énergie par particule. Dans une étude de stabilité, dénombrer les états à contrainte fixée, construire le potentiel et examiner séparément les points stationnaires et les bords. Les Q9 à Q17 rassemblent ces étapes.

**Résonances en cavité.** Revoir la linéarisation des bilans, les conditions au bord et la régularité au centre. Les Q27 à Q33 montrent comment un facteur géométrique ramène un problème radial à une équation ordinaire. Les Q37 à Q43 réutilisent la même géométrie avec une condition électromagnétique différente. Les Q46 à Q51 montrent qu’une correction faible loin d’une résonance propre de la paroi peut devenir sensible à proximité.

**Spectroscopie.** Reprendre les changements de variable dans une densité de probabilité, en particulier le facteur qui accompagne le passage d’un intervalle de pulsations à un intervalle de vitesses. À partir d’un graphe de transmission, appliquer d’abord Beer-Lambert. Ici, la mi-largeur de $49{,}9\,\mathrm{MHz}$ et la fréquence centrale voisine de $2{,}895\times10^{13}\,\mathrm{Hz}$ conduisent à $8{,}32\,\mathrm{J\,mol^{-1}\,K^{-1}}$ pour la constante des gaz parfaits.
