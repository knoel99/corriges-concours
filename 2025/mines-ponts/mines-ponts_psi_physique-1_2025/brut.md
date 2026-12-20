# Mines-Ponts PSI — Physique 1 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b10e535fb1a587a05d1fd4d3de557bac05f48000#diff-8fb883741db00225c8f262fff7524f1b1a75e78e3eacf046d94d9d0f2fb8d648) |
| Révision | Claude Fable 5.2 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1d2f3d743fa31b5d29697028561bede03b6c4295#diff-8fb883741db00225c8f262fff7524f1b1a75e78e3eacf046d94d9d0f2fb8d648) |

## Présentation du sujet

L'épreuve comporte **25 questions** à traiter en **3 heures, sans calculatrice**. Elle réunit trois problèmes indépendants : un canon à eau (mécanique du point, écoulement en conduite), un canon à poudre (thermodynamique d'un gaz à covolume) et un canon électromagnétique (magnétostatique, induction).

## Partie I — Canon à eau

### Q1
#### Solution

On néglige l'action de l'air. Dans le référentiel terrestre supposé galiléen, une goutte n'est soumise qu'à son poids : son accélération est $\vec g$. Issue de $O$ avec la vitesse $v_0$ inclinée de $\theta$ sur l'horizontale, elle a pour coordonnées :

$$
\begin{aligned}
x(t)&=v_0\cos\theta\,t,\\
z(t)&=v_0\sin\theta\,t-\tfrac12gt^2.
\end{aligned}
$$

En éliminant $t$ pour $\cos\theta\ne0$, on obtient l'équation d'une **parabole** concave vers le bas.

$$z(x)=x\tan\theta-\frac{g x^2}{2v_0^2\cos^2\theta}.$$

Le retour à l'altitude de départ a lieu à $t_f=2v_0\sin\theta/g$. La portée vaut donc $L=v_0^2\sin(2\theta)/g$. Elle est maximale pour $\theta=45^\circ$. Avec $L=150\ \mathrm m$ :

$$\boxed{v_0=\sqrt{gL}\simeq 38\ \mathrm{m\,s^{-1}}}$$

Le débit est $D_v=6\,000\times 10^{-3}/60=0{,}10\ \mathrm{m^3\,s^{-1}}$. Pour une vitesse uniforme sur la section circulaire, $D_v=\pi d^2v_0/4$, d'où :

$$\boxed{d=\sqrt{\frac{4D_v}{\pi v_0}}\simeq 5{,}8\ \mathrm{cm}}$$

### Q2
#### Solution

D'après Q1, chaque particule du jet a l'accélération $\vec g$. Le bilan local des forces, $\rho_0\vec a=\rho_0\vec g-\vec\nabla P$, impose donc $\vec\nabla P=\vec 0$. À la surface libre, la pression est celle de l'air, tension superficielle négligée. Ainsi **$P=P_0=1{,}0\ \mathrm{bar}$ dans tout le jet**.

Oui, pour ce jet permanent, parfait, homogène et incompressible, le théorème de Bernoulli s'applique le long de la ligne de courant parabolique. Avec $z(O)=0$, la pression s'élimine et il reste

$$\frac{v^2}{2}+gz=\frac{v_0^2}{2}.$$

La vitesse est minimale au sommet. La composante verticale y est nulle et la composante horizontale est constante, d'où

$$\boxed{v_{\min}=v_0\cos45^\circ=\frac{v_0}{\sqrt2}\simeq27\ \mathrm{m\,s^{-1}}.}$$

### Q3
#### Solution

Le nombre de Reynolds en conduite se calcule avec le diamètre intérieur et la vitesse débitante :

$$\boxed{\mathrm{Re}=\frac{\rho_0v_0d}{\eta}\simeq 2{,}2\times10^6}$$

On a utilisé $\eta=1{,}0\times10^{-3}\ \mathrm{Pa\,s}$. Le nombre de Reynolds dépasse largement le seuil de transition usuel en conduite. **L'écoulement est turbulent.**

### Q4
#### Solution

Les rugosités extrêmes sont $0{,}1$ et $1{,}0\ \mathrm{mm}$. Les rapports $\varepsilon/d$ correspondants valent $1{,}7\times10^{-3}$ et $1{,}7\times10^{-2}$. À $\mathrm{Re}=2{,}2\times10^6$, on lit par interpolation sur le diagramme de Moody (figure 3)

