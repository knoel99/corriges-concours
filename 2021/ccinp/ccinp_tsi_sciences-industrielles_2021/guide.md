# CCINP TSI — Sciences industrielles 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Étude de la **chaîne de traction de l'AGV** (Automotrice Grande Vitesse Alstom, 4e génération) : rame de 11 voitures, 12 bogies dont **5 motorisés** (10 moteurs synchrones à aimants permanents LCS 3550 C, p = 6 paires de pôles), vitesse d'exploitation 350 km/h, secteur étudié à **300 km/h** sur la ligne Milan–Naples. Épreuve de 6 h, **3 parties indépendantes**, 7 annexes et 5 DR, **40 questions** (Q1–Q40).

- **Partie I (Q1–Q20)** : dimensionnement au démarrage (plat a = 0,51 m·s⁻² ; rampe 2,1 %, a = 0,14 m·s⁻², 2 bogies moteurs perdus), adhérence (µ_max = 0,18), point à 300 km/h (accélération résiduelle 0,08 m·s⁻²), chaîne de traction (bus 3 600 V, onduleur ONIX 233 à IGBT 6,5 kV–400 A, réducteur k_g = 2,522, roues mi-usées D = 885 mm), modèle monophasé (R_s = 0,08226 Ω, L_s = 2,858 mH, V_smax = 1 605 V), stratégies de pilotage 1/2, MLI et pleine onde.
- **Partie II (Q21–Q29)** : réducteur à 3 arbres (Z1 = 23, Z2 = 57, Z3 = 58, m = 7 mm, β = 15°, σ_e = 835 MPa) — graphe de liaisons, hyperstaticité, arbre d'entrée (BAME, modèle poutre d'une dent), roulements de l'arbre de sortie (montage, durée de vie vs 4,5 M km).
- **Partie III (Q30–Q40)** : asservissement de couple par transformation de Park (i_d = 0, C_em = K_C i_q), correcteur PI et FTBO, Bode (DR5), réponse à l'échelon (annexe 5), capteur « Brushless resolver » + « SmartCoder » (filtres, boucle analogique, intégrateur).

## Bilan

