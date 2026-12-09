# CCINP MP — Physique 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de Physique du concours CCINP, filière MP, session 2022 (épreuve MP5P, durée 4 h, **calculatrices autorisées**). Le sujet, « Rayonnement, réaction de rayonnement et décalage de Lamb », enchaîne **quatre parties et 33 questions** sur un même fil conducteur — l'interaction d'un électron avec le champ qu'il rayonne — et se termine par un document sur l'expérience de Lamb et Retherford (1947) :

- **Partie I — Rayonnement par un dipôle oscillant (Q1–Q7)** : électromagnétisme. Champ lointain, vecteur de Poynting, puissance de Larmor. Questions très guidées, idéales pour démarrer.
- **Partie II — Mise en évidence d'une résonance de puissance (Q8–Q16)** : mécanique + électromagnétisme. Force de réaction de rayonnement, oscillateur amorti par rayonnement, modèle de Thomson, régime forcé et courbe de résonance (largeur, facteur de qualité).
- **Partie III — Étude de la résonance, Informatique Pour Tous (Q17–Q19)** : lecture et complétion de scripts Python (tracé, dichotomie, Newton). Questions courtes et sûres.
- **Partie IV — Déplacement de Lamb (Q20–Q33)** : physique quantique semi-classique (fluctuations du vide, niveaux ns, structure fine, Zeeman, expérience de 1947) puis retour au modèle de Bohr (bilan énergétique, temps de désexcitation).

**Notions du programme mobilisées** : ondes électromagnétiques dans le vide (structure d'onde plane, vecteur de Poynting, densité d'énergie), formule de Larmor, oscillateur harmonique amorti, théorème de Gauss, modèle de Bohr de l'atome d'hydrogène, niveaux d'énergie et rayonnement (Lyman-α), structure fine et effet Zeeman, oscillateur harmonique quantique (énergie $\hbar\omega/2$), ordres de grandeur et analyse dimensionnelle, algorithmique numérique (dichotomie, Newton) en Python.

**Difficulté et gestion du temps** : 4 h pour 33 questions, soit environ 7 minutes par question en moyenne. Avancer sans s'arrêter ; les questions de cours ou de calcul direct (Q1–Q7, Q12–Q13, Q17–Q19, Q20–Q22, Q26d, Q32) rapportent vite. **Questions abordables à ne pas manquer** : Q4–Q7 (formules données ou directes), Q10–Q11 (équation aux dérivées simples), Q16 (lecture de formule), Q17–Q19 (informatique guidée), Q26d et Q27 (conversions eV ↔ nm ↔ cm), Q32–Q33 (bilan énergétique classique).

**Limite de la source** : extraction texte sans OCR ; les figures 1 à 5 (coordonnées sphériques, orbitales, schémas de niveaux) sont des images non lisibles. Pour Q28–Q30, la méthode et la réponse déductible du texte et des questions précédentes sont données ; aucune valeur graphique n'est inventée.

## Partie I — Rayonnement par un dipôle oscillant

Cette partie est classique : un dipôle oscillant rayonne une onde électromagnétique dont on écrit le champ lointain, le vecteur de Poynting, puis la puissance moyenne (formule de Larmor). **Rappel de cours** : en zone de rayonnement ($r \gg \lambda$), le champ d'un dipôle est transverse, en $1/r$, avec $\vec{E}\perp\vec{B}\perp\vec{e_r}$ et $E = cB$ ; le vecteur de Poynting est $\vec{\Pi} = \frac{1}{\mu_0}\vec{E}\wedge\vec{B}$ ; en coordonnées sphériques, $\vec{e_r}\wedge\vec{e_\theta} = \vec{e_\varphi}$ et $\vec{e_\theta}\wedge\vec{e_\varphi} = \vec{e_r}$.

### Q1
> [!INDICATION]
> « Très éloigné » se traduit par une inégalité sur r devant une longueur caractéristique de l'onde : laquelle ?

> [!INDICATION]
> Comparer r à la longueur d'onde λ = 2πc/ω (et à la taille d du dipôle) ; dans cette zone, quel terme du champ domine (1/r, 1/r², 1/r³) ?

#### Solution
« Très éloigné » signifie $r = OM$ grand devant la longueur d'onde $\lambda = 2\pi c/\omega$ (et devant $d$) :

$$r \gg \lambda = \frac{2\pi c}{\omega}$$

C'est la **zone de rayonnement** : les termes en $1/r^2$ et $1/r^3$ sont négligeables, il ne reste que le terme en $1/r$, transverse, qui transporte de l'énergie à l'infini.

> [!METHODE]
> Toujours comparer r à λ (et à la taille de la source) pour savoir si l'on est en zone de champ proche ou de rayonnement.

### Q2
> [!INDICATION]
> Quelles sont les symétries de la distribution de sources (charge fixe en O, courant selon ez) ? Un plan méridien passant par M est-il un plan de symétrie ?

> [!INDICATION]
> Rappel : en un point d'un plan de symétrie des courants, le champ magnétique (vecteur axial) est perpendiculaire au plan. Alternative : Biot et Savart, dB ∝ dl ∧ r.

#### Solution
La distribution de sources est invariante par rotation autour de Oz et par réflexion par tout plan méridien contenant Oz. Le plan méridien (M, Oz) est un plan de symétrie des courants : en M, $\vec{B}$ (grandeur axiale) est perpendiculaire à ce plan, donc dirigé selon $\vec{e_\varphi}$. Par Biot et Savart, $d\vec{B} \propto \vec{dl}\wedge\vec{r}$ avec $\vec{dl}\parallel\vec{e_z}$ et $\vec{r}$ dans le plan méridien conduit au même résultat :

$$\boxed{\vec{B}(M) = B_\varphi\,\vec{e_\varphi}}$$

### Q3
> [!INDICATION]
> Pourquoi « localement plane » quand r est très grand ? La surface d'onde r = cste ressemble localement à quoi ?

> [!INDICATION]
> Vérifier que E et B sont perpendiculaires à e_r, entre eux, et que E/B = c (utiliser ε₀μ₀c² = 1).

#### Solution
Quand r est très grand, la sphère $r = \text{cste}$ est localement un plan : $\vec{E}$ et $\vec{B}$ sont perpendiculaires à la direction de propagation $\vec{e_r}$, perpendiculaires entre eux, en phase, avec :

$$\frac{E}{B} = \frac{1}{\varepsilon_0\mu_0 c} = c$$

L'onde est donc localement une **onde plane progressive** polarisée, se propageant selon $\vec{e_r}$ ($\vec{E}\wedge\vec{B}$ selon $\vec{e_r}$).

### Q4
> [!INDICATION]
> Écrire Π = (1/μ₀) E ∧ B ; utiliser e_θ ∧ e_φ = e_r et les expressions (1) et (2) de l'énoncé.

#### Solution
$$\vec{\Pi} = \frac{1}{\mu_0}\,\vec{E}\wedge\vec{B}$$

