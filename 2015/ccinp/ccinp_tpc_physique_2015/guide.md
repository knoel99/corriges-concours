# CCINP TPC — Physique 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Physique du concours CCINP, filière TPC, session 2015 (code TPCPH03, durée 4 h, calculatrice autorisée selon l'usage de la filière). Le sujet s'articule en **quatre parties indépendantes** qui parcourent les ondes et les transferts dans quatre domaines :

- **Partie I — Ondes lumineuses** (questions 4.a–5.d du sujet) : interférences à deux ondes produites par un interféromètre de Michelson — intensité résultante, différence de marche δ₀ = 2(ℓ₂−ℓ₁), lame d'épaisseur ε dans un bras, variation de puissance ΔP_max ;
- **Partie II — Oscillations mécaniques forcées** (questions 6.a–7.c) : pendule simple (masse m, longueur L, ω₀² = g/L) dont le point d'accroche A est animé de x₀(t) = X₀ cos(ωt) — équation du mouvement, régime sinusoïdal forcé, fonction de transfert x/x₀, résonance ;
- **Partie III — Ondes sonores** (tube de Kundt) : célérité c = √(γP₀/ρ) dans l'air, équation de propagation, tuyau terminé par un bouchon (onde stationnaire, nœuds de vitesse, fréquences propres, puissance acoustique) ;
- **Partie IV — Propagation thermique** : loi de Fick j = −D grad(C), équation de diffusion et séparation des variables, conditions aux limites C(0,t) = C(L,t), conduction dans un tuyau, loi de Newton Φ = K(T−Tₑ) et constante de temps τ′ = C/K.

**Notions mobilisées** : interférences et cohérence, différence de marche ; oscillateur harmonique amorti forcé, amplitude complexe, forme canonique du second ordre, résonance ; ondes acoustiques, réflexion sur paroi rigide, ondes stationnaires ; diffusion (équation de la chaleur), loi de Fick, loi de Newton.

**Difficulté et gestion du temps** : environ 30 questions en 4 h, soit ~8 minutes par question. Les questions de cours ou de formule directe (Q1, Q2, Q15, Q22, Q28) rapportent vite des points et ne doivent pas être manquées ; les questions de démonstration (Q5–Q7, Q13, Q23–Q24) demandent une rédaction soignée des étapes. Garder du temps pour les applications numériques (Q8, Q21, Q29).

**Limite de la source** : le texte source est une extraction du PDF à codage de police décalé (décodage manuel) ; les schémas (figures 1 à 7) et quelques valeurs numériques sont illisibles. Pour ces questions, la méthode est donnée et la réponse déductible du texte, avec la limite signalée (voir la revue).

## Partie I — Ondes lumineuses : interféromètre de Michelson

Cette partie commence par des rappels (principe de Huygens-Fresnel, sources synchrones, interférences à deux ondes) puis étudie l'interféromètre de Michelson : deux bras de longueurs ℓ₁ = OA et ℓ₂ = OB, une lame séparatrice de coefficient de réflexion en intensité R, une source laser ponctuelle monochromatique de longueur d'onde λ₀ dans le vide.

**Rappel de cours** : deux ondes lumineuses synchrones (même fréquence, différence de phase indépendante du temps à ε près) et de même amplitude interfèrent en un point M avec l'intensité résultante I = I₁ + I₂ + 2√(I₁I₂) cos Δφ, où Δφ = 2πδ/λ₀ est la différence de phase associée à la différence de marche δ. Dans un interféromètre de Michelson, chaque onde interférente parcourt un bras en aller-retour : δ₀ = 2(ℓ₂−ℓ₁).

### Q1 (sujet 4.a)
> [!INDICATION]
> La séparatrice partage l'intensité incidente : quelle fraction est réfléchie, quelle fraction est transmise (sans absorption) ?

> [!INDICATION]
> Chacune des deux ondes qui vont interférer a subi exactement une réflexion et une transmission : multiplier les deux coefficients.

#### Solution
La séparatrice a un coefficient de réflexion en intensité R et de transmission 1 − R. Chaque onde interférente a subi une réflexion et une transmission, donc :

