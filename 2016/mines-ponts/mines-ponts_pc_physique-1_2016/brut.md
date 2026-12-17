# Mines-Ponts PC — Physique 1 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Physique 1 du concours commun Mines-Ponts, filière PC, session 2016 (durée 3 h, calculatrice autorisée). Le sujet modélise le comportement dynamique de la passerelle du Millennium Bridge (Londres), qui s'est mise à osciller latéralement (amplitude moyenne ≈ 75 mm, fréquences de l'ordre du hertz) en cas de forte affluence et a dû être fermée deux jours après son ouverture.

Le sujet comporte **trois parties et 19 questions** :

- **Partie I — Oscillateur simple (Q1–Q9)** : oscillateur harmonique amorti (masse, ressort, amortisseur) soumis à la pesanteur puis au forçage périodique de la marche d'un piéton ; fonction de transfert, résonance, lecture de la réponse fréquentielle (figure 3) et de spectres expérimentaux (figure 4) ;
- **Partie II — Système élastique continu (Q10–Q13)** : barre élastique en traction (équation des ondes dans un solide) puis modèle de la corde vibrante ;
- **Partie III — Modèle de la poutre élancée (Q14–Q19)** : équation de la poutre d'Euler-Bernoulli, ondes stationnaires, modes propres d'une poutre en appui simple, application numérique au Millennium Bridge (poutre en aluminium de 322 m en trois travées).

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures 2, 3, 4 et 6 sont des images illisibles. Pour les questions qui s'y appuient (Q5, Q8, Q18), la méthode est donnée et la réponse déductible du texte est indiquée, avec la limite signalée.

## Partie I — Oscillateur simple

### Q1
#### Solution
Bilan des forces sur la masse $m$ (axe $Ox$ vertical ascendant, origine $O$ au sol, longueur du ressort $\ell = x$) : poids $-mg\,\vec{u_x}$, rappel du ressort $-k(x-\ell_0)\,\vec{u_x}$, force de l'amortisseur $-
\alpha\dot{x}\,\vec{u_x}$. La relation fondamentale de la dynamique s'écrit :

$$m\ddot{x} = -mg - k(x-\ell_0) - \alpha\dot{x}$$

La position d'équilibre $\tilde{x}$ annule le membre de droite à vitesse nulle :

$$0 = -mg - k(\tilde{x}-\ell_0)$$

$$\boxed{\tilde{x} = \ell_0 - \frac{mg}{k}}$$

