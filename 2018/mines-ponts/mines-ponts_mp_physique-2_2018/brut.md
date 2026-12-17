# Mines-Ponts MP — Physique 2 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Seconde épreuve de physique du concours Mines-Ponts 2018, filière MP (durée 3 h, calculatrice et tout dispositif électronique interdits), intitulée « Et pour un neutron de plus… ». Le sujet comporte 6 pages et **33 questions** réparties en trois parties indépendantes :

- **Partie I (Q1–Q4)** : proportions de masse du deutérium dans l'hydrogène océanique, du deuton dans l'atome de deutérium, comparaison des nombres de molécules d'eau lourde D2O et semi-lourde HDO, applications industrielles de l'eau lourde ;
- **Partie II (Q5–Q15)** : étude classique de l'atome de deutérium — série de Balmer et masse réduite (II.A, Q5–Q6), puis élargissement thermique des raies par effet Doppler et critère de détection spectroscopique du deutérium (II.B, Q7–Q15) ;
- **Partie III (Q16–Q33)** : mécanique quantique — séparation de l'équation de Schrödinger en coordonnées sphériques et moment cinétique (III.A, Q16–Q22), puis puits de potentiel fini et énergie de liaison du deuton (III.B, Q23–Q33).

Notions mobilisées : masse réduite, niveaux d'énergie de l'atome hydrogénoïde, effet Doppler, distribution de Boltzmann, équation de Schrödinger radiale, puits carré fini. Applications numériques à deux chiffres significatifs au plus ; constantes données en fin d'énoncé.

**Limite de la source** : le texte source est une extraction du PDF de l'énoncé. La courbe gaussienne esquissée à la Q12 et le graphique demandé à la Q26 sont des figures non textuelles : elles sont décrites en texte précis. La formule imprimée à la Q32 est partiellement illisible dans l'extraction (exposants et racine perdus) : la relation est réétablie à partir de celles de la Q25 et contrôlée numériquement en Q33 (voir la revue). Aucune donnée chiffrée absente de l'énoncé n'est inventée.

## Partie I — Masses du deuton et du deutérium

### Q1
#### Solution
L'abondance « un atome de deutérium pour 6420 atomes d'hydrogène » est une abondance **en nombre**. La proportion en masse s'obtient en pondérant par les masses atomiques, m(¹H) ≈ mp + me et m(²H) ≈ mp + mn + me :

$$p_{\text{masse}} = \frac{m(^{2}\mathrm H)}{6420\, m(^{1}\mathrm H)}$$

$$p_{\text{masse}} \simeq \frac{m_p + m_n}{6420\, m_p}$$

$$p_{\text{masse}} = \frac{1{,}673\cdot10^{-27} + 1{,}675\cdot10^{-27}}{6420 \times 1{,}673\cdot10^{-27}}$$

$$\boxed{p_{\text{masse}} \approx 3{,}1\cdot10^{-4}}$$

Soit environ 0,031 % en masse.

### Q2
#### Solution
Le deuton est le noyau (proton + neutron), l'atome de deutérium ajoute un électron :

$$\frac{m_{\text{deuton}}}{m(^{2}\mathrm H)} = \frac{m_p + m_n}{m_p + m_n + m_e}$$

$$\frac{m_{\text{deuton}}}{m(^{2}\mathrm H)} = \frac{3{,}348\cdot10^{-27}}{3{,}348\cdot10^{-27} + 9{,}1\cdot10^{-31}}$$

$$\boxed{\frac{m_{\text{deuton}}}{m(^{2}\mathrm H)} \approx 0{,}997}$$

Soit 99,7 %. L'électron ne représente qu'environ 0,27 % de la masse de l'atome.

### Q3
#### Solution
**Hypothèses** : répartition statistique (aléatoire) des atomes D parmi les deux atomes H de chaque molécule d'eau — probabilité p = 1/6420 par site —, sans fractionnement isotopique (équilibre d'échange H2O + D2O ⇌ 2 HDO de constante statistique). Alors :

$$N(\mathrm{HDO}) \propto 2p(1-p)$$

$$N(\mathrm{D_2O}) \propto p^2$$

$$\frac{N(\mathrm{D_2O})}{N(\mathrm{HDO})} = \frac{p^2}{2p(1-p)}$$

