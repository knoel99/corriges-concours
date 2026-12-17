# CCINP MP — Physique-chimie 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/fff196d20d4f1f3004675256fabe00b306c77b3c#diff-af08065cd34bd631f1b5ad67902eada5903f717ce7c98dde5db33ae71dc19aa0) |

## Présentation du sujet

Épreuve spécifique de Physique-Chimie du concours CCINP, filière MP, session 2021 (durée 4 h, calculatrices autorisées). Le sujet, librement inspiré d'un article de la N.S.T.A. sur la vraisemblance scientifique de la saga « Fast and Furious », comporte **cinq parties indépendantes et 47 questions** :

- **Partie I (Q1–Q8)** : mécanique du solide — tractage d'un coffre-fort par une voiture, frottement solide (lois de Coulomb), théorème de la puissance cinétique, loi du moment cinétique, condition d'adhérence des roues motrices ;
- **Partie II (Q9–Q13)** : électromagnétisme — réflexion d'une onde plane harmonique sur un conducteur parfait en mouvement, effet Doppler, radar à impulsions ULB, théorème de Shannon et résolution d'une FFT ;
- **Partie III (Q14–Q33)** : thermodynamique et combustion — cycle de Beau de Rochas, rendement, premier principe en écoulement permanent, moteur atmosphérique, turbocompresseur, kit « nitro » (N2O) ;
- **Partie IV (Q34–Q44)** : chimie du protoxyde d'azote — formes mésomères, thermochimie de la décomposition de NH4NO3, équilibre chimique, cinétique d'ordre 1, loi d'Arrhenius ;
- **Partie V (Q45–Q47)** : mécanique quantique — électron dans un puits infini unidimensionnel, niveaux quantifiés, couleur d'un cristal traité.

## Partie I — Course-poursuite dans les rues de Rio : une opération savamment préparée ?

### Q1
#### Solution
Actions mécaniques extérieures subies par la voiture {carrosserie, roues, moteur, conducteur} :

- son poids $-m g\,\vec{u_z}$, appliqué au centre de masse G (hauteur h, médiatrice de [I1, I2]) ;
- l'action du filin, horizontale : $-\vec{F} = -F\,\vec{u_x}$, appliquée au point d'accrochage situé à la hauteur h ;
- la réaction de la chaussée sur la roue arrière en I1 : $\vec{R_1} = T_1\vec{u_x} + N_1\vec{u_z}$ ;
- la réaction de la chaussée sur la roue avant en I2 : $\vec{R_2} = T_2\vec{u_x} + N_2\vec{u_z}$.

Le couple moteur est **interne** à la voiture. On ne le représente donc pas sur le schéma des actions extérieures. Les composantes tangentielles sont orientées par convention vers les $x$ croissants.

```text
   Conteneur                       Voiture                     z ↑
 ┌───────────┐               ┌─────────────────────────┐         │
 │           │  F       −F   │                         │         └─→ x
 │     ●     ├──→────────←───┤            ● G          │        ┬
 │     ↓ m₀g │               │            ↓ mg         │        │ h
 │           │               └───↑ N₁─────────────↑ N₂─┘        │
 └──────↖ R₀─┘                   │                │             │
─────────●───────────────────────●──→ T₁──────────●──→ T₂───────┴
                                I₁               I₂
                                 └────── 2b ──────┘
```

### Q2
#### Solution
Le container est en translation rectiligne uniforme à la vitesse V : le postulat fondamental de la dynamique donne $m_0\vec{a} = \vec{0}$, soit :

$$F - T_0 = 0$$

$$N_0 - m_0 g = 0$$

Le container glisse sur le bitume : loi de Coulomb **en régime de glissement** — la composante tangentielle est opposée au mouvement relatif et vaut $T_0 = f_0 N_0$. On en déduit :

$$\boxed{\vec{F} = f_0 m_0 g\,\vec{u_x}}$$

### Q3
#### Solution
**a)** Dans le référentiel de la route, la vitesse de la voiture et les vitesses angulaires des roues sont constantes, donc $dE_c/dt=0$. Le poids ne travaille pas et les points de contact avec la chaussée sont immobiles en l'absence de glissement. Le moteur fournit la puissance interne $P_m$. L'action du filin sur la voiture développe la puissance $-FV$, opposée à la puissance de $\vec F$ sur le conteneur. Le théorème de la puissance cinétique donne

$$0 = P_m - F V$$

$$\boxed{P_m = F V = f_0 m_0 g V}$$

**b)** Application numérique avec V = 90 km/h = 25 m/s :

$$P_m = 0{,}4 \times 4500 \times 10 \times 25 = 4{,}5\times10^5\ \mathrm{W}$$

$$\boxed{P_m = 450\ \mathrm{kW} \approx 611\ \mathrm{ch}}$$

Le modèle ramène les deux voitures en une seule de masse m = 2m1 : chaque voiture réelle doit fournir environ 225 kW, soit **≈ 306 ch**, ordre de grandeur des voitures de sport de la saga. Deux voitures suffisent donc en puissance si elles se partagent également l'effort. L'adhérence reste à vérifier en Q7.

### Q4
#### Solution
**a)** Soit $\Delta=(A,\vec u_\Delta)$ un axe fixe orienté par le vecteur unitaire $\vec u_\Delta$ dans un référentiel galiléen. Pour un solide en rotation de vitesse angulaire algébrique $\omega$ et de moment d'inertie $J_\Delta$, le moment cinétique scalaire vaut $\sigma_\Delta=J_\Delta\omega$. Sa dérivée est la somme des moments extérieurs projetés sur l'axe, couples compris.

$$\frac{d\sigma_\Delta}{dt}=J_\Delta\frac{d\omega}{dt}=\sum\mathcal M_{\Delta,\mathrm{ext}}$$

Pour une force $\vec F$ appliquée en $M$, on a $\mathcal M_\Delta(\vec F)=(\overrightarrow{AM}\wedge\vec F)\cdot\vec u_\Delta$. Pour un couple de moment $\vec\Gamma$, la contribution vaut $\vec\Gamma\cdot\vec u_\Delta$.

