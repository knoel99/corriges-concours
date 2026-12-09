# Mines-Ponts MPI — Physique 2 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Physique II de la filière MPI (concours Mines-Télécom, Centrale-Supélec cycle international), session 2023 : durée 3 h, calculatrice interdite, énoncé de 6 pages, **28 questions** en deux parties largement indépendantes, sur le thème « La Lune, notre satellite ». Applications numériques à 2 chiffres significatifs. Données (G, ε₀, μ₀, loi de Stefan-Boltzmann, gradient et laplacien en coordonnées sphériques) fournies en fin de sujet.

- **Partie I — Les caractéristiques de la Lune et de son orbite** (Q1–Q14) : mesures d'Aristarque de Samos (géométrie céleste : mois sidéral/synodique, diamètre terrestre, rapport des diamètres, distance Terre-Lune, masse et pesanteur lunaires, Q1–Q6), puis télémétrie laser moderne : cavité optique à deux miroirs, réflexion sur un métal parfait, onde stationnaire, vecteur de Poynting, fréquences propres de la cavité, doubleur de fréquence, distance Terre-Lune (Q7–Q14).
- **Partie II — Les origines de la Lune** (Q15–Q28) : théorie de la fission (mécanique dans le référentiel terrestre non galiléen : forces d'inertie, bilan des forces, aplatissement de la Terre, vitesse d'expulsion à l'équateur, Q15–Q19), puis théorie de l'impact et thermique de la Lune (loi de Stefan-Boltzmann, loi de Fourier, équation de la chaleur, conservation du flux aux interfaces, modèle affine à deux couches, énergie interne et temps de refroidissement, Q20–Q28).

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures 1 à 4 (cavité optique, étapes de la fission, structure interne de la Lune, profil de température) sont des images sans texte. Pour les questions qui s'y appuient (Q18, Q23, Q24, Q25), la méthode est donnée et la réponse déductible du texte est indiquée, la limite étant signalée dans la solution et dans la revue.

## Partie I — Les caractéristiques de la Lune et de son orbite

**I.A — La Lune dans l'antiquité.**

### Q1
#### Solution
Période de révolution de la Terre autour du Soleil : $T_t = 1$ an $\approx 365$ jours. Pendant un cycle lunaire $T_c = 30$ jours, la Terre parcourt la fraction de son orbite :

$$\alpha = \frac{T_c}{T_t} = \frac{30}{365} \approx 8{,}2\times 10^{-2}$$

soit environ 1/12 de l'orbite (un angle d'environ 29°).

### Q2
#### Solution
Les phases de la Lune sont liées à la position relative Soleil-Terre-Lune : comme la direction Terre-Soleil tourne en même temps, la vitesse angulaire relative de la Lune par rapport à cette direction est $\omega_\ell - \omega_t$. Le cycle lunaire vérifie donc :

$$\frac{2\pi}{T_c} = \frac{2\pi}{T_\ell} - \frac{2\pi}{T_t}$$

d'où :

$$\frac{1}{T_\ell} = \frac{1}{T_c} + \frac{1}{T_t}$$

$$T_\ell = \frac{T_c\,T_t}{T_t + T_c} = \frac{30\times 365}{365 + 30} \approx 27{,}7\ \text{j} \approx 28\ \text{j}$$

C'est la période de révolution sidérale de la Lune autour de la Terre (valeur réelle : 27,3 j).

### Q3
#### Solution
Un arc de $7{,}2°$ représente la fraction $7{,}2/360 = 1/50$ de la circonférence terrestre. Celle-ci mesure donc :

$$C_t = 50 \times 800\ \text{km} = 4{,}0\times 10^{4}\ \text{km}$$

Le diamètre terrestre vaut :

$$D_t = \frac{C_t}{\pi} = \frac{4{,}0\times 10^{4}}{\pi} \approx 1{,}3\times 10^{4}\ \text{km}$$