$$
\begin{aligned}
\xi_{\min}&\simeq 0{,}023,\\
\xi_{\max}&\simeq 0{,}046.
\end{aligned}
$$

Avec $v_0\simeq38\ \mathrm{m\,s^{-1}}$ et $d\simeq0{,}058\ \mathrm m$, la loi $\Delta P=\xi\,\ell\rho_0v_0^2/(2d)$ donne

$$
\begin{aligned}
\Delta P_{\min}&\simeq 2{,}9\ \mathrm{bar},\\
\Delta P_{\max}&\simeq 5{,}7\ \mathrm{bar}.
\end{aligned}
$$

La perte de charge représente plusieurs fois la pression atmosphérique et double environ entre les deux rugosités. L'écart de $5{,}0\ \mathrm{bar}$ indiqué pour la pompe est compatible avec cet intervalle.

### Q5
#### Solution

Entre deux sections 1 et 2, la puissance mécanique à communiquer à un écoulement permanent incompressible satisfait le bilan :

$$
\mathcal P_{1\to2}
=D_v\left[P_2-P_1+\tfrac12\rho_0(v_2^2-v_1^2)+\rho_0g(z_2-z_1)+\Delta P_{\rm pertes}\right].
$$

Ici $\Delta P_{\rm pertes}$ est la perte de charge, en pascals, **entre les deux sections choisies**. Entre le réservoir au repos sous $P_0$ et l'entrée du tube sous $P_e$, les altitudes sont identiques et la pompe est supposée sans frottement. La puissance fournie à l'eau est donc

$$\boxed{\mathcal P_{\rm hyd}=D_v\left(P_e-P_0+\tfrac12\rho_0v_0^2\right)}$$

La puissance cinétique du jet libre est $\mathcal P_{\rm jet}=\rho_0D_vv_0^2/2$. Le rendement propulsif est la fraction de la puissance fournie qui se retrouve sous cette forme.

$$
\boxed{\begin{aligned}
k&=\frac{\mathcal P_{\rm jet}}{\mathcal P_{\rm hyd}}\\
 &=\frac{\rho_0v_0^2/2}{P_e-P_0+\rho_0v_0^2/2}.
\end{aligned}}
$$

### Q6
#### Solution

Avec $P_e-P_0=5{,}0\times10^5\ \mathrm{Pa}$, les applications du bilan précédent sont :

$$
\begin{aligned}
\mathcal P_{\rm pression}&=(P_e-P_0)D_v\simeq 5{,}0\times10^4\ \mathrm W,\\
\mathcal P_{\rm jet}&=\tfrac12\rho_0D_vv_0^2\simeq72\ \mathrm{kW},\\
\mathcal P_{\rm hyd}&=\mathcal P_{\rm pression}+\mathcal P_{\rm jet}\simeq1{,}2\times10^2\ \mathrm{kW}.
\end{aligned}
$$

On obtient **$k\simeq0{,}59$**. Environ $59\,\%$ de la puissance se retrouve dans l'énergie cinétique du jet et les $41\,\%$ restants compensent essentiellement les pertes de charge.

## Partie II — Canon à propulsion chimique

## II.A — Le modèle des gaz de Joule

### Q7
#### Solution

En différentiant l'entropie molaire (3) avec $\gamma>1$, on obtient

$$
\mathrm dS_m=\frac{R}{\gamma-1}\frac{\mathrm dT}{T}
             +R\frac{\mathrm dV_m}{V_m-b}.
$$

L'identité $\mathrm dU_m=T\,\mathrm dS_m-P\,\mathrm dV_m$, jointe à $U_m=U_m(T)$, impose l'annulation du coefficient de $\mathrm dV_m$. Il vient :

$$\boxed{U_m(T)-U_m(T_*)=\frac{R}{\gamma-1}(T-T_*)}$$

$$\boxed{P=\frac{RT}{V_m-b}=\frac{nRT}{V-nb}}$$

$R$ s'identifie à la constante des gaz parfaits dans la limite diluée. Le paramètre $b$ est un **covolume molaire** exprimé en $\mathrm{m^3\,mol^{-1}}$. Le domaine du modèle est $V_m>b$.

Pour un gaz parfait monoatomique, il faut à la fois $PV_m=RT$ et $\mathrm dU_m/\mathrm dT=3R/2$. On retrouve donc ce modèle pour **$b=0$ et $\gamma=5/3$**. Avec $b>0$, la loi d'état du gaz parfait n'est qu'une approximation pour $V_m\gg b$.

