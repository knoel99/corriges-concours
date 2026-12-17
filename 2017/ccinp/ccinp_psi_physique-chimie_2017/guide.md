# CCINP PSI — Physique-chimie 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique de Physique-Chimie de la filière PSI du concours CCINP, session 2017 (mercredi 3 mai, 8 h – 12 h, durée 4 h, **calculatrices autorisées**). Le sujet comporte **quatre parties indépendantes** — poids respectifs ≈ 30 %, 15 %, 38 %, 17 % — et **30 questions**, avec des données en fin de sujet (célérité de la lumière, masses molaires de Sn et Bi, température de fusion de l'eutectique Sn 96,5 – Ag 3,5, potentiels standard de Ag⁺/Ag et Sn⁴⁺/Sn, formules trigonométriques, séries de Fourier de deux signaux créneaux).

**Découpage et notions mobilisées** :

- **Partie I — Actionneur électromécanique linéaire synchrone (Q1–Q11, ≈ 30 %)** : électromagnétisme (théorème d'Ampère sur une ligne de champ moyenne, milieu magnétique linéaire, conservation du flux de $\vec{B}$), onde progressive, force de Laplace sur un dipôle, condition de synchronisme d'une machine synchrone ;
- **Partie II — Pilotage de l'actionneur (Q12–Q15, ≈ 15 %)** : électronique de puissance (onduleur de tension en pont en H, signaux créneaux), quadrature de phase, décomposition en harmoniques, commande décalée à trois niveaux ;
- **Partie III — Soudure de la connectique (Q16–Q27, ≈ 38 %)** : diagrammes binaires solide-liquide (eutectique, courbes de refroidissement, règle des moments), oxydoréduction et corrosion (pile d'aération différentielle, passivation), thermique (conduction, loi de Newton, bilan à température constante) ;
- **Partie IV — Capteur optique de position (Q28–Q30, ≈ 17 %)** : oscillateur bouclé (condition de Barkhausen), ondes stationnaires dans une cavité (analogie corde vibrante), dilatation thermique.

**Difficulté et gestion du temps** : 4 h pour 30 questions, donc environ 8 minutes par question en moyenne. Les questions courtes à ne pas manquer : Q1–Q5 (électromagnétisme direct), Q9 et Q29 (applications numériques guidées), Q16–Q17, Q19, Q21 (diagramme binaire), Q28 (oscillateur). La partie III est la plus lourde (38 %) : y consacrer un peu plus de la moitié du temps. **Questions pièges** : Q11 (synchronisme), Q14 (les harmoniques 3 et 5 battent toutes deux à $4f_s$), Q20 (règle des moments), Q30 (signe de la variation de fréquence).

**Limite de la source** : extraction texte sans OCR fiable des figures (figures 1 à 11). Pour les allures graphiques, le tracé est décrit en bloc texte ; pour les lectures sur le diagramme Bi–Sn, la méthode est donnée et la valeur déductible du texte est indiquée. Les limites sont signalées dans la revue.

## Partie I — Principe de l'actionneur électromécanique linéaire synchrone

I.1 (Q1–Q6) : multi-pôle magnétique et champ dans l'entrefer ; I.2 (Q7) : multi-pôle quasi-sinusoïdal ; I.3 (Q8–Q9) : onde magnétique progressive ; I.4 (Q10–Q11) : force sur la spire mobile et synchronisme.

**Rappel de cours** : en ARQS, dans un milieu magnétique, c'est le champ d'excitation $\vec{H}$ qui vérifie le théorème d'Ampère avec les seuls courants libres ($\vec{\nabla}\wedge\vec{H} = \vec{j}$) ; le champ $\vec{B}$ vérifie toujours $\vec{\nabla}\cdot\vec{B} = \vec{0}$ (continuité de la composante normale de $\vec{B}$ à une interface). Lois de comportement : $B = \mu_0 H$ dans le vide/air, $B = \mu_0\mu_r H$ dans un matériau magnétique doux linéaire. Une onde progressive $f(x-vt)$ se propage vers les $x$ croissants à la vitesse $v$.

### Q1
> [!INDICATION]
> Quelles sont les unités SI usuelles d'une inductance par unité de longueur pour $\mu_0$ ? $\mu_r$ est un rapport : a-t-il une unité ?

> [!INDICATION]
> Pour l'ordre de grandeur de $\mu_r$ du fer doux, penser aux perméabilités relatives usuelles des matériaux ferromagnétiques doux (pas l'aimant permanent, pas l'air).

#### Solution
- $\mu_0$ (perméabilité magnétique du vide) s'exprime en **H·m⁻¹** (henry par mètre), soit aussi N·A⁻² ou T·m·A⁻¹ ;
- $\mu_r$ est **sans unité** (rapport de deux perméabilités) ;
- pour le fer doux, $\mu_r$ est de l'ordre de $10^3$ (typiquement $10^2$ à $10^4$ selon les alliages).

### Q2
> [!INDICATION]
> Recenser les invariances de la géométrie : quelle est la direction des conducteurs ? Les plaques sont-elles infinies dans les autres directions ?

> [!INDICATION]
> Une invariance par translation selon une direction impose l'indépendance des champs vis-à-vis de cette coordonnée. Quelles coordonnées restent-il ? Y a-t-il périodicité selon $x$ ?

#### Solution
La géométrie est invariante par translation selon $\vec{e_z}$ (conducteurs infiniment longs selon $z$, plaques infinies) et, à l'intérieur de l'entrefer, selon $\vec{e_y}$ (plaques parallèles, entrefer constant). Les champs ne dépendent donc que de $x$, avec une **périodicité $2L$** selon $x$ (deux conducteurs voisins portent des courants opposés) :

$\vec{B} = \vec{B}(x)$ et $\vec{H} = \vec{H}(x)$.

> [!METHODE]
> Analyse d'invariances : translation selon une direction ⇒ indépendance selon cette coordonnée ; répétition d'un motif selon $x$ ⇒ périodicité, pas invariance.

### Q3
> [!INDICATION]
> En ARQS et en milieu magnétique, quelle équation de Maxwell fait intervenir $\vec{H}$ et les courants libres ?

> [!INDICATION]
> Appliquer le théorème d'Ampère à la ligne de champ moyenne fermée (longueur $2e$ dans l'air, $l_{fer}$ dans le fer) : quel courant est enlacé ? Quels segments contribuent, avec quelle norme de $\vec{H}$ supposée uniforme ?

#### Solution
Dans l'approximation des régimes quasi-stationnaires, l'équation de Maxwell-Ampère dans un milieu magnétique ne fait intervenir que les courants libres :

$$\vec{\nabla}\wedge\vec{H} = \vec{j}$$

Appliquée à la ligne de champ moyenne fermée, qui enlace un seul conducteur (courant enlacé $I$), avec $\vec{H}$ uniforme par morceaux :

$$\oint \vec{H}\cdot\vec{dl} = I$$

$$\boxed{2e\,H_{air} + l_{fer}\,H_{fer} = I}$$

> [!PIEGE]
> Ne pas écrire $\vec{\nabla}\wedge\vec{B} = \mu_0\vec{j}$ ici : en milieu magnétique, c'est $\vec{H}$ qui est lié aux courants libres ; les courants liés (aimantation) sont déjà dans $\vec{H}$.

### Q4
> [!INDICATION]
> Dans un tube de champ, que vaut le flux de $\vec{B}$ d'une section à l'autre ? Quelle équation de Maxwell exprime l'absence de « charges magnétiques » ?

> [!INDICATION]
> Au passage d'une interface, quelle composante de $\vec{B}$ est continue ?

#### Solution
C'est la **conservation du flux magnétique** : dans un tube de champ, le flux $B\,S$ est conservé. L'équation de Maxwell qui la traduit est :

$$\vec{\nabla}\cdot\vec{B} = \vec{0}$$

Elle implique la continuité de la composante normale de $\vec{B}$ à l'interface fer-air, d'où :

$$\boxed{B_{fer} = B_{air} = B}$$

### Q5
> [!INDICATION]
> Écrire les lois de comportement $B(H)$ dans l'air puis dans le fer, puis éliminer $H_{air}$ et $H_{fer}$ entre Q3 et Q4.

> [!INDICATION]
> Le terme $l_{fer}/\mu_r$ est négligeable devant $2e$ : que devient l'expression de $B$ ? $B$ croît-il avec l'entrefer $e$ ?

#### Solution
Lois de comportement :

$$B = \mu_0 H_{air}$$

$$B = \mu_0\,\mu_r\,H_{fer}$$

En reportant dans la relation de Q3–Q4 :

$$B\left(2e + \frac{l_{fer}}{\mu_r}\right) = \mu_0 I$$

Comme $l_{fer}/\mu_r \ll e$ :

$$\boxed{B \approx \frac{\mu_0 I}{2e}}$$

Le champ étant inversement proportionnel à l'entrefer, on a intérêt à un entrefer **réduit** (limité toutefois par les contraintes mécaniques).

> [!METHODE]
> Circuit magnétique à entrefer : la réluctance de l'entrefer ($e/\mu_0 S$) domine celle du fer ($l_{fer}/\mu_0\mu_r S$) quand $\mu_r$ est grand — c'est le « tout se passe dans l'entrefer ».

### Q6
> [!INDICATION]
> Quel est le signe du champ dans l'entrefer entre deux conducteurs voisins de courants opposés ? Que se passe-t-il au voisinage de chaque conducteur ?

> [!INDICATION]
> Le motif se répète tous les deux conducteurs : quelle périodicité pour $B(x)$ ? Quelle amplitude (Q5) ?

#### Solution
Entre deux conducteurs voisins parcourus par des courants opposés, les contributions s'ajoutent et le champ est approximativement uniforme, dirigé selon $+\vec{e_y}$ ; il change de signe au voisinage de chaque conducteur. $B(x)$ est un **signal créneau périodique de période $2L$**, alternant $+B_0$ et $-B_0$ avec $B_0 = \mu_0 I/(2e)$ :

```text
B(x)
+B0 |█████     |█████     |█████
    |    |     |    |     |    |
  0 +----+-----+----+-----+----+--→ x
    |    |     |    |     |    |
−B0 |    |█████|    |█████|    |
    0    L    2L   3L    4L   5L
```

### Q7
> [!INDICATION]
> Avec trois conducteurs par groupement, répartis sur $\Delta L < L/4$, les « sauts » du créneau sont remplacés par des transitions douces : quelle allure recognable obtient-on ?

> [!INDICATION]
> Périodicité et amplitude par rapport à Q6 ? En quelle phase par rapport aux groupements centrés en $-L/2$ et $L/2$ ?

#### Solution
Les discontinuités du créneau sont lissées : $B(x)$ est **quasi sinusoïdale**, de période $2L$, d'amplitude voisine de $B_0$, en phase avec $\cos(\pi x/L)$ (positive centrée en $x=0$, négative centrée en $x=L$) :

```text
B(x) ≈ B0 cos(πx/L)
+B0 |   ╭──╮        ╭──╮
  0 |──╯    ╰──────╯    ╰──→ x
−B0 |        ╰──╮
    +--+---+---+---+---+--→
     −L/2  0  L/2  L  3L/2
```

> [!METHODE]
> L'adage du sujet : « en choisissant bien le nombre et la répartition des conducteurs, le champ est sinusoïdal » — c'est le principe du bobinage réparti des machines électriques (réduction des harmoniques d'encoche).

### Q8
> [!INDICATION]
> Exprimer $\cos(\pi(x-L/2)/L)$ à l'aide d'une formule de trigonométrie. Puis sommer $\vec{B}_1 + \vec{B}_2$ avec les formules d'addition fournies en données.

> [!INDICATION]
> On reconnaît $\cos(\omega_s t - kx)$ : quel $k$ ? Sens de propagation et vitesse de phase $v_s = \omega_s/k$ ?

#### Solution
On a $\cos\!\left(\dfrac{\pi(x-L/2)}{L}\right) = \sin\!\left(\dfrac{\pi x}{L}\right)$, d'où :

$$\vec{B}(x,t) = K I_s\left[\cos(\omega_s t)\cos\!\left(\frac{\pi x}{L}\right) + \sin(\omega_s t)\sin\!\left(\frac{\pi x}{L}\right)\right]\vec{e_y}$$

$$\boxed{\vec{B}(x,t) = K I_s \cos(\omega_s t - kx)\,\vec{e_y}, \qquad k = \frac{\pi}{L}}$$

C'est une **onde plane progressive sinusoïdale** vers les $x$ croissants, de vitesse :

$$\boxed{v_s = \frac{\omega_s}{k} = \frac{\omega_s L}{\pi}}$$

### Q9
> [!INDICATION]
> Pour inverser le sens de propagation, il faut changer le signe devant $kx$ : que faut-il échanger entre les deux alimentations (quel courant dans quel multi-pôle) ?

> [!INDICATION]
> Application numérique : exprimer $L$ en fonction de $v_s$ et $f_s$ (avec $\omega_s = 2\pi f_s$), puis convertir 500 km/h en m/s.

#### Solution
Il faut inverser le déphasage entre les deux phases, c'est-à-dire **permuter les alimentations des deux multi-pôles** (échanger $i_1$ et $i_2$) : on obtient $\cos(\omega_s t + kx)$, onde progressive vers les $x$ décroissants.

Application numérique : $v_s = 500$ km/h $= 138{,}9$ m/s, $f_s = 100$ Hz, et $v_s = 2f_s L$ :

$$L = \frac{v_s}{2 f_s}$$

$$\boxed{L = \frac{138{,}9}{2\times 100} \approx 0{,}69\ \text{m}}$$

> [!PIEGE]
> Erreur classique : oublier le facteur 2 ($v_s = \omega_s/k = 2\pi f_s L/\pi = 2f_sL$). Toujours convertir les km/h en m/s avant le calcul.

### Q10
> [!INDICATION]
> La force donnée fait intervenir $\partial\vec{B}/\partial x$ au centre du dipôle : dériver $\cos(\omega_s t - kx)$ par rapport à $x$ (attention au signe), puis évaluer en $x(t) = x_0 + vt$.

#### Solution
Avec $\vec{M} = 2LbI\,\vec{e_y}$ et $\partial B_y/\partial x = B_0 k\sin(\omega_s t - kx)$ :

$$F_x(t) = M\,\frac{\partial B_y}{\partial x}\bigg|_{x=x(t)}$$

$$\boxed{F_x(t) = 2bL\,I\,B_0\,k\,\sin\!\big((\omega_s - kv)\,t - kx_0\big)}$$

> [!PIEGE]
> Le signe de la dérivée : $\partial\cos(\omega_s t - kx)/\partial x = +k\sin(\omega_s t - kx)$ (le $-kx$ donne un $+$ à la dérivation).

### Q11
> [!INDICATION]
> Analogie machine synchrone : pour que la force ait une valeur moyenne non nulle, le mobile doit suivre l'onde, c'est-à-dire $v = v_s$. Que devient alors $F_x(t)$ ?

> [!INDICATION]
> $F_x$ est alors constante, proportionnelle à $\sin(kx_0)$ : pour quelle valeur de $kx_0$ le sinus vaut-il $\pm 1$ ? Exprimer $x_0$ avec $k$ (sachant $k = \pi/L$).

#### Solution
Au **synchronisme** $v = v_s = \omega_s/k$, le terme $(\omega_s - kv)t$ s'annule et la force est constante :

$$\boxed{\vec{F} = -2bL\,I\,B_0\,k\,\sin(kx_0)\,\vec{e_x}}$$

$|F_x|$ est maximale pour $kx_0 = \pm\pi/2$, soit :

$$\boxed{x_0 = \pm\frac{\pi}{2k} = \pm\frac{L}{2} \quad (\text{à } L \text{ près})}$$

> [!METHODE]
> Condition de synchronisme : le rotor (ici la spire) tourne/advance à la vitesse du champ tournant ; sinon la force moyenne est nulle (régime asynchrone).

#### Compléments de cours — Partie I (électromagnétisme de l'entrefer et onde progressive)

**Théorème d'Ampère en milieu magnétique.** En ARQS, $\vec{\nabla}\wedge\vec{H} = \vec{j}_{libre}$ : sur un contour fermé, $\oint\vec{H}\cdot\vec{dl} = \sum I_{enlacés}$ (courants libres). C'est $\vec{B}$ qui vérifie $\vec{\nabla}\cdot\vec{B} = \vec{0}$, d'où la continuité de $B_n$ à toute interface (conservation du flux dans un tube de champ). Avec $B = \mu_0 H$ (air) et $B = \mu_0\mu_r H$ (fer), le théorème d'Ampère sur la ligne moyenne donne $2eH_{air} + l_{fer}H_{fer} = I$, et comme $l_{fer}/\mu_r \ll e$, on néglige le fer : $B \approx \mu_0 I/(2e)$ (Q3–Q5). Le champ d'un multi-pôle à un conducteur par pôle est un créneau de période $2L$ (Q6) ; réparti sur plusieurs conducteurs, il devient quasi sinusoïdal (Q7).

**Onde progressive créée par deux pôles en quadrature.** Deux multi-pôles décalés de $L/2$, alimentés en quadrature de phase ($i_1 = I_s\cos\omega_s t$, $i_2 = I_s\sin\omega_s t$), créent $\vec{B} = KI_s\cos(\omega_s t - kx)\vec{e_y}$ avec $k = \pi/L$ : onde progressive vers $+x$, de vitesse $v_s = \omega_s/k = 2f_sL$ (Q8–Q9). Permuter les phases inverse le sens.

**Force sur un dipôle et synchronisme.** Pour un dipôle $\vec{M}$ placé dans un champ non uniforme, $\vec{F} = (\vec{M}\cdot\vec{\nabla})\vec{B}$, ici $F_x = M\,\partial B_y/\partial x$ (Q10). Si le dipôle se déplace à $v \neq v_s$, la force oscille à la pulsation $\omega_s - kv$ et sa valeur moyenne est nulle ; au synchronisme $v = v_s$, $F_x = -2bLIB_0k\sin(kx_0)$ est constante, maximale pour $x_0 = \pm\pi/(2k)$ (Q11) — exactement comme le couple d'une machine synchrone, nul hors synchronisme.

## Partie II — Pilotage de l'actionneur synchrone

II.1 (Q12–Q13) : onduleurs de tension et commande des deux phases ; II.2 (Q14–Q15) : contenu harmonique de la force et commande décalée.

**Rappel de cours** : un pont en H (quatre interrupteurs K_a, K_b, K_c, K_d autour de la charge) fournit $u = +U$ quand les interrupteurs « diagonale » K_a et K_d sont fermés, $u = -U$ quand K_b et K_c le sont. Un signal créneau symétrique de période $T$ a une série de Fourier en sinus impairs ; la commande « décalée » à trois niveaux (donnée « signal 1 » en fin de sujet) a des harmoniques impairs pondérés par $\cos(n\alpha\pi)$. Deux phases en quadrature ($\pm T/4$) créent les deux sens de propagation de l'onde (Partie I).

### Q12
> [!INDICATION]
> Quelles paires d'interrupteurs fermés donnent $u_1 = +U$, puis $u_1 = -U$ ? Relier aux intervalles de fermeture donnés.

#### Solution
K1a et K1d fermés sur $[0, T/2]$ ⇒ $u_1 = +U$ ; K1b et K1c fermés sur $[T/2, T]$ ⇒ $u_1 = -U$. $u_1(t)$ est un **signal créneau symétrique** de période $T$, de valeur moyenne nulle :

```text
u1(t)
+U |█████|
   |     |
 0 +-----+-----+---→ t
   |     |
−U |     |█████|
   0    T/2    T
```

### Q13
> [!INDICATION]
> Pour propager l'onde vers les $x>0$, on a vu (Q8) qu'il faut $i_2$ en quadrature retard de $i_1$ : $u_2$ doit donc être en retard de $T/4$ sur $u_1$. Quelles diagonales fermer alors ?

> [!INDICATION]
> Pour les $x<0$, c'est l'inverse : $u_2$ en avance de $T/4$ (on permute les rôles des deux phases).

#### Solution
- **$x > 0$** : $u_2$ en retard de $T/4$ sur $u_1$. **K2a et K2d fermés sur $[T/4, 3T/4]$** ; K2b et K2c fermés sur $[3T/4, T] \cup [0, T/4]$.
- **$x < 0$** : $u_2$ en avance de $T/4$ sur $u_1$. **K2a et K2d fermés sur $[3T/4, T] \cup [0, T/4]$** ; K2b et K2c fermés sur $[T/4, 3T/4]$.

> [!METHODE]
> Onduleur diphasé = deux ponts en H décalés de $T/4$ : le sens de translation est imposé par le signe du déphasage (retard ⇒ $+x$, avance ⇒ $-x$).

### Q14
> [!INDICATION]
> Reprendre l'expression de la force (Q10) avec le champ harmonique donné. Dériver chaque terme par rapport à $x$ et évaluer en $x = x_0 + v_s t$ avec $v_s = \omega_s/k$.

> [!INDICATION]
> Regarder les pulsations résultantes : le fondamental donne une phase constante ; l'harmonique 3 donne $3\omega_s + kv_s$ ; l'harmonique 5 donne $5\omega_s - kv_s$. Que valent-elles avec $kv_s = \omega_s$ ?

#### Solution
En dérivant $\vec{B}(x,t)$ par rapport à $x$ et en évaluant à $v = v_s = \omega_s/k$ :

- fondamental : $\omega_s t - kx + \varphi_1 = \varphi_1 - kx_0$ (constant) ;
- harmonique 3 : $3\omega_s t + kx + \varphi_3 = 4\omega_s t + kx_0 + \varphi_3$ ;
- harmonique 5 : $5\omega_s t - kx + \varphi_5 = 4\omega_s t - kx_0 + \varphi_5$.

D'où :

$$\boxed{F_x(t) = 2LbI\,K\,k\Big[I_1\sin(\varphi_1 - kx_0) + I_3\sin(4\omega_s t + kx_0 + \varphi_3) + I_5\sin(4\omega_s t - kx_0 + \varphi_5)\Big]}$$

La force comporte une composante continue et une vibration de pulsation $4\omega_s$. La **première vibration** de $F(t)$ est donc à la fréquence :

$$\boxed{f_{vib} = \frac{4\omega_s}{2\pi} = 4f_s}$$

> [!PIEGE]
> Les harmoniques 3 et 5 battent **toutes deux** à $4f_s$ au synchronisme ($3+1 = 5-1 = 4$), car l'harmonique 3 est une onde contra-propageante ($+kx$). Ne pas répondre $2f_s$ ou $6f_s$.

### Q15
> [!INDICATION]
> Quelles paires d'interrupteurs simultanés donnent $u_1 = +U$, $-U$, et 0 (les deux bornes de la charge au même potentiel) ? En déduire l'allure à trois niveaux sur une période.

> [!INDICATION]
> La série de Fourier « signal 1 » est fournie en données : l'harmonique $n$ vaut $\cos(n\alpha\pi)/n$ en amplitude relative. Pour tuer la vibration de Q14, annuler l'harmonique 3 de la tension : résoudre $\cos(3\alpha\pi) = 0$.

#### Solution
Les séquences données conduisent à $u_1 = +U$ sur $[\alpha T/2, T/2-\alpha T/2]$, $u_1 = -U$ sur $[T/2+\alpha T/2, T-\alpha T/2]$, et $u_1 = 0$ sur les encoches de largeur $\alpha T$ centrées en $0$ et $T/2$. Pour $\alpha \approx 0{,}1$ :

```text
u1(t) pour α = 0,1
+U |      ████████        |
   |      |      |        |
 0 |------+      +--------+--------+---→ t
   |      |      |        |        |
−U |      |      |        |████████|
   0    0,05T  0,45T   0,55T   0,95T   T
```

L'harmonique 3 de la tension (qui engendre l'harmonique 3 du courant, donc la vibration à $4f_s$ de Q14) s'annule pour $\cos(3\alpha\pi) = 0$, soit :

$$\boxed{\alpha = \frac{1}{6} \approx 0{,}17}$$

> [!METHODE]
> Commande décalée (PWM « notched ») : les encoches de largeur $\alpha T$ aux instants de commutation modulent le spectre ; choisir $\alpha$ pour annuler l'harmonique gênant (ici $n=3$ ⇒ $\alpha = 1/6$).

#### Compléments de cours — Partie II (onduleur et harmoniques)

**Pont en H et signaux créneaux.** Quatre interrupteurs commandés deux à deux en diagonale imposent $\pm U$ à la charge (Q12) ; la série de Fourier d'un créneau symétrique ne contient que les harmoniques impairs, d'amplitude $\propto 1/n$ (signal 2, $\alpha=0$, en données). En décalant les commutations des deux bras d'un même pont, on insère des encoches de largeur $\alpha T$ : l'harmonique $n$ est pondéré par $\cos(n\alpha\pi)$ (signal 1, en données) — d'où l'annulation de l'harmonique 3 pour $\alpha = 1/6$ (Q15).

**Deux phases en quadrature.** Alimenter les deux multi-pôles par des tensions en quadrature ($\pm T/4$) sélectionne le sens de propagation de l'onde magnétique (Q13), donc le sens de translation du mobile — c'est l'autopilotage de l'actionneur synchrone.

**Force et harmoniques au synchronisme.** Si le champ contient des harmoniques spatiaux/temporels $B \propto \cos(n\omega_s t \mp kx + \varphi_n)$, la force sur le dipôle, à $v = v_s$, fait intervenir les pulsations $n\omega_s \mp kv_s = (n\mp1)\omega_s$ : le fondamental ($n=1$) donne la composante continue, et les harmoniques 3 et 5 donnent tous deux la vibration à $4\omega_s$ (Q14). D'où l'intérêt d'éliminer l'harmonique 3 de la tension de commande (Q15).

## Partie III — Soudure de la connectique

III.1 (Q16–Q21) : diagramme binaire Bi–Sn et choix du mélange ; III.2 (Q22–Q24) : oxydation de la soudure ; III.3 (Q25–Q27) : refroidissement et solidification d'un point de soudure.

**Rappel de cours** : dans un diagramme binaire isobare avec non-miscibilité totale à l'état solide, les solides sont les corps purs ; au-dessus du liquidus, liquide homogène ; entre liquidus et eutectique, liquide + solide pur ; sous l'eutectique, les deux solides. La courbe de refroidissement d'un mélange présente une rupture de pente au liquidus et un plateau à la température du changement d'état ; pour un corps pur ou l'eutectique, un seul plateau. Règle des moments (levier) : $m_{solide}/m_{total} = (w_L - w_0)/(w_L - w_S)$. En corrosion, une pile d'aération différentielle a son anode dans la zone la moins aérée. En thermique, loi de Fourier ($\Phi = \lambda S\,\Delta T/e$) et loi de Newton ($P = hS\Delta T$) ; bilan d'enthalpie à $T$ constante pendant un changement d'état : $Q = mL$.

### Q16
> [!INDICATION]
> Bi et Sn non miscibles à l'état solide : quelles sont les phases solides possibles ? Lire chaque domaine sur le diagramme (au-dessus du liquidus, entre liquidus et eutectique, sous l'eutectique).

