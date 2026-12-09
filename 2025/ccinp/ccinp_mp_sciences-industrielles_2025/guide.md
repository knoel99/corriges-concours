# CCINP MP — Sciences industrielles 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Sciences industrielles du concours CCINP, filière MP, session 2025 (épreuve mutualisée avec E3A-Polyttech, durée 4 h, **calculatrices interdites**). Sujet de 21 pages, 3 pages d'annexes et un document réponse (DR) de 22 pages, à rendre en totalité. Le support est le **robot à géométrie variable B2P2** (VGTV, *Variable Geometry Tracked Vehicle*) du laboratoire LARIS (Angers) : châssis arrière propulsif à deux essieux, partie avant inclinable (angle θ) et translatable (élongation e) actionnées par deux moteurs, chenilles inextensibles, 4 batteries 12 V.

**Découpage et notions mobilisées** — quatre parties indépendantes, **48 questions** :

- **Partie I (Q1–Q15)** : statique puis dynamique du solide (théorème du moment statique/dynamique en un point de contact), ratio de franchissement, géométrie du triangle et longueur de chenille (fermeture géométrique, projections) ;
- **Partie II (Q16–Q28)** : électrocinétique et moteur à courant continu (équations électriques/mécaniques, transformée de Laplace), asservissement (schéma bloc, FTBO/FTBF, diagramme de Bode, marges, correcteur P puis PI, erreur de perturbation), protection du moteur ;
- **Partie III (Q29–Q43)** : capteur accélérométrique (étalonnage offset/gain), informatique en Python (lecture de fichier texte, listes, filtre passe-bas par Euler explicite, calcul d'angles, correction atan2) ;
- **Partie IV (Q44–Q48)** : bases de données et requêtes SQL (clés primaires/étrangères, JOIN, SUM, WHERE), synthèse globale.

**Difficulté et gestion du temps** : 4 h pour 48 questions, soit 5 minutes par question en moyenne — il faut avancer sans s'arrêter. Les questions à ne pas manquer : Q1–Q3 (statique directe), Q9–Q15 (géométrie guidée), Q16–Q18 (calculs guidés), Q31–Q35 et Q41/Q43 (Python classique), Q44–Q47 (SQL direct). Les questions appuyées sur des figures (Q6, Q7, Q19, Q24, Q27, Q28, Q37, Q42) demandent surtout la méthode. **Rappel de cours utile partout** : théorèmes de la mécanique du solide en statique/dynamique, transformée de Laplace à conditions initiales nulles, formes canoniques et diagramme de Bode, filtre passe-bas du premier ordre $\tau\,dS/dt + S = E$.

**Limite de la source** : extraction texte sans OCR ; figures, annexe 1 (diagramme des exigences), documentation ADXL335 et DR en images. Pour ces questions, la méthode est donnée et la réponse déductible du texte, avec la limite signalée.

## Partie I — Caractérisation des performances de franchissement et condition de fonctionnement à géométrie variable

Cette partie enchaîne une étude de franchissement d'une marche par une roue (Q1–Q5), la lecture du ratio de franchissement du B2P2 (Q6–Q8), puis la condition géométrique de tension de chenille (Q9–Q15). **Rappel de cours** : pour un solide en équilibre, le théorème du moment statique en un point P annule le moment des actions inconnues exercées en P ; en dynamique, le théorème du moment dynamique en G s'écrit $J\,\dot{\Omega} = \mathcal{M}_G(\text{actions})\cdot\vec{z}$ ; la résultante dynamique projetée donne les inconnues de liaison. En géométrie, une fermeture de chaîne s'écrit $\sum \overrightarrow{A_iA_{i+1}} = \vec{0}$ et se projette sur une base fixe.

**I.1 — Ratio de franchissement (Q1–Q8).**

### Q1
> [!INDICATION]
> On veut F sans connaître X et Y (actions au point I) : choisir le point où le moment de ces actions est nul.

#### Solution
Le **théorème du moment statique au point I** : le moment en I des actions de contact exercées en I y est nul, il ne reste que les moments de F et de P.

> [!METHODE]
> Dès qu'une inconnue d'action de contact est gênante, prendre le moment au point d'application de cette action.

### Q2
> [!INDICATION]
> Exprimer le vecteur IG (le coin de la marche est à la hauteur h, le centre G à la hauteur R) et calculer les moments de F et de P en I.

> [!INDICATION]
> Poser d = √(R²−(R−h)²) = √(h(2R−h)) ; écrire le TMS en I selon z0 et isoler F.

#### Solution
Au décollement en A : $\overrightarrow{IG} = -d\,\vec{x_0} + (R-h)\,\vec{y_0}$ avec $d = \sqrt{h(2R-h)}$. Le TMS en I selon z0 :

$$\mathcal{M}_I(\vec{F})\cdot\vec{z_0} = -(R-h)\,F$$

$$\mathcal{M}_I(\vec{P})\cdot\vec{z_0} = d\,Mg$$

$$\boxed{F_S = \frac{Mg\sqrt{h(2R-h)}}{R-h}}$$

### Q3
> [!INDICATION]
> Faire tendre h vers 0 puis vers R dans l'expression de FS.

> [!INDICATION]
> Le ratio de franchissement est h_max/D avec D = 2R : quelle est la plus grande marche franchissable par un robot classique ?

#### Solution
Pour h = 0 : $F_S = 0$. Pour h = R : $F_S \to +\infty$. La plus grande marche franchissable est donc h = R = D/2 (au-delà, la force diverge) :

$$\boxed{\text{ratio}_{classique} = 0{,}5}$$

### Q4
> [!INDICATION]
> En dynamique, écrire la résultante dynamique (projection sur x0) et le théorème du moment dynamique en G ; éliminer X et Y entre les deux.

> [!INDICATION]
> Au moment du contact avec l'obstacle, pas de glissement en I : I est le centre instantané de rotation, ce qui relie ẍ et Ω̇.

#### Solution
Avec $\vec{a}_{G/0} \approx \ddot{x}\,\vec{x_0}$ et $\vec{\Omega} = \Omega\,\vec{z_0}$ : RTD sur x0 et TMD en G :

$$M\ddot{x} = F + X$$

$$J\dot{\Omega} = d\,Y + (R-h)\,X$$

avec $Y = Mg$ et $X = M\ddot{x} - F$, d'où :

$$\boxed{F_D = F_S + \Delta F}$$

$$\boxed{\Delta F = M\ddot{x}(t_i) - \frac{J\,\dot{\Omega}(t_i)}{R-h}}$$

Sans glissement en I (CIR) : $\dot{x} = -(R-h)\Omega$ donc $\ddot{x}(t_i) = -(R-h)\dot{\Omega}(t_i)$, et :

$$\boxed{\Delta F = \ddot{x}(t_i)\left(M + \frac{J}{(R-h)^2}\right)}$$

> [!PIEGE]
> Ne pas oublier le terme d'inertie J dans le moment dynamique ; ne pas confondre Ω(ti) et sa dérivée Ω̇(ti) — c'est la dérivée qui intervient dans le TMD.

### Q5
> [!INDICATION]
> Quel est le signe de Ω(ti) quand la roue avance en roulant sans glisser (Ω = −ẋ/R) ? Pour basculer, la rotation autour de I doit-elle accélérer ou ralentir ?

> [!INDICATION]
> Relier le signe de ẍ(ti) à celui de Ω̇(ti) par la condition de roulement sans glissement en I, puis conclure sur le signe de ΔF.

#### Solution
À l'entrée en contact avec l'obstacle, la roue roule vers l'avant : $\Omega(t_i) < 0$. Pour basculer autour de I, la rotation accélère dans le même sens : $\dot{\Omega}(t_i) < 0$, donc $\ddot{x}(t_i) = -(R-h)\dot{\Omega}(t_i) > 0$, d'où $\Delta F > 0$ :

$$\boxed{F_D > F_S}$$

**Il faut davantage de force en dynamique qu'en statique pour effectuer le basculement.**

### Q6
> [!INDICATION]
> Lire sur le relevé expérimental (figure 5) les valeurs initiale et extrême de θ ; la figure 4 donne θmax.

#### Solution
θ varie approximativement de 0° (situation initiale) à +75° (accostage), puis redescend :

$$\boxed{\theta \in [0°\,;\,75°] \ \text{environ}}$$

C'est **compatible avec le cahier des charges** (exigence 1.2.3 : θmax = 75° ; annexe 1 en image non OCRisée — limite signalée).

### Q7
> [!INDICATION]
> Le texte de présentation décrit le franchissement d'un trottoir en deux temps (inclinaison vers le haut pour accoster, puis vers le bas) : compléter par la position initiale et la position finale.

#### Solution
Ordre des étapes pour une marche de 22 cm :

1. **Étape 1** : approche en position repos (θ ≈ 0, e = 0) ;
2. **Étape 2** : accostage — inclinaison vers le haut (θ > 0, jusqu'à θmax ≈ 75°) pour poser la partie avant sur le bord de la marche ;
3. **Étape 3** : franchissement — inclinaison vers le bas (θ < 0) avec élongation e(θ) pendant que le châssis monte ;
4. **Étape 4** : arrivée — retour en position repos (θ ≈ 0, e = 0) après la marche.

(Schémas du DR en images non OCRisées — limite signalée.)

### Q8
> [!INDICATION]
> Sur la figure 4, la hauteur maximale franchissable est la cote verticale de l'extrémité de la partie avant : R + L sinθ.

> [!INDICATION]
> Le ratio se rapporte au diamètre de la poulie D = 2R ; utiliser R = 63,5 mm, Lmax = 280 mm, θmax = 75° et comparer à l'exigence (tableau 1 : ratio 2,5).

#### Solution
$$H_{max} = R + L\sin\theta$$

$$\boxed{\text{ratio} = \frac{R + L\sin\theta}{2R}}$$

Avec R = 63,5 mm, Lmax = 280 mm, θmax = 75° :

$$H_{max} = 63{,}5 + 280\sin 75° \approx 334\ \text{mm}$$

$$\boxed{\text{ratio}_{max} = \frac{334}{127} \approx 2{,}6}$$

2,6 ≥ 2,5 : **l'exigence 1.2.1 est validée**. Conclusion : le B2P2 satisfait l'exigence 1.2.1, avec un ratio très supérieur au 0,5 d'un robot classique.

**I.2 — Condition géométrique de fonctionnement (Q9–Q15).** **Rappel de cours** : la longueur d'une chenille sur poulies vaut la somme des brins rectilignes tangents plus la somme des arcs (rayon D/2 × angle de contact) ; pour une boucle simple, la somme des angles de contact vaut 2π.

### Q9
> [!INDICATION]
> Quels paramètres sont imposés par la construction (châssis rigide, chenille inextensible) et lesquels dépendent de la configuration θ ?

#### Solution
- **Constants** : L1, L2, D, Lc ;
- **Variables** : θ, α, e(θ), L(θ).

### Q10
> [!INDICATION]
> À θ = α = 0, tout est aligné : compter deux brins rectilignes (haut et bas) et les demi-circonférences des poulies d'extrémité A et C.

#### Solution
$$\boxed{L_c = 2(L_1 + L_2) + \pi D}$$

### Q11
> [!INDICATION]
> Dans le cas général, la chenille suit A→C en haut (longueur L(θ)), puis C→B et B→A en bas ; les arcs aux trois poulies A, B, C totalisent 2π.

#### Solution
$$\boxed{L_c = L(\theta) + L_1 + L_2 + e(\theta) + \pi D}$$

### Q12
> [!INDICATION]
> Écrire l'égalité des deux expressions de Lc (Q10 et Q11) et simplifier.

#### Solution
$$L(\theta) + L_1 + L_2 + e(\theta) + \pi D = 2(L_1+L_2) + \pi D$$

$$\boxed{L(\theta) + e(\theta) = L_1 + L_2}$$

### Q13
> [!INDICATION]
> Écrire la fermeture de la chaîne A → B → C → A sous forme vectorielle, puis projeter sur x0 et y0 en exprimant x1 et x2 avec les angles α et θ.

#### Solution
$$\boxed{\overrightarrow{AB} + \overrightarrow{BC} = \overrightarrow{AC}}$$

soit $L_1\vec{x_0} + (L_2 + e(\theta))\,\vec{x_2} = L(\theta)\,\vec{x_1}$, d'où :

$$L\cos\alpha = L_1 + (L_2+e)\cos\theta$$

$$L\sin\alpha = (L_2+e)\sin\theta$$

### Q14
> [!INDICATION]
> Éliminer α entre les deux projections (élever au carré et sommer).

#### Solution
$$\boxed{L^2(\theta) = L_1^2 + (L_2+e(\theta))^2 + 2L_1(L_2+e(\theta))\cos\theta}$$

### Q15
> [!INDICATION]
> Remplacer L(θ) par L1 + L2 − e(θ) (Q12) dans la relation de Q14 et développer.

> [!INDICATION]
> Regrouper les termes en e(θ) au numérateur et au dénominateur pour faire apparaître F, G, H.

#### Solution
$$\boxed{e(\theta) = \frac{F\,[1-\cos\theta]}{G + H\cos\theta}}$$

avec :

$$F = L_1 L_2$$

$$G = L_1 + 2L_2$$

$$H = L_1$$

> [!METHODE]
> Condition de tension de chenille : écrire la longueur de la chenille dans la configuration aplatie et dans la configuration générale, égaler, puis croiser avec la fermeture géométrique du triangle — c'est la démarche classique des robots à chenilles articulés.

## Partie II — Vérification des performances des systèmes de commande (inclinaison et élongation)

Cette partie modélise le moteur CC de l'axe d'inclinaison (Q16–Q20), construit le schéma bloc de l'asservissement (Q21–Q22), analyse les performances non corrigées (Q23–Q24), traite la perturbation (Q25–Q26), synthétise le correcteur PI (Q27) et la protection du moteur (Q28). **Rappel de cours** : moteur CC à aimants permanents, équations U = RI + L di/dt + e, Cm = kc i, e = ke ω, Cm − Cre = J dω/dt ; transformée de Laplace à CI nulles ; FTBO/FTBF, retour unitaire ; diagramme de Bode (pentes en dB/déc, marges de gain et de phase) ; théorème de la valeur finale ; correcteur PI C(p) = K(1+τi p)/(τi p).

### Q16
> [!INDICATION]
> L'inertie d'une masse m située à la distance d d'un axe, ramenée sur un autre axe tournant 43 fois plus vite, est multipliée par (dθ/dθm)² = 1/43².

#### Solution
$$\boxed{J_{eq} = J + \frac{m d^2}{43^2}}$$

$$J_{eq} = 42\cdot10^{-7} + \frac{2\times(0{,}15)^2}{1849} \approx 2{,}85\cdot10^{-5}\ \text{kg}\cdot\text{m}^2$$

**Comparaison** : Jeq ≈ 6,8 J — la charge domine ; J ≈ 15 % de Jeq. On retiendra Jeq ≈ 2,9·10⁻⁵ kg·m².

> [!PIEGE]
> « Ramenée sur l'axe moteur » signifie divisée par 43², pas seulement ajoutée à J : oublier le rapport de réduction est l'erreur classique.

### Q17
> [!INDICATION]
> Passer les équations (1)–(4) en Laplace avec CI nulles (d/dt → p) et compléter les blocs : 1/(R+Lp), kc, ke, 1/(Jeq p).

#### Solution
$$U(p) = (R + Lp)\,I(p) + E(p)$$

$$C_m(p) = k_c\,I(p)$$

$$E(p) = k_e\,\Omega_m(p)$$

$$C_m(p) - C_{re}(p) = J_{eq}\,p\,\Omega_m(p)$$

Blocs : comparateur (U − E) → **1/(R+Lp)** → I → **kc** → Cm ; comparateur (Cm − Cre) → **1/(Jeq p)** → Ωm ; retour **ke**.

### Q18
> [!INDICATION]
> Annuler Cre, éliminer I entre les équations de Laplace, et mettre en évidence Km = 1/ke, τem = Jeq R/(kc ke), τe = L/R.

#### Solution
$$H_m(p) = \frac{k_c}{k_c k_e + J_{eq}\,p\,(R+Lp)}$$

$$\boxed{H_m(p) = \frac{K_m}{1 + \tau_{em}\,p + \tau_{em}\tau_e\,p^2}}$$

avec :

$$K_m = \frac{1}{k_e} \approx 52{,}4\ \frac{\text{rad/s}}{\text{V}}$$

$$\tau_{em} = \frac{J_{eq}\,R}{k_c k_e} \approx 0{,}032\ \text{s}$$

$$\tau_e = \frac{L}{R} \approx 1{,}7\cdot10^{-4}\ \text{s}$$

### Q19
> [!INDICATION]
> Sur la réponse à un échelon de 10 V : la valeur finale donne le gain statique, la forme apériodique (un pôle dominant) donne τ.

> [!INDICATION]
> Comparer τem et τe : lequel est négligeable ? Quelle forme canonique reste-t-il ?

#### Solution
Valeur finale : $\Omega_m(\infty) = K_m \times 10$ V, soit $K_m \approx 52{,}4$ (rad/s)/V. Second ordre avec $\omega_0 = 1/\sqrt{\tau_{em}\tau_e} \approx 427$ rad/s et $z \approx 6{,}9$ (apériodique, deux pôles réels τ1 ≈ τem, τ2 ≈ τe) :

$$\boxed{H_m(p) \approx \frac{K_m}{1+\tau p}}$$

avec τ ≈ τem ≈ 0,032 s. (Réponse indicielle sur le DR, image non OCRisée : méthode donnée — limite signalée.)

### Q20
> [!INDICATION]
> Confronter gain et constante de temps obtenus par le modèle (Q18) et par l'identification (Q19) ; d'où viennent les écarts ?

#### Solution
Même gain $K_m \approx 52{,}4$ et même constante dominante $\tau \approx 0{,}032$ s. Écarts : termes négligés (Cre, saturation, non-linéarités) et second pôle τe invisible sur la réponse indicielle. Le modèle du 1er ordre est validé.

### Q21
> [!INDICATION]
> Suivre le signal sur la figure 8 : ε → C(p) → G → Hm → 1/p (intégration Ωm → θm) → Kr → θ ; retour Kcap sur θm. Ka s'obtient en écrivant la comparaison en unités de θ (θm = 43θ).

#### Solution
$$H_1(p) = \frac{K_{cor}\,G\,K_m}{p\,(1+\tau p)(1+0{,}05p)}$$

$$H_2(p) = K_r$$

$$K_r = \frac{1}{43}$$

$$\boxed{K_a = \frac{1}{K_{cap}}}$$

### Q22
> [!INDICATION]
> Schéma à retour unitaire (figure 9) : H(p) = Ka·Kcap·H1·H2 ; remplacer Ka et H1, H2.

#### Solution
$$\boxed{H(p) = \frac{K_{cor}\,G\,K_m\,K_r}{(1+\tau p)\,p\,(1+0{,}05p)}}$$

(Ka = 1/Kcap ; avec Kcor = 1, K = G·Km·Kr = 25 d'après l'énoncé.)

### Q23
> [!INDICATION]
> H(p) = 25/[(1+τp)p(1+0,05p)] : repérer l'intégrateur (pente −20 dB/déc, phase −90° à l'origine), les deux pulsations de cassure 1/τ ≈ 31 rad/s et 1/0,05 = 20 rad/s, puis les pentes successives.

> [!INDICATION]
> Marge de phase : couper à 0 dB (ω_B0) et lire la phase ; marge de gain : trouver ω où la phase vaut −180° et lire le gain.

#### Solution
Gain asymptotique : 28 dB à ω = 1 rad/s, pente −20 dB/déc jusqu'à 20 rad/s, −40 dB/déc jusqu'à ≈ 31 rad/s, −60 dB/déc ensuite. Phase : −90°, −180°, −270°. On trouve $\omega_{B0} \approx 17$ rad/s avec **MP ≈ 21°**, et phase −180° à ω ≈ 25 rad/s avec un gain ≈ −6,5 dB, soit **MG ≈ 6,5 dB**.

> [!PIEGE]
> Ne pas oublier l'intégrateur : la pente initiale est −20 dB/déc et la phase initiale −90°, pas 0°.

### Q24
> [!INDICATION]
> Erreur statique : appliquer le théorème de la valeur finale à l'échelon de consigne (présence d'un intégrateur). Dépassement et tr5% : lecture sur la figure 10 (bande ±5 %, premier maximum).

