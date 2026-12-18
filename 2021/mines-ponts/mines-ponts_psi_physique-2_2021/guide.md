# Mines-Ponts PSI — Physique 2 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 18/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c6ec41c96d85205de0bfbe888b2244a0cd965500#diff-ec55b50acf7256fbf4e5f3f4853f40614db0d41b26691149973ab7f0a6b52ee7) |

## Présentation du sujet

Épreuve de Physique II du concours Mines-Ponts, filière PSI, session 2021 : **4 heures**, calculatrice et tout dispositif électronique interdits, énoncé de 8 pages. Le sujet, « Vélocimétrie laser Doppler », comporte **32 questions** réparties en trois parties que l'énoncé annonce largement indépendantes — on peut donc panacher selon le temps restant :

- **Partie I — Principe de la vélocimétrie laser (Q1 à Q13)** : effet Doppler à un faisceau (Q1–Q3), élargisseur et diviseur de faisceau (Q4–Q6), étude du battement entre les deux ondes diffusées par une particule (Q7–Q9), limite de réponse du photorécepteur (Q10), composante mesurée et signe (Q11–Q12), cellule de Bragg (Q13). Notions : Doppler, optique géométrique (télescope afocal, réfraction de Snell), interférences, détection photoélectrique.
- **Partie II — Application à la mesure d'un profil de Poiseuille (Q14 à Q16)** : nombre de Reynolds, écoulement laminaire d'un fluide visqueux dans une conduite cylindrique, profil parabolique, débit, comparaison de deux solutions expérimentales. Notions : mécanique des fluides visqueux, équation de Navier-Stokes stationnaire.
- **Partie III — Application à l'étude d'ondes acoustiques (Q17 à Q32)** : approximation acoustique et célérité (Q17–Q18), impédance acoustique et niveau en décibels (Q19), guide d'onde plan : modes propres, dispersion, vitesses (Q20–Q23), guide circulaire et salves résolues (Q24–Q25), production des salves par ALI (Q26–Q29), particules d'ensemencement (Q30–Q32). Notions : acoustique linéaire, ondes guidées, ALI (linéaire/saturation/slew rate), dynamique d'une particule traceuse.

**Gestion du temps** : 4 h pour 32 questions, soit environ 7 minutes par question — les questions de calcul direct (Q3, Q9, Q10, Q13, Q14, Q18, Q19, Q23, Q24, Q31, Q32) rapportent vite. **Questions à ne pas manquer** : Q1–Q3 (Doppler, cours), Q7–Q8 (battement, cœur du sujet), Q15 (Poiseuille), Q21–Q22 (modes et dispersion), Q31–Q32 (filtre passe-bas de la particule). **Attention** : toutes les applications numériques se donnent avec **un seul chiffre significatif**.

## Partie I — Principe de la vélocimétrie laser

Cette partie fait d'abord établir l'effet Doppler aller-retour subi par la lumière diffusée par une particule mobile (Q1–Q3), puis décrit les optiques de mise en forme (élargisseur, diviseur, Q4–Q6), enfin exploite le **battement** entre les deux ondes diffusées pour mesurer une composante de vitesse (Q7–Q13).

**Rappels de cours.** Effet Doppler non relativiste : émetteur fixe, observateur mobile de vitesse $\vec{w}$, onde se propageant selon $\vec{u}$ : $f_{\rm obs} = f_{\rm em}(1 - \vec{u}\cdot\vec{w}/c_0)$ (fréquence plus basse si l'observateur fuit l'onde). Télescope afocal de Kepler : deux convergentes de focales $f_1', f_2'$ séparées de $f_1'+f_2'$, grandissement $f_2'/f_1'$ ; lunette de Galilée : première lentille divergente, séparation $f_2'-|f_1'|$. Deux ondes de même polarisation et de fréquences voisines interfèrent avec un battement à la fréquence différence. Un photorécepteur de temps de réponse $\tau$ ne suit que les fréquences $\lesssim 1/\tau$. Une cellule de Bragg (réseau acousto-optique) décale la fréquence d'un faisceau de $+f_B$.

### Q1
> [!INDICATION]
> Sur la figure 2, pendant la durée $\Delta t = 1/f_p$, le front $\Pi_2$ doit rattraper la particule : écrire la distance parcourue par l'onde en fonction de celle parcourue par la particule (projetée sur $\hat{u}_e$) et de $\lambda_e$.

> [!INDICATION]
> Diviser par $\Delta t$ et utiliser $\lambda_e = c_0/f_e$ pour éliminer $\lambda_e$.

#### Solution
Pendant $\Delta t = 1/f_p$, un front d'onde parcourt $c_0\Delta t$ ; la particule parcourt $(\vec{V}\cdot\hat{u}_e)\,\Delta t$ en projection sur la direction du faisceau.

Sur la figure 2, la particule est sur le front $\Pi_1$ à l'instant $t$ et le front $\Pi_2$ la suit à la distance $\lambda_e$. À l'instant $t+\Delta t$, ce front, noté alors $\Pi_2'$, l'a rejointe : il a parcouru une longueur d'onde, plus l'avance prise par la particule.

$$\boxed{c_0\,\Delta t = \lambda_e + (\vec{V}\cdot\hat{u}_e)\,\Delta t}$$

En divisant par $\Delta t$ : $c_0 = \lambda_e f_p + \vec{V}\cdot\hat{u}_e$, d'où, avec $\lambda_e = c_0/f_e$ :

$$\boxed{f_p = f_e\left(1 - \frac{\hat{u}_e\cdot\vec{V}}{c_0}\right)}$$

Si la particule fuit l'onde ($\hat{u}_e\cdot\vec{V}>0$), elle reçoit une fréquence plus basse : c'est cohérent.

> [!METHODE]
> Doppler « émetteur fixe, observateur mobile » : la fréquence reçue est $f_{\rm em}(1-\vec{u}\cdot\vec{V}_{\rm obs}/c_0)$ ; le signe se contrôle sur un cas limite (approche/éloignement).

### Q2
> [!INDICATION]
> Dans le référentiel $R'$ de la particule, qui est fixe et qui reçoit la fréquence $f_p$ ? À quelle fréquence y réémet-elle (diffusion élastique) ? Quelle est la vitesse du récepteur dans $R'$ ?

> [!INDICATION]
> Appliquer la formule de Q1 avec la vitesse de l'observateur remplacée par $-\vec{V}$ et la direction de propagation $\hat{u}_d$.

#### Solution
Dans $R'$, la particule est l'émetteur fixe et réémet à $f_p$ (dans son référentiel, la diffusion est élastique) ; le récepteur, fixe dans $R$, a pour vitesse $-\vec{V}$ dans $R'$.

Ce référentiel est galiléen si $\vec{V}$ est constante, et la lumière s'y propage aussi à $c_0$ : la formule de Q1 s'applique telle quelle (les termes en $V^2/c_0^2$ sont négligeables) :

$$\boxed{f_d = f_p\left(1 + \frac{\hat{u}_d\cdot\vec{V}}{c_0}\right)}$$

> [!PIEGE]
> Ne pas remettre un signe moins : dans $R'$ c'est l'observateur qui bouge à $-\vec{V}$, pas l'émetteur.

### Q3
> [!INDICATION]
> Multiplier les deux formules et développer au premier ordre en $V/c_0$ ; faire apparaître $1/\lambda_e = f_e/c_0$.

> [!INDICATION]
> Pour l'analyse numérique : majorer $|(\hat{u}_d-\hat{u}_e)\cdot\vec{V}|$ par $2\|\vec{V}\|$, puis évaluer l'écart relatif avec $\|\vec{V}\| = 0{,}1$ m/s.

#### Solution
$$f_d = f_e\left(1 - \frac{\hat{u}_e\cdot\vec{V}}{c_0}\right)\left(1 + \frac{\hat{u}_d\cdot\vec{V}}{c_0}\right) \simeq f_e\left[1 + \frac{(\hat{u}_d-\hat{u}_e)\cdot\vec{V}}{c_0}\right]$$