### Q8
#### Solution

À quantité de matière fixée, les capacités thermiques molaires sont définies par

$$
\begin{aligned}
C_{V,m}&=\left(\frac{\partial U_m}{\partial T}\right)_{V_m},\\
C_{P,m}&=\left(\frac{\partial H_m}{\partial T}\right)_P.
\end{aligned}
$$

D'après Q7, on obtient immédiatement

$$\boxed{C_{V,m}=\frac{R}{\gamma-1}}$$

L'enthalpie molaire vérifie $H_m=U_m+PV_m=U_m+RT+bP$. À pression constante :

$$\boxed{C_{P,m}=C_{V,m}+R=\frac{\gamma R}{\gamma-1}}$$

Les deux capacités sont constantes, indépendantes de $b$, et vérifient la relation de Mayer $C_{P,m}-C_{V,m}=R$. Leur rapport vaut $\gamma$. Pour un état initial $(T_i,V_c,n)$, l'équation d'état donne directement

$$\boxed{P_i=\frac{nRT_i}{V_c-nb}}\qquad (V_c>nb).$$

### Q9
#### Solution

À partir de $RT=P(V_m-b)$ et de l'énergie interne de Q7, on trouve

$$
\mathrm dU_m=\frac{(V_m-b)\,\mathrm dP+P\,\mathrm dV_m}{\gamma-1}.
$$

Par l'identité thermodynamique, on obtient :

$$\boxed{\mathrm dS_m=C_{V,m}\frac{\mathrm dP}{P}+C_{P,m}\frac{\mathrm dV_m}{V_m-b}}$$

La détente adiabatique et réversible ne donne lieu ni à échange ni à création d'entropie. On a donc $\mathrm dS_m=0$. En divisant par $C_{V,m}$ puis en intégrant, il vient

$$\boxed{P(V_m-b)^\gamma=\mathrm{constante}.}$$

### Q10
#### Solution

On compte positivement les échanges **reçus par le gaz**. Pour une évolution en équilibre mécanique, $\delta W=-P\,\mathrm dV$. Si la proportion $\delta Q=\kappa\,\delta W$ vaut à chaque étape avec $\kappa$ constant, le premier principe donne :

$$
\begin{aligned}
nC_{V,m}\,\mathrm dT&=-(1+\kappa)P\,\mathrm dV,\\
\frac{\mathrm dT}{T}&=-(1+\kappa)(\gamma-1)\frac{\mathrm dV}{V-nb}.
\end{aligned}
$$

En utilisant l'équation d'état à $n$ constant :

$$\boxed{P(V_m-b)^q=\mathrm{constante}}$$

$$\boxed{q=1+(1+\kappa)(\gamma-1)}$$

Pendant la détente, $\delta W<0$. Le gaz très chaud cède vraisemblablement de la chaleur aux parois plus froides, donc $\delta Q<0$ et **$\kappa>0$**. Pour $\kappa=0$, on retrouve $q=\gamma$.

### Q11
#### Solution

L'extérieur est vide : seule la pression $P$ des gaz s'exerce sur le culot, d'aire $\pi a^2$. La force de poussée est dirigée selon $+\vec e_x$ et vaut $F_p=\pi a^2P$.

Pour les $n$ moles de gaz, $V_m-b=(V-nb)/n$. La loi de Q10 s'écrit donc $P(V-nb)^q=\mathrm{constante}$, et l'état initial $(P_i,V_c)$ fixe la constante. Avec $V(t)=V_c+\pi a^2X(t)$ :

$$\boxed{F_p(t)=\pi a^2P_i\left(\frac{V_c-nb}{V_c-nb+\pi a^2X(t)}\right)^{q}}$$

La force ne dépend du temps que par l'intermédiaire de la position $X(t)$. Elle décroît à mesure que le projectile avance.

### Q12
#### Solution

**Oui.** Le mouvement est unidimensionnel et, d'après Q11, la force ne dépend que de la position $X$ : ni de la vitesse, ni explicitement du temps. Elle dérive donc d'une énergie potentielle $E_p$ telle que $F_p=-\mathrm dE_p/\mathrm dX$. Pour $q>1$, en la choisissant nulle à l'infini :