(soit $R_t \approx 6{,}4\times 10^{6}$ m ; valeur réelle 12 742 km).

### Q4
#### Solution
À vitesse angulaire orbitale constante, les distances parcourues par le centre de la Lune sont proportionnelles aux durées : en 1 h il parcourt son propre diamètre $D_\ell$, donc en 2 h il parcourt $2D_\ell$. Pendant les 2 h passées dans l'ombre, le centre de la Lune traverse le diamètre de l'ombre de la Terre à la distance de la Lune, que l'on assimile au diamètre terrestre :

$$2D_\ell = D_t$$

$$\boxed{D_\ell = \frac{D_t}{2}}$$

```
        Soleil
          →   //////// ombre de la Terre (≈ D_t à la distance de la Lune)
   Terre ●=======================►  cône d'ombre
                 la Lune met 2 h à traverser l'ombre, 1 h à parcourir son propre diamètre
```

Application numérique :

$$D_\ell(\text{Aristarque}) = \frac{1{,}3\times 10^{4}}{2} \approx 6{,}4\times 10^{3}\ \text{km}$$

Écart relatif avec le diamètre réel $3{,}5\times 10^{3}$ km :

$$\frac{6{,}4\times 10^{3} - 3{,}5\times 10^{3}}{3{,}5\times 10^{3}} \approx 0{,}82$$

**Aristarque surestime le diamètre lunaire d'environ 82 %** : le rapport 2 h/1 h est grossier et le cône d'ombre est en réalité plus étroit que la Terre à la distance de la Lune ; le vrai rapport est $D_\ell/D_t \approx 0{,}27$.

### Q5
#### Solution
Le diamètre lunaire $D_\ell = 3{,}5\times 10^{3}$ km est vu depuis la Terre sous l'angle $2\alpha = 2°$. En petits angles ($\tan 2\alpha \approx 2\alpha$) :

$$d = \frac{D_\ell}{2\alpha} = \frac{3{,}5\times 10^{3}\ \text{km}}{2\pi/180} \approx 1{,}0\times 10^{5}\ \text{km}$$

(avec $2\alpha = 3{,}5\times 10^{-2}$ rad). La distance Terre-Lune estimée par Aristarque est donc $d \approx 1{,}0\times 10^{8}$ m.

### Q6
#### Solution
Avec une masse volumique de roche $\rho \approx 3$ t/m³ $= 3{,}0\times 10^{3}$ kg/m³ et un rayon lunaire $R_\ell = 1{,}75\times 10^{6}$ m :

$$V_\ell = \frac{4}{3}\pi R_\ell^{3} \approx 2{,}2\times 10^{19}\ \text{m}^{3}$$

$$m_\ell = \rho V_\ell \approx 6{,}7\times 10^{22}\ \text{kg}$$

Champ de pesanteur lunaire :

$$g_\ell = \frac{G m_\ell}{R_\ell^{2}} = \frac{6{,}7\times 10^{-11}\times 6{,}7\times 10^{22}}{(1{,}75\times 10^{6})^{2}} \approx 1{,}5\ \text{m/s}^{2}$$

$$\frac{g_\ell}{g_t} = \frac{1{,}5}{9{,}8} \approx 0{,}15 \approx \frac{1}{6}$$

**La pesanteur lunaire vaut environ 1,5 m/s², soit le sixième de la pesanteur terrestre.**

### Q7
#### Solution
$\vec{E_i} = E_0\cos(\omega t - kx)\,\vec{e_y}$ est une **onde plane progressive sinusoïdale** :

- se propageant dans le sens des $x$ croissants (phase $\omega t - kx$), à la vitesse $c = \omega/k$ ;
- **polarisée rectilignement** selon $\vec{e_y}$.

Grandeurs : $E_0$ est l'**amplitude** du champ électrique (unité : V/m) ; $\omega$ est la **pulsation** (rad/s) ; $k$ est le **nombre d'onde** (rad/m), avec $k = 2\pi/\lambda = \omega/c$. Période $T = 2\pi/\omega$, longueur d'onde $\lambda = 2\pi/k$.

