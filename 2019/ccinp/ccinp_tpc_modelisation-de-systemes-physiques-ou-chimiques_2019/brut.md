# CCINP TPC — Modélisation de systèmes physiques ou chimiques 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de **Modélisation** du concours CCINP, filière TPC, session 2019 (jeudi 2 mai, 8 h – 12 h, calculatrices autorisées). Le sujet comporte **43 questions** en trois parties partiellement indépendantes, consacrées à la **modélisation du mouvement d'une plateforme en mer** par un oscillateur harmonique à un degré de liberté : une masse $m = 110$ tonnes (partie supérieure rigide de la plateforme), reliée à un ressort de raideur $k$ (rigidité du support) et à un amortisseur de constante $\gamma$ (effet de l'eau environnante), soumise à une excitation externe $F_{exc}(t) = F_0\cos(\omega t)$ (vagues), se déplaçant selon l'axe $Ox$.

- **Partie I (Q1–Q20)** : résolution analytique — oscillateur libre (Q1–Q7), amorti (Q8–Q15, avec identification de $k$, $\zeta$, $\gamma$ sur le relevé de la figure 2 en Q15), forcé sinusoïdal (Q16–Q20 : facteur d'amplification et résonance) ;
- **Partie II (Q21–Q35)** : codage numpy de la résolution numérique — discrétisation en temps (Q21–Q22), algorithme d'Euler (Q23–Q24), algorithme de Leapfrog (Q25–Q29), fonctions `integration`, `force`, `force_exc` (Q30–Q33), erreur maximale absolue `ema` (Q34–Q35) ;
- **Partie III (Q36–Q43)** : analyse d'un cas simple (sans amortissement ni excitation, $t_{max} = 10$ s, $x_0 = 0{,}02$ m, $v_0 = 0$) — ordre de grandeur des pas de temps et ordre des algorithmes (tableau 2, Q36–Q37), dérive d'énergie d'Euler (Q38), réversibilité en temps (Q39–Q41), erreur sur $x$ en longue durée (figure 5, Q42), bilan comparatif (Q43).

Notions mobilisées : équation différentielle linéaire du second ordre à coefficients constants, oscillateur harmonique (pulsation propre, pseudo-pulsation, décrément logarithmique), régime sinusoïdal forcé (amplification dynamique, résonance), intégration numérique explicite (Euler, Leapfrog), ordre d'une méthode, réversibilité temporelle, énergie mécanique.

**Limite de la source** : extraction textuelle sans OCR ; les schémas (figures 1, 3, 4), la courbe de la figure 2 et les courbes de la figure 5 sont des images. Les coordonnées des deux points de la figure 2 et le tableau 2 sont en revanche donnés en texte et sont utilisés tels quels ; pour les tracés qualitatifs (Q5, Q7, Q11) et la lecture de la figure 5 (Q42), la méthode et la réponse déductible sont données, la limite étant signalée.

## Partie I — Résolution analytique et détermination des paramètres pour la modélisation

**I.1 — Ressort sans amortissement et sans excitation**

### Q1
#### Solution
Le poids $\vec{P} = -mg\,\vec{e_z}$ et la réaction normale $\vec{R_N} = R_N\,\vec{e_z}$ de la base horizontale sont verticaux, donc perpendiculaires à l'axe $Ox$ :

$$\vec{P}\cdot\vec{e_x} = 0$$

$$\vec{R_N}\cdot\vec{e_x} = 0$$

**$\vec{P}$ et $\vec{R_N}$ n'interviennent pas dans le bilan des forces projeté sur $Ox$.**

### Q2
#### Solution
Sans amortisseur ni excitation, et sans frottement solide sur la base horizontale, la seule force s'exerçant sur la masse selon $Ox$ est la force de rappel du ressort $\vec{F_k} = -kx\,\vec{e_x}$. Le principe fondamental de la dynamique projeté sur $Ox$ donne :

$$m\ddot{x} = -kx$$

$$\boxed{m\ddot{x} + kx = 0}$$

### Q3
#### Solution
L'équation $m\ddot{x} + kx = 0$ s'écrit $\ddot{x} + \omega_0^2 x = 0$ avec :

$$\boxed{\omega_0 = \sqrt{\frac{k}{m}}}$$

$\omega_0$ est la **pulsation propre** du système (en rad/s) ; la période propre est $T_0 = 2\pi/\omega_0$.

La solution générale $x(t) = A_0\sin(\omega_0 t) + B_0\cos(\omega_0 t)$ et sa dérivée $x'(t) = A_0\omega_0\cos(\omega_0 t) - B_0\omega_0\sin(\omega_0 t)$ donnent, avec $x(0) = x_0$ et $\dot{x}(0) = \dot{x}_0$ :

$$\boxed{A_0 = \frac{\dot{x}_0}{\omega_0}}$$

$$\boxed{B_0 = x_0}$$

### Q4
#### Solution
En écrivant $x(t) = R_0\cos(\omega_0 t - \varphi_0) = R_0\cos\varphi_0\cos(\omega_0 t) + R_0\sin\varphi_0\sin(\omega_0 t)$ et en identifiant avec l'équation (2) :

$$R_0\cos\varphi_0 = B_0 = x_0$$

$$R_0\sin\varphi_0 = A_0 = \frac{\dot{x}_0}{\omega_0}$$

D'où :

$$\boxed{R_0 = \sqrt{x_0^2 + \left(\frac{\dot{x}_0}{\omega_0}\right)^2}}$$

$$\boxed{\tan\varphi_0 = \frac{\dot{x}_0}{\omega_0 x_0}}$$

(le quadrant de $\varphi_0$ est fixé par les signes de $x_0$ et de $\dot{x}_0$).

### Q5
#### Solution
$x(t)$ est une sinusoïde de pulsation $\omega_0$, d'amplitude $R_0$, valant $x_0$ à $t = 0$, de période $T_0 = 2\pi/\omega_0$ :

```text
x
R0 |      ___
   |     /   \          ___
x0 |----*-----\--------/---\------
   |   /       \      /     \    /
 0 |--/---------\----/-------\--/---- t
   | 0          T0
```

### Q6
#### Solution
L'énergie cinétique et l'énergie potentielle (de pesanteur nulle à hauteur constante, élastique pour le ressort) sont :

$$K(t) = \frac{1}{2}m\dot{x}(t)^2$$

$$U(t) = \frac{1}{2}kx(t)^2$$

Avec $x(t) = R_0\cos(\omega_0 t - \varphi_0)$ et $\dot{x}(t) = -R_0\omega_0\sin(\omega_0 t - \varphi_0)$ :

$$E(t) = \frac{1}{2}mR_0^2\omega_0^2\sin^2(\omega_0 t - \varphi_0) + \frac{1}{2}kR_0^2\cos^2(\omega_0 t - \varphi_0)$$

Comme $m\omega_0^2 = k$, il vient :

$$\boxed{E(t) = \frac{kR_0^2}{2}}$$

**Justification** : en l'absence de tout frottement, le système est conservatif ; l'énergie mécanique est constante, égale à l'énergie potentielle maximale (atteinte aux élongations extrêmes $\pm R_0$ où la vitesse s'annule).

