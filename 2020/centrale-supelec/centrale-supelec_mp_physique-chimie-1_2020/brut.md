# Centrale-Supélec MP — Physique-chimie 1 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve, d’une durée de 4 h, suit l’énergie depuis le noyau d’uranium jusqu’à l’arbre des turbines. Les 36 questions portent successivement sur le combustible, la conduction thermique dans un crayon et les bilans d’un circuit eau-vapeur.

Le document réponse contenant les données et le diagramme entropique ne figure pas dans l’extrait. On distingue ci-dessous les résultats déduits du texte, les ordres de grandeur sous hypothèses et les valeurs de contrôle issues des propriétés usuelles de l’eau. Une incohérence entre texte et schéma sur la température de surchauffe est traitée dans les deux conventions.

## Partie I — L’uranium, source d’énergie

**I.A — L’uranium naturel**

**I.A.1) Évolution de la population d’uranium au cours du temps**

### Q1
#### Solution

La probabilité de désintégration pendant $\mathrm dt$ est $\lambda\,\mathrm dt$ au premier ordre. Une probabilité étant sans dimension,

$$\boxed{[\lambda]=\mathrm T^{-1}}$$

L’unité SI est la seconde inverse.

### Q2
#### Solution

Sur les $N(t)$ noyaux présents, le nombre moyen de disparitions pendant $\mathrm dt$ est $\lambda N(t)\,\mathrm dt$. Pour la population moyenne, assimilée à la population observée à l’échelle macroscopique,

$$N(t+\mathrm dt)=N(t)-\lambda N(t)\,\mathrm dt+o(\mathrm dt).$$

Le passage à la dérivée donne

$$\boxed{\frac{\mathrm dN}{\mathrm dt}+\lambda N=0.}$$

### Q3
#### Solution

La solution est $N(t)=N(0)e^{-\lambda t}$. La condition $N(T_{1/2})=N(0)/2$ impose

$$\boxed{\lambda T_{1/2}=\ln 2.}$$

### Q4
#### Solution

En divisant $\ln 2$ par les deux périodes converties en secondes avec $1\ \mathrm{an}\simeq3{,}156\times10^7\ \mathrm s$, on obtient

$$\boxed{\lambda_{238}\simeq4{,}92\times10^{-18}\ \mathrm{s^{-1}}}$$

$$\boxed{\lambda_{235}\simeq3{,}12\times10^{-17}\ \mathrm{s^{-1}}.}$$

À nombre de noyaux égal, les activités sont respectivement environ **3 fois et 20 fois** celle du thorium cité. Les trois constantes sont très faibles à l’échelle de la seconde, mais produisent des évolutions sensibles aux échelles géologiques.

### Q5
#### Solution

Soit $f$ la fraction de noyaux d’uranium qui sont des noyaux 235. Le rapport des populations vérifie

$$\frac{f(t)}{1-f(t)}=\frac{N_{235}(0)}{N_{238}(0)}e^{-(\lambda_{235}-\lambda_{238})t}.$$

Comme $\lambda_{235}>\lambda_{238}$, ce rapport décroît : **la proportion d’uranium 235 diminue**.

### Q6
#### Solution

Notons $\tau$ le temps compté en remontant depuis aujourd’hui, $f_0=0{,}0072$ la proportion actuelle et $f_*=0{,}03$ le seuil. La date du franchissement vérifie

$$\tau_*=\frac{1}{\lambda_{235}-\lambda_{238}}\ln\!\left(\frac{f_*/(1-f_*)}{f_0/(1-f_0)}\right).$$

On trouve **environ 1,75 milliard d’années avant aujourd’hui**. Avant cette date, le seuil était dépassé. Avec l’âge usuel de la Terre, environ $4{,}54$ milliards d’années, **la durée cherchée est d’environ 2,8 milliards d’années** après sa formation. C’est la durée de satisfaction du critère isotopique, non celle du fonctionnement effectif d’un réacteur naturel.

**I.A.2) Radioactivité naturelle au XXIe siècle**

### Q7
#### Solution

Pour une masse $m$ d’uranium, la puissance des désintégrations directes des deux isotopes est

$$P_\alpha=\frac{mN_A}{\overline M_{\mathrm U}}\sum_{i=235,238}f_i\lambda_i E_{\alpha,i},$$

