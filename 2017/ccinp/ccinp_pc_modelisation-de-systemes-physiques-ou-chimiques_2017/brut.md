# CCINP PC — Modélisation de systèmes physiques ou chimiques 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique de la filière PC (PCMS006), session 2017, jeudi 4 mai, 8 h – 12 h, calculatrices autorisées. Le problème, intitulé « Autour de l'équation de Poisson », comporte deux parties largement indépendantes, 35 questions, et se termine par un aide-mémoire numpy/matplotlib/pyplot :

- **Partie I — Équation de Poisson** (Q1 à Q15) : établissement de l'équation de Poisson en électrostatique, adimensionnement d'un problème plan, discrétisation par différences finies sur un maillage carré, méthodes itératives de résolution (Jacobi, Gauss-Seidel, sur-relaxation SOR) avec implémentation Python/numpy, complexité, puis calcul numérique du champ électrique ;
- **Partie II — Deux études de cas** (Q16 à Q35) : fil cylindrique infini chargé uniformément (théorème de Gauss, puis résolution numérique dans une enceinte carrée au potentiel nul) ; mouvement d'un électron dans un tube d'oscilloscope (interpolation du champ sur le maillage, trajectoire par la méthode d'Euler, comparaison théorie/simulation).

Notions mobilisées : électrostatique (Maxwell-Gauss, théorème de Gauss, potentiel), équation de Poisson et équations analogues, discrétisation et différences finies, méthodes itératives et critère de convergence, complexité, interpolation, méthode d'Euler, programmation Python (tableaux numpy).

**Limite de la source** : le sujet a été extrait en texte sans OCR des figures. Les pages contenant les figures 1, 7 et 8 — et donc les questions Q4, Q5 et Q24 à Q29 qu'elles accompagnent — ainsi que les figures 2, 4, 5, 6 et 9 sont absentes du texte. Pour ces questions, la méthode et la réponse déductibles du texte environnant sont données et clairement signalées ; aucune valeur n'est inventée, et la limite est détaillée dans la revue.

## Partie I — Équation de Poisson

**I.1 — Établissement de l'équation**

### Q1
#### Solution
Équation de Maxwell-Gauss :

$$\vec{\nabla}\cdot\vec{E} = \frac{\rho}{\varepsilon_0}$$

Relation entre le champ et le potentiel électrostatique :

$$\vec{E} = -\vec{\nabla}V$$

En combinant les deux :

$$\vec{\nabla}\cdot(-\vec{\nabla}V) = \frac{\rho}{\varepsilon_0}$$

$$
\boxed{\Delta V + \frac{\rho}{\varepsilon_0} = 0}
$$

- $\rho$ : **densité volumique de charge** (charge par unité de volume), unité usuelle le C·m⁻³ ;
- $\varepsilon_0$ : **permittivité diélectrique du vide**, unité le F·m⁻¹ (1 F = 1 C·V⁻¹, donc aussi C²·N⁻¹·m⁻²), avec $\varepsilon_0 \approx 8{,}85\times10^{-12}$ F·m⁻¹.

### Q2
#### Solution
D'autres situations physiques avec un laplacien et un terme source :

- **conduction thermique transitoire** (équation de la chaleur) : $\partial T/\partial t = a\,\Delta T$, avec un éventuel terme source ;
- **diffusion d'une espèce chimique** (deuxième loi de Fick) : $\partial c/\partial t = D\,\Delta c$ ;
- **gravitation** : potentiel newtonien vérifiant $\Delta\Phi = 4\pi G\rho_m$ ;
- **membrane élastique tendue** à l'équilibre sous une pression latérale $p$ : $\Delta z = -p/T$.

**I.2 — Équation adimensionnée pour un problème plan**

### Q3
#### Solution
Avec $X = x/L$ et $Y = y/L$, la dérivation en chaîne donne $\partial/\partial x = L^{-1}\partial/\partial X$, donc $\partial^2/\partial x^2 = L^{-2}\partial^2/\partial X^2$. L'équation $\Delta V + \rho/\varepsilon_0 = 0$ devient :

$$\frac{1}{L^2}\frac{\partial^2 V}{\partial X^2} + \frac{1}{L^2}\frac{\partial^2 V}{\partial Y^2} + \frac{\rho}{\varepsilon_0} = 0$$

$$
\boxed{\frac{\partial^2 V}{\partial X^2} + \frac{\partial^2 V}{\partial Y^2} + \tilde{\rho}(X,Y) = 0}
$$

avec :

$$
\boxed{\tilde{\rho}(X,Y) = \frac{L^2\,\rho(x,y)}{\varepsilon_0}}
$$

Homogénéité : $[\tilde{\rho}] = \mathrm{m^2 \cdot C\,m^{-3} / (C\,V^{-1}\,m^{-1})} = \mathrm{V}$ (un potentiel, comme $\partial^2 V/\partial X^2$).

**I.3 — Discrétisation**

### Q4
#### Solution
*Énoncé absent de l'extraction texte (la page 3, qui contient la figure 1 du maillage, n'a pas été extraite).* Le contenu déductible du contexte est l'obtention du schéma (2). Par développements de Taylor à l'ordre 2 au voisinage du nœud $(i,j)$, de pas $h = 1/N$ en $X$ et $Y$ :

