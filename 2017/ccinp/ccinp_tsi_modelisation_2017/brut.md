# CCINP TSI — Modélisation 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Modélisation du concours CCINP, filière TSI, session 2017 (jeudi 4 mai, 8 h – 11 h, 16 pages, calculatrices interdites). Le sujet porte sur le **vibrofonçage** (enfoncement de profilés métalliques dans un sol meuble par vibrations) et comporte **42 questions** en deux parties : la **Partie I** modélise le vibrateur à masselottes excentrées en basse fréquence (20–50 Hz) — effort centrifuge, vibrateur à moment variable, puis modèle rigide masse–ressorts et régime harmonique forcé ; la **Partie II** modélise le profilé comme un milieu continu 1D en vibrations longitudinales à haute fréquence (> 100 Hz) — équation d'ondes, conditions aux limites, pulsations et déformées propres, orthogonalité modale, réponse forcée par série de modes, et comparaison des nuisances basse/haute fréquence.

Notions mobilisées : cinématique et dynamique du solide (TRD), engrenages, régime sinusoïdal forcé, équation d'ondes 1D, séparation des variables, déterminant et racines d'une équation aux pulsations, produit scalaire et orthogonalité, intégration par parties, convergence de séries de fonctions.

**Limite de la source** : le sujet a été extrait en texte sans OCR des figures ; pour les questions de tracé (Q6, Q7, Q17) l'allure est décrite en texte précis, et aucune valeur non déductible du texte n'est inventée.

## Partie I — Modélisation du vibrofonçage à basse fréquence

**I.1 — Effort centrifuge**

### Q1
#### Solution
Position de $G_2$ dans R0 : $\vec{O_0G_2} = \vec{O_0O_1} + \vec{O_1G_2} = X\vec{x_0} + a\vec{x_2}$. En dérivant deux fois dans R0, avec $\dfrac{d\vec{x_2}}{dt}\Big/_{R_0} = \dot\theta_2\,\vec{y_2}$ et $\dfrac{d\vec{y_2}}{dt}\Big/_{R_0} = -\dot\theta_2\,\vec{x_2}$ :

$$\vec{V}(G_2,2/0) = \dot{X}\,\vec{x_0} + a\dot\theta_2\,\vec{y_2}$$

$$\vec{\Gamma}(G_2,2/0) = \ddot{X}\,\vec{x_0} + a\ddot\theta_2\,\vec{y_2} - a\dot\theta_2^{\,2}\,\vec{x_2}$$

Comme $\ddot\theta_2 = 0$ (rotation à vitesse uniforme) :

$$\boxed{\vec{\Gamma}(G_2,2/0) = \ddot{X}\,\vec{x_0} - a\,\dot\theta_2^{\,2}\,\vec{x_2}}$$

### Q2
#### Solution
R0 est galiléen car S0 est en **translation uniforme** par rapport au sol, supposé galiléen (translation à vitesse constante). Le TRD appliqué à S2 dans R0 s'écrit :

$$m\vec{\Gamma}(G_2,2/0) = m\vec{g} + \vec{R}_{1\to 2}$$

où $\vec{g} = g\vec{x_0}$ (pesanteur) et $\vec{R}_{1\to 2}$ est l'action de la liaison pivot en $O_1$. D'où :

$$\vec{R}_{1\to 2} = m(\ddot{X}-g)\,\vec{x_0} - ma\dot\theta_2^{\,2}\,\vec{x_2}$$

Par action–réaction, l'effort exercé par la masselotte sur le bloc excitateur S1 est $\vec{F}_{m/1} = -\vec{R}_{1\to 2}$ :

$$\boxed{\vec{F}_{m/1} = m(g-\ddot{X})\,\vec{x_0} + ma\dot\theta_2^{\,2}\,\vec{x_2}}$$

La composante centrifuge est $\vec{F}^{c}_{m/1} = ma\dot\theta_2^{\,2}\,\vec{x_2}$.

**I.2 — Vibrateur à deux masselottes**

### Q3
#### Solution
Les deux roues dentées identiques (rayon $R$), solidaires de S2 et S3, engrènent sans glisser au point I : $\vec{V}(I,2/1) = \vec{V}(I,3/1)$, soit $R\dot\theta_2 = -R\dot\theta_3$ :

$$\boxed{\dot\theta_3 = -\dot\theta_2}$$

$$\boxed{\theta_3 = -\theta_2 + \text{constante}}$$

(la constante est nulle pour le réglage symétrique de la figure 4).

### Q4
#### Solution
Chaque masselotte exerce sur S1 la composante centrifuge $ma\Omega^{2}\vec{x_i}$ (avec $\Omega = |\dot\theta_2| = |\dot\theta_3|$). La résultante est :

$$\vec{F}^{c}_{m/1} = ma\Omega^{2}(\vec{x_2}+\vec{x_3})$$

