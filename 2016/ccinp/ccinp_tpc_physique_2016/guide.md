# CCINP TPC — Physique 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f218a3a901ffaec0f6ede0a023e45cce7f4b1859#diff-ca8eacd408cf04d677c2c16c6fb3057073e639d9184ca210614b8a084a897cd2) |

## Présentation du sujet

Épreuve de Physique du concours CCINP, filière TPC, session 2016 (mercredi 4 mai, 8 h – 12 h, durée 4 h, calculatrices autorisées). Le sujet comporte **deux problèmes indépendants** et **45 questions**, la numérotation reprenant à Q1 au problème B :

- **Problème A — Expérience de Stern et Gerlach (Q1 à Q25)** : physique atomique et magnétique. Q1–Q4 : le jet d'atomes d'argent modélisé comme un gaz parfait (vitesse quadratique moyenne, libre parcours moyen, longueur d'onde de De Broglie). Q5–Q11 : modèle de Bohr de l'atome d'hydrogène et magnéton de Bohr. Q12–Q15 : moment magnétique dans un champ uniforme (précession de Larmor, champ uniforme sans force). Q16–Q25 : champ inhomogène, force de Stern-Gerlach, trajectoire parabolique, déflexion mesurée et quantification de $m_z$.
- **Problème B — Les disques optiques numériques (Q1 à Q20)** : Q1–Q3 : géométrie et capacité d'un CD. Q4–Q6 : échantillonnage et quantification du signal audio. Q7–Q15 : lecture optique (diffraction, tache de focalisation, ouverture numérique, réfraction, interférences creux/plat). Q16–Q17 : filtrage du signal (détection des fronts). Q18–Q20 : thermodynamique de l'écriture sur CD-RW.

**Notions du programme mobilisées** : gaz parfait et physique statistique (libre parcours moyen), dualité onde-corpuscule, modèle de Bohr, moment magnétique d'un dipôle et énergie potentielle $E_p = -\vec{m}\cdot\vec{B}$, théorème du moment cinétique et précession de Larmor, mécanique du point (trajectoire parabolique) ; optique géométrique (réfraction, profondeur apparente) et ondulatoire (diffraction par une ouverture circulaire, interférences à deux ondes), théorie de l'échantillonnage (Shannon), filtrage passe-haut, bilan thermique avec changement d'état.

**Difficulté et gestion du temps** : 4 h pour 45 questions, soit environ 5 minutes par question en moyenne. Les questions de calcul direct rapportent vite : A-Q1 à Q4, A-Q6 à Q8, A-Q11, A-Q14, A-Q18, A-Q23 ; B-Q1 à Q3, B-Q6, B-Q9 à Q11, B-Q13, B-Q15, B-Q18 à Q20. Les questions de raisonnement (A-Q12 à Q13, A-Q19, A-Q25, B-Q7, B-Q12, B-Q16) demandent de la méthode mais peu de calcul. Ne pas bloquer plus de quelques minutes sur une question.

**Questions abordables à ne pas laisser passer** : A-Q1–Q4 (gaz parfait), A-Q11 ($\mu_B$), A-Q14 (comparaison $T_L/\tau$), B-Q2–Q3 (géométrie du CD), B-Q5 (Shannon), B-Q6 (capacité), B-Q15 ($h = \lambda_0/4n$), B-Q19–Q20 (fusion).

## Problème A — Expérience de Stern et Gerlach

**Rappel de cours — le jet atomique.** Pour un gaz parfait monoatomique à la température $T$, l'énergie cinétique moyenne d'agitation vaut $\frac{3}{2}k_B T$ ; la loi des gaz parfaits s'écrit $P = n^{*}k_B T$ avec $n^{*}$ densité volumique de particules. La dualité onde-corpuscule associe à une particule de quantité de mouvement $p = mv$ la longueur d'onde de De Broglie $\lambda = h/p$. Le libre parcours moyen d'un gaz de sphères de rayon $r_0$ vaut $\ell^{*} = 1/(4\pi r_0^{2}n^{*})$ ; le modèle du gaz parfait est valide quand $\ell^{*}$ dépasse les dimensions du récipient.

### Q1
> [!INDICATION]
> Relier la masse d'un atome à la masse molaire, puis écrire l'énergie cinétique du jet monocinétique (doc A3 : énergie d'agitation d'un gaz parfait monoatomique).

> [!INDICATION]
> Égaler $\frac{1}{2}m v_0^{2}$ à l'énergie d'agitation thermique, et exprimer le résultat avec $R = \mathcal{N}_A k_B$.

#### Solution
La masse d'un atome est la masse molaire divisée par le nombre d'Avogadro :

$$\boxed{m_{\mathrm{Ag}} = \frac{M_{\mathrm{Ag}}}{\mathcal{N}_A}}$$

Le jet étant monocinétique, chaque atome a pour énergie cinétique l'énergie d'agitation thermique $\frac{3}{2}k_B T$ :

$$v_0^2 = \frac{3k_B T}{m_{\mathrm{Ag}}} = \frac{3RT}{M_{\mathrm{Ag}}}$$

$$\boxed{v_0 = \sqrt{\frac{3RT}{M_{\mathrm{Ag}}}} \approx \sqrt{\frac{3\times 8{,}314\times 1\,270}{0{,}108}} \approx 5{,}4\times 10^{2}\ \mathrm{m\cdot s^{-1}}}$$

### Q2
> [!INDICATION]
> Appliquer la relation de De Broglie $\lambda = h/(mv)$ au jet monocinétique, puis comparer $\lambda$ à la taille $b$ de la fente.

#### Solution

$$\lambda = \frac{h}{m_{\mathrm{Ag}} v_0}$$

avec $m_{\mathrm{Ag}} = \dfrac{0{,}108}{6{,}02\times 10^{23}} \approx 1{,}79\times 10^{-25}$ kg :

$$\boxed{\lambda \approx \frac{6{,}6\times 10^{-34}}{1{,}79\times 10^{-25}\times 5{,}4\times 10^{2}} \approx 6{,}8\ \mathrm{pm}}$$

Comme $\lambda \ll b = 1$ mm (rapport $\sim 10^{-8}$), la diffraction à la fente est négligeable : les atomes se propagent en ligne droite, le modèle de trajectoires rectilignes (optique géométrique) est valide.

### Q3
> [!INDICATION]
> Écrire la loi des gaz parfaits sous la forme faisant intervenir la densité volumique de particules $n^{*}$ et $k_B$.

#### Solution

$$\boxed{n^{*} = \frac{P}{k_B T}}$$

$$n^{*} = \frac{1{,}0\times 10^{-3}}{1{,}38\times 10^{-23}\times 1\,270} \approx 5{,}7\times 10^{16}\ \mathrm{m^{-3}}$$

### Q4
> [!INDICATION]
> Appliquer la formule du libre parcours moyen donnée dans l'énoncé, puis comparer $\ell^{*}$ aux dimensions de l'enceinte (quelques cm).

#### Solution

$$\ell^{*} = \frac{1}{4\pi r_0^{2} n^{*}}$$

avec $r_0 = r_{\mathrm{Ag}} = 160$ pm :

$$\boxed{\ell^{*} \approx \frac{1}{4\pi\times (1{,}6\times 10^{-10})^{2}\times 5{,}7\times 10^{16}} \approx 54\ \mathrm{m}}$$

Le libre parcours moyen ($\sim 50$ m) est très supérieur aux dimensions de l'enceinte : les collisions sont négligeables, le modèle du gaz parfait est valide.

**Rappel de cours — modèle de Bohr et moment magnétique.** Dans le modèle de Bohr, l'électron (charge $-e$, masse $m_e$) décrit un cercle de rayon $R_H$ autour du proton fixe ; la force de Coulomb fournit la force centripète. Une spire de courant $I$ et de surface $S$ porte le moment magnétique $\vec{m} = IS\vec{n}$ ; plongée dans un champ $\vec{B}$, elle subit le couple $\vec{\Gamma} = \vec{m}\wedge\vec{B}$ et possède l'énergie potentielle $E_p = -\vec{m}\cdot\vec{B}$. Le moment cinétique d'un mouvement circulaire uniforme vaut $L = m_e R_H^{2}\omega$. La quantification de Planck ($L = n\hbar$) conduit au magnéton de Bohr $\mu_B = e\hbar/(2m_e)$.

### Q5
> [!INDICATION]
> Écrire la loi de Coulomb entre le proton et l'électron, puis comparer sa norme au poids $m_e g$ de l'électron (rapport des deux forces).

#### Solution

$$\vec{F} = -\frac{e^{2}}{4\pi\varepsilon_0 r^{2}}\,\vec{u_r}$$

Au rayon de Bohr, $F = \dfrac{e^{2}}{4\pi\varepsilon_0 R_H^{2}} \approx 8{,}2\times 10^{-8}$ N. La pesanteur est négligeable :

$$\frac{m_e g}{F} = \frac{9{,}1\times 10^{-31}\times 10}{8{,}2\times 10^{-8}} \approx 1{,}1\times 10^{-22} \ll 1$$

(poids de l'électron $m_e g \approx 9{,}1\times 10^{-30}$ N, avec $g = 10\ \mathrm{m\cdot s^{-2}}$).

### Q6
> [!INDICATION]
> Mouvement circulaire uniforme : écrire que la force de Coulomb est la force centripète, en déduire $v$, puis $\omega = v/R_H$.

#### Solution

$$\frac{m_e v^{2}}{R_H} = \frac{e^{2}}{4\pi\varepsilon_0 R_H^{2}}$$

d'où $v^{2} = \dfrac{e^{2}}{4\pi\varepsilon_0 m_e R_H}$ :

$$\boxed{\omega = \frac{e}{\sqrt{4\pi\varepsilon_0 m_e R_H^{3}}} = \frac{e}{2\sqrt{\pi\varepsilon_0 m_e R_H^{3}}} \approx 4{,}1\times 10^{16}\ \mathrm{rad\cdot s^{-1}}}$$

### Q7
> [!INDICATION]
> La période est $T = 2\pi/\omega$.

#### Solution

$$T = \frac{2\pi}{\omega}$$

$$\boxed{T \approx \frac{2\pi}{4{,}1\times 10^{16}} \approx 1{,}5\times 10^{-16}\ \mathrm{s}}$$

### Q8
> [!INDICATION]
> Un courant est un débit de charge : sur une période, la charge $e$ passe en chaque point de l'orbite.

#### Solution

$$\boxed{I = \frac{e}{T} = \frac{e\omega}{2\pi} \approx 1{,}1\times 10^{-3}\ \mathrm{A}}$$

### Q9
> [!INDICATION]
> Appliquer $\vec{m} = IS\vec{n}$ avec $S = \pi R_H^{2}$ et $\vec{n} = \vec{e_\Delta}$, en remplaçant $I$ par son expression en fonction de $\omega$. Attention au sens du courant : il est opposé au mouvement de l'électron.

#### Solution

L'électron tourne dans le sens direct autour de $\Delta$ (vitesse angulaire $\omega\,\vec{e_\Delta}$) ; sa charge étant négative, le courant circule en sens inverse, et la spire orientée par $\vec{e_\Delta}$ est parcourue par l'intensité $-I$ :

$$\vec{m} = -I S\,\vec{e_\Delta}$$

$$\boxed{\vec{m} = -\frac{e\omega R_H^{2}}{2}\,\vec{e_\Delta}}$$

### Q10
> [!INDICATION]
> Exprimer le moment cinétique de l'électron sur son orbite circulaire ($L = m_e R_H^{2}\omega$), puis identifier le rapport $\gamma$ entre $\vec{m}$ et $\vec{L}$. Attention au signe de la charge de l'électron.

#### Solution

$$\vec{L} = m_e R_H^{2}\omega\,\vec{e_\Delta}$$

Avec Q9, $\vec{m} = -\dfrac{e}{2m_e}\vec{L}$ : le moment magnétique est opposé au moment cinétique (charge négative de l'électron), soit $\vec{m} = \gamma\vec{L}$ avec :

$$\boxed{\gamma = -\frac{e}{2m_e}}$$

En norme, $|\gamma| = \dfrac{e}{2m_e}$.

> [!PIEGE]
> Le signe de $\gamma$ est négatif pour l'électron (charge négative) : $\vec{m}$ et $\vec{L}$ sont de sens opposés. En norme, $|\gamma| = e/(2m_e)$.

### Q11
> [!INDICATION]
> Poser $L = n\hbar$ avec $n = 1$ pour l'état fondamental, et conclure pour la norme du moment magnétique.

#### Solution

$$\boxed{\mu_B = \frac{e\hbar}{2m_e}}$$

$$\mu_B = \frac{1{,}6\times 10^{-19}\times \dfrac{6{,}6\times 10^{-34}}{2\pi}}{2\times 9{,}1\times 10^{-31}} \approx 9{,}2\times 10^{-24}\ \mathrm{J\cdot T^{-1}}$$

**Rappel de cours — dipôle dans un champ magnétique.** Théorème du moment cinétique : $\dfrac{\mathrm{d}\vec{L}}{\mathrm{d}t} = \vec{m}\wedge\vec{B}$. Avec $\vec{m} = \gamma\vec{L}$, le moment magnétique précesse autour de $\vec{B}$ à la pulsation de Larmor $\Omega_L = |\gamma|B$ : $m_z$ et $m$ sont conservés, les composantes transverses tournent. La force sur le dipôle vaut $\vec{F} = -\overrightarrow{\mathrm{grad}}(E_p) = \overrightarrow{\mathrm{grad}}(\vec{m}\cdot\vec{B})$ : nulle en champ uniforme (seul un couple agit), non nulle en champ inhomogène.

### Q12
> [!INDICATION]
> Appliquer le théorème du moment cinétique à l'atome avec $\vec{\Gamma} = \vec{m}\wedge\vec{B}$, et $\vec{m} = \gamma\vec{L}$. Projeter sur $\vec{e_z}$, puis prendre le produit scalaire avec $\vec{m}$.

#### Solution

$$\frac{\mathrm{d}\vec{m}}{\mathrm{d}t} = \gamma\,\vec{m}\wedge\vec{B}$$

Avec $\vec{B} = B\vec{e_z}$, la composante selon $\vec{e_z}$ de $\vec{m}\wedge\vec{B}$ est nulle :

$$\boxed{\frac{\mathrm{d}m_z}{\mathrm{d}t} = 0}$$

De plus $\vec{m}\cdot(\vec{m}\wedge\vec{B}) = 0$, donc :

$$\boxed{\frac{\mathrm{d}}{\mathrm{d}t}\left(\frac{m^{2}}{2}\right) = \vec{m}\cdot\frac{\mathrm{d}\vec{m}}{\mathrm{d}t} = 0}$$

### Q13
> [!INDICATION]
> Écrire les équations couplées des composantes transverses $m_x$, $m_y$ ; reconnaître l'équation d'un oscillateur harmonique et conclure sur le mouvement de l'extrémité de $\vec{m}$.

#### Solution
Les composantes transverses vérifient $\dfrac{\mathrm{d}m_x}{\mathrm{d}t} = \gamma B m_y$ et $\dfrac{\mathrm{d}m_y}{\mathrm{d}t} = -\gamma B m_x$, d'où $\dfrac{\mathrm{d}^{2}m_x}{\mathrm{d}t^{2}} = -(\gamma B)^{2} m_x$ : oscillation de pulsation

$$\boxed{\Omega_L = |\gamma| B = \frac{eB}{2m_e}}$$

dite pulsation de Larmor. D'après Q12, $m_z$ et $\|\vec{m}\|$ sont constants : l'extrémité de $\vec{m}$ reste dans un plan orthogonal à $(Oz)$, à la distance constante $m\sin\theta$ de l'axe. Comme $m_x$ et $m_y$ oscillent en quadrature à la pulsation $\Omega_L$, elle décrit ce cercle d'un mouvement uniforme autour de $(Oz)$.

### Q14
> [!INDICATION]
> Calculer $T_L = 2\pi/\Omega_L$ pour $B \simeq 1$ T, et le temps de traversée $\tau = l/v_0$ avec le $v_0$ de Q1. Comparer les deux durées.

#### Solution

$$T_L = \frac{2\pi}{\Omega_L} = \frac{4\pi m_e}{eB}$$

$$T_L \approx \frac{4\pi\times 9{,}1\times 10^{-31}}{1{,}6\times 10^{-19}\times 1} \approx 7{,}1\times 10^{-11}\ \mathrm{s}$$

$$\tau = \frac{l}{v_0} \approx \frac{3{,}5\times 10^{-2}}{5{,}4\times 10^{2}} \approx 6{,}5\times 10^{-5}\ \mathrm{s}$$

Comme $T_L \ll \tau$ (rapport $\sim 10^{-6}$), $\vec{m}$ précesse environ $10^{6}$ fois pendant la traversée : $m_z$ est constante et les composantes $m_x$, $m_y$ sont nulles en moyenne pendant la traversée.

> [!METHODE]
> Pour justifier qu'une composante est « constante en moyenne » pendant un temps de traversée : comparer la période propre du phénomène (ici $T_L$) au temps de traversée $\tau$. Si $T_L \ll \tau$, on moyenne sur de nombreuses périodes.

### Q15
> [!INDICATION]
> Écrire $E_p = -\vec{m}\cdot\vec{B}$, appliquer $\vec{F} = -\overrightarrow{\mathrm{grad}}(E_p)$, et conclure pour un champ uniforme.

#### Solution

$$\vec{F} = -\overrightarrow{\mathrm{grad}}(E_p) = m_z\overrightarrow{\mathrm{grad}}(B)$$

Comme $B$ est uniforme, $\overrightarrow{\mathrm{grad}}(B) = \vec{0}$ :

$$\boxed{\vec{F} = \vec{0}}$$

Un champ uniforme n'exerce qu'un couple $\vec{\Gamma} = \vec{m}\wedge\vec{B}$ : il ne peut pas dévier les atomes.

**Rappel de cours — champ inhomogène et force de Stern-Gerlach.** « Flux conservatif » : $\mathrm{div}\,\vec{B} = 0$, le flux à travers toute surface fermée est nul ; les lignes de champ se resserrent là où le champ est plus fort (conservation du flux dans un tube de champ). Pour $\vec{B} = B_z(z)\vec{e_z}$ et $m_z$ uniforme, $\vec{F} = \overrightarrow{\mathrm{grad}}(m_z B_z) = m_z\dfrac{\mathrm{d}B_z}{\mathrm{d}z}\vec{e_z}$ : la force est dirigée selon le gradient du champ, avec un signe dépendant de $m_z$. Sous une force constante, la trajectoire est parabolique.

### Q16
> [!INDICATION]
> Traduire « flux conservatif » par une équation locale sur $\vec{B}$ (théorème de Gauss magnétique).

#### Solution
« Champ à flux conservatif » signifie :

$$\boxed{\mathrm{div}\,\vec{B} = 0}$$

Le flux de $\vec{B}$ à travers toute surface fermée est nul (absence de monopôles magnétiques).

### Q17
> [!INDICATION]
> Sur les lignes de champ, où le champ est-il plus intense ? (penser à la conservation du flux dans un tube de champ de section variable). En déduire le sens de $\overrightarrow{\mathrm{grad}}(B_z)$.

#### Solution
Sur la figure A2, les lignes de champ partent en éventail de l'arête du pôle nord (pièce du bas) et s'écartent vers la gorge du pôle sud (pièce du haut). Le champ étant à flux conservatif, il est plus intense là où les lignes sont resserrées : le champ est plus intense au niveau du **pôle nord**. Le champ est dirigé du pôle nord vers le pôle sud, donc selon $+\vec{e_z}$ ($B_z > 0$), et $B_z$ diminue quand $z$ augmente ; la valeur $500\ \mathrm{T\cdot m^{-1}}$ du document A2 est la norme du gradient :

$$\boxed{\overrightarrow{\mathrm{grad}}(B_z) = \frac{\mathrm{d}B_z}{\mathrm{d}z}\,\vec{e_z}\ \text{avec}\ \frac{\mathrm{d}B_z}{\mathrm{d}z} < 0\ \text{(dirigé vers le pôle nord, selon } -\vec{e_z}\text{)}}$$

### Q18
> [!INDICATION]
> Partir de $E_p = -m_z B_z$ avec $m_z$ uniforme, appliquer $\vec{F} = -\overrightarrow{\mathrm{grad}}(E_p)$, puis évaluer l'ordre de grandeur avec $\|\vec{m}\| \sim \mu_B$ et le gradient donné.

#### Solution

$$\vec{F} = -\overrightarrow{\mathrm{grad}}(E_p) = m_z\,\overrightarrow{\mathrm{grad}}(B_z)$$

$$\boxed{\vec{F} = m_z\frac{\mathrm{d}B_z}{\mathrm{d}z}\,\vec{e_z}}$$

Ordre de grandeur :

$$\boxed{|F| \sim \mu_B \times 500 \approx 9{,}2\times 10^{-24}\times 500 \approx 5\times 10^{-21}\ \mathrm{N}}$$

### Q19
> [!INDICATION]
> En mécanique classique, quelles valeurs peut prendre $m_z = m\cos\theta$ quand $\theta$ est quelconque ? En déduire l'allure de la tache sur l'écran (la déflexion est proportionnelle à $m_z$).

#### Solution
En mécanique classique, $\theta$ est quelconque : $m_z = m\cos\theta$ balaie continûment $[-m, +m]$. La déflexion $Z \propto m_z$ balaie donc $[-Z_{\max}, +Z_{\max}]$ : on attend une **tache continue** (bande) sur l'écran, comme sur la figure A3b.

### Q20
> [!INDICATION]
> Appliquer le PFD à l'atome dans l'entrefer (force constante selon $z$, nulle selon $x$), avec les conditions initiales données. Éliminer $t$ entre $x(t)$ et $z(t)$.

#### Solution

$$m_{\mathrm{Ag}}\ddot{x} = 0$$

$$m_{\mathrm{Ag}}\ddot{z} = m_z\frac{\mathrm{d}B_z}{\mathrm{d}z}$$

Avec $x(0) = 0$, $\dot{x}(0) = v_0$, $z(0) = 0$, $\dot{z}(0) = 0$ :

$$\boxed{x(t) = v_0 t}$$

$$\boxed{z(t) = \frac{m_z}{2m_{\mathrm{Ag}}}\frac{\mathrm{d}B_z}{\mathrm{d}z}\,t^{2}}$$

$$\boxed{z(x) = \frac{m_z}{2m_{\mathrm{Ag}} v_0^{2}}\frac{\mathrm{d}B_z}{\mathrm{d}z}\,x^{2}}$$

### Q21
> [!INDICATION]
> Au-delà de l'entrefer ($x > l$), la force est nulle : quelle est la trajectoire ? Sa pente est la dérivée de $z(x)$ en $x = l$.

#### Solution
Pour $x > l$, l'atome est sorti du champ et la pesanteur est négligée : la force est nulle, le mouvement est rectiligne uniforme (principe d'inertie). La pente est celle de la parabole en $x = l$ :

$$a = \left.\frac{\mathrm{d}z}{\mathrm{d}x}\right|_{x=l}$$

$$\boxed{a = \frac{m_z}{m_{\mathrm{Ag}} v_0^{2}}\frac{\mathrm{d}B_z}{\mathrm{d}z}\,l}$$

### Q22
> [!INDICATION]
> Géométrie : l'écran est à la distance $D$ du milieu de l'aimant, donc à $D - l/2$ de la sortie. Écrire $Z = z(l) + a(D - l/2)$ et simplifier. Utiliser ensuite $m_{\mathrm{Ag}}v_0^{2} = 3k_B T$ (Q1).

#### Solution

$$Z = z(l) + a\left(D - \frac{l}{2}\right) = \frac{m_z}{m_{\mathrm{Ag}}v_0^{2}}\frac{\mathrm{d}B_z}{\mathrm{d}z}\left[\frac{l^{2}}{2} + l\left(D - \frac{l}{2}\right)\right]$$

Le terme en $l^{2}$ se simplifie, il reste :

$$Z = \frac{m_z}{m_{\mathrm{Ag}}v_0^{2}}\frac{\mathrm{d}B_z}{\mathrm{d}z}\,lD$$

$$\boxed{Z = \frac{m_z\,l\,D}{3k_B T}\frac{\mathrm{d}B_z}{\mathrm{d}z}}$$

> [!METHODE]
> Trajectoire parabolique puis rectiligne : la déflexion totale s'obtient par $Z = z_{\mathrm{sortie}} + \text{pente}\times\text{distance restante}$. Ici, la tangente à la parabole en sortie coupe l'axe au milieu de l'entrefer ($x = l/2$), d'où directement $Z = aD$ (figure A4).

### Q23
> [!INDICATION]
> Lire les deux impacts symétriques sur la figure A3c (microscope de grossissement × 20) : convertir en déflexion réelle. Inverser ensuite la formule de Q22 pour obtenir $m_z$, et comparer à $\mu_B$ (Q11).

#### Solution
Les deux impacts, symétriques, sont centrés en $z \approx \pm 2$ mm sur une image grossie × 20 :

$$Z = \pm\frac{2\ \mathrm{mm}}{20} = \pm 1{,}0\times 10^{-4}\ \mathrm{m}$$

D'après Q22 :

$$m_z = \frac{3k_B T\,Z}{lD\,\dfrac{\mathrm{d}B_z}{\mathrm{d}z}}$$

$$\boxed{m_z = \pm\frac{3\times 1{,}38\times 10^{-23}\times 1\,270\times 1{,}0\times 10^{-4}}{0{,}035\times 0{,}018\times 500} \approx \pm 1{,}7\times 10^{-23}\ \mathrm{J\cdot T^{-1}}}$$

Soit $|m_z| \approx 1{,}8\,\mu_B$ : les deux valeurs sont opposées et du même ordre de grandeur que le magnéton de Bohr ($\mu_B \approx 9{,}2\times 10^{-24}\ \mathrm{J\cdot T^{-1}}$), l'écart d'un facteur 2 restant compatible avec la lecture graphique et le modèle du jet monocinétique.

> [!PIEGE]
> Ne pas oublier le grossissement × 20 du microscope : la déflexion réelle est 20 fois plus petite que la lecture sur l'image.

### Q24
> [!INDICATION]
> Relire la configuration électronique de l'argent et compter les électrons non appariés (couche externe $5s$). Conclure sur le nombre d'électrons contribuant au moment magnétique.

#### Solution
Configuration $[\mathrm{Kr}]\,4\mathrm{d}^{10}5\mathrm{s}^{1}$ : l'atome d'argent possède **un seul électron célibataire** (le $5\mathrm{s}^{1}$). Avec un seul électron de valence contribuant au moment magnétique, on attend $|m_z|$ de l'ordre de $\mu_B$ : c'est bien l'ordre de grandeur obtenu en Q23.

### Q25
> [!INDICATION]
> Le résultat expérimental (Q23) donne deux valeurs discrètes de $m_z$ au lieu d'un continuum : quelle propriété du moment cinétique cela révèle-t-il ?

#### Solution
L'expérience a révélé la **quantification spatiale du moment cinétique intrinsèque (spin)** : la projection de $\vec{m}$ sur la direction du champ ne prend que deux valeurs opposées (de l'ordre de $\pm\mu_B$, associées aux deux projections $\pm\hbar/2$ du spin), alors que la mécanique classique prédisait un continuum.

**Compléments de cours — Problème A.** Le rapport gyromagnétique de l'électron vaut $\gamma = -e/(2m_e)$ ; la pulsation de Larmor $\Omega_L = |\gamma|B$ décrit la précession de $\vec{m}$ autour de $\vec{B}$. Dans un champ inhomogène, la force $\vec{F} = m_z(\mathrm{d}B_z/\mathrm{d}z)\vec{e_z}$ sépare les atomes selon le signe de $m_z$ : c'est la base de l'expérience de Stern et Gerlach, qui met en évidence la quantification du spin ($m_z = \pm\mu_B$ pour un électron célibataire).

## Problème B — Les disques optiques numériques

**Rappel de cours — géométrie du CD.** La piste en spirale, de pas $p$, est assimilée à des cercles concentriques : sa longueur totale vaut $L \approx S/p$ où $S$ est la surface utile (zone Program). À vitesse linéaire constante $v$, la durée de lecture vaut $L/v$. **Échantillonnage** : théorème de Shannon, $f_e > 2f_{\max}$. **Optique** : diffraction par une ouverture circulaire (tache d'Airy de diamètre $d = 1{,}22\lambda_0/(n\,NA)$), lois de Snell-Descartes, profondeur apparente $e/n$ d'un objet vu à travers un dioptre plan en petits angles, interférences à deux ondes (différence de marche $2nh$ en aller-retour). **Filtrage** : passe-haut RC ($f_c = 1/(2\pi RC)$) transmet les hautes fréquences et coupe la composante continue. **Thermodynamique** : $Q = mc\Delta T$ (échauffement) puis $Q = mL$ (fusion).

**I. Le CD**

### Q1
> [!INDICATION]
> La surface utile est la zone « Program » (document B1) : calculer l'aire du disque annulaire entre les rayons 25 mm et 58 mm.

#### Solution

$$S = \pi(R^{2} - r^{2})$$

$$\boxed{S = \pi(58^{2} - 25^{2})\ \mathrm{mm^{2}} \approx 8{,}6\times 10^{3}\ \mathrm{mm^{2}} = 8{,}6\times 10^{-3}\ \mathrm{m^{2}}}$$

### Q2
> [!INDICATION]
> Assimiler la spirale à des cercles concentriques séparés du pas $p = 1{,}6\ \mu$m : quelle relation y a-t-il entre $L$, $S$ et $p$ ?

#### Solution

$$\boxed{L \approx \frac{S}{p} = \frac{8{,}6\times 10^{-3}}{1{,}6\times 10^{-6}} \approx 5{,}4\times 10^{3}\ \mathrm{m}}$$

### Q3
> [!INDICATION]
> À vitesse linéaire $v = 1{,}2\ \mathrm{m\cdot s^{-1}}$ (document B1), la durée vaut $L/v$ : comparer aux 74 minutes annoncées.

#### Solution

$$\Delta t = \frac{L}{v}$$

$$\boxed{\Delta t \approx \frac{5{,}4\times 10^{3}}{1{,}2} \approx 4{,}5\times 10^{3}\ \mathrm{s} \approx 75\ \mathrm{min}}$$

Très proche des 74 minutes annoncées dans le document B1 (écart d'environ 1 %).

**II. Traitement numérique du signal**

### Q4
> [!INDICATION]
> Quelles sont les fréquences limites usuelles de l'audition humaine ?

#### Solution

$$\boxed{20\ \mathrm{Hz}\ \text{à}\ 20\ \mathrm{kHz}}$$

### Q5
> [!INDICATION]
> Quel théorème impose une condition sur la fréquence d'échantillonnage par rapport à la fréquence maximale du signal ? Appliquer avec $f_{\max} = 20$ kHz.

#### Solution
Le théorème de Shannon impose $f_e > 2f_{\max} = 40$ kHz. La fréquence d'échantillonnage du CD, $f_e = 44{,}1$ kHz, satisfait cette condition avec une marge d'environ 10 % :

$$\boxed{f_e = 44{,}1\ \mathrm{kHz} > 2\times 20\ \mathrm{kHz}}$$

### Q6
> [!INDICATION]
> Volume = débit binaire × durée. Le débit binaire vaut (nombre de canaux) × (bits par échantillon) × $f_e$. Convertir en octets, puis en Mo ($10^{6}$ octets) et en Mio ($2^{20}$ octets).

#### Solution
Durée $\Delta t \approx 74$ min $= 4\,440$ s :

$$D_b = 2\ \text{canaux} \times 16\ \text{bits} \times 44\,100\ \text{échantillons}\cdot\mathrm{s}^{-1} = 1{,}41\times 10^{6}\ \mathrm{bit\cdot s^{-1}}$$

$$V = \frac{D_b\,\Delta t}{8} = \frac{1{,}41\times 10^{6}\times 4\,440}{8} \approx 7{,}83\times 10^{8}\ \mathrm{octets}$$

$$\boxed{V \approx 783\ \mathrm{Mo} = 747\ \mathrm{Mio}}$$

C'est exactement la capacité annoncée (747 Mio = 783 Mo).

> [!PIEGE]
> Ne pas confondre Mo ($10^{6}$ octets, fabricant) et Mio ($2^{20}$ octets) : 783 Mo = 747 Mio.

**III. Principe de la lecture des CD, DVD et Blu-ray**

### Q7
> [!INDICATION]
> Pourquoi l'image d'un point par une lentille réelle n'est-elle pas un point ? (penser à la diffraction par l'ouverture finie de L2)

#### Solution
Par diffraction sur l'ouverture finie de L2, l'image d'une source ponctuelle est une tache circulaire (tache d'Airy) de diamètre $d = 1{,}22\,\lambda_0/(n\times NA)$ : ce n'est pas un point.

### Q8
> [!INDICATION]
> Condition de lecture correcte : le spot ne doit pas éclairer deux pistes à la fois. Le pas entre pistes du CD vaut 1,6 μm et la largeur d'une alvéole 500 nm (document B1) : à quelle distance de l'axe de la piste lue se trouve le bord de la piste voisine ?

#### Solution

Le spot, centré sur la piste lue, ne doit pas atteindre les alvéoles des pistes voisines (figure B2). Les axes de deux pistes voisines sont distants du pas $p = 1{,}6\ \mu$m et une alvéole a pour largeur $a = 500$ nm : le bord de la piste voisine est à la distance $p - a/2$ de l'axe de la piste lue, et le rayon du spot doit rester inférieur à cette distance :

$$\boxed{d_{\max} = 2p - a = 2\times 1{,}6 - 0{,}5 = 2{,}7\ \mu\mathrm{m}}$$

### Q9
> [!INDICATION]
> Appliquer $d = 1{,}22\lambda_0/(n\,NA)$ avec $\lambda_0 = 780$ nm, $n = 1{,}55$, et $NA = 0{,}45$ (document B2). Comparer à $d_{\max}$.

#### Solution

$$d = \frac{1{,}22\,\lambda_0}{n\,NA}$$

$$\boxed{d = \frac{1{,}22\times 780\times 10^{-9}}{1{,}55\times 0{,}45} \approx 1{,}36\ \mu\mathrm{m}}$$

Oui : $d \approx 1{,}36\ \mu$m $< d_{\max} = 2{,}7\ \mu$m, le spot n'éclaire qu'une seule piste. Il reste plus large qu'une alvéole (500 nm) : il éclaire à la fois le creux et le plat qui l'entoure, ce qu'exploite la lecture par interférences (Q14).

### Q10
> [!INDICATION]
> Même formule pour le DVD ($\lambda_0 = 650$ nm, $NA = 0{,}60$) et le Blu-ray ($\lambda_0 = 405$ nm, $NA = 0{,}85$) : comparer les diamètres de spot, les pas de piste et les capacités.

#### Solution

$$d_{\mathrm{DVD}} = \frac{1{,}22\times 650\times 10^{-9}}{1{,}55\times 0{,}60} \approx 0{,}85\ \mu\mathrm{m}$$

$$d_{\mathrm{Blu-ray}} = \frac{1{,}22\times 405\times 10^{-9}}{1{,}55\times 0{,}85} \approx 0{,}38\ \mu\mathrm{m}$$

Les spots sont plus petits (facteur $\sim 1{,}6$ en DVD, $\sim 3{,}6$ en Blu-ray) grâce à une longueur d'onde plus courte et un $NA$ plus grand : alvéoles plus petites et pas de piste plus serré (0,74 μm en DVD, 0,32 μm en Blu-ray contre 1,6 μm en CD), donc des capacités très supérieures (4,7 Go en DVD, 25 Go en Blu-ray, contre 700 Mo en CD : document B2).

### Q11
> [!INDICATION]
> Isoler $f_2'$ dans la relation $NA = (D/2)/\sqrt{(D/2)^{2} + f_2'^{2}}$, avec $D = 2{,}5$ mm et $NA = 0{,}45$.

