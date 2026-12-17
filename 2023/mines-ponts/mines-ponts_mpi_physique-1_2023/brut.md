# Mines-Ponts MPI — Physique 1 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f98e95e3d47f0a85a43bdf8bec188bcec0de930b#diff-0f55f1571207943c2df86be343a1b74e363ba00b84dc13e4e8884ffa8b803dd9) |

## Présentation du sujet

L’épreuve dure 3 h, sans calculatrice. Ses 34 questions illustrent trois fonctions spéciales : la fonction de Lambert pour déterminer un temps de vol, l’intégrale elliptique complète de première espèce pour calculer la période d’un pendule, et la fonction d’erreur pour décrire la diffusion thermique et la solidification d’une coulée de lave. Les trois parties sont indépendantes.

## Partie I — La fonction de W de Lambert

### I.A — Tir d’un projectile sans frottements

On oriente $Oy$ horizontalement dans le sens du mouvement et $Oz$ verticalement vers le haut. On note $V_h=v_0\cos\theta_0$ et $V_z=v_0\sin\theta_0$ les composantes initiales de la vitesse. On considère un départ oblique vers le haut.

### Q1
#### Solution

Un référentiel est **galiléen** si tout point matériel isolé y est au repos ou en mouvement rectiligne uniforme. Le référentiel terrestre ne l’est pas rigoureusement, notamment du fait de la rotation de la Terre. Pour une expérience locale et brève devant la durée du jour, on peut l’assimiler à un référentiel galiléen si les effets d’inertie résiduels, en particulier l’accélération de Coriolis, sont négligeables à la précision cherchée. On utilise alors la pesanteur locale $\vec g=-g\vec u_z$.

### Q2
#### Solution

Seul le poids agit : $m\ddot{\vec r}=-mg\vec u_z$. En intégrant avec $\vec r(0)=\vec 0$ et $\vec v(0)=V_h\vec u_y+V_z\vec u_z$, on obtient
$$
\begin{aligned}
x(t)&=0,\\
y(t)&=V_h t,\\
z(t)&=V_z t-\tfrac12gt^2.
\end{aligned}
$$
**Le mouvement est plan** : le point reste dans le plan vertical $x=0$.

### Q3
#### Solution

En éliminant $t=y/V_h$, on trouve
$$\boxed{z(y)=y\tan\theta_0-\frac{g}{2V_h^2}y^2.}$$
C’est une **parabole** de concavité tournée vers le bas. Elle est symétrique par rapport à la verticale passant par son sommet, d’abscisse $V_hV_z/g$.

### Q4
#### Solution

Au sommet, $\dot z=V_z-gt$ s’annule, soit $t_S=V_z/g$. Les coordonnées, dans l’ordre $(x,y,z)$, sont
$$\boxed{S=\left(0,\frac{V_hV_z}{g},\frac{V_z^2}{2g}\right).}$$
La portée $\ell$ est la distance horizontale entre le départ et le retour au sol. La racine non nulle de $z(t)=0$ est $2V_z/g$, d’où
$$\boxed{\ell=\frac{v_0^2}{g}\sin(2\theta_0).}$$
À vitesse initiale fixée, le maximum est atteint pour **$\theta_0=\pi/4=45^\circ$** et vaut $\ell_{\max}=v_0^2/g$.

### I.B — Tir d’un projectile avec frottements

### Q5
#### Solution

Le frottement est $\vec f=-\alpha\vec v$ : sa puissance est négative. Le rapport d’une force à une vitesse donne $[\alpha]=\mathsf{M\,T^{-1}}$, soit des $\mathrm{kg\,s^{-1}}$. Le temps caractéristique est
$$\boxed{\tau=\frac{m}{\alpha}.}$$
La composante normale au plan initial vérifie $\dot v_x=-v_x/\tau$ avec $v_x(0)=0$. Elle reste nulle : **le mouvement reste plan**.

### Q6
#### Solution