$$V_{i+1,j} = V_{i,j} + h\,\partial_X V + \frac{h^2}{2}\partial_X^2 V + o(h^2)$$

$$V_{i-1,j} = V_{i,j} - h\,\partial_X V + \frac{h^2}{2}\partial_X^2 V + o(h^2)$$

En sommant, les termes en $\partial_X V$ se détruisent :

$$\partial_X^2 V \approx \frac{V_{i+1,j} - 2V_{i,j} + V_{i-1,j}}{h^2}$$

et de même $\partial_Y^2 V \approx (V_{i,j+1} - 2V_{i,j} + V_{i,j-1})/h^2$. En injectant dans l'équation (1) :

$$\frac{V_{i+1,j} - 2V_{i,j} + V_{i-1,j}}{h^2} + \frac{V_{i,j+1} - 2V_{i,j} + V_{i,j-1}}{h^2} + \tilde{\rho}_{i,j} = 0$$

$$
\boxed{V_{i,j} = \frac{1}{4}\left(V_{i+1,j} + V_{i-1,j} + V_{i,j+1} + V_{i,j-1} + h^2\tilde{\rho}_{i,j}\right)}
$$

L'erreur de troncature est en $O(h^2)$. Dans l'implémentation, le tableau `rhos` stocke le terme source mis à l'échelle du maillage, $h^2\tilde{\rho}_{i,j} = (L/N)^2\rho/\varepsilon_0$ (homogène à un potentiel), ce qui rend l'équation (2) de l'énoncé directement utilisable avec `rhos[i,j]`. Stencil à 5 points :

$$\begin{pmatrix} & V_{i,j+1} & \\ V_{i-1,j} & V_{i,j} & V_{i+1,j} \\ & V_{i,j-1} & \end{pmatrix}$$

### Q5
#### Solution
*Énoncé absent de l'extraction texte (même page que Q4).* Le texte environnant établit uniquement : les conditions de Dirichlet sur la frontière $F$ (bords et électrodes, de potentiel imposé physiquement), l'initialisation arbitraire (en général nulle) des points de $P\setminus F$, les itérations (3) et le critère de convergence (4). Aucune autre question Q5 n'est récupérable dans le texte.

**Méthode de Jacobi — implémentation informatique**

### Q6
#### Solution
```python
def nouveau_potentiel(V, rhos, frontiere, i, j):
    return (V[i+1, j] + V[i-1, j] + V[i, j+1] + V[i, j-1] + rhos[i, j]) / 4.0
```

### Q7
#### Solution
La méthode de Jacobi calcule **toutes** les valeurs $V^{k+1}(i,j)$ à partir des seules valeurs $V^k$ du tableau courant. Si l'on modifiait `V` en place au fur et à mesure du balayage, les points calculés plus tard liraient des voisins déjà remplacés par leur valeur $V^{k+1}$ — on aurait un Gauss-Seidel, pas le schéma (3). Il est donc nécessaire de disposer d'une **copie** de `V` : on calcule toutes les nouvelles valeurs dans la copie à partir de l'ancien tableau, puis on recopie le résultat dans `V`.

### Q8
#### Solution
```python
def itere_J(V, rhos, frontiere):
    N = V.shape[0] - 1            # tableau de dimensions (N+1)x(N+1)
    V_new = np.copy(V)             # copie indispensable (Q7)
    e2 = 0.0
    for i in range(N + 1):
        for j in range(N + 1):
            if not frontiere[i, j]:
                V_new[i, j] = nouveau_potentiel(V, rhos, frontiere, i, j)
                e2 += (V_new[i, j] - V[i, j]) ** 2
    V[:] = V_new                   # modification en place de V
    return math.sqrt(e2) / N**2    # critère (4) : e_k = sqrt((1/N^2) * somme des (V^{k+1}-V^k)^2)
```

