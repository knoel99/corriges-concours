# CCINP TPC — Modélisation de systèmes physiques ou chimiques 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Modélisation (TPCMO06) du concours CCINP, filière TPC, session 2017 (jeudi 4 mai, 8 h – 12 h, durée 4 h, **calculatrices autorisées**). Sujet de 15 pages en deux parties largement indépendantes, avec un aide-mémoire numpy/matplotlib/pyplot en fin de sujet (création de tableaux, `shape`, `np.copy`, accès `a[i,j]`, tableaux booléens).

**Découpage et notions mobilisées** — 35 questions :

- **Partie I — Équation de Poisson (Q1–Q15)** : électrostatique (Maxwell-Gauss, $\vec{E} = -\vec{\nabla}V$), adimensionnement, discrétisation par différences finies (schéma à 5 points), méthodes itératives de résolution (Jacobi, Gauss-Seidel, sur-relaxation SOR), implémentation Python/numpy, complexité, calcul du champ électrique. Notions : équations aux dérivées partielles elliptiques, conditions de Dirichlet, développements limités, analyse numérique (convergence, ordre), algorithmique sur tableaux 2D.
- **Partie II — Deux études de cas (Q16–Q35)** : II.1, fil cylindrique infini chargé — symétries, théorème de Gauss, puis résolution numérique de Poisson dans une enceinte carrée au potentiel nul ; II.2, électron dans un tube d'oscilloscope — conservation de l'énergie, mouvement dans un champ uniforme, trajectoire parabolique, puis simulation numérique (Poisson dans l'enceinte, interpolation du champ, méthode d'Euler explicite) et comparaison théorie/simulation (effets de bord).

**Difficulté et gestion du temps** : 4 h pour 35 questions, soit environ 6–7 min par question en moyenne. Les questions de cours ou à formule directe (Q1–Q3, Q16–Q18, Q24–Q27) rapportent vite ; les questions de code (Q6, Q8–Q9, Q11–Q13, Q19–Q21, Q33–Q34) demandent de la rigueur mais pas de réflexion longue. **Questions abordables à ne pas laisser passer** : Q1–Q5 (mise en équation), Q16–Q18 (Gauss), Q24–Q27 (trajectoire, application numérique $y_s$), Q30–Q31 (interpolation, Euler). Ne pas bloquer sur une figure illisible : la méthode suffit.

**Limite de la source** : extraction texte sans OCR — les figures 1 à 9 sont des images sans texte et les énoncés de Q28–Q29 (page de la figure 8) sont absents. Pour ces questions, la section existe, signale l'absence et ne donne que ce qui est déductible du texte environnant ; aucune valeur non lisible n'est inventée.

## Partie I — Équation de Poisson

Cette partie construit pas à pas un solveur de l'équation de Poisson sur un carré : mise en équation (I.1), adimensionnement (I.2), discrétisation (I.3), résolution itérative en numpy (I.4–I.5), puis calcul du champ (I.6). **Rappels de cours** : Maxwell-Gauss $\vec{\nabla}\cdot\vec{E} = \rho/\varepsilon_0$ et $\vec{E} = -\vec{\nabla}V$ ; laplacien en coordonnées cartésiennes $\Delta V = \partial^2 V/\partial x^2 + \partial^2 V/\partial y^2$ ; développement limité $f(x+h) = f(x) + h f'(x) + \frac{h^2}{2}f''(x) + O(h^3)$ ; en numpy, `np.zeros((n, m))`, `np.copy(a)` pour une copie indépendante, `a.shape` pour les dimensions, `a[i,j]` pour l'accès, tableaux booléens avec `np.zeros((n, m), bool)`.

**I.1 — Établissement de l'équation.**

### Q1
> [!INDICATION]
> Deux relations de cours à combiner : la forme locale de Maxwell-Gauss et la définition du potentiel électrostatique.

> [!INDICATION]
> Exprimer la divergence de $\vec{E}$ en fonction de $V$, puis conclure. Préciser l'unité de chaque grandeur en la déduisant des unités SI de base.

#### Solution
Équation de Maxwell-Gauss :

$$\vec{\nabla}\cdot\vec{E} = \frac{\rho}{\varepsilon_0}$$

Relation champ-potentiel :

$$\vec{E} = -\vec{\nabla}V$$

En combinant :

$$\vec{\nabla}\cdot\vec{E} = -\Delta V = \frac{\rho}{\varepsilon_0}$$

soit l'équation de Poisson :

$$\boxed{\Delta V + \frac{\rho}{\varepsilon_0} = 0}$$

- $\rho$ : densité volumique de charge, unité $\mathrm{C\cdot m^{-3}}$ ;
- $\varepsilon_0$ : permittivité diélectrique du vide, unité $\mathrm{F\cdot m^{-1}}$ (farad par mètre).

> [!METHODE]
> En électrostatique, le réflexe est toujours : Maxwell-Gauss + $\vec{E} = -\vec{\nabla}V$ → Poisson (ou Laplace si $\rho = 0$).

### Q2
> [!INDICATION]
> Chercher des phénomènes stationnaires gouvernés par un laplacien égal à un terme source : bilan local + loi de transport (Fourier, Fick, Newton gravitationnel).

#### Solution
Toute équation de la forme $\Delta u + s = 0$ est analogue. Hors électrostatique :

- **conduction thermique stationnaire** : $\Delta T + q_v/\lambda = 0$ ($q_v$ : puissance thermique volumique en $\mathrm{W\cdot m^{-3}}$, $\lambda$ : conductivité thermique en $\mathrm{W\cdot m^{-1}\cdot K^{-1}}$) ;
- **diffusion de particules stationnaire** : $\Delta n + s/D = 0$ ($n$ : concentration, $D$ : coefficient de diffusion) ;
- **gravitation** : $\Delta\Phi = 4\pi G\rho_m$ ;
- une **membrane élastique** chargée, ou un écoulement potentiel avec sources.

> [!PIEGE]
> Ne pas confondre avec l'équation de la chaleur *instationnaire* $\partial T/\partial t = D\,\Delta T$ : ici on reste en régime stationnaire, comme Poisson.

**I.2 — Équation adimensionnée pour un problème plan.**

