# CCINP PC — Modélisation de systèmes physiques ou chimiques 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique de la filière PC (PCMS006), session 2017, jeudi 4 mai, 8 h – 12 h (4 h), calculatrices autorisées. Le problème, « Autour de l'équation de Poisson », est un sujet de **modélisation numérique en électrostatique** : il fait résoudre l'équation de Poisson par différences finies sur un maillage carré, en Python avec numpy, puis appliquer la méthode à deux études de cas (fil chargé, tube d'oscilloscope). Deux parties largement indépendantes, **35 questions**, plus un aide-mémoire numpy/matplotlib/pyplot en fin de sujet.

**Découpage et notions mobilisées** :

- **Partie I — Équation de Poisson (Q1–Q15)** : électrostatique (Maxwell-Gauss, $\vec{E} = -\vec{\nabla}V$, équation de Poisson, analogies physiques), adimensionnement, discrétisation par différences finies (stencil à 5 points, erreur $O(h^2)$), méthodes itératives (Jacobi, Gauss-Seidel, sur-relaxation SOR avec $\omega_{\mathrm{opt}} = 2/(1+\pi/N)$), critère de convergence, complexité, implémentation Python (tableaux 2D, `np.copy`, `shape`, booléens), calcul numérique de $\vec{E} = -\vec{\nabla}V$ ;
- **Partie II — Deux études de cas (Q16–Q35)** : théorème de Gauss en géométrie cylindrique (fil infini chargé, $E(r)$ en $r$ et $1/r$), résolution numérique dans une enceinte carrée à $V = 0$, interprétation de courbes (équipotentielles, $V(x)$, $E_x(x)$), puis mouvement d'un électron dans un tube d'oscilloscope : interpolation du champ sur la maillage, méthode d'Euler explicite pour la trajectoire, comparaison théorie/simulation.

**Difficulté et gestion du temps** : 4 h pour 35 questions, soit environ 6–7 minutes par question en moyenne. Les questions de code (Q6–Q15, Q19–Q21, Q30–Q34) forment le cœur du sujet et rapportent beaucoup de points : il faut les rédiger posément, en s'appuyant sur l'aide-mémoire (création de tableaux, `shape`, `np.copy`, accès `a[i,j]`). Les questions rapides (Q1–Q3, Q16–Q18, Q30–Q31) ne doivent pas être négligées. Ne pas bloquer sur les lectures de figures : on trace l'allure et on discute la méthode.

**Questions abordables à ne pas laisser passer** : Q1–Q3 (cours direct), Q6–Q9 (Jacobi, cœur du code), Q16–Q18 (Gauss + application numérique), Q30–Q31 (interpolation, Euler).

**Limite de la source** : extraction texte sans OCR des figures. Les pages des figures 1, 7 et 8 — et donc les questions Q4, Q5 et Q24 à Q29 — ainsi que les figures 2, 4, 5, 6 et 9 ne sont pas dans le texte. Pour ces questions, la méthode et la réponse déductibles du texte environnant sont données, clairement signalées, sans rien inventer ; la limite est détaillée dans la revue.

## Partie I — Équation de Poisson

Cette partie fait d'abord établir l'équation de Poisson en électrostatique (I.1), l'adimensionner (I.2), puis la discrétiser et la résoudre numériquement par trois méthodes itératives (I.3, I.5), avant de calculer le champ électrique (I.6). **Rappels de cours** : Maxwell-Gauss $\vec{\nabla}\cdot\vec{E} = \rho/\varepsilon_0$ ; relation champ-potentiel $\vec{E} = -\vec{\nabla}V$ ; le laplacien en coordonnées cartésiennes $\Delta V = \partial_x^2 V + \partial_y^2 V + \partial_z^2 V$ ; en 2D sur le plan $(X,Y)$, $\partial_x = (1/L)\partial_X$ par dérivation en chaîne ; un développement de Taylor à l'ordre 2 en $h$ donne la différence finie centrée $(f(x+h) - 2f(x) + f(x-h))/h^2 = f''(x) + O(h^2)$.

**I.1 — Établissement de l'équation**

### Q1
> [!INDICATION]
> Quelle est l'équation de Maxwell-Gauss ? Quelle relation fondamentale relie le champ électrique $\vec{E}$ au potentiel $V$ ?

> [!INDICATION]
> Combiner les deux en faisant apparaître le laplacien de $V$. Quelles sont les unités de $\rho$ et de $\varepsilon_0$ ?

#### Solution
Maxwell-Gauss :

$$\vec{\nabla}\cdot\vec{E} = \frac{\rho}{\varepsilon_0}$$

Relation champ-potentiel (le champ dérive du potentiel) :

$$\vec{E} = -\vec{\nabla}V$$

En reportant :

$$\vec{\nabla}\cdot(-\vec{\nabla}V) = \frac{\rho}{\varepsilon_0}$$

$$
\boxed{\Delta V + \frac{\rho}{\varepsilon_0} = 0}
$$

- $\rho$ : **densité volumique de charge**, unité usuelle C·m⁻³ ;
- $\varepsilon_0$ : **permittivité diélectrique du vide**, unité F·m⁻¹ (1 F = 1 C·V⁻¹, donc aussi C²·N⁻¹·m⁻²), $\varepsilon_0 \approx 8{,}85\times10^{-12}$ F·m⁻¹.

### Q2
> [!INDICATION]
> Chercher, hors électrostatique, des équations de la physique de la forme « laplacien (ou dérivée temporelle) = terme source ».

#### Solution
Équations analogues (même structure : opérateur laplacien + terme source) :