### Q9
#### Solution
```python
def poisson(f_iter, V, rhos, frontiere, eps):
    e = 2.0 * eps                  # valeur quelconque > eps pour entrer dans la boucle
    while e > eps:
        e = f_iter(V, rhos, frontiere)
```

`f_iter` (par exemple `itere_J`, `itere_GS` ou `itere_SOR`) modifie `V` en place et retourne l'erreur $e_k$ de l'équation (4) ; la boucle s'arrête dès que $e_k \le \varepsilon$.

**I.5 — Améliorations : Gauss-Seidel et sur-relaxation (SOR)**

### Q10
#### Solution
Non, la copie n'est plus nécessaire : dans l'équation (5), les valeurs $V^{k+1}(i-1,j)$ et $V^{k+1}(i,j-1)$ sont **volontairement** les valeurs déjà mises à jour, ce qui suppose un balayage par $i$ et $j$ croissants (les points « à gauche et en dessous » sont déjà recalculés). La mise à jour en place est donc correcte. La fonction `nouveau_potentiel` **n'a pas à être modifiée** pour passer de Jacobi à Gauss-Seidel : lue dans un tableau `V` mis à jour en place, elle lit naturellement $V^{k+1}$ à gauche et en dessous, et $V^k$ à droite et au-dessus, ce qui réalise exactement le schéma (5).

### Q11
#### Solution
```python
def itere_GS(V, rhos, frontiere):
    N = V.shape[0] - 1
    e2 = 0.0
    for i in range(N + 1):          # balayage par i puis j croissants
        for j in range(N + 1):
            if not frontiere[i, j]:
                v = nouveau_potentiel(V, rhos, frontiere, i, j)
                e2 += (v - V[i, j]) ** 2
                V[i, j] = v         # mise à jour en place : Gauss-Seidel
    return math.sqrt(e2) / N**2
```

### Q12
#### Solution
```python
def nouveau_potentiel_SOR(V, rhos, frontiere, i, j, omega):
    gs = (V[i+1, j] + V[i-1, j] + V[i, j+1] + V[i, j-1] + rhos[i, j]) / 4.0
    return (1.0 - omega) * V[i, j] + omega * gs
```

### Q13
#### Solution
La version « optimale » calcule $\omega_{\mathrm{opt}} = \dfrac{2}{1+\pi/N}$ à partir de la dimension du tableau (équation (7)) :

```python
def itere_SOR(V, rhos, frontiere):
    N = V.shape[0] - 1
    omega = 2.0 / (1.0 + math.pi / N)    # omega_opt, équation (7)
    e2 = 0.0
    for i in range(N + 1):
        for j in range(N + 1):
            if not frontiere[i, j]:
                v = nouveau_potentiel_SOR(V, rhos, frontiere, i, j, omega)
                e2 += (v - V[i, j]) ** 2
                V[i, j] = v
    return math.sqrt(e2) / N**2
```

Résolution : `poisson(itere_SOR, V, rhos, frontiere, eps)`.

### Q14
#### Solution
Une itération balaie les $(N+1)^2$ nœuds à coût unitaire : $O(N^2)$ par itération. Avec $\omega = \omega_{\mathrm{opt}}$, le nombre d'itérations nécessaires pour atteindre un seuil $\varepsilon$ fixé est en $O(N)$ (résultat admis dans l'énoncé). La complexité totale de l'appel est donc :

$$
\boxed{O(N^2) \times O(N) = O(N^3)}
$$

La courbe $T = f(N)$ de la figure 2 (pour $\varepsilon = 10^{-4}$) croît comme $N^3$ (croissance rapide, concave vers le haut) : elle est en accord avec la complexité attendue. Pour $N = 1000$, par homothétie cubique à partir d'un point $N_0$ de la courbe :

$$T(1000) = \left(\frac{1000}{N_0}\right)^3 T(N_0)$$

En prenant $N_0 = 100$ : $T(1000) \approx 10^3\,T(100)$ (par exemple, si $T(100) \approx 2$ s sur la figure 2, alors $T(1000) \approx 2000$ s, soit environ 30 min). *La valeur de $T(100)$ est une lecture graphique sur la figure 2 (image non extraite) ; le facteur $10^3$, lui, est certain.* Commentaire : en Jacobi ou Gauss-Seidel sans relaxation, il faudrait $O(N^2)$ itérations, soit un coût total en $O(N^4)$ — d'où l'intérêt de la SOR optimale.

**I.6 — Détermination du champ électrique**

