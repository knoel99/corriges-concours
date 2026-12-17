# CCINP TPC — Modélisation de systèmes physiques ou chimiques 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6054aa23e57c598677af6a6bd9823f705cd41bb6#diff-ccd040cdc46e85c4d6ad82ec1c47b3b43832e31b6c5b263f11f77301ad388eef) |

## Présentation du sujet

Épreuve spécifique filière TPC du concours CCINP, session 2022 (épreuve TPC5MO) : **durée 4 heures, calculatrices autorisées**, sujet de 16 pages en trois parties plus une annexe `numpy`. Thème : **« Étude d'une réaction à solide consommable »**, c'est-à-dire le **modèle à cœur rétrécissant** — une particule solide B réagit avec un fluide A (ex. UO₂ + 4 HF → UF₄ + 2 H₂O, ou 2 ZnS + 3 O₂ → 2 ZnO + 2 SO₂) ; un front de réaction progresse de la surface vers le centre à travers une couche de produit poreux, et le fluide A diffuse dans les pores de cette couche.

**Découpage et notions mobilisées** — 37 questions :

- **Partie I (Q1–Q15)** : porosité, loi de Fick, bilan de matière local sur un volume poreux, conditions aux limites, hypothèse de régime stationnaire, analogie électrique, temps caractéristiques et régimes limitants.
- **Partie II (Q16–Q33)** : résolution numérique en Python par **différences finies, schéma explicite**. On étudie le gaz parfait, la discrétisation, la stabilité, les conditions aux limites et le déplacement du front, puis le stockage des résultats.
- **Partie III (Q34–Q37)** : comparaison des deux approches — tri des données par date, temps total numérique (30 417 663 itérations), profils de concentration.

**Difficulté et gestion du temps** : 4 h pour 37 questions, soit environ 6 minutes par question. La partie I est très guidée. Les bilans de matière des Q5 et Q11 préparent la mise en équation du déplacement du front. Dans la partie II, bien lire le tableau 1 de correspondance entre symboles et objets Python. Réserver du temps pour distinguer les indices d'espace et de temps (Q29–Q33) et pour tracer les trois profils sur le même graphe (Q37).

## Partie I — Mise en équation du modèle à cœur rétrécissant

Cette partie établit l'EDP de diffusion de A dans la couche poreuse, puis en déduit un modèle simplifié (régime stationnaire) donnant le temps écoulé en fonction de la position du front. **Rappels de cours** : porosité ε = volume des pores / volume total, donc $\rho_{\mathrm{app}}=(1-\varepsilon)\rho_s$ ; loi de Fick $\vec{j} = -D\,\overrightarrow{\mathrm{grad}}\,n$ (le flux va des hautes vers les basses concentrations) ; bilan de matière sur un volume élémentaire : accumulation = entrants − sortants ; en régime quasi stationnaire, on néglige l'accumulation de A dans les pores à chaque position du front.

**I.1 — Étude de la diffusion du fluide dans la couche de produit poreux.**

### Q1
> [!INDICATION]
> Comparer les deux volumes utilisés pour une même masse de solide.

> [!INDICATION]
> Exprimer ε en fonction de $\rho_s$ et $\rho_{\mathrm{app}}$, puis encadrer ε entre ses valeurs extrêmes (solide plein / tout vide).

#### Solution
$\rho_s$ rapporte la masse au volume structurel (matière seule), $\rho_{\mathrm{app}}$ au volume total (matière + pores). Le volume total étant supérieur au volume structurel :

$$\boxed{\rho_s > \rho_{\mathrm{app}}}$$

La porosité $\varepsilon=1-\rho_{\mathrm{app}}/\rho_s$ est une fraction volumique de vide, donc comprise entre 0 (solide plein) et 1 (tout vide) :

$$\boxed{0 \leq \varepsilon \leq 1}$$

et, numériquement :

$$\boxed{\varepsilon = 1 - \frac{1\,250}{2\,500} = 0{,}5}$$

### Q2
> [!INDICATION]
> L ≫ 2e et h ≫ 2e rendent les effets de bord négligeables : quelles sont alors les directions de variation du système ?

> [!INDICATION]
> Les deux faces sont exposées au même fluide. Quel plan de symétrie peut-on utiliser ?

#### Solution
Comme $L,h \gg 2e$, on néglige les effets de bord. Par invariance par translation selon $y$ et $z$, on a $\vec j_N(x,y,z,t)\simeq\vec j_N(x,t)$. Le flux est unidirectionnel selon x (normal aux faces) et le front de réaction reste plan ; il se déplace selon x, de chaque face vers l'intérieur. La symétrie par rapport au plan médiateur (x = e) permet de restreindre l'étude à **[0, e]** : en x = 0 la face externe (conditions de transfert externe), en x = e le plan de symétrie (flux nul).

> [!METHODE]
> Dans un problème de diffusion dans une plaque mince, penser d'abord « problème 1D + symétrie » : on étudie une demi-plaque avec une condition de flux nul au plan médian.

**I.2 — Établissement de l'équation de la diffusion de A dans la couche de produit poreux.**

### Q3
> [!INDICATION]
> La loi de Fick est une loi de transport diffusif : que représente chaque grandeur (flux, densité, coefficient) et quelles sont leurs unités SI ?

#### Solution
$\vec{j}_N = -D\,\overrightarrow{\mathrm{grad}}\,n$ : la densité de flux de particules est proportionnelle et **opposée** au gradient de densité — la diffusion transporte la matière des zones concentrées vers les zones diluées (homogénéisation).

- $\vec{j}_N(x,t)$ désigne la densité de flux de particules, en $\mathrm{m^{-2}\,s^{-1}}$.
- $n(x,t)$ est le nombre de particules par unité de volume de fluide, en $\mathrm{m^{-3}}$.
- $D$ est le coefficient de diffusion, en $\mathrm{m^2\,s^{-1}}$.
- $\overrightarrow{\mathrm{grad}}\,n$ est le gradient de $n$, en $\mathrm{m^{-4}}$.

