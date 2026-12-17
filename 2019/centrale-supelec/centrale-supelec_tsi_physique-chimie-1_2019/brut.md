# Centrale-Supélec TSI — Physique-chimie 1 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve dure 4 heures, calculatrices autorisées. Ses 59 questions portent sur les composés chlorés du sol martien (Q1 à Q18), l'atmosphère et la gravitation de Mars (Q19 à Q35), le vol d'un avion solaire (Q36 à Q55) et les échanges de dioxyde de carbone entre atmosphère et calottes polaires (Q56 à Q59). Dans l'extraction fournie, les axes des figures A, 7 et 10 sont lisibles, mais pas les courbes : on distingue ci-dessous les lectures manquantes des résultats calculables.

## Partie I — Les perchlorates : un « cocktail » toxique à la surface de Mars

### I.A — Généralités

### Q1
#### Solution

L'atome neutre possède $Z$ électrons. Le remplissage par énergie croissante, avec au plus deux électrons par orbitale, donne :

| Atome | Configuration fondamentale | Électrons de valence |
|---|---|---|
| O, $Z=8$ | $1s^2\,2s^2\,2p^4$ | **6**, sur la couche $n=2$ |
| Cl, $Z=17$ | $1s^2\,2s^2\,2p^6\,3s^2\,3p^5$ | **7**, sur la couche $n=3$ |

### Q2
#### Solution

Il y a $7+4\times6+1=32$ électrons de valence. Voici une forme de Lewis minimisant les charges formelles ; le nombre entre parenthèses est celui des doublets non liants de l'oxygène.

```text
           O(2)
            ║
O(2) ═════ Cl ───── O⁻(3)
            ║
           O(2)
```

Le chlore n'a pas de doublet non liant. On compte **7 doublets liants et 9 non liants**. L'oxygène simplement lié porte la charge formelle $-1$. Il y a **quatre formes mésomères équivalentes**, selon la position de cet oxygène.

### Q3
#### Solution

Un **oxydant** peut capter des électrons : il subit alors une réduction. Un **réducteur** peut céder des électrons : il subit alors une oxydation.

### Q4
#### Solution

L'oxygène est ici au nombre d'oxydation $-\mathrm{II}$. Pour $\mathrm{ClO}_n^-$, la somme des nombres d'oxydation vérifie $x-2n=-1$.

| Espèce | $\mathrm{ClO_4^-}$ | $\mathrm{ClO_3^-}$ | $\mathrm{ClO_2^-}$ | $\mathrm{ClO^-}$ | $\mathrm{Cl^-}$ |
|---|---|---|---|---|---|
| Nombre d'oxydation de Cl | $+\mathrm{VII}$ | $+\mathrm{V}$ | $+\mathrm{III}$ | $+\mathrm{I}$ | $-\mathrm{I}$ |

### I.B — Étude thermodynamique d'une réaction de destruction des ions perchlorate

### Q5
#### Solution

L'enthalpie étant une fonction d'état, les enthalpies des étapes d'un cycle réactionnel s'additionnent. En particulier, à une même température, pour des coefficients stœchiométriques algébriques $\nu_i$ positifs pour les produits :

$$\boxed{\Delta_r H^\circ=\sum_i \nu_i\Delta_f H_i^\circ}$$

### Q6
#### Solution

Avec l'équation (I.1) telle qu'elle est écrite, on obtient, en $\mathrm{kJ\,mol^{-1}}$ :

$$\Delta_r H^\circ=-397{,}7+\tfrac12\times 0-(-432{,}8)=+35{,}1.$$

L'enthalpie de réaction étant positive, la décomposition est **endothermique**.

### Q7
#### Solution

À enthalpie standard constante, l'intégration de la relation de Van't Hoff donne

$$\ln\frac{K^\circ(T)}{K^\circ(T_1)}
=\frac{\Delta_r H^\circ}{R}\left(\frac1{T_1}-\frac1T\right).$$

