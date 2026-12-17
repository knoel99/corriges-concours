# CCINP TSI — Sciences industrielles 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Étude du **télésiège débrayable 6 places « Biollay »** (Poma, Courchevel), débit maximal 3 300 personnes/heure : 4 parties indépendantes, questions Q1 à Q33, durée 6 h (vendredi 6 mai, 8 h–14 h), calculatrices autorisées.

- **Partie I (40 %)** : validation des performances en vitesse du câble — débit, gains de la chaîne d'asservissement, génératrice tachymétrique et CAN, moteur à courant continu, variateur 4 quadrants, dynamique (inertie équivalente, couple résistant), correcteur PI.
- **Partie II (15 %)** : validation des deux moteurs de secours asynchrones (couple nécessaire, modèle de la MAS, fonctionnement dégradé à un moteur).
- **Partie III (20 %)** : tensions du câble (critères de déflexion et courbure, tension de rupture), mesure par axe dynamométrique (erreur du fil), filtre anti-parasites.
- **Partie IV (25 %)** : tenue mécanique de l'axe support de la pince (RDM, flexion) et proposition constructive (paliers lisses à collerette).

**Limite de l'extraction** : annexes 1–6 et DR1–DR4 sont des images sans texte (pdftotext sans OCR) ; pour ces questions, la méthode est donnée et la réponse déductible du texte indiquée, les lectures graphiques sont signalées.

## Partie I — Validation des performances en vitesse du câble

Données (tableau 1) : Qs = 3300 p/h, H = 364 m, L = 1668 m, μc = 8 kg/m, v_c = 5,5 m/s, Np = 6 pers., d = 36 m, m_v = 530 kg, m_6p = 480 kg, r = 59,1, Rp = 2,45 m, Ia = 17,3 kg·m², Iv = 20 kg·m², Ir = 4 kg·m², Ipp = 16108 kg·m², Ippr = 14134 kg·m². CdC : ΔV = 0,005 m/s, erreur statique < 0,1 m/s, t_r5% < 40 s, marge de phase ≥ 45°.

### Q1
#### Solution

Un siège passe toutes les d/v_c secondes et transporte Np personnes :

$$Q_s = \frac{3600\,v_c\,N_p}{d} = \frac{3600\times5{,}5\times6}{36} = \boxed{3300\ \text{p/h}}$$

Le débit souhaité est exactement atteint à v_c = 5,5 m/s : **cahier des charges respecté**.

### Q2
#### Solution

- Gain du réducteur : $K_r = \dfrac{\omega_p}{\omega_m} = \dfrac{1}{r} = \dfrac{1}{59{,}1} = \boxed{1{,}69\cdot10^{-2}}$ (sans unité).
- Gain poulie-câble (non-glissement, v = Rp·ωp) : $K_c = R_p = \boxed{2{,}45\ \text{m}}$.

### Q3
#### Solution

a. Résolution sur la vitesse moteur : $\Delta\omega_m = \dfrac{\_Delta v}{K_c K_r} = \dfrac{5\cdot10^{-3}}{2{,}45/59{,}1} = 0{,}1206$ rad/s, soit

$$\Delta N_m = 0{,}1206\times\frac{60}{2\pi} = \boxed{1{,}15\ \text{tr/min}}$$

b. Quantum du CAN 16 bits sur ±10 V (plage 20 V) : $q = \dfrac{20}{2^{16}} = \dfrac{20}{65536} = 3{,}05\cdot10^{-4}$ V. Avec $K_g = \dfrac{30}{1000} = 0{,}03$ V/(tr/min) : $\Delta N = q/K_g = \boxed{1{,}02\cdot10^{-2}\ \text{tr/min}}$.

c. Résolution sur le câble : $\Delta v = K_c K_r\,\dfrac{2\pi}{60}\,K_g\,\Delta N = 2{,}45\times\dfrac{1}{59{,}1}\times\dfrac{2\pi}{60}\times 3{,}05\cdot10^{-4} \approx \boxed{1{,}3\cdot10^{-6}\ \text{m/s}} \ll 5\cdot10^{-3}$ m/s → **choix de la génératrice tachymétrique validé**.

### Q4
#### Solution