$$\frac{N(\mathrm{D_2O})}{N(\mathrm{HDO})} \simeq \frac{p}{2} = \frac{1}{12840}$$

$$\boxed{\frac{N(\mathrm{D_2O})}{N(\mathrm{HDO})} \approx 7{,}8\cdot10^{-5}}$$

L'eau semi-lourde HDO est donc environ 1,3·10⁴ fois plus abondante que l'eau lourde D2O.

### Q4
#### Solution
Applications industrielles de l'eau lourde :

- **modérateur de neutrons** dans les réacteurs nucléaires à eau lourde (filière CANDU) : elle ralentit les neutrons rapides sans les absorber, ce qui permet d'utiliser de l'uranium naturel comme combustible ;
- **source de deutérium** pour la fusion nucléaire contrôlée (combustible D–T des réacteurs à fusion) ;
- **traceur isotopique** et solvant deutérié en chimie, biochimie, pharmacie et hydrologie (RMN du deutérium, cinétique métabolique, datation).

## Partie II — Étude classique de l'atome de deutérium

**II.A — Spectroscopie atomique et découverte du deutérium (Q5–Q6).**

### Q5
#### Solution
Les niveaux sont En = −E0/(2n²). La transition n → 2 (n > 2) émet un photon d'énergie hc/λn = En − E2 :

$$\frac{hc}{\lambda_n} = E_n - E_2$$

$$E_n - E_2 = \frac{E_0}{2}\left(\frac{1}{4} - \frac{1}{n^2}\right)$$

$$\boxed{\frac{1}{\lambda_n} = \frac{E_0}{2hc}\left(\frac{1}{4} - \frac{1}{n^2}\right)}$$

$$\boxed{\lambda_n = \frac{8n^2 hc}{E_0(n^2 - 4)}}$$

Application numérique, avec E0 = 27,2 eV = 4,35·10⁻¹⁸ J (car E1 = −E0/2 = −13,6 eV) et hc = 6,6·10⁻³⁴ × 3,0·10⁸ = 1,98·10⁻²⁵ J·m. Pour n = 3, 1/4 − 1/9 = 5/36 :

$$\lambda_3 = \frac{72\,hc}{5E_0} = \frac{72 \times 1{,}98\cdot10^{-25}}{5 \times 4{,}35\cdot10^{-18}}$$

Pour n = 4, 1/4 − 1/16 = 3/16 :

$$\lambda_4 = \frac{32\,hc}{3E_0} = \frac{32 \times 1{,}98\cdot10^{-25}}{3 \times 4{,}35\cdot10^{-18}}$$

$$\boxed{\lambda_3 \approx 6{,}6\cdot10^{-7}\ \text{m}}$$

$$\boxed{\lambda_4 \approx 4{,}9\cdot10^{-7}\ \text{m}}$$

λ3 est dans le rouge, λ4 dans le bleu-vert : **la série de Balmer tombe dans le domaine visible**.

### Q6
#### Solution
Toutes les énergies En, donc les 1/λn, sont proportionnelles à la masse réduite m′e : on a λ ∝ 1/m′e. Avec M = mp pour ¹H et M = mn + mp pour ²H :

