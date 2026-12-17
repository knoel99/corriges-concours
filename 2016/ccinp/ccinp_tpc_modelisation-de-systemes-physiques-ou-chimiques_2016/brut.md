# CCINP TPC — Modélisation de systèmes physiques ou chimiques 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/d32ddcf201300e8eb63d2d84da0845d580c67903#diff-513e4b5d45ff4b64bf8961ed77f6d8d54912393f6eeb314390a78938e4e8dc1c) |

## Présentation du sujet

Épreuve spécifique de Modélisation, filière TPC, concours CCINP, session 2016 (jeudi 5 mai, 8 h – 12 h, calculatrices autorisées, 16 pages). Le sujet porte sur la **détermination du coefficient (conductance) de transfert $k_L$ d'un polluant A d'une phase gazeuse vers un solvant liquide** (unité m.s⁻¹), paramètre nécessaire au dimensionnement des colonnes d'absorption industrielle. On utilise pour cela un **réacteur biphasique gaz-liquide de laboratoire**, isotherme, alimenté par un débit variable de A ajusté pour maintenir la pression de la phase gazeuse constante ; comme A est seul en phase gazeuse, $P_A = P_A^* = 1{,}0$ bar (loi de Dalton). On enregistre le débit molaire $F_A$ de A entrant dans le réacteur en fonction du temps.

Deux expériences sont modélisées puis ajustées sur les données du fichier « data.txt » (colonne 1 : temps $t$ en s ; colonne 2 : $F_{A,exp1}$, expérience 1 sans réaction ; colonne 3 : $F_{A,exp2}$, expérience 2 avec réactif B) :

- **expérience 1** : absorption physique seule → le produit $k_L a$, où $a$ est l'aire interfaciale gaz-liquide par unité de volume de liquide (m².m⁻³) ;
- **expérience 2** : absorption avec réaction chimique en phase liquide, $\mathrm{A} + \mathrm{B} \to$ produits (ordre 1 par rapport à A et à B) → $a$ et $k_L$ séparément.

Données : constante de Henry de A $H = 26{,}0$ bar.L.mol⁻¹ ; $P_A = P_A^* = 1{,}0$ bar ; $C_{B0} = 1000{,}0$ mol.m⁻³ ; diffusivité de A dans le liquide $D_A = 1{,}83\times10^{-9}$ m².s⁻¹ ; constante cinétique $k = 0{,}10$ m³.mol⁻¹.s⁻¹. Valeurs optimisées données par l'énoncé : $(k_L a)_{opt} = 5{,}0\times10^{-3}$ s⁻¹ (Q3.4) et $a_{opt} = 10{,}0$ m².m⁻³ (Q3.11).

