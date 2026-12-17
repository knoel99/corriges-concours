# CCINP TPC — Physique 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Physique du concours CCINP, filière TPC, session 2015 (code TPCPH03, durée 4 h). Le sujet s'articule en **quatre parties indépendantes** qui parcourent les ondes dans quatre domaines :

- **Partie I — Ondes lumineuses** : interférences à deux ondes produites par un interféromètre de Michelson (intensité résultante, différence de marche, lame d'épaisseur ε dans un bras, variation de puissance) ;
- **Partie II — Oscillations mécaniques forcées** : pendule simple de masse m et de longueur L dont le point d'accroche A est animé d'un mouvement sinusoïdal x₀(t) = X₀ cos(ωt) (équation du mouvement, régime sinusoïdal forcé, fonction de transfert, résonance) ;
- **Partie III — Ondes sonores** : propagation dans l'air (célérité c = √(γP₀/ρ)), ondes dans un tuyau terminé par un bouchon (tube de Kundt : superposition, onde stationnaire, nœuds, puissance acoustique) ;
- **Partie IV — Propagation thermique** : loi de Fick et équation de diffusion, résolution par séparation des variables avec conditions aux limites périodiques, conduction dans un tuyau, loi de Newton de refroidissement.

Environ **30 questions** réparties en sous-sections numérotées du sujet (4.a–5.d, 6.a–7.c, etc.) ; la numérotation d'origine, partiellement illisible dans l'extraction, est rappelée entre parenthèses sous la forme Qn.

**Limite de la source** : le texte source est une extraction du PDF dont les polices ont un codage décalé (décodage manuel effectué) ; les schémas (figures 1 à 7) et quelques valeurs numériques sont illisibles. Pour ces questions, la méthode est donnée et la réponse déductible du texte est indiquée, avec la limite signalée (voir la revue).

## Partie I — Ondes lumineuses : interféromètre de Michelson

On note ℓ₁ = OA et ℓ₂ = OB les longueurs des deux bras de l'interféromètre, λ₀ la longueur d'onde dans le vide de la source (laser) ponctuelle monochromatique, et R le coefficient de réflexion en intensité de la lame séparatrice.

### Q1 (sujet 4.a)
#### Solution
La séparatrice se comporte, sans absorption, comme un diviseur d'intensité : réflexion R, transmission 1 − R. Chacune des deux ondes qui interférent en M a subi une réflexion et une transmission, donc :

$$\boxed{I = R(1-R)\,I_0}$$

### Q2 (sujet 4.b)
#### Solution
Les deux ondes issues de la séparatrice sont synchrones et de même intensité I₀. L'intensité résultante en M vaut I₁ + I₂ + 2√(I₁I₂) cos Δφ, avec la différence de phase Δφ = 2πδ₀/λ₀ :

$$\boxed{I = 2I_0\left[1+\cos\left(\frac{2\pi\delta_0}{\lambda_0}\right)\right]}$$

La différence de marche entre les deux bras (aller-retour) est :

$$\boxed{\delta_0 = 2(\ell_2 - \ell_1)}$$

### Q3 (sujet 4.c)
#### Solution
Lors du passage d'une lame d'épaisseur ε dans le bras 1 de l'interféromètre, on admet :

$$\ell'_1 = \ell_1\left(1-\frac{\varepsilon}{2}\right)$$

$$\ell'_2 = \ell_2\left(1+\frac{\varepsilon}{2}\right)$$

### Q4 (sujet 4.d)
#### Solution
En fonction de la longueur d'onde de la source, l'intensité résultante s'écrit :

$$I(\lambda_0) = 2I_0\left[1+\cos\left(\frac{2\pi\delta_0}{\lambda_0}\right)\right]$$

Franges brillantes (I = 4I₀) lorsque δ₀ = mλ₀ ; franges sombres (I = 0) lorsque δ₀ = (m + 1/2)λ₀. Le spectre transmis est donc cannelé (peigne de fréquences de pas c/δ₀).

### Q5 (sujet 5.a)
#### Solution
La nouvelle différence de marche est δ = 2(ℓ′₂ − ℓ′₁), donc :

$$\delta = 2\left[\ell_2\left(1+\frac{\varepsilon}{2}\right)-\ell_1\left(1-\frac{\varepsilon}{2}\right)\right]$$

$$\boxed{\delta = \delta_0 + \varepsilon(\ell_1+\ell_2)}$$

### Q6 (sujet 5.b)
#### Solution
Par définition ΔI = I(δ) − I(δ₀) :

$$\Delta I = 2I_0\left[\cos\left(\frac{2\pi\delta}{\lambda_0}\right)-\cos\left(\frac{2\pi\delta_0}{\lambda_0}\right)\right]$$

Avec la formule donnée cos a − cos b = −2 sin[(a+b)/2] sin[(a−b)/2] :

$$\boxed{\Delta I = -4I_0\sin\left(\frac{\pi(\delta+\delta_0)}{\lambda_0}\right)\sin\left(\frac{\pi(\delta-\delta_0)}{\lambda_0}\right)}$$

### Q7 (sujet 5.c)
#### Solution
La puissance reçue par un récepteur est proportionnelle à l'intensité (même surface éclairée), donc :

$$\boxed{\frac{\Delta I}{I_0} = \frac{\Delta P}{P_0}}$$

Le maximum de |ΔI| vaut 4I₀ |sin[πε(ℓ₁+ℓ₂)/λ₀]|, soit, ε étant petit, 4π ε(ℓ₁+ℓ₂) I₀/λ₀. D'où :

$$\boxed{\Delta P_{\max} = \frac{4\pi\varepsilon(\ell_1+\ell_2)}{\lambda_0}\,P_0}$$

### Q8 (sujet 5.d)
#### Solution
Application numérique à partir du graphique de l'énoncé (figure illisible dans l'extraction) : une frange brillante d'ordre m impose δ₀ = mλ₀, une frange sombre impose δ₀ = (m + 1/2)λ₀, d'où :

