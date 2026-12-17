# Centrale-Supélec TSI — Physique-chimie 1 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/699cacfc6c8ffa7fbd908b169eaa02759aa96051#diff-134057373f72cf53aedcbc42c13ebc448dd18954794685a4e8b092c28ca36ea2) |

## Présentation du sujet

L'épreuve, d'une durée de 4 heures avec calculatrice autorisée, suit la conversion d'énergie dans le projet KRUSTY. Les 53 questions portent successivement sur le cœur du réacteur (Q1–Q14), le sodium utilisé pour transporter la chaleur (Q15–Q29), le moteur Stirling (Q30–Q40) et la conversion du travail en électricité (Q41–Q53).

## Partie I — Le cœur du réacteur

### I.A — Présentation du dispositif

### Q1
#### Solution
Une centrale terrestre à vapeur doit évacuer, au condenseur, une importante puissance thermique, souvent grâce à l'eau d'un fleuve ou de la mer, ou à une tour de refroidissement. Mars ne dispose pas en surface d'une telle réserve d'eau liquide accessible, et son atmosphère ténue se prête mal au refroidissement par convection. **C'est le dispositif usuel de refroidissement qui n'est pas directement transposable**, et non la fission qui serait impossible sur Mars.

### Q2
#### Solution
Le volume d'uranium est $V_{\mathrm U}=m/\rho$. En répartissant uniformément la puissance thermique dans ce volume :

$$\boxed{P_v=\frac{\rho P}{m}}$$

Avec $P=4{,}0\times10^3\ \mathrm W$, $m=28\ \mathrm{kg}$ et $\rho=19{,}1\times10^3\ \mathrm{kg\,m^{-3}}$, on obtient **$P_v\simeq2{,}7\times10^6\ \mathrm{W\,m^{-3}}$**.

### I.B — La température du cœur

### Q3
#### Solution
$\Phi(r)$ est compté positivement vers les rayons croissants. Pendant $\mathrm dt$ :

- $\mathrm dH$ est la variation d'enthalpie de la couronne ;
- $\Phi(r)\,\mathrm dt$ est l'énergie qui entre par sa face intérieure ;
- $-\Phi(r+\mathrm dr)\,\mathrm dt$ est la contribution du flux sortant par sa face extérieure ;
- $P_v\,2\pi rh\,\mathrm dr\,\mathrm dt$ est l'énergie produite dans la couronne, de volume $2\pi rh\,\mathrm dr$ au premier ordre.

### Q4
#### Solution
En régime stationnaire, $\mathrm dH=0$. La différence des flux sortant et entrant est donc égale à la puissance produite dans la couronne. En divisant par $\mathrm dr$ et en passant à la limite :

$$\boxed{\frac{\mathrm d\Phi}{\mathrm dr}=2\pi hP_v r}$$

### Q5
#### Solution
L'intégration par rapport à $r$, à $P_v$ et $h$ constants, donne

$$\boxed{\Phi(r)=\pi hP_v r^2+A}$$

où $A$ est une constante ayant la dimension d'une puissance.

### Q6
#### Solution
La loi de Fourier relie la densité de flux thermique au gradient de température :

$$\boxed{\vec j_{\mathrm{th}}=-\lambda\,\overrightarrow{\mathrm{grad}}\,T}$$

Pour $\lambda>0$, la chaleur se propage par conduction vers les températures décroissantes.

### Q7
#### Solution
Par invariance, $T$ ne dépend que de $r$. La densité de flux est radiale et sa composante suivant $\vec e_r$ est uniforme sur la surface latérale de rayon $r$ et de hauteur $h$. Son flux sortant vaut

$$\boxed{\Phi(r)=-2\pi rh\lambda\,\frac{\mathrm dT}{\mathrm dr}}$$

### Q8
#### Solution
En identifiant les expressions de Q5 et Q7 :

$$\frac{\mathrm dT}{\mathrm dr}=-\frac{A}{2\pi h\lambda r}-\frac{P_v}{2\lambda}r$$

Une intégration donne, avec la convention de l'énoncé,

$$\boxed{T(r)=-\frac{A}{2\pi h\lambda}\ln r-\frac{P_v}{4\lambda}r^2+B}$$

Rigoureusement, le logarithme porte sur $r/r_*$, où $r_*$ est une longueur de référence ; son choix est absorbé dans la constante $B$.