Découpage : **partie II** (modélisation par bilans de matière : Q1.1 à Q2.7) ; **partie III** (traitement numérique en Python ou Scilab, au choix mais un seul langage : chargement des données, moindres carrés, Nelder-Mead, tri par sélection, méthode d'Euler, intégration par les trapèzes : Q3.1 à Q3.15). Notations de l'énoncé : $k_L$ conductance de transfert, $a$ aire interfaciale volumique, $C_A$ et $C_A^*$ concentrations de A en phase liquide et à l'interface, $V_{liq}$ volume de la phase liquide, $F_A$ débit molaire entrant de A, $C_B$ concentration de B, $r_{app}$ vitesse apparente de réaction, $t$ temps.

**Données lues sur les figures et le tableau** : le volume de la phase liquide, $V_{liq} = 1{,}0$ L $= 1{,}0\times10^{-3}$ m³, n'est donné que sur les figures 2 et 5 ; le tableau 1 ne montre que les six premières lignes de « data.txt » (une mesure toutes les 10 s à partir de $t = 0$). L'énoncé numérote les mesures de 1 à $n$ ; en Python, elles portent les indices 0 à $n-1$, et la mesure d'indice $i$ est faite à l'instant $i\,\Delta t_{exp}$.

## Partie II — Modélisation des phénomènes

**II.1 — Cas où le solvant ne contient pas le réactif B.** Le transfert de A à l'interface est régi par la diffusion dans la couche limite ; à l'interface, la loi de Henry relie $P_A^*$ et $C_A^*$.

### Q1.1
#### Solution
La loi de Henry s'écrit, par analyse dimensionnelle avec $H$ en bar.L.mol⁻¹ (bar = bar.L.mol⁻¹ × mol.L⁻¹) :

$$
P_A^* = H\,C_A^*
$$

$$
C_A^* = \frac{P_A^*}{H} = \frac{1{,}0\ \text{bar}}{26{,}0\ \text{bar.L.mol}^{-1}} = 3{,}85\times10^{-2}\ \text{mol.L}^{-1}
$$

Comme $1\ \text{mol.L}^{-1} = 10^{3}\ \text{mol.m}^{-3}$ :

$$
\boxed{C_A^* = \frac{10^{3} \times 1{,}0}{26{,}0} \approx 38{,}5\ \text{mol.m}^{-3}}
$$

### Q1.2
#### Solution
Dimensions des facteurs : $k_L$ en m.s⁻¹, $a$ en m².m⁻³, $(C_A^* - C_A)$ en mol.m⁻³, $V_{liq}$ en m³.

$$
[k_L\,a\,(C_A^*-C_A)\,V_{liq}] = \text{m.s}^{-1} \times \text{m}^{2}.\text{m}^{-3} \times \text{mol.m}^{-3} \times \text{m}^{3}
$$

$$
[k_L\,a\,(C_A^*-C_A)\,V_{liq}] = \text{mol.s}^{-1}
$$

**L'expression $k_L\,a\,(C_A^*-C_A)\,V_{liq}$ est bien homogène à un débit molaire.**

### Q1.3
#### Solution
À $t = 0$, $C_A = 0 < C_A^*$, donc le terme $k_L\,a\,(C_A^*-C_A)\,V_{liq}$ est **positif** : A pénètre dans le solvant et $C_A$ **croît au cours du temps**. Lorsque $C_A$ se rapproche de $C_A^*$, le terme tend vers 0 : la croissance ralentit et $C_A$ tend asymptotiquement vers $C_A^*$.

### Q1.4
#### Solution
La phase gazeuse est un réacteur ouvert parfaitement agité, en régime permanent, sans réaction et sans accumulation. Le bilan de matière sur A s'écrit entrée = sortie :

$$
F_A - F_A^* = 0
$$

- **terme d'entrée** : $F_A$, débit molaire de A entrant dans le réacteur (ajusté pour maintenir $P_A$ constante) ;
- **terme de sortie** : $F_A^*$, débit molaire de A quittant la phase gazeuse à travers l'interface vers le liquide.

$$
\boxed{F_A = F_A^*}
$$

### Q1.5
#### Solution
La phase liquide est un réacteur semi-fermé parfaitement agité, en régime transitoire : accumulation = entrée. Avec $n_A = C_A V_{liq}$ :

$$
\frac{d(C_A V_{liq})}{dt} = F_A^* = k_L\,a\,(C_A^*-C_A)\,V_{liq}
$$

- **terme d'entrée** : $F_A^* = k_L\,a\,(C_A^*-C_A)\,V_{liq}$ (transfert à l'interface) ;
- **terme d'accumulation** : $\dfrac{d(C_A V_{liq})}{dt}$.

### Q1.6
#### Solution
Le volume $V_{liq}$ étant constant, il se simplifie :

$$
V_{liq}\frac{dC_A}{dt} = k_L\,a\,(C_A^*-C_A)\,V_{liq}
$$

$$
\boxed{\frac{dC_A}{dt} = k_L\,a\,(C_A^* - C_A)}
$$

### Q1.7
#### Solution
Changement de variable $u = C_A^* - C_A$, donc $du/dt = -dC_A/dt$ :

$$
\frac{du}{dt} = -k_L\,a\,u
$$

$$
u(0) = C_A^* - C_A(0) = C_A^*
$$

Équation linéaire du premier ordre : $u(t) = C_A^* e^{-k_L a t}$, d'où :

$$
\boxed{C_A(t) = C_A^*\left(1 - e^{-k_L a t}\right)}
$$

### Q1.8
#### Solution
L'expression de $C_A(t)$ est celle de Q1.7 :

$$
C_A(t) = C_A^*\left(1 - e^{-k_L a t}\right)
$$

