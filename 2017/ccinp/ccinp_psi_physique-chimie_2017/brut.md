# CCINP PSI — Physique-chimie 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique de Physique-Chimie de la filière PSI du concours CCINP, session 2017 (mercredi 3 mai, 8 h – 12 h, durée 4 h, calculatrices autorisées). Le sujet comporte **quatre parties indépendantes** — poids respectifs ≈ 30 %, 15 %, 38 %, 17 % — et **30 questions**, avec des données numériques et mathématiques en fin de sujet (célérité de la lumière, masses molaires de Sn et Bi, température de fusion de l'eutectique Sn–Ag, potentiels standard, formules trigonométriques, séries de Fourier) :

- **Partie I — Principe de l'actionneur électromécanique linéaire synchrone** (Q1–Q11) : théorème d'Ampère dans un circuit magnétique à entrefer, champ dans l'entrefer, onde magnétique plane progressive sinusoïdale, force sur un dipôle mobile, condition de synchronisme ;
- **Partie II — Pilotage de l'actionneur synchrone** (Q12–Q15) : onduleurs de tension, signaux créneaux et commande en quadrature des deux phases, harmoniques de la force, commande décalée à trois niveaux ;
- **Partie III — Soudure de la connectique** (Q16–Q27) : diagramme binaire solide-liquide Bi–Sn, courbes de refroidissement et règle des moments, oxydation par aération différentielle, bilan thermique de la solidification d'un point de soudure ;
- **Partie IV — Capteur optique de position** (Q28–Q30) : laser modélisé comme un oscillateur bouclé, modes propres de la cavité résonante, effet de la dilatation thermique sur la fréquence émise.

**Limite de la source** : le sujet a été extrait en texte sans OCR fiable des figures (figures 1 à 11). Pour les questions d'allure graphique, le tracé est décrit en bloc texte ; pour les lectures sur diagramme, la méthode est donnée et la valeur déductible du texte ou des données est indiquée. Les limites sont signalées dans la revue.

## Partie I — Principe de l'actionneur électromécanique linéaire synchrone

I.1 (Q1–Q6) : multi-pôle magnétique et champ dans l'entrefer ; I.2 (Q7) : multi-pôle quasi-sinusoïdal ; I.3 (Q8–Q9) : onde magnétique progressive ; I.4 (Q10–Q11) : force sur la spire mobile et synchronisme.

### Q1
#### Solution
- $\mu_0$ (perméabilité magnétique du vide) s'exprime en **H·m⁻¹** (henry par mètre), c'est-à-dire aussi N·A⁻² ou T·m·A⁻¹ ;
- $\mu_r$ est **sans unité** (rapport de deux perméabilités) ;
- pour le fer doux, $\mu_r$ est de l'ordre de $10^3$ (typiquement $10^2$ à $10^4$ selon les alliages).

### Q2
#### Solution
La géométrie est invariante par translation selon $\vec{e_z}$ (conducteurs infiniment longs selon $z$, plaques infinies) et, à l'intérieur de l'entrefer, selon $\vec{e_y}$ (plaques parallèles, entrefer constant). Les champs ne dépendent donc que de la variable $x$ (avec une périodicité $2L$ selon $x$) :

$\vec{B} = \vec{B}(x)$ et $\vec{H} = \vec{H}(x)$.

### Q3
#### Solution
Dans l'approximation des régimes quasi-stationnaires, l'équation de Maxwell-Ampère dans un milieu magnétique ne fait intervenir que les courants libres :

$$\vec{\nabla}\wedge\vec{H} = \vec{j}$$