$$\boxed{\vec{\Pi} = \frac{e^2 d^2\omega^4\sin^2\theta}{16\pi^2\varepsilon_0 c^3 r^2}\cos^2\!\Big(\omega\Big(t-\frac{r}{c}\Big)\Big)\,\vec{e_r}}$$

> [!PIEGE]
> Ne pas oublier le 1/μ₀ et le fait que E ∧ B est radial (pas selon e_θ) : le flux sortant est positif, l'énergie s'éloigne du dipôle.

### Q5
> [!INDICATION]
> Intégrer Π·e_r r² sinθ dθ dφ sur la sphère ; utiliser la valeur donnée ∫₀^π sin³θ dθ = 4/3.

#### Solution
$$\Phi = \iint \vec{\Pi}\cdot\vec{e_r}\,r^2\sin\theta\,d\theta\,d\varphi = \frac{e^2 d^2\omega^4}{16\pi^2\varepsilon_0 c^3}\cos^2\!\Big(\omega\Big(t-\frac{r}{c}\Big)\Big)\times 2\pi\times\frac{4}{3}$$

$$\boxed{\Phi = \frac{e^2 d^2\omega^4}{6\pi\varepsilon_0 c^3}\cos^2\!\Big(\omega\Big(t-\frac{r}{c}\Big)\Big)}$$

### Q6
> [!INDICATION]
> Moyenne temporelle de cos² sur une période : 1/2 (donnée en début de sujet).

#### Solution
$$\boxed{\langle P\rangle = \frac{e^2 d^2\omega^4}{12\pi\varepsilon_0 c^3}}$$

C'est l'énergie moyenne rayonnée par unité de temps par l'électron oscillant.

### Q7
> [!INDICATION]
> Calculer γ(t) à partir de z(t) = d cos(ωt) ; écrire P_L = K_e γ·γ et identifier K_e avec le résultat de Q6.

> [!INDICATION]
> Dimension : [K_e] = [puissance]/[accélération²]. Quelle unité SI en résulte ?

#### Solution
a) $\vec{\gamma} = -d\omega^2\cos(\omega t)\,\vec{e_z}$, donc $\vec{\gamma}\cdot\vec{\gamma} = d^2\omega^4\cos^2(\omega t)$ et :

$$\boxed{P_L = K_e\,\vec{\gamma}\cdot\vec{\gamma}}$$

b) Identification : $K_e\frac{d^2\omega^4}{2} = \frac{e^2d^2\omega^4}{12\pi\varepsilon_0c^3}$ :

$$\boxed{K_e = \frac{e^2}{6\pi\varepsilon_0 c^3} \approx 5{,}7\times10^{-54}\ \text{SI}}$$

Dimension $[K_e] = (ML^2T^{-3})/(L^2T^{-4}) = MT$ ; **unité SI : kg·s** (le sujet retient $K_e = 5{,}75\times10^{-54}$ SI).

> [!METHODE]
> Formule de Larmor : P = K_e γ² avec K_e = e²/(6πε₀c³). À connaître ; elle relie puissance rayonnée et accélération de la charge.

#### Compléments de cours — Partie I (dipôle rayonnant)

**Structure du champ lointain d'un dipôle oscillant.** Le champ électrique lointain d'un dipôle $\vec{p}(t) = -e\,\vec{OP}(t)$ est transverse ($\vec{E}\perp\vec{e_r}$), en $1/r$, et s'annule dans l'axe du dipôle (facteur $\sin\theta$) ; le champ magnétique associé est $\vec{B} = \frac{1}{c}\vec{e_r}\wedge\vec{E}$.

**Bilan de puissance.** Le flux du vecteur de Poynting à travers une grande sphère donne la puissance rayonnée ; pour un mouvement harmonique, la moyenne $\langle P_L\rangle = K_e\langle\gamma^2\rangle$ avec $K_e = \frac{e^2}{6\pi\varepsilon_0c^3}$ (unité kg·s) — formule de Larmor. La puissance rayonnée varie en $\omega^4$ : un dipôle rayonne d'autant plus que la fréquence est élevée.

## Partie II — Mise en évidence d'une résonance de puissance

Cette partie introduit la **force de réaction de rayonnement** $\vec{f}_{ray} = K_e\frac{d\vec{\gamma}}{dt}$ (le champ rayonné réagit sur la charge qui l'a émis), étudie l'oscillateur libre amorti par rayonnement, le modèle de Thomson de l'atome, puis le régime forcé et la résonance de puissance. **Rappel de cours** : équation d'un oscillateur harmonique amorti ; en notation complexe $z = \mathrm{Re}(\underline{z}e^{i\omega t})$, dériver revient à multiplier par $i\omega$ ; moyenne de $\cos^2$ = 1/2 ; pour un oscillateur forcé, la résonance est en $\omega_0$ et la largeur à mi-hauteur vaut $\Delta\omega = \omega_0/Q$.

### Q8
> [!INDICATION]
> La puissance d'une force f est f·v ; ici v = γ et f = K_e dγ/dt. Que devient K_e γ·(dγ/dt) ?

> [!INDICATION]
> Pour z = d cos(ωt) ez, calculer γ puis dγ/dt, et moyenner sin(ωt)cos(ωt) sur une période.

#### Solution
a) $P_{ray} = \vec{f}_{ray}\cdot\vec{\gamma} = K_e\vec{\gamma}\cdot\frac{d\vec{\gamma}}{dt} = \frac{K_e}{2}\frac{d(\vec{\gamma}\cdot\vec{\gamma})}{dt}$.

b) $\vec{\gamma} = -d\omega^2\cos(\omega t)\vec{e_z}$, $\frac{d\vec{\gamma}}{dt} = d\omega^3\sin(\omega t)\vec{e_z}$ :

$$P_{ray}(t) = -\frac{K_e d^2\omega^5}{2}\sin(2\omega t)$$

$$\boxed{\langle P_{ray}\rangle = 0}$$

> [!PIEGE]
> Ne pas conclure que la réaction de rayonnement ne travaille jamais : sur un cycle elle a un effet nul en moyenne, mais elle amortit les oscillations libres (Q9–Q11) via le terme en dérivée temporelle.

### Q9
> [!INDICATION]
> PFD sur l'électron : somme des forces = m_e γ. Quelles forces ? (rappel élastique, réaction de rayonnement). Attention γ = z̈ et dγ/dt = z⃛.

#### Solution
$$m_e\ddot{z} = -m_e\omega_0^2 z + K_e\dddot{z}$$

$$\boxed{m_e\ddot{z} - K_e\dddot{z} + m_e\omega_0^2 z = 0}$$

### Q10
> [!INDICATION]
> Poser z = e^{iΩt} : chaque dérivée temporelle multiplie par iΩ. Écrire l'équation algébrique liant Ω, ω₀ et τ = K_e/m_e.