**b)** Actions sur la roue arrière : son poids (compris dans le bilan global de la voiture), la réaction $\vec{R_1}$ en I1, et l'action de l'essieu (liaison pivot parfaite : une résultante, mais aucun moment selon l'axe de la roue). Actions sur la roue avant : son poids, la réaction $\vec{R_2}$ en I2, le couple moteur $\Gamma_m\vec{u_y}$, et l'action de l'essieu.

**c)** Le référentiel lié à la carrosserie est galiléen car il est en translation rectiligne uniforme par rapport à la route. Les axes $(C_k,\vec u_y)$ passant par les centres $C_k$ des roues y sont fixes. Le poids et la réaction du pivot passent par $C_k$ et le pivot parfait ne transmet aucun couple selon l'axe. Comme $\overrightarrow{C_k I_k}=-(d/2)\vec u_z$, la réaction du sol a pour moment scalaire $-dT_k/2$. La vitesse angulaire est constante, donc la somme des moments sur chaque axe est nulle.

Roue arrière :

$$\begin{aligned}
0 &= -\frac{d}{2}T_1,\\
&\boxed{T_1 = 0}.
\end{aligned}$$

Roue avant :

$$\begin{aligned}
0 &= \Gamma_m - \frac{d}{2}T_2,\\
&\boxed{\Gamma_m = \frac{d}{2}T_2}.
\end{aligned}$$

### Q5
#### Solution
**a)** Postulat fondamental de la dynamique appliqué à la voiture, en projection sur $\vec{u_x}$ (translation uniforme) : $0 = T_1 + T_2 - F$. Avec $T_1 = 0$ (Q4c) :

$$\boxed{\vec{F} = T_2\,\vec{u_x}}$$

**b)** On en déduit $\Gamma_m = \frac{d}{2}T_2 = \frac{d}{2}f_0 m_0 g$. Application numérique avec d = 20 pouces = 20 × 2,5 cm = 0,50 m :

$$\Gamma_m = 0{,}25 \times 0{,}4 \times 4500 \times 10$$

$$\boxed{\Gamma_m = 4500\ \mathrm{N\cdot m}}$$

### Q6
#### Solution
**a)** Le moteur et la roue avant font partie de la voiture. Le couple moteur et le couple opposé exercé par la roue sur le moteur sont **internes**. Leurs moments se compensent et aucun des deux ne figure dans le bilan des moments extérieurs.

**b)** Équilibre vertical de la voiture : $N_1 + N_2 = mg$. Avec la relation donnée $(N_1 - N_2)b = T_2 h$ et $T_2 = f_0 m_0 g$ :

$$\boxed{N_1 = \frac{mg}{2} + \frac{f_0 m_0 g h}{2b}}$$

$$\boxed{N_2 = \frac{mg}{2} - \frac{f_0 m_0 g h}{2b}}$$

Application numérique (b = 1,35 m) : N1 ≈ 18,3 kN et N2 ≈ 11,7 kN (la traction au point haut h décharge les roues avant).

### Q7
#### Solution
**a)** Lois de Coulomb du frottement solide : l'énoncé garantit l'adhérence si $|T_k| < f N_k$ pour k ∈ {1, 2}. Comme $T_1 = 0 < f N_1$, les **roues arrière ne risquent pas de glisser** ; seules les **roues avant (motrices)** risquent de glisser, il faut $T_2 < f N_2$.

**b)** La condition $f_0 m_0 g < f\left(\frac{mg}{2} - \frac{f_0 m_0 g h}{2b}\right)$ se réarrange :

$$f_0 m_0 g\left(1 + \frac{f h}{2b}\right) < \frac{f m g}{2}$$

La masse limite correspond à l'égalité, au seuil de glissement.

$$\boxed{m_{0\max} = \frac{f m}{2f_0\left(1 + \dfrac{f h}{2b}\right)}}$$

**c)** Application numérique avec f = 1,0, f0 = 0,4, h/(2b) = 0,5/2,7 = 0,185 :

$$m_{0\max} = \frac{1{,}0 \times 3000}{2 \times 0{,}4 \times 1{,}185} \approx 3{,}16\times10^3\ \mathrm{kg}$$

$$\boxed{m_{0\max} \approx 3{,}2\ \mathrm{t}}$$

Commentaire : le container a une masse m0 = 4,5 t > 3,2 t, donc en traction-avant les roues avant patinent nécessairement : l'opération est impossible sans glissement dans ce modèle.

### Q8
#### Solution
**a)** En propulsion arrière, le couple moteur s'applique à la roue arrière : par la même démarche qu'en Q4c, $T_2 = 0$ et $\Gamma_m = \frac{d}{2}T_1$, donc $T_1 = F = f_0 m_0 g$.

**b)** Avec N1 et N2 inchangés, la condition de non-glissement porte sur les roues arrière : $T_1 < f N_1$. Ce sont donc les **roues arrière** qui risquent de glisser.

**c)** $f_0 m_0 g < f\left(\frac{mg}{2} + \frac{f_0 m_0 g h}{2b}\right)$ donne, puisque $1-fh/(2b)>0$ pour les valeurs du sujet, la masse limite

$$\boxed{m'_{0\max} = \frac{f m}{2f_0\left(1 - \dfrac{f h}{2b}\right)}}$$

**d)** Application numérique :

$$m'_{0\max} = \frac{3000}{0{,}8 \times (1 - 0{,}185)} \approx 4{,}60\times10^3\ \mathrm{kg} \approx 4{,}6\ \mathrm{t}$$

Comme m0 = 4,5 t < 4,6 t, **le tractage est possible sans glissement avec des voitures à propulsion arrière** (marge d'environ 2 %). Les héros auraient dû choisir des propulsions ; c'est avec elles que la scène est physiquement vraisemblable.

## Partie II — « Flashés » au radar à effet Doppler

### Q9
#### Solution
**a)** Équation de Maxwell-Faraday : $\vec{\nabla}\wedge\vec{E} = -\dfrac{\partial\vec{B}}{\partial t}$. Pour l'onde incidente se propageant selon $+\vec{u_x}$, les dérivations spatiale et temporelle donnent $-j(\omega_1/c)\vec u_x\wedge\vec E_i=-j\omega_1\vec B_i$. On en déduit

$$\vec{B_i}(x,t) = \frac{1}{c}\vec{u_x}\wedge\vec{E_i}$$

$$\boxed{\vec{B_i}(x,t) = -\frac{E_0}{c}\exp\!\left(j\omega_1\left(t-\frac{x}{c}\right)\right)\vec{u_y}}$$

**b)** Dans (R'), avec le système (σ) : $\vec{E'_i} = \vec{E_i} + \vec{V}\wedge\vec{B_i}$ et $\vec{V} = V\vec{u_x}$ :

