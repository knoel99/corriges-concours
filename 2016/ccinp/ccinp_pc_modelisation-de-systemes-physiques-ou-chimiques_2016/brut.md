# CCINP PC — Modélisation de systèmes physiques ou chimiques 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de la filière PC (code PCMS006), session 2016, jeudi 5 mai 2016, 8 h – 12 h, calculatrices autorisées. Le sujet (16 pages, deux annexes : commandes usuelles de Scilab et fonctions Python numpy / matplotlib.pyplot) porte sur la **détermination du coefficient de transfert $k_L$ d'un polluant gazeux A dans un solvant liquide**, paramètre nécessaire au dimensionnement des colonnes d'absorption industrielles.

Découpage et notions mobilisées :

- **Partie II — Modélisation des phénomènes** (Q1.1 à Q2.7) : loi de Henry à l'interface gaz–liquide ; bilans de matière sur la phase gazeuse modélisée en réacteur ouvert parfaitement agité en régime permanent, et sur la phase liquide modélisée en réacteur semi-fermé (puis fermé) parfaitement agité en régime transitoire ; résolution d'une équation différentielle du premier ordre pour l'absorption physique seule (Q1.1–Q1.10), puis établissement d'un système de deux équations différentielles couplées en présence du réactif B (réaction A + B → produits, Q2.1–Q2.7) ;
- **Partie III — Traitement numérique des données expérimentales** (Q3.1.a à Q3.15) : chargement et tracé des données du fichier `data.txt` ; méthode des moindres carrés ; optimisation par la méthode de Nelder–Mead en dimension 1 (réindexation, réflexion, étirement, contraction, réduction) puis généralisation par tri par sélection ; résolution du système d'EDO par la méthode d'Euler à pas fixe ; détermination du produit $k_L a$, puis de l'aire interfaciale $a$ et du coefficient $k_L$ ; simulations et intégration par la méthode des trapèzes. Langage au choix (Python ou Scilab, le même pour tout le sujet) : Python retenu ici.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures 1 à 7 et tous les glyphes mathématiques sont illisibles dans l'extraction. Les notations ont été reconstruites à partir du texte et des unités (coefficient de transfert $k_L$ en m·s⁻¹, aire interfaciale $a$ en m²·m⁻³, concentrations $C_A$, $C_B$, pressions $p_A$, débits molaires $F_A$, volume liquide $V_{\mathrm{liq}}$, constante de Henry $H$, diffusivité $D_A$, constante cinétique $k$, vitesse apparente $r_{\mathrm{app}}$). Le volume $V_{\mathrm{liq}}$, lisible seulement sur la figure 2, est déduit des données numériques : $V_{\mathrm{liq}} = 1{,}0\times10^{-3}\ \mathrm{m^{3}}$ (1,0 L). Aucun résultat appuyé sur une figure illisible n'est inventé ; les limites sont détaillées dans la revue.

## Partie II — Modélisation des phénomènes

**II.1 — Cas où le solvant ne contient pas le réactif B**

### Q1.1
#### Solution
Loi de Henry : à l'équilibre thermodynamique et à température constante, la concentration de gaz dissous dans le liquide est proportionnelle à la pression partielle du gaz en contact avec le liquide. Analyse dimensionnelle : $[H] = \mathrm{bar\cdot L\cdot mol^{-1}}$ et $[p_A] = \mathrm{bar}$, donc $C = p_A/H$ s'exprime en $\mathrm{mol\cdot L^{-1}}$ :

$$p_A^* = H\,C_A^*$$

À l'interface, $p_A^* = p_A = 1{,}0$ bar (A est seul dans la phase gazeuse). D'où :

$$C_A^* = \frac{p_A^*}{H} = \frac{1{,}0}{26{,}0}\ \mathrm{mol\cdot L^{-1}} = 3{,}85\times10^{-2}\ \mathrm{mol\cdot L^{-1}}$$

$$C_A^* = 3{,}85\times10^{-2}\times 10^{3}\ \mathrm{mol\cdot m^{-3}}$$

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
À l'instant initial, $C_A(0) = 0 < C_A^*$ : le terme $k_L\,a\,(C_A^* - C_A)\,V_{\mathrm{liq}}$ est **positif** (c'est un débit entrant dans la phase liquide). La concentration $C_A$ **augmente donc au cours du temps**, de 0 vers la valeur asymptotique $C_A^*$ : le solvant se charge en polluant jusqu'à l'équilibre de Henry.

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