a. $K_g = 0{,}03$ V/(tr/min) $= 0{,}03\times\dfrac{60}{2\pi} = \boxed{0{,}286\ \text{V·s/rad}}$.

b. Pour que u_a (image de v_c) et u_th (image de v) soient comparables : $K_a = K_c K_r K_g = 2{,}45\times\dfrac{1}{59{,}1}\times0{,}286 = \boxed{1{,}19\cdot10^{-2}\ \text{V·s/m}}$.

### Q5
#### Solution

Inconvénient du MCC : entretien régulier du collecteur et des balais (usure, étincelles — interdit en atmosphère explosive), encombrement et coût. Alternative : **moteur asynchrone triphasé associé à un variateur de fréquence** (ou moteur brushless / synchrone autopiloté).

### Q6
#### Solution

a. Équation de l'induit : $u_m(t) = e(t) + R\,i(t) + L\,\dfrac{di}{dt}$. En régime permanent : $U_m = E + R\,I$, d'où

$$E_n = U_n - R\,I_n = 520 - 0{,}014\times1430 = \boxed{500\ \text{V}}$$

et $\Omega_n = 2\pi\times1273/60 = 133{,}4$ rad/s, donc $K\Phi = E_n/\Omega_n = 500/133{,}4 = \boxed{3{,}75\ \text{V·s/rad}}$.

b. $C_e = K\Phi\,I_n = 3{,}75\times1430 = \boxed{5361\ \text{N·m}}$ ; $C_u = P_u/\Omega_n = 673000/133{,}4 = \boxed{5046\ \text{N·m}}$ ; $C_p = C_e - C_u = \boxed{315\ \text{N·m}}$.

### Q7
#### Solution

a. Des **condensateurs** (et/ou des bobines d'inductance) : dipôles passifs de filtrage antiparasite.

b. $U_m = \dfrac{3\sqrt{2}\,U}{\pi}\cos\psi = \dfrac{3\sqrt{2}\times500}{\pi}\cos\psi = 675{,}2\cos\psi$ V. Tensions extrêmes : $U_{m,max} = +675$ V (ψ = 0), $U_{m,min} = -675$ V (ψ = 180°). Pour U_n = 520 V : $\cos\psi_n = 520/675{,}2 = 0{,}770$ → $\boxed{\psi_n \approx 39{,}6°}$.

c. Au démarrage Ω = 0 donc E = 0 : $U_{d,max} = R\,I_{max} = 0{,}014\times2000 = 28$ V. $\cos\psi_d = 28/675{,}2 = 0{,}0415$ → $\boxed{\psi_d \approx 87{,}6°}$.

### Q8
#### Solution

a. $K\Phi' = C'_m/I' = 5050/1200 = 4{,}21$ N·m/A. $E' = K\Phi'\,\Omega_n = 4{,}21\times133{,}4 = 561$ V. $U'_m = E' + R I' = 561 + 0{,}014\times1200 = \boxed{578\ \text{V}}$. $\cos\psi'_n = 578/675{,}2 = 0{,}856$ → $\boxed{\psi'_n \approx 31{,}1°}$.

b. KΦ ∝ Ie : $I'_e = I_e\,\dfrac{K\Phi'}{K\Phi} = 11\times\dfrac{4{,}21}{3{,}75} = \boxed{12{,}3\ \text{A}}$.

### Q9
#### Solution

a. En Laplace (CI nulles) : $U_m(p) = (R+Lp)\,I(p) + K_e\,\Omega(p)$ ; $E(p) = K_e\,\Omega(p)$ ; $C_m(p) = K_t\,I(p)$.

b. DR1 (image) : bloc 1 = $\dfrac{1}{R+Lp}$ (entrée $U_m - E$, sortie I) ; bloc 2 = $K_e$ (entrée Ω, sortie E) ; bloc 3 = $K_t$ (entrée I, sortie C_m).

### Q10
#### Solution

Masse linéique = câble + sièges (tous) + skieurs (fraction) :

$$\mu_m = \mu_c + \frac{m_v+m_{6p}}{d} = 8 + \frac{1010}{36} = \boxed{36{,}1\ \text{kg/m}}$$

$$\mu_d = \mu_c + \frac{m_v+0{,}3\,m_{6p}}{d} = 8 + \frac{530+144}{36} = \boxed{26{,}7\ \text{kg/m}}$$