> [!INDICATION]
> Pour τω₀ ≪ 1, chercher Ω = ±ω₀ + i/(2τ₀) : à quelle condition sur τ₀ l'équation est-elle satisfaite ?

#### Solution
$-m_e\Omega^2 = -m_e\omega_0^2 - iK_e\Omega^3$ :

$$\boxed{\Omega^2 - \omega_0^2 = i\tau\Omega^3 \qquad\text{avec}\qquad \tau = \frac{K_e}{m_e}}$$

Avec $\Omega \simeq \pm\omega_0 + \frac{i}{2\tau_0}$ et $\tau_0\omega_0 \ll 1$, la condition est $\frac{1}{\tau_0} = \tau\omega_0^2$ : les solutions sont $\Omega = \pm\omega_0 + \frac{i}{2\tau_0}$ (partie imaginaire positive = amortissement, puisque $z \propto e^{i\Omega t}$).

### Q11
> [!INDICATION]
> Relire la condition trouvée en Q10 : 1/τ₀ = τω₀². Que représente τ₀ pour l'amplitude (e^{−t/2τ₀}) et l'énergie (e^{−t/τ₀}) ?

#### Solution
$$\boxed{\frac{1}{\tau_0} = \tau\omega_0^2 = \frac{K_e\omega_0^2}{m_e}}$$

$\tau_0$ est le **temps d'amortissement (durée de vie) de l'oscillation libre par rayonnement** : amplitude en $e^{-t/(2\tau_0)}$, énergie en $e^{-t/\tau_0}$, avec $\tau_0\omega_0 \gg 1$.

### Q12
> [!INDICATION]
> Énoncer le théorème de Gauss. Pour r < a₀, quelle est la charge intérieure à une sphère de rayon r (distribution uniforme) ?

> [!INDICATION]
> Par symétrie sphérique, E(r)4πr² = Q_int/ε₀. Exprimer le résultat avec OP.

#### Solution
**Théorème de Gauss** : $\oiint_{\mathcal{S}}\vec{E}\cdot d\vec{S} = \dfrac{Q_{int}}{\varepsilon_0}$. Pour $r = OP < a_0$ : $Q_{int} = e(r/a_0)^3$, d'où :

$$\boxed{\vec{E}(P) = \frac{e}{4\pi\varepsilon_0 a_0^3}\,\vec{OP}}$$

(champ radial, linéaire en r).

### Q13
> [!INDICATION]
> La force sur l'électron (charge −e) est −eE ; l'identifier à −m_eω₀² OP.

> [!INDICATION]
> Application numérique : e²/(4πε₀) = αħc ≈ 2,30×10⁻²⁸ J·m. Convertir ω₀ en longueur d'onde λ = 2πc/ω₀, puis situer le domaine spectral.

#### Solution
a) $\vec{F} = -e\vec{E} = -\frac{e^2}{4\pi\varepsilon_0 a_0^3}\vec{OP}$ :

$$\boxed{\omega_0^2 = \frac{e^2}{4\pi\varepsilon_0 m_e a_0^3}}$$

b) $\omega_0 \approx 4{,}1\times10^{16}$ rad/s (on peut aussi écrire $\omega_0 = 2R_Y/\hbar$) :

$$\lambda = \frac{2\pi c}{\omega_0} \approx 46\ \text{nm}$$

**Commentaire** : la résonance du modèle de Thomson tombe dans l'**ultraviolet** ; le modèle classique ne reproduit pas les raies visibles de Balmer (il manque la quantification).

> [!PIEGE]
> 46 nm n'est pas dans le visible : ne pas conclure que le modèle « marche » ; c'est un échec du modèle classique.

### Q14
> [!INDICATION]
> Ajouter au PFD de Q9 la force −eE₀cos(ωt) ez. En complexe, remplacer d/dt par iω.

> [!INDICATION]
> Isoler ż, puis γ = −ω²z : le dénominateur fait apparaître (ω₀²−ω²) + iτω³.

#### Solution
a) $m_e\ddot{z} = -m_e\omega_0^2 z + K_e\dddot{z} - eE_0\cos(\omega t)$.

b) $-m_e\omega^2\underline{z} = -m_e\omega_0^2\underline{z} - iK_e\omega^3\underline{z} - eE_0$ :

$$\underline{z} = -\frac{eE_0/m_e}{(\omega_0^2-\omega^2) + i\tau\omega^3}$$

$$\underline{\gamma} = -\omega^2\underline{z} = \frac{eE_0\omega^2/m_e}{(\omega_0^2-\omega^2) + i\tau\omega^3}$$

$$\vec{\gamma}(t) = \mathrm{Re}\big(\underline{\gamma}\,e^{i\omega t}\big)$$

### Q15
> [!INDICATION]
> P = <P_L> = (K_e/2)|γ̲|² (moyenne de cos²). Porter |γ̲|² au carré.

> [!INDICATION]
> En ω = ω₀, le terme (ω₀²−ω²) s'annule. Pour ω ≪ ω₀ et ω ≫ ω₀, quel terme du dénominateur domine ? Et en ω = 0, ω → ∞ ?

#### Solution
a) $P = \frac{K_e}{2}|\underline{\gamma}|^2$ :

$$\boxed{P(\omega) = \frac{K_e}{2}\left(\frac{eE_0}{m_e}\right)^{2}\frac{\omega^4}{(\omega_0^2-\omega^2)^2 + \tau^2\omega^6}}$$

b) $P_0 = P(\omega_0)$ :

$$\boxed{P_0 = \frac{K_e e^2 E_0^2}{2m_e^2\tau^2\omega_0^2}}$$

Pour $\omega \ll \omega_0$ : $P \propto \omega^4$ (croissance type Rayleigh) ; pour $\omega \gg \omega_0$ : $P \simeq \frac{K_e}{2}\left(\frac{eE_0}{m_e}\right)^2\frac{1}{\tau^2\omega^2} \to 0$ ; $P(0) = 0$ et $P(\infty) = 0$. Résonance aiguë en $\omega_0$.

### Q16
> [!INDICATION]
> Le maximum de g(ω) = [1 + ((ω₀²−ω²)/(τω₀³))²]⁻¹ est atteint quand le carré s'annule. La mi-hauteur g = 1/2 est atteinte quand le carré vaut 1.

> [!INDICATION]
> Au voisinage de ω₀, ω₀²−ω² ≈ 2ω₀(ω₀−ω). En déduire Δω = ω₂−ω₁ et Q = ω₀/Δω. Application numérique avec τ = K_e/m_e et ω₀ optique ≈ 4×10¹⁵ rad/s.

#### Solution
a) $\omega_{res} = \omega_0$ ; mi-hauteur : $|\omega_0^2-\omega^2| = \tau\omega_0^3$, d'où $|\omega_0-\omega| = \frac{\tau\omega_0^2}{2}$ :