$$\vec{V}\wedge\vec{B_i} = -\frac{V E_0}{c}\exp\!\left(j\omega_1\left(t-\frac{x}{c}\right)\right)\vec{u_z}$$

$$\boxed{\vec{E'_i}(x,t) = \left(1-\frac{V}{c}\right)E_0\exp\!\left(j\omega_1\left(t-\frac{x}{c}\right)\right)\vec{u_z}}$$

### Q10
#### Solution
L'onde réfléchie se propage selon $-\vec{u_x}$ dans (R), donc $\vec{B_r} = -\frac{1}{c}\vec{u_x}\wedge\vec{E_r}$ :

$$\boxed{\vec{B_r}(x,t) = \frac{rE_0}{c}\exp\!\left(j\omega_2\left(t+\frac{x}{c}\right)\right)\vec{u_y}}$$

Dans (R') : $\vec{B'_r} = \vec{B_r}$ (invariance de B dans (σ)) et $\vec{E'_r} = \vec{E_r} + \vec{V}\wedge\vec{B_r}$ :

$$\vec{V}\wedge\vec{B_r} = \frac{V r E_0}{c}\exp\!\left(j\omega_2\left(t+\frac{x}{c}\right)\right)\vec{u_z}$$

$$\boxed{\vec{B'_r}(x,t) = \frac{rE_0}{c}\exp\!\left(j\omega_2\left(t+\frac{x}{c}\right)\right)\vec{u_y}}$$

$$\boxed{\vec{E'_r}(x,t) = \left(1+\frac{V}{c}\right)rE_0\exp\!\left(j\omega_2\left(t+\frac{x}{c}\right)\right)\vec{u_z}}$$

### Q11
#### Solution
**a)** Sur le plan conducteur parfait (P'), en x = Vt, la continuité du champ électrique tangentiel s'écrit, pour tout t ≥ 0 :

$$\left(1-\frac{V}{c}\right)E_0\,e^{\,j\omega_1 t(1-V/c)} + \left(1+\frac{V}{c}\right)rE_0\,e^{\,j\omega_2 t(1+V/c)} = 0$$

L'égalité pour tout t exige l'égalité des exposants (pulsations apparentes) :

$$\omega_1\left(1-\frac{V}{c}\right) = \omega_2\left(1+\frac{V}{c}\right)$$

$$\boxed{\frac{f_2}{f_1} = \frac{1-V/c}{1+V/c} = \frac{c-V}{c+V}}$$

(On en tire aussi r = −(1−V/c)/(1+V/c), réel négatif.)

**b)** Écart de fréquence :

$$\Delta f = f_2 - f_1 = f_1\left(\frac{1-V/c}{1+V/c} - 1\right)$$

$$\boxed{\Delta f = -\frac{2f_1\,V/c}{1+V/c}}$$

**c)** À l'ordre 1 en V/c :

$$\boxed{\Delta f \approx -2f_1\frac{V}{c}}$$

### Q12
#### Solution
$$\begin{aligned}
\Delta f&=f_2-f_1\\
&=(24{,}1249950-24{,}1250000)\ \mathrm{GHz}\\
&=-5{,}0\ \mathrm{kHz}.
\end{aligned}$$

$$\boxed{\Delta f = -5{,}0\times10^3\ \mathrm{Hz}}$$

La valeur absolue donne la vitesse (formule de Q11c) :

$$\begin{aligned}
V &\simeq \frac{c\,|\Delta f|}{2f_1}\\
&\simeq \frac{3{,}00\times10^8 \times 5{,}0\times10^3}{2 \times 24{,}125\times10^9}\ \mathrm{m/s}\\
&\simeq 31{,}1\ \mathrm{m/s}.
\end{aligned}$$

$$\boxed{V \approx 31{,}1\ \mathrm{m/s} \approx 112\ \mathrm{km/h}}$$

### Q13
#### Solution
**a)** L'écho doit revenir avant le départ de l'impulsion suivante. En négligeant la durée d'une impulsion, $2d/c<1/f_r$. La portée limite vaut

$$\begin{aligned}
d_{\max} &= \frac{c}{2f_r}\\
&=\frac{3{,}00\times10^8}{2 \times 500\times10^3}\ \mathrm{m}\\
&=\boxed{300\ \mathrm{m}}.
\end{aligned}$$

Pour recevoir l'impulsion entière, il faut $2d/c+\tau_{\mathrm{pulse}}<1/f_r$. La limite devient alors $299{,}85\ \mathrm{m}$, soit encore environ $300\ \mathrm{m}$.

**b)** Le signal Doppler a pour fréquence $f_D = |\Delta f| \simeq 2f_1 V/c$. Pour Vmax = 180 km/h = 50 m/s :

$$f_{D\max} = \frac{2 \times 24{,}125\times10^9 \times 50}{3{,}00\times10^8} \approx 8{,}04\times10^3\ \mathrm{Hz}$$

Le critère de Nyquist-Shannon impose de choisir $f_s>2f_{D\max}$ pour garantir la mesure quelle que soit la phase. À l'égalité, on pourrait n'échantillonner que les passages par zéro. Le seuil est

$$\boxed{f_{s\min}=2f_{D\max}\simeq 16\,083\ \mathrm{Hz}}$$

On peut donc choisir $f_s=16{,}1\ \mathrm{kHz}$.

**c)** Résolution fréquentielle de la FFT sur N points échantillonnés à $f_s$ : $\delta f = f_s/N$ :

$$\delta f = \frac{40\,000}{256} = 156{,}25\ \mathrm{Hz}$$

$$\delta V = \frac{c\,\delta f}{2f_1} = \frac{3{,}00\times10^8 \times 156{,}25}{2 \times 24{,}125\times10^9} \approx 0{,}97\ \mathrm{m/s}$$

$$\boxed{\delta V \approx 0{,}97\ \mathrm{m/s} \approx 3{,}5\ \mathrm{km/h}}$$

## Partie III — Des moteurs « dopés »

### Q14
#### Solution
Dans le diagramme $(P,V)$ de la figure 5, les étapes du cycle de Beau de Rochas sont les suivantes.

- A(Vmin, PA) → B(Vmax, PA) : admission isobare (soupape d'admission ouverte, piston descendant) ;
- B(Vmax, PB) → C(Vmin, PC) : compression adiabatique réversible ;
- C(Vmin, PC) → D(Vmin, PD) : échauffement isochore (inflammation) ;
- D(Vmin, PD) → E(Vmax, PE) : détente adiabatique réversible ;
- E(Vmax, PE) → B(Vmax, PA) : chute isochore de pression (ouverture de l'échappement) ;
- B(Vmax, PA) → A(Vmin, PA) : échappement isobare (piston remontant), confondu avec le segment AB.

Schéma d'allure :

```text
P ↑
  │    D
  │    │╲
  │    ↑ ╲
  │    │  ↘
  │    │   ╲
  │    │    ╲__
  │    C       ╲___
  │     ╲          ╲____
  │      ↖              ╲____E
  │       ╲__                │
  │          ╲___            ↓
  │              ╲__________ │
  │    A─────→──────←───────╲B
  └────┬─────────────────────┬──→ V
      Vmin                  Vmax
```

Sens de parcours A → B → C → D → E → B → A : **horaire** (cycle moteur, le gaz fournit du travail).

### Q15
#### Solution
Compression et détente sont adiabatiques réversibles : loi de Laplace $T V^{\gamma-1} = \mathrm{cte}$.

Compression B → C :

$$T_B V_{max}^{\gamma-1} = T_C V_{min}^{\gamma-1}$$

$$\boxed{\frac{T_C}{T_B} = \left(\frac{V_{max}}{V_{min}}\right)^{\gamma-1} = a^{\gamma-1}}$$

Détente D → E :

$$\boxed{\frac{T_D}{T_E} = a^{\gamma-1}}$$

### Q16
#### Solution
Le rendement du moteur est le rapport du travail fourni à la chaleur reçue. Les travaux d'admission AB et d'échappement BA se compensent. Sur la boucle BCDEB, la masse de gaz $m_g$ est fixe. Les seuls échanges thermiques ont lieu à volume constant, donc $Q=\Delta U=m_g c_v\Delta T$.

$$\begin{aligned}
Q_{CD}&=m_g c_v(T_D-T_C)>0,\\
Q_{EB}&=m_g c_v(T_B-T_E)<0.
\end{aligned}$$

Le premier principe sur le cycle donne $-W_{\mathrm{cycle}}=Q_{CD}+Q_{EB}$, où $W_{\mathrm{cycle}}$ est le travail reçu par le gaz.

$$\eta=\frac{-W_{\mathrm{cycle}}}{Q_{CD}}=1+\frac{Q_{EB}}{Q_{CD}}$$

$$\boxed{\eta = 1 - \frac{T_E - T_B}{T_D - T_C}}$$

Avec $T_D - T_C = a^{\gamma-1}(T_E - T_B)$ (Q15) :

$$\boxed{\eta = 1 - \frac{1}{a^{\gamma-1}} = 1 - a^{1-\gamma}}$$

Application numérique (a = 8, γ = 1,3) : $a^{\gamma-1} = 8^{0{,}3} = 1{,}866$ :

$$\eta = 1 - \frac{1}{1{,}866} \approx \boxed{0{,}464 \ \text{soit} \ 46\ \%}$$

### Q17
#### Solution
Chaque course du piston correspond à un demi-tour. Les quatre temps occupent donc **deux tours de vilebrequin**.

$$\tau = \frac{2}{f_{vilb}}$$

Application numérique avec fvilb = 2400 tr/min = 40 tr/s :

$$\tau=\frac{2}{40}\ \mathrm{s}=\boxed{50\ \mathrm{ms}}$$

### Q18
#### Solution
Conservation de la masse à travers le collecteur (écoulement permanent) :

$$\boxed{\dot m = \dot m_{air} + \dot m_{carb}}$$

### Q19
#### Solution
**a)** La combustion stœchiométrique de 1 mol d'octane exige $\frac{25}{2}$ mol de O2. L'air contenant 20 % de O2, il faut $\frac{25/2}{0{,}20} = 62{,}5$ mol d'air par mol de carburant. Le pouvoir comburivore en air est le rapport des masses :

$$(pco)_{air} = \frac{62{,}5\,M_{air}}{M_{carb}} = \beta\frac{M_{air}}{M_{carb}}$$

$$\boxed{\beta = \frac{25}{2} \times \frac{1}{0{,}20} = 62{,}5}$$

$$(pco)_{air} = 62{,}5 \times \frac{29}{114} \approx \boxed{15{,}9}$$

**b)** Mélange stœchiométrique : $\dot m_{carb} = \dot m_{air}/(pco)_{air}$, donc :

$$\boxed{\dot m = \dot m_{air}\left(1 + \frac{1}{(pco)_{air}}\right)}$$

### Q20
#### Solution
Le pci est la chaleur dégagée par kilogramme de carburant brûlé ; comme $\Delta_r H^\circ < 0$ :

$$\boxed{pci = -\frac{\Delta_r H^\circ}{M_{carb}}}$$

$$pci = \frac{5{,}0\times10^6}{0{,}114} = 4{,}39\times10^7\ \mathrm{J/kg}$$

$$\boxed{pci \approx 43{,}9\ \mathrm{MJ/kg} \approx 44\ \mathrm{MJ/kg}}$$

### Q21
#### Solution
Premier principe pour un fluide en écoulement permanent à travers la surface de contrôle Σ (convention : reçu > 0) :

$$\boxed{\dot m\left[(h_s + e_{c,s} + e_{p,s}) - (h_e + e_{c,e} + e_{p,e})\right] = P_{th} + P_u}$$

où $P_{th}$ est la puissance thermique reçue et $P_u$ la puissance utile reçue (transférée au fluide par les surfaces mobiles).

### Q22
#### Solution
Entre l'admission et l'échappement, le gaz parfait à $c_p$ constant vérifie $h_{ec}-h_{ad}=c_p(T_{ec}-T_{ad})$. En négligeant les variations d'énergies cinétique et potentielle macroscopiques, le premier principe de Q21 donne

$$\dot m\,c_p(T_{ec} - T_{ad}) = P_{th} + P_u$$

La chaleur dégagée par la combustion est entièrement récupérée par (G) : $P_{th} = \dot m_{carb}\,pci$. Les deux relations demandées sont donc :

$$\boxed{P_{th} = \dot m_{carb}\,pci}$$

$$\boxed{P_u = \dot m\,c_p(T_{ec} - T_{ad}) - \dot m_{carb}\,pci}$$

### Q23
#### Solution
Le gaz exerce une poussée sur les pistons mobiles : il **fournit** de la puissance mécanique aux parois, donc la puissance utile *reçue par le fluide* est négative, $P_u < 0$, et :

$$\boxed{P_m = -P_u > 0}$$

### Q24
#### Solution
$P_m = -P_u = \dot m_{carb}\,pci - \dot m\,c_p(T_{ec}-T_{ad})$. En mélange stœchiométrique, avec $\dot m \approx \dot m_{air}$, on a $\dot m_{carb} = \dot m_{air}/(pco)_{air}\approx \dot m/(pco)_{air}$ (Q19b), d'où :

$$\boxed{P_m = \dot m\left[\frac{pci}{(pco)_{air}} - c_p(T_{ec} - T_{ad})\right]}$$

### Q25
#### Solution
Le bloc moteur aspire le volume total C par 2 tours de vilebrequin (4 cylindres de cylindrée unitaire C/4, un remplissage par cycle de 2 tours) ; le débit volumique moyen est donc $C f_{vilb}/2$, d'où :

$$\boxed{\dot m = \rho_{ad}\,C\,\frac{f_{vilb}}{2}}$$

### Q26
#### Solution
**a)** Loi des gaz parfaits : $\rho = \dfrac{PM}{RT}$ (avec M ≈ Mair = 29 g/mol), Pad = 1 bar = 10⁵ Pa, Tad = 290 K :

$$\rho_{ad} = \frac{10^5 \times 0{,}029}{8{,}31 \times 290} \approx \boxed{1{,}20\ \mathrm{kg/m^3}}$$

**b)** Avec C = 2 L = 2×10⁻³ m³ et fvilb = 2400 tr/min = 40 Hz (régime de Q17) :

