# Mines-Ponts MP — Physique 1 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/92559c5809eb22b7f690172b533a26df5bed8ffb#diff-39a00db9e5871aae0d83cf2ece241ea306bd1a6ed0ba87ff9ca985c99a94a148) |

## Présentation du sujet

Première épreuve de physique du concours commun Mines-Ponts 2023 (Mines-Télécom, Centrale-Supélec cycle international), filière MP : **3 heures**, calculatrice interdite, 7 pages, **34 questions** en **trois parties indépendantes** autour de trois « fonctions spéciales » implémentées dans `scipy` :

- **Partie I — La fonction W de Lambert** (Q1–Q15) : balistique sans frottement (Q1–Q4), puis avec frottement linéaire $\vec{f}=-\alpha\vec{v}$ (Q5–Q10), enfin portée maximale via $W$ (Q11–Q15). Notions : PFD, équations horaires, vitesse limite, équation $at+b+ce^{dt}=0$ résolue par $W$, schéma d'Euler explicite.
- **Partie II — L'intégrale elliptique de première espèce** (Q16–Q22) : pendule pesant, équation exacte $\ddot\theta+\omega_0^2\sin\theta=0$, période exacte $T=\frac{2T_0}{\pi}\mathcal K(\sin^2\frac{\theta_0}{2})$, intégration numérique de $\mathcal K$ (rectangles médians, `ellipk`). Notions : moment cinétique, intégrale première, changement de variable, méthode des rectangles médians.
- **Partie III — La fonction d'erreur de Gauss** (Q23–Q34) : problème de Stefan (refroidissement d'un demi-espace), équation de la chaleur, variable de similitude, $\operatorname{erf}$ ; puis croûte de lave (condition de Stefan, racine par dichotomie). Notions : loi de Fourier, bilan thermique sur une tranche mésoscopique, EDP de la chaleur, conditions aux limites.

**Difficulté et gestion du temps** : 3 h pour 34 questions, soit environ 5 minutes par question — les trois parties étant indépendantes, il ne faut jamais rester bloqué longtemps. Les questions suivantes mobilisent surtout des méthodes classiques du cours — Q1–Q4 (balistique classique), Q5–Q6 (équations horaires), Q11–Q12, Q16–Q18, Q24–Q28, Q29–Q31. Les questions de lecture graphique (figures 2, 4, 7, 8) et de code (Q12, Q20) demandent de la méthode mais peu de calcul.

## Partie I.A — Tir d'un projectile sans frottements (Q1–Q4)

Cette sous-partie est la balistique élémentaire : **rappel de cours** — dans un référentiel galiléen, le principe fondamental de la dynamique (PFD) s'écrit $m\vec{a}=\sum\vec{F}$ ; avec la seule pesanteur $\vec{P}=-mg\vec{u_z}$, les composantes sont découplées et chaque équation est du second ordre à coefficients constants. Le poids étant vertical, la composante horizontale de la vitesse est conservée et le mouvement est plan.

### Q1
> [!INDICATION]
> Qu'exige le principe d'inertie dans un référentiel galiléen ? Comment estimer l'effet de la rotation terrestre pendant l'expérience ?

#### Solution
Un référentiel est **galiléen** si le principe d'inertie s'y applique : tout corps isolé y est au repos ou en mouvement rectiligne uniforme. Pour ce mouvement local de durée très inférieure à une journée, on inclut l'effet centrifuge dans la pesanteur mesurée $\vec g$. On peut négliger la rotation terrestre si l'accélération de Coriolis, de norme au plus $2\Omega_\oplus v$, est négligeable à la précision recherchée.

Avec $\Omega_\oplus\simeq 2\pi/(24\times3\,600\,\mathrm{s})$, à $10\,\mathrm{m\,s^{-1}}$ elle est au plus de $1{,}5\times10^{-3}\,\mathrm{m\,s^{-2}}$, très faible devant $g$.

### Q2
> [!INDICATION]
> Appliquer le PFD avec la seule force de pesanteur ; écrire les trois composantes de l'accélération et intégrer deux fois avec les conditions initiales.

> [!INDICATION]
> Que valent la position et la vitesse initiales selon l'axe perpendiculaire au plan de la figure 1 ?

#### Solution
$\ddot{y}=0$, $\ddot{x}=0$, $\ddot{z}=-g$, avec $\vec r(0)=\vec 0$ et $\vec{v}(0)=v_0(\cos\theta_0\vec{u_y}+\sin\theta_0\vec{u_z})$. On obtient

$$y(t)=v_0\cos\theta_0\,t$$

$$x(t)=0$$

$$z(t)=v_0\sin\theta_0\,t-\frac{1}{2}gt^2$$

Le mouvement est **plan** : $x=0$ à tout instant, dans le plan vertical contenant $\vec{v_0}$.

> [!METHODE]
> Balistique sans frottement : une seule force verticale ⇒ composante horizontale de $\vec{v}$ constante, composante verticale $v_z(0)-gt$ ; éliminer $t$ entre $y(t)$ et $z(t)$ pour la trajectoire.

### Q3
> [!INDICATION]
> Éliminer le temps entre les équations horaires : exprimer $t$ en fonction de $y$, remplacer dans $z(t)$.

#### Solution
Pour $0<\theta_0<\pi/2$ comme sur la figure 1, on peut écrire $t=\dfrac{y}{v_0\cos\theta_0}$, d'où

