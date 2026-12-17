# CCINP MP — Physique 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Physique du concours CCINP, filière MP, session 2017 (MPPH008, vendredi 5 mai 2017, 8 h – 12 h, **calculatrices autorisées**). Le sujet, « La physique au pays des patients », porte sur l'**imagerie par résonance magnétique nucléaire (IRM)** et enchaîne trois parties : le comportement d'une population de spins de protons dans un champ magnétique permanent (énergie, statistique de Boltzmann, précession), la production des champs magnétiques de l'IRM (solénoïdes, champ tournant, supraconducteurs), puis la RMN pulsée (référentiel tournant, impulsions, écho de spin, détection).

**Découpage et notions mobilisées** — 72 questions en trois parties :

- **Partie I — Comportement d'une population de dipôles dans un champ magnétique (Q1–Q30)** : moment magnétique d'une boucle de courant, énergie potentielle et couple d'un dipôle, statistique de Boltzmann et polarisation nucléaire, rapport gyromagnétique (modèle classique de l'électron, spin du proton), précession de Larmor, aimantation d'équilibre, équations de Bloch et temps de relaxation T1, T2 (documents 1 et 2) ;
- **Partie II — Les champs magnétiques (Q31–Q47, indépendante de I)** : équations de Maxwell et approximation des régimes quasi-stationnaires, théorème d'Ampère, solénoïde infini, champ tournant et champ oscillant, solénoïde épais, supraconducteur (équation de London, effet Meissner, longueur de pénétration) ;
- **Partie III — La RMN pulsée (Q48–Q72, indépendante de II)** : changement de référentiel et dérivation d'un vecteur, champ effectif dans le référentiel tournant, résonance, impulsions à 90° et 180°, précession après le pulse, écho de spin, loi de Faraday et signal de détection.

**Difficulté et gestion du temps** : 4 h pour 72 questions, soit environ 3 minutes par question en moyenne — il faut avancer sans s'arrêter. Les questions de calcul rapide rapportent vite : Q5–Q6, Q9, Q12, Q15–Q16, Q18, Q26–Q27, Q34–Q35, Q38–Q39, Q57–Q58, Q61–Q62. **Questions abordables à ne pas manquer** : Q1–Q4 (définitions et énergie), Q8–Q12 (Boltzmann, DL ordre 1), Q19–Q22 (précession, invariants), Q31–Q34 (Maxwell, Ampère), Q36 (décomposition du champ oscillant), Q48–Q51 (changement de référentiel), Q71 (QCM sur le signal).

