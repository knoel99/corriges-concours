# CCINP PC — Modélisation de systèmes physiques ou chimiques 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve mutualisée CCINP/E3A spécifique filière PC, session 2021 : **4 h**, calculatrices autorisées, tous les programmes en **Python** (annexe fournie : `numpy`, `scipy.optimize.root`, `matplotlib.pyplot`). Le sujet modélise la **fuite de CO₂ gazeux hors d'un réservoir indéformable et adiabatique** de volume $V = 1\ \text{m}^3$ percé d'un orifice de section $\Omega = 1\ \text{cm}^2$, vers un milieu extérieur à $T_{ext} = 293$ K et $P_{ext} = 1{,}01$ bar. **Trois parties indépendantes, 34 questions** :

- **Partie I (Q1–Q11)** : mise en équation. Bilans de matière et premier principe en système ouvert (Q1–Q5), modèle gaz parfait et loi $f(T) = C_{P,m}/R$ (Q6), bilans appliqués au réservoir (Q7–Q8), débit de fuite et vitesse de sortie à travers l'orifice (Q9–Q10), hypothèse isentropique (Q11). Notions mobilisées : thermodynamique des systèmes ouverts, gaz parfait, entropie.
- **Partie II (Q12–Q16)** : traitement numérique du modèle. Intégrales analytique (`integ1`) et numérique par rectangles (`integ2`) (Q12), résolution de l'équation implicite en $T_B$ par Newton (Q13), logigramme puis code du schéma d'Euler généralisé à $\Delta t = 0{,}10$ s (Q14–Q15), condition d'arrêt physique de la fuite (Q16). Notions : intégration numérique, méthode de Newton, schéma d'Euler.
- **Partie III (Q17–Q34)** : corrélations de $C_{P,m}/R$ pour le CO₂ à partir de 6 mesures. Principe d'une mesure calorimétrique (Q17), analyse dimensionnelle (Q18), lecture du fichier `cP.txt` (Q19), régression par moindres carrés du modèle $f(T) = A_1 + A_2/(T+A_3)$ : fonction objectif (Q20–Q22), dérivées (Q23–Q25), hessienne par différences finies (Q26), itération de Newton (Q27), test du minimum (Q28) ; puis modèle polynomial interpolateur de degré $n$ (Q29–Q32), tracé (Q33) et choix du modèle (Q34). Notions : optimisation (gradient, hessienne, Newton), interpolation polynomiale, incertitudes.

**Difficulté et gestion du temps** : 4 h pour 34 questions, environ 7 min par question. Les questions de cours ou courtes (Q1–Q2, Q6, Q18, Q20, Q29) rapportent vite : les faire en priorité. La Partie II est très guidée (fonctions fournies, algorithme demandé sous forme de logigramme) : suivre l'énoncé étape par étape. En Partie III, ne pas perdre de temps sur les dérivées : elles se lisent directement sur $f_{\text{modèle 1}}$.

**Limite de la source** : les figures 1 à 3 du sujet sont illisibles dans l'extraction texte ; les questions qui s'y appuient sont traitées par la méthode et la réponse déductible du texte, sans rien inventer.

## Partie I — Modélisation de la fuite d'un réservoir : mise en équation

Cette partie enchaîne les bilans généraux en système ouvert (Q1–Q5) et leur application au réservoir en fuite (Q6–Q11). **Rappels de cours** : en système ouvert, le bilan de matière s'écrit $\frac{dm}{dt} = \sum D_{m,\text{entrant}} - \sum D_{m,\text{sortant}}$ ; le premier principe en régime stationnaire s'écrit « débit d'énergie entrant = débit d'énergie sortant », chaque courant de matière transportant $h + \omega^2/2 + gz$ par unité de masse ; en régime transitoire pour un système immobile : $\frac{dU}{dt} = \dot{Q} + \dot{W} + \sum D_{m,\text{entrant}}(h + \dots) - \sum D_{m,\text{sortant}}(h + \dots)$. Pour un gaz parfait : $Pv = RT/M$, $h - u = Pv$, $C_{P,m} - C_{V,m} = R$ (Mayer), $ds = c_P\frac{dT}{T} - \frac{R}{M}\frac{dP}{P}$.

### Q1
> [!INDICATION]
> $\dot{W} = \delta W/dt$ et $\dot{Q} = \delta Q/dt$ : que valent une énergie divisée par un temps, et une masse divisée par un temps ?