$$\boxed{z(y)=y\tan\theta_0-\frac{gy^2}{2v_0^2\cos^2\theta_0}}$$

C'est une **parabole** (polynôme du second degré en $y$), symétrique par rapport à son axe, la verticale passant par le sommet.

### Q4
> [!INDICATION]
> Sommet : annuler $\dot{z}$. Portée : écrire $z(t_{\text{vol}})=0$ pour $t>0$, puis $\ell=y(t_{\text{vol}})$. Optimiser $\ell(\theta_0)$.

#### Solution
Au sommet $S$, on a $x_S=0$ et $\dot z=0$. Cette dernière condition donne $t_S=v_0\sin\theta_0/g$, d'où

$$y_S=\frac{v_0^2\sin2\theta_0}{2g}$$

$$z_S=\frac{v_0^2\sin^2\theta_0}{2g}$$

La **portée** est la distance horizontale $\ell=y(t_{\text{vol}})$ entre le départ et le retour au sol. En annulant $z(t)$ pour $t>0$, on obtient $t_{\text{vol}}=\dfrac{2v_0\sin\theta_0}{g}$, donc :

$$\boxed{\ell=\frac{v_0^2\sin2\theta_0}{g}}$$

Maximale pour $\sin2\theta_0=1$ :

$$\boxed{\begin{aligned}
\theta_0&=45^\circ\\
\ell_{\max}&=\frac{v_0^2}{g}
\end{aligned}}$$

## Partie I.B — Tir d'un projectile avec frottements (Q5–Q10)

**Rappel de cours.** La force de frottement fluide linéaire $\vec f=-\alpha\vec v$ conduit à une équation différentielle du premier ordre pour chaque composante de la vitesse. La solution est la somme d'une solution particulière constante et d'un terme exponentiel décroissant.

### Q5
> [!INDICATION]
> Dimensionner $\alpha$ à partir de $\vec{f}=-\alpha\vec{v}$. Comment former un temps à l'aide de $m$ et de $\alpha$ ? Projeter ensuite l'équation du mouvement sur l'axe $Ox$.

#### Solution
$[\alpha]=[f]/[v]=MT^{-1}$, et :

$$\boxed{\tau=\frac{m}{\alpha}}$$

La composante du frottement selon $Ox$ vaut $-\alpha v_x$. Ainsi $\dot v_x=-v_x/\tau$ et $v_x(0)=0$ donnent $v_x(t)=0$.

Comme $x(0)=0$, le mouvement **reste plan** dans $x=0$.

### Q6
> [!INDICATION]
> Écrire le PFD composante par composante ; chaque équation est linéaire du premier ordre en la vitesse. Condition initiale : vitesse de lancement.