#### Solution
Erreur statique **nulle** (intégrateur 1/p). Marges (Q23) : MP ≈ 21° < 80° et MG ≈ 6,5 dB < 20 dB → stabilité non conforme. Dépassement et tr5% : lecture sur la figure 10 (image non OCRisée — méthode donnée, limite signalée).

### Q25
> [!INDICATION]
> Hors frottements, quel effort extérieur crée un couple autour de l'axe d'inclinaison ? Où se soustrait-il dans les équations du moteur ?

#### Solution
Le **couple de pesanteur de la partie orientable** (bras de levier du poids autour de l'axe d'inclinaison). Il se soustrait à Cm dans l'équation (4), c'est-à-dire **en amont du bloc 1/(Jeq p)** sur le schéma de la figure 8.

### Q26
> [!INDICATION]
> Théorème de la valeur finale appliqué à la fonction de transfert entre Cre et θ : la perturbation entre avant l'intégrateur de position, l'erreur statique est finie et proportionnelle à Cre0. La chiffrer, comparer à 1°.

> [!INDICATION]
> Quel correcteur ajoute un intégrateur en amont du point d'injection de la perturbation ?

#### Solution
$$\Delta\theta_\infty = \frac{K_r\,R}{k_c k_e\,K}\,C_{re0}$$