$$\boxed{\Delta\omega = \tau\omega_0^2, \qquad Q = \frac{\omega_0}{\Delta\omega} = \frac{1}{\tau\omega_0}}$$

b) $\tau = K_e/m_e \simeq 6{,}3\times10^{-24}$ s, $\omega_0 \simeq 4{,}0\times10^{15}$ rad/s (optique) :

$$\Delta\omega = \tau\omega_0^2 \approx 1{,}0\times10^{8}\ \text{rad/s} \quad (\Delta f \approx 16\ \text{MHz})$$

$$\boxed{Q \approx 4{,}0\times10^{7}}$$

> [!METHODE]
> Facteur de qualité d'une résonance : Q = ω₀/Δω = 1/(τω₀) ici. Une résonance est « aiguë » quand τω₀ ≪ 1.

#### Compléments de cours — Partie II (réaction de rayonnement, résonance)

**Force de réaction de rayonnement (forme scalaire d'Abraham-Lorentz).** Une charge accélérée rayonne ; le champ émis réagit sur elle : $\vec{f}_{ray} = K_e\frac{d\vec{\gamma}}{dt}$ avec $K_e = \frac{e^2}{6\pi\varepsilon_0c^3}$. Sa puissance $K_e\vec{\gamma}\cdot\frac{d\vec{\gamma}}{dt} = \frac{K_e}{2}\frac{d\gamma^2}{dt}$ a une moyenne nulle sur un mouvement périodique : elle ne fait que redistribuer l'énergie au cours du cycle, mais elle amortit l'oscillation libre.

**Oscillateur amorti par rayonnement.** $m_e\ddot{z} - K_e\dddot{z} + m_e\omega_0^2 z = 0$ ; en complexe, $\Omega^2 - \omega_0^2 = i\tau\Omega^3$ avec $\tau = K_e/m_e$ (quelques 10⁻²⁴ s). Pour $\tau\omega_0 \ll 1$ : $\Omega \simeq \pm\omega_0 + \frac{i}{2\tau_0}$, $\frac{1}{\tau_0} = \tau\omega_0^2$ — amplitude amortie en $e^{-t/2\tau_0}$.

**Modèle de Thomson.** Proton = boule uniforme de rayon $a_0$ ; pour $r < a_0$, Gauss donne $\vec{E} = \frac{e}{4\pi\varepsilon_0a_0^3}\vec{r}$, d'où $\omega_0^2 = \frac{e^2}{4\pi\varepsilon_0 m_e a_0^3} = \left(\frac{2R_Y}{\hbar}\right)^2$ : résonance à $\lambda \approx 46$ nm (UV) — le modèle classique échoue sur le spectre visible.

**Régime forcé et résonance de puissance.** $\underline{\gamma} = \frac{eE_0\omega^2/m_e}{(\omega_0^2-\omega^2)+i\tau\omega^3}$ ; $P = \frac{K_e}{2}|\underline{\gamma}|^2$ présente un maximum aigu en $\omega_0$ (P(0) = P(∞) = 0), de largeur $\Delta\omega = \tau\omega_0^2$ et de facteur de qualité $Q = 1/(\tau\omega_0) \approx 4\times10^7$ dans l'optique.

## Partie III — Étude de la résonance (Informatique Pour Tous)

Partie courte et guidée : on trace la fonction g(ω) au voisinage de ω₀, puis on cherche les pulsations de mi-hauteur par dichotomie et par Newton. **Rappel de cours** : dichotomie = couper en deux un intervalle où f change de signe (sûr mais lent) ; Newton = itérer $x_{n+1} = x_n - f(x_n)/f'(x_n)$ (rapide, exige une bonne valeur initiale et la dérivée). Valeurs : $\tau = 6{,}3\times10^{-24}$ s, $\omega_0 = 4{,}0\times10^{15}$ rad/s.

### Q17
> [!INDICATION]
> Lire le programme : que vaut n, et combien de points contient la liste X ? Sur quelle plage a..b le tracé est-il fait ?

> [!INDICATION]
> Comparer la demi-largeur de la fenêtre (10⁸) à la demi-bande passante Δω/2 de la Q16b (≈ 5×10⁷) : la mi-hauteur est-elle visible ?

#### Solution
a) `n` = nombre de points de la discrétisation de $[a,b]$ (ici $n = 10\,000$).

b) Tracé pour $\omega \in [4\times10^{15}-10^{8},\ 4\times10^{15}+10^{8}]$ rad/s (fenêtre de $2\times10^{8}$ rad/s centrée sur $\omega_0$).

c) $\Delta\omega \simeq 1{,}0\times10^{8}$ rad/s : les mi-hauteurs ($\omega_0 \pm 5\times10^7$) sont dans la fenêtre, où g ≈ 0,2 aux bords. **Oui**, on visualise la largeur à mi-hauteur.

d) `X` = liste des $n = 10\,000$ abscisses régulièrement espacées entre a et b : $X[k] = a + (b-a)\frac{k}{n-1}$.

> [!PIEGE]
> `range(n)` et `k/(n-1)` : sans le −1 au dénominateur, le dernier point dépasserait b.

### Q18
> [!INDICATION]
> h(ω) s'annule exactement aux pulsations de mi-hauteur : poser h(ω) = g(ω) − 1/2.

> [!INDICATION]
> Les lignes `if f(a)*f(b)>0: return None` servent à quoi (théorème des valeurs intermédiaires) ? La boucle s'arrête quand |v−u| ≤ 2ε : quelle précision sur le résultat ?

#### Solution
a) $h(\omega) = \frac{1}{1+\left(\frac{\omega_0^2-\omega^2}{\tau\omega_0^3}\right)^2} - \frac{1}{2}$.

b) Test de changement de signe de f sur $[a,b]$ : si $f(a)f(b) > 0$, f continue ne change pas de signe, la dichotomie ne démarre pas (renvoi `None`).

c) Arrêt quand $|v-u| \le 2\varepsilon$ avec $\varepsilon = 10^6$, résultat $(u+v)/2$ à moins de $\varepsilon$ de la racine :

$$\boxed{\text{précision } 10^{6}\ \text{rad/s} \ (\text{relative } \approx 2{,}5\times10^{-10})}$$

d) $\Delta\omega = \texttt{max}-\texttt{min} = 101562500$ :

$$\boxed{\Delta\omega \approx 1{,}016\times10^{8}\ \text{rad/s}, \qquad Q = \frac{\omega_0}{\Delta\omega} \approx 3{,}9\times10^{7}}$$

### Q19
> [!INDICATION]
> Dans methode_newton(f, d, x, ...), à quoi sert le paramètre d ? Quelle formule de récurrence cela exige-t-il ?

> [!INDICATION]
> expressionA : écrire la dérivée de g(x) = (1+u²)⁻¹ avec u = (ω₀²−x²)/(τω₀³). expressionB : quelle instruction met à jour x dans la boucle ?

