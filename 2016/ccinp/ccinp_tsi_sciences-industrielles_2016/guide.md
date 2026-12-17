# CCINP TSI — Sciences industrielles 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Étude du **télésiège débrayable 6 places « Biollay »** (Poma, Courchevel), débit maximal 3 300 personnes/heure : 4 parties indépendantes, questions Q1 à Q33, durée 6 h, calculatrices autorisées. Répartition indicative des points : partie I 40 %, II 15 %, III 20 %, IV 25 % — **traiter le sujet dans l'ordre**.

- **Partie I** : asservissement de vitesse du câble — chaîne de gains, capteur (génératrice tachymétrique + CAN), MCC, variateur, dynamique de l'ensemble, correcteur PI. Beaucoup de questions de cours rapides en début de partie.
- **Partie II** : moteurs de secours asynchrones — couple nécessaire, modèle de la MAS, mode dégradé.
- **Partie III** : statique du câble (tensions) puis chaîne de mesure (capteur, fil, CAN) et filtrage.
- **Partie IV** : RDM de l'axe de pince (poutre en flexion, hyperstatisme) puis technologie (paliers lisses).

**Notions du programme mobilisées** : asservissement linéaire (FTBO, marges, temps de réponse), capteurs et CAN (quantum, résolution), machine à courant continu (fcem, couple, variateur 4 quadrants), machine asynchrone (glissement, essais, couple), statique du câble et RDM (torseurs, flexion, coefficient de sécurité), électronique de filtrage (passe-bas, gabarit en dB), liaisons parfaites et hyperstatisme.

**Gestion du temps** : la partie I est longue mais très guidée ; les parties II–IV sont plus courtes et comportent des calculs numériques à mener posément. Garder du temps pour la partie IV (RDM + technologie). **Limite de l'extraction** : annexes 1–6 et DR1–DR4 sont des images sans texte (pdftotext sans OCR) ; suivre la méthode indiquée et lire les valeurs sur le sujet PDF original.

**Difficulté** : la partie I enchaîne beaucoup de petites questions (gagne-points) ; la partie II demande de résoudre une équation quadratique en g = R2′/u ; la partie III mélange statique du câble et électronique ; la partie IV combine hyperstatisme, PFS et RDM. **Questions à ne pas manquer** : Q1 (débit, immédiat), Q12 (TEC + couple résistant), Q15 (couple des secours), Q28 (PFS), Q30 (contrainte max).

## Partie I — Validation des performances en vitesse du câble

Données (tableau 1) : Qs = 3300 p/h, H = 364 m, L = 1668 m, μc = 8 kg/m, v_c = 5,5 m/s, Np = 6 pers., d = 36 m, m_v = 530 kg, m_6p = 480 kg, r = 59,1, Rp = 2,45 m, Ia = 17,3 kg·m², Iv = 20 kg·m², Ir = 4 kg·m², Ipp = 16108 kg·m², Ippr = 14134 kg·m². CdC : ΔV = 0,005 m/s, erreur statique < 0,1 m/s, t_r5% < 40 s, marge de phase ≥ 45°.

**Rappel de cours** : chaîne d'asservissement (consigne → adaptateur → correcteur → actionneur → système → capteur) ; un gain K se lit « sortie/entrée » dans les unités SI ; la résolution d'une chaîne de mesure se propage en multipliant les gains ; TEC : dEc/dt = puissances. **Compléments** : le réducteur de rapport r = ω_m/ω_p = 59,1 a pour gain K_r = ω_p/ω_m = 1/r (il réduit la vitesse, donc K_r < 1) ; la poulie-câble a pour gain son rayon R_p (v = R_p·ω_p sans glissement) ; la génératrice tachymétrique RE.0444R a pour gain K_g = 30 V/1000 tr/min. Le variateur SIMOREG alimente l'induit en triphasé 3×500 V redressé commandé : U_m = (3√2·U/π)·cosψ, avec ψ l'angle de retard à l'amorçage des thyristors (0 ≤ ψ ≤ 180°). Le modèle du MCC (excitation constante) : u_m = e + R·i + L·di/dt, e = K_e·ω, C_m = K_t·i, avec K_e = K_t = KΦ en SI.

### Q1

> [!INDICATION]
> Combien de sièges passent par heure ? Combien de personnes par siège ?

> [!INDICATION]
> Un siège passe toutes les d/v_c secondes ; par heure il y a 3600 s.

