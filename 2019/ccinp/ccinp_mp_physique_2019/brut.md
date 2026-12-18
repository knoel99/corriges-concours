# CCINP MP — Physique 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Opus 5.5 | max · standard | 18/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/70bd6cee2d743fcbb7f4f887196da461a8f3420b#diff-8d88521feef909c8340f46cadd589b893410b4ec09880561fa0f03beda095cfa) |

## Présentation du sujet

Épreuve de Physique du concours CCINP, filière MP, session 2019 (MPPH008, vendredi 3 mai, 8 h – 12 h, calculatrices interdites). Le sujet, « Considérations sur une raie spectrale », porte sur la **lampe spectrale à vapeur de mercure** et sa **raie verte λ₀ ≈ 500 nm** : modèle classique de l'atome de Thomson (électron élastiquement lié), rayonnement dipolaire et largeur naturelle de la raie, mesure interférométrique (Michelson) de la durée du train d'onde, puis élargissement Doppler thermique dans le gaz.

Cinq parties, dans une large mesure indépendantes, **49 questions** :

- **Partie I — Préambule** (Q1) : pulsation du photon émis lors d'une désexcitation ;
- **Partie II — Oscillations au sein de l'atome de Thomson** (Q2–Q18) : densité de charge, champ créé par la boule chargée (théorème de Gauss), oscillateur harmonique, moment dipolaire, amortissement par frottement fluide, énergies, puis méthode d'Euler explicite programmée en Python ;
- **Partie III — Rayonnement de l'atome excité et largeur spectrale** (Q19–Q27) : zone de rayonnement, champs du dipôle oscillant, vecteur de Poynting, puissance rayonnée (formule de Larmor), amortissement par rayonnement, durée du train d'onde et largeur naturelle ;
- **Partie IV — Mesure interférométrique de la durée d'un train d'onde** (Q28–Q35) : Michelson en lame d'air, différence de marche δ = 2e cos i, profil de raie rectangulaire, facteur de visibilité, mesure de Δν_exp ;
- **Partie V — Largeur Doppler d'une raie d'émission** (Q36–Q49) : effet Doppler non relativiste, puits de potentiel infini à une dimension, statistique de Boltzmann, vitesse quadratique moyenne, élargissement Doppler de la raie.

Pour les applications numériques, seuls les ordres de grandeur (puissances de 10) sont attendus.

**Figures** : les valeurs tirées des deux courbes de la partie II.4 (Q17–Q18) sont des lectures graphiques, à la précision du tracé ; les schémas des figures 2 et 3 sont décrits en texte.

## Partie I — Préambule

### Q1
#### Solution
Par conservation de l'énergie, l'énergie cédée par l'atome est emportée entière par le photon émis :

$$h\nu_0 = E^* - E_1$$

$$\boxed{\omega_0 = \frac{E^* - E_1}{\hbar}}$$

## Partie II — Oscillations au sein de l'atome de Thomson

**II.1 — Force électrostatique ressentie par l'électron**

### Q2
#### Solution
La charge totale +e est répartie uniformément dans le volume de la boule :

$$\rho = \frac{e}{\frac{4}{3}\pi a^3}$$

$$\boxed{\rho = \frac{3e}{4\pi a^3}}$$

### Q3
#### Solution
La distribution de charge est invariante par toute rotation autour de O et par toute réflexion par rapport à un plan contenant O : le champ en M ne peut dépendre que de r et être radial (toute composante non radiale définirait une direction privilégiée, ce qui est exclu). Donc :

$$\boxed{\vec{E}(M) = E_r(r)\,\vec{e_r}}$$

### Q4
#### Solution
Théorème de Gauss appliqué à la sphère de centre O et de rayon r ≤ a, qui entoure la charge intérieure $q_{int} = \rho\,\frac{4}{3}\pi r^3 = e\,\frac{r^3}{a^3}$ :

$$E_r(r)\,4\pi r^2 = \frac{q_{int}}{\varepsilon_0}$$

$$\boxed{\vec{E}(M) = \frac{e\,r}{4\pi\varepsilon_0 a^3}\,\vec{e_r} \qquad (r \le a)}$$

