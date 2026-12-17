# Mines-Ponts PSI — Physique 2 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Physique II du concours Mines-Ponts, filière PSI, session 2021 : **4 heures**, calculatrice et tout dispositif électronique interdits, énoncé de 8 pages. Le sujet, « Vélocimétrie laser Doppler », comporte **32 questions** réparties en trois parties que l'énoncé annonce largement indépendantes — on peut donc panacher selon le temps restant :

- **Partie I — Principe de la vélocimétrie laser (Q1 à Q13)** : effet Doppler à un faisceau (Q1–Q3), élargisseur et diviseur de faisceau (Q4–Q6), étude du battement entre les deux ondes diffusées par une particule (Q7–Q9), limite de réponse du photorécepteur (Q10), composante mesurée et signe (Q11–Q12), cellule de Bragg (Q13). Notions : Doppler, optique géométrique (télescope afocal, réfraction de Snell), interférences, détection photoélectrique.
- **Partie II — Application à la mesure d'un profil de Poiseuille (Q14 à Q16)** : nombre de Reynolds, écoulement laminaire d'un fluide visqueux dans une conduite cylindrique, profil parabolique, débit, comparaison de deux solutions expérimentales. Notions : mécanique des fluides visqueux, équation de Navier-Stokes stationnaire.
- **Partie III — Application à l'étude d'ondes acoustiques (Q17 à Q32)** : approximation acoustique et célérité (Q17–Q18), impédance acoustique et niveau en décibels (Q19), guide d'onde plan : modes propres, dispersion, vitesses (Q20–Q23), guide circulaire et salves résolues (Q24–Q25), production des salves par ALI (Q26–Q29), particules d'ensemencement (Q30–Q32). Notions : acoustique linéaire, ondes guidées, ALI (linéaire/saturation/slew rate), dynamique d'une particule traceuse.

**Gestion du temps** : 4 h pour 32 questions, soit environ 7 minutes par question — les questions de calcul direct (Q3, Q9, Q10, Q13, Q14, Q18, Q19, Q23, Q24, Q31, Q32) rapportent vite. **Questions à ne pas manquer** : Q1–Q3 (Doppler, cours), Q7–Q8 (battement, cœur du sujet), Q15 (Poiseuille), Q21–Q22 (modes et dispersion), Q31–Q32 (filtre passe-bas de la particule). **Attention** : toutes les applications numériques se donnent avec **un seul chiffre significatif**.

**Limite de la source** : les figures 1 à 7 et les courbes de la figure 5 sont des images non lisibles dans l'extraction textuelle. Pour les questions qui s'y appuient (géométrie des figures 3-b et 4, courbes de la figure 5, schéma de la figure 7), la méthode est donnée et la réponse déductible du texte, sans inventer de lecture ; les limites sont signalées dans la revue.

## Partie I — Principe de la vélocimétrie laser

Cette partie fait d'abord établir l'effet Doppler aller-retour subi par la lumière diffusée par une particule mobile (Q1–Q3), puis décrit les optiques de mise en forme (élargisseur, diviseur, Q4–Q6), enfin exploite le **battement** entre les deux ondes diffusées pour mesurer une composante de vitesse (Q7–Q13).

**Rappels de cours.** Effet Doppler non relativiste : émetteur fixe, observateur mobile de vitesse $\vec{w}$ se rapprochant selon la direction de propagation $\vec{u}$ : $f_{\rm obs} = f_{\rm em}(1 - \vec{u}\cdot\vec{w}/c_0)$. Télescope afocal de Kepler : deux convergentes de focales $f_1', f_2'$ séparées de $f_1'+f_2'$, grandissement $f_2'/f_1'$ ; lunette de Galilée : première lentille divergente, séparation $f_2'-|f_1'|$. Deux ondes de même polarisation et de fréquences voisines interfèrent avec un battement à la fréquence différence. Un photorécepteur de temps de réponse $\tau$ ne suit que les fréquences $\lesssim 1/\tau$. Une cellule de Bragg (réseau acousto-optique) décale la fréquence d'un faisceau de $+f_B$.

### Q1
> [!INDICATION]
> Sur la figure 2, pendant la durée $\tau = 1/f_p$, le front $\Sigma_2$ doit rattraper la particule : écrire la distance parcourue par l'onde en fonction de celle parcourue par la particule (projetée sur $\vec{u}_{be}$) et de $\lambda_e$.

> [!INDICATION]
> Diviser par $\tau$ et utiliser $\lambda_e = c_0/f_e$ pour éliminer $c_0$.

#### Solution
Pendant $\tau$, l'onde parcourt $c_0\tau$ ; la particule parcourt $(\vec{u}_{be}\cdot\vec{V})\tau$ en projection sur la direction du faisceau. La figure 2 donne :

$$c_0\tau = \lambda_e + (\vec{u}_{be}\cdot\vec{V})\,\tau$$

En divisant par $\tau$ : $c_0 = \lambda_e f_p + \vec{u}_{be}\cdot\vec{V}$, d'où, avec $\lambda_e = c_0/f_e$ :

$$\boxed{f_p = f_e\left(1 - \frac{\vec{u}_{be}\cdot\vec{V}}{c_0}\right)}$$

Si la particule fuit l'onde ($\vec{u}_{be}\cdot\vec{V}>0$), elle reçoit une fréquence plus basse : c'est cohérent.

> [!METHODE]
> Doppler « émetteur fixe, observateur mobile » : la fréquence reçue est $f_{\rm em}(1-\vec{u}\cdot\vec{V}_{\rm obs}/c_0)$ ; le signe se contrôle sur un cas limite (approche/éloignement).

### Q2
> [!INDICATION]
> Dans le référentiel $R'$ de la particule, qui est fixe et qui reçoit la fréquence $f_p$ ? À quelle fréquence y réémet-elle (diffusion élastique) ? Quelle est la vitesse du récepteur dans $R'$ ?

> [!INDICATION]
> Appliquer la formule de Q1 avec la vitesse de l'observateur remplacée par $-\vec{V}$ et la direction de propagation $\vec{u}_{bd}$.

#### Solution
Dans $R'$, la particule est l'émetteur fixe et réémet à $f_p$ (dans son référentiel, la diffusion est élastique) ; le récepteur, fixe dans $R$, a pour vitesse $-\vec{V}$ dans $R'$. La formule de Q1 s'applique telle quelle (les termes en $V^2/c_0^2$ sont négligeables) :

$$\boxed{f_d = f_p\left(1 + \frac{\vec{u}_{bd}\cdot\vec{V}}{c_0}\right)}$$