### Q9
#### Solution
Dans le modèle, la barre centrale ne produit pas de chaleur et n'en évacue pas par ses extrémités. En régime permanent, son enthalpie est constante : le bilan sur la barre impose **$\Phi(R_1)=0$**. Par Q5,

$$\boxed{A=-\pi hP_v R_1^2}$$

### Q10
#### Solution
Avec cette valeur de $A$, le gradient dans l'uranium est

$$\frac{\mathrm dT}{\mathrm dr}=\frac{P_v}{2\lambda}\left(\frac{R_1^2}{r}-r\right)$$

En intégrant de $R_2$ à $R_1$ :

$$\boxed{T(R_1)=T(R_2)+\frac{P_v}{4\lambda}\left[R_2^2-R_1^2-2R_1^2\ln\!\left(\frac{R_2}{R_1}\right)\right]}$$

### Q11
#### Solution
Avec les rayons en mètres, le crochet de Q10 vaut $(0{,}20)^2-(0{,}10)^2-2(0{,}10)^2\ln 2$, soit $0{,}01614\ \mathrm{m^2}$. En prenant $P_v=2{,}7\times10^6\ \mathrm{W\,m^{-3}}$ et $\lambda=27{,}6\ \mathrm{W\,m^{-1}\,K^{-1}}$, on trouve un écart d'environ $395\ \mathrm K$. Ainsi,

$$\boxed{T(R_1)\simeq1\,195\ {}^\circ\mathrm C}$$

### Q12
#### Solution
Le bilan de Q9 s'applique à **tout cylindre coaxial intérieur à la barre** : il n'y a ni source interne ni flux axial, donc aucun flux radial en régime permanent. Par la loi de Fourier, il n'y a pas de gradient de température dans la barre. **Sa température est uniforme et vaut $T(R_1)$**, en supposant le contact thermique parfait.

### Q13
#### Solution
La température de la barre, voisine de $1\,200\ {}^\circ\mathrm C$, reste inférieure à sa température de fusion de $2\,350\ {}^\circ\mathrm C$. **L'hypothèse d'une barre de carbure de bore solide est thermiquement cohérente dans ce modèle.** Cette comparaison ne valide pas à elle seule le comportement de tout le réacteur.

### I.C — Durée de vie du réacteur

### Q14
#### Solution
La masse d'uranium 235 est $m_{235}=0{,}20m=5{,}6\ \mathrm{kg}$. Avec $M=0{,}235\ \mathrm{kg\,mol^{-1}}$, le nombre de noyaux fissiles et l'énergie disponible par noyau sont :

$$N_{235}=\frac{m_{235}}{M}\mathcal N_A\simeq1{,}43\times10^{25}$$

$$\varepsilon=200\times10^6\times1{,}6\times10^{-19}\ \mathrm J=3{,}2\times10^{-11}\ \mathrm J$$

La réserve thermique correspondante est d'environ $4{,}6\times10^{14}\ \mathrm J$. À puissance thermique constante $P$ :

$$\boxed{t_{\mathrm{id}}=\frac{0{,}20m\,\mathcal N_A\,\varepsilon}{MP}\simeq 1{,}15\times10^{11}\ \mathrm s}$$

Cela représente **environ $3{,}6\times10^3$ ans**, bien davantage que les durées de mission citées. C'est une limite énergétique idéale : elle suppose la fission de tout l'uranium 235 à puissance constante, sans limitation par le combustible réellement utilisable ni par la durée de service des composants.

## Partie II — Quelques aspects de la chimie du sodium

### II.A — L'élément sodium

### Q15
#### Solution
Pour ${}^{23}_{11}\mathrm{Na}$, le numéro atomique est 11 et le nombre de nucléons 23. L'atome neutre possède **12 neutrons, 11 protons et 11 électrons**.

### Q16
#### Solution
Le remplissage des sous-couches dans l'état fondamental avec 11 électrons donne

$$\boxed{1s^2\,2s^2\,2p^6\,3s^1}$$

### Q17
#### Solution
Le plus grand nombre quantique principal occupé est 3 : le sodium est en **troisième période**. Sa configuration externe $3s^1$ le place dans le **groupe 1, bloc $s$**.

### Q18
#### Solution
Le sodium est un **métal alcalin**. Ces métaux sont réducteurs : ils cèdent facilement leur unique électron de valence.