$$\boxed{I = R(1-R)\,I_0}$$

### Q2 (sujet 4.b)
> [!INDICATION]
> Appliquer la formule d'interférences à deux ondes synchrones de même intensité I₀ en M.

> [!INDICATION]
> Exprimer la différence de phase en fonction de la différence de marche δ₀ = 2(ℓ₂−ℓ₁) (aller-retour dans chaque bras) et de λ₀.

#### Solution
Les deux ondes sont synchrones et de même intensité I₀, donc :

$$I(M) = I_0 + I_0 + 2I_0\cos\Delta\varphi$$

avec Δφ = 2πδ₀/λ₀ et δ₀ = 2(ℓ₂−ℓ₁) :

$$\boxed{I = 2I_0\left[1+\cos\left(\frac{2\pi\delta_0}{\lambda_0}\right)\right]}$$

$$\boxed{\delta_0 = 2(\ell_2 - \ell_1)}$$

> [!METHODE]
> Interférences à deux ondes de même amplitude : I = 2I₀(1 + cos Δφ) = 4I₀ cos²(Δφ/2) ; franges brillantes quand δ = mλ₀, sombres quand δ = (m+1/2)λ₀.

### Q3 (sujet 4.c)
> [!INDICATION]
> C'est une question d'admission : relire l'énoncé, qui donne les nouvelles longueurs de bras en fonction de ε.

#### Solution
Lors du passage d'une lame d'épaisseur ε dans le bras 1, on admet :

$$\ell'_1 = \ell_1\left(1-\frac{\varepsilon}{2}\right)$$

$$\ell'_2 = \ell_2\left(1+\frac{\varepsilon}{2}\right)$$

### Q4 (sujet 4.d)
> [!INDICATION]
> Réécrire le résultat de Q2 en faisant apparaître λ₀ ; reconnaître un spectre cannelé.

#### Solution
$$I(\lambda_0) = 2I_0\left[1+\cos\left(\frac{2\pi\delta_0}{\lambda_0}\right)\right]$$

Franges brillantes (I = 4I₀) si δ₀ = mλ₀ ; franges sombres (I = 0) si δ₀ = (m+1/2)λ₀. Le spectre transmis est un peigne de fréquences de pas c/δ₀.

### Q5 (sujet 5.a)
> [!INDICATION]
> La différence de marche se calcule toujours par δ = 2(ℓ′₂ − ℓ′₁) ; développer avec les expressions de Q3.

#### Solution
$$\delta = 2(\ell'_2-\ell'_1) = 2\left[\ell_2\left(1+\frac{\varepsilon}{2}\right)-\ell_1\left(1-\frac{\varepsilon}{2}\right)\right]$$

$$\boxed{\delta = \delta_0 + \varepsilon(\ell_1+\ell_2)}$$

> [!PIEGE]
> Ne pas oublier le facteur 2 de l'aller-retour : δ = 2(ℓ′₂ − ℓ′₁), pas ℓ′₂ − ℓ′₁.

### Q6 (sujet 5.b)
> [!INDICATION]
> Écrire ΔI = I(δ) − I(δ₀) avec la formule de Q2, puis linéariser la différence de cosinus avec la formule du sujet cos a − cos b = −2 sin[(a+b)/2] sin[(a−b)/2].

#### Solution
$$\Delta I = 2I_0\left[\cos\left(\frac{2\pi\delta}{\lambda_0}\right)-\cos\left(\frac{2\pi\delta_0}{\lambda_0}\right)\right]$$

$$\boxed{\Delta I = -4I_0\sin\left(\frac{\pi(\delta+\delta_0)}{\lambda_0}\right)\sin\left(\frac{\pi(\delta-\delta_0)}{\lambda_0}\right)}$$

### Q7 (sujet 5.c)
> [!INDICATION]
> La puissance reçue est proportionnelle à l'intensité (même surface de récepteur) : écrire ΔP/P₀ = ΔI/I₀.

