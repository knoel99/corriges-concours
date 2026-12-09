# CCINP TPC — Modélisation de systèmes physiques ou chimiques 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique filière TPC du concours CCINP, session 2022 (épreuve TPC5MO, durée 4 h, calculatrices autorisées). Le sujet s'intitule « Étude d'une réaction à solide consommable » et porte sur le **modèle à cœur rétrécissant** appliqué à une réaction entre un fluide A et un solide B (exemples : UO₂ + HF → UF₄ + H₂O, ou 2 ZnS + O₂ → 2 ZnO + SO₂) : un front de réaction se déplace de la surface de la particule vers son centre à travers une couche de produit solide poreux, et le fluide réactif diffuse dans les pores de cette couche.

Le sujet (16 pages) comporte **trois parties et 37 questions**, plus une annexe présentant la bibliothèque `numpy` de Python (partie II) :

- **Partie I (Q1–Q17)** : mise en équation du modèle — porosité du produit, loi de Fick, bilan de matière sur un volume élémentaire poreux (équation de diffusion), conditions aux limites (couche limite externe et réaction au front), hypothèse de régime stationnaire pour le fluide, analogie électrique (résistances en série), temps caractéristiques et régimes limitants, taux de conversion ;
- **Partie II (Q18–Q34)** : résolution numérique en Python par **différences finies avec schéma explicite** de l'équation de diffusion — concentration d'un gaz parfait, discrétisation spatiale et temporelle, développements limités, condition de stabilité, conditions aux limites discrétisées, complétion de codes, bilan de matière transitoire sur le solide pour suivre le front, stockage périodique des résultats ;
- **Partie III (Q35–Q37)** : comparaison des deux modèles — erreurs d'un code de tracé, temps total de consommation numérique, profils de concentration.

**Données numériques de la partie II** : épaisseur totale de la plaque 2e = 2,0 mm ; air synthétique (x_O₂ = 0,21) ; P = 2,5 bars ; T = 900 °C ; M_B = 97,5 g·mol⁻¹ ; ρ_B = 4 130,0 kg·m⁻³ ; porosité ε = 0,5 ; D_e = 1,25·10⁻⁶ m²·s⁻¹ ; k_D = k_C = 100 m·s⁻¹ ; ν = 1 ; R = 8,314 J·mol⁻¹·K⁻¹.

**Limite de la source** : le fichier `sujet.txt` de la filière TPC ne contient que la page de garde (PDF scanné, non OCRisé) ; le texte intégral retenu est celui de la même épreuve 5MO côté PC (PC5MO 2022), épreuve identique (même code 5MO — constat établi sur les sessions 2021 et 2023 où PC5MO et TPC5MO ont le même contenu page pour page). Les figures 1 à 7 (schémas de la particule, volumes élémentaires, analogie électrique, discrétisation, graphe comparatif) sont des images sans texte : pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée, avec la limite signalée dans la revue.

## Partie I — Mise en équation du modèle à cœur rétrécissant

**I.1 — Étude de la diffusion du fluide dans la couche de produit poreux.** On modélise la particule par un parallélépipède d'épaisseur 2e réagissant par ses deux faces de surface S = L × l ; dans le repère de la figure 4, x = 0 est la face externe et x = e le plan médiateur.

### Q1
#### Solution
La masse volumique structurelle ρ_s rapporte la masse au seul volume de matière (volume structurel), tandis que la masse volumique apparente ρ_app rapporte la même masse au volume total incluant les pores. Le volume total étant supérieur au volume structurel :

$$\boxed{\rho_s > \rho_{\mathrm{app}}}$$

La porosité ε (fraction volumique de vide) est comprise entre 0 (solide plein, ρ_app = ρ_s) et 1 (tout le volume est du vide) :

$$\boxed{0 \leq \varepsilon \leq 1}$$

Avec ε = 1 − ρ_app/ρ_s :

$$\boxed{\varepsilon = 1 - \frac{1\,250}{2\,500} = 0{,}5}$$

