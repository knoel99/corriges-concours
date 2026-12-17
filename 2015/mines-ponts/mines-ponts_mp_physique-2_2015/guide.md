# Mines-Ponts MP — Physique 2 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Seconde épreuve de physique du concours Mines-Ponts 2015, filière MP (durée **3 h**, calculatrice autorisée), intitulée « Nature de la gravitation ». **Trois parties indépendantes, 32 questions** :

- **Partie I — L'expérience d'Eötvös (Q1–Q10)** : principe d'inertie et PFD, masse inerte / masse grave, pendule de torsion (énergie, amortissement, mesure de C), référentiel terrestre non galiléen (forces d'inertie d'entraînement), précision sur le rapport $m_i/m$ ;
- **Partie II — Matière noire et MOND (Q11–Q21)** : analogie électrostatique de la gravitation, équation de Poisson, mouvement képlérien, courbes de rotation des galaxies spirales, halo de matière noire, théorie MOND de Milgrom ;
- **Partie III — Expérience Gbar (Q22–Q32)** : piège électrostatique quadripolaire, piège de Penning (champ magnétique), rayonnement de Larmor et refroidissement, chute libre de l'antihydrogène, incertitudes et statistique.

**Notions du programme mobilisées** : PFD et référentiels non galiléens, théorèmes de la mécanique du solide (moment cinétique, énergie), oscillateur amorti, gravitation (Gauss, Poisson), électrostatique (Laplace, équipotentielles), mouvement d'une charge dans $\vec{E}$ et $\vec{B}$ (Lorentz), rayonnement dipolaire, statistique de Maxwell-Boltzmann, propagation des incertitudes.

**Difficulté et gestion du temps** : 3 h pour 32 questions, soit moins de 6 minutes par question en moyenne — avancer sans s'arrêter. Les questions de cours directes (Q1, Q2, Q11, Q18, Q22) et les applications numériques rapides (Q6, Q9, Q14, Q16, Q17, Q21, Q25, Q26, Q27, Q30, Q32) rapportent des points sûrs. **Questions abordables à ne pas manquer** : Q1–Q5 (mécanique classique), Q11–Q14 (gravitation de cours), Q18–Q20 (MOND, guidé par l'énoncé), Q22–Q24 (Laplace), Q28–Q30 (chute libre). La partie III.B (Q25–Q27) est la plus calculatoire.

**Limite de la source** : les figures 1 à 4 sont illisibles dans l'extraction texte ; quand une question s'y appuie, la méthode est donnée et la réponse déductible du texte, la limite étant signalée dans la revue.

## Partie I — L'expérience d'Eötvös

Cette partie fait d'abord de la mécanique du solide autour d'un axe fixe (énergie, amortissement, mesure de la constante de torsion), puis passe au référentiel terrestre non galiléen pour évaluer la sensibilité du pendule de torsion au principe d'équivalence. **Rappels de cours** : dans un référentiel galiléen, $\vec{F}_{ext} = m_i\vec{a}$ (masse inerte $m_i$) ; dans un référentiel non galiléen tournant, il faut ajouter la force d'inertie d'entraînement $\vec{F}_{ie} = -m_i\vec{a}_e$ (avec $\vec{a}_e = \vec{\omega}\wedge(\vec{\omega}\wedge\vec{\rho})$) et la force de Coriolis (nulle au repos) ; théorème du moment cinétique selon un axe fixe : $J\ddot{\theta} = \sum\mathcal{M}_{Oz}$ ; oscillateur amorti $J\ddot{\theta}+\alpha\dot{\theta}+C\theta = 0$ : pseudo-pulsation $\omega = \omega_0\sqrt{1-\varepsilon^2/4}$ avec $\varepsilon = \alpha/\sqrt{JC}$.

**I.A — Mesure du coefficient de torsion du pendule**

### Q1
> [!INDICATION]
> Qu'est-ce qu'un référentiel galiléen, et que dit le principe d'inertie d'un point isolé dans un tel référentiel ?

> [!INDICATION]
> Le PFD s'écrit avec la dérivée de la quantité de mouvement ; quelle grandeur caractéristique du mobile y apparaît (la masse inerte) ?

#### Solution
**Principe d'inertie** : dans un référentiel galiléen, un point matériel isolé (soumis à des forces qui se compensent) est au repos ou en mouvement rectiligne uniforme — son vecteur vitesse est constant.

**PFD** : dans un référentiel galiléen, la résultante des forces extérieures appliquées au point matériel égale la dérivée de sa quantité de mouvement :

$$\vec{F}_{\text{ext}} = \frac{d\vec{p}}{dt}$$

$$\vec{F}_{\text{ext}} = m_i\,\vec{a}$$

où $m_i$ est la **masse inerte** du mobile.

> [!METHODE]
> Toujours préciser le référentiel avant d'écrire le PFD, et distinguer masse inerte (dans le PFD) et masse grave (dans la force de gravitation).

### Q2
> [!INDICATION]
> Deux points matériels, une distance, un vecteur unitaire : poser le schéma avec $M_1$, $M_2$, $\overrightarrow{M_1M_2}$ et $\vec{u}_r$.

> [!INDICATION]
> La loi de Newton de la gravitation est attractive et en $1/r^2$ ; quelle masse intervient dans la force (masse grave), et quel est le signe devant $G$ ?

#### Solution
Schéma : $M_1$ et $M_2$ séparés de $r$, $\vec{u}_r = \overrightarrow{M_1M_2}/r$ :

```text
        M1 •----------->• M2
              r, u_r
```

La force exercée par $M_1$ sur $M_2$ est **attractive** :

$$\vec{F}_{1\to 2} = -G\,\frac{m_1 m_2}{r^2}\,\vec{u}_r$$

$\vec{F}_{2\to1} = -\vec{F}_{1\to2}$. Les $m_1, m_2$ sont les **masses graves** (pesantes).

### Q3
> [!INDICATION]
> Un couple $\mathcal{M}(\theta)$ dérive d'une énergie potentielle si $\mathcal{M}\dot{\theta} = -dE_p/dt$ ; intégrer $dE_p = -\mathcal{M}\,d\theta$.

> [!INDICATION]
> Énergies d'un solide en rotation autour d'un axe fixe : énergie cinétique $\frac{1}{2}J\dot{\theta}^2$ ; l'énergie mécanique est la somme.

