# CCINP MP — Physique 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/97b51f3a4c4e910e575a7103cbbbfb246979d177#diff-caaec3e0fde6fca975f5d915bdff3e546520a9a955838853da3ee5431429de2c) |

## Présentation du sujet

Épreuve spécifique de Physique du concours CCINP, filière MP, session 2022 (épreuve MP5P, durée 4 h, **calculatrices autorisées**). Le sujet, « Rayonnement, réaction de rayonnement et décalage de Lamb », enchaîne **quatre parties et 33 questions** sur un même fil conducteur — l'interaction d'un électron avec le champ qu'il rayonne — et se termine par un document sur l'expérience de Lamb et Retherford (1947) :

- **Partie I — Rayonnement par un dipôle oscillant (Q1–Q7)** : électromagnétisme. Champ lointain, vecteur de Poynting, puissance de Larmor. Questions très guidées, idéales pour démarrer.
- **Partie II — Mise en évidence d'une résonance de puissance (Q8–Q16)** : mécanique + électromagnétisme. Force de réaction de rayonnement, oscillateur amorti par rayonnement, modèle de Thomson, régime forcé et courbe de résonance (largeur, facteur de qualité).
- **Partie III — Étude de la résonance, Informatique Pour Tous (Q17–Q19)** : lecture et complétion de scripts Python (tracé, dichotomie, Newton). Questions courtes et sûres.
- **Partie IV — Déplacement de Lamb (Q20–Q33)** : physique quantique semi-classique (fluctuations du vide, niveaux ns, structure fine, Zeeman, expérience de 1947) puis retour au modèle de Bohr (bilan énergétique, temps de désexcitation).

**Notions du programme mobilisées** : ondes électromagnétiques dans le vide (structure d'onde plane, vecteur de Poynting, densité d'énergie), oscillateur harmonique amorti, théorème de Gauss, niveaux d'énergie et rayonnement, ordres de grandeur et analyse dimensionnelle, algorithmique numérique (dichotomie, Newton) en Python.

La partie I fait établir la formule de Larmor. L'énoncé fournit les données sur le modèle de Bohr, l'énergie du vide par mode, la structure fine et l'effet Zeeman.

**Difficulté et gestion du temps** : 4 h pour 33 questions, soit environ 7 minutes par question en moyenne. Avancer sans s'arrêter ; les questions de cours ou de calcul direct (Q1–Q7, Q12–Q13, Q17–Q19, Q20–Q22, Q26d, Q32) rapportent vite. **Questions abordables à ne pas manquer** : Q4–Q7 (formules données ou directes), Q10–Q11 (équation aux dérivées simples), Q16 (lecture de formule), Q17–Q19 (informatique guidée), Q26d et Q27 (conversions eV ↔ nm ↔ cm), Q32–Q33 (bilan énergétique classique).

## Partie I — Rayonnement par un dipôle oscillant

Cette partie est classique : un dipôle oscillant rayonne une onde électromagnétique dont on écrit le champ lointain, le vecteur de Poynting, puis la puissance moyenne (formule de Larmor). **Rappel de cours** : en zone de rayonnement ($r \gg \lambda$), le champ d'un dipôle est transverse, en $1/r$, avec $\vec{E}\perp\vec{B}\perp\vec{e_r}$ et $E = cB$ ; le vecteur de Poynting est $\vec{\Pi} = \frac{1}{\mu_0}\vec{E}\wedge\vec{B}$.

En coordonnées sphériques, $\vec{e_r}\wedge\vec{e_\theta} = \vec{e_\varphi}$ et $\vec{e_\theta}\wedge\vec{e_\varphi} = \vec{e_r}$.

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
> Quelles sont les symétries de la distribution de sources (charge fixe en O, courant selon $\vec{e_z}$) ? Un plan méridien passant par M est-il un plan de symétrie ?

> [!INDICATION]
> Rappel : en un point d'un plan de symétrie des courants, le champ magnétique (vecteur axial) est perpendiculaire au plan.

#### Solution
La distribution de sources est invariante par rotation autour de Oz et par réflexion par tout plan méridien contenant Oz. Le plan méridien (M, Oz) est un plan de symétrie des courants : en M, $\vec{B}$ (grandeur axiale) est perpendiculaire à ce plan, donc dirigé selon $\vec{e_\varphi}$.

$$\boxed{\vec{B}(M) = B_\varphi\,\vec{e_\varphi}}$$

### Q3
> [!INDICATION]
> Pourquoi « localement plane » quand r est très grand ? La surface d'onde r = cste ressemble localement à quoi ?

> [!INDICATION]
> Vérifier que E et B sont perpendiculaires à $\vec{e_r}$, entre eux, et que E/B = c (utiliser ε₀μ₀c² = 1).

#### Solution
Quand r est très grand, la sphère $r = \text{cste}$ est localement un plan : $\vec{E}$ et $\vec{B}$ sont perpendiculaires à la direction de propagation $\vec{e_r}$, perpendiculaires entre eux, en phase, avec :

$$\frac{E}{B} = \frac{1}{\varepsilon_0\mu_0 c} = c$$

L'onde est donc localement une **onde plane progressive** polarisée, se propageant selon $\vec{e_r}$ ($\vec{E}\wedge\vec{B}$ selon $\vec{e_r}$).

### Q4
> [!INDICATION]
> Former le produit vectoriel des champs donnés par la relation (1) et en Q3. Utiliser $\vec{e_\theta}\wedge\vec{e_\varphi}=\vec{e_r}$.

#### Solution
$$\vec{\Pi} = \frac{1}{\mu_0}\,\vec{E}\wedge\vec{B}$$

$$\boxed{\vec{\Pi} = \frac{e^2 d^2\omega^4\sin^2\theta}{16\pi^2\varepsilon_0 c^3 r^2}\cos^2\!\Big(\omega\Big(t-\frac{r}{c}\Big)\Big)\,\vec{e_r}}$$

> [!PIEGE]
> Ne pas oublier le 1/μ₀ et le fait que E ∧ B est radial (pas selon $\vec{e_\theta}$) : le flux sortant est positif, l'énergie s'éloigne du dipôle.

### Q5
> [!INDICATION]
> Intégrer $\vec\Pi\cdot\vec{e_r}\,r^2\sin\theta\,d\theta\,d\varphi$ sur la sphère. Utiliser la valeur donnée de $\int_0^\pi\sin^3\theta\,d\theta$.

#### Solution
$$\Phi = \iint \vec{\Pi}\cdot\vec{e_r}\,r^2\sin\theta\,d\theta\,d\varphi = \frac{e^2 d^2\omega^4}{16\pi^2\varepsilon_0 c^3}\cos^2\!\Big(\omega\Big(t-\frac{r}{c}\Big)\Big)\times 2\pi\times\frac{4}{3}$$

$$\boxed{\Phi = \frac{e^2 d^2\omega^4}{6\pi\varepsilon_0 c^3}\cos^2\!\Big(\omega\Big(t-\frac{r}{c}\Big)\Big)}$$

### Q6
> [!INDICATION]
> Moyenne temporelle de cos² sur une période : 1/2 (donnée en début de sujet).

#### Solution
$$\boxed{\langle P\rangle = \frac{e^2 d^2\omega^4}{12\pi\varepsilon_0 c^3}}$$