#### Solution

$$Q_s = \frac{3600\,v_c\,N_p}{d} = \frac{3600\times5{,}5\times6}{36} = \boxed{3300\ \text{p/h}}$$

Le CdC (3300 p/h) est exactement atteint à la vitesse de consigne → **respecté**.

> [!METHODE]
> Débit = (nombre de sièges par heure) × (personnes par siège) ; un siège passe toutes les d/v_c secondes.

### Q2

> [!INDICATION]
> K_r = ω_p/ω_m (le réducteur réduit : r = ω_m/ω_p = 59,1). K_c relie v à ω_p sans glissement : v = R_p ω_p.

#### Solution

$K_r = 1/r = 1/59{,}1 = \boxed{1{,}69\cdot10^{-2}}$ (sans unité) ; $K_c = R_p = \boxed{2{,}45\ \text{m}}$.

### Q3

> [!INDICATION]
> La résolution se propage à travers la chaîne : Δv = K_c·K_r·Δω_m. Convertir rad/s en tr/min (×60/2π).

> [!INDICATION]
> Quantum q = plage/2^n ; la génératrice donne 30 V pour 1000 tr/min.

#### Solution

a. Δω_m = 5·10⁻³/(2,45/59,1) = 0,1206 rad/s → **ΔN_m = 1,15 tr/min**.

b. q = 20/65536 = 3,05·10⁻⁴ V ; K_g = 30/1000 = 0,03 V/(tr/min) → ΔN = q/K_g = **1,02·10⁻² tr/min**.

c. Δv = K_c K_r (2π/60) q ≈ **1,3·10⁻⁶ m/s** ≪ 5·10⁻³ m/s → génératrice **validée**.

> [!METHODE]
> Chaîne de mesure : résolution en tr/min du CAN = q/K_g, puis ramenée au câble par K_c·K_r·(2π/60). Le résultat (1,3 µm/s) est très inférieur à la résolution exigée (5 mm/s) : la chaîne de mesure est sur-dimensionnée, c'est rassurant.

> [!PIEGE]
> Le CAN couvre ±10 V, soit une plage de 20 V : ne pas diviser par 2^16 avec 10 V de plage. La résolution obtenue est bien meilleure que demandée : c'est le but.

### Q4

> [!INDICATION]
> K_g en V·s/rad : 0,03 V/(tr/min) × 60/(2π). Pour comparer u_a et u_th, il faut K_a = K_c K_r K_g.

#### Solution

a. $K_g = 0{,}03\times60/(2\pi) = \boxed{0{,}286\ \text{V·s/rad}}$.

b. $K_a = K_c K_r K_g = 2{,}45\times(1/59{,}1)\times0{,}286 = \boxed{1{,}19\cdot10^{-2}\ \text{V·s/m}}$ : ainsi u_a = K_a·v_c et u_th = K_a·v sont directement comparables en volts.

> [!PIEGE]
> K_a s'obtient en composant les gains de toute la chaîne consigne→capteur : K_a = K_c·K_r·K_g, pas K_g seul.

### Q5

> [!INDICATION]
> Inconvénient bien connu du MCC : balais + collecteur. Alternative moderne : ?

#### Solution

Entretien des balais/collecteur (usure, étincelles, maintenance), encombrement. Alternative : **moteur asynchrone triphasé + variateur de fréquence** (ou brushless).

### Q6

> [!INDICATION]
> Régime permanent : dérivée nulle → U = E + R·I. Le couple utile se déduit de P_u = C_u·Ω_n.

#### Solution

a. $U_m = e + Ri + L\,di/dt$ ; permanent : $E_n = 520 - 0{,}014\times1430 = \boxed{500\ \text{V}}$ ; Ω_n = 2π×1273/60 = 133,4 rad/s ; $K\Phi = 500/133{,}4 = \boxed{3{,}75\ \text{V·s/rad}}$.

b. $C_e = K\Phi I_n = \boxed{5361\ \text{N·m}}$ ; $C_u = P_u/\Omega_n = 673000/133{,}4 = \boxed{5046\ \text{N·m}}$ ; $C_p = \boxed{315\ \text{N·m}}$.

> [!METHODE]
> En MCC à flux constant : E = K_e·Ω et C = K_t·I avec K_e = K_t = KΦ (en SI). Les pertes se lisent comme différence C_e − C_u. Remarque : C_p ≈ 315 N·m est proche des 320 N·m retenus ensuite pour le fonctionnement déclassé en altitude.

