# X-ENS PC — Physique B 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Physique B (code XEULS) du concours X-ENS, filière PC, session 2022 (mercredi 27 avril 2022, 08h00–12h00, 4 h, **calculatrices non autorisées**). Le sujet, « Étude de l'hélium superfluide métastable », comporte **32 questions** en trois parties largement indépendantes :

- **Partie 1 — L'hélium liquide à basse température (Q1–Q4)** : premier principe, transition λ, diagramme de phase, écoulement parfait, critère quantique (longueur de de Broglie) ;
- **Partie 2 — États métastables de l'hélium liquide (Q5–Q12)** : nucléation d'une bulle et barrière d'énergie, probabilité et pression de cavitation (2.1) ; équation de van der Waals, pressions négatives et sève des arbres (2.2) ;
- **Partie 3 — Étude expérimentale des états métastables (Q13–Q32)** : onde acoustique focalisée (Q13), interférométrie de Jamin et mesure de ρ (3.1, Q14–Q19), diffusion Brillouin stimulée et mesure de la vitesse du son (3.2, Q20–Q32), remontée à l'équation d'état p(ρ).

**Difficulté et gestion du temps** : 4 h pour 32 questions, avec des questions courtes (Q6, Q10, Q15) et des enchaînements de calcul (Q16–Q19, Q25–Q28). Les questions à ne pas manquer : Q1–Q3 (cours direct), Q5–Q6 (nucléation classique), Q8–Q9 (loi exponentielle), Q11–Q12 (van der Waals, hydrostatique), Q14, Q16–Q17 (optique géométrique), Q21 (conservation impulsion–énergie), Q27–Q29 (réponse forcée et gain lorentzien), Q32 (intégration finale). La partie 3.2 (Q22–Q31) est la plus calculatoire : poser tôt les notations ΩB, ΓB, q, ∆Ω.

**Limite de la source** : extraction texte sans OCR des figures ; les figures 1 à 6 sont des images. Les grandeurs lisibles sur les axes (ρ ≃ 145 kg/m³ à 1 K, Tλ ≃ 2,17 K, v ≃ 200 m/s) et les descriptions du texte sont utilisées ; le reste est traité par la méthode, la limite étant signalée dans la revue.

## Partie 1 — L'hélium liquide à basse température

**Rappel de cours.** Premier principe en transformation monobare : δQ = m cp dT (la chaleur reçue à p constante est la variation d'enthalpie). Transition de phase du premier ordre = chaleur latente et discontinuité de volume ; transition du second ordre (ici la transition λ) = pas de chaleur latente, pas de discontinuité de ρ, mais divergence de cp. Écoulement parfait : viscosité nulle, équation d'Euler, théorème de Bernoulli le long d'une ligne de courant, théorème de Kelvin (conservation de la circulation). Longueur de de Broglie : Λ = h/p.

### Q1
> [!INDICATION]
> Appliquer le premier principe à pression constante : quelle est la chaleur échangée par une masse m de liquide dont la température varie de dT ?

> [!INDICATION]
> La puissance de refroidissement Pth < 0 est constante : écrire le bilan thermique, puis discuter le signe et la valeur de la pente de T(t) selon cp(T).

#### Solution
À pression constante, δQ = m cp(T) dT. Le bilan thermique s'écrit m cp(T) dT/dt = Pth, donc :

$$\boxed{\frac{dT}{dt} = \frac{P_{th}}{m\,c_p(T)} < 0}$$

Allure de T(t) : courbe décroissante, de pente locale d'autant plus faible que cp(T) est grande. Au voisinage de Tλ ≃ 2,17 K où cp présente un pic (figure 1(a)), la courbe présente un **ralentissement marqué** ; ailleurs, des tronçons quasi linéaires.

> [!METHODE]
> Premier principe monobare : toujours écrire δQ = m cp dT (et non m cv dT) quand la pression est fixée.

### Q2
> [!INDICATION]
> Quels sont les trois domaines et les trois courbes de coexistence du diagramme (p, T) d'un corps pur ? Où se termine la courbe de vaporisation ?

> [!INDICATION]
> Pour l'hélium, comparer avec la figure 2 : quelle courbe manque par rapport à un corps pur usuel, et pourquoi (quelle condition faut-il pour solidifier l'hélium) ?

> [!INDICATION]
> Le long de la ligne liquide–gaz, quel phénomène se produit à Tλ ≃ 2,17 K, et quelles en sont les conséquences sur cp et ρ (texte et figure 1) ?

#### Solution
Diagramme (p, T) typique d'un corps pur : courbes de sublimation, de fusion (quasi verticale) et de vaporisation issues du **point triple** ; la courbe de vaporisation s'arrête au **point critique C** ; domaines solide, liquide, gaz.

