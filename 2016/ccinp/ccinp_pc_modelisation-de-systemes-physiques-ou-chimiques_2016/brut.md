# CCINP PC — Modélisation de systèmes physiques ou chimiques 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/d7ec12b4fdd2756d8f27d7b98e139e72ef4c574c#diff-18b40643206d1cdf169b0a45be9dc6e21e27f9ed4a259f07a1bd361772ca8261) |

## Partie I — Présentation du problème

Épreuve spécifique de la filière PC (code PCMS006), session 2016, jeudi 5 mai 2016, 8 h – 12 h, calculatrices autorisées. Le sujet (16 pages, deux annexes : commandes usuelles de Scilab et fonctions Python numpy / matplotlib.pyplot) porte sur la **détermination du coefficient de transfert $k_L$ d'un polluant gazeux A dans un solvant liquide**, paramètre nécessaire au dimensionnement des colonnes d'absorption industrielles.

Découpage et notions mobilisées :

- **Partie II — Modélisation des phénomènes** (Q1.1 à Q2.7) : loi de Henry à l'interface gaz–liquide ; bilans de matière sur la phase gazeuse modélisée en réacteur ouvert parfaitement agité en régime permanent, et sur la phase liquide modélisée en réacteur parfaitement agité, semi-fermé pour A et fermé pour B, en régime transitoire ; résolution d'une équation différentielle du premier ordre pour l'absorption physique seule (Q1.1–Q1.10), puis établissement d'un système de deux équations différentielles couplées en présence du réactif B (réaction A + B → produits, Q2.1–Q2.7) ;
- **Partie III — Traitement numérique des données expérimentales** (Q3.1.a à Q3.15) : chargement et tracé des données du fichier `data.txt` ; méthode des moindres carrés ; optimisation par la méthode de Nelder–Mead en dimension 1 (réindexation, réflexion, étirement, contraction, réduction) puis généralisation par tri par sélection ; résolution du système d'EDO par la méthode d'Euler à pas fixe ; détermination du produit $k_L a$, puis de l'aire interfaciale $a$ et du coefficient $k_L$ ; simulations et intégration par la méthode des trapèzes. Langage au choix (Python ou Scilab, le même pour tout le sujet) : Python retenu ici.

Les figures 2 et 5 donnent le même volume liquide pour les deux expériences, $V_{\mathrm{liq}} = 1{,}0\ \mathrm{L} = 1{,}0\times10^{-3}\ \mathrm{m^3}$.

## Partie II — Modélisation des phénomènes

**II.1 — Cas où le solvant ne contient pas le réactif B**

### Q1.1
#### Solution
Loi de Henry : à l'équilibre thermodynamique et à température constante, la concentration de gaz dissous dans le liquide est proportionnelle à la pression partielle du gaz en contact avec le liquide. Analyse dimensionnelle : $[H] = \mathrm{bar\cdot L\cdot mol^{-1}}$ et $[p_A] = \mathrm{bar}$, donc $C = p_A/H$ s'exprime en $\mathrm{mol\cdot L^{-1}}$ :

$$p_A^* = H\,C_A^*$$

À l'interface, $p_A^* = p_A = 1{,}0$ bar (A est seul dans la phase gazeuse). D'où :

$$
\begin{aligned}
C_A^* &= \frac{p_A^*}{H}\\
      &= \frac{1{,}0}{26{,}0}\ \mathrm{mol\cdot L^{-1}}\\
      &= \frac{1000}{26}\ \mathrm{mol\cdot m^{-3}}
\end{aligned}
$$

$$\boxed{C_A^* \approx 38{,}5\ \mathrm{mol\cdot m^{-3}}}$$

### Q1.2
#### Solution
Le débit molaire traversant l'interface vers le solvant s'écrit :

$$F_A^* = k_L\,a\,(C_A^* - C_A)\,V_{\mathrm{liq}}$$