C'est l'énergie moyenne rayonnée par unité de temps par l'électron oscillant. Sur une période $T=2\pi/\omega$, l'énergie émise est $E_T=T\langle P\rangle$.

### Q7
> [!INDICATION]
> Calculer $\vec{\gamma}(t)$ à partir de $z(t)=d\cos(\omega t)$. Quelle moyenne comparer à la puissance de Q6 ?

> [!INDICATION]
> Dimension : $[K_e]$ = [puissance]/[accélération²]. Quelle unité SI en résulte ?

#### Solution
a) $\vec{\gamma} = -d\omega^2\cos(\omega t)\,\vec{e_z}$, donc $\vec{\gamma}\cdot\vec{\gamma} = d^2\omega^4\cos^2(\omega t)$. On en déduit $\langle\vec{\gamma}\cdot\vec{\gamma}\rangle = d^2\omega^4/2$. La comparaison avec Q6 donne

$$\boxed{P_L = K_e\,\langle\vec{\gamma}\cdot\vec{\gamma}\rangle}$$

b) Identification : $K_e\frac{d^2\omega^4}{2} = \frac{e^2d^2\omega^4}{12\pi\varepsilon_0c^3}$ :

$$\boxed{K_e = \frac{e^2}{6\pi\varepsilon_0 c^3} \approx 5{,}7\times10^{-54}\ \text{SI}}$$

Dimension $[K_e] = (ML^2T^{-3})/(L^2T^{-4}) = MT$ ; **unité SI : kg·s** (le sujet retient $K_e = 5{,}75\times10^{-54}$ SI).

> [!METHODE]
> La puissance moyenne de Larmor fait intervenir la moyenne du carré de l'accélération. L'accélération moyenne, elle, est nulle sur une période.

#### Compléments de cours — Partie I (dipôle rayonnant)

**Structure du champ lointain d'un dipôle oscillant.** Le champ électrique lointain d'un dipôle $\vec{p}(t) = -e\,\vec{OP}(t)$ est transverse ($\vec{E}\perp\vec{e_r}$), en $1/r$, et s'annule dans l'axe du dipôle (facteur $\sin\theta$) ; le champ magnétique associé est $\vec{B} = \frac{1}{c}\vec{e_r}\wedge\vec{E}$.

**Bilan de puissance.** Le flux du vecteur de Poynting à travers une grande sphère donne la puissance rayonnée ; pour un mouvement harmonique, la moyenne $P_L = K_e\langle\gamma^2\rangle$ avec $K_e = \frac{e^2}{6\pi\varepsilon_0c^3}$ (unité kg·s) — formule de Larmor. À amplitude $d$ fixée, la puissance rayonnée varie en $\omega^4$ : un dipôle rayonne d'autant plus que la fréquence est élevée.

## Partie II — Mise en évidence d'une résonance de puissance

Cette partie introduit la **force de réaction de rayonnement** $\vec{f}_{ray} = K_e\frac{d\vec{\gamma}}{dt}$ (le champ rayonné réagit sur la charge qui l'a émis), étudie l'oscillateur libre amorti par rayonnement, le modèle de Thomson de l'atome, puis le régime forcé et la résonance de puissance. **Rappel de cours** : équation d'un oscillateur harmonique amorti ; en notation complexe $z = \mathrm{Re}(\underline{z}e^{i\omega t})$, dériver revient à multiplier par $i\omega$ ; moyenne de $\cos^2$ = 1/2 ; dans l’approximation de Q16, la résonance de puissance est en $\omega_0$ et la largeur à mi-hauteur vaut $\Delta\omega = \omega_0/Q$.

### Q8
> [!INDICATION]
> Quelle grandeur cinématique doit-on multiplier scalairement par la force pour obtenir une puissance ?

> [!INDICATION]
> Dériver $z(t)$ une fois pour la vitesse et trois fois pour la force de réaction. Comparer les phases avant de moyenner le produit.

#### Solution
a) La puissance instantanée vaut $P_{ray}=\vec f_{ray}\cdot\vec v=K_e\,\frac{d\vec\gamma}{dt}\cdot\vec v$.

b) Pour $z=d\cos(\omega t)$, les dérivées utiles sont

$$\begin{aligned}
\vec v &= -d\omega\sin(\omega t)\,\vec{e_z},\\
\frac{d\vec\gamma}{dt} &= d\omega^3\sin(\omega t)\,\vec{e_z}.
\end{aligned}$$

$$P_{ray}(t) = -K_e d^2\omega^4\sin^2(\omega t)$$

Comme $\langle\sin^2(\omega t)\rangle=1/2$, la comparaison avec Q7 donne

$$\boxed{\langle P_{ray}\rangle = -\frac{K_e d^2\omega^4}{2} = -P_L}$$

> [!PIEGE]
> La force est de moyenne nulle, mais elle est opposée à la vitesse à chaque instant où celle-ci est non nulle. Sa puissance moyenne est donc négative. En régime forcé, le champ extérieur compense cette perte.

### Q9
> [!INDICATION]
> Appliquer le principe fondamental de la dynamique selon $Oz$. Exprimer les deux forces de l'énoncé à l'aide de $z$ et de ses dérivées temporelles.

#### Solution
$$m_e\ddot{z} = -m_e\omega_0^2 z + K_e\dddot{z}$$

$$\boxed{m_e\ddot{z} - K_e\dddot{z} + m_e\omega_0^2 z = 0}$$

### Q10
> [!INDICATION]
> Poser $z=e^{i\Omega t}$. Chaque dérivée temporelle multiplie l'exponentielle par $i\Omega$. Faire apparaître $\tau=K_e/m_e$.

> [!INDICATION]
> Pour τω₀ ≪ 1, chercher Ω = ±ω₀ + i/(2τ₀) : à quelle condition sur τ₀ l'équation est-elle satisfaite ?

#### Solution
En substituant l'exponentielle dans l'équation de Q9, on obtient $-m_e\Omega^2 = -m_e\omega_0^2 - iK_e\Omega^3$.

En posant $\tau=K_e/m_e$, il vient

$$\boxed{\Omega^2 - \omega_0^2 = i\tau\Omega^3}$$

Pour les deux racines oscillantes, on pose $\Omega\simeq\pm\omega_0+i/(2\tau_0)$ avec $\tau_0\omega_0\gg 1$. Au premier ordre en $\tau\omega_0\ll 1$, on obtient

$$\begin{aligned}
\pm i\omega_0/\tau_0 &\simeq \pm i\tau\omega_0^3,\\
1/\tau_0 &\simeq \tau\omega_0^2.
\end{aligned}$$

Le signe positif de la partie imaginaire assure la décroissance de $e^{i\Omega t}$ en amplitude.

### Q11
> [!INDICATION]
> Dans $e^{i\Omega t}$, isoler le facteur réel qui fixe l'enveloppe. Comment évolue alors l'énergie, proportionnelle au carré de l'amplitude dans cette approximation ?

#### Solution
$$\boxed{\frac{1}{\tau_0} = \tau\omega_0^2 = \frac{K_e\omega_0^2}{m_e}}$$

$\tau_0$ est le **temps d'amortissement (durée de vie) de l'oscillation libre par rayonnement** : amplitude en $e^{-t/(2\tau_0)}$, énergie en $e^{-t/\tau_0}$, avec $\tau_0\omega_0 \gg 1$.