#### Solution
a) `d` est la **dérivée f'** de f, pour l'itération $x_1 = x - f(x)/f'(x)$.

b) Avec $u' = -\frac{2x}{\tau\omega_0^3}$, $g' = -\frac{2uu'}{(1+u^2)^2}$ :

```python
def inconnue(x):
    omega_0 = 4*10**15
    tau = 6.3*10**(-24)
    return 4*x*(omega_0**2 - x**2)/((tau*omega_0**3)**2*(1 + ((omega_0**2 - x**2)/(tau*omega_0**3))**2)**2)
```

c) `expressionB` = `x = x1` :

```python
def methode_newton(f, d, x, epsilon = 10**(6)) :
    dif = 2 * epsilon
    while dif > epsilon :
        x1 = x - f(x) / d(x)
        dif = abs(x1 - x)
        x = x1
    return x
```

> [!METHODE]
> Dichotomie : sûre, précision ε fixée ; Newton : convergence quadratique près de la racine, mais exige f' et une bonne valeur de départ. Ici les deux donnent les mêmes pulsations de coupure.

#### Compléments de cours — Partie III (résolution numérique)

**Dichotomie.** Si f est continue et change de signe sur $[a,b]$, elle s'annule au moins une fois sur l'intervalle (TVI) ; on coupe en deux et on garde le sous-intervalle où le signe change. Précision garantie ε en $\log_2((b-a)/\varepsilon)$ itérations.

**Méthode de Newton.** $x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)}$ : la tangente à la courbe coupe l'axe des abscisses plus près de la racine. Convergence rapide (quadratique) si le départ est bon ; ici on part de $\omega_0 \pm 10^8$, proche des racines.

**Application.** Les deux méthodes retrouvent $\omega_{1,2} \approx \omega_0 \mp 5{,}08\times10^7$ rad/s, soit $\Delta\omega \approx 1{,}016\times10^8$ rad/s et $Q \approx 3{,}9\times10^7$, cohérent avec $\tau\omega_0^2 \approx 1{,}008\times10^8$ rad/s.

## Partie IV — Déplacement de Lamb des niveaux d'énergie de l'électron dans l'atome d'hydrogène

Cette partie justifie le décalage de Lamb par les **fluctuations quantiques du vide** (calcul semi-classique en ordres de grandeur), puis décrit les niveaux fins de l'hydrogène (Dirac, Lamb, structure fine, Zeeman), l'expérience de 1947, et termine par un bilan énergétique dans le modèle de Bohr. **Rappel de cours** : énergie moyenne d'un oscillateur harmonique quantique $\hbar\omega/2$ ; densité d'énergie électromagnétique $\frac{\varepsilon_0}{2}E^2 + \frac{1}{2\mu_0}B^2$ ; en ordre de grandeur $\frac{d}{dt} \sim \omega$ en régime forcé de pulsation $\omega$ ; modèle de Bohr : $r_n = n^2a_0$, $\varepsilon_n = -R_Y/n^2$, $v_n = \alpha c/n$.

### Q20
> [!INDICATION]
> Onde plane progressive selon +x, polarisée selon ez : E = E₀cos(ωt−kx)ez. B est tel que E∧B soit selon +x et B = E/c : quelle direction ?

> [!INDICATION]
> Moyennes : <cos²> = 1/2 ; comparer <u_E> = ε₀E₀²/4 et <u_B> = E₀²/(4μ₀c²) avec ε₀μ₀c² = 1.

#### Solution
$$\vec{E} = E_0\cos(\omega t - kx)\,\vec{e_z}, \qquad k = \frac{\omega}{c}$$

$$\boxed{\vec{B} = -\frac{E_0}{c}\cos(\omega t - kx)\,\vec{e_y}, \qquad B_0 = \frac{E_0}{c}}$$

$$\langle u_E\rangle = \frac{\varepsilon_0 E_0^2}{4}, \qquad \langle u_B\rangle = \frac{E_0^2}{4\mu_0 c^2} = \frac{\varepsilon_0 E_0^2}{4}$$

$$\boxed{\langle u_{em}\rangle = \frac{\varepsilon_0 E_0^2}{2}}$$

> [!PIEGE]
> Le signe de B : c'est E ∧ B (et non B ∧ E) qui donne la direction de propagation +x ; d'où le −e_y.

### Q21
> [!INDICATION]
> Écrire l'énergie moyenne du mode (oscillateur harmonique quantique : ħω/2) = <u_em> V, avec <u_em> = ε₀δE²/2. Isoler δE.

#### Solution
$$\frac{\varepsilon_0}{2}\delta E^2 V = \frac{\hbar\omega}{2}$$

$$\boxed{\delta E = \sqrt{\frac{\hbar\omega}{\varepsilon_0 V}}}$$

> [!METHODE]
> Ordre de grandeur fondamental : l'amplitude du champ fluctuant du vide dans un volume V vaut δE ~ √(ħω/(ε₀V)) — point de départ du calcul du Lamb shift.

### Q22
> [!INDICATION]
> PFD : m_e dv/dt = e δE ; en ordre de grandeur d/dt ~ ω, d'où δv = eδE/(m_eω). Puis δE_c = ½m_e δv².

#### Solution
$$m_e\omega\,\delta v = e\,\delta E \ \Rightarrow\ \boxed{\delta v = \frac{e\,\delta E}{m_e\omega}}$$

$$\delta E_c = \frac{1}{2}m_e\delta v^2 = \frac{e^2\delta E^2}{2m_e\omega^2}$$

$$\boxed{\delta E_c = \frac{e^2\hbar}{2m_e\varepsilon_0 V\omega}}$$

### Q23
> [!INDICATION]
> P_ray ~ K_e γ (dγ/dt) ~ K_e ω γ² avec γ ~ ω δv. Exprimer P_ray avec K_e = m_e/(τ₀ω²), puis Δt = δE_c/P_ray.

#### Solution
$$P_{ray} \sim K_e\omega^3\delta v^2 = \frac{K_e e^2\hbar\omega^2}{m_e^2\varepsilon_0 V} = \frac{e^2\hbar}{m_e\varepsilon_0 V\tau_0}$$

$$\Delta t = \frac{\delta E_c}{P_{ray}} = \frac{e^2\hbar}{2m_e\varepsilon_0 V\omega}\times\frac{m_e\varepsilon_0 V\tau_0}{e^2\hbar}$$

$$\boxed{\Delta t = \frac{\tau_0}{2\omega} \ll \tau_0}$$

La fluctuation d'énergie cinétique est compensée par le rayonnement sur une durée très inférieure à $\tau_0$.

### Q24
> [!INDICATION]
> δE_c,tot est la moyenne de δE_c(ω) sur la bande [ω₋, ω₊] : intégrer δE_c(ω) = e²ħ/(2m_eε₀Vω) de ω₋ à ω₊ et diviser par (ω₊−ω₋).

