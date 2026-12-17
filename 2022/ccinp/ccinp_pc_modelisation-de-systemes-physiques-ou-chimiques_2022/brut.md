# CCINP PC — Modélisation de systèmes physiques ou chimiques 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/488d6b962511fa2e9e8d4c4a53fdec4cdb2c5425#diff-fd19b4b3239a11715246278073a6fe53cd2c4daeb94b30ecea90701769ee8182) |

## Présentation du sujet

Épreuve mutualisée avec E3A-Polytech, épreuve spécifique filière PC (PC5MO), session 2022 : durée 4 heures, calculatrices autorisées, sujet de 16 pages composé de trois parties et d'une annexe présentant la bibliothèque `numpy`. Le sujet s'intitule « Étude d'une réaction à solide consommable » et porte sur le **modèle à cœur rétrécissant** appliqué à une réaction entre un fluide A et un solide B (exemples : UO₂ + HF, ZnS + O₂) : un front de réaction se déplace de la surface de la particule vers son centre à travers une couche de produit solide poreux.

- **Partie I (Q1–Q17)** : mise en équation du modèle — porosité du produit, loi de Fick, bilan de matière sur un volume élémentaire (équation de diffusion), conditions aux limites (couche limite externe et réaction au front), hypothèse de régime stationnaire pour le fluide, analogie électrique (résistances en série), temps caractéristiques et régimes limitants, taux de conversion.
- **Partie II (Q18–Q34)** : résolution numérique en Python par **différences finies avec schéma explicite** de l'équation de diffusion — discrétisation spatiale et temporelle, condition de stabilité, conditions aux limites discrétisées, complétion de codes, bilan de matière transitoire sur le solide pour suivre le front, stockage des résultats.
- **Partie III (Q35–Q37)** : comparaison des deux modèles (régime stationnaire analytique et résolution de l'EDP) — erreurs d'un code de tracé, temps total de consommation numérique, profils de concentration.

L'épreuve comporte **37 questions**. Les données numériques de la partie II sont : épaisseur totale de la plaque 2e = 2,0 mm, air synthétique ($x_{\mathrm{O_2}}$ = 0,21), P = 2,5 bars, T = 900 °C, $M_B$ = 97,5 g·mol⁻¹, $\rho_B$ = 4 130,0 kg·m⁻³, porosité ε = 0,5, $D_e$ = 1,25·10⁻⁶ m²·s⁻¹, $k_D=k_C$ = 100 m·s⁻¹, ν = 1, R = 8,314 J·mol⁻¹·K⁻¹.

## Partie I — Mise en équation du modèle à cœur rétrécissant

**I.1 — Étude de la diffusion du fluide dans la couche de produit poreux.** On modélise la particule par un parallélépipède d'épaisseur 2e réagissant par ses deux faces de surface S = L × l ; dans le repère de la figure 4, x = 0 est la face externe et x = e le plan médiateur.

### Q1
#### Solution
La masse volumique structurelle $\rho_s$ rapporte la masse au seul volume de matière (volume structurel), tandis que la masse volumique apparente $\rho_{\mathrm{app}}$ rapporte la même masse au volume total incluant les pores. Comme le volume total est supérieur au volume structurel, on a nécessairement :

$$\boxed{\rho_s > \rho_{\mathrm{app}}}$$

La porosité ε (fraction volumique de vide) est comprise entre 0 (solide plein, $\rho_{\mathrm{app}}=\rho_s$) et 1 (tout le volume est du vide, $\rho_{\mathrm{app}}\to 0$) :

$$\boxed{0 \leq \varepsilon \leq 1}$$

Comme $\rho_{\mathrm{app}}/\rho_s$ est le rapport du volume structurel au volume total, $\varepsilon=1-\rho_{\mathrm{app}}/\rho_s$. On obtient

$$\boxed{\varepsilon = 1 - \frac{1\,250}{2\,500} = 0{,}5}$$

### Q2
#### Solution
L'hypothèse L, l ≫ 2e rend négligeables les effets de bord : le système est **invariant par translation selon y et z**, le flux de matière est **unidirectionnel selon x** (normal aux deux faces) et le front de réaction reste **plan** ; il se déplace selon x, de chaque face vers l'intérieur de la particule.

Par symétrie par rapport au plan médiateur (x = e), les deux moitiés de la particule jouent des rôles identiques et le flux y est nul : on peut restreindre l'étude à l'intervalle **[0, e]**, avec une condition de symétrie en x = e.

**I.2 — Établissement de l'équation de la diffusion de A dans la couche de produit poreux B.**

### Q3
#### Solution
La loi de Fick $\vec{j}_N = -D\,\overrightarrow{\mathrm{grad}}\,n$ exprime que le **flux de diffusion est proportionnel et opposé au gradient de densité de particules** : la matière diffuse des zones de forte concentration vers les zones de faible concentration, ce qui tend à homogénéiser le milieu.

- $\vec{j}_N$ est la densité de flux de particules, en $\mathrm{m^{-2}\,s^{-1}}$.
- $n$ est le nombre de molécules par unité de volume de fluide, en $\mathrm{m^{-3}}$.
- $D$ est le coefficient de diffusion, en $\mathrm{m^2\,s^{-1}}$.
- $\overrightarrow{\mathrm{grad}}\,n$ est le gradient de $n$, en $\mathrm{m^{-4}}$.

Le flux élémentaire $\mathrm{d}\Phi = \vec{j}_N \cdot \mathrm{d}\vec{S}$ compte des molécules par seconde. Sa division par la constante d'Avogadro $N_A$ donne le flux molaire en $\mathrm{mol\,s^{-1}}$.

### Q4
#### Solution
Schéma du volume élémentaire de couche poreuse (section S, épaisseur dx, entre x et x + dx) :

```text
                 x                     x + dx
                 ┌─────────────────────┐
 Φ(x) ──────────►│ Pores      ε S dx   │──────────► Φ(x + dx)
                 ├─────────────────────┤
                 │ Solide  (1−ε) S dx  │
                 └─────────────────────┘               x →
```

En notant $j_N$ la densité de flux selon $+x$ rapportée à la section totale $S$, le flux entrant vaut $\Phi(x)=S\,j_N(x,t)$ et le flux sortant $\Phi(x+\mathrm{d}x)=S\,j_N(x+\mathrm{d}x,t)$.

### Q5
#### Solution
Bilan de matière (conservation du nombre de molécules de A) sur le volume élémentaire : ce qui entre en x moins ce qui sort en x + dx sert à accumuler A dans le volume **poreux** ε·S·dx (A ne diffuse que dans les pores) :

$$\Phi(x) - \Phi(x+\mathrm{d}x) = \varepsilon\,S\,\mathrm{d}x\,\frac{\partial n}{\partial t}$$

Après division par $S\,\mathrm{d}x$, on fait tendre $\mathrm{d}x$ vers zéro. La loi de Fick s'écrit $j_N=-D_e\,\partial n/\partial x$, avec $D_e$ constant qui tient compte de la section accessible dans les pores.

$$\varepsilon\,\frac{\partial n}{\partial t} = -\frac{\partial j_N}{\partial x} = D_e\,\frac{\partial^2 n}{\partial x^2}$$

C'est l'équation (1) ; avec la concentration molaire $C=n/N_A$, on obtient l'équation (2) :

$$\boxed{\varepsilon\,\frac{\partial C}{\partial t} = D_e\,\frac{\partial^2 C}{\partial x^2}}$$

### Q6
#### Solution
**Signe des flux.** L'axe $x$ est dirigé vers le cœur de la plaque (figure 4). Il manque un signe moins devant $D_e$ dans chacune des équations (3) et (4) du sujet. En effet, $C$ décroît vers le front et le flux diffusif est positif selon $+x$. Avec la loi de Fick, en accord avec la Q7 et les relations (12) et (13), on écrit

$$
\begin{aligned}
-D_e\left.\frac{\partial C}{\partial x}\right|_{0} &= k_D(C_e-C_s),\\
-D_e\left.\frac{\partial C}{\partial x}\right|_{x_f} &= k_C C_f.
\end{aligned}
$$

**Homogénéité de la condition (3)**

- membre de gauche : $[D_e]\times[\partial C/\partial x] = \mathrm{m^2\,s^{-1}} \times \mathrm{mol\,m^{-4}} = \mathrm{mol\,m^{-2}\,s^{-1}}$ ;
- membre de droite : $[k_D]\times[C] = \mathrm{m\,s^{-1}} \times \mathrm{mol\,m^{-3}} = \mathrm{mol\,m^{-2}\,s^{-1}}$.

Les deux membres sont bien des **densités de flux molaire** (mol·m⁻²·s⁻¹) : la condition est homogène. Il en est de même pour la condition (4) en $x=x_f$ avec $k_C C_f$.

**Origine des conditions.** Elles expriment la **continuité du flux de A** aux deux interfaces, par analogie avec la loi de Newton en thermique ($\vec{j}_{\mathrm{th}} = h\,(T_s - T_f)\,\vec{n}$) :

- En $x=0$, le transfert externe impose une densité de flux $k_D(C_e-C_s)$, égale à celle qui entre dans la couche poreuse.
- En $x=x_f$, la densité de flux diffusif égale la vitesse surfacique de consommation $k_C C_f$ pour une réaction du premier ordre en $C_f$.

**I.3 — Modèle simplifié : hypothèse du régime stationnaire pour la phase fluide.**

### Q7
#### Solution
En régime stationnaire, $\partial C/\partial t = 0$, donc l'équation (2) donne $\partial^2 C/\partial x^2 = 0$ : le profil de concentration est **affine** et $\partial C/\partial x$ est constant dans la couche poreuse. D'après la Q2, la densité de flux molaire est uniforme sur la section $S$. En intégrant la loi de Fick, on obtient

$$\boxed{F_A = \iint_S \frac{\vec{j}_N}{N_A}\cdot\mathrm{d}\vec S = -D_e\,S\,\frac{\partial C}{\partial x}}$$

Comme $\partial C/\partial x$ est indépendant de x, **$F_A$ est uniforme (constant) dans toute la couche de produit poreux** : il n'y a pas d'accumulation de A dans les pores.

### Q8
#### Solution
Pour $0<x\leq x_f$, le profil stationnaire est affine entre 0 et $x$, donc $\frac{\partial C}{\partial x} = \frac{C_x - C_s}{x}$. Avec l'expression de la Q7 :

$$F_A = -D_e\,S\,\frac{C_x - C_s}{x}$$

$$\boxed{F_A = \frac{D_e\,S}{x}\,(C_s - C_x)}$$

En $x=0$, le quotient se comprend par passage à la limite. À écart de concentration fixé, le flux est d'autant plus grand que la couche poreuse est mince.

### Q9
#### Solution
Dans la figure 5, le courant correspond à $F_A$ et les potentiels aux **concentrations molaires**. Pour $x=x_f$, on a $(U_A,U_B,U_C,U_D)=(C_e,C_s,C_f,0)$. Le coefficient $k$ des équations (6) et (8) désigne $k_C$. En isolant les chutes de concentration dans (6), on obtient

$$
\begin{aligned}
C_e-C_s &= F_A\underbrace{\frac{1}{k_D S}}_{R_{\mathrm{te}}},\\
C_s-C_f &= F_A\underbrace{\frac{x}{D_e S}}_{R_{\mathrm{ti}}},\\
C_f-0 &= F_A\underbrace{\frac{1}{k_C S}}_{R_{\mathrm{rc}}}.
\end{aligned}
$$

La somme donne $C_e=F_A(R_{\mathrm{te}}+R_{\mathrm{ti}}+R_{\mathrm{rc}})$, d'où

$$
\boxed{\begin{aligned}
F_A &= \frac{C_e}{R_{\mathrm{eq}}},\\
R_{\mathrm{eq}} &= \frac{1}{S}\left(\frac{1}{k_D} + \frac{x}{D_e} + \frac{1}{k_C}\right).
\end{aligned}}
$$

### Q10
#### Solution
Pendant $\mathrm{d}t$, le front consomme $F_A\,\mathrm{d}t$ moles de A. D'après la stœchiométrie, la quantité de B consommée est $-\mathrm{d}N_B=\nu F_A\,\mathrm{d}t$, où $N_B$ est la quantité restante dans la demi-plaque. On retrouve l'équation (7).

$$\boxed{F_A = -\frac{1}{\nu}\,\frac{\mathrm{d}N_B}{\mathrm{d}t}}$$

Comme $F_A>0$ et $\nu>0$, **$N_B$ décroît au cours du temps**, de $N_{B0}$ à 0.

### Q11
#### Solution
Pour $x_f\leq x\leq e$, la tranche $[x,e]$ ne contient que du solide B non réagi. Son volume vaut $S(e-x)$, donc

$$\boxed{N_B(x) = \frac{\rho_B\,S\,(e - x)}{M_B}}$$

Pour obtenir toute la quantité restante dans la demi-plaque, on prend $x=x_f(t)$ avant de dériver. On a $\mathrm{d}N_B/\mathrm{d}t=-(\rho_B S/M_B)\,\mathrm{d}x_f/\mathrm{d}t$. L'équation (7) donne alors

$$
\boxed{\begin{aligned}
F_A &= Q\,\frac{\mathrm{d}x_f}{\mathrm{d}t},\\
Q &= \frac{\rho_B\,S}{\nu\,M_B}.
\end{aligned}}
$$

(Q en mol·m⁻¹.)

### Q12
#### Solution
En égalant l'expression de la Q9 (à l'abscisse du front $x=x_f$) et celle de la Q11 :