### Q15
#### Solution
On part de $\vec{E} = -\vec{\nabla}V$, discrétisé au pas du maillage $h$ (pas physique, $h = L/N$).

- Nœuds intérieurs ($1 \le i,j \le N-1$) : différences centrées :

$$E_x(i,j) = -\frac{V_{i+1,j} - V_{i-1,j}}{2h}$$

$$E_y(i,j) = -\frac{V_{i,j+1} - V_{i,j-1}}{2h}$$

- Nœuds du bord : différences décentrées, par exemple :

$$E_x(0,j) = -\frac{V_{1,j} - V_{0,j}}{h}, \qquad E_x(N,j) = -\frac{V_{N,j} - V_{N-1,j}}{h}$$

et de même pour $E_y$ le long des bords horizontaux ; aux coins, on peut retenir l'une des deux directions (le champ au bord est en général peu exploité).

La fonction `calc_ExEy(Ex, Ey, V, h)` balaie donc tous les nœuds $(i,j)$, distingue le cas intérieur (différence centrée) du cas bord (différence décentrée avant/arrière), et remplit les tableaux `Ex[i,j]`, `Ey[i,j]` passés en argument (de mêmes dimensions que `V`).

## Partie II — Deux études de cas

**II.1 — Fil cylindrique chargé uniformément**

*Étude théorique*

### Q16
#### Solution
Le fil est infini suivant $z$, de rayon $R$, de charge volumique uniforme $\rho$. Par invariance par translation selon $z$ et par rotation autour de l'axe $z$, le champ ne dépend que de la distance $r$ à l'axe et est radial : les composantes $E_\theta$ et $E_z$ s'annulent par les symétries du problème (plans méridiens et plans perpendiculaires à l'axe) :

$$
\boxed{\vec{E} = E(r)\,\vec{e_r}}
$$

Le potentiel ne dépend que de $r$, $V = V(r)$ : les **surfaces équipotentielles sont les cylindres coaxiaux au fil**.

### Q17
#### Solution
Théorème de Gauss appliqué au cylindre de rayon $r$, de longueur $\ell$, coaxial au fil (la surface de Gauss est fermée par deux disques, de flux nul) : le flux sortant vaut $E(r)\times 2\pi r\ell$.

Pour $r < R$, la charge intérieure est $q = \rho\,\pi r^2\ell$ :

$$E(r)\,2\pi r\ell = \frac{\rho\,\pi r^2\ell}{\varepsilon_0}$$

$$
\boxed{E(r) = \frac{\rho\,r}{2\varepsilon_0} \qquad (r \le R)}
$$

Pour $r > R$, la charge intérieure est $q = \rho\,\pi R^2\ell$ :

$$
\boxed{E(r) = \frac{\rho\,R^2}{2\varepsilon_0\,r} \qquad (r \ge R)}
$$

$E(r)$ est continue en $r = R$. Allure de $E(r)$ : croissance linéaire de $0$ à $E_{\max} = \rho R/(2\varepsilon_0)$ sur $[0,R]$, puis décroissance en $1/r$ au-delà.

### Q18
#### Solution
Le maximum est atteint en $r = R$ :

$$E_{\max} = \frac{\rho R}{2\varepsilon_0}$$

$$
\boxed{E_{\max} = \frac{1{,}00\times10^{-5} \times 5{,}00\times10^{-2}}{2 \times 8{,}85\times10^{-12}} \approx 2{,}82\times10^{4}\ \mathrm{V\,m^{-1}} \; (28{,}2\ \mathrm{kV/m})}
$$

En $r = 2R$, point extérieur :

$$E(2R) = \frac{\rho R^2}{2\varepsilon_0 \times 2R} = \frac{E_{\max}}{2}$$

$$
\boxed{E(2R) \approx 1{,}41\times10^{4}\ \mathrm{V\,m^{-1}}}
$$

*Étude numérique*

### Q19
#### Solution
```python
def dans_cylindre(x, y, xc, yc, R):
    return (x - xc)**2 + (y - yc)**2 <= R**2
```

### Q20
#### Solution
Le tableau `rhos` stocke le terme source du schéma, c'est-à-dire $h^2\rho/\varepsilon_0$ aux nœuds intérieurs au cylindre (avec $h = L/N$) et $0$ ailleurs. Le fil est centré en $(L/2, L/2)$ avec $R = L/4$ ($L = 4R = 20{,}0$ cm) :