$$\lambda_0 = \frac{2(\ell_2-\ell_1)}{m}\quad\text{ou}\quad \lambda_0 = \frac{2(\ell_2-\ell_1)}{m+1/2}$$

Aucune valeur numérique n'est déduite de la figure illisible ; la méthode ci-dessus est la réponse attendue.

## Partie II — Oscillations mécaniques forcées (pendule)

On considère un pendule simple de masse m et de longueur L, dont le point d'accroche A a pour abscisse x₀(t) ; la masse a pour abscisse x(t) et l'angle avec la verticale est θ. Le système est soumis à un frottement fluide et on pose ω₀² = g/L. On se place dans le cas des petites oscillations.

### Q9 (sujet 6.a)
#### Solution
Bilan des forces sur la masse m (poids, tension du fil, frottement fluide −(m/τ)ẋ) ; à petits angles, la composante horizontale de la tension vaut −(mg/L)(x − x₀). La projection sur l'axe horizontal donne :

$$m\ddot{x} = -\frac{m}{\tau}\dot{x} - m\frac{g}{L}(x-x_0)$$

avec ω₀² = g/L :

$$\boxed{\ddot{x} + \frac{1}{\tau}\dot{x} + \omega_0^2(x-x_0) = 0 \qquad,\qquad \omega_0^2 = \frac{g}{L}}$$

### Q10 (sujet 6.b)
#### Solution
Force de rappel (composante horizontale de la tension) :

$$F_{\text{rappel}} = -m\omega_0^2\,(x-x_0)$$

Force de frottement fluide (proportionnelle à la vitesse) :

$$F_{\text{frottement}} = -\frac{m}{\tau}\,\dot{x}$$

### Q11 (sujet 6.c)
#### Solution
En régime sinusoïdal forcé, on pose x₀(t) = X₀ e^{jωt} et on cherche une solution particulière x(t) = X e^{jωt}. En notation complexe (d/dt → jω, d²/dt² → −ω²), l'équation de Q9 devient :

$$\left(-\omega^2 + \frac{j\omega}{\tau} + \omega_0^2\right)X = \omega_0^2 X_0$$

### Q12 (sujet 7.a)
#### Solution
La solution particulière cherchée est la partie réelle :

$$x(t) = \mathrm{Re}\left[X\,e^{j\omega t}\right]$$

### Q13 (sujet 7.b)
#### Solution
Avec x₀(t) = X₀ cos(ωt), le rapport des amplitudes complexes vaut, d'après Q11 :

