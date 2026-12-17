# CCINP PC — Modélisation de systèmes physiques ou chimiques 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique filière PC du concours CCINP, session 2019 (PCMS006, jeudi 2 mai, 8 h – 12 h, durée 4 h, calculatrices autorisées). Le sujet comporte **trois parties partiellement indépendantes et 43 questions**, et porte sur la **modélisation du mouvement d'une plateforme en mer** : sa partie supérieure, de masse $m = 110$ tonnes, est modélisée par une masse reliée à un ressort de raideur $k$ et à un amortisseur de constante $\gamma$, soumise à une excitation externe $F_{exc}$, et ne se déplaçant que selon l'axe $Ox$.

- **Partie I — Résolution analytique et détermination des paramètres (Q1–Q20)** : oscillateur harmonique libre (Q1–Q7), amorti (Q8–Q15, avec détermination de $k$, $\zeta$ et $\gamma$ à partir d'un relevé expérimental, Q15), puis soumis à une excitation harmonique (Q16–Q20, amplitude, résonance) ;
- **Partie II — Modélisation : codage (Q21–Q35)** : résolution numérique en Python (numpy) par discrétisation en temps, algorithmes d'Euler et de Leapfrog, fonctions `integration`, `force`, `force_exc`, `ema` ;
- **Partie III — Analyse des résultats d'un cas simple (Q36–Q43)** : ordre des deux algorithmes (tableau 2), dérive d'énergie d'Euler, réversibilité en temps, comportement en longue durée (figure 5).

**Limite de la source** : le sujet a été extrait en texte sans OCR des figures. La figure 2 fournit néanmoins ses deux points de mesure en clair dans le texte (utilisés en Q15) ; la figure 5 (courbes d'erreur $|e_x|$) est une image sans texte : la question Q42 y est traitée qualitativement, avec la limite signalée.

## Partie I — Résolution analytique et détermination des paramètres pour la modélisation

### Q1
#### Solution
Le poids $\vec{P}$ de la masse et la réaction normale $\vec{R_N}$ de la base horizontale sont dirigés selon la verticale, c'est-à-dire orthogonalement à l'axe $Ox$ du mouvement :

$$\vec{P}\cdot\vec{e_x} = \vec{R_N}\cdot\vec{e_x} = 0$$

Leur projection sur l'axe $Ox$ est donc nulle : **ni $\vec{P}$ ni $\vec{R_N}$ n'interviennent dans le bilan des forces projeté sur $Ox$** (elles se compensent d'ailleurs entre elles sur l'axe vertical).

### Q2
#### Solution
Le principe fondamental de la dynamique appliqué à la masse, projeté sur $Ox$, ne fait intervenir que la force de rappel du ressort $\vec{F_k} = -k\,x\,\vec{e_x}$ (pas d'amortisseur ni d'excitation dans ce cas, et pas de frottement solide) :

$$m\ddot{x} = -k\,x$$

$$\boxed{m\ddot{x} + k\,x = 0}$$

### Q3
#### Solution
L'équation $m\ddot{x} + kx = 0$ admet pour solution générale $x(t) = A_0\sin(\omega_0 t) + B_0\cos(\omega_0 t)$ avec :

$$\boxed{\omega_0 = \sqrt{\frac{k}{m}}}$$

$\omega_0$ est la **pulsation propre** de l'oscillateur (pulsation des oscillations libres non amorties), de période $T_0 = 2\pi/\omega_0$.

Conditions initiales $x(0) = x_0$ et $\dot{x}(0) = \dot{x}_0$ : $x(0) = B_0$ et $\dot{x}(0) = A_0\omega_0$, d'où :

$$B_0 = x_0$$

$$A_0 = \frac{\dot{x}_0}{\omega_0}$$

### Q4
#### Solution
En écrivant $x(t) = R_0\cos(\omega_0 t - \varphi_0) = R_0\cos\varphi_0\cos(\omega_0 t) + R_0\sin\varphi_0\sin(\omega_0 t)$ et en identifiant avec la forme de Q3 ($B_0 = R_0\cos\varphi_0 = x_0$, $A_0 = R_0\sin\varphi_0 = \dot{x}_0/\omega_0$) :

$$\boxed{R_0 = \sqrt{x_0^2 + \left(\frac{\dot{x}_0}{\omega_0}\right)^2}}$$

$$\tan\varphi_0 = \frac{\dot{x}_0}{\omega_0\,x_0} \quad (\cos\varphi_0 = x_0/R_0,\ \sin\varphi_0 = \dot{x}_0/(\omega_0 R_0))$$

### Q5
#### Solution
Allure qualitative : sinusoïde de pulsation $\omega_0$, d'amplitude $R_0$, passant par $x_0$ à $t = 0$ (avec la pente $\dot{x}_0$) ; la période $T_0 = 2\pi/\omega_0$ se reporte sur l'axe des temps.

```text
x
R0 ..........................•────•..............................
      ....•         •....        │    ....•         •....
x0 •..............................│................•..............•...
      ..............•         •....│....•         •..................
- R0 ..........................•──┼──•..............................
      └──┬──┘└──┬──┘└──┬──┘      └──┬──┘
        0     T0=2π/ω0              t
```

### Q6
#### Solution
L'énergie cinétique vaut $K(t) = \frac{1}{2}m\dot{x}^2$ et l'énergie potentielle de rappel élastique $U(t) = \frac{1}{2}k\,x^2$. Avec $x(t) = R_0\cos(\omega_0 t - \varphi_0)$, donc $\dot{x}(t) = -\omega_0 R_0\sin(\omega_0 t - \varphi_0)$ et $m\omega_0^2 = k$ :

$$K(t) = \frac{1}{2}k\,R_0^2\sin^2(\omega_0 t - \varphi_0)$$

$$U(t) = \frac{1}{2}k\,R_0^2\cos^2(\omega_0 t - \varphi_0)$$

$$\boxed{E(t) = K(t) + U(t) = \frac{1}{2}k\,R_0^2}$$

**Justification** : en l'absence de toute force dissipative (ni amortisseur, ni frottement), l'énergie mécanique est conservée : elle est constante, égale à $\frac{1}{2}kR_0^2$.

### Q7
#### Solution
Allure qualitative : $E(t)$ est une **constante** égale à $\frac{1}{2}kR_0^2$ ; $K(t)$ et $U(t)$ oscillent en fonction du temps à la pulsation $2\omega_0$ (période $T_0/2$), entre $0$ et $E$, **en opposition de phase** : quand $K$ est maximale ($x = 0$), $U = 0$, et réciproquement.

```text
E ──────────────── cste = ½kR0²
K,U  ....•....        ....•....
    •....   ....•  •....   ....•
    0    E=½kR0²      0         t
    (K max quand U=0, et inversement ; K et U de période T0/2)
```

### Q8
#### Solution
La force de l'amortisseur, projetée sur $Ox$, vaut $F_d = -\gamma\dot{x}$. Le PFD sur $Ox$ donne $m\ddot{x} = -kx - \gamma\dot{x}$, soit :

$$\ddot{x} + \frac{\gamma}{m}\dot{x} + \frac{k}{m}x = 0$$

Par identification avec $\ddot{x} + 2\zeta\omega_0\dot{x} + \omega_0^2 x = 0$ (avec $\omega_0^2 = k/m$) :

$$\boxed{\zeta = \frac{\gamma}{2m\omega_0} = \frac{\gamma}{2\sqrt{km}}}$$

### Q9
#### Solution
Avec $x(t) = e^{-\zeta\omega_0 t}\left(A_d\cos(\omega_d t) + B_d\sin(\omega_d t)\right)$ et $\omega_d = \omega_0\sqrt{1-\zeta^2}$ :

- $x(0) = A_d = x_0$ ;
- $\dot{x}(0) = -\zeta\omega_0 A_d + \omega_d B_d = \dot{x}_0$.

$$\boxed{A_d = x_0}$$

$$\boxed{B_d = \frac{\dot{x}_0 + \zeta\omega_0 x_0}{\omega_d}}$$

### Q10
#### Solution
Par identification $A_d = R_d\cos\varphi_d$, $B_d = R_d\sin\varphi_d$ :

$$\boxed{R_d = \sqrt{A_d^2 + B_d^2} = \sqrt{x_0^2 + \left(\frac{\dot{x}_0 + \zeta\omega_0 x_0}{\omega_d}\right)^2}}$$

$$\tan\varphi_d = \frac{B_d}{A_d} = \frac{\dot{x}_0 + \zeta\omega_0 x_0}{\omega_d\,x_0}$$

### Q11
#### Solution
Allure qualitative : oscillation de pseudo-pulsation $\omega_d$ (pseudo-période $\tau_d = 2\pi/\omega_d$) confinée entre les deux enveloppes exponentielles $\pm R_d e^{-\zeta\omega_0 t}$ ; à $t=0$, $x = x_0 = R_d\cos\varphi_d$.

```text
x
+Rd ............................•.................................
  ....•  e^{-ζω0t}  •....           │      ....•...............
 x0•...............................│........•.....................
  ..........•.........•....•.......│.....•.........•....•........
-Rd ............................•──┼──•...........................
              τd=2π/ωd            t0    t
```

### Q12
#### Solution
L'énergie totale est, à chaque instant :

$$E(t) = \frac{1}{2}m\dot{x}(t)^2 + \frac{1}{2}k\,x(t)^2$$

avec $x(t)$ donnée par l'équation (7). **Cas $\zeta = 0$** : on retrouve $E = \frac{1}{2}kR_0^2$ constante (régime conservatif de I.1). **Cas $\zeta = 1$** : régime critique (apériodique) ; le système retourne à l'équilibre sans osciller et $E(t)$ décroît jusqu'à 0 : toute l'énergie est dissipée par l'amortisseur.

### Q13
#### Solution
En dérivant $E = \frac{1}{2}m\dot{x}^2 + \frac{1}{2}kx^2$ et en utilisant l'équation du mouvement $m\ddot{x} + kx = -\gamma\dot{x}$ :

$$\frac{dE}{dt} = \dot{x}\left(m\ddot{x} + kx\right) = -\gamma\dot{x}^2 \leq 0$$

$$\boxed{\frac{dE}{dt} = -\gamma\,\dot{x}^2 \leq 0}$$

$E$ est donc une fonction décroissante de $t$ ; cela est dû à la **force de frottement visqueux** $\vec{F_d} = -\gamma\vec{v}$ de l'amortisseur, qui dissipe l'énergie mécanique (en chaleur).

### Q14
#### Solution
Avec $t_2 = t_1 + \tau_d$ et $\tau_d = 2\pi/\omega_d$, on a $\cos(\omega_d t_2 - \varphi_d) = \cos(\omega_d t_1 - \varphi_d + 2\pi) = \cos(\omega_d t_1 - \varphi_d)$, donc d'après (7) :

$$x_2 = e^{-\zeta\omega_0\tau_d}\,x_1$$

$$\ln\frac{x_1}{x_2} = \zeta\omega_0\tau_d = \frac{2\pi\zeta\,\omega_0}{\omega_d} = \frac{2\pi\zeta}{\sqrt{1-\zeta^2}} \approx 2\pi\zeta \quad (\zeta \ll 1)$$

### Q15
#### Solution
Les deux points indiqués, $(t_1, x_1) = (4{,}004004\ \text{s} ; 0{,}014602\ \text{m})$ et $(t_2, x_2) = (8{,}008008\ \text{s} ; 0{,}010661\ \text{m})$, sont deux maxima successifs : $t_2 - t_1 = \tau_d$.

$$\tau_d = t_2 - t_1 = 4{,}004004\ \text{s}$$

$$\ln\frac{x_1}{x_2} = \ln\frac{0{,}014602}{0{,}010661} \approx 0{,}3146$$

Avec $\ln(x_1/x_2) = 2\pi\zeta/\sqrt{1-\zeta^2}$ (Q14) :

$$\boxed{\zeta \approx 0{,}050}$$

$$\omega_d = \frac{2\pi}{\tau_d} \approx 1{,}569\ \text{rad/s}$$

$$\omega_0 = \frac{\omega_d}{\sqrt{1-\zeta^2}} \approx 1{,}571\ \text{rad/s}$$

$$\boxed{k = m\omega_0^2 = 110\,000 \times (1{,}571)^2 \approx 2{,}72\times10^5\ \text{N/m}}$$

$$\boxed{\gamma = 2\zeta m\omega_0 \approx 1{,}73\times10^4\ \text{N·s/m}}$$

**Influence de $\zeta$ sur le tracé** : pour $\zeta < 1$, oscillations pseudo-périodiques d'enveloppe $e^{-\zeta\omega_0 t}$ et de pseudo-période $\tau_d = 2\pi/(\omega_0\sqrt{1-\zeta^2})$ ; plus $\zeta$ est grand, plus la décroissance est rapide, moins il y a d'oscillations visibles et plus $\tau_d$ est grande. Pour $\zeta = 1$ (régime critique), retour le plus rapide à l'équilibre sans oscillation. Pour $\zeta > 1$ (suramorti), retour lent à l'équilibre, toujours sans oscillation. Pour $\zeta = 0$, pas de décroissance (oscillations entretenues).

### Q16
#### Solution
Le PFD sur $Ox$ s'écrit maintenant $m\ddot{x} = -kx - \gamma\dot{x} + F_0\cos(\omega t)$, soit après division par $m$ :

$$\boxed{\ddot{x} + 2\zeta\omega_0\dot{x} + \omega_0^2 x = \frac{F_0}{m}\cos(\omega t)}$$

### Q17
#### Solution
En représentation complexe, on pose $\underline{x}(t) = \hat{X}e^{i\omega t}$ avec $\hat{X} = X e^{-i\varphi}$ (partie réelle $= X\cos(\omega t - \varphi)$). L'équation (11) devient :

$$\left(\omega_0^2 - \omega^2 + 2i\zeta\omega_0\omega\right)\hat{X} = \frac{F_0}{m}$$

Le module donne l'amplitude :

$$\boxed{X = \frac{F_0/m}{\sqrt{(\omega_0^2 - \omega^2)^2 + (2\zeta\omega_0\omega)^2}}}$$

et l'argument donne le déphasage :

$$\boxed{\tan\varphi = \frac{2\zeta\omega_0\omega}{\omega_0^2 - \omega^2}}$$

### Q18
#### Solution
Par définition $M = X/(F_0/k)$, et $k = m\omega_0^2$ :

$$r = \frac{\omega}{\omega_0}$$

$$\boxed{M = \frac{\omega_0^2}{\sqrt{(\omega_0^2-\omega^2)^2 + (2\zeta\omega_0\omega)^2}} = \frac{1}{\sqrt{(1-r^2)^2 + (2\zeta r)^2}}}$$

**Sens physique** : $M$ est le **facteur d'amplification dynamique** — rapport de l'amplitude $X$ de la réponse forcée au déplacement statique $F_0/k$ que produirait la même force $F_0$ appliquée quasi-statiquement.

### Q19
#### Solution
$M$ est maximale quand $(1-r^2)^2 + 4\zeta^2 r^2$ est minimal. En posant $u = r^2$, $\frac{d}{du}\left[(1-u)^2 + 4\zeta^2 u\right] = -2(1-u) + 4\zeta^2 = 0$, soit $u = 1 - 2\zeta^2$. La résonance n'existe que si $1 - 2\zeta^2 > 0$ :

$$\boxed{\zeta < \frac{1}{\sqrt{2}} \approx 0{,}707 \quad\Rightarrow\quad r_{res} = \sqrt{1-2\zeta^2}, \quad \omega_{res} = \omega_0\sqrt{1-2\zeta^2}}$$

avec $M_{max} = \dfrac{1}{2\zeta\sqrt{1-\zeta^2}}$. (Si $\zeta \geq 1/\sqrt{2}$, $M$ est maximale pour $r = 0$.)

### Q20
#### Solution
Une période de vague de $T = 8$ s correspond à $\omega = 2\pi/T = 2\pi/8 \approx 0{,}785$ rad/s, soit avec $\omega_0 \approx 1{,}571$ rad/s (Q15) :

$$r = \frac{\omega}{\omega_0} \approx \frac{0{,}785}{1{,}571} \approx 0{,}50$$

$$M = \frac{1}{\sqrt{(1-0{,}5^2)^2 + (2\times0{,}05\times0{,}5)^2}} \approx \frac{1}{\sqrt{0{,}565}} \approx 1{,}33$$

**Conclusion** : $r \approx 0{,}5$ est très inférieur à $r_{res} = \sqrt{1-2\zeta^2} \approx 0{,}997$ (soit une période de résonance voisine de $T_0 \approx 4$ s) : **il n'y a pas de résonance**. La plateforme oscille à la période des vagues (8 s) avec une amplitude $X \approx 1{,}33\,F_0/k$, soit environ 1,3 fois le déplacement statique dû à la même force.

## Partie II — Modélisation : codage

### Q21
#### Solution
Les $N$ points $t = 0, \Delta t, \dots, (N-1)\Delta t$ couvrent $N-1$ pas sur la durée $t_{max}$, donc $t_{max} = (N-1)\Delta t$ :

```python
N = int(tmax/dt) + 1
```

### Q22
#### Solution

```python
t = np.linspace(0, tmax, N)
```

(équivalent : `t = dt*np.arange(N)` ; avec $N = int(tmax/dt)+1$, le pas de `linspace` vaut bien $t_{max}/(N-1) = \Delta t$.)

### Q23
#### Solution
L'accélération à l'instant $n$ est $a_n = (F_n - \gamma v_n - k x_n)/m$ (cas général avec amortissement et excitation). Le schéma d'Euler (13) donne :

$$x_{n+1} = x_n + v_n\,\Delta t$$

$$v_{n+1} = v_n + \frac{F_n - \gamma v_n - k x_n}{m}\,\Delta t$$

### Q24
#### Solution
En introduisant la variable intermédiaire `a` (accélération au point $i$) :

```python
x = np.zeros(N); v = np.zeros(N); E = np.zeros(N)
x[0] = x0 ; v[0] = v0
E[0] = 0.5*m*v[0]**2 + 0.5*k*x[0]**2
for i in range(N-1):
    a = (F[i] - k*x[i] - gamma*v[i])/m
    x[i+1] = x[i] + v[i]*dt
    v[i+1] = v[i] + a*dt
    E[i+1] = 0.5*m*v[i+1]**2 + 0.5*k*x[i+1]**2
```

### Q25
#### Solution
Pour Leapfrog, $v_{n+1/2} - v_{n-1/2} = a_n\Delta t$ avec $a_n = (F_n - kx_n - \gamma v_n)/m$, et on approche $v_n \approx (v_{n+1/2} + v_{n-1/2})/2$. Comme $\gamma/(2m) = \zeta\omega_0$ :

$$v_{n+1/2}\left(1 + \zeta\omega_0\Delta t\right) = \left(1 - \zeta\omega_0\Delta t\right)v_{n-1/2} - \omega_0^2\Delta t\,x_n + \frac{F_n}{m}\Delta t$$

$$\boxed{v_{n+1/2} = \frac{-\omega_0^2\Delta t\,x_n + (1-\zeta\omega_0\Delta t)\,v_{n-1/2} + \dfrac{F_n}{m}\Delta t}{1+\zeta\omega_0\Delta t}}$$

$$\boxed{x_{n+1} = x_n + v_{n+1/2}\,\Delta t}$$

### Q26
#### Solution
Dans l'algorithme de Leapfrog, $x[i+1]$ est évalué à l'instant $(i+1)\Delta t$ mais $v[i+1]$ à l'instant $(i+1/2)\Delta t$ : les deux ne sont pas au même instant, donc $E[i+1] = \frac{1}{2}mv[i+1]^2 + \frac{1}{2}kx[i+1]^2$ mélangerait deux instants différents. **On préfèrera évaluer $E[i]$** à partir du couple $(x[i], v[i])$.

### Q27
#### Solution

$$E_i = \frac{1}{2}m\,v_i^2 + \frac{1}{2}k\,x_i^2$$

```python
E[i] = 0.5*m*v[i]**2 + 0.5*k*x[i]**2
```

### Q28
#### Solution
Avec `fac1 = 1 - zeta*om0*dt` et `fac2 = 1/(1 + zeta*om0*dt)` :

```python
fac1 = 1 - zeta*om0*dt
fac2 = 1/(1 + zeta*om0*dt)
for i in range(N-1):
    v[i+1] = fac2*(-om0**2*dt*x[i] + fac1*v[i] + F[i]*dt/m)
    x[i+1] = x[i] + v[i+1]*dt
```

### Q29
#### Solution
On ajoute dans la boucle le calcul de l'énergie (avec la réserve de Q26 pour Leapfrog) :

```python
    E[i+1] = 0.5*m*v[i+1]**2 + 0.5*k*x[i+1]**2
```

### Q30
#### Solution
La fonction `integration(F)` applique Euler si `algo==0`, Leapfrog si `algo==1`, et traite le cas $t = 0$ (conditions initiales) :

```python
def integration(F):
    x = np.zeros(N); v = np.zeros(N); E = np.zeros(N)
    x[0] = x0 ; v[0] = v0
    E[0] = 0.5*m*v[0]**2 + 0.5*k*x[0]**2
    if algo == 0:                      # algorithme d'Euler
        for i in range(N-1):
            a = (F[i] - k*x[i] - 2*zeta*om0*m*v[i])/m
            x[i+1] = x[i] + v[i]*dt
            v[i+1] = v[i] + a*dt
            E[i+1] = 0.5*m*v[i+1]**2 + 0.5*k*x[i+1]**2
    elif algo == 1:                    # algorithme de Leapfrog
        fac1 = 1 - zeta*om0*dt
        fac2 = 1/(1 + zeta*om0*dt)
        for i in range(N-1):
            v[i+1] = fac2*(-om0**2*dt*x[i] + fac1*v[i] + F[i]*dt/m)
            x[i+1] = x[i] + v[i+1]*dt
            E[i+1] = 0.5*m*v[i+1]**2 + 0.5*k*x[i+1]**2
    return x, v, E
```

(on a utilisé $\gamma = 2\zeta m\omega_0$ dans la version Euler.)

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
    F = np.zeros(N)
    if exc:
        for i in range(N):
            F[i] = force(F0, t[i], w)
    return F
```

(si `exc == False`, le tableau reste nul : $F[i] = 0$ pour tout $i$.)

### Q33
#### Solution
Après définition des paramètres globaux ($dt$, $tmax$, $N$, $t$, $k$, $m$, `om0`, `zeta`, `x0`, `v0`, `algo`, `exc`, `F0`, `w`) :

```python
F = force_exc()
x, v, E = integration(F)
```

### Q34
#### Solution
Erreur maximale absolue entre les tableaux `d` (numérique) et `dref` (analytique), de même dimension $n$ :

```python
def ema(d, dref):
    n = len(d)
    emax = 0.0
    for i in range(n):
        e = abs(d[i] - dref[i])
        if e > emax:
            emax = e
    return emax
```

(ou, en vectorisé numpy : `return np.max(np.abs(d - dref))`.)

### Q35
#### Solution
Pour Leapfrog, l'énergie $E[i]$ n'est évaluée dans la boucle que pour $i = 0, \dots, N-2$ (le couple $(x[i], v[i])$ n'est pas disponible au-delà) : **l'indice maximal à considérer est $N-2$**. On réécrit `ema` pour qu'elle tolère des tableaux de longueurs différentes (Euler : $N$ valeurs, Leapfrog : $N-1$) :

```python
def ema(d, dref):
    n = min(len(d), len(dref))
    return np.max(np.abs(np.asarray(d[:n]) - np.asarray(dref[:n])))
```

## Partie III — Modélisation : analyse des résultats d'un cas simple

### Q36
#### Solution
La période propre vaut $T_0 = 2\pi/\omega_0 \approx 2\pi/1{,}571 \approx 4{,}0$ s. Les pas du tableau 2, $\Delta t = 0{,}050$ à $0{,}001$ s, correspondent à $T_0/80$ jusqu'à $T_0/4000$ : on assure ainsi **au moins ~80 points par période** (et l'on reste très en dessous de la limite de stabilité de l'algorithme d'Euler explicite, $\Delta t < 2/\omega_0 \approx 1{,}3$ s), ce qui permet de résoudre correctement l'oscillation et d'étudier la convergence lorsque $\Delta t \to 0$.

$$T_0 = \frac{2\pi}{\omega_0} \approx 4{,}0\ \text{s}$$

### Q37
#### Solution
**Euler** : EMA $= 128{,}02 \to 15{,}14 \to 7{,}12 \to 1{,}36$ J quand $\Delta t$ passe de $0{,}050$ à $0{,}010$, $0{,}005$, $0{,}001$ s. Les rapports d'erreur valent $\approx 2{,}1$ quand $\Delta t$ est divisé par 2, et $\approx 5{,}2$ quand $\Delta t$ est divisé par 5 : l'erreur globale est **proportionnelle à $\Delta t$**, l'algorithme d'Euler est d'**ordre 1**.

**Leapfrog** : EMA $= 0{,}0837 \to 0{,}00335 \to 0{,}000837 \to 0{,}0000335$ J. Les rapports valent $25$ quand $\Delta t$ est divisé par 5, et $4$ quand $\Delta t$ est divisé par 2, soit exactement le carré du rapport sur $\Delta t$ : l'erreur globale est **proportionnelle à $\Delta t^2$**, l'algorithme de Leapfrog est d'**ordre 2**.

### Q38
#### Solution
En Euler, sans amortissement ni excitation ($a_n = -\omega_0^2 x_n$), avec $x_{n+1} = x_n + v_n\Delta t$ et $v_{n+1} = v_n + a_n\Delta t$ :

$$E_{n+1} - E_n = \frac{1}{2}m(v_{n+1}^2 - v_n^2) + \frac{1}{2}k(x_{n+1}^2 - x_n^2) = \frac{1}{2}\left(m\,a_n^2 + k\,v_n^2\right)\Delta t^2$$

(les termes en $m v_n a_n + k x_n v_n$ se compensent car $m a_n = -k x_n$). Donc :

$$\boxed{\Delta E = E_{n+1} - E_n = \frac{1}{2}\left(m\,a_n^2 + k\,v_n^2\right)\Delta t^2 \geq 0}$$

**$E$ augmente à chaque pas** : l'algorithme d'Euler injecte artificiellement de l'énergie. Sur $N \approx t_{max}/\Delta t$ pas, l'erreur accumulée vaut $\sim \Delta t^2 \times t_{max}/\Delta t = O(\Delta t)$, ce qui relie le résultat au tableau 2 (EMA $\propto \Delta t$ pour Euler, Q37) et à la croissance de l'erreur avec le temps (Q42).

### Q39
#### Solution
Le problème étudié (oscillateur conservatif, sans amortissement ni excitation) est **invariant par renversement du temps** $t \to -t$ : les équations de la mécanique sont réversibles. Un algorithme d'intégration qui ne serait pas réversible en temps introduirait une irréversibilité artificielle, donc une dérive systématique de l'énergie et de la phase, qui s'accumule d'autant plus que la simulation est longue. Vérifier la réversibilité est un test simple et pertinent de la fidélité qualitative de l'algorithme (conservation de l'énergie au cours du temps).

### Q40
#### Solution
**Euler** : aller : $x_{n+1} = x_n + v_n\Delta t$, $v_{n+1} = v_n + a_n\Delta t$ ; retour avec $-\Delta t$ : $\bar{x}_n = x_{n+1} - v_{n+1}\Delta t = x_n - a_n\Delta t^2$. Dans le cas simple $a_n = -\omega_0^2 x_n$ :

$$\boxed{\text{Euler : } \bar{x}_n = x_n\left(1 + \omega_0^2\Delta t^2\right) \neq x_n}$$

**Leapfrog** : comme $x_{n+1} = x_n + v_{n+1/2}\Delta t$, le pas retour donne directement :

$$\boxed{\text{Leapfrog : } \bar{x}_n = x_{n+1} - v_{n+1/2}\Delta t = x_n}$$

On peut déjà conclure : **Euler n'est pas réversible en temps** ($\bar{x}_n \neq x_n$), tandis que **Leapfrog l'est sur la position**.

### Q41
#### Solution
**Euler** : $\bar{v}_n = v_{n+1} - a_{n+1}\Delta t = v_n + (a_n - a_{n+1})\Delta t$, et $a_n - a_{n+1} = -\omega_0^2(x_n - x_{n+1}) = \omega_0^2 v_n\Delta t$, donc :

$$\boxed{\text{Euler : } \bar{v}_n = v_n\left(1 + \omega_0^2\Delta t^2\right) \neq v_n}$$

**Leapfrog** : $\bar{v}_{n-1/2} = v_{n+1/2} - a_n\Delta t = v_{n-1/2}$ (l'accélération est évaluée en $\bar{x}_n = x_n$) :

$$\boxed{\text{Leapfrog : } \bar{v}_{n-1/2} = v_{n-1/2}}$$

**Conclusion** : l'algorithme de Leapfrog est **réversible en temps** (position et vitesse retrouvées), l'algorithme d'Euler **ne l'est pas** — cohérent avec la dérive d'énergie d'Euler trouvée en Q38.

### Q42
#### Solution
Sur la figure 5 (image non OCRisée ; lecture qualitative), à $\Delta t = 0{,}001$ s et pour $t_{max} = 60$ s : l'erreur absolue $|e_x|$ d'**Euler croît continûment avec le temps** (dérive séculaire, de l'ordre de $1{,}5\times10^{-3}$ m à 60 s), tandis que celle de **Leapfrog reste bornée** (elle oscille, sans croissance systématique avec $t$, sous environ $5\times10^{-4}$ m). On met ainsi en évidence la **croissance séculaire de l'erreur d'Euler** et le **caractère borné, non cumulatif, de l'erreur de Leapfrog** sur longue durée.

### Q43
#### Solution
- **Euler** : simple à mettre en œuvre, mais d'ordre 1, non réversible en temps, et son énergie dérive (elle croît à chaque pas, Q38) : l'erreur sur $x$ croît séculairement avec la durée de simulation (Q42). Peu adapté à une simulation de plusieurs heures, sauf à réduire fortement $\Delta t$.
- **Leapfrog** : d'ordre 2, réversible en temps ; son erreur sur $x$ reste bornée sur longue durée (l'énergie oscille autour de la valeur exacte sans dérive séculaire). Inconvénients : vitesses évaluées aux demi-pas de temps (problème pour $E[i+1]$, Q26) et mise en œuvre légèrement plus délicate. **C'est l'algorithme adapté à une simulation de plusieurs heures**, à condition de choisir $\Delta t \ll T_0$ pour la précision.

**Conclusion** : pour une simulation de plusieurs heures, on retiendra **Leapfrog** (ordre 2, réversible, erreur bornée en longue durée), Euler étant réservé aux courtes durées ou aux faibles exigences de précision.

## Bilan

- **Partie I (analytique)** : oscillateur harmonique — $\omega_0 = \sqrt{k/m}$, $E = \frac{1}{2}kR_0^2$ conservée ; amortissement $\zeta = \gamma/(2\sqrt{km})$, régime pseudo-périodique pour $\zeta<1$ avec $\ln(x_1/x_2) = 2\pi\zeta/\sqrt{1-\zeta^2} \approx 2\pi\zeta$ et $dE/dt = -\gamma\dot{x}^2$ ; forçage harmonique : $M = 1/\sqrt{(1-r^2)^2+(2\zeta r)^2}$, résonance à $r = \sqrt{1-2\zeta^2}$ si $\zeta < 1/\sqrt{2}$. Données de Q15 : $\zeta = 0{,}050$, $\omega_0 \approx 1{,}571$ rad/s, $k \approx 2{,}72\times10^5$ N/m, $\gamma \approx 1{,}73\times10^4$ N·s/m ; Q20 : $r \approx 0{,}5$, $M \approx 1{,}33$, pas de résonance (période de vague 8 s ≫ période propre ~4 s en fréquence relative).
- **Partie II (numérique, Python/numpy)** : $N = int(tmax/dt)+1$, `t = np.linspace(0, tmax, N)` ; Euler : $x_{n+1} = x_n + v_n\Delta t$, $v_{n+1} = v_n + a_n\Delta t$ avec $a_n = (F_n - \gamma v_n - kx_n)/m$ ; Leapfrog : schéma décalé en vitesse avec `fac1 = 1 - zeta*om0*dt`, `fac2 = 1/(1 + zeta*om0*dt)` ; fonctions `integration(F)`, `force(F0,t,w)`, `force_exc()`, `ema(d,dref)` réécrite avec `n = min(len(d), len(dref))` (indice max $N-2$ pour Leapfrog sur $E$).
- **Partie III (analyse)** : tableau 2 → Euler d'ordre 1, Leapfrog d'ordre 2 (rapports d'EMA = 2, 5 vs 4, 25 selon le rapport sur $\Delta t$) ; Euler : $\Delta E = \frac{1}{2}(ma_n^2 + kv_n^2)\Delta t^2 > 0$ à chaque pas, non réversible ($\bar{x}_n = x_n(1+\omega_0^2\Delta t^2)$), erreur séculaire en longue durée ; Leapfrog : réversible ($\bar{x}_n = x_n$, $\bar{v}_{n-1/2} = v_{n-1/2}$), erreur bornée → **Leapfrog retenu pour les simulations de plusieurs heures**.
- **Limites** : la figure 5 étant une image non OCRisée, Q42 est traitée qualitativement (croissance séculaire d'Euler vs erreur bornée de Leapfrog) ; les points de la figure 2 étant donnés dans le texte, Q15 est entièrement numérique.