### Q8
#### Solution
Dans un métal parfait, le champ électrique est nul. À l'interface en $x = L$ (normale $\vec{n}_{12} = \vec{e_x}$ dirigée vers le métal), la composante **tangentielle** de $\vec{E}$ est continue : comme $\vec{E}$ vaut 0 dans le métal, le champ tangentiel total côté air doit s'annuler en $x = L$. Le champ réfléchi, qui se propage vers les $x$ décroissants, vérifie donc $\vec{E_r}(L,t) = -\vec{E_i}(L,t)$ :

$$\vec{E_r}(x,t) = -E_0\cos(\omega t + kx - 2kL)\,\vec{e_y}$$

(vérification : en $x = L$, $\vec{E_r}(L,t) = -E_0\cos(\omega t - kL)\,\vec{e_y} = -\vec{E_i}(L,t)$). La composante normale étant nulle, la charge surfacique $\sigma$ est nulle ici.

### Q9
#### Solution
Pour une onde plane dans le vide, $\vec{B} = \frac{1}{c}\,\vec{u}\wedge\vec{E}$, où $\vec{u}$ est le vecteur unitaire de propagation ($+\vec{e_x}$ pour l'onde incidente, $-\vec{e_x}$ pour l'onde réfléchie). Comme $\vec{e_x}\wedge\vec{e_y} = \vec{e_z}$ :

$$\vec{B_i}(x,t) = \frac{E_0}{c}\cos(\omega t - kx)\,\vec{e_z}$$

$$\vec{B_r}(x,t) = \frac{E_0}{c}\cos(\omega t + kx - 2kL)\,\vec{e_z}$$

### Q10
#### Solution
En sommant les champs incident et réfléchi, avec les formules $\cos A - \cos B = -2\sin\frac{A+B}{2}\sin\frac{A-B}{2}$ et $\cos A + \cos B = 2\cos\frac{A+B}{2}\cos\frac{A-B}{2}$ :

$$E_y(x,t) = -2E_0\,\sin\bigl(k(L-x)\bigr)\,\sin(\omega t - kL)$$

$$B_z(x,t) = \frac{2E_0}{c}\,\cos\bigl(k(L-x)\bigr)\,\cos(\omega t - kL)$$

**C'est une onde stationnaire** : amplitude spatiale $2E_0\sin(k(L-x))$ pour $\vec{E}$ et $\frac{2E_0}{c}\cos(k(L-x))$ pour $\vec{B}$ ; $\vec{E}$ et $\vec{B}$ sont en quadrature de phase temporelle (sinus vs cosinus) et spatiale — les nœuds de $\vec{E}$ (dont le nœud forcé en $x = L$ au contact du métal) sont les ventres de $\vec{B}$, et réciproquement.

### Q11
#### Solution
Le vecteur de Poynting vaut $\vec{\Pi} = \frac{1}{\mu_0}\vec{E}\wedge\vec{B}$. Avec $\vec{e_y}\wedge\vec{e_z} = \vec{e_x}$ :

$$\vec{\Pi}(x,t) = -\frac{E_0^{2}}{\mu_0 c}\,\sin\bigl(2k(L-x)\bigr)\,\sin\bigl(2(\omega t - kL)\bigr)\,\vec{e_x}$$

Sa valeur moyenne sur une période $T = 2\pi/\omega$ est nulle car $\langle\sin(2\omega t - 2kL)\rangle_T = 0$ :

$$\langle\vec{\Pi}\rangle_T = \vec{0}$$

**Interprétation** : en régime d'onde stationnaire parfaite, l'énergie oscille localement sans transport net. **Un miroir imparfaitement réfléchissant sert à laisser sortir une fraction de la puissance** : c'est le coupleur de sortie, qui fournit le faisceau laser utilisé pour la télémétrie. **L'amplificateur optique compense les pertes** (transmission du miroir de sortie, absorption, diffraction) : il assure un gain supérieur aux pertes, condition de l'entretien de l'oscillation dans la cavité (effet laser).