Avec $\vec{x_2} = \cos\theta_2\,\vec{x_0}+\sin\theta_2\,\vec{y_0}$ et $\theta_3 = -\theta_2$ (Q3), on a $\vec{x_2}+\vec{x_3} = 2\cos\theta_2\,\vec{x_0}$ :

$$\boxed{\vec{F}^{c}_{m/1} = 2ma\Omega^{2}\cos\theta_2\;\vec{x_0}}$$

### Q5
#### Solution
La résultante reste verticale à tout instant si et seulement si sa composante selon $\vec{y_0}$ est nulle, soit $\sin\theta_2 + \sin\theta_3 = 0$ :

$$\boxed{\sin\theta_2+\sin\theta_3 = 0}$$

Les solutions sont $\theta_3 = -\theta_2$ (mod $2\pi$) ou $\theta_3 = \pi+\theta_2$ (mod $2\pi$) : les deux masselottes sont symétriques par rapport à l'axe vertical $(O_1,\vec{x_0})$.

### Q6
#### Solution
On retient $\theta_3 = -\theta_2$. Pour $\theta_2 \approx \pi/4$ : S2 est inclinée de $+45°$ par rapport à $\vec{x_0}$ et S3 de $-45°$, symétriques par rapport à l'axe vertical (description textuelle du schéma demandé). La résultante vaut alors $2ma\Omega^{2}\cos(\pi/4)\,\vec{x_0} = \sqrt{2}\,ma\Omega^{2}\,\vec{x_0}$.

**I.3 — Vibrateur à moment variable**

### Q7
#### Solution
$F_{mc/1}(\theta_2) = 2ma\Omega^{2}\bigl(\cos\theta_2 + \cos(\theta_2-\alpha\pi)\bigr)$, tracée sur $[0,2\pi]$ (abscisse $\theta_2$, ordonnée $F_{mc/1}$) :

- $\alpha = 0$ : $F_{mc/1} = 4ma\Omega^{2}\cos\theta_2$, sinusoïde d'amplitude $4ma\Omega^{2}$ ;
- $0<\alpha<1$ (on prend $\alpha = 1/2$) : $F_{mc/1} = 2ma\Omega^{2}(\cos\theta_2+\sin\theta_2) = 2\sqrt{2}\,ma\Omega^{2}\cos(\theta_2-\pi/4)$, sinusoïde d'amplitude $2\sqrt{2}\,ma\Omega^{2} \approx 2{,}83\,ma\Omega^{2}$, déphasée de $\pi/4$ ;
- $\alpha = 1$ : $F_{mc/1} = 2ma\Omega^{2}(\cos\theta_2 - \cos\theta_2) = 0$, courbe confondue avec l'axe des abscisses.

Les trois courbes sont des sinusoïdes de période $2\pi$ centrées sur l'axe.

### Q8
#### Solution
Au démarrage et à l'arrêt, la vitesse de rotation balaie les basses fréquences : la fréquence d'excitation $f = \Omega/2\pi$ traverse le spectre 0–20 Hz où se situent les fréquences de résonance du sol, des bâtiments voisins, du vibrateur et du bras de grue. Tant que $f$ est dans ce spectre, on règle le déphasage $\alpha = 1$, ce qui annule le moment excentrique effectif ($F_{mc/1} = 0$, Q7) : aucune force d'excitation n'est appliquée, donc aucune résonance ne peut s'amplifier. Une fois la zone dangereuse franchie, on diminue progressivement $\alpha$ pour augmenter le moment jusqu'au régime nominal (on peut aussi franchir rapidement la zone grâce à un variateur de fréquence).

### Q9
#### Solution
$(O_2,\vec{x_2},\vec{y_2})$ et $(O_2,\vec{x_2},\vec{z_2})$ sont deux plans de symétrie matérielle du solide S2 ; le centre d'inertie appartient à leur intersection, la droite $(O_2,\vec{x_2})$ :

$$\boxed{\vec{O_2G_2} = a\,\vec{x_2}}$$

### Q10
#### Solution
Avec $a = \dfrac{4R}{3\pi} = \dfrac{4R}{3}\times\dfrac{1}{\pi} \approx \dfrac{4\times 0{,}168}{3}\times 0{,}32 = 0{,}0717$ m :

$$m_e = 4ma = 4\times 56\times 0{,}0717 \approx 16{,}1\ \text{kg}\cdot\text{m}$$

$$\boxed{m_e \approx 16\ \text{kg}\cdot\text{m}}$$

### Q11
#### Solution
$\Omega_{max} = 2400\ \text{tr/min} = \dfrac{2400\times 2\pi}{60} = 80\pi\ \text{rad/s}$. Avec $\pi^{2}\approx 10$ :

$$F_{max} = m_e\Omega_{max}^{2} \approx 16\times (80\pi)^{2} = 16\times 6400\,\pi^{2} \approx 1{,}0\times 10^{6}\ \text{N}$$

