# CCINP TPC — Modélisation de systèmes physiques ou chimiques 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique de la filière TPC (TPCMO06), session 2015 : **durée 4 h, calculatrices interdites**. Le candidat annonce en début de copie le langage choisi — **Python** (avec `numpy` et `matplotlib.pyplot`) ou **Scilab** — et traite toutes les questions dans ce langage ; ce corrigé est rédigé en **Python**.

**Thème** : simulation numérique du transfert thermique en régime transitoire dans le mur d'une maison. La température intérieure est constante, $T_{int} = 20\ ^\circ\mathrm{C}$ ; pour $t < 0$ la température extérieure vaut $T_{ext1} = 30\ ^\circ\mathrm{C}$ ; à $t = 0$ elle chute brusquement à $T_{ext2} = -30\ ^\circ\mathrm{C}$ et la conserve pour $t > 0$. On étudie le profil de température $T(x,t)$ dans l'épaisseur du mur.

**Données** : épaisseur $e = 40\ \mathrm{cm} = 0{,}40\ \mathrm{m}$ ; conductivité thermique $\lambda = 1{,}67\ \mathrm{W}\cdot\mathrm{m}^{-1}\cdot\mathrm{K}^{-1}$ ; capacité thermique massique $C_p = 1\,200\ \mathrm{J}\cdot\mathrm{kg}^{-1}\cdot\mathrm{K}^{-1}$ ; masse volumique $\rho = 2\,350\ \mathrm{kg}\cdot\mathrm{m}^{-3}$. Pour la partie numérique : $N = 60$ points à l'intérieur du mur, pas de temps $\Delta t = 2{,}7\ \mathrm{s}$, nombre maximal d'itérations $\mathit{ItMax} = 2000$, seuil d'arrêt $10^{-15}$.

**Découpage** — deux parties indépendantes, **46 questions** :

- **Partie I — Étude préliminaire** (Q1–Q6) : réduction à un problème unidimensionnel, équation de la chaleur, conditions aux limites, profils en régime permanent ;
- **Partie II — Résolution numérique** (Q7–Q46) : diffusivité et condition initiale (Q7–Q8), discrétisation et développements limités (Q9–Q19), schéma explicite programmé (Q20–Q27), schéma implicite et algorithme de Thomas (Q28–Q38), programme principal et tracé des résultats (Q39–Q46).

**Limite de la source** : les figures 1 et 2 de l'énoncé (schéma du mur, discrétisation spatiale) sont des images sans texte dans l'extraction ; elles sont décrites en texte dans ce corrigé et aucune valeur n'y est lue. Les unités, partiellement lisibles dans l'extraction, sont interprétées comme indiqué ci-dessus et signalées dans la revue.

## Partie I — Étude préliminaire

### Q1 — I.A.1
#### Solution

On peut supposer $T$ indépendante de $y$ et $z$ si le mur est **très étendu dans les directions $y$ et $z$** devant son épaisseur $e$ : les effets de bord sont alors négligeables, et comme les conditions aux limites et les propriétés du matériau sont uniformes selon $y$ et $z$, le problème est **invariant par translation selon $y$ et $z$**, d'où $T(x,y,z,t) = T(x,t)$.

### Q2 — I.A.2
#### Solution

Bilan d'énergie (premier principe) sur une tranche de mur comprise entre $x$ et $x+\mathrm{d}x$, de section $S$, en l'absence de source, avec la loi de Fourier $\varphi = -\lambda\,\partial T/\partial x$ :

$$
\rho\, S\, \mathrm{d}x\, C_p\, \frac{\partial T}{\partial t} = \varphi(x,t)\,S - \varphi(x+\mathrm{d}x,t)\,S
$$

d'où l'équation générale du transport de chaleur dans un solide sans source :

