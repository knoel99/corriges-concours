# Mines-Ponts PSI — Physique 2 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Physique II du concours Mines-Ponts, filière PSI, session 2021 : 4 heures, calculatrice et tout dispositif électronique interdits, énoncé de 8 pages. Le sujet, « Vélocimétrie laser Doppler », comporte **32 questions** en trois parties largement indépendantes :

- **Partie I — Principe de la vélocimétrie laser (Q1 à Q13)** : effet Doppler à un faisceau, élargisseur et diviseur de faisceau, battement entre les deux ondes diffusées, limite de réponse du photorécepteur, composante et signe de la vitesse mesurés, cellule de Bragg ;
- **Partie II — Application à la mesure d'un profil de Poiseuille (Q14 à Q16)** : nombre de Reynolds, écoulement laminaire dans une conduite cylindrique, profil parabolique et débit, comparaison de deux solutions expérimentales ;
- **Partie III — Application à l'étude d'ondes acoustiques (Q17 à Q32)** : approximation acoustique et célérité du son, impédance acoustique et niveau en décibels, guide d'onde plan et modes propres, guide circulaire et salves, production des salves par ALI, particules d'ensemencement.

Les applications numériques sont données avec un seul chiffre significatif. Notions mobilisées : effet Doppler et interférences de deux ondes, optique géométrique (télescope afocal, réfraction), mécanique des fluides visqueux, acoustique linéaire et ondes guidées, électronique (ALI, saturation, vitesse de balayage), dynamique d'une particule traceuse.

**Limite de la source** : les figures 1 à 7 et les courbes de la figure 5 sont des images non lisibles dans l'extraction textuelle du sujet. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée, sans inventer aucune lecture ; les limites sont détaillées dans la revue.

## Partie I — Principe de la vélocimétrie laser

### Q1
#### Solution
Pendant la durée $\tau = 1/f_p$, l'onde parcourt $c_0\tau$ et la particule parcourt, en projection sur $\vec{u}_{be}$, $(\vec{u}_{be}\cdot\vec{V})\tau$. La géométrie de la figure 2 (le front $\Sigma_2$ rattrape la particule) donne :

$$c_0\tau = \lambda_e + (\vec{u}_{be}\cdot\vec{V})\,\tau$$

En divisant par $\tau$ et avec $\lambda_e = c_0/f_e$ :

$$\boxed{f_p = f_e\left(1 - \frac{\vec{u}_{be}\cdot\vec{V}}{c_0}\right)}$$

### Q2
#### Solution
Dans le référentiel $R'$ lié à la particule, celle-ci est fixe et réémet à la fréquence $f_p$ (diffusion élastique dans $R'$), tandis que le récepteur est mobile, de vitesse $-\vec{V}$ dans $R'$. La formule de Q1 — émetteur fixe, observateur mobile de vitesse $\vec{w}$, onde se propageant selon $\vec{u}$ — s'applique avec $\vec{w} = -\vec{V}$ et $\vec{u} = \vec{u}_{bd}$ (les corrections relativistes sont en $V^2/c_0^2$, négligeables) :

$$\boxed{f_d = f_p\left(1 + \frac{\vec{u}_{bd}\cdot\vec{V}}{c_0}\right)}$$

### Q3
#### Solution
En combinant Q1 et Q2 et en développant au premier ordre en $V/c_0$ :

$$f_d = f_e\left(1 - \frac{\vec{u}_{be}\cdot\vec{V}}{c_0}\right)\left(1 + \frac{\vec{u}_{bd}\cdot\vec{V}}{c_0}\right) \simeq f_e\left[1 + \frac{(\vec{u}_{bd}-\vec{u}_{be})\cdot\vec{V}}{c_0}\right]$$

soit, avec $f_e/c_0 = 1/\lambda_e$ :

$$\boxed{f_d \simeq f_e + \frac{(\vec{u}_{bd}-\vec{u}_{be})\cdot\vec{V}}{\lambda_e}}$$

Application numérique : $f_e = c_0/\lambda_e \approx 5{,}8\times10^{14}$ Hz et

$$\frac{|f_d-f_e|}{f_e} \leq \frac{\|\vec{u}_{bd}-\vec{u}_{be}\|\,\|\vec{V}\|}{c_0} \leq \frac{2\times0{,}1}{3{,}0\times10^{8}} \approx 7\times10^{-10}$$

L'écart relatif est de l'ordre de $10^{-9}$ : une mesure directe de la fréquence optique ($\sim 6\times10^{14}$ Hz à dix chiffres significatifs) est impossible. C'est pourquoi on mesure un battement à fréquence bien plus basse (partie I.B).