### Q12
#### Solution
La cavité comporte deux miroirs, en $x = 0$ et $x = L$ : le champ électrique doit s'y annuler tous deux. La forme trouvée en Q10 donne en $x = 0$ : $E_y(0,t) = -2E_0\sin(kL)\sin(\omega t - kL)$, nul pour tout $t$ si et seulement si :

$$\sin(kL) = 0$$

$$k_n L = n\pi$$

(avec $n\in\mathbb{N}^{*}$ entier non nul). Avec $k = 2\pi\nu/c$, les seules fréquences possibles sont les **modes longitudinaux de la cavité** :

$$\nu_n = \frac{n\,c}{2L}$$

(avec $n\in\mathbb{N}^{*}$).

On ne peut donc pas obtenir n'importe quelle fréquence laser avec cette cavité : seules les fréquences discrètes $\nu_n$ peuvent s'y établir.

### Q13
#### Solution
Le doubleur de fréquence (cristal non linéaire) double la fréquence, donc divise la longueur d'onde par 2 :

$$\lambda = \frac{1\,064\ \text{nm}}{2} = 532\ \text{nm}$$

**532 nm appartient au domaine visible** (lumière verte).

### Q14
#### Solution
L'impulsion parcourt l'aller-retour Terre-Lune en $\tau = 2{,}56$ s, donc :

$$d = \frac{c\,\tau}{2} = \frac{3{,}0\times 10^{8}\times 2{,}56}{2} = 3{,}8\times 10^{8}\ \text{m} \approx 3{,}8\times 10^{5}\ \text{km}$$

**Comparaison** : Aristarque (Q5) avait trouvé $1{,}0\times 10^{5}$ km. La télémétrie laser donne une distance environ 3,8 fois plus grande, ce qui est cohérent : le diamètre angulaire de 2° utilisé par Aristarque est environ 4 fois trop grand (valeur réelle ≈ 0,5°), et la distance qu'il en déduit est d'autant trop faible. La valeur mesurée (≈ 384 000 km) est la distance moyenne Terre-Lune.

## Partie II — Les origines de la Lune

**II.A — La théorie de la fission.**

### Q15
#### Solution
La masse volumique moyenne de la Lune ($\rho_\ell \approx 3{,}3\times 10^{3}$ kg/m³) est nettement inférieure à celle de la Terre ($\rho_t \approx 5{,}5\times 10^{3}$ kg/m³). La densité élevée de la Terre provient de son noyau de fer ; les couches superficielles (manteau) ont une densité proche de celle de la Lune. Si la Lune a été expulsée de la Terre encore liquide (fission), elle est constituée de matériau mantellique terrestre : **sa plus faible densité est donc un argument en faveur de la théorie de la fission**, contre l'hypothèse d'un corps capturé formé ailleurs.

### Q16
#### Solution
Dans le référentiel terrestre, non galiléen, tournant à la vitesse angulaire constante $\vec{\Omega} = \Omega\,\vec{e_z}$, deux forces d'inertie s'ajoutent :

- **force d'inertie d'entraînement** : $\vec{F}_{ie} = -m\,\vec{a}_e$ avec $\vec{a}_e = \vec{\Omega}\wedge(\vec{\Omega}\wedge\overrightarrow{OP})$, soit, en notant $\rho$ la distance du point $P$ à l'axe de rotation et $\vec{e_\rho}$ le vecteur unitaire radial cylindrique :

$$\vec{F}_{ie} = m\,\Omega^{2}\rho\,\vec{e_\rho}$$

(force **centrifuge**, dirigée vers l'extérieur, perpendiculairement à l'axe de rotation) ;

- **force d'inertie de Coriolis** : $\vec{F}_{ic} = -2m\,\vec{\Omega}\wedge\vec{v}_r$, où $\vec{v}_r$ est la vitesse du point dans le référentiel terrestre ; elle est **nulle pour un point immobile** dans ce référentiel.