### Q12
> [!INDICATION]
> Énoncer le théorème de Gauss. Pour r < a₀, quelle est la charge intérieure à une sphère de rayon r (distribution uniforme) ?

> [!INDICATION]
> Par symétrie sphérique, $4\pi r^2 E(r)=Q_{int}/\varepsilon_0$. Exprimer le résultat avec OP.

#### Solution
**Théorème de Gauss** : $\oiint_{\mathcal{S}}\vec{E}\cdot d\vec{S} = \dfrac{Q_{int}}{\varepsilon_0}$. Pour $r = OP < a_0$ : $Q_{int} = e(r/a_0)^3$. Par symétrie sphérique, le champ est radial et sa norme est constante sur la sphère. Le flux sortant vaut donc $4\pi r^2 E(r)$, ce qui donne

$$\boxed{\vec{E}(P) = \frac{e}{4\pi\varepsilon_0 a_0^3}\,\vec{OP}}$$

(champ radial, linéaire en r).

### Q13
> [!INDICATION]
> La force sur l'électron (charge −e) est −eE ; l'identifier à $-m_e\omega_0^2\vec{OP}$.

> [!INDICATION]
> Application numérique : e²/(4πε₀) = αħc ≈ 2,30×10⁻²⁸ J·m. Convertir ω₀ en longueur d'onde λ = 2πc/ω₀, puis situer le domaine spectral.

#### Solution
a) $\vec{F} = -e\vec{E} = -\frac{e^2}{4\pi\varepsilon_0 a_0^3}\vec{OP}$ :

$$\boxed{\omega_0^2 = \frac{e^2}{4\pi\varepsilon_0 m_e a_0^3}}$$

b) $\omega_0 \approx 4{,}1\times10^{16}$ rad/s.

$$\lambda = \frac{2\pi c}{\omega_0} \approx 46\ \text{nm}$$

Pour retrouver ce résultat avec les données de Bohr, on écrit l'équation radiale du mouvement sur l'orbite $1s$ sous la forme $m_e(\alpha c)^2/a_0=e^2/(4\pi\varepsilon_0 a_0^2)$. Comme $e^2/(4\pi\varepsilon_0)=\alpha\hbar c$, on retrouve $a_0=\hbar/(m_ec\alpha)$ et donc $\omega_0=2R_Y/\hbar$.

**Commentaire** : la résonance du modèle de Thomson tombe dans l'**ultraviolet** ; le modèle classique ne reproduit pas les raies visibles de Balmer (il manque la quantification).

> [!PIEGE]
> 46 nm n'est pas dans le visible : ne pas conclure que le modèle « marche » ; c'est un échec du modèle classique.

### Q14
> [!INDICATION]
> Ajouter au PFD de Q9 la force $-eE_0\cos(\omega t)\,\vec{e_z}$. En complexe, remplacer d/dt par iω.

> [!INDICATION]
> Isoler l'amplitude complexe du déplacement. Quel facteur traduit deux dérivations temporelles ?

#### Solution
a) $m_e\ddot{z} = -m_e\omega_0^2 z + K_e\dddot{z} - eE_0\cos(\omega t)$.

b) On cherche $z(t)=\mathrm{Re}(\underline z\,e^{i\omega t})$. L'équation sur les amplitudes complexes s'écrit

$$-m_e\omega^2\underline{z} = -m_e\omega_0^2\underline{z} - iK_e\omega^3\underline{z} - eE_0$$

$$\underline{z} = -\frac{eE_0/m_e}{(\omega_0^2-\omega^2) + i\tau\omega^3}$$

$$\underline{\gamma} = -\omega^2\underline{z} = \frac{eE_0\omega^2/m_e}{(\omega_0^2-\omega^2) + i\tau\omega^3}$$

$$\vec{\gamma}(t) = \mathrm{Re}\big(\underline{\gamma}\,e^{i\omega t}\big)\,\vec{e_z}$$

### Q15
> [!INDICATION]
> Exprimer la moyenne du carré de l'accélération à l'aide du module de son amplitude complexe. Quelle est la moyenne de $\cos^2(\omega t)$ ?

> [!INDICATION]
> Évaluer le dénominateur à la pulsation propre, puis aux basses et hautes pulsations. Dans ce dernier cas, examiner séparément les rôles de $\omega/\omega_0$ et de $\tau\omega$.

#### Solution
a) Comme $\langle\gamma^2\rangle=|\underline{\gamma}|^2/2$, la formule de Larmor donne $P=P_L=\frac{K_e}{2}|\underline{\gamma}|^2$, soit

$$\boxed{P(\omega) = \frac{K_e}{2}\left(\frac{eE_0}{m_e}\right)^{2}\frac{\omega^4}{(\omega_0^2-\omega^2)^2 + \tau^2\omega^6}}$$

b) $P_0 = P(\omega_0)$ :

$$\boxed{P_0 = \frac{K_e e^2 E_0^2}{2m_e^2\tau^2\omega_0^2}}$$

Pour $\omega\ll\omega_0$, le dénominateur est voisin de $\omega_0^4$. On retrouve la croissance en $\omega^4$ de type Rayleigh,

$$P(\omega)\simeq\frac{K_e}{2}\left(\frac{eE_0}{m_e}\right)^2\frac{\omega^4}{\omega_0^4}.$$

Pour $\omega\gg\omega_0$, on remplace $(\omega_0^2-\omega^2)^2$ par $\omega^4$ au dénominateur. Il reste

$$P(\omega)\simeq \frac{K_e}{2}\left(\frac{eE_0}{m_e}\right)^2\frac{1}{1+\tau^2\omega^2}.$$

La puissance présente un plateau si $\omega_0\ll\omega\ll1/\tau$, puis décroît en $1/\omega^2$ pour $\omega\gg1/\tau$. Ainsi $P(0)=0$ et $\lim_{\omega\to\infty}P(\omega)=0$.

La résonance aiguë se situe au voisinage de $\omega_0$ pour $\tau\omega_0\ll 1$.

### Q16
> [!INDICATION]
> Le maximum de g(ω) = [1 + ((ω₀²−ω²)/(τω₀³))²]⁻¹ est atteint quand le carré s'annule. La mi-hauteur g = 1/2 est atteinte quand le carré vaut 1.

> [!INDICATION]
> Au voisinage de ω₀, ω₀²−ω² ≈ 2ω₀(ω₀−ω). En déduire Δω = ω₂−ω₁ et Q = ω₀/Δω. Application numérique avec $\tau = K_e/m_e$ et ω₀ optique ≈ 4×10¹⁵ rad/s.

#### Solution
a) Dans l'approximation proposée, $g$ est maximale pour $\omega_{res} = \omega_0$. À mi-hauteur, $|\omega_0^2-\omega^2| = \tau\omega_0^3$. En factorisant le membre de gauche et en remplaçant $\omega_0+\omega$ par $2\omega_0$, on obtient $|\omega_0-\omega| \simeq \tau\omega_0^2/2$. Les deux demi-largeurs s'ajoutent.

$$\boxed{\begin{aligned}
\Delta\omega &= \omega_2-\omega_1 \simeq \tau\omega_0^2,\\
Q &= \frac{\omega_0}{\Delta\omega} \simeq \frac{1}{\tau\omega_0}.
\end{aligned}}$$