#### Solution
$\mathcal{M}_0 = -C(\theta-\theta_0)$ dérive de $E_p$ car $\mathcal{M}_0\dot{\theta} = -\dfrac{dE_p}{dt}$, soit $dE_p = C(\theta-\theta_0)\,d\theta$ :

Le choix $E_p(\theta_0) = 0$ fixe la constante, d'où :

$$\boxed{E_{p,S} = \frac{1}{2}C(\theta-\theta_0)^2}$$

$$E_{c,S} = \frac{1}{2}J\dot{\theta}^2$$

$$\boxed{E_{m,S} = \frac{1}{2}J\dot{\theta}^2 + \frac{1}{2}C(\theta-\theta_0)^2}$$

### Q4
> [!INDICATION]
> Le théorème de l'énergie mécanique : $dE_m/dt$ égale la puissance des seules forces non conservatives, ici $P_{frot} = -\alpha\dot{\theta}^2$.

> [!INDICATION]
> La puissance d'un couple $\mathcal{M}_{frot}$ est $\mathcal{M}_{frot}\dot{\theta}$ : en déduire le couple (attention au signe de $\dot{\theta}$), puis l'équation du mouvement.

#### Solution
$\dfrac{dE_{m,S}}{dt} = P_{frot} = -\alpha\dot{\theta}^2$. En dérivant $E_{m,S}$ (Q3) :

$$J\ddot{\theta}\,\dot{\theta} + C(\theta-\theta_0)\dot{\theta} = -\alpha\dot{\theta}^2$$

Le couple de frottement vaut $\mathcal{M}_{frot} = -\alpha\dot{\theta}\lvert\dot{\theta}\rvert$ (la puissance doit rester négative quel que soit le signe de $\dot{\theta}$) :

$$\boxed{J\ddot{\theta} + \alpha\dot{\theta}\lvert\dot{\theta}\rvert + C(\theta-\theta_0) = 0}$$

> [!PIEGE]
> Ne pas écrire $\mathcal{M}_{frot} = -\alpha\dot{\theta}$ : la puissance $-\alpha\dot{\theta}^2$ impose le facteur $\lvert\dot{\theta}\rvert$.

### Q5
> [!INDICATION]
> Régime pseudo-périodique = discriminant de l'équation linéarisée strictement négatif. Pour un amortissement très faible, on linéarise le couple de frottement à l'ordre dominant.

> [!INDICATION]
> Solution d'un oscillateur amorti : exponentielle décroissante fois sinusoïde ; la pseudo-pulsation se déduit de $\omega_0 = \sqrt{C/J}$ et du coefficient d'amortissement. Développer $T$ à l'ordre 2 en $\varepsilon$.

#### Solution
À l'ordre dominant en $\varepsilon$, l'équation se ramène à $J\ddot{\theta} + \alpha\dot{\theta} + C(\theta-\theta_0) = 0$. Le régime pseudo-périodique exige :

$$\alpha^2 < 4JC$$

En posant $\varepsilon = \dfrac{\alpha}{\sqrt{JC}}$ :

$$\varepsilon < 2$$

La solution est :

$$\theta(t) = \theta_0 + e^{-t/\tau}\bigl[A\cos(\omega t) + B\sin(\omega t)\bigr]$$

avec $\tau = 2J/\alpha$ et $\omega = \omega_0\sqrt{1-\varepsilon^2/4}$. La valeur finale est $\theta_\infty = \theta_0$. La pseudo-période $T = 2\pi/\omega$ vaut :

$$T = \frac{T_0}{\sqrt{1-\varepsilon^2/4}}$$

soit, au premier ordre :

$$T \simeq T_0\left(1+\frac{\varepsilon^2}{8}\right)$$

L'erreur relative de $T \simeq T_0$ est $\varepsilon^2/8 < 10^{-2}$ si :

$$\boxed{\varepsilon < \sqrt{0{,}08} \approx 0{,}28}$$

### Q6
> [!INDICATION]
> Exprimer $T^2$ en fonction de $J = J_0+2J_1+2mL^2$ et de C ; reconnaître une droite en $L^2$ dont la pente donne C.

> [!INDICATION]
> Pour justifier $m \approx CT^2/(8\pi^2L^2)$, comparer l'ordonnée à l'origine ($J_0+2J_1$) au terme $2mL^2$ grâce aux valeurs mesurées.

#### Solution
$T \simeq T_0 = 2\pi\sqrt{J/C}$ avec $J = J_0+2J_1+2mL^2$ :

$$\boxed{T^2 = \frac{4\pi^2}{C}(J_0+2J_1) + \frac{8\pi^2 m}{C}\,L^2}$$

$T^2$ affine de $L^2$, pente $p = 8\pi^2 m/C$. Les mesures ($L^2 = 3{,}6\ ; 4{,}9\ ; 6{,}4 \times10^{-3}\ \text{m}^2$ ; $T^2 = 190\,096\ ; 259\,081\ ; 337\,561\ \text{s}^2$) donnent $p \approx 5{,}3\times10^{7}\ \text{s}^2\cdot\text{m}^{-2}$ :

$$C = \frac{8\pi^2 m}{p}$$

$$\boxed{C \approx 3{,}0\times10^{-7}\ \text{N}\cdot\text{m}\cdot\text{rad}^{-1}}$$

L'ordonnée à l'origine fournit $J_0+2J_1 \approx 5\times10^{-9}\ \text{kg}\cdot\text{m}^2 \ll 2mL^2 \approx 1{,}4\times10^{-3}\ \text{kg}\cdot\text{m}^2$ : on néglige donc les termes d'inertie propre devant $2mL^2$, d'où

$$\boxed{m \approx \frac{C\,T^2}{8\pi^2 L^2}}$$

(vérifié numériquement : $\approx 0{,}20$ kg).

> [!METHODE]
> Méthode graphique classique : tracer $T^2 = f(L^2)$, la pente donne $8\pi^2 m/C$ et l'ordonnée à l'origine permet de discuter l'approximation.

**I.B — Résultats et précision de l'expérience**