Ainsi,

$$\boxed{K^\circ(T)=K^\circ(T_1)\exp\left[\frac{\Delta_r H^\circ}{R}\left(\frac1{T_1}-\frac1T\right)\right]}$$

### Q8
#### Solution

Avec $\Delta_r H^\circ=35\,100\ \mathrm{J\,mol^{-1}}$ :

$$K^\circ(210\ \mathrm K)=6{,}43\times10^{-2}\exp\left[\frac{35\,100}{8{,}314}\left(\frac1{298}-\frac1{210}\right)\right].$$

On trouve **$K^\circ(T_0)=1{,}7\times10^{-4}$**, sans dimension.

### Q9
#### Solution

**Non.** Pour une réaction et des états standard donnés, $K^\circ$ ne dépend que de la température. La pression effective peut en revanche modifier le quotient de réaction et la composition d'équilibre.

### Q10
#### Solution

Les deux solides purs ont une activité égale à 1. Pour le dioxygène assimilé à un gaz parfait :

$$Q_r=\frac{a_{\mathrm{KClO_3}}\,a_{\mathrm{O_2}}^{1/2}}{a_{\mathrm{KClO_4}}}.$$

Il reste donc

$$\boxed{Q_r=\left(\frac{P_{\mathrm{O_2}}}{P^\circ}\right)^{1/2}}.$$

### Q11
#### Solution

À l'équilibre avec les deux solides, $Q_r=K^\circ(T_0)$. Avec $P^\circ=10^5\ \mathrm{Pa}$ :

$$\boxed{P_{\mathrm{O_2,eq}}=P^\circ K^\circ(T_0)^2\simeq2{,}9\times10^{-3}\ \mathrm{Pa}}.$$

### Q12
#### Solution

À $0{,}80\ \mathrm{Pa}$, le quotient vaut $\sqrt{0{,}80/10^5}=2{,}8\times10^{-3}$ : il est **supérieur** à $K^\circ(T_0)$. Par conséquent, $\Delta_r G=RT_0\ln(Q_r/K^\circ)>0$ dans le sens écrit. Le **sens inverse** est thermodynamiquement favorisé : le chlorate de potassium et le dioxygène peuvent former du perchlorate de potassium.

### I.C — Étude cinétique de la décomposition des molécules de chloro-glycine

### Q13
#### Solution

Le temps de demi-réaction est le temps nécessaire pour accomplir la moitié de l'avancement final, compté depuis l'état initial. Pour la disparition complète de $A$ à volume constant, c'est l'instant où $[A]=[A]_0/2$.

Pour les expériences par concentrations initiales croissantes, tracer les horizontales à **$5{,}00\times10^{-4}$, $1{,}00\times10^{-3}$ et $2{,}50\times10^{-3}\ \mathrm{mol\,L^{-1}}$**, puis projeter chaque intersection avec sa courbe sur l'axe des temps. Le constat attendu pour le modèle de la suite est que les trois temps sont sensiblement égaux. Les trois abscisses ne sont pas lisibles dans l'extraction.

### Q14
#### Solution

Pour une loi $-\mathrm dc/\mathrm dt=kc^p$, avec $c=[A]$, le changement de variable $u=c/c_0$ donne

$$t_{1/2}=\frac{c_0^{1-p}}{k}\int_{1/2}^{1}u^{-p}\,\mathrm du.$$

L'indépendance du temps de demi-réaction vis-à-vis de $c_0$ caractérise donc **l'ordre $p=1$**. C'est l'ordre retenu sous le constat graphique de Q13.

### Q15
#### Solution

Le coefficient stœchiométrique de disparition de $A$ vaut 1. À l'ordre un :

$$\boxed{\frac{\mathrm d[A]}{\mathrm dt}=-k[A]}.$$

### Q16
#### Solution

L'intégration entre $0$ et $t$ donne $\ln([A](t)/[A]_0)=-kt$, soit

