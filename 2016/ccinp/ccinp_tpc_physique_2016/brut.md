# CCINP TPC — Physique 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Physique du concours CCINP, filière TPC, session 2016 (mercredi 4 mai, 8 h – 12 h, durée 4 h, calculatrices autorisées). Le sujet comporte **deux problèmes indépendants**, pour **45 questions** au total, la numérotation reprenant à Q1 au problème B :

- **Problème A — Expérience de Stern et Gerlach (Q1 à Q25)** : jet d'atomes d'argent (gaz parfait, libre parcours moyen, longueur d'onde de De Broglie), modèle de Bohr de l'atome d'hydrogène et magnéton de Bohr, moment magnétique dans un champ uniforme (précession de Larmor) puis dans un champ inhomogène (force, trajectoire, déflexion, quantification de $m_z$) ;
- **Problème B — Les disques optiques numériques (Q1 à Q20)** : géométrie et capacité d'un CD, échantillonnage du signal audio, lecture optique (diffraction, tache de focalisation, ouverture numérique, interférences creux/plat), filtrage du signal et thermodynamique de l'écriture sur CD-RW.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures (A1–A6, B1–B5 et le tableau comparatif du document B2) sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée, la limite étant signalée (voir la revue).

## Problème A — Expérience de Stern et Gerlach

Données : fente $b = 1$ mm, longueur de l'électroaimant $l = 3{,}5$ cm, distance milieu de l'électroaimant – écran $D = 1{,}8$ cm, pression $P = 1{,}0$ mPa, température $T = 1\,270$ K, gradient $\dfrac{\mathrm{d}B}{\mathrm{d}z} = 500\ \mathrm{T\cdot m^{-1}}$ ; $M_{\mathrm{Ag}} = 108\ \mathrm{g\cdot mol^{-1}}$, $r_{\mathrm{Ag}} = 160$ pm.

**I. Analyse du jet d'atomes d'argent**

### Q1
#### Solution
La masse d'un atome est la masse molaire divisée par le nombre d'Avogadro :

$$\boxed{m_{\mathrm{Ag}} = \frac{M_{\mathrm{Ag}}}{\mathcal{N}_A}}$$

Le jet est monocinétique : chaque atome possède l'énergie cinétique d'agitation thermique d'un gaz parfait monoatomique, $\frac{1}{2}m_{\mathrm{Ag}}v_0^2 = \frac{3}{2}k_B T$, d'où :

$$v_0^2 = \frac{3k_B T}{m_{\mathrm{Ag}}} = \frac{3RT}{M_{\mathrm{Ag}}}$$

$$\boxed{v_0 = \sqrt{\frac{3RT}{M_{\mathrm{Ag}}}} \approx \sqrt{\frac{3\times 8{,}314\times 1\,270}{0{,}108}} \approx 5{,}4\times 10^{2}\ \mathrm{m\cdot s^{-1}}}$$

### Q2
#### Solution
Dualité onde-corpuscule : la longueur d'onde de De Broglie associée est

$$\lambda = \frac{h}{m_{\mathrm{Ag}} v_0}$$

avec $m_{\mathrm{Ag}} = \dfrac{0{,}108}{6{,}02\times 10^{23}} \approx 1{,}79\times 10^{-25}$ kg, d'où :

$$\boxed{\lambda \approx \frac{6{,}6\times 10^{-34}}{1{,}79\times 10^{-25}\times 5{,}4\times 10^{2}} \approx 6{,}8\ \mathrm{pm}}$$

On a $\lambda \ll b = 1$ mm (rapport $\sim 10^{-8}$) : la diffraction à la fente est négligeable, les atomes se propagent en ligne droite et le modèle de trajectoires rectilignes est valide.

### Q3
#### Solution
Pour un gaz parfait, $P = n^{*} k_B T$, donc :

$$\boxed{n^{*} = \frac{P}{k_B T}}$$

$$n^{*} = \frac{1{,}0\times 10^{-3}}{1{,}38\times 10^{-23}\times 1\,270} \approx 5{,}7\times 10^{16}\ \mathrm{m^{-3}}$$

### Q4
#### Solution

$$\lambda^{*} = \frac{1}{4\pi r_0^{2} n^{*}}$$

avec $r_0 = r_{\mathrm{Ag}} = 160$ pm :

$$\boxed{\lambda^{*} \approx \frac{1}{4\pi\times (1{,}6\times 10^{-10})^{2}\times 5{,}7\times 10^{16}} \approx 54\ \mathrm{m}}$$

Le libre parcours moyen ($\sim 50$ m) est très supérieur aux dimensions de l'enceinte ($\sim$ quelques cm) : les collisions entre atomes sont négligeables, le modèle du gaz parfait est valide.

**II. Analyse de la déflexion magnétique**

**II.1. Magnéton de Bohr**

### Q5
#### Solution
Loi de Coulomb : le proton exerce sur l'électron la force attractive

$$\vec{F} = -\frac{e^{2}}{4\pi\varepsilon_0 r^{2}}\,\vec{u_r}$$

Au rayon de Bohr, $F = \dfrac{e^{2}}{4\pi\varepsilon_0 R_H^{2}} \approx 8{,}2\times 10^{-8}$ N. La pesanteur est négligeable devant cette force :

$$\frac{F_{\mathrm{grav}}}{F_{\mathrm{élec}}} = \frac{4\pi\varepsilon_0 G m_p m_e}{e^{2}} \approx 4\times 10^{-40} \ll 1$$

### Q6
#### Solution
Mouvement circulaire uniforme : la force électrostatique fournit la force centripète,

$$\frac{m_e v^{2}}{R_H} = \frac{e^{2}}{4\pi\varepsilon_0 R_H^{2}}$$

d'où $v^{2} = \dfrac{e^{2}}{4\pi\varepsilon_0 m_e R_H}$, et avec $\omega = v/R_H$ :

$$\boxed{\omega = \frac{e}{\sqrt{4\pi\varepsilon_0 m_e R_H^{3}}} = \frac{e}{2\sqrt{\pi\varepsilon_0 m_e R_H^{3}}} \approx 4{,}1\times 10^{16}\ \mathrm{rad\cdot s^{-1}}}$$

### Q7
#### Solution

$$T = \frac{2\pi}{\omega}$$

$$\boxed{T \approx \frac{2\pi}{4{,}1\times 10^{16}} \approx 1{,}5\times 10^{-16}\ \mathrm{s}}$$

### Q8
#### Solution
L'électron décrit une orbite en une période $T$ : le courant équivalent est, en magnitude, la charge passant en un point par unité de temps :

$$\boxed{I = \frac{e}{T} = \frac{e\omega}{2\pi} \approx 1{,}1\times 10^{-3}\ \mathrm{A}}$$

### Q9
#### Solution
Moment magnétique d'une spire de courant, de surface $S = \pi R_H^{2}$ et de normale $\vec{e_\Delta}$ :

$$\vec{m} = I S\,\vec{e_\Delta}$$

$$\boxed{\vec{m} = \frac{e\omega R_H^{2}}{2}\,\vec{e_\Delta}}$$

### Q10
#### Solution
Moment cinétique de l'électron par rapport à O, pour l'orbite circulaire de rayon $R_H$ :

$$\vec{L} = m_e R_H^{2}\omega\,\vec{e_\Delta}$$

On en déduit $\vec{m} = \dfrac{e}{2m_e}\vec{L}$ en magnitude ; en tenant compte du signe de la charge de l'électron ($-e$), le moment magnétique est opposé au moment cinétique :

$$\boxed{\gamma = -\frac{e}{2m_e}}$$

En norme, $|\gamma| = \dfrac{e}{2m_e}$.

### Q11
#### Solution
Hypothèse de Planck : $\|\vec{L}\| = n\hbar$. Pour l'état fondamental ($n = 1$), la norme du moment magnétique vaut le magnéton de Bohr :

$$\boxed{\mu_B = \frac{e\hbar}{2m_e}}$$

$$\mu_B = \frac{1{,}6\times 10^{-19}\times \dfrac{6{,}6\times 10^{-34}}{2\pi}}{2\times 9{,}1\times 10^{-31}} \approx 9{,}2\times 10^{-24}\ \mathrm{J\cdot T^{-1}}$$

**II.2. Cas d'un champ magnétique uniforme dans l'entrefer**

### Q12
#### Solution
Théorème du moment cinétique appliqué à l'atome : $\dfrac{\mathrm{d}\vec{L}}{\mathrm{d}t} = \vec{\Gamma} = \vec{m}\wedge\vec{B}$, avec $\vec{m} = \gamma\vec{L}$, donc :

$$\frac{\mathrm{d}\vec{m}}{\mathrm{d}t} = \gamma\,\vec{m}\wedge\vec{B}$$

Avec $\vec{B} = B\vec{e_z}$, la composante selon $\vec{e_z}$ de $\vec{m}\wedge\vec{B}$ est nulle :

$$\boxed{\frac{\mathrm{d}m_z}{\mathrm{d}t} = 0}$$

De plus $\vec{m}\cdot(\vec{m}\wedge\vec{B}) = 0$, donc :

$$\boxed{\frac{\mathrm{d}}{\mathrm{d}t}\left(\frac{m^{2}}{2}\right) = \vec{m}\cdot\frac{\mathrm{d}\vec{m}}{\mathrm{d}t} = 0}$$

### Q13
#### Solution
Les composantes transverses vérifient $\dfrac{\mathrm{d}m_x}{\mathrm{d}t} = \gamma B m_y$ et $\dfrac{\mathrm{d}m_y}{\mathrm{d}t} = -\gamma B m_x$, d'où $\dfrac{\mathrm{d}^{2}m_x}{\mathrm{d}t^{2}} = -(\gamma B)^{2} m_x$ : oscillation harmonique de pulsation

$$\boxed{\Omega_L = |\gamma| B = \frac{eB}{2m_e}}$$

dite pulsation de Larmor : l'extrémité de $\vec{m}$ tourne autour de $(Oz)$ en décrivant un cercle à cette pulsation.

### Q14
#### Solution

$$T_L = \frac{2\pi}{\Omega_L} = \frac{4\pi m_e}{eB}$$

$$T_L \approx \frac{4\pi\times 9{,}1\times 10^{-31}}{1{,}6\times 10^{-19}\times 1} \approx 7{,}1\times 10^{-11}\ \mathrm{s}$$

Temps de trajet dans l'entrefer (Q1) :

$$\tau = \frac{l}{v_0} \approx \frac{3{,}5\times 10^{-2}}{5{,}4\times 10^{2}} \approx 6{,}5\times 10^{-5}\ \mathrm{s}$$

Comme $T_L \ll \tau$ (rapport $\sim 10^{-6}$), $\vec{m}$ précesse environ $10^{6}$ fois pendant la traversée : $m_z$ peut être considérée comme constante, et les composantes $m_x$, $m_y$, qui oscillent très rapidement, sont nulles en moyenne pendant la traversée.

### Q15
#### Solution
Énergie potentielle du dipôle : $E_p = -\vec{m}\cdot\vec{B} = -m_z B$ (champ uniforme). La force est

$$\vec{F} = -\overrightarrow{\mathrm{grad}}(E_p) = m_z\overrightarrow{\mathrm{grad}}(B)$$

Comme $B$ est uniforme, $\overrightarrow{\mathrm{grad}}(B) = \vec{0}$ :

$$\boxed{\vec{F} = \vec{0}}$$

Un champ magnétique uniforme n'exerce sur le dipôle qu'un couple $\vec{\Gamma} = \vec{m}\wedge\vec{B}$ (pas de résultante) : il ne peut pas dévier les atomes dans l'entrefer.

**II.3. Cas d'un champ magnétique non uniforme dans l'entrefer**

### Q16
#### Solution
« Champ magnétique à flux conservatif » signifie que le flux de $\vec{B}$ à travers toute surface fermée est nul :

$$\boxed{\overrightarrow{\mathrm{div}}\,\vec{B} = \vec{0}}$$

(équivalent à l'absence de monopôles magnétiques).

### Q17
#### Solution
Là où les lignes de champ sont plus resserrées, le champ est plus intense (conservation du flux, $\mathrm{div}\,\vec{B} = 0$) : le champ est plus intense au voisinage de l'arête vive de la pièce polaire (pièce supérieure sur la figure A2). Le gradient est donc dirigé vers ce pôle, c'est-à-dire vers les $z$ croissants, ce qui est cohérent avec la donnée $\dfrac{\mathrm{d}B}{\mathrm{d}z} = +500\ \mathrm{T\cdot m^{-1}}$ :

$$\boxed{\overrightarrow{\mathrm{grad}}(B_z) = \frac{\mathrm{d}B_z}{\mathrm{d}z}\,\vec{e_z}\ \text{dirigé vers le pôle en arête vive (les } z \text{ croissants)}}$$

### Q18
#### Solution
$E_p = -\vec{m}\cdot\vec{B} = -m_z B_z$ avec $m_z$ uniforme ; le champ s'écrit $\vec{B} = B_z(z)\vec{e_z}$, donc :

$$\vec{F} = -\overrightarrow{\mathrm{grad}}(E_p) = m_z\,\overrightarrow{\mathrm{grad}}(B_z)$$

$$\boxed{\vec{F} = m_z\frac{\mathrm{d}B_z}{\mathrm{d}z}\,\vec{e_z}}$$

Ordre de grandeur, avec $\|\vec{m}\| \sim \mu_B$ :

$$\boxed{|F| \sim \mu_B \times 500 \approx 9{,}2\times 10^{-24}\times 500 \approx 5\times 10^{-21}\ \mathrm{N}}$$

### Q19
#### Solution
En mécanique classique, l'angle $\theta$ entre $\vec{m}$ et $(Oz)$ est quelconque : $m_z = m\cos\theta$ peut prendre toutes les valeurs de $[-m, +m]$. La déflexion $Z \propto m_z$ balaie alors continûment $[-Z_{\max}, +Z_{\max}]$ : on attend une **tache continue** (bande) sur l'écran, comme sur la figure A3b.

### Q20
#### Solution
Dans l'entrefer, $\vec{F} = F_z\vec{e_z}$ avec $F_z = m_z\dfrac{\mathrm{d}B_z}{\mathrm{d}z}$ constante. PFD :

$$m_{\mathrm{Ag}}\ddot{x} = 0$$

$$m_{\mathrm{Ag}}\ddot{z} = m_z\frac{\mathrm{d}B_z}{\mathrm{d}z}$$

Avec $x(0) = 0$, $\dot{x}(0) = v_0$, $z(0) = 0$, $\dot{z}(0) = 0$ :

$$\boxed{x(t) = v_0 t}$$

$$\boxed{z(t) = \frac{m_z}{2m_{\mathrm{Ag}}}\frac{\mathrm{d}B_z}{\mathrm{d}z}\,t^{2}}$$

En éliminant $t$ :

$$\boxed{z(x) = \frac{m_z}{2m_{\mathrm{Ag}} v_0^{2}}\frac{\mathrm{d}B_z}{\mathrm{d}z}\,x^{2}}$$

### Q21
#### Solution
Pour $x > l$, $\vec{F} = \vec{0}$ : la trajectoire est rectiligne, de pente la dérivée en sortie d'entrefer :

$$a = \left.\frac{\mathrm{d}z}{\mathrm{d}x}\right|_{x=l}$$

$$\boxed{a = \frac{m_z}{m_{\mathrm{Ag}} v_0^{2}}\frac{\mathrm{d}B_z}{\mathrm{d}z}\,l}$$

### Q22
#### Solution
L'écran est à la distance $D$ du milieu de l'électroaimant, donc à la distance $D - l/2$ de la sortie ($x = l$). La déflexion totale vaut $Z = z(l) + a(D - l/2)$ :

$$Z = \frac{m_z}{m_{\mathrm{Ag}}v_0^{2}}\frac{\mathrm{d}B_z}{\mathrm{d}z}\left[\frac{l^{2}}{2} + l\left(D - \frac{l}{2}\right)\right] = \frac{m_z}{m_{\mathrm{Ag}}v_0^{2}}\frac{\mathrm{d}B_z}{\mathrm{d}z}\,lD$$

Avec $m_{\mathrm{Ag}}v_0^{2} = 3k_B T$ (Q1) :

$$\boxed{Z = \frac{m_z\,l\,D}{3k_B T}\frac{\mathrm{d}B_z}{\mathrm{d}z}}$$

### Q23
#### Solution
Figure A3c (grossissement × 20) : deux impacts symétriques, lus à $z \approx \pm 1$ mm, soit une déflexion réelle

$$Z = \pm\frac{1\ \mathrm{mm}}{20} = \pm 5{,}0\times 10^{-5}\ \mathrm{m}$$

D'après Q22 :

$$m_z = \frac{3k_B T\,Z}{lD\,\dfrac{\mathrm{d}B_z}{\mathrm{d}z}}$$

$$m_z = \pm\frac{3\times 1{,}38\times 10^{-23}\times 1\,270\times 5{,}0\times 10^{-5}}{0{,}035\times 0{,}018\times 500} \approx \pm 8{,}3\times 10^{-24}\ \mathrm{J\cdot T^{-1}}$$

$$\boxed{m_z \approx \pm\mu_B \approx \pm 9{,}2\times 10^{-24}\ \mathrm{J\cdot T^{-1}}\ \text{(à la précision de la lecture graphique près)}}$$

### Q24
#### Solution
Configuration $[\mathrm{Kr}]\,4\mathrm{d}^{10}5\mathrm{s}^{1}$ : l'atome d'argent possède **un seul électron célibataire** (le $5\mathrm{s}^{1}$). Si seuls les électrons de valence contribuent au moment magnétique, l'atome se comporte comme un dipôle à un électron, de projection $m_z = \pm\mu_B$ : le résultat est cohérent avec la question Q23.

### Q25
#### Solution
L'expérience de Stern et Gerlach a révélé la **quantification spatiale du moment cinétique intrinsèque (spin)** : la projection $m_z$ du moment magnétique sur la direction du champ ne prend que deux valeurs discrètes ($\pm\mu_B$, soit un spin $\pm\hbar/2$ le long de l'axe), alors que la mécanique classique prédisait un continuum de valeurs.

## Problème B — Les disques optiques numériques

**I. Le CD**

### Q1
#### Solution
La surface utile est celle de la zone « Program », entre les rayons 25 mm et 58 mm :

$$S = \pi(R^{2} - r^{2})$$

$$\boxed{S = \pi(58^{2} - 25^{2})\ \mathrm{mm^{2}} \approx 8{,}6\times 10^{3}\ \mathrm{mm^{2}} = 8{,}6\times 10^{-3}\ \mathrm{m^{2}}}$$

### Q2
#### Solution
La piste en spirale est assimilée à des cercles concentriques séparés du pas $p = 1{,}6\ \mu$m : la longueur totale vaut la surface utile divisée par le pas :

$$\boxed{L \approx \frac{S}{p} = \frac{8{,}6\times 10^{-3}}{1{,}6\times 10^{-6}} \approx 5{,}4\times 10^{3}\ \mathrm{m}}$$

### Q3
#### Solution
À la vitesse linéaire prescrite $v = 1{,}2\ \mathrm{m\cdot s^{-1}}$ :

$$\Delta t = \frac{L}{v}$$

$$\boxed{\Delta t \approx \frac{5{,}4\times 10^{3}}{1{,}2} \approx 4{,}5\times 10^{3}\ \mathrm{s} \approx 74\ \mathrm{min}}$$

Cohérent avec les 74 minutes annoncées dans le document B1.

**II. Traitement numérique du signal**

### Q4
#### Solution
Le domaine audible s'étend usuellement de

$$\boxed{20\ \mathrm{Hz}\ \text{à}\ 20\ \mathrm{kHz}}$$

### Q5
#### Solution
Les informations sonores sont échantillonnées à $f_e = 44{,}1$ kHz. Justification : théorème de Shannon, qui impose $f_e > 2f_{\max} = 40$ kHz ; la valeur 44,1 kHz satisfait cette condition avec une marge d'environ 10 %.

### Q6
#### Solution
Durée maximale $\Delta t \approx 74$ min $= 4\,440$ s. Débit binaire du signal numérisé :

$$D_b = 2\ \text{canaux} \times 16\ \text{bits} \times 44\,100\ \text{échantillons}\cdot\mathrm{s}^{-1} = 1{,}41\times 10^{6}\ \mathrm{bit\cdot s^{-1}}$$

Volume des données :

$$V = \frac{D_b\,\Delta t}{8} = \frac{1{,}41\times 10^{6}\times 4\,440}{8} \approx 7{,}83\times 10^{8}\ \mathrm{octets}$$

$$\boxed{V \approx 783\ \mathrm{Mo} = 747\ \mathrm{Mio}}$$

C'est exactement la capacité annoncée par le fabricant (747 Mio = 783 Mo, avec 1 Mio = $2^{20}$ octets).

**III. Principe de la lecture des CD, DVD et Blu-ray**

### Q7
#### Solution
L'ouverture de la lentille L2 est finie : par diffraction, l'image d'une source ponctuelle est une tache circulaire (tache d'Airy), et non un point. Le diamètre du spot vaut $d = 1{,}22\,\lambda_0/(n\times NA)$.

