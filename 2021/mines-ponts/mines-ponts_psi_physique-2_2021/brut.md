# Mines-Ponts PSI — Physique 2 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 18/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c6ec41c96d85205de0bfbe888b2244a0cd965500#diff-66e19650506a8dda227687215c710b8cb82b17d452d8935a61460ec1528818cc) |

## Présentation du sujet

Épreuve de Physique II du concours Mines-Ponts, filière PSI, session 2021 : 4 heures, calculatrice et tout dispositif électronique interdits, énoncé de 8 pages. Le sujet, « Vélocimétrie laser Doppler », comporte **32 questions** en trois parties largement indépendantes :

- **Partie I — Principe de la vélocimétrie laser (Q1 à Q13)** : effet Doppler à un faisceau, élargisseur et diviseur de faisceau, battement entre les deux ondes diffusées, limite de réponse du photorécepteur, composante et signe de la vitesse mesurés, cellule de Bragg ;
- **Partie II — Application à la mesure d'un profil de Poiseuille (Q14 à Q16)** : nombre de Reynolds, écoulement laminaire dans une conduite cylindrique, profil parabolique et débit, comparaison de deux solutions expérimentales ;
- **Partie III — Application à l'étude d'ondes acoustiques (Q17 à Q32)** : approximation acoustique et célérité du son, impédance acoustique et niveau en décibels, guide d'onde plan et modes propres, guide circulaire et salves, production des salves par ALI, particules d'ensemencement.

Les applications numériques sont données avec un seul chiffre significatif. Notions mobilisées : effet Doppler et interférences de deux ondes, optique géométrique (télescope afocal, réfraction), mécanique des fluides visqueux, acoustique linéaire et ondes guidées, électronique (ALI, saturation, vitesse de balayage), dynamique d'une particule traceuse.

## Partie I — Principe de la vélocimétrie laser

### Q1
#### Solution
Pendant la durée $\Delta t = 1/f_p$, un front d'onde parcourt la distance $c_0\Delta t$ selon $\hat{u}_e$. La particule parcourt $\|\vec{V}\|\Delta t$, soit $(\vec{V}\cdot\hat{u}_e)\,\Delta t$ en projection sur la direction de propagation.

Sur la figure 2, la particule est sur le front $\Pi_1$ à l'instant $t$ et le front $\Pi_2$ la suit à la distance $\lambda_e$. À l'instant $t+\Delta t$, ce front, noté alors $\Pi_2'$, l'a rejointe. Il a donc parcouru une longueur d'onde, plus l'avance prise par la particule :

$$\boxed{c_0\,\Delta t = \lambda_e + (\vec{V}\cdot\hat{u}_e)\,\Delta t}$$

En divisant par $\Delta t$, il vient $c_0 = \lambda_e f_p + \vec{V}\cdot\hat{u}_e$. Avec $\lambda_e = c_0/f_e$ :

$$\boxed{f_p = f_e\left(1 - \frac{\hat{u}_e\cdot\vec{V}}{c_0}\right)}$$

### Q2
#### Solution
Dans le référentiel $R'$ lié à la particule, celle-ci est fixe et réémet à la fréquence $f_p$ qu'elle reçoit (diffusion élastique), tandis que le récepteur est mobile, de vitesse $-\vec{V}$. Ce référentiel est en translation rectiligne uniforme par rapport à $R$ si $\vec{V}$ est constante : il est galiléen et la lumière s'y propage aussi à $c_0$.

La formule de Q1 — émetteur fixe, observateur mobile de vitesse $\vec{w}$, onde se propageant selon $\vec{u}$ — s'applique avec $\vec{w} = -\vec{V}$ et $\vec{u} = \hat{u}_d$ (les corrections relativistes sont en $V^2/c_0^2$, négligeables) :

$$\boxed{f_d = f_p\left(1 + \frac{\hat{u}_d\cdot\vec{V}}{c_0}\right)}$$

### Q3
#### Solution
En combinant Q1 et Q2 et en développant au premier ordre en $V/c_0$ :

$$f_d = f_e\left(1 - \frac{\hat{u}_e\cdot\vec{V}}{c_0}\right)\left(1 + \frac{\hat{u}_d\cdot\vec{V}}{c_0}\right) \simeq f_e\left[1 + \frac{(\hat{u}_d-\hat{u}_e)\cdot\vec{V}}{c_0}\right]$$

soit, avec $f_e/c_0 = 1/\lambda_e$ :

$$\boxed{f_d \simeq f_e + \frac{(\hat{u}_d-\hat{u}_e)\cdot\vec{V}}{\lambda_e}}$$

Application numérique : $f_e = c_0/\lambda_e \approx 5{,}8\times10^{14}$ Hz et

$$\frac{|f_d-f_e|}{f_e} \leq \frac{\|\hat{u}_d-\hat{u}_e\|\,\|\vec{V}\|}{c_0} \leq \frac{2\times0{,}1}{3{,}0\times10^{8}} \approx 7\times10^{-10}$$

L'écart relatif est de l'ordre de $10^{-9}$ : une mesure directe de la fréquence optique ($\sim 6\times10^{14}$ Hz à dix chiffres significatifs) est impossible. C'est pourquoi on mesure un battement à fréquence bien plus basse (partie I.B).

### Q4
#### Solution
Les deux lentilles de la figure 3-a sont convergentes. Le faisceau incident, parallèle à l'axe, converge au foyer image $F_1'$ de $L_1$ ; il ressort de $L_2$ parallèle à l'axe si ce point est aussi le foyer objet $F_2$ de $L_2$. Le système est alors afocal et les lentilles sont distantes de $f_1'+f_2'$.

Schéma : les rayons extrêmes arrivent sur $L_1$ aux hauteurs $\pm d_0/2$, se croisent en $F_1' = F_2$, puis atteignent $L_2$ aux hauteurs $\mp d_0'/2$ et repartent parallèles à l'axe. Le théorème de Thalès, dans les deux triangles opposés par ce sommet, donne :