> [!INDICATION]
> Intégrer une deuxième fois pour obtenir $y(t)$ et $z(t)$ (ne pas oublier les constantes d'intégration, fixées par $y(0)=z(0)=0$).

#### Solution
$\dot{v}_y=-v_y/\tau$ donne $v_y(t)=v_0\cos\theta_0e^{-t/\tau}$, puis :

$$\boxed{y(t)=\tau v_0\cos\theta_0\left(1-e^{-t/\tau}\right)}$$

$\dot{v}_z=-g-v_z/\tau$ donne $v_z(t)=(v_0\sin\theta_0+g\tau)e^{-t/\tau}-g\tau$, puis :

$$\boxed{z(t)=\tau(v_0\sin\theta_0+g\tau)\left(1-e^{-t/\tau}\right)-g\tau t}$$

> [!PIEGE]
> Seule la composante verticale tend vers $-g\tau$. La composante horizontale tend vers zéro.

### Q7
> [!INDICATION]
> Faire un développement limité de $e^{-t/\tau}$ à l'ordre 2 pour $t\ll\tau$. Éliminer ensuite $t$ pour obtenir $z(y)$.

#### Solution
$y(t)\approx v_0\cos\theta_0\,t-\dfrac{v_0\cos\theta_0}{2\tau}t^2$ et $z(t)\approx v_0\sin\theta_0\,t-\dfrac{g}{2}t^2-\dfrac{v_0\sin\theta_0}{2\tau}t^2$.

Pour éliminer $t$ au même ordre, posons $Y=y/(\tau v_0\cos\theta_0)$. La Q6 donne exactement $t=-\tau\ln(1-Y)$ et

$$z=y\tan\theta_0+g\tau^2\bigl[Y+\ln(1-Y)\bigr].$$

Comme $Y+\ln(1-Y)=-Y^2/2+O(Y^3)$, on trouve

$$\boxed{z(y)=y\tan\theta_0-\frac{gy^2}{2v_0^2\cos^2\theta_0}+O(y^3)}.$$

Au départ, la trajectoire est donc rectiligne au premier ordre et **parabolique au deuxième ordre**, avec la même courbure qu'en Q3.

> [!PIEGE]
> Les deux coordonnées contiennent un terme de frottement en $t^2$. Si l'on tronque $y(t)$ au premier ordre, on perd la compensation de ces termes dans $z(y)$.

### Q8
> [!INDICATION]
> Pour $t\gg\tau$, négliger $e^{-t/\tau}$. Quelle vitesse limite $v_\infty$ apparaît ? Quelle est alors la direction du mouvement ?

> [!INDICATION]
> Où retombe le projectile : résoudre $z(t)=0$ dans ce régime, puis évaluer $y$ à cet instant.

#### Solution
$v_y\to0$, $v_z\to-g\tau\equiv-v_\infty$ avec $v_\infty=g\tau$ : chute verticale uniforme. Alors :

$$\begin{aligned}
y(t)&\approx\tau v_0\cos\theta_0\\
z(t)&\approx\tau(v_0\sin\theta_0+g\tau)-g\tau t
\end{aligned}$$

Si le vol dure bien plus que $\tau$, le projectile retombe en $\boxed{y\approx\tau v_0\cos\theta_0}$ à $t\approx\dfrac{v_0\sin\theta_0+g\tau}{g}$, le long de l'asymptote verticale $y=\tau v_0\cos\theta_0$.

### Q9
> [!INDICATION]
> Superposer les deux régimes précédents : décrire ce qui se passe pour $t\ll\tau$, $t\sim\tau$, $t\gg\tau$.

#### Solution
1. Pour $t\ll\tau$, le départ est quasi parabolique (Q7).
2. Pour $t$ de l'ordre de $\tau$, la vitesse se rapproche de $-v_\infty\vec{u_z}$. L'abscisse tend vers $\tau v_0\cos\theta_0$ et la trajectoire s'incurve vers la verticale.
3. Pour $t\gg\tau$, la chute est pratiquement verticale et uniforme à la vitesse $v_\infty$, le long de l'asymptote $y=\tau v_0\cos\theta_0$ (Q8).

### Q10
> [!INDICATION]
> Étudier le signe du rapport $v_z/v_y$. Pour un vol de durée $\tau$, quelle fraction de l'abscisse de l'asymptote est atteinte à l'impact ?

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

> [!METHODE]
> Frottement linéaire : penser « relaxation exponentielle de la vitesse vers la vitesse limite $\vec{v}_\infty=\vec{g}\tau$ » ; la trajectoire possède alors une asymptote verticale d'abscisse $\tau v_{y}(0)$.

## Partie I.C — La portée maximale d'un tir avec frottement (Q11–Q15)

Pour $ad\ne0$, le changement de variable $w=-d(t+b/a)$ transforme $at+b+ce^{dt}=0$ en $we^w=(cd/a)e^{-bd/a}$. Les variations de $T$ permettent de choisir la solution pertinente.

### Q11
> [!INDICATION]
> Étudier le signe de $T'$ et les limites de $T$. Sur quelle branche peut-on échanger les coordonnées de chaque point pour construire le graphe demandé ?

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
> [!INDICATION]
> Utiliser $W(\chi)e^{W(\chi)}=\chi$. Dans le schéma d'Euler explicite, à quelle abscisse doit-on évaluer le second membre ?

#### Solution
Comme $W(0)e^{W(0)}=0$ et que l'exponentielle ne s'annule pas, on obtient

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

> [!PIEGE]
> Le dénominateur contient l'abscisse $\chi_n$ et l'exponentielle de l'ordonnée $W_n$. Sa valeur initiale est $1$. C'est en $-1/e$ que la dérivée de $W$ devient infinie.

### Q13
> [!INDICATION]
> Annuler $z(t)$ et poser $s=t/\tau$. Identifier les coefficients de $as+b+ce^{ds}=0$ en conservant le signe de $u$ donné dans l'énoncé.

> [!INDICATION]
> Deux racines réelles apparaissent. Comment les distinguer à l'aide du tableau de la Q11 ?

#### Solution
On pose $s=t/\tau$ et, comme dans l'énoncé, $u=-\left(1+\dfrac{v_0\sin\theta_0}{g\tau}\right)$. La condition $z(t)=0$ de la Q6 s'écrit

$$s+u-ue^{-s}=0.$$

Dans la formule de l'énoncé pour $as+b+ce^{ds}=0$, on prend $(a,b,c,d)=(1,u,-u,-1)$. On obtient

$$\boxed{t^{*}=\tau\left[W(ue^u)-u\right]}.$$

Pour un lancement vers le haut, $u<-1$. D'après la Q11, $ue^u\in]-1/e,0[$ et $-1<W(ue^u)<0$, donc $t^*>0$.

L'autre antécédent de $ue^u$ par $T$ est $u$ lui-même et redonne $t=0$.

> [!METHODE]
> Pour $we^w=c$ avec $c\in]-1/e,0[$, il y a deux solutions réelles. La branche principale $W=W_0$ donne une valeur dans $]-1,0[$ et la branche décroissante $W_{-1}$ une valeur dans $]-\infty,-1[$.
> On choisit celle qui satisfait la condition physique, ici $t>0$.

### Q14
> [!INDICATION]
> Évaluer $y(t^*)$. Utiliser l'identité $W(\chi)e^{W(\chi)}=\chi$ pour simplifier l'exponentielle.

#### Solution
Posons $w=W(ue^u)$. Comme $we^w=ue^u$, la Q13 donne

$$e^{-t^*/\tau}=e^{u-w}=\frac{w}{u}.$$

En reportant dans $\ell=y(t^*)$ d'après la Q6, on trouve

$$\boxed{\ell=\tau v_0\cos\theta_0\left(1-\frac{W(ue^u)}{u}\right)}.$$

### Q15
> [!INDICATION]
> Calculer la vitesse limite $v_\infty=g\tau$ et $\gamma=v_0/v_\infty$. La formule de l'énoncé exprime $\sin\theta_{\max}$ avec $W\!\left(\frac{\gamma^2-1}{e}\right)$ ; utiliser le bord droit de la figure 2.

#### Solution
$v_\infty=9{,}8\times0{,}4=3{,}92$ m/s, $\gamma=10/3{,}92\approx2{,}55$, $\dfrac{\gamma^2-1}{e}\approx2{,}03$.

La figure 2 s'arrête à $\chi=2$, où on lit $W(2)\simeq0{,}85$. La pente $W'(2)=1/(2+e^{W(2)})\simeq0{,}23$ permet d'estimer $W(2{,}03)\simeq0{,}86$ par extrapolation.

$$\begin{aligned}
\sin\theta_{\max}&=\frac{\gamma W\!\left(\frac{\gamma^2-1}{e}\right)}{\gamma^2-1-W\!\left(\frac{\gamma^2-1}{e}\right)}\\
&\approx\frac{2{,}55\times0{,}86}{6{,}51-1-0{,}86}\\
&\approx0{,}47.
\end{aligned}$$

$$\boxed{\theta_{\max}\approx28^\circ\approx0{,}49\ \text{rad}}$$

> [!PIEGE]
> Le frottement abaisse l'angle optimal en dessous de 45° (et la limite de la formule vaut $\arcsin\frac{1}{e-1}\approx35{,}6^\circ$ pour $\gamma=1$, valeur annoncée par l'énoncé).

