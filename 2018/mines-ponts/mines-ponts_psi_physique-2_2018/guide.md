# Mines-Ponts PSI — Physique 2 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Physique II du concours Mines-Ponts 2018, filière PSI (durée 4 h, calculatrice et tout dispositif électronique interdits). Le sujet, « Étude d'un transducteur électrodynamique », propose une modélisation complète du **haut-parleur électrodynamique** : on y calcule d'abord le champ magnétique créé par l'aimant permanent dans l'entrefer où siège la bobine, puis on établit les équations couplées mécanique et électrique de l'équipage mobile, et enfin on évalue l'influence du rayonnement acoustique de la membrane sur le comportement du haut-parleur.

**Découpage et notions mobilisées** — trois parties largement indépendantes, 32 questions :

- **Partie I — Champ magnétique dans l'entrefer (Q1–Q10)** : électromagnétisme des milieux magnétiques (relation $\vec{B} = \mu_0(\vec{H}+\vec{M})$, perméabilité relative, modèle $\mu_r = \infty$), cycle d'hystérésis idéalisé d'un aimant dur (champ coercitif, rémanence), conditions de passage à l'interface fer/air, conservation du flux, théorème d'Ampère appliqué au circuit magnétique ;
- **Partie II — Modèle linéaire mécanique/électrique (Q11–Q16)** : force de Laplace sur la bobine, principe fondamental de la dynamique, bilan d'énergie et f.e.m. induite, régime sinusoïdal forcé, impédance motionnelle (équivalent RLC parallèle) et fréquence de résonance ;
- **Partie III — Rayonnement (Q17–Q32)** : acoustique linéaire (équation de d'Alembert, célérité), sphère pulsante et monopôle, disque encastré dans un plan rigide et facteur de directivité, impédance de rayonnement (masse et frottement de rayonnement), enceinte close (raideur acoustique), diagramme asymptotique de la puissance rayonnée et bande passante.

**Difficulté et gestion du temps** : 4 h pour 32 questions, soit environ 7 minutes par question en moyenne. Les parties sont indépendantes : en cas de blocage, passer à la suite. **Questions abordables à ne pas manquer** : Q1–Q2 (cours), Q11–Q12 (Laplace + PFD), Q17–Q19 (acoustique, très guidées), Q24, Q26, Q29 (calculs directs), Q31–Q32 (lecture de pentes). Les questions de calcul numérique (Q7–Q8, Q16, Q18, Q25, Q27–Q28) rapportent vite des points.

**Limite de la source** : extraction textuelle sans OCR des figures ; les figures 1 à 10 sont des images. Partout où la méthode et la réponse sont déductibles du texte, la solution est complète ; pour les questions appuyées sur une lecture de courbe (figures 6, 8, 9), le résultat est donné par le calcul ou par la limite énoncée dans le texte, et la revue détaille ces limites.

## Partie I — Calcul du champ magnétique dans l'entrefer

Cette partie fait déterminer le point de fonctionnement de l'aimant permanent dans le circuit magnétique, puis le champ dans l'entrefer. **Rappels de cours** : dans tout milieu, $\vec{B} = \mu_0(\vec{H}+\vec{M})$ ; un milieu linéaire vérifie $\vec{M} = \chi\vec{H}$ donc $\vec{B} = \mu_0\mu_r\vec{H}$ avec $\mu_r = 1+\chi$ (sans unité) ; si $\mu_r \to \infty$ à $\vec{B}$ fini, $\vec{H} \to \vec{0}$ dans le matériau. Conditions de passage à une interface sans courant surfacique : continuité de $B_n$ et de $H_t$. Le flux de $\vec{B}$ se conserve dans un tube de champ ; le théorème d'Ampère s'applique le long d'une ligne de champ fermée, avec $\vec{H} = \vec{0}$ dans le fer.

### Q1
> [!INDICATION]
> Quelle relation fondamentale lie en tout point d'un milieu magnétique les trois vecteurs $\vec{B}$, $\vec{H}$ et $\vec{M}$ ?

> [!INDICATION]
> Quelles sont les unités SI de $\vec{B}$, de $\vec{H}$ et de $\vec{M}$ ?

#### Solution
En tout point P d'un milieu magnétique quelconque :

$$
\vec{B} = \mu_0(\vec{H} + \vec{M})
$$

Unités : $\vec{B}$ en tesla (T), $\vec{H}$ et $\vec{M}$ en ampères par mètre (A·m⁻¹).

### Q2
> [!INDICATION]
> Définition d'un milieu magnétique linéaire : quelle proportionnalité entre $\vec{M}$ et $\vec{H}$ ?

> [!INDICATION]
> On écrit $\vec{B} = \mu_0\mu_r\vec{H}$ : exprimer $\mu_r$ en fonction de la susceptibilité $\chi$, et donner son unité.

> [!INDICATION]
> Si $\mu_r \to \infty$ tandis que $\vec{B}$ reste fini, que devient $\vec{H}$ dans le matériau ?

#### Solution
Un milieu magnétique est **linéaire** lorsque $\vec{M} = \chi\vec{H}$, avec $\chi$ susceptibilité magnétique sans unité. Alors :

$$
\vec{B} = \mu_0(1+\chi)\vec{H} = \mu_0\mu_r\vec{H}
$$

La **perméabilité relative** $\mu_r = 1+\chi$ est sans unité (adimensionnée). Si $\mu_r \to \infty$ à $\vec{B}$ fini :

$$
\vec{H} = \frac{\vec{B}}{\mu_0\mu_r} \to \vec{0}
$$

Dans le modèle $\mu_r = \infty$, **l'excitation magnétique est nulle dans le matériau ferromagnétique**.

### Q3
> [!INDICATION]
> Sur le cycle idéalisé d'un aimant dur, quels noms usuels portent les paliers $H_1$ et $M_1$ ?

> [!INDICATION]
> À $H_a = 0$, quelles valeurs de $B_a = \mu_0(H_a + M_a)$ peut-on obtenir selon l'histoire de l'aimant, et comment les nomme-t-on ?

> [!INDICATION]
> Décrire le cycle selon les variations de $H_a$ (sauts de $M_a$ en $\pm H_1$). Peut-on définir un $\mu_r$ pour ce matériau ? Écrire la relation (1) lorsque $M_a = -M_1$.

#### Solution
$H_1$ est le **champ coercitif**, $M_1$ l'**aimantation rémanente** (à saturation). Lorsque $H_a = 0$ :

$$
B_a = \pm\mu_0 M_1
$$

ce sont les deux **inductions rémanentes** $\pm B_r$ avec $B_r = \mu_0 M_1$. Description du cycle : quand $H_a$ croît au-delà de $+H_1$, $M_a$ saute de $-M_1$ à $+M_1$ ; quand $H_a$ décroît en dessous de $-H_1$, $M_a$ saute de $+M_1$ à $-M_1$ ; entre les deux, $M_a$ garde la valeur acquise (hystérésis). La relation $B(H)$ n'étant ni linéaire ni univoque, **on ne peut pas définir de perméabilité relative** pour ce matériau. Avec $\vec{M} = -M_1\vec{u}_x$, la relation (1) est :

$$
B_a = \mu_0(H_a - M_1)
$$

### Q4
> [!INDICATION]
> Dans le fer de $\mu_r = \infty$, que vaut $\vec{H}$ ? En déduire la composante tangentielle de $\vec{H}$ côté air à l'interface (condition de passage, sans courant surfacique).

> [!INDICATION]
> Quelle est alors la direction des lignes de champ côté air ? Cette conclusion est-elle compatible avec la continuité de la composante normale de $\vec{B}$ ?

#### Solution
À l'interface fer/air, les lignes de champ sont **perpendiculaires à la surface** du matériau ferromagnétique. En effet $\vec{H} = \vec{0}$ dans le fer, donc $H_{t,\text{air}} = H_{t,\text{fer}} = 0$ à l'interface (continuité de $H_t$) : dans l'air, $\vec{H}$ — donc $\vec{B} = \mu_0\vec{H}$ — est normal à la surface. C'est compatible avec la continuité de $B_n$, qui assure le passage des lignes d'un milieu à l'autre.

> [!METHODE]
> Retenir : un matériau de $\mu_r \to \infty$ se comporte comme un « conducteur » des lignes de champ, qui en sortent perpendiculairement (analogie électrostatique avec un conducteur parfait).

### Q5
> [!INDICATION]
> En analysant les lignes de champ de la figure 4, pourquoi peut-on dire que le flux se conserve dans le circuit magnétique (pas de fuite) ?

> [!INDICATION]
> Exprimer $\phi_0$ à travers la section $S_a$ de l'aimant, puis à travers la surface cylindrique de rayon $R_b$ et de hauteur $\ell_e$ qui traverse l'entrefer.

> [!INDICATION]
> Justifier que la composante radiale $B_e$ est quasi uniforme dans l'entrefer ($e \ll a$, $e \ll b$, $e \ll R_b$) et en déduire la relation (2) entre $B_a$ et $B_e$.

#### Solution
Le circuit magnétique à très haute perméabilité canalise les lignes de champ (fig. 4) : il n'y a pas de fuite et le flux se conserve le long du circuit. Le flux $\phi_0$ (orienté par $\vec{u}_x$) à travers la section du noyau $S = \pi a^2$ traverse aussi la section de l'aimant $S_a$ et la surface cylindrique de rayon $R_b$, de hauteur $\ell_e$, dans l'entrefer :

$$
\phi_0 = B_a S_a
$$

$$
\phi_0 = 2\pi R_b\ell_e B_e
$$

La relation (2) est donc :

$$
\boxed{B_a S_a = 2\pi R_b\ell_e B_e}
$$

### Q6
> [!INDICATION]
> Appliquer le théorème d'Ampère au contour (L) de la figure 2 (ligne de champ fermée) : quel courant enlacé dans cette partie ? Que vaut $\vec{H}$ dans le fer ?

> [!INDICATION]
> Quelles sont les seules portions du contour où $\vec{H}\cdot d\vec{\ell} \neq 0$ (traversée de l'aimant sur $\ell_a$, traversée radiale de l'entrefer sur $e$) ?

#### Solution
Théorème d'Ampère sur (L), sans courant enlacé ($i = 0$) et avec $\vec{H} = \vec{0}$ dans le fer : seules comptent la traversée de l'aimant (longueur $\ell_a$, champ $H_a\vec{u}_x$) et la traversée radiale de l'entrefer (longueur $e$, champ $H_e\vec{u}_r$). La relation (3) est :

$$
\boxed{H_a\ell_a + H_e e = 0}
$$

### Q7
> [!INDICATION]
> Éliminer $H_e$ et $B_e$ entre les relations (1), (2), (3), en utilisant $B_e = \mu_0 H_e$ (air, $\mu_r = 1$).

> [!INDICATION]
> Obtenir $B_a$ en fonction de $M_1$ et des paramètres géométriques. Application numérique avec $16\pi \simeq 50$ : calculer d'abord $S_a = \pi(\rho'^2-\rho^2)$, puis le rapport $\dfrac{S_a e}{2\pi R_b\ell_e\ell_a}$.