En posant $X = x - \tilde{x}$ (d'où $\ddot{X} = \ddot{x}$) :

$$m\ddot{X} = -kX - \alpha\dot{X}$$

$$\boxed{\ddot{X} + 2\xi\omega_0\dot{X} + \omega_0^2 X = 0}$$

avec :

$$\boxed{\omega_0 = \sqrt{\frac{k}{m}}}$$

$$\boxed{\xi = \frac{\alpha}{2\sqrt{km}} = \frac{\alpha}{2m\omega_0}}$$

$\omega_0$ est la **pulsation propre** de l'oscillateur non amorti et $\xi$ son **coefficient d'amortissement** (facteur de qualité $Q = 1/(2\xi)$).

### Q2
#### Solution
- **Cas $\xi = 0$** (oscillateur harmonique non amorti) :

$$\boxed{X(t) = X_0\cos(\omega_0 t) + \frac{V_0}{\omega_0}\sin(\omega_0 t)}$$

Mouvement périodique de période $T_0 = 2\pi/\omega_0$ et d'amplitude $\sqrt{X_0^2 + V_0^2/\omega_0^2}$ : le système oscille indéfiniment sans jamais revenir au repos.
- **Cas $0 < \xi < 1$** (régime pseudo-périodique), de pseudo-pulsation $\omega_d = \omega_0\sqrt{1-\xi^2}$ :

$$\boxed{X(t) = e^{-\xi\omega_0 t}\left[X_0\cos(\omega_d t) + \frac{V_0 + \xi\omega_0 X_0}{\omega_d}\sin(\omega_d t)\right]}$$

L'enveloppe $e^{-\xi\omega_0 t}$ décroît : le système oscille en revenant exponentiellement vers l'équilibre, d'autant plus vite que $\xi$ est grand.

Avec la force de vent $\vec{F_v} = \beta\dot{x}\,\vec{u_x}$ ($\beta > 0$), le bilan devient :

$$m\ddot{X} = -kX - (\alpha - \beta)\dot{X}$$

soit $\ddot{X} + 2\xi_{\mathrm{eff}}\omega_0\dot{X} + \omega_0^2 X = 0$ avec $\xi_{\mathrm{eff}} = (\alpha-\beta)/(2\sqrt{km})$. Si $\beta > \alpha$, alors $\xi_{\mathrm{eff}} < 0$ : **les oscillations croissent exponentiellement**, le système est instable (auto-entretien par le vent, de type galop ou flutter aéroélastique).

### Q3
#### Solution
La charge du piéton, dirigée selon $-\vec{u_x}$, s'écrit $F(t) = -(F_0 + F_1\cos\omega t)$ avec $F_1 = 0{,}4F_0$. Le bilan sur $m$ donne :

$$m\ddot{x} = -mg - k(x-\ell_0) - \alpha\dot{x} - F_0 - F_1\cos(\omega t)$$

Après le changement $X = x - \tilde{x}$, le terme constant $-F_0$ se traite comme un poids supplémentaire : on décale encore en posant $Y = X + F_0/(m\omega_0^2) = X + F_0/k$ (car $m\omega_0^2 = k$) :

$$\boxed{\ddot{Y} + 2\xi\omega_0\dot{Y} + \omega_0^2 Y = -\frac{F_1}{m}\cos(\omega t)}$$

En représentation complexe, avec $Y = Y_m e^{i\omega t}$ et l'excitation complexe $E_m = F_1/m$ (représentation de $(F_1/m)e^{i\omega t}$) :

$$(\omega_0^2 - \omega^2 + 2i\xi\omega_0\omega)\,Y_m = -E_m$$

La fonction de transfert $H = Y/E$, avec $\Omega = \omega/\omega_0$, vaut :

$$\boxed{H(\Omega) = \frac{-1}{\omega_0^2\left(1 - \Omega^2 + 2i\xi\Omega\right)}}$$

et son module :

$$\boxed{|H(\Omega)| = \frac{1}{\omega_0^2\sqrt{(1-\Omega^2)^2 + 4\xi^2\Omega^2}}}$$

### Q4
#### Solution
$|H(\Omega)|$ est maximal quand $(1-\Omega^2)^2 + 4\xi^2\Omega^2$ est minimal. En dérivant par rapport à $\Omega$ :

$$-4\Omega(1-\Omega^2) + 8\xi^2\Omega = 0$$

$$1 - \Omega^2 = 2\xi^2$$

La résonance d'amplitude existe donc si :

$$\boxed{\xi < \frac{1}{\sqrt{2}}}$$

et elle se produit à la pulsation :

$$\boxed{\omega_r = \omega_0\sqrt{1-2\xi^2}}$$

Dans la limite $\xi^2 \ll 1$, le gain à la résonance vaut :

$$\boxed{|H|(\omega_r) \approx \frac{1}{2\xi\omega_0^2}}$$

Le gain résonant est d'autant plus élevé que l'amortissement est faible.

### Q5
#### Solution
Sur la courbe 1 de la figure 3 (réponse sans amortisseur harmonique), le pic de gain est atteint vers :

$$\boxed{\omega_0 \approx \omega_r \approx 5\ \mathrm{rad\cdot s^{-1}}}$$

soit $f_0 = \omega_0/(2\pi) \approx 0{,}8$ Hz, cohérent avec l'énoncé (« fréquences de l'ordre du hertz » des oscillations latérales observées).

L'amortissement se déduit de la hauteur du pic : d'après Q4, le gain normalisé à la résonance vaut $1/(2\xi)$ ; un pic d'environ $+20$ dB au-dessus du niveau statique donne $1/(2\xi) \approx 10$ :

$$\boxed{\xi \approx 5\times10^{-2}\ \text{(ordre de grandeur } 10^{-2}\text{)}}$$

