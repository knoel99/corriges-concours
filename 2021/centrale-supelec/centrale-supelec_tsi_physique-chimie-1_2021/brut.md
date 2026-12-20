# Centrale-Supélec TSI — Physique-chimie 1 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | Claude Sonnet 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/899b4d9b942f0f531c0411479c97c21c72c3a6b5#diff-86614d6c28cd133c867a03f1957af8e4c5ef06f9d0e2fb11cd91b056cebb6c64) |

## Présentation du sujet

L'épreuve, d'une durée de 4 h avec calculatrice autorisée, porte sur la gestion d'un digesteur anaérobie et la valorisation du méthane. Les trois parties sont indépendantes : mesure et régulation du pH (Q1–Q19), cinétique d'hydrolyse du substrat (Q20–Q24), combustion et cogénération (Q25–Q46).

Trois lectures graphiques du sujet servent aux applications numériques : la figure 4 (signal sinusoïdal de moyenne $0{,}20\ \mathrm{mV}$, d'amplitude $0{,}05\ \mathrm{mV}$ et de période $0{,}20\ \mathrm s$), la figure 8 (droite issue de l'origine qui atteint $-1{,}2$ à $100\ \mathrm h$) et le diagramme $(h,\log P)$ de la figure A, où des pointillés repèrent $h_1\simeq h_2\simeq111$, $h_4\simeq1592$ et $h_3\simeq2648\ \mathrm{kJ\,kg^{-1}}$.

## Partie I — Étude de l’indicateur de suivi pH-métrique et de la régulation du pH

### I.A — Modélisation du pH-mètre

### Q1
#### Solution

Le voltmètre ferme le circuit. Le courant vaut $i=E/(r+R_V)$ et la tension mesurée est celle aux bornes de $R_V$ :

$$\boxed{e=\frac{R_V}{r+R_V}E}$$

Avec les résistances indiquées, $e=E/11$, soit **$0{,}018\ \mathrm{mV}$**, ou $18\ \mathrm{\mu V}$.

### Q2
#### Solution

L'erreur relative sur la mesure de la f.é.m. est