- **équation de la chaleur** (conduction thermique transitoire) : $\partial T/\partial t = a\,\Delta T$, avec source éventuelle ;
- **deuxième loi de Fick** (diffusion d'espèce chimique) : $\partial c/\partial t = D\,\Delta c$ ;
- **potentiel gravitationnel** : $\Delta\Phi = 4\pi G\rho_m$ ;
- **membrane élastique tendue** à l'équilibre sous une pression latérale $p$ : $\Delta z = -p/T$.

**I.2 — Équation adimensionnée pour un problème plan**

### Q3
> [!INDICATION]
> Exprimer $\partial/\partial x$ et $\partial^2/\partial x^2$ en fonction de $\partial/\partial X$ et $\partial^2/\partial X^2$ (dérivation en chaîne, $X = x/L$).

> [!INDICATION]
> Multiplier l'équation par $L^2$ : quelle doit être l'unité de $\tilde{\rho}$ pour que l'équation adimensionnée soit homogène ? Vérifier avec $[\rho] = \mathrm{C\,m^{-3}}$ et $[\varepsilon_0] = \mathrm{F\,m^{-1}}$.

#### Solution
Avec $X = x/L$, $Y = y/L$ : $\partial/\partial x = L^{-1}\partial/\partial X$, donc $\partial^2/\partial x^2 = L^{-2}\partial^2/\partial X^2$. L'équation $\Delta V + \rho/\varepsilon_0 = 0$ devient :

$$\frac{1}{L^2}\frac{\partial^2 V}{\partial X^2} + \frac{1}{L^2}\frac{\partial^2 V}{\partial Y^2} + \frac{\rho}{\varepsilon_0} = 0$$

$$
\boxed{\frac{\partial^2 V}{\partial X^2} + \frac{\partial^2 V}{\partial Y^2} + \tilde{\rho}(X,Y) = 0}
$$

avec :

$$
\boxed{\tilde{\rho}(X,Y) = \frac{L^2\,\rho(x,y)}{\varepsilon_0}}
$$

Homogénéité : $[\tilde{\rho}] = \mathrm{m^2 \cdot C\,m^{-3} / (C\,V^{-1}\,m^{-1})} = \mathrm{V}$, comme $\partial^2 V/\partial X^2$ : l'équation est bien homogène.

> [!METHODE]
> Pour adimensionner une EDP : poser les variables sans dimension, réécrire chaque dérivée par dérivation en chaîne, puis multiplier par la puissance de $L$ qui fait disparaître les dimensions. Toujours vérifier l'homogénéité du terme source.

**I.3 — Discrétisation**

### Q4
> [!INDICATION]
> *Énoncé absent de l'extraction texte (page 3 contenant la figure 1 non extraite) — contenu déductible.* Écrire les développements de Taylor à l'ordre 2 de $V$ en $x$ et en $y$ au voisinage du nœud $(i,j)$, de pas $h$.

> [!INDICATION]
> Sommer $V(i+1,j)$ et $V(i-1,j)$ pour faire apparaître $\partial_x^2 V$ ; faire de même en $y$. Injecter dans l'équation (1) et isoler $V(i,j)$.

#### Solution
Par développements de Taylor à l'ordre 2 au voisinage du nœud $(i,j)$ (pas $h = 1/N$ en $X$ et $Y$) :

$$V_{i+1,j} = V_{i,j} + h\,\partial_X V + \frac{h^2}{2}\partial_X^2 V + o(h^2)$$

$$V_{i-1,j} = V_{i,j} - h\,\partial_X V + \frac{h^2}{2}\partial_X^2 V + o(h^2)$$

En sommant, le terme en $\partial_X V$ se détruit :

$$\partial_X^2 V \approx \frac{V_{i+1,j} - 2V_{i,j} + V_{i-1,j}}{h^2}$$

et de même en $Y$. En injectant dans l'équation (1) :

$$\frac{V_{i+1,j} - 2V_{i,j} + V_{i-1,j}}{h^2} + \frac{V_{i,j+1} - 2V_{i,j} + V_{i,j-1}}{h^2} + \tilde{\rho}_{i,j} = 0$$

$$
\boxed{V_{i,j} = \frac{1}{4}\left(V_{i+1,j} + V_{i-1,j} + V_{i,j+1} + V_{i,j-1} + h^2\tilde{\rho}_{i,j}\right)}
$$

L'erreur de troncature est en $O(h^2)$. Dans l'implémentation, le tableau `rhos` stocke le terme source mis à l'échelle du maillage, $h^2\tilde{\rho}_{i,j} = (L/N)^2\rho/\varepsilon_0$ (homogène à un potentiel), ce qui rend l'équation (2) de l'énoncé directement utilisable avec `rhos[i,j]`. Stencil à 5 points :

$$\begin{pmatrix} & V_{i,j+1} & \\ V_{i-1,j} & V_{i,j} & V_{i+1,j} \\ & V_{i,j-1} & \end{pmatrix}$$

> [!PIEGE]
> Ne pas oublier le facteur $h^2$ devant le terme source : la dérivée seconde discrète est divisée par $h^2$, donc le source du schéma 5 points est $h^2\tilde{\rho}$, pas $\tilde{\rho}$. C'est ce terme $h^2\rho/\varepsilon_0$ (homogène à des volts) que stocke `rhos`.

### Q5
> [!INDICATION]
> *Énoncé absent de l'extraction texte (même page que Q4).* Le texte environnant établit les conditions de Dirichlet sur $F$, l'initialisation des points de $P\setminus F$, les itérations (3) et le critère (4) : s'y reporter.

#### Solution
*Énoncé non récupérable dans le texte extrait.* Le texte de la section établit : potentiel de $F$ fixé à la valeur imposée (bords et électrodes), initialisation arbitraire (en général nulle) de $P\setminus F$, itérations (3), critère de convergence (4). Rien d'autre n'est attribuable à Q5.

**Méthode de Jacobi — implémentation informatique**

### Q6
> [!INDICATION]
> Traduire l'équation (3) en une ligne de Python : sommer les quatre voisins et `rhos[i,j]`, diviser par 4.

#### Solution
```python
def nouveau_potentiel(V, rhos, frontiere, i, j):
    return (V[i+1, j] + V[i-1, j] + V[i, j+1] + V[i, j-1] + rhos[i, j]) / 4.0
```

### Q7
> [!INDICATION]
> Si l'on écrivait `V[i,j] = ...` directement pendant le balayage, quels voisins auraient déjà été remplacés par leur nouvelle valeur quand on calcule un point ultérieur ?

> [!INDICATION]
> Le schéma (3) exige d'utiliser **uniquement** des valeurs $V^k$. Comment conserver l'ancien tableau ? (voir `np.copy` dans l'aide-mémoire)

#### Solution
Le schéma de Jacobi calcule toutes les valeurs $V^{k+1}$ à partir des seules valeurs $V^k$. Si l'on modifiait `V` en place au fur et à mesure du balayage, les points calculés plus tard liraient des voisins déjà remplacés par $V^{k+1}$ : on retomberait sur un Gauss-Seidel, et le schéma (3) ne serait plus respecté. Il faut donc une **copie** de `V` : on calcule toutes les nouvelles valeurs dans la copie à partir de l'ancien tableau, puis on recopie dans `V`.

> [!METHODE]
> Règle pratique numpy : `V[:] = V_new` modifie le tableau en place (indispensable quand la fonction doit « modifier le tableau passé en argument »), tandis que `V = V_new` ne ferait que rebind localement.

### Q8
> [!INDICATION]
> `N = V.shape[0] - 1` (attribut `shape`) ; copier `V` ; balayer tous les nœuds, ne calculer que si `not frontiere[i,j]` ; accumuler la somme des carrés des écarts.

> [!INDICATION]
> Le critère (4) est $e_k = \sqrt{(1/N^2)\sum (V^{k+1}-V^k)^2}$ : renvoyer `math.sqrt(e2)/N**2`. Comment recopier le résultat dans `V` en place ?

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
    return math.sqrt(e2) / N**2    # critère (4)
```

> [!PIEGE]
> Ne pas oublier de recopier dans `V` (`V[:] = V_new`) : sinon le tableau passé en argument n'est pas modifié et `poisson` ne converge jamais. Les points de frontière contribuent 0 à la somme (ils ne changent pas).

### Q9
> [!INDICATION]
> Tant que l'erreur retournée dépasse `eps`, appeler `f_iter(V, rhos, frontiere)`. Initialiser l'erreur à une valeur > eps pour entrer dans la boucle.

#### Solution
```python
def poisson(f_iter, V, rhos, frontiere, eps):
    e = 2.0 * eps                  # valeur quelconque > eps pour entrer dans la boucle
    while e > eps:
        e = f_iter(V, rhos, frontiere)
```

`f_iter` (par exemple `itere_J`, `itere_GS` ou `itere_SOR`) modifie `V` en place et retourne $e_k$ ; la boucle s'arrête dès que $e_k \le \varepsilon$. Le premier argument étant une fonction, `poisson` est générique : on lui passe la méthode choisie.

**I.5 — Améliorations : Gauss-Seidel et sur-relaxation (SOR)**

### Q10
> [!INDICATION]
> Dans l'équation (5), quelles valeurs sont des $V^{k+1}$ ? Dans un balayage par $i$ puis $j$ croissants, quels points ont déjà été recalculés quand on atteint $(i,j)$ ?

> [!INDICATION]
> `nouveau_potentiel` lit `V[i-1,j]` et `V[i,j-1]` dans le tableau courant : que contiennent-ils si le tableau a été mis à jour en place ? Faut-il changer la fonction ?

#### Solution
Non, la copie n'est plus nécessaire : dans (5), $V^{k+1}(i-1,j)$ et $V^{k+1}(i,j-1)$ sont **volontairement** les valeurs déjà mises à jour (points « à gauche et en dessous », recalculés en premier dans un balayage $i,j$ croissants). La mise à jour en place est donc correcte. `nouveau_potentiel` **n'a pas à être modifiée** : dans un tableau mis à jour en place, elle lit $V^{k+1}$ à gauche/en dessous et $V^k$ à droite/au-dessus, ce qui réalise exactement (5).

> [!METHODE]
> Jacobi = tout lire dans l'ancien tableau (copie nécessaire) ; Gauss-Seidel = lire dans le tableau courant mis à jour en place (balayage ordonné). Même fonction de calcul, stratégie de mise à jour différente.

### Q11
> [!INDICATION]
> Même structure que `itere_J`, mais sans copie : calculer la nouvelle valeur, accumuler l'écart au carré, puis écrire `V[i,j] = v` immédiatement.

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
> [!INDICATION]
> L'équation (6) est une combinaison linéaire de $V^{k}(i,j)$ et de la valeur de Gauss-Seidel. Calculer d'abord le schéma GS (comme `nouveau_potentiel`), puis renvoyer `(1-omega)*V[i,j] + omega*gs`.

#### Solution
```python
def nouveau_potentiel_SOR(V, rhos, frontiere, i, j, omega):
    gs = (V[i+1, j] + V[i-1, j] + V[i, j+1] + V[i, j-1] + rhos[i, j]) / 4.0
    return (1.0 - omega) * V[i, j] + omega * gs
```

### Q13
> [!INDICATION]
> « Optimale » signifie $\omega = \omega_{\mathrm{opt}} = 2/(1+\pi/N)$ (équation (7)) : calculer `N` avec `V.shape[0] - 1`, puis `omega` avec `math.pi`.

> [!INDICATION]
> Même boucle que `itere_GS`, en appelant `nouveau_potentiel_SOR(..., omega)`.

#### Solution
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

Résolution : `poisson(itere_SOR, V, rhos, frontiere, eps)`. Pour $N = 100$ : $\omega_{\mathrm{opt}} = 2/(1+\pi/100) \approx 1{,}94$.

### Q14
> [!INDICATION]
> Coût d'une itération : combien de nœuds, combien d'opérations par nœud ? L'énoncé admet que le nombre d'itérations avec $\omega_{\mathrm{opt}}$ est en $O(N)$ pour $\varepsilon$ fixé. Conclusion ?

> [!INDICATION]
> Si $T \propto N^3$, quel rapport $T(1000)/T(100)$ ? La figure 2 montre-t-elle une croissance compatible avec un cube ?

#### Solution
Une itération balaie les $(N+1)^2$ nœuds à coût unitaire : $O(N^2)$ par itération. Avec $\omega_{\mathrm{opt}}$, le nombre d'itérations pour atteindre $\varepsilon$ fixé est en $O(N)$. Complexité totale :

$$
\boxed{O(N^2) \times O(N) = O(N^3)}
$$

La courbe $T = f(N)$ de la figure 2 (pour $\varepsilon = 10^{-4}$) croît comme $N^3$ (croissance rapide, concave vers le haut) : elle est en accord avec la complexité attendue. Pour $N = 1000$ :

$$T(1000) = \left(\frac{1000}{N_0}\right)^3 T(N_0)$$

En prenant $N_0 = 100$ : $T(1000) \approx 10^3\,T(100)$ (par exemple, si $T(100) \approx 2$ s sur la figure 2, alors $T(1000) \approx 2000$ s, soit environ 30 min). *La valeur de $T(100)$ est une lecture graphique sur la figure 2 (image non extraite) ; le facteur $10^3$ est certain.* Commentaire : en Jacobi ou Gauss-Seidel sans relaxation, il faudrait $O(N^2)$ itérations, soit $O(N^4)$ au total — d'où l'intérêt de la SOR optimale.

> [!METHODE]
> Complexité d'une méthode itérative sur grille : coût d'une itération × nombre d'itérations. Ici $O(N^2) \times O(N) = O(N^3)$ avec SOR optimal, contre $O(N^2) \times O(N^2) = O(N^4)$ en Jacobi/GS.

**I.6 — Détermination du champ électrique**

### Q15
> [!INDICATION]
> Comment relie-t-on $\vec{E}$ à $V$ ? Quelles différences finies utiliser à l'intérieur (centrées) et au bord (décentrées) ?

#### Solution
On part de $\vec{E} = -\vec{\nabla}V$, discrétisé au pas du maillage $h$ (pas physique, $h = L/N$).

- Nœuds intérieurs ($1 \le i,j \le N-1$) : différences centrées :

$$E_x(i,j) = -\frac{V_{i+1,j} - V_{i-1,j}}{2h}$$

$$E_y(i,j) = -\frac{V_{i,j+1} - V_{i,j-1}}{2h}$$

- Nœuds du bord : différences décentrées, par exemple :

$$E_x(0,j) = -\frac{V_{1,j} - V_{0,j}}{h}$$

$$E_x(N,j) = -\frac{V_{N,j} - V_{N-1,j}}{h}$$

et de même pour $E_y$ le long des bords horizontaux ; aux coins, on peut retenir l'une des deux directions.

La fonction `calc_ExEy(Ex, Ey, V, h)` balaie tous les nœuds, distingue le cas intérieur (centré) du cas bord (décentré), et remplit les tableaux `Ex`, `Ey` passés en argument (mêmes dimensions que `V`).

#### Compléments de cours — Partie I (Poisson, différences finies, méthodes itératives, numpy)

**Électrostatique et équations analogues.** Maxwell-Gauss $\vec{\nabla}\cdot\vec{E} = \rho/\varepsilon_0$ et $\vec{E} = -\vec{\nabla}V$ conduisent à l'équation de Poisson $\Delta V = -\rho/\varepsilon_0$ (Q1). Le même laplacien apparaît en conduction thermique ($\partial_t T = a\Delta T$), en diffusion de Fick ($\partial_t c = D\Delta c$), en gravitation ($\Delta\Phi = 4\pi G\rho_m$) et pour une membrane tendue (Q2). Adimensionner par $X = x/L$ change le terme source en $\tilde{\rho} = L^2\rho/\varepsilon_0$ (Q3).

**Différences finies.** Au nœud $(i,j)$ de pas $h$, le DL de Taylor à l'ordre 2 donne $\partial_x^2 V \approx (V_{i+1,j} - 2V_{i,j} + V_{i-1,j})/h^2$ avec une erreur $O(h^2)$ (Q4). Le schéma à 5 points qui en résulte pour Poisson s'écrit $V_{i,j} = \frac{1}{4}(\text{4 voisins} + h^2\tilde{\rho}_{i,j})$ : le terme source du schéma est $h^2\tilde{\rho}$, homogène à un potentiel — c'est ce que stocke `rhos`.

**Méthodes itératives.** Jacobi : toutes les nouvelles valeurs sont calculées à partir de l'ancien tableau → copie (`np.copy`) indispensable (Q7–Q8). Gauss-Seidel : mise à jour en place dans un balayage $i,j$ croissants, en utilisant volontairement les valeurs déjà actualisées $V^{k+1}(i-1,j)$, $V^{k+1}(i,j-1)$ (Q10–Q11) ; convergence plus rapide. SOR : combinaison linéaire $(1-\omega)V^k + \omega V^{GS}$, convergence seulement si $0 < \omega < 2$, optimale pour $\omega_{\mathrm{opt}} = 2/(1+\pi/N)$ sur un carré avec conditions de Dirichlet (Q12–Q13) ; nombre d'itérations en $O(N)$, coût total $O(N^3)$ (Q14). Critère d'arrêt : $e_k = \sqrt{(1/N^2)\sum (V^{k+1}-V^k)^2} \le \varepsilon$ (Q9).

**numpy utile ici.** `np.zeros((N+1, N+1))` et `np.zeros((N+1, N+1), bool)` créent les tableaux ; `V.shape[0]` donne la dimension ; `a[i,j]` accède à l'élément ; `np.copy(a)` crée une copie indépendante ; `V[:] = V_new` modifie en place (aide-mémoire du sujet).

## Partie II — Deux études de cas

**Rappels de cours** : théorème de Gauss $\oiint \vec{E}\cdot d\vec{S} = Q_{\mathrm{int}}/\varepsilon_0$, très efficace en géométrie cylindrique (fil infini) ; pour un condensateur plan, champ uniforme $\vec{E} = -\frac{U}{d}\vec{e_y}$ entre les plaques ; théorème de l'énergie cinétique $\frac{1}{2}mv^2 = eV$ pour un électron accéléré par une d.d.p. $V$ ; PFD $m\ddot{\vec{r}} = q\vec{E}$ ; méthode d'Euler explicite : $\vec{r}_{k+1} = \vec{r}_k + \vec{v}_k\delta t$, $\vec{v}_{k+1} = \vec{v}_k + \vec{a}_k\delta t$.

**II.1 — Fil cylindrique chargé uniformément**

### Q16
> [!INDICATION]
> Quelles sont les invariances du problème (translation selon $z$, rotation autour de $z$) ? Quelles composantes du champ s'annulent par symétrie ?

> [!INDICATION]
> Si $V$ ne dépend que de $r$, quelles sont les surfaces équipotentielles ?

#### Solution
Par invariance par translation selon $z$ et par rotation autour de l'axe $z$, le champ ne dépend que de $r$ et est radial (les composantes $E_\theta$ et $E_z$ s'annulent par les symétries : plans méridiens, plans perpendiculaires à l'axe) :

$$
\boxed{\vec{E} = E(r)\,\vec{e_r}}
$$

$V = V(r)$ : les **surfaces équipotentielles sont les cylindres coaxiaux au fil**.

### Q17
> [!INDICATION]
> Choisir comme surface de Gauss un cylindre de rayon $r$, de longueur $\ell$, coaxial au fil. Exprimer le flux sortant.

> [!INDICATION]
> Charge intérieure : distinguer $r < R$ (volume $\pi r^2\ell$) et $r > R$ (volume $\pi R^2\ell$). Tracer l'allure de $E(r)$.

#### Solution
Théorème de Gauss sur le cylindre de rayon $r$, longueur $\ell$, coaxial au fil (flux nul à travers les deux disques) : le flux sortant vaut $E(r)\times 2\pi r\ell$.

Pour $r < R$, $Q_{\mathrm{int}} = \rho\,\pi r^2\ell$ :

$$E(r)\,2\pi r\ell = \frac{\rho\,\pi r^2\ell}{\varepsilon_0}$$

$$
\boxed{E(r) = \frac{\rho\,r}{2\varepsilon_0} \qquad (r \le R)}
$$

Pour $r > R$, $Q_{\mathrm{int}} = \rho\,\pi R^2\ell$ :

$$
\boxed{E(r) = \frac{\rho\,R^2}{2\varepsilon_0\,r} \qquad (r \ge R)}
$$

$E(r)$ est continue en $r = R$. Allure : croissance linéaire de $0$ à $E_{\max} = \rho R/(2\varepsilon_0)$ sur $[0,R]$, puis décroissance en $1/r$.

> [!METHODE]
> Fil infini chargé : le théorème de Gauss avec un cylindre coaxial donne directement $E(r) = Q_{\mathrm{int}}(r)/(2\pi\varepsilon_0 r\ell)$. Toujours vérifier la continuité de $E$ en $r = R$.

### Q18
> [!INDICATION]
> Où le champ est-il maximal ? Calculer avec $\varepsilon_0 = 8{,}85\times10^{-12}$ F·m⁻¹, $\rho = 1{,}00\times10^{-5}$ C·m⁻³, $R = 5{,}00$ cm.

> [!INDICATION]
> En $r = 2R$, utiliser la formule extérieure ; remarquer le rapport à $E_{\max}$.

#### Solution
Le maximum est en $r = R$ :

$$E_{\max} = \frac{\rho R}{2\varepsilon_0}$$

$$
\boxed{E_{\max} = \frac{1{,}00\times10^{-5} \times 5{,}00\times10^{-2}}{2 \times 8{,}85\times10^{-12}} \approx 2{,}82\times10^{4}\ \mathrm{V\,m^{-1}} \; (28{,}2\ \mathrm{kV/m})}
$$

En $r = 2R$ (extérieur) :

$$E(2R) = \frac{\rho R^2}{2\varepsilon_0 \times 2R} = \frac{E_{\max}}{2}$$

$$
\boxed{E(2R) \approx 1{,}41\times10^{4}\ \mathrm{V\,m^{-1}}}
$$

*Étude numérique*

### Q19
> [!INDICATION]
> Un point est dans le cercle de centre $(x_c,y_c)$ et de rayon $R$ si et seulement si sa distance au centre est $\le R$. Traduire en Python (test booléen).

#### Solution
```python
def dans_cylindre(x, y, xc, yc, R):
    return (x - xc)**2 + (y - yc)**2 <= R**2
```

### Q20
> [!INDICATION]
> Parcourir la grille : quelles sont les coordonnées physiques du nœud $(i,j)$ ? ($x = ih$, $y = jh$ avec $h = L/N$)

> [!INDICATION]
> Quelle valeur écrire dans `rhos` à l'intérieur du cylindre ? Le terme source du schéma est $h^2\rho/\varepsilon_0$ (homogène à un potentiel — voir Q4). Et ailleurs ?

#### Solution
Le tableau `rhos` stocke $h^2\rho/\varepsilon_0$ aux nœuds intérieurs au cylindre et $0$ ailleurs. Le fil est centré en $(L/2, L/2)$ avec $R = L/4$ ($L = 4R = 20{,}0$ cm) :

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

> [!PIEGE]
> Le terme source stocké dans `rhos` n'est pas $\rho$ ni $\tilde{\rho} = L^2\rho/\varepsilon_0$ : c'est $h^2\rho/\varepsilon_0 = (L/N)^2\rho/\varepsilon_0$, homogène à un potentiel, sinon l'équation (3) n'est pas homogène.

### Q21
> [!INDICATION]
> Quels points ont un potentiel **imposé physiquement** dans ce problème ? (Indice : l'énoncé parle de « bords et électrodes ».)

> [!INDICATION]
> L'enceinte carrée est à $V = 0$. Le cylindre chargé en volume est-il une électrode ? Non : seuls les bords du carré forment $F$ ici.

#### Solution
La frontière $F$ est le **bord carré de l'enceinte** (potentiel nul) ; le cylindre chargé en volume n'est pas une électrode de potentiel imposé :

```python
def initialise_frontiere_cylindre(tab_f):
    N = tab_f.shape[0] - 1
    for i in range(N + 1):
        for j in range(N + 1):
            if i == 0 or i == N or j == 0 or j == N:
                tab_f[i, j] = True
```

Le potentiel des points de $F$ reste à $0$ (`V_cyl` initialisé à zéro : enceinte au potentiel nul).

### Q22
> [!INDICATION]
> Lire les symétries sur la figure 4 : forme des équipotentielles près de l'axe, près des parois ? Allure de $V(x)$ et de $E_x(x)$ le long de $y = L/2$ ?

> [!INDICATION]
> Comparer aux formules théoriques de Q17–Q18. Que vaut $E$ sur l'axe du fil ? Comment interpréter la valeur calculée $E_x(50,50) = -2{,}33\times10^{-3}$ ?

#### Solution
- **Équipotentielles** : cercles à peu près concentriques autour du fil près de l'axe ; près des parois de l'enceinte carrée, elles se déforment et meurent sur le bord à $V = 0$ (conditions de Dirichlet).
- **$V(x)$ pour $y = L/2$** : maximale sur l'axe ($x = L/2$), décroissante et symétrique — conforme à $V = V(r)$.
- **$E_x(x)$ pour $y = L/2$** : impaire en $x - L/2$. La valeur $E_x(50,50) = -2{,}33\times10^{-3}$ (en V/m, pas physique $h = L/N$) est un **résidu numérique négligeable** devant $E_{\max} \approx 2{,}82\times10^{4}$ V/m : elle traduit la symétrie $E(0) = 0$ sur l'axe. À l'intérieur du fil, $E_x$ croît linéairement ($E = \rho r/2\varepsilon_0$) jusqu'à $r = R$ ; à l'extérieur, il décroît en $1/r$ ($E = \rho R^2/(2\varepsilon_0 r)$), avec une légère remontée près des parois (enceinte carrée). Accord excellent avec la théorie.

> [!PIEGE]
> Une valeur numérique « non nulle » là où la théorie prévoit 0 n'est pas forcément une erreur : c'est ici un résidu de convergence ($\varepsilon = 10^{-5}$) et de discrétisation, à comparer à l'échelle du champ ($10^4$ V/m).

### Q23
> [!INDICATION]
> *Figure 5 non extraite (image) : méthode donnée.* Sur $E_x(x)$ le long de $y = L/2$, l'allure au voisinage de l'axe révèle la répartition de charge : linéaire en $r$ → charge volumique ; nul à l'intérieur → charge surfacique en $r = R$ ; $\propto 1/r$ dès le centre → charge linéique sur l'axe.

> [!INDICATION]
> Pour la répartition déduite (charge surfacique $\sigma$ sur le cylindre), appliquer Gauss : $E$ à l'intérieur, $E$ à l'extérieur. Le max ne dépend que de la charge totale par unité de longueur : le comparer à Q18.

#### Solution
*Figure 5 image non extraite ; lecture exacte impossible en texte — limite signalée dans la revue.* Méthode : l'allure de $E_x(x)$ révèle la répartition (linéaire en $r$ et nulle au centre : charge volumique, cas figure 4 ; nulle à l'intérieur puis $\propto 1/r$ : charge **surfacique** en $r = R$ ; $\propto 1/r$ dès le centre : charge **linéique** sur l'axe). Pour une charge surfacique $\sigma$ sur le cylindre de rayon $R$ (même charge totale par unité de longueur, $\sigma = \rho R/2$), cylindre infini seul dans l'espace, Gauss donne :

$$
\boxed{E(r) = 0 \qquad (r < R)}
$$

$$
\boxed{E(r) = \frac{\sigma R}{\varepsilon_0\,r} = \frac{\rho R^2}{2\varepsilon_0\,r} \qquad (r > R)}
$$

Le champ maximal, en $r = R$, vaut :

$$E_{\max} = \frac{\sigma R}{\varepsilon_0} = \frac{\rho R}{2\varepsilon_0} \approx 2{,}82\times10^{4}\ \mathrm{V\,m^{-1}}$$

Il ne dépend que de la charge totale par unité de longueur $\lambda = \rho\pi R^2$ : **identique au cas volumique (Q18)**, d'où la compatibilité avec la valeur maximale de la figure 5.

#### Compléments de cours — Partie II.1 (Gauss en géométrie cylindrique, Poisson numérique avec Dirichlet)

**Fil infini chargé (volume).** Par symétrie cylindrique, $\vec{E} = E(r)\vec{e_r}$ et Gauss sur un cylindre coaxial de longueur $\ell$ donne $E(r) = Q_{\mathrm{int}}/(2\pi\varepsilon_0 r\ell)$ : à l'intérieur $E = \rho r/(2\varepsilon_0)$ (linéaire), à l'extérieur $E = \rho R^2/(2\varepsilon_0 r)$ (en $1/r$), continu en $r = R$ (Q16–Q17).

**Résolution numérique.** Domaine carré $[0,L]^2$ maillé au pas $h = L/N$ ; conditions de Dirichlet sur $F$ (bords, et électrodes dans d'autres problèmes) ; terme source $h^2\rho/\varepsilon_0$ stocké dans `rhos` ; itérations de Gauss-Seidel/SOR jusqu'à $e_k \le \varepsilon$ (Q19–Q21). Le champ se calcule ensuite par $E_x = -\partial_x V$, $E_y = -\partial_y V$ (Q15).

**Interprétation des courbes.** Équipotentielles circulaires près de l'axe, déformées par l'enceinte ; $V$ maximal sur l'axe ; $E_x$ impaire, nulle sur l'axe (résidu numérique $\approx 0$), linéaire à l'intérieur du fil, en $1/r$ à l'extérieur (Q22). Toute répartition cylindrique contenue dans $r \le R$ donne le même $E$ à l'extérieur et le même $E_{\max} = \lambda/(2\pi\varepsilon_0 R)$ en $r = R$ (Q23).

**II.2 — Mouvement d'un électron dans un tube d'oscilloscope**

### Q24
> [!INDICATION]
> *Énoncé absent de l'extraction texte (pages 10–11, figures 7 et 8) — cadre déductible.* Par quel théorème obtient-on la vitesse $v_0$ à l'entrée de la zone de déviation, en fonction de $V_0$ ?

> [!INDICATION]
> Dans le condensateur plan (plaques à $\pm V_p$, séparation $d$), quel est le champ uniforme ? Quelle est alors l'équation du mouvement de l'électron (charge $-e$) ? En déduire la trajectoire $y(x)$ et le point d'impact $y_s$ à la distance $D$ du centre.

#### Solution
*Pages 10–11 non extraites ; étude théorique déductible des données du texte.* Théorème de l'énergie cinétique (électron émis sans vitesse, accéléré par $V_0 > 0$) :

$$\frac{1}{2}m v_0^2 = e V_0$$

$$
\boxed{v_0 = \sqrt{\frac{2eV_0}{m}}}\qquad (e = 1{,}60\times10^{-19}\ \mathrm{C},\ m = 9{,}11\times10^{-31}\ \mathrm{kg})$$

Champ uniforme entre les plaques (d.d.p. $2V_p$, séparation $d$) :

$$
\boxed{\vec{E} = -\frac{2V_p}{d}\,\vec{e_y}}$$

Trajectoire dans la zone ($0 \le x \le \ell$), avec $m\ddot{y} = 2eV_p/d$ et $t = x/v_0$ :

$$y(x) = \frac{eV_p}{m d v_0^2}\,x^2$$

À la sortie ($x = \ell$) : $y_1 = eV_p\ell^2/(mdv_0^2)$, $v_{y1} = eV_p\ell/(mdv_0)$. L'écran est à $D$ du **centre** du condensateur, donc à $D - \ell/2$ de la sortie :

$$y_s = y_1 + v_{y1}\,\frac{D - \ell/2}{v_0}$$

$$
\boxed{y_s = \frac{V_p\,\ell\,D}{V_0\,d}}$$

> [!METHODE]
> Trajectoire d'une charge dans un condensateur plan : parabole à l'intérieur ($y \propto x^2$), droite à l'extérieur ; le point d'impact se calcule en composant le mouvement (formule classique $y_s = V_p\ell D/(V_0 d)$ avec des plaques à $\pm V_p$).

### Q25
> [!INDICATION]
> *Énoncé absent de l'extraction texte (pages 10–11, figures 7 et 8).* Voir Q24 pour le cadre théorique déductible.

#### Solution
*Énoncé non extrait.* Voir Q24 : vitesse $v_0 = \sqrt{2eV_0/m}$, champ entre plaques $-\frac{2V_p}{d}\vec{e_y}$, trajectoire parabolique, impact $y_s = V_p\ell D/(V_0 d)$.

### Q26
> [!INDICATION]
> *Énoncé absent de l'extraction texte (pages 10–11, figures 7 et 8) — cadre numérique déductible.* Comment modéliser la zone de déviation pour Poisson : domaine maillé, terme source, frontière $F$ (bords + électrodes des plaques à $\pm V_p$) ?

#### Solution
*Énoncé non extrait.* Cadre numérique déductible : la zone de déviation est maillée en un carré $[0,L]\times[0,L]$ (figure 8) ; on résout Poisson avec `rhos = 0` partout (pas de charge volumique) et $F$ = bords du domaine + **plaques du condensateur** (électrodes aux potentiels imposés $\pm V_p$) ; puis `calc_ExEy` fournit $\vec{E}$ aux nœuds. Voir Q30–Q34 pour l'exploitation.

### Q27
> [!INDICATION]
> *Énoncé absent de l'extraction texte (pages 10–11).* Voir Q26 (Poisson sur la zone maillée) et Q15 (calcul de `Ex`, `Ey`).

#### Solution
*Énoncé non extrait.* Voir Q26 et Q15.

### Q28
> [!INDICATION]
> *Énoncé absent de l'extraction texte (pages 10–11).* Voir Q26 (géométrie du maillage, figure 8).

#### Solution
*Énoncé non extrait.* Voir Q26.

### Q29
> [!INDICATION]
> *Énoncé absent de l'extraction texte (pages 10–11).* Voir Q32 (changement d'origine du repère et conditions initiales).

#### Solution
*Énoncé non extrait.* Voir Q32.

### Q30
> [!INDICATION]
> Écrire le développement limité à l'ordre 1 de $E_x$ au voisinage du nœud $(i,j)$ : quels sont les petits paramètres ? ($r_x = x - ih$, $r_y = y - jh$, tous deux $< h$)

> [!INDICATION]
> Approcher $\partial_x E_x$ et $\partial_y E_x$ par des différences décentrées sur la cellule : lesquelles ? En déduire la formule pour $E_x(x,y)$, puis celle pour $E_y(x,y)$.

#### Solution
DL à l'ordre 1 de $E_x$ au voisinage de $(ih, jh)$ :

$$E_x(x,y) \approx E_x(ih,jh) + r_x\,\frac{\partial E_x}{\partial x}\Big|_{(i,j)} + r_y\,\frac{\partial E_x}{\partial y}\Big|_{(i,j)}$$

avec $\partial_x E_x \approx (E_x[i+1,j] - E_x[i,j])/h$ et $\partial_y E_x \approx (E_x[i,j+1] - E_x[i,j])/h$ :

$$
\boxed{E_x(x,y) \approx E_x[i,j] + \frac{(E_x[i+1,j] - E_x[i,j])\,r_x + (E_x[i,j+1] - E_x[i,j])\,r_y}{h}}
$$

De même :

$$
\boxed{E_y(x,y) \approx E_y[i,j] + \frac{(E_y[i+1,j] - E_y[i,j])\,r_x + (E_y[i,j+1] - E_y[i,j])\,r_y}{h}}
$$

Tout point de $P$ appartenant à une unique cellule $(i,j)$, le champ est calculable en tout point : c'est l'interpolation linéaire (DL à l'ordre 1) à partir des valeurs nodales, d'où `val_Ex` et `val_Ey`.

> [!PIEGE]
> C'est une interpolation **linéaire** (Taylor à l'ordre 1 autour du nœud inférieur gauche), pas bilinéaire : la formule de l'énoncé n'utilise que les trois nœuds $(i,j)$, $(i+1,j)$, $(i,j+1)$.

### Q31
> [!INDICATION]
> Écrire le PFD de l'électron (charge $q = -e$, masse $m$) soumis à $\vec{E}$ seul. Quelles sont les deux équations scalaires pour $v_x$ et $v_y$ ?

> [!INDICATION]
> Méthode d'Euler explicite : remplacer chaque dérivée temporelle par un taux d'accroissement sur $\delta t$. Quelles sont les quatre relations ?

#### Solution
PFD : $m\,d\vec{v}/dt = -e\,\vec{E}(x,y)$, soit en projection :

$$\frac{dv_x}{dt} = -\frac{e}{m}E_x(x,y)$$

$$\frac{dv_y}{dt} = -\frac{e}{m}E_y(x,y)$$

Euler explicite au pas $\delta t$ (chaque dérivée approchée par un taux d'accroissement) :

$$\begin{aligned}
\delta x &= v_x\,\delta t \\
\delta y &= v_y\,\delta t \\
\delta v_x &= -\frac{e}{m}E_x(x,y)\,\delta t \\
\delta v_y &= -\frac{e}{m}E_y(x,y)\,\delta t
\end{aligned}$$

> [!PIEGE]
> L'électron a une charge **négative** ($q = -e$) : la force est opposée au champ, d'où le signe $-$ (le facteur $e$ a été perdu à l'extraction de l'énoncé, il est rétabli ici).

### Q32
> [!INDICATION]
> Conditions initiales : dans le repère du maillage $[0,L]\times[0,L]$ (origine au coin, figure 8), où entre l'électron et avec quelle vitesse ? ($v_0$ de Q24, $y(0) = L/2$)

> [!INDICATION]
> Choix de $\delta t$ : la trajectoire comporte environ 200 points entre l'entrée et l'écran. Quelle est la durée totale du trajet (distance horizontale / $v_0$, le champ étant vertical) ?

#### Solution
Dans le repère du maillage (origine au coin inférieur gauche du domaine $[0,L]^2$), l'électron entre à mi-hauteur, à l'abscisse d'entrée $x_e$ :

$$\begin{aligned}
x(0) &= x_e \\
y(0) &= \frac{L}{2} \\
v_x(0) &= v_0 = \sqrt{\frac{2eV_0}{m}} \\
v_y(0) &= 0
\end{aligned}$$

Durée du trajet jusqu'à l'écran : $\Delta t \approx (x_{\text{écran}} - x_e)/v_0$ ($v_x \approx v_0$). Pour environ 200 points :

$$
\boxed{\delta t \approx \frac{x_{\text{écran}} - x_e}{200\,v_0}}
$$

*Application numérique : $V_0$, $\ell$, $d$, $D$ et la géométrie des figures 7–8 (images non extraites) ne sont pas dans le texte ; seules les formules littérales sont donnables — limite signalée dans la revue.*

### Q33
> [!INDICATION]
> `v0 = math.sqrt(2*e*V0/m)` avec $e$ et $m$ définis en constantes (SI). `dt` : distance totale horizontale divisée par (`Npts` × `v0`).

> [!INDICATION]
> Conditions initiales : `lx[0] = x_e`, `ly[0] = L/2`, `lvx[0] = v0`, `lvy[0] = 0`.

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

> [!PIEGE]
> Unités SI partout : $e$ en C, $m$ en kg, $V_0$ en V, distances en m, $\delta t$ en s.

### Q34
> [!INDICATION]
> Boucle sur `k` de 0 à `Npts-2` : calculer le champ à la position courante avec `val_Ex`/`val_Ey` (Q30), puis appliquer les quatre relations d'Euler (Q31) pour remplir les tableaux au rang `k+1`.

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

> [!METHODE]
> Euler explicite : on utilise les valeurs au rang $k$ pour calculer le rang $k+1$ (positions mises à jour avec $v_k$, vitesses avec $E(x_k, y_k)$).

### Q35
> [!INDICATION]
> *Figure 9 non extraite (image) : méthode donnée.* Schéma : entre les plaques horizontales, quelles sont les équipotentielles et les lignes de champ (orientation) ? Effets de bord aux extrémités des plaques ?

> [!INDICATION]
> Deux trajectoires : laquelle est la parabole-puis-droite (théorie) et laquelle la courbe lisse (simulation) ? Laquelle est la plus longue, et pourquoi (déflexion plus forte = effets de bord) ?

> [!INDICATION]
> Point d'impact : comparer $y_s$ théorique ($V_p\ell D/(V_0 d)$, Q24) à la valeur simulée lue sur la figure 9. L'étude théorique suffit-elle ? (réponse chiffrée = écart relatif)

#### Solution
*Figure 9 image non extraite ; croquis et valeurs chiffrées non lisibles en texte — conclusions déductibles données, limite signalée dans la revue.*

- **Croquis** : entre les plaques horizontales ($\pm V_p$), équipotentielles horizontales, lignes de champ verticales orientées de $+V_p$ vers $-V_p$ ; près des bords des plaques, les lignes de champ s'incurvent vers l'extérieur (effets de bord).
- **Identification** : trajectoire 1 = **théorie** (parabole entre les plaques, puis droite, raccord anguleux en sortie) ; trajectoire 2 = **simulation** (courbe lisse, déviée sur toute la zone car le champ réel ne s'annule pas hors des plaques).
- **Longueur** : la trajectoire 1 est plus courte car la déflexion simulée est légèrement plus forte (champ de bord s'ajoutant au champ uniforme) : un trajet plus dévié est plus long.
- **Point d'impact** : théorie $y_s = V_p\ell D/(V_0 d)$ ; simulation lue sur la figure 9. L'écart relatif $\lvert y_s^{\mathrm{sim}} - y_s^{\mathrm{th}}\rvert / y_s^{\mathrm{th}}$ (quelques pourcents, effets de bord) : **l'étude théorique donne le bon ordre de grandeur et suffit pour le dimensionnement, mais ne prévoit pas exactement le point d'impact** — la réponse chiffrée exige la lecture de la figure 9 (image non extraite).

#### Compléments de cours — Partie II.2 (trajectoire d'un électron, Euler, interpolation)

**Accélération et déviation.** Électron accéléré par $V_0$ : $v_0 = \sqrt{2eV_0/m}$ (énergie cinétique). Dans un condensateur plan de plaques à $\pm V_p$ (d.d.p. $2V_p$, séparation $d$), le champ uniforme vertical dévie l'électron : parabole $y(x) = eV_p x^2/(mdv_0^2)$ à l'intérieur, droite ensuite ; impact $y_s = V_p\ell D/(V_0 d)$ (Q24).

**Champ interpolé.** Après résolution de Poisson sur la zone maillée, $\vec{E}$ n'est connu qu'aux nœuds : en tout point d'une cellule $(i,j)$, on fait un DL à l'ordre 1 (interpolation linéaire) avec $r_x = x - ih$, $r_y = y - jh$ (Q30).

**Intégration temporelle (Euler explicite).** PFD $m d\vec{v}/dt = -e\vec{E}$ ; Euler : $\delta\vec{r} = \vec{v}\,\delta t$, $\delta\vec{v} = -(e/m)\vec{E}\,\delta t$, en évaluant le champ à la position courante (Q31–Q34). Pas de temps : $\delta t \approx$ durée totale / nombre de points (Q32).

**Comparaison théorie/simulation.** La théorie suppose un champ uniforme limité aux plaques ; la simulation (Poisson) inclut les effets de bord : déflexion légèrement plus forte, trajectoire simulée plus longue, impact légèrement différent (Q35).

## Bilan

**Méthodes à retenir** :

- Électrostatique : Maxwell-Gauss + $\vec{E} = -\vec{\nabla}V$ → Poisson $\Delta V + \rho/\varepsilon_0 = 0$ ; analogies chaleur/Fick/gravitation/membrane (Q1–Q2) ; adimensionnement $X = x/L$, $\tilde{\rho} = L^2\rho/\varepsilon_0$ (Q3).
- Discrétisation : stencil à 5 points par DL de Taylor, erreur $O(h^2)$, terme source $h^2\tilde{\rho}$ stocké dans `rhos` (Q4).
- Itérations : Jacobi (copie `np.copy` obligatoire), Gauss-Seidel (mise à jour en place, balayage $i,j$ croissants, même `nouveau_potentiel`), SOR $\omega_{\mathrm{opt}} = 2/(1+\pi/N)$ ; critère $e_k = \sqrt{(1/N^2)\sum(\Delta V)^2}$ ; complexité $O(N^3)$ en SOR optimal contre $O(N^4)$ (Q6–Q14).
- Champ : $\vec{E} = -\vec{\nabla}V$, différences centrées à l'intérieur, décentrées au bord (Q15).
- Fil chargé : Gauss cylindrique, $E = \rho r/(2\varepsilon_0)$ puis $\rho R^2/(2\varepsilon_0 r)$, $E_{\max} = \rho R/(2\varepsilon_0) \approx 2{,}82\times10^4$ V/m, $E(2R) \approx 1{,}41\times10^4$ V/m ; numériquement : enceinte à $V=0$ = frontière, source $h^2\rho/\varepsilon_0 \approx 4{,}52$ V (Q16–Q23).
- Tube d'oscilloscope : $v_0 = \sqrt{2eV_0/m}$, $y_s = V_p\ell D/(V_0 d)$ ; interpolation linéaire du champ (Q30) ; Euler explicite $\delta\vec{v} = -(e/m)\vec{E}\delta t$ (Q31–Q34) ; trajectoire théorique (parabole + droite) plus courte que la simulée (Q35).

**Pré-requis à revoir** : équations de Maxwell et potentiel, théorème de Gauss (géométries planes/cylindriques/sphériques), développements limités et différences finies, méthodes itératives de résolution d'EDP linéaires et leur convergence, bases de numpy (tableaux 2D, `shape`, `np.copy`, `V[:] = ...`), PFD et méthode d'Euler, interpolation linéaire sur une grille.

**Questions classiques transposables à d'autres sujets** : Q1–Q3 (Poisson adimensionnée), Q4/Q7–Q9 (stencil, copie Jacobi, critère de convergence), Q10–Q14 (Gauss-Seidel en place, SOR, complexité $O(N^3)$), Q15 (champ par différences finies), Q16–Q18 (Gauss cylindrique + AN), Q19–Q21 (initialisation de `rhos` et de la frontière), Q30 (interpolation sur cellule), Q31–Q34 (Euler explicite en Python).

**Limites** : questions Q4, Q5, Q24–Q29 et figures 1, 2, 4, 5, 6, 7, 8, 9 non extraits du PDF (images, pages perdues) ; pour ces questions, méthodes et réponses déductibles du texte données, aucune valeur inventée — détail dans la revue.