$$
\rho\, C_p\, \frac{\partial T}{\partial t} = \lambda\left(\frac{\partial^2 T}{\partial x^2} + \frac{\partial^2 T}{\partial y^2} + \frac{\partial^2 T}{\partial z^2}\right)
$$

Sous l'hypothèse de la question I.A.1, les dérivées selon $y$ et $z$ disparaissent :

$$
\boxed{\rho\, C_p\, \frac{\partial T}{\partial t} = \lambda\, \frac{\partial^2 T}{\partial x^2}}
$$

soit $\frac{\partial T}{\partial t} = \alpha\, \frac{\partial^2 T}{\partial x^2}$ avec $\alpha = \frac{\lambda}{\rho C_p}$ (diffusivité thermique, en $\mathrm{m^2\cdot s^{-1}}$).

### Q3 — I.B.1
#### Solution

(i) Température imposée aux limites (conditions de Dirichlet) :

$$
T(0,t) = T_{int} \quad \text{et} \quad T(e,t) = T_{ext}
$$

(ii) Paroi extérieure isolée : le flux thermique qui la traverse est nul. Avec la loi de Fourier $\varphi = -\lambda\, \partial T/\partial x$ :

$$
\boxed{\left.\frac{\partial T}{\partial x}\right|_{x=e} = 0}
$$

(condition de Neumann).

### Q4 — I.C.1
#### Solution

En régime permanent, $\partial T/\partial t = 0$, donc $\frac{\partial^2 T}{\partial x^2} = 0$ : le profil est **affine**, $T(x) = A x + B$.

- À un instant $t_1 < 0$ : $T(0) = T_{int}$ et $T(e) = T_{ext1}$, donc

$$
\boxed{T(x) = T_{int} + (T_{ext1} - T_{int})\,\frac{x}{e} = 20 + 25\,x \quad (^{\circ}\mathrm{C},\ x\ \text{en m})}
$$

- À un instant $t_2 > 0$, très longtemps après la variation :

$$
\boxed{T(x) = T_{int} + (T_{ext2} - T_{int})\,\frac{x}{e} = 20 - 125\,x \quad (^{\circ}\mathrm{C},\ x\ \text{en m})}
$$

### Q5 — I.C.2
#### Solution

Les deux profils permanents sont des **droites** : à $t_1 < 0$, droite croissante de $20\ ^\circ\mathrm{C}$ en $x=0$ à $30\ ^\circ\mathrm{C}$ en $x=e$ ; à $t_2 > 0$, droite décroissante de $20\ ^\circ\mathrm{C}$ à $-30\ ^\circ\mathrm{C}$.

```
T (°C)
 30 ┤                           ●────── t₁ < 0 : T(x) = 20 + 25x
 20 ┤ ●                        ╱
    │   ╲                    ╱
  0 ┤     ╲                ╱
-30 ┤       ●────────────●─────────── t₂ > 0 : T(x) = 20 − 125x
    └───────┬───────────────────┬──────→ x (m)
            0                   e = 0,40
```

### Q6 — I.C.3
#### Solution

Aux instants intermédiaires ($0 < t < t_2$), les températures aux bords restent fixées ($20\ ^\circ\mathrm{C}$ en $x=0$, $-30\ ^\circ\mathrm{C}$ en $x=e$). Juste après $t=0$, le profil reste proche de l'ancien profil permanent à l'intérieur du mur et chute dans une **couche limite** d'épaisseur caractéristique $\sqrt{\alpha t}$ au voisinage de $x=e$ ; quand $t$ augmente, cette couche s'épaissit, et le profil — toujours décroissant de $x=0$ à $x=e$ — se redresse progressivement jusqu'à devenir la droite du régime permanent $t_2$.

```
T (°C)
 30 ┤· · · · · · · · · · · · · · · ·    profil à t = 0 (ancien permanent)
 20 ┤ ●
    │   ╲ ╲
  0 ┤     ╲   ╲   profils intermédiaires t > 0
    │      ╲    ╲  (couche limite ~ √(αt) près de x = e,
-30 ┤───────●─────●──────────────────  profil de plus en plus proche
    └───────┬───────────────────┬──────→ x (m)    de la droite finale)
            0                   e
```