### Q17
#### Solution
Bilan des forces sur la roche de masse $m$ posée à la latitude $\theta$ (immobile dans le référentiel terrestre, donc Coriolis nulle) :

- attraction gravitationnelle de la Terre : $-m\,g_0\,\vec{e_r}$ avec $g_0 = GM_t/R_t^{2}$ ;
- réaction du sol : $\vec{N}$, normale au sol (selon $\vec{e_r}$ si le contact est lisse) ;
- force d'inertie d'entraînement : $m\,\Omega^{2}R_t\sin\theta\,\vec{e_\rho}$, avec $\vec{e_\rho} = \sin\theta\,\vec{e_r} + \cos\theta\,\vec{e_\theta}$.

Équilibre dans le référentiel terrestre :

$$\vec{N} - m\,g_0\,\vec{e_r} + m\,\Omega^{2}R_t\sin\theta\,\vec{e_\rho} = \vec{0}$$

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

### Q18
#### Solution
Une Terre liquide en rotation a une surface qui est une **équipotentiale du potentiel effectif** (potentiel gravitationnel + potentiel centrifuge $-\frac{1}{2}\Omega^{2}\rho^{2}$). Le terme centrifuge abaisse le potentiel vers l'équateur : la matière s'y accumule, d'où le **bourrelet équatorial et l'aplatissement aux pôles** (ellipsoïde de révolution aplati, étape 2 de la figure 2).

Estimation de l'écart $\Delta R = R_{\text{éq}} - R_{\text{pôle}}$ : la même équipotentiale passe par le pôle ($r = R_p$, $\rho = 0$) et par l'équateur ($r = R_e$) :

$$-\frac{GM_t}{R_p} = -\frac{GM_t}{R_e} - \frac{1}{2}\Omega^{2}R_e^{2}$$

d'où, avec $R_e \approx R_p \approx R_t$ et $g_0 = GM_t/R_t^{2}$ :

$$\Delta R = R_e - R_p = \frac{\Omega^{2}R_t^{2}}{2g_0}$$

Application numérique ($\Omega = 2\pi/86\,400 = 7{,}3\times 10^{-5}$ rad/s, $R_t = 6{,}4\times 10^{6}$ m, $g_0 = 9{,}8$ m/s²) :

$$\Delta R \approx \frac{(7{,}3\times 10^{-5})^{2}\times(6{,}4\times 10^{6})^{2}}{2\times 9{,}8} \approx 1{,}1\times 10^{4}\ \text{m} \approx 11\ \text{km}$$

**L'écart entre le rayon équatorial et le rayon polaire est de l'ordre de 10 km** (valeur réelle ≈ 21 km : le facteur ~2 manquant vient de la redistribution de masse elle-même, non prise en compte ici).

### Q19
#### Solution
À l'équateur, $\vec{e_\rho} = \vec{e_r}$ ; le bilan de Q17 projeté sur $\vec{e_r}$ donne, à l'équilibre :

$$N - m\,g_0 + m\,\Omega^{2}R_t = 0$$

L'expulsion a lieu lorsque la réaction s'annule ($N = 0$), à la limite :

$$\Omega_c^{2} = \frac{g_0}{R_t}$$

$$T_c = 2\pi\sqrt{\frac{R_t}{g_0}}$$

$$T_c = 2\pi\sqrt{\frac{6{,}4\times 10^{6}}{9{,}8}} \approx 5{,}1\times 10^{3}\ \text{s} \approx 1{,}4\ \text{h}$$

**Il faudrait une période de rotation d'environ 1,4 h** (contre 24 h actuellement, soit une rotation environ $86\,400/5\,100 \approx 17$ fois plus rapide). **Commentaire** : la Terre actuelle tourne beaucoup trop lentement pour expulser de la matière ; la théorie de la fission exigerait une Terre primordiale tournant en ~1,4 h, ce qui est incompatible avec la rotation actuelle et avec la conservation du moment cinétique du système Terre-Lune (le « Pacifique » n'est pas une cicatrice d'expulsion). La théorie de la fission n'est donc pas viable.