$$\frac{K_r R}{k_c k_e K} \approx 1{,}05\ \text{rad/(N·m)} \approx 60°\text{/(N·m)}$$

Avec $C_{re0} = mgd/43 \approx 0{,}068$ N·m : $\Delta\theta_\infty \approx 4{,}1° > 1°$ → **exigence non validée**. **Correcteur PI** $C(p) = K_{cor}(1+\tau_i p)/(\tau_i p)$ : l'intégrateur ajouté annule l'erreur statique de perturbation échelon.

> [!METHODE]
> Pour une perturbation, appliquer la valeur finale sur la FT perturbation → sortie, en repérant combien d'intégrateurs sont situés en aval du point d'injection.

### Q27
> [!INDICATION]
> Sur la figure 11b (Ki = 0,1, τi = 100 s), lire la marge de phase ; sur la figure 11a, chercher le couple (Ki, τi) donnant dépassement ≈ 2 % et tr5% ≈ 1 s.

#### Solution
**(Ki, τi) = (0,1 ; 100 s)** : MP ≈ 80°, MG ≥ 20 dB, dépassement ≈ 2 %, tr5% ≈ 1 s. Avec $C(p) = K_i(1+\tau_i p)/(\tau_i p)$ :

$$H_c(p) = \frac{25\,K_i\,(1+\tau_i p)}{\tau_i\,p^2\,(1+\tau p)(1+0{,}05p)}$$

