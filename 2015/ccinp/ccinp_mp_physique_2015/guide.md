# CCINP MP — Physique 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de Physique du concours CCINP, filière MP, session 2015 (durée 4 h, **calculatrices interdites**, applications numériques approchées). Le sujet comporte **deux problèmes indépendants**, soit **73 questions** au total :

- **Problème I — « Une autre voie vers la fusion thermonucléaire : les Z machines »** (36 questions, I.1.a à I.10.d) : inductance propre d'un câble coaxial (symétries, théorème d'Ampère, flux, auto-inductance) ; lecture de trois extraits de thèses en annexes sur les hautes puissances pulsées (striction magnétique, Z-pinch, fusion) ; conservation du flux magnétique dans un circuit inductif indéformable puis déformable et amplification de courant ; optimisation géométrique et énergétique d'un dispositif de compression de flux. **Notions mobilisées** : magnétostatique (Ampère), induction et flux, circuit RL, énergie magnétique $\frac{1}{2}LI^2$.
- **Problème II — Caractérisation d'une lame de verre d'épaisseur e et d'indice n** (37 questions, II.1 à II.18) : optique géométrique en conditions de Gauss (lame à faces parallèles, viseur à frontale fixe, dispositif d'autocollimation à miroirs, lame semi-réfléchissante, système afocal) puis interférences à deux ondes (franges d'égale inclinaison, spectre cannelé). **Notions mobilisées** : lois de Snell-Descartes, conjugaison des lentilles minces, grandissement, systèmes afocaux, différence de marche, formule de Fresnel.

**Difficulté et gestion du temps** : 4 h pour deux problèmes ; le problème I est très calculatoire mais guidé (les résultats intermédiaires mènent aux suivants), le problème II enchaîne des questions courtes d'optique géométrique puis deux expériences d'interférences. Questions rapides à ne pas manquer : I.1.b–c, I.2.b–d, I.4.b, I.5.a–b, I.9, II.1, II.2, II.5, II.7–II.8, II.13.e. Les questions de lecture de documents (I.3, I.4.a) se rédigent en 2–5 lignes directement à partir des annexes.

**Limite de la source** : extraction texte sans OCR des figures 1 à 10 ni des documents réponse A1–F. Questions de tracé (II.3, II.4, II.9, II.11.a, II.15.a) : la méthode de tracé est donnée. Figures E et F illisibles : relations établies, aucune valeur graphique inventée. Géométrie de la figure 4 déduite de I.7.c/I.8.a (voir revue).

## Problème I — Une autre voie vers la fusion thermonucléaire : les Z machines

**Données** : $\varepsilon_0 = \frac{1}{36\pi\times 10^{9}}\ \text{F}\cdot\text{m}^{-1}$ ; $\mu_0 = 4\pi\times 10^{-7}\ \text{H}\cdot\text{m}^{-1}$ ; $\ln 1{,}1 \cong 0{,}13$ ; $\ln 3 \cong 1{,}1$ ; $\ln 7{,}1 \cong 2{,}0$ ; $\ln 40 \cong 3{,}7$.

## Partie I — Inductance dans une configuration coaxiale

Cette partie met en place l'inductance d'un câble coaxial, réutilisée dans tout le problème I. **Rappel de cours** : le théorème d'Ampère s'applique à un contour fermé, avec le courant enlacé compté positivement selon la règle du tire-bouchon ; pour une distribution à symétrie cylindrique, le champ est orthoradial et ne dépend que de $\rho$. Le flux à travers une surface s'obtient par $\Phi = \iint \vec{B}\cdot\vec{dS}$, et l'inductance propre est définie par $\Phi = LI$.

### I.1.a
> [!INDICATION]
> Quelles sont les invariances de la distribution de courant (rotation autour de l'axe, translation selon l'axe) ? Quels plans sont plans de symétrie ou d'antisymétrie pour les trois composantes de $\vec{B}$ ?

> [!INDICATION]
> Un plan méridien (contenant l'axe et M) est un plan d'antisymétrie pour la composante orthoradiale : quel est le seul vecteur possible pour $\vec{B}(M)$ ?

#### Solution
Invariance par rotation autour de $z'z$ et par translation selon $z'z$ : $\vec{B}$ ne dépend que de $\rho$. Le plan méridien passant par M est plan de symétrie des composantes radiale et axiale (elles s'y conservent... à l'inverse, les plans perpendiculaires à l'axe imposent $B_z = 0$) et plan d'antisymétrie pour la composante orthoradiale : le champ est orthoradial et ne dépend que de $\rho$ :

$$\vec{B}(M) = B(\rho)\,\vec{e_\varphi}$$

> [!METHODE]
> Symétrie cylindrique + théorème d'Ampère sur un cercle de rayon $\rho$ : c'est le réflexe standard de la magnétostatique des fils/coaxiaux.

### I.1.b
> [!INDICATION]
> Appliquer le théorème d'Ampère pour $\rho < a$ puis pour $\rho > b$ : quels courants sont enlacés dans chaque cas ?

#### Solution
$$\oint \vec{B}\cdot\vec{dl} = \mu_0 I_{\text{enlacé}}$$

Pour $\rho < a$ : $I_{\text{enlacé}} = 0$ :

$$\boxed{\vec{B}(M) = \vec{0} \quad (\rho < a)}$$

Pour $\rho > b$ : $I_{\text{enlacé}} = I - I = 0$ :

$$\boxed{\vec{B}(M) = \vec{0} \quad (\rho > b)}$$

### I.1.c
> [!INDICATION]
> Pour $a < \rho < b$, écrire le théorème d'Ampère sur le cercle de rayon $\rho$ : quel courant est enlacé, et que vaut l'intégrale curviligne de $\vec{B}$ ?

#### Solution
$I_{\text{enlacé}} = I$ et $\oint\vec{B}\cdot\vec{dl} = 2\pi\rho\,B(\rho)$ :

$$2\pi\rho\,B(\rho) = \mu_0 I$$

$$\boxed{\vec{B}(M) = \frac{\mu_0 I}{2\pi\rho}\,\vec{e_\varphi} \quad (a < \rho < b)}$$

### I.2.a
> [!INDICATION]
> Le flux à travers le rectangle (PQRS) se calcule par une double intégrale en $\rho$ et $z$ ; poser $B(\rho)$ d'après I.1.c et intégrer.

#### Solution
La surface, orientée selon $+\vec{e_\varphi}$, s'étaille de $a$ à $b$ en $\rho$ et sur la longueur $l$ en $z$ :

$$\Phi = \int_0^l\!\!\int_a^b B(\rho)\,d\rho\,dz = l\int_a^b \frac{\mu_0 I}{2\pi\rho}\,d\rho$$

$$\boxed{\Phi = \frac{\mu_0 I l}{2\pi}\,\ln\frac{b}{a}}$$

### I.2.b
> [!INDICATION]
> La définition $\Phi = LI$ de l'inductance propre donne L directement.

#### Solution
$$\boxed{L = \frac{\mu_0 l}{2\pi}\,\ln\frac{b}{a}}$$

### I.2.c
> [!INDICATION]
> Application numérique : $b/a = 3$, utiliser $\ln 3 \cong 1{,}1$ et $\mu_0/(2\pi) = 2\times 10^{-7}$ H/m.

#### Solution
$$L = 2\times 10^{-7} \times 1 \times 1{,}1$$

$$\boxed{L = 2{,}2\times 10^{-7}\ \text{H} = 0{,}22\ \mu\text{H}}$$

### I.2.d
> [!INDICATION]
> Même formule avec $l = 66$ mm et $b/a = 40$ ($\ln 40 \cong 3{,}7$).

#### Solution
$$L = 2\times 10^{-7} \times 0{,}066 \times 3{,}7$$

$$\boxed{L \approx 4{,}9\times 10^{-8}\ \text{H} \approx 49\ \text{nH}}$$

> [!PIEGE]
> Ne pas oublier de convertir les millimètres en mètres ; le résultat est en henry (H).

#### Compléments de cours — Magnétostatique du câble coaxial et inductance

**Choix du contour d'Ampère.** Pour une distribution invariante par rotation autour de $z'z$ et par translation selon $z'z$, le champ est orthoradial, $\vec{B} = B(\rho)\vec{e_\varphi}$, et le théorème d'Ampère s'applique au cercle de rayon $\rho$ centré sur l'axe, parcouru dans le sens de $\vec{e_\varphi}$ : $\oint\vec{B}\cdot\vec{dl} = 2\pi\rho\,B(\rho) = \mu_0 I_{\text{enlacé}}$. Le courant enlacé est nul à l'intérieur de l'âme ($\rho < a$) et à l'extérieur de la gaine ($\rho > b$, les deux courants se compensent), égal à $I$ entre les deux armatures.

**Flux et inductance propre.** Le flux à travers une surface s'obtient par $\Phi = \iint_S \vec{B}\cdot\vec{dS}$ ; pour le rectangle de longueur $l$ compris entre les armatures, orienté selon $\vec{e_\varphi}$, $\Phi = \frac{\mu_0 I l}{2\pi}\ln\frac{b}{a}$. La définition $\Phi = LI$ donne l'inductance propre $L = \frac{\mu_0 l}{2\pi}\ln\frac{b}{a}$, indépendante du courant (régime linéaire).

**Ordres de grandeur.** $\frac{\mu_0}{2\pi} = 2\times 10^{-7}\ \text{H/m}$ ; un câble standard ($l = 1$ m, $b/a = 3$) a $L \approx 0{,}22\ \mu$H, tandis qu'un dispositif de compression ($l = 66$ mm, $b/a = 40$) n'a plus que $L \approx 49$ nH : c'est cette faible inductance qui permet les courants très intenses des Z machines.

## Partie II — Contexte des hautes puissances pulsées (annexes 1, 2 et 3)

Cette partie est une lecture de documents : les réponses tiennent en 2 à 5 lignes et doivent mobiliser le vocabulaire physique des annexes (force de Lorentz, implosion, stagnation, compression temporelle de l'énergie). **Rappel de cours** : la force de Lorentz volumique $\vec{j}\wedge\vec{B}$ ; la puissance instantanée $P = dE/dt$.

### I.3.a
> [!INDICATION]
> Dans l'annexe 1, quels sont la direction et le sens de la force de Lorentz $\vec{j}\wedge\vec{B}$ créés par le courant dans un conducteur cylindrique ? Quel mot du texte la nomme ?

#### Solution
Le courant induit un champ magnétique orthoradial qui se couple au courant : la force volumique $\vec{j}\wedge\vec{B}$ est dirigée vers l'axe du cylindre et tend à l'écraser sur lui-même — c'est la **striction magnétique** (l'« étranglement » du conducteur par son propre champ).

### I.3.b
> [!INDICATION]
> Distinguer, dans l'annexe 1, la phase d'implosion (écoulement centripète) de la phase de stagnation sur l'axe. Pourquoi « Z »-pinch ?

#### Solution
Si le courant est une impulsion très intense et très brève, le conducteur passe à l'état de plasma ; les forces de Lorentz **implosent** ce plasma vers l'axe (phase d'implosion), puis, à la **stagnation** sur l'axe, l'énergie cinétique est convertie en énergie interne et rayonnée (source intense de rayonnement X). Le « Z » vient de ce que le courant circule selon l'axe $z$ (opposé au $\theta$-pinch, azimutal).

### I.3.c
> [!INDICATION]
> Quelles conditions la fusion thermonucléaire contrôlée exige-t-elle (température, densité, confinement) ? Que produit la stagnation du pinch ?

#### Solution
La stagnation comprime et chauffe le plasma à très haute température et haute densité, avec un confinement magnétique transitoire (par le champ propre du courant) : on se rapproche des conditions du critère de Lawson pour la fusion D-T contrôlée.

### I.4.a
> [!INDICATION]
> Relire le début de l'annexe 3 : quelles sont les deux étapes du fonctionnement d'une machine à hautes puissances pulsées ?

#### Solution
(1) **Stocker l'énergie lentement** en régime quasi statique (condensateurs, machines tournantes) ; (2) **la restituer à la charge en un temps très bref** (compression temporelle du transfert d'énergie), ce qui produit la forte puissance.

### I.4.b
> [!INDICATION]
> $P = E/\tau$ avec $E = 1$ MJ et $\tau = 100$ ns ; comparer à la puissance d'un réacteur nucléaire (~1 GW électrique).

#### Solution
$$P = \frac{10^{6}\ \text{J}}{100\times 10^{-9}\ \text{s}} = 10^{13}\ \text{W}$$

$$\boxed{P = 10\ \text{TW}}$$

Un réacteur nucléaire conventionnel délivre $\approx 10^{9}\ \text{W}$ : la puissance pulsée est environ $10^{4}$ fois supérieure.

## Partie III — Conservation du flux magnétique et amplification en courant

Cette partie fait le lien entre résistance négligeable, flux conservé et amplification de courant. **Rappel de cours** : loi des mailles d'un circuit inductif ; force électromotrice d'induction $e_i = -d\Phi/dt$ ; pour un circuit déformable, c'est la dérivée du flux total $L(t)i(t)$ qui intervient. Circuit RL : équation du premier ordre, solution exponentielle, constante de temps $\tau = L/r$.

### I.5.a
> [!INDICATION]
> Après fermeture de K, écrire la loi des mailles de la boucle $(L, r)$ parcourue par $i(t)$.

#### Solution
$$\boxed{L\frac{di}{dt} + r\,i = 0}$$

### I.5.b
> [!INDICATION]
> Équation du premier ordre homogène : solution exponentielle ; utiliser $i(0) = I_0$.

#### Solution
$$\boxed{i(t) = I_0\,e^{-rt/L}}$$

### I.5.c
> [!INDICATION]
> Allure : exponentielle décroissante. Le temps caractéristique se lit au point où $i = I_0/e$.

#### Solution
```
i
I0 |*
   |  *
   |    * .........  tend vers 0
   +--------------------> t
        tau = L/r
```

$$\boxed{\tau = \frac{L}{r}}$$

### I.5.d
> [!INDICATION]
> Si $r \to 0$, que devient l'équation différentielle ? Que peut-on dire de $i(t)$ ?

#### Solution
$L\,di/dt = 0$ : l'intensité est conservée, $i(t) = I_0$ constante.

### I.5.e
> [!INDICATION]
> Le flux vaut $\Phi = Li$ ; le circuit est indéformable (L constant) et $i$ est constant : conclure.

#### Solution
$$\boxed{\Phi = L\,I_0 = \text{constante}}$$

### I.5.f
> [!INDICATION]
> La f.é.m. d'induction vaut $e_i = -d\Phi/dt$ : que vaut-elle si le flux est conservé ?

#### Solution
$$\boxed{e_i(t) = 0}$$

> [!METHODE]
> Dans un circuit inductif sans perte ($r = 0$), c'est le **flux** $Li$ qui est conservé, pas le courant quand le circuit se déforme.

### I.6.a
> [!INDICATION]
> Pour un circuit déformable, la loi des mailles fait intervenir $d(Li)/dt$ ; avec $r \approx 0$, que vaut $e_i = -d\Phi/dt$ ?

#### Solution
$d(Li)/dt + r\,i = 0$ avec $r = 0$ donne $d\Phi/dt = 0$ :

$$\boxed{e_i(t) = -\frac{d\Phi}{dt} = 0}$$

### I.6.b
> [!INDICATION]
> $d\Phi/dt = 0$ à tout instant : écrire la conservation du flux et en tirer $i(t)$.

#### Solution
$$\boxed{\Phi(t) = L(t)\,i(t) = L_0 I_0 = \text{constante}}$$

### I.6.c
> [!INDICATION]
> $i = L_0 I_0/L(t)$ : pour augmenter $i$, que faut-il faire à $L(t)$ ? Relire l'expression de L de I.2.b : quels paramètres géométriques diminuer ?

> [!INDICATION]
> $L$ dépend de $\ln(b/a)$ : quelle évolution radiale de $a$ et $b$ fait diminuer $L$ ?

#### Solution
Il faut diminuer $L(t)$ ; comme $L = \frac{\mu_0 l}{2\pi}\ln\frac{b}{a}$, il faut diminuer $\ln(b/a)$ : **rapprocher la gaine de l'âme** (diminuer $b$ ou augmenter $a$, soit $b/a \to 1$) — une compression radiale du dispositif élève le courant bien au-delà de $I_0$.

## Partie IV — Optimisation du dispositif de compression

Cette partie applique la conservation du flux à la géométrie de la figure 4 : une inductance morte $L_f$ (partie « pinch », hauteur $h$, rayons $r_b$ et $r$) en série avec l'inductance de compression $L$ (hauteur $H-h$, rayons $r_b$ et $R$ variable). **Rappel de cours** : inductances en série s'ajoutent ; énergie d'une bobine $E = \frac{1}{2}LI^2$ ; conservation du flux $L_{\text{eq}}I = \text{cste}$.

### I.7.a
> [!INDICATION]
> Pendant la compression, la boucle de courant contient $L_f$ (fixe) et $L$ (variable avec $R$) : les modéliser en série.

#### Solution
```
   ┌───── Lf ────── L(R) ──────┐
   │                            │
   └────────── I(t) ────────────┘
```

### I.7.b
> [!INDICATION]
> Deux inductances en série : la loi d'association.

#### Solution
$$\boxed{L_{\text{eq}} = L_f + L}$$

avec $L_{\text{eq}0}$ valeur initiale ($R = R_0$) et $L_{\text{eq}f}$ valeur finale.

### I.7.c
> [!INDICATION]
> Exprimer $L(R_0)$ et $L_f$ avec la formule coaxiale de I.2.b : quelles hauteurs et quels rayons pour chaque tronçon ?

> [!INDICATION]
> Tronçon compressible : hauteur $H-h$, rayons $r_b$ (intérieur) et $R_0$ (extérieur, le liner). Tronçon mort : hauteur $h$, rayons $r_b$ et $r$.

#### Solution
$$L_{\text{eq}0} = \frac{\mu_0 (H-h)}{2\pi}\ln\frac{R_0}{r_b} + \frac{\mu_0 h}{2\pi}\ln\frac{r}{r_b}$$

$$\boxed{L_{\text{eq}0} = \frac{\mu_0}{2\pi}\left[(H-h)\ln\frac{R_0}{r_b} + h\ln\frac{r}{r_b}\right]}$$

### I.7.d
> [!INDICATION]
> Le flux piégé vaut $\Phi_0 = L_{\text{eq}0} I_0$ à la fermeture de l'orifice.

#### Solution
$$\boxed{\Phi_0 = \frac{\mu_0 I_0}{2\pi}\left[(H-h)\ln\frac{R_0}{r_b} + h\ln\frac{r}{r_b}\right]}$$

### I.8.a
> [!INDICATION]
> La compression optimale s'achève à $R = r_b$ : que vaut alors $L$, donc $L_{\text{eq}f}$ ? Appliquer la conservation du flux entre l'état initial et l'état final.

#### Solution
À $R = r_b$, $\ln(R/r_b) = 0$ : $L = 0$, donc

$$\boxed{L_{\text{eq}f} = L_f = \frac{\mu_0 h}{2\pi}\ln\frac{r}{r_b}}$$

Conservation du flux : $L_{\text{eq}0} I_0 = L_{\text{eq}f} I_{\max}$ :

$$\boxed{\frac{I_{\max}}{I_0} = \frac{L_{\text{eq}0}}{L_{\text{eq}f}} = \frac{(H-h)\ln\dfrac{R_0}{r_b} + h\ln\dfrac{r}{r_b}}{h\ln\dfrac{r}{r_b}}}$$

### I.8.b
> [!INDICATION]
> Le gain s'écrit $1 + \frac{H-h}{h}\times\ldots$ : quelle condition sur $H$ et $h$ le maximise ?

#### Solution
Il faut **$H \gg h$** : rendre la partie compressible la plus longue possible devant la partie morte.

### I.8.c
> [!INDICATION]
> Maximiser $\ln(R_0/r_b)$ et minimiser $\ln(r/r_b)$ : quelles valeurs de $R_0$, $r_b$, $r$ ?

#### Solution
**$R_0$ aussi grand que possible, $r_b$ aussi petit que possible, et $r$ aussi proche que possible de $r_b$** ($r \to r_b$).

### I.8.d
> [!INDICATION]
> Calculer $\ln(R_0/r_b) = \ln 7{,}1 \cong 2{,}0$ et $\ln(r/r_b) = \ln 1{,}14 \cong 0{,}13$, puis le gain et $I_{\max}$ avec $I_0 = 1{,}2$ MA.

#### Solution
$$\frac{I_{\max}}{I_0} = \frac{0{,}13 \times 2{,}0 + 0{,}020 \times 0{,}13}{0{,}020 \times 0{,}13} \approx 101$$

$$\boxed{\frac{I_{\max}}{I_0} \approx 1{,}0\times 10^{2} \quad\text{et}\quad I_{\max} \approx 1{,}2\times 10^{8}\ \text{A} \approx 120\ \text{MA}}$$

### I.9.a
> [!INDICATION]
> Rappeler l'énergie emmagasinée dans une bobine.

#### Solution
$$\boxed{E = \frac{1}{2} L I^{2}}$$

### I.9.b
> [!INDICATION]
> Appliquer à l'instant initial ($L_{\text{eq}0}$, $I_0$) et à l'instant final ($L_{\text{eq}f}$, $I_{\max}$).

#### Solution
$$\boxed{E_0 = \frac{1}{2} L_{\text{eq}0}\,I_0^{2}} \qquad E_f = \frac{1}{2} L_{\text{eq}f}\,I_{\max}^{2}}$$

### I.9.c
> [!INDICATION]
> Exprimer $I_{\max}$ grâce à la conservation du flux, substituer dans $E_f$, et mettre $\Delta E = E_f - E_0$ sous la forme $\alpha E_0$.

#### Solution
$I_{\max} = \frac{L_{\text{eq}0}}{L_{\text{eq}f}}I_0$, donc $E_f = \frac{L_{\text{eq}0}}{L_{\text{eq}f}}E_0$ et :

$$\boxed{\Delta E = \alpha E_0 \quad\text{avec}\quad \alpha = \frac{L_{\text{eq}0}-L_{\text{eq}f}}{L_{\text{eq}f}}}$$

### I.10.a
> [!INDICATION]
> La compression exige $\Delta E = \alpha E_0$ ; l'énergie disponible est bornée par $\Delta E_{\text{disp}}$. Que faut-il faire de $E_0$ pour atteindre le gain maximal ?

#### Solution
Il faut $\alpha E_0 \le \Delta E_{\text{disp}}$ : comme $\alpha$ est fixé par la géométrie, **il convient de minimiser $E_0$**.

### I.10.b
> [!INDICATION]
> $E_0 = \frac{1}{2}L_{\text{eq}0}I_0^2$ et le gain vaut $L_{\text{eq}0}/L_{\text{eq}f}$ : pour maximiser le gain, $L_{\text{eq}0}$ grande ; pour minimiser $E_0$, que devient $I_0$ ?

#### Solution
Le point de fonctionnement optimum est atteint pour un courant $I_0$ **le plus faible possible** dans une inductance $L_{\text{eq}0}$ **la plus élevée possible** (gain maximal, énergie initiale minimale).

### I.10.c
> [!INDICATION]
> À l'optimum, toute l'énergie disponible est utilisée : $\Delta E_{\text{disp}} = \alpha E_0 = \frac{L_{\text{eq}0}-L_{\text{eq}f}}{L_{\text{eq}f}}\cdot\frac{1}{2}L_{\text{eq}0}I_{0\text{opt}}^2$ ; isoler $I_{0\text{opt}}$.

#### Solution
$$\boxed{I_{0\text{opt}} = \sqrt{\frac{2\,\Delta E_{\text{disp}}\,L_{\text{eq}f}}{L_{\text{eq}0}(L_{\text{eq}0}-L_{\text{eq}f})}}}$$

### I.10.d
> [!INDICATION]
> Calculer $L_{\text{eq}0}$ et $L_{\text{eq}f}$ avec les valeurs de I.8.d, puis $I_{0\text{opt}}$ avec $\Delta E_{\text{disp}} = 2$ MJ.

#### Solution
$L_{\text{eq}0} \approx 5{,}25\times 10^{-8}\ \text{H}$, $L_{\text{eq}f} = 5{,}2\times 10^{-10}\ \text{H}$ :

$$I_{0\text{opt}}^{2} = \frac{2\times 2\times 10^{6}\times 5{,}2\times 10^{-10}}{5{,}25\times 10^{-8}\times 5{,}2\times 10^{-8}} \approx 7{,}6\times 10^{11}\ \text{A}^{2}$$

$$\boxed{I_{0\text{opt}} \approx 8{,}7\times 10^{5}\ \text{A} \approx 0{,}87\ \text{MA}}$$

> [!PIEGE]
> Ne pas confondre $I_{0\text{opt}}$ (courant optimal quand l'énergie disponible est limitée, ici 0,87 MA) et le courant injecté de I.8.d (1,2 MA) : avec 2 MJ disponibles, 1,2 MA demanderait un coût supérieur à l'énergie disponible.

#### Compléments de cours — Conservation du flux et compression de flux magnétique

**Circuit RL libre.** Après ouverture du générateur, la maille $(L,r)$ donne $L\,di/dt + r\,i = 0$, d'où $i(t) = I_0 e^{-t/\tau}$ avec $\tau = L/r$. Si $r \to 0$, le courant est conservé ; pour un circuit **déformable**, c'est la loi des mailles généralisée $d(Li)/dt + ri = 0$ qui compte : à $r = 0$, c'est le **flux** $\Phi = L(t)i(t)$ qui est conservé, et $e_i = -d\Phi/dt = 0$. Conséquence : $i = \Phi/L(t)$, l'intensité augmente quand l'inductance diminue (compression radiale d'un coaxial, $b/a \to 1$).

**Compression de flux (Z machine).** Le circuit se modélise par $L_{\text{eq}} = L_f + L(R)$ (inductance morte + inductance de compression). Conservation du flux : $L_{\text{eq}0}I_0 = L_{\text{eq}f}I_{\max}$, donc le gain en courant vaut $L_{\text{eq}0}/L_{\text{eq}f}$. L'énergie stockée $E = \frac{1}{2}LI^2$ fait apparaître un coût $\Delta E = \alpha E_0$ avec $\alpha = L_{\text{eq}0}/L_{\text{eq}f} - 1$ : pour comprimer au maximum avec une énergie disponible bornée $\Delta E_{\text{disp}}$, il faut minimiser $E_0 = \frac{1}{2}L_{\text{eq}0}I_0^2$ (gain élevé, donc $L_{\text{eq}0}$ grand, et $I_0$ faible), l'optimum étant $\Delta E_{\text{disp}} = \alpha E_0$, soit $I_{0\text{opt}} = \sqrt{2\Delta E_{\text{disp}}L_{\text{eq}f}/(L_{\text{eq}0}(L_{\text{eq}0}-L_{\text{eq}f}))}$.

## Problème II — Caractérisation d'une lame de verre d'épaisseur e et d'indice n

**Rappel de cours** : lois de Snell-Descartes ($n_1\sin i_1 = n_2\sin i_2$) ; lentille mince : Descartes $\frac{1}{\overline{OA'}} - \frac{1}{\overline{OA}} = \frac{1}{f'}$ et grandissement $\gamma = \overline{OA'}/\overline{OA}$ ; en conditions de Gauss (petits angles), une lame à faces parallèles déplace l'image de $e(1-1/n)$ vers elle.

## Partie I — Lame de verre

### II.1
> [!INDICATION]
> Donner l'ordre de grandeur usuel de l'indice du verre.

#### Solution
$$\boxed{n \approx 1{,}5 \quad (1{,}4\ \text{à}\ 1{,}8)}$$

### II.2
> [!INDICATION]
> Rappeler la loi de la réflexion et la loi de la réfraction à un dioptre.

#### Solution
Réflexion : $i' = -i$ (symétrie par rapport à la normale). Réfraction (Snell-Descartes) :

$$\boxed{n_1\sin i_1 = n_2\sin i_2}$$

### II.3
> [!INDICATION]
> Sur la figure A1, tracer deux rayons issus de A : l'un selon l'axe (non dévié), l'autre oblique (deux réfractions). Que dire du rayon émergent par rapport au rayon incident ? Où couper son prolongement avec l'axe ?

#### Solution
Le rayon oblique est réfracté vers la normale à l'entrée ($n>1$), s'éloigne de la normale à la sortie ; le rayon émergent est **parallèle au rayon incident** mais décalé. Son prolongement coupe l'axe en A', entre A et la lame, avec $\overline{AA'} = e(1-1/n)$ (II.5) : A' est l'image (virtuelle) de A par la lame.

### II.4
> [!INDICATION]
> Même tracé sur A2 avec un objet virtuel A (à droite de la lame) : les rayons incidents convergent vers A ; où convergent les rayons émergents ?

#### Solution
Les rayons émergents (toujours parallèles aux incidents) convergent réellement en A', avec la même relation algébrique :

$$\boxed{\overline{AA'} = e\left(1-\frac{1}{n}\right)}$$

A' est décalée de A dans le sens de propagation.

### II.5
> [!INDICATION]
> Considérer un rayon de A faisant un petit angle $i$ avec l'axe ; écrire les cotes à l'entrée et à la sortie de la lame en fonction de $d$ (distance A-face d'entrée), $e$, $i$ et $r$ ; utiliser $i = nr$ (petits angles).

> [!INDICATION]
> Le rayon émergent est parallèle à l'incident : à quelle distance $d'$ de la face de sortie coupe-t-il l'axe ? En déduire $AA' = (d+e) - d'$.

#### Solution
Cote à l'entrée : $y_1 = d\,i$ ; à la sortie : $y_2 = y_1 + e\,r = d\,i + e\,i/n$. Le prolongement de l'émergent coupe l'axe à $d' = y_2/i = d + e/n$ de la face de sortie. D'où :

$$\overline{AA'} = (d+e) - d' = e - \frac{e}{n}$$

$$\boxed{\overline{AA'} = e\left(1-\frac{1}{n}\right)}$$

> [!METHODE]
> Lame à faces parallèles en conditions de Gauss : image déplacée vers la lame de $e(1-1/n)$, indépendant de la position de l'objet — résultat réutilisé en II.13.

#### Compléments de cours — Lame à faces parallèles en optique géométrique

**Lois de Snell-Descartes.** À un dioptre entre milieux d'indices $n_1$ et $n_2$ : réflexion $i' = -i$ ; réfraction $n_1\sin i_1 = n_2\sin i_2$. En conditions de Gauss (petits angles), $\sin\theta \approx \theta$ et $\tan\theta \approx \theta$.

**Déplacement par une lame.** Un rayon issu d'un point objet A, faisant l'angle $i$ avec l'axe, est réfracté sous l'angle $r$ tel que $i = nr$ dans la lame d'épaisseur $e$ ; le rayon émergent est **parallèle au rayon incident** (mêmes milieux extrêmes). En notant $d$ la distance objet–face d'entrée, le prolongement de l'émergent coupe l'axe en A' tel que $\overline{AA'} = e(1-1/n)$ : l'image est déplacée **vers la lame** de $e(1-1/n)$, indépendamment de la position de l'objet. Pour un objet réel, l'image est virtuelle (les émergents divergent) ; pour un objet virtuel, elle est réelle.

**Vérification dimensionnelle.** $e(1-1/n)$ est une longueur, nulle si $n = 1$ (lame d'air = pas de lame) et maximale ($e$) si $n \to \infty$.

## Partie II — Viseur

**Rappel de cours** : viseur à frontale fixe = objectif + réticule + oculaire ; le réticule est dans le plan focal objet de l'oculaire (image finale à l'infini) et dans le plan de l'image intermédiaire donnée par l'objectif.

### II.6
> [!INDICATION]
> Pour une vision nette avec l'œil au repos (image finale à l'infini), où placer le réticule par rapport à l'oculaire ?

#### Solution
Réticule en $F_1$, plan focal objet de l'oculaire : $\overline{O_1\text{Roc}} = f_1' = 50\ \text{mm}$.

### II.7
> [!INDICATION]
> Combiner $\gamma_{\text{ob}} = \overline{O_2A'}/\overline{O_2A} = -2$ et Descartes pour trouver $\overline{O_2A}$, puis $\overline{F_2A} = \overline{O_2A} - \overline{O_2F_2}$.

#### Solution
$\overline{O_2A} = f_2'\frac{1-\gamma_{\text{ob}}}{\gamma_{\text{ob}}} = -75\ \text{mm}$, donc

$$\boxed{\overline{F_2A} = \frac{f_2'}{\gamma_{\text{ob}}} = -25\ \text{mm}}$$

### II.8
> [!INDICATION]
> L'image $A'B'$ doit se former dans le plan du réticule (plan $F_1$) : $\overline{O_2\text{Roc}} = \overline{O_2A'} = f_2'(1-\gamma_{\text{ob}})$. Ajouter $f_1'$ pour placer $O_1$.

#### Solution
$$\overline{O_2O_1} = f_2'(1-\gamma_{\text{ob}}) + f_1'$$

$$\boxed{\overline{O_2O_1} = 50\times 3 + 50 = 200\ \text{mm}}$$

### II.9
> [!INDICATION]
> Tracé classique de l'image par une lentille convergente : rayon par $O_2$ (non dévié), rayon parallèle à l'axe (passe par $F_2'$), rayon par $F_2$ (émerge parallèle à l'axe). Où placer Roc et $\mathcal{L}_1$ ?

#### Solution
Les trois rayons issus de B se coupent en $B'$ à $\overline{O_2A'} = 150\ \text{mm}$, avec $\gamma = -2$. Roc dans ce plan (150 mm de $O_2$), $\mathcal{L}_1$ à 200 mm : les rayons issus de $A'B'$ (plan focal objet de $\mathcal{L}_1$) émergent parallèles de l'oculaire — œil voyant net Roc et l'image superposés.

### II.10
> [!INDICATION]
> Citer un instrument d'optique comportant objectif + réticule + oculaire.

#### Solution
Lunette de visée de tir, viseur d'appareil photo, théodolite, lunette astronomique à réticule.

#### Compléments de cours — Viseur à frontale fixe

**Principe.** Un viseur comporte un objectif $\mathcal{L}_2$, un réticule Roc et un oculaire $\mathcal{L}_1$. L'oculaire est réglé pour que le réticule soit dans son plan focal objet ($\overline{O_1\text{Roc}} = f_1'$) : l'image finale est à l'infini, l'œil au repos voit net. L'objectif est réglé pour que l'image intermédiaire $A'B'$ de l'objet visé se forme **dans le plan du réticule**.

**Relations utiles.** Lentille mince : Descartes $\frac{1}{\overline{OA'}} - \frac{1}{\overline{OA}} = \frac{1}{f'}$ ; grandissement $\gamma = \overline{OA'}/\overline{OA}$. De $\gamma = \overline{OA'}/\overline{OA}$ et Descartes : $\overline{OA} = f'\frac{1-\gamma}{\gamma}$ et $\overline{OA'} = f'(1-\gamma)$. La position de l'objet relativement au foyer objet vaut $\overline{FA} = f'/\gamma$. L'encombrement vaut $\overline{O_2O_1} = \overline{O_2A'} + f_1' = f_2'(1-\gamma_{\text{ob}}) + f_1'$ (ici 200 mm). **Tracé de validation** : trois rayons remarquables (par $O_2$ non dévié ; parallèle à l'axe → par $F_2'$ ; par $F_2$ → parallèle à l'axe).

## Partie III — Description du dispositif expérimental

On ajoute au viseur un miroir plan $\mathcal{M}_0$, une lame semi-réfléchissante $\mathcal{L}_s$ et un miroir $\mathcal{M}_i$ à 45°, une lentille $\mathcal{L}_3$ ($f_3' = 150$ mm) et un réticule mobile R. **Rappel de cours** : un système afocal a ses foyers à l'infini ; pour deux lentilles, la condition est la coïncidence du foyer image de la première et du foyer objet de la seconde. La relation de Newton $\overline{FA}\cdot\overline{F'A'} = -f'^2$ sert pour les positions objet/image autour des foyers.

### II.11.a
> [!INDICATION]
> Suivre le trajet : R → $\mathcal{L}_3$ → réflexion sur $\mathcal{M}_i$ → $\mathcal{L}_s$ → $\mathcal{L}_2$ → $\mathcal{M}_0$ → retour par $\mathcal{L}_2$ → Roc → $\mathcal{L}_1$ → œil. Où se forme l'image intermédiaire $R'$ ?

#### Solution
Le système ($\mathcal{L}_3$, $\mathcal{M}_i$, $\mathcal{L}_s$, $\mathcal{L}_2$) étant afocal, les rayons issus de R convergent après $\mathcal{L}_2$ vers $R'$ au voisinage du foyer de $\mathcal{L}_2$ ; après réflexion sur $\mathcal{M}_0$ (orthogonal à l'axe), la lumière repasse par $\mathcal{L}_2$ puis à travers Roc et $\mathcal{L}_1$, d'où elle émerge en faisceaux parallèles vers l'œil.

### II.11.b
> [!INDICATION]
> Définir « afocal ». En dépliant le trajet par les miroirs à 45°, à quelle condition sur les distances $f_3'$, $f_2'$, $O_2L_s$, $M_iL_s$ le foyer image de $\mathcal{L}_3$ coïncide-t-il avec le foyer objet de $\mathcal{L}_2$ ?

#### Solution
Système afocal : foyers rejetés à l'infini (objet à l'infini → image à l'infini ; objet au plan focal objet → image au plan focal image). Le foyer image $F_3'$ de $\mathcal{L}_3$ doit coïncider, trajet déplié, avec le foyer objet de $\mathcal{L}_2$ situé à $f_2'$ de $O_2$ côté $\mathcal{L}_s$ :

$$\boxed{\overline{M_iO_3} = f_3' + f_2' - O_2L_s - M_iL_s = 50\ \text{mm}}$$

### II.11.c
> [!INDICATION]
> Le système est afocal : $F_3'$ et $F_2$ sont confondus. Appliquer Newton à $\mathcal{L}_3$ (image intermédiaire $R_1$ dans le plan commun), puis à $\mathcal{L}_2$. Exprimer $\overline{F_2R'}$ en fonction de $\overline{F_3'R}$.

#### Solution
$\overline{F_3R}\,\overline{F_3'R_1} = -f_3'^2$ et $\overline{F_2R_1}\,\overline{F_2'R'} = -f_2'^2$ avec $\overline{F_2R_1} = \overline{F_3'R_1}$, d'où $\overline{F_2'R'} = (f_2'/f_3')^2\,\overline{F_3R}$, puis :

$$\boxed{\overline{F_2R'} = 2f_2' + \left(\frac{f_2'}{f_3'}\right)^{2}\left(2f_3' + \overline{F_3'R}\right)}$$

soit $\overline{F_2R'} = 100 + \frac{\overline{F_3'R}+300}{9}$ en mm.

### II.11.d
> [!INDICATION]
> $O_3R = 150$ mm : où est R par rapport à $F_3$ ? En déduire $\overline{F_2'R'}$ puis $\overline{O_2R'}$.

#### Solution
R est en $F_3$ ($\overline{F_3R} = 0$) : $\overline{F_2'R'} = 0$, R' est en $F_2'$, à 50 mm de $O_2$ côté $\mathcal{M}_0$ :

$$\boxed{\overline{O_2R'} = -50\ \text{mm}}$$

### II.11.e
> [!INDICATION]
> Le grandissement transversal d'un système afocal est constant : lequel, en fonction de $f_2'$ et $f_3'$ ?

#### Solution
$$\boxed{\gamma = -\frac{f_2'}{f_3'} = -\frac{1}{3}}$$

### II.12.a
> [!INDICATION]
> Le miroir $\mathcal{M}_0$ est en $F_2$. Pour que $R''$ (image de $R'$ par l'aller-retour miroir + $\mathcal{L}_2$) soit superposé à Roc (plan à +150 mm), où faut-il $R'$ ? Penser à l'image de $R'$ par le miroir, puis à l'image par $\mathcal{L}_2$.

> [!INDICATION]
> On trouve $\overline{F_2R'} = -\overline{F_2A}$ ; conclure avec la relation de II.11.c pour $d_0 = \overline{F_3'R}$.

#### Solution
L'aller-retour image $R'$ (position $p$) en $R''$ (position $p''$) avec $\frac{1}{p''} = \frac{1}{f_2'} + \frac{1}{-100-p}$. Pour $p'' = +150$ mm : $p = -25$ mm, soit $\overline{F_2R'} = +25$ mm $= -\overline{F_2A}$. Alors $\overline{F_2'R'} = -75$ mm et :

$$d_0 = \left(\frac{f_3'}{f_2'}\right)^{2}(-75) - 2f_3' = -675 - 300$$

$$\boxed{d_0 = \overline{F_3'R} = -975\ \text{mm} \approx -0{,}98\ \text{m}}$$

### II.12.b
> [!INDICATION]
> Le miroir recule de $e$ : de combien se décale la position de $R'$ assurant $R''$ sur Roc (penser à l'aller-retour) ? En déduire $\varepsilon_1$ via la relation de II.11.c.

#### Solution
La position de $R'$ devient $p = -25 - 2e$ mm (double passage) : $\Delta(\overline{F_2R'}) = -2e$, d'où

$$\boxed{\varepsilon_1 = \left(\frac{f_3'}{f_2'}\right)^{2}(-2e) = -2\left(\frac{f_3'}{f_2'}\right)^{2}e = -18\,e}$$

### II.12.c
> [!INDICATION]
> Quel est le rapport entre le déplacement du réticule R et celui du miroir ? À quoi sert ce montage ?

#### Solution
Le déplacement $e$ du miroir est amplifié en $\varepsilon_1 = 2(f_3'/f_2')^2 e = 18e$ sur le réticule R : **capteur amplifié de petits déplacements** (et de petites épaisseurs, voir II.13).

### II.12.d
> [!INDICATION]
> Grandissement global de R à $R''$ : grandissement du système afocal ($-f_2'/f_3'$) fois grandissement de l'aller-retour ($p''/p_m$, image de $R'$ par le miroir).

#### Solution
$$\gamma = \left(-\frac{f_2'}{f_3'}\right)\times\frac{150}{-75} = \left(-\frac{1}{3}\right)(-2)$$

$$\boxed{\gamma = +\frac{2}{3}}$$

Rapport des échelles des deux réticules : $2/3$ (l'image $R''$ vaut les 2/3 de R).

#### Compléments de cours — Système afocal et autocollimation

**Système afocal.** Deux lentilles sont afocales si le foyer image de la première coïncide avec le foyer objet de la seconde ; le système a alors ses foyers à l'infini, un grandissement angulaire constant $G$ et un grandissement transversal constant $\gamma = 1/G$. Ici $\gamma = -f_2'/f_3' = -1/3$. Pour les positions, appliquer la relation de Newton à chaque lentille autour du foyer commun : $\overline{F_2'R'} = (f_2'/f_3')^2\,\overline{F_3R}$, ce qui se réécrit en $\overline{F_2R'} = 2f_2' + (f_2'/f_3')^2(2f_3' + \overline{F_3'R})$.

**Autocollimation.** Un miroir plan placé au foyer objet $F_2$ de $\mathcal{L}_2$ renvoie le faisceau sur lui-même. L'aller-retour (miroir en $m$, puis $\mathcal{L}_2$) image un point $R'$ de position $p$ en $R''$ de position $p''$ avec $\frac{1}{p''} = \frac{1}{f_2'} + \frac{1}{2m - p}$. Un déplacement $e$ du miroir décale donc $R'$ de $2e$ (double passage), amplifié ensuite par $(f_3'/f_2')^2$ au niveau de R : d'où l'amplification $2(f_3'/f_2')^2 = 18$ des petits déplacements, utilisée pour mesurer des épaisseurs optiques (II.13).

## Partie IV — Application à la caractérisation d'une lame d'épaisseur e et d'indice n

**Rappel de cours** : résultat de la partie I du problème II — une lame à faces parallèles d'épaisseur $e$ et d'indice $n$, traversée en conditions de Gauss, déplace les images de $e(1-1/n)$ vers elle, indépendamment de sa position.

### II.13.a
> [!INDICATION]
> Faire le schéma synoptique de la chaîne optique complète, de R à l'œil, en notant la lame et le miroir $\mathcal{M}_0$.

#### Solution
```
R → L3 → Mi → Ls → L2 → lame → M0 → lame → L2 → Ls → L1 → œil
                          ↑ Roc (entre L2 et L1) ; R'' se superpose à Roc
```

### II.13.b
> [!INDICATION]
> D'après II.5, le décalage $e(1-1/n)$ dépend-il de la position de la lame le long de l'axe ?

#### Solution
Non : **la position de la lame n'a aucune influence** (le décalage $e(1-1/n)$ est indépendant de la position de la lame en conditions de Gauss).

### II.13.c
> [!INDICATION]
> La lame décale $R''$ : que faire de R pour rétablir la netteté (R'' sur Roc) ?

#### Solution
Oui : déplacer R de $\varepsilon_2$ ($d_2 = d_0 + \varepsilon_2$) compense le décalage et rétablit l'image nette.

### II.13.d
> [!INDICATION]
> La lame entre $\mathcal{M}_0$ et $\mathcal{L}_2$ équivaut à un déplacement du miroir de $e(1-1/n)$ (image du miroir à travers la lame). Appliquer le résultat de II.12.b.

#### Solution
$$\boxed{\varepsilon_2 = 2\left(\frac{f_3'}{f_2'}\right)^{2} e\left(1-\frac{1}{n}\right) = 18\,e\left(1-\frac{1}{n}\right)}$$

### II.13.e
> [!INDICATION]
> Isoler $1 - 1/n$ dans la formule de II.13.d avec $e = 0{,}1$ mm et $\varepsilon_2 = 0{,}6$ mm, puis trouver $n$.

#### Solution
$$1-\frac{1}{n} = \frac{0{,}6}{18\times 0{,}1} = \frac{1}{3}$$

$$\boxed{n = 1{,}5}$$

### II.14
> [!INDICATION]
> Proposer une mesure géométrique complémentaire avec le même montage : que se passe-t-il si l'on incline la lame d'un angle connu ?

#### Solution
En inclinant la lame d'un angle $i$ connu, l'image $R''$ subit un déplacement latéral $\delta = e\frac{\sin(i-r)}{\cos r}$ avec $\sin i = n\sin r$ : nouvelle équation entre $n$ et $e$, qui permet de déterminer $e$ et $n$ séparément avec II.13.d.

## Partie V — Approche interférentielle

**Rappel de cours** : interférences à deux ondes cohérentes de même amplitude : éclairement $I = 4I_0\cos^2(\pi\delta/\lambda)$ ; franges d'égale inclinaison (anneaux de Haidinger) observées dans le plan focal d'une lentille ; spectre cannelé quand on balaye $\lambda$ à incidence fixe. La différence de marche d'une lame d'épaisseur $e$ et d'indice $n$ vaut $\delta = 2e\sqrt{n^2-\sin^2 i} + \lambda/2$ (le $\lambda/2$ vient du saut de phase à la réflexion sur le milieu plus dense).

### II.15.a
> [!INDICATION]
> Sur D1 et D2, suivre les deux rayons issus du même incident : réflexion sur la face supérieure, ou réfraction + réflexion sur la face inférieure + émergence. Exprimer la différence des chemins optiques avec les points A, B, C et la perpendiculaire issue de A.

#### Solution
Rayon 1 réfléchi en A ; rayon 2 : A → B (réflexion face inférieure) → C (émergence). Les deux émergents sont parallèles ; avec D pied de la perpendiculaire de A sur le rayon 1 :

$$\delta_{\text{géo}} = n(AB+BC) - AD = 2ne\cos r = 2e\sqrt{n^2-\sin^2 i}$$

### II.15.b
> [!INDICATION]
> Utiliser $\sin i = n\sin r$ pour éliminer $r$ ; cas particulier de la lame d'air ($n = 1$).

#### Solution
$$\boxed{\delta_{\text{géo}} = 2e\sqrt{n^{2}-\sin^{2}i}}$$

Lame d'air ($n=1$) : $\boxed{\delta_{\text{géo}} = 2e\cos i}$.

### II.15.c
> [!INDICATION]
> Poser $n=1$ dans la formule (3) ; d'où vient le terme $\lambda/2$ ?

#### Solution
Pour $n=1$ : $\delta = 2e\cos i + \lambda/2$. Le $\lambda/2$ traduit le **saut de phase $\pi$ à la réflexion sur le milieu plus réfringent** (une seule des deux réflexions se fait vers un milieu plus dense).

### II.15.d
> [!INDICATION]
> Deux ondes de même amplitude $E_0$ et de déphasage $\varphi = 2\pi\delta/\lambda$ : amplitude et éclairement résultants (formule de Fresnel) ? Conditions d'interférences constructives ?

#### Solution
$$\boxed{I = 4I_0\cos^{2}\frac{\varphi}{2} = 2I_0\left(1+\cos\frac{2\pi\delta}{\lambda}\right)}$$

Constructif si $\delta = p\lambda$ ($p$ entier) ; destructif si $\delta = (p+\frac{1}{2})\lambda$.

### II.16.a
> [!INDICATION]
> $\lambda$ fixé, observation dans le plan focal d'une lentille : $\delta$ ne dépend que de $i$, et la lentille envoie la direction $i$ en $x = f'\tan i$. Quelle allure de figure ?

#### Solution
Des **anneaux concentriques centrés sur l'axe** (franges d'égale inclinaison de Haidinger), alternativement brillants ($\delta = p\lambda$) et sombres, de plus en plus serrés vers l'extérieur.

### II.16.b
> [!INDICATION]
> Dériver la formule (3) par rapport à $i$ à $\lambda$ constant ; évaluer en $i = \pi/4$ ($\sin i\cos i = 1/2$, $\sin^2 i = 1/2$).

#### Solution
$$\frac{d\delta}{di} = -\frac{2e\sin i\cos i}{\sqrt{n^2-\sin^2 i}}$$

$$\boxed{d\delta = -\frac{e}{\sqrt{n^2-\tfrac{1}{2}}}\,d\alpha}$$

### II.16.c
> [!INDICATION]
> Définition littérale de l'interfrange : distance entre deux franges consécutives de même nature.

#### Solution
L'interfrange $\Delta x$ sépare deux franges brillantes (ou deux sombres) consécutives : entre elles, $\Delta\delta = \lambda$.

### II.16.d
> [!INDICATION]
> Relier $dx$ à $d\alpha$ par $x = f'\tan i$ (à 45°, $\cos^2 i = 1/2$) ; combiner avec II.16.b et $|d\delta| = \lambda$.

#### Solution
$dx = \frac{f'}{\cos^2 i}di = 2f'\,d\alpha$, donc :

$$\frac{e}{2f'\sqrt{n^2-\tfrac{1}{2}}}\,\Delta x = \lambda$$

$$\boxed{\Delta x = \frac{2\lambda f'\sqrt{n^2-\tfrac{1}{2}}}{e}}$$

(forme imprimée partiellement lisible dans l'extraction ; relation reconstruite à partir de (3) — voir revue).

### II.16.e
> [!INDICATION]
> Sur la figure E, que peut-on mesurer (interfrange, ordre de la frange centrale) ? Écrire la relation entre $e$, $n$ et l'ordre au centre $p_0$ (à $i=0$, $\delta = 2en + \lambda/2$).

#### Solution
L'interfrange donne $e\sqrt{n^2-\frac{1}{2}} = \frac{2\lambda f'}{\Delta x}$ ; l'ordre au centre $p_0$ ($2en + \frac{\lambda}{2} = p_0\lambda$) donne la première relation :

$$\boxed{en = \left(p_0-\frac{1}{2}\right)\frac{\lambda}{2}}$$

### II.17.a
> [!INDICATION]
> À $i_0 = 45°$, les $\lambda_p$ éteintes vérifient $\delta = (p+\frac{1}{2})\lambda_p$ : en déduire $2e\sqrt{n^2-\frac{1}{2}} = p\lambda_p$, puis éliminer l'ordre entre $\lambda_1$ (ordre 1) et $\lambda_p$ (ordre $p$).

#### Solution
$\delta = 2e\sqrt{n^2-\frac{1}{2}} + \frac{\lambda_p}{2} = (p+\frac{1}{2})\lambda_p$ donne $2e\sqrt{n^2-\frac{1}{2}} = p\lambda_p = C$. Avec $\frac{1}{\lambda_p} = \frac{p}{C}$ :

$$\boxed{2e\sqrt{n^{2}-\tfrac{1}{2}} = \frac{(p-1)\,\lambda_1\lambda_p}{\lambda_1-\lambda_p}}$$

### II.17.b
> [!INDICATION]
> Sur la figure F, $\frac{1}{\lambda_p} = \frac{p}{C}$ est une droite en $p$ : quelle pente mesure-t-on, et quelle seconde relation en tire-t-on ?

#### Solution
La pente de $\frac{1}{\lambda}$ en fonction de $p$ vaut $\frac{1}{C}$, d'où la seconde relation :

$$\boxed{e\sqrt{n^{2}-\tfrac{1}{2}} = \frac{C}{2}}$$

### II.18
> [!INDICATION]
> Combiner $en$ (expérience 1) et $e\sqrt{n^2-1/2}$ (expérience 2) : remarquer que $(en)^2 - (e\sqrt{n^2-1/2})^2 = e^2/2$. Aucun calcul demandé.

#### Solution
$$(en)^2 - \left(e\sqrt{n^2-\tfrac{1}{2}}\right)^2 = \frac{e^2}{2}$$

$$\boxed{e = \sqrt{2\left[(en)^2 - \left(e\sqrt{n^2-\tfrac{1}{2}}\right)^2\right]} \quad\text{puis}\quad n = \frac{en}{e}}$$

#### Compléments de cours — Interférences à deux ondes et lame mince

**Différence de marche d'une lame.** Pour une lame d'épaisseur $e$ et d'indice $n$ sous l'incidence $i$ (réfraction $r$ avec $\sin i = n\sin r$), deux rayons réfléchis sur les deux faces ont pour différence de marche géométrique $\delta_{\text{géo}} = 2ne\cos r = 2e\sqrt{n^2-\sin^2 i}$. Une seule des deux réflexions se fait sur un milieu plus réfringent : saut de phase $\pi$, soit $\lambda/2$ supplémentaire :

$$\delta = 2e\sqrt{n^2-\sin^2 i} + \frac{\lambda}{2}$$

**Éclairement (formule de Fresnel).** Deux ondes cohérentes de même amplitude $I_0$, déphasées de $\varphi = 2\pi\delta/\lambda$ : $I = 4I_0\cos^2(\pi\delta/\lambda) = 2I_0(1+\cos\varphi)$. Interférences constructives pour $\delta = p\lambda$, destructives pour $\delta = (p+\frac{1}{2})\lambda$.

**Franges d'égale inclinaison (expérience 1, $\lambda$ fixé).** Dans le plan focal d'une lentille de focale $f'$, la direction $i$ est envoyée en $x = f'\tan i$ : la figure est formée d'anneaux concentriques centrés (Haidinger). Au voisinage de $i = 45°$, $d\delta = -\frac{e}{\sqrt{n^2-1/2}}d\alpha$ et $dx = 2f'\,d\alpha$, d'où l'interfrange $\Delta x = \frac{2\lambda f'\sqrt{n^2-1/2}}{e}$. L'ordre au centre ($i=0$) vaut $p_0 = (2en + \lambda/2)/\lambda$.

**Spectre cannelé (expérience 2, $i_0 = 45°$ fixé, $\lambda$ variable).** Les longueurs d'onde éteintes vérifient $2e\sqrt{n^2-\frac{1}{2}} = p\lambda_p$ : le graphe de $1/\lambda_p$ en fonction de $p$ est une droite de pente $1/C$ avec $C = 2e\sqrt{n^2-\frac{1}{2}}$. En combinant avec l'ordre central (qui donne $en$), on obtient $e$ et $n$ séparément.

## Bilan

**Méthodes à retenir**

- Magnétostatique à symétrie cylindrique : invariances → $\vec{B} = B(\rho)\vec{e_\varphi}$ ; théorème d'Ampère sur un cercle ; inductance coaxiale $L = \frac{\mu_0 l}{2\pi}\ln\frac{b}{a}$ (I.1–I.2).
- Hautes puissances pulsées : stocker lentement, restituer brièvement ($P = E/\tau$, 1 MJ en 100 ns = 10 TW) ; striction magnétique (force de Lorentz vers l'axe), Z-pinch (implosion puis stagnation, rayonnement X) (I.3–I.4).
- Circuit inductif sans perte : c'est le **flux** $Li$ qui est conservé ($e_i = -d\Phi/dt = 0$), d'où l'amplification de courant par diminution de $L$ (compression radiale) (I.5–I.6).
- Compression de flux : $L_{\text{eq}} = L_f + L$, gain $L_{\text{eq}0}/L_{\text{eq}f} \approx 101$, optimisation $H \gg h$, $R_0 \gg r_b$, $r \approx r_b$ ; coût énergétique $\Delta E = \alpha E_0$, $\alpha = L_{\text{eq}0}/L_{\text{eq}f}-1$, d'où $I_{0\text{opt}} = \sqrt{2\Delta E_{\text{disp}}L_{\text{eq}f}/(L_{\text{eq}0}(L_{\text{eq}0}-L_{\text{eq}f}))} \approx 0{,}87$ MA (I.7–I.10).
- Optique géométrique : lame à faces parallèles ($\overline{AA'} = e(1-1/n)$), lentille mince (Descartes, $\gamma = \overline{OA'}/\overline{OA}$), viseur à frontale fixe, système afocal ($\gamma = -f_2'/f_3'$, Newton), autocollimation avec amplification $2(f_3'/f_2')^2 = 18$ (II.1–II.14).
- Interférences à deux ondes : $\delta = 2e\sqrt{n^2-\sin^2 i} + \lambda/2$, $I = 4I_0\cos^2(\pi\delta/\lambda)$, anneaux de Haidinger, interfrange $\Delta x = 2\lambda f'\sqrt{n^2-1/2}/e$, cannelures $2e\sqrt{n^2-1/2} = p\lambda_p$, d'où $e$ et $n$ (II.15–II.18).

**Pré-requis à revoir** : théorème d'Ampère et symétries, induction et flux magnétique, équations différentielles du 1er ordre, lois de Snell-Descartes et conjugaison des lentilles minces, systèmes afocaux, interférences à deux ondes (différence de marche, formule de Fresnel).

**Questions classiques transposables** : I.1–I.2 (inductance coaxiale), I.5–I.6 (conservation du flux, amplification de courant), I.8–I.10 (optimisation d'un compresseur de flux), II.5 (lame à faces parallèles), II.7–II.8 (viseur), II.11–II.12 (système afocal et autocollimation), II.13 (mesure d'indice par autocollimation), II.15–II.18 (lame en interférences, Haidinger et cannelures).

**Limites** : figures 1–10 et documents réponse A1–F non OCRisés (méthodes de tracé données) ; figures E et F illisibles (relations établies, valeurs non inventées) ; relation II.16.d reconstruite par dérivation de (3) ; géométrie de la figure 4 déduite de I.7.c/I.8.a — voir la revue.