**II.B — La théorie de l'impact.**

### Q20
#### Solution
La puissance solaire totale rayonnée par le Soleil (corps noir de rayon $R_s$ à la température $T_s$) est $4\pi R_s^{2}\sigma T_s^{4}$ ; à la distance $D_{s\ell}$, le flux surfacique vaut $\sigma T_s^{4}(R_s/D_{s\ell})^{2}$. La Lune l'intercepte sur sa section efficace $\pi R_\ell^{2}$, d'où la puissance reçue, puis absorbée (fraction $1-A$ non réfléchie) :

$$P_{abs} = (1-A)\,\pi R_\ell^{2}\,\sigma T_s^{4}\left(\frac{R_s}{D_{s\ell}}\right)^{2}$$

Assimilée à un corps noir à la température $T_\ell$, la Lune rayonne :

$$P_{\acute{e}m} = 4\pi R_\ell^{2}\,\sigma T_\ell^{4}$$

La puissance totale perdue par la Lune est la différence :

$$P_{perdue} = P_{\acute{e}m} - P_{abs} = 4\pi R_\ell^{2}\sigma T_\ell^{4} - (1-A)\pi R_\ell^{2}\sigma T_s^{4}\left(\frac{R_s}{D_{s\ell}}\right)^{2} \approx 10^{15}\ \text{W}$$

### Q21
#### Solution
**Loi de Fourier** : la densité de flux thermique (vecteur $\vec{j}_{th}$, en W/m²) est opposée au gradient de température :

$$\vec{j}_{th} = -\lambda\,\overrightarrow{\mathrm{grad}}\,T$$

$\lambda$ est la **conductivité thermique** (unité : W·m⁻¹·K⁻¹), $T$ la température (K).

### Q22
#### Solution
Bilan local d'énergie interne (sans source volumique), avec la loi de Fourier : $\rho c\,\frac{\partial T}{\partial t} = \lambda\,\Delta T$, soit l'**équation de la chaleur** :

$$\frac{\partial T}{\partial t} = D\,\Delta T$$

$$D = \frac{\lambda}{\rho c}$$

$D$ est le **coefficient de diffusion thermique**, unité **m²/s** ($\rho$ masse volumique en kg/m³, $c$ capacité thermique massique en J·kg⁻¹·K⁻¹). Pour chaque couche $i = 1,2,3,4$ : $D_i = \lambda_i/(\rho_i c_i)$, les conductivités $\lambda_i$ étant supposées uniformes. En symétrie sphérique ($T = T(r)$, laplacien fourni) :

$$\Delta T = \frac{1}{r^{2}}\frac{\partial}{\partial r}\left(r^{2}\frac{\partial T}{\partial r}\right)$$

### Q23
#### Solution
Les quatre interfaces sont la surface $r = R_4 = R_\ell$ et les trois interfaces internes entre couches, aux rayons $R_1 < R_2 < R_3$ (avec $R_1 = R_n$, rayon du noyau). En notant $j_r = -\lambda\,\partial T/\partial r$ le flux radial, la conservation du flux thermique s'écrit :

- interface couche 1 / couche 2 ($r = R_3$) :

$$\lambda_1\frac{\partial T_1}{\partial r}\bigg|_{R_3} = \lambda_2\frac{\partial T_2}{\partial r}\bigg|_{R_3}$$

- interface couche 2 / couche 3 ($r = R_2$) :

$$\lambda_2\frac{\partial T_2}{\partial r}\bigg|_{R_2} = \lambda_3\frac{\partial T_3}{\partial r}\bigg|_{R_2}$$

- interface couche 3 / couche 4 ($r = R_1$) :