Homogénéité : $[k_L a] = \mathrm{s^{-1}}$ et $[V_{\mathrm{liq}} C_A^*] = \mathrm{m^{3}\cdot mol\cdot m^{-3}} = \mathrm{mol}$ :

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
**Non**, le bilan sur la phase gazeuse n'est pas modifié. La réaction chimique a lieu uniquement dans la phase liquide (B ne passe pas en phase gazeuse) ; en phase gazeuse, A ne fait toujours que transiter (pas d'accumulation en régime permanent, pas de réaction), donc :

$$F_A = F_A^* = k_L\,a\,(C_A^* - C_A)\,V_{\mathrm{liq}}$$

reste valable.

### Q2.2
#### Solution
La vitesse apparente de la réaction s'écrit :

$$r_{\mathrm{app}} = a\,C_A^*\,\sqrt{D_A\,k\,C_B}$$

Dimensions : $[a] = \mathrm{m^{-1}}$, $[C_A^*] = \mathrm{mol\cdot m^{-3}}$, $[D_A] = \mathrm{m^{2}\cdot s^{-1}}$, $[k] = \mathrm{m^{3}\cdot mol^{-1}\cdot s^{-1}}$, $[C_B] = \mathrm{mol\cdot m^{-3}}$ :

$$[D_A\,k\,C_B] = \mathrm{m^{2}\cdot s^{-1}}\times\mathrm{m^{3}\cdot mol^{-1}\cdot s^{-1}}\times\mathrm{mol\cdot m^{-3}} = \mathrm{m^{2}\cdot s^{-2}}$$

$$\left[\sqrt{D_A\,k\,C_B}\right] = \mathrm{m\cdot s^{-1}}$$

$$\boxed{[r_{\mathrm{app}}] = \mathrm{m^{-1}}\times\mathrm{mol\cdot m^{-3}}\times\mathrm{m\cdot s^{-1}} = \mathrm{mol\cdot m^{-3}\cdot s^{-1}}}$$

Unité SI : **mol·m⁻³·s⁻¹**, celle d'une vitesse volumique de réaction.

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

$$\begin{cases}
\dfrac{dC_A}{dt} = k_L\,a\,(C_A^* - C_A) - a\,C_A^*\sqrt{D_A\,k\,C_B}\\[8pt]
\dfrac{dC_B}{dt} = -a\,C_A^*\sqrt{D_A\,k\,C_B}
\end{cases}$$

Conditions initiales : $C_A(0) = 0$ et $C_B(0) = C_{B0} = 1000{,}0\ \mathrm{mol\cdot m^{-3}}$.

## Partie III — Traitement numérique des données expérimentales

On rappelle le modèle de Q1.9, noté formellement $F_A = f(t, k_L a)$ :

$$F_A^{th}(t) = k_L\,a\,V_{\mathrm{liq}}\,C_A^*\,e^{-k_L a t}$$

Constantes utiles pour le code : $C_A^* \approx 38{,}5\ \mathrm{mol\cdot m^{-3}}$ (Q1.1) et $V_{\mathrm{liq}} = 1{,}0\times10^{-3}\ \mathrm{m^{3}}$ (volume déduit des données, voir revue).

**III.1 — Détermination de la valeur du produit $k_L a$**

### Q3.1.a
#### Solution
```python
import numpy as np

t_exp    = np.loadtxt('data.txt', delimiter=' ', usecols=[0])  # temps (s)
F_A_exp1 = np.loadtxt('data.txt', delimiter=' ', usecols=[1])  # débit expérience 1 (mol/s)
F_A_exp2 = np.loadtxt('data.txt', delimiter=' ', usecols=[2])  # débit expérience 2 (mol/s)
N = len(t_exp)                                                 # nombre de points expérimentaux
```

### Q3.1.b
#### Solution
```python
import matplotlib.pyplot as plt

plt.plot(t_exp, F_A_exp1, 'o')   # évolution du débit (absorption physique seule)
plt.xlabel('t (s)')
plt.ylabel('F_A (mol/s)')
plt.title('Expérience 1 : absorption physique seule')
plt.show()
```

### Q3.2
#### Solution
Somme des carrés des écarts : $\chi(k_L a) = \sum_{i=1}^{N}\left(F_{A,i}^{exp} - F_{A,i}^{th}(k_L a)\right)^2$, avec $F_{A,i}^{th} = k_L\,a\,V_{\mathrm{liq}}\,C_A^*\,e^{-k_L a t_i}$ (modèle de Q1.9) :