> [!INDICATION]
> Majorer |ΔI| avec |sin x| ≤ |x| (ε petit devant λ₀/(ℓ₁+ℓ₂)) pour obtenir ΔP_max.

#### Solution
$$\frac{\Delta I}{I_0} = \frac{\Delta P}{P_0}$$

|ΔI|max = 4I₀ |sin[πε(ℓ₁+ℓ₂)/λ₀]| ≈ 4π ε(ℓ₁+ℓ₂) I₀/λ₀, donc :

$$\boxed{\Delta P_{\max} = \frac{4\pi\varepsilon(\ell_1+\ell_2)}{\lambda_0}\,P_0}$$

> [!METHODE]
> Toute variation d'intensité se traduit en variation de puissance par la proportionnalité ΔP/P₀ = ΔI/I₀ (récepteur linéaire).

### Q8 (sujet 5.d)
> [!INDICATION]
> Sur le graphique de l'énoncé, repérer une frange brillante (ou sombre) d'ordre m : δ₀ = mλ₀ (ou (m+1/2)λ₀), avec δ₀ = 2(ℓ₂−ℓ₁).

#### Solution
Frange brillante d'ordre m : λ₀ = 2(ℓ₂−ℓ₁)/m ; frange sombre : λ₀ = 2(ℓ₂−ℓ₁)/(m+1/2). La figure étant illisible dans l'extraction, aucune valeur numérique n'est donnée : la méthode est la réponse.

## Partie II — Oscillations mécaniques forcées (pendule)

**Rappel de cours** : pour un oscillateur harmonique amorti forcé, d'équation ẍ + (1/τ)ẋ + ω₀²x = f(t), on cherche en régime sinusoïdal forcé une solution de même fréquence que l'excitation, en passant par les amplitudes complexes (d/dt → jω). La fonction de transfert H(jω) = X/F s'écrit sous forme canonique H = H₀/(1 − u² + 2jzu) avec u = ω/ω₀ ; le module présente une résonance si le facteur de qualité Q = ω₀τ est suffisant.

### Q9 (sujet 6.a)
> [!INDICATION]
> Faire le bilan des forces sur la masse m (poids, tension, frottement fluide) et projeter sur l'axe horizontal ; à petits angles, sin θ ≈ (x−x₀)/L.

> [!INDICATION]
> Poser ω₀² = g/L pour obtenir l'équation canonique de l'oscillateur amorti.

#### Solution
La composante horizontale de la tension vaut −T sin θ ≈ −(mg/L)(x−x₀), et le frottement fluide vaut −(m/τ)ẋ. Le PFD projeté sur l'axe horizontal donne :

$$m\ddot{x} = -\frac{m}{\tau}\dot{x} - m\omega_0^2(x-x_0)$$

$$\boxed{\ddot{x} + \frac{1}{\tau}\dot{x} + \omega_0^2(x-x_0) = 0 \qquad,\qquad \omega_0^2 = \frac{g}{L}}$$

### Q10 (sujet 6.b)
> [!INDICATION]
> Exprimer la force de rappel à partir de la composante horizontale de la tension (petits angles).

> [!INDICATION]
> Le frottement fluide est proportionnel à la vitesse : l'exprimer avec le coefficient τ.

#### Solution
$$F_{\text{rappel}} = -m\omega_0^2\,(x-x_0)$$

$$F_{\text{frottement}} = -\frac{m}{\tau}\,\dot{x}$$

### Q11 (sujet 6.c)
> [!INDICATION]
> En régime sinusoïdal forcé, poser x₀ = X₀ e^{jωt} et chercher x = X e^{jωt} : remplacer d/dt par jω dans l'équation de Q9.

#### Solution
$$\left(-\omega^2 + \frac{j\omega}{\tau} + \omega_0^2\right)X = \omega_0^2 X_0$$

### Q12 (sujet 7.a)
> [!INDICATION]
> La solution particulière sinusoïdale s'obtient en prenant la partie réelle de l'amplitude complexe.

#### Solution
$$x(t) = \mathrm{Re}\left[X\,e^{j\omega t}\right]$$