où $E_{\alpha,i}$ est l’énergie libérée par événement. Pour $24\ \mathrm{kg}$, avec $\overline M_{\mathrm U}\simeq0{,}238\ \mathrm{kg\,mol^{-1}}$, les activités sont d’environ $3{,}0\times10^8\ \mathrm{s^{-1}}$ pour le 238 et $1{,}4\times10^7\ \mathrm{s^{-1}}$ pour le 235. À l’échelle usuelle de 4 à 5 MeV par désintégration alpha de l’uranium, cela donne **environ $2\times10^{-4}\ \mathrm W$**.

En revanche, l’application directe de la valeur documentaire donne

$$P_{\text{avec descendants}}=0{,}024\times0{,}082\ \mathrm W\simeq2{,}0\times10^{-3}\ \mathrm W.$$

Cette valeur, environ dix fois plus forte, **inclut les descendants radioactifs**, contrairement au premier calcul.

**I.B — Le combustible nucléaire**

**I.B.1) Cristal de dioxyde d’uranium**

### Q8
#### Solution

Les ions $\mathrm{U}^{4+}$ sont aux **sommets et aux centres des faces** du cube. Les ions $\mathrm{O}^{2-}$ sont aux centres des huit cubes d’arête $a/2$ obtenus en partageant la maille. Leurs trois coordonnées réduites valent chacune $1/4$ ou $3/4$. Ils occupent **tous les sites tétraédriques** du réseau des ions uranium.

### Q9
#### Solution

La maille contient $8/8+6/2=4$ ions uranium et 8 ions oxygène, tous ces derniers étant intérieurs. Il y a donc **quatre motifs $\mathrm{UO_2}$ par maille**, de charge totale nulle.

### Q10
#### Solution

Si $\rho_f$ est la masse volumique du cristal, le bilan de masse donne

$$a=\left(\frac{4M_{\mathrm{UO_2}}}{N_A\rho_f}\right)^{1/3}.$$

On peut estimer $a$ même sans la table de données : le plus proche oxygène du sommet est à la distance $a\sqrt3/4$. Dans l’approximation du contact uranium-oxygène,

$$\boxed{a\simeq\frac{4(r_{\mathrm U}+r_{\mathrm O})}{\sqrt3}\simeq547\ \mathrm{pm}.}$$

C’est une distance de l’ordre du demi-nanomètre. La distance U–O est ainsi de $237\ \mathrm{pm}$ ; la distance O–O la plus courte, $a/2\simeq274\ \mathrm{pm}$, est voisine de $2r_{\mathrm O}=280\ \mathrm{pm}$. Les rayons ioniques ne sont pas des rayons de sphères rigides exacts. Cette estimation correspond à $\rho_f\simeq1{,}09\times10^4\ \mathrm{kg\,m^{-3}}$.

**I.B.2) Combustible utilisé dans les centrales**

### Q11
#### Solution

Avec $f=0{,}05$ et $M_{\mathrm{UO_2}}\simeq0{,}270\ \mathrm{kg\,mol^{-1}}$, le nombre de noyaux 235 dans une pastille de masse $m_p$ vaut

$$N_{235}=f\frac{m_pN_A}{M_{\mathrm{UO_2}}}\simeq8{,}4\times10^{20}.$$

Chacun subit une désintégration alpha initiale. Avec une énergie de quelques MeV par événement et $1\ \mathrm{MeV}\simeq1{,}602\times10^{-13}\ \mathrm J$,

$$\boxed{E_0=N_{235}E_{\alpha,235}\sim6\times10^8\ \mathrm J.}$$

L’ordre de grandeur est **$10^9\ \mathrm J$**, pour l’uranium 235 seul et hors désintégrations ultérieures de ses descendants.

### Q12
#### Solution

La demande électrique vaut $E_{\rm el}=20\,000\ \mathrm{kWh}=7{,}2\times10^{10}\ \mathrm J$. Pour du charbon de pouvoir calorifique $q_{\rm ch}$ dans une centrale de rendement électrique $\eta_{\rm ch}$,

$$\boxed{m_{\rm ch}=\frac{E_{\rm el}}{\eta_{\rm ch}q_{\rm ch}}.}$$

Avec un pouvoir calorifique usuel de $(2$ à $3)\times10^7\ \mathrm{J\,kg^{-1}}$ et un rendement de l’ordre du tiers, cela représente **environ 7 à 11 tonnes**.