#### Solution
$$\boxed{\delta E_{c,tot} = \frac{e^2\hbar}{2m_e\varepsilon_0 V(\omega_+-\omega_-)}\int_{\omega_-}^{\omega_+}\frac{d\omega}{\omega} = \frac{e^2\hbar}{2m_e\varepsilon_0 V(\omega_+-\omega_-)}\ln\frac{\omega_+}{\omega_-}}$$

### Q25
> [!INDICATION]
> Avec ħω₋ = 20 R_Y = 10 m_ec²α² et ħω₊ = m_ec², calculer ω₊/ω₋. Comme ω₊ ≫ ω₋, remplacer (ω₊−ω₋) par ω₊.

> [!INDICATION]
> Application numérique avec V = (4a₀)³ et ω₊ = m_ec²/ħ ; exprimer le résultat sous la forme h × C : dans quelle unité s'exprime C ?

#### Solution
a) $\frac{\omega_+}{\omega_-} = \frac{1}{10\alpha^2} \approx 1{,}9\times10^{3} \gg 1$ :

$$\boxed{\delta E_{c,tot} \simeq \frac{e^2\hbar}{2m_e\varepsilon_0 V\omega_+}\ln\frac{1}{10\alpha^2}}$$

b) $V = 64a_0^3 \approx 9{,}47\times10^{-30}$ m³, $\omega_+ \approx 7{,}8\times10^{20}$ rad/s, $\ln\frac{1}{10\alpha^2} \approx 7{,}54$ :

$$\delta E_{c,tot} \approx 1{,}7\times10^{-22}\ \text{J} = h\times C$$

$$\boxed{C \approx 2{,}6\times10^{11}\ \text{Hz} \ (\approx 257\ \text{GHz}, \ \approx 1{,}1\ \text{meV})}$$

La constante s'exprime comme une **fréquence**, en hertz.

c) Valeur expérimentale : 1 058 MHz. Le modèle donne ≈ 2,6×10¹¹ Hz, soit ≈ 240 fois plus. **Commentaire** : modèle trop grossier (pas de densité de modes du vide ∝ ω², pas de pondération par |ψ(0)|²). L'amélioration consiste à mener le calcul d'électrodynamique quantique (Bethe), qui retrouve 1 058 MHz.

> [!PIEGE]
> Ne pas confondre fréquence (Hz) et énergie : δE = hν, la « constante » C de la forme δE = h×C n'a de sens que comme une fréquence.

### Q26
> [!INDICATION]
> δE_tot ∝ |ψ(0)|² : quelles orbitales ont une probabilité de présence non nulle à l'origine (figure 2) ?

> [!INDICATION]
> Convertir 1 058 MHz en eV (1 eV ≈ h × 2,42×10¹⁴ Hz) et comparer à 10,2 eV (2p→1s). Pour (c) : v_2s = αc/2. Pour (d) : λ = hc/10,2 eV (hc ≈ 1 240 eV·nm).

#### Solution
a) Seules les orbitales **ns** ont $|\psi(0)|^2 \neq 0$ :

$$\boxed{\text{le déplacement de Lamb ne concerne que les niveaux } ns}$$

b) $\Delta E = h\times1058\ \text{MHz} \approx 7{,}0\times10^{-25}$ J $\approx 4{,}4\times10^{-6}$ eV ; la transition 2p→1s vaut 10,2 eV ; rapport $\approx 4{,}3\times10^{-7}$ : le Lamb shift vaut environ $10^{-7}$ de l'énergie de la raie Lyman-α.

c) $v_{2s}/c = \alpha/2 \approx 3{,}6\times10^{-3} \ll 1$ : l'électron 2s est **non relativiste**. Mais les corrections relativistes (Dirac) et spin-orbite sont d'ordre $\alpha^2$ (~10⁻⁴ eV), mille fois plus grandes que le Lamb shift (~10⁻⁶ eV) : il faut les inclure pour discuter le niveau 2s (elles lèvent la dégénérescence 2s/2p).

d) $\lambda = \frac{hc}{10{,}2\ \text{eV}} = \frac{1\,240\ \text{eV·nm}}{10{,}2\ \text{eV}}$ :

$$\boxed{\lambda \approx 121{,}6\ \text{nm} \quad\text{domaine : UV}}$$

### Q27
> [!INDICATION]
> λ = hc/Δ avec Δ = 4,5×10⁻⁵ eV (hc ≈ 1 240 eV·nm, convertir en mètres). Domaine spectral d'une onde de quelques cm ?

> [!INDICATION]
> Conséquence : la raie 2p→1s est composée de deux transitions (2p₁/₂ et 2p₃/₂ vers 1s₁/₂), séparées de Δν = Δ/h ≈ 10,9 GHz.

#### Solution
$$\lambda = \frac{hc}{\Delta} \approx \frac{1\,240\ \text{eV·nm}}{4{,}5\times10^{-5}\ \text{eV}} = 2{,}76\times10^{7}\ \text{nm} = 2{,}76\times10^{-2}\ \text{m}$$

$$\boxed{\lambda \approx 2{,}8\ \text{cm} \quad\text{domaine : micro-ondes} \quad (\Delta\nu \approx 10{,}9\ \text{GHz})}$$

**Conséquence** : la raie Lyman-α est un **doublet de structure fine** (2p₁/₂→1s₁/₂ et 2p₃/₂→1s₁/₂), séparé d'environ 10,9 GHz — invisible à basse résolution.

### Q28
> [!INDICATION]
> Figure 3 = modèle de Bohr : quelles orbitales pour n = 2 ? La transition indiquée 10,2 eV va vers 1s : λ = hc/10,2 eV, domaine ?

#### Solution
Figure image non lisible, réponse déductible : orbitales **2s et 2p** (dégénérées en n = 2 dans le modèle de Bohr) ; transition 2→1 à 10,2 eV :

$$\boxed{\lambda \approx 121{,}6\ \text{nm}, \qquad \text{domaine : UV}}$$

### Q29
> [!INDICATION]
> Figure 4 = niveaux n = 2 avec Dirac + Lamb + structure fine : trois sous-niveaux 2p₃/₂ (haut), 2s₁/₂ (Lamb : +δE_tot au-dessus de 2p₁/₂), 2p₁/₂ (bas). Quelles transitions entre eux, quelles longueurs d'onde (1058 MHz, Δ = 4,5×10⁻⁵ eV) ?

#### Solution
Figure image non lisible ; valeurs déduites de Q26–Q27. Sous-niveaux de n = 2 : **2p₃/₂**, **2s₁/₂**, **2p₁/₂**. Transitions entre sous-niveaux (toutes en micro-ondes) :

- 2s₁/₂ → 2p₁/₂ : ν = 1 058 MHz, $\lambda = c/\nu \approx 28$ cm ;
- 2p₃/₂ → 2p₁/₂ : $\lambda \approx 2{,}8$ cm (Q27) ;
- 2p₃/₂ → 2s₁/₂ : $\Delta - \delta E_{tot} \approx 4{,}1\times10^{-5}$ eV, $\lambda \approx 3{,}0$ cm.

