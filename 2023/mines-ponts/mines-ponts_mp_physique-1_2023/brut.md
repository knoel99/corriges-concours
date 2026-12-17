# Mines-Ponts MP — Physique 1 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/92559c5809eb22b7f690172b533a26df5bed8ffb#diff-f40e64bb917c227439b7a82cf6338cf8cb06138470abcbccdd871dfe169cfd36) |

## Présentation du sujet

Première épreuve de physique du concours commun Mines-Ponts 2023 (concours Mines-Télécom et Centrale-Supélec cycle international), filière MP : durée 3 heures, calculatrice interdite, énoncé de 7 pages, **34 questions** réparties en **trois parties indépendantes**, articulées autour de trois « fonctions spéciales » :

- **Partie I — La fonction W de Lambert** (Q1–Q15) : tir d'un projectile sans puis avec frottement linéaire $\vec{f}=-\alpha\vec{v}$ ; équations horaires, régimes $t\ll\tau$ et $t\gg\tau$, instant d'impact et portée exprimés à l'aide de $W$, angle de portée maximale ;
- **Partie II — L'intégrale elliptique de première espèce** (Q16–Q22) : pendule simple pesant, équation exacte du mouvement, période $T(\theta_0)=\frac{2T_0}{\pi}\mathcal K\bigl(\sin^2\frac{\theta_0}{2}\bigr)$, calcul numérique de $\mathcal K$ par rectangles médians et avec `scipy.special.ellipk` ;
- **Partie III — La fonction d'erreur de Gauss** (Q23–Q34) : problème de Stefan (refroidissement instantané d'un demi-espace), solution de similitude faisant apparaître $\operatorname{erf}$, puis formation d'une croûte de lave solide (condition de Stefan, épaisseur $y_s=2\lambda\sqrt{Dt}$).

Notions mobilisées : mécanique du point (PFD, trajectoires, vitesse limite), équations différentielles et changements de variable, conduction thermique (loi de Fourier, équation de la chaleur, variable de similitude), méthodes numériques (schéma d'Euler explicite, rectangles médians, dichotomie), fonctions de `scipy` (`lambertw`, `ellipk`, `erf`).

## Partie I.A — Tir d'un projectile sans frottements (Q1–Q4)

### Q1
#### Solution
Un référentiel est **galiléen** si le principe d'inertie s'y vérifie : tout corps isolé y est au repos ou en mouvement rectiligne uniforme.

Pour ce mouvement local de durée très inférieure à une journée, on inclut l'effet centrifuge dans la pesanteur mesurée $\vec g$. On peut négliger la rotation terrestre si l'accélération de Coriolis, de norme au plus $2\Omega_\oplus v$, est négligeable à la précision recherchée.

Avec $\Omega_\oplus\simeq 2\pi/(24\times3\,600\,\mathrm{s})$, à $10\,\mathrm{m\,s^{-1}}$ elle est au plus de $1{,}5\times10^{-3}\,\mathrm{m\,s^{-2}}$, très faible devant $g$.

### Q2
#### Solution
On applique le principe fondamental de la dynamique (PFD) dans le référentiel terrestre supposé galiléen, avec $\vec{P}=-mg\vec{u_z}$ seule action :

$$\begin{aligned}
\ddot{x}&=0\\
\ddot{y}&=0\\
\ddot{z}&=-g
\end{aligned}$$

Conditions initiales : $\vec{v}(0)=v_0(\cos\theta_0\,\vec{u_y}+\sin\theta_0\,\vec{u_z})$ et $\vec{r}(0)=\vec{0}$, d'où :

$$y(t)=v_0\cos\theta_0\,t$$

$$x(t)=0$$

$$z(t)=v_0\sin\theta_0\,t-\frac{1}{2}gt^2$$

Le mouvement est **plan** : $x(t)=0$ à tout instant, le projectile reste dans le plan vertical $(O,\vec{u_y},\vec{u_z})$ contenant $\vec{v_0}$ et la verticale.

### Q3
#### Solution
Pour $0<\theta_0<\pi/2$ comme sur la figure 1, on élimine $t=y/(v_0\cos\theta_0)$ et on obtient

$$\boxed{z(y)=y\tan\theta_0-\frac{gy^2}{2v_0^2\cos^2\theta_0}}$$

C'est une **parabole**, symétrique par rapport à la droite verticale passant par le sommet (axe de la parabole, d'équation $y=y_S$).

### Q4
#### Solution
Au sommet $S$, $x_S=0$ et $\dot{z}=0$, soit $t_S=\dfrac{v_0\sin\theta_0}{g}$, d'où :

$$y_S=\frac{v_0^2\sin\theta_0\cos\theta_0}{g}=\frac{v_0^2\sin2\theta_0}{2g}$$

$$z_S=\frac{v_0^2\sin^2\theta_0}{2g}$$