Le long de la ligne de coexistence liquide–gaz, le refroidissement fait rester le système sur la courbe : la vapeur se condense progressivement (chaleur latente cédée) ; pour un corps pur usuel on atteint ensuite le point triple puis le solide. Pour l'hélium (figure 2), la phase solide n'existant qu'au-dessus d'environ 25 bar, il n'y a pas de point triple solide–liquide–gaz à basse pression : la ligne liquide–gaz descend jusqu'à T → 0. À **Tλ ≃ 2,17 K** se produit la **transition λ** : passage continu He-I → He-II (superfluide), **sans chaleur latente et sans discontinuité de ρ** (figure 1(b)), avec un pic de cp (figure 1(a)).

### Q3
> [!INDICATION]
> Quelles conséquences tire-t-on d'une viscosité nulle : condition aux parois, dissipation, équation du mouvement, théorème de Bernoulli, circulation ?

#### Solution
Écoulement parfait : viscosité nulle, donc **pas de dissipation** ; pas de condition d'adhérence aux parois (glissement, pas de couche limite) ; équation d'Euler ; théorème de Bernoulli le long d'une ligne de courant ; théorème de Kelvin (circulation conservée, écoulement irrotationnel conservé).

### Q4
> [!INDICATION]
> La distance interatomique a est telle qu'un atome occupe un volume a³ : exprimer a en fonction de mHe et ρ, puis calculer avec ρ ≃ 145 kg/m³ (lu sur la figure 1(b)).

> [!INDICATION]
> Λ = h/p et E_c = p²/2m ; avec E_c de l'ordre de kB T, exprimer Λ en fonction de h, mHe, kB, T, et en déduire la dépendance en T.

> [!INDICATION]
> Le fluide est quantique quand Λ ∼ a : en déduire l'ordre de grandeur de la température, et rapprocher ce résultat du fait que l'hélium reste liquide jusqu'à 0 K et devient superfluide à 2,17 K.

#### Solution
$$a \simeq \left(\frac{m_{He}}{\rho}\right)^{1/3} \simeq \left(\frac{7\times10^{-27}}{145}\right)^{1/3} \simeq 3{,}6\times10^{-10}\ \mathrm{m}$$

$$\Lambda = \frac{h}{\sqrt{2\,m_{He}\,E_c}} \simeq \frac{h}{\sqrt{3\,m_{He}\,k_B\,T}}$$

**Λ ∝ T^(−1/2)**. Le fluide est quantique pour Λ ∼ a, soit :

$$T \sim \frac{h^2}{3\,m_{He}\,k_B\,a^2} \simeq 10\ \mathrm{K}$$

Ordre de grandeur : **quelques kelvins à une dizaine de kelvins**. Dès T ∼ 10 K, les fonctions d'onde des atomes se recouvrent (grande énergie de point zéro) : l'hélium reste liquide jusqu'à 0 K et devient superfluide à 2,17 K — les effets quantiques gouvernent son comportement à basse température.

> [!PIEGE]
> Ne pas oublier la masse d'un atome (mHe ≃ 7×10⁻²⁷ kg) dans le volume élémentaire : a = (mHe/ρ)^{1/3}, pas (1/(ρ N_A))^{1/3} sans conversion.

## Partie 2 — États métastables de l'hélium liquide

**Rappel de cours.** Nucléation homogène : l'énergie de formation d'une bulle de rayon r comporte un terme de volume (p − psat)(4/3)πr³ et un terme de surface 4πγr² ; la barrière d'activation commande une loi d'Arrhenius. Probabilité d'un événement rare par unité de volume et de temps : Γ. Équation d'état de van der Waals : (p + aN²/V²)(V − Nb) = NkB T ; le terme attractif −aN²/V² peut rendre p négative. Hydrostatique : dp/dz = −ρg.

### Q5
> [!INDICATION]
> Que représente 4πr² dans la géométrie d'une bulle, et pourquoi ce terme est-il positif (coût de l'interface) tandis que le terme de volume est négatif quand p < psat ?

> [!INDICATION]
> Étudier le signe de dΔE/dr : montrer que ΔE passe par un maximum en un rayon rc, l'exprimer, et évaluer ΔE en ce point.

> [!INDICATION]
> Quelle énergie minimale faut-il fournir pour qu'une bulle dépasse le rayon critique et croisse spontanément ?

#### Solution
Le terme 4πγr² est le **coût énergétique de création de l'interface liquide–gaz** (aire 4πr², tension superficielle γ). Avec p − psat < 0, ΔE(r) = (4/3)πr³(p−psat) + 4πγr² passe par un maximum en dΔE/dr = 0 :

$$4\pi r^2(p-p_{sat}) + 8\pi\gamma r = 0$$

$$\boxed{r_c = \frac{2\gamma}{p_{sat}-p}}$$

$$\boxed{\Delta E^* = \Delta E(r_c) = \frac{16\pi\gamma^3}{3(p_{sat}-p)^2}}$$