#### Solution
$\dot{W}$ et $\dot{Q}$ sont des puissances : unité le **watt** ($1\ \text{W} = 1\ \text{J}\cdot\text{s}^{-1}$). $D_m$ est un débit massique : unité le **kg·s⁻¹**.

### Q2
> [!INDICATION]
> « Régime stationnaire » signifie que toutes les grandeurs du système, dont sa masse, sont constantes dans le temps. Appliquer le bilan de matière.

#### Solution
$dm/dt = 0$ et $dm/dt = D_{m,A} - D_{m,B}$, donc :

$$\boxed{D_{m,A} = D_{m,B}}$$

### Q3
> [!INDICATION]
> En régime stationnaire, la variation d'énergie du système est nulle : écrire que la somme des débits d'énergie entrants (courant A + $\dot{Q}_e$ + $\dot{W}_e$) égale la somme des débits d'énergie sortants (courant B + $\dot{Q}_s$ + $\dot{W}_s$). Chaque courant de débit massique $D_m$ transporte par unité de masse l'enthalpie $h$, l'énergie cinétique $\omega^2/2$ et l'énergie potentielle $gz$.

#### Solution
$$D_{m,A}\left(h_A + \frac{\omega_A^2}{2} + g z_A\right) + \dot{Q}_e + \dot{W}_e = D_{m,B}\left(h_B + \frac{\omega_B^2}{2} + g z_B\right) + \dot{Q}_s + \dot{W}_s$$

Si l'on néglige les énergies cinétique et potentielle de la matière : $D_{m,A} h_A + \dot{Q}_e + \dot{W}_e = D_{m,B} h_B + \dot{Q}_s + \dot{W}_s$.

> [!METHODE]
> Premier principe en système ouvert : toujours commencer par repérer les courants de matière (avec leur $h + \omega^2/2 + gz$) et les puissances $\dot{Q}$, $\dot{W}$ algébriques, puis écrire « ce qui entre = ce qui sort » en stationnaire.

### Q4
> [!INDICATION]
> Bilan de matière en transitoire : la masse varie de ce qui entre moins ce qui sort.

#### Solution
$$\boxed{\frac{dm(t)}{dt} = D_{m,A} - D_{m,B}}$$

Interprétation : si $D_{m,A} > D_{m,B}$, la masse du système augmente (accumulation) ; si $D_{m,A} < D_{m,B}$, elle diminue.

### Q5
> [!INDICATION]
> Relire (2) : à gauche la dérivée de $U$, à droite une différence de deux débits d'énergie. Que se passe-t-il si le débit entrant dépasse le débit sortant ?

#### Solution
$dU/dt$ = débit d'énergie entrant − débit d'énergie sortant : l'énergie interne augmente quand les apports (matière entrante, $\dot{Q}$, $\dot{W}$ reçus) excèdent les pertes (matière sortante, transferts cédés), et diminue sinon.

### Q6
> [!INDICATION]
> a) Dans quelle limite les interactions entre molécules et leur volume propre deviennent-ils négligeables ? b) Degrés de liberté d'un gaz monoatomique, puis diatomique (3 translations + 2 rotations). c) Quels degrés de liberté internes possède une molécule de CO₂, et pourquoi leur excitation dépend-elle de T (penser à la quantification de l'énergie) ? d) Combiner Mayer et $dU_m = C_{V,m}\,dT$, puis diviser par $M$ pour passer à l'énergie massique.

#### Solution
**a)** Limite des **basses pressions** ($P \to 0$). **b)** Monoatomique : $\boxed{C_{P,m}/R = 5/2}$ ; diatomique : $\boxed{C_{P,m}/R = 7/2}$. **c)** Le CO₂ possède des modes de vibration internes d'énergie quantifiée : tant que $k_B T \ll \hbar\omega$, ils ne sont pas tous excités et s'activent progressivement avec $T$, d'où $C_{P,m}/R = f(T)$. **d)** $dU_m = (C_{P,m} - R)\,dT = R(f(T)-1)\,dT$, puis :

$$\boxed{\frac{du}{dT} = \frac{R}{M}\bigl(f(T) - 1\bigr)}$$

> [!PIEGE]
> Ne pas écrire $dU_m = C_{P,m}\,dT$ : à volume constant c'est $C_{V,m}$, et $C_{P,m} - C_{V,m} = R$ (Mayer) pour un gaz parfait.