La **portée** $\ell$ est l'abscisse du point de chute ($z=0$ pour $t>0$), soit $t_{\text{vol}}=\dfrac{2v_0\sin\theta_0}{g}$ :

$$\boxed{\ell=\frac{v_0^2\sin2\theta_0}{g}}$$

La portée est maximale pour $2\theta_0=\pi/2$, soit :

$$\boxed{\begin{aligned}
\theta_0&=\frac{\pi}{4}=45^\circ\\
\ell_{\max}&=\frac{v_0^2}{g}
\end{aligned}}$$

## Partie I.B — Tir d'un projectile avec frottements (Q5–Q10)

### Q5
#### Solution
De $\vec{f}=-\alpha\vec{v}$ vient $[f]=[\alpha][v]$ :

$$[\alpha]=\frac{MLT^{-2}}{LT^{-1}}=MT^{-1}$$

On définit le temps caractéristique :

$$\boxed{\tau=\frac{m}{\alpha}}$$

La composante du frottement selon $Ox$ vaut $-\alpha v_x$. Ainsi $\dot v_x=-v_x/\tau$ et $v_x(0)=0$ donnent $v_x(t)=0$.

Comme $x(0)=0$, le mouvement **reste plan** dans $x=0$.

### Q6
#### Solution
PFD : $m\dot{\vec{v}}=m\vec{g}-\alpha\vec{v}$, soit $\dot{\vec{v}}=\vec{g}-\vec{v}/\tau$. Par composante, avec $\vec{g}=-g\vec{u_z}$ :

$$\begin{aligned}
\dot{v}_y&=-\frac{v_y}{\tau}\\
v_y(t)&=v_0\cos\theta_0\,e^{-t/\tau}
\end{aligned}$$

$$\boxed{y(t)=\tau v_0\cos\theta_0\left(1-e^{-t/\tau}\right)}$$

$$\begin{aligned}
\dot{v}_z&=-g-\frac{v_z}{\tau}\\
v_z(t)&=\left(v_0\sin\theta_0+g\tau\right)e^{-t/\tau}-g\tau
\end{aligned}$$

$$\boxed{z(t)=\tau\left(v_0\sin\theta_0+g\tau\right)\left(1-e^{-t/\tau}\right)-g\tau\,t}$$

### Q7
#### Solution
Pour $t\ll\tau$, $e^{-t/\tau}\simeq 1-\dfrac{t}{\tau}+\dfrac{t^2}{2\tau^2}$ :

$$y(t)\approx v_0\cos\theta_0\,t-\frac{v_0\cos\theta_0}{2\tau}t^2$$

$$z(t)\approx v_0\sin\theta_0\,t-\frac{g}{2}t^2-\frac{v_0\sin\theta_0}{2\tau}t^2$$

Pour éliminer $t$ au même ordre, posons $Y=y/(\tau v_0\cos\theta_0)$. La Q6 donne exactement $t=-\tau\ln(1-Y)$ et

$$z=y\tan\theta_0+g\tau^2\bigl[Y+\ln(1-Y)\bigr].$$

Comme $Y+\ln(1-Y)=-Y^2/2+O(Y^3)$, on trouve

$$\boxed{z(y)=y\tan\theta_0-\frac{gy^2}{2v_0^2\cos^2\theta_0}+O(y^3)}.$$

Au départ, la trajectoire est donc rectiligne au premier ordre et **parabolique au deuxième ordre**, avec la même courbure qu'en Q3.

### Q8
#### Solution
Pour $t\gg\tau$, $e^{-t/\tau}\to 0$ : la vitesse tend vers

$$\vec{v}\to -g\tau\,\vec{u_z}\equiv -v_\infty\,\vec{u_z}\qquad\text{avec}\quad v_\infty=g\tau\ \text{(vitesse limite)}$$

Les équations horaires deviennent :

$$y(t)\approx \tau v_0\cos\theta_0\quad\text{(asymptote verticale)}$$

$$z(t)\approx \tau\left(v_0\sin\theta_0+g\tau\right)-g\tau\,t$$

Le mouvement est une **chute verticale rectiligne uniforme** à la vitesse $v_\infty$. Si le vol dure bien plus que $\tau$, le projectile retombe près de $y=\tau v_0\cos\theta_0$, à l'instant $t\approx\dfrac{v_0\sin\theta_0+g\tau}{g}$.

### Q9
#### Solution
Pour un temps de vol grand devant $\tau$, la trajectoire se décompose en **trois phases** :

1. $t\ll\tau$ : lancement quasi parabolique, comme en Q7 ;
2. $t\sim\tau$ : la vitesse relaxe exponentiellement vers $-v_\infty\vec{u_z}$, l'abscisse $y$ sature vers $\tau v_0\cos\theta_0$ et la trajectoire s'incurve vers la verticale ;
3. $t\gg\tau$ : chute verticale uniforme à la vitesse $v_\infty$ le long de l'asymptote $y=\tau v_0\cos\theta_0$.