La loi de Newton donne $\dot{\vec v}+\vec v/\tau=-g\vec u_z$. Avec les conditions initiales de Q2,
$$
\begin{aligned}
v_y(t)&=V_h e^{-t/\tau},\\
v_z(t)&=(V_z+g\tau)e^{-t/\tau}-g\tau.
\end{aligned}
$$
Une seconde intégration donne $x(t)=0$ et
$$
\begin{aligned}
\boxed{y(t)=\tau V_h(1-e^{-t/\tau})},\\
\boxed{z(t)=\tau(V_z+g\tau)(1-e^{-t/\tau})-g\tau t}.
\end{aligned}
$$

### Q7
#### Solution

Pour $t\ll\tau$, le développement de l’exponentielle donne
$$
\begin{aligned}
y(t)&=V_h t-\frac{V_h}{2\tau}t^2+O(t^3),\\
z(t)&=V_z t-\frac12\left(g+\frac{V_z}{\tau}\right)t^2+O(t^3).
\end{aligned}
$$
Au premier ordre, le mouvement est **rectiligne uniforme suivant la tangente initiale**. La courbure apparaît à l’ordre suivant : par élimination de $t$ au voisinage du départ,
$$z(y)=y\tan\theta_0-\frac{g}{2V_h^2}y^2+O(y^3).$$

### Q8
#### Solution

Après extinction du transitoire, pour $t\gg\tau$,
$$
\begin{aligned}
y(t)&\simeq \tau V_h,\\
z(t)&\simeq \tau(V_z+g\tau)-g\tau t.
\end{aligned}
$$
La descente devient verticale et uniforme, de vitesse limite
$$\boxed{\vec v_\infty=-g\tau\vec u_z.}$$
Si le temps de vol $t_*$ est grand devant $\tau$, le projectile retombe **au voisinage de $y=\tau V_h$**, en $z=0$. À temps de vol fini, il retombe toujours un peu avant cette verticale, car $1-e^{-t_*/\tau}<1$.

### Q9
#### Solution

Pour un vol long devant $\tau$, on distingue :

1. **Départ** : la trajectoire suit d’abord la direction de $\vec v_0$.
2. **Incurvation** : la vitesse horizontale décroît ; la tangente devient horizontale au sommet, à $t_S=\tau\ln(1+V_z/(g\tau))$, puis s’incline vers le bas.
3. **Régime terminal** : le déplacement horizontal devient négligeable et le projectile descend presque verticalement à la vitesse $v_\infty=g\tau$, près de $y=\tau V_h$.

La trajectoire **n’est plus symétrique** par rapport à la verticale du sommet.

### Q10
#### Solution

Pour $t_*$ de l’ordre de $\tau$, le sol interrompt la descente avant qu’une longue phase verticale uniforme ne s’établisse. En notant $y_\infty=\tau V_h$, l’élimination de $t$ dans Q6 donne
$$z(y)=\frac{V_z+g\tau}{V_h}y+g\tau^2\ln(1-y/y_\infty).$$
La courbe est concave, tangente en $O$ à la direction initiale. La branche descendante se redresse, mais frappe le sol en $A$ **avec une pente finie**, à gauche de $y_\infty$.

```text
z
^               S
|           .-'' ''-.
|       .-'          `.
|    .-'               \
| .-'                   \
O------------------------A---------|----> y
                         ell       y_inf
```

### I.C — La portée maximale d’un tir avec frottement

### Q11
#### Solution

Pour $T(s)=s e^s$, la dérivée est $T'(s)=(1+s)e^s$. On en déduit le tableau de variation.

$$
\begin{array}{c|ccccc}
s & -\infty & & -1 & & +\infty \\
\hline
T'(s) & & - & 0 & + & \\
T(s) & 0^- & \searrow & -1/e & \nearrow & +\infty
\end{array}
$$

Le **minimum global est $\beta=-1/e$**. Le croquis montre l’asymptote horizontale à gauche, le minimum à tangente horizontale et le passage par l’origine.

```text
                         T(s)
                           ↑               ╱
                           │             ╱
                           │          _╱
                           │     _.-´
───────────────────────────O─────────────────→ s
········\_______●_____.-´  │
               −1          0
```

On inverse la branche $s\geq-1$, dont l’image est $[\beta,+\infty[$. Sa symétrique par rapport à la droite $Y=X$ est le graphe de **$W$**.

La fonction $W$ croît de $-1$ à $+\infty$. Son graphe a une tangente verticale en $(\beta,-1)$.

### Q12
#### Solution

$T(0)=0$ sur la branche retenue, donc **$W(0)=0$**. On applique Euler explicite à $W'(x)=1/(x+\exp W(x))$ :

```python
from math import exp
import matplotlib.pyplot as plt