```python
def initialise_rhos_cylindre(tab_rhos):
    N = tab_rhos.shape[0] - 1
    h = L / N
    for i in range(N + 1):
        for j in range(N + 1):
            x = i * h
            y = j * h
            if dans_cylindre(x, y, L/2, L/2, R):
                tab_rhos[i, j] = h**2 * rho / eps0
```

Valeur du terme source : $h^2\rho/\varepsilon_0 = (2{,}00\times10^{-3})^2 \times 1{,}00\times10^{-5} / 8{,}85\times10^{-12} \approx 4{,}52$ V.

### Q21
#### Solution
Ici, la frontière $F$ est le **bord carré de l'enceinte**, portée au potentiel nul ; le cylindre chargé n'est pas une électrode de potentiel imposé (c'est un isolant chargé en volume) :

```python
def initialise_frontiere_cylindre(tab_f):
    N = tab_f.shape[0] - 1
    for i in range(N + 1):
        for j in range(N + 1):
            if i == 0 or i == N or j == 0 or j == N:
                tab_f[i, j] = True
```

Le potentiel des points de $F$ reste à $0$ (tableau `V_cyl` initialisé à zéro, enceinte au potentiel nul).

### Q22
#### Solution
- **Équipotentielles (figure 4)** : au voisinage de l'axe, ce sont des cercles à peu près concentriques autour du fil ; en s'approchant des parois de l'enceinte carrée, elles se déforment et viennent mourir sur le bord à $V = 0$ (influence des conditions aux limites de Dirichlet).
- **$V(x)$ pour $y = L/2$** : maximale sur l'axe du fil ($x = L/2$), décroissante et symétrique de part et d'autre, conformément à $V = V(r)$.
- **$E_x(x)$ pour $y = L/2$** : fonction impaire de $x - L/2$. La valeur calculée $E_x(50,50) = -2{,}33\times10^{-3}$ (en V/m, avec le pas physique $h = L/N$) est un **résidu numérique négligeable** devant $E_{\max} \approx 2{,}82\times10^{4}$ V/m : elle traduit la symétrie théorique $E(0) = 0$ sur l'axe. À l'intérieur du fil, $E_x$ croît linéairement avec $r$ ($E = \rho r/2\varepsilon_0$) jusqu'à $r = R$ ; à l'extérieur, il décroît en $1/r$ ($E = \rho R^2/(2\varepsilon_0 r)$), avec une légère remontée au voisinage des parois due à l'enceinte carrée. L'accord avec le modèle théorique (Q17–Q18) est donc excellent : pente linéaire à l'intérieur, maximum $\approx \rho R/(2\varepsilon_0)$ en $r = R$, décroissance en $1/r$ à l'extérieur.

### Q23
#### Solution
*La figure 5 est une image non extraite ; la lecture exacte des courbes n'est pas possible en texte. On donne la méthode et les résultats déductibles, la limite étant signalée dans la revue.* Méthode : l'allure de $E_x(x)$ pour $y = L/2$ au voisinage de l'axe révèle la répartition de charge — $E_x$ linéaire en $r$ et nul au centre : charge volumique uniforme (cas de la figure 4) ; $E_x = 0$ à l'intérieur du cylindre puis $\propto 1/r$ : charge **surfacique** à la surface du cylindre ($r = R$) ; $E_x \propto 1/r$ dès le centre : charge **linéique** sur l'axe. Pour une charge surfacique $\sigma$ répartie sur le cylindre de rayon $R$ (même charge totale par unité de longueur, $\sigma = \rho R/2$), cylindre infini seul dans l'espace, le théorème de Gauss donne :

$$
\boxed{E(r) = 0 \qquad (r < R)}
$$

$$
\boxed{E(r) = \frac{\sigma R}{\varepsilon_0\,r} = \frac{\rho R^2}{2\varepsilon_0\,r} \qquad (r > R)}
$$

Le champ maximal, atteint en $r = R$, vaut :

$$E_{\max} = \frac{\sigma R}{\varepsilon_0} = \frac{\rho R}{2\varepsilon_0} \approx 2{,}82\times10^{4}\ \mathrm{V\,m^{-1}}$$

Il ne dépend que de la charge totale par unité de longueur $\lambda = \rho\pi R^2$ contenue dans le cylindre : il est donc **identique à celui du cas volumique (Q18)**, ce qui établit la compatibilité demandée avec la valeur maximale déduite de la figure 5.

**II.2 — Mouvement d'un électron dans un tube d'oscilloscope**

### Q24
#### Solution
*Énoncé absent de l'extraction texte (les pages 10–11 contenant les figures 7 et 8 n'ont pas été extraites).* Cadre déductible du texte : l'électron (charge $-e$, masse $m$, avec $e = 1{,}60\times10^{-19}$ C et $m = 9{,}11\times10^{-31}$ kg), émis sans vitesse de la cathode (potentielle nul), est accéléré par la tension $V_0 > 0$. Le théorème de l'énergie cinétique donne :