#### Solution
De (2) et (3), avec $B_e = \mu_0 H_e$ :

$$
H_a = -\frac{B_e}{\mu_0}\frac{e}{\ell_a} = -\frac{B_a S_a e}{2\pi R_b\ell_e\mu_0\ell_a}
$$

En reportant dans (1) :

$$
B_a\left(1 + \frac{S_a e}{2\pi R_b\ell_e\ell_a}\right) = -\mu_0 M_1
$$

$$
\boxed{B_a = -\frac{\mu_0 M_1}{1 + \dfrac{S_a e}{2\pi R_b\ell_e\ell_a}}}
$$

Application numérique : $S_a = \pi(\rho'^2-\rho^2) = 2{,}7\pi\times10^{-3}\ \text{m}^2$ ;

$$
\frac{S_a e}{2\pi R_b\ell_e\ell_a} = \frac{(\rho'^2-\rho^2)e}{2R_b\ell_e\ell_a} = \frac{2{,}7\times10^{-3}\times3\times10^{-3}}{2\times2\times10^{-2}\times6\times10^{-3}\times2\times10^{-2}} = 1{,}69
$$

et $\mu_0 M_1 = 16\pi\times10^{-2} \approx 0{,}50$ T. Donc :

$$
\boxed{B_a \approx -0{,}19\ \text{T}}
$$

> [!PIEGE]
> Le signe négatif n'est pas une erreur : avec $\vec{M} = -M_1\vec{u}_x$, le champ $\vec{B}_a$ dans l'aimant est dirigé suivant $-\vec{u}_x$ (même direction que $\vec{M}$), ce qui est cohérent avec (1) puisque $H_a$ est positif au point de fonctionnement.

### Q8
> [!INDICATION]
> Réexprimer $B_e$ à l'aide de la relation (2) : faire apparaître le rapport de concentration $\dfrac{S_a}{2\pi R_b\ell_e} = \dfrac{\rho'^2-\rho^2}{2R_b\ell_e}$.

> [!INDICATION]
> Application numérique.

#### Solution
D'après (2) :

$$
B_e = \frac{B_a S_a}{2\pi R_b\ell_e} = B_a\,\frac{\rho'^2-\rho^2}{2R_b\ell_e} = 11{,}25\,B_a
$$

$$
\boxed{B_e \approx -2{,}1\ \text{T}}
$$

> [!METHODE]
> Le facteur $S_a/(2\pi R_b\ell_e) \approx 11$ est un facteur de concentration de flux : la section de l'entrefer étant beaucoup plus petite que celle de l'aimant, le champ y est amplifié.

### Q9
> [!INDICATION]
> Au point de fonctionnement nominal, quel est le signe de $H_a$ (relations (1) et (3), sachant que $B_e < 0$) ?

> [!INDICATION]
> Sur le cycle idéalisé de Q3, à quelle condition l'état $M = -M_1$ est-il possible pour cette valeur de $H_a$ ? Exprimer cette condition avec $B_e$, $e$, $\mu_0$, $\ell_a$, puis application numérique.

#### Solution
Au point nominal, (3) donne $H_a = -H_e e/\ell_a > 0$ puisque $H_e = B_e/\mu_0 < 0$. Sur le cycle, l'état $M = -M_1$ exige $H_a < H_1$ (l'aimant n'a pas basculé au-delà du champ coercitif) :

$$
\boxed{H_1 > |H_a| = \frac{|B_e|\,e}{\mu_0\ell_a} \approx \frac{2{,}1\times3\times10^{-3}}{4\pi\times10^{-7}\times2\times10^{-2}} \approx 2{,}5\times10^{5}\ \text{A}\cdot\text{m}^{-1}}
$$

### Q10
> [!INDICATION]
> Reprendre le théorème d'Ampère sur (L) avec la bobine alimentée : quel courant enlacé $Ni$ apparaît ?

> [!INDICATION]
> En déduire la fluctuation $\Delta B_e = \mu_0 N i/e$ et la fluctuation relative $\Delta B_e/|B_e|$ pour $N = 50$ et $|i| \leq 1$ A. Conclure.

#### Solution
Avec le courant, Ampère donne $H_a\ell_a + H_e e = Ni$, donc $\Delta H_e = Ni/e$ et $\Delta B_e = \mu_0 Ni/e$. La fluctuation relative vaut :

$$
\frac{\Delta B_e}{|B_e|} = \frac{\mu_0 N i}{e|B_e|} \leq \frac{4\pi\times10^{-7}\times50\times1}{3\times10^{-3}\times2{,}1} \approx 10^{-2}
$$

Pour $|i| \leq 1$ A, le champ dans l'entrefer ne fluctue que d'environ **1 %** : on pourra le traiter comme constant.

## Partie II — Équations mécanique et électrique dans le cadre d'un modèle linéaire

Cette partie établit le modèle couplé du haut-parleur : force de Laplace, équation mécanique, f.e.m. induite, équation électrique, puis impédance en régime sinusoïdal. **Rappels de cours** : force de Laplace $d\vec{F} = i\,d\vec{\ell}\wedge\vec{B}$ ; PFD ; loi de Faraday $e = -d\Phi/dt$ ; en sinusoïdal forcé, $\underline{\dot{x}} = j\omega\underline{x}$. En éliminant la variable mécanique entre les deux équations, on fait apparaître une impédance motionnelle, équivalente à un circuit RLC parallèle dont le module passe par un maximum à la résonance mécanique $\omega_0 = \sqrt{K/m}$.

### Q11
> [!INDICATION]
> Rappeler l'expression de la force de Laplace élémentaire sur un conducteur filiforme ($i\,d\vec{\ell}\wedge\vec{B}$), et celle sur un conducteur de longueur $\ell$ dans un champ uniforme.

> [!INDICATION]
> Sur une spire de rayon $R_b$ (courant selon $\vec{u}_\theta$, champ $B_e\vec{u}_r$), poser $d\vec{\ell} = R_b\,d\theta\,\vec{u}_\theta$, intégrer sur $[0, 2\pi]$ en utilisant $\vec{u}_\theta\wedge\vec{u}_r = -\vec{u}_x$, puis multiplier par $N$ spires.

#### Solution
La force élémentaire de Laplace est $d\vec{F} = i\,d\vec{\ell}\wedge\vec{B}$ ; pour un conducteur de longueur $\ell$ dans un champ uniforme, $\vec{F} = i\vec{\ell}\wedge\vec{B}$. Sur une spire :

$$
\vec{F}_{\text{spire}} = i\int_0^{2\pi} R_b\,d\theta\,\vec{u}_\theta\wedge B_e\vec{u}_r = -2\pi R_b B_e\,i\,\vec{u}_x
$$

Pour les $N$ spires, avec $\ell = 2\pi N R_b$ :

$$
\boxed{\vec{F}_L = -\ell B_e\,i\,\vec{u}_x}
$$

### Q12
> [!INDICATION]
> Appliquer la loi de la résultante dynamique à l'équipage mobile projetée sur $\vec{u}_x$ : quelles forces s'exercent (rappel du spider, frottement fluide, Laplace) ? Le poids intervient-il sur $\vec{u}_x$ ?

#### Solution
$m\ddot{x} = -Kx - h\dot{x} - \ell B_e i$ (le poids est orthogonal à $\vec{u}_x$). L'équation (4) est :

$$
\boxed{m\ddot{x} + h\dot{x} + Kx = -\ell B_e i}
$$

### Q13
> [!INDICATION]
> Pourquoi le flux magnétique à travers le circuit de la bobine varie-t-il lorsque l'équipage se déplace ? Invoquer la loi de Faraday (ou la force de Lorentz sur les porteurs).

#### Solution
Lorsque l'équipage se déplace, les spires coupent les lignes de champ de l'entrefer : le flux à travers le circuit varie, donc il apparaît une f.e.m. induite $e = -d\Phi/dt$ (équivalent : la force de Lorentz $q\vec{v}\wedge\vec{B}$ avec $\vec{v} = \dot{x}\vec{u}_x$ crée un champ électromoteur le long du fil).

### Q14
> [!INDICATION]
> Bilan d'énergie à température constante : quelles pertes sont évacuées sous forme de chaleur ? L'énergie électrique reçue nette de ces pertes ($\delta W_{em} = -ei\,dt$) se convertit en quoi ?

#### Solution
À $T$ constante, les pertes Joule dans $R$ sont évacuées sous forme de chaleur. L'énergie électrique reçue par le système, nette de ces pertes, $\delta W_{em} = -e\,i\,dt$, est convertie en travail de la force de Laplace $\delta W_L = F_L\dot{x}\,dt$ et stockée sous forme électromagnétique $dE_{em}$ :

$$
\delta W_{em} = \delta W_L + dE_{em} \qquad (5)
$$

### Q15
> [!INDICATION]
> Dans (5), remplacer $dE_{em}$ par $Li\,di$ (avec $E_{em} \simeq \frac{1}{2}Li^2 + E_{em0}$) et $\delta W_L$ par $-\ell B_e i\dot{x}\,dt$ : en déduire $e$.

> [!INDICATION]
> Écrire alors la loi d'Ohm généralisée $u = Ri - e$ (équation (6)), puis passer en représentation complexe (équations (4′) et (6′)).

#### Solution
$-ei\,dt = -\ell B_e i\dot{x}\,dt + Li\,di$, donc :

$$
\boxed{e = \ell B_e\dot{x} - L\frac{di}{dt}}
$$

La loi d'Ohm généralisée donne (6) :

$$
\boxed{u = Ri + L\frac{di}{dt} - \ell B_e\dot{x}}
$$

En régime sinusoïdal forcé de pulsation $\omega$ :

$$
\boxed{(K - m\omega^2 + jh\omega)\underline{x} = -\ell B_e\,\underline{i}} \qquad (4')
$$

$$
\boxed{\underline{u} = (R + jL\omega)\underline{i} - j\omega\ell B_e\,\underline{x}} \qquad (6')
$$

> [!PIEGE]
> Le signe du terme de couplage dépend des conventions (signe de $B_e$, convention récepteur). Ici $B_e < 0$, donc $-\ell B_e\dot{x} = +\ell|B_e|\dot{x}$ : on retrouve la forme usuelle $u = Ri + L\frac{di}{dt} + \ell|B_e|\dot{x}$ du haut-parleur.

### Q16
> [!INDICATION]
> Éliminer $\underline{x}$ entre (4′) et (6′) pour obtenir $Z = \underline{u}/\underline{i} = R + jL\omega + Z_m$ : quelle expression de $Z_m$ ?

> [!INDICATION]
> Montrer que $Z_m = \dfrac{(\ell B_e)^2}{h + j(m\omega - K/\omega)}$ est l'impédance d'un RLC parallèle ($R_m = (\ell B_e)^2/h$, $L_m = (\ell B_e)^2/K$, $C_m = m/(\ell B_e)^2$) : à quelle pulsation son module est-il maximal ?

> [!INDICATION]
> Justifier que $|Z|$ est alors maximale (comparer $R_m$, $R$ et $L\omega_0$), puis calculer $f_0$ avec $\sqrt{K/m} \approx 450$ rad/s.

#### Solution
En éliminant $\underline{x}$ :

$$
\underline{u} = \left(R + jL\omega + \frac{j\omega(\ell B_e)^2}{K - m\omega^2 + jh\omega}\right)\underline{i}
$$

avec $Z_m = \dfrac{(\ell B_e)^2}{h + j(m\omega - K/\omega)}$. C'est l'impédance d'un circuit RLC parallèle de composants $R_m = (\ell B_e)^2/h \approx 25\ \Omega$, $L_m = (\ell B_e)^2/K$, $C_m = m/(\ell B_e)^2$ ; son module est maximal à la résonance $\omega_0 = 1/\sqrt{L_mC_m} = \sqrt{K/m}$, où $Z_m = R_m$. Comme $R_m \gg R = 10{,}4\ \Omega$ et $L\omega_0 \ll R_m$, $|Z| \approx R + |Z_m|$ est maximale en $\omega_0$. Avec $K/m = 2\times10^5\ \text{s}^{-2}$ :

$$
\boxed{f_0 = \frac{1}{2\pi}\sqrt{\frac{K}{m}} \approx \frac{450}{2\pi} \approx 71\ \text{Hz}}
$$

> [!METHODE]
> Le « pic » d'impédance électrique à la résonance mécanique est la signature du couplage électromécanique : c'est sur ce pic que fonctionne le haut-parleur en régime nominal.

## Partie III — Influence du rayonnement du haut-parleur

Cette partie quantifie le rayonnement acoustique de la membrane et son effet en retour sur l'équipage mobile. **Rappels de cours** : en acoustique linéaire (petites perturbations, fluide parfait, isentropique), la surpression vérifie l'équation de d'Alembert $\Delta p - \frac{1}{c^2}\ddot{p} = 0$ avec $c = 1/\sqrt{\rho_0\chi_s}$ ; pour un gaz parfait $c = \sqrt{\gamma R T/M}$. En coordonnées sphériques, pour un champ radial $U(r)$ : $\Delta U = \frac{1}{r}\frac{\partial^2(rU)}{\partial r^2}$ et $\mathrm{grad}\,U = \frac{\partial U}{\partial r}\vec{u}_r$. Une onde sortante en $r$ s'écrit $\frac{A}{r}e^{j(\omega t - kr)}$ avec $k = \omega/c$. Le monopôle (source ponctuelle de débit $Q$) rayonne $p = \frac{j\omega\rho_0 Q}{4\pi r}e^{j(\omega t-kr)}$.

**III.A — Champ rayonné par une sphère pulsante**

### Q17
> [!INDICATION]
> Quelles sont les hypothèses de l'acoustique linéaire (ordres de grandeur des perturbations, fluide, transformations) ?

> [!INDICATION]
> Écrire les trois équations linéarisées : continuité, Euler, relation isentropique entre $p$ et $\rho'$ (définir $\chi_s$).

> [!INDICATION]
> Les combiner (dériver la continuité par rapport au temps, prendre la divergence d'Euler) pour obtenir l'équation de d'Alembert sur $p$ : identifier $A$ et la célérité $c$.

#### Solution
Hypothèses : perturbations de petite amplitude ($p \ll p_0$, $\rho' \ll \rho_0$, $v \ll c$), fluide non visqueux, transformations isentropiques, air = gaz parfait au repos ($p_0$, $\rho_0$), gravité négligée. Équations linéarisées : continuité $\partial\rho'/\partial t + \rho_0\,\mathrm{div}\,\vec{v} = 0$ ; Euler $\rho_0\partial\vec{v}/\partial t = -\mathrm{grad}\,p$ ; isentropie $p = \rho'/(\rho_0\chi_s)$. En combinant :

$$
\frac{\partial^2\rho'}{\partial t^2} = \Delta p
$$

$$
\rho_0\chi_s\frac{\partial^2 p}{\partial t^2} = \Delta p
$$

$$
\boxed{\Delta p - A\frac{\partial^2 p}{\partial t^2} = 0 \quad\text{avec}\quad A = \rho_0\chi_s}
$$

$$
\boxed{c = \frac{1}{\sqrt{\rho_0\chi_s}}}
$$

### Q18
> [!INDICATION]
> Pour un gaz parfait, exprimer $\chi_s$ en fonction de $\gamma$ et $p_0$ (loi de Laplace $p\rho^{-\gamma} = \text{cste}$), puis $c = \sqrt{\gamma R T_0/M}$.

> [!INDICATION]
> Application numérique ($R = 8{,}3$ J·mol⁻¹·K⁻¹, $M = 29\times10^{-3}$ kg·mol⁻¹, $T_0 = 300$ K), puis $\lambda = c/f$ à $f = 200$ Hz.

#### Solution
Pour un gaz parfait, $\chi_s = 1/(\gamma p_0)$ et $c = \sqrt{\gamma p_0/\rho_0} = \sqrt{\gamma R T_0/M}$ :

$$
c = \sqrt{\frac{1{,}4\times8{,}3\times300}{29\times10^{-3}}} \approx 3{,}5\times10^{2}\ \text{m/s}
$$

$$
\boxed{\lambda = \frac{c}{f} = \frac{347}{200} \approx 1{,}73\ \text{m}}
$$

### Q19
> [!INDICATION]
> Calculer le laplacien radial de la forme proposée $\underline{p} = \frac{A_1}{r}e^{j[\omega t-k(r-R_0)]}$ (utiliser le laplacien radial donné en formulaire), et $\partial^2 p/\partial t^2$. Injecter dans l'équation de d'Alembert.

#### Solution
$\Delta p = \frac{1}{r}\frac{\partial^2(rp)}{\partial r^2} = -k^2 p$ et $\partial^2p/\partial t^2 = -\omega^2 p$. L'équation de d'Alembert impose $k^2 = \omega^2/c^2$, soit pour une onde sortante :

$$
\boxed{k = \frac{\omega}{c}}
$$

### Q20
> [!INDICATION]
> Écrire l'équation d'Euler linéarisée radiale en complexe : $j\omega\rho_0\underline{v} = -\partial\underline{p}/\partial r$, et calculer $\partial\underline{p}/\partial r$ pour la forme de Q19.

> [!INDICATION]
> En déduire la relation (7), puis $Z_a = \underline{p}/\underline{v}$. Discuter les limites $kr \gg 1$ et $kr \ll 1$.

#### Solution
$\partial\underline{p}/\partial r = -(jk + 1/r)\underline{p}$, donc la relation (7) est :

$$
\boxed{j\omega\rho_0\underline{v} = \left(jk + \frac{1}{r}\right)\underline{p}}
$$

soit $\underline{v} = \frac{\underline{p}}{\rho_0 c}(1 - \frac{j}{kr})$, et :

$$
Z_a = \frac{\underline{p}}{\underline{v}} = \frac{\rho_0 c}{1 - j/(kr)}
$$

En champ lointain ($kr \gg 1$) : $Z_a \approx \rho_0 c$, réelle (onde progressive, charge résistive). En champ proche ($kr \ll 1$) : $Z_a \approx j\omega\rho_0 r$, imaginaire (charge inertielle, l'air « colle » à la sphère).

### Q21
> [!INDICATION]
> Condition de raccordement en $r = R_0$ : la vitesse du fluide égale la vitesse de la surface, $\underline{v}(R_0) = V_a = Q_0/(4\pi R_0^2)$. Utiliser (7) avec $\underline{p}(R_0) = A_1/R_0$ pour exprimer $A_1$.

> [!INDICATION]
> Dans la limite monopôle ($R_0 \ll \lambda$, $kR_0 \ll 1$), simplifier $A_1$ et retrouver le champ du monopôle.

#### Solution
$\frac{Q_0}{4\pi R_0^2} = \frac{A_1}{R_0\rho_0 c}(1 - \frac{j}{kR_0})$, donc :

$$
\boxed{A_1 = \frac{\rho_0 c Q_0}{4\pi R_0\left(1 - \dfrac{j}{kR_0}\right)} = \frac{\rho_0\omega Q_0}{4\pi(kR_0 - j)}}
$$

d'où $\underline{p}(r,t) = \frac{A_1}{r}e^{j[\omega t-k(r-R_0)]}$. Pour $kR_0 \ll 1$, $A_1 \approx \frac{j\omega\rho_0 Q_0}{4\pi}$ :

$$
\boxed{p(r,t) = \frac{j\omega\rho_0 Q_0}{4\pi r}\,e^{j(\omega t-kr)}}
$$

### Q22
> [!INDICATION]
> Partir de (7) avec le $\underline{p}$ du monopôle : simplifier $\frac{1}{\rho_0 c}(1-\frac{j}{kr})\times j\omega$ (penser que $k = \omega/c$).

> [!INDICATION]
> Vérifier que $\vec{v} = -\mathrm{grad}\,\Phi$ avec $\Phi = \frac{Q_0}{4\pi r}e^{j(\omega t-kr)}$ (calculer $-\partial\Phi/\partial r$).

#### Solution
$$
\underline{v} = \frac{\underline{p}}{\rho_0 c}\left(1-\frac{j}{kr}\right) = \frac{Q_0}{4\pi r^2}(1+jkr)\,e^{j(\omega t-kr)}
$$

et l'on vérifie $-\partial\Phi/\partial r = \frac{Q_0}{4\pi r^2}(1+jkr)e^{j(\omega t-kr)}$ avec :

$$
\boxed{\Phi(r,t) = \frac{Q_0}{4\pi r}\,e^{j(\omega t-kr)}}
$$

**III.B — Champ rayonné par un disque encastré dans un plan rigide infini**

Rappel : chaque élément de surface $dS$ du disque se comporte comme un monopôle de débit $dQ_0 = V\,dS$ ; le plan rigide double le potentiel (image). Le potentiel total s'obtient en sommant les contributions $e^{j(\omega t-kr')}/r'$ de tous les éléments, d'où le facteur de directivité $D(\theta)$ avec $u = kR_d\sin\theta$.

### Q23
> [!INDICATION]
> Pourquoi un monopôle (source ponctuelle) rayonne-t-il de façon isotrope ?

> [!INDICATION]
> Pour le disque, en un point $M$, les phases $kr'$ des monopôles élémentaires dépendent de la position de P sur le disque, donc de $\theta$ : que se passe-t-il (interférences) ? Quand la directivité apparaît-elle ?

#### Solution
Le monopôle est à symétrie sphérique : $p$ ne dépend que de $r$, le rayonnement est isotrope. Pour le disque, la superposition des monopôles élémentaires $dQ_0 = V\,dS$ crée des interférences : selon $\theta$, les termes $e^{-jkr'}$ sont plus ou moins en phase, et l'amplitude est modulée par $D(\theta) = 2J_1(u)/u$ avec $u = kR_d\sin\theta$. La source devient directive dès que $R_d$ n'est pas négligeable devant $\lambda$ (les $u$ explorés atteignent plusieurs unités).

### Q24
> [!INDICATION]
> Calculer $k = 2\pi f/c$ à $f = 200$ Hz, puis $u_{max} = kR_d$. Comparer à 1 et au premier zéro de $J_1$ ($u \approx 3{,}83$).

> [!INDICATION]
> Pour $u \ll 1$, $D(u) \approx 1 - u^2/8$ : conclure sur la directivité du disque à 200 Hz.

#### Solution
$k = 2\pi f/c \approx 3{,}6\ \text{m}^{-1}$, donc $u \leq kR_d = 0{,}36 \ll 1$ :

$$
|D-1| \leq \frac{(0{,}36)^2}{8} \approx 1{,}6\times10^{-2}
$$

Le disque est **très peu directif** à 200 Hz (rayonnement quasi isotrope).

### Q25
> [!INDICATION]
> Ajouter $\underline{F}_{ra} = -Z_{ra}\underline{v}$ à l'équation mécanique (4′), avec $\underline{v} = j\omega\underline{x}$ et $Z_{ra} = \rho_0 c S_d(r_{ra}+jx_{ra})$ : quels termes de masse et de frottement apparaissent (regarder les parties réelle et imaginaire de $j\omega Z_{ra}$) ?

> [!INDICATION]
> Avec $r_{ra} \simeq \alpha^2/2$ et $x_{ra} \simeq 8\alpha/(3\pi)$, $\alpha = kR_d$, montrer que la masse ajoutée $m_{ra} = \rho_0 c S_d x_{ra}/\omega$ est indépendante de $\omega$ (utiliser $ck = \omega$) et que $h_{ra} = \rho_0 c S_d r_{ra}$ dépend de $\omega$.

> [!INDICATION]
> Application numérique ($\rho_0 = 1{,}2\ \text{kg}\cdot\text{m}^{-3}$, $R_d = 0{,}10$ m) : calculer $m_{ra}$ et $h_{ra}(200\ \text{Hz})$, comparer à $m = 58$ g et $h = 7\ \text{N}\cdot\text{s}\cdot\text{m}^{-1}$, conclure pour le régime $\alpha < 0{,}5$.

#### Solution
Dans (4′), la force de rayonnement ajoute :

$$
m_{ra} = \frac{\rho_0 c S_d\,x_{ra}}{\omega} \qquad h_{ra}(\omega) = \rho_0 c S_d\,r_{ra}
$$

Avec les développements limités et $ck = \omega$ :

$$
m_{ra} = \frac{8}{3\pi}\rho_0 S_d R_d = \frac{8}{3}\rho_0 R_d^3 \approx 3{,}2\times10^{-3}\ \text{kg}
$$

$$
h_{ra}(\omega) = \frac{\pi}{2}\rho_0 c\,k^2R_d^4 = \frac{\pi\rho_0\omega^2R_d^4}{2c}
$$

($h_{ra}(200\ \text{Hz}) \approx 0{,}86\ \text{N}\cdot\text{s}\cdot\text{m}^{-1}$). $m_{ra}$ est indépendante de $\omega$ ; $h_{ra} \propto \omega^2$. Dans le régime $\alpha < 0{,}5$ ($f \lesssim 280$ Hz) : $m_{ra}/m \approx 5\ \%$ et $h_{ra}$ reste faible devant $h$ aux fréquences utiles — **l'influence du rayonnement sur (4′) est faible**.

> [!METHODE]
> C'est un résultat général de l'acoustique des sources compactes : le rayonnement ajoute à la structure une « masse d'air entraînée » (terme en $x_{ra}/\omega$) et un « frottement de rayonnement » (terme en $r_{ra}$), qui est responsable de la puissance effectivement rayonnée.

**III.C — Puissance rayonnée par un haut-parleur en enceinte close**

Rappel : pour un gaz parfait subissant une transformation isentropique, $pV^\gamma = \text{cste}$, linéarisée en $\frac{p_i}{p_0} = -\gamma\frac{V-V_0}{V_0}$. La puissance acoustique moyenne rayonnée est $P_{ra} = \langle -F_{ra}v\rangle = \frac{1}{2}\mathrm{Re}(Z_{ra})|v|^2 = \frac{1}{2}\rho_0 c S_d r_{ra}|v|^2$. En diagramme de Bode asymptotique, les pentes s'ajoutent en dB/décade et les fréquences de coupure se lisent sur chaque facteur.

### Q26
> [!INDICATION]
> Si la membrane (section $S_d$) se déplace de $x$ vers l'intérieur de l'enceinte, exprimer $V(x)$. Linéariser la loi $pV^\gamma = \text{cste}$ pour relier $p_i$ à $x$.

> [!INDICATION]
> En déduire la force $\vec{F}_i$ exercée par la surpression sur la membrane (orientation de $\vec{u}_x$).

#### Solution
$$
V(x) = V_0 - S_d x
$$

$(p_0+p_i)V^\gamma = p_0V_0^\gamma$, linéarisé :

$$
\boxed{p_i = \gamma p_0\frac{S_d x}{V_0}}
$$

$$
\boxed{\vec{F}_i = -p_i S_d\,\vec{u}_x = -\frac{\gamma p_0 S_d^2}{V_0}\,x\,\vec{u}_x}
$$

### Q27
> [!INDICATION]
> $\vec{F}_i$ a la forme d'une force de rappel : quel terme $K_i$ faut-il ajouter à $K$ dans (4′) ?

> [!INDICATION]
> Application numérique de $K_i = \gamma p_0 S_d^2/V_0$ ($S_d = \pi R_d^2$, $\pi^2 \approx 10$, $V_0 = 0{,}05\ \text{m}^3$). Calculer la nouvelle fréquence $f_1 = \frac{1}{2\pi}\sqrt{(K+K_i)/m}$ : quel est l'effet sur la courbe $|Z|(f)$ de la figure 6 ?

#### Solution
$K_i = \dfrac{\gamma p_0 S_d^2}{V_0}$, et avec $K_1 = K + K_i$ :

$$
\boxed{K_i = \frac{1{,}4\times10^{5}\times10^{-4}\pi^2}{0{,}05} \approx 2{,}8\times10^{3}\ \text{N}\cdot\text{m}^{-1}}
$$

$$
\boxed{f_1 = \frac{1}{2\pi}\sqrt{\frac{K+K_i}{m}} = \frac{1}{2\pi}\sqrt{\frac{14{,}4\times10^{3}}{58\times10^{-3}}} \approx 79\ \text{Hz}}
$$

La courbe $|Z|(f)$ garde son allure mais son maximum est déplacé de $f_0 \approx 71$ Hz vers $f_1 \approx 79$ Hz.

### Q28
> [!INDICATION]
> Sur la figure 9 ($r_{ra}$, $x_{ra}$ en fonction de $\alpha = kR_d$), à quelle valeur de $\alpha$ le comportement passe-t-il de $r_{ra} \propto \alpha^2$ à $r_{ra} \approx \text{cste}$ ? (La limite du développement limité est $\alpha \approx 0{,}5$, cf. Q25.)

> [!INDICATION]
> En déduire $f_2$ par $\alpha_2 = k_2 R_d = 2\pi f_2 R_d/c$.

#### Solution
En prenant $\alpha_2 \approx 0{,}5$ :

$$
f_2 = \frac{c\,\alpha_2}{2\pi R_d} = \frac{347\times0{,}5}{2\pi\times0{,}10}
$$

$$
\boxed{f_2 \approx 2{,}8\times10^{2}\ \text{Hz}}
$$

> [!PIEGE]
> La figure 9 est une image non OCRisée dans l'extraction textuelle : la valeur $\alpha_2 \approx 0{,}5$ est celle de la limite du développement limité énoncée en Q25. Toute valeur de $\alpha_2$ de l'ordre de 0,5 à 1 (quelques centaines de Hz) convient ; l'allure du diagramme de Q32 est inchangée tant que $f_1 < f_2$.

### Q29
> [!INDICATION]
> À quelle condition $L\omega \ll R$ ? Exprimer la fréquence limite $f_c = R/(2\pi L)$.

#### Solution
$R + jL\omega \approx R$ dès que $L\omega \ll R$ :

$$
f \ll \frac{R}{2\pi L} = \frac{10{,}4}{2\pi\times10^{-3}} \approx 1{,}7\times10^{3}\ \text{Hz}
$$

L'impédance de la bobine est assimilable à $R$ pour $f \ll 1{,}7$ kHz (en pratique à quelques centaines de hertz).

### Q30
> [!INDICATION]
> Avec $Z \approx R$ et $K_1 = K + K_i$ : écrire (6′) simplifiée et (4′), éliminer $\underline{i}$ puis $\underline{x} = \underline{v}/(j\omega)$ pour exprimer $\underline{v}$ en fonction de $\underline{u}$.

#### Solution
$\underline{u} = R\underline{i} - j\omega\ell B_e\underline{x}$ et $(K_1-m\omega^2+jh\omega)\underline{x} = -\ell B_e\underline{i}$. En éliminant :

$$
\boxed{\underline{v} = \frac{-j\omega\ell B_e\,\underline{u}}{R(K_1-m\omega^2+jh\omega) + j\omega(\ell B_e)^2}}
$$

### Q31
> [!INDICATION]
> Mettre $|\underline{v}|^2$ sous forme de quotient : identifier les comportements asymptotiques basse fréquence ($\omega \ll \sqrt{K_1/m}$) et haute fréquence. Quelles pentes en dB/décade pour $10\log|v|^2$, et quelle fréquence de coupure ?

> [!INDICATION]
> Pour $10\log r_{ra}$ en fonction de $\log f$ : pentes pour $f < f_2$ ($r_{ra} \propto \omega^2$) et $f > f_2$ ($r_{ra} = \text{cste}$) ; fréquence de coupure.

#### Solution
$$
|\underline{v}|^2 = \frac{\omega^2(\ell B_e)^2|\underline{u}|^2}{R^2(K_1-m\omega^2)^2 + \omega^2(Rh+(\ell B_e)^2)^2}
$$

- basse fréquence : $|\underline{v}|^2 \propto \omega^2$ → **+20 dB/décade** ;
- au-delà de $f_1 = \frac{1}{2\pi}\sqrt{K_1/m} \approx 79$ Hz : $|\underline{v}|^2 \propto 1/\omega^2$ → **−20 dB/décade** ;
- coupure en $f_1 \approx 79$ Hz.

Pour $r_{ra}$ : $r_{ra} \propto \omega^2$ pour $f < f_2$ (**+20 dB/décade**), constante pour $f > f_2$ (**0**) ; coupure en $f_2 \approx 280$ Hz.

### Q32
> [!INDICATION]
> $P_{ra} = \frac{1}{2}\rho_0 c S_d r_{ra}|v|^2$, donc $10\log P_{ra} = 10\log r_{ra} + 10\log|v|^2 + \text{cste}$ : sommer les pentes domaine par domaine (attention à l'ordre de $f_1$ et $f_2$). Quelles sont les fréquences de coupure ?

> [!INDICATION]
> Sur quel intervalle la puissance rayonnée est-elle plate ? Conclure sur la bande passante du haut-parleur.

#### Solution
- $f < f_1$ : $+20 + 20 = \mathbf{+40}$ dB/décade ;
- $f_1 < f < f_2$ : $-20 + 20 = \mathbf{0}$ dB/décade (plateau) ;
- $f > f_2$ : $-20 + 0 = \mathbf{-20}$ dB/décade.

Fréquences de coupure : $f_1 \approx 79$ Hz et $f_2 \approx 280$ Hz. Le haut-parleur fonctionne correctement (réponse plate) dans la bande passante :

$$
\boxed{f \in [f_1,\, f_2] \approx [80\ \text{Hz},\ 280\ \text{Hz}]}
$$

> [!METHODE]
> Méthode des diagrammes asymptotiques : écrire la grandeur tracée comme un produit de facteurs simples, lire la pente de chaque facteur en dB/décade et les sommer par intervalles entre fréquences de coupure.

## Bilan

**Méthodes à retenir** :

- **Circuit magnétique avec aimant permanent** : $\vec{B} = \mu_0(\vec{H}+\vec{M})$, $\vec{H} = \vec{0}$ dans le fer ($\mu_r = \infty$) donc lignes de champ normales au fer ; conservation du flux ($B_a S_a = B_e\,2\pi R_b\ell_e$) + Ampère sur une ligne de champ ($H_a\ell_a + H_e e = 0$) + relation constitutive de l'aimant ($B_a = \mu_0(H_a - M_1)$) → point de fonctionnement ($B_a \approx -0{,}19$ T, $B_e \approx -2{,}1$ T, $H_1 > 2{,}5\times10^5$ A·m⁻¹) (Q1–Q10).
- **Couplage électromécanique du haut-parleur** : force de Laplace $\vec{F}_L = -\ell B_e i\,\vec{u}_x$ ; équations (4) $m\ddot{x}+h\dot{x}+Kx = -\ell B_e i$ et (6) $u = Ri + L\frac{di}{dt} - \ell B_e\dot{x}$ (obtenue par bilan d'énergie) ; impédance motionnelle = RLC parallèle, pic de $|Z|$ à $f_0 = \frac{1}{2\pi}\sqrt{K/m} \approx 71$ Hz (Q11–Q16).
- **Acoustique linéaire et rayonnement** : d'Alembert $\Delta p - \rho_0\chi_s\ddot{p} = 0$, $c = 1/\sqrt{\rho_0\chi_s} = \sqrt{\gamma RT/M} \approx 347$ m/s ; monopôle $p = \frac{j\omega\rho_0 Q_0}{4\pi r}e^{j(\omega t-kr)}$ ; disque peu directif si $kR_d \ll 1$ ; rayonnement = masse ajoutée $m_{ra} = \frac{8}{3}\rho_0 R_d^3 \approx 3{,}2$ g et frottement $h_{ra} \propto \omega^2$ ; enceinte close = raideur ajoutée $K_i = \gamma p_0 S_d^2/V_0 \approx 2{,}8\times10^3$ N/m, $f_1 \approx 79$ Hz ; diagramme de $P_{ra}$ : +40, 0, −20 dB/déc, bande passante $\approx [80, 280]$ Hz (Q17–Q32).

**Prérequis à revoir** : milieux magnétiques et matériaux ferromagnétiques (hystérésis, champ coercitif, rémanence), théorème d'Ampère et conservation du flux dans un circuit magnétique, force de Laplace et loi de Faraday, bilan d'énergie d'un couplage électromécanique, régime sinusoïdal forcé et impédances, acoustique linéaire (équation de d'Alembert, impédance acoustique, monopôle), diagrammes asymptotiques en dB.

**Questions classiques transposables à d'autres sujets** : Q5–Q7 (conservation du flux + Ampère dans un circuit magnétique avec entrefer — transformateur, électroaimant), Q15 (bilan d'énergie d'un couplage électromécanique — moteur à courant continu), Q16 (impédance motionnelle et résonance — haut-parleur, mais aussi accionneurs piézoélectriques), Q20–Q22 (sphère pulsante, monopôle — base de tout rayonnement acoustique), Q25 (masse et résistance de rayonnement d'une source compacte), Q31–Q32 (lecture de pentes en dB/décade et bande passante).

**Limites** : les figures 1 à 10 du sujet sont des images non OCRisées. Toutes les questions ont été traitées à partir du texte ; seules Q28 (choix de $f_2$ sur la figure 9) s'appuie sur une lecture de courbe, remplacée par la limite $\alpha < 0{,}5$ énoncée en Q25. La ligne de données partiellement illisible ($\rho_0$, $R$) a été restituée avec les valeurs usuelles ($\rho_0 = 1{,}2\ \text{kg}\cdot\text{m}^{-3}$, $R = 8{,}3$ J·mol⁻¹·K⁻¹) — voir la revue.
