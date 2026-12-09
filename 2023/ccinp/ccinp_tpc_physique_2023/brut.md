# CCINP TPC — Physique 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Physique du concours CCINP, filière TPC, session 2023 (épreuve TPC2P, durée 4 h, calculatrices autorisées). Le sujet comporte **deux problèmes indépendants**, soit **54 questions** au total (Q1–Q54).

- **Problème 1 — Des oiseaux haut en couleur** (Q1–Q32) : optique géométrique (microscope : grandissement, grossissement commercial, limite de résolution angulaire), couleurs structurales (diffusion de Rayleigh, réseau plan par réflexion, lame à faces parallèles), puis modèle quantique de l'électron π dans le β-carotène (puits infini, inégalité de Heisenberg, niveaux quantifiés, longueur d'onde d'absorption et couleur perçue).
- **Problème 2 — Suspension de voiture** (Q33–Q54) : oscillateur harmonique amorti (équation, facteur de qualité, régimes, résonance), origine de la force d'amortissement (force de pression, écoulement de Poiseuille, force de viscosité), puis électromagnétisme (équation de Maxwell-flux, conservation du flux, principe de l'amortisseur rhéomagnétique).

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les photos et schémas (photos 3 et 7 avec mesures d'échelle, figure 16 des courbes de résonance, figures 1, 2, 4 à 8 et 12 à 19) sont des images sans texte. Pour les questions qui s'y appuient (Q9, Q19, Q43, Q44, Q52), la méthode est donnée et la réponse déductible du texte est indiquée, la limite étant signalée dans la revue ; aucune valeur numérique n'est inventée.

## Problème 1 — Partie I : Les couleurs structurales

Cette partie comporte trois sous-parties : I.1 « Le bleu de la perruche » (Q1–Q12, microscope puis diffusion de Rayleigh), I.2 « Du vert clair au violet pour le canard colvert » (Q13–Q17, réseau par réflexion) et I.3 « Le colibri aux mille couleurs » (Q18–Q20, lame à faces parallèles et résolution de problème).

### Q1
#### Solution
Pour qu'un œil emmétrope observe **sans fatigue**, l'image finale A2B2 doit être rejetée **à l'infini** en sortie de l'oculaire L2 (l'œil est alors au repos, réglé sur l'infini). L'image intermédiaire A1B1 doit donc se trouver dans le **plan focal objet de L2** : A1B1 est confondu avec le foyer objet F2 de l'oculaire (A1 en F2).

### Q2
#### Solution
Construction depuis l'extrémité B de l'objet :

- le rayon issu de B **parallèle à l'axe optique** traverse L1 en passant par le foyer image F1' de l'objectif ;
- le rayon issu de B et passant par le centre O1 de L1 **n'est pas dévié**.

Ces deux rayons émergents se coupent en B1, image de B par L1 ; A1 est l'image de A (même plan perpendiculaire à l'axe). Comme A1B1 est dans le plan focal objet de L2, les rayons issus de B1 émergent de L2 **parallèles entre eux** ; ils font avec l'axe un angle α', qui est le **diamètre angulaire de l'image finale** vue par l'œil placé derrière L2.

```
        B ──//──► │L1│ ──► F1' ──┐
        │        │  │           ▼ B1 ──► │L2│ ──► faisceau parallèle (angle α')
        A ──────► O1 ─────────►┘          │  │
        objet AB          A1B1 (plan de F2)  œil
```

### Q3
#### Solution
Relation de conjugaison avec origine aux foyers pour l'objectif L1 :