Vérification : $C_A(0) = 0$ ; $\dfrac{dC_A}{dt} = k_L a C_A^* e^{-k_L a t} > 0$ tant que $C_A < C_A^*$ : $C_A$ croît de 0 vers $C_A^*$, conformément à Q1.3 (terme de transfert positif).

### Q1.9
#### Solution
En régime permanent, $F_A = F_A^* = k_L\,a\,(C_A^*-C_A)\,V_{liq}$. Avec le $C_A(t)$ de Q1.8 :

$$
F_A(t) = k_L\,a\,V_{liq}\left(C_A^* - C_A(t)\right)
$$

$$
\boxed{F_A(t) = k_L\,a\,V_{liq}\,C_A^*\,e^{-k_L a t}}
$$

Homogénéité : $k_L a V_{liq} C_A^*$ est en mol.s⁻¹ (Q1.2) et l'argument $-k_L a t$ de l'exponentielle est sans dimension (s⁻¹ × s).

### Q1.10
#### Solution
Quand $t \to \infty$, l'exponentielle tend vers 0 :

$$
\boxed{\lim_{t\to\infty} F_A(t) = 0}
$$

$$
\boxed{\lim_{t\to\infty} C_A(t) = C_A^*}
$$

À l'équilibre, $C_A = C_A^*$ (loi de Henry satisfaite) : il n'y a plus de force motrice de transfert, le débit d'entrée s'annule.

**II.2 — Cas où le réactif B est présent dans le solvant.** Réaction $\mathrm{A} + \mathrm{B} \to$ produits en phase liquide, $C_{B0} = 1000{,}0$ mol.m⁻³, $C_A(0) = 0$. La vitesse apparente de la réaction, impactée par la diffusion de A dans la couche limite, est :

$$
r_{app} = a\,C_A^*\sqrt{D_A\,k\,C_B}
$$

### Q2.1
#### Solution
**Non, le bilan sur la phase gazeuse n'est pas modifié.** La réaction chimique a lieu uniquement en phase liquide et B ne passe pas en phase gazeuse ; en phase gazeuse, A ne fait que transiter (pas de réaction, régime permanent, pas d'accumulation), donc toujours :

$$
F_A = F_A^*
$$

### Q2.2
#### Solution
Dimension de chaque facteur : $[a] = \text{m}^{2}.\text{m}^{-3} = \text{m}^{-1}$ ; $[C_A^*] = \text{mol.m}^{-3}$ ; et

$$
[D_A\,k\,C_B] = \text{m}^{2}.\text{s}^{-1} \times \text{m}^{3}.\text{mol}^{-1}.\text{s}^{-1} \times \text{mol.m}^{-3} = \text{m}^{2}.\text{s}^{-2}
$$

$$
\left[\sqrt{D_A k C_B}\right] = \text{m.s}^{-1}
$$

$$
[r_{app}] = \text{m}^{-1} \times \text{mol.m}^{-3} \times \text{m.s}^{-1} = \text{mol.m}^{-3}.\text{s}^{-1}
$$