$$Q\,\frac{\mathrm{d}x}{\mathrm{d}t} = \frac{C_e\,S}{\dfrac{1}{k_D} + \dfrac{x}{D_e} + \dfrac{1}{k_C}}$$

Les variables se séparent :

$$\mathrm{d}t = K\left(\frac{1}{k_D} + \frac{x}{D_e} + \frac{1}{k_C}\right)\mathrm{d}x$$

avec $K = Q/(C_e S) = \rho_B/(\nu C_e M_B)$.

Intégration de t = 0 (front en x = 0) à $t=t_f$ (front en $x=x_f$) :

$$t_f = K\left(\frac{x_f}{k_D} + \frac{x_f^2}{2D_e} + \frac{x_f}{k_C}\right)$$

soit, avec $t_{0e} = K\frac{e}{k_D}$, $t_{0i} = K\frac{e^2}{2D_e}$, $t_{0c} = K\frac{e}{k_C}$ :

$$\boxed{t_f = t_{0e}\,\frac{x_f}{e} + t_{0i}\left(\frac{x_f}{e}\right)^2 + t_{0c}\,\frac{x_f}{e}}$$

### Q13
#### Solution
$$\boxed{X_B = \frac{N_{B0} - N_B}{N_{B0}} = 1 - \frac{N_B}{N_{B0}}}$$