Rappel : dans le référentiel terrestre $R_t$ galiléen lié à G, un point P du laboratoire subit l'accélération d'entraînement $\vec{a}_e = -\omega_t^2\vec{\rho}_P$ où $\vec{\rho}_P$ est le vecteur perpendiculaire à l'axe terrestre issu de cet axe. Dans R (non galiléen), la force d'inertie d'entraînement est $\vec{F}_{ie} = -m_i\vec{a}_e = m_i\omega_t^2\vec{\rho}_P$. Base locale en O : $\vec{u}_z$ verticale, $\vec{u}_\rho$ vers l'axe terrestre dans le méridien, $\vec{u}_\lambda = \vec{u}_z\wedge\vec{u}_\rho$ (est) ; la barre, normale au plan méridien, est selon $\pm\vec{u}_\lambda$.

### Q7
> [!INDICATION]
> Exprimer le vecteur $\vec{\rho}$ d'un point de la barre (situé en $\pm L\vec{u}_\lambda$) à partir de l'axe terrestre : composante $R_t\cos\lambda$ selon $\vec{u}_\rho$ et $\pm L$ selon $\vec{u}_\lambda$.

> [!INDICATION]
> $\vec{F}_{ie} = m_i\omega_t^2\vec{\rho}$ ; écrire les composantes pour chaque sphère (S1 ouest, S2 est).

#### Solution
Pour la sphère en $+L\vec{u}_\lambda$ (S2) : $\vec{\rho} = R_t\cos\lambda\,\vec{u}_\rho + L\vec{u}_\lambda$ ; pour celle en $-L\vec{u}_\lambda$ (S1) : $\vec{\rho} = R_t\cos\lambda\,\vec{u}_\rho - L\vec{u}_\lambda$. D'où :

$$\vec{F}_{ie}(m_{i2}) = m_{i2}\,\omega_t^2\left(R_t\cos\lambda\,\vec{u}_\rho + L\,\vec{u}_\lambda\right)$$

$$\vec{F}_{ie}(m_{i1}) = m_{i1}\,\omega_t^2\left(R_t\cos\lambda\,\vec{u}_\rho - L\,\vec{u}_\lambda\right)$$

La force de Coriolis est nulle au repos dans R.

### Q8
> [!INDICATION]
> Théorème du moment cinétique à l'équilibre en O selon $(Oz)$ : écrire le moment du couple de rappel du fil et le moment selon $Oz$ des forces d'inertie (le poids a un moment nul selon $Oz$ car les masses graves sont égales et la force est verticale).

> [!INDICATION]
> Faire les deux configurations (plateforme tournée de $\pi$ : les rôles de $m_{i1}$ et $m_{i2}$ sont échangés), puis soustraire.

#### Solution
Le moment selon $Oz$ de $\vec{F}_{ie}$ pour une sphère de masse $m_i$ en $\pm L\vec{u}_\lambda$ vaut $\mp L m_i\omega_t^2 R_t\cos\lambda$. Configuration 1 :

$$-C(\theta_{\infty1}-\theta_0) + L\omega_t^2 R_t\cos\lambda\,(m_{i1}-m_{i2}) = 0$$

Configuration 2 (positions échangées) :

$$-C(\theta_{\infty2}-\theta_0) - L\omega_t^2 R_t\cos\lambda\,(m_{i1}-m_{i2}) = 0$$

En soustrayant :

$$\boxed{\Delta\theta = \theta_{\infty1}-\theta_{\infty2} = \frac{2L\,\omega_t^2 R_t\cos\lambda}{C}\,(m_{i1}-m_{i2})}$$

> [!METHODE]
> La rotation de $\pi$ de la plateforme élimine la position de zéro $\theta_0$ : c'est la mesure différentielle caractéristique de l'expérience d'Eötvös.

### Q9
> [!INDICATION]
> Le miroir tourne de $\Delta\theta$, le faisceau réfléchi de $2\Delta\theta$ : un déplacement de 1,0 mm à 2,0 m donne l'angle minimal détectable.

> [!INDICATION]
> Combiner $\Delta\theta_{min}$ (Q8) avec $C \approx 8\pi^2 mL^2/T^2$ (Q6) pour éliminer C et m.

#### Solution
$2\Delta\theta_{min} = \dfrac{1{,}0\times10^{-3}}{2{,}0} = 5{,}0\times10^{-4}$ rad, soit $\Delta\theta_{min} = 2{,}5\times10^{-4}$ rad. De Q8, $\Delta\theta = 2L\omega_t^2R_t\cos\lambda\,(m/m)\,\delta m\,C^{-1}$... plus directement, avec $C = 8\pi^2 mL^2/T^2$ :

Avec $\delta m = \lvert m_{i1}-m_{i2}\rvert/m$ et $C = 8\pi^2 mL^2/T^2$ :

$$\boxed{\delta m = \frac{4\pi^2 L\,\Delta\theta_{min}}{T^2\,\omega_t^2 R_t\cos\lambda}}$$

AN ($\omega_t = 7{,}27\times10^{-5}$ rad/s, $L = 6{,}0$ cm, $T = 436$ s, $R_t = 6{,}4\times10^6$ m, $\lambda = 45°$) :

$$\boxed{\delta m \approx 1{,}3\times10^{-7}}$$

### Q10
> [!INDICATION]
> Une déviation nulle signifie seulement que l'écart est inférieur au seuil de détection : conclure sur le rapport des masses, pas sur l'égalité stricte.

#### Solution
La déviation nulle implique $|m_{i1}-m_{i2}|/m < \delta m \approx 1{,}3\times10^{-7}$ : pour les deux matériaux, **masse inerte et masse grave sont proportionnelles à mieux que $10^{-7}$ près** — validation du principe d'équivalence faible à la précision de l'expérience.

#### Compléments de cours — Partie I

**Référentiels non galiléens.** Si R' tourne par rapport à R galiléen, le PFD dans R' s'écrit $m\vec{a}_{R'} = \vec{F} + \vec{F}_{ie} + \vec{F}_{ic}$ avec $\vec{F}_{ie} = -m\vec{a}_e$ (entraînement : $\vec{a}_e = \vec{\omega}\wedge(\vec{\omega}\wedge\vec{\rho})$ en rotation uniforme) et $\vec{F}_{ic} = -2m\vec{\omega}\wedge\vec{v}_{R'}$ (Coriolis, nulle si le mobile est au repos dans R'). Ici la « vraie » force est la gravitation terrestre (masse grave), et c'est la différence des masses inertes qui crée le couple parasite.