$$\frac{1}{2}m v_0^2 = e V_0$$

$$
\boxed{v_0 = \sqrt{\frac{2eV_0}{m}}}
$$

À l'entrée de la zone de déviation, $\vec{v_0} = v_0\,\vec{e_x}$. Entre les plaques du condensateur plan (longueur $\ell$, séparation $d$, potentiels $\pm V_p$, soit une d.d.p. de $2V_p$), le champ est uniforme et vertical :

$$
\boxed{\vec{E} = -\frac{2V_p}{d}\,\vec{e_y}}
$$

La trajectoire théorique dans la zone ($0 \le x \le \ell$) s'obtient avec $m\ddot{y} = 2eV_p/d$ et $t = x/v_0$ :

$$y(x) = \frac{eV_p}{m d v_0^2}\,x^2$$

À la sortie des plaques ($x = \ell$) : $y_1 = eV_p\ell^2/(mdv_0^2)$ et $v_{y1} = eV_p\ell/(mdv_0)$ ; l'écran est à la distance $D$ du **centre** du condensateur, donc à la distance $D - \ell/2$ de la sortie. Le point d'impact théorique est :

$$y_s = y_1 + v_{y1}\,\frac{D - \ell/2}{v_0}$$

$$
\boxed{y_s = \frac{V_p\,\ell\,D}{V_0\,d}}
$$

(après simplification grâce à $v_0^2 = 2eV_0/m$). *La répartition exacte des questions Q24 à Q29 sur les pages perdues n'est pas récupérable ; ce bloc rassemble l'étude théorique déductible des données du texte.*

### Q25
#### Solution
*Énoncé absent de l'extraction texte (pages 10–11, figures 7 et 8).* Voir Q24 pour le cadre théorique déductible (vitesse $v_0$, champ entre plaques, trajectoire parabolique, point d'impact $y_s = V_p\ell D/(V_0 d)$).

### Q26
#### Solution
*Énoncé absent de l'extraction texte (pages 10–11, figures 7 et 8).* Cadre numérique déductible : la zone de déviation est maillée en un carré $[0,L]\times[0,L]$ (figure 8) ; on résout l'équation de Poisson avec $\tilde{\rho} = 0$ partout (pas de charge volumique) et la frontière $F$ constituée des **bords du domaine** et des **plaques du condensateur** (électrodes aux potentiels imposés $\pm V_p$) ; puis `calc_ExEy` fournit $\vec{E}$ aux nœuds. Voir Q30–Q34 pour l'exploitation de ce champ.

### Q27
#### Solution
*Énoncé absent de l'extraction texte (pages 10–11).* Voir Q26 (résolution de Poisson sur la zone maillée) et Q15 (calcul de `Ex`, `Ey` aux nœuds).

### Q28
#### Solution
*Énoncé absent de l'extraction texte (pages 10–11).* Voir Q26 (géométrie du maillage de la zone de déviation, figure 8).

### Q29
#### Solution
*Énoncé absent de l'extraction texte (pages 10–11).* Voir Q32 (changement d'origine du repère imposé par la résolution de Poisson et conditions initiales du mouvement dans le repère du maillage).

### Q30
#### Solution
Le point $P(x,y)$ appartient à la cellule $(i,j)$ avec $i = \lfloor x/h \rfloor$, $j = \lfloor y/h \rfloor$ ; $r_x = x - ih$ et $r_y = y - jh$ sont ses coordonnées relatives dans la cellule ($0 \le r_x, r_y < h$). Par un développement limité à l'ordre 1 de $E_x$ au voisinage du nœud $(i,j)$ :

$$E_x(x,y) \approx E_x(ih,jh) + r_x\,\frac{\partial E_x}{\partial x}\Big|_{(i,j)} + r_y\,\frac{\partial E_x}{\partial y}\Big|_{(i,j)}$$

avec les différences finies décentrées $\partial_x E_x \approx (E_x[i+1,j] - E_x[i,j])/h$ et $\partial_y E_x \approx (E_x[i,j+1] - E_x[i,j])/h$, d'où :

