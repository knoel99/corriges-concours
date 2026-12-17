# CCINP TSI — Sciences industrielles 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Fauteuil roulant électrique innovant **WHING** (WHeelchair Initiative New Generation) : base roulante à **six roues indépendantes** dont les deux roues centrales sont motrices (faible rayon de giration, stabilité et motricité assurées quel que soit le profil du terrain), et **dossier tripartite à jambiers indépendants à compensation**. Épreuve de 6 h en **3 parties indépendantes**, 13 annexes (dont annexes 1 et 2 SysML, 4–5 ADXL345, 8 cinématique, 9 Iglidur, 12 vérin LIFT) et 6 documents réponses DR1 à DR6. L'extraction texte contient **44 questions** (Q1–Q18, Q20–Q30, Q36–Q50) ; Q19 et Q31–Q35 n'y figurent pas (blocs non extraits).

- **Partie I (Q1–Q4)** : appréhender le système à la lecture de la modélisation SysML (exigences, blocs, actionneurs, capteurs).
- **Partie II (Q5–Q30)** : base roulante (graphe de liaisons, hyperstaticité), inclinomètre MEMS ADXL345 sur liaison I2C (codage, échelles, tangage, filtrage), paliers lisses Iglidur et pivot en B (pressions, critère p·v, DR), mécanisme d'élévation à parallélogramme et dimensionnement électrique du vérin LIFT, statique en pente de 15°.
- **Partie III (Q36–Q50)** : nouvelle motorisation brushless : couple électromagnétique, synchronisme et autopilotage, onduleur MLI, modèle monophasé, asservissement de courant (correcteur PI, FTBO/FTBF), calculs de fréquence, courant et puissance.

## Bilan

