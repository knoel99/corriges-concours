# CCINP TSI — Sciences industrielles 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de 6 h (session 2023, TSI7SI). Le sujet porte sur le **Lokomat®**, système robotisé d'entraînement à la marche : exosquelette motorisé à 2 articulations (hanches et genoux), harnais de suspension avec allègement corporel réglable (jusqu'à 40 % du poids), tapis roulant motorisé (0,5 à 5 km/h). Trois parties indépendantes et **64 questions** (Q1–Q64) :

- **Partie I** — exigence « Limiter l'amplitude articulaire de la hanche » (flexion θ_f ∈ [0°, 15°], extension θ_e ∈ [−15°, 0°]) : chaîne fonctionnelle, modèle segmentaire plan de la marche, longueur d'un pas, cycle de marche, fermeture géométrique, courbes articulaires, réglage logiciel (butées mécaniques, plage [−12°, 12°]), comparaison simulation/mesure ;
- **Partie II** — exigence « Assurer le positionnement de la hanche » : dynamique de la jambe oscillante en appui unipodal genou verrouillé (solides 1 appui, Σ′ = {2′+3′+4′} oscillant, patient M = 70 kg), énergies cinétiques, TEC, train épicycloïdal 3 étages (Z₀ = 60, Z₁ = 18, Z₂ = 45, Z₃ = 24), mécanisme vis-écrou de la hanche (pas p, rapport de réduction k), choix du moteur Maxon EC 45 réf. 136212 ;
- **Partie III** — exigence « Assurer le déchargement corporel » (BWS) : architecture (treuil, câble, 4 ressorts de raideur k = 2 kN/m, capteur de force), hyperstatisme, ressort équivalent, plage de F_R, asservissement de F_R (moteur RE40-148877, hacheur K₁ = 10, capteur K₉ = 10 mV/N, FTBF donnée), erreur indicielle et de poursuite, capteur de force SAUTER CO 100-Y2 (sensibilité 2 mV/V, alim 10 V), conditionneur ME 520 (ampli d'instrumentation), câblage, hacheur 4 quadrants MLI (RE40), ondulation de courant, essais de maintenance (R, L, k_e, f).

Données clés : patient 1,75 m, 70 kg ; v = 1,20 m/s, cadence 85 pas/min ; R_tambour = 37,5 mm, i_r = 66, η_C = 0,95, η_r = 0,72 ; K_éq = 8 N/mm, pas de vis p = 4 mm ; F_T(t) = 480 + 200 sin(ωt) N, déplacement vertical sinusoïdal d'amplitude 25 mm et période 0,5 s ; F_T,max = 950 N ± 5 % ; m_s = 3 kg, m_b ∈ [50, 135] kg, a = 0,5, g = 9,81 m/s² ; H_mo = 158 tr·min⁻¹/V.

**Limite de la source** : extraction pdftotext -layout sans OCR ; les schémas, figures, DR et annexes (1 à 10) sont des images non lisibles. Pour les questions qui en dépendent, la méthode est donnée, la réponse déductible du texte est indiquée et la limite signalée.

## Bilan

- Q3 : L_pas = v/cad = 1,20 × 60/85 ≈ 0,847 m ; Q4 : T_cycle = 2 × 60/85 ≈ 1,41 s.
- Q21 : étage épicycloïdal r = 1 + Z₀/Z₃ = 1 + 60/24 = 3,5 ; Q22 : r_global = 3,5³ ≈ 42,9 (réducteur ≈ 43:1).
- Q32–Q34 : 4 ressorts en parallèle → k_éq = 4k = 8 N/mm ; F_R,max = 8 × 25 = 200 N.
- Q43/Q44 : avec la FTBF fournie (classe 1 grâce à l'intégrateur), ε₁ ≈ 0 (< 2 %) mais ε₂ ≈ 500 × 10 × (τ₁ + 133,1 ms) très supérieure à 5 % → correcteur PI nécessaire.
- Q46 : y(t) = 25 sin(4πt) mm, a_y,max ≈ 3,95 m/s², F_T,max = (3 + 0,5×135)(9,81 + 3,95) ≈ 970 N ≈ CdC 950 N.
- Q48 : facteur de jauge K = 1 + 2ν + (1−2ν) = 2 (ν = 0,3) ; Q54 : R_câble ≈ 5 mΩ négligeable devant 350 Ω.
- Q58/Q60 : commande bipolaire ⟨u⟩ = (2α−1)V_ff ; ΔI = 2α(1−α)V_ff/(L f_h).
- Points de vigilance : fermeture géométrique et projections, TEC sur système isolé, Willis pour le train épicycloïdal, TVF, pont de Wheatstone, Shannon, MLI.

---

### Q1
#### Solution
Sur le DR, la chaîne fonctionnelle de la motorisation de la hanche : **Alimenter** (source) → **Distribuer** (hacheur pont en H, MLI) → **Convertir** (moteur CC + réducteur épicycloïdal) → **Transmettre** (vis-écrou à billes) → **Agir** sur le segment de cuisse ; chaîne d'information : capteurs de position angulaire et de force → traitement (calculateur) → consignes (interface praticien). **Limite** : le DR exact est une image.

### Q2
#### Solution
Le modèle des membres inférieurs est proposé dans le **plan sagittal** (plan vertical antéro-postérieur $(O_1, \vec{x_0}, \vec{z_0})$), car les mouvements de flexion/extension de la hanche s'y déroulent et le corps admet ce plan comme plan de symétrie (mouvement plan).

### Q3
#### Solution
$$L_{pas} = \frac{v}{cad}$$

$$L_{pas} = \frac{1{,}20 \times 60}{85} \approx 0{,}847\ \text{m}$$

### Q4
#### Solution
Un cycle de marche = 2 pas (attaque du talon droit jusqu'à la suivante) : $T_c = \dfrac{2}{cad} = \dfrac{2 \times 60}{85} \approx 1{,}41$ s.

### Q5
#### Solution
Fermeture géométrique de la boucle $(T O_1 T')$ :

$$\vec{TT'} = \vec{TO_1} + \vec{O_1T'}$$

avec $\vec{O_1T} = -L_1\vec{y_2}$ (membre droit, incliné de θ_e) et $\vec{O_1T'} = -L_2\vec{y_{2'}}$ (membre gauche, incliné de θ_f), $\vec{TT'} = L_{pas}\vec{x_0}$.

### Q6
#### Solution
Projection de la fermeture sur $\vec{x_0}$ (horizontale) : $L_{pas} = L_1\sin\theta_e' ... $ — plus précisément, avec les deux membres inclinés, $L_{pas} = (L_1 + L_2)(\sin\theta_f - \sin\theta_e)$ au signe près ; le demi-pas postérieur vaut $d_p = \frac{L_{pas}}{2}$. Avec la relation Q8 (θ_e = −θ_f) : $L_{pas} = 2(L_1+L_2)\sin\theta_f$. **Limite** : la formule exacte de l'énoncé (avec L₄, pied) dépend de la figure 7b (image).

### Q7
#### Solution
Sur les courbes du DR (figure 9) : la **flexion** correspond à la partie croissante de l'angle sagittal (hanche en avant, θ_f > 0), l'**extension** à la partie décroissante (θ_e < 0). **Limite** : tracé sur DR (image).

### Q8
#### Solution
En marche symétrique (figure 9), les deux membres sont en opposition de phase : $\theta_e = -\theta_f$.

### Q9
#### Solution
De Q6/Q8 : $\sin\theta_{f,max} = \dfrac{L_{pas}}{2(L_1+L_2)}$ puis la formule de l'énoncé (avec L₄) donne θ_f,max = arccos(...). **Limite** : L₁, L₂, L₄ sont normalisées à la taille 1,75 m dans l'annexe 5 (image) ; avec L₁+L₂ ≈ 0,9 m et L_pas = 0,847 m, on obtient θ_f,max ≈ 27° (marche normale), à comparer à la plage exosquelette [0°, 15°]. Valeur exacte tributaire de l'annexe 5.

### Q10
#### Solution
Analyse des réglages (annexe 3, image) : mode symétrique activé, amplitude articulaire et valeurs extrêmes de la plage réglées ([−12°, 12°]), durée de séance, distance, vitesse de déplacement. **Limite** : cercles sur l'annexe 3 (image).

### Q11
#### Solution
Les butées mécaniques (amovibles, annexe 1) complètent la limitation logicielle : elles bornent physiquement la course articulaire même en cas de défaillance du réglage logiciel (sécurité du patient).

### Q12
#### Solution
La figure 10 superpose simulation (Simscape) et capture expérimentale de l'angle de hanche : les courbes sont proches → le modèle multiphysique est **validé qualitativement**. L'exigence « limiter l'amplitude » est respectée car la plage réglée [−12°, 12°] est incluse dans [−15°, 15°]. **Limite** : écarts sim/mesure à lire sur la figure 10 (image).

### Q13
#### Solution
Les matrices d'inertie sont **diagonales** car on suppose le mouvement **plan dans le plan sagittal** $(O_1, \vec{x}, \vec{z})$ : les axes du repère sont axes principaux d'inertie (les produits d'inertie sont nuls par symétrie par rapport au plan sagittal).

### Q14
#### Solution
Tous les solides de Σ′ tournent autour de l'axe $(O_1, \vec{y_0})$ à la vitesse $\dot\theta_f$ : pour chaque solide i,

$$E_c(i/0) = \frac{1}{2}J_{i,O_1}\dot\theta_f^2$$

avec $J_{i,O_1} = C_i + m_i d_i^2$ (Huygens)

(Huygens, $d_i$ = distance $O_1G_i$). Ex. pour 2′ : $E_c = \frac{1}{2}(C_2 + m_2 L_2^2/4)\dot\theta_f^2$.

### Q15
#### Solution
Actions extérieures sur Σ′ : poids des solides 2′, 3′, 4′ (appliqués en G₂, G₃, G₄), couple moteur ramené à la hanche ($k\,C_m$), action du sol nulle (jambe oscillante). Puissances : $\mathcal{P} = \sum m_i\vec{g}\cdot\vec{V}(G_i) + kC_m\dot\theta_f$.

### Q16
#### Solution
Liaisons parfaites (pivot hanche, encastrements genou/cheville verrouillés) ⇒ $\mathcal{P}_{int}(\Sigma') = 0$.

### Q17
#### Solution
TEC sur Σ′ : $\dfrac{dE_c}{dt} = \mathcal{P}_{ext} + \mathcal{P}_{int} = \mathcal{P}_{ext}$, soit $\dfrac{d}{dt}\left(\frac{1}{2}J_{eq}\dot\theta_f^2\right) = kC_m\dot\theta_f - \sum m_i g z_{G_i}' ...$ (terme de pesanteur).

### Q18
#### Solution
En développant (dérivée de ½J_eq θ̇² = J_eq θ̇ θ̈) et en divisant par θ̇ :

$$J_{eq}\frac{d\omega_m}{dt} = C_m(\theta) - C_r(\theta)$$

avec $J_{eq}$ (inertie équivalente ramenée, incluant le rotor via k²) et $C_r(\theta)$ couple résistant de pesanteur (fonction de θ).

### Q19
#### Solution
Démarche par le PFD : isoler Σ′, appliquer le **théorème du moment dynamique** en O₁ projeté sur $\vec{y_0}$ (la résultante dynamique projetée sur $\vec{y_0}$ élimine la réaction d'appui inconnue) : $\sum M_{O_1} = J_{O_1}\ddot\theta_f$, calculer les moments du poids de chaque solide (bras de levier fonction de θ) et du couple moteur ; on retrouve la même équation que le TEC.

### Q20
#### Solution
Coaxialité soleil/planétaires/couronne d'un étage : $D_0 = D_3 + 2D_1$ (couronne = soleil + 2 satellites), et pour le satellite compound : $D_2 = D_0 - D_1 - D_3$... soit les relations $D_0 = D_3 + D_1 + D_2$ et $D_1 + D_2 = D_0 - D_3$ selon la géométrie ; l'essentiel : **couronne = soleil + 2 satellites** ($Z_0 = Z_3 + 2Z_1$ à module égal, vérifié : 60 = 24 + 2×18 ✓).

### Q21
#### Solution
Formule de Willis avec couronne 0 fixe : $\dfrac{\omega_3 - \omega_{ps}}{\omega_0 - \omega_{ps}} = -\dfrac{Z_0}{Z_3}$, d'où $r = \dfrac{\omega_3}{\omega_{ps}} = 1 + \dfrac{Z_0}{Z_3} = 1 + \dfrac{60}{24} = 3{,}5$.

### Q22
#### Solution
3 étages identiques : $r_{global} = 3{,}5^3 = 42{,}875 \approx 43$. Dans le catalogue Maxon (annexe 4, image), on choisit le réducteur de rapport ≈ 43:1 (référence à lire dans l'annexe). $k = \omega_f/\omega_m = 1/42{,}875 \approx 0{,}0233$.

### Q23
#### Solution
Liaison hélicoïdale vis-écrou (pas p, filet à droite) : $x = x_0 + \dfrac{p}{2\pi}\beta$.

### Q24
#### Solution
Fermeture géométrique de la boucle (O B C A O) :

$$\vec{OB} + \vec{BC} + \vec{CA} + \vec{AO} = \vec{0}$$

avec $\vec{OB} = b\vec{y_1}$, $\vec{BC} = x\vec{x_1}$, $\vec{CA} = -a\vec{x_5}$.
En projetant sur $\vec{x_1}$ et $\vec{y_1}$ (avec $(x_1,x_5) = \theta$), on obtient x(θ), puis $\beta = \frac{2\pi}{p}(x(\theta) - x_0) = f(\theta)$. **Limite** : projection exacte selon la figure 14 (image).

### Q25
#### Solution
La figure 15 superpose le moment/masse simulé (Simscape) et mesuré : écarts notables selon les phases → le modèle dynamique est **approché** (hypothèses : genou verrouillé, liaisons parfaites, solide 1 fixe...). **Limite** : écarts à quantifier sur la figure (image).

### Q26
#### Solution
Masse du membre inférieur oscillant = M × (fractions segmentaires de l'annexe 5 : cuisse + jambe + pied). **Limite** : fractions en image ; ordre de grandeur ≈ 70 × 0,16 ≈ 11 kg.

### Q27
#### Solution
Couple nécessaire à la hanche = moment/masse de la figure 15 × masse du membre (Q26) ; couple disponible = C_nominal moteur EC 45 (136212) × r_global × η (annexe 6, image). Si C_disponible > C_hanche,max → moteur validé. **Limite** : valeurs du catalogue en image (annexe 6).

### Q28
#### Solution
Schéma cinématique du système interne BWS sur le DR (figure 16) : bâti, vis à billes (pivot/linéaire), colonnes de guidage, support inférieur, treuil, câble, ressorts, pignons coniques, moteur. **Limite** : DR image.

### Q29
#### Solution
Graphe des liaisons du sous-ensemble S = {vis, colonnes de guidage, support inférieur} : liaisons pivot/linéaire annulaire ou appui plan entre vis et support, liaisons entre colonnes et support... à compléter selon la figure 16 (image). Méthode : un sommet par solide, un arc par liaison avec sa classe.

### Q30
#### Solution
Degré d'hyperstatisme : $h = \sum$ inconnues de liaison − équations cinématiques. Pour un guidage par 2 colonnes (2 liaisons cylindriques équivalentes) : h = 1 (typiquement). **Limite** : graphe du Q29 (image) ; méthode : compter inconnues et équations du PFD projeté.

### Q31
#### Solution
Conséquence d'un hyperstatisme h = 1 : montage **statiquement indeterminé** → efforts de liaison non répartissables sans modèle de déformation ; nécessite un réglage/ajustement soigné (risque de coincement si défaut de parallélisme).

### Q32
#### Solution
4 ressorts identiques en **parallèle** : même allongement, efforts qui s'ajoutent → $k_{eq} = 4k$. (En série, ce serait k/4.)

### Q33
#### Solution
Ressort équivalent linéaire, nul pour y = 0 : $F_R = k_{eq}\,y = 4k\,y$.

### Q34
#### Solution
k = 2 kN/m par ressort → k_éq = 8 kN/m = 8 N/mm. Course verticale max lue sur la figure 17 / annexe 7 : amplitude 25 mm → $F_{R,max} = 8 \times 25 = 200$ N.

### Q35
#### Solution
Si F_T = 0, le câble se détend : perte de la mesure par le capteur, risque de jeu/à-coup, et le harnais ne soutient plus le patient (sécurité).

### Q36
#### Solution
$M_{mot} = \frac{R_t}{i_r\eta_C\eta_r}(F_T - F_R)$ ; avec F_T(t) = 480 + 200 sin(ωt) et F_R(t) lu sur les courbes de l'annexe 7 (image), on relève M_mot max et min. **Limite** : courbes annexe 7 (image) ; ordre de grandeur : $R_t/(i_r\eta_C\eta_r) = 0{,}0375/45{,}1 \approx 8{,}3\,10^{-4}$ m.

### Q37
#### Solution
Si $M_{mot} = M_{res}$ (équilibre) : $F_T - F_R = \dfrac{i_r\eta_C\eta_r}{R_t}M_{res} =$ constante (en N).

### Q38
#### Solution
D'après l'énoncé, $F_R(t) = 480 - 88{,}92\sin(\omega_e t)$ N (obtenu via $F_R = k_{eq}y + $ offset avec y sinusoïdal d'amplitude 25 mm). Plage : $F_R \in [480 - 88{,}92; 480 + 88{,}92] \approx [391; 569]$ N.

### Q39
#### Solution
Moteur CC (frottements négligés) : $U = (R+Lp)I + k_v\Omega$, $Jp\Omega = k_iI$ → $\Omega = \frac{k_i}{(R+Lp)Jp + k_ivk_v}U$, soit $T_{mot}(p) = \dfrac{k_i/(RJ)}{p(1+\tau_e p) + k_ik_v/(RJ)}$ avec $\tau_e = L/R$.

### Q40
#### Solution
- T₅ (câble/treuil/réducteur, F→M) : $T_5 = \dfrac{R_t}{i_r\eta_C\eta_r} = \dfrac{0{,}0375}{66\times0{,}95\times0{,}72} \approx 8{,}3\,10^{-4}$ m ;
- T₆ : $1/(Jp)$ (intégrale du couple → vitesse) ; T₇ = 1/p (intégrateur vitesse → distance D) ; T₈ (vis à billes, D→F_ressort via K_éq et pas p) : $F_R = K_{eq}D$ avec $K_{eq} = 8$ N/mm, et liaison vis : $\theta_{vis} = 2\pi D/p$. Valeurs littérales + numériques selon le schéma-blocs figure 20 (image pour le câblage exact).

### Q41
#### Solution
D'après la figure 20 : $U_{var}$ attaque le hacheur T₁ = K₁ = 10 ; la FTBF relie F_R à U_cons. On en déduit $H_1(p) = \dfrac{U_{var}(p)}{U_{cons}(p)} = \dfrac{1}{K_9 H_{BF}(p)} \cdot \dfrac{1}{K_1}$... soit littéralement $H_1 = \dfrac{1}{K_1 K_9 H_{BF}}$ selon le câblage de la figure 20 (image). Avec la FTBF fournie : $H_{BF}(p) = \dfrac{1/K_9}{1 + \tau_1p + \tau_2p^2 + \frac{p}{K_9\tau_3}}$.

### Q42
#### Solution
Avec $U_{cons} = K_9F_{cons}$ : $H_2(p) = \dfrac{\varepsilon_1(p)}{F_{cons}(p)} = 1 - K_9H_{BF}(p) = 1 - \dfrac{1}{1 + \tau_1p + \tau_2p^2 + \frac{p}{K_9\tau_3}}$.

### Q43
#### Solution
Erreur indicielle (TVF) : $\varepsilon_1(\infty) = \lim_{p\to0} p\,\varepsilon_1(p) = \lim_{p\to0} pH_2(p)\frac{500}{p} = 500(1 - K_9H_{BF}(0)) = 500(1 - 1) = 0$. Le système est de classe 1 (intégrateur T₇) → ε₁ = 0 < 2 % du CdC ✓.

### Q44
#### Solution
Erreur de poursuite : $F_{cons} = 500/p^2$ → $\varepsilon_2(\infty) = \lim_{p\to0} pH_2(p)\frac{500}{p^2} = 500\lim_{p\to0}\frac{1 - K_9H_{BF}(p)}{p} = 500K_9\left(\tau_1 + \frac{1}{K_9\tau_3}\right)$. Avec $\frac{1}{K_9\tau_3} = 133{,}1$ ms et K₉ = 10 mV/N : $\varepsilon_2 \approx 500\times 10\times(0{,}1331 + \tau_1) \approx 665$ N + terme en τ₁, soit ε₂/F_cons ≈ 133 % ≫ 5 % ✗.

### Q45
#### Solution
Conclusion : ε₁ conforme (< 2 %) mais **ε₂ non conforme** (> 5 %) → il faut un **correcteur PI** (ajout d'un intégrateur dans la chaîne directe pour passer en classe 2 et annuler l'erreur de poursuite). Risque : le correcteur PI peut provoquer des dépassements et déstabiliser (marge de phase à surveiller).

### Q46
#### Solution
y(0) = 0, amplitude 25 mm, période 0,5 s : $y(t) = 25\sin(2\pi t/0{,}5)\ \text{mm} = 25\sin(4\pi t)$ mm. Accélération : $a_y = \ddot y = -25(4\pi)^2\sin(4\pi t)\ \text{mm/s}^2$, soit $a_{y,max} = 25\times 157{,}9 \approx 3948\ \text{mm/s}^2 \approx 3{,}95\ \text{m/s}^2$. $F_T = (m_s + a m_b)(a_y + g)$ ; max pour a_y max et m_b = 135 kg : $F_{T,max} = (3 + 67{,}5)(9{,}81 + 3{,}95) \approx 70{,}5 \times 13{,}76 \approx 970$ N ≈ 950 N du CdC (±5 %) ✓.

### Q47
#### Solution
Le câble est soumis à de la **traction** (effort normal de tension F_T).

### Q48
#### Solution
$\frac{\Delta R}{R} = \frac{\Delta\rho}{\rho} + \frac{\Delta L}{L} - \frac{\Delta S}{S}$ avec $\frac{\Delta S}{S} = -2\nu\varepsilon$ et $\frac{\Delta\rho}{\rho} = (1-2\nu)\varepsilon$ (donné) :

$$K = \frac{\Delta R/R}{\Delta L/L}$$

$$K = (1-2\nu) + 1 + 2\nu = 2$$

### Q49
#### Solution
Le capteur CO 100-Y2 (SAUTER, annexe 8) a un calibre de 100 kg ≈ 981 N ≥ F_T,max = 950 N (±5 % → 997,5 N, couvert par la marge du constructeur) : il convient. **Limite** : tableau annexe 8 (image).

### Q50
#### Solution
Tension du capteur (pont alimenté sous 10 V, sensibilité 2 mV/V) : $U_{cr} = \dfrac{S\,V_{alim}}{F_{pleine\ échelle}}F = \dfrac{2\,10^{-3}\times 10}{981}\times 950 \approx 19{,}4$ mV (≈ 20 mV à pleine échelle).

### Q51
#### Solution
Ampli d'instrumentation 3 AOP (figure 25) : $V_a = V_b + R_1(...)$ ; finalement $V_s = \dfrac{R_3}{R_2}\left(1 + \dfrac{2R_1}{R_g}\right)U_{cr}$.

### Q52
#### Solution
R_g règle le **gain** de l'amplificateur (une seule résistance ajustable pour tout le gain).

### Q53
#### Solution
Les AOP d'entrée ont une **impédance d'entrée très élevée** : le montage prélève un courant négligeable sur le pont, donc ne perturbe pas la mesure de U_cr (pas de chargement du capteur).

### Q54
#### Solution
Gros diamètre (3 mm) → section S grande → résistance de ligne $R = \rho L/S = 0{,}0178\times 2/(\pi(1{,}5\,10^{-3})^2) \approx 5$ mΩ, négligeable devant 350 Ω : les fils ne déséquilibrent pas le pont et n'atténuent pas le signal.

### Q55
#### Solution
Depuis l'annexe 10 (datasheet RE40, image) : $\tau_e = L/R$ et $\tau_m = JR/(k_vk_i)$ (avec frottement visqueux). Diagramme de Bode du gain : deux pôles réels (1+τ_m p)(1+τ_e p), gain statique H_mo = 158 tr/min/V = 16,5 rad/s/V ; c'est un **passe-bas du 2nd ordre**. **Limite** : valeurs numériques de R, L, J, k dans l'annexe 10 (image).

### Q56
#### Solution
Le moteur se comporte comme un passe-bas (τ_e, τ_m) : si la fréquence de hachage est très supérieure à 1/τ_e et 1/τ_m, le courant est lissé et sa valeur moyenne vaut celle du régime continu → la MLI permet de régler la valeur moyenne de tension (donc la vitesse/couple) tout en gardant un courant peu ondulé.

### Q57
#### Solution
Il faut $T_h \ll \tau_e$, soit $f_h \gg 1/\tau_e$ (typiquement f_h ≥ 10/τ_e) pour que le courant soit quasi continu.

### Q58
#### Solution
Commande bipolaire (figure 27) : le pont applique +V_ff pendant αT_h et −V_ff pendant (1−α)T_h → $\langle u_m\rangle = (2\alpha - 1)V_{ff}$.

### Q59
#### Solution
Schéma équivalent du moteur CC à aimant permanent : source de fcem E = k_eΩ en série avec R et L, alimentée sous U.

### Q60
#### Solution
En négligeant R (et avec E ≈ ⟨u⟩) : pendant la phase haute, $L\frac{di}{dt} = V_{ff} - \langle u\rangle = V_{ff}(1 - (2\alpha-1)) = 2V_{ff}(1-\alpha)$ ; d'où $\Delta I = \frac{2V_{ff}(1-\alpha)\alpha T_h}{L} = \dfrac{2\alpha(1-\alpha)V_{ff}}{Lf_h}$. On diminue ΔI en augmentant L ou f_h, ou en évitant α ≈ 0,5.

### Q61
#### Solution
Pendant le temps de commutation non nul, les deux transistors d'un même bras peuvent être passants simultanément → **court-circuit de la source** (bras « traversant ») : risque de destruction des composants ; d'où les temps morts.

### Q62
#### Solution
Protocoles : (1) **R** : moteur bloqué, appliquer une tension continue U, mesurer I → R = U/I (à l'arrêt, E = 0) ; (2) **L** : réponse indicielle de i(t) à un échelon de tension, τ_e = L/R → L = τ_e R (oscillogramme) ; (3) **k_e** : entraîner le moteur à vitesse connue Ω (mesurée au tachymètre), mesurer E à vide → k_e = E/Ω.

### Q63
#### Solution
Essai de ralentissement (alimentation coupée, U = 0, E = k_eΩ) : $J\frac{d\omega}{dt} = -f\omega - C_f$ (C_f constant). Constante de temps mécanique : $\tau_m = J/f$. Solution : $\omega(t) = (\omega_0 + C_f/f)e^{-t/\tau_m} - C_f/f$.

### Q64
#### Solution
Allure : exponentielle décroissante de $\omega_0 + C_f/f$ vers la valeur négative $-C_f/f$ (asymptote), avec $\tau_m = J/f$. On détermine f par la pente : $f = -\dfrac{J}{\omega}\dfrac{d\omega}{dt}$ (ou f = J/τ_m).

---

*Fin du corrigé brut — 64 questions traitées.*
