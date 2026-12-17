# CCINP TPC — Physique 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a62d0eca2ec2831ca194da88da283395498de6f4#diff-575a6e5f76b7c8a90a7b12e3a6bbeb1dbcb20d7f55dc7608244e50252b03240a) |

## Présentation du sujet

Épreuve spécifique de Physique du concours CCINP, filière TPC, session 2024 (TPC2P, durée 4 h, calculatrices autorisées, sujet de 20 pages). Le sujet comporte **deux problèmes indépendants et 59 questions** (Q1 à Q59) :

- **Problème 1 — Autocuiseur** (Q1–Q22) : équilibre de la soupape et pression de fonctionnement (statique des fluides), montée en température (bilan thermique, pertes, équation différentielle du premier ordre), régime permanent de cuisson (vapeur saturante, facteur de cuisson, débit de vapeur par bilan enthalpique), puis modèle barométrique de l'atmosphère avec gradient thermique et application à la cuisson en altitude ;
- **Problème 2 — Chant des dunes** (Q23–Q59) : action du vent sur un grain (analyse dimensionnelle, nombre de Reynolds, lois de Stokes et quadratique de la traînée, moments et conditions de mise en mouvement, tri des grains par le produit $\kappa = \mu d$), profil de vitesse dans la couche limite (écoulement de Couette, viscosité turbulente, profil logarithmique), puis avalanche et chant des dunes (frottement de Coulomb et angle de talus, chocs successifs et vitesse limite, fréquence du son émis, intensité et niveau sonores).

## Problème 1 (Autocuiseur) — Partie I : La soupape

**I.1 — Masse de la soupape.**

### Q1
#### Solution
La balance affiche 39 g (figure 3a). La notice indique une précision de l'ordre du gramme (figure 3b). On retient donc, avec cette marge indicative,

$$\boxed{m = (39 \pm 1)\ \text{g}}$$

L'évaluation de l'incertitude-type associée est de **type B** : elle provient de la notice du constructeur (donnée a priori), et non d'une série statistique de mesures répétées, qui serait de type A. Aucun calcul d'incertitude n'est demandé par la suite.

**I.2 — Équilibre de pression.**

### Q2
#### Solution
En régime permanent, la soupape reste soulevée à hauteur constante. On représente les résultantes de pression sur la section efficace $S$ du conduit (figure 2c).

```text
             P_ext S
                ↓
          ┌─────┴─────┐
          │     G     │  soupape
          │     ↓ mg  │
          └─────┬─────┘
                ↑
                │ P_int S
             │     │
             │     │  conduit
```

- Le **poids** $m\vec g$ s'applique en $G$, verticalement vers le bas.
- La **résultante de la pression extérieure** $P_{ext}S$ est dirigée vers le bas. Les contributions opposées sur les faces exposées à l'air hors de la section $S$ se compensent.
- La **force de pression intérieure** $P_{int}S$ s'exerce sur la face inférieure, verticalement vers le haut.

La relation fondamentale de la statique selon la verticale (soupape à hauteur constante, sans frottement) donne :

$$P_{int}S - P_{ext}S - mg = 0$$

### Q3
#### Solution
D'après Q2 :

$$\boxed{P_{int} = P_{ext} + \frac{mg}{S}}$$

On utilise $S = 7{,}00\ \text{mm}^2 = 7{,}00\times 10^{-6}\ \text{m}^2$, $g = 9{,}81\ \text{m/s}^2$, $P_{ext} = 1{,}01\times 10^{5}\ \text{Pa}$.

Avec $m = 0{,}039\ \text{kg}$, on trouve la surpression

$$\frac{mg}{S} = \frac{0{,}039\times 9{,}81}{7{,}00\times 10^{-6}}\ \text{Pa} \approx 54{,}7\ \text{kPa}.$$

La pression absolue vaut donc

$$\boxed{P_{int} \approx 1{,}56\times 10^5\ \text{Pa} = 1{,}56\ \text{bar}.}$$

### Q4
#### Solution
L'inscription **PF 55 kPa** de la figure 4 donne la surpression de fonctionnement. Elle concorde avec $P_{int}-P_{ext}\approx 54{,}7\ \text{kPa}$ (Q3).

L'indication **PS 100 kPa** correspond vraisemblablement à la surpression maximale admissible pour la sécurité de l'autocuiseur. L'indication de volume est la capacité de la cuve.

## Problème 1 (Autocuiseur) — Partie II : Mesures dans l'autocuiseur et exploitation

**II.1 — Premier modèle.**

### Q5
#### Solution
Lecture de la figure 5 à $t = 0$ (température initiale du système {eau + autocuiseur}) :

$$\boxed{T_i \approx 20\ {}^\circ\text{C}}$$

### Q6
#### Solution
Bilan thermique du système {eau + autocuiseur} entre $T_i$ et $T_f$, sans pertes : toute la puissance $P_{th}$ sert à élever la température. La capacité thermique totale vaut $C = m_e c_e + C_a$, avec $m_e = \rho_e V_e = 1{,}00\ \text{kg}$ pour $V_e = 1{,}00\ \text{L}$ :

$$C = 1{,}00\times 4{,}18\times 10^{3} + 1{,}23\times 10^{3} = 5{,}41\times 10^{3}\ \text{J/K}$$

$$P_{th}\,\Delta t = C\,(T_f - T_i)$$

$$\boxed{\Delta t = \frac{(m_e c_e + C_a)(T_f - T_i)}{P_{th}}}$$

$$\boxed{\Delta t = \frac{5{,}41\times 10^{3}\times 80}{1{,}50\times 10^{3}} \approx 2{,}89\times 10^{2}\ \text{s} \approx 4\ \text{min}\ 49\ \text{s}}$$