### Q19
#### Solution
La perte de l'électron $3s$ donne la configuration électronique du néon, à couche externe saturée. L'ion usuel est **$\mathrm{Na^+}$**.

### II.B — La réaction du sodium avec l'eau

### Q20
#### Solution
La conservation des éléments et de la charge conduit à

$$\boxed{2\,\mathrm{Na}_{(s)}+2\,\mathrm{H_2O}_{(l)}\longrightarrow 2\,\mathrm{Na}^{+}_{(aq)}+2\,\mathrm{HO}^{-}_{(aq)}+\mathrm{H_2}_{(g)}}$$

### Q21
#### Solution
La loi de Hess donne la somme des enthalpies standard de formation des produits moins celle des réactifs, pondérées par leurs coefficients. Celles de $\mathrm{Na}_{(s)}$ et de $\mathrm{H_2}_{(g)}$ sont nulles. Pour l'équation de Q20 :

$$\Delta_r H^\circ=2[-239{,}7-229{,}9-(-285{,}8)]\ \mathrm{kJ\,mol^{-1}}$$

$$\boxed{\Delta_r H^\circ=-367{,}6\ \mathrm{kJ\,mol^{-1}}}$$

La réaction est **exothermique** ; elle libère $183{,}8\ \mathrm{kJ}$ par mole de sodium consommée.

### Q22
#### Solution
Pour la formation d'eau liquide :

$$\boxed{2\,\mathrm{H_2}_{(g)}+\mathrm{O_2}_{(g)}\longrightarrow 2\,\mathrm{H_2O}_{(l)}}$$

### Q23
#### Solution
Pour Q22, le dioxygène capte quatre électrons, fournis par deux molécules de dihydrogène. Posons $\Delta E^\circ=E^\circ(\mathrm{O_2/H_2O})-E^\circ(\mathrm{H_2O/H_2})$. Par différence des relations de Nernst, l'écart de potentiel des deux couples est $\Delta E^\circ-(RT/4\mathcal F)\ln Q_r$, où $Q_r$ est le quotient de réaction. Cet écart s'annule à l'équilibre, où $Q_r=K^\circ$. Ainsi,

$$\boxed{K^\circ=\exp\!\left(\frac{4\mathcal F\,[E^\circ(\mathrm{O_2/H_2O})-E^\circ(\mathrm{H_2O/H_2})]}{RT}\right)}$$

Avec l'approximation $RT\ln(10)/\mathcal F\simeq0{,}06\ \mathrm V$ fournie, $\log_{10}K^\circ\simeq4(1{,}23-0{,}00)/0{,}06=82$, soit **$K^\circ\simeq10^{82}$** pour l'écriture de Q22.

### Q24
#### Solution
Pour Q22, la loi de Hess donne $\Delta_rH^\circ=2\Delta_fH^\circ(\mathrm{H_2O}_{(l)})$, soit $-571{,}6\ \mathrm{kJ\,mol^{-1}}$ à 293 K. La relation de Van't Hoff donne donc $\mathrm d\ln K^\circ/\mathrm dT<0$. **La constante décroît lorsque la température augmente**, tant que l'enthalpie de réaction reste négative.

### II.C — Le sodium dans des cristaux ioniques

### Q25
#### Solution
Dans la figure 6, les ions oxyde occupent les huit sommets et les six centres de faces. Un sommet est partagé entre huit mailles et une face entre deux, ce qui donne $8\times\frac18+6\times\frac12=4$ ions $\mathrm{O^{2-}}$ par maille. Les huit ions $\mathrm{Na^+}$ sont à l'intérieur et comptent chacun pour un. Le rapport est donc de deux ions sodium par ion oxyde, d'où **$\mathrm{Na_2O}$**.

### Q26
#### Solution
Le chlorure de sodium est le **sel de table**, utilisé notamment pour assaisonner les aliments.

### Q27
#### Solution
Pour $\mathrm{NaCl}_{(s)}\rightleftharpoons\mathrm{Na^+}_{(aq)}+\mathrm{Cl^-}_{(aq)}$, supposons la mole entièrement dissoute. Les deux concentrations seraient voisines de $1\ \mathrm{mol\,L^{-1}}$. En assimilant les activités aux concentrations rapportées à $c^\circ=1\ \mathrm{mol\,L^{-1}}$, le produit ionique serait voisin de 1, inférieur à $K_s=33$. La solution resterait non saturée : **la dissolution est totale**.