**Dimension de $r_{app}$ : quantité de matière par unité de volume et de temps ($N\,L^{-3}\,T^{-1}$). Unité SI : mol·m⁻³·s⁻¹** (c'est une vitesse volumique de réaction).

### Q2.3
#### Solution
Le bilan sur A en phase liquide comporte maintenant un terme de consommation par la réaction (signe **négatif**) :

$$
\frac{d(C_A V_{liq})}{dt} = k_L\,a\,(C_A^*-C_A)\,V_{liq} - r_{app}\,V_{liq}
$$

### Q2.4
#### Solution
$V_{liq}$ constant, il se simplifie :

$$
\boxed{\frac{dC_A}{dt} = k_L\,a\,(C_A^* - C_A) - r_{app}}
$$

### Q2.5
#### Solution
B est dans un réacteur fermé parfaitement agité : pas d'entrée ni de sortie de B ; B est consommé par la réaction (stœchiométrie 1:1 avec A) :

$$
\frac{d(C_B V_{liq})}{dt} = -r_{app}\,V_{liq}
$$

### Q2.6
#### Solution
$V_{liq}$ constant :

$$
\boxed{\frac{dC_B}{dt} = -r_{app}}
$$

### Q2.7
#### Solution
Avec $r_{app} = a\,C_A^*\sqrt{D_A k C_B}$, le système de deux EDO s'écrit :

$$
\boxed{\frac{dC_A}{dt} = k_L\,a\,(C_A^* - C_A) - a\,C_A^*\sqrt{D_A\,k\,C_B}}
$$

$$
\boxed{\frac{dC_B}{dt} = -a\,C_A^*\sqrt{D_A\,k\,C_B}}
$$

Conditions initiales : $C_A(0) = 0$ et $C_B(0) = C_{B0} = 1000{,}0$ mol.m⁻³.

## Partie III — Traitement numérique des données expérimentales

On choisit le **langage Python** (le sujet impose un seul langage au choix parmi Python et Scilab). Constantes utiles :

```python
import numpy as np
import matplotlib.pyplot as plt

C_Aetoile = 1000*1.0/26.0   # mol.m-3, concentration de A a l'interface (Q1.1) : 38,5
V_liq = 1.0e-3                # m3, volume de la phase liquide : 1,0 litre (figures 2 et 5)
C_B0 = 1000.0               # mol.m-3, concentration initiale de B (exp. 2)
D_A = 1.83e-9               # m2.s-1, diffusivite de A dans le liquide
k = 0.10                    # m3.mol-1.s-1, constante cinetique vraie
kla_opt = 5.0e-3            # s-1, (k_L a)_opt donne par l'enonce (Q3.4)
a_opt = 10.0                # m2.m-3, a_opt donne par l'enonce (Q3.11)
```

**III.1 — Détermination du produit $k_L a$ (expérience 1, absorption physique).**

### Q3.1.a
#### Solution
```python
data = np.loadtxt('data.txt', delimiter=' ')   # tableau de n lignes et 3 colonnes
t_exp   = data[:, 0]      # temps (s)
Fa_exp1 = data[:, 1]      # debit molaire experimental, experience 1 (mol.s-1)
Fa_exp2 = data[:, 2]      # debit molaire experimental, experience 2 (mol.s-1)
n = len(t_exp)            # nombre de points experimentaux
```

### Q3.1.b
#### Solution
```python
plt.plot(t_exp, Fa_exp1, 'o')
plt.xlabel('t (s)')
plt.ylabel('F_A (mol.s-1)')
plt.title('Absorption physique seule (experience 1)')
plt.show()
```

### Q3.2
#### Solution
Le modèle de Q1.9 donne $F_{A,th}(t) = (k_L a)\,V_{liq}\,C_A^*\,e^{-(k_L a)t}$ (notation formelle $F_{A,th}(t, k_L a)$ si l'expression de Q1.9 n'a pas été trouvée). La somme des moindres carrés est $S(k_L a) = \sum_{i=1}^{n} \left(F_{A,i}^{exp1} - F_{A,i}^{th}(k_L a)\right)^2$ :

```python
def smc(kla, t_exp, Fa_exp1):
    # modele de Q1.9 : F_A,th = kla * V_liq * C_A* * exp(-kla*t)
    Fa_th = kla * V_liq * C_Aetoile * np.exp(-kla * t_exp)
    S = np.sum((Fa_exp1 - Fa_th)**2)   # somme quadratique des ecarts
    return S
```

### Q3.3.a
#### Solution
Réindexer pour que $f(x_M) \le f(x_N)$ :

```python
if f(xM) > f(xN):
    xM, xN = xN, xM     # echange des deux extremites du segment
```

### Q3.3.b
#### Solution
Une itération de Nelder-Mead sur le segment $[x_M, x_N]$ réindexé (commentaires exigés par l'énoncé) :

```python
# 1) point R : reflexion de N par rapport a M
xR = xM + (xM - xN)
if f(xR) < f(xM):
    # 2a) la reflexion ameliore le meilleur point : on etire le segment
    xE = xM + 2*(xM - xN)          # point d'etirement
    if f(xR) < f(xE):
        xN = xR                    # on garde la reflexion
    else:
        xN = xE                    # on garde le point etire
else:
    # 2b) la reflexion n'ameliore pas : on contracte
    xC1 = xN + 0.5*(xM - xN)      # point de contraction
    if f(xC1) < f(xM):
        xN = xC1
    else:
        xN = xM + 0.5*(xM - xN)    # point C2 : image de C1 par l'homothetie de centre M, rapport -1
```

### Q3.3.c
#### Solution
Boucle d'itérations, segment initial $x_M^{0} = 1$, $x_N^{0} = 10^{-5}$, arrêt sur l'écart relatif $|x_N - x_M|/|x_M| < 10^{-4}$ ou après `Itmax` = 1000 itérations :

```python
xM, xN = 1.0, 1e-5        # segment initial
Itmax = 1000              # nombre maximum d'iterations
it = 0                    # compteur d'iterations
while abs((xM - xN)/xM) > 1e-4 and it < Itmax:
    # une iteration de Nelder-Mead (reindexation + transformation, Q3.3.a-b)
    if f(xM) > f(xN):
        xM, xN = xN, xM
    xR = xM + (xM - xN)
    if f(xR) < f(xM):
        xE = xM + 2*(xM - xN)
        if f(xR) < f(xE):
            xN = xR
        else:
            xN = xE
    else:
        xC1 = xN + 0.5*(xM - xN)
        if f(xC1) < f(xM):
            xN = xC1
        else:
            xN = xM + 0.5*(xM - xN)
    it += 1
```

### Q3.4
#### Solution
Avec $(k_L a)_{opt} = 5{,}0\times10^{-3}$ s⁻¹, le débit molaire théorique se calcule par le modèle de Q1.9 :

```python
kla_opt = 5.0e-3     # s-1, valeur optimisee de k_L*a (Nelder-Mead sur smc)
Fa_th = kla_opt * V_liq * C_Aetoile * np.exp(-kla_opt * t_exp)
```

### Q3.5
#### Solution
```python
plt.plot(t_exp, Fa_exp1, 'o', label='experimental')
plt.plot(t_exp, Fa_th, '-', label='theorique')
plt.xlabel('t (s)')
plt.ylabel('F_A (mol.s-1)')
plt.legend()
plt.show()
```

**Intérêt** : la superposition permet de vérifier visuellement que le modèle de Q1.9, avec la valeur optimisée de $k_L a$, reproduit bien les points expérimentaux ; si les points s'écartent systématiquement de la courbe, le modèle ou l'optimisation est à revoir.

### Q3.6
#### Solution
Tri par sélection des $p+1$ sommets du simplexe selon les valeurs croissantes de $z$. L'énoncé ne demande pas de fonction : le code agit directement sur `X`, liste Python des $p+1$ sommets, avec `z` déjà définie.

```python
nb = len(X)                      # nombre de sommets du simplexe : p + 1
for i in range(nb - 1):
    # recherche du sommet de plus petite valeur de z parmi X[i], ..., X[nb-1]
    i_min = i
    for j in range(i + 1, nb):
        if z(X[j]) < z(X[i_min]):
            i_min = j
    # echange du sommet de rang i avec ce sommet
    X[i], X[i_min] = X[i_min], X[i]
```

**III.2 — Détermination de $a$ et de $k_L$ (expérience 2, avec réaction).** Le modèle est le système d'EDO de Q2.7, résolu par la méthode d'Euler à pas fixe.

### Q3.7
#### Solution
```python
def G(t, CA, CB, A, kla):
    # dC_A/dt = kla*(C_A* - C_A) - r_app   (Q2.7)
    return kla*(C_Aetoile - CA) - A*C_Aetoile*np.sqrt(D_A*k*CB)

def H(t, CA, CB, A):
    # dC_B/dt = -r_app                     (Q2.7)
    return -A*C_Aetoile*np.sqrt(D_A*k*CB)
```

### Q3.8.a
#### Solution
```python
t0 = t_exp[0]                   # temps initial (s)
tf = t_exp[-1]                  # temps final (s)
dt_exp = t_exp[1] - t_exp[0]    # intervalle entre deux mesures (10 s d'apres le tableau 1)
Dt = dt_exp/100                 # pas d'integration, 100 fois plus petit
m = int(round((tf - t0)/Dt))           # nombre d'intervalles (entier)
```

### Q3.8.b
#### Solution
Développement limité de $t \mapsto C_A(t)$ à l'ordre 1 en $t + \Delta t$ :

$$
C_A(t+\Delta t) = C_A(t) + \Delta t\,\frac{dC_A}{dt}(t) + o(\Delta t)
$$

### Q3.8.c
#### Solution
À l'ordre 0 en $\Delta t$, la dérivée s'approche par le taux d'accroissement :

$$
\frac{dC_A}{dt}(t) \approx \frac{C_A(t+\Delta t) - C_A(t)}{\Delta t}
$$

$$
\frac{dC_B}{dt}(t) \approx \frac{C_B(t+\Delta t) - C_B(t)}{\Delta t}
$$

### Q3.8.d
#### Solution
Aux instants $t_j$ de la grille :

$$
\left.\frac{dC_A}{dt}\right|_{t_j} \approx \frac{C_{A,j+1} - C_{A,j}}{\Delta t}
$$

$$
\left.\frac{dC_B}{dt}\right|_{t_j} \approx \frac{C_{B,j+1} - C_{B,j}}{\Delta t}
$$

### Q3.8.e
#### Solution
Schéma d'Euler explicite :

$$
C_{A,j+1} = C_{A,j} + \Delta t\,g(t_j, C_{A,j}, C_{B,j}, a, k_L a)
$$

$$
C_{B,j+1} = C_{B,j} + \Delta t\,h(t_j, C_{A,j}, C_{B,j}, a)
$$

### Q3.8.f
#### Solution
```python
def Euler(G, H, t0, tf, CA0, CB0, Dt, m, a, kla):
    N = int(m)                        # nombre d'intervalles
    t = t0 + Dt*np.arange(N + 1)      # vecteur temps
    CA = np.zeros(N + 1)
    CB = np.zeros(N + 1)
    CA[0], CB[0] = CA0, CB0           # conditions initiales
    for i in range(N):
        CA[i+1] = CA[i] + Dt*G(t[i], CA[i], CB[i], a, kla)
        CB[i+1] = CB[i] + Dt*H(t[i], CA[i], CB[i], a)
    return t, CA
```

### Q3.9
#### Solution
Les instants de mesure $t_i = i\,\Delta t_{exp}$ correspondent aux indices $100\,i$ de la grille d'Euler (car $\Delta t_{exp}/\Delta t = 100$) :

```python
t, CA = Euler(G, H, t0, tf, 0.0, C_B0, Dt, m, a, kla_opt)
Fa_th = kla_opt*(C_Aetoile - CA[::100])*V_liq   # F_A,th aux instants t_i = i*dt_exp
```

### Q3.10
#### Solution
```python
def smc2(a, t_exp, Fa_exp2):
    t0, tf = t_exp[0], t_exp[-1]
    dt_exp = t_exp[1] - t_exp[0]
    Dt = dt_exp/100
    m = int(round((tf - t0)/Dt))
    t, CA = Euler(G, H, t0, tf, 0.0, C_B0, Dt, m, a, kla_opt)
    Fa_th = kla_opt*(C_Aetoile - CA[::100])*V_liq   # debit theorique aux instants de mesure
    S2 = np.sum((Fa_exp2 - Fa_th)**2)             # somme des moindres carres
    return S2
```

### Q3.11
#### Solution
$k_L$ se déduit du produit $k_L a$ et de $a$ :

$$
\boxed{k_L = \frac{(k_L a)_{opt}}{a_{opt}} = \frac{5{,}0\times10^{-3}\ \text{s}^{-1}}{10{,}0\ \text{m}^{2}.\text{m}^{-3}} = 5{,}0\times10^{-4}\ \text{m.s}^{-1}}
$$

```python
a_opt = 10.0          # m2.m-3, valeur optimisee de a (Nelder-Mead sur smc2)
kL = kla_opt/a_opt    # m.s-1
print("a_opt =", a_opt, "m2.m-3")
print("kL =", kL, "m.s-1")
```

**III.3 — Utilisation du modèle pour des simulations.**

### Q3.12
#### Solution
Plus $C_{B0}$ est élevée, plus la réaction consomme A rapidement dans le liquide : $C_A$ reste faible, le gradient $(C_A^* - C_A)$, moteur du transfert, reste fort, donc **le débit molaire en entrée $F_A$ augmente avec $C_{B0}$** (et décroît moins vite au cours du temps).

### Q3.13
#### Solution
« Accélération du transfert par la réaction chimique » : la réaction consomme le A dissous au voisinage de l'interface, ce qui entretient un gradient de concentration $(C_A^* - C_A)$ élevé entre l'interface et le liquide. Le flux de transfert $k_L(C_A^* - C_A)$ est alors supérieur au flux d'absorption physique pure (où $C_A$ croîtrait jusqu'à $C_A^*$ et annulerait le gradient). La réaction joue le rôle de **puits de A** : elle augmente la capacité d'absorption du solvant (facteur d'accélération du transfert).

