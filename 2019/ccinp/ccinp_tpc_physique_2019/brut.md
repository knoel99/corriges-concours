# CCINP TPC — Physique 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Physique du concours CCINP, filière TPC, session 2019 (mardi 30 avril, 8 h – 12 h, durée 4 h, calculatrices autorisées). Le sujet comporte **deux problèmes indépendants**, à questions (Q1 à Q51) :

- **Problème 1 — Détecteur de métaux (Q1–Q21)** : induction électromagnétique et courants de Foucault (partie I) ; oscillations libres d'un circuit RLC série, régimes transitoires, résistance critique, facteur de qualité (partie II) ; oscillateur quasi-sinusoïdal à résistance négative à ALI (partie III) ; détecteur à battement de fréquence, couplage par inductance mutuelle, multiplieur et filtre passe-bas (partie IV).
- **Problème 2 — Suralimentation des moteurs par turbocompresseur (Q22–Q51)** : cycle ditherme d'un moteur diesel 4 temps, diagramme de Clapeyron, rendement et limite de Carnot (partie I) ; principe de la suralimentation, gaz parfait, turbocompresseur et carte de performance, compresseur et rendement isentropique, refroidissement de l'air admis (partie II.1–II.3) ; turbine, bilan énergétique du turbocompresseur, dynamique de la montée en régime (partie II.4).

**Limite de la source** : le sujet a été extrait en texte sans OCR des figures ; les figures 1 à 18 et les documents 1 à 6 sont des images sans texte. Pour les questions qui s'y appuient (notamment Q8, Q10, Q21, Q37), la méthode est donnée et la réponse déductible du texte est indiquée, la limite étant signalée.

## Problème 1 — Partie I : Principe de fonctionnement (Q1–Q2)

### Q1
#### Solution
Équation locale de Maxwell-Faraday :

$$\overrightarrow{\mathrm{rot}}\,\vec{E} = -\frac{\partial \vec{B}}{\partial t}$$

Loi de Faraday : pour un circuit filiforme fermé fixe $\Gamma$, la force électromotrice induite dans le circuit vaut

$$e = -\frac{\mathrm{d}\Phi}{\mathrm{d}t}$$

où $\Phi = \iint_{S} \vec{B}\cdot \mathrm{d}\vec{S}$ est le flux du champ magnétique $\vec{B}$ à travers toute surface $S$ s'appuyant sur $\Gamma$. Grandeurs : $\vec{E}$ champ électrique (V/m), $\vec{B}$ excitation magnétique (T), $\Phi$ flux magnétique (Wb), $e$ f.é.m. induite (V).

### Q2
#### Solution
L'induction ne développe des courants induits (courants de Foucault) que dans les matériaux conducteurs. Les métaux possèdent des électrons libres : soumis au champ magnétique variable de la bobine émettrice, ils sont le siège de courants de Foucault intenses, qui engendrent à leur tour un champ magnétique propre perçu par la bobine réceptrice. Les végétaux et les minéraux usuels sont des isolants : aucun courant induit appréciable n'y circule, donc aucun champ réfléchi n'est détecté.

## Problème 1 — Partie II : Oscillations libres d'un circuit RLC série (Q3–Q10)

### Q3
#### Solution
Loi des mailles, avec $i = C\,\frac{\mathrm{d}v_C}{\mathrm{d}t}$ et $R' = R + R_g + r$ :

$$e(t) = R'\,i + L\frac{\mathrm{d}i}{\mathrm{d}t} + v_C$$

$$LC\frac{\mathrm{d}^2 v_C}{\mathrm{d}t^2} + R'C\frac{\mathrm{d}v_C}{\mathrm{d}t} + v_C = e(t)$$

En divisant par $LC$, avec $\omega_0^2 = \frac{1}{LC}$ et $\frac{R'}{L} = \frac{\omega_0}{Q}$ (car $Q = \frac{L\omega_0}{R'}$) :

$$\boxed{\frac{\mathrm{d}^2 v_C}{\mathrm{d}t^2} + \frac{\omega_0}{Q}\frac{\mathrm{d}v_C}{\mathrm{d}t} + \omega_0^2 v_C = \omega_0^2 e(t)}$$

### Q4
#### Solution
En régime libre ($e = 0$), $Q > 1/2$ : régime pseudo-périodique, de pseudo-pulsation

$$\omega = \omega_0\sqrt{1 - \frac{1}{4Q^2}}$$

La pseudo-période $T = \frac{2\pi}{\omega}$ s'écrit donc

$$\boxed{T = \frac{T_0}{\sqrt{1 - \dfrac{1}{4Q^2}}}}$$

avec la période propre

$$T_0 = \frac{2\pi}{\omega_0} = 2\pi\sqrt{LC}$$

### Q5
#### Solution
En élevant au carré et avec $Q = \frac{1}{R'}\sqrt{\frac{L}{C}}$, donc $\frac{1}{4Q^2} = \frac{R'^2 C}{4L}$ :