$$\boxed{E_p(X)=\frac{P_i\,(V_c-nb)^q}{(q-1)\left(V_c-nb+\pi a^2X\right)^{q-1}}}$$

Le travail de $F_p$ entre deux positions est égal à la diminution de $E_p$ : il ne dépend que de ces positions. Ce caractère conservatif tient à la loi $P(V)$ de Q10. Le transfert thermique vers les parois n'y fait pas obstacle : il est déjà pris en compte dans l'exposant $q$.

## II.B — Balistique intérieure

### Q13
#### Solution

Dans le référentiel terrestre supposé galiléen, on applique le principe fondamental de la dynamique au projectile de masse $M$, en translation selon $\vec e_x$. Le poids et les frottements sont négligés et l'extérieur est vide. Il ne reste que la force de poussée de Q11 :

$$\boxed{M\ddot X=\pi a^2P_i\left(\frac{V_c-nb}{V_c-nb+\pi a^2X}\right)^{q}}$$

C'est une équation différentielle du second ordre, non linéaire. Les conditions initiales sont $X(0)=0$ et $\dot X(0)=0$.

### Q14
#### Solution

Posons $X_0=(V_c-nb)/(\pi a^2)$, homogène à une longueur. L'équation de Q13 devient

$$M\ddot X=\pi a^2P_i\left(\frac{X_0}{X_0+X}\right)^{q}.$$

On multiplie par $\dot X$ et on intègre entre le départ ($X=0$, vitesse nulle) et la sortie ($X=\ell$, vitesse $v_s$). C'est le théorème de l'énergie cinétique :

$$
\begin{aligned}
\tfrac12Mv_s^2&=\pi a^2P_iX_0^{\,q}\int_0^\ell\frac{\mathrm dX}{(X_0+X)^q}\\
&=\frac{\pi a^2P_iX_0}{q-1}\left[1-\left(\frac{X_0}{\ell+X_0}\right)^{q-1}\right].
\end{aligned}
$$

L'équation d'état à $t=0^+$ donne $\pi a^2X_0P_i=(V_c-nb)P_i=nRT_i$. Avec $p_s=Mv_s$, on obtient bien

$$p_s=p_\infty\sqrt{1-\left(\frac{X_0}{\ell+X_0}\right)^{q-1}}$$

avec

$$\boxed{X_0=\frac{V_c-nb}{\pi a^2}}$$

$$\boxed{p_\infty=\sqrt{\frac{2MnRT_i}{q-1}}}$$

Comme $q>1$, $p_s$ croît avec $\ell$ et tend vers $p_\infty$ pour $\ell\gg X_0$. **$p_\infty$ est l'impulsion maximale, celle que fournirait un canon infiniment long.**

L'énergie cinétique correspondante s'écrit, avec $q-1=(1+\kappa)(\gamma-1)$ :

$$
\begin{aligned}
\frac{p_\infty^2}{2M}&=\frac{nRT_i}{q-1}\\
&=\frac{nC_{V,m}T_i}{1+\kappa}.
\end{aligned}
$$

Dans une détente illimitée, le gaz se refroidit jusqu'à $T\to0$ et cède toute son énergie interne d'agitation thermique $nC_{V,m}T_i$. Le projectile en reçoit la fraction $1/(1+\kappa)$ sous forme de travail. Le reste est cédé aux parois sous forme de chaleur. Pour $\kappa=0$, toute cette énergie est convertie.

$p_\infty$ augmente avec la quantité de gaz produite et avec sa température initiale. Elle ne dépend pas de la géométrie du canon, qui fixe seulement l'échelle de longueur $X_0$.

## Partie III — Canon électromagnétique

## III.A — Ordres de grandeur

### Q15
#### Solution

Pour un fil rectiligne indéfini parcouru par le courant $I$ dans le sens $+z$, les invariances par translation et par rotation impliquent que les composantes cylindriques de $\vec B$ ne dépendent que de $r$. Le plan contenant le fil et $M$ est un plan de symétrie des courants : le champ magnétique lui est normal.

Sur le cercle d'axe $Oz$ et de rayon $r$, le théorème d'Ampère donne $2\pi r B_\theta=\mu_0 I$. À l'extérieur du fil :

$$\boxed{\vec B(M)=\frac{\mu_0 I}{2\pi r}\,\vec e_\theta}$$

### Q16
#### Solution

Le projectile part du repos avec l'accélération constante $a$ :

