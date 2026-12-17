# Mines-Ponts MPI — Physique 2 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/50ec86ed33c40f4955f028adb77722159f5c4ff6#diff-d381cda6c7f9bac0a361701ffb0cf85125251a61523abcafafaf3d2349415787) |

## Présentation du sujet

Épreuve de Physique II de la filière MPI (concours Mines-Télécom et Centrale-Supélec cycle international), session 2023 : **3 heures**, calculatrice et tout dispositif électronique interdits, énoncé de 6 pages, **28 questions** réparties en deux parties largement indépendantes, sur le thème « La Lune, notre satellite ». Toutes les applications numériques sont à rendre avec **2 chiffres significatifs** ; les constantes utiles (G, ε₀, μ₀, loi de Stefan-Boltzmann, gradient et laplacien en sphériques) sont fournies en fin de sujet.

**Découpage et notions mobilisées** :

- **Partie I — Les caractéristiques de la Lune et de son orbite (Q1–Q14)**. Sous-partie I.A : les mesures d'Aristarque de Samos et d'Ératosthène — astronomie géométrique élémentaire (mois sidéral et mois synodique, circonférence puis diamètre terrestre, rapport des diamètres Terre/Lune, distance Terre-Lune, masse et pesanteur lunaires). Sous-partie I.B : la télémétrie laser moderne — ondes électromagnétiques planes dans le vide (réflexion sur un miroir métallique parfait, onde stationnaire, vecteur de Poynting et sa moyenne, fréquences propres d'une cavité optique à deux miroirs), doubleur de fréquence, mesure aller-retour de la distance Terre-Lune.
- **Partie II — Les origines de la Lune (Q15–Q28)**. Sous-partie II.A : la théorie de la fission de Darwin — mécanique du point dans le référentiel terrestre non galiléen (forces d'inertie d'entraînement et de Coriolis, bilan des forces à la latitude $\lambda$, aplatissement d'une planète en rotation, condition d'expulsion à l'équateur). Sous-partie II.B : la théorie de l'impact et la thermique de la Lune — rayonnement (loi de Stefan-Boltzmann, albédo), conduction (loi de Fourier), équation de la chaleur et coefficient de diffusion, conditions de conservation du flux aux interfaces, puis un modèle simplifié affine à deux couches pour l'énergie interne et le temps de refroidissement.

**Difficulté et gestion du temps** : 3 h pour 28 questions, soit environ 6 minutes par question — il faut avancer sans se bloquer. Les questions très abordables, à ne pas manquer : Q1–Q3 (proportions et géométrie simples), Q6–Q7, Q13–Q14 (résultats quasi immédiats), Q16–Q17, Q21, Q25–Q28 (formules directes). Les questions un peu plus longues mais sûres : Q4–Q5, Q8–Q12 (calculs d'ondes guidés), Q18–Q19, Q20, Q22–Q23. Prévoir un schéma au propre pour Q4 et Q17. Les deux parties étant largement indépendantes, on peut commencer par celle où l'on est le plus à l'aise, et la télémétrie laser (I.B) peut se traiter indépendamment de l'antiquité (I.A).

## Partie I — Les caractéristiques de la Lune et de son orbite

**Rappel de cours.** *Mois sidéral et mois synodique* : la Lune tourne autour de la Terre en même sens que la Terre autour du Soleil ; entre deux nouvelles lunes, la Lune doit « rattraper » le déplacement angulaire de la direction Terre-Soleil, d'où $1/T_{\text{synodique}} = 1/T_{\text{sidéral}} - 1/T_{\text{Terre}}$.

*Ondes électromagnétiques planes progressives dans le vide* : $\vec{B} = \frac{1}{c}\vec{u}\wedge\vec{E}$ avec $\vec{u}$ vecteur unitaire de propagation ; à une interface avec un métal parfait, $\vec{E}$ est nul dans le métal et sa composante tangentielle est continue (donc nulle en surface).

Deux ondes sinusoïdales de même fréquence, de même amplitude et de même polarisation rectiligne se propageant en sens opposés forment une onde stationnaire. Le vecteur de Poynting $\vec{\Pi} = \vec{E}\wedge\vec{B}/\mu_0$ est de moyenne nulle en onde stationnaire parfaite. Une cavité à deux miroirs parfaits impose des nœuds de $\vec{E}$ aux deux extrémités, d'où des fréquences quantifiées.

*Relations de passage à une interface* : composante tangentielle de $\vec{E}$ continue, composante normale discontinue de $\sigma/\varepsilon_0$.

**I.A — La Lune dans l'antiquité.**

### Q1
> [!INDICATION]
> Relier la période de révolution de la Terre à une unité usuelle de temps.

> [!INDICATION]
> À vitesse angulaire constante, quelle fraction d'un tour la Terre décrit-elle en 30 jours ?

#### Solution
Période de révolution de la Terre : $T_t = 1$ an $\approx 365$ jours. Fraction de l'orbite parcourue pendant un cycle lunaire $T_c = 30$ jours :

$$\varphi = \frac{T_c}{T_t} = \frac{30}{365} \approx 8{,}2\times 10^{-2}$$

soit environ $1/12$ de l'orbite, ou un angle $360^\circ\times\varphi\approx 30^\circ$.

### Q2
> [!INDICATION]
> Pendant un cycle lunaire, la Lune doit non seulement faire un tour, mais rattraper le déplacement angulaire de la direction Terre-Soleil causé par le mouvement de la Terre (Q1).

> [!INDICATION]
> Écrire l'angle relatif parcouru pendant $T_c$ : $2\pi = (\omega_\ell - \omega_t)T_c$, puis exprimer $T_\ell$.

#### Solution
La vitesse angulaire relative de la Lune par rapport à la direction Terre-Soleil vaut $\omega_\ell - \omega_t = 2\pi/T_\ell - 2\pi/T_t$. Le cycle lunaire correspond à un tour relatif :

$$\frac{2\pi}{T_c} = \frac{2\pi}{T_\ell} - \frac{2\pi}{T_t}$$

d'où :

$$T_\ell = \frac{T_c\,T_t}{T_t + T_c} = \frac{30\times 365}{395} \approx 27{,}7\ \text{j} \approx 28\ \text{j}$$

C'est la période sidérale de révolution de la Lune (valeur réelle 27,3 j : le mois synodique de 29,5 j est plus long, ce que le sujet illustre avec $T_c = 30$ j).

> [!METHODE]
> Retenir la formule du mois sidéral : $1/T_{\text{sid}} = 1/T_{\text{syn}} + 1/T_{\text{Terre}}$ (la Lune tourne dans le même sens que la Terre autour du Soleil).

### Q3
> [!INDICATION]
> 7,2° représente quelle fraction de la circonférence totale (360°) ?

> [!INDICATION]
> Diviser la longueur de l'arc par cette fraction pour obtenir la circonférence, puis en déduire le diamètre.

#### Solution
$7{,}2/360 = 1/50$ : l'arc de 800 km est le 1/50 de la circonférence terrestre. Celle-ci vaut :

$$C_t = 50\times 800 = 4{,}0\times 10^{4}\ \text{km}$$

et le diamètre :

$$D_t = \frac{C_t}{\pi} \approx \frac{4{,}0\times 10^{4}}{3{,}14} \approx 1{,}3\times 10^{4}\ \text{km}$$

(rayon $R_t \approx 6{,}4\times 10^{6}$ m ; valeur réelle du diamètre : 12 742 km, l'estimation d'Ératosthène est excellente).

### Q4
> [!INDICATION]
> À vitesse angulaire orbitale constante, les distances parcourues par le centre de la Lune sont proportionnelles aux durées : en 1 h il parcourt son propre diamètre, donc en 2 h le double.

> [!INDICATION]
> Pour une traversée centrale, dessiner le disque lunaire au début et à la fin de la totalité. À quelle distance des bords de l'ombre se trouve alors son centre ?

#### Solution
On suppose l'éclipse centrale et les rayons solaires parallèles. L'ombre a alors pour diamètre $D_t$. Au début de la totalité, le disque lunaire vient d'entrer entièrement dans l'ombre. À la fin, il commence à en sortir. Le centre de la Lune reste donc à un rayon lunaire du bord à chacun de ces deux instants.

```text
               |<---- diamètre de l'ombre ---->|
Début          |(    A    )                    |
Fin            |                    (    B    )|
                     |<-- trajet en 2 h ->|
```

En 1 h, le centre parcourt $D_\ell$. À vitesse constante, en négligeant le déplacement de l'ombre pendant l'éclipse, il parcourt en 2 h

$$AB = D_t - D_\ell = 2D_\ell.$$

On en déduit

$$\boxed{\frac{D_\ell}{D_t}=\frac{1}{3}}$$

$$D_\ell = \frac{40\,000}{3\pi}\ \text{km} \approx 4{,}2\times10^3\ \text{km}.$$

L'écart relatif, calculé avant arrondi, vaut

$$\frac{40\,000/(3\pi)-3\,500}{3\,500}\approx 0{,}21.$$

**Le diamètre est surestimé d'environ 21 %.** L'ordre de grandeur est bon. La taille apparente du Soleil rend en réalité l'ombre conique, donc plus étroite que la Terre à la distance de la Lune.

> [!METHODE]
> À vitesse constante, les distances sont proportionnelles aux durées. Le centre traverserait le diamètre entier de l'ombre si l'on chronométrait son entrée et sa sortie. La durée de totalité concerne le disque entier.

### Q5
> [!INDICATION]
> Tracer une tangente à la sphère lunaire depuis l'observateur. Utiliser le demi-angle apparent dans le triangle rectangle ainsi obtenu, puis l'approximation des petits angles.

#### Solution
La tangente est perpendiculaire au rayon au point de contact. On a donc $\sin\alpha = D_\ell/(2d)$. Pour $D_\ell = 3{,}5\times 10^{3}$ km et $2\alpha = 2^\circ \approx 3{,}5\times 10^{-2}$ rad, on obtient

$$d = \frac{D_\ell}{2\sin\alpha} \approx \frac{D_\ell}{2\alpha} \approx 1{,}0\times 10^{5}\ \text{km}.$$

**Avec l'angle d'Aristarque, on trouve $d \approx 1{,}0\times 10^{8}$ m**, soit environ 4 fois moins que la distance réelle (3,84×10⁵ km) — cohérent avec un diamètre angulaire 2° quatre fois trop grand (réel ≈ 0,5°), ce que le sujet rappelle.

### Q6
> [!INDICATION]
> Modéliser la Lune par une sphère homogène et utiliser la loi de gravitation à sa surface.

> [!INDICATION]
> « Quelques tonnes par mètre cube » : prendre ρ ≈ 3 t/m³ = 3,0×10³ kg/m³, puis comparer $g_\ell$ à $g_t = 9{,}8$ m/s².

#### Solution
Avec $\rho \approx 3$ t/m³ $= 3{,}0\times 10^{3}$ kg/m³ et $R_\ell = 1{,}75\times 10^{6}$ m :

$$V_\ell = \frac{4}{3}\pi R_\ell^{3} \approx 2{,}2\times 10^{19}\ \text{m}^{3}$$

$$m_\ell = \rho V_\ell \approx 6{,}7\times 10^{22}\ \text{kg}$$

$$g_\ell = \frac{Gm_\ell}{R_\ell^{2}} \approx 1{,}5\ \text{m/s}^{2}$$

$$\frac{g_\ell}{g_t} = \frac{1{,}5}{9{,}8} \approx 0{,}15 \approx \frac{1}{6}$$

**La pesanteur à la surface de la Lune vaut environ 1,5 m/s², soit le sixième de la pesanteur terrestre.**

> [!PIEGE]
> Ne pas oublier le facteur $4\pi/3$ dans le volume, ni d'exprimer le rayon en mètres avant le calcul.

**I.B — La mesure moderne de la distance Terre-Lune.**

### Q7
> [!INDICATION]
> Suivre un plan de phase constante pour trouver le sens de propagation. Quel vecteur donne la direction de polarisation ?

> [!INDICATION]
> L'argument du cosinus est sans dimension. En déduire les unités de $\omega$ et de $k$.

#### Solution
$\vec{E_i} = E_0\cos(\omega t - kx)\,\vec{e_y}$ est une **onde plane progressive sinusoïdale** se propageant vers les $x$ croissants, **polarisée rectilignement** selon $\vec{e_y}$.

$E_0$ : amplitude du champ électrique (V/m) ; $\omega$ : pulsation (rad/s, $T = 2\pi/\omega$) ; $k$ : nombre d'onde (rad/m, $\lambda = 2\pi/k$, $k = \omega/c$).

### Q8
> [!INDICATION]
> Miroir métallique parfait en $x = L$ : $\vec{E}$ nul dans le métal ; la composante tangentielle de $\vec{E}$ est continue à l'interface (relation de passage), donc le champ tangentiel total s'annule en $x = L$.

> [!INDICATION]
> L'onde réfléchie se propage vers les $x$ décroissants : même forme en $\omega t + kx$, amplitude et phase ajustées pour que $\vec{E_r}(L,t) = -\vec{E_i}(L,t)$.

#### Solution
En $x = L$, avec $\vec{n}_{12} = \vec{e_x}$ : la continuité de la composante tangentielle impose $\vec{E}_{t,\text{air}}(L) = \vec{E}_{t,\text{métal}} = 0$. Le champ réfléchi vaut donc :

$$\vec{E_r}(x,t) = -E_0\cos(\omega t + kx - 2kL)\,\vec{e_y}$$

car en $x = L$ : $\vec{E_r}(L,t) = -E_0\cos(\omega t - kL)\,\vec{e_y} = -\vec{E_i}(L,t)$. (La composante normale de $\vec{E}$ étant nulle, la charge surfacique $\sigma = \varepsilon_0(E_{n,\text{métal}} - E_{n,\text{air}})$ est nulle.)

### Q9
> [!INDICATION]
> Appliquer la relation de structure d'une onde plane progressive à chaque onde séparément. Quel est le vecteur unitaire de propagation dans chaque cas ?

#### Solution
Pour chaque onde plane progressive, $\vec{B}=\vec{u}\wedge\vec{E}/c$, avec $\vec{u}=\vec{e_x}$ à l'aller et $\vec{u}=-\vec{e_x}$ au retour. Puisque $\vec{e_x}\wedge\vec{e_y}=\vec{e_z}$, les deux changements de signe à la réflexion se compensent dans le produit vectoriel.

$$\vec{B_i}(x,t) = \frac{E_0}{c}\cos(\omega t - kx)\,\vec{e_z}$$

$$\vec{B_r}(x,t) = \frac{E_0}{c}\cos(\omega t + kx - 2kL)\,\vec{e_z}$$

(On peut aussi les retrouver par $\overrightarrow{\mathrm{rot}}\,\vec{E} = -\partial\vec{B}/\partial t$.)

> [!METHODE]
> Pour une onde plane se propageant selon $+\vec{u}$ : $\vec{B} = \frac{1}{c}\vec{u}\wedge\vec{E}$ ; le triplet $(\vec{E},\vec{B},\vec{u})$ est direct. Au changement de sens de propagation, $\vec{u}\to-\vec{u}$ inverse le signe relatif de $\vec{B}$.

### Q10
> [!INDICATION]
> Sommer $\vec{E_i}$ et $\vec{E_r}$ (idem pour $\vec{B}$) et factoriser avec les formules de Simpson $\cos A \pm \cos B$.

> [!INDICATION]
> Vérifier le nœud de $\vec{E}$ en $x = L$ ; commenter amplitude, phase et le caractère stationnaire.

#### Solution
Avec $A = \omega t - kx$ et $B = \omega t + kx - 2kL$ :

$$E_y(x,t) = E_0(\cos A - \cos B) = -2E_0\,\sin\bigl(k(L-x)\bigr)\,\sin(\omega t - kL)$$

$$B_z(x,t) = \frac{E_0}{c}(\cos A + \cos B) = \frac{2E_0}{c}\,\cos\bigl(k(L-x)\bigr)\,\cos(\omega t - kL)$$

**C'est une onde stationnaire.** Les amplitudes locales sont $2E_0|\sin(k(L-x))|$ pour $\vec{E}$ et $(2E_0/c)|\cos(k(L-x))|$ pour $\vec{B}$.

Les champs sont en quadrature temporelle et spatiale. Les nœuds de $\vec{E}$, dont celui imposé en $x = L$, sont les ventres de $\vec{B}$, et réciproquement.

> [!METHODE]
> Onde réfléchie sur un conducteur parfait : superposer incident et réfléchi avec $\cos A \pm \cos B$ ; le champ électrique a toujours un nœud sur le métal, le champ magnétique un ventre (courant surfacique).

### Q11
> [!INDICATION]
> Utiliser $\vec{\Pi} = \vec{E}\wedge\vec{B}/\mu_0$ et $\vec{e_y}\wedge\vec{e_z} = \vec{e_x}$. Transformer les produits de sinus et de cosinus avant de moyenner.

> [!INDICATION]
> Suivre l'énergie d'une onde sur un aller-retour dans une cavité dont un miroir est partiellement transparent.

#### Solution
Avec les champs de Q10, on a $\vec{\Pi}=E_yB_z\,\vec{e_x}/\mu_0$. En utilisant deux fois $2\sin u\cos u=\sin(2u)$, on obtient

$$\vec{\Pi}(x,t) = -\frac{E_0^{2}}{\mu_0 c}\,\sin\bigl(2k(L-x)\bigr)\,\sin\bigl(2(\omega t - kL)\bigr)\,\vec{e_x}$$

Le facteur temporel effectue deux périodes pendant $T=2\pi/\omega$. Sa moyenne est donc nulle.

$$\langle\vec{\Pi}\rangle_T = \vec{0}$$

En onde stationnaire parfaite, pas de transport net d'énergie. **Un miroir partiellement réfléchissant sert de coupleur de sortie** : il extrait une fraction de la puissance, c'est le faisceau laser de la télémétrie. **L'amplificateur optique fournit le gain qui compense les pertes** (transmission de sortie, absorption). En régime établi, l'énergie fournie sur un aller-retour compense exactement l'énergie perdue.

> [!PIEGE]
> Au démarrage, le gain doit dépasser les pertes pour que l'amplitude croisse. Dans une cavité idéale sans pertes, une onde déjà présente peut subsister sans amplificateur.

### Q12
> [!INDICATION]
> La cavité a deux miroirs (en $x = 0$ et $x = L$) : $\vec{E}$ doit s'annuler aux deux extrémités. Appliquer la condition en $x = 0$ à la forme de Q10.

#### Solution
Dans le modèle des miroirs parfaits, $E_y(0,t) = -2E_0\sin(kL)\sin(\omega t - kL)$ est nul pour tout $t$ si et seulement si $\sin(kL) = 0$, soit $k_nL = n\pi$. Avec $k_n=2\pi\nu_n/c$, on obtient

$$\nu_n = \frac{n\,c}{2L}$$

(avec $n\in\mathbb{N}^{*}$) : ce sont les **modes longitudinaux** de la cavité — on ne peut pas y faire osciller n'importe quelle fréquence.

> [!METHODE]
> Condition de résonance d'une cavité : la longueur $L$ contient un nombre entier de demi-longueurs d'onde, $L = n\lambda/2$, soit $\nu_n = nc/(2L)$.

### Q13
> [!INDICATION]
> Utiliser la relation entre longueur d'onde, célérité et fréquence dans le vide, puis situer le résultat dans le spectre électromagnétique.

#### Solution
$$\lambda = \frac{1\,064\ \text{nm}}{2} = 532\ \text{nm} \approx 5{,}3\times10^{-7}\ \text{m}.$$

Comme $\lambda\nu=c$ dans le vide, le doublement de la fréquence divise la longueur d'onde par deux. **La lumière obtenue est visible, dans le vert.**

### Q14
> [!INDICATION]
> Quelle distance la lumière parcourt-elle entre l'émission et la réception de l'impulsion ? Comparer le résultat à celui de la Q5.

#### Solution
La lumière parcourt $2d$ pendant la durée moyenne $\Delta t=2{,}56$ s d'un aller-retour.

$$\begin{aligned}
d &= \frac{c\,\Delta t}{2}\\
  &\approx \frac{3{,}0\times 10^{8}\times 2{,}56}{2}\ \text{m}\\
  &\approx 3{,}8\times 10^{5}\ \text{km}.
\end{aligned}$$

**Comparaison.** La distance mesurée est environ 3,8 fois celle de la Q5, obtenue avec l'angle d'Aristarque et le diamètre réel. Pour un diamètre donné, la distance est inversement proportionnelle à l'angle apparent aux petits angles. L'angle de 2° au lieu d'environ 0,5° explique donc la sous-estimation.

> [!PIEGE]
> Dans un aller-retour, la lumière parcourt $2d$ : ne pas oublier le facteur 1/2 dans $d = c\Delta t/2$.

## Partie II — Les origines de la Lune

**Rappel de cours.** *Rotation uniforme autour d'un axe fixe.* Dans le référentiel en rotation, la force d'entraînement est centrifuge et s'annule sur l'axe. La force de Coriolis s'annule au repos relatif. La latitude $\lambda$ est mesurée à partir de l'équateur, la colatitude $\theta$ à partir de l'axe orienté vers le nord.

*Pesanteur effective et équipotentielles.* À l'équilibre, la surface libre du liquide est une équipotentielle du potentiel effectif, somme des potentiels gravitationnel et centrifuge.

*Thermique* : loi de Stefan-Boltzmann (flux surfacique $P = \sigma T^{4}$, puissance totale $4\pi R^{2}\sigma T^{4}$ pour une sphère), albédo (fraction réfléchie), loi de Fourier $\vec{j} = -\lambda\overrightarrow{\mathrm{grad}}\,T$, équation de la chaleur $\partial T/\partial t = D\Delta T$ avec $D = \lambda/(\rho c)$ en m²/s, conservation du flux à chaque interface, laplacien radial $\Delta T = \frac{1}{r^2}\frac{\partial}{\partial r}(r^2\frac{\partial T}{\partial r})$.

**II.A — La théorie de la fission.**

### Q15
> [!INDICATION]
> Comparer les masses volumiques moyennes Lune/Terre et se demander d'où vient la densité élevée de la Terre (noyau de fer) ; quelle densité aurait un morceau arraché aux couches superficielles de la Terre ?

#### Solution
$\rho_\ell \approx 3{,}3\times 10^{3}$ kg/m³ contre $\rho_t \approx 5{,}5\times 10^{3}$ kg/m³. La densité élevée de la Terre vient de son noyau de fer ; le manteau, lui, a une densité voisine de celle de la Lune. Si la Lune provient de la Terre encore liquide (fission), elle est faite de matériau mantellique : **sa plus faible densité est un argument en faveur de la fission** (origine terrestre). La densité seule ne permet pas de déterminer son origine.

### Q16
> [!INDICATION]
> Distinguer le mouvement du référentiel et celui de la roche par rapport au sol.

> [!INDICATION]
> Pour le terme d'entraînement, considérer le mouvement circulaire du point du sol qui coïncide avec la roche.

#### Solution
On prend le référentiel géocentrique d'origine $O$ supposé galiléen. Le référentiel terrestre tourne par rapport à lui à vitesse angulaire constante $\vec{\Omega}=\Omega\,\vec e_z$ autour de l'axe polaire. On note $P$ la position de la roche de masse $m$.

La **force d'inertie d'entraînement** est $\vec F_{ie}=-m\,\vec a_e$, où $\vec a_e$ est l'accélération, dans le référentiel galiléen, du point fixe du référentiel terrestre qui coïncide avec $P$ à l'instant considéré. La rotation uniforme donne

$$\vec{F}_{ie} = -m\,\vec{\Omega}\wedge(\vec{\Omega}\wedge\overrightarrow{OP}) = m\Omega^{2}s\,\vec e_s$$

Cette force est **centrifuge**. La distance à l'axe est $s$ et $\vec e_s$ est le vecteur unitaire radial cylindrique dirigé vers l'extérieur.

Pour une vitesse $\vec v_r$ de la roche mesurée dans le référentiel terrestre, la **force d'inertie de Coriolis** vaut

$$\vec{F}_{ic} = -2m\,\vec{\Omega}\wedge\vec{v}_r$$

Elle est nulle pour une roche immobile dans ce référentiel.

> [!PIEGE]
> Un mouvement relatif ne suffit pas toujours à faire apparaître la force de Coriolis. Le produit vectoriel s'annule aussi pour une vitesse parallèle à l'axe de rotation.

### Q17
> [!INDICATION]
> Abaisser la perpendiculaire de la roche sur l'axe de rotation. Où se place l'angle de latitude $\lambda$ ? En déduire la distance à l'axe et projeter la force centrifuge dans la base sphérique.

#### Solution
À la latitude $\lambda$, la colatitude vaut $\theta=\pi/2-\lambda$. En assimilant la Terre à une sphère de rayon $R_t$, la distance à l'axe vaut $s=R_t\cos\lambda$. Comme $\vec e_\theta$ est orienté vers le sud,

$$\vec e_s=\cos\lambda\,\vec e_r+\sin\lambda\,\vec e_\theta.$$

La roche est au repos, donc la force de Coriolis est nulle. On additionne l'attraction terrestre $-mg_0\vec e_r$ avec $g_0=GM_t/R_t^2$, la réaction du sol $\vec N$ et la force centrifuge $m\Omega^2s\,\vec e_s$. À l'équilibre,

$$\vec{N} - m\,g_0\,\vec{e_r} + m\,\Omega^{2}R_t\cos\lambda\,\vec e_s = \vec{0}.$$

```text
       Nord                     N
        ↑ Ω                    ↗
        │                     /
      H ├········ s ········ P ───→ F centrifuge
        │                  ↙
        │                /   F gravitation
        │              /
        │            /
        │          /
        │        /
        │      /  λ
        │    /
        │  /
      O └────────────────────────── équateur
```

La réaction totale $\vec N$ s'oppose à la somme de l'attraction et de la force centrifuge. Sur une sphère, elle comporte en général une composante de frottement statique. Sur une surface liquide à l'équilibre, la normale elle-même s'écarte de la direction radiale.

Dans l'hémisphère nord représenté, la composante $m\Omega^2R_t\cos\lambda\sin\lambda$ de la force centrifuge selon $\vec e_\theta$ est dirigée vers l'équateur.

> [!METHODE]
> En référentiel non galiléen, écrire le PFD avec les forces réelles **plus** les forces d'inertie ; un solide au repos dans ce référentiel est en équilibre.

### Q18
> [!INDICATION]
> Comparer le potentiel effectif au pôle et à l'équateur. Quelle condition doit vérifier sa variation le long d'une surface liquide au repos ?

#### Solution
À l'équilibre, la pesanteur effective n'a pas de composante tangente à la surface libre du liquide, sinon celui-ci s'écoulerait. Son travail est donc nul le long de la surface, qui est une **équipotentielle**.

Le terme centrifuge $-\frac{1}{2}\Omega^2s^2$ abaisse le potentiel vers l'équateur. La matière s'y accumule, d'où la forme **aplatie aux pôles et renflée à l'équateur** de la figure 2. En négligeant l'effet de la déformation sur le champ gravitationnel, on écrit l'égalité des potentiels au pôle ($R_p$) et à l'équateur ($R_e$).

$$-\frac{GM_t}{R_p} = -\frac{GM_t}{R_e} - \frac{1}{2}\Omega^{2}R_e^{2}$$

On note $\Delta R=R_e-R_p$ l'écart appelé $\rho$ dans l'énoncé. On utilise $1/R_p-1/R_e=\Delta R/(R_pR_e)$ et on remplace $R_e$ et $R_p$ par $R_t$ dans les produits.

Pour la rotation actuelle, $\Omega=2\pi/(86\,400\ \text{s})$. On trouve

$$\Delta R = R_e - R_p \approx \frac{\Omega^{2}R_t^{2}}{2g_0} \approx 1{,}1\times 10^{4}\ \text{m} \approx 11\ \text{km}$$

(ordre de grandeur 10 km ; valeur réelle ≈ 21 km, le facteur 2 venant de la déformation de la répartition de masse elle-même).

> [!PIEGE]
> Pour retrouver le signe et le facteur $1/2$, vérifier que l'opposé de la dérivée du potentiel centrifuge $-\frac12\Omega^2s^2$ par rapport à $s$ redonne l'accélération $\Omega^2s$.

### Q19
> [!INDICATION]
> À l'équateur, projeter le bilan de Q17 sur $\vec{e_r}$. Quel signe doit garder la réaction normale d'un sol qui ne peut que pousser la roche ?

> [!INDICATION]
> Repérer le seuil de perte de contact puis relier la vitesse angulaire critique à la période.

#### Solution
À l'équateur, $\vec e_s=\vec e_r$ et $N - mg_0 + m\Omega^2R_t = 0$. Au seuil de décollement, $N = 0$, d'où $\Omega_c^2=g_0/R_t$. Avec $T_c=2\pi/\Omega_c$, on obtient

$$T_c = 2\pi\sqrt{\frac{R_t}{g_0}} = 2\pi\sqrt{\frac{6{,}4\times 10^{6}}{9{,}8}} \approx 5{,}1\times 10^{3}\ \text{s} \approx 1{,}4\ \text{h}$$

**Il faudrait tourner en ≈ 1,4 h, soit ≈ 17 fois plus vite qu'aujourd'hui (24 h).**

Pour une période plus courte, le maintien au sol exigerait une réaction négative. Au seuil, la vitesse $\Omega_cR_t=\sqrt{g_0R_t}$ est celle d'une orbite circulaire au ras du sol. Le décollement ne garantit donc pas l'échappement.

La fission exigerait une rotation initiale très rapide. La seule comparaison avec la période actuelle ne permet pas de l'exclure, car la rotation terrestre a pu ralentir.

> [!METHODE]
> Seuil de décollement à l'équateur d'un astre en rotation : la réaction du sol s'annule quand la composante centrifuge égale la gravitation, $g = \Omega^2R$, soit $T = 2\pi\sqrt{R/g}$ — à comparer à la période actuelle.

**II.B — La théorie de l'impact et la thermique de la Lune.**

### Q20
> [!INDICATION]
> Sur quelle surface la puissance du Soleil se répartit-elle à la distance $D_{s\ell}$ ? Quelle aire la Lune présente-t-elle aux rayons solaires ?

> [!INDICATION]
> Distinguer l'aire qui intercepte le rayonnement solaire de celle qui émet le rayonnement thermique. Tenir compte de l'albédo dans le bilan.

#### Solution
La puissance solaire $4\pi R_s^2\sigma T_s^4$ se répartit sur une sphère d'aire $4\pi D_{s\ell}^2$. La Lune intercepte le rayonnement sur un disque d'aire $\pi R_\ell^2$ et absorbe la fraction $1-A$ de la puissance reçue. On obtient ainsi la puissance absorbée

$$P_{abs} = (1-A)\,\pi R_\ell^{2}\,\sigma T_s^{4}\left(\frac{R_s}{D_{s\ell}}\right)^{2}$$

Toute la surface de la Lune, assimilée à un corps noir à $T_\ell$, rayonne la puissance

$$P_{\acute{e}m} = 4\pi R_\ell^{2}\sigma T_\ell^{4}$$

Puissance totale perdue :

$$P_{perdue} = P_{\acute{e}m} - P_{abs} \approx 10^{15}\ \text{W}\ \text{(donné)}$$

### Q21
> [!INDICATION]
> Énoncer la loi de Fourier locale avec les noms et unités de chaque grandeur.

> [!INDICATION]
> Distinguer le flux thermique, en watts, de sa densité surfacique. Quel signe traduit le sens spontané du transfert ?

#### Solution
$$\vec{j}_{th} = -\lambda\,\overrightarrow{\mathrm{grad}}\,T$$

$\vec{j}_{th}$ : densité de flux thermique (W/m²) ; $\lambda$ : conductivité thermique (W·m⁻¹·K⁻¹) ; $T$ : température (K). Le gradient de température s'exprime en $\text{K}\cdot\text{m}^{-1}$. Le flux va des zones chaudes vers les zones froides.

### Q22
> [!INDICATION]
> Appliquer le premier principe à une coquille comprise entre $r$ et $r+dr$. Exprimer les puissances traversant ses deux faces par la loi de Fourier. Comment intervient l'aire de chaque face ?

#### Solution
Dans chaque couche $i=1,2,3,4$, on suppose la diffusion purement radiale, sans source volumique ni mouvement de matière, y compris dans le noyau liquide. On note $\rho_i$ la masse volumique en kg/m³ et $c_i$ la capacité thermique massique en J·kg⁻¹·K⁻¹. La capacité thermique volumique $\rho_i c_i$ est en $\mathrm{J\,m^{-3}\,K^{-1}}$.

D'après la loi de Fourier, la puissance sortante à travers la sphère de rayon $r$ vaut

$$\Phi_i(r,t)=-4\pi r^2\lambda_i\frac{\partial T_i}{\partial r}(r,t).$$

Pour la coquille comprise entre $r$ et $r+dr$, la variation d'énergie interne par unité de temps est la différence entre les puissances entrante et sortante. Au premier ordre en $dr$,

$$\begin{aligned}
4\pi r^2dr\,\rho_i c_i\frac{\partial T_i}{\partial t}
&=\Phi_i(r,t)-\Phi_i(r+dr,t)\\
&=-\frac{\partial\Phi_i}{\partial r}\,dr.
\end{aligned}$$

Comme $\lambda_i$ est uniforme et constante, on obtient l'**équation de la chaleur** pour $T_i(r,t)$ en divisant par la capacité thermique de la coquille.

$$\frac{\partial T_i}{\partial t}=\frac{D_i}{r^2}\frac{\partial}{\partial r}\left(r^2\frac{\partial T_i}{\partial r}\right)=D_i\Delta T_i.$$

Le **coefficient de diffusion thermique** s'exprime en $\mathrm{m^2\,s^{-1}}$ et vaut

$$\boxed{D_i=\frac{\lambda_i}{\rho_i c_i}}.$$

> [!PIEGE]
> L'équation de la chaleur fait intervenir la capacité thermique **volumique** $\rho c$, pas la capacité massique seule ; l'unité de $D$ est bien le m²/s.

### Q23
> [!INDICATION]
> Repérer les trois interfaces internes sur la figure 3. Que devient le bilan de Q22 quand l'épaisseur de la coquille tend vers zéro ? À la surface, répartir la puissance nette de Q20 sur l'aire totale de la Lune.

#### Solution
D'après la figure 3, $R_\ell>R_2>R_3>R_4$. Une interface fixe sans source ni stockage d'énergie reçoit autant de puissance qu'elle en cède. À chaque interface interne, l'aire $4\pi r^2$ est commune aux deux couches. La continuité de la puissance de Q22 impose donc celle de la densité de flux radial.

- Croûte et manteau, en $r=R_2$

$$\lambda_1\frac{\partial T_1}{\partial r}\bigg|_{R_2} = \lambda_2\frac{\partial T_2}{\partial r}\bigg|_{R_2}$$

- Manteau et noyau liquide, en $r=R_3$

$$\lambda_2\frac{\partial T_2}{\partial r}\bigg|_{R_3} = \lambda_3\frac{\partial T_3}{\partial r}\bigg|_{R_3}$$

- Noyau liquide et graine, en $r=R_4$

$$\lambda_3\frac{\partial T_3}{\partial r}\bigg|_{R_4} = \lambda_4\frac{\partial T_4}{\partial r}\bigg|_{R_4}$$

À la surface, la puissance conduite vers l'extérieur égale la puissance nette perdue de Q20. En moyenne sur la sphère, avec $T_\ell=T_1(R_\ell,t)$,

$$\begin{aligned}
-\lambda_1\left.\frac{\partial T_1}{\partial r}\right|_{R_\ell}
&=\frac{P_{perdue}}{4\pi R_\ell^2}\\
&=\sigma T_\ell^4-\frac{1-A}{4}\,\sigma T_s^4\left(\frac{R_s}{D_{s\ell}}\right)^2.
\end{aligned}$$

Le facteur $1/4$ vient du rapport entre l'aire du disque qui intercepte le rayonnement solaire et celle de la sphère lunaire.

> [!METHODE]
> L'absence d'accumulation et de source à l'interface fixe impose l'égalité des flux. La continuité de la température suppose en outre un contact thermique parfait.

### Q24
> [!INDICATION]
> Suivre le trait noir de la figure 4 depuis le noyau liquide jusqu'au centre. Comment sa pente évolue-t-elle ?

> [!INDICATION]
> Quelle autre grandeur que la température faut-il connaître pour situer un point dans le diagramme de phases du fer ?

#### Solution
Sur la figure 4, le profil en trait plein s'aplatit vers le centre. La température continue d'augmenter dans la graine, mais plus lentement avec la profondeur.

La pression augmente elle aussi, ce qui élève la température de fusion du fer. Si cette température de fusion croît plus vite que la température locale, elle peut la dépasser à partir de la limite de la graine, située vers 1 490 km de profondeur. Le fer peut alors être liquide dans le noyau externe et solide au centre, bien que celui-ci soit plus chaud.

**Le profil est donc compatible avec une graine solide.** La figure ne donne pas la courbe de fusion qui permettrait de vérifier ce croisement.

### Q25
> [!INDICATION]
> Sur la figure 4, lire les extrémités des deux segments en pointillés. Passer de la profondeur $z$ au rayon $r=R_\ell-z$ avant de calculer les pentes.

#### Solution
La profondeur de l'interface est de 1 400 km. Pour $R_\ell=1\,750$ km, il vient $R_n=(1\,750-1\,400)\ \mathrm{km}=3{,}5\times10^5\ \mathrm{m}$.

Le **modèle en pointillés** de la figure 4 donne $T(0)=2\,000$ K au centre, $T(R_n)=1\,200$ K à l'interface et $T(R_\ell)=500$ K en surface. La valeur de 250 K en surface appartient au trait plein.

Avec $T_n(r)=a_n-b_n r$ et $T_r(r)=a_r-b_r r$, les températures décroissent avec le rayon. Les deux coefficients $b_n$ et $b_r$ sont donc positifs.

$$a_n=T(0)=2{,}0\times10^3\ \mathrm{K}$$

$$\begin{aligned}
b_n&=\frac{T(0)-T(R_n)}{R_n}\\
&=\frac{2\,000-1\,200}{3{,}5\times10^5}\ \mathrm{K\,m^{-1}}\\
&\approx 2{,}3\times10^{-3}\ \mathrm{K\,m^{-1}}
\end{aligned}$$

$$\begin{aligned}
b_r&=\frac{T(R_n)-T(R_\ell)}{R_\ell-R_n}\\
&=\frac{1\,200-500}{1{,}4\times10^6}\ \mathrm{K\,m^{-1}}\\
&=5{,}0\times10^{-4}\ \mathrm{K\,m^{-1}}
\end{aligned}$$

$$\begin{aligned}
a_r&=T(R_\ell)+b_r R_\ell\\
&=1\,375\ \mathrm{K}\\
&\approx 1{,}4\times10^3\ \mathrm{K}.
\end{aligned}$$

> [!METHODE]
> Conserver la valeur $1\,375$ K avant arrondi pour vérifier le raccord des deux segments. L'ordonnée à l'origine $a_r$ prolonge fictivement la droite de la roche jusqu'à $r=0$, hors de la couche rocheuse.

### Q26
> [!INDICATION]
> Découper chaque couche en coquilles sphériques d'épaisseur $dr$. Quels sont les deux intervalles d'intégration en rayon ?

#### Solution
On choisit l'énergie interne nulle à 0 K dans ce modèle à capacités thermiques constantes, sans changement de phase. On intègre la densité d'énergie $c_i T_i$ sur les deux volumes.

$$U=4\pi c_n\int_0^{R_n} T_n(r)r^2\,dr+4\pi c_r\int_{R_n}^{R_\ell}T_r(r)r^2\,dr.$$

En intégrant les termes en $r^2$ et $r^3$, on obtient l'expression suivante. L'énoncé fournit la valeur numérique, les capacités volumiques n'étant pas chiffrées.

$$U = 4\pi c_n\left(\frac{a_nR_n^{3}}{3} - \frac{b_nR_n^{4}}{4}\right) + 4\pi c_r\left(\frac{a_r(R_\ell^{3}-R_n^{3})}{3} - \frac{b_r(R_\ell^{4}-R_n^{4})}{4}\right) \approx 4{,}1\times 10^{28}\ \text{J}$$

($c_n, c_r$ : capacités thermiques volumiques du noyau et de la roche, supposées constantes.)

> [!METHODE]
> Avec une capacité thermique volumique $c_v$ indépendante de la température et la même référence d'énergie, on a $U = \int c_v T\,dV$. En symétrie sphérique, $dV = 4\pi r^2 dr$.

### Q27
> [!INDICATION]
> Reprendre les deux intégrales de la Q26. Quel facteur commun peut-on sortir des intégrales à l'équilibre thermique ?

> [!INDICATION]
> Pour le volume de la roche, penser à retrancher le volume du noyau de celui de la Lune.

#### Solution
La température uniforme $T_f$ se factorise. Chaque couche contribue proportionnellement à son volume, d'où $U_f=T_f(c_nV_n+c_rV_r)$, soit

$$U_f = T_f\left(c_n\frac{4\pi R_n^{3}}{3} + c_r\frac{4\pi(R_\ell^{3}-R_n^{3})}{3}\right)$$

Application numérique avec $T_f = 250$ K (donnée) : $\boxed{U_f \approx 1{,}4\times 10^{28}\ \text{J}}$.

### Q28
> [!INDICATION]
> Comparer les deux énergies internes et utiliser l'ordre de grandeur de la puissance nette donné en Q20. Convertir la durée en années et la comparer à l'âge du système solaire.

#### Solution
$$\Delta U = U - U_f = 2{,}7\times 10^{28}\ \text{J}.$$

En supposant constante la puissance nette perdue $P\approx10^{15}$ W (Q20) et en prenant une année de 365 jours, on trouve

$$\begin{aligned}
\tau &\approx \frac{\Delta U}{P}\\
&\approx 2{,}7\times 10^{13}\ \text{s}\\
&\approx 8{,}6\times 10^{5}\ \text{ans}.
\end{aligned}$$

**Cette durée de l'ordre de $10^6$ ans est très inférieure à l'âge du système solaire** (environ 4,6 milliards d'années). À ce rythme, la Lune aurait déjà refroidi, alors que son noyau est encore partiellement liquide.

Le rayonnement émis varie comme $T_\ell^4$. Pour obtenir la perte nette, il faut en retrancher la puissance solaire absorbée. Cette perte diminue donc quand la surface refroidit. De plus, la conduction à travers la croûte limite l'évacuation de la chaleur interne. Le modèle néglige aussi la radioactivité et la chaleur latente de cristallisation.

> [!PIEGE]
> Ne pas conclure « la Lune a dû refroidir en 10⁶ ans » sans discuter : le modèle suppose une perte constante de 10¹⁵ W, ce qui est faux en régime transitoire.

## Bilan

**Méthodes à retenir** :

- Astronomie géométrique : mois synodique et sidéral ($1/T_c = 1/T_\ell - 1/T_t$) ; à vitesse angulaire constante, distances ∝ durées (Aristarque) ; petits angles ($d \approx D/\theta$) ; $g = GM/R^2$ (Q1–Q6).
- Ondes électromagnétiques (Q7–Q11). Pour chaque onde plane progressive, $\vec{B} = \vec{u}\wedge\vec{E}/c$. Sur le métal parfait, $\vec{E_r}(L) = -\vec{E_i}(L)$. La superposition donne une onde stationnaire avec un nœud électrique en surface et un vecteur de Poynting $\vec{\Pi} = \vec{E}\wedge\vec{B}/\mu_0$ de moyenne nulle.
- Télémétrie (Q12–Q14). Les fréquences de la cavité valent $\nu_n = nc/(2L)$. Le doubleur de fréquence divise la longueur d'onde par deux. La durée d'aller-retour donne $d = c\Delta t/2$.
- Mécanique non galiléenne (Q15–Q19). La force centrifuge vaut $m\Omega^2s\,\vec e_s$ et la force de Coriolis est nulle au repos relatif. La surface libre est une équipotentielle du potentiel effectif, d'où $\Delta R\approx\Omega^2R_t^2/(2g_0)$. La réaction s'annule à l'équateur pour $T_c = 2\pi\sqrt{R_t/g_0}$.
- Thermique (Q20–Q23). L'interception du rayonnement solaire se fait sur $\pi R^2$, l'émission sur $4\pi R^2$. La loi de Fourier $\vec{j} = -\lambda\overrightarrow{\mathrm{grad}}T$ et le bilan local donnent $\partial T/\partial t=D\Delta T$, avec $D = \lambda/(\rho c)$ en m²/s. Le flux se conserve aux interfaces.
- Refroidissement (Q24–Q28). Comparer la température à la température de fusion locale pour la graine. Intégrer $U = \int c_vT\,dV$ par couche et estimer la durée par $\tau \approx \Delta U/P$.

**Pré-requis à revoir** : mouvement circulaire et vitesses angulaires relatives ; ondes planes progressives (structure $\vec{E},\vec{B},\vec{u}$) et ondes stationnaires ; référentiels non galiléens et forces d'inertie ; conduction thermique et équation de la chaleur ; bilans énergétiques.

**Questions classiques transposables** : Q2 (mois sidéral/synodique, classique), Q4–Q5 (méthode d'Aristarque), Q8–Q12 (onde stationnaire dans une cavité, très classique), Q18–Q19 (aplatissement et vitesse d'expulsion d'une planète tournante), Q22–Q23 (équation de la chaleur et conditions aux limites), Q26–Q28 (bilan thermique d'un astre).

**Grandeurs numériques de référence** (à vérifier dans vos calculs)

- Q1–Q6. $T_\ell \approx 28$ j et $D_t \approx 1{,}3\times 10^{4}$ km. L'éclipse donne $D_\ell \approx 4{,}2\times 10^{3}$ km (écart de 21 %). Avec le diamètre réel, on trouve $d \approx 1{,}0\times 10^{5}$ km, $m_\ell \approx 6{,}7\times 10^{22}$ kg et $g_\ell \approx 1{,}5$ m/s².
- Q13–Q14. $\lambda=532$ nm et $d\approx 3{,}8\times 10^{5}$ km.
- Q18–Q19. $\Delta R \approx 11$ km et $T_c \approx 1{,}4$ h, soit environ $1/17$ de la période actuelle.
- Q20–Q25. $P_{perdue} \approx 10^{15}$ W et $R_n = 3{,}5\times 10^{5}$ m. Le modèle affine relie les températures de 2 000 K, 1 200 K et 500 K du centre à la surface.
- Q26–Q28. $U \approx 4{,}1\times 10^{28}$ J, $U_f \approx 1{,}4\times 10^{28}$ J et $\tau \approx 8{,}6\times 10^{5}$ ans.