h = 0.0001
n = 25000
x = [k*h for k in range(n)]
w = [0.0]*n
for k in range(n - 1):
    w[k + 1] = w[k] + h/(x[k] + exp(w[k]))

plt.plot(x, w)
plt.xlabel("x")
plt.ylabel("W(x)")
plt.show()
```

### Q13
#### Solution

Posons $s=t/\tau$ et $u=-(1+V_z/(g\tau))$. L’équation $z(t)=0$ de Q6 se réécrit
$$s+u-u e^{-s}=0.$$
Dans la formule fournie, appliquée à $s$, on prend $a=1$, $b=u$, $c=-u$ et $d=-1$. On obtient $s=-u+W(ue^u)$.

En effet, l’équation équivaut à $(s+u)e^{s+u}=ue^u$. Comme $u<-1$, l’antécédent $u$ lui-même correspond au départ $s=0$, tandis que $W(ue^u)\in]-1,0[$ correspond au retour.
$$\boxed{t_*=\tau\bigl[W(ue^u)-u\bigr]>0.}$$

### Q14
#### Solution

Avec $w=W(ue^u)$, l’identité $w e^w=u e^u$ donne $e^{-t_*/\tau}=e^{u-w}=w/u$. Par conséquent,
$$\boxed{\ell=\tau v_0\cos\theta_0\left(1-\frac{W(ue^u)}{u}\right).}$$

### Q15
#### Solution

Posons $\gamma=v_0/(g\tau)$ et $w=W((\gamma^2-1)/e)$. Pour $\gamma\ne1$, la formule fournie s’écrit
$$\sin\theta_{\max}=\frac{\gamma w}{\gamma^2-1-w}.$$
Ici $v_\infty=3{,}92\ \mathrm{m\,s^{-1}}$ et $\gamma\simeq2{,}55$, d’où $(\gamma^2-1)/e\simeq2{,}03$.

Sur la figure 2, à l’extrémité droite du graphe, on lit $W(2)\simeq0{,}85$. L’abscisse calculée est très proche de $2$, ce qui donne $w\simeq0{,}85$ à la précision graphique. On en tire $\sin\theta_{\max}\simeq0{,}47$, soit
$$\boxed{\theta_{\max}\simeq28^\circ.}$$

## Partie II — L’intégrale elliptique de première espèce

### Q16
#### Solution

On mesure $\theta$ à partir de la verticale descendante. La force exercée par la tige a un moment nul en $O$. Le moment du poids dans le sens des $\theta$ croissants vaut $-mg\ell\sin\theta$. Le théorème du moment cinétique donne donc
$$\boxed{\ddot\theta+\frac{g}{\ell}\sin\theta=0.}$$
Les conditions initiales sont $\theta(0)=\theta_0$ et $\dot\theta(0)=0$.

### Q17
#### Solution

Aux petits angles, $\sin\theta\simeq\theta$ en radians. On obtient un oscillateur harmonique de pulsation $\omega_0=\sqrt{g/\ell}$, de solution $\theta(t)=\theta_0\cos(\omega_0 t)$. Sa période est
$$\boxed{T_0=2\pi\sqrt{\frac{\ell}{g}}.}$$

### Q18
#### Solution

La force de liaison ne travaille pas. La conservation de l’énergie mécanique entre le lâcher et le passage à l’angle $\theta$ donne
$$\tfrac12m\ell^2\dot\theta^2=mg\ell(\cos\theta-\cos\theta_0).$$
Ainsi
$$\boxed{\dot\theta=\pm\sqrt{\frac{2g}{\ell}(\cos\theta-\cos\theta_0)}.}$$
Le signe est négatif pendant la première descente. Par symétrie du potentiel et réversibilité du mouvement, le trajet de $\theta_0$ à $0$ dure un quart de période. En séparant les variables,
$$\boxed{T=\frac{2T_0}{\pi}\int_0^{\theta_0}\frac{d\theta}{\sqrt{2(\cos\theta-\cos\theta_0)}}.}$$

### Q19
#### Solution

La courbe de $f(x)=1+\sqrt{x}$ est croissante et concave. Elle passe par $(0,1)$, $(1,2)$, $(4,3)$ et $(9,4)$.

Sur chacune des neuf bases $[j,j+1]$, pour $j=0,\ldots,8$, le rectangle a pour hauteur $1+\sqrt{j+1/2}$. La courbe pointillée passe par le milieu marqué de chaque bord supérieur.

```text
  f(x)
