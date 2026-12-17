# Centrale-Supélec MP — Physique-chimie 1 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve dure quatre heures, calculatrices autorisées. La partie I traite du champ gravitationnel d'une Terre sphérique et de la chute d'un sauteur dans une atmosphère stratifiée. La partie II, indépendante, étudie le mouvement vertical d'un neutron au-dessus d'un miroir, puis la mesure de la pesanteur par spectroscopie. Les repères Q1 à Q38 correspondent aux questions et sous-questions dans l'ordre du sujet ; le repère original est indiqué dans chaque solution.

## Partie I — Un saut supersonique

## I.A — Champ de pesanteur créé par la Terre immobile

### Q1
#### Solution

**I.A.1)** Pour toute surface fermée $S$ orientée vers l'extérieur, le flux du champ gravitationnel est proportionnel à la masse $M_{\mathrm{int}}$ contenue dans $S$ :

$$\boxed{\oiint_S \vec g\cdot \mathrm d\vec S=-4\pi\mathcal G M_{\mathrm{int}}.}$$

Le signe négatif traduit le caractère attractif de la gravitation.

### Q2
#### Solution

**I.A.2)** Tout plan contenant la droite $OM$ est plan de symétrie de la distribution. Le champ en $M$ appartient à tous ces plans : il est radial. L'invariance de la distribution sous toute rotation de centre $O$ impose que sa composante radiale $g_r$ ne dépende que de $r$. Sur une sphère de rayon $r$, le théorème de Gauss donne donc $4\pi r^2g_r=-4\pi\mathcal G M_{\mathrm{int}}(r)$.

À l'extérieur, toute la masse terrestre est intérieure à la sphère :

$$\boxed{\vec g(M)=-\frac{\mathcal G M_T}{r^2}\,\vec e_r\qquad (r\geq R_T).}$$

À l'intérieur, l'uniformité de la masse volumique donne $M_{\mathrm{int}}(r)=M_T(r/R_T)^3$. Ainsi,

$$\boxed{\vec g(M)=-\frac{\mathcal G M_T}{R_T^3}\,\overrightarrow{OM}\qquad (r\leq R_T).}$$

Le champ est nul au centre et continu à la surface.

### Q3
#### Solution

**I.A.3)** À la surface, $g=\mathcal G M_T/R_T^2$. Avec $R_T=6{,}37\times10^6\ \mathrm m$ :

$$\boxed{M_T=\frac{gR_T^2}{\mathcal G}=5{,}97\times10^{24}\ \mathrm{kg}.}$$

## I.B — Le saut de Felix Baumgartner

### Q4
#### Solution

**I.B.1)** On suppose le départ sans vitesse et $g$ uniforme. Pour minimiser l'altitude de départ, le sauteur doit atteindre la célérité $c=340\ \mathrm{m\,s^{-1}}$ juste au sol. La conservation de l'énergie mécanique donne $mgH_{\min}=mc^2/2$, soit

$$\boxed{H_{\min}=\frac{c^2}{2g}=5{,}89\ \mathrm{km}.}$$

Cette hauteur est petite devant $R_T$, ce qui justifie l'approximation sur $g$.

### Q5
#### Solution

**I.B.2)** On retient une chute verticale depuis le repos, à $g$, $K$ et $A$ constants. On **choisit** une température isotherme représentative $T=250\ \mathrm K$, soit une hauteur d'échelle $b=RT/(M_ag)=7{,}33\ \mathrm{km}$. On assimile $v_t=79{,}4\ \mathrm{m\,s^{-1}}$ à la vitesse d'équilibre à la fin de la chute libre, à l'altitude $z_t=38{,}9694-36{,}4026=2{,}5668\ \mathrm{km}$. Le bilan $KA\rho(z_t)v_t^2=mg$ élimine le coefficient de traînée inconnu. Pour la vitesse descendante $v=-\dot z$ :

$$\dot v=g\left[1-\frac{v^2}{v_t^2}\exp\left(-\frac{z-z_t}{b}\right)\right].$$

À l'altitude minimale de départ, le **maximum** de $v$ vaut juste $c$. L'altitude de ce maximum, obtenue en annulant l'accélération, est

$$z_* = z_t+2b\ln(c/v_t)\simeq 23{,}9\ \mathrm{km}.$$