$$\boxed{f_d \simeq f_e + \frac{(\hat{u}_d-\hat{u}_e)\cdot\vec{V}}{\lambda_e}}$$

Numériquement, $f_e = c_0/\lambda_e \approx 5{,}8\times10^{14}$ Hz et

$$\frac{|f_d-f_e|}{f_e} \leq \frac{2\times0{,}1}{3{,}0\times10^{8}} \approx 7\times10^{-10}$$

L'écart relatif est de l'ordre de $10^{-9}$ : mesurer directement la fréquence optique exigerait dix chiffres significatifs sur $\sim6\times10^{14}$ Hz, ce qui est hors de portée. D'où l'idée de mesurer un **battement** entre deux voies (partie I.B).

### Q4
> [!INDICATION]
> Un élargisseur de faisceau afocal est un télescope : quelles sont les positions des foyers de $L_1$ et $L_2$ ? Quel est le grandissement en fonction des focales ?

> [!INDICATION]
> L'encombrement est la distance entre les deux lentilles. Pour le réduire à $d_0'$ fixée, penser à une lunette de Galilée (première lentille divergente) : quelle devient la séparation ?

#### Solution
Système afocal : les deux lentilles de la figure 3-a sont convergentes, et le foyer image $F_1'$ de $L_1$ est confondu avec le foyer objet $F_2$ de $L_2$. Elles sont donc distantes de $f_1'+f_2'$.

Sur le schéma, les rayons extrêmes arrivent aux hauteurs $\pm d_0/2$, se croisent au foyer commun et ressortent parallèles à l'axe aux hauteurs $\mp d_0'/2$. Le théorème de Thalès donne :

$$\boxed{d_0' = d_0\,\frac{f_2'}{f_1'}}$$

Encombrement : $L = f_1'+f_2'$, soit

$$\boxed{L = f_1'\,\frac{d_0+d_0'}{d_0}}$$

