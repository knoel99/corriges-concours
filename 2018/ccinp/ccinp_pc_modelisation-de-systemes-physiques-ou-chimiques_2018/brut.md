# CCINP PC — Modélisation de systèmes physiques ou chimiques 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique PC (PCMS006), session 2018, jeudi 3 mai, 8 h – 12 h, calculatrices autorisées. Le sujet comporte deux parties et une annexe (fonctions Python de `numpy` et `matplotlib.pyplot`) : **42 questions** sur un seul problème, l'étude de la **stabilité thermique d'un réacteur fermé parfaitement agité à double enveloppe** siège d'une réaction exothermique $\mathrm{A} \to \mathrm{B}$.

- **Partie I — Modélisation du réacteur** : étalonnage thermique sans réaction (bilan d'énergie, coefficient de transfert à la paroi $h$, temps caractéristique $\tau$, Q1–Q7) ; réaction exothermique d'ordre 1 (loi d'Arrhenius, bilan de matière, taux de conversion, bilan enthalpique, paramètre $B$, Q8–Q17) ; stabilité en marche adiabatique (Q18–Q20).
- **Partie II — Traitement numérique des données en Python** : régression linéaire simple sous forme matricielle (Q21–Q26) ; prédiction du comportement thermique par méthode d'Euler implicite à pas fixe résolue par Newton-Raphson à chaque pas (Q27–Q42).

**Limite de la source** : le sujet a été extrait en texte sans OCR des symboles mathématiques et des figures ; les notations ont été reconstituées d'après le texte (notamment $T$, $T_p$, $\rho$, $V$, $c_p$, $P_{ch}$, $h$, $S$, $\Theta$, $\tau$, $v$, $c_A$, $k$, $k_0$, $E_a$, $x$, $\Delta_r H^\circ$, $B$, $t$, $\Delta t$). Les figures 1 à 5 sont des images sans texte : pour les questions qui s'y appuient (Q3, Q7), la valeur lue est recoupée avec les données chiffrées du texte, et la limite est signalée dans la revue.

## Partie I — Modélisation du réacteur fermé parfaitement agité avec double enveloppe

**I.1 — Étalonnage thermique du réacteur (absence de réaction)**

### Q1
#### Solution
Bilan d'énergie (équation (1)) appliqué à la phase réactionnelle (liquide) pendant la chauffe :

$$\rho\,V\,c_p\,\frac{dT}{dt} = P_{ch} - h\,S\,(T - T_p)$$

Interprétation des trois termes, tous homogènes à une puissance (W) :

- $\rho\,V\,c_p\,\dfrac{dT}{dt}$ : **puissance accumulée** par la phase liquide (variation d'énergie interne à volume constant ; liquide incompressible, capacité thermique massique $c_p$ supposée constante) ;
- $P_{ch}$ : **puissance thermique cédée** au milieu réactionnel par la résistance chauffante (96,0 W) ;
- $h\,S\,(T-T_p)$ : **puissance cédée à la paroi** (loi de Newton), évacuée vers le fluide caloporteur de la double enveloppe ; $h$ est le coefficient de transfert thermique global (convection côté réaction + conduction dans la paroi).

Homogénéité : $[\rho V c_p\, dT/dt] = \mathrm{kg\,m^{-3}\cdot m^3\cdot J\,kg^{-1}\,K^{-1}\cdot K\,s^{-1}} = \mathrm{J\,s^{-1}} = W}$ ; $[hS(T-T_p)] = \mathrm{W\,m^{-2}\,K^{-1}\cdot m^2\cdot K = W}$.

### Q2
#### Solution
En régime permanent, $dT/dt = 0$, donc :

$$\boxed{T - T_p = \frac{P_{ch}}{h\,S}}$$

### Q3
#### Solution
Lecture de la figure 2a (valeur asymptotique atteinte en régime permanent) : $T - T_p \approx 40\ \mathrm{K}$ (soit $T \approx 360$ K), valeur cohérente avec l'ordonnée à l'origine 3,68 de la figure 3 ($e^{3{,}68} \approx 39{,}6$ K, voir Q7). Alors :

$$h = \frac{P_{ch}}{S\,(T-T_p)}$$

$$\boxed{h \approx 3{,}0\times 10^{2}\ \mathrm{W\,m^{-2}\,K^{-1}} \; (= 300\ \mathrm{W\,m^{-2}\,K^{-1}})}$$

### Q4
#### Solution
En divisant l'équation (1) par $\rho V c_p$ :

$$\frac{dT}{dt} = \frac{P_{ch}}{\rho V c_p} + \frac{T_p - T}{\dfrac{\rho V c_p}{h S}}$$

soit, sous la forme de l'équation (2) :

$$\boxed{\frac{dT}{dt} = \Theta + \frac{T_p - T}{\tau}}$$

avec :

$$\boxed{\Theta = \frac{P_{ch}}{\rho\,V\,c_p}}$$

$$\boxed{\tau = \frac{\rho\,V\,c_p}{h\,S}}$$

Homogénéité de $\tau$ : $[\tau] = \dfrac{\mathrm{J\,K^{-1}}}{\mathrm{W\,K^{-1}}} = \mathrm{s}$ (c'est bien un temps). Numériquement : $\Theta = 96{,}0/180 = 0{,}533\ \mathrm{K\,s^{-1}}$ et $\tau = 180/(300\times 8{,}0\times 10^{-3}) = 75$ s.

### Q5
#### Solution
Oui : pendant le refroidissement, la résistance chauffante est coupée, donc $P_{ch} = 0$ et $\Theta = 0$. Le bilan devient :

$$\boxed{\frac{dT}{dt} = \frac{T_p - T}{\tau}}$$

### Q6
#### Solution
Résolution de $\dfrac{dT}{dt} = \dfrac{T_p - T}{\tau}$, équation linéaire du premier ordre, avec la condition initiale $T(0) = T_i$ (température initiale de la phase de refroidissement) :

$$\boxed{T(t) - T_p = (T_i - T_p)\,e^{-t/\tau}}$$

### Q7
#### Solution
En passant au logarithme : $\ln(T - T_p) = -\dfrac{t}{\tau} + \ln(T_i - T_p)$. La droite de la figure 3, $y = -1{,}33\times 10^{-2}\,t + 3{,}68$, s'identifie à cette équation : la pente vaut $-1/\tau$, donc :

$$\tau = \frac{1}{1{,}33\times 10^{-2}} \approx 75{,}2\ \mathrm{s} \approx 75\ \mathrm{s}$$

Le coefficient de transfert s'en déduit par $\tau = \rho V c_p/(hS)$ :

$$h = \frac{\rho V c_p}{\tau S}$$

$$\boxed{h \approx 3{,}0\times 10^{2}\ \mathrm{W\,m^{-2}\,K^{-1}}}$$

C'est la même valeur qu'en Q3 (aux arrondis de lecture près) : **les deux expériences conduisent au même couple $(\tau, h)$**, ce qui valide le modèle. (L'ordonnée à l'origine 3,68 donne $T_i - T_p = e^{3{,}68} \approx 39{,}6$ K, cohérent avec la valeur asymptotique de la figure 2a lue en Q3.)

**I.2 — Étude d'une réaction exothermique en réacteur fermé à double enveloppe**

### Q8
#### Solution
Réaction d'ordre 1 par rapport à A : la vitesse de réaction par unité de volume de mélange réactionnel est :

$$\boxed{v = k\,c_A}$$

Dimensions : $[v] = \mathrm{mol\,m^{-3}\,s^{-1}}$ dans le SI (et $[k] = \mathrm{s^{-1}}$).

### Q9
#### Solution
Loi d'Arrhenius :

$$\boxed{k = k_0\,\exp\!\left(-\frac{E_a}{R\,T}\right)}$$

Dimensions SI : $[k] = [k_0] = \mathrm{s^{-1}}$ ; $[E_a] = \mathrm{J\,mol^{-1}}$ (avec $R$ en $\mathrm{J\,mol^{-1}\,K^{-1}}$).

### Q10
#### Solution
Bilan de matière sur A dans le réacteur fermé parfaitement agité, de volume $V$ constant : la quantité de A varie uniquement par la réaction, $V\,dc_A = -V\,v\,dt$, donc :

$$\boxed{\frac{dc_A}{dt} = -\,v(t, c_A, T)}$$

$$v(t, c_A, T) = k(T)\,c_A$$

### Q11
#### Solution
En marche isotherme, $k$ est constant : $\dfrac{dc_A}{dt} = -k\,c_A$ s'intègre avec $c_A(0) = c_{A0}$ :

$$\boxed{c_A(t) = c_{A0}\,e^{-k\,t}}$$

### Q12
#### Solution
Par définition $x = \dfrac{c_{A0} - c_A}{c_{A0}}$, donc $c_A = c_{A0}(1-x)$ ; en régime isotherme :

$$\boxed{x(t) = 1 - e^{-k\,t}}$$

### Q13
#### Solution
En marche quelconque, $c_A = c_{A0}(1-x)$ et $\dfrac{dc_A}{dt} = -c_{A0}\dfrac{dx}{dt} = -k(T)\,c_{A0}(1-x)$, d'où :

$$\boxed{\frac{dx}{dt} = k(T)\,(1-x)}$$

### Q14
#### Solution
Le terme source est $Q(t, x, T) = -\Delta_r H^\circ \times v \times V$, donc :

$$[Q] = \mathrm{J\,mol^{-1}} \times \mathrm{mol\,m^{-3}\,s^{-1}} \times \mathrm{m^{3}}$$

$$\boxed{[Q] = \mathrm{J\,s^{-1}} = W \ \text{(une puissance)}}$$

### Q15
#### Solution
**Système** : la phase réactionnelle (le liquide, solvant + réactif A + produit B), contenue dans le réacteur fermé de volume $V$ constant, parfaitement agité (T uniforme), les capacités thermiques des réactifs, produits et accessoires étant négligées devant celle du solvant : le système a une capacité thermique $C = \rho V c_p$. Bilan enthalpique (premier principe à $V$ constant, sans travail autre que celui des forces de pression, nul ici) :

$$\rho V c_p\,\frac{dT}{dt} = Q(t,x,T) - h\,S\,(T - T_p)$$

$$Q(t,x,T) = -\Delta_r H^\circ\,V\,v$$

Or $v = k\,c_A = k\,c_{A0}(1-x) = c_{A0}\,\dfrac{dx}{dt}$ (d'après Q13). En divisant par $\rho V c_p$ :

$$\frac{dT}{dt} = \underbrace{\frac{-\Delta_r H^\circ\,c_{A0}}{\rho\,c_p}}_{B}\,\frac{dx}{dt} - \frac{T - T_p}{\tau}$$

avec $\tau = \rho V c_p/(hS)$, d'où l'équation (4) :

$$\boxed{\frac{dT}{dt} = B\,\frac{dx}{dt} - \frac{T - T_p}{\tau}}$$

$$\boxed{B = \frac{-\Delta_r H^\circ\,c_{A0}}{\rho\,c_p}}$$

$$\boxed{\tau = \frac{\rho\,V\,c_p}{h\,S}}$$

### Q16
#### Solution
$$\boxed{B = \frac{-\Delta_r H^\circ\,c_{A0}}{\rho\,c_p}}$$

Dimension : $[B] = \dfrac{\mathrm{J\,mol^{-1}\cdot mol\,m^{-3}}}{\mathrm{kg\,m^{-3}\cdot J\,kg^{-1}\,K^{-1}}} = \mathrm{K}$ (une température).

### Q17
#### Solution
$$B = \frac{360{,}0\times 10^{3} \times 500{,}0}{1000{,}0 \times 1800{,}0}$$

$$\boxed{B = 100\ \mathrm{K}}$$

**I.3 — Stabilité thermique du réacteur**

### Q18
#### Solution
En fonctionnement adiabatique, aucun échange avec la paroi : $h = 0$. L'équation (4) devient :

$$\boxed{\frac{dT}{dt} = B\,\frac{dx}{dt}}$$

### Q19
#### Solution
Par intégration entre l'instant initial ($T = T_0$, $x = 0$) et l'instant courant :

$$\boxed{T = T_0 + B\,x}$$

### Q20
#### Solution
En fin de réaction, $x = 1$ et $T_0 = T_p = 320{,}0$ K :

$$T_f = T_0 + B$$

La température maximale admissible est $T_{max} = 1{,}25\,T_p = 400$ K. Comme :

$$\boxed{T_f = 420\ \mathrm{K} > T_{max} = 400\ \mathrm{K}}$$

**le réacteur est thermiquement instable en marche adiabatique** (risque d'emballement thermique). Le paramètre $B$ est l'**élévation adiabatique de température pour une conversion totale** ($x = 1$) : c'est la température que gagnerait le milieu si toute la chaleur de réaction restait dans le réacteur.

## Partie II — Traitement numérique des données expérimentales (Python)

**II.1 — Détermination des paramètres d'un modèle par régression linéaire**

Le modèle affine est $y_i = a\,t_i + b$ (équation (5)), avec $y_i = \ln(T_i - T_p)$ et $t_i$ le temps. Sous forme matricielle $Y = X\beta$ avec $X_{i,1} = t_i$, $X_{i,2} = 1$ et $\beta = \begin{pmatrix} a \\ b \end{pmatrix}$, les moindres carrés donnent $\beta = (X^T X)^{-1} X^T Y$.

### Q21
#### Solution
$$X^{T}X = \begin{pmatrix} \sum_{i=1}^{N} t_i^{2} & \sum_{i=1}^{N} t_i \\ \sum_{i=1}^{N} t_i & N \end{pmatrix}$$

$$X^{T}Y = \begin{pmatrix} \sum_{i=1}^{N} t_i\,y_i \\ \sum_{i=1}^{N} y_i \end{pmatrix}$$

et les coefficients de la matrice $X$ (à $N$ lignes et 2 colonnes) sont :

$$\boxed{X_{i,1} = t_i}$$

$$\boxed{X_{i,2} = 1 \qquad (1 \le i \le N)}$$

### Q22
#### Solution
```python
X = np.zeros((N, 2))     # matrice à N lignes et 2 colonnes
X[:, 0] = t              # première colonne : les t_i (vecteur t déjà créé)
X[:, 1] = 1.0            # deuxième colonne : des 1
```

### Q23
#### Solution
```python
A = X.T @ X              # ou np.dot(X.T, X)
```

$A = X^T X$ est une matrice **2 × 2**.

### Q24
#### Solution
```python
B = X.T @ Y              # ou np.dot(X.T, Y)
```

$B = X^T Y$ est un vecteur colonne de dimensions **2 × 1**.

### Q25
#### Solution
```python
def inv_mat(M):
    return np.linalg.inv(M)   # renvoie l'inverse de la matrice M (2 x 2)
```

### Q26
#### Solution
```python
beta = inv_mat(A) @ B        # beta = (X^T X)^(-1) X^T Y, vecteur 2 x 1
a = beta[0, 0]               # pente du modèle y = a*t + b
b = beta[1, 0]               # ordonnée à l'origine
```

**II.2 — Prédiction du comportement thermique du réacteur (Euler implicite + Newton-Raphson)**

Le système (équation (6)) s'écrit $\dfrac{dx}{dt} = f_1(t,x,T)$ et $\dfrac{dT}{dt} = f_2(t,x,T)$ avec :

$$f_1(t,x,T) = k(T)\,(1-x)$$

$$f_2(t,x,T) = B\,k(T)\,(1-x) - \frac{T - T_p}{\tau}$$

et $k(T) = k_0\exp(-E_a/(RT))$.

### Q27
#### Solution
Développement limité rétrograde de $x$ à l'ordre 1 en $t + \Delta t$ :

$$x(t) = x(t+\Delta t) - \Delta t\,\frac{dx}{dt}(t+\Delta t) + o(\Delta t)$$

$$\boxed{x(t+\Delta t) = x(t) + \Delta t\,\frac{dx}{dt}(t+\Delta t) + o(\Delta t)}$$

### Q28
#### Solution
À l'ordre 0, la dérivée évaluée en $t+\Delta t$ s'approche par le taux d'accroissement rétrograde :

$$\boxed{\frac{dx}{dt}(t+\Delta t) \approx \frac{x(t+\Delta t) - x(t)}{\Delta t}}$$

### Q29
#### Solution
Même développement limité rétrograde pour $T$ :

$$\boxed{T(t+\Delta t) = T(t) + \Delta t\,\frac{dT}{dt}(t+\Delta t) + o(\Delta t)}$$

### Q30
#### Solution
$$\boxed{\frac{dT}{dt}(t+\Delta t) \approx \frac{T(t+\Delta t) - T(t)}{\Delta t}}$$

### Q31
#### Solution
Avec les notations discrètes ($x_n = x(t_n)$, $x_{n+1} = x(t_n + \Delta t)$) :

$$\boxed{\left(\frac{dx}{dt}\right)_{n+1} = \frac{x_{n+1} - x_n}{\Delta t}}$$

### Q32
#### Solution
En remplaçant dans le schéma implicite $x_{n+1} = x_n + \Delta t\,f_1(t_{n+1}, x_{n+1}, T_{n+1})$ :

$$\boxed{x_{n+1} \approx x_n + \Delta t\,f_1(t_{n+1}, x_{n+1}, T_{n+1})}$$

### Q33
#### Solution
$$\boxed{\left(\frac{dT}{dt}\right)_{n+1} = \frac{T_{n+1} - T_n}{\Delta t}}$$

### Q34
#### Solution
$$\boxed{T_{n+1} \approx T_n + \Delta t\,f_2(t_{n+1}, x_{n+1}, T_{n+1})}$$

### Q35
#### Solution
En regroupant les inconnues $x_{n+1}$ et $T_{n+1}$ à gauche :

$$\boxed{F_1(x_{n+1}, T_{n+1}) = x_{n+1} - x_n - \Delta t\,f_1(t_{n+1}, x_{n+1}, T_{n+1}) = 0}$$

$$\boxed{F_2(x_{n+1}, T_{n+1}) = T_{n+1} - T_n - \Delta t\,f_2(t_{n+1}, x_{n+1}, T_{n+1}) = 0}$$

### Q36
#### Solution
La matrice jacobienne $J = \begin{pmatrix} \partial F_1/\partial x_{n+1} & \partial F_1/\partial T_{n+1} \\ \partial F_2/\partial x_{n+1} & \partial F_2/\partial T_{n+1} \end{pmatrix}$ vaut :

$$\boxed{J = \begin{pmatrix} 1 - \Delta t\,\dfrac{\partial f_1}{\partial x} & -\Delta t\,\dfrac{\partial f_1}{\partial T} \\[3mm] -\Delta t\,\dfrac{\partial f_2}{\partial x} & 1 - \Delta t\,\dfrac{\partial f_2}{\partial T} \end{pmatrix}}$$

évaluée en $(x_{n+1}, T_{n+1})$. Avec $f_1 = k(T)(1-x)$ et $f_2 = Bk(T)(1-x) - (T-T_p)/\tau$, et $\dfrac{dk}{dT} = k\,\dfrac{E_a}{R\,T^2}$ :

$$\frac{\partial f_1}{\partial x} = -k$$

$$\frac{\partial f_1}{\partial T} = (1-x)\,k\,\frac{E_a}{R\,T^2}$$

$$\frac{\partial f_2}{\partial x} = -B\,k$$

$$\frac{\partial f_2}{\partial T} = B\,(1-x)\,k\,\frac{E_a}{R\,T^2} - \frac{1}{\tau}$$

### Q37
#### Solution
```python
def mat_Dg(x):
    # x : vecteur colonne [x_{n+1} ; T_{n+1}] à l'itération j
    # paramètres globaux : dt = 0.01, k0 = 5.0, Ea = 20000.0, B = 100.0, tau = 75, R = 8.314, T_p = 320.0
    k = k0 * np.exp(-Ea / (R * x[1, 0]))
    dk_dT = k * Ea / (R * x[1, 0]**2)          # dk/dT = k * Ea/(R*T^2)
    dF1_dx = 1 - dt * (-k)                     # 1 + dt*k
    dF1_dT = -dt * (1 - x[0, 0]) * dk_dT
    dF2_dx = -dt * (-B * k)                    # dt*B*k
    dF2_dT = 1 - dt * (B * (1 - x[0, 0]) * dk_dT - 1/tau)
    return np.array([[dF1_dx, dF1_dT],
                     [dF2_dx, dF2_dT]])
```

### Q38
#### Solution
Formule de récurrence (équation (8)) : $x^{(j+1)} = x^{(j)} - J(x^{(j)})^{-1} F(x^{(j)})$ :

```python
# x_old : vecteur [x_{n+1}^{(j)} ; T_{n+1}^{(j)}]
# X_euleri[i] = x_n, T_euleri[i] = T_n, t_euleri[i+1] = t_{n+1}
F = np.array([[x_old[0, 0] - X_euleri[i] - dt * f1(t_euleri[i+1], x_old[0, 0], x_old[1, 0])],
              [x_old[1, 0] - T_euleri[i] - dt * f2(t_euleri[i+1], x_old[0, 0], x_old[1, 0])]])
x_new = x_old - inv_mat(mat_Dg(x_old)) @ F     # inv_mat écrite en Q25
```

### Q39
#### Solution
Boucle itérative avec condition d'arrêt sur la température ($|T_{n+1}^{(j+1)} - T_{n+1}^{(j)}| \le 10^{-5}$ K), valeurs initiales $x^{(0)} = 0{,}5$ et $T^{(0)} = T_p + B/2$ :

```python
x_old = np.array([[0.5], [T_p + B/2]])   # valeurs initiales de l'itération de Newton
ecart = 1.0                              # pour entrer dans la boucle
while ecart > 1e-5:
    # calcul de x_new à partir de x_old (code de la question Q38) :
    F = np.array([[x_old[0, 0] - X_euleri[i] - dt * f1(t_euleri[i+1], x_old[0, 0], x_old[1, 0])],
                  [x_old[1, 0] - T_euleri[i] - dt * f2(t_euleri[i+1], x_old[0, 0], x_old[1, 0])]])
    x_new = x_old - inv_mat(mat_Dg(x_old)) @ F
    ecart = abs(x_new[1, 0] - x_old[1, 0])   # condition d'arrêt sur T_{n+1}
    x_old = x_new
```

### Q40
#### Solution
```python
N = int((t_f - t_0) / dt)      # avec t_0 = 0 s, t_f = 1000 s, dt = 0.01 s
```

$$N = \frac{t_f - t_0}{\Delta t}$$

$$\boxed{N = 100\,000 \ \text{intervalles}}$$

### Q41
#### Solution
```python
N = int((t_f - t_0) / dt)                 # Q40 : N = 100000
t_euleri = np.linspace(t_0, t_f, N + 1)   # vecteur des temps t_i
X_euleri = np.zeros(N + 1)                # vecteur des x_i
T_euleri = np.zeros(N + 1)                # vecteur des T_i
X_euleri[0] = 0.0                         # x(0) = 0
T_euleri[0] = T_p                         # T(0) = T_p = 320.0 K
for i in range(N):
    x_old = np.array([[X_euleri[i]], [T_euleri[i]]])   # init : valeurs au pas précédent
    ecart = 1.0
    while ecart > 1e-5:                   # Newton-Raphson (Q38-Q39) pour le pas i -> i+1
        F = np.array([[x_old[0, 0] - X_euleri[i] - dt * f1(t_euleri[i+1], x_old[0, 0], x_old[1, 0])],
                      [x_old[1, 0] - T_euleri[i] - dt * f2(t_euleri[i+1], x_old[0, 0], x_old[1, 0])]])
        x_new = x_old - inv_mat(mat_Dg(x_old)) @ F
        ecart = abs(x_new[1, 0] - x_old[1, 0])
        x_old = x_new
    X_euleri[i+1] = x_new[0, 0]           # x_{i+1}
    T_euleri[i+1] = x_new[1, 0]           # T_{i+1}
```

### Q42
#### Solution
```python
plt.plot(t_euleri, X_euleri, label='conversion x')
plt.plot(t_euleri, T_euleri, label='température T (K)')
plt.xlabel('t (s)')
plt.ylabel('x (-) / T (K)')
plt.title('Évolution de la conversion et de la température du réacteur')
plt.legend()
plt.show()
```

On obtient les courbes de la figure 5 : la conversion $x$ croît de 0 vers 1 (régime transitoire rapide devant le refroidissement) et la température $T$ monte jusqu'à un pic (réaction exothermique) puis redescend vers $T_p$ par échange avec la paroi (avec $\tau = 75$ s), avec $k_0 = 5{,}0\ \mathrm{s^{-1}}$, $E_a = 20\,000\ \mathrm{J\,mol^{-1}}$, $B = 100$ K, $\tau = 75$ s.

## Bilan

- **Modélisation thermique (Partie I)** : bilan d'énergie sur la phase liquide $\rho V c_p\,dT/dt = P_{ch} - hS(T-T_p)$, forme canonique $\dfrac{dT}{dt} = \Theta + \dfrac{T_p - T}{\tau}$ avec $\Theta = \dfrac{P_{ch}}{\rho V c_p}$ et $\tau = \dfrac{\rho V c_p}{hS}$ ; en refroidissement $\Theta = 0$ et $T - T_p = (T_i - T_p)e^{-t/\tau}$, d'où $\tau \approx 75$ s et $h \approx 3{,}0\times 10^2\ \mathrm{W\,m^{-2}\,K^{-1}}$.
- **Réaction exothermique** : $v = k c_A$, $k = k_0 e^{-E_a/(RT)}$, $dc_A/dt = -k c_A$, $dx/dt = k(T)(1-x)$ ; bilan enthalpique $\dfrac{dT}{dt} = B\dfrac{dx}{dt} - \dfrac{T-T_p}{\tau}$ avec $B = \dfrac{-\Delta_r H^\circ c_{A0}}{\rho c_p} = 100$ K (élévation adiabatique totale).
- **Stabilité adiabatique** : $T = T_0 + Bx$, donc $T_f = 420$ K $> T_{max} = 400$ K : le réacteur est **instable** en marche adiabatique.
- **Régression linéaire (Partie II.1)** : modèle $y = X\beta$, $\beta = (X^TX)^{-1}X^TY$ avec $X = [t,\ \mathbf{1}]$, codé avec `X.T @ X`, `X.T @ Y` et `np.linalg.inv`.
- **Euler implicite (Partie II.2)** : DL rétrograde $u_{n+1} = u_n + \Delta t\,f(t_{n+1}, u_{n+1})$ ; système non linéaire $F(x_{n+1}, T_{n+1}) = 0$ résolu par Newton-Raphson $x^{(j+1)} = x^{(j)} - J^{-1}F$ à chaque pas de temps ; intégration sur $[0; 1000]$ s avec $\Delta t = 0{,}01$ s (100 000 pas).
- **Limites** : figure 2a (valeur asymptotique ≈ 40 K) lue sur une image non OCR, recoupée avec l'ordonnée à l'origine 3,68 de la figure 3 ($e^{3{,}68} \approx 39{,}6$ K) et avec $\tau = 75$ s ; figure 5 non reproduite, courbes décrites qualitativement.