**Il faut fournir l'énergie ΔE*** pour rompre l'état métastable (cavitation) ; au-delà de rc, la bulle croît spontanément.

> [!METHODE]
> Barrière de nucléation = maximum de l'énergie de formation d'un germe : dériver, trouver le rayon critique, réinjecter.

### Q6
> [!INDICATION]
> La cavitation est un franchissement de barrière activé thermiquement : proposer une loi d'Arrhenius en ΔE* et kB T, avec un préfacteur Γ0 de la dimension de Γ.

#### Solution
$$\boxed{\Gamma = \Gamma_0\exp\!\left(-\frac{\Delta E^*}{k_B T}\right)}$$

### Q7
> [!INDICATION]
> Quel rôle joue une impureté (ou une paroi) dans la nucléation d'une bulle : la barrière ΔE* est-elle augmentée ou diminuée ?

> [!INDICATION]
> À quelques kelvins, que deviennent les impuretés présentes dans l'hélium liquide ? Pourquoi la métastabilité y est-elle alors particulièrement robuste ?

#### Solution
Les impuretés abaissent ΔE* (nucléation hétérogène sur les défauts), facilitant la cavitation. À basse température, les impuretés de l'hélium sont **gelées sur les parois ou sédimentées** : le liquide est extrêmement pur, la barrière reste élevée, les états métastables sont très robustes — d'où l'intérêt de l'hélium basse température pour étudier la métastabilité (pressions fortement négatives accessibles).

### Q8
> [!INDICATION]
> Σ(t+dt) − Σ(t) = probabilité de ne pas avoir cavité avant t, fois probabilité de caviter entre t et t+dt : écrire ce produit avec Γ, V, dt et Σ(t).

> [!INDICATION]
> En passant à la limite dt → 0, quelle équation différentielle obtient-on ? Quelle est la solution avec Σ(0) = 0 ?

#### Solution
$$\Sigma(t+dt)-\Sigma(t) = (1-\Sigma(t))\,\Gamma V\,dt$$

$$\frac{d\Sigma}{dt} = \Gamma V(1-\Sigma)$$

$$\boxed{\Sigma(t) = 1 - e^{-\Gamma V t}}$$

### Q9
> [!INDICATION]
> Σ(τ) = 1/2 se traduit par une condition sur ΓVτ ; y faire entrer l'expression de Γ (Q6) et celle de ΔE* (Q5).

> [!INDICATION]
> Isoler pc : quelle racine carrée apparaît ? Que devient-elle quand T → 0 (kB T au dénominateur) ? Quel est le signe de pc à basse température ?