$$\boxed{[A](t)=[A]_0e^{-kt}}.$$

### Q17
#### Solution

La condition $e^{-kt_{1/2}}=1/2$ donne

$$\boxed{k_{\mathrm{exp}}=\frac{\ln 2}{t_{1/2,\mathrm{lu}}}}.$$

Le résultat est en $\mathrm{s^{-1}}$ pour une lecture en secondes. Sans l'abscisse d'une intersection de Q13, on ne peut pas calculer de valeur graphique indépendante de la référence de Q18.

### Q18
#### Solution

La valeur de Weber, $k_{\mathrm{ref}}=1{,}65\times10^{-6}\ \mathrm{s^{-1}}$, correspond à

$$t_{1/2,\mathrm{ref}}=\frac{\ln 2}{k_{\mathrm{ref}}}=4{,}20\times10^5\ \mathrm s.$$

**Il y a accord si les abscisses lues sont voisines de ce temps**, à la précision graphique près. La valeur de référence ne constitue pas elle-même une vérification expérimentale.

## Partie II — Quelques caractéristiques physiques de Mars

### II.A — Atmosphère martienne

**II.A.1) Généralités**

### Q19
#### Solution

$$\boxed{PV=nRT}$$

$P$ est la pression absolue en $\mathrm{Pa}$, $V$ le volume en $\mathrm{m^3}$, $n$ la quantité de matière en $\mathrm{mol}$, $T$ la température absolue en $\mathrm K$ et $R$ la constante des gaz parfaits en $\mathrm{J\,mol^{-1}\,K^{-1}}$.

### Q20
#### Solution

Il faut lire **masse volumique** pour $\rho$, puisque $M$ désigne déjà la masse molaire. Avec $m=nM$ :

$$\boxed{\rho=\frac mV=\frac{PM}{RT}}.$$

Pour $M$ en $\mathrm{kg\,mol^{-1}}$, $\rho$ s'exprime en $\mathrm{kg\,m^{-3}}$.

**II.A.2) Modèle de l'atmosphère isotherme**

### Q21
#### Solution

L'équilibre local s'écrit $\vec\nabla P=-\rho g_0\vec u_z$. Les dérivées horizontales sont nulles : $P$ ne dépend que de $z$. Sur la colonne de section $s$, les forces verticales vérifient $P(z)s-P(z+\mathrm dz)s-\rho g_0s\,\mathrm dz=0$. Par Q20 :

$$\frac{\mathrm dP}{\mathrm dz}=-\frac{Mg_0}{RT_0}P.$$

Avec $P(0)=P_0$, il vient

$$\boxed{P(z)=P_0\exp\left(-\frac{Mg_0z}{RT_0}\right)}.$$

### Q22
#### Solution

On tire de la mesure au fond du bassin :

$$P_0=P_1\exp\left(\frac{Mg_0z_1}{RT_0}\right)\simeq4{,}8\times10^2\ \mathrm{Pa}.$$

Comme $z_1<0$, $P_0<P_1$. La pression calculée est **environ 210 fois plus faible** que la pression terrestre de référence : $P_0/P^\circ\simeq4{,}8\times10^{-3}$.

### Q23
#### Solution

À température uniforme, la masse volumique a le même profil relatif que la pression :

$$\boxed{\rho(z)=\frac{P_0M}{RT_0}\exp\left(-\frac{Mg_0z}{RT_0}\right)}.$$

Au sol, avec la pression calculée en Q22 :

$$\boxed{\rho_0=\frac{P_0M}{RT_0}\simeq1{,}19\times10^{-2}\ \mathrm{kg\,m^{-3}}}.$$

### Q24
#### Solution