### Q7

> [!INDICATION]
> Antiparasitage = filtrage passif : quel dipôle ?

> [!INDICATION]
> U_m = (3√2 U/π)·cosψ : max à ψ = 0, min à ψ = 180°. Au démarrage E = 0 (Ω = 0).

#### Solution

a. Condensateurs (et/ou inductances).

b. U_m = 675,2·cosψ V → **U_m,max = +675 V, U_m,min = −675 V** ; ψ_n = arccos(520/675,2) ≈ **39,6°**.

c. U_d,max = R·I_max = 0,014×2000 = 28 V → ψ_d = arccos(28/675,2) ≈ **87,6°**.

> [!PIEGE]
> Au démarrage le moteur est à l'arrêt : la fcem E est nulle, la tension maximale admissible est donc R·I_max et pas U_n.

### Q8

> [!INDICATION]
> À couple imposé, KΦ′ = C′/I′ ; puis E′ = KΦ′·Ω_n et U′_m = E′ + R·I′. KΦ ∝ I_e pour le courant d'excitation.

#### Solution

a. KΦ′ = 5050/1200 = 4,21 ; E′ = 4,21×133,4 = 561 V ; **U′_m = 561 + 16,8 = 578 V** ; ψ′_n = arccos(578/675,2) ≈ **31,1°**.

b. I′_e = 11×4,21/3,75 = **12,3 A**.

### Q9

> [!INDICATION]
> Passer les 3 équations en Laplace (CI nulles : L·di/dt → Lp·I). DR1 : un bloc par équation.

#### Solution

a. $U_m(p) = (R+Lp)I(p) + K_e\Omega(p)$ ; $E(p) = K_e\Omega(p)$ ; $C_m(p) = K_t I(p)$.

b. DR1 (image) : bloc 1 = 1/(R+Lp), entrée (U_m − E), sortie I ; bloc 2 = K_e ; bloc 3 = K_t.

### Q10

> [!INDICATION]
> Masse linéique = masse du câble + masse des sièges par mètre + masse des skieurs par mètre. À la descente, seuls 30 % des sièges sont chargés.

#### Solution

$$\mu_m = \mu_c + \frac{m_v+m_{6p}}{d} = 8+\frac{1010}{36} = \boxed{36{,}1\ \text{kg/m}}$$

$$\mu_d = \mu_c + \frac{m_v+0{,}3m_{6p}}{d} = 8+\frac{674}{36} = \boxed{26{,}7\ \text{kg/m}}$$

(cohérent avec les valeurs retenues ensuite : 36,1 et 26,7 kg/m).

> [!PIEGE]
> Même vides, les sièges pèsent m_v : à la descente, ce n'est pas 0,3×(m_v+m_6p), mais m_v + 0,3×m_6p.

### Q11

> [!INDICATION]
> Ec = ½ Σ J_i ω_i² ; tout exprimer en fonction de ω_m (v = R_p ω_m/r). Les puissances : couple moteur + poids et frottements des deux brins de câble.

#### Solution

a. $I_{eq} = I_a+I_v+I_r+I_{pp}+I_{ppr} + (\mu_m+\mu_d)L(R_p/r)^2 = 30283{,}3 + 62{,}8\times1668\times(2{,}45/59{,}1)^2 \approx \boxed{3{,}05\cdot10^{4}\ \text{kg·m}^{2}}$.

b. $P = C_m\omega_m - F_{res}v$, $F_{res} = (\mu_m-\mu_d)gL\sin\alpha + 0{,}03(\mu_m+\mu_d)gL$ (sinα = H/L) ; P_int = 0 (liaisons parfaites).

> [!METHODE]
> Les masses réparties du câble se ramènent comme des inerties de translation : ½ μ L v² = ½ μ L (R_p/r)² ω_m².

### Q12

> [!INDICATION]
> TEC : dériver Ec = ½ I_eq ω_m². Le couple résistant s'obtient en écrivant la puissance des efforts extérieurs.

> [!INDICATION]
> Bloc 4 du DR1 : Ω(p) = (C_m − C_r)/(I_eq·p).

#### Solution