> [!INDICATION]
> Pour maximiser |pc| avec pc < 0, faut-il augmenter ou diminuer V et τ (regarder l'argument du logarithme) ?

#### Solution
Σ(τ) = 1/2 ⇔ ΓVτ = ln 2, d'où :

$$\boxed{p_c = p_{sat} - \sqrt{\frac{16\pi\gamma^3}{3\,k_B T\,\ln\!\left(\dfrac{\Gamma_0 V\tau}{\ln 2}\right)}}}$$

Quand **T → 0**, la racine tend vers +∞ donc **pc → −∞** : l'activation thermique est gelée, la métastabilité quasi parfaite. À basse température pc est **négative** (forte tension supportée). Pour maximiser |pc| : argument du logarithme minimal, donc **V et τ les plus petits possibles**.

> [!PIEGE]
> Ne pas confondre le signe : pc = psat − (terme positif). C'est bien une pression négative quand le terme soustrait dépasse psat.

### Q10
> [!INDICATION]
> D'où vient microscopiquement la pression d'un gaz : que transfèrent les molécules aux parois ? En déduire p en fonction de N, kB, T, V.

> [!INDICATION]
> Cette expression peut-elle être négative ? Quelles interactions faut-il pour qu'une pression négative soit possible ?

#### Solution
La pression résulte des **chocs des molécules sur les parois** (transfert de quantité de mouvement par unité de surface et de temps) :

$$p = \frac{1}{3}nm\langle v^2\rangle = \frac{Nk_BT}{V} > 0$$

Un gaz parfait ne peut pas avoir de pression négative ; il faut des **interactions attractives** (cohésion) entre particules.

### Q11
> [!INDICATION]
> Réécrire van der Waals sous la forme p = NkB T/(V−Nb) − aN²/V² : quel terme peut rendre p négative, et à quelles conditions de densité et de température ?

> [!INDICATION]
> Poser x = V/N et étudier p(x) = kB T/(x−b) − a/x² : à quelle condition sur x le minimum de p est-il négatif, et pour quelle température ce minimum est-il atteint ?

> [!INDICATION]
> La température T* cherchée est le maximum de 2a(x−b)²/(kB x³) : en quel x ce maximum est-il atteint, et quelle valeur de T* en résulte ?

#### Solution
$$p = \frac{Nk_BT}{V-Nb} - \frac{aN^2}{V^2}$$

p < 0 quand le terme attractif domine (haute densité, basse température). Avec x = V/N : p(x) = kB T/(x−b) − a/x² ; le minimum est atteint pour kB T = 2a(x−b)²/x³ et il est négatif ssi x < 2b. T* est le maximum de 2a(x−b)²/(kB x³), atteint en x = 3b :

$$\boxed{T^* = \frac{8a}{27k_Bb}}$$

### Q12
> [!INDICATION]
> Écrire la loi de l'hydrostatique dans la sève (fluide au repos) avec p(0) = p0 : quelle est la pression à l'altitude z ?

> [!INDICATION]
> Annuler p(z) : au-delà de quelle altitude z* la pression est-elle négative ? Application numérique avec de l'eau.

#### Solution
$$p(z) = p_0 - \rho g z$$

$$z^* = \frac{p_0}{\rho g} \simeq \frac{1{,}013\times10^5}{10^3\times9{,}81} \simeq 10{,}3\ \mathrm{m}$$

Au-delà d'**environ 10 m**, la sève est à pression négative — un état métastable possible grâce à la cohésion de l'eau (Q10–Q11).

## Partie 3 — Étude expérimentale des états métastables de l'hélium

**Rappel de cours (3.1).** Relation de Clausius–Mossotti liant indice et masse volumique. Interférométrie : un interféromètre à division d'amplitude sépare un faisceau en deux par réflexion/transmission ; la différence de marche entre deux rayons issus d'une lame d'épaisseur e et d'indice nv se calcule avec la loi de Descartes. La phase accumulée le long d'un trajet vaut (2π/λ)∫ n dl.

**Rappel de cours (3.2).** Faisceau gaussien : wmin ≃ λ/θo, longueur de Rayleigh zR = πw²/λ. Collision photon–phonon : conservation de l'impulsion ħk et de l'énergie ħω. Pression striction p = −½ε0γe E² ; moyenne temporelle d'un produit de deux ondes de pulsations proches : apparition d'un battement. Onde acoustique forcée : réponse linéaire de susceptibilité η(q, Ω). Vitesse du son : v² = 1/(ρχS), χS = (1/ρ)(∂p/∂ρ)_S.

### Q13
> [!INDICATION]
> Écrire p(t) = psat + δp sin(2πft) : à quels instants a-t-on p < psat ? Quelle fraction de la période dure l'état métastable (f = 1 MHz) ?

> [!INDICATION]
> Le foyer acoustique a la taille de la longueur d'onde sonore λ = v/f : calculer δx avec v ≃ 200 m/s.

> [!INDICATION]
> Si δp > psat, que vaut le minimum de p(t) ? Interpréter (pression négative) et évoquer la cavitation (partie 2).

#### Solution
p(t) = psat + δp sin(2πft) ; l'hélium est métastable pendant les **demi-périodes négatives**, soit une durée caractéristique T/2 = 1/(2f) = **0,5 µs**. Taille du foyer :

$$\delta x \simeq \frac{v}{f} = \frac{200}{10^6} = 2\times10^{-4}\ \mathrm{m} \simeq 200\ \mu\mathrm{m}$$

Si δp > psat, le minimum psat − δp est **négatif** : l'hélium est porté à une pression négative (liquide en tension) pendant une partie du cycle, avec risque de cavitation si la barrière ΔE* est franchie (Q6).

### Q14
> [!INDICATION]
> Poser n = 1 + ε avec ε ≪ 1 : que valent n²−1 et n²+2 à l'ordre utile dans Clausius–Mossotti ?

> [!INDICATION]
> En déduire n − 1 proportionnel à ρ, puis différentier pour relier δn et δρ.

#### Solution
Avec n = 1 + ε, ε ≪ 1 : n²−1 ≃ 2(n−1) et n²+2 ≃ 3, donc (n²−1)/(n²+2) ≃ 2(n−1)/3 = (4πα/3mHe)ρ, soit n−1 = (2πα/mHe)ρ. En différentiant :

$$\delta n = \frac{2\pi\alpha}{m_{He}}\delta\rho$$

$$\boxed{\frac{\delta n}{n-1} = \frac{\delta\rho}{\rho}}$$

### Q15
> [!INDICATION]
> La première lame sépare le faisceau incident en deux : par quel mécanisme (réflexion sur les deux faces) ? Division d'amplitude ou de front d'onde ?

#### Solution
**Division d'amplitude** : la première lame réfléchit une partie du faisceau sur chaque face, créant deux faisceaux parallèles.

### Q16
> [!INDICATION]
> Dans une lame d'épaisseur e, deux rayons émergents parallèles à l'angle θi : exprimer leur séparation latérale d en fonction de e, de l'angle réfracté θr et de θi (géométrie : réflexion en face arrière).

> [!INDICATION]
> Utiliser la loi de Snell–Descartes sin θi = nv sin θr pour éliminer θr et faire apparaître sin 2θi et √(nv²−sin²θi).

#### Solution
Géométrie de la lame : d = 2e tan θr cos θi. Avec sin θr = sin θi/nv et cos θr = √(nv²−sin²θi)/nv :

$$d = 2e\tan\theta_r\cos\theta_i$$

$$\boxed{d = \frac{e\sin2\theta_i}{\sqrt{n_v^2-\sin^2\theta_i}}}$$

### Q17
> [!INDICATION]
> Quelle différence de marche une lame introduit-elle entre le rayon réfléchi en face avant et celui réfléchi en face arrière ? (Aller-retour dans la lame, corrigé du trajet dans l'air.)

> [!INDICATION]
> En déduire le déphasage Φ(θi) de chaque lame. Avec deux lames identiques et parallèles et n = 1 dans les deux bras, que vaut le déphasage total δφ en l'absence d'onde sonore ?

#### Solution
Différence de marche d'une lame : Δ = 2e√(nv²−sin²θi), d'où le déphasage de chaque lame :

$$\Phi(\theta_i) = \frac{2\pi}{\lambda}\Delta = \frac{4\pi e}{\lambda}\sqrt{n_v^2-\sin^2\theta_i}$$

Les deux lames étant identiques et parallèles, et les deux bras à l'indice 1 : **δφ = 0 en l'absence d'onde sonore**.

### Q18
> [!INDICATION]
> Si la seconde lame tourne de δθ, le déphasage de sortie varie de (dΦ/dθi) δθ : calculer cette dérivée et la relier à d (Q16).

#### Solution
$$\frac{d\Phi}{d\theta_i} = \frac{4\pi e}{\lambda}\cdot\frac{-\sin\theta_i\cos\theta_i}{\sqrt{n_v^2-\sin^2\theta_i}} = -\frac{2\pi d}{\lambda}$$

$$\boxed{\delta(\delta\varphi) = -\frac{2\pi d}{\lambda}\delta\theta}$$

(au signe près selon l'orientation de δθ).

### Q19
> [!INDICATION]
> Le faisceau (1) se propage selon y, à la cote transverse x et à la hauteur z : la différence de phase est (2π/λ) fois l'intégrale de δn le long du trajet.

> [!INDICATION]
> Quelles sont les bornes d'intégration (le champ acoustique est nul pour r > R, avec r² = x² + y²) ? Quelle opération mathématique (transformation d'Abel) permet ensuite de remonter à δn(r, z) ?

#### Solution
$$\boxed{\delta\varphi(x,z) = \frac{2\pi}{\lambda}\int_{-\sqrt{R^2-x^2}}^{+\sqrt{R^2-x^2}}\delta n\!\left(\sqrt{x^2+y^2},z\right)dy}$$

C'est la transformée d'Abel de δn(r, z) ; on remonte ensuite à δρ par l'équation (4).

### Q20
> [!INDICATION]
> a) Pour un faisceau gaussien de demi-ouverture θo, quel est le rayon minimal au foyer (diffraction) ? Calculer avec λ = 1 µm et θo = 7×10⁻² rad, et comparer à la taille δx de la région métastable (Q13).

> [!INDICATION]
> b) Pour w = 3wmin, calculer la longueur de Rayleigh zR = πw²/λ et la comparer à δx : comment décrire le faisceau dans la région métastable ?