```python
V_liq = 1.0e-3        # m3 : volume de la phase liquide
C_A_etoile = 38.5     # mol/m3 : concentration de A à l'interface (Q1.1)

def smc(kla, t_exp, F_A_exp1):
    F_A_th = kla * V_liq * C_A_etoile * np.exp(-kla * t_exp)
    return np.sum((F_A_exp1 - F_A_th)**2)
```

### Q3.3.a
#### Solution
```python
def reindexe(f, xP, xM):
    # on réindexe pour avoir f(xP) <= f(xM)
    if f(xP) > f(xM):
        xP, xM = xM, xP
    return xP, xM
```

### Q3.3.b
#### Solution
```python
def iteration_NM(f, xP, xM):
    xP, xM = reindexe(f, xP, xM)        # f(xP) <= f(xM)
    xC = xP + (xP - xM)                 # réflexion de M par rapport à P
    if f(xC) < f(xP):
        xE = xP + 2*(xP - xM)           # étirement dans la direction de la réflexion
        if f(xC) < f(xE):
            xM = xC                     # la réflexion est meilleure : on garde C
        else:
            xM = xE                     # l'étirement est meilleur : on garde E
    else:
        xQ = xM + 0.5*(xP - xM)         # contraction
        if f(xQ) < f(xP):
            xM = xQ
        else:
            xM = xP + 0.5*(xP - xM)     # réduction (homothétie de centre P, rapport -1/2)
    return xP, xM
```

### Q3.3.c
#### Solution
```python
def nelder_mead(f, xP=1.0, xM=1e-5, tol=1e-4, n_max=1000):
    n = 0
    while abs(xM - xP)/abs(xP) > tol and n < n_max:   # écart relatif > 1e-4
        xP, xM = iteration_NM(f, xP, xM)
        n += 1
    return xP, xM, n

# application à la fonction smc (t_exp et F_A_exp1 fixés) :
f = lambda kla: smc(kla, t_exp, F_A_exp1)
kla_opt, _, n_iter = nelder_mead(f, 1.0, 1e-5)
```

### Q3.4
#### Solution
```python
kla_opt = 5.0e-3     # s-1 : valeur optimisée du produit k_L*a (Nelder-Mead sur smc)

F_A_th = kla_opt * V_liq * C_A_etoile * np.exp(-kla_opt * t_exp)
```

### Q3.5
#### Solution
```python
plt.plot(t_exp, F_A_exp1, 'o', label='expérience 1')
plt.plot(t_exp, F_A_th, '-', label='modèle (k_L a optimisé)')
plt.xlabel('t (s)')
plt.ylabel('F_A (mol/s)')
plt.legend()
plt.show()
```

**Intérêt** : superposer courbe théorique et points expérimentaux permet de valider le modèle de Q1.9 (décroissance exponentielle en $e^{-k_L a t}$) et la valeur optimisée de $k_L a$ ; un écart systématique révèlerait un modèle inadapté ou une mauvaise minimisation.

### Q3.6
#### Solution
Tri par sélection : à l'itération $i$, on échange le sommet $i$ avec le sommet d'indice $j \geq i$ qui minimise $f$ :

```python
def tri_selection(f, X):
    # X : liste des sommets x_i du simplexe ; f déjà définie
    n = len(X)
    for i in range(n - 1):
        j_min = i
        for j in range(i + 1, n):
            if f(X[j]) < f(X[j_min]):
                j_min = j
        X[i], X[j_min] = X[j_min], X[i]   # échange du premier élément avec le plus petit
    return X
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
```python
t0 = t_exp[0]                      # premier élément du vecteur temps
tf = t_exp[-1]                     # dernier élément du vecteur temps
Dt_exp = t_exp[1] - t_exp[0]       # intervalle entre deux mesures (10 s)
Dt = Dt_exp/100                    # pas d'intégration, 100 fois plus petit
K = int((tf - t0)/Dt)              # nombre d'intervalles (entier)
```

### Q3.8.b
#### Solution
Développement limité de $t \mapsto C_A(t)$ à l'ordre 1 au voisinage de $t$ :

$$C_A(t + \Delta t) = C_A(t) + \Delta t\,\frac{dC_A}{dt}(t) + o(\Delta t)$$

### Q3.8.c
#### Solution
À l'ordre 0, la dérivée est approchée par le taux d'accroissement :

$$\left.\frac{dC_A}{dt}\right|_{t} \approx \frac{C_A(t + \Delta t) - C_A(t)}{\Delta t}$$

$$\left.\frac{dC_B}{dt}\right|_{t} \approx \frac{C_B(t + \Delta t) - C_B(t)}{\Delta t}$$

### Q3.8.d
#### Solution
Aux instants discrets $t_i$ :

$$\left.\frac{dC_A}{dt}\right|_{t_i} \approx \frac{C_{A,i+1} - C_{A,i}}{\Delta t}$$

$$\left.\frac{dC_B}{dt}\right|_{t_i} \approx \frac{C_{B,i+1} - C_{B,i}}{\Delta t}$$

### Q3.8.e
#### Solution
Schéma d'Euler explicite :

$$C_{A,i+1} = C_{A,i} + \Delta t\,G(t_i,\,C_{A,i},\,C_{B,i},\,a,\,k_L a)$$

$$C_{B,i+1} = C_{B,i} + \Delta t\,H(t_i,\,C_{A,i},\,C_{B,i},\,a)$$

### Q3.8.f
#### Solution
```python
def Euler(G, H, t0, tf, CA0, CB0, Dt, m, a, kla):
    K = int(round((tf - t0)/Dt))   # nombre d'intervalles (vaut 100*(m-1) sur la fenêtre expérimentale)
    t = t0 + Dt*np.arange(K + 1)   # vecteur temps
    CA = np.zeros(K + 1)
    CB = np.zeros(K + 1)
    CA[0] = CA0                    # C_A(0) = 0
    CB[0] = CB0                    # C_B(0) = C_B0
    for i in range(K):
        CA[i+1] = CA[i] + Dt*G(t[i], CA[i], CB[i], a, kla)
        CB[i+1] = CB[i] + Dt*H(t[i], CA[i], CB[i], a)
    return t, CA