### II.D — Fabrication industrielle du sodium liquide

### Q28
#### Solution
Dans le bain de sel fondu :

$$\boxed{\mathrm{Na}^{+}_{(\mathrm{bain})}+e^-\longrightarrow\mathrm{Na}_{(l)}}$$

C'est un gain d'électron, donc une **réduction à la cathode**.

### Q29
#### Solution
À l'autre électrode, les ions chlorure cèdent des électrons :

$$\boxed{2\,\mathrm{Cl}^{-}_{(\mathrm{bain})}\longrightarrow\mathrm{Cl_2}_{(g)}+2e^-}$$

Il s'agit d'une **oxydation à l'anode**. Le gaz verdâtre est le **dichlore**.

## Partie III — Le moteur Stirling

### III.A — Description du moteur

### Q30
#### Solution
Sur la figure B, la flèche de la branche haute indique une détente vers les volumes croissants et celle de la branche basse une compression. Le cycle se parcourt donc dans le **sens horaire** dans le plan d'abscisse $V$ et d'ordonnée $p$. Le travail indiqué fourni par le gaz, $\oint p\,\mathrm dV$, est positif : **le cycle est moteur**.

### Q31
#### Solution
Le travail net fourni est l'aire intérieure à la boucle :

$$\boxed{W_{\mathrm{fourni}}=\int_{V_{\min}}^{V_{\max}}\big[p_{\text{détente}}(V)-p_{\text{compression}}(V)\big]\,\mathrm dV}$$

Un petit carreau de la figure B mesure $10^{-4}\ \mathrm{m^3}$ de large et $10^5\ \mathrm{Pa}$ de haut, soit $10\ \mathrm J$. La boucle couvre environ 13,5 petits carreaux, en tenant compte des carreaux partiels. Le travail fourni est donc **d'environ $135\ \mathrm J$ par cycle**.

### III.B — Modélisation du cycle

### Q32
#### Solution
Les points à placer sur la figure B sont :

| État | Volume | Pression |
|---|---|---|
| 1 | $V_1$ | $nRT_1/V_1$ |
| 2 | $V_2$ | $nRT_1/V_2$ |
| 3 | $V_2$ | $nRT_3/V_2$ |
| 4 | $V_1$ | $nRT_3/V_1$ |

**Tracer** $1\to2$ vers la gauche sur l'hyperbole froide, $2\to3$ verticalement vers le haut, $3\to4$ vers la droite sur l'hyperbole chaude et $4\to1$ verticalement vers le bas. L'hyperbole chaude est au-dessus de l'hyperbole froide.

Sur la figure B, placer les isochores à $V_2\simeq2{,}2\times10^{-3}\ \mathrm{m^3}$ et $V_1\simeq2{,}8\times10^{-3}\ \mathrm{m^3}$. L'allure du cycle est donnée ci-dessous, sans échelle.

```text
p
↑
│   3 ●╲
│     ↑ ╲
│     │  ╲____ → ____● 4
│     │              ↓
│   2 ●╲             │
│       ╲_____ ← ____● 1
└─────┴──────────────┴──→ V
      V₂             V₁
```

### Q33
#### Solution
Avec la convention du travail reçu, la compression isotherme réversible donne

$$W_{12}=-\int_{V_1}^{V_2}\frac{nRT_1}{V}\,\mathrm dV$$

Ainsi, puisque $r=V_1/V_2>1$ :

$$\boxed{W_{12}=nRT_1\ln r>0}$$

L'énergie interne du gaz parfait est constante sur l'isotherme. Par le premier principe, $Q_{12}=-W_{12}$, soit

$$\boxed{Q_{12}=-nRT_1\ln r<0}$$

### Q34
#### Solution
À volume constant, le travail de pression est nul. La chaleur reçue est la variation d'énergie interne $C_V(T_3-T_1)$ :

$$\boxed{Q_{23}=\frac{nR}{\gamma-1}(T_3-T_1)>0}$$

### Q35
#### Solution
Sur l'isotherme chaude, l'intégrale de $-nRT_3\,\mathrm dV/V$ va de $V_2$ à $V_1$. D'où

$$\boxed{W_{34}=-nRT_3\ln r<0}$$

Comme $\Delta U_{34}=0$, on obtient