classe 2 : erreur statique nulle (consigne et perturbation), performances conformes au tableau 2 → **CDD validé**. (Figures 11a/11b en images non OCRisées — limite signalée.)

### Q28
> [!INDICATION]
> Comparer les figures 12a (sans protection) et 12b (avec protection) pour les deux échelons (5° et 50°) : dans quel cas U dépasse 20 V ?

> [!INDICATION]
> Quel composant limite une tension en sortie d'un variateur ? Quel est l'effet d'une limitation de tension sur la pente de la réponse à un grand échelon ?

#### Solution
Umax = 20 V est dépassée pour l'**échelon de 50° sans protection** (figure 12a). **Composant** : limiteur de tension en sortie de variateur, par ex. **montage écrêteur à diode Zener** réglé sur 20 V. **Influence** : à 50°, la tension écrêtée ralentit la montée (pente limitée) → temps de réponse augmenté, moteur protégé.

## Partie III — Contrôle de la stabilité du robot B2P2 (Python)

Cette partie étalonne l'accéléromètre ADXL335 (Q29–Q30), lit et filtre les données en Python (Q31–Q37), détermine les angles de tangage et de roulis (Q38–Q43). **Rappel de cours** : un accéléromètre mesure l'accélération spécifique f = a − g ; au repos, f = −g = +g Z0 (réaction à la pesanteur). Pleine échelle 5 V ↔ 1024 incréments. Filtre passe-bas du 1er ordre : H(p) = 1/(1+τp), fc = 1/(2πτ), discrétisation d'Euler explicite. En Python : rstrip, replace, split, append, pop, list comprehensions ; la fonction atan ne renvoie que la valeur principale dans ]−π/2, π/2[.