### Q7
#### Solution
$E(t)$ est une constante (droite horizontale d'ordonnée $kR_0^2/2$) ; $K(t)$ et $U(t)$ oscillent en opposition de phase à la pulsation $2\omega_0$ (période $T_0/2$), entre $0$ et $E$ : $K$ est maximale quand $U = 0$ (passage à l'équilibre, vitesse maximale) et inversement :

```text
E |  E = kR0²/2  ----------------------
K,U|     /\      /\      /\
   |    /  \    /  \    /  \
 0 |---/----\--/----\--/----\---- t
```

**I.2 — Ressort avec amortissement et sans excitation**

### Q8
#### Solution
La force de frottement visqueux est $\vec{F_d} = -\gamma\vec{v} = -\gamma\dot{x}\,\vec{e_x}$. Le PFD projeté sur $Ox$ donne $m\ddot{x} = -kx - \gamma\dot{x}$, soit :

$$\ddot{x} + \frac{\gamma}{m}\dot{x} + \frac{k}{m}x = 0$$

En posant $\omega_0^2 = k/m$ et $2\zeta\omega_0 = \gamma/m$ :

$$\boxed{\ddot{x} + 2\zeta\omega_0\dot{x} + \omega_0^2 x = 0}$$

$$\boxed{\zeta = \frac{\gamma}{2m\omega_0} = \frac{\gamma}{2\sqrt{km}}}$$

### Q9
#### Solution
Avec $x(t) = e^{-\zeta\omega_0 t}(A_d\cos(\omega_d t) + B_d\sin(\omega_d t))$ et $\omega_d = \omega_0\sqrt{1-\zeta^2}$ :

- $x(0) = A_d = x_0$ ;
- $\dot{x}(0) = -\zeta\omega_0 A_d + B_d\omega_d = \dot{x}_0$.

D'où :

$$\boxed{A_d = x_0}$$

$$\boxed{B_d = \frac{\dot{x}_0 + \zeta\omega_0 x_0}{\omega_d}}$$

### Q10
#### Solution
En écrivant $A_d\cos(\omega_d t) + B_d\sin(\omega_d t) = R_d\cos(\omega_d t - \varphi_d)$ avec $A_d = R_d\cos\varphi_d$ et $B_d = R_d\sin\varphi_d$ :

