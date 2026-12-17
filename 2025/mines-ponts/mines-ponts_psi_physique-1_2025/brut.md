# Mines-Ponts PSI — Physique 1 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b10e535fb1a587a05d1fd4d3de557bac05f48000#diff-8fb883741db00225c8f262fff7524f1b1a75e78e3eacf046d94d9d0f2fb8d648) |

## Présentation du sujet

L'épreuve comporte **25 questions** à traiter en **3 heures, sans calculatrice**. Les réponses aux Q11, Q13, Q14, Q16 à Q19 et Q22 à Q25 se limitent aux lois physiques et à l'analyse des équations. Les calculs de dimensionnement et de performance des armes restent hors du corrigé.

## Partie I — Canon à eau

### Q1
#### Solution

On néglige l'action de l'air. Une particule d'eau issue de $O$ avec la vitesse $v_0$ inclinée de $\theta$ sur l'horizontale a pour coordonnées :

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

Sur une surface plane d'aire $A$ soumise à deux pressions uniformes, la résultante normale des forces de pression est

$$\boxed{F_n=A(P_1-P_2)}$$

La normale positive est orientée de la face 1 vers la face 2. Dans le vide, la pression sur la seconde face est nulle. Pour un état initial fixé, la loi de Q10 détermine la pression en fonction du seul volume. Comme celui-ci dépend uniquement de $X$, la force est une fonction $F_p(X)$ de la position.

### Q12
#### Solution

**Oui, dans le modèle unidimensionnel retenu.** La force de Q11 est une fonction continue de la seule position. Elle dérive de l'énergie potentielle

$$E_p(X)=-\int_0^X F_p(u)\,\mathrm du.$$

En effet, $F_p(X)=-\mathrm dE_p/\mathrm dX$. Son travail ne dépend donc que des positions initiale et finale.

## II.B — Balistique intérieure

### Q13
#### Solution

Dans le référentiel terrestre supposé galiléen, on projette le principe fondamental de la dynamique suivant l'axe de translation. Le poids et les frottements sont négligés et la réaction normale est transversale. Il reste

$$\boxed{M\ddot X(t)=F_p\bigl(X(t)\bigr).}$$

La position initiale est $X(0)=0$ et le départ se fait au repos, soit $\dot X(0)=0$.

### Q14
#### Solution

Le quotient $X_0/(\ell+X_0)$ est sans dimension. Ainsi **$X_0$ est une longueur et $p_\infty$ une quantité de mouvement**.

Pour $q>1$ et $X_0>0$, le quotient élevé à la puissance $q-1$ tend vers zéro lorsque la longueur tend vers l'infini.

$$\boxed{\lim_{\ell\to+\infty}p_s=p_\infty.}$$

À longueur finie, le facteur sous la racine est strictement inférieur à 1. La limite est donc une borne supérieure, sans être atteinte.

## Partie III — Canon électromagnétique

## III.A — Ordres de grandeur

### Q15
#### Solution

Pour un fil rectiligne indéfini parcouru par le courant $I$ dans le sens $+z$, les invariances par translation et par rotation impliquent que les composantes cylindriques de $\vec B$ ne dépendent que de $r$. Le plan contenant le fil et $M$ est un plan de symétrie des courants : le champ magnétique lui est normal.

Sur le cercle d'axe $Oz$ et de rayon $r$, le théorème d'Ampère donne $2\pi r B_\theta=\mu_0 I$. À l'extérieur du fil :

$$\boxed{\vec B(M)=\frac{\mu_0 I}{2\pi r}\,\vec e_\theta}$$

### Q16
#### Solution

Le résultat cinématique général pour une translation depuis le repos à accélération constante $a$ est :

$$
\begin{aligned}
v(t)&=at,\\
x(t)-x(0)&=\tfrac12at^2.
\end{aligned}
$$

La vitesse moyenne sur l'intervalle est la moitié de la vitesse finale. Pour un déplacement $\ell$ depuis le repos, on retient la racine positive de $\ell=a(\Delta t)^2/2$.

$$\boxed{\Delta t=\sqrt{\frac{2\ell}{a}}.}$$

Pour une inclinaison $\theta$ sur l'horizontale, la composante du poids le long du mouvement a pour norme $mg|\sin\theta|$. Son rapport à $ma$ est majoré par $g/a$. L'approximation est donc justifiée quelle que soit l'inclinaison si $g\ll a$.

### Q17
#### Solution

Pour un conducteur d'essai dans un champ **extérieur**, la force élémentaire de Laplace est :

$$\boxed{\mathrm d\vec F=I\,\mathrm d\vec l\times\vec B_{\rm ext}}$$

$\mathrm d\vec l$ est orienté dans le sens conventionnel du courant. Pour un segment droit dans un champ uniforme, l'intégrale est $I\vec l\times\vec B_{\rm ext}$. À normes fixées, la force est maximale lorsque le segment et le champ sont perpendiculaires, car le sinus de l'angle entre eux vaut alors 1.

### Q18
#### Solution

L'énoncé adopte le modèle d'**un seul fil infini**, étudié en Q15. Une superposition des champs de deux fils correspondrait à un autre modèle.

