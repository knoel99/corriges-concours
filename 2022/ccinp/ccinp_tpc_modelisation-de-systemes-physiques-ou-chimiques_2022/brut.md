# CCINP TPC — Modélisation de systèmes physiques ou chimiques 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6054aa23e57c598677af6a6bd9823f705cd41bb6#diff-cd6f8786ce134b29cde19409945e5c472a630f408d9ed0441712c2a9599bcd7d) |

## Présentation du sujet

Épreuve spécifique filière TPC du concours CCINP, session 2022 (épreuve TPC5MO, durée 4 h, calculatrices autorisées). Le sujet s'intitule « Étude d'une réaction à solide consommable » et porte sur le **modèle à cœur rétrécissant** appliqué à une réaction entre un fluide A et un solide B (exemples : UO₂ + 4 HF → UF₄ + 2 H₂O, ou 2 ZnS + 3 O₂ → 2 ZnO + 2 SO₂) : un front de réaction se déplace de la surface de la particule vers son centre à travers une couche de produit solide poreux, et le fluide réactif diffuse dans les pores de cette couche.

Le sujet (16 pages) comporte **trois parties et 37 questions**, plus une annexe présentant la bibliothèque `numpy` de Python (partie II) :

- **Partie I (Q1–Q15)** : mise en équation du modèle — porosité du produit, loi de Fick, bilan de matière sur un volume élémentaire poreux (équation de diffusion), conditions aux limites (couche limite externe et réaction au front), hypothèse de régime stationnaire pour le fluide, analogie électrique (résistances en série), temps caractéristiques et régimes limitants.
- **Partie II (Q16–Q33)** : résolution numérique en Python par **différences finies avec schéma explicite** de l'équation de diffusion — concentration d'un gaz parfait, discrétisation spatiale et temporelle, développements limités, condition de stabilité, conditions aux limites discrétisées, complétion de codes, bilan de matière transitoire sur le solide pour suivre le front, stockage périodique des résultats.
- **Partie III (Q34–Q37)** : comparaison des deux modèles — tri des données par date, temps total de consommation numérique, profils de concentration.

## Partie I — Mise en équation du modèle à cœur rétrécissant

**I.1 — Étude de la diffusion du fluide dans la couche de produit poreux.** On modélise la particule par un parallélépipède d'épaisseur 2e réagissant par ses deux faces de surface $S = Lh$ ; dans le repère de la figure 4, x = 0 est la face externe et x = e le plan médiateur.

### Q1
#### Solution
La masse volumique structurelle $\rho_s$ rapporte la masse au seul volume de matière (volume structurel), tandis que la masse volumique apparente $\rho_{\mathrm{app}}$ rapporte la même masse au volume total incluant les pores. Le volume total étant supérieur au volume structurel :

$$\boxed{\rho_s > \rho_{\mathrm{app}}}$$

La porosité ε (fraction volumique de vide) est comprise entre 0 (solide plein, $\rho_{\mathrm{app}}=\rho_s$) et 1 (tout le volume est du vide) :

$$\boxed{0 \leq \varepsilon \leq 1}$$

Avec $\varepsilon=1-\rho_{\mathrm{app}}/\rho_s$ :

$$\boxed{\varepsilon = 1 - \frac{1\,250}{2\,500} = 0{,}5}$$

### Q2
#### Solution
L'hypothèse $L,h \gg 2e$ rend négligeables les effets de bord : le système est **invariant par translation selon y et z**, donc $\vec j_N(x,y,z,t)\simeq\vec j_N(x,t)$, le flux de matière est **unidirectionnel selon x** (normal aux deux faces) et le front de réaction reste **plan** ; il se déplace selon x, de chaque face vers l'intérieur de la particule.

Par symétrie par rapport au plan médiateur (x = e), les deux moitiés de la particule jouent des rôles identiques et le flux y est nul : on peut restreindre l'étude à l'intervalle **[0, e]**, avec une condition de symétrie (flux nul) en x = e.

**I.2 — Établissement de l'équation de la diffusion de A dans la couche de produit poreux.**

### Q3
#### Solution
La loi de Fick $\vec{j}_N = -D\,\overrightarrow{\mathrm{grad}}\,n$ exprime que la **densité de flux de diffusion est proportionnelle et opposée au gradient de densité de particules** : la matière diffuse des zones de forte concentration vers les zones de faible concentration, ce qui tend à homogénéiser le milieu.