$$\boxed{R_d = \sqrt{A_d^2 + B_d^2} = \sqrt{x_0^2 + \left(\frac{\dot{x}_0 + \zeta\omega_0 x_0}{\omega_d}\right)^2}}$$

$$\boxed{\tan\varphi_d = \frac{B_d}{A_d} = \frac{\dot{x}_0 + \zeta\omega_0 x_0}{\omega_d x_0}}$$

### Q11
#### Solution
$x(t)$ est une sinusoïde de pseudo-pulsation $\omega_d$ (pseudo-période $T_d = 2\pi/\omega_d$), dont l'amplitude est enveloppée par $\pm R_d e^{-\zeta\omega_0 t}$ ; à $t = 0$, $x = x_0$ :

```text
x
+Rd|  .------------------------------  enveloppe +Rd e^(−ζω0 t)
x0 |----*--\        /\        /
  0 |------\------/--\------/--\---- t
-Rd|  '------------------------------  enveloppe −Rd e^(−ζω0 t)
         0  Td
```

### Q12
#### Solution
L'énergie totale est $E(t) = \frac{1}{2}m\dot{x}(t)^2 + \frac{1}{2}kx(t)^2$ avec $x(t)$ donnée par l'équation (7) ; c'est en général une fonction du temps (décroissante, voir Q13).

- **Cas $\zeta = 0$** : on retrouve l'oscillateur non amorti, $\omega_d = \omega_0$, $R_d = R_0$, et $E = kR_0^2/2$ constante (Q6) ;
- **Cas $\zeta = 1$** (amortissement critique) : $\omega_d = 0$, $x(t) = e^{-\omega_0 t}[x_0 + (\dot{x}_0 + \omega_0 x_0)t]$ — retour à l'équilibre sans osciller, et $E(t) \to 0$.

### Q13
#### Solution
En dérivant $E = \frac{1}{2}m\dot{x}^2 + \frac{1}{2}kx^2$ et en utilisant l'équation du mouvement $m\ddot{x} + kx = -\gamma\dot{x}$ (équation (5) × m) :

$$\frac{dE}{dt} = m\dot{x}\ddot{x} + kx\dot{x} = \dot{x}(m\ddot{x} + kx)$$

$$\boxed{\frac{dE}{dt} = -\gamma\,\dot{x}^2 \leq 0}$$

**$E$ est une fonction décroissante de $t$**, à cause de la **dissipation d'énergie par le frottement visqueux** de l'amortisseur (puissance dissipée $\gamma\dot{x}^2$).

### Q14
#### Solution
Avec $t_2 = t_1 + \tau_d$ et $\tau_d = 2\pi/\omega_d$, on a $\cos(\omega_d t_2 - \varphi_d) = \cos(\omega_d t_1 + 2\pi - \varphi_d) = \cos(\omega_d t_1 - \varphi_d)$. L'équation (7) donne alors :

$$\frac{x_2}{x_1} = e^{-\zeta\omega_0(t_2 - t_1)} = e^{-\zeta\omega_0\tau_d} = e^{-2\pi\zeta\omega_0/\omega_d} = e^{-2\pi\zeta/\sqrt{1-\zeta^2}}$$

Pour $\zeta \ll 1$, $\sqrt{1-\zeta^2} \approx 1$, d'où le **décrément logarithmique** :

$$\boxed{\ln\frac{x_1}{x_2} \approx 2\pi\zeta}$$

### Q15
#### Solution
$m = 110$ t $= 1{,}1\times10^5$ kg. Les deux points indiqués sur la figure 2 sont deux maxima successifs : $(t_1, x_1) = (4{,}004004\ \text{s}, 0{,}014602\ \text{m})$ et $(t_2, x_2) = (8{,}008008\ \text{s}, 0{,}010661\ \text{m})$, donc :

$$\tau_d = t_2 - t_1 = 4{,}004004\ \text{s}$$

$$\omega_d = \frac{2\pi}{\tau_d} \approx 1{,}5688\ \text{rad/s}$$

$$\ln\frac{x_1}{x_2} = \ln\frac{0{,}014602}{0{,}010661} \approx 0{,}3146 \approx 2\pi\zeta$$

$$\boxed{\zeta \approx \frac{0{,}3146}{2\pi} \approx 0{,}050}$$

$$\omega_0 = \frac{\omega_d}{\sqrt{1-\zeta^2}} \approx 1{,}5707\ \text{rad/s} \approx \frac{\pi}{2}$$

$$\boxed{k = m\omega_0^2 \approx 1{,}1\times10^5 \times (1{,}5707)^2 \approx 2{,}71\times10^5\ \text{N/m}}$$