Transitions vers 1s₁/₂ (Lyman-α) : $\lambda \approx 121{,}6$ nm, domaine **UV**.

### Q30
> [!INDICATION]
> Écrire les énergies des sous-niveaux Zeeman : 2s₁/₂ à δE_tot ± μ_B B ; 2p₁/₂ à ±(1/3)μ_B B ; 2p₃/₂ à Δ + m_j(4/3)μ_B B. Lire les deux écarts pointillés sur ce schéma.

#### Solution
Schéma (figure image non lisible, niveaux déduits de l'énoncé) avec $E(2p_{1/2})=0$, $E(2s_{1/2}) = \delta E_{tot}$, $E(2p_{3/2}) = \Delta$ :

- 2s₁/₂ : $\delta E_{tot} \pm \mu_B B_{ext}$ (séparation $2\mu_B B_{ext}$) ;
- 2p₁/₂ : $\pm\frac{1}{3}\mu_B B_{ext}$ (séparation $\frac{2}{3}\mu_B B_{ext}$) ;
- 2p₃/₂ : $\Delta \pm 2\mu_B B_{ext}$ et $\Delta \pm \frac{2}{3}\mu_B B_{ext}$ (séparation adjacente $\frac{4}{3}\mu_B B_{ext}$).

Les deux écarts pointillés, par exemple entre sous-niveaux supérieurs de 2p₃/₂ et de 2s₁/₂, et entre les deux sous-niveaux de 2s₁/₂ :

$$\boxed{\Delta - \delta E_{tot} + \mu_B B_{ext} \qquad\text{et}\qquad 2\mu_B B_{ext}}$$

### Q31
> [!INDICATION]
> Relire le document : rôle du champ magnétique (lever la dégénérescence Zeeman, balayer les sous-niveaux), du champ micro-ondes (transitions 2s₁/₂ → 2p résonantes), du détecteur (courant d'électrons éjectés de la cible par les seuls atomes 2s métastables).

#### Solution
- **Champ magnétique** : il lève la dégénérescence des sous-niveaux Zeeman ; connaissant exactement les déplacements Zeeman, faire varier B fait coïncider un sous-niveau de 2s₁/₂ avec un sous-niveau de 2p, ce qui donne accès à l'écart 2s–2p (le Lamb shift).
- **Champ micro-ondes** : il induit les transitions résonantes 2s₁/₂ → 2p₁/₂, 2p₃/₂ (écart ~GHz). 2s est métastable (E1 interdit vers 1s), 2p a une durée de vie ~10⁻⁹ s.
- **Paramètres variables** : la fréquence micro-ondes et le champ magnétique $B_{ext}$.
- **Courant détecté** : seuls les atomes encore en 2s₁/₂ éjectent des électrons de la cible de tungstène (recueillis = courant). À la résonance, les atomes 2s passent en 2p et se désexcitent avant la cible : le courant **baisse** (variation ~10⁻¹⁴ A). Le courant mesure la population de 2s métastables.

### Q32
> [!INDICATION]
> Mouvement circulaire uniforme : la force électrostatique est centripète, m_ev²/ρ = e²/(4πε₀ρ²). En déduire v², l'accélération, E_p, E_c, E.

#### Solution
a) $v^2 = \frac{e^2}{4\pi\varepsilon_0 m_e\rho}$ :

$$\boxed{\lVert\vec{\gamma}\rVert = \frac{v^2}{\rho} = \frac{e^2}{4\pi\varepsilon_0 m_e\rho^2}}$$

b) $E_p = -\frac{e^2}{4\pi\varepsilon_0\rho}$ ; $E_c = \frac{1}{2}m_ev^2 = \frac{e^2}{8\pi\varepsilon_0\rho}$ ; $E = -\frac{e^2}{8\pi\varepsilon_0\rho} = \frac{E_p}{2} = -E_c$.

> [!METHODE]
> Théorème du viriel pour la force en 1/r² : E = E_p/2 = −E_c, valable pour toute orbite képlérienne circulaire.

### Q33
> [!INDICATION]
> Le bilan donné est dE/dt = −P_L : la perte d'énergie mécanique égale la puissance rayonnée K_eγ². Identifier E(ρ) et γ(ρ) (Q32).

> [!INDICATION]
> En déduire ρ²dρ/dt = −const, donc d(ρ³)/dt linéaire. Temps de passage de ρ_n à ρ_{n−1} : Δt ∝ ρ_n³ − ρ_{n−1}³. Application n = 2 avec K_e = 5,75×10⁻⁵⁴ SI.

#### Solution
a) **Bilan d'énergie avec perte par rayonnement** : $\frac{d}{dt}\left(-\frac{e^2}{8\pi\varepsilon_0\rho}\right) = -K_e\left(\frac{e^2}{4\pi\varepsilon_0 m_e\rho^2}\right)^2$ — l'électron rayonne, perd de l'énergie, son rayon diminue.

b) $\rho^2\frac{d\rho}{dt} = -\frac{K_e e^2}{2\pi\varepsilon_0 m_e^2}$, soit :

$$\boxed{\frac{d(\rho^3)}{dt} = -\frac{3K_e e^2}{2\pi\varepsilon_0 m_e^2}}$$

c) $\rho^3$ décroît linéairement :

$$\boxed{\Delta t = \frac{2\pi\varepsilon_0 m_e^2 a_0^3}{3K_e e^2}\left(n^6 - (n-1)^6\right)}$$

d) Pour n = 2 ($2^6-1 = 63$) :

$$\Delta t \approx 63\times1{,}54\times10^{-11}\ \text{s} \approx 9{,}7\times10^{-10}\ \text{s}$$

$$\boxed{\Delta t \approx 1\ \text{ns}}$$

Cohérent avec la durée de vie ~10⁻⁹ s de l'état 2p indiquée dans le document.

#### Compléments de cours — Partie IV (fluctuations du vide et niveaux de l'hydrogène)

**Fluctuations du vide et déplacement de Lamb (ordre de grandeur).** Chaque mode du champ électromagnétique du vide se comporte comme un oscillateur harmonique quantique d'énergie moyenne $\hbar\omega/2$ ; dans un volume V, l'amplitude du champ fluctuant vaut $\delta E = \sqrt{\hbar\omega/(\varepsilon_0 V)}$. Le PFD donne $\delta v = e\delta E/(m_e\omega)$ et $\delta E_c = \frac{e^2\hbar}{2m_e\varepsilon_0V\omega}$. La réaction de rayonnement compense cette fluctuation en $\Delta t = \tau_0/(2\omega)$. En intégrant sur la bande $[\omega_-, \omega_+]$ ($\hbar\omega_- = 20R_Y$, $\hbar\omega_+ = m_ec^2$), on trouve $\delta E_{c,tot} = \frac{e^2\hbar}{2m_e\varepsilon_0V\omega_+}\ln\frac{1}{10\alpha^2} \approx h\times2{,}6\times10^{11}$ Hz — le modèle semi-classique surestime d'un facteur ~240 la valeur expérimentale (1 058 MHz pour 2s) ; le calcul QED complet (densité de modes × |ψ(0)|², calcul de Bethe) est nécessaire.

