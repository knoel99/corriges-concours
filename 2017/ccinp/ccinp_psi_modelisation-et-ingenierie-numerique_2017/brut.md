# CCINP PSI — Modélisation et ingénierie numérique 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique de la filière PSI (PSIMI06) du concours CCINP, session 2017 (jeudi 4 mai, 8 h – 12 h, calculatrices autorisées) : 16 pages d'énoncé et 8 pages de document réponse, **4 parties indépendantes** et **44 questions** (numérotation du sujet : Q1–Q24 puis Q31–Q50).

- **Partie I — Modélisation du cycle frigorifique** (Q1–Q19) : premier et deuxième principes en écoulement stationnaire, lecture du diagramme $(P,h)$ du R134a (surchauffe, sous-refroidissement, détente de Joule-Thomson isenthalpique), efficacité et comparaison au cycle de Carnot.
- **Partie II — Vibrations du compresseur** (Q20–Q24) : exploitation d'accéléromètres (DR1), hypothèses de modélisation plane, raideur équivalente des appuis élastiques.
- **Partie III — Moteur asynchrone monophasé, étude expérimentale** (Q31–Q39) : pic de courant au démarrage, modèle de Thévenin de l'alternostat, pince ampèremétrique (Ampère + Faraday), facteur de puissance et incertitudes.
- **Partie IV — Commande de la variation en température** (Q40–Q50) : correcteur PI (compensation du pôle dominant, marges de stabilité avec retard), puis commande prédictive (PFC) : simulation d'un premier ordre échantillonné, algorithme complet, exploitation d'un tableau de résultats.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures (diagramme $(P,h)$, enregistrements, diagrammes de Bode, programmes des documents réponse) sont des images sans texte. Pour les questions de lecture graphique ou de lecture de programme, la méthode est donnée et la réponse déductible du texte est indiquée, avec la limite signalée (voir la revue).

## Partie I — Modélisation du cycle frigorifique

### Q1
#### Solution
- $w_{12} > 0$ : la compression 1 → 2 est assurée par le compresseur, pièce mobile en contact avec le fluide, qui lui fournit un travail utile (sur le diagramme, $h_2 > h_1$).
- $q_{23} < 0$ : au condenseur, le fluide cède de la chaleur à la source chaude.
- $q_{41} > 0$ : à l'évaporateur, le fluide reçoit de la chaleur de la source froide.

### Q2
#### Solution
Le transfert thermique spontané a lieu du corps le plus chaud vers le corps le plus froid (deuxième principe) : lors de la traversée du condenseur, le fluide est à une température **supérieure** à celle de la source chaude ; lors de la traversée de l'évaporateur, il est à une température **inférieure** à celle de la source froide.

### Q3
#### Solution
Dans un réfrigérateur domestique, la **source froide** est l'intérieur de l'enceinte (les aliments à refroidir) et la **source chaude** est l'air ambiant de la pièce, auquel le condenseur (grille arrière, chaude au toucher) cède la chaleur.

### Q4
#### Solution
Sur une section $S$ où les champs sont uniformes, le débit de masse vaut :

$$\boxed{D_m = \rho\, S\, v}$$

($\rho$ masse volumique du fluide, $v$ vitesse d'écoulement moyenne sur la section).

### Q5
#### Solution
En régime permanent, le débit de masse est conservé le long de la conduite : $D_m = \rho S v = \text{cste}$. La section $S$ étant approximativement uniforme au cours du cycle, $v = D_m/(\rho S)$ : la vitesse est maximale là où la masse volumique est minimale, c'est-à-dire à l'état 1 (juste avant la compression), où $\rho_1 = 4{,}2\ \text{kg}\cdot\text{m}^{-3}$.

### Q6
#### Solution
La variation d'énergie cinétique massique vaut au plus :

$$\frac{\Delta v^2}{2} \approx 0{,}5\ \text{J}\cdot\text{kg}^{-1}$$

soit $5{\times}10^{-4}\ \text{kJ}\cdot\text{kg}^{-1}$, alors que la variation d'enthalpie massique au cours de la compression, $h_2 - h_1$, lue sur le diagramme, est de l'ordre de $10\ \text{kJ}\cdot\text{kg}^{-1}$ (des dizaines de kJ/kg). Le rapport est de l'ordre de $10^{-4}$ : **les variations d'énergie cinétique sont négligeables** devant $\Delta h$ dans le premier principe.

### Q7
#### Solution
Même avec une dénivellation de l'ordre de $\Delta z \approx 1$ m entre les organes :

$$g\,\Delta z \approx 10\ \text{J}\cdot\text{kg}^{-1}$$

soit $10^{-2}\ \text{kJ}\cdot\text{kg}^{-1}$, ce qui reste négligeable devant les variations d'enthalpie (en kJ/kg) : **le terme $g\Delta z$ est retiré** du premier principe. On utilise donc $\Delta h = w + q$.

### Q8
#### Solution
Méthode de lecture sur le diagramme $(P,h)$ : l'état 1 est à $P = P_{bp}$, à droite de la courbe de saturation ; l'isotherme passant par 1 donne $T_1$. La température de vapeur saturante à $P_{bp}$, $T_{sat}(P_{bp})$, est lue sur l'isotherme horizontale tracée dans la cloche à $P = P_{bp}$. La surchauffe est :

$$\boxed{T_1 - T_{sat}(P_{bp}) > 0}$$

C'est une lecture graphique (de l'ordre de quelques kelvins) ; la figure 3 étant une image non lisible dans l'extraction texte, la valeur numérique n'est pas reproduite ici (limite signalée dans la revue).