L’énergie récupérable par fission est $E_f=(202{,}8-9{,}6)\ \mathrm{MeV}$, soit $3{,}10\times10^{-11}\ \mathrm J$. Si tout le 235 de l’oxyde à 5 % fissionne,

$$m_{\mathrm{UO_2}}=\frac{E_{\rm el}M_{\mathrm{UO_2}}}{\eta_{\rm REP} f N_A E_f}\simeq\frac{0{,}021}{\eta_{\rm REP}}\ \mathrm{kg}.$$

Pour un rendement de l’ordre du tiers, il faut **environ 60 g d’oxyde**, dont environ 3 g de noyaux fissiles. L’écart de masse de combustible atteint cinq ordres de grandeur. Ce calcul de consommation idéale n’est pas un calcul de la masse à charger dans une centrale réelle.

## Partie II — Le cœur du réacteur

**II.A — Quelques analyses préliminaires**

### Q13
#### Solution

Des pastilles courtes en céramique sont plus faciles à compacter, à cuire, à contrôler et à introduire sans rupture qu’un cylindre de plusieurs mètres. Leur empilement accommode mieux les déformations thermiques qu’un monolithe fragile.

À volume de combustible donné, le rapport surface latérale/volume des crayons vaut $2/R$. **De nombreux crayons fins augmentent la surface refroidie et raccourcissent le trajet de la chaleur jusqu’à l’eau.**

### Q14
#### Solution

Il reste $17^2-265=24$ emplacements. Ils peuvent notamment **recevoir les tubes guides des barres absorbantes** de commande et d’arrêt. Des passages non combustibles peuvent aussi servir à l’instrumentation ; le décompte seul ne fixe pas leur équipement détaillé.

### Q15
#### Solution

Pour $N_c=241\times265=63\,865$ crayons de diamètre extérieur $D_e$ et de longueur mouillée $L$, on attend, en négligeant les extrémités,

$$\boxed{S=N_c\pi D_eL.}$$

La valeur annoncée correspond à $D_eL\simeq4{,}0\times10^{-2}\ \mathrm{m^2}$, compatible avec un diamètre centimétrique et une longueur de quelques mètres.

Contrôle d’échelle indépendant : les $241\times600\ \mathrm{kg}$ d’oxyde occupent environ $13\ \mathrm{m^3}$ d’après Q10. Une pastille de $7{,}5\ \mathrm g$ de hauteur comparable à son diamètre aurait un diamètre $d$ de l’ordre du centimètre. La surface latérale cumulée du combustible, $4V_f/d$, est alors de plusieurs milliers de mètres carrés. La gaine a un diamètre supérieur à celui des pastilles : **$8\,000\ \mathrm{m^2}$ est cohérent en ordre de grandeur**. La vérification dimensionnelle précise nécessite $D_e$ et $L$.

**II.B — Approche théorique**

**II.B.1) Modélisation**

### Q16
#### Solution

Loin des extrémités, avec une source et un refroidissement uniformes le long du crayon et autour de lui, le problème est invariant par translation axiale et par rotation autour de l’axe. En régime stationnaire, **$T=T(r)$**. La loi de Fourier donne

$$\boxed{\vec j=-k\frac{\mathrm dT}{\mathrm dr}\,\vec e_r.}$$

Le courant est radial, dirigé vers l’extérieur pour $r>0$ et nul sur l’axe.

### Q17
#### Solution

La chaleur produite à l’intérieur s’évacue vers la surface : le centre doit être plus chaud que le bord. Cela élimine les profils 1 et 3. Sur l’axe, aucune direction radiale n’est privilégiée ; le profil doit avoir un sommet lisse, non une pointe comme celui du profil 2. **Seul convient le profil 4** :

$$\boxed{T(r)=T(R)+K(R^2-r^2).}$$

### Q18
#### Solution

Notons $p_v$ la puissance volumique. Pour un cylindre intérieur de rayon $r$ et de longueur $\ell$, la puissance sortante est la puissance produite :

$$2\pi r\ell\,j_r(r)=p_v\pi r^2\ell.$$

Or la loi de Fourier appliquée au profil 4 donne $j_r=2kKr$. Ainsi,

$$\boxed{K=\frac{p_v}{4k}=\frac{P_{\rm th}}{4kV_f}.}$$

$K$ s’exprime en $\mathrm{K\,m^{-2}}$ ; $P_{\rm th}$ désigne ici la puissance produite dans le volume de combustible $V_f$.

### Q19
#### Solution