### Q11
#### Solution

a. $E_c = \dfrac{1}{2}\left(I_a+I_v+I_r+I_{pp}+I_{ppr}\right)\omega_m^2 + \dfrac{1}{2}(\mu_m+\mu_d)L\,v^2$ avec $v = R_p\,\omega_m/r$, d'où

$$I_{eq} = 30283{,}3 + (\mu_m+\mu_d)\,L\left(\frac{R_p}{r}\right)^{2} = 30283{,}3 + 62{,}8\times1668\times\left(\frac{2{,}45}{59{,}1}\right)^{2} \approx \boxed{3{,}05\cdot10^{4}\ \text{kg·m}^{2}}$$

b. Puissances des actions extérieures : $P = C_m\,\omega_m - F_{res}\,v$ avec $F_{res} = (\mu_m-\mu_d)\,g\,L\sin\alpha + 0{,}03(\mu_m+\mu_d)\,g\,L$ (poids utile net + frottements des galets, sinα = H/L = 0,218) ; puissances intérieures nulles (liaisons parfaites).

### Q12
#### Solution

a. TEC : $\dfrac{dE_c}{dt} = I_{eq}\,\omega_m\dot\omega_m = (C_m - C_r)\omega_m$, d'où $I_{eq}\dot\omega_m = C_m - C_r$ avec

$$C_r = F_{res}\,\frac{R_p}{r} = \left[9{,}34\times9{,}81\times1668\times0{,}218 + 0{,}03\times62{,}8\times9{,}81\times1668\right]\times\frac{2{,}45}{59{,}1} \approx \boxed{2660\ \text{N·m}}$$

b. DR1 bloc 4 (image) : $\Omega(p) = \dfrac{C_m(p)-C_r(p)}{I_{eq}\,p}$.

### Q13
#### Solution

a. Sur le DR2 (image) : lire l'erreur statique $\varepsilon(\infty) = v_c - v(\infty)$ et le temps de réponse à 5 % pour la consigne 5,5 m/s.

b. Conclure en comparant aux exigences (< 0,1 m/s et < 40 s). *Valeurs graphiques à lire sur le DR2 (image).*

### Q14
#### Solution

a. Sur le DR3 (image) : marge de phase $M_\varphi = 180° + \arg\left[\text{FTBO}(j\omega_c)\right]$ à la pulsation de coupure à 0 dB (gain = 1).

b. Comparaison à la marge minimale de 45° ; conclure. *Lecture sur le DR3 (image).*

## Partie II — Validation du choix des moteurs de secours

Données (tableau 2) : 2 moteurs SIEMENS 75 kW, U = 400 V, I = 133 A, f = 50 Hz, Nn = 2978 tr/min, η = 93,8 %, cosφ = 0,87, Pu = 75 kW, r1 = 32,7, Zc = 220, Zp = 16, Rp = 2,45 m ; T_B = 337 kN (début) puis 282 kN (fin), T_A = 260 kN.

### Q15
#### Solution

Bilan de puissance en régime établi (2 moteurs, liaisons parfaites) : le couple total sur la poulie motrice vaut $(T_B-T_A)R_p$ ; chaque moteur fournit la moitié, à travers le rapport total $r_1 r_2$ avec $r_2 = Z_c/Z_p = 220/16 = 13{,}75$ :

$$C_{mmm} = \frac{(T_B-T_A)\,R_p}{2\,r_1\,r_2} = \frac{(T_B-T_A)\times2{,}45}{2\times449{,}6}$$

Début : $(337000-260000)\times2{,}45/899{,}25 = \boxed{210\ \text{N·m}}$ ; fin : $(282000-260000)\times2{,}45/899{,}25 = \boxed{60\ \text{N·m}}$ (valeurs retenues par l'énoncé).

### Q16
#### Solution

Champ tournant : $N_s = 60f/p = 3000/p$ ; avec Nn = 2978 tr/min → **p = 2 paires de pôles**, $N_s = \boxed{3000\ \text{tr/min}}$. Glissement nominal : $g_n = (3000-2978)/3000 = \boxed{0{,}73\ \%}$.

### Q17
#### Solution

Modèle monophasé (fig. 9), branche rotor R2′/g + jX2′ :

$$I_2' = \frac{V_1}{\sqrt{\left(\dfrac{R_2'}{g}\right)^{2}+X_2'^{2}}}$$