### Q7
> [!INDICATION]
> Le système {gaz dans le réservoir} a une seule sortie B ; le réservoir est adiabatique et indéformable, donc $\dot{Q} = 0$ et $\dot{W} = 0$. Appliquer Q4 et l'équation (2) avec un débit d'énergie sortant $D_{m,B}(h + \omega_B^2/2) \approx D_{m,B} h$.

#### Solution
$$\frac{dm(t)}{dt} = -D_{m,B}$$

$$\frac{dU(t)}{dt} = -D_{m,B}\,h(t)$$

### Q8
> [!INDICATION]
> Dériver $U = m u$ (deux termes), éliminer $D_{m,B}$ grâce à $dm/dt = -D_{m,B}$, faire apparaître $h - u = Pv = RT/M$. Puis dériver $u(T)$ par rapport au temps pour passer de $du/dt$ à $dT/dt$ avec le résultat de Q6d.

> [!INDICATION]
> Le membre de droite de (4) contient $dm/dt$ : ne pas chercher à exprimer $D_{m,B}$ tout de suite.

#### Solution
$dU/dt = u\,dm/dt + m\,du/dt = (dm/dt)\,h$, donc $m\,du/dt = (dm/dt)(h-u) = (dm/dt)\,RT/M$ :

$$\boxed{\frac{du}{dt} = \frac{RT}{M\,m}\frac{dm}{dt}}$$

Puis $du/dt = (R/M)(f(T)-1)\,dT/dt$, d'où :

$$\boxed{\bigl(f(T) - 1\bigr)\frac{dT}{dt} = \frac{T}{m}\frac{dm}{dt}}$$

> [!METHODE]
> Pour un système ouvert à une sortie, la combinaison $U = mu$ + bilans est le ressort standard : elle fait apparaître $h - u = Pv$, qui n'est que $RT/M$ pour un gaz parfait.

### Q9
> [!INDICATION]
> $D_{m,B}$ = débit volumique $\omega_B\Omega$ × masse volumique $\rho_B$ ; exprimer $\rho_B$ avec l'équation d'état du gaz parfait en sortie ($P_{ext}$, $T_B$).

#### Solution
$$\boxed{D_{m,B} = \frac{\Omega\,\omega_B\,M\,P_{ext}}{R\,T_B}}$$

### Q10
> [!INDICATION]
> Appliquer (1) à l'orifice : stationnaire, adiabatique, sans pièce mobile, vitesse d'entrée nulle. Il reste $h = h_B + \omega_B^2/2$. Exprimer $h - h_B$ comme l'intégrale de $c_P = (R/M)f(T)$ entre $T_B$ et $T$.

#### Solution
$$\frac{\omega_B^2}{2} = h - h_B = \frac{R}{M}\int_{T_B}^{T} f(T')\,dT'$$

$$\boxed{\omega_B = \sqrt{\frac{2R}{M}\int_{T_B}^{T} f(T')\,dT'}}$$

> [!PIEGE]
> Les bornes d'intégration : l'enthalpie croît de l'aval ($T_B$) vers l'amont ($T$), d'où $\int_{T_B}^{T}$ et non l'inverse.

### Q11
> [!INDICATION]
> a) Adiabatique + réversible : que vaut $ds = \delta q_{\text{rév}}/T$ ? b) Partir de $dh = T\,ds + v\,dP$ avec $dh = c_P\,dT$ et $v = RT/(MP)$. Écrire $s_B - s = 0$ entre $(T,P)$ et $(T_B, P_{ext})$, puis remplacer $P$ par $mRT/(MV)$.

#### Solution
**a)** $ds = 0$ : écoulement **isentropique**. **b)** $ds = \frac{R}{M}\left(f(T)\frac{dT}{T} - \frac{dP}{P}\right)$, donc :