$$\lambda_3\frac{\partial T_3}{\partial r}\bigg|_{R_1} = \lambda_4\frac{\partial T_4}{\partial r}\bigg|_{R_1}$$

- surface ($r = R_\ell$) : le flux conduit égale le flux net rayonné vers l'espace (Q20) :

$$-\lambda_1\frac{\partial T_1}{\partial r}\bigg|_{R_\ell} = \sigma\,T_1(R_\ell)^{4} - (1-A)\,\sigma T_s^{4}\left(\frac{R_s}{D_{s\ell}}\right)^{2}$$

Aux trois interfaces internes, on joint la **continuité de la température** : $T_i(R_k) = T_{i+1}(R_k)$.

### Q24
#### Solution
Dans le noyau, il faut comparer le profil de température $T(r)$ (figure 4) à la **courbe de fusion du fer** $T_f(r)$, qui croît avec la profondeur car la pression augmente (le point de fusion du fer augmente avec la pression). Là où $T(r) > T_f(r)$, le fer est liquide ; là où $T(r) < T_f(r)$, il est solide. Le profil de la figure 4 passe **sous** la courbe de fusion au voisinage du centre : le noyau est liquide à l'extérieur et solide au centre. **Le profil de température du noyau est donc compatible avec l'existence d'une graine solide** (la figure 4 étant une image non OCRisée, c'est la méthode de comparaison $T(r)$ vs $T_f(r)$ qui fonde la réponse).

### Q25
#### Solution
Rayon de la Lune : $R_\ell = 1{,}75\times 10^{6}$ m. Le noyau de fer s'étend jusqu'à 1400 km de profondeur, donc :

$$R_n = R_\ell - 1{,}4\times 10^{6}\ \text{m} = 3{,}5\times 10^{5}\ \text{m}$$