b) $\tau = K_e/m_e \simeq 6{,}3\times10^{-24}$ s, $\omega_0 \simeq 4{,}0\times10^{15}$ rad/s (optique) :

$$\Delta\omega = \tau\omega_0^2 \approx 1{,}0\times10^{8}\ \text{rad/s} \quad (\Delta f \approx 16\ \text{MHz})$$

$$\boxed{Q \approx 4{,}0\times10^{7}}$$

> [!METHODE]
> Facteur de qualité d'une résonance : Q = ω₀/Δω = 1/(τω₀) ici. Une résonance est « aiguë » quand τω₀ ≪ 1.

#### Compléments de cours — Partie II (réaction de rayonnement, résonance)

**Force de réaction de rayonnement.** Une charge accélérée rayonne. La force de réaction donnée par l'énoncé est $\vec{f}_{ray} = K_e\frac{d\vec{\gamma}}{dt}$ avec $K_e = \frac{e^2}{6\pi\varepsilon_0c^3}$. La dérivation d'un produit scalaire donne

$$P_{ray}=K_e\frac{d}{dt}(\vec{\gamma}\cdot\vec v)-K_e\,\vec{\gamma}\cdot\vec{\gamma}.$$

Pour un mouvement périodique, la moyenne de la dérivée est nulle. Il reste $\langle P_{ray}\rangle=-K_e\langle\gamma^2\rangle=-P_L$.

**Oscillateur amorti par rayonnement.** $m_e\ddot{z} - K_e\dddot{z} + m_e\omega_0^2 z = 0$ ; en complexe, $\Omega^2 - \omega_0^2 = i\tau\Omega^3$ avec $\tau = K_e/m_e$ (quelques 10⁻²⁴ s).

Pour $\tau\omega_0 \ll 1$ : $\Omega \simeq \pm\omega_0 + \frac{i}{2\tau_0}$, $\frac{1}{\tau_0} = \tau\omega_0^2$ — amplitude amortie en $e^{-t/(2\tau_0)}$.

**Modèle de Thomson.** Proton = boule uniforme de rayon $a_0$ ; pour $r < a_0$, Gauss donne $\vec{E} = \frac{e}{4\pi\varepsilon_0a_0^3}\vec{r}$, d'où $\omega_0^2 = \frac{e^2}{4\pi\varepsilon_0 m_e a_0^3} = \left(\frac{2R_Y}{\hbar}\right)^2$ : résonance à $\lambda \approx 46$ nm (UV) — le modèle classique échoue sur le spectre visible.

**Régime forcé et résonance de puissance.** $\underline{\gamma} = \frac{eE_0\omega^2/m_e}{(\omega_0^2-\omega^2)+i\tau\omega^3}$ ; $P = \frac{K_e}{2}|\underline{\gamma}|^2$ présente un maximum aigu près de $\omega_0$ (P(0) = P(∞) = 0), de largeur $\Delta\omega \simeq \tau\omega_0^2$ et de facteur de qualité $Q = 1/(\tau\omega_0) \approx 4\times10^7$ dans l'optique.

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
> Le dernier indice de `range(n)` est $n-1$. Avec `k/n`, le dernier point serait $b-(b-a)/n$, strictement inférieur à $b$. Le dénominateur $n-1$ permet d'atteindre les deux bornes.

### Q18
> [!INDICATION]
> Quelle valeur faut-il retrancher à la fonction tracée en Q17 pour que ses passages à mi-hauteur deviennent des zéros ?

> [!INDICATION]
> Les lignes `if f(a)*f(b)>0: return None` servent à quoi (théorème des valeurs intermédiaires) ? La boucle s'arrête quand |v−u| ≤ 2ε : quelle précision sur le résultat ?

#### Solution
a) $h(\omega) = \frac{1}{1+\left(\frac{\omega_0^2-\omega^2}{\tau\omega_0^3}\right)^2} - \frac{1}{2}$.

b) Si $f(a)f(b)>0$, les deux valeurs aux bornes sont de même signe strict. Le théorème des valeurs intermédiaires ne garantit alors aucune racine dans $[a,b]$. La fonction renvoie `None`, même si des racines peuvent exister à l'intérieur. Ainsi, $x^2-1$ est positive aux deux bornes de $[-2,2]$ et possède deux zéros dans cet intervalle.

c) Arrêt quand $|v-u| \le 2\varepsilon$ avec $\varepsilon = 10^6$, résultat $(u+v)/2$ à une distance d'au plus $\varepsilon$ de la racine encadrée :

$$\boxed{\text{précision } 10^{6}\ \text{rad/s} \ (\text{relative } \approx 2{,}5\times10^{-10})}$$

Ici, chaque intervalle initial a pour largeur $10^8\ \mathrm{rad/s}$. Après six divisions, l'erreur sur chaque milieu est au plus $10^8/2^7=781\,250\ \mathrm{rad/s}$.

d) Les valeurs renvoyées donnent $\Delta\omega = \texttt{max}-\texttt{min} = 101\,562\,500\ \mathrm{rad/s}$.

$$\boxed{\Delta\omega \approx 1{,}016\times10^{8}\ \text{rad/s}, \qquad Q = \frac{\omega_0}{\Delta\omega} \approx 3{,}9\times10^{7}}$$

### Q19
> [!INDICATION]
> Dans `methode_newton(f, d, x, ...)`, à quoi sert le paramètre d ? Quelle formule de récurrence cela exige-t-il ?

> [!INDICATION]
> Pour `expressionA`, poser $u=(\omega_0^2-x^2)/(\tau\omega_0^3)$ et dériver la fonction `g` du programme. Pour `expressionB`, quelle instruction met à jour `x` dans la boucle ?

#### Solution
a) `d` est la **dérivée f'** de f, pour l'itération $x_1 = x - f(x)/f'(x)$.

b) Le code de Q19 nomme `g` la fonction $h$ de Q18. En posant $u=(\omega_0^2-x^2)/(\tau\omega_0^3)$, on dérive $g(x)=(1+u^2)^{-1}-1/2$. Le terme constant disparaît.

$$\begin{aligned}
u'(x)&=-\frac{2x}{\tau\omega_0^3},\\
g'(x)&=-\frac{2uu'}{(1+u^2)^2}.
\end{aligned}$$

Dans le programme de Q19, `tau` est locale à `g`. On redéfinit donc les constantes dans `inconnue` avant le retour de la dérivée.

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
> La dichotomie contrôle la distance à la racine grâce à un encadrement. Le test de Newton porte sur la différence entre deux itérées successives. À lui seul, il ne garantit pas la même borne d'erreur.

#### Compléments de cours — Partie III (résolution numérique)

**Dichotomie.** Pour $f$ continue, on conserve un intervalle dont les valeurs aux bornes sont de signes opposés ou dont une borne est un zéro. Après $k$ divisions, le milieu est à une distance d'au plus $(b-a)/2^{k+1}$ d'un zéro. La boucle s'arrête au premier entier $k\ge 0$ tel que $(b-a)/2^k\le 2\varepsilon$.

**Méthode de Newton.** L'abscisse $x_{n+1}=x_n-f(x_n)/f'(x_n)$ est celle de l'intersection de la tangente en $x_n$ avec l'axe des abscisses. Cette construction suppose $f'(x_n)\ne 0$. La convergence dépend du point de départ.