Avec $m_f=241\times600\ \mathrm{kg}$, le volume actif estimé est $V_f=m_f/\rho_f\simeq13\ \mathrm{m^3}$. En attribuant au combustible la puissance thermique du réacteur,

$$\boxed{p_v=\frac{P_{\rm th}\rho_f}{m_f}\simeq\frac{P_{\rm el}\rho_f}{\eta_{\rm el}m_f}.}$$

Pour les $1\,600\ \mathrm{MW}$ électriques annoncés, cela donne $1{,}2\times10^8/\eta_{\rm el}$ en $\mathrm{W\,m^{-3}}$. Avec un rendement de l’ordre du tiers, cohérent avec l’étude du cycle, **$p_v$ est de l’ordre de $(3$ à $4)\times10^8\ \mathrm{W\,m^{-3}}$**. Il s’agit du volume d’oxyde, non du volume du cœur avec son eau.

### Q20
#### Solution

La puissance linéique est **la puissance thermique produite par unité de longueur d’un crayon** :

$$\boxed{p_\ell=\pi R^2p_v.}$$

En moyenne, $p_\ell=P_{\rm th}/(N_cL)$. Par Q15, on peut aussi l’estimer par $\pi D_eP_{\rm th}/S$. Pour quelques gigawatts thermiques, $8\,000\ \mathrm{m^2}$ et un diamètre d’ordre centimétrique, on obtient **de l’ordre de $2\times10^4\ \mathrm{W\,m^{-1}}$**, soit environ $200\ \mathrm{W\,cm^{-1}}$.

La production réelle varie entre crayons et le long d’un crayon : son maximum local peut dépasser la moyenne. Il existe aussi un **maximum admissible**, pour limiter la température du combustible et de la gaine et conserver un refroidissement efficace.

### Q21
#### Solution

Avec l’hypothèse $T(R)=T_{\rm eau}$,

$$\boxed{T(0)=T_{\rm eau}+\frac{p_vR^2}{4k}=T_{\rm eau}+\frac{p_\ell}{4\pi k}.}$$

L’estimation précédente donne pour $p_\ell/(4\pi)$ environ $1{,}5\times10^3\ \mathrm{W\,m^{-1}}$. Pour une conductivité de quelques $\mathrm{W\,m^{-1}\,K^{-1}}$, le centre dépasse donc l’eau de **plusieurs centaines de kelvins**. Avec une eau de primaire à quelques centaines de degrés Celsius, l’échelle centrale est **$10^3\ \mathrm K$**. La valeur particulière demandée avec le $k$ constant et la température d’eau du document réponse n’est pas reconstructible.

**II.B.2) Amélioration du modèle**

### Q22
#### Solution

Une puissance non nulle quitte le combustible, traverse l’interface et la gaine, puis est transmise à l’eau en écoulement. Ces transferts opposent des résistances thermiques. **La température du combustible en surface est supérieure à celle de l’eau en masse.** Même la température de la paroi extérieure de la gaine diffère de celle de l’eau en masse ; cette dernière peut de plus varier le long du crayon.

### Q23
#### Solution

Dans le modèle minimal, on remplace la condition de température imposée par une loi de convection : $j_r(R)=h[T(R)-T_b]$, où $T_b$ est la température locale de l’eau en masse. Il vient

$$\boxed{T(0)=T_b+p_\ell\left(\frac{1}{4\pi k}+\frac{1}{2\pi R h}\right).}$$

Si $R$ est le rayon du combustible, $R_i$ et $R_o$ les rayons intérieur et extérieur de la gaine, on peut modéliser le jeu et la gaine par des couches de conductivités $k_j$ et $k_g$. La formule devient

$$T(0)-T_b=p_\ell\left[\frac{1}{4\pi k}+\frac{\ln(R_i/R)}{2\pi k_j}+\frac{\ln(R_o/R_i)}{2\pi k_g}+\frac{1}{2\pi R_o h}\right].$$

Tous les termes ajoutés sont positifs. Le flux surfacique moyen $P_{\rm th}/S$ est de l’ordre de $6\times10^5\ \mathrm{W\,m^{-2}}$. À titre de modèle de convection forcée, un $h$ de $10^4$ à $10^5\ \mathrm{W\,m^{-2}\,K^{-1}}$ ajouterait **environ 6 à 60 K pour le seul film d’eau**, en plus des chutes dans les solides et interfaces.

### Q24
#### Solution