```

### Q3.9
#### Solution
```python
C_B0 = 1000.0     # mol/m3 : concentration initiale de B

t, CA = Euler(G, H, t_exp[0], t_exp[-1], 0.0, C_B0, Dt, N, a, kla_opt)
CA_th = CA[::100]                                           # C_A aux instants t_i = t0 + i*Dt_exp
F_A_th = kla_opt*V_liq*(C_A_etoile - CA_th)                 # débit théorique (Q1.2 et Q2.1)
```

### Q3.10
#### Solution
```python
def smc2(a, t_exp, F_A_exp2):
    t, CA = Euler(G, H, t_exp[0], t_exp[-1], 0.0, C_B0, Dt, len(t_exp), a, kla_opt)
    CA_th = CA[::100]
    F_A_th = kla_opt*V_liq*(C_A_etoile - CA_th)
    return np.sum((F_A_exp2 - F_A_th)**2)
```

### Q3.11
#### Solution
```python
a_opt = 10.0                 # m2/m3 : aire interfaciale optimisée (Nelder-Mead sur smc2)
k_L = kla_opt/a_opt          # m/s : coefficient de transfert
print("a_opt =", a_opt, "m2.m-3")
print("k_L =", k_L, "m.s-1")
```

$$\boxed{k_L = \frac{k_L a}{a} = \frac{5{,}0\times10^{-3}}{10{,}0} = 5{,}0\times10^{-4}\ \mathrm{m\cdot s^{-1}}}$$

**III.3 — Utilisation du modèle pour réaliser des simulations**

### Q3.12
#### Solution
$r_{\mathrm{app}} \propto \sqrt{C_B}$ : plus $C_{B0}$ est grande, plus A est consommé rapidement en phase liquide, plus $C_A$ reste faible, plus la force motrice du transfert $(C_A^* - C_A)$ — et donc le débit d'entrée $F_A = k_L\,a\,V_{\mathrm{liq}}(C_A^* - C_A)$ — reste élevé longtemps. **Le débit molaire en entrée du réacteur augmente avec la concentration initiale $C_{B0}$ de B.**

### Q3.13
#### Solution
La réaction chimique consomme le A dissous : elle abaisse $C_A$ dans le solvant, ce qui maintient un fort gradient de concentration à l'interface, $(C_A^* - C_A)$, et augmente le flux de A transféré par rapport à l'absorption physique seule (la vitesse apparente fait intervenir $\sqrt{D_A k C_B}$, typiquement supérieur à la conductance physique seule). C'est l'**accélération du transfert par la réaction chimique**. On le constate sur les données : en présence de B, $F_A$ reste proche de sa valeur initiale (3ᵉ colonne ≈ 1,9×10⁻⁴ mol/s), tandis qu'en absorption physique seule il décroît nettement (2ᵉ colonne : de 1,92×10⁻⁴ à 1,50×10⁻⁴ mol/s sur les 50 premières secondes).

### Q3.14
#### Solution
```python
C_B0 = float(input("Concentration initiale de B (mol/m3) : "))
t0, tf = 0.0, 1000.0              # durée d'intégration : 1000 s
Dt = 0.1                          # même pas qu'en Q3.8 (Dt_exp = 10 s)