Le flux élémentaire $\mathrm{d}\Phi = \vec{j}_N \cdot \mathrm{d}\vec{S}$ s'exprime en $\mathrm{s^{-1}}$ (particules par seconde).

### Q4
> [!INDICATION]
> Séparer les pores de la structure solide comme sur la figure 3c. Dans quelle zone et dans quel sens se déplace le fluide A ?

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
> [!INDICATION]
> Bilan de conservation sur le volume élémentaire : entrants − sortants = accumulation. Attention : A n'occupe que le volume poreux ε·S·dx, pas le volume structurel.

> [!INDICATION]
> Passer à la limite dx → 0 (dérivée partielle de $j_N$ selon $x$) et utiliser la loi de Fick pour faire apparaître la dérivée seconde de n.

#### Solution
La réaction est localisée au front. Dans la tranche poreuse, la différence des flux alimente donc uniquement l'accumulation dans le volume $\varepsilon S\,\mathrm{d}x$.

$$\Phi(x) - \Phi(x+\mathrm{d}x) = \varepsilon\,S\,\mathrm{d}x\,\frac{\partial n}{\partial t}$$

En divisant par $S\,\mathrm{d}x$ et en faisant tendre $\mathrm{d}x$ vers zéro, on obtient

$$\varepsilon\,\frac{\partial n}{\partial t}=-\frac{\partial j_N}{\partial x}.$$

Dans la représentation de la figure 3c, pour des pores rectilignes parallèles à $x$, le flux à travers la section ouverte $\varepsilon S$ vaut $-D\,\varepsilon S\,\partial n/\partial x$. Rapporté à la section totale, il donne $j_N=-\varepsilon D\,\partial n/\partial x$.

Plus généralement, on écrit $j_N=-D_e\,\partial n/\partial x$, où $D_e$ tient compte de la porosité et de la géométrie des pores. Ce coefficient étant supposé constant, on obtient

$$\boxed{\varepsilon\,\frac{\partial n}{\partial t} = D_e\,\frac{\partial^2 n}{\partial x^2}}$$

En divisant par la constante d'Avogadro $N_A$, on retrouve pour $C=n/N_A$ l'équation (1) du sujet

$$\boxed{\varepsilon\,\frac{\partial C}{\partial t} = D_e\,\frac{\partial^2 C}{\partial x^2}}$$

> [!PIEGE]
> L'erreur classique est d'oublier le ε dans le terme d'accumulation : A ne diffuse que dans les pores, le volume utile est ε·S·dx et non S·dx.

**Signe des conditions aux limites.** Les équations (2) et (3) imprimées portent $+D_e\,\partial C/\partial x$. Or $C$ décroît vers le front et le flux entrant est positif selon $+x$. Pour respecter la loi de Fick et les relations (4) et (5), on retient donc

$$-D_e\,\frac{\partial C}{\partial x}\Big|_{x=0} = k_D\,(C_e - C_s)$$

$$-D_e\,\frac{\partial C}{\partial x}\Big|_{x=x_f} = k_C\,C_f$$

### Q6
> [!INDICATION]
> Dans (2), déterminer l'unité du gradient de concentration puis la comparer, après multiplication par $D_e$, à celle du terme de transfert.

#### Solution
Le signe ne change pas l'analyse dimensionnelle. Chaque membre a pour unité m²·s⁻¹ × mol·m⁻⁴ = m·s⁻¹ × mol·m⁻³ = **mol·m⁻²·s⁻¹** : les conditions sont homogènes (ce sont des densités de flux molaire).

Origine : en x = 0, le flux traversant la couche limite externe (loi de transfert : $k_D(C_e-C_s)$, analogue à $j_{\mathrm{th}}=h(T_s-T_f)$) égale le flux diffusif entrant dans la couche poreuse ; en $x=x_f$, le flux diffusif arrivant égale le flux consommé par la réaction, du premier ordre en $C_f$ ($k_C$ en m·s⁻¹).

**I.3 — Modèle simplifié : hypothèse du régime stationnaire pour la phase fluide.**

### Q7
> [!INDICATION]
> Poser ∂C/∂t = 0 dans l'équation (1) : que devient la dérivée seconde ? Que peut-on dire du profil et du flux ?

#### Solution
En régime stationnaire, $\partial^2 C/\partial x^2 = 0$ : le profil est linéaire, $\partial C/\partial x$ est constant.

D’après la loi de Fick, la densité de flux molaire $-D_e\,\partial C/\partial x$ est uniforme sur la section $S$ orientée vers les $x$ croissants. Son intégrale sur cette section donne la relation (4).

$$\boxed{F_A = -D_e\,S\,\frac{\partial C}{\partial x} = \text{constante en }x}$$

