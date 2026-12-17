# CCINP PC — Modélisation de systèmes physiques ou chimiques 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Simulation numérique (Python ou Scilab) du transfert thermique transitoire dans un mur, ~30 sous-questions. **Partie I — Étude préliminaire** : équation de la chaleur 1D $\rho C_p\frac{\partial T}{\partial t}=\lambda\frac{\partial^2T}{\partial x^2}$, diffusivité $\alpha=\frac{\lambda}{\rho C_p}\approx3{,}9\cdot10^{-7}$ m²/s, conditions aux limites (températures imposées), profils permanents linéaires ($T(x)=20+37{,}5x$ avant, $T(x)=20-\frac{52}{e}x$ après le choc à −32 °C). **Partie II — Différences finies** : discrétisation ($\Delta x=\frac e{N+1}$, $x_i=i\Delta x$), schéma explicite $T_i^{k+1}=rT_{i-1}^k+(1-2r)T_i^k+rT_{i+1}^k$ avec $r=\frac{\alpha\Delta t}{\Delta x^2}\le\frac12$ (stabilité), schéma implicite $-rT_{i-1}^{k+1}+(1+2r)T_i^{k+1}-rT_{i+1}^{k+1}=T_i^k$ (inconditionnellement stable, matrice tridiagonale, algorithme de Thomas), programmes `schema_explicite` / `schema_implicite` (ItMax = 2000, critère d'arrêt sur la norme 2), tracé des profils et temps d'établissement du régime permanent. Durée : 4 h.

---

# Partie I — Étude préliminaire

## I.A — Équation gouvernant la température

### I.A.1

Si le mur est très étendu selon $y$ et $z$ (dimensions très grandes devant l'épaisseur $e$), les effets de bord sont négligeables : par invariance par translation selon $y$ et $z$, $T$ ne dépend que de $x$ et $t$.

### I.A.2

Équation générale (sans source) : $\rho C_p\frac{\partial T}{\partial t}=\lambda\Delta T+\ldots$ ; en 1D : $\rho C_p\frac{\partial T}{\partial t}=\lambda\frac{\partial^2T}{\partial x^2}$, soit $\frac{\partial T}{\partial t}=\alpha\frac{\partial^2T}{\partial x^2}$.

## I.B — Conditions aux limites

### I.B.1

(i) Températures imposées : $T(0,t)=T_{int}$, $T(e,t)=T_{ext}(t)$. (ii) Paroi isolée : flux nul → $\frac{\partial T}{\partial x}(e,t)=0$ (condition de Neumann).

## I.C — Régime permanent

### I.C.1

En permanent, $\frac{\partial^2T}{\partial x^2}=0$ → $T(x)=ax+b$. À $t_1<0$ : $T(x)=T_{int}+(T_{ext1}-T_{int})\frac xe=20+\frac{12}{e}x$. À $t_2>0$ (longtemps après) : $T(x)=20+\frac{-32-20}{e}x=20-\frac{52}{e}x$.

### I.C.2

Profils **linéaires** : de 20 °C (intérieur) à 32 °C (extérieur) avant ; de 20 °C à −32 °C après.

### I.C.3

Profils intermédiaires : entre les deux droites, de plus en plus proches de la droite finale (diffusion thermique progressive).

---

# Partie II — Résolution numérique

## II.A — Équation à résoudre

### II.A.1

$\alpha=\frac{\lambda}{\rho C_p}=\frac{0{,}875}{2370\times950}\approx3{,}9\cdot10^{-7}$ m²/s.

### II.A.2

$T(x,0)=ax+b$ avec $T(0)=T_{int}=20$ et $T(e)=T_{ext1}=32$ : $b=20$, $a=\frac{32-20}{e}=\frac{12}{0{,}32}=37{,}5$ °C/m.

## II.B.1 — Discrétisation

### II.B.1.a

$\Delta x=\frac{e}{N+1}$.

### II.B.1.b

$x_i=i\,\Delta x$ pour $i=0,\ldots,N+1$ ($x_0=0$, $x_{N+1}=e$).

## II.B.2 — Schéma explicite

### II.B.2.a

$T(x+\Delta x,t)=T+\Delta x\frac{\partial T}{\partial x}+\frac{\Delta x^2}{2}\frac{\partial^2T}{\partial x^2}+\frac{\Delta x^3}{6}\frac{\partial^3T}{\partial x^3}+o(\Delta x^3)$ ; idem avec $-\Delta x$.

### II.B.2.b

$\frac{\partial^2T}{\partial x^2}\approx\frac{T(x+\Delta x,t)-2T(x,t)+T(x-\Delta x,t)}{\Delta x^2}$ à l'ordre 1 en $\Delta x^2$... (schéma centré d'ordre 2 en espace).