$$\boxed{\gamma = 2\zeta m\omega_0 \approx 2 \times 0{,}05 \times 1{,}1\times10^5 \times 1{,}5707 \approx 1{,}73\times10^4\ \text{N·s/m}}$$

**Influence de $\zeta$ sur le tracé** : lorsque $\zeta$ augmente (toujours $< 1$), l'enveloppe $R_d e^{-\zeta\omega_0 t}$ décroît plus vite et la pseudo-période $T_d = 2\pi/(\omega_0\sqrt{1-\zeta^2})$ augmente légèrement ; pour $\zeta \geq 1$ (amortissement critique ou suramorti), il n'y a plus d'oscillation : retour monotone vers l'équilibre.

**I.3 — Ressort avec amortissement et avec excitation**

### Q16
#### Solution
Avec $\vec{F}_{exc}(t) = F_0\cos(\omega t)\,\vec{e_x}$, le PFD projeté sur $Ox$ s'écrit $m\ddot{x} = -kx - \gamma\dot{x} + F_0\cos(\omega t)$, soit :

$$\boxed{\ddot{x} + 2\zeta\omega_0\dot{x} + \omega_0^2 x = \frac{F_0}{m}\cos(\omega t)}$$

### Q17
#### Solution
En représentation complexe, on pose $\underline{x}(t) = X e^{i(\omega t - \varphi)}$ (partie réelle égale à $x_{exc}(t)$). En substituant dans l'équation (11) :

$$\left(-\omega^2 + 2i\zeta\omega_0\omega + \omega_0^2\right)X e^{-i\varphi} = \frac{F_0}{m}$$

Le module donne :

$$\boxed{X = \frac{F_0}{m\sqrt{(\omega_0^2 - \omega^2)^2 + (2\zeta\omega_0\omega)^2}}}$$

et l'argument donne :

$$\boxed{\tan\varphi = \frac{2\zeta\omega_0\omega}{\omega_0^2 - \omega^2}}$$

### Q18
#### Solution
Par définition $M = X/(F_0/k)$, et comme $k = m\omega_0^2$ :

$$M = \frac{k}{m\sqrt{(\omega_0^2-\omega^2)^2 + (2\zeta\omega_0\omega)^2}} = \frac{\omega_0^2}{\sqrt{(\omega_0^2-\omega^2)^2 + (2\zeta\omega_0\omega)^2}}$$

Avec $r = \omega/\omega_0$ :

$$\boxed{M(r) = \frac{1}{\sqrt{(1-r^2)^2 + (2\zeta r)^2}}}$$

**Sens physique** : $M$ est le **facteur d'amplification dynamique** — rapport de l'amplitude $X$ de la réponse forcée permanente à la flèche statique $F_0/k$ que produirait la même force $F_0$ appliquée statiquement.

### Q19
#### Solution
$M$ est maximale quand le dénominateur $f(r) = (1-r^2)^2 + 4\zeta^2 r^2$ est minimal :

$$f'(r) = -4r(1-r^2) + 8\zeta^2 r = 4r\,(r^2 - 1 + 2\zeta^2) = 0$$

La racine non nulle est $r^2 = 1 - 2\zeta^2$, qui n'existe que si $\zeta < 1/\sqrt{2}$ :

$$\boxed{r_{res} = \sqrt{1-2\zeta^2}}$$

$$\boxed{\omega_{res} = \omega_0\sqrt{1-2\zeta^2}}$$

$$\boxed{M_{max} = \frac{1}{2\zeta\sqrt{1-\zeta^2}}}$$

### Q20
#### Solution
Une période moyenne des vagues de $T = 8$ s donne $\omega = 2\pi/8 \approx 0{,}785$ rad/s. Avec $\omega_0 \approx 1{,}57$ rad/s (Q15) :

$$r = \frac{\omega}{\omega_0} \approx 0{,}50$$

La résonance aurait lieu vers $r_{res} = \sqrt{1-2\zeta^2} \approx 1$ : **la fréquence des vagues est très éloignée de la résonance** ($r \approx 0{,}5$). L'amplification vaut :

$$M = \frac{1}{\sqrt{(1-0{,}5^2)^2 + (2\times0{,}05\times0{,}5)^2}} \approx 1{,}33$$

**Conclusion** : la plateforme n'entre pas en résonance ; elle oscille à la fréquence des vagues avec une amplitude $X = M\,F_0/k \approx 1{,}33\,F_0/k$, du même ordre de grandeur que la flèche statique $F_0/k$ — mouvement modéré, sans amplification résonante (le régime transitoire, lui, s'amortit en quelques $\approx 1/(\zeta\omega_0) \approx 13$ s).

## Partie II — Modélisation : codage