La pression calculée est **inférieure d'environ 40 %** à la valeur adoptée de $8{,}0\times10^2\ \mathrm{Pa}$. La température n'est pas nécessairement uniforme : c'est le profil de $Mg/(RT)$ qui gouverne la variation de pression. Une pression locale dans un bassin et une pression moyenne au niveau de référence ne correspondent pas nécessairement aux mêmes conditions météorologiques ou saisonnières. La constance de $g$ est aussi une approximation, de faible incidence sur une dizaine de kilomètres.

**II.A.3) Épaisseur de l'atmosphère martienne dans le modèle de l'atmosphère isotherme**

### Q25
#### Solution

La condition $P(H)=P_0/e$ impose $Mg_0H/(RT_0)=1$, soit

$$\boxed{H=\frac{RT_0}{Mg_0}}.$$

### Q26
#### Solution

En appliquant la même définition aux deux planètes :

| Planète | Calcul de $H$ en mètres | Résultat |
|---|---|---|
| Mars | $8{,}314\times210/(0{,}0433\times3{,}71)$ | **$10{,}9\ \mathrm{km}$** |
| Terre | $8{,}314\times285/(0{,}0289\times9{,}81)$ | **$8{,}36\ \mathrm{km}$** |

La hauteur d'échelle martienne vaut **1,30 fois** la hauteur d'échelle terrestre. Ce n'est pas une altitude au-delà de laquelle le gaz disparaît.

### II.B — Théorème de Gauss de la gravitation

### Q27
#### Solution

Dans le vide, on oriente $\vec u_r=\overrightarrow{OM}/r$ de la source vers le point d'étude :

```text
O (charge q) ───── distance r ───── M (charge q′)
                  sens de u_r →
```

La loi de Coulomb et la définition du champ donnent

$$\vec F_{q\to q'}=\frac{qq'}{4\pi\epsilon_0r^2}\vec u_r,$$

$$\boxed{\vec E(M)=\frac{q}{4\pi\epsilon_0r^2}\vec u_r}.$$

### Q28
#### Solution

```text
O (masse m) ───── distance r ───── M (masse m′)
                 sens de u_r →     ← force sur m′
```

La gravitation est attractive. Avec la même orientation radiale :

$$\vec F_{m\to m'}=-\frac{\mathcal Gmm'}{r^2}\vec u_r,$$

$$\boxed{\vec G(M)=-\frac{\mathcal Gm}{r^2}\vec u_r}.$$

### Q29
#### Solution

| Électrostatique | Gravitation |
|---|---|
| Charge source $q$, charge test $q'$ | Masse source $m$, masse test $m'$ |
| Champ $\vec E$, force $q'\vec E$ | Champ $\vec G$, force $m'\vec G$ |
| Coefficient $1/(4\pi\epsilon_0)$ | Coefficient $-\mathcal G$ |
| Permittivité $\epsilon_0$ | Correspondant formel $-1/(4\pi\mathcal G)$ |

### Q30
#### Solution

Pour une surface fermée $\Sigma$, orientée par la normale sortante, le flux du champ électrostatique total dans le vide vérifie

$$\boxed{\oiint_\Sigma\vec E\cdot\mathrm d\vec S=\frac{Q_{\mathrm{int}}}{\epsilon_0}}.$$

$Q_{\mathrm{int}}$ est la charge algébrique contenue à l'intérieur ; on évite de faire passer la surface par une charge ponctuelle.

### Q31
#### Solution

Par l'analogie de Q29, avec la même orientation :

$$\boxed{\oiint_\Sigma\vec G\cdot\mathrm d\vec S=-4\pi\mathcal G M_{\mathrm{int}}}.$$

$M_{\mathrm{int}}$ est la masse enfermée. Le signe négatif correspond à un flux net entrant.

### II.C — Champ de pesanteur martien

### Q32
#### Solution

Pour la boule homogène de rayon $R_M=3{,}389\times10^6\ \mathrm m$ :

$$\boxed{\rho_M=\frac{3M_M}{4\pi R_M^3}\simeq3{,}92\times10^3\ \mathrm{kg\,m^{-3}}}.$$

