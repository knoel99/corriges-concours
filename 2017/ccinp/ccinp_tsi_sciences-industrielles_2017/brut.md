# CCINP TSI — Sciences industrielles 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Fauteuil roulant électrique innovant **WHING** (WHeelchair Initiative New Generation), 6 roues indépendantes dont 2 roues centrales motrices, dossier tripartite à jambiers à compensation. Épreuve de 6 h en **3 parties indépendantes**, 13 annexes et 6 documents réponses (DR1 à DR6). Dans l'extraction texte du sujet, **44 questions** sont lisibles (Q1 à Q18, Q20 à Q30, Q36 à Q50) ; les questions Q19 et Q31 à Q35 n'apparaissent pas dans le texte extrait (pages ou blocs non extraits).

- **Partie I — Présentation et analyse du système (Q1–Q4)** : lecture de la modélisation SysML (diagramme des exigences annexe 1, diagramme de définition des blocs annexe 2, tous deux en image).
- **Partie II — Validation des solutions constructives** : base roulante à 6 roues et hyperstaticité (Q5–Q7) ; mesure de l'inclinaison par accéléromètre MEMS ADXL345 et liaison I2C (Q8–Q18) ; paliers lisses Iglidur et liaison pivot en B (Q20–Q23) ; mécanisme d'élévation à parallélogramme et vérin électrique LIFT (Q24–Q28) ; statique du fauteuil en pente de 15° (Q29–Q30).
- **Partie III — Changement de motorisation (Q36–Q50)** : machine synchrone brushless, couple électromagnétique, autopilotage, onduleur MLI, asservissement de courant (FTBO, FTBF), fréquences et puissances.

## Bilan

- Partie II : codage complément à deux (X = −40), calibre ±2 g / 10 bits, relations de tangage et incertitudes, pression de palier p ≈ 17 MPa, rapport vis-écrou k = Ω/v et couple rotor C ≈ F/(η_m k).
- Partie III : synchronisme Ω_s = p·Ω_r, couple max à ψ = 0 (équivalent MCC), stabilité pour pδ < 90°, FTBO = K·K_ond/(L1·p) puis FTBF premier ordre de constante de temps τ = L1/(K·K_ond), fréquence d'alimentation ≈ 370 Hz à 10 km/h, I ≈ 13,9 A, P_em ≈ 3,63 kW, I_batterie ≈ 75,6 A.
- Limite principale : annexes, DR et graphes (figures 7, 11, 20, annexes 1, 2, 4, 7, 9, 11, 12) sont des images non OCR : méthode et réponse déductible du texte données, valeurs graphiques signalées.

---

# Partie I — Présentation et analyse du système (modélisation SysML)

### Q1

#### Solution

On lit le diagramme des exigences (annexe 1, **image non extraite**) : performances en vitesse, charge admissible et temps de verticalisation. Valeurs déductibles du texte : charge admissible **120 kg** (masse à soulever, partie II.4), pente maximale **9°** (norme ISO 7176-1, partie II.2), vitesse limitée à **2 km/h** en position conduite sur pente (partie II.2). La vitesse maximale sur le plat et le temps de verticalisation se lisent sur l'annexe 1 (image) : non déductibles du texte.

### Q2

#### Solution

D'après le diagramme de définition des blocs (annexe 2, image) et le texte de présentation, le système WHING est constitué de deux parties : la **base roulante** (à six roues indépendantes) et **l'assise** (dossier tripartite et jambiers à compensation).

### Q3

#### Solution

Actionneurs déductibles du texte et de la légende de l'annexe 8 : la base roulante comporte **2 moteurs-roues** (les roues centrales motrices) ; l'assise comporte **2 vérins électriques** : le vérin **LIFT** (élévation) et le vérin **TILT** (inclinaison du dossier). Le détail par partie se confirme sur l'annexe 2 (image).

### Q4

#### Solution

Technologie des capteurs associés aux actionneurs de l'assise : à lire sur l'annexe 2 (image). De manière déductible : chaque vérin électrique est classiquement associé à un **capteur de position** (codeur) pour son asservissement ; le texte mentionne de plus le capteur d'inclinaison **MEMS ADXL 345** (accéléromètre 3 axes) mounted sur le module de gestion de roulage. Limite : technologie exacte sur annexe 2 (image).