- $\vec{j}_N(x,t)$ désigne la densité de flux de particules, en $\mathrm{m^{-2}\,s^{-1}}$.
- $n(x,t)$ est le nombre de particules par unité de volume de fluide, en $\mathrm{m^{-3}}$.
- $D$ est le coefficient de diffusion, en $\mathrm{m^2\,s^{-1}}$.
- $\overrightarrow{\mathrm{grad}}\,n$ est le gradient de $n$, en $\mathrm{m^{-4}}$.

Le flux élémentaire $\mathrm{d}\Phi = \vec{j}_N \cdot \mathrm{d}\vec{S}$ s'exprime en $\mathrm{s^{-1}}$ (particules par seconde).

### Q4
#### Solution
Dans la vue de profil de la figure 3c, les deux vecteurs $\vec j_N$ sont orientés selon $+x$.

```text
                       x                  x + dx
             ──────────┬────────────────────┬──────────
                       │       pores        │
         j_N(x,t) ────→│                    │────→ j_N(x+dx,t)
                       ├────────────────────┤
                       │  structure solide  │
             ──────────┴────────────────────┴──────────
```

On note $j_N$ la composante suivant $x$ de la densité de flux moyenne rapportée à la section totale $S$.

Le flux entrant est $\Phi(x) = j_N(x,t)\,S$ et le flux sortant est $\Phi(x+\mathrm{d}x) = j_N(x+\mathrm{d}x,t)\,S$.

### Q5
#### Solution
Bilan de matière (conservation du nombre de molécules de A) sur le volume élémentaire : ce qui entre en x moins ce qui sort en x + dx sert à accumuler A dans le volume **poreux** ε·S·dx (A ne diffuse que dans les pores) :

$$\Phi(x) - \Phi(x+\mathrm{d}x) = \varepsilon\,S\,\mathrm{d}x\,\frac{\partial n}{\partial t}$$

En divisant par $S\,\mathrm{d}x$ et en faisant tendre $\mathrm{d}x$ vers zéro, on obtient

$$\varepsilon\,\frac{\partial n}{\partial t}=-\frac{\partial j_N}{\partial x}.$$

Dans la représentation de la figure 3c, pour des pores rectilignes parallèles à $x$, le flux à travers la section ouverte $\varepsilon S$ vaut $-D\,\varepsilon S\,\partial n/\partial x$. Rapporté à la section totale, il donne $j_N=-\varepsilon D\,\partial n/\partial x$.

Plus généralement, on écrit $j_N=-D_e\,\partial n/\partial x$, où $D_e$ tient compte de la porosité et de la géométrie des pores. Ce coefficient étant supposé constant, on obtient

$$\boxed{\varepsilon\,\frac{\partial n}{\partial t} = D_e\,\frac{\partial^2 n}{\partial x^2}}$$

En divisant par la constante d'Avogadro $N_A$, on retrouve pour $C=n/N_A$ l'équation (1) du sujet

$$\boxed{\varepsilon\,\frac{\partial C}{\partial t} = D_e\,\frac{\partial^2 C}{\partial x^2}}$$

**Signe des conditions aux limites.** Les équations (2) et (3) imprimées portent $+D_e\,\partial C/\partial x$. Or $C$ décroît vers le front et le flux entrant est positif selon $+x$. Pour respecter la loi de Fick et les relations (4) et (5), on retient donc

$$-D_e\,\frac{\partial C}{\partial x}\Big|_{x=0} = k_D\,(C_e - C_s)$$

$$-D_e\,\frac{\partial C}{\partial x}\Big|_{x=x_f} = k_C\,C_f$$

### Q6
#### Solution
**Homogénéité.** Le signe du flux n'affecte pas les dimensions. Pour (2), en $x=0$, les unités des deux membres sont les suivantes.

- membre de gauche : $[D_e] \times [\partial C/\partial x] = \mathrm{m^2\,s^{-1}} \times \mathrm{mol\,m^{-4}} = \mathrm{mol\,m^{-2}\,s^{-1}}$ ;
- membre de droite : $[k_D] \times [C] = \mathrm{m\,s^{-1}} \times \mathrm{mol\,m^{-3}} = \mathrm{mol\,m^{-2}\,s^{-1}}$.

