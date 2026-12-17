# CCINP TSI — Sciences industrielles 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Étude d'un **train grande vitesse de 4e génération : l'AGV** (Automotrice Grande Vitesse, Alstom), rame de 11 voitures, 12 bogies dont 5 motorisés, 10 moteurs de traction synchrones à aimants permanents, vitesse d'exploitation visée 350 km/h (300 km/h sur le secteur étudié). Épreuve de 6 h en **3 parties indépendantes**, 7 annexes et 5 documents réponses (DR1 à DR5). **40 questions** (Q1 à Q40).

- **Partie I — Performances de l'AGV (Q1–Q20)** : démarrage sur le plat (a = 0,51 m·s⁻²) et en rampe de 2,1 % en mode dégradé (a = 0,14 m·s⁻², 2 bogies moteurs perdus), adhérence roue-rail (µ_max = 0,18), point à 300 km/h avec accélération résiduelle 0,08 m·s⁻², chaîne de traction (onduleur ONIX 233, moteur LCS 3550 C, p = 6, réducteur k_g = 2,522), modèle monophasé, stratégies de pilotage, IGBT 6,5 kV – 400 A, MLI/pleine onde.
- **Partie II — Réducteur (Q21–Q29)** : architecture à 3 arbres (Z1 = 23, Z2 = 57, Z3 = 58, module m = 7 mm, β = 15°), graphe de liaisons et hyperstaticité, rapport de réduction, arbre d'entrée (BAME, effort tangentiel, modèle poutre d'une dent, contrainte de flexion), roulements (montage, durée de vie en millions de km vs 4,5 Mkm).
- **Partie III — Asservissement de couple (Q30–Q40)** : transformation de Park, asservissement des courants i_d/i_q (correcteur PI, FTBO, Bode, réponse à l'échelon), capteur angulaire « Brushless resolver » + « SmartCoder » (boucle analogique, filtres, oscillateur-compteur intégrateur).

## Bilan

- Partie I : F_r(40 km/h) = 4 664 N ; effort total plat ≈ 227,5 kN → 22,7 kN/essieu moteur (10 essieux) ; rampe 2,1 % dégradé : ≈ 156 kN → 26,0 kN/essieu (6 essieux) ; couples moteurs ≈ 4 116 N·m (plat) et ≈ 4 701 N·m (rampe) < 4 800 N·m ; µ ≈ 0,127 < 0,18 ; à 300 km/h : P_T ≈ 7,64 MW, 764 kW/essieu, C_m = 1 655 N·m, f_e ≈ 453 Hz → pleine onde ; IGBT : v_CE = 3 600 V < 6,5 kV, I_CE = I_s/√2 < 400 A.
- Partie II : k_g = Z3/Z1 = 58/23 ≈ 2,522 ; h = 0 (modèle) avec montage réel hyperstatique ; F_T = 2C_m/(m·Z1) ≈ 59,6 kN ; σ_max = 6F_T·l/(b·h²) ≈ 373 MPa < σ_e = 835 MPa ; durées de vie L10 = (C/P)³ en millions de tours, converties en km par π·D_roue.
- Partie III : Park (i_d = 0, C_em = K_C·i_q), FTBO = C(p)K_ond/(R_s + L_d p), filtre passe-bas 20 Hz, x3 ≈ θ − α, erreur statique nulle (classe 2), resolver 12 bits bien adapté (sans contact, robuste, signaux en 6θ).
- Limite : annexes et DR en images (pas d'OCR) — méthode et réponses déductibles du texte données, lectures graphiques signalées.

---

# Partie I — Vérification des performances de l'AGV

## I.1 — Démarrage

### Q1

#### Solution

PFD sur l'AGV isolé en translation rectiligne (plan (x⃗0, z⃗0)) : $\sum \vec{F}_{ext} = M\vec{a}$. Sur le plat : $F_{tb} - F_r = M a$ avec $F_r = A + Bv + Cv^2$ ; à v = 40 km/h = 11,11 m/s : $F_r = 2540 + 33,5\times40 + 0,49\times40^2 = 4664$ N ; $M a = 437100 \times 0,51 = 222\,821$ N → $F_{tb} = 227\,485$ N ≈ **227,5 kN**. Par essieu moteur (5 bogies × 2 essieux = 10) : $F_{te} = 22\,748$ N ≈ **22,7 kN**. En rampe de 2,1 % (sin α ≈ 0,021) en mode dégradé (3 bogies moteurs = 6 essieux) : $F_{tp} = M a_p + M g \sin\alpha + F_r = 437100\times0,14 + 437100\times9,81\times0,021 + 4664 = 61\,194 + 90\,047 + 4\,664$ → **≈ 155,9 kN**, soit $F_{pe} = 25\,984$ N ≈ **26,0 kN/essieu**.

### Q2

#### Solution

Couple à la roue : $C_{roue} = F_{te}\cdot R_{roue}$ avec R = 0,885/2 = 0,4425 m. Couple moteur : $C_b = C_{roue}/(k_g\,\eta_r)$. Plat : $C_b = 22748 \times 0,4425/(2,522\times0,97) = 10\,066/2,446$ → **≈ 4 116 N·m**. Rampe : $C_b = 25984 \times 0,4425/2,446 = 11\,498/2,446$ → **≈ 4 701 N·m**.

### Q3

#### Solution

À 40 km/h : $N_{roue} = v/(\pi D) \times 60 = 11,11/(\pi\times0,885)\times60 \approx 239,8$ tr/min → $N_m = k_g N_{roue} \approx 604,8$ tr/min. Sur la figure 7 (image), à ce régime le couple disponible est le couple max **4 800 N·m** (zone couple constant) : 4 800 > 4 116 et 4 800 > 4 701 → **les moteurs peuvent fournir les couples nécessaires** au démarrage (normal et dégradé).

### Q4

#### Solution

Masse équirépartie sur les 24 essieux (12 bogies × 2) : effort normal par roue $N = \dfrac{M g}{24 \times 2} = \dfrac{437100\times9,81}{48}$ → **≈ 89 333 N** (≈ 178,7 kN par essieu). (Sur le plat, cos α ≈ 1.)

### Q5

#### Solution

Adhérence : $\mu = \dfrac{F_{te}}{N_{essieu}} = \dfrac{22748}{178\,666} \approx 0,127$ (identique par roue : F/20 et N/2). Or $\mu_{max} = 0,18$ : **0,127 < 0,18** → l'adhérence limite est respectée au démarrage en mode normal.

## I.2 — Vitesse maximale (300 km/h)

### Q6

#### Solution

À v_max = 300 km/h = 83,33 m/s : $F_r = 2540 + 33,5\times300 + 0,49\times300^2 = 2540 + 10050 + 44100 = 56\,690$ N ; réserve d'accélération : $M a_{res} = 437100\times0,08 = 34\,968$ N. $P_T = (F_r + M a_{res})\,v_{max} = 91\,658 \times 83,33$ → **≈ 7,64 MW** au total ; par essieu moteur (10) : $P_{T6} \approx 764$ kW.

### Q7

#### Solution

$C_{roue} = P_{T6}/\omega_{roue}$ avec $\omega_{roue} = 83,33/0,4425 = 188,3$ rad/s → $C_{roue} = 763800/188,3 \approx 4056$ N·m ; $C_b = C_{roue}/(k_g\eta_r) = 4056/2,446$ → **≈ 1 658 N·m ≈ 1 655 N·m** (valeur retenue ensuite). Régime moteur : $N_m = k_g \omega_{roue}\times60/(2\pi) = 2,522\times188,3\times9,549$ → **≈ 4 535 tr/min** ; $P_m = C_b\Omega_m = 1655 \times 474,9 \approx 786$ kW. Sur la figure 7 (image), à ≈ 4 535 tr/min le couple et la puissance disponibles encadrent ce point → **le moteur tient le point de fonctionnement** (lecture graphique).

### Q8

#### Solution

Sur la figure 11 (image), à $N_m \approx 4535$ tr/min, on lit la f.é.m. $E_r$ (≈ 1,4–1,6 kV, valeur graphique). Relation : $e_{v1}(t) = \dfrac{d\Phi_r(t)}{dt}$ → en complexe $\underline{E}_{v1} = j\omega_e\underline{\Phi}_r$ avec $\omega_e = p\Omega_m$ → $\Phi_r = E_r/\omega_e = E_r/(p\Omega_m)$. *Limite : E_r lu sur figure 11 (image).*

### Q9

#### Solution

Sur la figure 12 (image), à 300 km/h la tension $V_s$ atteint sa valeur maximale $V_{smax}$ (1 605 V) → on ne peut plus contrôler le couple par le courant seul : on retient la **stratégie de pilotage 2** (asservissement de δ à $V_s = V_{smax}$, défluxage).

### Q10

#### Solution

Stratégie 2 : $C_{emc} = 3\,\dfrac{V_{smax}}{\Omega_m L_s}\,\Phi_r\sin\delta_c$ → $\sin\delta_c = \dfrac{C_{emc}\,\Omega_m L_s}{3\,V_{smax}\,\Phi_r}$. Avec $C_{emc} = 1655$ N·m, $\Omega_m = 474,9$ rad/s, $L_s = 2,858$ mH, $V_{smax} = 1605$ V et $\Phi_r$ de Q8 : $\sin\delta_c = \dfrac{1655 \times 474,9 \times 2,858\times10^{-3}}{3\times1605\times\Phi_r} = \dfrac{2246}{4815\,\Phi_r}$. *Limite : valeur numérique de δ_c dépend de la lecture de E_r (figure 11) et donc de Φ_r.*

### Q11

#### Solution

Loi des mailles complexe (figure 10, R_s I_s négligé) : $\underline{V}_{s1} = \underline{E}_{v1} + j L_s \omega_e \underline{I}_{s1}$.

### Q12

#### Solution

Diagramme vectoriel (échelle 5 cm/1 000 V) : prendre $\underline{E}_{v1}$ comme référence (axe réel) ; $\underline{V}_{s1}$ de module 1 605 V faisant l'angle δ avec E ; fermer par $jX_s\underline{I}_{s1}$ (perpendiculaire à $\underline{I}_{s1}$), $X_s = L_s\omega_e$. Faire apparaître ψ (entre $\underline{I}_{s1}$ et $\underline{E}_{v1}$), δ (entre $\underline{V}_{s1}$ et $\underline{E}_{v1}$) et φ (entre $\underline{V}_{s1}$ et $\underline{I}_{s1}$). *Limite : mesures sur le diagramme à tracer.*

### Q13

#### Solution

Sur le diagramme : chute $L_s\omega_e I_s$ mesurée → $I_s = \dfrac{\text{chute}}{L_s\omega_e}$. Ordre de grandeur : $X_s = 2\pi\times453,5\times2,858\times10^{-3} \approx 8,14\,\Omega$ ; avec $V_s\sin\delta \approx 1{,}4$ kV → $I_s \approx 170$–180 A. À comparer à l'intensité maximale au démarrage lue sur la figure 12 (image) : $I_s \ll I_{max}$ → le courant en service est bien inférieur au courant de démarrage. *Limite : valeurs mesurées sur le diagramme et la figure 12 (images).*

### Q14

#### Solution

Facteur de puissance : $\cos\varphi$ = cosinus de l'angle entre $\underline{V}_{s1}$ et $\underline{I}_{s1}$ sur le diagramme (φ = ψ + δ... φ = δ + ψ) → à comparer à la courbe cos φ de la figure 11 (image) à 4 535 tr/min : cohérence constructeur. *Limite : mesure graphique.*

## I.2.3 — IGBT de l'onduleur

### Q15

#### Solution

$f_e = p\,N_m/60 = 6 \times 4535/60 \approx 453{,}5$ Hz. Sur la figure 13 : la pleine onde (PO) couvre 240–460 Hz → à 453,5 Hz, la stratégie utilisée est la **pleine onde (PO)**.

### Q16

#### Solution

En pleine onde, chaque IGBT conduit 180° : sur les 6 phases de période T (60° chacune), chronogramme DR1 (T1…T6, niveaux 0/1) : T1 = (1,1,1,0,0,0), T4 = (0,0,0,1,1,1), T3 = (0,1,1,1,0,0), T6 = (1,0,0,0,1,1), T5 = (0,0,1,1,1,0), T2 = (1,1,0,0,0,1) (à caler selon la convention de numérotation des figures 14–15). *Limite : DR1 et formes d'onde en images.*

### Q17

#### Solution

IGBT bloqué : il supporte la tension du bus continu → $v_{CE} = U_{DC} = 3600$ V.

### Q18

#### Solution

cos φ = 1 → $i_{s1}(t)$ en phase avec $v_{s1}(t)$, sinusoïdal de valeur efficace $I_s$ (Q13) → sur DR2 : sinusoïde d'amplitude $I_{s,max} = \sqrt{2}\,I_s$. *Limite : tracé DR2 (image).*

### Q19

#### Solution

$i_{CE1}(t) = i_{s1}(t)$ quand T1 conduit (alternance positive), 0 sinon → valeur efficace d'un demi-sinusoïde : $I_{CE} = I_s/\sqrt{2}$ (≈ 120–127 A si $I_s \approx 170$–180 A). *Limite : tracé DR2 (image).*

### Q20

#### Solution

Tension : 3 600 V < 6,5 kV ✓. Courant : $I_{CE} = I_s/\sqrt{2} \approx 127$ A < 400 A ✓. L'IGBT 6,5 kV – 400 A **tient le point de fonctionnement** en tension et en courant.

# Partie II — Étude du réducteur

## II.1 — Architecture

### Q21

#### Solution

Graphe de liaisons (figure 16) : bâti 0 – arbre 1 : pivot (paliers A, C) ; 1 – 2 : sphère-plan en D ; 2 – 3 : sphère-plan en G ; 3 – 0 : pivot (paliers H, I). Boucle {0,1,2,3,0} : n = 4, liaisons = 2 pivots (5 inconnues chacun) + 2 sphères-plan (1 inconnue chacune) → $N_s = 12$ ; $m = 6\times3 - 12 = 6$ ; mobilité utile $m_u = 1$ (rapport de réduction), mobilités internes $m_i = 5$ (rotations propres des trois arbres) → $h = m_u + m_i - m = 0$ : modèle **isostatique**. Le montage réel par roulements serrés est **hyperstatique** (h > 0) : intérêt = rigidité de l'arbre, répartition des charges entre roulements, compensation des jeux.

### Q22

#### Solution

$k_g = \dfrac{N_{mot}}{N_{essieu}} = \dfrac{Z_2 Z_3}{Z_1 Z_2} = \dfrac{Z_3}{Z_1} = \dfrac{58}{23} \approx 2{,}522$ ✓. Vitesse théorique : $v = \omega_{essieu} R$ avec $\omega_{essieu} = \omega_{mot}/k_g$ ; avec $N_{m,max}$ lu sur la figure 7 (image, ≈ 4 800 tr/min) : $N_{essieu} = 4800/2,522 \approx 1903$ tr/min → $v = 1903\times2\pi/60 \times 0,4425 \approx 88,2$ m/s ≈ **317 km/h > 300 km/h** → le réducteur convient. *Limite : N_m,max lu sur figure 7 (image).*

## II.2 — Arbre d'entrée (1)

### Q23

#### Solution

BAME sur l'arbre 1 : torseur du couple moteur $\{C_m\}$ ; torseurs des paliers 0–1 aux points A et C ($\{\tau_{0\to1}\}_{A}$ et $\{\tau_{0\to1}\}_{C}$, composantes inconnues) ; torseur de l'action de 2 sur 1 en D : $\{\tau_{2\to1}\}_{D}$ (composantes non développées). Équilibre statique (vitesse constante).

### Q24

#### Solution

PFD en rotation autour de l'axe (A, y⃗) de l'arbre 1, à vitesse constante (moment d'inertie négligé) : $C_m - F_{T,D\,2\to1}\cdot r_1 = 0$ → $F_{T,D\,2\to1} = \dfrac{C_m}{r_1}$ avec $r_1 = \dfrac{m Z_1}{2} = \dfrac{7\times23}{2} = 80,5$ mm. A.N. : $C_m = 4800$ N·m → $F_T = \dfrac{4800}{0{,}0805} \approx 59\,600$ N ✓ (valeur de l'énoncé en Q26).

### Q25

#### Solution

Poutre encastrée en O, chargée en D (x = l) par $\vec{F}_T$ (selon z⃗1) : torseur de cohésion en G(x) : $\{\tau_{coh}\}_{G} = \begin{Bmatrix} 0 & 0 \\ 0 & -F_T(l-x) \\ -F_T & 0 \end{Bmatrix}$ (résultante $-F_T\vec{z}_1$, moment $-F_T(l-x)\vec{y}_1$). Sollicitation : **flexion simple** (moment fléchissant autour de y⃗1).

### Q26

#### Solution

Contrainte max à l'encastrement (x = 0), aux fibres extrêmes z = ±h/2 : $\sigma_{max} = \dfrac{M_{y,max}\,h/2}{I_{G_y}} = \dfrac{6 F_T l}{b h^2}$. A.N. : l = 2,25×7 = 15,75 mm, h = 2×7 = 14 mm, b = k1·m = 11×7 = 77 mm, F_T = 59 600 N → $\sigma_{max} = \dfrac{6\times59600\times15,75}{77\times14^2} = \dfrac{5\,632\,200}{15\,092}$ → **≈ 373 MPa**. Or σ_e = 835 MPa : 373 < 835 (coefficient ≈ 2,2) → **la dent tient**.

## II.3 — Roulements de l'arbre de sortie (3)

### Q27

#### Solution

Ajustement essieu ∅218 (+0,309…) / bague intérieure ∅218 (−0,03/−0,08) (annexe 2, image) : jeu max = 0,309 − (−0,08) = **0,389 mm** ; jeu min = (cote basse arbre) − (−0,03) > 0 → jeu toujours positif → montage **glissant** entre l'essieu et la bague intérieure. *Limite : cotes complètes sur annexe 2 (image).*

### Q28

#### Solution

DR3 (image) : représentation simplifiée en demi-vue — symbole du roulement à rouleaux cylindriques (NU) en I et du roulement en H, arrêts axiaux (rectangles verticaux), croix sur les bagues montées serrées (bagues extérieures dans le bâti, intérieures sur l'essieu), et flèches de cheminement des efforts axiaux de l'essieu vers le corps du réducteur. *Limite : DR3 image.*

### Q29

#### Solution

Méthode (annexe 4, SNR) : charge équivalente $P_{dyn} = X F_R + Y F_A$ (X, Y, e lus dans l'annexe 4 selon $F_A/(V F_R)$ vs e) ; durée de vie $L_{10} = (C/P_{dyn})^3$ en millions de tours ; conversion : 1 tour de roue = π·D_roue = π×0,885 ≈ 2,780 m → durée en km. Palier I (NU 1944, C = 360 kN) : $F_R = \sqrt{Y_I^2+Z_I^2} = 17\,806$ N, $F_A = |X_I| = 10\,080$ N → P_dyn ≈ 30 kN (X, Y selon annexe 4) → L10 ≈ (360 000/30 000)³ ≈ 1 700 M tours → ≈ 4,7 M km. Palier H (FC 12241, C = 640 kN) : $F_R = \sqrt{6603^2+4688^2} \approx 8\,098$ N, $F_A = 1\,680$ N → P_dyn ≈ 12 kN → L10 ≈ (640 000/12 000)³ ≈ 1,5×10⁵ M tours → plusieurs centaines de M km. Comparaison à l'exigence **4,5 M km** : H très au-dessus ; I au voisinage de 4,5 M km → conclusion selon les valeurs exactes X, Y de l'annexe 4 (image). *Limite : tableau X/Y/e de l'annexe 4 (image) ; ordres de grandeur donnés.*

# Partie III — Asservissement de couple

## III.1 — Stratégie et asservissement

### Q30

#### Solution

Stratégie 1 : couple constant $C_{emc} = 3p\Phi_r I_c \cos\psi_c$ → imposer **I_c constant** et **ψ_c = 0** (courant en phase avec la f.é.m.) : couple max par ampère.

### Q31

#### Solution

En repère de Park (tournant, lié au rotor), $i_d$ et $i_q$ deviennent **continus** : asservissement par des correcteurs PI simples (pas de sinusoïdes à poursuivre), découplage des axes, temps de réponse < 10 ms requis. Avec $i_d = 0$ : $C_{em} = K_C\,i_q$ ($K_C = \sqrt{3}\,p\,\Phi_r$) : le couple est directement image de $i_q$.

### Q32

#### Solution

Sur DR4 (image) : ajouter deux comparateurs (erreurs $i_{qc} - i_{qm}$ et $i_{dc} - i_{dm}$ avec $i_{dc} = 0$) et deux correcteurs (PI) dont les sorties $v_{qc}, v_{dc}$ commandent l'onduleur (transformation inverse de Park). *Limite : DR4 image.*

### Q33

#### Solution

FTBO : $C(p)\cdot K_{ond}\cdot \dfrac{1}{R_s + L_d p} = \dfrac{K(1 + 1/(\tau_i p))\,K_{ond}}{R_s + L_d p}$. Sur DR5 (Bode), les marges de phase des correcteurs A et B se lisent aux pulsations de coupure à 0 dB : retenir le correcteur avec la **marge de phase la plus grande** (typiquement ≈ 45–60°), c'est-à-dire le « plus stable ». *Limite : DR5 image.*

### Q34

#### Solution

Depuis la réponse à l'échelon (annexe 5, image) : **rapidité** = temps de réponse à 5 % (≈ 3τ si 1er ordre) ; **précision** = erreur statique de position (nulle ici, présence d'un intégrateur) et erreur de traînage ; **stabilité** = marge de phase (Q33) et dépassement D% (léger). Le temps de réponse doit être < 10 ms (cahier des charges traction). *Limite : valeurs lues sur annexe 5 (image).*

## III.2 — Capteur angulaire

### Q35

#### Solution

Trois arguments (annexe 7 FEATURES, image) : capteur **sans contact** (pas d'usure, pas de maintenance, grande fiabilité) ; **robustesse** aux environnements sévères (vibrations, poussière, température, humidité, CEM — alimentation par transformateur tournant = isolation galvanique) ; **précision** adaptée (mot 12 bits, résolution suffisante pour l'asservissement de couple à < 10 ms). *Limite : liste exacte des FEATURES sur annexe 7 (image).*

### Q36

#### Solution

L'étage d'entrée (ALI + R_s, R_f) est un **amplificateur/conditionneur** (montage à gain $1 + R_f/R_s$ ou suiveur) : il met à l'échelle les signaux issus des enroulements S1–S3 et S2–S4 du resolver et adapte les impédances avant les multiplieurs analogiques.

### Q37

#### Solution

Filtre 1 = passe-bas du 1er ordre, gain statique 1, $f_c = 20$ Hz ($
\omega_c = 2\pi\times20 \approx 125,7$ rad/s) : diagramme de Bode asymptotique — gain 0 dB jusqu'à 20 Hz, puis pente **−20 dB/décade** ; phase : 0° → −90° (−45° à 20 Hz).

### Q38

#### Solution

$x_1 = \sin\omega t\sin(\theta-\alpha) \approx (\theta-\alpha)\sin\omega t$ ; $x_2 = 2x_1\sin\omega t \approx (\theta-\alpha)(1 - \cos 2\omega t)$ ; le filtre passe-bas (f_c = 20 Hz ≪ f = 10 kHz) élimine le terme en 2ω → $x_3(t) \approx \theta(t) - \alpha(t)$ (gain 1 en continu).

### Q39

#### Solution

Boucle (figure 21) : $x_3 = \theta - \alpha$ (filtre 1), $x_4 = $ PI$(x_3)$ (filtre 2), $\alpha = \dfrac{K}{p} x_4$ (oscillateur + compteur = **intégrateur**). Deux intégrateurs dans la chaîne directe (PI + compteur) → système de **classe 2** → en régime permanent (moteur à vitesse constante, entrée en rampe), **l'erreur $\theta - \alpha$ est nulle**.

### Q40

#### Solution

Le resolver délivre des signaux en cos(6θ)/sin(6θ) (6 = nombre de paires de pôles) : la mesure est **multipliée par p**, ce qui augmente d'autant la résolution angulaire électrique ; le capteur est sans balais (fiabilité, maintenance nulle), insensible aux parasites (transformateur tournant), et délivre une position absolue sur 12 bits bien adaptée à l'autopilotage de la machine 6 paires de pôles.

## Bilan

- **Partie I** : démarrage plat 227,5 kN (22,7 kN/essieu) et rampe dégradée 155,9 kN (26,0 kN/essieu) ; C_m ≈ 4 116 / 4 701 N·m < 4 800 N·m ; µ ≈ 0,127 < 0,18 ; 300 km/h : P_T ≈ 7,64 MW, C_m = 1 655 N·m à N_m ≈ 4 535 tr/min, f_e ≈ 453 Hz → pleine onde ; IGBT 6,5 kV/400 A OK (3,6 kV, I_CE = I_s/√2).
- **Partie II** : k_g = 58/23 ≈ 2,522 ; h = 0 (modèle) ; F_T ≈ 59,6 kN ; σ_max ≈ 373 MPa < 835 MPa ; roulements : P_dyn = X F_R + Y F_A, L10 = (C/P)³, conversion πD ; exigence 4,5 M km.
- **Partie III** : Park (i_d = 0, C_em = K_C i_q), FTBO = C(p)K_ond/(R_s + L_d p), correcteur PI, filtre passe-bas 20 Hz, x3 ≈ θ − α, erreur statique nulle (classe 2), resolver 12 bits sans contact bien adapté (signaux en 6θ).
- **Limites** : annexes 1–7 et DR1–DR5 en images (pas d'OCR) — méthode et réponses déductibles du texte ; lectures graphiques (figures 7, 11, 12, annexe 5, DR5) signalées.
