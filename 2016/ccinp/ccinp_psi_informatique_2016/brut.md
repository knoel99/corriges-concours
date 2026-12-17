# CCINP PSI — Informatique 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique d'informatique du concours CCINP, filière PSI, session 2016 (PSIIN07, vendredi 6 mai 2016, 8 h – 11 h, durée 3 h, calculatrices interdites, toute documentation autre que l'annexe de syntaxe interdite). Le candidat choisit **un seul langage**, Python ou Scilab, pour toute l'épreuve ; les solutions ci-dessous sont rédigées en **Python** (les équivalents Scilab suivent les mêmes lignes, annexe p. 12 du sujet). Le sujet, inspiré de la **mission Cassini-Huygens**, comporte **24 questions** en deux parties :

- **Partie II — Acquisition d'images par l'imageur VIMS et compression des données (Q1 à Q16)** : taille mémoire d'un cube hyperspectral et taux de compression (Q1–Q2), entropie de Shannon et codage à longueur variable (Q3–Q7), prétraitement par modèle de luminance (Q8–Q11), prédiction–mappage et codage de Rice (Q12–Q16) ;
- **Partie III — Mise en orbite de la sonde autour de Saturne (Q17 à Q24)** : modélisation gravitationnelle à deux corps, Soleil et Vénus (Q17–Q18), résolution numérique par méthode d'Euler explicite (Q19–Q22), occupation mémoire de la simulation (Q23) et tracé de la norme de la vitesse (Q24).

**Limite de la source** : le sujet a été extrait en texte ; les figures 1 à 7 sont des images. Toutes les données utiles aux questions (tableaux 1 à 4, équation (2), tableau 2, constantes numériques) figurent dans le texte, donc aucune réponse ne dépend d'une figure illisible et aucune valeur n'est inventée.

## Partie II — Acquisition d'images par l'imageur VIMS et compression des données

### Q1
#### Solution
Le cube comporte 64 × 64 pixels spatiaux et 352 longueurs d'onde, chaque valeur étant codée sur 12 bits. Le nombre de valeurs vaut :

$$N = 64 \times 64 \times 352 = 1\,441\,792$$

La taille en octets (1 octet = 8 bits) vaut :

$$T = \frac{1\,441\,792 \times 12}{8} = 2\,162\,688 \text{ octets}$$

$$\boxed{T = 2\,162\,688 \text{ octets} \approx 2{,}16 \text{ Mo}}$$

### Q2
#### Solution
Le cahier des charges impose $T_c \leq 1$ Mo. En convention informatique, $1$ Mo $= 2^{20} = 1\,048\,576$ octets. Avec $\tau = \dfrac{T - T_c}{T}$ :

$$\tau = \frac{2\,162\,688 - 1\,048\,576}{2\,162\,688} = \frac{1\,114\,112}{2\,162\,688}$$

$$\boxed{\tau \approx 0{,}515 \text{ soit } 51{,}5\ \%}$$