#### Compléments de cours — Partie I (balistique avec frottement linéaire et W de Lambert)

**Équations horaires avec $\vec{f}=-\alpha\vec{v}$.** La vitesse vérifie $\dot{\vec{v}}=\vec{g}-\vec{v}/\tau$ ($\tau=m/\alpha$) ; sa solution est $\vec{v}(t)=\vec{g}\tau+(\vec{v}_0-\vec{g}\tau)e^{-t/\tau}$ (relaxation exponentielle vers la vitesse limite $\vec{v}_\infty=\vec{g}\tau=-g\tau\vec{u_z}$). La position s'intègre : $\vec{r}(t)=\vec{g}\tau t+\tau(\vec{v}_0-\vec{g}\tau)(1-e^{-t/\tau})$.

**Fonction W de Lambert.** Sur la branche croissante de $T$, on a $W(\chi)e^{W(\chi)}=\chi$ et $W'(\chi)=1/(\chi+e^{W(\chi)})$ pour $\chi>-1/e$. Pour $ad\ne0$, posons $C=(cd/a)e^{-bd/a}$. La formule

$$t=-\frac{b}{a}-\frac{1}{d}W(C)$$

donne une solution réelle de $at+b+ce^{dt}=0$ si $C\geq-1/e$. Pour $-1/e<C<0$, la seconde solution s'obtient avec $W_{-1}$.

**Euler explicite.** Pour $y'=F(x,y)$, $y(x_0)=y_0$, on calcule $y_{n+1}=y_n+hF(x_n,y_n)$. Si $y''$ est bornée, le développement de Taylor de $y(x_n+h)$ montre que l'erreur sur un pas partant de la valeur exacte est en $O(h^2)$.

## Partie II — L'intégrale elliptique de première espèce : le pendule pesant (Q16–Q22)

**Rappel de cours** : théorème du moment cinétique en un point fixe $O$ : $\dfrac{dL_O}{dt}=\mathcal{M}_O(\vec{F})$ ; pour le pendule, $L_O=m\ell^2\dot\theta$. L'équation non linéaire s'intègre une première fois en multipliant par $\dot\theta$ (équivalent énergétique) : c'est l'intégrale première du mouvement.

### Q16
> [!INDICATION]
> Appliquer le théorème du moment cinétique en $O$ selon l'axe perpendiculaire au plan d'oscillation ; exprimer le moment du poids.

#### Solution
La force de la tige passe par $O$ et son moment en $O$ est nul. Selon $\vec u_z=\vec u_x\times\vec u_y$, le moment cinétique est $L_O=m\ell^2\dot\theta$. Le théorème du moment cinétique donne $\dot L_O=-mg\ell\sin\theta$, d'où, avec $\omega_0^2=g/\ell$,

$$\boxed{\ddot{\theta}+\omega_0^2\sin\theta=0}$$

### Q17
> [!INDICATION]
> Linéariser $\sin\theta\approx\theta$ ; reconnaître un oscillateur harmonique et donner sa période.

#### Solution
$\ddot{\theta}+\omega_0^2\theta=0$ :

$$\boxed{T_0=2\pi\sqrt{\frac{\ell}{g}}}$$