Le bilan impose toujours $j_r=p_vr/2$, quelle que soit la loi de conduction. Avec $k=k(T)$, il donne

$$\boxed{\int_{T(R)}^{T(r)} k(u)\,\mathrm du=\frac{p_v}{4}(R^2-r^2).}$$

Le profil n’est donc plus en général parabolique. À flux égal, le gradient est plus fort en valeur absolue là où la conductivité est moindre. Dans le domaine où la conductivité de l’oxyde décroît avec la température, **prendre partout sa valeur du côté froid sous-estime la température centrale**. Plus généralement, c’est la conductivité moyenne sur l’intervalle de température qu’il faut comparer à la constante de Q21. Le tracé de la figure 6 et cette constante ne sont pas lisibles ensemble dans l’extrait ; le signe de la correction par rapport à une constante quelconque n’est pas universel.

## Partie III — Du réacteur aux turbines

**III.A — Approche générale**

### Q25
#### Solution

Pendant $\mathrm dt$, la même masse $R\,\mathrm dt$ entre et sort en régime permanent. Par unité de masse, le travail des forces de pression sur le fluide transporté est $p_ev_e-p_sv_s$, où $v$ est le volume massique. En regroupant ce travail avec la variation d’énergie interne, le premier principe fait apparaître $h=u+pv$ :

$$R\,\Delta\!\left(h+\frac{c^2}{2}+gz\right)=P_u+P_{\rm th}.$$

Si les variations d’énergies cinétique et potentielle massiques sont négligeables,

$$\boxed{R(h_s-h_e)=P_u+P_{\rm th}.}$$

Les puissances sont comptées positivement **vers le fluide**.

**III.B — Analyse du cycle**

### Q26
#### Solution

Dans le diagramme $(T,s)$, la branche gauche de la cloche est celle du liquide saturant, la droite celle de la vapeur saturante. Les placements à effectuer sont les suivants ; les températures de saturation indiquées sont des valeurs usuelles de l’eau.

| État | Placement |
|---|---|
| A | Branche vapeur à 70 bar, vers $286\,^\circ\mathrm C$. |
| B | Palier à 11 bar, vers $184\,^\circ\mathrm C$, à 90 % du segment de C vers E. |
| C | Branche liquide à 11 bar, extrémité gauche de ce palier. |
| D | Liquide comprimé, isobare 70 bar à $76\,^\circ\mathrm C$, à gauche de la cloche. |
| E | Branche vapeur à 11 bar, extrémité droite du palier de B. |
| F | Vapeur surchauffée sur l’isobare 11 bar, au-delà de E : $281\,^\circ\mathrm C$ dans le texte, $250\,^\circ\mathrm C$ sur la figure 7. |
| G | Palier à 0,05 bar, vers $33\,^\circ\mathrm C$, à 88 % de sa largeur en partant du liquide. |
| H | Branche liquide à 0,05 bar, extrémité gauche du palier de G. |
| I | Branche liquide à 70 bar, à la même température que A. |

Les positions sur les paliers résultent de $s=(1-x)s_\ell+xs_v$.

**III.B.1) Enthalpies massiques**

### Q27
#### Solution

Il faut interpoler les isenthalpes au point F sur l’isobare 11 bar. Faute de diagramme, on ne peut pas en donner une lecture effective. **En contrôle par les tables usuelles de vapeur surchauffée**, on obtient environ **$3{,}01\times10^3\ \mathrm{kJ\,kg^{-1}}$ à $281\,^\circ\mathrm C$**, ou **$2{,}94\times10^3\ \mathrm{kJ\,kg^{-1}}$ à $250\,^\circ\mathrm C$**.

### Q28
#### Solution

Pour un mélange diphasé, $h=h_\ell+x(h_v-h_\ell)$. Les valeurs usuelles arrondies servant ici au calcul sont :

| Pression | $h_\ell$ ($\mathrm{kJ\,kg^{-1}}$) | $h_v$ ($\mathrm{kJ\,kg^{-1}}$) |
|---|---:|---:|
| 70 bar | 1 267 | 2 773 |
| 11 bar | 781 | 2 781 |
| 0,05 bar | 138 | 2 561 |

On en déduit

$$\boxed{h_B=h_C+0{,}90(h_E-h_C)\simeq2\,581\ \mathrm{kJ\,kg^{-1}}}$$