Avec $L_1$ **divergente** (focale $-|f_1'|$, lunette de Galilée), on a $d_0'/d_0 = f_2'/|f_1'|$ et la séparation devient $f_2'-|f_1'|$ :

$$\boxed{L' = |f_1'|\left(\frac{d_0'}{d_0}-1\right)}$$

Comme $d_0'/d_0 > 1$ : $L' < |f_1'|(d_0'/d_0+1) = L$, l'encombrement est bien réduit sans changer $d_0'$.

### Q5
> [!INDICATION]
> Aucune face n'est semi-réfléchissante : c'est l'arête d'entrée qui coupe le faisceau en deux. Suivre séparément la moitié supérieure et la moitié inférieure : par quelle face chacune entre-t-elle, et par quelle face ressort-elle ?

> [!INDICATION]
> Les faces d'entrée et de sortie d'un même demi-faisceau sont parallèles : que fait une lame à faces parallèles à un faisceau ? Pour la différence de marche, exploiter la symétrie du montage ; pour l'autre dispositif, penser à la séparatrice d'un interféromètre.

#### Solution
Schéma (figure 3-b complétée). Le prisme est un carré de verre d'indice $n_p$ posé sur la pointe : sa diagonale horizontale, de longueur $2b$, est portée par l'axe optique, et les demi-angles aux sommets haut et bas valent $\alpha = \pi/4$. Le faisceau incident, de largeur $d_0'$ et centré sur l'axe, arrive sur l'arête de gauche, qui le coupe en deux moitiés.

La moitié supérieure entre par la face supérieure gauche sous l'incidence $\pi/4$. Elle se réfracte en se rapprochant de la normale, donc en descendant vers l'axe, le traverse, puis sort par la face inférieure droite. Cette face est parallèle à la face d'entrée : comme pour une lame à faces parallèles, le faisceau émergent est parallèle au faisceau incident, simplement translaté vers le bas.

Par symétrie, la moitié inférieure ressort par la face supérieure droite, translatée vers le haut. Les deux demi-faisceaux se croisent dans le prisme et émergent parallèles à l'axe, de part et d'autre de celui-ci ; $D$ est la distance entre leurs axes. La translation conserve la largeur de chaque demi-faisceau :

$$\boxed{d_0'' = \frac{d_0'}{2}}$$

Le diviseur est **à différence de marche nulle** parce que le dispositif est symétrique par rapport au plan horizontal contenant l'axe optique : deux rayons symétriques parcourent les mêmes longueurs dans l'air et dans le verre. Les deux faisceaux émergents restent en phase, ce qui donnera des interférences contrastées dans la zone de mesure.

Autre dispositif : une **lame semi-réfléchissante** inclinée à 45° (division d'amplitude), suivie d'un miroir qui rend les deux faisceaux parallèles. Il n'est pas à différence de marche nulle : seul le faisceau transmis traverse le verre de la lame, et les deux trajets n'ont pas la même longueur. Il faut compenser cet écart, comme dans l'interféromètre de Michelson (lame compensatrice, réglage des bras).

### Q6
> [!INDICATION]
> Loi de Snell sur la face inclinée à $\alpha=\pi/4$ : exprimer $\tan r$ en fonction de $n_p$ seul (éliminer les sinus/cosinus avec $\sin^2+\cos^2=1$).

> [!INDICATION]
> À la limite de non-recouvrement, le rayon le plus haut du faisceau ressort exactement sur l'axe, par l'arête de sortie. Écrire la pente de ce rayon dans le prisme de deux façons : avec l'angle $\pi/4 - r$, et avec les longueurs $b$ et $d_0'$.

#### Solution
Avec $n_a = 1$, la loi de Descartes sur la face d'entrée (incidence $\pi/4$) donne $\sin r = 1/(n_p\sqrt{2})$, d'où $\tan r = 1/\sqrt{2n_p^2-1}$. On pose, de sorte que $\tan r = 1/g$ :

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

> [!PIEGE]
> Ne pas inverser le rapport : $g > 1$ donc $g/(g-1) > 1$, et un prisme à peine plus large que le faisceau ne suffit pas. Plus $b$ est grand, plus la translation $\delta$ est grande et plus les faisceaux sont écartés.

### Q7
> [!INDICATION]
> Appliquer (1) aux deux faisceaux F1 et F2, puis faire la différence : que reste-t-il des termes en $\hat{u}_d$ ?

> [!INDICATION]
> Exprimer $\hat{u}_{e2}-\hat{u}_{e1}$ avec l'angle $\theta$ entre les deux faisceaux (géométrie symétrique de la figure 4) et projeter sur la base cartésienne.

#### Solution
D'après (1) : $f_{di} = f_e + (\hat{u}_d-\hat{u}_{ei})\cdot\vec{V}/\lambda_e$. En faisant la différence, le terme en $\hat{u}_d$ disparaît :

$$f_{d1}-f_{d2} = \frac{(\hat{u}_{e2}-\hat{u}_{e1})\cdot\vec{V}}{\lambda_e}$$

Sur la figure 4, les deux faisceaux sont dans le plan $(Ox, Oz)$ et font chacun l'angle $\theta/2$ avec l'axe $Oz$, de part et d'autre de celui-ci :

$$\begin{aligned}
\hat{u}_{e1} &= \cos(\theta/2)\,\hat{u}_z - \sin(\theta/2)\,\hat{u}_x \\
\hat{u}_{e2} &= \cos(\theta/2)\,\hat{u}_z + \sin(\theta/2)\,\hat{u}_x
\end{aligned}$$

Donc $\hat{u}_{e2}-\hat{u}_{e1} = 2\sin(\theta/2)\,\hat{u}_x$ et :

$$\boxed{f_{d1}-f_{d2} = \frac{2\sin(\theta/2)}{\lambda_e}\,V_x}$$

Seule intervient $V_x$, composante de $\vec{V}$ perpendiculaire à la bissectrice, dans le plan des faisceaux. C'est la direction de l'écoulement sur la figure 4.

> [!METHODE]
> Le récepteur « s'efface » du battement : la fréquence de battement ne mesure que la composante de $\vec{V}$ selon $\hat{u}_{e1}-\hat{u}_{e2}$.

### Q8
> [!INDICATION]
> Les deux champs diffusés ont même amplitude et même polarisation : développer $\|\vec{E}_{d1}+\vec{E}_{d2}\|^2$ avec $e^{ia}+e^{ib} = 2\cos((a-b)/2)e^{i(a+b)/2}$.

#### Solution
$\vec{E}_{di} = E_0 e^{2i\pi f_{di}t}\hat{u}_x$, donc :

$$\|\vec{E}_{d1}+\vec{E}_{d2}\|^2 = \left|e^{2i\pi f_{d1}t}+e^{2i\pi f_{d2}t}\right|^2 E_0^2 = 2E_0^2\left[1+\cos\bigl(2\pi(f_{d1}-f_{d2})t\bigr)\right]$$

Le photorécepteur mesure $I(t) = K\|\vec{E}_{d1}+\vec{E}_{d2}\|^2$, soit :

$$\boxed{I(t) = 2\Lambda\left[1+\cos(\beta t)\right]}$$

avec $\Lambda = K E_0^2$ (signal que donnerait chaque voie seule) et :

$$\boxed{\beta = 2\pi(f_{d1}-f_{d2}) = \frac{4\pi\sin(\theta/2)}{\lambda_e}\,V_x}$$

La lumière diffusée clignote à la fréquence $f_c = |\beta|/(2\pi)$ :

$$\boxed{f_c = \frac{2\sin(\theta/2)}{\lambda_e}\,|V_x|}$$

### Q9
> [!INDICATION]
> $f_c = |f_{d1}-f_{d2}|$ avec le résultat de Q7 : poser $\theta/2 = 1{,}8°$ et calculer. Pourquoi un battement à $\sim10^4$ Hz est-il mesurable alors que l'écart relatif optique est $\sim10^{-9}$ ?

#### Solution
D'après Q8, $f_c = 2\sin(\theta/2)\,|V_x|/\lambda_e$ avec $|V_x| = 0{,}10$ m/s. Sans calculatrice : $\theta = \pi/50$ rad, donc $2\sin(\theta/2) \approx \theta \approx 6{,}3\times10^{-2}$.

$$f_c = \frac{2\sin(1{,}8°)\times0{,}1}{5{,}2\times10^{-7}} \approx 1{,}2\times10^{4}\ \text{Hz}$$

$$\boxed{f_c \approx 1\times10^{4}\ \text{Hz}}$$

Intérêt des deux faisceaux : (i) **précision** — une fréquence de battement de l'ordre de $10^4$ Hz se compte électroniquement avec une excellente précision relative, alors que l'écart relatif sur la porteuse optique ($\sim10^{-9}$, Q3) est inaccessible en mesure directe ; (ii) **localisation** — le battement n'existe que si la particule est éclairée par les deux faisceaux : la mesure est localisée dans leur zone de recouvrement, de largeur voisine de $d$, où règne un réseau de franges d'interfrange $\lambda_e/(2\sin(\theta/2)) \approx 8\times10^{-6}$ m.

### Q10
> [!INDICATION]
> Le récepteur de temps de réponse $\tau$ ne suit que les battements $f_c \lesssim 1/\tau$ : écrire $2\sin(\theta/2)|V_x|/\lambda_e \leq 1/\tau$ et isoler la vitesse.

#### Solution
$$\boxed{V_{\max} = \frac{\lambda_e}{2\tau\sin(\theta/2)}}$$

Application numérique ($\tau = 4{,}4\times10^{-9}$ s, $\theta/2 = 1{,}8°$) :

$$V_{\max} = \frac{5{,}2\times10^{-7}}{2\times4{,}4\times10^{-9}\times0{,}0314} \approx 1{,}9\times10^{3}\ \text{m/s}$$

$$\boxed{[ -V_{\max},+V_{\max}] \approx [-2\times10^{3},+2\times10^{3}]\ \text{m/s}}$$

### Q11
> [!INDICATION]
> Relire Q7 : quelle combinaison de $\vec{V}$ apparaît dans $f_c$ ? Combien de composantes indépendantes un couple de faisceaux peut-il mesurer ?

> [!INDICATION]
> Pour les trois composantes : combien de couples de faisceaux, et quelle condition sur les vecteurs $(\hat{u}_{e1}-\hat{u}_{e2})$ ?

#### Solution
$f_c$ ne dépend que de $\vec{V}\cdot(\hat{u}_{e1}-\hat{u}_{e2})$ : **une seule composante** (perpendiculaire à la bissectrice, dans le plan des faisceaux). Pour mesurer les trois composantes simultanément : trois paires de faisceaux dont les trois vecteurs $(\hat{u}_{e1}-\hat{u}_{e2})$ forment une base de l'espace (géométrie 3D, le cas échéant à trois longueurs d'onde pour distinguer les voies) — montage LDV 3D.

### Q12
> [!INDICATION]
> $I(t)$ dépend de $\cos(2\pi f_c t)$ avec $f_c = |f_{d1}-f_{d2}|$ : que vaut $\cos(2\pi(-f_c)t)$ ? Le signe de la vitesse est-il lisible ?

#### Solution
$I(t) \propto 1+\cos(2\pi f_c t)$ et le cosinus est pair : remplacer $f_{d1}-f_{d2}$ par son opposé (i.e. $V_x$ par $-V_x$) ne change pas le signal. **Le signe de la composante mesurée est perdu.** C'est le rôle de la cellule de Bragg (Q13) que de lever cette ambiguïté.

### Q13
> [!INDICATION]
> La cellule de Bragg décale F1 de $+f_B$ avant la zone de recouvrement : reprendre la différence $f_{d1}-f_{d2}$ de Q7 avec ce décalage.

> [!INDICATION]
> On veut que $V_x \in [-V_{\max}/2,+V_{\max}/2]$ corresponde bijectivement à $f_c' \in [0,1/\tau]$ : choisir $f_B$ pour centrer cette plage, et exprimer $V_{\max}$ avec Q10.

#### Solution
Avec la cellule de Bragg sur F1 : $f_{d1} = f_e + f_B + (\hat{u}_d-\hat{u}_{e1})\cdot\vec{V}/\lambda_e$, donc :

$$\boxed{f_c' = \left|f_B + \frac{2\sin(\theta/2)}{\lambda_e}\,V_x\right|}$$

Pour que $V_x \in [-V_{\max}/2, V_{\max}/2]$ se lise bijectivement sur $f_c' \in [0, 1/\tau]$ (signe compris), la quantité sous la valeur absolue doit rester positive et $f_c'$ ne doit pas dépasser $1/\tau$. Ces deux conditions imposent $f_B = (2\sin(\theta/2)/\lambda_e)(V_{\max}/2)$. Avec $V_{\max} = \lambda_e/(2\tau\sin(\theta/2))$ de Q10 :

$$\boxed{f_{B,\mathrm{opt}} = \frac{1}{2\tau} \approx 1\times10^{8}\ \text{Hz}}$$

Une centaine de MHz est réalisable dans certains matériaux acousto-optiques (ex. TeO$_2$) : le réglage est réaliste. Le signe de la vitesse se lit en comparant la fréquence mesurée à $f_B$ : $V_x > 0$ si $f_c' > f_B$.

> [!METHODE]
> Un décalage de fréquence fixe (cellule de Bragg) transforme une mesure d'amplitude en mesure signée : la fréquence de battement devient une fonction monotone de la vitesse sur la plage utile.

#### Compléments de cours — Partie I (Doppler, optiques, battement)

**Effet Doppler à basse vitesse.** Pour $V \ll c_0$, aller-retour source fixe → particule → récepteur fixe :
$f_d \simeq f_e + (\hat{u}_d-\hat{u}_e)\cdot\vec{V}/\lambda_e$. L'écart relatif maximal est $2V/c_0 \sim 10^{-9}$ : d'où la nécessité de mesurer un battement, fréquence différence de deux voies optiques, et non la fréquence optique elle-même.

**Télescopes afocaux.** Kepler (deux convergentes, séparation $f_1'+f_2'$, grandissement $f_2'/f_1'$) ; Galilée (convergente + divergente, séparation $f_2'-|f_1'|$, même grandissement, encombrement réduit).

**Diviseur de faisceau.** L'arête d'entrée du prisme coupe le faisceau en deux moitiés ; chacune traverse l'équivalent d'une lame à faces parallèles et ressort parallèle à l'axe, translatée, avec la largeur $d_0'/2$. Le montage est symétrique : différence de marche nulle. Avec $g = \sqrt{2n_p^2-1}$, les faisceaux sont séparés si $b > d_0'\,g/(2(g-1))$. Lame semi-réfléchissante : différence de marche non nulle en général.

**Battement.** Deux ondes de même polarisation, d'amplitudes égales $E_0$ et de fréquences $f_1, f_2$ donnent $I = 2KE_0^2[1+\cos(2\pi|f_1-f_2|t)]$ : le détecteur ne voit que l'enveloppe, à la fréquence de battement $f_c = 2\sin(\theta/2)|V_\perp|/\lambda_e$, où $V_\perp$ est la composante de $\vec{V}$ perpendiculaire à la bissectrice des faisceaux (ici $V_x$). La mesure est localisée dans le volume de recouvrement (interfrange $\lambda_e/(2\sin(\theta/2))$). Limites : temps de réponse $\tau$ du récepteur ($f_c \leq 1/\tau$), une seule composante, signe perdu (cosinus pair) — levé par une cellule de Bragg de fréquence $f_B \approx 1/(2\tau)$.

## Partie II — Application à la mesure d'un profil de Poiseuille

Écoulement stationnaire d'un liquide incompressible et visqueux dans une conduite cylindrique horizontale ; on établit le profil parabolique (Q15) et on discute le caractère laminaire et les débits expérimentaux (Q16).

**Rappels de cours.** Nombre de Reynolds $\mathrm{Re} = \mu U D/\eta$ (conduite : $D=2R$, $U = Q/(\pi R^2)$) ; laminaire si $\mathrm{Re} \lesssim 2300$. Équation de Navier-Stokes stationnaire pour un fluide incompressible : $\mu(\vec{v}\cdot\overrightarrow{\mathrm{grad}})\vec{v} = -\overrightarrow{\mathrm{grad}}p + \eta\Delta\vec{v}$ ; en écoulement unidirectionnel laminaire, le terme convectif est nul et il reste $\eta\,\Delta\vec{v} = \overrightarrow{\mathrm{grad}}p$. Continuité : $\mathrm{div}\,\vec{v}=0$. Profil de Poiseuille : $v(r) = \frac{\Delta P}{4\eta L}(R^2-r^2)$, débit $Q = \frac{\pi R^4\Delta P}{8\eta L} = \frac{\pi R^2 A}{2}$ avec $A = \Delta P R^2/(4\eta L)$.

### Q14
> [!INDICATION]
> Définir la vitesse débitante à partir de $Q$ et de la section, et le diamètre hydraulique de la conduite ; assembler $\mathrm{Re} = \mu U D/\eta$.

> [!INDICATION]
> Dans une conduite cylindrique, la valeur critique usuelle est $\mathrm{Re}_c \approx 2300$ (ordre de grandeur $2\times10^3$).

#### Solution
Avec $U = Q/(\pi R^2)$ et $D = 2R$ :

$$\boxed{\mathrm{Re} = \frac{\mu U D}{\eta} = \frac{2\mu Q}{\pi\eta R}}$$

L'écoulement est laminaire si $\mathrm{Re} < \mathrm{Re}_c \approx 2300$ (on admet $\mathrm{Re}_c \sim 2\times10^{3}$).

### Q15
> [!INDICATION]
> Justifier $v = v(r)$ : utiliser l'incompressibilité ($\mathrm{div}\,\vec{v}=0$), $v_r=0$ et l'axisymétrie.

> [!INDICATION]
> Isoler le liquide contenu dans un cylindre de rayon $r$ et de longueur $L$ : quelle est son accélération ? Faire le bilan des forces selon l'axe : pression sur les deux bases, force de viscosité de l'énoncé sur la surface latérale.

> [!INDICATION]
> Intégrer l'équation du premier ordre obtenue avec la condition d'adhérence $v(R)=0$. Calculer $Q$ par intégration sur la section, découpée en couronnes de surface $2\pi r\,dr$.

#### Solution
Continuité : $\frac{1}{r}\frac{\partial(rv_r)}{\partial r} + \frac{\partial v_x}{\partial x} = 0$ avec $v_r = 0$ donne $\partial v/\partial x = 0$ : $v = v(r)$.

Système : le liquide contenu dans le cylindre d'axe $Ox$, de rayon $r < R$ et de longueur $L$. L'écoulement est stationnaire et chaque particule de fluide garde la vitesse $v(r)$ le long de sa trajectoire rectiligne : son accélération est nulle. La résultante des forces selon $\hat{u}_x$ est donc nulle.

Ces forces sont la résultante des forces de pression sur les deux bases, $(P_e - P_s)\,\pi r^2 = \Delta P\,\pi r^2$, et la force de viscosité exercée par le liquide extérieur sur la surface latérale, donnée par l'énoncé. Le poids, vertical, n'intervient pas.

$$\Delta P\,\pi r^2 + 2\pi\eta\,r L\,\frac{dv}{dr} = 0$$

$$\boxed{\frac{dv}{dr} = -\frac{\Delta P}{2\eta L}\,r}$$

Intégration avec la condition d'adhérence $v(R) = 0$ :

$$v(r) = \frac{\Delta P}{4\eta L}(R^2-r^2)$$

$$\boxed{v(r) = A\left[1-\left(\frac{r}{R}\right)^{2}\right]}$$

soit $q = 2$, avec :

$$\boxed{A = \frac{\Delta P\,R^2}{4\eta L}}$$

Débit :

$$Q = \int_0^R v(r)\,2\pi r\,dr = \frac{\pi R^2 A}{2}$$

$$\boxed{Q = \frac{\pi R^2 A}{2}}$$

> [!METHODE]
> Variante locale : l'équation de Navier-Stokes projetée sur l'axe donne $\eta\,\frac{1}{r}\frac{d}{dr}(r\frac{dv}{dr}) = \frac{dP}{dx}$. Le premier membre ne dépend que de $r$, le second que de $x$ : les deux valent la constante $-\Delta P/L$. On intègre en $r\,dv/dr = -\frac{\Delta P}{2\eta L}r^2 + C_1$, avec $C_1 = 0$ pour un profil régulier sur l'axe.

### Q16
> [!INDICATION]
> Sur la figure 5, quel profil expérimental est le plus proche de la parabole $A(1-r^2/R^2)$ ? Comment estimer le débit à partir du profil mesuré ?

> [!INDICATION]
> Lire la vitesse sur l'axe pour chaque solution. La relation de Q15 entre $Q$, $A$ et $R$ ne vaut que pour un profil parabolique ; sinon, encadrer le débit ou intégrer les points mesurés. Calculer ensuite $\mathrm{Re} = 2\mu Q/(\pi\eta R)$ pour chaque solution (la masse volumique de l'eau est à connaître).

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

> [!PIEGE]
> La relation $Q = \pi R^2 v_{\max}/2$ suppose un profil parabolique. Appliquée au profil aplati de la solution 1, elle sous-estime le débit : la vitesse moyenne y est plus proche de la vitesse sur l'axe.

#### Compléments de cours — Partie II (écoulement de Poiseuille)

**Régime laminaire et nombre de Reynolds.** $\mathrm{Re} = \mu U D/\eta$ ; en conduite cylindrique, transition vers $\mathrm{Re}_c \approx 2000$–$2300$. En dessous, l'écoulement est laminaire, stable et décrit par la solution de Poiseuille.

**Loi de Poiseuille.** Pour un écoulement unidirectionnel $v(r)\vec{u}_x$ stationnaire, Navier-Stokes se réduit à $\eta\frac{1}{r}\frac{d}{dr}(r v') = dp/dx = -\Delta P/L$. Avec $v(R)=0$ et $v$ finie en 0 : $v(r) = \frac{\Delta P}{4\eta L}(R^2-r^2) = A(1-r^2/R^2)$ avec $A = \frac{\Delta P R^2}{4\eta L} = \frac{2Q}{\pi R^2}$, soit $Q = \frac{\pi R^4\Delta P}{8\eta L} = \frac{\pi R^2 A}{2}$ ; la vitesse moyenne vaut donc $A/2$ (moitié du maximum au centre).

**Lecture expérimentale d'un profil.** Un profil parabolique caractérise un écoulement laminaire ; un profil aplati (en « bouchon ») caractérise un régime turbulent ($v \sim v_{\max}(1-r/R)^{1/7}$). Le débit s'obtient par $Q = \int \vec{v}\cdot d\vec{S}$.

## Partie III — Application à l'étude d'ondes acoustiques

Cette partie enchaîne : acoustique linéaire en fluide libre (Q17–Q19), guide d'onde plan et modes propres (Q20–Q23), guide circulaire et salves (Q24–Q25), production électronique des salves (Q26–Q29), puis fidélité des particules d'ensemencement (Q30–Q32).

**Rappels de cours.** Approximation acoustique : $p = P_0+p_1$, $\mu = \mu_0+\mu_1$, $v_1$, avec $|p_1|\ll P_0$, $|\mu_1|\ll\mu_0$, $v_1 \ll c$ ; équations linéarisées (Euler, continuité, $\mu_1 = \mu_0\chi_S\,p_1$, avec $c^2 = 1/(\mu_0\chi_S) = \gamma P_0/\mu_0$ pour un gaz parfait) → équation de d'Alembert. Gaz parfait : $c = \sqrt{\gamma RT/M}$. Impédance acoustique d'une OPPM : $Z_a = p_a/v_a = \mu_0 c$ ; intensité $I = Z_a v_m^2/2$, niveau $I_{dB} = 10\log_{10}(I/I_0)$. Onde guidée entre deux plans rigides ($z=0,a$) : modes $p_n(z) = A_n\cos(n\pi z/a)$, relation de dispersion $k^2 = (\omega^2-\omega_{c,n}^2)/c^2$, $\omega_{c,n} = n\pi c/a$, $v_\varphi = \omega/k$, $v_g = d\omega/dk$, $v_\varphi v_g = c^2$. ALI idéal : en régime linéaire $v_- = v_+$ ; en saturation, sortie limitée aux tensions d'alimentation ; slew rate = pente maximale de sortie. Particule sphérique en régime de Stokes ($\mathrm{Re}_p \ll 1$) : $\vec{F} = 3\pi d_p\eta_f(\vec{v}_f-\vec{v}_p)$.

### Q17
> [!INDICATION]
> Quelles sont les trois équations de la mécanique des fluides + thermodynamique utiles ici, et quelles hypothèses de l'approximation acoustique permettent de les linéariser ?

> [!INDICATION]
> Dériver l'équation d'onde de $p_1$ : dériver la continuité en $t$, éliminer $v_1$ avec Euler, éliminer $\mu_1$ avec la loi d'état isentropique.

#### Solution
**Approximation acoustique** : perturbations petites devant les grandeurs d'équilibre ($|p_1|\ll P_0$, $|\mu_1|\ll\mu_0$, $v_1\ll c$), fluide parfait, évolution adiabatique réversible ; on linéarise. Les trois équations 1D :

$$\mu_0\frac{\partial v_1}{\partial t} = -\frac{\partial p_1}{\partial x}$$

$$\frac{\partial\mu_1}{\partial t} + \mu_0\frac{\partial v_1}{\partial x} = 0$$

$$\mu_1 = \mu_0\,\chi_S\,p_1$$

On dérive la conservation de la masse par rapport à $t$, on y remplace $\mu_1$, puis on élimine $v_1$ avec l'équation d'Euler dérivée par rapport à $x$. Avec la célérité $c = 1/\sqrt{\mu_0\chi_S}$ :

$$\boxed{\frac{\partial^2 p_1}{\partial t^2} = c^2\frac{\partial^2 p_1}{\partial x^2}}$$

### Q18
> [!INDICATION]
> Calculer $\chi_S$ pour un gaz parfait à partir de la loi de Laplace, puis utiliser l'équation d'état pour faire apparaître $M$ dans $c = 1/\sqrt{\mu_0\chi_S}$.

#### Solution
Loi de Laplace pour une évolution isentropique : $P\mu^{-\gamma} = \text{cste}$, donc $dP/P = \gamma\,d\mu/\mu$.

$$\chi_S = \frac{1}{\mu}\left(\frac{\partial\mu}{\partial P}\right)_S = \frac{1}{\gamma P_0}$$

Avec l'équation d'état $P_0 = \mu_0 RT/M$ :

$$c^2 = \frac{1}{\mu_0\chi_S} = \frac{\gamma P_0}{\mu_0}$$

$$\boxed{c = \sqrt{\frac{\gamma RT}{M}}}$$

La célérité dépend de la masse molaire $M$. Application numérique ($T = 293$ K, $M = 0{,}029$ kg/mol) :

$$c = \sqrt{\frac{1{,}4\times8{,}3\times293}{0{,}029}} \approx 3{,}4\times10^{2}\ \text{m/s}$$

$$\boxed{c \approx 3\times10^{2}\ \text{m/s}}$$

### Q19
> [!INDICATION]
> Pour une OPPM, écrire $p_1$ et $v_1$ en cosinus ; projeter Euler linéarisé sur $x$ pour relier $p_a$ et $v_a$ (utiliser $\omega/k = c$).

> [!INDICATION]
> $I = \langle p_1 v_1\rangle$ ; exprimer $I$ en fonction de $v_m$ et de $Z_a$, puis inverser pour $v_m$ à $I_{dB} = 120$ dB. Le vélocimètre convient-il : comparer $v_m$ à $V_{\max}$ (Q10) et la fréquence de battement à $1/\tau$.

#### Solution
Euler linéarisé : $\mu_0\omega v_a = k p_a$, d'où :

$$\boxed{Z_a = \frac{p_a}{v_a} = \mu_0 c}$$

$I = \langle p_1 v_1\rangle = \frac{p_a v_a}{2} = \frac{Z_a v_m^2}{2}$, donc :

$$\boxed{I_{dB} = 10\log_{10}\left(\frac{Z_a v_m^2}{2I_0}\right)}$$

À 120 dB, $I = 10^{-12}\times10^{12} = 1$ W/m$^2$ ; avec $Z_a = \mu_0 c \approx 4{,}1\times10^{2}$ kg·m$^{-2}$·s$^{-1}$ :

$$v_m = \sqrt{\frac{2}{4{,}1\times10^{2}}} \approx 7\times10^{-2}\ \text{m/s}$$

$$\boxed{v_m \approx 7\times10^{-2}\ \text{m/s}}$$

Le vélocimètre convient : $v_m \ll V_{\max} \approx 2\times10^{3}$ m/s, et le battement correspondant $f_c \approx 2\sin(1{,}8°)\,v_m/\lambda_e \approx 8\times10^{3}$ Hz est très inférieur à $1/\tau \approx 2\times10^{8}$ Hz. La vitesse acoustique étant alternative, la cellule de Bragg (Q13) reste nécessaire pour en suivre le signe.

### Q20
> [!INDICATION]
> Quelles sont les invariances du problème (géométrie des plaques) ? Chercher un mode propre : dépendance en $e^{i(\omega t - kx)}$ selon $x$, profil $p(z)$ selon $z$.

> [!INDICATION]
> Interprétation physique : superposition de deux ondes planes se réfléchissant en zigzag entre les plaques.

#### Solution
Le guide est invariant par translation selon $Ox$ et $Oy$ : on cherche une solution mode propre, $p_1(M,t) = p(z)\cos(\omega t - kx + \varphi)$ avec $k>0$, $\omega>0$. C'est une **onde guidée** : propagation selon $Ox$ à la pulsation $\omega$, avec un profil transversal $p(z)$ en onde stationnaire entre les plaques — physiquement, la superposition de deux ondes planes qui se réfléchissent en zigzag sur les plaques rigides, d'où la dépendance en $\cos(\omega t-kx)$ le long du guide.

### Q21
> [!INDICATION]
> Injecter la forme de Q20 dans l'équation de d'Alembert (invariance selon $y$) : quelle équation différentielle pour $p(z)$ ?

> [!INDICATION]
> Conditions aux limites : paroi rigide → $v_z = 0$ → $\partial p_1/\partial z = 0$ en $z=0,a$. Quelles valeurs de $k_z$ sont quantifiées ? Pourquoi $n=0$ est-il le mode fondamental ?

#### Solution
$$p''(z) + \left(\frac{\omega^2}{c^2}-k^2\right)p = 0$$

Les conditions aux limites de l'énoncé imposent $p'(0) = p'(a) = 0$ : la vitesse normale est nulle sur les parois rigides (équation d'Euler linéarisée selon $Oz$). On note $\kappa = \omega^2/c^2 - k^2$ et on discute selon son signe.

- Si $\kappa < 0$ : $p(z) = A\,\mathrm{ch}(qz) + B\,\mathrm{sh}(qz)$ avec $q = \sqrt{-\kappa}$. La première condition impose $B = 0$, la seconde $A = 0$ : pas de solution non nulle.
- Si $\kappa = 0$ : $p(z) = Az + B$, et $p' = 0$ impose $A = 0$. Le profil est uniforme.
- Si $\kappa = k_z^2 > 0$ : $p(z) = A\cos(k_z z) + B\sin(k_z z)$. La première condition impose $B=0$, la seconde $\sin(k_z a) = 0$, soit $k_z = n\pi/a$ avec $n$ entier non nul.

Les deux derniers cas se regroupent :

$$\boxed{p_n(z) = A_n\cos\left(\frac{n\pi z}{a}\right),\quad n\in\mathbb{N}}$$

Le mode fondamental est $n=0$ : cet entier donne ici une solution non nulle, $p_0 = A_0$, ce qui ne serait pas le cas avec des nœuds imposés aux parois. À $k$ fixé, c'est le mode de plus basse fréquence, et le seul de pulsation de coupure nulle ($\omega_{c,0}=0 < \omega_{c,1}$, voir Q22) ; il se propage à toute fréquence avec un profil uniforme (onde plane dans le guide). Les modes $n\geq 1$ ont une coupure strictement positive et un profil présentant $n$ nœuds.

### Q22
> [!INDICATION]
> Avec $k_z = n\pi/a$, écrire la relation de dispersion $k^2 = (\omega^2-\omega_{c,n}^2)/c^2$ et en déduire la pulsation de coupure. Quelles sont $v_\varphi = \omega/k$ et $v_g = d\omega/dk$ ?

> [!INDICATION]
> Commenter les limites $\omega \to \omega_{c,n}$ et $\omega \gg \omega_{c,n}$, et le produit $v_\varphi v_g$.

#### Solution
$$\boxed{k^2 = \frac{\omega^2-\omega_{c,n}^2}{c^2}}$$

avec :

$$\boxed{\omega_{c,n} = \frac{n\pi c}{a}}$$

Propagation ($k$ réel) seulement si $\omega \geq \omega_{c,n}$ : il existe une **pulsation de coupure** pour $n>0$. Alors :

$$\boxed{v_\varphi = \frac{\omega}{k} = \frac{c}{\sqrt{1-(\omega_{c,n}/\omega)^2}}}$$

$$\boxed{v_g = \frac{d\omega}{dk} = c\sqrt{1-(\omega_{c,n}/\omega)^2}}$$

Commentaire : $v_\varphi \geq c$ (ne transporte ni énergie ni information), $v_g \leq c$ (transporte l'énergie), et $v_\varphi v_g = c^2$. À la coupure : $v_g\to0$, $v_\varphi\to\infty$ (le mode ne propage plus d'énergie) ; à haute fréquence ($\omega\gg\omega_{c,n}$) : $v_\varphi, v_g \to c$, on retrouve l'onde plane libre.

### Q23
> [!INDICATION]
> Un seul mode se propage si $\omega < \omega_{c,1} = \pi c/a$ : traduire en condition sur $f$, puis sur la longueur d'onde libre $\lambda = c/f$ en fonction de $a$.

#### Solution
Seul $n=0$ se propage si $\omega < \pi c/a$, soit $f < c/(2a)$, ou encore :

$$\boxed{\lambda = \frac{c}{f} > 2a}$$

Application numérique à 40 kHz : $\lambda = c/f \approx 8{,}6\times10^{-3}$ m, donc

$$\boxed{a < \frac{\lambda}{2} \approx 4\times10^{-3}\ \text{m}}$$

### Q24
> [!INDICATION]
> Un mode $(n,m)$ se propage si $f > \mu_{nm}c/(2\pi a)$ : calculer le seuil $2\pi f a/c$ avec $a = 5{,}5$ mm et $f = 40$ kHz, puis lire le tableau.

#### Solution
Seuil : $\mu_{nm} < \dfrac{2\pi f a}{c} = \dfrac{2\pi\times4\times10^{4}\times5{,}5\times10^{-3}}{3{,}4\times10^{2}} \approx 4{,}0$. Dans le tableau, $\mu_{nm} < 4{,}0$ seulement pour $(0,1)$, $(1,1)$, $(2,1)$, $(0,2)$ (alors que $\mu_{31} = 4{,}2 > 4{,}0$) :

$$\boxed{\text{modes propagatifs : } (0,1),\ (1,1),\ (2,1),\ (0,2)}$$

### Q25
> [!INDICATION]
> Durée d'une salve : 4 périodes à 40 kHz. Chaque mode arrive avec son retard $L/v_{g,nm}$ ; tous les paquets sont résolus si deux paquets qui se suivent arrivent toujours séparés de plus de la durée de la salve.

> [!INDICATION]
> Calculer $v_{g,nm} = c\sqrt{1-(\mu_{nm}c/(a\omega))^2}$ pour les quatre modes de Q24. Quels sont les deux modes dont les vitesses de groupe sont les plus proches ? Ce sont eux qui fixent la longueur minimale.

#### Solution
Durée des salves : $\tau_s = 4/f = 1\times10^{-4}$ s. Avec $\omega = 2\pi f$ et $c/(a\omega) \approx 0{,}25$ :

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

> [!METHODE]
> Deux paquets d'ondes de durées $\tau_s$ sont résolus si leurs temps d'arrivée diffèrent de plus de $\tau_s$ : c'est la dispersion du guide ($v_g$ décroissante avec la fréquence de coupure) qui sépare les modes.

### Q26
> [!INDICATION]
> Le montage de la figure 7 est un ALI en régime linéaire, à deux entrées $e_1$ et $e_2$ : appliquer $v_-=v_+$ et la loi des nœuds à l'entrée inverseuse, où arrivent trois courants.

> [!INDICATION]
> Pour inverser le signe de la sortie sans changer son amplitude : un second ALI inverseur à deux résistances égales en cascade.

#### Solution
Sur la figure 7, $e_1$ et $e_2$ sont reliées à l'entrée inverseuse par $R_1$ et $R_2$, la résistance $R$ relie cette entrée à la sortie et l'entrée non inverseuse est à la masse. L'ALI est idéal et la rétroaction sur l'entrée inverseuse assure un régime linéaire : $V_- = V_+ = 0$, et les courants d'entrée sont nuls. La loi des nœuds à l'entrée inverseuse s'écrit :

$$\frac{e_1}{R_1} + \frac{e_2}{R_2} + \frac{s_1}{R} = 0$$

$$\boxed{s_1 = -R\left(\frac{e_1}{R_1}+\frac{e_2}{R_2}\right)}$$

C'est un sommateur inverseur. Pour obtenir $s = -s_1$, on le fait suivre d'un amplificateur inverseur à deux résistances égales : la tension $s_1$ est appliquée, à travers une résistance $R'$, à l'entrée inverseuse d'un second ALI ; une résistance identique relie cette entrée à la sortie $s$ ; l'entrée non inverseuse est à la masse. La loi des nœuds donne $s_1/R' + s/R' = 0$ :

$$\boxed{s = -s_1 = R\left(\frac{e_1}{R_1}+\frac{e_2}{R_2}\right)}$$

### Q27
> [!INDICATION]
> Avec $R = R_1 = R_2$ et les deux entrées $e_1$, $e_2$, le montage devient un sommateur : exprimer $s(t)$ ; quelles sont les périodes de $e_1$ (40 kHz) et de $e_2$ (5 kHz), et les amplitudes (crête-à-crête → amplitude) ?

> [!INDICATION]
> Tracer sur $4\times10^{-4}$ s : repérer les fronts de $e_2$ (sauts de 12 V), les extrema de la sinusoïde (±10 V) et les passages par zéro de $e_1$ (±6 V). Y a-t-il saturation avec $\pm15$ V ?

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
> [!INDICATION]
> Alimentation 0/15 V : les saturations sont 0 V et +15 V. Dans quelle demi-période de $e_2$ la sortie demandée est-elle négative (donc écrêtée à 0) ?

> [!INDICATION]
> Décrire l'allure obtenue : quelles salves, de quelle durée, à quelle cadence ? L'objectif « trains de sinusoïdes à 40 kHz » est-il atteint ?

#### Solution
Avec 0/15 V, la sortie est limitée à $[0, 15]$ V. Quand $e_2 = -6$ V, $s = e_1-6 \in [-10,-2]$ V : écrêtage à **0**. Quand $e_2 = +6$ V, $s = e_1+6 \in [2,10]$ V : la sinusoïde passe. On obtient donc des **salves de sinusoïdes à 40 kHz** (amplitude 4 V, 4 périodes par salve, durée $10^{-4}$ s), répétées à 5 kHz et séparées par des plateaux à 0 V. L'objectif d'un générateur de salves semble **atteint**, à ceci près que chaque salve est portée par un palier de 6 V : elle oscille entre 2 V et 10 V.

Remarque : si l'étage sommateur est lui aussi alimenté entre 0 V et 15 V, c'est $s_1 = -(e_1+e_2)$ qui est écrêtée. Les salves s'observent alors directement sur $s_1$, pendant les demi-périodes où $e_2 = -6$ V.

### Q29
> [!INDICATION]
> Slew rate $SR = 0{,}5$ V/µs : pente maximale de sortie. Quelle pente maximale exige la composante à 40 kHz d'amplitude 4 V ($A\omega$) ? Et les fronts de 12 V ?

> [!INDICATION]
> Comment réduire la pente requise sans changer de composant : sur quoi agir (amplitude de $e_1$, gain) ? Seuil $A \leq SR/(2\pi f_1)$.

#### Solution
$SR = 5\times10^{5}$ V/s. La sinusoïde de 4 V à 40 kHz exige $A\omega = 4\times2\pi\times4\times10^{4} \approx 1\times10^{6}$ V/s $> SR$ (et un front de 12 V demanderait 24 µs) : la sortie ne suit pas les portions les plus raides, la sinusoïde est déformée en signal quasi triangulaire et les fronts deviennent des rampes — **le signal est déformé**. Sans changer de composant, on atténue $e_1$ pour que $A\omega \leq SR$, soit $A \leq SR/(2\pi f_1) \approx 2$ V (crête-à-crête $\leq 4$ V), ou on réduit le gain du montage.

> [!PIEGE]
> Le slew rate ne dépend pas du gain en boucle fermée : seule compte la pente de la sortie ; c'est l'amplitude du signal de sortie qu'il faut limiter.

### Q30
> [!INDICATION]
> Former le nombre de Reynolds de la particule dans l'écoulement relatif : $\mathrm{Re}_p = \mu_0|\vec{v}_f-\vec{v}_p|d_p/\eta_f$ avec des valeurs typiques ($|v_{rel}| \sim 0{,}1$ m/s). Que vaut-il ? Quelle loi de traînée en découle ?

#### Solution
$$\mathrm{Re}_p = \frac{\mu_0|\vec{v}_f-\vec{v}_p|d_p}{\eta_f} \approx \frac{1{,}2\times0{,}1\times10^{-6}}{1{,}8\times10^{-5}} \approx 7\times10^{-3} \ll 1$$

Écoulement rampant autour de la sphère : loi de Stokes,

$$\boxed{\vec{F} = 3\pi d_p\eta_f(\vec{v}_f-\vec{v}_p)}$$

### Q31
> [!INDICATION]
> PFD sur la particule (masse $m_p = \mu_p\pi d_p^3/6$), seule force = Stokes. Passer en notation complexe à la fréquence $f$ : quelle équation du premier ordre obtient-on ? Mettre sous la forme $1/(1+i f/f_0)$.

#### Solution
$$m_p\frac{d\vec{v}_p}{dt} = 3\pi d_p\eta_f(\vec{v}_f-\vec{v}_p)$$

En harmonique : $i\omega m_p\tilde{v}_p = 3\pi d_p\eta_f(\tilde{v}_f-\tilde{v}_p)$, d'où :

$$\boxed{\frac{\tilde{v}_p}{\tilde{v}_f} = \frac{1}{1+i f/f_0}}$$

avec $f_0 = \frac{3\pi d_p\eta_f}{2\pi m_p} = \frac{9\eta_f}{\pi\mu_p d_p^2}$ :

$$f_0 = \frac{9\times1{,}8\times10^{-5}}{\pi\times10^{3}\times10^{-12}} \approx 5{,}2\times10^{4}\ \text{Hz}$$

$$\boxed{f_0 \approx 5\times10^{4}\ \text{Hz}}$$

> [!METHODE]
> La particule se comporte comme un filtre passe-bas du premier ordre, de fréquence de coupure $f_0$ : elle suit d'autant mieux le fluide que $f \ll f_0$.

### Q32
> [!INDICATION]
> Module de la fonction de transfert : $1/\sqrt{1+(f/f_0)^2}$. Erreur < 1 % si $f < f_0\sqrt{1/0{,}99^2-1}$ : application numérique.

> [!INDICATION]
> À 40 kHz, calculer $|\tilde{v}_p/\tilde{v}_f|$ et l'erreur relative ; conclure sur infrasons / audible / ultrasons.

#### Solution
Il faut travailler à $f \ll f_0 = 5\times10^{4}$ Hz ; pour une erreur < 1 % :

$$\boxed{f_{\max} = f_0\sqrt{\frac{1}{0{,}99^2}-1} \approx 7\times10^{3}\ \text{Hz}}$$

À $f = 40$ kHz : $f/f_0 \approx 0{,}78$, $|\tilde{v}_p/\tilde{v}_f| \approx 0{,}79$, donc :

$$\boxed{\text{erreur relative} \approx 2\times10^{1}\ \%\ \text{(sous-estimation de l'amplitude)}}$$

Conclusion : excellentes particules traceuses pour les **infrasons et sons audibles** (erreur < 1 % sous $\sim 7$ kHz, négligeable bien en dessous de $f_0$) ; **inadaptées quantitativement aux ultrasons** (à 40 kHz, $\sim 20\%$ d'erreur sur l'amplitude).

#### Compléments de cours — Partie III (acoustique guidée, électronique, particules)

**Acoustique linéaire.** $p_1 = c^2\mu_1$, $c^2 = \gamma P_0/\mu_0$ ; gaz parfait : $c = \sqrt{\gamma RT/M}$ ($\approx 340$ m/s dans l'air à 20 °C). OPPM : $Z_a = \mu_0 c \approx 410$ kg·m$^{-2}$·s$^{-1}$ ; $I = Z_a v_m^2/2$ ; $I_{dB} = 10\log_{10}(I/I_0)$, donc $v_m = \sqrt{2I_0 10^{I_{dB}/10}/Z_a}$ (à 120 dB : $v_m \approx 7\times10^{-2}$ m/s).

**Guide d'onde plan.** Modes $p_n(z) = A_n\cos(n\pi z/a)$ (conditions de Neumann aux parois rigides) ; dispersion $k^2 = (\omega^2-\omega_{c,n}^2)/c^2$ avec $\omega_{c,n} = n\pi c/a$ ; $v_\varphi = c/\sqrt{1-(\omega_c/\omega)^2} \geq c$, $v_g = c\sqrt{1-(\omega_c/\omega)^2} \leq c$, $v_\varphi v_g = c^2$. Mode unique si $\lambda > 2a$. Guide circulaire : coupures $\omega_{c,nm} = \mu_{nm}c/a$ ; à 40 kHz dans un tuyau de 11 mm de diamètre, seuls $(0,1)$, $(1,1)$, $(2,1)$, $(0,2)$ se propagent ; la dispersion des vitesses de groupe permet de résoudre tous les modes si $L \gtrsim 0{,}3$ m (écart entre les deux modes les plus rapides).

**Production des salves (ALI).** Sommateur inverseur : $s_1 = -R(e_1/R_1+e_2/R_2)$, suivi d'un inverseur ; avec $R=R_1=R_2$ et $e_1$ sinusoïdale 40 kHz, $e_2$ créneau 5 kHz : $s = -s_1 = e_1+e_2$, sans écrêtage sous $\pm15$ V ($|s|\leq10$ V). En alimentation 0/15 V, les alternances négatives sont écrêtées à 0 : on obtient des salves de 40 kHz (4 périodes, cadence 5 kHz). Le slew rate (0,5 V/µs pour le LM741) limite la pente de sortie : une sinusoïde d'amplitude $A$ à la fréquence $f$ exige $A\,2\pi f \leq SR$, soit $A \lesssim 2$ V à 40 kHz ; au-delà, elle est déformée en signal triangulaire.

**Particule traceuse.** $\mathrm{Re}_p = \mu_0|\vec{v}_{rel}|d_p/\eta_f \ll 1$ → Stokes. Équation du mouvement → passe-bas du premier ordre : $\tilde{v}_p/\tilde{v}_f = 1/(1+if/f_0)$, $f_0 = 9\eta_f/(\pi\mu_p d_p^2) \approx 5\times10^{4}$ Hz pour $d_p = 1$ µm dans l'air. Erreur < 1 % pour $f \lesssim 7$ kHz ; $\sim 20\%$ d'erreur à 40 kHz.

## Bilan

**Méthodes à retenir.**

- Doppler à un faisceau puis battement à deux faisceaux : $f_d \simeq f_e + (\hat{u}_d-\hat{u}_e)\cdot\vec{V}/\lambda_e$ ; la mesure de vitesse repose sur la fréquence de battement $f_c = 2\sin(\theta/2)|V_\perp|/\lambda_e$, localisée dans le volume de recouvrement (interfrange $\lambda_e/(2\sin(\theta/2))$). Limites : récepteur ($f_c \leq 1/\tau$ → $V_{\max} = \lambda_e/(2\tau\sin(\theta/2)) \approx 2\times10^{3}$ m/s), une seule composante, signe perdu ; la cellule de Bragg ($f_B = 1/(2\tau) \approx 10^{8}$ Hz) rend la mesure signée (Q1–Q13).
- Optique géométrique : télescope afocal (Kepler/Galilée), grandissement $f_2'/f_1'$, encombrement réduit en Galilée ; prisme diviseur à différence de marche nulle (division par l'arête, lames à faces parallèles) ; réfraction à 45° : $g(n_p) = \sqrt{2n_p^2-1}$, faisceaux séparés si $b > d_0'\,g/(2(g-1))$ (Q4–Q6).
- Poiseuille : $\mathrm{Re} = 2\mu Q/(\pi\eta R)$ (laminaire < 2300), $v(r) = A(1-r^2/R^2)$, $A = \Delta P R^2/(4\eta L)$, $Q = \pi R^2A/2$ ; le profil le plus parabolique est le plus laminaire ; sur la figure 5, $\mathrm{Re}_2 \approx 2\times10^{2}$ (parabole) et $\mathrm{Re}_1 \approx 1\times10^{3}$ (profil aplati) (Q14–Q16).
- Acoustique linéaire : $c = \sqrt{\gamma RT/M} \approx 3\times10^{2}$ m/s, $Z_a = \mu_0 c$, $I_{dB} = 10\log_{10}(Z_a v_m^2/2I_0)$ ($v_m \approx 7\times10^{-2}$ m/s à 120 dB, mesurable au vélocimètre) (Q17–Q19).
- Guide d'onde plan : modes $p_n = A_n\cos(n\pi z/a)$, $\omega_{c,n} = n\pi c/a$, $v_\varphi v_g = c^2$, $v_\varphi\geq c \geq v_g$, mode unique si $\lambda > 2a$ ; guide circulaire : coupures $\mu_{nm}c/a$, tous les modes résolus si $L \gtrsim \tau_s/(1/v_{g,11}-1/v_{g,01}) \approx 0{,}3$ m (Q20–Q25).
- Électronique : sommateur inverseur $s_1 = -R(e_1/R_1+e_2/R_2)$ puis inverseur ($s = e_1+e_2$) ; alimentation 0/15 V → écrêtage d'une alternance → salves de sinusoïdes ; slew rate $SR$ : condition $A\,2\pi f \leq SR$ (soit $A \lesssim 2$ V à 40 kHz) pour éviter la distorsion (Q26–Q29).
- Particule traceuse : passe-bas du premier ordre, $\tilde{v}_p/\tilde{v}_f = 1/(1+if/f_0)$, $f_0 = 9\eta_f/(\pi\mu_p d_p^2) \approx 5\times10^{4}$ Hz ; erreur < 1 % sous $\approx 7$ kHz, $\approx 20\%$ à 40 kHz : traceurs d'infrasons/audible, pas d'ultrasons (Q30–Q32).

**Pré-requis à revoir** : effet Doppler et interférences ; télescope afocal et réfraction ; Navier-Stokes et Poiseuille ; équation d'onde, ondes guidées et dispersion (vitesses de phase/groupe) ; ALI (linéaire, saturation, slew rate) ; dynamique du point avec traînée de Stokes.

**Questions classiques transposables** : Q7–Q9 (battement Doppler, cœur du sujet), Q10/Q13 (plage de vitesses et cellule de Bragg), Q15 (Poiseuille), Q21–Q22 (modes d'un guide et dispersion), Q25 (résolution temporelle de paquets d'ondes), Q27–Q28 (salves par écrêtage), Q29 (slew rate), Q31–Q32 (particule = filtre passe-bas).