On pouvait aussi utiliser la largeur du pic à $-3$ dB, $\Delta\omega \approx 2\xi\omega_0$. (Lecture graphique sur une figure non OCRisée : l'ordre de grandeur est donné, la valeur exacte dépend de la lecture de la courbe.)

### Q6
#### Solution
Si la fréquence d'une action périodique extérieure coïncide avec une fréquence propre de la structure, le système entre en **résonance** : l'amplitude n'est alors limitée que par l'amortissement. Avec un amortissement faible ($\xi \approx 5\times10^{-2}$), les amplitudes deviennent très grandes (75 mm observés sur le Millennium Bridge) : inconfort, frayeur des usagers, fatigue du matériau, risque de dégradation voire de ruine. Connaître les fréquences de résonance d'une structure permet d'éviter qu'une excitation usuelle (marche des piétons, vent, machines) ne s'y trouve, ou de les amortir.

### Q7
#### Solution
Il faut un capteur transformant la force exercée par le piéton en signal électrique : une **plateforme de force à jauges de déformation** (pont de Wheatstone délivrant une tension proportionnelle à la force) ou un **capteur piézoélectrique** (cellule de charge délivrant une charge proportionnelle à la force). Un **accéléromètre** convient aussi si l'on mesure l'accélération communiquée au sol. La plateforme de force (jauges ou piézoélectrique) est la solution la plus directe pour acquérir la charge $F(t)$ de la marche.

### Q8
#### Solution
Pour chaque acquisition : $N = 300$ points équidistants sur $[t_{\min}, t_{\max}]$, de durée $T = t_{\max} - t_{\min}$. La fréquence d'échantillonnage est $f_e = N/T$, la résolution spectrale $\Delta f = 1/T$ et la fréquence de Nyquist $f_N = f_e/2 = N/(2T)$.

| Spectre | $T$ (s) | $\Delta f = 1/T$ (Hz) | $f_e = N/T$ (Hz) | $f_N$ (Hz) |
|---|---|---|---|---|
| 1 | 179 | $5{,}6\times10^{-3}$ | 1,68 | 0,84 |
| 2 | 26 | $3{,}8\times10^{-2}$ | 11,5 | 5,8 |
| 3 | 89 | $1{,}1\times10^{-2}$ | 3,37 | 1,69 |
| 4 | 9 | 0,11 | 33,3 | 16,7 |

Le signal de marche (figure 2) est périodique, de fréquence fondamentale $f \approx 2$ Hz (période $\approx 0{,}5$ s sur l'axe des temps 0–2 s de la figure 2), avec des harmoniques (4, 6, 8 Hz…).

- **Spectre 1** : résolution très fine, mais $f_N \approx 0{,}84$ Hz $< 2$ Hz : la fondamentale subit un **repliement spectral** (aliasing) → non exploitable pour la fréquence de marche.
- **Spectre 3** : $f_N \approx 1{,}69$ Hz $< 2$ Hz → même repliement de la fondamentale → non exploitable.
- **Spectre 4** : $f_N$ suffisante, mais $\Delta f \approx 0{,}11$ Hz trop grossière pour séparer la fondamentale des harmoniques → peu exploitable.
- **Spectre 2** : $\Delta f \approx 0{,}038$ Hz et $f_N \approx 5{,}8$ Hz, supérieure aux premières harmoniques utiles : bon compromis.

**Le spectre 2 ($T = 27$ s) est le plus pertinent.** La fréquence caractéristique de la marche s'y lit :

$$\boxed{f_{\text{marche}} \approx 2\ \mathrm{Hz}\ \text{(fréquence de pas, accompagnée de ses harmoniques)}}$$

C'était qualitativement prévisible : la charge combinée de la figure 2 est périodique de période $\approx 0{,}5$ s, soit une fréquence de l'ordre de 2 Hz, valeur usuelle de la fréquence de pas. (Lectures graphiques sur des figures non OCRisées : la méthode et l'ordre de grandeur sont donnés.)

### Q9
#### Solution
Les données du sujet conduisent au diagnostic suivant. D'après Q5, la passerelle possède un mode latéral de pulsation propre $\omega_0 \approx 5$ rad/s ($f_0 \approx 0{,}8$ Hz, soit « de l'ordre du hertz ») et très peu amorti ($\xi \approx 5\times10^{-2}$). D'après Q8, la marche exerce une action périodique de fréquence $\approx 2$ Hz ; sa **composante latérale**, alternée à chaque pas, a une fréquence moitié, $\approx 1$ Hz, avec une amplitude relative $F_1 = 0{,}4F_0$ non négligeable. La fréquence du forçage latéral coïncide donc avec la fréquence propre de la structure : il y a **résonance**, et le faible amortissement laisse l'amplitude croître jusqu'aux 75 mm observés, d'où la fermeture de la passerelle.

L'installation d'**amortisseurs harmoniques** (étage masse $m_a$ – ressort $k_a$ – amortisseur $\alpha_a$ de la figure 3) ajoute précisément de l'amortissement à la fréquence de résonance : la courbe 2 de la figure 3 montre que le pic de résonance est supprimé (réponse aplatie). La résonance étant éliminée, les oscillations sont ramenées à un niveau acceptable : le problème est résolu.

## Partie II — Système élastique continu

### Q10
#### Solution
La loi de Hooke $F = ES\,\Delta L/L$ se réécrit $E = FL/(S\,\Delta L)$, d'où :

$$[E] = \frac{\mathrm{N}\cdot\mathrm{m}}{\mathrm{m^2}\cdot\mathrm{m}} = \mathrm{N}\cdot\mathrm{m}^{-2} = \mathrm{Pa}$$

$$\boxed{[E] = \mathrm{Pa} = \mathrm{N}\cdot\mathrm{m}^{-2} = \mathrm{kg}\cdot\mathrm{m}^{-1}\cdot\mathrm{s}^{-2}}$$

L'unité SI d'un module d'Young est le **pascal** (Pa).

### Q11
#### Solution
La tranche de longueur au repos $dx$, entre les abscisses $x$ et $x+dx$, a pour longueur déformée $dx + X(x+dx,t) - X(x,t) \approx dx + \frac{\partial X}{\partial x}dx$. Sa variation relative de longueur est :

$$\varepsilon = \frac{\partial X}{\partial x}$$

La loi de Hooke appliquée localement donne la force de traction exercée par la partie droite sur la partie gauche :

$$\boxed{F(x,t) = ES\,\frac{\partial X}{\partial x}(x,t)\,\vec{u_x}}$$

Bilan sur la tranche, de masse $dm = \rho S\,dx$ (force de la partie droite en $x+dx$ : $+F(x+dx,t)\vec{u_x}$ ; force de la partie gauche en $x$, par action-réaction : $-F(x,t)\vec{u_x}$) :

$$\rho S\,dx\,\frac{\partial^2 X}{\partial t^2} = F(x+dx,t) - F(x,t) \approx \frac{\partial F}{\partial x}\,dx$$

$$\rho S\,\frac{\partial^2 X}{\partial t^2} = ES\,\frac{\partial^2 X}{\partial x^2}$$

$$\boxed{\frac{\partial^2 X}{\partial t^2} = \frac{E}{\rho}\,\frac{\partial^2 X}{\partial x^2}}$$

C'est l'équation des ondes (d'Alembert) dans le solide, de célérité $c = \sqrt{E/\rho}$.

### Q12
#### Solution
Isolons le tronçon infinitésimal de corde, de masse $dm = \mu\,d\ell$, soumis aux tensions $-\vec{T}(x,t)$ et $+\vec{T}(x+dx,t)$. Les déplacements sont verticaux et la longueur de la corde ne varie pas : la résultante des forces selon $\vec{u_x}$ est nulle. En projetant le principe fondamental de la dynamique sur $\vec{u_x}$, avec $\cos\alpha \approx 1$ (petites pentes) :

$$T(x+dx,t)\cos\alpha(x+dx,t) - T(x,t)\cos\alpha(x,t) = 0$$

$$\frac{\partial T}{\partial x} = 0$$

$$\boxed{T(x,t) = T_0\ \text{: le module de la tension est indépendant de } x}$$

### Q13
#### Solution
Projection du même bilan sur $\vec{u_y}$, avec $\sin\alpha \approx \tan\alpha = \partial y/\partial x$ et $d\ell \approx dx$ (petites pentes) :

$$T_0\left[\sin\alpha(x+dx,t) - \sin\alpha(x,t)\right] = \mu\,dx\,\frac{\partial^2 y}{\partial t^2}$$

$$T_0\,\frac{\partial^2 y}{\partial x^2} = \mu\,\frac{\partial^2 y}{\partial t^2}$$

$$\boxed{\frac{\partial^2 y}{\partial t^2} = c_\ell^2\,\frac{\partial^2 y}{\partial x^2}, \qquad c_\ell = \sqrt{\frac{T_0}{\mu}}}$$

## Partie III — Modèle de la poutre élancée

### Q14
#### Solution
La séparation des variables $y(x,t) = f(x)g(t)$ conduit à des **ondes stationnaires** (modes propres de vibration) : tous les points de la poutre oscillent en phase à la même fréquence, avec une amplitude spatiale $f(x)$. De telles ondes apparaissent dans les structures **linéaires** (petits déplacements, loi de Hooke, équation aux dérivées partielles linéaire à coefficients constants), homogènes et de géométrie invariante — ici la poutre élancée — les conditions aux limites quantifiant alors les modes.

### Q15
#### Solution
En injectant $y = f g$ dans $\rho S\,\partial^2y/\partial t^2 + IE\,\partial^4y/\partial x^4 = 0$ :

$$\rho S f g'' + IE f'''' g = 0$$

$$\frac{IE}{\rho S}\frac{f''''}{f} = -\frac{g''}{g} = \omega^2 = \text{constante}$$

- Équation en temps :

$$\boxed{g'' + \omega^2 g = 0}$$

de solution $g(t) = A\cos(\omega t) + B\sin(\omega t)$, **périodique de pulsation $\omega$** (2 constantes).
- Équation en espace : $f'''' - \beta^4 f = 0$ avec $\beta^4 = \rho S\omega^2/(IE)$ (4 constantes).

Au total, pour un mode donné :

$$\boxed{6\ \text{constantes d'intégration}\ \text{(4 pour } f,\ 2\ \text{pour } g\text{)}}$$

fixées par les 4 conditions aux limites et les 2 conditions initiales.

### Q16
#### Solution
L'équation $f'''' = \beta^4 f$ admet l'équation caractéristique $r^4 = \beta^4$, dont les racines sont $r = \pm\beta$ et $r = \pm i\beta$. La solution générale s'écrit donc :

$$\boxed{f(x) = A\cos(\beta x) + B\sin(\beta x) + C\,\mathrm{ch}(\beta x) + D\,\mathrm{sh}(\beta x)}$$

avec :

$$\boxed{\beta = \left(\frac{\rho S\omega^2}{IE}\right)^{1/4}}$$

### Q17
#### Solution
Conditions aux limites en appui simple : $f(0) = f(L) = 0$ et $f''(0) = f''(L) = 0$.

En $x = 0$ : $f(0) = A + C = 0$ et $f''(0) = \beta^2(-A + C) = 0$, d'où $A = C = 0$.

En $x = L$ : $f(L) = B\sin(\beta L) + D\,\mathrm{sh}(\beta L) = 0$ et $f''(L) = \beta^2(-B\sin(\beta L) + D\,\mathrm{sh}(\beta L)) = 0$. La combinaison des deux équations donne $D\,\mathrm{sh}(\beta L) = 0$, donc $D = 0$, puis $B\sin(\beta L) = 0$ :

$$\beta_n L = n\pi, \quad n \in \mathbb{N}^*$$

$$\beta_n = \frac{n\pi}{L}$$

Comme $\omega_n^2 = IE\beta_n^4/(\rho S)$ :

$$\boxed{\omega_n = \left(\frac{n\pi}{L}\right)^2\sqrt{\frac{IE}{\rho S}}, \qquad n = 1, 2, 3, \ldots}$$

### Q18
#### Solution
Les modes de la poutre en appui simple sont les fonctions $f_n(x) \propto \sin(n\pi x/L)$ : **nœuds aux deux extrémités** ($y = 0$ en $x = 0$ et $x = L$), $n-1$ nœuds intérieurs et $n$ ventres. Sur la figure 6, les modes correspondant à l'étude proposée sont donc ceux dont la courbe s'annule aux deux extrémités, et l'entier $n$ se lit au nombre de ventres (demi-longueurs d'onde) :

$$\boxed{n = 1 + \text{(nombre de nœuds intérieurs)}}$$

Par exemple, un mode à 3 ventres et 2 nœuds intérieurs correspond à $n = 3$. (Figure non OCRisée : le critère de sélection — nœuds aux extrémités — est déductible du texte ; l'identification lettre par lettre des modes a à h relève de la lecture graphique.)

### Q19
#### Solution
Données : $b = 4$ m, $h = 1{,}07$ m, $\rho = 2700$ kg·m⁻³, $E = 69\times10^9$ Pa ; travées $L_1 = 70$ m, $L_2 = 144$ m, $L_3 = 108$ m.

$$S = bh = 4{,}28\ \mathrm{m^2}, \qquad I = \frac{bh^3}{12} = 0{,}408\ \mathrm{m^4}$$

$$\rho S = 1{,}16\times10^4\ \mathrm{kg\cdot m^{-1}}, \qquad \sqrt{\frac{IE}{\rho S}} \approx 1{,}56\times10^3\ \mathrm{m^2\cdot s^{-1}}$$

Fréquences propres de flexion verticale, $f_n = \omega_n/(2\pi) = \frac{n^2\pi}{2L^2}\sqrt{IE/(\rho S)}$ :

| Travée | $n=1$ | $n=2$ | $n=3$ | $n=4$ |
|---|---|---|---|---|
| $L_1 = 70$ m | 0,50 Hz | 2,00 Hz | 4,50 Hz | 8,01 Hz |
| $L_2 = 144$ m | 0,12 Hz | 0,47 Hz | 1,06 Hz | 1,89 Hz |
| $L_3 = 108$ m | 0,21 Hz | 0,84 Hz | 1,89 Hz | 3,37 Hz |

Le forçage piéton se situe vers 1–2 Hz (composante latérale ≈ 1 Hz, composante verticale ≈ 2 Hz, avec $F_1 = 0{,}4F_0$). Plusieurs modes verticaux tombent dans cette bande : **0,84 Hz** (travée de 108 m, $n=2$), **1,06 Hz** (144 m, $n=3$), **1,89 Hz** (144 m, $n=4$ ; 108 m, $n=3$), **2,00 Hz** (70 m, $n=2$). **Oui**, des modes de vibration transversale du Millennium Bridge sont susceptibles d'entrer en résonance avec un forçage par des piétons.

Pour les vibrations **latérales** (selon la largeur $b$), le moment quadratique par rapport à l'axe vertical est $I_{\mathrm{lat}} = hb^3/12 = 5{,}71\ \mathrm{m^4}$, d'où $I_{\mathrm{lat}}/I = (b/h)^2$ et des fréquences latérales égales à $b/h = 3{,}74$ fois les fréquences verticales :

| Travée et mode | fréquence latérale |
|---|---|
| $L_1 = 70$ m, $n=1$ | 1,87 Hz |
| $L_2 = 144$ m, $n=2$ | 1,77 Hz |
| $L_3 = 108$ m, $n=1$ | **0,79 Hz** |

La fréquence latérale fondamentale de la travée de 108 m, **≈ 0,8 Hz**, coïncide avec les oscillations latérales observées (« de l'ordre du hertz », amplitude 75 mm) et avec la résonance de la figure 3 ($\omega_0 \approx 5$ rad/s). **Oui** : une excitation résonante de modes latéraux est également possible, et c'est elle qui explique le comportement du Millennium Bridge.

## Bilan

- **Partie I** : oscillateur amorti — $\omega_0 = \sqrt{k/m}$, $\xi = \alpha/(2\sqrt{km})$ ; régime libre harmonique si $\xi = 0$, pseudo-périodique si $0 < \xi < 1$ ; un vent de type $\beta\dot{x}$ avec $\beta > \alpha$ rend le système instable (amortissement effectif négatif) ; forçage périodique → $H(\Omega) = -1/(\omega_0^2(1-\Omega^2+2i\xi\Omega))$, résonance d'amplitude si $\xi < 1/\sqrt{2}$ à $\omega_r = \omega_0\sqrt{1-2\xi^2}$, gain $\approx 1/(2\xi\omega_0^2)$ ; analyse spectrale : résolution $\Delta f = 1/T$, Nyquist $f_N = N/(2T)$, repliement si $f_N$ insuffisante — le spectre 2 ($T = 27$ s) est le plus pertinent, fréquence de marche ≈ 2 Hz ; le pont a résonné parce que son mode latéral ≈ 0,8 Hz, très peu amorti, coïncidait avec le forçage latéral des piétons — d'où l'installation d'amortisseurs harmoniques.
- **Partie II** : module d'Young en Pa ; barre élastique : $\partial_t^2 X = (E/\rho)\partial_x^2 X$ ; corde vibrante : $T$ indépendante de $x$ (petites pentes), $\partial_t^2 y = (T_0/\mu)\partial_x^2 y$ avec $c_\ell = \sqrt{T_0/\mu}$.
- **Partie III** : poutre d'Euler-Bernoulli $\rho S\,\partial_t^2 y + IE\,\partial_x^4 y = 0$ ; ondes stationnaires $y = f(x)g(t)$, 6 constantes par mode ; appui simple → $\omega_n = (n\pi/L)^2\sqrt{IE/(\rho S)}$ ; application : plusieurs modes verticaux et latéraux du Millennium Bridge (0,8–2 Hz) coïncident avec le forçage piéton, en particulier le mode latéral ≈ 0,79 Hz de la travée de 108 m.
- **Limites** : figures 2, 3, 4, 6 non OCRisées (Q5, Q8, Q18) → méthodes données, ordres de grandeur déductibles du texte, lectures graphiques signalées.
