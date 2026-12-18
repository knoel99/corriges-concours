# CCINP MP — Physique 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Opus 5.5 | max · standard | 18/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/70bd6cee2d743fcbb7f4f887196da461a8f3420b#diff-7d32c27fc94b33c7d8ce04494d009f437898f12f3afa9b37ab48acd72d6ff32d) |

## Présentation du sujet

Épreuve de Physique du concours CCINP, filière MP, session 2019 (MPPH008, vendredi 3 mai, 8 h – 12 h, **calculatrices interdites**, mais le sujet programme lui-même en Python en partie II.4). Le sujet, « Considérations sur une raie spectrale », étudie la **lampe spectrale à vapeur de mercure** et sa **raie verte λ₀ ≈ 500 nm** à travers cinq parties largement indépendantes, **49 questions** :

- **Partie I — Préambule (Q1)** : lien entre écart d'énergie atomique et pulsation du photon émis ;
- **Partie II — Atome de Thomson (Q2–Q18)** : électrostatique (Gauss), oscillateur harmonique, amortissement fluide, énergies, puis résolution numérique de l'équation différentielle par la méthode d'Euler explicite en Python ;
- **Partie III — Rayonnement et largeur naturelle (Q19–Q27)** : approximation dipolaire en zone de rayonnement, formule de Larmor, amortissement radiatif, durée du train d'onde et largeur spectrale naturelle ;
- **Partie IV — Michelson (Q28–Q35)** : lame d'air, différence de marche, interférences d'une raie de largeur finie, facteur de visibilité, mesure interférométrique de la durée du train d'onde ;
- **Partie V — Doppler (Q36–Q49)** : effet Doppler non relativiste, particule dans un puits infini 1D, statistique de Boltzmann, élargissement Doppler thermique.