$$\dot m = \frac{10^5 \times 0{,}029}{8{,}31 \times 290}\times 2\times10^{-3} \times \frac{40}{2} \approx 4{,}81\times10^{-2}\ \mathrm{kg/s}$$

$$\dot n_{air} \simeq \frac{\dot m}{M_{air}} = \frac{4{,}81\times10^{-2}}{0{,}029} \approx \boxed{1{,}66\ \mathrm{mol/s}}$$

**c)** Avec cp = 1200 J·K⁻¹·kg⁻¹, pci = 44×10⁶ J/kg, (pco)air = 16, Tad = 290 K, Tec = 1200 K :

$$P_{m,atmo} = \dot m\left[\frac{pci}{(pco)_{air}} - c_p(T_{ec}-T_{ad})\right] = 4{,}81\times10^{-2}\left[\frac{44\times10^6}{16} - 1200 \times 910\right]$$

$$P_{m,atmo} = 4{,}81\times10^{-2} \times 1{,}658\times10^6 \approx 8{,}0\times10^4\ \mathrm{W}$$

$$\boxed{P_{m,atmo} \approx 80\ \mathrm{kW} \approx 108\ \mathrm{ch}}$$

### Q27
#### Solution
**a)** La compression augmente $P_{ad}/T_{ad}$, donc la quantité d'air admise par cycle à cylindrée fixée. À régime constant, le débit molaire augmente.
**b)** À la stœchiométrie, plus d'air permet de brûler plus de carburant par cycle, d'où le gain de puissance.
**c)** La turbine récupère une partie de l'énergie des gaz d'échappement pour entraîner le compresseur.