**Oscillateur amorti.** $J\ddot{\theta}+\alpha\dot{\theta}+C\theta = 0$ : pulsation propre $\omega_0 = \sqrt{C/J}$, facteur de qualité lié à $\varepsilon = \alpha/\sqrt{JC}$ ; régime pseudo-périodique si $\varepsilon < 2$, pseudo-pulsation $\omega = \omega_0\sqrt{1-\varepsilon^2/4}$, pseudo-période $T = T_0(1+\varepsilon^2/8+\dots)$ ; l'amortissement faible ($
\varepsilon \ll 1$) justifie l'approximation $T \simeq T_0$.

## Partie II — Corriger la gravitation universelle classique ?

Cette partie passe de la gravitation locale (équations de champ, Poisson) à l'échelle galactique : courbe de rotation observée, ajustement par un halo de matière noire, puis modification de la loi (MOND). **Rappels de cours** : théorème de Gauss en gravitation $\oint\vec{\Gamma}\cdot d\vec{S} = -4\pi G M_{int}$ ; en symétrie sphérique $\vec{\Gamma}(r) = -GM(r)/r^2\,\vec{u}_r$ ; mouvement dans un potentiel central : $v_c^2 = r\,d\varphi/dr$ sur une orbite circulaire ; Kepler : $v_c \propto r^{-1/2}$ autour d'une masse ponctuelle.

**II.A — Gravitation newtonienne, matière noire**

### Q11
> [!INDICATION]
> Quelles sont les deux équations fondamentales de l'électrostatique (Gauss et champ électrostatique conservatif) ? Quelles constantes jouent le rôle de $\varepsilon_0$ et de $\rho$ ?

> [!INDICATION]
> En magnétostatique, $\text{div}\,\vec{B} = 0$ : pourquoi $\vec{\Gamma}$ ne peut-il pas être l'analogue de $\vec{B}$ ? (penser au signe des masses). Pour Poisson : poser $\vec{\Gamma} = -\text{grad}\,\varphi$ et prendre la divergence.

#### Solution
Analogues électrostatiques :

$$\text{div}\,\vec{E} = \frac{\rho}{\varepsilon_0}$$

$$\text{rot}\,\vec{E} = \vec{0}$$

Pas d'analogie avec la magnétostatique pour $\vec{\Gamma}$ : $\text{div}\,\vec{B} = 0$ n'a pas de counterpart car $\text{div}\,\vec{\Gamma} = -4\pi G\rho \neq 0$ (pas de masse négative) ; $\vec{\Gamma}$ est analogue à $\vec{E}$, avec $1/\varepsilon_0 \leftrightarrow -4\pi G$.

Avec $\vec{\Gamma} = -\text{grad}\,\varphi$ (car rot nul) :

$$\text{div}\,\vec{\Gamma} = -\Delta\varphi$$

Égale à $-4\pi G\rho$ d'après (1) :

$$\boxed{\Delta\varphi = 4\pi G\rho}$$

(Signe vérifié sur $\varphi = -GM/r$ : $\Delta(1/r) = -4\pi\delta^{(3)}$, donc $\Delta\varphi = 4\pi GM\delta^{(3)} = 4\pi G\rho$.)

### Q12
> [!INDICATION]
> En symétrie sphérique, $\vec{\Gamma}$ est radial : exprimer $\vec{F}$ avec $d\varphi/dr$ et $\vec{u}_r$. Un champ de force central conserve quel vecteur ? En déduire le mouvement plan et la signification de $r^2\dot{\theta}$.

#### Solution
$$\vec{F} = m\vec{\Gamma} = -m\frac{d\varphi}{dr}\vec{u}_r$$

Force centrale $\Rightarrow$ moment en O nul $\Rightarrow$ $\vec{L}_O$ conservé $\Rightarrow$ mouvement dans le plan perpendiculaire à $\vec{L}_O$. En polaires dans ce plan :

$$r^2\dot{\theta} = h$$

avec $h$ constante : c'est **deux fois la vitesse aréale** (constante des aires).

### Q13
> [!INDICATION]
> Orbite circulaire uniforme de rayon r : accélération $-v_c^2/r\,\vec{u}_r$ ; projeter le PFD sur $\vec{u}_r$.

#### Solution
$$m\frac{v_c^2}{r} = m\frac{d\varphi}{dr}$$

$$\boxed{\vec{v}_c(r) = \sqrt{r\,\frac{d\varphi}{dr}}\ \vec{u}_\theta}$$

### Q14
> [!INDICATION]
> $\varphi = -GM_b/r$ : calculer $d\varphi/dr$ et substituer dans Q13.

#### Solution
$$\frac{d\varphi}{dr} = \frac{GM_b}{r^2}$$

$$\boxed{\vec{v}_c(r) = \sqrt{\frac{GM_b}{r}}\ \vec{u}_\theta}$$

Le modèle est **keplerien** car $v_c \propto r^{-1/2}$ : troisième loi de Kepler pour des orbites circulaires autour d'une masse ponctuelle.

### Q15
> [!INDICATION]
> Lire la figure 3 (décrite dans le texte) : que vaut $v_c$ sur le plateau au-delà du bulbe, et que prévoit le modèle keplerien ?

#### Solution
Au-delà du bulbe, $v_c \approx 220$ km/s **approximativement constante** (plateau), tandis que le modèle keplerien prévoit $v_c \propto r^{-1/2}$ décroissante. **Le modèle keplerien n'est pas valable** : il manque de la masse en périphérie.

### Q16
> [!INDICATION]
> Symétrie sphérique : appliquer Gauss à $\vec{\Gamma}$ pour obtenir $M(r)$, puis $v_c^2 = GM(r)/r$. Intégrer $\rho(r) = C_0/(r_0^2+r^2)$ avec l'intégrale fournie.

> [!INDICATION]
> Limite $r \gg r_0$ : montrer que $v_c$ tend vers une constante, ajuster $C_0$ sur 220 km/s, et interpréter $r_0$.

