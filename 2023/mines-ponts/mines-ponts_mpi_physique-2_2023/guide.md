# Mines-Ponts MPI — Physique 2 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Physique II de la filière MPI (concours Mines-Télécom et Centrale-Supélec cycle international), session 2023 : **3 heures**, calculatrice et tout dispositif électronique interdits, énoncé de 6 pages, **28 questions** réparties en deux parties largement indépendantes, sur le thème « La Lune, notre satellite ». Toutes les applications numériques sont à rendre avec **2 chiffres significatifs** ; les constantes utiles (G, ε₀, μ₀, loi de Stefan-Boltzmann, gradient et laplacien en sphériques) sont fournies en fin de sujet.

**Découpage et notions mobilisées** :

- **Partie I — Les caractéristiques de la Lune et de son orbite (Q1–Q14)**. Sous-partie I.A : les mesures d'Aristarque de Samos et d'Ératosthène — astronomie géométrique élémentaire (mois sidéral et mois synodique, circonférence puis diamètre terrestre, rapport des diamètres Terre/Lune, distance Terre-Lune, masse et pesanteur lunaires). Sous-partie I.B : la télémétrie laser moderne — ondes électromagnétiques planes dans le vide (réflexion sur un miroir métallique parfait, onde stationnaire, vecteur de Poynting et sa moyenne, fréquences propres d'une cavité optique à deux miroirs), doubleur de fréquence, mesure aller-retour de la distance Terre-Lune.
- **Partie II — Les origines de la Lune (Q15–Q28)**. Sous-partie II.A : la théorie de la fission de Darwin — mécanique du point dans le référentiel terrestre non galiléen (forces d'inertie d'entraînement et de Coriolis, bilan des forces à la latitude θ, aplatissement d'une planète en rotation, condition d'expulsion à l'équateur). Sous-partie II.B : la théorie de l'impact et la thermique de la Lune — rayonnement (loi de Stefan-Boltzmann, albédo), conduction (loi de Fourier), équation de la chaleur et coefficient de diffusion, conditions de conservation du flux aux interfaces, puis un modèle simplifié affine à deux couches pour l'énergie interne et le temps de refroidissement.

**Difficulté et gestion du temps** : 3 h pour 28 questions, soit environ 6 minutes par question — il faut avancer sans se bloquer. Les questions très abordables, à ne pas manquer : Q1–Q3 (proportions et géométrie simples), Q6–Q7, Q13–Q14 (résultats quasi immédiats), Q16–Q17, Q21, Q25–Q28 (formules directes). Les questions un peu plus longues mais sûres : Q4–Q5, Q8–Q12 (calculs d'ondes guidés), Q18–Q19, Q20, Q22–Q23. Prévoir un schéma au propre pour Q4 et Q17. Les deux parties étant largement indépendantes, on peut commencer par celle où l'on est le plus à l'aise, et la télémétrie laser (I.B) peut se traiter indépendamment de l'antiquité (I.A).

**Limite de la source** : extraction texte sans OCR ; les figures 1 à 4 (cavité optique, étapes de la fission, structure interne, profil de température T(r)) sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte, la limite étant signalée.

## Partie I — Les caractéristiques de la Lune et de son orbite

**Rappel de cours.** *Mois sidéral et mois synodique* : la Lune tourne autour de la Terre en même sens que la Terre autour du Soleil ; entre deux nouvelles lunes, la Lune doit « rattraper » le déplacement angulaire de la direction Terre-Soleil, d'où $1/T_{\text{synodique}} = 1/T_{\text{sidéral}} - 1/T_{\text{Terre}}$. *Ondes électromagnétiques planes dans le vide* : $\vec{B} = \frac{1}{c}\vec{u}\wedge\vec{E}$ avec $\vec{u}$ vecteur de propagation ; à une interface avec un métal parfait, $\vec{E}$ est nul dans le métal et sa composante tangentielle est continue (donc nulle en surface) ; superposition de deux ondes de sens opposés = onde stationnaire ; vecteur de Poynting $\vec{\Pi} = \vec{E}\wedge\vec{B}/\mu_0$, de moyenne nulle en onde stationnaire parfaite ; une cavité à deux miroirs impose des nœuds de $\vec{E}$ aux deux extrémités, d'où des fréquences quantifiées. *Relations de passage à une interface* : composante tangentielle de $\vec{E}$ continue, composante normale discontinue de $\sigma/\varepsilon_0$.

**I.A — La Lune dans l'antiquité.**

### Q1
> [!INDICATION]
> La Terre fait un tour complet autour du Soleil en un an ; rapporter la durée du cycle lunaire (30 jours) à cette période.

> [!INDICATION]
> Une fraction d'orbite = un angle proportionnel à la durée : convertir éventuellement en degrés.

#### Solution
Période de révolution de la Terre : $T_t = 1$ an $\approx 365$ jours. Fraction de l'orbite parcourue pendant un cycle lunaire $T_c = 30$ jours :

$$\alpha = \frac{T_c}{T_t} = \frac{30}{365} \approx 8{,}2\times 10^{-2}$$

soit environ 1/12 de l'orbite, c'est-à-dire un angle d'environ $360°/12 \approx 29°$.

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
> Circonférence = fraction × 800 km, puis diamètre = circonférence / π.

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
> Les 2 h passées dans l'ombre correspondent à la traversée du diamètre de l'ombre de la Terre à la distance de la Lune, que l'on assimile au diamètre terrestre. Conclure sur $D_\ell/D_t$, calculer l'écart relatif avec 3 500 km.

#### Solution
En 1 h le centre de la Lune parcourt $D_\ell$ ; en 2 h il parcourt $2D_\ell$, distance égale au diamètre de l'ombre terrestre à la distance de la Lune, soit environ $D_t$ :

$$2D_\ell = D_t$$

$$\boxed{D_\ell = \frac{D_t}{2} \approx 6{,}4\times 10^{3}\ \text{km}}$$

```
        Soleil
          →   //////// ombre de la Terre (≈ D_t à la distance de la Lune)
   Terre ●=======================►  cône d'ombre
                 la Lune met 2 h à traverser l'ombre, 1 h à parcourir son propre diamètre
```

Écart relatif avec le diamètre réel $3{,}5\times 10^{3}$ km :

$$\frac{6{,}4\times 10^{3} - 3{,}5\times 10^{3}}{3{,}5\times 10^{3}} \approx 0{,}82$$

**Commentaire** : Aristarque surestime le diamètre lunaire d'environ 82 % (il trouve $D_\ell/D_t \approx 1/2$ au lieu de ≈ 0,27). L'ordre de grandeur est bon, mais le rapport 2 h/1 h est grossier et le cône d'ombre est en réalité plus étroit que la Terre à la distance de la Lune (convergence du cône + pénombre négligée).

> [!METHODE]
> En astronomie géométrique ancienne, les rapports de durées remplacent les mesures d'angles : à vitesse angulaire constante, distance parcourue ∝ durée.

### Q5
> [!INDICATION]
> Le diamètre lunaire vu sous l'angle $2\alpha = 2°$ depuis la Terre : écrire $\tan(2\alpha) = D_\ell/d$, puis utiliser les petits angles.

#### Solution
Avec $D_\ell = 3{,}5\times 10^{3}$ km et $2\alpha = 2° = 2\pi/180 = 3{,}5\times 10^{-2}$ rad :

$$d = \frac{D_\ell}{\tan 2\alpha} \approx \frac{D_\ell}{2\alpha} = \frac{3{,}5\times 10^{3}}{3{,}5\times 10^{-2}} \approx 1{,}0\times 10^{5}\ \text{km}$$

**Aristarque trouve $d \approx 1{,}0\times 10^{8}$ m**, soit environ 4 fois moins que la distance réelle (3,84×10⁵ km) — cohérent avec un diamètre angulaire 2° quatre fois trop grand (réel ≈ 0,5°), ce que le sujet rappelle.

### Q6
> [!INDICATION]
> Masse = masse volumique × volume de la sphère lunaire ; pesanteur lunaire $g_\ell = GM_\ell/R_\ell^{2}$ avec G fourni en fin de sujet.

> [!INDICATION]
> « Quelques tonnes par mètre cube » : prendre ρ ≈ 3 t/m³ = 3,0×10³ kg/m³, puis comparer $g_\ell$ à $g_t = 9,8$ m/s².

#### Solution
Avec $\rho \approx 3$ t/m³ $= 3{,}0\times 10^{3}$ kg/m³ et $R_\ell = 1{,}75\times 10^{6}$ m :

$$V_\ell = \frac{4}{3}\pi R_\ell^{3} \approx 2{,}2\times 10^{19}\ \text{m}^{3}$$

$$m_\ell = \rho V_\ell \approx 6{,}7\times 10^{22}\ \text{kg}$$

$$g_\ell = \frac{Gm_\ell}{R_\ell^{2}} \approx 1{,}5\ \text{m/s}^{2}$$

$$\frac{g_\ell}{g_t} = \frac{1{,}5}{9{,}8} \approx 0{,}15 \approx \frac{1}{6}$$

**La pesanteur à la surface de la Lune vaut environ 1,5 m/s², soit le sixième de la pesanteur terrestre.**

> [!PIEGE]
> Ne pas oublier le facteur 4/3π dans le volume, ni d'exprimer le rayon en mètres avant le calcul.

### Q7
> [!INDICATION]
> Lire la phase $\omega t - kx$ : sens de propagation, direction de polarisation, et signification de $E_0$, $\omega$, $k$ (avec les relations $\lambda = 2\pi/k$, $c = \omega/k$).

> [!INDICATION]
> Une onde « plane progressive sinusoïdale » se décrit par amplitude, direction de polarisation, sens de propagation, pulsation et nombre d'onde.

#### Solution
$\vec{E_i} = E_0\cos(\omega t - kx)\,\vec{e_y}$ est une **onde plane progressive sinusoïdale** se propageant vers les $x$ croissants, **polarisée rectilignement** selon $\vec{e_y}$. $E_0$ : amplitude du champ électrique (V/m) ; $\omega$ : pulsation (rad/s, $T = 2\pi/\omega$) ; $k$ : nombre d'onde (rad/m, $\lambda = 2\pi/k$, $k = \omega/c$).

**I.B — La mesure moderne de la distance Terre-Lune (télémétrie laser).**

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
> Pour une onde plane dans le vide, $\vec{B} = \frac{1}{c}\vec{u}\wedge\vec{E}$ avec $\vec{u} = +\vec{e_x}$ (incidente) ou $-\vec{e_x}$ (réfléchie) ; utiliser $\vec{e_x}\wedge\vec{e_y} = \vec{e_z}$.

#### Solution

$$\vec{B_i}(x,t) = \frac{E_0}{c}\cos(\omega t - kx)\,\vec{e_z}$$

$$\vec{B_r}(x,t) = \frac{E_0}{c}\cos(\omega t + kx - 2kL)\,\vec{e_z}$$

(On peut aussi les retrouver par $\overrightarrow{\mathrm{rot}}\,\vec{E} = -\partial\vec{B}/\partial t$.)

> [!METHODE]
> Pour une onde plane se propageant selon $+\vec{u}$ : $\vec{B} = \frac{1}{c}\vec{u}\wedge\vec{E}$ ; le triplet $(\vec{E},\vec{B},\vec{u})$ est direct. Au changement de sens de propagation, $\vec{u}\to-\vec{u}$ inverse le signe relatif de $\vec{B}$.

### Q10
> [!INDICATION]
> Sommer $\vec{E_i}$ et $\vec{E_r}$ (idem pour $\vec{B}$) et linéariser avec les formules de Simpson $\cos A \pm \cos B$.

> [!INDICATION]
> Vérifier le nœud de $\vec{E}$ en $x = L$ ; commenter amplitude, phase et le caractère stationnaire.

#### Solution
Avec $A = \omega t - kx$ et $B = \omega t + kx - 2kL$ :

$$E_y(x,t) = E_0(\cos A - \cos B) = -2E_0\,\sin\bigl(k(L-x)\bigr)\,\sin(\omega t - kL)$$

$$B_z(x,t) = \frac{E_0}{c}(\cos A + \cos B) = \frac{2E_0}{c}\,\cos\bigl(k(L-x)\bigr)\,\cos(\omega t - kL)$$

**Onde stationnaire** : enveloppes spatiales en $\sin(k(L-x))$ pour $\vec{E}$ et $\cos(k(L-x))$ pour $\vec{B}$ ; $\vec{E}$ et $\vec{B}$ en quadrature de phase temporelle (sinus/cosinus) et spatiale : les nœuds de $\vec{E}$ (nœud forcé en $x = L$ au contact du métal) sont les ventres de $\vec{B}$.

> [!METHODE]
> Onde réfléchie sur un conducteur parfait : superposer incident et réfléchi avec $\cos A \pm \cos B$ ; le champ électrique a toujours un nœud sur le métal, le champ magnétique un ventre (courant surfacique).

### Q11
> [!INDICATION]
> Vecteur de Poynting $\vec{\Pi} = \vec{E}\wedge\vec{B}/\mu_0$ ; utiliser $\vec{e_y}\wedge\vec{e_z} = \vec{e_x}$, puis moyenner sur une période (un sinus de pulsation double a une moyenne nulle).

> [!INDICATION]
> Interpréter : un miroir imparfait laisse sortir de la puissance (faisceau utile) ; l'amplificateur doit compenser les pertes pour entretenir l'oscillation.

#### Solution
$$\vec{\Pi}(x,t) = -\frac{E_0^{2}}{\mu_0 c}\,\sin\bigl(2k(L-x)\bigr)\,\sin\bigl(2(\omega t - kL)\bigr)\,\vec{e_x}$$

$$\langle\vec{\Pi}\rangle_T = \vec{0}$$

En onde stationnaire parfaite, pas de transport net d'énergie. **Un miroir partiellement réfléchissant sert de coupleur de sortie** : il extrait une fraction de la puissance, c'est le faisceau laser de la télémétrie. **L'amplificateur optique fournit le gain qui compense les pertes** (transmission de sortie, absorption) : c'est la condition d'entretien de l'oscillation laser (gain ≥ pertes).

> [!PIEGE]
> Ne pas dire que l'amplificateur « crée » l'onde : il ne fait qu'amplifier (émission stimulée) une onde déjà présente ; sans pertes à compenser, aucune oscillation entretenue.

### Q12
> [!INDICATION]
> La cavité a deux miroirs (en $x = 0$ et $x = L$) : $\vec{E}$ doit s'annuler aux deux extrémités. Appliquer la condition en $x = 0$ à la forme de Q10.

#### Solution
$E_y(0,t) = -2E_0\sin(kL)\sin(\omega t - kL)$ est nul pour tout $t$ si et seulement si $\sin(kL) = 0$, soit $k_nL = n\pi$. Les seules fréquences possibles sont :

$$\nu_n = \frac{n\,c}{2L}$$

(avec $n\in\mathbb{N}^{*}$) : ce sont les **modes longitudinaux** de la cavité — on ne peut pas y faire osciller n'importe quelle fréquence.

> [!METHODE]
> Condition de résonance d'une cavité : la longueur $L$ contient un nombre entier de demi-longueurs d'onde, $L = n\lambda/2$, soit $\nu_n = nc/2L$.

### Q13
> [!INDICATION]
> Un doubleur de fréquence double la fréquence, donc divise la longueur d'onde par deux ; situer le résultat dans le spectre électromagnétique.

#### Solution
$$\lambda = \frac{1\,064\ \text{nm}}{2} = 532\ \text{nm}$$

**532 nm est dans le domaine visible** (lumière verte) — c'est pourquoi le faisceau doublé est visible.

### Q14
> [!INDICATION]
> Aller-retour : la lumière parcourt $2d$ en $\tau = 2{,}56$ s, donc $d = c\tau/2$. Comparer à la valeur d'Aristarque (Q5).

#### Solution
$$d = \frac{c\tau}{2} = \frac{3{,}0\times 10^{8}\times 2{,}56}{2} = 3{,}8\times 10^{8}\ \text{m} \approx 3{,}8\times 10^{5}\ \text{km}$$

**Comparaison** : Aristarque avait trouvé $1{,}0\times 10^{5}$ km. La télémétrie donne ≈ 3,8 fois plus, cohérent avec le diamètre angulaire de 2° utilisé par Aristarque, environ 4 fois trop grand (réel ≈ 0,5°) : sa distance était donc ~4 fois trop faible. La valeur mesurée ≈ 384 000 km est la distance moyenne Terre-Lune.

> [!PIEGE]
> Dans un aller-retour, la lumière parcourt $2d$ : ne pas oublier le facteur 1/2 dans $d = c\tau/2$.

## Partie II — Les origines de la Lune

**Rappel de cours.** *Référentiel non galiléen en rotation* : forces d'inertie d'entraînement $\vec{F}_{ie} = -m\vec{\Omega}\wedge(\vec{\Omega}\wedge\overrightarrow{OP})$ (centrifuge, nulle sur l'axe) et de Coriolis $\vec{F}_{ic} = -2m\vec{\Omega}\wedge\vec{v}_r$ (nulle au repos relatif). En coordonnées sphériques de latitude $\theta$, le vecteur $\vec{e_\rho}$ (perpendiculaire à l'axe) se décompose en $\sin\theta\,\vec{e_r} + \cos\theta\,\vec{e_\theta}$. *Pesanteur effective et équipotentielles* : une surface liquide en rotation est une équipotentiale de $U_{\text{grav}} - \frac{1}{2}\Omega^{2}\rho^{2}$ (le potentiel centrifuge dérive de la force centrifuge). *Thermique* : loi de Stefan-Boltzmann (flux surfacique $P = \sigma T^{4}$, puissance totale $4\pi R^{2}\sigma T^{4}$ pour une sphère), albédo (fraction réfléchie), loi de Fourier $\vec{j} = -\lambda\overrightarrow{\mathrm{grad}}\,T$, équation de la chaleur $\partial T/\partial t = D\Delta T$ avec $D = \lambda/(\rho c)$ en m²/s, conservation du flux à chaque interface, laplacien radial $\Delta T = \frac{1}{r^2}\frac{\partial}{\partial r}(r^2\frac{\partial T}{\partial r})$.

**II.A — La théorie de la fission.**

### Q15
> [!INDICATION]
> Comparer les masses volumiques moyennes Lune/Terre et se demander d'où vient la densité élevée de la Terre (noyau de fer) ; quelle densité aurait un morceau arraché aux couches superficielles de la Terre ?

#### Solution
$\rho_\ell \approx 3{,}3\times 10^{3}$ kg/m³ contre $\rho_t \approx 5{,}5\times 10^{3}$ kg/m³. La densité élevée de la Terre vient de son noyau de fer ; le manteau, lui, a une densité voisine de celle de la Lune. Si la Lune provient de la Terre encore liquide (fission), elle est faite de matériau mantellique : **sa plus faible densité est un argument en faveur de la fission** (origine terrestre), contre la capture d'un corps formé ailleurs.

### Q16
> [!INDICATION]
> Lister les forces d'inertie d'un référentiel en rotation uniforme : entraînement (centrifuge) et Coriolis ; donner leurs expressions et leurs conditions d'annulation.

> [!INDICATION]
> Pour un vecteur rotation $\vec{\Omega}$ constant, $\vec{a}_e = \vec{\Omega}\wedge(\vec{\Omega}\wedge\overrightarrow{OP})$ ; développer en coordonnées cylindriques ($\rho$, $\vec{e_\rho}$).

#### Solution
Avec $\vec{\Omega} = \Omega\vec{e_z}$ constante :

$$\vec{F}_{ie} = -m\,\vec{\Omega}\wedge(\vec{\Omega}\wedge\overrightarrow{OP}) = m\Omega^{2}\rho\,\vec{e_\rho}$$

force **centrifuge**, où $\rho$ est la distance à l'axe et $\vec{e_\rho}$ le vecteur cylindrique radial dirigé vers l'extérieur ;

$$\vec{F}_{ic} = -2m\,\vec{\Omega}\wedge\vec{v}_r$$

force de **Coriolis**, nulle si le point est immobile dans le référentiel terrestre ($\vec{v}_r = 0$).

> [!PIEGE]
> La force de Coriolis n'est nulle que parce que la roche est **au repos dans le référentiel terrestre** ; dès qu'elle glisse, elle apparaît.

### Q17
> [!INDICATION]
> Bilan sur la roche au repos à la latitude θ : attraction gravitationnelle de la Terre, réaction du sol, force centrifuge (Coriolis nulle). Exprimer $\vec{e_\rho}$ dans la base sphérique.

#### Solution
Bilan : $-mg_0\vec{e_r}$ (attraction, $g_0 = GM_t/R_t^2$) + $\vec{N}$ (réaction normale) + $m\Omega^2R_t\sin\theta\,\vec{e_\rho}$ (centrifuge). Avec $\vec{e_\rho} = \sin\theta\,\vec{e_r} + \cos\theta\,\vec{e_\theta}$ :

$$\vec{N} - mg_0\,\vec{e_r} + m\Omega^{2}R_t\sin\theta\,\vec{e_\rho} = \vec{0}$$

```
        axe de rotation (Nord)
            ↑ Ω
            |      M  (latitude θ)
            |    /|
            |  /θ|
   ←──────●──────    e_r radial ; e_θ vers le sud ; e_ρ = sinθ e_r + cosθ e_θ
          Terre
  poids : -m g₀ e_r   ;   centrifuge : m Ω² R_t sinθ e_ρ   ;   réaction : N e_r
```

La composante de la centrifuge selon $\vec{e_\theta}$ ($m\Omega^2R_t\sin\theta\cos\theta$) pousse la roche vers l'équateur.

> [!METHODE]
> En référentiel non galiléen, écrire le PFD avec les forces réelles **plus** les forces d'inertie ; un solide au repos dans ce référentiel est en équilibre.

### Q18
> [!INDICATION]
> Une Terre liquide en rotation a une surface équipotentiale du potentiel effectif (gravitation + centrifuge) : le bourrelet équatorial en résulte. Pour l'écart ΔR, écrire l'égalité des potentiels effectifs au pôle et à l'équateur.

#### Solution
Le terme centrifuge $-\frac{1}{2}\Omega^2\rho^2$ abaisse le potentiel vers l'équateur : la matière s'y accumule → **ellipsoïde aplati aux pôles, renflé à l'équateur** (étape 2 de la figure 2). Égalité des potentiels au pôle ($R_p$) et à l'équateur ($R_e$) :

$$-\frac{GM_t}{R_p} = -\frac{GM_t}{R_e} - \frac{1}{2}\Omega^{2}R_e^{2}$$

d'où, avec $R_e\approx R_p\approx R_t$ :

$$\Delta R = R_e - R_p = \frac{\Omega^{2}R_t^{2}}{2g_0} \approx 1{,}1\times 10^{4}\ \text{m} \approx 11\ \text{km}$$

(ordre de grandeur 10 km ; valeur réelle ≈ 21 km, le facteur 2 venant de la déformation de la répartition de masse elle-même).

> [!PIEGE]
> Ne pas oublier que le potentiel centrifuge vaut $-\frac{1}{2}\Omega^2\rho^2$ (et non $-\Omega^2\rho^2$) : il dérive de la force $m\Omega^2\rho$.

### Q19
> [!INDICATION]
> À l'équateur, projeter le bilan de Q17 sur $\vec{e_r}$ : l'expulsion a lieu quand la réaction normale s'annule.

> [!INDICATION]
> $N = 0$ donne $\Omega_c^2 = g_0/R_t$ ; en déduire la période critique et la comparer aux 24 h actuels.

#### Solution
À l'équateur ($\vec{e_\rho} = \vec{e_r}$) : $N - mg_0 + m\Omega^2R_t = 0$. À la limite d'expulsion $N = 0$ :

$$T_c = 2\pi\sqrt{\frac{R_t}{g_0}} = 2\pi\sqrt{\frac{6{,}4\times 10^{6}}{9{,}8}} \approx 5{,}1\times 10^{3}\ \text{s} \approx 1{,}4\ \text{h}$$

**Il faudrait tourner en ≈ 1,4 h, soit ≈ 17 fois plus vite qu'aujourd'hui (24 h).** Commentaire : la Terre actuelle est très loin de cette limite ; la fission exigerait une planète primordiale tournant en ~1,4 h, incompatible avec la conservation du moment cinétique du système Terre-Lune — **la théorie de la fission n'est pas viable** (le « Pacifique » n'est pas une cicatrice d'expulsion).

> [!METHODE]
> Vitesse d'expulsion à l'équateur d'un astre en rotation : la réaction du sol s'annule quand la composante centrifuge égale la gravitation, $g = \Omega^2R$, soit $T = 2\pi\sqrt{R/g}$ — à comparer à la période actuelle.

**II.B — La théorie de l'impact et la thermique de la Lune.**

### Q20
> [!INDICATION]
> Flux solaire à la distance $D_{s\ell}$ : puissance du Soleil (Stefan-Boltzmann sur sa surface) répartie sur la sphère de rayon $D_{s\ell}$ ; la Lune intercepte ce flux sur sa section $\pi R_\ell^2$, et n'en absorbe que la fraction $1-A$. Émission : corps noir de surface $4\pi R_\ell^2$.

> [!INDICATION]
> « Puissance totale perdue » = rayonnée − absorbée. Attention aux surfaces : interception sur un disque ($\pi R^2$), émission sur toute la sphère ($4\pi R^2$).

#### Solution
Puissance absorbée :

$$P_{abs} = (1-A)\,\pi R_\ell^{2}\,\sigma T_s^{4}\left(\frac{R_s}{D_{s\ell}}\right)^{2}$$

Puissance rayonnée (corps noir à $T_\ell$) :

$$P_{\acute{e}m} = 4\pi R_\ell^{2}\sigma T_\ell^{4}$$

Puissance totale perdue :

$$P_{perdue} = P_{\acute{e}m} - P_{abs} \approx 10^{15}\ \text{W}\ \text{(donné)}$$

### Q21
> [!INDICATION]
> Énoncer la loi de Fourier locale avec les noms et unités de chaque grandeur.

> [!INDICATION]
> Le flux thermique est un vecteur surfacique (W/m²), colinéaire et opposé au gradient de température.

#### Solution
$$\vec{j}_{th} = -\lambda\,\overrightarrow{\mathrm{grad}}\,T$$

$\vec{j}_{th}$ : densité de flux thermique (W/m²) ; $\lambda$ : conductivité thermique (W·m⁻¹·K⁻¹) ; $T$ : température (K). Le flux va des zones chaudes vers les zones froides.

### Q22
> [!INDICATION]
> Bilan local d'énergie interne + loi de Fourier → équation de la chaleur ; exprimer le coefficient de diffusion $D = \lambda/(\rho c)$ et son unité ; écrire le laplacien en sphériques (fourni) pour $T(r)$.

#### Solution
$$\frac{\partial T}{\partial t} = D\,\Delta T$$

$$D = \frac{\lambda}{\rho c}\ \text{en}\ \text{m}^{2}/\text{s}$$

Par couche $i$ : $D_i = \lambda_i/(\rho_i c_i)$. En symétrie sphérique :

$$\Delta T = \frac{1}{r^{2}}\frac{\partial}{\partial r}\left(r^{2}\frac{\partial T}{\partial r}\right)$$

> [!PIEGE]
> L'équation de la chaleur fait intervenir la capacité thermique **volumique** $\rho c$, pas la capacité massique seule ; l'unité de $D$ est bien le m²/s.

### Q23
> [!INDICATION]
> Quatre interfaces : la surface et les trois interfaces internes entre les couches 1–4. En chacune, le flux radial $j_r = -\lambda\,\partial T/\partial r$ est conservé ; à la surface, il égale le flux net rayonné (Q20). Ajouter la continuité de T aux interfaces internes.

#### Solution
Avec $R_1 < R_2 < R_3$ les rayons des interfaces internes et $R_4 = R_\ell$ la surface :

$$\lambda_1\frac{\partial T_1}{\partial r}\bigg|_{R_3} = \lambda_2\frac{\partial T_2}{\partial r}\bigg|_{R_3}$$

$$\lambda_2\frac{\partial T_2}{\partial r}\bigg|_{R_2} = \lambda_3\frac{\partial T_3}{\partial r}\bigg|_{R_2}$$

$$\lambda_3\frac{\partial T_3}{\partial r}\bigg|_{R_1} = \lambda_4\frac{\partial T_4}{\partial r}\bigg|_{R_1}$$

$$-\lambda_1\frac{\partial T_1}{\partial r}\bigg|_{R_\ell} = \sigma T_1(R_\ell)^{4} - (1-A)\sigma T_s^{4}\left(\frac{R_s}{D_{s\ell}}\right)^{2}$$

plus $T_i(R_k) = T_{i+1}(R_k)$ aux interfaces internes. (Les valeurs des rayons $R_1, R_2, R_3$ figurent sur la figure 3, image non OCRisée : les équations sont posées symboliquement.)

> [!METHODE]
> Conservation du flux thermique à une interface entre deux milieux conducteurs : $\lambda_i\frac{\partial T_i}{\partial r} = \lambda_{i+1}\frac{\partial T_{i+1}}{\partial r}$ — la température, elle, y est continue.

### Q24
> [!INDICATION]
> Dans le noyau, comparer le profil $T(r)$ à la courbe de fusion du fer $T_f(r)$ : celle-ci croît avec la profondeur (la pression fait monter le point de fusion). Solide où $T < T_f$, liquide où $T > T_f$.

> [!INDICATION]
> L'existence d'une graine solide n'exige pas que tout le noyau soit sous la courbe de fusion : seule la zone centrale compte.

#### Solution
Le point de fusion du fer augmente avec la pression, donc avec la profondeur. Le profil de température du noyau (figure 4) est au-dessus de la courbe de fusion dans le noyau externe (liquide) et passe en dessous au voisinage du centre : **le noyau est liquide à l'extérieur, solide au centre — la graine**. Le profil n'est donc pas incompatible avec l'existence de la graine. (Figure 4 en image non OCRisée : c'est la comparaison $T(r)$ vs $T_f(r)$ qui fonde la réponse.)

### Q25
> [!INDICATION]
> Deux couches : roche de $R_n = R_\ell - 1400$ km à $R_\ell$, noyau de fer de 0 à $R_n$. Deux affines continues en $R_n$ ; exprimer $a_n, b_n, a_r, b_r$ en fonction de la température centrale, de la température d'interface et de la température de surface (lues sur le modèle pointillé de la figure 4).

#### Solution
$R_\ell = 1{,}75\times 10^{6}$ m et $R_n = 3{,}5\times 10^{5}$ m. Avec $T_c = T(0)$, $T_i = T(R_n)$, $T_s = T(R_\ell)$ :

$$a_n = T_c$$

$$b_n = \frac{T_c - T_i}{R_n}$$

$$b_r = \frac{T_s - T_i}{R_\ell - R_n}$$

$$a_r = T_s + b_r R_\ell$$

Les valeurs numériques de $T_s, T_i, T_c$ se lisent sur la figure 4 (image non OCRisée : non inventées ici). Contrainte déductible des Q26–Q27 : température moyenne pondérée $T_f\times(4{,}1/1{,}4) \approx 7{,}3\times 10^{2}$ K.

### Q26
> [!INDICATION]
> $U = \sum c_i\int T_i\,dV$ avec $dV = 4\pi r^2 dr$ ; calculer les intégrales $\int r^2 dr$ et $\int r^3 dr$ sur chaque couche.

#### Solution

$$U = 4\pi c_n\left(\frac{a_nR_n^{3}}{3} - \frac{b_nR_n^{4}}{4}\right) + 4\pi c_r\left(\frac{a_r(R_\ell^{3}-R_n^{3})}{3} - \frac{b_r(R_\ell^{4}-R_n^{4})}{4}\right) \approx 4{,}1\times 10^{28}\ \text{J}$$

($c_n, c_r$ : capacités thermiques volumiques du noyau et de la roche, supposées constantes.)

> [!METHODE]
> Énergie interne d'un corps à température non uniforme : $U = \int c_v T\,dV$ ; en symétrie sphérique, $dV = 4\pi r^2 dr$.

### Q27
> [!INDICATION]
> Refroidie à $T_f$ uniforme, l'énergie interne vaut $U_f = T_f \times$ capacité thermique totale des deux couches.

> [!INDICATION]
> Capacité thermique totale = $c_n V_n + c_r V_r$, avec $V_n = \frac{4}{3}\pi R_n^3$ et $V_r = \frac{4}{3}\pi(R_\ell^3 - R_n^3)$.

#### Solution

$$U_f = T_f\left(c_n\frac{4\pi R_n^{3}}{3} + c_r\frac{4\pi(R_\ell^{3}-R_n^{3})}{3}\right)$$

Application numérique avec $T_f = 250$ K (donnée) : $\boxed{U_f \approx 1{,}4\times 10^{28}\ \text{J}}$.

### Q28
> [!INDICATION]
> Temps ≈ énergie à évacuer / puissance perdue : $\tau \approx (U - U_f)/P$ avec $P \approx 10^{15}$ W ; convertir en années et comparer à l'âge du système solaire (≈ 4,6×10⁹ ans).

#### Solution
$$\Delta U = (4{,}1 - 1{,}4)\times 10^{28} = 2{,}7\times 10^{28}\ \text{J}$$

$$\tau \approx \frac{2{,}7\times 10^{28}}{10^{15}} = 2{,}7\times 10^{13}\ \text{s} \approx 8{,}5\times 10^{5}\ \text{ans} \approx 10^{6}\ \text{ans}$$

**Commentaire** : bien inférieur à l'âge du système solaire, ce modèle prédirait une Lune gelée depuis longtemps, ce qui contredit le noyau encore partiellement liquide. L'estimation est trop grossière : la puissance de perte n'est pas constante (elle décroît en $T^4$ et est limitée par la conduction dans la croûte), et les sources internes (radioactivité, chaleur latente de cristallisation) sont négligées.

> [!PIEGE]
> Ne pas conclure « la Lune a dû refroidir en 10⁶ ans » sans discuter : le modèle suppose une perte constante de 10¹⁵ W, ce qui est faux en régime transitoire.

## Bilan

**Méthodes à retenir** :

- Astronomie géométrique : mois synodique vs sidéral ($1/T_c = 1/T_\ell - 1/T_t$) ; à vitesse angulaire constante, distances ∝ durées (Aristarque) ; petits angles ($d = D/\theta$) ; $g = GM/R^2$ (Q1–Q6).
- Ondes EM : réflexion sur métal parfait (nœud de $\vec{E}$ en surface, $\vec{E_r}(L) = -\vec{E_i}(L)$) ; onde stationnaire par superposition ($\cos A \pm \cos B$) ; $\vec{B} = \vec{u}\wedge\vec{E}/c$ ; $\vec{\Pi} = \vec{E}\wedge\vec{B}/\mu_0$ de moyenne nulle en stationnaire ; cavité = modes $\nu_n = nc/2L$ ; doubleur de fréquence $\lambda/2$ ; télémétrie $d = c\tau/2$ (Q7–Q14).
- Mécanique non galiléenne : forces d'inertie (centrifuge $m\Omega^2\rho\vec{e_\rho}$, Coriolis nul au repos) ; surface = équipotentiale du potentiel effectif, aplatissement $\Delta R = \Omega^2R_t^2/2g_0$ ; expulsion quand la réaction s'annule : $T_c = 2\pi\sqrt{R_t/g_0}$ (Q15–Q19).
- Thermique : Stefan-Boltzmann (absorption sur $\pi R^2$, émission sur $4\pi R^2$, albédo) ; Fourier $\vec{j} = -\lambda\overrightarrow{\mathrm{grad}}T$ ; équation de la chaleur $D = \lambda/(\rho c)$ en m²/s ; continuité du flux aux interfaces ; comparaison $T(r)$/courbe de fusion pour la graine ; $U = \int c_vT\,dV$ ; temps de refroidissement $\tau \approx \Delta U/P$ (Q20–Q28).

**Pré-requis à revoir** : mouvement circulaire et vitesses angulaires relatives ; ondes planes progressives (structure $\vec{E},\vec{B},\vec{u}$) et ondes stationnaires ; référentiels non galiléens et forces d'inertie ; conduction thermique et équation de la chaleur ; bilans énergétiques.

**Questions classiques transposables** : Q2 (mois sidéral/synodique, classique), Q4–Q5 (méthode d'Aristarque), Q8–Q12 (onde stationnaire dans une cavité, très classique), Q18–Q19 (aplatissement et vitesse d'expulsion d'une planète tournante), Q22–Q23 (équation de la chaleur et conditions aux limites), Q26–Q28 (bilan thermique d'un astre).

**Grandeurs numériques de référence** (à vérifier dans vos calculs) : $T_\ell \approx 28$ j ; $D_t \approx 1{,}3\times 10^{4}$ km ; $D_\ell(\text{Aristarque}) \approx 6{,}4\times 10^{3}$ km (écart ≈ 82 %) ; $d(\text{Aristarque}) \approx 1{,}0\times 10^{5}$ km ; $m_\ell \approx 6{,}7\times 10^{22}$ kg, $g_\ell \approx 1{,}5$ m/s² ≈ $g_t/6$ ; $\nu_n = nc/2L$ ; $\lambda = 532$ nm ; $d = 3{,}8\times 10^{5}$ km ; $\Delta R \approx 11$ km ; $T_c \approx 1{,}4$ h (≈ 17× la période actuelle) ; $P_{perdue} \approx 10^{15}$ W ; $D = \lambda/(\rho c)$ en m²/s ; $R_n = 3{,}5\times 10^{5}$ m ; $U \approx 4{,}1\times 10^{28}$ J ; $U_f \approx 1{,}4\times 10^{28}$ J ; $\tau \approx 10^{6}$ ans.

**Limites** : les figures 1 à 4 sont des images non OCRisées dans la source texte. Q23 (rayons des interfaces, figure 3), Q24 et Q25 (profil de température et modèle pointillé, figure 4) sont traités par la méthode, avec les réponses déductibles du texte ; les valeurs à lire sur les figures ne sont pas inventées, et la revue détaille ces limites.