$$\boxed{h_G=h_H+0{,}88(h_v(0{,}05\ \mathrm{bar})-h_H)\simeq2\,270\ \mathrm{kJ\,kg^{-1}}.}$$

### Q29
#### Solution

Pour l’eau liquide, l’approximation calorimétrique à partir de H donne

$$h_D\simeq h_H+c_\ell(T_D-T_H).$$

Avec $c_\ell\simeq4{,}18\ \mathrm{kJ\,kg^{-1}\,K^{-1}}$, on obtient environ $318\ \mathrm{kJ\,kg^{-1}}$. La correction de pression dans le modèle incompressible, $v_\ell(p_D-p_H)$, est de l’ordre de $7\ \mathrm{kJ\,kg^{-1}}$. On retient **$h_D\simeq3{,}2\times10^2\ \mathrm{kJ\,kg^{-1}}$**.

**III.B.2) Calcul des différents débits**

### Q30
#### Solution

À la bifurcation et aux deux sorties du séparateur, la conservation de la masse donne respectivement

$$\boxed{R_0=R_1+R_3,}$$

$$\boxed{R_2=x_B R_1,}$$

$$\boxed{R_4=(1-x_B)R_1.}$$

### Q31
#### Solution

Le surchauffeur complet ne reçoit ni chaleur extérieure ni travail. Le gain d’enthalpie du débit $R_2$ est compensé par la liquéfaction du débit $R_3$ :

$$\boxed{R_2(h_F-h_E)=R_3(h_A-h_I).}$$

### Q32
#### Solution

Posons $\beta=(h_F-h_E)/(h_A-h_I)$ et $a_i=R_i/R_0$. Alors $a_1=1/(1+x_B\beta)$, $a_2=x_Ba_1$, $a_3=1-a_1$ et $a_4=(1-x_B)a_1$.

| Convention en F | $a_1$ | $a_2$ | $a_3$ | $a_4$ |
|---|---:|---:|---:|---:|
| Texte : $281\,^\circ\mathrm C$ | 0,880 | 0,792 | 0,120 | 0,088 |
| Figure : $250\,^\circ\mathrm C$ | 0,913 | 0,822 | 0,087 | 0,091 |

L’échelle absolue se fixe par $R_0=P_{\rm GV}/(h_A-h_D)$, avec la puissance **d’un seul** GV. En l’absence de la donnée nominale du document réponse, une estimation indépendante consiste à assimiler les $1\,600\ \mathrm{MW}$ électriques au travail des turbines des quatre circuits, pertes et pompage négligés. Pour des turbines adiabatiques, le travail fourni par kilogramme passant dans le GV est

$$w_t=a_1(h_A-h_B)+a_2(h_F-h_G).$$

Il vaut environ 755 ou $726\ \mathrm{kJ\,kg^{-1}}$ selon la convention. Avec $R_0\simeq P_{\rm el}/(4w_t)$, on trouve les **estimations par circuit** suivantes, en $\mathrm{kg\,s^{-1}}$ :

| Convention | $R_0$ | $R_1$ | $R_2$ | $R_3$ | $R_4$ |
|---|---:|---:|---:|---:|---:|
| Texte | 530 | 466 | 420 | 64 | 47 |
| Figure | 551 | 503 | 453 | 48 | 50 |

**III.B.3) Au niveau des turbines**

### Q33
#### Solution

Le transit rapide dans une machine compacte justifie une approximation **adiabatique**, non une hypothèse de réversibilité. Pour une turbine adiabatique stationnaire, $\dot S_{\rm créée}=R(s_s-s_e)$. Les propriétés de l’eau donnent en $\mathrm{kJ\,kg^{-1}\,K^{-1}}$ environ $5{,}81$ en A contre $6{,}11$ en B, et $7{,}00$ en F selon le texte ($6{,}88$ selon la figure) contre $7{,}44$ en G. **L’entropie augmente dans les deux détentes : elles sont irréversibles.** Les frottements visqueux, la dissipation turbulente et les écarts locaux à l’équilibre lors de la condensation y contribuent.

**III.B.4) Au niveau du condenseur**

### Q34
#### Solution

Le condenseur doit évacuer $R_2(h_G-h_H)$. Pour limiter à $\Delta T_{\max}=5\ \mathrm K$ l’échauffement d’une eau de refroidissement de capacité thermique massique $c_\ell$,

$$\boxed{R_{\rm ter}\ \geq\ \frac{R_2(h_G-h_H)}{c_\ell\Delta T_{\max}}.}$$