#### Solution
- **Domaine I** (au-dessus des liquidus) : liquide homogène $L$ ;
- **Domaine II** (gauche, sous le liquidus de Bi) : $L + \mathrm{Bi(s)}$ ;
- **Domaine III** (droite, sous le liquidus de Sn) : $L + \mathrm{Sn(s)}$ ;
- **Domaine IV** (sous 138 °C) : $\mathrm{Bi(s)} + \mathrm{Sn(s)}$.

### Q17
> [!INDICATION]
> Le point E, intersection des deux liquidus à la température minimale, est le point eutectique. Convertir la fraction massique en fraction molaire avec les masses molaires fournies (M(Sn) = 119, M(Bi) = 209 g/mol).

> [!INDICATION]
> Pour 100 g d'alliage : $n = m/M$ ; $x_{Sn} = n_{Sn}/(n_{Sn}+n_{Bi})$.

#### Solution
E est le **point eutectique** ($\theta_E = 138$ °C, $w_{Sn} = 42\%$). Pour 100 g : $n_{Sn} = 42/119 = 0{,}353$ mol, $n_{Bi} = 58/209 = 0{,}278$ mol :

$$x_{Sn} = \frac{n_{Sn}}{n_{Sn}+n_{Bi}}$$

$$\boxed{x_{Sn} \approx 0{,}56 \quad (x_{Bi} \approx 0{,}44)}$$