### Q21
#### Solution
Les $N$ points sont $t = 0, \Delta t, \dots, (N-1)\Delta t$ avec $N-1$ pas sur la durée $t_{max}$, donc $N - 1 = t_{max}/\Delta t$ :

```python
N = int(tmax/dt) + 1
```

### Q22
#### Solution

```python
t = np.linspace(0, tmax, N)
```

(équivalent à `t = dt*np.arange(N)` lorsque $t_{max} = (N-1)\Delta t$).

### Q23
#### Solution
L'accélération à l'instant $n$ est $a_n = (F_n - kx_n - \gamma v_n)/m$. Le schéma d'Euler (développements de Taylor tronqués à l'ordre 1) donne :

$$x_{n+1} = x_n + v_n\,\Delta t$$

$$\boxed{v_{n+1} = v_n + \frac{F_n - kx_n - \gamma v_n}{m}\,\Delta t}$$

### Q24
#### Solution

```python
for i in range(N-1):
    a = (F[i] - k*x[i] - gamma*v[i])/m
    x[i+1] = x[i] + v[i]*dt
    v[i+1] = v[i] + a*dt
    E[i+1] = 0.5*m*v[i+1]**2 + 0.5*k*x[i+1]**2
```

### Q25
#### Solution
En Leapfrog, la vitesse au demi-pas s'obtient par $v_{n+1/2} = v_{n-1/2} + a_n\Delta t$, avec l'approximation centrée $v_n \approx (v_{n-1/2} + v_{n+1/2})/2$ dans l'accélération $a_n = (F_n - kx_n - \gamma v_n)/m$ :

$$v_{n+1/2} = v_{n-1/2} + \frac{\Delta t}{m}\left(F_n - kx_n - \gamma\frac{v_{n-1/2}+v_{n+1/2}}{2}\right)$$

$$v_{n+1/2}\left(1 + \frac{\gamma\Delta t}{2m}\right) = v_{n-1/2}\left(1 - \frac{\gamma\Delta t}{2m}\right) - \frac{k\Delta t}{m}x_n + \frac{F_n\Delta t}{m}$$

Avec $\gamma/(2m) = \zeta\omega_0$ et $k/m = \omega_0^2$ :

$$\boxed{x_{n+1} = x_n + v_{n+1/2}\,\Delta t}$$

$$\boxed{v_{n+1/2} = \frac{(1-\zeta\omega_0\Delta t)\,v_{n-1/2} - \omega_0^2\Delta t\,x_n + \dfrac{F_n}{m}\Delta t}{1+\zeta\omega_0\Delta t}}$$

### Q26
#### Solution
Dans l'algorithme de Leapfrog, $x[i+1]$ est évalué à l'instant $(i+1)\Delta t$ mais $v[i+1]$ à l'instant $(i+1/2)\Delta t$ : **évaluer $E[i+1] = \frac{1}{2}mv[i+1]^2 + \frac{1}{2}kx[i+1]^2$ mélangerait une énergie cinétique et une énergie potentielle prises à deux instants différents**. On préfère donc évaluer $E[i]$.

### Q27
#### Solution

$$\boxed{E[i] = \frac{1}{2}m\,v[i]^2 + \frac{1}{2}k\,x[i]^2}$$

### Q28
#### Solution

```python
fac1 = 1 - zeta*om0*dt
fac2 = 1/(1 + zeta*om0*dt)
for i in range(N-1):
    v[i+1] = fac2*(fac1*v[i] - om0**2*dt*x[i] + F[i]*dt/m)
    x[i+1] = x[i] + v[i+1]*dt
```

### Q29
#### Solution

```python
fac1 = 1 - zeta*om0*dt
fac2 = 1/(1 + zeta*om0*dt)
for i in range(N-1):
    v[i+1] = fac2*(fac1*v[i] - om0**2*dt*x[i] + F[i]*dt/m)
    x[i+1] = x[i] + v[i+1]*dt
    E[i]   = 0.5*m*v[i]**2 + 0.5*k*x[i]**2
```

### Q30
#### Solution

```python
def integration(F):
    x[0] = x0
    v[0] = v0                          # pour Leapfrog : v[0] ~ v(-dt/2)
    E[0] = 0.5*m*v[0]**2 + 0.5*k*x[0]**2
    if algo == 0:                      # algorithme d'Euler
        for i in range(N-1):
            a = (F[i] - k*x[i] - gamma*v[i])/m
            x[i+1] = x[i] + v[i]*dt
            v[i+1] = v[i] + a*dt
            E[i+1] = 0.5*m*v[i+1]**2 + 0.5*k*x[i+1]**2
    else:                              # algorithme de Leapfrog
        fac1 = 1 - zeta*om0*dt
        fac2 = 1/(1 + zeta*om0*dt)
        for i in range(N-1):
            v[i+1] = fac2*(fac1*v[i] - om0**2*dt*x[i] + F[i]*dt/m)
            x[i+1] = x[i] + v[i+1]*dt
            E[i]   = 0.5*m*v[i]**2 + 0.5*k*x[i]**2
    return x, v, E
```

