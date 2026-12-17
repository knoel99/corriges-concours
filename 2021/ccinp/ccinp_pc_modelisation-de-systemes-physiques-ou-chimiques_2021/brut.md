# CCINP PC — Modélisation de systèmes physiques ou chimiques 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b1676165281b16922f4ae5b3b02021e67744233f#diff-d16794b5e67616bdb967697dac80dda5f8072ada0fa0daf4246c2bf13629787d) |

## Présentation du sujet

Épreuve mutualisée CCINP/E3A spécifique filière PC, session 2021 (durée 4 h, calculatrices autorisées, programmes en Python). Le sujet porte sur la **modélisation de la fuite de CO₂ gazeux hors d'un réservoir indéformable et adiabatique** à travers un orifice. Il comporte **trois parties indépendantes et 34 questions** :

- **Partie I (Q1–Q11)** : mise en équation thermodynamique — bilans de matière et d'énergie en système ouvert, modèle gaz parfait, écoulement adiabatique à travers l'orifice, hypothèse isentropique ;
- **Partie II (Q12–Q16)** : traitement numérique — intégration analytique de $f(T)$ et numérique de $f(T)/T$, résolution de l'équation implicite donnant $T_B$ par la méthode de Newton, schéma d'Euler généralisé pour le système différentiel couplé ;
- **Partie III (Q17–Q34)** : corrélations de $C_{P,m}/R$ pour le CO₂ — principe d'une mesure calorimétrique, régression par moindres carrés (gradient, hessienne, itération de Newton) et interpolation polynomiale.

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
En régime stationnaire, le premier principe impose l'égalité des puissances entrante et sortante. Le travail des forces de pression est inclus dans l'enthalpie massique $h=u+Pv$, où $v$ est le volume massique. Les sections A et B de la figure 1 étant prises à la même altitude, les termes de pesanteur se compensent par Q2.

$$\begin{aligned}
\mathcal P_{\text{entrante}} &= D_{m,A}\left(h_A+\frac{\omega_A^2}{2}\right)+\dot Q_e+\dot W_e,\\
\mathcal P_{\text{sortante}} &= D_{m,B}\left(h_B+\frac{\omega_B^2}{2}\right)+\dot Q_s+\dot W_s,\\
\mathcal P_{\text{entrante}} &= \mathcal P_{\text{sortante}}.
\end{aligned}$$

### Q4
#### Solution
Bilan de matière sur le système : la variation de sa masse vaut ce qui entre moins ce qui sort :

$$\boxed{\frac{dm(t)}{dt} = D_{m,A} - D_{m,B}}$$

Interprétation : si $D_{m,A} > D_{m,B}$, la masse du système augmente (accumulation de matière) ; si $D_{m,A} < D_{m,B}$, elle diminue.

### Q5
#### Solution
L'équation (2) exprime que la dérivée de l'énergie interne du système égale le débit d'énergie entrant moins le débit d'énergie sortant : l'énergie interne $U$ augmente lorsque les apports (matière entrante, transferts thermiques et mécaniques reçus) excèdent les pertes (matière sortante, transferts cédés à l'extérieur), diminue lorsque les pertes l'emportent et reste constante lorsque les deux débits s'équilibrent.

### Q6
#### Solution
**a)** À température fixée, un gaz réel tend vers le modèle du gaz parfait dans la limite des **basses pressions** ($P \to 0$). Le volume propre des molécules devient négligeable devant celui du gaz et les molécules sont suffisamment éloignées pour que leurs interactions soient négligeables.

**b)** Gaz parfait monoatomique : $\boxed{C_{P,m}/R = 5/2}$. Gaz parfait diatomique (rotations excitées, vibrations gelées) : $\boxed{C_{P,m}/R = 7/2}$.

**c)** Le CO₂ possède des modes de **vibration internes** d'énergie quantifiée. Un mode reste pratiquement gelé tant que $k_B T$ est petit devant l'écart entre ses niveaux d'énergie. À mesure que $T$ croît, certains modes contribuent davantage à la capacité thermique, d'où la dépendance de $C_{P,m}/R$ en $T$. Pour le diatomique de la question b), on supposait la vibration gelée.

**d)** Relation de Mayer $C_{P,m} - C_{V,m} = R$ et $dU_m = C_{V,m}\,dT$, donc :