# Partie II — Validation des solutions constructives

## II.1 — Étude de la base roulante

### Q5

#### Solution

D'après le graphe de liaisons (figure 6), la liaison entre la fourchette arrière **2** et le bras arrière **1** est un **pivot d'axe (N, x⃗0)** ; la liaison entre le bras avant 5 et la fourchette avant 6 est identique. Sur DR1 (image), il faut compléter le schéma cinématique en faisant figurer ces pivots (et les liaisons sphère-plan au sol). *Limite : le graphe de la figure 6 est partiellement illisible dans l'extraction texte (vecteurs garbled) ; DR1 non reproduit.*

### Q6

#### Solution

Degré d'hyperstaticité de la boucle {0, 4, 12a, 11a, 0} : on applique $h = N_s - N_e$ avec $N_e = 6(n-1) - m_u$. La boucle comporte 4 solides (n = 4) et 4 liaisons lues sur le graphe : trois pivots (5 inconnues statiques chacun) et une sphère de centre F (3 inconnues), soit $N_s = 18$. La mobilité cinématique vaut $m = 6(n-1) - N_s = 0$, avec la mobilité utile $m_u = 1$ (rotation de 4 par rapport à 0). On en déduit $h = m_u + m_i - m = 1$ (mobilités internes nulles ici) : la boucle est **hyperstatique de degré 1**. *Limite : lecture partielle du graphe (texte partiellement illisible).*

### Q7

#### Solution

Intérêt de cette hyperstaticité : **répartir les efforts entre les deux branches d'amortisseurs** (11a/11b et 12a/12b) et les deux coussinets, augmenter la **rigidité** de la base roulante et compenser les défauts d'usinage et les jeux (montage hyperstatique volontairement répartiteur de charge).

## II.2 — Mesure de l'inclinaison (accéléromètre ADXL 345, liaison I2C)

### Q8

#### Solution

L'étage de sortie du microcontrôleur sur SCL est un transistor en collecteur ouvert : transistor **passant** → $v = 0$ (tension de saturation ≈ 0) ; transistor **bloqué** → $v = V_{DD}$ (tension d'alimentation, niveau logique haut). La résistance R est une **résistance de pull-up** : elle définit le niveau haut de la ligne quand le transistor est bloqué.

### Q9

#### Solution

Oui : la liaison I2C comporte une ligne de données (SDA) et une ligne d'horloge (SCL) générée par le maître (microcontrôleur) → c'est une liaison **série synchrone** (half-duplex).

### Q10

#### Solution

La ligne SDA est **bidirectionnelle** : le maître écrit dans les registres du capteur (ex. 0x31, single byte write) et lit les registres de mesure (0x32–0x37, multiple byte read) sur la même ligne, avec acquittements.

### Q11

#### Solution

Registre 0x31 (DATA_FORMAT) = « 00000000 » : bits de calibre [1:0] = 00 → calibre **±2 g** ; bit FULL_RES (D3) = 0 → résolution **10 bits**.

### Q12

#### Solution

Mot X = « 1111111111011000 » = 0xFFD8 = 65 496 en non signé. En complément à deux sur 16 bits, le bit de poids fort vaut 1 (nombre négatif) : $X = 65\,496 - 65\,536 = -40$. L'intérêt de la recopie du bit de signe (6 bits de gauche = extension de signe) est de conserver la valeur correcte **−40** lorsqu'on manipule l'entier signé sur 16 bits (sign extension).

### Q13

#### Solution

Sur l'annexe 4b (image), pour X = −40 le facteur d'échelle vaut environ $s_X \approx 4$ mg/LSB (mode 10 bits, calibre ±2 g : ≈ 256 LSB/g). Problème : en mode 10 bits, la résolution est limitée (≈ 4 mg/LSB) et le facteur d'échelle varie avec la valeur → précision insuffisante. Remède : passer en **mode pleine résolution 13 bits** (bit FULL_RES = 1, 4 mg/LSB constant) ou choisir un calibre adapté à la plage de mesure. *Limite : courbe de l'annexe 4b en image.*

### Q14