Le flux molaire est **uniforme dans toute la couche poreuse** (pas d'accumulation de A dans les pores).

### Q8
> [!INDICATION]
> Partir de (4). Quelle grandeur peut-on sortir de l'intégrale en espace grâce à la Q7 ?

#### Solution
À position du front fixée, $F_A$ est indépendant de l'abscisse. En séparant les variables dans (4), puis en intégrant de $0$ à $x$, on obtient

$$F_A\int_0^x\mathrm{d}u=-D_e S\int_{C_s}^{C_x}\mathrm{d}C.$$

Ainsi $F_A x=D_e S(C_s-C_x)$. Pour $0<x\leq x_f$, il vient

$$\boxed{F_A = \frac{D_e\,S}{x}\,(C_s - C_x)}$$

### Q9
> [!INDICATION]
> Lire les dénominateurs des trois fractions de (5). Quelle distance le fluide parcourt-il dans la couche poreuse avant d'atteindre le front ?

> [!INDICATION]
> Le flux est le même dans les trois résistances en série : sommer les chutes de « potentiel » et écrire $F_A=C_e/R_{\mathrm{eq}}$.

#### Solution
Dans la figure 5, les concentrations successives sont $C_e$, $C_s$, $C_f=C(x_f)$ et $0$. Les trois résistances de (5) sont

- $R_{\mathrm{cl}}=1/(k_D S)$ pour la couche limite,
- $R_{\mathrm{sp}}=x_f/(D_e S)$ pour la couche poreuse,
- $R_{\mathrm{f}}=1/(k_C S)$ pour la réaction au front.

En additionnant les trois différences de concentration, on obtient $C_e=F_A(R_{\mathrm{cl}}+R_{\mathrm{sp}}+R_{\mathrm{f}})$. Ainsi

$$\boxed{F_A = \frac{C_e}{R_{\mathrm{eq}}}}$$

avec

$$\boxed{R_{\mathrm{eq}} = \frac{1}{S}\left(\frac{1}{k_D} + \frac{x_f}{D_e} + \frac{1}{k_C}\right)}$$

> [!METHODE]
> Lorsque plusieurs étapes en série sont traversées par le même flux, leurs résistances s'ajoutent.

### Q10
> [!INDICATION]
> Pendant dt, la réaction consomme $F_A\,\mathrm{d}t$ moles de A ; relier la quantité de B consommée à celle de A par le coefficient stœchiométrique ν.

#### Solution
Chaque mole de A qui arrive au front consomme $\nu$ moles de B. La quantité de B encore présente varie donc de $\mathrm{d}N_B=-\nu F_A\,\mathrm{d}t$. On retrouve

$$\boxed{F_A = -\frac{1}{\nu}\,\frac{\mathrm{d}N_B}{\mathrm{d}t}}$$

$N_B$ **décroît** au cours du temps ($F_A>0$, donc $\mathrm{d}N_B/\mathrm{d}t<0$), de $N_{B0}$ jusqu'à 0.

### Q11
> [!INDICATION]
> Exprimer la quantité de B dans la tranche $[x,e]$. Pour quelle borne gauche cette quantité varie-t-elle à mesure que le front avance ?

#### Solution
Pour $x_f\leq x\leq e$, la tranche de solide B comprise entre $x$ et $e$ a pour volume $S(e-x)$. En divisant sa masse par $M_B$, on obtient

$$N_B(x) = \frac{\rho_B\,S\,(e-x)}{M_B}$$

La quantité totale de B restante dans la demi-plaque est $N_B(x_f(t))$. Sa dérivée par rapport au temps vaut

$$\frac{\mathrm{d}N_B}{\mathrm{d}t}=-\frac{\rho_B S}{M_B}\,\frac{\mathrm{d}x_f}{\mathrm{d}t}.$$

En notant $x=x_f(t)$ dans la relation de la Q10, on obtient

$$\boxed{F_A = Q\,\frac{\mathrm{d}x}{\mathrm{d}t}}$$

avec :

$$\boxed{Q = \frac{\rho_B\,S}{\nu\,M_B}}$$

### Q12
> [!INDICATION]
> Égaler l'expression de $F_A$ de la Q9 (au front, $x=x_f$) et celle de la Q11, puis séparer les variables t et x.

> [!INDICATION]
> Intégrer de $0$ à $x_f$, puis faire apparaître le rapport $x_f/e$ dans chaque terme.

#### Solution
$$Q\,\frac{\mathrm{d}x}{\mathrm{d}t} = \frac{C_e S}{\frac{1}{k_D} + \frac{x}{D_e} + \frac{1}{k_C}}$$

d'où :

$$\mathrm{d}t = K\left(\frac{1}{k_D} + \frac{x}{D_e} + \frac{1}{k_C}\right)\mathrm{d}x$$

avec $K = \frac{Q}{C_e S} = \frac{\rho_B}{\nu C_e M_B}$. L'intégration donne :

$$t_f = K\left(\frac{x_f}{k_D} + \frac{x_f^2}{2D_e} + \frac{x_f}{k_C}\right)$$

En utilisant $t_{0e}=Ke/k_D$, $t_{0i}=Ke^2/(2D_e)$ et $t_{0c}=Ke/k_C$, on obtient

$$\boxed{t_f = t_{0e}\,\frac{x_f}{e} + t_{0i}\left(\frac{x_f}{e}\right)^2 + t_{0c}\,\frac{x_f}{e}}$$

### Q13
> [!INDICATION]
> Où les deux fronts se rejoignent-ils ? Porter cette abscisse dans la relation de la Q12.

#### Solution
La consommation totale correspond à $x_f=e$. La Q12 donne alors

$$\boxed{t_0 = t_{0e} + t_{0i} + t_{0c}}$$

### Q14
> [!INDICATION]
> Calculer d'abord la somme pour la première épaisseur. Repérer ensuite les puissances de $e$ dans les expressions de la Q12.

#### Solution
Pour la première épaisseur, la Q13 donne

$$\boxed{t_{01}=(60{,}0+300+120)\,\mathrm{s}=480\,\mathrm{s}}$$

Les temps $t_{0e}$ et $t_{0c}$ sont proportionnels à $e$, et $t_{0i}$ est proportionnel à $e^2$. Si $e_2=2e_1$, on obtient

- $t_{0e}' = 2 \times 60 = 120$ s ;
- $t_{0i}' = 4 \times 300 = 1\,200$ s ;
- $t_{0c}' = 2 \times 120 = 240$ s.

$$\boxed{t_{02}=(120+1\,200+240)\,\mathrm{s}=1\,560\,\mathrm{s}}$$

Le rapport $t_{02}/t_{01}$ vaut donc $3{,}25$.

> [!PIEGE]
> Ne pas conclure « $t_0$ est multiplié par 2 » : le terme diffusif en e² domine ici, d'où un facteur 3,25 et non 4.

### Q15
> [!INDICATION]
> Comparer le temps de diffusion interne à chacun des deux autres temps caractéristiques, puis simplifier par $K e$.

#### Solution
$t_{0i} \gg t_{0e}, t_{0c}$ s'écrit $\frac{e^2}{2D_e} \gg \frac{e}{k_D}$ et $\frac{e^2}{2D_e} \gg \frac{e}{k_C}$, soit :

$$\boxed{k_D \gg \frac{2D_e}{e}}$$

$$\boxed{k_C \gg \frac{2D_e}{e}}$$

#### Compléments de cours — Partie I (porosité, diffusion, modèle à cœur rétrécissant)

**Porosité et masses volumiques.** Pour un matériau poreux de masse $m$, de volume structurel $V_s$ et de volume total $V_{\mathrm{tot}}=V_s+V_{\mathrm{pores}}$, on a $\rho_s=m/V_s$ et $\rho_{\mathrm{app}}=m/V_{\mathrm{tot}}$.

On en déduit $\rho_{\mathrm{app}}=(1-\varepsilon)\rho_s$ avec $\varepsilon=V_{\mathrm{pores}}/V_{\mathrm{tot}}$ (Q1 : ε = 0,5 ici).

**Loi de Fick et équation de la diffusion.** $\vec{j}_N = -D\,\overrightarrow{\mathrm{grad}}\,n$ ; le bilan de matière dans un milieu homogène de coefficient $D$ constant donne $\partial n/\partial t=-\partial j_N/\partial x=D\,\partial^2 n/\partial x^2$ en géométrie plane. Dans un milieu poreux, seul le volume des pores ε·V contient le fluide mobile : $\varepsilon\frac{\partial C}{\partial t} = D_e\frac{\partial^2 C}{\partial x^2}$ en géométrie 1D (Q5). Le coefficient de diffusion effectif $D_e$ intègre la porosité, la tortuosité et la section utile des pores.

**Conditions aux limites de transfert.** À la surface externe, le flux se conserve en l'absence d'accumulation. Côté couche limite externe, on écrit une loi de transfert du type Newton : flux = $k_D(C_e-C_s)$ ($k_D$ en m·s⁻¹, homogène à une vitesse). Au front de réaction, la réaction de surface, supposée du premier ordre, consomme le flux arrivant : flux = $k_C C_f$ (Q6).

**Régime stationnaire et analogie électrique.** Si ∂C/∂t ≈ 0, l'EDP devient ∂²C/∂x² = 0 : profil linéaire, flux $F_A=-D_e S\,\partial C/\partial x$ uniforme (Q7–Q8).

Les trois étapes (couche limite, couche poreuse d'épaisseur $x_f$, réaction) traversées par le même flux $F_A$ se comportent comme des résistances en série : $C_e - 0 = F_A(R_{\mathrm{cl}} + R_{\mathrm{sp}} + R_{\mathrm{f}})$ avec $R_{\mathrm{cl}} = 1/(k_D S)$, $R_{\mathrm{sp}} = x_f/(D_e S)$, $R_{\mathrm{f}} = 1/(k_C S)$ (Q9).

**Bilan sur le solide et temps caractéristiques.** Le front consomme, pendant $\mathrm{d}t$, $\nu F_A\,\mathrm{d}t$ moles de B (Q10). Comme $N_B=\rho_B S(e-x_f)/M_B$, on obtient $F_A=Q\,\mathrm{d}x_f/\mathrm{d}t$ avec $Q=\rho_B S/(\nu M_B)$ (Q11).

La séparation des variables livre $t_f=t_{0e}(x_f/e)+t_{0i}(x_f/e)^2+t_{0c}(x_f/e)$ (Q12), puis $t_0=t_{0e}+t_{0i}+t_{0c}$ (Q13). Les termes de transfert externe et de réaction sont proportionnels à $e$, celui de diffusion interne à $e^2$. Cela explique le facteur 3,25 de la Q14 quand on double l'épaisseur. La diffusion interne domine si $k_D,k_C\gg 2D_e/e$ (Q15).

## Partie II — Résolution numérique du problème

Cette partie vérifie numériquement la validité des hypothèses du modèle simplifié. On utilise un schéma explicite aux différences finies. Bien distinguer la date $t_k$ de l'indice $k$, et la position $Y_k$ du front de son indice sur le maillage.

On reprend les données du code Python 1. La demi-épaisseur vaut $e=1{,}00\times10^{-3}\,\mathrm{m}$, la porosité $\varepsilon=0{,}500$ et le coefficient de diffusion effectif $D_e=1{,}25\times10^{-6}\,\mathrm{m^2\,s^{-1}}$. Les constantes de transfert et de réaction valent $k_D=k_C=100\,\mathrm{m\,s^{-1}}$.

Le solide est caractérisé par $M_B=0{,}0975\,\mathrm{kg\,mol^{-1}}$, $\rho_B=4\,130\,\mathrm{kg\,m^{-3}}$ et $\nu=1$. Le code fixe $R=8{,}31\,\mathrm{J\,mol^{-1}\,K^{-1}}$ et $T=(900+273)\,\mathrm{K}$. Les variables du préambule sont globales et NumPy est importé sous le nom `np`.

### Q16
> [!INDICATION]
> Quelle pression faut-il utiliser dans la loi des gaz parfaits pour le seul dioxygène ?

> [!INDICATION]
> Reprendre les valeurs de `xO2`, `P`, `R` et `T` du préambule, en unités SI.

#### Solution
Le fluide A réactif est le dioxygène. Pour un gaz parfait, la concentration molaire totale vaut $P/(RT)$. On la multiplie par la fraction molaire de dioxygène.

$$C_e=x_{\mathrm{O}_2}\,\frac{P}{R\,T}=0{,}210\times\frac{2{,}50\times10^5}{8{,}31\times1\,173}$$

$$\boxed{C_e\approx 5{,}39\ \mathrm{mol\cdot m^{-3}}}$$

### Q17
> [!INDICATION]
> Généraliser la Q16 à une fraction molaire quelconque. La constante `R` est déjà définie.

#### Solution
```python
def Cgaz(x, P, T):
    return x * P / (R * T)       # concentration molaire en mol·m-3 (P en Pa, T en K)
```

### Q18
> [!INDICATION]
> Comparer les longueurs caractéristiques proposées à la demi-épaisseur, dans la même unité.

#### Solution
Les deux longueurs à comparer à $e$ sont ici égales puisque $k_D=k_C$.

$$\frac{2D_e}{k_D}=\frac{2D_e}{k_C}=2{,}50\times10^{-8}\,\mathrm{m}$$

La demi-épaisseur $e$ est $4{,}00\times10^4$ fois plus grande que chacune de ces longueurs. Les deux inégalités de la Q15 sont vérifiées. **Le transport interne est bien limitant.**

### Q19
> [!INDICATION]
> Identifier le terme dominant de la somme obtenue en Q13. Utiliser la valeur de $K$ fournie en Q19.

#### Solution
D'après les Q12, Q13 et Q18, on peut négliger $t_{0e}$ et $t_{0c}$ devant $t_{0i}$. Avec la valeur imposée $K=7{,}86\times10^3$, on trouve

$$t_{0i}=K\frac{e^2}{2D_e}=7{,}86\times10^3\,\frac{(1{,}00\times10^{-3})^2}{2\times1{,}25\times10^{-6}}\ \mathrm{s}$$

$$\boxed{t_0\simeq t_{0i}=3\,144\ \mathrm{s}}$$

Si on conserve tous les chiffres de $C_e$ dans la formule de la Q12, on obtient $K\simeq 7\,864{,}75$ et $t_{0i}\simeq 3\,146\ \mathrm{s}$. C'est cohérent avec la valeur arrondie $3{,}15\times10^3\ \mathrm{s}$ donnée aux Q26 et Q36.

### Q20
> [!INDICATION]
> Repérer sur la figure 6 les indices des deux extrémités. Combien de points faut-il pour matérialiser 30 intervalles ?

#### Solution
L'intervalle $[0,e]$ découpé en 30 parties comporte **N = 30** intervalles, donc 31 points (indices de 0 à $N$).

```python
N = 30
Dx = e / N                              # environ 3,33·10-5 m
vec_x = np.linspace(0, e, N + 1)       # 31 abscisses de 0 à e
```

On a $\Delta x=e/N\simeq3{,}33\times10^{-5}\,\mathrm{m}$.

### Q21
> [!INDICATION]
> DL de C(x, t+Δt) en t à l'ordre 1, au point (x, t).

#### Solution
$$\boxed{C(x, t+\Delta t) = C(x,t) + \Delta t\,\frac{\partial C}{\partial t}\bigg|_{x,t} + o(\Delta t)}$$

### Q22
> [!INDICATION]
> Identifier $C(x_i,t_k+\Delta t)$ et $C(x_i,t_k)$ dans le développement de la Q21 et isoler la dérivée partielle.

#### Solution
$$\boxed{\frac{\partial C}{\partial t}\bigg|_{x_i,t_k} \approx \frac{C_{i,k+1} - C_{i,k}}{\Delta t}}$$

### Q23
> [!INDICATION]
> À quel ordre apparaît la dérivée seconde dans le développement en $\Delta x$ ?

#### Solution
Les DL ont été faits **à l'ordre 2 en espace**.

### Q24
> [!INDICATION]
> Remplacer les deux dérivées dans (1) par leurs différences finies. Regrouper les coefficients qui multiplient la différence seconde.

#### Solution
En combinant l'équation (1), la dérivée temporelle approchée de la Q22 et l'approximation (6) de la dérivée seconde, on obtient le bilan discrétisé

$$\varepsilon\,\frac{C_{i,k+1} - C_{i,k}}{\Delta t} = D_e\,\frac{C_{i+1,k} - 2C_{i,k} + C_{i-1,k}}{(\Delta x)^2}$$

En isolant $C_{i,k+1}$, on retrouve le schéma explicite (7)

$$\boxed{C_{i,k+1} = C_{i,k} + r\,(C_{i+1,k} - 2C_{i,k} + C_{i-1,k})}$$

avec :

$$\boxed{r = \frac{D_e\,\Delta t}{\varepsilon\,(\Delta x)^2}}$$

> [!METHODE]
> Le nombre $r$ est sans dimension. À $\Delta t$ fixé, diviser $\Delta x$ par deux multiplie $r$ par quatre. Vérifier de nouveau la condition de stabilité après tout changement de maillage.

### Q25
> [!INDICATION]
> Isoler Δt dans r < 1/2 et faire l'application numérique avec ε = 0,5, Dx = 3,33·10⁻⁵ m, $D_e=1{,}25\times10^{-6}\,\mathrm{m^2\,s^{-1}}$.

#### Solution
La condition de convergence admise $r<1/2$ s'écrit

$$\Delta t < \frac{\varepsilon\,(\Delta x)^2}{2D_e} = \frac{0{,}5 \times (3{,}33\times 10^{-5})^2}{2{,}5\times 10^{-6}}$$

La borne supérieure vaut donc

$$\boxed{\Delta t_{\mathrm{lim}}\simeq 2{,}22\times 10^{-4}\ \mathrm{s}}$$

Le pas doit rester strictement inférieur à cette borne. La valeur choisie $\Delta t=1{,}00\times10^{-4}\,\mathrm{s}$ convient ($r\simeq 0{,}225$).

### Q26
> [!INDICATION]
> Quelle durée physique représente une itération ?

#### Solution
Le nombre d'itérations est le rapport de la durée totale au pas de temps. Avec la durée donnée dans cette question, on obtient

$$\boxed{\frac{t_0}{\Delta t}\simeq \frac{3{,}15\times10^3}{1{,}00\times10^{-4}} = 3{,}15\times10^7}$$

Il faut donc environ **31 500 000 itérations**. Le code Python 2 prévoit un maximum de `ItMax = 32000000`.

### Q27
> [!INDICATION]
> Au front, de quel côté se situe le dernier point de la couche poreuse ?

> [!INDICATION]
> Écrire la densité de flux selon $+x$ à partir des deux dernières concentrations. Contrôler le signe du coefficient obtenu.

#### Solution
Au front, on approche la dérivée par une différence à gauche. On note $i=i_{\mathrm{fr}}$ pour alléger l'écriture. Avec le signe de flux justifié avant la Q6, la condition (3) devient

$$-D_e\,\frac{C_{i,k}-C_{i-1,k}}{\Delta x}=k_C C_{i,k}.$$

En regroupant les termes, $(D_e+k_C\Delta x)C_{i,k}=D_e C_{i-1,k}$. On identifie le coefficient de $C_{i-1,k}$ dans $C_{i,k}=p_3 C_{i-1,k}$. On en déduit

$$\boxed{p_3=\frac{D_e}{D_e+k_C\Delta x}\simeq3{,}75\times10^{-4}}$$

Avec le signe $+$ imprimé dans (3), on obtiendrait $p_3=D_e/(D_e-k_C\Delta x)<0$ pour ces données. Cela donnerait une concentration négative au front dès que $C_{i-1,k}>0$.

### Q28
> [!INDICATION]
> Relire la définition de $k$ sous la Q20 et tenir compte de la borne exclue de `range`.

#### Solution
L'indice $k$ prend `ItMax` valeurs à partir de zéro, de $0$ à $\mathrm{ItMax}-1$. La ligne 23 est donc `for k in range(ItMax):`.

### Q29
> [!INDICATION]
> Distinguer les deux bords des points intérieurs. Pour chaque ligne, repérer les valeurs déjà mises à jour.

> [!INDICATION]
> L'affectation de la ligne 5 réserve-t-elle un nouvel espace mémoire ?

#### Solution
Le code Python 3 vise à passer de $t_k$ à $t_{k+1}$. Au départ, `vec_C` et `vec_Cprec` doivent contenir le même profil à $t_k$ dans deux tableaux distincts.

- **Ligne 1.** La ligne calcule `vec_C[0]` à la surface par la relation $C_0=p_1C_e+p_2C_1$. À ce stade, `vec_C[1]` contient encore la valeur du pas précédent.
- **Lignes 2 et 3.** Pour $1\le i<i_{\mathrm{fr}}$, on applique (7) avec les trois valeurs de `vec_Cprec` aux indices $i-1, i, i+1$. Les poids sont respectivement $r$, $1-2r$ et $r$.
- **Ligne 4.** Au front, on multiplie par $p_3$ la valeur de `vec_C[ifr - 1]` qui vient d'être calculée. Les points au-delà du front restent à zéro.
- **Ligne 5.** Il faut conserver le nouveau profil pour le pas suivant. Or `vec_Cprec = vec_C` donne deux noms au même tableau. Pour conserver deux tableaux distincts, on remplace cette ligne par `vec_Cprec[:] = vec_C`.

Pour imposer les deux conditions aux limites à $t_{k+1}$, il faut exécuter la ligne 1 après la boucle intérieure si `ifr >= 2`. Si `ifr == 1`, les deux conditions sont couplées. En substituant $C_1=p_3 C_0$ dans $C_0=p_1 C_e+p_2 C_1$, on trouve $C_0=p_1 C_e/(1-p_2p_3)$, puis $C_1=p_3 C_0$.

Enfin, dans le code Python 2, la définition de la ligne 14 doit accepter l'argument de la ligne 31, soit `def calcul_concentrations(ifr):`.

> [!PIEGE]
> Si les deux noms désignent le même tableau, le calcul en $i$ lit en $i-1$ une valeur qui vient de changer. La copie par tranches suppose deux tableaux distincts dès l'initialisation. On peut aussi employer `vec_Cprec = vec_C.copy()` en veillant à la portée de la variable.

### Q30
> [!INDICATION]
> Vérifier l'instant auquel les concentrations de (8) sont prises et l'unité de l'incrément de position.

#### Solution
En isolant $Y_{k+1}$ dans (8), on obtient

$$Y_{k+1}=Y_k-\frac{D_e V_{\mathrm{mol},B}\,\Delta t}{\Delta x}\left(C_{i_{\mathrm{fr}},k+1}-C_{i_{\mathrm{fr}}-1,k+1}\right).$$

Après le calcul des concentrations à $t_{k+1}$, pour `ifr >= 1`, on met à jour la variable `Y` qui contient $Y_k$.

```python
Y = Y - De * VmolB * Dt * (vec_C[ifr] - vec_C[ifr - 1]) / Dx
```

Le volume molaire $V_{\mathrm{mol},B}=M_B/\rho_B\simeq2{,}36\times10^{-5}\,\mathrm{m^3\,mol^{-1}}$ **multiplie** le flux molaire par unité de surface pour donner une vitesse. Le gradient étant négatif, $Y$ augmente.

### Q31
> [!INDICATION]
> Combien de pas d'espace entiers tiennent dans une épaisseur $Y_k$ ?

#### Solution
Au début du pas, la variable globale `Y` vaut $Y_k\geq0$. La conversion en entier donne alors la partie entière du rapport $Y_k/\Delta x$.

```python
def calcul_ifr():
    return int(Y / Dx)
```

Tant que $0\leq Y_k<\Delta x$, cette fonction renvoie zéro. Il faut traiter le démarrage séparément avant d'appliquer les Q29 et Q30, car `vec_C[-1]` désigne le dernier élément du tableau et aucun voisin à gauche du front n'existe alors.

### Q32
> [!INDICATION]
> Examiner l'affectation `mat_C[:, j] = vec_C`, puis distinguer le nombre de places allouées du nombre de dates effectivement enregistrées.

#### Solution
Le code Python 2 fixe `ItMax = 32000000`. Il réserve `1 + ItMax // 100000`, soit **321** emplacements temporels, en comptant la date initiale.

- `mat_C` a pour dimensions **(31, 321)**. Les $N+1=31$ lignes correspondent aux abscisses et chaque colonne `mat_C[:, j]` contient un profil.
- `vec_t` a pour dimension **(321,)**, avec une date par colonne.
- `vec_Y` contient les indices du front d'après le tableau 1. Le code ne montre pas son remplissage. Avec un indice par valeur de `k`, sa dimension est **(ItMax,)**, soit 32 000 000 éléments. Si on sauvegarde ces indices uniquement aux mêmes dates que `vec_t`, on réserve **(321,)**.

Avec `range(ItMax)`, le dernier multiple de 100 000 atteint par la boucle complète est 31 900 000. Les indices de stockage vont donc de 0 à 319. L'emplacement 320 est réservé mais inutilisé.

### Q33
> [!INDICATION]
> Que calcule l'opérateur `%` ? Examiner d'abord le tout premier passage dans la boucle.

#### Solution
Le test `k % 100000 == 0` de la ligne 34 est vrai si le reste de la division de $k$ par $100\,000$ est nul. La fonction `stockage(k)` est donc appelée tous les 100 000 pas, à commencer par **$k=0$ et $k=100\,000$**. Les colonnes 0 et 1 correspondent aux dates $0$ et $10\,\mathrm{s}$.

#### Compléments de cours — Partie II (différences finies, schéma explicite)

**Concentration d'un gaz parfait.** $C_{\mathrm{tot}}=P/(RT)$ ; la concentration d'une espèce de fraction molaire x vaut C = x·P/(R·T) (Q16 : $C_e\simeq5{,}39\,\mathrm{mol\,m^{-3}}$ pour O₂ à 2,5 bars et 1173 K). La fonction `Cgaz(x, P, T)` (Q17) ne fait que ce calcul en unités SI.

**Discrétisation.** On découpe [0, e] en N = 30 intervalles : N+1 = 31 points, Dx = e/N ≈ 3,33·10⁻⁵ m, `vec_x = np.linspace(0, e, N+1)` (Q20). En temps, $t_k=k\Delta t$, 0 ≤ k < ItMax. Les DL donnent (Q21–Q23) : $\partial C/\partial t|_{x_i,t_k} \approx (C_{i,k+1}-C_{i,k})/\Delta t$ (ordre 1 en temps) et $\partial^2 C/\partial x^2|_{x_i,t_k} \approx (C_{i+1,k} - 2C_{i,k} + C_{i-1,k})/(\Delta x)^2$ (ordre 2 en espace).

**Schéma explicite et stabilité.** L'EDP (1) discrétisée donne $C_{i,k+1} = C_{i,k} + r(C_{i+1,k} - 2C_{i,k} + C_{i-1,k})$ avec $r = D_e\Delta t/(\varepsilon\Delta x^2)$ (Q24). Le schéma explicite est **conditionnellement stable**. Le critère imposé est $r<1/2$, soit $\Delta t < \varepsilon\Delta x^2/(2D_e) \approx 2{,}22\times10^{-4}$ s (Q25). Avec le pas choisi, la durée proposée nécessite environ $3{,}15\times10^7$ itérations (Q26).

**Conditions aux limites discrétisées.** La récurrence (7) ne s'applique qu'aux points intérieurs. À la surface, en posant $s=D_e/(k_D\Delta x)$, la condition (2) corrigée donne $C_{0,k}=(C_e+s C_{1,k})/(1+s)$. Ainsi $p_1=1/(1+s)$ et $p_2=s/(1+s)$.

Au front, si $u=D_e/(k_C\Delta x)$, alors $p_3=u/(1+u)$ (Q27). Comme $s$ et $u$ sont très petits, on retrouve les valeurs limites du régime de diffusion interne.

**Structure du programme.** Dans la boucle du code Python 2, on détermine l'indice du front à partir de $Y_k$ avant d'appliquer le schéma aux concentrations. La mise à jour de $Y$ par (8) utilise ensuite le nouveau profil. Pour conserver les dates indiquées par `stockage(k)`, il faut réserver le rang $k=0$ à l'état initial et enregistrer au rang $k$ le profil à $t_k$.

**Pièges usuels en Python.** Distinguer l'indice spatial `i` de l'indice du front `ifr`, et la date d'indice `k` de la colonne de stockage `j`. Une affectation entre deux noms de tableaux ne copie pas leurs éléments.

## Partie III — Comparaison entre les deux modèles

**Rappel** : la figure 7 compare les taux de conversion $X_B(t)=x_f(t)/e$ obtenus par le modèle stationnaire (partie I) et par la résolution de l'EDP (partie II) ; la résolution EDP prédit une consommation totale après 30 417 663 itérations.

### Q34
> [!INDICATION]
> Observer ce que devient l'élément `x` extrait du tableau et chercher un éventuel appel à la fonction `tri` dans son propre corps.

#### Solution
Le code Python 4 effectue un **tri par insertion**. Il est itératif. Les boucles `for` et `while` réalisent le tri sans que la fonction `tri` s'appelle elle-même.

### Q35
> [!INDICATION]
> Dans la comparaison, repérer le triplet déjà en place et le triplet à insérer. Où se trouve la date dans chacun ?

#### Solution
La date est la deuxième composante de chaque triplet, donc celle d'indice 1. Pour trier `Dsimu` par dates croissantes, on remplace la ligne 6 par

```python
while j > 0 and T[j - 1][1] > x[1]:
```

Les lignes 7 à 9 continuent à déplacer les triplets entiers.

> [!METHODE]
> La comparaison porte sur la clé de tri. Le décalage porte sur tout l'enregistrement, de sorte que position, date et concentration restent associées. L'inégalité stricte conserve l'ordre initial des triplets de même date.

### Q36
> [!INDICATION]
> Convertir le nombre d'itérations en secondes. Comparer à la durée stationnaire indiquée et vérifier le sens de l'écart avec la figure 7.

#### Solution
Le temps total de consommation prédit par la résolution de l'EDP vaut

$$t_{\mathrm{num}}=30\,417\,663 \times 1{,}00\times 10^{-4}\ \mathrm{s} = 3\,041{,}7663\ \mathrm{s}$$

$$\boxed{t_{\mathrm{num}} \approx 3\,042\ \mathrm{s}}$$

Par rapport à la durée stationnaire $t_0=3\,150\ \mathrm{s}$ donnée dans la question, l'écart vaut environ $108\ \mathrm{s}$, soit

$$\frac{t_0-t_{\mathrm{num}}}{t_0}\approx 3{,}44\ \%.$$

Le modèle stationnaire **surestime légèrement la durée**. Sur la figure 7, la courbe en pointillés atteint effectivement la conversion totale avant la courbe pleine. L'accord à quelques pour cent près rend l'approximation quasi stationnaire acceptable pour estimer cette durée dans les conditions étudiées.

### Q37
> [!INDICATION]
> En régime de diffusion interne limitante, quelles sont les valeurs de $C_s$ et $C_f$ (comparer $k_D$ et $k_C$ à $D_e/x_f$) ? En régime stationnaire, quelle est la forme du profil dans la couche poreuse ?

> [!INDICATION]
> Comparer deux instants voisins de la fin de la réaction. Quelle condition au centre remplace la consommation au front lorsque tout le solide B a disparu ?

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

> [!PIEGE]
> Le profil approché en $1-x/x_f$ suppose une résistance de diffusion dominante et ne s'applique pas au démarrage, quand $x_f=0$.

## Bilan

**Méthodes à retenir**

- Porosité $\varepsilon=1-\rho_{\mathrm{app}}/\rho_s$ ; loi de Fick ; bilan sur volume élémentaire poreux (le ε va dans l'accumulation) → EDP $\varepsilon\partial C/\partial t = D_e\partial^2 C/\partial x^2$ (Q1–Q5).
- Conditions aux limites de transfert : continuité des flux, analogie loi de Newton ($k_D$ en couche limite, $k_C$ au front, unités m·s⁻¹) (Q6).
- Régime stationnaire = profil linéaire + flux uniforme + **résistances en série** $R_{\mathrm{eq}} = (1/k_D + x_f/D_e + 1/k_C)/S$, $F_A = C_e/R_{\mathrm{eq}}$ (Q7–Q9).
- Cinétique du cœur rétrécissant : $F_A = -\frac{1}{\nu}\frac{\mathrm{d}N_B}{\mathrm{d}t} = Q\frac{\mathrm{d}x_f}{\mathrm{d}t}$, $Q = \rho_B S/(\nu M_B)$ ; séparation des variables → $t_f = t_{0e}(x_f/e) + t_{0i}(x_f/e)^2 + t_{0c}(x_f/e)$, $X_B = x_f/e$, $t_0 = t_{0e}+t_{0i}+t_{0c}$ (Q10–Q15). Doubler l'épaisseur multiplie $t_0$ par 3,25 dans l'exemple de la Q14. Le régime limitant est celui dont le temps caractéristique est très supérieur aux deux autres (Q15).
- Numérique : schéma explicite 1D, $r = D_e\Delta t/(\varepsilon\Delta x^2) < 1/2$ ; conditions aux limites discrétisées (Q27). Dans la boucle, conserver deux profils distincts, suivre le front par le bilan (8) et ranger un profil par colonne de `mat_C` (Q28–Q33).
- **Comparaison** (Q34–Q37). Le tri par insertion utilise la date comme clé. Le modèle stationnaire donne 3 150 s contre 3 042 s pour la résolution numérique. Le profil de concentration est affine dans les pores tant que le front consomme A, puis uniforme après épuisement et retour à l'équilibre.

**Pré-requis à revoir** : loi de Fick et bilan de matière local, gaz parfait, développements limités et différences finies (schéma explicite, condition de stabilité), conditions aux limites de transfert, résolution d'équations différentielles à variables séparées, bases de Python/numpy (`zeros`, `linspace`, `range`, recopie de tableau, tri par insertion).

**Questions classiques transposables** : Q5 (bilan avec porosité), Q9 (résistances en série), Q12–Q14 (temps caractéristiques et effet de la taille), Q24–Q25 (schéma explicite et stabilité), Q29 (copie de tableaux), Q35 (choix de la clé de tri), Q36 (comparaison de deux modèles).

**Grandeurs numériques de référence** : $\varepsilon=0{,}5$, $C_e\simeq5{,}39\,\mathrm{mol\,m^{-3}}$, $K=7{,}86\times10^3$ (Q19), $t_{0e}=t_{0c}=7{,}86\times10^{-2}\,\mathrm{s}$ et $t_{0i}=3\,144\,\mathrm{s}$ avec ce $K$.

Pour le schéma numérique, $\Delta t_{\mathrm{lim}}\simeq2{,}22\times10^{-4}\,\mathrm{s}$, $p_3\simeq3{,}75\times10^{-4}$ et $V_{\mathrm{mol},B}\simeq2{,}36\times10^{-5}\,\mathrm{m^3\,mol^{-1}}$.