Les deux membres sont bien des **densités de flux molaire** (mol·m⁻²·s⁻¹) : la condition est homogène. Il en est de même pour la condition en $x=x_f$ avec $k_C C_f$.

**Origine des conditions.** Elles expriment la **continuité du flux de A** aux deux interfaces, par analogie avec la loi de Newton en thermique ($\vec{j}_{\mathrm{th}} = h\,(T_s - T_f)\,\vec{n}$) :

- en x = 0, le flux traversant la couche limite externe (loi de transfert de matière : flux = $k_D(C_e-C_s)$) égale le flux diffusif entrant dans la couche poreuse ;
- en $x=x_f$, le flux diffusif arrivant au front égale le flux consommé par la réaction chimique, supposée du premier ordre par rapport à $C_f$ (flux = $k_C C_f$, $k_C$ en m·s⁻¹).

**I.3 — Modèle simplifié : hypothèse du régime stationnaire pour la phase fluide.**

### Q7
#### Solution
En régime stationnaire, $\partial C/\partial t = 0$, donc l'équation (1) donne $\partial^2 C/\partial x^2 = 0$ : le profil de concentration est **linéaire** et $\partial C/\partial x$ est constant dans la couche poreuse.

D’après la loi de Fick, la densité de flux molaire $-D_e\,\partial C/\partial x$ est uniforme sur la section $S$ orientée vers les $x$ croissants. Son intégrale sur cette section donne la relation (4).

$$\boxed{F_A = -D_e\,S\,\frac{\partial C}{\partial x}}$$

Comme $\partial C/\partial x$ est indépendant de x, **$F_A$ est uniforme (constant) dans toute la couche de produit poreux** : il n'y a pas d'accumulation de A dans les pores.

### Q8
#### Solution
À position du front fixée, $F_A$ est indépendant de l'abscisse. En séparant les variables dans (4), puis en intégrant de $0$ à $x$, on obtient

$$F_A\int_0^x\mathrm{d}u=-D_e S\int_{C_s}^{C_x}\mathrm{d}C.$$

Ainsi $F_A x=D_e S(C_s-C_x)$. Pour $0<x\leq x_f$, il vient

$$\boxed{F_A = \frac{D_e\,S}{x}\,(C_s - C_x)}$$

### Q9
#### Solution
Dans la figure 5, les concentrations successives sont $C_e$, $C_s$, $C_f=C(x_f)$ et $0$. Les trois résistances de (5) sont

- $R_{\mathrm{cl}}=1/(k_D S)$ pour la couche limite,
- $R_{\mathrm{sp}}=x_f/(D_e S)$ pour la couche poreuse,
- $R_{\mathrm{f}}=1/(k_C S)$ pour la réaction au front.

En additionnant les trois différences de concentration, on obtient $C_e=F_A(R_{\mathrm{cl}}+R_{\mathrm{sp}}+R_{\mathrm{f}})$. Ainsi

$$\boxed{F_A = \frac{C_e}{R_{\mathrm{eq}}}}$$

avec

$$\boxed{R_{\mathrm{eq}} = \frac{1}{S}\left(\frac{1}{k_D} + \frac{x_f}{D_e} + \frac{1}{k_C}\right)}$$

### Q10
#### Solution
Pendant la durée $\mathrm{d}t$, le front consomme $F_A\,\mathrm{d}t$ moles de A. D'après la stœchiométrie $\mathrm{A}+\nu\mathrm{B}\to\text{produits}$, la quantité de B consommée vaut $-\mathrm{d}N_B=\nu F_A\,\mathrm{d}t$. Ainsi

$$\boxed{F_A = -\frac{1}{\nu}\,\frac{\mathrm{d}N_B}{\mathrm{d}t}}$$

Comme $F_A>0$ et ν > 0, **$N_B$ décroît au cours du temps** ($\mathrm{d}N_B/\mathrm{d}t<0$), de $N_{B0}$ jusqu'à 0.

### Q11
#### Solution
Pour $x_f\leq x\leq e$, la tranche de solide B comprise entre $x$ et $e$ a pour volume $S(e-x)$. En divisant sa masse par $M_B$, on obtient

$$\boxed{N_B(x) = \frac{\rho_B\,S\,(e - x)}{M_B}}$$

La quantité totale de B restante dans la demi-plaque est $N_B(x_f(t))$. Sa dérivée par rapport au temps vaut