#### Solution
Gauss : $\vec{\Gamma}(r) = -GM(r)/r^2\,\vec{u}_r$, $M(r) = 4\pi\int_0^r\rho(r')r'^2dr'$, et $v_c^2 = r\,d\varphi/dr = GM(r)/r$. Avec l'intégrale de l'énoncé :

$$M(r) = 4\pi C_0\left[r - r_0\arctan\frac{r}{r_0}\right]$$

$$\boxed{v_c^2(r) = 4\pi G C_0\left[1 - \frac{r_0}{r}\arctan\frac{r}{r_0}\right]}$$

Pour $r \gg r_0$ : $v_c^2 \to 4\pi G C_0$ = constante → **courbe plate**, conforme à l'observation (à petit $r$, $v_c \propto r$). $r_0$ est le **rayon de cœur** du halo. Ajustement : $C_0 = v_c^2/(4\pi G) \approx 5{,}8\times10^{19}$ kg/m $\approx 8{,}9\times10^{5}\ M_\odot/\text{pc}$.

> [!PIEGE]
> Ne pas confondre $C_0$ (unité kg/m, ou $M_\odot$/pc) et une masse volumique : c'est $\rho \times$ longueur².

### Q17
> [!INDICATION]
> Intégrer la densité du halo jusqu'à $R_d = 30$ kpc (limite $R_d \gg r_0$), convertir en masses solaires, comparer à la masse visible $10^{10}\ M_\odot$.

#### Solution
$$M_{halo} = 4\pi C_0\left[R_d - r_0\arctan\frac{R_d}{r_0}\right]$$

Comme $R_d \gg r_0$ :

$$M_{halo} \approx 4\pi C_0 R_d \approx 6{,}7\times10^{41}\ \text{kg}$$

$$\boxed{M_{halo} \approx 3{,}4\times10^{11}\ M_\odot}$$

soit environ 30 fois la masse visible ($10^{10}\ M_\odot$).

La galaxie serait dominée par la matière noire.

**II.B — Gravitation modifiée (MOND)**

Rappel : l'équation modifiée est $\text{div}(\mu(u)\,\text{grad}\,\varphi_m) = 4\pi G\rho$ avec $u = \lVert\text{grad}\,\varphi_m\rVert/a_0$, $\mu(u) \simeq u$ si $u \ll 1$ et $\mu \simeq K$ sinon.

### Q18
> [!INDICATION]
> $u$ est sans dimension et $\lVert\text{grad}\,\varphi\rVert$ est une accélération : en déduire la dimension de $a_0$. Pour $u \gtrsim 1$, MOND doit redonner Newton : que vaut $K$ ?

#### Solution
$[a_0] = \text{m}\cdot\text{s}^{-2}$ (accélération). Si $u$ n'est pas négligeable, $\mu = K$ et il faut $K\,\text{grad}\,\varphi_m = \text{grad}\,\varphi$ avec $\varphi_m = \varphi$ :

$$\boxed{K = 1}$$

$$[a_0] = \text{m}\cdot\text{s}^{-2}$$

### Q19
> [!INDICATION]
> Soustraire les deux équations de Poisson (modifiée et newtonienne) : il apparaît la divergence d'une différence de gradients.

> [!INDICATION]
> Poser $\vec{h} = \mu\,\text{grad}\,\varphi_m - \text{grad}\,\varphi$ ; que vaut sa divergence ? Dans quel cas (symétrie sphérique) s'annule-t-il ?

#### Solution
$\text{div}(\mu\,\text{grad}\,\varphi_m) = 4\pi G\rho = \text{div}(\text{grad}\,\varphi)$, donc avec $\vec{h} = \mu(u)\,\text{grad}\,\varphi_m - \text{grad}\,\varphi$ :

$$\text{div}\,\vec{h} = 0$$

$$\mu(u)\,\text{grad}\,\varphi_m = \text{grad}\,\varphi + \vec{h}$$

L'hypothèse $\text{rot}\,\vec{h}$ négligeable (et $\vec{h}\to0$ à l'infini) entraîne $\vec{h} \approx \vec{0}$, exact en symétrie sphérique.

### Q20
> [!INDICATION]
> En sphérique avec $\vec{h}=0$ : $\mu\,d\varphi_m/dr = GM_b/r^2$. En régime $u\ll1$, $\mu = u = (d\varphi_m/dr)/a_0$ : éliminer $u$ pour trouver $d\varphi_m/dr$, puis $v_c^2 = r\,d\varphi_m/dr$.

#### Solution
$\mu(u)\dfrac{d\varphi_m}{dr} = \dfrac{GM_b}{r^2}$ et $\mu = u = \dfrac{1}{a_0}\dfrac{d\varphi_m}{dr}$ donnent :

$$\left(\frac{d\varphi_m}{dr}\right)^2 = \frac{GM_b a_0}{r^2}$$

$$\frac{d\varphi_m}{dr} = \frac{\sqrt{GM_b a_0}}{r}$$

$$v_c^2 = r\frac{d\varphi_m}{dr}$$

$$\boxed{v_c \simeq (GM_b\,a_0)^{1/4}}$$

c'est-à-dire $v_c \simeq (GM_b a_0)^{1/n}$ avec $n = 4$.

Vitesse circulaire constante : MOND rend compte du plateau sans matière noire.

### Q21
> [!INDICATION]
> Inverser $v_c = (GM_b a_0)^{1/4}$ : $a_0 = v_c^4/(GM_b)$. Prendre $v_c = 220$ km/s et $M_b \sim 10^{10}\ M_\odot$.

> [!INDICATION]
> Calculer l'accélération du Soleil ($r = 8{,}5$ kpc sur la figure 3) : $a = v_c^2/r$. Comparer à $a_0$ via $u = a/a_0$.

#### Solution
$$a_0 = \frac{(2{,}2\times10^{5})^4}{6{,}7\times10^{-11}\times2{,}0\times10^{40}}$$

$$\boxed{a_0 \approx 1{,}7\times10^{-9}\ \text{m}\cdot\text{s}^{-2}}$$

Accélération du Soleil : $a_\odot = \dfrac{v_c^2}{r} = \dfrac{4{,}84\times10^{10}}{8{,}5\times3{,}1\times10^{19}} \approx 1{,}8\times10^{-10}\ \text{m}\cdot\text{s}^{-2}$, donc $u = a_\odot/a_0 \approx 0{,}1 \ll 1$ : le Soleil est en **régime MOND profond**, d'où la courbe plate. $a_0$ est de l'ordre des accélérations galactiques ($10^{-10}$–$10^{-9}$ m/s², voisin de $cH_0$ pour la valeur usuelle $1{,}2\times10^{-10}$ m/s²).

#### Compléments de cours — Partie II

