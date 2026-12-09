# CCINP TPC — Modélisation de systèmes physiques ou chimiques 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique filière TPC du concours CCINP, session 2022 (épreuve TPC5MO) : **durée 4 heures, calculatrices autorisées**, sujet de 16 pages en trois parties plus une annexe `numpy`. Thème : **« Étude d'une réaction à solide consommable »**, c'est-à-dire le **modèle à cœur rétrécissant** — une particule solide B réagit avec un fluide A (ex. UO₂ + 4 HF → UF₄ + 2 H₂O, ou 2 ZnS + 3 O₂ → 2 ZnO + 2 SO₂) ; un front de réaction progresse de la surface vers le centre à travers une couche de produit poreux, et le fluide A diffuse dans les pores de cette couche.

**Découpage et notions mobilisées** — 37 questions :

- **Partie I (Q1–Q17)** : porosité, loi de Fick, bilan de matière local sur un volume poreux (EDP de diffusion), conditions aux limites de transfert, hypothèse de régime stationnaire, analogie résistances en série, temps caractéristiques t_{0e}, t_{0i}, t_{0c}, régimes limitants, taux de conversion X_B ;
- **Partie II (Q18–Q34)** : résolution numérique en Python par **différences finies, schéma explicite** — gaz parfait, discrétisation de [0, e] en N = 30 intervalles, DL à l'ordre 1 en temps et 2 en espace, condition de stabilité r < 1/2, CL discrétisées (paramètres s et u), complétion de trois codes, bilan transitoire sur le front (équation 14), stockage périodique ;
- **Partie III (Q35–Q37)** : comparaison des deux approches — pièges d'un code de tracé, temps total numérique (30 417 663 itérations), profils de concentration.