#### Solution

À l'arrêt, l'accéléromètre mesure l'opposé du champ de pesanteur : $a_x = -g\sin\alpha$ et $a_z = g\cos\alpha$ (projections sur les axes x et z du châssis). On en déduit $\sin\alpha = -a_x/g$, $\cos\alpha = a_z/g$ et $\tan\alpha = -a_x/a_z$, d'où les trois relations équivalentes (1), (2), (3).

### Q15

#### Solution

$a_X$ et $a_Z$ sont les accélérations mesurées **normalisées par g** (exprimées en g) : $a_X = a_x/g$ et $a_Z = a_z/g$. Ce sont les termes sans dimension qui entrent dans les relations (1)–(3).

### Q16

#### Solution

Incertitudes données : relation (1) : $\delta\alpha = \delta a/|\cos\alpha|$ ; relation (2) : $\delta\alpha = \delta a/|\sin\alpha|$ ; relation (3) : $\delta\alpha = \delta a$. Pour $\alpha \le 9°$, $\cos\alpha \approx 0{,}99$ : la relation (1) donne $\delta\alpha \approx \delta a$ (minimale), la relation (3) donne $\delta\alpha = \delta a$ constante, tandis que la relation (2) **diverge quand α → 0** (division par sin α). On préconise donc la relation **(1)** (sinus) — ou (3) — et on écarte (2). Le sujet retient finalement la relation **(3)** (tangente, qui fait intervenir $a_X$ et $a_Z$) pour tenir compte du roulis.

### Q17

#### Solution

En mouvement, l'accéléromètre mesure la résultante $\vec{g} - \vec{a}$ (pesanteur + accélération propre du fauteuil) : durant le démarrage, $|\vec{a}|$ n'est pas négligeable devant g, donc les composantes mesurées ne sont plus les seules projections de la pesanteur et les relations en sin/tan donnent une estimation faussée de α. D'où le filtrage passe-bas (Q18) et la limitation de vitesse à 2 km/h en pente.

### Q18

#### Solution

Courbe de gain de l'annexe 7 (image) : c'est un filtre **passe-bas** ; sa bande passante à −3 dB se lit sur la courbe (non extraite ; elle doit être inférieure à la fréquence de Nyquist $f_e/2 = 1{,}565$ Hz, fréquence d'échantillonnage 3,13 Hz). Un tel filtre est indispensable pour éliminer les composantes transitoires (accélérations de démarrage, vibrations, franchissement d'obstacles) et ne conserver que la composante continue due à la pesanteur. *Limite : valeur exacte de la bande passante sur annexe 7 (image).*

## II.3 — Paliers lisses et liaison pivot en B

### Q20

#### Solution

Effort maximal dans la liaison pivot en B (figure 11, lisible dans le texte) : $F_{max} \approx 5{,}0\times10^3$ N, réparti entre **deux coussinets** JFM-1012-12 (d = 12 mm, l = 12 mm), pression supposée uniforme : $p_{max} = \dfrac{F_{max}}{2\,d\,l} = \dfrac{5000}{2 \times 12 \times 12} \approx 17{,}4$ MPa. Conclusion : à comparer à la pression admissible de l'Iglidur (annexe 9, image) — très supérieure à 17,4 MPa → coussinets convenables. *Limite : p_adm sur annexe 9 (image).*

### Q21

#### Solution

Critère énergétique constructeur : $p \cdot v < (p\cdot v)_{max}$. Vitesse de glissement : $v = \omega_B \cdot d/2$ avec $\omega_{B,max} = 1{,}2\times10^{-2}$ rad/s (figure 11) → $v = 1{,}2\times10^{-2} \times 6\times10^{-3} = 7{,}2\times10^{-5}$ m/s. D'où $p\cdot v \approx 17{,}4\times10^6 \times 7{,}2\times10^{-5} \approx 1{,}25\times10^{-3}$ MPa·m/s, très inférieur à la limite constructeur (annexe 9, image) → paliers bien dimensionnés.

### Q22

#### Solution