**Gravitation et électrostatique.** $\text{div}\,\vec{\Gamma} = -4\pi G\rho$ et $\text{rot}\,\vec{\Gamma} = \vec{0}$ ont exactement la structure de l'électrostatique ($\vec{E}$, $\rho/\varepsilon_0$), avec la constante $-4\pi G$ à la place de $1/\varepsilon_0$ — le signe moins vient de l'attraction universelle. D'où $\vec{\Gamma} = -\text{grad}\,\varphi$ et $\Delta\varphi = 4\pi G\rho$ (Poisson). Pas d'analogue magnétostatique car il n'existe pas de masse négative ($\text{div}\,\vec{B}=0$ n'a pas de counterpart).

**Mouvement képlérien.** Force centrale $\Rightarrow$ mouvement plan, $r^2\dot{\theta} = h$ (constante des aires). Orbite circulaire : $v_c^2 = r\,d\varphi/dr$. Masse ponctuelle : $v_c = \sqrt{GM/r} \propto r^{-1/2}$ (Kepler III). La figure 3 (Voie lactée) montre un plateau à $\approx 220$ km/s au-delà du bulbe : le modèle keplerien (bulbe seul) échoue.

**Halo de matière noire et MOND.** En symétrie sphérique, Gauss donne $v_c^2 = GM(r)/r$. Le profil $\rho = C_0/(r_0^2+r^2)$ donne $v_c^2 = 4\pi G C_0[1 - (r_0/r)\arctan(r/r_0)]$, plate à grand $r$ ($v_c^2 \to 4\pi G C_0$) : $C_0 \approx 8{,}9\times10^{5}\ M_\odot/\text{pc}$, $M_{halo}(30\ \text{kpc}) \approx 3{,}4\times10^{11}\ M_\odot$. Alternative MOND : $\text{div}(\mu(u)\text{grad}\varphi_m) = 4\pi G\rho$, qui redonne Newton si $\mu\to1$ ($K=1$) et donne en régime $u\ll1$ la loi plate $v_c = (GM_b a_0)^{1/4}$, avec $a_0 \sim 10^{-9}$ m/s² de l'ordre des accélérations galactiques.

## Partie III — Expérience Gbar : peser l'antimatière ?

Cette partie étudie le confinement d'une particule chargée (piège électrostatique instable, puis piège de Penning avec champ magnétique), le refroidissement (rayonnement de Larmor), puis la mesure de la chute libre de l'antihydrogène. **Rappels de cours** : dans le vide, $\Delta V = 0$ (Laplace) ; $\vec{E} = -\text{grad}\,V$, lignes de champ orthogonales aux équipotentielles, orientées vers les potentiels décroissants ; force de Lorentz $q(\vec{E}+\vec{v}\wedge\vec{B})$ ; rayonnement de Larmor $\langle P\rangle = \dfrac{\mu_0 q^2}{6\pi c}\langle\ddot{z}^2\rangle$ ; Maxwell-Boltzmann : $\sigma_v^2 = k_BT/m$ par composante ; incertitudes indépendantes : somme quadratique, divisée par $\sqrt{N}$ pour N mesures.

**III.A — Piéger une particule**

### Q22
> [!INDICATION]
> Le piège est vide de charge : quelle EDP satisfait V ? Relier $\vec{F}$ à $\text{grad}\,V$ et identifier les dérivées secondes pour trouver la relation entre $a$ et $b$.

