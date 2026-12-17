# CCINP PC — Modélisation de systèmes physiques ou chimiques 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/488d6b962511fa2e9e8d4c4a53fdec4cdb2c5425#diff-389ccbdceffcd7fe63f61b6303e03e7ecad70ee36d980e12de3199fd3256ff2f) |

## Présentation du sujet

Épreuve mutualisée avec E3A-Polytech, épreuve spécifique filière PC (PC5MO), session 2022 : **durée 4 heures, calculatrices autorisées**, sujet de 16 pages en trois parties plus une annexe `numpy`. Thème : **« Étude d'une réaction à solide consommable »**, c'est-à-dire le **modèle à cœur rétrécissant** — une particule solide B réagit avec un fluide A (ex. UO₂ avec HF ou ZnS avec O₂) ; un front de réaction progresse de la surface vers le centre à travers une couche de produit poreux, et le fluide A diffuse dans les pores de cette couche.

**Découpage et notions mobilisées** — 37 questions :

- **Partie I (Q1–Q17)** : porosité, loi de Fick, bilan de matière local (EDP de diffusion), conditions aux limites de transfert, hypothèse de régime stationnaire, analogie résistances en série, temps caractéristiques $t_{0e}$, $t_{0i}$, $t_{0c}$, régimes limitants, taux de conversion $X_B$ ;
- **Partie II (Q18–Q34)** : résolution numérique en Python par **différences finies, schéma explicite** — gaz parfait, discrétisation de [0, e] en N = 30 intervalles, DL à l'ordre 1 en temps et 2 en espace, condition de stabilité r < 1/2, CL discrétisées (paramètres s et u), complétion de trois codes, bilan transitoire sur le front (équation 14), stockage périodique ;
- **Partie III (Q35–Q37)** : comparaison des deux approches — pièges d'un code de tracé, temps total numérique (30 417 663 itérations), profils de concentration.

**Difficulté et gestion du temps** : 4 h pour 37 questions, soit environ 6 minutes par question. La partie I est très guidée (les résultats intermédiaires sont donnés) : elle rapporte des points sûrs et rapides (Q1, Q6, Q10, Q13, Q15–Q17). La partie II est le cœur informatique : bien lire le tableau 1 de correspondance symboles/objets Python, poser `Dx` et $r$ avant d'écrire les boucles, et distinguer le profil courant du précédent. Questions à ne pas manquer : Q18–Q19 (calculs numériques directs), Q25–Q28 (schéma et stabilité), Q35–Q36 (tracés et comparaison des durées).

## Partie I — Mise en équation du modèle à cœur rétrécissant

Cette partie établit l'EDP de diffusion de A dans la couche poreuse, puis en déduit un modèle simplifié (régime stationnaire) donnant le temps de conversion en fonction du taux de conversion. **Rappels de cours** : porosité ε = volume des pores / volume total, donc $\rho_{\mathrm{app}}=(1-\varepsilon)\rho_s$ ; loi de Fick $\vec{j} = -D\,\overrightarrow{\mathrm{grad}}\,n$ (le flux va des hautes vers les basses concentrations) ; bilan de matière sur un volume élémentaire : accumulation = entrants − sortants ; à front fixé, en régime stationnaire et sans source dans les pores, le flux se conserve.

**I.1 — Étude de la diffusion du fluide dans la couche de produit poreux.**

### Q1
> [!INDICATION]
> Pour une même masse de produit, quels volumes interviennent dans les deux définitions de masse volumique ?

> [!INDICATION]
> Exprimer ε en fonction de $\rho_s$ et $\rho_{\mathrm{app}}$, puis encadrer ε entre ses valeurs extrêmes (solide plein / tout vide).

#### Solution
$\rho_s$ rapporte la masse au volume structurel (matière seule), $\rho_{\mathrm{app}}$ au volume total (matière + pores). Le volume total étant supérieur au volume structurel :

$$\boxed{\rho_s > \rho_{\mathrm{app}}}$$

Le rapport $\rho_{\mathrm{app}}/\rho_s$ est la fraction du volume occupée par la matière. Son complément $\varepsilon=1-\rho_{\mathrm{app}}/\rho_s$ est la fraction de vide, comprise entre 0 (solide plein) et 1 (limite du vide total).

$$\boxed{0 \leq \varepsilon \leq 1}$$

$$\boxed{\varepsilon = 1 - \frac{1\,250}{2\,500} = 0{,}5}$$

### Q2
> [!INDICATION]
> L ≫ 2e et l ≫ 2e rendent les effets de bord négligeables : quelles sont alors les directions de variation du système ?

> [!INDICATION]
> Chercher le plan de symétrie qui échange les deux faces exposées au même fluide.

#### Solution
Par invariance par translation selon y et z, le flux est unidirectionnel selon x (normal aux faces) et le front de réaction reste plan ; il se déplace selon x, de chaque face vers l'intérieur. La symétrie par rapport au plan médiateur (x = e) permet de restreindre l'étude à **[0, e]** : en x = 0 la face externe (conditions de transfert externe), en x = e le plan de symétrie (flux nul).

> [!METHODE]
> Dans un problème de diffusion dans une plaque mince, penser d'abord « problème 1D + symétrie » : on étudie une demi-plaque avec une condition de flux nul au plan médian.

**I.2 — Établissement de l'équation de la diffusion de A dans la couche de produit poreux B.**

### Q3
> [!INDICATION]
> La loi de Fick est une loi de transport diffusif : que représente chaque grandeur (flux, densité, coefficient) et quelles sont leurs unités SI ?

#### Solution
$\vec{j}_N = -D\,\overrightarrow{\mathrm{grad}}\,n$ : le flux de particules est proportionnel et **opposé** au gradient de densité — la diffusion transporte la matière des zones concentrées vers les zones diluées (homogénéisation).