### Q10
#### Solution
La trajectoire est un **arc asymétrique**. D'après la Q6, sa pente

$$\frac{dz}{dy}=\frac{v_z}{v_y}=\tan\theta_0-\frac{g\tau}{v_0\cos\theta_0}\bigl(e^{t/\tau}-1\bigr)$$

décroît de plus en plus vite. À l'impact $A$, $v_y$ est encore positive et la tangente reste oblique. Pour $t_{\rm vol}=\tau$, on a par exemple $Y_A=1-e^{-1}\simeq0{,}63$. Le point $A$ est encore loin de l'asymptote $Y=1$.

```text
Z
│                                              Y = 1  ┆
│             ••••••S•••••                            ┆
│          •••            ••                          ┆
│        ••                 ••                        ┆
│      ••                     •                       ┆
│    ••                        •                      ┆
│  ••                           •                     ┆
│••                              •                    ┆
O─────────────────────────────────A───────────────────┼──→ Y
0                               0,63                  1
```

Ici $Y$ est défini en Q7 et $Z=z/(g\tau^2)$. La condition $z(\tau)=0$ donne $v_0\sin\theta_0/(g\tau)=1/(e-1)$.

Au sommet $S$, $v_z=0$ donne alors $Y_S=1/e\simeq0{,}37$.

Pour $0<Y<1$, on a $\ln(1-Y)<-Y-Y^2/2$ par intégration de $1/(1-Y)>1+Y$. D'après la Q7, l'arc reste sous la parabole de la Q3 et la portée est inférieure à $v_0^2\sin(2\theta_0)/g$.

## Partie I.C — La portée maximale d'un tir avec frottement (Q11–Q15)

### Q11
#### Solution
La fonction $T(\chi)=\chi e^\chi$ a pour dérivée $T'(\chi)=(1+\chi)e^\chi$. On en déduit le tableau de variation

$$\begin{array}{c|ccccc}
\chi & -\infty && -1 && +\infty \\ \hline
T'(\chi) && - & 0 & + & \\ \hline
T(\chi) & 0^- & \searrow & -1/e & \nearrow & +\infty
\end{array}$$

Le **minimum global** vaut $\boxed{\beta=T(-1)=-1/e\simeq-0{,}368}$. Le croquis repère le minimum $M$ et l'origine $O$. L'échelle verticale est dilatée sous l'axe horizontal.

```text
                                 T(χ)
 8                               │               •
                                 │               •
                                 │              •
                                 │              •
 6                               │             ••
                                 │             •
                                 │            ••
                                 │           ••
 4                               │           •
                                 │          ••
                                 │         ••
                                 │        ••
 2                               │       ••
                                 │      ••
                                 │    •••
                                 ••••••
 0 ──────────────────────────────O───────────────────────→ χ
   •                           •••
   •••••••••                  •• │
            •••••••••     ••••   │
 β                  •••M•••      │
  −3        −2        −1         0         1         2
```