$$\frac{\lambda'_n}{\lambda_n} = \frac{m'_e(^{1}\mathrm H)}{m'_e(^{2}\mathrm H)}$$

$$\frac{\lambda'_n}{\lambda_n} = \frac{1 + \dfrac{m_e}{m_n + m_p}}{1 + \dfrac{m_e}{m_p}}$$

Par définition δ = (λ′n − λn)/λn = λ′n/λn − 1. Développement limité à l'ordre 1 en me/mp ≪ 1 :

$$\delta \simeq \frac{m_e}{m_n + m_p} - \frac{m_e}{m_p}$$

$$\delta \simeq -\frac{m_e\, m_n}{m_p(m_n + m_p)}$$

Comme mn ≃ mp, mn + mp ≃ 2mp, donc κ = 2 :

$$\boxed{\delta \simeq -\frac{m_e}{\kappa\, m_p}}$$

$$\boxed{\delta \approx -\frac{9{,}1\cdot10^{-31}}{2 \times 1{,}673\cdot10^{-27}} \approx -2{,}7\cdot10^{-4}}$$

**Conséquence** : les raies du deutérium sont décalées vers les courtes longueurs d'onde d'environ 2,7·10⁻⁴ en relatif (≈ 0,18 nm à 656 nm) par rapport à celles de l'hydrogène ordinaire. Un spectrographe de résolution suffisante sépare donc les deux isotopes : c'est l'**identification spectroscopique du deutérium** (découverte par H. Urey en 1931).

**II.B — Rôle de la température de l'échantillon (Q7–Q15).**

### Q7
#### Solution
Loi générale de composition des vitesses :

$$\boxed{\vec{v}_{M/K} = \vec{v}_{M/K'} + \vec{v}_{O'/K} + \vec{\Omega}_{K'/K} \wedge \overrightarrow{O'M}}$$

où \vec{v}_{O'/K} est la vitesse d'entraînement de O′ et \vec{Ω}_{K'/K} le vecteur rotation de K′ par rapport à K.

### Q8
#### Solution
Ici K′ est attaché au point E, les axes restent parallèles (\vec{Ω} = 0) et \vec{v}_{E/K} = \vec{V} est constant. La composition des positions \overrightarrow{OM} = \overrightarrow{OE} + \overrightarrow{O'M}, avec \overrightarrow{OE} = \vec{V}t + \overrightarrow{OE_0}, donne :

$$x = x' + V_x t + x_0$$

$$y = y' + V_y t + y_0$$

$$z = z' + V_z t + z_0$$

$$\boxed{x' = x - V_x t + x'_0}$$

$$\boxed{y' = y - V_y t + y'_0}$$

$$\boxed{z' = z - V_z t + z'_0}$$

où x′0, y′0, z′0 sont des constantes.

### Q9
#### Solution
Onde électromagnétique plane dans le vide : relation de dispersion

$$\boxed{\omega = ck}$$

$$k = \frac{\omega}{c}$$

### Q10
#### Solution
La phase de l'onde est invariante dans le changement de référentiel. Avec x′ = x − Vx t (Q8) :

$$S(x,t) = S_0\, e^{i[k(x - V_x t) - \omega t]} = S_0\, e^{i[kx - (\omega + kV_x)t]}$$

L'onde est observée à la pulsation apparente :

$$\boxed{\omega_{\text{app}} = \omega + kV_x}$$

$$\boxed{\omega_{\text{app}} = \omega\left(1 + \frac{V_x}{c}\right)}$$

Seule compte la composante Vx de \vec{V} selon la direction de propagation e_x : c'est l'effet Doppler (classique, non relativiste ici).

### Q11
#### Solution
La distribution de Boltzmann à une dimension donne dN ∝ exp(−Ec(x)/kBT) dv, avec l'énergie cinétique selon x, Ec(x) = ½ mp v². Par identification avec dN = K exp(−αv²) dv :

$$\boxed{\alpha = \frac{m_p}{2k_B T}}$$

### Q12
#### Solution
f(v) = dN/dv = K exp(−αv²) : c'est une **gaussienne centrée en v = 0**, de maximum f(0) = K, symétrique, décroissant vers 0 quand |v| → ∞, de largeur caractéristique 1/√α. Allure : cloche centrée sur l'origine, d'autant plus étroite que α est grand (T basse).

```text
f(v)
 |
K|        ___
 |       /   \
 |      /     \        cloche centrée en v = 0
 |     /       \
 |    /         \
 +---+-----+-----+----> v
    v-    0    v+
```

### Q13
#### Solution
Les points d'inflexion de f(v) = K e^{−αv²} sont donnés par f″(v) = 0 :

$$f''(v) = (4\alpha^2 v^2 - 2\alpha)\, f(v)$$

$$f''(v) = 0 \ \Rightarrow\ v_\pm = \pm\frac{1}{\sqrt{2\alpha}}$$

$$\Delta v = v_+ - v_- = \frac{2}{\sqrt{2\alpha}}$$

$$\boxed{\Delta v = 2\sqrt{\frac{k_B T}{m_p}}}$$

**Commentaire** : la largeur est de l'ordre de la vitesse thermique √(kBT/mp) (écart-type de la distribution de Vx) ; elle croît comme √T et reste très inférieure à c aux températures usuelles (régime non relativiste).

### Q14
#### Solution
De ωapp = ω(1 + Vx/c), la distribution des ωapp se déduit de celle de Vx par une transformation affine : c'est la même gaussienne, centrée cette fois sur ω. Sa largeur se transporte :

$$\boxed{\Delta\omega_{\text{app}} = \frac{\omega}{c}\,\Delta v}$$

$$\boxed{\Delta\omega_{\text{app}} = \frac{2\omega}{c}\sqrt{\frac{k_B T}{m_p}}}$$

Allure : courbe gaussienne centrée en ω, de largeur ∆ωapp.

### Q15
#### Solution
Le critère de détection s'écrit ∆ωapp/ω ≤ 5·10⁻⁶, soit avec le résultat de Q14 :

$$\frac{2}{c}\sqrt{\frac{k_B T}{m_p}} \le 5\cdot10^{-6}$$

$$T \le \frac{m_p c^2}{4k_B}\,(5\cdot10^{-6})^2$$

$$T \le \frac{1{,}673\cdot10^{-27} \times (3{,}0\cdot10^{8})^2}{4 \times 1{,}4\cdot10^{-23}} \times 25\cdot10^{-12}$$

$$\boxed{T_{\text{car}} \approx 67\ \text{K}}$$

Soit environ 70 K. Vérification avec les températures d'ébullition données : à 77,4 K (azote liquide), ∆ωapp/ω ≈ 5,4·10⁻⁶ > 5·10⁻⁶ (insuffisant) ; à 20,3 K (hydrogène liquide), ∆ωapp/ω ≈ 2,7·10⁻⁶ ≤ 5·10⁻⁶ (suffisant).

**Conclusion** : pour identifier spectroscopiquement le deutérium, il faut refroidir l'échantillon à T ≲ 70 K, pratiquement à la température de l'hydrogène liquide (20 K) — l'azote liquide ne suffit pas. C'est le refroidissement cryogénique qui a permis à Urey d'observer les raies déplacées du deutérium en 1931.

## Partie III — Le deuton

**III.A — Potentiels radiaux en physique quantique (Q16–Q22).**

### Q16
#### Solution
Ψ(r⃗,t) = (R(r)/r) Y(θ,ϕ) e^{−iωt} est un **état stationnaire** : iħ ∂Ψ/∂t = ħω Ψ. L'équation de Schrödinger iħ ∂Ψ/∂t = ĤΨ s'écrit alors ĤΨ = ħω Ψ = EΨ, donc :

$$\boxed{E = \hbar\omega}$$

### Q17
#### Solution
On injecte Ψ = (R/r) Y e^{−iωt} dans −(ħ²/2µ)∆Ψ + Ep Ψ = EΨ. Pour f(r) = R(r)/r, le laplacien sphérique donne ∆(fY) = Y R″/r + (R/r³) ∆ang Y. Après multiplication par r/(Y e^{−iωt}) :

$$-\frac{\hbar^2}{2\mu}\left[R'' + \frac{R}{r^2}\frac{\Delta_{ang}Y}{Y}\right] + E_p R = ER$$

La séparation des variables r et (θ,ϕ) impose ∆ang Y/Y = −C, constante. On obtient les deux équations :

$$\boxed{-\frac{\hbar^2}{2\mu}R'' + \left(E_p(r) + \frac{\hbar^2 C}{2\mu r^2}\right)R = ER}$$

$$\boxed{\Delta_{ang}Y = -C\,Y}$$

### Q18
#### Solution
L'équation radiale a la même structure que le bilan d'énergie classique E = ½µṙ² + Ueff(r) avec Ueff(r) = Ep(r) + σ²/(2µr²). Par analogie terme à terme :

- l'analogue de l'énergie cinétique radiale ½µṙ² est l'opérateur −(ħ²/2µ) d²/dr² agissant sur R ;
- l'analogue du potentiel effectif est Ueff(r) = Ep(r) + ħ²C/(2µr²) ;
- l'analogue du moment cinétique σ vérifie σ² = ħ²C, soit :

$$\boxed{\sigma = \hbar\sqrt{C}}$$

### Q19
#### Solution
Une fonction d'onde purement radiale correspond à Y = constante, donc ∆ang Y = 0 et :

$$\boxed{C = 0}$$

### Q20
#### Solution
On pose Y(θ,ϕ) = Θ(θ)Φ(ϕ) dans ∆ang Y = −CY. Après division par ΘΦ et multiplication par sin²θ, les variables se séparent :

$$\frac{\sin\theta}{\Theta}\frac{d}{d\theta}\left(\sin\theta\frac{d\Theta}{d\theta}\right) + C\sin^2\theta = -\frac{\Phi''}{\Phi} = m^2$$

Les deux équations différentielles sont :

$$\boxed{\Phi'' + m^2\Phi = 0}$$

$$\boxed{\frac{1}{\sin\theta}\frac{d}{d\theta}\left(\sin\theta\frac{d\Theta}{d\theta}\right) + \left(C - \frac{m^2}{\sin^2\theta}\right)\Theta = 0}$$

### Q21
#### Solution
En ϕ et ϕ + 2π, c'est le même point physique : la fonction d'onde doit être **univoque**, Φ(ϕ + 2π) = Φ(ϕ). Les solutions de Φ″ = −m²Φ sont Φ ∝ e^{±imϕ} ; la condition d'univocité impose e^{±i2πm} = 1, donc m entier. À une constante multiplicative près :

$$\boxed{\Phi(\phi) = e^{im\phi}}$$

### Q22
#### Solution
En x = cosθ, l'équation de Θ s'écrit (1−x²)Θ″ − 2xΘ′ + [C − m²/(1−x²)]Θ = 0. Multiplions par (1−x²) et examinons le terme de plus haut degré pour Θ = aℓ xℓ + … : le coefficient de x^{ℓ+2} vaut aℓ[ℓ(ℓ−1) + 2ℓ − C], et il doit s'annuler pour que la solution polynomiale existe :

$$C = \ell(\ell-1) + 2\ell$$

$$\boxed{C = \ell(\ell+1)}$$

Le moment cinétique associé (Q18) vaut alors :

$$\boxed{\sigma = \hbar\sqrt{\ell(\ell+1)}}$$

**III.B — Énergie de liaison du deuton (Q23–Q33).**

### Q23
#### Solution
À l'intérieur du puits (r ≤ a, Ep = −V0) : −(ħ²/2µ)R″ = (E + V0)R, soit R″ + k²R = 0 avec E + V0 > 0. La solution régulière à l'origine (ψ = R/r doit rester bornée, donc R(0) = 0) est R = A sin(kr). À l'extérieur (r > a, Ep = 0) : R″ = K²R avec E < 0 ; la solution normalisable est R = B e^{−Kr}. Ainsi :

$$\boxed{k = \frac{\sqrt{2\mu(E+V_0)}}{\hbar}}$$

$$\boxed{K = \frac{\sqrt{-2\mu E}}{\hbar}}$$

### Q24
#### Solution
En r = a, la fonction d'onde ψ = R/r et sa dérivée ∂ψ/∂r sont continues, ce qui équivaut à la continuité de R et de R′ (a ≠ 0). Les conditions de raccordement sont :

$$\boxed{A\sin(ka) = B\,e^{-Ka}}$$

$$\boxed{Ak\cos(ka) = -BK\,e^{-Ka}}$$

### Q25
#### Solution
En divisant membre à membre les deux relations de raccordement (X = ka, Y = Ka) : k cot(ka) = −K. D'autre part, par définition de k et K, k² + K² = 2µV0/ħ². On obtient deux relations indépendantes de A et B :

$$\boxed{X\cot X = -Y}$$

$$\boxed{X^2 + Y^2 = \rho^2}$$

$$\rho^2 = \frac{2\mu V_0 a^2}{\hbar^2}$$

### Q26
#### Solution
Dans le plan (X, Y) restreint au premier quadrant X > 0, Y > 0, on trace :

- le **quart de cercle** X² + Y² = ρ², centré en O, de rayon ρ ;
- la courbe **Y = −X cot X**, qui s'annule en X = π/2, 3π/2, …, diverge verticalement en X = π, 2π, …, et n'est positive que sur les intervalles (π/2, π), (3π/2, 2π), … où elle croît de 0 à +∞.

Chaque **intersection** dans le premier quadrant correspond à un état lié.

```text
 Y
 ^        |      /
 |        |     /   branche 2 (3pi/2 -> 2pi)
 |        |    /
 |   ____/|   /        quart de cercle X^2+Y^2 = rho^2
 |  /     |  /
 | /      | /   branche 1 (pi/2 -> pi) : Y = -X cot X
 |/       |/
 +--------+--------+--------+--> X
 0       pi/2      pi      3pi/2   2pi
```

### Q27
#### Solution
D'après le graphique, un état lié existe si et seulement si le quart de cercle coupe la première branche positive de Y = −X cot X, c'est-à-dire si ρ > π/2 (à la limite ρ = π/2, l'intersection est en (π/2, 0) : état de seuil E → 0⁻). Donc :

$$\rho > \frac{\pi}{2}$$

$$\frac{2\mu V_0 a^2}{\hbar^2} > \frac{\pi^2}{4}$$

$$\boxed{V_{min} = \frac{\pi^2\hbar^2}{8\mu a^2}}$$

### Q28
#### Solution
Il n'existe qu'un seul état lié si le quart de cercle n'atteint pas la deuxième branche positive (qui démarre en X = 3π/2) : ρ < 3π/2, soit :

$$\boxed{V_{max} = \frac{9\pi^2\hbar^2}{8\mu a^2}}$$

$$\boxed{V_{max} = 9\,V_{min}}$$

### Q29
#### Solution
Masse réduite du deuton : µ = mn mp/(mn + mp) = (1,675 × 1,673)/(1,675 + 1,673) ·10⁻²⁷ kg = 8,37·10⁻²⁸ kg, avec a = 2,0·10⁻¹⁵ m.

$$V_{min} = \frac{\pi^2\hbar^2}{8\mu a^2} = \frac{9{,}87 \times (1{,}0\cdot10^{-34})^2}{8 \times 8{,}37\cdot10^{-28} \times (2{,}0\cdot10^{-15})^2}\ \text{J}$$

$$V_{min} \approx 3{,}7\cdot10^{-12}\ \text{J}$$

$$\boxed{V_{min} \approx 23\ \text{MeV}}$$

$$\boxed{V_{max} = 9V_{min} \approx 2{,}1\cdot10^{2}\ \text{MeV}}$$

L'expérience montrant qu'il n'existe qu'un seul état lié, on en déduit :

$$\boxed{23\ \text{MeV} < V_0 < 2{,}1\cdot10^{2}\ \text{MeV}}$$

### Q30
#### Solution
Si V0 = Vmin, l'état lié est exactement au seuil du puits : Y = Ka → 0, donc K → 0 et E → 0⁻.

$$\boxed{\text{énergie de liaison } -E \to 0}$$

### Q31
#### Solution
|Ed| = 2,23 MeV est très inférieure à Vmin ≈ 23 MeV (rapport ≈ 0,10). Le vecteur d'onde de décroissance vaut K = √(2µ|Ed|)/ħ ≈ 2,4·10¹⁴ m⁻¹, d'où :

$$Y = Ka \approx 0{,}49$$

Y est petit devant π/2 : l'état est proche du seuil E = 0, ce qui correspond (Q27) à un puits peu profond, c'est-à-dire **V0 proche de Vmin**, par valeurs supérieures.

$$\boxed{|E_d| \ll V_{min} \ \Rightarrow\ V_0 \text{ proche de } V_{min}}$$

### Q32
#### Solution
Pour V0 proche de Vmin, Y est petit et X est proche de π/2. Posons X = π/2 + ε avec ε petit : Y = −X cot X = X tan ε ≈ (π/2) ε, donc ε ≈ 2Y/π et :

$$X^2 \simeq \frac{\pi^2}{4} + 2Y$$

En reportant dans X² + Y² = ρ² :

$$\rho^2 \simeq \frac{\pi^2}{4} + 2Y + Y^2$$

Comme V0 = ħ²ρ²/(2µa²) et Y = Ka = a√(−2µEd)/ħ :

$$V_0 \simeq \frac{\hbar^2}{2\mu a^2}\left(\frac{\pi^2}{4} + 2Y + Y^2\right)$$

$$V_0 \simeq \frac{\pi^2\hbar^2}{8\mu a^2} + \frac{\hbar^2 Y}{\mu a^2} + \frac{\hbar^2 Y^2}{2\mu a^2}$$

Or ħ²Y/(µa²) = ħ√(−2µEd)/(µa) et ħ²Y²/(2µa²) = ħ²K²/(2µ) = −Ed, d'où :

$$\boxed{V_0 \simeq \frac{\pi^2\hbar^2}{8\mu a^2} + \frac{\hbar\sqrt{-2\mu E_d}}{\mu a} - E_d}$$

(La formule imprimée dans l'énoncé étant partiellement illisible dans l'extraction texte, c'est cette forme développée, déduite des relations de la Q25, qui est établie ici ; elle est contrôlée numériquement en Q33. Voir la revue.)

### Q33
#### Solution
Application numérique avec Ed = −2,23 MeV = −3,57·10⁻¹³ J, µ = 8,37·10⁻²⁸ kg, a = 2,0·10⁻¹⁵ m, ħ = 1,0·10⁻³⁴ J·s :

$$V_{min} \approx 23\ \text{MeV}$$

$$\sqrt{-2\mu E_d} = \sqrt{2 \times 8{,}37\cdot10^{-28} \times 3{,}57\cdot10^{-13}} \approx 2{,}4\cdot10^{-20}\ \text{kg·m·s}^{-1}$$

$$\frac{\hbar\sqrt{-2\mu E_d}}{\mu a} = \frac{1{,}0\cdot10^{-34} \times 2{,}4\cdot10^{-20}}{8{,}37\cdot10^{-28} \times 2{,}0\cdot10^{-15}} \approx 1{,}5\cdot10^{-12}\ \text{J} \approx 9{,}1\ \text{MeV}$$

$$-E_d = 2{,}23\ \text{MeV}$$

$$\boxed{V_0 \approx 23 + 9{,}1 + 2{,}2 \approx 34\ \text{MeV}}$$

(La résolution exacte des deux relations de la Q25 donne V0 ≈ 33,5 MeV, cohérent avec cette approximation.) **Comparaison** : V0 ≈ 34 MeV ≫ |Ed| = 2,23 MeV — le puits est profond devant l'énergie de liaison : le deuton est un état **peu lié**, proche du seuil, dont la fonction d'onde déborde largement du puits (longueur de décroissance 1/K ≈ 4·10⁻¹⁵ m > a).

## Bilan

- **Partie I** : abondance en nombre 1/6420 → proportion en masse ≈ 2/6420 ≈ 3,1·10⁻⁴ ; le deuton représente 99,7 % de la masse de l'atome de deutérium ; sous hypothèse de répartition statistique, N(D2O)/N(HDO) ≈ p/2 ≈ 7,8·10⁻⁵.
- **Partie II** : série de Balmer 1/λn = (E0/2hc)(1/4 − 1/n²), λ3 ≈ 660 nm, λ4 ≈ 490 nm (visible) ; déplacement isotopique δ ≈ −me/(2mp) ≈ −2,7·10⁻⁴ (κ = 2), raies du deutérium décalées vers le bleu ; effet Doppler classique ωapp = ω(1 + Vx/c) (invariance de la phase) ; Boltzmann 1D α = mp/(2kBT), largeur de la gaussienne ∆v = 2√(kBT/mp), donc ∆ωapp/ω = (2/c)√(kBT/mp) ; critère de détection T ≲ 67 K : hydrogène liquide (20 K) oui, azote liquide (77 K) non.
- **Partie III** : séparation radiale de Schrödinger, ∆ang Y = −CY, C = ℓ(ℓ+1), σ = ħ√(ℓ(ℓ+1)) ; puits carré fini : X cot X = −Y et X² + Y² = ρ², existence d'un état lié ssi V0 > Vmin = π²ħ²/(8µa²) ≈ 23 MeV, un seul état lié ssi V0 < Vmax = 9Vmin ≈ 210 MeV ; pour Ed = −2,23 MeV, V0 ≈ 34 MeV (≈ 33,5 MeV exactement) : état peu lié, proche du seuil.
- **Méthodes à retenir** : masse réduite et développement limité en me/mp ; invariance de la phase pour le Doppler classique ; séparation des variables et condition d'univocité (m ∈ Z) ; raccordement de R et R′ en r = a ; comptage graphique des intersections cercle/cotangente ; développement au voisinage du seuil (X ≈ π/2).
- **Limites de la source** : figures de la Q12 et de la Q26 décrites en texte (non textuelles dans la source) ; formule de la Q32 partiellement illisible dans l'extraction, relation réétablie et vérifiée numériquement (voir la revue).
