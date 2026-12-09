# CCINP PC — Modélisation de systèmes physiques ou chimiques 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve mutualisée CCINP/E3A spécifique filière PC, session 2021 (durée 4 h, calculatrices autorisées, programmes en Python). Le sujet porte sur la **modélisation de la fuite de CO₂ gazeux hors d'un réservoir indéformable et adiabatique** à travers un orifice. Il comporte **trois parties indépendantes et 34 questions** :

- **Partie I (Q1–Q11)** : mise en équation thermodynamique — bilans de matière et d'énergie en système ouvert, modèle gaz parfait, écoulement adiabatique à travers l'orifice, hypothèse isentropique ;
- **Partie II (Q12–Q16)** : traitement numérique — intégrales analytique et numérique de $f(T)$, résolution de l'équation implicite donnant $T_B$ par la méthode de Newton, schéma d'Euler généralisé pour le système différentiel couplé ;
- **Partie III (Q17–Q34)** : corrélations de $C_{P,m}/R$ pour le CO₂ — principe d'une mesure calorimétrique, régression par moindres carrés (gradient, hessienne, itération de Newton) et interpolation polynomiale.

**Limite de la source** : les figures 1 à 3 du sujet sont illisibles dans l'extraction texte. Les questions qui s'y appuient sont traitées par la méthode et la réponse déductible du texte ; aucune valeur non donnée par l'énoncé n'est inventée.

## Partie I — Modélisation de la fuite d'un réservoir : mise en équation

### Q1
#### Solution
$\dot{W}$ et $\dot{Q}$ sont des puissances (énergie par unité de temps) : unité le **watt** ($1\ \text{W} = 1\ \text{J}\cdot\text{s}^{-1}$). $D_m$ est un débit massique : unité le **kg·s⁻¹**.

### Q2
#### Solution
En régime stationnaire, la masse $m$ du système ouvert est constante ($dm/dt = 0$). Le bilan de matière s'écrit $dm/dt = D_{m,A} - D_{m,B}$, donc :

$$\boxed{D_{m,A} = D_{m,B}}$$

En régime stationnaire, le débit massique entrant égale le débit massique sortant (conservation de la masse).

### Q3
#### Solution
En régime stationnaire, l'énergie du système ne varie pas : le débit d'énergie entrant égale le débit d'énergie sortant. En notant $h$ l'enthalpie massique, $\omega$ la vitesse et $z$ l'altitude :

$$D_{m,A}\left(h_A + \frac{\omega_A^2}{2} + g z_A\right) + \dot{Q}_e + \dot{W}_e = D_{m,B}\left(h_B + \frac{\omega_B^2}{2} + g z_B\right) + \dot{Q}_s + \dot{W}_s$$

Le débit d'énergie entrant est la somme du débit d'enthalpie (et d'énergie cinétique et potentielle) du courant entrant $A$ et des puissances reçues $\dot{Q}_e$, $\dot{W}_e$ ; le débit d'énergie sortant est l'analogue pour le courant $B$ et les puissances cédées $\dot{Q}_s$, $\dot{W}_s$. Si l'on néglige les énergies cinétique et potentielle de la matière : $D_{m,A} h_A + \dot{Q}_e + \dot{W}_e = D_{m,B} h_B + \dot{Q}_s + \dot{W}_s$.

### Q4
#### Solution
Bilan de matière sur le système : la variation de sa masse vaut ce qui entre moins ce qui sort :

$$\boxed{\frac{dm(t)}{dt} = D_{m,A} - D_{m,B}}$$

Interprétation : si $D_{m,A} > D_{m,B}$, la masse du système augmente (accumulation de matière) ; si $D_{m,A} < D_{m,B}$, elle diminue.

### Q5
#### Solution
L'équation (2) exprime que la dérivée de l'énergie interne du système égale le débit d'énergie entrant moins le débit d'énergie sortant : l'énergie interne $U$ augmente lorsque les apports (matière entrante, transferts thermiques et mécaniques reçus) excèdent les pertes (matière sortante, transferts cédés à l'extérieur), et diminue sinon.