$$\boxed{\int_T^{T_B} \frac{f(T')}{T'}\,dT' + \ln\frac{mRT}{MV P_{ext}} = 0}$$

## Partie II — Modélisation de la fuite d'un réservoir : traitement numérique

Cette partie met en œuvre le modèle (10)–(11). **Rappels de cours** : méthode des rectangles à gauche, $\int_a^b g(t)\,dt \approx \Delta t\sum_{k=0}^{N-1} g(t_k)$ avec $\Delta t = (b-a)/N$ ; méthode de Newton pour $F(x) = 0$ : $x_{k+1} = x_k - F(x_k)/F'(x_k)$, arrêt quand $|F(x_k)|$ est inférieur à la tolérance ; schéma d'Euler (généralisé à un vecteur) : $y(t+\Delta t) = y(t) + f(t, y(t))\,\Delta t$. Données : $R = 8{,}3144\ \text{J·mol}^{-1}\text{·K}^{-1}$, $M = 44\cdot 10^{-3}\ \text{kg/mol}$, $P_{ext} = 1{,}01\cdot 10^5$ Pa, $V = 1\ \text{m}^3$, $\Omega = 10^{-4}\ \text{m}^2$, $A_1 = 8{,}303$, $A_2 = -2\,810$, $A_3 = 485{,}6$, $T(0) = 473{,}15$ K, $m(0) = 11{,}0$ kg.

### Q12
> [!INDICATION]
> a) Primitive de $A_1 + A_2/(T+A_3)$ : $A_1 T + A_2\ln(T+A_3)$. b) Attention : `integ2` porte sur $f(T)/T$, pas sur $f(T)$. Méthode des rectangles à 100 sous-intervalles, `np.arange` pour les bornes.

#### Solution
**a)**

```python
def integ1(T1, T2):
    # intégrale analytique de f(T) = A1 + A2/(T + A3) entre T1 et T2
    A1 = 8.303; A2 = -2810.; A3 = 485.6
    return A1*(T2 - T1) + A2*np.log((T2 + A3)/(T1 + A3))
```

**b)**

```python
def integ2(T1, T2):
    # intégrale numérique de f(T)/T, rectangles, 100 sous-intervalles
    A1 = 8.303; A2 = -2810.; A3 = 485.6
    N = 100
    dT = (T2 - T1)/N
    T = T1 + dT*np.arange(N)
    return np.sum((A1 + A2/(T + A3))/T)*dT
```