**Limite de la source** : extraction texte sans OCR ; les figures (boucle de courant, courbes de relaxation, solénoïdes, séquence d'écho de spin, enveloppe du signal) sont des images sans texte. Toutes les questions restent traitables par la méthode et les données de l'énoncé ; les points dépendant d'une lecture graphique sont signalés (voir la revue).

## Partie I — Comportement d'une population de dipôles dans un champ magnétique

Cette partie construit la description statistique et dynamique d'une population de spins dans $\vec{B_0}$ : dipôle et énergie (I.1), rapport gyromagnétique (I.2), précession (I.3), aimantation macroscopique et relaxations (I.4). **Rappels de cours** : moment magnétique d'une boucle $\vec{\mu} = I\vec{S}$ (règle de la main droite) ; énergie potentielle $E_{pot} = -\vec{\mu}\cdot\vec{B}$ et couple $\vec{\Gamma} = \vec{\mu}\wedge\vec{B}$ ; théorème du moment cinétique $d\vec{\sigma}/dt = \vec{\Gamma}$ ; statistique de Boltzmann $p \propto e^{-E/kT}$ ; développement limité $e^x \approx 1 + x$ à l'ordre 1.

**I.1 — Dipôles magnétiques**

### Q1
> [!INDICATION]
> Dans l'approximation dipolaire, une boucle de courant est équivalente à un dipôle magnétique dont le moment est proportionnel à l'intensité et à la surface de la boucle ; le sens est donné par la règle de la main droite.

#### Solution
Dans l'approximation dipolaire, la boucle circulaire de rayon R, parcourue par l'intensité algébrique I dans le sens direct autour de Oz, a pour moment magnétique :

$$\boxed{\vec{\mu} = I\,S\,\vec{e_z} = I\,\pi R^2\,\vec{e_z}}$$

Le sens est donné par la règle de la main droite : le moment est porté par l'axe de révolution, dans le sens direct du courant.

### Q2
> [!INDICATION]
> Une charge en rotation constitue un courant de convection ; raisonner par symétrie de révolution autour de l'axe de rotation pour la direction du moment résultant.

> [!INDICATION]
> Exploiter la symétrie axiale : les composantes perpendiculaires à l'axe se compensent ; le signe dépend du signe de la charge.

#### Solution
Une sphère chargée en rotation autour d'un axe passant par son centre est le siège de **courants de convection** : chaque élément de charge $\delta q$, animé de la vitesse $\vec{v} = \vec{\Omega}\wedge\vec{r}$, équivaut à une boucle de courant élémentaire. Par symétrie de révolution autour de l'axe de rotation, les composantes perpendiculaires à cet axe des moments élémentaires se compensent deux à deux ; il reste un moment magnétique **colinéaire à l'axe de rotation**, de **même sens que $\vec{\Omega}$ si la charge est positive** (sens opposé si elle est négative).

### Q3
> [!INDICATION]
> Partir d'une des deux formules données dans l'énoncé ($E_{pot} = -\vec{\mu}\cdot\vec{B}$ ou $\vec{\Gamma} = \vec{\mu}\wedge\vec{B}$) pour trouver la dimension de $\mu$, puis convertir le tesla en unités de base.

#### Solution
L'énergie potentielle et le couple d'interaction s'écrivent $E_{pot} = -\vec{\mu}\cdot\vec{B}$ et $\vec{\Gamma} = \vec{\mu}\wedge\vec{B}$, donc :

$$[\mu] = \frac{[E]}{[B]} = \frac{\mathrm{J}}{\mathrm{T}}$$

Or $1\,\mathrm{T} = 1\,\mathrm{N}/(\mathrm{A}\cdot\mathrm{m})$, d'où :

$$\frac{\mathrm{J}}{\mathrm{T}} = \frac{\mathrm{N}\cdot\mathrm{m}\cdot\mathrm{A}\cdot\mathrm{m}}{\mathrm{N}} = \mathrm{A}\cdot\mathrm{m^2}$$

L'unité J/T est donc bien homogène à un courant fois une surface (A·m²), unité usuelle du moment magnétique.

### Q4
> [!INDICATION]
> Écrire $E_{pot} = -\mu B_0\cos\theta$ et chercher les extrema (ou les annulations du couple) ; distinguer équilibre stable et instable.

#### Solution
$E_{pot} = -\vec{\mu}\cdot\vec{B_0} = -\mu B_0\cos\theta$, où $\theta$ est l'angle entre $\vec{\mu}$ et $\vec{B_0}$. Le couple $\vec{\mu}\wedge\vec{B_0}$ s'annule pour $\theta = 0$ et $\theta = \pi$ : ce sont les **deux positions d'équilibre**.

- $\theta = 0$ ($\vec{\mu}$ parallèle à $\vec{B_0}$, même sens) : $E_{pot} = -\mu B_0$, **équilibre stable** (minimum d'énergie) ;
- $\theta = \pi$ ($\vec{\mu}$ antiparallèle) : $E_{pot} = +\mu B_0$, équilibre instable.

> [!METHODE]
> Un dipôle magnétique s'oriente dans le **sens de $\vec{B}$** à l'équilibre stable : c'est le pendant magnétique de l'alignement d'un dipôle électrique sur $\vec{E}$.

### Q5
> [!INDICATION]
> La différence d'énergie entre les deux équilibres est l'écart entre $+\mu_p B_0$ et $-\mu_p B_0$ ; convertir en eV avec $1$ eV $= 1{,}6\cdot10^{-19}$ J.

#### Solution
La différence d'énergie entre les deux configurations est :

$$\Delta E = 2\mu_p B_0 = 2\times 1{,}4\cdot10^{-26}\times 1 = 2{,}8\cdot10^{-26}\ \mathrm{J}$$

$$\boxed{\Delta E = \frac{2{,}8\cdot10^{-26}}{1{,}6\cdot10^{-19}} \approx 1{,}8\cdot10^{-7}\ \mathrm{eV}}$$

(ordre de grandeur $10^{-7}$ eV).

### Q6
> [!INDICATION]
> Convertir 37 °C en kelvin, calculer $kT$, puis former le rapport $\Delta E/kT$.

#### Solution
À $T = 37\,^{\circ}\mathrm{C} = 310$ K :

$$kT = 1{,}4\cdot10^{-23}\times 310 \approx 4{,}3\cdot10^{-21}\ \mathrm{J}$$

soit $kT \approx 2{,}7\cdot10^{-2}$ eV. Ainsi :

$$\frac{\Delta E}{kT} = \frac{2{,}8\cdot10^{-26}}{4{,}3\cdot10^{-21}} \approx 6{,}5\cdot10^{-6} \ll 1$$

L'énergie de la transition RMN est **très inférieure à l'énergie thermique** à 37 °C.

### Q7
> [!INDICATION]
> Comparer $\Delta E$ (en eV) aux énergies de liaison covalente (5 eV) et d'ionisation (13,6 eV) données ; conclure sur le caractère destructif ou non de la transition.

#### Solution
On a $\Delta E \approx 1{,}8\cdot10^{-7}$ eV, à comparer à l'énergie de liaison covalente O–H (≈ 5 eV) et à l'énergie d'ionisation (13,6 eV) :

$$\Delta E \ll 5\ \mathrm{eV} \ll 13{,}6\ \mathrm{eV}$$

Faire passer le proton d'un état d'équilibre à l'autre demande une énergie très inférieure aux énergies de liaison : **aucune liaison chimique n'est rompue**. La RMN est une méthode **non destructive**, utilisable *in vivo* en imagerie médicale.

### Q8
> [!INDICATION]
> Citer le facteur de Boltzmann tel qu'il est rappelé dans les données de l'énoncé.

#### Solution
Statistique de Boltzmann : la probabilité pour un dipôle d'occuper un état d'énergie E est, à un facteur multiplicatif près (fonction de partition) :

$$\boxed{p(E) \propto \exp\!\left(-\frac{E}{kT}\right)}$$

### Q9
> [!INDICATION]
> Identifier lequel des deux niveaux a la plus grande énergie ; écrire le rapport des populations avec le facteur de Boltzmann, puis faire le DL à l'ordre 1 (rappel : $e^x \approx 1+x$).

#### Solution
L'état de plus grande énergie est l'état antiparallèle ($E_+ = +\mu_p B_0$), celui de plus petite énergie l'état parallèle ($E_- = -\mu_p B_0$). Donc :

$$\frac{N_+}{N_-} = \exp\!\left(-\frac{E_+ - E_-}{kT}\right) = \exp\!\left(-\frac{2\mu_p B_0}{kT}\right)$$

Le développement limité à l'ordre 1 donne :

$$\boxed{\frac{N_+}{N_-} \approx 1 - \frac{2\mu_p B_0}{kT} \approx 1 - 6{,}5\cdot10^{-6}}$$

### Q10
> [!INDICATION]
> Relire le signe du rapport $N_+/N_-$ : la population majoritaire est celle du niveau de plus basse énergie.

#### Solution
Comme $N_+/N_- < 1$, la population la plus nombreuse est $N_-$ : les dipôles **parallèles à $\vec{B_0}$ (même sens)**, c'est-à-dire dans l'état de plus basse énergie $-\mu_p B_0$.

### Q11
> [!INDICATION]
> Exprimer $\eta$ en fonction du rapport $N_+/N_-$, puis utiliser le DL de la Q9 et ne garder que l'ordre 1.

#### Solution
$$\eta = \frac{N_- - N_+}{N_- + N_+} = \frac{1 - N_+/N_-}{1 + N_+/N_-}$$

Avec $N_+/N_- \approx 1 - 2\mu B_0/(kT)$ à l'ordre 1, il vient :

$$\boxed{\eta = \eta_0 = \frac{\mu B_0}{kT}}$$

(pour le proton, $\mu = \mu_p$).

> [!PIEGE]
> Ne pas confondre $\eta$ (différence relative) et le rapport $N_+/N_-$ : à l'ordre 1, $\eta = \mu B_0/kT$ et $N_+/N_- \approx 1 - 2\mu B_0/kT$, d'où le facteur 2 bien placé.

### Q12
> [!INDICATION]
> Application numérique de $\eta_0 = \mu_p B_0/(kT)$ avec $T = 310$ K, puis commenter l'ordre de grandeur obtenu.

#### Solution
$$\eta_0 = \frac{\mu_p B_0}{kT} = \frac{1{,}4\cdot10^{-26}\times 1}{4{,}3\cdot10^{-21}}$$

$$\boxed{\eta_0 \approx 3{,}2\cdot10^{-6}}$$

**Commentaire** : la polarisation nucléaire est extrêmement faible (quelques ppm), ce qui traduit $\Delta E \ll kT$ ; l'aimantation résultante est très petite mais non nulle, et reste mesurable avec des instruments sensibles.

**I.2 — Rapports gyromagnétiques**

Rappel de cours : une charge $q$ en mouvement circulaire de période T équivaut à un courant $I = q/T$ ; le moment cinétique d'un point matériel est $\vec{\sigma_O} = \vec{r}\wedge m\vec{v}$.

### Q13
> [!INDICATION]
> Exprimer le courant équivalent à partir de la période de révolution $T = 2\pi r_B/v$ et de la charge $-e$ de l'électron (attention au signe).

#### Solution
La période de révolution de l'électron est $T = 2\pi r_B/v$. La charge $-e$ tournant dans le sens direct équivaut à un courant algébrique $I = -e/T = -ev/(2\pi r_B)$ (négatif car la charge est négative). D'où :

$$\boxed{\vec{\mu_e} = I\,\pi r_B^2\,\vec{e_z} = -\frac{e\,v\,r_B}{2}\,\vec{e_z}}$$

Le moment magnétique de l'électron est **opposé** à $\vec{e_z}$.

### Q14
> [!INDICATION]
> Appliquer la définition $\vec{\sigma_O} = \vec{r}\wedge m_e\vec{v}$ avec $\vec{r} = r_B\vec{e_r}$ et $\vec{v} = v\vec{t}$.

#### Solution
$$\vec{\sigma_O} = \vec{r}\wedge m_e\vec{v} = r_B\,\vec{e_r}\wedge m_e v\,\vec{t}$$

$$\boxed{\vec{\sigma_O} = m_e\,v\,r_B\,\vec{e_z}}$$

### Q15
> [!INDICATION]
> Faire le rapport $\mu_e/\sigma_e$ des deux expressions : la vitesse et le rayon se simplifient.

> [!INDICATION]
> Ne pas oublier le signe (charge négative), puis calculer la valeur numérique en rad·s⁻¹·T⁻¹.

#### Solution
$$\gamma_e = \frac{\mu_e}{\sigma_e} = -\frac{e}{2m_e}$$

(rapport vectoriel négatif, car $\vec{\mu_e}$ et $\vec{\sigma_O}$ sont de sens opposés pour une charge négative). En valeur absolue :

$$\boxed{|\gamma_e| = \frac{e}{2m_e} = \frac{1{,}6\cdot10^{-19}}{2\times 9{,}1\cdot10^{-31}} \approx 8{,}8\cdot10^{10}\ \mathrm{rad\cdot s^{-1}\cdot T^{-1}}}$$

### Q16
> [!INDICATION]
> Pour un spin 1/2, la projection du moment cinétique vaut $\sigma_z = \hbar/2$ ; calculer $\gamma_p\hbar/2$ et comparer à la valeur donnée de $\mu_p$.

#### Solution
Pour le proton, $\mu_p = \gamma_p\,\sigma_z$ avec $\sigma_z = \hbar/2$ (spin 1/2) :

$$
\mu_p = \gamma_p\frac{\hbar}{2} = 2{,}67\cdot10^{8}\times\frac{1{,}05\cdot10^{-34}}{2} = 1{,}40\cdot10^{-26}\ \mathrm{J\cdot T^{-1}}$$

**Oui** : la valeur calculée est conforme au moment magnétique du proton donné dans les données, $\mu_p = 1{,}4\cdot10^{-26}$ J·T⁻¹.

### Q17
> [!INDICATION]
> L'énergie du photon émis ou absorbé vaut $h\nu$ ; l'écart entre les deux niveaux est $2\mu_p B_0 = \gamma_p\hbar B_0$ (Q16).

#### Solution
L'écart entre les deux niveaux est $\Delta E = 2\mu_p B_0 = \gamma_p\hbar B_0$. Le photon de transition vérifie $h\nu = \Delta E$, donc :

$$\boxed{\nu = \frac{\gamma_p B_0}{2\pi}}$$

(de pulsation $\omega_0 = \gamma_p B_0$, pulsation de Larmor).

### Q18
> [!INDICATION]
> Application numérique de $\nu = \gamma_p B_0/(2\pi)$ à 1 T, puis $\lambda = c/\nu$ ; situer le domaine spectral.

#### Solution
Pour $B_0 = 1$ T :

$$\nu = \frac{2{,}67\cdot10^{8}}{2\pi} \approx 4{,}25\cdot10^{7}\ \mathrm{Hz}$$

$$\boxed{\nu \approx 42{,}5\ \mathrm{MHz}, \qquad \lambda = \frac{c}{\nu} = \frac{3{,}0\cdot10^{8}}{4{,}25\cdot10^{7}} \approx 7\ \mathrm{m}}$$

Ondes métriques du domaine des radiofréquences (bande VHF).

**I.3 — Précession d'un dipôle**

Rappels de cours : théorème du moment cinétique $d\vec{\sigma}/dt = \vec{\Gamma}$ ; si $\vec{\mu} = \gamma\vec{\sigma}$, alors $d\vec{\mu}/dt = \gamma\vec{\mu}\wedge\vec{B} = -\gamma\vec{B}\wedge\vec{\mu}$, équation de précession à la pulsation $\omega_0 = \gamma B$. Le produit mixte $\vec{a}\cdot(\vec{b}\wedge\vec{c})$ s'annule dès que deux vecteurs sont colinéaires.

### Q19
> [!INDICATION]
> Appliquer le théorème du moment cinétique au dipôle, avec $\vec{\mu} = \gamma_p\vec{\sigma}$ et $\vec{\Gamma} = \vec{\mu}\wedge\vec{B_0}$, puis mettre le résultat sous la forme $\vec{\omega_0}\wedge\vec{\mu}$.

#### Solution
Le théorème du moment cinétique appliqué au dipôle donne $d\vec{\sigma}/dt = \vec{\Gamma} = \vec{\mu}\wedge\vec{B_0}$, et comme $\vec{\mu} = \gamma_p\vec{\sigma}$ :

$$\frac{d\vec{\mu}}{dt} = \gamma_p\,\vec{\mu}\wedge\vec{B_0} = -\gamma_p\,\vec{B_0}\wedge\vec{\mu}$$

$$\boxed{\frac{d\vec{\mu}}{dt} = \vec{\omega_0}\wedge\vec{\mu}, \qquad \vec{\omega_0} = -\gamma_p B_0\,\vec{e_z}}$$

### Q20
> [!INDICATION]
> Pour la norme : dériver $\mu^2 = \vec{\mu}\cdot\vec{\mu}$ et utiliser le produit mixte. Pour la projection : dériver $\mu_z = \vec{\mu}\cdot\vec{e_z}$.

#### Solution
- Norme : $\dfrac{d(\mu^2)}{dt} = 2\vec{\mu}\cdot\dfrac{d\vec{\mu}}{dt} = 2\vec{\mu}\cdot(\vec{\omega_0}\wedge\vec{\mu}) = 0$, donc $\|\vec{\mu}\|$ est conservée.
- Projection sur Oz : $\dfrac{d\mu_z}{dt} = (\vec{\omega_0}\wedge\vec{\mu})\cdot\vec{e_z} = 0$ car $\vec{\omega_0}$ est colinéaire à $\vec{e_z}$ ; donc $\mu_z = \mu\cos\alpha$ est aussi conservée.

### Q21
> [!INDICATION]
> La projection orthogonale de $\vec{\mu}$ tourne à vitesse constante : décrire sa trajectoire et donner la vitesse angulaire, qui est la norme de $\vec{\omega_0}$.

#### Solution
La projection de $\vec{\mu}$ dans le plan $(xOy)$ orthogonal à $\vec{B_0}$ décrit un **cercle de rayon $\mu\sin\alpha$**, parcouru à vitesse angulaire constante :

$$\boxed{\|\vec{\omega_0}\| = \omega_0 = \gamma_p B_0}$$

(mouvement circulaire uniforme).

### Q22
> [!INDICATION]
> Combiner Q20 et Q21 : le vecteur tourne sur un cône en gardant norme et projection constantes. Préciser le sens à partir du signe de $\vec{\omega_0}$.

#### Solution
Le vecteur $\vec{\mu}$ décrit un **cône de révolution d'axe Oz et de demi-angle au sommet $\alpha$**, parcouru à la vitesse angulaire $\omega_0 = \gamma_p B_0$. Comme $\vec{\omega_0} = -\gamma_p B_0\vec{e_z}$, la précession est **rétrograde** (sens des aiguilles d'une montre vu de $+Oz$).

Schéma : cône d'axe Oz, de sommet O, dans lequel tourne le vecteur $\vec{\mu}$ incliné de $\alpha$ sur Oz, dans le sens rétrograde.

> [!METHODE]
> Précession de Larmor : un moment magnétique placé dans un champ précesse autour du champ à la pulsation $\omega_0 = \gamma B$, en sens rétrograde pour $\gamma > 0$ ; norme et projection sur le champ sont conservées.

**I.4 — Précession de l'aimantation**

Rappel de cours : l'aimantation $\vec{M} = \sum_i \vec{\mu_i}$ par unité de volume ; à l'équilibre thermique sous $\vec{B_0}$, elle est colinéaire à $\vec{B_0}$ (Q23) avec une norme $M_0$ fixée par la polarisation $\eta$. Les documents 1 et 2 donnent les lois de relaxation (T1, T2) et les équations de Bloch.

### Q23
> [!INDICATION]
> Relire Q10 : la majorité des dipôles est dans l'état parallèle à $\vec{B_0}$ ; en déduire la direction de $\vec{M_0}$.

#### Solution
À l'équilibre thermique, $N_- > N_+$ (Q10) : les moments parallèles à $\vec{B_0}$ dominent, donc :

$$\boxed{\vec{M_0} = M_0\,\vec{e_z} \quad (M_0 > 0)}$$

l'aimantation d'équilibre est **colinéaire à $\vec{B_0}$, même sens**.

### Q24
> [!INDICATION]
> Seuls les dipôles excédentaires $(N_- - N_+)$ contribuent ; exprimer ce nombre avec $N$ et $\eta$.

#### Solution
Seuls les $(N_- - N_+)$ dipôles excédentaires contribuent à la somme :

$$\boxed{M_0 = (N_- - N_+)\,\mu_p = N\,\eta\,\mu_p}$$

### Q25
> [!INDICATION]
> Combiner Q24 et Q11 ($\eta_0 = \mu_p B_0/kT$), puis remplacer $\mu_p$ par $\gamma_p\hbar/2$ (Q16).

#### Solution
Avec $\eta_0 = \mu_p B_0/(kT)$ (Q11) et $\mu_p = \gamma_p\hbar/2$ (Q16) :

$$M_0 = N\mu_p\,\frac{\mu_p B_0}{kT} = \frac{N\mu_p^2 B_0}{kT}$$

$$\boxed{M_0 = \frac{N\gamma_p^2\hbar^2 B_0}{4kT}}$$

### Q26
> [!INDICATION]
> L'eau a deux atomes d'hydrogène par molécule ; calculer le nombre de molécules par m³ avec $\rho N_A/M$, puis multiplier par 2.

#### Solution
Masse volumique de l'eau $\rho = 1{,}0$ g/cm³ $= 10^3$ kg/m³, masse molaire $M = 18$ g/mol. Nombre de molécules d'eau par m³ : $\rho N_A/M$ ; chaque molécule H₂O apporte 2 noyaux d'hydrogène :

$$N = \frac{2\rho N_A}{M} = \frac{2\times 10^3\times 6{,}0\cdot10^{23}}{18\cdot10^{-3}}$$

$$\boxed{N \approx 6{,}7\cdot10^{28}\ \mathrm{m^{-3}}}$$

### Q27
> [!INDICATION]
> Calculer $M_0$ avec Q25, puis appliquer la formule du champ dipolaire donnée dans l'énoncé sur l'axe ($\theta = 0$) à $r = 1$ m, et comparer à $B_0$.

#### Solution
D'après Q25, $M_0 = N\mu_p\eta_0 = N\mu_p^2 B_0/(kT)$ :

$$M_0 = \frac{6{,}7\cdot10^{28}\times(1{,}4\cdot10^{-26})^2\times 1}{4{,}3\cdot10^{-21}} \approx 3{,}0\cdot10^{-3}\ \mathrm{A/m}$$

Pour le dipôle global de l'unité de volume (moment $M_0$), sur son axe à $r = 1$ m ($\theta = 0$) :

$$B = \frac{\mu_0\,2M_0}{4\pi r^3} = 2\cdot10^{-7}\times 2\times 3{,}0\cdot10^{-3}$$

$$\boxed{B \approx 6\cdot10^{-10}\ \mathrm{T} \ll B_0 = 1\ \mathrm{T}}$$

(rapport $\approx 6\cdot10^{-10}$ ; pour un échantillon de volume V, le moment vaut $M_0 V$ et le champ est multiplié par V : il reste négligeable). **Le champ créé par l'aimantation est négligeable devant $B_0$.**

### Q28
> [!INDICATION]
> Relire Q23 et Q27 : à l'équilibre, $\vec{M}$ est sur Oz et son champ propre est négligeable. Que faut-il créer pour détecter un signal ?

#### Solution
En présence du seul $\vec{B_0}$, l'aimantation d'équilibre $\vec{M_0}$ est colinéaire à Oz : sa composante transversale est nulle et le champ qu'elle crée est négligeable (Q27) — aucun signal détectable sur Oz. Pour obtenir un signal, il faut basculer $\vec{M}$ hors de Oz afin de créer une **composante transversale $\vec{M_\perp}$**, qui précesse à $\omega_0$ autour de Oz et induit une fem dans les bobines de détection : c'est le rôle du **champ perturbateur radiofréquence**.

### Q29
> [!INDICATION]
> Identifier dans les équations de Bloch les termes qui ne viennent pas du couple magnétique $\gamma_p\vec{M}\wedge\vec{B_0}$ : ce sont les composantes du couple de relaxation.

#### Solution
Les équations de Bloch s'écrivent $d\vec{M}/dt = \gamma_p\vec{M}\wedge\vec{B_0} + \vec{C_r}(O)$, où le couple de relaxation vaut :

$$\boxed{\vec{C_r}(O) = -\frac{M_x}{T_2}\,\vec{e_x} - \frac{M_y}{T_2}\,\vec{e_y} + \frac{M_0 - M_z}{T_1}\,\vec{e_z}}$$

C'est un **couple de rappel** (type frottement) qui ramène $\vec{M}$ vers sa valeur d'équilibre $\vec{M_0} = M_0\vec{e_z}$ : composantes transversales nulles à l'équilibre (relaxation en $T_2$), composante longitudinale ramenée à $M_0$ (relaxation en $T_1$).

### Q30
> [!INDICATION]
> Donner les bornes usuelles du domaine des radiofréquences, puis y situer la fréquence de la Q18.

#### Solution
Le domaine des **radiofréquences** s'étend typiquement de quelques kHz à 300 MHz (ondes radioélectriques). La fréquence trouvée en Q18, $\nu \approx 42{,}5$ MHz, appartient bien à ce domaine (bande VHF) : **oui, c'est conforme**.

## Partie II — Les champs magnétiques

Cette partie (indépendante de la partie I) construit les champs de l'IRM : champ tournant à partir de deux solénoïdes (II.1), champ intense permanent par solénoïde épais puis supraconducteur (II.2). **Rappels de cours** : équations de Maxwell dans le vide ; en ARQS on néglige le courant de déplacement ; théorème d'Ampère $\oint\vec{B}\cdot d\vec{l} = \mu_0 I_{enlacé}$ ; symétries d'un solénoïde infini (invariance par translation et rotation autour de l'axe → champ axial) ; identité $\vec{\nabla}\wedge(\vec{\nabla}\wedge\vec{U}) = \vec{\nabla}(\vec{\nabla}\cdot\vec{U}) - \Delta\vec{U}$.