a. $I_{eq}\dot\omega_m = C_m - C_r$ avec $C_r = F_{res} R_p/r \approx \boxed{2660\ \text{N·m}}$ (cohérent avec la valeur forfaitaire de l'énoncé).

b. DR1 (image) : bloc 4 = 1/(I_eq·p), entrée (C_m − C_r), sortie Ω.

### Q13

> [!INDICATION]
> Sur la réponse indicielle (DR2) : lire l'écart final et le temps où la courbe entre dans la bande à 5 %.

#### Solution

a. ε(∞) = v_c − v(∞) et t_r5% lus sur le DR2 (image) pour v_c = 5,5 m/s.

b. Comparer à < 0,1 m/s et < 40 s → conclure. *Valeurs sur le DR2 (image).*

### Q14

> [!INDICATION]
> Marge de phase = 180° + phase de la FTBO à la pulsation où le gain vaut 0 dB.

#### Solution

a. M_φ lue sur le DR3 (image) au croisement du gain 0 dB.

b. Comparer à 45° → valider ou non les gains K_P = 20, K_i = 10. *Lecture sur le DR3 (image).*

## Partie II — Validation du choix des moteurs de secours

Données (tableau 2) : 2 moteurs SIEMENS 75 kW, U = 400 V, I = 133 A, f = 50 Hz, Nn = 2978 tr/min, Pu = 75 kW, r1 = 32,7, Zc = 220, Zp = 16, Rp = 2,45 m ; T_B = 337 kN (début) puis 282 kN (fin), T_A = 260 kN.

**Rappel de cours** : MAS triphasée : Ns = 60f/p, g = (Ns−N)/Ns ; modèle monophasé (V1 = 230 V, R2′, X2′) ; P_tr = 3(R2′/g)I², C = P_mec/ω ; couple max pour g_M = R2′/X2′. **Compléments** : la transmission de secours comporte deux étages de réduction : le réducteur primaire r1 = ω_mm/ω_pp = 32,7 et le couple pignon-couronne r2 = Zc/Zp = 220/16 = 13,75, soit un rapport global r1·r2 ≈ 449,6. En régime établi et liaisons parfaites, la puissance se conserve : 2·C_mmm·ω_mm = (T_B−T_A)·ω_pp, d'où le couple d'un moteur C_mmm = (T_B−T_A)R_p/(2·r1·r2). En mode dégradé (un seul moteur), c'est ce même moteur qui doit fournir le double, soit 420 N·m en début d'évacuation : on résout alors C(g) = 420 N·m, ce qui donne le glissement g′₁ et donc la vitesse du câble v = R_p(1−g)ω_s/(r1 r2).

### Q15

> [!INDICATION]
> En régime établi, le couple sur la poulie vaut (T_B − T_A)·R_p. Deux moteurs se le partagent, à travers r1·r2 (r2 = Zc/Zp).

#### Solution

$$C_{mmm} = \frac{(T_B-T_A)R_p}{2\,r_1 r_2} = \frac{(T_B-T_A)\times2{,}45}{2\times32{,}7\times13{,}75}$$

Début : **210 N·m** ; fin : **60 N·m**.

> [!METHODE]
> Ne pas oublier le facteur 2 (deux moteurs) ni le produit r1·r2 (deux étages de réduction). Le couple sur la poulie est (T_B − T_A)·R_p : seule la différence des tensions du câble motrice.

> [!PIEGE]
> T_B et T_A sont les tensions des brins montant et descendant : le couple utile est proportionnel à leur différence, pas à leur somme.

### Q16

> [!INDICATION]
> Ns = 60f/p doit être la valeur juste au-dessus de Nn = 2978 tr/min.

#### Solution

**p = 2**, N_s = **3000 tr/min**, g_n = 22/3000 = **0,73 %**.

### Q17

> [!INDICATION]
> Loi des mailles sur la branche rotor du modèle monophasé : V1 = (R2′/g + jX2′)·I2′.

#### Solution

$$I_2' = \frac{V_1}{\sqrt{(R_2'/g)^2+X_2'^2}}$$

### Q18

> [!INDICATION]
> P_tr = 3(R2′/g)I² (pertes Joule rotor) ; P_mec = (1−g)P_tr ; C = P_mec/ω. Le couple max est en g_M = R2′/X2′.

#### Solution

a. P_tr = 3(R2′/g)I2′² ; P_méc = (1−g)P_tr.