**Propriété remarquable** : isochronisme des petites oscillations ($T_0$ indépendante de l'amplitude).

### Q18
> [!INDICATION]
> Multiplier l'équation par $\dot\theta$ et intégrer (intégrale première) ; utiliser la condition initiale $\dot\theta=0$ en $\theta=\theta_0$. Exprimer la période par séparation des variables (4 fois le temps de $\theta_0$ à 0).

#### Solution
En multipliant l'équation de la Q16 par $\dot\theta$, puis en intégrant avec $\dot\theta(0)=0$, on obtient

$$\frac{1}{2}\dot\theta^2-\omega_0^2\cos\theta=-\omega_0^2\cos\theta_0.$$

$$\boxed{\dot{\theta}=\pm\omega_0\sqrt{2(\cos\theta-\cos\theta_0)}}$$

La première descente correspond au signe $-$. Par symétrie du mouvement, elle dure un quart de période. En séparant les variables,

$$\frac{T}{4}=\frac{1}{\omega_0}\int_0^{\theta_0}\frac{d\theta}{\sqrt{2(\cos\theta-\cos\theta_0)}}.$$

Avec $T_0=2\pi/\omega_0$, il vient

$$\boxed{T=\frac{2T_0}{\pi}\int_0^{\theta_0}\frac{d\theta}{\sqrt{2(\cos\theta-\cos\theta_0)}}}$$

Le changement de variable donné dans l'énoncé, $\sin(\theta/2)=\sin(\theta_0/2)\sin\varphi$, conduit à

$$\begin{aligned}
T&=\frac{2T_0}{\pi}\mathcal K\!\left(\sin^2\frac{\theta_0}{2}\right),\\
\mathcal K(\chi)&=\int_0^{\pi/2}\frac{d\varphi}{\sqrt{1-\chi\sin^2\varphi}}.
\end{aligned}$$

Pour $0<\varphi\leq\pi/2$, l'intégrande est strictement croissant en $\chi$ et vaut 1 pour $\chi=0$. Comme $\sin^2(\theta_0/2)$ croît avec l'amplitude, $T$ croît aussi et dépasse $T_0$. **L'isochronisme n'est plus conservé.**

### Q19
> [!INDICATION]
> Tracer $1+\sqrt{\chi}$ et placer le milieu du côté supérieur de chaque rectangle sur la courbe.

> [!INDICATION]
> Comparer la courbe à sa tangente au milieu d'un intervalle. Que dit la concavité sur les hauteurs obtenues en recoupant cet intervalle en deux ?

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

> [!PIEGE]
> Sur le premier intervalle, l'excès d'aire est déjà $h f(h/2)-\int_0^h f(\chi)\,d\chi=(1/\sqrt{2}-2/3)h^{3/2}$. Les autres excès sont positifs. L'erreur totale ne peut donc pas être en $O(h^2)$.

### Q20
> [!INDICATION]
> Relire la définition du paramètre dans l'expression de la période et la comparer à la ligne 11. Pour chaque rectangle, à quelle distance du bord gauche faut-il évaluer l'intégrande ?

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

> [!PIEGE]
> `scipy.special.ellipk` attend le **paramètre** $\chi=\sin^2(\theta_0/2)$. Le carré est donc déjà inclus dans la valeur transmise à la fonction.

### Q21
> [!INDICATION]
> Lire $T/T_0$ sur la figure 4. Combien d'oscillations l'horloge compte-t-elle pour afficher une heure ? Distinguer durée affichée et durée écoulée.

#### Solution
Pour $\theta_0=50^\circ$, on lit sur la figure 4 $T/T_0\simeq1{,}05$, en accord avec $\frac{2}{\pi}\mathcal K(\sin^2 25^\circ)\simeq1{,}0498$. Comme $T_0=1\,\mathrm{s}$,

$$\boxed{T\simeq1{,}05\,\mathrm{s}}.$$

L'horloge attribue une seconde à chaque oscillation. Lorsqu'elle **indique une heure**, les 3 600 oscillations ont pris environ $3\,780\,\mathrm{s}$. Le retard est donc

$$\boxed{3\,600\,(T-T_0)\simeq180\,\mathrm{s}=3\,\mathrm{min}}.$$

Si l'on observe l'horloge **après une heure réelle**, elle a effectué environ $3\,600/1{,}05\simeq3\,429$ oscillations. Le retard vaut alors $3\,600\,\mathrm{s}\,(1-T_0/T)\simeq171\,\mathrm{s}$, soit environ 2 min 51 s.

### Q22
> [!INDICATION]
> Quel point d'un véhicule en mouvement rectiligne s'immobilise au contact du sol puis remonte ?

#### Solution
La cycloïde est la trajectoire d'un point d'un cercle roulant sans glisser sur une droite. C'est par exemple la trajectoire, par rapport au sol, d'un **point de la bande de roulement** d'une roue supposée rigide qui avance en ligne droite sans glisser.

#### Compléments de cours — Partie II (pendule pesant et intégrale elliptique)

**Intégrale première du pendule.** En prenant l'origine de l'énergie potentielle au point bas, on a

$$\frac{E_m}{m\ell^2}=\frac{1}{2}\dot\theta^2+\omega_0^2(1-\cos\theta)=\omega_0^2(1-\cos\theta_0).$$

Dans la Q18, $\chi=\sin^2(\theta_0/2)=\theta_0^2/4+O(\theta_0^4)$. Pour $\theta_0$ petit en radians, l'intégrande vaut $1+\chi\sin^2\varphi/2+O(\chi^2)$ uniformément en $\varphi$. Comme $\int_0^{\pi/2}\sin^2\varphi\,d\varphi=\pi/4$, la période vérifie

$$T=T_0\left(1+\frac{\theta_0^2}{16}+O(\theta_0^4)\right).$$

**Rectangles médians.** Si $f$ est de classe $\mathcal C^2$ sur $[a,b]$, la formule de Taylor au milieu de chaque intervalle de largeur $h$ donne un terme linéaire d'intégrale nulle et un reste majoré par $\max |f''|$ fois la moitié du carré de la distance au milieu.

L'erreur est donc en $O(h^3)$ par rectangle et en $O(h^2)$ au total. Cette hypothèse est satisfaite en Q20 et fait défaut en Q19.

## Partie III.A — Introduction au problème de Stefan (Q23–Q28)

**Rappel de cours.** La loi de Fourier relie le flux conductif au gradient de température. Un bilan d'énergie sur une tranche mésoscopique donne l'équation de la chaleur. On cherchera ensuite une variable sans dimension pour décrire l'évolution du profil de température.

### Q23
> [!INDICATION]
> Kelvin a modélisé la Terre par conduction pure dans un solide, sans source interne. Quelles réalités géophysiques a-t-il ignorées ?

#### Solution
Kelvin a ignoré la **convection du manteau** (transport bien plus efficace que la conduction) et la **chaleur interne de radioactivité** (U, Th, K) : le modèle conductif pur sous-estime fortement l'âge de la Terre.

### Q24
> [!INDICATION]
> Relier l'énergie transférée à la durée et à la surface orientée. Utiliser la dimension du gradient de température pour déduire celle de $\kappa$.

#### Solution
Pour un élément de surface orienté $d\vec S=\vec n\,dS$, l'énergie qui le traverse dans le sens de $\vec n$ pendant $dt$ s'écrit, avec la notation du sujet,

$$\delta\phi_Q=\vec j_Q\cdot d\vec S\,dt.$$

La densité de flux thermique est donc une puissance par unité de surface, en $\mathrm{W\,m^{-2}}$.

$$[j_Q]=\frac{[Q]}{[S][t]}=MT^{-3}.$$

Dans un milieu continu isotrope en équilibre thermodynamique local, la **loi de Fourier** donne le flux conductif

$$\vec j_Q=-\kappa\,\vec\nabla T.$$

Ici le milieu est au repos et il n'y a pas de convection. Comme le gradient de température a pour dimension $\Theta/L$, la conductivité thermique s'exprime en $\mathrm{W\,m^{-1}\,K^{-1}}$ et vérifie

$$[\kappa]=[j_Q]\frac{L}{\Theta}=MLT^{-3}\Theta^{-1}.$$

### Q25
> [!INDICATION]
> Comparer l'énergie qui entre en $y$ à celle qui sort en $y+dy$. Pourquoi l'échelle mésoscopique permet-elle de définir une température pour la tranche ?

> [!INDICATION]
> Appliquer le premier principe, puis la loi de Fourier. Quelle longueur peut-on construire à partir de $D$ et de $t$ ?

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
> [!INDICATION]
> $\theta=\dfrac{T-T_1}{T_0-T_1}$ est une transformation affine de $T$ : quelle équation vérifie-t-elle ? Lire les conditions aux limites sur $\theta$.

#### Solution
La transformation affine de la température multiplie les deux dérivées de la Q25 par le même facteur $1/(T_0-T_1)$. On trouve

$$\frac{\partial\theta}{\partial t}=D\frac{\partial^2\theta}{\partial y^2}$$

$$\begin{aligned}
\theta(y,0)&=0 &&(y>0),\\
\theta(0,t)&=1 &&(t>0),\\
\lim_{y\to+\infty}\theta(y,t)&=0 &&(t>0).
\end{aligned}$$

### Q27
> [!INDICATION]
> Poser $\eta=\dfrac{y}{2\sqrt{Dt}}$ et supposer $\theta=\theta(\eta)$ : exprimer $\partial_t\theta$ et $\partial_y^2\theta$ en fonction de $\theta'$, $\theta''$, puis ramener l'équation de la chaleur à une EDO.

#### Solution
$\partial_t\theta=-\dfrac{\eta}{2t}\theta'(\eta)$, $\partial_y^2\theta=\dfrac{\theta''(\eta)}{4Dt}$ ; l'équation de la chaleur donne $\dfrac{\theta''}{4t}=-\dfrac{\eta\theta'}{2t}$ :

$$\boxed{\theta''(\eta)+2\eta\,\theta'(\eta)=0}$$

> [!METHODE]
> Problème sans échelle de longueur (milieu semi-infini, échelon de température) ⇒ chercher une **solution de similitude** $\theta(\eta)$ avec $\eta=\dfrac{y}{2\sqrt{Dt}}$ ; l'EDP se réduit à une EDO.

### Q28
> [!INDICATION]
> Poser $\varphi=\theta'$ : résoudre $\varphi'+2\eta\varphi=0$. Intégrer, utiliser $\theta(0)=1$ et $\theta(+\infty)=0$ avec $\int_0^{+\infty}e^{-z^2}dz=\sqrt{\pi}/2$. Exprimer le résultat avec erf.

#### Solution
$\varphi(\eta)=\varphi(0)e^{-\eta^2}$, $\theta(\eta)=1+\varphi(0)\displaystyle\int_0^\eta e^{-z^2}dz$ ; $\theta(+\infty)=0$ impose $\varphi(0)=-2/\sqrt{\pi}$ :

$$\theta(\eta)=1-\frac{2}{\sqrt{\pi}}\int_0^{\eta}e^{-z^2}dz=\frac{2}{\sqrt{\pi}}\int_{\eta}^{+\infty}e^{-z^2}dz$$

En revenant à $T=T_1+(T_0-T_1)\theta$ avec $\eta=y/(2\sqrt{Dt})$, on obtient

$$\boxed{\begin{aligned}
T(y,t)&=T_1+(T_0-T_1)\,\frac{2}{\sqrt{\pi}}\int_{y/(2\sqrt{Dt})}^{+\infty}e^{-z^2}dz\\
&=T_1+(T_0-T_1)\bigl(1-\operatorname{erf}(\eta)\bigr)
\end{aligned}}$$

avec $\operatorname{erf}(x)=\dfrac{2}{\sqrt{\pi}}\displaystyle\int_0^x e^{-z^2}dz$.

## Partie III.B — Formation d'une croûte de lave solide (Q29–Q34)

**Problème de Stefan à une phase.** La frontière solide/liquide $y_s(t)$ est inconnue. On cherche une solution de similitude pour laquelle $\eta_s=y_s/(2\sqrt{Dt})$ est une constante $\lambda$. Le **bilan d'énergie à l'interface** fixe sa valeur.

### Q29
> [!INDICATION]
> Reprendre la solution générale de l'équation de la Q27 avant de fixer les constantes. Où faut-il appliquer les deux nouvelles conditions aux limites ?

#### Solution
La nouvelle température réduite est $\theta=(T-T_0)/(T_f-T_0)$. Elle vérifie la même équation qu'en Q27. L'intégration de la Q28 donne la solution générale

$$\theta(\eta)=A+B\operatorname{erf}(\eta).$$

À la surface, $\theta(0)=0$ impose $A=0$. À l'interface, $\eta_s=y_s/(2\sqrt{Dt})=\lambda$ et $\theta(\lambda)=1$, donc $B=1/\operatorname{erf}(\lambda)$. Ainsi

$$\boxed{\theta(\eta)=\frac{\operatorname{erf}(\eta)}{\operatorname{erf}(\lambda)}}.$$

### Q30
> [!INDICATION]
> Exprimer la masse solidifiée à partir du volume de la tranche. Quel est le signe de sa variation d'enthalpie ?

#### Solution
La tranche a pour masse $dm=\rho S\,dy_s$. À $T_f$, son enthalpie diminue de $dm\,\Delta h_{\mathrm{sol}\to\mathrm{liq}}(T_f)$. En notant $H_f=\Delta h_{\mathrm{sol}\to\mathrm{liq}}(T_f)>0$ l'enthalpie massique de fusion, l'énergie **libérée** vaut

$$\boxed{\delta Q=\rho\,S\,dy_s\,H_f}.$$

### Q31
> [!INDICATION]
> Orienter la normale à l'interface vers la croûte. Quel signe faut-il attribuer à la composante du flux de chaleur sur l'axe $Oy$ ?

#### Solution
L'axe $Oy$ est orienté vers le bas. La lave liquide reste à $T_f$, donc toute l'énergie libérée traverse l'interface vers le solide, dans le sens $-\vec u_y$. Avec la loi de Fourier du côté solide,

$$\begin{aligned}
\rho H_f S\,dy_s&=-j_Q(y_s^-,t)S\,dt\\
&=\kappa\left.\frac{\partial T}{\partial y}\right|_{y_s^-}S\,dt.
\end{aligned}$$

En divisant par $S\,dt$, on obtient

$$\boxed{\rho H_f\,\frac{dy_s}{dt}=\kappa\left.\frac{\partial T}{\partial y}\right|_{y_s^-}}.$$

### Q32
> [!INDICATION]
> Calculer la dérivée partielle de $T$ par rapport à $y$ avant de l'évaluer en $y_s$. Dériver ensuite $y_s=2\lambda\sqrt{Dt}$ par rapport au temps et utiliser la Q31.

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
> [!INDICATION]
> Comment encadrer un zéro d'une fonction continue, puis réduire l'intervalle en utilisant uniquement le signe de la fonction ?

#### Solution
On peut procéder par **dichotomie**. La Q32 revient, pour $\lambda>0$, à chercher le zéro de

$$F(\lambda)=\sqrt{\pi}\,\lambda e^{\lambda^2}\operatorname{erf}(\lambda)-\frac{c(T_f-T_0)}{H_f}.$$

Sur $[0,+\infty[$, $F$ est continue et strictement croissante car les trois facteurs variables sont croissants et strictement positifs pour $\lambda>0$. Elle part d'une valeur négative et tend vers $+\infty$.

On choisit un intervalle $[a,b]$ où $F$ change de signe, par exemple $[0,2]$ avec les données du sujet.

On évalue $F$ au milieu. Si elle s'annule, on a la solution. Sinon on garde la moitié où elle change de signe et on recommence. Après $n$ divisions, le milieu de l'intervalle restant approche la racine à $(b-a)/2^{n+1}$ près. On s'arrête lorsque cette borne atteint la précision voulue.

### Q34
> [!INDICATION]
> Repérer sur la figure 7 l'ordonnée imposée par la Q32. Convertir les six mois en secondes pour le calcul, puis en années pour la comparaison sur la figure 8.

#### Solution
La figure 7 représente $G(\lambda)=e^{-\lambda^2}/(\lambda\operatorname{erf}(\lambda))$. D'après la Q32, il faut couper cette courbe par l'horizontale d'ordonnée

$$\frac{\sqrt{\pi}\,H_f}{c(T_f-T_0)}\simeq1{,}77\times\frac{400}{1\times1\,000}\simeq0{,}71.$$

On lit $\boxed{\lambda\approx0{,}86}$. Pour six mois, on prend $t\approx6\times30\times24\times3\,600\,\mathrm{s}\approx1{,}56\times10^7\,\mathrm{s}$. Avec $D=7\times10^{-7}\,\mathrm{m^2\,s^{-1}}$, on trouve $\sqrt{Dt}\approx3{,}3\,\mathrm{m}$, donc

$$\boxed{y_s=2\lambda\sqrt{Dt}\approx2\times0{,}86\times3{,}3\,\mathrm{m}\approx5{,}7\,\mathrm{m}}.$$

Sur la figure 8, la profondeur augmente vers le bas. À $t=0{,}5$ an, la courbe théorique passe près de $6\,\mathrm{m}$ et les points expérimentaux voisins se situent entre $5$ et $6\,\mathrm{m}$. L'épaisseur calculée est compatible avec ces mesures.

#### Compléments de cours — Partie III (Stefan, erf et croûte de lave)

**Diffusion dans le demi-espace sans changement de phase.** Pour $y>0$ initialement à $T_1$ et la surface portée à $T_0$ à $t=0$, la Q28 donne

$$T=T_1+(T_0-T_1)\bigl(1-\operatorname{erf}(\eta)\bigr).$$

Le profil thermique s'étale en $\sqrt{Dt}$. La fonction $\operatorname{erf}$ s'annule en $0$, tend vers $1$ en $+\infty$ et vérifie $\operatorname{erf}(x)\sim 2x/\sqrt{\pi}$ au voisinage de zéro.

**Croûte de lave (Stefan solide/liquide).** Dans la croûte $0\leq y\leq y_s(t)$, $T=T_0+(T_f-T_0)\operatorname{erf}(\eta)/\operatorname{erf}(\lambda)$. Le bilan d'enthalpie à l'interface détermine $\lambda$ par la relation

$$\sqrt{\pi}\lambda e^{\lambda^2}\operatorname{erf}(\lambda)=\frac{c(T_f-T_0)}{H_f}.$$

L'épaisseur croît selon $y_s=2\lambda\sqrt{Dt}\propto\sqrt{t}$.

**Recherche de zéro.** Pour vérifier l'encadrement de la Q33, on peut minorer $e^{-z^2}$ par $e^{-\lambda^2}$ sur $[0,\lambda]$ dans l'intégrale définissant $\operatorname{erf}$. On obtient $F(\lambda)\geq 2\lambda^2-2{,}5$ avec les données numériques.

Ainsi $F(2)>0$ et $F(0)=-2{,}5$.

## Bilan

**Méthodes à retenir** :

- Balistique avec frottement linéaire : $\tau=m/\alpha$, relaxation de $\vec{v}$ vers $\vec{v}_\infty=\vec{g}\tau$ en $e^{-t/\tau}$, asymptote verticale $y=\tau v_0\cos\theta_0$.
  On distingue les régimes $t\ll\tau$ (parabole) et $t\gg\tau$ (chute verticale à $v_\infty$) (Q5–Q10).
- La fonction de Lambert vérifie $We^W=\chi$, deux branches sur $]-1/e,0[$, résolution de $at+b+ce^{dt}=0$. On intègre $(\chi+e^W)W'=1$ par Euler explicite.
  Les Q13 et Q14 utilisent la branche principale pour déterminer l'instant d'impact et la portée, $t^*=\tau[W(ue^u)-u]$, $\ell=\tau v_0\cos\theta_0(1-W(ue^u)/u)$. L'angle optimal vaut $\theta_{\max}\approx28^\circ$ pour les données de Q15 (Q11–Q15).
- Pendule pesant : $\ddot\theta+\omega_0^2\sin\theta=0$, $T_0=2\pi\sqrt{\ell/g}$ (isochronisme approché seulement), $T=\frac{2T_0}{\pi}\mathcal K(\sin^2\frac{\theta_0}{2})$.
  Pour $\mathcal K$, on peut utiliser les rectangles médians ou `ellipk`. À $50^\circ$, $T\approx1{,}05T_0$ et le retard est proche de 3 min par heure (Q16–Q22).
- Conduction thermique : loi de Fourier, équation de la chaleur, $D=\kappa/(\rho c)$, $L=\sqrt{Dt}$, solution de similitude $\eta=y/(2\sqrt{Dt})$, $\theta=1-\operatorname{erf}(\eta)$ (Q24–Q28).
- Stefan / croûte de lave : $\theta=\operatorname{erf}(\eta)/\operatorname{erf}(\lambda)$. La condition de Stefan $\sqrt{\pi}\lambda e^{\lambda^2}\operatorname{erf}(\lambda)=c(T_f-T_0)/H_f$, résolue par dichotomie, donne $\lambda\approx0{,}86$ et $y_s=2\lambda\sqrt{Dt}\approx5{,}7$ m après 6 mois (Q29–Q34).

**Prérequis à revoir** : PFD et trajectoires, équations différentielles linéaires du premier ordre, moment cinétique et intégrale première, séparation des variables, loi de Fourier et bilan thermique, EDP de la chaleur et similitude, méthodes numériques (Euler, rectangles médians, dichotomie), fonctions spéciales de `scipy`.

**Questions classiques transposables** : Q2–Q4 (balistique sans frottement), Q6 (vitesse limite), Q12 (Euler explicite + `lambertw`), Q13–Q14 (équation $at+b+ce^{dt}=0$), Q18 (période exacte du pendule), Q20 (rectangles médians + `ellipk`), Q27–Q28 (variable de similitude + erf), Q31–Q34 (condition de Stefan, racine par dichotomie).