**Niveaux de l'hydrogène.** Bohr : $r_n = n^2a_0$, $\varepsilon_n = -R_Y/n^2$, Lyman-α (2→1) à 10,2 eV, λ ≈ 121,6 nm (UV). Dirac + QED : 2s₁/₂ rehaussé du Lamb shift (1 058 MHz ≈ 4,4 μeV) au-dessus de 2p₁/₂ ; structure fine : 2p₃/₂ − 2p₁/₂ = Δ ≈ 4,5×10⁻⁵ eV (photon de 2,8 cm, micro-ondes) ; la raie Lyman-α est donc un doublet de structure fine. Effet Zeeman : 2s₁/₂ → 2 sous-niveaux (±μ_B B), 2p₁/₂ → 2 (±(1/3)μ_B B), 2p₃/₂ → 4 (Δ ± 2μ_B B, Δ ± (2/3)μ_B B).

**Expérience de Lamb-Retherford (1947).** Atomes H préparés en 1s, excités en 2s₁/₂ métastable par faisceau d'électrons ; champ magnétique (dégénérescence Zeeman, balayage) + champ micro-ondes (transitions résonantes 2s→2p) ; les atomes 2s survivants éjectent des électrons de la cible de tungstène → courant détecté ; à la résonance, le courant baisse (les atomes sont passés en 2p, désexcités avant la cible). Variation mesurée ~10⁻¹⁴ A.

**Bilan énergétique semi-classique de Bohr.** $E(\rho) = -\frac{e^2}{8\pi\varepsilon_0\rho}$, $\frac{dE}{dt} = -K_e\gamma^2$ avec $\gamma = \frac{e^2}{4\pi\varepsilon_0 m_e\rho^2}$, d'où $\frac{d(\rho^3)}{dt} = -\frac{3K_e e^2}{2\pi\varepsilon_0 m_e^2}$ : désexcitation 2→1 en ≈ 1 ns, conforme à la durée de vie ~10⁻⁹ s de 2p.

## Bilan

**Méthodes à retenir** :

- **Électromagnétisme du rayonnement** : zone de rayonnement $r\gg\lambda$ ; $\vec{B}\perp$ au plan méridien ($\vec{B}\parallel\vec{e_\varphi}$) ; onde localement plane, $E = cB$ ; $\vec{\Pi} = \frac{1}{\mu_0}\vec{E}\wedge\vec{B}$ ; flux sur une sphère avec $\int\sin^3 = 4/3$ ; formule de Larmor $P_L = K_e\gamma^2$, $K_e = \frac{e^2}{6\pi\varepsilon_0c^3}$ (kg·s) (Q1–Q7).
- **Réaction de rayonnement et résonance** : $\vec{f}_{ray} = K_e\frac{d\vec{\gamma}}{dt}$ (moyenne nulle en régime périodique, mais amortissement en régime libre) ; $\Omega^2-\omega_0^2 = i\tau\Omega^3$, $\frac{1}{\tau_0} = \tau\omega_0^2$ ; régime forcé $\underline{\gamma} = \frac{eE_0\omega^2/m_e}{(\omega_0^2-\omega^2)+i\tau\omega^3}$ ; $P = \frac{K_e}{2}|\underline{\gamma}|^2$, résonance en $\omega_0$, $\Delta\omega = \tau\omega_0^2$, $Q = \frac{1}{\tau\omega_0} \approx 4\times10^7$ (Q8–Q16).
- **Oscillateur de Thomson** : Gauss à l'intérieur d'une boule chargée, $\omega_0^2 = \frac{e^2}{4\pi\varepsilon_0 m_e a_0^3}$, résonance UV à ≈ 46 nm (Q12–Q13).
- **Informatique** : tracé d'une fonction sur une fenêtre (n points réguliers) ; dichotomie (test de signe, précision ε) ; Newton (dérivée passée en argument, `x = x1`) ; résultats $\Delta\omega \approx 1{,}016\times10^{8}$ rad/s, $Q \approx 3{,}9\times10^7$ (Q17–Q19).
- **Fluctuations du vide** : $\delta E = \sqrt{\hbar\omega/(\varepsilon_0V)}$, $\delta E_c = \frac{e^2\hbar}{2m_e\varepsilon_0V\omega}$, $\delta E_{c,tot} = \frac{e^2\hbar}{2m_e\varepsilon_0V\omega_+}\ln\frac{1}{10\alpha^2} \approx h\times2{,}6\times10^{11}$ Hz (Q20–Q25).
- **Niveaux de l'hydrogène** : Lamb ne touche que les ns ; 1 058 MHz ≈ 4,4 μeV ≈ 10⁻⁷ de Lyman-α ; Lyman-α à 121,6 nm (UV) ; structure fine 2,8 cm (micro-ondes) ; Zeeman : 2, 2 et 4 sous-niveaux ; expérience de 1947 ; bilan de Bohr $\frac{d(\rho^3)}{dt} = -\frac{3K_ke^2}{2\pi\varepsilon_0m_e^2}$, 2→1 en ≈ 1 ns (Q26–Q33).

**Pré-requis à revoir** : structure de l'onde électromagnétique plane et vecteur de Poynting ; théorème de Gauss ; oscillateur harmonique (libre amorti, forcé, résonance) et notation complexe ; modèle de Bohr et niveaux de l'hydrogène ; éléments de physique quantique (oscillateur harmonique quantique, fonctions d'onde, états s) ; dichotomie et Newton en Python.

**Questions classiques transposables** : Q4–Q6 (flux de Poynting, Larmor), Q10–Q11 (amortissement par rayonnement), Q15–Q16 (courbe de résonance, Q), Q18–Q19 (dichotomie/Newton), Q21–Q25 (fluctuations du vide en ordres de grandeur), Q26–Q27 (conversions eV/nm/cm, domaines spectraux), Q32–Q33 (viriel et bilan radiatif de Bohr).

**Limites** : figures 1 à 5 non OCRisées — Q28–Q30 traités par les valeurs déductibles du texte et des questions précédentes (schémas de niveaux reconstruits par la physique : Bohr, Dirac + Lamb + structure fine, Zeeman), aucune valeur graphique inventée ; quelques formules de l'extraction textuelle reconstituées quand la physique l'imposait (Q10 : $\frac{1}{2\tau_0}$ ; Q16a : $\tau\omega_0 \ll 1$ ; Q33a : accélération en $1/\rho^2$) — voir la revue.