> [!PIEGE]
> Ne pas remettre un signe moins : dans $R'$ c'est l'observateur qui bouge à $-\vec{V}$, pas l'émetteur.

### Q3
> [!INDICATION]
> Multiplier les deux formules et développer au premier ordre en $V/c_0$ ; faire apparaître $1/\lambda_e = f_e/c_0$.

> [!INDICATION]
> Pour l'analyse numérique : minorer/majorer $\|(\vec{u}_{bd}-\vec{u}_{be})\cdot\vec{V}\|$ par $2\|\vec{V}\|$, puis évaluer l'écart relatif avec $\|\vec{V}\| = 0{,}1$ m/s.

#### Solution
$$f_d = f_e\left(1 - \frac{\vec{u}_{be}\cdot\vec{V}}{c_0}\right)\left(1 + \frac{\vec{u}_{bd}\cdot\vec{V}}{c_0}\right) \simeq f_e\left[1 + \frac{(\vec{u}_{bd}-\vec{u}_{be})\cdot\vec{V}}{c_0}\right]$$

$$\boxed{f_d \simeq f_e + \frac{(\vec{u}_{bd}-\vec{u}_{be})\cdot\vec{V}}{\lambda_e}}$$

Numériquement, $f_e = c_0/\lambda_e \approx 5{,}8\times10^{14}$ Hz et

$$\frac{|f_d-f_e|}{f_e} \leq \frac{2\times0{,}1}{3{,}0\times10^{8}} \approx 7\times10^{-10}$$

L'écart relatif est de l'ordre de $10^{-9}$ : mesurer directement la fréquence optique exigerait dix chiffres significatifs sur $\sim6\times10^{14}$ Hz, ce qui est hors de portée. D'où l'idée de mesurer un **battement** entre deux voies (partie I.B).

### Q4
> [!INDICATION]
> Un élargisseur de faisceau afocal est un télescope : quelles sont les positions des foyers de $L_1$ et $L_2$ ? Quel est le grandissement en fonction des focales ?

> [!INDICATION]
> L'encombrement est la distance entre les deux lentilles. Pour le réduire à $d_0'$ fixée, penser à une lunette de Galilée (première lentille divergente) : quelle devient la séparation ?

#### Solution
Télescope de Kepler : $L_1$, $L_2$ convergentes, focales $f_1', f_2'$, séparées de $f_1'+f_2'$ (foyer image de $L_1$ confondu avec foyer objet de $L_2$). Grandissement :

$$\boxed{d_0' = d_0\,\frac{f_2'}{f_1'}}$$

Encombrement : $L = f_1'+f_2'$, soit

$$\boxed{L = f_1'\,\frac{d_0+d_0'}{d_0}}$$