$$\boxed{F_{max} \approx 10^{6}\ \text{N}\ \text{(ordre de grandeur 1 MN, soit }10^{3}\text{ kN)}}$$

**I.4 — Étude du modèle rigide**

### Q12
#### Solution
Dans R0, avec le paramétrage $X(t)$ de la figure 8 :

$$\boxed{\vec{O_0G} = X\,\vec{x_0}}$$

$$\boxed{\vec{O_0I} = (X+L)\,\vec{x_0}}$$

$$\boxed{\vec{O_0J_0} = h\,\vec{x_0}}$$

$$\boxed{\vec{IJ_0} = (h-X-L)\,\vec{x_0}}$$

Ressort $a$ (raideur $k_a$, longueur à vide $l_a$), attaché entre S0 et G : allongement $X-l_a$, effort sur V en G :

$$\vec{F_a} = -k_a(X-l_a)\,\vec{x_0}$$

Ressort $b$ (raideur $k_b$, longueur à vide $l_b$), entre I et $J_0$ : allongement $(h-X-L)-l_b$, effort sur V en I :

$$\boxed{\vec{F_b} = -k_b(X+L+l_b-h)\,\vec{x_0}}$$

### Q13
#### Solution
TRD appliqué à $V = \{S_p, M\}$ (masse totale $M_t = M + \rho A_p L$) dans R0 galiléen :

$$M_t\,\ddot{X}\,\vec{x_0} = M_t g\,\vec{x_0} + \vec{F_e} + \vec{F_a} + \vec{F_b}$$

avec $\vec{F_e} = m_e\Omega^{2}\cos(\Omega t)\,\vec{x_0}$. D'où l'équation du mouvement :

$$\boxed{M_t\,\ddot{X} = M_t g + m_e\Omega^{2}\cos(\Omega t) - k_a(X-l_a) - k_b(X+L+l_b-h)}$$

### Q14
#### Solution
À l'équilibre statique ($\Omega = 0$, $X = X_s$, $\ddot{X}=0$), Q13 donne :

$$\boxed{(M+\rho A_p L)\,g - k_a(X_s-l_a) - k_b(X_s+L+l_b-h) = 0}$$

### Q15
#### Solution
On pose $u(t) = X(t) - X_s$. En retranchant l'équation de Q14 de celle de Q13, les termes statiques se compensent :

$$\boxed{M_t\,\ddot{u}(t) + K_t\,u(t) = F_e(t)}$$

avec $F_e(t) = m_e\Omega^{2}\cos(\Omega t)$, et :

$$\boxed{M_t = M + \rho A_p L}$$

$$\boxed{K_t = k_a + k_b = \frac{3EA_p}{20L}}$$

C'est l'équation (1). On a $\omega_0^{2} = K_t/M_t \approx 61^{2}\ \text{rad}^{2}/\text{s}^{2}$ ($f_0 \approx 9{,}7$ Hz).

### Q16
#### Solution
On cherche $u(t) = s(\Omega)\cos(\Omega t)$. En injectant dans (1) ($\ddot u = -\Omega^{2}s\cos\Omega t$) :

$$(K_t - M_t\Omega^{2})\,s(\Omega) = m_e\Omega^{2}$$

$$\boxed{s(\Omega) = \frac{m_e\Omega^{2}}{K_t - M_t\Omega^{2}} = \frac{m_e}{M_t}\,\frac{\Omega^{2}}{\omega_0^{2}-\Omega^{2}}}$$

Solution particulière : $u_p(t) = s(\Omega)\cos(\Omega t)$.

### Q17
#### Solution
Allure de $s(\Omega)$ (décrite en texte) : $s(0) = 0$ ; $s \to +\infty$ quand $\Omega \to \omega_0^{-}$ ; $s \to -\infty$ quand $\Omega \to \omega_0^{+}$ ; $s \to -m_e/M_t$ quand $\Omega \to +\infty$. Valeurs caractéristiques :

$$\boxed{\omega_0 \approx 61\ \text{rad/s}\ \ (f_0 \approx 9{,}7\ \text{Hz}) \text{ : asymptote verticale (résonance)}}$$

$$\boxed{s \xrightarrow[\Omega\to\infty]{} -\frac{m_e}{M_t} \approx -\frac{16}{3531} \approx -4{,}5\ \text{mm} \text{ : asymptote horizontale}}$$

La courbe comporte deux branches de part et d'autre de $\omega_0$.