Appliquée (théorème d'Ampère) à la ligne de champ moyenne fermée, qui enlace un seul conducteur (courant enlacé $I$), avec $\vec{H}$ uniforme par morceaux :

$$\oint \vec{H}\cdot\vec{dl} = I$$

$$\boxed{2e\,H_{air} + l_{fer}\,H_{fer} = I}$$

### Q4
#### Solution
C'est la **conservation du flux magnétique** : la composante normale de $\vec{B}$ est continue à l'interface fer-air. L'équation de Maxwell qui la traduit est l'équation de Maxwell-Gauss magnétique :

$$\vec{\nabla}\cdot\vec{B} = \vec{0}$$

Dans un tube de champ, le flux $B\,S$ est conservé, d'où l'égalité des composantes normales :

$$\boxed{B_{fer} = B_{air} = B}$$

### Q5
#### Solution
Lois de comportement : dans l'air (assimilé au vide) $B = \mu_0 H_{air}$ ; dans le fer $B = \mu_0\mu_r H_{fer}$ :

$$B = \mu_0 H_{air}$$

$$B = \mu_0\,\mu_r\,H_{fer}$$

En reportant dans la relation de Q3–Q4 :

$$B\left(2e + \frac{l_{fer}}{\mu_r}\right) = \mu_0 I$$

Comme $l_{fer}/\mu_r \ll e$ :

$$\boxed{B \approx \frac{\mu_0 I}{2e}}$$

Le champ étant inversement proportionnel à l'entrefer, on a intérêt à un entrefer **réduit**.

### Q6
#### Solution
Entre deux conducteurs voisins parcourus par des courants opposés, le champ est approximativement uniforme et dirigé selon $+\vec{e_y}$ ; il change de signe au voisinage de chaque conducteur. L'allure de $B(x)$ est donc un **signal créneau périodique de période $2L$**, alternant $+B_0$ et $-B_0$ avec $B_0 = \mu_0 I/(2e)$ :

```text
B(x)
+B0 |█████     |█████     |█████
    |    |     |    |     |    |
  0 +----+-----+----+-----+----+--→ x
    |    |     |    |     |    |
−B0 |    |█████|    |█████|    |
    0    L    2L   3L    4L   5L
```

### Q7
#### Solution
Avec trois conducteurs aller et trois conducteurs retour répartis sur $\Delta L < L/4$ autour de chaque pôle, les discontinuités du créneau sont lissées : $B(x)$ est **quasi sinusoïdale**, de période $2L$, d'amplitude voisine de $B_0$, en phase avec $\cos(\pi x/L)$ (positive centrée en $x=0$, négative centrée en $x=L$) :

```text
B(x) ≈ B0 cos(πx/L)
+B0 |   ╭──╮        ╭──╮
  0 |──╯    ╰──────╯    ╰──→ x
−B0 |        ╰──╮
    +--+---+---+---+---+--→
     −L/2  0  L/2  L  3L/2
```

### Q8
#### Solution
On a $\cos\!\left(\dfrac{\pi(x-L/2)}{L}\right) = \sin\!\left(\dfrac{\pi x}{L}\right)$, d'où :

$$\vec{B}(x,t) = K I_s\left[\cos(\omega_s t)\cos\!\left(\frac{\pi x}{L}\right) + \sin(\omega_s t)\sin\!\left(\frac{\pi x}{L}\right)\right]\vec{e_y}$$

$$\boxed{\vec{B}(x,t) = K I_s \cos(\omega_s t - kx)\,\vec{e_y}, \qquad k = \frac{\pi}{L}}$$

C'est une **onde plane progressive sinusoïdale** se propageant vers les $x$ croissants, à la vitesse :

$$\boxed{v_s = \frac{\omega_s}{k} = \frac{\omega_s L}{\pi}}$$

### Q9
#### Solution
Pour inverser le sens de propagation, il faut inverser le déphasage entre les deux phases, c'est-à-dire **permuter les alimentations des deux multi-pôles** (échanger $i_1$ et $i_2$) : on obtient $\cos(\omega_s t + kx)$, onde progressive vers les $x$ décroissants.

Application numérique : $v_s = 500$ km/h $= 138{,}9$ m/s et $f_s = 100$ Hz, avec $v_s = 2 f_s L$ :

$$L = \frac{v_s}{2 f_s}$$

$$\boxed{L = \frac{138{,}9}{2\times 100} \approx 0{,}69\ \text{m}}$$

### Q10
#### Solution
Avec $\vec{M} = 2LbI\,\vec{e_y}$ et $\vec{B}(x,t) = B_0\cos(\omega_s t - kx)\,\vec{e_y}$, on a $\partial B_y/\partial x = B_0 k\sin(\omega_s t - kx)$. À la position de la spire $x(t) = x_0 + vt$ :

$$F_x(t) = M\,\frac{\partial B_y}{\partial x}\bigg|_{x=x(t)}$$

$$\boxed{F_x(t) = 2bL\,I\,B_0\,k\,\sin\!\big((\omega_s - kv)\,t - kx_0\big)}$$

### Q11
#### Solution
Par analogie avec les machines synchrones, la force moyenne est non nulle si la spire se déplace à la **vitesse de synchronisme** $v = v_s = \omega_s/k$ (alors $\omega_s - kv = 0$) :

$$\boxed{\vec{F} = -2bL\,I\,B_0\,k\,\sin(kx_0)\,\vec{e_x}}$$

La composante $F_x$ est maximale en valeur absolue pour $kx_0 = \pm\pi/2$, soit :

$$\boxed{x_0 = \pm\frac{\pi}{2k} = \pm\frac{L}{2} \quad (\text{à } L \text{ près})}$$

## Partie II — Pilotage de l'actionneur synchrone

II.1 (Q12–Q13) : onduleurs de tension et commande des deux phases ; II.2 (Q14–Q15) : contenu harmonique de la force et commande décalée.

### Q12
#### Solution
Quand K1a et K1d sont fermés, $u_1 = +U$ ; quand K1b et K1c sont fermés, $u_1 = -U$. Sur une période, $u_1(t)$ est donc un **signal créneau symétrique**, de valeur moyenne nulle :

```text
u1(t)
+U |█████|
   |     |
 0 +-----+-----+---→ t
   |     |
−U |     |█████|
   0    T/2    T
```

($+U$ sur $[0, T/2]$, $-U$ sur $[T/2, T]$.)

### Q13
#### Solution
Il faut alimenter la phase 2 **en quadrature** de la phase 1.

- Translation vers les $x > 0$ : $u_2$ en retard de $T/4$ sur $u_1$ (comme $i_2 = I_s\sin\omega_s t$ par rapport à $i_1 = I_s\cos\omega_s t$). **K2a et K2d fermés sur $[T/4, 3T/4]$** ; K2b et K2c fermés sur $[3T/4, T] \cup [0, T/4]$.
- Translation vers les $x < 0$ : $u_2$ en avance de $T/4$ sur $u_1$ (on permute les deux phases). **K2a et K2d fermés sur $[3T/4, T] \cup [0, T/4]$** ; K2b et K2c fermés sur $[T/4, 3T/4]$.

### Q14
#### Solution
À la vitesse de synchronisme $v = v_s = \omega_s/k$, en dérivant $\vec{B}(x,t)$ par rapport à $x$ et en évaluant en $x = x_0 + v_s t$ :

- terme fondamental : $\omega_s t - kx + \varphi_1 = \varphi_1 - kx_0$ (constant) ;
- harmonique 3 : $3\omega_s t + kx + \varphi_3 = 4\omega_s t + kx_0 + \varphi_3$ ;
- harmonique 5 : $5\omega_s t - kx + \varphi_5 = 4\omega_s t - kx_0 + \varphi_5$.

D'où :

$$\boxed{F_x(t) = 2LbI\,K\,k\Big[I_1\sin(\varphi_1 - kx_0) + I_3\sin(4\omega_s t + kx_0 + \varphi_3) + I_5\sin(4\omega_s t - kx_0 + \varphi_5)\Big]}$$

La force comporte une composante continue et une vibration de pulsation $4\omega_s$. La fréquence de la **première vibration** de $F(t)$ est :

$$\boxed{f_{vib} = \frac{4\omega_s}{2\pi} = 4f_s}$$

### Q15
#### Solution
Les séquences de fermeture données conduisent à une tension **créneau à trois niveaux** : $u_1 = +U$ sur $[\alpha T/2, T/2 - \alpha T/2]$, $u_1 = -U$ sur $[T/2 + \alpha T/2, T - \alpha T/2]$, et $u_1 = 0$ sur les encoches de largeur $\alpha T$ centrées en $0$ et $T/2$ (K1a+K1b ou K1c+K1d fermés ensemble). Pour $\alpha \approx 0{,}1$ :

```text
u1(t) pour α = 0,1
+U |      ████████        |
   |      |      |        |
 0 |------+      +--------+--------+---→ t
   |      |      |        |        |
−U |      |      |        |████████|
   0    0,05T  0,45T   0,55T   0,95T   T
```

La série de Fourier fournie en données (signal 1) donne l'amplitude de l'harmonique $n = 2k+1$ proportionnelle à $\cos(n\alpha\pi)/n$. L'harmonique 3 — à l'origine de la vibration à $4f_s$ trouvée en Q14 — s'annule pour $\cos(3\alpha\pi) = 0$, soit $3\alpha\pi = \pi/2$ :

$$\boxed{\alpha = \frac{1}{6} \approx 0{,}17}$$

## Partie III — Soudure de la connectique

III.1 (Q16–Q21) : diagramme binaire Bi–Sn et choix du mélange ; III.2 (Q22–Q24) : oxydation de la soudure ; III.3 (Q25–Q27) : refroidissement et solidification d'un point de soudure.

### Q16
#### Solution
En première approximation, Bi et Sn sont non miscibles à l'état solide (les phases solides sont les métaux purs). Sur le diagramme isobare :

- **Domaine I** : liquide homogène $L$ ;
- **Domaine II** : $L + \mathrm{Bi(s)}$ ;
- **Domaine III** : $L + \mathrm{Sn(s)}$ ;
- **Domaine IV** : $\mathrm{Bi(s)} + \mathrm{Sn(s)}$.

### Q17
#### Solution
Le point **E** est le **point eutectique** ($\theta_E = 138$ °C, $w_{Sn} = 42\%$ massique). Composition molaire : pour 100 g d'alliage, $n_{Sn} = 42/119 = 0{,}353$ mol et $n_{Bi} = 58/209 = 0{,}278$ mol, d'où :

$$x_{Sn} = \frac{n_{Sn}}{n_{Sn}+n_{Bi}}$$

$$\boxed{x_{Sn} \approx 0{,}56 \quad (x_{Bi} \approx 0{,}44)}$$

### Q18
#### Solution
Courbes de refroidissement $\theta(t)$ (descente = refroidissement, rupture de pente au liquidus, plateau à température constante pendant le changement d'état) :

- **M1** ($w_{Sn}=0$, Bi pur) : descente de 300 °C à **271 °C**, plateau à 271 °C (solidification du Bi pur), puis descente. Rupture de pente à **271 °C**.
- **M2** ($w_{Sn}=0{,}20$, hypoeutectique) : descente jusqu'au liquidus $\theta_L \approx 208$ °C (lecture sur le diagramme simplifié : $271 - 133\times 0{,}20/0{,}42$), rupture de pente (début de précipitation de Bi(s)), descente plus lente, plateau à **138 °C** (réaction eutectique $L \to \mathrm{Bi(s)} + \mathrm{Sn(s)}$), puis descente. Ruptures à **≈ 208 °C** et **138 °C**.
- **M3** ($w_{Sn}=0{,}42$, eutectique) : descente jusqu'à **138 °C**, plateau à 138 °C, puis descente. Une seule rupture à **138 °C**.

```text
θ(°C)          M1              M2                M3
300 |●          ●               ●                 ●
    | ╲         | ╲             | ╲               | ╲
271 |--●========●--            |  ╲             138 |--●========●--
208 |                           ●---╲                |              ╲
138 |                           |    ●==========●--  +--------------→ t
    +--------------→ t          +------------------→ t
```

### Q19
#### Solution
Températures de fusion sous 1 bar : **Bi : 271 °C**, **Sn : 232 °C** (lectures sur le diagramme). Le mélange Bi–Sn convient à la soudure car son **eutectique fond à 138 °C**, très en dessous des deux métaux purs : fusion quasi instantanée à basse température, sans dégrader les pièces. On préconise la composition **eutectique $w_{Sn} = 42\%$** : point de fusion minimal et solidification à température constante.

### Q20
#### Solution
Mélange : $m = 4 + 16 = 20$ g, soit $w_0 = 4/20 = 0{,}20$. À 150 °C, ce titre est dans le domaine II ($L + \mathrm{Bi(s)}$), car $138 < 150 < \theta_L(0{,}20) \approx 208$ °C. La composition du liquide est donnée par le liquidus à 150 °C (diagramme simplifié rectiligne) :

$$w_L(150\ °C) = 42\times\frac{271-150}{271-138} \approx 0{,}38$$

Le solide étant du Bi pur, tout l'étain est dans le liquide : $m_L \times w_L = 4$ g, d'où :

$$m_L = \frac{4}{0{,}38} \approx 10{,}5\ \text{g}$$

$$m_{Bi(s)} = 20 - 10{,}5 \approx 9{,}5\ \text{g}$$

**Bilan à 150 °C** : phase liquide ≈ 10,5 g contenant **4 g de Sn** et **≈ 6,5 g de Bi** ; phase solide Bi(s) ≈ 9,5 g contenant **≈ 9,5 g de Bi** et **0 g de Sn**.

### Q21
#### Solution
L'eutectique Sn–Ag (Sn 96,5 – Ag 3,5) fond à **220 °C** (donnée), l'eutectique Bi–Sn fond à **138 °C**. En soudant d'abord les assemblages à l'étain-argent (fusion à 220 °C), puis la troisième pièce au bismuth-étain (fusion à 138 °C), la seconde opération se fait à une température inférieure à 220 °C : **les premiers points de soudure ne refondent pas** ($138 < 220$ °C).

### Q22
#### Solution
Pour un couple rapide avec $[\mathrm{Ox}] = [\mathrm{Red}] = 1$ mol·L⁻¹, la courbe $I(E)$ est une **sigmoïde centrée sur $E^{\circ}$** (à $I=0$, $E = E^{\circ}$) : branche cathodique ($I<0$) pour $E < E^{\circ}$, branche anodique ($I>0$) pour $E > E^{\circ}$, avec plateaux de diffusion. On obtient deux sigmoïdes centrées respectivement en $E^{\circ}(\mathrm{Sn^{4+}/Sn}) = 0{,}005$ V ≈ 0 V et $E^{\circ}(\mathrm{Ag^+/Ag}) = 0{,}80$ V :

```text
I
 + │              ┌───────  ← Ag+/Ag (E° = +0,80 V)
   │             /
 0 ┼────────────●──────────────────────→ E (V)
   │        ┌───┘   ← Sn4+/Sn (E° = +0,005 V)
   │       /
 − │  ────┘
```

### Q23
#### Solution
La gouttelette d'eau aérée constitue une **pile d'aération différentielle** : le centre, peu alimenté en O₂ dissous, est la zone **anodique** ; la périphérie, bien aérée, est la zone **cathodique**. Le métal qui s'oxyde est **l'étain** ($E^{\circ}(\mathrm{Sn^{4+}/Sn}) = 0{,}005$ V $\ll E^{\circ}(\mathrm{Ag^+/Ag}) = 0{,}80$ V) :

$$\mathrm{Sn \rightarrow Sn^{4+} + 4\,e^-} \quad \text{(au centre, d'où le ternissement)}$$

L'espèce réduite est le **dioxygène dissous**, à la périphérie :

$$\mathrm{O_2 + 2\,H_2O + 4\,e^- \rightarrow 4\,OH^-}$$

**Circuit de bouclage** : courant électronique dans le métal, du centre (anode) vers la périphérie (cathode) ; courant ionique dans la gouttelette, de la périphérie vers le centre (migration des $\mathrm{OH^-}$ et des cations).

### Q24
#### Solution
Sur l'acier, le produit de corrosion (rouille : oxydes/hydroxydes de fer hydratés) est **poreux et non adhérent** : O₂ et l'eau atteignent continuellement le métal, d'où une corrosion profonde (piqûres). Sur la soudure Sn–Ag, le produit d'oxydation de l'étain, $\mathrm{SnO_2}$, est **compact, adhérent et insoluble** : il forme une couche passivante qui isole le métal de la gouttelette. La soudure ne subit donc qu'un ternissement superficiel, sans dégradation profonde.

### Q25
#### Solution
Grandeurs nécessaires (unités SI) :

- géométrie : $R_b$ (m), $d$ (m), $b$ (m), surface de la boule $S = 4\pi R_b^2$ (m²) ;
- masse du point de soudure : $m_1 = \rho_1\,\frac{4}{3}\pi R_b^3$ (kg) ;
- températures : $T_{fusion}$ (K), $T_{ext}$ (K) ;
- échange conducto-convectif : $h$ (W·m⁻²·K⁻¹) ;
- conduction dans les conducteurs : $\lambda_2$ (W·m⁻¹·K⁻¹), section $\pi d^2/4$ (m²) ;
- changement d'état : $L_{fus1}$ (J·kg⁻¹) ;
- durée recherchée : $\Delta t$ (s).

($c_1$, $\gamma_1$ et $\rho_2$ ne servent pas dans ce modèle : $T_{1init} \approx T_{fusion}$, on néglige la chaleur sensible.)

### Q26
#### Solution
Le profil de température étant affine dans chaque conducteur, de pente $(T_1 - T_{ext})/b$, la puissance évacuée par conduction dans les **deux** conducteurs est :

$$P_{cond} = 2\,\lambda_2\,\frac{\pi d^2}{4}\,\frac{T_1 - T_{ext}}{b}$$

La puissance évacuée par échange conducto-convectif est :

$$P_{conv} = h\,S\,(T_1 - T_{ext})$$

Pendant la solidification, $T_1 = T_{fusion}$ (constante), donc la puissance totale évacuée est constante et le bilan thermique s'écrit :

$$m_1\,L_{fus1} = \big(P_{cond} + P_{conv}\big)\,\Delta t$$

avec $m_1 = \rho_1\,\frac{4}{3}\pi R_b^3$, d'où :

$$\boxed{\Delta t = \frac{\rho_1\,\frac{4}{3}\pi R_b^3\,L_{fus1}}{(T_{fusion}-T_{ext})\left(4\pi R_b^2 h + \frac{\pi d^2 \lambda_2}{2b}\right)}}$$

### Q27
#### Solution
Valeurs proposées : $T_{ext} = 20$ °C ; Mat1 = eutectique Sn–Ag, $T_{fusion} = 220$ °C (donnée) ; $R_b = 5\times10^{-3}$ m, $d = 2\times10^{-3}$ m, $b = 0{,}10$ m, $h = 10$ W·m⁻²·K⁻¹, $\rho_1 = 8500$ kg·m⁻³, $L_{fus1} = 60\times10^3$ J·kg⁻¹, $\lambda_2 = 400$ W·m⁻¹·K⁻¹. Alors $\Delta T = 200$ K et :

$$m_1 = 8500\times\frac{4}{3}\pi(5\times10^{-3})^3 \approx 4{,}45\times10^{-3}\ \text{kg}$$

$$P_{conv} = 10\times 4\pi(5\times10^{-3})^2\times 200 \approx 0{,}63\ \text{W}$$

$$P_{cond} = 2\times 400\times\frac{\pi(2\times10^{-3})^2}{4}\times\frac{200}{0{,}10} \approx 5{,}03\ \text{W}$$

$$\Delta t = \frac{m_1 L_{fus1}}{P_{conv}+P_{cond}} = \frac{4{,}45\times10^{-3}\times 60\times10^3}{5{,}66}$$

$$\boxed{\Delta t \approx 47\ \text{s} \ \approx 50\ \text{s}}$$

(Avec l'eutectique Bi–Sn fondant à 138 °C, on trouverait $\Delta t \approx 80$ s : même ordre de grandeur, quelques dizaines de secondes.)

## Partie IV — Capteur optique de position

### Q28
#### Solution
- **Chaîne directe** : le **milieu amplificateur** (milieu optiquement actif, pompé par la source d'énergie) ;
- **Chaîne de retour** : la **cavité résonante** (les deux miroirs).

Condition d'oscillation (Barkhausen) :

$$A(j\omega)\,B(j\omega) = 1$$

Pour assurer le **démarrage**, il faut un gain supérieur aux pertes :

$$|A(j\omega)\,B(j\omega)| > 1$$

### Q29
#### Solution
Par analogie avec les modes propres d'une corde vibrante de longueur $L_0$ fixée à ses deux extrémités :

$$\lambda_n = \frac{2L_0}{n}, \qquad n \geq 1$$

soit des fréquences propres $\nu_n = \dfrac{nc}{2L_0}$. L'écart entre deux modes voisins est :

$$\boxed{\Delta\nu_{L_0} = \frac{c}{2L_0}}$$

Application numérique ($L_0 = 10$ cm $= 0{,}10$ m, $c = 3{,}00\times10^8$ m·s⁻¹) :

$$\Delta\nu_{L_0} = \frac{3{,}00\times10^8}{2\times 0{,}10} = 1{,}5\times10^9\ \text{Hz} = 1{,}5\ \text{GHz}$$

Pour $\lambda = 633$ nm : $\nu = \dfrac{c}{\lambda} = \dfrac{3{,}00\times10^8}{633\times10^{-9}} \approx 4{,}74\times10^{14}$ Hz, d'où :

$$\boxed{\frac{\Delta\nu_{L_0}}{\nu} = \frac{1{,}5\times10^9}{4{,}74\times10^{14}} \approx 3{,}2\times10^{-6}}$$

### Q30
#### Solution
La dilatation thermique augmente la longueur $L_0$ de la cavité, donc diminue les fréquences propres $\nu_n = nc/(2L_0)$ : la fréquence de la lumière émise **diminue** (décalage vers le rouge). Au premier ordre, à section constante, $\mathrm{d}V/V = \mathrm{d}L_0/L_0 = \alpha\,\mathrm{d}\theta$, et comme $\mathrm{d}\nu/\nu = -\mathrm{d}L_0/L_0$ :

$$\boxed{\frac{d\nu}{\nu} = -\alpha\,d\theta}$$

Application numérique ($d\theta = 10$ °C, $\alpha = 9\times10^{-6}$ K⁻¹) :

$$\frac{d\nu}{\nu} = -9\times10^{-6}\times 10 = -9\times10^{-5}$$

**Conclusion** : la fréquence émise diminue d'environ $9\times10^{-5}$ en valeur relative (≈ 90 ppm, vers le rouge).

## Bilan

- **Partie I (actionneur linéaire)** : théorème d'Ampère appliqué à la ligne de champ moyenne ($2eH_{air} + l_{fer}H_{fer} = I$), continuité de la composante normale de $\vec{B}$ ($\vec{\nabla}\cdot\vec{B}=\vec{0}$), d'où $B \approx \mu_0 I/(2e)$ ; superposition de deux multi-pôles en quadrature → onde progressive $B = KI_s\cos(\omega_s t - kx)$, $k=\pi/L$, $v_s = \omega_s L/\pi$ ; force $F_x = 2bLIB_0k\sin((\omega_s-kv)t - kx_0)$, constante au synchronisme $v = v_s$, maximale pour $x_0 = \pm L/2$ (Q1–Q11).
- **Partie II (pilotage)** : onduleur → créneau $\pm U$ (Q12) ; quadrature des deux phases pour choisir le sens de propagation (Q13) ; aux harmoniques 3 et 5, la force vibre à $4f_s$ au synchronisme (Q14) ; commande décalée à trois niveaux, $\alpha = 1/6$ pour annuler l'harmonique 3 (Q15).
- **Partie III (soudure)** : diagramme Bi–Sn à eutectique (138 °C, $w_{Sn}=42\%$, $x_{Sn}\approx 0{,}56$) ; courbes de refroidissement (plateaux à 271, 208, 138 °C) ; règle des moments à 150 °C ($m_L \approx 10{,}5$ g à $w_L \approx 38\%$, $m_{Bi(s)} \approx 9{,}5$ g) ; Sn–Ag fond à 220 °C > 138 °C (protocole) ; corrosion par aération différentielle (Sn oxydé au centre, O₂ réduit en périphérie, passivation par SnO₂) ; bilan thermique : $\Delta t = m_1 L_{fus1}/(P_{cond}+P_{conv}) \approx 47$ s (Q16–Q27).
- **Partie IV (laser)** : oscillateur bouclé, condition $A(j\omega)B(j\omega)=1$ (démarrage $|AB|>1$) ; modes de cavité $\nu_n = nc/(2L_0)$, $\Delta\nu = c/(2L_0) = 1{,}5$ GHz, $\Delta\nu/\nu \approx 3{,}2\times10^{-6}$ à 633 nm ; dilatation : $d\nu/\nu = -\alpha\,d\theta = -9\times10^{-5}$ (Q28–Q30).
- **Limites** : allures graphiques tracées en blocs texte et lectures de diagramme (liquidus en Q18/Q20) déduites du texte ; limites détaillées dans la revue.