### Q13 (sujet 7.b)
> [!INDICATION]
> Diviser l'équation complexe de Q11 par X₀ : faire apparaître la fonction de transfert x/x₀.

#### Solution
$$\boxed{\frac{x}{x_0} = \frac{\omega_0^2}{\omega_0^2 - \omega^2 + \frac{j\omega}{\tau}}}$$

(Remarque : pour l'élongation relative u = x − x₀, on obtient u/x₀ = ω²/(ω₀² − ω² + jω/τ), forme imprimée dans l'énoncé si le numérateur se lit ω².)

> [!PIEGE]
> Ne pas confondre x (abscisse absolue de la masse) et x − x₀ (élongation relative) : le numérateur de la fonction de transfert n'est pas le même.

### Q14 (sujet 7.c)
> [!INDICATION]
> Mettre H sous forme canonique en divisant numérateur et dénominateur par ω₀² et en posant u = ω/ω₀.

> [!INDICATION]
> Le module se lit sur le dénominateur ; la résonance d'amplitude existe si ω₀τ > 1, à u_r voisin de 1.

#### Solution
$$H(j\omega) = \frac{1}{1 - u^2 + \frac{ju}{\omega_0\tau}}$$

$$|H| = \frac{1}{\sqrt{(1-u^2)^2 + \left(\frac{u}{\omega_0\tau}\right)^2}}$$

Résonance si ω₀τ > 1, à u_r = √(1 − 1/(2ω₀²τ²)) ; allure : passe-bas avec pic de gain |H|max = ω₀τ/√(1 − 1/(4ω₀²τ²)) près de u = 1, décroissance en 1/u² ensuite ; phase de 0 à −π.

## Partie III — Ondes sonores dans un tuyau fermé (tube de Kundt)

**Rappel de cours** : dans un gaz parfait, une onde sonore longitudinale résulte du couplage de l'équation d'Euler linéarisée (ρ ∂v/∂t = −∂p/∂z) et de la loi adiabatique (p = c²ρ′), avec c = √(γP₀/ρ). À une extrémité fermée (bouchon), la vitesse s'annule : l'onde réfléchie y est en opposition de phase pour la vitesse (ventre de pression), ce qui crée une onde stationnaire et quantifie les fréquences propres d'un tuyau fermé : fₙ = nc/(2L).

### Q15 (sujet, milieu de propagation)
> [!INDICATION]
> Dans un gaz parfait, la célérité du son vaut c = √(γrT/M) = √(γP₀/ρ) (transformation adiabatique).

> [!INDICATION]
> Application numérique avec γ = 1,4, P₀ = 1,013×10⁵ Pa, ρ = 1,29 kg·m⁻³.

#### Solution
$$c = \sqrt{\frac{\gamma P_0}{\rho}}$$

$$\boxed{c = \sqrt{\frac{1{,}4 \times 1{,}013\times 10^5}{1{,}29}} \approx 331\ \mathrm{m\cdot s^{-1}}}$$

(cohérent avec ≈ 340 m/s donné dans le tableau de données du sujet).

### Q16 (sujet, équations de propagation)
> [!INDICATION]
> Combiner l'équation d'Euler linéarisée et la loi adiabatique pour éliminer la surpression ou la vitesse.

#### Solution
ρ ∂v/∂t = −∂p/∂z et p = c²ρ′ avec ρ′ = −ρ ∂ξ/∂z conduisent à l'équation de d'Alembert :

$$\boxed{\frac{\partial^2 p}{\partial t^2} - c^2\frac{\partial^2 p}{\partial z^2} = 0}$$

Solutions : p = f(z−ct) + g(z+ct) (ondes progressives aller et retour).

### Q17 (sujet 3.1)
> [!INDICATION]
> Le tuyau contient l'onde incidente et l'onde réfléchie sur le bouchon : le milieu étant linéaire, sommer les vitesses.

#### Solution
$$\boxed{v(M,t) = v_1(M,t) + v_2(M,t)}$$