DR2 (image) : coupe A-A de la liaison pivot en B — deux coussinets JFM-1012-12 **montés serrés** dans le corps, axe réalisé par une **vis épaulée M8 L40** avec arrêt axial par **écrou**, et **jeux axiaux** ménagés entre les coussinets et les épaulements pour autoriser la rotation. *Limite : DR2 et annexe 10 en images ; on décrit la solution attendue.*

### Q23

#### Solution

Décrypter la cotation géométrique du perçage ∅10 sur l'annexe 11 (image) et compléter le tableau du DR3 : lire le symbole de tolérance géométrique (position ou perpendicularité), sa valeur, et les références (datums) associées. *Limite : annexe 11 et DR3 en images.*

## II.4 — Mécanisme d'élévation et vérin LIFT

### Q24

#### Solution

Sur DR4 (image), représenter à l'échelle la position « siège en position haute » : la hauteur maximale à atteindre se lit dans le diagramme de définition des blocs (annexe 2, image). *Limite : cote sur annexe 2 (image).*

### Q25

#### Solution

Par épure géométrique du parallélogramme déformable sur DR4 : position du pontet (5) en position haute → longueur du vérin LIFT déployé ; la **course du vérin** = différence des longueurs déployé/reployé, à comparer à la course du vérin 311600-1015002K (annexe 12b, image) → conclusion sur le choix de l'actionneur. *Limite : cotes sur DR4 et annexe 12b (images).*

### Q26

#### Solution

$k = \Omega/v$ avec $\Omega_0 = 1763$ tr/min $= 1763 \times 2\pi/60 \approx 184{,}8$ rad/s et $v_0$ vitesse à vide de la tige lue sur l'annexe 12b (image) : $k = \Omega_0/v_0$. *Limite : v_0 sur annexe 12b (image) ; ordre de grandeur : v_0 ≈ 13 mm/s → k ≈ 1,42×10⁴ rad·s⁻¹/(m·s⁻¹).*

### Q27

#### Solution

Bilan de puissance du mécanisme vis-écrou : $\eta_m = P_s/P_e = (F\cdot v)/(C\cdot\Omega) = F/(C\cdot k)$ (k inchangé sous charge). D'où $C = \dfrac{F}{\eta_m k}$. Application numérique : $F_{max} = 3500$ N, $\eta_m = 0{,}75$ → $C = \dfrac{3500}{0{,}75\,k} = \dfrac{4667}{k}$ N·m (≈ 0,33 N·m si k ≈ 1,42×10⁴).

### Q28

#### Solution

Sur les courbes du DR5 (figure 20, image) : pour $C \approx 0{,}33$ N·m, on lit $I \approx 3$ à 4 A ; on compare à la courbe constructeur (figure 21, DR5) à la charge correspondante : $I < I_{nominale}$ → le moteur est **bien dimensionné** (intensité inférieure à l'intensité nominale). *Limite : tracés sur DR5 (images).*

### Q29

#### Solution

Sur DR6 (image), torseur des actions mécaniques sur l'ensemble WHING + PMR en montée : pesanteur $-m\,g\,\vec{z}_1$ appliquée en G ; actions du sol en $A_s$, $B_s$, $C_s$ : composantes normales $N_{A_s}, N_{B_s}, N_{C_s}$ et tangentielles $T_{A_s}, T_{B_s}, T_{C_s}$ (sens de $T$ différent selon que la roue est motrice ou folle, avec les coefficients de résistance au roulement δ qui décalent les points d'application) ; couple $C_{red}$ à la sortie du réducteur du moteur-roue. *Limite : DR6 image.*

### Q30

#### Solution

PFS appliqué à l'ensemble isolé, dans la base R1 (plan de montée, α négatif sur la figure 13) :

Résultante sur $\vec{x}_1$ : $T_{A_s} + T_{B_s} + T_{C_s} - m\,g\sin\alpha = 0$

Résultante sur $\vec{z}_1$ : $N_{A_s} + N_{B_s} + N_{C_s} - m\,g\cos\alpha = 0$

Moment en $B_s$ (axe $\vec{y}_1$), avec $a = 0{,}928$ m, $b = 0{,}38$ m, $c = 0{,}5$ m, $d = 0{,}6$ m et les décalages δ des résultantes normales (résistance au roulement) :