#### Solution
a) Rayon minimal au foyer : wmin ≃ λ/θo :

$$w_{min} \simeq \frac{\lambda}{\theta_o} = \frac{10^{-6}}{7\times10^{-2}} \simeq 1{,}4\times10^{-5}\ \mathrm{m} \simeq 14\ \mu\mathrm{m}$$

wmin ≪ δx ≃ 200 µm : **la résolution spatiale est suffisante**.

b) Longueur de Rayleigh :

$$z_R = \frac{\pi w^2}{\lambda} = \frac{9\pi w_{min}^2}{\lambda} \simeq \frac{9\lambda}{\pi\theta_o^2} \simeq 6\times10^{-4}\ \mathrm{m} \simeq 0{,}6\ \mathrm{mm}$$

zR ≫ δx : au niveau de la région métastable, le faisceau est **quasi cylindrique (collimaté, de rayon ≈ w)**.

### Q21
> [!INDICATION]
> a) Quelles relations de dispersion pour la lumière (indice n ≃ 1) et pour le son (vitesse v) ?

> [!INDICATION]
> b) Collision photon 1 + phonon → photon 2 : écrire la conservation de l'impulsion (vecteurs d'onde) et de l'énergie (pulsations).

> [!INDICATION]
> c) Avec ΩB ≪ ω1, ω2 : montrer que qB ≪ k (comparer v et c), en déduire qB = 2k sin(θ/2) par la géométrie du triangle des k, puis ΩB = v qB. Calculer fB à θ = π/2 et vérifier a posteriori ΩB ≪ ω.

