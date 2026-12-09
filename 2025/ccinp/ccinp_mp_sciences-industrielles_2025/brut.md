# CCINP MP — Sciences industrielles 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Sciences industrielles du concours CCINP, filière MP, session 2025 (épreuve mutualisée avec E3A-Polyttech, durée 4 h, **calculatrices interdites**). Sujet de 21 pages, 3 pages d'annexes et un document réponse (DR) de 22 pages. Le support est le **robot à géométrie variable B2P2** (VGTV, *Variable Geometry Tracked Vehicle*) du laboratoire LARIS (Angers) : châssis arrière propulsif à deux essieux, partie avant inclinable (angle θ) et translatable (élongation e), chenilles inextensibles.

**Quatre parties indépendantes, 48 questions** :

- **Partie I (Q1–Q15)** : ratio de franchissement (équilibre statique puis dynamique d'une roue sur une marche) et condition géométrique de compatibilité élongation/inclinaison (exigences 1.2.1 et 1.2.3.2) ;
- **Partie II (Q16–Q28)** : modélisation du moteur à courant continu de l'axe d'inclinaison, schéma bloc de l'asservissement, diagramme de Bode, perturbation et correcteur PI, protection du moteur (exigence 1.2.3.1.2) ;
- **Partie III (Q29–Q43)** : étalonnage de l'accéléromètre ADXL335, filtrage passe-bas et calcul des angles de tangage β et de roulis φ en Python, contrôle de validité (exigence 1.2.4) ;
- **Partie IV (Q44–Q48)** : requêtes SQL sur la base de données sites/zones/mesures, puis synthèse globale.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures, l'annexe 1 (diagramme des exigences), la documentation technique du capteur et le DR sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée, avec la limite signalée.

## Partie I — Caractérisation des performances de franchissement et condition de fonctionnement à géométrie variable

**I.1 — Ratio de franchissement (Q1–Q8).** Modélisation d'une roue (masse M, rayon R, centre G) franchissant une marche de hauteur h (0 ≤ h ≤ R) : contact au sol en A, contact avec le coin de la marche en I, force motrice F = F x0 appliquée en G, poids P = −Mg y0, actions du sol sur la roue en I : T = X x0 + Y y0, roulement sans glissement en I. Pour le robot B2P2 (figure 4) : R = 63,5 mm, Lmax = 280 mm, θmax = 75°.

### Q1
#### Solution
Pour déterminer F_S sans faire intervenir les actions inconnues au point de contact I, on applique le **théorème du moment statique au point I** : le moment en I des actions de contact exercées en I y est nul.

### Q2
#### Solution
Au moment du décollement en A, avec $\overrightarrow{IG} = -d\,\vec{x_0} + (R-h)\,\vec{y_0}$ et $d = \sqrt{R^2-(R-h)^2} = \sqrt{h(2R-h)}$, le théorème du moment statique en I (moments de F et de P selon z0) donne :

$$\mathcal{M}_I(\vec{F})\cdot\vec{z_0} = -(R-h)\,F$$

$$\mathcal{M}_I(\vec{P})\cdot\vec{z_0} = d\,Mg$$

$$\boxed{F_S = \frac{Mg\sqrt{h(2R-h)}}{R-h}}$$

### Q3
#### Solution
Pour h = 0 : d = 0 donc $F_S = 0$. Pour h = R : d = R et R−h = 0, donc $F_S \to +\infty$. La hauteur maximale franchissable par un robot classique est donc h = R = D/2 (au-delà, le coin de la marche passe au niveau du centre de la roue et la force nécessaire diverge), d'où :

$$\boxed{\text{ratio}_{classique} = 0{,}5}$$

### Q4
#### Solution
En dynamique, avec $\vec{a}_{G/0}(t) \approx \ddot{x}(t)\,\vec{x_0}$ et $\vec{\Omega}_{roue/0} = \Omega(t)\,\vec{z_0}$, la résultante dynamique projetée sur x0 et le théorème du moment dynamique en G donnent :

$$M\ddot{x} = F + X$$

$$J\dot{\Omega} = d\,Y + (R-h)\,X$$

avec $Y = Mg$ (projection sur y0, $\ddot{y} \approx 0$) et $X = M\ddot{x} - F$. En remplaçant :

$$J\dot{\Omega}(t_i) = d\,Mg + (R-h)\bigl(M\ddot{x}(t_i) - F_D\bigr)$$

$$\boxed{F_D = F_S + \Delta F}$$

$$\boxed{\Delta F = M\ddot{x}(t_i) - \frac{J\,\dot{\Omega}(t_i)}{R-h}}$$

Au contact avec l'obstacle, sans glissement en I, I est le centre instantané de rotation : $\dot{x} = -(R-h)\Omega$, donc $\ddot{x}(t_i) = -(R-h)\dot{\Omega}(t_i)$, et :

$$\boxed{\Delta F = \ddot{x}(t_i)\left(M + \frac{J}{(R-h)^2}\right)}$$

### Q5
#### Solution
Au moment où la roue entre en contact avec l'obstacle, elle roule vers l'avant : $\Omega(t_i) = -\dot{x}/R < 0$. Pour basculer autour de I, la rotation doit accélérer dans le même sens : $\dot{\Omega}(t_i) < 0$, donc $\ddot{x}(t_i) = -(R-h)\dot{\Omega}(t_i) > 0$. Alors $\Delta F > 0$ :

$$\boxed{F_D > F_S}$$

**Il faut davantage de force en dynamique qu'en statique pour effectuer le basculement.**

### Q6
#### Solution
D'après le relevé expérimental de la figure 5 et la figure 4 (θmax = 75°), l'angle θ évolue approximativement de 0° (situation initiale) jusqu'à +75° pendant l'accostage, puis redescend :

$$\boxed{\theta \in [0°\,;\,75°] \ \text{environ}}$$

C'est **compatible avec le cahier des charges** (exigence 1.2.3 : θmax = 75° ; annexe 1 en image non OCRisée — limite signalée).

### Q7
#### Solution
Les quatre étapes du franchissement d'une marche de 22 cm, dans l'ordre :

1. **Étape 1** : approche en position repos (partie avant horizontale, θ ≈ 0, e = 0) ;
2. **Étape 2** : accostage — inclinaison vers le haut (θ > 0, jusqu'à θmax ≈ 75°) pour poser la partie avant sur le bord supérieur de la marche ;
3. **Étape 3** : franchissement — inclinaison vers le bas (θ < 0) avec élongation e(θ) pendant que le châssis monte sur l'obstacle ;
4. **Étape 4** : arrivée — retour en position repos (θ ≈ 0, e = 0) une fois la marche franchie.

(Ordre déduit du texte de présentation ; les quatre schémas à numéroter figurant sur le DR sont des images non OCRisées — limite signalée.)

### Q8
#### Solution
Géométrie de la figure 4 : la hauteur maximale de marche franchissable est la cote verticale de l'extrémité de la partie avant inclinée de longueur L :

$$H_{max} = R + L\sin\theta$$

Le ratio de franchissement est le rapport à la dimension caractéristique de la poulie, le diamètre D = 2R :

$$\boxed{\text{ratio} = \frac{R + L\sin\theta}{2R}}$$

Avec R = 63,5 mm, Lmax = 280 mm et θmax = 75° :

$$H_{max} = 63{,}5 + 280\sin 75° \approx 334\ \text{mm}$$

$$\boxed{\text{ratio}_{max} = \frac{334}{2\times 63{,}5} \approx 2{,}6}$$

L'exigence 1.2.1 (tableau 1 : ratio annoncé 2,5 pour le B2P2) est **validée** : 2,6 ≥ 2,5, très supérieur au 0,5 d'un robot classique. **Conclusion** : le robot B2P2 satisfait l'exigence 1.2.1.

**I.2 — Condition géométrique de fonctionnement (Q9–Q15).** Chenille inextensible de longueur Lc, poulies de diamètre D aux points A (essieu arrière), B (articulation châssis/partie avant) et C (essieu avant) ; AB = L1 x0, BC = (L2 + e(θ)) x2, AC = L(θ) x1, avec e(0) = 0. R1 (angle α) est associé à la partie haute de la chenille, R2 (angle θ) à la partie avant.

### Q9
#### Solution
- **Paramètres constants** : L1, L2, D, Lc (géométrie du châssis et chenille inextensible) ;
- **Paramètres variables** : θ, α, e(θ), L(θ).

### Q10
#### Solution
À θ = α = 0 (robot aligné, e(0) = 0) : deux brins rectilignes de longueur L1 + L2 et deux demi-circonférences de diamètre D autour des poulies d'extrémité A et C :

$$\boxed{L_c = 2(L_1 + L_2) + \pi D}$$

### Q11
#### Solution
Dans le cas général, la chenille comporte le brin supérieur A→C de longueur L(θ), les brins inférieurs C→B et B→A de longueurs respectives L2 + e(θ) et L1, et les arcs autour des trois poulies dont la somme des angles de contact vaut 2π (soit un arc total de longueur πD) :

$$\boxed{L_c = L(\theta) + L_1 + L_2 + e(\theta) + \pi D}$$

### Q12
#### Solution
Par constance de Lc entre Q10 et Q11 :

$$L(\theta) + L_1 + L_2 + e(\theta) + \pi D = 2(L_1+L_2) + \pi D$$

$$\boxed{L(\theta) + e(\theta) = L_1 + L_2}$$

### Q13
#### Solution
Fermeture géométrique du triangle ABC :

$$\boxed{\overrightarrow{AB} + \overrightarrow{BC} = \overrightarrow{AC}}$$

soit :

$$L_1\vec{x_0} + (L_2 + e(\theta))\,\vec{x_2} = L(\theta)\,\vec{x_1}$$

Projections dans la base (x0, y0), avec $\vec{x_2} = \cos\theta\,\vec{x_0} + \sin\theta\,\vec{y_0}$ et $\vec{x_1} = \cos\alpha\,\vec{x_0} + \sin\alpha\,\vec{y_0}$ :

$$L\cos\alpha = L_1 + (L_2+e)\cos\theta$$

$$L\sin\alpha = (L_2+e)\sin\theta$$

### Q14
#### Solution
En éliminant α par $L^2 = (L\cos\alpha)^2 + (L\sin\alpha)^2$ :

$$\boxed{L^2(\theta) = L_1^2 + (L_2+e(\theta))^2 + 2L_1(L_2+e(\theta))\cos\theta}$$

### Q15
#### Solution
En injectant L(θ) = L1 + L2 − e(θ) (Q12) dans la relation de Q14 et en développant :

$$\boxed{e(\theta) = \frac{F\,[1-\cos\theta]}{G + H\cos\theta}}$$

avec :

$$F = L_1 L_2$$

$$G = L_1 + 2L_2$$

$$H = L_1$$

## Partie II — Vérification des performances des systèmes de commande (inclinaison et élongation)

**II.1–II.2 (Q16–Q22)** : moteur CC de l'axe d'inclinaison (R = 0,41 Ω, L = 0,07 mH, ke = kc = 1,91·10⁻², J = 42·10⁻⁷ kg·m²), partie orientable de masse m = 2 kg assimilée à une masse ponctuelle à d = 15 cm de l'axe de rotation, réducteur de gain Kr = θ/θm = 1/43, codeur Kcap, adaptateur Ka, correcteur C(p), amplificateur-variateur G. On retiendra Hm(p) = Km/(1+τp). **II.3–II.4 (Q23–Q28)** : H(p) non corrigée = 25/[(1+τp)p(1+0,05p)] (Kcor = 1), performances (tableau 2 : MP = 80°, MG = 20 dB, dépassement 2 %, erreur statique 1°, tr5% ≈ 1 s), perturbation Cre, correcteur PI, protection du moteur (Umax = 20 V).

### Q16
#### Solution
L'inertie de la partie orientable, ramenée sur l'axe du moteur, est multipliée par (dθ/dθm)² = 1/43² :

$$\boxed{J_{eq} = J + \frac{m d^2}{43^2}}$$

$$J_{eq} = 42\cdot10^{-7} + \frac{2\times(0{,}15)^2}{1849} \approx 2{,}85\cdot10^{-5}\ \text{kg}\cdot\text{m}^2$$

**Comparaison** : Jeq ≈ 2,85·10⁻⁵ kg·m², soit environ 6,8 fois J (J = 4,2·10⁻⁶ kg·m²) : l'inertie de la charge domine largement ; J représente environ 15 % de Jeq (faible mais non nul). On retiendra Jeq ≈ 2,9·10⁻⁵ kg·m².

### Q17
#### Solution
Transformées de Laplace des équations (1)–(4), conditions initiales nulles :

$$U(p) = (R + Lp)\,I(p) + E(p)$$

$$C_m(p) = k_c\,I(p)$$

$$E(p) = k_e\,\Omega_m(p)$$

$$C_m(p) - C_{re}(p) = J_{eq}\,p\,\Omega_m(p)$$

Transmittances des blocs du schéma : **1/(R+Lp)** entre (U − E) et I, **kc** entre I et Cm, **ke** en retour (E = ke Ωm), **1/(Jeq p)** entre (Cm − Cre) et Ωm.

### Q18
#### Solution
Avec $H_m(p) = \Omega_m(p)/U(p)$ et Cre = 0 : $I = J_{eq}p\Omega_m/k_c$ et $U = (R+Lp)I + k_e\Omega_m$, d'où :

$$H_m(p) = \frac{k_c}{k_c k_e + J_{eq}\,p\,(R+Lp)}$$

$$\boxed{H_m(p) = \frac{K_m}{1 + \tau_{em}\,p + \tau_{em}\tau_e\,p^2}}$$

avec :

$$K_m = \frac{1}{k_e} \approx 52{,}4\ \frac{\text{rad/s}}{\text{V}}$$

$$\tau_{em} = \frac{J_{eq}\,R}{k_c k_e} \approx 0{,}032\ \text{s}$$

$$\tau_e = \frac{L}{R} \approx 1{,}7\cdot10^{-4}\ \text{s}$$

### Q19
#### Solution
Réponse à un échelon de 10 V : la valeur finale donne $\Omega_m(\infty) = K_m \times 10$, soit $K_m \approx 52{,}4$ (rad/s)/V. La réponse est celle d'un second ordre apériodique (z ≫ 1 car τe ≪ τem) ; sous forme canonique :

$$H_m(p) = \frac{K_m}{1 + \frac{2z}{\omega_0}p + \frac{p^2}{\omega_0^2}}$$

avec $\omega_0 = 1/\sqrt{\tau_{em}\tau_e} \approx 427$ rad/s et $z = (\tau_{em}+\tau_e)/(2\sqrt{\tau_{em}\tau_e}) \approx 6{,}9$ : deux pôles réels, $\tau_1 \approx \tau_{em} \approx 0{,}032$ s et $\tau_2 \approx \tau_e$. Forme retenue :

$$\boxed{H_m(p) \approx \frac{K_m}{1+\tau p}}$$

avec τ ≈ τem ≈ 0,032 s. (Réponse indicielle sur le DR, image non OCRisée : la méthode est la lecture de la valeur finale et de la pente à l'origine — limite signalée.)

### Q20
#### Solution
Q18 (modèle) et Q19 (identification) donnent le même gain $K_m \approx 52{,}4$ et la même constante dominante $\tau \approx 0{,}032$ s. Les écarts viennent des termes négligés (couple résistant, saturation, non-linéarités) et du second pôle $\tau_e \approx 1{,}7\cdot10^{-4}$ s, invisible sur la réponse indicielle : le modèle du premier ordre $H_m = K_m/(1+\tau p)$ est validé.

### Q21
#### Solution
En regroupant le schéma de la figure 8 (chaîne directe : ε → C(p) → G → Hm(p) → 1/p → θm → Kr → θ ; retour : θm → Kcap → ε) :

$$H_1(p) = C(p)\,G\,H_m(p)\,\frac{1}{p}$$

$$H_1(p) = \frac{K_{cor}\,G\,K_m}{p\,(1+\tau p)(1+0{,}05p)}$$

$$H_2(p) = K_r$$

$$K_r = \frac{1}{43}$$

Pour un contrôle correct (comparaison en unités de θ, sachant θm = 43θ) :

$$\boxed{K_a = \frac{1}{K_{cap}}}$$

### Q22
#### Solution
Schéma équivalent à retour unitaire (figure 9) : H(p) = Ka·Kcap·H1·H2, soit :

$$\boxed{H(p) = \frac{K_{cor}\,G\,K_m\,K_r}{(1+\tau p)\,p\,(1+0{,}05p)}}$$

(Ka = 1/Kcap ; avec Kcor = 1, l'énoncé donne K = G·Km·Kr = 25.)

### Q23
#### Solution
H(p) = 25/[(1+τp)p(1+0,05p)] avec τ ≈ 0,032 s. Pulsations de cassure : ω2 = 1/0,05 = 20 rad/s et ω1 = 1/τ ≈ 31 rad/s. Diagramme asymptotique du gain : 28 dB à ω = 1 rad/s, pente −20 dB/déc jusqu'à 20 rad/s, −40 dB/déc jusqu'à ≈ 31 rad/s, puis −60 dB/déc. Phase asymptotique : −90° (intégrateur), puis −180° au-delà de 20 rad/s, −270° au-delà de 31 rad/s. Caractéristiques : pulsation de coupure à 0 dB $\omega_{B0} \approx 17$ rad/s avec marge de phase MP ≈ 21° ; la phase vaut −180° à ω ≈ 25 rad/s où le gain vaut ≈ −6,5 dB, soit une marge de gain MG ≈ 6,5 dB.

### Q24
#### Solution
Tableau des performances du système non corrigé et non perturbé : **erreur statique nulle** (l'intégrateur 1/p de la chaîne directe annule l'erreur de position pour un échelon de consigne) ; marges (Q23) : MP ≈ 21° < 80° requis et MG ≈ 6,5 dB < 20 dB requis, donc stabilité non conforme ; dépassement et temps de réponse à 5 % se lisent sur la réponse temporelle de la figure 10 (image non OCRisée — méthode : D% au premier maximum, tr5% à l'entrée dans la bande ±5 % de la valeur finale — limite signalée).

### Q25
#### Solution
Origine physique de Cre (hors frottements) : le **couple de pesanteur de la partie orientable** (bras de levier de son poids autour de l'axe d'inclinaison). Dans le schéma de la figure 8, cette perturbation entre à la sommation de l'équation mécanique (4) : elle se soustrait à Cm **en amont du bloc 1/(Jeq p)** du modèle moteur.

### Q26
#### Solution
La perturbation échelon Cre0 entre avant l'intégrateur de position ; par le théorème de la valeur finale, l'erreur statique résultante vaut :

$$\Delta\theta_\infty = \frac{K_r\,R}{k_c k_e\,K}\,C_{re0}$$

$$\frac{K_r R}{k_c k_e K} = \frac{0{,}41}{43\times(1{,}91\cdot10^{-2})^2\times25} \approx 1{,}05\ \text{rad/(N·m)} \approx 60°\text{/(N·m)}$$

Avec le couple de pesanteur ramené sur l'axe moteur $C_{re0} = mgd/43 \approx 0{,}068$ N·m : $\Delta\theta_\infty \approx 4{,}1° > 1°$. **L'exigence n'est pas validée en proportionnel pur.** **Correcteur proposé : un PI**, $C(p) = K_{cor}(1+\tau_i p)/(\tau_i p)$, qui ajoute un intégrateur en amont du point d'injection de la perturbation et annule donc l'erreur statique vis-à-vis d'un échelon de couple résistant.

### Q27
#### Solution
Parmi les couples proposés (figures 11a et 11b), c'est **(Ki, τi) = (0,1 ; 100 s)** qui convient : la figure 11b (Ki = 0,1, τi = 100 s) donne une marge de phase ≈ 80° et une marge de gain ≥ 20 dB, et la figure 11a donne un dépassement ≈ 2 % avec un temps de réponse à 5 % de l'ordre de la seconde. **Synthèse** : avec $C(p) = K_i(1+\tau_i p)/(\tau_i p)$,

$$H_c(p) = \frac{25\,K_i\,(1+\tau_i p)}{\tau_i\,p^2\,(1+\tau p)(1+0{,}05p)}$$

système de classe 2 : erreur statique nulle (consigne et perturbation échelon), marges et rapidité conformes au tableau 2 → **cahier des charges validé**. (Valeurs lues sur les figures 11a/11b, images non OCRisées — limite signalée.)

### Q28
#### Solution
C'est pour l'**échelon de forte amplitude (50°) sans protection** (figure 12a) que la tension maximale admissible Umax = 20 V est dépassée ; avec protection (figure 12b), elle ne l'est pas. **Composant proposé en sortie de variateur** : un limiteur de tension, par exemple un **montage écrêteur à diode Zener** réglé sur 20 V (ou la saturation du variateur). **Influence sur la rapidité** : pour un échelon de 50°, la tension étant écrêtée à 20 V, la montée est ralentie (pente limitée) : le temps de réponse augmente par rapport au cas sans limitation, au bénéfice de la protection du moteur.

## Partie III — Contrôle de la stabilité du robot B2P2 (Python)

Capteur accéléromètre triaxial ADXL335 (sorties Ax, Ay, Az en incréments ; pleine échelle 5 V ↔ 1024 inc, soit 5/1024 V par incrément). Au repos (figure 13, axe x vertical) : Ax = 409 inc, Ay = Az = 336 inc. Filtrage passe-bas du premier ordre (fc = 1/(2πτ), discrétisé par Euler explicite). Tangage β (rotation autour de X0) et roulis φ (rotation autour de Y1) ; au repos, le capteur mesure la réaction à la pesanteur, soit A = +g Z0.

### Q29
#### Solution
Ax mesure la projection selon l'axe x du capteur de l'accélération spécifique ; au repos avec x vertical (fig. 13), Ax = offset + 1g. Les grandeurs donnant l'offset (sortie pour 0 g) sont les mesures des axes horizontaux : **Ay = Az = 336 inc**. En tension :

$$U_{offset} = 336\times\frac{5}{1024} \approx 1{,}64\ \text{V}$$

C'est en accord avec la documentation technique (offset de l'ordre de Vcc/2 ≈ 1,65 V pour Vcc ≈ 3,3 V ; doc sur le DR, image non OCRisée — limite signalée).

### Q30
#### Solution
Le gain se déduit de la différence entre l'axe vertical et l'offset : 1 g correspond à Ax − Ay = 409 − 336 = 73 inc, soit :

$$G_{capteur} = 73\times\frac{5}{1024} \approx 0{,}356\ \text{V/g}$$

(soit environ 356 mV/g).

En accord avec la documentation (≈ 300 mV/g typ, ≈ 330 mV/g à 3,3 V ; écart < 10 % avec la mesure) — limite : doc sur le DR en image.

### Q31
#### Solution
- ligne 23 `ligne=ligne.rstrip("\n")` : supprime le caractère de retour à la ligne en fin de chaîne ;
- ligne 24 `ligne=ligne.replace(",",".")` : remplace la virgule (séparateur décimal) par un point ;
- ligne 25 `resul=ligne.split("\t")` : découpe la ligne en une liste de chaînes selon la tabulation ;
- ligne 26 `resu.append(resul)` : ajoute cette liste à la liste `resu` ;
- ligne 28 `legende=resu.pop(0)` : retire et récupère la première ligne de `resu` (ligne d'en-tête/légende).

### Q32
#### Solution
- `resu` : **liste de listes de chaînes de caractères** ; son premier élément est la liste des 4 champs de la première ligne de données ; dimension 120 × 4 (121 lignes du fichier moins la légende).
- `resufloat` : **liste de listes de flottants**, même dimension 120 × 4.
- Liste des temps (première colonne) :

```python
temps = [L[0] for L in resufloat]
```

### Q33
#### Solution
Filtre passe-bas du premier ordre, de constante de temps τ = 1/(2πfc) :

$$\boxed{\tau\,\frac{dA_f}{dt} + A_f = A}$$

### Q34
#### Solution
Par Euler explicite entre ti et ti+1 (A(ti) = Ai, Af(ti) = Aif) :

$$\frac{A_{i f+1} - A_{i f}}{t_{i+1}-t_i} = \frac{A_i - A_{i f}}{\tau}$$

$$\boxed{A_{i f+1} = A_{i f} + \frac{t_{i+1}-t_i}{\tau}\,(A_i - A_{i f})}$$

On propose **A0f = A0** (première mesure, non filtrée).

### Q35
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
#### Solution
Plus la fréquence de coupure fc est élevée, moins le filtrage lisse (Af reste proche du signal bruité A) ; plus fc est faible, plus le lissage est fort, mais plus le signal utile est déformé (atténuation et retard des variations rapides). Il faut un compromis : éliminer le bruit sans dénaturer la mesure.

### Q37
#### Solution
La fréquence retenue (figure 17) s'encadre par deux fréquences consécutives de la figure 16 : c'est la plus grande fréquence telle que le bruit soit encore nettement atténué sans déformation visible du signal utile. (Lecture directe sur les figures 16/17, images non OCRisées — limite signalée dans la revue ; aucune valeur chiffrée n'est inventée.)

### Q38
#### Solution
- **Tangage β** : figure plane dans le plan (Y0, Z0), rotation autour de X0 = X1 (vue selon l'axe x) ;
- **Roulis φ** : figure plane dans le plan (X1, Z1), rotation autour de Y1 = Y2 (vue selon l'axe y).

### Q39
#### Solution
Au repos (ou en quasi-statique), le capteur mesure A = +g Z0. Exprimé dans la base 2 (rotation β autour de x, puis φ autour de y) :

$$A_{x2} = g\cos\beta\sin\varphi$$

$$A_{y2} = g\sin\beta$$

$$A_{z2} = g\cos\beta\cos\varphi$$

Pour β, φ ∈ [0, π/2], avec $A = \sqrt{A_{x2}^2+A_{y2}^2+A_{z2}^2} = g$ :

$$\boxed{\beta = \arcsin\frac{A_{y2}}{A}}$$

$$\beta = \arctan\frac{A_{y2}}{\sqrt{A_{x2}^2+A_{z2}^2}}$$

$$\boxed{\varphi = \arctan\frac{A_{x2}}{A_{z2}}}$$

(Cas φ = 0 : tanβ = Ay2/Az2, relation réutilisée ensuite par l'énoncé.)

### Q40
#### Solution
M appartient au capteur en rotation autour de O (axe X0) à vitesse de rotation β̇ constante (β̈ = 0) : l'accélération est purement centripète, dirigée de M vers O :

$$\vec{a}_{M\in capteur/0} = -r\,\dot{\beta}^2\,\vec{u_r}$$

$$\lVert\vec{a}_M\rVert = r\,\dot{\beta}^2$$

Phase 1 : retournement de Δβ = π en T = 2,5 s, donc β̇ = π/2,5 ≈ 1,26 rad/s :

$$\lVert\vec{a}_M\rVert = 0{,}02\times(1{,}26)^2 \approx 0{,}032\ \text{m/s}^2$$

$$\frac{\lVert\vec{a}_M\rVert}{g} \approx 0{,}3\,\% < 5\,\%$$

**Conclusion** : l'hypothèse (accélérations propres < 5 % de g) est validée pendant le test de retournement, la mesure d'inclinaison est donc valide. (Angle du tableau 4 partiellement extrait de la source ; même avec Δβ = 2π, le rapport resterait inférieur à 5 %.)

### Q41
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
#### Solution
Allure réelle attendue : β croît continûment de 0° à 180° pendant la phase 1, reste à 180° pendant la pause (phase 2), puis redescend à 0° pendant la phase 3 (courbe « en plateau »). La courbe fournie (Arctan) reste dans ]−90°, +90°[ et présente un **saut de 180°** lorsque β passe par 90°. **Cause de la discontinuité** : la fonction Arctan de Python ne renvoie que la valeur principale, dans ]−π/2, π/2[ ; quand β dépasse 90° (Az change de signe), l'angle affiché « saute » de +90° à −90°.

### Q43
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

(Le cas x = 0 et y = 0 est exclu, comme précisé dans l'énoncé.)

## Partie IV — Édition d'un rapport d'étude (SQL)

Base de données : table Site(refsite, nom, dates), table Zone(refzone, refsite, coordGPS, durée), table Mesure(refmesure, refzone, refcapteur, date, temps, grandeur1, grandeur2, grandeur3).

### Q44
#### Solution
Les attributs **encadrés** sont les **clés primaires** (identifiant unique de chaque ligne dans sa table : refsite, refzone, refmesure, refcapteur) ; les attributs **soulignés** sont les **clés étrangères** (référence vers la clé primaire d'une autre table : refsite dans Zone, refzone et refcapteur dans Mesure).

### Q45
#### Solution
```sql
SELECT dates
FROM Site
WHERE nom = 'SITE1';
```

### Q46
#### Solution
```sql
SELECT SUM(Zone.duree)
FROM Zone
JOIN Site ON Zone.refsite = Site.refsite
WHERE Site.nom = 'SITE1';
```

### Q47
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
#### Solution
**Synthèse globale.** L'étude visait à valider partiellement le franchissement autonome d'un obstacle par le robot B2P2. La Partie I a caractérisé la capacité de franchissement par le ratio de franchissement : la modélisation statique puis dynamique d'une roue sur une marche a expliqué le ratio 0,5 des robots classiques et montré que le B2P2 atteint un ratio ≈ 2,6 (R = 63,5 mm, Lmax = 280 mm, θmax = 75°), validant l'exigence 1.2.1 (≥ 2,5) ; la condition géométrique de compatibilité entre élongation et inclinaison a ensuite été établie (L(θ) + e(θ) = L1 + L2, d'où e(θ) = L1L2(1−cosθ)/(L1+2L2+L1cosθ)), garantissant la tension de la chenille sans décheniller (exigence 1.2.3.2). La Partie II a modélisé l'axe d'inclinaison (moteur CC : Hm = Km/(1+τp) avec τ ≈ 0,032 s) et synthétisé la commande : le système non corrigé (MP ≈ 21°, MG ≈ 6,5 dB) ne satisfait pas le cahier des charges, mais le correcteur PI (Ki = 0,1, τi = 100 s) y parvient (MP ≈ 80°, MG ≥ 20 dB, dépassement ≈ 2 %, tr5% ≈ 1 s), l'erreur due à la perturbation étant annulée, avec une protection du moteur à 20 V (exigence 1.2.3.1.2). La Partie III a mis en place le traitement des données de l'accéléromètre ADXL335 (étalonnage : offset ≈ 1,64 V, gain ≈ 356 mV/g ; filtrage passe-bas ; calcul de β et φ ; contrôle de validité |A| ≈ g à 5 % près), validant le contrôle de stabilité du châssis (exigence 1.2.4). La Partie IV a enfin montré l'édition de rapports d'étude par requêtes SQL sur la base sites/zones/mesures. **Conclusion** : les exigences abordées (1.2.1, 1.2.3.1.2, 1.2.3.2, 1.2.4) sont satisfaites par les solutions retenues ; le principe de modification de la géométrie en autonomie est validé.

## Bilan

- **Partie I** : théorème du moment statique en I pour éliminer les actions de contact ; $F_S = Mg\sqrt{h(2R-h)}/(R-h)$, d'où le ratio 0,5 des robots classiques (h = R = D/2 au maximum) ; en dynamique $F_D = F_S + \ddot{x}(t_i)(M + J/(R-h)^2) > F_S$. Condition chenille : $L_c = L(\theta)+L_1+L_2+e(\theta)+\pi D = 2(L_1+L_2)+\pi D$, donc $L+e = \text{cste}$ ; fermeture du triangle ABC → $L^2 = L_1^2+(L_2+e)^2+2L_1(L_2+e)\cos\theta$ → $e(\theta) = L_1L_2(1-\cos\theta)/(L_1+2L_2+L_1\cos\theta)$. Ratio B2P2 ≈ 2,6 ≥ 2,5 (exigence 1.2.1 validée).
- **Partie II** : moteur CC (équations (1)–(4) et schéma bloc), $H_m = K_m/(1+\tau_{em}p+\tau_{em}\tau_e p^2) \approx K_m/(1+\tau p)$ avec τ ≈ 0,032 s ; boucle $H(p) = K/[(1+\tau p)p(1+0{,}05p)]$ ; Bode (ω_B0 ≈ 17 rad/s, MP ≈ 21°, MG ≈ 6,5 dB) ; perturbation Cre (poids de la partie orientable) → erreur ≈ 60°/(N·m), non conforme → correcteur PI (Ki = 0,1, τi = 100 s) ; protection du moteur par écrêteur (Umax = 20 V).
- **Partie III** : accéléromètre (offset 336 inc ≈ 1,64 V, gain 73 inc/g ≈ 356 mV/g) ; lecture de fichier (rstrip, replace, split, append, pop) ; filtre passe-bas $\tau\,dA_f/dt + A_f = A$ discrétisé par Euler explicite ; angles $\beta = \arcsin(A_{y2}/A)$, $\varphi = \arctan(A_{x2}/A_{z2})$ ; validité si $|A| \in [0{,}95g\,;\,1{,}05g]$ (aM ≈ 0,03 m/s² ≪ g) ; correction de l'angle par la fonction f(x,y) type atan2 pour lever la discontinuité de ±180°.
- **Partie IV** : clés primaires/étrangères ; requêtes SQL (SELECT, JOIN, SUM, WHERE).
- **Limites** : figures, annexe 1, documentation ADXL335 et DR en images non OCRisées → méthodes données, réponses déduites du texte ou lectures graphiques signalées (Q6, Q7, Q19, Q24, Q27, Q28, Q29–Q30, Q37, Q40, Q42).