4                                         ├─●──┐
                                     ├─●──│·   │
                               ·├─●──│    │    │
                         ··├─●──│    │    │    │
3                   ··├─●──│    │    │    │    │
                ·├─●──│    │    │    │    │    │
            ├─●──│    │    │    │    │    │    │
       ├─●──│    │    │    │    │    │    │    │
2     ·│·   │    │    │    │    │    │    │    │
  ┌─●──│    │    │    │    │    │    │    │    │
  │·   │    │    │    │    │    │    │    │    │
  │    │    │    │    │    │    │    │    │    │
1 ·    │    │    │    │    │    │    │    │    │
  │    │    │    │    │    │    │    │    │    │
  │    │    │    │    │    │    │    │    │    │
  │    │    │    │    │    │    │    │    │    │
0 └────┴────┴────┴────┴────┴────┴────┴────┴────┴→ x
  0    1    2    3    4    5    6    7    8    9
```

La somme des aires est
$$I_9=\sum_{j=0}^{8}(1+\sqrt{j+1/2})\simeq27{,}054.$$
La valeur exacte est $I=[x+\tfrac23x^{3/2}]_0^9=27$. Par stricte concavité, le rectangle médian surestime l’intégrale sur chaque intervalle ; le découper en deux réduit cette surestimation. Avec dix-huit rectangles, $I_{18}\simeq27{,}020$. **L’erreur diminue, d’environ $0{,}054$ à $0{,}020$** ; la division par quatre n’est pas une règle applicable ici, la dérivée seconde n’étant pas bornée près de $0$.

### Q20
#### Solution

Le paramètre est $x=\sin^2(\theta_0/2)$, soit $x=1/4$ pour $\theta_0=\pi/3$. La ligne 11 du sujet omet la division de l’angle par deux. Avec cette correction, le code complété est le suivant.

```python
import math as m

def f(x, phi):
    return 1 / m.sqrt(1 - x * m.sin(phi)**2)

S = 0.
N = 100
a = 0.
b = m.pi / 2.
pas = (b - a) / N
theta_0 = m.pi / 3.
x = m.sin(theta_0 / 2)**2
for i in range(N):
    phi = a + (i + 0.5) * pas
    S = S + f(x, phi)