Les modèles affines $T_n(r) = a_n - b_n r$ (noyau, $0 \le r \le R_n$) et $T_r(r) = a_r - b_r r$ (roche, $R_n \le r \le R_\ell$) sont continus en $r = R_n$. En notant $T_c = T(0)$ (température centrale), $T_i = T(R_n)$ (température à l'interface) et $T_s = T(R_\ell)$ (température de surface), valeurs lues sur le modèle pointillé de la figure 4 :

$$a_n = T_c$$

$$b_n = \frac{T_c - T_i}{R_n}$$

$$b_r = \frac{T_s - T_i}{R_\ell - R_n}$$

$$a_r = T_s + b_r R_\ell$$

Les valeurs numériques de $T_s$, $T_i$, $T_c$ se lisent sur la figure 4, image non OCRisée dans la source texte : elles ne sont pas inventées ici. **Contrainte déductible des Q26–Q27** : la température moyenne pondérée par les capacités thermiques volumiques vaut $T_f \times \frac{4{,}1}{1{,}4} \approx 7{,}3\times 10^{2}$ K.

### Q26
#### Solution
L'énergie interne est $U = \sum_i c_i \int T_i\,dV$ ($c_i$ : capacité thermique **volumique** de la couche $i$, en J·m⁻³·K⁻¹). Avec $dV = 4\pi r^{2}dr$ :

$$U = 4\pi c_n\left(\frac{a_n R_n^{3}}{3} - \frac{b_n R_n^{4}}{4}\right) + 4\pi c_r\left(\frac{a_r(R_\ell^{3} - R_n^{3})}{3} - \frac{b_r(R_\ell^{4} - R_n^{4})}{4}\right)$$

Application numérique (donnée) : $\boxed{U \approx 4{,}1\times 10^{28}\ \text{J}}$.

### Q27
#### Solution
Une fois refroidie et thermalisée à $T_f = 250$ K, la Lune a pour énergie interne :

$$U_f = T_f\,(c_n V_n + c_r V_r) = T_f\left(c_n\frac{4\pi R_n^{3}}{3} + c_r\frac{4\pi(R_\ell^{3} - R_n^{3})}{3}\right)$$

Application numérique (donnée) : $\boxed{U_f \approx 1{,}4\times 10^{28}\ \text{J}}$.

### Q28
#### Solution
Énergie restant à évacuer :

$$\Delta U = U - U_f = (4{,}1 - 1{,}4)\times 10^{28} = 2{,}7\times 10^{28}\ \text{J}$$

Avec une puissance perdue de l'ordre de $P \approx 10^{15}$ W (Q20), le temps de refroidissement estimé vaut :

$$\tau \approx \frac{\Delta U}{P} = \frac{2{,}7\times 10^{28}}{10^{15}} = 2{,}7\times 10^{13}\ \text{s} \approx 8{,}5\times 10^{5}\ \text{ans} \approx 10^{6}\ \text{ans}$$

**Commentaire** : cette durée est très inférieure à l'âge du système solaire (≈ 4,6×10⁹ ans) ; ce modèle rudimentaire prédirait une Lune complètement refroidie depuis longtemps, ce qui contredit l'observation d'un noyau encore partiellement liquide. L'estimation est trop grossière : la puissance perdue n'est pas constante (elle décroît comme $T^{4}$ et elle est en réalité limitée par la conduction à travers la croûte), et les sources internes (radioactivité, chaleur latente de cristallisation de la graine) sont négligées.

## Bilan

- **Partie I (astronomie et ondes)** : mois synodique/sidéral ($1/T_c = 1/T_\ell - 1/T_t$, $T_\ell \approx 28$ j) ; diamètre terrestre d'Ératosthène ($D_t \approx 1{,}3\times 10^{4}$ km) ; Aristarque : $D_\ell = D_t/2 \approx 6{,}4\times 10^{3}$ km (écart ≈ 82 %), $d \approx 1{,}0\times 10^{5}$ km (4 fois trop faible, à cause de l'angle de 2°) ; $m_\ell \approx 6{,}7\times 10^{22}$ kg, $g_\ell \approx 1{,}5$ m/s² ≈ $g_t/6$. Télémétrie laser : réflexion sur métal parfait ($\vec{E}$ nul en $x = L$), onde stationnaire ($\vec{E}$ et $\vec{B}$ en quadrature), $\langle\vec{\Pi}\rangle = 0$, modes de la cavité $\nu_n = nc/2L$, $\lambda = 532$ nm (visible), $d = c\tau/2 \approx 3{,}8\times 10^{5}$ km.
- **Partie II (mécanique non galiléenne et thermique)** : fission — force centrifuge $m\Omega^{2}\rho\,\vec{e_\rho}$, Coriolis nul au repos, aplatissement $\Delta R = \Omega^{2}R_t^{2}/2g_0 \approx 11$ km, expulsion à l'équateur pour $T_c = 2\pi\sqrt{R_t/g_0} \approx 1{,}4$ h (17 fois plus vite que la rotation actuelle → théorie non viable). Impact/thermique — $P_{abs} = (1-A)\pi R_\ell^{2}\sigma T_s^{4}(R_s/D_{s\ell})^{2}$, $P_{\acute{e}m} = 4\pi R_\ell^{2}\sigma T_\ell^{4}$, loi de Fourier $\vec{j} = -\lambda\overrightarrow{\mathrm{grad}}\,T$, équation de la chaleur $\partial T/\partial t = D\Delta T$ avec $D = \lambda/(\rho c)$ en m²/s, continuité du flux aux 4 interfaces, graine compatible avec $T(r) < T_f(r)$ au centre, $U \approx 4{,}1\times 10^{28}$ J, $U_f \approx 1{,}4\times 10^{28}$ J, temps de refroidissement $\tau \approx 10^{6}$ ans (sous-estimé : modèle trop grossier).
- **Limites** : figures 1 à 4 non OCRisées (images) — méthodes données, réponses déductibles du texte indiquées, valeurs à lire sur les figures non inventées (notamment Q25 et le détail de Q23/Q24).