$$\boxed{\frac{x}{x_0} = \frac{\omega_0^2}{\omega_0^2 - \omega^2 + \frac{j\omega}{\tau}}}$$

(Remarque : pour l'élongation relative u = x − x₀, on obtient u/x₀ = ω²/(ω₀² − ω² + jω/τ), forme imprimée dans l'énoncé si le numérateur est lu ω².)

### Q14 (sujet 7.c)
#### Solution
En posant u = ω/ω₀, la fonction de transfert s'écrit sous forme canonique :

$$H(j\omega) = \frac{x}{x_0} = \frac{1}{1 - u^2 + \frac{ju}{\omega_0\tau}}$$

Son module vaut :

$$|H| = \frac{1}{\sqrt{(1-u^2)^2 + \left(\frac{u}{\omega_0\tau}\right)^2}}$$

C'est un passe-bas présentant une résonance d'amplitude si ω₀τ > 1, à la pulsation réduite u_r = √(1 − 1/(2ω₀²τ²)) ; la phase varie de 0 à −π. Allure des courbes : gain maximal |H|max = ω₀τ/√(1 − 1/(4ω₀²τ²)) au voisinage de u = 1, puis décroissance en 1/u².

## Partie III — Ondes sonores dans un tuyau fermé (tube de Kundt)

Le milieu de propagation est l'air : masse volumique ρ = 1{,}29 kg·m⁻³, pression P₀ = 1{,}013×10⁵ Pa, coefficient adiabatique γ = 1,4. Des ondes sonores sont excitées dans un tuyau de longueur L terminé par un bouchon (extrémité fermée en z = L).

### Q15 (sujet, milieu de propagation)
#### Solution
Pour un gaz parfait subissant une transformation adiabatique (pV^γ = constante), la célérité du son est :

$$c = \sqrt{\frac{\gamma P_0}{\rho}}$$

Application numérique :

$$\boxed{c = \sqrt{\frac{1{,}4 \times 1{,}013\times 10^5}{1{,}29}} \approx 331\ \mathrm{m\cdot s^{-1}}}$$

(cohérent avec la valeur ≈ 340 m/s du tableau de données du sujet).

### Q16 (sujet, équations de propagation)
#### Solution
En linéarisant les équations d'Euler (ρ ∂v/∂t = −∂p/∂z) et la loi adiabatique (p = c²ρ′ avec ρ′ = −ρ ∂ξ/∂z), on obtient l'équation de d'Alembert pour la surpression p :

$$\boxed{\frac{\partial^2 p}{\partial t^2} - c^2\frac{\partial^2 p}{\partial z^2} = 0}$$

Solutions : ondes progressives p = f(z − ct) + g(z + ct).

### Q17 (sujet 3.1)
#### Solution
Le tuyau étant le siège d'une onde incidente et d'une onde réfléchie sur le bouchon, la vitesse en un point M du milieu est la somme des deux vitesses :

$$\boxed{v(M,t) = v_1(M,t) + v_2(M,t)}$$

### Q18 (sujet 3.2)
#### Solution
Sur une tranche de fluide comprise entre les surfaces S et S′ (S ≃ S′), la vitesse moyenne est la demi-somme des vitesses aux deux faces :

$$\boxed{v = \frac{v_1 + v_2}{2}}$$

### Q19 (sujet 3.3)
#### Solution
Le bouchon en z = L est une extrémité fermée : la vitesse du fluide y est nulle à chaque instant, v(L,t) = 0. L'onde réfléchie s'y superpose à l'onde incidente en opposition de phase pour la vitesse :

$$\boxed{U_r = -U_i}$$

La pression y est en revanche en ventre (maximale). Le tuyau est le siège d'une onde stationnaire.

### Q20 (sujet 3.4)
#### Solution
Ondes incidente et réfléchie :

$$v_i = V e^{j(\omega t - kz)}$$

$$v_r = -V e^{j(\omega t + kz)}$$ 

La condition v(L,t) = 0 impose sin(kL) = 0, soit k = nπ/L. Fréquences propres du tuyau fermé :

$$\boxed{k = \frac{n\pi}{L} \qquad,\qquad f_n = \frac{nc}{2L} \qquad,\qquad \lambda_n = \frac{2L}{n}}$$