(À l'extérieur de la boule : $\vec{E}(M) = \frac{e}{4\pi\varepsilon_0 r^2}\vec{e_r}$.)

### Q5
#### Solution
L'électron, de charge −e, subit la force électrostatique :

$$\vec{F} = -e\vec{E} = -\frac{e^2}{4\pi\varepsilon_0 a^3}\,r\,\vec{e_r}$$

$$\boxed{\vec{F} = -m_e\omega_0^2\,\overrightarrow{OM}}$$

avec

$$\boxed{\omega_0^2 = \frac{e^2}{4\pi\varepsilon_0 m_e a^3}}$$

**Commentaire** : c'est une force de rappel linéaire (loi de Hooke), toujours opposée au déplacement ; l'électron se comporte comme un oscillateur harmonique de pulsation propre

$$\omega_0 = \sqrt{\frac{e^2}{4\pi\varepsilon_0 m_e a^3}} \approx \sqrt{\frac{2\cdot10^{-28}}{10^{-30}\times10^{-30}}}$$

$$\boxed{\omega_0 \approx 1{,}4\cdot10^{16}\ \text{rad/s}}$$

**II.2 — Oscillations libres dans le modèle de l'électron élastiquement lié**

### Q6
#### Solution
Relation fondamentale de la dynamique appliquée à l'électron dans le référentiel du laboratoire, supposé galiléen :

$$m_e\ddot{\vec{r}} = -m_e\omega_0^2\vec{r}$$

$$\boxed{\ddot{\vec{r}} + \omega_0^2\vec{r} = \vec{0}}$$

Conditions initiales : $\vec{r}(0) = \vec{0}$ et $\dot{\vec{r}}(0) = -V_0\vec{e_z}$. La solution s'écrit :

$$\boxed{\vec{r}(t) = -\frac{V_0}{\omega_0}\sin(\omega_0 t)\,\vec{e_z}}$$

### Q7
#### Solution
Le moment dipolaire de l'ensemble {charge +e en O, électron de charge −e en M} vaut :

$$\vec{p} = -e\vec{r}$$

$$\boxed{\vec{p}(t) = p_z(t)\vec{e_z}}$$

avec

$$\boxed{p_z(t) = \frac{eV_0}{\omega_0}\sin(\omega_0 t)}$$

Amplitude $p_m = \frac{eV_0}{\omega_0}$, pulsation $\omega_0$.

### Q8
#### Solution
$$\lambda_0 = \frac{2\pi c}{\omega_0} \approx \frac{2\pi \times 3{,}0\cdot10^{8}}{1{,}4\cdot10^{16}}$$

$$\boxed{\lambda_0 \approx 1{,}3\cdot10^{-7}\ \text{m} \sim 10^{-7}\ \text{m}}$$

Ce rayonnement appartient au domaine **ultraviolet**.

**II.3 — Introduction d'une force de frottements fluides**

### Q9
#### Solution
**Origine physique** : les collisions de l'électron avec les autres particules chargées (chocs dans le gaz lors de la décharge) et la perte d'énergie par rayonnement électromagnétique (justifiée quantitativement en partie III). Dimension : $\vec{F_f} = -\frac{m}{\tau}\vec{V}$ impose $[m/\tau] = \mathrm{kg/s}$ (coefficient de frottement), donc :

$$\boxed{[\tau] = \text{seconde}}$$

### Q10
#### Solution
RFD : $m\ddot{\vec{r}} = -m\omega_0^2\vec{r} - \frac{m}{\tau}\dot{\vec{r}}$. Avec $\vec{p} = -e\vec{r}$ :

$$\boxed{\ddot{\vec{p}} + \frac{1}{\tau}\dot{\vec{p}} + \omega_0^2\vec{p} = \vec{0}}$$

Amortissement faible ($1/\tau \ll \omega_0$) : régime pseudo-périodique, de pseudo-pulsation $\Omega = \sqrt{\omega_0^2 - \frac{1}{4\tau^2}} \approx \omega_0$. Avec $\vec{p}(0) = \vec{0}$ et $\dot{\vec{p}}(0) = eV_0\vec{e_z}$ :

$$\boxed{\vec{p}(t) = p_0\,e^{-t/(2\tau)}\sin(\Omega t)\,\vec{e_z}}$$

Identification avec $p_m(t) = p_0 e^{\alpha t}$ :

$$\boxed{\alpha = -\frac{1}{2\tau}}$$

$$\boxed{\Omega \approx \omega_0}$$

$$\boxed{\phi = 0}$$

$$\boxed{p_0 = \frac{eV_0}{\Omega} \approx \frac{eV_0}{\omega_0}}$$

La durée caractéristique d'évolution de $p_m(t)$ est $2\tau$, très grande devant la pseudo-période $2\pi/\Omega$ puisque $1/\tau \ll \omega_0$. Avec $r_0 = -p_0/e$ : $p_0 = -e r_0$.

### Q11
#### Solution
L'énergie potentielle élastique de l'oscillateur vaut $E_p = \frac{1}{2}m_e\omega_0^2 r^2$, avec $r(t) = r_0\,e^{-t/(2\tau)}\sin(\Omega t)$ :

$$\boxed{E_p(t) = \frac{1}{2}m_e\omega_0^2 r_0^2\,e^{-t/\tau}\sin^2(\Omega t)}$$

### Q12
#### Solution
$$E_c(t) = \frac{1}{2}m_e\dot{r}(t)^2$$

avec $\dot{r} = r_0 e^{-t/(2\tau)}\left[\Omega\cos(\Omega t) - \frac{1}{2\tau}\sin(\Omega t)\right]$. En négligeant la variation temporelle de l'exponentielle devant celle du sinus (soit $1/(2\tau) \ll \Omega$) :

$$\boxed{E_c(t) \approx \frac{1}{2}m_e\omega_0^2 r_0^2\,e^{-t/\tau}\cos^2(\Omega t)}$$

### Q13
#### Solution
$$E_m(t) = E_p(t) + E_c(t)$$

$$E_m(t) = \frac{1}{2}m_e\omega_0^2 r_0^2\,e^{-t/\tau}$$

$$\boxed{E_m(t) = \frac{m_e\omega_0^2}{2e^2}\,p_m(t)^2}$$

$$\boxed{E_m(t) = E_m(0)\,e^{-t/\tau}}$$

**Durée caractéristique d'amortissement de l'énergie mécanique : τ** (l'amplitude est amortie sur 2τ, l'énergie sur τ).

**II.4 — Modélisation du mouvement par une méthode numérique**

### Q14
#### Solution
L'équation $\ddot{r} + 2\lambda\dot{r} + \omega_0^2 r = 0$ s'écrit comme un système du premier ordre : $\dot{r} = v$ et $\dot{v} = a = -2\lambda v - \omega_0^2 r$. À la date $t_n$ (pas $h = T/N$), connaissant $r_n = r(t_n)$ et $v_n = \dot{r}(t_n)$ :

- on calcule l'accélération $a_n = -2\lambda v_n - \omega_0^2 r_n$ ;
- on calcule les valeurs à la date $t_{n+1} = t_n + h$ :

$$r_{n+1} = r_n + v_n h$$

$$v_{n+1} = v_n + a_n h$$

**Approximation faite** : on remplace les dérivées par des différences finies décentrées, $\dot{r}(t_n) \approx \frac{r_{n+1}-r_n}{h}$ (et de même pour v), c'est-à-dire qu'on assimile la courbe à sa tangente sur chaque pas — erreur locale en $O(h^2)$, erreur globale en $O(h)$. Dans le code, la ligne 17 met à jour simultanément $(x, v, a)$ à partir des valeurs anciennes de x, v, a.

### Q15
#### Solution
`euler(3,0,1)` : N = 3, T = 150, donc h = 50 ; x = 0, v = 1, a = −2×0,03×1 − 1,4²×0 = −0,06.

| i | x avant | v avant | a avant | x après | v après |
|---|---|---|---|---|---|
| 0 | 0 | 1 | −0,06 | 50 | −2 |
| 1 | 50 | −2 | −0,06 | −50 | −5 |
| 2 | −50 | −5 | −97,88 | −300 | −4899 |

$$\boxed{\texttt{euler(3,0,1)\ renvoie\ } \texttt{array([50.,\ -50.,\ -300.])}}$$

(la fonction ne renvoie que `tab_1`, le tableau des positions).

### Q16
#### Solution
```python
i = 0
while i < N:
    (x,v,a)=(x+v*h,v+a*h,-2*lamda*v-omega*omega*x)
    tab_1[i] = x
    tab_2[i] = v
    i = i + 1
```

La boucle `while` produit exactement les mêmes résultats que les lignes 16–19 remplacées (itération sur i de 0 à N−1).

### Q17
#### Solution
La fonction `vraie` (ligne 34) trace la solution exacte, avec v₀ = 1 :

$$r(t) = \frac{1}{\Omega}\,e^{-\lambda t}\sin(\Omega t)$$

$$\Omega = \sqrt{\omega^2 - \lambda^2}$$

Le premier maximum est atteint vers $t \approx \pi/(2\Omega)$, où $e^{-\lambda t} \approx 1$ : il vaut environ $1/\Omega$. La courbe de la page 10 donne un premier maximum d'environ 0,33, d'où :

$$\Omega \approx \frac{1}{0{,}33} \approx 3$$

$$\boxed{\omega = \sqrt{\Omega^2 + \lambda^2} \approx 3}$$

(en unités arbitraires du programme ; λ² ≈ 10⁻³ est négligeable devant Ω² ≈ 9). Recoupements : les oscillations de la page 10 sont nettement plus serrées que celles de la page 9 (pseudo-période 2π/3 ≈ 2,1 au lieu de 2π/1,4 ≈ 4,5), et l'enveloppe passe d'environ 0,33 à 0,18 en t = 20, comme $0{,}33\,e^{-0{,}03\times20} \approx 0{,}18$. La valeur masquée n'est donc pas celle de la ligne 6 (omega = 1,4) : les deux courbes ne sont pas tracées avec la même pulsation.

### Q18
#### Solution
Non, pas sur la durée simulée. Avec N = 15000, le pas vaut h = T/N = 150/15000 = 0,01, très petit devant la pseudo-période (≈ 4,5), et la courbe d'Euler (page 9) restitue bien la pseudo-période et l'amplitude initiale 1/1,4 ≈ 0,7. Mais l'enveloppe de la solution exacte décroît en $e^{-\lambda t}$ avec λ = 0,03, quelle que soit la valeur de ω : entre t = 0 et t = 150, l'amplitude doit être divisée par $e^{4{,}5} \approx 90$, ce que montre la courbe de la page 10 (de 0,33 à quelques millièmes). Sur la courbe d'Euler, elle passe seulement d'environ 0,7 à 0,15–0,2, soit une division par 4 environ : l'amortissement est fortement sous-estimé.

Cause : la méthode d'Euler explicite n'est pas conservative. Pour un oscillateur non amorti, chaque pas multiplie la norme du vecteur (ωr, v) par √(1 + ω²h²) > 1 : l'erreur, faible à chaque pas, s'accumule sur plus de trente pseudo-périodes et compense une bonne part de l'amortissement physique. La ligne 17, qui met à jour v avec l'accélération du pas précédent (voir Q15), accentue encore cet effet. **La méthode d'Euler explicite ne donne donc pas ici une solution satisfaisante** : il faudrait diminuer encore h ou employer un schéma d'ordre plus élevé (par exemple `odeint` de `scipy.integrate`).

## Partie III — Rayonnement de l'atome de Thomson excité et largeur spectrale de la raie d'émission

**III.1 — Puissance rayonnée par un atome excité**

### Q19
#### Solution
Hiérarchie des distances caractéristiques dans la zone de rayonnement :

$$\boxed{a \ll \lambda \ll r}$$

- $a \ll \lambda$ : la source (l'atome, de taille a) est ponctuelle à l'échelle de la longueur d'onde, l'approximation dipolaire est valable ;
- $r \gg \lambda$ : on est dans la **zone de rayonnement** (zone lointaine), où les termes de champ en 1/r² et 1/r³ sont négligeables devant le terme en 1/r ; l'onde y est localement plane, transverse (E et B orthogonaux à $\vec{e_r}$), avec E = cB.

### Q20
#### Solution
**Analyse dimensionnelle** : $[\mu_0\ddot{p}/r] = \mathrm{V/m}$ (champ électrique) et $[\mu_0\ddot{p}/(rc)] = \mathrm{T}$ (champ magnétique). **Symétrie** : la source est invariante par rotation autour de (Oz) et par réflexion par rapport aux plans contenant (Oz) ; le moment p étant un vecteur polaire porté par $\vec{e_z}$, E est dans le plan $(\vec{e_r},\vec{e_\theta})$ et B (pseudo-vecteur) est porté par $\vec{e_\phi}$. Dans la zone de rayonnement, $(\vec{e_r}, \vec{E}, \vec{B})$ est direct et E = cB. Parmi les quatre expressions :

$$\boxed{\vec{E}(M,t) = \frac{\mu_0}{4\pi r}\sin\theta\,\ddot{p}\left(t-\frac{r}{c}\right)\vec{e_\theta}}$$

$$\boxed{\vec{B}(M,t) = \frac{\mu_0}{4\pi r c}\sin\theta\,\ddot{p}\left(t-\frac{r}{c}\right)\vec{e_\phi}}$$

### Q21
#### Solution
Vecteur de Poynting : $\vec{\Pi} = \frac{1}{\mu_0}\vec{E}\wedge\vec{B}$, avec $\vec{e_\theta}\wedge\vec{e_\phi} = \vec{e_r}$ :

$$\vec{\Pi} = \frac{\mu_0}{16\pi^2 r^2 c}\sin^2\theta\,\ddot{p}^2\left(t-\frac{r}{c}\right)\vec{e_r}$$

Avec $p_z(t) = p_m\sin(\omega_0 t)$, on a $\ddot{p}_z = -\omega_0^2 p_m\sin(\omega_0 t)$ et $\overline{\ddot{p}^2} = \frac{\omega_0^4 p_m^2}{2}$, donc :

$$\boxed{\overline{\vec{\Pi}} = \frac{\mu_0\omega_0^4 p_m^2}{32\pi^2 c r^2}\sin^2\theta\,\vec{e_r}}$$

$$\boxed{\overline{\vec{\Pi}} = \frac{\omega_0^4 p_m^2}{32\pi^2\varepsilon_0 c^3 r^2}\sin^2\theta\,\vec{e_r}}$$

(la seconde forme utilise $\mu_0 = 1/(\varepsilon_0 c^2)$).

### Q22
#### Solution
Puissance moyenne rayonnée à travers la sphère de rayon R :

$$\Phi_{ray} = \oint \overline{\vec{\Pi}}\cdot\vec{e_r}\,R^2\sin\theta\,d\theta\,d\phi$$

avec $\int_0^\pi \sin^3\theta\,d\theta = \frac{4}{3}$ et $\int_0^{2\pi}d\phi = 2\pi$ :

$$\boxed{\Phi_{ray} = \frac{\omega_0^4 p_m^2}{12\pi\varepsilon_0 c^3}}$$

### Q23
#### Solution
D'après Q13, $E_m(t) = \frac{m_e\omega_0^2}{2e^2}p_m(t)^2$, soit $p_m^2 = \frac{2e^2}{m_e\omega_0^2}E_m$. En reportant dans Q22 :

$$\Phi_{ray} = \frac{\omega_0^4}{12\pi\varepsilon_0 c^3}\cdot\frac{2e^2}{m_e\omega_0^2}E_m$$

$$\boxed{\Phi_{ray} = \gamma E_m}$$

$$\boxed{\gamma = \frac{e^2\omega_0^2}{6\pi\varepsilon_0 m_e c^3}}$$

**III.2 — Amortissement des oscillations**

### Q24
#### Solution
Énergie totale rayonnée lors de l'émission d'un photon de pulsation ω₀ (λ₀ dans le visible, ν₀ = c/λ₀ ≈ 6·10¹⁴ Hz) :

$$E_{photon} = h\nu_0 = \hbar\omega_0 \approx 4\cdot10^{-19}\ \text{J}$$

Bilan d'énergie : la puissance moyenne rayonnée, émise pendant la durée caractéristique τ_train, fournit l'énergie du photon : $\Phi_{ray}\,\tau_{train} \approx E_{photon}$. Avec $p_m \sim e\,a \approx 1{,}6\cdot10^{-29}$ C·m et $\omega_0 = 2\pi\nu_0 \approx 3{,}8\cdot10^{15}$ rad/s, la formule de Q22 donne $\Phi_{ray} \approx 6\cdot10^{-12}$ W, d'où :

$$\boxed{\tau_{train} \approx \frac{E_{photon}}{\Phi_{ray}} \approx 7\cdot10^{-8}\ \text{s} \sim 10^{-7}\ \text{s}}$$

**Commentaire** : durée très courte à l'échelle macroscopique, mais très grande devant la période $T_0 = 2\pi/\omega_0 \approx 1{,}7\cdot10^{-15}$ s : le train d'onde comporte environ 10⁷ à 10⁸ oscillations, l'émission est quasi périodique (raie très fine) ; l'amortissement est lent à l'échelle de la période, ce qui justifie l'hypothèse de faible amortissement ($1/\tau \ll \omega_0$) de la partie II.

### Q25
#### Solution
L'énergie électromagnétique rayonnée est prélevée sur l'énergie mécanique de l'atome :

$$\boxed{E_m(t+\delta t) - E_m(t) = -\Phi_{ray}\,\delta t}$$

### Q26
#### Solution
$$\frac{dE_m}{dt} = -\Phi_{ray} = -\gamma E_m$$

$$\boxed{E_m(t) = E_m(0)\,e^{-t/\tau}}$$

$$\boxed{\tau = \frac{1}{\gamma}}$$

$$\boxed{\tau = \frac{6\pi\varepsilon_0 m_e c^3}{e^2\omega_0^2}}$$

Ordre de grandeur (λ₀ dans le visible, $\omega_0 \approx 3{,}8\cdot10^{15}$ rad/s) : $\gamma \approx 8\cdot10^{7}$ s⁻¹, donc

$$\boxed{\tau \approx 1{,}2\cdot10^{-8}\ \text{s} \sim 10^{-8}\ \text{s}}$$

Vérification de l'hypothèse préalable : $\frac{2\pi/\omega_0}{\tau} \approx \frac{1{,}7\cdot10^{-15}}{1{,}2\cdot10^{-8}} \approx 10^{-7} \ll 1$. La décroissance de l'énergie est très lente devant la pseudo-période : on peut utiliser à chaque instant la formule de Q23 (amortissement faible, $1/\tau \ll \omega_0$). Hypothèse vérifiée.

### Q27
#### Solution
Durée du train d'onde émis : $\tau_0 \approx \tau \sim 10^{-8}$ s. Largeur spectrale « naturelle » (en fréquence) :

$$\boxed{\Delta\nu_{naturelle} \approx \frac{1}{\tau}}$$

$$\boxed{\Delta\nu_{naturelle} \approx \gamma \sim 10^{8}\ \text{Hz} \ (\sim 100\ \text{MHz})}$$

conforme au document 3 (élargissement naturel typiquement de l'ordre de 100 MHz pour les fréquences optiques).

## Partie IV — Mesure interférométrique de la durée d'un train d'onde

**IV.1 — Description de l'interféromètre de Michelson idéal**

### Q28
#### Solution
**Schéma équivalent** : le miroir M2 vu à travers la séparatrice a pour image M2′, symétrique de M2 par rapport au plan de Sp. Le montage est donc équivalent à une **lame d'air** d'épaisseur e_lame, limitée par les deux miroirs M1 et M2′, éclairée sous l'incidence i. Deux rayons issus d'un même point source interfèrent en M : le rayon réfléchi sur M1 (trajet S → Sp → M1 → Sp → L → M) et le rayon réfléchi sur M2 (trajet S → Sp → M2 → Sp → L → M), que le schéma équivalent ramène à deux réflexions sur les deux faces de la lame. Les franges, localisées à l'infini, sont observées dans le plan focal image de L, au point M caractérisé par l'inclinaison $i(M) = (\overrightarrow{CF'}, \overrightarrow{CM})$.

### Q29
#### Solution
Dans le schéma équivalent de Q28, les deux rayons issus d'un même point de la source semblent provenir de deux sources secondaires S₁ et S₂, images de ce point par M1 et par M2′. Les miroirs M1 et M2′ étant parallèles et distants de e_lame, S₁ et S₂ sont sur une même normale aux miroirs, avec S₁S₂ = 2e_lame. Les deux rayons qui interfèrent en M émergent parallèles, inclinés de i sur cette normale. Soit H le projeté de S₁ sur le rayon issu de S₂ : le plan passant par S₁ et H, orthogonal aux rayons, est une surface d'onde de l'onde qui converge en M (théorème de Malus), donc les chemins optiques de S₁ à M et de H à M sont égaux. Avec n_air = 1, il reste :

$$\delta = S_2H = S_1S_2\cos i$$

$$\boxed{\delta = 2e_{lame}\cos i}$$

Chaque rayon subit une réflexion sur la séparatrice et une sur un miroir : aucun déphasage supplémentaire ne s'ajoute entre eux.

Chaque faisceau interférant ayant rencontré deux fois la séparatrice (une réflexion et une transmission, facteurs 0,5), son intensité vaut I₀/4 si I₀ est l'intensité incidente, d'où :

$$\boxed{I(M) = \frac{I_0}{2}\left[1+\cos\left(\frac{2\pi\delta}{\lambda_0}\right)\right]}$$

$$\boxed{I(M) = I_0\cos^2\left(\frac{\pi\delta}{\lambda_0}\right)}$$

**Aspect de la figure d'interférence** : franges d'égale inclinaison — anneaux circulaires centrés sur le foyer F′ (axe optique), brillants lorsque $\delta = p\lambda_0$ avec p entier.

**IV.2 — Largeur spectrale d'une raie d'émission**

### Q30
#### Solution
La raie n'est pas strictement monochromatique : chaque composante spectrale ν crée son propre système d'anneaux, et l'ordre d'interférence $p = \delta/\lambda = \delta\nu/c$ dépend de ν. Lorsque l'écart d'ordre entre composantes extrêmes atteint environ 1, les anneaux brillants d'une composante recouvrent les anneaux sombres d'une autre : c'est le **brouillage** (perte de contraste), d'autant plus précoce que l'ordre p est élevé. Avec $p(\nu) = \frac{2e_{lame}\cos i\,\nu}{c}$ :

$$\boxed{\Delta p = p\left(\nu_0+\frac{\Delta\nu}{2}\right) - p(\nu_0) = \frac{e_{lame}\cos i\,\Delta\nu}{c}}$$

### Q31
#### Solution
Au centre de la figure (F′, i = 0), la frontière entre anneaux bien contrastés et perte de contraste correspond, semi-quantitativement, à un écart d'ordre de 1 entre les composantes extrêmes de la raie, ν₀ − Δν/2 et ν₀ + Δν/2. C'est le cas Δp ≈ 1/2 de Q30 : l'anneau brillant du bord de la raie tombe alors sur l'anneau sombre de son centre.

$$\frac{2e_{lim}\,\Delta\nu}{c} \sim 1$$

$$\boxed{e_{lim} \sim \frac{c}{2\Delta\nu}}$$

(car $\Delta\nu = 1/\tau_0$, donc $e_{lim} \sim c\,\tau_0/2$ : le retard $2e_{lim}/c$ entre les deux bras atteint la durée du train d'onde, ce que confirme le calcul exact de Q34).

Ordre de grandeur : avec τ₀ ~ 10⁻⁸ s (Q27), $e_{lim} \sim 1{,}5$ m, de l'ordre du **mètre**.

### Q32
#### Solution
Au foyer F′ (i = 0), la différence de marche vaut $\delta(F') = 2e_{lame} = c\,\tau(F')$, avec :

$$\boxed{\tau(F') = \frac{2e_{lame}}{c}}$$

**τ(F′) est le retard temporel entre les deux bras de l'interféromètre** (différence de marche exprimée en durée : décalage entre les deux copies d'un même train d'onde incident). Une petite bande spectrale de largeur dν contribue à l'intensité en F′ :

$$dI(F') = \frac{I_\nu(\nu)\,d\nu}{2}\left[1+\cos\left(2\pi\nu\tau(F')\right)\right]$$

Ordre d'interférence en F′ pour la fréquence ν :

$$\boxed{p(F',\nu) = \frac{\delta}{\lambda} = \nu\,\tau(F')}$$

### Q33
#### Solution
Profil rectangulaire : $I_\nu(\nu) = I_{vm}$ pour $\nu \in [\nu_0-\Delta\nu/2,\ \nu_0+\Delta\nu/2]$, avec $I_0 = I_{vm}\Delta\nu$. L'intensité totale est :

$$I = \frac{I_{vm}}{2}\int_{\nu_0-\Delta\nu/2}^{\nu_0+\Delta\nu/2}\left[1+\cos(2\pi\nu\tau)\right]d\nu$$

$$\int_{\nu_0-\Delta\nu/2}^{\nu_0+\Delta\nu/2}\cos(2\pi\nu\tau)\,d\nu = \frac{2\cos(2\pi\nu_0\tau)\sin(\pi\Delta\nu\tau)}{2\pi\tau}$$

$$\boxed{I = \frac{I_0}{2}\left[1+\Gamma(\tau)\cos(2\pi\nu_0\tau)\right]}$$

$$\boxed{\Gamma(\tau) = \mathrm{sinc}(\pi\Delta\nu\tau)}$$

$$\boxed{\Gamma(\tau) = \frac{\sin(\pi\Delta\nu\tau)}{\pi\Delta\nu\tau}}$$

Γ(τ) est le **facteur de visibilité**, fonction à variation lente devant les oscillations en $\cos(2\pi\nu_0\tau)$.

### Q34
#### Solution
**Allure de I(τ)** : oscillations rapides, de période 1/ν₀ en τ, modulées par l'enveloppe lentement décroissante Γ(τ) = sinc(πΔντ) (décroissance en 1/τ). **Première annulation de contraste** : Γ(τ) = 0 pour $\pi\Delta\nu\tau = \pi$, soit

$$\boxed{\tau = \frac{1}{\Delta\nu} = \tau_0}$$

Le contraste disparaît lorsque le retard entre les deux bras atteint la **durée du train d'onde τ₀** : l'interféromètre de Michelson mesure directement le temps de cohérence de l'onde.

### Q35
#### Solution
Première annulation de contraste observée pour e_lame = 15,00 mm à partir du contact optique :

$$\tau = \frac{2e_{lame}}{c} = \frac{2\times15{,}00\cdot10^{-3}}{3{,}0\cdot10^{8}} = 1{,}0\cdot10^{-10}\ \text{s}$$

$$\boxed{\Delta\nu_{exp} = \frac{1}{\tau} = \frac{c}{2e_{lame}} = 1{,}0\cdot10^{10}\ \text{Hz} \sim 10^{10}\ \text{Hz}}$$

**Conclusion** : durée du train d'onde

$$\boxed{\tau_0 = \frac{1}{\Delta\nu_{exp}} \approx 10^{-10}\ \text{s}}$$

Cette durée est environ cent fois plus courte que la durée d'émission radiative τ ~ 10⁻⁸ s de Q26–Q27 : la raie mesurée est environ cent fois plus large que la largeur naturelle. D'autres causes d'élargissement (document 3) l'emportent ; la partie V étudie l'effet Doppler.

## Partie V — Largeur Doppler d'une raie d'émission

**V.1 — Décalage Doppler**

### Q36
#### Solution
Le premier maximum, émis en x = 0 à t = 0, se propage à la vitesse c dans le vide et atteint le récepteur situé en x = d à :

$$\boxed{t_1 = \frac{d}{c}}$$

### Q37
#### Solution
Le deuxième maximum est émis à $t = T_0 = 1/\nu_0$. À cet instant, l'émetteur, qui se rapproche du récepteur, est en $x = V_x T_0$ : la distance émetteur-récepteur vaut $d - V_x T_0$. Ce maximum est reçu à :

$$\boxed{t_2 = T_0 + \frac{d - V_x T_0}{c}}$$

### Q38
#### Solution
Période apparente du signal reçu :

$$T = t_2 - t_1 = T_0\left(1 - \frac{V_x}{c}\right)$$

$$\nu = \frac{1}{T} = \frac{\nu_0}{1 - V_x/c}$$

Pour $V_x \ll c$ (au premier ordre) :

$$\boxed{\nu \approx \nu_0\left(1 + \frac{V_x}{c}\right)}$$

**V.2 — Distribution des vitesses dans un gaz parfait unidimensionnel**

### Q39
#### Solution
Dans un puits de potentiel infini, les niveaux d'énergie sont quantifiés : le spectre est **discret**. Masse d'un atome de mercure :

$$m^* = \frac{M_{Hg}}{N_A} \approx \frac{2\cdot10^{-1}}{6\cdot10^{23}}$$

$$\boxed{m^* \approx 3\cdot10^{-25}\ \text{kg} \sim 10^{-25}\ \text{kg}}$$

### Q40
#### Solution
Pour x ∈ ]0, L[ (V = 0), l'équation de Schrödinger indépendante du temps s'écrit :

$$\boxed{\frac{d^2\phi}{dx^2} + \frac{2m^*E}{\hbar^2}\phi = 0}$$

Conditions aux limites (continuité de la fonction d'onde, potentiel infini à l'extérieur) :

$$\boxed{\phi(0) = 0}$$

$$\boxed{\phi(L) = 0}$$

### Q41
#### Solution
Pour E > 0, on pose $k = \sqrt{2m^*E}/\hbar$ ; la solution générale s'écrit $\phi(x) = A\cos(kx) + B\sin(kx)$. La condition $\phi(0) = 0$ impose A = 0, puis $\phi(L) = 0$ avec B ≠ 0 impose $kL = n\pi$ ; pour E ≤ 0, seule la fonction nulle vérifie les deux conditions.

Les solutions sont $\phi_n(x) = \sin(n\pi x/L)$ avec $n \ge 1$, et :

$$E_n = \frac{\hbar^2}{2m^*}\left(\frac{n\pi}{L}\right)^2$$

$$\boxed{E_n = n^2 E_1}$$

avec

$$\boxed{E_1 = \frac{\pi^2\hbar^2}{2m^*L^2}}$$

$$E_1 \approx \frac{10\times(1{,}055\cdot10^{-34})^2}{2\times3\cdot10^{-25}\times(0{,}1)^2}$$

$$\boxed{E_1 \approx 1{,}7\cdot10^{-41}\ \text{J} \sim 10^{-41}\ \text{J}}$$

### Q42
#### Solution
$n_1^2 E_1 = k_BT_{gaz}$ donne :

$$n_1 = \sqrt{\frac{k_BT_{gaz}}{E_1}} \approx \sqrt{\frac{10^{-23}\times10^{3}}{1{,}7\cdot10^{-41}}}$$

$$\boxed{n_1 \approx 2\cdot10^{10} \sim 10^{10}}$$

$$\frac{E_{n_1+1}-E_{n_1}}{E_{n_1}} = \frac{(n_1+1)^2-n_1^2}{n_1^2} = \frac{2n_1+1}{n_1^2} \approx \frac{2}{n_1}$$

$$\boxed{\frac{E_{n_1+1}-E_{n_1}}{E_{n_1}} \sim 10^{-10} \ll 1}$$

L'écart relatif entre niveaux voisins est infime : à l'échelle d'énergie $k_BT_{gaz}$, le spectre des énergies accessibles est **approximativement continu**.

### Q43
#### Solution
En inversant $E = n^2 E_1$ :

$$\boxed{n(E) = \sqrt{\frac{E}{E_1}}}$$

### Q44
#### Solution
$$dn = \frac{dn}{dE}\,dE$$

$$\boxed{dn = \rho(E)\,dE}$$

$$\boxed{\rho(E) = \frac{1}{2\sqrt{E_1 E}}}$$

### Q45
#### Solution
Statistique de Boltzmann : la probabilité d'occupation d'un état d'énergie E est proportionnelle à :

$$\boxed{P(E) \propto e^{-E/(k_BT_{gaz})} = e^{-\beta E}}$$

### Q46
#### Solution
Le nombre d'états entre E et E+dE est dn, chacun de probabilité ∝ e^{−βE} :

$$\boxed{dP(E) \propto \rho(E)\,e^{-\beta E}\,dE}$$

$$\boxed{f(E) = C\,\frac{e^{-\beta E}}{2\sqrt{E_1 E}}}$$

à une constante multiplicative C près.

### Q47
#### Solution
La relation $\int_0^{+\infty} dP(E) = 1$ exprime que l'atome possède nécessairement une énergie : c'est la **normalisation** de la densité de probabilité. Avec $\int_0^{+\infty} E^{-1/2}e^{-\beta E}dE = \sqrt{\pi/\beta}$ :

$$C\cdot\frac{1}{2\sqrt{E_1}}\sqrt{\frac{\pi}{\beta}} = 1$$

$$\boxed{f(E) = \sqrt{\frac{\beta}{\pi E}}\,e^{-\beta E}}$$

$$\boxed{\beta = \frac{1}{k_BT_{gaz}}}$$

### Q48
#### Solution
$$\langle E\rangle = \int_0^{+\infty} E f(E)\,dE = \sqrt{\frac{\beta}{\pi}}\int_0^{+\infty} E^{1/2}e^{-\beta E}dE = \sqrt{\frac{\beta}{\pi}}\cdot\frac{\sqrt{\pi}}{2\beta^{3/2}}$$

$$\boxed{\langle E\rangle = \frac{1}{2\beta} = \frac{k_BT_{gaz}}{2}}$$

C'est un cas particulier du **théorème de l'équipartition de l'énergie** : pour un système classique à l'équilibre thermique à la température T, chaque degré de liberté intervenant de façon quadratique dans l'énergie contribue pour ½k_BT à l'énergie moyenne. Ici, l'énergie d'un atome, $\frac{1}{2}m^*V_x^2$, ne comporte qu'un terme quadratique. Avec $\langle E\rangle = \frac{1}{2}m^*\langle V_x^2\rangle = \frac{1}{2}m^*u^2$ :

$$u = \sqrt{\frac{k_BT_{gaz}}{m^*}} \approx \sqrt{\frac{10^{-20}}{3\cdot10^{-25}}}$$

$$\boxed{u \approx 2\cdot10^{2}\ \text{m/s} \sim 10^{2}\ \text{m/s}}$$

**V.3 — Élargissement spectral par effet Doppler**

### Q49
#### Solution
Fréquences reçues pour un atome de vitesse $V_x = \pm u$ :

$$\nu_+ = \nu_0\left(1+\frac{u}{c}\right)$$

$$\nu_- = \nu_0\left(1-\frac{u}{c}\right)$$

$$\boxed{\Delta\nu_{DOP} = \nu_+ - \nu_-}$$

$$\boxed{\Delta\nu_{DOP} = \frac{2\nu_0 u}{c}}$$

$$\Delta\nu_{DOP} \approx \frac{2\times6\cdot10^{14}\times2\cdot10^{2}}{3\cdot10^{8}}$$

$$\boxed{\Delta\nu_{DOP} \approx 8\cdot10^{8}\ \text{Hz} \sim 10^{9}\ \text{Hz}}$$

**Comparaison et conclusion** : la largeur naturelle estimée en Q27 vaut $\Delta\nu \sim 10^{8}$ Hz, et la largeur mesurée par interférométrie vaut $\Delta\nu_{exp} \sim 10^{10}$ Hz (l'énoncé renvoie à Q27, mais cette mesure est celle de Q35). L'élargissement Doppler ($\sim 10^{9}$ Hz) dépasse la largeur naturelle d'environ un ordre de grandeur : **la largeur de la raie n'est pas fixée par la durée de vie radiative, l'élargissement Doppler thermique l'emporte** (cohérent avec le document 3, où il vaut typiquement 100 fois l'élargissement naturel). Il reste cependant environ dix fois inférieur à $\Delta\nu_{exp}$ : l'effet Doppler n'explique qu'une partie de l'écart entre largeur naturelle et largeur mesurée, le reste pouvant venir de l'élargissement collisionnel (document 3) et du caractère grossier du modèle (gaz unidimensionnel, température estimée).

## Bilan

- **Parties I–II (atome de Thomson)** : théorème de Gauss sur la boule chargée (champ intérieur linéaire en r) ; force de rappel → oscillateur harmonique, $\omega_0 = \sqrt{e^2/(4\pi\varepsilon_0 m_e a^3)} \approx 1{,}4\cdot10^{16}$ rad/s et $\lambda_0 \sim 10^{-7}$ m (UV) ; avec frottement fluide, régime pseudo-périodique et $E_m(t) = \frac{m_e\omega_0^2}{2e^2}p_m(t)^2 = E_m(0)e^{-t/\tau}$ ; méthode d'Euler explicite ($r_{n+1} = r_n + v_nh$, $v_{n+1} = v_n + a_nh$), `euler(3,0,1)` = [50, −50, −300] ; omega masqué ≈ 3, lu sur l'amplitude initiale 1/Ω de la solution exacte ; malgré h = 0,01 ≪ pseudo-période, Euler explicite sous-estime fortement l'amortissement sur la durée simulée → solution non satisfaisante (Q2–Q18).
- **Partie III (rayonnement)** : zone de rayonnement $a \ll \lambda \ll r$ ; dipôle oscillant : E ∝ (μ₀/4πr) sinθ p̈ e_θ, B ∝ (μ₀/4πrc) sinθ p̈ e_φ ; $\Phi_{ray} = \frac{\omega_0^4 p_m^2}{12\pi\varepsilon_0 c^3} = \gamma E_m$ avec $\gamma = \frac{e^2\omega_0^2}{6\pi\varepsilon_0 m_e c^3}$ ; durée du train d'onde τ = 1/γ ~ 10⁻⁸ s dans le visible, largeur naturelle $\Delta\nu \approx 1/\tau \sim 10^{8}$ Hz (Q19–Q27).
- **Partie IV (Michelson)** : lame d'air équivalente, $\delta = 2e_{lame}\cos i$, $I = \frac{I_0}{2}[1+\cos(2\pi\delta/\lambda_0)]$ ; profil de raie rectangulaire → $I = \frac{I_0}{2}[1+\mathrm{sinc}(\pi\Delta\nu\tau)\cos(2\pi\nu_0\tau)]$ ; premier brouillage à $\tau = 1/\Delta\nu = \tau_0$ ; pour e_lame = 15,00 mm : $\Delta\nu_{exp} = c/(2e_{lame}) \sim 10^{10}$ Hz, donc $\tau_0 \sim 10^{-10}$ s (Q28–Q35).
- **Partie V (Doppler)** : $\nu \approx \nu_0(1+V_x/c)$ ; puits infini 1D : $E_n = n^2E_1$, $E_1 \sim 10^{-41}$ J, $n_1 \sim 10^{10}$, spectre quasi continu ; statistique de Boltzmann : $f(E) = \sqrt{\beta/(\pi E)}\,e^{-\beta E}$, $\langle E\rangle = k_BT/2$ (équipartition), $u \sim 10^{2}$ m/s ; $\Delta\nu_{DOP} = 2\nu_0u/c \sim 10^{9}$ Hz ≫ largeur naturelle (10⁸ Hz), mais environ dix fois inférieur à la largeur mesurée (10¹⁰ Hz) : l'effet Doppler thermique l'emporte sur l'élargissement naturel sans expliquer à lui seul la largeur mesurée (Q36–Q49).
- **Limites** : la valeur de ω masquée en Q17 et les amplitudes comparées en Q18 sont des lectures graphiques (premier maximum ≈ 0,33 de la solution exacte, enveloppe de la courbe d'Euler) ; les schémas des figures 2 et 3 sont décrits en texte.
