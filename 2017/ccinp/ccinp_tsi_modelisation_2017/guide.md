# CCINP TSI — Modélisation 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Modélisation du concours CCINP, filière TSI, session 2017 (jeudi 4 mai, 8 h – 11 h, 16 pages, **calculatrices interdites**). Le sujet étudie le **vibrofonçage** de profilés métalliques (palplanches, tubes, pieux) : un vibrateur à masselottes excentrées, suspendu à une grue, transmet au profilé un effort harmonique vertical qui fluidifie le sol et facilite la pénétration. L'enjeu industriel est la **réduction des nuisances** (vibrations et bruit transmis aux riverains en chantier urbain).

**Découpage et notions mobilisées** — deux parties, **42 questions** :

- **Partie I — basse fréquence (20–50 Hz), profilé rigide** (Q1–Q20) : cinématique du solide et TRD (effort centrifuge d'une masselotte, engrenage de deux masselottes, vibrateur à moment variable), calcul du moment excentrique d'une masselotte demi-cylindrique, puis modèle masse–ressorts de l'ensemble vibrateur + profilé et régime sinusoïdal forcé (équation du mouvement, résonance, amplitude crête à crête).
- **Partie II — haute fréquence (> 100 Hz), profilé déformable** (Q21–Q42) : équation d'ondes 1D en traction-compression, conditions aux limites avec masse et ressorts aux extrémités, séparation des variables, équation aux pulsations et recherche numérique des racines, déformées propres, produit scalaire et orthogonalité modales, projection sur la base modale (équations modales), convergence de la série de modes, résidu statique, et comparaison des nuisances à 30/50/150 Hz.

**Difficulté et gestion du temps** : 3 h pour 42 questions, soit environ 4 minutes par question. Les questions de cours ou de calcul direct (Q1–Q6, Q9–Q11, Q13–Q16, Q19, Q21, Q23–Q24, Q28, Q32, Q34) rapportent vite des points et ne doivent pas être manquées ; les questions longues sont la recherche des racines de $h$ (Q27–Q31), l'orthogonalité (Q34–Q36), la projection modale (Q37–Q38) et le résidu statique (Q40–Q41). La Partie II est plus abstraite : bien poser la séparation des variables et les conditions aux limites avant de se lancer.

**Limite de la source** : extraction texte sans OCR des figures ; pour les tracés (Q6, Q7, Q17) l'allure est décrite en texte, et aucune valeur non déductible du texte n'est inventée.

**Données numériques utiles** (énoncé) : $E = 2{,}1\times10^{11}$ Pa, $\rho = 7800$ kg/m³, $M = 3210$ kg, $L = 10$ m, $M = 10\rho A_p L$, $k_a = EA_p/(10L)$, $k_b = EA_p/(20L)$ ; d'où $c = \sqrt{E/\rho} \approx 5{,}2$ km/s et $\omega_0 = \sqrt{(k_a+k_b)/(M+\rho A_pL)} \approx 61$ rad/s ($f_0 \approx 9{,}7$ Hz). Côté vibrateur : $R = 168$ mm, $m = 56$ kg par masselotte, $a = 4R/(3\pi)$, $\Omega_{max} = 2400$ tr/min $= 80\pi$ rad/s.

## Partie I — Modélisation du vibrofonçage à basse fréquence

Cette partie enchaîne l'étude de l'effort centrifuge (Q1–Q8), le calcul des caractéristiques du vibrateur PVE 16 VM (Q9–Q11) et l'étude du modèle rigide masse–ressorts (Q12–Q20). **Rappel de cours** : dans un repère galiléen, le TRD s'écrit $m\vec{\Gamma}(G,S/R_0) = \sum\vec{F}_{ext}$ ; la dérivée d'un vecteur tournant $\vec{x_2}$ dans R0 vaut $\dot\theta_2\,\vec{z_1}\wedge\vec{x_2} = \dot\theta_2\,\vec{y_2}$ ; pour un engrenage de deux roues identiques, le roulement sans glissement au point de contact impose des vitesses de rotation opposées ; en régime sinusoïdal forcé, on cherche la solution particulière sous la même fréquence que l'excitation.

**I.1 — Effort centrifuge**

### Q1
> [!INDICATION]
> Exprimer d'abord la position $\vec{O_0G_2}$ dans R0, puis dériver deux fois en utilisant la dérivée d'un vecteur tournant.

> [!INDICATION]
> Attention : $\vec{O_2G_2} = a\vec{x_2}$ tourne avec S2 ; sa dérivée seconde fait apparaître un terme en $\dot\theta_2^{\,2}$ dirigé selon $-\vec{x_2}$ (accélération centripète).

#### Solution
$\vec{O_0G_2} = X\vec{x_0} + a\vec{x_2}$. En dérivant deux fois dans R0 avec $\dfrac{d\vec{x_2}}{dt}\Big/_{R_0} = \dot\theta_2\vec{y_2}$ et $\dfrac{d\vec{y_2}}{dt}\Big/_{R_0} = -\dot\theta_2\vec{x_2}$ :

$$\vec{V}(G_2,2/0) = \dot{X}\,\vec{x_0} + a\dot\theta_2\,\vec{y_2}$$

$$\vec{\Gamma}(G_2,2/0) = \ddot{X}\,\vec{x_0} + a\ddot\theta_2\,\vec{y_2} - a\dot\theta_2^{\,2}\,\vec{x_2}$$

Comme $\ddot\theta_2 = 0$ :

$$\boxed{\vec{\Gamma}(G_2,2/0) = \ddot{X}\,\vec{x_0} - a\,\dot\theta_2^{\,2}\,\vec{x_2}}$$

> [!METHODE]
> Accélération d'un point en coordonnées polaires : dériver $\vec{OP} = r\vec{e_r}$ deux fois donne $\ddot r - r\dot\theta^{2}$ selon $\vec{e_r}$ et $r\ddot\theta + 2\dot r\dot\theta$ selon $\vec{e_\theta}$ ; ici $r = a$ constant.

### Q2
> [!INDICATION]
> Pourquoi R0 est-il galiléen ? (penser à la définition : translation uniforme par rapport à un référentiel galiléen).

> [!INDICATION]
> Appliquer le TRD à S2 seule, puis passer à l'effort sur S1 par action–réaction. Ne pas oublier le poids $m g\vec{x_0}$.

#### Solution
R0 est galiléen car S0 est en translation uniforme par rapport au sol, référentiel galiléen. TRD sur S2 dans R0 :

$$m\vec{\Gamma}(G_2,2/0) = m\vec{g} + \vec{R}_{1\to 2}$$

avec $\vec{g} = g\vec{x_0}$. D'où $\vec{R}_{1\to 2} = m(\ddot{X}-g)\vec{x_0} - ma\dot\theta_2^{\,2}\vec{x_2}$, et par action–réaction :

$$\boxed{\vec{F}_{m/1} = m(g-\ddot{X})\,\vec{x_0} + ma\dot\theta_2^{\,2}\,\vec{x_2}}$$

La composante centrifuge est $\vec{F}^{c}_{m/1} = ma\dot\theta_2^{\,2}\vec{x_2}$.

> [!PIEGE]
> Le signe de la composante verticale : c'est $m(g-\ddot{X})$ et non $m(g+\ddot{X})$, car l'effort cherché est celui de la masselotte **sur** S1 (action–réaction inverse l'effort de S1 sur S2).

**I.2 — Vibrateur à deux masselottes**

### Q3
> [!INDICATION]
> Traduire l'engrènement par le roulement sans glissement au point I des deux roues dentées identiques : les vitesses de contact sont opposées.

#### Solution
$\vec{V}(I,2/1) = \vec{V}(I,3/1)$ avec des roues de même rayon $R$ tournant en sens contraires :

$$\boxed{\dot\theta_3 = -\dot\theta_2}$$

$$\boxed{\theta_3 = -\theta_2 + \text{constante}}$$

(constante nulle pour le réglage symétrique de la figure 4).

### Q4
> [!INDICATION]
> Sommer les deux composantes centrifuges $ma\Omega^{2}\vec{x_2}$ et $ma\Omega^{2}\vec{x_3}$, puis exprimer $\vec{x_2}+\vec{x_3}$ dans la base R0 avec la relation de Q3.

#### Solution
$$\vec{F}^{c}_{m/1} = ma\Omega^{2}(\vec{x_2}+\vec{x_3})$$

Avec $\vec{x_i} = \cos\theta_i\,\vec{x_0}+\sin\theta_i\,\vec{y_0}$ et $\theta_3 = -\theta_2$ :

$$\boxed{\vec{F}^{c}_{m/1} = 2ma\Omega^{2}\cos\theta_2\;\vec{x_0}}$$

### Q5
> [!INDICATION]
> La direction verticale signifie que la composante selon $\vec{y_0}$ de la résultante est nulle à tout instant.

#### Solution
$$\boxed{\sin\theta_2+\sin\theta_3 = 0}$$

Solutions : $\theta_3 = -\theta_2$ (mod $2\pi$) ou $\theta_3 = \pi+\theta_2$ (mod $2\pi$) — masselottes symétriques par rapport à l'axe vertical $(O_1,\vec{x_0})$.

### Q6
> [!INDICATION]
> Prendre $\theta_3 = -\theta_2$ et placer les deux masselottes pour $\theta_2 \approx \pi/4$ : symétrie par rapport à l'axe vertical.

#### Solution
$\theta_3 = -\theta_2$ ; pour $\theta_2\approx\pi/4$, S2 à $+45°$ de $\vec{x_0}$ et S3 à $-45°$ (décrit en texte). Résultante : $2ma\Omega^{2}\cos(\pi/4)\vec{x_0} = \sqrt{2}\,ma\Omega^{2}\vec{x_0}$.

**I.3 — Vibrateur à moment variable**

### Q7
> [!INDICATION]
> Étudier séparément les trois cas $\alpha=0$, $0<\alpha<1$ (prendre $\alpha=1/2$) et $\alpha=1$ : utiliser $\cos\theta+\cos(\theta-\pi) = 0$ et la formule de linéarisation $\cos\theta+\sin\theta = \sqrt{2}\cos(\theta-\pi/4)$.

#### Solution
$F_{mc/1}(\theta_2) = 2ma\Omega^{2}(\cos\theta_2+\cos(\theta_2-\alpha\pi))$ sur $[0,2\pi]$ :

- $\alpha=0$ : $4ma\Omega^{2}\cos\theta_2$ (amplitude $4ma\Omega^{2}$) ;
- $\alpha=1/2$ : $2\sqrt{2}\,ma\Omega^{2}\cos(\theta_2-\pi/4)$ (amplitude $\approx 2{,}83\,ma\Omega^{2}$, déphasée de $\pi/4$) ;
- $\alpha=1$ : identiquement nul.

Trois sinusoïdes de période $2\pi$ (allure décrite en texte).

### Q8
> [!INDICATION]
> Au démarrage/arrêt, la fréquence d'excitation balaie le spectre 0–20 Hz contenant les résonances du sol, des bâtiments, du vibrateur et du bras de grue. Quel réglage annule l'excitation dans cette zone ?

#### Solution
Tant que $f = \Omega/2\pi$ est dans le spectre 0–20 Hz, on règle $\alpha = 1$ : le moment excentrique effectif est nul ($F_{mc/1}=0$), aucune résonance ne peut s'amplifier. On augmente ensuite progressivement le moment ($\alpha\to0$). Variante : variateur de fréquence pour franchir vite la zone.

> [!METHODE]
> Un vibrateur à moment variable permet de « couper » l'excitation (moment nul) précisément là où le balayage en fréquence croiserait une résonance.

### Q9
> [!INDICATION]
> Si deux plans sont plans de symétrie du solide, où se trouve le centre d'inertie ?

#### Solution
$(O_2,\vec{x_2},\vec{y_2})$ et $(O_2,\vec{x_2},\vec{z_2})$ plans de symétrie $\Rightarrow G_2$ appartient à leur intersection :

$$\boxed{\vec{O_2G_2} = a\,\vec{x_2}}$$

### Q10
> [!INDICATION]
> Utiliser l'astuce de l'énoncé : $a = \frac{4R}{3}\times\frac{1}{\pi}$ avec $1/\pi \approx 0{,}32$, puis $m_e = 4ma$. Attention aux unités (R en m).

#### Solution
$a = \frac{4\times 0{,}168}{3}\times 0{,}32 = 0{,}0717$ m ;

$$\boxed{m_e = 4\times 56\times 0{,}0717 \approx 16\ \text{kg}\cdot\text{m}}$$

### Q11
> [!INDICATION]
> Convertir 2400 tr/min en rad/s ($\times 2\pi/60$), puis $F_{max} = m_e\Omega_{max}^{2}$ avec $\pi^{2}\approx 10$. Conclure sur l'ordre de grandeur.

#### Solution
$\Omega_{max} = 80\pi$ rad/s ;

$$F_{max} = m_e\Omega_{max}^{2} \approx 16\times 6400\times 10$$

$$\boxed{F_{max} \approx 1{,}0\times 10^{6}\ \text{N} \approx 10^{3}\ \text{kN}}$$

**I.4 — Étude du modèle rigide**

**Rappel de cours** : pour un système masse–ressorts, on écrit le TRD sur l'ensemble mobile, on exprime les efforts des ressorts en fonction du paramétrage (allongement = longueur − longueur à vide), puis on linéarise autour de la position d'équilibre statique.

### Q12
> [!INDICATION]
> Exprimer $\vec{O_0G}$, $\vec{O_0I}$ et $\vec{O_0J_0}$ avec le paramètre $X$ et les dimensions $L$, $h$, puis l'allongement de chaque ressort.

> [!INDICATION]
> Un ressort d'allongement positif (longueur > longueur à vide) exerce sur l'objet auquel il est attaché une force de rappel vers son autre extrémité.

#### Solution
$$\boxed{\vec{O_0G} = X\,\vec{x_0}}$$

$$\boxed{\vec{IJ_0} = (h-X-L)\,\vec{x_0}}$$

Efforts sur V :

$$\vec{F_a} = -k_a(X-l_a)\,\vec{x_0}$$

$$\boxed{\vec{F_b} = -k_b(X+L+l_b-h)\,\vec{x_0}}$$

### Q13
> [!INDICATION]
> TRD sur V = {profilé rigide + bloc excitateur}, de masse $M_t = M + \rho A_p L$, dans R0 galiléen ; sommer poids, excitation et efforts des deux ressorts.

#### Solution
$$\boxed{M_t\,\ddot{X} = M_t g + m_e\Omega^{2}\cos(\Omega t) - k_a(X-l_a) - k_b(X+L+l_b-h)}$$

### Q14
> [!INDICATION]
> Équilibre statique : poser $\Omega = 0$, $\ddot{X} = 0$, $X = X_s$ dans l'équation de Q13.

#### Solution
$$\boxed{(M+\rho A_p L)g - k_a(X_s-l_a) - k_b(X_s+L+l_b-h) = 0}$$

### Q15
> [!INDICATION]
> Poser $u = X - X_s$ et retrancher l'équation statique Q14 : les termes constants se compensent, il reste une équation linéaire en $u$.

#### Solution
$$\boxed{M_t\,\ddot{u} + K_t\,u = F_e(t)}$$

avec $F_e(t) = m_e\Omega^{2}\cos\Omega t$, et :

$$\boxed{M_t = M+\rho A_p L}$$

$$\boxed{K_t = k_a+k_b = \frac{3EA_p}{20L}}$$

($\omega_0^{2} = K_t/M_t$, $\omega_0 \approx 61$ rad/s.)

> [!METHODE]
> Toujours se ramener à l'écart à la position d'équilibre : l'équation du mouvement devient homogène au second membre statique près.

### Q16
> [!INDICATION]
> Injecter $u = s(\Omega)\cos\Omega t$ dans (1) : $\ddot u = -\Omega^{2}u$, identifier le coefficient de $\cos\Omega t$.

#### Solution
$$(K_t - M_t\Omega^{2})s(\Omega) = m_e\Omega^{2}$$

$$\boxed{s(\Omega) = \frac{m_e\Omega^{2}}{K_t-M_t\Omega^{2}} = \frac{m_e}{M_t}\frac{\Omega^{2}}{\omega_0^{2}-\Omega^{2}}}$$

### Q17
> [!INDICATION]
> Étudier les limites de $s(\Omega)$ en $0$, $\omega_0^{\pm}$ et $+\infty$ ; placer l'asymptote verticale (résonance) et l'asymptote horizontale.

#### Solution
$s(0)=0$ ; $s\to+\infty$ si $\Omega\to\omega_0^{-}$ ; $s\to-\infty$ si $\Omega\to\omega_0^{+}$ ; $s\to -m_e/M_t$ si $\Omega\to\infty$. Valeurs caractéristiques :

$$\boxed{\omega_0\approx 61\ \text{rad/s}\ (f_0\approx 9{,}7\ \text{Hz})}$$

$$\boxed{\text{asymptote horizontale } -m_e/M_t \approx -4{,}5\ \text{mm}}$$

(Allure décrite en texte : deux branches de part et d'autre de l'asymptote verticale.)

### Q18
> [!INDICATION]
> Pour $\Omega>\omega_0$, quel est le signe de $s(\Omega)$ (phase du déplacement par rapport à l'excitation) ? Que se passe-t-il au voisinage de $\omega_0$ quand le système balaie les fréquences au démarrage ?

> [!INDICATION]
> Quel phénomène physique, absent du modèle, limite l'amplitude à la résonance ? Quelle technologie du vibrateur (vue en I.3) permet d'éviter de stationner à la résonance ?

#### Solution
Pour $\Omega>\omega_0$, $s<0$ : déplacement en **opposition de phase** avec l'excitation. Au voisinage de $\omega_0$ (balayé au démarrage/arrêt), l'amplitude devient très grande (infinie sans amortissement) : risque pour le matériel et l'environnement. L'**amortissement** (frottements, viscoélasticité des coussins et du sol), non pris en compte, limite ce pic. La solution technologique est le **vibrateur à moment variable** (réglage $\alpha=1$ dans la zone dangereuse, Q8), ou la commande à fréquence variable ; en régime établi, on vise $\Omega\gg\omega_0$ (amplitude $\to m_e/M_t$).

### Q19
> [!INDICATION]
> Sans profilé, $M_t = M$ ; pour $\Omega\gg\omega_0$, $s\to -m_e/M$. L'amplitude crête à crête vaut $2|s|$.

#### Solution
$$\boxed{A_{max} = \frac{2m_e}{M} \approx \frac{2\times 16}{3210} \approx 10\ \text{mm}}$$

> [!PIEGE]
> « Crête à crête » = double de l'amplitude $s$ ; ne pas confondre avec l'amplitude simple.

### Q20
> [!INDICATION]
> Le modèle néglige quoi, entre le sol et le profilé ? Penser amortissement, non-linéarité, masse entraînée, déformabilité.

#### Solution
Amortissement (coussins viscoélastiques, sol) ; interaction sol–profilé plus réaliste (ressort + amortisseur, loi non linéaire, décollement, raideur dépendant de l'enfoncement) ; masse de sol entraînée ; déformabilité du profilé (Partie II) ; modèle 3D du sol.

#### Compléments de cours — Partie I (masselottes, engrenage, oscillateur forcé)

**Effort centrifuge d'une masselotte.** Un solide S2 en rotation uniforme ($\dot\theta_2 = \Omega$) autour d'un axe fixe passant par $O_1$ exerce sur son support, par action–réaction, une composante centrifuge $ma\Omega^{2}\vec{x_2}$ (Q1–Q2), à laquelle s'ajoute la composante $m(g-\ddot{X})\vec{x_0}$ due à la pesanteur et à l'accélération d'entraînement du bloc excitateur.

**Engrenage et vibrateur à deux masselottes.** Deux roues dentées identiques engrenant sans glisser imposent $\dot\theta_3 = -\dot\theta_2$ (Q3) ; la résultante des deux composantes centrifuges vaut $ma\Omega^{2}(\vec{x_2}+\vec{x_3})$, verticale si et seulement si les masselottes sont symétriques par rapport à l'axe vertical (Q5–Q6) : $\vec{F}^{c}_{m/1} = 2ma\Omega^{2}\cos\theta_2\,\vec{x_0}$ (Q4).

**Moment variable.** Avec deux paires de masselottes déphasées de $\alpha\pi$, $F_{mc/1} = 2ma\Omega^{2}(\cos\theta_2+\cos(\theta_2-\alpha\pi))$ (Q7) : le réglage continu de $\alpha$ fait varier l'amplitude de l'excitation de $4ma\Omega^{2}$ ($\alpha=0$) à $0$ ($\alpha=1$), ce qui permet de couper l'excitation lors du passage des fréquences de résonance du voisinage (0–20 Hz) au démarrage et à l'arrêt (Q8).

**Oscillateur harmonique forcé.** Le modèle rigide masse–ressorts se ramène, après linéarisation autour de l'équilibre statique $X_s$, à $M_t\ddot u + K_t u = m_e\Omega^{2}\cos\Omega t$ (Q13–Q15). La réponse forcée est $u = s(\Omega)\cos\Omega t$ avec $s(\Omega) = \frac{m_e}{M_t}\frac{\Omega^{2}}{\omega_0^{2}-\Omega^{2}}$ : résonance (asymptote verticale) en $\omega_0 = \sqrt{K_t/M_t}$, opposition de phase pour $\Omega>\omega_0$, asymptote horizontale $-m_e/M_t$ (Q16–Q17). Sans amortissement, le modèle prévoit une amplitude infinie à la résonance : en pratique l'amortissement limite le pic, et le moment variable ou la commande à fréquence variable évite d'y stationner (Q18). L'amplitude crête à crête du bloc excitateur seul à haute fréquence vaut $2m_e/M \approx 10$ mm (Q19).

## Partie II — Modélisation du vibrofonçage à haute fréquence

Cette partie modélise le profilé en **milieu continu 1D** (poutre en vibrations longitudinales) : équation d'ondes et conditions aux limites (Q21–Q22), régime libre par séparation des variables (Q23–Q26), recherche des pulsations propres (Q27–Q31), déformées propres (Q32–Q33), orthogonalité (Q34–Q36), puis projection sur la base modale (Q37–Q38) et réponse en régime permanent (Q39–Q42). **Rappel de cours** : pour une poutre en traction-compression, $N = EA_p\,\partial u/\partial x$ et le PFD d'un tronçon donne $\rho A_p\,\partial^{2}u/\partial t^{2} = \partial N/\partial x$, soit l'équation d'ondes $\partial^{2}u/\partial t^{2} = c^{2}\partial^{2}u/\partial x^{2}$ avec $c^{2} = E/\rho$. Séparation des variables : $u(x,t) = \varphi(x)p(t)$ avec $p'' = -\omega^{2}p$ et $\varphi'' = -(\omega^{2}/c^{2})\varphi$. Un système linéaire homogène admet des solutions non nulles si et seulement si son déterminant est nul.

**II.1–II.2 — Mise en équations**

### Q21
> [!INDICATION]
> Relier $N$ à $\partial u/\partial x$ par la loi de Hooke ($\sigma = E\varepsilon$, $N = \sigma A_p$), puis éliminer $N$ entre l'équation du tronçon et cette loi.

#### Solution
$N = EA_p\,\dfrac{\partial u}{\partial x}$, donc $\dfrac{\partial N}{\partial x} = EA_p\dfrac{\partial^{2}u}{\partial x^{2}}$, et l'équation du tronçon $\rho A_p\partial_{tt}u = \partial_x N$ donne :

$$\boxed{\frac{\partial^{2}u}{\partial t^{2}} - c^{2}\frac{\partial^{2}u}{\partial x^{2}} = 0}$$

$$\boxed{c^{2} = \frac{E}{\rho}}$$

$$\boxed{c = \sqrt{E/\rho} \approx 5{,}2\times 10^{3}\ \text{m/s}}$$

### Q22
> [!INDICATION]
> Isoler les tronçons infinitésimaux aux extrémités : en $x=0$ le tronçon frontal contient la masse $M$, le ressort $k_a$ et l'excitateur ; en $x=L$ il est soumis au ressort $k_b$. Écrire le PFD de chaque tronçon à la limite, avec $N = EA_p\partial_x u$.

> [!INDICATION]
> En $x=0$, le PFD de la tranche frontale s'écrit $M\partial_{tt}u(0,t) = F_e\cos\Omega t - k_a u(0,t) + N(0,t)$ avec $N(0,t) = EA_p\partial_x u(0,t)$ ; en $x=L$, à la limite, $N(L,t) = -k_b u(L,t)$.

#### Solution
En $x=0$ (équation 3) :

$$\boxed{M\frac{\partial^{2}u}{\partial t^{2}}(0,t) - EA_p\frac{\partial u}{\partial x}(0,t) + k_a u(0,t) = F_e\cos(\Omega t)}$$

En $x=L$ (équation 4) :

$$\boxed{EA_p\frac{\partial u}{\partial x}(L,t) + k_b u(L,t) = 0}$$

**II.3 — Solution de (S′)**

### Q23
> [!INDICATION]
> Dériver $u = \varphi(x)p(t)$ : les dérivées en $t$ font sortir $p'$ puis $p'' = -\omega^{2}p$ ; les dérivées en $x$ font sortir $\varphi'$ puis $\varphi'' = -(\omega^{2}/c^{2})\varphi$.

#### Solution
$$\frac{\partial u}{\partial t} = \varphi\,p'$$

$$\frac{\partial u}{\partial x} = \varphi'\,p$$

$$\frac{\partial^{2}u}{\partial t^{2}} = -\omega^{2}u \qquad \frac{\partial^{2}u}{\partial x^{2}} = -\frac{\omega^{2}}{c^{2}}u$$

### Q24
> [!INDICATION]
> Remplacer les deux dérivées secondes dans (2) : les deux termes se compensent.

#### Solution
$$\partial_{tt}u - c^{2}\partial_{xx}u = -\omega^{2}u + \omega^{2}u = 0$$

L'équation (2) est vérifiée.

### Q25
> [!INDICATION]
> Injecter la forme séparée dans (3) et (4) avec $F_e=0$ ; utiliser $\alpha = \omega L/c$ et les données $k_aL/(EA_p)=1/10$, $k_bL/(EA_p)=1/20$, $M/(\rho A_pL)=10$ pour obtenir une matrice à coefficients numériques en $\alpha$.

#### Solution
En $x=0$ : $(k_a-M\omega^{2})A - EA_p\frac{\omega}{c}B = 0$, soit $(0{,}1-10\alpha^{2})A - \alpha B = 0$. En $x=L$ : $(\cos\alpha-20\alpha\sin\alpha)A + (\sin\alpha+20\alpha\cos\alpha)B = 0$ après multiplication par $20$. D'où :

$$\begin{pmatrix} 2-200\alpha^{2} & -20\alpha \\ \cos\alpha-20\alpha\sin\alpha & \sin\alpha+20\alpha\cos\alpha \end{pmatrix} \begin{pmatrix} A \\ B \end{pmatrix} = \begin{pmatrix} 0 \\ 0 \end{pmatrix}$$

### Q26
> [!INDICATION]
> Système homogène en (A,B) : solutions non nulles ssi déterminant nul. Développer le déterminant et mettre en facteur.

> [!INDICATION]
> En développant, regrouper les termes en $\sin\alpha$ et ceux en $\alpha\cos\alpha$ ; le déterminant vaut $2h(\alpha)$.

#### Solution
$$\det(H) = (2-200\alpha^{2})(\sin\alpha+20\alpha\cos\alpha) + 20\alpha(\cos\alpha-20\alpha\sin\alpha) = 2h(\alpha)$$

$$\boxed{h(\alpha) = \alpha(30-2000\alpha^{2})\cos\alpha + (1-300\alpha^{2})\sin\alpha = 0}$$

**II.4 — Pulsations propres approchées**

### Q27
> [!INDICATION]
> Sur $]0,\pi/2[$, $\sin\alpha$ et $\cos\alpha$ sont positifs : étudier le signe de chaque facteur $30-2000\alpha^{2}$ et $1-300\alpha^{2}$, qui s'annulent en $\sqrt{3/200}$ et $1/\sqrt{300}$.

#### Solution
Si $0<\alpha<1/\sqrt{300}\approx0{,}0577$ : les deux facteurs sont positifs, donc $h>0$. Si $\sqrt{3}/\sqrt{200}\approx0{,}1225<\alpha<\pi/2$ : les deux facteurs sont négatifs, donc $h<0$. Les zéros de $]0,\pi/2[$ appartiennent à :

$$\boxed{\left[\frac{1}{\sqrt{300}};\frac{\sqrt{3}}{\sqrt{200}}\right]\approx[0{,}0577;0{,}1225]}$$

### Q28
> [!INDICATION]
> Dériver $h$ terme à terme (dérivée d'un produit), puis factoriser par $\cos\alpha$ et $\sin\alpha$.

#### Solution
$$\boxed{h'(\alpha) = (31-6300\alpha^{2})\cos\alpha + 10\alpha(200\alpha^{2}-63)\sin\alpha}$$

### Q29
> [!INDICATION]
> Sur $[\sqrt{31/6300},\sqrt{3}/\sqrt{200}]$, quel est le signe de $31-6300\alpha^{2}$ ? de $200\alpha^{2}-63$ ? Conclure sur le signe de $h'$, puis utiliser les valeurs de $h$ aux bornes.

#### Solution
Sur $[0{,}0701;0{,}1225]$ : $31-6300\alpha^{2}\le0$ et $200\alpha^{2}-63<0$, $\cos\alpha>0$, $\sin\alpha>0$, donc $h'<0$ : $h$ strictement décroissante. Avec $h(0{,}0701)\approx1{,}3772>0$ et $h(0{,}1225)\approx-0{,}4276<0$ : **un seul zéro** dans cet intervalle.

### Q30
> [!INDICATION]
> Sur le complémentaire $[1/\sqrt{300},\sqrt{31/6300}[$, utiliser les minorations fournies pour minorer $h$ ; conclure avec Q27 et Q29.

#### Solution
Là, $h(\alpha) > 1{,}1610 - 0{,}0334 > 0$ : pas de zéro. **Conclusion** : unique zéro $\alpha_1$ de $h$ dans $]0,\pi/2[$, dans $]\sqrt{31/6300},\sqrt{3}/\sqrt{200}[$ ; numériquement $\alpha_1\approx0{,}1161$.

### Q31
> [!INDICATION]
> Chaque intervalle $I_n$ contient un unique zéro et $h$ y change de signe : penser dichotomie (coupe en deux, sûre) ou Newton-Raphson (tangente, rapide). Écrire les étapes de l'algorithme.

#### Solution
Dichotomie sur $I_n$ (tolérance $\varepsilon$) : tant que $b-a>\varepsilon$, $m=(a+b)/2$ ; si $h(a)h(m)\le0$ alors $b\leftarrow m$ sinon $a\leftarrow m$ ; renvoyer $(a+b)/2$. Variante Newton : $\alpha_{k+1} = \alpha_k - h(\alpha_k)/h'(\alpha_k)$ depuis le milieu de $I_n$.

> [!METHODE]
> Pour une racine isolée dans un intervalle avec changement de signe : dichotomie = méthode sûre ; Newton = rapide si la valeur initiale est bonne (risque de divergence sinon).

**II.5 — Déformées propres**

### Q32
> [!INDICATION]
> La première ligne de (H) donne $B_n$ en fonction de $A_n$ ; poser $A_n=1$ et utiliser $1/\alpha_1\approx8{,}616$, $1/\alpha_2\approx0{,}60196$.

#### Solution
$B_n = (\frac{1}{10\alpha_n}-10\alpha_n)A_n$ ;

$$\boxed{\varphi_1(x)\approx\cos\!\left(\frac{0{,}1161x}{L}\right)-0{,}30\sin\!\left(\frac{0{,}1161x}{L}\right)}$$

$$\boxed{\varphi_2(x)\approx\cos\!\left(\frac{1{,}6612x}{L}\right)-16{,}55\sin\!\left(\frac{1{,}6612x}{L}\right)}$$

### Q33
> [!INDICATION]
> Signe de $\varphi_1$ sur $[0,L]$ ? Signe de $\varphi_2$ et position de son nœud (résoudre $\varphi_2(x)=0$) ? Interpréter : sections en phase ou en opposition de phase.

#### Solution
Mode 1 seul : $\varphi_1>0$ sur $[0,L]$, toutes les sections en phase à $\omega_1\approx60$ rad/s — mouvement quasi rigide. Cumul modes 1 et 2 : superposition de deux harmoniques ; $\varphi_2$ s'annule en $x\approx0{,}036L\approx0{,}36$ m (nœud) — sections de part et d'autre en opposition de phase, forte déformation (mode à $\approx140$ Hz).

**II.6 — Propriétés d'orthogonalité**

### Q34
> [!INDICATION]
> Vérifier bilinéarité, symétrie, positivité ; pour le caractère défini, utiliser la continuité de $f$ sur $[0,L]$.

#### Solution
$\langle f,g\rangle = \frac{EA_p}{c^{2}}\int_0^L fg\,dx + Mf(0)g(0)$ est bilinéaire symétrique, et $\langle f,f\rangle = \frac{EA_p}{c^{2}}\int_0^L f^{2} + Mf(0)^{2}\ge0$ ; si $\langle f,f\rangle=0$ alors $f\equiv0$ par continuité. C'est un produit scalaire.

### Q35
> [!INDICATION]
> $u=\varphi_n p_n$ vérifie (2) ; multiplier (2) par $\varphi_r$, intégrer sur $[0,L]$ et utiliser $p_n''=-\omega_n^{2}p_n$.

#### Solution
$$\boxed{\omega_n^{2}\int_0^L\varphi_n\varphi_r\,dx + c^{2}\int_0^L\varphi_n''\varphi_r\,dx = 0}$$

### Q36
> [!INDICATION]
> Écrire Q35 pour $(n,r)$ et pour $(r,n)$, soustraire, et utiliser le résultat admis sur $\int(\varphi_n''\varphi_r-\varphi_n\varphi_r'')$ ; diviser par $\omega_n^{2}-\omega_r^{2}\neq0$.

#### Solution
En soustrayant : $(\omega_n^{2}-\omega_r^{2})\int\varphi_n\varphi_r = -c^{2}\frac{M(\omega_n^{2}-\omega_r^{2})}{EA_p}\varphi_n(0)\varphi_r(0)$, d'où pour $n\neq r$ :

$$\boxed{\frac{EA_p}{c^{2}}\int_0^L\varphi_n\varphi_r\,dx + M\varphi_n(0)\varphi_r(0) = 0}$$

C'est la relation (6) : les modes propres sont orthogonaux pour ce produit scalaire.

**II.7 — Solution de (S)**

### Q37
> [!INDICATION]
> Partir de (2) écrite avec $N$, multiplier par $\varphi_r$, intégrer sur $[0,L]$, intégrer par parties le terme en $\partial_x N$ ; faire apparaître les termes de bord et utiliser (3) et (4).

> [!INDICATION]
> Les termes de bord sont $EA_p\varphi_r u_x$ en $0$ et $L$ ; les remplacer grâce à (4) en $L$ ($EA_p u_x(L) = -k_b u(L)$) et à (3) en $0$ ($EA_p u_x(0) = M u_{tt}(0) + k_a u(0) - F_e\cos\Omega t$).

#### Solution
$$\frac{EA_p}{c^{2}}\int_0^L\left[\varphi_r\partial_{tt}u + c^{2}\varphi_r'\partial_x u\right]dx + \varphi_r(L)k_bu(L,t) + \varphi_r(0)\left[M\partial_{tt}u(0,t)+k_au(0,t)-F_e\cos\Omega t\right] = 0$$

### Q38
> [!INDICATION]
> Décomposer $u=\sum\varphi_n q_n$ dans la relation de Q37 ; les relations (6) et (7) tuent les termes croisés. Identifier $M_n$, $K_n$, $F_n$.

> [!INDICATION]
> Vérifier que $K_n = \omega_n^{2}M_n$ (cohérence avec le problème propre).

#### Solution
$$\boxed{M_n\ddot q_n + K_n q_n = F_n\cos(\Omega t)}$$

$$\boxed{M_n = \frac{EA_p}{c^{2}}\int_0^L\varphi_n^{2}\,dx + M\varphi_n(0)^{2}}$$

$$\boxed{K_n = EA_p\int_0^L\varphi_n'^{2}\,dx + k_a\varphi_n(0)^{2} + k_b\varphi_n(L)^{2} = \omega_n^{2}M_n}$$

$$\boxed{F_n = F_e\varphi_n(0) = F_e}$$

**II.8 — Réponse en régime permanent**

### Q39
> [!INDICATION]
> Majorer $|f_n(x_0)|$ par la borne admise en $\alpha_n^{-3}$, minorer $\alpha_n$ par $(2n-3)\pi/2$, et reconnaître une série de Riemann convergente.

#### Solution
Pour $n\ge5$ : $|f_n(x_0)|\le\dfrac{6L^{2}}{Mc^{2}\alpha_n^{3}}$ et $\alpha_n\ge(2n-3)\pi/2$, donc $\sum\alpha_n^{-3}$ converge (Riemann, exposant 3). La série $\sum f_n$ converge normalement sur $[0,L]$.

### Q40
> [!INDICATION]
> En statique, $u''=0$ donc $u=ax+b$ ; les deux CL donnent deux équations pour $a$ et $b$. Exprimer $EA_p$ grâce à $M=10\rho A_pL$ et $c^{2}=E/\rho$.

> [!INDICATION]
> Éliminer $b$ entre $-EA_p a + k_a b = F_e$ et $EA_p a + k_b(aL+b) = 0$, puis remplacer $k_a$, $k_b$ et $EA_p = Mc^{2}/(10L)$.

#### Solution
$-EA_pa+k_ab = F_e$ et $EA_pa+k_b(aL+b)=0$. Avec $k_a=EA_p/(10L)$, $k_b=EA_p/(20L)$, $EA_p = Mc^{2}/(10L)$ :

$$\boxed{a = -\frac{100F_eL}{31Mc^{2}}}$$

$$\boxed{b = \frac{2100F_eL^{2}}{31Mc^{2}}}$$

Soit $u(x) = \frac{100F_eL}{31Mc^{2}}(21L-x)$.

### Q41
> [!INDICATION]
> En statique, $q_n = F_e/K_n$ : la somme de tous les modes redonne $u(x)$. Le résidu statique est ce qui reste quand on enlève les modes 1 et 2.

#### Solution
$$\boxed{r(x) = u(x) - \frac{F_e\varphi_1(x)}{K_1} - \frac{F_e\varphi_2(x)}{K_2}}$$

avec $K_1\approx3600\times3290$, $K_2\approx739600\times43500$. Approximation :

$$\boxed{u(x,t)\approx(f_1(x)+f_2(x)+r(x))F_e\cos(\Omega t)}$$

### Q42
> [!INDICATION]
> Lire le tableau : à 30/50 Hz, $U$ est uniforme (mouvement de bloc) et grand ; à 150 Hz, $U(0)$ est faible et $U$ croît vers le pied. Pour un profilé enfoncé à mi-hauteur, quelles vibrations le sol reçoit ? Et à amplitude égale, comment varie l'accélération (efficacité) avec la fréquence ?

#### Solution
À 30 Hz, la partie enterrée du profilé se déplace de $\approx9{,}7$ mm en bloc : fortes vibrations transmises au sol. À 150 Hz (proche du mode 2), la tête est quasi immobile ($-0{,}5$ mm) et le pied atteint $2{,}31$ mm ; or l'accélération, qui gouverne la fluidification, croît comme $\Omega^{2}$ : $(150/30)^{2}=25$ fois plus grande à déplacement égal. **Avantage du vibrofonçage résonant** : même efficacité de fonçage avec des déplacements de surface bien plus faibles → réduction des nuisances (vibrations, bruit, risque pour les structures voisines).

> [!METHODE]
> En vibrations forcées, l'effet sur le milieu extérieur passe par l'accélération $\Omega^{2}U$ : à haute fréquence, un petit déplacement suffit.

#### Compléments de cours — Partie II (ondes 1D et base modale)

**Équation d'ondes et conditions aux limites.** Pour une poutre en traction-compression, $N = EA_p\,\partial_x u$ et $\rho A_p\,\partial_{tt}u = \partial_x N$ donnent $\partial_{tt}u = c^{2}\partial_{xx}u$ avec $c^{2}=E/\rho$ (ici $c\approx5{,}2$ km/s). Aux extrémités, les CL mêlent la poutre ($EA_p\partial_x u$) à la masse $M$ + ressort $k_a$ + excitateur en $x=0$, et au ressort $k_b$ en $x=L$ (Q22).

**Séparation des variables et pulsations propres.** $u=\varphi(x)p(t)$ avec $p''=-\omega^{2}p$ conduit à $\varphi(x) = A\cos(\omega x/c)+B\sin(\omega x/c)$ ; les CL forment un système homogène en (A,B) dont le déterminant nul donne l'équation aux pulsations $h(\alpha)=0$, $\alpha=\omega L/c$ (Q25–Q26). Les racines $\alpha_n$ se localisent une par intervalle de longueur $\pi/2$ et se calculent par dichotomie ou Newton (Q27–Q31) : $\alpha_1\approx0{,}1161$, $\alpha_2\approx1{,}6612$, $\alpha_3\approx4{,}7440$, soit $f_1\approx9{,}6$ Hz, $f_2\approx140$ Hz, $f_3\approx390$ Hz. Les déformées propres $\varphi_n$ (normalisées par $A_n=1$) sont données par (5) (Q32).

**Orthogonalité modale.** Le produit scalaire $\langle f,g\rangle = \frac{EA_p}{c^{2}}\int_0^L fg\,dx + Mf(0)g(0)$ (Q34) rend les modes propres orthogonaux (Q35–Q36, relation (6)), ainsi que leurs dérivées avec les termes de raideur (relation (7)). C'est ce qui permet de projeter l'équation du mouvement sur chaque mode (Q37–Q38) : $M_n\ddot q_n + K_n q_n = F_n\cos\Omega t$ avec $K_n=\omega_n^{2}M_n$ et $F_n = F_e$ (car $\varphi_n(0)=1$).

**Réponse forcée et résidu statique.** En régime permanent, $q_n = \frac{F_n}{M_n(\omega_n^{2}-\Omega^{2})}\cos\Omega t$ et $u(x,t)=\sum\varphi_n q_n$. La décroissance rapide des $f_n$ (borne en $\alpha_n^{-3}$, Q39) justifie de ne garder que les modes 1 et 2, le reste étant approché par le **résidu statique** $r(x) = u_{statique}(x) - \frac{F_e\varphi_1}{K_1} - \frac{F_e\varphi_2}{K_2}$, où $u_{statique}(x) = \frac{100F_eL}{31Mc^{2}}(21L-x)$ (Q40–Q41).

**Interprétation physique (Q42).** À basse fréquence le profilé vibre en bloc et transmet de grands déplacements au sol ; à haute fréquence (résonante), la tête est quasiment immobile (nœud proche de $x=0$) et l'accélération $\propto\Omega^{2}$ assure la fluidification avec des déplacements de surface faibles : c'est l'intérêt du vibrofonçage résonant pour la réduction des nuisances.

## Bilan

**Méthodes à retenir** :

- Cinématique/dynamique du solide : dérivée d'un vecteur tournant, TRD dans un repère galiléen (justifié par translation uniforme), action–réaction pour l'effort transmis (Q1–Q2) ; roulement sans glissement pour un engrenage, $\theta_3=-\theta_2$ (Q3) ; résultante verticale par annulation de la composante transversale (Q5–Q6).
- Vibrateur à moment variable : $F_{mc/1} = 2ma\Omega^{2}(\cos\theta_2+\cos(\theta_2-\alpha\pi))$, nul pour $\alpha=1$ — permet de couper l'excitation au passage des résonances de 0–20 Hz (Q7–Q8) ; $m_e = 4ma \approx 16$ kg·m, $F_{max} = m_e\Omega_{max}^{2}\approx 1$ MN (Q9–Q11).
- Modèle rigide : $M_t\ddot u + K_t u = F_e(t)$ autour de l'équilibre statique, avec $M_t = M+\rho A_pL$, $K_t = k_a+k_b$ (Q12–Q15) ; réponse harmonique $s(\Omega)=\frac{m_e}{M_t}\frac{\Omega^{2}}{\omega_0^{2}-\Omega^{2}}$, résonance en $\omega_0\approx61$ rad/s, opposition de phase au-delà, asymptote $-m_e/M_t$ (Q16–Q18) ; amplitude crête à crête $A_{max} = 2m_e/M\approx10$ mm (Q19).
- Ondes 1D : $c=\sqrt{E/\rho}$, séparation des variables, CL avec masse et ressorts aux extrémités (Q21–Q22) ; déterminant nul → équation aux pulsations $h(\alpha)=0$ (Q23–Q26) ; localisation des racines, dichotomie/Newton (Q27–Q31).
- Base modale : produit scalaire $\frac{EA_p}{c^{2}}\int fg + Mf(0)g(0)$, orthogonalité (6)–(7), équations modales $M_n\ddot q_n+K_nq_n=F_e\cos\Omega t$ avec $K_n=\omega_n^{2}M_n$ (Q34–Q38) ; convergence en $\alpha_n^{-3}$ (Q39) ; résidu statique $u(x)=\frac{100F_eL}{31Mc^{2}}(21L-x)$ (Q40–Q41).
- Interprétation : à haute fréquence résonante, tête immobile + accélération $\propto\Omega^{2}$ = fonçage efficace et nuisances réduites (Q42).

**Pré-requis à revoir** : TRD et cinématique du solide, engrenages et roulement sans glissement, oscillateur harmonique forcé et résonance, équation d'ondes 1D et séparation des variables, déterminant d'un système homogène, séries de fonctions et convergence normale, intégration par parties.

**Questions classiques transposables** : Q1–Q2 (effort centrifuge), Q3 (engrenage), Q7–Q8 (moment variable), Q10–Q11 (moment excentrique et force centrifuge), Q15–Q17 (oscillateur forcé, résonance), Q19 (amplitude crête à crête), Q21–Q22 (ondes et CL), Q26 (équation aux pulsations), Q31 (dichotomie), Q34–Q36 (orthogonalité modale), Q38 (équations modales), Q42 (lecture de tableau et enjeu environnemental).

**Limites** : figures non OCRisées (tracés de Q6, Q7, Q17 décrits en texte ; courbes de la figure 11) ; aucune valeur non déductible de l'énoncé n'a été inventée.