### Q33
#### Solution

Tout plan contenant $OM$ est un plan de symétrie de la distribution. Le champ en $M\ne O$ appartient à chacun de ces plans : il est suivant leur droite commune $OM$. Par invariance sous les rotations autour du centre, sa composante radiale est la même en tous les points d'une sphère centrée en $O$. Ainsi **$\vec G(M)=G(r)\vec u_r$**. Au centre, l'invariance par toute rotation impose un champ nul.

### Q34
#### Solution

Sur la sphère de rayon $r$, le flux vaut $4\pi r^2G(r)$. La masse intérieure vaut $M_M(r/R_M)^3$ pour $r<R_M$, et $M_M$ pour $r\ge R_M$. Le théorème de Gauss donne

$$\vec g(M)=
\begin{cases}
-\dfrac{\mathcal G M_M}{R_M^3}\,r\,\vec u_r & 0<r\le R_M,\\
-\dfrac{\mathcal G M_M}{r^2}\,\vec u_r & r\ge R_M.
\end{cases}$$

Le champ est continu à la surface. **Son intensité croît linéairement depuis zéro jusqu'à la surface, puis décroît en $1/r^2$.** À l'extérieur, Mars agit comme une masse ponctuelle en $O$.

### Q35
#### Solution

$$\boxed{g_0=\frac{\mathcal G M_M}{R_M^2}\simeq3{,}71\ \mathrm{m\,s^{-2}}}.$$

Le résultat coïncide à la précision donnée avec la valeur tabulée ; il vaut environ **38 %** de l'intensité terrestre.

## Partie III — Projet d'un avion solaire autonome sur Mars : le Sky-Sailor

### III.A — Détermination du coefficient de portance dans le modèle de l'écoulement parfait

### Q36
#### Solution

L'hypothèse d'égalité des durées donne $L_i/V=L_e/V_e$, soit

$$\boxed{V_e=V\frac{L_e}{L_i}}.$$

### Q37
#### Solution

Comme $L_e>L_i$, on a $V_e>V$. Les deux lignes de courant venant d'un même écoulement uniforme en amont ont la même constante de Bernoulli. À altitude pratiquement égale, la pression est donc plus basse sur l'extrados : **$P_e<P_i$**. La résultante des pressions a une composante ascendante.

### Q38
#### Solution

$S$ est la surface projetée horizontalement. La composante verticale de la résultante des pressions vaut $F_p=(P_i-P_e)S$. Bernoulli donne $P_i-P_e=\rho(V_e^2-V^2)/2$. Ainsi,

$$\boxed{F_p=\frac12\rho SV^2\left[\left(\frac{L_e}{L_i}\right)^2-1\right]}.$$

### Q39
#### Solution

L'identification du facteur multipliant $\rho SV^2/2$ à celui de la loi de portance donne

$$\boxed{C_p=\left(\frac{L_e}{L_i}\right)^2-1}.$$

### Q40
#### Solution

$L_e/L_i=1{,}020$, donc **$C_p=1{,}020^2-1=0{,}0404\simeq0{,}040$**, sans unité.

### III.B — Étude mécanique

### Q41
#### Solution

Pour un vol vers la droite, les quatre forces sont représentées au centre de masse :

```text
                    ↑ portance Fp
                    |
traînée Ft  ←────── G ──────→ propulsion T     (V vers la droite)
                    |
                    ↓ poids P
```

### Q42
#### Solution

En vol rectiligne uniforme, la résultante est nulle. Les projections donnent $P=F_p$ et $T=F_t$ en intensité. Le rapport des lois aérodynamiques donne $F_p/F_t=C_p/C_t=f$. Ainsi,

$$\boxed{T=\frac{P}{f}}.$$

### Q43
#### Solution

