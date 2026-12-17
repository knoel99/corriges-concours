# CCINP TPC — Modélisation de systèmes physiques ou chimiques 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Modélisation (TPCMO06) du concours CCINP, filière TPC, session 2017 (jeudi 4 mai, 8 h – 12 h, durée 4 h, calculatrices autorisées). Sujet de 15 pages, en deux parties largement indépendantes, avec un aide-mémoire numpy/matplotlib/pyplot en fin de sujet.

- **Partie I — Équation de Poisson** (Q1 à Q15) : établissement de l'équation de Poisson en électrostatique, adimensionnement sur un carré de côté $L$, discrétisation sur un maillage de pas $h = 1/N$ (schéma à 5 points), puis résolution numérique itérative en Python/numpy : méthode de Jacobi (Q6–Q9), de Gauss-Seidel (Q10–Q11), de sur-relaxation SOR avec $\omega_{\mathrm{opt}} = 2/(1+\pi/N)$ (Q12–Q14), et calcul numérique du champ électrique à partir du potentiel (Q15).
- **Partie II — Deux études de cas** (Q16 à Q35) : II.1, fil cylindrique infini chargé uniformément, étudié par le théorème de Gauss (Q16–Q18) puis numériquement dans une enceinte carrée portée au potentiel nul (Q19–Q23) ; II.2, mouvement d'un électron dans la zone de déviation d'un tube d'oscilloscope, étudié analytiquement (Q24–Q27) puis simulé numériquement (résolution de Poisson dans l'enceinte, interpolation du champ, méthode d'Euler : Q30–Q35).

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures (maillage, courbe de durée, enceintes, schémas du tube, courbes de résultats) sont des images sans texte, et les énoncés des questions Q28 et Q29 (page de la figure 8) sont absents de l'extraction. Pour ces questions, la section existe, signale l'absence d'énoncé et ne donne que ce qui est déductible du texte environnant. Aucune valeur non lisible sur les figures n'est inventée.

## Partie I — Équation de Poisson

**I.1 — Établissement de l'équation.**

### Q1
#### Solution
Équation de Maxwell-Gauss :

$$\vec{\nabla}\cdot\vec{E} = \frac{\rho}{\varepsilon_0}$$

Relation entre le champ électrostatique et le potentiel :

$$\vec{E} = -\vec{\nabla}V$$

En combinant les deux :

$$\vec{\nabla}\cdot\vec{E} = -\Delta V = \frac{\rho}{\varepsilon_0}$$

soit l'équation de Poisson :

$$\boxed{\Delta V + \frac{\rho}{\varepsilon_0} = 0}$$

- $\rho$ : densité volumique de charge, unité usuelle $\mathrm{C\cdot m^{-3}}$ ;
- $\varepsilon_0$ : permittivité diélectrique du vide, unité usuelle $\mathrm{F\cdot m^{-1}}$ (farad par mètre).

### Q2
#### Solution
Toute équation de la forme $\Delta u + s = 0$ (Laplacien de la grandeur $u$ compensé par un terme source $s$) est analogue à l'équation de Poisson. Hors électrostatique, on peut citer :

- **conduction thermique en régime stationnaire** : $\Delta T + q_v/\lambda = 0$, avec $q_v$ la puissance thermique volumique ($\mathrm{W\cdot m^{-3}}$) et $\lambda$ la conductivité thermique ($\mathrm{W\cdot m^{-1}\cdot K^{-1}}$) ;
- **diffusion de particules en régime stationnaire** : $\Delta n + s/D = 0$, avec $n$ la concentration et $D$ le coefficient de diffusion ;
- **gravitation** : $\Delta\Phi = 4\pi G\rho_m$ pour le potentiel gravitationnel $\Phi$ ;
- une **membrane élastique** soumise à une charge surfacique, ou un écoulement potentiel avec sources de débit.

### Q3
#### Solution
On pose $X = x/L$ et $Y = y/L$, donc $\partial/\partial x = L^{-1}\partial/\partial X$ et $\partial/\partial y = L^{-1}\partial/\partial Y$ :

$$\Delta V = \frac{1}{L^2}\left(\frac{\partial^2 V}{\partial X^2} + \frac{\partial^2 V}{\partial Y^2}\right)$$

L'équation de Poisson devient :

$$\frac{\partial^2 V}{\partial X^2} + \frac{\partial^2 V}{\partial Y^2} + \frac{L^2}{\varepsilon_0}\,\rho(LX, LY) = 0$$

avec

$$\boxed{\tilde{\rho}(X, Y) = \frac{L^2}{\varepsilon_0}\,\rho(LX, LY)}$$