#### Solution
a) Lumière : ki ≃ ωi/c (i = 1, 2) ; son : ΩB = v qB.

b) k~1 + q~B = k~2 et ω1 + ΩB = ω2.

c) qB = ΩB/v ≪ k car v ≪ c ; alors qB² = |k~2 − k~1|² ≃ 2k²(1−cosθ) = 4k²sin²(θ/2) :

$$q_B = 2k\sin\frac{\theta}{2}$$

$$\boxed{\Omega_B = \frac{2\omega v}{c}\sin\frac{\theta}{2}}$$

Pour θ = π/2, λ = 1 µm :

$$f_B = \frac{2v}{\lambda}\sin\frac{\pi}{4} \simeq 2{,}8\times10^{8}\ \mathrm{Hz} \simeq 280\ \mathrm{MHz}$$

Validité : ΩB/ω1 = fB λ/c ≈ 10⁻⁶ ≪ 1, **hypothèse excellente**.

> [!METHODE]
> Diffusion Brillouin : écrire les conservations, éliminer le phonon, utiliser q ≪ k (v ≪ c) pour linéariser — le décalage Doppler vaut 2k v sin(θ/2).

### Q22
> [!INDICATION]
> Injecter l'onde plane ρ1 = δρ e^{i(Ωt−Q·r)} dans l'équation (7) sans forçage : quelle équation obtient-on pour Q² ?

> [!INDICATION]
> Développer la racine carrée au premier ordre en Γ0/Ω et mettre Q sous la forme a − ib.

#### Solution
Relation de dispersion : −Ω² − iΓ0Ω + v²Q² = 0, soit :

$$Q^2 = \frac{\Omega^2+i\Gamma_0\Omega}{v^2}$$

Au premier ordre en Γ0/Ω :

$$Q \simeq \frac{\Omega}{v}\left(1+\frac{i\Gamma_0}{2\Omega}\right)$$

$$\boxed{Q = a-ib}$$
$$a = \frac{\Omega}{v}$$
$$b = -\frac{\Gamma_0}{2v}$$

### Q23
> [!INDICATION]
> pst = −½ε0γe E² est négative : comment le milieu réagit-il à un champ (attiré vers les champs forts ou repoussé) ? Quelle force volumique f~ = −grad pst en résulte ?

#### Solution
Le milieu est en **tension** là où le champ est fort : il est **attiré vers les régions de champ intense** (électrostriction). La force volumique est :

$$\vec f = -\overrightarrow{\mathrm{grad}}\,p_{st} = \frac{\varepsilon_0\gamma_e}{2}\overrightarrow{\mathrm{grad}}\,(E^2)$$

### Q24
> [!INDICATION]
> Pour une onde progressive, moyenner E² sur un temps long devant 2π/ω1 : que vaut ⟨E²⟩ en fonction de |E~1,0| ?

#### Solution
⟨E~·E~⟩ = ½|E~1,0|² (moyenne de cos²), donc :

$$\boxed{p_{st} = -\frac{\varepsilon_0\gamma_e}{4}|E_{1,0}|^2}$$

### Q25
> [!INDICATION]
> Champ total E~1 + E~2 avec ω1 − ω2 = Ω ≪ ω2 : en moyennant sur τ (2π/ω2 ≪ τ ≪ 2π/Ω), quels termes de ⟨E²⟩ subsistent ? Faire apparaître le battement en e^{i(Ωt−qz)} avec q = k1+k2.

> [!INDICATION]
> En déduire la force striction f~ = (ε0γe/2) grad⟨E²⟩ : quelle composante oscille au vecteur d'onde q ?

#### Solution
$$\langle\vec E\cdot\vec E\rangle = \frac{1}{2}|E_{1,0}|^2 + \frac{1}{2}|E_{2,0}|^2 + \mathrm{Re}\!\left[\vec E_{1,0}\cdot\vec E_{2,0}^{\,*}\,e^{i(\Omega t-qz)}\right]$$

avec q = k1+k2. La force f~ = (ε0γe/2) grad⟨E²⟩ comporte selon z un **terme de battement** en e^{i(Ωt−qz)} de vecteur d'onde q — c'est lui qui force l'onde acoustique de vecteur d'onde q.

> [!PIEGE]
> La moyenne temporelle tue les termes en ω1+ω2 mais conserve le battement en Ω = ω1−ω2 : c'est le battement qui crée le réseau de force.

### Q26
> [!INDICATION]
> Dériver deux fois selon z le terme de battement de ⟨E²⟩ (négliger ∂E~i,0/∂z devant qE~i,0) : quel div f~ obtient-on ?

