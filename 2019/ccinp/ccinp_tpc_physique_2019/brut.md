# CCINP TPC — Physique 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Opus 5.5 | max · standard | 18/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c6019fff9e887705096d19efa479b33cf466f9a0#diff-71679a684db04060b74941f7ef48e4d6c198d459a39b9d32774e295dfafe4868) |

## Présentation du sujet

Épreuve de Physique du concours CCINP, filière TPC, session 2019 (mardi 30 avril, 8 h – 12 h, durée 4 h, calculatrices autorisées). Le sujet comporte **deux problèmes indépendants**, à questions (Q1 à Q51) :

- **Problème 1 — Détecteur de métaux (Q1–Q21)** : induction électromagnétique et courants de Foucault (partie I) ; oscillations libres d'un circuit RLC série, régimes transitoires, résistance critique, facteur de qualité (partie II) ; oscillateur quasi-sinusoïdal à résistance négative à ALI (partie III) ; détecteur à battement de fréquence, couplage par inductance mutuelle, multiplieur et filtre passe-bas (partie IV).
- **Problème 2 — Suralimentation des moteurs par turbocompresseur (Q22–Q51)** : cycle ditherme d'un moteur diesel 4 temps, diagramme de Clapeyron, rendement et limite de Carnot (partie I) ; principe de la suralimentation, gaz parfait, turbocompresseur et carte de performance, compresseur et rendement isentropique, refroidissement de l'air admis (partie II.1–II.3) ; turbine, bilan énergétique du turbocompresseur, dynamique de la montée en régime (partie II.4).

**Lectures graphiques** : les réponses aux questions qui s'appuient sur une figure (Q8, Q10, Q21, Q37) sont lues sur les figures du sujet, à la précision du tracé.

## Problème 1 — Partie I : Principe de fonctionnement (Q1–Q2)

### Q1
#### Solution
Équation locale de Maxwell-Faraday :

$$\overrightarrow{\mathrm{rot}}\,\vec{E} = -\frac{\partial \vec{B}}{\partial t}$$

Loi de Faraday : pour un circuit filiforme fermé fixe $\Gamma$, la force électromotrice induite dans le circuit vaut

$$e = -\frac{\mathrm{d}\Phi}{\mathrm{d}t}$$

où $\Phi = \iint_{S} \vec{B}\cdot \mathrm{d}\vec{S}$ est le flux du champ magnétique à travers toute surface $S$ s'appuyant sur $\Gamma$, orientée par le sens de parcours choisi sur $\Gamma$ (règle de la main droite) ; $e$ est comptée dans ce même sens.

Grandeurs : $\vec{E}$ champ électrique (V/m), $\vec{B}$ champ magnétique (T), $\Phi$ flux magnétique (Wb), $e$ f.é.m. induite (V).

### Q2
#### Solution
L'induction ne développe des courants induits (courants de Foucault) que dans les matériaux conducteurs. Les métaux possèdent des électrons libres : soumis au champ magnétique variable de la bobine émettrice, ils sont le siège de courants de Foucault intenses, qui engendrent à leur tour un champ magnétique propre perçu par la bobine réceptrice. Les végétaux et les minéraux usuels sont de très mauvais conducteurs : aucun courant induit appréciable n'y circule, donc aucun champ induit n'est détecté.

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
En régime libre ($e = 0$), l'équation caractéristique associée à l'équation de Q3 est

$$x^2 + \frac{\omega_0}{Q}\,x + \omega_0^2 = 0$$