### Q18
> [!INDICATION]
> Courbe de refroidissement $\theta(t)$ : tant qu'il n'y a qu'une phase, la température descend (pente) ; au liquidus commence la précipitation d'un solide (rupture de pente) ; pendant un changement d'état à pression fixée, la température est constante (plateau).

> [!INDICATION]
> M1 est un corps pur (Bi) : un seul plateau, à sa température de fusion. M3 a le titre eutectique : un seul plateau, à 138 °C. M2 est intermédiaire : liquidus (lecture graphique ≈ 208 °C) puis plateau eutectique à 138 °C.

#### Solution
- **M1** ($w_{Sn}=0$) : descente de 300 °C à **271 °C**, plateau à 271 °C (solidification de Bi pur), puis descente ;
- **M2** ($w_{Sn}=0{,}20$) : descente jusqu'au liquidus $\theta_L \approx 208$ °C (lecture : $271 - 133\times0{,}20/0{,}42$), rupture de pente, puis plateau à **138 °C** (eutectique $L \to \mathrm{Bi(s)}+\mathrm{Sn(s)}$) ;
- **M3** ($w_{Sn}=0{,}42$) : descente jusqu'à **138 °C**, plateau à 138 °C, puis descente.

```text
θ(°C)          M1              M2                M3
300 |●          ●               ●                 ●
    | ╲         | ╲             | ╲               | ╲
271 |--●========●--            |  ╲             138 |--●========●--
208 |                           ●---╲                |              ╲
138 |                           |    ●==========●--  +--------------→ t
    +--------------→ t          +------------------→ t
```