$$
\begin{aligned}
v(t)&=at,\\
X(t)&=\tfrac12at^2.
\end{aligned}
$$

La sortie a lieu lorsque $X(\Delta t)=\ell$, d'où

$$\boxed{\Delta t=\sqrt{\frac{2\ell}{a}}}$$

La vitesse de sortie est $v_s=a\,\Delta t=\sqrt{2a\ell}$. Or $v_s=p_s/m$, donc

$$\boxed{a=\frac{p_s^2}{2m^2\ell}}$$

Numériquement, $v_s=10/0{,}050=2{,}0\times10^2\ \mathrm{m\,s^{-1}}$. On en déduit $a=8{,}0\times10^2\ \mathrm{m\,s^{-2}}$ et $\Delta t=0{,}25\ \mathrm s$.

Pour un tir incliné, la composante du poids le long du canon a une norme au plus égale à $mg$. Son rapport à $ma$ est majoré par $g/a\simeq1{,}2\times10^{-2}$. **Il est donc légitime de négliger le poids, quelle que soit la direction du tir.**

### Q17
#### Solution

Un élément $\mathrm d\vec l$ d'un conducteur filiforme, orienté dans le sens du courant $I$ et placé dans un champ magnétique $\vec B$, subit la force de Laplace

$$\boxed{\mathrm d\vec F=I\,\mathrm d\vec l\wedge\vec B}$$

Le projectile se comporte comme un conducteur rectiligne de longueur $d$, qui relie les deux rails et que traverse le courant $I$. Dans un champ uniforme, la force résultante a pour norme $IdB|\sin\varphi|$, où $\varphi$ est l'angle entre le courant et le champ. Elle est la plus grande, et dirigée selon l'axe du canon, lorsque $\vec B$ est perpendiculaire au plan des rails : $F=IdB$.

Le principe fondamental de la dynamique, $ma=IdB$, donne alors l'intensité minimale du champ capable de communiquer l'accélération $a$ :

$$\boxed{B_0=\frac{ma}{Id}}$$

### Q18
#### Solution

D'après Q15, le champ d'un fil infini à la distance $r=d/2$ a pour norme $\mu_0I/(2\pi r)$, soit ici

$$B_0=\frac{\mu_0I}{\pi d}.$$

En reportant dans la relation de Q17, on obtient $ma=\mu_0I^2/\pi$. L'écartement $d$ se simplifie :

$$\boxed{I=\sqrt{\frac{\pi ma}{\mu_0}}}$$

Avec $ma=0{,}050\times8{,}0\times10^2=40\ \mathrm N$, on a $I^2\simeq9{,}7\times10^7\ \mathrm{A^2}$, soit

$$\boxed{I\simeq9{,}8\times10^3\ \mathrm A}$$

Il faut un courant de l'ordre de $10\ \mathrm{kA}$. Le champ correspondant vaut $B_0\simeq0{,}41\ \mathrm T$.

### Q19
#### Solution

L'énergie cinétique emportée par le projectile est $E_c=p_s^2/(2m)$. L'énergie électrique nécessaire au tir est assimilée à celle que dissipe la résistance $R$ pendant la durée $\Delta t$, soit $RI^2\Delta t$ à courant constant. Avec Q16 et Q18 :

$$
\begin{aligned}
I^2\Delta t&=\frac{\pi ma}{\mu_0}\sqrt{\frac{2\ell}{a}}\\
&=\frac{\pi m}{\mu_0}\sqrt{2a\ell}\\
&=\frac{\pi p_s}{\mu_0}.
\end{aligned}
$$

Le rendement s'écrit donc

$$
\begin{aligned}
\eta&=\frac{p_s^2/(2m)}{R\,\pi p_s/\mu_0}\\
&=\frac{R_u}{R},
\end{aligned}
$$

avec

$$\boxed{R_u=\frac{\mu_0p_s}{2\pi m}}$$

Avec les données de III.A, $p_s/m=2{,}0\times10^2\ \mathrm{m\,s^{-1}}$ et cette expression donne $R_u\simeq4\times10^{-5}\ \Omega$. L'énoncé annonce un ordre de grandeur plus petit, $10^{-7}\ \Omega$. La conclusion est la même dans les deux cas.