### Q3.14
#### Solution
```python
C_B0 = float(input("Concentration initiale de B C_B0 (mol.m-3) : "))
t0, tf = 0.0, 1000.0          # duree d'integration : 1000 s
Dt = 0.1                      # meme pas qu'en Q3.8 (dt_exp/100 = 10/100)
m = int(round((tf - t0)/Dt))
t, CA = Euler(G, H, t0, tf, 0.0, C_B0, Dt, m, a_opt, kla_opt)
Fa_th = kla_opt*(C_Aetoile - CA)*V_liq     # prevision du debit molaire
plt.plot(t, Fa_th)
plt.xlabel('t (s)')
plt.ylabel('F_A (mol.s-1)')
plt.show()
```

### Q3.15
#### Solution
La quantité de matière de A absorbée sur 0 – 1000 s s'obtient en intégrant le débit par la méthode des trapèzes, c'est-à-dire en sommant les aires des $m$ trapèzes de largeur $\Delta t$ :

$$
n_A \approx \sum_{j=0}^{m-1} \frac{F_{A,j}^{th} + F_{A,j+1}^{th}}{2}\,\Delta t
$$

Avec `m`, `Dt` et `Fa_th` de Q3.14 :

```python
n_A = 0.0                    # quantite de matiere de A (mol)
for j in range(m):
    n_A = n_A + (Fa_th[j] + Fa_th[j+1])*Dt/2     # aire du trapeze entre t[j] et t[j+1]
```