de discriminant $\Delta = \omega_0^2\left(\frac{1}{Q^2} - 4\right) < 0$ pour $Q > 1/2$. Ses racines $x = -\frac{\omega_0}{2Q} \pm \mathrm{j}\,\omega$ donnent $v_C(t) = e^{-\omega_0 t/(2Q)}\left(A_1\cos\omega t + A_2\sin\omega t\right)$ : régime pseudo-périodique, de pseudo-pulsation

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
En réponse à un échelon de tension, selon la valeur de $R$ (donc de $R'$), les trois réponses de la voie 2 tendent vers la même valeur finale :

- **courbe 3** : elle franchit la valeur finale (elle passe en dessous) avant d'y revenir, amorce d'oscillations amorties : **régime pseudo-périodique** ($R < R_c$, $Q > 1/2$) ;
- **courbe 2** : elle rejoint la valeur finale sans la franchir, plus vite que la courbe 1 : **régime critique** ($R = R_c$, $Q = 1/2$), retour le plus rapide sans dépassement ;
- **courbe 1** : monotone et la plus lente : **régime apériodique** ($R > R_c$, $Q < 1/2$).

### Q9
#### Solution
D'après Q7, $R_c = R_c' - R_g - r = 2\sqrt{L}\cdot\frac{1}{\sqrt{C}} - (R_g + r)$ : le tracé de $R_c$ en fonction de $1/\sqrt{C}$ est une droite de pente $2\sqrt{L}$ et d'ordonnée à l'origine $-(R_g + r)$. La modélisation affine (figure 5) donne pente $0{,}58$ SI et ordonnée $-81$ SI :

$$2\sqrt{L} = 0{,}58\ \text{SI} \ \Rightarrow\ L = (0{,}29)^2 \approx 8{,}4\times10^{-2}\ \text{H}$$

cohérent avec la valeur de Q6. Le document 2 donne l'impédance de sortie du GBF $R_g = 50\ \Omega$, d'où

$$R_g + r = 81\ \Omega$$

$$\boxed{r = 81 - 50 = 31\ \Omega}$$

La mesure est peu précise. D'abord, le régime critique se repère mal à l'oscilloscope : la réponse critique ressemble beaucoup à une réponse faiblement apériodique (courbes 2 et 1 de la figure 4), si bien que chaque valeur de $R_c$ est entachée d'une incertitude notable. Ensuite, $r$ s'obtient par différence de deux grandeurs grandes devant elle (81 Ω et 50 Ω) : l'ordonnée à l'origine est une extrapolation de la régression affine, loin des points mesurés, et $R_g$ n'est connue qu'à ± 3 % (± 1,5 Ω) d'après le document 2. L'incertitude relative sur $r \approx 31\ \Omega$ est donc de plusieurs dizaines de pour cent.

### Q10
#### Solution
La figure 6 présente un maximum marqué (ordonnée ≈ 151 pour une abscisse ≈ 510) et décroît de part et d'autre : c'est une **courbe de résonance**. L'abscisse, de 100 à 1000, est la fréquence $f$ en hertz d'une excitation sinusoïdale ; l'ordonnée est l'amplitude de la réponse, vraisemblablement celle de l'intensité $i$.

**Réalisation** : le GBF délivre une tension sinusoïdale d'amplitude fixée ; pour chaque fréquence, une fois le régime sinusoïdal forcé établi, on relève à l'oscilloscope l'amplitude de la tension aux bornes de $R$, image de $i$. Les points sont resserrés autour du maximum, comme sur la figure.

**Compatibilité** : la résonance en intensité a lieu à la fréquence propre $f_0 = \frac{1}{2\pi\sqrt{LC}}$ ; on lit $f_0 \approx 510$ Hz. Avec $L \approx 84$ mH (Q6 et Q9) et la plus grande capacité disponible, $C = 1{,}00\ \mu$F :

$$f_0 = \frac{1}{2\pi\sqrt{0{,}084 \times 1{,}00\times10^{-6}}} \approx 549\ \text{Hz}$$

soit un écart d'environ 7 % avec la lecture, compatible avec les incertitudes sur l'inductance et sur la capacité.

Les fréquences de coupure, lues à $151/\sqrt{2} \approx 107$, valent environ 350 Hz et 710 Hz : leur moyenne géométrique, $\sqrt{350 \times 710} \approx 500$ Hz, est proche de $f_0$, propriété de la résonance en intensité. La bande passante $\Delta f \approx 360$ Hz donne la résistance totale $R' = 2\pi L\,\Delta f \approx 190\ \Omega$, valeur plausible puisque $R' = R + R_g + r$ vaut au moins 81 Ω (Q9).

## Problème 1 — Partie III : Oscillateur quasi-sinusoïdal (Q11–Q15)

### Q11
#### Solution
L'entrée inverseuse ne débite aucun courant ($i_- = 0$) : le courant $i$ (orienté comme sur la figure 7) traverse donc entièrement la résistance $R_3$ reliant la sortie à l'entrée :

$$v_s = v_e - R_3\, i$$

### Q12
#### Solution
Sur la figure 7, $R_1$ relie la sortie à l'entrée non inverseuse et $R_2$ relie celle-ci à la masse. Avec $i_+ = 0$, $R_1$ et $R_2$ forment un diviseur de tension ; avec $v_+ = v_- = v_e$ :

$$v_e = \frac{R_2}{R_1 + R_2}\,v_s$$

### Q13
#### Solution
En éliminant $v_s$ entre Q11 et Q12 :

$$v_e = \frac{R_2}{R_1+R_2}\left(v_e - R_3\, i\right)$$

$$v_e\,\frac{R_1}{R_1+R_2} = -\frac{R_2 R_3}{R_1+R_2}\,i$$

$$\boxed{v_e = R_n\, i}$$

$$R_n = -\frac{R_2 R_3}{R_1} < 0$$

Le dipôle se comporte comme une **résistance négative** $R_n = -R_2 R_3 / R_1$.

### Q14
#### Solution
En associant le circuit RLC, sans générateur, au dipôle à résistance négative (figure 8), le courant $i$ traverse le condensateur de bas en haut, puis $R$, la bobine et le dipôle, où $v_e = R_n i$. Avec $v_C$ fléchée comme sur la figure, la loi des mailles s'écrit :

$$v_C = L\frac{\mathrm{d}i}{\mathrm{d}t} + (R + r + R_n)\,i$$

et le condensateur, dans lequel $i$ entre par l'armature du bas, impose $i = -C\,\frac{\mathrm{d}v_C}{\mathrm{d}t}$. En dérivant par rapport au temps :

$$L\frac{\mathrm{d}^2 i}{\mathrm{d}t^2} + (R + r + R_n)\frac{\mathrm{d}i}{\mathrm{d}t} + \frac{i}{C} = 0$$

$$\boxed{\frac{\mathrm{d}^2 i}{\mathrm{d}t^2} + 2\xi\omega_0\frac{\mathrm{d}i}{\mathrm{d}t} + \omega_0^2 i = 0}$$

$$\omega_0 = \frac{1}{\sqrt{LC}}$$

$$2\xi\omega_0 = \frac{R + r + R_n}{L}$$

$$\xi = \frac{R + r + R_n}{2L\omega_0} = \frac{R + r + R_n}{2}\sqrt{\frac{C}{L}}$$

### Q15
#### Solution
Des oscillations purement harmoniques non amorties correspondent à $\xi = 0$ :

$$\boxed{R_n = -(R + r)}$$

soit, d'après Q13, $R_3 = \frac{R_1}{R_2}(R + r)$. La source d'énergie qui compense l'effet Joule dans les résistances $R$ et $r$ est **l'alimentation continue de l'ALI** (non représentée sur le schéma), qui fournit la puissance nécessaire.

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
D'après Q19, $v_X$ est la somme de deux sinusoïdes de même amplitude : une composante lente, de fréquence $\Delta f$, qui donne l'allure ondulée de la figure 11, et une composante rapide, à $f_r + f_d \approx 15$ kHz, qui épaissit la trace en bande sombre. On compte environ 9 périodes de la composante lente sur les 45 ms de l'enregistrement, soit une période $T \approx 5{,}0$ ms :

$$\Delta f = |f_r - f_d| = \frac{1}{T}$$

$$\boxed{\Delta f \approx \frac{1}{5{,}0\times10^{-3}} \approx 2{,}0\times10^{2}\ \text{Hz}}$$

En sortie du filtre passe-bas de Q20 ($f_c \approx 1$ kHz), la composante à 15 kHz est éliminée : il reste une tension sinusoïdale de fréquence $\Delta f \approx 200$ Hz, d'amplitude de l'ordre de 0,5 V. Ce signal, dans le domaine audible, peut être envoyé vers un écouteur : la hauteur du son renseigne sur la présence du métal, qui modifie $f_d$. Si les deux oscillateurs étaient accordés en l'absence de métal, la variation relative vaut $\Delta f / f_d \approx 200/7500 \approx 3\ \%$.

## Problème 2 — Partie I : Moteur diesel à admission atmosphérique (Q22–Q27)

### Q22
#### Solution
- **Source chaude** : la combustion du mélange air/carburant dans le cylindre (gaz brûlés à la température $T_c = 2765$ K) ;
- **source froide** : l'atmosphère extérieure (air ambiant à $T_f = 300$ K), qui reçoit les gaz d'échappement refroidis.

### Q23
#### Solution
Schéma conventionnel du moteur ditherme ; toutes les flèches sont orientées vers l'air, puisque $W$, $Q_c$ et $Q_f$ sont les grandeurs **reçues** par l'air, comptées algébriquement :

```text
                    source chaude (combustion, T_c)
                                   │
                                   │ Q_c > 0
                                   ▼
 ┌─────────────┐  W < 0  ┌───────────────────┐
 │ vilebrequin │ ──────► │  air d'admission  │
 └─────────────┘         │ (fluide du cycle) │
                         └───────────────────┘
                                   ▲
                                   │ Q_f < 0
                                   │
                    source froide (atmosphère, T_f)
```

Sur un cycle moteur, $Q_c > 0$, $Q_f < 0$ et $W < 0$ : en réalité, l'air cède du travail au vilebrequin et de la chaleur à l'atmosphère.

### Q24
#### Solution
Diagramme de Clapeyron $(p, V)$ du cycle ABCDEA :

```text
 p
 ▲
 │     C ●───────● D
 │       │        ╲
 │     B ●          ╲
 │        ╲           ╲
 │          ╲            ╲
 │             ╲            ╲
 │                ╲           ╲
 │                    ╲         ● E
 │                         ╲    │
 │                           ───● A
 └───────┼──────────────────────┼─────► V
        V_B                    V_A
```

AB : compression adiabatique ($pV^\gamma = \text{cste}$) du plus grand volume au plus petit ; BC : échauffement isochore (segment vertical) ; CD : échauffement isobare (segment horizontal) ; DE : détente adiabatique ; EA : détente isochore (segment vertical en $V_A$, A et E ayant le même volume).

Le cycle A → B → C → D → E → A est parcouru dans le **sens horaire**, donc $\oint p\,\mathrm{d}V > 0$ : le travail reçu par l'air, $W = -\oint p\,\mathrm{d}V$, est négatif, opposé à l'aire du cycle → **cycle moteur**.

### Q25
#### Solution
Par définition, $\eta = \frac{|W|}{Q_c}$. Le premier principe appliqué au fluide sur un cycle ($\Delta U = 0$) donne $W + Q_c + Q_f = 0$, donc $|W| = -W = Q_c + Q_f$ :

$$\boxed{\eta = \frac{Q_c + Q_f}{Q_c} = 1 + \frac{Q_f}{Q_c}}$$

### Q26
#### Solution
Second principe appliqué à l'air sur un cycle (son entropie revient à sa valeur initiale) : $0 = \frac{Q_c}{T_c} + \frac{Q_f}{T_f} + S_{\text{créée}}$, avec $S_{\text{créée}} \geq 0$. Le cycle de Carnot (deux isothermes au contact des sources, deux adiabatiques réversibles) est réversible : $S_{\text{créée}} = 0$, d'où $\frac{Q_f}{T_f} + \frac{Q_c}{T_c} = 0$ et $Q_f = -Q_c\,\frac{T_f}{T_c}$. Avec Q25 :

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

**Lecture de l'énoncé** : les 5 587 J sont compris ici par cylindre et par cycle (« deux tours du piston »), d'où le facteur 4. S'ils valaient pour le moteur entier, le travail fourni par cycle serait $|W| = P \times \frac{2}{60} \approx 3{,}06$ kJ et le rendement $\eta \approx 55\ \%$, toujours inférieur à la limite de Carnot.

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
Point de fonctionnement du tableau 1 : $\pi_C = \frac{p_B}{p_A} \approx 2{,}12$ et débit réduit $q_C = 180{,}6$ g/s, soit 0,18 kg/s. Sur la carte de performance (figure 16), ce point se place sur la courbe d'isorendement 70 % (étiquette « 70 % » de droite), dans la zone des vitesses réduites comprises entre 145 000 et 165 000 tr/min, en accord avec $N_C = 157\,000$ tr/min :

$$\boxed{\eta_C \approx 0{,}70}$$

Contrôle par la formule de Q36 et les températures du tableau 1 : $\eta_C = \frac{298\times(2{,}12^{0{,}275}-1)}{400{,}15-298{,}15} \approx 0{,}67$, en accord avec la lecture à la précision du tracé près.

### Q38
#### Solution
Température de sortie théorique (compression isentropique) :

$$T_{B,s} = T_A\,\pi_C^{\frac{\gamma-1}{\gamma}} \approx 367\ \text{K} \approx 94\ °\text{C}$$

Puissance théorique demandée au compresseur :

$$P_{C,s} = q_A\,c_p\,(T_{B,s} - T_A) = 0{,}1667 \times 1050 \times 68{,}8 \approx 1{,}20\times10^{4}\ \text{W}$$

$$\boxed{T_{B,s} \approx 94\ °\text{C}, \qquad P_{C,s} \approx 12{,}0\ \text{kW}}$$

La température réelle $T_B = 127\ °\text{C}$ dépasse la valeur isentropique de 33 K : la compression réelle dissipe davantage (irréversibilités), d'où $P_C = 17{,}9$ kW $> P_{C,s} = 12{,}0$ kW, le rapport des deux étant $\eta_C \approx 0{,}67$.

Si l'on entend par « valeur théorique » la prévision tirée de la carte du constructeur, on utilise le rendement lu en Q37 :

$$T_B = T_A + \frac{T_{B,s} - T_A}{\eta_C} = 298 + \frac{68{,}7}{0{,}70} \approx 396\ \text{K}$$

soit environ 123 °C, et $P_C = q_A c_p (T_B - T_A) = 0{,}1667 \times 1050 \times 98 \approx 17{,}2$ kW. La valeur effective, 127 °C, ne dépasse cette prévision que de 4 K : le compresseur fonctionne avec un rendement à peine inférieur à celui de la carte (0,67 au lieu de 0,70).

### Q39
#### Solution
D'après Q28, $\rho = p/(rT)$ :

$$\frac{\rho_B - \rho_A}{\rho_A} = \frac{p_B/T_B}{p_A/T_A} - 1 = \frac{p_B}{p_A}\cdot\frac{T_A}{T_B} - 1$$

$$\frac{\rho_B - \rho_A}{\rho_A} = 2{,}124 \times \frac{298{,}15}{400{,}15} - 1 \approx 1{,}58 - 1 = 0{,}58$$

$$\boxed{\frac{\rho_B - \rho_A}{\rho_A} \approx +58\ \%}$$

**Conclusion** : la masse volumique de l'air admis augmente d'environ 58 % grâce au compresseur ; la masse d'air (donc de carburant) admise par cycle augmente d'autant, d'où le gain de puissance. L'échauffement dans le compresseur limite toutefois ce gain : à température constante, la masse volumique augmenterait comme la pression, de 112 %. D'où l'intérêt de refroidir l'air comprimé dans l'échangeur avant son entrée dans les cylindres (partie II.3).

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
Un cycle moteur correspond à deux tours de vilebrequin : chaque cylindre rejette ses gaz une fois par cycle, avec la fréquence

$$f_{\text{cycle}} = \frac{N}{2} = \frac{4400}{2\times60} \approx 36{,}7\ \text{s}^{-1}$$

On admet qu'à chaque cycle un cylindre rejette vers la turbine son volume balayé $C$ de gaz dans l'état $(T_C, p_C)$, de masse volumique (Q28)

$$\rho_C = \frac{p_C}{r\,T_C} = \frac{224\,700}{287 \times 1023} \approx 0{,}765\ \text{kg}\cdot\text{m}^{-3}$$

Avec quatre cylindres de cylindrée $C = 2{,}50$ dm³ chacun (tableau 1, « volume d'un cylindre ») :

$$q_g = 4\,\rho_C\,C\,f_{\text{cycle}} = 4 \times 0{,}765 \times 2{,}50\times10^{-3} \times 36{,}7$$

$$\boxed{q_g \approx 0{,}28\ \text{kg/s}}$$

**Comparaison** : le document 5 donne 176 g/s, c'est-à-dire le débit d'air admis augmenté du débit de carburant (166,7 g/s + 9,3 g/s, conservation de la masse). L'estimation a le bon ordre de grandeur mais dépasse la mesure d'environ 60 % : supposer chaque cylindre vidé d'un volume $C$ de gaz dans l'état $(T_C, p_C)$ reste un modèle grossier.

**Remarque sur la donnée** : le débit d'air mesuré n'est compatible qu'avec une cylindrée **totale** de 2,50 dm³. Avec cette lecture, la masse d'air admise par cycle, $\rho_B C$ avec $\rho_B = \frac{p_B}{rT_B} \approx 1{,}76\ \text{kg}\cdot\text{m}^{-3}$, donne $\rho_B C f_{\text{cycle}} \approx 161$ g/s, proche des 166,7 g/s mesurés, tandis que le calcul dans l'état $(T_C, p_C)$ ne donnerait que 70 g/s. C'est la masse admise, et non le volume des gaz chauds rejetés, qui fixe le débit.

### Q42
#### Solution
Premier principe ouvert appliqué à la turbine, adiabatique, avec $\Delta e_c \approx \Delta e_p \approx 0$ : la puissance reçue par les gaz vaut

$$P_T = q_g\,c_p\,(T_D - T_C)$$

Avec le débit mesuré $q_g = 176$ g/s (tableau 1), plus fiable que l'estimation de Q41 :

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

- **Problème 1 (détecteur de métaux)** : Maxwell-Faraday locale $\overrightarrow{\mathrm{rot}}\,\vec{E} = -\partial\vec{B}/\partial t$ et loi de Faraday $e = -\mathrm{d}\Phi/\mathrm{d}t$ ; seuls les conducteurs sont le siège de courants de Foucault. Circuit RLC série : équation canonique, $T = T_0/\sqrt{1-1/(4Q^2)}$, $T^2 = \frac{aC}{1-bC}$ avec $a = 4\pi^2 L$, $b = R'^2/(4L)$, $R_c' = 2\sqrt{L/C}$ ; régimes pseudo-périodique, critique et apériodique (courbes 3, 2 et 1 de la figure 4) ; mesures $L \approx 84$ mH et $r \approx 31\ \Omega$ par régressions affines (pente $2\sqrt{L}$, ordonnée $-(R_g+r)$, $R_g = 50\ \Omega$), validées par la courbe de résonance de la figure 6 ($f_0 \approx 510$ Hz). Oscillateur à résistance négative : $R_n = -R_2R_3/R_1$, oscillations entretenues pour $R_n = -(R+r)$, $\xi = \frac{R+r+R_n}{2}\sqrt{C/L}$, source d'énergie = alimentation de l'ALI. Détecteur : couplage mutuel $L' = L(1 - M^2/(LL_m))$, $\frac{\Delta f_d}{f_d} = \frac{M^2}{2LL_m}$ ; battement $v_X = \frac{K v_{d0}v_{r0}}{2}[\cos 2\pi(f_r+f_d)t + \cos 2\pi\Delta f\,t]$, filtre passe-bas de coupure $f_c \approx 1$ kHz $\ll f_r + f_d \approx 15$ kHz ; écart lu sur la figure 11 : Δf ≈ 200 Hz.
- **Problème 2 (turbocompresseur)** : cycle diesel ABCDEA en diagramme de Clapeyron (sens horaire = cycle moteur), $\eta = 1 + Q_f/Q_c$, limite de Carnot $\eta_C = 1 - T_f/T_c \approx 89\ \%$, rendement réel $\approx 14\ \%$ pour le moteur 4 cylindres. Gaz parfait $\rho = p/(rT)$ avec $r = R/M \approx 287\ \text{J}\cdot\text{kg}^{-1}\cdot\text{K}^{-1}$. Turbocompresseur : pressions/températures de référence $p_0 \approx 1013$ hPa, $T_0 \approx 288$ K ; $\pi_C \approx 2{,}12$, $T_{B,s} \approx 94\ °\text{C}$, $\eta_C \approx 0{,}70$ lu sur la carte (0,67 d'après le tableau 1), $P_C \approx 17{,}9$ kW, $\frac{\rho_B-\rho_A}{\rho_A} \approx +58\ \%$ ; échangeur d'efficacité $\varepsilon = 0{,}56$ : surface avant $S \approx 0{,}04$–$0{,}08\ \text{m}^2$ selon la vitesse. Turbine : débit estimé $q_g \approx 0{,}28$ kg/s (176 g/s mesurés), $P_T \approx -55$ kW (gaz cédent de la puissance), $\eta_{TC} \approx 32\ \%$ ; dynamique : $\frac{\mathrm{d}N}{\mathrm{d}t} + \frac{N}{\tau} = \frac{\Gamma_T - \Gamma_C}{J}$ avec $\tau = J/f$, $N(t) = \frac{\Gamma_T-\Gamma_C}{f}(1-e^{-t/\tau})$, condition $\Gamma_T > \Gamma_C$, intérêt des céramiques ($J$ divisé par 3, montée en régime plus rapide).
- **Limites** : les valeurs tirées des figures (Q8, Q10, Q21, Q37) sont des lectures graphiques, à la précision du tracé ; Q27 et Q41 dépendent de la lecture d'une donnée de l'énoncé (énergie par cylindre, cylindrée par cylindre), discutée dans la réponse.