### Q28
#### Solution
Décomposition totale du protoxyde d'azote :

$$\boxed{\mathrm{2\,N_2O\,(g) \rightarrow 2\,N_2\,(g) + O_2\,(g)}}$$

### Q29
#### Solution
Pour 2 mol de N2O décomposé, on obtient 2 mol de N2 et 1 mol de O2, soit 3 mol de gaz au total. Pourcentage molaire de O2 dans le gaz de décomposition :

$$\frac{1}{3} \approx \boxed{33{,}3\ \%}$$

Dans l'air, il est de 20 %. Le gaz de décomposition est donc nettement plus riche en dioxygène que l'air : c'est ce qui permet de brûler davantage de carburant (intérêt du kit NOS).

### Q30
#### Solution
1 mol d'octane exige $\frac{25}{2}$ mol de O2 ; comme 2 mol de N2O libèrent 1 mol de O2, il faut 25 mol de N2O par mol d'octane. Le pouvoir comburivore en N2O est le rapport des masses :

$$(pco)_{N_2O} = \frac{25\,M_{N_2O}}{M_{carb}} = \frac{25 \times 44}{114}$$

$$\boxed{(pco)_{N_2O} \approx 9{,}65}$$

### Q31
#### Solution
Débit massique de N2O : $\dot m_{N_2O} = \dot n_{N_2O} M_{N_2O} = 3{,}7 \times 0{,}044 = 0{,}1628$ kg/s. Le crochet vaut :

$$\begin{aligned}
\frac{pci}{(pco)_{N_2O}}-c'_p(T_{ec}-T_{ad})
&\simeq \left(\frac{44\times10^6}{9{,}649}-1100\times(630-330)\right)\mathrm{J/kg}\\
&\simeq (4{,}56\times10^6-3{,}3\times10^5)\ \mathrm{J/kg}\\
&\simeq 4{,}23\times10^6\ \mathrm{J/kg}.
\end{aligned}$$

$$P_{m,full\ nitro} = 0{,}1628 \times 4{,}23\times10^6 \approx 6{,}89\times10^5\ \mathrm{W}$$

$$\boxed{P_{m,full\ nitro} \approx 689\ \mathrm{kW} \approx 936\ \mathrm{ch}}$$

C'est environ **2,75 fois** la puissance du moteur turbocompressé (340 ch) : une puissance théorique considérable, que le moteur ne supporterait pas.

### Q32
#### Solution
L'accroissement étant limité à 40 % de la puissance nominale :

$$P_{m,boost} = 1{,}40 \times P_{m,turbo} = 1{,}40 \times 340\ \mathrm{ch}$$

$$\boxed{P_{m,boost} = 476\ \mathrm{ch} \approx 350\ \mathrm{kW}}$$

### Q33
#### Solution
Masse totale de N2O embarquée : $2 \times 7300\ \mathrm{g} = 14{,}6\ \mathrm{kg}$, soit $n = \frac{14600}{44} = 331{,}8$ mol. Durée maximale du boost à $\dot n_{N_2O} = 0{,}5$ mol/s :

$$t = \frac{331{,}8}{0{,}5} \approx 664\ \mathrm{s}$$

$$\boxed{t_{boost} \approx 660\ \mathrm{s} \approx 11\ \mathrm{min}}$$