### Q29
> [!INDICATION]
> Au repos, que vaut la projection de la pesanteur sur un axe horizontal ? L'offset est la sortie pour 0 g : quelles mesures correspondent à 0 g (figure 13) ?

> [!INDICATION]
> Convertir les incréments en volts avec 5/1024 V par incrément et comparer à la documentation (offset ≈ Vcc/2).

#### Solution
Ax mesure la projection selon x de l'accélération spécifique ; au repos avec x vertical, Ax = offset + 1g. L'offset (0 g) est donné par les axes horizontaux : **Ay = Az = 336 inc**.

$$U_{offset} = 336\times\frac{5}{1024} \approx 1{,}64\ \text{V}$$

Accord avec la documentation (offset ≈ Vcc/2 ≈ 1,65 V pour Vcc ≈ 3,3 V ; doc sur le DR en image — limite signalée).

### Q30
> [!INDICATION]
> Le gain est la sensibilité en V/g : 1 g correspond à la différence entre l'axe vertical et l'offset, soit Ax − Ay en incréments.

#### Solution
1 g = Ax − Ay = 409 − 336 = 73 inc :

$$G_{capteur} = 73\times\frac{5}{1024} \approx 356\ \text{mV/g}$$

En accord avec la documentation (≈ 300 mV/g typ, ≈ 330 mV/g à 3,3 V ; écart < 10 %) — limite : doc sur le DR en image.

### Q31
> [!INDICATION]
> Annexe 2 rappelle le rôle de rstrip, replace, split, append et pop : associer chaque ligne à sa fonction.

#### Solution
- ligne 23 `rstrip("\n")` : supprime le retour à la ligne en fin de chaîne ;
- ligne 24 `replace(",",".")` : remplace la virgule décimale par un point ;
- ligne 25 `split("\t")` : découpe la ligne selon la tabulation en liste de chaînes ;
- ligne 26 `append(resul)` : ajoute cette liste à `resu` ;
- ligne 28 `pop(0)` : retire et récupère la première ligne (en-tête) de `resu`.

### Q32
> [!INDICATION]
> Quel est le type de resu (listes de chaînes) et de resufloat (listes de flottants) ? Quelle est leur dimension (121 lignes − 1 légende, 4 colonnes) ? Comment extraire la première colonne de resufloat ?

#### Solution
`resu` : **liste de listes de str**, premier élément = liste des 4 champs de la première ligne de données, dimension 120 × 4. `resufloat` : **liste de listes de float**, 120 × 4. Temps (1re colonne) :

```python
temps = [L[0] for L in resufloat]
```

### Q33
> [!INDICATION]
> Un filtre passe-bas du premier ordre de fréquence de coupure fc a pour équation τ dS/dt + S = E avec τ = 1/(2πfc).

#### Solution
$$\boxed{\tau\,\frac{dA_f}{dt} + A_f = A}$$