$$dU_m = \bigl(C_{P,m} - R\bigr)\,dT = R\bigl(f(T) - 1\bigr)\,dT$$

Comme $u = U_m/M$ (énergie interne massique) :

$$\boxed{\frac{du}{dT} = \frac{R}{M}\bigl(f(T) - 1\bigr)}$$

### Q7
#### Solution
Le système en pointillés de la figure 2 n'a qu'une sortie et aucune entrée. Le réservoir est adiabatique, indéformable et sans agitation mécanique. Les puissances thermique et utile sont donc nulles. D'après Q4,

$$\frac{dm(t)}{dt} = -D_{m,B}$$

À la limite du réservoir, avant l'accélération dans l'orifice, le gaz sortant a l'enthalpie massique $h(t)$ du gaz de la cuve et son énergie cinétique est négligeable. Le seul débit d'énergie est donc sortant et (2) donne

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
Dans l'orifice de la figure 3, le débit massique est le même à l'entrée et à la sortie. L'écoulement est stationnaire et adiabatique, sans travail utile ni variation d'altitude. La vitesse d'entrée est négligeable. Le bilan de Q3, divisé par le débit massique, donne

$$h = h_B + \frac{\omega_B^2}{2}$$

Pour un gaz parfait, $dh=c_P(T)\,dT$ avec $c_P(T)=Rf(T)/M$. Il vient