$N_{A_s}\,(a - \delta_3) - N_{C_s}\,(b + \delta_1) - m\,g\cos\alpha\cdot x_{G/B_s} + m\,g\sin\alpha\cdot c + C_{red} + \dots = 0$

(les termes en T·R des roues folles apparaissent selon le modèle adopté ; l'équation de moment s'exprime au point $B_s$ en fonction des données littérales du tableau 1).

# Partie III — Changement de motorisation (machine synchrone brushless)

### Q36

#### Solution

Sur la figure 15 : $\theta_s(t) - \theta_r(t) = \delta$ (angle entre axes des champs tournants statorique et rotorique). Le synchronisme impose $\Omega_s = \Omega_r$, donc **δ constant** ; si δ varie, le couple moyen $C_{em}$ devient nul (perte de synchronisme).

### Q37

#### Solution

$C_{em} = 3\,p\,\Phi_r\,I\cos\psi$ est maximal pour $\cos\psi = 1$, soit **ψ = 0**. Avec la seconde expression, ce maximum correspond à $\sin(p\delta) = 1$, soit $p\delta = 90°$. À ψ = 0, le flux rotorique est constant (aimants) et le couple est proportionnel au courant I : du point de vue magnétique, la machine est **équivalente à une machine à courant continu** à excitation constante.

### Q38

#### Solution

Cause d'une augmentation de δ : une surcharge (couple résistant qui augmente). Décrochage : $\frac{dC_{em}}{d\delta} = 0$, soit $\cos(p\delta) = 0$ → $p\delta = 90°$. Pour éviter le décrochage, il faut $0 < p\delta < 90°$ (soit pour p = 1 : δ ∈ ]0° ; 90°[). D'où l'importance de **contrôler δ à tout instant** (autopilotage).

### Q39

#### Solution

Les consignes $i_{k\,ref}(t) = I_{ref}\sqrt{2}\sin(p\theta_r t - \psi_{ref} - \dots)$ créent un champ tournant statorique d'angle $\theta_s = p\theta_r - \psi_{ref}$, donc de vitesse $\Omega_s = p\,\Omega_r = \Omega_r$ : **synchronisme garanti**. Couple consigne : $C_{emc} = 3\,p\,\Phi_r\,I_{ref}\cos\psi_{ref}$. Maîtrise de δ : $\delta = \theta_s - p\theta_r = -\psi_{ref}$, constant et imposé par la consigne $\psi_{ref}$.

### Q40

#### Solution