### II.B.2.c

$\frac{\partial^2T}{\partial x^2}(x_i,t_k)\approx\frac{T_{i+1}^k-2T_i^k+T_{i-1}^k}{\Delta x^2}$.

### II.B.2.d

$T(x,t+\Delta t)\approx T(x,t)+\Delta t\frac{\partial T}{\partial t}+o(\Delta t)$.

### II.B.2.e

$\frac{\partial T}{\partial t}(x,t)\approx\frac{T(x,t+\Delta t)-T(x,t)}{\Delta t}$.

### II.B.2.f

$\frac{\partial T}{\partial t}(x_i,t_k)\approx\frac{T_i^{k+1}-T_i^k}{\Delta t}$.

### II.B.2.g

$\alpha\frac{T_i^{k+1}-T_i^k}{\Delta t}=\frac{T_{i+1}^k-2T_i^k+T_{i-1}^k}{\Delta x^2}$.

### II.B.2.h

$T_i^{k+1}=rT_{i-1}^k+(1-2r)T_i^k+rT_{i+1}^k$ avec $r=\frac{\alpha\Delta t}{\Delta x^2}$ (schéma explicite).

### II.B.2.i

Non : seulement pour $1\le i\le N$. Aux bords, $T_0^k=T_{int}$ et $T_{N+1}^k=T_{ext2}$ (imposées).

### II.B.2.j

Fonction `schema_explicite` (Python) :

```python
import numpy as np

def calc_norme(v):
    return np.sqrt(np.sum(v**2))

def schema_explicite(T0, N, Dt, ItMax, alpha, dx, Tint, Text2):
    if r > 0.5:                      # (ii) test de stabilité
        print("Attention : r > 1/2, schéma instable")
    T_tous_k = np.zeros((N, Dt))     # (iii)
    T_tous_k[:, 0] = T0              # (iv)
    # (v) premier pas de temps
    T = np.zeros(N)
    T[0] = r*Tint + (1-2*r)*T0[0] + r*T0[1]          # i = 1
    for i in range(1, N-1):                            # 2 <= i <= N-1
        T[i] = r*T0[i-1] + (1-2*r)*T0[i] + r*T0[i+1]
    T[N-1] = r*T0[N-2] + (1-2*r)*T0[N-1] + r*Text2   # i = N
    T_tous_k[:, 1] = T
    nbIter = 1
    for k in range(1, Dt-1):         # (vii) boucle temporelle
        T_new = np.zeros(N)
        T_new[0] = r*Tint + (1-2*r)*T[0] + r*T[1]
        for i in range(1, N-1):
            T_new[i] = r*T[i-1] + (1-2*r)*T[i] + r*T[i+1]
        T_new[N-1] = r*T[N-2] + (1-2*r)*T[N-1] + r*Text2
        nbIter = k + 1
        T_tous_k[:, k+1] = T_new
        if calc_norme(T_new - T) < 1e-6:   # critère d'arrêt
            break
        T = T_new
    return nbIter, T_tous_k         # (viii)
```

## II.B.3 — Schéma implicite

### II.B.3.a