### Q3
> [!INDICATION]
> Appliquer la règle de dérivation en chaîne à $\partial/\partial x$ avec $X = x/L$.

> [!INDICATION]
> Substituer dans l'équation de Poisson de Q1 et regrouper : identifier le terme qui joue le rôle de $\tilde{\rho}(X, Y)$.

#### Solution
Avec $X = x/L$ et $Y = y/L$ : $\partial/\partial x = L^{-1}\partial/\partial X$, donc

$$\Delta V = \frac{1}{L^2}\left(\frac{\partial^2 V}{\partial X^2} + \frac{\partial^2 V}{\partial Y^2}\right)$$

L'équation de Poisson devient :

$$\frac{\partial^2 V}{\partial X^2} + \frac{\partial^2 V}{\partial Y^2} + \frac{L^2}{\varepsilon_0}\,\rho(LX, LY) = 0$$

avec

$$\boxed{\tilde{\rho}(X, Y) = \frac{L^2}{\varepsilon_0}\,\rho(LX, LY)}$$

$\tilde{\rho}$ est homogène à un potentiel (en volts) : c'est le terme source adimensionné.

**I.3 — Discrétisation.**

### Q4
> [!INDICATION]
> Écrire le développement limité à l'ordre 2 de $V(X_i \pm h, Y_j)$ et de $V(X_i, Y_j \pm h)$ ; sommer les quatre expressions.

> [!INDICATION]
> Les termes en $h$ (dérivées premières) disparaissent par sommation des signes $+$ et $-$. Quel est l'ordre du reste ?

#### Solution
Développements limités à l'ordre 2 autour de $(X_i, Y_j)$ :

$$V(X_i \pm h, Y_j) = V(X_i, Y_j) \pm h\frac{\partial V}{\partial X} + \frac{h^2}{2}\frac{\partial^2 V}{\partial X^2} + O(h^3)$$

$$V(X_i, Y_j \pm h) = V(X_i, Y_j) \pm h\frac{\partial V}{\partial Y} + \frac{h^2}{2}\frac{\partial^2 V}{\partial Y^2} + O(h^3)$$

En sommant les quatre voisins, les dérivées premières s'éliminent et les restes $O(h^4)$ se cumulent :

$$V(X_i+h, Y_j) + V(X_i-h, Y_j) + V(X_i, Y_j+h) + V(X_i, Y_j-h) = 4V(X_i, Y_j) + h^2\left(\frac{\partial^2 V}{\partial X^2} + \frac{\partial^2 V}{\partial Y^2}\right) + O(h^4)$$

d'où le schéma à 5 points :

$$\boxed{\frac{\partial^2 V}{\partial X^2} + \frac{\partial^2 V}{\partial Y^2} = \frac{V(X_i+h, Y_j) + V(X_i-h, Y_j) + V(X_i, Y_j+h) + V(X_i, Y_j-h) - 4V(X_i, Y_j)}{h^2} + O(h^2)}$$

> [!METHODE]
> Le laplacien 2D discret sur une grille régulière est toujours le « stencil » à 5 points : (somme des 4 voisins − 4 fois le centre) / h².

### Q5
> [!INDICATION]
> Reporter le stencil de Q4 dans l'équation adimensionnée de Q3, puis multiplier toute l'équation par $h^2$.

> [!INDICATION]
> Exprimer $\rho''(i, j)$ en fonction de $\rho$, $L$, $\varepsilon_0$ et $h$ ; utiliser $x_i = L X_i = L i h$.

#### Solution
En reportant Q4 dans Q3 et en multipliant par $h^2$ :

$$\boxed{V(i+1, j) + V(i-1, j) + V(i, j+1) + V(i, j-1) - 4V(i, j) + \rho''(i, j) = 0}$$

avec

$$\boxed{\rho''(i, j) = h^2\,\tilde{\rho}(X_i, Y_j) = \frac{h^2 L^2}{\varepsilon_0}\,\rho(x_i, y_j) = \frac{L^2}{N^2\varepsilon_0}\,\rho(x_i, y_j)}$$

Le terme stocké dans `rhos` est donc $\rho'' = h^2\tilde{\rho}$, homogène à un potentiel ; avec le pas physique $h_{\text{phys}} = L/N$, on a $\rho'' = h_{\text{phys}}^2\rho/\varepsilon_0$.

**I.4 — Résolution (méthode de Jacobi).**

### Q6
> [!INDICATION]
> Traduire directement l'équation (3) en Python : un test sur `frontiere[i, j]`, puis la moyenne des 4 voisins plus `rhos[i, j]`, divisée par 4.

#### Solution
```python
def nouveau_potentiel(V, rhos, frontiere, i, j):
    if frontiere[i, j]:
        return V[i, j]
    return 0.25 * (V[i+1, j] + V[i-1, j] + V[i, j+1] + V[i, j-1] + rhos[i, j])
```

### Q7
> [!INDICATION]
> Relire l'équation (3) : de quelles itérations (k ou k+1) chaque valeur du membre de droite provient-elle ?

> [!INDICATION]
> Si l'on écrivait le résultat directement dans V[i, j] pendant le balayage, quelles valeurs auraient déjà changé quand on arrive en (i, j) ?

#### Solution
L'équation (3) calcule $V^{k+1}(i, j)$ **uniquement** à partir de valeurs de l'itération $k$. Si l'on modifiait `V` en place pendant le balayage (indices croissants), alors en arrivant au point $(i, j)$, les valeurs `V[i-1, j]` et `V[i, j-1]` auraient déjà été remplacées par des valeurs $k+1$ : on ne calculerait plus l'itération de Jacobi, mais celle de Gauss-Seidel. Pour rester fidèle à (3), il faut écrire les nouvelles valeurs dans une **copie** `V_new = np.copy(V)` lue depuis `V` intact, puis recopier `V_new` dans `V` en fin d'itération.