Le débit minimal représente environ **102 fois $R_2$**, soit de l’ordre de **$4\times10^4\ \mathrm{kg\,s^{-1}}$ par circuit**, plusieurs dizaines de mètres cubes par seconde. Cela explique l’importance de la source froide. Limiter l’échauffement protège le milieu aquatique ; de plus, la température de l’eau de refroidissement doit rester inférieure à la température de condensation pour que l’échange se poursuive.

**III.C — Rendement du cycle**

**III.C.1) Rendement effectif**

### Q35
#### Solution

Le rendement thermomécanique net est le rapport du travail des turbines, diminué du travail de compression, à la chaleur reçue au GV. Si les seuls échanges thermiques externes sont ceux du GV et du condenseur, le premier principe sur le cycle donne directement

$$\boxed{\eta_{\rm net}=1-\frac{R_2(h_G-h_H)}{R_0(h_A-h_D)}.}$$

Avec $h_A-h_D\simeq2\,453\ \mathrm{kJ\,kg^{-1}}$, on obtient **environ 31 % pour le texte, 29 % pour la figure**. Le calcul par le travail brut des turbines, $w_t/(h_A-h_D)$, donne respectivement environ 31 % et 30 %. Ces modèles et les états arrondis du sujet ne permettent pas d’isoler précisément la petite puissance de pompage.

Les quatre circuits identiques ne multiplient pas le rendement. Pour un rendement électrique on écrirait $P_{\rm el}/[4R_0(h_A-h_D)]$. Le résultat est de l’ordre du tiers, en dessous de la borne de Carnot entre $559\ \mathrm K$ et $306\ \mathrm K$, qui est d’environ **45 %**.

**III.C.2) Intérêt du surchauffeur**

### Q36
#### Solution

Sans prélèvement pour la surchauffe, tout le débit passe en HP et la fraction $x_B$ entre en BP en E. Gardons les pressions, l’état B et le même rapport $\epsilon$ entre travail réel et travail isentropique de la BP. À la pression du condenseur, pour un état final diphasé de même entropie $s$ que l’entrée, l’enthalpie est $h_*(s)=h_H+T_H(s-s_H)$. On calibre puis on réutilise ce rapport :

$$\epsilon=\frac{h_F-h_G}{h_F-h_*(s_F)},$$

$$h_{G'}=h_E-\epsilon[h_E-h_*(s_E)].$$

Avec $s_H\simeq0{,}476$ et $s_E\simeq6{,}55$ en $\mathrm{kJ\,kg^{-1}\,K^{-1}}$, la convention du texte donne $\epsilon\simeq0{,}85$, puis $h_{G'}\simeq2{,}12\times10^3\ \mathrm{kJ\,kg^{-1}}$ et **$x_{G'}\simeq0{,}82$**. L’eau renvoyée au GV ne reçoit plus le condensat I : son enthalpie est $h_{D'}\simeq (1-x_B)h_C+x_Bh_H+w_p'$, où le travail de pompage liquide est de l’ordre de $7\ \mathrm{kJ\,kg^{-1}}$. On trouve $h_{D'}\simeq209\ \mathrm{kJ\,kg^{-1}}$ et

$$\boxed{\eta'=1-\frac{x_B(h_{G'}-h_H)}{h_A-h_{D'}}\simeq0{,}30.}$$

Avec F à $250\,^\circ\mathrm C$ pour calibrer la turbine, la même démarche donne $x_{G'}\simeq0{,}83$ et $\eta'\simeq0{,}29$. Ce modèle prévoit **un changement modeste de rendement**, mais **une vapeur nettement plus humide sans surchauffe**, défavorable aux aubages. Le rendement modifié n’est pas déterminé de façon unique sans hypothèse sur la nouvelle détente.

## Bilan

Trois distinctions conditionnent les résultats : l’activité d’un isotope n’est pas la puissance de toute sa chaîne ; la puissance thermique d’un cœur n’est ni sa puissance électrique ni sa puissance par mètre de crayon ; enfin, dans le cycle à prélèvement, le débit traversant le condenseur n’est pas celui du générateur de vapeur. Leur prise en compte conduit à des échelles cohérentes : quelques dizaines de grammes de combustible idéal pour le foyer, une puissance linéique de l’ordre de $10^4\ \mathrm{W\,m^{-1}}$ et un rendement thermomécanique de l’ordre du tiers.