## Partie IV — Le protoxyde d'azote : un gaz prétendument « fun » ?

### Q34
#### Solution
**a)** La molécule $\mathrm{N_2O}$ possède $2\times5+6=16$ électrons de valence. Pour que les trois atomes aient chacun un octet, les huit doublets doivent comprendre quatre doublets liants. Le tableau donne les doublets non liants dans l'ordre N terminal, N central, O.

| Forme mésomère | Doublets non liants |
|---|---|
| 1. $\mathrm{N{\equiv}N^{+}{-}O^{-}}$ | 1, 0, 3 |
| 2. $\mathrm{N^{-}{=}N^{+}{=}O}$ | 2, 0, 2 |
| 3. $\mathrm{N^{2-}{-}N^{+}{\equiv}O^{+}}$ | 3, 0, 1 |

Les trois formes respectent donc l'octet. La troisième contribue très peu, car elle porte une charge $-2$ sur l'azote terminal et une charge positive sur l'oxygène.

La question semble compter comme troisième écriture la structure sans charges $\mathrm{N{\equiv}N{=}O}$ (doublets non liants 1, 0, 2). **Cette écriture est à exclure** car elle attribue dix électrons à l'azote central, élément de la deuxième période.

**b)** Les deux formes principales ont des poids différents. La forme 1 prédomine car elle place la charge négative sur l'oxygène, plus électronégatif que l'azote. Les deux formes suggèrent des dipôles de sens opposés. Leurs contributions inégales et l'absence de symétrie échangeant les extrémités font prévoir un **moment dipolaire non nul**. Ce raisonnement qualitatif ne permet pas d'en calculer la valeur.

### Q35
#### Solution
**a)** À 520 K, NH4NO3 est liquide (Tfus = 443 K) et H2O est gazeux (Tvap = 373 K). Par un cycle de Hess (grandeurs supposées indépendantes de T entre deux changements d'état) :

$$\Delta_r H^\circ = 2\left[\Delta_f H^\circ(H_2O,l) + \Delta_{vap}H^\circ(H_2O)\right] + \Delta_f H^\circ(N_2O,g) - \left[\Delta_f H^\circ(NH_4NO_3,s) + \Delta_{fus}H^\circ(NH_4NO_3)\right]$$

$$\Delta_r H^\circ = 2(-285{,}1 + 40{,}8) + 82{,}05 - (-365{,}6 + 5{,}86) = \boxed{-46{,}8\ \mathrm{kJ/mol}}$$

La réaction est exothermique. D'après la loi de Van 't Hoff,

$$\frac{\mathrm d\ln K^\circ}{\mathrm dT}=\frac{\Delta_r H^\circ}{RT^2}<0.$$

L'équilibre favorise donc davantage les produits **à basse température**, dans le domaine où le nitrate reste liquide et l'eau gazeuse. C'est la variation de $\Delta_r G^\circ/(RT)$ qui détermine celle de $K^\circ$.

**b)** Changements d'état à T de fusion/vaporisation :

$$\begin{aligned}
S^\circ(\mathrm{NH_4NO_3},l)&=S^\circ(\mathrm{NH_4NO_3},s)+\frac{\Delta_{fus}H^\circ}{T_{fus}}\\
&=\left(151{,}1+\frac{5{,}86\times10^3}{443}\right)\ \mathrm{J\,K^{-1}\,mol^{-1}}\\
&\simeq \boxed{164{,}3\ \mathrm{J\,K^{-1}\,mol^{-1}}}.
\end{aligned}$$

$$\begin{aligned}
S^\circ(\mathrm{H_2O},g)&=S^\circ(\mathrm{H_2O},l)+\frac{\Delta_{vap}H^\circ}{T_{vap}}\\
&=\left(69{,}91+\frac{40{,}8\times10^3}{373}\right)\ \mathrm{J\,K^{-1}\,mol^{-1}}\\
&\simeq \boxed{179{,}3\ \mathrm{J\,K^{-1}\,mol^{-1}}}.
\end{aligned}$$

**c)** Entropie standard de la réaction (1) :

$$\Delta_r S^\circ = 2S^\circ(H_2O,g) + S^\circ(N_2O,g) - S^\circ(NH_4NO_3,l)$$

$$\Delta_r S^\circ = 2 \times 179{,}3 + 219{,}9 - 164{,}3 \simeq \boxed{+414\ \mathrm{J\,K^{-1}mol^{-1}}}$$

Signe positif justifié : 1 mol de liquide produit 3 mol de gaz, le désordre augmente.

**d)** Enthalpie libre standard de réaction :

$$\boxed{\begin{aligned}
\Delta_r G^\circ(T)&=\Delta_r H^\circ-T\Delta_r S^\circ\\
&\simeq (-46{,}8\times10^3-414\,T)\ \mathrm{J/mol}
\end{aligned}}$$

La température $T$ est exprimée en kelvins.

**e)** À T = 520 K : $\Delta_r G^\circ \simeq (-46\,810 - 520 \times 414{,}16)\ \mathrm{J/mol}\simeq -2{,}6217\times10^5\ \mathrm{J/mol}$, puis :

$$\ln K^\circ = -\frac{\Delta_r G^\circ}{RT} \simeq \frac{2{,}6217\times10^5}{8{,}31 \times 520} \simeq 60{,}7$$

$$\boxed{K^\circ(520\ \mathrm{K}) \simeq e^{60{,}7} \approx 2\times10^{26}}$$

Puisque $K^\circ\gg 1$, la décomposition du nitrate d'ammonium fondu est quasi totale à 520 K aux pressions usuelles.

### Q36
#### Solution
La réaction (1) a pour quotient réactionnel (NH4NO3 liquide : activité 1) :

$$Q_r = \frac{p(N_2O)}{p^\circ}\left(\frac{p(H_2O)}{p^\circ}\right)^2$$

**a)** Ajout de vapeur d'eau à T et V constants : $p(\mathrm{H_2O})$ augmente tandis que $p(\mathrm{N_2O})$ reste inchangée avant réaction, donc Qr augmente et dépasse K° : le système évolue dans le **sens indirect** (reformation de NH4NO3). La vapeur d'eau inhibe la décomposition.