- $\vec{j}_N$ est la densité de flux de particules, en $\mathrm{m^{-2}\,s^{-1}}$.
- $n$ est le nombre de molécules par unité de volume de fluide, en $\mathrm{m^{-3}}$.
- $D$ est le coefficient de diffusion, en $\mathrm{m^2\,s^{-1}}$.
- $\overrightarrow{\mathrm{grad}}\,n$ est le gradient de $n$, en $\mathrm{m^{-4}}$.

Le flux élémentaire $\mathrm{d}\Phi = \vec{j}_N \cdot \mathrm{d}\vec{S}$ compte des molécules par seconde. Sa division par la constante d'Avogadro $N_A$ donne le flux molaire en $\mathrm{mol\,s^{-1}}$.

### Q4
> [!INDICATION]
> Sur la figure 3c, distinguer le solide des pores. Quelle partie de la tranche le fluide peut-il traverser ?

#### Solution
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
> [!INDICATION]
> Bilan de conservation sur le volume élémentaire : entrants − sortants = accumulation. Attention : A n'occupe que le volume poreux ε·S·dx, pas le volume structurel.

> [!INDICATION]
> Passer à la limite dx → 0 (dérivée partielle de $j_N$ selon x) et utiliser la loi de Fick pour faire apparaître la dérivée seconde de n.

#### Solution
$$\Phi(x) - \Phi(x+\mathrm{d}x) = \varepsilon\,S\,\mathrm{d}x\,\frac{\partial n}{\partial t}$$

On divise par $S\,\mathrm{d}x$ puis on fait tendre $\mathrm{d}x$ vers zéro. On obtient $\varepsilon\,\partial n/\partial t=-\partial j_N/\partial x$. La loi de Fick $j_N=-D_e\,\partial n/\partial x$, avec $D_e$ constant tenant compte de la porosité, donne alors

$$\boxed{\varepsilon\,\frac{\partial n}{\partial t} = D_e\,\frac{\partial^2 n}{\partial x^2}}$$

et, avec $C=n/N_A$, l'équation (2) :

$$\boxed{\varepsilon\,\frac{\partial C}{\partial t} = D_e\,\frac{\partial^2 C}{\partial x^2}}$$

> [!PIEGE]
> L'erreur classique est d'oublier le ε dans le terme d'accumulation : A ne diffuse que dans les pores, le volume utile est ε·S·dx et non S·dx.

### Q6
> [!INDICATION]
> Comparer les dimensions d'un coefficient de diffusion multiplié par un gradient et d'une vitesse multipliée par une concentration.

> [!INDICATION]
> À chaque interface, identifier ce qui alimente la couche poreuse ou consomme le fluide. Quels flux faut-il égaler en l'absence d'accumulation à l'interface ?

#### Solution
**Signe des flux.** L'axe $x$ est dirigé vers le cœur de la plaque (figure 4). Il manque un signe moins devant $D_e$ dans chacune des équations (3) et (4) du sujet. En effet, $C$ décroît vers le front et le flux diffusif est positif selon $+x$. Avec la loi de Fick, en accord avec la Q7 et les relations (12) et (13), on écrit

$$
\begin{aligned}
-D_e\left.\frac{\partial C}{\partial x}\right|_{0} &= k_D(C_e-C_s),\\
-D_e\left.\frac{\partial C}{\partial x}\right|_{x_f} &= k_C C_f.
\end{aligned}
$$

Chaque membre a pour unité m²·s⁻¹ × mol·m⁻⁴ = m·s⁻¹ × mol·m⁻³ = **mol·m⁻²·s⁻¹** : les conditions sont homogènes (ce sont des densités de flux molaire).

À la surface, le transfert externe impose une densité de flux $k_D(C_e-C_s)$, par analogie avec la loi de Newton en thermique. Elle égale la densité de flux diffusif qui entre dans les pores. Au front, la réaction du premier ordre en $C_f$ consomme le flux qui arrive, à raison de $k_C C_f$ par unité de surface.

**I.3 — Modèle simplifié : hypothèse du régime stationnaire pour la phase fluide.**

### Q7
> [!INDICATION]
> Poser ∂C/∂t = 0 dans l'équation (2) : que devient la dérivée seconde ? Que peut-on dire du profil et du flux ?

#### Solution
Pour une position fixée du front, $\partial C/\partial t = 0$. L'équation (2) donne $\partial^2 C/\partial x^2 = 0$. Le profil est affine et $\partial C/\partial x$ est constant. La densité de flux molaire est uniforme sur chaque section d'après la Q2. On intègre donc la loi de Fick sur $S$.

$$\boxed{F_A = \iint_S \frac{\vec{j}_N}{N_A}\cdot\mathrm{d}\vec S = -D_e\,S\,\frac{\partial C}{\partial x}}$$