print(pas * S)
```

On obtient **$K(1/4)\simeq1{,}686$** avec 100 rectangles.

### Q21
#### Solution

Sur la figure 4, à $50^\circ$, on lit $r=T/T_0\simeq1{,}05$, à mi-chemin entre $1{,}0$ et $1{,}1$.

Ainsi **$T\simeq1{,}05\ \mathrm{s}$**. Une horloge qui attribue $1\ \mathrm{s}$ à chaque période indique une heure après 3 600 périodes. Le temps réel écoulé dépasse alors une heure de $3600(r-1)\ \mathrm{s}$, soit **environ 3 min de retard**. Si l’on fixe plutôt une heure de temps réel, le retard de l’indication vaut $3600(1-1/r)\ \mathrm{s}$, soit environ $2\ \mathrm{min}\ 51\ \mathrm{s}$.

### Q22
#### Solution

Une marque sur la circonférence d’une roue, par exemple sur la bande de roulement d’un pneu de vélo, **décrit une cycloïde par rapport au sol** lorsque la roue roule sans glisser sur une droite.

## Partie III — La fonction d’erreur de Gauss : $\operatorname{erf}$

### III.A — Introduction au problème de Stefan

### Q23
#### Solution

Kelvin interprétait le flux de surface comme celui du refroidissement par conduction d’une Terre initialement chaude. **La convection du manteau** continue d’alimenter en chaleur la couche superficielle conductrice et permet de maintenir un flux de surface élevé sur une durée bien plus longue. Les désintégrations radioactives fournissent aussi une source de chaleur interne.

### Q24
#### Solution

L’énergie traversant $dS$ dans le sens de la normale $\vec n$ pendant $dt$ est
$$\delta Q=\vec j_Q\cdot\vec n\,dS\,dt.$$
La densité de flux thermique est une puissance surfacique, en $\mathrm{W\,m^{-2}}$, de dimension $\mathsf{M\,T^{-3}}$. La loi de Fourier pour la conduction dans un milieu isotrope en équilibre thermodynamique local, en régime de réponse linéaire, est
$$\boxed{\vec j_Q=-\kappa\,\vec\nabla T.}$$
Avec $\kappa>0$, le transfert s’effectue vers les basses températures. La conductivité s’exprime en **$\mathrm{W\,m^{-1}\,K^{-1}}$**, de dimension $\mathsf{M\,L\,T^{-3}\,\Theta^{-1}}$.

### Q25
#### Solution

En notant $j_Q$ la composante selon $+\vec u_y$, l’énergie nette reçue est, au premier ordre en $dy$ et $dt$,
$$
\begin{aligned}
\delta Q&=[j_Q(y,t)-j_Q(y+dy,t)]S\,dt,\\
&=-\partial_y j_Q\,S\,dy\,dt.
\end{aligned}
$$
La tranche mésoscopique contient assez de particules pour définir une température locale, tout en étant petite devant l’échelle des variations de température. Sans travail ni source interne,
$$
\begin{aligned}
dU&=-\partial_y j_Q\,S\,dy\,dt,\\
dU&=\rho c S\,dy\,\partial_t T\,dt.
\end{aligned}
$$
Dans un milieu homogène à coefficients constants, la loi de Fourier conduit à
$$\boxed{\partial_t T=D\,\partial_{yy}T.}$$
La diffusivité $D=\kappa/(\rho c)$ a la dimension $\mathsf{L^2\,T^{-1}}$ et se mesure en $\mathrm{m^2\,s^{-1}}$. Le produit $Dt$ a la dimension du carré d’une longueur. La longueur affectée par la diffusion est donc de l’ordre de **$\sqrt{Dt}$**.

### Q26
#### Solution

La transformation $\theta=(T-T_1)/(T_0-T_1)$ étant affine à coefficients constants,
$$\boxed{\partial_t\theta=D\,\partial_{yy}\theta.}$$
Les conditions sont
$$
\begin{aligned}
\theta(y,0)&=0 &&(y>0),\\
\theta(0,t)&=1 &&(t>0),\\
\lim_{y\to+\infty}\theta(y,t)&=0 &&(t>0).
\end{aligned}
$$

### Q27
#### Solution

Pour $\eta=y/(2\sqrt{Dt})$, on a $\partial_t\eta=-\eta/(2t)$ à $y$ fixé, et $\partial_y\eta=1/(2\sqrt{Dt})$ à $t$ fixé. En notant les dérivées du profil par des primes,
$$
\begin{aligned}
\partial_t\theta&=-\frac{\eta}{2t}\theta',\\
D\,\partial_{yy}\theta&=\frac{1}{4t}\theta''.
\end{aligned}
$$
L’équation de la chaleur se réduit à
$$\boxed{\theta''+2\eta\theta'=0.}$$

### Q28
#### Solution

La dérivée $\varphi=\theta'$ vérifie $\varphi'=-2\eta\varphi$, donc $\varphi=C e^{-\eta^2}$. En intégrant depuis $0$ et en imposant $\theta(+\infty)=0$, on obtient, grâce à l’intégrale de Gauss,
$$\boxed{\theta(\eta)=1-\frac{2}{\sqrt{\pi}}\int_0^\eta e^{-z^2}\,dz.}$$
Le profil dimensionné est donc
$$\boxed{T(y,t)=T_0+(T_1-T_0)\frac{2}{\sqrt{\pi}}\int_0^{y/(2\sqrt{Dt})}e^{-z^2}\,dz.}$$

### III.B — Formation d’une croûte de lave solide

### Q29
#### Solution

Cette fois, $\theta=(T-T_0)/(T_f-T_0)$ vérifie $\theta(0)=0$ et $\theta(\lambda)=1$, où $\lambda=y_s/(2\sqrt{Dt})$. Toute solution de Q27 est de la forme $A+B\operatorname{erf}(\eta)$. Les deux conditions donnent
$$\boxed{\theta(\eta)=\frac{\operatorname{erf}(\eta)}{\operatorname{erf}(\lambda)}.}$$
Ce profil vaut dans le solide, pour $0\leq\eta\leq\lambda$.

### Q30
#### Solution

Notons $h_f=h_{\mathrm{sol}\to\mathrm{liq}}(T_f)>0$. La masse solidifiée est $\rho S\,dy_s$. L’énergie **libérée**, comptée positivement, est
$$\boxed{\delta Q_{\mathrm{lib}}=\rho S\,dy_s\,h_f.}$$

### Q31
#### Solution

Au contact de l’interface, le flux de chaleur dans le solide est dirigé vers la surface, donc vers les $y$ décroissants. Le liquide isotherme ne transporte pas de chaleur par conduction. L’énergie évacuée côté solide pendant $dt$ est $-j_Q(y_s^-,t)S\,dt$. Son égalité à la chaleur libérée en Q30 donne
$$\boxed{\rho h_f\frac{dy_s}{dt}=\kappa\left.\frac{\partial T}{\partial y}\right|_{y_s^-}.}$$

### Q32
#### Solution

La dérivée de la fonction d’erreur et la position $y_s=2\lambda\sqrt{Dt}$ donnent
$$
\begin{aligned}
\left.\partial_y T\right|_{y_s^-}
&=\frac{(T_f-T_0)e^{-\lambda^2}}{\sqrt{\pi Dt}\operatorname{erf}(\lambda)},\\
\frac{dy_s}{dt}&=\lambda\sqrt{\frac{D}{t}}.
\end{aligned}
$$
En reportant dans Q31, le facteur $t^{-1/2}$ s’élimine. Avec $\kappa=\rho cD$, il reste
$$\boxed{\frac{e^{-\lambda^2}}{\lambda\operatorname{erf}(\lambda)}=\frac{\sqrt{\pi}\,h_f}{c(T_f-T_0)}.}$$

### Q33
#### Solution

On peut utiliser la **dichotomie** sur
$$G(x)=x e^{x^2}\operatorname{erf}(x)-\frac{c(T_f-T_0)}{\sqrt{\pi}\,h_f}.$$
Sur $[0,+\infty[$, $G$ est continue, strictement croissante, négative en $0$ et de limite $+\infty$. La racine positive est unique. On l’encadre entre deux valeurs de signes opposés de $G$, puis on conserve à chaque étape la moitié de l’intervalle qui encadre encore la racine, jusqu’à la précision voulue.

### Q34
#### Solution

En notant $F(x)=e^{-x^2}/(x\operatorname{erf}(x))$, l’ordonnée à inverser est
$$\frac{\sqrt{\pi}\,h_f}{c(T_f-T_0)}\simeq\frac{1{,}77\times400}{1000}\simeq0{,}71.$$
Sur la figure 7, l’horizontale d’ordonnée $0{,}71$ coupe la courbe vers **$\lambda\simeq0{,}86$**. Pour six mois, soit environ $1{,}57\times10^7\ \mathrm{s}$, et $D=7\times10^{-7}\ \mathrm{m^2\,s^{-1}}$,
$$\boxed{y_s=2\lambda\sqrt{Dt}\simeq5{,}7\ \mathrm{m},\ \text{soit environ six mètres}.}$$
Sur la figure 8, vers $0{,}5$ an, on lit environ $6\ \mathrm{m}$ pour Kilauea Iki et $5\ \mathrm{m}$ pour Makaopuhi. Le point d’Alae le plus proche précède cette date et donne environ $5{,}5\ \mathrm{m}$ vers $0{,}43$ an. **La prévision est compatible avec ces mesures à l’échelle du graphique** et proche de la courbe théorique tracée, qui donne environ $6\ \mathrm{m}$ à six mois.

## Bilan

L’inversion par $W$ distingue l’instant du départ de celui du retour au sol. Pour le pendule, l’énergie fournit la période exacte sans résoudre l’équation horaire. Pour la lave, la diffusion fixe la loi en $\sqrt t$, mais c’est le bilan de chaleur latente à l’interface qui en fixe le coefficient.
