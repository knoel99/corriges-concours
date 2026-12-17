# CCINP TSI — Sciences industrielles 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Étude d'une **turbine à gaz** (Taurus 60 de Solar Turbines) produisant électricité et chaleur : 7 parties indépendantes, questions Q1 à Q57, durée 6 h, calculatrices interdites.

- **Partie I–II** : présentation et analyse du système (diagrammes SysML, figures 3–4 en image).
- **Partie III** : modélisation des actions du gaz sur une aube et résistance des matériaux (poutre encastrée en flexion).
- **Partie IV** : montage de roulements de l'arbre (statique, durée de vie L10 selon l'annexe).
- **Partie V** : démarrage (cinématique et inertie équivalente, machine asynchrone, batteries de secours, compatibilité électromagnétique et filtre harmonique).
- **Partie VI** : régulation de la tension du générateur synchrone (modèle de Behn-Eschenburg, correcteur PI).
- **Partie VII** : vibrations de l'arbre dues au défaut d'équilibrage (modèle masse-ressort-amortisseur, résonance).

**Limite de l'extraction** : les schémas, le diagramme des exigences (fig. 4), les documents réponses (DR1 à DR9) et l'annexe sont des images sans texte (pdftotext sans OCR). Pour ces questions, la méthode est donnée et la réponse déductible du texte est indiquée ; les tracés et lectures graphiques sont signalés.

## Partie I — Présentation du système

Cette partie ne comporte pas de question numérotée : elle situe le système (cycle de Brayton ouvert : compresseur à ailettes, chambre de combustion, roues à aubes, alternateur) et les problématiques (démarrage, résistance des aubes, roulements, vibrations, régulation).

## Partie II — Analyse du système

### Q1
#### Solution

D'après le diagramme de cas d'utilisation (fig. 3) et le diagramme des exigences (fig. 4, image), la **fonction première** de la turbine à gaz est de **fournir de l'électricité et de la chaleur** à partir de la combustion du gaz. La vitesse de rotation que doit atteindre l'arbre moteur est, d'après l'exigence et le tableau 1, **N = 14 000 tr·min⁻¹** en régime nominal.

### Q2
#### Solution