### Q34
> [!INDICATION]
> Euler explicite : remplacer la dérivée par (Af(ti+1) − Af(ti))/(ti+1 − ti) dans l'équation différentielle et isoler Af(ti+1).

#### Solution
$$\frac{A_{i f+1} - A_{i f}}{t_{i+1}-t_i} = \frac{A_i - A_{i f}}{\tau}$$

$$\boxed{A_{i f+1} = A_{i f} + \frac{t_{i+1}-t_i}{\tau}\,(A_i - A_{i f})}$$

On propose **A0f = A0** (première mesure non filtrée).

### Q35
> [!INDICATION]
> Écrire une fonction qui initialise Af = [A[0]], puis boucle sur les indices en appliquant la formule de Q34 avec dt = temps[i+1] − temps[i].

#### Solution
```python
from math import pi

def Filtrage(A, temps, f):
    tau = 1/(2*pi*f)
    Af = [A[0]]
    for i in range(len(A)-1):
        dt = temps[i+1] - temps[i]
        Af.append(Af[i] + (dt/tau)*(A[i] - Af[i]))
    return Af
```

### Q36
> [!INDICATION]
> Sur la figure 16, comparer Af à A quand f augmente : que devient le lissage ? Et quand f diminue : que devient le signal utile ?

#### Solution
fc élevée → peu de lissage (Af proche de A bruité) ; fc faible → lissage fort mais signal utile déformé (atténuation, retard). Compromis : éliminer le bruit sans dénaturer la mesure.

### Q37
> [!INDICATION]
> La figure 17 est l'une des courbes de la figure 16 : l'encadrer par les deux fréquences de coupure consécutives de la figure 16 qui l'entourent.