$R_u$ est très inférieure à la résistance d'un circuit réel. Par exemple, deux rails de cuivre de $25\ \mathrm m$ et de section $1\ \mathrm{cm^2}$ ont déjà une résistance voisine de $10^{-2}\ \Omega$. **Le rendement est donc très faible**, inférieur au pour cent : la quasi-totalité de l'énergie électrique est dissipée par effet Joule, ce qui justifie a posteriori de ne compter que ce terme. Un tel canon n'a d'intérêt que si la résistance du circuit est rendue extrêmement faible.

## III.B — Modélisation

### Q20
#### Solution

Le sens de parcours choisi détermine, par la règle de la main droite, la normale à la surface délimitée par le circuit. Pour le flux magnétique $\Phi$ à travers cette surface orientée, la loi de Faraday s'écrit

$$\boxed{\mathcal E_{\rm ind}=-\frac{\mathrm d\Phi}{\mathrm dt}.}$$

Sur la figure 7, le contour se déforme (induction de Lorentz) et le champ varie avec le courant (induction de Neumann). **Les deux effets coexistent** et la dérivée porte sur le flux total à travers le contour mobile.

### Q21
#### Solution

Avec le sens du courant de la figure 7, la loi des mailles donne $E_0+\mathcal E_{\rm ind}=R(X)I$. Le flux propre est $\Phi=L(X)I$. D'après Q20, on obtient en dérivant le produit

$$\boxed{E_0=R(X)I+L(X)\dot I+I\frac{\mathrm dL}{\mathrm dX}\dot X.}$$

### Q22
#### Solution

Le projectile, de longueur $d$ entre les rails, est parcouru par le courant $I$ et baigne dans le champ magnétique que crée le circuit lui-même. On suppose ce champ uniforme entre les rails, de norme $B$, et normal au plan du circuit.

D'après Q17, la force de Laplace sur le projectile vaut alors $F=IdB$. Elle est dirigée selon $+\vec e_x$ quel que soit le sens du courant, car $\vec B$ change de sens avec $I$ : elle tend à agrandir le circuit.

Quand le projectile avance de $\mathrm dX$ à courant fixé, la surface du circuit augmente de $d\,\mathrm dX$ et le flux propre de $Bd\,\mathrm dX$. Comme $\Phi=L(X)I$, on a $Bd=I\,\mathrm dL/\mathrm dX$, d'où

$$\boxed{F=I^2(t)\frac{\mathrm dL}{\mathrm dX}}$$

Le poids et les frottements étant négligés, le principe fondamental de la dynamique appliqué au projectile, en projection sur $\vec e_x$, donne l'équation mécanique :

$$\boxed{m\ddot X=I^2\frac{\mathrm dL}{\mathrm dX}}$$

**Remarque.** Cette justification suppose le projectile soumis au champ $B$ tout entier. Un bilan de puissance conduit à une force deux fois plus faible. On multiplie l'équation de Q21 par $I$, puis on retranche la variation de l'énergie magnétique $LI^2/2$. Il reste la puissance mécanique $F\dot X$ :

$$
\begin{aligned}
E_0I-RI^2&=LI\dot I+I^2\frac{\mathrm dL}{\mathrm dX}\dot X,\\
\frac{\mathrm d}{\mathrm dt}\left(\tfrac12LI^2\right)&=LI\dot I+\tfrac12I^2\frac{\mathrm dL}{\mathrm dX}\dot X,\\
F\dot X&=\tfrac12I^2\frac{\mathrm dL}{\mathrm dX}\dot X.
\end{aligned}
$$

L'écart vient de ce que le champ décroît de $B$ à zéro à la traversée du projectile : le champ moyen qui agit sur son courant est $B/2$. On conserve dans la suite la forme de l'énoncé.

### Q23
#### Solution

L'argument confond la longueur des rails et la longueur parcourue par le courant. Le projectile ferme le circuit à l'abscisse $X(t)$ : le courant quitte un rail à ce niveau et revient par l'autre. La portion des rails située au-delà n'est parcourue par aucun courant et ne contribue pas à la résistance. Seule compte la longueur $X(t)$ parcourue dans chaque rail, qui augmente au cours du tir.