### Q7
#### Solution
**Non.** Sur la figure 5, la courbe de température de l'eau atteint 100 °C vers **345 s** (échelle de droite). Le modèle sans pertes sous-estime donc la durée de chauffe d'environ 55 s.

Deux arguments justifiant cet écart :

1. **Les pertes thermiques vers l'extérieur.** Les parois chaudes de l'autocuiseur cèdent de l'énergie à l'air ambiant. Le second modèle en tient compte.
2. **Le rendement de la plaque chauffante.** Une partie de la puissance de la plaque peut être dissipée avant même de parvenir à la cuve.

**II.2 — Second modèle.**

### Q8
#### Solution
Bilan thermique du système {eau + autocuiseur} pendant l'intervalle infinitésimal $dt$ : son énergie interne varie de $dU = C\,dT$ avec $C = m_e c_e + C_a$ ; il reçoit $P_{th}\,dt$ de la plaque et cède à l'extérieur l'énergie $P_f(t)\,dt = k\,[T(t) - T_{ext}]\,dt$ :

$$C\,\frac{dT}{dt} = P_{th} - k\,[T(t) - T_{ext}]$$

$$\frac{dT}{dt} + \frac{1}{\tau}\left[T(t) - T_{ext}\right] = \frac{P_{th}}{\tau k}$$

avec :

$$\boxed{\tau = \frac{m_e c_e + C_a}{k}}$$

### Q9
#### Solution
On injecte $T(t) = A + B\exp(-t/\tau)$ dans l'équation (1). Les termes en $\exp(-t/\tau)$ s'éliminent ($-B/\tau + B/\tau = 0$) ; les termes constants donnent $\frac{A - T_{ext}}{\tau} = \frac{P_{th}}{\tau k}$. La condition initiale $T(0) = T_i$ fixe $B = T_i - A$ :

$$\boxed{A = T_{ext} + \frac{P_{th}}{k}}$$

$$\boxed{B = T_i - T_{ext} - \frac{P_{th}}{k}}$$

### Q10
#### Solution
Sur la figure 6, l'horizontale $T_f=100\ {}^\circ\text{C}$ coupe la courbe à mi-chemin environ entre 300 et 350 s. On lit

$$\boxed{\Delta t' \approx 325\ \text{s}.}$$

**Cohérence avec le premier modèle.** On a bien $\Delta t' > \Delta t \approx 289\ \text{s}$ puisque les pertes ralentissent la chauffe.

**Comparaison avec l'expérience.** L'estimation est satisfaisante pour la montée à 100 °C. L'écart avec les 345 s de la figure 5 tombe à environ 20 s, soit 6 %. Le modèle ne décrit toutefois pas la cuisson ultérieure. Sa courbe continue à monter au-delà de 200 °C, alors que la figure 5 présente un palier lié à la vaporisation et à l'ouverture de la soupape.

**II.3 — Augmentation de la vitesse de cuisson.**

### Q11
#### Solution
Au-delà de 500 s, on lit les valeurs des paliers de la figure 5. La température se lit sur l'axe de droite et la pression sur l'axe de gauche (courbe en tirets).

$$\boxed{T_p \approx 112\ {}^\circ\text{C}}$$

$$\boxed{P_p \approx 1{,}52\times 10^5\ \text{Pa} = 1{,}52\ \text{bar}}$$

Cette pression est proche des 1,56 bar prévus par le modèle de la soupape en Q3.

### Q12
#### Solution
En régime permanent, la soupape évacue la vapeur en excès : la pression intérieure est fixée à $P_{int} = P_p$ par l'équilibre de la soupape (Q3). Le contenu de l'autocuiseur est alors un système diphasé {eau liquide + vapeur} en équilibre de saturation : à pression fixée, la température de saturation est fixée (variance 1 pour un corps pur diphasé). Toute la puissance thermique excédentaire ne sert plus à chauffer le contenu, mais à vaporiser de l'eau (chaleur latente de vaporisation), la vapeur produite s'échappant par la soupape. D'où $T = T_{sat}(P_p)$ et $P = P_p$ constantes.

### Q13
#### Solution
La courbe de pression de vapeur saturante de la figure 7 est croissante et convexe. On y reporte les deux points de cuisson à la précision de lecture près.

```text
     P (bar)
     ↑
2,0  │                                       ··
1,9  │                                    ···
1,8  │                                ····
1,7  │                             ···
1,6  │                         ····
1,5  │                     ···P
1,4  │                 ····
1,3  │            ·····
1,2  │       ·····
1,1  │  ·····
1,0  A··
     └─────────┬─────────┬─────────┬─────────┬──→ T (°C)
    100       105       110       115       120
```

- **A**, à l'air libre, correspond à $(T_a,P_a)=(100\ {}^\circ\text{C},\,1{,}01\ \text{bar})$.
- **P**, en autocuiseur, correspond à $(T_p,P_p)\approx(112\ {}^\circ\text{C},\,1{,}52\ \text{bar})$ (Q11).

Le point mesuré P est légèrement sous la courbe. À 1,52 bar, celle-ci donne une température de saturation entre 111 et 112 °C, en accord avec la figure 5 à moins d'un degré près.

### Q14
#### Solution
À $T_p \approx 112\ {}^\circ\text{C}$, on lit sur la figure 8 un facteur de cuisson $F \approx 2{,}5$.

La durée de cuisson est inversement proportionnelle au facteur de cuisson :

$$t = \frac{20{,}0\ \text{min}}{F}$$

$$\boxed{t \approx \frac{20{,}0}{2{,}5}\ \text{min} = 8{,}0\ \text{min}.}$$

**II.4 — Estimation du débit de vapeur.**

### Q15
#### Solution
La vapeur saturante à environ 112 °C se détend jusqu'à la pression atmosphérique puis se mélange à l'air ambiant plus froid. Le refroidissement du jet abaisse fortement la pression de vapeur saturante. Là où la pression partielle de vapeur d'eau dépasse cette limite, **une partie de la vapeur se condense en fines gouttelettes** qui diffusent la lumière. La seule baisse de pression ne suffit pas à établir qu'il y a condensation.

### Q16
#### Solution
Bilan enthalpique en régime permanent sur l'autocuiseur : il reçoit $P_{th}$ de la plaque, cède $P_f$ vers l'extérieur, et vaporise le débit massique $D_m$ (chaleur latente $\Delta_{vap}h$) :

$$P_{th} - P_f - D_m\,\Delta_{vap}h = 0$$

$$D_m = \frac{P_{th} - P_f}{\Delta_{vap}h} = \frac{600 - 350}{2{,}23\times 10^{6}}$$

$$\boxed{D_m = \frac{250}{2{,}23\times 10^{6}} = 1{,}12\times 10^{-4}\ \text{kg/s} \approx 1{,}1\times 10^{2}\ \text{mg/s}}$$

### Q17
#### Solution
Masse d'eau perdue pendant une cuisson de 10,0 min :

$$\Delta m = D_m \times 600\ \text{s}$$

$$\boxed{\Delta m \approx 6{,}7\times 10^{-2}\ \text{kg} \approx 67\ \text{g}}$$

Cela représente environ 6,7 % de la masse initiale. Avec $\rho_e \approx 1{,}00\ \text{kg/L}$, le volume perdu vaut $\Delta V = \Delta m/\rho_e \approx 67\ \text{mL}$. L'hypothèse $\mathcal{H}$ (volume d'eau liquide constant, égal à $V_e$) est encore raisonnable sur 10,0 min.