(Si l'on lit 1 Mo $= 10^6$ octets, on obtient $\tau = \dfrac{1\,162\,688}{2\,162\,688} \approx 53{,}8\ \%$.)

### Q3
#### Solution
Dans la série $S_n$ de 10 termes, les effectifs sont : 4 apparaît 3 fois, 7 apparaît 3 fois, et 0, 1, 5, 8 apparaissent 1 fois chacune. Les probabilités sont donc $p_4 = p_7 = 0{,}3$ et $p_0 = p_1 = p_5 = p_8 = 0{,}1$. L'entropie de Shannon (équation (1)) vaut :

$$H(S_n) = -\left(2 \times 0{,}3\,\log_2 0{,}3 + 4 \times 0{,}1\,\log_2 0{,}1\right)$$

$$\boxed{H(S_n) \approx 2{,}37 \text{ bits par caractère}}$$

Le codage initial utilise 4 bits par caractère, donc le taux de compression limite vaut :

$$\tau_{\lim} = \frac{4 - H(S_n)}{4} = \frac{4 - 2{,}371}{4}$$

$$\boxed{\tau_{\lim} \approx 40{,}7\ \%}$$

La longueur moyenne obtenue avec le codage à longueur variable est de 2,4 bits par caractère, soit $\tau = \dfrac{4-2{,}4}{4} = 40\ \%$. On constate que $2{,}4 > H \approx 2{,}37$ : le codage ne descend pas sous la borne entropique de Shannon, et il s'en approche à 0,03 bit près, ce qui est cohérent.

### Q4
#### Solution
Le commentaire 1 décrit la ligne `valeurs = list(set(S))` :

```python
# valeurs = liste des valeurs distinctes (sans doublon) présentes dans la série S
```

### Q5
#### Solution
Étape 2 : pour chaque valeur distincte $v_i$, on compte ses occurrences `occ_i` et on forme la probabilité $p_i = n_i / n$ :

```python
n = len(S)
proba = []
for v in valeurs:
    occ_i = S.count(v)            # nombre d'occurrences de la valeur v
    proba.append(occ_i / n)       # probabilité p_i = n_i / n
```

### Q6
#### Solution
Étape 3 : calcul de l'entropie de Shannon $H = -\sum_i p_i \log_2 p_i$ :

```python
from math import log2
H = 0
for p in proba:
    H -= p * log2(p)              # H = - somme des p_i * log2(p_i)
return H
```

La fonction `entropie(S)` complète est donc : définition de `valeurs` (Q4), calcul de `proba` (Q5), puis cette boucle renvoyant `H`.

### Q7
#### Solution
Chaque valeur de `bloc_image` étant codée sur 12 bits, le taux de compression limite vaut $\tau = \dfrac{12 - H}{12}$ :

```python
H = entropie(bloc_image)          # entropie de Shannon du bloc, en bits par valeur
tau_lim = (12 - H) / 12           # taux de compression limite (valeurs codées sur 12 bits)
print("Taux de compression limite :", 100 * tau_lim, "%")
```

### Q8
#### Solution
La matrice `donnees_brutes` a 32 lignes (longueurs d'onde) et 64 colonnes (pixels). Les 4 lignes régulièrement espacées d'indices $i = 1, 11, 21, 31$ (en 1-based) correspondent aux indices Python 0, 10, 20, 30 :

```python
def pretraitement12(donnees_brutes):
    n = len(donnees_brutes)                 # 32 lignes
    m = len(donnees_brutes[0])              # 64 colonnes
    lignes = [0, 10, 20, 30]                # lignes i = 1, 11, 21, 31 (indices 0-based)
    luminance_moy = []
    for j in range(m):
        s = 0
        for i in lignes:
            s += donnees_brutes[i][j]
        luminance_moy.append(s / 4)         # moyenne des 4 lignes, colonne par colonne
    luminance_max = luminance_moy[0]
    j_max = 0
    for j in range(1, m):                   # recherche du maximum sans max()
        if luminance_moy[j] > luminance_max:
            luminance_max = luminance_moy[j]
            j_max = j
    return luminance_moy, luminance_max, j_max
```

### Q9
#### Solution
Le spectre du pixel de luminance maximale est la colonne d'indice `j_max` ; on la normalise en divisant chaque composante par `luminance_max` :

```python
def pretraitement34(donnees_brutes, luminance_max, j_max):
    spectre_max = []
    for i in range(len(donnees_brutes)):    # 32 composantes (vecteur colonne)
        spectre_max.append(donnees_brutes[i][j_max] / luminance_max)
    return spectre_max                      # liste de 32 réels
```

### Q10
#### Solution
La matrice modèle est le produit du vecteur colonne `spectre_max` (32 composantes) par la ligne `luminance_moy` (64 composantes) : `matrice_modele[i][j] = spectre_max[i] * luminance_moy[j]` :

```python
def pretraitement5(luminance_moy, spectre_max):
    n = len(spectre_max)                    # 32
    m = len(luminance_moy)                  # 64
    matrice_modele = []
    for i in range(n):
        ligne = []
        for j in range(m):
            ligne.append(spectre_max[i] * luminance_moy[j])
        matrice_modele.append(ligne)
    return matrice_modele                   # matrice 32 x 64
```

### Q11
#### Solution
En notant $n$ le nombre de lignes et $m$ le nombre de colonnes de la matrice modèle :

- `pretraitement12` : moyenne de 4 lignes sur $m$ colonnes, puis balayage de $m$ éléments pour le max → **O(m)** ;
- `pretraitement34` : extraction d'une colonne de $n$ éléments → **O(n)** ;
- `pretraitement5` : produit externe, $n \times m$ multiplications → **O(n·m)**.

La soustraction `matrice_pretraitee = donnees_brutes - matrice_modele` coûte également O(n·m). Bilan :

$$\boxed{\text{Complexité globale de la phase de prétraitement : } O(n \times m)}$$

soit ici $32 \times 64 = 2048$ opérations, dominée par la construction de la matrice modèle.

### Q12
#### Solution
La prédiction est $\hat{x}_k = x_{k-1}$ ; le premier échantillon est l'échantillon de référence ($\Delta_1$ non défini, posé à 0 dans le tableau renvoyé) :

```python
def prediction(x):
    n = len(x)
    erreur = [0] * n
    for k in range(1, n):
        erreur[k] = x[k] - x[k-1]       # ∆k = xk - x̂k avec x̂k = x_{k-1}
    return erreur
```

### Q13
#### Solution
La fonction de mappage (équation (2)) avec $\theta_k = \min(\hat{x}_k,\, 4095 - \hat{x}_k)$ et $\hat{x}_k = x_{k-1}$ :

$$\delta_k = \begin{cases} 2\Delta_k & \text{si } 0 \leq \Delta_k \leq \theta_k \\ 2|\Delta_k| - 1 & \text{si } -\theta_k \leq \Delta_k < 0 \\ \theta_k + |\Delta_k| & \text{sinon} \end{cases}$$

```python
def mappage(erreur, x):
    n = len(erreur)
    delta = [0] * n
    for k in range(1, n):
        xh = x[k-1]                        # prédiction x̂k = x_{k-1}
        theta = min(xh, 4095 - xh)         # θk = min(x̂k, 4095 - x̂k)
        d = erreur[k]
        if 0 <= d <= theta:
            delta[k] = 2 * d
        elif -theta <= d < 0:
            delta[k] = 2 * abs(d) - 1
        else:
            delta[k] = theta + abs(d)
    return delta
```

Vérification sur le tableau 2 : $\Delta_2 = 2$ donne $\delta_2 = 4$ ; $\Delta_7 = -1$ donne $\delta_7 = 2|{-1}|-1 = 1$ ; $\Delta_8 = -2$ donne $\delta_8 = 3$. Les valeurs du tableau 2 sont retrouvées.

### Q14
#### Solution
Pour $p = 3$, on divise chaque $\delta_k$ par $2^3 = 8$ : le quotient $q$ est codé en unaire ($q$ « 1 » suivis d'un « 0 »), le reste $r$ en binaire sur 3 bits. La suite du tableau 2 est $\delta = 4, 10, 18, 18, 6, 1, 3$ (rangs $k = 2$ à 8 ; le rang $k = 1$ est l'échantillon de référence, non codé) :

| $\delta_k$ | $q = \delta_k \,\texttt{div}\, 8$ | $r = \delta_k \bmod 8$ | Code de Rice ($p=3$) |
|---|---|---|---|
| 4 | 0 | 4 | 0 100 |
| 10 | 1 | 2 | 10 010 |
| 18 | 2 | 2 | 110 010 |
| 18 | 2 | 2 | 110 010 |
| 6 | 0 | 6 | 0 110 |
| 1 | 0 | 1 | 0 001 |
| 3 | 0 | 3 | 0 011 |

Longueur totale : $4+5+6+6+4+4+4 = 33$ bits pour 7 valeurs, soit une longueur moyenne d'environ **4,7 bits** par valeur.

### Q15
#### Solution
Première partie du code de Rice : codage unaire du quotient $q = \delta_k \,\texttt{div}\, 2^{p_{opt}}$ (tableau à une ligne) :

```python
def codage(delta_k, p_opt):
    q = delta_k // 2**p_opt            # quotient de la division entière par 2^p
    code1 = [1]*q + [0]                # unaire : q occurrences de 1 suivies d'un 0
```

### Q16
#### Solution
Seconde partie : le reste $r = \delta_k \bmod 2^{p_{opt}}$ est codé en binaire sur $p_{opt}$ bits (`bin` en Python, `dec2bin` en Scilab renvoient la chaîne binaire ; `zfill` complète à gauche par des 0), puis on assemble :

```python
    r = delta_k % 2**p_opt
    code2 = [int(c) for c in bin(r)[2:].zfill(p_opt)]   # reste en binaire sur p_opt bits
    code = code1 + code2                               # assemblage des deux parties
    return code
```

## Partie III — Mise en orbite de la sonde autour de Saturne

### Q17
#### Solution
On applique le **principe fondamental de la dynamique** (deuxième loi de Newton) à la sonde, assimilée à un point matériel de masse $m$, dans le référentiel héliocentrique $(O,\vec{x},\vec{y})$ supposé galiléen, en ne retenant que les actions gravitationnelles du Soleil et de Vénus (hypothèse de l'énoncé ; la poussée est nulle) :

$$m\frac{d^2\vec{r}}{dt^2} = \vec{F}_{\text{Soleil}\to\text{sonde}} + \vec{F}_{\text{Vénus}\to\text{sonde}}$$

La loi de gravitation de Newton donne, pour le Soleil (fixe en O) :

$$\vec{F}_{\text{Soleil}\to\text{sonde}} = -G\,m_s\,m\,\frac{\vec{r}}{\lVert\vec{r}\rVert^3}$$

et pour Vénus (vecteur sonde → Vénus égal à $\vec{r}_v - \vec{r}$, donc vecteur Vénus → sonde égal à $\vec{r} - \vec{r}_v$) :

$$\vec{F}_{\text{Vénus}\to\text{sonde}} = -G\,m_v\,m\,\frac{\vec{r}-\vec{r}_v}{\lVert\vec{r}-\vec{r}_v\rVert^3}$$

En divisant par $m$, on obtient l'équation (3). Le premier terme $-Gm_s\vec{r}/\lVert\vec{r}\rVert^3$ est l'accélération due à l'attraction solaire ; le second $-Gm_v(\vec{r}-\vec{r}_v)/\lVert\vec{r}-\vec{r}_v\rVert^3$ est l'accélération due à l'attraction de Vénus.

### Q18
#### Solution
En posant $d^2 = (x-x_v(t))^2 + (y-y_v(t))^2$, avec $x_v(t) = r_v\cos(\Omega t+\Phi)$ et $y_v(t) = r_v\sin(\Omega t+\Phi)$ :

$$S_x(x,y,t) = -\frac{Gm_s\,x}{(x^2+y^2)^{3/2}} - \frac{Gm_v\,(x - x_v(t))}{d^3}$$

$$S_y(x,y,t) = -\frac{Gm_s\,y}{(x^2+y^2)^{3/2}} - \frac{Gm_v\,(y - y_v(t))}{d^3}$$

```python
from math import cos, sin

def eval_sm(x, y, t):
    # constantes globales : Gms, Gmv, rv, Omega, Phi
    xv = rv * cos(Omega*t + Phi)
    yv = rv * sin(Omega*t + Phi)
    r3 = (x**2 + y**2)**1.5
    d3 = ((x-xv)**2 + (y-yv)**2)**1.5
    Sx = -Gms*x/r3 - Gmv*(x-xv)/d3
    Sy = -Gms*y/r3 - Gmv*(y-yv)/d3
    return Sx, Sy
```

### Q19
#### Solution
Méthode d'Euler explicite appliquée à $\dfrac{du}{dt} = S_x$ et $\dfrac{dv}{dt} = S_y$, évaluées à l'instant $t_i$ :

$$\boxed{u_{i+1} = u_i + \Delta t \cdot S_x(x_i, y_i, t_i)}$$

$$\boxed{v_{i+1} = v_i + \Delta t \cdot S_y(x_i, y_i, t_i)}$$

### Q20
#### Solution
Euler explicite appliqué à $\dfrac{dx}{dt} = u$ et $\dfrac{dy}{dt} = v$ :

$$\boxed{x_{i+1} = x_i + \Delta t \cdot u_i}$$

$$\boxed{y_{i+1} = y_i + \Delta t \cdot v_i}$$

### Q21
#### Solution
Initialisation des quatre vecteurs de longueur $n$ et du vecteur temps (conditions initiales en rang 0) :

```python
t = [i*deltaT for i in range(n)]       # t_i = i·∆t, i = 0..n-1
x = [0]*n
y = [0]*n
u = [0]*n
v = [0]*n
x[0] = x0                              # conditions initiales
y[0] = y0
u[0] = u0
v[0] = v0
```

### Q22
#### Solution
Boucle de résolution, en appliquant les relations de récurrence de Q19–Q20 :

```python
for i in range(n-1):
    Sx, Sy = eval_sm(x[i], y[i], t[i])
    u[i+1] = u[i] + deltaT*Sx          # Q19
    v[i+1] = v[i] + deltaT*Sy
    x[i+1] = x[i] + deltaT*u[i]        # Q20
    y[i+1] = y[i] + deltaT*v[i]
```

### Q23
#### Solution
Durée de 30 jours : $30 \times 24 \times 3600 = 2\,592\,000$ s, soit avec $\Delta t = 1$ s environ $n = 2{,}59\times10^6$ instants. Les 4 vecteurs `x`, `y`, `u`, `v` stockent des flottants sur 8 octets :

$$\text{Mémoire} = 4 \times n \times 8 = 4 \times 2\,592\,000 \times 8 = 82\,944\,000 \text{ octets}$$

$$\boxed{\text{Mémoire} \approx 83 \text{ Mo} \ (\approx 79 \text{ Mio})}$$

En comptant aussi le vecteur `t` (5 vecteurs), on atteint environ 104 Mo. C'est très inférieur à la mémoire vive usuelle (quelques Go) : **la simulation est faisable en mémoire** par cette méthode (2,6 millions d'itérations, chacune en temps constant).

### Q24
#### Solution
La norme de la vitesse vaut $\lVert\vec{v}(t)\rVert = \sqrt{u^2 + v^2}$ ; en la divisant par 1000, on l'exprime en km·s⁻¹ :

```python
from math import sqrt

def vitesse_sonde(t, u, v):
    # arguments : vecteurs temps t et composantes u = vx, v = vy (m/s) issus de la résolution
    # retourne le vecteur des normes de vitesse en km/s et trace la courbe
    n = len(t)
    vitesse = [0]*n
    for i in range(n):
        vitesse[i] = sqrt(u[i]**2 + v[i]**2) / 1000    # m/s -> km/s
    plot(t, vitesse)
    xlabel("t (s)")
    ylabel("v (km/s)")
    title("Norme de la vitesse de la sonde en fonction du temps")
    return vitesse
```

Arguments : les vecteurs `t`, `u`, `v` ; valeur retournée : le vecteur `vitesse` (en km·s⁻¹), la courbe étant tracée avec axes légendés.

## Bilan

- **Taille et taux de compression** : cube de 64 × 64 × 352 valeurs sur 12 bits → $T = 2\,162\,688$ octets ; pour $T_c = 1$ Mo $= 2^{20}$ octets, $\tau = (T-T_c)/T \approx 51{,}5\ \%$ (53,8 % si 1 Mo $= 10^6$ octets).
- **Entropie de Shannon** : $H = -\sum p_i \log_2 p_i$ ; exemple du sujet $H \approx 2{,}37$ bits, taux limite $\tau_{\lim} = (4-H)/4 \approx 40{,}7\ \%$ contre 40 % atteint (2,4 bits/caractère) ; codage à longueur variable : codes courts pour les valeurs fréquentes. Implémentation : `set`/`unique`, `count`, boucle sur les probabilités.
- **Prétraitement** : ligne moyenne sur 4 longueurs d'onde, recherche du max sans `max`, spectre normalisé par `luminance_max`, matrice modèle = produit externe (colonne × ligne) ; complexité globale **O(n·m)**.
- **Compression** : prédiction $\Delta_k = x_k - x_{k-1}$, mappage selon l'équation (2) avec $\theta_k = \min(\hat{x}_k, 4095-\hat{x}_k)$, codage de Rice de paramètre $p$ (quotient en unaire, reste en binaire sur $p$ bits) ; exemple $p=3$ : 33 bits pour les 7 valeurs $\delta_2$ à $\delta_8$.
- **Mise en orbite** : PFD + gravitation de deux corps → équation (3), composantes $S_x$, $S_y$ ; Euler explicite : $u_{i+1} = u_i + \Delta t\,S_x$, $x_{i+1} = x_i + \Delta t\,u_i$ ; mémoire ≈ 83 Mo pour 30 jours à $\Delta t = 1$ s (faisable) ; tracé de $\lVert\vec{v}\rVert$ en km·s⁻¹ avec `plot`, `xlabel`, `ylabel`, `title`.