**Application.** En partant de $\omega_0\pm10^8\ \mathrm{rad/s}$, Newton donne des écarts à $\omega_0$ d'environ $\pm5{,}04\times10^7\ \mathrm{rad/s}$, contre $\pm5{,}078125\times10^7\ \mathrm{rad/s}$ pour la dichotomie. La différence sur chaque coupure reste inférieure à la tolérance de Q18.

Avec Newton, $\Delta\omega\approx1{,}008\times10^8\ \mathrm{rad/s}$ et $Q\approx3{,}97\times10^7$, en accord avec Q16.

## Partie IV — Déplacement de Lamb des niveaux d'énergie de l'électron dans l'atome d'hydrogène

Cette partie justifie le décalage de Lamb par les **fluctuations quantiques du vide** (calcul semi-classique en ordres de grandeur), puis décrit les niveaux fins de l'hydrogène (Dirac, Lamb, structure fine, Zeeman), l'expérience de 1947, et termine par un bilan énergétique dans le modèle de Bohr. L'énoncé attribue à chaque mode du vide l'énergie de l'état fondamental d'un oscillateur harmonique quantique, $\hbar\omega/2$.

Densité d'énergie électromagnétique $\frac{\varepsilon_0}{2}E^2 + \frac{1}{2\mu_0}B^2$ ; en ordre de grandeur $\frac{d}{dt} \sim \omega$ en régime forcé de pulsation $\omega$ ; modèle de Bohr : $r_n = n^2a_0$, $\varepsilon_n = -R_Y/n^2$, $v_n = \alpha c/n$.

### Q20
> [!INDICATION]
> Écrire la phase d'une onde qui avance selon $+x$, puis utiliser la relation de structure d'une onde plane dans le vide pour déterminer le champ magnétique.

> [!INDICATION]
> Partir des densités instantanées et moyenner le carré du cosinus. Utiliser ensuite $\varepsilon_0\mu_0c^2=1$.

#### Solution
En prenant $k=\omega/c$ et une phase initiale nulle, on a

$$\vec{E} = E_0\cos(\omega t - kx)\,\vec{e_z}$$

Comme $\vec B=\vec{e_x}\wedge\vec E/c$, le champ magnétique vaut

$$\boxed{\begin{aligned}
\vec{B} &= -\frac{E_0}{c}\cos(\omega t - kx)\,\vec{e_y},\\
B_0 &= \frac{E_0}{c}.
\end{aligned}}$$

La moyenne du carré du cosinus vaut $1/2$. Les deux contributions sont donc égales,

$$\begin{aligned}
\langle u_E\rangle &= \frac{\varepsilon_0}{2}\langle E^2\rangle = \frac{\varepsilon_0 E_0^2}{4},\\
\langle u_B\rangle &= \frac{E_0^2}{4\mu_0 c^2} = \frac{\varepsilon_0 E_0^2}{4}.
\end{aligned}$$

$$\boxed{\langle u_{em}\rangle = \frac{\varepsilon_0 E_0^2}{2}}$$

> [!PIEGE]
> Le signe de B : c'est E ∧ B (et non B ∧ E) qui donne la direction de propagation +x ; d'où le $-\vec{e_y}$.

### Q21
> [!INDICATION]
> Multiplier la densité moyenne de Q20 par le volume de la boîte. À quelle énergie faut-il identifier le résultat pour un seul mode ?

#### Solution
$$\frac{\varepsilon_0}{2}\delta E^2 V = \frac{\hbar\omega}{2}$$

$$\boxed{\delta E = \sqrt{\frac{\hbar\omega}{\varepsilon_0 V}}}$$

> [!METHODE]
> Ordre de grandeur fondamental : l'amplitude du champ fluctuant du vide dans un volume V vaut δE ~ √(ħω/(ε₀V)) — point de départ du calcul du Lamb shift.

### Q22
> [!INDICATION]
> Tenir compte du signe de la charge dans l'équation du mouvement, puis passer aux amplitudes. Pour la moyenne de l'énergie, distinguer amplitude et valeur efficace de la vitesse.

#### Solution
La charge de l'électron vaut $-e$. Sous l'action du seul champ électrique, le principe fondamental de la dynamique donne

$$m_e\frac{d\vec v}{dt}=-e\vec E.$$

La dérivée d'une sinusoïde d'amplitude $\delta v$ a pour amplitude $\omega\,\delta v$. Ainsi $m_e\omega\,\delta v=e\,\delta E$, d'où

$$\boxed{\delta v = \frac{e\,\delta E}{m_e\omega}}$$

Pour une vitesse fluctuante $v(t)=\delta v\cos(\omega t+\varphi)$, la moyenne temporelle exacte de l'énergie cinétique associée est

$$\begin{aligned}
\left\langle\frac12 m_e v^2\right\rangle
&=\frac{m_e(\delta v)^2}{4}\\
&=\frac{e^2\hbar}{4m_e\varepsilon_0 V\omega}.
\end{aligned}$$

Pour l'estimation en ordre de grandeur des Q22 à Q25, on prend comme énergie caractéristique celle calculée avec l'amplitude. C'est la convention qui conduit au coefficient annoncé en Q25a.

$$\delta E_c = \frac{1}{2}m_e\delta v^2 = \frac{e^2\delta E^2}{2m_e\omega^2}$$

$$\boxed{\delta E_c = \frac{e^2\hbar}{2m_e\varepsilon_0 V\omega}}$$

### Q23
> [!INDICATION]
> Reprendre la définition de la puissance en Q8. À quelle grandeur est proportionnelle la dérivée seconde de la vitesse en régime sinusoïdal ? Relier ensuite l'énergie perdue à la durée cherchée.

#### Solution
Pour la composante harmonique, $d\vec\gamma/dt=d^2\vec v/dt^2=-\omega^2\vec v$. La puissance de la force de réaction est donc $P_{ray}=-K_e\omega^2 v^2$ (Q8). Avec $K_e=m_e/(\tau_0\omega^2)$, on obtient

$$\begin{aligned}
\langle P_{ray}\rangle
&=-\frac{K_e\omega^2(\delta v)^2}{2}\\
&=-\frac{m_e(\delta v)^2}{2\tau_0}.
\end{aligned}$$

En moyenne, l'énergie perdue pendant une durée $\Delta t$ est $|\langle P_{ray}\rangle|\Delta t$. En l'identifiant à l'énergie caractéristique de Q22, on trouve

$$\boxed{\Delta t=\frac{\delta E_c}{|\langle P_{ray}\rangle|}\simeq\tau_0}$$

Avec la moyenne temporelle exacte de l'énergie cinétique, on obtiendrait $\tau_0/2$. Dans les deux cas, la durée est de l'ordre de $\tau_0$.

### Q24
> [!INDICATION]
> Intégrer l'énergie caractéristique de Q22 sur $[\omega_-,\omega_+]$, puis diviser par la largeur de l'intervalle. Quelle est la primitive de $1/\omega$ ?

#### Solution
La moyenne demandée porte sur les pulsations. Avec l'estimation de Q22 et $\omega_+>\omega_->0$, la primitive de $1/\omega$ donne

$$\begin{aligned}
\delta E_{c,tot}
&= \frac{e^2\hbar}{2m_e\varepsilon_0 V(\omega_+-\omega_-)}\int_{\omega_-}^{\omega_+}\frac{d\omega}{\omega}\\
&= \frac{e^2\hbar}{2m_e\varepsilon_0 V(\omega_+-\omega_-)}\ln\frac{\omega_+}{\omega_-}.
\end{aligned}$$