L'équilibre vertical impose $V=\sqrt{2M_{\mathrm{av}}g/(\rho C_p S)}$. La puissance de la propulsion est $P_m=TV$ ; en remplaçant $T$ par $M_{\mathrm{av}}g/f$, il vient

$$\boxed{P_m=\frac1f\sqrt{\frac{2g^3M_{\mathrm{av}}^3}{\rho C_p S}}}.$$

### Q44
#### Solution

À $g$ et coefficients aérodynamiques fixés, $P_m$ varie en $\rho^{-1/2}$. Comme $\rho$ décroît avec l'altitude, la puissance nécessaire augmente : **le vol est plus facile à basse altitude**.

### Q45
#### Solution

La valeur tabulée $0{,}80$ est **environ 20 fois plus grande** que celle de Q40. L'égalité des temps de parcours n'est pas une loi de la mécanique des fluides. Le champ de vitesse réel, et donc la distribution de pression, dépendent notamment du profil et de l'incidence de l'aile.

### Q46
#### Solution

On utilise désormais les données de vol : $C_p=0{,}80$ et $\rho_0=1{,}20\times10^{-2}\ \mathrm{kg\,m^{-3}}$ (table des données). La finesse est $f\simeq61{,}5$ et le poids vaut $P\simeq9{,}65\ \mathrm N$.

$$\begin{aligned}
V_0&=\sqrt{\frac{2P}{\rho_0 C_p S}}\simeq51\ \mathrm{m\,s^{-1}},\\
P_m(0)&=\frac{P}{f}V_0\simeq8{,}0\ \mathrm W.
\end{aligned}$$

C'est l'ordre de grandeur de la puissance d'une lampe LED domestique. Le système de **$100\ \mathrm W$ est suffisant**, même en comparant sa puissance maximale à la demande électrique $P_m/\eta'\simeq9{,}7\ \mathrm W$.

### III.C — Vol

**III.C.1) Vol de jour**

### Q47
#### Solution

À basse altitude, le travail moteur est

$$\boxed{\mathcal E_{\mathrm{fournie}}=TD=\frac{PD}{f}}.$$

Avec $\Delta t_j=43\,200\ \mathrm s$, la distance $D=V_0\Delta t_j$ vaut **$2{,}2\times10^6\ \mathrm m$**, et $\mathcal E_{\mathrm{fournie}}=P_m(0)\Delta t_j$ vaut **$3{,}4\times10^5\ \mathrm J$**.

### Q48
#### Solution

Il faut diviser l'aire sous la courbe **Mars** entre $-6$ et $+6\ \mathrm h$ par $12\ \mathrm h$. Par exemple, pour des ordonnées $\varphi_i$ lues aux instants $t_i$ :

$$\bar\varphi_s\simeq\frac{1}{\Delta t_j}\sum_i\frac{\varphi_i+\varphi_{i+1}}{2}(t_{i+1}-t_i).$$

La courbe a disparu de l'extraction : sa moyenne numérique n'est pas restituable. **$80\ \mathrm{W\,m^{-2}}$ est la moyenne corrigée de la géométrie des ailes**, imposée pour la suite, non la lecture demandée ici.

### Q49
#### Solution

L'énergie électrique que les panneaux peuvent mettre à disposition du système pendant la journée est