### Q18 (sujet 3.2)
> [!INDICATION]
> Sur la tranche comprise entre S et S′ (S ≃ S′), la vitesse moyenne est la demi-somme des vitesses aux faces.

#### Solution
$$\boxed{v = \frac{v_1 + v_2}{2}}$$

### Q19 (sujet 3.3)
> [!INDICATION]
> Au bouchon (z = L, paroi rigide), la vitesse du fluide est nulle : quelle condition cela impose-t-il à la somme v₁ + v₂ ?

#### Solution
v(L,t) = 0 à chaque instant, donc l'onde réfléchie y est en opposition de phase pour la vitesse :

$$\boxed{U_r = -U_i}$$

La pression y est en ventre. Le tuyau est le siège d'une onde stationnaire.

### Q20 (sujet 3.4)
> [!INDICATION]
> Écrire vᵢ et vᵣ sous forme complexe (progressives directe et rétrograde) avec les mêmes amplitude et pulsation.

> [!INDICATION]
> Imposer v(L,t) = 0 : en déduire la quantification de k, puis les fréquences propres.

#### Solution
$$v_i = V e^{j(\omega t - kz)}$$

$$v_r = -V e^{j(\omega t + kz)}$$

La condition v(L,t) = 0 impose sin(kL) = 0 :

$$\boxed{k = \frac{n\pi}{L} \qquad,\qquad f_n = \frac{nc}{2L} \qquad,\qquad \lambda_n = \frac{2L}{n}}$$