Sur cette longueur, chaque rail est un conducteur ohmique homogène de conductivité $\gamma$ et de section $he$, de résistance $X/(\gamma he)$ si le courant est uniformément réparti dans la section. Les deux rails sont en série. Les autres résistances (projectile, générateur, portion fixe d'amenée du courant) sont négligées :

$$R(X)=\frac{2X}{\gamma he}.$$

La résistance est bien proportionnelle à $X$, avec

$$\boxed{\rho=\frac{2}{\gamma he}}$$

$\rho$ est une résistance linéique, en $\Omega\,\mathrm{m^{-1}}$.

### Q24
#### Solution

**Hypothèses.** On se place dans l'approximation des régimes quasi stationnaires : le théorème d'Ampère s'applique avec le courant $I(t)$. On néglige les effets de bord : les rails sont assimilés à deux plaques parallèles très longues, de grande hauteur devant leur écartement ($h\gg d$). Ils sont parcourus par des courants opposés, uniformément répartis sur la hauteur $h$.

Le plan $z=0$, plan médian des rails, est un plan de symétrie des courants : en ses points, $\vec B$ lui est perpendiculaire, donc porté par $\vec e_z$. Comme pour le solénoïde infini, on prend le champ uniforme entre les rails, de norme $B_0$, et nul à l'extérieur, où les contributions des deux courants opposés se compensent.

On applique le théorème d'Ampère à un contour rectangulaire situé dans un plan $x=\mathrm{constante}$ et traversé par un seul rail. Deux de ses côtés, de longueur $s<h$, sont parallèles à $\vec e_z$ : l'un entre les rails, l'autre à l'extérieur. Les côtés perpendiculaires à $\vec B$ ne contribuent pas à la circulation, le côté extérieur non plus. Le courant enlacé est la fraction $s/h$ du courant du rail :

$$B_0s=\mu_0I\frac sh.$$

D'où

$$\boxed{B_0\simeq\frac{\mu_0I}{h}}$$

Le flux propre à travers le circuit, de largeur $d$, vaut $B_0\,d\,X$ à une constante près. Avec $\Phi=L(X)I$ :

$$\boxed{\frac{\mathrm dL}{\mathrm dX}=\frac{\mu_0d}{h}}$$

### Q25
#### Solution

L'équation mécanique de Q22 et le résultat de Q24 donnent $m\ddot X=\mu_0dI^2/h$, soit

$$\boxed{\alpha=\frac{\mu_0d}{mh}}$$

Avec la force issue du bilan de puissance (remarque de Q22), $\alpha$ serait deux fois plus petit.

Dans l'équation électrique de Q21, on prend $R=\rho X$ et $L=\mu_0dX/h$, l'inductance de la partie fixe du circuit étant négligée. Le flux propre est proportionnel au produit $XI$ :

$$E_0=\rho XI+\frac{\mu_0d}{h}\frac{\mathrm d(XI)}{\mathrm dt}.$$

En divisant par $\rho$ et en développant la dérivée du produit, on retrouve la forme de l'énoncé avec $\tau=\mu_0d/(\rho h)$ et $\beta=E_0/\rho$. Avec $\rho=2/(\gamma he)$ :

$$
\boxed{\begin{aligned}
\tau&=\frac{\mu_0\gamma ed}{2},\\
\beta&=\frac{\gamma heE_0}{2}.
\end{aligned}}
$$

Les trois constantes sont positives.

Les termes $XI$ et $\tau\,\mathrm d(XI)/\mathrm dt$ ont la même dimension : **$\tau$ est un temps**. C'est le rapport $L(X)/R(X)$, indépendant de $X$ : la constante de temps du circuit inductif et résistif que forment les rails.

Le produit $Y=XI$ vérifie $Y+\tau\dot Y=\beta$ avec $Y(0)=0$, donc

$$X(t)I(t)=\beta\left(1-\mathrm e^{-t/\tau}\right).$$

$\tau$ est la durée caractéristique au bout de laquelle la chute de tension dans les rails équilibre la tension du générateur. Pour $t\gg\tau$, on a $\rho XI\simeq E_0$ : le courant décroît comme $1/X$ à mesure que le projectile avance.

## Bilan

Pour le jet d'eau, la portée fixe la vitesse, le débit fixe ensuite le diamètre, et le nombre de Reynolds impose une étude de perte de charge turbulente. La pression statique du jet libre reste la pression atmosphérique : **elle n'est pas sa pression dynamique**.

Pour le gaz, c'est le volume molaire disponible $V_m-b$ qui intervient dans l'équation d'état et la loi de détente. En électromagnétisme, il faut distinguer le flux lié $LI$, l'énergie stockée $LI^2/2$ et l'énergie dissipée par effet Joule.