### Q25
> [!INDICATION]
> Écrire les deux énergies de coupure en fonction de $m_ec^2$ et de $\alpha$. Évaluer leur rapport avant de simplifier la largeur de la bande.

> [!INDICATION]
> Application numérique avec V = (4a₀)³ et $\omega_+=m_ec^2/\hbar$ ; exprimer le résultat sous la forme h × C : dans quelle unité s'exprime C ?

#### Solution
a) Les données donnent $\hbar\omega_-=20R_Y=10m_ec^2\alpha^2$ et $\hbar\omega_+=m_ec^2$. On en déduit $\omega_+/\omega_-=1/(10\alpha^2)\approx1{,}9\times10^3$. On peut ainsi remplacer $\omega_+-\omega_-$ par $\omega_+$ dans le dénominateur de Q24.

$$\boxed{\delta E_{c,tot} \simeq \frac{e^2\hbar}{2m_e\varepsilon_0 V\omega_+}\ln\frac{1}{10\alpha^2}}$$

b) $V = 64a_0^3 \approx 9{,}47\times10^{-30}$ m³, $\omega_+ \approx 7{,}8\times10^{20}$ rad/s, $\ln\frac{1}{10\alpha^2} \approx 7{,}54$ :

$$\delta E_{c,tot}=hC\approx 1{,}7\times10^{-22}\ \text{J}\approx 1{,}1\ \text{meV}$$

$$\boxed{C=\frac{\delta E_{c,tot}}{h}\approx 2{,}57\times10^{11}\ \text{Hz}=257\ \text{GHz}}$$

La constante s'exprime comme une **fréquence**, en hertz.

c) La valeur expérimentale de 1 058 MHz correspond à 1,058 GHz. Le rapport $257/1{,}058\approx243$ montre que le modèle surestime la fréquence d'un facteur d'environ 240.

Pour améliorer le modèle, il faut tenir compte de la densité des modes électromagnétiques au lieu de pondérer uniformément les fréquences, puis utiliser la fonction d'onde de l'électron. Dans l'expression fournie après Q25, le déplacement dépend de la densité de probabilité $|\psi(0)|^2$ au noyau.

> [!PIEGE]
> Ne pas confondre fréquence (Hz) et énergie : δE = hν, la « constante » C de la forme δE = h×C n'a de sens que comme une fréquence.

### Q26
> [!INDICATION]
> La formule fournie fait intervenir $|\psi(0)|^2$. Que dit la figure 2 sur la densité de probabilité à l'origine ?

> [!INDICATION]
> Convertir 1 058 MHz en eV (1 eV ≈ h × 2,42×10¹⁴ Hz) et comparer à 10,2 eV (2p→1s). Pour (c) : $v_{2s}=\alpha c/2$. Pour (d) : $\lambda=hc/(10{,}2\ \mathrm{eV})$ (hc ≈ 1 240 eV·nm).

#### Solution
a) D'après la figure 2, seules les orbitales **ns** ont $|\psi(0)|^2 \neq 0$. Le déplacement est proportionnel à cette densité de probabilité.

$$\boxed{\text{Dans ce modèle, seuls les niveaux } ns \text{ sont déplacés.}}$$

b) $\delta E_{tot}=h\times1058\ \text{MHz}\approx7{,}0\times10^{-25}$ J, soit environ $4{,}4\times10^{-6}$ eV. La transition 2p→1s a pour énergie $E_2-E_1=R_Y(1-1/4)=10{,}2$ eV. Le rapport $\delta E_{tot}/(E_2-E_1)$ vaut donc $4{,}3\times10^{-7}$.

c) $v_{2s}/c = \alpha/2 \approx 3{,}6\times10^{-3} \ll 1$ : l'électron 2s est **non relativiste**.

La précision recherchée impose néanmoins d'inclure les corrections relativistes qui contribuent à la structure fine. L'écart $\Delta=4{,}5\times10^{-5}$ eV entre les deux niveaux 2p (Q27) vaut environ dix fois le décalage de Lamb. Dans le modèle de Dirac, $2s_{1/2}$ et $2p_{1/2}$ restent dégénérés. C'est le décalage de Lamb qui les sépare.

d) Avec les constantes arrondies du sujet, $hc\approx1\,241\ \mathrm{eV\cdot nm}$. Le photon émis a pour longueur d'onde $\lambda=hc/(10{,}2\ \mathrm{eV})$, soit

$$\boxed{\lambda \approx 122\ \text{nm}\quad\text{(ultraviolet)}}$$

### Q27
> [!INDICATION]
> λ = hc/Δ avec Δ = 4,5×10⁻⁵ eV (hc ≈ 1 240 eV·nm, convertir en mètres). Domaine spectral d'une onde de quelques cm ?

> [!INDICATION]
> Pour chaque sous-niveau 2p, envisager le retour vers le même niveau fondamental. Comment les énergies des photons émis se comparent-elles ?

#### Solution
$$\begin{aligned}
\lambda &= \frac{hc}{\Delta}\\
&\approx \frac{1\,240\ \mathrm{eV\cdot nm}}{4{,}5\times10^{-5}\ \mathrm{eV}}\\
&\approx 2{,}76\times10^{-2}\ \text{m}.
\end{aligned}$$

$$\boxed{\lambda \approx 2{,}8\ \text{cm} \quad\text{domaine : micro-ondes} \quad (\Delta\nu \approx 10{,}9\ \text{GHz})}$$

**Conséquence** : la raie Lyman-α est un **doublet de structure fine** (2p₁/₂→1s₁/₂ et 2p₃/₂→1s₁/₂), séparé d'environ 10,9 GHz — invisible à basse résolution.

### Q28
> [!INDICATION]
> Figure 3 = modèle de Bohr : quelles orbitales pour n = 2 ? La transition indiquée 10,2 eV va vers 1s : $\lambda=hc/(10{,}2\ \mathrm{eV})$, domaine ?

#### Solution
La figure 3 se complète avec les deux orbitales **2s et 2p** dégénérées pour $n=2$. La longueur d'onde est celle de Q26d.

```text
──────────────  2s, 2p
      │
      │  10,2 eV     λ ≈ 122 nm     ultraviolet
      ↓
──────────────  1s
```

### Q29
> [!INDICATION]
> Repérer le niveau commun aux deux flèches de la figure 4. Comparer les énergies obtenues en Q26b et Q27 pour identifier le niveau intermédiaire.

#### Solution
La figure 4 place $2s_{1/2}$ au-dessus de $2p_{1/2}$ de l'énergie de Lamb, plus petite que l'écart de structure fine $\Delta$.

```text
──────────────  2p₃/₂
  │
  │ (a)
  │    ───────  2s₁/₂
  ↓      ↓ (b)
──────────────  2p₁/₂
```

- **Grande flèche (a)**. De $2p_{3/2}$ à $2p_{1/2}$, $\Delta=4{,}5\times10^{-5}$ eV donne $\lambda\approx2{,}8$ cm (Q27), dans les **micro-ondes**.
- **Petite flèche (b)**. De $2s_{1/2}$ à $2p_{1/2}$, l'énergie est $\delta E_{tot}=h\times1\,058\ \mathrm{MHz}\approx4{,}4\times10^{-6}\ \mathrm{eV}$. La longueur d'onde $\lambda=c/\nu\approx28$ cm relève aussi des **micro-ondes**.

