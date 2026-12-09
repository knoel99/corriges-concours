# X-ENS PC — Physique B 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Physique B (code XEULS) du concours X-ENS, filière PC, session 2022 (mercredi 27 avril 2022, 08h00–12h00, 4 h, calculatrices non autorisées). Le sujet, « Étude de l'hélium superfluide métastable », comporte **32 questions** réparties en trois parties largement indépendantes :

- **Partie 1 — L'hélium liquide à basse température** (Q1–Q4) : premier principe et transition λ, diagramme de phase, écoulement parfait, critère quantique (longueur de de Broglie) ;
- **Partie 2 — États métastables de l'hélium liquide** (Q5–Q12) : nucléation d'une bulle et barrière d'énergie (sous-partie 2.1), probabilité de cavitation, pression de cavitation ; équation de van der Waals et pressions négatives (sous-partie 2.2), application à la sève des arbres ;
- **Partie 3 — Étude expérimentale des états métastables de l'hélium** (Q13–Q32) : onde acoustique focalisée (Q13), interférométrie de Jamin et mesure de ρ (sous-partie 3.1, Q14–Q19), diffusion Brillouin stimulée et mesure de la vitesse du son (sous-partie 3.2, Q20–Q32), remontée à l'équation d'état p(ρ).

Notions mobilisées : thermodynamique des transitions de phase et des états métastables, hydrostatique, optique géométrique et ondulatoire (interférences, faisceaux gaussiens), mécanique des ondes (acoustique, relations de dispersion, diffusion Brillouin), interaction lumière–matière (pression striction), physique quantique élémentaire.

**Limite de la source** : le sujet a été extrait en texte sans OCR des figures ; les figures 1 à 6 sont des images sans texte. Les grandeurs lisibles sur les axes (ρ ≃ 145 kg/m³ à T ≃ 1 K sur la figure 1(b), Tλ ≃ 2,17 K, v ≃ 200 m/s) et les descriptions données dans le texte sont utilisées ; pour le reste, la méthode est donnée et la réponse déductible du texte, la limite étant signalée dans la revue.

## Partie 1 — L'hélium liquide à basse température

### Q1
#### Solution
Premier principe appliqué à la masse m de liquide à pression constante (transformation monobare) : la chaleur reçue vaut δQ = m cp(T) dT. Avec la puissance de refroidissement constante Pth < 0 :

$$m\,c_p(T)\,\frac{dT}{dt} = P_{th}$$

$$\boxed{\frac{dT}{dt} = \frac{P_{th}}{m\,c_p(T)} < 0}$$

Allure de T(t) : courbe décroissante dont la pente locale est d'autant plus faible que cp(T) est grande ; la courbe présente donc un **ralentissement marqué au voisinage de Tλ ≃ 2,17 K** (pic de cp, figure 1(a)) et des tronçons quasi linéaires ailleurs.

### Q2
#### Solution
Diagramme (p, T) typique d'un corps pur en équilibre : trois courbes de coexistence — sublimation (solide–gaz), fusion (solide–liquide, quasi verticale) et vaporisation (liquide–gaz) — issues du **point triple**, la courbe de vaporisation s'arrêtant au **point critique C** ; les trois courbes délimitent les domaines solide, liquide et gaz.

Lors du refroidissement d'un système le long de sa ligne de coexistence liquide–gaz, le système reste sur cette courbe et la vapeur se condense progressivement en liquide (chaleur latente cédée) ; pour un corps pur usuel, on atteint ensuite le point triple, puis la phase solide.

Pour l'hélium (figure 2) : il n'y a **pas de point triple solide–liquide–gaz à basse pression** — la phase solide n'existe qu'au-dessus d'environ 25 bar, de sorte que la ligne de coexistence liquide–gaz descend jusqu'à T → 0 sans rencontrer de courbe de sublimation. Lors du refroidissement le long de cette ligne, à **Tλ ≃ 2,17 K**, le liquide subit la **transition λ** : passage continu de la phase He-I à la phase He-II (superfluide), **sans chaleur latente et sans discontinuité de la masse volumique** (figure 1(b)), mais avec un pic de cp (figure 1(a)).