(`algo`, `N`, `x`, `v`, `E`, `dt`, `m`, `k`, `gamma`, `zeta`, `om0`, `x0`, `v0` sont des variables globales.)

### Q31
#### Solution

```python
def force(F0, t, w):
    return F0*cos(w*t)
```

### Q32
#### Solution

```python
def force_exc():
    for i in range(N):
        if exc:
            F[i] = force(F0, t[i], w)
        else:
            F[i] = 0.0
    return F
```

### Q33
#### Solution

```python
from math import *
import numpy as np

tmax = 10.0; dt = 0.001          # durée et pas de temps (s)
m  = 110e3                       # masse (kg)
k  = 2.71e5                      # raideur (N/m), valeur de Q15
om0 = sqrt(k/m); zeta = 0.05     # pulsation propre, amortissement (Q15)
gamma = 2*zeta*om0*m             # constante d'amortissement (N.s/m)
x0 = 0.02; v0 = 0.0              # conditions initiales
F0 = 0.0; w = 0.0                # excitation
algo = 0                         # 0 = Euler, 1 = Leapfrog
exc  = False                     # excitation active ?

N = int(tmax/dt) + 1
t = np.linspace(0, tmax, N)
x = np.zeros(N); v = np.zeros(N); E = np.zeros(N); F = np.zeros(N)

F = force_exc()
x, v, E = integration(F)
```

### Q34
#### Solution

```python
def ema(d, dref):
    n = len(d)
    e = 0.0
    for i in range(n):
        if abs(d[i]-dref[i]) > e:
            e = abs(d[i]-dref[i])
    return e
```

(équivalent à `np.max(np.abs(np.array(d)-np.array(dref)))` ; `d` données numériques, `dref` données analytiques de référence, de même dimension `n`).

### Q35
#### Solution
Dans la boucle de Leapfrog (Q28–Q29), qui tourne pour $i = 0, \dots, N-2$, c'est $E[i]$ qui est rempli : le dernier indice utile est donc **$N-2$** (pour Euler, $E[0]$ est initialisé à part au cas $t = 0$ puis $E[i+1]$ jusqu'à $N-1$ ; on se restreint aux indices communs $0 \dots N-2$). On réécrit `ema` avec le nombre de points à considérer :

```python
def ema(d, dref, n):
    e = 0.0
    for i in range(n):
        if abs(d[i]-dref[i]) > e:
            e = abs(d[i]-dref[i])
    return e
# appel : ema(E, E_ana, N-1)   -> indices 0 à N-2
```

## Partie III — Modélisation : analyse des résultats d'un cas simple

### Q36
#### Solution
D'après Q15, $\omega_0 \approx 1{,}57$ rad/s, donc la période propre vaut $T_0 = 2\pi/\omega_0 \approx 4{,}0$ s. Les pas du tableau 2, $\Delta t = 0{,}05$ à $0{,}001$ s, correspondent à $T_0/\Delta t \approx 80$ à $4000$ points par période : **$\Delta t \ll T_0$** (et $\Delta t \ll 1/\omega_0 \approx 0{,}64$ s), ce qui assure un bon échantillonnage de l'oscillation par la discrétisation.

### Q37
#### Solution
- **Euler** : $128{,}02/0{,}05 \approx 2{,}6\times10^3$ ; $15{,}14/0{,}01 \approx 1{,}5\times10^3$ ; $7{,}12/0{,}005 \approx 1{,}4\times10^3$ ; $1{,}36/0{,}001 \approx 1{,}4\times10^3$ J/s — le rapport EMA/$\Delta t$ reste du même ordre : l'erreur globale sur $E$ est **proportionnelle à $\Delta t$, d'ordre 1** :

$$\boxed{\text{Euler : } \mathrm{EMA}(E) = \mathcal{O}(\Delta t)}$$

- **Leapfrog** : $0{,}0837/0{,}05^2 \approx 33{,}5$ ; $0{,}00335/0{,}01^2 \approx 33{,}5$ ; $0{,}000837/0{,}005^2 \approx 33{,}5$ ; $0{,}0000335/0{,}001^2 \approx 33{,}5$ — le rapport EMA/$\Delta t^2$ est constant : l'erreur globale sur $E$ est **proportionnelle à $\Delta t^2$, d'ordre 2** :

$$\boxed{\text{Leapfrog : } \mathrm{EMA}(E) \approx 33{,}5\,\Delta t^2 = \mathcal{O}(\Delta t^2)}$$