### Q14
#### Solution
D'après Q11, $N_B = \frac{\rho_B S (e - x_f)}{M_B}$ et $N_{B0} = \frac{\rho_B S e}{M_B}$, donc :

$$\boxed{X_B = \frac{x_f}{e}}$$

En reportant dans l'expression de $t_f$ de la Q12 ($x_f = e\,X_B$) :

$$\boxed{t_f = t_{0e}\,X_B + t_{0i}\,X_B^2 + t_{0c}\,X_B}$$

### Q15
#### Solution
La consommation totale correspond à $x_f=e$, soit $X_B=1$ :

$$\boxed{t_0 = t_{0e} + t_{0i} + t_{0c}}$$

### Q16
#### Solution
Les temps $t_{0e}$ et $t_{0c}$ sont proportionnels à e, et $t_{0i}$ est proportionnel à e². Si l'épaisseur 2e est doublée (e → 2e) :

- $t_{0e}' = 2 \times 60 = 120$ s ;
- $t_{0i}' = 4 \times 300 = 1\,200$ s ;
- $t_{0c}' = 2 \times 120 = 240$ s.

D'où $t_0' = 120 + 1\,200 + 240 = 1\,560$ s, contre $t_0 = 60 + 300 + 120 = 480$ s :

$$\boxed{\frac{t_0'}{t_0} = \frac{1\,560}{480} = 3{,}25}$$

### Q17
#### Solution
Le régime de diffusion interne est limitant lorsque $t_{0i} \gg t_{0e}$ et $t_{0i} \gg t_{0c}$ (un ordre de grandeur), soit :

$$\frac{K\,e^2}{2D_e} \gg \frac{K\,e}{k_D} \quad\text{et}\quad \frac{K\,e^2}{2D_e} \gg \frac{K\,e}{k_C}$$

ce qui donne les conditions :

$$\boxed{k_D \gg \frac{2D_e}{e} \qquad \text{et} \qquad k_C \gg \frac{2D_e}{e}}$$

(c'est-à-dire $k_D\,e \gg 2D_e$ et $k_C\,e \gg 2D_e$ : les transferts externe et réactionnel sont très rapides devant la diffusion dans les pores).

## Partie II — Résolution numérique du problème

Données : 2e = 2,0 mm donc e = 1,0·10⁻³ m ; $x_{\mathrm{O_2}}$ = 0,21 ; P = 2,5·10⁵ Pa ; T = 900 + 273,15 = 1 173,15 K ; $M_B$ = 0,0975 kg·mol⁻¹ ; $\rho_B$ = 4 130 kg·m⁻³ ; ε = 0,5 ; $D_e$ = 1,25·10⁻⁶ m²·s⁻¹ ; $k_D=k_C$ = 100 m·s⁻¹ ; ν = 1 ; R = 8,314 J·mol⁻¹·K⁻¹. On suppose le régime de **diffusion interne limitant**.

### Q18
#### Solution
Le fluide A réactif est le dioxygène ; pour un gaz parfait, la concentration molaire totale vaut P/(R·T), donc :

$$C_e = x_{\mathrm{O_2}}\,\frac{P}{R\,T} = 0{,}21 \times \frac{2{,}5\times 10^5}{8{,}314 \times 1\,173{,}15}$$

$$\boxed{C_e \approx 5{,}38\ \mathrm{mol\cdot m^{-3}}}$$

### Q19
#### Solution
Avec l'équation (9) à $x_f=e$ (consommation totale, $t_f=t_0$) : $t_0 = t_{0e} + t_{0i} + t_{0c}$.

Avec la valeur non arrondie de $C_e$ de la Q18, on trouve

$$K = \frac{\rho_B}{\nu\,C_e\,M_B} \approx 7\,869{,}55.$$

Puis, avec e = 1,0·10⁻³ m :

$$t_{0e} = t_{0c} = K\frac{e}{k_D} \approx 7{,}87\times 10^{-2}\ \mathrm{s}$$

$$t_{0i} = K\frac{e^2}{2D_e} \approx 3\,147{,}82\ \mathrm{s}$$

$$\boxed{t_0 \approx 3\,148\ \mathrm{s} \approx 3{,}15\times 10^3\ \mathrm{s}}$$

Le temps de diffusion interne domine largement : le régime de diffusion interne est bien limitant (cohérent avec l'hypothèse de la partie II, et avec la valeur $t_0$ ≈ 3,15·10³ s donnée en Q27).

### Q20
#### Solution
```python
def Cgaz(x, P, T):
    R = 8.314                    # constante des gaz parfaits, J·mol-1·K-1
    return x * P / (R * T)       # concentration molaire, mol·m-3 (P en Pa, T en K)
```

### Q21
#### Solution
L'intervalle [0, e] découpé en 30 parties comporte **N = 30** intervalles, donc 31 points (i de 0 à N) :

$$\boxed{N = 30}$$

```python
epaisseur = 1.0e-3                       # demi-épaisseur en m
N = 30
Dx = epaisseur / N                       # pas d'espace en m
vect_x = np.linspace(0, epaisseur, N + 1)  # 31 abscisses de 0 à e
```

(avec e = 1,0·10⁻³ m : Dx = 3,33·10⁻⁵ m ; `vect_x = Dx*np.arange(N+1)` convient aussi.)

### Q22
#### Solution
Développement limité à l'ordre 1 en temps au voisinage de (x, t) :

$$\boxed{C(x, t+\Delta t) = C(x,t) + \Delta t\,\frac{\partial C}{\partial t}\bigg|_{x,t} + o(\Delta t)}$$

### Q23
#### Solution
En identifiant $C(x_i,t_k+\Delta t)=C_{i,k+1}$ et $C(x_i,t_k)=C_{i,k}$ dans le développement de la Q22, on obtient

$$\boxed{\frac{\partial C}{\partial t}\bigg|_{x_i,t_k} \approx \frac{C_{i,k+1} - C_{i,k}}{\Delta t}}$$

### Q24
#### Solution
Deux développements **à l'ordre 2 en espace** suffisent. À $t_k$ fixé, on écrit

$$C_{i\pm1,k}=C_{i,k}\pm\Delta x\,\partial_x C(x_i,t_k)+\frac{(\Delta x)^2}{2}\,\partial_x^2 C(x_i,t_k)+o((\Delta x)^2).$$

Dans la somme, les termes du premier ordre s'annulent et les termes du second ordre s'ajoutent, ce qui donne (10). Les termes cubiques s'annuleraient aussi si l'on poursuivait les développements.

### Q25
#### Solution
En combinant l'équation (2), la dérivée temporelle de la Q23 et l'approximation (10) de la dérivée seconde :

$$\varepsilon\,\frac{C_{i,k+1} - C_{i,k}}{\Delta t} = D_e\,\frac{C_{i+1,k} - 2C_{i,k} + C_{i-1,k}}{(\Delta x)^2}$$

d'où le schéma explicite :

$$\boxed{C_{i,k+1} = C_{i,k} + r\,\left(C_{i+1,k} - 2C_{i,k} + C_{i-1,k}\right)}$$

avec :

$$\boxed{r = \frac{D_e\,\Delta t}{\varepsilon\,(\Delta x)^2}}$$

### Q26
#### Solution
La condition de convergence $r < 1/2$ s'écrit $\frac{D_e\,\Delta t}{\varepsilon\,(\Delta x)^2} < \frac{1}{2}$, soit :

$$\Delta t < \frac{\varepsilon\,(\Delta x)^2}{2D_e} = \frac{0{,}5 \times (3{,}33\times 10^{-5})^2}{2 \times 1{,}25\times 10^{-6}}$$

$$\boxed{0<\Delta t < 2{,}21778\times 10^{-4}\ \mathrm{s}}$$

(la valeur choisie Δt = 1,00·10⁻⁴ s convient bien).

### Q27
#### Solution
Le nombre d'itérations est le rapport de la durée totale au pas de temps :

$$\boxed{I_{\mathrm{Max}} \approx \frac{t_0}{\Delta t} = \frac{3{,}15\times 10^3}{1{,}00\times 10^{-4}} \approx 3{,}15\times 10^7\ \text{itérations}}$$

### Q28
#### Solution
En discrétisant les conditions aux limites (convention de flux de la Q7, dérivée première décentrée) :

- en x = 0 : $-D_e\frac{C_{1,k}-C_{0,k}}{\Delta x} = k_D(C_e - C_{0,k})$, ce qui donne $C_{0,k} = \frac{C_e + s\,C_{1,k}}{1+s}$ avec :

$$\boxed{s = \frac{D_e}{k_D\,\Delta x}}$$

- en $x=x_f$ : $-D_e\frac{C_{i_{fr},k}-C_{i_{fr}-1,k}}{\Delta x} = k_C\,C_{i_{fr},k}$, ce qui donne $C_{i_{fr},k} = \frac{u}{1+u}\,C_{i_{fr}-1,k}$ avec :

$$\boxed{u = \frac{D_e}{k_C\,\Delta x}}$$

Application numérique : $s = u = \frac{1{,}25\times 10^{-6}}{100 \times 3{,}33\times 10^{-5}} \approx 3{,}75\times 10^{-4}$.

### Q29
#### Solution
```python
# Boucle itérative
# Initialisation des variables
ItMax = 31500000        # valeur ItMax (≈ t0/Dt)
compteur = 0            # valeur initiale du compteur

# Début de la boucle
while compteur < ItMax :
    # Calcul de l'indice ifr (code non demandé ici)
    # Calcul des concentrations à chaque pas d'espace (code non demandé ici)
    # Stockage des concentrations dans une matrice (code non demandé ici)
    # Incrémentation du compteur
    compteur = compteur + 1
```

### Q30
#### Solution
Dans le code Python 2, les deux initialisations sont faites une seule fois avant la boucle temporelle. Pour `ifr >= 1`, on complète les lignes 7, 10, 11, 14 et 17 dans l'ordre du sujet.

```python
# Initialisation de vect_C et de vect_Cprec
vect_C = np.zeros(len(vect_x))
vect_Cprec = np.zeros(len(vect_x))

# Calcul des concentrations
# Pour i = 0
vect_C[0] = (Ce + s * vect_C[1]) / (1 + s)

# Pour i de 1 à ifr - 1
for i in range(1, ifr):
    vect_C[i] = r * vect_Cprec[i+1] + (1 - 2*r) * vect_Cprec[i] + r * vect_Cprec[i-1]

# Pour i = ifr
vect_C[ifr] = u / (1 + u) * vect_C[ifr-1]

# Stockage des valeurs de C à l'instant k pour le calcul à l'instant k+1
vect_Cprec = vect_C.copy()
```

`vect_Cprec` conserve le profil à $t_k$ pendant le calcul des points intérieurs à $t_{k+1}$, d'indices 1 à `ifr - 1` inclus. La ligne 17 prépare une copie indépendante pour le pas suivant.

Dans l'ordre imprimé, la ligne 7 lit encore l'ancienne valeur en 1, tandis que la ligne 14 utilise le voisin mis à jour. Pour appliquer (12) et (13) à la même date, on calcule d'abord l'intérieur, puis les bords. Pour `ifr == 1`, les deux bords sont voisins et les relations sont couplées. En remplaçant $C_1$ par $uC_0/(1+u)$ dans (12), on obtient $C_0=C_e(1+u)/(1+s+u)$, puis $C_1=uC_0/(1+u)$.

### Q31
#### Solution
**Erreur d'unité dans (14).** Le sujet définit $V_{\mathrm{mol}B}=M_B/\rho_B\simeq 2{,}36\times10^{-5}\ \mathrm{m^3\,mol^{-1}}$. La transcription littérale donnerait `R -= De * Dt / (VmolB * Dx) * (vect_C[ifr] - vect_C[ifr-1])`. Or le flux molaire surfacique est en $\mathrm{mol\,m^{-2}\,s^{-1}}$. Il faut le **multiplier** par le volume molaire pour obtenir une vitesse.

En effet, d'après la Q11, $\mathrm{d}R/\mathrm{d}t=\nu V_{\mathrm{mol}B}F_A/S$. Avec $\nu=1$ et le flux au front donné par la loi de Fick, pour $i_{\mathrm{fr}}\geq 1$,

$$\boxed{R_{k+1}=R_k+D_e V_{\mathrm{mol}B}\,\Delta t\,\frac{C_{i_{\mathrm{fr}}-1,k+1}-C_{i_{\mathrm{fr}},k+1}}{\Delta x}}.$$

On insère la mise à jour **entre les lignes 11 et 13 du code Python 1**, une fois les concentrations à $t_{k+1}$ connues et avant leur enregistrement.

```python
flux = De * (vect_C[ifr-1] - vect_C[ifr]) / Dx
R += VmolB * flux * Dt
```

La concentration décroît vers le front, donc le flux est positif et $R$ augmente.

### Q32
#### Solution
L'indice du front est la partie entière du rapport de l'épaisseur de la couche de produit R au pas d'espace :

```python
ifr = int(R / Dx)
```

À la ligne 9 du code Python 1, $R=R_k\geq0$, donc `int` donne bien la partie entière. Au départ, `ifr == 0` et `ifr-1` désignerait le dernier élément du tableau.

Les deux interfaces coïncident alors sur le maillage. Pour amorcer le calcul, on les traite comme confondues tant que $R<\Delta x$. L'égalité $k_D(C_e-C_0)=k_C C_0$ donne $C_0=k_D C_e/(k_D+k_C)$ et un flux $k_C C_0$. On arrête le calcul dès que $R$ atteint $e$.

### Q33
#### Solution
On réserve une ligne pour l'état initial à $t=0$, puis une pour chaque multiple de 100 000 pas effectués. Pour `ItMax = 31500000`, la capacité est donc `ItMax // 100000 + 1`, soit 316 enregistrements.

- `mat_C` contient un profil de $N+1=31$ concentrations par ligne, soit **316 lignes et 31 colonnes**.
- `vect_t` et `vect_R` ont chacun **316 éléments**, une date et une abscisse par profil. On suit la consigne de la page 13 pour `vect_R`, qui précise que l'on stocke $R$ en mètres malgré la mention d'indices dans le tableau 1.

En cas d'arrêt anticipé, seule la partie remplie de chaque tableau sera utilisée.

### Q34
#### Solution
La ligne 0 est déjà nulle à l'initialisation ($R_0=0$ et $C_{i,0}=0$). Le prochain enregistrement a donc l'indice `j = 1`. Comme `compteur` vaut encore $k$ au moment du test, on compare `j * 100000` à `compteur + 1`. On reprend la fonction de la Q20 et le maillage de la Q21. Le calcul s'arrête si le front atteint le centre avant la limite fixée en Q29.

```python
# Paramètres en unités SI
Ce = Cgaz(0.21, 2.5e5, 1173.15)
De, Dt = 1.25e-6, 1.0e-4
VmolB = 0.0975 / 4130
kD = kC = 100.0
r = De * Dt / (0.5 * Dx**2)
s, u = De / (kD * Dx), De / (kC * Dx)
ItMax = 31500000

mat_C = np.zeros((ItMax // 100000 + 1, len(vect_x)))
vect_t = np.zeros(ItMax // 100000 + 1)
vect_R = np.zeros(len(vect_t))
j = 1
compteur = 0
R = 0.0
vect_C = np.zeros(len(vect_x))
vect_Cprec = vect_C.copy()

while compteur < ItMax and R < epaisseur:
    ifr = int(R / Dx)
    if ifr == 0:  # les deux interfaces occupent le même nœud
        vect_C[0] = kD * Ce / (kD + kC)
        flux = kC * vect_C[0]
    else:
        for i in range(1, ifr):
            vect_C[i] = (r * vect_Cprec[i+1] + (1 - 2*r) * vect_Cprec[i]
                         + r * vect_Cprec[i-1])
        if ifr == 1:
            vect_C[0] = Ce * (1 + u) / (1 + s + u)
        else:
            vect_C[0] = (Ce + s * vect_C[1]) / (1 + s)
        vect_C[ifr] = u / (1 + u) * vect_C[ifr-1]
        flux = De * (vect_C[ifr-1] - vect_C[ifr]) / Dx
    vect_Cprec = vect_C.copy()
    R = min(epaisseur, R + VmolB * flux * Dt)

    # Lignes 14 à 17 du code Python 3, avec l'abscisse du front
    if j * 100000 == compteur + 1:
        mat_C[j, :] = vect_C
        vect_t[j] = j * 100000 * Dt
        vect_R[j] = R
        j += 1
    compteur += 1
```

## Partie III — Comparaison entre les deux modèles

### Q35
#### Solution
Les deux erreurs du code Python 4 :

- **Ligne 5**. `vect_R` contient des abscisses en mètres. D'après la Q14, la conversion vaut $X_B=R/e$. Seuls les `j` premiers enregistrements sont remplis.

```python
pl.plot(vect_t[:j], vect_R[:j] / epaisseur)
```

- **Ligne 12**. `ItMax` est hors des limites de `mat_C`. Un profil occupe une ligne de 31 valeurs. La dernière ligne remplie, `mat_C[j-1, :]`, correspond à 3 040 s pour la simulation du sujet. Le pas final annoncé, 30 417 663, tombe entre deux enregistrements. Pour tracer le profil à la date finale d'intégration, on prend directement le dernier vecteur calculé, encore disponible en sortie de boucle.

```python
pl.plot(vect_x, vect_C)
```

### Q36
#### Solution
Le temps total de consommation prédit par la résolution de l'EDP se déduit du nombre de pas fourni par le sujet.

$$t_0 = 30\,417\,663 \times 1{,}00\times 10^{-4}\ \mathrm{s} = 3\,041{,}7663\ \mathrm{s}$$

$$\boxed{t_0 \approx 3\,042\ \mathrm{s}}$$

Le modèle stationnaire donnait (Q19) $t_0 \approx 3\,148$ s. L'écart relatif est :

$$\frac{3\,148 - 3\,042}{3\,148} \approx 3{,}4\ \%$$

La courbe numérique de la figure 7 est légèrement au-dessus de celle du modèle stationnaire. Les deux durées s'accordent à 3,4 % près, ce qui rend l'hypothèse quasi stationnaire acceptable pour les données de l'étude.

Le sujet ne précise pas le traitement de la première maille. Avec les conventions des Q30 à Q34, la boucle atteint le centre en 30 430 364 pas, soit environ 1,27 s de plus que dans la simulation du sujet. La comparaison ci-dessus utilise, comme demandé, le nombre de pas fourni avec la figure 7.

### Q37
#### Solution
Dans la couche poreuse, le profil est affine (Q7). Lorsque $x_f/D_e$ domine $1/k_D$ et $1/k_C$, la chute de concentration se fait presque entièrement dans les pores (Q9). On a donc $C_s\simeq C_e$ et $C_f\simeq 0$ dans ce régime de diffusion limitante.

Sur le même repère, on prend $x_f=e/2$ pour illustrer la conversion partielle. Les pointillés indiquent la limite du profil juste avant l'épuisement de B.

```text
C (mol·m⁻³)
     ↑
5,38 ●───────────────────────────────●  (3)
     │ ╲ ·
     │   ╲   ·
     │     ╲     ·
2,69 ○       ╲       ·
     │         ╲ (2)     ·
     │           ╲           ·
     │             ╲             ·
   0 ●───────────────●═══════════════●──► x (mm)
     0            xf = 0,50       e = 1,00
           (1)           (1) et (2)
```

1. **Particule non réagie.** L'état initial imposé est $C(x,0)=0$ dans la plaque, sans couche poreuse. Dès la mise en contact, si l'on applique les deux lois de transfert au front encore en surface, la concentration du gaz à cette interface seule vaut $C_s=C_f=k_D C_e/(k_D+k_C)=C_e/2$ (cercle vide, 2,69 mol·m⁻³).
2. **Particule partiellement réagie.** Dans les pores, $C(x)\simeq C_e(1-x/x_f)$ pour $0\leq x\leq x_f$. Dans le cœur non réagi, $C=0$ pour $x_f<x\leq e$.
3. **Particule totalement réagie.** À la limite $x_f\to e^-$, le profil tend vers la droite $C(x)\simeq C_e(1-x/e)$ en pointillés. Après épuisement du solide B, il n'y a plus de consommation. En régime stationnaire, le flux est uniforme et nul par symétrie en $e$. La concentration est alors **uniforme et égale à $C_e$**.

## Bilan

- **Porosité et diffusion** : $\varepsilon=1-\rho_{\mathrm{app}}/\rho_s$ ; la loi de Fick $\vec{j} = -D\,\overrightarrow{\mathrm{grad}}\,n$ ; le bilan sur un volume poreux fait apparaître ε dans le terme d'accumulation : $\varepsilon\,\partial C/\partial t = D_e\,\partial^2 C/\partial x^2$ (Q1–Q5).
- **Conditions aux limites** : continuité des flux aux interfaces, par analogie avec la loi de Newton — transfert externe ($k_D$) en x = 0, réaction du premier ordre ($k_C$) au front (Q6).
- **Régime stationnaire** : profil linéaire, flux uniforme, et les trois phénomènes se comportent comme des **résistances en série** $R_{\mathrm{eq}} = \frac{1}{S}(1/k_D + x/D_e + 1/k_C)$, d'où $F_A = C_e/R_{\mathrm{eq}}$ (Q7–Q9).
- **Cinétique du solide** : $F_A = -\frac{1}{\nu}\frac{\mathrm{d}N_B}{\mathrm{d}t} = Q\frac{\mathrm{d}x_f}{\mathrm{d}t}$ avec $Q = \rho_B S/(\nu M_B)$ ; la séparation des variables conduit à $t_f = t_{0e}(x_f/e) + t_{0i}(x_f/e)^2 + t_{0c}(x_f/e)$, puis $X_B = x_f/e$ et $t_0 = t_{0e} + t_{0i} + t_{0c}$ (Q10–Q15). Doubler l'épaisseur multiplie $t_0$ par 3,25 dans l'exemple (Q16) ; le régime limitant est celui dont le temps caractéristique domine d'un ordre de grandeur (Q17).
- **Résolution numérique**. Le schéma explicite à une dimension est $C_{i,k+1} = C_{i,k} + r(C_{i+1,k} - 2C_{i,k} + C_{i-1,k})$ avec $r = D_e\Delta t/(\varepsilon\Delta x^2)$. Le sujet impose $r<1/2$ (Q25–Q26). Les paramètres de bord sont $s=D_e/(k_D\Delta x)$ et $u=D_e/(k_C\Delta x)$ (Q28).
- **Suivi du front**. Dans la boucle `while`, `vect_Cprec` mémorise le profil au pas précédent (Q29–Q30). Pour $\nu=1$, le déplacement est le produit du flux surfacique au front par $V_{\mathrm{mol}B}\Delta t$ (Q31). L'indice est `ifr = int(R/Dx)` (Q32). On stocke un profil par ligne tous les 100 000 pas (Q33–Q34).
- **Comparaison**. On trace la conversion $X_B=R/e$ et le profil final `vect_C` (Q35). La durée numérique de 3 042 s diffère de 3,4 % des 3 148 s du modèle quasi stationnaire (Q36). Le profil est affine dans la couche poreuse et nul dans le cœur non réagi. Après réaction, il devient uniforme à l'équilibre (Q37).
