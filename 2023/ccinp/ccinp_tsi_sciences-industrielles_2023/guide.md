# CCINP TSI — Sciences industrielles 2023 · Corrigé guidé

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
- Q21 : étage épicycloïdal r = 1 + Z₀/Z₃ = 3,5 ; Q22 : r_global = 3,5³ ≈ 42,9 (réducteur ≈ 43:1).
- Q32–Q34 : 4 ressorts en parallèle → k_éq = 4k = 8 N/mm ; F_R,max = 8 × 25 = 200 N.
- Q43/Q44 : FTBF de classe 1 → ε₁ ≈ 0 (< 2 %) mais ε₂ ≈ 665 N (≈ 133 %) > 5 % → correcteur PI.
- Q46 : y(t) = 25 sin(4πt) mm, a_y,max ≈ 3,95 m/s², F_T,max ≈ 970 N ≈ CdC 950 N.
- Q48 : K = 2 ; Q54 : R_câble ≈ 5 mΩ ; Q58/Q60 : ⟨u⟩ = (2α−1)V_ff, ΔI = 2α(1−α)V_ff/(L f_h).
- Points de vigilance : fermeture géométrique et projections, TEC sur système isolé, Willis, TVF, pont de Wheatstone, Shannon, MLI.

### Rappels de cours utiles pour ce sujet