#### Solution

$$f_2' = \frac{D}{2}\sqrt{\frac{1}{NA^{2}} - 1}$$

$$\boxed{f_2' = 1{,}25\times 10^{-3}\times\sqrt{\frac{1}{0{,}45^{2}} - 1} \approx 2{,}5\ \mathrm{mm}}$$

### Q12
> [!INDICATION]
> À quelle loi obéit un rayon au passage du dioptre air → polycarbonate ? Le polycarbonate est plus réfringent que l'air : le rayon se rapproche-t-il ou s'écarte-t-il de la normale ?

#### Solution
Au passage air → polycarbonate, la loi de Snell-Descartes $\sin i = n\sin r$ avec $n = 1{,}55 > 1$ impose $r < i$ : chaque rayon se rapproche de la normale au dioptre (ici parallèle à l'axe optique), il est donc moins incliné sur l'axe dans le polycarbonate que dans l'air. C'est la trajectoire **(a)** de la figure B3. Sur (b), les rayons traversent le dioptre sans déviation (cas $n = 1$) ; sur (c), ils s'écartent de la normale (cas $n < 1$) : ces deux tracés sont impossibles.

### Q13
> [!INDICATION]
> En conditions de Gauss, où se forme l'image d'un faisceau cylindrique (objet à l'infini) ? La face réfléchissante est à la profondeur $e$ dans le milieu d'indice $n$ : à quelle profondeur apparente la voit-on depuis l'air (petits angles) ?

#### Solution
Sans le disque, le faisceau cylindrique convergerait au foyer image, à la distance $f_2'$ de L2. Un rayon sortant de L2 à la hauteur $y$ est incliné de $i \approx y/f_2'$ sur l'axe ; il atteint la face avant à la hauteur $y_1 = y - \Delta\,i = (f_2' - \Delta)\,i$. Dans le polycarbonate, son inclinaison devient $r \approx i/n$ (Snell-Descartes aux petits angles) et il doit rejoindre l'axe sur la face réfléchissante, après l'épaisseur $e$ : $y_1 = e\,r = e\,i/n$. D'où $f_2' - \Delta = e/n$ (la face réfléchissante est vue depuis l'air à la profondeur apparente $e/n$) :

$$\Delta + \frac{e}{n} = f_2'$$

$$\boxed{\Delta = f_2' - \frac{e}{n}}$$

$$\Delta = 2{,}5\times 10^{-3} - \frac{1{,}2\times 10^{-3}}{1{,}55} \approx 1{,}7\ \mathrm{mm}$$

### Q14
> [!INDICATION]
> Les deux rayons se réfléchissent sur deux niveaux distants de $h$ (figure B4) : leurs trajets diffèrent d'un aller-retour dans le polycarbonate, soit une différence de marche $2nh$. Convertir en différence de phase avec $\lambda_0$.

#### Solution

$$\boxed{\Delta\varphi = \frac{2\pi}{\lambda_0}\times 2nh = \frac{4\pi n h}{\lambda_0}}$$

### Q15
> [!INDICATION]
> Interférences destructrices : $\Delta\varphi = \pi$ (mod $2\pi$). En déduire $h_{\min}$, comparer au document B1, et expliquer pourquoi l'intensité n'est pas nulle (les deux ondes réfléchies ont-elles la même amplitude ?).

#### Solution

$$h_{\min} = \frac{\lambda_0}{4n}$$

$$\boxed{h_{\min} = \frac{780\times 10^{-9}}{4\times 1{,}55} \approx 126\ \mathrm{nm}}$$

Cohérent avec le document B1 (profondeur d'environ un quart de longueur d'onde dans le polycarbonate, $\lambda = \lambda_0/n \approx 503$ nm). L'intensité n'est pas nulle mais minimale car les deux ondes réfléchies, en opposition de phase, n'ont pas la même amplitude : le spot (1,36 μm) déborde de l'alvéole (500 nm de large), les surfaces éclairées de creux et de plat sont inégales. Avec des intensités $I_1 \neq I_2$, la formule de Fresnel donne $I_{\min} = \left(\sqrt{I_1} - \sqrt{I_2}\right)^{2} > 0$.

**IV. Filtrage du signal**

### Q16
> [!INDICATION]
> Quel contenu fréquentiel a un front (transition rapide) ? Et un palier (niveau constant) ? Quels éléments du signal correspondent à un « 1 » ?

#### Solution
Un « 1 » est un front (transition creux ↔ bosse) : variation rapide, donc **hautes fréquences** ; un « 0 » est un palier : composante continue ou basse fréquence. Il faut détecter les hautes fréquences et les deux types de fronts (montants et descendants) ; les basses fréquences et les paliers (hauts ou bas) sont des « 0 » à éliminer. Un filtre **passe-haut** (ou passe-bande) convient.

### Q17
> [!INDICATION]
> Montage passe-haut avec $R$ et $C$ : où placer $C$ et où placer $R$ (sortie aux bornes de $R$) ? $f_c = 1/(2\pi RC)$. Évaluer la durée des paliers du signal lu à 1,2 m/s (de 833 nm à 3,5 μm) : la constante de temps $RC$ doit être petite devant la plus courte.

#### Solution
Passe-haut RC : $C$ en série, $R = 1\ \mathrm{k\Omega}$ en parallèle, sortie aux bornes de $R$ :

$$f_c = \frac{1}{2\pi RC}$$

La sortie ne doit répondre qu'aux fronts et revenir à zéro pendant chaque palier : la constante de temps $\tau = RC$ doit être petite devant la durée du palier le plus court. À $v = 1{,}2\ \mathrm{m\cdot s^{-1}}$, les paliers durent de $0{,}69\ \mu$s (833 nm) à $2{,}9\ \mu$s (3,5 μm), ce que confirme la figure B5 (1 μs par division). On choisit par exemple $\tau \approx 0{,}1\ \mu$s :

$$\boxed{C = \frac{\tau}{R} \approx 100\ \mathrm{pF}}$$

$$f_c = \frac{1}{2\pi\times 10^{3}\times 100\times 10^{-12}} \approx 1{,}6\ \mathrm{MHz}$$

Variante avec une bobine : passe-haut RL ($R$ en série, sortie aux bornes de $L$), $\tau = \dfrac{L}{R}$, par exemple $L \approx 100\ \mu$H.

> [!METHODE]
> Pour qu'un passe-haut ne réponde qu'aux fronts : comparer sa constante de temps à la durée des paliers à éliminer, et la choisir nettement plus petite.

**V. Thermodynamique de l'écriture sur le CD**

### Q18
> [!INDICATION]
> Bilan thermique : chauffer la masse $m$ de $T_0$ à $T_f$ (terme $mc\Delta T$), puis la fondre à $T_f$ (terme $mL$). Additionner.

#### Solution

$$Q = m\left[c(T_f - T_0) + L\right]$$

$$\boxed{Q = 2{,}85\times 10^{-15}\times\left[2{,}50\times 10^{2}\times 600 + 1{,}00\times 10^{5}\right] \approx 7{,}1\times 10^{-10}\ \mathrm{J}}$$

### Q19
> [!INDICATION]
> À puissance thermique constante $P$, la durée d'illumination vaut $\Delta t = Q/P$.

#### Solution

$$\Delta t = \frac{Q}{P}$$

$$\boxed{\Delta t = \frac{7{,}1\times 10^{-10}}{14{,}0\times 10^{-3}} \approx 5{,}1\times 10^{-8}\ \mathrm{s} \approx 51\ \mathrm{ns}}$$

### Q20
> [!INDICATION]
> Pendant la fusion, le faisceau se déplace à la vitesse linéaire $v = 1{,}2\ \mathrm{m\cdot s^{-1}}$ : calculer $d = v\Delta t$ et comparer à la longueur minimale d'une alvéole (833 nm, document B1).

#### Solution

$$d = v\,\Delta t$$

$$\boxed{d = 1{,}2\times 5{,}1\times 10^{-8} \approx 61\ \mathrm{nm}}$$

$61$ nm $\ll 833$ nm : pendant la fusion, le faisceau ne se déplace pratiquement pas. La fusion est ponctuelle, bien localisée à l'échelle d'une alvéole — l'écriture d'un bit est réalisable.

**Compléments de cours — Problème B.** Capacité d'un CD : $L \approx S/p$, durée $= L/v$, volume $= 2\times 16\times f_e\times\Delta t/8$. Lecture optique : tache de diffraction $d = 1{,}22\lambda_0/(n\,NA)$ (plus $\lambda_0$ est court et $NA$ grand, plus le spot est petit et plus la densité d'information est élevée). Profondeur d'un creux pour interférences destructives : $h = \lambda_0/(4n)$. Filtrage : un front = hautes fréquences, un palier = basses fréquences ; passe-haut RC de fréquence de coupure $f_c = 1/(2\pi RC)$. Écriture d'un CD-RW : $Q = m[c(T_f - T_0) + L]$, durée $\Delta t = Q/P$, déplacement du faisceau $d = v\Delta t \ll$ taille d'une alvéole.

## Bilan

**Méthodes à retenir** :

- **Problème A** : gaz parfait ($v_0 = \sqrt{3RT/M}$, $P = n^{*}k_BT$, $\ell^{*} = 1/(4\pi r_0^{2}n^{*})$) et De Broglie ($\lambda = h/mv$, négligeable devant la fente) ; modèle de Bohr (force centripète = Coulomb, $I = e/T$, $\vec{m} = IS\vec{e_\Delta}$, $\gamma = -e/2m_e$, $\mu_B = e\hbar/2m_e$) ; TMC et précession de Larmor ($\Omega_L = eB/2m_e$, $m_z$ et $m$ conservés, $T_L \ll \tau$ donc moyenne sur $m_x, m_y$) ; champ uniforme = couple seul (force nulle), champ inhomogène : $\vec{F} = m_z(\mathrm{d}B_z/\mathrm{d}z)\vec{e_z}$ ; trajectoire parabolique ($z \propto x^{2}$) puis rectiligne (pente $a$), déflexion $Z = m_z l D(\mathrm{d}B_z/\mathrm{d}z)/(3k_BT)$ ; deux impacts symétriques ($|m_z|$ de l'ordre de $\mu_B$, un électron célibataire dans Ag) → spin quantifié.
- **Problème B** : $S = \pi(R^{2}-r^{2})$, $L = S/p$, durée $= L/v \approx 75$ min ; Shannon ($f_e = 44{,}1$ kHz $> 2\times 20$ kHz), capacité $2\times 16\times f_e\times\Delta t/8 = 783$ Mo $=$ 747 Mio ; tache d'Airy $d = 1{,}22\lambda_0/(n\,NA)$ : 1,36 μm (CD), 0,85 μm (DVD), 0,38 μm (Blu-ray) ; $f_2' \approx 2{,}5$ mm, $\Delta = f_2' - e/n \approx 1{,}7$ mm ; creux $h = \lambda_0/4n \approx 126$ nm ; fronts = hautes fréquences → passe-haut ($RC \approx 0{,}1\ \mu$s) ; fusion $Q = m[c\Delta T + L] \approx 7{,}1\times 10^{-10}$ J en $\approx 51$ ns, déplacement $61$ nm $\ll 833$ nm.

**Pré-requis à revoir** : loi des gaz parfaits et libre parcours moyen, modèle de Bohr et magnéton de Bohr, théorème du moment cinétique et précession de Larmor, force sur un dipôle magnétique, mouvement parabolique ; diffraction et ouverture numérique, réfraction (Snell-Descartes, profondeur apparente), interférences à deux ondes, théorème de Shannon, filtres passe-haut, bilans thermiques avec changement d'état.

**Questions classiques transposables à d'autres sujets** : A-Q1–Q4 (jet de gaz, libre parcours moyen), A-Q12–Q14 (précession de Larmor), A-Q20–Q22 (trajectoire parabolique + déflexion), A-Q23 (lecture de figure et quantification) ; B-Q2–Q3 (géométrie d'une piste), B-Q5–Q6 (Shannon et capacité), B-Q9–Q10 (résolution optique), B-Q13–Q15 (optique des couches minces), B-Q16–Q17 (mise en forme du signal), B-Q18–Q20 (bilan thermique et durée d'impulsion).