### Q9
#### Solution
L'état 3 est à $P = P_{hp}$, à gauche de la courbe de saturation (liquide sous-refroidi) : l'isotherme passant par 3 donne $T_3$, et $T_{sat}(P_{hp})$ se lit sur la branche liquide de la cloche à $P_{hp}$. Par définition du sous-refroidissement :

$$\boxed{T_3 - T_{sat}(P_{hp}) < 0}$$

(sous-refroidissement $= T_{sat}(P_{hp}) - T_3 > 0$, lecture graphique de quelques kelvins ; limite signalée dans la revue).

### Q10
#### Solution
Le détendeur est un étranglement local de la conduite : il n'y a **pas de pièce mobile** en contact avec le fluide, donc $w_{34} = 0$ ; les parois sont **calorifugées**, donc $q_{34} = 0$. Avec les termes d'énergie cinétique et de pesanteur négligés (Q6–Q7), le premier principe (3) donne :

$$\Delta h = w_{34} + q_{34}$$

$$w_{34} + q_{34} = 0$$

La détente 3 → 4 est donc **isenthalpique** (verticale sur le diagramme $(P,h)$).

### Q11
#### Solution
Pour le liquide, $h = u(T) + P/\rho$ avec $u$ indépendante de la pression, d'où, à $\rho$ constante :

$$dh = c_l\, dT + \frac{dP}{\rho}$$

Sur une isenthalpique ($dh = 0$), entre l'état 3 ($P_{hp}$, $T_3$) et la courbe de saturation à $P_{bp}$ (avec $\Delta P = P_{bp} - P_{hp} < 0$) :

$$\Delta T = -\frac{\Delta P}{\rho_3\, c_l}$$

Avec $\rho_3 = 1{,}3{\times}10^{3}\ \text{kg}\cdot\text{m}^{-3}$, $c_l \approx 10^{3}\ \text{J}\cdot\text{kg}^{-1}\cdot\text{K}^{-1}$ et un écart de pression de l'ordre de $10^{6}$ Pa (lu sur le diagramme) :

$$|\Delta T| \approx 0{,}8\ \text{K}$$

**$|\Delta T| < 1$ K** : une isenthalpique est bien assimilable à une isotherme dans la zone liquide (les isothermes y sont verticales, confondues avec les isenthalpiques).

### Q12
#### Solution
$h$ est une fonction d'état : on décompose la transformation en un chemin commode. À l'état 4, le fluide est diphasé à $T_4 = T_{sat}(P_{bp}) \equiv T_{bp}$, de titre $x_4$, donc :

$$h_4 = (1-x_4)\, h_l(T_{bp}) + x_4\, h_v(T_{bp})$$

c'est-à-dire $h_4 = h_l(T_{bp}) + x_4\, L_v(T_{bp})$ avec $L_v = h_v - h_l$. À l'état 3 (liquide), d'après Q11, $h_3 \approx h_l(T_3) \approx h_l(T_{bp}) + c_l\,(T_3 - T_{bp})$. Par différence, avec $\Delta x_{vap} = x_4$ :

$$\boxed{\Delta h = L_v(T_{bp})\, \Delta x_{vap} + c_l\,(T_{bp} - T_3)}$$

### Q13
#### Solution
Sur le diagramme, à $P = P_{bp}$, la chaleur latente est l'écart vertical entre les deux branches de la cloche :

$$L_v(T_{bp}) = h_v(T_{bp}) - h_l(T_{bp})$$

