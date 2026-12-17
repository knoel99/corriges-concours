# CCINP MP — Physique 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Physique du concours CCINP, filière MP, session 2017 (MPPH008, vendredi 5 mai, 8 h – 12 h, calculatrices autorisées). Le sujet, « La physique au pays des patients », porte sur l'**imagerie par résonance magnétique nucléaire (IRM)** : comportement d'une population de dipôles magnétiques (protons de l'eau du corps humain) dans un champ magnétique permanent, statistique de Boltzmann, rapports gyromagnétiques, précession de Larmor et aimantation, production des champs magnétiques intenses (solénoïdes, champ tournant, supraconducteurs), puis RMN pulsée (référentiel tournant, impulsions à 90° et 180°, écho de spin, détection du signal).

Trois parties, **72 questions** :

- **Partie I — Comportement d'une population de dipôles dans un champ magnétique** (Q1–Q30) : moment magnétique d'une boucle de courant, positions d'équilibre dans un champ uniforme, statistique de Boltzmann et polarisation nucléaire, rapports gyromagnétiques (électron, proton), précession d'un dipôle puis de l'aimantation, équations de Bloch (documents 1 et 2 : relaxations T1, T2) ;
- **Partie II — Les champs magnétiques** (Q31–Q47, indépendante de la partie I) : équations de Maxwell et ARQS, théorème d'Ampère, solénoïde infini, champ « tournant », solénoïde épais, supraconducteurs (équation de London, effet Meissner, longueur de pénétration) ;
- **Partie III — La RMN pulsée** (Q48–Q72, indépendante de la partie II) : référentiel tournant et champ effectif, résonance, impulsions à 90° et 180°, précession après le pulse, écho de spin, bobines de détection et forme du signal reçu.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures (boucle de courant, courbes de relaxation, solénoïdes, séquence d'écho de spin, enveloppe du signal) sont des images sans texte. Toutes les questions restent traitables par la méthode et les données de l'énoncé ; les points dépendant d'une lecture graphique sont signalés (voir la revue).

## Partie I — Comportement d'une population de dipôles dans un champ magnétique

**I.1 — Dipôles magnétiques**

### Q1
#### Solution
Dans l'approximation dipolaire, la boucle circulaire de rayon R, parcourue par l'intensité algébrique I dans le sens direct autour de Oz, a pour moment magnétique :

$$\boxed{\vec{\mu} = I\,S\,\vec{e_z} = I\,\pi R^2\,\vec{e_z}}$$

Le sens est donné par la règle de la main droite : le moment est porté par l'axe de révolution, dans le sens direct du courant.

### Q2
#### Solution
Une sphère chargée en rotation autour d'un axe passant par son centre est le siège de **courants de convection** : chaque élément de charge $\delta q$, animé de la vitesse $\vec{v} = \vec{\Omega}\wedge\vec{r}$, équivaut à une boucle de courant élémentaire. Par symétrie de révolution autour de l'axe de rotation, les composantes perpendiculaires à cet axe des moments élémentaires se compensent deux à deux ; il reste un moment magnétique **colinéaire à l'axe de rotation**, de **même sens que $\vec{\Omega}$ si la charge est positive** (sens opposé si elle est négative).

### Q3
#### Solution
L'énergie potentielle et le couple d'interaction s'écrivent $E_{pot} = -\vec{\mu}\cdot\vec{B}$ et $\vec{\Gamma} = \vec{\mu}\wedge\vec{B}$, donc :

$$[\mu] = \frac{[E]}{[B]} = \frac{\mathrm{J}}{\mathrm{T}}$$

Or $1\,\mathrm{T} = 1\,\mathrm{N}/(\mathrm{A}\cdot\mathrm{m})$, d'où :

$$\frac{\mathrm{J}}{\mathrm{T}} = \frac{\mathrm{N}\cdot\mathrm{m}\cdot\mathrm{A}\cdot\mathrm{m}}{\mathrm{N}} = \mathrm{A}\cdot\mathrm{m^2}$$

L'unité J/T est donc bien homogène à un courant fois une surface (A·m²), unité usuelle du moment magnétique.

### Q4
#### Solution
$E_{pot} = -\vec{\mu}\cdot\vec{B_0} = -\mu B_0\cos\theta$, où $\theta$ est l'angle entre $\vec{\mu}$ et $\vec{B_0}$. Le couple $\vec{\mu}\wedge\vec{B_0}$ s'annule pour $\theta = 0$ et $\theta = \pi$ : ce sont les **deux positions d'équilibre**.

- $\theta = 0$ ($\vec{\mu}$ parallèle à $\vec{B_0}$, même sens) : $E_{pot} = -\mu B_0$, **équilibre stable** (minimum d'énergie) ;
- $\theta = \pi$ ($\vec{\mu}$ antiparallèle) : $E_{pot} = +\mu B_0$, équilibre instable.

### Q5
#### Solution
La différence d'énergie entre les deux configurations est :

$$\Delta E = 2\mu_p B_0 = 2\times 1{,}4\cdot10^{-26}\times 1 = 2{,}8\cdot10^{-26}\ \mathrm{J}$$

$$\boxed{\Delta E = \frac{2{,}8\cdot10^{-26}}{1{,}6\cdot10^{-19}} \approx 1{,}8\cdot10^{-7}\ \mathrm{eV}}$$

(ordre de grandeur $10^{-7}$ eV).

### Q6
#### Solution
À $T = 37\,^{\circ}\mathrm{C} = 310$ K :

$$kT = 1{,}4\cdot10^{-23}\times 310 \approx 4{,}3\cdot10^{-21}\ \mathrm{J}$$

soit $kT \approx 2{,}7\cdot10^{-2}$ eV. Ainsi :

$$\frac{\Delta E}{kT} = \frac{2{,}8\cdot10^{-26}}{4{,}3\cdot10^{-21}} \approx 6{,}5\cdot10^{-6} \ll 1$$

L'énergie de la transition RMN est **très inférieure à l'énergie thermique** à 37 °C.

### Q7
#### Solution
On a $\Delta E \approx 1{,}8\cdot10^{-7}$ eV, à comparer à l'énergie de liaison covalente O–H (≈ 5 eV) et à l'énergie d'ionisation (13,6 eV) :

$$\Delta E \ll 5\ \mathrm{eV} \ll 13{,}6\ \mathrm{eV}$$

Faire passer le proton d'un état d'équilibre à l'autre demande une énergie très inférieure aux énergies de liaison : **aucune liaison chimique n'est rompue**. La RMN est une méthode **non destructive**, utilisable *in vivo* en imagerie médicale.

### Q8
#### Solution
Statistique de Boltzmann : la probabilité pour un dipôle d'occuper un état d'énergie E est, à un facteur multiplicatif près (fonction de partition) :

$$\boxed{p(E) \propto \exp\!\left(-\frac{E}{kT}\right)}$$

### Q9
#### Solution
L'état de plus grande énergie est l'état antiparallèle ($E_+ = +\mu_p B_0$), celui de plus petite énergie l'état parallèle ($E_- = -\mu_p B_0$). Donc :

$$\frac{N_+}{N_-} = \exp\!\left(-\frac{E_+ - E_-}{kT}\right) = \exp\!\left(-\frac{2\mu_p B_0}{kT}\right)$$

Le développement limité à l'ordre 1 donne :

$$\boxed{\frac{N_+}{N_-} \approx 1 - \frac{2\mu_p B_0}{kT} \approx 1 - 6{,}5\cdot10^{-6}}$$

### Q10
#### Solution
Comme $N_+/N_- < 1$, la population la plus nombreuse est $N_-$ : les dipôles **parallèles à $\vec{B_0}$ (même sens)**, c'est-à-dire dans l'état de plus basse énergie $-\mu_p B_0$.

### Q11
#### Solution
$$\eta = \frac{N_- - N_+}{N_- + N_+} = \frac{1 - N_+/N_-}{1 + N_+/N_-}$$

Avec $N_+/N_- \approx 1 - 2\mu B_0/(kT)$ à l'ordre 1, il vient :

$$\boxed{\eta = \eta_0 = \frac{\mu B_0}{kT}}$$

(pour le proton, $\mu = \mu_p$).

### Q12
#### Solution
$$\eta_0 = \frac{\mu_p B_0}{kT} = \frac{1{,}4\cdot10^{-26}\times 1}{4{,}3\cdot10^{-21}}$$

$$\boxed{\eta_0 \approx 3{,}2\cdot10^{-6}}$$

**Commentaire** : la polarisation nucléaire est extrêmement faible (quelques ppm), ce qui traduit $\Delta E \ll kT$ ; l'aimantation résultante est très petite mais non nulle, et reste mesurable avec des instruments sensibles.

**I.2 — Rapports gyromagnétiques**

### Q13
#### Solution
La période de révolution de l'électron est $T = 2\pi r_B/v$. La charge $-e$ tournant dans le sens direct équivaut à un courant algébrique $I = -e/T = -ev/(2\pi r_B)$ (négatif car la charge est négative). D'où :

$$\boxed{\vec{\mu_e} = I\,\pi r_B^2\,\vec{e_z} = -\frac{e\,v\,r_B}{2}\,\vec{e_z}}$$

Le moment magnétique de l'électron est **opposé** à $\vec{e_z}$.

### Q14
#### Solution
$$\vec{\sigma_O} = \vec{r}\wedge m_e\vec{v} = r_B\,\vec{e_r}\wedge m_e v\,\vec{t}$$

$$\boxed{\vec{\sigma_O} = m_e\,v\,r_B\,\vec{e_z}}$$

### Q15
#### Solution
$$\gamma_e = \frac{\mu_e}{\sigma_e} = -\frac{e}{2m_e}$$

(rapport vectoriel négatif, car $\vec{\mu_e}$ et $\vec{\sigma_O}$ sont de sens opposés pour une charge négative). En valeur absolue :

$$\boxed{|\gamma_e| = \frac{e}{2m_e} = \frac{1{,}6\cdot10^{-19}}{2\times 9{,}1\cdot10^{-31}} \approx 8{,}8\cdot10^{10}\ \mathrm{rad\cdot s^{-1}\cdot T^{-1}}}$$

### Q16
#### Solution
Pour le proton, $\mu_p = \gamma_p\,\sigma_z$ avec $\sigma_z = \hbar/2$ (spin 1/2) :

$$
\mu_p = \gamma_p\frac{\hbar}{2} = 2{,}67\cdot10^{8}\times\frac{1{,}05\cdot10^{-34}}{2} = 1{,}40\cdot10^{-26}\ \mathrm{J\cdot T^{-1}}$$

**Oui** : la valeur calculée est conforme au moment magnétique du proton donné dans les données, $\mu_p = 1{,}4\cdot10^{-26}$ J·T⁻¹.

### Q17
#### Solution
L'écart entre les deux niveaux est $\Delta E = 2\mu_p B_0 = \gamma_p\hbar B_0$. Le photon de transition vérifie $h\nu = \Delta E$, donc :

$$\boxed{\nu = \frac{\gamma_p B_0}{2\pi}}$$

(de pulsation $\omega_0 = \gamma_p B_0$, pulsation de Larmor).

### Q18
#### Solution
Pour $B_0 = 1$ T :

$$\nu = \frac{2{,}67\cdot10^{8}}{2\pi} \approx 4{,}25\cdot10^{7}\ \mathrm{Hz}$$

$$\boxed{\nu \approx 42{,}5\ \mathrm{MHz}, \qquad \lambda = \frac{c}{\nu} = \frac{3{,}0\cdot10^{8}}{4{,}25\cdot10^{7}} \approx 7\ \mathrm{m}}$$

Ondes métriques du domaine des radiofréquences (bande VHF).

**I.3 — Précession d'un dipôle**

### Q19
#### Solution
Le théorème du moment cinétique appliqué au dipôle donne $d\vec{\sigma}/dt = \vec{\Gamma} = \vec{\mu}\wedge\vec{B_0}$, et comme $\vec{\mu} = \gamma_p\vec{\sigma}$ :

$$\frac{d\vec{\mu}}{dt} = \gamma_p\,\vec{\mu}\wedge\vec{B_0} = -\gamma_p\,\vec{B_0}\wedge\vec{\mu}$$

$$\boxed{\frac{d\vec{\mu}}{dt} = \vec{\omega_0}\wedge\vec{\mu}, \qquad \vec{\omega_0} = -\gamma_p B_0\,\vec{e_z}}$$

### Q20
#### Solution
- Norme : $\dfrac{d(\mu^2)}{dt} = 2\vec{\mu}\cdot\dfrac{d\vec{\mu}}{dt} = 2\vec{\mu}\cdot(\vec{\omega_0}\wedge\vec{\mu}) = 0$, donc $\|\vec{\mu}\|$ est conservée.
- Projection sur Oz : $\dfrac{d\mu_z}{dt} = (\vec{\omega_0}\wedge\vec{\mu})\cdot\vec{e_z} = 0$ car $\vec{\omega_0}$ est colinéaire à $\vec{e_z}$ ; donc $\mu_z = \mu\cos\alpha$ est aussi conservée.

### Q21
#### Solution
La projection de $\vec{\mu}$ dans le plan $(xOy)$ orthogonal à $\vec{B_0}$ décrit un **cercle de rayon $\mu\sin\alpha$**, parcouru à vitesse angulaire constante :

$$\boxed{\|\vec{\omega_0}\| = \omega_0 = \gamma_p B_0}$$

(mouvement circulaire uniforme).

### Q22
#### Solution
Le vecteur $\vec{\mu}$ décrit un **cône de révolution d'axe Oz et de demi-angle au sommet $\alpha$**, parcouru à la vitesse angulaire $\omega_0 = \gamma_p B_0$. Comme $\vec{\omega_0} = -\gamma_p B_0\vec{e_z}$, la précession est **rétrograde** (sens des aiguilles d'une montre vu de $+Oz$).

Schéma : cône d'axe Oz, de sommet O, dans lequel tourne le vecteur $\vec{\mu}$ incliné de $\alpha$ sur Oz, dans le sens rétrograde.

**I.4 — Précession de l'aimantation**

### Q23
#### Solution
À l'équilibre thermique, $N_- > N_+$ (Q10) : les moments parallèles à $\vec{B_0}$ dominent, donc :

$$\boxed{\vec{M_0} = M_0\,\vec{e_z} \quad (M_0 > 0)}$$

l'aimantation d'équilibre est **colinéaire à $\vec{B_0}$, même sens**.

### Q24
#### Solution
Seuls les $(N_- - N_+)$ dipôles excédentaires contribuent à la somme :

$$\boxed{M_0 = (N_- - N_+)\,\mu_p = N\,\eta\,\mu_p}$$

### Q25
#### Solution
Avec $\eta_0 = \mu_p B_0/(kT)$ (Q11) et $\mu_p = \gamma_p\hbar/2$ (Q16) :

$$M_0 = N\mu_p\,\frac{\mu_p B_0}{kT} = \frac{N\mu_p^2 B_0}{kT}$$

$$\boxed{M_0 = \frac{N\gamma_p^2\hbar^2 B_0}{4kT}}$$

### Q26
#### Solution
Masse volumique de l'eau $\rho = 1{,}0$ g/cm³ $= 10^3$ kg/m³, masse molaire $M = 18$ g/mol. Nombre de molécules d'eau par m³ : $\rho N_A/M$ ; chaque molécule H₂O apporte 2 noyaux d'hydrogène :

$$N = \frac{2\rho N_A}{M} = \frac{2\times 10^3\times 6{,}0\cdot10^{23}}{18\cdot10^{-3}}$$

$$\boxed{N \approx 6{,}7\cdot10^{28}\ \mathrm{m^{-3}}}$$

### Q27
#### Solution
D'après Q25, $M_0 = N\mu_p\eta_0 = N\mu_p^2 B_0/(kT)$ :

$$M_0 = \frac{6{,}7\cdot10^{28}\times(1{,}4\cdot10^{-26})^2\times 1}{4{,}3\cdot10^{-21}} \approx 3{,}0\cdot10^{-3}\ \mathrm{A/m}$$

Pour le dipôle global de l'unité de volume (moment $M_0$), sur son axe à $r = 1$ m ($\theta = 0$) :

$$B = \frac{\mu_0\,2M_0}{4\pi r^3} = 2\cdot10^{-7}\times 2\times 3{,}0\cdot10^{-3}$$

$$\boxed{B \approx 6\cdot10^{-10}\ \mathrm{T} \ll B_0 = 1\ \mathrm{T}}$$

(rapport $\approx 6\cdot10^{-10}$ ; pour un échantillon de volume V, le moment vaut $M_0 V$ et le champ est multiplié par V : il reste négligeable). **Le champ créé par l'aimantation est négligeable devant $B_0$.**

### Q28
#### Solution
En présence du seul $\vec{B_0}$, l'aimantation d'équilibre $\vec{M_0}$ est colinéaire à Oz : sa composante transversale est nulle et le champ qu'elle crée est négligeable (Q27) — aucun signal détectable sur Oz. Pour obtenir un signal, il faut basculer $\vec{M}$ hors de Oz afin de créer une **composante transversale $\vec{M_\perp}$**, qui précesse à $\omega_0$ autour de Oz et induit une fem dans les bobines de détection : c'est le rôle du **champ perturbateur radiofréquence**.

### Q29
#### Solution
Les équations de Bloch s'écrivent $d\vec{M}/dt = \gamma_p\vec{M}\wedge\vec{B_0} + \vec{C_r}(O)$, où le couple de relaxation vaut :

$$\boxed{\vec{C_r}(O) = -\frac{M_x}{T_2}\,\vec{e_x} - \frac{M_y}{T_2}\,\vec{e_y} + \frac{M_0 - M_z}{T_1}\,\vec{e_z}}$$

C'est un **couple de rappel** (type frottement) qui ramène $\vec{M}$ vers sa valeur d'équilibre $\vec{M_0} = M_0\vec{e_z}$ : composantes transversales nulles à l'équilibre (relaxation en $T_2$), composante longitudinale ramenée à $M_0$ (relaxation en $T_1$).

### Q30
#### Solution
Le domaine des **radiofréquences** s'étend typiquement de quelques kHz à 300 MHz (ondes radioélectriques). La fréquence trouvée en Q18, $\nu \approx 42{,}5$ MHz, appartient bien à ce domaine (bande VHF) : **oui, c'est conforme**.

## Partie II — Les champs magnétiques

**II.1 — Création d'un champ $\vec{B_1}$ « tournant »**

### Q31
#### Solution
Équations de Maxwell dans le vide :

$$\vec{\nabla}\cdot\vec{E} = \frac{\rho}{\varepsilon_0}, \qquad \vec{\nabla}\cdot\vec{B} = 0$$

$$\vec{\nabla}\wedge\vec{E} = -\frac{\partial\vec{B}}{\partial t}, \qquad \vec{\nabla}\wedge\vec{B} = \mu_0\vec{j} + \mu_0\varepsilon_0\frac{\partial\vec{E}}{\partial t}$$

En **régime quasi-stationnaire (ARQS)**, on néglige le courant de déplacement $\mu_0\varepsilon_0\,\partial\vec{E}/\partial t$ :

$$\boxed{\vec{\nabla}\wedge\vec{B} = \mu_0\vec{j}}$$

(les trois autres équations sont inchangées).

### Q32
#### Solution
**Théorème d'Ampère** : la circulation de $\vec{B}$ le long d'un contour fermé orienté C vaut $\mu_0$ fois la somme algébrique des intensités enlacées :

$$\boxed{\oint_C \vec{B}\cdot d\vec{l} = \mu_0\,I_{\text{enlacé}}}$$

### Q33
#### Solution
Par invariance par translation le long de Δ et par rotation autour de Δ, le champ s'écrit $\vec{B}(M) = B(r)\,\vec{u_\Delta}$ (tout plan contenant l'axe est plan d'antisymétrie des courants orthoradiaux, ce qui annule la composante orthoradiale). Le théorème d'Ampère sur un rectangle dont un côté de longueur L est à l'intérieur du solénoïde et l'autre à l'extérieur donne :

$$(B_{int} - B_{ext})\,L = \mu_0\,n I\,L$$

La conservation du flux ($\vec{\nabla}\cdot\vec{B} = 0$) et $B \to 0$ à l'infini imposent $B_{ext} = 0$. Le solénoïde infini sépare donc l'espace en **deux zones de champ uniforme** : à l'intérieur $B_{int} = \mu_0 n I$, à l'extérieur $B_{ext} = 0$.

### Q34
#### Solution
Avec l'orientation du courant prise dans le sens direct autour de $\vec{u_\Delta}$ :

$$\boxed{\vec{B}_{int} = \mu_0\,n\,I\,\vec{u_\Delta}}$$

(champ extérieur nul).

### Q35
#### Solution
Dans la zone commune aux deux solénoïdes, $\vec{B} = \mu_0 n I_x\,\vec{e_x} + \mu_0 n I_y\,\vec{e_y}$. Pour $\alpha = \pi/2$ : $I_y = I_0\cos(\Omega t + \pi/2) = -I_0\sin\Omega t$, donc :

$$\vec{B_1} = \mu_0 n I_0\left(\cos\Omega t\,\vec{e_x} - \sin\Omega t\,\vec{e_y}\right)$$

$$\boxed{\vec{B_1} = B_1\,\vec{u}, \qquad B_1 = \mu_0 n I_0, \qquad \vec{u} = \cos\Omega t\,\vec{e_x} - \sin\Omega t\,\vec{e_y}}$$

La norme $B_1$ est **constante** et le vecteur unitaire $\vec{u}$ tourne dans le plan xOy à la vitesse angulaire $\omega = \Omega$ (sens rétrograde, de $\vec{e_x}$ vers $-\vec{e_y}$) : c'est un **champ tournant**.

### Q36
#### Solution
En décomposant $2\cos\omega t = (e^{i\omega t} + e^{-i\omega t})$ :

$$\vec{B'_1} = 2B_1\cos\omega t\,\vec{e_x} = B_1\left(\cos\omega t\,\vec{e_x} + \sin\omega t\,\vec{e_y}\right) + B_1\left(\cos\omega t\,\vec{e_x} - \sin\omega t\,\vec{e_y}\right)$$

$$\boxed{\vec{B'_1} = \vec{B_+} + \vec{B_-}}$$

somme de **deux champs tournants de même amplitude $B_1$**, tournant à la même vitesse $\omega$ en **sens opposés**.

**II.2 — Création d'un champ permanent intense $\vec{B_0}$**

### Q37
#### Solution
Le courant $I_0$ est uniformément réparti sur la section carrée $a^2$ de chaque fil ; pour $R_1 < r < R_2$, en coordonnées cylindriques d'axe Oz :

$$\boxed{\vec{j} = \frac{I_0}{a^2}\,\vec{u_\theta}}$$

### Q38
#### Solution
Le solénoïde épais est modélisé comme la superposition de solénoïdes infinis coaxiaux, de rayons $r$ parcourant $[R_1, R_2]$. Une coquille d'épaisseur $dr$ contient $dn = dr/a^2$ spires par unité de longueur (sections carrées $a\times a$ jointives), parcourues chacune par $i = j\,a^2 = I_0$ ; chaque solénoïde élémentaire crée un champ uniforme $\mu_0\,dn\,i$ (indépendant du rayon). Sur l'axe :

$$B = \int_{R_1}^{R_2} \mu_0\,j\,dr = \mu_0\,j\,(R_2 - R_1)$$

$$\boxed{B = \mu_0\,\frac{I_0}{a^2}\,(R_2 - R_1)}$$

### Q39
#### Solution
$$I_0 = \frac{B\,a^2}{\mu_0(R_2 - R_1)} = \frac{1\times(1{,}0\cdot10^{-3})^2}{4\pi\cdot10^{-7}\times(0{,}25 - 0{,}20)}$$

$$\boxed{I_0 = \frac{10^{-6}}{6{,}28\cdot10^{-8}} \approx 16\ \mathrm{A}}$$

### Q40
#### Solution
La loi constitutive est $\vec{\nabla}\wedge\vec{j} = -\Lambda\vec{B}$, donc :

$$[\Lambda] = \frac{[\vec{\nabla}\wedge\vec{j}]}{[B]} = \frac{\mathrm{A/m^3}}{\mathrm{T}} = \frac{\mathrm{A}}{\mathrm{T}\cdot\mathrm{m^3}}$$

$$\boxed{[\Lambda] = \frac{\mathrm{A}}{\mathrm{T}\cdot\mathrm{m^3}} = \frac{1}{\mu_0\,\mathrm{m^2}} = (\mathrm{H}\cdot\mathrm{m})^{-1}}$$

### Q41
#### Solution
En régime permanent dans le matériau ($\mu_0$, $\varepsilon_0$) : $\vec{\nabla}\wedge\vec{B} = \mu_0\vec{j}$. En passant au rotationnel et avec $\vec{\nabla}\wedge\vec{j} = -\Lambda\vec{B}$ :

$$\vec{\nabla}\wedge(\vec{\nabla}\wedge\vec{B}) = \mu_0\vec{\nabla}\wedge\vec{j} = -\mu_0\Lambda\vec{B}$$

Comme $\vec{\nabla}\wedge(\vec{\nabla}\wedge\vec{B}) = \vec{\nabla}(\vec{\nabla}\cdot\vec{B}) - \Delta\vec{B} = -\Delta\vec{B}$ (car $\vec{\nabla}\cdot\vec{B} = 0$) :

$$\boxed{\Delta\vec{B} = \mu_0\Lambda\,\vec{B}} \qquad \text{soit} \qquad \Delta\vec{B} - \mu_0\Lambda\,\vec{B} = \vec{0}$$

### Q42
#### Solution
L'équation s'écrit $\Delta\vec{B} = \vec{B}/\delta^2$ avec :

$$\boxed{\delta = \frac{1}{\sqrt{\mu_0\Lambda}}}$$

grandeur homogène à une **longueur** (longueur de pénétration du champ dans le supraconducteur).

### Q43
#### Solution
Par invariance par translation selon y et z, $\vec{B}$ ne dépend que de x. La relation $\vec{\nabla}\cdot\vec{B} = 0$ donne $dB_x/dx = 0$, soit $B_x$ constante ; comme le champ est expulsé au fond du supraconducteur ($x \to -\infty$), $B_x = 0$. D'où :

$$\boxed{\vec{B}(M) = B_x(x)\vec{e_x} + B_y(x)\vec{e_y} + B_z(x)\vec{e_z} \quad \text{avec} \quad B_x = 0}$$

### Q44
#### Solution
Chaque composante $B_i(x)$ vérifie $d^2B_i/dx^2 = B_i/\delta^2$. La solution décroissante pour $x \to -\infty$, continue en $x = 0$ (modélisation volumique, sans discontinuité) avec $\vec{B}(0) = B_0\vec{e_z}$, est :

$$\boxed{\vec{B}(M) = B_0\,e^{x/\delta}\,\vec{e_z} \qquad (x < 0)}$$

(les composantes $B_y$ sont nulles).

### Q45
#### Solution
Par $\vec{j} = \vec{\nabla}\wedge\vec{B}/\mu_0$ :

$$\vec{\nabla}\wedge\vec{B} = -\frac{dB_z}{dx}\,\vec{e_y} = -\frac{B_0}{\delta}\,e^{x/\delta}\,\vec{e_y}$$

$$\boxed{\vec{j}(M) = -\frac{B_0}{\mu_0\delta}\,e^{x/\delta}\,\vec{e_y} \qquad (x < 0)}$$

(courant volumique selon $-\vec{e_y}$, concentré en surface sur quelques $\delta$).

### Q46
#### Solution
$\delta \approx 5\cdot10^{-8}$ m = 50 nm : le champ ne pénètre que sur quelques dizaines de nanomètres, épaisseur **très inférieure aux dimensions macroscopiques** du supraconducteur. Le champ est quasiment totalement expulsé du volume supraconducteur : c'est l'**effet Meissner**.

### Q47
#### Solution
Allure de $B_z(r)$ (cylindre creux supraconducteur d'épaisseur 100δ, champ $B_0\vec{e_z}$ dans le creux intérieur, $L \gg R \gg 100\delta$) :

- pour $r < R$ (creux) : $B_z = B_0$ (plateau) ;
- dans l'épaisseur supraconductrice ($R < r < R + 100\delta$) : décroissance **exponentielle** $B_z \approx B_0\,e^{-(r-R)/\delta}$, quasiment nulle au bout de quelques $\delta$ ;
- pour $r > R + 100\delta$ : $B_z \approx 0$ (à $100\delta$, $e^{-100} \approx 0$).

## Partie III — La RMN pulsée

**III.1 — Étude dans le référentiel tournant lié à $\vec{B_1}$**

### Q48
#### Solution
Sans relaxation, dans le référentiel du laboratoire R₀, le vecteur aimantation suit la loi du moment cinétique macroscopique :

$$\boxed{\left(\frac{d\vec{M}}{dt}\right)_{R_0} = \gamma_p\,\vec{M}\wedge\vec{B_{ext}}}$$

avec $\vec{B_{ext}} = B_1(\cos\omega t\,\vec{e_x} - \sin\omega t\,\vec{e_y}) + B_0\vec{e_z}$.

### Q49
#### Solution
$\vec{B_1}$ est statique selon $\vec{e_{x_1}} = \vec{B_1}/B_1 = \cos\omega t\,\vec{e_x} - \sin\omega t\,\vec{e_y}$ dans le référentiel R₁ de base $(\vec{e_{x_1}}, \vec{e_{y_1}}, \vec{e_z})$ avec $\vec{e_{y_1}} = \vec{e_z}\wedge\vec{e_{x_1}}$. R₁ tourne par rapport à R₀ autour de Oz, dans le même sens que $\vec{B_1}$ :

$$\boxed{\vec{\omega}_{R_1/R_0} = -\omega\,\vec{e_z}}$$

(axe Oz, norme $\omega$, **sens rétrograde**).

### Q50
#### Solution
Par la formule de dérivation avec changement de référentiel :

$$\left(\frac{d\vec{M}}{dt}\right)_{R_1} = \left(\frac{d\vec{M}}{dt}\right)_{R_0} - \vec{\omega}_{R_1/R_0}\wedge\vec{M} = \gamma_p\vec{M}\wedge\vec{B_{ext}} + \omega\vec{e_z}\wedge\vec{M}$$

$$\boxed{\left(\frac{d\vec{M}}{dt}\right)_{R_1} = \gamma_p\,\vec{M}\wedge\left(\vec{B_{ext}} - \frac{\omega}{\gamma_p}\vec{e_z}\right)}$$

### Q51
#### Solution
$$\vec{B_{eff}} = \vec{B_{ext}} - \frac{\omega}{\gamma_p}\vec{e_z} = B_1\vec{e_{x_1}} + \left(B_0 - \frac{\omega}{\gamma_p}\right)\vec{e_z}$$

$$\boxed{\vec{B_{eff}} = \frac{\omega_1}{\gamma_p}\,\vec{e_{x_1}} + \frac{\omega_0 - \omega}{\gamma_p}\,\vec{e_z}}$$

C'est un champ **statique** dans R₁, avec $\omega_1 = \gamma_p B_1$ et $\omega_0 = \gamma_p B_0$. L'équation du mouvement dans R₁ s'écrit $d\vec{M}/dt = \gamma_p\vec{M}\wedge\vec{B_{eff}}$.

### Q52
#### Solution
Dans le plan $(\vec{e_{x_1}}, \vec{e_z})$ de R₁, $\vec{B_{eff}}$ a pour composantes $\omega_1/\gamma_p$ selon $\vec{e_{x_1}}$ et $(\omega_0 - \omega)/\gamma_p$ selon $\vec{e_z}$ ; il fait avec Oz un angle $\theta$ tel que $\tan\theta = \omega_1/(\omega_0 - \omega)$.

Schéma : dans le plan (x₁, z), vecteur $\vec{B_{eff}}$ issu de l'origine, composante horizontale $\omega_1/\gamma_p$ selon x₁, composante verticale $(\omega_0-\omega)/\gamma_p$ selon z, angle θ avec l'axe Oz.

### Q53
#### Solution
Dans R₁, $\vec{M}$ **précesse autour de $\vec{B_{eff}}$** (statique), en décrivant un cône d'axe $\vec{B_{eff}}$, à la pulsation :

$$\boxed{\Omega = \gamma_p\|\vec{B_{eff}}\| = \sqrt{\omega_1^2 + (\omega_0 - \omega)^2}}$$

Le sens de précession est **rétrograde** autour de $\vec{B_{eff}}$ (car $d\vec{M}/dt = \gamma_p\vec{M}\wedge\vec{B_{eff}} = -\gamma_p\vec{B_{eff}}\wedge\vec{M}$).

### Q54
#### Solution
À $t = 0$, $\vec{M} = M_0\vec{e_z}$ (équilibre thermique sous $\vec{B_0}$). Dans R₁, en appliquant le faible champ tournant $\vec{B_1}$, $\vec{M}$ précesse autour de $\vec{B_{eff}}$, incliné de l'angle $\theta$ par rapport à Oz : la composante de $\vec{M}$ selon $\vec{B_{eff}}$ (égale à $M_0\cos\theta$) est conservée et $\vec{M}$ décrit un cône autour de $\vec{B_{eff}}$. Si $\omega = \omega_0$, $\vec{B_{eff}} = B_1\vec{e_{x_1}}$ est perpendiculaire à Oz et $\vec{M}$ peut basculer complètement dans le plan transverse.

### Q55
#### Solution
- Si $\Delta\omega = |\omega - \omega_0| \gg \omega_1$ : $\vec{B_{eff}}$ est quasiment colinéaire à Oz, donc $\vec{M}$ (initialement selon Oz) **reste pratiquement aligné avec Oz** (précession de faible amplitude, $M_\perp \sim M_0\omega_1/\Delta\omega$) ;
- si au contraire $\Delta\omega \ll \omega_1$ : $\vec{B_{eff}} \approx B_1\vec{e_{x_1}}$, perpendiculaire à Oz, donc $\vec{M}$ **bascule dans le plan $(\vec{e_{y_1}}, \vec{e_z})$** et atteint le plan transverse ($M_\perp$ maximal).

### Q56
#### Solution
À $\omega = \omega_0$, $\vec{B_{eff}} = B_1\vec{e_{x_1}}$ est **perpendiculaire au vecteur $\vec{M}$ initial** $M_0\vec{e_z}$ : la précession autour de $\vec{B_{eff}}$ peut basculer complètement $\vec{M}$ dans le plan transverse. Le transfert d'énergie entre l'onde radiofréquence et les spins est alors **maximal** : c'est pourquoi on parle de **résonance** quand $\omega = \omega_0$.

### Q57
#### Solution
À la résonance $\omega = \omega_0$ :

$$\boxed{\vec{B_{eff}} = B_1\,\vec{e_{x_1}} = \frac{\omega_1}{\gamma_p}\,\vec{e_{x_1}}}$$

Le champ effectif est dirigé selon $\vec{e_{x_1}}$ (perpendiculaire à Oz, fixe dans R₁).

### Q58
#### Solution
Dans R₁, à la résonance, $\vec{M}$ précesse autour de $\vec{B_{eff}} = B_1\vec{e_{x_1}}$ à la vitesse angulaire :

$$\boxed{\Omega = \gamma_p B_1 = \omega_1}$$

(sens rétrograde autour de $\vec{e_{x_1}}$).

### Q59
#### Solution
Dans R₁, le second champ tournant (celui de sens inverse, Q36) tourne à la vitesse apparente $2\omega$ autour de Oz. Comme $2\omega \gg \omega_1$, son effet sur la précession lente de $\vec{M}$ autour de $\vec{B_{eff}}$ est **moyenné à zéro** sur une période : on le néglige (approximation du champ tournant résonant, le champ tournant contrarotatif étant très loin de la résonance dans R₁).

### Q60
#### Solution
Si $\vec{B_0} = B_0 f(z)\vec{e_z}$ est inhomogène, la pulsation de Larmor locale $\omega_0(z) = \gamma_p B_0 f(z)$ **dépend de la position z**. Un signal RF rigoureusement monochromatique de pulsation $\omega$ n'est à la résonance que pour la seule tranche $z$ telle que $\omega_0(z) = \omega$ : seule une tranche mince de l'échantillon basculerait. Pour exciter **tout l'échantillon** malgré l'inhomogénéité de $B_0$, le signal RF doit avoir un **spectre large** (impulsion courte), c'est-à-dire ne pas être rigoureusement monochromatique.

### Q61
#### Solution
À la résonance, pendant le pulse, dans R₁ : $d\vec{M}/dt = \omega_1\vec{M}\wedge\vec{e_{x_1}}$ avec $\vec{M}(0) = M_0\vec{e_z}$, d'où :

$$\vec{M}(t) = M_0\left(\cos\omega_1 t\,\vec{e_z} + \sin\omega_1 t\,\vec{e_{y_1}}\right)$$

$\vec{M}$ est orthogonal au champ (dans le plan transverse) quand $\omega_1 t = \pi/2 + k\pi$ :

$$\boxed{t_{p1} = \frac{(2k+1)\pi}{2\omega_1}, \qquad k \in \mathbb{N}}$$

Durée la plus courte (impulsion à 90°) :

$$\boxed{\theta_1 = \frac{\pi}{2\omega_1}}$$

### Q62
#### Solution
$\vec{M}$ est retourné ($-M_0\vec{e_z}$) quand $\omega_1 t = \pi + 2k\pi$ :

$$\boxed{t_{q2} = \frac{(2k+1)\pi}{\omega_1}, \qquad k \in \mathbb{N}}$$

Durée la plus courte (impulsion à 180°) :

$$\boxed{\theta_2 = \frac{\pi}{\omega_1} = 2\theta_1}$$

### Q63
#### Solution
Après coupure de $\vec{B'_1}$, dans R₁ le champ effectif redevient $\vec{B_{eff}} = \dfrac{\omega_0 - \omega}{\gamma_p}\vec{e_z}$. $\vec{M}$ précesse donc autour de **Oz** à la vitesse $\omega_0 - \omega$ dans R₁ ; à la résonance ($\omega = \omega_0$), $\vec{B_{eff}} = 0$ dans R₁ : $\vec{M}$ y est **fixe**, ce qui correspond dans le laboratoire R₀ à une précession autour de Oz à la vitesse angulaire $\omega_0 = \gamma_p B_0$, dans le **sens rétrograde**.

### Q64
#### Solution
Sans les phénomènes de relaxation, pour $t > \theta_i$ : $\vec{M}$ continue de précesser **indéfiniment** autour de Oz à $\omega_0$ dans R₀ ; $M_\perp$ et $M_z$ restent constants (mouvement périodique non amorti). Avec la relaxation (équations de Bloch), $M_\perp$ décroîtrait vers 0 avec le temps $T_2$ et $M_z$ croîtrait vers $M_0$ avec le temps $T_1$.

### Q65
#### Solution
Après un pulse à 90°, $M_z = 0$ et $M_\perp = M_0$. D'après le document 1 (équations de Bloch), hors équilibre : $dM_x/dt = (\gamma_p\vec{M}\wedge\vec{B_0})_x - M_x/T_2$ (et idem selon y), donc l'enveloppe $M_\perp(t) = M_0\,e^{-t/T_2}$ décroît **exponentiellement** avec le temps caractéristique $T_2$. Le signal reçu étant proportionnel à $dM_y/dt$, son enveloppe est proportionnelle à $M_\perp(t)$ : la mesure de la constante de temps de décroissance de l'enveloppe après un pulse à 90° permet de **remonter à $T_2$**.

**III.2 — Écho de spin**

### Q66
#### Solution
À $t = \theta_1$ (fin du pulse à 90°), dans R₁ : $\vec{M} = M_0\vec{e_{y_1}}$, soit $M_{x_1} = 0$, $M_{y_1} = M_0$, $M_z = 0$. **Non**, le système n'est pas à l'équilibre thermique : à l'équilibre, $\vec{M} = M_0\vec{e_z}$ et $M_\perp = 0$.

### Q67
#### Solution
De $t = \theta_1$ à $t = \tau$ : dans R₁, $\vec{M_\perp}$ précesse autour de Oz à $\omega_0$ ; les inhomogénéités du champ et les interactions moléculaires **déphasent** les spins, donc $M_\perp$ **décroît** (enveloppe en $e^{-t/T_2^*}$, déphasage achevé en environ $3T_2^*$). La composante longitudinale $M_z$ **croît lentement de 0 vers $M_0$** avec le temps caractéristique $T_1$ (équation de Bloch $dM_z/dt = (M_0 - M_z)/T_1$) ; sur la durée $\tau$ (de l'ordre de $T_2^*$, avec $T_2 < T_1$), $M_z$ reste faible.

### Q68
#### Solution
Dans le référentiel du laboratoire, $M_y$ est une **sinusoïde amortie** :

$$\boxed{M_y(t) = M_0\,e^{-(t-\theta_1)/T_2^*}\cos\!\big(\omega_0(t-\theta_1) + \varphi\big)}$$

oscillation à la pulsation $\omega_0$, d'enveloppe exponentielle de temps $T_2^*$.

### Q69
#### Solution
Pour $t > \tau + 2\theta_1$ (après le pulse à 180°) : ce pulse a retourné les composantes transverses, ce qui **inverse les déphasages** dus aux inhomogénéités statiques de $B_0$ ; les spins se **rephasent** progressivement : $M_\perp$ croît jusqu'à un **maximum à $t = 2\tau$ — l'écho de spin** — d'amplitude $M_0 e^{-2\tau/T_2}$, puis décroît à nouveau (re-déphasage). $M_z$ continue de relaxer vers $M_0$ (temps $T_1$).

**III.3 — Bobines de détection**

### Q70
#### Solution
La précession de $\vec{M}$ autour de Oz fait tourner sa composante transversale $\vec{M_\perp}$ dans le plan xOy ; le **flux magnétique à travers les bobines de détection** (solénoïde d'axe Oy) varie alors au cours du temps ($\Phi \propto M_y(t)$), d'où, par la **loi de Faraday**, une fem induite $e = -d\Phi/dt \neq 0$ aux bornes des bobines.

### Q71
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
#### Solution
La courbe en traits pleins $Y(t)$ est l'**enveloppe du signal** (amplitude de $M_\perp$) : décroissance rapide (temps $T_2^*$, déphasage par les inhomogénéités) de $\theta_1$ à $\tau$, remontée jusqu'à l'**écho de spin à $t = 2\tau$** après le pulse à 180°, puis nouvelle décroissance. L'enveloppe des **maxima des échos** (à $2\tau, 4\tau, \ldots$) suit $M_0 e^{-t/T_2}$ : elle donne le **vrai temps de relaxation transversale $T_2$** (l'écho compense les déphasages statiques dus aux inhomogénéités de $B_0$ ; il ne reste que la relaxation moléculaire irréversible). D'après le document 2, les **tissus cancéreux ont une décroissance $T_2$ plus lente** (T₂ plus long) : leurs échos sont plus intenses à un instant donné, ce qui permet de détecter la nature cancéreuse d'un tissu (contraste en $T_2$).

## Bilan

- **Partie I** : moment magnétique d'une boucle $\vec{\mu} = IS\vec{e_z}$ ; positions d'équilibre $\theta = 0$ (stable, $E = -\mu B_0$) et $\theta = \pi$ (instable, $+\mu B_0$) ; Boltzmann : $N_+/N_- = e^{-2\mu_p B_0/kT} \approx 1 - 6{,}5\cdot10^{-6}$, $\eta_0 = \mu_p B_0/(kT) \approx 3{,}2\cdot10^{-6}$ à 1 T et 310 K ; $\Delta E \approx 1{,}8\cdot10^{-7}$ eV $\ll kT \approx 0{,}03$ eV $\ll 5$ eV (liaison O–H) → RMN non destructive, *in vivo*. Rapports gyromagnétiques : $\gamma_e = -e/(2m_e) \approx -8{,}8\cdot10^{10}$ rad·s⁻¹·T⁻¹, $\mu_p = \gamma_p\hbar/2$ ; fréquence de Larmor $\nu = \gamma_p B_0/(2\pi) \approx 42{,}5$ MHz et $\lambda \approx 7$ m à 1 T. Précession : $d\vec{\mu}/dt = \vec{\omega_0}\wedge\vec{\mu}$ avec $\vec{\omega_0} = -\gamma_p B_0\vec{e_z}$ ; $\|\vec{\mu}\|$ et $\mu_z$ conservés ; cône de précession rétrograde à $\omega_0$. Aimantation : $M_0 = N\eta_0\mu_p = N\gamma_p^2\hbar^2 B_0/(4kT) \approx 3\cdot10^{-3}$ A/m pour l'eau ($N \approx 6{,}7\cdot10^{28}$ m⁻³) ; champ dipolaire à 1 m $\approx 6\cdot10^{-10}$ T $\ll B_0$. Équations de Bloch : couple de relaxation $\vec{C_r} = -\frac{M_x}{T_2}\vec{e_x} - \frac{M_y}{T_2}\vec{e_y} + \frac{M_0-M_z}{T_1}\vec{e_z}$.
- **Partie II** : Maxwell dans le vide et ARQS ($\vec{\nabla}\wedge\vec{B} = \mu_0\vec{j}$) ; théorème d'Ampère ; solénoïde infini : $\vec{B} = \mu_0 n I\vec{u_\Delta}$ dedans, 0 dehors ; champ tournant $B_1 = \mu_0 n I_0$ à la vitesse $\Omega$ ; champ oscillant $2B_1\cos\omega t\,\vec{e_x}$ = deux champs tournants d'amplitude $B_1$ en sens opposés ; solénoïde épais : $\vec{j} = (I_0/a^2)\vec{u_\theta}$, $B = \mu_0 I_0(R_2-R_1)/a^2$, soit $I_0 \approx 16$ A pour 1 T. Supraconducteur ($\vec{\nabla}\wedge\vec{j} = -\Lambda\vec{B}$) : $\Delta\vec{B} = \mu_0\Lambda\vec{B}$, $\delta = 1/\sqrt{\mu_0\Lambda} \approx 50$ nm, $\vec{B} = B_0 e^{x/\delta}\vec{e_z}$, $\vec{j} = -(B_0/\mu_0\delta)e^{x/\delta}\vec{e_y}$ : effet Meissner.
- **Partie III** : référentiel tournant $\vec{\omega}_{R_1/R_0} = -\omega\vec{e_z}$ ; champ effectif $\vec{B_{eff}} = \frac{\omega_1}{\gamma_p}\vec{e_{x_1}} + \frac{\omega_0-\omega}{\gamma_p}\vec{e_z}$ ; résonance $\omega = \omega_0$ → $\vec{B_{eff}} = B_1\vec{e_{x_1}}$, précession à $\omega_1$ dans R₁ ; impulsions : $\theta_1 = \pi/(2\omega_1)$ (90°), $\theta_2 = \pi/\omega_1$ (180°) ; après le pulse, précession à $\omega_0$ autour de Oz dans R₀ ; écho de spin à $t = 2\tau$, enveloppe des échos en $e^{-t/T_2}$ ; signal $\propto dM_y/dt \propto \omega_0 M_\perp e^{-(t-\theta_1)/T_2^*}\sin(\omega_0(t-\theta_1))$ (propositions 4, 7, 9) ; contraste en $T_2$ pour la détection des tissus cancéreux.
- **Limites** : figures extraites en images non OCRisées (schémas des figures 1 à 9) ; toutes les questions ont été traitées par la méthode et les données textuelles de l'énoncé ; la formule de la Q38, dont l'extraction OCR est dégradée, a été rétablie à partir du modèle énoncé (superposition de solénoïdes infinis) — voir la revue.