Homogénéité : $[k_L] = \mathrm{m\cdot s^{-1}}$, $[a] = \mathrm{m^{2}\cdot m^{-3}} = \mathrm{m^{-1}}$, $[C] = \mathrm{mol\cdot m^{-3}}$, $[V_{\mathrm{liq}}] = \mathrm{m^{3}}$ :

$$[F_A^*] = \mathrm{m\cdot s^{-1}}\times\mathrm{m^{-1}}\times\mathrm{mol\cdot m^{-3}}\times\mathrm{m^{3}} = \mathrm{mol\cdot s^{-1}}$$

L'expression est bien homogène à un **débit molaire**.

### Q1.3
#### Solution
À l'instant initial, $C_A(0) = 0 < C_A^*$ : le terme $k_L\,a\,(C_A^* - C_A)\,V_{\mathrm{liq}}$ est **positif** (c'est un débit entrant dans la phase liquide). La concentration $C_A$ **augmente donc au cours du temps**, de 0 vers la valeur asymptotique $C_A^*$ : le solvant se charge en polluant jusqu'à l'équilibre de Henry. Le terme de transfert reste positif tant que $C_A < C_A^*$ et tend vers zéro.

### Q1.4
#### Solution
Bilan de matière sur A dans la phase gazeuse, modélisée en réacteur ouvert parfaitement agité en régime permanent (accumulation nulle) et sans réaction (le gaz ne fait que transiter) :

$$0 = F_A - F_A^*$$

- **terme d'entrée** : $F_A$, débit molaire de A qui entre dans le réacteur ;
- **terme de sortie** : $F_A^* = k_L\,a\,(C_A^* - C_A)\,V_{\mathrm{liq}}$, débit molaire traversant l'interface gaz–liquide vers le solvant.

$$\boxed{F_A = F_A^*}$$

### Q1.5
#### Solution
Bilan sur A dans la phase liquide, modélisée en réacteur semi-fermé parfaitement agité en régime transitoire (réacteur fermé contenant initialement le solvant, avec une entrée de A au cours du temps) :

$$\frac{dn_A}{dt} = F_A^*$$

avec $n_A = C_A V_{\mathrm{liq}}$ quantité de matière de A dans la phase liquide. **Terme d'entrée** : $F_A^* = k_L\,a\,(C_A^* - C_A)\,V_{\mathrm{liq}}$ ; **terme d'accumulation** : $\dfrac{d(C_A V_{\mathrm{liq}})}{dt}$ :

$$\frac{d(C_A V_{\mathrm{liq}})}{dt} = k_L\,a\,(C_A^* - C_A)\,V_{\mathrm{liq}}$$

### Q1.6
#### Solution
Le volume de la phase liquide étant constant au cours du temps, $V_{\mathrm{liq}}$ sort de la dérivée :

$$\boxed{\frac{dC_A}{dt} = k_L\,a\,(C_A^* - C_A)}$$

### Q1.7
#### Solution
Changement de variable $u = C_A^* - C_A$, donc $\dfrac{du}{dt} = -\dfrac{dC_A}{dt}$ :

$$\frac{du}{dt} = -k_L\,a\,u$$

Équation différentielle du premier ordre, avec $u(0) = C_A^* - C_A(0) = C_A^*$ (car $C_A(0) = 0$) :

$$u(t) = C_A^*\,e^{-k_L a t}$$

### Q1.8
#### Solution
En revenant à la variable $C_A = C_A^* - u$ :

$$\boxed{C_A(t) = C_A^*\left(1 - e^{-k_L a t}\right)}$$

Vérification : $C_A(0) = 0$ ; $\dfrac{dC_A}{dt} = k_L\,a\,C_A^*\,e^{-k_L a t} > 0$ donc $C_A$ croît ; $C_A \to C_A^*$ quand $t \to \infty$. C'est bien l'évolution prévue qualitativement en Q1.3.