**II.1 — Création d'un champ $\vec{B_1}$ « tournant »**

### Q31
> [!INDICATION]
> Écrire les quatre équations de Maxwell dans le vide (avec $\rho$ et $\vec{j}$) ; en ARQS, négliger uniquement le terme de courant de déplacement.

#### Solution
Équations de Maxwell dans le vide :

$$\vec{\nabla}\cdot\vec{E} = \frac{\rho}{\varepsilon_0}, \qquad \vec{\nabla}\cdot\vec{B} = 0$$

$$\vec{\nabla}\wedge\vec{E} = -\frac{\partial\vec{B}}{\partial t}, \qquad \vec{\nabla}\wedge\vec{B} = \mu_0\vec{j} + \mu_0\varepsilon_0\frac{\partial\vec{E}}{\partial t}$$

En **régime quasi-stationnaire (ARQS)**, on néglige le courant de déplacement $\mu_0\varepsilon_0\,\partial\vec{E}/\partial t$ :

$$\boxed{\vec{\nabla}\wedge\vec{B} = \mu_0\vec{j}}$$

(les trois autres équations sont inchangées).

### Q32
> [!INDICATION]
> Énoncer le théorème d'Ampère en magnétostatique, avec la convention d'orientation du contour et des courants enlacés.

#### Solution
**Théorème d'Ampère** : la circulation de $\vec{B}$ le long d'un contour fermé orienté C vaut $\mu_0$ fois la somme algébrique des intensités enlacées :