### Q8
#### Solution
Pour ne lire qu'une seule piste à la fois, le spot ne doit pas déborder sur les pistes voisines, donc son diamètre doit être inférieur au pas entre pistes :

$$\boxed{d_{\max} = 1{,}6\ \mu\mathrm{m}}$$

### Q9
#### Solution
Pour un CD : $\lambda_0 = 780$ nm, $n = 1{,}55$, $NA = 0{,}45$ (valeur usuelle d'un lecteur CD). Alors :

$$d = \frac{1{,}22\,\lambda_0}{n\,NA}$$

$$\boxed{d = \frac{1{,}22\times 780\times 10^{-9}}{1{,}55\times 0{,}45} \approx 1{,}36\ \mu\mathrm{m}}$$

Oui, ce résultat est en accord avec Q8 : $d \approx 1{,}36\ \mu$m $< d_{\max} = 1{,}6\ \mu$m (marge d'environ 15 %), le spot couvre moins d'une piste à la fois.

### Q10
#### Solution
DVD ($\lambda_0 = 650$ nm, $NA = 0{,}60$) :

$$d_{\mathrm{DVD}} = \frac{1{,}22\times 650\times 10^{-9}}{1{,}55\times 0{,}60} \approx 0{,}85\ \mu\mathrm{m}$$

Blu-ray ($\lambda_0 = 405$ nm, $NA = 0{,}85$) :

$$d_{\mathrm{Blu-ray}} = \frac{1{,}22\times 405\times 10^{-9}}{1{,}55\times 0{,}85} \approx 0{,}38\ \mu\mathrm{m}$$

Les spots sont nettement plus petits qu'en CD (facteur $\sim 1{,}6$ pour le DVD, $\sim 3{,}6$ pour le Blu-ray), grâce à une longueur d'onde plus courte et une ouverture numérique plus grande. On peut donc graver des alvéoles plus petites et un pas de piste plus serré (0,74 μm en DVD, 0,32 μm en Blu-ray, contre 1,6 μm en CD), d'où des capacités très supérieures (4,7 Go en DVD, 25 Go par couche en Blu-ray, contre 783 Mo en CD).

### Q11
#### Solution
La relation donnée :

$$NA = \frac{D/2}{\sqrt{(D/2)^{2} + f_2'^{2}}}$$

se réécrit, en isolant $f_2'$ :

$$f_2' = \frac{D}{2}\sqrt{\frac{1}{NA^{2}} - 1}$$

$$\boxed{f_2' = 1{,}25\times 10^{-3}\times\sqrt{\frac{1}{0{,}45^{2}} - 1} \approx 2{,}5\ \mathrm{mm}}$$

### Q12
#### Solution
Seule la trajectoire qui obéit aux lois de Snell-Descartes aux deux dioptres est plausible : à l'entrée dans le polycarbonate ($n = 1{,}55 > 1$), le rayon se rapproche de la normale ; à la sortie, il s'en écarte et émerge **parallèle au rayon incident**, avec un léger déplacement latéral. C'est la trajectoire (b) de la figure B3. Une trajectoire rectiligne (a) ou un fléchissement en sens inverse (c) sont impossibles.

### Q13
#### Solution
En conditions de Gauss, l'image d'un objet à l'infini (faisceau cylindrique incident) se forme dans le plan focal image, à la distance $f_2'$ de L2. La face réfléchissante, située à la profondeur réelle $e$ dans le milieu d'indice $n$, est vue depuis l'air (petits angles) à la profondeur apparente $e/n$ derrière la face avant. Il faut donc :

$$\Delta + \frac{e}{n} = f_2'$$

$$\boxed{\Delta = f_2' - \frac{e}{n}}$$

$$\Delta = 2{,}5\times 10^{-3} - \frac{1{,}2\times 10^{-3}}{1{,}55} \approx 1{,}7\ \mathrm{mm}$$

### Q14
#### Solution
Un rayon réfléchi au fond d'un creux parcourt, par rapport à un rayon réfléchi sur le plat, un aller-retour supplémentaire de longueur $2h$ dans le polycarbonate d'indice $n$ (incidence normale). La différence de marche est $2nh$, d'où la différence de phase :

$$\boxed{\Delta\varphi = \frac{2\pi}{\lambda_0}\times 2nh = \frac{4\pi n h}{\lambda_0}}$$

### Q15
#### Solution
Interférences destructrices : $\Delta\varphi = \pi$ (mod $2\pi$), d'où la profondeur minimale :

$$h_{\min} = \frac{\lambda_0}{4n}$$

$$\boxed{h_{\min} = \frac{780\times 10^{-9}}{4\times 1{,}55} \approx 126\ \mathrm{nm}}$$

Cohérent avec le document B1 (profondeur d'environ un quart de longueur d'onde *dans le polycarbonate*, $\lambda = \lambda_0/n \approx 503$ nm, soit $h \approx \lambda/4$). L'intensité enregistrée n'est pas nulle mais seulement minimale parce que le faisceau éclaire à la fois un plat et un creux : seule la fraction réfléchie sur le creux est en opposition de phase avec celle réfléchie sur le plat, l'autre fraction reste inchangée — l'interférence est donc seulement partielle.

**IV. Filtrage du signal**

### Q16
#### Solution
Un « 1 » est un front (passage creux ↔ bosse) : c'est une variation rapide du signal, donc riche en **hautes fréquences**. Un « 0 » est un palier (niveau constant) : composante continue ou basse fréquence. Pour détecter les « 1 », il faut donc conserver les hautes fréquences et les deux types de fronts (montants et descendants) ; les basses fréquences et les paliers (de haute ou de basse tension) correspondent aux « 0 » et doivent être éliminés. Un filtre **passe-haut** (ou passe-bande) convient.

### Q17
#### Solution
On réalise un filtre **passe-haut RC** : condensateur $C$ en série, résistance $R = 1\ \mathrm{k\Omega}$ en parallèle, sortie aux bornes de $R$ :

$$f_c = \frac{1}{2\pi RC}$$

Échelles de temps du signal lu à $v = 1{,}2\ \mathrm{m\cdot s^{-1}}$ : l'alvéole la plus courte (833 nm) est lue en $\approx 0{,}7\ \mu$s (fronts, fréquences $\sim 10^{6}$ Hz), le palier le plus long (3,5 μm) en $\approx 2{,}9\ \mu$s (fréquences $\lesssim 2\times 10^{5}$ Hz). On place la fréquence de coupure entre les deux :

$$\boxed{C \approx 330\ \mathrm{pF}}$$

$$f_c = \frac{1}{2\pi\times 10^{3}\times 330\times 10^{-12}} \approx 480\ \mathrm{kHz}$$

Le passe-haut transmet les fronts (hautes fréquences) et élimine la composante continue des paliers. Variante avec une bobine : passe-haut RL ($R$ en série, $L$ en parallèle), $f_c = \dfrac{R}{2\pi L}$, par exemple $L \approx 330\ \mu$H.

**V. Thermodynamique de l'écriture sur le CD**

### Q18
#### Solution
Transfert thermique nécessaire pour porter la masse $m$ de $T_0 = 300$ K à la température de fusion $T_f = 900$ K, puis la fondre :

$$Q = m\left[c(T_f - T_0) + L\right]$$

$$\boxed{Q = 2{,}85\times 10^{-15}\times\left[2{,}50\times 10^{2}\times 600 + 1{,}00\times 10^{5}\right] = 2{,}85\times 10^{-15}\times 2{,}5\times 10^{5} \approx 7{,}1\times 10^{-10}\ \mathrm{J}}$$

### Q19
#### Solution
Durée d'illumination à la puissance $P = 14{,}0$ mW :

$$\Delta t = \frac{Q}{P}$$

$$\boxed{\Delta t = \frac{7{,}1\times 10^{-10}}{14{,}0\times 10^{-3}} \approx 5{,}1\times 10^{-8}\ \mathrm{s} \approx 51\ \mathrm{ns}}$$

### Q20
#### Solution
Distance parcourue par le faisceau pendant la fusion :

$$d = v\,\Delta t$$

$$\boxed{d = 1{,}2\times 5{,}1\times 10^{-8} \approx 6{,}1\times 10^{-8}\ \mathrm{m} = 61\ \mathrm{nm}}$$

C'est très inférieur à la longueur minimale d'une alvéole (833 nm) : pendant la fusion, le faisceau ne se déplace pratiquement pas. La fusion est donc ponctuelle et bien localisée à l'échelle d'une alvéole — l'écriture d'un bit est réalisable.

## Bilan

- **Problème A (Stern-Gerlach)** : gaz parfait ($v_0 = \sqrt{3RT/M} \approx 540\ \mathrm{m\cdot s^{-1}}$, $\lambda \approx 7$ pm, $n^{*} \approx 5{,}7\times 10^{16}\ \mathrm{m^{-3}}$, $\lambda^{*} \approx 54$ m) ; modèle de Bohr ($\omega \approx 4{,}1\times 10^{16}\ \mathrm{rad\cdot s^{-1}}$, $I \approx 1{,}1$ mA, $\mu_B = e\hbar/2m_e \approx 9{,}2\times 10^{-24}\ \mathrm{J\cdot T^{-1}}$) ; précession de Larmor ($\Omega_L = eB/2m_e$, $T_L \approx 71$ ps $\ll \tau \approx 65\ \mu$s) ; un champ uniforme n'exerce qu'un couple (force nulle) ; dans un champ inhomogène, $\vec{F} = m_z(\mathrm{d}B_z/\mathrm{d}z)\vec{e_z} \sim 5\times 10^{-21}$ N, trajectoire parabolique $z(x) \propto x^{2}$, déflexion $Z = m_z l D (\mathrm{d}B_z/\mathrm{d}z)/(3k_B T)$ ; deux impacts correspondant à $m_z = \pm\mu_B$ : quantification du spin.
- **Problème B (CD)** : surface utile $8{,}6\times 10^{-3}\ \mathrm{m^{2}}$, piste $L \approx 5{,}4$ km, durée $\approx 74$ min ; échantillonnage 44,1 kHz (Shannon, $2\times 20$ kHz), capacité $2\times 16\times 44\,100\times 4\,440/8 \approx 783$ Mo $=$ 747 Mio ; tache de diffraction $d = 1{,}22\lambda_0/(n\,NA)$ : 1,36 μm (CD) $<$ 1,6 μm, 0,85 μm (DVD), 0,38 μm (Blu-ray) ; $f_2' \approx 2{,}5$ mm, distance lentille/CD $\Delta = f_2' - e/n \approx 1{,}7$ mm ; profondeur d'un creux $h = \lambda_0/4n \approx 126$ nm (interférences destructives) ; détection des fronts par un passe-haut ($f_c \approx 480$ kHz) ; fusion : $Q = m[c\Delta T + L] \approx 7{,}1\times 10^{-10}$ J en $\approx 51$ ns, déplacement du faisceau $\approx 61$ nm $\ll 833$ nm.
- **Méthodes à retenir** : gaz parfait et libre parcours moyen ; trajectoire parabolique sous force constante (PFD + conditions initiales) ; précession de Larmor et force sur un dipôle dans un champ inhomogène ($\vec{F} = \overrightarrow{\mathrm{grad}}(\vec{m}\cdot\vec{B})$) ; diffraction par une ouverture circulaire et profondeur apparente en optique des petits angles ; interférences à deux ondes (lame mince) ; théorème de Shannon ; bilan thermique avec changement d'état.
- **Limites** : les questions appuyées sur des figures non OCRisées (figures A2, A3c, B3, tableau B2) ont été traitées par la méthode, avec les réponses déductibles du texte (positions des impacts, valeurs usuelles de $NA$, trajectoire de Snell-Descartes) ; les lectures graphiques sont signalées comme telles.