$$\frac{\mathrm{d}N_B}{\mathrm{d}t}=-\frac{\rho_B S}{M_B}\,\frac{\mathrm{d}x_f}{\mathrm{d}t}.$$

En notant $x=x_f(t)$ dans la relation de la Q10, on obtient

$$\boxed{F_A = Q\,\frac{\mathrm{d}x}{\mathrm{d}t}}$$

avec :

$$\boxed{Q = \frac{\rho_B\,S}{\nu\,M_B}}$$

(Q en mol·m⁻¹.)

### Q12
#### Solution
En égalant l'expression de la Q9 (à l'abscisse du front $x=x_f$) et celle de la Q11 :

$$Q\,\frac{\mathrm{d}x}{\mathrm{d}t} = \frac{C_e\,S}{\dfrac{1}{k_D} + \dfrac{x}{D_e} + \dfrac{1}{k_C}}$$

Les variables se séparent :

$$\mathrm{d}t = K\left(\frac{1}{k_D} + \frac{x}{D_e} + \frac{1}{k_C}\right)\mathrm{d}x$$

avec :

$$K = \frac{Q}{C_e\,S} = \frac{\rho_B}{\nu\,C_e\,M_B}$$

Intégration de t = 0 (front en x = 0) à $t=t_f$ (front en $x=x_f$) :

$$t_f = K\left(\frac{x_f}{k_D} + \frac{x_f^2}{2D_e} + \frac{x_f}{k_C}\right)$$

Avec $t_{0e} = K\frac{e}{k_D}$, $t_{0i} = K\frac{e^2}{2D_e}$, $t_{0c} = K\frac{e}{k_C}$, on obtient

$$\boxed{t_f = t_{0e}\,\frac{x_f}{e} + t_{0i}\left(\frac{x_f}{e}\right)^2 + t_{0c}\,\frac{x_f}{e}}$$

### Q13
#### Solution
La consommation totale correspond à $x_f=e$. La Q12 donne alors

$$\boxed{t_0 = t_{0e} + t_{0i} + t_{0c}}$$

### Q14
#### Solution
Pour la première épaisseur, la Q13 donne

$$\boxed{t_{01}=(60{,}0+300+120)\,\mathrm{s}=480\,\mathrm{s}}$$

Les temps $t_{0e}$ et $t_{0c}$ sont proportionnels à $e$, et $t_{0i}$ est proportionnel à $e^2$. Si $e_2=2e_1$, on obtient

- $t_{0e}' = 2 \times 60 = 120$ s ;
- $t_{0i}' = 4 \times 300 = 1\,200$ s ;
- $t_{0c}' = 2 \times 120 = 240$ s.

$$\boxed{t_{02}=(120+1\,200+240)\,\mathrm{s}=1\,560\,\mathrm{s}}$$

Le rapport $t_{02}/t_{01}$ vaut donc $3{,}25$.

### Q15
#### Solution
Le régime de diffusion interne est limitant lorsque $t_{0i} \gg t_{0e}$ et $t_{0i} \gg t_{0c}$, soit $\frac{K e^2}{2D_e} \gg \frac{K e}{k_D}$ et $\frac{K e^2}{2D_e} \gg \frac{K e}{k_C}$, ce qui donne :

$$\boxed{k_D \gg \frac{2D_e}{e}}$$

$$\boxed{k_C \gg \frac{2D_e}{e}}$$