#### Solution
$$\mathrm{div}\,\vec f = \frac{\varepsilon_0\gamma_e}{2}\frac{\partial^2}{\partial z^2}\mathrm{Re}\!\left[\vec E_{1,0}\cdot\vec E_{2,0}^{\,*}\,e^{i(\Omega t-qz)}\right]$$

$$\boxed{\mathrm{div}\,\vec f = -\frac{1}{2}\varepsilon_0\gamma_e q^2\,\mathrm{Re}\!\left[\vec E_{1,0}\cdot\vec E_{2,0}^{\,*}\,e^{i(\Omega t-qz)}\right]}$$

### Q27
> [!INDICATION]
> Injecter ρ = ρ0 + Re[δρ e^{i(Ωt−qz)}] dans (7) avec le forçage de Q26 : écrire l'équation sur l'amplitude complexe δρ.

> [!INDICATION]
> Mettre le dénominateur en évidence avec ΩB = qv et ΓB = q²Γ0 : quelle fonction η(q, Ω) apparaît ?

#### Solution
(v²q² − Ω² − iΓ0Ω)δρ = −½ε0γe q² E~1,0·E~2,0*, d'où :

$$\boxed{\delta\rho = \frac{1}{2}\varepsilon_0\gamma_e\,\eta(q,\Omega)\,\vec E_{1,0}\cdot\vec E_{2,0}^{\,*}}$$

$$\eta(q,\Omega) = \frac{q^2}{\Omega^2-\Omega_B^2+i\Gamma_B\Omega}$$

avec ΓB = q²Γ0 et ΩB = qv.

### Q28
> [!INDICATION]
> Partir de dI2/dz = ε0 c Re[E~2,0* dE~2,0/dz] et des équations (9)–(10) : exprimer dI2/dz avec δρ, puis avec I1 I2.

> [!INDICATION]
> Au voisinage de la résonance, linéariser Ω²−ΩB² ≃ 2ΩB∆Ω : reconnaître un profil lorentzien en (ΓB/2)²/((ΓB/2)²+∆Ω²).

#### Solution
Avec I1I2 = ε0²c²|E~1,0|²|E~2,0|²/4 et Ω²−ΩB² ≃ 2ΩB∆Ω (∆Ω = Ω−ΩB) :

$$\boxed{\frac{dI_2}{dz} = -g_\infty I_1I_2\frac{(\Gamma_B/2)^2}{(\Gamma_B/2)^2+\Delta\Omega^2}}$$

avec g∞ constante positive non explicitée — **profil de gain lorentzien** de largeur ΓB.

### Q29
> [!INDICATION]
> I1 ≫ I2 ⇒ I1 constante : intégrer l'équation (11). Que vaut le gain à ∆Ω = 0 ? Et pour |∆Ω| ≫ ΓB ?

> [!INDICATION]
> Comment mesurer précisément ΩB : que balayer, que mesurer, et où se situe le maximum ?

#### Solution
$$I_2(z) = I_2(0)\exp\!\left(-g_\infty I_1 L(\Delta\Omega) z\right)$$

avec L lorentzienne. **À résonance** (∆Ω = 0) : L = 1, amplification maximale. **Hors résonance** (|∆Ω| ≫ ΓB) : L ≃ (ΓB/2∆Ω)² ≪ 1, gain négligeable. **Méthode** : à ω1 fixé, balayer ω2 et mesurer I2 en sortie : pic lorentzien étroit centré en ∆Ω = 0, dont la position donne ΩB = ω1 − ω2.

### Q30
> [!INDICATION]
> Gain de 1 % sur L = 10 µm à résonance : écrire g∞ I1 L = 0,01 et calculer I1 avec g∞ = 10⁻⁹ m/W. Commenter (régime continu vs impulsionnel).

#### Solution
$$I_1 = \frac{0{,}01}{g_\infty L} = \frac{0{,}01}{10^{-9}\times10^{-5}} = 10^{12}\ \mathrm{W\cdot m^{-2}}$$

Soit environ **10¹² W/m²** (10⁸ W/cm²) : inaccessible en continu, d'où les **impulsions laser**.

### Q31
> [!INDICATION]
> L'état métastable est créé à chaque période acoustique (f = 1 MHz) et n'existe que pendant la demi-période de dépression : quelle condition sur la durée τl de l'impulsion ?

> [!INDICATION]
> Conséquence spectrale (relation de Fourier) : quelle largeur δν ~ 1/τl, et quelle résolution spectrale pour la mesure de fB ?

#### Solution
Il faut **τl ≲ 1/(2f) ≃ 0,5 µs** (impulsion plus courte que la demi-période acoustique, a fortiori que le temps de cavitation). Conséquence : **largeur spectrale δν ≳ 1/τl** — la résolution spectrale de l'expérience est de l'ordre de 1/τl (τl = 10 ns ⇒ δν ~ 100 MHz), ce qui borne la précision sur fB.