> [!INDICATION]
> Intégrer : $V$ est de la forme $\alpha+\beta(x^2+y^2-2z^2)$. Utiliser les deux conditions aux limites (point de la coupelle, point de l'anneau) et la relation $2z_0 = \sqrt{2}r_0$.

#### Solution
Laplace : $\Delta V = 0$. De $\vec{F} = -q\,\text{grad}\,V = a(x\vec{u}_x+y\vec{u}_y)+bz\vec{u}_z$, les dérivées secondes donnent $-\dfrac{2a+b}{q} = 0$ :

$$b = -2a$$

En intégrant, $V = \alpha + \beta(x^2+y^2-2z^2)$. Conditions $V(0,0,z_0)=0$ et $V|_{x^2+y^2=r_0^2,\,z=0} = V_0$, avec $2z_0^2 = r_0^2$ :

$$\boxed{\alpha = \frac{V_0}{2}}$$

$$\boxed{\beta = \frac{V_0}{2r_0^2}}$$

### Q23
> [!INDICATION]
> Équipotentielles : poser $x^2+y^2-2z^2 = \text{cste}$ et reconnaître cercles (plan $xOy$) et hyperboles (plan $xOz$).

> [!INDICATION]
> Lignes de champ = trajectoires orthogonales, orientées des potentiels hauts vers les potentiels bas : de l'anneau ($V_0$) vers les coupelles (0).

#### Solution
- plan $xOy$ : cercles $x^2+y^2 = \text{cste}$, champ radial ;
- plan $xOz$ : hyperboles $x^2-2z^2 = \text{cste}$ ; lignes de champ $x^2z = \text{cste}$, allant de l'anneau vers les coupelles.

```text
        z
        |   E2 (V=0)
   -----+-----   coupelle
        |  champ : anneau → coupelles
   ( )  anneau E0 (V0), champ radial en xOy
        |
   -----+-----   E1 (V=0)
        |
```

### Q24
> [!INDICATION]
> PFD : écrire les trois équations différentielles. En O la force est-elle nulle ? Signe de la force selon chaque axe : y a-t-il toujours au moins une direction non rappelée ?

#### Solution
$m\ddot{x} = -2q\beta x$, $m\ddot{y} = -2q\beta y$, $m\ddot{z} = +4q\beta z$. En O, $\vec{F} = \vec{0}$ : équilibre. Selon $x,y$ : rappel si $q\beta>0$ ; selon $z$ : rappel si $q\beta<0$. Comme $\beta>0$, **au moins une direction est instable quel que soit le signe de $q$** : l'équilibre est globalement instable.

> [!PIEGE]
> « Instable » ne veut pas dire « la particule fuit toujours selon z » : selon le signe de q, c'est le plan $(xOy)$ ou la direction $z$ qui est instable.

**III.B — La trappe de Penning**

Rappel : avec $\vec{B}_0 = B_0\vec{u}_z$, la force de Lorentz a pour composantes transverses $q(\vec{E}_\perp + \vec{v}\wedge\vec{B}_0)$ ; en complexe $\zeta = x+iy$, le terme magnétique s'écrit $-i\omega_c\dot{\zeta}$ avec $\omega_c = qB_0/m$.

### Q25
> [!INDICATION]
> Écrire le PFD avec la force de Lorentz, séparer les composantes. En posant $\zeta = x+iy$ et $\omega_c = qB_0/m_p$, $\omega_0^2 = eV_0/(m_pr_0^2)$, quelles équations obtient-on pour $z(t)$ et $\zeta(t)$ ?

> [!INDICATION]
> Pour $\zeta \propto e^{i\omega t}$, le trinôme $\omega^2+\omega_c\omega+\omega_0^2$ doit avoir des racines réelles (mouvement borné) : condition sur $B_0$, puis application numérique.

#### Solution
Avec $q=-e$ et $\omega_0^2 = 2e\beta/m_p = eV_0/(m_pr_0^2)$ :

$$\boxed{\ddot{z} + 2\omega_0^2 z = 0}$$

$$\boxed{\ddot{\zeta} + i\omega_c\dot{\zeta} - \omega_0^2\zeta = 0}$$

$\zeta\propto e^{i\omega t}$ donne $\omega^2+\omega_c\omega+\omega_0^2 = 0$ ; racines réelles si $\omega_c^2 \geq 4\omega_0^2$, soit $B_0 \geq B_{min}$ :

$$B_{min} = \frac{2m_p\omega_0}{e}$$

$$B_{min} = \frac{2}{r_0}\sqrt{\frac{m_pV_0}{e}}$$

$$\boxed{B_{min} \approx 8{,}1\times10^{-2}\ \text{T}}$$

$B_0 = 1{,}0$ T $\geq B_{min}$ : confinement assuré.

### Q26
> [!INDICATION]
> Calculer $\omega_0$ et $\omega_c$. Comme $|\omega_c| \gg \omega_0$, approcher les deux racines : $\omega_+ \approx |\omega_c|$ et $\omega_- \approx \omega_0^2/|\omega_c|$. Ne pas oublier l'oscillation axiale.

#### Solution
$$\omega_0 = \sqrt{\frac{eV_0}{m_p r_0^2}}$$

$$\omega_0 \approx 3{,}8\times10^{6}\ \text{rad/s}$$

$$\omega_c = -\frac{eB_0}{m_p}$$

$$\omega_c \approx -9{,}4\times10^{7}\ \text{rad/s}$$

Le mouvement confiné se décompose en **un mouvement rapide et deux lents** :

- cyclotron : $\omega_+ \approx |\omega_c| \approx 9{,}4\times10^{7}$ rad/s ;
- axial : $\sqrt{2}\,\omega_0 \approx 5{,}4\times10^{6}$ rad/s ;
- magnéton : $\omega_- \approx \omega_0^2/|\omega_c| \approx 1{,}5\times10^{5}$ rad/s.

### Q27
> [!INDICATION]
> Énergie cinétique 5 MeV d'un gaz monoatomique : $\frac{3}{2}k_BT = E_c$. Pour le rayonnement : $\langle P\rangle = \frac{\mu_0e^2}{6\pi c}\langle\ddot{z}^2\rangle$ avec $\ddot{z} = -2\omega_0^2 z$ ; relier $\langle z^2\rangle$ à l'énergie mécanique E.

> [!INDICATION]
> Montrer que $dE/dt = -E/\tau$, calculer $\tau$, puis le temps pour diviser l'énergie par $5\,\text{MeV}/150\,\text{eV}$ (facteur $\ln$) : conclure.

#### Solution
$$T = \frac{2E_c}{3k_B}$$

$$\boxed{T \approx 3{,}8\times10^{10}\ \text{K}}$$

Avec $\langle\ddot{z}^2\rangle = 2\omega_0^2 E/m_p$, la puissance rayonnée vaut $\langle P\rangle = \dfrac{\mu_0e^2\omega_0^2}{3\pi c m_p}E$, d'où $dE/dt = -E/\tau$ :

$$\boxed{\tau = \frac{3\pi m_p c}{\mu_0 e^2\omega_0^2}}$$

$$\tau \approx 1{,}0\times10^{13}\ \text{s}$$

soit environ $3\times10^{5}$ ans.

Passer de 5 MeV à 150 eV exige $t = \tau\ln(3{,}3\times10^{4}) \approx 10^{14}$ s $\approx 3\times10^{6}$ ans : **refroidissement complémentaire indispensable** (chocs élastiques sur un nuage d'électrons).

**III.C — Principe de la mesure**

### Q28
> [!INDICATION]
> Gaz parfait à la température T : vitesse quadratique moyenne $v_0 = \sqrt{3k_BT/m_p}$. L'écart-type d'une composante de vitesse d'une distribution de Maxwell est $\sigma_v = \sqrt{k_BT/m_p}$.

#### Solution
$$v_0 = \sqrt{\frac{3k_BT}{m_p}}$$

$$v_0 \approx 0{,}50\ \text{m/s}$$

$$\boxed{\sigma_v = \sqrt{\frac{k_BT}{m_p}} \approx 0{,}29\ \text{m/s}}$$

### Q29
> [!INDICATION]
> Chute verticale uniformly accélérée : $h = v_0t_c + \frac{1}{2}\bar{g}t_c^2$ ; isoler $\bar{g}$.

#### Solution
$$\boxed{\bar{g} = \frac{2(h-v_0t_c)}{t_c^2}}$$

### Q30
> [!INDICATION]
> $v_0 = 0$, $h = 0{,}10$ m, $t_c = 0{,}143$ s : $\bar{g} = 2h/t_c^2$. Comparer à $g$.

#### Solution
$$\bar{g} = \frac{0{,}20}{(0{,}143)^2}$$

$$\boxed{\bar{g} \approx 9{,}8\ \text{m/s}^2}$$

c'est-à-dire $\bar{g} \approx g$.

Pas d'antigravité : l'antihydrogène tombe comme la matière.

### Q31
> [!INDICATION]
> $\bar{g} = 2(h-v_0t_c)/t_c^2$ : propager les incertitudes sur $h$ ($\sigma_h$) et $v_0$ ($\sigma_v$), indépendantes (somme quadratique) ; pour N mesures indépendantes, diviser par $\sqrt{N}$. Remplacer $\sigma_v^2$ par $k_BT/m_p$.

#### Solution
$$\delta\bar{g} = \frac{1}{\sqrt{N}}\sqrt{\left(\frac{2\sigma_h}{t_c^2}\right)^2 + \left(\frac{2\sigma_v}{t_c}\right)^2}$$

$$\boxed{\delta\bar{g} = \frac{2}{t_c\sqrt{N}}\sqrt{\frac{k_BT}{m_p} + \frac{\sigma_h^2}{t_c^2}}}$$

### Q32
> [!INDICATION]
> Condition $\delta\bar{g}/\bar{g} < 1\%$ avec $\bar{g} = 2h/t_c^2$ : exprimer le seuil sur N, calculer ($\sigma_h/t_c$ est négligeable devant $\sigma_v$).

#### Solution
$$N > \left(\frac{t_c}{0{,}01h}\right)^2\left(\frac{k_BT}{m_p}+\frac{\sigma_h^2}{t_c^2}\right)$$

Numériquement, $N > (143)^2 \times 8{,}2\times10^{-2}$ :

$$\boxed{N \gtrsim 1{,}7\times10^{3}\ \text{antiatomes}}$$

#### Compléments de cours — Partie III

**Piège quadripolaire.** Dans le vide $\Delta V = 0$ ; la solution à symétrie de révolution $V = \alpha+\beta(x^2+y^2-2z^2)$ est un piège « en selle » : confinement selon deux axes, déconfinement selon le troisième — d'où l'instabilité de O quel que soit le signe de la charge (théorème d'Earnshaw). L'ajout d'un champ magnétique axial (piège de Penning) stabilise le plan transverse : équations $\ddot{z}+2\omega_0^2z=0$ et $\ddot{\zeta}+i\omega_c\dot{\zeta}-\omega_0^2\zeta=0$, stabilité si $|\omega_c|\geq2\omega_0$ ($B_0 \geq B_{min}$). Trois pulsations : cyclotron $\approx|\omega_c|$, axiale $\sqrt{2}\omega_0$, magnéton $\omega_0^2/|\omega_c|$.

**Rayonnement et refroidissement.** Une charge accélérée rayonne (Larmor) : $\langle P\rangle = \dfrac{\mu_0q^2}{6\pi c}\langle\ddot{z}^2\rangle$, d'où une décroissance exponentielle de l'énergie, de constante $\tau = \dfrac{3\pi m c}{\mu_0 q^2\omega^2}$ — ici $\tau \sim 10^{13}$ s, très supérieur au temps de l'expérience : d'où le refroidissement par collisions avec des électrons.

**Chute libre de l'antihydrogène et incertitudes.** $\bar{g} = 2(h-v_0t_c)/t_c^2$ ; avec des incertitudes gaussiennes indépendantes sur $h$ et $v_0$, $\delta\bar{g} = \dfrac{2}{t_c\sqrt{N}}\sqrt{\sigma_v^2+\sigma_h^2/t_c^2}$ et $\sigma_v^2 = k_BT/m_p$ (Maxwell). Application : $\bar{g} \approx 9{,}8$ m/s² pour $h=10$ cm, $t_c = 0{,}143$ s ; 1 % d'erreur relative exige $N \gtrsim 1{,}7\times10^3$ antiatomes.

## Bilan

**Méthodes à retenir** :

- Mécanique du solide en rotation : énergie $E_m = \frac{1}{2}J\dot{\theta}^2+\frac{1}{2}C(\theta-\theta_0)^2$, oscillateur amorti (pseudo-période $T\simeq T_0(1+\varepsilon^2/8)$, $\varepsilon = \alpha/\sqrt{JC}$), mesure de C par régression linéaire de $T^2$ en $L^2$ (Q3–Q6).
- Référentiels non galiléens : force d'inertie d'entraînement $\vec{F}_{ie} = m_i\omega^2\vec{\rho}$ ; mesure différentielle (rotation de $\pi$) éliminant $\theta_0$ ; précision $\delta m \approx 1{,}3\times10^{-7}$ (Q7–Q10).
- Gravitation : $\Delta\varphi = 4\pi G\rho$, Gauss sphérique, $v_c^2 = r\,d\varphi/dr$ ; keplerien $v_c \propto r^{-1/2}$ vs plateau observé ; halo $\rho = C_0/(r_0^2+r^2)$ plate à $4\pi GC_0$, masse $\approx 3{,}4\times10^{11}\ M_\odot$ ; MOND $v_c = (GM_ba_0)^{1/4}$, $a_0 \approx 1{,}7\times10^{-9}$ m/s² (Q11–Q21).
- Piège de Penning : Laplace, selle instable, confinement par $\vec{B}$ si $B_0 \geq B_{min} \approx 0{,}08$ T ; pulsations cyclotron/axiale/magnétron ; Larmor $\tau \approx 10^{13}$ s ; chute libre $\bar{g} = 2(h-v_0t_c)/t_c^2 \approx 9{,}8$ m/s² ; $\delta\bar{g} = \frac{2}{t_c\sqrt{N}}\sqrt{k_BT/m_p+\sigma_h^2/t_c^2}$, $N \gtrsim 1{,}7\times10^3$ pour 1 % (Q22–Q32).

**Pré-requis à revoir** : PFD et référentiels non galiléens, théorème du moment cinétique et de l'énergie mécanique, oscillateur amorti, équations de Maxwell statiques (Gauss, Laplace, Poisson), mouvement de charge dans $\vec{B}$, rayonnement de Larmor, distribution de Maxwell-Boltzmann, propagation des incertitudes.

**Questions classiques transposables** : Q5 (pseudo-période d'un oscillateur amorti), Q6 (régression linéaire $T^2(L^2)$), Q8 (mesure différentielle en référentiel tournant), Q11–Q13 (Poisson, mouvement central), Q16–Q17 (Gauss sphérique, masse de halo), Q20 (loi d'échelle MOND), Q25–Q26 (piège de Penning, trois pulsations), Q31–Q32 (incertitudes statistiques sur une mesure de g).

**Limites** : figures 1 à 4 illisibles dans la source texte ; géométries et valeurs lues dans le texte (barre normale au méridien, Soleil à 8,5 kpc, plateau à 220 km/s) ; les schémas des Q2 et Q23 sont décrits en texte. Revue détaillée dans `revue_mines-ponts_mp_physique-2_2015.md`.