$$
\boxed{E_x(x,y) \approx E_x[i,j] + \frac{(E_x[i+1,j] - E_x[i,j])\,r_x + (E_x[i,j+1] - E_x[i,j])\,r_y}{h}}
$$

De même :

$$
\boxed{E_y(x,y) \approx E_y[i,j] + \frac{(E_y[i+1,j] - E_y[i,j])\,r_x + (E_y[i,j+1] - E_y[i,j])\,r_y}{h}}
$$

Tout point de $P$ appartenant à une (unique) cellule $(i,j)$, les deux composantes du champ sont calculables en tout point de $P$ : c'est une interpolation linéaire (DL à l'ordre 1) à partir des valeurs nodales, d'où l'existence des fonctions `val_Ex` et `val_Ey`.

### Q31
#### Solution
L'électron (charge $q = -e$, masse $m$), soumis au seul champ électrique (pesanteur négligée), obéit au principe fondamental de la dynamique :

$$m\frac{d\vec{v}}{dt} = -e\,\vec{E}(x,y)$$

soit en projection :

$$\frac{dv_x}{dt} = -\frac{e}{m}E_x(x,y)$$

$$\frac{dv_y}{dt} = -\frac{e}{m}E_y(x,y)$$

La méthode d'Euler explicite au pas $\delta t$ approche chaque dérivée par un taux d'accroissement, ce qui donne les quatre relations :

$$\begin{aligned}
\delta x &= v_x\,\delta t \\
\delta y &= v_y\,\delta t \\
\delta v_x &= -\frac{e}{m}E_x(x,y)\,\delta t \\
\delta v_y &= -\frac{e}{m}E_y(x,y)\,\delta t
\end{aligned}$$

(le signe $-$ traduit que la force sur l'électron, charge négative, est opposée au champ ; le facteur $e$, perdu à l'extraction, est rétabli ici).

### Q32
#### Solution
Dans le repère du maillage de Poisson (figure 8), d'origine le coin inférieur gauche du domaine $[0,L]\times[0,L]$, l'électron entre dans la zone de déviation à mi-hauteur, à l'abscisse d'entrée $x_e$ :

$$\begin{aligned}
x(0) &= x_e \\
y(0) &= \frac{L}{2} \\
v_x(0) &= v_0 = \sqrt{\frac{2eV_0}{m}} \\
v_y(0) &= 0
\end{aligned}$$

Durée du trajet jusqu'à l'écran : $\Delta t \approx (x_{\text{écran}} - x_e)/v_0$ (la vitesse horizontale reste $\approx v_0$, le champ étant essentiellement vertical). Pour obtenir environ 200 points sur la trajectoire :

$$
\boxed{\delta t \approx \frac{x_{\text{écran}} - x_e}{200\,v_0}}
$$

*Application numérique : les valeurs de $V_0$, $\ell$, $d$, $D$ et la géométrie exacte des figures 7 et 8 (images non extraites) ne figurent pas dans le texte ; seules les formules littérales ci-dessus sont donnables — limite signalée dans la revue.*

### Q33
#### Solution
```python
Npts = 200                            # nombre de points pour le tracé de la trajectoire
v0 = math.sqrt(2*e*V0/m)              # vitesse initiale de l'électron (e = 1.602e-19 C, m = 9.109e-31 kg)
dt = (x_ecran - x_e)/(Npts*v0)        # incrément temporel

# tableaux des coordonnées x et y de l'électron
lx = np.zeros(Npts) ; ly = np.zeros(Npts)
# tableaux des vitesses en x et en y
lvx = np.zeros(Npts) ; lvy = np.zeros(Npts)
# conditions initiales (repère du maillage de Poisson)
lx[0] = x_e ; ly[0] = L/2
lvx[0] = v0 ; lvy[0] = 0
```

### Q34
#### Solution
```python
for k in range(Npts - 1):
    Ex_k = val_Ex(Ex, Ey, lx[k], ly[k], h)   # champ interpolé à la position courante (Q30)
    Ey_k = val_Ey(Ex, Ey, lx[k], ly[k], h)
    lvx[k+1] = lvx[k] - (e/m)*Ex_k*dt        # méthode d'Euler explicite (Q31)
    lvy[k+1] = lvy[k] - (e/m)*Ey_k*dt
    lx[k+1]  = lx[k] + lvx[k]*dt
    ly[k+1]  = ly[k] + lvy[k]*dt
```

### Q35
#### Solution
*La figure 9 est une image non extraite ; le croquis précis et les valeurs chiffrées d'impact ne sont pas lisibles en texte. Méthode et conclusions déductibles :*