La restriction de $T$ à $[-1,+\infty[$ est une bijection croissante sur $[\beta,+\infty[$. Ce dernier intervalle est donc le **domaine de $W$**. C'est en ce sens qu'il faut lire la mention de $[\beta,+\infty[$ dans le sujet.

Par symétrie de la branche croissante de $T$ par rapport à la première bissectrice, on obtient le graphe de $W$. Il part de $(\beta,-1)$ avec une tangente verticale car $T'(-1)=0$, et passe par l'origine.

### Q12
#### Solution
$W(0)e^{W(0)}=0$ avec $W(0)\in[-1,+\infty[$ donne :

$$\boxed{W(0)=0}$$

En dérivant $W(\chi)e^{W(\chi)}=\chi$, on obtient

$$\begin{aligned}
(1+W)e^W W'&=1\\
(\chi+e^W)W'&=1.
\end{aligned}$$

Pour $\chi_n=nh$, le schéma d'**Euler explicite** de pas $h=10^{-4}$ sur $[0\,;2{,}5[$ part de $W_0=0$ et s'écrit

$$W_{n+1}=W_n+\frac{h}{\chi_n+e^{W_n}}.$$

```python
import numpy as np
import matplotlib.pyplot as plt

h = 0.0001                      # pas d'Euler explicite
N = int(2.5 / h)                # nombre de points sur [0 ; 2.5[
chi = np.arange(N) * h          # chi_n = n*h
W = np.zeros(N)
W[0] = 0.0                      # W(0) = 0
for n in range(N - 1):          # W' = 1 / (chi + exp(W))
    W[n + 1] = W[n] + h / (chi[n] + np.exp(W[n]))

plt.plot(chi, W, label="Euler explicite (h = 1e-4)")
plt.xlabel("chi")
plt.ylabel("W(chi)")
plt.legend()
plt.grid()
plt.show()
```

On peut contrôler les valeurs obtenues avec `scipy.special.lambertw(chi).real`.

### Q13
#### Solution
On pose $s=t/\tau$ et, comme dans l'énoncé, $u=-\left(1+\dfrac{v_0\sin\theta_0}{g\tau}\right)$. La condition $z(t)=0$ de la Q6 s'écrit

$$s+u-ue^{-s}=0.$$

Dans la formule de l'énoncé pour $as+b+ce^{ds}=0$, on prend $(a,b,c,d)=(1,u,-u,-1)$. On obtient

$$\boxed{t^{*}=\tau\left[W(ue^u)-u\right]}.$$

Pour un lancement vers le haut, $u<-1$. D'après la Q11, $ue^u\in]-1/e,0[$ et $-1<W(ue^u)<0$, donc $t^*>0$.

L'autre antécédent de $ue^u$ par $T$ est $u$ lui-même et redonne $t=0$.

### Q14
#### Solution
Posons $w=W(ue^u)$. Comme $we^w=ue^u$, la Q13 donne

$$e^{-t^*/\tau}=e^{u-w}=\frac{w}{u}.$$

En reportant dans $\ell=y(t^*)$ d'après la Q6, on trouve

$$\boxed{\ell=\tau v_0\cos\theta_0\left(1-\frac{W(ue^u)}{u}\right)}.$$

### Q15
#### Solution
Vitesse limite $v_\infty=g\tau=9{,}8\times0{,}4=3{,}92$ m/s, donc $\gamma=\dfrac{v_0}{v_\infty}=\dfrac{10}{3{,}92}\approx2{,}55$. La formule de l'énoncé (pour $\gamma\neq1$) se lit :

$$\sin\theta_{\max}=\frac{\gamma\,W\!\left(\dfrac{\gamma^2-1}{e}\right)}{\gamma^2-1-W\!\left(\dfrac{\gamma^2-1}{e}\right)}$$

Ici $\dfrac{\gamma^2-1}{e}\approx\dfrac{6{,}51-1}{2{,}718}\approx2{,}03$.

La figure 2 s'arrête à $\chi=2$, où on lit $W(2)\simeq0{,}85$. La pente $W'(2)=1/(2+e^{W(2)})\simeq0{,}23$ permet d'estimer $W(2{,}03)\simeq0{,}86$ par extrapolation.

$$\sin\theta_{\max}\approx\frac{2{,}55\times0{,}86}{6{,}51-1-0{,}86}\approx0{,}47$$

$$\boxed{\theta_{\max}\approx28^\circ\approx0{,}49\ \text{rad}}$$

(Avec frottement, l'angle optimal est inférieur à $45^\circ$ ; pour $\gamma=1$ la limite de la formule vaut $\arcsin\frac{1}{e-1}\approx35{,}6^\circ$.)

## Partie II — L'intégrale elliptique de première espèce : le pendule pesant (Q16–Q22)

### Q16
#### Solution
La force de la tige passe par $O$ et son moment en $O$ est nul. Selon $\vec u_z=\vec u_x\times\vec u_y$, le moment cinétique est $L_O=m\ell^2\dot\theta$. Le théorème du moment cinétique donne $\dot L_O=-mg\ell\sin\theta$, d'où, avec $\omega_0^2=g/\ell$,

$$\boxed{\ddot{\theta}+\omega_0^2\sin\theta=0}$$

### Q17
#### Solution
Petits angles ($\sin\theta\approx\theta$) : $\ddot{\theta}+\omega_0^2\theta=0$, oscillateur harmonique de période :

$$\boxed{T_0=\frac{2\pi}{\omega_0}=2\pi\sqrt{\frac{\ell}{g}}}$$

**Propriété remarquable** : l'isochronisme des petites oscillations — $T_0$ est indépendante de l'amplitude.

### Q18
#### Solution
Sans approximation, en multipliant l'équation par $\dot\theta$ (intégrale première de l'énergie) :

$$\frac{1}{2}\dot\theta^2-\omega_0^2\cos\theta=-\omega_0^2\cos\theta_0$$

$$\boxed{\dot{\theta}=\pm\omega_0\sqrt{2(\cos\theta-\cos\theta_0)}}$$

Pendant la première descente, $\dot\theta<0$ entre $\theta_0$ et $0$. Par symétrie, la période vaut quatre fois cette durée. On sépare les variables et on utilise $4/\omega_0=2T_0/\pi$.

$$\boxed{T=\frac{2T_0}{\pi}\int_0^{\theta_0}\frac{d\theta}{\sqrt{2(\cos\theta-\cos\theta_0)}}}$$

Le changement de variable donné dans l'énoncé, $\sin(\theta/2)=\sin(\theta_0/2)\sin\varphi$, conduit à

$$\begin{aligned}
T&=\frac{2T_0}{\pi}\mathcal K\!\left(\sin^2\frac{\theta_0}{2}\right),\\
\mathcal K(\chi)&=\int_0^{\pi/2}\frac{d\varphi}{\sqrt{1-\chi\sin^2\varphi}}.
\end{aligned}$$

Pour $0<\varphi\leq\pi/2$, l'intégrande est strictement croissant en $\chi$ et vaut 1 pour $\chi=0$. Comme $\sin^2(\theta_0/2)$ croît avec l'amplitude, $T$ croît aussi et dépasse $T_0$. **L'isochronisme n'est plus conservé.**

### Q19
#### Solution
La courbe de $f(\chi)=1+\sqrt{\chi}$ est croissante et concave. Elle part de $(0,1)$ avec une tangente verticale et passe par $(1,2)$, $(4,3)$ et $(9,4)$.

Sur chaque intervalle $[k,k+1]$, le rectangle de largeur $1$ a pour hauteur $f(k+1/2)$. Les points pleins marquent les milieux des côtés supérieurs sur la courbe en pointillés.

```text
  f(χ)
4 │                                               ┌──•──·
  │                                         ┌──•──·     │
  │                                   ┌──•──·     │     │
  │                             ┌──•──·     │     │     │
  │                       ┌──•──·     │     │     │     │
3 │                       ·     │     │     │     │     │
  │                 ·──•──┤     │     │     │     │     │
  │           ┌──•──┤     │     │     │     │     │     │
  │           ·     │     │     │     │     │     │     │
  │     ┌──•──┤     │     │     │     │     │     │     │
2 │     ·     │     │     │     │     │     │     │     │
  ├──•──┤     │     │     │     │     │     │     │     │
  │ ·   │     │     │     │     │     │     │     │     │
  │·    │     │     │     │     │     │     │     │     │
  │     │     │     │     │     │     │     │     │     │
1 ·     │     │     │     │     │     │     │     │     │
  │     │     │     │     │     │     │     │     │     │
  │     │     │     │     │     │     │     │     │     │
  │     │     │     │     │     │     │     │     │     │
  │     │     │     │     │     │     │     │     │     │
0 └─────┴─────┴─────┴─────┴─────┴─────┴─────┴─────┴─────┴──→ χ
  0     1     2     3     4     5     6     7     8     9
```

Notons $I_N$ la somme des aires pour $N$ rectangles de largeur $h=9/N$. On obtient

$$\begin{aligned}
I&=\left[\chi+\frac{2}{3}\chi^{3/2}\right]_0^9=27,\\
I_N&=h\sum_{k=0}^{N-1}\left(1+\sqrt{(k+1/2)h}\right).
\end{aligned}$$

Par concavité, la courbe est sous sa tangente au milieu de chaque intervalle. L'aire sous cette tangente est celle du rectangle, donc $I_N>I$. En divisant chaque intervalle en deux, la moyenne des deux nouvelles hauteurs est strictement inférieure à l'ancienne, encore par concavité. Ainsi **l'écart diminue**.

$$\begin{aligned}
I_9-27&\simeq 0{,}05395,\\
I_{18}-27&\simeq 0{,}01979.
\end{aligned}$$

L'écart est ici divisé par environ $2{,}73$. La dérivée de $f$ est non bornée en $0$, ce qui empêche d'appliquer la majoration usuelle en $h^2$ pour les fonctions de classe $\mathcal C^2$.

### Q20
#### Solution
**Coquille à la ligne 11 du sujet.** Le paramètre de $\mathcal K$ est $\chi=\sin^2(\theta_0/2)$. Pour $\theta_0=\pi/3$, il vaut $1/4$. La ligne `x = m.sin(theta_0)**2` donnerait $3/4$. On rétablit le demi-angle dans le code complété.

```python
import math as m
def f(x, phi):
    return 1 / m.sqrt(1 - x * m.sin(phi)**2)

S = 0.
N = 100
a = 0.
b = m.pi/2.
pas = (b - a) / N
theta_0 = m.pi/3.
x = m.sin(theta_0 / 2)**2
for i in range(N):
    phi = a + (i + 0.5) * pas
    S = S + f(x, phi)

print(pas * S)
```

On obtient $\boxed{\mathcal K(0{,}25)\simeq1{,}68575}$, en accord avec `scipy.special.ellipk(0.25)`.

### Q21
#### Solution
Pour $\theta_0=50^\circ$, on lit sur la figure 4 $T/T_0\simeq1{,}05$, en accord avec $\frac{2}{\pi}\mathcal K(\sin^2 25^\circ)\simeq1{,}0498$. Comme $T_0=1\,\mathrm{s}$,

$$\boxed{T\simeq1{,}05\,\mathrm{s}}.$$

L'horloge attribue une seconde à chaque oscillation. Lorsqu'elle **indique une heure**, les 3 600 oscillations ont pris environ $3\,780\,\mathrm{s}$. Le retard est donc

$$\boxed{3\,600\,(T-T_0)\simeq180\,\mathrm{s}=3\,\mathrm{min}}.$$

Si l'on observe l'horloge **après une heure réelle**, elle a effectué environ $3\,600/1{,}05\simeq3\,429$ oscillations. Le retard vaut alors $3\,600\,\mathrm{s}\,(1-T_0/T)\simeq171\,\mathrm{s}$, soit environ 2 min 51 s.

### Q22
#### Solution
La cycloïde est la trajectoire d'un point d'un cercle roulant sans glisser sur une droite. C'est par exemple la trajectoire, par rapport au sol, d'un **point de la bande de roulement** d'une roue supposée rigide qui avance en ligne droite sans glisser.

## Partie III.A — Introduction au problème de Stefan (Q23–Q28)

### Q23
#### Solution
Lord Kelvin a modélisé la Terre comme un milieu solide semi-infini refroidissant par **conduction pure**, sans source interne de chaleur. De nos jours on sait que le manteau terrestre **convecte** (transport de chaleur beaucoup plus efficace que la conduction) et que la **désintégration radioactive** (U, Th, K) fournit une source interne de chaleur : le modèle purement conductif sous-estime donc fortement l'âge de la Terre.

### Q24
#### Solution
Pour un élément de surface orienté $d\vec S=\vec n\,dS$, l'énergie qui le traverse dans le sens de $\vec n$ pendant $dt$ s'écrit, avec la notation du sujet,

$$\delta\phi_Q=\vec j_Q\cdot d\vec S\,dt.$$

La densité de flux thermique est donc une puissance par unité de surface, en $\mathrm{W\,m^{-2}}$.

$$[j_Q]=\frac{[Q]}{[S][t]}=MT^{-3}.$$

Dans un milieu continu isotrope en équilibre thermodynamique local (libre parcours moyen des porteurs petit devant l'échelle de variation de la température), la **loi de Fourier** donne le flux conductif

$$\vec j_Q=-\kappa\,\vec\nabla T.$$

Ici le milieu est au repos et il n'y a pas de convection. Comme le gradient de température a pour dimension $\Theta/L$, la conductivité thermique s'exprime en $\mathrm{W\,m^{-1}\,K^{-1}}$ et vérifie

$$[\kappa]=[j_Q]\frac{L}{\Theta}=MLT^{-3}\Theta^{-1}.$$

### Q25
#### Solution
Notons $j_Q=\vec j_Q\cdot\vec u_y$. Sans source interne, l'énergie reçue par la tranche entre $t$ et $t+dt$ est la différence entre l'énergie entrante en $y$ et celle sortante en $y+dy$. Au premier ordre en $dy$,

$$\begin{aligned}
\delta Q&=\left[j_Q(y,t)-j_Q(y+dy,t)\right]S\,dt\\
&=-\frac{\partial j_Q}{\partial y}S\,dy\,dt.
\end{aligned}$$

La tranche est **mésoscopique**, assez grande pour que $T$ et $\vec j_Q$ aient un sens statistique, assez petite pour que $T$ y soit pratiquement uniforme. En l'absence de travail, le premier principe donne $dU=\delta Q$. Avec $m=\rho S\,dy$, on a aussi

$$dU=mc\,dT=\rho c S\,dy\,\frac{\partial T}{\partial t}dt.$$

Avec la loi de Fourier ($\kappa$ constante), $-\partial j_Q/\partial y=\kappa\,\partial^2T/\partial y^2$, d'où

$$\boxed{\begin{aligned}
\frac{\partial T}{\partial t}&=D\frac{\partial^2T}{\partial y^2},\\
D&=\frac{\kappa}{\rho c}.
\end{aligned}}$$

La diffusivité $D$ a pour dimension $L^2T^{-1}$ et s'exprime en $\mathrm{m^2\,s^{-1}}$. Par analyse dimensionnelle, une longueur caractéristique de diffusion est $\boxed{L=\sqrt{Dt}}$.

### Q26
#### Solution
$\theta=\dfrac{T-T_1}{T_0-T_1}$ vérifie la même équation de la chaleur (transformation affine) :

$$\frac{\partial\theta}{\partial t}=D\frac{\partial^2\theta}{\partial y^2}$$

$$\begin{aligned}
\theta(y,0)&=0 &&(y>0),\\
\theta(0,t)&=1 &&(t>0),\\
\lim_{y\to+\infty}\theta(y,t)&=0 &&(t>0).
\end{aligned}$$

### Q27
#### Solution
Avec $\eta=\dfrac{y}{2\sqrt{Dt}}$ et $\theta=\theta(\eta)$ : $\dfrac{\partial\theta}{\partial t}=-\dfrac{\eta}{2t}\theta'(\eta)$ et $\dfrac{\partial^2\theta}{\partial y^2}=\dfrac{\theta''(\eta)}{4Dt}$. L'équation de la chaleur donne $\dfrac{\theta''}{4t}=-\dfrac{\eta\theta'}{2t}$ :

$$\boxed{\theta''(\eta)+2\eta\,\theta'(\eta)=0}$$

### Q28
#### Solution
En posant $\varphi=\theta'$ : $\varphi'+2\eta\varphi=0$, donc $\varphi(\eta)=\varphi(0)e^{-\eta^2}$. Avec $\theta(0)=1$ :

$$\theta(\eta)=1+\varphi(0)\int_0^{\eta}e^{-z^2}dz$$

La condition $\theta(+\infty)=0$ et $\displaystyle\int_0^{+\infty}e^{-z^2}dz=\frac{\sqrt{\pi}}{2}$ donnent $\varphi(0)=-\dfrac{2}{\sqrt{\pi}}$ :

$$\theta(\eta)=1-\frac{2}{\sqrt{\pi}}\int_0^{\eta}e^{-z^2}dz=\frac{2}{\sqrt{\pi}}\int_{\eta}^{+\infty}e^{-z^2}dz$$

D'où, avec $\eta=\dfrac{y}{2\sqrt{Dt}}$ :

$$\boxed{\begin{aligned}
T(y,t)&=T_1+(T_0-T_1)\,\frac{2}{\sqrt{\pi}}\int_{y/(2\sqrt{Dt})}^{+\infty}e^{-z^2}dz\\
&=T_1+(T_0-T_1)\bigl(1-\operatorname{erf}(\eta)\bigr)
\end{aligned}}$$

où $\operatorname{erf}(x)=\dfrac{2}{\sqrt{\pi}}\displaystyle\int_0^x e^{-z^2}dz$ est la fonction d'erreur de Gauss.

## Partie III.B — Formation d'une croûte de lave solide (Q29–Q34)

### Q29
#### Solution
La nouvelle température réduite est $\theta=(T-T_0)/(T_f-T_0)$. Elle vérifie la même équation qu'en Q27. L'intégration de la Q28 donne la solution générale

$$\theta(\eta)=A+B\operatorname{erf}(\eta).$$

À la surface, $\theta(0)=0$ impose $A=0$. À l'interface, $\eta_s=y_s/(2\sqrt{Dt})=\lambda$ et $\theta(\lambda)=1$, donc $B=1/\operatorname{erf}(\lambda)$. Ainsi

$$\boxed{\theta(\eta)=\frac{\operatorname{erf}(\eta)}{\operatorname{erf}(\lambda)}}.$$

### Q30
#### Solution
La tranche a pour masse $dm=\rho S\,dy_s$. À $T_f$, son enthalpie diminue de $dm\,\Delta h_{\mathrm{sol}\to\mathrm{liq}}(T_f)$. En notant $H_f=\Delta h_{\mathrm{sol}\to\mathrm{liq}}(T_f)>0$ l'enthalpie massique de fusion, l'énergie **libérée** vaut

$$\boxed{\delta Q=\rho\,S\,dy_s\,H_f}.$$

### Q31
#### Solution
L'axe $Oy$ est orienté vers le bas. La lave liquide reste à $T_f$, donc toute l'énergie libérée traverse l'interface vers le solide, dans le sens $-\vec u_y$. Avec la loi de Fourier du côté solide,

$$\begin{aligned}
\rho H_f S\,dy_s&=-j_Q(y_s^-,t)S\,dt\\
&=\kappa\left.\frac{\partial T}{\partial y}\right|_{y_s^-}S\,dt.
\end{aligned}$$

En divisant par $S\,dt$, on obtient

$$\boxed{\rho H_f\,\frac{dy_s}{dt}=\kappa\left.\frac{\partial T}{\partial y}\right|_{y_s^-}}.$$

### Q32
#### Solution
Avec $T=T_0+(T_f-T_0)\operatorname{erf}(\eta)/\operatorname{erf}(\lambda)$ et $\eta=y/(2\sqrt{Dt})$, on utilise $\operatorname{erf}'(\eta)=2e^{-\eta^2}/\sqrt{\pi}$. Comme $y_s=2\lambda\sqrt{Dt}$, il vient

$$\begin{aligned}
\left.\frac{\partial T}{\partial y}\right|_{y_s^-}
&=\frac{T_f-T_0}{\sqrt{\pi Dt}}\frac{e^{-\lambda^2}}{\operatorname{erf}(\lambda)},\\
\frac{dy_s}{dt}&=\lambda\sqrt{\frac{D}{t}}.
\end{aligned}$$

On reporte ces expressions dans le bilan de la Q31. En multipliant par $\sqrt{Dt}$ et en utilisant $\rho D=\kappa/c$, on trouve

$$\boxed{\frac{e^{-\lambda^2}}{\lambda\operatorname{erf}(\lambda)}
=\frac{\sqrt{\pi}\,H_f}{c(T_f-T_0)}}.$$

### Q33
#### Solution
On peut procéder par **dichotomie**. La Q32 revient, pour $\lambda>0$, à chercher le zéro de

$$F(\lambda)=\sqrt{\pi}\,\lambda e^{\lambda^2}\operatorname{erf}(\lambda)-\frac{c(T_f-T_0)}{H_f}.$$

Sur $[0,+\infty[$, $F$ est continue et strictement croissante car les trois facteurs variables sont croissants et strictement positifs pour $\lambda>0$. Elle part d'une valeur négative et tend vers $+\infty$.

On choisit un intervalle $[a,b]$ où $F$ change de signe, par exemple $[0,2]$ avec les données du sujet.

On évalue $F$ au milieu. Si elle s'annule, on a la solution. Sinon on garde la moitié où elle change de signe et on recommence. Après $n$ divisions, le milieu de l'intervalle restant approche la racine à $(b-a)/2^{n+1}$ près. On s'arrête lorsque cette borne atteint la précision voulue.

### Q34
#### Solution
La figure 7 représente $G(\lambda)=e^{-\lambda^2}/(\lambda\operatorname{erf}(\lambda))$. D'après la Q32, il faut couper cette courbe par l'horizontale d'ordonnée

$$\frac{\sqrt{\pi}\,H_f}{c(T_f-T_0)}\simeq1{,}77\times\frac{400}{1\times1\,000}\simeq0{,}71.$$

On lit $\boxed{\lambda\approx0{,}86}$. Pour six mois, on prend $t\approx6\times30\times24\times3\,600\,\mathrm{s}\approx1{,}56\times10^7\,\mathrm{s}$. Avec $D=7\times10^{-7}\,\mathrm{m^2\,s^{-1}}$, on trouve $\sqrt{Dt}\approx3{,}3\,\mathrm{m}$, donc

$$\boxed{y_s=2\lambda\sqrt{Dt}\approx2\times0{,}86\times3{,}3\,\mathrm{m}\approx5{,}7\,\mathrm{m}}.$$

Sur la figure 8, la profondeur augmente vers le bas. À $t=0{,}5$ an, la courbe théorique passe près de $6\,\mathrm{m}$ et les points expérimentaux voisins se situent entre $5$ et $6\,\mathrm{m}$. L'épaisseur calculée est compatible avec ces mesures.

## Bilan

- **Partie I (fonction W de Lambert)** : projectile sans frottement (parabole, portée $\ell=v_0^2\sin2\theta_0/g$, optimum $45^\circ$).
  Avec frottement linéaire $\vec{f}=-\alpha\vec{v}$ ($\tau=m/\alpha$) : $y(t)=\tau v_0\cos\theta_0(1-e^{-t/\tau})$, $z(t)=\tau(v_0\sin\theta_0+g\tau)(1-e^{-t/\tau})-g\tau t$.
  On distingue les régimes $t\ll\tau$ (parabole) et $t\gg\tau$ (chute verticale à la vitesse limite $v_\infty=g\tau$, asymptote $y=\tau v_0\cos\theta_0$).
  L'impact a lieu à $t^*=\tau[W(ue^u)-u]$ et la portée vaut $\ell=\tau v_0\cos\theta_0(1-W(ue^u)/u)$. On obtient $\theta_{\max}\approx28^\circ$ pour $v_0=10$ m/s, $\tau=0{,}4$ s.
  La fonction $W$ définie par $We^W=\chi$ vérifie $(\chi+e^W)W'=1$, équation résolue par Euler explicite.
- **Partie II (intégrale elliptique)** : pendule $\ddot\theta+\omega_0^2\sin\theta=0$, $T_0=2\pi\sqrt{\ell/g}$ (isochronisme approché), $\dot\theta=\pm\omega_0\sqrt{2(\cos\theta-\cos\theta_0)}$, $T=\frac{2T_0}{\pi}\mathcal K(\sin^2\frac{\theta_0}{2})$.
  Les rectangles médians donnent $\mathcal K(0{,}25)\approx1{,}686$. À $50^\circ$, $T\approx1{,}05\,T_0$ et le retard est proche de 3 min par heure.
- **Partie III (fonction erf)** : loi de Fourier, équation de la chaleur $\partial_tT=D\partial_y^2T$ ($D=\kappa/(\rho c)$, $L=\sqrt{Dt}$), variable de similitude $\eta=y/(2\sqrt{Dt})$, $\theta''+2\eta\theta'=0$, solution $\theta=1-\operatorname{erf}(\eta)$.
  Dans la croûte de lave, $\theta=\operatorname{erf}(\eta)/\operatorname{erf}(\lambda)$. La condition de Stefan $\sqrt{\pi}\lambda e^{\lambda^2}\operatorname{erf}(\lambda)=c(T_f-T_0)/H_f$ donne $\lambda\approx0{,}86$ et $y_s=2\lambda\sqrt{Dt}\approx5{,}7$ m après 6 mois.
- **Méthodes numériques** : Euler explicite pour une EDO du premier ordre, rectangles médians pour une intégrale (erreur en $O(h^2)$ pour une fonction de classe $\mathcal C^2$), dichotomie pour un zéro de fonction, fonctions `scipy.special` (`lambertw`, `ellipk` avec le paramètre $\chi=\sin^2(\theta_0/2)$, `erf`).