#### Solution
La fréquence retenue est la plus grande telle que le bruit soit encore nettement atténué sans déformation visible de Af. (Lecture directe sur les figures 16/17, images non OCRisées — limite signalée dans la revue ; aucune valeur chiffrée n'est inventée.)

### Q38
> [!INDICATION]
> β = (Y0,Y1)∧(Z0,Z1) : rotation autour de X0, donc figure dans le plan (Y0,Z0). φ = (X1,X2)∧(Z1,Z2) : rotation autour de Y1, donc figure dans le plan (X1,Z1).

#### Solution
- **Tangage β** : plan (Y0, Z0), vue selon x ;
- **Roulis φ** : plan (X1, Z1), vue selon y.

### Q39
> [!INDICATION]
> Au repos le capteur mesure A = +g Z0 ; exprimer Z0 dans la base 2 (deux rotations successives β puis φ) pour obtenir Ax2, Ay2, Az2.

> [!INDICATION]
> Inverser : sinβ = Ay2/g avec g = norme de A ; tanφ = Ax2/Az2. Vérifier le cas φ = 0 (tanβ = Ay2/Az2).

#### Solution
$$A_{x2} = g\cos\beta\sin\varphi$$

$$A_{y2} = g\sin\beta$$

$$A_{z2} = g\cos\beta\cos\varphi$$

Pour β, φ ∈ [0, π/2], avec $A = \sqrt{A_{x2}^2+A_{y2}^2+A_{z2}^2} = g$ :

$$\boxed{\beta = \arcsin\frac{A_{y2}}{A}}$$

$$\beta = \arctan\frac{A_{y2}}{\sqrt{A_{x2}^2+A_{z2}^2}}$$

$$\boxed{\varphi = \arctan\frac{A_{x2}}{A_{z2}}}$$

### Q40
> [!INDICATION]
> M tourne autour de O à vitesse constante : β̈ = 0, l'accélération est purement centripète, de norme r β̇². Quelle est la vitesse de rotation pendant la phase 1 (durée 2,5 s, retournement de π) ?

> [!INDICATION]
> Comparer cette norme à 5 % de g (hypothèse de III.4).

#### Solution
$$\vec{a}_{M\in capteur/0} = -r\,\dot{\beta}^2\,\vec{u_r}$$

$$\lVert\vec{a}_M\rVert = r\,\dot{\beta}^2$$

Phase 1 : β̇ = π/2,5 ≈ 1,26 rad/s, donc :

$$\lVert\vec{a}_M\rVert = 0{,}02\times(1{,}26)^2 \approx 0{,}032\ \text{m/s}^2$$

$$\frac{\lVert\vec{a}_M\rVert}{g} \approx 0{,}3\,\% < 5\,\%$$

**Conclusion** : hypothèse validée pendant le test → mesure d'inclinaison valide. (Angle du tableau 4 partiellement extrait ; même avec Δβ = 2π, on resterait < 5 %.)

### Q41
> [!INDICATION]
> Construire la liste des booléens « hors critère » (|A − g| > 0,05 g), en déduire le nombre, le pourcentage, et la plus longue séquence consécutive de True (compteur remis à zéro sur False).

#### Solution
```python
def ControleA(A):
    g = 9.81
    hors = [abs(a - g) > 0.05*g for a in A]   # critère : A dans [0.95g ; 1.05g]
    nb = sum(hors)
    pct = 100.0*nb/len(A)
    seq = 0
    seq_max = 0
    for h in hors:
        if h:
            seq += 1
            seq_max = max(seq_max, seq)
        else:
            seq = 0
    return nb, pct, seq_max
```

### Q42
> [!INDICATION]
> Pendant le retournement, β balaie 0° → 180° → 0° : quelle allure (courbe en plateau) ? La courbe fournie reste-t-elle dans ]−90°, 90°[ ?

> [!INDICATION]
> La discontinuité vient de la définition de Arctan (valeur principale) : que se passe-t-il quand β passe par 90° (signe de Az) ?

#### Solution
Allure réelle : β croît de 0° à 180° (phase 1), plateau à 180° (phase 2), redescend à 0° (phase 3). La courbe fournie (Arctan) saute de +90° à −90° quand β passe par 90°. **Cause** : Arctan ne renvoie que la valeur principale dans ]−π/2, π/2[ ; au passage par 90° (Az change de signe), l'angle affiché saute de 180°.

### Q43
> [!INDICATION]
> Appliquer la fonction f(x,y) de la figure 19 avec x = accz et y = accy (tanβ = Ay2/Az2) : écrire les 5 cas (x>0 ; x<0 et y≥0 ; x<0 et y<0 ; x=0 et y>0 ; x=0 et y<0), convertir en degrés.

#### Solution
```python
from math import atan, pi

def Tangagecorrige(beta, accz, accy):
    betacor = []
    for i in range(len(beta)):
        x = accz[i]
        y = accy[i]
        if x > 0:
            b = atan(y/x)
        elif x < 0 and y >= 0:
            b = pi + atan(y/x)
        elif x < 0 and y < 0:
            b = -pi + atan(y/x)
        elif x == 0 and y > 0:
            b = pi/2
        else:               # cas x == 0 et y < 0
            b = -pi/2
        betacor.append(180*b/pi)   # conversion en degrés
    return betacor
```

(Cas x = 0 et y = 0 exclu, comme précisé.)

> [!METHODE]
> Dès qu'un angle est calculé par atan(y/x), penser à la correction « atan2 » (ajout de π selon le quadrant) pour obtenir un angle continu sur [−180°, 180°].

## Partie IV — Édition d'un rapport d'étude (SQL)

Cette partie interroge la base Site/Zone/Mesure par SQL (Q44–Q47) et conclut par une synthèse globale (Q48). **Rappel de cours** : clé primaire (encadrée) = identifiant unique d'une ligne ; clé étrangère (soulignée) = référence vers une clé primaire d'une autre table ; requêtes SELECT ... FROM ... JOIN ... ON ... WHERE ..., agrégat SUM.

### Q44
> [!INDICATION]
> En modélisation relationnelle, quel rôle jouent les attributs encadrés et les attributs soulignés ?

#### Solution
**Encadrés** = **clés primaires** (refsite, refzone, refmesure, refcapteur) ; **soulignés** = **clés étrangères** (refsite dans Zone, refzone et refcapteur dans Mesure).

### Q45
> [!INDICATION]
> Sélectionner l'attribut dates de la table Site pour la ligne dont nom vaut 'SITE1'.

#### Solution
```sql
SELECT dates
FROM Site
WHERE nom = 'SITE1';
```

### Q46
> [!INDICATION]
> Durée totale passée sur les zones du site "SITE1" : sommer Zone.duree en joignant Zone à Site sur refsite et en filtrant sur le nom.

#### Solution
```sql
SELECT SUM(Zone.duree)
FROM Zone
JOIN Site ON Zone.refsite = Site.refsite
WHERE Site.nom = 'SITE1';
```

### Q47
> [!INDICATION]
> Remonter de Mesure (refmesure = 1, refzone = 2) à la Zone puis au Site "SITE1" par deux JOIN, et projeter temps, grandeur1, grandeur3.

#### Solution
```sql
SELECT M.temps, M.grandeur1, M.grandeur3
FROM Mesure M
JOIN Zone Z ON M.refzone = Z.refzone
JOIN Site S ON Z.refsite = S.refsite
WHERE M.refmesure = 1
  AND M.refzone = 2
  AND S.nom = 'SITE1';
```

### Q48
> [!INDICATION]
> Reprendre l'objectif global et la démarche annoncés en début de sujet, partie par partie, avec les résultats chiffrés obtenus, puis conclure sur les exigences traitées.

#### Solution
**Synthèse globale.** L'étude visait à valider partiellement le franchissement autonome d'un obstacle par le robot B2P2. La Partie I a caractérisé la capacité de franchissement par le ratio : la modélisation statique puis dynamique d'une roue sur une marche a expliqué le ratio 0,5 des robots classiques et montré que le B2P2 atteint ≈ 2,6 (R = 63,5 mm, Lmax = 280 mm, θmax = 75°), validant l'exigence 1.2.1 (≥ 2,5) ; la condition géométrique de compatibilité élongation/inclinaison a été établie (L(θ) + e(θ) = L1 + L2, d'où e(θ) = L1L2(1−cosθ)/(L1+2L2+L1cosθ)), garantissant la tension de la chenille (exigence 1.2.3.2). La Partie II a modélisé l'axe d'inclinaison (Hm = Km/(1+τp), τ ≈ 0,032 s) et synthétisé la commande : non corrigé (MP ≈ 21°, MG ≈ 6,5 dB), le système ne satisfait pas le cahier des charges, mais le correcteur PI (Ki = 0,1, τi = 100 s) y parvient (MP ≈ 80°, MG ≥ 20 dB, dépassement ≈ 2 %, tr5% ≈ 1 s), l'erreur de perturbation étant annulée, avec protection du moteur à 20 V (exigence 1.2.3.1.2). La Partie III a mis en place le traitement des données de l'accéléromètre ADXL335 (offset ≈ 1,64 V, gain ≈ 356 mV/g ; filtrage passe-bas ; calcul de β et φ ; contrôle de validité |A| ≈ g à 5 % près), validant le contrôle de stabilité (exigence 1.2.4). La Partie IV a montré l'édition de rapports par requêtes SQL. **Conclusion** : les exigences abordées (1.2.1, 1.2.3.1.2, 1.2.3.2, 1.2.4) sont satisfaites ; le principe de modification de géométrie en autonomie est validé.

## Bilan

**Méthodes à retenir** :

- **Statique/dynamique du solide** : TMS/TMD au point de contact pour éliminer les actions inconnues (Q1–Q2) ; en dynamique, RTD + TMD en G et condition de roulement sans glissement (CIR) pour relier ẍ et Ω̇ (Q4–Q5) ; le ratio 0,5 des robots classiques vient de hmax = R = D/2 (Q3).
- **Géométrie de la chenille** : longueur de chenille = brins + arcs (somme des angles de contact = 2π) ; égaler les configurations aplatie et générale → L + e = cste (Q10–Q12) ; fermeture du triangle ABC et projections (Q13–Q14) ; élimination d'un angle par somme des carrés (Q15).
- **Asservissement** : moteur CC (Laplace, schéma bloc, Hm = Km/(1+τem p+τemτe p²) ≈ Km/(1+τp)) (Q16–Q20) ; retour unitaire H(p) = K/[(1+τp)p(1+0,05p)] (Q21–Q22) ; Bode : intégrateur → −20 dB/déc et −90° initiaux, marges lues à 0 dB et à −180° (Q23) ; valeur finale pour erreurs statiques (Q24, Q26) ; correcteur PI pour rejeter une perturbation échelon (Q26–Q27) ; limitation de tension par écrêteur (Q28).
- **Python / traitement du signal** : lecture de fichier (rstrip, replace, split, append, pop) (Q31–Q32) ; filtre passe-bas τ dAf/dt + Af = A, Euler explicite (Q33–Q35) ; compromis fréquence de coupure (Q36) ; accéléromètre : offset = sortie à 0 g, gain = (axe vertical − offset)/1g (Q29–Q30) ; angles de tangage/roulis par projection de g dans la base capteur (Q38–Q39) ; validité si |A| ≈ g à 5 % (Q40–Q41) ; correction atan2 pour la continuité de l'angle (Q42–Q43).
- **SQL** : clés primaires/étrangères, SELECT / JOIN / WHERE / SUM (Q44–Q47).

**Pré-requis à revoir** : théorèmes de la mécanique du solide (TMS, TMD, RTD), roulement sans glissement et CIR, Laplace à CI nulles et schémas blocs, diagramme de Bode et marges, formes canoniques, théorème de la valeur finale, équations du moteur CC, filtre passe-bas et Euler explicite, capteurs accélérométriques, bases de données relationnelles et SQL.

**Questions classiques transposables** : Q2–Q3 (franchissement de marche, ratio 0,5), Q12/Q15 (chenille et condition géométrique), Q18 (fonction de transfert du moteur CC), Q23 (Bode d'un système type 1), Q26 (rejet de perturbation et PI), Q34–Q35 (filtre numérique), Q39 (tangage/roulis à l'accéléromètre), Q43 (atan2), Q45–Q47 (SQL avec jointures).

**Limites** : les questions appuyées sur des documents images non OCRisés (figures 4–18, annexe 1, documentation ADXL335, DR) ont été traitées par la méthode et les valeurs déduites du texte ; les lectures graphiques (Q6, Q7, Q19, Q24, Q27, Q28, Q37, Q42) sont données à titre indicatif et la revue détaille ces limites.

**Compléments de cours** :

- **Franchissement d'une marche (Q1–Q5)** : au décollement du sol, le point de contact avec le coin de la marche I devient le centre instantané de rotation (roulement sans glissement) ; le TMS en I ne fait intervenir que F et P. En dynamique, le TMD fait apparaître l'inertie J et l'accélération de G ; la condition de CIR relie ẍ et Ω̇ par $\ddot{x} = -(R-h)\dot{\Omega}$. Le ratio de franchissement d'un robot non déformable est limité à 0,5 car hmax = D/2.
- **Chenille articulée (Q9–Q15)** : la longueur d'une chenille sur poulies de diamètre D vaut brins tangents + (D/2)×(somme des angles de contact), la somme des angles de contact d'une boucle simple valant 2π. La compatibilité géométrique s'obtient en égalant la longueur de la chenille dans deux configurations, croisée avec la fermeture du triangle des axes d'essieux.
- **Moteur à courant continu et asservissement (Q16–Q28)** : à CI nulles, U = (R+Lp)I + E, Cm = kc I, E = ke Ωm, Cm − Cre = Jeq p Ωm ; la fcem et le couple s'éliminent pour donner Hm du second ordre, réduite au premier ordre quand τe ≪ τem. Marge de phase = 180° + phase(ω_B0) ; marge de gain = −gain(ω à phase −180°). Un PI (présence d'un second intégrateur en amont de la perturbation) annule l'erreur statique de perturbation échelon.
- **Accéléromètre et filtrage (Q29–Q43)** : au repos, l'accéléromètre mesure la réaction à la pesanteur (f = −g) ; l'offset se lit sur un axe horizontal (0 g) et le gain sur la différence axe vertical − offset pour 1 g. Le filtre passe-bas du 1er ordre se discrétise par Euler explicite : $S_{i+1} = S_i + \frac{\Delta t}{\tau}(E_i - S_i)$. Les angles de tangage/roulis s'obtiennent en projetant g dans la base du capteur ; la correction atan2 (fonction f(x,y)) rétablit la continuité de l'angle au-delà de ±90°.
- **SQL (Q44–Q47)** : JOIN ... ON pour chaîner les clés étrangères vers les clés primaires, WHERE pour filtrer, SUM pour agréger, SELECT pour projeter les attributs demandés.