$$\overline{FA}\cdot\overline{F_1'A_1} = -f_1'^2$$

En dérivant cette relation (approximation de Gauss, petits objets), le grandissement transversal s'écrit :

$$\gamma_1 = \frac{\overline{A_1B_1}}{\overline{AB}} = -\frac{\overline{F_1'A_1}}{f_1'}$$

L'image intermédiaire étant en F2 (Q1) et l'intervalle optique valant Δ = F1'F2, on a $\overline{F_1'A_1} = \Delta$, d'où :

$$\boxed{\gamma_1 = -\frac{\Delta}{f_1'}}$$

### Q4
#### Solution
En sortie de L2, les rayons issus de B1 (situé au foyer objet F2) émergent parallèles et font avec l'axe l'angle α' tel que, en petits angles :

$$\alpha' \simeq \frac{\lvert\overline{A_1B_1}\rvert}{f_2'} = \frac{\lvert\gamma_1\rvert\, h}{f_2'}$$

$$\boxed{\alpha' = \frac{\Delta\, h}{f_1'\, f_2'}}$$

### Q5
#### Solution
Le point objet correspondant à d_m est le **punctum proximum (PP)** ; celui correspondant à d_M est le **punctum remotum (PR)**. Pour un œil emmétrope :

$$\boxed{d_m \approx 25\ \text{cm}}$$

$$\boxed{d_M = +\infty}$$

### Q6
#### Solution
En petits angles, le diamètre angulaire de l'objet AB vu à l'œil nu depuis la distance d_m est :

$$\boxed{\alpha \simeq \tan\alpha = \frac{h}{d_m}}$$

### Q7
#### Solution
Par définition du grossissement commercial :

$$G_C = \frac{\alpha'}{\alpha}$$

Avec les résultats de Q4 et Q6 (α' = Δh/(f1'f2') et α = h/d_m) :

$$\boxed{G_C = \frac{d_m\,\Delta}{f_1'\, f_2'}}$$

Application numérique avec d_m = 25 cm = 0,25 m, Δ = 16 cm = 0,16 m, f1' = 1,2 cm = 1,2×10⁻² m, f2' = 2,0 cm = 2,0×10⁻² m :

$$\boxed{G_C = \frac{0{,}25 \times 0{,}16}{1{,}2\times10^{-2} \times 2{,}0\times10^{-2}} \approx 1{,}7\times10^{2}}$$

(soit environ 167, sans unité).

### Q8
#### Solution
L'œil distingue deux images si leur séparation angulaire est supérieure à ε = 1'. Au travers du microscope, une séparation angulaire α' de l'image finale correspond à une séparation angulaire α = α'/G_C sur l'objet. La distance angulaire minimale sur l'objet, α_m, vérifie donc α_m·G_C = ε :

$$\alpha_m = \frac{\varepsilon}{G_C}$$

Avec ε = 1' = π/10800 rad ≈ 2,91×10⁻⁴ rad et G_C ≈ 167 :

$$\boxed{\alpha_m = \frac{2{,}91\times10^{-4}}{167} \approx 1{,}7\times10^{-6}\ \text{rad} \ \approx 0{,}36'' }$$

### Q9
#### Solution
**Méthode** : mesurer à la règle sur la photo 3 la distance entre deux crochets voisins situés au bout des barbules, puis convertir cette distance à l'aide de l'échelle de la photo (barre d'échelle) ou du grandissement du dispositif d'imagerie. La photo 3 étant une image sans texte extrait, **aucune valeur numérique n'est déductible de la couche texte seule** ; on note d_c la distance mesurée (limite signalée dans la revue).

### Q10
#### Solution
Deux points de l'objet, vus à l'œil nu depuis la distance d_m = 25 cm, sont distingués si leur distance d vérifie d ≥ ε·d_m :

$$d_{œil} = \varepsilon\, d_m = 2{,}91\times10^{-4} \times 0{,}25 \approx 7{,}3\times10^{-5}\ \text{m} \approx 73\ \mu\text{m}$$

Au travers du microscope, la limite objet vaut α_m·d_m = ε·d_m/G_C :

$$d_{micro} = \frac{7{,}3\times10^{-5}}{167} \approx 4{,}4\times10^{-7}\ \text{m} \approx 0{,}44\ \mu\text{m}$$

**Conclusion** : avec le microscope, la limite de résolution sur l'objet (~0,44 μm) est très inférieure à la distance entre crochets mesurée en Q9 : **les crochets sont distingués avec le microscope**. À l'œil nu, ils ne le sont que si d_c > 73 μm ; la mesure sur la photo 3 (image non lisible ici) tranche — si d_c < 73 μm, ils ne sont **pas** distinguables directement (limite signalée dans la revue).

### Q11
#### Solution
La puissance diffusée par une microgranule vaut P = αω⁴ : elle croît très vite avec la pulsation. En lumière blanche, les radiations de **grande fréquence (bleu, violet) sont beaucoup plus diffusées** que les rouges. Le plumage apparaît donc **bleu** en lumière diffusée. Les radiations non diffusées sont **transmises** à travers la barbe et sont **absorbées par la couche de mélanine noire** située en dessous (figure 4), ce qui évite qu'une lumière complémentaire ne masque le bleu diffusé.

### Q12
#### Solution
En transmission, le faisceau transmis est appauvri en hautes fréquences optiques (bleu/violet diffusés latéralement) et conserve les basses fréquences (rouge/orange). Par analogie avec un **filtre passe-bas électronique** (qui laisse passer les basses fréquences et atténue les hautes — de même qu'un mur transmet les basses fréquences sonores et arrête les aiguës), la première épaisseur de la barbe se comporte comme un **filtre passe-bas en transmission**.

### Q13
#### Solution
Les microlamelles sont des petits miroirs séparés par de la mélanine **absorbante** : la lumière sélectionnée est la lumière **réfléchie** par les lamelles successives. La structure constitue donc un **réseau plan par réflexion** (figure 6b).

### Q14
#### Solution
Pour un réseau plan par transmission, de pas a, éclairé sous l'incidence θ0 et observé dans la direction θ (angles repérés par rapport à la normale au réseau, dans le même sens positif), la différence de marche entre les rayons passant par deux traits voisins O_n et O_{n+1} est :

$$\boxed{\delta(M) = a\,(\sin\theta - \sin\theta_0)}$$

### Q15
#### Solution
Les interférences sont totalement constructives lorsque la différence de marche est un multiple entier de la longueur d'onde :

$$\boxed{\delta(M) = k\,\lambda_0}$$

avec $k \in \mathbb{Z}$.

### Q16
#### Solution
En réflexion, le rayon incident et le rayon réfléchi sont situés **du même côté de la normale** : les chemins s'ajoutent, et la différence de marche entre deux traits voisins vaut δ = a(sin θ_k + sin θ_0). Les maxima d'intensité lumineuse sont donc donnés par :

$$\boxed{\sin\theta_k + \sin\theta_0 = k\,\frac{\lambda_0}{a}}$$

avec $k \in \mathbb{Z}$.

### Q17
#### Solution
En incidence normale, θ0 = 0, la condition du réseau par réflexion devient :

$$\sin\theta_k = k\,\frac{\lambda_0}{a}$$

- ordre k = 0 : θ = 0, direction de la réflexion spéculaire vers le Soleil — aucun observateur ne s'y trouve ;
- |k| ≥ 2 : λ0 = a sinθ/|k| ≤ a/2 = 0,28 μm = 280 nm < 380 nm : ultraviolet, invisible.

Il ne reste que les **ordres k = ±1**, soit λ0 = a sinθ. Avec a = 0,56 μm :

- observateur A (θ = 45°) : λ = 0,56×sin45° ≈ 0,396 μm = 396 nm → **violet** (380–450 nm) ;
- observateur B (θ = 90°) : λ = 0,56×sin90° = 0,56 μm = 560 nm → **vert** (500–580 nm).

$$\boxed{\lambda_A \approx 396\ \text{nm}}$$

(violet, 380–450 nm), et :

$$\boxed{\lambda_B = 560\ \text{nm}}$$

(vert, 500–580 nm).

**Commentaire** : la tête du canard colvert apparaît verte ou violette selon la direction d'observation — c'est l'iridescence de la photo 4.

### Q18
#### Solution
La microlamelle est modélisée par une lame d'air (indice 1) d'épaisseur e, à faces parallèles, éclairée sous l'incidence i. Deux rayons issus de S (à l'infini) parviennent en M (à l'infini) : le rayon 1 se réfléchit sur la face d'entrée (point A), le rayon 2 pénètre dans la lame, se réfléchit sur la face de sortie (point C) et ressort, parallèle au rayon 1. Avec r l'angle réfracté (ici r = i puisque la lame et le milieu ambiant ont même indice), le rayon 2 parcourt AB + BC = 2e/cos r dans la lame, tandis que le rayon 1 parcourt le supplément AD = AC sin i = 2e tan r sin i dans l'air. La différence de marche vaut :

$$\delta(M) = (AB+BC) - AD = \frac{2e}{\cos i} - 2e\tan i\,\sin i$$

$$\boxed{\delta(M) = 2e\cos i}$$

### Q19
#### Solution
**Méthode** : sur la photo 7, dont le grandissement est ×6000, mesurer l'épaisseur d'une microlamelle (en moyennant sur plusieurs lamelles pour réduire l'erreur de lecture), puis diviser par 6000 :

$$e = \frac{\text{épaisseur mesurée sur la photo}}{6000}$$

La photo 7 étant une image sans texte extrait, **aucune valeur numérique n'est déductible de la couche texte seule** (limite signalée dans la revue).

### Q20
#### Solution
Résolution de problème, en combinant bilan énergétique et condition d'interférence.

**Énergie.** L'alimentation procure E_j ≈ 10 kcal = 10 × 4,18×10³ J ≈ 4,2×10⁴ J par jour. La rotation de la tête nécessite E = 10⁻⁵ E_j :

$$E = 10^{-5} \times 4{,}18\times10^{4} \approx 0{,}42\ \text{J}$$

**Mécanique.** Le couple Γ = 0,01×10⁻³ N·m = 10⁻⁵ N·m délivré pendant une rotation à la vitesse Ω développe la puissance P = Γ·Ω. Pendant un balayage angulaire Δi durant le temps Δt (Δi = ΩΔt), le travail du couple vaut W = ΓΔi.

**Optique (ordre p = 1).** D'après Q18, la longueur d'onde réfléchie vaut λ = 2e cos i (avec e mesurée en Q19). Lors de la rotation de la tête, l'angle d'incidence i varie et la couleur balayée passe du rouge (λ_R ≈ 620–780 nm) au bleu (λ_B ≈ 450–500 nm) lorsque i passe de i_R = arccos(λ_R/2e) à i_B = arccos(λ_B/2e) ; l'angle balayé est Δi = i_B − i_R (quelques dizaines de degrés, soit ~0,5 rad pour e ~ 0,4 μm, λ_R ≈ 700 nm, λ_B ≈ 475 nm).

**Bilan.** Le travail mécanique du couple pendant ce balayage vaut W = ΓΔi ≈ 10⁻⁵ × 0,5 ≈ 5×10⁻⁶ J, très inférieur à l'énergie disponible E ≈ 0,42 J : le geste est largement faisable énergétiquement. Le temps de passage du rouge au bleu est Δt = Δi/Ω = Δi·Γ/P. En estimant la puissance que le colibri peut investir dans le geste par sa puissance métabolique moyenne P ≈ E_j/86400 s ≈ 0,48 W, on obtient Ω = P/Γ ≈ 4,8×10⁴ rad/s, d'où :

$$\boxed{\Delta t = \frac{\Delta i}{\Omega} \approx \frac{0{,}5}{4{,}8\times10^{4}} \approx 10^{-5}\ \text{s}}$$

Même en n'investissant qu'une faible fraction de cette puissance (par exemple P = 5×10⁻⁵ W, soit ~10⁻⁴ de la puissance moyenne, pour Δt = 0,1 s), le changement de couleur intervient en **une fraction de seconde**, ce qui est cohérent avec l'observation du colibri (le plumage passe du rouge rubis au bleu cuivré « en une fraction de seconde »).

## Problème 1 — Partie II : Les couleurs pigmentaires

Le flamant rose doit sa couleur au pigment caroténoïde (β-carotène) de son alimentation ; on modélise l'électron π de cette molécule par une particule dans un puits infini.

### Q21
#### Solution
La molécule de β-carotène C₄₀H₅₆ comporte **11 doubles liaisons C=C conjuguées**, soit 2 électrons π par double liaison :

$$\boxed{N = 22\ \text{électrons } \pi}$$

### Q22
#### Solution
La chaîne conjuguée comporte 22 atomes de carbone, donc 21 intervalles C–C de 0,14 nm. La longueur sur laquelle les électrons π sont libres de se déplacer est :

$$\boxed{L = 21 \times 0{,}14\ \text{nm} \approx 2{,}94\ \text{nm} \approx 2{,}9\ \text{nm}}$$

### Q23
#### Solution
Au fond du puits infini, l'énergie de l'électron est purement cinétique :

$$\boxed{E = \frac{p_x^2}{2m_e}}$$

### Q24
#### Solution
L'énergie moyenne minimale fait intervenir l'indétermination quantique sur la quantité de mouvement :

$$\boxed{E \gtrsim \frac{(\Delta p_x)^2}{2m_e}}$$

### Q25
#### Solution
L'électron est confiné dans le puits de largeur L, donc Δx ≲ L. L'inégalité de Heisenberg Δx·Δp_x ≳ ℏ donne Δp_x ≳ ℏ/Δx. En reportant dans Q24 :

$$\boxed{E \gtrsim \frac{\hbar^2}{2m_e\,(\Delta x)^2}}$$

### Q26
#### Solution
Classiquement, la particule peut être **au repos au fond du puits** : E_min = 0. Pour une particule quantique, le confinement impose Δp_x > 0, donc une **énergie cinétique minimale non nulle** : E_min > 0 (énergie de confinement) — c'est une conséquence purement quantique du confinement.

### Q27
#### Solution
Pour une corde vibrante fixée à ses deux extrémités, la longueur L contient un nombre entier de demi-longueurs d'onde :

$$L = n\,\frac{\lambda}{2}$$

$$\lambda = \frac{2L}{n}$$

avec $n \in \mathbb{N}^*$.

La longueur d'onde associée à l'électron π est donc **quantifiée** (n entier > 0).

### Q28
#### Solution
Relation de Louis de Broglie p = h/λ avec λ = 2L/n :

$$p = \frac{nh}{2L}$$

L'énergie cinétique de l'électron est alors quantifiée :

$$E_n = \frac{p^2}{2m_e} = \frac{n^2 h^2}{8m_e L^2} = \frac{n^2\pi^2\hbar^2}{2m_e L^2}$$

$$\boxed{E_n = \frac{n^2\pi^2\hbar^2}{2m_e L^2}}$$

avec $n \in \mathbb{N}^*$.

### Q29
#### Solution
Les N = 22 électrons π se placent à raison de **2 par niveau** (spin ↑ et ↓) dans l'état fondamental : les **11 premiers niveaux** (n = 1 à 11) sont occupés, chacun par 2 électrons (diagramme : E_n ∝ n², niveaux remplis jusqu'à n = 11). La transition électronique de plus basse énergie possible est celle du **dernier niveau occupé vers le premier niveau vide**, soit n = 11 → n = 12 :

$$\Delta E = E_{12} - E_{11} = \frac{(12^2 - 11^2)\,\pi^2\hbar^2}{2m_e L^2} = \frac{23\,\pi^2\hbar^2}{2m_e L^2}$$

### Q30
#### Solution
Le photon susceptible d'être absorbé vérifie hc/λ = ΔE, donc :

$$\boxed{\lambda = \frac{hc}{\Delta E} = \frac{8\,m_e c\, L^2}{23\,h}}$$

### Q31
#### Solution
Application numérique avec L = 2,94×10⁻⁹ m, m_e = 9,1×10⁻³¹ kg, c = 3,0×10⁸ m/s, h = 6,6×10⁻³⁴ J·s :

$$\lambda = \frac{8 \times 9{,}1\times10^{-31} \times 3{,}0\times10^{8} \times (2{,}94\times10^{-9})^2}{23 \times 6{,}6\times10^{-34}} \approx 1{,}2\times10^{-6}\ \text{m} \approx 1{,}2\ \mu\text{m}$$

$$\boxed{\lambda \approx 1{,}2\ \mu\text{m} :\ \text{domaine infrarouge}}$$

**Ce n'est pas cohérent** avec le spectre d'absorbance de la figure 9 (bandes à 400–500 nm, c'est-à-dire le bleu) : le modèle du puits infini de largeur L = 2,94 nm est trop grossier.

### Q32
#### Solution
Avec la longueur corrigée L_cor = 1,8 nm (λ ∝ L²) :

$$\lambda_{cor} = \frac{8\,m_e c\, L_{cor}^2}{23\,h} = \frac{8 \times 9{,}1\times10^{-31} \times 3{,}0\times10^{8} \times (1{,}8\times10^{-9})^2}{23 \times 6{,}6\times10^{-34}} \approx 4{,}7\times10^{-7}\ \text{m}$$

$$\boxed{\lambda_{cor} \approx 470\ \text{nm} :\ \text{bleu (450–500 nm), cohérent avec la figure 9}}$$

**Interprétation** : le pigment caroténoïde absorbe le bleu/violet (400–500 nm) ; la lumière non absorbée, de couleur complémentaire (orange-rouge), est transmise ou diffusée : les flamants apparaissent **roses**.

## Problème 2 — Suspension de voiture

### Q33
#### Solution
Exemple de référentiel galiléen : le **référentiel terrestre** (du laboratoire), galiléen pendant la durée de l'expérience car la rotation de la Terre y est négligeable. Deux référentiels galiléens sont en **translation rectiligne uniforme l'un par rapport à l'autre** (leur vecteur vitesse relative est constant) : les lois de la mécanique y ont la même forme.

### Q34
#### Solution
Le véhicule repose de façon équivalente sur quatre amortisseurs identiques :

$$\boxed{m = \frac{M}{4}}$$

## Problème 2 — Partie I : Suspension passive

### Q35
#### Solution
À l'équilibre, la tension du ressort compense le poids :

$$k\,(\ell_{éq} - \ell_0) = mg$$

$$\boxed{\ell_{éq} = \ell_0 + \frac{mg}{k}}$$

### Q36
#### Solution
En notant z = ℓ − ℓ_éq le déplacement depuis l'équilibre, le PFD s'écrit m z̈ = −kz, soit z̈ + (k/m)z = 0 :

$$\boxed{\omega_0 = \sqrt{\frac{k}{m}}}$$

**Analyse dimensionnelle** : [k] = N/m = kg·s⁻², donc [k/m] = s⁻² et [ω0] = s⁻¹ = rad/s, conforme à une pulsation.

### Q37
#### Solution
En **parallèle**, les deux ressorts ont le **même allongement** x ; les forces qu'ils exercent s'ajoutent :

$$F = k_1 x + k_2 x = (k_1 + k_2)\,x$$

La constante de raideur équivalente est donc :

$$\boxed{k_p = k_1 + k_2}$$

### Q38
#### Solution
Les quatre amortisseurs identiques sont en parallèle pour le véhicule entier (chacun supporte m = M/4) :

$$\boxed{k_v = 4k}$$

### Q39
#### Solution
La pulsation propre de la voiture vaut Ω0 = √(k_v/M). Avec k_v = 4k et m = M/4 :

$$\Omega_0 = \sqrt{\frac{4k}{M}} = \sqrt{\frac{k}{M/4}} = \sqrt{\frac{k}{m}}$$

$$\boxed{\Omega_0 = \omega_0}$$

### Q40
#### Solution
PFD sur la masse m : m z̈(t) = mg − k(ℓ−ℓ0) − h ż(t). Avec z = ℓ − ℓ0 + mg/k (position repérée depuis l'équilibre), on a mg − k(ℓ−ℓ0) = −kz, d'où :

$$m\,\ddot{z} + h\,\dot{z} + k\,z = 0$$

$$\boxed{\ddot{z} + \frac{\omega_0}{Q}\,\dot{z} + \omega_0^2\, z = 0}$$

avec, par identification :

$$\boxed{\omega_0 = \sqrt{\frac{k}{m}}}$$

$$\boxed{Q = \frac{m\omega_0}{h} = \frac{\sqrt{km}}{h}}$$

### Q41
#### Solution
Le régime critique (retour le plus rapide sans oscillation) correspond au discriminant nul, soit Q = 1/2. Avec Q = √(km)/h :

$$\sqrt{k_c m} = \frac{h}{2}$$

$$\boxed{k_c = \frac{h^2}{4m}}$$

### Q42
#### Solution
En chargeant le véhicule, la masse m supportée par chaque amortisseur **augmente**, donc Q = √(km)/h augmente (k et h fixés). Le régime devient **pseudopériodique** dès que Q > 1/2, c'est-à-dire dès que :

$$\boxed{m > \frac{h^2}{4k}}$$

**Oui**, il existe un risque de passer en régime pseudopériodique si l'on charge trop le véhicule (masse totale M > h²/k).

### Q43
#### Solution
Sur les courbes de résonance de la figure 16 (image non lisible en texte) :

- **abscisses** : la fréquence f de l'excitation sinusoïdale (ou la pulsation ω = 2πf) ;
- **ordonnées** : l'amplitude des oscillations obtenues (déplacement maximal z_max, en m), une courbe par valeur de la masse m.

### Q44
#### Solution
La fréquence de résonance est voisine de ω0 = √(k/m) : **plus m est grande, plus le pic est situé à basse fréquence**. L'amplitude à la résonance, Z_max ≈ f0√m/(h√k), **croît avec m**. La courbe correspondant à la **masse la plus élevée** est donc celle dont le pic de résonance est **le plus haut et situé à la plus basse fréquence** (figure 16 étant une image, cette caractérisation remplace la lecture directe ; limite signalée dans la revue).

## Problème 2 — Partie II : Origine de la force de l'amortisseur

### Q45
#### Solution
Si le piston se déplace vers la droite (v > 0), la cavité de droite est comprimée et celle de gauche détendue : P2 > P1, donc ΔP = P1 − P2 < 0. v et ΔP sont de signes contraires :

$$\boxed{\alpha < 0}$$

### Q46
#### Solution
La force de pression sur le piston vaut $\vec{F}_p = \Delta P\, S\, \vec{e_z}$. Avec v = αΔP, on a ΔP = v/α, donc :

$$\vec{F}_p = \frac{S}{\alpha}\, v\, \vec{e_z}$$

Comme α < 0 (Q45), on peut écrire :

$$\boxed{\vec{F}_p = -h_1\, v\, \vec{e_z}}$$

avec $h_1 = -S/\alpha > 0$ (puisque $\alpha < 0$).

### Q47
#### Solution
L'écoulement est incompressible et stationnaire, dans un cylindre supposé de grande dimension selon z et à géométrie cylindrique. Par invariance par translation selon z, par rotation autour de l'axe (symétrie cylindrique) et par incompressibilité, le champ des vitesses ne dépend que de la coordonnée radiale r :

$$\boxed{\vec{v}_f = v_f(r)\, \vec{e_z}}$$

### Q48
#### Solution
Deuxième loi de Newton appliquée au cylindre de fluide de rayon r et de longueur L (quantité de mouvement $\vec{p}$) : la résultante des forces de pression latérales est nulle ; les pressions aux deux extrémités donnent $(P_1 - P_2)\pi r^2\, \vec{e_z} = \Delta P\, \pi r^2\, \vec{e_z}$ ; la force de viscosité sur la surface latérale S_lat = 2πrL vaut $\eta\, (dv_f/dr)\, S_{lat}\, \vec{e_z}$. D'où :

$$\boxed{\vec{p}(t+dt) - \vec{p}(t) = \left[\Delta P\,\pi r^2 + \eta\, 2\pi r L\, \frac{dv_f}{dr}\right] dt\, \vec{e_z}}$$

### Q49
#### Solution
Bilan de quantité de mouvement sur le système fermé (volume 1 + volume commun à t ; volume 2 + volume commun à t+dt) : en régime stationnaire, le profil de vitesse est le même en tout point à chaque instant, donc les volumes 1 et 2, de même géométrie et de même profil, ont la même quantité de mouvement, et le volume commun inchangé : 

$$\vec{p}(t+dt) - \vec{p}(t) = \vec{0}$$

En combinant avec Q48 :

$$\Delta P\,\pi r^2 + \eta\, 2\pi r L\, \frac{dv_f}{dr} = 0$$

$$\boxed{\frac{dv_f}{dr} = -\frac{\Delta P}{2\eta L}\, r}$$

### Q50
#### Solution
D'après (2) : $(dv_f/dr)_{r_1} = -\Delta P\, r_1/(2\eta L)$ et $(dv_f/dr)_{r_2} = -\Delta P\, r_2/(2\eta L)$. En injectant dans (3) :

$$\vec{F}_v = \eta\left(-\frac{\Delta P\, r_1}{2\eta L}\right) 2\pi r_1 L\, \vec{e_z} - \eta\left(-\frac{\Delta P\, r_2}{2\eta L}\right) 2\pi r_2 L\, \vec{e_z} = \Delta P\,\pi\,(r_2^2 - r_1^2)\, \vec{e_z}$$

Avec (1), ΔP = v/α, donc :

$$\boxed{\vec{F}_v = -h_2\, v\, \vec{e_z}}$$

avec :

$$h_2 = \frac{\pi\,(r_2^2 - r_1^2)}{\lvert\alpha\rvert} > 0$$

La force de viscosité est bien proportionnelle à la vitesse du piston.

## Problème 2 — Partie III : Suspension active

### Q51
#### Solution
L'équation locale de Maxwell-flux (Maxwell-Thomson) s'écrit :

$$\boxed{\frac{\partial \vec{B}}{\partial t} = -\overrightarrow{\mathrm{rot}}\, \vec{E}}$$

En prenant la divergence des deux membres (div rot = 0) : ∂(div B)/∂t = 0, donc div B ne dépend pas du temps. Comme div B = 0, on en déduit que **le flux de $\vec{B}$ à travers toute surface fermée est nul à chaque instant** : le flux magnétique est **conservatif**.

### Q52
#### Solution
Les lignes de champ sortant de la bobine sont entièrement contenues dans le canal annulaire (entre r1 et r2). Les **fortes variations du champ magnétique** sont localisées là où les lignes de champ se resserrent et se « coudent » pour passer de l'intérieur de la bobine au canal : **aux deux extrémités de la bobine** (bords supérieur et inférieur du piston), là où le flux franchit les sections de passage de la bobine (rayon r1) au canal (rayon extérieur r2), c'est-à-dire où B passe de B_int à B_c — ce sont les zones de fort gradient de B.

### Q53
#### Solution
Par conservation du flux magnétique (Q51), le flux sortant de la bobine se retrouve intégralement dans le canal. À travers une section droite de la bobine : Φ = |B_int|·π r1². À travers le canal : Φ = B_c·π(r2² − r1²). D'où :

$$\lvert B_{int}\rvert\, \pi r_1^2 = B_c\, \pi\,(r_2^2 - r_1^2)$$

$$\boxed{B_c = \frac{r_1^2}{r_2^2 - r_1^2}\, B_{int}}$$

(avec $\vec{B}_{int} = -K n i\, \vec{e_z}$, le champ dans le canal a la même direction : $\vec{B}_c = -\dfrac{r_1^2}{r_2^2 - r_1^2}\, K n i\, \vec{e_z}$.)

### Q54
#### Solution
Le courant i dans la bobine crée le champ B_int, donc le champ B_c dans le canal (Q53) : **plus i est intense, plus B_c est fort**. Les particules ferromagnétiques du fluide, assimilables à des dipôles magnétiques de moment $\vec{m}$, s'orientent suivant les lignes de champ et subissent la force $\vec{F}_m = \vec{m}\cdot\overrightarrow{\mathrm{grad}}\, B$, qui les attire vers les zones de fort gradient (extrémités de la bobine, entrées du canal) : elles s'y accumulent, s'alignent en chaînes et **freinent l'écoulement du fluide dans le canal**. La viscosité apparente du fluide, donc le coefficient d'amortissement h, augmente avec i. **En contrôlant le courant i, on règle électriquement la force d'amortissement** : c'est le principe de l'amortisseur rhéomagnétique (suspension active).

## Bilan

- **Problème 1 (couleurs des oiseaux)** : microscope — image intermédiaire dans le plan focal objet de l'oculaire, γ1 = −Δ/f1', G_C = d_mΔ/(f1'f2') ≈ 167, limite de résolution α_m = ε/G_C ≈ 1,7×10⁻⁶ rad ; diffusion de Rayleigh P = αω⁴ (le bleu est diffusé, le transmis est filtré passe-bas et absorbé par la mélanine) ; réseau par réflexion : sinθ_k + sinθ0 = kλ0/a, colvert : 396 nm (violet) à 45° et 560 nm (vert) à 90° pour a = 0,56 μm ; lame à faces parallèles : δ = 2e cos i ; modèle quantique de l'électron π : E_n = n²π²ℏ²/(2m_eL²), 22 électrons → HOMO n = 11, LUMO n = 12, λ = 8m_ecL²/(23h) ≈ 1,2 μm (IR, non cohérent) puis λ_cor ≈ 470 nm (bleu) avec L_cor = 1,8 nm — le caroténoïde absorbe le bleu, le flamant paraît rose.
- **Problème 2 (suspension)** : oscillateur amorti z̈ + (ω0/Q)ż + ω0²z = 0 avec ω0 = √(k/m), Q = √(km)/h ; régime critique Q = 1/2, k_c = h²/(4m) ; chargement → m augmente → risque pseudopériodique si m > h²/(4k) ; résonance : pic d'autant plus bas et haut que m est grande ; force d'amortissement = force de pression (h1 = −S/α, α < 0) + force de viscosité de Poiseuille (h2 = π(r2²−r1²)/|α|) ; Maxwell-flux : ∂B/∂t = −rot E → flux de B conservatif ; B_c = r1²B_int/(r2²−r1²) ; l'amortisseur rhéomagnétique règle h par le courant i via l'alignement des particules ferromagnétiques dans le canal.
- **Limites** : questions appuyées sur des images non OCRisées (photos 3 et 7 pour les mesures d'échelle de Q9 et Q19, figure 16 pour Q43–Q44, schémas pour Q2, Q52) → méthodes données, réponses déductibles du texte, valeurs de lecture non inventées et signalées dans la revue.