(c'est-à-dire $k_D e\gg 2D_e$ et $k_C e\gg 2D_e$ : les transferts externe et réactionnel sont très rapides devant la diffusion dans les pores).

## Partie II — Résolution numérique du problème

On reprend les données du code Python 1. La demi-épaisseur vaut $e=1{,}00\times10^{-3}\,\mathrm{m}$, la porosité $\varepsilon=0{,}500$ et le coefficient de diffusion effectif $D_e=1{,}25\times10^{-6}\,\mathrm{m^2\,s^{-1}}$. Les constantes de transfert et de réaction valent $k_D=k_C=100\,\mathrm{m\,s^{-1}}$.

Le solide est caractérisé par $M_B=0{,}0975\,\mathrm{kg\,mol^{-1}}$, $\rho_B=4\,130\,\mathrm{kg\,m^{-3}}$ et $\nu=1$. Le code fixe $R=8{,}31\,\mathrm{J\,mol^{-1}\,K^{-1}}$ et $T=(900+273)\,\mathrm{K}$. Les variables du préambule sont globales et NumPy est importé sous le nom `np`.

### Q16
#### Solution
Le fluide A réactif est le dioxygène. Pour un gaz parfait, la concentration molaire totale vaut $P/(RT)$. On la multiplie par la fraction molaire de dioxygène.

$$C_e=x_{\mathrm{O}_2}\,\frac{P}{R\,T}=0{,}210\times\frac{2{,}50\times10^5}{8{,}31\times1\,173}$$

$$\boxed{C_e\approx 5{,}39\ \mathrm{mol\cdot m^{-3}}}$$

### Q17
#### Solution
```python
def Cgaz(x, P, T):
    return x * P / (R * T)       # concentration molaire, mol·m-3 (P en Pa, T en K)
```

### Q18
#### Solution
Les deux longueurs à comparer à $e$ sont ici égales puisque $k_D=k_C$.

$$\frac{2D_e}{k_D}=\frac{2D_e}{k_C}=2{,}50\times10^{-8}\,\mathrm{m}$$

La demi-épaisseur $e$ est $4{,}00\times10^4$ fois plus grande que chacune de ces longueurs. Les deux inégalités de la Q15 sont vérifiées. **Le transport interne est bien limitant.**

### Q19
#### Solution
D'après les Q12, Q13 et Q18, on peut négliger $t_{0e}$ et $t_{0c}$ devant $t_{0i}$. Avec la valeur imposée $K=7{,}86\times10^3$, on trouve

$$t_{0i}=K\frac{e^2}{2D_e}=7{,}86\times10^3\,\frac{(1{,}00\times10^{-3})^2}{2\times1{,}25\times10^{-6}}\ \mathrm{s}$$

$$\boxed{t_0\simeq t_{0i}=3\,144\ \mathrm{s}}$$

Les Q26 et Q36 donnent directement la valeur approchée $3{,}15\times10^3\ \mathrm{s}$ pour la suite.

### Q20
#### Solution
L'intervalle $[0,e]$ découpé en 30 parties comporte **N = 30** intervalles, donc 31 points (indices de 0 à $N$).

```python
N = 30
Dx = e / N                              # pas d'espace, environ 3,33·10-5 m
vec_x = np.linspace(0, e, N + 1)       # abscisses x_i, de 0 à e
```

On a $\Delta x=e/N\simeq3{,}33\times10^{-5}\,\mathrm{m}$.

### Q21
#### Solution
Développement limité à l'ordre 1 en temps au voisinage de (x, t) :

$$\boxed{C(x, t+\Delta t) = C(x,t) + \Delta t\,\frac{\partial C}{\partial t}\bigg|_{x,t} + o(\Delta t)}$$

### Q22
#### Solution
En identifiant $C(x_i,t_k+\Delta t)=C_{i,k+1}$ et $C(x_i,t_k)=C_{i,k}$ dans le DL de la Q21 :

$$\boxed{\frac{\partial C}{\partial t}\bigg|_{x_i,t_k} \approx \frac{C_{i,k+1} - C_{i,k}}{\Delta t}}$$

### Q23
#### Solution
Les développements limités ont été faits **à l'ordre 2 en espace**.

### Q24
#### Solution
En combinant l'équation (1), la dérivée temporelle approchée de la Q22 et l'approximation (6) de la dérivée seconde, on obtient le bilan discrétisé

$$\varepsilon\,\frac{C_{i,k+1} - C_{i,k}}{\Delta t} = D_e\,\frac{C_{i+1,k} - 2C_{i,k} + C_{i-1,k}}{(\Delta x)^2}$$

En isolant $C_{i,k+1}$, on retrouve le schéma explicite (7)

$$\boxed{C_{i,k+1} = C_{i,k} + r\,\left(C_{i+1,k} - 2C_{i,k} + C_{i-1,k}\right)}$$

avec :

$$\boxed{r = \frac{D_e\,\Delta t}{\varepsilon\,(\Delta x)^2}}$$

### Q25
#### Solution
La condition de convergence admise $r<1/2$ s'écrit

$$\Delta t < \frac{\varepsilon\,(\Delta x)^2}{2D_e} = \frac{0{,}5 \times (3{,}33\times 10^{-5})^2}{2 \times 1{,}25\times 10^{-6}}$$

La borne supérieure vaut donc

$$\boxed{\Delta t_{\mathrm{lim}}\simeq 2{,}22\times 10^{-4}\ \mathrm{s}}$$

Le pas doit rester strictement inférieur à cette borne. La valeur choisie $\Delta t=1{,}00\times10^{-4}\,\mathrm{s}$ convient ($r\simeq 0{,}225$).

### Q26
#### Solution
Le nombre d'itérations est le rapport de la durée totale au pas de temps. Avec la durée donnée dans cette question, on obtient

$$\boxed{\frac{t_0}{\Delta t}\simeq \frac{3{,}15\times10^3}{1{,}00\times10^{-4}} = 3{,}15\times10^7}$$

Il faut donc environ **31 500 000 itérations**. Le code Python 2 prévoit un maximum de `ItMax = 32000000`.

### Q27
#### Solution
Au front, on approche la dérivée par une différence à gauche. On note $i=i_{\mathrm{fr}}$ pour alléger l'écriture. Avec le signe de flux justifié avant la Q6, la condition (3) devient

$$-D_e\,\frac{C_{i,k}-C_{i-1,k}}{\Delta x}=k_C C_{i,k}.$$

En regroupant les termes, $(D_e+k_C\Delta x)C_{i,k}=D_e C_{i-1,k}$. On identifie le coefficient de $C_{i-1,k}$ dans $C_{i,k}=p_3 C_{i-1,k}$. On en déduit

$$\boxed{p_3=\frac{D_e}{D_e+k_C\Delta x}\simeq3{,}75\times10^{-4}}$$

Avec le signe $+$ imprimé dans (3), on obtiendrait $p_3=D_e/(D_e-k_C\Delta x)<0$ pour ces données. Cela donnerait une concentration négative au front dès que $C_{i-1,k}>0$.

### Q28
#### Solution
L'indice $k$ prend `ItMax` valeurs à partir de zéro, de $0$ à $\mathrm{ItMax}-1$. La ligne 23 est donc `for k in range(ItMax):`.

### Q29
#### Solution
Le code Python 3 vise à passer de $t_k$ à $t_{k+1}$. Au départ, `vec_C` et `vec_Cprec` doivent contenir le même profil à $t_k$ dans deux tableaux distincts.

- **Ligne 1.** La ligne calcule `vec_C[0]` à la surface par la relation $C_0=p_1C_e+p_2C_1$. À ce stade, `vec_C[1]` contient encore la valeur du pas précédent.
- **Lignes 2 et 3.** Pour $1\le i<i_{\mathrm{fr}}$, on applique (7) avec les trois valeurs de `vec_Cprec` aux indices $i-1, i, i+1$. Les poids sont respectivement $r$, $1-2r$ et $r$.
- **Ligne 4.** Au front, on multiplie par $p_3$ la valeur de `vec_C[ifr - 1]` qui vient d'être calculée. Les points au-delà du front restent à zéro.
- **Ligne 5.** Il faut conserver le nouveau profil pour le pas suivant. Or `vec_Cprec = vec_C` donne deux noms au même tableau. Pour conserver deux tableaux distincts, on remplace cette ligne par `vec_Cprec[:] = vec_C`.

Pour imposer les deux conditions aux limites à $t_{k+1}$, il faut exécuter la ligne 1 après la boucle intérieure si `ifr >= 2`. Si `ifr == 1`, les deux conditions sont couplées. En substituant $C_1=p_3 C_0$ dans $C_0=p_1 C_e+p_2 C_1$, on trouve $C_0=p_1 C_e/(1-p_2p_3)$, puis $C_1=p_3 C_0$.

Enfin, dans le code Python 2, la définition de la ligne 14 doit accepter l'argument de la ligne 31, soit `def calcul_concentrations(ifr):`.

### Q30
#### Solution
En isolant $Y_{k+1}$ dans (8), on obtient

$$Y_{k+1}=Y_k-\frac{D_e V_{\mathrm{mol},B}\,\Delta t}{\Delta x}\left(C_{i_{\mathrm{fr}},k+1}-C_{i_{\mathrm{fr}}-1,k+1}\right).$$

Après le calcul des concentrations à $t_{k+1}$, pour `ifr >= 1`, on met à jour la variable `Y` qui contient $Y_k$.

```python
Y = Y - De * VmolB * Dt * (vec_C[ifr] - vec_C[ifr - 1]) / Dx
```

Le volume molaire $V_{\mathrm{mol},B}=M_B/\rho_B\simeq2{,}36\times10^{-5}\,\mathrm{m^3\,mol^{-1}}$ **multiplie** le flux molaire par unité de surface pour donner une vitesse. Le gradient étant négatif, $Y$ augmente.

### Q31
#### Solution
Au début du pas, la variable globale `Y` vaut $Y_k\geq0$. La conversion en entier donne alors la partie entière du rapport $Y_k/\Delta x$.

```python
def calcul_ifr():
    return int(Y / Dx)
```

Tant que $0\leq Y_k<\Delta x$, cette fonction renvoie zéro. Il faut traiter le démarrage séparément avant d'appliquer les Q29 et Q30, car `vec_C[-1]` désigne le dernier élément du tableau et aucun voisin à gauche du front n'existe alors.

### Q32
#### Solution
Le code Python 2 fixe `ItMax = 32000000`. Il réserve `1 + ItMax // 100000`, soit **321** emplacements temporels, en comptant la date initiale.

- `mat_C` a pour dimensions **(31, 321)**. Les $N+1=31$ lignes correspondent aux abscisses et chaque colonne `mat_C[:, j]` contient un profil.
- `vec_t` a pour dimension **(321,)**, avec une date par colonne.
- `vec_Y` contient les indices du front d'après le tableau 1. Le code ne montre pas son remplissage. Avec un indice par valeur de `k`, sa dimension est **(ItMax,)**, soit 32 000 000 éléments. Si on sauvegarde ces indices uniquement aux mêmes dates que `vec_t`, on réserve **(321,)**.

Avec `range(ItMax)`, le dernier multiple de 100 000 atteint par la boucle complète est 31 900 000. Les indices de stockage vont donc de 0 à 319. L'emplacement 320 est réservé mais inutilisé.

### Q33
#### Solution
Le test `k % 100000 == 0` de la ligne 34 est vrai si le reste de la division de $k$ par $100\,000$ est nul. La fonction `stockage(k)` est donc appelée tous les 100 000 pas, à commencer par **$k=0$ et $k=100\,000$**. Les colonnes 0 et 1 correspondent aux dates $0$ et $10\,\mathrm{s}$.

## Partie III — Comparaison entre les deux modèles

### Q34
#### Solution
Le code Python 4 effectue un **tri par insertion**. Il est itératif. Les boucles `for` et `while` réalisent le tri sans que la fonction `tri` s'appelle elle-même.

### Q35
#### Solution
La date est la deuxième composante de chaque triplet, donc celle d'indice 1. Pour trier `Dsimu` par dates croissantes, on remplace la ligne 6 par

```python
while j > 0 and T[j - 1][1] > x[1]:
```

Les lignes 7 à 9 continuent à déplacer les triplets entiers.

### Q36
#### Solution
Le temps total de consommation prédit par la résolution de l'EDP vaut

$$t_{\mathrm{num}}=30\,417\,663 \times 1{,}00\times 10^{-4}\ \mathrm{s} = 3\,041{,}7663\ \mathrm{s}$$

$$\boxed{t_{\mathrm{num}} \approx 3\,042\ \mathrm{s}}$$

Par rapport à la durée stationnaire $t_0=3\,150\ \mathrm{s}$ donnée dans la question, l'écart vaut environ $108\ \mathrm{s}$, soit

$$\frac{t_0-t_{\mathrm{num}}}{t_0}\approx 3{,}44\ \%.$$

Le modèle stationnaire **surestime légèrement la durée**. Sur la figure 7, la courbe en pointillés atteint effectivement la conversion totale avant la courbe pleine. L'accord à quelques pour cent près rend l'approximation quasi stationnaire acceptable pour estimer cette durée dans les conditions étudiées.

### Q37
#### Solution
Sur un même graphe, on prend pour exemple $x_f=e/2$ à conversion partielle. Ici $e=1{,}00\,\mathrm{mm}$ et $C_e\simeq5{,}39\,\mathrm{mol\,m^{-3}}$.

```text
       C (mol/m³)
       ↑
   C_e ●━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━  après réaction
       │ ╲ ·
       │   ╲   ·
       │     ╲     ·
       │       ╲       ·
 C_e/2 ◆         ╲         ·
       │           ╲           ·
       │             ╲             ·
       │               ╲               ·
       │                 ╲                 ·
     0 └───────────────────●━━━━━━━━━━━━━━━━━━━●──→ x
       0                   x_f                 e
```

- **Particule non réagie.** En l'absence de pores, $C=0$ dans le solide pour $0<x\leq e$ (axe horizontal inférieur). À la mise en contact, la surface et le front coïncident. Avec les coefficients finis, $k_D(C_e-C_s)=k_C C_s$. Comme $k_D=k_C$, la concentration de contact est $C_s=C_f=C_e/2$ (losange).
- **Particule partiellement réagie.** Lorsque $x_f/D_e$ domine $1/k_D$ et $1/k_C$, la chute de concentration se fait presque entièrement dans les pores. Ainsi $C_s\simeq C_e$ et $C_f\simeq0$. Le profil est affine de la surface au front, $C(x)\simeq C_e(1-x/x_f)$ (oblique pleine), puis nul dans le cœur intact (segment inférieur épais).
- **Particule totalement réagie.** Une fois le réactif B épuisé et le régime stationnaire rétabli, il n'y a plus de consommation. Le flux, nul par symétrie en $e$, est nul partout. La concentration est donc uniforme, **$C=C_e$** (horizontale supérieure).

L'oblique pointillée représente la limite du profil réactif **juste avant l'épuisement**, lorsque $x_f\to e^-$. Tant que le front consomme A, le profil de la Q8 tend alors vers $C_e(1-x/e)$ dans l’approximation de la diffusion interne limitante.

## Bilan

- **Porosité et diffusion** : $\varepsilon=1-\rho_{\mathrm{app}}/\rho_s$ ; la loi de Fick $\vec{j} = -D\,\overrightarrow{\mathrm{grad}}\,n$ ; le bilan sur un volume élémentaire poreux fait apparaître ε dans le terme d'accumulation : $\varepsilon\,\partial C/\partial t = D_e\,\partial^2 C/\partial x^2$ (Q1–Q5).
- **Conditions aux limites** : continuité des flux aux interfaces, par analogie avec la loi de Newton — transfert externe ($k_D$) en x = 0, réaction du premier ordre ($k_C$) au front (Q6).
- **Régime stationnaire** : profil linéaire, flux uniforme, et les trois phénomènes se comportent comme des **résistances en série** $R_{\mathrm{eq}} = \frac{1}{S}(1/k_D + x_f/D_e + 1/k_C)$, d'où $F_A = C_e/R_{\mathrm{eq}}$ (Q7–Q9).
- **Cinétique du solide** : $F_A = -\frac{1}{\nu}\frac{\mathrm{d}N_B}{\mathrm{d}t} = Q\frac{\mathrm{d}x_f}{\mathrm{d}t}$ avec $Q = \rho_B S/(\nu M_B)$ ; la séparation des variables conduit à $t_f = t_{0e}(x_f/e) + t_{0i}(x_f/e)^2 + t_{0c}(x_f/e)$, puis $X_B = x_f/e$ et $t_0 = t_{0e} + t_{0i} + t_{0c}$ (Q10–Q15). Doubler l'épaisseur multiplie $t_0$ par 3,25 dans l'exemple de la Q14. Le régime limitant est celui dont le temps caractéristique est très supérieur aux deux autres (Q15).
- **Résolution numérique** : schéma explicite à une dimension, $C_{i,k+1} = C_{i,k} + r(C_{i+1,k} - 2C_{i,k} + C_{i-1,k})$ avec $r = D_e\Delta t/(\varepsilon\Delta x^2)$, **stable si r < 1/2** (Q24–Q25). La condition au front détermine $p_3$ (Q27). Dans la boucle `for`, `vec_Cprec` garde l'ancien profil (Q28–Q29). Le front avance suivant (8), avec `ifr = int(Y / Dx)` (Q30–Q31). On stocke les profils en colonnes tous les 100 000 pas (Q32–Q33).
- **Comparaison** (Q34–Q37). Le tri par insertion utilise la date comme clé. Le modèle stationnaire donne 3 150 s contre 3 042 s pour la résolution numérique. Le profil de concentration est affine dans les pores tant que le front consomme A, puis uniforme après épuisement et retour à l'équilibre.