### Q19
#### Solution

Pour une résistance positive, l'énergie dissipée par effet Joule sur un intervalle est :

$$\boxed{E_J=\int_{t_1}^{t_2}R(t)I(t)^2\,\mathrm dt}$$

Le rendement est le rapport de l'énergie cinétique $E_c$ à l'énergie électrique reçue. À intensité constante, si l'on modélise cette dernière par $RI^2\Delta t$, on obtient

$$
\begin{aligned}
R_u&=\frac{E_c}{I^2\Delta t},\\
\eta&=\frac{R_u}{R}.
\end{aligned}
$$

Si $R$ est la seule résistance ohmique, on assimile ainsi l'énergie reçue aux pertes Joule. Cette approximation suppose que ces pertes dominent le bilan. Avec la valeur de $R_u$ indiquée, le rendement est très faible si $R\gg10^{-7}\ \Omega$.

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

L'énergie stockée dans une inductance linéaire est $E_B=LI^2/2$. En l'absence d'autres pertes que l'effet Joule, on a $\mathcal P_{\rm mec}=E_0I-RI^2-\mathrm dE_B/\mathrm dt$. Multiplions l'équation de Q21 par $I$ et dérivons séparément l'énergie stockée.

$$
\begin{aligned}
E_0 I-RI^2&=LI\dot I+I^2\dot L,\\
\frac{\mathrm dE_B}{\mathrm dt}&=LI\dot I+\frac12 I^2\dot L.
\end{aligned}
$$

Par soustraction, il vient

$$\boxed{\mathcal P_{\rm mec}=\tfrac12 I^2\dot L.}$$

**La formule imprimée en Q22 est incompatible avec ce bilan.** En la multipliant par $\dot X$, on obtiendrait $I^2\dot L$, soit le double de la puissance disponible. Le facteur $1/2$ manque si $L$ est bien l'inductance propre de Q21.

### Q23
#### Solution

Pour un fil homogène de longueur $s$, de section constante $A$ et de conductivité $\gamma$, la loi d'Ohm locale intégrée donne

$$\boxed{R_{\rm fil}=\frac{s}{\gamma A}}$$

La longueur qui intervient est celle du **trajet parcouru par le courant**. Au-delà du contact mobile, le circuit est ouvert. La longueur totale $\ell$ ne fixe donc pas la résistance. Si les contributions fixes sont négligeables et la section uniforme, la longueur parcourue et la résistance sont proportionnelles à $X$.

Dans $R(X)=\rho X$, **$\rho$ s'exprime en $\Omega\,\mathrm{m^{-1}}$**, et non en $\Omega\,\mathrm m$ comme une résistivité.

### Q24
#### Solution

Dans l'approximation des régimes quasi stationnaires, on peut appliquer le théorème d'Ampère comme pour un solénoïde long. On suppose les courants uniformément répartis sur la hauteur $h$ et symétriques par rapport au plan médian. Le champ lui est alors normal. On le suppose uniforme à l'intérieur et négligeable à l'extérieur, loin des bords.

Choisissons un contour rectangulaire traversant un seul conducteur, avec un côté de longueur $s<h$ parallèle au champ intérieur et le côté opposé à l'extérieur. Les côtés transversaux ne contribuent pas à la circulation et le courant enlacé vaut $Is/h$. On obtient donc

$$B_0s\simeq\mu_0 I\frac{s}{h}.$$

Ainsi **$B_0\simeq\mu_0 I/h$**. Cette estimation néglige les effets de bord. La variation d'inductance par unité de longueur s'exprime en $\mathrm{H\,m^{-1}}$.

### Q25
#### Solution

La première équation $\ddot X=\alpha I^2$ impose

$$\boxed{[\alpha]=\mathrm{m\,s^{-2}\,A^{-2}}}$$

En posant $Y=XI$, la seconde équation devient

$$Y+\tau\dot Y=\beta.$$

Par homogénéité, $\beta$ s'exprime en $\mathrm{m\,A}$ et **$\tau$ a la dimension d'un temps**. La solution vérifie

$$Y(t)-\beta=\bigl(Y(0)-\beta\bigr)\mathrm e^{-t/\tau}.$$

Ainsi $\tau$ est le temps de relaxation électrique du produit $XI$ vers $\beta$.

Lorsque l'inductance et la résistance sont proportionnelles à $X>0$, leur rapport est constant. Avec $\Phi=LI$, la loi de maille de Q21 donne

$$\Phi+\frac LR\dot\Phi=\frac LR E_0.$$

Le flux étant proportionnel à $Y$, on reconnaît $\tau=L/R$.

## Bilan

Pour le jet d'eau, la portée fixe la vitesse, le débit fixe ensuite le diamètre, et le nombre de Reynolds impose une étude de perte de charge turbulente. La pression statique du jet libre reste la pression atmosphérique : **elle n'est pas sa pression dynamique**.

Pour le gaz, c'est le volume molaire disponible $V_m-b$ qui intervient dans l'équation d'état et la loi de détente. En électromagnétisme, il faut distinguer le flux lié $LI$, l'énergie stockée $LI^2/2$ et l'énergie dissipée par effet Joule.