### Q38
#### Solution
Cas sans amortissement ni excitation : $x_{n+1} = x_n + v_n\Delta t$ et $v_{n+1} = v_n - \omega_0^2 x_n\Delta t$. Alors :

$$E_{n+1} - E_n = \frac{1}{2}m(v_{n+1}^2 - v_n^2) + \frac{1}{2}k(x_{n+1}^2 - x_n^2)$$

$$E_{n+1} - E_n = \frac{1}{2}m(-\omega_0^2 x_n\Delta t)(2v_n - \omega_0^2 x_n\Delta t) + \frac{1}{2}k(v_n\Delta t)(2x_n + v_n\Delta t)$$

Les termes en $x_n v_n$ se compensent car $m\omega_0^2 = k$, d'où :

$$\boxed{E_{n+1} - E_n = \frac{1}{2}k\,\Delta t^2\left(\omega_0^2 x_n^2 + v_n^2\right) \geq 0}$$

**À chaque pas d'Euler, $E$ augmente** (dérive positive, d'ordre $\Delta t^2$ par pas). Sur $N \approx t_{max}/\Delta t$ pas, la dérive totale est en $\mathcal{O}(\Delta t)$ : c'est exactement l'ordre 1 observé dans le tableau 2 pour l'EMA sur $E$.

### Q39
#### Solution
Dans le cas simple (sans amortissement ni excitation), le système physique est **conservatif et réversible en temps** : si $x(t)$ est solution, $x(-t)$ aussi, et l'énergie mécanique est exactement constante. Un algorithme d'intégration destiné à ce problème doit partager cette propriété (ou du moins ne pas dériver séculairement en énergie) : sinon, comme on le verra, l'erreur s'accumule irrémédiablement avec la durée de simulation — rédhibitoire pour des simulations de plusieurs heures. **La réversibilité en temps est donc un critère de qualité essentiel ici.**

### Q40
#### Solution
On applique un pas $+\Delta t$ puis un pas $-\Delta t$ à partir de $(x_n, v_n)$.

- **Euler** : $x_{n+1} = x_n + v_n\Delta t$, $v_{n+1} = v_n + a_n\Delta t$, puis $\bar{x}_n = x_{n+1} - v_{n+1}\Delta t = x_n - a_n\Delta t^2$. Dans le cas simple, $a_n = -\omega_0^2 x_n$ :

$$\boxed{\bar{x}_n = x_n\left(1 + \omega_0^2\Delta t^2\right)}$$

Donc $\bar{x}_n \neq x_n$ : on peut **déjà conclure**, Euler n'est pas réversible en temps.

- **Leapfrog** : $x_{n+1} = x_n + v_{n+1/2}\Delta t$, donc un pas $-\Delta t$ redonne exactement $\bar{x}_n = x_{n+1} - v_{n+1/2}\Delta t$ :

$$\boxed{\text{Leapfrog : } \bar{x}_n = x_n}$$

On ne peut pas encore conclure sur la réversibilité complète (il faut aussi $\bar{v}_n$, voir Q41).

### Q41
#### Solution
- **Euler** : $\bar{v}_n = v_{n+1} + a(x_{n+1})(-\Delta t) = v_{n+1} + \omega_0^2 x_{n+1}\Delta t = v_n - \omega_0^2 x_n\Delta t + \omega_0^2(x_n + v_n\Delta t)\Delta t$, soit :

$$\boxed{\bar{v}_n = v_n\left(1 + \omega_0^2\Delta t^2\right)}$$

Donc $\bar{v}_n \neq v_n$ : **Euler n'est pas réversible en temps**.

- **Leapfrog** : $\bar{v}_{n-1/2} = v_{n+1/2} + \omega_0^2\Delta t\,\bar{x}_n = v_{n+1/2} + \omega_0^2\Delta t\,x_n = v_{n-1/2}$ (car $v_{n+1/2} = v_{n-1/2} - \omega_0^2\Delta t\,x_n$), soit :

$$\boxed{\bar{v}_n = v_n}$$

**Leapfrog est réversible en temps.**