$$\begin{aligned}
\frac{\omega_B^2}{2} &= h-h_B \\
&= \int_{T_B}^{T} c_P(T')\,dT' \\
&= \frac{R}{M}\int_{T_B}^{T} f(T')\,dT'.
\end{aligned}$$

$$\boxed{\omega_B = \sqrt{\frac{2R}{M}\int_{T_B}^{T} f(T')\,dT'}}$$

### Q11
#### Solution
**a)** Un écoulement adiabatique ($\delta q = 0$) et réversible vérifie $ds = \delta q_{\text{rév}}/T = 0$ : l'entropie massique (ou molaire) est conservée, l'écoulement est **isentropique**.

**b)** L'identité thermodynamique $dh=T\,ds+v\,dP$ et la relation $dh=c_P\,dT$ donnent

$$ds = c_P\frac{dT}{T} - \frac{v}{T}\,dP.$$

En remplaçant $v$ par $RT/(MP)$ et $c_P$ par $(R/M)f(T)$, on obtient

$$ds = \frac{R}{M}\left(f(T)\frac{dT}{T} - \frac{dP}{P}\right)$$

Entre l'amont $(T, P)$ et l'aval $(T_B, P_{ext})$, à entropie constante :

$$\int_T^{T_B} \frac{f(T')}{T'}\,dT' + \ln\frac{P}{P_{ext}} = 0$$

avec $P = \dfrac{mRT}{MV}$ (équation d'état du gaz dans le réservoir) :

$$\boxed{\int_T^{T_B} \frac{f(T')}{T'}\,dT' + \ln\frac{mRT}{MV P_{ext}} = 0}$$

## Partie II — Modélisation de la fuite d'un réservoir : traitement numérique

On utilise $R = 8{,}3144\ \text{J·mol}^{-1}\text{·K}^{-1}$, $M = 44\cdot 10^{-3}\ \text{kg/mol}$, $P_{ext} = 1{,}01\ \text{bar} = 1{,}01\cdot 10^5\ \text{Pa}$.

Le volume et la section valent $V = 1\ \text{m}^3$ et $\Omega = 1\ \text{cm}^2 = 10^{-4}\ \text{m}^2$.

La loi $f(T) = A_1 + \dfrac{A_2}{T + A_3}$ utilise $A_1 = 8{,}303$, $A_2 = -2\,810\ \text{K}$ et $A_3 = 485{,}6\ \text{K}$ pour $T$ en kelvins.

Les conditions initiales sont $T(0) = 473{,}15\ \text{K}$ et $m(0) = 11{,}0\ \text{kg}$.

### Q12
#### Solution
**a)** $f(T) = A_1 + \dfrac{A_2}{T+A_3}$ admet pour primitive $A_1 T + A_2 \ln(T + A_3)$ :

```python
import numpy as np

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
Pour $T$ et $m$ fixés, le premier membre de (11) et sa dérivée s'écrivent

$$\begin{aligned}
F(x)&=\int_T^x \frac{f(t)}{t}\,dt+\ln\frac{mRT}{MVP_{ext}},\\
F'(x)&=\frac{f(x)}{x}.
\end{aligned}$$

On insère les quatre fragments suivants à la place des crochets, en conservant les affectations déjà écrites dans le sujet.

1. `residu = 1.` pour entrer dans la boucle.
2. `integ2(T, TB) + np.log(m*R*T/(Mw*Volume*Pext))` pour évaluer $F(T_B)$ par les rectangles.
3. `(A1 + A2/(TB + A3))/TB` pour évaluer $F'(T_B)$.
4. `abs(TB - TBold)` pour mesurer le dernier déplacement de Newton.

La mise à jour est $T_B \leftarrow T_B-F(T_B)/F'(T_B)$ avec une intégrale approchée. Le seuil $10^{-10}$ porte sur l'écart en kelvins entre deux itérés successifs. Il ne borne pas l'erreur de quadrature.

### Q14
#### Solution
Logigramme du schéma d'Euler généralisé (pas $\Delta t = 0{,}10$ s, de $t = 0$ à $t = 10$ s) :

```text
                      Début
                        ↓
      dt ← 0,10 s ; N ← 100 ; k ← 0 ; t ← 0
      T ← 473,15 K ; m ← 11,0 kg ; P ← m R T/(M V)
                        ↓
  ┌──────────→ Stocker (t, T, m, P)
  │                     ↓
  │                 k < N ? ─── non ──→ Fin
  │                     ↓ oui
  │          TB ← chercheTB(T, m)
  │          omegaB ← sqrt((2 R/M) integ1(TB, T))
  │          dm_dt ← -Omega Pext M omegaB/(R TB)
  │          dT_dt ← T dm_dt/(m (f(T) - 1))
  │                     ↓
  │          T ← T + dt dT_dt ; m ← m + dt dm_dt
  │          k ← k + 1 ; t ← k dt
  └───────── P ← m R T/(M V)
```

Les deux dérivées sont calculées avant de modifier $T$ ou $m$. Le compteur entier impose exactement 100 pas, soit 101 états enregistrés de $0$ à $10$ s.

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
        deq = (A1 + A2/(TB + A3))/TB
        TBold = TB
        TB = TB - eq/deq
        residu = abs(TB - TBold)
    return TB

# schéma d'Euler généralisé sur le système (10)
t = 0.; T = T0; m = m0
temps = [t]; T_liste = [T]; m_liste = [m]; P_liste = [m*R*T/(Mw*Volume)]
n_pas = round(tmax/dt)
for k in range(1, n_pas + 1):
    TB = chercheTB(T, m)
    omegaB = np.sqrt((2*R/Mw)*integ1(TB, T))
    dm_sur_dt = -(Omega*Pext/(R*TB))*Mw*omegaB      # dm/dt
    fT = A1 + A2/(T + A3)
    dT_sur_dt = T/(m*(fT - 1.))*dm_sur_dt         # dT/dt
    T = T + dT_sur_dt*dt
    m = m + dm_sur_dt*dt
    t = k*dt
    temps.append(t); T_liste.append(T); m_liste.append(m)
    P_liste.append(m*R*T/(Mw*Volume))
```

### Q16
#### Solution
La fuite s'arrête quand la pression dans le réservoir devient égale à la pression extérieure : il n'y a alors plus de différence de pression pour pousser le gaz à travers l'orifice, et $T_B = T$ annule le débit.

$$\frac{mRT}{MV} = P_{ext}$$

$$\boxed{m\,T=\frac{MVP_{ext}}{R}\approx 5{,}34\cdot 10^2\ \text{kg·K}}$$

## Partie III — Développement de corrélations pour la capacité thermique à pression constante molaire du dioxyde de carbone

### Q17
#### Solution
**Méthode électrique (calorimètre à écoulement pour un gaz).** Le gaz traverse en régime permanent une enceinte adiabatique où une résistance lui fournit la puissance $UI$.

```text
                  Enceinte adiabatique
            ┌─────────────────────────────────┐
gaz, Dm ───→│ sonde Te → résistance → sonde Ts│───→ gaz, Dm
            └────────────────┬────────────────┘
                      alimentation U, I
```

On mesure le débit massique $D_m$, la tension $U$, l'intensité $I$ et les températures d'entrée $T_e$ et de sortie $T_s$. À pression constante, en négligeant les variations d'énergie cinétique et potentielle, le bilan en régime permanent donne

$$UI=D_m\bigl(h_s-h_e\bigr)=D_m\int_{T_e}^{T_s} c_P(T)\,dT.$$

L'enceinte n'accumule plus d'énergie. Pour un faible écart de température, on assimile $c_P$ à sa valeur à la température moyenne, d'où

$$\boxed{c_P \simeq \frac{UI}{D_m\,(T_s - T_e)}}$$

La capacité thermique molaire vaut $C_{P,m}=M c_P$.

### Q18
#### Solution
$[C_{P,m}] = \mathrm{J\cdot K^{-1}\cdot mol^{-1}}$ et $[R] = \mathrm{Pa\cdot m^3\cdot mol^{-1}\cdot K^{-1}} = \mathrm{J\cdot K^{-1}\cdot mol^{-1}}$ :

$$\left[\frac{C_{P,m}}{R}\right] = \frac{\mathrm{J\cdot K^{-1}\cdot mol^{-1}}}{\mathrm{J\cdot K^{-1}\cdot mol^{-1}}} = 1$$

Le rapport $C_{P,m}/R$ est **sans dimension**.

### Q19
#### Solution
```python
import numpy as np

donnees = np.loadtxt('cP.txt')  # espaces ou tabulations entre les colonnes
temp = donnees[:, 0]
CpR_exp = donnees[:, 1]
Nexp = len(temp)                # 6 pour le tableau 1
```

### III.1 — Développement du premier modèle

### Q20
#### Solution
Élever les écarts au carré évite que des écarts de signes opposés ne se compensent dans la somme (un modèle très faux en deux points de signes contraires semblerait parfait) ; cela pénalise davantage les grands écarts ; la fonction objectif est ainsi positive ou nulle et dérivable. Elle ne s'annule que si tous les écarts sont nuls. Son minimum peut rester strictement positif.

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
    vecA = np.array(vecA, dtype=float)  # conserver la perturbation même pour des entiers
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
Pour $a^{(0)}=(5,-1000,500)$, le pas entier de (20) fait passer $f_{obj}$ d'environ $1{,}18$ à $21{,}47$ à la quatrième mise à jour. On conserve la direction de Newton et on amortit le pas par un facteur $0{,}9$, qui permet ici la convergence.

```python
a = np.array([5., -1000., 500.])
pas = 0.9  # avec 1.0, on retrouve exactement (20)
for k in range(100):
    grad = deriv_fobj(a, temp, CpR_exp)
    H = hessienne_fobj(a, temp, CpR_exp)
    da = np.linalg.solve(H, grad)  # H da = grad
    if np.linalg.norm(grad) <= 1e-8 and np.linalg.norm(da) <= 1e-8:
        break
    a = a - pas*da
else:
    raise RuntimeError("Newton n'a pas convergé")
a_etoile = a
vecA = a_etoile
```

On exige à la fois un gradient presque nul, conformément à (18), et une correction négligeable des paramètres. La limite de 100 itérations évite une boucle sans fin. Après 16 mises à jour, on obtient le point stationnaire approché

$$\boxed{a^*\simeq(8{,}25770\,;\,-2660{,}85737\,;\,458{,}27668)}$$

La somme des carrés vaut alors environ $0{,}03571$. La nature du point reste à examiner en Q28.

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

La hessienne est symétrique. Elle est semi-définie positive si et seulement si sa plus petite valeur propre est positive ou nulle. Une valeur propre négative exclut un minimum local. Si la plus petite est nulle, le test seul ne permet pas de conclure. Par exemple, $x\mapsto -x^4$ a une dérivée seconde nulle à l'origine mais y présente un maximum.

En réévaluant la hessienne de Q26 en $a^*$, on trouve une plus petite valeur propre d'environ $1{,}70\cdot10^{-7}$, strictement positive. La fonction renvoie donc `0`, ce qui est ici cohérent avec un minimum local strict.

### III.2 — Développement du second modèle, le modèle polynomial

### Q29
#### Solution
Les six températures réduites sont distinctes. Un polynôme de degré au plus 5 possède six coefficients et, s'il s'annule en ces six points, il est nul. Le système linéaire à six inconnues admet donc une unique solution pour tout jeu de six mesures.

Le degré pourrait être inférieur à 5 si le coefficient dominant s'annulait. Ici, la résolution de Q32 donne $B_5\simeq5{,}59\cdot10^{-5}\ne 0$. Ainsi

$$\boxed{n=5}$$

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
La matrice $M$ est inversible d'après Q29. En multipliant (23) à gauche par $M^{-1}$, on obtient

$$\boxed{b = M^{-1}\,y_{exp}}$$

En Python, avec `M` construite comme en Q31, on peut résoudre directement le système par `vecB = np.linalg.solve(M, CpR_exp)`.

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
plt.figure(figsize=(10, 6))
plt.plot(temp, CpR_exp, 'ok', markersize=4, label='Expérience')
plt.plot(T_trace, f1, '--k', linewidth=1, label='Modèle 1')
plt.plot(T_trace, f2, '-k', label='Modèle 2')
plt.title(r'Évolution de la capacité calorifique molaire ($C_{P,m}$) '
          r'du CO$_2$ gazeux avec la température ($T$)')
plt.xlabel('T (K)')
plt.ylabel(r'$C_{P,m}/R$')
plt.legend()
plt.show()
```

### Q34
#### Solution
Sur la figure 4, les deux courbes sont croissantes et s'aplatissent globalement à haute température. Le **modèle 2** passe par les six points sans oscillation visible entre eux. Le **modèle 1** suit la tendance avec de petits écarts. À $1\,000\ \text{K}$, il donne environ $6{,}43$ pour une mesure de $6{,}532$.

Pour corréler des mesures entachées d'incertitudes, on retiendrait le **modèle 1**. Ses trois paramètres sont ajustés sur six mesures, tandis que le polynôme reproduit toute erreur de mesure aux points d'interpolation. De plus, quand $T$ tend vers $+\infty$, le modèle 1 tend vers $A_1$ et le polynôme de degré 5 croît sans borne. Ces données ne valident toutefois aucune extrapolation hors de $[100\,;\,4\,000]\ \text{K}$.

## Bilan

- **Partie I** : en système ouvert, écrire d'abord le bilan de matière ($dm/dt = \sum D_{m,\text{entrée}} - \sum D_{m,\text{sortie}}$), puis le premier principe sous forme de débits d'énergie (Q2–Q5) ; pour le réservoir en fuite, $dU/dt = -D_{m,B} h$ et $U = mu$ donnent $[f(T)-1]\,dT/dt = (T/m)\,dm/dt$ (Q7–Q8).
- Pour l'orifice, $D_{m,B} = \Omega\omega_B M P_{ext}/(R T_B)$ et $\omega_B = \sqrt{(2R/M)\int_{T_B}^{T} f\,dT}$ ; l'hypothèse réversible + adiabatique = isentropique, d'où $\int_T^{T_B} f(T)/T\,dT + \ln(mRT/(MVP_{ext})) = 0$ (Q9–Q11).
- **Partie II** : intégration analytique ($A_1 T + A_2\ln(T+A_3)$) et intégration de $f(T)/T$ par 100 rectangles ; Newton sur l'équation implicite en $T_B$ avec $F'(T_B) = f(T_B)/T_B$ ; Euler généralisé à pas fixe $\Delta t = 0{,}10$ s sur le système couplé (Q12–Q15).
- La fuite cesse à l'équilibre mécanique $P = P_{ext}$, soit $mT = MVP_{ext}/R \approx 534\ \text{kg·K}$ (Q16).
- **Partie III**. Les moindres carrés minimisent $\sum_i\delta_i^2$. Les composantes du gradient sont $2\sum_i\delta_i\,\partial f_i/\partial A_j$. La hessienne est approchée par différences finies avec $\epsilon=10^{-5}$, puis utilisée pour Newton amorti et pour le contrôle des valeurs propres (Q20–Q28).
- L'interpolation de degré 5 donne $b=M^{-1}y_{exp}$ avec la matrice de Vandermonde (Q29–Q32). Le modèle à trois paramètres est préféré pour des mesures incertaines (Q34).
- **Prérequis à revoir** — premier principe en système ouvert, gaz parfait et relation de Mayer, entropie d'un gaz parfait, écoulement adiabatique, schéma d'Euler et méthode de Newton, régression linéaire/non linéaire (gradient, hessienne), interpolation de Lagrange/Vandermonde.