**b)** Ajout d'un gaz inerte à T et P constants : à pression totale constante, les pressions partielles de N2O et de H2O diminuent (dilution) ; Qr, proportionnel à $p(N_2O)p(H_2O)^2$, diminue et devient inférieur à K° : le système évolue dans le **sens direct** (décomposition favorisée). C'est cohérent avec la loi de modération : à P constante, l'ajout d'inerte équivaut à une détente, qui favorise le côté produisant le plus de moles de gaz (3 mol de gaz côté produits).

### Q37
#### Solution
Bilan de matière à la date t pour la réaction (2) : n(t) restant en N2O, $n_1 - n(t)$ formé en N2, $\frac{n_1 - n(t)}{2}$ formé en O2. Le nombre total de moles de gaz vaut :

$$n_{tot}(t) = n(t) + \frac{3}{2}(n_1 - n(t)) = \frac{3n_1 - n(t)}{2}$$

Par la loi des gaz parfaits ($P_1 V = n_1 RT$) :

$$P(t) = \frac{n_{tot}RT}{V} = \frac{3n_1 - n(t)}{2}\,\frac{RT}{V}$$

$$\boxed{P(t)-\frac{3}{2}P_1=-\frac{n(t)\,RT}{2V}}$$

### Q38
#### Solution
En dérivant la relation de Q37 : $\dfrac{dP}{dt} = -\dfrac{RT}{2V}\dfrac{dn}{dt}$. La vitesse volumique $v = -\dfrac{1}{V}\dfrac{dn}{dt}$ vaut donc :

$$\boxed{v = \frac{2}{RT}\,\frac{dP}{dt}}$$

### Q39
#### Solution
La loi d'ordre 1 donne $v=k\,n(t)/V$. D'après Q37, $n(t)/V=(3P_1-2P)/(RT)$. En identifiant avec la vitesse de Q38, on obtient

$$\frac{2}{RT}\frac{\mathrm dP}{\mathrm dt}=k\,\frac{3P_1-2P}{RT}$$

$$\boxed{\frac{dP}{dt} + kP = \frac{3}{2}\,kP_1}$$

### Q40
#### Solution
Équation linéaire du premier ordre : solution particulière $P = \frac{3P_1}{2}$, régime transitoire en $e^{-kt}$, avec $P(0) = P_1$ :

$$\boxed{P(t) = \frac{P_1}{2}\left(3 - e^{-kt}\right)}$$

Graphe : courbe croissante, concave, partant de P1 à t = 0 et tendant vers l'asymptote horizontale $P = \frac{3}{2}P_1$ (cohérent avec le tableau : P/P1 croît de 1,000 vers 1,5).

### Q41
#### Solution
De l'expression de P(t) : $3 - \dfrac{2P}{P_1} = e^{-kt}$, donc :

$$\ln\left(3 - \frac{2P}{P_1}\right) = -kt$$

La droite de la figure 7 passe par l'origine et par le point d'abscisse $90\ \mathrm{s}$ et d'ordonnée voisine de $-0{,}99$. Sa pente vaut $-k$. Le tableau permet de préciser la dernière ordonnée avec $P/P_1=1{,}314$.

$$\ln(3 - 2 \times 1{,}314) = \ln(0{,}372) = -0{,}989$$

$$k = \frac{0{,}989}{90} \approx 1{,}10\times10^{-2}\ \mathrm{s^{-1}}$$

$$\boxed{k \approx 1{,}1\times10^{-2}\ \mathrm{s^{-1}}}$$

(Les autres points du tableau donnent la même pente à 1 % près : k ≈ 1,10×10⁻² s⁻¹.)

### Q42
#### Solution
Pour une réaction d'ordre 1, $t_{1/2} = \dfrac{\ln 2}{k}$ :

$$t_{1/2} = \frac{0{,}693}{1{,}1\times10^{-2}} \approx \boxed{63\ \mathrm{s}}$$

### Q43
#### Solution
Loi d'Arrhenius : $k = A\exp\!\left(-\dfrac{E_a}{RT}\right)$. Le rapport des constantes de vitesse à T2 = 1200 K et T1 = 873 K vaut :

$$\frac{k(T_2)}{k(T_1)} = \exp\!\left[-\frac{E_a}{R}\left(\frac{1}{T_2} - \frac{1}{T_1}\right)\right] = \exp\!\left[\frac{280\times10^3}{8{,}31}\left(\frac{1}{873} - \frac{1}{1200}\right)\right] \simeq e^{10{,}517} \approx 3{,}7\times10^4$$

Le temps de demi-réaction est inversement proportionnel à k :

$$t_{1/2}(1200\ \mathrm{K}) = \frac{63}{3{,}7\times10^4} \approx 1{,}7\times10^{-3}\ \mathrm{s}$$

$$\boxed{t_{1/2}(1200\ \mathrm{K}) \approx 1{,}7\ \mathrm{ms}}$$

### Q44
#### Solution
À $1\,200\ \mathrm{K}$, le temps de demi-réaction de $1{,}7\ \mathrm{ms}$ est court devant les quelques dizaines de millisecondes de la compression. Le protoxyde peut donc libérer rapidement du dioxygène et permettre la combustion de davantage de carburant. Toutefois, cette température n'est atteinte qu'en fin de compression. Sans connaître l'évolution de la température, on ne peut pas affirmer que la décomposition est alors totale.

## Partie V — Du « cash » en pierres précieuses modifiées

### Q45
#### Solution
**a)** Un état stationnaire d'énergie E s'écrit $\psi(x,t) = \phi(x)\exp\!\left(-jEt/\hbar\right)$, où $\phi$ est la partie spatiale.

**b)** En reportant dans l'équation de Schrödinger, on obtient l'équation de Schrödinger indépendante du temps :

$$-\frac{\hbar^2}{2m}\phi''(x) + V(x)\phi(x) = E\phi(x)$$

Dans le puits (V = 0 pour x ∈ [0, a]) :

$$\phi''(x) + \frac{2mE}{\hbar^2}\phi(x) = 0$$

**c)** Les parois infinies imposent $\phi(0)=\phi(a)=0$. Pour $E=0$, une solution affine qui s'annule aux deux extrémités est nulle.

Pour $E<0$, la condition en $0$ impose $\phi(x)=A\sinh(\sqrt{-2mE}\,x/\hbar)$ et celle en $a$ impose $A=0$. Ces solutions nulles ne décrivent aucun état physique.

Pour $E>0$, en posant $k=\sqrt{2mE}/\hbar$, on obtient

$$\phi(x)=A\sin(kx)+B\cos(kx).$$