$$\boxed{\oint_C \vec{B}\cdot d\vec{l} = \mu_0\,I_{\text{enlacé}}}$$

### Q33
> [!INDICATION]
> Exploiter les invariances du solénoïde infini (translation selon l'axe, rotation autour de l'axe) pour la forme de $\vec{B}$, puis appliquer Ampère à un rectangle dont un côté est dedans et l'autre dehors.

> [!INDICATION]
> Justifier que le champ extérieur est nul (conservation du flux et champ nul à l'infini) ; conclure sur les deux zones uniformes.

#### Solution
Par invariance par translation le long de Δ et par rotation autour de Δ, le champ s'écrit $\vec{B}(M) = B(r)\,\vec{u_\Delta}$ (tout plan contenant l'axe est plan d'antisymétrie des courants orthoradiaux, ce qui annule la composante orthoradiale). Le théorème d'Ampère sur un rectangle dont un côté de longueur L est à l'intérieur du solénoïde et l'autre à l'extérieur donne :

$$(B_{int} - B_{ext})\,L = \mu_0\,n I\,L$$

La conservation du flux ($\vec{\nabla}\cdot\vec{B} = 0$) et $B \to 0$ à l'infini imposent $B_{ext} = 0$. Le solénoïde infini sépare donc l'espace en **deux zones de champ uniforme** : à l'intérieur $B_{int} = \mu_0 n I$, à l'extérieur $B_{ext} = 0$.

### Q34
> [!INDICATION]
> Reprendre le résultat de Q33 avec l'orientation du courant (sens direct autour de $\vec{u_\Delta}$).

#### Solution
Avec l'orientation du courant prise dans le sens direct autour de $\vec{u_\Delta}$ :

$$\boxed{\vec{B}_{int} = \mu_0\,n\,I\,\vec{u_\Delta}}$$

(champ extérieur nul).

### Q35
> [!INDICATION]
> Superposer les champs des deux solénoïdes ($
vec{B} = \mu_0 n I_x\vec{e_x} + \mu_0 n I_y\vec{e_y}$) ; pour $\alpha = \pi/2$, utiliser $\cos(\Omega t + \pi/2) = -\sin\Omega t$ et reconnaître un vecteur tournant.

> [!INDICATION]
> Vérifier que la norme est constante et donner la vitesse de rotation et son sens.

#### Solution
Dans la zone commune aux deux solénoïdes, $\vec{B} = \mu_0 n I_x\,\vec{e_x} + \mu_0 n I_y\,\vec{e_y}$. Pour $\alpha = \pi/2$ : $I_y = I_0\cos(\Omega t + \pi/2) = -I_0\sin\Omega t$, donc :

$$\vec{B_1} = \mu_0 n I_0\left(\cos\Omega t\,\vec{e_x} - \sin\Omega t\,\vec{e_y}\right)$$

$$\boxed{\vec{B_1} = B_1\,\vec{u}, \qquad B_1 = \mu_0 n I_0, \qquad \vec{u} = \cos\Omega t\,\vec{e_x} - \sin\Omega t\,\vec{e_y}}$$

La norme $B_1$ est **constante** et le vecteur unitaire $\vec{u}$ tourne dans le plan xOy à la vitesse angulaire $\omega = \Omega$ (sens rétrograde, de $\vec{e_x}$ vers $-\vec{e_y}$) : c'est un **champ tournant**.

### Q36
> [!INDICATION]
> Décomposer $2\cos\omega t$ en somme de deux exponentielles complexes (ou utiliser les formules de duplication) pour faire apparaître deux vecteurs tournants.

#### Solution
En décomposant $2\cos\omega t = (e^{i\omega t} + e^{-i\omega t})$ :

$$\vec{B'_1} = 2B_1\cos\omega t\,\vec{e_x} = B_1\left(\cos\omega t\,\vec{e_x} + \sin\omega t\,\vec{e_y}\right) + B_1\left(\cos\omega t\,\vec{e_x} - \sin\omega t\,\vec{e_y}\right)$$

$$\boxed{\vec{B'_1} = \vec{B_+} + \vec{B_-}}$$

somme de **deux champs tournants de même amplitude $B_1$**, tournant à la même vitesse $\omega$ en **sens opposés**.

> [!METHODE]
> Tout champ oscillant $\vec{B'} = 2B_1\cos\omega t\,\vec{e_x}$ est la somme de deux champs tournants d'amplitude $B_1$ en sens opposés ; seul celui qui tourne dans le même sens que la précession des spins est résonant (partie III).

**II.2 — Création d'un champ permanent intense $\vec{B_0}$**

Rappel de cours : un solénoïde infini crée un champ uniforme $\mu_0 n I$ indépendant de son rayon ; un solénoïde « épais » se modélise comme une superposition de solénoïdes infinis coaxiaux. Pour le supraconducteur, on applique Maxwell dans le matériau avec la loi de London $\vec{\nabla}\wedge\vec{j} = -\Lambda\vec{B}$.

### Q37
> [!INDICATION]
> Le courant $I_0$ est réparti uniformément sur la section $a^2$ d'un fil ; la densité volumique de courant est orthoradiale.

#### Solution
Le courant $I_0$ est uniformément réparti sur la section carrée $a^2$ de chaque fil ; pour $R_1 < r < R_2$, en coordonnées cylindriques d'axe Oz :

$$\boxed{\vec{j} = \frac{I_0}{a^2}\,\vec{u_\theta}}$$

### Q38
> [!INDICATION]
> Compter les spires par unité de longueur dans une coquille d'épaisseur $dr$ (sections $a\times a$ jointives) ; chaque solénoïde élémentaire crée $\mu_0\,dn\,i$ sur l'axe, indépendamment de $r$.

> [!INDICATION]
> Intégrer de $R_1$ à $R_2$ (ou appliquer Ampère à un rectangle en remarquant que $B = \mu_0 j (R_2-R_1)$).

#### Solution
Le solénoïde épais est modélisé comme la superposition de solénoïdes infinis coaxiaux, de rayons $r$ parcourant $[R_1, R_2]$. Une coquille d'épaisseur $dr$ contient $dn = dr/a^2$ spires par unité de longueur (sections carrées $a\times a$ jointives), parcourues chacune par $i = j\,a^2 = I_0$ ; chaque solénoïde élémentaire crée un champ uniforme $\mu_0\,dn\,i$ (indépendant du rayon). Sur l'axe :

$$B = \int_{R_1}^{R_2} \mu_0\,j\,dr = \mu_0\,j\,(R_2 - R_1)$$

$$\boxed{B = \mu_0\,\frac{I_0}{a^2}\,(R_2 - R_1)}$$

### Q39
> [!INDICATION]
> Inverser la formule de Q38 et faire l'application numérique avec $a = 1{,}0$ mm et $R_2 - R_1 = 5$ cm.

#### Solution
$$I_0 = \frac{B\,a^2}{\mu_0(R_2 - R_1)} = \frac{1\times(1{,}0\cdot10^{-3})^2}{4\pi\cdot10^{-7}\times(0{,}25 - 0{,}20)}$$

$$\boxed{I_0 = \frac{10^{-6}}{6{,}28\cdot10^{-8}} \approx 16\ \mathrm{A}}$$

### Q40
> [!INDICATION]
> À partir de la loi $\vec{\nabla}\wedge\vec{j} = -\Lambda\vec{B}$, isoler $[\Lambda]$ et l'exprimer en A/(T·m³), puis la relier à $\mu_0$.

#### Solution
La loi constitutive est $\vec{\nabla}\wedge\vec{j} = -\Lambda\vec{B}$, donc :

$$[\Lambda] = \frac{[\vec{\nabla}\wedge\vec{j}]}{[B]} = \frac{\mathrm{A/m^3}}{\mathrm{T}} = \frac{\mathrm{A}}{\mathrm{T}\cdot\mathrm{m^3}}$$

$$\boxed{[\Lambda] = \frac{\mathrm{A}}{\mathrm{T}\cdot\mathrm{m^3}} = \frac{1}{\mu_0\,\mathrm{m^2}} = (\mathrm{H}\cdot\mathrm{m})^{-1}}$$

### Q41
> [!INDICATION]
> En régime permanent, $\vec{\nabla}\wedge\vec{B} = \mu_0\vec{j}$ ; passer au rotationnel des deux côtés, utiliser la loi de London et l'identité du rotationnel du rotationnel (avec $\vec{\nabla}\cdot\vec{B} = 0$).

#### Solution
En régime permanent dans le matériau ($\mu_0$, $\varepsilon_0$) : $\vec{\nabla}\wedge\vec{B} = \mu_0\vec{j}$. En passant au rotationnel et avec $\vec{\nabla}\wedge\vec{j} = -\Lambda\vec{B}$ :

$$\vec{\nabla}\wedge(\vec{\nabla}\wedge\vec{B}) = \mu_0\vec{\nabla}\wedge\vec{j} = -\mu_0\Lambda\vec{B}$$

Comme $\vec{\nabla}\wedge(\vec{\nabla}\wedge\vec{B}) = \vec{\nabla}(\vec{\nabla}\cdot\vec{B}) - \Delta\vec{B} = -\Delta\vec{B}$ (car $\vec{\nabla}\cdot\vec{B} = 0$) :

$$\boxed{\Delta\vec{B} = \mu_0\Lambda\,\vec{B}} \qquad \text{soit} \qquad \Delta\vec{B} - \mu_0\Lambda\,\vec{B} = \vec{0}$$

### Q42
> [!INDICATION]
> Mettre l'équation sous la forme $\Delta\vec{B} = \vec{B}/\delta^2$ et exprimer $\delta$ en fonction de $\mu_0$ et $\Lambda$ ; vérifier l'homogénéité.

#### Solution
L'équation s'écrit $\Delta\vec{B} = \vec{B}/\delta^2$ avec :

$$\boxed{\delta = \frac{1}{\sqrt{\mu_0\Lambda}}}$$

grandeur homogène à une **longueur** (longueur de pénétration du champ dans le supraconducteur).

### Q43
> [!INDICATION]
> Invariances par translation selon y et z → $\vec{B}$ ne dépend que de x ; utiliser $\vec{\nabla}\cdot\vec{B} = 0$ pour la composante $B_x$.

#### Solution
Par invariance par translation selon y et z, $\vec{B}$ ne dépend que de x. La relation $\vec{\nabla}\cdot\vec{B} = 0$ donne $dB_x/dx = 0$, soit $B_x$ constante ; comme le champ est expulsé au fond du supraconducteur ($x \to -\infty$), $B_x = 0$. D'où :

$$\boxed{\vec{B}(M) = B_x(x)\vec{e_x} + B_y(x)\vec{e_y} + B_z(x)\vec{e_z} \quad \text{avec} \quad B_x = 0}$$

### Q44
> [!INDICATION]
> Résoudre $d^2B_i/dx^2 = B_i/\delta^2$ en ne gardant que la solution décroissante pour $x \to -\infty$ ; raccorder en $x = 0$ (continuité, modélisation volumique).

#### Solution
Chaque composante $B_i(x)$ vérifie $d^2B_i/dx^2 = B_i/\delta^2$. La solution décroissante pour $x \to -\infty$, continue en $x = 0$ (modélisation volumique, sans discontinuité) avec $\vec{B}(0) = B_0\vec{e_z}$, est :

$$\boxed{\vec{B}(M) = B_0\,e^{x/\delta}\,\vec{e_z} \qquad (x < 0)}$$

(les composantes $B_y$ sont nulles).

### Q45
> [!INDICATION]
> Appliquer $\vec{j} = \vec{\nabla}\wedge\vec{B}/\mu_0$ au champ de Q44 ; ne pas oublier le signe.

#### Solution
Par $\vec{j} = \vec{\nabla}\wedge\vec{B}/\mu_0$ :

$$\vec{\nabla}\wedge\vec{B} = -\frac{dB_z}{dx}\,\vec{e_y} = -\frac{B_0}{\delta}\,e^{x/\delta}\,\vec{e_y}$$

$$\boxed{\vec{j}(M) = -\frac{B_0}{\mu_0\delta}\,e^{x/\delta}\,\vec{e_y} \qquad (x < 0)}$$

(courant volumique selon $-\vec{e_y}$, concentré en surface sur quelques $\delta$).

### Q46
> [!INDICATION]
> Comparer 50 nm aux dimensions macroscopiques du supraconducteur et conclure sur l'expulsion du champ.

#### Solution
$\delta \approx 5\cdot10^{-8}$ m = 50 nm : le champ ne pénètre que sur quelques dizaines de nanomètres, épaisseur **très inférieure aux dimensions macroscopiques** du supraconducteur. Le champ est quasiment totalement expulsé du volume supraconducteur : c'est l'**effet Meissner**.

### Q47
> [!INDICATION]
> En symétrie cylindrique, reprendre la solution Q44 : plateau à $B_0$ dans le creux, exponentielle décroissante dans l'épaisseur 100δ, champ nul dehors.

#### Solution
Allure de $B_z(r)$ (cylindre creux supraconducteur d'épaisseur 100δ, champ $B_0\vec{e_z}$ dans le creux intérieur, $L \gg R \gg 100\delta$) :

- pour $r < R$ (creux) : $B_z = B_0$ (plateau) ;
- dans l'épaisseur supraconductrice ($R < r < R + 100\delta$) : décroissance **exponentielle** $B_z \approx B_0\,e^{-(r-R)/\delta}$, quasiment nulle au bout de quelques $\delta$ ;
- pour $r > R + 100\delta$ : $B_z \approx 0$ (à $100\delta$, $e^{-100} \approx 0$).

## Partie III — La RMN pulsée

Cette partie (indépendante de la partie II) décrit la RMN pulsée : on combine le champ intense $\vec{B_0}$ et le champ tournant $\vec{B_1}$ de pulsation $\omega$, et on se place dans le **référentiel tournant R₁** où $\vec{B_1}$ est statique (III.1), puis on étudie les séquences d'impulsions et l'écho de spin (III.2), enfin la détection (III.3). **Rappels de cours** : formule de dérivation avec changement de référentiel $\left(\frac{d\vec{U}}{dt}\right)_{R_0} = \left(\frac{d\vec{U}}{dt}\right)_{R_1} + \vec{\omega}_{R_1/R_0}\wedge\vec{U}$ ; loi du moment cinétique macroscopique $d\vec{M}/dt = \gamma_p\vec{M}\wedge\vec{B}$ ; loi de Faraday $e = -d\Phi/dt$.

**III.1 — Étude dans le référentiel tournant lié à $\vec{B_1}$**

### Q48
> [!INDICATION]
> Sans relaxation, dans R₀ le vecteur aimantation suit la même loi que le moment d'un dipôle : $d\vec{M}/dt = \gamma_p\vec{M}\wedge\vec{B_{ext}}$.

#### Solution
Sans relaxation, dans le référentiel du laboratoire R₀, le vecteur aimantation suit la loi du moment cinétique macroscopique :

$$\boxed{\left(\frac{d\vec{M}}{dt}\right)_{R_0} = \gamma_p\,\vec{M}\wedge\vec{B_{ext}}}$$

avec $\vec{B_{ext}} = B_1(\cos\omega t\,\vec{e_x} - \sin\omega t\,\vec{e_y}) + B_0\vec{e_z}$.

### Q49
> [!INDICATION]
> $\vec{B_1}$ tourne à quelle vitesse et dans quel sens dans R₀ ? Le référentiel R₁ est celui où $\vec{B_1}$ est fixe selon $\vec{e_{x_1}} = \vec{B_1}/B_1$.

#### Solution
$\vec{B_1}$ est statique selon $\vec{e_{x_1}} = \vec{B_1}/B_1 = \cos\omega t\,\vec{e_x} - \sin\omega t\,\vec{e_y}$ dans le référentiel R₁ de base $(\vec{e_{x_1}}, \vec{e_{y_1}}, \vec{e_z})$ avec $\vec{e_{y_1}} = \vec{e_z}\wedge\vec{e_{x_1}}$. R₁ tourne par rapport à R₀ autour de Oz, dans le même sens que $\vec{B_1}$ :

$$\boxed{\vec{\omega}_{R_1/R_0} = -\omega\,\vec{e_z}}$$

(axe Oz, norme $\omega$, **sens rétrograde**).

### Q50
> [!INDICATION]
> Appliquer la formule de dérivation avec changement de référentiel à $\vec{M}$, avec $\vec{\omega}_{R_1/R_0}$ de Q49.

#### Solution
Par la formule de dérivation avec changement de référentiel :

$$\left(\frac{d\vec{M}}{dt}\right)_{R_1} = \left(\frac{d\vec{M}}{dt}\right)_{R_0} - \vec{\omega}_{R_1/R_0}\wedge\vec{M} = \gamma_p\vec{M}\wedge\vec{B_{ext}} + \omega\vec{e_z}\wedge\vec{M}$$

$$\boxed{\left(\frac{d\vec{M}}{dt}\right)_{R_1} = \gamma_p\,\vec{M}\wedge\left(\vec{B_{ext}} - \frac{\omega}{\gamma_p}\vec{e_z}\right)}$$

### Q51
> [!INDICATION]
> Regrouper les termes en produit vectoriel : faire apparaître un champ effectif statique dans R₁, exprimé avec $\omega_1 = \gamma_p B_1$ et $\omega_0 = \gamma_p B_0$.

#### Solution
$$\vec{B_{eff}} = \vec{B_{ext}} - \frac{\omega}{\gamma_p}\vec{e_z} = B_1\vec{e_{x_1}} + \left(B_0 - \frac{\omega}{\gamma_p}\right)\vec{e_z}$$

$$\boxed{\vec{B_{eff}} = \frac{\omega_1}{\gamma_p}\,\vec{e_{x_1}} + \frac{\omega_0 - \omega}{\gamma_p}\,\vec{e_z}}$$

C'est un champ **statique** dans R₁, avec $\omega_1 = \gamma_p B_1$ et $\omega_0 = \gamma_p B_0$. L'équation du mouvement dans R₁ s'écrit $d\vec{M}/dt = \gamma_p\vec{M}\wedge\vec{B_{eff}}$.

### Q52
> [!INDICATION]
> Dessiner le plan $(\vec{e_{x_1}}, \vec{e_z})$ de R₁ et y placer les deux composantes de $\vec{B_{eff}}$ ; donner l'angle avec Oz.

#### Solution
Dans le plan $(\vec{e_{x_1}}, \vec{e_z})$ de R₁, $\vec{B_{eff}}$ a pour composantes $\omega_1/\gamma_p$ selon $\vec{e_{x_1}}$ et $(\omega_0 - \omega)/\gamma_p$ selon $\vec{e_z}$ ; il fait avec Oz un angle $\theta$ tel que $\tan\theta = \omega_1/(\omega_0 - \omega)$.

Schéma : dans le plan (x₁, z), vecteur $\vec{B_{eff}}$ issu de l'origine, composante horizontale $\omega_1/\gamma_p$ selon x₁, composante verticale $(\omega_0-\omega)/\gamma_p$ selon z, angle θ avec l'axe Oz.

### Q53
> [!INDICATION]
> Dans R₁, $\vec{B_{eff}}$ est statique : $\vec{M}$ précesse autour (même type de mouvement qu'en partie I.3). Donner la pulsation $\Omega = \gamma_p\|\vec{B_{eff}}\|$ et le sens.

#### Solution
Dans R₁, $\vec{M}$ **précesse autour de $\vec{B_{eff}}$** (statique), en décrivant un cône d'axe $\vec{B_{eff}}$, à la pulsation :

$$\boxed{\Omega = \gamma_p\|\vec{B_{eff}}\| = \sqrt{\omega_1^2 + (\omega_0 - \omega)^2}}$$

Le sens de précession est **rétrograde** autour de $\vec{B_{eff}}$ (car $d\vec{M}/dt = \gamma_p\vec{M}\wedge\vec{B_{eff}} = -\gamma_p\vec{B_{eff}}\wedge\vec{M}$).

### Q54
> [!INDICATION]
> À $t=0$, $\vec{M} = M_0\vec{e_z}$. Dans R₁, il précesse autour de $\vec{B_{eff}}$ (incliné) : la composante selon $\vec{B_{eff}}$ est conservée. Décrire le mouvement.

#### Solution
À $t = 0$, $\vec{M} = M_0\vec{e_z}$ (équilibre thermique sous $\vec{B_0}$). Dans R₁, en appliquant le faible champ tournant $\vec{B_1}$, $\vec{M}$ précesse autour de $\vec{B_{eff}}$, incliné de l'angle $\theta$ par rapport à Oz : la composante de $\vec{M}$ selon $\vec{B_{eff}}$ (égale à $M_0\cos\theta$) est conservée et $\vec{M}$ décrit un cône autour de $\vec{B_{eff}}$. Si $\omega = \omega_0$, $\vec{B_{eff}} = B_1\vec{e_{x_1}}$ est perpendiculaire à Oz et $\vec{M}$ peut basculer complètement dans le plan transverse.

### Q55
> [!INDICATION]
> Comparer les deux composantes de $\vec{B_{eff}}$ dans les deux cas limites $\Delta\omega \gg \omega_1$ et $\Delta\omega \ll \omega_1$ ; en déduire l'orientation de $\vec{B_{eff}}$ puis le mouvement de $\vec{M}$ (initialement selon Oz).

#### Solution
- Si $\Delta\omega = |\omega - \omega_0| \gg \omega_1$ : $\vec{B_{eff}}$ est quasiment colinéaire à Oz, donc $\vec{M}$ (initialement selon Oz) **reste pratiquement aligné avec Oz** (précession de faible amplitude, $M_\perp \sim M_0\omega_1/\Delta\omega$) ;
- si au contraire $\Delta\omega \ll \omega_1$ : $\vec{B_{eff}} \approx B_1\vec{e_{x_1}}$, perpendiculaire à Oz, donc $\vec{M}$ **bascule dans le plan $(\vec{e_{y_1}}, \vec{e_z})$** et atteint le plan transverse ($M_\perp$ maximal).

### Q56
> [!INDICATION]
> À $\omega = \omega_0$, $\vec{B_{eff}}$ est perpendiculaire à $\vec{M}(0)$ : la bascule est complète. Pourquoi parle-t-on alors de résonance ?

#### Solution
À $\omega = \omega_0$, $\vec{B_{eff}} = B_1\vec{e_{x_1}}$ est **perpendiculaire au vecteur $\vec{M}$ initial** $M_0\vec{e_z}$ : la précession autour de $\vec{B_{eff}}$ peut basculer complètement $\vec{M}$ dans le plan transverse. Le transfert d'énergie entre l'onde radiofréquence et les spins est alors **maximal** : c'est pourquoi on parle de **résonance** quand $\omega = \omega_0$.

### Q57
> [!INDICATION]
> Dans l'expression de $\vec{B_{eff}}$ (Q51), poser $\omega = \omega_0$.

#### Solution
À la résonance $\omega = \omega_0$ :

$$\boxed{\vec{B_{eff}} = B_1\,\vec{e_{x_1}} = \frac{\omega_1}{\gamma_p}\,\vec{e_{x_1}}}$$

Le champ effectif est dirigé selon $\vec{e_{x_1}}$ (perpendiculaire à Oz, fixe dans R₁).

### Q58
> [!INDICATION]
> À la résonance, la pulsation de précession dans R₁ est $\gamma_p B_1$ ; l'exprimer avec $\omega_1$.

#### Solution
Dans R₁, à la résonance, $\vec{M}$ précesse autour de $\vec{B_{eff}} = B_1\vec{e_{x_1}}$ à la vitesse angulaire :

$$\boxed{\Omega = \gamma_p B_1 = \omega_1}$$

(sens rétrograde autour de $\vec{e_{x_1}}$).

### Q59
> [!INDICATION]
> Dans R₁, à quelle vitesse tourne le second champ tournant (sens inverse) de la Q36 ? Comparer à $\omega_1$ et conclure sur son effet moyen.

#### Solution
Dans R₁, le second champ tournant (celui de sens inverse, Q36) tourne à la vitesse apparente $2\omega$ autour de Oz. Comme $2\omega \gg \omega_1$, son effet sur la précession lente de $\vec{M}$ autour de $\vec{B_{eff}}$ est **moyenné à zéro** sur une période : on le néglige (approximation du champ tournant résonant, le champ tournant contrarotatif étant très loin de la résonance dans R₁).

### Q60
> [!INDICATION]
> Avec $\vec{B_0} = B_0 f(z)\vec{e_z}$, la pulsation de Larmor dépend de z. Quelles tranches de l'échantillon sont à la résonance d'un signal monochromatique $\omega$ ?

#### Solution
Si $\vec{B_0} = B_0 f(z)\vec{e_z}$ est inhomogène, la pulsation de Larmor locale $\omega_0(z) = \gamma_p B_0 f(z)$ **dépend de la position z**. Un signal RF rigoureusement monochromatique de pulsation $\omega$ n'est à la résonance que pour la seule tranche $z$ telle que $\omega_0(z) = \omega$ : seule une tranche mince de l'échantillon basculerait. Pour exciter **tout l'échantillon** malgré l'inhomogénéité de $B_0$, le signal RF doit avoir un **spectre large** (impulsion courte), c'est-à-dire ne pas être rigoureusement monochromatique.

### Q61
> [!INDICATION]
> À la résonance, pendant le pulse, dans R₁ : $d\vec{M}/dt = \omega_1\vec{M}\wedge\vec{e_{x_1}}$ avec $\vec{M}(0) = M_0\vec{e_z}$. Résoudre (rotation autour de $\vec{e_{x_1}}$).

> [!INDICATION]
> $\vec{M}$ est orthogonal à Oz quand l'angle de rotation vaut $\pi/2$ modulo $\pi$ ; donner tous les instants et la durée minimale.

#### Solution
À la résonance, pendant le pulse, dans R₁ : $d\vec{M}/dt = \omega_1\vec{M}\wedge\vec{e_{x_1}}$ avec $\vec{M}(0) = M_0\vec{e_z}$, d'où :

$$\vec{M}(t) = M_0\left(\cos\omega_1 t\,\vec{e_z} + \sin\omega_1 t\,\vec{e_{y_1}}\right)$$

$\vec{M}$ est orthogonal au champ (dans le plan transverse) quand $\omega_1 t = \pi/2 + k\pi$ :

$$\boxed{t_{p1} = \frac{(2k+1)\pi}{2\omega_1}, \qquad k \in \mathbb{N}}$$

Durée la plus courte (impulsion à 90°) :

$$\boxed{\theta_1 = \frac{\pi}{2\omega_1}}$$

### Q62
> [!INDICATION]
> Même résolution : $\vec{M}$ est retourné quand l'angle de rotation vaut $\pi$ modulo $2\pi$.

#### Solution
$\vec{M}$ est retourné ($-M_0\vec{e_z}$) quand $\omega_1 t = \pi + 2k\pi$ :

$$\boxed{t_{q2} = \frac{(2k+1)\pi}{\omega_1}, \qquad k \in \mathbb{N}}$$

Durée la plus courte (impulsion à 180°) :

$$\boxed{\theta_2 = \frac{\pi}{\omega_1} = 2\theta_1}$$

> [!METHODE]
> Impulsions : à la résonance, dans R₁, $\vec{M}$ tourne autour de $\vec{e_{x_1}}$ à $\omega_1$ ; un pulse de durée $\theta$ fait tourner $\vec{M}$ de l'angle $\omega_1\theta$ : $\theta_1 = \pi/(2\omega_1)$ pour 90°, $\theta_2 = \pi/\omega_1$ pour 180°.

### Q63
> [!INDICATION]
> Après coupure de $\vec{B'_1}$, quel est le champ effectif dans R₁ ? Autour de quelle direction précesse $\vec{M}$, et à quelle vitesse ? Que devient ce mouvement dans R₀ ?

#### Solution
Après coupure de $\vec{B'_1}$, dans R₁ le champ effectif redevient $\vec{B_{eff}} = \dfrac{\omega_0 - \omega}{\gamma_p}\vec{e_z}$. $\vec{M}$ précesse donc autour de **Oz** à la vitesse $\omega_0 - \omega$ dans R₁ ; à la résonance ($\omega = \omega_0$), $\vec{B_{eff}} = 0$ dans R₁ : $\vec{M}$ y est **fixe**, ce qui correspond dans le laboratoire R₀ à une précession autour de Oz à la vitesse angulaire $\omega_0 = \gamma_p B_0$, dans le **sens rétrograde**.

### Q64
> [!INDICATION]
> Sans relaxation, quelles grandeurs sont conservées pendant la précession (partie I.3) ? Décrire l'évolution pour $t > \theta_i$.

#### Solution
Sans les phénomènes de relaxation, pour $t > \theta_i$ : $\vec{M}$ continue de précesser **indéfiniment** autour de Oz à $\omega_0$ dans R₀ ; $M_\perp$ et $M_z$ restent constants (mouvement périodique non amorti). Avec la relaxation (équations de Bloch), $M_\perp$ décroîtrait vers 0 avec le temps $T_2$ et $M_z$ croîtrait vers $M_0$ avec le temps $T_1$.

### Q65
> [!INDICATION]
> Après un pulse à 90°, quelles sont $M_z$ et $M_\perp$ ? Relire le document 1 (équations de Bloch) : quelle équation scalaire suit $M_\perp$ hors équilibre ?

> [!INDICATION]
> Le signal reçu est proportionnel à $dM_y/dt$ (Q71) : son enveloppe suit $M_\perp(t)$. En déduire comment mesurer $T_2$.

#### Solution
Après un pulse à 90°, $M_z = 0$ et $M_\perp = M_0$. D'après le document 1 (équations de Bloch), hors équilibre : $dM_x/dt = (\gamma_p\vec{M}\wedge\vec{B_0})_x - M_x/T_2$ (et idem selon y), donc l'enveloppe $M_\perp(t) = M_0\,e^{-t/T_2}$ décroît **exponentiellement** avec le temps caractéristique $T_2$. Le signal reçu étant proportionnel à $dM_y/dt$, son enveloppe est proportionnelle à $M_\perp(t)$ : la mesure de la constante de temps de décroissance de l'enveloppe après un pulse à 90° permet de **remonter à $T_2$**.

**III.2 — Écho de spin**

Rappel de cours : séquence pulse à 90° (durée $\theta_1$) à $t=0$, puis pulse à 180° (durée $2\theta_1$) à $t=\tau$, avec $\tau > 3T_2^* \gg \theta_1$ ; le pulse à 180° inverse les déphasages statiques (inhomogénéités de $B_0$), d'où un rephasage à $t = 2\tau$ (écho de spin).

### Q66
> [!INDICATION]
> À la fin du pulse à 90° (Q61, $k=0$), quelle est la direction de $\vec{M}$ dans R₁ ? Quelles sont ses composantes ? Est-ce la valeur d'équilibre ?

#### Solution
À $t = \theta_1$ (fin du pulse à 90°), dans R₁ : $\vec{M} = M_0\vec{e_{y_1}}$, soit $M_{x_1} = 0$, $M_{y_1} = M_0$, $M_z = 0$. **Non**, le système n'est pas à l'équilibre thermique : à l'équilibre, $\vec{M} = M_0\vec{e_z}$ et $M_\perp = 0$.

### Q67
> [!INDICATION]
> De $\theta_1$ à $\tau$, dans R₁, $\vec{M_\perp}$ précesse autour de Oz : que font les spins à cause des inhomogénéités (document 1 : déphasage en $\sim 3T_2^*$) ? Et $M_z$ (équation de Bloch, temps $T_1$) ?

#### Solution
De $t = \theta_1$ à $t = \tau$ : dans R₁, $\vec{M_\perp}$ précesse autour de Oz à $\omega_0$ ; les inhomogénéités du champ et les interactions moléculaires **déphasent** les spins, donc $M_\perp$ **décroît** (enveloppe en $e^{-t/T_2^*}$, déphasage achevé en environ $3T_2^*$). La composante longitudinale $M_z$ **croît lentement de 0 vers $M_0$** avec le temps caractéristique $T_1$ (équation de Bloch $dM_z/dt = (M_0 - M_z)/T_1$) ; sur la durée $\tau$ (de l'ordre de $T_2^*$, avec $T_2 < T_1$), $M_z$ reste faible.

### Q68
> [!INDICATION]
> Dans le laboratoire R₀, $M_y$ est la projection d'un vecteur tournant à $\omega_0$ dont l'amplitude décroît : écrire la sinusoïde amortie.

#### Solution
Dans le référentiel du laboratoire, $M_y$ est une **sinusoïde amortie** :

$$\boxed{M_y(t) = M_0\,e^{-(t-\theta_1)/T_2^*}\cos\!\big(\omega_0(t-\theta_1) + \varphi\big)}$$

oscillation à la pulsation $\omega_0$, d'enveloppe exponentielle de temps $T_2^*$.

### Q69
> [!INDICATION]
> Après le pulse à 180° (à $t=\tau$), les déphasages statiques sont inversés : les spins se rephasent-ils ou se déphasent-ils ? À quel instant a lieu le maximum ($\vec{M_\perp}$ alignés) ?

#### Solution
Pour $t > \tau + 2\theta_1$ (après le pulse à 180°) : ce pulse a retourné les composantes transverses, ce qui **inverse les déphasages** dus aux inhomogénéités statiques de $B_0$ ; les spins se **rephasent** progressivement : $M_\perp$ croît jusqu'à un **maximum à $t = 2\tau$ — l'écho de spin** — d'amplitude $M_0 e^{-2\tau/T_2}$, puis décroît à nouveau (re-déphasage). $M_z$ continue de relaxer vers $M_0$ (temps $T_1$).

> [!PIEGE]
> L'écho de spin à $t = 2\tau$ compense les déphasages **statiques** (inhomogénéités de $B_0$, réversibles) : l'enveloppe des échos mesure le vrai $T_2$ (relaxation moléculaire irréversible), pas $T_2^*$.

**III.3 — Bobines de détection**

Rappel de cours : loi de Faraday $e = -d\Phi/dt$ ; pour un solénoïde infini de $n$ spires/m parcouru par $I$, le champ intérieur est $\mu_0 n I$ (indépendant du rayon R) — par réciprocité, le couplage bobine-échantillon ne dépend donc pas de R.

### Q70
> [!INDICATION]
> La précession de $\vec{M}$ autour de Oz fait varier le flux à travers les bobines d'axe Oy : appliquer la loi de Faraday.

#### Solution
La précession de $\vec{M}$ autour de Oz fait tourner sa composante transversale $\vec{M_\perp}$ dans le plan xOy ; le **flux magnétique à travers les bobines de détection** (solénoïde d'axe Oy) varie alors au cours du temps ($\Phi \propto M_y(t)$), d'où, par la **loi de Faraday**, une fem induite $e = -d\Phi/dt \neq 0$ aux bornes des bobines.

### Q71
> [!INDICATION]
> Le signal est la fem $e = -d\Phi/dt \propto dM_y/dt$ : éliminer les propositions faisant intervenir $M_z$ ou $M_y$ directement.

> [!INDICATION]
> Avec $M_y$ sinusoïde amortie (Q68) et $\omega_0 \gg 1/T_2^*$, dériver : la fem est en $\sin$, d'amplitude $\omega_0 M_\perp$. Quelles propositions restent-elles ? Pour R, penser au champ créé par un solénoïde infini (indépendant de R).

#### Solution
Le signal reçu est la fem $e = -d\Phi/dt \propto dM_y/dt$. Avec $M_y(t) = M_0 e^{-(t-\theta_1)/T_2^*}\cos(\omega_0(t-\theta_1)+\varphi)$ et $\omega_0 \gg 1/T_2^*$ :

$$e \propto -M_0\omega_0\,e^{-(t-\theta_1)/T_2^*}\sin\!\big(\omega_0(t-\theta_1)+\varphi\big)$$

- **4 : exacte** — $e \propto dM_y/dt$ ;
- **7 : exacte** — à aimantation fixée, l'amplitude de $e$ vaut $\omega_0 M_\perp = \gamma_p B_0 M_\perp \propto B_0$ ;
- **9 : exacte** — $e \propto e^{-(t-\theta_1)/T_2^*}\sin(\omega_0(t-\theta_1))$ ;
- 1, 2, 3 : fausses (le signal ne fait intervenir ni $M_z$ ni $M_y$ directement, mais $dM_y/dt$) ;
- 5, 6 : fausses — pour un solénoïde infini, le couplage bobine-échantillon ne dépend pas du rayon R (par réciprocité, le champ créé à l'intérieur par la bobine, $\mu_0 n I$, est indépendant de R ; le flux est dominé par le voisinage de l'échantillon) ;
- 8 : fausse — la fem est en $\sin(\omega_0(t-\theta_1))$, pas en $\cos$.

$$\boxed{\text{Propositions exactes : 4, 7, 9}}$$

### Q72
> [!INDICATION]
> La courbe en traits pleins est l'enveloppe du signal : la suivre de $\theta_1$ à $2\tau$ (décroissance $T_2^*$, remontée après le pulse 180°, écho à $2\tau$). Que mesure l'enveloppe des maxima des échos ?

> [!INDICATION]
> Utiliser le document 2 : que vaut $T_2$ pour un tissu cancéreux par rapport à un tissu sain, et quel contraste en résulte ?

#### Solution
La courbe en traits pleins $Y(t)$ est l'**enveloppe du signal** (amplitude de $M_\perp$) : décroissance rapide (temps $T_2^*$, déphasage par les inhomogénéités) de $\theta_1$ à $\tau$, remontée jusqu'à l'**écho de spin à $t = 2\tau$** après le pulse à 180°, puis nouvelle décroissance. L'enveloppe des **maxima des échos** (à $2\tau, 4\tau, \ldots$) suit $M_0 e^{-t/T_2}$ : elle donne le **vrai temps de relaxation transversale $T_2$** (l'écho compense les déphasages statiques dus aux inhomogénéités de $B_0$ ; il ne reste que la relaxation moléculaire irréversible). D'après le document 2, les **tissus cancéreux ont une décroissance $T_2$ plus lente** (T₂ plus long) : leurs échos sont plus intenses à un instant donné, ce qui permet de détecter la nature cancéreuse d'un tissu (contraste en $T_2$).

## Bilan

**Méthodes à retenir** :

- **Dipôle magnétique** : $\vec{\mu} = I\vec{S}$, $E_{pot} = -\vec{\mu}\cdot\vec{B}$, $\vec{\Gamma} = \vec{\mu}\wedge\vec{B}$ ; équilibre stable parallèle à $\vec{B}$ (Q1–Q4). Analyse dimensionnelle : J/T = A·m² (Q3).
- **Boltzmann et polarisation nucléaire** : $N_+/N_- = e^{-2\mu_p B_0/kT}$, DL à l'ordre 1, $\eta_0 = \mu_p B_0/kT \approx 3{,}2\cdot10^{-6}$ à 1 T et 310 K (Q8–Q12) ; $\Delta E \approx 1{,}8\cdot10^{-7}$ eV $\ll kT \ll$ énergies de liaison → RMN non destructive (Q5–Q7).
- **Rapport gyromagnétique et Larmor** : $\gamma_e = -e/(2m_e) \approx -8{,}8\cdot10^{10}$ rad·s⁻¹·T⁻¹ (électron), $\mu_p = \gamma_p\hbar/2$ (spin 1/2) (Q13–Q16) ; fréquence de résonance $\nu = \gamma_p B_0/(2\pi) \approx 42{,}5$ MHz, $\lambda \approx 7$ m (Q17–Q18) ; précession $d\vec{\mu}/dt = \vec{\omega_0}\wedge\vec{\mu}$, $\vec{\omega_0} = -\gamma_p B_0\vec{e_z}$, invariants $\|\vec{\mu}\|$ et $\mu_z$, cône rétrograde (Q19–Q22).
- **Aimantation et relaxation** : $M_0 = N\eta_0\mu_p = N\gamma_p^2\hbar^2 B_0/(4kT) \approx 3\cdot10^{-3}$ A/m pour l'eau, champ dipolaire négligeable (Q23–Q27) ; équations de Bloch = couple magnétique + couple de relaxation $\vec{C_r}$ en $T_1$, $T_2$ (Q29).
- **Électromagnétisme** : Maxwell + ARQS, Ampère, solénoïde infini $\mu_0 n I$ (Q31–Q34) ; champ tournant $B_1 = \mu_0 n I_0$ (Q35) ; champ oscillant = 2 champs tournants d'amplitude $B_1$ (Q36) ; solénoïde épais $B = \mu_0 I_0(R_2-R_1)/a^2$, $I_0 \approx 16$ A (Q37–Q39).
- **Supraconducteur (London)** : $\vec{\nabla}\wedge\vec{j} = -\Lambda\vec{B}$ → $\Delta\vec{B} = \mu_0\Lambda\vec{B}$, $\delta = 1/\sqrt{\mu_0\Lambda} \approx 50$ nm, $\vec{B} = B_0 e^{x/\delta}\vec{e_z}$, effet Meissner (Q40–Q47).
- **RMN pulsée** : référentiel tournant $\vec{\omega}_{R_1/R_0} = -\omega\vec{e_z}$, champ effectif $\vec{B_{eff}} = \frac{\omega_1}{\gamma_p}\vec{e_{x_1}} + \frac{\omega_0-\omega}{\gamma_p}\vec{e_z}$ (Q48–Q51) ; résonance $\omega = \omega_0$ : bascule complète à $\omega_1$ dans R₁ (Q52–Q58) ; impulsions $\theta_1 = \pi/(2\omega_1)$ (90°), $\theta_2 = \pi/\omega_1$ (180°) (Q61–Q62) ; après le pulse, précession à $\omega_0$ dans R₀ (Q63–Q64) ; $T_2$ par enveloppe après pulse à 90° (Q65) ; écho de spin à $t = 2\tau$, enveloppe des échos en $e^{-t/T_2}$ (Q66–Q69) ; signal $\propto dM_y/dt$ (propositions 4, 7, 9) (Q70–Q71) ; contraste $T_2$ et tissus cancéreux (Q72).

**Pré-requis à revoir** : moment magnétique et couple d'un dipôle, théorème du moment cinétique, statistique de Boltzmann et DL, équations de Maxwell et ARQS, théorème d'Ampère et symétries, changement de référentiel et dérivation d'un vecteur, loi de Faraday et réciprocité en induction, équations différentielles du 1er ordre (relaxation exponentielle).

**Questions classiques transposables** : Q4–Q7 (énergies d'un spin dans un champ), Q11 (polarisation de Boltzmann à l'ordre 1), Q19–Q22 (précession de Larmor et invariants), Q29 (termes de relaxation), Q35–Q36 (champ tournant et décomposition), Q41–Q44 (équation de London et pénétration), Q50–Q51 (champ effectif en référentiel tournant), Q61–Q62 (durées d'impulsion), Q66–Q69 (écho de spin), Q71 (forme du signal de détection).

**Limites** : figures extraites en images non OCRisées (schémas des figures 1 à 9) ; toutes les questions ont été traitées par la méthode et les données textuelles de l'énoncé ; la formule de la Q38, dont l'extraction OCR est dégradée, a été rétablie à partir du modèle énoncé (superposition de solénoïdes infinis) — voir la revue.