$$\boxed{\mathcal E_{\mathrm{rec}}=\eta S'\bar\varphi_s\Delta t_j\simeq4{,}9\times10^5\ \mathrm J}.$$

La puissance électrique moyenne disponible est $0{,}28\times0{,}51\times80\simeq11{,}4\ \mathrm W$.

### Q50
#### Solution

Le rendement de propulsion est le rapport de l'énergie mécanique utile à l'énergie électrique consommée. Il faut donc

$$\boxed{\mathcal E_{\min}=\frac{\mathcal E_{\mathrm{fournie}}}{\eta'}\simeq4{,}2\times10^5\ \mathrm J}.$$

### Q51
#### Solution

**Le bilan de jour permet le vol** : $\mathcal E_{\mathrm{rec}}-\mathcal E_{\min}\simeq7{,}4\times10^4\ \mathrm J>0$. Dans le modèle à puissance solaire moyenne constante, les batteries initialement pleines restent pleines ; le surplus ne peut plus y être stocké.

Au sens instantané, ce bilan ne garantit pas la pleine charge au coucher du Soleil : si le flux décroît continûment jusqu'à zéro, la batterie alimente la fin du vol diurne et n'est **pas strictement pleine** à cet instant. Sa charge exacte dépend du profil de puissance.

**III.C.2) Vol de nuit**

### Q52
#### Solution

En assimilant la durée du cycle jour-nuit à la durée de rotation fournie, $\Delta t_n=T_{\mathrm{sid}}-\Delta t_j\simeq4{,}54\times10^4\ \mathrm s$, soit environ $12\ \mathrm h\ 37\ \mathrm{min}$. En palier à basse altitude :

$$\boxed{\mathcal E'_{\mathrm{fournie}}=P_m(0)\Delta t_n\simeq3{,}6\times10^5\ \mathrm J}.$$

### Q53
#### Solution

Même en partant d'une batterie pleine, l'énergie mécanique disponible n'est que $\eta'\mathcal E_{\mathrm{stock}}\simeq3{,}10\times10^5\ \mathrm J$. L'autonomie maximale en palier est

$$\boxed{\Delta t_{\max}=\frac{\eta'\mathcal E_{\mathrm{stock}}}{P_m(0)}\simeq3{,}9\times10^4\ \mathrm s\simeq10{,}8\ \mathrm h}.$$

**La batterie seule ne permet pas de passer toute la nuit.**

**III.C.3) Autonomie du vol ?**

### Q54
#### Solution

La montée diurne permet de stocker de l'énergie potentielle de pesanteur. La descente nocturne peut alors se faire en plané, sans propulsion pendant une partie de la nuit. La réserve mécanique associée est

$$\boxed{\Delta E_p=M_{\mathrm{av}}g_0(h_2-h_1)\simeq6{,}8\times10^4\ \mathrm J}.$$

### Q55
#### Solution

Supposons la batterie pleine au coucher et la descente assez lente pour que la perte d'énergie potentielle compense le travail de la traînée. Si l'on conserve grossièrement la puissance de dissipation de basse altitude, on obtient l'estimation **optimiste**

$$\Delta t'_{\max}\simeq\frac{\eta'\mathcal E_{\mathrm{stock}}+\Delta E_p}{P_m(0)}\simeq13{,}2\ \mathrm h.$$

Une nuit de $12{,}6\ \mathrm h$ paraît alors tout juste franchissable. Mais entre 3 et 10 km l'effet de la densité n'est pas négligeable. Pour un plané de faible pente $1/f$, avec $V(z)\simeq V_0e^{z/(2H)}$, la descente dure $\int_{h_1}^{h_2} f\,\mathrm dz/V(z)\simeq1{,}8\ \mathrm h$. Le palier sur batterie à $h_1$ dure ensuite $\eta'\mathcal E_{\mathrm{stock}}/P_m(h_1)\simeq9{,}4\ \mathrm h$. Cette estimation donne **environ $11{,}2\ \mathrm h$**, insuffisantes.

Enfin, à altitude et charge identiques d'une aube à la suivante, la batterie et la pesanteur ne sont pas des sources nettes d'énergie. Même la dépense mécanique estimée au régime de basse altitude, $P_m(0)T_{\mathrm{sid}}\simeq7{,}0\times10^5\ \mathrm J$, dépasse l'apport solaire utile $\eta'\mathcal E_{\mathrm{rec}}\simeq4{,}0\times10^5\ \mathrm J$. **Le plané prolonge le vol ; le bilan fourni ne permet pas un vol autonome répété.**

## Partie IV — Les calottes

### IV.A — Généralités

### Q56
#### Solution

Allure du diagramme, pour une courbe de fusion de pente positive comme celle du dioxyde de carbone :

```text
P
↑                 / fusion
│      solide    /       liquide              ● C
│               /                         _.-´
│              /                     _.-´
│             /                __..-´ vaporisation
│            ● Tr _______..--´
│         .-´
│     _.-´ sublimation                  vapeur
└────────────────────────────────────────────────→ T
```

Les trois courbes de coexistence se rejoignent au **point triple**. La courbe liquide-vapeur s'arrête au **point critique**. Pour le dioxyde de carbone, les coordonnées $(T,P)$ sont $(217\ \mathrm K,5{,}19\ \mathrm{bar})$ pour le point triple et $(304\ \mathrm K,73{,}8\ \mathrm{bar})$ pour le point critique.

### Q57
#### Solution

On assimile la pression partielle en $\mathrm{CO_2}$ à $P_0$. Cette pression est très inférieure à celle du point triple : **aucune phase liquide stable n'est rencontrée**. À $140\ \mathrm K$, le bloc est du côté solide. Chauffé par le milieu martien à $210\ \mathrm K$, il atteint environ $150\ \mathrm K$, température telle que $P_{\mathrm{vs}}=P_0$. Il se sublime alors en absorbant de la chaleur, à température approximativement constante tant que les deux phases coexistent à cette pression. La vapeur peut ensuite se réchauffer.

### Q58
#### Solution

La pression au sol est le poids de la colonne gazeuse par unité de surface. Le dépôt de $\mathrm{CO_2}$ solide sur la calotte qui se forme en saison froide retire de la masse à l'atmosphère ; la sublimation de la calotte qui se réchauffe en restitue. **La pression baisse lorsque le dépôt l'emporte à l'échelle de la planète, augmente lorsque la sublimation l'emporte.** Les saisons des deux pôles sont opposées et leurs échanges ne se compensent pas exactement.

### IV.B — Estimation de l'épaisseur de la calotte boréale

### Q59
#### Solution

Soit $\Delta P_0>0$ la baisse de pression attribuée à l'accumulation boréale, à lire sur la figure 10. Pour une atmosphère mince, isotherme, la masse gazeuse par unité de surface est $\int_0^\infty \rho(z)\,\mathrm dz=\rho_0 H$. Elle vaut $P_0MH/(RT_0)\simeq P_0/g_0$. La masse déposée est donc estimée par $4\pi R_M^2\Delta P_0/g_0$.

Assimilons la surface saisonnière qui disparaît en été à une couronne plane d'aire $\pi(R_c^2-R_c'^2)$, avec $R_c=1{,}5\times10^6\ \mathrm m$ et $R_c'=5\times10^5\ \mathrm m$. Le bilan de masse donne

$$\boxed{h\simeq\frac{4R_M^2}{R_c^2-R_c'^2}\frac{\Delta P_0}{\rho_s g_0}}.$$

Numériquement, **$h\simeq(3{,}9\times10^{-3}\ \mathrm{m\,Pa^{-1}})\,\Delta P_0$**. Une division verticale de $50\ \mathrm{Pa}$ correspond à $0{,}19\ \mathrm m$ de dépôt moyen. Les extrémités de l'écart $\Delta P_0$ ne sont pas visibles : le nombre de divisions ne peut pas être lu dans le texte fourni.

## Bilan

Trois comparaisons fixent les principales conclusions : $Q_r>K^\circ$ favorise la formation du perchlorate dans les conditions imposées ; la faible masse volumique impose une vitesse de vol d'environ $51\ \mathrm{m\,s^{-1}}$ ; une motorisation assez puissante ne suffit pas à assurer l'autonomie énergétique. Enfin, l'équilibre hydrostatique relie une variation de pression à une masse de gaz échangée, donc à une épaisseur de glace si l'on précise la surface de dépôt.