### Q1.9
#### Solution
D'après Q1.4, $F_A = F_A^* = k_L\,a\,(C_A^* - C_A)\,V_{\mathrm{liq}}$ ; en injectant Q1.8 :

$$\boxed{F_A(t) = k_L\,a\,V_{\mathrm{liq}}\,C_A^*\,e^{-k_L a t}}$$

L'exposant $-k_L a t$ est sans dimension puisque $[k_L a] = \mathrm{s^{-1}}$. De plus, $[V_{\mathrm{liq}} C_A^*] = \mathrm{m^{3}\cdot mol\cdot m^{-3}} = \mathrm{mol}$ :

$$[F_A] = \mathrm{s^{-1}\times mol} = \mathrm{mol\cdot s^{-1}}$$

La relation est bien homogène à un débit molaire.

### Q1.10
#### Solution
Quand $t \to \infty$, $e^{-k_L a t} \to 0$ :

$$\boxed{F_A \xrightarrow[t\to\infty]{} 0 \qquad C_A \xrightarrow[t\to\infty]{} C_A^*}$$

Le débit molaire en entrée s'annule : à l'équilibre, le solvant est saturé ($C_A = C_A^*$) et il n'y a plus de transfert net.

**II.2 — Cas où le réactif B est présent dans le solvant**

### Q2.1
#### Solution
**Non**, le bilan sur la phase gazeuse n'est pas modifié. La réaction chimique a lieu uniquement dans la phase liquide (B ne passe pas en phase gazeuse) ; en phase gazeuse, A ne fait toujours que transiter (pas d'accumulation en régime permanent, pas de réaction). La relation suivante reste donc valable.

$$F_A = F_A^* = k_L\,a\,(C_A^* - C_A)\,V_{\mathrm{liq}}$$

### Q2.2
#### Solution
La vitesse apparente de la réaction s'écrit :

$$r_{\mathrm{app}} = a\,C_A^*\,\sqrt{D_A\,k\,C_B}$$

Dimensions : $[a] = \mathrm{m^{-1}}$, $[C_A^*] = \mathrm{mol\cdot m^{-3}}$, $[D_A] = \mathrm{m^{2}\cdot s^{-1}}$, $[k] = \mathrm{m^{3}\cdot mol^{-1}\cdot s^{-1}}$, $[C_B] = \mathrm{mol\cdot m^{-3}}$ :

$$[D_A\,k\,C_B] = \mathrm{m^{2}\cdot s^{-1}}\times\mathrm{m^{3}\cdot mol^{-1}\cdot s^{-1}}\times\mathrm{mol\cdot m^{-3}} = \mathrm{m^{2}\cdot s^{-2}}$$

$$\left[\sqrt{D_A\,k\,C_B}\right] = \mathrm{m\cdot s^{-1}}$$

$$\boxed{[r_{\mathrm{app}}] = \mathrm{m^{-1}}\times\mathrm{mol\cdot m^{-3}}\times\mathrm{m\cdot s^{-1}} = \mathrm{mol\cdot m^{-3}\cdot s^{-1}}}$$

La dimension est celle d'une quantité de matière par unité de volume et de temps, $\mathsf{N}\,\mathsf{L}^{-3}\,\mathsf{T}^{-1}$. L'unité SI de cette vitesse volumique est **mol·m⁻³·s⁻¹**.

### Q2.3
#### Solution
Bilan sur A dans la phase liquide, avec le nouveau terme de réaction (A est consommé : signe **−**) :