b. $C_{mm} = \dfrac{3pV_1^2(R_2'/g)}{\omega[(R_2'/g)^2+X_2'^2]}$ avec ω = 2πf.

c. $g_M = R_2'/X_2' = 0{,}0105/0{,}23 = \boxed{0{,}046}$.

### Q19

> [!INDICATION]
> Résoudre C(g) = C_mmm (prendre la racine stable g < g_M). Vitesse du câble : v = R_p·(1−g)·ω_s/(r1 r2).

#### Solution

a. g′₁ ≈ **0,0044** (C = 420 N·m) ; g′₂ ≈ **0,00125** (C = 120 N·m).

b. v = 0,855(1−g) m/s : début **0,851 m/s**, fin **0,854 m/s**.

> [!PIEGE]
> L'équation en u = R2′/g est quadratique : deux racines, une seule est sur la branche stable (g < g_M ≈ 0,046) ; l'autre (g > 1) est à rejeter.

### Q20

> [!INDICATION]
> Mode dégradé : un seul moteur fournit 2×C_mmm. La plage exigée est [0,8 ; 1,8] m/s.

#### Solution

v ≈ 0,85 m/s ∈ [0,8 ; 1,8] m/s en début et fin d'évacuation → **moteurs de secours validés**.

> [!METHODE]
> Démarche : (1) couple nécessaire par moteur ; (2) en dégradé, un moteur fournit le double → glissement par C(g) = C_moteur (branche stable) ; (3) vitesse du câble v = R_p(1−g)ω_s/(r1 r2) ; (4) vérifier la plage [0,8 ; 1,8] m/s.

## Partie III — Respect et mesures des tensions du câble

**Rappel de cours** : câble porteur-tracteur tendu entre poulies ; critères de déflexion (T ≥ 15·P) et de courbure (R_c = T/(g·μ) ≥ 300 m) ; chaîne de mesure (capteur → fil → entrée automate) modélisée par un diviseur de tension ; filtre passe-bas, gabarit en dB. **Compléments** : à la montée, la tension varie de T0 (poulie réceptrice) à T_B (poulie motrice) avec T_B = T0 + μ_m·g·(H + 0,03L) (poids + frottement des galets) ; à la descente, T_A = T0 + μ_d·g·(H − 0,03L). La tension minimale est T0 : c'est elle qui doit satisfaire les critères de déflexion (T0 ≥ 15·P_siège chargé) et de courbure (T0/(g·μ_m) ≥ 300 m). La tension maximale T_B doit rester inférieure à T_R/s (s = 4). Côté mesure, l'axe dynamométrique ADOS SPT 1577 (étendue 1000 kN, sensibilité 10⁻⁵ V/N) se comporte comme une source de tension V0 = S·F de résistance interne R_s = 350 Ω, connectée par un fil de 20 m (R_fil = ρL/S) au module d'entrée R_e = 100 kΩ de l'automate : diviseur de tension. Le filtrage doit respecter le gabarit de la fig. 14 (0 dB en basse fréquence, −3 dB à 3 Hz, −6 dB à 10 Hz).

### Q21

> [!INDICATION]
> Sur la figure 12, repérer où la tension est max (T_B) et min (T_0). Ce sont les critères sur la tension la plus faible qui dimensionnent.

#### Solution

a. Max en **B** (T_B), min en **O** (T_0).

b. T0 ≥ 15×(1010×9,81) = **148,7 kN** (déflexion) ; T0 ≥ 300×9,81×36,1 = 106,2 kN (courbure) → T0,min = 148,7 kN ; puis T_B ≥ 295 kN et T_A ≥ 231 kN (avec les formules de l'énoncé).

### Q22

> [!INDICATION]
> La tension la plus forte (T_B) doit rester sous T_R/s. Attention aux unités : 160 500 daN = 1 605 000 N.

#### Solution

T_R/s = 160 500 daN/4 = 40 125 daN = 401,25 kN ; T_B = 337 kN ≤ 401,25 kN → **respecté**.

> [!PIEGE]
> 1 daN = 10 N : 160 500 daN = 1,605 MN, et /4 = 401 kN. Ne pas confondre daN et kN dans ce calcul.

### Q23

> [!INDICATION]
> R = ρ·L/S.

#### Solution

$$R_{fil} = 22{,}5\cdot10^{-3}\times\frac{20}{0{,}5} = \boxed{0{,}9\ \Omega}$$

### Q24

> [!INDICATION]
> V0 = sensibilité × effort. V_mes = V0·R_e/(R_s+R_fil+R_e) (diviseur de tension). L'erreur relative vaut (R_s+R_fil)/(R_s+R_fil+R_e).

#### Solution

a. V0 = 10⁻⁵×418000 = **4,18 V** ; V_mes = 4,18×100000/100350,9 = 4,165 V ; erreur = 350,9/100350,9 = **0,35 %**.

b. 0,35 % < 1 % → **pas d'amplification nécessaire**.

> [!METHODE]
> L'erreur due au fil vient du diviseur résistif : elle ne dépend que du rapport R_e/(R_s+R_fil+R_e). Ici R_e = 100 kΩ ≫ R_s + R_fil, donc l'erreur est faible.

### Q25

> [!INDICATION]
> Écrire les lois des nœuds/mailles en complexes (V_e, V_A, V_s, C). Mettre H = V_s/V_e sous forme canonique 2nd ordre.

#### Solution

a. H(jω) = V_s/V_e, passe-bas du **second ordre** : $H = \dfrac{1}{1+2m\,j\omega/\omega_0+(j\omega/\omega_0)^2}$.

b. ω0 = 1/(RC) ; deux cellules RC identiques en cascade → 2m = 3, m = 1,5. m > 1/√2 → **pas de résonance possible**. *Topologie à confirmer sur la fig. 15 (image).*

> [!PIEGE]
> Un passe-bas du 1er ordre n'a pas de pulsation propre ni d'amortissement : la question suppose un 2nd ordre (m > 1/√2 ⇒ pas de résonance).

### Q26

> [!INDICATION]
> C = 1/(2πRf0) avec R = 10 kΩ et f0 = 10 Hz. Gain en dB : G = −10 log[(1−(f/f0)²)² + (2m f/f0)²].

#### Solution

a. $C = 1/(2\pi\times10^4\times10) = \boxed{1{,}59\ \mu F}$.

b. G(3 Hz) ≈ **−2,1 dB** (≥ −3 dB ✓) ; G(10 Hz) = −20 log(2m) = **−9,5 dB** (≤ −6 dB ✓) → **gabarit respecté**.

## Partie IV — Tenue mécanique de la pince et solution constructive

Données : a = 75 mm, b = 125 mm, x_G = 194 mm, d = 60 mm, Re = 600 MPa, s = 4, F_A = 63 200 N, F_B = 53 300 N (donnés).

**Rappel de cours** : torseurs de liaison (sphérique = 3 inconnues de résultante, moments nuls) ; degré d'hyperstatisme h = inconnues − équations ; PFS ; RDM flexion σ = −M_f·y/I_G, I_G = πd⁴/64, σ_max = M_f(d/2)/I_G = 32M_f/(πd³) ; critère σ_max ≤ Re/s. **Compléments** : la liaison pivot entre l'axe support (2) et le siège (3) est réalisée par deux paliers lisses à collerette (annexe 6, bronze BP25), modélisés par deux sphériques de centres A et B. Deux sphériques d'axe commun (A, x⃗) équivalent à un pivot : h = 6 − 5 = 1, d'où l'hypothèse « problème plan » pour lever l'hyperstatisme. En flexion, σ_max = M_f·(d/2)/I_G avec I_G = πd⁴/64, soit σ_max = 32·M_f/(πd³) pour une section circulaire pleine. Le critère de dimensionnement avec coefficient de sécurité s : σ_max ≤ R_e/s.

### Q27

> [!INDICATION]
> Écrire les deux torseurs de sphériques en A et sommer : quelle liaison équivalente reconnaît-on ?

> [!INDICATION]
> Degré d'hyperstatisme h = nombre d'inconnues − nombre d'équations de la statique (6).

#### Solution

a. Somme des deux torseurs = torseur {X Y Z | 0 My Mz} : c'est une **liaison pivot d'axe (A, x⃗)**.

b. h = 6 − 5 = **1** : problème hyperstatique, la statique seule ne suffit pas (d'où les hypothèses technologiques ensuite).

### Q28

> [!INDICATION]
> Problème plan, X négligeables, sphériques → moments nuls : il reste Y_A et Y_B. PFS : résultante + moment en A.

#### Solution

a. {A} = {0 Y_A 0 | 0 0 0}, {B} = {0 Y_B 0 | 0 0 0}.

b. Y_A + Y_B = 9908 N ; moment en A : 0,05·Y_B − 0,269×9908 = 0 → **F_A = 63,2 kN, F_B = 53,3 kN** (valeurs de l'énoncé).

> [!PIEGE]
> Le poids P = (m_v + m_6p)·g = 1010×9,81 = 9908 N s'applique en G, pas en A : le moment en A fait intervenir AG = −(a+x_G) = −269 mm, pas AB = 50 mm.

> [!METHODE]
> AG = −(a + x_G) = −269 mm et AB = b − a = 50 mm : bien repérer les bras de levier signés sur un schéma.

### Q29

> [!INDICATION]
> Couper l'axe en G(x) et isoler le tronçon droit : torseur de cohésion = somme des actions extérieures sur ce tronçon.

#### Solution

- ]OA[ : R = (F_B−F_A) y⃗ = −9900 y⃗ N ; M_z(x) = −(a−x)F_A + (b−x)F_B.
- ]AB[ : R = F_B y⃗ = +53300 y⃗ N ; M_z(x) = (b−x)F_B.

Sollicitation : **flexion + effort tranchant** (N = 0).

### Q30

> [!INDICATION]
> |M_z| est linéaire par tronçon : comparer M_z en O et en A. Formule de la flexion : σ = −M_f y/I_G.

#### Solution

a. Max en **A** : M_z(a) = (b−a)F_B = 2665 N·m ; fibres y = ±d/2.

b. $$\sigma_{max} = \frac{M_z(a)\,(d/2)}{\pi d^4/64} = \frac{32(b-a)F_B}{\pi d^3} = \frac{32\times0{,}05\times53300}{\pi\times0{,}06^3} \approx \boxed{126\ \text{MPa}}$$

> [!METHODE]
> Pour une section circulaire pleine : I_G = πd⁴/64 et σ_max = M_f·(d/2)/I_G = 32·M_f/(πd³). Le moment de flexion maximal est ici en A (pas en O, encastrement) car l'effort F_B est le plus « loin » de l'encastrement après A.

### Q31

> [!INDICATION]
> Critère de dimensionnement : σ_max ≤ R_e/s. R_e = 600 MPa, s = 4.

#### Solution

σ_adm = 150 MPa ≥ 126 MPa → **axe bien dimensionné** (marge 150/126 ≈ 1,19).

### Q32

> [!INDICATION]
> Annexe 6 = catalogue de paliers lisses BP25 : choisir l'alésage = diamètre de l'axe. Montage serré dans le tube du siège.

#### Solution

DR4 + annexe 6 (images) : palier lisse à collerette d'alésage 60 mm, longueur adaptée à la zone du DR4, monté **serré (H7/p6) dans le tube (3)**. *Dimensions exactes sur les documents images.*

### Q33

> [!INDICATION]
> À main levée sur la coupe A-A : deux paliers, leurs arrêts axiaux, l'écrou de serrage des collerettes (anti-balancement).

#### Solution

DR4 (image) : deux paliers lisses à collerette serrés dans le tube (3) ; arrêts par épaulements ; **écrou sur la bague filetée de l'axe (2)** assurant un léger serrage axial des collerettes (freinage du balancement au passage des pylônes). *Schéma à main levée.*

## Bilan

- **Méthodes à retenir** : chaîne de gains d'un asservissement (K = sortie/entrée en SI) et propagation des résolutions (quantum q = plage/2^n) ; MCC (E = U−RI, C = KΦ·I, variateur U_m = (3√2U/π)cosψ) ; TEC et inertie équivalente (masses réparties du câble en μL(R/r)²) ; MAS (Ns = 60f/p, g, C(g), g_M = R2′/X2′, branche stable) ; statique du câble (T0 min = 15P, T_B ≤ T_R/s) ; chaîne de mesure (diviseur résistif, erreur ≈ (R_s+R_fil)/R_e) ; filtre passe-bas 2nd ordre (ω0 = 1/RC, gabarit en dB) ; RDM de la pince (h = 1, F_A/F_B par PFS, σ_max = 32M_f/(πd³) ≤ Re/s).
- **Pièges fréquents** : oubli du carré dans les rapports de réduction pour les inerties ; siège vide = m_v non nulle à la descente ; deux racines pour g dont une seule stable ; 1 daN = 10 N ; le CAN couvre ±10 V (plage 20 V) ; un seul moteur en mode dégradé (diviser le couple par 2, pas la vitesse).
- **Questions d'images** (méthode donnée, valeur sur le PDF) : Q9b, Q12b, Q13, Q14, Q25a (topologie), Q32, Q33.