### Q3
#### Solution
Caractéristiques d'un écoulement parfait (fluide de viscosité nulle) :

- pas de frottement interne, donc **pas de dissipation d'énergie** ;
- pas de condition d'adhérence aux parois (glissement) : pas de couche limite ;
- la dynamique est décrite par l'équation d'Euler, et le théorème de Bernoulli s'applique le long d'une ligne de courant ;
- théorème de Kelvin : la circulation du vecteur vitesse est conservée — un écoulement initialement irrotationnel le reste.

### Q4
#### Solution
À une distance interatomique a correspond un atome par volume a³, d'où :

$$a \simeq \left(\frac{m_{He}}{\rho}\right)^{1/3}$$

avec ρ ≃ 145 kg/m³ (figure 1(b) à T ≃ 1 K) et mHe ≃ 7×10⁻²⁷ kg :

$$a \simeq \left(\frac{7\times10^{-27}}{145}\right)^{1/3} \simeq 3{,}6\times10^{-10}\ \mathrm{m}$$

Longueur d'onde de de Broglie : Λ = h/p, avec l'énergie cinétique E_c = p²/(2mHe) de l'ordre de kB T (équipartition, E_c ≃ (3/2) kB T) :

$$\Lambda = \frac{h}{\sqrt{2\,m_{He}\,E_c}} \simeq \frac{h}{\sqrt{3\,m_{He}\,k_B\,T}}$$

**Dépendance en température : Λ ∝ T^(−1/2).**

Le fluide est quantique lorsque Λ ∼ a, soit à la température d'ordre :

$$T \sim \frac{h^2}{3\,m_{He}\,k_B\,a^2} \simeq \frac{(7\times10^{-34})^2}{3 \times 7\times10^{-27} \times 1{,}4\times10^{-23} \times (3{,}6\times10^{-10})^2} \simeq 10\ \mathrm{K}$$

Ordre de grandeur : **quelques kelvins à une dizaine de kelvins**. Commentaire : dès T ∼ 10 K, la longueur d'onde de de Broglie des atomes devient comparable à la distance interatomique — les effets quantiques (recouvrement des fonctions d'onde, grande énergie de point zéro) dominent. C'est pourquoi l'hélium reste liquide jusqu'à 0 K (la cristallisation est empêchée par le mouvement de point zéro) et devient superfluide à Tλ ≃ 2,17 K.

## Partie 2 — États métastables de l'hélium liquide

### Q5
#### Solution
Le second terme 4πγr² est l'énergie qu'il faut fournir pour **créer l'interface liquide–gaz de la bulle**, d'aire 4πr², à raison de γ (tension superficielle) par unité de surface.