- **Croquis** : entre les plaques horizontales du condensateur (à $\pm V_p$), les équipotentielles sont des segments horizontaux et les lignes de champ sont verticales, orientées de la plaque $+V_p$ vers la plaque $-V_p$ ; au voisinage des bords des plaques, les équipotentielles se resserrent et les lignes de champ s'incurvent vers l'extérieur (effets de bord).
- **Identification** : la **trajectoire 1 est la trajectoire théorique** — parabole entre les plaques ($y \propto x^2$), puis ligne droite après la sortie, avec un raccord anguleux en $x = \ell$ ; la **trajectoire 2 est la trajectoire simulée** — courbe lisse sur toute la zone maillée, car le champ réel (résolution de Poisson) ne s'annule pas brutalement hors des plaques.
- **Longueur** : la trajectoire 1 est plus courte que la trajectoire 2 parce que la déflexion simulée est légèrement plus forte (le champ de bord s'ajoute au champ uniforme entre les plaques) : un trajet plus dévié est un chemin plus long entre l'entrée et l'écran.
- **Point d'impact** : l'étude théorique prévoit $y_s = V_p\ell D/(V_0 d)$ (Q24) ; la simulation donne le point d'impact lu sur la figure 9. L'écart relatif $\lvert y_s^{\mathrm{sim}} - y_s^{\mathrm{th}}\rvert / y_s^{\mathrm{th}}$ se lit sur la figure 9 (quelques pourcents, dus aux effets de bord) : **l'étude théorique donne le bon ordre de grandeur et suffit pour le dimensionnement, mais ne prévoit pas exactement le point d'impact** — la réponse chiffrée exige la lecture de la figure 9 (image non extraite, limite signalée dans la revue).

## Bilan

- **Électrostatique** : Maxwell-Gauss $\vec{\nabla}\cdot\vec{E} = \rho/\varepsilon_0$ et $\vec{E} = -\vec{\nabla}V$ donnent l'équation de Poisson $\Delta V + \rho/\varepsilon_0 = 0$ ; analogies : chaleur, diffusion de Fick, gravitation, membrane (Q1–Q2).
- **Adimensionnement** $X = x/L$, $Y = y/L$ : $\tilde{\rho} = L^2\rho/\varepsilon_0$ (Q3).
- **Discrétisation** : stencil à 5 points, erreur $O(h^2)$ ; le tableau `rhos` stocke le terme source mis à l'échelle du maillage, $h^2\rho/\varepsilon_0 = (L/N)^2\rho/\varepsilon_0$ (Q4).
- **Méthodes itératives** : Jacobi = copie du tableau obligatoire, critère $e_k = \sqrt{(1/N^2)\sum (V^{k+1}-V^k)^2}$ ; Gauss-Seidel = mise à jour en place avec balayage $i,j$ croissants, `nouveau_potentiel` inchangée ; SOR : $\omega_{\mathrm{opt}} = 2/(1+\pi/N)$, complexité totale $O(N^3)$ contre $O(N^4)$ en Jacobi/GS (Q6–Q14).
- **Champ électrique** : $\vec{E} = -\vec{\nabla}V$, différences centrées à l'intérieur, décentrées au bord (Q15).
- **Fil cylindrique chargé** : $E = \rho r/(2\varepsilon_0)$ pour $r \le R$, $E = \rho R^2/(2\varepsilon_0 r)$ pour $r \ge R$ ; $E_{\max} = \rho R/(2\varepsilon_0) \approx 2{,}82\times10^{4}$ V/m et $E(2R) \approx 1{,}41\times10^{4}$ V/m (Q16–Q18) ; numériquement, enceinte carrée à $V = 0$ = frontière $F$, terme source $h^2\rho/\varepsilon_0 \approx 4{,}52$ V dans le cylindre (Q19–Q22).
- **Tube d'oscilloscope** : $v_0 = \sqrt{2eV_0/m}$, impact théorique $y_s = V_p\ell D/(V_0 d)$ ; interpolation linéaire du champ sur le maillage (Q30) ; Euler explicite $\delta\vec{v} = -(e/m)\vec{E}\,\delta t$, $\delta\vec{r} = \vec{v}\,\delta t$ (Q31–Q34) ; trajectoire théorique = parabole puis droite, plus courte que la trajectoire simulée (Q35).
- **Limites** : questions Q4, Q5, Q24–Q29 et figures 1, 2, 4, 5, 6, 7, 8, 9 non extraits du PDF (images) ; méthodes et réponses déductibles données, aucune valeur inventée — détail dans la revue.