Contrôle : `np.trapz(Fa_th, t)` (`np.trapezoid` dans les versions récentes de numpy) donne la même valeur.

## Bilan

- **Résultats principaux** : $C_A^* = P_A^*/H \approx 38{,}5$ mol.m⁻³ ; sans réaction, $C_A(t) = C_A^*(1 - e^{-k_L a t})$ et $F_A(t) = k_L a V_{liq} C_A^* e^{-k_L a t} \to 0$ ; avec réaction, le système de Q2.7 avec $r_{app} = a C_A^*\sqrt{D_A k C_B}$ (unité mol.m⁻³.s⁻¹) ; ajustement : $(k_L a)_{opt} = 5{,}0\times10^{-3}$ s⁻¹, $a_{opt} = 10{,}0$ m².m⁻³, donc $k_L = 5{,}0\times10^{-4}$ m.s⁻¹.
- **Méthodes à retenir** : loi de Henry (analyse dimensionnelle) ; bilans de matière (réacteur ouvert agité permanent : entrée = sortie ; réacteur semi-fermé agité transitoire : accumulation = entrée − consommation) ; EDO linéaire du premier ordre (changement de variable $u = C_A^* - C_A$) ; moindres carrés ; Nelder-Mead en dimension 1 (réflexion, étirement, contraction) ; tri par sélection ($O(n^2)$) ; méthode d'Euler à pas fixe ; intégration par les trapèzes.
- **Pré-requis à revoir** : homogénéité des expressions ; réacteurs idéaux (ouvert/fermé/semi-fermé, permanent/transitoire) ; équations différentielles linéaires du premier ordre ; optimisation numérique et résolution d'EDO par schémas explicites.
- **Questions classiques transposables** : Q1.1 (loi de Henry et conversion d'unités), Q1.6–Q1.9 (bilan + EDO du premier ordre), Q3.2/Q3.10 (moindres carrés), Q3.3 (Nelder-Mead), Q3.8 (Euler explicite), Q3.15 (trapèzes).
- **Contrôle sur le tableau 1** : à $t = 0$, le modèle donne $F_A(0) = (k_L a)_{opt}\,V_{liq}\,C_A^* \approx 1{,}92\times10^{-4}$ mol.s⁻¹, valeur lue dans les deux colonnes de débit ; à 50 s, le débit vaut encore $1{,}87\times10^{-4}$ mol.s⁻¹ avec réaction, contre $1{,}50\times10^{-4}$ mol.s⁻¹ sans réaction : c'est l'accélération du transfert par la réaction.