Il faut partir plus haut pour acquérir la vitesse $c$. Posons $s=(z-z_*)/b$, $w=v^2/c^2$ et $\beta=2gb/c^2$. En utilisant $\dot z=-v$, on obtient

$$\frac{\mathrm dw}{\mathrm ds}=\beta(e^{-s}w-1),\qquad w(0)=1.$$

L'altitude de départ correspond au premier zéro $s_0>0$ de $w$. Le facteur intégrant $\exp(\beta e^{-s})$ donne l'équation

$$\int_0^{s_0}\exp(\beta e^{-s})\,\mathrm ds=\frac{e^\beta}{\beta}.$$

Pour $\beta\simeq1{,}24$, on trouve numériquement $s_0\simeq1{,}36$. Ainsi, dans ce modèle,

$$\boxed{z_{\mathrm{départ,min}}=z_*+bs_0\simeq34\ \mathrm{km}.}$$

Les quelque $39\ \mathrm{km}$ du saut réel sont supérieurs à cette estimation, conformément au dépassement de $c$ observé. Le résultat dépend notamment de la température choisie, de l'altitude attribuée à la vitesse terminale et de l'hypothèse de traînée à coefficient constant malgré les changements de posture et le passage transsonique. La célérité du son est ici la valeur conventionnelle du document 1.

## Partie II — États stationnaires d'un neutron dans le champ de pesanteur

## II.A — Échelle caractéristique de hauteur

### Q6
#### Solution

**II.A.1)** Au-dessus du sol, $-\mathrm dV/\mathrm dz=-mg$ et $V(0)=0$, donc **$V(z)=mgz$ pour $z\geq0$**. Pour $z<0$, le potentiel est infini. La pesanteur est conservative et le rebond est élastique : **l'énergie mécanique reste égale à $E=mgH$**.

```text
Énergie
   ^                  / V(z)
 E |-----------------*-------
   |             /   :
   |         /       :
   |     /           :
  0+-----------------H------> z
```

### Q7
#### Solution

**II.A.2)** En retranchant le potentiel de l'énergie mécanique conservée :

$$\boxed{E_c(z)=mg(H-z)\qquad (0\leq z\leq H).}$$

### Q8
#### Solution

**II.A.3)** La condition $E_c\geq0$ et l'impénétrabilité du sol donnent **$0\leq z\leq H$**. On choisit uniformément l'instant d'observation sur une période $T_b=2\sqrt{2H/g}$. L'intervalle $\mathrm dz$ est parcouru deux fois par période, à la vitesse en norme $|v_z|=\sqrt{2g(H-z)}$. D'où

$$\boxed{\mathrm dP_{\mathrm{cl}}(z)=\frac{2\,\mathrm dz}{T_b|v_z|}=\frac{\mathrm dz}{2\sqrt{H(H-z)}}\qquad (0\leq z<H).}$$

L'intégrale sur $[0,H]$ vaut $1$. Allure de la densité :

| $z$ | $z<0$ | $0$ | de $0$ à $H$ | $H^-$ | $z>H$ |
|---|---:|---:|:---:|---:|---:|
| $\mathrm dP_{\mathrm{cl}}/\mathrm dz$ | $0$ | $1/(2H)$ | croissante, convexe | $+\infty$ | $0$ |

La particule passe davantage de temps près du sommet, où elle ralentit. La divergence y est intégrable : il n'y a pas de probabilité finie concentrée au seul point $H$.

### Q9
#### Solution

**II.A.4)** L'action $\hbar$ a pour dimension $ML^2T^{-1}$. Le rapport $\hbar^2/(2gm^2)$ a pour dimension $L^3$. Ainsi **$\ell_g$ est une longueur**.

### Q10
#### Solution

**II.A.5)** La variation de potentiel sur la hauteur $\ell_g$ définit l'échelle demandée :

$$\boxed{\varepsilon_g=mg\ell_g=\left(\frac{m\hbar^2g^2}{2}\right)^{1/3}.}$$

Ce n'est pas nécessairement l'écart entre deux niveaux consécutifs.

### Q11
#### Solution

**II.A.6)** Pour la masse du neutron et les constantes de l'énoncé :

$$\boxed{\ell_g=\left(\frac{\hbar^2}{2gm^2}\right)^{1/3}=5{,}86\ \mu\mathrm m.}$$