$$\boxed{Q_{34}=nRT_3\ln r>0}$$

### Q36
#### Solution
À volume constant, le gaz ne reçoit aucun travail. Le refroidissement donne

$$\boxed{Q_{41}=\frac{nR}{\gamma-1}(T_1-T_3)<0}$$

Cette chaleur est l'opposée de $Q_{23}$.

### III.C — Rendement du moteur

### Q37
#### Solution
Sans régénération, le rendement est le rapport du travail net fourni à la chaleur reçue de l'extérieur pendant les deux phases de chauffage. Le travail fourni vaut $-(W_{12}+W_{34})=nR(T_3-T_1)\ln r$. La chaleur à fournir est $Q_{23}+Q_{34}$. Ainsi,

$$\boxed{\eta=\frac{(T_3-T_1)\ln r}{T_3\ln r+\dfrac{T_3-T_1}{\gamma-1}}}$$

### Q38
#### Solution
Le rendement de Carnot est le rendement maximal d'un moteur ditherme entre deux thermostats. Pour le moteur réversible, les chaleurs reçues vérifient $Q_{\mathrm{chaud}}/T_3+Q_{\mathrm{froid}}/T_1=0$. Le premier principe sur le cycle donne alors, avec les températures absolues,

$$\boxed{\eta_{\mathrm C}=1-\frac{T_1}{T_3}}$$

### Q39
#### Solution
Un régénérateur idéal rend au gaz, en $2\to3$, toute la chaleur stockée en $4\to1$. Le travail du cycle ne change pas, mais la seule chaleur prélevée à la source chaude extérieure est désormais $Q_{34}$. Donc

$$\boxed{\eta_{\text{rég}}=\frac{nR(T_3-T_1)\ln r}{nRT_3\ln r}=1-\frac{T_1}{T_3}}$$

**Le rendement atteint celui de Carnot.**

### Q40
#### Solution
Avec $T_3=913{,}15\ \mathrm K$ et $T_1=333{,}15\ \mathrm K$, on trouve $\eta_{\mathrm C}\simeq0{,}635$. Le rendement réel est compris entre $0{,}30\eta_{\mathrm C}$ et $0{,}50\eta_{\mathrm C}$. La conversion mécanique-électrique étant supposée parfaite, $P_{\mathrm{chaud}}=P_{\text{élec}}/\eta_{\text{réel}}$. Pour les deux moteurs ensemble :

$$\frac{180\ \mathrm W}{0{,}50\eta_{\mathrm C}}\le P_{\mathrm{chaud}}\le\frac{180\ \mathrm W}{0{,}30\eta_{\mathrm C}}$$

Il faut **environ 570 à 945 W thermiques**, soit environ **$0{,}71\ \mathrm{kW}$** si l'on retient $40\,\%$ du rendement de Carnot.

## Partie IV — Un modèle simplifié de génératrice linéaire : le rail de Laplace

### IV.A — Présentation du système

### Q41
#### Solution
Au départ, il n'y a ni courant induit ni freinage. La tige accélère sous l'action de la force appliquée. Puis le courant induit crée, conformément à la loi de Lenz, une force opposée au mouvement, qui augmente avec la vitesse. **La vitesse doit croître puis tendre vers une valeur limite** pour laquelle les forces se compensent.

### Q42
#### Solution
Si le courant algébrique $i$ est orienté de $M$ vers $N$, la force exercée sur la barre rectiligne dans un champ uniforme est

$$\boxed{\vec F_{\mathrm L}=i\,\overrightarrow{MN}\times\vec B}$$

Le vecteur longueur doit toujours être orienté dans le sens de référence du courant.

### Q43
#### Solution
Quand la tige avance, l'aire du circuit augmente et le flux du champ orienté vers $+\vec e_z$ augmente. D'après la loi de Lenz, le courant induit crée un champ vers $-\vec e_z$ à travers la boucle. Il circule donc dans le sens horaire vu depuis $+Oz$.

**Sur la barre, la f.é.m. et le courant sont orientés de $N$ vers $M$.** Ce sens est pris comme référence positive pour la suite. La force de Laplace donnée par Q42 est alors dirigée vers la gauche, suivant $-\vec e_x$.

```text
     ┌──────→───────● N
     ↑              │
    [R]       F_L ← │   ↓ e(t)   ↓ i(t)
     │              │
     └──────←───────● M
```