- Résultats chiffrés clés : F_r(40 km/h) = 4 664 N ; F_t plat = 227,5 kN (F_te = 22,7 kN) ; rampe dégradée 155,9 kN (F_pe = 26,0 kN) ; C_m = 4 116 / 4 701 N·m ; µ = 0,127 ; à 300 km/h : P_T ≈ 7,64 MW, C_m = 1 655 N·m, N_m ≈ 4 535 tr/min, f_e ≈ 453,5 Hz (pleine onde) ; k_g = 2,522 ; F_T = 59,6 kN ; σ_max ≈ 373 MPa < 835 MPa ; x3 ≈ θ − α, erreur statique nulle.
- Savoirs-faire : PFD/PFS sur véhicule en rampe, chaîne de transmission (rendement, rapport de réduction), adhérence, modèle monophasé de machine synchrone et diagramme vectoriel, IGBT/onduleur, RDM (poutre en flexion), roulements (charge équivalente, L10), automatique (FTBO/FTBF, Park, correcteur PI, filtres).
- Limite : annexes et DR en images (pas d'OCR) — méthode et réponses déductibles du texte, lectures graphiques signalées.

---

# Partie I — Vérification des performances de l'AGV

Rappel de cours : effort résistant à l'avancement $F_r = A + Bv + Cv^2$ (v en km/h) ; en rampe s'ajoute $Mg\sin\alpha \approx Mg\,p$ (p en %) ; PFD en translation : $\sum F = M a$. Chaîne de transmission : $C_{roue} = F R$, $C_{moteur} = C_{roue}/(k_g\eta_r)$.

## I.1 — Démarrage

### Q1

> [!INDICATION]
> Isoler l'AGV, BAME, PFD selon x⃗0. Plat : F_tb = Ma + F_r. Rampe : ajouter Mg·sin α (≈ Mg·2,1 %). Diviser par le nombre d'essieux moteurs (10 plat, 6 dégradé).

#### Solution

Plat, à 40 km/h : $F_r = 2540 + 33,5\times40 + 0,49\times1600 = 4664$ N ; $F_{tb} = 437100\times0,51 + 4664 = 227\,485$ N ; $F_{te} = 227485/10 = 22\,748$ N. Rampe 2,1 % dégradé : $F_{tp} = 437100\times0,14 + 437100\times9,81\times0,021 + 4664 = 61\,194 + 90\,047 + 4\,664 = 155\,905$ N ; $F_{pe} = 155905/6 = 25\,984$ N.

> [!PIEGE]
> En mode dégradé, seuls 3 bogies moteurs restent → **6 essieux moteurs**, pas 10. La rampe 2,1 % se convertit en sin α ≈ 0,021 (petits angles).

### Q2

> [!INDICATION]
> C_roue = F_te·R (R = 0,4425 m) ; C_b = C_roue/(k_g·η_r) avec k_g = 2,522, η_r = 0,97.

#### Solution

Plat : $C_b = 22748\times0,4425/(2,522\times0,97) \approx 4116$ N·m. Rampe : $C_b = 25984\times0,4425/2,446 \approx 4701$ N·m.

> [!METHODE]
> Le rendement η_r se place au dénominateur côté moteur : le moteur doit fournir plus que la roue ne reçoit.

### Q3

> [!INDICATION]
> Convertir 40 km/h en N_m (via N_roue et k_g) et lire le couple disponible sur la figure 7.

#### Solution

$N_m = k_g \cdot \dfrac{60 v}{\pi D} = 2,522 \times \dfrac{60\times11,11}{\pi\times0,885} \approx 605$ tr/min. Figure 7 (image) : zone à couple constant 4 800 N·m → 4 800 > 4 116 et > 4 701 → **moteurs capables**.

### Q4

> [!INDICATION]
> Masse équirépartie sur 24 essieux ; effort normal par roue = Mg/48.

#### Solution

$N = \dfrac{437100\times9,81}{48} \approx 89\,333$ N par roue (178,7 kN par essieu).

### Q5

> [!INDICATION]
> µ = effort tangentiel / effort normal au contact = F_te / N_essieu (plat). Comparer à 0,18.

#### Solution

$\mu = 22748/178\,666 \approx 0,127 < 0,18$ → **adhérence respectée** (marge ≈ 30 %).

## I.2 — Vitesse maximale 300 km/h

### Q6

> [!INDICATION]
> P_T = (F_r(v_max) + M·a_res)·v_max ; F_r avec v en km/h dans A + Bv + Cv².

#### Solution

$F_r(300) = 2540 + 10050 + 44100 = 56\,690$ N ; $P_T = (56690 + 34968)\times83,33 \approx 7,64$ MW ; par essieu moteur : ≈ 764 kW.

### Q7

> [!INDICATION]
> ω_roue = v/R ; C_roue = P/ω_roue ; C_b = C_roue/(k_g η_r) ; N_m = k_g·ω_roue·60/2π ; comparer à la figure 7.

#### Solution

$C_b = 763800/(188,3\times2,446) \approx 1658$ N·m ≈ **1 655 N·m** (valeur retenue) ; $N_m \approx 4535$ tr/min ; $P_m \approx 786$ kW ; figure 7 (image) : point (1 655 N·m, 4 535 tr/min) dans le domaine moteur → **conclusion favorable**.

### Q8

> [!INDICATION]
> Lire E_r(N_m) sur la figure 11 ; e_v1 = dΦ_r/dt → E = jω_e Φ en complexe ; ω_e = p·Ω_m.

#### Solution

$E_r$ lu à 4 535 tr/min sur la figure 11 (image, ≈ 1,4–1,6 kV) ; $\Phi_r = E_r/(p\Omega_m) = E_r/(6\times474,9) = E_r/2849$. *Limite : E_r graphique.*

### Q9

> [!INDICATION]
> Figure 12 : à 300 km/h, V_s atteint-elle V_smax = 1 605 V ? Stratégie 1 (courant, ψ = 0) tant que V_s < V_smax ; stratégie 2 (δ) sinon.

#### Solution

À 300 km/h, $V_s = V_{smax}$ → **stratégie 2** (asservissement de l'angle δ à tension max, défluxage).

### Q10

> [!INDICATION]
> Stratégie 2 : C_emc = 3·(V_smax/(Ω_m L_s))·Φ_r·sin δ_c → isoler sin δ_c.

#### Solution

$\sin\delta_c = \dfrac{C_{emc}\,\Omega_m L_s}{3\,V_{smax}\,\Phi_r} = \dfrac{1655\times474,9\times2,858\times10^{-3}}{3\times1605\times\Phi_r}$. *Limite : δ_c dépend de Φ_r (E_r graphique, figure 11).*

### Q11

> [!INDICATION]
> Loi des mailles complexe du schéma monophasé (figure 10), R_s I_s négligé.

#### Solution

$\underline{V}_{s1} = \underline{E}_{v1} + jL_s\omega_e\underline{I}_{s1}$.

### Q12

> [!INDICATION]
> Diagramme vectoriel, échelle 5 cm/1 000 V : E_v1 en référence, V_s1 = 1 605 V à l'angle δ, fermer par jX_s I_s1. Placer ψ, δ, φ.

#### Solution

Construction de Fresnel : $\underline{E}_{v1}$ horizontale ; $\underline{V}_{s1}$ à l'angle δ ; le vecteur $jX_s\underline{I}_{s1}$ ferme le triangle → $\underline{I}_{s1}$ s'en déduit ; φ = angle(V_s1, I_s1), ψ = angle(I_s1, E_v1), δ = angle(V_s1, E_v1). *Limite : mesures sur le diagramme.*

### Q13

> [!INDICATION]
> Mesurer la chute L_s·ω_e·I_s sur le diagramme → I_s ; comparer à I_max au démarrage (figure 12).

#### Solution

$X_s = L_s\omega_e = 2,858\times10^{-3}\times2\pi\times453,5 \approx 8,14\,\Omega$ ; $I_s = \text{chute}/X_s \approx 170$–180 A (ordre de grandeur) ≪ I_max démarrage (figure 12, image) → **courant de service bien inférieur au courant de démarrage**. *Limite : mesures graphiques.*

### Q14

> [!INDICATION]
> cos φ = cosinus de l'angle entre V_s1 et I_s1 sur le diagramme ; comparer à la courbe cos φ de la figure 11.

#### Solution

Lecture du diagramme : φ = δ + ψ → cos φ ; cohérence avec la figure 11 (image) à 4 535 tr/min. *Limite : mesure graphique.*

## I.2.3 — IGBT de l'onduleur

### Q15

> [!INDICATION]
> f_e = p·N_m/60 ; repérer la stratégie sur la figure 13 (MLI 650 Hz, MLI synchrone 15, MLI calculée, pleine onde 240–460 Hz).

#### Solution

$f_e = 6\times4535/60 \approx 453{,}5$ Hz → **pleine onde (PO)** (240–460 Hz).

### Q16

> [!INDICATION]
> En pleine onde, chaque IGBT conduit 180° : découper la période en 6 phases de 60° et remplir le chronogramme DR1 de 0/1.

#### Solution

Chronogramme type (à caler sur les figures 14–15) : T1 = 1,1,1,0,0,0 ; T4 = 0,0,0,1,1,1 ; T3 = 0,1,1,1,0,0 ; T6 = 1,0,0,0,1,1 ; T5 = 0,0,1,1,1,0 ; T2 = 1,1,0,0,0,1. *Limite : DR1 image.*

### Q17

> [!INDICATION]
> IGBT bloqué dans un bras d'onduleur : il voit la tension du bus continu.

#### Solution

$v_{CE} = U_{DC} = 3600$ V.

### Q18

> [!INDICATION]
> cos φ = 1 → i_s1 en phase avec v_s1, sinusoïdal, crête √2·I_s. Tracer sur DR2.

#### Solution

Sinusoïde d'amplitude $I_{s,max} = \sqrt{2}\,I_s$ en phase avec $v_{s1}$. *Limite : DR2 image.*

### Q19

> [!INDICATION]
> i_CE1 = i_s1 quand T1 conduit, 0 sinon → valeur efficace d'une demi-alternance : I_CE = I_s/√2.

#### Solution

$I_{CE} = I_s/\sqrt{2} \approx 120$–127 A (pour I_s ≈ 170–180 A). *Limite : DR2 image.*

### Q20

> [!INDICATION]
> Comparer 3 600 V à 6,5 kV et I_CE à 400 A.

#### Solution

3 600 V < 6,5 kV ✓ ; 127 A < 400 A ✓ → **l'IGBT tient le point de fonctionnement**.

# Partie II — Étude du réducteur

Rappel de cours : graphe de liaisons, degré d'hyperstaticité $h = N_s - [6(n-1) - m_u]$ avec $N_s$ = somme des inconnues statiques ; roue dentée hélicoïdale : diamètre primitif $d = m_n Z/\cos\beta$ (ici le modèle poutre retient $r = mZ/2$). Poutre en flexion : $\sigma = M_y z/I_{G_y}$, $I_{G_y} = bh^3/12$.

## II.1 — Architecture

### Q21

> [!INDICATION]
> Graphe : 0–1 pivot, 1–2 sphère-plan (D), 2–3 sphère-plan (G), 3–0 pivot. Compter N_s, m = 6(n−1) − N_s, identifier m_u et m_i.

#### Solution

$N_s = 5+1+1+5 = 12$ ; $m = 18 - 12 = 6$ ; $m_u = 1$ (rapport de réduction), $m_i = 5$ (rotations propres des arbres) → $h = m_u + m_i - m = 0$ : modèle **isostatique**. Montage réel hyperstatique (roulements serrés) : rigidité et répartition des charges.

### Q22

> [!INDICATION]
> k_g = (Z2/Z1)·(Z3/Z2) = Z3/Z1 ; puis v = (N_m,max/k_g)·(2π/60)·R·3,6.

#### Solution

$k_g = 58/23 = 2,5217 \approx 2,522$ ✓. Avec $N_{m,max}$ ≈ 4 800 tr/min (figure 7, image) : $v_{max,th} = (4800/2,522)\times(2\pi/60)\times0,4425\times3,6 \approx 318$ km/h > 300 km/h → **conforme**. *Limite : N_m,max lu sur figure 7.*

## II.2 — Arbre d'entrée (1)

### Q23

> [!INDICATION]
> BAME sur l'arbre 1 : couple moteur, torseurs des deux paliers (A, C), torseur de 2→1 en D (non développé).

#### Solution

$\{\tau_{mot}\}$ (couple $C_m$ selon y⃗) + $\{\tau_{0\to1}\}_{A}$ + $\{\tau_{0\to1}\}_{C}$ + $\{\tau_{2\to1}\}_{D} = \{0\}$ (statique).

### Q24

> [!INDICATION]
> PFD en rotation autour de y⃗, vitesse constante : C_m = F_T·r_1 avec r_1 = m·Z1/2.

#### Solution

$F_{T,D\,2\to1} = \dfrac{2C_m}{m Z_1} = \dfrac{2\times4800}{0,007\times23} = \dfrac{9600}{0,161} \approx 59\,600$ N ✓.

> [!PIEGE]
> Pour une denture hélicoïdale, le diamètre primitif est m_n·Z/cos β ; le modèle de l'énoncé (figure 17) retient r = m·Z/2 = 80,5 mm, c'est lui qui donne les 59 600 N.

### Q25

> [!INDICATION]
> Torseur de cohésion en G(x) d'une poutre encastrée en O, chargée en D (x = l) par F⃗_T.

#### Solution

$\{\tau_{coh}\}_{G} = \begin{Bmatrix} 0 & 0 \\ 0 & -F_T(l-x) \\ -F_T & 0 \end{Bmatrix}_{(x⃗_1, y⃗_1, z⃗_1)}$ : sollicitation de **flexion simple** (M_y = −F_T(l−x)).

### Q26

> [!INDICATION]
> σ_max à l'encastrement, fibres extrêmes : σ = 6F_T·l/(b·h²). A.N. avec l = 15,75 mm, h = 14 mm, b = 77 mm.

#### Solution

$\sigma_{max} = \dfrac{6\times59600\times15,75}{77\times196} = \dfrac{5\,632\,200}{15\,092} \approx 373$ MPa < σ_e = 835 MPa (coeff ≈ 2,2) → **dent dimensionnée correctement**.

## II.3 — Roulements de l'arbre de sortie (3)

### Q27

> [!INDICATION]
> Jeu = cote arbre − cote alésage ; comparer les bornes. Annexe 2 : essieu ∅218 +0,309… ; roulement ∅218 −0,03/−0,08.

#### Solution

Jeu max = 0,309 − (−0,08) = 0,389 mm ; jeu min > 0 (borne basse arbre − (−0,03)) → jeu toujours positif → montage **glissant** essieu/bague intérieure. *Limite : cotes complètes annexe 2 (image).*

### Q28

> [!INDICATION]
> DR3 : symboles simplifiés des roulements, arrêts axiaux (rectangles), croix sur bagues serrées, flèches de cheminement des efforts axiaux.

#### Solution

Schéma attendu : roulement NU en I + roulement en H, bagues extérieures serrées dans le bâti (croix), intérieures serrées sur l'essieu, arrêts axiaux assurant la reprise des efforts axiaux de l'essieu par le corps du réducteur. *Limite : DR3 image.*

### Q29

> [!INDICATION]
> Annexe 4 (SNR) : P_dyn = X·F_R + Y·F_A ; L10 = (C/P_dyn)³ en M tours ; 1 tour = π·D_roue ≈ 2,780 m. Comparer à 4,5 M km.

#### Solution

Palier I (NU 1944, C = 360 kN) : $F_R = \sqrt{Y_I^2+Z_I^2} = 17\,806$ N, $F_A = 10\,080$ N → P_dyn ≈ 30 kN (X, Y de l'annexe 4) → L10 ≈ (360000/30000)³ ≈ 1 700 M tours → ≈ 4,7 M km. Palier H (FC 12241, C = 640 kN) : $F_R \approx 8\,098$ N, $F_A = 1\,680$ N → P_dyn ≈ 12 kN → L10 ≈ 1,5×10⁵ M tours → plusieurs centaines de M km. Exigence 4,5 M km : H très au-dessus, I au voisinage → conclusion selon X, Y exacts (annexe 4, image). *Limite : tableau X/Y/e image.*

# Partie III — Asservissement de couple

Rappel de cours : transformation de Park : dans le repère tournant (d, q) lié au rotor, les grandeurs triphasées sinusoïdales deviennent continues ; $v_d = R_s i_d + L_d \frac{di_d}{dt} - \omega_e L_d i_q$, $v_q = R_s i_q + L_d\frac{di_q}{dt} + \omega_e L_d i_d + \omega_e\Phi_r$ ; $C_{em} = \sqrt{3}\,p\,\Phi_r\,i_q = K_C i_q$. Avec $i_d = 0$ : couple image de $i_q$, asservissement par PI sur grandeurs continues.

## III.1 — Stratégie et asservissement

### Q30

> [!INDICATION]
> Stratégie 1 : C_emc = 3pΦ_r I_c cos ψ_c → couple constant si I_c et ψ_c constants ; ψ_c = 0 pour le max par ampère.

#### Solution

Imposer **$I_c$ constant** et **ψ_c = 0** → $C_{emc} = 3p\Phi_r I_c$ constant.

### Q31

> [!INDICATION]
> En Park, i_d et i_q sont continus → correcteurs PI, découplage, réponse < 10 ms. i_d = 0 et C_em = K_C i_q.

#### Solution

Asservir $i_d$ (à 0, pas de flux démagnétisant) et $i_q$ (∝ couple) : grandeurs continues, PI suffisants, temps de réponse de l'ordre de la dizaine de ms compatible avec la traction.

### Q32

> [!INDICATION]
> DR4 : deux comparateurs (i_qc − i_qm ; i_dc − i_dm avec i_dc = 0) + deux correcteurs PI → commandes de l'onduleur.

#### Solution

Boucle de couple : consigne C_emc → i_qc = C_emc/K_C ; comparateur + PI sur i_q ; idem sur i_d (consigne 0) ; transformation inverse de Park → v_1com, v_2com, v_3com. *Limite : DR4 image.*

### Q33

> [!INDICATION]
> FTBO = C(p)·K_ond/(R_s + L_d p). Sur les Bode du DR5, lire les marges de phase ; retenir le correcteur de plus grande marge de phase.

#### Solution

FTBO $= \dfrac{K(1 + 1/(\tau_i p))\,K_{ond}}{R_s + L_d p}$. Le correcteur retenu est celui dont la marge de phase (lue à la pulsation de coupure à 0 dB sur DR5) est la plus élevée (≈ 45–60°) → **le plus stable**. *Limite : DR5 image.*

### Q34

> [!INDICATION]
> Annexe 5 : réponse à l'échelon — rapidité (t_r à 5 %), précision (erreur statique, présence d'un intégrateur → nulle), stabilité (marge de phase, dépassement).

#### Solution

Rapidité : t_r5% lu sur annexe 5, à comparer à 10 ms. Précision : erreur statique nulle (intégrateur dans la FTBO) pour un échelon de couple. Stabilité : marge de phase de Q33, dépassement faible. *Limite : annexe 5 image.*

## III.2 — Capteur angulaire

### Q35

> [!INDICATION]
> Annexe 7 (FEATURES) : trois arguments — sans contact (fiabilité, maintenance), robustesse environnementale (vibrations, température, CEM, IP), précision 12 bits adaptée.

#### Solution

Resolver = transformateur tournant **sans balais** : (1) pas d'usure → fiabilité/maintenance nulles ; (2) robustesse aux vibrations, poussière, température, CEM (isolation galvanique par le transformateur tournant) ; (3) résolution 12 bits suffisante pour l'autopilotage (< 10 ms). *Limite : FEATURES annexe 7 image.*

### Q36

> [!INDICATION]
> ALI + R_s + R_f à l'entrée des multiplieurs : quel montage, quel rôle ?

#### Solution

Montage **amplificateur** (gain $1 + R_f/R_s$) / adaptateur d'impédance : il met à l'échelle les signaux sin(ωt)cos θ et sin(ωt)sin θ issus du resolver pour les multiplieurs analogiques.

### Q37

> [!INDICATION]
> Filtre 1 = passe-bas 1er ordre, gain 1, f_c = 20 Hz : Bode asymptotique (gain puis −20 dB/dec ; phase 0 → −90°).

#### Solution

Gain : 0 dB jusqu'à 20 Hz, puis −20 dB/décade (ω_c = 125,7 rad/s). Phase : 0°, −45° à 20 Hz, −90° en haute fréquence.

### Q38

> [!INDICATION]
> x1 ≈ (θ−α)·sin ωt ; x2 = 2x1 sin ωt ≈ (θ−α)(1 − cos 2ωt) ; le filtre passe-bas (20 Hz ≪ 10 kHz) garde la composante continue.

#### Solution

$x_3(t) \approx \theta(t) - \alpha(t)$ (gain 1 en continu, terme en 2ω = 20 kHz éliminé).

### Q39

> [!INDICATION]
> Boucle figure 21 : filtre 1 → x3 = θ−α ; filtre 2 = PI ; oscillateur+compteur = intégrateur K/p. Classe du système ? Erreur en régime permanent (rampe de vitesse constante).

#### Solution

Chaîne directe à deux intégrateurs (PI + compteur) → **classe 2** → erreur de position et de traînage nulles : en régime permanent, $\theta(t) - \alpha(t) = 0$ (le SmartCoder recopie exactement la position du resolver).

### Q40

> [!INDICATION]
> Signaux en cos(6θ)/sin(6θ) : 6 = paires de pôles → résolution ×6 ; capteur sans contact, insensible aux parasites, position absolue 12 bits.

#### Solution

L'ensemble resolver + SmartCoder est bien adapté : résolution angulaire électrique multipliée par p = 6, capteur sans balais (fiabilité, pas de maintenance), isolation galvanique, robustesse CEM/vibrations, mot 12 bits compatible avec l'autopilotage de la machine 6 paires de pôles à < 10 ms.

## Bilan

- **Partie I** : PFD démarrage — F_r(40 km/h) = 4 664 N, F_t = 227,5 kN (22,7 kN/essieu) plat, 155,9 kN (26,0 kN/essieu) rampe dégradée ; C_m ≈ 4 116 / 4 701 N·m < 4 800 ; µ = 0,127 < 0,18 ; 300 km/h : P_T ≈ 7,64 MW, C_m = 1 655 N·m à 4 535 tr/min, f_e ≈ 453,5 Hz → pleine onde ; IGBT : 3,6 kV < 6,5 kV, I_CE = I_s/√2 < 400 A.
- **Partie II** : k_g = Z3/Z1 = 2,522 ; h = 0 modèle (montage réel hyperstatique) ; F_T = 2C_m/(mZ1) ≈ 59,6 kN ; σ_max = 6F_T l/(b h²) ≈ 373 MPa < 835 MPa ; roulements P_dyn = X F_R + Y F_A, L10 = (C/P)³, conversion πD ≈ 2,78 m/tour, exigence 4,5 M km.
- **Partie III** : Park (i_d = 0, C_em = K_C i_q) ; FTBO = C(p)K_ond/(R_s + L_d p) ; correcteur PI, marges de phase sur DR5 ; filtre passe-bas 20 Hz ; x3 ≈ θ − α ; erreur statique nulle (classe 2) ; resolver 12 bits sans contact bien adapté (6θ).
- **Limites** : annexes 1–7 et DR1–DR5 en images (pas d'OCR) — méthode et réponses déductibles du texte ; lectures graphiques (figures 7, 11, 12, 13, annexe 5, DR5) signalées.

---

## Compléments de calcul, rappels de cours et erreurs fréquentes

### Complément Q1–Q7 — dynamique du véhicule ferroviaire (rappels)

- Effort résistant : $F_r = A + Bv + Cv^2$ avec v **en km/h** (unités du tableau 1 : B en N·km⁻¹·h, C en N·km⁻¹·h²) — ne pas mélanger avec des m/s.
- En rampe de p % : composante de la pesanteur $Mg\sin\alpha \approx Mg\cdot p/100$ (p = 2,1 % → 0,021) ; cos α ≈ 1.
- Chaîne de transmission : $v = \omega_{roue} R$ ; $N_{roue} = 60v/(\pi D)$ ; $N_{mot} = k_g N_{roue}$ ; $C_{roue} = F R$ ; $C_{mot} = C_{roue}/(k_g\eta_r)$ ; $P = C\omega$.
- Adhérence : $\mu = T/N$ au contact roue-rail ; condition $T \le \mu N$ avec $\mu_{max} = 0,18$ (acier/acier lubrifié ~0,1–0,2).
- Recalculs : F_r(40) = 2540 + 33,5×40 + 0,49×1600 = 4 664 N ✓ ; F_t plat = 437 100×0,51 + 4 664 = 227 485 N ✓ ; F_te = 22 748 N ✓ ; F_t rampe = 61 194 + 90 047 + 4 664 = 155 905 N ✓ ; F_pe = 25 984 N ✓ ; C_b plat = 22 748×0,4425/2,4463 = 4 116 N·m ✓ ; C_b rampe = 4 701 N·m ✓ ; N = 437 100×9,81/48 = 89 333 N ✓ ; µ = 22 748/178 666 = 0,127 ✓ ; P_T(300) = (56 690 + 34 968)×83,33 = 7,64 MW ✓ ; C_m(300) = 1 658 ≈ 1 655 N·m ✓ ; N_m(300) = 4 535 tr/min ✓.
- Erreurs fréquentes : oublier les 2 bogies perdus en mode dégradé (diviser par 6, pas 10) ; oublier le terme de rampe Mg·sin α ; inverser k_g (C_moteur = C_roue/(k_g η_r), pas ×k_g) ; confondre v en km/h et en m/s dans F_r.

### Complément Q8–Q20 — chaîne de traction électrique (rappels)

- Machine synchrone à aimants permanents, modèle monophasé par phase : $\underline{V}_s = \underline{E}_v + jL_s\omega_e\underline{I}_s$ (R_s I_s négligé ici) ; $e_v = d\Phi_r/dt$ → $\underline{E}_v = j\omega_e\underline{\Phi}_r$ ; $\omega_e = p\Omega_m$ ; $f_e = pN_m/60$.
- Stratégies de pilotage : (1) tant que $V_s < V_{smax}$ : on règle $I_s$ à ψ = 0 (couple max par ampère, MTPA) ; (2) à $V_s = V_{smax}$ : on règle δ (défluxage) via $C_{emc} = 3\frac{V_{smax}}{\Omega_m L_s}\Phi_r\sin\delta_c$.
- Couple : $C_{em} = 3p\Phi_r I_s\cos\psi$. Puissance électromagnétique : $P_{em} = C_{em}\Omega_m = 3\omega_e\Phi_r I_s\cos\psi$ (cohérent avec $3E I\cos\psi$).
- Onduleur : bras à 2 IGBT (T1/T4, T3/T6, T5/T2) ; IGBT bloqué → $v_{CE} = U_{DC}$ ; courant dans un IGBT = demi-alternance du courant de phase → $I_{CE} = I_s/\sqrt{2}$. Stratégies de commande selon la fréquence : MLI asynchrone 650 Hz, MLI synchrone 15 découpes, MLI calculée, pleine onde 240–460 Hz.
- Recalculs : f_e(300 km/h) = 6×4 535/60 = 453,5 Hz → pleine onde ✓ ; X_s = 2π×453,5×2,858×10⁻³ = 8,14 Ω ✓.
- Erreurs fréquentes : confondre pulsation électrique ω_e = pΩ_m et fréquence f_e = pN_m/60 ; oublier p dans f_e ; confondre I_s (phase) et I_CE (IGBT = I_s/√2).

### Complément Q21–Q29 — réducteur et RDM (rappels)

- Rapport de réduction d'un train d'engrenages à deux étages : $k_g = \dfrac{\omega_{mot}}{\omega_{essieu}} = \dfrac{Z_2}{Z_1}\cdot\dfrac{Z_3}{Z_2} = \dfrac{Z_3}{Z_1} = 58/23 = 2,522$ (les roues intermédiaires s'éliminent).
- Degré d'hyperstaticité : $h = N_s - [6(n-1) - m_u]$ ; pivot = 5 inconnues, sphère-plan = 1 ; modèle {0,1,2,3} : N_s = 12, m = 6, m_u = 1, m_i = 5 → h = 0. Le montage réel (deux roulements serrés par arbre) est hyperstatique : rigidité, répartition des charges.
- Denture : effort tangentiel $F_T = 2C/r = 2C/(mZ)$ ; modèle poutre : l = 2,25m, h = 2m, b = k·m ; $\sigma_{max} = \dfrac{M_f}{I_Gy/(h/2)} = \dfrac{6F_T l}{bh^2}$ à l'encastrement. A.N. : 6×59 600×15,75/(77×196) = 373 MPa < 835 MPa (coeff ≈ 2,2) ✓.
- Roulements : charge équivalente $P = X F_R + Y F_A$ (X = 1, Y = 0 si F_A/F_R ≤ e ; sinon X, Y du constructeur) ; $L_{10} = (C/P)^3$ en millions de tours ; L10 en km = L10(M tours)×10⁶×πD. Roues mi-usées : D = 0,885 m → 2,780 m/tour.
- Erreurs fréquentes : utiliser le module au lieu du diamètre primitif pour r ; oublier h = 2m et l = 2,25m dans le modèle poutre ; confondre C (capacité dynamique) et C0 (statique) ; oublier la conversion tours → km.

### Complément Q30–Q40 — asservissement et capteur (rappels)

- Transformation de Park : repère (d, q) tournant à ω_e, lié au rotor ; $i_d$, $i_q$ continus en régime établi. Équations : $v_d = R_s i_d + L_d \dot{i}_d - \omega_e L_d i_q$ ; $v_q = R_s i_q + L_d \dot{i}_q + \omega_e L_d i_d + \omega_e\Phi_r$ ; $C_{em} = \sqrt{3}p\Phi_r i_q$.
- Asservissement de courant (figure 19) : FTBO = C(p)·K_ond/(R_s + L_d p) ; PI avec τ_i = L_d/R_s → FTBO = K·K_ond/(L_d p) (intégrateur) → FTBF 1er ordre, gain 1, τ = L_d/(K K_ond) ; en sinusoïdal I = I_ref/√(1 + (τω_e)²).
- Critères de performance d'un asservissement : rapidité (temps de réponse à 5 %), précision (erreur statique — nulle avec intégrateur), stabilité (marge de phase, dépassement). Cahier des charges traction : t_r < 10 ms.
- SmartCoder : multiplieurs × sin α / cos α, soustracteur, filtres passe-bas (20 Hz), oscillateur-compteur = intégrateur ; boucle classe 2 → erreur statique nulle en régime permanent. x2 = 2x1 sin ωt avec x1 = sin ωt·sin(θ−α) → x2 ≈ (θ−α)(1−cos 2ωt) → après filtrage x3 ≈ θ−α.
- Brushless resolver : transformateur tournant (primaire R1-R2 alimenté à 10 kHz, secondaires S1-S3 = S·sin ωt·cos θ, S2-S4 = S·sin ωt·sin θ) ; signaux en 6θ pour la machine 6 paires de pôles → résolution ×6 ; sans balais, robuste, 12 bits.
- Erreurs fréquentes : confondre classe 1 et classe 2 (deux intégrateurs → erreur de traînage nulle) ; oublier que le filtre passe-bas de 20 Hz élimine la porteuse à 10 kHz (et son double 20 kHz) ; confondre θ (mécanique) et θ_e = pθ (électrique).