L'énergie $mg\ell_g\simeq9{,}60\times10^{-32}\ \mathrm J$ vaut donc

$$\boxed{\varepsilon_g=6{,}00\times10^{-13}\ \mathrm{eV}=0{,}600\ \mathrm{peV}.}$$

### Q12
#### Solution

**II.A.7)** Choisir les **neutrons ultrafroids**, les moins énergétiques et de plus grande longueur d'onde de de Broglie du tableau. C'est le mouvement **vertical** qu'il faut sélectionner : une énergie cinétique verticale de l'ordre de $\varepsilon_g$ correspond à $|v_z|\sim\sqrt{2g\ell_g}\simeq 1{,}1\ \mathrm{cm\,s^{-1}}$. La vitesse totale peut être bien supérieure si le faisceau est presque horizontal.

## II.B — Approche semi-classique

### Q13
#### Solution

**II.B)** À énergie verticale $E$, l'orbite de phase comprend les branches $p_z=\pm\sqrt{2m(E-mgz)}$, de $z=0$ au sommet $H=E/(mg)$. Le saut d'impulsion au rebond se fait à $z$ constant et ne contribue pas à l'action. Les deux branches donnent

$$\begin{aligned}
S&=2\int_0^{E/(mg)}\sqrt{2m(E-mgz)}\,\mathrm dz\\
 &=\frac{4\sqrt{2m}}{3mg}E^{3/2}.
\end{aligned}$$

En imposant $S=nh$ selon le document 3, on trouve

$$\boxed{E_n^{\mathrm{sc}}=\varepsilon_g\left(\frac{3\pi n}{2}\right)^{2/3}\qquad (n\geq1).}$$

Les hauteurs correspondantes sont $H_n^{\mathrm{sc}}=E_n^{\mathrm{sc}}/(mg)$.

## II.C — Détermination des états stationnaires par résolution de l'équation de Schrödinger

### Q14
#### Solution

**II.C.1)** Pour un hamiltonien indépendant du temps, un état propre d'énergie $E$ évolue par le seul facteur de phase $\exp(-iEt/\hbar)$. C'est un **état stationnaire** : en particulier, sa densité de probabilité $|\psi(z,t)|^2=|\varphi(z)|^2$ est indépendante du temps.

### Q15
#### Solution

**II.C.2)** Sur $z>0$, l'équation est $-\hbar^2\varphi''(z)/(2m)+mgz\varphi(z)=E\varphi(z)$. Or $\hbar^2/(2m\ell_g^2)=mg\ell_g=\varepsilon_g$. En posant $\zeta=z/\ell_g$ et $\varepsilon=E/\varepsilon_g$, on obtient

$$\boxed{-\frac{\mathrm d^2\varphi}{\mathrm d\zeta^2}+\zeta\varphi=\varepsilon\varphi.}$$

### Q16
#### Solution

**II.C.3)** Le miroir impénétrable impose **$\varphi(0)=0$** et la fonction d'onde est nulle pour $\zeta<0$. À droite, l'état doit être de carré intégrable : on retient la solution **décroissant vers zéro à l'infini**.

### Q17
#### Solution

**II.C.4)** La condition au miroir est $\operatorname{Ai}(-\varepsilon)=0$. Si $\zeta_n$ est le $n$-ième zéro du formulaire, $\varepsilon_n=-\zeta_n$.

| Niveau | $\varepsilon_n$, solution d'Airy | $\varepsilon_n^{\mathrm{sc}}=(3\pi n/2)^{2/3}$ |
|---|---:|---:|
| $1$ | **$2{,}34$** | $2{,}81$ |
| $2$ | **$4{,}09$** | $4{,}46$ |

La règle semi-classique surestime ces valeurs d'environ $20\,\%$ et $9\,\%$ respectivement.

### Q18
#### Solution

**II.C.5)** On translate le graphe de $\operatorname{Ai}$ de $\varepsilon_n$ vers la droite en variable $\zeta$, on garde $z\geq0$, puis on élève l'ordonnée au carré :

$$p_n(z)=|\mathcal N_n|^2\operatorname{Ai}^2(z/\ell_g-\varepsilon_n).$$

Notons $H_n=\varepsilon_n\ell_g$ le point de retournement classique correspondant. Les allures, dans le sens des $z$ croissants, sont :