## Partie II — Résolution numérique

**II.A — Équation à résoudre.** On résout $\frac{\partial T}{\partial t} = \alpha\, \frac{\partial^2 T}{\partial x^2}$ (équation (1)) avec $T(0,t) = T_{int}$ et $T(e,t) = T_{ext2}$ pour $t > 0$, et $T(x,0) = a x + b$ sur $[0,e]$.

### Q7 — II.A.1
#### Solution

Par identification avec l'équation de la question I.A.2 :

$$
\boxed{\alpha = \frac{\lambda}{\rho\, C_p} = \frac{1{,}67}{2\,350 \times 1\,200} \approx 5{,}92\times 10^{-7}\ \mathrm{m^2\cdot s^{-1}}}
$$

### Q8 — II.A.2
#### Solution

$T(x,0) = a x + b$ avec $T(0,0) = T_{int}$ et $T(e,0) = T_{ext1}$ (le profil initial est l'ancien régime permanent, établi pour $t<0$) :

$$
\boxed{a = \frac{T_{ext1} - T_{int}}{e} = \frac{30-20}{0{,}40} = 25\ ^\circ\mathrm{C}\cdot\mathrm{m}^{-1}, \qquad b = T_{int} = 20\ ^\circ\mathrm{C}}
$$

**II.B — Méthode des différences finies.**

### Q9 — II.B.1.a
#### Solution

Les $N+2$ points $x_0 = 0 \le x_1 \le \cdots \le x_N \le x_{N+1} = e$ sont régulièrement espacés :

$$
\boxed{\Delta x = \frac{e}{N+1}}
$$

### Q10 — II.B.1.b
#### Solution

$$
\boxed{x_i = i\,\Delta x \qquad (i = 0, 1, \dots, N+1)}
$$

avec $x_0 = 0$ et $x_{N+1} = e$. Le temps est discrétisé en $t_k = k\,\Delta t$.

### Q11 — II.B.2.a
#### Solution

Par unicité du développement limité de $x \mapsto T(x,t)$ au voisinage de $x$, à l'ordre 3 :

$$
T(x+\Delta x, t) = T(x,t) + \Delta x\,\frac{\partial T}{\partial x} + \frac{\Delta x^2}{2}\,\frac{\partial^2 T}{\partial x^2} + \frac{\Delta x^3}{6}\,\frac{\partial^3 T}{\partial x^3} + O(\Delta x^4)
$$

$$
T(x-\Delta x, t) = T(x,t) - \Delta x\,\frac{\partial T}{\partial x} + \frac{\Delta x^2}{2}\,\frac{\partial^2 T}{\partial x^2} - \frac{\Delta x^3}{6}\,\frac{\partial^3 T}{\partial x^3} + O(\Delta x^4)
$$

(toutes les dérivées étant évaluées en $(x,t)$).

### Q12 — II.B.2.b
#### Solution

En sommant les deux développements, les termes impairs disparaissent :

$$
\boxed{\frac{\partial^2 T}{\partial x^2}(x,t) = \frac{T(x+\Delta x,t) - 2\,T(x,t) + T(x-\Delta x,t)}{\Delta x^2} + O(\Delta x^2)}
$$

(l'erreur est même $O(\Delta x^2)$, a fortiori $O(\Delta x)$).

### Q13 — II.B.2.c
#### Solution

Au point $(x_i, t_k)$, avec $T_i^k = T(x_i,t_k)$, $T_{i+1}^k = T(x_i+\Delta x, t_k)$ et $T_{i-1}^k = T(x_i-\Delta x, t_k)$ :

$$
\boxed{\left.\frac{\partial^2 T}{\partial x^2}\right|_{(x_i,t_k)} \approx \frac{T_{i+1}^k - 2\,T_i^k + T_{i-1}^k}{\Delta x^2}}
$$

### Q14 — II.B.2.d
#### Solution

Développement limité de $t \mapsto T(x,t)$ au voisinage de $t$, à l'ordre 1 :

$$
T(x, t+\Delta t) = T(x,t) + \Delta t\,\frac{\partial T}{\partial t} + O(\Delta t^2)
$$

### Q15 — II.B.2.e
#### Solution

On en isole la dérivée temporelle :

$$
\boxed{\frac{\partial T}{\partial t}(x,t) = \frac{T(x,t+\Delta t) - T(x,t)}{\Delta t} + O(\Delta t)}
$$

### Q16 — II.B.2.f
#### Solution

Au point $(x_i, t_k)$, avec $T_i^{k+1} = T(x_i, t_k + \Delta t)$ :

$$
\boxed{\left.\frac{\partial T}{\partial t}\right|_{(x_i,t_k)} \approx \frac{T_i^{k+1} - T_i^k}{\Delta t}}
$$

### Q17 — II.B.2.g
#### Solution

L'équation (1) écrite en $(x_i, t_k)$, avec les approximations des questions II.B.2.c et II.B.2.f :

$$
\alpha\,\frac{T_{i+1}^k - 2\,T_i^k + T_{i-1}^k}{\Delta x^2} = \frac{T_i^{k+1} - T_i^k}{\Delta t}
$$

### Q18 — II.B.2.h
#### Solution

En isolant $T_i^{k+1}$ :

$$
\boxed{T_i^{k+1} = r\,T_{i-1}^k + (1-2r)\,T_i^k + r\,T_{i+1}^k}
$$

$$
\boxed{r = \frac{\alpha\,\Delta t}{\Delta x^2}}
$$

### Q19 — II.B.2.i
#### Solution

**Non** : la formule (2) n'est valable que pour les points intérieurs, $1 \le i \le N$ (elle fait intervenir $T_{i-1}^k$ et $T_{i+1}^k$). Aux bords, pour tout $k$ :

$$
T_0^k = T_{int} \quad \text{et} \quad T_{N+1}^k = T_{ext2}\ \ (k \ge 1)
$$

(à $k=0$ précisément, la condition initiale donne $T(e,0) = T_{ext1}$ ; la condition au bord $T(e,t) = T_{ext2}$ vaut pour $t > 0$.)

### Q20 — II.B.2.j.(i)
#### Solution

En Python, avec `T0`, `N`, `Tint`, `Text2` définis comme variables globales (dans le programme principal) et lus par la fonction :

```python
def schema_explicite(dx, dt, alpha, ItMax, tol):
    # entrées : dx, dt, alpha, ItMax, tol
    # (T0, N, Tint, Text2 sont des variables globales)
    # sorties : nbIter, T_tous_k
    ...
    return nbIter, T_tous_k
```

- entrées : `dx`, `dt`, `alpha`, `ItMax`, `tol` (et, en globales, le vecteur `T0` des $N$ températures initiales aux points intérieurs, `N`, `Tint`, `Text2`) ;
- sorties : `nbIter` (nombre d'itérations réellement effectuées) et `T_tous_k`, matrice de dimensions $N \times \mathit{ItMax}$ dont la colonne $k$ contient le vecteur $T^k = (T_1^k, \dots, T_N^k)^\top$.

### Q21 — II.B.2.j.(ii)
#### Solution

```python
r = alpha*dt/dx**2
if r > 0.5:
    print("AVERTISSEMENT : r =", r, "> 1/2, le schéma explicite diverge")
```

### Q22 — II.B.2.j.(iii)
#### Solution

```python
ItMax = 2000
T_tous_k = np.zeros((N, ItMax))
```

### Q23 — II.B.2.j.(iv)
#### Solution

```python
T_tous_k[:, 0] = T0
```

### Q24 — II.B.2.j.(v)
#### Solution

Calcul de la colonne $k=1$ ($t = \Delta t$) avec la formule (2) appliquée à $k=0$, en distinguant $i=1$, $2 \le i \le N-1$, $i=N$ (les bords $T_0^0 = T_{int}$ et $T_{N+1}^0 = T_{ext2}$ sont connus) ; en Python, l'indice $i$ du sujet correspond à l'indice `i-1` :

```python
# profil à l'instant k = 1 (t = dt)
T_tous_k[0, 1]   = r*Tint + (1-2*r)*T_tous_k[0, 0] + r*T_tous_k[1, 0]        # i = 1
for i in range(1, N-1):                                                        # 2 <= i <= N-1
    T_tous_k[i, 1] = r*T_tous_k[i-1, 0] + (1-2*r)*T_tous_k[i, 0] + r*T_tous_k[i+1, 0]
T_tous_k[N-1, 1] = r*T_tous_k[N-2, 0] + (1-2*r)*T_tous_k[N-1, 0] + r*Text2    # i = N
```

### Q25 — II.B.2.j.(vi)
#### Solution

La norme 2 d'un vecteur $v = (v_1, \dots, v_n)$ est $\|v\|_2 = \sqrt{\sum_{i=1}^{n} v_i^2}$ :

```python
def calc_norme(v):
    """Norme 2 du vecteur v : sqrt(sum(v_i^2))."""
    return np.sqrt(np.sum(v**2))
```

### Q26 — II.B.2.j.(vii)
#### Solution

Boucle pour $k \ge 2$, avec les **deux** cas d'arrêt (convergence si la norme devient inférieure à $10^{-15}$, ou nombre d'itérations atteint $\mathit{ItMax}$) :

```python
nbIter = 1
for k in range(1, ItMax-1):
    T_tous_k[0, k+1]   = r*Tint + (1-2*r)*T_tous_k[0, k] + r*T_tous_k[1, k]
    for i in range(1, N-1):
        T_tous_k[i, k+1] = r*T_tous_k[i-1, k] + (1-2*r)*T_tous_k[i, k] + r*T_tous_k[i+1, k]
    T_tous_k[N-1, k+1] = r*T_tous_k[N-2, k] + (1-2*r)*T_tous_k[N-1, k] + r*Text2
    nbIter = k+1
    if calc_norme(T_tous_k[:, k+1] - T_tous_k[:, k]) < tol:   # arrêt sur convergence
        break
```

### Q27 — II.B.2.j.(viii)
#### Solution

Fonction complète :

```python
def schema_explicite(dx, dt, alpha, ItMax, tol):
    # T0, N, Tint, Text2 : variables globales définies dans le programme principal
    r = alpha*dt/dx**2
    if r > 0.5:
        print("AVERTISSEMENT : r =", r, "> 1/2, le schéma explicite diverge")
    T_tous_k = np.zeros((N, ItMax))          # (iii)
    T_tous_k[:, 0] = T0                      # (iv)
    # (v) colonne k = 1
    T_tous_k[0, 1]   = r*Tint + (1-2*r)*T_tous_k[0, 0] + r*T_tous_k[1, 0]
    for i in range(1, N-1):
        T_tous_k[i, 1] = r*T_tous_k[i-1, 0] + (1-2*r)*T_tous_k[i, 0] + r*T_tous_k[i+1, 0]
    T_tous_k[N-1, 1] = r*T_tous_k[N-2, 0] + (1-2*r)*T_tous_k[N-1, 0] + r*Text2
    # (vii) boucle pour k >= 2
    nbIter = 1
    for k in range(1, ItMax-1):
        T_tous_k[0, k+1]   = r*Tint + (1-2*r)*T_tous_k[0, k] + r*T_tous_k[1, k]
        for i in range(1, N-1):
            T_tous_k[i, k+1] = r*T_tous_k[i-1, k] + (1-2*r)*T_tous_k[i, k] + r*T_tous_k[i+1, k]
        T_tous_k[N-1, k+1] = r*T_tous_k[N-2, k] + (1-2*r)*T_tous_k[N-1, k] + r*Text2
        nbIter = k+1
        if calc_norme(T_tous_k[:, k+1] - T_tous_k[:, k]) < tol:
            break
    return nbIter, T_tous_k                  # (viii)
```

**II.B.3 — Schéma implicite.**

### Q28 — II.B.3.a
#### Solution

Schéma implicite : la dérivée seconde en espace est évaluée en $(x_i, t_{k+1})$ et la dérivée temporelle en $(x_i, t_k)$ :

$$
\alpha\,\frac{T_{i+1}^{k+1} - 2\,T_i^{k+1} + T_{i-1}^{k+1}}{\Delta x^2} = \frac{T_i^{k+1} - T_i^k}{\Delta t}
$$

### Q29 — II.B.3.b
#### Solution

En passant les termes en $T^{k+1}$ à gauche et en divisant par $\Delta t$ :

$$
-r\,T_{i-1}^{k+1} + (1+2r)\,T_i^{k+1} - r\,T_{i+1}^{k+1} = T_i^k
$$

avec $r = \alpha\,\Delta t/\Delta x^2$, ce qui est bien la formule (3).

### Q30 — II.B.3.c
#### Solution

Le système s'écrit $M\,T^{k+1} = T^k + r\,v$ (équation (4)), avec $T^k = (T_1^k, \dots, T_N^k)^\top$, $M$ matrice tridiagonale $N \times N$ :

$$
M = \begin{pmatrix}
1+2r & -r & 0 & \cdots & 0 \\
-r & 1+2r & -r & \ddots & \vdots \\
0 & -r & \ddots & \ddots & 0 \\
\vdots & \ddots & \ddots & 1+2r & -r \\
0 & \cdots & 0 & -r & 1+2r
\end{pmatrix}
$$

et $v$ vecteur de taille $N$ qui fait intervenir les conditions aux limites :

$$
v = \begin{pmatrix}
T_{int} \\
0 \\
\vdots \\
0 \\
T_{ext2}
\end{pmatrix}
$$

### Q31 — II.B.3.d.(i)
#### Solution

`CalcTkp1` résout $M y = d$ par l'algorithme de Thomas, avec `a` = diagonale inférieure, `b` = diagonale principale, `c` = diagonale supérieure (convention Python : `a[0]` et `c[N-1]` inutilisés) :

```python
def CalcTkp1(a, b, c, d):
    """Résout M y = d (M tridiagonale) par l'algorithme de Thomas."""
    N = len(d)
    cp = np.zeros(N)
    dp = np.zeros(N)
    cp[0] = c[0]/b[0]
    dp[0] = d[0]/b[0]
    for i in range(1, N):                       # descente
        denom = b[i] - a[i]*cp[i-1]
        if i < N-1:
            cp[i] = c[i]/denom
        dp[i] = (d[i] - a[i]*dp[i-1])/denom
    y = np.zeros(N)
    y[N-1] = dp[N-1]                            # remontée
    for i in range(N-2, -1, -1):
        y[i] = dp[i] - cp[i]*y[i+1]
    return y
```

### Q32 — II.B.3.e.(i)
#### Solution

Mêmes arguments d'entrée et de sortie que `schema_explicite` :

```python
def schema_implicite(dx, dt, alpha, ItMax, tol):
    # entrées : dx, dt, alpha, ItMax, tol (T0, N, Tint, Text2 globales)
    # sorties : nbIter, T_tous_k
    ...
    return nbIter, T_tous_k
```

### Q33 — II.B.3.e.(ii)
#### Solution

```python
ItMax = 2000
T_tous_k = np.zeros((N, ItMax))
```

### Q34 — II.B.3.e.(iii)
#### Solution

```python
T_tous_k[:, 0] = T0
```

### Q35 — II.B.3.e.(iv)
#### Solution

Définition de la matrice $M$ (sous forme de ses trois diagonales) et du vecteur $v$ de l'équation (4) :

```python
r = alpha*dt/dx**2
a = -r*np.ones(N)          # diagonale inférieure (a[0] inutilisée)
b = (1+2*r)*np.ones(N)     # diagonale principale
c = -r*np.ones(N)          # diagonale supérieure (c[N-1] inutilisée)
v = np.zeros(N)
v[0]   = Tint              # condition au bord x = 0
v[N-1] = Text2             # condition au bord x = e
```

### Q36 — II.B.3.e.(v)
#### Solution

Profil à l'instant $k=1$ : résolution de $M\,T^1 = T^0 + r\,v$, affecté à la deuxième colonne :

```python
T_tous_k[:, 1] = CalcTkp1(a, b, c, T_tous_k[:, 0] + r*v)
```

### Q37 — II.B.3.e.(vi)
#### Solution

Boucle pour $k \ge 2$, mêmes critères d'arrêt que le schéma explicite (norme 2 inférieure à $10^{-15}$ ou $\mathit{ItMax}$ atteint) :

```python
nbIter = 1
for k in range(1, ItMax-1):
    T_tous_k[:, k+1] = CalcTkp1(a, b, c, T_tous_k[:, k] + r*v)
    nbIter = k+1
    if calc_norme(T_tous_k[:, k+1] - T_tous_k[:, k]) < tol:
        break
```

### Q38 — II.B.3.e.(vii)
#### Solution

Fonction complète :

```python
def schema_implicite(dx, dt, alpha, ItMax, tol):
    # T0, N, Tint, Text2 : variables globales
    r = alpha*dt/dx**2
    T_tous_k = np.zeros((N, ItMax))                       # (ii)
    T_tous_k[:, 0] = T0                                   # (iii)
    a = -r*np.ones(N)                                     # (iv)
    b = (1+2*r)*np.ones(N)
    c = -r*np.ones(N)
    v = np.zeros(N)
    v[0]   = Tint
    v[N-1] = Text2
    T_tous_k[:, 1] = CalcTkp1(a, b, c, T_tous_k[:, 0] + r*v)   # (v)
    nbIter = 1                                            # (vi)
    for k in range(1, ItMax-1):
        T_tous_k[:, k+1] = CalcTkp1(a, b, c, T_tous_k[:, k] + r*v)
        nbIter = k+1
        if calc_norme(T_tous_k[:, k+1] - T_tous_k[:, k]) < tol:
            break
    return nbIter, T_tous_k                               # (vii)
```

**II.C — Programme principal.**

### Q39 — II.C.1.a
#### Solution

```python
import numpy as np
import matplotlib.pyplot as plt

# ---- Données du problème ----
epais = 0.40      # épaisseur du mur (m)
conduc = 1.67     # conductivité thermique (W.m-1.K-1)
rho   = 2350.0    # masse volumique (kg.m-3)
Cp    = 1200.0    # capacité thermique massique (J.kg-1.K-1)
Tint  = 20.0      # température intérieure (°C)
Text1 = 30.0      # température extérieure pour t < 0 (°C)
Text2 = -30.0     # température extérieure pour t > 0 (°C)
N     = 60        # nombre de points de calcul à l'intérieur du mur
Dt    = 2.7       # intervalle de temps élémentaire (s)
ItMax = 2000      # nombre maximal d'itérations
tol   = 1e-15     # seuil d'arrêt sur la norme 2
```

### Q40 — II.C.1.b
#### Solution

Avec les formules de la question II.A.2 :

```python
a = (Text1 - Tint)/epais     # a = 25 °C/m
b = Tint                     # b = 20 °C
```

### Q41 — II.C.1.c
#### Solution

```python
dx = epais/(N+1)              # pas d'espace
x  = np.linspace(dx, N*dx, N) # x_i = i*dx pour i = 1..N
```

### Q42 — II.C.1.d
#### Solution

Vecteur des températures initiales (profil permanent pour $t<0$) :

```python
T0 = a*x + b
```

### Q43 — II.C.1.e
#### Solution

```python
alpha = conduc/(rho*Cp)      # diffusivité thermique (m2/s)
r = alpha*Dt/dx**2           # paramètre du schéma
# valeurs numériques : alpha ≈ 5,92e-7 m2/s ; dx ≈ 6,56e-3 m ; r ≈ 3,72e-2 ≤ 1/2
```

### Q44 — II.C.2.a
#### Solution

```python
choix = input("Schéma explicite (E) ou implicite (I) ? ")
if choix == "E":
    nbIter, T_tous_k = schema_explicite(dx, Dt, alpha, ItMax, tol)
else:
    nbIter, T_tous_k = schema_implicite(dx, Dt, alpha, ItMax, tol)
```

### Q45 — II.C.3.a
#### Solution

```python
for k in range(0, nbIter+1, 100):        # un profil tous les 100 pas de temps
    plt.plot(x, T_tous_k[:, k], label="k = %d" % k)
plt.xlabel("x (m)")
plt.ylabel("T (°C)")
plt.legend()
plt.show()
```

### Q46 — II.C.3.b
#### Solution

Le régime permanent est considéré comme établi au bout de `nbIter` itérations, soit un temps physique $\mathit{nbIter}\times\Delta t$, affiché en heures :

```python
print("Régime permanent établi au bout de", nbIter*Dt/3600, "heures")
```

## Bilan

- **Partie I** : réduction 1D par invariance selon $y$ et $z$ ; équation de la chaleur $\rho C_p\,\partial T/\partial t = \lambda\,\partial^2 T/\partial x^2}$, diffusivité $\alpha = \lambda/(\rho C_p) \approx 5{,}92\times10^{-7}\ \mathrm{m^2\cdot s^{-1}}$ ; conditions de Dirichlet (température imposée) et de Neumann (flux nul) ; en régime permanent le profil est affine : $T(x) = 20 + 25x$ avant l'échelon, $T(x) = 20 - 125x$ après.
- **Partie II** : discrétisation $\Delta x = e/(N+1)$, $x_i = i\,\Delta x$ ; développements limités → schéma explicite $T_i^{k+1} = r\,T_{i-1}^k + (1-2r)\,T_i^k + r\,T_{i+1}^k$ avec $r = \alpha\Delta t/\Delta x^2$, **stable seulement si $r \le 1/2$** (ici $r \approx 3{,}72\times10^{-2}$) ; schéma implicite $-r\,T_{i-1}^{k+1} + (1+2r)\,T_i^{k+1} - r\,T_{i+1}^{k+1} = T_i^k$, soit le système tridiagonal $M\,T^{k+1} = T^k + r\,v$ résolu par l'algorithme de Thomas en $O(N)$ ; bords $T_0^k = T_{int}$, $T_{N+1}^k = T_{ext2}$ ; arrêt quand $\|T^{k+1}-T^k\|_2 < 10^{-15}$ ou $\mathit{ItMax} = 2000$ itérations.
- **Programme principal** : données en SI, $a = (T_{ext1}-T_{int})/e = 25\ ^\circ\mathrm{C/m}$, $b = T_{int} = 20\ ^\circ\mathrm{C}$, $T_0 = a x + b$, tracé d'un profil tous les 100 pas de temps, temps d'établissement du régime permanent affiché en heures ($\mathit{nbIter}\times\Delta t/3600$).
- **Limites** : figures 1 et 2 de l'énoncé en images non OCRisées (décrites en texte, aucune valeur lue) ; unités partiellement lisibles interprétées ($e = 40$ cm) et signalées dans la revue.