**Notions du programme mobilisées** : théorème de Gauss, oscillateur harmonique amorti, rayonnement dipolaire électrique, vecteur de Poynting, interférences à deux ondes (division d'amplitude), cohérence temporelle, mécanique quantique élémentaire (puits infini, états stationnaires), statistique de Boltzmann, effet Doppler, méthode d'Euler explicite.

**Difficulté et gestion du temps** : 4 h pour 49 questions, soit environ 5 minutes par question en moyenne — il faut avancer sans s'arrêter. Les questions de calcul rapide rapportent vite : Q1, Q2, Q5, Q8, Q9, Q15, Q17, Q24, Q26, Q27, Q29, Q30, Q35, Q36–Q38, Q41, Q42, Q48, Q49. Ne pas bloquer sur les questions de modélisation (Q20, Q31, Q33) : elles se traitent par des arguments d'ordre et de symétrie. **Questions abordables à ne pas manquer** : Q3–Q8 (Gauss + oscillateur), Q14–Q16 (Euler, code donné), Q22–Q23 (Larmor), Q29 (lame d'air), Q33 (sinc), Q40–Q48 (puits + Boltzmann, calculs guidés).

**Figures** : les valeurs tirées des deux courbes de la partie II.4 (Q17–Q18) sont des lectures graphiques, à la précision du tracé ; les schémas des figures 2 et 3 sont décrits en texte.

## Partie I — Préambule

Cette partie ne comporte qu'une question : elle fixe la relation fondamentale entre la pulsation du photon émis et l'écart des niveaux atomiques, qui sera utilisée implicitement partout. **Rappel de cours** : un photon de fréquence ν transporte l'énergie hν = ℏω ; lors d'une transition atomique d'un niveau E* vers un niveau E₁, l'énergie est conservée.

### Q1
> [!INDICATION]
> Quelle conservation s'applique à la désexcitation atomique + émission d'un photon ?

> [!INDICATION]
> Exprimer l'énergie du photon émis en fonction de h et de la fréquence, puis égaler à l'énergie cédée par l'atome.

#### Solution
Par conservation de l'énergie, l'énergie cédée par l'atome est emportée entière par le photon émis :

$$h\nu_0 = E^* - E_1$$

$$\boxed{\omega_0 = \frac{E^* - E_1}{\hbar}}$$

> [!METHODE]
> Toute transition radiative se traduit par la relation de Planck-Einstein $E_{photon} = h\nu = \hbar\omega$ : c'est le lien entre le point de vue ondulatoire (pulsation) et le point de vue corpusculaire (niveaux d'énergie).

## Partie II — Oscillations au sein de l'atome de Thomson

Cette partie construit le modèle classique de l'atome excité : boule uniformément chargée (électrostatique, Q2–Q5), oscillateur harmonique (Q6–Q8), modèle amorti (Q9–Q13), puis résolution numérique par Euler explicite (Q14–Q18). **Rappels de cours** : théorème de Gauss $\oint \vec{E}\cdot d\vec{S} = q_{int}/\varepsilon_0$ ; RFD $m\ddot{\vec{r}} = \sum\vec{F}$ ; oscillateur harmonique $\ddot{x} + \omega_0^2 x = 0$ de solution sinusoïdale ; énergie mécanique $E_m = E_c + E_p$ ; la dérivée d'une exponentielle fait apparaître le facteur $1/(2\tau)$, négligeable devant Ω en régime de faible amortissement.

**II.1 — Force électrostatique ressentie par l'électron**

### Q2
> [!INDICATION]
> La densité volumique de charge est la charge totale divisée par le volume de la boule (une sphère de rayon a).

#### Solution
La charge totale +e est répartie uniformément dans le volume de la boule :

$$\rho = \frac{e}{\frac{4}{3}\pi a^3}$$

$$\boxed{\rho = \frac{3e}{4\pi a^3}}$$

### Q3
> [!INDICATION]
> Quelles sont les invariances de la distribution de charge ? En déduire la dépendance et la direction du champ.

#### Solution
La distribution est invariante par toute rotation autour de O et par toute réflexion par rapport à un plan contenant O : le champ en M ne peut dépendre que de r et être radial (toute composante non radiale définirait une direction privilégiée). Donc :

$$\boxed{\vec{E}(M) = E_r(r)\,\vec{e_r}}$$

### Q4
> [!INDICATION]
> Appliquer le théorème de Gauss à une sphère de rayon r centrée en O. Quelle charge intérieure pour r ≤ a ?

#### Solution
Théorème de Gauss sur la sphère de centre O et de rayon r ≤ a, qui entoure la charge $q_{int} = \rho\,\frac{4}{3}\pi r^3 = e\,\frac{r^3}{a^3}$ :

$$E_r(r)\,4\pi r^2 = \frac{q_{int}}{\varepsilon_0}$$

$$\boxed{\vec{E}(M) = \frac{e\,r}{4\pi\varepsilon_0 a^3}\,\vec{e_r} \qquad (r \le a)}$$

(À l'extérieur : $\vec{E}(M) = \frac{e}{4\pi\varepsilon_0 r^2}\vec{e_r}$.)

> [!METHODE]
> Champ d'une boule uniformément chargée : à l'intérieur, E croît linéairement en r (seule la charge intérieure compte) ; à l'extérieur, tout se passe comme si la charge était ponctuelle en O.

### Q5
> [!INDICATION]
> La force sur l'électron vaut −eE. Mettre le résultat sous la forme −m_eω₀² OM et identifier ω₀².

> [!INDICATION]
> Application numérique : utiliser e²/(4πε₀) ≈ 2·10⁻²⁸ J·m, a ≈ 10⁻¹⁰ m, m_e ≈ 10⁻³⁰ kg.

#### Solution
$$\vec{F} = -e\vec{E} = -\frac{e^2}{4\pi\varepsilon_0 a^3}\,r\,\vec{e_r}$$

$$\boxed{\vec{F} = -m_e\omega_0^2\,\overrightarrow{OM}}$$

avec

$$\boxed{\omega_0^2 = \frac{e^2}{4\pi\varepsilon_0 m_e a^3}}$$

**Commentaire** : force de rappel linéaire (loi de Hooke), toujours opposée au déplacement ; l'électron est un oscillateur harmonique de pulsation propre

$$\omega_0 = \sqrt{\frac{e^2}{4\pi\varepsilon_0 m_e a^3}} \approx \sqrt{\frac{2\cdot10^{-28}}{10^{-30}\times10^{-30}}}$$

$$\boxed{\omega_0 \approx 1{,}4\cdot10^{16}\ \text{rad/s}}$$

**II.2 — Oscillations libres dans le modèle de l'électron élastiquement lié**

### Q6
> [!INDICATION]
> Écrire la RFD pour l'électron soumis à la seule force de rappel, puis résoudre l'équation vectorielle avec les conditions initiales r(0) = 0 et ṙ(0) = −V₀ e_z.

#### Solution
RFD dans le référentiel du laboratoire (galiléen) :

$$m_e\ddot{\vec{r}} = -m_e\omega_0^2\vec{r}$$

$$\boxed{\ddot{\vec{r}} + \omega_0^2\vec{r} = \vec{0}}$$

Avec $\vec{r}(0) = \vec{0}$ et $\dot{\vec{r}}(0) = -V_0\vec{e_z}$ :

$$\boxed{\vec{r}(t) = -\frac{V_0}{\omega_0}\sin(\omega_0 t)\,\vec{e_z}}$$

### Q7
> [!INDICATION]
> Le moment dipolaire de deux charges +e en O et −e en M vaut p = −e r. Exprimer p_z(t) et lire amplitude et pulsation.

#### Solution
$$\vec{p} = -e\vec{r}$$

$$\boxed{\vec{p}(t) = p_z(t)\vec{e_z}}$$

avec

$$\boxed{p_z(t) = \frac{eV_0}{\omega_0}\sin(\omega_0 t)}$$

Amplitude $p_m = \frac{eV_0}{\omega_0}$, pulsation $\omega_0$.

### Q8
> [!INDICATION]
> Longueur d'onde du rayonnement dipolaire : λ₀ = 2πc/ω₀. Ordre de grandeur uniquement, puis conclure sur le domaine spectral.

#### Solution
$$\lambda_0 = \frac{2\pi c}{\omega_0} \approx \frac{2\pi \times 3{,}0\cdot10^{8}}{1{,}4\cdot10^{16}}$$

$$\boxed{\lambda_0 \approx 1{,}3\cdot10^{-7}\ \text{m} \sim 10^{-7}\ \text{m}}$$

Ce rayonnement appartient au domaine **ultraviolet**.

> [!PIEGE]
> Le dipôle oscille à ω₀ : dans ce modèle classique, le rayonnement émis a la même pulsation ω₀ (~10¹⁶ rad/s). La longueur d'onde se calcule avec c, pas avec la vitesse de l'électron.

**II.3 — Introduction d'une force de frottements fluides**

### Q9
> [!INDICATION]
> D'où vient physiquement un frottement fluide sur l'électron dans la lampe (chocs, rayonnement) ? Pour la dimension : écrire [m/τ]×[V] = [F].

#### Solution
**Origine physique** : collisions de l'électron avec les autres particules chargées du gaz (chocs lors de la décharge) et perte d'énergie par rayonnement électromagnétique (justifiée en partie III). Dimension : $[m/\tau] = \mathrm{kg/s}$, donc

$$\boxed{[\tau] = \text{seconde}}$$

### Q10
> [!INDICATION]
> Partir de la RFD avec la force de frottement, et la réécrire en termes de p = −e r.

> [!INDICATION]
> Régime pseudo-périodique (1/τ ≪ ω₀) : pseudo-pulsation Ω = √(ω₀² − 1/(4τ²)), solution p(t) = p₀e^{−t/(2τ)} sin(Ωt + φ) ; appliquer les conditions initiales p(0) = 0 et ṗ(0) = eV₀ e_z.

#### Solution
RFD : $m\ddot{\vec{r}} = -m\omega_0^2\vec{r} - \frac{m}{\tau}\dot{\vec{r}}$. Avec $\vec{p} = -e\vec{r}$ :

$$\boxed{\ddot{\vec{p}} + \frac{1}{\tau}\dot{\vec{p}} + \omega_0^2\vec{p} = \vec{0}}$$

Amortissement faible : $\Omega = \sqrt{\omega_0^2 - \frac{1}{4\tau^2}} \approx \omega_0$, et avec $\vec{p}(0) = \vec{0}$, $\dot{\vec{p}}(0) = eV_0\vec{e_z}$ :

$$\boxed{\vec{p}(t) = p_0\,e^{-t/(2\tau)}\sin(\Omega t)\,\vec{e_z}}$$

Identification avec $p_m(t) = p_0 e^{\alpha t}$ :

$$\boxed{\alpha = -\frac{1}{2\tau}}$$

$$\boxed{\Omega \approx \omega_0}$$

$$\boxed{\phi = 0}$$

$$\boxed{p_0 = \frac{eV_0}{\Omega} \approx \frac{eV_0}{\omega_0}}$$

La durée caractéristique d'évolution de $p_m(t) = p_0 e^{\alpha t}$ est $2\tau \gg 2\pi/\Omega$. Avec $r_0 = -p_0/e$ : $p_0 = -e r_0$.

### Q11
> [!INDICATION]
> Énergie potentielle élastique E_p = ½m_eω₀²r² ; exprimer r(t) avec r₀, e^{−t/(2τ)} et sin(Ωt).

#### Solution
$$\boxed{E_p(t) = \frac{1}{2}m_e\omega_0^2 r_0^2\,e^{-t/\tau}\sin^2(\Omega t)}$$

### Q12
> [!INDICATION]
> Dériver r(t) ; en faible amortissement, négliger le terme en 1/(2τ) devant Ω cos(Ωt) dans la dérivée.

#### Solution
$$E_c(t) = \frac{1}{2}m_e\dot{r}^2$$

avec $\dot{r} = r_0 e^{-t/(2\tau)}\left[\Omega\cos(\Omega t) - \frac{1}{2\tau}\sin(\Omega t)\right]$. En négligeant la variation temporelle de l'exponentielle devant celle du sinus :

$$\boxed{E_c(t) \approx \frac{1}{2}m_e\omega_0^2 r_0^2\,e^{-t/\tau}\cos^2(\Omega t)}$$

> [!PIEGE]
> C'est en dérivant que le facteur exponentiel fait apparaître 1/(2τ) ; en régime de faible amortissement on garde l'exponentielle dans l'amplitude mais on néglige son taux dans la dérivée : c'est l'approximation de l'enveloppe lentement variable.

### Q13
> [!INDICATION]
> Sommer E_p et E_c : sin² + cos² = 1. Exprimer le résultat avec p_m(t) via r₀ = −p₀/e.

#### Solution
$$E_m(t) = E_p(t) + E_c(t)$$

$$E_m(t) = \frac{1}{2}m_e\omega_0^2 r_0^2\,e^{-t/\tau}$$

$$\boxed{E_m(t) = \frac{m_e\omega_0^2}{2e^2}\,p_m(t)^2}$$

$$\boxed{E_m(t) = E_m(0)\,e^{-t/\tau}}$$

**Durée caractéristique d'amortissement de l'énergie : τ** (l'amplitude est amortie sur 2τ, l'énergie sur τ).

**II.4 — Modélisation du mouvement par une méthode numérique**

Cette sous-partie fait résoudre numériquement $\ddot{r} + 2\lambda\dot{r} + \omega_0^2 r = 0$ par la méthode d'Euler explicite, programmée en Python dans l'énoncé. **Rappel de cours** : Euler explicite : $y_{n+1} = y_n + h f(t_n, y_n)$ ; on pose v = ṙ pour se ramener à un système du premier ordre ; l'erreur globale est en O(h).

### Q14
> [!INDICATION]
> Poser v = ṙ. Quelles sont les deux équations du premier ordre ? À la date t_n, comment calcule-t-on a_n, puis r_{n+1} et v_{n+1} ?

> [!INDICATION]
> Quelle approximation des dérivées cela représente-t-il (ordre de l'erreur) ?

#### Solution
Système du premier ordre : $\dot{r} = v$, $\dot{v} = a = -2\lambda v - \omega_0^2 r$. À la date $t_n$ (pas $h = T/N$) :

- $a_n = -2\lambda v_n - \omega_0^2 r_n$ ;
- $r_{n+1} = r_n + v_n h$ ;
- $v_{n+1} = v_n + a_n h$.

**Approximation** : $\dot{r}(t_n) \approx \frac{r_{n+1}-r_n}{h}$ (tangente sur chaque pas) — erreur locale en $O(h^2)$, erreur globale en $O(h)$. Dans le code, la ligne 17 met à jour simultanément (x, v, a) à partir des valeurs anciennes.

### Q15
> [!INDICATION]
> Dérouler la boucle à la main : N = 3, h = T/N = 50, x₀ = 0, v₀ = 1, a₀ = −2λv₀ − ω²x₀. Quelles valeurs de x après chaque itération ?

#### Solution
Avec omega = 1,4 et lamda = 0,03 : a₀ = −0,06.

| i | x avant | v avant | a avant | x après | v après |
|---|---|---|---|---|---|
| 0 | 0 | 1 | −0,06 | 50 | −2 |
| 1 | 50 | −2 | −0,06 | −50 | −5 |
| 2 | −50 | −5 | −97,88 | −300 | −4899 |

$$\boxed{\texttt{euler(3,0,1)\ renvoie\ } \texttt{array([50.,\ -50.,\ -300.])}}$$

(la fonction ne renvoie que `tab_1`).

> [!PIEGE]
> Attention à l'évaluation simultanée de la ligne 17 : le a utilisé dans v+a*h est l'ancienne accélération, pas la nouvelle.

### Q16
> [!INDICATION]
> Remplacer « for i in range(N) » par un compteur i initialisé à 0, une condition « tant que i < N », et l'incrémentation i = i + 1 en fin de boucle.

#### Solution
```python
i = 0
while i < N:
    (x,v,a)=(x+v*h,v+a*h,-2*lamda*v-omega*omega*x)
    tab_1[i] = x
    tab_2[i] = v
    i = i + 1
```

Mêmes résultats que la boucle `for` des lignes 16–19.

### Q17
> [!INDICATION]
> La solution exacte tracée est r(t) = (v₀/Ω)e^{−λt} sin(Ωt) avec Ω = √(ω²−λ²) et v₀ = 1. Que vaut son premier maximum, atteint quand e^{−λt} ≈ 1 ?

> [!INDICATION]
> Lire ce premier maximum sur la courbe de la page 10, en déduire Ω puis ω. Les oscillations sont-elles aussi serrées que sur la courbe d'Euler de la page 9 ?

#### Solution
Le premier maximum de la solution exacte, atteint vers $t \approx \pi/(2\Omega)$ où $e^{-\lambda t} \approx 1$, vaut environ $1/\Omega$. On lit sur la courbe de la page 10 un premier maximum d'environ 0,33 :

$$\Omega \approx \frac{1}{0{,}33} \approx 3$$

$$\boxed{\omega = \sqrt{\Omega^2 + \lambda^2} \approx 3}$$

(en unités arbitraires du programme ; λ² ≈ 10⁻³ est négligeable devant Ω²). Recoupement : les oscillations de la page 10 sont environ deux fois plus serrées que celles de la page 9 (pseudo-période ≈ 2,1 au lieu de ≈ 4,5). La valeur masquée n'est donc pas omega = 1,4 de la ligne 6.

> [!PIEGE]
> Ne pas lire la pseudo-période sur la courbe d'Euler de la page 9, tracée avec omega = 1,4 : la ligne 27 redéfinit omega, et c'est la courbe de la page 10 qu'il faut exploiter.

### Q18
> [!INDICATION]
> Les deux courbes n'ont pas la même pulsation (Q17), mais l'enveloppe exacte décroît en e^{−λt} quelle que soit ω. Par combien l'amplitude doit-elle être divisée entre t = 0 et t = 150 ?

> [!INDICATION]
> Par combien est-elle divisée sur la courbe d'Euler de la page 9 ? Le pas h = 0,01, petit devant la pseudo-période, suffit-il à garantir une solution fidèle sur plus de trente périodes ?

#### Solution
Non. Avec λ = 0,03, l'amplitude exacte doit être divisée par $e^{4{,}5} \approx 90$ entre t = 0 et t = 150, ce que montre la courbe de la page 10 (de 0,33 à quelques millièmes). La courbe d'Euler (page 9) restitue bien la pseudo-période (≈ 4,5) et l'amplitude initiale (≈ 0,7), mais son amplitude ne passe que de 0,7 à 0,15–0,2 environ, soit une division par 4 : l'amortissement est fortement sous-estimé.

La méthode d'Euler explicite n'est pas conservative : pour un oscillateur non amorti, chaque pas multiplie la norme du vecteur (ωr, v) par √(1 + ω²h²) > 1. Cette erreur, faible à chaque pas (h = 0,01 ≪ 4,5), s'accumule sur plus de trente pseudo-périodes ; la mise à jour de v avec l'accélération du pas précédent (ligne 17, voir Q15) l'accentue encore. **La méthode d'Euler explicite ne donne donc pas ici une solution satisfaisante** : il faudrait diminuer h ou employer un schéma d'ordre plus élevé.

> [!METHODE]
> Pour valider un schéma numérique, comparer à la solution exacte quand elle existe, sur toute la durée simulée : un pas petit devant la pseudo-période ne suffit pas, car l'erreur d'Euler explicite s'accumule d'une période à l'autre (amplification artificielle des oscillations).

#### Compléments de cours — Partie II (électrostatique de la boule chargée, oscillateur amorti, Euler explicite)

**Champ créé par une boule uniformément chargée** (Q3–Q5). Par symétrie sphérique, $\vec{E}(M) = E_r(r)\vec{e_r}$. Le théorème de Gauss sur une sphère de rayon r donne : à l'intérieur ($r \le a$), $E_r = \frac{e r}{4\pi\varepsilon_0 a^3}$ (champ linéaire en r, nul au centre) ; à l'extérieur, $E_r = \frac{e}{4\pi\varepsilon_0 r^2}$ (comme une charge ponctuelle). Une charge −e placée à l'intérieur subit $\vec{F} = -e\vec{E} = -\frac{e^2}{4\pi\varepsilon_0 a^3}\vec{r}$ : c'est la loi de Hooke, avec $\omega_0^2 = \frac{e^2}{4\pi\varepsilon_0 m_e a^3}$.

**Oscillateur harmonique amorti** (Q10–Q13). L'équation $\ddot{x} + \frac{1}{\tau}\dot{x} + \omega_0^2 x = 0$ admet, en régime pseudo-périodique ($1/\tau \ll \omega_0$), la solution $x(t) = x_0 e^{-t/(2\tau)}\sin(\Omega t + \phi)$ avec $\Omega \approx \omega_0$. L'amplitude s'amortit sur la durée 2τ, l'énergie $E_m \propto x_0^2 e^{-t/\tau}$ sur la durée τ : **l'énergie s'amortit deux fois plus vite que l'amplitude** (car elle est quadratique).

**Méthode d'Euler explicite** (Q14–Q18). Pour $\dot{y} = f(t,y)$ : $y_{n+1} = y_n + h f(t_n, y_n)$, avec $h = T/N$. Pour une équation du second ordre, on pose $v = \dot{r}$ et on itère simultanément sur (r, v). Erreur globale en O(h) : la méthode est d'autant meilleure que h est petit devant les échelles de temps. Appliquée à un oscillateur, elle n'est pas conservative : sans amortissement, chaque pas multiplie l'énergie par 1 + ω²h², d'où un amortissement sous-estimé sur une longue durée (Q18). Le test `euler(3,0,1)` = [50, −50, −300] se vérifie à la main en déroulant trois itérations avec h = 50.

## Partie III — Rayonnement de l'atome de Thomson excité et largeur spectrale de la raie d'émission

Cette partie justifie physiquement l'amortissement introduit en II.3 : l'électron oscillant rayonne (dipôle oscillant), et la puissance rayonnée est prélevée sur l'énergie mécanique. **Rappels de cours** : en zone de rayonnement (r ≫ λ), l'onde est localement plane, E et B sont transverses, $\vec{E}\wedge\vec{B}$ est selon $\vec{e_r}$, E = cB ; vecteur de Poynting $\vec{\Pi} = \frac{1}{\mu_0}\vec{E}\wedge\vec{B}$ ; moyenne temporelle de sin² sur une période : 1/2 ; $\int_0^\pi \sin^3\theta\,d\theta = 4/3$.

**III.1 — Puissance rayonnée par un atome excité**

### Q19
> [!INDICATION]
> Quelles sont les trois distances du problème (taille de la source a, longueur d'onde λ, distance d'observation r) ? Dans la zone de rayonnement, que devient la structure de l'onde ?

#### Solution
$$\boxed{a \ll \lambda \ll r}$$

- $a \ll \lambda$ : la source est ponctuelle à l'échelle de λ (approximation dipolaire) ;
- $r \gg \lambda$ : zone de rayonnement, où les termes en 1/r² et 1/r³ sont négligeables devant 1/r ; l'onde y est localement plane, transverse, avec E = cB.

### Q20
> [!INDICATION]
> Analyse dimensionnelle : quelles sont les unités de μ₀p̈/r et de μ₀p̈/(rc) ? Lequel est un champ électrique, lequel un champ magnétique ?

> [!INDICATION]
> Symétrie : p est porté par e_z (vecteur polaire) ; en zone de rayonnement (e_r, E, B) est direct et E = cB. Quelles directions pour E et B ?

#### Solution
$[\mu_0\ddot{p}/r] = \mathrm{V/m}$ et $[\mu_0\ddot{p}/(rc)] = \mathrm{T}$ ; par symétrie autour de (Oz), E est dans le plan $(\vec{e_r},\vec{e_\theta})$ et B selon $\vec{e_\phi}$. D'où :

$$\boxed{\vec{E}(M,t) = \frac{\mu_0}{4\pi r}\sin\theta\,\ddot{p}\left(t-\frac{r}{c}\right)\vec{e_\theta}}$$

$$\boxed{\vec{B}(M,t) = \frac{\mu_0}{4\pi r c}\sin\theta\,\ddot{p}\left(t-\frac{r}{c}\right)\vec{e_\phi}}$$

### Q21
> [!INDICATION]
> Poynting : Π = (1/μ₀) E∧B. Avec p_z = p_m sin(ω₀t), calculer la moyenne temporelle de p̈² (= ω₀⁴p_m²/2).

#### Solution
$$\vec{\Pi} = \frac{\mu_0}{16\pi^2 r^2 c}\sin^2\theta\,\ddot{p}^2\left(t-\frac{r}{c}\right)\vec{e_r}$$

$$\boxed{\overline{\vec{\Pi}} = \frac{\mu_0\omega_0^4 p_m^2}{32\pi^2 c r^2}\sin^2\theta\,\vec{e_r}}$$

$$\boxed{\overline{\vec{\Pi}} = \frac{\omega_0^4 p_m^2}{32\pi^2\varepsilon_0 c^3 r^2}\sin^2\theta\,\vec{e_r}}$$

(la seconde forme utilise $\mu_0 = 1/(\varepsilon_0 c^2)$).

### Q22
> [!INDICATION]
> Intégrer Π̄ sur la sphère de rayon R : le flux élémentaire est Π̄·e_r R²sinθ dθ dφ ; utiliser ∫₀^π sin³θ dθ = 4/3.

#### Solution
$$\Phi_{ray} = \oint \overline{\vec{\Pi}}\cdot\vec{e_r}\,R^2\sin\theta\,d\theta\,d\phi$$

$$\boxed{\Phi_{ray} = \frac{\omega_0^4 p_m^2}{12\pi\varepsilon_0 c^3}}$$

> [!METHODE]
> C'est la formule de Larmor pour un dipôle oscillant : puissance ∝ ω₀⁴p_m². Le facteur angulaire sin²θ (nul sur l'axe du dipôle) disparaît à l'intégration sur la sphère.

### Q23
> [!INDICATION]
> Exprimer p_m² en fonction de E_m grâce à Q13, et substituer dans Q22 pour faire apparaître Φ_ray = γE_m.

#### Solution
D'après Q13, $p_m^2 = \frac{2e^2}{m_e\omega_0^2}E_m$, donc :

$$\boxed{\Phi_{ray} = \gamma E_m}$$

$$\boxed{\gamma = \frac{e^2\omega_0^2}{6\pi\varepsilon_0 m_e c^3}}$$

**III.2 — Amortissement des oscillations**

### Q24
> [!INDICATION]
> Énergie d'un photon : E = hν₀ = ℏω₀. Ordre de grandeur de Φ_ray (Q22) en prenant p_m ~ e·a. En déduire τ_train ≈ E_photon/Φ_ray.

#### Solution
ν₀ = c/λ₀ ≈ 6·10¹⁴ Hz (λ₀ ≈ 500 nm) :

$$E_{photon} = h\nu_0 = \hbar\omega_0 \approx 4\cdot10^{-19}\ \text{J}$$

Avec $p_m \sim e a \approx 1{,}6\cdot10^{-29}$ C·m et $\omega_0 = 2\pi\nu_0 \approx 3{,}8\cdot10^{15}$ rad/s, Q22 donne $\Phi_{ray} \approx 6\cdot10^{-12}$ W, d'où :

$$\boxed{\tau_{train} \approx \frac{E_{photon}}{\Phi_{ray}} \approx 7\cdot10^{-8}\ \text{s} \sim 10^{-7}\ \text{s}}$$

**Commentaire** : durée très courte macroscopiquement, mais très grande devant T₀ ≈ 1,7·10⁻¹⁵ s : le train comporte ~10⁷–10⁸ oscillations (raie très fine) : l'amortissement est lent à l'échelle de la période, ce qui justifie l'hypothèse de faible amortissement de la partie II.

### Q25
> [!INDICATION]
> Bilan d'énergie entre t et t+δt : l'énergie rayonnée pendant δt est Φ_ray δt, prélevée sur E_m.

#### Solution
$$\boxed{E_m(t+\delta t) - E_m(t) = -\Phi_{ray}\,\delta t}$$

### Q26
> [!INDICATION]
> Passer à la limite δt → 0 avec Φ_ray = γE_m (Q23) : quelle équation différentielle pour E_m ? Quelle durée caractéristique τ = 1/γ ?

> [!INDICATION]
> Ordre de grandeur de τ dans le visible (ω₀ ≈ 3,8·10¹⁵ rad/s). Vérifier que τ ≫ 2π/ω₀.

#### Solution
$$\frac{dE_m}{dt} = -\gamma E_m$$

$$\boxed{E_m(t) = E_m(0)\,e^{-t/\tau}}$$

$$\boxed{\tau = \frac{1}{\gamma} = \frac{6\pi\varepsilon_0 m_e c^3}{e^2\omega_0^2}}$$

Avec $\omega_0 \approx 3{,}8\cdot10^{15}$ rad/s : $\gamma \approx 8\cdot10^{7}$ s⁻¹, donc

$$\boxed{\tau \approx 1{,}2\cdot10^{-8}\ \text{s} \sim 10^{-8}\ \text{s}}$$

Vérification : $\frac{2\pi/\omega_0}{\tau} \approx 10^{-7} \ll 1$ — la décroissance est très lente devant la pseudo-période, l'hypothèse de faible amortissement ($1/\tau \ll \omega_0$) est vérifiée.

### Q27
> [!INDICATION]
> Durée du train d'onde = τ. Largeur spectrale naturelle : Δν ≈ 1/τ (relation temps-fréquence). Ordre de grandeur.

#### Solution
$$\boxed{\tau_0 \approx \tau \sim 10^{-8}\ \text{s}}$$

$$\boxed{\Delta\nu_{naturelle} \approx \frac{1}{\tau} \approx \gamma \sim 10^{8}\ \text{Hz} \ (\sim 100\ \text{MHz})}$$

conforme au document 3.

#### Compléments de cours — Partie III (dipôle oscillant, Larmor, cohérence)

**Rayonnement du dipôle oscillant** (Q19–Q23). En zone de rayonnement ($a \ll \lambda \ll r$), les champs d'un dipôle p(t) = p_z(t)e_z valent, au point M(r,θ,φ) :
$\vec{E} = \frac{\mu_0}{4\pi r}\sin\theta\,\ddot{p}(t-r/c)\vec{e_\theta}$ et $\vec{B} = \frac{\vec{e_r}\wedge\vec{E}}{c}$. La puissance moyenne rayonnée (formule de Larmor) est $\Phi = \frac{\omega_0^4 p_m^2}{12\pi\varepsilon_0 c^3} = \frac{\mu_0\omega_0^4 p_m^2}{12\pi c}$ : elle est proportionnelle au carré de l'amplitude du dipôle et à ω₀⁴.

**Amortissement radiatif** (Q25–Q27). En écrivant que l'énergie rayonnée est prélevée sur E_m ($dE_m/dt = -\Phi_{ray} = -\gamma E_m$), on trouve $E_m(t) = E_m(0)e^{-t/\tau}$ avec $\tau = 1/\gamma = \frac{6\pi\varepsilon_0 m_e c^3}{e^2\omega_0^2}$ (~10⁻⁸ s dans le visible). La largeur naturelle de la raie vaut $\Delta\nu \approx 1/\tau$ : c'est le lien incertitude temps-fréquence appliqué à l'émission.

## Partie IV — Mesure interférométrique de la durée d'un train d'onde

Cette partie mesure la largeur de la raie verte du mercure avec un Michelson : on passe d'une raie strictement monochromatique (anneaux bien contrastés) à une raie de largeur finie Δν = 1/τ₀ (brouillage). **Rappels de cours** : lame d'air d'épaisseur e éclairée sous l'incidence i : δ = 2e cos i ; intensité de deux ondes cohérentes de même amplitude : I = I₁+I₂+2√(I₁I₂)cos(2πδ/λ) ; facteur de visibilité = contraste des franges ; sin a − sin b = 2cos((a+b)/2)sin((a−b)/2).

**IV.1 — Interféromètre de Michelson idéal**

### Q28
> [!INDICATION]
> Quelle est l'image de M2 à travers la séparatrice Sp ? Le montage est équivalent à quelle lame d'épaisseur ? Représenter deux rayons issus de S qui interfèrent en M.

#### Solution
L'image de M2 dans Sp est M2′ : le montage équivaut à une **lame d'air** d'épaisseur e_lame entre M1 et M2′. Deux rayons issus de S interfèrent en M : l'un réfléchi sur M1 (S → Sp → M1 → Sp → L → M), l'autre sur M2 (S → Sp → M2 → Sp → L → M) ; en schéma équivalent, deux réflexions sur les deux faces de la lame, sous l'inclinaison $i(M) = (\overrightarrow{CF'},\overrightarrow{CM})$. Franges localisées à l'infini, observées au foyer image F′ de L.

### Q29
> [!INDICATION]
> Différence de marche de la lame d'air : δ = 2e cos i, à justifier avec les deux images de la source par M1 et M2′. Intensité : deux faisceaux d'intensité I₀/4 chacun (une réflexion et une transmission sur la séparatrice 50/50).

#### Solution
Dans le schéma équivalent, les deux rayons issus d'un même point de la source semblent provenir de ses images S₁ par M1 et S₂ par M2′, situées sur une même normale aux miroirs avec S₁S₂ = 2e_lame. Les deux rayons qui interfèrent en M émergent parallèles, inclinés de i sur cette normale. D'après le théorème de Malus, les chemins optiques jusqu'à M sont égaux à partir d'un même plan d'onde orthogonal aux rayons : la différence de marche est la projection de S₁S₂ sur leur direction (n_air = 1).

$$\boxed{\delta = 2e_{lame}\cos i}$$

$$\boxed{I(M) = \frac{I_0}{2}\left[1+\cos\left(\frac{2\pi\delta}{\lambda_0}\right)\right]}$$

$$\boxed{I(M) = I_0\cos^2\left(\frac{\pi\delta}{\lambda_0}\right)}$$

**Aspect** : anneaux d'égale inclinaison centrés sur F′, brillants si $\delta = p\lambda_0$.

**IV.2 — Largeur spectrale d'une raie d'émission**

### Q30
> [!INDICATION]
> Chaque composante ν de la raie crée ses anneaux avec l'ordre p = δν/c. Que se passe-t-il quand l'écart d'ordre entre ν₀ et ν₀+Δν/2 atteint ~1/2 ?

#### Solution
Brouillage : les anneaux brillants d'une composante recouvrent les anneaux sombres d'une autre → perte de contraste, d'autant plus précoce que p est grand. Avec $p(\nu) = \frac{2e_{lame}\cos i\,\nu}{c}$ :

$$\boxed{\Delta p = \frac{e_{lame}\cos i\,\Delta\nu}{c}}$$

### Q31
> [!INDICATION]
> Au centre (i = 0), le contraste se perd quand l'écart d'ordre entre les bords de la raie, ν₀ − Δν/2 et ν₀ + Δν/2, atteint ~1, c'est-à-dire quand le Δp de Q30 atteint ~1/2 : l'anneau brillant du bord tombe sur l'anneau sombre du centre.

> [!INDICATION]
> Écrire 2e_lim Δν/c ~ 1. Avec Δν = 1/τ₀, exprimer e_lim, puis ordre de grandeur (τ₀ ~ 10⁻⁸ s).

#### Solution
$$\frac{2e_{lim}\,\Delta\nu}{c} \sim 1$$

$$\boxed{e_{lim} \sim \frac{c}{2\Delta\nu} = \frac{c\,\tau_0}{2}}$$

Le retard 2e_lim/c entre les deux bras atteint alors la durée du train d'onde, ce que confirme le calcul exact de Q34. Avec τ₀ ~ 10⁻⁸ s : $e_{lim} \sim 1{,}5$ m, de l'ordre du **mètre**.

### Q32
> [!INDICATION]
> En F′ (i = 0) : δ(F′) = 2e_lame = cτ(F′). τ(F′) est le retard temporel entre bras. Contribution d'une bande dν : dI = (I_ν dν/2)[1+cos(2πντ)]. Ordre p = ντ.

#### Solution
$$\boxed{\tau(F') = \frac{2e_{lame}}{c}}$$

(τ(F′) = retard temporel entre les deux bras). Contribution spectrale :

$$dI(F') = \frac{I_\nu(\nu)\,d\nu}{2}\left[1+\cos\left(2\pi\nu\tau(F')\right)\right]$$

$$\boxed{p(F',\nu) = \nu\,\tau(F')}$$

### Q33
> [!INDICATION]
> Intégrer dI sur le profil rectangulaire [ν₀−Δν/2, ν₀+Δν/2]. Pour l'intégrale du cosinus, utiliser sin a − sin b = 2cos((a+b)/2)sin((a−b)/2) ; faire apparaître sinc(πΔντ).

#### Solution
$$I = \frac{I_{vm}}{2}\int_{\nu_0-\Delta\nu/2}^{\nu_0+\Delta\nu/2}\left[1+\cos(2\pi\nu\tau)\right]d\nu$$

$$\int \cos(2\pi\nu\tau)d\nu = \frac{2\cos(2\pi\nu_0\tau)\sin(\pi\Delta\nu\tau)}{2\pi\tau}$$

$$\boxed{I = \frac{I_0}{2}\left[1+\Gamma(\tau)\cos(2\pi\nu_0\tau)\right]}$$

$$\boxed{\Gamma(\tau) = \mathrm{sinc}(\pi\Delta\nu\tau)}$$

Γ(τ) = **facteur de visibilité** (variation lente devant les oscillations en cos(2πν₀τ)).

### Q34
> [!INDICATION]
> Allure de I(τ) : oscillations de période 1/ν₀ modulées par sinc(πΔντ). Premier zéro de Γ : πΔντ = π. Comparer à τ₀ = 1/Δν.

#### Solution
Oscillations rapides (période 1/ν₀ en τ) sous l'enveloppe sinc(πΔντ). Première annulation de contraste :

$$\boxed{\tau = \frac{1}{\Delta\nu} = \tau_0}$$

Le contraste disparaît quand le retard atteint la **durée du train d'onde** : le Michelson mesure le temps de cohérence.

### Q35
> [!INDICATION]
> e_lame = 15,00 mm → τ = 2e_lame/c. Δν_exp = 1/τ = c/(2e_lame). Conclure sur τ₀.

#### Solution
$$\tau = \frac{2\times15{,}00\cdot10^{-3}}{3{,}0\cdot10^{8}} = 1{,}0\cdot10^{-10}\ \text{s}$$

$$\boxed{\Delta\nu_{exp} = \frac{c}{2e_{lame}} = 1{,}0\cdot10^{10}\ \text{Hz} \sim 10^{10}\ \text{Hz}}$$

$$\boxed{\tau_0 = \frac{1}{\Delta\nu_{exp}} \approx 10^{-10}\ \text{s}}$$

Cette durée est environ cent fois plus courte que la durée d'émission radiative τ ~ 10⁻⁸ s de Q26–Q27 : la raie mesurée est environ cent fois plus large que la largeur naturelle. D'autres causes d'élargissement (document 3) l'emportent ; la partie V étudie l'effet Doppler.

#### Compléments de cours — Partie IV (Michelson, cohérence temporelle)

**Lame d'air** (Q28–Q29). Un Michelson réglé en franges d'égale inclinaison équivaut à une lame d'air d'épaisseur e = e_lame entre M1 et l'image M2′ de M2. Différence de marche δ = 2e cos i ; intensité $I = \frac{I_0}{2}[1+\cos(2\pi\delta/\lambda)]$ (séparatrice 50/50) ; les franges sont des anneaux centrés sur l'axe optique.

**Raie de largeur finie et visibilité** (Q30–Q35). Pour un spectre I_ν(ν), l'intensité au centre vaut $I(\tau) = \frac{1}{2}\int I_\nu(\nu)[1+\cos(2\pi\nu\tau)]d\nu$ avec τ = 2e/c. Pour un profil rectangulaire de largeur Δν autour de ν₀, $I = \frac{I_0}{2}[1+\mathrm{sinc}(\pi\Delta\nu\tau)\cos(2\pi\nu_0\tau)]$ : le facteur de visibilité Γ(τ) = sinc(πΔντ) s'annule pour τ = 1/Δν = τ₀. **Le brouillage apparaît quand la différence de marche (en durée) atteint le temps de cohérence τ₀ = 1/Δν** ; la mesure de e_lim (ou de la position de la première annulation) donne directement τ₀ et Δν.

## Partie V — Largeur Doppler d'une raie d'émission

Dernière partie, indépendante : on établit la formule Doppler non relativiste par un calcul de temps de propagation (V.1), puis on traite le gaz de mercure comme un gaz parfait 1D dans un puits infini, avec statistique de Boltzmann (V.2), pour en déduire l'élargissement Doppler de la raie (V.3). **Rappels de cours** : puits infini 1D : φ_n(x) = sin(nπx/L), E_n = n²π²ℏ²/(2m*L²) ; statistique de Boltzmann : probabilité ∝ e^{−E/k_BT} ; intégrales utiles ∫₀^∞ E^{−1/2}e^{−βE}dE = √(π/β), ∫₀^∞ E^{1/2}e^{−βE}dE = √π/(2β^{3/2}) ; théorème de l'équipartition de l'énergie.

**V.1 — Décalage Doppler**

### Q36
> [!INDICATION]
> Le premier maximum émis à t = 0 en x = 0 parcourt la distance d à la vitesse c.

#### Solution
$$\boxed{t_1 = \frac{d}{c}}$$

### Q37
> [!INDICATION]
> Le deuxième maximum est émis à t = T₀ = 1/ν₀ ; à cet instant l'émetteur est en x = V_xT₀, donc à la distance d − V_xT₀ du récepteur.

#### Solution
$$\boxed{t_2 = T_0 + \frac{d - V_xT_0}{c}}$$

### Q38
> [!INDICATION]
> Période reçue T = t₂ − t₁ ; fréquence ν = 1/T ; développer au premier ordre en V_x/c.

#### Solution
$$T = t_2 - t_1 = T_0\left(1-\frac{V_x}{c}\right)$$

$$\nu = \frac{1}{T} = \frac{\nu_0}{1-V_x/c}$$

Pour $V_x \ll c$ :

$$\boxed{\nu \approx \nu_0\left(1+\frac{V_x}{c}\right)}$$

> [!PIEGE]
> Le signe : un émetteur qui se rapproche (V_x > 0 vers le récepteur) donne ν > ν₀ (décalage vers le bleu) ; s'éloigner donnerait ν < ν₀ (rouge).

**V.2 — Distribution des vitesses dans un gaz parfait unidimensionnel**

### Q39
> [!INDICATION]
> Puits infini → spectre discret ou continu ? Masse d'un atome : M_Hg/N_A, avec M_Hg ≈ 2·10⁻¹ kg/mol.

#### Solution
Spectre **discret** (niveaux quantifiés).

$$m^* = \frac{M_{Hg}}{N_A} \approx \frac{2\cdot10^{-1}}{6\cdot10^{23}}$$

$$\boxed{m^* \approx 3\cdot10^{-25}\ \text{kg} \sim 10^{-25}\ \text{kg}}$$

### Q40
> [!INDICATION]
> Équation de Schrödinger indépendante du temps avec V = 0 dans ]0,L[ (donnée dans l'énoncé). Conditions aux limites : continuité de φ avec φ = 0 dehors.

#### Solution
$$\boxed{\frac{d^2\phi}{dx^2} + \frac{2m^*E}{\hbar^2}\phi = 0}$$

$$\boxed{\phi(0) = 0}$$

$$\boxed{\phi(L) = 0}$$

### Q41
> [!INDICATION]
> Solutions φ_n = sin(nπx/L) ; E_n = ℏ²k_n²/(2m*) avec k_n = nπ/L. Application numérique avec ℏ ≈ 10⁻³⁴, L = 0,1 m, m* ≈ 3·10⁻²⁵ kg.

#### Solution
Avec $k = \sqrt{2m^*E}/\hbar$ (E > 0), la solution générale est $\phi(x) = A\cos(kx) + B\sin(kx)$ ; $\phi(0) = 0$ impose A = 0, puis $\phi(L) = 0$ impose $kL = n\pi$ avec n ≥ 1.

D'où $\phi_n(x) = \sin(n\pi x/L)$ et $E_n = \hbar^2k_n^2/(2m^*)$ :

$$\boxed{E_n = n^2 E_1}$$

avec

$$\boxed{E_1 = \frac{\pi^2\hbar^2}{2m^*L^2}}$$

$$\boxed{E_1 \approx 1{,}7\cdot10^{-41}\ \text{J} \sim 10^{-41}\ \text{J}}$$

### Q42
> [!INDICATION]
> n₁ tel que n₁²E₁ = k_BT_gaz. Écart relatif (E_{n+1}−E_n)/E_n = (2n+1)/n² ≈ 2/n₁. Conclusion sur le caractère continu ?

#### Solution
$$n_1 = \sqrt{\frac{k_BT_{gaz}}{E_1}} \approx \sqrt{\frac{10^{-20}}{1{,}7\cdot10^{-41}}}$$

$$\boxed{n_1 \approx 2\cdot10^{10} \sim 10^{10}}$$

$$\boxed{\frac{E_{n_1+1}-E_{n_1}}{E_{n_1}} \approx \frac{2}{n_1} \sim 10^{-10} \ll 1}$$

Le spectre est **approximativement continu** à l'échelle k_BT.

### Q43
> [!INDICATION]
> Inverser E = n²E₁.

#### Solution
$$\boxed{n(E) = \sqrt{\frac{E}{E_1}}}$$

### Q44
> [!INDICATION]
> dn = (dn/dE)dE ; calculer dn/dE = 1/(2√(E₁E)) = densité d'états ρ(E).

#### Solution
$$\boxed{dn = \rho(E)\,dE}$$

$$\boxed{\rho(E) = \frac{1}{2\sqrt{E_1 E}}}$$

### Q45
> [!INDICATION]
> Statistique de Boltzmann : probabilité d'un état d'énergie E ∝ e^{−E/k_BT}.

#### Solution
$$\boxed{P(E) \propto e^{-\beta E}}$$

$$\boxed{\beta = \frac{1}{k_BT_{gaz}}}$$

### Q46
> [!INDICATION]
> dP(E) = (nombre d'états dn) × (probabilité d'un état), à une constante près : f(E) ∝ ρ(E)e^{−βE}.

#### Solution
$$\boxed{f(E) = C\,\frac{e^{-\beta E}}{2\sqrt{E_1 E}}}$$

### Q47
> [!INDICATION]
> ∫₀^∞ dP = 1 = normalisation. Utiliser ∫₀^∞ E^{−1/2}e^{−βE}dE = √(π/β) pour trouver C.

#### Solution
$$C\cdot\frac{1}{2\sqrt{E_1}}\sqrt{\frac{\pi}{\beta}} = 1$$

$$\boxed{f(E) = \sqrt{\frac{\beta}{\pi E}}\,e^{-\beta E}}$$

### Q48
> [!INDICATION]
> ⟨E⟩ = ∫ E f(E)dE avec ∫₀^∞ E^{1/2}e^{−βE}dE = √π/(2β^{3/2}). Retrouver ½k_BT. Quel théorème ? u² = 2⟨E⟩/m*.

#### Solution
$$\langle E\rangle = \sqrt{\frac{\beta}{\pi}}\cdot\frac{\sqrt{\pi}}{2\beta^{3/2}}$$

$$\boxed{\langle E\rangle = \frac{1}{2\beta} = \frac{k_BT_{gaz}}{2}}$$

C'est un cas particulier du **théorème de l'équipartition de l'énergie** : à l'équilibre thermique, chaque degré de liberté quadratique d'un système classique contribue pour ½k_BT à l'énergie moyenne ; ici, un seul terme $\frac{1}{2}m^*V_x^2$. D'où, avec $\langle E\rangle = \frac{1}{2}m^*u^2$ :

$$u = \sqrt{\frac{k_BT_{gaz}}{m^*}} \approx \sqrt{\frac{10^{-20}}{3\cdot10^{-25}}}$$

$$\boxed{u \approx 2\cdot10^{2}\ \text{m/s} \sim 10^{2}\ \text{m/s}}$$

> [!METHODE]
> Gaz parfait classique en 1D : ⟨E⟩ = ½k_BT par degré de liberté quadratique (équipartition), donc u = √(k_BT/m*) — la vitesse quadratique moyenne ne dépend que de T et de la masse.

**V.3 — Élargissement spectral par effet Doppler**

### Q49
> [!INDICATION]
> ν± = ν₀(1 ± u/c) pour V_x = ±u. Δν_DOP = ν₊ − ν₋ = 2ν₀u/c. Ordre de grandeur avec ν₀ = c/λ₀ ≈ 6·10¹⁴ Hz et u ~ 10² m/s.

> [!INDICATION]
> Comparer à la largeur naturelle (Q27, ~10⁸ Hz) et à la largeur mesurée (Q35, ~10¹⁰ Hz) ; conclure sur l'origine de la largeur observée.

#### Solution
$$\nu_+ = \nu_0\left(1+\frac{u}{c}\right)$$

$$\nu_- = \nu_0\left(1-\frac{u}{c}\right)$$

$$\boxed{\Delta\nu_{DOP} = \frac{2\nu_0 u}{c}}$$

$$\Delta\nu_{DOP} \approx \frac{2\times6\cdot10^{14}\times2\cdot10^{2}}{3\cdot10^{8}}$$

$$\boxed{\Delta\nu_{DOP} \approx 8\cdot10^{8}\ \text{Hz} \sim 10^{9}\ \text{Hz}}$$

**Conclusion** : Δν_DOP ~ 10⁹ Hz domine la largeur naturelle (Q27 : ~10⁸ Hz) d'un facteur ~10 : la largeur de la raie n'est pas fixée par la durée de vie radiative, **l'élargissement Doppler thermique l'emporte** (cohérent avec le document 3 : Doppler ~100× naturel). Il reste cependant environ dix fois inférieur à la largeur mesurée en Q35 (~10¹⁰ Hz ; l'énoncé renvoie à Q27) : l'effet Doppler n'explique qu'une partie de l'écart, le reste pouvant venir de l'élargissement collisionnel (document 3) et du caractère grossier du modèle (gaz unidimensionnel).

#### Compléments de cours — Partie V (Doppler, puits infini, Boltzmann)

**Effet Doppler non relativiste** (Q36–Q38). Pour un émetteur animé d'une vitesse V_x ≪ c se rapprochant de l'observateur, la fréquence reçue vaut $\nu \approx \nu_0(1+V_x/c)$ (formule démontrée par le calcul des dates de réception de deux maxima successifs). Conséquence : la distribution des vitesses du gaz se traduit en distribution des fréquences reçues autour de ν₀.

**Particule dans un puits infini 1D** (Q39–Q44). Niveaux $E_n = n^2E_1$ avec $E_1 = \frac{\pi^2\hbar^2}{2m^*L^2}$ ; pour les énergies thermiques (~k_BT ≫ E₁ car n₁ ~ 10¹⁰), l'écart relatif entre niveaux voisins, ~2/n₁ ~ 10⁻¹⁰, est négligeable : le spectre est quasi continu. Densité d'états : $\rho(E) = \frac{dn}{dE} = \frac{1}{2\sqrt{E_1E}}$.

**Statistique de Boltzmann en énergie** (Q45–Q48). La densité de probabilité de l'énergie vaut $f(E) = \rho(E)e^{-\beta E}/Z$ ; avec la densité d'états du puits 1D, $f(E) = \sqrt{\beta/(\pi E)}e^{-\beta E}$, d'où $\langle E\rangle = \frac{1}{2}k_BT$ (équipartition, 1 ddl quadratique) et $u = \sqrt{k_BT/m^*}$ (~200 m/s à 1000 K pour Hg).

**Élargissement Doppler** (Q49). $\Delta\nu_{DOP} = 2\nu_0u/c$ (~10⁹ Hz pour la raie verte à 1000 K), très supérieur à la largeur naturelle (~10⁸ Hz) : il l'emporte sur l'élargissement naturel dans une lampe à décharge, sans expliquer à lui seul la largeur mesurée en Q35 (~10¹⁰ Hz).

## Bilan

**Méthodes à retenir**

- **Électrostatique à symétrie sphérique** (Q3–Q5) : invariance → E radial ; théorème de Gauss sur une sphère ; à l'intérieur d'une boule uniformément chargée, E ∝ r, donc force de rappel linéaire sur une charge : oscillateur harmonique, $\omega_0 = \sqrt{e^2/(4\pi\varepsilon_0 m_e a^3)}$.
- **Oscillateur amorti** (Q10–Q13) : régime pseudo-périodique si 1/τ ≪ ω₀ ; amplitude amortie sur 2τ, énergie $E_m = \frac{m_e\omega_0^2}{2e^2}p_m^2$ amortie sur τ.
- **Euler explicite** (Q14–Q18) : $y_{n+1} = y_n + h f(t_n,y_n)$ ; système du 1er ordre en posant v = ṙ ; un pas h ≪ pseudo-période ne suffit pas sur une longue durée, car la méthode amplifie artificiellement les oscillations et sous-estime ici l'amortissement (Q18) ; omega masqué ≈ 3, lu sur l'amplitude initiale de la solution exacte (Q17) ; `euler(3,0,1)` = [50, −50, −300] se vérifie à la main.
- **Rayonnement dipolaire** (Q19–Q23) : zone de rayonnement $a \ll \lambda \ll r$ ; E ∝ p̈/r selon e_θ, B ∝ p̈/(rc) selon e_φ ; $\Phi_{ray} = \frac{\omega_0^4p_m^2}{12\pi\varepsilon_0 c^3} = \gamma E_m$ (Larmor), $\gamma = \frac{e^2\omega_0^2}{6\pi\varepsilon_0 m_e c^3}$.
- **Largeur naturelle** (Q24–Q27) : $dE_m/dt = -\gamma E_m$ → τ = 1/γ ~ 10⁻⁸ s, Δν ≈ 1/τ ~ 10⁸ Hz.
- **Michelson en lame d'air** (Q28–Q35) : δ = 2e cos i, I = (I₀/2)[1+cos(2πδ/λ)] ; profil rectangulaire → $I = \frac{I_0}{2}[1+\mathrm{sinc}(\pi\Delta\nu\tau)\cos(2\pi\nu_0\tau)]$ ; premier brouillage à τ = 1/Δν = τ₀ ; e_lame = 15,00 mm → Δν_exp = c/(2e) ~ 10¹⁰ Hz, τ₀ ~ 10⁻¹⁰ s.
- **Doppler et statistique** (Q36–Q49) : ν ≈ ν₀(1+V_x/c) ; puits infini 1D : E_n = n²E₁, quasi-continuité à l'échelle thermique ; Boltzmann : f(E) = √(β/πE)e^{−βE}, ⟨E⟩ = k_BT/2, u ~ 10² m/s ; Δν_DOP = 2ν₀u/c ~ 10⁹ Hz ≫ largeur naturelle, mais environ dix fois inférieur à la largeur mesurée (10¹⁰ Hz).

**Pré-requis à revoir** : théorème de Gauss et symétries, oscillateur harmonique (libre et amorti), rayonnement dipolaire et vecteur de Poynting, interférences à deux ondes et visibilité des franges, puits de potentiel infini, statistique de Boltzmann et équipartition, effet Doppler non relativiste, méthode d'Euler explicite.

**Questions classiques transposables à d'autres sujets** : Q4–Q5 (boule chargée + oscillateur), Q10–Q13 (oscillateur amorti, énergie), Q15–Q16 (Euler en Python, boucle while), Q21–Q23 (Larmor), Q29 (lame d'air), Q33 (sinc et visibilité), Q41–Q48 (puits 1D + Boltzmann), Q49 (Doppler thermique).

**Limites** : la valeur de ω masquée en Q17 et les amplitudes comparées en Q18 sont des lectures graphiques (premier maximum ≈ 0,33 de la solution exacte, enveloppe de la courbe d'Euler) ; les schémas des figures 2 et 3 sont décrits en texte.