### Q21 (sujet 3.5–3.7)
#### Solution
Pour une onde progressive, la relation d'Euler linéarisée donne p = ρ c v (surpression en phase avec la vitesse). La puissance acoustique moyenne transportée vaut, en notant S la section du tuyau et U l'amplitude de la vitesse :

$$\boxed{\langle P\rangle = \frac{1}{2}\rho c S\,\omega^2 U^2 = 2\pi^2 \rho c S f^2 U^2}$$

(formule du sujet : Tr = (1/2) c ρ S f² U², et Pf s'en déduit avec le coefficient de réflexion ; les valeurs numériques Cx et S de l'application numérique étant illisibles dans l'extraction, on garde la forme littérale avec ρ = 1{,}29 kg·m⁻³ ; aucune valeur n'est inventée).

## Partie IV — Propagation thermique et diffusion

### Q22 (sujet, loi de Fick)
#### Solution
Loi de Fick (donnée) : flux de particules j = −D grad(C). Le bilan de matière sur une tranche [x, x+dx] conduit à l'équation de diffusion vérifiée par C(x,t) :

$$\boxed{\frac{\partial C}{\partial t} - D\frac{\partial^2 C}{\partial x^2} = 0}$$

### Q23 (sujet, séparation des variables)
#### Solution
On cherche C(x,t) = C₀ + f(x)g(t), avec C₀ constante. La séparation des variables dans l'équation de diffusion impose g′/g = D f″/f = −1/τ, d'où :

$$g(t) = e^{-t/\tau}$$

$$f(x) = A\cos(kx) + B\sin(kx) \quad\text{avec}\quad Dk^2 = \frac{1}{\tau}$$

$$\boxed{C(x,t) = C_0 + \left[A\cos(kx)+B\sin(kx)\right]e^{-t/\tau}}$$

### Q24 (sujet, constante de temps et conditions aux limites)
#### Solution
La constante de temps s'exprime en fonction de D et de k :

$$\boxed{\tau = \frac{1}{Dk^2}}$$

Les conditions aux limites C(x=0,t) = C(x=L,t) = C₀ imposent f(0) = f(L) = 0, donc A = 0 et sin(kL) = 0, soit k quantifié :

$$\boxed{k = \frac{n\pi}{L} \qquad,\qquad \tau_n = \frac{L^2}{D\,n^2\pi^2}}$$

### Q25 (sujet, hypothèses du tuyau de chaleur)
#### Solution
Hypothèses retenues pour le tuyau de chaleur : les transferts thermiques s'y font **uniquement par conduction** (loi de Fourier) dans le tuyau ; la température est **uniforme dans chaque tranche** du tuyau (tranche de volume dV = S dz, de masse dm) ; la paroi, de volume Vp, échange avec l'extérieur à la température Tₑ. On note Vs(z) le volume du tuyau, Vp(z) celui de la paroi, V₀ le volume total et mᵢ la masse de l'élément considéré.

### Q26 (sujet, volume du tuyau)
#### Solution
Le volume du fluide dans le tuyau est la différence des volumes total et de paroi :

$$V_s(z=0) = V_0 - V_p(z=0)$$

$$\boxed{V_s(z=0) = 8{,}0\times10^{-3} - 7{,}5\times10^{-3} = 5{,}0\times10^{-4}\ \mathrm{m^3}}$$

### Q27 (sujet, longueur du tuyau)
#### Solution
La longueur L du tuyau est une donnée de l'énoncé (valeur non lisible dans l'extraction) ; elle intervient dans le bilan de flux aux extrémités : en régime permanent, le flux conductif entrant en z = 0 égale le flux sortant en z = L, ce qui fixe le profil de température linéaire T(z) = T₀ + (T_L − T₀)z/L.

### Q28 (sujet 1.1–1.2, loi de Newton et bilan)
#### Solution
Loi de Newton (donnée) : flux cédé par le corps (p) vers l'extérieur (e) :

$$\Phi_{p\to e} = K_{pe}\,(T - T_e)$$

Kₚₑ est un coefficient constant (dépendant des échanges dans le fluide extérieur). Le premier principe appliqué au corps de capacité thermique C, recevant en outre un flux Φ_th, donne :

$$
C\frac{dT}{dt} = -K_{pe}(T-T_e) + \Phi_{th}$$