Le flux molaire est **uniforme dans toute la couche poreuse** (pas d'accumulation de A dans les pores).

### Q8
> [!INDICATION]
> Utiliser la forme du profil trouvée en Q7 pour exprimer sa pente entre les points $(0,C_s)$ et $(x,C_x)$.

#### Solution
Le profil est affine d'après la Q7. Sa pente sur $[0,x]$ pour $0<x\leq x_f$ est

$$\frac{\partial C}{\partial x} = \frac{C_x - C_s}{x}$$

En remplaçant la dérivée dans le flux de la Q7, on obtient pour $x>0$ (et par passage à la limite en zéro)

$$\boxed{F_A = \frac{D_e\,S}{x}\,(C_s - C_x)}$$

### Q9
> [!INDICATION]
> Quelle grandeur joue le rôle du courant dans la figure 5 ? Repérer ensuite, dans chaque expression de (6), la différence qui joue le rôle d'une tension.

> [!INDICATION]
> Diviser chaque différence par le flux commun puis additionner les trois différences. Quelle référence choisir après la dernière résistance ?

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

> [!METHODE]
> Lorsque le même flux traverse plusieurs étapes en série, les résistances s'ajoutent. Ici, la résistance de diffusion augmente à mesure que le front avance.

### Q10
> [!INDICATION]
> Pendant $\mathrm{d}t$, la réaction consomme $F_A\,\mathrm{d}t$ moles de A. Relier la quantité de B consommée à celle de A par le coefficient stœchiométrique $\nu$. Quel est le signe de la variation du stock de B ?

#### Solution
Pour chaque mole de A consommée, la réaction consomme $\nu$ moles de B. La diminution du stock de B dans la demi-plaque est donc $-\mathrm{d}N_B=\nu F_A\,\mathrm{d}t$.

$$\boxed{F_A = -\frac{1}{\nu}\,\frac{\mathrm{d}N_B}{\mathrm{d}t}}$$

Comme $F_A>0$ et $\nu>0$, on a $\mathrm{d}N_B/\mathrm{d}t<0$. La quantité $N_B$ **décroît** de $N_{B0}$ jusqu'à 0.

### Q11
> [!INDICATION]
> Exprimer la quantité de B contenue dans la tranche $[x,e]$ à l'aide de $\rho_B$ et $M_B$. Quelle position faut-il choisir pour obtenir tout le stock restant avant de dériver par rapport au temps ?

#### Solution
Pour $x_f\leq x\leq e$, la tranche de section $S$ et d'épaisseur $e-x$ contient une masse $\rho_B S(e-x)$ de solide B, donc

$$N_B(x) = \frac{\rho_B\,S\,(e-x)}{M_B}.$$

La quantité totale restante dans la demi-plaque est $N_B(x_f(t))$. Sa dérivée vaut

$$\frac{\mathrm{d}N_B}{\mathrm{d}t} = -\frac{\rho_B S}{M_B}\,\frac{\mathrm{d}x_f}{\mathrm{d}t},$$

d'où, avec la Q10 :

$$
\boxed{\begin{aligned}
F_A &= Q\,\frac{\mathrm{d}x_f}{\mathrm{d}t},\\
Q &= \frac{\rho_B\,S}{\nu\,M_B}.
\end{aligned}}
$$

### Q12
> [!INDICATION]
> Égaler l'expression de $F_A$ de la Q9 (au front, $x=x_f$) et celle de la Q11, puis séparer les variables t et x.

> [!INDICATION]
> Intégrer l'équation (8) depuis la surface jusqu'à $x_f$. Regrouper les termes selon les puissances de $x_f/e$ et identifier les temps caractéristiques donnés dans le sujet.

#### Solution
$$
\begin{aligned}
Q\,\frac{\mathrm{d}x}{\mathrm{d}t} &= \frac{C_e S}{\frac{1}{k_D} + \frac{x}{D_e} + \frac{1}{k_C}},\\
\mathrm{d}t &= K\left(\frac{1}{k_D} + \frac{x}{D_e} + \frac{1}{k_C}\right)\mathrm{d}x
\end{aligned}
$$

avec $K = \frac{Q}{C_e S} = \frac{\rho_B}{\nu C_e M_B}$. On intègre de $0$ à $x_f$ pour un temps écoulé $t_f$ :

$$t_f = K\left(\frac{x_f}{k_D} + \frac{x_f^2}{2D_e} + \frac{x_f}{k_C}\right)$$

En reconnaissant $t_{0e}=Ke/k_D$, $t_{0i}=Ke^2/(2D_e)$ et $t_{0c}=Ke/k_C$, on obtient

$$\boxed{t_f = t_{0e}\,\frac{x_f}{e} + t_{0i}\left(\frac{x_f}{e}\right)^2 + t_{0c}\,\frac{x_f}{e}}$$

### Q13
> [!INDICATION]
> Exprimer la quantité de B qui a disparu par différence entre deux stocks. À quelle quantité faut-il la rapporter ?

#### Solution
$$\boxed{X_B = \frac{N_{B0} - N_B}{N_{B0}}}$$

### Q14
> [!INDICATION]
> Appliquer la Q11 à la position du front, puis à sa position initiale. Introduire ces deux quantités dans la définition de la Q13 et reporter le résultat dans la Q12.

#### Solution
$N_B = \frac{\rho_B S (e - x_f)}{M_B}$ et $N_{B0} = \frac{\rho_B S e}{M_B}$ donnent $X_B = x_f/e$, d'où $x_f = e X_B$ et :

$$\boxed{t_f = t_{0e}\,X_B + t_{0i}\,X_B^2 + t_{0c}\,X_B}$$

### Q15
> [!INDICATION]
> Quelle valeur prend le taux de conversion de la Q14 lorsque le front arrive au centre ?

#### Solution
À consommation totale, $x_f=e$ et $X_B=1$. La relation de la Q14 donne donc

$$\boxed{t_0 = t_{0e} + t_{0i} + t_{0c}}$$

### Q16
> [!INDICATION]
> Relever la puissance de $e$ dans chacun des trois temps caractéristiques de la Q12. Appliquer le changement d'épaisseur à chaque terme avant de refaire la somme.

#### Solution
Les temps de transfert externe et de réaction sont proportionnels à $e$, celui de diffusion interne à $e^2$. Avec $e$ doublé, $t_{0e}' = 120$ s, $t_{0i}' = 4 \times 300 = 1\,200$ s et $t_{0c}' = 240$ s.

On obtient donc $t_0' = 1\,560$ s contre $t_0 = 480$ s.

$$\boxed{\frac{t_0'}{t_0} = \frac{1\,560}{480} = 3{,}25}$$

> [!PIEGE]
> Un facteur 4 ne s'appliquerait à la durée totale que si l'on négligeait les deux termes linéaires. Ici, ils représentent ensemble 180 s sur les 480 s initiales.

### Q17
> [!INDICATION]
> Le régime limitant est celui dont le temps caractéristique dépasse d'un ordre de grandeur les deux autres : écrire $t_{0i}\gg t_{0e}$ et $t_{0i}\gg t_{0c}$ et simplifier par K et e.

#### Solution
$t_{0i} \gg \max(t_{0e},t_{0c})$ s'écrit $\frac{e^2}{2D_e} \gg \frac{e}{k_D}$ et $\frac{e^2}{2D_e} \gg \frac{e}{k_C}$, soit :

$$\boxed{k_D \gg \frac{2D_e}{e} \qquad \text{et} \qquad k_C \gg \frac{2D_e}{e}}$$

#### Compléments de cours — Partie I (porosité, diffusion, modèle à cœur rétrécissant)

**Porosité et masses volumiques.** Pour un matériau poreux de masse $m$, le volume total vaut $V_{\mathrm{tot}}=V_s+V_{\mathrm{pores}}$. Les définitions $\rho_s=m/V_s$ et $\rho_{\mathrm{app}}=m/V_{\mathrm{tot}}$ donnent $\rho_{\mathrm{app}}=(1-\varepsilon)\rho_s$ avec $\varepsilon=V_{\mathrm{pores}}/V_{\mathrm{tot}}$ (Q1).

**Loi de Fick et équation de la diffusion.** $\vec{j}_N = -D\,\overrightarrow{\mathrm{grad}}\,n$ ; le bilan de matière sur un volume élémentaire donne $\frac{\partial n}{\partial t} = -\mathrm{div}\,\vec{j}_N = D\,\Delta n$. Dans un milieu poreux, seul le volume des pores ε·V contient le fluide mobile : $\varepsilon\frac{\partial C}{\partial t} = D_e\frac{\partial^2 C}{\partial x^2}$ en géométrie 1D (Q5). Le coefficient de diffusion effectif $D_e$ intègre la porosité, la tortuosité et la section utile des pores.

**Conditions aux limites de transfert.** En l'absence d'accumulation à l'interface, le flux entrant dans les pores égale le flux reçu de la couche limite. Côté couche limite externe, on écrit une loi de transfert du type Newton : flux = $k_D(C_e-C_s)$ ($k_D$ en m·s⁻¹, homogène à une vitesse). Au front de réaction, la réaction de surface, supposée du premier ordre, consomme le flux arrivant : flux = $k_C C_f$ (Q6).

**Régime stationnaire et analogie électrique.** Si ∂C/∂t ≈ 0, l'EDP devient ∂²C/∂x² = 0 : profil linéaire, flux $F_A=-D_e S\,\partial C/\partial x$ uniforme (Q7–Q8). Les trois étapes (couche limite, couche poreuse d'épaisseur x, réaction) traversées par le même flux $F_A$ se comportent comme des résistances en série : $C_e - 0 = F_A(R_{\mathrm{te}} + R_{\mathrm{ti}} + R_{\mathrm{rc}})$ avec $R_{\mathrm{te}} = 1/(k_D S)$, $R_{\mathrm{ti}} = x/(D_e S)$, $R_{\mathrm{rc}} = 1/(k_C S)$ (Q9).

**Bilan sur le solide et temps caractéristiques.** Le front en x consomme, pendant $\mathrm{d}t$, $\nu F_A\,\mathrm{d}t$ moles de B (Q10) ; comme $N_B = \rho_B S(e-x)/M_B$, on obtient $F_A = Q\,\mathrm{d}x_f/\mathrm{d}t$ avec $Q = \rho_B S/(\nu M_B)$ (Q11).

La séparation des variables livre $t_f = t_{0e}(x_f/e) + t_{0i}(x_f/e)^2 + t_{0c}(x_f/e)$ (Q12), puis $X_B = x_f/e$ (Q14) et $t_0 = t_{0e}+t_{0i}+t_{0c}$ (Q15).

Chaque terme a une signification physique : $t_{0e}$ transport externe, $t_{0i}$ diffusion dans les pores (en e²), $t_{0c}$ réaction chimique — d'où le facteur 3,25 de la Q16 quand e est doublé (les trois temps ne sont pas proportionnels à e de la même façon).

Le régime limitant est celui dont le temps caractéristique domine d'un ordre de grandeur (Q17) : ici, diffusion interne si $\min(k_D,k_C)\gg 2D_e/e$.

## Partie II — Résolution numérique du problème

Cette partie vérifie numériquement (Python, différences finies, schéma explicite) la validité de l'hypothèse de régime stationnaire. **Rappels de cours** : gaz parfait, C = x·P/(R·T) ; DL à l'ordre 1 en temps, à l'ordre 2 en espace ; schéma explicite $C_{i,k+1} = C_{i,k} + r(C_{i+1,k} - 2C_{i,k} + C_{i-1,k})$, stable si r < 1/2 ; en Python, `np.zeros`, `np.linspace` et la copie de tableaux permettent de séparer deux pas successifs.

Données : e = 1,0·10⁻³ m, $x_{\mathrm{O_2}}$ = 0,21, P = 2,5·10⁵ Pa, T = 1 173,15 K, $M_B$ = 0,0975 kg·mol⁻¹, $\rho_B$ = 4 130 kg·m⁻³, ε = 0,5, $D_e$ = 1,25·10⁻⁶ m²·s⁻¹, $k_D=k_C$ = 100 m·s⁻¹, ν = 1.

### Q18
> [!INDICATION]
> Quelle pression faut-il utiliser pour calculer la concentration de la seule espèce qui réagit avec le solide ?

> [!INDICATION]
> Attention aux unités : P en Pa (2,5 bars = 2,5·10⁵ Pa), T en K (900 °C = 1173,15 K).

#### Solution
$$C_e = x_{\mathrm{O_2}}\frac{P}{R T} = 0{,}21 \times \frac{2{,}5\times 10^5}{8{,}314 \times 1\,173{,}15}$$

$$\boxed{C_e \approx 5{,}38\ \mathrm{mol\cdot m^{-3}}}$$

### Q19
> [!INDICATION]
> Reprendre la Q15 et calculer d'abord $K$ avec la valeur non arrondie de $C_e$. Quel temps caractéristique domine la somme ?

#### Solution
Pour $X_B=1$, la Q15 donne $t_0=t_{0e}+t_{0i}+t_{0c}$. Avec la valeur non arrondie de $C_e$ de la Q18, on trouve

$$K = \frac{\rho_B}{\nu\,C_e\,M_B} \approx 7\,869{,}55.$$

$$t_{0e} = t_{0c} = K\frac{e}{k_D} \approx 7{,}87\times 10^{-2}\ \mathrm{s}$$

$$t_{0i} = K\frac{e^2}{2D_e} \approx 3\,147{,}82\ \mathrm{s}$$

$$\boxed{t_0 \approx 3\,148\ \mathrm{s} \approx 3{,}15\times 10^3\ \mathrm{s}}$$

Le terme de diffusion interne domine de quatre ordres de grandeur : le régime de diffusion interne est bien limitant.

### Q20
> [!INDICATION]
> Traduire la loi des gaz parfaits utilisée en Q18 en une fonction des trois arguments imposés. Préciser leurs unités.

#### Solution
```python
def Cgaz(x, P, T):
    R = 8.314                    # constante des gaz parfaits, J·mol-1·K-1
    return x * P / (R * T)       # concentration molaire en mol·m-3 (P en Pa, T en K)
```

### Q21
> [!INDICATION]
> Pour $N$ intervalles, compter les nœuds en incluant les deux extrémités. Quel argument de `np.linspace` permet d'imposer ce nombre ?

#### Solution
$$\boxed{N = 30}$$

```python
epaisseur = 1.0e-3                       # demi-épaisseur en m
N = 30
Dx = epaisseur / N                       # pas d'espace en m
vect_x = np.linspace(0, epaisseur, N + 1)  # 31 abscisses de 0 à e
```

### Q22
> [!INDICATION]
> DL de C(x, t+Δt) en t à l'ordre 1, au point (x, t).

#### Solution
$$\boxed{C(x, t+\Delta t) = C(x,t) + \Delta t\,\frac{\partial C}{\partial t}\bigg|_{x,t} + o(\Delta t)}$$

### Q23
> [!INDICATION]
> Prendre $x=x_i$ et $t=t_k$ dans le développement de la Q22, puis isoler la dérivée partielle.

#### Solution
$$\boxed{\frac{\partial C}{\partial t}\bigg|_{x_i,t_k} \approx \frac{C_{i,k+1} - C_{i,k}}{\Delta t}}$$

### Q24
> [!INDICATION]
> À quel ordre la dérivée seconde apparaît-elle dans les développements en $x_i+\Delta x$ et $x_i-\Delta x$ ? Que deviennent les termes impairs quand on additionne ces développements ?

#### Solution
Deux développements **à l'ordre 2 en espace** suffisent. À $t_k$ fixé, on écrit

$$C_{i\pm1,k}=C_{i,k}\pm\Delta x\,\partial_x C(x_i,t_k)+\frac{(\Delta x)^2}{2}\,\partial_x^2 C(x_i,t_k)+o((\Delta x)^2).$$

Dans la somme, les termes du premier ordre s'annulent et les termes du second ordre s'ajoutent, ce qui donne (10). Les termes cubiques s'annuleraient aussi si l'on poursuivait les développements.

### Q25
> [!INDICATION]
> Assembler l'équation (2), la Q23 et l'équation (10). Isoler $C_{i,k+1}$ et identifier le nombre sans dimension $r$.

#### Solution
$$\varepsilon\,\frac{C_{i,k+1} - C_{i,k}}{\Delta t} = D_e\,\frac{C_{i+1,k} - 2C_{i,k} + C_{i-1,k}}{(\Delta x)^2}$$

d'où :

$$\boxed{C_{i,k+1} = C_{i,k} + r\,(C_{i+1,k} - 2C_{i,k} + C_{i-1,k})}$$

$$\boxed{r = \frac{D_e\,\Delta t}{\varepsilon\,(\Delta x)^2}}$$

> [!METHODE]
> Le coefficient $r$ est sans dimension. Pour cette équation, le coefficient de diffusion qui multiplie $\partial_x^2 C$ après division par la porosité est $D_e/\varepsilon$. Vérifier la condition $r<1/2$ avant de lancer le calcul.

### Q26
> [!INDICATION]
> Isoler Δt dans r < 1/2 et faire l'application numérique avec ε = 0,5, Dx = 3,33·10⁻⁵ m, $D_e$ = 1,25·10⁻⁶ m²·s⁻¹.

#### Solution
$$\Delta t < \frac{\varepsilon\,(\Delta x)^2}{2D_e} = \frac{0{,}5 \times (3{,}33\times 10^{-5})^2}{2{,}5\times 10^{-6}}$$

$$\boxed{0<\Delta t < 2{,}21778\times 10^{-4}\ \mathrm{s}}$$

(Δt = 1,00·10⁻⁴ s convient.)

### Q27
> [!INDICATION]
> Combien de pas de durée $\Delta t$ faut-il pour couvrir les $3{,}15\times10^3$ s indiquées dans la question ?

#### Solution
$$\boxed{I_{\mathrm{Max}} \approx \frac{3{,}15\times 10^3}{1{,}00\times 10^{-4}} = 3{,}15\times 10^7\ \text{itérations}}$$

### Q28
> [!INDICATION]
> Approcher la dérivée de la Q6 par une différence à droite en surface et à gauche au front. Quelle concentration faut-il isoler à chaque interface pour retrouver (12) et (13) ?

#### Solution
En surface, le flux positif vers le cœur donne $D_e(C_{0,k}-C_{1,k})/\Delta x=k_D(C_e-C_{0,k})$. On isole $C_{0,k}=(C_e+s\,C_{1,k})/(1+s)$ avec

$$\boxed{s = \frac{D_e}{k_D\,\Delta x} \approx 3{,}75\times 10^{-4}}$$

Au front, $D_e(C_{i_{\mathrm{fr}}-1,k}-C_{i_{\mathrm{fr}},k})/\Delta x=k_C C_{i_{\mathrm{fr}},k}$. Il vient $C_{i_{\mathrm{fr}},k}=u\,C_{i_{\mathrm{fr}}-1,k}/(1+u)$ avec

$$\boxed{u = \frac{D_e}{k_C\,\Delta x} \approx 3{,}75\times 10^{-4}}$$

### Q29
> [!INDICATION]
> Utiliser le nombre de pas estimé en Q27 pour fixer la borne de la boucle. Veiller à ce que le premier passage corresponde à $k=0$ et que le compteur augmente à chaque tour.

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
> [!INDICATION]
> Distinguer les points intérieurs des deux bords. Quels voisins interviennent dans (11), (12) et (13) ? Se rappeler que la borne supérieure de `range` est exclue.

> [!INDICATION]
> À la ligne 17, comment conserver les valeurs du pas terminé pendant qu'on modifie le tableau au pas suivant ?

#### Solution
Les deux initialisations se font avant la boucle temporelle. Pour `ifr >= 1`, les blancs du code Python 2 se complètent ainsi, dans l'ordre imprimé.

```python
vect_C = np.zeros(len(vect_x))
vect_Cprec = np.zeros(len(vect_x))

# Pour i = 0
vect_C[0] = (Ce + s * vect_C[1]) / (1 + s)

# Pour i de 1 à ifr - 1
for i in range(1, ifr):
    vect_C[i] = r * vect_Cprec[i+1] + (1 - 2*r) * vect_Cprec[i] + r * vect_Cprec[i-1]

# Pour i = ifr
vect_C[ifr] = u / (1 + u) * vect_C[ifr-1]

# Stockage pour l'itération suivante
vect_Cprec = vect_C.copy()
```

`vect_Cprec` conserve le profil à $t_k$ pendant le calcul des points intérieurs à $t_{k+1}$, d'indices 1 à `ifr - 1` inclus. La ligne 17 prépare une copie indépendante pour le pas suivant.

Dans l'ordre imprimé, la ligne 7 lit encore l'ancienne valeur en 1, tandis que la ligne 14 utilise le voisin mis à jour. Pour appliquer (12) et (13) à la même date, on calcule d'abord l'intérieur, puis les bords. Pour `ifr == 1`, les deux bords sont voisins et les relations sont couplées. En remplaçant $C_1$ par $uC_0/(1+u)$ dans (12), on obtient $C_0=C_e(1+u)/(1+s+u)$, puis $C_1=uC_0/(1+u)$.

> [!PIEGE]
> Sans mise à jour à la ligne 17, `vect_Cprec` garderait ses zéros initiaux. Avec la simple affectation `vect_Cprec = vect_C`, les deux noms désigneraient le même tableau et la boucle mélangerait les deux dates.

### Q31
> [!INDICATION]
> Vérifier les dimensions de (14) à l'aide de la Q11. À quelle date les concentrations qui interviennent dans le gradient doivent-elles être connues ?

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
> [!INDICATION]
> Entre deux nœuds, quel est l'indice du dernier nœud atteint par le front ? Examiner aussi le cas où la première maille n'est pas encore franchie.

#### Solution
```python
ifr = int(R / Dx)
```

À la ligne 9 du code Python 1, $R=R_k\geq0$, donc `int` donne bien la partie entière. Au départ, `ifr == 0` et `ifr-1` désignerait le dernier élément du tableau.

Les deux interfaces coïncident alors sur le maillage. Pour amorcer le calcul, on les traite comme confondues tant que $R<\Delta x$. L'égalité $k_D(C_e-C_0)=k_C C_0$ donne $C_0=k_D C_e/(k_D+k_C)$ et un flux $k_C C_0$. On arrête le calcul dès que $R$ atteint $e$.

### Q33
> [!INDICATION]
> Compter les multiples de 100 000 jusqu'à la dernière itération en incluant l'état initial. Combien de composantes comporte chaque profil ?

#### Solution
On réserve une ligne pour l'état initial à $t=0$, puis une pour chaque multiple de 100 000 pas effectués. Pour `ItMax = 31500000`, la capacité est donc `ItMax // 100000 + 1`, soit 316 enregistrements.

- `mat_C` contient un profil de $N+1=31$ concentrations par ligne, soit **316 lignes et 31 colonnes**.
- `vect_t` et `vect_R` ont chacun **316 éléments**, une date et une abscisse par profil. On suit la consigne de la page 13 pour `vect_R`, qui précise que l'on stocke $R$ en mètres malgré la mention d'indices dans le tableau 1.

En cas d'arrêt anticipé, seule la partie remplie de chaque tableau sera utilisée.

### Q34
> [!INDICATION]
> La ligne 0 représente l'état initial. Lorsque `compteur` vaut $k$, quelle date représente le profil qui vient d'être calculé ? Comparer le nombre de pas terminés à celui du prochain enregistrement d'indice `j`.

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

#### Compléments de cours — Partie II (différences finies, schéma explicite)

**Concentration d'un gaz parfait.** $C_{\mathrm{tot}}=P/(RT)$ ; la concentration d'une espèce de fraction molaire x vaut C = x·P/(R·T) (Q18 : $C_e$ ≈ 5,38 mol·m⁻³ pour O₂ à 2,5 bars et 1173 K). La fonction `Cgaz(x, P, T)` (Q20) ne fait que ce calcul en unités SI.

**Discrétisation.** On découpe [0, e] en N = 30 intervalles : N+1 = 31 points, Dx = e/N ≈ 3,33·10⁻⁵ m, `vect_x = np.linspace(0, epaisseur, N+1)` (Q21). En temps, $t_k=k\Delta t$, $0\leq k<\mathrm{ItMax}$ pour les pas de calcul. Les DL donnent (Q22–Q24) : $\partial C/\partial t|_{x_i,t_k} \approx (C_{i,k+1}-C_{i,k})/\Delta t$ (ordre 1 en temps) et $\partial^2 C/\partial x^2|_{x_i,t_k} \approx (C_{i+1,k} - 2C_{i,k} + C_{i-1,k})/(\Delta x)^2$ (ordre 2 en espace).

**Schéma explicite et stabilité.** L'EDP (2) discrétisée donne $C_{i,k+1} = C_{i,k} + r(C_{i+1,k} - 2C_{i,k} + C_{i-1,k})$ avec $r = D_e\Delta t/(\varepsilon\Delta x^2)$ (Q25). Le schéma explicite est **conditionnellement stable** : le sujet impose $r<1/2$, soit $\Delta t < \varepsilon\Delta x^2/(2D_e) \approx 2{,}21778\times10^{-4}$ s (Q26) ; d'où ItMax ≈ $t_0/\Delta t$ ≈ 3,15×10⁷ itérations (Q27).

**Conditions aux limites discrétisées.** En x = 0 et au front, on n'applique pas la récurrence (11) : on discrétise les conditions (3) et (4) avec le signe rétabli en Q6, ce qui donne $C_{0,k} = (C_e + s C_{1,k})/(1+s)$ et $C_{i_{fr},k} = \frac{u}{1+u}C_{i_{fr}-1,k}$ avec $s = D_e/(k_D\Delta x)$ et $u = D_e/(k_C\Delta x)$ (Q28, valeurs ≈ 3,75×10⁻⁴). Numériquement, s et u ≪ 1, donc $C_0\simeq C_e$ et $C_{i_{\mathrm{fr}}}\simeq 0$ pour deux bords distincts : on retrouve les valeurs limites du régime de diffusion interne.

**Structure du programme.** Dans la boucle de la Q29, on détermine `ifr = int(R / Dx)` au début du pas (Q32). Le vecteur `vect_Cprec` conserve les anciennes concentrations pour la mise à jour de l'intérieur. Les deux conditions de bord s'appliquent ensuite au nouveau profil, avec un traitement particulier lorsque les deux bords sont confondus ou voisins (Q30).

Avec $\nu=1$, le flux surfacique au front multiplié par $V_{\mathrm{mol}B}$ donne la vitesse d'avance (Q31). Après mise à jour de $R$, on conserve une ligne de `mat_C` et un élément de chaque vecteur `vect_t` et `vect_R` tous les 100 000 pas. `j` compte les enregistrements, état initial compris (Q33–Q34).

**Pièges usuels en Python.** Vérifier les unités SI, copier `vect_C` avant le pas suivant, distinguer `i` de `ifr` et utiliser `==` pour le test de stockage. Pour la conversion, diviser la position du front par la demi-épaisseur.

## Partie III — Comparaison entre les deux modèles

**Rappel** : la figure 7 compare les taux de conversion $X_B(t)$ obtenus par le modèle stationnaire (partie I) et par la résolution de l'EDP (partie II) ; la résolution EDP prédit une consommation totale après 30 417 663 itérations.

### Q35
> [!INDICATION]
> Comparer l'unité des valeurs stockées dans `vect_R` à celle de la grandeur attendue en ordonnée. Quelle relation de la partie I faut-il utiliser ?

> [!INDICATION]
> Ligne 12, dans quel sens lit-on un profil dans `mat_C` ? La dernière date calculée coïncide-t-elle nécessairement avec une date enregistrée ?

#### Solution
- **Ligne 5**. `vect_R` contient des abscisses en mètres. D'après la Q14, la conversion vaut $X_B=R/e$. Seuls les `j` premiers enregistrements sont remplis.

```python
pl.plot(vect_t[:j], vect_R[:j] / epaisseur)
```

- **Ligne 12**. `ItMax` est hors des limites de `mat_C`. Un profil occupe une ligne de 31 valeurs. La dernière ligne remplie, `mat_C[j-1, :]`, correspond à 3 040 s pour la simulation du sujet. Le pas final annoncé, 30 417 663, tombe entre deux enregistrements. Pour tracer le profil à la date finale d'intégration, on prend directement le dernier vecteur calculé, encore disponible en sortie de boucle.

```python
pl.plot(vect_x, vect_C)
```

> [!PIEGE]
> Toujours confronter les unités tracées aux libellés des axes, et les indices d'une matrice « décimée » à sa dimension réelle.

### Q36
> [!INDICATION]
> Convertir le nombre d'itérations en secondes (Dt = 1,00·10⁻⁴ s), arrondir à la seconde ; comparer à la valeur du modèle stationnaire de la Q19 et conclure sur l'hypothèse quasi stationnaire.

#### Solution
Avec le nombre d'itérations donné par le sujet,

$$t_0 = 30\,417\,663 \times 1{,}00\times 10^{-4}\ \mathrm{s} = 3\,041{,}7663\ \mathrm{s}$$

$$\boxed{t_0 \approx 3\,042\ \mathrm{s}}$$

Le modèle stationnaire donnait environ 3 148 s (Q19). Le calcul numérique prévoit donc une consommation un peu plus rapide, ce que confirme la figure 7. L'écart relatif rapporté au temps stationnaire vaut $(3\,148-3\,042)/3\,148\simeq 3{,}4\,\%$. **L'hypothèse quasi stationnaire est acceptable dans ces conditions.**

Le sujet ne précise pas le traitement de la première maille. Avec les conventions des Q30 à Q34, la boucle atteint le centre en 30 430 364 pas, soit environ 1,27 s de plus que dans la simulation du sujet. La comparaison ci-dessus utilise, comme demandé, le nombre de pas fourni avec la figure 7.

### Q37
> [!INDICATION]
> Tant que le front est actif, comparer $x_f/D_e$ à $1/k_D$ et $1/k_C$. Où se produit alors l'essentiel de la chute de concentration ?

> [!INDICATION]
> Distinguer l'état initial, le dernier instant où le front consomme encore du gaz et le régime stationnaire après épuisement de B. Quel flux peut alors subsister au plan de symétrie ?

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

**Méthodes à retenir**

- Porosité $\varepsilon=1-\rho_{\mathrm{app}}/\rho_s$ ; loi de Fick ; bilan sur volume élémentaire poreux (le ε va dans l'accumulation) → EDP $\varepsilon\partial C/\partial t = D_e\partial^2 C/\partial x^2$ (Q1–Q5).
- Conditions aux limites de transfert : continuité des flux, analogie loi de Newton ($k_D$ en couche limite, $k_C$ au front, unités m·s⁻¹) (Q6).
- Régime stationnaire = profil linéaire + flux uniforme + **résistances en série** $R_{\mathrm{eq}} = (1/k_D + x/D_e + 1/k_C)/S$, $F_A = C_e/R_{\mathrm{eq}}$ (Q7–Q9).
- Cinétique du cœur rétrécissant : $F_A = -\frac{1}{\nu}\frac{\mathrm{d}N_B}{\mathrm{d}t} = Q\frac{\mathrm{d}x_f}{\mathrm{d}t}$, $Q = \rho_B S/(\nu M_B)$ ; séparation des variables → $t_f = t_{0e}(x_f/e) + t_{0i}(x_f/e)^2 + t_{0c}(x_f/e)$, $X_B = x_f/e$, $t_0 = t_{0e}+t_{0i}+t_{0c}$ (Q10–Q15). Le régime limitant est celui dont le temps caractéristique domine d'un ordre de grandeur (Q17).
- Numérique : schéma explicite 1D, $r = D_e\Delta t/(\varepsilon\Delta x^2) < 1/2$ ; conditions aux limites discrétisées ($s=D_e/(k_D\Delta x)$, $u=D_e/(k_C\Delta x)$) ; boucle avec compteur, `vect_Cprec = vect_C.copy()` indispensable ; front suivi par bilan transitoire, `ifr = int(R/Dx)` ; stockage décimé dans `mat_C`, `vect_t` et `vect_R` (Q21–Q34).
- La conversion est $X_B=R/e$ et `vect_C` contient le profil final. Pour ces données, les temps des deux modèles diffèrent de 3,4 %. Après disparition du front, le profil stationnaire est uniforme (Q35–Q37).

**Pré-requis à revoir** : loi de Fick et bilan de matière local, gaz parfait, développements limités et différences finies (schéma explicite, condition de stabilité), conditions aux limites de transfert, résolution d'équations différentielles à variables séparées, bases de Python/numpy (`zeros`, `linspace`, `range`, recopie de tableau).

**Questions classiques transposables** : Q5 (bilan avec porosité), Q9 (résistances en série), Q12/Q14 (temps caractéristiques et $X_B$), Q16 (effet de l'épaisseur), Q25–Q26 (schéma explicite et stabilité), Q30 (rôle de `vect_Cprec`), Q35 (lecture critique de code de tracé), Q36 (validation d'hypothèse par comparaison de deux modèles).

**Grandeurs numériques de référence**

- Pour le gaz, $C_e\simeq 5{,}38\ \mathrm{mol\,m^{-3}}$. Pour le solide, $V_{\mathrm{mol}B}\simeq 2{,}36\times10^{-5}\ \mathrm{m^3\,mol^{-1}}$.
- Avec $K\simeq 7{,}87\times 10^3$, on a $t_{0e}=t_{0c}\simeq 7{,}87\times10^{-2}\ \mathrm{s}$ et $t_{0i}\simeq 3\,148\ \mathrm{s}$. Le temps total est de 3 148 s en régime stationnaire et de 3 042 s dans la simulation du sujet. Le facteur trouvé en Q16 est 3,25.
- Avec $\varepsilon=0{,}5$ et le pas spatial de la Q26, $0<\Delta t<2{,}21778\times10^{-4}\ \mathrm{s}$. On prévoit $3{,}15\times10^7$ itérations pour le pas choisi, avec $s=u\simeq 3{,}75\times10^{-4}$.