| État | De $z=0$ à $H_n$ | Au-delà de $H_n$ |
|---|---|---|
| $n=1$ | $0$ ↗ maximum ↘ $p_1(H_1)>0$ | décroît vers $0$ |
| $n=2$ | $0$ ↗ maximum ↘ $0$ ↗ maximum ↘ $p_2(H_2)>0$ | décroît vers $0$ |

Le nœud intérieur de l'état 2 est à $z=(\varepsilon_2-\varepsilon_1)\ell_g\simeq10{,}3\ \mu\mathrm m$. Contrairement à la densité classique, **la densité quantique s'annule au miroir, reste finie au sommet classique et présente une queue dans la région $z>H_n$**.

## II.D — Spectroscopie résonante gravitationnelle

## II.D.1) Niveaux d'énergie dans le guide à neutrons

### Q19
#### Solution

**II.D.1.a)** Le facteur $\exp(i(kx-\omega t))$ décrit une onde plane de matière se propageant horizontalement, d'impulsion $\hbar k$ et d'énergie cinétique $E_x=\hbar^2k^2/(2m)$. Dans l'équation de Schrödinger, le membre temporel fournit l'énergie $E+\hbar\omega$. Le terme de dérivée seconde selon $x$ fournit $E_x=\hbar\omega$ ; il se retranche. Il reste pour $0<z<H$ :

$$\boxed{-\frac{\hbar^2}{2m}\varphi_I''(z)+mgz\,\varphi_I(z)=E\varphi_I(z).}$$

### Q20
#### Solution

**II.D.1.b)** Sans gravité, le potentiel est nul dans $]0,H[$ et les conditions aux deux extrémités sont celles du puits infini. La condition en $0$ donne une solution proportionnelle à $\sin(k_z z)$ ; la condition en $H$ impose $k_zH=n\pi$. D'où

$$\boxed{E_{\infty,n}=\frac{\hbar^2\pi^2 n^2}{2mH^2}\qquad(n\geq1).}$$

### Q21
#### Solution

**II.D.1.c)** Pour $H\ll\ell_g$, la variation de potentiel $mgH$ est négligeable devant l'énergie de confinement $\pi^2\hbar^2/(2mH^2)$. Le fondamental vérifie alors $\varepsilon_1\sim\pi^2(H/\ell_g)^{-2}$ : **la pente en coordonnées logarithmiques est $-2$**. Pour $H\gg\ell_g$, le plafond n'affecte plus le fondamental localisé près du miroir : **$\varepsilon_1\longrightarrow 2{,}34$**.

### Q22
#### Solution

**II.D.1.d)** Pour $H=25{,}5\ \mu\mathrm m$, $H/\ell_g\simeq4{,}35$. Le fondamental est déjà proche du plateau : **$\varepsilon_1$ est de l'ordre de $2{,}3$ à $2{,}4$**. Le tracé de la figure 6 n'est pas lisible dans l'extraction. Une détermination indépendante consiste à intégrer $y''=(\zeta-\varepsilon)y$ avec $y(0)=0$, $y'(0)=1$, puis à chercher le premier zéro de $y(4{,}35)$ en faisant varier $\varepsilon$ : il se trouve entre $2{,}34$ et $2{,}35$.

## II.D.2) Absorption sélective des neutrons dans le guide

### Q23
#### Solution

**II.D.2.a)** Depuis le sommet, la chute sur la hauteur $H_n$ dure $\sqrt{2H_n/g}$. La montée a la même durée, et $v_x$ est constant. Entre deux rebonds :

$$\boxed{L_n=2v_x\sqrt{\frac{2H_n}{g}}.}$$

### Q24
#### Solution

**II.D.2.b)** Les hauteurs données vérifient $H_1<H_2<H<H_3$. Les états de rang $n\geq3$ atteignent l'absorbeur et sont arrêtés. **Seuls les neutrons d'énergie verticale $E_1$ ou $E_2$ sont susceptibles de traverser** ; leur transmission n'est pas certaine à cause de l'absorption par effet tunnel.

### Q25
#### Solution

**II.D.2.c)** L'effet tunnel est la possibilité quantique de franchir une barrière de potentiel de largeur finie alors que l'énergie de la particule est inférieure à la hauteur de la barrière. La fonction d'onde pénètre dans la région classiquement interdite. **Le courant entre la pointe et l'échantillon d'un microscope à effet tunnel** en est un exemple.