> [!METHODE]
> Tuyau fermé à une extrémité : nœud de vitesse et ventre de pression au bouchon, fréquences fₙ = nc/(2L) (tuyau ouvert à l'autre extrémité : fₙ = (2n+1)c/(4L)).

### Q21 (sujet 3.5–3.7)
> [!INDICATION]
> Pour une onde progressive, la relation d'Euler linéarisée donne p = ρcv (surpression et vitesse en phase).

> [!INDICATION]
> La puissance acoustique moyenne est le produit de l'intensité par la section : I = (1/2)ρcω²U², donc ⟨P⟩ = (1/2)ρcSω²U².

#### Solution
$$\boxed{\langle P\rangle = \frac{1}{2}\rho c S\,\omega^2 U^2 = 2\pi^2 \rho c S f^2 U^2}$$

(formule du sujet Tr = (1/2)cρSf²U², et Pf s'en déduit avec le coefficient de réflexion). Les valeurs Cx et S de l'application numérique étant illisibles dans l'extraction, on garde la forme littérale avec ρ = 1{,}29 kg·m⁻³.

## Partie IV — Propagation thermique et diffusion

**Rappel de cours** : la loi de Fick j = −D grad(C) et le bilan de matière sur une tranche donnent l'équation de diffusion ∂C/∂t = D ∂²C/∂x². Par séparation des variables C = C₀ + f(x)g(t), on obtient des modes en cos(kx), sin(kx) amortis en e^{−t/τ} avec τ = 1/(Dk²) ; les conditions aux limites quantifient k. Pour le refroidissement d'un corps (capacité C) échangeant avec un extérieur à Tₑ selon la loi de Newton Φ = K(T−Tₑ), le premier principe donne dT/dt + (T−Tₑ)/τ′ = Φ_th/C avec τ′ = C/K.

### Q22 (sujet, loi de Fick)
> [!INDICATION]
> La loi de Fick est donnée ; écrire le bilan de particules sur une tranche [x, x+dx] de section S.

#### Solution
Loi de Fick : j = −D grad(C). Le bilan sur la tranche donne :

$$\boxed{\frac{\partial C}{\partial t} - D\frac{\partial^2 C}{\partial x^2} = 0}$$

### Q23 (sujet, séparation des variables)
> [!INDICATION]
> Poser C = C₀ + f(x)g(t) dans l'équation de diffusion et séparer les variables : g′/g = D f″/f = constante négative −1/τ.

> [!INDICATION]
> Quelles sont les solutions élémentaires en temps (exponentielle décroissante) et en espace (cosinus et sinus) ?

#### Solution
$$g(t) = e^{-t/\tau} \qquad,\qquad f(x) = A\cos(kx)+B\sin(kx) \quad\text{avec}\quad Dk^2 = \frac{1}{\tau}$$

$$\boxed{C(x,t) = C_0 + \left[A\cos(kx)+B\sin(kx)\right]e^{-t/\tau}}$$

### Q24 (sujet, constante de temps et CL)
> [!INDICATION]
> Relier τ à D et k via la séparation ; utiliser C(0,t) = C(L,t) = C₀ pour quantifier k.

#### Solution
$$\boxed{\tau = \frac{1}{Dk^2}}$$

C(0,t) = C(L,t) = C₀ impose f(0) = f(L) = 0, donc A = 0 et sin(kL) = 0 :

$$\boxed{k = \frac{n\pi}{L} \qquad,\qquad \tau_n = \frac{L^2}{D\,n^2\pi^2}}$$

> [!PIEGE]
> Ne pas oublier que C₀ est la valeur commune des conditions aux limites en x = 0 et x = L : c'est la moyenne (constante) du profil.

### Q25 (sujet, hypothèses du tuyau de chaleur)
> [!INDICATION]
> Quelles sont les hypothèses classiques d'un bilan de conduction dans un tuyau (conduction seule, température uniforme par tranche) ?

#### Solution
Hypothèses : transferts **uniquement par conduction** dans le tuyau (loi de Fourier) ; température **uniforme dans chaque tranche** (volume dV = S dz, masse dm) ; la paroi de volume Vp échange avec l'extérieur à Tₑ. On note Vs(z) le volume du tuyau, V₀ le volume total, mᵢ la masse de l'élément considéré.

### Q26 (sujet, volume du tuyau)
> [!INDICATION]
> Le volume du fluide dans le tuyau est la différence du volume total et du volume de la paroi.

#### Solution
$$V_s(z=0) = V_0 - V_p(z=0)$$

$$\boxed{V_s(z=0) = 8{,}0\times10^{-3} - 7{,}5\times10^{-3} = 5{,}0\times10^{-4}\ \mathrm{m^3}}$$

### Q27 (sujet, longueur du tuyau)
> [!INDICATION]
> En régime permanent, le flux conductif est le même en toute section : le profil de température est linéaire entre les deux extrémités.

#### Solution
L est une donnée de l'énoncé (non lisible dans l'extraction) ; en régime permanent, Φ = −λS dT/dz constant, donc T(z) = T(0) + [T(L)−T(0)] z/L.

### Q28 (sujet 1.1–1.2, loi de Newton et bilan)
> [!INDICATION]
> La loi de Newton est donnée : Φ_{p→e} = K_{pe}(T−Tₑ). Appliquer le premier principe au corps de capacité C recevant Φ_th.

> [!INDICATION]
> Faire apparaître la constante de temps τ′ = C/K_{pe}.

#### Solution
$$\Phi_{p\to e} = K_{pe}\,(T - T_e)$$

$$C\frac{dT}{dt} = -K_{pe}(T-T_e) + \Phi_{th}$$

$$\boxed{\frac{dT}{dt} + \frac{T-T_e}{\tau'} = \frac{\Phi_{th}}{C} \qquad,\qquad \tau' = \frac{C}{K_{pe}}}$$

### Q29 (sujet 1.3–1.4, solution et AN)
> [!INDICATION]
> Équation linéaire du premier ordre : solution = régime permanent + exponentielle de constante de temps τ′.

> [!INDICATION]
> Avec K_{pe} = 16,8 W/K, C = 3,0×10⁵ J/K, Φ_th = 100 W, Tₑ = 20 °C : calculer τ′ puis la température finale T(∞) = Tₑ + Φ_th/K_{pe}.

#### Solution
$$\boxed{T(t) = T_e + \frac{\Phi_{th}}{K_{pe}} + \left(T_0 - T_e - \frac{\Phi_{th}}{K_{pe}}\right)e^{-t/\tau'}}$$

$$\boxed{\tau' = \frac{3{,}0\times10^5}{16{,}8} \approx 1{,}79\times10^4\ \mathrm{s} \approx 4{,}96\ \mathrm{h}}$$

$$T(\infty) = 20 + \frac{100}{16{,}8} \approx 26{,}0\ ^\circ\mathrm{C}$$

> [!METHODE]
> Refroidissement/chauffage Newtonien : τ′ = C/K et T(∞) = Tₑ + Φ_th/K ; la constante de temps ne dépend pas du flux imposé.

### Q30 (sujet 1.6, coefficient combiné)
> [!INDICATION]
> Convection et rayonnement sont deux canaux de transfert en parallèle : sommer les conductances.

#### Solution
$$\boxed{\Phi_{p\to e} = K_{comb}\,(T - T_e) \qquad,\qquad K_{comb} = K_{pe} + K_{ray}}$$

### Q31 (sujet 1.7, puissance du milieu)
> [!INDICATION]
> Exprimer la puissance cédée Φ = K(T_f−Tₑ) avec K = C/τ′.

#### Solution
$$\boxed{\Phi = \frac{C}{\tau'}\left(T_f - T_e\right) = K_{comb}\,(T_f - T_e)}$$

## Bilan

**Méthodes à retenir** :

- **Interférences** (Q1–Q8) : I = I₁+I₂+2√(I₁I₂)cos Δφ, Δφ = 2πδ/λ₀ ; Michelson : δ₀ = 2(ℓ₂−ℓ₁) ; lame d'épaisseur ε → δ = δ₀+ε(ℓ₁+ℓ₂) ; ΔP/P₀ = ΔI/I₀, ΔP_max = 4πε(ℓ₁+ℓ₂)P₀/λ₀ ; formule cos a − cos b du sujet.
- **Oscillateur forcé** (Q9–Q14) : ẍ + (1/τ)ẋ + ω₀²(x−x₀) = 0, ω₀² = g/L ; passage en amplitude complexe (d/dt → jω) ; x/x₀ = ω₀²/(ω₀²−ω²+jω/τ), u/x₀ = ω²/(ω₀²−ω²+jω/τ) ; forme canonique H = 1/(1−u²+ju/(ω₀τ)), résonance si ω₀τ > 1.
- **Ondes sonores** (Q15–Q21) : c = √(γP₀/ρ) ≈ 331 m/s ; d'Alembert ∂²p/∂t² = c²∂²p/∂z² ; tuyau fermé : v = v₁+v₂, v(L,t)=0, U_r = −U_i, k = nπ/L, fₙ = nc/(2L) ; ⟨P⟩ = ½ρcSω²U².
- **Diffusion et thermique** (Q22–Q31) : j = −D grad C, ∂C/∂t = D∂²C/∂x² ; C = C₀ + [A cos kx + B sin kx]e^{−t/τ}, τ = 1/(Dk²), k = nπ/L ; Newton : dT/dt + (T−Tₑ)/τ′ = Φ_th/C, τ′ = C/K ≈ 1,8×10⁴ s, T(∞) ≈ 26 °C ; K_comb = K_pe + K_ray.

**Pré-requis à revoir** : interférences à deux ondes et différence de marche ; oscillateur harmonique amorti forcé et nombres complexes ; propagation acoustique et ondes stationnaires dans les tuyaux ; équation de diffusion, séparation des variables, conditions aux limites ; premier principe et loi de Newton en thermique.

**Questions classiques transposables** : Q2 (formule d'interférences), Q7 (proportionnalité ΔP/P₀ = ΔI/I₀), Q13 (fonction de transfert d'un oscillateur forcé), Q20 (fréquences propres d'un tuyau fermé), Q23–Q24 (modes de diffusion), Q28–Q29 (constante de temps thermique et régime permanent).

**Limites** : figures 1 à 7 et quelques données numériques (λ₀ de l'AN graphique de Q8, L du tuyau de Q27, Cx et S de l'AN de Q21, T₀ de Q29) illisibles dans l'extraction texte : méthodes données, réponses déductibles du texte, aucune valeur inventée (détail dans la revue).