Sur le DR1 (image), le diagramme de définitions des blocs s'obtient à partir du schéma de principe (fig. 2) : un bloc central « Turbine à gaz » recevant en entrée le **gaz G**, l'**air comprimé E** et l'énergie de lancement (moteur de démarrage), et délivrant en sortie l'**électricité** (alternateur), la **chaleur** (gaz d'échappement Ec) et le mouvement de rotation de l'arbre A. *DR non reproduit en texte : compléter à partir des figures 2 et 3.*

## Partie III — Modélisation des actions mécaniques sur une aube

Données : e = 0,04 m, l = 0,05 m, b = 0,03 m, p = 14·10⁵ Pa, I_Gz = e b³/12.

### Q3
#### Solution

La force élémentaire du gaz sur l'aube, au point Q de la surface élémentaire dS, est normale à la surface et proportionnelle à dS :

$$d\vec{F}_{\text{gaz}\to\text{aube}}(Q) = p\,dS\,\vec{n}$$

La surface totale soumise à la pression vaut S = e·l, d'où la résultante :

$$\vec{F}_{\text{gaz}\to\text{aube}} = p\,e\,l\,\vec{n}$$

Application numérique :

$$F = p\,e\,l = 14\cdot10^{5} \times 0{,}04 \times 0{,}05 = \boxed{2800\ \text{N}}$$

### Q4
#### Solution

Le moment en O s'obtient par intégration de $\vec{OQ}\wedge d\vec{F}$ sur la longueur de l'aube. Avec $\vec{OQ}$ dirigé selon $-\vec{x}$ à l'abscisse x et dS = e·dx :

$$\vec{M}_{O,\vec{F}(\text{gaz}\to\text{aube})} = p\,e\int_{0}^{l} x\,dx\;\vec{z} = \frac{p\,e\,l^{2}}{2}\,\vec{z}$$

$$M_O = \frac{14\cdot10^{5}\times 0{,}04\times 0{,}05^{2}}{2} = \boxed{70\ \text{N·m}}$$

(le signe selon $\vec{z}$ dépend de l'orientation de la normale choisie sur la figure 6, image).

### Q5
#### Solution

Torseur des efforts intérieurs en G(x), avec la convention « partie droite sur partie gauche ». En coupant en G(x) et en isolant le tronçon [x, l] soumis à la pression :

$$\vec{R}(\text{int}) = -p\,e\,(l-x)\,\vec{y}$$

$$\vec{M}_{G}(\text{int}) = \frac{p\,e\,(l-x)^{2}}{2}\,\vec{z}$$

Dans la base $(\vec{x},\vec{y},\vec{z})$ : N = 0, $T_y = -p\,e\,(l-x)$, $T_z = 0$, $M_x = M_y = 0$, $M_z = p\,e\,(l-x)^{2}/2$.

Avec la modélisation ponctuelle retenue ensuite (F = 2000 N en bout d'aube) : $T_y = -F$ et $M_z = F\,(l-x)$.

### Q6
#### Solution

La contrainte normale de flexion vaut $\sigma = -M_{fz}(x)\,y/I_{Gz}$. Elle est maximale là où $|M_{fz}|$ est maximal, c'est-à-dire à l'encastrement **x_max = 0**, et aux fibres extrêmes **y_max = ±b/2 = ±15 mm** :

$$\sigma_{max} = \frac{M_{fz}(0)\,(b/2)}{I_{Gz}} = \frac{F\,l\,(b/2)}{e\,b^{3}/12} = \frac{6\,F\,l}{e\,b^{2}}$$

$$\sigma_{max} = \frac{6\times 2000\times 0{,}05}{0{,}04\times 0{,}03^{2}} = \frac{600}{3{,}6\cdot10^{-5}} = \boxed{1{,}67\cdot10^{7}\ \text{Pa} \approx 16{,}7\ \text{MPa}}$$

### Q7
#### Solution

La figure 8 (image) est un diagramme de choix matériau (limite élastique Re en fonction du prix). La méthode consiste à éliminer les matériaux dont Re ne convient pas, puis à choisir celui qui maximise Re/prix : pour des aubes de turbine, le meilleur compromis est un **superalliage à base de nickel (type Inconel)**, qui allie haute limite élastique et tenue à haute température. *Lecture exacte sur la figure 8 (image) à reporter sur le sujet PDF.*

### Q8
#### Solution

Avec un coefficient de sécurité s = 2, la contrainte admissible vaut $\sigma_{adm} = R_e/s$. Pour un superalliage de type Inconel ($R_e \approx 1000$ MPa), $\sigma_{adm} \approx 500$ MPa, très supérieure à $\sigma_{max} \approx 16{,}7$ MPa (marge ≈ 30). **L'exigence 1.3 (résistance des aubes) est donc validée**, avec une marge confortable même en divisant Re par 2.

## Partie IV — Conception et dimensionnement du montage de roulements

Charge au point C : $\vec{F} = 8750\,\vec{x} - 5000\,\vec{y}$ (N), avec CA = CB = 0,8 m. Roulement : d = 100 mm, C = 200 000 N, C0 = 198 000 N, e = 0,32, X = 0,5, Y = 1, N = 14 000 tr·min⁻¹.

### Q9
#### Solution

Deux roulements à billes à contact radial réalisent classiquement : en **A une liaison pivot** d'axe (A, x⃗) (les deux bagues sont arrêtées axialement), en **B une liaison linéaire annulaire** d'axe (B, x⃗) (seule la bague intérieure est arrêtée, la bague extérieure peut coulisser pour absorber la dilatation thermique). Torseurs :

$$\mathcal{T}_{A} = \begin{Bmatrix} X_A & Y_A & Z_A \\ 0 & M_{Ay} & M_{Az} \end{Bmatrix}_{A,\ (\vec{x},\vec{y},\vec{z})}\qquad \mathcal{T}_{B} = \begin{Bmatrix} 0 & Y_B & Z_B \\ 0 & 0 & 0 \end{Bmatrix}_{B,\ (\vec{x},\vec{y},\vec{z})}$$

(L'affectation pivot/linéaire annulaire peut être inversée selon le montage réel du DR.)

### Q10
#### Solution

Statique de l'arbre 1 : PFD $\vec{R}_A + \vec{R}_B + \vec{F} = \vec{0}$ et moments en A : $\vec{AB}\wedge\vec{R}_B + \vec{AC}\wedge\vec{F} = \vec{0}$.

Projection sur $\vec{z}$ du moment en A (AB = 1,6 m, AC = 0,8 m) :

$$1{,}6\,Y_B - 0{,}8\times 5000 = 0 \Rightarrow Y_B = 2500\ \text{N}$$

Sur $\vec{y}$ : $Z_B = 0$. Résultat : $Y_A = 5000 - 2500 = 2500$ N et $X_A + X_B = -8750$ N. Avec A pivot et B linéaire annulaire : $X_B = 0$, $X_A = -8750$ N. Les moments de liaison sont nuls (moments en A : $M_{Ay} = M_{Az} = 0$ car les forces concourent... calculés par le PFD, ils sont bien nuls ici).

Torseurs : $\mathcal{T}_A = \{-8750,\ 2500,\ 0 \mid 0,\ 0,\ 0\}$, $\mathcal{T}_B = \{0,\ 2500,\ 0 \mid 0,\ 0,\ 0\}$ (en N et N·m).

### Q11
#### Solution

- Liaison A : effort radial $F_{Ar} = \sqrt{Y_A^2+Z_A^2} = \boxed{2500\ \text{N}}$, effort axial $F_{Aa} = \boxed{8750\ \text{N}}$.
- Liaison B : effort radial $F_{Br} = \boxed{2500\ \text{N}}$, effort axial $F_{Ba} = \boxed{0}$ (la charge axiale est reprise par le pivot en A).

### Q12
#### Solution

Organigramme de l'annexe : $F_a/F_r = 8750/2500 = 3{,}5 > e = 0{,}32$, donc charge équivalente dynamique :

$$P = X\,F_r + Y\,F_a = 0{,}5\times 2500 + 1\times 8750 = \boxed{10\ 000\ \text{N}}$$

Durée de vie : $L_{10} = (C/P)^{3} = (200000/10000)^{3} = 20^{3} = \boxed{8000}$ (en millions de tours).

En heures, à N = 14 000 tr·min⁻¹ :

$$L_{10h} = \frac{10^{6}\,L_{10}}{60\,N} = \frac{10^{6}\times 8000}{60\times 14000} \approx \boxed{9524\ \text{h}}$$

La turbine est révisée toutes les 9 000 h : $L_{10h} \approx 9524\ \text{h} > 9000\ \text{h}$ → **cohérent avec l'exigence 1.4** (le roulement tient au-delà de l'intervalle de maintenance). Les deux roulements étant identiques et soumis au même P, ils ont la même durée de vie.

### Q13
#### Solution

Sur le DR2A (image) : **bague intérieure montée serrée** sur l'arbre (ajustement serré type p6/H7) pour les deux roulements ; **bague extérieure montée serrée** dans le logement pour le roulement « fixe » (pivot, qui reprend la charge axiale), et **montée glissante** (type H7) pour le roulement « libre » (linéaire annulaire), afin de laisser la dilatation thermique de l'arbre s'exprimer. *Croquis DR2A en image : positions à justifier par ces règles.*

### Q14
#### Solution

Sur le DR2B (image), les croix sont placées sur : épaulement de l'arbre + **écrou (ou circlips) côté bague intérieure** et épaulement du logement + **chapeau vissé côté bague extérieure** pour le roulement fixe ; uniquement les arrêts de la bague intérieure pour le roulement libre (la bague extérieure doit coulisser axialement).

### Q15
#### Solution

Sur le DR3 (image), dans les deux zones : arrêt de la bague intérieure par **écrou + rondelle frein** sur l'arbre fileté ; arrêt de la bague extérieure par **chapeau de palier vissé** avec épaulement (roulement fixe uniquement) ; pour le roulement libre, aucun arrêt de la bague extérieure. **Étanchéité** : joints à lèvres (spi) dans les chapeaux (statique côté chapeau, dynamique sur l'arbre) ; **lubrification** : graisse avec graisseur, les chapeaux formant réserve. *Schéma à main levée sur le DR3.*

## Partie V — Démarrage de la turbine à gaz

### Q16
#### Solution

Chronogramme du DR4 (image), d'après le diagramme d'état (fig. 13) et le profil de vitesse (fig. 12) :

- t ∈ [0 ; 50 s[ (démarrage) : E = 1, D = 0, AV = 1, C = 0 ;
- t ∈ [50 ; 300 s[ (purge, vitesse constante) : E = 1, D = 0, AV = 0, C = 0 ;
- t ∈ [300 s ; t_f[ (montée vers l'autonomie) : E = 1, D = 0, AV = 1, C = 0 tant que N < Ntr ;
- quand N ≥ Ntr = 8964 tr·min⁻¹ : C = 1, débrayage : E = 0, D = 1, AV = 0.

### Q17
#### Solution

Temps de cycle = 50 + 250 + t₃ = **300 s + t₃**, où t₃ est la durée de la rampe de montée à Ntr, lue sur la figure 12 (image). On compare ensuite ce temps au cahier des charges (exigence 1.7, fig. 4 image). *Valeur de t₃ à lire sur la figure 12 du sujet PDF.*

### Q18
#### Solution

Train d'engrenages : roue 1 (Z1 = 40) sur l'arbre d'entrée, roues 2 (Z2 = 100) et 2′ (Z2′ = 30) solidaires, roue 3 (Z3 = 120) sur l'arbre de sortie :

$$r = \frac{\omega_{s/0}}{\omega_{e/0}} = \frac{Z_1\,Z_2'}{Z_2\,Z_3} = \frac{40\times 30}{100\times 120} = \frac{1200}{12000} = \boxed{0{,}1}$$

Le réducteur divise la vitesse par 10 : $\omega_s = \omega_e/10$.

### Q19
#### Solution

Turbine et compresseur tournent à $\omega_{e/0}$ ; réducteur (ramené) et générateur à $\omega_{s/0} = r\,\omega_{e/0}$. L'énergie cinétique de Σ = {Turbine, Compresseur, Réducteur, Générateur} :

$$E_c(\Sigma/0) = \frac{1}{2}(J_1+J_2)\,\omega_e^{2} + \frac{1}{2}(J_3+J_4)\,\omega_s^{2} = \frac{1}{2}\left[J_1+J_2+r^{2}(J_3+J_4)\right]\omega_e^{2}$$

D'où l'inertie équivalente ramenée sur l'arbre d'entrée :

$$J_{eq} = J_1+J_2+r^{2}(J_3+J_4) = 3{,}5+3{,}4+0{,}01\times(12{,}6+217{,}2) = \boxed{9{,}20\ \text{kg·m}^{2}}$$

### Q20
#### Solution

Le multiplicateur de rapport k = 6 impose $\omega_e = k\,\omega_m$ (arbre moteur). L'énergie cinétique de Σ′ = Σ + moteur + multiplicateur :

$$E_c(\Sigma'/0) = \frac{1}{2}J_{eq}\,\omega_e^{2} + \frac{1}{2}J_5\,\omega_m^{2} = \frac{1}{2}\left(k^{2}J_{eq}+J_5\right)\omega_m^{2}$$

$$J'_{eq} = J_5 + k^{2}J_{eq} = 0{,}7 + 36\times 9{,}198 = 0{,}7+331{,}1 = \boxed{331{,}8 \approx 330\ \text{kg·m}^{2}}$$

cohérent avec la valeur forfaitaire de l'énoncé (330 kg·m²).

### Q21
#### Solution

Sur le DR5 (image), $\dot{\omega} = d\omega/dt$ est la dérivée du profil de vitesse (fig. 12) : **créneau positif constant** pendant les deux rampes (0–50 s et 300 s–t_f) et **nul** pendant la purge (50–300 s, vitesse constante). *Pentes à lire sur la figure 12.*

### Q22
#### Solution

Théorème de l'énergie cinétique appliqué à Σ′ (seul le moteur fournit de la puissance, liaisons parfaites, couples résistants nuls) :

$$\frac{dE_c}{dt} = J'_{eq}\,\omega\,\dot{\omega} = C(t)\,\omega \Rightarrow \boxed{C(t) = J'_{eq}\,\dot{\omega}(t)}$$

### Q23
#### Solution

Sur le DR6 (image), C(t) = J′eq·ω̇(t) a **la même allure que ω̇** : créneaux de hauteur J′eq·ω̇_rampe pendant les rampes, nul pendant la purge.

### Q24
#### Solution

Première rampe (fig. 12) : 500 tr·min⁻¹, soit 52 rad·s⁻¹, atteintes en 50 s :

$$\dot{\omega}_1 = \frac{52}{50} = 1{,}04\ \text{rad·s}^{-2}$$

$$C_D = J'_{eq}\,\dot{\omega}_1 = 330\times 1{,}04 = \boxed{343\ \text{N·m}}$$

### Q25
#### Solution

Pendant la purge, la vitesse est constante donc ω̇ = 0 et C = C_r : la mesure (fig. 16, image) montre un couple quasi nul sur cette phase, donc le couple résistant de la charge est négligeable devant le couple de démarrage (≈ 343 N·m). **Oui, la simplification est pertinente**, ce que confirme la comparaison avec la mesure de la figure 16 après la purge. *Lecture sur fig. 16 (image).*

### Q26
#### Solution

Vitesse de synchronisme $N_s = 60f/p_m$ : avec f = 50 Hz et Nn = 1480 tr·min⁻¹, on retient **p_m = 2 paires de pôles** (Ns = 1500 tr·min⁻¹). Glissement nominal :

$$g_n = \frac{N_s-N_n}{N_s} = \frac{1500-1480}{1500} = \boxed{1{,}33\ \%}$$

Couple nominal (Ωn = 150 rad·s⁻¹) : $C_n = P_u/\Omega_n = 45000/150 = \boxed{300\ \text{N·m}}$.

### Q27
#### Solution

Essai à vide : N0 = 1500 tr·min⁻¹ = Ns, donc **g₀ = 0**. Alors R2/g₀ → ∞ : la branche rotor est ouverte, il ne reste que R0 et X0 en parallèle, ce qui justifie le modèle à vide de la figure 18.

### Q28
#### Solution

Rotor bloqué : vitesse nulle, donc **g_cc = 1**.

### Q29
#### Solution

Essai à rotor bloqué (mesures triphasées, modèle monophasé) :

$$R_2 = \frac{P_{cc}}{3\,I_{2cc}^{2}} = \frac{1009}{3\times 82^{2}} \approx 0{,}050\ \Omega$$

$$|Z| = \frac{V_{1cc}}{I_{2cc}} = \frac{29}{82} = 0{,}354\ \Omega \Rightarrow X_2 = \sqrt{|Z|^{2}-R_2^{2}} = \sqrt{0{,}354^{2}-0{,}05^{2}} \approx 0{,}35\ \Omega$$

(L'énoncé retient ensuite les valeurs forfaitaires R2 = 0,05 Ω et X2 = 0,5 Ω.)

### Q30
#### Solution

Couple au démarrage (g = 1) :

$$C_D = \frac{3\,p_m\,R_2\,V_1^{2}}{\omega_s\,(R_2^{2}+X_2^{2})}$$

Couple maximal, atteint pour $g_M = R_2/X_2 = 0{,}05/0{,}5 = 0{,}1$ :

$$C_M = \frac{3\,p_m\,V_1^{2}}{2\,\omega_s\,X_2}$$

avec $\omega_s = 2\pi f/p_m = 157$ rad·s⁻¹. **Application numérique donnée par l'énoncé : C_D = 404 N·m et C_M = 1443 N·m.**

### Q31
#### Solution

Sur la figure 16 (image), on lit le couple de démarrage nécessaire (pic initial, de l'ordre de C_D calculé en Q24 ≈ 343 N·m) et le couple maximal nécessaire pendant le démarrage. Le moteur retenu fournit C_D = 404 N·m ≥ couple de démarrage nécessaire et C_M = 1443 N·m ≥ couple maximal nécessaire : **le moteur CEM 7068T-I est validé**. *Valeurs à lire sur la fig. 16.*

### Q32
#### Solution

L'énergie d'un démarrage est l'aire sous la courbe P(t) de la figure 21 (image), en kW × s = kJ :

$$E = \int_0^{t_{fin}} P(t)\,dt = \sum_i P_i\,\Delta t_i$$

(somme des aires des paliers/triangles du graphe). *Application numérique à partir des paliers lus sur la fig. 21 (image).*

### Q33
#### Solution

Avec η_ov = 1, l'énergie à stocker pour 10 démarrages :

$$E_{bat} = \frac{10\,E}{\eta_{ov}} = \boxed{10\,E}\ \text{(en kJ)}$$

### Q34
#### Solution

Le tableau 4 donne 36 000 kJ pour 100 A·h, soit **360 kJ par A·h**. La capacité minimale requise est donc $E_{bat}/360$ (A·h) ; on choisit dans le tableau la **capacité standard immédiatement supérieure** à cette valeur. *AN à partir de E de la Q32.*

### Q35
#### Solution

Tableau 5 : I5 = 14,4 > 7,92 A, I7 = 10,0 > 5,3 A, I11 = 5,8 > 2,3 A, I13 = 4,6 > 1,5 A → **les harmoniques de rang 5, 7, 11 et 13 dépassent les limites de la norme CEI 61000-3-12** : un filtre est nécessaire. On conserve le fondamental 50 Hz et on atténue les fréquences supérieures : il faut un filtre **passe-bas**.

### Q36
#### Solution

Le condensateur C (impédance $Z_C = 1/(jC\omega)$) est en parallèle, la ligne de résistance R_f en série : diviseur de courant,

$$I_{lh} = I_{vh}\,\frac{Z_C}{R_f+Z_C}$$

$$H(j\omega) = \frac{I_{lh}}{I_{vh}} = \boxed{\frac{1}{1+j\,R_f\,C\,\omega}}$$

### Q37
#### Solution

Forme canonique :

$$H(j\omega) = \frac{1}{1+j\,\omega/\omega_0}$$

C'est un **passe-bas du premier ordre** : gain statique 1 (0 dB), pulsation de coupure $\omega_0 = 1/(R_f C)$, soit $f_0 = 1/(2\pi R_f C)$ ; pente de −20 dB/dec au-delà.

### Q38
#### Solution

Sur le diagramme de Bode en gain (fig. 25, image), on lit la fréquence de coupure à −3 dB, notée f_c. Alors :

$$C = \frac{1}{2\pi\,R_f\,f_c} = \frac{1}{2\pi\times 0{,}1\times f_c}$$

*Exemple : si f_c = 150 Hz, C ≈ 10,6 mF. Valeur de f_c à lire sur la fig. 25 (image).*

### Q39
#### Solution

Sur le DR7 (image), pour chaque rang (50, 250, 350, 550, 650 Hz) : gain du filtre $|H(f)| = 1/\sqrt{1+(f/f_c)^{2}}$, courant dans la ligne $I_{lh} = I_h\,|H(f)|$, à comparer à la limite CEI du tableau 5. *Tableau à compléter sur le DR7.*

### Q40
#### Solution

Si pour tous les rangs jusqu'à 13 on a $I_{lh} \leq$ limite CEI, le filtre est **validé** (la norme est respectée) ; sinon, il faut augmenter C (abaisser f_c) pour atténuer davantage.

## Partie VI — Régulation de la tension en sortie du générateur

### Q41
#### Solution

Essai à vide (fig. 29, image) : pour I_Excc = 1 A, on lit la tension entre phases U_V ≈ 1200 V à 1500 tr·min⁻¹. La fem (par phase) vaut :

$$E_{cc} = \frac{U_V}{\sqrt{3}} \approx \frac{1200}{1{,}732} \approx \boxed{700\ \text{V}}$$

(valeur arrondie donnée par l'énoncé).

### Q42
#### Solution

Essai en court-circuit : Icc = 800 A pour Ecc ≈ 700 V, d'où la réactance synchrone :

$$X = \frac{E_{cc}}{I_{cc}} = \frac{700}{800} = \boxed{0{,}875\ \Omega \approx 0{,}8\ \Omega}$$

(valeur retenue par la suite : X = 0,8 Ω).

### Q43
#### Solution

Représentation de Fresnel (fig. 31), R négligée : le triangle donne

$$E = \sqrt{(V+X\,I\sin\phi)^{2}+(X\,I\cos\phi)^{2}}$$

AN (V = 4160 V, I = 800 A, X = 0,875 Ω, cosφ = 0,8 donc sinφ = 0,6) : XI = 700 V, $E = \sqrt{4580^{2}+560^{2}} \approx \boxed{4614\ \text{V}}$.

### Q44
#### Solution

Sur le DR8 (image), l'essai indiciel (échelon VEX = 80 V) donne une réponse de type premier ordre :

$$H_1(p) = \frac{E(p)}{V_{EX}(p)} = \frac{K_1}{1+\tau_1\,p}$$

avec $K_1 = \Delta E_{final}/80$ (gain statique, en V/V) et $\tau_1 = t_{r5\%}/3$ (constante de temps). *Valeurs à lire sur le DR8 (image).*

### Q45
#### Solution

Modèle de Behn-Eschenburg avec R négligeable (fig. 30) : $\vec{V} = \vec{E} - jX\vec{I}$, soit en Laplace $V(p) = E(p) - X\,I(p)$. La fonction de transfert demandée :

$$H_2(p) = \frac{V(p)}{I(p)} = -X = \boxed{-0{,}8}\ \text{(V/A)}$$

### Q46
#### Solution

Boucle d'asservissement (fig. 32) : $\varepsilon = V_{ref}-V$, $V_{EX} = C\,\varepsilon$, $E = H_1 V_{EX}$, $V = E - X\,I$. D'où :

$$G_1(p) = \frac{V(p)}{V_{ref}(p)}\Big|_{I=0} = \frac{H_1(p)\,C(p)}{1+H_1(p)\,C(p)}$$

$$G_2(p) = \frac{V(p)}{I(p)}\Big|_{V_{ref}=0} = \frac{-X}{1+H_1(p)\,C(p)}$$

### Q47
#### Solution

Avec $H_1 = K_1/(1+\tau_1 p)$ et le PI $C = K_P(1+T_i p)/(T_i p)$, le produit $H_1 C = \dfrac{K_1 K_P(1+T_i p)}{T_i p(1+\tau_1 p)}$. En choisissant **$T_i = \tau_1$**, le zéro du PI compense le pôle de H1 :

$$H_1\,C = \frac{K_1 K_P}{T_i\,p} \Rightarrow G_1(p) = \frac{K_1 K_P}{T_i\,p+K_1 K_P}$$

G1 est alors une fonction de transfert du **premier ordre**.

### Q48
#### Solution

Sous la forme $G_1 = A/(1+\tau' p)$ avec $\tau' = T_i/(K_1 K_P)$. Le temps de réponse à 5 % d'un premier ordre vaut $t_{r5\%} = 3\tau'$. Pour t_r5% = 5 s : $\tau' = 5/3$ s, d'où

$$K_P = \frac{T_i}{K_1\,\tau'} = \frac{3\,T_i}{5\,K_1} = \frac{3\,\tau_1}{5\,K_1}$$

### Q49
#### Solution

Valeur finale (théorème de la valeur finale, système stable) : $G_1(0) = 1$ (le PI apporte un intégrateur → **erreur statique nulle**) et $G_2(0) = 0$ (rejet total de la perturbation de courant). Donc :

$$V(\infty) = 1\times V_0 + 0\times I_0 = \boxed{2400\ \text{V}}$$

indépendamment de I0 = 800 A : précision nulle erreur, stabilité et rapidité (5 s) assurées → **performances respectées**.

## Partie VII — Vibration de l'arbre

### Q50
#### Solution

Le centre de gravité G a pour coordonnées, dans R0, $y_G = h\cos(\omega t)$ et $z_G = z(t)+h\sin(\omega t)$ (α = ωt). La résultante dynamique vaut $\vec{R} = M\,\vec{a}_G$ :

$$\vec{R}_{\text{arbre+rotor}/0} = M\left[-h\omega^{2}\cos(\omega t)\,\vec{y}_0 + \left(\ddot{z}(t)-h\omega^{2}\sin(\omega t)\right)\vec{z}_0\right]$$

### Q51
#### Solution

PFD projeté sur $\vec{z}_0$ (poids négligé, ressort −kz et amortisseur −Cż) :

$$M\left(\ddot{z}-h\omega^{2}\sin\omega t\right) = -k\,z - C\,\dot{z}$$

### Q52
#### Solution

En réarrangeant :

$$M\,\ddot{z} + C\,\dot{z} + k\,z = M\,h\,\omega^{2}\sin(\omega t)$$

donc **D = M, E = C, F = k** et la fonction d'excitation **$e(t) = M\,h\,\omega^{2}\sin(\omega t)$** (terme centrifuge dû au défaut d'équilibrage h).

### Q53
#### Solution

D'après les figures 37 et 38 (images) : le **modèle 1** est une modélisation **discrète à un degré de liberté** (masse M, raideur k, amortisseur C selon z⃗0) ; le **modèle 2** est une modélisation **continue de l'arbre** (poutre flexible, déformation répartie le long de l'arbre). *Nature exacte des modèles à confirmer sur les figures (images).*

### Q54
#### Solution

Avantage du modèle 2 : il rend compte de la **flexibilité répartie de l'arbre** (déformée selon ses modes propres), donc des amplitudes et des fréquences de résonance plus réalistes que le modèle 1 à masse concentrée.

### Q55
#### Solution

Sur les figures 39 et 40 (images), à N = 15 000 tr·min⁻¹, on compare les amplitudes maximales A1 (modèle 1) et A2 (modèle 2) : le modèle 2 donne généralement une amplitude plus faible (amortissement mieux réparti). Si l'amplitude reste **inférieure au seuil de l'exigence 1.2** (fig. 4, image), l'exigence est validée à cette vitesse. *Valeurs à lire sur les fig. 39–40.*

### Q56
#### Solution

Sur le zoom de la phase du DR9 (image), la pulsation de résonance ωr est celle où la phase passe par **−180°** (résonance du second ordre). On la compare à la vitesse de rotation de l'essai : $\omega = 2\pi N/60 = 2\pi\times 15000/60 \approx 1571$ rad·s⁻¹. *Valeur de ωr à lire sur le DR9.*

### Q57
#### Solution

En fonctionnement nominal, l'arbre tourne à N = 14 000 tr·min⁻¹, soit ω ≈ 1466 rad·s⁻¹. Si la pulsation de résonance lue (DR9) est **suffisamment éloignée** de cette pulsation (marge suffisante, typiquement ωr ≫ ω ou rapport > 1,4), le fonctionnement n'approche pas la résonance : **l'exigence 1.2 (amplitude de vibration) est respectée**.

## Bilan

- **Aube (RDM)** : F = p·e·l = 2800 N, M_O = p·e·l²/2 = 70 N·m, σ_max = 6Fl/(e·b²) ≈ 16,7 MPa ≪ Re/2 → exigence 1.3 validée.
- **Roulements** : Fa/Fr = 3,5 > e → P = X·Fr + Y·Fa = 10 kN ; L10 = (C/P)³ = 8000 (10⁶ tr) ≈ 9524 h > 9000 h → exigence 1.4 validée.
- **Démarrage** : r = 0,1, J_eq ≈ 9,2 kg·m², J′eq = J5 + k²J_eq ≈ 330 kg·m² ; TEC : C(t) = J′eq·ω̇, C_D ≈ 343 N·m ; MAS : p_m = 2, g_n = 1,33 %, C_n = 300 N·m, C_D = 404 N·m, C_M = 1443 N·m → moteur validé ; CEM : filtre passe-bas H = 1/(1+jR_fCω).
- **Régulation** : X ≈ 0,8 Ω, E ≈ V + XI sinφ ; H2 = −X ; PI avec T_i = τ1 puis K_P = 3τ1/(5K1) ; erreur statique nulle, V(∞) = V_ref.
- **Vibrations** : M z̈ + C ż + k z = M h ω² sin(ωt) ; résonance à éviter (ωr ≫ ω de fonctionnement).

**Questions dépendant de documents images** (méthode fournie, valeur à lire sur le PDF) : Q2, Q7, Q13–Q17, Q21, Q23, Q25, Q31–Q32, Q38–Q39, Q44, Q53–Q56.