### Q18
#### Solution

a. Puissance transmise au rotor : $P_{tr} = 3\,\dfrac{R_2'}{g}\,I_2'^2$ ; puissance mécanique : $P_{mec} = (1-g)\,P_{tr}$.

b. $C_{mm} = \dfrac{P_{mec}}{\omega} = \dfrac{3\,p\,V_1^{2}\,\dfrac{R_2'}{g}}{\omega\left[\left(\dfrac{R_2'}{g}\right)^{2}+X_2'^{2}\right]}$ avec $\omega = 2\pi f$.

c. Le couple est maximal pour $g_M = \dfrac{R_2'}{X_2'} = \dfrac{0{,}0105}{0{,}23} = \boxed{0{,}046}$ (valeur retenue).

### Q19
#### Solution

a. En résolvant C(g) = C_mmm (branche stable g < g_M) : pour C_mmm1 = 420 N·m → $g'_1 \approx \boxed{0{,}0044}$ ; pour C_mmm2 = 120 N·m → $g'_2 \approx \boxed{0{,}00125}$.

b. Vitesse du câble : $v = R_p\,\dfrac{(1-g)\,\omega_s}{r_1 r_2}$ avec $\omega_s = 2\pi f/p = 157{,}1$ rad/s et $r_1 r_2 = 449{,}6$ : $v = 0{,}855\,(1-g)$ m/s. Début : $v \approx \boxed{0{,}851\ \text{m/s}}$ ; fin : $v \approx \boxed{0{,}854\ \text{m/s}}$.

### Q20
#### Solution

En mode dégradé (un seul moteur, qui fournit alors 2×C_mmm = 420/120 N·m), les vitesses de câble calculées (≈ 0,85 m/s en début et fin d'évacuation) appartiennent à la plage exigée **[0,8 ; 1,8] m/s**, en marche avant comme arrière : **le choix des deux moteurs SIEMENS 75 kW est validé**.

## Partie III — Respect et mesures des tensions du câble

### Q21
#### Solution

a. D'après la figure 12 : tension **maximale en B** ($T_B = 337$ kN), **minimale en O** ($T_0$).

b. C'est la tension la plus faible **T0** qui doit satisfaire aux deux critères :

- déflexion : $T_0 \geq 15\,P_{siège+6p} = 15\times(530+480)\times9{,}81 = \boxed{148{,}7\ \text{kN}}$ ;
- courbure : $R_c = \dfrac{T_0}{g\,\mu_m} \geq 300$ m → $T_0 \geq 300\times9{,}81\times36{,}1 = 106{,}2$ kN.

Donc $T_{0,min} = 148{,}7$ kN, puis $T_B = T_0 + \mu_m g(H+0{,}03L) \geq 148{,}7 + 36{,}1\times9{,}81\times414 \approx \boxed{295\ \text{kN}}$ et $T_A = T_0 + \mu_d g(H-0{,}03L) \geq 148{,}7 + 26{,}7\times9{,}81\times314 \approx \boxed{231\ \text{kN}}$. (Valeurs simplifiées retenues ensuite : T0 = 190 kN, T_B = 337 kN, T_A = 272 kN.)

### Q22
#### Solution

C'est la tension **maximale T_B** qui doit vérifier $T_B \leq T_R/s$ avec s = 4 : $T_R/s = 160500\ \text{daN}/4 = 40125\ \text{daN} = 401{,}25$ kN. Or $T_B = 337$ kN ≤ 401,25 kN → **critère respecté**.

### Q23
#### Solution

$$R_{fil} = \rho\frac{L_{fil}}{S_{fil}} = 22{,}5\cdot10^{-3}\times\frac{20}{0{,}5} = \boxed{0{,}9\ \Omega}$$

### Q24
#### Solution

a. Fem du capteur : $V_0 = S\,F = 10^{-5}\times418000 = \boxed{4{,}18\ \text{V}}$. Tension mesurée (diviseur avec R_s = 350 Ω, R_fil = 0,9 Ω, R_e = 100 kΩ) :

$$V_{mes} = V_0\frac{R_e}{R_s+R_{fil}+R_e} = 4{,}18\times\frac{100000}{100350{,}9} = 4{,}165\ \text{V}$$

Erreur relative due au fil : $\dfrac{R_s+R_{fil}}{R_s+R_{fil}+R_e} = \dfrac{350{,}9}{100350{,}9} = \boxed{0{,}35\ \%}$.

b. 0,35 % < 1 % (CdC) → **pas d'amplification nécessaire** pour respecter l'erreur de mesure < 1 %.

### Q25
#### Solution

a. Diviseur de tension du filtre (fig. 15) : relations $V_e = V_A + R\,I$ et $V_s = V_A - R\,I$ avec $I = jC\omega\,V_s$... En éliminant : la fonction de transfert s'écrit sous forme canonique de passe-bas du second ordre

$$H(j\omega) = \frac{V_s}{V_e} = \frac{1}{1+2m\,j\dfrac{\omega}{\omega_0}+\left(j\dfrac{\omega}{\omega_0}\right)^{2}}$$

b. Pulsation propre $\omega_0 = \dfrac{1}{RC}$ (deux cellules RC identiques en cascade : 2m = 3 donc m = 1,5). Comme m > 1/√2, **pas de pulsation de résonance**. *Topologie exacte à confirmer sur la figure 15 (image).*

### Q26
#### Solution

a. $C = \dfrac{1}{2\pi R f_0} = \dfrac{1}{2\pi\times10^{4}\times10} = \boxed{1{,}59\ \mu\text{F}}$.

b. Gain en dB : $G(f) = -10\log\left[\left(1-(f/f_0)^2\right)^2+(2m f/f_0)^2\right]$. À 3 Hz (f/f0 = 0,3) : $G \approx \boxed{-2{,}1\ \text{dB}}$ ; à 10 Hz : $G = -20\log(2m) = \boxed{-9{,}5\ \text{dB}}$. Le gabarit (fig. 14) exige ≥ −3 dB à 3 Hz et ≤ −6 dB à 10 Hz : **gabarit respecté**.

## Partie IV — Tenue mécanique de la pince et solution constructive

Données : a = 75 mm, b = 125 mm, x_G = 194 mm, d = 60 mm, Re = 600 MPa, s = 4, F_A = 63 200 N, F_B = 53 300 N (donnés).

### Q27
#### Solution

a. Deux liaisons sphériques de centres A et B situés sur l'axe (A, x⃗) : torseurs en A {X_A Y_A Z_A | 0 0 0} et {X_B Y_B Z_B | AB∧R_B} = {X_B Y_B Z_B | 0, −L·Z_B, L·Y_B} avec L = AB. La résultante est une force quelconque passant par... la somme des deux torseurs a des moments en A de la forme (0, M_y, M_z) : c'est exactement le torseur d'une **liaison pivot d'axe (A, x⃗)** : {X Y Z | 0 My Mz}.

b. 6 inconnues de liaison pour 5 inconnues du pivot équivalent → degré d'hyperstatisme **h = 1** : la statique seule ne permet pas de conclure ; il faut des hypothèses technologiques (d'où l'hypothèse « problème plan, composantes selon x négligeables »).

### Q28
#### Solution

a. Problème plan (x, y), résultantes selon x négligeables, sphériques (moments nuls) : $\{A\} = \{0\ Y_A\ 0 \mid 0\ 0\ 0\}$, $\{B\} = \{0\ Y_B\ 0 \mid 0\ 0\ 0\}$.

b. PFS sur {siège + 6 passagers} : poids $P = (m_v+m_{6p})g = 1010\times9{,}81 = 9908$ N en G. Résultante : $Y_A+Y_B = 9908$. Moment en A : $AB\,Y_B + AG\wedge P = 0$ avec AB = b−a = 50 mm et AG = −(a+x_G) = −269 mm : $0{,}05\,Y_B - 0{,}269\times9908 = 0$ → $Y_B = -53300$ N, d'où $Y_A = 63200$ N. Soit $\boxed{F_A = 63{,}2\ \text{kN}}$ et $\boxed{F_B = 53{,}3\ \text{kN}}$ (valeurs de l'énoncé).

### Q29
#### Solution

Torseur des efforts intérieurs de l'axe (2) (convention droite sur gauche), avec les actions du siège sur l'axe : en A $-F_A\vec y$, en B $+F_B\vec y$ :

- tronçon ]OA[ : $\vec{R} = (F_B-F_A)\vec y = -9900\vec y$ N ; $M_z(x) = -(a-x)F_A + (b-x)F_B$ ;
- tronçon ]AB[ : $\vec{R} = F_B\vec y = +53300\vec y$ N ; $M_z(x) = (b-x)F_B$.

La poutre est sollicitée en **flexion** (moment M_z) et **effort tranchant** (T_y) ; N = 0.

### Q30
#### Solution

a. |M_z| est maximal là où le bras de levier est maximal : en **A** (x = a), $M_z(a) = (b-a)F_B = 0{,}05\times53300 = 2665$ N·m ; fibres extrêmes y = ±d/2. Zone la plus sollicitée : **section droite en A**.

b. $\sigma_{max} = \dfrac{M_z(a)\,(d/2)}{I_{Gz}} = \dfrac{2665\times0{,}03}{\pi\times0{,}06^{4}/64} = \dfrac{32\,(b-a)\,F_B}{\pi d^{3}} = \dfrac{32\times0{,}05\times53300}{\pi\times2{,}16\cdot10^{-4}} \approx \boxed{126\ \text{MPa}}$

### Q31
#### Solution

Contrainte admissible : $\sigma_{adm} = R_e/s = 600/4 = 150$ MPa. Or $\sigma_{max} \approx 126$ MPa ≤ 150 MPa → **l'axe de diamètre d = 60 mm est bien dimensionné** (marge ≈ 1,19).

### Q32
#### Solution

Sur le DR4 (image) et l'annexe 6 (tableau des paliers lisses BP25) : choisir un palier dont **l'alésage correspond au diamètre de l'axe (60 mm)** et dont la longueur est compatible des dimensions de la zone à compléter ; montage **serré dans le tube du siège** (ajustement H7/p6). *Dimensions exactes à lire sur DR4 et annexe 6 (images).*

### Q33
#### Solution

Sur la coupe A-A du DR4 (image), à main levée : deux **paliers lisses à collerette** montés serrés dans les alésages du tube (3) ; la pièce solidaire du tube vient en appui sur les collerettes ; **serrage axial léger par un écrou** sur la bague filetée liée à l'axe support (2) pour freiner le balancement du siège ; arrêts axiaux complétés par des épaulements. *Schéma à main levée sur le DR4.*

## Bilan

- **Partie I** : débit Q = 3600·v_c·N_p/d = 3300 p/h ✓ ; chaîne d'asservissement K_r = 1/59,1, K_c = 2,45 m, K_g = 0,286 V·s/rad, K_a ≈ 1,19·10⁻² V·s/m ; CAN 16 bits → résolution câble ≈ 1,3·10⁻⁶ m/s ≪ 5·10⁻³ m/s ; MCC : E_n = 500 V, KΦ = 3,75, C_e = 5361 N·m, C_u = 5046 N·m ; variateur : U_m = 675·cosψ V ; I_eq ≈ 3,05·10⁴ kg·m², C_r ≈ 2660 N·m.
- **Partie II** : C_mmm = (T_B−T_A)R_p/(2 r1 r2) = 210/60 N·m ; MAS : p = 2, g_n = 0,73 %, g_M = 0,046 ; mode dégradé : v ≈ 0,85 m/s ∈ [0,8 ; 1,8] m/s → moteurs validés.
- **Partie III** : T0 ≥ 148,7 kN (déflexion) ; T_B = 337 kN ≤ T_R/4 = 401 kN ✓ ; erreur du fil 0,35 % < 1 % → pas d'amplificateur ; filtre 2nd ordre C ≈ 1,6 µF, gabarit respecté.
- **Partie IV** : F_A = 63,2 kN, F_B = 53,3 kN (h = 1) ; σ_max = 32(b−a)F_B/(πd³) ≈ 126 MPa ≤ Re/4 = 150 MPa → axe validé ; solution : paliers lisses à collerette + écrou de serrage.

**Questions dépendant de documents images** (méthode fournie, valeur à lire sur le PDF) : Q9b, Q12b, Q13, Q14, Q25a (topologie), Q32, Q33.