La condition à l'origine donne $B=0$. Comme $A\ne 0$, celle en $a$ donne $\sin(ka)=0$, soit $ka=n\pi$ avec $n$ entier strictement positif. L'énergie est donc **quantifiée**.

$$\boxed{E_n = \frac{n^2\pi^2\hbar^2}{2ma^2} = \frac{n^2 h^2}{8ma^2}}$$

### Q46
#### Solution
**a)** D'après Q45 :

$$\begin{aligned}
E_1&=\frac{\pi^2\hbar^2}{2ma^2},\\
E_2&=\frac{4\pi^2\hbar^2}{2ma^2}=4E_1.
\end{aligned}$$

Les valeurs fournies pour $a=0{,}633\ \mathrm{nm}$, $E_1=0{,}931\ \mathrm{eV}$ et $E_2=3{,}74\ \mathrm{eV}$, présentent un léger écart avec le modèle. En effet, $4\times 0{,}931=3{,}724$ et les constantes de la dernière page donnent $E_1\simeq 0{,}941\ \mathrm{eV}$ et $E_2\simeq 3{,}76\ \mathrm{eV}$. On conserve les deux valeurs fournies pour l'application numérique.

**b)** Le puits est élargi à $a' = 2^{1/3}a$ ; comme $E_n \propto 1/a^2$, les nouveaux niveaux valent $E'_n = E_n/2^{2/3}$ :

$$E'_1 = \frac{0{,}931}{2^{2/3}} \approx \boxed{0{,}586\ \mathrm{eV}}$$

$$E'_2 = \frac{3{,}74}{2^{2/3}} \approx \boxed{2{,}36\ \mathrm{eV}}$$

### Q47
#### Solution
La lumière blanche pénétrant dans le cristal modifié peut être absorbée par la transition E'1 → E'2, d'énergie :

$$\Delta E=E'_2-E'_1=\frac{3{,}74-0{,}931}{2^{2/3}}\ \mathrm{eV}\simeq 1{,}77\ \mathrm{eV}$$

Longueur d'onde absorbée :

$$\lambda=\frac{hc}{\Delta E}\simeq\frac{6{,}63\times10^{-34}\times3{,}00\times10^8}{1{,}76956\times1{,}60\times10^{-19}}\ \mathrm{m}\simeq 703\ \mathrm{nm}$$

$$\boxed{\lambda \approx 703\ \mathrm{nm}\ \text{(rouge)}}$$

D'après la roue des couleurs (figure 8), la couleur complémentaire du rouge est le **vert**. Le cristal modifié absorbe le rouge et transmet sa complémentaire :

$$\boxed{\text{lumière transmise : verte — le cristal traité prend l'aspect d'une émeraude}}$$

## Bilan

- **Partie I (mécanique du solide)** : PFD sur le container glissant (Coulomb en glissement : $T_0 = f_0 N_0$) → $F = f_0 m_0 g$ ; théorème de la puissance cinétique sur la voiture → $P_m = FV = 450$ kW ≈ 611 ch (≈ 306 ch par voiture, réaliste) ; loi du moment cinétique scalaire sur chaque roue (pivot parfait, régime constant) → $T_1 = 0$, $\Gamma_m = \frac{d}{2}T_2 = 4500$ N·m ; le couple moteur est interne, il n'intervient pas dans le moment sur la voiture entière.

  $N_1 = \frac{mg}{2} + \frac{f_0 m_0 g h}{2b}$, $N_2 = \frac{mg}{2} - \frac{f_0 m_0 g h}{2b}$ ; critère suffisant de non-glissement $|T_k| < f N_k$ → traction-avant : $m_{0\max} \approx 3{,}2$ t < 4,5 t (échec) ; propulsion arrière : $m'_{0\max} \approx 4{,}6$ t > 4,5 t (succès, marge ~2 %).
- **Partie II (Doppler)** : Maxwell-Faraday + transformation (σ) → $f_2/f_1 = (c-V)/(c+V)$, $\Delta f \approx -2f_1 V/c$ ; Q12 : Δf = −5,0 kHz → V ≈ 112 km/h ; radar ULB : portée $c/(2f_r) = 300$ m, $f_{s\min} \approx 16{,}1$ kHz, $\delta V = \frac{c f_s}{2f_1 N} \approx 0{,}97$ m/s ≈ 3,5 km/h.
- **Partie III (thermochimie du moteur)** : cycle de Beau de Rochas, $\eta = 1 - a^{1-\gamma} \approx 46$ % (a = 8, γ = 1,3) ; τ = 2/fvilb = 50 ms ; (pco)air = 62,5 Mair/Mcarb ≈ 15,9 ; pci ≈ 44 MJ/kg ; premier principe en écoulement : $\dot m c_p \Delta T = P_{th} + P_u$ ; $P_m = \dot m[\frac{pci}{(pco)_{air}} - c_p\Delta T]$ ; $\dot m = \rho_{ad} C f_{vilb}/2$ ; atmosphérique : ρad ≈ 1,20 kg/m³, ṁ ≈ 48 g/s, nair ≈ 1,66 mol/s, P ≈ 80 kW ≈ 108 ch ; turbo : nair = 3,7 mol/s, P = 340 ch ; (pco)N2O = 25×44/114 ≈ 9,65 ; full nitro ≈ 936 ch (théorique) ; boost limité à 476 ch ; autonomie du kit ≈ 11 min.
- **Partie IV (chimie de N2O)** : trois formes mésomères à octet (l'écriture N≡N=O est exclue) ; N2O polaire ; $\Delta_r H^\circ = -46{,}8$ kJ/mol, $\Delta_r S^\circ = +414$ J·K⁻¹·mol⁻¹, $K^\circ(520\ \mathrm{K}) \approx 2\times10^{26}$ ; ordre 1 : $P(t) = \frac{P_1}{2}(3 - e^{-kt})$, $k \approx 1{,}1\times10^{-2}$ s⁻¹, $t_{1/2} \approx 63$ s à 873 K et ≈ 1,7 ms à 1200 K (Arrhenius) → décomposition rapide à la température de fin de compression.
- **Partie V (mécanique quantique)** : puits infini, $E_n = n^2h^2/(8ma^2)$ ; élargissement du puits à $a' = 2^{1/3}a$ → $E'_1 \approx 0{,}586$ eV, $E'_2 \approx 2{,}36$ eV ; absorption à λ ≈ 703 nm (rouge) → transmission verte (aspect émeraude).