### Q30
> [!INDICATION]
> Suivre les traits fins depuis chaque niveau sans champ pour retrouver les extrémités des deux flèches en gros pointillés. Pour un doublet symétrique, que vaut le déplacement de chaque trait par rapport au centre ?

#### Solution
Posons $b=\mu_B B_{ext}$ et $\delta=\delta E_{\mathrm{totale}}$. Prenons pour origine l'énergie de $2p_{1/2}$ sans champ. Les sous-niveaux se répartissent symétriquement autour de leur niveau d'origine. D'après les séparations données page 11, leurs énergies sont

- pour $2s_{1/2}$, $\delta\pm b$,
- pour $2p_{1/2}$, $\pm b/6$ puisque la séparation annoncée est $b/3$,
- pour $2p_{3/2}$, $\Delta\pm2b$ et $\Delta\pm2b/3$, avec un pas de $4b/3$.

Les deux flèches de la figure 5 ont en commun le sous-niveau supérieur de $2s_{1/2}$, d'énergie $\delta+b$. En respectant l'ordre des niveaux de la figure, on obtient les écarts suivants.

La **flèche haute** rejoint le troisième trait de $2p_{3/2}$ en partant du haut, d'énergie $\Delta-2b/3$.

$$\boxed{\begin{aligned}
E_{\mathrm{haut}} &= (\Delta-2b/3)-(\delta+b)\\
&=\Delta-\delta E_{\mathrm{totale}}-\frac53\mu_B B_{ext}.
\end{aligned}}$$

La **flèche basse** rejoint le sous-niveau inférieur de $2p_{1/2}$, d'énergie $-b/6$.

$$\boxed{\begin{aligned}
E_{\mathrm{bas}} &= (\delta+b)-(-b/6)\\
&=\delta E_{\mathrm{totale}}+\frac76\mu_B B_{ext}.
\end{aligned}}$$

Si $b/3$ désignait le déplacement de chaque sous-niveau de $2p_{1/2}$ par rapport au centre du doublet, la séparation serait $2b/3$ et la flèche basse vaudrait $\delta+4b/3$. Le calcul encadré suit la séparation imprimée dans le sujet.

### Q31
> [!INDICATION]
> Dans le document, suivre les atomes depuis la zone d'interaction jusqu'à la cible. Comparer le trajet d'un atome qui subit une transition et celui d'un atome qui reste métastable.

#### Solution
- **Champ magnétique**. Il lève la dégénérescence des sous-niveaux par effet Zeeman et permet de régler leurs écarts. À la résonance, $|E_f(B_{ext})-E_i(B_{ext})|=h\nu$. Les déplacements dus au champ étant connus, on peut en déduire l'écart à champ nul entre $2s_{1/2}$ et $2p_{1/2}$, donc le décalage de Lamb.
- **Champ micro-ondes** : il induit les transitions résonantes 2s₁/₂ → 2p₁/₂, 2p₃/₂ (écart ~GHz). 2s est métastable, 2p a une durée de vie ~10⁻⁹ s.
- **Paramètres variables** : la fréquence micro-ondes ou le champ magnétique $B_{ext}$.
- **Courant détecté** : seuls les atomes encore en 2s₁/₂ éjectent des électrons de la cible de tungstène (recueillis = courant). À la résonance, les atomes 2s passent en 2p et se désexcitent avant la cible : le courant **baisse** (variation ~10⁻¹⁴ A). Le courant mesure la population de 2s métastables.

### Q32
> [!INDICATION]
> Mouvement circulaire uniforme : la force électrostatique est centripète, $m_ev^2/\rho=e^2/(4\pi\varepsilon_0\rho^2)$. En déduire v², l'accélération, $E_p$, $E_c$ et $E$.

#### Solution
a) L'attraction coulombienne impose une accélération dirigée vers le noyau. Pour l'orbite circulaire, $m_ev^2/\rho=e^2/(4\pi\varepsilon_0\rho^2)$, soit $v^2=e^2/(4\pi\varepsilon_0 m_e\rho)$. On en déduit

$$\boxed{\lVert\vec{\gamma}\rVert = \frac{v^2}{\rho} = \frac{e^2}{4\pi\varepsilon_0 m_e\rho^2}}$$

b) $E_p = -\frac{e^2}{4\pi\varepsilon_0\rho}$ ; $E_c = \frac{1}{2}m_ev^2 = \frac{e^2}{8\pi\varepsilon_0\rho}$ ; $E = -\frac{e^2}{8\pi\varepsilon_0\rho} = \frac{E_p}{2} = -E_c$.

> [!METHODE]
> Théorème du viriel pour la force en 1/r² : $E=E_p/2=-E_c$, valable pour toute orbite képlérienne circulaire.

### Q33
> [!INDICATION]
> Identifier les expressions de Q32 dans le bilan imprimé. Vérifier l'homogénéité du membre de gauche à l'aide de la formule de Larmor.

> [!INDICATION]
> Après dérivation de $E(\rho)$, chercher une puissance de $\rho$ dont la dérivée est constante. Intégrer entre les deux rayons du modèle de Bohr.

#### Solution
a) **Coquille de l'énoncé (page 13).** La parenthèse du membre de gauche contient la norme de l'accélération de Q32. Il manque le carré de cette parenthèse. D'après Q7, c'est $K_e\gamma^2$ qui a la dimension d'une puissance.

On assimile le mouvement à une succession d'orbites circulaires de rayon lentement variable. La puissance rayonnée est prélevée sur l'énergie mécanique,

$$\frac{d}{dt}\left(-\frac{e^2}{8\pi\varepsilon_0\rho}\right) = -K_e\left(\frac{e^2}{4\pi\varepsilon_0 m_e\rho^2}\right)^{2}$$

L'énergie de l'électron décroît, donc son rayon diminue.

b) $\rho^2\frac{d\rho}{dt} = -\frac{K_e e^2}{2\pi\varepsilon_0 m_e^2}$, soit :

$$\boxed{\frac{d(\rho^3)}{dt} = -\frac{3K_e e^2}{2\pi\varepsilon_0 m_e^2}}$$

c) $\rho^3$ décroît linéairement. Entre les deux orbites, sa diminution est $\rho_n^3-\rho_{n-1}^3=a_0^3[n^6-(n-1)^6]$. On la divise par la valeur absolue de la dérivée trouvée en b).

$$\boxed{\Delta t = \frac{2\pi\varepsilon_0 m_e^2 a_0^3}{3K_e e^2}\left(n^6 - (n-1)^6\right)}$$

d) Pour $n=2$, on a $2^6-1=63$. Avec $K_e=5{,}75\times10^{-54}\ \mathrm{kg\cdot s}$ (Q16b), on trouve

$$\Delta t \approx 63\times1{,}54\times10^{-11}\ \text{s} \approx 9{,}7\times10^{-10}\ \text{s}$$

$$\boxed{\Delta t \approx 1\ \text{ns}}$$

Cohérent avec la durée de vie ~10⁻⁹ s de l'état 2p indiquée dans le document.

#### Compléments de cours — Partie IV (fluctuations du vide et niveaux de l'hydrogène)