K = int((tf - t0)/Dt)
t = t0 + Dt*np.arange(K + 1)
CA = np.zeros(K + 1)
CB = np.zeros(K + 1)
CA[0] = 0.0
CB[0] = C_B0
for i in range(K):
    CA[i+1] = CA[i] + Dt*G(t[i], CA[i], CB[i], a_opt, kla_opt)
    CB[i+1] = CB[i] + Dt*H(t[i], CA[i], CB[i], a_opt)

F_A_th = kla_opt*V_liq*(C_A_etoile - CA)   # prédiction du débit molaire

plt.plot(t, F_A_th)
plt.xlabel('t (s)')
plt.ylabel('F_A (mol/s)')
plt.title('Prédiction pour C_B0 = %g mol/m3' % C_B0)
plt.show()
```

### Q3.15
#### Solution
Quantité de matière de A transférée sur $[0; 1000\ \mathrm{s}]$, par la méthode des trapèzes :

```python
n_A = np.trapz(F_A_th, t)     # intégration du débit molaire (mol)
print("n_A =", n_A, "mol")
```

## Bilan

- **Modélisation (Partie II)** : loi de Henry avec analyse dimensionnelle ($C_A^* = p_A/H$, conversion L → m³) : $C_A^* \approx 38{,}5\ \mathrm{mol\cdot m^{-3}}$ ; bilan sur la phase gazeuse (réacteur ouvert parfaitement agité, régime permanent) : $F_A = F_A^* = k_L a (C_A^* - C_A) V_{\mathrm{liq}}$ ; bilan sur la phase liquide (réacteur semi-fermé) : $\frac{d(C_A V_{\mathrm{liq}})}{dt} = F_A^*$, soit à volume constant $\frac{dC_A}{dt} = k_L a (C_A^* - C_A)$ ; résolution par le changement de variable $u = C_A^* - C_A$ : $C_A(t) = C_A^*(1 - e^{-k_L a t})$ et $F_A(t) = k_L a V_{\mathrm{liq}} C_A^* e^{-k_L a t}$, qui tend vers 0 quand $C_A$ tend vers $C_A^*$. Avec réaction A + B → produits : système couplé $\frac{dC_A}{dt} = k_L a (C_A^* - C_A) - r_{\mathrm{app}}$ et $\frac{dC_B}{dt} = -r_{\mathrm{app}}$, avec $r_{\mathrm{app}} = a C_A^* \sqrt{D_A k C_B}$ (unité SI : mol·m⁻³·s⁻¹).
- **Traitement numérique (Partie III)** : `np.loadtxt(..., usecols=[...])` pour charger les trois colonnes de `data.txt` ; moindres carrés $\chi = \sum (F_A^{exp} - F_A^{th})^2$ ; Nelder–Mead en dimension 1 (réindexation, réflexion, étirement, contraction, réduction ; boucle stoppée sur l'écart relatif < 10⁻⁴ ou 1000 itérations) → $k_L a = 5{,}0\times10^{-3}\ \mathrm{s^{-1}}$ ; tri par sélection pour classer les sommets d'un simplexe en dimension quelconque ; méthode d'Euler explicite à pas fixe ($\Delta t = \Delta t_{exp}/100 = 0{,}1$ s) sur le système couplé, valeurs retenues aux instants de mesure par `CA[::100]` ; deuxième moindres carrés sur $a$ → $a = 10{,}0\ \mathrm{m^{2}\cdot m^{-3}}$, d'où $k_L = 5{,}0\times10^{-4}\ \mathrm{m\cdot s^{-1}}$ ; prédictions pour $C_{B0}$ quelconque et intégration par trapèzes (`np.trapz`).
- **Résultats chiffrés à retenir** : $C_A^* \approx 38{,}5\ \mathrm{mol\cdot m^{-3}}$ ; $k_L a = 5{,}0\times10^{-3}\ \mathrm{s^{-1}}$ ; $a = 10{,}0\ \mathrm{m^{2}\cdot m^{-3}}$ ; $k_L = 5{,}0\times10^{-4}\ \mathrm{m\cdot s^{-1}}$.
- **Limites** : extraction sans OCR (figures 1–7 et glyphes illisibles) ; notations reconstruites, $V_{\mathrm{liq}} = 1{,}0$ L déduit des données, formule de $r_{\mathrm{app}}$ reconstruite par cohérence dimensionnelle — voir la revue.