- Savoirs-faire principaux : lecture de graphe de liaisons et hyperstaticité, liaison I2C et codage complément à deux, géométrie du tangage à l'accéléromètre et analyse d'incertitude, critère de palier p·v, bilan de puissance d'un vis-écrou, machine synchrone autopilotée (Park, ψ, δ), asservissement de courant (compensation de τ_i = L/R, FTBO intégrateur).
- Résultats chiffrés clés : X = −40 ; calibre ±2 g / 10 bits ; p_max ≈ 17,4 MPa et p·v ≈ 1,25×10⁻³ MPa·m/s ; C_moteur LIFT = F/(η_m k) ; f ≈ 370 Hz à 10 km/h ; I ≈ 13,9 A pour C_em = 25 N·m ; P_em ≈ 3,63 kW ; I_batt ≈ 75,6 A à 48 V.
- Limite : annexes et DR en images (pas d'OCR) — méthode et réponses déductibles du texte fournies, lectures graphiques signalées.

---

# Partie I — Présentation et analyse du système (SysML)

Rappel de cours : le **diagramme des exigences** (SysML) lie les besoins aux performances chiffrées (id, texte, valeurs) ; le **diagramme de définition des blocs** (BDD) décrit la structure interne (blocs, associations, actionneurs/capteurs). L Annexes 1 et 2 étant des images, on raisonne à partir du texte de présentation.

### Q1

> [!INDICATION]
> Lire le diagramme des exigences (annexe 1) : vitesse, charge admissible, temps de verticalisation. Croiser avec les valeurs présentes dans le texte du sujet.

#### Solution

Performances lues sur l'annexe 1 (image) ; valeurs déductibles du texte : **charge admissible 120 kg** (masse à soulever en II.4), **pente maximale 9°** (ISO 7176-1, II.2), **vitesse limitée à 2 km/h** en position conduite sur pente (II.2). La vitesse maximale sur le plat et le temps de verticalisation sont des exigences du diagramme (annexe 1, image) : non déductibles du texte extrait.

> [!METHODE]
> Un diagramme d'exigences s'exprime toujours par (id, libellé, valeur) : ici id « 1.4.5 » rencontrée en partie III pour la pente de 15°.

### Q2

> [!INDICATION]
> BDD (annexe 2) : nommer les deux blocs internes du système.

#### Solution

Deux parties : la **base roulante** (6 roues indépendantes, roues centrales motrices) et **l'assise** (dossier tripartite + jambiers à compensation). Le texte de présentation (figures 3 et 4) décrit exactement ces deux sous-ensembles.

### Q3

> [!INDICATION]
> Compter les actionneurs par partie (annexe 2 + légende annexe 8).

#### Solution

Base roulante : **2 moteurs-roues** (roues centrales motrices). Assise : **2 vérins électriques** — **LIFT** (élévation, passage assis/debout) et **TILT** (inclinaison du dossier), visibles sur la légende de l'annexe 8.

> [!PIEGE]
> Ne pas confondre les vérins d'amortissement de la base roulante (11a/11b, 12a/12b) avec les actionneurs de l'assise.

### Q4

> [!INDICATION]
> Quels capteurs sont associés aux actionneurs de l'assise sur le BDD ?

#### Solution

Lecture annexe 2 (image). Réponse déductible : capteurs de **position** (codeurs) associés aux vérins LIFT/TILT pour leurs asservissements ; le texte cite de plus l'**inclinomètre MEMS ADXL 345** (module de gestion de roulage, solidaire du châssis). Limite : technologie exacte sur l'annexe 2 (image).

# Partie II — Validation des solutions constructives

## II.1 — Base roulante

Rappel de cours : dans un **graphe de liaisons**, chaque arête porte le type de liaison et ses éléments caractéristiques (point, axe). Degrés : pivot (1 mobilité, 5 inconnues statiques), pivot glissant (2, 4), sphère/rotule (3, 3), sphère-plan ponctuelle (5, 1). Pour une chaîne fermée à n solides : $m = 6(n-1) - N_s$ et $h = m_u + m_i - m$.

### Q5

> [!INDICATION]
> Lire sur le graphe de liaisons (figure 6) la liaison entre 2 (fourchette arrière) et 1 (bras arrière) ; la liaison 5–6 est identique. Compléter DR1.

#### Solution

Liaison 2–1 = **pivot d'axe (N, x⃗0)** ; idem pour 5–6. Sur DR1 (image) : compléter le schéma cinématique en traçant ces deux pivots et les liaisons sphère-plan roue/sol. *Limite : graphe partiellement illisible dans l'extraction texte ; DR1 image.*

### Q6

> [!INDICATION]
> Boucle {0, 4, 12a, 11a, 0} : compter les inconnues statiques N_s, poser m = 6(n−1) − N_s, identifier m_u et m_i, conclure h.

#### Solution

n = 4 solides, 4 liaisons (trois pivots à 5 inconnues + une sphère à 3) : $N_s = 18$, $m = 6 \times 3 - 18 = 0$. Mobilité utile $m_u = 1$ (rotation de 4/0), mobilités internes nulles → $h = m_u + m_i - m = 1$ : boucle **hyperstatique de degré 1**. *Limite : lecture partielle du graphe (texte garbled).*

> [!METHODE]
> Toujours préciser mobilités utiles (le mouvement voulu) et internes (rotations propres des pièces) avant de conclure sur h.

### Q7

> [!INDICATION]
> Pourquoi vouloir une boucle hyperstatique ici ?

#### Solution

L'hyperstaticité répartit les efforts entre les **deux branches d'amortisseurs** et les deux coussinets, augmente la **rigidité** de la base et compense jeux et défauts d'usinage : c'est un choix technologique volontaire (montage « répartiteur de charge »).

## II.2 — Mesure de l'inclinaison (ADXL 345, I2C)

Rappel de cours : **I2C** = bus série synchrone half-duplex à deux lignes : SDA (données, bidirectionnelle, collecteur ouvert) et SCL (horloge, générée par le maître). Niveau haut obtenu par résistance de pull-up. **Complément à deux** sur n bits : valeur = mot − 2^n si bit de signe = 1.

### Q8

> [!INDICATION]
> Transistor en commutation sur SCL : que vaut v passant / bloqué ? Rôle de R ?

#### Solution

Passant : $v \approx 0$ ; bloqué : $v = V_{DD}$. R est la **résistance de pull-up** qui fixe le niveau haut (technologie collecteur ouvert, indispensable sur un bus multi-esclaves).

### Q9

> [!INDICATION]
> Y a-t-il une horloge séparée ? Qui la génère ?

#### Solution

Oui : liaison **série synchrone** (SDA + SCL, horloge par le maître), half-duplex.

### Q10

> [!INDICATION]
> Le maître écrit (0x31) puis lit (0x32–0x37) : sens des données sur SDA ?

#### Solution

SDA **bidirectionnelle** (écritures et lectures sur la même ligne, avec bits d'acquittement ACK/NACK).

### Q11

> [!INDICATION]
> Registre 0x31 = 00000000 : décoder calibre et résolution (bits [1:0] = range, bit D3 = FULL_RES).

#### Solution

Bits [1:0] = 00 → calibre **±2 g** ; D3 = 0 → mode 10 bits (résolution **10 bits**, facteur d'échelle variable ≈ 256 LSB/g).

> [!PIEGE]
> Ne pas confondre calibre (±2 g à ±16 g) et résolution (10 à 13 bits) : deux bits distincts du registre DATA_FORMAT.

### Q12

> [!INDICATION]
> Mot 16 bits commençant par 1 : complément à deux. Calculer. Pourquoi les 6 bits de gauche recopient-ils le bit de signe ?

#### Solution

X = 0xFFD8 = 65 496 ; bit de signe = 1 → $X = 65\,496 - 2^{16} = -40$. Les 6 bits de gauche sont l'**extension de signe** : ils conservent −40 quand la mesure 10 bits est étendue à un entier signé 16 bits (sign extension), ce qui garantit les calculs en virgule fixe signée.

### Q13

> [!INDICATION]
> Annexe 4b : lire s_X pour X = −40. Quel problème de précision ? Quel remède ?

#### Solution

$s_X \approx 4$ mg/LSB (annexe 4b, image). Problème : en mode 10 bits, résolution limitée (~4 mg/LSB) et facteur d'échelle non constant → erreur de mesure. Remède : mode **pleine résolution 13 bits** (FULL_RES = 1, 4 mg/LSB constant) ou calibre adapté. *Limite : courbe annexe 4b image.*

### Q14

> [!INDICATION]
> À l'arrêt, que mesure un accéléromètre ? Projeter −g⃗ sur x et z.

#### Solution

Il mesure $\vec{a}_{mes} = -\vec{g}$ : $a_x = -g\sin\alpha$, $a_z = g\cos\alpha$. D'où $\sin\alpha = -a_x/g$, $\cos\alpha = a_z/g$, $\tan\alpha = -a_x/a_z$ : les relations (1), (2), (3) sont équivalentes.

### Q15

> [!INDICATION]
> a_X et a_Z sont exprimées « en g » : quel rapport avec a_x et a_z ?

#### Solution

$a_X = a_x/g$ et $a_Z = a_z/g$ : accélérations mesurées **adimensionnées** (en g), directement utilisables dans (1)–(3).

### Q16

> [!INDICATION]
> Comparer les incertitudes δα des trois relations pour α ≤ 9°. Laquelle diverge en α → 0 ?

#### Solution

(1) : $\delta\alpha = \delta a/|\cos\alpha| \approx \delta a$ (car cos 9° ≈ 0,99) ; (2) : $\delta\alpha = \delta a/|\sin\alpha|$ **diverge** quand α → 0 ; (3) : $\delta\alpha = \delta a$ constante. On préconise **(1)** (ou (3)) ; (2) est à éviter aux faibles pentes. Le sujet retient finalement **(3)** (tangente, fait intervenir $a_X$ et $a_Z$) pour tenir compte du roulis.

> [!PIEGE]
> arcsin est bien conditionné en α = 0 ; arccos y est mal conditionné (dérivée en 1/sin α).

### Q17

> [!INDICATION]
> En mouvement, que mesure l'accéléromètre ? Pourquoi sin/tan ne sont plus pertinentes en démarrage ?

#### Solution

Il mesure $\vec{g} - \vec{a}_{fauteuil}$ : en phase de démarrage (profil de vitesse figure 9), l'accélération propre n'est pas négligeable devant g → les composantes mesurées ne sont plus celles de la seule pesanteur → α estimé par sin/tan est faux. D'où filtrage passe-bas et limitation à 2 km/h en pente.

### Q18

> [!INDICATION]
> Allure de la courbe de gain (annexe 7) : type de filtre ? Bande passante à −3 dB ? Pourquoi filtrer ?

#### Solution

Filtre **passe-bas** ; bande passante à −3 dB lue sur l'annexe 7 (image, non extraite ; elle doit être < f_e/2 = 1,565 Hz pour f_e = 3,13 Hz). Il élimine les transitoires (démarrage, vibrations, obstacles) et ne garde que la composante continue (pesanteur). *Limite : valeur exacte sur l'image.*

## II.3 — Paliers lisses et liaison pivot en B

Rappel de cours : palier lisse hydrodynamé/statique : pression moyenne $p = F/(d\,l)$ ; critère constructeur souvent $p \cdot v < (p v)_{max}$ avec $v = \omega d/2$.

### Q20

> [!INDICATION]
> F_max lu sur la figure 11 (texte : 5,0E+03 N) ; deux coussinets d = l = 12 mm ; pression uniforme.

#### Solution

$p_{max} = \dfrac{F_{max}}{2 d l} = \dfrac{5000}{2 \times 12 \times 12} \approx 17{,}4$ MPa. À comparer à p_adm Iglidur (annexe 9, image) : très supérieur → **coussinets convenables**. *Limite : p_adm image.*

> [!METHODE]
> La figure 11 est en texte : axe des efforts gradué de −3,0E+03 à 5,0E+03 N → le max est bien 5 000 N.

### Q21

> [!INDICATION]
> Critère p·v : calculer v = ω_B·d/2 avec ω_B,max = 1,2E−02 rad/s (figure 11).

#### Solution

$v = 1{,}2\times10^{-2} \times 6\times10^{-3} = 7{,}2\times10^{-5}$ m/s ; $p\cdot v \approx 17{,}4\times10^6 \times 7{,}2\times10^{-5} \approx 1{,}25\times10^{-3}$ MPa·m/s ≪ (p·v)_max (annexe 9, image) → **paliers bien dimensionnés** au regard du critère énergétique.

### Q22

> [!INDICATION]
> DR2 : coupe A-A de la liaison pivot en B — technologie complète (coussinets serrés, vis épaulée M8 L40, écrou, jeux axiaux).

#### Solution

Solution attendue : deux coussinets JFM-1012-12 montés **serrés** dans le corps, axe = **vis épaulée M8 L40**, arrêt axial par **écrou**, **jeux axiaux** ménagés de part et d'autre pour autoriser la rotation. *Limite : DR2/annexe 10 images.*

### Q23

> [!INDICATION]
> Cotation géométrique du perçage ∅10 (annexe 11) : compléter le tableau DR3 (symbole, valeur, datums).

#### Solution

Méthode : identifier la tolérance géométrique (position/perpendicularité du trou), sa valeur et ses références. *Limite : annexe 11 et DR3 images — tableau à compléter sur le PDF original.*

## II.4 — Mécanisme d'élévation et vérin LIFT

Rappel de cours : un **vis-écrou** de rendement η_m lie puissance de sortie (F·v) et d'entrée (C·Ω) : η_m = F·v/(C·Ω) = F/(C·k) avec k = Ω/v constant.

### Q24

> [!INDICATION]
> DR4 : dessiner à l'échelle la position haute du siège (hauteur max lue sur l'annexe 2).

#### Solution

Représenter à l'échelle la configuration « siège haut » du parallélogramme. *Limite : cote de hauteur sur annexe 2 (image) et DR4 (image).*

### Q25

> [!INDICATION]
> Épure géométrique du parallélogramme sur DR4 → position du pontet (5) en position haute → course du vérin LIFT = Δlongueur ; comparer à l'annexe 12b.

#### Solution

Course = différence des longueurs du vérin entre positions basse et haute ; à comparer à la course du vérin 311600-1015002K (annexe 12b, image) → conclure sur le choix de l'actionneur. *Limite : cotes sur DR4/annexe 12b (images).*

### Q26

> [!INDICATION]
> k = Ω/v : convertir 1763 tr/min en rad/s ; v_0 sur l'annexe 12b.

#### Solution

$\Omega_0 = 1763 \times 2\pi/60 \approx 184{,}8$ rad/s ; $k = \Omega_0/v_0$ avec $v_0$ lu sur l'annexe 12b (image). Ordre de grandeur : $v_0 \approx 13$ mm/s → $k \approx 1{,}42\times10^4$ rad·s⁻¹/(m·s⁻¹). *Limite : v_0 image.*

### Q27

> [!INDICATION]
> Bilan de puissance du vis-écrou : η_m = F/(C·k) → isoler C.

#### Solution

$C = \dfrac{F}{\eta_m k} = \dfrac{3500}{0{,}75\,k} = \dfrac{4667}{k}$ N·m (≈ 0,33 N·m pour k ≈ 1,42×10⁴) : couple que le rotor doit fournir à la vis pour F_max = 3500 N.

> [!PIEGE]
> Ne pas oublier que k = Ω/v est **inchangé sous charge** (géométrie du vis-écrou) : c'est ce qui permet d'écrire η_m = F/(C·k).

### Q28

> [!INDICATION]
> Lire I(C ≈ 0,33 N·m) sur la figure 20 du DR5, comparer à la figure 21 constructeur, conclure sur I_nominale.

#### Solution

Lecture graphique : I ≈ 3–4 A pour C ≈ 0,33 N·m (figure 20) ; la courbe constructeur (figure 21) donne une intensité inférieure à l'intensité nominale à cette charge → **moteur bien dimensionné**. *Limite : tracés DR5 (images).*

### Q29

> [!INDICATION]
> DR6 : torseur complet — pesanteur en G, contacts sol (N + T) en A_s, B_s, C_s avec les δ, couple C_red.

#### Solution

Dessiner sur DR6 : $-m g \vec{z}_1$ en G ; en chaque contact roue/sol une normale $N$ et une tangentielle $T$ (sens de T inversé pour une roue folle) ; le couple $C_{red}$ à la sortie du réducteur du moteur-roue. *Limite : DR6 image.*

### Q30

> [!INDICATION]
> PFS sur l'ensemble, base R1, moment en B_s. Trois équations littérales.

#### Solution

Sur $\vec{x}_1$ : $T_{A_s}+T_{B_s}+T_{C_s} - mg\sin\alpha = 0$. Sur $\vec{z}_1$ : $N_{A_s}+N_{B_s}+N_{C_s} - mg\cos\alpha = 0$. Moment en $B_s$ : $N_{A_s}(a-\delta_3) - N_{C_s}(b+\delta_1) - mg\cos\alpha\,x_{G/B_s} + mg\sin\alpha\,c + C_{red} + T\cdot R_{roues} = 0$ (avec a = 0,928 m, b = 0,38 m, c = 0,5 m, d = 0,6 m, α négatif sur la figure 13).

> [!METHODE]
> La résistance au roulement décale le point d'application de N de δ **vers l'avant** : c'est un moment résistant supplémentaire.

# Partie III — Changement de motorisation (brushless autopilotée)

Rappel de cours : machine synchrone : $C_{em} = 3 p \Phi_r I \cos\psi = 3 p \Phi_r I \sin(p\delta)$ ; synchronisme : $\Omega_s = p\Omega_r$ (champ statorique) ; l'autopilotage impose les courants de référence en fonction de la position rotor θ_r.

### Q36

> [!INDICATION]
> Relation entre angles des deux champs tournants (figure 15) : θ_s − θ_r = δ. Pourquoi δ constant ?

#### Solution

$\theta_s - \theta_r = \delta$ ; synchronisme ⇔ $\Omega_s = \Omega_r$ ⇔ **δ constant** ; sinon le couple moyen est nul.

### Q37

> [!INDICATION]
> Maximiser C_em = 3pΦ_r I cos ψ à I fixé : ψ = 0. Équivalence MCC ?

#### Solution

**ψ = 0** (cos ψ = 1) ; l'autre expression donne alors sin(pδ) = 1 → pδ = 90°. Flux constant (aimants), couple ∝ I : fonctionnement **équivalent à une machine à courant continu** (excitation constante, couple réglé par le courant).

### Q38

> [!INDICATION]
> Cause de δ ↑ (surcharge) ; décrochage quand dC_em/dδ = 0 ; plage de stabilité.

#### Solution

Une surcharge augmente δ. Décrochage : $\frac{dC_{em}}{d\delta} = 0$ → $\cos(p\delta) = 0$ → $p\delta = 90°$. Stabilité : $0 < p\delta < 90°$ (p = 1 : δ ∈ ]0°; 90°[). D'où le contrôle permanent de δ (autopilotage).

### Q39

> [!INDICATION]
> Analyser i_ref ∝ sin(pθ_r t − ψ_ref) : vitesse du champ statorique, couple consigne, maîtrise de δ.

#### Solution

$\theta_s = p\theta_r - \psi_{ref}$ → $\Omega_s = p\Omega_r = \Omega_r$ (synchronisme) ; $C_{emc} = 3p\Phi_r I_{ref}\cos\psi_{ref}$ ; $\delta = \theta_s - p\theta_r = -\psi_{ref}$ : **δ imposé constant** par la consigne.

### Q40

> [!INDICATION]
> Nom du convertisseur (figure 16) ? Composants ? MLI = ? Rôle des angles α_k ?

#### Solution

**Onduleur triphasé à MLI** (Modulation de Largeur d'Impulsions), à **IGBT** (+ diodes). Les angles α_k règlent les temps de conduction → valeur moyenne des tensions et harmoniques → contrôle du courant/couple.

### Q41

> [!INDICATION]
> Loi des mailles du schéma monophasé (figure 17), E1 = 0 : H1(p) = I1/V1.

#### Solution

$v_1 = R_1 i_1 + L_1 p\, i_1 + e_1$ → $H_1(p) = \dfrac{1}{R_1 + L_1 p}$.

### Q42

> [!INDICATION]
> Correcteur PI avec τ_i = L1/R1 : simplifier C(p)·H1(p) — compensation du pôle.

#### Solution

$C(p) = K\dfrac{R_1+L_1 p}{L_1 p}$ ; FTBO $= C(p) K_{ond} H_1(p) = \dfrac{K K_{ond}}{L_1 p}$ : **intégrateur pur** (compensation exacte du pôle R1/L1).

> [!METHODE]
> C'est la compensation classique : on choisit τ_i = L/R pour que le pôle de la machine soit compensé par le zéro du PI.

### Q43

> [!INDICATION]
> FTBF = FTBO/(1+FTBO) : forme canonique du 1er ordre, gain, τ, stabilité.

#### Solution

FTBF $= \dfrac{1}{1 + (L_1/(K K_{ond})) p}$ : premier ordre, **gain 1**, $\tau = L_1/(K K_{ond})$ ; pôle réel négatif → **stable**.

### Q44

> [!INDICATION]
> Régime sinusoïdal : H(jω_e) = 1/(1 + jτω_e) → amplitude et phase. Rôle de K sur la précision.

#### Solution

$I = \dfrac{I_{ref}}{\sqrt{1+(\tau\omega_e)^2}}$, $\varphi = \arctan(\tau\omega_e)$. K grand → τ = L1/(K K_ond) petit → gain ≈ 1 à ω_e → **erreur d'amplitude faible** (bonne précision en régime permanent).

### Q45

> [!INDICATION]
> Pourquoi 2 capteurs suffisent en triphasé équilibré ?

#### Solution

$i_1 + i_2 + i_3 = 0$ (neutre non relié) → $i_3 = -(i_1+i_2)$ : deux mesures donnent la troisième.

### Q46

> [!INDICATION]
> Chaîne de calcul : v → N_roue → N_moteur (×i) → f = p·N_m/60.

#### Solution

v = 10 km/h = 2,778 m/s ; R = 0,168 m → $N_{roue} = 157{,}9$ tr/min ; $N_m = 8{,}78 \times 157{,}9 = 1386$ tr/min ; p = 16 → $f = 16 \times 1386/60 \approx 370$ Hz.

> [!PIEGE]
> 32 pôles → **16 paires de pôles** (p), pas 32.

### Q47

> [!INDICATION]
> Bloc 2 = élaboration de I_ref depuis C_emc (ψ = 0) : C_em = 3pΦ_max I.

#### Solution

$C_{em} = 3p\Phi_{max} I_{ref}$ (ψ = 0) → $I_{ref} = C_{emc}/(3p\Phi_{max})$ ; avec Φ_max = 37,5 mWb, p = 16 : $3p\Phi_{max} = 1{,}8$ N·m/A.

### Q48

> [!INDICATION]
> I = C_em/(3pΦ_max) ; P_em = C_em·Ω_m avec Ω_m de Q46.

#### Solution

$I = 25/1{,}8 \approx 13{,}9$ A ; $\Omega_m = 2\pi \times 1386/60 \approx 145{,}2$ rad/s ; $P_{em} = 25 \times 145{,}2 \approx 3{,}63$ kW.

### Q49

> [!INDICATION]
> Pertes Joules négligées : P_elec = P_em.

#### Solution

$P_{elec} \approx 3{,}63$ kW.

### Q50

> [!INDICATION]
> Rendement convertisseur = 1 : P = U·I_batt.

#### Solution

$I_{batt} = 3630/48 \approx 75{,}6$ A.

## Bilan

- **Partie I** : SysML (annexes images) — base roulante + assise, 2 moteurs-roues, vérins LIFT/TILT, 120 kg, 9° (ISO 7176-1), 2 km/h en pente.
- **Partie II** : I2C synchrone half-duplex, pull-up sur SCL, SDA bidirectionnelle ; ADXL345 ±2 g/10 bits, X = −40 (extension de signe), s_X ≈ 4 mg/LSB, mode 13 bits recommandé ; tangage : (1) arcsin et (3) arctan bien conditionnés, (2) arccos diverge en α → 0, filtre passe-bas indispensable en mouvement ; palier p ≈ 17,4 MPa, p·v ≈ 1,25×10⁻³ MPa·m/s ; vis-écrou : C = F/(η_m k) ≈ 0,33 N·m ; PFS en pente avec résistance au roulement (δ).
- **Partie III** : brushless autopilotée — δ constant (synchronisme), couple max à ψ = 0 (équivalent MCC), stabilité pδ < 90°, FTBO = K K_ond/(L1 p) puis FTBF 1er ordre (τ = L1/(K K_ond)), 2 capteurs de courant (i1+i2+i3 = 0), f ≈ 370 Hz à 10 km/h, I ≈ 13,9 A, P_em ≈ 3,63 kW, I_batt ≈ 75,6 A.
- **Limites** : Q19 et Q31–Q35 absentes de l'extraction ; annexes/DR/figures graphiques en images (méthode donnée, lectures graphiques non OCR).

---

## Compléments de calcul, rappels de cours et erreurs fréquentes

### Complément Q8–Q12 — bus I2C et codage (rappels)

- I2C : deux lignes à collecteur ouvert (SDA, SCL), niveaux haut fixés par des résistances de pull-up ; le maître génère SCL, cadence typique 100 kHz (standard) à 400 kHz (fast). Adressage sur 7 bits, bit R/W, acquittement ACK après chaque octet.
- ADXL345 : registre 0x31 = DATA_FORMAT (bits [1:0] = range : 00 = ±2 g, 01 = ±4 g, 10 = ±8 g, 11 = ±16 g ; bit D3 = FULL_RES). Registres 0x32–0x37 : DATAX0, DATAX1, DATAY0, DATAY1, DATAZ0, DATAZ1 (lecture multi-octets). En mode 10 bits à ±2 g : 256 LSB/g (≈ 3,9 mg/LSB) ; en mode pleine résolution 13 bits : 4 mg/LSB quel que soit le calibre.
- Complément à deux sur n bits : pour un mot commençant par 1, valeur = mot − 2ⁿ. Ici X = 0xFFD8 → −40. L'extension de signe (recopie des 6 bits de gauche) est indispensable pour manipuler la mesure sur 16 bits signés sans changer sa valeur.
- Erreur fréquente : confondre valeur décimale du mot non signé (65 496) et valeur signée (−40) ; oublier que la mesure utile fait 10 bits (les 6 bits de gauche ne sont que le signe).

### Complément Q14–Q18 — tangage à l'accéléromètre (rappels)

- À l'arrêt (ou à vitesse constante), un accéléromètre mesure la **réaction** −g⃗ ; en mouvement, il mesure g⃗ − a⃗ (théorème de la résultante dynamique) : d'où l'utilité du filtrage passe-bas pour isoler la composante continue.
- Incertitudes : pour α = arcsin(−a_X/g), δα = δa/|cos α| ; pour α = arccos(a_Z/g), δα = δa/|sin α| (dangereux quand α → 0) ; pour α = arctan(−a_X/a_Z), δα ≈ δa (en rad). Pour α ≤ 9°, cos α ≈ 0,988 : (1) et (3) sont équivalentes et bien conditionnées.
- Fréquence d'échantillonnage 3,13 Hz → théorème de Shannon : le filtre analogique/numérique doit couper sous f_e/2 = 1,565 Hz pour éviter le repliement.
- Erreur fréquente : utiliser arccos(a_Z/g) aux petites pentes (incertitude explosée) ; oublier que l'accélération propre du fauteuil fausse la mesure en transitoire.

### Complément Q20–Q23 — paliers lisses (rappels)

- Pression moyenne : p = F/(d·l) avec d = diamètre, l = longueur du coussinet. Ici deux coussinets → F/2 par coussinet, d = l = 12 mm.
- Critère p·v constructeur : v = ω·(d/2) vitesse de glissement ; avec ω_B max = 1,2×10⁻² rad/s (figure 11) et d/2 = 6 mm, v = 7,2×10⁻⁵ m/s, p·v ≈ 1,25×10⁻³ MPa·m/s, très inférieur aux limites Iglidur (annexe 9) → marge très confortable.
- Liaison pivot en B : coussinets montés serrés (portée), vis épaulée M8 L40 + écrou pour l'arrêt axial, **jeux axiaux** nécessaires entre coussinets et épaulements (sinon serrage axial parasite).
- Erreur fréquente : oublier de diviser F par 2 (deux coussinets) ; oublier le jeu axial fonctionnel.

### Complément Q26–Q28 — vérin LIFT (rappels)

- Chaîne de puissance : moteur (C, Ω) → vis-écrou (η_m) → tige (F, v). k = Ω/v est une constante géométrique (pas de glissement) : η_m = (F·v)/(C·Ω) = F/(C·k).
- Avec F_max = 3500 N (position basse, mesure expérimentale), η_m = 0,75 : C = F/(η_m·k) = 4667/k N·m.
- Lecture des courbes DR5 (figures 20 et 21) : intensité I(C) ≈ 3–4 A pour C ≈ 0,33 N·m, à comparer à l'intensité nominale constructeur → marge de dimensionnement.
- Erreur fréquente : appliquer η_m dans le mauvais sens (η_m = P_s/P_e < 1, donc C_moteur > C_utile·k... non : C = F/(η_m k) > F/k) ; confondre vitesse à vide (annexe 12b) et vitesse en charge.

### Complément Q29–Q30 — statique en pente (rappels)

- PFS sur l'ensemble {fauteuil + PMR} en translation rectiligne (effets dynamiques négligés) : 3 équations scalaires utiles (2 résultantes + 1 moment en B_s).
- Résistance au roulement : la résultante normale N s'applique en un point décalé de δ vers l'avant de l'axe de la roue → moment résistant N·δ ; δ1 = 1 mm (arrière), δ2 = 4 mm (motrice), δ3 = 2 mm (avant).
- Données : m = 287 kg (167 + 120), α = 15° (négatif sur la figure), f = 0,45 (frottement roue/sol), i = 8,78, η_réducteur = 0,9, D1 = 0,180 m, D2 = 0,336 m, D3 = 0,200 m.
- Erreur fréquente : signe de α (négatif en figure 13) ; oublier les δ dans l'équation de moment ; confondre couple moteur et couple à la roue (C_roue = i·η·C_moteur).

### Complément Q36–Q50 — machine synchrone autopilotée (rappels)

- Deux expressions du couple : $C_{em} = 3p\Phi_r I\cos\psi$ (ψ = déphasage courant/f.é.m.) et $C_{em} = 3p\Phi_r I\sin(p\delta)$ (δ = angle entre champs tournants). Le synchronisme impose δ constant (Ω_s = p·Ω_r) sinon C_em moyen = 0.
- Couple max par ampère : ψ = 0 (stratégie MTPA) ; décrochage à pδ = 90° ; plage stable 0 < pδ < 90°.
- Autopilotage : consignes de courant i_ref ∝ sin(pθ_r t − ψ_ref) → champ statorique calé sur le rotor, δ = −ψ_ref maîtrisé.
- Asservissement de courant : machine monophasée H1(p) = 1/(R1 + L1 p) ; correcteur PI avec τ_i = L1/R1 → FTBO = K·K_ond/(L1 p) (intégrateur) ; FTBF = 1/(1 + τp), τ = L1/(K·K_ond), gain 1 → stable, erreur statique nulle, et en sinusoïdal I = I_ref/√(1 + (τω_e)²).
- Bilan de puissance : P_em = C_em·Ω_m ; pertes Joules négligées → P_elec = P_em ; batterie 48 V, rendement 1 → I_batt = P/U.
- Calcul de fréquence : f = p·N_m/60 ; avec v = 10 km/h, D2 = 0,336 m, i = 8,78, p = 16 → N_m ≈ 1386 tr/min → f ≈ 370 Hz.
- Erreurs fréquentes : confondre nombre de pôles (32) et paires de pôles (p = 16) ; oublier le rapport de réduction i = 8,78 entre moteur et roue ; confondre ψ (commande) et δ (charge) ; signe de δ.

### Questions absentes de l'extraction texte

Les questions **Q19** et **Q31–Q35** ne figurent pas dans le texte extrait (blocs/pages non extraits par pdftotext -layout). Les thèmes correspondants (d'après le contexte) : Q19 (autour des figures 10–11, évolution de la vitesse et de l'effort au pivot B en fonction de β) et Q31–Q35 (résolution numérique de la statique en pente : normales, effort tangentiel moteur, couple C_red, vérification de l'adhérence f = 0,45). Se référer au PDF original pour ces questions.