**Fluctuations du vide et déplacement de Lamb (ordre de grandeur).** Chaque mode du champ électromagnétique du vide se comporte comme un oscillateur harmonique quantique d'énergie moyenne $\hbar\omega/2$ ; dans un volume V, l'amplitude du champ fluctuant vaut $\delta E = \sqrt{\hbar\omega/(\varepsilon_0 V)}$. Le PFD donne $\delta v = e\delta E/(m_e\omega)$. L'énergie caractéristique $\delta E_c\simeq e^2\hbar/(2m_e\varepsilon_0V\omega)$ est dissipée en une durée de l'ordre de $\tau_0$.

En moyennant sur la bande $[\omega_-, \omega_+]$ ($\hbar\omega_- = 20R_Y$, $\hbar\omega_+ = m_ec^2$), on trouve $\delta E_{c,tot} \simeq \frac{e^2\hbar}{2m_e\varepsilon_0V\omega_+}\ln\frac{1}{10\alpha^2} \approx h\times2{,}6\times10^{11}$ Hz. Le modèle semi-classique surestime d'un facteur d'environ 240 la fréquence expérimentale (1 058 MHz pour 2s). Il néglige la densité des modes et la répartition spatiale de l'électron.

**Niveaux de l'hydrogène.** Bohr : $r_n = n^2a_0$, $\varepsilon_n = -R_Y/n^2$, Lyman-α (2→1) à 10,2 eV, λ ≈ 122 nm (UV). Le décalage de Lamb élève 2s₁/₂ de $h\times1\,058\ \mathrm{MHz}\approx4{,}4\ \mu\mathrm{eV}$ au-dessus de 2p₁/₂ ; structure fine : 2p₃/₂ − 2p₁/₂ = Δ ≈ 4,5×10⁻⁵ eV (photon de 2,8 cm, micro-ondes) ; la raie Lyman-α est donc un doublet de structure fine.

**Effet Zeeman.** Avec $b=\mu_B B_{ext}$ et les séparations imprimées page 11, les déplacements par rapport à chaque niveau sans champ sont $\pm b$ pour 2s₁/₂, $\pm b/6$ pour 2p₁/₂ et $\pm2b,\ \pm2b/3$ pour 2p₃/₂.

**Expérience de Lamb-Retherford (1947).** Atomes H préparés en 1s, excités en 2s₁/₂ métastable par faisceau d'électrons ; champ magnétique (levée de dégénérescence par effet Zeeman, balayage) + champ micro-ondes (transitions résonantes 2s→2p) ; les atomes 2s survivants éjectent des électrons de la cible de tungstène → courant détecté ; à la résonance, le courant baisse (les atomes sont passés en 2p, désexcités avant la cible). Variation mesurée ~10⁻¹⁴ A.

**Bilan énergétique semi-classique de Bohr.** $E(\rho) = -\frac{e^2}{8\pi\varepsilon_0\rho}$, $\frac{dE}{dt} = -K_e\gamma^2$ avec $\gamma = \frac{e^2}{4\pi\varepsilon_0 m_e\rho^2}$, d'où $\frac{d(\rho^3)}{dt} = -\frac{3K_e e^2}{2\pi\varepsilon_0 m_e^2}$ : désexcitation 2→1 en ≈ 1 ns, conforme à la durée de vie ~10⁻⁹ s de 2p.

## Bilan

**Méthodes à retenir** :

- **Électromagnétisme du rayonnement** : zone de rayonnement $r\gg\lambda$ ; champ magnétique perpendiculaire au plan méridien ; onde localement plane, $E = cB$ ; $\vec{\Pi} = \frac{1}{\mu_0}\vec{E}\wedge\vec{B}$ ; flux sur une sphère avec $\int_0^\pi\sin^3\theta\,d\theta = 4/3$.

  La formule de Larmor donne $P_L = K_e\langle\gamma^2\rangle$, $K_e = \frac{e^2}{6\pi\varepsilon_0c^3}$ (kg·s) (Q1–Q7).
- **Réaction de rayonnement et résonance** : $\vec{f}_{ray} = K_e\frac{d\vec{\gamma}}{dt}$ de puissance moyenne $-P_L$ en régime périodique ; $\Omega^2-\omega_0^2 = i\tau\Omega^3$, $\frac{1}{\tau_0} = \tau\omega_0^2$.

  En régime forcé, $\underline{\gamma} = \frac{eE_0\omega^2/m_e}{(\omega_0^2-\omega^2)+i\tau\omega^3}$ ; $P = \frac{K_e}{2}|\underline{\gamma}|^2$, résonance près de $\omega_0$, $\Delta\omega \simeq \tau\omega_0^2$, $Q = \frac{1}{\tau\omega_0} \approx 4\times10^7$ (Q8–Q16).
- **Oscillateur de Thomson** : Gauss à l'intérieur d'une boule chargée, $\omega_0^2 = \frac{e^2}{4\pi\varepsilon_0 m_e a_0^3}$, résonance UV à ≈ 46 nm (Q12–Q13).
- **Informatique** : tracé d'une fonction sur une fenêtre (n points réguliers) ; dichotomie (test de signe, précision ε) ; Newton (dérivée passée en argument, `x = x1`) ; résultats de la dichotomie $\Delta\omega \approx 1{,}016\times10^{8}$ rad/s, $Q \approx 3{,}9\times10^7$ (Q17–Q19).
- **Fluctuations du vide** : $\delta E = \sqrt{\hbar\omega/(\varepsilon_0V)}$, $\delta E_c \simeq \frac{e^2\hbar}{2m_e\varepsilon_0V\omega}$, $\delta E_{c,tot} \simeq \frac{e^2\hbar}{2m_e\varepsilon_0V\omega_+}\ln\frac{1}{10\alpha^2} \approx h\times2{,}6\times10^{11}$ Hz (Q20–Q25).
- **Niveaux de l'hydrogène** : dans le modèle de Q26, seuls les niveaux ns sont déplacés. Pour 2s, $h\times1\,058\ \mathrm{MHz}\approx4{,}4\ \mu\mathrm{eV}$ représente $4{,}3\times10^{-7}$ de l'énergie de Lyman-α à 122 nm (UV) ; structure fine 2,8 cm (micro-ondes) ; Zeeman : 2, 2 et 4 sous-niveaux ; expérience de 1947 ; bilan de Bohr $\frac{d(\rho^3)}{dt} = -\frac{3K_e e^2}{2\pi\varepsilon_0m_e^2}$, 2→1 en ≈ 1 ns (Q26–Q33).

**Pré-requis à revoir** : structure de l'onde électromagnétique plane et vecteur de Poynting ; théorème de Gauss ; oscillateur harmonique (libre amorti, forcé, résonance) et notation complexe ; modèle de Bohr et niveaux de l'hydrogène ; éléments de physique quantique (oscillateur harmonique quantique, fonctions d'onde, états s) ; dichotomie et Newton en Python.

**Questions classiques transposables** : Q4–Q6 (flux de Poynting, Larmor), Q10–Q11 (amortissement par rayonnement), Q15–Q16 (courbe de résonance, Q), Q18–Q19 (dichotomie/Newton), Q21–Q25 (fluctuations du vide en ordres de grandeur), Q26–Q27 (conversions eV/nm/cm, domaines spectraux), Q32–Q33 (viriel et bilan radiatif de Bohr).