$\alpha\frac{T_i^{k+1}-T_i^k}{\Delta t}=\frac{T_{i+1}^{k+1}-2T_i^{k+1}+T_{i-1}^{k+1}}{\Delta x^2}$ (dérivée spatiale à $k+1$, temporelle à $k$).

### II.B.3.b

$-rT_{i-1}^{k+1}+(1+2r)T_i^{k+1}-rT_{i+1}^{k+1}=T_i^k$ (schéma implicite, inconditionnellement stable).

### II.B.3.c

$M$ tridiagonale $N\times N$ : diagonale $1+2r$, diagonales supérieure/inférieure $-r$ ; $v$ = vecteur des $T_i^k$ modifié aux bords par les conditions aux limites ($v_1=T_1^k+rT_{int}$, $v_N=T_N^k+rT_{ext2}$).

### II.B.3.d

Algorithme de Thomas : balayage aller ($c_i'$, $d_i'$) puis retour ($y_N=d_N'$, $y_i=d_i'-c_i'y_{i+1}$) ; fonction `CalcTkp1(M, b)` résolvant $My=b$.

### II.B.3.e

Fonction `schema_implicite` de même signature que `schema_explicite` : à chaque pas, résoudre $MT^{k+1}=T^k+v_{CL}$ par Thomas, même critère d'arrêt (norme 2 < 1e-6 ou ItMax = 2000).

## II.C — Programme principal

### II.C.1.a–e

```python
epais = 0.32      # m
conduc = 0.875    # W/m/K
rho = 2370        # kg/m3
Cp = 950          # J/kg/K
Tint = 20.0       # °C
Text1 = 32.0      # °C (t < 0)
Text2 = -32.0     # °C (t > 0)
N = 60            # points intérieurs
Dt = 27           # s (pas de temps)
a = (Text1 - Tint)/epais   # 37.5 °C/m
b = Tint                   # 20 °C
dx = epais/(N+1)
x = np.array([i*dx for i in range(1, N+1)])
T0 = a*x + b               # profil initial (permanent à t<0)
alpha = conduc/(rho*Cp)    # ≈ 3.9e-7 m2/s
r = alpha*Dt/dx**2         # ≈ 0.42 < 1/2 : schéma explicite stable
```

### II.C.2.a

Choix utilisateur (`input`) puis appel de `schema_explicite` ou `schema_implicite`.

### II.C.3.a–b

Tracé de `T_tous_k[:, ::100]` vs `x` (tous les 100 pas) ; temps du régime permanent = `nbIter*Dt/3600` (en heures).

---

## Bilan

- Partie I : $\frac{\partial T}{\partial t}=\alpha\frac{\partial^2T}{\partial x^2}$, $\alpha=\frac{\lambda}{\rho C_p}\approx3{,}9\cdot10^{-7}$ m²/s ; CL : $T(0,t)=T_{int}$, $T(e,t)=T_{ext}$ ; permanent : profil linéaire ($20+37{,}5x$ puis $20-\frac{52}x/e$).
- Partie II : $\Delta x=\frac e{N+1}$, $x_i=i\Delta x$ ; explicite : $T_i^{k+1}=rT_{i-1}^k+(1-2r)T_i^k+rT_{i+1}^k$, $r=\frac{\alpha\Delta t}{\Delta x^2}\le\frac12$ ; implicite : $-rT_{i-1}^{k+1}+(1+2r)T_i^{k+1}-rT_{i+1}^{k+1}=T_i^k$ (matrice tridiagonale, Thomas) ; programmes avec ItMax = 2000 et arrêt sur $\|T^k-T^{k-1}\|_2<10^{-6}$ ; $N=60$, $\Delta t=27$ s, $r\approx0{,}42$.
- Pièges : condition de stabilité $r\le1/2$ pour l'explicite (II.B.2.j.ii) ; les bords ne suivent pas le schéma (II.B.2.i) ; le schéma implicite est inconditionnellement stable (II.B.3).