$$\frac{d(C_A V_{\mathrm{liq}})}{dt} = \underbrace{k_L\,a\,(C_A^* - C_A)\,V_{\mathrm{liq}}}_{\text{transfert à l'interface (entrée)}} - \underbrace{r_{\mathrm{app}}\,V_{\mathrm{liq}}}_{\text{réaction chimique (consommation)}}$$

### Q2.4
#### Solution
$V_{\mathrm{liq}}$ constant :

$$\boxed{\frac{dC_A}{dt} = k_L\,a\,(C_A^* - C_A) - r_{\mathrm{app}}}$$

### Q2.5
#### Solution
Bilan sur B dans la phase liquide, modélisée en réacteur fermé parfaitement agité (B ne passe pas en phase gazeuse : pas d'entrée ni de sortie, B n'est que consommé par la réaction, stœchiométrie 1:1 avec A) :

$$\frac{d(C_B V_{\mathrm{liq}})}{dt} = -r_{\mathrm{app}}\,V_{\mathrm{liq}}$$

### Q2.6
#### Solution
$V_{\mathrm{liq}}$ constant :

$$\boxed{\frac{dC_B}{dt} = -r_{\mathrm{app}}}$$

### Q2.7
#### Solution
Système de deux équations différentielles ordinaires couplées, avec $r_{\mathrm{app}} = a\,C_A^*\sqrt{D_A k C_B}$ :

$$
\begin{cases}
\dfrac{dC_A}{dt} = k_L\,a\,(C_A^* - C_A) - a\,C_A^*\sqrt{D_A\,k\,C_B}\\[8pt]
\dfrac{dC_B}{dt} = -a\,C_A^*\sqrt{D_A\,k\,C_B}
\end{cases}
$$

Conditions initiales : $C_A(0) = 0$ et $C_B(0) = C_{B0} = 1000{,}0\ \mathrm{mol\cdot m^{-3}}$.

## Partie III — Traitement numérique des données expérimentales

On rappelle le modèle de Q1.9, noté formellement $F_A = f(t, k_L a)$ :

$$F_A^{th}(t) = k_L\,a\,V_{\mathrm{liq}}\,C_A^*\,e^{-k_L a t}$$

Constantes utiles pour le code : $C_A^* \approx 38{,}5\ \mathrm{mol\cdot m^{-3}}$ (Q1.1) et $V_{\mathrm{liq}} = 1{,}0\times10^{-3}\ \mathrm{m^{3}}$ (figures 2 et 5).

**III.1 — Détermination de la valeur du produit $k_L a$**

### Q3.1.a
#### Solution
```python
import numpy as np

# Par défaut, un ou plusieurs espaces séparent les colonnes.
t_exp = np.loadtxt('data.txt', usecols=[0])    # temps (s)
Fa_exp1 = np.loadtxt('data.txt', usecols=[1])  # débit sans réaction (mol/s)
Fa_exp2 = np.loadtxt('data.txt', usecols=[2])  # débit avec réaction (mol/s)
n = len(t_exp)                                # nombre de mesures
```

### Q3.1.b
#### Solution
```python
import matplotlib.pyplot as plt

plt.plot(t_exp, Fa_exp1, 'o')   # évolution du débit (absorption physique seule)
plt.xlabel('t (s)')
plt.ylabel('F_A (mol/s)')
plt.title('Expérience 1 : absorption physique seule')
plt.show()
```

### Q3.2
#### Solution
Pour les $n$ mesures de la première expérience, on utilise le modèle de Q1.9 et on calcule

$$S(k_L a) = \sum_{i=1}^{n}\left(F_{A,i}^{\mathrm{exp1}} - F_{A,i}^{\mathrm{th1}}(k_L a)\right)^2.$$

```python
V_liq = 1.0e-3        # m3 : volume de la phase liquide
C_A_etoile = 1000.0 / 26.0   # mol/m3, sans arrondi intermédiaire (Q1.1)

def smc(kla, t_exp, Fa_exp1):
    F_A_th = kla * V_liq * C_A_etoile * np.exp(-kla * t_exp)
    return np.sum((Fa_exp1 - F_A_th)**2)
```

### Q3.3.a
#### Solution
Pour une fonction `f` et deux abscisses `xM` et `xN` données, on impose $f(x_M)\leq f(x_N)$.

```python
if f(xM) > f(xN):
    xM, xN = xN, xM
```

### Q3.3.b
#### Solution
L'énoncé ne précise pas le cas $f(x_R)=f(x_M)$. On choisit alors de contracter le segment.

```python
xR = xM + (xM - xN)                  # réflexion de N par rapport à M
if f(xR) < f(xM):                    # la réflexion améliore le minimum
    xE = xM + 2*(xM - xN)            # étirement dans la même direction
    if f(xR) < f(xE):
        xN = xR                      # on conserve la réflexion
    else:
        xN = xE                      # on retient E, y compris à égalité
else:
    xC1 = xN + 0.5*(xM - xN)         # contraction au milieu du segment
    if f(xC1) < f(xM):
        xN = xC1                     # le milieu améliore le minimum
    else:
        xN = xM + 0.5*(xM - xN)      # C2, symétrique de C1 par rapport à M
```

### Q3.3.c
#### Solution
Pour $x_M\ne 0$, l'arrêt sur l'écart relatif équivaut à $|x_M-x_N|<10^{-4}|x_M|$. Si $x_M=0$, on poursuit tant que les deux sommets sont distincts et que la limite d'itérations n'est pas atteinte.

```python
xM, xN = 1.0, 1e-5
Itmax = 1000
iteration = 0
if f(xM) > f(xN):
    xM, xN = xN, xM

while iteration < Itmax:
    if xM == xN or abs(xM - xN) < 1e-4 * abs(xM):
        break
    xR = xM + (xM - xN)              # réflexion
    if f(xR) < f(xM):
        xE = xM + 2*(xM - xN)        # étirement
        xN = xR if f(xR) < f(xE) else xE
    else:
        xC1 = xN + 0.5*(xM - xN)     # contraction
        xN = xC1 if f(xC1) < f(xM) else xM + 0.5*(xM - xN)
    if f(xM) > f(xN):                # réindexer avant le prochain test
        xM, xN = xN, xM
    iteration += 1
```

Pour ajuster $k_L a$, chaque évaluation `f(x)` correspond à `smc(x, t_exp, Fa_exp1)`. À la sortie, `xM` est la meilleure des deux abscisses.

### Q3.4
#### Solution
```python
kla_opt = 5.0e-3     # s-1 : valeur optimisée du produit k_L*a (Nelder-Mead sur smc)

F_A_th = kla_opt * V_liq * C_A_etoile * np.exp(-kla_opt * t_exp)
```

### Q3.5
#### Solution
```python
plt.plot(t_exp, Fa_exp1, 'o', label='expérience 1')
plt.plot(t_exp, F_A_th, '-', label='modèle (k_L a optimisé)')
plt.xlabel('t (s)')
plt.ylabel('F_A (mol/s)')
plt.legend()
plt.show()
```

**Intérêt** — La superposition permet de vérifier si l'exponentielle ajustée suit les points expérimentaux. Un écart systématique peut signaler un biais de mesure, un modèle inadapté ou une mauvaise minimisation. Le graphique seul ne garantit pas l'optimalité de $k_L a$.

### Q3.6
#### Solution
Tri par sélection : à l'itération $i$, on échange le sommet $i$ avec le sommet d'indice $j \geq i$ qui minimise $z$ sur cette partie de la liste :

```python
# X est la liste des p + 1 sommets. La fonction z est déjà définie.
for i in range(len(X) - 1):
    j_min = i
    for j in range(i + 1, len(X)):
        if z(X[j]) < z(X[j_min]):
            j_min = j
    X[i], X[j_min] = X[j_min], X[i]   # placer le minimum restant en i
```

**III.2 — Détermination des valeurs de $a$ et $k_L$**

### Q3.7
#### Solution
```python
D_A = 1.83e-9     # m2/s : diffusivité de A dans la phase liquide
k   = 0.10        # m3/(mol.s) : constante cinétique vraie de A + B

def G(t, CA, CB, A, kla):
    return kla*(C_A_etoile - CA) - A*C_A_etoile*np.sqrt(D_A*k*CB)

def H(t, CA, CB, A):
    return -A*C_A_etoile*np.sqrt(D_A*k*CB)
```

### Q3.8.a
#### Solution
Le tableau 1 commence à $t_0=0$. Avec la numérotation de $1$ à $n$, on a donc $t_i^{\mathrm{exp}}=t_0+(i-1)\Delta t^{\mathrm{exp}}$. La formule de l'énoncé avec $i$ au lieu de $i-1$ décalerait les mesures d'un intervalle.

On compte $m=100(n-1)$ pas d'Euler.

```python
t0 = t_exp[0]                      # premier élément du vecteur temps
tf = t_exp[-1]                     # dernier élément du vecteur temps
Dt_exp = t_exp[1] - t_exp[0]       # intervalle entre deux mesures (10 s)
Dt = Dt_exp/100                    # pas d'intégration (0,1 s)
m = int(round((tf - t0)/Dt))       # nombre d'intervalles
```

### Q3.8.b
#### Solution
Développement limité de $t \mapsto C_A(t)$ à l'ordre 1 au voisinage de $t$ :

$$C_A(t + \Delta t) = C_A(t) + \Delta t\,\frac{dC_A}{dt}(t) + o(\Delta t)$$

### Q3.8.c
#### Solution
On soustrait $C_A(t)$ dans le développement de Q3.8.b puis on divise par $\Delta t$. Le reste devient $o(\Delta t)/\Delta t=o(1)$. Le même calcul pour B donne les deux approximations à l'ordre 0.

$$\left.\frac{dC_A}{dt}\right|_{t} = \frac{C_A(t + \Delta t) - C_A(t)}{\Delta t} + o(1)$$

$$\left.\frac{dC_B}{dt}\right|_{t} = \frac{C_B(t + \Delta t) - C_B(t)}{\Delta t} + o(1)$$

### Q3.8.d
#### Solution
Aux instants discrets $t_j$ :

$$\left.\frac{dC_A}{dt}\right|_{t_j} \approx \frac{C_{A,j+1} - C_{A,j}}{\Delta t}$$

$$\left.\frac{dC_B}{dt}\right|_{t_j} \approx \frac{C_{B,j+1} - C_{B,j}}{\Delta t}$$

### Q3.8.e
#### Solution
Schéma d'Euler explicite :

$$C_{A,j+1} = C_{A,j} + \Delta t\,G(t_j,\,C_{A,j},\,C_{B,j},\,a,\,k_L a)$$

$$C_{B,j+1} = C_{B,j} + \Delta t\,H(t_j,\,C_{A,j},\,C_{B,j},\,a)$$

### Q3.8.f
#### Solution
```python
def Euler(G, H, t0, tf, CA0, CB0, Dt, m, a, kla):
    t = np.linspace(t0, tf, m + 1)   # m intervalles de longueur Dt
    CA = np.zeros(m + 1)
    CB = np.zeros(m + 1)
    CA[0] = CA0
    CB[0] = CB0
    for j in range(m):
        CA[j+1] = CA[j] + Dt*G(t[j], CA[j], CB[j], a, kla)
        CB[j+1] = CB[j] + Dt*H(t[j], CA[j], CB[j], a)
        # En cas d'épuisement de B, limiter la consommation des deux réactifs.
        if CB[j+1] < 0:
            CA[j+1] -= CB[j+1]
            CB[j+1] = 0.0
    return t, CA
```

Si le pas d'Euler consomme plus de B qu'il n'en reste, on réduit d'autant la consommation de A (stœchiométrie 1:1) et on fixe $C_B$ à zéro. La réaction cesse alors et la racine carrée reste définie.

### Q3.9
#### Solution
Avec la convention de Q3.8.a, la mesure $i$ correspond à l'indice $100(i-1)$ du tableau d'Euler. On retient donc `CA[::100]`, y compris la valeur initiale. D'après Q2.1, $F_A=k_L a V_{\mathrm{liq}}(C_A^*-C_A)$.

```python
C_B0_exp = 1000.0  # mol/m3, concentration initiale de B dans l'expérience 2
a = 10.0           # exemple en m2/m3, valeur fournie en Q3.11

t, CA = Euler(G, H, t0, tf, 0.0, C_B0_exp, Dt, m, a, kla_opt)
CA_th = CA[::100]
F_A_th2 = kla_opt*V_liq*(C_A_etoile - CA_th)
```

### Q3.10
#### Solution
```python
def smc2(a, t_exp, Fa_exp2):
    Dt = (t_exp[1] - t_exp[0])/100
    m = 100*(len(t_exp) - 1)
    t, CA = Euler(G, H, t_exp[0], t_exp[-1], 0.0, C_B0_exp, Dt, m, a, kla_opt)
    CA_th = CA[::100]
    F_A_th2 = kla_opt*V_liq*(C_A_etoile - CA_th)
    return np.sum((Fa_exp2 - F_A_th2)**2)
```

### Q3.11
#### Solution
```python
a_opt = 10.0                 # m2/m3, valeur fournie en Q3.11
k_L = kla_opt/a_opt          # m/s : coefficient de transfert
print("a_opt =", a_opt, "m2.m-3")
print("k_L =", k_L, "m.s-1")
```

$$
\begin{aligned}
k_L &= \frac{(k_L a)_{\mathrm{opt}}}{a_{\mathrm{opt}}}\\
    &= \frac{5{,}0\times10^{-3}}{10{,}0}\ \mathrm{m\cdot s^{-1}}
\end{aligned}
$$

$$\boxed{k_L = 5{,}0\times10^{-4}\ \mathrm{m\cdot s^{-1}}}$$

**III.3 — Utilisation du modèle pour réaliser des simulations**

### Q3.12
#### Solution
À $t=0$, le solvant ne contient pas encore de A. Le débit initial $F_A(0)=k_L a V_{\mathrm{liq}}C_A^*$ est donc indépendant de $C_{B0}$.

Comme $r_{\mathrm{app}}\propto\sqrt{C_B}$, une concentration initiale de B plus grande favorise la consommation de A et maintient $C_A$ plus faible. **À un instant $t>0$ fixé, le débit d'entrée augmente donc avec $C_{B0}$**, dans le domaine de validité du modèle.

### Q3.13
#### Solution
La réaction consomme le polluant A dissous et entretient ainsi un écart de concentration $C_A^*-C_A$ plus grand qu'en absorption physique seule. À $k_L$ et $a$ inchangés, le débit transféré $k_L a V_{\mathrm{liq}}(C_A^*-C_A)$ est donc plus élevé. C'est l'**accélération du transfert par la réaction chimique**.

À 50 s, le tableau 1 donne $1{,}8667\times10^{-4}\ \mathrm{mol\cdot s^{-1}}$ avec B contre $1{,}4977\times10^{-4}\ \mathrm{mol\cdot s^{-1}}$ sans B.

### Q3.14
#### Solution
```python
C_B0 = float(input("Concentration initiale de B (mol/m3) : "))
if C_B0 < 0:
    raise ValueError("La concentration doit être positive ou nulle.")
t0, tf = 0.0, 1000.0
Dt = 0.1                          # même pas qu'en Q3.8
m = int(round((tf - t0)/Dt))
t, CA = Euler(G, H, t0, tf, 0.0, C_B0, Dt, m, a_opt, kla_opt)

F_A_th = kla_opt*V_liq*(C_A_etoile - CA)   # prédiction du débit molaire

plt.plot(t, F_A_th)
plt.xlabel('t (s)')
plt.ylabel('F_A (mol/s)')
plt.title('Prédiction pour C_B0 = %g mol/m3' % C_B0)
plt.show()
```

Pour interpréter la prédiction, on vérifie le signe de $C_A'(0)=a C_A^*(k_L-\sqrt{D_A k C_{B0}})$. Si $C_{B0}>k_L^2/(D_A k)\approx 1{,}37\times 10^3\ \mathrm{mol\cdot m^{-3}}$, le modèle prévoit une concentration de A négative dès le départ et perd son sens physique.

### Q3.15
#### Solution
La quantité totale de A entrée dans le réacteur comprend la quantité consommée par la réaction. On additionne les aires des trapèzes sur les $m$ intervalles.

$$
n_A = \int_0^{1000\,\mathrm{s}} F_A(t)\,dt
\approx \frac{\Delta t}{2}\sum_{j=0}^{m-1}\bigl(F_A(t_j)+F_A(t_{j+1})\bigr).
$$

```python
n_A = 0.5 * Dt * np.sum(F_A_th[:-1] + F_A_th[1:])   # mol
print("n_A =", n_A, "mol")
```

## Bilan

- **Modélisation (Partie II)** : loi de Henry avec analyse dimensionnelle ($C_A^* = p_A/H$, conversion L → m³) : $C_A^* \approx 38{,}5\ \mathrm{mol\cdot m^{-3}}$ ; bilan sur la phase gazeuse (réacteur ouvert parfaitement agité, régime permanent) : $F_A = F_A^* = k_L a (C_A^* - C_A) V_{\mathrm{liq}}$ ; bilan sur la phase liquide (réacteur semi-fermé) : $\frac{d(C_A V_{\mathrm{liq}})}{dt} = F_A^*$, soit à volume constant $\frac{dC_A}{dt} = k_L a (C_A^* - C_A)$.
- Résolution par le changement de variable $u = C_A^* - C_A$ : $C_A(t) = C_A^*(1 - e^{-k_L a t})$ et $F_A(t) = k_L a V_{\mathrm{liq}} C_A^* e^{-k_L a t}$, qui tend vers 0 quand $C_A$ tend vers $C_A^*$.
- Avec réaction A + B → produits : système couplé $\frac{dC_A}{dt} = k_L a (C_A^* - C_A) - r_{\mathrm{app}}$ et $\frac{dC_B}{dt} = -r_{\mathrm{app}}$, avec $r_{\mathrm{app}} = a C_A^* \sqrt{D_A k C_B}$ (unité SI : mol·m⁻³·s⁻¹).
- **Traitement numérique (Partie III)** : `np.loadtxt(..., usecols=[...])` pour charger les trois colonnes de `data.txt` ; moindres carrés $S = \sum (F_A^{exp} - F_A^{th})^2$ ; Nelder–Mead en dimension 1 (réindexation, réflexion, étirement, contraction, réduction ; boucle stoppée sur l'écart relatif < 10⁻⁴ ou 1000 itérations) → $k_L a = 5{,}0\times10^{-3}\ \mathrm{s^{-1}}$ ; tri par sélection pour classer les sommets d'un simplexe en dimension quelconque.
- Méthode d'Euler explicite à pas fixe ($\Delta t = \Delta t_{exp}/100 = 0{,}1$ s) sur le système couplé, valeurs retenues aux instants de mesure par `CA[::100]` ; deuxième ajustement par moindres carrés sur $a$ → $a = 10{,}0\ \mathrm{m^{2}\cdot m^{-3}}$, d'où $k_L = 5{,}0\times10^{-4}\ \mathrm{m\cdot s^{-1}}$ ; prédiction pour la concentration initiale choisie et intégration par la méthode des trapèzes.
- **Résultats chiffrés à retenir** : $C_A^* \approx 38{,}5\ \mathrm{mol\cdot m^{-3}}$ ; $k_L a = 5{,}0\times10^{-3}\ \mathrm{s^{-1}}$ ; $a = 10{,}0\ \mathrm{m^{2}\cdot m^{-3}}$ ; $k_L = 5{,}0\times10^{-4}\ \mathrm{m\cdot s^{-1}}$.