### Q18
#### Solution
Pour $\Omega > \omega_0$, $s(\Omega) < 0$ : le déplacement est en **opposition de phase** avec l'effort d'excitation. Au voisinage de $\omega_0$ (que le système balaie nécessairement au démarrage et à l'arrêt), l'amplitude devient très grande — infinie dans ce modèle sans amortissement — ce qui est préjudiciable pour le vibrateur, la grue et les structures voisines. Le phénomène non pris en compte qui tend à réduire ce problème est **l'amortissement** (frottements, viscoélasticité des coussins et du sol), qui limite le pic de résonance. La solution technologique qui l'annule complètement est le **vibrateur à moment variable** (réglage $\alpha = 1$ tant que la fréquence est dans la zone dangereuse, Q8), éventuellement complété par une commande à fréquence variable ; en régime établi, on fonctionne de préférence à $\Omega \gg \omega_0$, où l'amplitude tend vers la valeur finie $m_e/M_t$.

### Q19
#### Solution
Sans profilé, $M_t = M$, et pour $\Omega \gg \omega_0$ (régime forcé) : $s \to -m_e/M$. Le déplacement crête à crête du bloc excitateur est $A_{max} = 2|s|$ :

$$\boxed{A_{max} = \frac{2m_e}{M} \approx \frac{2\times 16}{3210} \approx 1{,}0\times 10^{-2}\ \text{m} \approx 10\ \text{mm}}$$

### Q20
#### Solution
Améliorations proposées : modéliser l'**amortissement** (coussins viscoélastiques, amortissement du sol) ; rendre l'interaction sol–profilé plus réaliste (ressort + amortisseur en parallèle, loi de comportement non linéaire, voire élasto-plastique avec décollement possible, raideur dépendant de l'enfoncement) ; prendre en compte la **masse de sol entraînée** par le profilé et l'effort de pointe transmis au sol ; modéliser le profilé comme déformable (Partie II) ; passer à un modèle tridimensionnel du sol.

## Partie II — Modélisation du vibrofonçage à haute fréquence

**II.1–II.2 — Mise en équations**

### Q21
#### Solution
Loi de comportement de la poutre en traction-compression : $N(x,t) = EA_p\,\varepsilon = EA_p\,\dfrac{\partial u}{\partial x}$. L'équation dynamique du tronçon $\rho A_p\,\dfrac{\partial^{2}u}{\partial t^{2}} = \dfrac{\partial N}{\partial x}$ devient :

$$\boxed{\frac{\partial^{2}u}{\partial t^{2}} - c^{2}\,\frac{\partial^{2}u}{\partial x^{2}} = 0}$$

$$\boxed{c^{2} = \frac{E}{\rho}}$$

$$\boxed{c = \sqrt{\frac{2{,}1\times 10^{11}}{7800}} \approx 5{,}2\times 10^{3}\ \text{m/s}}$$

### Q22
#### Solution
Démarche : on isole les tronçons infinitésimaux situés aux deux extrémités. En $x=0$, le tronçon frontal comporte la masse $M$, le ressort $k_a$ et l'excitateur ; le PFD selon $\vec{x_0}$, avec $N(0,t) = EA_p\,\dfrac{\partial u}{\partial x}(0,t)$, donne l'équation (3) :

$$\boxed{M\frac{\partial^{2}u}{\partial t^{2}}(0,t) - EA_p\frac{\partial u}{\partial x}(0,t) + k_a\,u(0,t) = F_e\cos(\Omega t)}$$

En $x=L$, le tronçon terminal est soumis au ressort $k_b$ (point d'attache $J_0$) ; à la limite, l'effort $N(L,t) = EA_p\,\dfrac{\partial u}{\partial x}(L,t)$ équilibre l'effort du ressort, d'où l'équation (4) :

$$\boxed{EA_p\frac{\partial u}{\partial x}(L,t) + k_b\,u(L,t) = 0}$$

**II.3 — Solution de (S′)**

### Q23
#### Solution
Avec $u(x,t) = \varphi(x)p(t)$, $\varphi(x) = A\cos\dfrac{\omega x}{c} + B\sin\dfrac{\omega x}{c}$ et $p(t) = C\cos\omega t + D\sin\omega t$ :

$$\frac{\partial u}{\partial t} = \varphi(x)\,p'(t)$$

$$\frac{\partial u}{\partial x} = \varphi'(x)\,p(t)$$

$$\frac{\partial^{2}u}{\partial t^{2}} = \varphi(x)\,p''(t) = -\omega^{2}\,u(x,t)$$

$$\frac{\partial^{2}u}{\partial x^{2}} = \varphi''(x)\,p(t) = -\frac{\omega^{2}}{c^{2}}\,u(x,t)$$

### Q24
#### Solution
En reportant dans (2) :

$$\frac{\partial^{2}u}{\partial t^{2}} - c^{2}\frac{\partial^{2}u}{\partial x^{2}} = -\omega^{2}u + c^{2}\frac{\omega^{2}}{c^{2}}u = 0$$

L'équation (2) est vérifiée pour tout $(x,t)$.

### Q25
#### Solution
En injectant la forme séparée dans (3) et (4) avec $F_e = 0$, et en utilisant $\alpha = \omega L/c$, $k_a L/(EA_p) = 1/10$, $k_b L/(EA_p) = 1/20$ et $M/(\rho A_p L) = 10$, on obtient le système linéaire homogène (H) :

$$\begin{pmatrix} 2-200\alpha^{2} & -20\alpha \\ \cos\alpha-20\alpha\sin\alpha & \sin\alpha+20\alpha\cos\alpha \end{pmatrix} \begin{pmatrix} A \\ B \end{pmatrix} = \begin{pmatrix} 0 \\ 0 \end{pmatrix}$$

### Q26
#### Solution
(H) admet des solutions non nulles si et seulement si son déterminant est nul. En développant (les termes se regroupent) :

$$\det(H) = 2\Bigl[\alpha(30-2000\alpha^{2})\cos\alpha + (1-300\alpha^{2})\sin\alpha\Bigr]$$

La condition nécessaire et suffisante est donc l'équation aux pulsations :

$$\boxed{h(\alpha) = \alpha(30-2000\alpha^{2})\cos\alpha + (1-300\alpha^{2})\sin\alpha = 0}$$

**II.4 — Pulsations propres approchées**

### Q27
#### Solution
Sur $]0,\pi/2[$, $\cos\alpha>0$ et $\sin\alpha>0$. Si $0<\alpha<1/\sqrt{300}\approx 0{,}0577$, alors $1-300\alpha^{2}>0$ et $30-2000\alpha^{2}>0$, donc $h(\alpha)>0$. Si $\sqrt{3}/\sqrt{200}\approx 0{,}1225<\alpha<\pi/2$, alors $30-2000\alpha^{2}<0$ et $1-300\alpha^{2}<1-4{,}5<0$, donc $h(\alpha)<0$. Les seuls zéros possibles dans $]0,\pi/2[$ appartiennent donc à :

$$\boxed{\left[\frac{1}{\sqrt{300}};\frac{\sqrt{3}}{\sqrt{200}}\right] \approx [0{,}0577; 0{,}1225]}$$

### Q28
#### Solution
En dérivant $h(\alpha) = (30\alpha-2000\alpha^{3})\cos\alpha + (1-300\alpha^{2})\sin\alpha$ :

$$\boxed{h'(\alpha) = (31-6300\alpha^{2})\cos\alpha + 10\alpha(200\alpha^{2}-63)\sin\alpha}$$

### Q29
#### Solution
Sur $[\sqrt{31/6300},\,\sqrt{3}/\sqrt{200}] \approx [0{,}0701; 0{,}1225]$ : on a $31-6300\alpha^{2}\le 0$ et $200\alpha^{2}-63 \le 200\times 0{,}015-63 < 0$, tandis que $\cos\alpha>0$ et $\sin\alpha>0$. Donc $h'(\alpha)<0$ sur cet intervalle : $h$ y est **strictement décroissante**. Comme $h(0{,}0701)\approx 1{,}3772>0$ et $h(0{,}1225)\approx -0{,}4276<0$, le théorème des valeurs intermédiaires garantit un zéro, et la stricte monotonie en garantit **un seul** dans $[\sqrt{31/6300},\,\sqrt{3}/\sqrt{200}]$.

### Q30
#### Solution
Sur $[1/\sqrt{300},\,\sqrt{31/6300}[$, les minorations de l'énoncé donnent $\alpha(30-2000\alpha^{2})\cos\alpha > 1{,}1610$ et $(1-300\alpha^{2})\sin\alpha > -0{,}0334$, donc $h(\alpha) > 1{,}1610-0{,}0334 > 0$ : aucun zéro sur cet intervalle. **Conclusion** : $h$ possède un **unique zéro** $\alpha_1$ dans $]0,\pi/2[$, et il appartient à $]\sqrt{31/6300},\,\sqrt{3}/\sqrt{200}[$ ; numériquement $\alpha_1 \approx 0{,}1161$ (soit $\omega_1 \approx 60$ rad/s, $f_1 \approx 9{,}6$ Hz).

### Q31
#### Solution
Pour $n\ge 2$, on admet que la $n$-ième racine $\alpha_n>0$ est l'unique zéro de $h$ dans $I_n = \bigl]((2n-3)\pi/2,\,(n-1)\pi\bigr[$ (et pour $n=1$, dans $]0,\pi/2[$ après localisation par Q27–Q30). **Méthode : dichotomie** sur chaque intervalle où $h$ change de signe. Algorithme (tolérance $\varepsilon$) :

- poser $a$ et $b$ bornes de $I_n$ (avec $h(a)h(b)<0$) ;
- tant que $b-a > \varepsilon$ : $m \leftarrow (a+b)/2$ ; si $h(a)h(m)\le 0$ alors $b \leftarrow m$, sinon $a \leftarrow m$ ;
- renvoyer $(a+b)/2$, valeur approchée de $\alpha_n$ à $\varepsilon$ près.

Variante : Newton-Raphson, $\alpha_{k+1} = \alpha_k - h(\alpha_k)/h'(\alpha_k)$, initialisé au milieu de $I_n$, arrêté quand $|h(\alpha_k)| < \text{tol}$.

**II.5 — Déformées propres**

### Q32
#### Solution
La première équation de (H) donne $B_n = \bigl(\frac{1}{10\alpha_n}-10\alpha_n\bigr)A_n$ ; avec $A_n = 1$ :

$$\varphi_n(x) = \cos\!\left(\frac{\alpha_n x}{L}\right) + \left(\frac{1}{10\alpha_n}-10\alpha_n\right)\sin\!\left(\frac{\alpha_n x}{L}\right)$$

Avec $1/\alpha_1 \approx 8{,}616$ (coefficient $0{,}8616-1{,}161 = -0{,}30$) :

$$\boxed{\varphi_1(x) \approx \cos\!\left(\frac{0{,}1161\,x}{L}\right) - 0{,}30\,\sin\!\left(\frac{0{,}1161\,x}{L}\right)}$$

Avec $1/\alpha_2 \approx 0{,}60196$ (coefficient $0{,}0602-16{,}612 = -16{,}55$) :

$$\boxed{\varphi_2(x) \approx \cos\!\left(\frac{1{,}6612\,x}{L}\right) - 16{,}55\,\sin\!\left(\frac{1{,}6612\,x}{L}\right)}$$

($L = 10$ m, $x$ en mètres ; courbes de la figure 12.)

### Q33
#### Solution
- **Mode 1 seul** ($u = \varphi_1 p_1$) : $\varphi_1 > 0$ sur $[0,L]$ (car $\alpha_1 = 0{,}1161 \ll \pi$ et $\varphi_1(L)\approx 0{,}96>0$) : toutes les sections oscillent **en phase** à la pulsation $\omega_1 \approx 60$ rad/s ; la poutre a un mouvement d'ensemble quasi rigide (on retrouve le mode « rigide » de la Partie I).
- **Cumul des modes 1 et 2** ($u = \varphi_1 p_1 + \varphi_2 p_2$) : superposition de deux oscillations harmoniques de pulsations différentes ($\omega_1 \approx 60$, $\omega_2 \approx 860$ rad/s) ; $\varphi_2$ s'annule pour $\tan(\alpha_2 x/L) = 1/16{,}55$, soit $x \approx 0{,}036\,L \approx 0{,}36$ m (nœud) : les sections situées de part et d'autre du nœud oscillent **en opposition de phase**, la déformation de la poutre est notable (mode à $f_2 \approx 140$ Hz, proche de la fréquence d'excitation haute fréquence).

**II.6 — Propriétés d'orthogonalité**

### Q34
#### Solution
$\langle f,g\rangle = \frac{EA_p}{c^{2}}\int_0^L f(x)g(x)\,dx + M f(0)g(0)$ est clairement bilinéaire et symétrique. Positivité :

$$\langle f,f\rangle = \frac{EA_p}{c^{2}}\int_0^L f^{2}(x)\,dx + M f(0)^{2} \ge 0$$

Si $\langle f,f\rangle = 0$, alors $\int_0^L f^{2} = 0$ et $f$ continue sur $[0,L]$, donc $f \equiv 0$ : le produit scalaire est **défini positif**. C'est donc un produit scalaire sur $C([0,L],\mathbb{R})$.

### Q35
#### Solution
$u = \varphi_n p_n$ solution de (S′) vérifie (2) : $\dfrac{\partial^{2}u}{\partial t^{2}} = c^{2}\dfrac{\partial^{2}u}{\partial x^{2}}$. En multipliant par $\varphi_r$ et en intégrant sur $[0,L]$, avec $p_n'' = -\omega_n^{2}p_n$ :

$$\omega_n^{2}\int_0^L \varphi_n(x)\varphi_r(x)\,dx + c^{2}\int_0^L \varphi_n''(x)\varphi_r(x)\,dx = 0$$

$$\boxed{\omega_n^{2}\int_0^L \varphi_n\varphi_r\,dx + c^{2}\int_0^L \varphi_n''\varphi_r\,dx = 0}$$

### Q36
#### Solution
En échangeant $n$ et $r$ dans Q35 et en soustrayant, avec le résultat admis $\int_0^L(\varphi_n''\varphi_r - \varphi_n\varphi_r'')\,dx = \frac{M(\omega_n^{2}-\omega_r^{2})}{EA_p}\varphi_n(0)\varphi_r(0)$ :

$$(\omega_n^{2}-\omega_r^{2})\int_0^L \varphi_n\varphi_r\,dx = -c^{2}\,\frac{M(\omega_n^{2}-\omega_r^{2})}{EA_p}\varphi_n(0)\varphi_r(0)$$

Pour $n \neq r$, on divise par $\omega_n^{2}-\omega_r^{2}$ :

$$\boxed{\frac{EA_p}{c^{2}}\int_0^L \varphi_n(x)\varphi_r(x)\,dx + M\varphi_n(0)\varphi_r(0) = 0 \qquad (n\neq r)}$$

C'est la relation (6).

**II.7 — Solution de (S)**

### Q37
#### Solution
On part de (2) sous la forme $\frac{EA_p}{c^{2}}\frac{\partial^{2}u}{\partial t^{2}} = \frac{\partial}{\partial x}\Bigl(EA_p\frac{\partial u}{\partial x}\Bigr)$. On multiplie par $\varphi_r$, on intègre sur $[0,L]$ et on intègre par parties le terme de droite. En utilisant les conditions aux limites (3) et (4) pour les termes de bord ($EA_p u_x(L,t) = -k_b u(L,t)$ et $EA_p u_x(0,t) = M u_{tt}(0,t) + k_a u(0,t) - F_e\cos\Omega t$) :

$$\frac{EA_p}{c^{2}}\int_0^L\left[\varphi_r\frac{\partial^{2}u}{\partial t^{2}} + c^{2}\varphi_r'\frac{\partial u}{\partial x}\right]dx + \varphi_r(L)\,k_b\,u(L,t) + \varphi_r(0)\left[M\frac{\partial^{2}u}{\partial t^{2}}(0,t) + k_a u(0,t) - F_e\cos(\Omega t)\right] = 0$$

### Q38
#### Solution
Avec $u = \sum_{n\ge1}\varphi_n q_n$, les relations d'orthogonalité (6) et (7) éliminent tous les termes croisés $m\neq n$ dans la relation de Q37. Il reste, pour tout $n$ :

$$\boxed{M_n\ddot{q}_n(t) + K_n q_n(t) = F_n\cos(\Omega t)}$$

avec :

$$\boxed{M_n = \frac{EA_p}{c^{2}}\int_0^L \varphi_n^{2}\,dx + M\varphi_n(0)^{2}}$$

$$\boxed{K_n = EA_p\int_0^L \varphi_n'^{2}\,dx + k_a\varphi_n(0)^{2} + k_b\varphi_n(L)^{2}}$$

$$\boxed{F_n = F_e\,\varphi_n(0) = F_e}$$

On vérifie (par les mêmes manipulations que Q36 avec $r=n$) que $K_n = \omega_n^{2}M_n$.

**II.8 — Réponse en régime permanent**

### Q39
#### Solution
Pour $x_0\in[0,L]$ et $n\ge 5$, on admet la borne $|f_n(x_0)| \le \dfrac{6L^{2}}{Mc^{2}\alpha_n^{3}}$ (avec $\Omega<\omega_3<\omega_n$). Or $\alpha_n \ge \dfrac{(2n-3)\pi}{2}$, donc :

$$\sum_{n\ge5}\frac{1}{\alpha_n^{3}} \le \left(\frac{2}{\pi}\right)^{3}\sum_{n\ge5}\frac{1}{(2n-3)^{3}} < +\infty$$

(série de Riemann convergente). La série $\sum f_n$ est donc **normalement convergente** sur $[0,L]$, a fortiori simplement convergente.

### Q40
#### Solution
En statique ($\Omega = 0$), (2) donne $u''(x) = 0$, donc $u(x) = ax+b$. Les conditions aux limites donnent $-EA_p a + k_a b = F_e$ et $EA_p a + k_b(aL+b) = 0$. Avec $k_a = EA_p/(10L)$, $k_b = EA_p/(20L)$ et $EA_p = \rho A_p c^{2} = \dfrac{Mc^{2}}{10L}$ (car $M = 10\rho A_p L$) :

$$\boxed{a = -\frac{100\,F_e L}{31\,M c^{2}}}$$

$$\boxed{b = \frac{2100\,F_e L^{2}}{31\,M c^{2}}}$$

Soit $u(x) = a(x-21L) = \dfrac{100\,F_e L}{31\,Mc^{2}}\,(21L-x)$.

### Q41
#### Solution
En régime statique, l'équation modale de Q38 donne $q_n = F_n/K_n = F_e/K_n$, donc :

$$u(x) = \sum_{n=1}^{+\infty}\frac{F_e\,\varphi_n(x)}{K_n}$$

Le résidu statique (somme des modes $n\ge3$) s'identifie à :

$$\boxed{r(x) = u(x) - \frac{F_e\,\varphi_1(x)}{K_1} - \frac{F_e\,\varphi_2(x)}{K_2}}$$

avec $K_1 = \omega_1^{2}M_1 \approx 3600\times 3290$ et $K_2 = \omega_2^{2}M_2 \approx 739600\times 43500$. D'où l'approximation de la réponse forcée :

$$\boxed{u(x,t) \approx \bigl(f_1(x)+f_2(x)+r(x)\bigr)F_e\cos(\Omega t)}$$

avec $f_n(x) = \dfrac{\varphi_n(x)}{M_n(\omega_n^{2}-\Omega^{2})}$.

### Q42
#### Solution
Le tableau donne, en mm : à **30 Hz**, $U \approx 9{,}50$–$9{,}74$ quasi uniforme sur tout le profilé ; à **50 Hz**, $U \approx 3{,}16$–$3{,}64$ encore uniforme ; à **150 Hz** (proche du mode 2, $f_2\approx 140$ Hz), $U(0) = -0{,}5$ mm à la tête et $U$ croît vers le pied ($1{,}48$ mm à 5 m, $2{,}31$ mm à 10 m). Aux basses fréquences, le profilé se déplace **en bloc** : pour un profilé enfoncé à mi-hauteur, toute la partie enterrée ($[5\text{ m},10\text{ m}]$) transmet au sol de forts déplacements ($\approx 9{,}7$ mm à 30 Hz). À 150 Hz, la tête est quasiment immobile (nœud proche de $x=0$) et la déformation est localisée dans le profilé ; les déplacements transmis au sol sont plus faibles ($\le 2{,}31$ mm), mais l'**accélération** — qui gouverne la fluidification du sol et croît comme $\Omega^{2}$ à amplitude de déplacement égale — est $(150/30)^{2} = 25$ fois plus grande. **Bilan** : à efficacité de fonçage égale (voire supérieure), le vibrofonçage résonant haute fréquence transmet moins de vibrations en surface et au bloc isolateur (tête immobile, filtrage par les coussins) : les nuisances pour les riverains et le risque pour les structures voisines sont fortement réduits.

## Bilan

- **Partie I** : effort centrifuge d'une masselotte $ma\dot\theta^{2}\vec{x_2}$ (Q1–Q2) ; engrenage $\theta_3=-\theta_2$ et résultante verticale $2ma\Omega^{2}\cos\theta_2\,\vec{x_0}$ (Q3–Q6) ; moment variable $F_{mc/1} = 2ma\Omega^{2}(\cos\theta_2+\cos(\theta_2-\alpha\pi))$, nul pour $\alpha=1$ (Q7–Q8) ; $m_e = 4ma \approx 16$ kg·m, $F_{max} = m_e\Omega_{max}^{2} \approx 1$ MN (Q9–Q11) ; modèle rigide $M_t\ddot u + K_t u = F_e(t)$ avec $M_t = M+\rho A_pL$, $K_t = k_a+k_b$, $\omega_0\approx 61$ rad/s (Q12–Q15) ; réponse harmonique $s(\Omega) = \frac{m_e}{M_t}\frac{\Omega^{2}}{\omega_0^{2}-\Omega^{2}}$, résonance en $\omega_0$, opposition de phase au-delà, asymptote $-m_e/M_t$ (Q16–Q18) ; $A_{max} = 2m_e/M \approx 10$ mm (Q19).
- **Partie II** : équation d'ondes $\partial_{tt}u - c^{2}\partial_{xx}u = 0$ avec $c = \sqrt{E/\rho}\approx 5{,}2$ km/s (Q21–Q22) ; séparation des variables, système (H), équation aux pulsations $h(\alpha)=0$ (Q23–Q26) ; localisation et unicité des racines (Q27–Q30), dichotomie/Newton (Q31) ; déformées propres $\varphi_n$ (Q32–Q33) ; produit scalaire modal et orthogonalité (Q34–Q36) ; équations modales $M_n\ddot q_n + K_n q_n = F_n\cos\Omega t$ avec $K_n = \omega_n^{2}M_n$ (Q37–Q38) ; convergence de la série modale (Q39) ; résidu statique $u(x) = \frac{100F_eL}{31Mc^{2}}(21L-x)$ et approximation à deux modes (Q40–Q41) ; à 150 Hz la tête est immobile et l'accélération $\propto\Omega^{2}$ assure le fonçage avec moins de nuisances (Q42).
- **Méthodes à retenir** : TRD sur un solide en rotation (passage en polaire), roulement sans glissement pour les engrenages, TRD sur un ensemble masse-ressorts puis linéarisation autour de l'équilibre statique, régime sinusoïdal forcé et résonance, séparation des variables pour l'équation d'ondes, déterminant nul pour les pulsations propres, dichotomie pour les racines, orthogonalité des modes via l'équation d'ondes et les CL, IPP pour projeter sur la base modale.
- **Limites** : les figures du sujet (schémas, graphes de Q7 et Q17, courbes de la figure 11) n'ont pas été OCRisées ; les tracés demandés sont décrits en texte et aucune valeur non déductible de l'énoncé n'est inventée.