### Q26
#### Solution

**II.D.2.d)** Avec $H-H_1=12{,}1\ \mu\mathrm m$ et $\ell_g=5{,}86\ \mu\mathrm m$, la probabilité par passage au sommet vaut

$$\boxed{T_1\simeq\exp\left[-2\left(\frac{H-H_1}{\ell_g}\right)^{3/2}\right]\simeq2{,}66\times10^{-3}.}$$

### Q27
#### Solution

**II.D.2.e)** À chaque nouveau passage, la probabilité conditionnelle de survie est $1-T_1$. Ainsi $P_{p+1}=(1-T_1)P_p$ et $P_0=1$, donc

$$\boxed{P_p=(1-T_1)^p.}$$

### Q28
#### Solution

**II.D.2.f)** Il y a un passage au sommet par distance $L_1$. En lissant le nombre entier de passages, on prend $p\simeq x/L_1$. Comme $\ln(1-T_1)\simeq-T_1$ :

$$\boxed{P(x)\simeq\exp(-x/D_1),\qquad D_1=\frac{L_1}{T_1}.}$$

Avant le développement du logarithme, la longueur exponentielle correspondant aux valeurs discrètes est $-L_1/\ln(1-T_1)$.

### Q29
#### Solution

**II.D.2.g)** La distance entre deux rebonds vaut $L_1=2v_x\sqrt{2H_1/g}\simeq2{,}15\ \mathrm{cm}$. Ainsi

$$\boxed{D_1=\frac{2v_x}{T_1}\sqrt{\frac{2H_1}{g}}\simeq8{,}1\ \mathrm m.}$$

Le guide de longueur $D=15{,}0\ \mathrm{cm}$ ne représente que $0{,}019D_1$, mais environ $4D_2$. Il transmet environ $98\,\%$ du niveau 1 et atténue fortement le niveau 2 ; les niveaux supérieurs sont bloqués. **Le guide sélectionne essentiellement le fondamental.**

## II.D.3) Mesure de l'intensité du champ de pesanteur

### Q30
#### Solution

**II.D.3.a)** Le référentiel du miroir est en translation accélérée par rapport au référentiel terrestre galiléen : il n'est pas galiléen. La force d'inertie d'entraînement est $-ma(t)\vec e_z$. Elle vaut $-(\partial V_{ie}/\partial z)\vec e_z$. En prenant le potentiel nul au miroir :

$$\boxed{V_{ie}(z,t)=ma(t)z.}$$

### Q31
#### Solution

**II.D.3.b)** Notons $\widehat H_0$ le hamiltonien vertical du miroir fixe. Dans l'équation de Schrödinger, les termes de dérivation des phases compensent les termes $\widehat H_0\varphi_j=E_j\varphi_j$. Il reste

$$i\hbar\sum_{j=1,3}\dot c_j e^{-iE_jt/\hbar}\varphi_j
=ma(t)\sum_{j=1,3}c_j e^{-iE_jt/\hbar}z\varphi_j.$$

On multiplie par $\varphi_i e^{iE_it/\hbar}$ et on intègre sur $z\geq0$. Les états réels sont orthonormés et $Z_{31}=Z_{13}$. Avec $\Omega_R=(E_3-E_1)/\hbar$, les deux projections donnent

$$\boxed{i\hbar\dot c_1=ma(t)\left(Z_{11}c_1+Z_{13}e^{-i\Omega_Rt}c_3\right),}$$

$$\boxed{i\hbar\dot c_3=ma(t)\left(Z_{13}e^{i\Omega_Rt}c_1+Z_{33}c_3\right).}$$

### Q32
#### Solution

**II.D.3.c)** Le premier guide prépare approximativement l'état fondamental. À l'entrée du miroir oscillant, on néglige toute autre population et on choisit la phase globale : **$c_1(0)=1$ et $c_3(0)=0$**.

### Q33
#### Solution

**II.D.3.d)** Si $a(t)=0$, les deux dérivées sont nulles : **$c_1(t)=1$ et $c_3(t)=0$**. Le neutron reste dans le fondamental, dont seule la phase évolue. Il n'y a pas de transition.

### Q34
#### Solution