### Q6
#### Solution
**a)** Un gaz réel s'identifie exactement à un gaz parfait dans la limite des **basses pressions** ($P \to 0$) : le volume propre des molécules et leurs interactions à distance deviennent alors négligeables devant le volume occupé par le gaz.

**b)** Gaz parfait monoatomique : $\boxed{C_{P,m}/R = 5/2}$. Gaz parfait diatomique (rotations excitées, vibrations gelées) : $\boxed{C_{P,m}/R = 7/2}$.

**c)** Le CO₂ est une molécule polyatomique qui possède des modes de **vibration internes** ; l'énergie de ces modes est quantifiée (niveaux discrets). Tant que $k_B T$ reste petit devant l'écart d'énergie $\hbar\omega$ des niveaux vibrationnels, ces degrés de liberté ne sont pas excités ; ils s'activent progressivement lorsque $T$ croît. Le nombre de degrés de liberté effectifs dépend donc de la température, d'où $C_{P,m}/R = f(T)$ pour le CO₂, contrairement aux gaz mono- et diatomiques usuels.

**d)** Relation de Mayer $C_{P,m} - C_{V,m} = R$ et $dU_m = C_{V,m}\,dT$, donc :

$$dU_m = \bigl(C_{P,m} - R\bigr)\,dT = R\bigl(f(T) - 1\bigr)\,dT$$

Comme $u = U_m/M$ (énergie interne massique) :

$$\boxed{\frac{du}{dT} = \frac{R}{M}\bigl(f(T) - 1\bigr)}$$

### Q7
#### Solution
Le système {gaz contenu dans le réservoir} n'a qu'une seule sortie (B) ; le réservoir est adiabatique ($\dot{Q} = 0$) et indéformable ($\dot{W} = 0$). Bilan de matière :

$$\frac{dm(t)}{dt} = -D_{m,B}$$

Premier principe (2), avec l'énergie cinétique massique de sortie négligée :

$$\frac{dU(t)}{dt} = -D_{m,B}\,h(t)$$

### Q8
#### Solution
$U = m\,u$, donc $dU/dt = u\,dm/dt + m\,du/dt$. Avec (3) et $dm/dt = -D_{m,B}$ :

$$u\frac{dm}{dt} + m\frac{du}{dt} = \frac{dm}{dt}\,h$$

$$m\frac{du}{dt} = \frac{dm}{dt}\,(h - u)$$

Or, pour un gaz parfait, $h - u = P v = \dfrac{RT}{M}$ :

$$m\frac{du}{dt} = \frac{RT}{M}\frac{dm}{dt}$$

$$\boxed{\frac{du}{dt} = \frac{RT}{M\,m}\frac{dm}{dt}}$$

En dérivant $u(T)$ : $du/dt = (du/dT)(dT/dt)$ avec $du/dT = (R/M)(f(T)-1)$ (Q6d) :

$$\frac{R}{M}\bigl(f(T) - 1\bigr)\frac{dT}{dt} = \frac{RT}{M\,m}\frac{dm}{dt}$$

$$\boxed{\bigl(f(T) - 1\bigr)\frac{dT}{dt} = \frac{T}{m}\frac{dm}{dt}}$$

### Q9
#### Solution
Le débit massique vaut débit volumique fois masse volumique : $D_{m,B} = \rho_B\,\omega_B\,\Omega$. Le gaz parfait en sortie donne $\rho_B = \dfrac{M P_{ext}}{R T_B}$, d'où :

$$\boxed{D_{m,B} = \frac{\Omega\,\omega_B\,M\,P_{ext}}{R\,T_B}}$$

### Q10
#### Solution
Premier principe (1) appliqué à l'orifice, en régime stationnaire, adiabatique ($\dot{Q} = 0$), sans pièce mobile ($\dot{W} = 0$), avec une vitesse d'entrée nulle et l'énergie cinétique d'entrée négligée ; un seul courant (B) :

$$h = h_B + \frac{\omega_B^2}{2}$$