### IV.B — Étude temporelle

### Q44
#### Solution
Le sens choisi pour le courant correspond à la normale $-\vec e_z$ pour le flux magnétique. L'aire $S$ augmente à la vitesse $\mathrm dS/\mathrm dt=Lv$. Avec $\Phi_B=-BS$, la loi de Faraday donne

$$\boxed{e(t)=BLv(t)}$$

### Q45
#### Solution
Sans auto-induction, la loi des mailles s'écrit

$$\boxed{e(t)=Ri(t)}$$

### Q46
#### Solution
Le vecteur longueur dans le sens positif du courant est ici $\overrightarrow{NM}=-L\vec e_y$. La composante de la force de Laplace vaut donc $-BLi$ sur $Ox$. La deuxième loi de Newton donne

$$\boxed{m\dot v(t)=F-BLi(t)}$$

### Q47
#### Solution
En substituant $i=BLv/R$ dans l'équation mécanique :

$$\boxed{\dot v+\frac{B^2L^2}{Rm}\,v=\frac{F}{m}}$$

### Q48
#### Solution
Dans Q47, le terme proportionnel à $v$ a la dimension d'une accélération. Son coefficient est donc l'inverse d'un temps :

$$\boxed{\left[\frac{Rm}{B^2L^2}\right]=\mathsf T}$$

L'unité SI est la seconde.

### Q49
#### Solution
Posons $\tau=Rm/(B^2L^2)$ et $v_\infty=FR/(B^2L^2)$. La solution est la somme de $v_\infty$ et d'un terme proportionnel à $\exp(-t/\tau)$. La condition $v(0)=0$ fixe ce terme :

$$\boxed{v(t)=v_\infty\big(1-\mathrm e^{-t/\tau}\big)}$$

```text
v/v∞
1     │ - - - - - - - - - - - - - - - - -   asymptote
      │                           · · · ·
      │                   · · · ·
      │             · · ·
0,632 │          ●
      │       ·  :
      │     ·    :
      │   ·      :
      │ ·        :
0     ●──────────┼───────────────────────→ t
                 τ
```

La tangente à l'origine, de pente $F/m$ sur le graphe de $v$, coupe l'asymptote à l'abscisse $\tau$. La croissance vers une vitesse limite est **conforme à Q41**.

### IV.C — Bilan de puissance

### Q50
#### Solution
Le produit scalaire de la force de Laplace par la vitesse donne

$$\boxed{\mathcal P_{\mathrm L}=-BL\,i(t)v(t)}$$

Cette puissance est négative lorsque la tige se déplace sous l'action de l'opérateur.

### Q51
#### Solution
La puissance dissipée par effet Joule est $Ri^2$. Comme $Ri=BLv$ :

$$\boxed{\mathcal P_{\mathrm J}=BL\,i(t)v(t)}$$

Ainsi, **$\mathcal P_{\mathrm J}=-\mathcal P_{\mathrm L}$** : la puissance mécanique prélevée à la tige par le freinage est convertie en puissance électrique, ici dissipée dans la résistance.

### Q52
#### Solution
La force de l'opérateur est colinéaire à la vitesse et de même sens :

$$\boxed{\mathcal P_{\mathrm{op}}=Fv(t)}$$

### Q53
#### Solution
En multipliant l'équation mécanique par $v$, le terme inertiel devient $mv\dot v=\mathrm d(mv^2/2)/\mathrm dt$. Il vient

$$\boxed{\mathcal P_{\mathrm{op}}=\frac{\mathrm d}{\mathrm dt}\left(\frac12 mv^2\right)+\mathcal P_{\mathrm J}}$$

La puissance fournie augmente l'énergie cinétique de la barre et alimente la dissipation électrique. **À vitesse limite, toute la puissance fournie est dissipée dans $R$.**

## Bilan

Le modèle thermique donne une face intérieure à environ $1\,200\ {}^\circ\mathrm C$, sans fusion du carbure de bore. Le modèle de Stirling distingue la chaleur fournie par la source de celle que peut restituer un régénérateur ; la puissance chaude des deux moteurs testés est de l'ordre de $0{,}7\ \mathrm{kW}$, et non de $4\ \mathrm{kW}$. Enfin, le rail de Laplace relie directement le freinage mécanique à la puissance électrique convertie : leurs puissances sont opposées dans le bilan de la tige et du circuit.