### Q2
#### Solution
L'hypothèse L, l ≫ 2e rend négligeables les effets de bord : le système est **invariant par translation selon y et z**, le flux de matière est **unidirectionnel selon x** (normal aux deux faces) et le front de réaction reste **plan** ; il se déplace selon x, de chaque face vers l'intérieur de la particule.

Par symétrie par rapport au plan médiateur (x = e), les deux moitiés de la particule jouent des rôles identiques et le flux y est nul : on peut restreindre l'étude à l'intervalle **[0, e]**, avec une condition de symétrie (flux nul) en x = e.

### Q3
#### Solution
La loi de Fick $\vec{j}_N = -D\,\overrightarrow{\mathrm{grad}}\,n$ exprime que le **flux de diffusion est proportionnel et opposé au gradient de densité de particules** : la matière diffuse des zones de forte concentration vers les zones de faible concentration, ce qui tend à homogénéiser le milieu.

- $\vec{j}_N(x,t)$ : vecteur densité de flux de particules, en mol·m⁻²·s⁻¹ ;
- $n(x,t)$ : nombre de particules par unité de volume, en mol·m⁻³ ;
- $D$ : coefficient de diffusion, en m²·s⁻¹ ;
- $\overrightarrow{\mathrm{grad}}\,n$ : gradient de n, en mol·m⁻⁴.

Le flux de $\vec{j}_N$ à travers une surface élémentaire est $\mathrm{d}\Phi = \vec{j}_N \cdot \mathrm{d}\vec{S}$ (en mol·s⁻¹).

### Q4
#### Solution
Schéma du volume élémentaire de couche poreuse (section S, épaisseur dx, entre x et x + dx), avec les flux de matière en x et x + dx :

```text
   j_N(x,t)·S entrants        j_N(x+dx,t)·S sortants
        -------------->+--------------------+-------------->
        x              |  volume poreux     |            x+dx
                       |  eps·S·dx (vide)   |
                       +--------------------+
```

Le flux entrant en x est $\Phi(x) = j_N(x,t)\,S$ ; le flux sortant en x + dx est $\Phi(x+\mathrm{d}x) = j_N(x+\mathrm{d}x,t)\,S$.

### Q5
#### Solution
Bilan de matière (conservation du nombre de molécules de A) sur le volume élémentaire : ce qui entre en x moins ce qui sort en x + dx sert à accumuler A dans le volume **poreux** ε·S·dx (A ne diffuse que dans les pores) :

$$\Phi(x) - \Phi(x+\mathrm{d}x) = \varepsilon\,S\,\mathrm{d}x\,\frac{\partial n}{\partial t}$$

En passant à la limite dx → 0 et avec la loi de Fick, on obtient l'équation (1) :

$$\boxed{\varepsilon\,\frac{\partial n}{\partial t} = D_e\,\frac{\partial^2 n}{\partial x^2}}$$

C'est l'équation (1) ; avec la concentration molaire C = n/N_A, on obtient l'équation (2) :

$$\boxed{\varepsilon\,\frac{\partial C}{\partial t} = D_e\,\frac{\partial^2 C}{\partial x^2}}$$

**I.2 — Établissement de l'équation de la diffusion de A dans la couche de produit poreux.** Les conditions aux limites associées à l'équation (2) sont, en x = 0 (couche limite externe) et en x = x_f (front de réaction) :

$$-D_e\,\frac{\partial C}{\partial x}\Big|_{x=0} = k_D\,(C_e - C_s)$$

$$-D_e\,\frac{\partial C}{\partial x}\Big|_{x=x_f} = k_C\,C_f$$