Avec $L_1$ **divergente** (focale $-|f_1'|$, lunette de Galilée), on a $d_0'/d_0 = f_2'/|f_1'|$ et la séparation devient $f_2'-|f_1'|$ :

$$\boxed{L' = |f_1'|\left(\frac{d_0'}{d_0}-1\right)}$$

Comme $d_0'/d_0 > 1$ : $L' < |f_1'|(d_0'/d_0+1) = L$, l'encombrement est bien réduit sans changer $d_0'$.

### Q5
> [!INDICATION]
> Le prisme comporte une face semi-réfléchissante : les deux faisceaux émergents sont identiques et sans recouvrement, et ils se partagent la largeur du faisceau incident.

> [!INDICATION]
> « Différence de marche nulle » : comparer l'épaisseur de verre traversée par chacun des deux faisceaux. Autre dispositif classique : la lame semi-réfléchissante — quel trajet supplémentaire parcourt l'un des faisceaux ?

#### Solution
Chaque faisceau émergent a pour largeur la moitié de la largeur incidente :

$$\boxed{d_0'' = \frac{d_0'}{2}}$$

(les deux faisceaux, identiques et disjoints, remplissent ensemble la section incidente ; leurs axes sont distants de $D$). Le diviseur est **à différence de marche nulle** parce que les deux faisceaux traversent la même épaisseur de verre (géométrie symétrique du prisme) : aucune différence de marche n'est ajoutée, ce qui conserve la cohérence entre les deux voies — indispensable pour obtenir des interférences contrastées. Autre dispositif : une **lame semi-réfléchissante** inclinée à 45° ; elle n'est pas à différence de marche nulle en général (le faisceau transmis traverse une épaisseur de verre supplémentaire, d'où une différence de marche $\sim(n_p-1)e$).

### Q6
> [!INDICATION]
> Loi de Snell sur la face inclinée à $\alpha=\pi/4$ : exprimer $\tan r$ en fonction de $n_p$ seul (éliminer les sinus/cosinus avec $\sin^2+\cos^2=1$).

> [!INDICATION]
> À la limite de non-recouvrement, la géométrie de la figure 3-b relie $d_0'$, $2b$ et $\tan r$ ; la condition de séparation s'en déduit par le sens de variation de $b$.

#### Solution
Snell : $\sin r = \sin(\pi/4)/n_p = 1/(n_p\sqrt{2})$, d'où $\tan r = 1/\sqrt{2n_p^2-1}$. On pose :

$$\boxed{g(n_p) = \sqrt{2n_p^2-1}}$$

La géométrie de la figure 3-b, à la limite de non-recouvrement des deux faisceaux, conduit à :

$$\boxed{\frac{d_0'}{2b} = \frac{g(n_p)}{g(n_p)-1}}$$

Plus $b$ est grand, plus les faisceaux sont écartés : ils sont effectivement séparés si

$$\boxed{b > \frac{d_0'}{2}\,\frac{g(n_p)-1}{g(n_p)}}$$

> [!PIEGE]
> $g(n_p) = \sqrt{2n_p^2-1} > 1$ pour $n_p>1$ : la limite $g/(g-1)$ est supérieure à 1, le sens de l'inégalité se lit sur $b$ (grand $b$ = faisceaux écartés).

### Q7
> [!INDICATION]
> Appliquer (1) aux deux faisceaux F1 et F2, puis faire la différence : que reste-t-il des termes en $\vec{u}_{bd}$ ?

> [!INDICATION]
> Exprimer $\vec{u}_{be2}-\vec{u}_{be1}$ avec l'angle $\theta$ entre les deux faisceaux (géométrie symétrique de la figure 4) et projeter sur la base cartésienne.

#### Solution
D'après (1) : $f_{di} = f_e + (\vec{u}_{bd}-\vec{u}_{bei})\cdot\vec{V}/\lambda_e$. En faisant la différence, le terme en $\vec{u}_{bd}$ disparaît :

$$f_{d1}-f_{d2} = \frac{(\vec{u}_{be2}-\vec{u}_{be1})\cdot\vec{V}}{\lambda_e}$$

Avec les faisceaux symétriques par rapport à leur bissectrice (plan $(x,y)$, bissectrice selon $\vec{u}_{bx}$) : $\vec{u}_{be2}-\vec{u}_{be1} = -2\sin(\theta/2)\vec{u}_{by}$, donc :

$$\boxed{f_{d1}-f_{d2} = -\frac{2\sin(\theta/2)}{\lambda_e}\,V_y}$$

Seule la composante de $\vec{V}$ perpendiculaire à la bissectrice, dans le plan des faisceaux, intervient.

> [!METHODE]
> Le récepteur « s'efface » du battement : la fréquence de battement ne mesure que la composante de $\vec{V}$ selon $\vec{u}_{be1}-\vec{u}_{be2}$.

### Q8
> [!INDICATION]
> Les deux champs diffusés ont même amplitude et même polarisation : développer $\|\vec{E}_{d1}+\vec{E}_{d2}\|^2$ avec $e^{ia}+e^{ib} = 2\cos((a-b)/2)e^{i(a+b)/2}$.

#### Solution
$\vec{E}_{di} = E_0 e^{2i\pi f_{di}t}\vec{u}_{bx}$, donc :

$$\|\vec{E}_{d1}+\vec{E}_{d2}\|^2 = \left|e^{2i\pi f_{d1}t}+e^{2i\pi f_{d2}t}\right|^2 E_0^2 = 2E_0^2\left[1+\cos\bigl(2\pi(f_{d1}-f_{d2})t\bigr)\right]$$

Le photorécepteur mesure $I(t) = K\|\vec{E}_{d1}+\vec{E}_{d2}\|^2$, soit :

$$\boxed{I(t) = 2I_0\left[1+\cos(2\pi f_c t)\right]}$$

avec $I_0 = K E_0^2$ (intensité de chaque voie) et $f_c = |f_{d1}-f_{d2}|$ fréquence de clignotement.

### Q9
> [!INDICATION]
> $f_c = |f_{d1}-f_{d2}|$ avec le résultat de Q7 : poser $\theta/2 = 1{,}8°$ et calculer. Pourquoi un battement à $\sim10^4$ Hz est-il mesurable alors que l'écart relatif optique est $\sim10^{-9}$ ?

#### Solution
$$f_c = \frac{2\sin(1{,}8°)\times0{,}1}{5{,}2\times10^{-7}} \approx 1{,}2\times10^{4}\ \text{Hz}$$

$$\boxed{f_c \approx 1\times10^{4}\ \text{Hz}}$$

Intérêt des deux faisceaux : (i) **précision** — une fréquence de battement de l'ordre de $10^4$ Hz se compte électroniquement avec une excellente précision relative, alors que l'écart relatif sur la porteuse optique ($\sim10^{-9}$, Q3) est inaccessible en mesure directe ; (ii) **localisation** — la mesure n'a lieu que dans la zone de recouvrement des deux faisceaux, de taille définie par l'interfrange $\delta = \lambda_e/(2\sin(\theta/2)) \approx 8\times10^{-6}$ m.

### Q10
> [!INDICATION]
> Le récepteur de temps de réponse $\tau$ ne suit que les battements $f_c \lesssim 1/\tau$ : écrire $2\sin(\theta/2)|V_y|/\lambda_e \leq 1/\tau$ et isoler la vitesse.

#### Solution
$$\boxed{V_{\max} = \frac{\lambda_e}{2\tau\sin(\theta/2)}}$$

Application numérique ($\tau = 4{,}4\times10^{-9}$ s, $\theta/2 = 1{,}8°$) :

$$V_{\max} = \frac{5{,}2\times10^{-7}}{2\times4{,}4\times10^{-9}\times0{,}0314} \approx 1{,}9\times10^{3}\ \text{m/s}$$

$$\boxed{[ -V_{\max},+V_{\max}] \approx [-2\times10^{3},+2\times10^{3}]\ \text{m/s}}$$

### Q11
> [!INDICATION]
> Relire Q7 : quelle combinaison de $\vec{V}$ apparaît dans $f_c$ ? Combien de composantes indépendantes un couple de faisceaux peut-il mesurer ?

> [!INDICATION]
> Pour les trois composantes : combien de couples de faisceaux, et quelle condition sur les vecteurs $(\vec{u}_{be1}-\vec{u}_{be2})$ ?

#### Solution
$f_c$ ne dépend que de $\vec{V}\cdot(\vec{u}_{be1}-\vec{u}_{be2})$ : **une seule composante** (perpendiculaire à la bissectrice, dans le plan des faisceaux). Pour mesurer les trois composantes simultanément : trois paires de faisceaux dont les trois vecteurs $(\vec{u}_{be1}-\vec{u}_{be2})$ forment une base de l'espace (géométrie 3D, le cas échéant à trois longueurs d'onde pour distinguer les voies) — montage LDV 3D.

### Q12
> [!INDICATION]
> $I(t)$ dépend de $\cos(2\pi f_c t)$ avec $f_c = |f_{d1}-f_{d2}|$ : que vaut $\cos(2\pi(-f_c)t)$ ? Le signe de la vitesse est-il lisible ?

#### Solution
$I(t) \propto 1+\cos(2\pi f_c t)$ et le cosinus est pair : remplacer $f_{d1}-f_{d2}$ par son opposé (i.e. $V_y$ par $-V_y$) ne change pas le signal. **Le signe de la composante mesurée est perdu.** C'est le rôle de la cellule de Bragg (Q13) que de lever cette ambiguïté.

### Q13
> [!INDICATION]
> La cellule de Bragg décale F1 de $+f_B$ avant la zone de recouvrement : reprendre la différence $f_{d1}-f_{d2}$ de Q7 avec ce décalage.

> [!INDICATION]
> On veut que $V_y \in [-V_{\max}/2,+V_{\max}/2]$ corresponde bijectivement à $f_{c0} \in [0,1/\tau]$ : choisir $f_B$ pour centrer cette plage, et exprimer $V_{\max}$ avec Q10.

#### Solution
Avec la cellule de Bragg sur F1 : $f_{d1} = f_e + f_B + (\vec{u}_{bd}-\vec{u}_{be1})\cdot\vec{V}/\lambda_e$, donc :

$$\boxed{f_{c0} = \left|f_B - \frac{2\sin(\theta/2)}{\lambda_e}V_y\right|}$$

Pour que $V_y \in [-V_{\max}/2, V_{\max}/2]$ se lise bijectivement sur $f_{c0} \in [0, 1/\tau]$ (signe compris), il faut $f_B = (2\sin(\theta/2)/\lambda_e)(V_{\max}/2)$. Avec $V_{\max} = \lambda_e/(2\tau\sin(\theta/2))$ de Q10 :

$$\boxed{f_{B,\mathrm{opt}} = \frac{1}{2\tau} \approx 1\times10^{8}\ \text{Hz}}$$

Une centaine de MHz est réalisable dans certains matériaux acousto-optiques (ex. TeO$_2$) : le réglage est réaliste. Le signe de $V_y$ se lit en comparant la fréquence mesurée à $f_B$.

> [!METHODE]
> Un décalage de fréquence fixe (cellule de Bragg) transforme une mesure d'amplitude en mesure signée : la fréquence de battement devient une fonction monotone de la vitesse sur la plage utile.

#### Compléments de cours — Partie I (Doppler, optiques, battement)

**Effet Doppler à basse vitesse.** Pour $V \ll c_0$, aller-retour source fixe → particule → récepteur fixe :
$f_d \simeq f_e + (\vec{u}_{bd}-\vec{u}_{be})\cdot\vec{V}/\lambda_e$. L'écart relatif maximal est $2V/c_0 \sim 10^{-9}$ : d'où la nécessité de mesurer un battement, fréquence différence de deux voies optiques, et non la fréquence optique elle-même.

**Télescopes afocaux.** Kepler (deux convergentes, séparation $f_1'+f_2'$, grandissement $f_2'/f_1'$) ; Galilée (convergente + divergente, séparation $f_2'-|f_1'|$, même grandissement, encombrement réduit).

**Diviseur de faisceau.** Face semi-réfléchissante symétrique → deux voies de même largeur $d_0'/2$ et de même épaisseur de verre traversée (différence de marche nulle, cohérence conservée). Lame semi-réfléchissante : différence de marche non nulle en général.

**Battement.** Deux ondes de même polarisation, d'amplitudes égales $E_0$ et de fréquences $f_1, f_2$ donnent $I = 2KE_0^2[1+\cos(2\pi|f_1-f_2|t)]$ : le détecteur ne voit que l'enveloppe, à la fréquence de battement $f_c = 2\sin(\theta/2)|V_\perp|/\lambda_e$, où $V_\perp$ est la composante de $\vec{V}$ perpendiculaire à la bissectrice des faisceaux. La mesure est localisée dans le volume de recouvrement (interfrange $\lambda_e/(2\sin(\theta/2))$). Limites : temps de réponse $\tau$ du récepteur ($f_c \leq 1/\tau$), une seule composante, signe perdu (cosinus pair) — levé par une cellule de Bragg de fréquence $f_B \approx 1/(2\tau)$.

## Partie II — Application à la mesure d'un profil de Poiseuille

Écoulement stationnaire d'un liquide incompressible et visqueux dans une conduite cylindrique horizontale ; on établit le profil parabolique (Q15) et on discute le caractère laminaire et les débits expérimentaux (Q16).

**Rappels de cours.** Nombre de Reynolds $\mathrm{Re} = \rho U D/\eta$ (conduite : $D=2R$, $U = Q/(\pi R^2)$) ; laminaire si $\mathrm{Re} \lesssim 2300$. Équation de Navier-Stokes stationnaire pour un fluide incompressible : $\rho(\vec{v}\cdot\overrightarrow{\mathrm{grad}})\vec{v} = -\overrightarrow{\mathrm{grad}}p + \eta\Delta\vec{v}$ ; en écoulement unidirectionnel laminaire, le terme convectif est nul et il reste $\eta\,\Delta\vec{v} = \overrightarrow{\mathrm{grad}}p$. Continuité : $\mathrm{div}\,\vec{v}=0$. Profil de Poiseuille : $v(r) = \frac{\Delta P}{4\eta L}(R^2-r^2)$, débit $Q = \frac{\pi R^4\Delta P}{8\eta L} = \frac{\pi R^2 A}{2}$ avec $A = \Delta P R^2/(4\eta L)$.

### Q14
> [!INDICATION]
> Définir la vitesse débitante à partir de $Q$ et de la section, et le diamètre hydraulique de la conduite ; assembler $\mathrm{Re} = \rho U D/\eta$.

> [!INDICATION]
> Dans une conduite cylindrique, la valeur critique usuelle est $\mathrm{Re}_c \approx 2300$ (ordre de grandeur $2\times10^3$).

#### Solution
Avec $U = Q/(\pi R^2)$ et $D = 2R$ :

$$\boxed{\mathrm{Re} = \frac{\rho U D}{\eta} = \frac{2\rho Q}{\pi\eta R}}$$

L'écoulement est laminaire si $\mathrm{Re} < \mathrm{Re}_c \approx 2300$ (on admet $\mathrm{Re}_c \sim 2\times10^{3}$).

### Q15
> [!INDICATION]
> Justifier $v = v(r)$ : utiliser l'incompressibilité ($\mathrm{div}\,\vec{v}=0$), $v_r=0$ et l'axisymétrie.

> [!INDICATION]
> Écrire Navier-Stokes stationnaire en projection sur $x$ (le terme convectif est nul) ; reconnaître dans la force de viscosité donnée la loi de Newton $\tau = \eta\,\partial v/\partial r$. Quelle est $dp/dx$ en fonction de $\Delta P$ et $L$ ?

> [!INDICATION]
> Intégrer deux fois ; éliminer les constantes avec le profil fini en $r=0$ et l'adhérence $v(R)=0$. Calculer $Q$ par intégration sur la section.

#### Solution
Continuité : $\frac{1}{r}\frac{\partial(rv_r)}{\partial r} + \frac{\partial v_x}{\partial x} = 0$ avec $v_r = 0$ donne $\partial v/\partial x = 0$ : $v = v(r)$. Navier-Stokes stationnaire selon $x$ :

$$\eta\,\frac{1}{r}\frac{d}{dr}\left(r\frac{dv}{dr}\right) = \frac{dp}{dx} = -\frac{\Delta P}{L}$$

(la force de viscosité de l'énoncé, $2\eta\pi r_0 L\,dv/dr$, correspond au flux de quantité de mouvement à travers la surface latérale du cylindre de rayon $r_0$). Intégration (profil fini en 0, nul en $R$) :

$$v(r) = \frac{\Delta P}{4\eta L}(R^2-r^2)$$

$$\boxed{v(r) = A\left(1-\frac{r^2}{R^2}\right)\quad\text{avec}\quad q=2,\quad A = \frac{\Delta P\,R^2}{4\eta L}}$$

Débit :

$$Q = \int_0^R v(r)\,2\pi r\,dr = \frac{\pi R^2 A}{2}$$

$$\boxed{Q = \frac{\pi R^2 A}{2}}$$

> [!METHODE]
> Profil de Poiseuille : le Laplacien radial $\frac{1}{r}\frac{d}{dr}(r\frac{dv}{dr})$ s'intègre en $r\,dv/dr = -\frac{\Delta P}{2\eta L}r^2 + C_1$ ; la constante $C_1$ est nulle (profil régulier en $r=0$).

### Q16
> [!INDICATION]
> Sur la figure 5, quel profil expérimental est le plus proche de la parabole $A(1-r^2/R^2)$ ? Comment estimer le débit à partir du profil mesuré ?

> [!INDICATION]
> Calculer $\mathrm{Re}_i = 2\rho_i Q_i/(\pi\eta_i R)$ avec $R = 13$ mm ; comparer $\mathrm{Re}_2/\mathrm{Re}_1$ à débit égal grâce aux données $\rho_2 = 1{,}2\times10^3$ kg/m$^3$, $\eta_2 = 5{,}5\times10^{-3}$ Pa·s.

#### Solution
Méthode : l'écoulement le plus laminaire est celui dont le profil est le plus proche de la parabole de Poiseuille. Le débit se lit sur le profil : $Q = \pi R^2\langle v\rangle$ (et $Q = \pi R^2 v_{\max}/2$ si le profil est parabolique), avec $R = 1{,}3\times10^{-2}$ m. Ensuite :

$$\mathrm{Re}_1 \approx 5\times10^{7}\,Q_1\ (\text{SI}), \qquad \mathrm{Re}_2 \approx 1\times10^{7}\,Q_2\ (\text{SI})$$

(laminaire si $\mathrm{Re} < 2{,}3\times10^{3}$). À débit égal, $\mathrm{Re}_2/\mathrm{Re}_1 = \rho_2\eta_1/(\rho_1\eta_2) = 1{,}2/5{,}5 \approx 0{,}2$ : **la solution 2 (eau sucrée, la plus visqueuse) est nettement la plus laminaire**, d'autant que si les deux expériences sont menées à même $\Delta P$, $Q_2/Q_1 = \eta_1/\eta_2 \approx 0{,}18$ et le rapport des Reynolds tombe à $\sim 0{,}04$. Interprétation : à débit donné, plus $\eta$ est grand (et $\rho$ faible), plus $\mathrm{Re}$ est petit : la viscosité stabilise l'écoulement.

> [!PIEGE]
> La figure 5 est une image non lisible dans l'extraction textuelle : on ne lit aucun $v_{\max}$ ici. La méthode (parabole → laminaire, $Q$ par intégration du profil, $\mathrm{Re} = 2\rho Q/(\pi\eta R)$) et la comparaison par les viscosités sont solides ; les valeurs chiffrées de débit se lisent sur la figure originale.

#### Compléments de cours — Partie II (écoulement de Poiseuille)

**Régime laminaire et nombre de Reynolds.** $\mathrm{Re} = \rho U D/\eta$ ; en conduite cylindrique, transition vers $\mathrm{Re}_c \approx 2000$–$2300$. En dessous, l'écoulement est laminaire, stable et décrit par la solution de Poiseuille.

**Loi de Poiseuille.** Pour un écoulement unidirectionnel $v(r)\vec{u}_x$ stationnaire, Navier-Stokes se réduit à $\eta\frac{1}{r}\frac{d}{dr}(r v') = dp/dx = -\Delta P/L$. Avec $v(R)=0$ et $v$ finie en 0 : $v(r) = \frac{\Delta P}{4\eta L}(R^2-r^2) = A(1-r^2/R^2)$ avec $A = \frac{\Delta P R^2}{4\eta L} = \frac{2Q}{\pi R^2}$, soit $Q = \frac{\pi R^4\Delta P}{8\eta L} = \frac{\pi R^2 A}{2}$ ; la vitesse moyenne vaut donc $A/2$ (moitié du maximum au centre).

**Lecture expérimentale d'un profil.** Un profil parabolique caractérise un écoulement laminaire ; un profil aplati (en « bouchon ») caractérise un régime turbulent ($v \sim v_{\max}(1-r/R)^{1/7}$). Le débit s'obtient par $Q = \int \vec{v}\cdot d\vec{S}$.

## Partie III — Application à l'étude d'ondes acoustiques

Cette partie enchaîne : acoustique linéaire en fluide libre (Q17–Q19), guide d'onde plan et modes propres (Q20–Q23), guide circulaire et salves (Q24–Q25), production électronique des salves (Q26–Q29), puis fidélité des particules d'ensemencement (Q30–Q32).

**Rappels de cours.** Approximation acoustique : $p = P_0+p_1$, $\rho = \rho_0+\rho_1$, $v_1$, avec $|p_1|\ll P_0$, $|\rho_1|\ll\rho_0$, $v_1 \ll c$ ; équations linéarisées (Euler, continuité, $p_1 = c^2\rho_1$ avec $c^2 = (\partial p/\partial\rho)_S = \gamma P_0/\rho_0$) → équation de d'Alembert. Gaz parfait : $c = \sqrt{\gamma RT/M}$. Impédance acoustique d'une OPPM : $Z_a = p_a/v_a = \rho_0 c$ ; intensité $I = Z_a v_m^2/2$, niveau $I_{dB} = 10\log_{10}(I/I_0)$. Onde guidée entre deux plans rigides ($z=0,a$) : modes $p_n(z) = A_n\cos(n\pi z/a)$, relation de dispersion $k^2 = (\omega^2-\omega_{c,n}^2)/c^2$, $\omega_{c,n} = n\pi c/a$, $v_\varphi = \omega/k$, $v_g = d\omega/dk$, $v_\varphi v_g = c^2$. ALI idéal : en régime linéaire $v_- = v_+$ ; en saturation, sortie limitée aux tensions d'alimentation ; slew rate = pente maximale de sortie. Particule sphérique en régime de Stokes ($\mathrm{Re}_p \ll 1$) : $\vec{F} = 3\pi d_p\eta_f(\vec{v}_f-\vec{v}_p)$.

### Q17
> [!INDICATION]
> Quelles sont les trois équations de la mécanique des fluides + thermodynamique utiles ici, et quelles hypothèses de l'approximation acoustique permettent de les linéariser ?

> [!INDICATION]
> Dériver l'équation d'onde de $p_1$ : dériver la continuité en $t$, éliminer $v_1$ avec Euler, éliminer $\rho_1$ avec la loi d'état isentropique.

#### Solution
**Approximation acoustique** : perturbations petites devant les grandeurs d'équilibre ($|p_1|\ll P_0$, $|\rho_1|\ll\rho_0$, $v_1\ll c$), fluide parfait, évolution adiabatique réversible ; on linéarise. Les trois équations 1D :

$$\rho_0\frac{\partial v_1}{\partial t} = -\frac{\partial p_1}{\partial x}$$

$$\frac{\partial\rho_1}{\partial t} + \rho_0\frac{\partial v_1}{\partial x} = 0$$

$$p_1 = c^2\rho_1 \quad (c^2 = \gamma P_0/\rho_0)$$

En combinant :

$$\boxed{\frac{\partial^2 p_1}{\partial t^2} = c^2\frac{\partial^2 p_1}{\partial x^2}}$$

### Q18
> [!INDICATION]
> Exprimer $P_0$ avec l'équation d'état du gaz parfait ($P_0 = \rho_0 RT/M$) dans l'expression de $c^2$.

#### Solution
$$c^2 = \frac{\gamma P_0}{\rho_0} = \frac{\gamma RT}{M}$$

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
Euler linéarisé : $\rho_0\omega v_a = k p_a$, d'où :

$$\boxed{Z_a = \frac{p_a}{v_a} = \rho_0 c}$$

$I = \langle p_1 v_1\rangle = \frac{p_a v_a}{2} = \frac{Z_a v_m^2}{2}$, donc :

$$\boxed{I_{dB} = 10\log_{10}\left(\frac{Z_a v_m^2}{2I_0}\right)}$$

À 120 dB, $I = 10^{-12}\times10^{12} = 1$ W/m$^2$ ; avec $Z_a = \rho_0 c \approx 4{,}1\times10^{2}$ kg·m$^{-2}$·s$^{-1}$ :

$$v_m = \sqrt{\frac{2}{4{,}1\times10^{2}}} \approx 7\times10^{-2}\ \text{m/s}$$

$$\boxed{v_m \approx 7\times10^{-2}\ \text{m/s}}$$

Le vélocimètre convient : $v_m \ll V_{\max} \approx 2\times10^{3}$ m/s, et le battement correspondant $f_c \approx 2\sin(1{,}8°)\,v_m/\lambda_e \approx 8\times10^{3}$ Hz est très inférieur à $1/\tau \approx 2\times10^{8}$ Hz.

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

Paroi rigide : $v_z = 0$ entraîne $\partial p_1/\partial z = 0$ (Euler selon $z$) en $z=0$ et $z=a$. Les solutions $A\cos(k_z z)+B\sin(k_z z)$ vérifient $B=0$ et $\sin(k_z a)=0$, soit $k_z = n\pi/a$ :

$$\boxed{p_n(z) = A_n\cos\left(\frac{n\pi z}{a}\right),\quad n\in\mathbb{N}}$$

Le mode fondamental est $n=0$ : c'est le seul de pulsation de coupure nulle ($\omega_{c,0}=0 < \omega_{c,1}$, voir Q22) ; il se propage à toute fréquence avec un profil uniforme $p_0 = A_0$ (onde plane dans le guide). Les modes $n\geq 1$ ont une coupure strictement positive et un profil présentant $n$ nœuds.

### Q22
> [!INDICATION]
> Avec $k_z = n\pi/a$, écrire la relation de dispersion $k^2 = (\omega^2-\omega_{c,n}^2)/c^2$ et en déduire la pulsation de coupure. Quelles sont $v_\varphi = \omega/k$ et $v_g = d\omega/dk$ ?

> [!INDICATION]
> Commenter les limites $\omega \to \omega_{c,n}$ et $\omega \gg \omega_{c,n}$, et le produit $v_\varphi v_g$.

#### Solution
$$k^2 = \frac{\omega^2-\omega_{c,n}^2}{c^2}, \qquad \omega_{c,n} = \frac{n\pi c}{a}$$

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
> Durée d'une salve : 4 périodes à 40 kHz. Chaque mode arrive avec son retard $L/v_{g,nm}$ ; les paquets sont résolus si l'écart maximal des retards dépasse la durée de la salve.

> [!INDICATION]
> Calculer $v_{g,nm} = c\sqrt{1-(\mu_{nm}c/(a\omega))^2}$ pour les quatre modes de Q24, puis $L > \tau_s/(1/v_{g,\min}-1/v_{g,\max})$.

#### Solution
Durée des salves : $\tau_s = 4/f = 1\times10^{-4}$ s. Avec $\omega = 2\pi f$ et $c/(a\omega) \approx 0{,}25$ :

| Mode | $\mu_{nm}$ | $v_g$ (m/s) |
|---|---|---|
| $(0,1)$ | 0 | $3{,}4\times10^{2}$ |
| $(1,1)$ | 1,8 | $3{,}1\times10^{2}$ |
| $(2,1)$ | 3,1 | $2{,}2\times10^{2}$ |
| $(0,2)$ | 3,8 | $1{,}1\times10^{2}$ |

Les paquets sont résolus en sortie si $L(1/v_{g,\min}-1/v_{g,\max}) > \tau_s$ :

$$L > \frac{1\times10^{-4}}{\frac{1}{1{,}1\times10^{2}}-\frac{1}{3{,}4\times10^{2}}} \approx 1{,}7\times10^{-2}\ \text{m}$$

$$\boxed{L \gtrsim 2\times10^{-2}\ \text{m}}$$

> [!METHODE]
> Deux paquets d'ondes de durées $\tau_s$ sont résolus si leurs temps d'arrivée diffèrent de plus de $\tau_s$ : c'est la dispersion du guide ($v_g$ décroissante avec la fréquence de coupure) qui sépare les modes.

### Q26
> [!INDICATION]
> Le montage de la figure 7 est un ALI en régime linéaire : appliquer $v_-=v_+$ et la loi des nœuds en $v_-$ pour exprimer $s_1$ en fonction du rapport des résistances.

> [!INDICATION]
> Pour inverser le signe de la sortie sans changer son amplitude : un second ALI inverseur à deux résistances égales en cascade.

#### Solution
Montage inverseur de la figure 7 (ALI idéal, contre-réaction par $R_2$, entrée $e_1$ par $R_1$) :

$$s_1 = -\frac{R_2}{R_1}\,e_1$$

Un second étage ALI inverseur, à deux résistances égales $R$, donne $s = -s_1 = (R_2/R_1)e_1$. (Figure 7 = image non lisible dans l'extraction : lecture standard du montage inverseur, cohérente avec la suite ; voir revue.)

### Q27
> [!INDICATION]
> Avec $R = R_1 = R_2$ et les deux entrées $e_1$, $e_2$, le montage devient un sommateur : exprimer $s(t)$ ; quelles sont les périodes de $e_1$ (40 kHz) et de $e_2$ (5 kHz), et les amplitudes (crête-à-crête → amplitude) ?

> [!INDICATION]
> Tracer sur $4\times10^{-4}$ s : repérer les fronts de $e_2$ (sauts de 12 V), les extrema de la sinusoïde (±10 V) et les passages par zéro de $e_1$ (±6 V). Y a-t-il saturation avec $\pm15$ V ?

#### Solution
Le sommateur délivre (à un signe près selon l'étage retenu) :

$$s(t) = e_1(t)+e_2(t) = 4\sin(2\pi f_1 t)\pm6\ \text{V}$$

Sur $4\times10^{-4}$ s = 2 périodes de $e_2$ ($T_2 = 2\times10^{-4}$ s) = 16 périodes de $e_1$ ($T_1 = 2{,}5\times10^{-5}$ s) : sinusoïde de période 25 µs, amplitude 4 V, posée sur le créneau $\pm6$ V de période 200 µs. Points remarquables : sauts de 12 V aux fronts de $e_2$ à $t = k\times10^{-4}$ s ; extrema à $\pm10$ V ; valeur $\pm6$ V aux passages par zéro de $e_1$ ($t = k\times1{,}25\times10^{-5}$ s). Pas d'écrêtage car $|s|\leq10$ V $< 15$ V.

### Q28
> [!INDICATION]
> Alimentation 0/15 V : les saturations sont 0 V et +15 V. Dans quelle demi-période de $e_2$ la sortie demandée est-elle négative (donc écrêtée à 0) ?

> [!INDICATION]
> Décrire l'allure obtenue : quelles salves, de quelle durée, à quelle cadence ? L'objectif « trains de sinusoïdes à 40 kHz » est-il atteint ?

#### Solution
Avec 0/15 V, la sortie est limitée à $[0, 15]$ V. Quand $e_2 = -6$ V, $s = e_1-6 \in [-10,-2]$ V : écrêtage à **0**. Quand $e_2 = +6$ V, $s = e_1+6 \in [2,10]$ V : la sinusoïde passe. On obtient donc des **salves de sinusoïdes à 40 kHz** (amplitude 4 V, 4 périodes par salve, durée $10^{-4}$ s), répétées à 5 kHz et séparées par des plateaux à 0 V. L'objectif d'un générateur de salves semble **atteint** (les salves sont simplement centrées sur +6 V).

### Q29
> [!INDICATION]
> Slew rate $SR = 0{,}5$ V/µs : pente maximale de sortie. Quelle pente maximale exige la composante à 40 kHz d'amplitude 4 V ($A\omega$) ? Et les fronts de 12 V ?

> [!INDICATION]
> Comment réduire la pente requise sans changer de composant : sur quoi agir (amplitude de $e_1$, gain) ? Seuil $A \leq SR/(2\pi f_1)$.

#### Solution
$SR = 5\times10^{5}$ V/s. La sinusoïde de 4 V à 40 kHz exige $A\omega = 4\times2\pi\times4\times10^{4} \approx 1\times10^{6}$ V/s $> SR$ (et un front de 12 V demanderait 24 µs) : pics aplatis (allure triangulaire), fronts adoucis — **le signal est déformé**. Sans changer de composant, on atténue $e_1$ pour que $A\omega \leq SR$, soit $A \leq SR/(2\pi f_1) \approx 2$ V (crête-à-crête $\leq 4$ V), ou on réduit le gain du montage.

> [!PIEGE]
> Le slew rate ne dépend pas du gain en boucle fermée : seule compte la pente de la sortie ; c'est l'amplitude du signal de sortie qu'il faut limiter.

### Q30
> [!INDICATION]
> Former le nombre de Reynolds de la particule dans l'écoulement relatif : $\mathrm{Re}_p = \rho_f|\vec{v}_f-\vec{v}_p|d_p/\eta_f$ avec des valeurs typiques ($|v_{rel}| \sim 0{,}1$ m/s). Que vaut-il ? Quelle loi de traînée en découle ?

#### Solution
$$\mathrm{Re}_p = \frac{\rho_f|\vec{v}_f-\vec{v}_p|d_p}{\eta_f} \approx \frac{1{,}2\times0{,}1\times10^{-6}}{1{,}8\times10^{-5}} \approx 7\times10^{-3} \ll 1$$

Écoulement rampant autour de la sphère : loi de Stokes,

$$\boxed{\vec{F} = 3\pi d_p\eta_f(\vec{v}_f-\vec{v}_p)}$$

### Q31
> [!INDICATION]
> PFD sur la particule (masse $m_p = \rho_p\pi d_p^3/6$), seule force = Stokes. Passer en notation complexe à la fréquence $f$ : quelle équation du premier ordre obtient-on ? Mettre sous la forme $1/(1+i f/f_0)$.

#### Solution
$$m_p\frac{d\vec{v}_p}{dt} = 3\pi d_p\eta_f(\vec{v}_f-\vec{v}_p)$$

En harmonique : $i\omega m_p\tilde{v}_p = 3\pi d_p\eta_f(\tilde{v}_f-\tilde{v}_p)$, d'où :

$$\boxed{\frac{\tilde{v}_p}{\tilde{v}_f} = \frac{1}{1+i f/f_0}}$$

avec $f_0 = \frac{3\pi d_p\eta_f}{2\pi m_p} = \frac{9\eta_f}{\pi\rho_p d_p^2}$ :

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

**Acoustique linéaire.** $p_1 = c^2\rho_1$, $c^2 = \gamma P_0/\rho_0$ ; gaz parfait : $c = \sqrt{\gamma RT/M}$ ($\approx 340$ m/s dans l'air à 20 °C). OPPM : $Z_a = \rho_0 c \approx 410$ kg·m$^{-2}$·s$^{-1}$ ; $I = Z_a v_m^2/2$ ; $I_{dB} = 10\log_{10}(I/I_0)$, donc $v_m = \sqrt{2I_0 10^{I_{dB}/10}/Z_a}$ (à 120 dB : $v_m \approx 7\times10^{-2}$ m/s).

**Guide d'onde plan.** Modes $p_n(z) = A_n\cos(n\pi z/a)$ (conditions de Neumann aux parois rigides) ; dispersion $k^2 = (\omega^2-\omega_{c,n}^2)/c^2$ avec $\omega_{c,n} = n\pi c/a$ ; $v_\varphi = c/\sqrt{1-(\omega_c/\omega)^2} \geq c$, $v_g = c\sqrt{1-(\omega_c/\omega)^2} \leq c$, $v_\varphi v_g = c^2$. Mode unique si $\lambda > 2a$. Guide circulaire : coupures $\omega_{c,nm} = \mu_{nm}c/a$ ; à 40 kHz dans un tuyau de 11 mm de diamètre, seuls $(0,1)$, $(1,1)$, $(2,1)$, $(0,2)$ se propagent ; la dispersion des vitesses de groupe permet de résoudre les salves si $L \gtrsim 2\times10^{-2}$ m.

**Production des salves (ALI).** Sommateur inverseur : $s = -R(e_1/R_1+e_2/R_2)$ ; avec $R=R_1=R_2$ et $e_1$ sinusoïdale 40 kHz, $e_2$ créneau 5 kHz : $s = \pm(e_1+e_2)$, sans écrêtage sous $\pm15$ V ($|s|\leq10$ V). En alimentation 0/15 V, les alternances négatives sont écrêtées à 0 : on obtient des salves de 40 kHz (4 périodes, cadence 5 kHz). Le slew rate (0,5 V/µs pour le LM741) limite la pente de sortie : une sinusoïde de amplitude $A$ à la fréquence $f$ exige $A\,2\pi f \leq SR$, soit $A \lesssim 2$ V à 40 kHz ; au-delà, les pics sont aplatis.

**Particule traceuse.** $\mathrm{Re}_p = \rho_f|\vec{v}_{rel}|d_p/\eta_f \ll 1$ → Stokes. Équation du mouvement → passe-bas du premier ordre : $\tilde{v}_p/\tilde{v}_f = 1/(1+if/f_0)$, $f_0 = 9\eta_f/(\pi\rho_p d_p^2) \approx 5\times10^{4}$ Hz pour $d_p = 1$ µm dans l'air. Erreur < 1 % pour $f \lesssim 7$ kHz ; $\sim 20\%$ d'erreur à 40 kHz.

## Bilan

**Méthodes à retenir.**

- Doppler à un faisceau puis battement à deux faisceaux : $f_d \simeq f_e + (\vec{u}_{bd}-\vec{u}_{be})\cdot\vec{V}/\lambda_e$ ; la mesure de vitesse repose sur la fréquence de battement $f_c = 2\sin(\theta/2)|V_\perp|/\lambda_e$, localisée dans le volume de recouvrement (interfrange $\lambda_e/(2\sin(\theta/2))$). Limites : récepteur ($f_c \leq 1/\tau$ → $V_{\max} = \lambda_e/(2\tau\sin(\theta/2)) \approx 2\times10^{3}$ m/s), une seule composante, signe perdu ; la cellule de Bragg ($f_B = 1/(2\tau) \approx 10^{8}$ Hz) rend la mesure signée (Q1–Q13).
- Optique géométrique : télescope afocal (Kepler/Galilée), grandissement $f_2'/f_1'$, encombrement réduit en Galilée ; diviseur à différence de marche nulle ; Snell à 45° : $g(n_p) = \sqrt{2n_p^2-1}$ (Q4–Q6).
- Poiseuille : $\mathrm{Re} = 2\rho Q/(\pi\eta R)$ (laminaire < 2300), $v(r) = A(1-r^2/R^2)$, $A = \Delta P R^2/(4\eta L)$, $Q = \pi R^2A/2$ ; le profil le plus parabolique est le plus laminaire ; la viscosité la plus grande donne le plus petit $\mathrm{Re}$ (Q14–Q16).
- Acoustique linéaire : $c = \sqrt{\gamma RT/M} \approx 3\times10^{2}$ m/s, $Z_a = \rho_0 c$, $I_{dB} = 10\log_{10}(Z_a v_m^2/2I_0)$ ($v_m \approx 7\times10^{-2}$ m/s à 120 dB, mesurable au vélocimètre) (Q17–Q19).
- Guide d'onde plan : modes $p_n = A_n\cos(n\pi z/a)$, $\omega_{c,n} = n\pi c/a$, $v_\varphi v_g = c^2$, $v_\varphi\geq c \geq v_g$, mode unique si $\lambda > 2a$ ; guide circulaire : coupures $\mu_{nm}c/a$, salves résolues si $L \gtrsim \tau_s/(1/v_{g,\min}-1/v_{g,\max}) \approx 2\times10^{-2}$ m (Q20–Q25).
- Électronique : sommateur ALI $s = -R(e_1/R_1+e_2/R_2)$ ; alimentation 0/15 V → écrêtage d'une alternance → salves de sinusoïdes ; slew rate $SR$ : condition $A\,2\pi f \leq SR$ (soit $A \lesssim 2$ V à 40 kHz) pour éviter la distorsion (Q26–Q29).
- Particule traceuse : passe-bas du premier ordre, $\tilde{v}_p/\tilde{v}_f = 1/(1+if/f_0)$, $f_0 = 9\eta_f/(\pi\rho_p d_p^2) \approx 5\times10^{4}$ Hz ; erreur < 1 % sous $\approx 7$ kHz, $\approx 20\%$ à 40 kHz : traceurs d'infrasons/audible, pas d'ultrasons (Q30–Q32).

**Pré-requis à revoir** : effet Doppler et interférences ; télescope afocal et réfraction ; Navier-Stokes et Poiseuille ; équation d'onde, ondes guidées et dispersion (vitesses de phase/groupe) ; ALI (linéaire, saturation, slew rate) ; dynamique du point avec traînée de Stokes.

**Questions classiques transposables** : Q7–Q9 (battement Doppler, cœur du sujet), Q10/Q13 (plage de vitesses et cellule de Bragg), Q15 (Poiseuille), Q21–Q22 (modes d'un guide et dispersion), Q25 (résolution temporelle de paquets d'ondes), Q27–Q28 (salves par écrêtage), Q29 (slew rate), Q31–Q32 (particule = filtre passe-bas).

**Limites** : les questions appuyées sur les figures 3-b, 4, 5 et 7 (images non OCRisées dans la source) ont été traitées par la méthode et les réponses déductibles du texte ; aucune lecture graphique n'a été inventée — la revue détaille ces points.