> [!PIEGE]
> Ne pas confondre rupture de pente (changement de pente au liquidus) et plateau (température constante pendant le changement d'état).

### Q19
> [!INDICATION]
> Lire les températures de fusion des deux corps purs sur l'axe des abscisses du diagramme (271 °C et 232 °C). Pourquoi l'eutectique est-il intéressant pour souder (température de fusion la plus basse) ?

> [!INDICATION]
> Quelle composition massique fond à la température minimale, à température constante ?

#### Solution
Sous 1 bar : **Bi : 271 °C**, **Sn : 232 °C**. Le mélange Bi–Sn convient à la soudure car son **eutectique fond à 138 °C**, très en dessous des deux métaux purs : fusion quasi instantanée à basse température. On préconise la composition **eutectique $w_{Sn} = 42\%$** : point de fusion minimal, solidification à température constante.

### Q20
> [!INDICATION]
> Titre global du mélange : $w_0 = 4/20 = 0{,}20$. À 150 °C, dans quel domaine est ce titre (comparer à 138 °C et au liquidus) ?

> [!INDICATION]
> Composition du liquide en équilibre à 150 °C : lecture du liquidus $w_L(150 °C)$. Le solide étant Bi pur, tout le Sn est dans le liquide : écrire le bilan matière en Sn, ou la règle des moments.

#### Solution
À 150 °C, $w_0 = 0{,}20$ est dans le domaine II ($L + \mathrm{Bi(s)}$). Lecture du liquidus (diagramme simplifié rectiligne) :

$$w_L(150\ °C) = 42\times\frac{271-150}{271-138} \approx 0{,}38$$

Bilan en Sn (le solide Bi(s) ne contient pas de Sn) : $m_L\,w_L = 4$ g :

$$m_L = \frac{4}{0{,}38} \approx 10{,}5\ \text{g}, \qquad m_{Bi(s)} = 20 - 10{,}5 \approx 9{,}5\ \text{g}$$

**Bilan à 150 °C** : liquide ≈ 10,5 g (**4 g de Sn**, **≈ 6,5 g de Bi**) ; solide Bi(s) ≈ 9,5 g (**≈ 9,5 g de Bi**, **0 g de Sn**).

> [!METHODE]
> Règle des moments à deux phases : $m_{solide}/m_{total} = (w_L - w_0)/(w_L - w_{solide})$ avec $w_{solide} = 0$ ici (Bi pur).

### Q21
> [!INDICATION]
> Comparer la température de fusion de l'eutectique Bi–Sn (diagramme, 138 °C) à celle de l'eutectique Sn–Ag (donnée en fin de sujet : 220 °C). Lors de la seconde soudure (Bi–Sn), que risque-t-il d'arriver aux premiers points si leur température de fusion était inférieure à 138 °C ?

#### Solution
L'eutectique Sn–Ag fond à **220 °C** (donnée) ; l'eutectique Bi–Sn fond à **138 °C**. Souder d'abord au Sn–Ag (220 °C), puis au Bi–Sn (138 °C) garantit que la seconde opération reste **en dessous de 220 °C** : les premiers points de soudure ne refondent pas ($138 < 220$ °C).

### Q22
> [!INDICATION]
> Pour un couple rapide avec $[\mathrm{Ox}] = [\mathrm{Red}] = 1$ mol/L, où est centrée la courbe $I(E)$ ? (À $I = 0$, la loi de Nernst donne $E = E^{\circ}$.)

> [!INDICATION]
> Allure d'une courbe intensité-potentiel d'un couple rapide : sigmoïde, branche cathodique à gauche ($I<0$), anodique à droite ($I>0$), plateaux de diffusion. Tracer les deux sigmoïdes aux deux $E^{\circ}$ fournis (0,005 V et 0,80 V).

#### Solution
Deux **sigmoïdes** centrées respectivement sur $E^{\circ}(\mathrm{Sn^{4+}/Sn}) = 0{,}005$ V et $E^{\circ}(\mathrm{Ag^+/Ag}) = 0{,}80$ V : branche cathodique ($I<0$) pour $E < E^{\circ}$, branche anodique ($I>0$) pour $E > E^{\circ}$, plateaux de diffusion.

```text
I
 + │              ┌───────  ← Ag+/Ag (E° = +0,80 V)
   │             /
 0 ┼────────────●──────────────────────→ E (V)
   │        ┌───┘   ← Sn4+/Sn (E° = +0,005 V)
   │       /
 − │  ────┘
```

> [!PIEGE]
> Ne pas inverser les branches : à $E > E^{\circ}$, c'est l'oxydation (courant anodique positif) qui domine.

### Q23
> [!INDICATION]
> Gouttelette d'eau aérée = pile d'aération différentielle : où la concentration en O₂ dissous est-elle la plus faible (centre ou périphérie) ? Cette zone est-elle anodique ou cathodique ?

> [!INDICATION]
> Quel métal s'oxyde : celui au potentiel standard le plus faible (le plus réducteur) entre Sn (0,005 V) et Ag (0,80 V) ? Quelle espèce est réduite dans l'eau aérée (O₂) et en quoi ?

#### Solution
Le centre de la gouttelette, peu alimenté en O₂ dissous, est la zone **anodique** ; la périphérie aérée est la **cathode**. Le métal oxydé est **l'étain** (le plus réducteur) :

$$\mathrm{Sn \rightarrow Sn^{4+} + 4\,e^-} \quad \text{(au centre : ternissement)}$$

L'espèce réduite est le **dioxygène dissous** :

$$\mathrm{O_2 + 2\,H_2O + 4\,e^- \rightarrow 4\,OH^-} \quad \text{(à la périphérie)}$$

**Bouclage du courant** : courant électronique dans le métal du centre vers la périphérie ; courant ionique dans la gouttelette de la périphérie vers le centre.

> [!METHODE]
> Corrosion différentielle : la zone la moins aérée est l'anode (elle s'oxyde) ; la zone aérée est le siège de la réduction de O₂.