### Q6
#### Solution
**Homogénéité.** Dans la condition en x = 0, avec la convention de flux de la Q7 (le flux de A est dirigé vers l'intérieur de la particule, selon +x) :

- membre de gauche : $[D_e] \times [\partial C/\partial x] = \mathrm{m^2\,s^{-1}} \times \mathrm{mol\,m^{-4}} = \mathrm{mol\,m^{-2}\,s^{-1}}$ ;
- membre de droite : $[k_D] \times [C] = \mathrm{m\,s^{-1}} \times \mathrm{mol\,m^{-3}} = \mathrm{mol\,m^{-2}\,s^{-1}}$.

Les deux membres sont bien des **densités de flux molaire** (mol·m⁻²·s⁻¹) : la condition est homogène. Il en est de même pour la condition en x = x_f avec k_C·C_f.

**Origine des conditions.** Elles expriment la **continuité du flux de A** aux deux interfaces, par analogie avec la loi de Newton en thermique ($\vec{j}_{\mathrm{th}} = h\,(T_s - T_f)\,\vec{n}$) :

- en x = 0, le flux traversant la couche limite externe (loi de transfert de matière : flux = k_D × écart de concentration C_e − C_s) égale le flux diffusif entrant dans la couche poreuse ;
- en x = x_f, le flux diffusif arrivant au front égale le flux consommé par la réaction chimique, supposée du premier ordre par rapport à C_f (flux = k_C·C_f, k_C en m·s⁻¹).

**I.3 — Modèle simplifié : hypothèse du régime stationnaire pour la phase fluide.**

### Q7
#### Solution
En régime stationnaire, $\partial C/\partial t = 0$, donc l'équation (2) donne $\partial^2 C/\partial x^2 = 0$ : le profil de concentration est **linéaire** et $\partial C/\partial x$ est constant dans la couche poreuse. Le flux molaire à travers une section S vaut :

$$\boxed{F_A = -D_e\,S\,\frac{\partial C}{\partial x}}$$

Comme $\partial C/\partial x$ est indépendant de x, **F_A est uniforme (constant) dans toute la couche de produit poreux** : il n'y a pas d'accumulation de A dans les pores.

### Q8
#### Solution
En régime stationnaire, le profil est linéaire entre 0 et x, donc :

$$\frac{\partial C}{\partial x} = \frac{C_x - C_s}{x}$$

Avec l'expression de la Q7 :

$$\boxed{F_A = \frac{D_e\,S}{x}\,(C_s - C_x)}$$

Étapes : régime stationnaire → profil linéaire → loi de Fick. Le flux est d'autant plus grand que la couche poreuse est mince et que l'écart C_s − C_x est grand.

### Q9
#### Solution
Dans l'analogie électrique de la figure 5, les « potentiels » U_A, U_B, U_C, U_D sont les **concentrations molaires** de A : U_A = C_e (gaz loin de la particule), U_B = C_s (surface, x = 0), U_C = C_x (abscisse x ; C_f au front de réaction), U_D = 0 (référence).

L'équation (6) exprime que le même flux F_A traverse les trois « résistances » en série :

- résistance au transfert externe : $R_{\mathrm{tex}} = \dfrac{1}{k_D\,S}$ (couche limite) ;
- résistance au transfert interne : $R_{\mathrm{tint}} = \dfrac{x}{D_e\,S}$ (diffusion dans la couche poreuse d'épaisseur x) ;
- résistance de réaction : $R_r = \dfrac{1}{k_C\,S}$ (front de réaction).

D'où :

$$\boxed{F_A = \frac{C_e}{R_{\mathrm{eq}}}}$$

avec :

$$\boxed{R_{\mathrm{eq}} = \frac{1}{S}\left(\frac{1}{k_D} + \frac{x}{D_e} + \frac{1}{k_C}\right)}$$

### Q10
#### Solution
Pendant la durée dt, le front consomme F_A·dt moles de A ; d'après la stœchiométrie A + νB → produits, la quantité de B consommée est dN_B = −ν·F_A·dt. D'où l'équation (7) :

$$\boxed{F_A = -\frac{1}{\nu}\,\frac{\mathrm{d}N_B}{\mathrm{d}t}}$$

Comme F_A > 0 et ν > 0, **N_B décroît au cours du temps** (dN_B/dt < 0), de N_B0 jusqu'à 0.

### Q11
#### Solution
Pour x compris entre x_f et e, la partie non réagie est le parallélépipède de section S et d'épaisseur e − x, donc :

$$\boxed{N_B(x) = \frac{\rho_B\,S\,(e - x)}{M_B}}$$

En dérivant : $\mathrm{d}N_B/\mathrm{d}t = -\frac{\rho_B\,S}{M_B}\,\frac{\partial x}{\partial t}$. En injectant dans l'équation (7) :

$$\boxed{F_A = Q\,\frac{\partial x}{\partial t}}$$

avec :

$$\boxed{Q = \frac{\rho_B\,S}{\nu\,M_B}}$$

(Q en mol·m⁻¹.)

### Q12
#### Solution
En égalant l'expression de la Q9 (à l'abscisse du front x = x_f) et celle de la Q11 :

$$Q\,\frac{\mathrm{d}x}{\mathrm{d}t} = \frac{C_e\,S}{\dfrac{1}{k_D} + \dfrac{x}{D_e} + \dfrac{1}{k_C}}$$

Les variables se séparent :

$$\mathrm{d}t = K\left(\frac{1}{k_D} + \frac{x}{D_e} + \frac{1}{k_C}\right)\mathrm{d}x$$

avec :

$$K = \frac{Q}{C_e\,S} = \frac{\rho_B}{\nu\,C_e\,M_B}$$

Intégration de t = 0 (front en x = 0) à t = t_f (front en x = x_f) :

$$t_f = K\left(\frac{x_f}{k_D} + \frac{x_f^2}{2D_e} + \frac{x_f}{k_C}\right)$$

soit, avec $t_{0e} = K\frac{e}{k_D}$, $t_{0i} = K\frac{e^2}{2D_e}$, $t_{0c} = K\frac{e}{k_C}$, l'équation (9) :

$$\boxed{t_f = t_{0e}\,\frac{x_f}{e} + t_{0i}\left(\frac{x_f}{e}\right)^2 + t_{0c}\,\frac{x_f}{e}}$$

### Q13
#### Solution
$$\boxed{X_B = \frac{N_{B0} - N_B}{N_{B0}}}$$

### Q14
#### Solution
D'après Q11, $N_B = \frac{\rho_B\,S\,(e - x_f)}{M_B}$ et $N_{B0} = \frac{\rho_B\,S\,e}{M_B}$, donc :

$$\boxed{X_B = \frac{x_f}{e}}$$

En reportant dans l'expression de t_f de la Q12 ($x_f = e\,X_B$) :

$$\boxed{t_f = t_{0e}\,X_B + t_{0i}\,X_B^2 + t_{0c}\,X_B}$$

### Q15
#### Solution
La consommation totale correspond à x_f = e, soit X_B = 1 :

$$\boxed{t_0 = t_{0e} + t_{0i} + t_{0c}}$$

### Q16
#### Solution
Les temps t_{0e} et t_{0c} sont proportionnels à e, et t_{0i} est proportionnel à e². Si l'épaisseur 2e est doublée (e → 2e) :

- $t_{0e}' = 2 \times 60 = 120$ s ;
- $t_{0i}' = 4 \times 300 = 1\,200$ s ;
- $t_{0c}' = 2 \times 120 = 240$ s.

D'où $t_0' = 120 + 1\,200 + 240 = 1\,560$ s, contre $t_0 = 60 + 300 + 120 = 480$ s :

$$\boxed{\frac{t_0'}{t_0} = \frac{1\,560}{480} = 3{,}25}$$

### Q17
#### Solution
Le régime de diffusion interne est limitant lorsque $t_{0i} \gg t_{0e}$ et $t_{0i} \gg t_{0c}$ (un ordre de grandeur), soit $\frac{K e^2}{2D_e} \gg \frac{K e}{k_D}$ et $\frac{K e^2}{2D_e} \gg \frac{K e}{k_C}$, ce qui donne :

$$\boxed{k_D \gg \frac{2D_e}{e}}$$

$$\boxed{k_C \gg \frac{2D_e}{e}}$$

(c'est-à-dire k_D·e ≫ 2D_e et k_C·e ≫ 2D_e : les transferts externe et réactionnel sont très rapides devant la diffusion dans les pores).

## Partie II — Résolution numérique du problème

Données : 2e = 2,0 mm donc e = 1,0·10⁻³ m ; x_O₂ = 0,21 ; P = 2,5·10⁵ Pa ; T = 900 + 273,15 = 1\,173,15·10³ K ; M_B = 0,0975 kg·mol⁻¹ ; ρ_B = 4\,130 kg·m⁻³ ; ε = 0,5 ; D_e = 1,25·10⁻⁶ m²·s⁻¹ ; k_D = k_C = 100 m·s⁻¹ ; ν = 1 ; R = 8,314 J·mol⁻¹·K⁻¹. On suppose le régime de **diffusion interne limitant**. Codes en Python, bibliothèque `numpy` supposée chargée.

### Q18
#### Solution
Le fluide A réactif est le dioxygène ; pour un gaz parfait, la concentration molaire totale vaut P/(R·T), donc :

$$C_e = x_{\mathrm{O_2}}\,\frac{P}{R\,T} = 0{,}21 \times \frac{2{,}5\times 10^5}{8{,}314 \times 1\,173{,}15\times 10^3}$$

$$\boxed{C_e \approx 5{,}38\ \mathrm{mol\cdot m^{-3}}}$$

### Q19
#### Solution
Avec l'équation (9) à x_f = e (consommation totale, t_f = t_0) : $t_0 = t_{0e} + t_{0i} + t_{0c}$. On a d'abord :

$$K = \frac{\rho_B}{\nu\,C_e\,M_B} = \frac{4\,130}{1 \times 5{,}38 \times 0{,}0975} \approx 7{,}87\times 10^3$$

Puis, avec e = 1,0·10⁻³ m :

$$t_{0e} = K\frac{e}{k_D} \approx 7{,}87\times 10^{-2}\ \mathrm{s}$$

$$t_{0c} = K\frac{e}{k_C} \approx 7{,}87\times 10^{-2}\ \mathrm{s}$$

$$t_{0i} = K\frac{e^2}{2D_e} = 7{,}87\times 10^3 \times \frac{10^{-6}}{2 \times 1{,}25\times 10^{-6}} \approx 3\,148\ \mathrm{s}$$

$$\boxed{t_0 \approx 3\,148\ \mathrm{s} \approx 3{,}15\times 10^3\ \mathrm{s}}$$

Le temps de diffusion interne domine largement : le régime de diffusion interne est bien limitant (cohérent avec l'hypothèse de la partie II et avec la valeur t_0 ≈ 3,15·10³ s donnée en Q27).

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
Dx = e / N                              # pas d'espace, environ 3,33·10-5 m
vect_x = np.linspace(0, e, N + 1)       # abscisses x_i, de 0 à e
```

(avec e = 1,0·10⁻³ m : Dx = 3,33·10⁻⁵ m ; `vect_x = Dx*np.arange(N+1)` convient aussi.)

### Q22
#### Solution
Développement limité à l'ordre 1 en temps au voisinage de (x, t) :

$$\boxed{C(x, t+\Delta t) = C(x,t) + \Delta t\,\frac{\partial C}{\partial t}\bigg|_{x,t} + o(\Delta t)}$$

### Q23
#### Solution
En identifiant C(x_i, t_k + Δt) = C_{i,k+1} et C(x_i, t_k) = C_{i,k} dans le DL de la Q22 :

$$\boxed{\frac{\partial C}{\partial t}\bigg|_{x_i,t_k} \approx \frac{C_{i,k+1} - C_{i,k}}{\Delta t}}$$

### Q24
#### Solution
Les développements limités ont été faits **à l'ordre 2 en espace** (les termes en (Δx)³ sont négligés dans l'approximation de la dérivée seconde).

### Q25
#### Solution
En combinant l'équation (2), la dérivée temporelle de la Q23 et l'approximation (10) de la dérivée seconde :

$$\varepsilon\,\frac{C_{i,k+1} - C_{i,k}}{\Delta t} = D_e\,\frac{C_{i+1,k} - 2C_{i,k} + C_{i-1,k}}{(\Delta x)^2}$$

d'où le schéma explicite (équation (11)) :

$$\boxed{C_{i,k+1} = C_{i,k} + r\,\left(C_{i+1,k} - 2C_{i,k} + C_{i-1,k}\right)}$$

avec :

$$\boxed{r = \frac{D_e\,\Delta t}{\varepsilon\,(\Delta x)^2}}$$

### Q26
#### Solution
La condition de convergence r < 1/2 s'écrit $\frac{D_e\,\Delta t}{\varepsilon\,(\Delta x)^2} < \frac{1}{2}$, soit :

$$\Delta t < \frac{\varepsilon\,(\Delta x)^2}{2D_e} = \frac{0{,}5 \times (3{,}33\times 10^{-5})^2}{2 \times 1{,}25\times 10^{-6}}$$

$$\boxed{\Delta t < 2{,}2\times 10^{-4}\ \mathrm{s}}$$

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

- en x = x_f : $-D_e\frac{C_{i_{fr},k}-C_{i_{fr}-1,k}}{\Delta x} = k_C\,C_{i_{fr},k}$, ce qui donne $C_{i_{fr},k} = \frac{u}{1+u}\,C_{i_{fr}-1,k}$ avec :

$$\boxed{u = \frac{D_e}{k_C\,\Delta x}}$$

Application numérique : $s = u = \frac{1{,}25\times 10^{-6}}{100 \times 3{,}33\times 10^{-5}} \approx 3{,}75\times 10^{-4}$.

### Q29
#### Solution
```python
# Boucle itérative
# Initialisation des variables
ItMax = 31500000        # valeur ItMax (environ t0/Dt)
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
Les indices manquants et la boucle :

```python
# Initialisation de vect_C et de vect_Cprec
vect_C = np.zeros(len(vect_x))
vect_Cprec = np.zeros(len(vect_x))

# Calcul des concentrations
# Pour i = 0
vect_C[0] = (Ce + s * vect_Cprec[1]) / (1 + s)

# Pour i de 1 à ifr - 1
for i in range(1, ifr):
    vect_C[i] = r * vect_Cprec[i+1] + (1 - 2*r) * vect_Cprec[i] + r * vect_Cprec[i-1]

# Pour i = ifr
vect_C[ifr] = u / (1 + u) * vect_Cprec[ifr-1]

# Stockage des valeurs de C à l'instant k pour le calcul à l'instant k+1
vect_Cprec = vect_C.copy()
```

Le vecteur `vect_Cprec` **mémorise les concentrations à l'instant k** : le schéma étant explicite, le calcul de `vect_C` à l'instant k+1 n'utilise que les valeurs de l'instant k ; une fois le nouveau vecteur calculé, on le recopie dans `vect_Cprec` (ligne 17) pour l'itération suivante.

### Q31
#### Solution
L'équation (14) se réécrit :

$$R_{k+1} = R_k - \frac{D_e\,\Delta t}{V_{\mathrm{mol}B}\,\Delta x}\left(C_{i_{fr},k+1} - C_{i_{fr}-1,k+1}\right)$$

Code :

```python
R = R - (De * Dt / (VmolB * Dx)) * (vect_C[ifr] - vect_C[ifr-1])
```

avec $V_{\mathrm{mol}B} = M_B/\rho_B \approx 2{,}36\times 10^{-5}\ \mathrm{m^3\cdot mol^{-1}}$. Ce code s'insère **dans la boucle d'intégration du code Python 1, après le calcul des concentrations à l'instant k+1** (fin du code Python 2, juste après la recopie dans `vect_Cprec`) et avant l'incrémentation du compteur. (Le gradient $C_{i_{fr}} - C_{i_{fr}-1}$ étant négatif, R augmente : le front progresse.)

### Q32
#### Solution
L'indice du front est la partie entière du rapport de l'épaisseur de la couche de produit R au pas d'espace :

```python
ifr = int(R / Dx)
```

### Q33
#### Solution
On enregistre les résultats toutes les 100 000 itérations, soit un nombre d'instants enregistrés de l'ordre de $I_{\mathrm{Max}}/10^5 + 1 \approx 316$ :

- `mat_C` : une ligne par instant enregistré, une colonne par abscisse → dimension **(ItMax//100000 + 1) × (N + 1)**, soit environ 316 × 31 ;
- `vect_t` : une date par instant enregistré → dimension **ItMax//100000 + 1** (≈ 316) ;
- `vect_R` : une position de front par instant enregistré → dimension **ItMax//100000 + 1** (≈ 316).

### Q34
#### Solution
```python
# Boucle itérative
# Initialisation des variables
mat_C = np.zeros((ItMax//100000 + 1, len(vect_x)))   # matrice des concentrations
vect_t = np.zeros(ItMax//100000 + 1)                 # vecteur des temps

# Début de la boucle
# ...
        # Calcul de l'indice ifr (code non demandé ici)
        # Calcul des concentrations à chaque pas d'espace (code non demandé ici)
        # Stockage des concentrations dans mat_C et des dates dans vect_t
        if compteur % 100000 == 0 :
            mat_C[compteur//100000, :] = vect_C
            vect_t[compteur//100000] = compteur * Dt
            vect_R[compteur//100000] = ifr * Dx
        # Incrémentation du compteur (code non demandé ici)
```

## Partie III — Comparaison entre les deux modèles

### Q35
#### Solution
Les deux erreurs du code Python 4 :

- **ligne 5** : `pl.plot(vect_t[:], vect_R[:])` trace la **position du front** R (en m) en fonction du temps, alors que l'axe des ordonnées est libellé « conversion du solide » : il faut tracer le taux de conversion $X_B = R/e$ (pour la plaque, $X_B = x_f/e$) :

```python
pl.plot(vect_t[:], vect_R[:]/e)
```

- **ligne 12** : `mat_C[:, ItMax]` indexe la colonne d'indice ItMax (≈ 3×10⁷), alors que `mat_C` ne contient qu'environ 316 profils enregistrés (toutes les 100 000 itérations) : l'indice est hors limites. Il faut tracer le **dernier profil enregistré** :

```python
pl.plot(vect_x, mat_C[:, -1])
```

### Q36
#### Solution
Le temps total de consommation prédit par la résolution de l'EDP vaut :

$$t_0 = 30\,417\,663 \times 1{,}00\times 10^{-4}\ \mathrm{s} = 3\,041{,}77\ \mathrm{s}$$

$$\boxed{t_0 \approx 3\,042\ \mathrm{s}}$$

Le modèle stationnaire donnait (Q19) $t_0 \approx 3\,148$ s. L'écart relatif est :

$$\frac{3\,148 - 3\,042}{3\,148} \approx 3{,}4\ \%$$

**Conclusion** : les deux modèles s'accordent à environ 3–4 % près ; l'hypothèse de régime quasi stationnaire pour la phase fluide A est **validée**.

### Q37
#### Solution
Le phénomène limitant étant la diffusion interne, on a $k_D \gg D_e/e$ et $k_C \gg D_e/e$, donc en régime stationnaire $C_s \approx C_e$ et $C_f \approx 0$ ; le profil est linéaire dans la couche poreuse (flux uniforme) et nul dans le cœur non réagi. Allure des profils sur [0, e] :

```text
C
Ce |*--\                             profil 3 (totalement reagi, xf = e) :
   |    \                                lineaire de Ce en x=0 a ~ 0 en x=e
   |     \  profil 2 (partiellement     profil 2 (partiellement reagi, 0<xf<e) :
   |      \   reagi) : lineaire de        lineaire de Cs~Ce en x=0 a Cf~0 en x=xf,
   |       \  Cs~Ce en x=0 a Cf~0         puis C = 0 sur [xf, e]
   |        \________*--*--*--*--*--   profil 1 (non reagi, xf = 0) :
   |        xf        |              e     C = 0 sur tout [0, e]
   +-----------------+------------------> x   (Cs < Ce en x=0, puis C = 0)
```

- **particule non réagie** (x_f = 0) : pas de couche poreuse, C = 0 sur [0, e] ; seule existe la concentration de surface C_s < C_e en x = 0 ;
- **particule partiellement réagie** (0 < x_f < e) : profil linéaire décroissant de C_s ≈ C_e en x = 0 à C_f ≈ 0 en x = x_f, puis C = 0 pour x ∈ [x_f, e] ;
- **particule totalement réagie** (x_f = e) : profil linéaire décroissant de C_s ≈ C_e en x = 0 à C_f ≈ 0 en x = e.

## Bilan

- **Porosité et diffusion** : ε = 1 − ρ_app/ρ_s ; la loi de Fick $\vec{j} = -D\,\overrightarrow{\mathrm{grad}}\,n$ ; le bilan sur un volume élémentaire poreux fait apparaître ε dans le terme d'accumulation : $\varepsilon\,\partial C/\partial t = D_e\,\partial^2 C/\partial x^2$ (Q1–Q5).
- **Conditions aux limites** : continuité des flux aux interfaces, par analogie avec la loi de Newton — transfert externe (k_D) en x = 0, réaction du premier ordre (k_C) au front (Q6).
- **Régime stationnaire** : profil linéaire, flux uniforme, et les trois phénomènes se comportent comme des **résistances en série** $R_{\mathrm{eq}} = \frac{1}{S}(1/k_D + x/D_e + 1/k_C)$, d'où $F_A = C_e/R_{\mathrm{eq}}$ (Q7–Q9).
- **Cinétique du solide** : $F_A = -\frac{1}{\nu}\frac{\mathrm{d}N_B}{\mathrm{d}t} = Q\frac{\partial x}{\partial t}$ avec $Q = \rho_B S/(\nu M_B)$ ; la séparation des variables conduit à $t_f = t_{0e}(x_f/e) + t_{0i}(x_f/e)^2 + t_{0c}(x_f/e)$, puis $X_B = x_f/e$ et $t_0 = t_{0e} + t_{0i} + t_{0c}$ (Q10–Q15). Doubler l'épaisseur multiplie t_0 par 3,25 dans l'exemple (Q16) ; le régime limitant est celui dont le temps caractéristique domine d'un ordre de grandeur (Q17).
- **Résolution numérique** : schéma explicite à une dimension, $C_{i,k+1} = C_{i,k} + r(C_{i+1,k} - 2C_{i,k} + C_{i-1,k})$ avec $r = D_e\Delta t/(\varepsilon\Delta x^2)$, **stable si r < 1/2** (Q25–Q26) ; conditions aux limites discrétisées avec s = D_e/(k_D Δx) et u = D_e/(k_C Δx) (Q28) ; boucle `while` avec compteur (Q29), `vect_Cprec` pour mémoriser l'instant k (Q30) ; front suivi par le bilan transitoire $R_{k+1} = R_k - \frac{D_e\Delta t}{V_{\mathrm{mol}B}\Delta x}(C_{i_{fr},k+1} - C_{i_{fr}-1,k+1})$ et `ifr = int(R/Dx)` (Q31–Q32) ; stockage tous les 100 000 pas dans `mat_C` (Q33–Q34).
- **Comparaison** : le code de tracé doit représenter la conversion X_B = R/e (et non R) et le dernier profil `mat_C[:, -1]` (Q35) ; le temps numérique 3 042 s contre 3 148 s en stationnaire valide l'hypothèse quasi stationnaire à ≈ 3,4 % près (Q36) ; profils de concentration linéaires en régime de diffusion interne limitante, nuls dans le cœur non réagi (Q37).
- **Limites** : le `sujet.txt` TPC ne contenant que la page de garde, le texte retenu est celui de l'épreuve PC5MO 2022 identique ; les figures 1 à 7 (images non OCRisées) ont été traitées par la méthode et les réponses déductibles du texte ; les schémas (Q4, Q37) sont décrits en blocs texte. La revue détaille ces limites.