**II.D.3.e)** L'oscillation du miroir couple les niveaux 1 et 3. Leurs populations $|c_1|^2$ et $|c_3|^2$ oscillent en sens opposés, leur somme restant égale à $1$. Le terme de couplage contient notamment une phase de pulsation $\Omega_R-\Omega$. À **$\Omega=\Omega_R$**, ce terme ne se moyenne plus à zéro : **le transfert de population est résonant** et peut être presque complet. Hors résonance, l'amplitude de transfert est réduite. À résonance, augmenter $a_0$ accélère l'échange de population.

### Q35
#### Solution

**II.D.3.f)** Le premier guide transmet surtout l'état 1 ; le second rejette l'état 3 puisque $H_3>H$. Près de $464\ \mathrm{Hz}$, la transition $1\to3$ dépeuple l'état transmis, d'où un **minimum du flux détecté**. Le temps d'interaction $\tau=d/v_x$ est fixé. Quand $a_0$ augmente, la conversion à la sortie est d'abord de plus en plus complète. Au-delà d'un premier maximum de conversion, la population a commencé son retour vers l'état 1 avant la sortie du miroir : le minimum de transmission remonte.

Le creux entre $600$ et $700\ \mathrm{Hz}$ correspond à **une autre résonance, $1\to4$**, vers un état également rejeté par le second guide.

### Q36
#### Solution

**II.D.3.g)** Posons $\Delta\varepsilon=\varepsilon_3-\varepsilon_1=5{,}52-2{,}34=3{,}18$. À résonance, $2\pi\hbar f_R=\Delta\varepsilon\,\varepsilon_g$. En remplaçant $\varepsilon_g$ par son expression :

$$g=\sqrt{\frac{2\hbar}{m}}\left(\frac{2\pi f_R}{\Delta\varepsilon}\right)^{3/2}.$$

Pour $f_R=464\ \mathrm{Hz}$, on trouve $9{,}84\ \mathrm{m\,s^{-2}}$ avec la valeur fournie de $\hbar$. En propageant la seule incertitude donnée, $u(g)/g=3u(f_R)/(2f_R)$, soit $u(g)\simeq0{,}032\ \mathrm{m\,s^{-2}}$. Ainsi,

$$\boxed{g=(9{,}84\pm0{,}03)\ \mathrm{m\,s^{-2}}.}$$

### Q37
#### Solution

**II.D.3.h)** Pour un déplacement sinusoïdal d'amplitude $A_m$, l'accélération a pour amplitude $\Omega^2A_m$. À résonance :

$$\boxed{A_m=\frac{a_0}{(2\pi f_R)^2}=7{,}18\times10^{-7}\ \mathrm m=0{,}718\ \mu\mathrm m.}$$

C'est un déplacement submicrométrique, environ $0{,}12\ell_g$, très petit devant la hauteur du guide.

### Q38
#### Solution

**II.D.3.i)** Sur le premier creux de la figure 9, il faut relever les deux fréquences à mi-profondeur et prendre leur différence $\Delta f$. La relation du formulaire donne

$$\boxed{\tau_{\mathrm{spectre}}\sim\frac{2\pi}{\Delta\omega}=\frac{1}{\Delta f}.}$$

Le texte situe le creux entre $400$ et $500\ \mathrm{Hz}$ sans restituer ses intersections à mi-profondeur ; cette plage n'est pas une mesure de sa largeur. La comparaison cinématique donne

$$\boxed{\tau_{\mathrm{cin}}=\frac d{v_x}=\frac{0{,}200}{6{,}50}\ \mathrm s=30{,}8\ \mathrm{ms}.}$$

La largeur attendue est donc de l'ordre de $32{,}5\ \mathrm{Hz}$. La durée déduite **indépendamment** du tracé ne peut pas être chiffrée sur l'extraction fournie.

## Bilan

La traînée repousse l'altitude de départ nécessaire au saut sonique de quelques kilomètres à plusieurs dizaines de kilomètres. Pour le neutron, l'échelle de hauteur est au contraire de $5{,}86\ \mu\mathrm m$. Le miroir fixe quantifie l'énergie verticale, les guides sélectionnent le fondamental et le miroir oscillant permet de mesurer un écart de niveaux. La fréquence de la transition $1\to3$ conduit à $g=(9{,}84\pm0{,}03)\ \mathrm{m\,s^{-2}}$ dans le modèle du sujet.