$$\boxed{\frac{dT}{dt} + \frac{T-T_e}{\tau'} = \frac{\Phi_{th}}{C} \qquad,\qquad \tau' = \frac{C}{K_{pe}}}$$

### Q29 (sujet 1.3–1.4, solution et application numérique)
#### Solution
Solution de l'équation linéaire du premier ordre, avec T(0) = T₀ :

$$\boxed{T(t) = T_e + \frac{\Phi_{th}}{K_{pe}} + \left(T_0 - T_e - \frac{\Phi_{th}}{K_{pe}}\right)e^{-t/\tau'}}$$

Application numérique (Kₚₑ = 16{,}8 W·K⁻¹, C = 3{,}0×10⁵ J·K⁻¹, Φ_th = 100 W, Tₑ = 20 °C) :

$$\boxed{\tau' = \frac{C}{K_{pe}} = \frac{3{,}0\times10^5}{16{,}8} \approx 1{,}79\times10^4\ \mathrm{s} \approx 4{,}96\ \mathrm{h}}$$

$$T(\infty) = T_e + \frac{\Phi_{th}}{K_{pe}} = 20 + \frac{100}{16{,}8} \approx 26{,}0\ ^\circ\mathrm{C}$$

### Q30 (sujet 1.6, coefficient combiné)
#### Solution
Les échanges convectif (Kₚₑ) et radiatif se font en parallèle, donc le flux total vers l'extérieur s'écrit avec un coefficient combiné K_comb :

$$\boxed{\Phi_{p\to e} = K_{comb}\,(T - T_e) \qquad,\qquad K_{comb} = K_{pe} + K_{ray}}$$

### Q31 (sujet 1.7, puissance du milieu)
#### Solution
En régime quelconque, la puissance cédée par le milieu de température T_f vers l'extérieur vaut Φ = K(T_f − Tₑ) = (C/τ′)(T_f − Tₑ). D'après le bilan de Q28, elle s'exprime aussi en fonction de τ′ et de T_f :

$$\boxed{\Phi = \frac{C}{\tau'}\left(T_f - T_e\right) = K_{comb}\,(T_f - T_e)}$$

## Bilan

- **Partie I (Michelson)** : interférences à deux ondes synchrones — I = 2I₀[1+cos(2πδ₀/λ₀)] avec δ₀ = 2(ℓ₂−ℓ₁) ; lame d'épaisseur ε → δ = δ₀ + ε(ℓ₁+ℓ₂) ; ΔI/I₀ = ΔP/P₀ et ΔP_max = 4πε(ℓ₁+ℓ₂)P₀/λ₀. Formules trigonométriques du sujet (cos a − cos b) utilisées telles quelles.
- **Partie II (pendule forcé)** : ẍ + (1/τ)ẋ + ω₀²(x−x₀) = 0, ω₀² = g/L ; en sinusoïdal forcé x/x₀ = ω₀²/(ω₀²−ω²+jω/τ) (et u/x₀ = ω²/(ω₀²−ω²+jω/τ) pour l'élongation relative) ; forme canonique H = 1/(1−u²+ju/(ω₀τ)), résonance si ω₀τ > 1.
- **Partie III (ondes sonores)** : c = √(γP₀/ρ) ≈ 331 m/s ; équation de d'Alembert ; tuyau fermé : v = v₁+v₂, v(L,t) = 0, U_r = −U_i, k = nπ/L, f_n = nc/(2L) ; puissance acoustique ⟨P⟩ = ½ρcSω²U².
- **Partie IV (thermique)** : loi de Fick j = −D grad C et ∂C/∂t = D∂²C/∂x² ; C = C₀ + [A cos kx + B sin kx]e^{−t/τ}, τ = 1/(Dk²), k = nπ/L ; loi de Newton Φ = K(T−Tₑ), dT/dt + (T−Tₑ)/τ′ = Φ_th/C, τ′ = C/Kₚₑ ≈ 1,8×10⁴ s, T(∞) ≈ 26 °C ; K_comb = Kₚₑ + K_ray.
- **Limites** : figures 1 à 7 et quelques données numériques (λ₀ de l'AN graphique, L du tuyau, Cx et S de l'AN acoustique, T₀ initiale) illisibles dans l'extraction texte : méthodes données, réponses déductibles du texte, aucune valeur inventée (détail dans la revue).