### Q24
> [!INDICATION]
> Comparer la nature du produit de corrosion : rouille sur l'acier (porosité, adhérence) vs oxyde d'étain SnO₂ sur la soudure (compacité, adhérence). Que signifie « passivation » ?

#### Solution
Sur l'acier, la rouille est **poreuse et non adhérente** : O₂ et l'eau atteignent continuellement le métal → corrosion profonde. Sur la soudure Sn–Ag, $\mathrm{SnO_2}$ est **compact, adhérent et insoluble** : il forme une couche **passivante** qui isole le métal de la gouttelette. D'où seulement un ternissement superficiel, sans dégradation profonde.

### Q25
> [!INDICATION]
> Lister les grandeurs du modèle de la figure 9/10 : géométrie de la boule et des conducteurs, propriétés thermiques (masse volumique, conductivité, coefficient d'échange, enthalpie de fusion), températures, et la durée cherchée. Donner l'unité SI de chacune.

#### Solution
Grandeurs nécessaires (SI) : $R_b$, $d$, $b$ (m), $S = 4\pi R_b^2$ (m²), $m_1 = \rho_1\frac{4}{3}\pi R_b^3$ (kg), $T_{fusion}$, $T_{ext}$ (K), $h$ (W·m⁻²·K⁻¹), $\lambda_2$ (W·m⁻¹·K⁻¹), section des conducteurs $\pi d^2/4$ (m²), $L_{fus1}$ (J·kg⁻¹), $\Delta t$ (s). ($c_1$, $\gamma_1$, $\rho_2$ ne servent pas ici, puisque $T_{1init} \approx T_{fusion}$.)

### Q26
> [!INDICATION]
> Profil affine de température dans chaque conducteur (pente $(T_1-T_{ext})/b$) : écrire le flux de conduction de Fourier dans les deux conducteurs. Écrire la loi de Newton pour l'échange avec l'air.

> [!INDICATION]
> Pendant la solidification, $T_1 = T_{fusion}$ constante : la puissance évacuée est constante. Le bilan thermique s'écrit $m_1 L_{fus1} = P_{tot}\,\Delta t$. Assembler.

#### Solution
Conduction dans les **deux** conducteurs (loi de Fourier, profil affine) :

$$P_{cond} = 2\,\lambda_2\,\frac{\pi d^2}{4}\,\frac{T_1 - T_{ext}}{b}$$

Échange conducto-convectif (loi de Newton) :

$$P_{conv} = h\,S\,(T_1 - T_{ext})$$

Bilan de solidification à $T_1 = T_{fusion}$ constante, avec $m_1 = \rho_1\frac{4}{3}\pi R_b^3$ :

$$m_1\,L_{fus1} = \big(P_{cond} + P_{conv}\big)\,\Delta t$$

$$\boxed{\Delta t = \frac{\rho_1\,\frac{4}{3}\pi R_b^3\,L_{fus1}}{(T_{fusion}-T_{ext})\left(4\pi R_b^2 h + \frac{\pi d^2 \lambda_2}{2b}\right)}}$$

### Q27
> [!INDICATION]
> Valeurs à proposer : température de l'air $T_{ext} = 20$ °C, et pour Mat1 le point de soudure Sn–Ag dont la température de fusion est donnée (220 °C). Géométrie de l'énoncé : $R_b = 5$ mm, $d = 2$ mm, $b \approx 10$ cm.

> [!INDICATION]
> Calculer successivement $m_1$, $S$, $P_{conv}$, $P_{cond}$, puis $\Delta t = m_1 L_{fus1}/(P_{conv}+P_{cond})$. Vérifier l'ordre de grandeur obtenu.

#### Solution
Avec $T_{ext} = 20$ °C, $T_{fusion} = 220$ °C ($\Delta T = 200$ K), $R_b = 5\times10^{-3}$ m, $d = 2\times10^{-3}$ m, $b = 0{,}10$ m, $h = 10$ W·m⁻²·K⁻¹, $\rho_1 = 8500$ kg·m⁻³, $L_{fus1} = 60\times10^3$ J·kg⁻¹, $\lambda_2 = 400$ W·m⁻¹·K⁻¹ :

$$m_1 = 8500\times\frac{4}{3}\pi(5\times10^{-3})^3 \approx 4{,}45\times10^{-3}\ \text{kg}$$

$$P_{conv} = 10\times 4\pi(5\times10^{-3})^2\times 200 \approx 0{,}63\ \text{W}$$

$$P_{cond} = 2\times 400\times\frac{\pi(2\times10^{-3})^2}{4}\times\frac{200}{0{,}10} \approx 5{,}03\ \text{W}$$

$$\Delta t = \frac{4{,}45\times10^{-3}\times 60\times10^3}{0{,}63+5{,}03}$$

$$\boxed{\Delta t \approx 47\ \text{s} \ \approx 50\ \text{s}}$$

(Avec l'eutectique Bi–Sn à 138 °C, $\Delta t \approx 80$ s : même ordre de grandeur, quelques dizaines de secondes.)

> [!PIEGE]
> Ne compter la conduction que dans **un** conducteur (il y en a deux) ; ne pas oublier que la convection porte sur toute la surface de la boule $4\pi R_b^2$.

#### Compléments de cours — Partie III (diagramme binaire, corrosion, thermique)

**Diagramme binaire isobare à eutectique (Bi–Sn).** Non-miscibilité solide ⇒ solides = corps purs. Liquidus de Bi : de (0 %, 271 °C) à E (42 %, 138 °C) ; liquidus de Sn : de (100 %, 232 °C) à E. Domaines : I = L ; II = L + Bi(s) ; III = L + Sn(s) ; IV = Bi(s) + Sn(s) (Q16). Courbes de refroidissement : rupture de pente au liquidus, plateau au changement d'état ; corps pur et eutectique n'ont qu'un plateau (Q18). Règle des moments à 150 °C pour $w_0 = 0{,}20$ : liquide à $w_L \approx 0{,}38$, $m_L \approx 10{,}5$ g, $m_{Bi(s)} \approx 9{,}5$ g (Q20). Intérêt pour la soudure : eutectique à 138 °C (Q19), et protocole Sn–Ag (220 °C) puis Bi–Sn (138 °C) qui ne refait pas fondre les premiers points (Q21).

**Corrosion humide et aération différentielle.** Une goutte d'eau aérée sur un métal constitue une pile : la périphérie (riche en O₂ dissous) est cathode ($\mathrm{O_2 + 2H_2O + 4e^- \to 4OH^-}$), le centre (pauvre en O₂) est anode où le métal s'oxyde. Dans la soudure Sn–Ag, c'est Sn qui s'oxyde ($E^{\circ}$ le plus faible) : ternissement central (Q23). Sur l'acier, la rouille poreuse laisse passer O₂ et eau → corrosion profonde ; sur la soudure, SnO₂ compact et adhérent passifie la surface (Q24). Courbes $I(E)$ des couples rapides Sn⁴⁺/Sn et Ag⁺/Ag : sigmoïdes centrées sur 0,005 V et 0,80 V (Q22).

**Bilan thermique d'une solidification.** Le point de soudure (boule de rayon $R_b$, matériau Mat1) échange par conduction avec les deux conducteurs (Mat2, loi de Fourier, profil affine de pente $\Delta T/b$) et par conducto-convection avec l'air (loi de Newton, $P = hS\Delta T$). Pendant la solidification, $T = T_{fusion}$ constante, donc $P_{tot}$ constante et $\Delta t = m_1 L_{fus1}/P_{tot}$ (Q26). Avec $T_{ext} = 20$ °C et $T_{fusion} = 220$ °C (Sn–Ag) : $m_1 \approx 4{,}45$ g, $P_{conv} \approx 0{,}63$ W, $P_{cond} \approx 5{,}03$ W, d'où $\Delta t \approx 47$ s (Q27). La conduction dans les fils domine ici la convection.

## Partie IV — Capteur optique de position

**Rappel de cours** : un oscillateur bouclé oscille à la pulsation où le gain de boucle vaut 1 ($A(j\omega)B(j\omega) = 1$, phase nulle mod $2\pi$) ; le démarrage exige $|AB| > 1$. Une cavité résonante de longueur $L_0$ à miroirs fixes impose des ondes stationnaires comme une corde de longueur $L_0$ : $\lambda_n = 2L_0/n$, $\nu_n = nc/(2L_0)$. Dilatation isobare : $\alpha = \frac{1}{V}\left(\frac{\partial V}{\partial T}\right)_P$ ; à section constante, $\mathrm{d}V/V = \mathrm{d}L/L$.

### Q28
> [!INDICATION]
> Sur le schéma bloc, quel élément apporte le gain (amplification) ? Quel élément sélectionne la fréquence (retour) ?

> [!INDICATION]
> Condition d'oscillation d'un oscillateur bouclé (Barkhausen) : produit des fonctions de transfert = 1. Pour le démarrage, que faut-il au gain par rapport aux pertes ?

#### Solution
- **Chaîne directe** : le **milieu amplificateur** (pompé par la source d'énergie) ;
- **Chaîne de retour** : la **cavité résonante** (miroirs).

Condition d'oscillation :

$$A(j\omega)\,B(j\omega) = 1$$

Démarrage : le gain doit dépasser les pertes, $|A(j\omega)B(j\omega)| > 1$.

### Q29
> [!INDICATION]
> Analogie corde vibrante de longueur $L_0$ fixée aux deux extrémités : quelles longueurs d'onde sont admises ? Quelles fréquences (avec $c = \nu\lambda$) ?

> [!INDICATION]
> L'écart entre deux modes voisins $\Delta\nu = c/(2L_0)$ est indépendant de $n$. Application numérique : $L_0 = 0{,}10$ m, puis $\nu = c/\lambda$ à 633 nm et le rapport $\Delta\nu/\nu$.

#### Solution
Modes propres de la cavité (corde de longueur $L_0$) :

$$\lambda_n = \frac{2L_0}{n}, \qquad n \geq 1$$

$$\nu_n = \frac{nc}{2L_0}, \qquad \boxed{\Delta\nu_{L_0} = \frac{c}{2L_0}}$$

Application numérique ($L_0 = 0{,}10$ m) :

$$\Delta\nu_{L_0} = \frac{3{,}00\times10^8}{0{,}20} = 1{,}5\times10^9\ \text{Hz} = 1{,}5\ \text{GHz}$$

$$\nu = \frac{3{,}00\times10^8}{633\times10^{-9}} \approx 4{,}74\times10^{14}\ \text{Hz}$$

$$\boxed{\frac{\Delta\nu_{L_0}}{\nu} \approx \frac{1{,}5\times10^9}{4{,}74\times10^{14}} \approx 3{,}2\times10^{-6}}$$

### Q30
> [!INDICATION]
> La dilatation thermique augmente $L_0$ : que deviennent les $\nu_n = nc/(2L_0)$ ? (Signe qualitatif d'abord.)

> [!INDICATION]
> Au premier ordre, à section constante, $\mathrm{d}\nu/\nu = -\mathrm{d}L_0/L_0 = -\mathrm{d}V/V = -\alpha\,\mathrm{d}\theta$. Application numérique avec $\alpha = 9\times10^{-6}$ K⁻¹ et $\mathrm{d}\theta = 10$ °C.

#### Solution
$L_0$ augmente ⇒ les fréquences propres diminuent : la fréquence émise **diminue** (vers le rouge). Au premier ordre :

$$\boxed{\frac{d\nu}{\nu} = -\alpha\,d\theta}$$

$$\frac{d\nu}{\nu} = -9\times10^{-6}\times 10 = -9\times10^{-5}$$

**Conclusion** : baisse relative de fréquence d'environ $9\times10^{-5}$ (≈ 90 ppm, vers le rouge).

> [!PIEGE]
> Signe : une cavité plus longue donne des fréquences plus basses — ne pas écrire $+\alpha\,d\theta$.

#### Compléments de cours — Partie IV (laser et cavité)

**Laser = oscillateur bouclé.** Le milieu amplificateur (inversion de population, émission stimulée) est la chaîne directe $A(j\omega)$ ; la cavité à miroirs est la chaîne de retour $B(j\omega)$. Oscillation entretenue : $A(j\omega)B(j\omega) = 1$ (Q28) ; démarrage : $|AB| > 1$. Seules les fréquences correspondant à un mode de la cavité s'installent en régime permanent.

**Modes de la cavité.** Ondes stationnaires entre deux miroirs distants de $L_0$ (analogie corde fixée-fixée) : $\lambda_n = 2L_0/n$, $\nu_n = nc/(2L_0)$, écart intermodal $\Delta\nu = c/(2L_0)$ indépendant de $n$ (Q29 : 1,5 GHz pour $L_0 = 10$ cm, soit $\Delta\nu/\nu \approx 3{,}2\times10^{-6}$ à 633 nm).

**Dérive thermique.** Dilatation de la cavité ($\mathrm{d}L_0/L_0 = \alpha\,\mathrm{d}\theta$ à section constante) ⇒ $\mathrm{d}\nu/\nu = -\mathrm{d}L_0/L_0 = -\alpha\,\mathrm{d}\theta$ : la fréquence émise baisse (Q30 : $-9\times10^{-5}$ pour 10 °C avec $\alpha = 9\times10^{-6}$ K⁻¹, décalage vers le rouge).

## Bilan

**Méthodes à retenir** :

- Électromagnétisme de l'entrefer : théorème d'Ampère sur $\vec{H}$ avec les courants libres, continuité de $B_n$ ($\vec{\nabla}\cdot\vec{B}=\vec{0}$), $B \approx \mu_0 I/(2e)$ quand $l_{fer}/\mu_r \ll e$ ; créneau puis quasi-sinusoïde selon la répartition des conducteurs ; deux pôles en quadrature ⇒ onde progressive $v_s = 2f_sL$ ; force sur le dipôle, nulle en moyenne hors synchronisme, max à $x_0 = \pm L/2$ au synchronisme (Q1–Q11).
- Onduleur : pont en H ⇒ créneau $\pm U$ ; quadrature $\pm T/4$ des deux phases pour le sens de marche ; harmoniques 3 et 5 ⇒ vibration de force à $4f_s$ ; commande décalée à trois niveaux, $\alpha = 1/6$ annule l'harmonique 3 (Q12–Q15).
- Diagramme binaire : domaines, eutectique (138 °C, $w_{Sn}=42\%$, $x_{Sn}\approx0{,}56$), courbes de refroidissement (plateaux), règle des moments (Q16–Q20) ; corrosion par aération différentielle (Sn oxydé au centre, O₂ réduit en périphérie, passivation par SnO₂) (Q22–Q24) ; thermique : conduction (Fourier) + convection (Newton), bilan à $T_{fusion}$ constante ⇒ $\Delta t \approx 47$ s (Q25–Q27).
- Laser : oscillateur bouclé ($AB=1$, démarrage $|AB|>1$), modes $\nu_n = nc/(2L_0)$, $\Delta\nu = c/(2L_0) = 1{,}5$ GHz, $\Delta\nu/\nu \approx 3{,}2\times10^{-6}$ à 633 nm ; dilatation : $d\nu/\nu = -\alpha\,d\theta = -9\times10^{-5}$ (Q28–Q30).

**Pré-requis à revoir** : théorème d'Ampère et relations $B/H$ en milieu magnétique, conservation du flux de $\vec{B}$ ; ondes progressives et vitesses de phase ; série de Fourier d'un créneau et pondération par $\cos(n\alpha\pi)$ ; diagrammes binaires à eutectique, courbes de refroidissement, règle des moments ; courbes $I(E)$, corrosion différentielle et passivation ; conduction/convection thermiques, bilans à température constante ; oscillateur bouclé, ondes stationnaires, dilatation.

**Questions classiques transposables à d'autres sujets** : Q5 (champ d'entrefer, moteurs électriques), Q8–Q9 (champ tournant diphasé, vitesse de synchronisme), Q14 (battements d'harmoniques), Q15 (choix d'un paramètre de PWM pour annuler un harmonique), Q18/Q20 (lecture de diagramme binaire et règle des moments), Q23 (pile d'aération différentielle), Q26–Q27 (bilan thermique avec changement d'état), Q29 (modes de cavité, interférométrie de Fabry-Perot), Q30 (dérive thermique d'un laser).

**Limites** : allures graphiques (Q6, Q7, Q12, Q15, Q18, Q22) décrites en blocs texte, et lectures du diagramme Bi–Sn (liquidus en Q18 : ≈ 208 °C ; $w_L(150 °C) \approx 0{,}38$ en Q20) déduites du diagramme simplifié rectiligne décrit dans le texte ; la séquence exacte des interrupteurs de Q15 est reconstruite à partir de la série de Fourier « signal 1 » fournie en données. Ces limites sont détaillées dans la revue.