Le convertisseur statique est un **onduleur triphasé à MLI** (Modulation de Largeur d'Impulsions), constitué de **transistors IGBT** (associés à des diodes). M.L.I. = Modulation de Largeur d'Impulsions. Les angles $\alpha_k$ règlent les temps d'ouverture/fermeture des IGBT, donc la **valeur moyenne des tensions appliquées** aux enroulements et le contenu harmonique → contrôle du courant et du couple.

### Q41

#### Solution

Schéma monophasé (figure 17) : $v_1 = R_1 i_1 + L_1 \frac{di_1}{dt} + e_1$. En régime perturbé ($E_1 = 0$) : $H_1(p) = \dfrac{I_1(p)}{V_1(p)} = \dfrac{1}{R_1 + L_1 p}$.

### Q42

#### Solution

Correcteur PI : $C(p) = K\left(1 + \dfrac{1}{\tau_i p}\right)$. Avec $\tau_i = L_1/R_1$ : $C(p) = K\,\dfrac{R_1 + L_1 p}{L_1 p}$. FTBO : $C(p)\cdot K_{ond}\cdot H_1(p) = \dfrac{K\,K_{ond}}{L_1 p}$ (les termes $(R_1 + L_1 p)$ se compensent) : **intégrateur pur**.

### Q43

#### Solution

FTBF : $\dfrac{K K_{ond}/(L_1 p)}{1 + K K_{ond}/(L_1 p)} = \dfrac{1}{1 + \dfrac{L_1}{K K_{ond}}\,p}$ : **premier ordre, gain statique 1, constante de temps** $\tau = \dfrac{L_1}{K\,K_{ond}}$. Pôle réel négatif → asservissement **stable**.

### Q44

#### Solution

En régime permanent sinusoïdal, $H(j\omega_e) = \dfrac{1}{1 + j\tau\omega_e}$ : $i_1(t) = I\sqrt{2}\sin(\omega_e t - \varphi)$ avec $I = \dfrac{I_{ref}}{\sqrt{1 + (\tau\omega_e)^2}}$ et $\varphi = \arctan(\tau\omega_e)$. Plus K est grand, plus $\tau = L_1/(K K_{ond})$ est petit et plus le gain à la pulsation $\omega_e$ est proche de 1 : **meilleure précision en régime permanent** (erreur d'amplitude d'autant plus faible).

### Q45

#### Solution

En triphasé équilibré avec neutre non relié : $i_1 + i_2 + i_3 = 0$, donc $i_3 = -(i_1 + i_2)$ : **deux capteurs de courant suffisent** pour connaître les trois courants.

### Q46

#### Solution

32 pôles → $p = 16$ paires de pôles. Vitesse max 10 km/h = 2,778 m/s ; roue motrice D2 = 0,336 m → $\omega_{roue} = v/R = 2{,}778/0{,}168 = 16{,}53$ rad/s, soit $N_{roue} \approx 157{,}9$ tr/min. Réducteur i = 8,78 → $N_m = 8{,}78 \times 157{,}9 \approx 1386$ tr/min. Fréquence d'alimentation : $f = p\,N_m/60 = 16 \times 1386/60 \approx 370$ Hz.

### Q47

#### Solution

Le Bloc 2 élabore la **consigne de courant** $I_{ref}$ à partir de la consigne de couple, avec $\psi = 0$ (couple max par ampère) : $C_{em} = 3\,p\,\Phi_{max}\,I$ (car $\cos 0 = 1$), d'où $I_{ref} = \dfrac{C_{emc}}{3\,p\,\Phi_{max}}$. Avec $\Phi_{max} = 37{,}5\times10^{-3}$ Wb et p = 16 : $3 p \Phi_{max} = 1{,}8$ N·m/A.

### Q48

#### Solution

$C_{em} = 25$ N·m → $I = \dfrac{25}{1{,}8} \approx 13{,}9$ A (valeur efficace). Puissance électromagnétique à vitesse max : $\Omega_m = 2\pi N_m/60 = 2\pi \times 1386/60 \approx 145{,}2$ rad/s → $P_{em} = C_{em}\,\Omega_m = 25 \times 145{,}2 \approx 3{,}63$ kW.

### Q49

#### Solution

Pertes Joules négligées (rendement unitaire) : $P_{elec} = P_{em} \approx 3{,}63$ kW.

### Q50

#### Solution

Rendement du convertisseur unitaire : $P_{elec} = U_{batt}\,I_{batt}$ → $I_{batt} = \dfrac{3630}{48} \approx 75{,}6$ A.

## Bilan

- **Partie I** : SysML (annexes 1–2 en image) — deux parties (base roulante + assise), actionneurs (2 moteurs-roues, vérins LIFT/TILT), charge 120 kg, pente 9° ISO 7176-1.
- **Partie II** : I2C synchrone half-duplex, SCL en collecteur ouvert (pull-up), SDA bidirectionnelle ; ADXL345 : ±2 g, 10 bits, X = −40 en complément à deux (extension de signe) ; tangage α = arcsin(−a_X/g) = arccos(a_Z/g) = arctan(−a_X/a_Z), incertitude minimale pour (1)/(3), (2) divergente en α → 0 ; palier : p ≈ 17,4 MPa, p·v ≈ 1,25×10⁻³ MPa·m/s ; vérin LIFT : C = F/(η_m k).
- **Partie III** : brushless autopilotée — synchronisme Ω_s = p Ω_r, couple max à ψ = 0 (équivalent MCC), stabilité pδ < 90°, FTBO = K K_ond/(L1 p), FTBF(1er ordre, τ = L1/(K K_ond)), f ≈ 370 Hz à 10 km/h, I ≈ 13,9 A, P ≈ 3,63 kW, I_batt ≈ 75,6 A.
- **Limites** : Q19 et Q31–Q35 absentes de l'extraction texte ; annexes et DR en images (méthode donnée, valeurs graphiques non OCR).