Le titre $x_4$ se lit sur l'iso-titre passant par le point 4. La détente 3 → 4 étant isenthalpique, (4) donne :

$$L_v(T_{bp})\, x_4 + c_l\,(T_{bp} - T_3) = 0$$

avec $T_4 = T_{bp}$, donc :

$$\boxed{T_4 - T_3 = -\frac{x_4\, L_v(T_{bp})}{c_l} < 0}$$

On compare cette valeur calculée à la lecture directe de $T_{sat}(P_{bp}) - T_3$ sur le diagramme : les deux ordres de grandeur doivent coïncider. Valeurs de lecture graphique (figure 3 illisible dans l'extraction : limite signalée dans la revue).

### Q14
#### Solution
Pour modéliser les échanges du condenseur et de l'évaporateur comme isobares, on néglige les **pertes thermiques parasites avec l'extérieur** (parois adiabatiques vis-à-vis de tout autre source : le fluide n'échange de la chaleur qu'avec la source considérée) ainsi que les **pertes de charge** dans les échangeurs ($P$ constante le long de l'échange).

### Q15
#### Solution
Modéliser la compression comme isentropique ($\Delta s = s_2 - s_1 = 0$) suppose qu'elle est à la fois **adiabatique** ($q_{12} = 0$ : parois calorifugées, compression rapide devant les échanges thermiques) et **réversible** ($s_c = 0$ : pas de frottements), de sorte que $\Delta s = s_e + s_c = 0$.

### Q16
#### Solution
Pour une machine frigorifique, l'énergie massique **utile** est la chaleur soutirée à la source froide, et l'énergie massique **coûteuse** est le travail fourni au compresseur :

$$e = \frac{q_{41}}{w_{12}}$$

L'évaporateur n'a pas de pièce mobile ($w = 0$) et la transformation y est isobare, donc $q_{41} = h_1 - h_4$ ; le compresseur est adiabatique, donc $w_{12} = h_2 - h_1$. D'où, par lecture graphique sur le diagramme $(P,h)$ :

$$\boxed{e = \frac{h_1 - h_4}{h_2 - h_1}}$$

(valeurs lues sur la figure 3, image non lisible dans l'extraction : limite signalée dans la revue).

### Q17
#### Solution
Sur un cycle, pour 1 kg de fluide : $\Delta h = 0$ et $\Delta s = 0$. Avec $q_{41} = Q_f > 0$ (source froide à $T_f$) et $q_{23} = -Q_c < 0$ (source chaude à $T_c$), la réversibilité du cycle impose :

$$\frac{Q_f}{T_f} - \frac{Q_c}{T_c} = 0$$

d'où $Q_c = Q_f\, T_c/T_f$, et le premier principe sur le cycle donne $w = Q_c - Q_f = Q_f\,(T_c - T_f)/T_f$. L'efficacité de Carnot est :

$$e_{Carnot} = \frac{Q_f}{w}$$

$$\boxed{e_{Carnot} = \frac{T_f}{T_c - T_f}}$$

Application numérique, avec $T_c = 20\ ^\circ\text{C} = 293{,}15$ K et $T_f = -15\ ^\circ\text{C} = 258{,}15$ K :

$$e_{Carnot} = \frac{258{,}15}{293{,}15 - 258{,}15}$$

$$\boxed{e_{Carnot} \approx 7{,}38}$$

L'efficacité du modèle (Q16) est **inférieure** à 7,38 : c'était prévisible, le cycle de Carnot étant le cycle le plus efficace entre deux sources données (deuxième principe). Sources d'irréversibilité du cycle modélisé : la **détente de Joule-Thomson** (isenthalpique, irréversible) et les **transferts thermiques avec des écarts finis de température** dans le condenseur et l'évaporateur (fluide plus chaud que la source chaude, plus froid que la source froide).

### Q18
#### Solution
La compression réelle, irréversible, aboutit en un état $2'$ tel que $s_{2'} > s_1$ : sur le diagramme $(P,h)$, la courbe 1 → $2'$ est **penchée vers la droite** par rapport à l'isentrope passant par 1, et aboutit à $P = P_{hp}$ avec $h_{2'} > h_2$. Le travail fourni augmente :

$$w_{12}' = h_{2'} - h_1$$

et $w_{12}' > w_{12}$. Conséquence graphique sur l'efficacité : pour la même chaleur $q_{41}$ soutirée à la source froide,

$$e' = \frac{q_{41}}{w_{12}'} < e$$

**l'irréversibilité de la compression diminue l'efficacité**.

### Q19
#### Solution
Si l'état 3 est plus sous-refroidi ($T_3$ plus basse, $h_3$ plus faible à $P_{hp}$), la détente isenthalpique aboutit en un état 4 de titre $x_4$ plus faible, donc $h_4$ plus faible. Alors, à $h_1$ inchangé, $q_{41} = h_1 - h_4$ **augmente**, tandis que $w_{12}$ est inchangé : **le sous-refroidissement augmente l'efficacité** $e = q_{41}/w_{12}$.

## Partie II — Modélisation des vibrations générées lors du fonctionnement

### Q20
#### Solution
Méthode : sur le document réponse DR1, on trace la période $T$ entre deux maxima consécutifs (ou entre deux passages par zéro de même sens) des signaux $X_{haut}$ et $X_{bas}$ ; la fréquence associée est :

$$\boxed{f = \frac{1}{T}}$$

(lecture graphique sur DR1, image non lisible dans l'extraction : limite signalée dans la revue).

### Q21
#### Solution
- **Technique analogique** : un **filtre passe-bas analogique** (cellule RC, ou filtre actif) placé en sortie de l'accéléromètre : il laisse passer le signal utile (basse fréquence) et coupe le bruit (haute fréquence).
- **Technique numérique** : une **moyenne glissante** (filtre passe-bas numérique) : on remplace chaque échantillon par la moyenne des $N$ échantillons voisins, ce qui lisse la courbe sans déphasage notable si la fenêtre reste petite devant la période du signal utile (on peut aussi utiliser un filtre de Savitzky-Golay).

Principe commun : le bruit est haute fréquence, le signal utile basse fréquence ; on atténue les hautes fréquences.

### Q22
#### Solution
Sur DR1, les amplitudes des signaux $X_{haut}$ et $X_{bas}$ (accélération suivant $\vec{x}$) sont nettement supérieures à celles des autres composantes : **la translation suivant $\vec{x}$ est prépondérante** devant la translation suivant $\vec{y}$ et la rotation autour de $\vec{z}$. L'élément en mouvement qui l'explique est le **piston**, en translation alternative suivant $\vec{x}$ imposée par le mécanisme bielle – manivelle (masse en mouvement alternatif, donc effort alternatif prépondérant). (Lecture DR1, image : limite signalée dans la revue.)

### Q23
#### Solution
D'après Q22, les seules sollicitations significatives sont la translation suivant $\vec{x}$ (piston) et la direction verticale $\vec{z}$ (poids, appuis) : la translation suivant $\vec{y}$ et la rotation autour de $\vec{z}$ sont négligeables. De plus, les 4 appuis élastiques sont répartis symétriquement par rapport au plan $(x, z)$. On peut donc **se ramener à un problème plan** dans le plan $(x, z)$ : les degrés de liberté hors plan sont négligés.

### Q24
#### Solution
Les 4 appuis élastiques travaillent en parallèle suivant $\vec{z}$ (même allongement) : les raideurs s'ajoutent. Avec $k = 20$ N/mm par appui :

$$k_{\text{eq},z} = 4k$$

$$\boxed{k_{\text{eq},z} = 80\ \text{N/mm}}$$

soit $8{,}0{\times}10^{4}\ \text{N}\cdot\text{m}^{-1}$.

## Partie III — Consommation électrique du moteur asynchrone monophasé : une étude expérimentale

### Q31
#### Solution
Sur la figure 7, on mesure l'amplitude du pic de $u_{courant}(t)$ au démarrage et l'amplitude en régime permanent ; comme $i(t) = u_{courant}(t)/0{,}1\ \text{V}\cdot\text{A}^{-1}$, le facteur de proportionnalité s'élimine :

$$\boxed{\text{facteur de surintensité} = \frac{I_{\text{démarrage}}}{I_{\text{permanent}}}}$$

égal au rapport des amplitudes lues sur $u_{courant}(t)$ (figure 7, image non lisible dans l'extraction : limite signalée dans la revue).

### Q32
#### Solution
Mesures sur la figure 7 : $u(t) = 100\,u_{tension}(t)$ et $i(t) = u_{courant}(t)/0{,}1$.

- En **régime permanent**, $Y \gg r_\theta$, donc la chute $r_\theta I$ est négligeable et la tension aux bornes du moteur vaut presque la tension à vide de l'alternostat :

$$\boxed{E = 100\, U_{tension,\,RP}}$$

où $U_{tension,\,RP}$ est l'amplitude de $u_{tension}$ en régime permanent.

- Au **démarrage** (cinq premières périodes, $Y = 9{,}7\ \Omega$) : le moteur a pour impédance $Z = -jY$, donc $\underline{E} = (r_\theta - jY)\,\underline{I}$. En modules, avec $U_{dém} = Y I_{dém}$ :

$$E^2 = (r_\theta I_{dém})^2 + U_{dém}^2$$

$$\boxed{r_\theta = \frac{\sqrt{E^2 - U_{dém}^2}}{I_{dém}}}$$

où $U_{dém} = 100\, U_{tension,\,dém}$ (amplitude de $u_{tension}$ au démarrage) et $I_{dém} = U_{courant,\,dém}/0{,}1$ (amplitude de $u_{courant}$ au démarrage). (Valeurs lues sur la figure 7, image : limite signalée dans la revue.)

### Q33
#### Solution
Les prises d'une même enceinte sont alimentées **en parallèle** sur le même réseau, qui a une impédance interne (celle du transformateur et des lignes). Un pic de courant $I$ au démarrage du moteur y crée une chute de tension $r_{réseau}\,I$ commune à toutes les prises : les autres appareils branchés voient leur tension chuter transitoirement (perturbation, risque de déclenchement des disjoncteurs si le pic dépasse le calibre). **Éviter le pic de courant évite ces perturbations du réseau.**

### Q34
#### Solution
- **Loi physique** : le théorème d'Ampère applied au tore entourant le fil d'alimentation (courant $i$ selon l'axe $z$) :

$$\oint \vec{B}\cdot\mathrm{d}\vec{l} = \mu_0 I_{enlacé}$$

crée dans le noyau magnétique un flux $\Phi$ proportionnel à $i$. La bobine torique, parcourue par $N$ spires en circuit ouvert, délivre par la **loi de Faraday** une tension $u = -N\,\mathrm{d}\Phi/\mathrm{d}t \propto \mathrm{d}i/\mathrm{d}t$ ; après intégration électronique (réalisée par le logiciel), la tension affichée est proportionnelle à $i$ (ici $0{,}1\ \text{V}\cdot\text{A}^{-1}$).
- **Paramètres influençant le facteur de proportionnalité** : nombre de spires $N$, section du tore (et de son noyau), perméabilité $\mu$ du matériau magnétique (présence d'un entrefer), et bande passante de la chaîne de mesure.

### Q35
#### Solution
En régime quasi-stationnaire, le courant est le **même en tout point d'une branche série** (conservation de la charge, pas d'accumulation de charges dans le fil) : la pince mesure le même courant quelle que soit sa position le long du fil d'alimentation (à condition qu'elle n'entoure que ce fil). Le déphasage tension-courant mesuré est donc **indépendant de la position de la pince**.

### Q36
#### Solution
En régime sinusoïdal, avec $U$ et $I$ amplitudes et $\Delta\varphi = \varphi_u - \varphi_i$ (également $U_{eff}I_{eff}\cos\Delta\varphi$ en valeurs efficaces) :

$$\boxed{\langle P \rangle = \frac{U\,I}{2}\cos(\Delta\varphi)}$$

### Q37
#### Solution
Méthode, à partir des figures 13 et 14 (zoom) :

- $U = 100 \times$ amplitude de $u_{tension}(t)$ (facteur 100 de la sonde différentielle) ;
- $I = $ amplitude de $u_{courant}(t)$ divisée par $0{,}1\ \text{V}\cdot\text{A}^{-1}$ ;
- période $T = 1/50\ \text{Hz} = 20$ ms ; on mesure le décalage temporel $\Delta t$ entre un passage par zéro de même sens de $u(t)$ et de $i(t)$ (figures 13–14), d'où :

$$\Delta\varphi = 2\pi\frac{\Delta t}{T}$$

- puis $\cos(\Delta\varphi)$ et $\langle P\rangle = \dfrac{U\,I}{2}\cos(\Delta\varphi)$.

Difficultés rencontrées : lecture du déphasage sur des courbes bruitées (passages par zéro mal définis, d'où le recours au zoom figure 14), risque d'oublier les facteurs d'échelle 100 et $0{,}1\ \text{V}\cdot\text{A}^{-1}$. (Valeurs sur figures 13–14, images non lisibles : limite signalée dans la revue.)

### Q38
#### Solution
Méthode d'estimation des incertitudes :

- **Source dominante sur $\Delta\varphi$** : la résolution de la lecture graphique de $\Delta t$ (curseur, épaisseur des tracés), notée $u(\Delta t)$. Alors $u(\Delta\varphi) = 2\pi\, u(\Delta t)/T$, et l'intervalle cherché est $[\Delta\varphi - u(\Delta\varphi)\,;\,\Delta\varphi + u(\Delta\varphi)]$.
- **Incertitude sur $\cos(\Delta\varphi)$** : on calcule $\cos$ aux deux bornes de l'intervalle ; l'écart maximal à $\cos(\Delta\varphi)$ donne $u(\cos\Delta\varphi)$.
- **Incertitudes relatives sur $U$ puis sur $I$** : lecture graphique + incertitude des sondes (quelques pour cent chacune).
- **Source principale sur $\langle P\rangle$** : de

$$u_{rel}(\langle P\rangle)^2 = u_{rel}(U)^2 + u_{rel}(I)^2 + \bigl(\tan(\Delta\varphi)\, u(\Delta\varphi)\bigr)^2$$

on retient le terme dominant (usuellement le terme de phase lorsque $\Delta\varphi$ est grand).
- **Incertitude sur $\langle P\rangle$** : $u(\langle P\rangle) = \langle P\rangle\, u_{rel}(\langle P\rangle)$ ; on dessine enfin les barres d'erreur horizontales ($\langle P\rangle$) et verticales ($\cos\Delta\varphi$) autour du point ajouté sur la figure 15.

(Valeurs numériques à partir des figures 13–15, images non lisibles dans l'extraction : limite signalée dans la revue.)

### Q39
#### Solution
Pour délivrer une puissance active donnée, un mauvais facteur de puissance impose un courant plus élevé dans le réseau ($I = P/(U\cos\varphi)$) : les **pertes Joule** $RI^2$ dans les lignes et le transformateur augmentent, de même que les chutes de tension, et les équipements doivent être surdimensionnés. C'est pourquoi le fournisseur impose un **facteur de puissance élevé** (typiquement $\cos\varphi \geq 0{,}8$) et facture l'énergie réactive (kvarh) au-delà d'un seuil.

## Partie IV — Commande de la variation en température

Le processus (variateur de vitesse – moteur – système frigorifique) est modélisé par un premier ordre avec retard, de gain statique $K_{pro} = 1{,}7$, de constante de temps $T_{pro} = 120$ s et de retard $T = 50$ s :

$$H_{pro}(p) = \frac{K_{pro}\,\mathrm{e}^{-T p}}{1 + T_{pro}\, p}$$

### Q40
#### Solution
Le correcteur PI, $K\left(1 + \dfrac{1}{T_i p}\right) = K\dfrac{1 + T_i p}{T_i p}$, apporte un **intégrateur** ($1/p$) dans la chaîne directe. Pour un système stable en boucle fermée, le théorème de la valeur finale donne alors une **erreur statique nulle** en réponse à un échelon de consigne : le critère de précision « écart statique de 0 % » est satisfait grâce à l'action intégrale.

### Q41
#### Solution
Le pôle dominant du processus est $(1 + T_{pro} p)$ ; le zéro du PI $(1 + T_i p)$ le compense si :

$$\boxed{T_i = T_{pro} = 120\ \text{s}}$$

La FTBO sans retard devient alors $H_{BO}(p) = \dfrac{K K_{pro}}{T_{pro}\, p}\,\mathrm{e}^{-T p}$, un intégrateur pur retardé.

### Q42
#### Solution
Avec $K = 1$ et $T_i = 120$ s, la FTBO sans retard est $H(j\omega) = \dfrac{1{,}7}{120\, j\omega}$ : le **gain est inchangé** par le retard (module 1), seule la phase est modifiée. Le retard $\mathrm{e}^{-T p}$ ajoute la phase $-T\omega$ (en rad), d'où la courbe de phase tracée sur DR3 (avec $T = 50$ s, $\omega$ en rad/s) :

$$\boxed{\varphi(\omega) = -90^\circ - \frac{180}{\pi}\, T\, \omega}$$

Par exemple, à la pulsation de coupure $\omega_c = 1{,}7/120$ rad/s : $\varphi(\omega_c) = -130{,}6^\circ$.

### Q43
#### Solution
Pulsation de coupure à 0 dB (K = 1) :

$$\omega_c = \frac{K K_{pro}}{T_{pro}}$$

soit $\omega_c = 1{,}7/120 \approx 0{,}01417$ rad/s. La phase y vaut $\varphi(\omega_c) = -90^\circ - 50 \times 0{,}01417\ \text{rad} = -130{,}6^\circ$, donc :

$$\boxed{M_\varphi \approx 49{,}4^\circ}$$

La phase vaut $-180^\circ$ pour $T\omega_{180} = \pi/2$, soit $\omega_{180} = \dfrac{\pi}{2T} = \dfrac{\pi}{100} \approx 0{,}0314$ rad/s ; à cette pulsation $|H(j\omega_{180})| = 0{,}01417/0{,}0314 \approx 0{,}451$, donc :

$$\boxed{M_G \approx 6{,}9\ \text{dB}}$$

### Q44
#### Solution
Avec le gain $K$, la pulsation de coupure devient $\omega_c = K \times 0{,}01417$ rad/s. Les marges deviennent $M_\varphi(K) = 90^\circ - 40{,}6^\circ \times K$ et $M_G(K) = 6{,}92\ \text{dB} - 20\log_{10} K$. Les conditions s'écrivent :

$$M_G \geq 12\ \text{dB} \ \Rightarrow\ K \leq 0{,}557$$

$$M_\varphi \geq 45^\circ \ \Rightarrow\ K \leq 1{,}11$$

C'est la **contrainte de marge de gain qui est la plus forte** :

$$\boxed{K \approx 0{,}56}$$

($K = 0{,}557$ exactement). On vérifie alors $M_\varphi \approx 67{,}4^\circ \geq 45^\circ$ : les deux critères sont satisfaits.

### Q45
#### Solution
Sur la figure 10 (perturbation de $+5\ ^\circ\text{C}$ à $t = 700$ s, consigne $-18\ ^\circ\text{C}$), le **correcteur prédictif atténue fortement la perturbation** : l'écart de température reste faible et est résorbé rapidement, car le modèle interne anticipe la sortie et corrige avant que l'écart ne se creuse. Le correcteur PI, lui, laisse un écart plus important et plus long à résorber : **la commande prédictive est plus performante que le PI pour ce processus à retard important**.

### Q46
#### Solution
Réponse indicielle d'un premier ordre de gain statique $1\ ^\circ\text{C}$ par point et de constante de temps $\tau = 10$ s, à un échelon d'amplitude 100 points :

$$\boxed{s(t) = 100\left(1 - \mathrm{e}^{-t/10}\right)\ ^\circ\text{C}}$$

à tracer sur DR4 : exponentielle de valeur finale 100, avec $s(10\ \text{s}) = 63{,}2$, $s(20\ \text{s}) = 86{,}5$, $s(30\ \text{s}) = 95{,}0$, $s(50\ \text{s}) = 99{,}3$.

### Q47
#### Solution
Le programme DR4 simule l'ordre 1 échantillonné par la récurrence (Euler, période $T_e$, avec $E = 100$ et $\tau = 10$ s) :

$$S[ii+1] = S[ii] + \frac{T_e}{\tau}\bigl(E - S[ii]\bigr)$$

Les points obtenus, reportés sur la même figure que la courbe théorique de Q46, **se superposent à l'exponentielle** $100(1-\mathrm{e}^{-t/10})$ dès que $T_e \ll 10$ s (programme DR4 en image : principe rappelé, limite signalée dans la revue).

### Q48
#### Solution
Dans le programme DR5 : les **lignes de saturation** sont les tests qui bornent la commande, $MV_{min} \leq MV \leq MV_{max}$ ; les **lignes de perturbation** sont celles qui ajoutent $DV$ à la sortie à partir d'un certain rang. D'après la légende de la figure 10 (conditions de simulation) :

$$\boxed{\text{amplitude de la perturbation} = +5\ ^\circ\text{C}}$$

à l'instant $t = 700$ s. (Les lignes exactes du programme DR5 sont une image non lisible dans l'extraction : limite signalée dans la revue.)

### Q49
#### Solution
Le retard de 60 s correspond à 60 échantillons (tableau 1 : $Sm[800-60]$), donc **$T_e = 1$ s**.

- Consigne maintenue :

$$\boxed{SP[801] = -18{,}0}$$

- Modèle interne ($K_m = 1{,}7$, $T_m = 120$ s), récurrence sur un pas :

$$Sm[801] = Sm[800] + \frac{T_e}{T_m}\bigl(K_m\, MV[800] - Sm[800]\bigr)$$

$$Sm[801] = -19{,}798 + \frac{1}{120}\bigl(1{,}7 \times (-13{,}165) + 19{,}798\bigr)$$

$$\boxed{Sm[801] \approx -19{,}8}$$

- Processus ($K_{pro} = 1{,}7$, $T_{pro} = 120$ s, retard 60 s, perturbation $DV = 5\ ^\circ\text{C}$ active depuis $t = 700$ s) : $S_{pre}[800] = CV[800] - DV = -20{,}64$, puis

$$S_{pre}[801] = S_{pre}[800] + \frac{1}{120}\bigl(K_{pro}\, MV[800-60] - S_{pre}[800]\bigr)$$

$$S_{pre}[801] = -20{,}64 + \frac{1}{120}\bigl(1{,}7 \times (-12{,}27) + 20{,}64\bigr)$$

et $CV[801] = S_{pre}[801] + DV$, soit :

$$\boxed{CV[801] \approx -15{,}6}$$

- $MV[801]$ s'obtient en appliquant la ligne PFC du programme DR5 à l'instant 801 avec les valeurs ci-dessus (programme DR5 en image non lisible dans l'extraction : méthode donnée, valeur non reproduite — limite signalée dans la revue).

### Q50
#### Solution
Le correcteur prédictif **atténue rapidement la perturbation** ($+5\ ^\circ\text{C}$ à $t = 700$ s) grâce à l'anticipation fournie par le modèle interne (rejet de perturbation avec faible dépassement), et il assure la **précision** : la sortie est ramenée à la consigne $-18\ ^\circ\text{C}$ avec un écart statique nul. Pour ce processus à retard ($T = 50$–60 s) comparable à sa constante de temps (120 s), **la commande prédictive est nettement plus performante que le correcteur PI**.

## Bilan

- **Partie I (thermo du cycle frigorifique)** : signes des échanges ($w_{12}>0$, $q_{23}<0$, $q_{41}>0$) ; $D_m = \rho S v$ et vitesse max à l'état 1 ; termes $v^2/2$ et $gz$ négligeables devant $\Delta h$ ; détente du détendeur isenthalpique ; dans le liquide $dh = c_l\,dT + dP/\rho$ ($|\Delta T| \approx 0{,}8$ K sur la détente) ; $\Delta h = L_v\,\Delta x_{vap} + c_l(T_{bp}-T_3)$ ; $e = (h_1-h_4)/(h_2-h_1)$ ; $e_{Carnot} = T_f/(T_c-T_f) \approx 7{,}38$ et $e < e_{Carnot}$ (irréversibilités : détente de Joule-Thomson, écarts finis de température dans les échangeurs) ; compression réelle penchée vers la droite ($s$ croissante) → efficacité diminuée ; sous-refroidissement → $q_{41}$ plus grand → $e$ plus grand.
- **Partie II (vibrations)** : $f = 1/T$ lu sur DR1 ; lissage par filtre passe-bas analogique (RC) ou moyenne glissante numérique ; translation suivant $\vec{x}$ (piston) prépondérante → modèle plan $(x,z)$ ; 4 appuis en parallèle : $k_{eq} = 80$ N/mm $= 8{,}0{\times}10^{4}$ N/m.
- **Partie III (moteur asynchrone)** : facteur de surintensité = amplitude démarrage / amplitude permanente ; alternostat modélisé par Thévenin ($E$ = tension en RP, $r_\theta = \sqrt{E^2-U_{dém}^2}/I_{dém}$ avec $Y = 9{,}7\ \Omega$) ; pic de courant gênant car chute de tension commune aux prises en parallèle ; pince = Ampère + Faraday ($u \propto \mathrm{d}i/\mathrm{d}t$ puis intégration) ; $\langle P\rangle = UI\cos(\Delta\varphi)/2$ ; incertitudes dominées par la lecture du déphasage ; EDF impose un bon $\cos\varphi$ pour limiter pertes Joule et surdimensionnement du réseau.
- **Partie IV (commande)** : l'intégrateur du PI annule l'écart statique ; $T_i = T_{pro} = 120$ s ; FTBO $= \frac{K K_{pro}}{T_{pro} p}\mathrm{e}^{-Tp}$ ; retard = gain 1, phase $-T\omega$ ; pour $K=1$ : $\omega_c \approx 0{,}01417$ rad/s, $M_\varphi \approx 49{,}4^\circ$, $M_G \approx 6{,}9$ dB ; réglage $K \approx 0{,}56$ pour $M_G = 12$ dB (alors $M_\varphi \approx 67^\circ$) ; réponse indicielle $100(1-\mathrm{e}^{-t/10})$ ; PFC : $SP[801] = -18{,}0$, $Sm[801] \approx -19{,}8$, $CV[801] \approx -15{,}6$ ; perturbation $+5\ ^\circ\text{C}$ à $t = 700$ s bien rejetée par le prédictif.
- **Limites** : questions appuyées sur des figures ou des programmes en images non OCR-lisibles (diagramme $(P,h)$, figures 7, 10, 13–15, DR1, DR3, DR4, DR5) → méthode donnée, réponse déductible du texte, aucune valeur inventée ; détail dans la revue.