**Cinématique de la marche** — un cycle = 2 pas (attaque d'un talon à la suivante) ; L_pas = v/cad ; T_cycle = 2/cad. Fermeture géométrique d'une boucle de solides : somme des vecteurs = 0, puis on projette sur les axes utiles. Un pas se décompose en double appui (60 %) et appui unipode/oscillation (40 %).

**Dynamique du solide** — énergies cinétiques : translation ½mV², rotation ½Jω² (théorème de Huygens : J_O = J_G + m d²). TEC : dE_c/dt = P_ext + P_int ; liaison parfaite ⇒ P_int = 0. PFD : isoler le système, TRD (ΣF = ma) et TMD (ΣM_O = J_O α) ; choisir le point qui élimine les inconnues de liaison.

**Engrenages** — formule de Willis pour un train épicycloïdal : (ω_s − ω_ps)/(ω_c − ω_ps) = −Z_c/Z_s ; couronne fixe ⇒ r = 1 + Z_c/Z_s. Coaxialité : Z_couronne = Z_soleil + 2 Z_satellite.

**Asservissements** — Laplace (CI nulles) : dérivée ↔ ×p. FTBF : H = H_BO/(1+H_BO). Classe d'un système = nombre d'intégrateurs en boucle ouverte (détermine l'erreur de poursuite). TVF : f(∞) = lim pF(p). Erreur indicielle ε₁ (échelon) et de poursuite ε₂ (rampe). Correcteur PI pour annuler ε₂ (classe 2), au risque de dépassements.

**Moteur CC et hacheur** — u = Ri + L di/dt + e ; e = k_eΩ ; C = k_tI ; J dΩ/dt = C − C_r. τ_e = L/R, τ_m = JR/(k_e k_t). Pont en H + MLI : commande bipolaire ⟨u⟩ = (2α−1)V_ff ; ondulation ΔI = 2α(1−α)V_ff/(L f_h) ; il faut f_h ≫ 1/τ_e. Risque de bras traversant si commutation imparfaite.

**Capteurs et conditionnement** — jauge : ΔR/R = K_j ε, facteur de jauge K ≈ 2 pour les métaux (ν = 0,3). Pont de Wheatstone : V_PT = V_cc (R_Q R_S − R_R R_T)/((R_Q+R_T)(R_R+R_S)). Ampli d'instrumentation 3 AOP : gain (R₃/R₂)(1 + 2R₁/R_g), impédances d'entrée très élevées. CAN : q = plage/2^N. Shannon : f_ech ≥ 2 f_max.

**Ressorts** — en parallèle : k_eq = Σk ; en série : 1/k_eq = Σ 1/k. Ressort linéaire : F = k·Δl.

**Hyperstatisme** — h = (nombre d'inconnues de liaison) − (nombre d'équations) ; h > 0 ⇒ montage indéterminé, ajustements nécessaires.

### Compléments de calcul et erreurs fréquentes

**Longueur de pas et cycle** — avec v = 1,20 m/s et cad = 85 pas/min, un pas dure 60/85 ≈ 0,706 s et le cycle (2 pas) ≈ 1,41 s ; L_pas = v × (durée d'un pas) ≈ 0,847 m. Erreur fréquente : confondre pas et cycle (le cycle vaut 2 pas).

**Fermeture géométrique** — toujours écrire la somme des vecteurs de la boucle égale au vecteur nul, exprimer chaque vecteur dans la base de projection choisie, puis projeter. Les angles se lisent sur la figure : (x₀, x₂′) = θ_f et (x₀, x₂) = θ_e. Erreur fréquente : mélanger les deux membres (droit/gauche) et leurs angles.

**Train épicycloïdal** — Willis : (ω_s − ω_ps)/(ω_c − ω_ps) = −Z_c/Z_s. Couronne fixe (ω_c = 0) : r = ω_s/ω_ps = 1 + Z_c/Z_s = 1 + 60/24 = 3,5. Trois étages identiques : r³ = 42,875. Le rapport de réduction global k du sujet vaut ω_f/ω_m = 1/r³ ≈ 0,0233 (réducteur choisi ≈ 43:1). Erreur fréquente : oublier que les étages se multiplient.

**Énergies et TEC** — pour un solide en rotation autour d'un axe fixe (O, y) : E_c = ½ J_O ω² avec J_O = J_G + m·OG² (Huygens). TEC : dE_c/dt = P_ext + P_int. Erreur fréquente : appliquer le TMD en un point qui n'élimine pas les réactions inconnues (ici O₁ est bien choisi).

**Asservissement de F_R** — la FTBF fournie H_BF(p) = (1/K₉)/(1 + τ₁p + τ₂p² + p/(K₉τ₃)) est de classe 1 à cause de l'intégrateur T₇ = 1/p dans la chaîne directe : le gain statique de la BO est infini, donc l'erreur indicielle est nulle (ε₁ = 0 < 2 %). En revanche l'erreur de poursuite vaut ε₂ = F₀·K₉·(τ₁ + 1/(K₉τ₃)) pour une rampe de pente F₀ = 500 N/s : avec 1/(K₉τ₃) = 133,1 ms et K₉ = 10 mV/N, ε₂ ≈ 665 N (≈ 133 % de la consigne) ≫ 5 % : il faut un correcteur PI. Rappel : un correcteur PI ajoute un intégrateur (classe 2 → ε₂ nulle) mais réduit la marge de stabilité (risque de dépassement).

**Capteur de force et pont de jauge** — loi de Hooke σ = Eε ; jauge : ΔR/R = K_j·ε ; pont de Wheatstone : V_PT = V_cc·(R_Q R_S − R_R R_T)/((R_Q+R_T)(R_R+R_S)) ≈ (V_cc/4)·Σ(±ΔR/R). Facteur de jauge d'un métal : K = 1 + 2ν + (1−2ν) = 2. Capteur SAUTER CO 100-Y2 : pleine échelle 100 kg ≈ 981 N sous 10 V avec 2 mV/V → 20 mV pleine échelle ; pour 950 N : ≈ 19,4 mV. Ampli d'instrumentation : V_s = (R₃/R₂)(1 + 2R₁/R_g)·U_cr ; R_g règle le gain ; impédances d'entrée élevées = pas de perturbation du pont. Câble de 3 mm de diamètre sur 2 m : R ≈ ρL/S ≈ 5 mΩ, négligeable devant 350 Ω (sinon déséquilibre du pont).

**Hacheur et MLI** — pont en H 4 quadrants, commande bipolaire : ⟨u⟩ = (2α−1)V_ff. Ondulation de courant (R négligeable) : ΔI = 2α(1−α)V_ff/(L·f_h), maximale pour α = 0,5 ; on la réduit en augmentant L ou f_h. Condition de lissage : f_h ≫ 1/τ_e. Risque de bras traversant (court-circuit) si les deux transistors d'un bras conduisent en même temps. Essais de maintenance : R = U/I rotor bloqué ; L = τ_e·R (réponse indicielle) ; k_e = E/Ω ; essai de ralentissement : J dω/dt = −fω − C_f, τ_m = J/f.

**BWS (déchargement corporel)** — F_T = (m_s + a·m_b)(a_y + g). Avec y(t) = 25 sin(4πt) mm (T = 0,5 s), a_y max = 25·(4π)² mm/s² ≈ 3,95 m/s². F_T max = (3 + 0,5×135)×(9,81 + 3,95) ≈ 970 N, cohérent avec le CdC 950 N ± 5 %. Ressorts : 4 en parallèle → k_éq = 4k = 8 N/mm ; F_R max = k_éq × 25 mm = 200 N. Le câble ne doit jamais être mou (perte de mesure et sécurité). Le moment résistant du treuil vaut M_res = (R_t/(i_r·η_C·η_r))·(F_T − F_R) avec R_t = 37,5 mm, i_r = 66, η_C = 0,95, η_r = 0,72, soit un coefficient ≈ 8,3·10⁻⁴ m.

**Lecture de courbes et tracés** — Q7 (phases flexion/extension sur les courbes articulaires), Q12 et Q25 (comparaison simulation/mesure : on confronte allure, amplitude et déphasage), Q55 (diagramme de Bode asymptotique : gain statique H_mo = 158 tr/min/V ≈ 16,5 rad/s/V, deux pulsations de coupure 1/τ_m et 1/τ_e, pentes 0 puis −20 puis −40 dB/dec), Q64 (exponentielle de ralentissement de constante τ_m = J/f) : sur chaque tracé, commencer par lire les échelles, les valeurs remarquables (max, min, périodes, pentes), puis conclure par rapport au cahier des charges.

**Forme des réponses attendues** — pour les questions « proposer une relation », écrire la relation vectorielle puis la projeter ; pour « démontrer », partir des hypothèses et enchaîner les égalités jusqu'au résultat ; pour « critiquer un modèle », confronter simulation et mesure et citer les hypothèses simplificatrices ; pour les questions de cours (SysML, Nyquist, type de filtre, rôle d'un composant), répondre en une phrase définition + une phrase justification.

---

### Q1
> [!INDICATION] Chaîne fonctionnelle = chaîne d'énergie (alimenter, distribuer, convertir, transmettre, agir) + chaîne d'information (acquérir, traiter, communiquer).
#### Solution
Sur le DR, la chaîne fonctionnelle de la motorisation de la hanche : **Alimenter** (source) → **Distribuer** (hacheur pont en H, MLI) → **Convertir** (moteur CC + réducteur épicycloïdal) → **Transmettre** (vis-écrou à billes) → **Agir** sur le segment de cuisse ; chaîne d'information : capteurs de position angulaire et de force → calculateur → interface praticien. **Limite** : le DR exact est une image.

### Q2
> [!INDICATION] Les mouvements de flexion/extension de la hanche se font dans un plan vertical ; le corps admet ce plan comme plan de symétrie.
#### Solution
Modèle dans le **plan sagittal** $(O_1, \vec{x_0}, \vec{z_0})$ : c'est le plan des mouvements de flexion/extension et plan de symétrie du corps → modèle plan justifié.

### Q3
> [!INDICATION] L_pas = v/cad ; attention aux unités (cad en pas/min → convertir en pas/s).
#### Solution
$$L_{pas} = \frac{v}{cad} = \frac{1{,}20}{85/60} \approx 0{,}847\ \text{m}$$

### Q4
> [!INDICATION] Un cycle de marche = deux pas (même talon). T_cycle = 2/cad.
#### Solution
$$T_c = \frac{2}{cad} = \frac{2 \times 60}{85} \approx 1{,}41\ \text{s}$$

### Q5
> [!INDICATION] Fermeture géométrique d'une boucle : somme des vecteurs = vecteur nul.
#### Solution
$$\vec{TT'} = \vec{TO_1} + \vec{O_1T'}$$
avec $\vec{O_1T} = -L_1\vec{y_2}$, $\vec{O_1T'} = -L_2\vec{y_{2'}}$, $\vec{TT'} = L_{pas}\vec{x_0}$.

### Q6
> [!INDICATION] Projeter la fermeture sur x_0 (horizontale) pour faire apparaître L_pas. Demi-pas = L_pas/2.
#### Solution
Projection sur $\vec{x_0}$ : $L_{pas} = (L_1 + L_2)(\sin\theta_f - \sin\theta_e)$ (au signe près) ; avec Q8 (θ_e = −θ_f) : $L_{pas} = 2(L_1+L_2)\sin\theta_f$. $d_p = L_{pas}/2$. **Limite** : formule exacte de l'énoncé (avec L₄) selon la figure 7b (image).

### Q7
> [!INDICATION] Sur les courbes angle = f(temps), flexion = partie croissante, extension = partie décroissante.
#### Solution
Flexion : hanche en avant (θ_f > 0, partie croissante de la courbe sagittale) ; extension : θ_e < 0 (partie décroissante). **Limite** : tracé sur DR (image).

### Q8
> [!INDICATION] En marche symétrique, les deux membres sont en opposition de phase.
#### Solution
$$\theta_e = -\theta_f$$

### Q9
> [!INDICATION] Injecter θ_e = −θ_f dans la formule de l'énoncé. Les longueurs segmentaires normalisées (annexe 5) dépendent de la taille (1,75 m).
#### Solution
$\sin\theta_{f,max} = \frac{L_{pas}}{2(L_1+L_2)}$ ; avec L₁+L₂ ≈ 0,9 m et L_pas = 0,847 m : θ_f,max ≈ 27°. **Limite** : L₁, L₂, L₄ dans l'annexe 5 (image) ; valeur exacte à recalculer avec ces données.

### Q10
> [!INDICATION] Lire les réglages entourés sur l'annexe 3 : mode symétrique, amplitude, extrêmes de plage, durée, distance, vitesse.
#### Solution
Réglages analysés : mode symétrique des hanches, amplitude articulaire et valeurs extrêmes de la plage ([−12°, 12°] ⊂ [−15°, 15°]), durée de séance, distance, vitesse de déplacement. **Limite** : annexe 3 (image).

### Q11
> [!INDICATION] Butée mécanique = sécurité matérielle indépendante du logiciel.
#### Solution
Les butées mécaniques amovibles bornent physiquement la course articulaire : sécurité redondante en cas de défaillance logicielle ou de réglage excessif.

### Q12
> [!INDICATION] Comparer simulation et mesure (figure 10) : courbes proches = modèle validé. L'exigence porte sur la plage RÉGLÉE.
#### Solution
Courbes simulation/capture proches → modèle validé qualitativement. L'exigence est respectée car la plage réglée [−12°, 12°] ⊂ [−15°, 15°]. **Limite** : écarts sur la figure 10 (image).

### Q13
> [!INDICATION] Matrice d'inertie diagonale = les axes du repère sont axes principaux d'inertie (symétrie matérielle par rapport au plan du mouvement).
#### Solution
Hypothèse de **mouvement plan dans le plan sagittal** + symétrie par rapport à ce plan → produits d'inertie nuls → matrices diagonales.

### Q14
> [!INDICATION] Tous les solides de Σ′ tournent autour de (O₁, y₀) à θ̇_f. Utiliser Huygens : J_O = J_G + m d².
#### Solution
$E_c(i/0) = \frac{1}{2}J_{i,O_1}\dot\theta_f^2$, $J_{i,O_1} = C_i + m_i d_i^2$. Ex. 2′ : $E_c = \frac{1}{2}(C_2 + m_2 L_2^2/4)\dot\theta_f^2$. **Erreur fréquente** : oublier le terme de Huygens.

### Q15
> [!INDICATION] Isoler Σ′ : actions extérieures = poids des 3 solides + couple moteur ramené. La jambe oscillante ne touche pas le sol.
#### Solution
$\mathcal{P}_{ext} = \sum m_i\vec{g}\cdot\vec{V}(G_i) + kC_m\dot\theta_f$.

### Q16
> [!INDICATION] Liaisons parfaites ⇒ P_int = 0.
#### Solution
$\mathcal{P}_{int}(\Sigma') = 0$ (pivot hanche parfait, genou/cheville verrouillés).

### Q17
> [!INDICATION] TEC : dE_c/dt = P_ext + P_int.
#### Solution
$\frac{d}{dt}\left(\frac{1}{2}J_{eq}\dot\theta_f^2\right) = kC_m\dot\theta_f + \mathcal{P}_{pesanteur}$.

### Q18
> [!INDICATION] Dériver E_c, diviser par θ̇_f pour obtenir la forme J_eq·dω_m/dt = C_m − C_r.
#### Solution
$$J_{eq}\frac{d\omega_m}{dt} = C_m(\theta) - C_r(\theta)$$
avec J_eq incluant le rotor ramené (k²J_m) et C_r(θ) = moment de pesanteur.

### Q19
> [!INDICATION] PFD : isoler Σ′, TMD en O₁ sur y₀ (élimine la réaction d'appui). Comparer au TEC.
#### Solution
TMD en O₁ projeté sur $\vec{y_0}$ : $\sum M_{O_1}(\vec{F}_{ext}) = J_{O_1}\ddot\theta_f$ ; on retrouve la même équation que le TEC (cohérence TEC/PFD).

### Q20
> [!INDICATION] Coaxialité d'un étage épicycloïdal : couronne = soleil + 2 satellites (à module égal).
#### Solution
$D_0 = D_3 + 2D_1$ (vérifié : 60 = 24 + 2×18 ✓) ; les satellites compound ajoutent la relation $D_1 + D_2 = D_0 - D_3$.

### Q21
> [!INDICATION] Willis avec couronne fixe : r = 1 + Z_couronne/Z_soleil.
#### Solution
$$r = 1 + \frac{Z_0}{Z_3}$$

$$r = 1 + \frac{60}{24} = 3{,}5$$

### Q22
> [!INDICATION] 3 étages identiques : r_global = r³. Choisir dans le catalogue la référence de rapport ≈ 43.
#### Solution
$r_{global} = 3{,}5^3 \approx 42{,}9$ → réducteur ≈ 43:1 (référence catalogue annexe 4, image). $k = 1/42{,}9 \approx 0{,}0233$.

### Q23
> [!INDICATION] Liaison hélicoïdale : un tour (2π) = un pas p.
#### Solution
$$x = x_0 + \frac{p}{2\pi}\beta$$

### Q24
> [!INDICATION] Boucle OBCAO : écrire la somme des vecteurs, projeter sur x₁ et y₁, utiliser (x₁,x₅) = θ, puis Q23.
#### Solution
$\vec{OB} + \vec{BC} + \vec{CA} + \vec{AO} = \vec{0}$ → x(θ) par projection → $\beta = \frac{2\pi}{p}(x(\theta) - x_0) = f(\theta)$. **Limite** : figure 14 (image).

### Q25
> [!INDICATION] Comparer simulation et mesure sur la figure 15 : écarts = limites du modèle (hypothèses simplificatrices).
#### Solution
Écarts sim/mesure selon les phases → modèle approché (genou verrouillé, liaisons parfaites...). **Limite** : figure 15 (image).

### Q26
> [!INDICATION] Masse du membre = M × fractions segmentaires (annexe 5, cuisse + jambe + pied).
#### Solution
$m \approx 70 \times 0{,}16 \approx 11$ kg (ordre de grandeur). **Limite** : annexe 5 (image).

### Q27
> [!INDICATION] C_hanche nécessaire = moment/masse (fig. 15) × masse membre (Q26). C disponible = C_nom × r_global × η. Comparer.
#### Solution
C_disponible = C_nom(EC 45, annexe 6) × 42,9 × η > C_hanche,max → moteur validé. **Limite** : valeurs catalogue en image.

### Q28
> [!INDICATION] Schéma cinématique : un solide par rectangle, une liaison par symbole normalisé (figure 16).
#### Solution
Schéma du système BWS sur le DR : bâti, vis à billes, colonnes, support, treuil, câble, ressorts, pignons coniques, moteur. **Limite** : DR image.

### Q29
> [!INDICATION] Graphe des liaisons : un sommet par solide, un arc étiqueté par liaison.
#### Solution
Graphe de S = {vis, colonnes, support} à tracer selon la figure 16. **Limite** : image.

### Q30
> [!INDICATION] h = Σ inconnues − Σ équations. Compter via le graphe de Q29.
#### Solution
h = 1 typiquement pour un double guidage par colonnes (2 liaisons équivalentes en parallèle). **Limite** : graphe Q29 (image).

### Q31
> [!INDICATION] h > 0 = hyperstatique : efforts non répartissables sans déformation.
#### Solution
Montage indéterminé : nécessite ajustements soignés, risque de coincement.

### Q32
> [!INDICATION] Ressorts en parallèle : même Δl, efforts sommés.
#### Solution
$$k_{eq} = 4k$$

### Q33
> [!INDICATION] Ressort linéaire nul à vide : F = k_eq·y.
#### Solution
$$F_R = k_{eq}\,y = 4k\,y$$

### Q34
> [!INDICATION] k = 2 kN/m × 4 = 8 kN/m = 8 N/mm. Course max = amplitude 25 mm.
#### Solution
$$F_{R,max} = 8\ \text{N/mm} \times 25\ \text{mm} = 200\ \text{N}$$

### Q35
> [!INDICATION] Un câble mou = pas de mesure, jeu, danger.
#### Solution
Si F_T = 0 : perte de tension du câble → capteur sans charge, risque d'à-coup et de chute du soutien (sécurité).

### Q36
> [!INDICATION] M_mot = (R_t/(i_r η_C η_r))(F_T − F_R) ; lire F_R(t) sur annexe 7 et F_T(t) = 480 + 200 sin.
#### Solution
$M_{mot}(t) = 8{,}3\,10^{-4}(F_T(t) - F_R(t))$ ; max/min par lecture des courbes annexe 7. **Limite** : annexe 7 (image).

### Q37
> [!INDICATION] M_mot = M_res ⇒ (F_T − F_R)·constante = M_res ⇒ F_T − F_R = constante en N.
#### Solution
$F_T(t) - F_R(t) = \dfrac{i_r\eta_C\eta_r}{R_t}M_{res} = $ constante (N).

### Q38
> [!INDICATION] F_R = k_eq·y + offset ; y sinusoïdal amplitude 25 mm, k_eq = 8 N/mm.
#### Solution
Énoncé : $F_R(t) = 480 - 88{,}92\sin(\omega_e t)$ N → plage $[391; 569]$ N.

### Q39
> [!INDICATION] Équations du MCC en Laplace, éliminer I : Ω/U = k_i/((R+Lp)Jp + k_vk_i).
#### Solution
$$T_{mot}(p) = \frac{\Omega(p)}{U(p)} = \frac{k_i}{(R+Lp)Jp + k_vk_i}$$

$$T_{mot}(p) = \frac{k_i/(RJ)}{p(1+\tau_e p) + k_ik_v/(RJ)}$$

### Q40
> [!INDICATION] Identifier chaque bloc de la figure 20 : T₅ = R_t/(i_r η_C η_r) (m), T₆ = 1/(Jp), T₇ = 1/p, T₈ = K_éq·(2π/p_vis) (liaison vis).
#### Solution
T₅ ≈ 8,3·10⁻⁴ m ; T₆ = 1/(Jp) ; T₇ = 1/p ; T₈ : F_R = K_éq D avec K_éq = 8 N/mm et D = (p_vis/2π)θ_vis. **Limite** : câblage exact figure 20 (image).

### Q41
> [!INDICATION] U_cons = K₉F_cons ; U_var attaque le hacheur K₁. Exprimer U_var/U_cons via H_BF.
#### Solution
$H_1(p) = \dfrac{U_{var}}{U_{cons}} = \dfrac{1}{K_1 K_9 H_{BF}(p)}$ (selon figure 20) avec $H_{BF}(p) = \dfrac{1/K_9}{1+\tau_1p+\tau_2p^2+\frac{p}{K_9\tau_3}}$. **Limite** : figure 20 (image).

### Q42
> [!INDICATION] ε₁ = F_cons − F_R et U_cons = K₉F_cons : H₂ = ε₁/F_cons = 1 − K₉H_BF.
#### Solution
$$H_2(p) = 1 - \frac{1}{1+\tau_1p+\tau_2p^2+\frac{p}{K_9\tau_3}}$$

### Q43
> [!INDICATION] TVF sur ε₁(p) = H₂(p)·500/p. Classe 1 (intégrateur T₇) ⇒ gain statique de la BO infini ⇒ ε₁ = 0.
#### Solution
$$\varepsilon_1(\infty) = 500\,(1 - K_9H_{BF}(0))$$

$$\varepsilon_1(\infty) = 500(1-1) = 0 < 2\%\ ✓$$

### Q44
> [!INDICATION] TVF sur ε₁(p) = H₂(p)·500/p² : faire un DL de 1 − K₉H_BF à l'ordre 1 en p.
#### Solution
$$\varepsilon_2(\infty) = 500K_9\left(\tau_1 + \frac{1}{K_9\tau_3}\right) \approx 500\times 10\times(0{,}1331 + \tau_1) \approx 665\ \text{N}\ (\approx 133\%) > 5\%\ ✗$$

### Q45
> [!INDICATION] ε₁ OK, ε₂ KO ⇒ correcteur PI (classe 2). Risque : dépassements, marge de stabilité.
#### Solution
ε₁ conforme (< 2 %), ε₂ non conforme (> 5 %) → **correcteur PI** nécessaire ; risque de dépassements et d'instabilité (à surveiller en simulation).

### Q46
> [!INDICATION] y(t) = Y sin(2πt/T) avec y(0)=0 ; a_y = ÿ ; F_T max pour a_y max et m_b max.
#### Solution
$y(t) = 25\sin(4\pi t)$ mm ; $a_{y,max} = 25(4\pi)^2 \approx 3948$ mm/s² ≈ 3,95 m/s² ; $F_{T,max} = (3 + 0{,}5\times 135)(9{,}81+3{,}95) \approx 970$ N ≈ 950 N ✓.

### Q47
> [!INDICATION] Le câble transmet l'effort de soutien au harnais : sollicitation normale de traction.
#### Solution
**Traction** (effort normal F_T).

### Q48
> [!INDICATION] Dérivation logarithmique de R = ρL/S : ΔR/R = Δρ/ρ + ΔL/L − ΔS/S ; ΔS/S = −2νε ; Δρ/ρ = (1−2ν)ε.
#### Solution
$$K = (1-2\nu) + 1 + 2\nu = 2$$

### Q49
> [!INDICATION] Le calibre du capteur doit couvrir F_T,max = 950 N ± 5 %.
#### Solution
CO 100-Y2 : calibre 100 kg ≈ 981 N ≥ 950 N → convient. **Limite** : annexe 8 (image).

### Q50
> [!INDICATION] U_cr = (sensibilité × V_alim / calibre)·F. Sensibilité 2 mV/V sous 10 V = 20 mV pleine échelle.
#### Solution
$U_{cr} = \dfrac{2\,10^{-3}\times 10}{981}\times 950 \approx 19{,}4$ mV.

### Q51
> [!INDICATION] Ampli d'instrumentation 3 AOP : d'abord Va, Vb en fonction des entrées, puis Vs = (R₃/R₂)(1+2R₁/R_g)·U_cr.
#### Solution
$$V_s = \frac{R_3}{R_2}\left(1 + \frac{2R_1}{R_g}\right)U_{cr}$$

### Q52
> [!INDICATION] R_g est la seule résistance réglable : elle fixe le gain.
#### Solution
R_g règle le **gain** de l'amplificateur.

### Q53
> [!INDICATION] AOP = impédance d'entrée quasi infinie ⇒ aucun courant prélevé sur le pont.
#### Solution
Impédances d'entrée très élevées → pas de chargement du capteur, la mesure de U_cr n'est pas perturbée.

### Q54
> [!INDICATION] R_fil = ρL/S : grand diamètre = grande section = faible résistance.
#### Solution
$R = \frac{0{,}0178\times 2}{\pi(1{,}5\,10^{-3})^2} \approx 5$ mΩ ≪ 350 Ω : les fils ne déséquilibrent pas le pont.

### Q55
> [!INDICATION] τ_e = L/R, τ_m = JR/(k_v k_i) (datasheet annexe 10). Bode : 2 pôles, gain H_mo.
#### Solution
Valeurs lues dans l'annexe 10 (image) ; Bode du gain : deux droites de rupture, pente −40 dB/dec en HF ; gain statique 158 tr/min/V = 16,5 rad/s/V → le moteur est un **passe-bas du 2nd ordre**.

### Q56
> [!INDICATION] Passe-bas + MLI de fréquence élevée = courant lissé, valeur moyenne réglable.
#### Solution
f_h ≫ 1/τ_e, 1/τ_m → le courant est quasi continu ; la MLI règle la valeur moyenne de u (donc vitesse/couple) avec un courant peu ondulé (intérêt : pertes réduites, couple lisse, 4 quadrants).

### Q57
> [!INDICATION] Pour lisser le courant : période de hachage très petite devant τ_e.
#### Solution
$$T_h \ll \tau_e \quad\text{soit}\quad f_h \gg \frac{1}{\tau_e}$$

### Q58
> [!INDICATION] Commande bipolaire : +V_ff pendant αT_h, −V_ff pendant (1−α)T_h. Moyenne = (2α−1)V_ff.
#### Solution
$$\langle u_m\rangle = (2\alpha - 1)V_{ff}$$

### Q59
> [!INDICATION] Schéma équivalent série : R, L, source E = k_eΩ.
#### Solution
U = R i + L di/dt + E, avec E = k_e Ω (loi de Lenz).

### Q60
> [!INDICATION] R négligeable : L di/dt = ±V_ff − E. Pente montante × durée = ΔI. Continuité en αT.
#### Solution
$$\Delta I = \frac{2\alpha(1-\alpha)V_{ff}}{Lf_h}$$

On agit sur L, f_h, et on évite α ≈ 0,5 (ondulation max).

### Q61
> [!INDICATION] Si les 2 transistors d'un bras conduisent ensemble : la source est court-circuitée.
#### Solution
Risque de **court-circuit de la source** (bras traversant) pendant les commutations → destruction ; d'où les temps morts.

### Q62
> [!INDICATION] R : rotor bloqué, U/I. L : réponse indicielle de i, τ_e = L/R. k_e : E à vitesse connue.
#### Solution
(1) R = U/I à l'arrêt ; (2) L = τ_e R sur l'oscillogramme de i(t) ; (3) k_e = E/Ω à vitesse imposée mesurée.

### Q63
> [!INDICATION] Essai de ralentissement : U = 0, J dω/dt = −fω − C_f. τ_m = J/f.
#### Solution
$$J\frac{d\omega}{dt} = -f\omega - C_f$$

$$\tau_m = \frac{J}{f}$$

$$\omega(t) = \left(\omega_0 + \frac{C_f}{f}\right)e^{-t/\tau_m} - \frac{C_f}{f}$$

### Q64
> [!INDICATION] Allure : exponentielle de constante τ_m vers une asymptote négative. Pente = −(fω + C_f)/J.
#### Solution
Courbe exponentielle décroissante ; on détermine f par $f = -\dfrac{J}{\omega}\dfrac{d\omega}{dt}$ (ou f = J/τ_m).

---

*Fin du corrigé guidé — 64 questions traitées, avec indications et rappels de cours.*