### Q4
#### Solution
Télescope afocal de Kepler : deux lentilles convergentes $L_1$ (focale $f_1'$) et $L_2$ (focale $f_2'$), séparées de $f_1'+f_2'$. Le grandissement angulaire donne :

$$\boxed{d_0' = d_0\,\frac{f_2'}{f_1'}}$$

L'encombrement (longueur sur l'axe optique) vaut $L = f_1' + f_2'$, soit :

$$\boxed{L = f_1'\,\frac{d_0+d_0'}{d_0}}$$

Pour réduire l'encombrement sans changer $d_0'$ : remplacer $L_1$ par une lentille **divergente** (lunette de Galilée), de focale $-|f_1'|$. Alors $d_0'/d_0 = f_2'/|f_1'|$ et les lentilles sont séparées de $f_2'-|f_1'|$ :

$$\boxed{L' = |f_1'|\left(\frac{d_0'}{d_0}-1\right)}$$

Comme $d_0'/d_0 > 1$, on a $L' = |f_1'|(d_0'/d_0-1) < |f_1'|(d_0'/d_0+1) = L$ : l'encombrement est bien réduit.

### Q5
#### Solution
Le prisme diviseur (figure 3-b) comporte une face semi-réfléchissante inclinée : le faisceau incident de largeur $d_0'$ est séparé en deux faisceaux parallèles identiques, sans recouvrement, qui se partagent la largeur incidente, d'où :

$$\boxed{d_0'' = \frac{d_0'}{2}}$$

leurs axes étant distants de $D$. On parle de diviseur **à différence de marche nulle** parce que les deux faisceaux traversent la même épaisseur de verre (géométrie symétrique du prisme) : aucune différence de marche n'est introduite entre eux, ce qui préserve la cohérence des deux voies. Autre dispositif : une **lame semi-réfléchissante** inclinée (à 45°) ; elle n'est pas à différence de marche nulle en général, car le faisceau transmis traverse une épaisseur de verre supplémentaire (différence de marche de l'ordre de $(n_p-1)e$).

### Q6
#### Solution
Réfraction sur la face inclinée à $\alpha = \pi/4$ (loi de Snell) : $\sin r = \sin(\pi/4)/n_p = 1/(n_p\sqrt{2})$, d'où $\tan r = 1/\sqrt{2n_p^2-1}$. On pose :

$$\boxed{g(n_p) = \sqrt{2n_p^2-1}}$$

La géométrie de la figure 3-b, à la limite de non-recouvrement des deux faisceaux, conduit à :

$$\boxed{\frac{d_0'}{2b} = \frac{g(n_p)}{g(n_p)-1}}$$

Les faisceaux sont effectivement séparés lorsque cette limite n'est pas atteinte, c'est-à-dire pour :

$$\boxed{b > \frac{d_0'}{2}\,\frac{g(n_p)-1}{g(n_p)}}$$

### Q7
#### Solution
D'après (1), $f_{di} = f_e + (\vec{u}_{bd}-\vec{u}_{bei})\cdot\vec{V}/\lambda_e$, donc :

$$f_{d1}-f_{d2} = \frac{(\vec{u}_{be2}-\vec{u}_{be1})\cdot\vec{V}}{\lambda_e}$$

Les deux faisceaux étant symétriques par rapport à leur bissectrice (plan des faisceaux $(x,y)$, bissectrice selon $\vec{u}_{bx}$), $\vec{u}_{be2}-\vec{u}_{be1} = -2\sin(\theta/2)\,\vec{u}_{by}$, d'où :

$$\boxed{f_{d1}-f_{d2} = -\frac{2\sin(\theta/2)}{\lambda_e}\,V_y}$$

La composante mesurée est la composante de $\vec{V}$ perpendiculaire à la bissectrice, dans le plan des deux faisceaux.

### Q8
#### Solution
Les deux champs diffusés ont la même polarisation $\vec{u}_{bx}$ : $\vec{E}_{di} = E_0 e^{2i\pi f_{di}t}\,\vec{u}_{bx}$. Alors :

$$\|\vec{E}_{d1}+\vec{E}_{d2}\|^2 = 2E_0^2\left[1+\cos\bigl(2\pi(f_{d1}-f_{d2})t\bigr)\right]$$

$$\boxed{I(t) = 2I_0\left[1+\cos(2\pi f_c\,t)\right]}$$

avec $I_0 = K E_0^2$ et $f_c = |f_{d1}-f_{d2}|$ fréquence de clignotement.

### Q9
#### Solution
D'après Q7 et Q8, $f_c = 2\sin(\theta/2)\,|V_y|/\lambda_e$. Application numérique ($|V_y| = 0{,}1$ m/s, $\theta = 3{,}6°$, $\lambda_e = 5{,}2\times10^{-7}$ m) :

$$f_c = \frac{2\sin(1{,}8°)\times0{,}1}{5{,}2\times10^{-7}} \approx 1{,}2\times10^{4}\ \text{Hz}$$

$$\boxed{f_c \approx 1\times10^{4}\ \text{Hz}}$$

Intérêt des deux faisceaux : la fréquence de battement ($\sim 10^4$ Hz) se mesure électroniquement avec une grande précision relative, alors que l'écart relatif sur la fréquence optique ($\sim 10^{-9}$, Q3) est inaccessible en mesure directe. De plus, la zone de recouvrement des deux faisceaux localise la mesure dans un petit volume bien défini (interfrange $\delta = \lambda_e/(2\sin(\theta/2)) \approx 8\times10^{-6}$ m).

### Q10
#### Solution
Le photorécepteur suit les variations de $I(t)$ jusqu'à $f_{c,\max} \simeq 1/\tau$. Avec $f_c = 2\sin(\theta/2)\,|V_y|/\lambda_e \leq 1/\tau$ :

$$\boxed{V_{\max} = \frac{\lambda_e}{2\tau\sin(\theta/2)}}$$

Application numérique :

$$V_{\max} = \frac{5{,}2\times10^{-7}}{2\times4{,}4\times10^{-9}\times\sin(1{,}8°)} \approx 1{,}9\times10^{3}\ \text{m/s}$$

$$\boxed{[ -V_{\max}, +V_{\max}] \approx [-2\times10^{3}, +2\times10^{3}]\ \text{m/s}}$$

### Q11
#### Solution
Le battement ne dépend que de $\vec{V}\cdot(\vec{u}_{be1}-\vec{u}_{be2})$ : une seule composante de $\vec{V}$ intervient (celle perpendiculaire à la bissectrice dans le plan des faisceaux). Pour accéder simultanément aux trois composantes : utiliser **trois paires de faisceaux** dont les vecteurs $(\vec{u}_{be1}-\vec{u}_{be2})$ forment une base (géométrie 3D, éventuellement à trois longueurs d'onde pour distinguer les voies) — c'est le principe de la LDV tridimensionnelle.

### Q12
#### Solution
$I(t)$ ne dépend que de $\cos(2\pi f_c t)$ avec $f_c = |f_{d1}-f_{d2}|$ : le cosinus étant pair, le signe de $f_{d1}-f_{d2}$, donc le signe de la composante mesurée de $\vec{V}$, est perdu. Remède : introduire un décalage de fréquence fixe entre les deux faisceaux (cellule de Bragg, Q13), qui rend la correspondance $V \leftrightarrow f_c$ bijective et signée.

### Q13
#### Solution
La cellule de Bragg décale le faisceau F1 de $+f_B$ : $f_{d1} = f_e + f_B + (\vec{u}_{bd}-\vec{u}_{be1})\cdot\vec{V}/\lambda_e$, donc :

$$\boxed{f_{c0} = \left|f_B + \frac{(\vec{u}_{be2}-\vec{u}_{be1})\cdot\vec{V}}{\lambda_e}\right| = \left|f_B - \frac{2\sin(\theta/2)}{\lambda_e}V_y\right|}$$

Pour mesurer $V_y$ **et son signe** sur $[-V_{\max}/2, +V_{\max}/2]$, on veut que $f_{c0}$ décrive bijectivement $[0, 1/\tau]$ : il faut $f_B = (2\sin(\theta/2)/\lambda_e)(V_{\max}/2) = 1/(2\tau)$ (car $V_{\max} = \lambda_e/(2\tau\sin(\theta/2))$) :

$$\boxed{f_{B,\mathrm{opt}} = \frac{1}{2\tau} \approx 1\times10^{8}\ \text{Hz}}$$

Une centaine de MHz est réalisable dans certains matériaux (cellules acousto-optiques, ex. TeO$_2$) : le réglage est réaliste. Le signe de $V_y$ se lit alors par comparaison de $f_{c0}$ à $f_B$.

## Partie II — Application à la mesure d'un profil de Poiseuille

### Q14
#### Solution
Avec la vitesse débitante $U = Q/(\pi R^2)$ et le diamètre $D = 2R$ :

$$\boxed{\mathrm{Re} = \frac{\rho\,U\,D}{\eta} = \frac{2\rho Q}{\pi\eta R}}$$

L'écoulement est laminaire si $\mathrm{Re} < \mathrm{Re}_c \approx 2300$ (on admet $\mathrm{Re}_c \sim 2\times10^{3}$ pour une conduite cylindrique).

### Q15
#### Solution
Par incompressibilité, axisymétrie et $v_r = 0$, la continuité $\mathrm{div}\,\vec{v} = 0$ donne $\partial v/\partial x = 0$ : $v$ ne dépend pas de $x$. Le bilan de quantité de mouvement (écoulement stationnaire, laminaire, composante $x$) s'écrit, avec la force de viscosité donnée :

$$\eta\,\frac{1}{r}\frac{d}{dr}\left(r\frac{dv}{dr}\right) = \frac{dp}{dx} = -\frac{\Delta P}{L}$$

Intégration (profil fini en $r=0$, nul en $r=R$ par adhérence) :

$$v(r) = \frac{\Delta P}{4\eta L}\left(R^2-r^2\right)$$

$$\boxed{v(r) = A\left(1-\frac{r^2}{R^2}\right)\quad\text{avec}\quad q=2\ \text{et}\ A = \frac{\Delta P\,R^2}{4\eta L}}$$

Le débit vaut :

$$Q = \int_0^R v(r)\,2\pi r\,dr$$

$$\boxed{Q = \frac{\pi R^2 A}{2}}$$

### Q16
#### Solution
Méthode : sur la figure 5, l'écoulement le plus laminaire est celui dont le profil expérimental est le plus proche de la parabole de Poiseuille. Le débit se déduit du profil mesuré : $Q = \pi R^2\langle v\rangle$ (et $Q = \pi R^2 v_{\max}/2$ pour une parabole), avec $R = 1{,}3\times10^{-2}$ m. Puis $\mathrm{Re}_i = 2\rho_i Q_i/(\pi\eta_i R)$ :

$$\mathrm{Re}_1 \approx 5\times10^{7}\,Q_1 \quad (\text{SI}), \qquad \mathrm{Re}_2 \approx 1\times10^{7}\,Q_2 \quad (\text{SI})$$

laminaire si $\mathrm{Re} < 2{,}3\times10^{3}$. À débit égal, $\mathrm{Re}_2/\mathrm{Re}_1 = (\rho_2\eta_1)/(\rho_1\eta_2) = 1{,}2/5{,}5 \approx 0{,}2$ : **la solution 2 (eau sucrée, la plus visqueuse) est nettement la plus laminaire** (et encore davantage si les deux expériences sont menées à même $\Delta P$, car alors $Q_2/Q_1 = \eta_1/\eta_2$). Interprétation : à débit donné, plus la viscosité est grande et la masse volumique faible, plus $\mathrm{Re}$ est petit et l'écoulement laminaire. (La figure 5 étant une image non lisible dans l'extraction, aucune lecture chiffrée n'est inventée ici ; voir la revue.)

## Partie III — Application à l'étude d'ondes acoustiques

### Q17
#### Solution
**Approximation acoustique** : les perturbations sont petites devant les grandeurs d'équilibre ($|p_1| \ll P_0$, $|\rho_1| \ll \rho_0$, $v_1 \ll c$), le fluide est parfait et l'évolution est adiabatique réversible ; on linéarise les équations. Les trois équations locales 1D utiles :

$$\rho_0\frac{\partial v_1}{\partial t} = -\frac{\partial p_1}{\partial x}$$

$$\frac{\partial \rho_1}{\partial t} + \rho_0\frac{\partial v_1}{\partial x} = 0$$

$$p_1 = c^2\rho_1 \quad\text{avec}\quad c^2 = \left(\frac{\partial p}{\partial\rho}\right)_S = \frac{\gamma P_0}{\rho_0}$$

En combinant (dériver la continuité en $t$, éliminer $v_1$ avec Euler, éliminer $\rho_1$ avec la loi d'état) :

$$\boxed{\frac{\partial^2 p_1}{\partial t^2} = c^2\frac{\partial^2 p_1}{\partial x^2}}$$

### Q18
#### Solution
Pour un gaz parfait au repos, $P_0 = \rho_0 R T/M$, donc :

$$c^2 = \frac{\gamma P_0}{\rho_0} = \frac{\gamma R T}{M}$$

$$\boxed{c = \sqrt{\frac{\gamma R T}{M}}}$$

La célérité dépend bien de la masse molaire $M$ du milieu. Application numérique ($T = 293$ K, $M = 29\times10^{-3}$ kg/mol, $\gamma = 1{,}4$, $R = 8{,}3$ J·K$^{-1}$·mol$^{-1}$) :

$$c = \sqrt{\frac{1{,}4\times8{,}3\times293}{0{,}029}} \approx 3{,}4\times10^{2}\ \text{m/s}$$

$$\boxed{c \approx 3\times10^{2}\ \text{m/s}}$$

### Q19
#### Solution
Pour une OPPM, $p_1 = p_a\cos(\omega t - kx)$ et $v_1 = v_a\cos(\omega t - kx)$. L'équation d'Euler linéarisée donne $\rho_0\omega v_a = k p_a$, avec $\omega/k = c$ :

$$\boxed{Z_a = \frac{p_a}{v_a} = \rho_0 c}$$

L'intensité moyenne vaut $I = \langle p_1 v_1\rangle = p_a v_a/2 = Z_a v_m^2/2$ ($v_m = v_a$ amplitude de la vitesse). Le niveau en décibels est $I_{dB} = 10\log_{10}(I/I_0)$, donc :

$$\boxed{I_{dB} = 10\log_{10}\left(\frac{Z_a v_m^2}{2I_0}\right)}$$

Application numérique : $I_{dB} = 120$ dB donne $I = I_0\times10^{12} = 1$ W/m$^2$ ; avec $Z_a = \rho_0 c \approx 1{,}2\times3{,}4\times10^{2} \approx 4{,}1\times10^{2}$ kg·m$^{-2}$·s$^{-1}$ :

$$v_m = \sqrt{\frac{2I_0\,10^{I_{dB}/10}}{Z_a}} = \sqrt{\frac{2}{4{,}1\times10^{2}}} \approx 7\times10^{-2}\ \text{m/s}$$

$$\boxed{v_m \approx 7\times10^{-2}\ \text{m/s}}$$

Le vélocimètre laser peut-il accéder à de telles valeurs ? **Oui** : $7\times10^{-2}$ m/s est très inférieur à $V_{\max} \approx 2\times10^{3}$ m/s (Q10), et la fréquence de battement correspondante $f_c = 2\sin(\theta/2)v_m/\lambda_e \approx 8\times10^{3}$ Hz est très inférieure à $1/\tau \approx 2\times10^{8}$ Hz.

### Q20
#### Solution
Le guide (plaques infinies en $z=0$ et $z=a$) est invariant par translation selon $Ox$ et $Oy$ : on cherche un **mode propre**, c'est-à-dire une solution à dépendance harmonique en $x$ et $t$, $p_1(M,t) = p(z)\cos(\omega t - kx + \varphi)$. Physiquement, c'est une onde guidée se propageant selon $Ox$ ($k>0$), avec un profil transversal $p(z)$ en onde stationnaire entre les plaques — superposition de deux ondes planes se réfléchissant en zigzag sur les plaques, d'où la dépendance en $\cos(\omega t - kx)$ le long du guide.

### Q21
#### Solution
L'équation de d'Alembert $\partial^2 p_1/\partial t^2 = c^2\Delta p_1$ (invariance selon $y$) donne, en injectant $p_1 = p(z)\cos(\omega t - kx + \varphi)$ :

$$p''(z) + \left(\frac{\omega^2}{c^2} - k^2\right)p(z) = 0$$

Les parois rigides imposent $v_z = 0$, donc $\partial p_1/\partial z = 0$ en $z=0$ et $z=a$ (Euler linéarisé selon $z$). Les solutions $p(z) = A\cos(k_z z) + B\sin(k_z z)$ vérifient $B=0$ et $\sin(k_z a) = 0$, soit $k_z = n\pi/a$ :

$$\boxed{p_n(z) = A_n\cos\left(\frac{n\pi z}{a}\right), \quad n\in\mathbb{N}}$$

Le **mode fondamental est $n=0$** : c'est le seul mode de pulsation de coupure nulle (Q22, $\omega_{c,0}=0 < \omega_{c,1} = \pi c/a$) ; il se propage à toute fréquence et son profil est uniforme, $p_0(z) = A_0$ (onde plane dans le guide). Les modes $n\geq1$ ont une coupure strictement positive.

### Q22
#### Solution
La relation de dispersion s'obtient avec $k_z = n\pi/a$ : $k^2 = \omega^2/c^2 - (n\pi/a)^2$, soit :

$$k^2 = \frac{\omega^2 - \omega_{c,n}^2}{c^2} \quad\text{avec}\quad \omega_{c,n} = \frac{n\pi c}{a}$$

Le mode $n>0$ se propage ($k$ réel) seulement si $\omega \geq \omega_{c,n}$ : il existe bien une **pulsation de coupure** $\omega_{c,n}$. Vitesses :

$$\boxed{v_\varphi = \frac{\omega}{k} = \frac{c}{\sqrt{1-(\omega_{c,n}/\omega)^2}}}$$

$$\boxed{v_g = \frac{d\omega}{dk} = \frac{c^2 k}{\omega} = c\sqrt{1-(\omega_{c,n}/\omega)^2}}$$

Commentaire : $v_\varphi \geq c$ (la vitesse de phase ne transporte pas l'énergie ni l'information) et $v_g \leq c$, avec $v_\varphi v_g = c^2$. À la coupure, $v_g \to 0$ et $v_\varphi \to\infty$ (le mode ne transporte plus d'énergie) ; quand $\omega \gg \omega_{c,n}$, $v_\varphi$ et $v_g$ tendent vers $c$ (retour à l'onde plane libre).

### Q23
#### Solution
Seul le mode $n=0$ se propage si $\omega < \omega_{c,1} = \pi c/a$, c'est-à-dire $f < c/(2a)$, ou encore, avec la longueur d'onde de l'onde libre $\lambda = c/f$ :

$$\boxed{\lambda > 2a}$$

Application numérique : $\lambda = c/f \approx 3{,}4\times10^{2}/4\times10^{4} \approx 8{,}6\times10^{-3}$ m, donc :

$$\boxed{a < \frac{\lambda}{2} \approx 4\times10^{-3}\ \text{m}}$$

### Q24
#### Solution
Conduite circulaire de rayon $a = 5{,}5\times10^{-3}$ m ; le mode $(n,m)$ a pour coupure $\omega_{c,nm} = \mu_{nm}c/a$ et se propage si $f > \mu_{nm}c/(2\pi a)$, soit $\mu_{nm} < 2\pi f a/c$ :

$$2\pi f a/c = \frac{2\pi\times4\times10^{4}\times5{,}5\times10^{-3}}{3{,}4\times10^{2}} \approx 4{,}0$$

D'après le tableau, $\mu_{nm} < 4{,}0$ pour $(0,1)$, $(1,1)$, $(2,1)$ et $(0,2)$ uniquement :

$$\boxed{\text{modes propagatifs : } (0,1),\ (1,1),\ (2,1),\ (0,2)}$$

### Q25
#### Solution
Durée des salves : $\tau_s = 4/f = 4/4\times10^{4} = 1\times10^{-4}$ s. Chaque mode se propage en paquet d'onde à sa vitesse de groupe $v_{g,nm} = c\sqrt{1-(\mu_{nm}c/(a\omega))^2}$, avec $\omega = 2\pi f$ et $c/(a\omega) \approx 0{,}25$ :

| Mode | $\mu_{nm}$ | $v_g$ (m/s) |
|---|---|---|
| $(0,1)$ | 0 | $3{,}4\times10^{2}$ |
| $(1,1)$ | 1,8 | $3{,}1\times10^{2}$ |
| $(2,1)$ | 3,1 | $2{,}2\times10^{2}$ |
| $(0,2)$ | 3,8 | $1{,}1\times10^{2}$ |

Les paquets sont résolus en sortie si l'écart des temps d'arrivée excède la durée des salves, $L(1/v_{g,\min} - 1/v_{g,\max}) > \tau_s$ :

$$L > \frac{\tau_s}{\frac{1}{v_{g,\min}}-\frac{1}{v_{g,\max}}} = \frac{1\times10^{-4}}{\frac{1}{1{,}1\times10^{2}}-\frac{1}{3{,}4\times10^{2}}} \approx 1{,}7\times10^{-2}\ \text{m}$$

$$\boxed{L \gtrsim 2\times10^{-2}\ \text{m}}$$

### Q26
#### Solution
Le montage de la figure 7 est un ALI en régime linéaire (montage inverseur) :

$$s_1 = -\frac{R_2}{R_1}\,e_1$$

Un second étage ALI inverseur, à deux résistances égales $R$, monté en cascade, permet d'obtenir $s = -s_1 = (R_2/R_1)e_1$ (inversion du signe de la sortie). (Figure 7 = image non lisible dans l'extraction ; lecture standard du montage, voir revue.)

### Q27
#### Solution
Avec l'adaptation $R = R_1 = R_2 = 47$ kΩ et les deux entrées $e_1$ (sinusoïde 40 kHz, 8 V crête-à-crête, amplitude 4 V) et $e_2$ (créneau 5 kHz, 12 V crête-à-crête, niveaux $\pm6$ V), le montage délivre (sommateur, à un signe près) :

$$s(t) = e_1(t) + e_2(t) = 4\sin(2\pi f_1 t) \pm 6\ \text{V}$$

Allure sur $4\times10^{-4}$ s (2 périodes de $e_2$, $T_2 = 2\times10^{-4}$ s, soit 16 périodes de $e_1$, $T_1 = 2{,}5\times10^{-5}$ s) : sinusoïde de période 25 µs et d'amplitude 4 V, « posée » sur le créneau $\pm6$ V de période 200 µs. Points remarquables : sauts de 12 V aux fronts de $e_2$ ($t = k\times10^{-4}$ s) ; extrema à $\pm10$ V ; valeur $\pm6$ V aux passages par zéro de $e_1$ ($t = k\times1{,}25\times10^{-5}$ s). Aucun écrêtage puisque $|s| \leq 10$ V $< 15$ V.

### Q28
#### Solution
Avec une alimentation 0/15 V, les saturations sont 0 V et +15 V. Lorsque $e_2 = -6$ V, $s = e_1 - 6 \in [-10,-2]$ V : la sortie est écrêtée à **0 V**. Lorsque $e_2 = +6$ V, $s = e_1 + 6 \in [2,10]$ V : la sinusoïde passe. L'allure est donc modifiée en **salves** : des trains de sinusoïdes à 40 kHz (amplitude 4 V, 4 périodes par salve, durée $10^{-4}$ s) répétés à 5 kHz, séparés par des plateaux à 0 V. L'objectif d'un générateur de salves semble **atteint** (aux offsets près : les salves sont centrées sur +6 V).

### Q29
#### Solution
Le slew rate du LM741 est $SR = 0{,}5$ V/µs $= 5\times10^{5}$ V/s : la pente de sortie est limitée à cette valeur. Or la composante à 40 kHz d'amplitude 4 V exige une pente maximale $A\omega = 4\times2\pi\times4\times10^{4} \approx 1\times10^{6}$ V/s $> SR$ (et les fronts de 12 V demanderaient 24 µs). Les pics de la sinusoïde sont donc aplatis (allure quasi triangulaire) et les fronts adoucis : **le signal est déformé**. Sans changer de composant, on minimise ce défaut en réduisant l'amplitude de $e_1$ pour que $A\omega \leq SR$, soit $A \leq SR/(2\pi f_1) \approx 2$ V (crête-à-crête $\leq 4$ V au lieu de 8 V), ou en réduisant le gain du montage.

### Q30
#### Solution
On forme le nombre de Reynolds de la particule dans l'écoulement relatif : $\mathrm{Re}_p = \rho_f\,|\vec{v}_f-\vec{v}_p|\,d_p/\eta_f$. Avec $|\vec{v}_f-\vec{v}_p| \sim 0{,}1$ m/s, $d_p = 10^{-6}$ m, $\rho_f = 1{,}2$ kg/m$^3$, $\eta_f = 1{,}8\times10^{-5}$ Pa·s :

$$\mathrm{Re}_p \approx \frac{1{,}2\times0{,}1\times10^{-6}}{1{,}8\times10^{-5}} \approx 7\times10^{-3} \ll 1$$

L'écoulement autour de la sphère est rampant (régime de Stokes), d'où la force de frottement visqueux :

$$\boxed{\vec{F} = 3\pi d_p\,\eta_f\,(\vec{v}_f-\vec{v}_p)}$$

### Q31
#### Solution
PFD sur la particule (masse $m_p = \rho_p\pi d_p^3/6$), soumise à la seule force de Stokes :

$$m_p\frac{d\vec{v}_p}{dt} = 3\pi d_p\eta_f(\vec{v}_f-\vec{v}_p)$$

En régime harmonique de fréquence $f$ (notations complexes) :

$$i\omega m_p\tilde{v}_p = 3\pi d_p\eta_f(\tilde{v}_f-\tilde{v}_p)$$

$$\boxed{\frac{\tilde{v}_p}{\tilde{v}_f} = \frac{1}{1+i\,f/f_0}}$$

avec $f_0 = \dfrac{3\pi d_p\eta_f}{2\pi m_p} = \dfrac{9\eta_f}{\pi\rho_p d_p^2}$. Application numérique :

$$f_0 = \frac{9\times1{,}8\times10^{-5}}{\pi\times1{,}0\times10^{3}\times(10^{-6})^2} \approx 5{,}2\times10^{4}\ \text{Hz}$$

$$\boxed{f_0 \approx 5\times10^{4}\ \text{Hz}}$$

### Q32
#### Solution
$\left|\tilde{v}_p/\tilde{v}_f\right| = 1/\sqrt{1+(f/f_0)^2}$ : il faut travailler à $f \ll f_0$, c'est-à-dire bien en dessous de 50 kHz. Erreur relative inférieure à 1 % si $1 - 1/\sqrt{1+(f/f_0)^2} < 0{,}01$, soit $f < f_0\sqrt{1/0{,}99^2-1} \approx 0{,}14\,f_0$ :

$$\boxed{f_{\max} \approx 7\times10^{3}\ \text{Hz}}$$

À la fréquence de l'émetteur $f = 40$ kHz : $f/f_0 \approx 0{,}78$, donc $|\tilde{v}_p/\tilde{v}_f| \approx 1/\sqrt{1+0{,}60} \approx 0{,}79$ et l'erreur relative sur l'amplitude de $v_f$ est $\approx 21\%$ :

$$\boxed{\text{erreur relative} \approx 2\times10^{1}\ \% \ \text{(sous-estimation)}}$$

Conclusion : ces particules sont d'excellents traceurs pour les **infrasons et les sons audibles graves/médiums** (erreur < 1 % sous $\sim 7$ kHz) ; elles sont **inadaptées quantitativement aux ultrasons** (à 40 kHz, l'amplitude est sous-estimée d'environ 20 %).

## Bilan

- **Partie I (vélocimétrie laser)** : Doppler à un faisceau $f_p = f_e(1-\vec{u}_{be}\cdot\vec{V}/c_0)$, puis $f_d \simeq f_e + (\vec{u}_{bd}-\vec{u}_{be})\cdot\vec{V}/\lambda_e$ (écart relatif $\sim10^{-9}$, d'où la mesure par battement). Télescope afocal : $d_0' = d_0 f_2'/f_1'$, encombrement $f_1'(d_0+d_0')/d_0$, réduit par une lunette de Galilée. Diviseur : $d_0'' = d_0'/2$, différence de marche nulle ; $g(n_p) = \sqrt{2n_p^2-1}$ et séparation si $b > d_0'(g-1)/(2g)$. Battement : $f_c = 2\sin(\theta/2)|V_y|/\lambda_e \approx 1\times10^{4}$ Hz pour 10 cm/s ; $V_{\max} = \lambda_e/(2\tau\sin(\theta/2)) \approx 2\times10^{3}$ m/s ; une seule composante mesurée, signe perdu ; cellule de Bragg $f_B = 1/(2\tau) \approx 10^{8}$ Hz.
- **Partie II (Poiseuille)** : $\mathrm{Re} = 2\rho Q/(\pi\eta R)$, laminaire si $\mathrm{Re} < 2300$ ; $v(r) = A(1-r^2/R^2)$ avec $A = \Delta P R^2/(4\eta L)$ ; $Q = \pi R^2 A/2$ ; la solution la plus visqueuse est la plus laminaire.
- **Partie III (acoustique)** : $c = \sqrt{\gamma RT/M} \approx 3\times10^{2}$ m/s ; $Z_a = \rho_0 c$, $I_{dB} = 10\log_{10}(Z_a v_m^2/2I_0)$, $v_m \approx 7\times10^{-2}$ m/s à 120 dB (accessible au vélocimètre). Guide plan : $p_n(z) = A_n\cos(n\pi z/a)$, $\omega_{c,n} = n\pi c/a$, $v_\varphi v_g = c^2$, mode unique si $\lambda > 2a$ ($a < 4\times10^{-3}$ m à 40 kHz). Guide circulaire (2a = 11 mm) : modes $(0,1)$, $(1,1)$, $(2,1)$, $(0,2)$ ; salves de 4 périodes résolues si $L \gtrsim 2\times10^{-2}$ m. Salves produites par sommateur ALI + alimentation 0/15 V (écrêtage) ; slew rate 0,5 V/µs déforme les salves de 4 V à 40 kHz (pente requise $10^6$ V/s), atténuer à $A \lesssim 2$ V. Particule : $\tilde{v}_p/\tilde{v}_f = 1/(1+if/f_0)$, $f_0 = 9\eta_f/(\pi\rho_p d_p^2) \approx 5\times10^{4}$ Hz ; erreur < 1 % sous $7\times10^{3}$ Hz, $\approx 20\%$ à 40 kHz.
- **Limites** : questions appuyées sur les figures 3-b, 4, 5 et 7 (images non OCRisées) traitées par la méthode et les réponses déductibles du texte ; aucune lecture inventée (voir revue).