Avec p − psat < 0, ΔE(r) = (4/3)πr³(p − psat) + 4πγr² part de 0, passe par un maximum, puis décroît vers −∞ (le terme de volume, négatif, finit par l'emporter). Le maximum est en dΔE/dr = 0 :

$$4\pi r^2\,(p - p_{sat}) + 8\pi\gamma r = 0$$

$$\boxed{r_c = \frac{2\gamma}{p_{sat} - p}}$$

$$\boxed{\Delta E^* = \Delta E(r_c) = \frac{16\pi\gamma^3}{3\,(p_{sat}-p)^2}}$$

**Énergie à fournir pour la rupture de l'état métastable (cavitation) : ΔE***, barrière d'activation. Une bulle de rayon r < rc se résorbe spontanément ; au-delà de rc, elle croît indéfiniment.

### Q6
#### Solution
Loi d'Arrhenius : la probabilité de franchir la barrière ΔE* par activation thermique est proportionnelle à exp(−ΔE*/kB T) :

$$\boxed{\Gamma = \Gamma_0\,\exp\!\left(-\frac{\Delta E^*}{k_B T}\right)}$$

### Q7
#### Solution
Les impuretés (et les parois du contenant) abaissent la barrière ΔE* : une bulle peut alors nucléer sur un défaut — nucléation hétérogène — ce qui facilite grandement la cavitation. Or à quelques kelvins, toute impureté de l'hélium liquide est gelée sur les parois ou sédimentée au fond : le liquide obtenu par filtrage est **extrêmement pur**, la barrière ΔE* reste élevée et les états métastables sont très robustes. C'est ce qui rend l'hélium liquide à basse température intéressant pour étudier la métastabilité de la matière condensée (on peut même y atteindre des pressions fortement négatives).

### Q8
#### Solution
Σ(t + dt) − Σ(t) est la probabilité qu'il n'y ait pas eu cavitation avant t, et qu'il y en ait une entre t et t + dt :

$$\Sigma(t+dt) - \Sigma(t) = \bigl(1 - \Sigma(t)\bigr)\,\Gamma\,V\,dt$$

$$\frac{d\Sigma}{dt} = \Gamma V\,(1 - \Sigma)$$

avec Σ(0) = 0 :

$$\boxed{\Sigma(t) = 1 - e^{-\Gamma V t}}$$

### Q9
#### Solution
Σ(τ) = 1/2 équivaut à ΓVτ = ln 2. Avec Γ = Γ0 exp(−ΔE*/kB T) et ΔE* = 16πγ³/[3(psat − pc)²] :

$$\Gamma_0 V\tau\,\exp\!\left(-\frac{16\pi\gamma^3}{3\,k_B T\,(p_{sat}-p_c)^2}\right) = \ln 2$$

$$\boxed{p_c = p_{sat} - \sqrt{\frac{16\pi\gamma^3}{3\,k_B T\,\ln\!\left(\dfrac{\Gamma_0 V\tau}{\ln 2}\right)}}}$$

**Limite T → 0** : kB T → 0 au dénominateur, la racine tend vers +∞, donc **pc → −∞** : à très basse température, l'activation thermique est gelée et il faudrait une pression infiniment négative pour caviter en un temps τ — la métastabilité devient quasi parfaite. **Signe de pc à basse température** : négatif (psat est faible et le terme soustrait diverge) — le liquide supporte une forte tension. Pour **maximiser |pc|** (avec pc < 0) : rendre le logarithme aussi petit que possible, donc choisir **V et τ les plus petits possibles** (à T faible).

### Q10
#### Solution
Interprétation microscopique : la pression d'un gaz parfait résulte des **chocs des molécules sur les parois** — transfert de quantité de mouvement par unité de surface et de temps :

$$p = \frac{1}{3}\,n\,m\,\langle v^2\rangle = \frac{N k_B T}{V}$$

Pour un gaz parfait, p = NkB T/V > 0 dès que T > 0 : **la pression ne peut pas être négative**. Une pression négative exige des **interactions attractives** entre particules (cohésion), qui tirent le fluide vers l'intérieur.

### Q11
#### Solution
Van der Waals : (p + aN²/V²)(V − Nb) = NkB T, soit :

$$p = \frac{N k_B T}{V - Nb} - \frac{a N^2}{V^2}$$

Le terme attractif −aN²/V² peut rendre p < 0, à **haute densité** (V proche de Nb) et **basse température**. Posons x = V/N : p(x) = kB T/(x − b) − a/x². Le minimum de p est atteint pour kB T = 2a(x − b)²/x³, et p_min < 0 ⇔ x < 2b. La température T* cherchée est le maximum de 2a(x − b)²/(kB x³) pour x < 2b, atteint en x = 3b :

$$\boxed{T^* = \frac{8a}{27\,k_B\,b}}$$

En dessous de T*, il existe une plage de volumes pour laquelle la pression est négative.

### Q12
#### Solution
Hydrostatique dans la sève, assimilée à un liquide au repos de masse volumique ρ : dp/dz = −ρg, avec p(0) = p0 aux racines, d'où :

$$p(z) = p_0 - \rho g z$$

La pression devient négative au-dessus de :

$$z^* = \frac{p_0}{\rho g} \simeq \frac{1{,}013\times10^{5}}{10^{3}\times 9{,}81} \simeq 10{,}3\ \mathrm{m}$$

Application numérique (sève assimilée à de l'eau) : **au-delà d'environ 10 m de hauteur, la pression de la sève est négative** — un état métastable (liquide en tension) rendu possible par la cohésion de l'eau, cohérent avec Q10–Q11.

## Partie 3 — Étude expérimentale des états métastables de l'hélium

### Q13
#### Solution
Au foyer, p(t) = psat + δp sin(2π f t) avec f = 1 MHz. L'hélium est **métastable lorsque p(t) < psat**, c'est-à-dire pendant les demi-périodes négatives du signal. **Durée caractéristique de l'état métastable** : T/2 = 1/(2f) = 0,5 µs. **Taille typique** : le foyer acoustique a la taille de la longueur d'onde sonore :

$$\delta x \simeq \frac{v}{f} = \frac{200}{10^{6}} = 2\times10^{-4}\ \mathrm{m} \simeq 200\ \mu\mathrm{m}$$

Si δp > psat : le minimum de pression, psat − δp, devient **négatif** — l'hélium est porté à une **pression négative** (liquide étiré, en tension) pendant une partie du cycle ; l'état métastable peut alors se rompre par cavitation si la barrière ΔE* est franchie (Q6).

### Q14
#### Solution
Clausius–Mossotti : (n²−1)/(n²+2) = (4πα/3mHe) ρ. Avec n = 1 + ε, ε ≪ 1 : n² − 1 ≃ 2ε = 2(n−1) et n² + 2 ≃ 3, d'où :

$$\frac{n^2-1}{n^2+2} \simeq \frac{2(n-1)}{3} = \frac{4\pi\alpha}{3m_{He}}\,\rho$$

soit n − 1 = (2πα/mHe) ρ. En différentiant à α constant (δρ variation de masse volumique, δn variation d'indice) :

$$\delta n = \frac{2\pi\alpha}{m_{He}}\,\delta\rho$$

$$\boxed{\frac{\delta n}{n-1} = \frac{\delta\rho}{\rho}}$$

### Q15
#### Solution
L'interféromètre de Jamin fonctionne **à division d'amplitude** : la première lame sépare le faisceau incident en deux faisceaux par réflexions sur ses deux faces.

### Q16
#### Solution
Dans une lame d'épaisseur e et d'indice nv, le faisceau réfléchi sur la face arrière ressort parallèlement à celui réfléchi sur la face avant, avec un décalage latéral. Avec θr défini par sin θi = nv sin θr, la séparation des deux faisceaux émergents (tous deux à l'angle θi) est :

$$d = 2e\tan\theta_r\cos\theta_i$$

En utilisant sin θr = sin θi/nv et cos θr = √(nv² − sin²θi)/nv :

$$\boxed{d = \frac{e\sin 2\theta_i}{\sqrt{n_v^2 - \sin^2\theta_i}}}$$

### Q17
#### Solution
La différence de marche introduite par une lame entre ses deux faisceaux vaut Δ = 2e√(nv² − sin²θi) (aller-retour dans la lame, corrigé du trajet dans l'air du faisceau réfléchi en face avant). Chaque lame induit donc le déphasage :

$$\Phi(\theta_i) = \frac{2\pi}{\lambda}\,\Delta = \frac{4\pi e}{\lambda}\sqrt{n_v^2 - \sin^2\theta_i}$$

Les deux lames étant identiques et parallèles, et les deux bras traversant de l'hélium au repos d'indice pris égal à 1 (comme l'air), les déphasages se compensent : **en l'absence d'onde sonore, δφ = 0 en sortie de l'interféromètre**.

### Q18
#### Solution
Si la seconde lame fait un angle δθ avec la première, le déphasage de sortie varie de dΦ/dθi · δθ. Or :

$$\frac{d\Phi}{d\theta_i} = \frac{4\pi e}{\lambda}\cdot\frac{-\sin\theta_i\cos\theta_i}{\sqrt{n_v^2-\sin^2\theta_i}} = -\frac{2\pi d}{\lambda}$$

avec d la séparation des bras (Q16). D'où, au signe près selon l'orientation de δθ :

$$\boxed{\delta(\delta\varphi) = -\frac{2\pi d}{\lambda}\,\delta\theta}$$

### Q19
#### Solution
Le faisceau (1), à la cote transverse x et à la hauteur z, traverse la région acoustique (rayon R, symétrie radiale autour de Oz) selon la direction y. La différence de phase entre les deux bras est l'intégrale des déphasages optiques le long du trajet :

$$\boxed{\delta\varphi(x,z) = \frac{2\pi}{\lambda}\int_{-\sqrt{R^2-x^2}}^{+\sqrt{R^2-x^2}} \delta n\!\left(\sqrt{x^2+y^2},\,z\right)\,dy}$$

C'est la transformée d'Abel de δn(r, z), qui permet de remonter à δn(r, z) puis à δρ par l'équation (4).

### Q20
#### Solution
a) Pour un faisceau gaussien focalisé de demi-ouverture angulaire θo, le rayon minimal au foyer est wmin ≃ λ/θo :

$$w_{min} \simeq \frac{\lambda}{\theta_o} = \frac{10^{-6}}{7\times10^{-2}} \simeq 1{,}4\times10^{-5}\ \mathrm{m} \simeq 14\ \mu\mathrm{m}$$

La résolution spatiale de l'expérience est donc de l'ordre de 10 µm. La région métastable ayant pour taille δx ≃ 200 µm (Q13), on a wmin ≪ δx : **la résolution spatiale minimale est suffisante** pour étudier la région métastable.

b) Longueur de Rayleigh pour w = 3 wmin :

$$z_R = \frac{\pi w^2}{\lambda} = \frac{9\pi w_{min}^2}{\lambda} \simeq \frac{9\lambda}{\pi\theta_o^2} \simeq 6\times10^{-4}\ \mathrm{m} \simeq 0{,}6\ \mathrm{mm}$$

Comme zR ≫ δx ≃ 200 µm, le faisceau peut être décrit comme **quasi cylindrique (collimaté, de rayon ≈ w) au niveau de la région métastable**.

### Q21
#### Solution
a) Relations de dispersion : pour la lumière dans l'hélium (n ≃ 1) et pour le son de vitesse v :

$$k_i \simeq \frac{\omega_i}{c} \qquad (i = 1, 2)$$

$$\Omega_B = v\,q_B$$

b) Conservation de l'impulsion et de l'énergie lors de la collision photon 1 + phonon → photon 2 :

$$\vec k_1 + \vec q_B = \vec k_2$$

$$\omega_1 + \Omega_B = \omega_2$$

c) Avec ΩB ≪ ω1, ω2 : k2 ≃ (ω1 + ΩB)/c ≃ k1 ≡ k, et qB = ΩB/v ≪ k puisque v ≪ c. Alors qB² = |k2 − k1|² = k1² + k2² − 2k1k2 cos θ ≃ 2k²(1 − cos θ) = 4k² sin²(θ/2), d'où :

$$q_B = 2k\sin\frac{\theta}{2}$$

$$\boxed{\Omega_B = v\,q_B = \frac{2\omega v}{c}\sin\frac{\theta}{2}}$$

avec ω ≃ ω1 ≃ ω2. Pour θ ≃ π/2 et λ ≃ 1 µm :

$$f_B = \frac{\Omega_B}{2\pi} = \frac{2v}{\lambda}\sin\frac{\pi}{4} \simeq \frac{2\times200\times0{,}707}{10^{-6}} \simeq 2{,}8\times10^{8}\ \mathrm{Hz} \simeq 280\ \mathrm{MHz}$$

Validité de l'hypothèse : ΩB/ω1 = fB λ/c ≈ (2,8×10⁸ × 10⁻⁶)/(3×10⁸) ≈ 10⁻⁶ ≪ 1 — **l'hypothèse ΩB ≪ ω1, ω2 est excellente**.

### Q22
#### Solution
Onde plane ρ1 = δρ e^{i(Ωt − Q·r)} injectée dans l'équation (7) sans forçage : −Ω² − iΓ0Ω + v²Q² = 0, soit la relation de dispersion :

$$Q^2 = \frac{\Omega^2 + i\Gamma_0\Omega}{v^2}$$

Au premier ordre en Γ0/Ω (Γ0 ≪ Ω) :

$$Q \simeq \frac{\Omega}{v}\left(1 + \frac{i\Gamma_0}{2\Omega}\right)$$

$$\boxed{Q = a - ib}$$
$$a = \frac{\Omega}{v}$$
$$b = -\frac{\Gamma_0}{2v}$$

### Q23
#### Solution
pst = −½ε0γe E² < 0 : là où le champ est fort, le milieu est en **tension** (pression négative) — il est **attiré vers les régions de champ intense** (électrostriction : le fluide est « aspiré » vers le foyer du laser). La force volumique résultante est f~ = −grad pst :

$$\vec f = -\overrightarrow{\mathrm{grad}}\,p_{st} = \frac{\varepsilon_0\gamma_e}{2}\,\overrightarrow{\mathrm{grad}}\,(E^2)$$

### Q24
#### Solution
Pour une onde progressive polarisée linéairement, la moyenne temporelle sur τ ≫ 2π/ω1 donne ⟨E~·E~⟩ = ½|E~1,0|² (moyenne de cos²). La pression striction vaut donc :

$$\boxed{p_{st} = -\frac{\varepsilon_0\gamma_e}{4}\,|E_{1,0}|^2}$$

### Q25
#### Solution
Champ total E~ = E~1 + E~2. En moyennant sur un temps τ tel que 2π/ω2 ≪ τ ≪ 2π/Ω, les termes oscillant à ω1 + ω2 s'annulent ; il reste les termes constants et le **battement** à Ω = ω1 − ω2 :

$$\langle\vec E\cdot\vec E\rangle = \frac{1}{2}|E_{1,0}|^2 + \frac{1}{2}|E_{2,0}|^2 + \mathrm{Re}\!\left[\vec E_{1,0}\cdot\vec E_{2,0}^{\,*}\,e^{i(\Omega t - qz)}\right]$$

avec q = k1 + k2. La force striction associée, f~ = (ε0γe/2) grad⟨E²⟩, comporte selon z un terme de battement en e^{i(Ωt−qz)} de vecteur d'onde q — c'est ce terme qui force l'onde acoustique de vecteur d'onde q.

### Q26
#### Solution
En négligeant ∂E~i,0/∂z devant q E~i,0, la divergence de la force s'obtient en dérivant deux fois selon z le terme de battement de Q25 :

$$\mathrm{div}\,\vec f = \frac{\varepsilon_0\gamma_e}{2}\,\frac{\partial^2}{\partial z^2}\,\mathrm{Re}\!\left[\vec E_{1,0}\cdot\vec E_{2,0}^{\,*}\,e^{i(\Omega t - qz)}\right]$$

$$\boxed{\mathrm{div}\,\vec f = -\frac{1}{2}\varepsilon_0\gamma_e\,q^2\,\mathrm{Re}\!\left[\vec E_{1,0}\cdot\vec E_{2,0}^{\,*}\,e^{i(\Omega t - qz)}\right]}$$

### Q27
#### Solution
On injecte ρ = ρ0 + Re[δρ e^{i(Ωt−qz)}] dans l'équation (7) avec le forçage de Q26. En amplitude complexe : (v²q² − Ω² − iΓ0Ω) δρ = −½ε0γe q² E~1,0·E~2,0*, d'où :

$$\boxed{\delta\rho = \frac{1}{2}\varepsilon_0\gamma_e\,\eta(q,\Omega)\,\vec E_{1,0}\cdot\vec E_{2,0}^{\,*}}$$

$$\eta(q,\Omega) = \frac{q^2}{\Omega^2 - \Omega_B^2 + i\Gamma_B\,\Omega}$$

avec ΓB = q²Γ0 et ΩB = qv. (Selon les conventions de signe du forçage, le signe global de η peut changer ; c'est son module qui règle le gain.)

### Q28
#### Solution
D'après (9)–(10) : dI2/dz = ε0 c Re[E~2,0* dE~2,0/dz] = (ε0γe ω2/4ρ0) Re[i E~1,0 E~2,0* δρ*]. En utilisant Q27 et I1 I2 = ε0²c²|E~1,0|²|E~2,0|²/4, puis, au voisinage de la résonance, Ω² − ΩB² = (Ω−ΩB)(Ω+ΩB) ≃ 2ΩB ∆Ω avec ∆Ω = Ω − ΩB, on obtient un profil de gain lorentzien :

$$\boxed{\frac{dI_2}{dz} = -g_\infty\,I_1 I_2\,\frac{(\Gamma_B/2)^2}{(\Gamma_B/2)^2 + \Delta\Omega^2}}$$

où g∞ est une constante positive (non explicitée ici).

### Q29
#### Solution
Si I1 ≫ I2, I1 reste constante et l'équation (11) s'intègre :

$$I_2(z) = I_2(0)\,\exp\!\left(-g_\infty I_1 L(\Delta\Omega)\,z\right)$$
$$L(\Delta\Omega) = \frac{(\Gamma_B/2)^2}{(\Gamma_B/2)^2 + \Delta\Omega^2}$$

(l'onde 2 se propageant en −z, le signe − de (11) traduit une amplification dans son sens de propagation). **À résonance** (∆Ω = 0) : L = 1, **amplification maximale**. **Hors résonance** (|∆Ω| ≫ ΓB) : L ≃ (ΓB/2∆Ω)² ≪ 1, amplification négligeable. **Méthode de mesure de ΩB** : à ω1 fixé, balayer ω2 et mesurer I2 en sortie de cellule — I2 présente un pic lorentzien étroit (largeur ΓB) centré sur ∆Ω = 0 ; la position du maximum donne ΩB = ω1 − ω2.

### Q30
#### Solution
Une amplification de 1 % sur une longueur L = 10 µm à résonance (L = 1) s'écrit g∞ I1 L = 0,01, d'où :

$$I_1 = \frac{0{,}01}{g_\infty L} = \frac{0{,}01}{10^{-9}\times10^{-5}} = 10^{12}\ \mathrm{W\cdot m^{-2}}$$

Il faut une intensité de l'ordre de **10¹² W/m²** (soit 10⁸ W/cm²) : une telle intensité est **inaccessible en régime continu** — c'est pourquoi on utilise des impulsions laser. (Même avec cette intensité, le gain de 1 % reste modeste.)

### Q31
#### Solution
Pour sonder les états métastables, l'impulsion laser doit être **plus courte que la durée de vie de l'état métastable** : créé à chaque période acoustique (f = 1 MHz), l'état métastable n'existe que pendant la demi-période de dépression, il faut donc τl ≲ 1/(2f) ≃ 0,5 µs (a fortiori plus court que le temps de cavitation τ de la partie 2). Conséquence (relation de Fourier) : la **largeur spectrale** du laser vaut δν ≳ 1/τl — une impulsion courte a un spectre large. La **résolution spectrale de l'expérience** est donc de l'ordre de δν ~ 1/τl (par exemple τl = 10 ns ⇒ δν ~ 100 MHz), ce qui borne la précision sur la mesure de fB.

### Q32
#### Solution
La mesure de fB(ρ) à angle de diffusion θ fixé donne la vitesse du son dans l'hélium à la masse volumique ρ, d'après Q21c :

$$v(\rho) = \frac{\lambda\,f_B(\rho)}{2\sin(\theta/2)}$$

Or v² = 1/(ρχS) avec χS = (1/ρ)(∂p/∂ρ)_S, donc (∂p/∂ρ)_S = ρ v(ρ)². En intégrant et en fixant la constante d'intégration avec p(ρsat) = psat :

$$\left(\frac{\partial p}{\partial\rho}\right)_S = \rho\,v(\rho)^2 = \rho\left(\frac{\lambda f_B(\rho)}{2\sin(\theta/2)}\right)^2$$

$$\boxed{p(\rho) = p_{sat} + \left(\frac{\lambda}{2\sin(\theta/2)}\right)^2\int_{\rho_{sat}}^{\rho} \rho'\,f_B(\rho')^2\,d\rho'}$$

L'équation d'état p(ρ) s'obtient donc comme **l'intégrale d'une fonction de ρ** (à savoir ρ fB(ρ)²), la longueur d'onde λ apparaissant dans le préfacteur.

## Bilan

- **Partie 1** : premier principe monobare (dT/dt = Pth/(m cp(T))) → ralentissement au pic λ ; transition λ continue à Tλ ≃ 2,17 K (pas de chaleur latente, pas de saut de ρ) ; écoulement parfait (Euler, Bernoulli, Kelvin) ; critère quantique Λ ∼ a avec Λ = h/√(3 mHe kB T) ∝ T^(−1/2), effets quantiques dès T ∼ 10 K (a ≃ 0,36 nm).
- **Partie 2 (2.1)** : barrière de nucléation ΔE(r) = (4/3)πr³(p−psat) + 4πγr² ; rayon critique rc = 2γ/(psat−p) ; barrière ΔE* = 16πγ³/[3(psat−p)²] ; loi d'Arrhenius Γ = Γ0 exp(−ΔE*/kB T) ; statistique de Poisson Σ(t) = 1 − exp(−ΓVt) ; pression de cavitation pc = psat − √[16πγ³/(3 kB T ln(Γ0Vτ/ln2))] → −∞ quand T → 0, |pc| maximal pour V et τ minimaux. **Partie 2 (2.2)** : p < 0 impossible pour un gaz parfait, possible avec des interactions attractives ; van der Waals : p < 0 sous T* = 8a/(27 kB b) ; sève d'arbre : pression négative au-delà de z* = p0/(ρg) ≈ 10 m.
- **Partie 3** : onde acoustique 1 MHz ⇒ état métastable de durée 0,5 µs dans un foyer de δx ≃ v/f ≈ 200 µm ; Clausius–Mossotti linéarisée δn/(n−1) = δρ/ρ ; interféromètre de Jamin (division d'amplitude, d = e sin2θi/√(nv²−sin²θi), déphasage par lame Φ = (4πe/λ)√(nv²−sin²θi), δφ = (2π/λ)∫δn dl) ; faisceau gaussien : wmin ≃ λ/θo ≈ 14 µm, zR ≃ 0,6 mm pour w = 3wmin ; diffusion Brillouin : ΩB = (2ωv/c)sin(θ/2), fB ≈ 280 MHz à θ = π/2 ; pression striction et forçage par battement de deux ondes : div f~ = −½ε0γe q² Re[E~1,0·E~2,0* e^{i(Ωt−qz)}] ; réponse forcée δρ = ½ε0γe η E~1,0·E~2,0* avec η = q²/(Ω²−ΩB²+iΓBΩ) ; gain Brillouin stimulé lorentzien (eq. 11), I1 ~ 10¹² W/m² pour 1 % de gain sur 10 µm ; impulsions de durée τl ≲ 0,5 µs, résolution spectrale ~ 1/τl ; équation d'état p(ρ) = psat + (λ/(2sin(θ/2)))² ∫ρsat→ρ ρ' fB(ρ')² dρ'.
- **Limites** : les figures 1 à 6 sont des images non OCRisées ; ρ ≃ 145 kg/m³ est lu sur l'axe de la figure 1(b) ; partout où une question s'appuie sur un tracé, la méthode est donnée et la réponse déduite du texte ou de l'ordre de grandeur (revue détaillée dans `revue_x-ens_pc_physique-b_2022.md`).