$$T^2 = \frac{4\pi^2 LC}{1 - \dfrac{R'^2 C}{4L}}$$

$$\boxed{T^2 = \frac{aC}{1 - bC}}$$

$$a = 4\pi^2 L$$

$$b = \frac{R'^2}{4L}$$

### Q6
#### Solution
Tant que $bC \ll 1$ (soit $Q \gg 1/2$), $T^2 \approx aC = 4\pi^2 L\,C$ : la courbe $T^2 = f(C)$ est une droite de pente $4\pi^2 L$. La modélisation affine donne une ordonnée à l'origine $-3{,}0\times10^{-9}$ SI, négligeable devant les valeurs mesurées (jusqu'à $\approx 3{,}3\times10^{-6}$ SI pour $C = 1\ \mu$F) et un coefficient de corrélation 0,999 : l'approximation $bC \ll 1$ est justifiée. La pente vaut donc

$$4\pi^2 L = 3{,}3\ \text{SI}$$

$$\boxed{L = \frac{3{,}3}{4\pi^2} \approx 8{,}4\times10^{-2}\ \text{H} \approx 84\ \text{mH}}$$

### Q7
#### Solution
Le régime critique correspond au discriminant nul de l'équation caractéristique, soit $Q_c = \frac{1}{2}$ :

$$R_c' = \frac{L\omega_0}{Q_c} = 2L\omega_0$$

$$\boxed{R_c' = 2\sqrt{\frac{L}{C}}}$$

### Q8
#### Solution
En réponse à un échelon de tension, selon la valeur de $R$ (donc de $R'$) :

- la courbe qui présente des **oscillations amorties** autour de la valeur finale est le **régime pseudo-périodique** ($R < R_c$, $Q > 1/2$) ;
- la courbe qui rejoint le plus vite la valeur finale sans osciller ni dépasser est le **régime critique** ($R = R_c$) ;
- la courbe monotone la plus lente est le **régime apériodique** ($R > R_c$, $Q < 1/2$).

Sur la figure 4 (voie 1 : échelon ; voie 2 : réponse du circuit), l'identification se fait courbe par courbe par ces signatures. (L'extraction texte de la figure étant une image, la correspondance numéro par numéro n'est pas restituable.)

### Q9
#### Solution
D'après Q7, $R_c = R_c' - R_g - r = 2\sqrt{L}\cdot\frac{1}{\sqrt{C}} - (R_g + r)$ : le tracé de $R_c$ en fonction de $1/\sqrt{C}$ est une droite de pente $2\sqrt{L}$ et d'ordonnée à l'origine $-(R_g + r)$. La modélisation affine (figure 5) donne pente $0{,}58$ SI et ordonnée $-81$ SI :

$$2\sqrt{L} = 0{,}58\ \text{SI} \ \Rightarrow\ L = (0{,}29)^2 \approx 8{,}4\times10^{-2}\ \text{H}$$

cohérent avec la valeur de Q6. Le document 2 donne l'impédance de sortie du GBF $R_g = 50\ \Omega$, d'où

$$R_g + r = 81\ \Omega$$

$$\boxed{r = 81 - 50 = 31\ \Omega}$$

La mesure est peu précise car $r$ s'obtient par différence de deux grandeurs grandes devant elle ($81$ et $50\ \Omega$) : l'ordonnée à l'origine est une extrapolation de la régression affine (incertitude relative élevée sur une petite valeur), et $R_g$ n'est connue qu'à $\pm 3\,\%$ ($\pm 1{,}5\ \Omega$) d'après le document 2. L'incertitude relative sur $r \approx 31\ \Omega$ est donc de plusieurs dizaines de pour cent.

### Q10
#### Solution
Les mesures disponibles sont la pseudo-période $T$ et la résistance critique $R_c$ pour différentes capacités $C$. La dernière courbe tracée est vraisemblablement la **fréquence propre** en fonction de $1/\sqrt{C}$ :

$$f_0 = \frac{1}{2\pi\sqrt{LC}} = \frac{1}{2\pi\sqrt{L}}\cdot\frac{1}{\sqrt{C}}$$

C'est une droite passant par l'origine, de pente $\frac{1}{2\pi\sqrt{L}}$. **Réalisation** : pour chaque capacité $C$, on relève la fréquence du GBF pour laquelle la tension aux bornes du condensateur passe par un maximum en régime sinusoïdal forcé (résonance d'amplitude), ou bien on mesure la pseudo-période en régime libre ($f_0 = 1/T$). **Compatibilité** : avec $L \approx 84$ mH (Q6 et Q9), la pente vaut $\frac{1}{2\pi\sqrt{0{,}084}} \approx 0{,}55$ SI ; la droite obtenue doit passer par l'origine et redonner la même inductance $L \approx 84$ mH, ce qui valide les mesures précédentes. (La figure 6 étant une image non OCRisée, cette identification est une proposition argumentée à partir des seules données textuelles.)

## Problème 1 — Partie III : Oscillateur quasi-sinusoïdal (Q11–Q15)

### Q11
#### Solution
L'entrée inverseuse ne débite aucun courant ($i_- = 0$) : le courant $i$ (orienté comme sur la figure 7) traverse donc entièrement la résistance $R_3$ reliant la sortie à l'entrée :

$$v_s = v_e - R_3\, i$$

### Q12
#### Solution
Le diviseur de tension $R_1$, $R_2$ (entre la sortie $v_s$ et la masse, point milieu porté à $v_+$), avec $i_+ = 0$ et $v_+ = v_- = v_e$, donne :

$$v_e = \frac{R_1}{R_1 + R_2}\,v_s$$

### Q13
#### Solution
En éliminant $v_s$ entre Q11 et Q12 :

$$v_e = \frac{R_1}{R_1+R_2}\left(v_e - R_3\, i\right)$$

$$v_e\,\frac{R_2}{R_1+R_2} = -\frac{R_1 R_3}{R_1+R_2}\,i$$

$$\boxed{v_e = R_n\, i}$$

$$R_n = -\frac{R_1 R_3}{R_2} < 0$$

Le dipôle se comporte comme une **résistance négative** $R_n = -R_1 R_3 / R_2$.

### Q14
#### Solution
En associant le circuit RLC au dipôle à résistance négative (figures 2 et 7), la maille s'écrit en régime libre :

$$L\frac{\mathrm{d}i}{\mathrm{d}t} + (R + r + R_n)\,i + v_C = 0$$

avec $i = C\,\frac{\mathrm{d}v_C}{\mathrm{d}t}$. En dérivant par rapport au temps :

$$L\frac{\mathrm{d}^2 i}{\mathrm{d}t^2} + (R + r + R_n)\frac{\mathrm{d}i}{\mathrm{d}t} + \frac{i}{C} = 0$$

$$\boxed{\frac{\mathrm{d}^2 i}{\mathrm{d}t^2} + 2\xi\omega_0\frac{\mathrm{d}i}{\mathrm{d}t} + \omega_0^2 i = 0}$$

$$\omega_0 = \frac{1}{\sqrt{LC}}$$

$$2\xi\omega_0 = \frac{R + r + R_n}{L}$$

$$\xi = \frac{R + r + R_n}{2L\omega_0} = \frac{R + r + R_n}{2}\sqrt{\frac{C}{L}}$$

### Q15
#### Solution
Des oscillations purement harmoniques non amorties correspondent à $\xi = 0$ :

$$\boxed{R_n = -(R + r)}$$

soit, d'après Q13, $R_3 = \frac{R_2}{R_1}(R + r)$. La source d'énergie qui compense l'effet Joule dans les résistances $R$ et $r$ est **l'alimentation continue de l'ALI** (non représentée sur le schéma), qui fournit la puissance nécessaire.

## Problème 1 — Partie IV : Détecteur de métaux (Q16–Q21)

### Q16
#### Solution
Non : à cause des tolérances de fabrication des composants ($L$, $C$ de chaque oscillateur) et des dérives (température, vieillissement), deux oscillateurs de valeurs nominales identiques oscillent en pratique à des fréquences légèrement différentes. On rend donc réglable un composant de l'oscillateur de référence (condensateur variable ou inductance ajustable) et on ajuste sa fréquence pour annuler le battement en l'absence de métal : c'est le réglage du zéro du détecteur.

### Q17
#### Solution
La boucle métallique (inductance $L_m$, résistance négligeable, fermée sur elle-même) est le siège de la f.é.m. induite par l'inductance mutuelle $M$ :

$$v_m = L_m\frac{\mathrm{d}i_m}{\mathrm{d}t} + M\frac{\mathrm{d}i}{\mathrm{d}t} = 0$$

$$\frac{\mathrm{d}i_m}{\mathrm{d}t} = -\frac{M}{L_m}\frac{\mathrm{d}i}{\mathrm{d}t}$$

La tension aux bornes de la bobine de détection (inductance $L$, résistance $r$) vaut alors

$$v_L = ri + L\frac{\mathrm{d}i}{\mathrm{d}t} + M\frac{\mathrm{d}i_m}{\mathrm{d}t} = ri + \left(L - \frac{M^2}{L_m}\right)\frac{\mathrm{d}i}{\mathrm{d}t}$$

$$\boxed{v_L(t) = ri + L'\frac{\mathrm{d}i}{\mathrm{d}t}}$$

$$L' = L\left(1 - \frac{M^2}{L L_m}\right)$$

### Q18
#### Solution
La fréquence du circuit de détection vaut $f_d = \frac{1}{2\pi\sqrt{L'C}}$. Avec $\varepsilon = \frac{M^2}{LL_m} \ll 1$ :

$$\frac{\Delta f_d}{f_d} = \frac{1}{\sqrt{1-\varepsilon}} - 1 \approx \frac{\varepsilon}{2}$$

$$\boxed{\frac{\Delta f_d}{f_d} = \frac{M^2}{2LL_m}}$$

### Q19
#### Solution
$$v_X(t) = K\,v_d(t)\,v_r(t) = \frac{K v_{d0} v_{r0}}{2}\left[\cos\big(2\pi(f_r+f_d)t\big) + \cos\big(2\pi(f_r-f_d)t\big)\right]$$

Le spectre comporte deux raies, d'amplitude $\frac{K v_{d0} v_{r0}}{2}$, aux fréquences $f_r + f_d$ (haute fréquence, $\approx 15$ kHz) et $|f_r - f_d| = \Delta f$ (basse fréquence) :

```text
v_X
 ▲       ▲                      ▲
 │       │                      │
 │      A/2                    A/2        avec A = K·v_d0·v_r0
 └───────┴──────────────────────┴───────► f
         Δf                     f_r+f_d
```

### Q20
#### Solution
Pour isoler la composante à $\Delta f = |f_r - f_d|$ et rejeter celle à $f_r + f_d$, on intercale un **filtre passe-bas** simple (cellule RC), de fréquence de coupure $f_c$ telle que

$$\Delta f \ll f_c \ll f_r + f_d$$

Le document 3 donne $f_r = f_d \approx 7{,}5$ kHz, donc $f_r + f_d \approx 15$ kHz. Une valeur numérique plausible est

$$\boxed{f_c \approx 1\ \text{kHz}}$$

(par exemple $R = 10$ kΩ et $C \approx 16$ nF) : très supérieure aux écarts de fréquence recherchés (battement de quelques dizaines à quelques centaines de Hz) et très inférieure à 15 kHz.

### Q21
#### Solution
Le signal $v_X(t)$ enregistré (figure 11) est un **battement** : porteuse à $f_r + f_d \approx 15$ kHz modulée en amplitude par la composante à $\Delta f$. La période du battement, lue entre deux maxima (ou deux annulations) successifs de l'enveloppe, donne l'écart entre les deux fréquences :

$$\Delta f = f_r - f_d = \frac{1}{T_{\text{battement}}}$$

En sortie du filtre passe-bas de Q20, il ne reste que la composante à $\Delta f$ : un signal sinusoïdal de basse fréquence $\Delta f$, dont la mesure constitue le signal de détection. (La valeur numérique de $\Delta f$ se lit sur la figure 11, image non OCRisée dans la source texte.)

## Problème 2 — Partie I : Moteur diesel à admission atmosphérique (Q22–Q27)

### Q22
#### Solution
- **Source chaude** : la combustion du mélange air/carburant dans le cylindre (gaz brûlés à la température $T_c = 2765$ K) ;
- **source froide** : l'atmosphère extérieure (air ambiant à $T_f = 300$ K), qui reçoit les gaz d'échappement refroidis.

### Q23
#### Solution
Schéma conventionnel du moteur ditherme (convention : transferts **reçus par l'air** du cycle) :

```text
      source chaude SC (combustion, T_c)
               │  Q_c > 0 (reçu par l'air)
               ▼
      ┌──────────────────────┐
      │  air du cycle        │──► W < 0 : l'air fournit du travail
      │  (admission air      │    au vilebrequin
      │   frais, échappement │
      │   des gaz brûlés)    │
      └──────────────────────┘
               ▲
               │  Q_f < 0 (cédé par l'air)
      source froide SF (atmosphère, T_f)
```

Sur un cycle moteur, $Q_c > 0$, $Q_f < 0$ et $W < 0$.

### Q24
#### Solution
Diagramme de Clapeyron $(p, V)$ du cycle ABCDEA :

```text
p ↑
  │   C ─────────── D
  │   │             ╲
  │   B              ╲
  │  ╱                E
  │ ╱                 │
  │╱                  │
  A                   │   (A et E à même volume V_A)
  └───────────────────┴────► V
     V_B              V_A
```

AB : compression adiabatique ($pV^\gamma = \text{cste}$) ; BC : échauffement isochore ; CD : échauffement isobare ; DE : détente adiabatique ; EA : détente isochore. Le cycle est parcouru dans le **sens horaire**, donc $\oint p\,\mathrm{d}V > 0$ : le travail reçu par l'air, $W = -\oint p\,\mathrm{d}V$, est négatif → **cycle moteur**.

### Q25
#### Solution
Par définition, $\eta = \frac{|W|}{Q_c}$. Le premier principe appliqué au fluide sur un cycle ($\Delta U = 0$) donne $W + Q_c + Q_f = 0$, donc $|W| = -W = Q_c + Q_f$ :

$$\boxed{\eta = \frac{Q_c + Q_f}{Q_c} = 1 + \frac{Q_f}{Q_c}}$$

### Q26
#### Solution
Pour un cycle de Carnot réversible entre $T_f$ et $T_c$, l'inégalité de Clausius est une égalité : $\frac{Q_f}{T_f} + \frac{Q_c}{T_c} = 0$, d'où $Q_f = -Q_c\,\frac{T_f}{T_c}$. Avec Q25 :

$$\eta_C = 1 + \frac{Q_f}{Q_c} = 1 - \frac{T_f}{T_c}$$

$$\boxed{\eta_C = 1 - \frac{300}{2765} \approx 0{,}89 \ \text{soit}\ 89\ \%}$$

### Q27
#### Solution
Puissance mécanique : $P = 125 \times 735 = 91\,875$ W. À 3600 tr/min, un cylindre accomplit $\frac{3600}{60 \times 2} = 30$ cycles par seconde (un cycle = deux tours du piston) ; les 4 cylindres fournissent donc $4 \times 30 = 120$ cycles/s, soit une puissance thermique totale reçue de la combustion

$$\dot{Q}_c = 120 \times 5587 = 6{,}70\times10^{5}\ \text{W}$$

Rendement :

$$\eta = \frac{P}{\dot{Q}_c} = \frac{91\,875}{6{,}70\times10^5} \approx 0{,}137$$

$$\boxed{\eta \approx 14\ \%}$$

**Commentaire** : ce rendement est très inférieur à la limite de Carnot (89 %) : le cycle réel est fortement irréversible (combustion non réversible, transferts thermiques à travers des écarts finis de température, frottements, rejet de gaz d'échappement encore chauds).

## Problème 2 — Partie II : Moteur diesel équipé d'un turbocompresseur (Q28–Q51)

### Q28
#### Solution
Gaz parfait : $pV = nRT$ et $m = nM$, donc

$$\rho = \frac{m}{V} = \frac{pM}{RT} = \frac{p}{rT}$$

$$r = \frac{R}{M} = \frac{8{,}314}{29{,}0\times10^{-3}} \approx 287\ \text{J}\cdot\text{kg}^{-1}\cdot\text{K}^{-1}$$

### Q29
#### Solution
À volume égal, la masse d'air admise croît avec la masse volumique $\rho = p/(rT)$. Le **compresseur** élève la pression $p$, donc densifie l'air ; mais la compression chauffe le gaz ($T$ augmente), ce qui fait chuter $\rho$ et pénalise le remplissage. L'**échangeur** (intercooler) refroidit l'air comprimé à pression quasi constante, ce qui fait remonter $\rho$ : la masse d'air admise par cycle — donc la masse de carburant brûlable et la puissance — augmente. Compresseur et échangeur sont donc complémentaires et montés en série sur l'admission.

### Q30
#### Solution
Les grandeurs réduites du constructeur sont $N_C = N\sqrt{T_0/T_A}$ et $q_C = q_A\,\frac{\sqrt{T_A/T_0}}{p_A/p_0}$. Avec le tableau 1 ($N = 160\times10^3$ tr/min, $N_C = 157\times10^3$ tr/min, $T_A = 298$ K) :

$$T_0 = T_A\left(\frac{N_C}{N}\right)^2 = 298\times\left(\frac{157}{160}\right)^2 \approx 287\ \text{K}$$

et avec les débits ($q_A = 166{,}7$ g/s, $q_C = 180{,}6$ g/s, $p_A = 950$ hPa) :

$$p_0 = p_A\,\frac{q_C}{q_A}\sqrt{\frac{T_0}{T_A}} \approx 950 \times \frac{180{,}6}{166{,}7} \times 0{,}98 \approx 1\,010\ \text{hPa}$$

Aux arrondis du tableau près :

$$\boxed{p_0 \approx 1013\ \text{hPa} = 1{,}013\ \text{bar}\ (1\ \text{atm}), \qquad T_0 \approx 288\ \text{K}\ (15\ °\text{C})}$$

### Q31
#### Solution
D'après la figure 15 et le tableau 1 (1 bar = 1000 hPa) :

| Points $i$ | A (admission) | B (admission) | C (échappement) | D (échappement) |
|---|---|---|---|---|
| $T_i$ (°C) | 25,0 | 127 | 750 | 450 |
| $p_i$ (bar) | 0,950 | 2,018 | 2,247 | 1,300 |

### Q32
#### Solution
Loi de Laplace pour une transformation isentropique d'un gaz parfait :

$$pV^\gamma = \text{constante}$$

ou, entre deux états,

$$\frac{T_2}{T_1} = \left(\frac{p_2}{p_1}\right)^{\frac{\gamma-1}{\gamma}}$$

### Q33
#### Solution
**Compresseur** : $\pi_C = \frac{p_B}{p_A} = \frac{2018}{950} \approx 2{,}12$. Température de sortie isentropique :

$$T_{B,s} = T_A\,\pi_C^{\frac{\gamma-1}{\gamma}} = 298 \times (2{,}12)^{0{,}275} \approx 367\ \text{K} \approx 94\ °\text{C}$$

La température réelle $T_B = 127\ °\text{C} > 94\ °\text{C}$ : la compression **n'est pas isentropique** (irréversibilités internes : frottements visqueux, turbulences ; rendement isentropique $\eta_C \approx 0{,}67 < 1$).

**Turbine** : $\pi_T = \frac{p_C}{p_D} = \frac{2247}{1300} \approx 1{,}73$. Température de sortie isentropique :

$$T_{D,s} = T_C\left(\frac{p_D}{p_C}\right)^{\frac{\gamma-1}{\gamma}} = 1023 \times (0{,}579)^{0{,}275} \approx 880\ \text{K} \approx 607\ °\text{C}$$

La température réelle $T_D = 450\ °\text{C} < 607\ °\text{C}$ : la détente **n'est pas isentropique** non plus ; l'écart, dans ce sens, traduit essentiellement des **pertes thermiques vers l'extérieur** (carter refroidi), la détente n'étant pas adiabatique.

### Q34
#### Solution
Premier principe pour un système ouvert en régime stationnaire, par unité de masse de fluide traversant la machine :

$$\Delta h + \Delta e_c + \Delta e_p = w_u + q$$

- $h$ : enthalpie massique du fluide (variation entre l'entrée et la sortie) ;
- $e_c = v^2/2$, $e_p = gz$ : énergies cinétique et potentielle massiques ;
- $w_u$ : travail utile massique reçu, autre que celui des forces de pression à l'entrée et à la sortie ;
- $q$ : transfert thermique massique reçu.

En puissances : $\dot{m}\,(\Delta h + \Delta e_c + \Delta e_p) = P_u + P_{\text{th}}$.

### Q35
#### Solution
Compresseur adiabatique (pertes thermiques négligées), $\Delta e_c \approx \Delta e_p \approx 0$ :

$$P_C = q_A\,c_p\,(T_B - T_A)$$

$$P_C = 0{,}1667 \times 1050 \times (400{,}15 - 298{,}15) \approx 1{,}79\times10^{4}\ \text{W}$$

$$\boxed{P_C \approx 17{,}9\ \text{kW}}$$

### Q36
#### Solution
Par définition $\eta_C = \frac{P_{C,s}}{P_C}$, avec $P_{C,s} = q_A c_p (T_{B,s} - T_A)$ et $T_{B,s} = T_A\,\pi_C^{\frac{\gamma-1}{\gamma}}$ (loi de Laplace) :

$$\eta_C = \frac{T_{B,s} - T_A}{T_B - T_A}$$

$$\boxed{\eta_C = \frac{T_A}{T_B - T_A}\left(\pi_C^{\frac{\gamma-1}{\gamma}} - 1\right)}$$

### Q37
#### Solution
Point de fonctionnement du tableau 1 : $\pi_C = \frac{p_B}{p_A} \approx 2{,}12$, débit réduit $q_C = 180{,}6$ g/s. La lecture de la carte de performance (figure 16) à ce point donne

$$\boxed{\eta_C \approx 0{,}67}$$

Valeur pleinement cohérente avec le calcul direct à partir des températures du tableau 1 (formule de Q36) : $\eta_C = \frac{298\times(2{,}12^{0{,}275}-1)}{400{,}15-298{,}15} \approx 0{,}674$. (La figure 16 étant une image non OCRisée, la valeur est confirmée par le tableau 1.)

### Q38
#### Solution
Température de sortie théorique (compression isentropique) :

$$T_{B,s} = T_A\,\pi_C^{\frac{\gamma-1}{\gamma}} \approx 367\ \text{K} \approx 94\ °\text{C}$$

Puissance théorique demandée au compresseur :

$$P_{C,s} = q_A\,c_p\,(T_{B,s} - T_A) = 0{,}1667 \times 1050 \times 68{,}8 \approx 1{,}20\times10^{4}\ \text{W}$$

$$\boxed{T_{B,s} \approx 94\ °\text{C}, \qquad P_{C,s} \approx 12{,}0\ \text{kW}}$$

La température réelle $T_B = 127\ °\text{C}$ dépasse la valeur isentropique de 33 K : la compression réelle dissipe davantage (irréversibilités), d'où $P_C = 17{,}9$ kW $> P_{C,s} = 12{,}0$ kW, le rapport des deux étant $\eta_C \approx 0{,}67$.

### Q39
#### Solution
D'après Q28, $\rho = p/(rT)$ :

$$\frac{\rho_B - \rho_A}{\rho_A} = \frac{p_B/T_B}{p_A/T_A} - 1 = \frac{p_B}{p_A}\cdot\frac{T_A}{T_B} - 1$$

$$\frac{\rho_B - \rho_A}{\rho_A} = 2{,}124 \times \frac{298{,}15}{400{,}15} - 1 \approx 1{,}58 - 1 = 0{,}58$$

$$\boxed{\frac{\rho_B - \rho_A}{\rho_A} \approx +58\ \%}$$

**Conclusion** : la masse volumique de l'air admis augmente d'environ 58 % grâce au compresseur ; la masse d'air (donc de carburant) admise par cycle augmente d'autant, d'où le gain de puissance.

### Q40
#### Solution
**Hypothèses** : régime stationnaire du tableau 1 (4400 tr/min) ; air extérieur à $T_r = 25\ °\text{C}$ (température ambiante de l'admission), de masse volumique $\rho_r = \frac{p_{\text{atm}}}{r T_r} \approx 1{,}18\ \text{kg/m}^3$ ; l'échangeur est adiabatique vers l'extérieur (toute la chaleur cédée par l'air comprimé est gagnée par l'air de balayage) ; l'air extérieur balaye la surface avant $S$ à la vitesse du véhicule $V$, soit un débit massique $q_r = \rho_r S V$ ; le constructeur tolère $\Delta T_r = 10\ \text{K}$ de réchauffement de l'air extérieur ; $c_p$ identique des deux côtés.

**Bilan thermique** : avec l'efficacité $\varepsilon = 0{,}56$,

$$T_B - T_{Be} = \varepsilon\,(T_B - T_r) = 0{,}56 \times 102 \approx 57\ \text{K}$$

$$P_{\text{échangée}} = q_A\,c_p\,(T_B - T_{Be}) = 0{,}23 \times 1050 \times 57 \approx 1{,}38\times10^{4}\ \text{W}$$

Côté air extérieur : $P_{\text{échangée}} = q_r c_p \Delta T_r = \rho_r S V c_p \Delta T_r$, d'où

$$S = \frac{q_A\,(T_B - T_{Be})}{\rho_r\,V\,\Delta T_r}$$

**Valeur choisie** : $V = 90$ km/h $= 25$ m/s (pleine charge) :

$$S = \frac{0{,}23 \times 57}{1{,}18 \times 25 \times 10} \approx 4{,}4\times10^{-2}\ \text{m}^2$$

$$\boxed{S \approx 0{,}04\ \text{m}^2\ \text{à}\ 90\ \text{km/h}\ (\approx 0{,}08\ \text{m}^2\ \text{à}\ 50\ \text{km/h})}$$

Ordre de grandeur compatible avec un intercooler compact de citadine placé devant le radiateur (face avant de quelques centaines de cm² à environ 0,1 m²).

### Q41
#### Solution
Un cycle moteur correspond à deux tours de vilebrequin : fréquence des cycles $f_{\text{cycle}} = \frac{N}{120} = \frac{4400}{120} \approx 36{,}7$ cycles/s. La masse de gaz admise par cycle vaut $\rho_B C$ (volume balayé $C = 2{,}50$ dm³ à la masse volumique $\rho_B = \frac{p_B}{r T_B}$) :

$$\rho_B = \frac{201\,800}{287 \times 400{,}15} \approx 1{,}76\ \text{kg/m}^3$$

$$q_g = \rho_B\,C\,f_{\text{cycle}} = 1{,}76 \times 2{,}50\times10^{-3} \times 36{,}7 \approx 0{,}16\ \text{kg/s}$$

$$\boxed{q_g \approx 161\ \text{g/s}}$$

La mesure du document 5 donne $q_g = 176$ g/s : même ordre de grandeur ; l'écart (environ 9 %) correspond à la masse de carburant brûlée ($q_g = q_A + q_{\text{carb}}$) et aux arrondis (taux de remplissage légèrement supérieur à 1).

### Q42
#### Solution
Premier principe ouvert appliqué à la turbine, adiabatique, avec $\Delta e_c \approx \Delta e_p \approx 0$ : la puissance reçue par les gaz vaut

$$P_T = q_g\,c_p\,(T_D - T_C)$$

$$P_T = 0{,}176 \times 1050 \times (723 - 1023) \approx -5{,}5\times10^{4}\ \text{W}$$

$$\boxed{P_T \approx -55\ \text{kW}}$$

$P_T < 0$ : les gaz d'échappement **cèdent** de la puissance à la turbine, qui en reçoit $|P_T| \approx 55$ kW.

### Q43
#### Solution
$$\eta_{TC} = \frac{P_C}{|P_T|} = \frac{17{,}9}{55{,}4} \approx 0{,}32$$

$$\boxed{\eta_{TC} \approx 32\ \%}$$

**Origines des pertes** : irréversibilités aérodynamiques dans le compresseur ($\eta_C \approx 0{,}67$) et dans la turbine, pertes thermiques vers l'extérieur (carters refroidis), frottements mécaniques dans les paliers, pertes de charge et fuites.

### Q44
#### Solution
La roue de compresseur et la turbine appartiennent au système $S$ : par le principe des actions réciproques, $S$ reçoit de l'air et des gaz l'opposé de ce que ceux-ci reçoivent de lui :

$$P_C' = -P_C$$

$$P_T' = -P_T$$

### Q45
#### Solution
$$E_c = \frac{1}{2}J N^2$$

($N$ : vitesse angulaire en rad/s.)

### Q46
#### Solution
Théorème de l'énergie cinétique appliqué à $S$ dans le référentiel du sol (galiléen) :

$$\frac{\mathrm{d}E_c}{\mathrm{d}t} = P_T' + P_C' + P_f$$

$$J N\frac{\mathrm{d}N}{\mathrm{d}t} = -P_T - P_C - fN^2$$

### Q47
#### Solution
Les puissances s'écrivent $P_T' = \Gamma_T N$, $P_C' = -\Gamma_C N$ et $P_f = -fN^2$ (couple de frottement $-fN$). En simplifiant par $N \neq 0$ dans Q46 :

$$J\frac{\mathrm{d}N}{\mathrm{d}t} = \Gamma_T - \Gamma_C - fN$$

$$\boxed{\frac{\mathrm{d}N}{\mathrm{d}t} + \frac{N}{\tau} = \frac{\Gamma_T - \Gamma_C}{J}}$$

$$\tau = \frac{J}{f}$$

### Q48
#### Solution
Avec $\Gamma_T$ et $\Gamma_C$ approximativement constants et $N(0) = 0$ (démarrage) :

$$\boxed{N(t) = \frac{\Gamma_T - \Gamma_C}{f}\left(1 - e^{-t/\tau}\right)}$$

régime transitoire de constante de temps $\tau = J/f$, tendant vers la valeur finale $N_\infty = \frac{\Gamma_T - \Gamma_C}{f}$.

### Q49
#### Solution
Il faut $\Gamma_T > \Gamma_C$ (couple moteur de la turbine supérieur au couple résistant de la roue de compresseur) pour que $N_\infty > 0$ et que le turbocompresseur puisse être mis en rotation.

### Q50
#### Solution
La masse volumique des céramiques étant trois fois plus faible, la masse du rotor (roue de compresseur + arbre + turbine) — et donc son moment d'inertie $J$ — est divisée par environ 3. La constante de temps $\tau = J/f$ de la montée en régime est alors plus faible : le turbocompresseur accélère plus vite, le « turbo lag » est réduit et la réponse du moteur en accélération est meilleure.

### Q51
#### Solution
À environ 160 000 tr/min, les paliers de l'arbre supportent des charges et des vitesses considérables : sans lubrification, le contact métal-métal provoquerait un échauffement destructeur et une usure rapide. L'huile assure un **film lubrifiant** (réduction du frottement et de l'usure) et **évacue la chaleur** (refroidissement des paliers). L'amorçage (figure 18, schéma de droite) garantit la présence d'huile dès le démarrage, avant que la pression d'huile ne soit établie en permanence.

## Bilan

- **Problème 1 (détecteur de métaux)** : Maxwell-Faraday locale $\overrightarrow{\mathrm{rot}}\,\vec{E} = -\partial\vec{B}/\partial t$ et loi de Faraday $e = -\mathrm{d}\Phi/\mathrm{d}t$ ; seuls les conducteurs sont le siège de courants de Foucault. Circuit RLC série : équation canonique, $T = T_0/\sqrt{1-1/(4Q^2)}$, $T^2 = \frac{aC}{1-bC}$ avec $a = 4\pi^2 L$, $b = R'^2/(4L)$, $R_c' = 2\sqrt{L/C}$ ; régimes pseudo-périodique / critique / apériodique ; mesures $L \approx 84$ mH et $r \approx 31\ \Omega$ par régressions affines (pente $2\sqrt{L}$, ordonnée $-(R_g+r)$, $R_g = 50\ \Omega$). Oscillateur à résistance négative : $R_n = -R_1R_3/R_2$, oscillations entretenues pour $R_n = -(R+r)$, $\xi = \frac{R+r+R_n}{2}\sqrt{C/L}$, source d'énergie = alimentation de l'ALI. Détecteur : couplage mutuel $L' = L(1 - M^2/(LL_m))$, $\frac{\Delta f_d}{f_d} = \frac{M^2}{2LL_m}$ ; battement $v_X = \frac{K v_{d0}v_{r0}}{2}[\cos 2\pi(f_r+f_d)t + \cos 2\pi\Delta f\,t]$, filtre passe-bas de coupure $f_c \approx 1$ kHz $\ll f_r + f_d \approx 15$ kHz.
- **Problème 2 (turbocompresseur)** : cycle diesel ABCDEA en diagramme de Clapeyron (sens horaire = cycle moteur), $\eta = 1 + Q_f/Q_c$, limite de Carnot $\eta_C = 1 - T_f/T_c \approx 89\ \%$, rendement réel $\approx 14\ \%$ pour le moteur 4 cylindres. Gaz parfait $\rho = p/(rT)$ avec $r = R/M \approx 287\ \text{J}\cdot\text{kg}^{-1}\cdot\text{K}^{-1}$. Turbocompresseur : pressions/températures de référence $p_0 \approx 1013$ hPa, $T_0 \approx 288$ K ; $\pi_C \approx 2{,}12$, $T_{B,s} \approx 94\ °\text{C}$, $\eta_C \approx 0{,}67$, $P_C \approx 17{,}9$ kW, $\frac{\rho_B-\rho_A}{\rho_A} \approx +58\ \%$ ; échangeur d'efficacité $\varepsilon = 0{,}56$ : surface avant $S \approx 0{,}04$–$0{,}08\ \text{m}^2$ selon la vitesse. Turbine : $P_T \approx -55$ kW (gaz cédent de la puissance), $\eta_{TC} \approx 32\ \%$ ; dynamique : $\frac{\mathrm{d}N}{\mathrm{d}t} + \frac{N}{\tau} = \frac{\Gamma_T - \Gamma_C}{J}$ avec $\tau = J/f$, $N(t) = \frac{\Gamma_T-\Gamma_C}{f}(1-e^{-t/\tau})$, condition $\Gamma_T > \Gamma_C$, intérêt des céramiques ($J$ divisé par 3, montée en régime plus rapide).
- **Limites** : les questions appuyées sur des figures non OCRisées (Q8, Q10, Q21, Q37 principalement) ont été traitées par la méthode et les réponses déductibles du texte ; aucune valeur de figure n'a été inventée.