$$\frac{\omega_B^2}{2} = h - h_B = \int_{T_B}^{T} c_P(T')\,dT' = \frac{R}{M}\int_{T_B}^{T} f(T')\,dT'$$

$$\boxed{\omega_B = \sqrt{\frac{2R}{M}\int_{T_B}^{T} f(T')\,dT'}}$$

### Q11
#### Solution
**a)** Un écoulement adiabatique ($\delta q = 0$) et réversible vérifie $ds = \delta q_{\text{rév}}/T = 0$ : l'entropie massique (ou molaire) est conservée, l'écoulement est **isentropique**.

**b)** Pour un gaz parfait, $dh = c_P\,dT = T\,ds + v\,dP$, donc $ds = \dfrac{c_P\,dT}{T} - \dfrac{v\,dP}{P}$, avec $v = RT/(MP)$ et $c_P = (R/M)f(T)$ :

$$ds = \frac{R}{M}\left(f(T)\frac{dT}{T} - \frac{dP}{P}\right)$$

Entre l'amont $(T, P)$ et l'aval $(T_B, P_{ext})$, à entropie constante :

$$\int_T^{T_B} \frac{f(T')}{T'}\,dT' + \ln\frac{P}{P_{ext}} = 0$$

avec $P = \dfrac{mRT}{MV}$ (équation d'état du gaz dans le réservoir) :

$$\boxed{\int_T^{T_B} \frac{f(T')}{T'}\,dT' + \ln\frac{mRT}{MV P_{ext}} = 0}$$

## Partie II — Modélisation de la fuite d'un réservoir : traitement numérique

Données : $R = 8{,}3144\ \text{J·mol}^{-1}\text{·K}^{-1}$, $M = 44\cdot 10^{-3}\ \text{kg/mol}$, $P_{ext} = 1{,}01\ \text{bar} = 1{,}01\cdot 10^5\ \text{Pa}$, $V = 1\ \text{m}^3$, $\Omega = 1\ \text{cm}^2 = 10^{-4}\ \text{m}^2$, $f(T) = A_1 + \dfrac{A_2}{T + A_3}$ avec $A_1 = 8{,}303$, $A_2 = -2\,810$, $A_3 = 485{,}6$, $T(0) = 473{,}15\ \text{K}$, $m(0) = 11{,}0\ \text{kg}$.

### Q12
#### Solution
**a)** $f(T) = A_1 + \dfrac{A_2}{T+A_3}$ admet pour primitive $A_1 T + A_2 \ln(T + A_3)$ :

```python
def integ1(T1, T2):
    # intégrale analytique de f(T) = A1 + A2/(T + A3) entre T1 et T2
    A1 = 8.303; A2 = -2810.; A3 = 485.6
    return A1*(T2 - T1) + A2*np.log((T2 + A3)/(T1 + A3))
```

**b)** Méthode des rectangles à 100 sous-intervalles pour $\displaystyle\int_{T_1}^{T_2} \frac{f(T)}{T}\,dT$ :

```python
def integ2(T1, T2):
    # intégrale numérique de f(T)/T entre T1 et T2, rectangles, 100 sous-intervalles
    A1 = 8.303; A2 = -2810.; A3 = 485.6
    N = 100
    dT = (T2 - T1)/N
    T = T1 + dT*np.arange(N)          # bornes gauches des rectangles
    return np.sum((A1 + A2/(T + A3))/T)*dT
```

### Q13
#### Solution
On applique Newton à $F(T_B) = \displaystyle\int_T^{T_B} \frac{f(t)}{t}\,dt + \ln\frac{mRT}{MVP_{ext}} = 0$, dont la dérivée vaut $F'(T_B) = \dfrac{f(T_B)}{T_B}$ :

- **[instruction1]** : `residu = 1.` — initialisation d'un résidu supérieur au seuil $10^{-10}$ pour entrer dans la boucle ;
- **[instruction2]** : `eq = integ2(T, TB) + np.log(m*R*T/(Mw*Volume*Pext))` — valeur de $F(T_B)$ (équation (11), intégrale évaluée numériquement par `integ2`) ;
- **[instruction3]** : `deq = (A1 + A2/(TB + A3))/TB` — dérivée $F'(T_B) = f(T_B)/T_B$ ;
- **[instruction4]** : `residu = abs(eq)` — résidu $|F(T_B)|$.

Justification : l'itération de Newton $T_B \leftarrow T_B - F(T_B)/F'(T_B)$ fait tendre $T_B$ vers la racine de (11) ; on s'arrête quand $|F(T_B)| < 10^{-10}$, c'est-à-dire quand $T_B$ satisfait (11) à la tolérance près.

### Q14
#### Solution
Logigramme du schéma d'Euler généralisé (pas $\Delta t = 0{,}10$ s, de $t = 0$ à $t = 10$ s) :

```text
DEBUT
  t  <- 0 ;  T <- T0 = 473,15 K ;  m <- m0 = 11,0 kg
  stocker (t, T, m, P = m*R*T/(M*V))
  TANT QUE t < 10 s FAIRE
    TB    <- chercheTB(T, m)                        (racine de (11), Newton)
    omegaB <- sqrt( (2*R/M) * integ1(TB, T) )       (equation (7))
    dm/dt <- -(Omega*Pext/(R*TB)) * M * omegaB      (equations (6) et (10))
    dT/dt <- ( T / (m*(f(T) - 1)) ) * dm/dt         (equation (10))
    T <- T + (dT/dt)*dt
    m <- m + (dm/dt)*dt
    t <- t + dt            avec dt = 0,10 s
    P <- m*R*T/(M*V)
    stocker (t, T, m, P)
  FIN TANT QUE
FIN
```

Initialisation : $t = 0$, $T = T_0$, $m = m_0$ ; critère d'arrêt : $t \geq 10$ s.

### Q15
#### Solution
```python
import numpy as np

# constantes et données
A1 = 8.303; A2 = -2810.; A3 = 485.6
R = 8.3144; Mw = 44e-3; Volume = 1.0; Pext = 1.01e5
Omega = 1e-4                      # 1 cm2 en m2
T0 = 473.15; m0 = 11.0
dt = 0.10; tmax = 10.0

def f(T):
    return A1 + A2/(T + A3)

def integ1(T1, T2):
    return A1*(T2 - T1) + A2*np.log((T2 + A3)/(T1 + A3))

def integ2(T1, T2):
    N = 100
    dT = (T2 - T1)/N
    T = T1 + dT*np.arange(N)
    return np.sum((A1 + A2/(T + A3))/T)*dT

def chercheTB(T, m):
    TB = 300.
    residu = 1.
    while residu > 1e-10:
        eq = integ2(T, TB) + np.log(m*R*T/(Mw*Volume*Pext))
        deq = f(TB)/TB
        TB = TB - eq/deq
        residu = abs(eq)
    return TB

# schéma d'Euler généralisé sur le système (10)
t = 0.; T = T0; m = m0
temps = [t]; T_liste = [T]; m_liste = [m]; P_liste = [m*R*T/(Mw*Volume)]
while t < tmax:
    TB = chercheTB(T, m)
    omegaB = np.sqrt((2*R/Mw)*integ1(TB, T))
    dm_sur_dt = -(Omega*Pext/(R*TB))*Mw*omegaB      # dm/dt
    dT_sur_dt = T/(m*(f(T) - 1.))*dm_sur_dt         # dT/dt
    T = T + dT_sur_dt*dt
    m = m + dm_sur_dt*dt
    t = t + dt
    temps.append(t); T_liste.append(T); m_liste.append(m)
    P_liste.append(m*R*T/(Mw*Volume))
```

### Q16
#### Solution
La fuite s'arrête quand la pression dans le réservoir devient égale à la pression extérieure : il n'y a alors plus de différence de pression pour pousser le gaz à travers l'orifice, et $T_B = T$ annule le débit.

$$\frac{mRT}{MV} = P_{ext}$$

$$\boxed{m\,T = \frac{MVP_{ext}}{R}}$$

$$\boxed{m\,T = \frac{MVP_{ext}}{R} \approx \frac{44\cdot 10^{-3}\times 1\times 1{,}01\cdot 10^{5}}{8{,}3144} \approx 5{,}35\cdot 10^{2}\ \text{kg·K}}$$

## Partie III — Développement de corrélations pour la capacité thermique molaire du CO₂

### Q17
#### Solution
**Méthode électrique (calorimètre à écoulement pour un gaz).** Un gaz de débit massique $D_m$ s'écoule en régime permanent dans une enceinte adiabatique (vase de Dewar) où une résistance chauffante est alimentée sous tension $U$, courant $I$ :

```text
        ┌────────────────────────────┐
        │   enceinte adiabatique     │
 gaz →  │   ┌────┐    sonde de T    │  → gaz
  Dm    │   │ R  │ ← alimentation   │   Dm
        │   └────┘    U, I          │
        └────────────────────────────┘
```

La résistance fournit la puissance thermique $P = UI$. En régime permanent, le premier principe appliqué au gaz entre l'entrée ($T_e$) et la sortie ($T_s$) donne $UI = D_m\,c_P\,(T_s - T_e)$ (à la capacité thermique de l'enceinte près, déterminée par un essai à vide), d'où :

$$\boxed{c_P = \frac{UI}{D_m\,(T_s - T_e)}}$$

### Q18
#### Solution
$[C_{P,m}] = \mathrm{J\cdot K^{-1}\cdot mol^{-1}}$ et $[R] = \mathrm{Pa\cdot m^3\cdot mol^{-1}\cdot K^{-1}} = \mathrm{J\cdot K^{-1}\cdot mol^{-1}}$ :

$$\left[\frac{C_{P,m}}{R}\right] = \frac{\mathrm{J\cdot K^{-1}\cdot mol^{-1}}}{\mathrm{J\cdot K^{-1}\cdot mol^{-1}}} = 1$$

Le rapport $C_{P,m}/R$ est **sans dimension**.

### Q19
#### Solution
```python
temp = np.loadtxt('cP.txt', delimiter=' ', usecols=[0])
CpR_exp = np.loadtxt('cP.txt', delimiter=' ', usecols=[1])
Nexp = len(temp)            # ou temp.size : nombre de points expérimentaux
```

### Q20
#### Solution
Élever les écarts au carré évite que des écarts de signes opposés ne se compensent dans la somme (un modèle très faux en deux points de signes contraires semblerait parfait) ; cela pénalise davantage les grands écarts ; la fonction objectif est ainsi positive, dérivable, et minimale (nulle) si et seulement si tous les écarts sont nuls.

### Q21
#### Solution
```python
def delta(vecA, temp, CpR_exp):
    A1 = vecA[0]; A2 = vecA[1]; A3 = vecA[2]
    fmodele = A1 + A2/(temp + A3)          # f_modèle1 aux points expérimentaux
    return fmodele - CpR_exp               # vecteur des δi
```

### Q22
#### Solution
```python
def fobj(vecA, temp, CpR_exp):
    d = delta(vecA, temp, CpR_exp)
    return np.sum(d**2)                    # somme des δi au carré
```

### Q23
#### Solution
$f_{\text{modèle 1}}(T) = A_1 + \dfrac{A_2}{T + A_3}$ :

$$\frac{\partial f_{\text{modèle 1}}}{\partial A_1} = 1$$

$$\frac{\partial f_{\text{modèle 1}}}{\partial A_2} = \frac{1}{T + A_3}$$

$$\frac{\partial f_{\text{modèle 1}}}{\partial A_3} = -\frac{A_2}{(T + A_3)^2}$$

### Q24
#### Solution
$f_{obj} = \sum_i \delta_i^2$ avec $\delta_i = f_i - y_i$ ($y_i$ indépendant de $a$), donc $\partial f_{obj}/\partial A_j = 2\sum_i \delta_i\, \partial f_i/\partial A_j$ :

$$\frac{\partial f_{obj}}{\partial A_1} = 2\sum_{i=1}^{N_{exp}} \delta_i$$

$$\frac{\partial f_{obj}}{\partial A_2} = 2\sum_{i=1}^{N_{exp}} \frac{\delta_i}{T_i + A_3}$$

$$\frac{\partial f_{obj}}{\partial A_3} = -2A_2\sum_{i=1}^{N_{exp}} \frac{\delta_i}{(T_i + A_3)^2}$$

### Q25
#### Solution
```python
def deriv_fobj(vecA, temp, CpR_exp):
    A1 = vecA[0]; A2 = vecA[1]; A3 = vecA[2]
    d = delta(vecA, temp, CpR_exp)
    grad = np.zeros(3)
    grad[0] = 2*np.sum(d)
    grad[1] = 2*np.sum(d/(temp + A3))
    grad[2] = -2*A2*np.sum(d/(temp + A3)**2)
    return grad                            # gradient f' de fobj
```

### Q26
#### Solution
```python
def hessienne_fobj(vecA, temp, CpR_exp):
    eps = 1e-5
    n = vecA.size
    H = np.zeros((n, n))
    grad0 = deriv_fobj(vecA, temp, CpR_exp)
    for i in range(n):
        vecA_apres = vecA.copy()
        vecA_apres[i] = vecA_apres[i] + eps
        H[i, :] = (deriv_fobj(vecA_apres, temp, CpR_exp) - grad0)/eps
    return H
```

Chaque ligne $i$ de $H$ est l'approximation $\bigl(f'(a + \epsilon e_i) - f'(a)\bigr)/\epsilon$ de $\partial f'/\partial A_i$.

### Q27
#### Solution
```python
a = np.array([5., -1000., 500.])
ecart = 1.                                # pour entrer dans la boucle
while ecart > 1e-8:
    grad = deriv_fobj(a, temp, CpR_exp)
    H = hessienne_fobj(a, temp, CpR_exp)
    da = np.linalg.solve(H, grad)         # da = H^{-1} f'
    a = a - da
    ecart = np.linalg.norm(da)
a_etoile = a
```

Critère d'arrêt : norme du déplacement $\|\Delta a\| < 10^{-8}$ (on peut aussi tester $\|f'\| < 10^{-8}$). Justification : quand le déplacement devient négligeable, le point n'évolue pratiquement plus et le gradient est quasi nul — l'équation (18) est satisfaite à la tolérance près, on est sur l'extremum.

### Q28
#### Solution
```python
def test_minimum(H):
    val_propres = np.linalg.eig(H)[0]     # valeurs propres de H
    if np.min(val_propres) >= 0:
        return 0
    else:
        return 1
```

La matrice est semi-définie positive si et seulement si sa plus petite valeur propre est positive ou nulle.

### Q29
#### Solution
Un polynôme de degré $n$ possède $n+1$ coefficients $B_0,\dots,B_n$. Pour passer exactement par les 6 points expérimentaux, il faut 6 équations indépendantes :

$$n + 1 = 6$$

$$\boxed{n = 5}$$

### Q30
#### Solution
Pour chaque point expérimental $i$ ($1 \le i \le 6$), avec $T_{r,i} = T_i/T_c$ :

$$\sum_{j=0}^{5} B_j\,T_{r,i}^{\,j} = \left(\frac{C_{P,m}}{R}\right)_{exp,i}$$

### Q31
#### Solution
En posant $y_{exp,i} = (C_{P,m}/R)_{exp,i}$ et $b = (B_0, B_1, \dots, B_5)^T$, le système s'écrit $y_{exp} = M\,b$ avec la **matrice de Vandermonde** $6\times 6$ :

$$M = \begin{pmatrix}
1 & T_{r,1} & T_{r,1}^2 & T_{r,1}^3 & T_{r,1}^4 & T_{r,1}^5 \\
1 & T_{r,2} & T_{r,2}^2 & T_{r,2}^3 & T_{r,2}^4 & T_{r,2}^5 \\
1 & T_{r,3} & T_{r,3}^2 & T_{r,3}^3 & T_{r,3}^4 & T_{r,3}^5 \\
1 & T_{r,4} & T_{r,4}^2 & T_{r,4}^3 & T_{r,4}^4 & T_{r,4}^5 \\
1 & T_{r,5} & T_{r,5}^2 & T_{r,5}^3 & T_{r,5}^4 & T_{r,5}^5 \\
1 & T_{r,6} & T_{r,6}^2 & T_{r,6}^3 & T_{r,6}^4 & T_{r,6}^5
\end{pmatrix}$$

de coefficient général $M_{ij} = T_{r,i}^{\,j-1}$ (les $T_{r,i}$ sont les seules données expérimentales entrant dans $M$).

### Q32
#### Solution
Il faut **inverser la matrice** $M$ : $\boxed{b = M^{-1}\,y_{exp}}$, soit en Python `np.dot(np.linalg.inv(M), yexp)` — ou, mieux, `np.linalg.solve(M, yexp)`.

### Q33
#### Solution
```python
import matplotlib.pyplot as plt
Tc = 304.21
T_trace = np.linspace(100., 4000., 500)
f1 = vecA[0] + vecA[1]/(T_trace + vecA[2])       # modèle 1
f2 = np.zeros_like(T_trace)
for j in range(6):
    f2 = f2 + vecB[j]*(T_trace/Tc)**j            # modèle 2 (degré 5)
plt.plot(temp, CpR_exp, 'o', label='Expérience')
plt.plot(T_trace, f1, '--', label='Modèle 1')    # trait pointillé
plt.plot(T_trace, f2, '-', label='Modèle 2')      # trait continu
plt.title('Evolution de C_P,m/R avec T')
plt.xlabel('T (K)')
plt.ylabel('C_P,m/R')
plt.legend()
plt.show()
```

### Q34
#### Solution
Sur la figure 4, le **modèle 1** (3 paramètres, ajusté par moindres carrés) ne passe pas exactement par les points mais suit leur tendance monotone croissante et se comporte raisonnablement à haute température ($f \to A_1$). Le **modèle 2**, polynôme de degré 5, passe exactement par les 6 points mais oscille entre eux (phénomène de Runge) et diverge hors de la plage $[100\,;\,4000]$ K. Comme il interpole exactement les mesures, il est très sensible aux **incertitudes expérimentales** : une petite erreur sur un point fait fortement varier les coefficients, surtout ceux de degré élevé (surapprentissage). On retiendrait le **modèle 1**, plus parcimonieux et plus robuste, qui reste valable au-delà de la plage de mesure.

## Bilan

- **Partie I** : en système ouvert, écrire d'abord le bilan de matière ($dm/dt = \sum D_{m,\text{entrée}} - \sum D_{m,\text{sortie}}$), puis le premier principe sous forme de débits d'énergie (Q2–Q5) ; pour le réservoir en fuite, $dU/dt = -D_{m,B} h$ et $U = mu$ donnent $[f(T)-1]\,dT/dt = (T/m)\,dm/dt$ (Q7–Q8). À travers l'orifice : $D_{m,B} = \Omega\omega_B M P_{ext}/(R T_B)$ et $\omega_B = \sqrt{(2R/M)\int_{T_B}^{T} f\,dT}$ ; l'hypothèse réversible + adiabatique = isentropique, d'où $\int_T^{T_B} f(T)/T\,dT + \ln(mRT/(MVP_{ext})) = 0$ (Q9–Q11).
- **Partie II** : intégration analytique ($A_1 T + A_2\ln(T+A_3)$) vs rectangles à 100 pas ; Newton sur l'équation implicite en $T_B$ avec $F'(T_B) = f(T_B)/T_B$ ; Euler généralisé à pas fixe $\Delta t = 0{,}10$ s sur le système couplé (Q12–Q15). La fuite cesse à l'équilibre mécanique $P = P_{ext}$, soit $mT = MVP_{ext}/R \approx 535\ \text{kg·K}$ (Q16).
- **Partie III** : moindres carrés — fonction objectif $\sum\delta_i^2$, gradient $2\sum\delta_i\,\partial f_i/\partial A_j$, hessienne par différences finies ($\epsilon = 10^{-5}$), itération de Newton $a \leftarrow a - H^{-1}f'$, test du minimum par les valeurs propres ; interpolation polynomiale de degré $n = 5$ (matrice de Vandermonde, $b = M^{-1}y_{exp}$) (Q20–Q32). Le modèle à 3 paramètres est préféré au polynôme interpolateur, trop sensible aux incertitudes (Q34).
- **Pré-requis à revoir** : premier principe en système ouvert, gaz parfait et relation de Mayer, entropie d'un gaz parfait, écoulement adiabatique, schéma d'Euler et méthode de Newton, régression linéaire/non linéaire (gradient, hessienne), interpolation de Lagrange/Vandermonde.
- **Limites** : figures 1 à 3 illisibles dans la source texte — méthodes données, réponses déductibles du texte, aucune valeur inventée (voir la revue).