### Q13
> [!INDICATION]
> Poser $F(T_B) = \int_T^{T_B} f(t)/t\,dt + \ln(mRT/(MVP_{ext}))$. La dérivée par rapport à $T_B$ ne porte que sur la borne supérieure : $F'(T_B) = f(T_B)/T_B$. L'intégrale se calcule avec `integ2` (c'est pourquoi Q12b portait sur $f(T)/T$).

> [!INDICATION]
> [instruction1] initialise le résidu pour entrer dans la boucle `while` ; [instruction2] calcule $F(T_B)$ ; [instruction3] calcule $F'(T_B)$ ; [instruction4] met à jour le résidu après l'itération.

#### Solution
- **[instruction1]** : `residu = 1.` ;
- **[instruction2]** : `eq = integ2(T, TB) + np.log(m*R*T/(Mw*Volume*Pext))` ;
- **[instruction3]** : `deq = (A1 + A2/(TB + A3))/TB` ;
- **[instruction4]** : `residu = abs(eq)`.

Justification : itération de Newton $T_B \leftarrow T_B - F(T_B)/F'(T_B)$ ; arrêt quand $|F(T_B)| < 10^{-10}$.

> [!METHODE]
> Pour Newton sur une équation à une inconnue : définir $F$, calculer $F'$ analytiquement quand c'est possible (ici la dérivée de l'intégrale ne dépend que de la borne supérieure, théorème fondamental).

### Q14
> [!INDICATION]
> Le système (10) s'écrit $dT/dt = \frac{T}{m(f(T)-1)}\frac{dm}{dt}$ et $dm/dt = -\frac{\Omega P_{ext}}{R T_B} M \omega_B$, avec $\omega_B$ donné par (7) et $T_B$ par `chercheTB(T, m)`. Initialiser $t, T, m$ ; boucler tant que $t < 10$ s ; à chaque pas appeler `chercheTB`, calculer les deux dérivées, appliquer Euler, incrémenter $t$ de $\Delta t = 0{,}10$ s.

#### Solution
```text
DEBUT
  t  <- 0 ;  T <- T0 = 473,15 K ;  m <- m0 = 11,0 kg
  stocker (t, T, m, P = m*R*T/(M*V))
  TANT QUE t < 10 s FAIRE
    TB     <- chercheTB(T, m)
    omegaB <- sqrt( (2*R/M) * integ1(TB, T) )
    dm/dt  <- -(Omega*Pext/(R*TB)) * M * omegaB
    dT/dt  <- ( T / (m*(f(T) - 1)) ) * dm/dt
    T <- T + (dT/dt)*dt ;  m <- m + (dm/dt)*dt ;  t <- t + dt
    P <- m*R*T/(M*V) ;  stocker (t, T, m, P)
  FIN TANT QUE
FIN
```

Critère d'arrêt : $t \geq 10$ s. Initialisation : $T = T_0$, $m = m_0$, $t = 0$.

### Q15
> [!INDICATION]
> Traduire le logigramme de Q14 : une boucle `while t < tmax`, les appels à `chercheTB`, `integ1`, le calcul de $\omega_B$, des deux dérivées, puis la mise à jour d'Euler. Stocker les listes pour un tracé ultérieur.

#### Solution
```python
import numpy as np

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
> [!INDICATION]
> Regarder l'équation (6) : le débit s'annule quand plus rien ne pousse le gaz à travers l'orifice, c'est-à-dire à l'équilibre mécanique $P = P_{ext}$. Exprimer cette condition avec $P = mRT/(MV)$.

#### Solution
La fuite s'arrête quand $P = P_{ext}$ :

$$\boxed{m\,T = \frac{MVP_{ext}}{R} \approx 5{,}35\cdot 10^{2}\ \text{kg·K}}$$

(aucun débit ne peut plus s'établir ; à ce moment $T_B = T$).

## Partie III — Développement de corrélations pour la capacité thermique molaire du CO₂

Cette partie ajuste deux modèles de $f(T) = C_{P,m}/R$ aux 6 mesures du tableau 1 (fichier `cP.txt` : colonnes température en K et $C_{P,m}/R$). **Rappels de cours** : moindres carrés — minimiser $f_{obj}(a) = \sum_i (f_{\text{modèle}}(T_i; a) - y_i)^2$ ; extremum : gradient nul $\partial f_{obj}/\partial A_j = 2\sum_i \delta_i\,\partial f_i/\partial A_j$ ; méthode de Newton en dimension $n$ : $a^{(k+1)} = a^{(k)} - H^{-1} f'$ avec $H$ hessienne ; minimum local : $H$ semi-définie positive (valeurs propres $\geq 0$). Interpolation polynomiale : un polynôme de degré $n$ passant par $N$ points a $n = N - 1$, et le système s'écrit $y = M b$ avec $M$ matrice de Vandermonde, d'où $b = M^{-1}y$. Lecture de fichier : `np.loadtxt('cP.txt', delimiter=' ', usecols=[k])`.

### Q17
> [!INDICATION]
> Décrire une technique connue : calorimètre adiabatique + résistance chauffante alimentée sous $U$, $I$ (méthode électrique), ou méthode des mélanges. Pour un gaz : montage à écoulement permanent de débit $D_m$. Le premier principe en régime permanent donne la puissance thermique = débit d'enthalpie.

#### Solution
**Méthode électrique à écoulement permanent.** Schéma :

```text
        ┌────────────────────────────┐
        │   enceinte adiabatique     │
 gaz →  │   ┌────┐    sonde de T    │  → gaz
  Dm    │   │ R  │ ← alimentation   │   Dm
        │   └────┘    U, I          │
        └────────────────────────────┘
```

La résistance fournit $P = UI$ ; en régime permanent, $UI = D_m c_P (T_s - T_e)$ (à la capacité de l'enceinte près, étalonnée à vide), d'où :

$$\boxed{c_P = \frac{UI}{D_m\,(T_s - T_e)}}$$

### Q18
> [!INDICATION]
> Exprimer $[R]$ à partir de l'équation des gaz parfaits $PV = nRT$ : $[R] = [P][V]/([n][T])$.

#### Solution
$[C_{P,m}] = \mathrm{J\cdot K^{-1}\cdot mol^{-1}}$ et $[R] = \mathrm{Pa\cdot m^3\cdot mol^{-1}\cdot K^{-1}} = \mathrm{J\cdot K^{-1}\cdot mol^{-1}}$ :

$$\left[\frac{C_{P,m}}{R}\right] = 1$$

Le rapport est **sans dimension**.

### Q19
> [!INDICATION]
> `np.loadtxt` avec `usecols=[0]` puis `usecols=[1]` ; le nombre de points est la longueur du tableau.

#### Solution
```python
temp = np.loadtxt('cP.txt', delimiter=' ', usecols=[0])
CpR_exp = np.loadtxt('cP.txt', delimiter=' ', usecols=[1])
Nexp = len(temp)            # ou temp.size
```

### Q20
> [!INDICATION]
> Que se passerait-il si l'on sommavai les écarts sans les élever au carré (penser à deux écarts $+5$ et $-5$) ?

#### Solution
La somme des carrés empêche les écarts de signes opposés de se compenser, pénalise davantage les grands écarts, et fournit une fonction objectif positive, dérivable, nulle si et seulement si tous les écarts sont nuls.

### Q21
> [!INDICATION]
> `delta` renvoie le vecteur des $\delta_i = f_{\text{modèle 1}}(T_i) - (C_{P,m}/R)_{exp,i}$ ; avec numpy, le calcul se fait en une ligne sur tout le tableau `temp`.

#### Solution
```python
def delta(vecA, temp, CpR_exp):
    A1 = vecA[0]; A2 = vecA[1]; A3 = vecA[2]
    fmodele = A1 + A2/(temp + A3)
    return fmodele - CpR_exp
```

### Q22
> [!INDICATION]
> $f_{obj} = \sum_i \delta_i^2$ : utiliser `delta` puis `np.sum(...**2)`.

#### Solution
```python
def fobj(vecA, temp, CpR_exp):
    d = delta(vecA, temp, CpR_exp)
    return np.sum(d**2)
```

### Q23
> [!INDICATION]
> Dériver $A_1 + A_2/(T+A_3)$ par rapport à chaque coefficient, à $T$ fixé. Pour $A_3$, c'est une dérivée de $1/(T+A_3)$.

#### Solution
$$\frac{\partial f_{\text{modèle 1}}}{\partial A_1} = 1$$

$$\frac{\partial f_{\text{modèle 1}}}{\partial A_2} = \frac{1}{T + A_3}$$

$$\frac{\partial f_{\text{modèle 1}}}{\partial A_3} = -\frac{A_2}{(T + A_3)^2}$$

### Q24
> [!INDICATION]
> Dériver $\sum_i \delta_i^2$ : la dérivée de $\delta_i^2$ est $2\delta_i\,\partial f_i/\partial A_j$ (les $y_i$ ne dépendent pas de $a$). Remplacer $\partial f_i/\partial A_j$ par les résultats de Q23.

#### Solution
$$\frac{\partial f_{obj}}{\partial A_1} = 2\sum_{i=1}^{N_{exp}} \delta_i$$

$$\frac{\partial f_{obj}}{\partial A_2} = 2\sum_{i=1}^{N_{exp}} \frac{\delta_i}{T_i + A_3}$$

$$\frac{\partial f_{obj}}{\partial A_3} = -2A_2\sum_{i=1}^{N_{exp}} \frac{\delta_i}{(T_i + A_3)^2}$$

### Q25
> [!INDICATION]
> Assembler le gradient dans un tableau `np.zeros(3)` ; réutiliser `delta` et les formules de Q24 (opérations vectorielles sur `temp`).

#### Solution
```python
def deriv_fobj(vecA, temp, CpR_exp):
    A1 = vecA[0]; A2 = vecA[1]; A3 = vecA[2]
    d = delta(vecA, temp, CpR_exp)
    grad = np.zeros(3)
    grad[0] = 2*np.sum(d)
    grad[1] = 2*np.sum(d/(temp + A3))
    grad[2] = -2*A2*np.sum(d/(temp + A3)**2)
    return grad
```

### Q26
> [!INDICATION]
> Appliquer (22) : pour chaque composante $i$, augmenter `vecA[i]` de $\epsilon = 10^{-5}$, recalculer le gradient avec `deriv_fobj`, et former la ligne $H[i,:] = (f'(a+\epsilon e_i) - f'(a))/\epsilon$. Boucle `for i in range(3)`.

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

### Q27
> [!INDICATION]
> Schéma (20) : $a \leftarrow a - H^{-1} f'$. En Python, résoudre $H\,da = f'$ plutôt qu'inverser : `np.linalg.solve(H, grad)`. Point de départ $a^{(0)} = (5\,;\,-1000\,;\,500)$. Critère d'arrêt : norme du déplacement (ou du gradient) inférieure à un seuil, ex. $10^{-8}$.

> [!INDICATION]
> Justifier le critère : quand $\|\Delta a\|$ devient négligeable, le point n'évolue plus et le gradient est quasi nul — on est parvenu à l'extremum.

#### Solution
```python
a = np.array([5., -1000., 500.])
ecart = 1.
while ecart > 1e-8:
    grad = deriv_fobj(a, temp, CpR_exp)
    H = hessienne_fobj(a, temp, CpR_exp)
    da = np.linalg.solve(H, grad)         # H^{-1} f'
    a = a - da
    ecart = np.linalg.norm(da)
a_etoile = a
```

> [!METHODE]
> En pratique, `np.linalg.solve(H, grad)` est préférable à `np.linalg.inv(H) @ grad` : plus stable et plus rapide que l'inversion explicite.

### Q28
> [!INDICATION]
> Valeur propre minimale via `np.linalg.eig(H)[0]` (tuple : valeurs propres en premier) ; renvoyer 0 si elle est $\geq 0$, 1 sinon.

#### Solution
```python
def test_minimum(H):
    val_propres = np.linalg.eig(H)[0]
    if np.min(val_propres) >= 0:
        return 0
    else:
        return 1
```

### Q29
> [!INDICATION]
> Compter les coefficients d'un polynôme de degré $n$ et les égaler au nombre de points à interpoler exactement.

#### Solution
$n + 1 = 6$, donc $\boxed{n = 5}$.

### Q30
> [!INDICATION]
> Écrire, pour chaque point $i$, que le polynôme évalué en $T_{r,i} = T_i/T_c$ vaut la mesure : $\sum_{j=0}^{n} B_j T_{r,i}^j = y_i$.

#### Solution
$$\sum_{j=0}^{5} B_j\,T_{r,i}^{\,j} = \left(\frac{C_{P,m}}{R}\right)_{exp,i} \qquad (1 \le i \le 6)$$

### Q31
> [!INDICATION]
> Le système est linéaire en les $B_j$ : identifier $y_{exp}$, $b$ et la matrice $M$ dont la ligne $i$ est $(1, T_{r,i}, T_{r,i}^2, \dots, T_{r,i}^5)$ — matrice de Vandermonde.

#### Solution
$$M = \begin{pmatrix}
1 & T_{r,1} & T_{r,1}^2 & T_{r,1}^3 & T_{r,1}^4 & T_{r,1}^5 \\
1 & T_{r,2} & T_{r,2}^2 & T_{r,2}^3 & T_{r,2}^4 & T_{r,2}^5 \\
1 & T_{r,3} & T_{r,3}^2 & T_{r,3}^3 & T_{r,3}^4 & T_{r,3}^5 \\
1 & T_{r,4} & T_{r,4}^2 & T_{r,4}^3 & T_{r,4}^4 & T_{r,4}^5 \\
1 & T_{r,5} & T_{r,5}^2 & T_{r,5}^3 & T_{r,5}^4 & T_{r,5}^5 \\
1 & T_{r,6} & T_{r,6}^2 & T_{r,6}^3 & T_{r,6}^4 & T_{r,6}^5
\end{pmatrix}, \qquad M_{ij} = T_{r,i}^{\,j-1}, \qquad y_{exp} = M\,b$$

### Q32
> [!INDICATION]
> Le système $y_{exp} = M b$ étant carré et inversible : quelle opération matricielle isole $b$ ?

#### Solution
$$\boxed{b = M^{-1}\,y_{exp}}$$

soit `np.linalg.solve(M, yexp)` (préférable à `np.linalg.inv(M)` suivi d'un produit).

### Q33
> [!INDICATION]
> `plt.plot(x, y, 'o')` pour les points, `'--'` pour le modèle 1, `'-'` pour le modèle 2 ; abscisses de tracé : `np.linspace(100, 4000, 500)`. Le modèle 2 s'évalue par une boucle sur les 6 coefficients (ou `np.polyval` avec les coefficients inversés).

#### Solution
```python
import matplotlib.pyplot as plt
Tc = 304.21
T_trace = np.linspace(100., 4000., 500)
f1 = vecA[0] + vecA[1]/(T_trace + vecA[2])
f2 = np.zeros_like(T_trace)
for j in range(6):
    f2 = f2 + vecB[j]*(T_trace/Tc)**j
plt.plot(temp, CpR_exp, 'o', label='Expérience')
plt.plot(T_trace, f1, '--', label='Modèle 1')
plt.plot(T_trace, f2, '-', label='Modèle 2')
plt.title('Evolution de C_P,m/R avec T')
plt.xlabel('T (K)'); plt.ylabel('C_P,m/R')
plt.legend(); plt.show()
```

### Q34
> [!INDICATION]
> Sur la figure 4 : le modèle 1 est-il exact sur les points ? Le modèle 2 passe-t-il exactement par les points, et que fait-il entre les points et hors de la plage ? Réfléchir à l'effet d'une petite incertitude de mesure sur un polynôme de degré 5 interpolateur (surapprentissage) et sur un modèle à 3 paramètres.

#### Solution
Le **modèle 1** suit la tendance monotone croissante avec un comportement asymptotique raisonnable ($f \to A_1$), sans passer exactement par les points. Le **modèle 2** passe exactement par les 6 points mais oscille entre eux (phénomène de Runge) et diverge hors de $[100\,;\,4000]$ K ; très sensible aux incertitudes expérimentales, il surapprend le bruit de mesure. On retiendrait le **modèle 1**, plus parcimonieux et robuste.

> [!METHODE]
> Règle générale de modélisation : un modèle avec peu de paramètres ajusté par moindres carrés est plus robuste qu'un interpolateur exact, qui colle au bruit de mesure et extrapole mal.

## Bilan

**Méthodes à retenir**

- **Bilans en système ouvert** : bilan de matière d'abord, puis premier principe sous forme de débits d'énergie ; en stationnaire « entrant = sortant » (Q1–Q5). Pour un réservoir en fuite adiabatique : $dU/dt = -D_{m,B}h$ avec $U = mu$, ce qui donne $[f(T)-1]\,dT/dt = (T/m)\,dm/dt$ (Q7–Q8).
- **Écoulement à travers un orifice** : $D_{m,B} = \Omega\omega_B M P_{ext}/(R T_B)$, $\omega_B = \sqrt{(2R/M)\int_{T_B}^{T} f\,dT}$ ; réversible + adiabatique = isentropique, d'où l'équation implicite $\int_T^{T_B} f(T)/T\,dT + \ln(mRT/(MVP_{ext})) = 0$ (Q9–Q11).
- **Intégration numérique** : primitive analytique quand elle existe (`integ1`), rectangles à $N$ sous-intervalles sinon (`integ2`) (Q12) ; Newton $x \leftarrow x - F/F'$ avec critère $|F| <$ tolérance (Q13) ; Euler généralisé à pas fixe sur le système couplé (Q14–Q15).
- **Arrêt physique de la fuite** : équilibre mécanique $P = P_{ext}$, soit $mT = MVP_{ext}/R \approx 535\ \text{kg·K}$ (Q16).
- **Moindres carrés** : $f_{obj} = \sum\delta_i^2$, gradient $2\sum\delta_i\,\partial f_i/\partial A_j$, hessienne par différences finies, Newton $a \leftarrow a - H^{-1}f'$, test du minimum par les valeurs propres de $H$ (Q20–Q28).
- **Interpolation polynomiale** : degré $n = N-1$, matrice de Vandermonde, $b = M^{-1}y$ ; à réserver à l'interpolation stricte, pas à la corrélation de mesures bruitées (Q29–Q34).

**Pré-requis à revoir** : premier principe en système ouvert (stationnaire et transitoire), gaz parfait (Mayer, entropie, équation d'état), écoulements adiabatiques, schéma d'Euler et méthode de Newton, calcul matriciel (`numpy`), optimisation (gradient, hessienne, valeurs propres), interpolation de Vandermonde.

**Questions classiques transposables** : Q3 (premier principe système ouvert), Q8 (dérivation de $U = mu$), Q10 (enthalpie et vitesse de sortie), Q11 (isentropique d'un gaz parfait), Q13 (Newton sur équation implicite), Q14–Q15 (Euler généralisé en Python), Q24 (gradient des moindres carrés), Q26–Q27 (hessienne et Newton multidimensionnel), Q31–Q32 (Vandermonde et inversion), Q34 (choix de modèle et incertitudes).

**Limites** : figures 1 à 3 illisibles dans la source texte — méthodes données, réponses déductibles du texte, aucune valeur inventée ; la revue détaille ces points.