Sur 30,0 min, la perte serait triplée : $\Delta m \approx 0{,}20\ \text{kg}$, soit 0,20 L, c'est-à-dire **20 % du volume d'eau initial** : l'hypothèse $\mathcal{H}$ n'est alors plus vraiment vérifiée sur les durées de cuisson usuelles de 30 min.

**II.5 — Intérêt de l'autocuiseur en altitude.**

### Q18
#### Solution
Loi des gaz parfaits appliquée à l'air, de masse molaire $M_a$ et de constante $R$ : $P = \rho\,r\,T$ avec $r = R/M_a$, d'où :

$$\boxed{\rho(z) = \frac{M_a\,P(z)}{R\,T(z)}}$$

### Q19
#### Solution
La tranche d'air $dx\,dy\,dz$, supposée en équilibre à l'altitude $z$, est soumise à son poids et aux forces de pression. Les forces de pression sur les faces latérales, normales à $Ox$ et $Oy$, se compensent deux à deux. En projection sur $Oz$ vertical ascendant, les pressions sur les deux faces horizontales et le poids donnent

$$P(z)\,dx\,dy - P(z+dz)\,dx\,dy - \rho(z)\,g\,dx\,dy\,dz = 0$$

$$-\frac{dP}{dz}\,dz\,dx\,dy - \rho(z)\,g\,dx\,dy\,dz = 0$$

$$\boxed{\frac{dP(z)}{dz} + \rho(z)\,g = 0}$$

### Q20
#### Solution
En substituant Q18 et $T(z) = T_0 - az$ dans l'équation (2) :

$$\frac{1}{P}\frac{dP}{dz} = -\frac{M_a\,g}{R\,(T_0 - az)}$$

$$\frac{dP(z)}{P(z)} = \frac{M_a\,g}{a\,R}\times \frac{-a\,dz}{T_0 - az}$$

$$\boxed{\frac{dP(z)}{P(z)} = \alpha\,\frac{-a\,dz}{T_0 - az}}$$

$$\boxed{\alpha = \frac{M_a\,g}{a\,R}}$$

### Q21
#### Solution
On intègre l'équation (3) entre 0 et $z$ avec $P(0)=P_0$ et $T_0-az>0$. En posant $u=T_0-az$, on a $du=-a\,dz$, d'où

$$\ln\frac{P(z)}{P_0} = \alpha\ln\frac{T_0 - az}{T_0}$$

$$\boxed{P(z) = P_0\left(1 - \frac{a\,z}{T_0}\right)^{\alpha}}$$

### Q22
#### Solution
La soupape maintient la même surpression $\Delta P=mg/S$ à toute altitude puisque $g$ est supposé uniforme. D'après Q3, cette surpression vaut environ 0,547 bar, en accord avec l'inscription de la figure 4. À l'altitude où $P_{ext}'=0{,}70\ \text{bar}$, on obtient

$$P_{int}' = P_{ext}' + \frac{mg}{S} \approx (0{,}70+0{,}547)\ \text{bar} \approx 1{,}25\ \text{bar}.$$

À cette pression, on lit sur la **figure 7** la température d'ébullition de l'eau dans l'autocuiseur.