$$\frac{|E-e|}{|E|}=\frac{r}{r+R'_V}.$$

Pour qu'elle soit strictement inférieure à $0{,}10$, il faut **$R'_V>9r$**, soit **$R'_V>90\ \mathrm{M\Omega}$**. À la valeur limite de $90\ \mathrm{M\Omega}$, l'erreur vaut exactement 10 %.

### Q3
#### Solution

C'est un **suiveur de tension**. Le courant d'entrée de l'ALI idéal est nul : il n'y a pas de chute de tension dans $r$, donc $V^+=e=E$. La sortie est reliée à l'entrée inverseuse ; en régime linéaire, $V^-=V^+$. Ainsi **$u_1=E$**.

### Q4
#### Solution

Sur la figure 4, le signal oscille entre $0{,}15$ et $0{,}25\ \mathrm{mV}$ : sa valeur moyenne est $0{,}20\ \mathrm{mV}$ et l'amplitude de l'oscillation vaut $(0{,}25-0{,}15)/2=0{,}050\ \mathrm{mV}$. Les maxima sont espacés de $0{,}20\ \mathrm s$ (huit périodes en $1{,}6\ \mathrm s$), donc $T\simeq0{,}20\ \mathrm s$ et $f_p=1/T\simeq5\ \mathrm{Hz}$. Ainsi

$$E(t)\simeq0{,}20\ \mathrm{mV}+0{,}050\ \mathrm{mV}\times\cos(2\pi f_pt),$$

et le spectre unilatéral d'amplitude comporte deux raies :

| Fréquence | Amplitude de la raie |
|---|---:|
| $0$ (composante continue) | $0{,}20\ \mathrm{mV}$ |
| $f_p\simeq5\ \mathrm{Hz}$ | $0{,}050\ \mathrm{mV}$ |

Ce sont les valeurs du modèle de Q11 : $E=0{,}20\ \mathrm{mV}$ pour la composante continue et $E/4=0{,}050\ \mathrm{mV}$ pour la sinusoïde.

### I.B — Filtrage linéaire

### Q5
#### Solution

À basse fréquence, le condensateur tend vers un circuit ouvert : le courant tend vers zéro et $u_2$ tend vers $u_1$. À haute fréquence, il tend vers un court-circuit : la tension $u_2$ à ses bornes tend vers zéro. C'est un **passe-bas** : il conserve l'information continue ou lentement variable liée au pH et atténue la perturbation si celle-ci est au-dessus de sa fréquence de coupure.

### Q6
#### Solution

Avec $Z_C=1/(\mathrm j\omega C)$, le diviseur de tension donne

$$\begin{aligned}
H(\mathrm j\omega)&=\frac{Z_C}{R+Z_C}\\
&=\frac{1}{1+\mathrm j\omega RC}.
\end{aligned}$$

On identifie **$H_0=1$** et **$\omega_0=1/(RC)$**.

### Q7
#### Solution

Le module et l'argument de l'inverse de $1+\mathrm jx$ sont respectivement

$$\boxed{G(x)=\frac{1}{\sqrt{1+x^2}}}$$

$$\boxed{\varphi(x)=-\arctan x}$$

### Q8
#### Solution

La coupure conventionnelle à $-3\ \mathrm{dB}$ correspond à $G(x_c)=G(0)/\sqrt{2}$. Il vient $1+x_c^2=2$, donc **$x_c=1$** et $\omega_c=\omega_0$.

### Q9
#### Solution

Le gain en décibels vaut

$$\boxed{G_{\mathrm{dB}}(x)=-10\log_{10}(1+x^2)}.$$

- Pour $x\to0$, $G_{\mathrm{dB}}(x)\sim-10x^2/\ln 10$ : l'asymptote est **$0\ \mathrm{dB}$**.
- Pour $x\to+\infty$, $G_{\mathrm{dB}}(x)\sim-20\log_{10}x$ : la pente est **$-20\ \mathrm{dB}$ par décade**.

### Q10
#### Solution

Sur l'axe horizontal $X=\log_{10}x$, tracer les asymptotes de gain $0$ pour $X<0$ et $-20X$ pour $X>0$. La courbe réelle passe sous leur intersection. La phase décroît continûment de $0^\circ$ à $-90^\circ$. Les points suivants fixent les deux tracés :

| $X$ | $x$ | $G_{\mathrm{dB}}$ (dB) | $\varphi$ |
|---:|---:|---:|---:|
| $-1$ | $0{,}1$ | $-0{,}043$ | $-5{,}7^\circ$ |
| $0$ | $1$ | $-3{,}01$ | $-45^\circ$ |
| $1$ | $10$ | $-20{,}04$ | $-84{,}3^\circ$ |

### Q11
#### Solution

La composante continue est multipliée par $H(0)=1$. La sinusoïde conserve sa pulsation ; son amplitude est multipliée par $G(10)$ et sa phase augmentée de $\varphi(10)$. Ainsi,

$$\begin{aligned}
A_1&=E,\\
A_2&=\frac{E}{4\sqrt{101}},\\
\omega_2&=10\omega_0,\\
\psi_2&=-\arctan 10.
\end{aligned}$$

Numériquement : **$A_1=0{,}20\ \mathrm{mV}$**, **$A_2\simeq5{,}0\ \mathrm{\mu V}$**, **$\psi_2\simeq-1{,}47\ \mathrm{rad}$**, soit $-84{,}3^\circ$. Le filtre conserve la moyenne et divise l'amplitude de l'ondulation par environ dix, sans l'annuler.

### I.C — Régulation du pH

### I.C.1) Les solutions régulatrices

### Q12
#### Solution

Une solution d'acide chlorhydrique contient des ions **$\mathrm{H_3O^+}$ et $\mathrm{Cl^-}$**. L'apport d'ions oxonium abaisse le pH.

### Q13
#### Solution

Une solution d'hydroxyde de sodium contient des ions **$\mathrm{Na^+}$ et $\mathrm{OH^-}$**. L'apport d'ions hydroxyde augmente le pH.

### I.C.2) Comparateur simple

### Q14
#### Solution

L'ALI fonctionne **en comparateur, en régime saturé** hors du seuil. Il n'y a pas de contre-réaction négative imposant le régime linéaire. Le signe de $V^+-V^-$ fixe la saturation de sortie.

### Q15
#### Solution

L'entrée non inverseuse est à $U_r$ et l'entrée inverseuse à $u_2$. La caractéristique est donc un **échelon descendant** :

$$s(u_2)=
\begin{cases}
+U_s & \text{si }u_2<U_r,\\
-U_s & \text{si }u_2>U_r.
\end{cases}$$

À l'égalité, le modèle de comparaison par le signe ne sélectionne pas de saturation.

### Q16
#### Solution

Le comparateur ne définit **qu'un seul seuil**, et non les deux bornes de la plage de pH. Près de $U_r$, l'ondulation résiduelle de $u_2$ peut provoquer des commutations répétées entre les injections acide et basique. Il peut commander une correction autour d'une consigne, mais ne réalise pas une régulation robuste à deux seuils.

### I.C.3) Comparateur à hystérésis ou trigger de Schmitt

### Q17
#### Solution

Aucun courant n'entre dans la borne non inverseuse. La loi des nœuds donne

$$\frac{U_r-V^+}{R_1}+\frac{s-V^+}{R_2}=0,$$

d'où

$$\boxed{V^+=\frac{R_2U_r+R_1s}{R_1+R_2}}.$$

### Q18
#### Solution

Tant que $s=-U_s$, la sortie bascule vers $+U_s$ lorsque $u_2$ **descend** sous $V^+$. Le seuil correspondant est

$$\boxed{U_{b+}=\frac{R_2U_r-R_1U_s}{R_1+R_2}}.$$

Après ce basculement, $s=+U_s$. Le retour vers $-U_s$ a lieu lorsque $u_2$ **monte** au-dessus du nouveau seuil

$$\boxed{U_{b-}=\frac{R_2U_r+R_1U_s}{R_1+R_2}}.$$

### Q19
#### Solution

La caractéristique est une **boucle d'hystérésis inverseuse** :

| Parcours de $u_2$ | Branche suivie | Basculement |
|---|---|---|
| Croissant depuis les faibles tensions | $s=+U_s$ | Descente à $-U_s$ en $U_{b-}$ |
| Décroissant depuis les fortes tensions | $s=-U_s$ | Montée à $+U_s$ en $U_{b+}$ |

Entre les deux seuils, la sortie conserve son état antérieur. La largeur de la bande est

$$\boxed{U_{b-}-U_{b+}=\frac{2R_1U_s}{R_1+R_2}}.$$

Pour $k>0$, on peut régler le seuil bas à $6{,}8k$ et le seuil haut à $7{,}2k$, commander pH+ en sortie haute et pH− en sortie basse. Une petite fluctuation près de l'un des seuils ne suffit plus à provoquer un aller-retour de la commande.

## Partie II — Étude cinétique de décomposition du substrat dans un digesteur anaérobie

### Q20
#### Solution

Un **catalyseur** accélère une transformation en intervenant dans son mécanisme puis en étant régénéré ; il ne figure pas dans le bilan global. Il offre une voie de **barrière d'activation plus faible** : c'est la grandeur d'activation qui est en jeu, non l'enthalpie libre standard de réaction. Il ne modifie pas la constante d'équilibre à température donnée.

### Q21
#### Solution

À volume constant, la loi d'ordre un s'écrit $\mathrm d[S]/\mathrm dt=-k[S]$. En intégrant entre $0$ et $t$, on obtient $\ln([S](t)/[S]_0)=-kt$, soit

$$\boxed{[S](t)=[S]_0\exp(-kt)}.$$

### Q22
#### Solution

En posant $y=\ln([S]/[S]_0)$, la loi de Q21 s'écrit $y=-kt$ : la droite de la figure 8 passe par l'origine et sa pente vaut $-k$. Elle atteint $y\simeq-1{,}2$ pour $t=100\ \mathrm h$. Ainsi

$$\boxed{k=-\frac{y(100\ \mathrm h)-y(0)}{100\ \mathrm h-0}\simeq\frac{1{,}2}{100\ \mathrm h}=1{,}2\times10^{-2}\ \mathrm{h^{-1}}}.$$

Le temps étant gradué en heures, $k$ s'exprime en $\mathrm{h^{-1}}$.

### Q23
#### Solution

Le temps de demi-réaction est la durée pour atteindre la moitié de l'avancement final, à partir d'un avancement initial nul. Pour la consommation totale de $S$ selon le modèle donné, $[S](t_{1/2})=[S]_0/2$. Ainsi,

$$\boxed{t_{1/2}=\frac{\ln 2}{k}}.$$

Avec $k\simeq1{,}2\times10^{-2}\ \mathrm{h^{-1}}$ (Q22), $t_{1/2}\simeq0{,}693/(1{,}2\times10^{-2}\ \mathrm{h^{-1}})\simeq$ **$58\ \mathrm h$**.

### Q24
#### Solution

Tracer l'horizontale d'ordonnée $\ln(1/2)\simeq-0{,}69$ jusqu'à la droite de la figure 8, puis projeter l'intersection sur l'axe des temps : on lit **$t_{1/2}\simeq58\ \mathrm h$**. Cette valeur coïncide avec le $\ln 2/k$ de Q23, à l'incertitude graphique près, ce qui est attendu puisque $k$ a été tiré de la même droite.

## Partie III — Valorisation énergétique des biogaz

### III.A — Combustion du biogaz

### Q25
#### Solution

**Les deux enthalpies standard de formation sont nulles à 298 K.** $\mathrm{O_2(g)}$ et $\mathrm{N_2(g)}$ sont les corps simples dans les états standard de référence respectifs des éléments oxygène et azote.

### Q26
#### Solution

Avec l'eau à l'état gazeux, la somme des coefficients stœchiométriques gazeux des produits est $3$, comme celle des réactifs. Lors d'une compression isotherme du mélange idéal à composition fixée, toutes les pressions partielles sont multipliées par le même facteur, qui se simplifie dans le quotient de réaction. **L'équilibre n'est pas déplacé.**

### Q27
#### Solution

Par la loi de Hess, avec l'eau vapeur,

$$\begin{aligned}
\Delta_r H^\circ(298\ \mathrm K)
&=\Delta_f H^\circ(\mathrm{CO_2})+2\Delta_f H^\circ(\mathrm{H_2O(g)})-\Delta_f H^\circ(\mathrm{CH_4})\\
&=-802{,}2\ \mathrm{kJ\,mol^{-1}}.
\end{aligned}$$

La combustion est exothermique. Une augmentation de température favorise le sens endothermique : **l'équilibre se déplace vers les réactifs**.

### Q28
#### Solution

La quantité initiale de méthane est $n_0=P_0V/(RT)\simeq40{,}4\ \mathrm{mol}$. Pour une combustion totale à pression constante, avec produits ramenés à 298 K et seul travail des forces de pression, $Q_P=\Delta H$. Il vient

$$\boxed{Q_P=n_0\Delta_rH^\circ(298\ \mathrm K)\simeq-32{,}4\ \mathrm{MJ}}.$$

Le signe est négatif car **le système gazeux cède** de l'énergie thermique au milieu extérieur.

### Q29
#### Solution

La température maximale du modèle correspond à une combustion **complète, isobare et adiabatique**, à partir de $T_0=298\ \mathrm K$. On néglige la dissociation et on suppose les capacités thermiques constantes. Pour une mole de méthane et deux moles de dioxygène, notons $a$ la quantité de diazote inerte en moles par mole de méthane. Le bilan enthalpique est

$$0=\Delta_r H^\circ(T_0)+\big[C_{P,m}(\mathrm{CO_2})+2C_{P,m}(\mathrm{H_2O})+aC_{P,m}(\mathrm{N_2})\big](T_{\max}-T_0).$$

Ainsi, avec les capacités thermiques du tableau en $\mathrm{J\,mol^{-1}\,K^{-1}}$,

$$\boxed{T_{\max}=298\ \mathrm K+\frac{802\,200}{110{,}9+28{,}7a}\ \mathrm K}.$$

- **Dans l'air**, comme en Q28, le modèle usuel d'air sec à 20 % de $\mathrm{O_2}$ et 80 % de $\mathrm{N_2}$ en quantité de matière donne $a=8$, donc **$T_{\max}\simeq2{,}65\times10^3\ \mathrm K$**.
- **En dioxygène pur** stœchiométrique, $a=0$, d'où **$T_{\max}\simeq7{,}53\times10^3\ \mathrm K$** dans le même modèle.

La proportion d'air est une hypothèse de modélisation. Ces valeurs, en particulier la seconde, surestiment les températures réelles : les capacités thermiques varient et les produits peuvent se dissocier.

### III.B — Cogénération par centrale à vapeur

### III.B.1) Description du cycle thermodynamique

### Q30
#### Solution

Avec la convention des transferts reçus par le fluide :

- **$Q_c>0$** : la chaudière chauffe et vaporise l'eau ;
- **$Q_f<0$** : le fluide cède de la chaleur dans le condenseur ;
- **$W_t<0$** : le fluide fournit du travail à la turbine.

### Q31
#### Solution

La combustion est **externe** car les gaz de combustion ne sont pas le fluide moteur : ils chauffent l'eau à travers la chaudière. On peut notamment **changer de combustible** sans faire circuler ses produits de combustion dans la turbine. Le cycle de Beau de Rochas d'un moteur à allumage commandé est un exemple de cycle moteur à combustion interne.

### Q32
#### Solution

Le travail utile fourni est $-W_t$ si l'on néglige le travail absorbé par la pompe. L'énergie thermique payante est $Q_c$. Ainsi,

$$\boxed{r=\frac{-W_t}{Q_c}}.$$

### Q33
#### Solution

Sur un cycle, le bilan énergétique, travail de pompe négligé, donne $-W_t=Q_c+Q_f$. Le bilan entropique avec les deux thermostats est

$$0=\frac{Q_c}{T_c}+\frac{Q_f}{T_f}+S_c.$$

En éliminant $Q_f$ dans $r=1+Q_f/Q_c$, on obtient

$$\boxed{r=1-\frac{T_f}{T_c}-\frac{T_f S_c}{Q_c}}.$$

### Q34
#### Solution

Le rendement maximal correspond à $S_c=0$, c'est-à-dire au cycle réversible entre ces deux thermostats :

$$\boxed{r_c=1-\frac{T_f}{T_c}\simeq 50{,}2\,\%}.$$

Les températures utilisées sont $300\ \mathrm K$ et $603\ \mathrm K$.

### III.B.2) Diagramme des frigoristes

### Q35
#### Solution

Sur le diagramme d'abscisse $h$ et d'ordonnée $\log P$, placer et relier les points dans l'ordre suivant :

| État | Construction |
|---|---|
| 1 | Sur la branche de liquide saturé à $P_f=P_{\mathrm{sat}}(T_f)$. |
| 2 | À l'intersection de l'isotherme $300\ \mathrm K$ et de l'isobare $128\ \mathrm{bar}$ ; le trajet $1\to2$ monte presque verticalement. |
| 3 | À droite sur cette isobare, sur la branche de vapeur saturée sèche : $2\to3$ est horizontal. |
| 4 | À l'intersection de l'isentropique passant par 3 et de l'isobare $P_f$, sous la cloche. Revenir horizontalement vers la gauche de 4 à 1. |

Sur la figure A, les pointillés verticaux repèrent **$h_1\simeq h_2\simeq111$, $h_4\simeq1592$ et $h_3\simeq2648$**, en $\mathrm{kJ\,kg^{-1}}$ : les points 1 et 2 ont la même abscisse, car la compression de la pompe change à peine l'enthalpie.

### Q36
#### Solution

En régime stationnaire, sans travail d'arbre dans la chaudière ni variation notable d'énergie cinétique ou potentielle, **$q_c=h_3-h_2$**. Comme $h_2-h_1=w_p$ est négligé au premier ordre,

$$\boxed{q_c\simeq h_3-h_1\simeq2{,}54\ \mathrm{MJ\,kg^{-1}}}.$$

### Q37
#### Solution

La turbine est adiabatique. Le premier principe en écoulement stationnaire donne

$$\boxed{w_t=h_4-h_3\simeq-1056\ \mathrm{kJ\,kg^{-1}}}.$$

Il s'agit du travail **reçu par le fluide**, donc négatif.

### Q38
#### Solution

Pour la compression isentropique d'un liquide quasi incompressible, $\mathrm dh=v_\ell\,\mathrm dP$. Ainsi $w_p\simeq v_\ell(P_2-P_1)$. Avec l'ordre de grandeur usuel $v_\ell\simeq10^{-3}\ \mathrm{m^3\,kg^{-1}}$ pour l'eau liquide et $P_2-P_1\simeq12{,}8\ \mathrm{MPa}$, on trouve $w_p\simeq13\ \mathrm{kJ\,kg^{-1}}$. **Le rapport $|w_p/w_t|$ vaut environ $1{,}2\,\%$**, ce qui justifie l'approximation.

### Q39
#### Solution

$4\to1$ est la **condensation isobare et isotherme**, à $T_f$, de la vapeur encore présente dans le mélange. Elle évacue de la chaleur et fournit à la pompe un liquide, dont la compression demande peu de travail.

### Q40
#### Solution

À $T_f$, l'enthalpie du mélange est la moyenne massique des enthalpies du liquide saturé et de la vapeur saturée. En notant $L_f=\Delta h_v(T_f)$,

$$h_4=(1-x_{v4})h_1+x_{v4}(h_1+L_f).$$

Il s'ensuit

$$\boxed{x_{v4}=\frac{h_4-h_1}{\Delta h_v(T_f)}}.$$

Le numérateur vaut $1592-111=1481\ \mathrm{kJ\,kg^{-1}}$. Sur la figure A, l'isobare basse $P_f\simeq0{,}035\ \mathrm{bar}$ rejoint le bord vapeur de la cloche vers $h\simeq2550\ \mathrm{kJ\,kg^{-1}}$, d'où $L_f=\Delta h_v(T_f)\simeq2550-111\simeq2{,}44\ \mathrm{MJ\,kg^{-1}}$, valeur des tables de l'eau à $300\ \mathrm K$. Ainsi **$x_{v4}\simeq1481/2440\simeq0{,}61$** ; le point 4 est d'ailleurs voisin de la courbe $x=0{,}6$ du diagramme.

### Q41
#### Solution

La pompe et la turbine sont adiabatiques réversibles. Dans la chaudière, le liquide est chauffé de $T_f$ à $T_c$ à l'approximation $T_2\simeq T_f$, puis entièrement vaporisé. Dans le condenseur, seule la masse $mx_{v4}$ change d'état. Ainsi,

$$\begin{aligned}
\Delta S_{1\to2}&=0,\\
\Delta S_{2\to3}&=m c_{\mathrm{eau}}\ln\!\left(\frac{T_c}{T_f}\right)+\frac{m\Delta h_v(T_c)}{T_c},\\
\Delta S_{3\to4}&=0,\\
\Delta S_{4\to1}&=-\frac{mx_{v4}\Delta h_v(T_f)}{T_f}.
\end{aligned}$$

### Q42
#### Solution

L'entropie est une fonction d'état : la somme de ses variations sur le cycle est nulle. En utilisant Q41 et en divisant par $m$,

$$\boxed{x_{v4}=\frac{T_f}{\Delta h_v(T_f)}
\left[c_{\mathrm{eau}}\ln\!\left(\frac{T_c}{T_f}\right)+\frac{\Delta h_v(T_c)}{T_c}\right]}.$$

### Q43
#### Solution

La puissance mécanique reçue **par la turbine** est l'opposé de celle reçue par le fluide :

$$\boxed{P_t=D_{m1}(h_3-h_4)}.$$

Pour $1{,}0\ \mathrm{kg\,s^{-1}}$, le produit vaut $1056\ \mathrm{kW}$, soit **environ $1{,}1\ \mathrm{MW}$**. Cela représente environ 42 % de la puissance thermique fournie en chaudière, moins que le rendement de Carnot.

### III.B.3) Récupération de l’énergie thermique

### Q44
#### Solution

Le condenseur à deux circuits est calorifugé et sans travail d'arbre. La puissance thermique cédée par le fluide de la machine est donc intégralement reçue par l'eau domestique dans le bilan énergétique :

$$\boxed{P_d=D_{m1}(h_4-h_1)}.$$

Le produit vaut $1481\ \mathrm{kW}$, soit **environ $1{,}5\ \mathrm{MW}$** de chaleur à évacuer.

### Q45
#### Solution

Pour l'eau domestique, $P_d=D_d c_{\mathrm{eau}}[T_d(L)-T_d(0)]$. Le débit correspondant au bilan du premier principe est

$$\boxed{D_d=\frac{P_d}{c_{\mathrm{eau}}[T_d(L)-T_d(0)]}\simeq6{,}4\ \mathrm{kg\,s^{-1}}}.$$

On a utilisé un écart de $55\ \mathrm K$. **Limite physique :** la condensation à $300\ \mathrm K$, soit environ $27\,^\circ\mathrm C$, ne permet pas de chauffer passivement l'eau jusqu'à $60\,^\circ\mathrm C$. Le débit calculé est formel ; aucun débit ne rend tous les états indiqués réalisables dans ce seul échangeur.

### Q46
#### Solution

L'énergie utile en cogénération comprend le travail et la chaleur valorisée. Pompe négligée, le bilan idéal donne

$$\begin{aligned}
e_{\mathrm{cogen}}&=\frac{P_t+P_d}{D_{m1}q_c}\\
&\simeq\frac{1056+1481}{2537}.
\end{aligned}$$

Ainsi **$e_{\mathrm{cogen}}\simeq1$, soit 100 %**. Si l'on conserve le travail de pompe, on doit compter la puissance mécanique **nette** ; le même bilan idéal donne alors exactement 1. Il ne s'agit pas d'un rendement de conversion de chaleur en travail. Ce résultat suppose toute la chaleur utilement récupérée ; il ne résout pas l'incompatibilité de températures de Q45.

## Bilan

Le suiveur évite l'erreur de charge de la sonde, le passe-bas atténue l'ondulation et l'hystérésis sépare les deux seuils de commande. L'hydrolyse d'ordre un conduit à une décroissance exponentielle de constante $k\simeq1{,}2\times10^{-2}\ \mathrm{h^{-1}}$, soit $t_{1/2}\simeq58\ \mathrm h$. Enfin, pour le débit de vapeur donné, la centrale fournit environ $1{,}1\ \mathrm{MW}$ mécaniques et rejette environ $1{,}5\ \mathrm{MW}$ thermiques. La quantité de chaleur disponible ne suffit pas à caractériser son usage : il faut aussi vérifier sa température.