**Difficulté et gestion du temps** : 4 h pour 37 questions, soit environ 6 minutes par question. La partie I est très guidée (les résultats intermédiaires sont donnés dans l'énoncé) : elle rapporte des points sûrs et rapides (Q1, Q6, Q10, Q13, Q15–Q17). La partie II est le cœur informatique : bien lire le tableau 1 de correspondance symboles/objets Python, poser Dx et r avant d'écrire les boucles, et ne pas oublier la recopie `vect_Cprec = vect_C.copy()`. Questions à ne pas manquer : Q18–Q19 (calculs numériques directs), Q25–Q28 (schéma et stabilité), Q35–Q36 (lecture critique de code).

**Limite de la source** : le `sujet.txt` de la filière TPC ne contient que la page de garde (PDF scanné, non OCRisé) ; le texte intégral retenu est celui de la même épreuve 5MO côté PC (PC5MO 2022), épreuve identique (même code 5MO — constat établi sur les sessions 2021 et 2023 où PC5MO et TPC5MO ont le même contenu page pour page). Les figures 1 à 7 (schémas, analogie électrique, graphe comparatif) sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte, avec la limite signalée (voir la revue).

## Partie I — Mise en équation du modèle à cœur rétrécissant

Cette partie établit l'EDP de diffusion de A dans la couche poreuse, puis en déduit un modèle simplifié (régime stationnaire) donnant le temps de conversion en fonction du taux de conversion. **Rappels de cours** : porosité ε = volume des pores / volume total, donc ρ_app = (1−ε)ρ_s ; loi de Fick $\vec{j} = -D\,\overrightarrow{\mathrm{grad}}\,n$ (le flux va des hautes vers les basses concentrations) ; bilan de matière sur un volume élémentaire : accumulation = entrants − sortants ; en régime stationnaire, toute dérivée temporelle est nulle, donc le flux est conservé le long du chemin.

**I.1 — Étude de la diffusion du fluide dans la couche de produit poreux.**

### Q1
> [!INDICATION]
> Comparer le volume auquel rapporte chaque masse volumique : la masse volumique apparente inclut les pores dans le volume total.

> [!INDICATION]
> Exprimer ε en fonction de ρ_s et ρ_app, puis encadrer ε entre ses valeurs extrêmes (solide plein / tout vide).

#### Solution
ρ_s rapporte la masse au volume structurel (matière seule), ρ_app au volume total (matière + pores). Le volume total étant supérieur au volume structurel :

$$\boxed{\rho_s > \rho_{\mathrm{app}}}$$

La porosité ε = 1 − ρ_app/ρ_s est une fraction volumique de vide, donc comprise entre 0 (solide plein) et 1 (tout vide) :

$$\boxed{0 \leq \varepsilon \leq 1}$$

et, numériquement :

$$\boxed{\varepsilon = 1 - \frac{1\,250}{2\,500} = 0{,}5}$$

### Q2
> [!INDICATION]
> L ≫ 2e et l ≫ 2e rendent les effets de bord négligeables : quelles sont alors les directions de variation du système ?

> [!INDICATION]
> Le problème devient 1D selon x ; utiliser la symétrie de la particule (deux faces identiques) pour réduire le domaine d'étude de [0, 2e] à [0, e].

#### Solution
Par invariance par translation selon y et z, le flux est unidirectionnel selon x (normal aux faces) et le front de réaction reste plan ; il se déplace selon x, de chaque face vers l'intérieur. La symétrie par rapport au plan médiateur (x = e) permet de restreindre l'étude à **[0, e]** : en x = 0 la face externe (conditions de transfert externe), en x = e le plan de symétrie (flux nul).

> [!METHODE]
> Dans un problème de diffusion dans une plaque mince, penser d'abord « problème 1D + symétrie » : on étudie une demi-plaque avec une condition de flux nul au plan médian.

### Q3
> [!INDICATION]
> La loi de Fick est une loi de transport diffusif : que représente chaque grandeur (flux, densité, coefficient) et quelles sont leurs unités SI ?

#### Solution
$\vec{j}_N = -D\,\overrightarrow{\mathrm{grad}}\,n$ : le flux de particules est proportionnel et **opposé** au gradient de densité — la diffusion transporte la matière des zones concentrées vers les zones diluées (homogénéisation).

- $\vec{j}_N$ : densité de flux de particules, mol·m⁻²·s⁻¹ ;
- $n$ : densité volumique de particules, mol·m⁻³ ;
- $D$ : coefficient de diffusion, m²·s⁻¹.

Le flux élémentaire à travers dS⃗ vaut dΦ = j⃗_N·dS⃗ (mol·s⁻¹).

### Q4
> [!INDICATION]
> Dessiner le volume S·dx entre x et x+dx, avec le flux entrant en x (j_N(x,t)·S) et le flux sortant en x+dx (j_N(x+dx,t)·S), tous deux dirigés selon +x.

#### Solution
```text
   j_N(x,t)·S entrants        j_N(x+dx,t)·S sortants
        -------------->+--------------------+-------------->
        x              |  volume poreux     |            x+dx
                       |  eps·S·dx de vide  |
                       +--------------------+
```

### Q5
> [!INDICATION]
> Bilan de conservation sur le volume élémentaire : entrants − sortants = accumulation. Attention : A n'occupe que le volume poreux ε·S·dx, pas le volume structurel.

> [!INDICATION]
> Passer à la limite dx → 0 (dérivée partielle de j_N selon x) et utiliser la loi de Fick pour faire apparaître la dérivée seconde de n.

#### Solution
$$\Phi(x) - \Phi(x+\mathrm{d}x) = \varepsilon\,S\,\mathrm{d}x\,\frac{\partial n}{\partial t}$$

d'où, avec j_N = −D_e ∂n/∂x, l'équation (1) :

$$\boxed{\varepsilon\,\frac{\partial n}{\partial t} = D_e\,\frac{\partial^2 n}{\partial x^2}}$$

et, avec C = n/N_A, l'équation (2) :

$$\boxed{\varepsilon\,\frac{\partial C}{\partial t} = D_e\,\frac{\partial^2 C}{\partial x^2}}$$

> [!PIEGE]
> L'erreur classique est d'oublier le ε dans le terme d'accumulation : A ne diffuse que dans les pores, le volume utile est ε·S·dx et non S·dx.

**I.2 — Établissement de l'équation de la diffusion de A dans la couche de produit poreux.**

### Q6
> [!INDICATION]
> Vérifier les unités de chaque membre des conditions (3) et (4) : montrer que ce sont des densités de flux molaire (mol·m⁻²·s⁻¹).

> [!INDICATION]
> Pour l'origine des conditions : écrire la continuité du flux de A à chaque interface, en remplaçant le flux dans la couche limite par une loi de transfert analogue à la loi de Newton en thermique, et le flux au front par une loi de réaction du premier ordre.

#### Solution
Avec la convention de flux de la Q7 (flux de A dirigé vers l'intérieur, selon +x), les conditions s'écrivent $-D_e\,\partial C/\partial x|_{x=0} = k_D(C_e - C_s)$ et $-D_e\,\partial C/\partial x|_{x_f} = k_C\,C_f$. Chaque membre a pour unité m²·s⁻¹ × mol·m⁻⁴ = m·s⁻¹ × mol·m⁻³ = **mol·m⁻²·s⁻¹** : les conditions sont homogènes (ce sont des densités de flux molaire).

Origine : en x = 0, le flux traversant la couche limite externe (loi de transfert : k_D × écart de concentration C_e − C_s, analogue à j_th = h(T_s − T_f)) égale le flux diffusif entrant dans la couche poreuse ; en x = x_f, le flux diffusif arrivant égale le flux consommé par la réaction, du premier ordre en C_f (k_C en m·s⁻¹).

### Q7
> [!INDICATION]
> Poser ∂C/∂t = 0 dans l'équation (2) : que devient la dérivée seconde ? Que peut-on dire du profil et du flux ?

#### Solution
En régime stationnaire, $\partial^2 C/\partial x^2 = 0$ : le profil est linéaire, $\partial C/\partial x$ est constant, et :

$$\boxed{F_A = -D_e\,S\,\frac{\partial C}{\partial x} = \text{constante}}$$

Le flux molaire est **uniforme dans toute la couche poreuse** (pas d'accumulation de A dans les pores).

### Q8
> [!INDICATION]
> En régime stationnaire, le profil entre 0 et x est linéaire : exprimer ∂C/∂x avec C_s = C(0) et C_x = C(x), puis conclure avec la Q7.

#### Solution
$$\frac{\partial C}{\partial x} = \frac{C_x - C_s}{x}$$

d'où :

$$\boxed{F_A = \frac{D_e\,S}{x}\,(C_s - C_x)}$$

### Q9
> [!INDICATION]
> Dans l'analogie électrique, les potentiels sont les concentrations : U_A = C_e, U_B = C_s, U_C = C_x (ou C_f au front), U_D = 0. Exprimer chaque « résistance » à partir des trois égalités de flux de l'équation (6).

> [!INDICATION]
> Le flux est le même dans les trois résistances en série : sommer les chutes de « potentiel » et écrire F_A = C_e/R_eq.

#### Solution
Les trois résistances en série sont $R_{\mathrm{tex}} = \frac{1}{k_D S}$ (couche limite), $R_{\mathrm{tint}} = \frac{x}{D_e S}$ (diffusion dans la couche poreuse), $R_r = \frac{1}{k_C S}$ (réaction au front). La loi d'Ohm analogue donne :

$$\boxed{F_A = \frac{C_e}{R_{\mathrm{eq}}}}$$

avec :

$$\boxed{R_{\mathrm{eq}} = \frac{1}{S}\left(\frac{1}{k_D} + \frac{x}{D_e} + \frac{1}{k_C}\right)}$$

> [!METHODE]
> Dès qu'un transfert comporte plusieurs étapes en série traversées par le même flux (convection externe, diffusion, réaction), penser « résistances en série » : les temps caractéristiques s'ajoutent.

**I.3 — Modèle simplifié : hypothèse du régime stationnaire pour la phase fluide.**

### Q10
> [!INDICATION]
> Pendant dt, la réaction consomme F_A·dt moles de A ; relier la quantité de B consommée à celle de A par le coefficient stœchiométrique ν, puis dériver.

#### Solution
Stœchiométrie A + νB → produits : dN_B = −ν·F_A·dt, donc :

$$\boxed{F_A = -\frac{1}{\nu}\,\frac{\mathrm{d}N_B}{\mathrm{d}t}}$$

N_B **décroît** au cours du temps (F_A > 0, donc dN_B/dt < 0), de N_B0 jusqu'à 0.

### Q11
> [!INDICATION]
> Exprimer la quantité de B restante dans la tranche [x, e] (section S, épaisseur e − x) à l'aide de ρ_B et M_B, puis dériver par rapport au temps pour faire apparaître ∂x/∂t.

#### Solution
$$N_B(x) = \frac{\rho_B\,S\,(e-x)}{M_B}$$

d'où $\mathrm{d}N_B/\mathrm{d}t = -\frac{\rho_B S}{M_B}\,\frac{\partial x}{\partial t}$, et avec la Q10 :

$$\boxed{F_A = Q\,\frac{\partial x}{\partial t}}$$

avec :

$$\boxed{Q = \frac{\rho_B\,S}{\nu\,M_B}}$$

### Q12
> [!INDICATION]
> Égaler l'expression de F_A de la Q9 (au front, x = x_f) et celle de la Q11, puis séparer les variables t et x.

> [!INDICATION]
> Intégrer entre x = 0 (t = 0) et x = x_f (t = t_f) ; identifier K = ρ_B/(ν C_e M_B) et faire apparaître t_{0e} = K e/k_D, t_{0i} = K e²/(2D_e), t_{0c} = K e/k_C.

#### Solution
$$Q\,\frac{\mathrm{d}x}{\mathrm{d}t} = \frac{C_e S}{\frac{1}{k_D} + \frac{x}{D_e} + \frac{1}{k_C}}$$

d'où :

$$\mathrm{d}t = K\left(\frac{1}{k_D} + \frac{x}{D_e} + \frac{1}{k_C}\right)\mathrm{d}x$$

avec $K = \frac{Q}{C_e S} = \frac{\rho_B}{\nu C_e M_B}$. L'intégration donne :

$$t_f = K\left(\frac{x_f}{k_D} + \frac{x_f^2}{2D_e} + \frac{x_f}{k_C}\right)$$

soit :

$$\boxed{t_f = t_{0e}\,\frac{x_f}{e} + t_{0i}\left(\frac{x_f}{e}\right)^2 + t_{0c}\,\frac{x_f}{e}}$$

### Q13
> [!INDICATION]
> Le taux de conversion est le rapport de la quantité consommée à la quantité initiale.

#### Solution
$$\boxed{X_B = \frac{N_{B0} - N_B}{N_{B0}}}$$

### Q14
> [!INDICATION]
> Exprimer X_B avec les expressions de N_B (Q11) et N_{B0} = N_B(x_f = 0) ; en déduire x_f en fonction de X_B, puis reporter dans la Q12.

#### Solution
$N_B = \frac{\rho_B S (e - x_f)}{M_B}$ et $N_{B0} = \frac{\rho_B S e}{M_B}$ donnent :

$$\boxed{X_B = \frac{x_f}{e}}$$

d'où $x_f = e X_B$, et :

$$\boxed{t_f = t_{0e}\,X_B + t_{0i}\,X_B^2 + t_{0c}\,X_B}$$

### Q15
> [!INDICATION]
> La consommation totale correspond au front arrivé au centre : x_f = e, soit X_B = 1.

#### Solution
$$\boxed{t_0 = t_{0e} + t_{0i} + t_{0c}}$$

### Q16
> [!INDICATION]
> Étudier la dépendance de chaque temps caractéristique en e : t_{0e} et t_{0c} sont en e, t_{0i} est en e². Doubler e et recalculer t_0.

#### Solution
Avec e doublé : $t_{0e}' = 120$ s, $t_{0i}' = 4 \times 300 = 1\,200$ s, $t_{0c}' = 240$ s, donc $t_0' = 1\,560$ s contre $t_0 = 480$ s :

$$\boxed{\frac{t_0'}{t_0} = \frac{1\,560}{480} = 3{,}25}$$

> [!PIEGE]
> Ne pas conclure « t_0 est multiplié par 2 » : le terme diffusif en e² domine ici, d'où un facteur 3,25 et non 4.

### Q17
> [!INDICATION]
> Le régime limitant est celui dont le temps caractéristique dépasse d'un ordre de grandeur les deux autres : écrire t_{0i} ≫ t_{0e} et t_{0i} ≫ t_{0c} et simplifier par K et e.

#### Solution
$t_{0i} \gg t_{0e}, t_{0c}$ s'écrit $\frac{e^2}{2D_e} \gg \frac{e}{k_D}$ et $\frac{e^2}{2D_e} \gg \frac{e}{k_C}$, soit :

$$\boxed{k_D \gg \frac{2D_e}{e}}$$

$$\boxed{k_C \gg \frac{2D_e}{e}}$$

#### Compléments de cours — Partie I (porosité, diffusion, modèle à cœur rétrécissant)

**Porosité et masses volumiques.** Pour un matériau poreux de masse m, de volume structurel V_s et de volume total V_tot = V_s + V_pores : ρ_s = m/V_s et ρ_app = m/V_tot, donc ρ_app = (1−ε)ρ_s avec ε = V_pores/V_tot (Q1 : ε = 0,5 ici).

**Loi de Fick et équation de la diffusion.** $\vec{j}_N = -D\,\overrightarrow{\mathrm{grad}}\,n$ ; le bilan de matière sur un volume élémentaire donne $\frac{\partial n}{\partial t} = -\overrightarrow{\mathrm{div}}\,\vec{j}_N = D\,\Delta n$. Dans un milieu poreux, seul le volume des pores ε·V contient le fluide mobile : $\varepsilon\frac{\partial C}{\partial t} = D_e\frac{\partial^2 C}{\partial x^2}$ en géométrie 1D (Q5). Le coefficient de diffusion effectif D_e intègre la porosité, la tortuosité et la section utile des pores.

**Conditions aux limites de transfert.** À une interface fluide/solide, le flux est continu. Côté couche limite externe, on écrit une loi de transfert du type Newton : flux = k_D·(C_e − C_s) (k_D en m·s⁻¹, homogène à une vitesse). Au front de réaction, la réaction de surface, supposée du premier ordre, consomme le flux arrivant : flux = k_C·C_f (Q6).

**Régime stationnaire et analogie électrique.** Si ∂C/∂t ≈ 0, l'EDP devient ∂²C/∂x² = 0 : profil linéaire, flux F_A = −D_e S ∂C/∂x uniforme (Q7–Q8). Les trois étapes (couche limite, couche poreuse d'épaisseur x, réaction) traversées par le même flux F_A se comportent comme des résistances en série : $C_e - 0 = F_A(R_{\mathrm{tex}} + R_{\mathrm{tint}} + R_r)$ avec $R_{\mathrm{tex}} = 1/(k_D S)$, $R_{\mathrm{tint}} = x/(D_e S)$, $R_r = 1/(k_C S)$ (Q9).

**Bilan sur le solide et temps caractéristiques.** Le front en x consomme, pendant dt, ν·F_A·dt moles de B (Q10) ; comme $N_B = \rho_B S(e-x)/M_B$, on obtient $F_A = Q\,\partial x/\partial t$ avec $Q = \rho_B S/(\nu M_B)$ (Q11). La séparation des variables livre $t_f = t_{0e}(x_f/e) + t_{0i}(x_f/e)^2 + t_{0c}(x_f/e)$ (Q12), puis $X_B = x_f/e$ (Q14) et $t_0 = t_{0e}+t_{0i}+t_{0c}$ (Q15). Chaque terme a une signification physique : t_{0e} transport externe, t_{0i} diffusion dans les pores (en e²), t_{0c} réaction chimique — d'où le facteur 3,25 de la Q16 quand e est doublé (les trois temps ne sont pas proportionnels à e de la même façon). Le régime limitant est celui dont le temps caractéristique domine d'un ordre de grandeur (Q17) : ici, diffusion interne si $k_D, k_C \gg 2D_e/e$.

## Partie II — Résolution numérique du problème

Cette partie vérifie numériquement (Python, différences finies, schéma explicite) la validité de l'hypothèse de régime stationnaire. **Rappels de cours** : gaz parfait, C = x·P/(R·T) ; DL à l'ordre 1 en temps, à l'ordre 2 en espace ; schéma explicite $C_{i,k+1} = C_{i,k} + r(C_{i+1,k} - 2C_{i,k} + C_{i-1,k})$, stable si r < 1/2 ; en Python, `np.zeros`, `np.linspace`, `range(1, ifr)`, et la recopie `vect_Cprec = vect_C.copy()` pour un schéma explicite (on calcule k+1 à partir de k uniquement). Données : e = 1,0·10⁻³ m, x_O₂ = 0,21, P = 2,5·10⁵ Pa, T = 1\,173,15·10³ K, M_B = 0,0975 kg·mol⁻¹, ρ_B = 4\,130 kg·m⁻³, ε = 0,5, D_e = 1,25·10⁻⁶ m²·s⁻¹, k_D = k_C = 100 m·s⁻¹, ν = 1.

### Q18
> [!INDICATION]
> Le solide ne réagit qu'avec O₂ : C_e est la concentration molaire de O₂ dans le gaz, obtenue avec la loi des gaz parfaits appliquée à la pression partielle x_O₂·P.

> [!INDICATION]
> Attention aux unités : P en Pa (2,5 bars = 2,5·10⁵ Pa), T en K (900 °C = 1173,15 K).

#### Solution
$$C_e = x_{\mathrm{O_2}}\frac{P}{R T} = 0{,}21 \times \frac{2{,}5\times 10^5}{8{,}314 \times 1\,173{,}15\times 10^3}$$

$$\boxed{C_e \approx 5{,}38\ \mathrm{mol\cdot m^{-3}}}$$

### Q19
> [!INDICATION]
> En régime stationnaire, la consommation totale (x_f = e) donne t_0 = t_{0e} + t_{0i} + t_{0c} (Q15) ; calculer K = ρ_B/(ν C_e M_B) puis les trois temps avec les données de la partie II.

#### Solution
$$K = \frac{4\,130}{1 \times 5{,}38 \times 0{,}0975} \approx 7{,}87\times 10^3$$

$$t_{0e} = t_{0c} = K\frac{e}{k_D} \approx 7{,}87\times 10^{-2}\ \mathrm{s}$$

$$t_{0i} = K\frac{e^2}{2D_e} \approx 3\,148\ \mathrm{s}$$

$$\boxed{t_0 \approx 3\,148\ \mathrm{s} \approx 3{,}15\times 10^3\ \mathrm{s}}$$

Le terme de diffusion interne domine de quatre ordres de grandeur : le régime de diffusion interne est bien limitant.

### Q20
> [!INDICATION]
> Une fonction Python qui renvoie x·P/(R·T) ; définir R = 8,314 dans la fonction et commenter les unités SI attendues en argument.

#### Solution
```python
def Cgaz(x, P, T):
    R = 8.314                    # constante des gaz parfaits, J·mol-1·K-1
    return x * P / (R * T)       # concentration molaire en mol·m-3 (P en Pa, T en K)
```

### Q21
> [!INDICATION]
> « Découper [0, e] en 30 parties » : combien de points (i de 0 à N) ? Dx = e/N ; construire vect_x avec np.linspace(0, e, N+1) ou Dx*np.arange(N+1).

#### Solution
$$\boxed{N = 30}$$

```python
Dx = e / N                              # environ 3,33·10-5 m
vect_x = np.linspace(0, e, N + 1)       # 31 abscisses de 0 à e
```

### Q22
> [!INDICATION]
> DL de C(x, t+Δt) en t à l'ordre 1, au point (x, t).

#### Solution
$$\boxed{C(x, t+\Delta t) = C(x,t) + \Delta t\,\frac{\partial C}{\partial t}\bigg|_{x,t} + o(\Delta t)}$$

### Q23
> [!INDICATION]
> Identifier C(x, t+Δt) = C_{i,k+1} et C(x,t) = C_{i,k} dans le DL de la Q22 et isoler la dérivée partielle.

#### Solution
$$\boxed{\frac{\partial C}{\partial t}\bigg|_{x_i,t_k} \approx \frac{C_{i,k+1} - C_{i,k}}{\Delta t}}$$

### Q24
> [!INDICATION]
> Quel est l'ordre du DL qui donne C_{i+1,k} − 2C_{i,k} + C_{i-1,k} comme approximation de (Δx)² ∂²C/∂x² ?

#### Solution
Les DL ont été faits **à l'ordre 2 en espace** (termes en (Δx)³ négligés).

### Q25
> [!INDICATION]
> Assembler l'équation (2), la Q23 et l'équation (10) ; isoler C_{i,k+1} et identifier le nombre sans dimension r.

#### Solution
$$\varepsilon\,\frac{C_{i,k+1} - C_{i,k}}{\Delta t} = D_e\,\frac{C_{i+1,k} - 2C_{i,k} + C_{i-1,k}}{(\Delta x)^2}$$

d'où :

$$\boxed{C_{i,k+1} = C_{i,k} + r\,(C_{i+1,k} - 2C_{i,k} + C_{i-1,k})}$$

avec :

$$\boxed{r = \frac{D_e\,\Delta t}{\varepsilon\,(\Delta x)^2}}$$

> [!METHODE]
> Schéma explicite de l'équation de diffusion 1D : toujours écrire r = D·Δt/(ε·Δx²) et vérifier r < 1/2 avant de lancer le calcul.

### Q26
> [!INDICATION]
> Isoler Δt dans r < 1/2 et faire l'application numérique avec ε = 0,5, Dx = 3,33·10⁻⁵ m, D_e = 1,25·10⁻⁶ m²·s⁻¹.

#### Solution
$$\Delta t < \frac{\varepsilon\,(\Delta x)^2}{2D_e} = \frac{0{,}5 \times (3{,}33\times 10^{-5})^2}{2{,}5\times 10^{-6}}$$

$$\boxed{\Delta t < 2{,}2\times 10^{-4}\ \mathrm{s}}$$

(Δt = 1,00·10⁻⁴ s convient.)

### Q27
> [!INDICATION]
> Nombre d'itérations = durée totale de la simulation / pas de temps, avec t_0 ≈ 3,15·10³ s.

#### Solution
$$\boxed{I_{\mathrm{Max}} \approx \frac{3{,}15\times 10^3}{1{,}00\times 10^{-4}} = 3{,}15\times 10^7\ \text{itérations}}$$

### Q28
> [!INDICATION]
> Discrétiser chaque condition aux limites avec une dérivée première décentrée : en x=0 avec (C_{1,k} − C_{0,k})/Δx, en x=x_f avec (C_{i_fr,k} − C_{i_fr−1,k})/Δx ; résoudre en C_{0,k} et C_{i_fr,k} pour retrouver les formes (12) et (13).

#### Solution
En x = 0 : $C_{0,k} = \frac{C_e + s\,C_{1,k}}{1+s}$ avec :

$$\boxed{s = \frac{D_e}{k_D\,\Delta x} \approx 3{,}75\times 10^{-4}}$$

En x = x_f : $C_{i_{fr},k} = \frac{u}{1+u}\,C_{i_{fr}-1,k}$ avec :

$$\boxed{u = \frac{D_e}{k_C\,\Delta x} \approx 3{,}75\times 10^{-4}}$$

### Q29
> [!INDICATION]
> Une boucle `while compteur < ItMax` avec initialisation de ItMax et de compteur à 0, et incrémentation `compteur = compteur + 1` en fin de boucle.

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
> [!INDICATION]
> Le schéma est explicite : C à k+1 se calcule uniquement avec C à k, donc avec vect_Cprec. Quels indices manquent : [1] après s, la boucle range(1, ifr), et [i+1], [i], [i−1] dans la récurrence, [ifr−1] à la ligne 14.

> [!INDICATION]
> Ligne 17 : recopier vect_C dans vect_Cprec pour l'itération suivante (vect_Cprec = vect_C.copy()). Quel est le rôle de vect_Cprec ?

#### Solution
```python
vect_C = np.zeros(len(vect_x))
vect_Cprec = np.zeros(len(vect_x))

# Pour i = 0
vect_C[0] = (Ce + s * vect_Cprec[1]) / (1 + s)

# Pour i de 1 à ifr - 1
for i in range(1, ifr):
    vect_C[i] = r * vect_Cprec[i+1] + (1 - 2*r) * vect_Cprec[i] + r * vect_Cprec[i-1]

# Pour i = ifr
vect_C[ifr] = u / (1 + u) * vect_Cprec[ifr-1]

# Stockage pour l'itération suivante
vect_Cprec = vect_C.copy()
```

`vect_Cprec` mémorise les concentrations à l'instant k : le calcul de l'instant k+1 n'utilise que ces valeurs (schéma explicite), puis on recopie.

> [!PIEGE]
> Sans la recopie (ligne 17), on calculerait k+1 à partir de k+1 en cours de remplissage : résultat faux. C'est l'erreur la plus fréquente sur ce type de schéma.

### Q31
> [!INDICATION]
> Isoler R_{k+1} dans l'équation (14) ; le code s'insère dans la boucle du code 1, après le calcul des concentrations à k+1 (fin du code 2), avant l'incrémentation. VmolB = M_B/ρ_B.

#### Solution
$$R_{k+1} = R_k - \frac{D_e\,\Delta t}{V_{\mathrm{mol}B}\,\Delta x}\,(C_{i_{fr},k+1} - C_{i_{fr}-1,k+1})$$

```python
R = R - (De * Dt / (VmolB * Dx)) * (vect_C[ifr] - vect_C[ifr-1])
```

avec $V_{\mathrm{mol}B} = M_B/\rho_B \approx 2{,}36\times 10^{-5}\ \mathrm{m^3\cdot mol^{-1}}$. Le gradient étant négatif, R augmente : le front progresse vers le centre.

### Q32
> [!INDICATION]
> L'indice du front est la partie entière de R/Δx.

#### Solution
```python
ifr = int(R / Dx)
```

### Q33
> [!INDICATION]
> On enregistre toutes les 100 000 itérations : combien d'instants enregistrés au total (ItMax ≈ 3,15·10⁷) ? mat_C a une ligne par instant et une colonne par abscisse ; vect_t et vect_R ont une valeur par instant.

#### Solution
Nombre d'enregistrements ≈ ItMax/10⁵ + 1 ≈ 316 :

- `mat_C` : dimension **(ItMax//100000 + 1) × (N+1)** ≈ 316 × 31 ;
- `vect_t` : dimension **ItMax//100000 + 1** ;
- `vect_R` : dimension **ItMax//100000 + 1**.

### Q34
> [!INDICATION]
> Tester si le compteur est un multiple de 100 000 (opérateur %), puis stocker à la ligne compteur//100000 : mat_C[compteur//100000, :] = vect_C, vect_t[compteur//100000] = compteur*Dt, vect_R[compteur//100000] = ifr*Dx. Initialiser mat_C et vect_t avec np.zeros.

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

#### Compléments de cours — Partie II (différences finies, schéma explicite)

**Concentration d'un gaz parfait.** C_tot = P/(R·T) ; la concentration d'une espèce de fraction molaire x vaut C = x·P/(R·T) (Q18 : C_e ≈ 5,38 mol·m⁻³ pour O₂ à 2,5 bars et 1173 K). La fonction `Cgaz(x, P, T)` (Q20) ne fait que ce calcul en unités SI.

**Discrétisation.** On découpe [0, e] en N = 30 intervalles : N+1 = 31 points, Dx = e/N ≈ 3,33·10⁻⁵ m, `vect_x = np.linspace(0, e, N+1)` (Q21). En temps, t_k = k·Δt, 0 ≤ k ≤ ItMax. Les DL donnent (Q22–Q24) : $\partial C/\partial t|_{x_i,t_k} \approx (C_{i,k+1}-C_{i,k})/\Delta t$ (ordre 1 en temps) et $\partial^2 C/\partial x^2|_{x_i,t_k} \approx (C_{i+1,k} - 2C_{i,k} + C_{i-1,k})/(\Delta x)^2$ (ordre 2 en espace).

**Schéma explicite et stabilité.** L'EDP (2) discrétisée donne $C_{i,k+1} = C_{i,k} + r(C_{i+1,k} - 2C_{i,k} + C_{i-1,k})$ avec $r = D_e\Delta t/(\varepsilon\Delta x^2)$ (Q25). Le schéma explicite est **conditionnellement stable** : il faut r < 1/2, soit $\Delta t < \varepsilon\Delta x^2/(2D_e) \approx 2{,}2\times10^{-4}$ s (Q26) ; d'où ItMax ≈ t_0/Δt ≈ 3,15×10⁷ itérations (Q27).

**Conditions aux limites discrétisées.** En x = 0 et au front, on n'applique pas la récurrence (11) : on discrétise les CL (3) et (4), ce qui donne $C_{0,k} = (C_e + s C_{1,k})/(1+s)$ et $C_{i_{fr},k} = \frac{u}{1+u}C_{i_{fr}-1,k}$ avec $s = D_e/(k_D\Delta x)$ et $u = D_e/(k_C\Delta x)$ (Q28, valeurs ≈ 3,75×10⁻⁴). Numériquement, s et u ≪ 1, donc C_0 ≈ C_e et C_{i_fr} ≈ 0 : on retrouve les valeurs limites du régime de diffusion interne.

**Structure du programme.** Boucle `while compteur < ItMax` avec incrémentation (Q29) ; à chaque pas : calcul de l'indice du front ifr, calcul des concentrations (code 2 : CL en 0, récurrence pour 1 ≤ i ≤ ifr−1, CL au front), recopie `vect_Cprec = vect_C.copy()` indispensable car le schéma est explicite (Q30) ; mise à jour du front par le bilan transitoire (14) : $R_{k+1} = R_k - \frac{D_e\Delta t}{V_{\mathrm{mol}B}\Delta x}(C_{i_{fr},k+1}-C_{i_{fr}-1,k+1})$ (Q31), puis `ifr = int(R/Dx)` (Q32). Comme le nombre d'itérations est énorme, on ne stocke que tous les 100 000 pas : `mat_C` (profils, dimension (ItMax//100000+1) × (N+1)), `vect_t` (dates) et `vect_R` (positions du front), de dimension ItMax//100000+1 (Q33–Q34).

**Pièges usuels en Python.** Angles et unités (ici tout est en SI) ; oublier la recopie vect_Cprec ; confondre indice i et ifr ; utiliser `=` au lieu de `==` dans le test de stockage ; tracer vect_R (une position en m) au lieu de la conversion X_B = R/e.

## Partie III — Comparaison entre les deux modèles

**Rappel** : la figure 7 compare les taux de conversion X_B(t) obtenus par le modèle stationnaire (partie I) et par la résolution de l'EDP (partie II) ; la résolution EDP prédit une consommation totale après 30 417 663 itérations.

### Q35
> [!INDICATION]
> Ligne 5 : que représente vect_R (position du front, en m) et que demande l'axe des ordonnées (« conversion du solide ») ? Comment passer de R à X_B pour une plaque ?

> [!INDICATION]
> Ligne 12 : combien de profils mat_C contient-elle réellement (stockage tous les 100 000 pas) ? Quel indice atteint le dernier profil enregistré ?

#### Solution
- **Ligne 5** : on trace la position du front R au lieu de la conversion ; pour la plaque, X_B = x_f/e = R/e, donc `pl.plot(vect_t[:], vect_R[:]/e)`.
- **Ligne 12** : l'indice ItMax (≈ 3×10⁷) dépasse le nombre de profils stockés (≈ 316) → IndexError ; il faut le dernier profil : `pl.plot(vect_x, mat_C[:, -1])`.

> [!PIEGE]
> Toujours confronter les unités tracées aux libellés des axes, et les indices d'une matrice « décimée » à sa dimension réelle.

### Q36
> [!INDICATION]
> Convertir le nombre d'itérations en secondes (Dt = 1,00·10⁻⁴ s), arrondir à la seconde ; comparer à la valeur du modèle stationnaire de la Q19 et conclure sur l'hypothèse quasi stationnaire.

#### Solution
$$t_0 = 30\,417\,663 \times 1{,}00\times 10^{-4}\ \mathrm{s} = 3\,041{,}77\ \mathrm{s}$$

$$\boxed{t_0 \approx 3\,042\ \mathrm{s}}$$

Le modèle stationnaire donnait ≈ 3 148 s : écart relatif ≈ 3,4 %. **Les deux modèles s'accordent à ~3 % près : l'hypothèse de régime quasi stationnaire pour le gaz est validée.**

### Q37
> [!INDICATION]
> En régime de diffusion interne limitante, quelles sont les valeurs de C_s et C_f (comparer k_D et k_C à D_e/x_f) ? En régime stationnaire, quelle est la forme du profil dans la couche poreuse ?

> [!INDICATION]
> Trois cas : x_f = 0 (pas de couche poreuse), 0 < x_f < e (couche poreuse + cœur non réagi), x_f = e (particule totalement réagie). Où vaut C = 0 ?

#### Solution
k_D = k_C = 100 m·s⁻¹ ≫ D_e/e = 1,25·10⁻³ m·s⁻¹, donc C_s ≈ C_e et C_f ≈ 0 ; le profil est linéaire dans la couche poreuse (flux uniforme) et nul dans le cœur non réagi :

```text
C
Ce |*--\   profil 3 (xf = e)        *--\  profil 2 (0 < xf < e)
   |    \                            |   \________*--*--*--*--*--
   |     \  profil lineaire          |   xf          |           e --> x
   |      \ de Ce a ~0               |               +-- C = 0 sur [xf, e]
   |       xf                e --> x
   +-- profil 1 (xf = 0) : C = 0 sur [0, e], avec Cs < Ce en x = 0
```

- **non réagie** : C = 0 sur [0, e] (pas de couche poreuse) ;
- **partiellement réagie** : linéaire de C_s ≈ C_e en 0 à C_f ≈ 0 en x_f, puis 0 sur [x_f, e] ;
- **totalement réagie** (x_f = e) : linéaire de C_s ≈ C_e en 0 à C_f ≈ 0 en e.

## Bilan

**Méthodes à retenir**

- Porosité ε = 1 − ρ_app/ρ_s ; loi de Fick ; bilan sur volume élémentaire poreux (le ε va dans l'accumulation) → EDP $\varepsilon\partial C/\partial t = D_e\partial^2 C/\partial x^2$ (Q1–Q5).
- Conditions aux limites de transfert : continuité des flux, analogie loi de Newton (k_D en couche limite, k_C au front, unités m·s⁻¹) (Q6).
- Régime stationnaire = profil linéaire + flux uniforme + **résistances en série** $R_{\mathrm{eq}} = (1/k_D + x/D_e + 1/k_C)/S$, $F_A = C_e/R_{\mathrm{eq}}$ (Q7–Q9).
- Cinétique du cœur rétrécissant : $F_A = -\frac{1}{\nu}\frac{\mathrm{d}N_B}{\mathrm{d}t} = Q\frac{\partial x}{\partial t}$, $Q = \rho_B S/(\nu M_B)$ ; séparation des variables → $t_f = t_{0e}(x_f/e) + t_{0i}(x_f/e)^2 + t_{0c}(x_f/e)$, $X_B = x_f/e$, $t_0 = t_{0e}+t_{0i}+t_{0c}$ (Q10–Q15). Le régime limitant est celui dont le temps caractéristique domine d'un ordre de grandeur (Q17).
- Numérique : schéma explicite 1D, $r = D_e\Delta t/(\varepsilon\Delta x^2) < 1/2$ ; CL discrétisées (s = D_e/(k_D Δx), u = D_e/(k_C Δx)) ; boucle avec compteur, `vect_Cprec = vect_C.copy()` indispensable ; front suivi par bilan transitoire, `ifr = int(R/Dx)` ; stockage décimé dans mat_C/vect_t/vect_R (Q21–Q34).
- Comparaison : conversion X_B = R/e (pas R), dernier profil `mat_C[:, -1]` ; accord stationnaire/EDP à ~3,4 % → hypothèse quasi stationnaire validée ; profils linéaires en diffusion interne limitante (Q35–Q37).

**Pré-requis à revoir** : loi de Fick et bilan de matière local, gaz parfait, développements limités et différences finies (schéma explicite, condition de stabilité), conditions aux limites de transfert, résolution d'équations différentielles à variables séparées, bases de Python/numpy (`zeros`, `linspace`, `range`, recopie de tableau).

**Questions classiques transposables** : Q5 (bilan avec porosité), Q9 (résistances en série), Q12/Q14 (temps caractéristiques et X_B), Q16 (scaling en taille), Q25–Q26 (schéma explicite et stabilité), Q30 (rôle de vect_Cprec), Q35 (lecture critique de code de tracé), Q36 (validation d'hypothèse par comparaison de deux modèles).

**Grandeurs numériques de référence** : ε = 0,5 ; C_e ≈ 5,38 mol·m⁻³ ; K ≈ 7,87×10³ ; t_{0e} = t_{0c} ≈ 7,87×10⁻² s ; t_{0i} ≈ 3 148 s ; t_0 ≈ 3 148 s (stationnaire) vs 3 042 s (EDP) ; facteur Q16 = 3,25 ; Dt < 2,2×10⁻⁴ s ; ItMax ≈ 3,15×10⁷ ; s = u ≈ 3,75×10⁻⁴ ; V_molB ≈ 2,36×10⁻⁵ m³·mol⁻¹.

**Limites** : le `sujet.txt` TPC ne contenant que la page de garde, le texte retenu est celui de l'épreuve PC5MO 2022 identique (même code 5MO) ; les figures 1 à 7 étant des images non OCRisées, les schémas demandés (Q4, Q37) sont décrits en blocs texte et les réponses déduites du texte ; la revue détaille ces limites.