$$\boxed{T' \approx 106\ {}^\circ\text{C}}$$

L'eau bout à 90 °C à l'air libre à cette altitude. **L'autocuiseur permet donc de gagner environ 16 °C**, contre environ 12 °C en plaine (Q11). Il est particulièrement utile en altitude, où il permet même de dépasser la température d'ébullition à l'air libre au niveau de la mer.

## Problème 2 (Chant des dunes) — Partie I : Action du vent

**I.1 — Écoulement de l'air autour d'un grain de sable.**

### Q23
#### Solution
L'énoncé propose $F_t=\frac{\pi}{2}C_x R^\alpha U^\beta \rho^\gamma$, où $C_x$ est sans dimension. On doit donc avoir

$$[F_t] = M\,L\,T^{-2}$$

$$\begin{aligned}
\left[R^\alpha U^\beta \rho^\gamma\right]
&= L^\alpha(LT^{-1})^\beta(ML^{-3})^\gamma\\
&= M^\gamma L^{\alpha+\beta-3\gamma} T^{-\beta}.
\end{aligned}$$

L'identification des exposants de $M$, $T$ et $L$ impose respectivement $\gamma=1$, $-\beta=-2$ et $\alpha+\beta-3\gamma=1$. On obtient

$$\boxed{\gamma = 1}$$

$$\boxed{\beta = 2}$$

$$\boxed{\alpha = 2}$$

À $C_x$ fixé, la traînée est proportionnelle à $\rho$, à $R^2$ (une section) et à $U^2$.

### Q24
#### Solution
- Pour $Re \ll 1$, l'écoulement de Stokes est **laminaire** et dominé par la viscosité.
- Pour $Re \gg 1$, l'inertie domine. À très grand nombre de Reynolds, le sillage de la sphère est **turbulent**.

### Q25
#### Solution
On identifie la loi de Stokes $F_t = 6\pi\eta R U$ à l'expression générale $F_t = C_x\frac{\rho}{2}\pi R^2 U^2$ :

$$C_x = \frac{6\pi\eta R U}{\frac{\rho}{2}\pi R^2 U^2} = \frac{12\eta}{\rho R U}$$

Avec le nombre de Reynolds $Re = \frac{\rho d U}{\eta} = \frac{2\rho R U}{\eta}$ :

$$\boxed{C_x = \frac{24}{Re}}$$

Sur le graphe log-log de la figure 10, $C_x=24/Re$ est une droite de pente $-1$. On retrouve cette pente à faible nombre de Reynolds et, pour $Re=0{,}1$, une valeur proche des 240 prévus.

### Q26
#### Solution
À l'extrémité droite de la figure 10, pour $Re$ de l'ordre de $10^4$ à $10^5$, le coefficient de traînée atteint un quasi-plateau à $C_x \approx 0{,}4$. D'après Q23,

$$\boxed{F_t \approx 0{,}2\,\rho\pi R^2 U^2.}$$

C'est la traînée **quadratique** en $U$ (régime de Newton).

### Q27
#### Solution
$Re = \frac{\rho d U}{\eta}$, avec $U = 2{,}0\ \text{km/h} = 0{,}556\ \text{m/s}$ et $d$ lu sur la courbe de dispersion de la figure 11 (mode de la distribution granulométrique : $d \approx 0{,}3\ \text{mm}$) :

$$Re = \frac{1{,}1\times 3{,}0\times 10^{-4}\times 0{,}556}{1{,}8\times 10^{-5}} \approx 10$$

Lecture de la figure 10 à $Re \approx 10$ :

$$\boxed{C_x \approx 4{,}3}$$

Cette valeur est reprise dans les données de Q33.

### Q28
#### Solution
Bilan des quatre forces agissant sur le grain :

- le **poids** $m\vec g$, appliqué au centre de gravité $G$ ;
- la **traînée** $\vec F_t = F_t\vec u_x$ (horizontale, selon le vent), appliquée en $G$ ;
- la **portance** $\vec F_p = \alpha F_t\,\vec u_y$ (verticale ascendante), appliquée au centre du grain, donc en $G$.
- l'**action de contact** du support, de résultante $\vec R_I$ appliquée en $I$. La normale au contact est portée par la droite $(IG)$.

### Q29
#### Solution
Seules les forces appliquées en $G$ ont un moment non nul en $I$ (l'action de contact est appliquée en $I$) :

$$\vec M_I(\vec F_{ext}) = \overrightarrow{IG}\wedge(m\vec g + \vec F_t + \vec F_p)$$

Géométrie de l'empilement de sphères : les centres des grains forment un triangle équilatéral, donc $\overrightarrow{IG}$ fait un angle $\pi/6$ avec la verticale ; les bras de levier sont $R\sin(\pi/6) = R/2$ (horizontal) et $R\cos(\pi/6) = R\sqrt{3}/2$ (vertical) — les valeurs $1/2$ et $\sqrt{3}/2$ données dans l'énoncé.

En projetant sur l'axe du moment (noté $\vec u_z$ dans l'énoncé, positif dans le sens de rappel du poids) :

$$\mathcal{M}_{poids} = mg\,\frac{R}{2}$$

$$\mathcal{M}_{\text{traînée}} = -F_t\,\frac{R\sqrt{3}}{2}$$

$$\mathcal{M}_{portance} = -\alpha F_t\,\frac{R}{2}$$

$$\vec M_I(\vec F_{ext}) = R\left[\frac{mg}{2} - \frac{\sqrt{3}+\alpha}{2}F_t\right]\vec u_z$$

Avec le modèle quadratique $F_t = C_x\frac{\rho}{2}\pi R^2 U^2$ :

$$\boxed{\vec M_I(\vec F_{ext}) = \frac{R}{2}\left[mg - \frac{1}{2}(\sqrt{3}+\alpha)\,C_x\rho\pi R^2 U^2\right]\vec u_z}$$

### Q30
#### Solution
Le grain est déplacé dans la direction $\vec u_x$ (renversé vers l'aval) lorsque le moment renversant (traînée + portance) l'emporte sur le moment de rappel (poids), c'est-à-dire lorsque $M_I < 0$ :

$$\frac{1}{2}(\sqrt{3}+\alpha)\,C_x\rho\pi R^2 U^2 > mg$$

$$\boxed{m < \frac{1}{2g}(\sqrt{3}+\alpha)\,C_x\rho\pi R^2 U^2}$$

### Q31
#### Solution
Au point de séparation, après la crête (figure 13), la traînée est horizontale. Pour un grain libre, la projection verticale de la relation fondamentale de la dynamique donne $ma_y=\alpha F_t-mg$. Dans ce modèle, le grain retombe ou reste au sol si le poids l'emporte sur la portance. L'égalité marque le seuil de soulèvement. En imposant $mg>\alpha F_t$, on obtient

$$\boxed{m > \frac{\alpha}{2g}\,C_x\rho\pi R^2 U^2}$$

### Q32
#### Solution
Un grain sphérique de diamètre $d$ (rayon $R = d/2$), de masse volumique $\mu$, a pour masse $m = \mu\frac{\pi}{6}d^3$.

Inégalité de Q31 : $\mu\frac{\pi}{6}d^3 > \frac{\alpha}{2g}C_x\rho\pi\frac{d^2}{4}U^2$, qui se simplifie en faisant apparaître $\kappa = \mu d$ :

$$\boxed{\kappa_{min} = \frac{3\alpha C_x\rho U^2}{4g}}$$

Inégalité de Q30 : $\mu\frac{\pi}{6}d^3 < \frac{\sqrt{3}+\alpha}{2g}C_x\rho\pi\frac{d^2}{4}U^2$ :

$$\boxed{\kappa_{max} = \frac{3(\sqrt{3}+\alpha)C_x\rho U^2}{4g}}$$

Les conditions strictes donnent $\kappa_{min}<\kappa<\kappa_{max}$. En incluant les deux seuils pour délimiter la bande demandée, on obtient

$$\boxed{\kappa \in [\kappa_{min}\ ;\ \kappa_{max}]}$$

### Q33
#### Solution
Avec $\alpha = 9{,}5$, $C_x = 4{,}3$, $\rho = 1{,}1\ \text{kg/m}^3$, $U = 2{,}0\ \text{km/h} = 0{,}556\ \text{m/s}$, $g = 9{,}81\ \text{m/s}^2$ :

$$C_x\rho U^2 = 4{,}3\times 1{,}1\times (0{,}556)^2 \approx 1{,}46\ \text{kg/m}^3\cdot\text{m}^2/\text{s}^2$$

$$\kappa_{min} = \frac{3\times 9{,}5\times 1{,}46}{4\times 9{,}81} \approx 1{,}06\ \text{kg/m}^2$$

$$\boxed{\kappa_{max} = \frac{3(\sqrt{3}+9{,}5)\times 1{,}46}{4\times 9{,}81} \approx 1{,}25\ \text{kg/m}^2}$$

$$\boxed{\kappa \in [1{,}06\ ;\ 1{,}25]\ \text{kg/m}^2}$$

### Q34
#### Solution
**Analogie : un filtre passe-bande** (circuit RLC sélectif, ou cavité résonante) : il laisse passer une bande étroite de fréquences centrée sur une valeur centrale, avec le facteur de qualité $Q = \frac{\text{valeur centrale}}{\text{largeur de la bande}}$.

Transposé au tri des grains par le vent :

- valeur centrale : $\kappa_0 = \frac{\kappa_{min}+\kappa_{max}}{2} \approx 1{,}16\ \text{kg/m}^2$ ;
- bande passante : $\Delta\kappa = \kappa_{max}-\kappa_{min} \approx 0{,}19\ \text{kg/m}^2$ ;

$$\boxed{Q = \frac{\kappa_0}{\Delta\kappa} = \frac{2\alpha+\sqrt{3}}{2\sqrt{3}} \approx 6{,}0}$$

La largeur relative vaut $\Delta\kappa/\kappa_0 \approx 1/6 \approx 17\ \%$. **Le vent effectue donc un tri assez sélectif sur le produit $\mu d$.** À masse volumique donnée, ce tri resserre la distribution des diamètres.

**I.2 — Profil de vitesse au-dessus d'une dune.**

### Q35
#### Solution
La vitesse $\vec v=v_x(y)\vec u_x$ n'a pas de composante selon $Oy$. Chaque particule se déplace donc à altitude $y$ constante. L'écoulement étant stationnaire et invariant selon $Ox$, la vitesse garde la même valeur et la même direction tout au long de la trajectoire. Ainsi,

$$\boxed{\vec a=\vec 0.}$$

### Q36
#### Solution
La particule de fluide, de masse $\delta m = \rho\,dx\,dy\,dz$, est soumise à trois forces :

- Son **poids** vaut $-\rho g\,dx\,dy\,dz\,\vec u_y$.
- Les **forces de pression** sur les faces normales à $Ox$ et $Oz$ se compensent car $p$ ne dépend que de $y$. Les deux autres faces donnent

$$\begin{aligned}
\delta\vec F_{\text{pression}}
&=[p(y)-p(y+dy)]\,dx\,dz\,\vec u_y\\
&\simeq-\frac{dp}{dy}\,dx\,dy\,dz\,\vec u_y.
\end{aligned}$$

- Les **forces de viscosité** sur les faces supérieure et inférieure interviennent avec des signes opposés. Au premier ordre,

$$\begin{aligned}
\delta\vec F_{\text{visc}}
&=\eta\big[v_x'(y+dy)-v_x'(y)\big]\,dx\,dz\,\vec u_x\\
&\simeq\eta\,v_x''(y)\,dx\,dy\,dz\,\vec u_x.
\end{aligned}$$

Projections : selon $\vec u_x$ seule la viscosité agit ; selon $\vec u_y$ agissent le poids et la pression ; selon $\vec u_z$ aucune force.

### Q37
#### Solution
Relation fondamentale de la dynamique selon $Ox$ sur la particule ($\delta m\,a_x = 0$ d'après Q35) :

$$0 = \eta\frac{d^2v_x}{dy^2}\,dx\,dy\,dz$$

$$\boxed{\frac{d^2v_x}{dy^2} = 0}$$

### Q38
#### Solution
$v_x(y) = Ay + B$. Conditions aux limites : adhérence à la surface de la dune $v_x(0) = 0$, et vitesse de l'air à la surface libre $v_x(D) = U$ :

$$\boxed{v_x(y) = \frac{U}{D}\,y}$$

(profil linéaire, modèle de Couette plan).

### Q39
#### Solution
On estime la vitesse de l'air à hauteur du centre du grain. Avec $d \approx 0{,}30\ \text{mm}$ (figure 11), on prend $y \approx d/2 \approx 0{,}15\ \text{mm}$. Ici $U$ désigne la vitesse du vent libre, soit environ 20 km/h. D'après Q38, pour $D=1\ \text{mm}$,

$$v_x(d/2)=U\frac{d}{2D}\approx 20\times\frac{0{,}15}{1}\ \text{km/h}=3\ \text{km/h}.$$

On retrouve l'ordre de grandeur des **2 km/h** retenus en I.1. Une épaisseur de 1,5 mm, elle aussi de l'ordre du millimètre, donnerait précisément cette valeur.

### Q40
#### Solution
Dans le plan $(y,v_x)$, le profil de Couette est le segment de droite joignant $(0,0)$ à $(D,U)$.

```text
v_x
 ↑
U│                    ●
 │                ╱   ⋮
 │            ╱       ⋮
 │        ╱           ⋮
 │    ╱               ⋮
0└────────────────────┴──→ y
 0                    D
```

Commentaire : le profil réel de la figure 14 est **courbe** (concave), avec un fort gradient près du sol puis une croissance lente. Le modèle de Couette ne reproduit que l'ordre de grandeur de la vitesse à une altitude donnée, pas la forme du profil.

### Q41
#### Solution
Comme en Q36, on soustrait les contraintes sur les deux faces, cette fois en tenant compte de la variation de $\eta$ avec $y$. En posant $\sigma(y)=\eta(y)v_x'(y)$, on obtient

$$\delta\vec F_{\text{visc}}=[\sigma(y+dy)-\sigma(y)]\,dx\,dz\,\vec u_x\simeq\sigma'(y)\,dx\,dy\,dz\,\vec u_x.$$

La relation fondamentale de la dynamique selon $Ox$ impose $\sigma'(y)=0$ puisque $a_x=0$. Ainsi,

$$\frac{d}{dy}\left[\eta(y)\frac{dv_x}{dy}\right] = 0$$

La loi de viscosité turbulente de l'énoncé (type longueur de mélange) conduit à la contrainte $\eta(y)\frac{dv_x}{dy} = \beta\left[y\frac{dv_x}{dy}\right]^2$, d'où :

$$\boxed{\frac{d}{dy}\left[\left(y\frac{dv_x}{dy}\right)^2\right] = 0}$$

### Q42
#### Solution
D'après Q41, le carré de $yv_x'(y)$ est constant. Pour le profil croissant de la figure 14, on retient la racine positive $yv_x'(y)=A$. Ainsi,

$$\frac{dv_x}{dy} = \frac{A}{y}.$$

On intègre entre les altitudes positives $y_0$ et $y$, avec $v_x(y_0)=V_0$.

$$\boxed{v_x(y) = V_0 + A\ln\frac{y}{y_0}}$$

### Q43
#### Solution
Le profil passe par $(y_0,V_0)$. Sa pente $A/y$ est positive et décroissante. La courbe est donc **croissante et concave**.

```text
v_x
  ↑
 U│                        ·····●
  │                  ······     ⋮
  │             ·····           ⋮
  │         ····                ⋮
V₀│·······●                     ⋮
  │     · ⋮                     ⋮
  │    ·  ⋮                     ⋮
  │   ·   ⋮                     ⋮
  └───────┴─────────────────────┴──→ y
  0       y₀                    D
```

Comme sur la figure 14, la vitesse augmente rapidement près du sol puis plus lentement jusqu'au bord de la couche limite, où $v_x(D)=U$. L'accord est qualitatif. La loi logarithmique ne s'applique pas jusqu'à la paroi, car elle tend vers $-\infty$ quand $y\to 0^+$ alors que l'adhérence impose $v_x(0)=0$.

## Problème 2 (Chant des dunes) — Partie II : Le chant des dunes

**II.1 — Avalanche de sable.**

### Q44
#### Solution
Équilibre du bloc sur le plan incliné d'angle $\varphi$ (résultante nulle) : en projetant sur la normale et la tangente au plan,

$$\boxed{R_N = M_b g\cos\varphi}$$

$$\boxed{R_T = M_b g\sin\varphi}$$

### Q45
#### Solution
À la limite du glissement (avalanche imminente), la loi de Coulomb sature : $R_T = f R_N$, soit :

$$M_b g\sin\varphi_c = f\,M_b g\cos\varphi_c$$

$$\tan\varphi_c = f = 0{,}72$$

$$\boxed{\varphi_c = \arctan(0{,}72) \approx 35{,}8^{\circ} \approx 36^{\circ}}$$

**Commentaire** : l'angle critique est l'angle de frottement ; il vaut environ 36°, ce qui correspond précisément à la pente observée des faces d'avalanche des dunes (angle de talus des milieux granulaires).

### Q46
#### Solution
Par définition du coefficient de restitution effectif : $E_c(t_A^+) = \varepsilon E_c(t_A^-)$, soit :

$$\frac{1}{2}m\,v_{A^+}^2 = \varepsilon\,\frac{1}{2}m\,v_{A^-}^2$$

$$\boxed{v_{A^+} = \sqrt{\varepsilon}\,v_{A^-}}$$

### Q47
#### Solution
Les sphères fixes sont tangentes, donc leurs centres sont espacés de $d$ le long de la pente. D'un creux au suivant, le centre du grain mobile retrouve la même position relative par rapport aux deux grains qui le portent (figure 17). Ainsi, $\overrightarrow{AB}$ est parallèle à la pente, de longueur $d$ et dirigé vers le bas. Sa projection verticale donne

$$\boxed{y_A - y_B = d\sin\varphi_c}$$

### Q48
#### Solution
Entre $t_A^+$ et $t_B^-$, le système est conservatif (pas de choc) : conservation de l'énergie mécanique, le poids étant la seule force qui travaille :

$$\frac{1}{2}m\,v_{B^-}^2 = \frac{1}{2}m\,v_{A^+}^2 + mg\,(y_A-y_B).$$

Avec la dénivelée de Q47, il vient

$$\boxed{v_{B^-}^2 = v_{A^+}^2 + 2gd\sin\varphi_c.}$$

Le coefficient $\varepsilon$ n'intervient que si l'on remonte au choc en A. En utilisant Q46, on obtient

$$v_{B^-}^2 = \varepsilon\,v_{A^-}^2 + 2gd\sin\varphi_c.$$

### Q49
#### Solution
En appliquant le résultat de Q48 au choc $n$ (avec $v_n$ vitesse juste avant le choc $n$) :

$$\boxed{v_{n+1}^2 = \varepsilon\,v_n^2 + 2gd\sin\varphi_c}$$

### Q50
#### Solution
Le plateau de la figure 18 suggère une vitesse limite voisine de $0{,}083\ \text{m/s}$ pour la simulation représentée. Pour des chocs dissipatifs, $0\leq\varepsilon<1$. Le point fixe $w$ de la récurrence sur les vitesses au carré vérifie

$$w=\varepsilon w+2gd\sin\varphi_c.$$

En retranchant cette égalité de la relation de Q49, on obtient une suite géométrique.

$$\begin{aligned}
v_{n+1}^2-w &= \varepsilon(v_n^2-w),\\
v_n^2-w &= \varepsilon^n(v_0^2-w)\xrightarrow[n\to\infty]{}0.
\end{aligned}$$

Les vitesses étant positives ou nulles, $v_n$ converge vers $v_\ell=\sqrt{w}$, avec

$$v_\ell^2 = \frac{2gd\sin\varphi_c}{1-\varepsilon}.$$

$$\boxed{v_\ell = \Omega\sqrt{gd}}$$

$$\boxed{\Omega = \sqrt{\frac{2\sin\varphi_c}{1-\varepsilon}}}$$

**II.2 — Le chant des dunes.**

### Q51
#### Solution
**Remarque sur l'énoncé.** D'après Q45 et Q50, $\Omega\geq\sqrt{2\sin\varphi_c}\approx 1{,}08$ pour $0\leq\varepsilon<1$. La valeur 0,4 donnée en partie II.2 est donc incompatible avec ce modèle de chocs. Pour la suite, on prend $v_\ell\simeq 0{,}4\sqrt{gd}$ comme une nouvelle donnée du sujet.

À la vitesse constante $v_\ell$, le grain avance d'un diamètre le long de la pente entre deux chocs. Il s'écoule donc

$$\boxed{\Delta t=\frac{d}{v_\ell}\simeq 2{,}5\sqrt{\frac{d}{g}}.}$$

Ce déplacement correspond à un cycle complet de montée et de descente de l'air (figure 19b). La fréquence fondamentale du son vaut $f=1/\Delta t=v_\ell/d$, d'où

$$\boxed{f = 0{,}4\sqrt{\frac{g}{d}}}$$

### Q52
#### Solution
La figure 20 donne un diamètre central $d_0$ pour chaque dune. En appliquant à chacun la loi de Q51, $f=0{,}4\sqrt{g/d_0}$, on trouve les fréquences suivantes.

- **Al-Wagan.** Pour $d_0=226\ \mu\text{m}$, on calcule $f=0{,}4\sqrt{9{,}81/(226\times 10^{-6})}\ \text{Hz}\approx 83\ \text{Hz}$. La raie principale se situe vers 80 Hz.
- **Omega1.** Pour $d_0=170\ \mu\text{m}$, on calcule $f=0{,}4\sqrt{9{,}81/(170\times 10^{-6})}\ \text{Hz}\approx 96\ \text{Hz}$. La raie principale se situe entre 95 et 100 Hz.

**Le modèle rend bien compte des deux fréquences principales.** La seconde raie d'Omega1, vers 190 Hz, demande une explication supplémentaire.

### Q53
#### Solution
Les grains d'Al-Wagan sont plutôt arrondis. Ceux d'Omega1 paraissent plus anguleux et irréguliers. Leur passage d'un creux à l'autre peut donc imposer à l'air un mouvement moins sinusoïdal. La raie vers 190 Hz, proche du double de la fréquence principale de 95 Hz, s'interprète alors comme **le deuxième harmonique**. À Al-Wagan, seul le fondamental ressort nettement.

Cette interprétation est qualitative. L'histogramme d'Omega1 montre un seul maximum. Si la raie à 190 Hz était le fondamental d'une seconde population, la loi de Q51 donnerait $d=0{,}16g/f^2\approx 43\ \mu\text{m}$, loin des tailles observées.

### Q54
#### Solution
L'épaisseur de la couche d'air varie sinusoïdalement, d'amplitude $\Delta h_{air}/2 \approx 3d/2$, à la fréquence $f$ : le déplacement de l'air est $h(t) = \frac{3d}{2}\sin(2\pi f t)$, donc l'amplitude de sa vitesse vaut :

$$V_{ma} = \frac{3d}{2}\times 2\pi f$$

$$\boxed{V_{ma} = 3\pi f d}$$

Pour Al-Wagan, on utilise la fréquence mesurée $f\approx 80\ \text{Hz}$ et le diamètre central $d_0=226\ \mu\text{m}$ de la figure 20.

$$\boxed{V_{ma} \approx 3\pi\times 80\times 226\times 10^{-6}\ \text{m/s} \approx 0{,}17\ \text{m/s}.}$$

### Q55
#### Solution
Pour une onde plane progressive harmonique, la surpression et la vitesse particulaire sont en phase et liées par l'impédance acoustique $Z$ :

$$\boxed{P_{ma} = Z\,V_{ma}}$$

### Q56
#### Solution
L'intensité acoustique est la moyenne du produit de la surpression $p$ et de la vitesse $v$ projetée dans le sens de propagation. Les deux sinusoïdes sont en phase et la moyenne de $\cos^2$ sur une période vaut $1/2$.

On a donc

$$I=\langle p\,v\rangle=\frac{1}{2}P_{ma}V_{ma}.$$

Avec $P_{ma}=ZV_{ma}$ et $Z=\rho c$, on obtient

$$I = \frac{1}{2}Z\,V_{ma}^2$$

$$\boxed{I = \frac{1}{2}\rho c\,V_{ma}^2}$$

### Q57
#### Solution
Avec $\rho = 1{,}1\ \text{kg/m}^3$, $c = 340\ \text{m/s}$ et $V_{ma} \approx 0{,}17\ \text{m/s}$ (Q54), on trouve

$$I \approx \frac{1}{2}\times 1{,}1\times 340\times (0{,}17)^2\ \text{W/m}^2 \approx 5{,}4\ \text{W/m}^2.$$

$$L_{dB} = 10\log_{10}\frac{I}{I_0} \approx 10\log_{10}\frac{5{,}4}{10^{-12}}$$

$$\boxed{L_{dB} \approx 127\ \text{dB}}$$

Le niveau d'intensité sonore estimé au voisinage de la dune dépasse d'environ **17 dB** les 110 dB indiqués à quelques mètres du TGV. Cela correspond à une intensité environ $10^{17/10}\approx 50$ fois plus élevée.

### Q58
#### Solution
Les deux pics repérés sur la figure 21 sont à $f_1\approx 60\ \text{Hz}$ et $f_2\approx 80\ \text{Hz}$. Le modèle de Q51, $f = 0{,}4\sqrt{g/d}$, s'inverse en

$$d = \frac{0{,}16\,g}{f^2} \approx \frac{1{,}57}{f^2}\ \text{m} \quad (f \text{ en Hz})$$

- À 60 Hz, on trouve le plus grand diamètre, celui du **feldspath** (gros grains du tableau).

$$\boxed{d_1=\frac{0{,}16\,g}{f_1^2}\approx 4{,}36\times 10^{-4}\ \text{m}=436\ \mu\text{m}.}$$

- À 80 Hz, on trouve le plus petit diamètre, celui du **minerai de fer**.

$$\boxed{d_2=\frac{0{,}16\,g}{f_2^2}\approx 2{,}45\times 10^{-4}\ \text{m}=245\ \mu\text{m}.}$$

### Q59
#### Solution
Produit $\kappa = \mu d$ de chaque type de grain :

$$\boxed{\kappa_{\text{feldspath}}\approx 2\,600\times 436\times 10^{-6}\ \text{kg/m}^2\approx 1{,}13\ \text{kg/m}^2.}$$

$$\boxed{\kappa_{\text{fer}}\approx 5\,000\times 245\times 10^{-6}\ \text{kg/m}^2\approx 1{,}23\ \text{kg/m}^2.}$$

**Les deux produits appartiennent à la bande de 1,06 à 1,25 kg/m² obtenue en Q33.** Le diamètre plus petit des grains de minerai de fer compense en grande partie leur masse volumique plus élevée. La présence des deux types de grains est donc cohérente avec le tri sélectif sur $\kappa=\mu d$ décrit en Q34.

## Bilan

**Problème 1 (autocuiseur)**

- Équilibre d'un solide soumis à des forces de pression ($P_{int} = P_{ext} + mg/S$).
- Bilan thermique avec pertes → équation différentielle du premier ordre, $\tau = (m_ec_e + C_a)/k$, solution $T(t) = T_{ext} + P_{th}/k + (T_i - T_{ext} - P_{th}/k)e^{-t/\tau}$.
- Régime permanent diphasé (la soupape fixe $P$, la saturation fixe $T = T_{sat}(P)$).
- Bilan enthalpique en régime permanent ($D_m = (P_{th}-P_f)/\Delta_{vap}h \approx 112\ \text{mg/s}$, soit 67 g d'eau perdues en 10 min, 0,20 L en 30 min).
- Modèle barométrique avec gradient thermique : $\frac{dP}{dz} + \rho g = 0$, $\rho = \frac{M_aP}{RT}$, $P(z) = P_0(1 - az/T_0)^{M_ag/(aR)}$.

**Problème 2 (chant des dunes)**

- Analyse dimensionnelle de la traînée ($F_t = C_x \rho\pi R^2 U^2/2$), avec $C_x = 24/Re$ à faible $Re$ (Stokes), $C_x$ presque constant à très grand $Re$ (turbulent).
- Moments en $I$ et conditions de mise en mouvement puis de dépôt : $m < \frac{\sqrt{3}+\alpha}{2g}C_x\rho\pi R^2U^2$ et $m > \frac{\alpha}{2g}C_x\rho\pi R^2U^2$, d'où le tri sur $\kappa = \mu d \in [1{,}06\ ;\ 1{,}25]\ \text{kg/m}^2$ avec $Q \approx 6$ (analogie filtre passe-bande).
- Couche limite : profil de Couette linéaire $v_x = Uy/D$, puis profil logarithmique $v_x = V_0 + A\ln(y/y_0)$ avec la viscosité turbulente.
- Avalanche : $\tan\varphi_c = f = 0{,}72$ ($\varphi_c \approx 36^\circ$).
- Chocs successifs : $v_{n+1}^2 = \varepsilon v_n^2 + 2gd\sin\varphi_c$, vitesse limite $v_\ell = \Omega\sqrt{gd}$, fréquence du chant avec la loi fournie en II.2 $f = 0{,}4\sqrt{g/d}$.
- Acoustique : $P_{ma} = ZV_{ma}$, $I = \frac{1}{2}\rho cV_{ma}^2$, $L_{dB} \approx 127\ \text{dB}$ pour Al-Wagan.