### Q42
#### Solution
Sur la figure 5 ($\Delta t = 0{,}001$ s, durée 60 s ; courbes en image dans l'extraction texte, échelle des axes lisible : $|e_x|$ jusqu'à $1{,}5\times10^{-3}$ m), on met en évidence que **l'erreur absolue sur $x$ d'Euler croît avec la durée de simulation** (dérive séculaire, jusqu'à l'ordre de $10^{-3}$ m à 60 s sur l'échelle de la figure), **tandis que celle de Leapfrog reste très faible et bornée** (quasi nulle à cette échelle, sans croissance systématique). C'est cohérent avec la dérive d'énergie d'Euler (Q38) et la réversibilité de Leapfrog (Q40–Q41) : à $\Delta t = 0{,}001$ s, Leapfrog est non seulement d'ordre 2 (tableau 2) mais son erreur ne s'accumule pas avec le temps.

### Q43
#### Solution
- **Euler** : schéma simple et explicite, d'**ordre 1**, peu coûteux par pas ; mais **non réversible en temps** et **l'énergie dérive à la hausse à chaque pas** ($E_{n+1} - E_n = \frac{1}{2}k\Delta t^2(\omega_0^2 x_n^2 + v_n^2) > 0$), de sorte que l'erreur globale **s'accumule avec la durée de simulation** (figure 5). Pour une simulation de plusieurs heures, il faudrait un $\Delta t$ prohibitif pour contenir cette dérive : **Euler est inadapté aux longues durées**.
- **Leapfrog** : schéma d'**ordre 2**, **réversible en temps**, dont l'erreur d'énergie reste **bornée** (pas de dérive séculaire) ; il est nettement plus précis à pas égal (tableau 2 : à $\Delta t = 0{,}001$ s, EMA$(E) \approx 3{,}4\times10^{-5}$ J contre $1{,}36$ J pour Euler). Inconvénients : vitesses évaluées aux demi-pas (initialisation de $v_{-1/2}$), mise à jour en deux temps avec les facteurs `fac1`, `fac2`, énergie évaluée à l'indice $i$.
- **Conclusion** : pour une simulation de plusieurs heures, **Leapfrog est le choix adapté**, avec un pas de temps très inférieur à la période propre (par exemple $\Delta t \leq T_0/100 \approx 0{,}04$ s).

## Bilan

- **Partie I (analytique)** : oscillateur libre $m\ddot{x} + kx = 0$, $\omega_0 = \sqrt{k/m}$, $x(t) = R_0\cos(\omega_0 t - \varphi_0)$, $E = kR_0^2/2$ constante ; amorti : $\ddot{x} + 2\zeta\omega_0\dot{x} + \omega_0^2 x = 0$, $\zeta = \gamma/(2\sqrt{km})$, pseudo-pulsation $\omega_d = \omega_0\sqrt{1-\zeta^2}$, décrément logarithmique $\ln(x_1/x_2) \approx 2\pi\zeta$ (Q14), $dE/dt = -\gamma\dot{x}^2$ (Q13) ; identification sur le relevé (Q15) : $k \approx 2{,}71\times10^5$ N/m, $\zeta \approx 0{,}05$, $\gamma \approx 1{,}73\times10^4$ N·s/m ; forcé : $M(r) = 1/\sqrt{(1-r^2)^2 + (2\zeta r)^2}$, résonance à $r = \sqrt{1-2\zeta^2}$ si $\zeta < 1/\sqrt{2}$, $M_{max} = 1/(2\zeta\sqrt{1-\zeta^2})$ ; vagues de 8 s → $r \approx 0{,}5$ : pas de résonance, $M \approx 1{,}33$.
- **Partie II (numérique)** : discrétisation $t = $ `np.linspace(0, tmax, N)` avec `N = int(tmax/dt)+1` ; Euler : $x_{n+1} = x_n + v_n\Delta t$, $v_{n+1} = v_n + a_n\Delta t$ ; Leapfrog : vitesses aux demi-pas, $v_{n+1/2} = \frac{(1-\zeta\omega_0\Delta t)v_{n-1/2} - \omega_0^2\Delta t\,x_n + F_n\Delta t/m}{1+\zeta\omega_0\Delta t}$, $x_{n+1} = x_n + v_{n+1/2}\Delta t$, énergie évaluée à l'indice $i$ ; fonctions `integration(F)`, `force(F0,t,w)`, `force_exc()`, `ema(d,dref[,n])`.
- **Partie III (analyse)** : $\Delta t \ll T_0 \approx 4$ s ; du tableau 2, Euler est d'ordre 1 sur $E$ et Leapfrog d'ordre 2 (EMA $\approx 33{,}5\,\Delta t^2$) ; Euler fait croître $E$ à chaque pas de $\frac{1}{2}k\Delta t^2(\omega_0^2 x_n^2 + v_n^2)$ et n'est pas réversible ($\bar{x}_n = x_n(1+\omega_0^2\Delta t^2)$) ; Leapfrog est réversible et son erreur reste bornée en longue durée → **Leapfrog pour les simulations de plusieurs heures**.
- **Limites** : la courbe de la figure 2 et les courbes de la figure 5 sont des images non OCRisées (les coordonnées des deux points de la figure 2 et le tableau 2 sont en texte et ont été utilisés tels quels) ; les tracés qualitatifs (Q5, Q7, Q11) et la lecture de la figure 5 (Q42) donnent la méthode et la conclusion déductible, sans valeur inventée.