$$\boxed{d_0' = d_0\,\frac{f_2'}{f_1'}}$$

L'encombrement (longueur sur l'axe optique) vaut $L = f_1' + f_2'$, soit :

$$\boxed{L = f_1'\,\frac{d_0+d_0'}{d_0}}$$

Pour réduire l'encombrement sans changer $d_0'$ : remplacer $L_1$ par une lentille **divergente** (lunette de Galilée), de focale $-|f_1'|$. Alors $d_0'/d_0 = f_2'/|f_1'|$ et les lentilles sont séparées de $f_2'-|f_1'|$ :

$$\boxed{L' = |f_1'|\left(\frac{d_0'}{d_0}-1\right)}$$

Comme $d_0'/d_0 > 1$, on a $L' = |f_1'|(d_0'/d_0-1) < |f_1'|(d_0'/d_0+1) = L$ : l'encombrement est bien réduit.

### Q5
#### Solution
Schéma (figure 3-b complétée). Le prisme est un carré de verre d'indice $n_p$ posé sur la pointe : sa diagonale horizontale, de longueur $2b$, est portée par l'axe optique, et les demi-angles aux sommets haut et bas valent $\alpha = \pi/4$. Le faisceau incident, de largeur $d_0'$ et centré sur l'axe, arrive sur l'arête de gauche, qui le coupe en deux moitiés.

La moitié supérieure entre par la face supérieure gauche sous l'incidence $\pi/4$. Elle se réfracte en se rapprochant de la normale, donc en descendant vers l'axe, le traverse, puis sort par la face inférieure droite. Cette face est parallèle à la face d'entrée : comme pour une lame à faces parallèles, le faisceau émergent est parallèle au faisceau incident, simplement translaté vers le bas.

Par symétrie, la moitié inférieure ressort par la face supérieure droite, translatée vers le haut. Les deux demi-faisceaux se croisent dans le prisme et émergent parallèles à l'axe, de part et d'autre de celui-ci ; $D$ est la distance entre leurs axes. La translation conserve la largeur de chaque demi-faisceau :

$$\boxed{d_0'' = \frac{d_0'}{2}}$$

On parle de diviseur **à différence de marche nulle** parce que le dispositif est symétrique par rapport au plan horizontal contenant l'axe optique : deux rayons symétriques parcourent les mêmes longueurs dans l'air et dans le verre. Les deux faisceaux émergents ont le même chemin optique depuis la source et restent en phase.

Autre dispositif : une **lame semi-réfléchissante** inclinée à 45° (division d'amplitude), suivie d'un miroir qui rend les deux faisceaux parallèles. Il n'est pas à différence de marche nulle : seul le faisceau transmis traverse le verre de la lame, et les deux trajets n'ont pas la même longueur. Il faut compenser cet écart, comme dans l'interféromètre de Michelson (lame compensatrice, réglage des bras).

### Q6
#### Solution
On prend l'indice de l'air $n_a = 1$. Sur la face d'entrée, l'angle d'incidence vaut $\alpha = \pi/4$ et la loi de Descartes s'écrit $\sin(\pi/4) = n_p\sin r$, soit $\sin r = 1/(n_p\sqrt{2})$. Alors :

$$\tan r = \frac{\sin r}{\sqrt{1-\sin^2 r}} = \frac{1}{\sqrt{2n_p^2-1}}$$

On pose, de sorte que $\tan r = 1/g$ :

$$\boxed{g(n_p) = \sqrt{2n_p^2-1}}$$

Dans le prisme, le rayon réfracté est incliné de $\pi/4 - r$ sur l'axe optique. On repère les points par l'abscisse $X$ le long de l'axe et la hauteur $Y$, l'origine étant au centre du prisme : l'arête d'entrée est en $(-b, 0)$ et l'arête de sortie en $(b, 0)$.

Le rayon le plus haut du faisceau entre dans le prisme au point $(d_0'/2 - b,\ d_0'/2)$. À la limite de non-recouvrement, il ressort exactement sur l'axe, donc par l'arête de sortie : les deux faisceaux émergents sont alors jointifs. La pente de ce rayon donne :

$$\tan\left(\frac{\pi}{4}-r\right) = \frac{d_0'/2}{2b - d_0'/2}$$

Or :

$$\tan\left(\frac{\pi}{4}-r\right) = \frac{1-\tan r}{1+\tan r} = \frac{g-1}{g+1}$$

On en déduit $(g-1)(2b - d_0'/2) = (g+1)\,d_0'/2$, soit $2b\,(g-1) = g\,d_0'$ :

$$\boxed{b = \frac{d_0'}{2}\left[\frac{g(n_p)}{g(n_p)-1}\right]}$$

Plus généralement, chaque demi-faisceau ressort translaté vers l'axe de $\delta = b\,(1-\tan r)$, c'est-à-dire $\delta = b\,(g-1)/g$, qui croît avec $b$. Les faisceaux sont effectivement séparés si $\delta > d_0'/2$ :

$$\boxed{b > \frac{d_0'}{2}\,\frac{g(n_p)}{g(n_p)-1}}$$

Leurs axes sont alors distants de $D = 2\delta - d_0'/2$. Ordre de grandeur : pour $n_p = 1{,}5$, $g \approx 1{,}9$ et il faut $b \gtrsim 1{,}1\,d_0'$.

### Q7
#### Solution
D'après (1), appliquée à chacun des deux faisceaux ($i = 1, 2$) : $f_{di} = f_e + (\hat{u}_d-\hat{u}_{ei})\cdot\vec{V}/\lambda_e$. Par différence, le terme en $\hat{u}_d$ s'élimine :

$$f_{d1}-f_{d2} = \frac{(\hat{u}_{e2}-\hat{u}_{e1})\cdot\vec{V}}{\lambda_e}$$

Sur la figure 4, les deux faisceaux sont dans le plan $(Ox, Oz)$ et font chacun l'angle $\theta/2$ avec l'axe $Oz$, de part et d'autre de celui-ci :

$$\begin{aligned}
\hat{u}_{e1} &= \cos(\theta/2)\,\hat{u}_z - \sin(\theta/2)\,\hat{u}_x \\
\hat{u}_{e2} &= \cos(\theta/2)\,\hat{u}_z + \sin(\theta/2)\,\hat{u}_x
\end{aligned}$$

Donc $\hat{u}_{e2}-\hat{u}_{e1} = 2\sin(\theta/2)\,\hat{u}_x$ et :

$$\boxed{f_{d1}-f_{d2} = \frac{2\sin(\theta/2)}{\lambda_e}\,V_x}$$

La composante mesurée est $V_x$ : celle qui est perpendiculaire à la bissectrice des deux faisceaux, dans leur plan. C'est la direction de l'écoulement sur la figure 4.

### Q8
#### Solution
Les deux champs diffusés ont la même polarisation $\hat{u}_x$ et la même amplitude $E_0$ : $\underline{E}_{di} = E_0\,e^{2i\pi f_{di}t}$. Avec $|e^{ia}+e^{ib}|^2 = 2+2\cos(a-b)$ :

$$\left|\underline{E}_{d1}+\underline{E}_{d2}\right|^2 = 2E_0^2\left[1+\cos\bigl(2\pi(f_{d1}-f_{d2})\,t\bigr)\right]$$

Le signal $I(t) = K\left|\underline{E}_{d1}+\underline{E}_{d2}\right|^2$ est donc de la forme demandée :

$$\boxed{I(t) = 2\Lambda\left[1+\cos(\beta t)\right]}$$

avec :

$$\boxed{\Lambda = K E_0^2}$$

$$\boxed{\beta = 2\pi(f_{d1}-f_{d2}) = \frac{4\pi\sin(\theta/2)}{\lambda_e}\,V_x}$$

L'intensité reçue oscille entre 0 et $4\Lambda$ : la lumière diffusée clignote à la fréquence $f_c = |\beta|/(2\pi)$, soit :

$$\boxed{f_c = \frac{2\sin(\theta/2)}{\lambda_e}\,|V_x|}$$

### Q9
#### Solution
D'après Q8, $f_c = 2\sin(\theta/2)\,|V_x|/\lambda_e$. Application numérique avec $|V_x| = 0{,}10$ m/s, $\theta = 3{,}6°$ et $\lambda_e = 5{,}2\times10^{-7}$ m. Sans calculatrice : $\theta = \pi/50$ rad, donc $2\sin(\theta/2) \approx \theta \approx 6{,}3\times10^{-2}$.

$$f_c = \frac{2\sin(1{,}8°)\times0{,}1}{5{,}2\times10^{-7}} \approx 1{,}2\times10^{4}\ \text{Hz}$$

$$\boxed{f_c \approx 1\times10^{4}\ \text{Hz}}$$

Précision : la fréquence de battement ($\sim 10^4$ Hz) se mesure électroniquement avec une grande précision relative, alors que l'écart relatif sur la fréquence optique ($\sim 10^{-9}$, Q3) est inaccessible en mesure directe. De plus, $f_c$ ne dépend pas de la direction d'observation $\hat{u}_d$.

Localisation : le battement n'existe que si la particule est éclairée par les deux faisceaux à la fois. La mesure est donc localisée dans leur zone de recouvrement, de largeur voisine de $d$, où règne un réseau de franges d'interfrange $\lambda_e/(2\sin(\theta/2)) \approx 8\times10^{-6}$ m.

### Q10
#### Solution
Le photorécepteur ne suit le clignotement que si sa période $1/f_c$ dépasse le temps de réponse $\tau$ : il faut $f_c \leq 1/\tau \approx 2{,}3\times10^{8}$ Hz. Avec $f_c = 2\sin(\theta/2)\,|V_x|/\lambda_e$ (Q8), la condition s'écrit $|V_x| \leq V_{\max}$ :

$$\boxed{V_{\max} = \frac{\lambda_e}{2\tau\sin(\theta/2)}}$$

Application numérique :

$$V_{\max} = \frac{5{,}2\times10^{-7}}{2\times4{,}4\times10^{-9}\times\sin(1{,}8°)} \approx 1{,}9\times10^{3}\ \text{m/s}$$

$$\boxed{[ -V_{\max}, +V_{\max}] \approx [-2\times10^{3}, +2\times10^{3}]\ \text{m/s}}$$

### Q11
#### Solution
Le battement ne dépend que de $\vec{V}\cdot(\hat{u}_{e1}-\hat{u}_{e2})$ : une seule composante de $\vec{V}$ intervient (ici $V_x$, perpendiculaire à la bissectrice, dans le plan des faisceaux).

Pour accéder simultanément aux trois composantes : utiliser **trois paires de faisceaux** dont les vecteurs $(\hat{u}_{e1}-\hat{u}_{e2})$ forment une base (géométrie 3D, éventuellement à trois longueurs d'onde pour distinguer les voies) — c'est le principe de la LDV tridimensionnelle.

### Q12
#### Solution
$I(t)$ ne dépend que de $\cos(2\pi f_c t)$ avec $f_c = |f_{d1}-f_{d2}|$ : le cosinus étant pair, le signe de $f_{d1}-f_{d2}$, donc le signe de la composante mesurée de $\vec{V}$, est perdu. Remède : introduire un décalage de fréquence fixe entre les deux faisceaux (cellule de Bragg, Q13), qui rend la correspondance $V \leftrightarrow f_c$ bijective et signée.

### Q13
#### Solution
La cellule de Bragg ajoute $f_B$ à la fréquence du faisceau $F_1$, sans modifier sensiblement sa longueur d'onde (variation relative $f_B/f_e \sim 10^{-7}$). La relation (1) donne alors $f_{d1}$ augmentée de $f_B$, et $f_{d2}$ est inchangée :

$$\boxed{f_c' = \left|f_B + \frac{2\sin(\theta/2)}{\lambda_e}\,V_x\right|}$$

Pour mesurer $V_x$ **et son signe** sur $[-V_{\max}/2, +V_{\max}/2]$, la correspondance entre $V_x$ et $f_c'$ doit être bijective : la quantité sous la valeur absolue doit rester positive. Il faut aussi $f_c' \leq 1/\tau$ pour que le photorécepteur suive :

$$\begin{aligned}
f_B - \frac{\sin(\theta/2)}{\lambda_e}\,V_{\max} &\geq 0 \\
f_B + \frac{\sin(\theta/2)}{\lambda_e}\,V_{\max} &\leq \frac{1}{\tau}
\end{aligned}$$

D'après Q10, $\sin(\theta/2)\,V_{\max}/\lambda_e = 1/(2\tau)$ : les deux conditions s'écrivent $f_B \geq 1/(2\tau)$ et $f_B \leq 1/(2\tau)$. La fréquence optimale est donc :

$$\boxed{f_B = \frac{1}{2\tau} = \frac{1}{2\times4{,}4\times10^{-9}} \approx 1\times10^{8}\ \text{Hz}}$$

Analyse : $f_B \approx 1{,}1\times10^{2}$ MHz, soit la centaine de MHz annoncée comme réalisable ; le réglage est réaliste. La fréquence $f_c'$ décrit alors $[0, 1/\tau]$ et le signe de la vitesse se lit directement : $V_x > 0$ si $f_c' > f_B$.

Pour les vitesses usuelles (0,1 m/s ne décale la fréquence que de $10^{4}$ Hz), une fréquence $f_B$ bien plus faible suffirait.

## Partie II — Application à la mesure d'un profil de Poiseuille

### Q14
#### Solution
Avec la vitesse débitante $U = Q/(\pi R^2)$ et le diamètre $D = 2R$ :

$$\boxed{\mathrm{Re} = \frac{\mu\,U\,D}{\eta} = \frac{2\mu Q}{\pi\eta R}}$$

L'écoulement est laminaire si $\mathrm{Re} < \mathrm{Re}_c \approx 2300$ (on admet $\mathrm{Re}_c \sim 2\times10^{3}$ pour une conduite cylindrique).

### Q15
#### Solution
Le liquide est incompressible : $\mathrm{div}\,\vec{v} = 0$. Avec $\vec{v} = v(r,x)\,\hat{u}_x$, le formulaire donne $\mathrm{div}\,\vec{v} = \partial v/\partial x$, donc $\partial v/\partial x = 0$ : $v$ ne dépend que de $r$.

Équation différentielle. Système : le liquide contenu dans le cylindre d'axe $Ox$, de rayon $r < R$ et de longueur $L$. L'écoulement est stationnaire et chaque particule de fluide garde la vitesse $v(r)$ le long de sa trajectoire rectiligne : son accélération est nulle. La résultante des forces selon $\hat{u}_x$ est donc nulle.

Ces forces sont la résultante des forces de pression sur les deux bases, $(P_e - P_s)\,\pi r^2 = \Delta P\,\pi r^2$, et la force de viscosité exercée par le liquide extérieur sur la surface latérale, donnée par l'énoncé. Le poids, vertical, n'intervient pas.

$$\Delta P\,\pi r^2 + 2\pi\eta\,r L\,\frac{dv}{dr} = 0$$

$$\boxed{\frac{dv}{dr} = -\frac{\Delta P}{2\eta L}\,r}$$

Profil. On intègre avec la condition d'adhérence à la paroi, $v(R) = 0$ :

$$v(r) = \frac{\Delta P}{4\eta L}\left(R^2-r^2\right)$$

$$\boxed{v(r) = A\left[1-\left(\frac{r}{R}\right)^{2}\right]}$$

soit $q = 2$, avec :

$$\boxed{A = \frac{\Delta P\,R^2}{4\eta L}}$$

Débit. Par intégration sur la section :

$$Q = \int_0^R v(r)\,2\pi r\,dr = 2\pi A\left(\frac{R^2}{2}-\frac{R^2}{4}\right)$$

$$\boxed{Q = \frac{\pi R^2 A}{2}}$$

### Q16
#### Solution
Lecture de la figure 5. Les deux profils ont à peu près la même vitesse sur l'axe, $v_{\max} \approx 70$ mm/s. Celui de la solution 2 (croix) décroît régulièrement de l'axe vers la paroi, comme la parabole de Poiseuille : environ 65 mm/s à 4 mm de l'axe, 50 mm/s à 6 mm, 36 mm/s à 8 mm et 20 mm/s à 10 mm. Celui de la solution 1 (astérisques) est aplati : la vitesse reste voisine de 70 mm/s jusqu'à 6 mm de l'axe, puis chute près de la paroi (40 mm/s à 10 mm).

**L'écoulement de la solution 2 est donc celui qui correspond le plus à un écoulement laminaire.**

Débits. Pour la solution 2, la relation de Q15 s'applique avec $A = v_{\max}$ et $R = 1{,}3\times10^{-2}$ m :

$$Q_2 = \frac{\pi R^2 v_{\max}}{2} = \frac{\pi\times(1{,}3\times10^{-2})^2\times7{,}0\times10^{-2}}{2} \approx 1{,}9\times10^{-5}\ \text{m}^3\cdot\text{s}^{-1}$$

$$\boxed{Q_2 \approx 2\times10^{-5}\ \text{m}^3\cdot\text{s}^{-1}}$$

Pour la solution 1, le profil n'est pas parabolique et cette relation ne s'applique plus. Le débit est compris entre $\pi R^2 v_{\max}/2$ (parabole) et $\pi R^2 v_{\max}$ (profil uniforme), soit entre 2 et 4 fois $10^{-5}$ m³/s. L'intégration des points mesurés, $Q = \int_0^R v\,2\pi r\,dr$ par la méthode des trapèzes avec $v(R) = 0$, donne $2{,}4\times10^{-5}$ m³/s :

$$\boxed{Q_1 \approx 2\times10^{-5}\ \text{m}^3\cdot\text{s}^{-1}}$$

Nombres de Reynolds. On applique $\mathrm{Re} = 2\mu Q/(\pi\eta R)$ (Q14), avec pour l'eau $\mu_1 = 1{,}0\times10^{3}$ kg/m³, valeur usuelle que l'énoncé ne rappelle pas :

$$\begin{aligned}
\mathrm{Re}_1 &= \frac{2\times1{,}0\times10^{3}\times2{,}4\times10^{-5}}{\pi\times1{,}0\times10^{-3}\times1{,}3\times10^{-2}} \approx 1\times10^{3} \\
\mathrm{Re}_2 &= \frac{2\times1{,}2\times10^{3}\times1{,}9\times10^{-5}}{\pi\times5{,}5\times10^{-3}\times1{,}3\times10^{-2}} \approx 2\times10^{2}
\end{aligned}$$

$$\boxed{\mathrm{Re}_1 \approx 1\times10^{3} \quad\text{et}\quad \mathrm{Re}_2 \approx 2\times10^{2}}$$

Interprétation. $\mathrm{Re}_2$ est très inférieur à la valeur critique (environ $2\times10^{3}$) : l'écoulement de la solution sucrée est laminaire et son profil est bien la parabole de Poiseuille. $\mathrm{Re}_1$ est environ six fois plus grand, surtout parce que l'eau est 5,5 fois moins visqueuse, et il approche la valeur critique. L'écoulement de l'eau n'est plus un écoulement de Poiseuille établi : son profil s'aplatit au centre, comme dans un écoulement turbulent.

## Partie III — Application à l'étude d'ondes acoustiques

### Q17
#### Solution
L'onde sonore est une petite perturbation de l'état de repos : $P = P_0 + p_1$, $\mu = \mu_0 + \mu_1$ et $\vec{v} = v_1\hat{u}_x$, avec $|p_1| \ll P_0$, $|\mu_1| \ll \mu_0$ et $|v_1| \ll c$.

**L'approximation acoustique** consiste à ne garder, dans les équations, que les termes du premier ordre en ces perturbations (linéarisation). Le fluide est parfait et son évolution isentropique. Les trois équations locales linéarisées à une dimension sont l'équation d'Euler, la conservation de la masse et la relation isentropique :

$$\mu_0\frac{\partial v_1}{\partial t} = -\frac{\partial p_1}{\partial x}$$

$$\frac{\partial \mu_1}{\partial t} + \mu_0\frac{\partial v_1}{\partial x} = 0$$

$$\mu_1 = \mu_0\,\chi_S\,p_1$$

On dérive la conservation de la masse par rapport à $t$, on y remplace $\mu_1$ par $\mu_0\chi_S\,p_1$, puis on élimine $v_1$ avec l'équation d'Euler dérivée par rapport à $x$ :

$$\mu_0\chi_S\,\frac{\partial^2 p_1}{\partial t^2} - \frac{\partial^2 p_1}{\partial x^2} = 0$$

soit, avec la célérité $c = 1/\sqrt{\mu_0\chi_S}$ :

$$\boxed{\frac{\partial^2 p_1}{\partial t^2} = c^2\frac{\partial^2 p_1}{\partial x^2}}$$

### Q18
#### Solution
Pour un gaz parfait en évolution isentropique, la loi de Laplace s'écrit $P\mu^{-\gamma} = \text{cste}$. En différentiant, $dP/P = \gamma\,d\mu/\mu$, d'où au voisinage du repos :

$$\chi_S = \frac{1}{\mu}\left(\frac{\partial\mu}{\partial P}\right)_S = \frac{1}{\gamma P_0}$$

Avec Q17 et l'équation d'état $P_0 = \mu_0 R T_0/M$ :

$$c^2 = \frac{1}{\mu_0\chi_S} = \frac{\gamma P_0}{\mu_0}$$

$$\boxed{c = \sqrt{\frac{\gamma R T_0}{M}}}$$

La célérité dépend bien de la masse molaire $M$ du gaz : à température donnée, le son est d'autant plus rapide que le gaz est léger. Application numérique avec $T_0 = 293$ K et $M = 29\times10^{-3}$ kg/mol :

$$c = \sqrt{\frac{1{,}4\times8{,}3\times293}{0{,}029}} \approx 3{,}4\times10^{2}\ \text{m/s}$$

$$\boxed{c \approx 3\times10^{2}\ \text{m/s}}$$

On conserve $c \approx 3{,}4\times10^{2}$ m/s dans les calculs intermédiaires de la suite.

### Q19
#### Solution
Pour une OPPM, $p_1 = p_a\cos(\omega t - kx)$ et $v_1 = v_a\cos(\omega t - kx)$. L'équation d'Euler linéarisée donne $\mu_0\omega v_a = k p_a$, avec $\omega/k = c$ :

$$\boxed{Z_a = \frac{p_a}{v_a} = \mu_0 c}$$

L'intensité moyenne vaut $I = \langle p_1 v_1\rangle = p_a v_a/2 = Z_a v_m^2/2$ ($v_m = v_a$ amplitude de la vitesse). Le niveau en décibels est $I_{dB} = 10\log_{10}(I/I_0)$, donc :

$$\boxed{I_{dB} = 10\log_{10}\left(\frac{Z_a v_m^2}{2I_0}\right)}$$

Application numérique : $I_{dB} = 120$ dB donne $I = I_0\times10^{12} = 1$ W/m$^2$ ; avec $Z_a = \mu_0 c \approx 1{,}2\times3{,}4\times10^{2} \approx 4{,}1\times10^{2}$ kg·m$^{-2}$·s$^{-1}$ :

$$v_m = \sqrt{\frac{2I_0\,10^{I_{dB}/10}}{Z_a}} = \sqrt{\frac{2}{4{,}1\times10^{2}}} \approx 7\times10^{-2}\ \text{m/s}$$

$$\boxed{v_m \approx 7\times10^{-2}\ \text{m/s}}$$

Le vélocimètre laser peut-il accéder à de telles valeurs ? **Oui** : $7\times10^{-2}$ m/s est très inférieur à $V_{\max} \approx 2\times10^{3}$ m/s (Q10), et la fréquence de battement correspondante $f_c = 2\sin(\theta/2)v_m/\lambda_e \approx 8\times10^{3}$ Hz est très inférieure à $1/\tau \approx 2\times10^{8}$ Hz. La vitesse acoustique étant alternative, la cellule de Bragg (Q13) reste nécessaire pour en suivre le signe.

### Q20
#### Solution
Le guide est invariant par translation selon $Ox$ et $Oy$, et la source impose la pulsation $\omega$.

On cherche donc un **mode propre** : une solution indépendante de $y$, harmonique en temps et progressive selon $Ox$, de la forme $p_1(M,t) = p(z)\cos(\omega t - kx + \varphi)$. Son amplitude $p(z)$ dépend de $z$ à cause des conditions aux limites sur les plaques.

Physiquement, c'est une onde guidée : progressive dans le sens des $x$ croissants ($k>0$), de vitesse de phase $\omega/k$, et stationnaire selon $Oz$. Elle n'est pas plane dès que $p(z)$ n'est pas uniforme : elle résulte de la superposition de deux ondes planes qui se réfléchissent en zigzag sur les plaques.

### Q21
#### Solution
L'équation de d'Alembert $\partial^2 p_1/\partial t^2 = c^2\Delta p_1$ (invariance selon $y$) donne, en injectant $p_1 = p(z)\cos(\omega t - kx + \varphi)$ :

$$p''(z) + \left(\frac{\omega^2}{c^2} - k^2\right)p(z) = 0$$

Les conditions aux limites de l'énoncé imposent $p'(0) = p'(a) = 0$ : la vitesse normale est nulle sur les parois rigides (équation d'Euler linéarisée selon $Oz$). On note $\kappa = \omega^2/c^2 - k^2$ et on discute selon son signe.

- Si $\kappa < 0$ : $p(z) = A\,\mathrm{ch}(qz) + B\,\mathrm{sh}(qz)$ avec $q = \sqrt{-\kappa}$. La première condition impose $B = 0$, la seconde $A = 0$ : pas de solution non nulle.
- Si $\kappa = 0$ : $p(z) = Az + B$, et $p' = 0$ impose $A = 0$. Le profil est uniforme.
- Si $\kappa = k_z^2 > 0$ : $p(z) = A\cos(k_z z) + B\sin(k_z z)$. La première condition impose $B=0$, la seconde $\sin(k_z a) = 0$, soit $k_z = n\pi/a$ avec $n$ entier non nul.

Les deux derniers cas se regroupent :

$$\boxed{p_n(z) = A_n\cos\left(\frac{n\pi z}{a}\right), \quad n\in\mathbb{N}}$$

Le **mode fondamental est $n=0$**. Contrairement au cas d'une corde fixée à ses deux extrémités, cet entier donne ici une solution non nulle, $p_0(z) = A_0$, compatible avec les conditions aux limites.

À $k$ fixé, la pulsation $\omega_n = c\sqrt{k^2 + (n\pi/a)^2}$ croît avec $n$ : le mode $n=0$ est celui de plus basse fréquence, et le seul dont la pulsation de coupure est nulle (Q22). C'est une onde plane progressive, uniforme dans la section du guide, qui se propage à toute fréquence comme en espace libre.

### Q22
#### Solution
La relation de dispersion s'obtient avec $k_z = n\pi/a$ : $k^2 = \omega^2/c^2 - (n\pi/a)^2$, soit :

$$\boxed{k^2 = \frac{\omega^2 - \omega_{c,n}^2}{c^2}}$$

avec :

$$\boxed{\omega_{c,n} = \frac{n\pi c}{a}}$$

Le mode $n>0$ se propage ($k$ réel) seulement si $\omega > \omega_{c,n}$ : il existe bien une **pulsation de coupure** $\omega_{c,n}$. En dessous, $k$ est imaginaire pur et l'onde est évanescente.

Au-dessus de la coupure, la vitesse de phase vaut $\omega/k$. La vitesse de groupe s'obtient en différentiant la relation de dispersion : $2k\,dk = 2\omega\,d\omega/c^2$, soit $d\omega/dk = c^2k/\omega$.

$$\boxed{v_\varphi = \frac{\omega}{k} = \frac{c}{\sqrt{1-(\omega_{c,n}/\omega)^2}}}$$

$$\boxed{v_g = \frac{d\omega}{dk} = c\sqrt{1-(\omega_{c,n}/\omega)^2}}$$

Commentaire : pour $n>0$, la propagation est dispersive. $v_\varphi \geq c$ (la vitesse de phase ne transporte ni énergie ni information) et $v_g \leq c$, avec $v_\varphi v_g = c^2$. Le mode $n=0$, de coupure nulle, n'est pas dispersif : $v_\varphi = v_g = c$.

À la coupure, $v_g \to 0$ et $v_\varphi \to\infty$ (le mode ne transporte plus d'énergie) ; quand $\omega \gg \omega_{c,n}$, $v_\varphi$ et $v_g$ tendent vers $c$ (retour à l'onde plane libre).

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
Durée des salves : $\tau_s = 4/f = 1{,}0\times10^{-4}$ s. Chaque mode se propage en paquet d'ondes à sa vitesse de groupe (Q22), $v_{g,nm} = c\sqrt{1-(\mu_{nm}c/(a\omega))^2}$, avec $a\omega/c \approx 4{,}0$ (Q24). Le paquet du mode $(n,m)$ met la durée $L/v_{g,nm}$ pour parcourir le tuyau de longueur $L$ :

| Mode | $\mu_{nm}$ | $v_g$ (m/s) |
|---|---|---|
| $(0,1)$ | 0 | $3{,}4\times10^{2}$ |
| $(1,1)$ | 1,8 | $3{,}1\times10^{2}$ |
| $(2,1)$ | 3,1 | $2{,}2\times10^{2}$ |
| $(0,2)$ | 3,8 | $1{,}1\times10^{2}$ |

Pour résoudre tous les modes en sortie, deux paquets qui se suivent doivent arriver séparés de plus de la durée d'une salve. La condition la plus sévère concerne les deux modes les plus rapides, $(0,1)$ et $(1,1)$, de vitesses de groupe voisines : $v_{g,01} = c \approx 343$ m/s et $v_{g,11} \approx 307$ m/s.

$$L\left(\frac{1}{v_{g,11}}-\frac{1}{v_{g,01}}\right) > \tau_s$$

$$L > \frac{\tau_s}{\frac{1}{v_{g,11}}-\frac{1}{v_{g,01}}} = \frac{1{,}0\times10^{-4}}{\frac{1}{307}-\frac{1}{343}} \approx 0{,}3\ \text{m}$$

$$\boxed{L \gtrsim 3\times10^{-1}\ \text{m}}$$

Un tuyau d'une trentaine de centimètres convient. Comparer seulement le mode le plus lent au plus rapide donnerait 2 cm, mais les paquets $(0,1)$ et $(1,1)$ se recouvriraient encore.

### Q26
#### Solution
Sur la figure 7, $e_1$ et $e_2$ sont reliées à l'entrée inverseuse par $R_1$ et $R_2$, la résistance $R$ relie cette entrée à la sortie et l'entrée non inverseuse est à la masse. L'ALI est idéal et la rétroaction sur l'entrée inverseuse assure un régime linéaire : $V_- = V_+ = 0$, et les courants d'entrée sont nuls. La loi des nœuds à l'entrée inverseuse s'écrit :

$$\frac{e_1}{R_1} + \frac{e_2}{R_2} + \frac{s_1}{R} = 0$$

$$\boxed{s_1 = -R\left(\frac{e_1}{R_1}+\frac{e_2}{R_2}\right)}$$

C'est un sommateur inverseur. Pour obtenir $s = -s_1$, on le fait suivre d'un amplificateur inverseur à deux résistances égales : la tension $s_1$ est appliquée, à travers une résistance $R'$, à l'entrée inverseuse d'un second ALI ; une résistance identique relie cette entrée à la sortie $s$ ; l'entrée non inverseuse est à la masse. La loi des nœuds donne $s_1/R' + s/R' = 0$ :

$$\boxed{s = -s_1 = R\left(\frac{e_1}{R_1}+\frac{e_2}{R_2}\right)}$$

### Q27
#### Solution
Avec $R = R_1 = R_2$, Q26 donne $s_1 = -(e_1+e_2)$, et l'étage inverseur fournit $s = -s_1$ :

$$\boxed{s(t) = e_1(t) + e_2(t)}$$

La tension $e_1$ est une sinusoïde d'amplitude 4 V (8 V crête à crête) et de période $T_1 = 25$ µs. La tension $e_2$ est un créneau de niveaux $\pm 6$ V (12 V crête à crête, valeur moyenne supposée nulle) et de période $T_2 = 200$ µs.

La durée de 400 µs couvre deux périodes du créneau et seize périodes de la sinusoïde. On choisit l'origine des temps sur un front montant de $e_2$, la sinusoïde passant alors par zéro en croissant :

| Intervalle | $e_2$ | $s(t)$ | Maxima | Minima |
|---|---|---|---|---|
| de 0 à 100 µs | $+6$ V | $6 + 4\sin(2\pi f_1 t)$ | $+10$ V | $+2$ V |
| de 100 à 200 µs | $-6$ V | $-6 + 4\sin(2\pi f_1 t)$ | $-2$ V | $-10$ V |

Allure : quatre périodes de sinusoïde autour de $+6$ V, puis quatre autour de $-6$ V ; ce motif de 200 µs est tracé deux fois. Points remarquables : sauts de 12 V aux instants 0, 100, 200, 300 et 400 µs ; maxima aux instants $6{,}25 + 25n$ µs et minima aux instants $18{,}75 + 25n$ µs ($n$ entier) ; valeur $\pm 6$ V tous les 12,5 µs.

Aucune saturation : $|s| \leq 10$ V, inférieur à $V_{sat} = 15$ V (de même pour $s_1$).

### Q28
#### Solution
Avec une alimentation 0/15 V, les saturations sont 0 V et +15 V. Lorsque $e_2 = -6$ V, $s = e_1 - 6 \in [-10,-2]$ V : la sortie est écrêtée à **0 V**. Lorsque $e_2 = +6$ V, $s = e_1 + 6 \in [2,10]$ V : la sinusoïde passe. L'allure est donc modifiée en **salves** : des trains de sinusoïdes à 40 kHz (amplitude 4 V, 4 périodes par salve, durée $10^{-4}$ s) répétés à 5 kHz, séparés par des plateaux à 0 V. L'objectif d'un générateur de salves semble **atteint**, à ceci près que chaque salve est portée par un palier de 6 V : elle oscille entre 2 V et 10 V.

Remarque : si l'étage sommateur est lui aussi alimenté entre 0 V et 15 V, c'est $s_1 = -(e_1+e_2)$ qui est écrêtée. Les salves s'observent alors directement sur $s_1$, pendant les demi-périodes où $e_2 = -6$ V.

### Q29
#### Solution
La vitesse limite de balayage (*slew rate*) du LM741 vaut $SR = 0{,}5$ V/µs $= 5\times10^{5}$ V/s : la pente de la tension de sortie ne peut pas dépasser cette valeur. Or la composante à 40 kHz d'amplitude 4 V exige une pente maximale $A\omega = 4\times2\pi\times4\times10^{4} \approx 1\times10^{6}$ V/s $> SR$, et un front de 12 V demande au moins 24 µs, soit presque une période de $e_1$.

La sortie ne suit donc pas les portions les plus raides : la sinusoïde est déformée en signal quasi triangulaire et les fronts deviennent des rampes. **Le signal est déformé.**

Sans changer de composant, on minimise ce défaut en réduisant l'amplitude de $e_1$ pour que $A\omega \leq SR$, soit $A \leq SR/(2\pi f_1) \approx 2$ V (4 V crête à crête au lieu de 8 V), et celle de $e_2$ dans le même rapport ; on peut aussi réduire le gain du montage en diminuant $R$.

### Q30
#### Solution
On forme le nombre de Reynolds de la particule dans l'écoulement relatif : $\mathrm{Re}_p = \mu_0\,|\vec{v}_f-\vec{v}_p|\,d_p/\eta_f$. Avec $|\vec{v}_f-\vec{v}_p| \sim 0{,}1$ m/s, $d_p = 10^{-6}$ m, $\mu_0 = 1{,}2$ kg/m$^3$, $\eta_f = 1{,}8\times10^{-5}$ Pa·s :

$$\mathrm{Re}_p \approx \frac{1{,}2\times0{,}1\times10^{-6}}{1{,}8\times10^{-5}} \approx 7\times10^{-3} \ll 1$$

L'écoulement autour de la sphère est rampant (régime de Stokes) : la traînée est proportionnelle à la vitesse relative, avec le coefficient $6\pi\eta_f r_p$ pour une sphère de rayon $r_p = d_p/2$. D'où la force de frottement visqueux :

$$\boxed{\vec{F} = 3\pi d_p\,\eta_f\,(\vec{v}_f-\vec{v}_p)}$$

### Q31
#### Solution
PFD sur la particule (masse $m_p = \mu_p\pi d_p^3/6$), soumise à la seule force de Stokes :

$$m_p\frac{d\vec{v}_p}{dt} = 3\pi d_p\eta_f(\vec{v}_f-\vec{v}_p)$$

En régime harmonique de fréquence $f$ (notations complexes) :

$$i\omega m_p\tilde{v}_p = 3\pi d_p\eta_f(\tilde{v}_f-\tilde{v}_p)$$

$$\boxed{\frac{\tilde{v}_p}{\tilde{v}_f} = \frac{1}{1+i\,f/f_0}}$$

avec $f_0 = \dfrac{3\pi d_p\eta_f}{2\pi m_p} = \dfrac{9\eta_f}{\pi\mu_p d_p^2}$. Application numérique :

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

- **Effet Doppler (Q1–Q3)** : $f_p = f_e(1-\hat{u}_e\cdot\vec{V}/c_0)$, puis $f_d \simeq f_e + (\hat{u}_d-\hat{u}_e)\cdot\vec{V}/\lambda_e$. L'écart relatif, de l'ordre de $10^{-9}$, impose une mesure par battement.
- **Optiques (Q4–Q6)** : système afocal, $d_0' = d_0 f_2'/f_1'$, encombrement $f_1'(d_0+d_0')/d_0$, réduit avec une première lentille divergente. Prisme diviseur : $d_0'' = d_0'/2$, différence de marche nulle par symétrie, $g(n_p) = \sqrt{2n_p^2-1}$, faisceaux séparés si $b > d_0'\,g/(2(g-1))$.
- **Battement (Q7–Q9)** : $f_{d1}-f_{d2} = 2\sin(\theta/2)V_x/\lambda_e$, $I(t) = 2\Lambda[1+\cos(\beta t)]$ avec $\Lambda = KE_0^2$, et $f_c = 2\sin(\theta/2)|V_x|/\lambda_e \approx 1\times10^{4}$ Hz pour 10 cm/s.
- **Limites et cellule de Bragg (Q10–Q13)** : $V_{\max} = \lambda_e/(2\tau\sin(\theta/2)) \approx 2\times10^{3}$ m/s ; une seule composante mesurée, signe perdu ; $f_c' = |f_B + 2\sin(\theta/2)V_x/\lambda_e|$ et $f_B = 1/(2\tau) \approx 1\times10^{8}$ Hz.
- **Poiseuille (Q14–Q15)** : $\mathrm{Re} = 2\mu Q/(\pi\eta R)$, laminaire en dessous de $2\times10^{3}$ environ ; $v(r) = A(1-r^2/R^2)$ avec $A = \Delta P R^2/(4\eta L)$ ; $Q = \pi R^2 A/2$.
- **Figure 5 (Q16)** : la solution 2, de profil parabolique, est la plus laminaire ; $Q \approx 2\times10^{-5}$ m³/s pour les deux solutions, $\mathrm{Re}_2 \approx 2\times10^{2}$ et $\mathrm{Re}_1 \approx 1\times10^{3}$ (profil aplati).
- **Acoustique libre (Q17–Q19)** : $c = 1/\sqrt{\mu_0\chi_S} = \sqrt{\gamma RT_0/M} \approx 3\times10^{2}$ m/s ; $Z_a = \mu_0 c$ ; $I_{dB} = 10\log_{10}(Z_a v_m^2/(2I_0))$ ; $v_m \approx 7\times10^{-2}$ m/s à 120 dB, accessible au vélocimètre.
- **Guide plan (Q20–Q23)** : $p_n(z) = A_n\cos(n\pi z/a)$, $\omega_{c,n} = n\pi c/a$, $v_\varphi v_g = c^2$ ; mode fondamental seul si $a < \lambda/2 \approx 4\times10^{-3}$ m à 40 kHz.
- **Guide circulaire (Q24–Q25)** : pour un diamètre de 11 mm, modes $(0,1)$, $(1,1)$, $(2,1)$, $(0,2)$ ; salves de 4 périodes résolues si $L \gtrsim 0{,}3$ m.
- **Production des salves (Q26–Q29)** : $s_1 = -R(e_1/R_1+e_2/R_2)$, puis $s = -s_1 = e_1+e_2$ ; l'alimentation 0/15 V écrête les alternances négatives et produit des salves de 4 périodes ; la vitesse de balayage impose $A \lesssim 2$ V à 40 kHz.
- **Ensemencement (Q30–Q32)** : $\mathrm{Re}_p \ll 1$ (Stokes) ; $\tilde{v}_p/\tilde{v}_f = 1/(1+if/f_0)$ avec $f_0 = 9\eta_f/(\pi\mu_p d_p^2) \approx 5\times10^{4}$ Hz ; erreur inférieure à 1 % sous $7\times10^{3}$ Hz, d'environ 20 % à 40 kHz.