### Q32
> [!INDICATION]
> Q21c donne fB = (2v/λ)sin(θ/2) à θ fixé : en déduire v(ρ). Comment relier v à (∂p/∂ρ)_S via χS ?

> [!INDICATION]
> Intégrer (∂p/∂ρ)_S = ρv(ρ)² entre ρsat et ρ, avec la condition p(ρsat) = psat : quelle intégrale de fonction de ρ obtient-on, et où intervient λ ?

#### Solution
$$v(\rho) = \frac{\lambda f_B(\rho)}{2\sin(\theta/2)}$$

$$\left(\frac{\partial p}{\partial\rho}\right)_S = \rho v(\rho)^2 = \rho\left(\frac{\lambda f_B(\rho)}{2\sin(\theta/2)}\right)^2$$

$$\boxed{p(\rho) = p_{sat} + \left(\frac{\lambda}{2\sin(\theta/2)}\right)^2\int_{\rho_{sat}}^{\rho}\rho' f_B(\rho')^2\,d\rho'}$$

L'équation d'état s'obtient comme **intégrale d'une fonction de ρ** (ρ fB²), λ apparaissant dans le préfacteur.

## Bilan

**Méthodes à retenir** :

- Premier principe monobare (δQ = m cp dT) et lecture d'un pic de cp sur T(t) (Q1) ; diagrammes de phase et transitions (ordre 1 vs transition λ) (Q2) ; critère quantique Λ ∼ a avec Λ = h/√(3 mHe kB T) ∝ T^(−1/2) (Q4).
- Nucléation : barrière ΔE(r), rayon critique rc = 2γ/(psat−p), barrière ΔE* = 16πγ³/[3(psat−p)²] ; loi d'Arrhenius Γ = Γ0 e^(−ΔE*/kBT) ; statistique exponentielle Σ(t) = 1−e^(−ΓVt) ; pression de cavitation pc → −∞ quand T → 0, |pc| max pour V, τ min (Q5–Q9).
- Van der Waals : p = NkBT/(V−Nb) − aN²/V², p < 0 sous T* = 8a/(27kBb) ; hydrostatique de la sève, pression négative au-delà de z* = p0/(ρg) ≈ 10 m (Q10–Q12).
- Métastabilité acoustique : durée T/2 = 1/(2f), taille du foyer δx ≃ v/f (Q13) ; Clausius–Mossotti linéarisée δn/(n−1) = δρ/ρ (Q14) ; Jamin : division d'amplitude, d = e sin2θi/√(nv²−sin²θi), Φ = (4πe/λ)√(nv²−sin²θi), δφ = (2π/λ)∫δn dl (Q15–Q19) ; faisceau gaussien wmin ≃ λ/θo, zR = πw²/λ (Q20).
- Diffusion Brillouin : conservations k~1+q~B = k~2, ω1+ΩB = ω2, puis q ≪ k ⇒ ΩB = (2ωv/c)sin(θ/2), fB ≈ 280 MHz à θ = π/2 (Q21) ; dispersion acoustique amortie Q ≈ Ω/v + iΓ0/2v (Q22) ; pression striction et battement de deux ondes : div f~ = −½ε0γe q² Re[E~1,0·E~2,0* e^{i(Ωt−qz)}] (Q23–Q26) ; réponse forcée η = q²/(Ω²−ΩB²+iΓBΩ) et gain lorentzien (Q27–Q29) ; intensité de pompe ~10¹² W/m², impulsions τl ≲ 0,5 µs, résolution ~1/τl (Q30–Q31) ; équation d'état p(ρ) = psat + (λ/(2sin(θ/2)))²∫ρ fB² dρ (Q32).

**Pré-requis à revoir** : premier principe et transitions de phase, nucléation et loi d'Arrhenius, équation de van der Waals, optique géométrique (lame mince, interférences), faisceaux gaussiens, relations de dispersion et collisions inélastiques, moyennes temporelles de battements, oscillateur forcé (susceptibilité complexe).

**Questions classiques transposables** : Q5–Q6 (nucléation goutte/bulle), Q8–Q9 (loi exponentielle, pression de cavitation), Q11 (T* de van der Waals), Q12 (pression négative de la sève), Q16–Q18 (lame mince et interféromètre), Q21 (diffusion Brillouin), Q25–Q28 (réponse forcée et gain paramétrique), Q32 (équation d'état par intégration de v(ρ)).

**Limites** : figures 1 à 6 en images non OCRisées ; ρ ≃ 145 kg/m³ lu sur l'axe de la figure 1(b) ; les questions appuyées sur des tracés sont traitées par la méthode et les ordres de grandeur du texte (voir la revue).