> [!PIEGE]
> `V_new = V` ne copie pas en numpy (c'est un alias) : c'est `np.copy(V)` (ou `V.copy()`) qu'il faut utiliser — l'aide-mémoire le rappelle.

### Q8
> [!INDICATION]
> Une seule itération = balayage de tous les nœuds intérieurs (i, j de 1 à N−1), calcul dans la copie, erreur quadratique accumulée, recopie finale. Récupérer N avec `V.shape[0]`.

> [!INDICATION]
> L'erreur de l'équation (4) est une moyenne quadratique divisée par N² : sommer les carrés, puis `math.sqrt(e2)/N**2` à la fin.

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

Les points de frontière sont inchangés (contribution nulle dans la somme de (4)), donc ne sommer que sur $P \setminus F$ est équivalent.

### Q9
> [!INDICATION]
> Une boucle `while` sur l'erreur retournée par la fonction passée en premier argument ; initialiser l'erreur à une valeur > eps pour entrer dans la boucle.

#### Solution
```python
def poisson(f_iter, V, rhos, frontiere, eps):
    e = 2.0 * eps               # valeur arbitraire > eps pour entrer dans la boucle
    while e > eps:
        e = f_iter(V, rhos, frontiere)
```

`f_iter` modifie `V` en place et retourne $e_k$ ; la boucle s'arrête dès que $e_k \le \varepsilon$. C'est le patron « fonction passée en paramètre », qui permet de brancher indifféremment `itere_J`, `itere_GS` ou `itere_SOR`.

**I.5 — Améliorations (Gauss-Seidel, SOR).**

### Q10
> [!INDICATION]
> Dans l'équation (5), d'où viennent les termes V^{k+1}(i−1, j) et V^{k+1}(i, j−1) lors d'un balayage à i et j croissants ?

> [!INDICATION]
> Faut-il alors écrire le résultat ailleurs que dans V[i, j] ? Et que lit `nouveau_potentiel` en V[i-1, j] pendant un balayage en place ?

#### Solution
Lors d'un balayage à $i$ et $j$ croissants, les points $(i-1, j)$ et $(i, j-1)$ ont **déjà été mis à jour** dans l'itération courante : écrire en place dans `V[i, j]` fournit exactement les $V^{k+1}(i-1, j)$ et $V^{k+1}(i, j-1)$ requis par l'équation (5). **Aucune copie n'est nécessaire** — c'est précisément la différence avec Jacobi. La fonction `nouveau_potentiel` **n'est pas à modifier** : pendant un balayage en place, ses lectures de `V[i-1, j]` et `V[i, j-1]` renvoient déjà les nouvelles valeurs ; seule la boucle d'itération change (Q11).

> [!METHODE]
> Jacobi = calculer dans une copie (tout vient de k) ; Gauss-Seidel = calculer en place (les voisins déjà balayés sont à k+1). Même formule, gestion mémoire différente.

### Q11
> [!INDICATION]
> Même boucle que itere_J, mais on écrit directement dans V[i, j] et l'on mémorise l'ancienne valeur pour l'erreur.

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
> [!INDICATION]
> Traduire l'équation (6) : combinaison linéaire de la valeur courante V[i, j] et de la valeur de Gauss-Seidel (moyenne des 4 voisins + rhos, /4).

#### Solution
```python
def nouveau_potentiel_SOR(V, rhos, frontiere, i, j, omega):
    if frontiere[i, j]:
        return V[i, j]
    gs = 0.25 * (V[i+1, j] + V[i-1, j] + V[i, j+1] + V[i, j-1] + rhos[i, j])
    return (1.0 - omega) * V[i, j] + omega * gs
```

### Q13
> [!INDICATION]
> « Optimale » signifie ici ω = ωopt de l'équation (7) : le calculer à partir de N = V.shape[0] − 1 (avec math.pi).

> [!INDICATION]
> Balayage en place comme itere_GS, en appelant nouveau_potentiel_SOR avec cet omega.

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

La résolution se fait alors par `poisson(itere_SOR, V, rhos, frontiere, eps)`.

### Q14
> [!INDICATION]
> Compter : combien de nœuds par itération ? Combien d'itérations avec ω = ωopt (résultat admis : O(N) pour ε fixé) ? Multiplier.

> [!INDICATION]
> Pour N = 1000 : loi d'échelle T ∝ N³, donc T(1000)/T(100) = 10³ ; la figure 2 valide la complexité si sa pente en log-log vaut 3.

#### Solution
Avec $\omega = \omega_{\mathrm{opt}}$, le nombre d'itérations pour un seuil $\varepsilon$ fixé est $O(N)$ (admis). Une itération balaie $O(N^2)$ nœuds à coût $O(1)$ : $O(N^2)$ par itération. Total :

$$\boxed{O(N)\times O(N^2) = O(N^3)}$$

La figure 2 (image, valeurs non lisibles en texte) est en accord avec la complexité attendue si $T$ y croît en $N^3$ (pente 3 en log-log). Pour $N = 1000$, par la loi d'échelle cubique :

$$\boxed{T(1000) \approx T_0\left(\frac{1000}{N_0}\right)^3}$$

$$\boxed{T(1000) \approx 10^3\,T(100)}$$

Commentaire : multiplier N par 10 multiplie la durée par ~1000 ; c'est pourquoi la Partie II utilise N = 100.

> [!PIEGE]
> Ne pas confondre complexité de l'appel complet (O(N³) avec SOR optimal) et nombre d'itérations (O(N)) : Jacobi/Gauss-Seidel, eux, demandent O(N²) itérations, soit O(N⁴) au total.

**I.6 — Détermination du champ électrique.**

### Q15
> [!INDICATION]
> Partir de E = −grad V. Quelles différences finies pour ∂V/∂x au nœud (i, j) ? Distinguer nœuds intérieurs (centrée) et bords (unilatérale).

#### Solution
`calc_ExEy(Ex, Ey, V, h)` balaie tous les nœuds $(i, j)$ du tableau $(N+1, N+1)$ avec le pas physique $h$ (en mètres dans la Partie II, pour des composantes en $\mathrm{V\cdot m^{-1}}$) :

- nœuds intérieurs ($1 \le i, j \le N-1$), différences centrées :

$$E_x[i, j] = -\frac{V[i+1, j] - V[i-1, j]}{2h}$$

$$E_y[i, j] = -\frac{V[i, j+1] - V[i, j-1]}{2h}$$

- bords, différences unilatérales, par exemple :

$$E_x[0, j] = -\frac{V[1, j] - V[0, j]}{h}, \qquad E_x[N, j] = -\frac{V[N, j] - V[N-1, j]}{h}$$

et de même pour $E_y$ en $j = 0$ et $j = N$ ; les coins sont traités composante par composante, avec les valeurs imposées de `V` aux nœuds de Dirichlet.

#### Compléments de cours — Partie I (Poisson et méthodes itératives)

**De l'EDP au schéma numérique.** L'équation de Poisson $\Delta V + \rho/\varepsilon_0 = 0$ sur un carré, munie de conditions de Dirichlet sur le bord, admet une solution unique. Sur un maillage de pas $h$, le laplacien est approché par le stencil à 5 points, avec une erreur de troncature en $O(h^2)$ : le schéma est d'ordre 2.

**Adimensionnement.** Poser $X = x/L$ fait apparaître le terme source $\tilde{\rho} = L^2\rho/\varepsilon_0$ (homogène à un potentiel) ; après discrétisation, le terme réellement stocké est $\rho'' = h^2\tilde{\rho} = (L/N)^2\rho/\varepsilon_0$, ce qui garantit l'homogénéité de l'équation (1).

**Méthodes itératives.** Jacobi : $V^{k+1}(i,j) = \frac{1}{4}(\text{4 voisins à } k + \rho'')$ — nécessite une copie du tableau. Gauss-Seidel : idem mais en balayant en place à $i, j$ croissants, les voisins « bas/gauche » étant déjà à $k+1$ — convergence un peu plus rapide, pas de copie. SOR : $V^{k+1} = (1-\omega)V^k + \omega\,V_{\text{GS}}^{k+1}$, converge pour $0 < \omega < 2$, optimale à $\omega_{\mathrm{opt}} = 2/(1+\pi/N)$ (d'où $O(N)$ itérations et $O(N^3)$ au total). Critère d'arrêt : $e_k = \sqrt{\frac{1}{N^2}\sum_{i,j}(V^{k+1}(i,j) - V^k(i,j))^2} \le \varepsilon$.

**Champ électrique.** $\vec{E} = -\vec{\nabla}V$ ; différences centrées à l'intérieur, unilatérales au bord. En Python, penser à `math.sqrt`, `V.shape[0]`, `np.copy`, et à ne sommer l'erreur que sur les nœuds non frontière (les autres contribuent 0).

## Partie II — Deux études de cas

**II.1 — Fil cylindrique chargé uniformément.** Cette étude de cas confronte le modèle théorique (symétries + théorème de Gauss) à la résolution numérique de la Partie I dans une enceinte carrée. **Rappels de cours** : théorème de Gauss $\iint \vec{E}\cdot d\vec{S} = Q_{\text{int}}/\varepsilon_0$ ; coordonnées cylindriques $(r, \theta, z)$ ; invariance par translation/rotation → champ radial $E(r)\vec{e_r}$ ; équipotentielles = cylindres coaxiaux.

**Étude théorique.**

### Q16
> [!INDICATION]
> Quelles sont les invariances de la distribution de charge (fil infini, ρ uniforme) ? Qu'interdisent-elles sur les composantes de E en coordonnées cylindriques ?

> [!INDICATION]
> Deux plans de symétrie passant par M interdisent E_θ et E_z. Que reste-t-il ? Quelles surfaces sont alors équipotentielles ?

#### Solution
Invariance par translation selon $z$ et par rotation autour de l'axe : pas de dépendance en $z$ ni en $\theta$. Les plans de symétrie passant par $M$ (contenant l'axe, ou perpendiculaire à l'axe) imposent $E_\theta = 0$ et $E_z = 0$. Il reste :

$$\boxed{\vec{E} = E(r)\,\vec{e_r}}$$

Les équipotentielles sont les surfaces $r = \text{const}$ : des **cylindres coaxiaux** au fil.

### Q17
> [!INDICATION]
> Choisir la surface de Gauss cylindrique coaxiale de rayon r et longueur L ; exprimer le flux (E est radial).

> [!INDICATION]
> Deux régimes : r ≤ R (charge intérieure ρπr²L) et r ≥ R (charge intérieure ρπR²L). Tracer E(r) : linéaire puis 1/r, continu en R.

#### Solution
Flux à travers le cylindre coaxial de rayon $r$, longueur $L$ : $\Phi = E(r)\,2\pi r L$.

- $r \le R$ : $Q_{\text{int}} = \rho\,\pi r^2 L$, donc

$$E(r) = \frac{\rho r}{2\varepsilon_0}$$

- $r \ge R$ : $Q_{\text{int}} = \rho\,\pi R^2 L$, donc

$$E(r) = \frac{\rho R^2}{2\varepsilon_0 r}$$

Soit, en tout point :

$$\vec{E}(r) = E(r)\,\vec{e_r}, \qquad E(r) =
\begin{cases}
\dfrac{\rho r}{2\varepsilon_0} & r \le R \\
\dfrac{\rho R^2}{2\varepsilon_0 r} & r \ge R
\end{cases}$$

Allure : $E(r)$ croît linéairement de 0 à $E_{\max} = \rho R/(2\varepsilon_0)$ en $r = R$, puis décroît en $1/r$ ; continue en $r = R$.

> [!METHODE]
> Dès qu'il y a symétrie cylindrique (ou sphérique), le théorème de Gauss sur la surface adaptée donne E en deux lignes — ne pas passer par le potentiel.

### Q18
> [!INDICATION]
> Le maximum de E(r) est atteint en r = R (fin du régime linéaire). Application numérique avec les données.

> [!INDICATION]
> Pour r = 2R, on est dans le régime 1/r : E(2R) = E_max/2.

#### Solution
$$\boxed{E_{\max} = \frac{\rho R}{2\varepsilon_0} = \frac{1{,}00\times10^{-5} \times 5{,}00\times10^{-2}}{2 \times 8{,}85\times10^{-12}} \approx 2{,}82\times10^{4}\ \mathrm{V\cdot m^{-1}}}$$

$$\boxed{E(2R) = \frac{E_{\max}}{2} \approx 1{,}41\times10^{4}\ \mathrm{V\cdot m^{-1}}}$$

**Étude numérique.**

### Q19
> [!INDICATION]
> « Intérieur ou sur le bord du cercle » se traduit par une inégalité sur la distance au centre, élevée au carré (évite la racine carrée).

#### Solution
```python
def dans_cylindre(x, y, xc, yc, R):
    return (x - xc)**2 + (y - yc)**2 <= R**2
```

### Q20
> [!INDICATION]
> Les nœuds sont (ih, jh), h = L/N. D'après Q5, que faut-il stocker dans rhos à l'intérieur du fil ? (penser au facteur h² et à ε0)

> [!INDICATION]
> Le fil est centré en (L/2, L/2) : utiliser dans_cylindre(i*h, j*h, L/2, L/2, R). Hors du fil, laisser le 0 initial.

#### Solution
```python
def initialise_rhos_cylindre(tab_rhos):
    N = tab_rhos.shape[0] - 1
    for i in range(N + 1):
        for j in range(N + 1):
            if dans_cylindre(i*h, j*h, L/2, L/2, R):
                tab_rhos[i, j] = h**2 * rho / eps0
```

Valeur stockée : $h^2\rho/\varepsilon_0 \approx (2{,}00\times10^{-3})^2\times10^{-5}/8{,}85\times10^{-12} \approx 4{,}52$ V. Le fil est représenté par sa **charge**, pas par un potentiel imposé.

### Q21
> [!INDICATION]
> Quels points de F ont un potentiel fixé dans ce problème ? (Indice : l'enceinte est portée au potentiel nul ; le fil n'est pas une électrode.)

#### Solution
Seul le bord carré de l'enceinte :

```python
def initialise_frontiere_cylindre(tab_f):
    N = tab_f.shape[0] - 1
    for i in range(N + 1):
        for j in range(N + 1):
            if i == 0 or i == N or j == 0 or j == N:
                tab_f[i, j] = True
```

> [!PIEGE]
> Ne pas mettre le bord du cylindre dans la frontière : le fil chargé n'est pas à potentiel fixé, sinon le terme source rhos serait contradictoire avec une condition de Dirichlet.

### Q22
> [!INDICATION]
> Comparer chaque courbe de la figure 4 au profil théorique de Q17 : forme des équipotentielles (cylindres près de l'axe, déformées près des parois carrées), V(x) maximal au centre et nul au bord, E_x(x) nul sur l'axe.

> [!INDICATION]
> Interpréter la valeur donnée E_x[50,50] = −2,33×10⁻³ : la comparer à E_max ≈ 2,8×10⁴ V/m (nœud [50,50] = centre du fil, où E = 0 par symétrie).

#### Solution
- **équipotentielles** : cercles concentriques autour du fil près de l'axe (symétrie cylindrique retrouvée), devenant « carrées » près des parois où $V = 0$ est imposé ;
- **$V(x)$ selon $y = L/2$** : maximal au centre, nul sur les parois ; parabole en $r$ à l'intérieur du fil ($V \propto R^2 - r^2$), décroissance logarithmique à l'extérieur, comme en théorie ;
- **$E_x(x)$** : nul sur l'axe, impaire par rapport au centre, linéaire à l'intérieur du fil puis en $1/x$, avec un maximum en $r = R$ égal à $E_{\max} \approx 2{,}82\times10^4\ \mathrm{V\cdot m^{-1}}$.

La valeur calculée $E_{x,\mathrm{cyl}}[50, 50] = -2{,}33\times10^{-3}\ \mathrm{V\cdot m^{-1}}$ est négligeable devant $E_{\max} \approx 2{,}8\times10^4\ \mathrm{V\cdot m^{-1}}$ (écart relatif $\sim 10^{-7}$) : cohérent avec $E(0) = 0$ sur l'axe, le résidu venant du seuil $\varepsilon = 10^{-5}$. Accord théorie/numérique excellent près du fil ; écarts seulement près des parois (enceinte carrée finie au lieu de l'espace infini).

### Q23
> [!INDICATION]
> Méthode de lecture des courbes de la figure 5 : si V est constant et E nul à l'intérieur du cylindre, quelle répartition de charge cela caractérise-t-il ?

> [!INDICATION]
> Champ d'un cylindre infini chargé en surface, seul dans l'espace : théorème de Gauss, E = 0 dedans, E = λ/(2πε0r) dehors. La compatibilité avec la figure 5 passe par E_max = λ/(2πε0R).

#### Solution
Lecture de la figure 5 (image non lisible en texte) : potentiel constant et champ nul à l'intérieur du cylindre → **charge répartie en surface** (densité surfacique $\sigma$). Conservation de la charge linéique :

$$\lambda = \rho\,\pi R^2 = 2\pi R\,\sigma$$

$$\boxed{\sigma = \frac{\rho R}{2}}$$

Champ du cylindre infini seul dans l'espace :

$$\vec{E} = \vec{0} \quad (r < R)$$

$$\boxed{\vec{E} = \frac{\lambda}{2\pi\varepsilon_0 r}\,\vec{e_r} = \frac{\rho R^2}{2\varepsilon_0 r}\,\vec{e_r} \quad (r > R)}$$

Maximum en $r = R$ :

$$\boxed{E_{\max} = \frac{\lambda}{2\pi\varepsilon_0 R} = \frac{\rho R}{2\varepsilon_0} \approx 2{,}82\times10^{4}\ \mathrm{V\cdot m^{-1}}}$$

Remarque robuste : pour toute répartition cylindrique contenue dans $r \le R$, le champ extérieur ne dépend que de $\lambda$, donc $E_{\max} = \lambda/(2\pi\varepsilon_0 R) = 2{,}82\times10^4\ \mathrm{V\cdot m^{-1}}$, ce qui établit la compatibilité avec le maximum de la figure 5 sans avoir à lire l'image.

**II.2 — Mouvement d'un électron dans un tube d'oscilloscope.** Cette étude confronte un modèle analytique simple (champ uniforme entre plaques, nul ailleurs) à une simulation numérique complète. **Rappels de cours** : conservation de l'énergie $\frac{1}{2}mv_0^2 = eV_0$ pour une charge $-e$ accélérée par une tension $V_0$ ; condensateur plan : $E = U/d$ entre les plaques ; principe fondamental de la dynamique $m\vec{a} = -e\vec{E}$ ; trajectoire parabolique d'un projectile (ici le « projectile » est l'électron, champ « vertical ») ; méthode d'Euler explicite $y_{n+1} = y_n + f(t_n, y_n)\,\delta t$.

**Étude physique.**

### Q24
> [!INDICATION]
> Bilan d'énergie entre la cathode (V = 0, v = 0) et l'entrée de la zone de déviation : le travail de la force électrique vaut eV0.

> [!INDICATION]
> Application numérique, puis comparer v0 à c pour justifier le cadre classique.

#### Solution
$$\frac{1}{2}m v_0^2 = eV_0$$

$$\boxed{v_0 = \sqrt{\frac{2eV_0}{m}} = \sqrt{\frac{2 \times 1{,}60\times10^{-19} \times 950}{9{,}11\times10^{-31}}} \approx 1{,}83\times10^{7}\ \mathrm{m\cdot s^{-1}}}$$

Commentaire : $v_0 \approx 0{,}061\,c$, correction relativiste $\sim v_0^2/(2c^2) \approx 0{,}2\,\%$ : le cadre classique est justifié.

### Q25
> [!INDICATION]
> Condensateur plan sans effets de bord : le potentiel varie linéairement de −Vp à +Vp sur la distance d. Le champ est −grad V.

> [!INDICATION]
> Attention : les plaques sont à ±Vp, donc la différence de potentiel vaut 2Vp, pas Vp. Application numérique.

#### Solution
Entre les plaques, $V(y)$ est affine de $-V_p$ à $+V_p$ sur $d$, donc :

$$\boxed{\vec{E} = -\frac{2V_p}{d}\,\vec{e_y}}$$

$$E = \frac{2V_p}{d} = \frac{2 \times 180}{2{,}00\times10^{-2}} = 1{,}80\times10^{4}\ \mathrm{V\cdot m^{-1}}$$

Le champ est uniforme pour $|x| \le \ell/2$ et nul pour $|x| > \ell/2$.

> [!PIEGE]
> Erreur classique : écrire E = Vp/d au lieu de 2Vp/d (les plaques sont à ±Vp). Le champ pointe de la plaque + vers la plaque −.

### Q26
> [!INDICATION]
> PFD sur l'électron (charge −e) : m a = −eE = +2eVp/d ey. Intégrer deux fois avec les conditions d'entrée (x = −ℓ/2, y = 0, v = v0 ex).

> [!INDICATION]
> Éliminer t entre x(t) et y(t) ; le résultat est une parabole. On peut simplifier avec e/(mv0²) = 1/(2V0).

#### Solution
$$m\ddot{x} = 0$$

$$m\ddot{y} = \frac{2eV_p}{d}$$

Avec $x(t) = -\ell/2 + v_0 t$ et $y(t) = \dfrac{eV_p}{md}t^2$ :

$$\boxed{y(x) = \frac{eV_p}{mdv_0^2}\left(x + \frac{\ell}{2}\right)^2 \quad (|x| \le \ell/2)}$$

soit aussi $y = \dfrac{V_p}{2V_0 d}\left(x + \dfrac{\ell}{2}\right)^2$. Trajectoire parabolique.

### Q27
> [!INDICATION]
> À la sortie (x = ℓ/2), calculer y1 et la pente vy1/v0. Montrer que la tangente passe par O (vérifier y1 = (ℓ/2)·pente).

> [!INDICATION]
> Pour x > ℓ/2, mouvement rectiligne uniforme : y = pente × x. L'écran est en x = D. Simplifier avec ½mv0² = eV0.

#### Solution
En $x = \ell/2$ : $y_1 = \dfrac{eV_p\ell^2}{mdv_0^2}$ et $v_{y1} = \dfrac{eV_p\ell}{mdv_0}$, donc la pente vaut $\tan\theta = \dfrac{2eV_p\ell}{mdv_0^2}$. Comme $y_1 = \dfrac{\ell}{2}\tan\theta$, la tangente en sortie passe par $O$ :

$$\boxed{y = \frac{2eV_p\ell}{mdv_0^2}\,x \quad (x > \ell/2)}$$

Au niveau de l'écran ($x = D$) :

$$y_s = \frac{2eV_p\ell D}{mdv_0^2}$$

et avec $\dfrac{1}{2}mv_0^2 = eV_0$ :

$$\boxed{y_s = \frac{V_p\,\ell\,D}{V_0\,d} = \frac{180 \times 0{,}040 \times 0{,}070}{950 \times 0{,}020} \approx 2{,}65\times10^{-2}\ \mathrm{m} \approx 2{,}65\ \mathrm{cm}}$$

> [!METHODE]
> Projectile dans un champ uniforme : la tangente à la sortie de la zone de champ passe par le *centre* de la zone (ici O), ce qui donne directement y_s = D·tanθ.

**Étude numérique.**

### Q28
> [!INDICATION]
> Énoncé absent de l'extraction texte (page de la figure 8). Relire le paragraphe introductif : première étape = résolution de Poisson dans l'enceinte par Gauss-Seidel adaptative.

#### Solution
**Énoncé absent de l'extraction texte.** D'après le texte environnant, cette question mettait en place la première étape (Poisson dans l'enceinte) : tableaux `rhos` nuls (vide), `frontiere` vraie sur le bord de l'enceinte et sur les nœuds des deux plaques portées à $\pm V_p$ (Dirichlet), puis `poisson(itere_SOR, V, rhos, frontiere, eps)` et `calc_ExEy(Ex, Ey, V, h)`. Aucun résultat chiffré propre à cette question n'est inventé.

### Q29
> [!INDICATION]
> Énoncé absent de l'extraction texte. Relire la géométrie de la figure 8 décrite en texte : enceinte de côté L = 10,0 cm, centre du condensateur à 3,0 cm du bord gauche.

#### Solution
**Énoncé absent de l'extraction texte.** Cette question concernait toute vraisemblance l'initialisation de la géométrie de la figure 8 (plaques de longueur $\ell = 4{,}00$ cm centrées en $(3{,}0\ \mathrm{cm}, L/2)$, séparées de $d = 2{,}00$ cm, à $\pm V_p$) et la définition des fonctions d'initialisation associées, avant le calcul du potentiel et du champ. Voir Q32–Q34 pour l'exploitation de ces résultats.

### Q30
> [!INDICATION]
> Écrire le DL à l'ordre 1 de E_x(x, y) autour du nœud (ih, jh) : E_x(x,y) ≈ E_x[i,j] + ∂xE_x·rx + ∂yE_x·ry, avec les dérivées approchées par différences décentrées /h.

> [!INDICATION]
> Même démarche pour E_y. Conclure : tout point de P appartient à une cellule (i, j) avec i = ⌊x/h⌋, j = ⌊y/h⌋, donc le champ est interpolable partout.

#### Solution
Avec $x = ih + r_x$, $y = jh + r_y$ :

$$E_x(x, y) \approx E_x[i, j] + \frac{\partial E_x}{\partial x}r_x + \frac{\partial E_x}{\partial y}r_y$$

$$\frac{\partial E_x}{\partial x} \approx \frac{E_x[i+1, j] - E_x[i, j]}{h}$$

$$\frac{\partial E_x}{\partial y} \approx \frac{E_x[i, j+1] - E_x[i, j]}{h}$$

d'où

$$\boxed{E_x(x, y) \approx E_x[i, j] + \frac{(E_x[i+1, j] - E_x[i, j])\,r_x + (E_x[i, j+1] - E_x[i, j])\,r_y}{h}}$$

et de même

$$\boxed{E_y(x, y) \approx E_y[i, j] + \frac{(E_y[i+1, j] - E_y[i, j])\,r_x + (E_y[i, j+1] - E_y[i, j])\,r_y}{h}}$$

Tout point de $P$ tombant dans une cellule, `val_Ex` et `val_Ey` rendent le champ calculable en tout point.

> [!PIEGE]
> La formule de l'énoncé est un DL à l'ordre 1 (interpolation linéaire des gradients), pas une interpolation bilinéaire complète (qui ferait intervenir le coin [i+1, j+1]). C'est elle qu'il faut démontrer.

### Q31
> [!INDICATION]
> PFD : m dv/dt = −eE(x, y). La méthode d'Euler explicite au pas δt remplace les dérivées par des taux d'accroissement : δx = vx δt, δvx = ax δt, etc.

> [!INDICATION]
> Le champ est évalué à la position courante (schéma explicite). Attention au signe : la charge de l'électron est −e.

#### Solution
$$m\frac{d\vec{v}}{dt} = -e\,\vec{E}(x, y)$$

soit $m\,dv_x/dt = -e\,E_x$ et $m\,dv_y/dt = -e\,E_y$. Euler explicite :

$$\delta x = v_x\,\delta t$$

$$\delta y = v_y\,\delta t$$

$$\boxed{\delta v_x = -\frac{e}{m}\,E_x(x, y)\,\delta t}$$

$$\boxed{\delta v_y = -\frac{e}{m}\,E_y(x, y)\,\delta t}$$

(Le facteur $e$, perdu dans l'extraction, est rétabli : force $= -e\vec{E}$.)

### Q32
> [!INDICATION]
> Nouveau repère : origine au coin inférieur gauche de l'enceinte. Centre du condensateur à (3,0 cm, L/2) ; l'électron entre à x = 3,0 − ℓ/2 cm, y = L/2.

> [!INDICATION]
> δt : l'électron traverse l'enceinte (10 cm) à la vitesse ≈ v0 en T ≈ L/v0 ; répartir T sur 200 points.

#### Solution
Conditions initiales :

$$\boxed{x(0) = 1{,}0\times10^{-2}\ \mathrm{m}}$$

$$\boxed{y(0) = 5{,}0\times10^{-2}\ \mathrm{m}}$$

$$\boxed{v_x(0) = v_0 \approx 1{,}83\times10^{7}\ \mathrm{m\cdot s^{-1}}}$$

$$\boxed{v_y(0) = 0}$$

Durée de traversée $T \approx L/v_0 \approx 0{,}10/1{,}83\times10^7 \approx 5{,}5\times10^{-9}$ s, d'où pour 200 points :

$$\boxed{\delta t = \frac{T}{200} \approx \frac{L}{200\,v_0} \approx 2{,}7\times10^{-11}\ \mathrm{s}}$$

### Q33
> [!INDICATION]
> v0 par la formule de Q24 (math.sqrt(2*e*V0/m)) ; dt = L/(Npts*v0) ; conditions initiales de Q32 pour lx[0], ly[0], lvx[0], lvy[0].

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
> [!INDICATION]
> Boucle for sur k de 0 à Npts−2 : évaluer le champ à la position courante avec val_Ex/val_Ey, puis appliquer les 4 relations d'Euler de Q31.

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

**Comparaison théorie/simulation.**

### Q35
> [!INDICATION]
> Sur le croquis : plaques horizontales centrées en (3 cm, 5 cm) ; lignes de champ verticales entre les plaques, qui se referment en boucles à l'extérieur (effets de bord).

> [!INDICATION]
> Deux trajectoires : laquelle correspond au modèle à champ nul hors des plaques (Q26–Q27, déviation 2,65 cm) ? Laquelle à la simulation, qui voit le champ de fuite ?

> [!INDICATION]
> Réponse chiffrée : ys_théo = 2,65 cm ; ys_num lu sur la figure 9. Ordre de grandeur de l'écart : le champ de fuite s'étend sur ~d au-delà des plaques, donc ℓ_eff ≈ ℓ + d.

#### Solution
Croquis attendu (figure 9, image non lisible en texte) : enceinte carrée, deux plaques horizontales à $\pm V_p$ centrées en $(3{,}0\ \mathrm{cm}, 5{,}0\ \mathrm{cm})$ ; équipotentielles ; **lignes de champ** verticales entre les plaques (de $+V_p$ vers $-V_p$) et bouclées à l'extérieur des plaques ; deux trajectoires issues de $(1{,}0\ \mathrm{cm}, 5{,}0\ \mathrm{cm})$.

- **Identification** : trajectoire **1 = théorique** (Q26–Q27 : parabole entre les plaques puis droite, $y_s = 2{,}65$ cm) ; trajectoire **2 = simulée** (Euler, avec effets de bord). Justification : le modèle théorique annule le champ hors des plaques, donc sous-estime la déviation ; la simulation voit le champ de fuite dès l'approche des plaques.
- **Trajectoire 1 plus courte** : dans le modèle théorique, l'électron n'est accéléré que sur $\ell$ ; dans la simulation, le champ de fuite dévie l'électron sur une longueur effective supérieure, d'où un trajet plus long et plus dévié pour la trajectoire 2.
- **Faut-il se contenter de la théorie ?** Non. $y_s^{\text{théo}} = 2{,}65$ cm ; $y_s^{\text{num}}$ se lit sur la figure 9 (image non lisible ici). Ordre de grandeur : champ de fuite s'étendant sur $\sim d$ au-delà des plaques, $\ell_{\text{eff}} \approx \ell + d = 6{,}0$ cm, d'où $y_s^{\text{num}} \approx 2{,}65 \times \frac{6}{4} \approx 4{,}0$ cm, soit un écart relatif d'environ $50\,\%$ : l'étude théorique seule sous-estime nettement la déviation.

#### Compléments de cours — Partie II (Gauss, électron, simulation)

**Symétries et théorème de Gauss.** Pour une distribution invariante par translation selon $z$ et rotation autour de $z$, le champ est radial : $\vec{E} = E(r)\vec{e_r}$. Le flux sortant d'un cylindre coaxial de rayon $r$ et longueur $L$ vaut $E(r)\,2\pi r L = Q_{\text{int}}/\varepsilon_0$. Pour un fil chargé en volume : $E = \rho r/(2\varepsilon_0)$ ($r \le R$), $E = \rho R^2/(2\varepsilon_0 r)$ ($r \ge R$). Pour une charge surfacique de charge linéique $\lambda$ : $E = 0$ dedans, $E = \lambda/(2\pi\varepsilon_0 r)$ dehors. Dans tous les cas, $E_{\max}$ en $r = R$ vaut $\lambda/(2\pi\varepsilon_0 R)$.

**Électron accéléré puis dévié.** Énergie : $\frac{1}{2}mv_0^2 = eV_0$. Condensateur à plaques $\pm V_p$ : $\vec{E} = -(2V_p/d)\vec{e_y}$ uniforme entre les plaques. PFD : $m\ddot{y} = 2eV_p/d$ pendant le temps de transit $\ell/v_0$ ; la trajectoire est parabolique entre les plaques, rectiligne ensuite, et la tangente en sortie passe par le centre du condensateur : $y_s = D\tan\theta = V_p\ell D/(V_0 d)$.

**Simulation numérique.** (1) Résoudre Poisson dans l'enceinte (SOR, $\omega_{\mathrm{opt}}$), avec Dirichlet sur le bord et sur les électrodes (plaques à $\pm V_p$) ; (2) calculer $\vec{E} = -\vec{\nabla}V$ aux nœuds ; (3) interpoler $\vec{E}$ en tout point par DL à l'ordre 1 dans la cellule courante ; (4) intégrer le mouvement par Euler explicite, $\delta x = v_x\delta t$, $\delta v_x = -(e/m)E_x\delta t$, etc. La comparaison théorie/simulation met en évidence les **effets de bord** (champ de fuite au-delà des plaques), invisibles dans le modèle à champ uniforme tronqué.

## Bilan

**Méthodes à retenir** :

- Mise en équation : Maxwell-Gauss + $\vec{E} = -\vec{\nabla}V$ → Poisson ; adimensionnement ($\tilde{\rho} = L^2\rho/\varepsilon_0$) ; stencil à 5 points (ordre 2) ; terme stocké `rhos` $= h^2\tilde{\rho}$ (Q1–Q5).
- Solveurs itératifs sur grille carrée : Jacobi (copie `np.copy` indispensable), Gauss-Seidel (balayage en place, même `nouveau_potentiel`), SOR $\omega_{\mathrm{opt}} = 2/(1+\pi/N)$, critère $e_k = \sqrt{\sum\Delta V^2}/N^2$, complexité $O(N^3)$ avec $\omega_{\mathrm{opt}}$ (Q6–Q14). Champ par différences finies de $-\vec{\nabla}V$, centrées à l'intérieur, unilatérales au bord (Q15).
- Électrostatique des hautes symétries : théorème de Gauss sur cylindre coaxial, $E_{\max} = \lambda/(2\pi\varepsilon_0 R)$ (Q16–Q18, Q23).
- Mécanique du point chargé : énergie ($v_0 = \sqrt{2eV_0/m}$), champ de condensateur ($2V_p/d$), trajectoire parabolique puis droite, $y_s = V_p\ell D/(V_0 d) \approx 2{,}65$ cm (Q24–Q27).
- Simulation : Poisson dans l'enceinte (Dirichlet sur bord + électrodes), interpolation du champ (DL ordre 1, Q30), Euler explicite (Q31–Q34) ; comparaison théorie/simulation et effets de bord (Q35).

**Pré-requis à revoir** : équations aux dérivées partielles et conditions aux limites, développements limités et différences finies, numpy (tableaux 2D, `np.copy`, `shape`, booléens), théorème de Gauss et symétries, énergie cinétique et trajectoire de projectile, méthode d'Euler.

**Questions classiques transposables à d'autres sujets** : Q4–Q5 (stencil à 5 points), Q7/Q10 (copie ou balayage en place), Q13–Q14 (SOR, $\omega_{\mathrm{opt}}$, complexité), Q17–Q18 (Gauss cylindrique), Q24–Q27 (électron dévié, $y_s$), Q30 (interpolation), Q31/Q34 (Euler explicite), Q35 (effets de bord, comparaison théorie/simulation).

**Limites** : figures 1 à 9 extraites en images non OCRisées (valeurs de la figure 2, courbes des figures 4, 5, 9 non lisibles) et énoncés de Q28–Q29 absents de l'extraction texte ; seules la méthode et les réponses déductibles du texte sont données, sans inventer de valeurs.