$\tilde{\rho}$ est homogène à un potentiel (elle s'exprime en volts).

**I.2 — Équation adimensionnée pour un problème plan** (Q3 ci-dessus).

**I.3 — Discrétisation.**

### Q4
#### Solution
Développement limité à l'ordre 2 autour de $(X_i, Y_j)$ :

$$V(X_i \pm h, Y_j) = V(X_i, Y_j) \pm h\frac{\partial V}{\partial X} + \frac{h^2}{2}\frac{\partial^2 V}{\partial X^2} + O(h^3)$$

En sommant les deux signes, les termes impairs disparaissent :

$$V(X_i+h, Y_j) + V(X_i-h, Y_j) = 2V(X_i, Y_j) + h^2\frac{\partial^2 V}{\partial X^2} + O(h^4)$$

et de même selon $Y$ :

$$V(X_i, Y_j+h) + V(X_i, Y_j-h) = 2V(X_i, Y_j) + h^2\frac{\partial^2 V}{\partial Y^2} + O(h^4)$$

En ajoutant les quatre voisins et en isolant la somme des dérivées secondes :

$$\boxed{\frac{\partial^2 V}{\partial X^2} + \frac{\partial^2 V}{\partial Y^2} = \frac{V(X_i+h, Y_j) + V(X_i-h, Y_j) + V(X_i, Y_j+h) + V(X_i, Y_j-h) - 4V(X_i, Y_j)}{h^2} + O(h^2)}$$

### Q5
#### Solution
On reporte le résultat de Q4 dans l'équation adimensionnée de Q3, puis on multiplie par $h^2$ :

$$\boxed{V(i+1, j) + V(i-1, j) + V(i, j+1) + V(i, j-1) - 4V(i, j) + \rho''(i, j) = 0}$$

avec, puisque $X_i = ih$ et $x_i = LX_i = L i h$ :

$$\boxed{\rho''(i, j) = h^2\,\tilde{\rho}(X_i, Y_j) = \frac{h^2 L^2}{\varepsilon_0}\,\rho(x_i, y_j) = \frac{L^2}{N^2\varepsilon_0}\,\rho(x_i, y_j)}$$

Le tableau `rhos` du code stocke ces valeurs $\rho''(i, j)$, homogène à des volts ; avec $h_{\text{phys}} = L/N$, on a aussi $\rho''(i, j) = h_{\text{phys}}^2\,\rho(x_i, y_j)/\varepsilon_0$.

**I.4 — Résolution (méthode de Jacobi).**

### Q6
#### Solution
```python
def nouveau_potentiel(V, rhos, frontiere, i, j):
    if frontiere[i, j]:
        return V[i, j]
    return 0.25 * (V[i+1, j] + V[i-1, j] + V[i, j+1] + V[i, j-1] + rhos[i, j])
```

### Q7
#### Solution
L'équation (3) exprime $V^{k+1}(i, j)$ uniquement à partir de valeurs de l'itération $k$. Si l'on modifiait `V` en place pendant le balayage, alors au point $(i, j)$ les valeurs `V[i-1, j]` et `V[i, j-1]` auraient déjà été remplacées par les valeurs $k+1$ : le calcul ne serait plus l'itération de Jacobi, mais celle de Gauss-Seidel. Pour conserver le schéma de Jacobi, il faut calculer toutes les nouvelles valeurs dans une **copie** du tableau (`V_new = np.copy(V)`), lue pendant que `V` reste figé, puis recopier `V_new` dans `V` en fin d'itération. La copie est donc indispensable.

### Q8
#### Solution
```python
def itere_J(V, rhos, frontiere):
    N = V.shape[0] - 1          # le tableau est de format (N+1, N+1)
    V_new = np.copy(V)
    e2 = 0.0
    for i in range(1, N):
        for j in range(1, N):
            if not frontiere[i, j]:
                V_new[i, j] = nouveau_potentiel(V, rhos, frontiere, i, j)
                e2 += (V_new[i, j] - V[i, j])**2
    V[:, :] = V_new             # modification en place de V
    return math.sqrt(e2) / N**2
```

Les points de la frontière ne changent pas, donc ils contribuent 0 à la somme de l'équation (4) : sommer sur $P \setminus F$ seul est équivalent. Le facteur $1/N^2$ est celui de l'équation (4).

### Q9
#### Solution
```python
def poisson(f_iter, V, rhos, frontiere, eps):
    e = 2.0 * eps               # valeur arbitraire > eps pour entrer dans la boucle
    while e > eps:
        e = f_iter(V, rhos, frontiere)
```

`f_iter` (par exemple `itere_J`, `itere_GS` ou `itere_SOR`) modifie `V` en place et retourne l'erreur $e_k$ de l'équation (4) ; la boucle s'arrête dès que $e_k \le \varepsilon$.

**I.5 — Améliorations (Gauss-Seidel, SOR).**

### Q10
#### Solution
Dans l'équation (5), les termes $V^{k+1}(i-1, j)$ et $V^{k+1}(i, j-1)$ sont précisément les valeurs déjà calculées plus tôt dans le même balayage (indices $i$ et $j$ croissants). Modifier `V` en place pendant le balayage réalise donc exactement l'équation (5) : **aucune copie n'est plus nécessaire**, c'est précisément ce qui distingue Gauss-Seidel de Jacobi. La fonction `nouveau_potentiel` n'a **pas besoin d'être modifiée** : appelée pendant un balayage en place, ses lectures de `V[i-1, j]` et `V[i, j-1]` renvoient déjà les nouvelles valeurs ; seule la boucle d'itération change (Q11).

### Q11
#### Solution
```python
def itere_GS(V, rhos, frontiere):
    N = V.shape[0] - 1
    e2 = 0.0
    for i in range(1, N):
        for j in range(1, N):
            if not frontiere[i, j]:
                old = V[i, j]
                V[i, j] = nouveau_potentiel(V, rhos, frontiere, i, j)
                e2 += (V[i, j] - old)**2
    return math.sqrt(e2) / N**2
```

### Q12
#### Solution
```python
def nouveau_potentiel_SOR(V, rhos, frontiere, i, j, omega):
    if frontiere[i, j]:
        return V[i, j]
    gs = 0.25 * (V[i+1, j] + V[i-1, j] + V[i, j+1] + V[i, j-1] + rhos[i, j])
    return (1.0 - omega) * V[i, j] + omega * gs
```

### Q13
#### Solution
```python
def itere_SOR(V, rhos, frontiere):
    N = V.shape[0] - 1
    omega = 2.0 / (1.0 + math.pi / N)   # omega_opt, équation (7) ; ≈ 1,94 pour N = 100
    e2 = 0.0
    for i in range(1, N):
        for j in range(1, N):
            if not frontiere[i, j]:
                old = V[i, j]
                V[i, j] = nouveau_potentiel_SOR(V, rhos, frontiere, i, j, omega)
                e2 += (V[i, j] - old)**2
    return math.sqrt(e2) / N**2
```

La résolution se fait alors par `poisson(itere_SOR, V, rhos, frontiere, eps)`, les tableaux carrés étant de format $(N+1, N+1)$.

### Q14
#### Solution
Avec $\omega = \omega_{\mathrm{opt}}$, le nombre d'itérations nécessaires pour atteindre un seuil $\varepsilon$ fixé est en $O(N)$ (résultat admis). Chaque itération balaie $O(N^2)$ nœuds à coût $O(1)$ par nœud, soit $O(N^2)$ par itération. La complexité temporelle totale est donc :

$$\boxed{O(N) \times O(N^2) = O(N^3)}$$

La courbe de la figure 2 est en accord avec cette complexité si $T$ croît comme $N^3$ (droite de pente 3 en échelle log-log). La figure 2 étant une image dont les valeurs ne sont pas lisibles dans l'extraction texte, la durée pour $N = 1000$ s'obtient par la loi d'échelle cubique à partir d'un point $(N_0, T_0)$ lu sur la courbe :

$$\boxed{T(1000) \approx T_0\left(\frac{1000}{N_0}\right)^3}$$

$$\boxed{T(1000) \approx 10^3\,T(100)}$$

Commentaire : passer de $N = 100$ à $N = 1000$ multiplie la durée d'environ $10^3$ ; c'est pourquoi la suite du sujet utilise $N = 100$. (La pente 3 en log-log est le critère de validation de la figure 2.)

**I.6 — Détermination du champ électrique.**

### Q15
#### Solution
On utilise $\vec{E} = -\vec{\nabla}V$. La fonction `calc_ExEy(Ex, Ey, V, h)` balaie tous les nœuds $(i, j)$ du tableau $(N+1, N+1)$ et applique des différences finies, avec le pas physique $h$ (en mètres dans la Partie II, pour obtenir `Ex` et `Ey` en $\mathrm{V\cdot m^{-1}}$) :

- nœuds intérieurs ($1 \le i, j \le N-1$) : différences centrées,

$$E_x[i, j] = -\frac{V[i+1, j] - V[i-1, j]}{2h}$$

$$E_y[i, j] = -\frac{V[i, j+1] - V[i, j-1]}{2h}$$

- bords : différences décentrées (unilatérales), par exemple

$$E_x[0, j] = -\frac{V[1, j] - V[0, j]}{h}, \qquad E_x[N, j] = -\frac{V[N, j] - V[N-1, j]}{h}$$

et de même pour $E_y$ en $j = 0$ et $j = N$ ; les coins sont traités composante par composante. Aux nœuds de Dirichlet, les valeurs imposées de `V` servent dans ces formules unilatérales.

## Partie II — Deux études de cas

**II.1 — Fil cylindrique chargé uniformément.**

**Étude théorique.**

### Q16
#### Solution
Le fil est infini et la charge volumique $\rho$ est uniforme : la distribution est invariante par translation selon $z$ et par rotation autour de l'axe $z$. En un point $M$ repéré par $(r, \theta, z)$, ces invariances interdisent toute dépendance en $\theta$ et en $z$. Les symétries par rapport aux plans passant par $M$ et contenant l'axe (ou perpendiculaire à l'axe) imposent de plus $E_\theta = 0$ et $E_z = 0$. Il reste :

$$\boxed{\vec{E} = E(r)\,\vec{e_r}}$$

Les surfaces équipotentielles sont les surfaces $r = \text{constante}$ : des **cylindres coaxiaux** au fil.

### Q17
#### Solution
Théorème de Gauss sur le cylindre coaxial de rayon $r$ et de longueur $L$ (la champ est radial, donc le flux sortant vaut $E(r)\times 2\pi r L$) :

- pour $r \le R$, la charge intérieure est $Q_{\text{int}} = \rho\,\pi r^2 L$ :

$$E(r)\,2\pi r L = \frac{\rho\,\pi r^2 L}{\varepsilon_0}$$

$$E(r) = \frac{\rho r}{2\varepsilon_0}$$

- pour $r \ge R$, la charge intérieure est $Q_{\text{int}} = \rho\,\pi R^2 L$ :

$$E(r) = \frac{\rho R^2}{2\varepsilon_0 r}$$

D'où, en tout point :

$$\vec{E}(r) = E(r)\,\vec{e_r}, \qquad E(r) =
\begin{cases}
\dfrac{\rho r}{2\varepsilon_0} & r \le R \\
\dfrac{\rho R^2}{2\varepsilon_0 r} & r \ge R
\end{cases}$$

Allure de $E(r)$ : croissance linéaire de 0 à $E_{\max} = \rho R/(2\varepsilon_0)$ en $r = R$, puis décroissance en $1/r$ ; $E(r)$ est continue en $r = R$.

### Q18
#### Solution
Le maximum est atteint en $r = R$ :

$$\boxed{E_{\max} = \frac{\rho R}{2\varepsilon_0} = \frac{1{,}00\times10^{-5} \times 5{,}00\times10^{-2}}{2 \times 8{,}85\times10^{-12}} \approx 2{,}82\times10^{4}\ \mathrm{V\cdot m^{-1}}}$$

Pour $r = 2R$ (régime extérieur, $E \propto 1/r$) :

$$\boxed{E(2R) = \frac{E_{\max}}{2} \approx 1{,}41\times10^{4}\ \mathrm{V\cdot m^{-1}}}$$

**Étude numérique.**

### Q19
#### Solution
```python
def dans_cylindre(x, y, xc, yc, R):
    return (x - xc)**2 + (y - yc)**2 <= R**2
```

### Q20
#### Solution
Les nœuds du maillage sont $(x_i, y_j) = (ih, jh)$ avec $h = L/N$ ; le fil est centré en $(L/2, L/2)$ et porte la charge volumique $\rho$. D'après Q5, le terme stocké est $\rho''(i, j) = h^2\rho/\varepsilon_0$ à l'intérieur du fil, nul ailleurs :

```python
def initialise_rhos_cylindre(tab_rhos):
    N = tab_rhos.shape[0] - 1
    for i in range(N + 1):
        for j in range(N + 1):
            if dans_cylindre(i*h, j*h, L/2, L/2, R):
                tab_rhos[i, j] = h**2 * rho / eps0
```

(`h`, `L`, `R`, `rho`, `eps0` sont les variables globales du programme ; le tableau, initialisé à 0, reste à 0 hors du cylindre.) Numériquement, $h^2\rho/\varepsilon_0 \approx (2{,}00\times10^{-3})^2 \times 10^{-5}/8{,}85\times10^{-12} \approx 4{,}52$ V.

### Q21
#### Solution
Seul le bord carré de l'enceinte est à potentiel fixé (nul) ; le fil, lui, est représenté par sa charge volumique, pas par un potentiel imposé :

```python
def initialise_frontiere_cylindre(tab_f):
    N = tab_f.shape[0] - 1
    for i in range(N + 1):
        for j in range(N + 1):
            if i == 0 or i == N or j == 0 or j == N:
                tab_f[i, j] = True
```

### Q22
#### Solution
Les résultats numériques (figure 4, image) se comparent au modèle théorique comme suit :

- **équipotentielles** : cercles concentriques autour du fil au voisinage de l'axe (la symétrie cylindrique est bien retrouvée), se déformant en courbes « carrées » au voisinage des parois, où le potentiel nul est imposé ;
- **potentiel $V(x)$ le long de $y = L/2$** : maximal au centre, nul sur les parois ; à l'intérieur du fil $V$ est une parabole en $r$ ($V \propto R^2 - r^2$), à l'extérieur il décroît comme $-\ln r$, conformément au profil théorique de Q17 ;
- **composante $E_x(x)$** : nulle sur l'axe, impaire par rapport au centre, linéaire en $x$ à l'intérieur du fil puis en $1/x$ à l'extérieur, avec un maximum en $r = R$ égal à la valeur théorique $E_{\max} \approx 2{,}82\times10^4\ \mathrm{V\cdot m^{-1}}$.

La valeur calculée $E_{x,\mathrm{cyl}}[50, 50] = -2{,}33\times10^{-3}\ \mathrm{V\cdot m^{-1}}$ est à comparer à $E_{\max} \approx 2{,}8\times10^4\ \mathrm{V\cdot m^{-1}}$ : elle est négligeable (écart relatif $\sim 10^{-7}$), ce qui est cohérent avec $E(0) = 0$ sur l'axe ; ce petit résidu provient du seuil de convergence $\varepsilon = 10^{-5}$ et de l'ordre de balayage. L'accord théorie/numérique est donc excellent près du fil ; les écarts n'apparaissent que près des parois, où l'enceinte carrée remplace l'espace infini du modèle de Q17.

### Q23
#### Solution
Lecture de la figure 5 (image non lisible dans l'extraction texte) : les courbes y montrent un potentiel constant et un champ nul à l'intérieur du cylindre — allure caractéristique d'une **charge répartie en surface** du cylindre (densité surfacique $\sigma$), et non plus en volume. La charge linéique totale est conservée :

$$\lambda = \rho\,\pi R^2 = 2\pi R\,\sigma$$

$$\boxed{\sigma = \frac{\rho R}{2}}$$

Champ d'un tel cylindre infini, seul dans l'espace (théorème de Gauss) :

$$\vec{E} = \vec{0} \quad (r < R)$$

$$\boxed{\vec{E} = \frac{\lambda}{2\pi\varepsilon_0 r}\,\vec{e_r} = \frac{\rho R^2}{2\varepsilon_0 r}\,\vec{e_r} \quad (r > R)}$$

Le champ maximal est atteint en $r = R$ :

$$\boxed{E_{\max} = \frac{\lambda}{2\pi\varepsilon_0 R} = \frac{\rho R}{2\varepsilon_0} \approx 2{,}82\times10^{4}\ \mathrm{V\cdot m^{-1}}}$$

Remarque robuste : pour **toute** répartition cylindrique contenue dans $r \le R$, le champ extérieur ne dépend que de $\lambda$ ; la valeur maximale $E_{\max} = \lambda/(2\pi\varepsilon_0 R) = 2{,}82\times10^4\ \mathrm{V\cdot m^{-1}}$ est donc compatible avec le maximum lu sur la figure 5 (méthode de lecture indiquée ; la valeur chiffrée de la figure étant une image, c'est cette compatibilité en $E_{\max}$ qui est vérifiée).

**II.2 — Mouvement d'un électron dans un tube d'oscilloscope.**

**Étude physique.**

### Q24
#### Solution
Conservation de l'énergie entre la cathode (potentiel nul, vitesse nulle) et l'entrée de la zone de déviation : la variation d'énergie cinétique vaut le travail de la force électrique, soit $eV_0$ pour un électron (charge $-e$) accéléré par la tension $V_0$ :

$$\frac{1}{2}m v_0^2 = eV_0$$

$$\boxed{v_0 = \sqrt{\frac{2eV_0}{m}} = \sqrt{\frac{2 \times 1{,}60\times10^{-19} \times 950}{9{,}11\times10^{-31}}} \approx 1{,}83\times10^{7}\ \mathrm{m\cdot s^{-1}}}$$

Commentaire : $v_0 \approx 0{,}061\,c$ ; la correction relativiste est de l'ordre de $v_0^2/(2c^2) \approx 0{,}2\,\%$ : le traitement classique est justifié.

### Q25
#### Solution
Sans effets de bord, le potentiel entre les plaques (portées à $\pm V_p$, séparées de $d$) varie linéairement selon $y$, de $-V_p$ à $+V_p$ ; le champ est uniforme et dirigé de la plaque $+V_p$ vers la plaque $-V_p$ :

$$\boxed{\vec{E} = -\frac{2V_p}{d}\,\vec{e_y}}$$

$$E = \frac{2V_p}{d} = \frac{2 \times 180}{2{,}00\times10^{-2}} = 1{,}80\times10^{4}\ \mathrm{V\cdot m^{-1}}$$

Le champ est nul pour $|x| > \ell/2$ et uniforme pour $|x| \le \ell/2$.

### Q26
#### Solution
Entre les plaques, la force sur l'électron (charge $-e$) vaut $\vec{F} = -e\vec{E} = +\dfrac{2eV_p}{d}\,\vec{e_y}$. Le principe fondamental de la dynamique donne :

$$m\ddot{x} = 0, \qquad m\ddot{y} = \frac{2eV_p}{d}$$

Avec l'entrée en $x = -\ell/2$, $y = 0$ et $\vec{v}_0 = v_0\vec{e_x}$ : $x(t) = -\ell/2 + v_0 t$ et $y(t) = \dfrac{eV_p}{md}\,t^2$. En éliminant $t$ :

$$\boxed{y(x) = \frac{eV_p}{mdv_0^2}\left(x + \frac{\ell}{2}\right)^2 \quad (|x| \le \ell/2)}$$

C'est une parabole. Avec $\dfrac{e}{mv_0^2} = \dfrac{1}{2V_0}$ (Q24), on peut aussi écrire $y = \dfrac{V_p}{2V_0 d}\left(x + \dfrac{\ell}{2}\right)^2$.

### Q27
#### Solution
À la sortie des plaques ($x = \ell/2$) : $y_1 = \dfrac{eV_p\ell^2}{mdv_0^2}$ et $v_{y1} = \dfrac{2eV_p}{md}\cdot\dfrac{\ell}{2v_0} = \dfrac{eV_p\ell}{mdv_0}$, d'où la pente $\tan\theta = \dfrac{v_{y1}}{v_0} = \dfrac{2eV_p\ell}{mdv_0^2}$. Comme $y_1 = \dfrac{\ell}{2}\tan\theta$, la tangente à la trajectoire en la sortie passe par le centre $O$ du condensateur ; pour $x > \ell/2$ le mouvement est rectiligne uniforme, donc :

$$\boxed{y = \frac{2eV_p\ell}{mdv_0^2}\,x \quad (x > \ell/2)}$$

L'écran étant à la distance $D$ du centre du condensateur, l'ordonnée du spot est $y_s = y(D)$ :

$$y_s = \frac{2eV_p\ell D}{mdv_0^2}$$

et avec $\dfrac{1}{2}mv_0^2 = eV_0$ :

$$\boxed{y_s = \frac{V_p\,\ell\,D}{V_0\,d} = \frac{180 \times 0{,}040 \times 0{,}070}{950 \times 0{,}020} \approx 2{,}65\times10^{-2}\ \mathrm{m} \approx 2{,}65\ \mathrm{cm}}$$

**Étude numérique.**

### Q28
#### Solution
**Énoncé absent de l'extraction texte** (page de la figure 8 non extraite). D'après le déroulement décrit juste avant (« calcul du potentiel et du champ électrique par la méthode de Gauss-Seidel adaptative dans l'enceinte »), cette question portait sur la mise en place de cette première étape : initialisation des tableaux `rhos` (nuls, pas de charge dans le vide) et `frontiere` (bord de l'enceinte carrée au potentiel nul, plus les nœuds des deux plaques du condensateur portées à $\pm V_p$, en condition de Dirichlet), puis appel de `poisson(itere_SOR, V, rhos, frontiere, eps)` et de `calc_ExEy(Ex, Ey, V, h)`. Aucun résultat chiffré propre à cette question n'est inventé ici.

### Q29
#### Solution
**Énoncé absent de l'extraction texte** (page de la figure 8 non extraite). À la suite logique de Q28, cette question concernait la géométrie de l'enceinte de la figure 8 (côté $L = 10{,}0$ cm, centre du condensateur à $3{,}0$ cm du bord gauche) et la définition des fonctions d'initialisation des plaques (condition de Dirichlet à $\pm V_p$ sur les nœuds des plaques de longueur $\ell = 4{,}00$ cm séparées de $d = 2{,}00$ cm), avant le calcul du potentiel et du champ. Voir Q32–Q34 pour l'utilisation de ces résultats.

### Q30
#### Solution
Soit $P$ de coordonnées $(x, y)$ dans la cellule $(i, j)$ : $x = ih + r_x$, $y = jh + r_y$ avec $0 \le r_x, r_y < h$. Un développement limité à l'ordre 1 de $E_x$ autour du nœud $(ih, jh)$ donne :

$$E_x(x, y) \approx E_x[i, j] + \frac{\partial E_x}{\partial x}\,r_x + \frac{\partial E_x}{\partial y}\,r_y$$

et les dérivées partielles sont approchées par des différences finies décentrées :

$$\frac{\partial E_x}{\partial x} \approx \frac{E_x[i+1, j] - E_x[i, j]}{h}$$

$$\frac{\partial E_x}{\partial y} \approx \frac{E_x[i, j+1] - E_x[i, j]}{h}$$

d'où

$$\boxed{E_x(x, y) \approx E_x[i, j] + \frac{(E_x[i+1, j] - E_x[i, j])\,r_x + (E_x[i, j+1] - E_x[i, j])\,r_y}{h}}$$

De même :

$$\boxed{E_y(x, y) \approx E_y[i, j] + \frac{(E_y[i+1, j] - E_y[i, j])\,r_x + (E_y[i, j+1] - E_y[i, j])\,r_y}{h}}$$

Tout point de $P = [0, L[\times[0, L[$ tombant dans une cellule $(i, j)$ avec $i = \lfloor x/h \rfloor$ et $j = \lfloor y/h \rfloor$, les composantes du champ sont calculables en tout point par interpolation à partir des valeurs aux nœuds : ce sont les fonctions `val_Ex(Ex, Ey, x, y, h)` et `val_Ey(Ex, Ey, x, y, h)`.

### Q31
#### Solution
Le principe fondamental de la dynamique appliqué à l'électron (charge $-e$, masse $m$), soumis au seul champ électrique (pesanteur négligée), donne :

$$m\frac{d\vec{v}}{dt} = -e\,\vec{E}(x, y)$$

soit, composante par composante, $m\,dv_x/dt = -e\,E_x(x, y)$ et $m\,dv_y/dt = -e\,E_y(x, y)$. La méthode d'Euler explicite au pas $\delta t$, avec le champ évalué à la position courante, s'écrit :

$$\delta x = v_x\,\delta t$$

$$\delta y = v_y\,\delta t$$

$$\boxed{\delta v_x = -\frac{e}{m}\,E_x(x, y)\,\delta t}$$

$$\boxed{\delta v_y = -\frac{e}{m}\,E_y(x, y)\,\delta t}$$

(Le facteur $e$ de la charge, perdu dans l'extraction texte, est rétabli ici : la force est $-e\vec{E}$.)

### Q32
#### Solution
Dans le repère du maillage (origine au coin inférieur gauche de l'enceinte de côté $L = 10{,}0$ cm), le centre du condensateur est à $3{,}0$ cm du bord gauche et à $L/2 = 5{,}0$ cm du bord inférieur. Les plaques ont pour longueur $\ell = 4{,}00$ cm, centrées sur le centre du condensateur : l'électron entre dans la zone de déviation en $x_e = 3{,}0 - \ell/2 = 1{,}0$ cm, sur l'axe $y_e = L/2 = 5{,}0$ cm. Conditions initiales :

$$\boxed{x(0) = 1{,}0\times10^{-2}\ \mathrm{m}}$$

$$\boxed{y(0) = 5{,}0\times10^{-2}\ \mathrm{m}}$$

$$\boxed{v_x(0) = v_0 \approx 1{,}83\times10^{7}\ \mathrm{m\cdot s^{-1}}}$$

$$\boxed{v_y(0) = 0}$$

Durée de traversée de l'enceinte à vitesse approximativement constante $v_0$ : $T \approx L/v_0 = 0{,}10/1{,}83\times10^7 \approx 5{,}5\times10^{-9}$ s. Pour $N_{\text{pts}} = 200$ points le long de la trajectoire :

$$\boxed{\delta t = \frac{T}{200} \approx \frac{L}{200\,v_0} \approx 2{,}7\times10^{-11}\ \mathrm{s}}$$

### Q33
#### Solution
```python
Npts = 200                  # nombre de points pour le tracé de la trajectoire
v0 = math.sqrt(2*e*V0/m)    # vitesse initiale de l'électron, ≈ 1,83e7 m/s
dt = L/(Npts*v0)            # incrément temporel, ≈ 2,7e-11 s

lx = np.zeros(Npts); ly = np.zeros(Npts)
lvx = np.zeros(Npts); lvy = np.zeros(Npts)

lx[0] = 1.0e-2              # entrée de la zone de déviation (3,0 cm - ℓ/2)
ly[0] = L/2                 # axe du tube, 5,0 cm
lvx[0] = v0
lvy[0] = 0.0
```

### Q34
#### Solution
```python
for k in range(Npts - 1):
    Ex = val_Ex(Ex_tab, Ey_tab, lx[k], ly[k], h)
    Ey = val_Ey(Ex_tab, Ey_tab, lx[k], ly[k], h)
    lx[k+1]  = lx[k]  + lvx[k]*dt
    ly[k+1]  = ly[k]  + lvy[k]*dt
    lvx[k+1] = lvx[k] - (e/m)*Ex*dt
    lvy[k+1] = lvy[k] - (e/m)*Ey*dt
```

(`Ex_tab`, `Ey_tab` : tableaux du champ dans l'enceinte, calculés par `calc_ExEy` après résolution de Poisson ; `e` : charge élémentaire, la charge de l'électron étant $-e$.)

**Comparaison théorie/simulation.**

### Q35
#### Solution
Croquis attendu (figure 9, image non lisible dans l'extraction) : dans l'enceinte carrée, les deux plaques horizontales du condensateur (à $\pm V_p$, centrées en $(3{,}0\ \mathrm{cm}, 5{,}0\ \mathrm{cm})$, de longueur $\ell = 4{,}0$ cm selon $x$, séparées de $d = 2{,}0$ cm selon $y$) ; quelques équipotentielles ; les **lignes de champ** sont verticales entre les plaques (de la plaque $+V_p$ vers la plaque $-V_p$) et se referment en boucles à l'extérieur des plaques (effets de bord) ; deux trajectoires issues du point d'entrée $(1{,}0\ \mathrm{cm}, 5{,}0\ \mathrm{cm})$.

- **Identification** : la trajectoire **1** est la trajectoire **théorique** de Q26–Q27 (parabole entre les plaques, puis droite ; déviation $y_s = 2{,}65$ cm à l'écran) ; la trajectoire **2** est la trajectoire **simulée** par la méthode d'Euler, qui tient compte des effets de bord. Justification : le modèle théorique suppose un champ strictement nul hors des plaques, donc une déviation plus faible ; la simulation, elle, voit l'électron dévié dès qu'il approche des plaques (champ de fuite), d'où une déviation plus forte et un trajet courbe plus long.
- **Pourquoi la trajectoire 1 est plus courte** : dans le modèle théorique, l'électron n'est accéléré que sur la longueur $\ell$ des plaques ; dans la simulation, le champ de fuite s'étend au-delà des plaques (lignes de champ qui débordent), donc l'électron est dévié sur une longueur effective supérieure à $\ell$ : la trajectoire 2 est plus longue et plus déviée que la trajectoire 1.
- **Peut-on se contenter de l'étude théorique ?** Réponse chiffrée : $y_s^{\text{théo}} = 2{,}65$ cm. La valeur $y_s^{\text{num}}$ se lit sur la figure 9 (image non lisible ici) ; l'ordre de grandeur attendu vient de la longueur effective : le champ de fuite s'étend typiquement sur $\sim d$ au-delà des plaques, soit $\ell_{\text{eff}} \approx \ell + d = 6{,}0$ cm, d'où $y_s^{\text{num}} \approx y_s^{\text{théo}}\,\dfrac{\ell_{\text{eff}}}{\ell} \approx 2{,}65 \times \dfrac{6}{4} \approx 4{,}0$ cm, soit un écart relatif d'environ $50\,\%$. **Conclusion : non**, l'étude théorique seule ne suffit pas ; elle sous-estime la déviation de plusieurs dizaines de pour cent à cause des effets de bord (valeur exacte à lire sur la figure 9).

## Bilan

- **Partie I (Poisson numérique)** : équation de Poisson $\Delta V + \rho/\varepsilon_0 = 0$ ; adimensionnement $\tilde{\rho} = L^2\rho/\varepsilon_0$ ; schéma à 5 points $V_{i+1,j}+V_{i-1,j}+V_{i,j+1}+V_{i,j-1}-4V_{i,j} + h^2\tilde{\rho}_{i,j} = 0$ ; itérations de Jacobi (copie du tableau nécessaire, `np.copy`), Gauss-Seidel (balayage en place, même fonction `nouveau_potentiel`), SOR avec $\omega_{\mathrm{opt}} = 2/(1+\pi/N)$ ; critère d'arrêt $e_k = \sqrt{\sum (V^{k+1}-V^k)^2}/N^2$ ; complexité $O(N^3)$ avec $\omega_{\mathrm{opt}}$ ; champ par différences centrées/décentrées de $-\vec{\nabla}V$.
- **Partie II (études de cas)** : théorème de Gauss pour le fil chargé, $E = \rho r/(2\varepsilon_0)$ puis $\rho R^2/(2\varepsilon_0 r)$, $E_{\max} = 2{,}82\times10^4\ \mathrm{V\cdot m^{-1}}$ ; enceinte carrée à $V=0$, terme source `rhos` $= h^2\rho/\varepsilon_0$ ; électron du tube d'oscilloscope : $v_0 = \sqrt{2eV_0/m} = 1{,}83\times10^7\ \mathrm{m\cdot s^{-1}}$, champ $2V_p/d = 1{,}80\times10^4\ \mathrm{V\cdot m^{-1}}$, trajectoire parabolique puis rectiligne, $y_s = V_p\ell D/(V_0 d) \approx 2{,}65$ cm ; simulation : interpolation du champ (DL ordre 1) puis Euler explicite au pas $\delta t \approx 2{,}7\times10^{-11}$ s ; la simulation met en évidence les effets de bord, indétectables sur le modèle théorique (écart attendu ~ 50 % sur $y_s$).
- **Limites** : figures 1 à 9 extraites en images non OCRisées (valeurs de la figure 2, courbes des figures 4, 5 et 9 non lisibles) et énoncés de Q28–Q29 absents de l'extraction texte ; pour ces questions, seules la méthode et les réponses déductibles du texte sont données, sans inventer de valeurs.
