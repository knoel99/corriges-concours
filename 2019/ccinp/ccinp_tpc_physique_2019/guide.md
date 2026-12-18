# CCINP TPC — Physique 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Opus 5.5 | max · standard | 18/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c6019fff9e887705096d19efa479b33cf466f9a0#diff-687307a2bd37e57ee42f4006701605e52bdca6f33555946a9e0b31aff468ea9a) |

## Présentation du sujet

Épreuve de Physique du concours CCINP, filière TPC, session 2019 (mardi 30 avril, 8 h – 12 h, durée 4 h, **calculatrices autorisées**). Le sujet (19 pages) comporte **deux problèmes indépendants**, pour **51 questions** au total :

- **Problème 1 — Détecteur de métaux (Q1–Q21)** : induction électromagnétique et courants de Foucault (partie I) ; circuit RLC série en régime libre et en régime transitoire, résistance critique, facteur de qualité, mesures par régression affine (partie II) ; oscillateur quasi-sinusoïdal à résistance négative réalisée par ALI (partie III) ; détecteur à battement de fréquence : couplage par inductance mutuelle, multiplieur analogique et filtre (partie IV).
- **Problème 2 — Suralimentation des moteurs par turbocompresseur (Q22–Q51)** : moteur diesel 4 temps à admission atmosphérique, cycle ditherme, diagramme de Clapeyron, rendement de Carnot (partie I) ; suralimentation, gaz parfait, turbocompresseur (carte de performance, grandeurs réduites), compresseur et rendement isentropique, refroidissement de l'air admis (II.1–II.3) ; turbine, bilan du turbocompresseur et dynamique de la montée en régime (II.4).

**Notions mobilisées** : électromagnétisme (équations de Maxwell, induction, loi de Faraday), électrocinétique (RLC série, régimes transitoires, oscillateurs, ALI en régime linéaire, quadripôles RC), électronique analogique (multiplieur, battements), thermodynamique (gaz parfait, loi de Laplace, premier principe système ouvert, cycles moteurs, rendement isentropique, efficacité d'échangeur), mécanique du solide en rotation (théorème de l'énergie cinétique).

**Difficulté et gestion du temps** : 4 h pour 51 questions (≈ 4–5 min par question en moyenne) ; les questions de cours (Q1, Q22, Q32, Q34) et les applications numériques directes (Q6, Q9, Q26, Q27, Q30, Q35, Q38, Q39, Q41–Q43) rapportent vite des points et ne doivent pas être laissées de côté. Les questions Q8, Q10, Q21 et Q37 demandent une lecture graphique soignée des figures 4, 6, 11 et 16.

**Lectures graphiques** : les réponses aux questions qui s'appuient sur une figure (Q8, Q10, Q21, Q37) sont lues sur les figures du sujet, à la précision du tracé.

## Problème 1 — Partie I : Principe de fonctionnement (Q1–Q2)

Cette partie relie le détecteur de métaux à l'induction électromagnétique. **Rappels de cours** : les quatre équations de Maxwell ; l'équation de Maxwell-Faraday $\overrightarrow{\mathrm{rot}}\,\vec{E} = -\partial\vec{B}/\partial t$ traduit localement l'apparition d'un champ électrique tourbillonnaire quand le champ magnétique varie ; la loi de Faraday en est la forme intégrale pour un circuit fermé, avec le flux $\Phi = \iint \vec{B}\cdot\mathrm{d}\vec{S}$. Les courants induits dans un conducteur massif sont les courants de Foucault.

### Q1
> [!INDICATION]
> Quelle équation de Maxwell contient un rotationnel de $\vec{E}$ et une dérivée temporelle de $\vec{B}$ ?

> [!INDICATION]
> Forme intégrale : appliquer le théorème de Stokes à un contour fermé fixe et définir le flux magnétique.

#### Solution
Équation locale de Maxwell-Faraday :

$$\overrightarrow{\mathrm{rot}}\,\vec{E} = -\frac{\partial \vec{B}}{\partial t}$$

Loi de Faraday : pour un circuit filiforme fermé fixe $\Gamma$, la f.é.m. induite vaut

$$e = -\frac{\mathrm{d}\Phi}{\mathrm{d}t}$$

avec $\Phi = \iint_{S} \vec{B}\cdot \mathrm{d}\vec{S}$ flux du champ magnétique à travers toute surface $S$ s'appuyant sur $\Gamma$, orientée par le sens de parcours de $\Gamma$ (règle de la main droite) ; $e$ est comptée dans ce même sens.

Grandeurs : $\vec{E}$ en V/m, $\vec{B}$ en T, $\Phi$ en Wb, $e$ en V.

> [!METHODE]
> Toujours définir les grandeurs d'une loi : ici $\Phi$ est le flux de $\vec{B}$ (pas de $\vec{E}$) à travers une surface quelconque s'appuyant sur le circuit.

### Q2
> [!INDICATION]
> Les courants de Foucault circulent dans quel type de matériau ? Comparer la conductivité des métaux et celle des végétaux/minéraux.

#### Solution
L'induction ne développe des courants induits que dans les **conducteurs**. Les métaux, riches en électrons libres, sont le siège de courants de Foucault intenses sous l'action du champ magnétique variable de la bobine émettrice ; ces courants créent un champ magnétique propre détecté par la bobine réceptrice. Les végétaux et les minéraux usuels sont de **très mauvais conducteurs** : aucun courant induit appréciable, donc aucun champ induit détectable.

#### Compléments de cours — Partie I (induction)

**Équations de Maxwell et induction.** L'équation de Maxwell-Faraday, $\overrightarrow{\mathrm{rot}}\,\vec{E} = -\frac{\partial\vec{B}}{\partial t}$, montre qu'un champ magnétique variable dans le temps engendre un champ électrique tourbillonnaire. Pour un circuit filiforme fermé fixe $\Gamma$, le théorème de Stokes donne la loi de Faraday : $e = \oint_{\Gamma}\vec{E}\cdot\mathrm{d}\vec{l} = -\frac{\mathrm{d}\Phi}{\mathrm{d}t}$, où $\Phi$ est le flux de $\vec{B}$ à travers toute surface s'appuyant sur $\Gamma$. Le signe moins traduit la loi de Lenz : le courant induit s'oppose à la variation de flux qui lui donne naissance.

**Courants de Foucault.** Dans un conducteur massif soumis à un champ magnétique variable, des courants induits volumiques se développent (courants de Foucault) ; ils dissipent de l'énergie par effet Joule et créent un champ magnétique induit. C'est ce champ induit qui est détecté par la bobine réceptrice. Les très mauvais conducteurs (végétaux, minéraux usuels) ne laissent pas circuler de courants appréciables.

## Problème 1 — Partie II : Oscillations libres d'un circuit RLC série (Q3–Q10)

Cette partie fait mesurer la bobine (inductance $L$, résistance $r$) par deux régressions affines. **Rappels de cours** : loi des mailles, loi d'Ohm, relation condensateur $i = C\,\mathrm{d}v_C/\mathrm{d}t$ ; équation canonique du second ordre $\ddot{x} + \frac{\omega_0}{Q}\dot{x} + \omega_0^2 x = \omega_0^2 e(t)$ ; régimes pseudo-périodique ($Q > 1/2$), critique ($Q = 1/2$), apériodique ($Q < 1/2$) ; pseudo-période $T = \frac{T_0}{\sqrt{1-1/(4Q^2)}}$, $T_0 = 2\pi\sqrt{LC}$ ; résistance critique $R_c' = 2\sqrt{L/C}$.

### Q3
> [!INDICATION]
> Écrire la loi des mailles avec $i = C\,\mathrm{d}v_C/\mathrm{d}t$, puis diviser par $LC$.

> [!INDICATION]
> Identifier $\frac{1}{LC} = \omega_0^2$ et $\frac{R'}{L} = \frac{\omega_0}{Q}$ grâce à la définition $Q = \frac{L\omega_0}{R'}$.

#### Solution
Loi des mailles, avec $i = C\,\frac{\mathrm{d}v_C}{\mathrm{d}t}$ et $R' = R + R_g + r$ :

$$e(t) = R'\,i + L\frac{\mathrm{d}i}{\mathrm{d}t} + v_C$$

$$LC\frac{\mathrm{d}^2 v_C}{\mathrm{d}t^2} + R'C\frac{\mathrm{d}v_C}{\mathrm{d}t} + v_C = e(t)$$

En divisant par $LC$, avec $\omega_0^2 = \frac{1}{LC}$ et $\frac{R'}{L} = \frac{\omega_0}{Q}$ :

$$\boxed{\frac{\mathrm{d}^2 v_C}{\mathrm{d}t^2} + \frac{\omega_0}{Q}\frac{\mathrm{d}v_C}{\mathrm{d}t} + \omega_0^2 v_C = \omega_0^2 e(t)}$$

### Q4
> [!INDICATION]
> En régime libre, résoudre l'équation homogène : la pseudo-pulsation d'un oscillateur amorti de facteur de qualité $Q$ est $\omega = \omega_0\sqrt{1-1/(4Q^2)}$.

#### Solution
En régime libre ($e = 0$), l'équation caractéristique

$$x^2 + \frac{\omega_0}{Q}\,x + \omega_0^2 = 0$$

a pour discriminant $\Delta = \omega_0^2\left(\frac{1}{Q^2} - 4\right) < 0$ si $Q > 1/2$ ; ses racines $x = -\frac{\omega_0}{2Q} \pm \mathrm{j}\,\omega$ donnent un régime pseudo-périodique de pseudo-pulsation

$$\omega = \omega_0\sqrt{1 - \frac{1}{4Q^2}}$$

d'où

$$\boxed{T = \frac{2\pi}{\omega} = \frac{T_0}{\sqrt{1 - \dfrac{1}{4Q^2}}}}$$

avec

$$T_0 = 2\pi\sqrt{LC}$$

### Q5
> [!INDICATION]
> Élever $T$ au carré et exprimer $\frac{1}{4Q^2}$ avec $Q = \frac{1}{R'}\sqrt{L/C}$.

#### Solution
$$T^2 = \frac{4\pi^2 LC}{1 - \dfrac{R'^2 C}{4L}}$$

$$\boxed{T^2 = \frac{aC}{1 - bC}}$$

$$a = 4\pi^2 L$$

$$b = \frac{R'^2}{4L}$$

### Q6
> [!INDICATION]
> Si $bC \ll 1$, que devient $\frac{aC}{1-bC}$ au premier ordre ? La pente de la droite $T^2 = f(C)$ s'identifie alors à quel coefficient ?

> [!INDICATION]
> Justifier l'approximation avec l'ordonnée à l'origine mesurée ($-3{,}0\times10^{-9}$ SI) comparée aux valeurs de $T^2$.

#### Solution
Tant que $bC \ll 1$, $T^2 \approx 4\pi^2 L\,C$ : droite de pente $4\pi^2 L$. L'ordonnée à l'origine mesurée, $-3{,}0\times10^{-9}$ SI, est négligeable devant les valeurs de $T^2$ (jusqu'à $\approx 3{,}3\times10^{-6}$ SI pour $C = 1\ \mu$F) et le coefficient de corrélation vaut 0,999 : l'approximation est justifiée. Alors

$$4\pi^2 L = 3{,}3\ \text{SI}$$

$$\boxed{L = \frac{3{,}3}{4\pi^2} \approx 8{,}4\times10^{-2}\ \text{H} \approx 84\ \text{mH}}$$

> [!PIEGE]
> Ne pas confondre pente et ordonnée à l'origine : c'est la **pente** $3{,}3$ SI qui vaut $4\pi^2 L$, pas l'ordonnée à l'origine (négative et quasi nulle).

### Q7
> [!INDICATION]
> Le régime critique correspond au discriminant nul de l'équation caractéristique : écrire cette condition avec $Q = \frac{L\omega_0}{R'}$.

#### Solution
Discriminant nul : $\left(\frac{\omega_0}{Q_c}\right)^2 - 4\omega_0^2 = 0$, soit $Q_c = \frac{1}{2}$ :

$$R_c' = \frac{L\omega_0}{Q_c} = 2L\omega_0$$

$$\boxed{R_c' = 2\sqrt{\frac{L}{C}}}$$

### Q8
> [!INDICATION]
> Quels sont les trois régimes d'un circuit RLC série soumis à un échelon, et quelle est la signature de chacun sur la réponse indicielle ?

#### Solution
- **courbe 3** : elle franchit la valeur finale (elle passe en dessous) avant d'y revenir : **régime pseudo-périodique** ($R < R_c$, $Q > 1/2$) ;
- **courbe 2** : elle rejoint la valeur finale sans la franchir, plus vite que la courbe 1 : **régime critique** ($R = R_c$, $Q = 1/2$) ;
- **courbe 1** : monotone, la plus lente : **régime apériodique** ($R > R_c$, $Q < 1/2$).

> [!PIEGE]
> Le régime critique n'est pas la courbe qui s'approche le plus tôt de la valeur finale : la réponse pseudo-périodique y arrive avant, mais la dépasse. Le critique est le retour le plus rapide **sans dépassement**.

### Q9
> [!INDICATION]
> Exprimer $R_c = R_c' - R_g - r$ avec le résultat de Q7 : quelle droite obtient-on en fonction de $1/\sqrt{C}$ ? Quelles sont sa pente et son ordonnée à l'origine ?

> [!INDICATION]
> L'impédance de sortie du GBF se lit dans le document 2 ; discuter la précision d'une différence de deux grandes valeurs, et la difficulté de repérer le régime critique.

#### Solution
$R_c = 2\sqrt{L}\cdot\frac{1}{\sqrt{C}} - (R_g + r)$ : droite de pente $2\sqrt{L}$ et d'ordonnée $-(R_g + r)$. La modélisation affine donne pente $0{,}58$ SI et ordonnée $-81$ SI :

$$2\sqrt{L} = 0{,}58\ \text{SI} \ \Rightarrow\ L = (0{,}29)^2 \approx 8{,}4\times10^{-2}\ \text{H}$$

cohérent avec Q6. Le document 2 donne $R_g = 50\ \Omega$, d'où

$$\boxed{r = 81 - 50 = 31\ \Omega}$$

La mesure est peu précise : le régime critique se repère mal à l'oscilloscope (il ressemble beaucoup à un régime faiblement apériodique, courbes 2 et 1 de la figure 4), $r$ est une différence de deux valeurs grandes devant elle, l'ordonnée à l'origine est une extrapolation de régression loin des points mesurés et $R_g$ n'est connue qu'à ± 3 % (± 1,5 Ω) ; l'incertitude relative sur $r$ atteint plusieurs dizaines de pour cent.

### Q10
> [!INDICATION]
> La courbe présente un maximum marqué : quel phénomène, observé en régime sinusoïdal forcé, produit un tel pic ? Que représentent vraisemblablement l'abscisse (de 100 à 1000) et l'ordonnée ?

> [!INDICATION]
> Comparer l'abscisse du maximum à $f_0 = \frac{1}{2\pi\sqrt{LC}}$ calculée avec $L \approx 84$ mH et $C \leq 1\ \mu$F ; la largeur du pic renseigne sur la résistance totale du circuit.

#### Solution
La figure 6 présente un maximum marqué (≈ 151 vers 510) et décroît de part et d'autre : c'est une **courbe de résonance**. L'abscisse est la fréquence $f$ en hertz d'une excitation sinusoïdale, l'ordonnée l'amplitude de la réponse, vraisemblablement celle de l'intensité $i$.

**Réalisation** : le GBF délivre une tension sinusoïdale d'amplitude fixée ; à chaque fréquence, en régime sinusoïdal forcé, on relève à l'oscilloscope l'amplitude de la tension aux bornes de $R$, image de $i$, en resserrant les points autour du maximum.

**Compatibilité** : on lit $f_0 \approx 510$ Hz. Avec $L \approx 84$ mH et $C = 1{,}00\ \mu$F, la plus grande capacité disponible :

$$f_0 = \frac{1}{2\pi\sqrt{LC}} \approx 549\ \text{Hz}$$

soit un écart d'environ 7 %, compatible avec les incertitudes sur l'inductance et la capacité. Les fréquences de coupure lues à $151/\sqrt{2} \approx 107$ (environ 350 Hz et 710 Hz) ont pour moyenne géométrique 500 Hz, proche de $f_0$, comme pour une résonance en intensité ; la bande passante $\Delta f \approx 360$ Hz donne $R' = 2\pi L\,\Delta f \approx 190\ \Omega$, plausible puisque $R' \geq R_g + r = 81\ \Omega$.

> [!METHODE]
> Pour identifier une courbe dont la légende est perdue : repérer sa forme (droite, exponentielle, pic de résonance) et l'ordre de grandeur des abscisses, puis confronter la courbe aux grandeurs déjà mesurées.

#### Compléments de cours — Partie II (circuit RLC série)

**Équation canonique.** La loi des mailles d'un RLC série s'écrit $\ddot{v}_C + \frac{\omega_0}{Q}\dot{v}_C + \omega_0^2 v_C = \omega_0^2 e(t)$ avec $\omega_0 = 1/\sqrt{LC}$ et $Q = \frac{1}{R'}\sqrt{L/C}$. Le discriminant de l'équation caractéristique vaut $\omega_0^2(\frac{1}{Q^2}-4)$ : selon $Q > 1/2$, $Q = 1/2$ ou $Q < 1/2$, on obtient les régimes pseudo-périodique, critique et apériodique. En pseudo-périodique, la pseudo-pulsation est $\omega = \omega_0\sqrt{1-1/(4Q^2)}$ et la pseudo-période $T = T_0/\sqrt{1-1/(4Q^2)}$ avec $T_0 = 2\pi\sqrt{LC}$.

**Résistance critique.** Le régime critique ($Q = 1/2$) correspond à $R_c' = 2L\omega_0 = 2\sqrt{L/C}$ : c'est la plus petite résistance totale pour laquelle la réponse à un échelon ne dépasse pas la valeur finale.

**Mesure par régression affine.** De $T^2 = \frac{4\pi^2LC}{1 - R'^2C/(4L)}$, on tire $T^2 \approx 4\pi^2 L\,C$ quand $Q \gg 1/2$ (vérifié par une ordonnée à l'origine quasi nulle et un coefficient de corrélation proche de 1) : la pente du tracé de $T^2$ en fonction de $C$ donne $L$. De même, $R_c = 2\sqrt{L}\cdot\frac{1}{\sqrt{C}} - (R_g+r)$ : la pente du tracé de $R_c$ en fonction de $1/\sqrt{C}$ redonne $L$, et l'ordonnée à l'origine donne $R_g + r$. La soustraction de deux grandes valeurs (ordonnée à l'origine et $R_g$) et le repérage délicat du régime critique expliquent la faible précision sur $r$.

## Problème 1 — Partie III : Oscillateur quasi-sinusoïdal (Q11–Q15)

Cette partie entretient les oscillations du RLC grâce à une résistance négative. **Rappels de cours** : ALI idéal en régime linéaire ($i_+ = i_- = 0$, $v_+ = v_-$) ; diviseur de tension ; un dipôle de caractéristique $u = R_n i$ avec $R_n < 0$ fournit de l'énergie au lieu d'en dissiper ; oscillateur quasi-sinusoïdal : on règle le gain pour compenser exactement l'amortissement.

### Q11
> [!INDICATION]
> Avec $i_- = 0$, où passe le courant $i$ ? Écrire la tension aux bornes de $R_3$.

#### Solution
Le courant $i$ traverse entièrement $R_3$ reliant la sortie à l'entrée :

$$v_s = v_e - R_3\, i$$

### Q12
> [!INDICATION]
> Sur la figure 7, $R_1$ relie la sortie à l'entrée non inverseuse et $R_2$ relie celle-ci à la masse : avec $i_+ = 0$, c'est un diviseur de tension. Avec $v_+ = v_- = v_e$, exprimer $v_e$ en fonction de $v_s$.

#### Solution
Diviseur de tension ($R_1$ côté sortie, $R_2$ côté masse) :

$$v_e = \frac{R_2}{R_1 + R_2}\,v_s$$

> [!PIEGE]
> Lire le schéma avant d'appliquer la formule du diviseur : la tension prélevée est celle aux bornes de la résistance reliée à la masse, ici $R_2$.

### Q13
> [!INDICATION]
> Éliminer $v_s$ entre les deux relations précédentes pour obtenir $v_e$ en fonction de $i$ seul.

#### Solution
$$v_e = \frac{R_2}{R_1+R_2}\left(v_e - R_3\, i\right)$$

$$v_e\,\frac{R_1}{R_1+R_2} = -\frac{R_2 R_3}{R_1+R_2}\,i$$

$$\boxed{v_e = R_n\, i}$$

$$R_n = -\frac{R_2 R_3}{R_1} < 0$$

Le dipôle est une **résistance négative** $R_n = -R_2 R_3/R_1$.

### Q14
> [!INDICATION]
> Associer les deux circuits : écrire la loi des mailles avec la résistance totale $R + r + R_n$, éliminer $v_C$ grâce à la relation du condensateur (avec les orientations de la figure 8, $i = -C\,\mathrm{d}v_C/\mathrm{d}t$), puis dériver.

> [!INDICATION]
> Identifier $2\xi\omega_0 = \frac{R+r+R_n}{L}$.

#### Solution
Avec les orientations de la figure 8 ($i$ traverse $C$ de bas en haut, puis $R$, la bobine et le dipôle) :

$$v_C = L\frac{\mathrm{d}i}{\mathrm{d}t} + (R + r + R_n)\,i$$

En dérivant et avec $i = -C\,\mathrm{d}v_C/\mathrm{d}t$ :

$$\boxed{\frac{\mathrm{d}^2 i}{\mathrm{d}t^2} + 2\xi\omega_0\frac{\mathrm{d}i}{\mathrm{d}t} + \omega_0^2 i = 0}$$

$$\omega_0 = \frac{1}{\sqrt{LC}}$$

$$\xi = \frac{R + r + R_n}{2L\omega_0} = \frac{R + r + R_n}{2}\sqrt{\frac{C}{L}}$$

### Q15
> [!INDICATION]
> Des oscillations purement harmoniques non amorties correspondent à $\xi = 0$ : quelle valeur de $R_n$ ? D'où vient l'énergie compensant l'effet Joule ?

#### Solution
$\xi = 0$ donne

$$\boxed{R_n = -(R + r)}$$

soit $R_3 = \frac{R_1}{R_2}(R+r)$. La source d'énergie est **l'alimentation continue de l'ALI** (non représentée), qui compense les pertes Joule dans $R$ et $r$.

#### Compléments de cours — Partie III (résistance négative, oscillateur)

**ALI en régime linéaire.** Tant que la sortie n'est pas saturée, l'ALI idéal en contre-réaction vérifie $i_+ = i_- = 0$ et $v_+ = v_-$. Le diviseur de tension de la figure 7 ($R_1$ entre la sortie et l'entrée non inverseuse, $R_2$ entre celle-ci et la masse) donne $v_+ = \frac{R_2}{R_1+R_2}v_s$.

**Résistance négative.** Le montage de la figure 7 réalise un dipôle de caractéristique $v_e = R_n i$ avec $R_n = -R_2R_3/R_1 < 0$ : parcouru par un courant, il **fournit** de l'énergie au circuit au lieu d'en dissiper. Associé au RLC série, il remplace la résistance totale $R + r$ par $R + r + R_n$ ; l'équation de l'oscillateur s'écrit $\ddot{i} + 2\xi\omega_0\dot{i} + \omega_0^2 i = 0$ avec $\xi = \frac{R+r+R_n}{2}\sqrt{C/L}$. Le réglage $\xi = 0$ ($R_n = -(R+r)$) donne des oscillations sinusoïdales entretenues de pulsation $\omega_0$ : l'énergie est fournie par l'alimentation continue de l'ALI.

## Problème 1 — Partie IV : Détecteur de métaux (Q16–Q21)

Cette partie met en œuvre le battement de fréquence. **Rappels de cours** : couplage de deux bobines (inductance mutuelle $M$, équations $v_1 = L_1\mathrm{d}i_1/\mathrm{d}t + M\,\mathrm{d}i_2/\mathrm{d}t$) ; formule de trigonométrie $\cos a\cos b = \frac{1}{2}[\cos(a+b)+\cos(a-b)]$ ; filtre passe-bas RC de fréquence de coupure $f_c = \frac{1}{2\pi RC}$ ; phénomène de battements.

### Q16
> [!INDICATION]
> Deux oscillateurs réels peuvent-ils avoir exactement la même fréquence (tolérances des composants, dérive thermique) ? Comment règle-t-on le détecteur ?

#### Solution
Non : à cause des tolérances et des dérives, $f_r \neq f_d$ même sans métal. On rend réglable un composant de l'oscillateur de référence et on annule le battement en l'absence de métal (réglage du zéro).

### Q17
> [!INDICATION]
> Écrire l'équation de la maille métallique (inductance $L_m$, fermée, avec la f.é.m. mutuelle $M\,\mathrm{d}i/\mathrm{d}t$) pour relier $\mathrm{d}i_m/\mathrm{d}t$ à $\mathrm{d}i/\mathrm{d}t$.

> [!INDICATION]
> La tension aux bornes de la bobine de détection comporte trois termes : $ri$, $L\,\mathrm{d}i/\mathrm{d}t$ et le terme mutuel $M\,\mathrm{d}i_m/\mathrm{d}t$. Les regrouper.

#### Solution
Maille métallique :

$$v_m = L_m\frac{\mathrm{d}i_m}{\mathrm{d}t} + M\frac{\mathrm{d}i}{\mathrm{d}t} = 0$$

$$\frac{\mathrm{d}i_m}{\mathrm{d}t} = -\frac{M}{L_m}\frac{\mathrm{d}i}{\mathrm{d}t}$$

Tension aux bornes de la bobine de détection :

$$v_L = ri + L\frac{\mathrm{d}i}{\mathrm{d}t} + M\frac{\mathrm{d}i_m}{\mathrm{d}t} = ri + \left(L - \frac{M^2}{L_m}\right)\frac{\mathrm{d}i}{\mathrm{d}t}$$

$$\boxed{v_L(t) = ri + L'\frac{\mathrm{d}i}{\mathrm{d}t}}$$

$$L' = L\left(1 - \frac{M^2}{L L_m}\right)$$

### Q18
> [!INDICATION]
> $f_d = \frac{1}{2\pi\sqrt{L'C}}$ : linéariser $\frac{1}{\sqrt{1-\varepsilon}}$ avec $\varepsilon = \frac{M^2}{LL_m} \ll 1$.

#### Solution
$$\frac{\Delta f_d}{f_d} = \frac{1}{\sqrt{1-\varepsilon}} - 1 \approx \frac{\varepsilon}{2}$$

$$\boxed{\frac{\Delta f_d}{f_d} = \frac{M^2}{2LL_m}}$$

### Q19
> [!INDICATION]
> Appliquer la formule de trigo rappelée à $v_X = K v_{d0}v_{r0}\cos(2\pi f_d t)\cos(2\pi f_r t)$.

#### Solution
$$v_X(t) = \frac{K v_{d0} v_{r0}}{2}\left[\cos\big(2\pi(f_r+f_d)t\big) + \cos\big(2\pi(f_r-f_d)t\big)\right]$$

Spectre : deux raies d'amplitude $\frac{K v_{d0} v_{r0}}{2}$, à $f_r + f_d$ ($\approx 15$ kHz) et $|f_r - f_d| = \Delta f$ :

```text
v_X
 ▲       ▲                      ▲
 │       │                      │
 │      A/2                    A/2        avec A = K·v_d0·v_r0
 └───────┴──────────────────────┴───────► f
         Δf                     f_r+f_d
```

### Q20
> [!INDICATION]
> On veut garder la raie basse fréquence et rejeter la raie haute : quel filtre passif simple ? Quelles inégalités doit vérifier sa fréquence de coupure ?

> [!INDICATION]
> Le document 3 donne $f_r = f_d \approx 7{,}5$ kHz : en déduire un ordre de grandeur de $f_c$.

#### Solution
Un **filtre passe-bas** (cellule RC) de fréquence de coupure

$$\Delta f \ll f_c \ll f_r + f_d \approx 15\ \text{kHz}$$

$$\boxed{f_c \approx 1\ \text{kHz}}$$

(par exemple $R = 10$ kΩ, $C \approx 16$ nF).

### Q21
> [!INDICATION]
> D'après Q19, le signal est la somme d'une sinusoïde lente (à $\Delta f$) et d'une sinusoïde rapide (à $f_r + f_d$) : laquelle donne l'allure ondulée de la figure 11 ? Compter ses périodes sur la durée de l'enregistrement. Que reste-t-il après le passe-bas ?

#### Solution
La composante rapide ($f_r + f_d \approx 15$ kHz) épaissit la trace ; la composante lente, à $\Delta f$, donne l'ondulation : environ 9 périodes en 45 ms, soit $T \approx 5{,}0$ ms.

$$\Delta f = |f_r - f_d| = \frac{1}{T}$$

$$\boxed{\Delta f \approx 2{,}0\times10^{2}\ \text{Hz}}$$

En sortie du filtre passe-bas ($f_c \approx 1$ kHz), il ne reste que la composante à $\Delta f$ : une tension sinusoïdale de 200 Hz environ, d'amplitude de l'ordre de 0,5 V, audible (écouteur), dont la fréquence change quand un métal modifie $f_d$.

> [!PIEGE]
> Ne pas confondre les deux composantes : la rapide ($f_r+f_d \approx 15$ kHz), éliminée par le filtre, ne fait qu'épaissir la trace ; c'est la période de l'ondulation lente (à $\Delta f$, conservée) qu'on mesure.

#### Compléments de cours — Partie IV (couplage, battement, filtrage)

**Couplage de deux bobines.** Deux bobines d'inductances $L$, $L_m$ et d'inductance mutuelle $M$ vérifient $v_L = ri + L\frac{\mathrm{d}i}{\mathrm{d}t} + M\frac{\mathrm{d}i_m}{\mathrm{d}t}$ et $v_m = L_m\frac{\mathrm{d}i_m}{\mathrm{d}t} + M\frac{\mathrm{d}i}{\mathrm{d}t}$. Si la seconde bobine est une boucle fermée sans source ($v_m = 0$, métal assimilé à une spire de résistance nulle), alors $\frac{\mathrm{d}i_m}{\mathrm{d}t} = -\frac{M}{L_m}\frac{\mathrm{d}i}{\mathrm{d}t}$ et l'ensemble se comporte comme une inductance $L' = L - \frac{M^2}{L_m} = L\left(1-\frac{M^2}{LL_m}\right) < L$. La fréquence $f = \frac{1}{2\pi\sqrt{LC}}$ augmente donc légèrement quand un métal est présent : $\frac{\Delta f}{f} = \frac{M^2}{2LL_m}$.

**Battement et filtrage.** Le multiplieur délivre $v_X = K v_d v_r = \frac{K v_{d0}v_{r0}}{2}[\cos 2\pi(f_r+f_d)t + \cos 2\pi(f_r-f_d)t]$ : deux raies, l'une à la somme des fréquences ($\approx 15$ kHz), l'autre à leur différence $\Delta f$ (battement). Un filtre passe-bas RC de fréquence de coupure $f_c = \frac{1}{2\pi RC}$ intermédiaire ($\Delta f \ll f_c \ll f_r+f_d$, par exemple $f_c \approx 1$ kHz) ne conserve que la composante à $\Delta f$. La période de l'ondulation lente du signal enregistré donne $\Delta f = 1/T$ (figure 11 : T ≈ 5 ms, soit Δf ≈ 200 Hz).

## Problème 2 — Partie I : Moteur diesel à admission atmosphérique (Q22–Q27)

Cette partie modélise le moteur 4 temps par un cycle ditherme. **Rappels de cours** : les quatre temps du moteur diesel (admission, compression, combustion/détente, échappement) ; modélisation en cycle fermé ABCDEA ; diagramme de Clapeyron $(p,V)$, un cycle parcouru en sens horaire est moteur ($W = -\oint p\,\mathrm{d}V < 0$) ; premier principe sur un cycle ; rendement $\eta = |W|/Q_c$ ; inégalité de Clausius, rendement de Carnot $\eta_C = 1 - T_f/T_c$.

### Q22
> [!INDICATION]
> Dans le modèle ditherme, quelles températures extrêmes $T_c$ et $T_f$ de l'énoncé correspondent à la combustion et à l'atmosphère ?

#### Solution
- **source chaude** : la combustion du mélange air/carburant dans le cylindre ($T_c = 2765$ K) ;
- **source froide** : l'atmosphère extérieure ($T_f = 300$ K).

### Q23
> [!INDICATION]
> Schéma-bloc du ditherme : le fluide (air du cycle) échange $Q_c$ avec la source chaude et $Q_f$ avec la source froide, et fournit $W$ au vilebrequin. Quels signes avec la convention « reçu par l'air » ?

#### Solution
```text
                    source chaude (combustion, T_c)
                                   │
                                   │ Q_c > 0
                                   ▼
 ┌─────────────┐  W < 0  ┌───────────────────┐
 │ vilebrequin │ ──────► │  air d'admission  │
 └─────────────┘         │ (fluide du cycle) │
                         └───────────────────┘
                                   ▲
                                   │ Q_f < 0
                                   │
                    source froide (atmosphère, T_f)
```

Toutes les flèches sont orientées vers l'air (grandeurs reçues, algébriques) : $Q_c > 0$, $Q_f < 0$, $W < 0$ ; en réalité l'air cède du travail au vilebrequin et de la chaleur à l'atmosphère.

### Q24
> [!INDICATION]
> Placer A (V max, p min), B (V min après compression), C (même V, p max), D (même p, V intermédiaire), E (V max, p intermédiaire). Quels segments sont verticaux, horizontaux, ou des arcs $pV^\gamma = \text{cste}$ ?

> [!INDICATION]
> Le sens de parcours (horaire ?) se lit sur le diagramme : relier au signe de $W = -\oint p\,\mathrm{d}V$.

#### Solution
```text
 p
 ▲
 │     C ●───────● D
 │       │        ╲
 │     B ●          ╲
 │        ╲           ╲
 │          ╲            ╲
 │             ╲            ╲
 │                ╲           ╲
 │                    ╲         ● E
 │                         ╲    │
 │                           ───● A
 └───────┼──────────────────────┼─────► V
        V_B                    V_A
```

AB : compression adiabatique ; BC : isochore ; CD : isobare ; DE : détente adiabatique ; EA : isochore (A et E au même volume $V_A$). Parcours A → B → C → D → E → A **horaire** donc $\oint p\,\mathrm{d}V > 0$ et $W = -\oint p\,\mathrm{d}V < 0$ : **cycle moteur**.

### Q25
> [!INDICATION]
> $\eta = |W|/Q_c$ ; éliminer $W$ avec le premier principe sur le cycle ($\Delta U = 0$).

#### Solution
$W + Q_c + Q_f = 0$ donc $|W| = Q_c + Q_f$ :

$$\boxed{\eta = \frac{Q_c + Q_f}{Q_c} = 1 + \frac{Q_f}{Q_c}}$$

### Q26
> [!INDICATION]
> Pour un cycle de Carnot réversible, Clausius est une égalité : $\frac{Q_f}{T_f} + \frac{Q_c}{T_c} = 0$. Combiner avec Q25.

#### Solution
Second principe pour l'air sur un cycle : $0 = \frac{Q_c}{T_c} + \frac{Q_f}{T_f} + S_{\text{créée}}$ ; le cycle de Carnot (deux isothermes, deux adiabatiques réversibles) est réversible, $S_{\text{créée}} = 0$, d'où $\frac{Q_f}{Q_c} = -\frac{T_f}{T_c}$. Avec Q25 :

$$\eta_C = 1 + \frac{Q_f}{Q_c} = 1 - \frac{T_f}{T_c}$$

$$\boxed{\eta_C = 1 - \frac{300}{2765} \approx 0{,}89 \ \text{soit}\ 89\ \%}$$

### Q27
> [!INDICATION]
> Compter les cycles par seconde : un cycle = 2 tours, 4 cylindres, 3600 tr/min. Puissance thermique totale = nombre de cycles/s × 5587 J.

> [!INDICATION]
> Rendement = puissance mécanique (1 ch = 735 W) / puissance thermique ; comparer à Carnot.

#### Solution
$P = 125 \times 735 = 91\,875$ W. Cycles/s : $\frac{3600}{60\times2}\times4 = 120$. Donc

$$\dot{Q}_c = 120 \times 5587 = 6{,}70\times10^{5}\ \text{W}$$

$$\eta = \frac{91\,875}{6{,}70\times10^5} \approx 0{,}137$$

$$\boxed{\eta \approx 14\ \%}$$

Très inférieur à Carnot (89 %) : irréversibilités nombreuses (combustion, transferts thermiques finis, frottements, échappement chaud).

> [!PIEGE]
> Lire à quoi se rapportent les 5 587 J : ici à un cylindre sur un cycle (« deux tours du piston »), d'où le facteur 4. Rapportés au moteur entier, ils donneraient $\eta \approx 55\ \%$, encore inférieur à Carnot.

#### Compléments de cours — Problème 2, partie I (moteur ditherme)

**Cycle du moteur diesel modélisé.** Le cycle fictif fermé ABCDEA du diagramme de Clapeyron comprend une compression adiabatique AB, un échauffement isochore BC (combustion), un échauffement isobare CD (injection), une détente adiabatique DE et une détente isochore EA (échappement modélisé). Parcouru en sens horaire, il fournit du travail : $W = -\oint p\,\mathrm{d}V < 0$.

**Rendement et limite de Carnot.** Sur un cycle, $\Delta U = 0$ donc $W + Q_c + Q_f = 0$, et $\eta = \frac{|W|}{Q_c} = 1 + \frac{Q_f}{Q_c}$. Pour un cycle réversible de Carnot entre $T_f$ et $T_c$, $\frac{Q_f}{T_f} + \frac{Q_c}{T_c} = 0$ (égalité de Clausius), d'où $\eta_C = 1 - \frac{T_f}{T_c} = 1 - \frac{300}{2765} \approx 89\ \%$. Tout moteur réel est irréversible : son rendement reste très en dessous de cette limite.

## Problème 2 — Partie II : Moteur diesel équipé d'un turbocompresseur (Q28–Q51)

Cette partie quantifie la suralimentation et le turbocompresseur. **Rappels de cours** : gaz parfait ($pV = nRT$, $\rho = pM/(RT)$) ; loi de Laplace isentropique $\frac{T_2}{T_1} = \left(\frac{p_2}{p_1}\right)^{\frac{\gamma-1}{\gamma}}$ ; premier principe système ouvert $\Delta h + \Delta e_c + \Delta e_p = w_u + q$ ; rendement isentropique d'une machine thermique ; efficacité d'un échangeur $\varepsilon = \frac{T_B - T_{Be}}{T_B - T_r}$ ; TEC pour un solide en rotation.

### Q28
> [!INDICATION]
> Partir de $pV = nRT$ et $m = nM$ pour éliminer $n$ et $V$.

#### Solution
$$\rho = \frac{pM}{RT} = \frac{p}{rT}$$

$$r = \frac{R}{M} = \frac{8{,}314}{29{,}0\times10^{-3}} \approx 287\ \text{J}\cdot\text{kg}^{-1}\cdot\text{K}^{-1}$$

### Q29
> [!INDICATION]
> $\rho = p/(rT)$ : que fait le compresseur sur $p$ et sur $T$ ? Que fait l'échangeur sur $T$ à $p$ constante ?

#### Solution
Le compresseur élève $p$ (densifie) mais chauffe le gaz ; l'échangeur refroidit l'air comprimé à $p$ quasi constante, ce qui remonte $\rho$ : plus de masse d'air, donc de carburant, donc de puissance. Les deux sont montés en série sur l'admission.

### Q30
> [!INDICATION]
> Inverser les définitions des grandeurs réduites : $N_C = N\sqrt{T_0/T_A}$ et $q_C = q_A\frac{\sqrt{T_A/T_0}}{p_A/p_0}$ avec les valeurs du tableau 1.

#### Solution
$$T_0 = T_A\left(\frac{N_C}{N}\right)^2 = 298\times\left(\frac{157}{160}\right)^2 \approx 287\ \text{K}$$

$$p_0 = p_A\,\frac{q_C}{q_A}\sqrt{\frac{T_0}{T_A}} \approx 950 \times \frac{180{,}6}{166{,}7} \times 0{,}98 \approx 1\,010\ \text{hPa}$$

Aux arrondis près :

$$\boxed{p_0 \approx 1013\ \text{hPa} = 1{,}013\ \text{bar}\ (1\ \text{atm}), \qquad T_0 \approx 288\ \text{K}\ (15\ °\text{C})}$$

### Q31
> [!INDICATION]
> Reprendre le tableau 1 et convertir les hPa en bar ; A et B côté admission (compresseur), C et D côté échappement (turbine).

#### Solution

| Points $i$ | A (admission) | B (admission) | C (échappement) | D (échappement) |
|---|---|---|---|---|
| $T_i$ (°C) | 25,0 | 127 | 750 | 450 |
| $p_i$ (bar) | 0,950 | 2,018 | 2,247 | 1,300 |

### Q32
> [!INDICATION]
> Écrire $pV^\gamma = \text{cste}$ et en éliminer $V$ avec $pV = nRT$ pour ne garder que $p$ et $T$.

#### Solution
$$pV^\gamma = \text{constante}$$

$$\frac{T_2}{T_1} = \left(\frac{p_2}{p_1}\right)^{\frac{\gamma-1}{\gamma}}$$

### Q33
> [!INDICATION]
> Calculer les températures de sortie isentropiques du compresseur et de la turbine (loi de Laplace) et les comparer aux valeurs mesurées du tableau 1. Interpréter le sens de chaque écart.

#### Solution
Compresseur ($\pi_C \approx 2{,}12$) :

$$T_{B,s} = 298 \times (2{,}12)^{0{,}275} \approx 367\ \text{K} \approx 94\ °\text{C} < T_B = 127\ °\text{C}$$

compression **non isentropique** (irréversibilités internes, $\eta_C \approx 0{,}67$).

Turbine ($\pi_T \approx 1{,}73$) :

$$T_{D,s} = 1023 \times (0{,}579)^{0{,}275} \approx 880\ \text{K} \approx 607\ °\text{C} > T_D = 450\ °\text{C}$$

détente **non isentropique** non plus ; l'écart dans ce sens traduit surtout des pertes thermiques vers l'extérieur (détente non adiabatique).

### Q34
> [!INDICATION]
> Écrire le premier principe en régime stationnaire pour un système ouvert, par unité de masse, en faisant apparaître enthalpie, énergies cinétique et potentielle, travail utile et chaleur.

#### Solution
$$\Delta h + \Delta e_c + \Delta e_p = w_u + q$$

$h$ : enthalpie massique ; $e_c = v^2/2$ ; $e_p = gz$ ; $w_u$ : travail utile massique reçu (hors travail des forces de pression) ; $q$ : chaleur massique reçue. En puissances : $\dot{m}(\Delta h + \Delta e_c + \Delta e_p) = P_u + P_{\text{th}}$.

### Q35
> [!INDICATION]
> Appliquer Q34 au compresseur en négligeant $\Delta e_c$, $\Delta e_p$ et les pertes thermiques : quelle puissance pour l'air ?

#### Solution
$$P_C = q_A\,c_p\,(T_B - T_A)$$

$$P_C = 0{,}1667 \times 1050 \times 102 \approx 1{,}79\times10^{4}\ \text{W}$$

$$\boxed{P_C \approx 17{,}9\ \text{kW}}$$

### Q36
> [!INDICATION]
> $\eta_C = P_{C,s}/P_C$ ; $P_{C,s}$ se calcule avec la température de sortie isentropique $T_{B,s} = T_A\pi_C^{(\gamma-1)/\gamma}$.

#### Solution
$$\eta_C = \frac{T_{B,s} - T_A}{T_B - T_A}$$

$$\boxed{\eta_C = \frac{T_A}{T_B - T_A}\left(\pi_C^{\frac{\gamma-1}{\gamma}} - 1\right)}$$

### Q37
> [!INDICATION]
> Repérer le point de fonctionnement sur la carte ($\pi_C = p_B/p_A$, débit réduit $q_C$) et lire l'isorendement ; vérifier avec la formule de Q36 et le tableau 1.

#### Solution
Le point ($\pi_C \approx 2{,}12$, $q_C \approx 0{,}18$ kg/s) se place sur l'isorendement 70 % (étiquette « 70 % » de droite), entre les vitesses réduites 145 000 et 165 000 tr/min ($N_C = 157\,000$ tr/min) :

$$\boxed{\eta_C \approx 0{,}70}$$

Contrôle par Q36 et le tableau 1 : $\eta_C = \frac{298\times(2{,}12^{0{,}275}-1)}{102} \approx 0{,}67$, en accord à la précision de lecture près.

### Q38
> [!INDICATION]
> $T_{B,s} = T_A\pi_C^{(\gamma-1)/\gamma}$ puis $P_{C,s} = q_A c_p (T_{B,s} - T_A)$ ; comparer $T_{B,s}$ à $T_B$ mesurée.

> [!INDICATION]
> Si « théorique » désigne la prévision de la carte, inverser la formule de Q36 avec le $\eta_C$ lu en Q37 pour obtenir $T_B$, puis $P_C$ par Q35.

#### Solution
$$T_{B,s} \approx 367\ \text{K} \approx 94\ °\text{C}$$

$$P_{C,s} = 0{,}1667 \times 1050 \times 68{,}8 \approx 1{,}20\times10^{4}\ \text{W}$$

$$\boxed{T_{B,s} \approx 94\ °\text{C}, \qquad P_{C,s} \approx 12{,}0\ \text{kW}}$$

$T_B = 127\ °\text{C} > 94\ °\text{C}$ : la compression réelle dissipe plus, d'où $P_C = 17{,}9$ kW $> P_{C,s}$ (rapport $= \eta_C \approx 0{,}67$).

Avec le rendement de la carte (Q37), la prévision serait :

$$T_B = T_A + \frac{T_{B,s} - T_A}{\eta_C} \approx 298 + \frac{68{,}7}{0{,}70} \approx 396\ \text{K}$$

soit environ 123 °C et $P_C \approx 17{,}2$ kW : la valeur effective, 127 °C, n'en diffère que de 4 K.

### Q39
> [!INDICATION]
> Avec $\rho = p/(rT)$, former le rapport $\rho_B/\rho_A$ avec les pressions et températures du tableau 1.

#### Solution
$$\frac{\rho_B - \rho_A}{\rho_A} = \frac{p_B}{p_A}\cdot\frac{T_A}{T_B} - 1$$

$$\frac{\rho_B - \rho_A}{\rho_A} = 2{,}124 \times \frac{298{,}15}{400{,}15} - 1 \approx 0{,}58$$

$$\boxed{\frac{\rho_B - \rho_A}{\rho_A} \approx +58\ \%}$$

La masse d'air admise par cycle augmente d'environ 58 %, d'où le gain de puissance. L'échauffement limite ce gain (à température constante, +112 %, comme la pression) : d'où l'échangeur, qui refroidit l'air comprimé avant les cylindres (II.3).

### Q40
> [!INDICATION]
> Bilan thermique de l'échangeur : $\varepsilon = 0{,}56$ donne $T_B - T_{Be}$ ; la puissance échangée vaut $q_A c_p (T_B - T_{Be})$.

> [!INDICATION]
> Côté air extérieur : débit balayé $q_r = \rho_r S V$ (surface avant × vitesse du véhicule), réchauffé de $\Delta T_r = 10$ K au maximum. Égaler les deux puissances et isoler $S$. Choisir une vitesse de véhicule et conclure.

#### Solution
Hypothèses : régime stationnaire, échangeur adiabatique vers l'extérieur, $T_r = 25\ °\text{C}$, $\rho_r \approx 1{,}18\ \text{kg/m}^3$, $\Delta T_r = 10$ K, $V$ = vitesse du véhicule.

$$T_B - T_{Be} = \varepsilon(T_B - T_r) = 0{,}56 \times 102 \approx 57\ \text{K}$$

$$P_{\text{échangée}} = q_A c_p (T_B - T_{Be}) = 0{,}23 \times 1050 \times 57 \approx 1{,}38\times10^{4}\ \text{W}$$

$$S = \frac{q_A(T_B - T_{Be})}{\rho_r V \Delta T_r}$$

Avec $V = 90$ km/h $= 25$ m/s :

$$S = \frac{0{,}23 \times 57}{1{,}18 \times 25 \times 10} \approx 4{,}4\times10^{-2}\ \text{m}^2$$

$$\boxed{S \approx 0{,}04\ \text{m}^2\ \text{à}\ 90\ \text{km/h}\ (\approx 0{,}08\ \text{m}^2\ \text{à}\ 50\ \text{km/h})}$$

Ordre de grandeur compatible avec un intercooler compact de citadine (face avant de quelques centaines de cm²).

> [!METHODE]
> Résolution de problème ouverte : toujours annoncer les hypothèses, écrire le bilan (ici thermique) sur chaque fluide, puis éliminer le débit inconnu grâce à la contrainte du constructeur ($\Delta T_r = 10$ K).

### Q41
> [!INDICATION]
> Un cycle = 2 tours : fréquence des cycles $N/120$, avec $N$ en tr/min. Chaque cylindre rejette par cycle son volume balayé $C$ de gaz dans l'état $(T_C, p_C)$, de masse volumique $\rho_C = p_C/(rT_C)$ ; ne pas oublier les quatre cylindres.

> [!INDICATION]
> Pour comparer à la mesure, penser à la conservation de la masse : débit rejeté = débit d'air admis + débit de carburant.

#### Solution
$f_{\text{cycle}} = \frac{4400}{120} \approx 36{,}7$ cycles par seconde ; dans l'état $(T_C, p_C)$ :

$$\rho_C = \frac{p_C}{r\,T_C} = \frac{224\,700}{287 \times 1023} \approx 0{,}765\ \text{kg}\cdot\text{m}^{-3}$$

Avec quatre cylindres de $C = 2{,}50$ dm³ (« volume d'un cylindre », tableau 1) :

$$q_g = 4\,\rho_C\,C\,f_{\text{cycle}} = 4 \times 0{,}765 \times 2{,}50\times10^{-3} \times 36{,}7$$

$$\boxed{q_g \approx 0{,}28\ \text{kg/s}}$$

Mesure du document 5 : 176 g/s, soit l'air admis plus le carburant (166,7 + 9,3 g/s). Bon ordre de grandeur, mais l'estimation dépasse la mesure d'environ 60 % : le modèle (chaque cylindre vidé d'un volume $C$ de gaz dans l'état $(T_C, p_C)$) est grossier. Le débit d'air mesuré n'est d'ailleurs compatible qu'avec une cylindrée **totale** de 2,50 dm³ ($\rho_B C f_{\text{cycle}} \approx 161$ g/s avec $\rho_B = p_B/(rT_B) \approx 1{,}76\ \text{kg}\cdot\text{m}^{-3}$) ; avec cette lecture, le calcul dans l'état $(T_C, p_C)$ ne donnerait que 70 g/s : c'est la masse admise qui fixe le débit.

> [!PIEGE]
> L'énoncé impose l'état $(T_C, p_C)$ des gaz à l'entrée de la turbine : ne pas lui substituer celui de l'air admis sans le dire, et signaler sur la copie l'incohérence de la donnée « volume d'un cylindre ».

### Q42
> [!INDICATION]
> Premier principe ouvert sur la turbine, adiabatique, $\Delta e_c \approx \Delta e_p \approx 0$ : $P_T = q_g c_p (T_D - T_C)$. Commenter le signe.

#### Solution
Avec le débit mesuré $q_g = 176$ g/s (tableau 1), plus fiable que l'estimation de Q41 :

$$P_T = q_g\,c_p\,(T_D - T_C) = 0{,}176 \times 1050 \times (723 - 1023) \approx -5{,}5\times10^{4}\ \text{W}$$

$$\boxed{P_T \approx -55\ \text{kW}}$$

$P_T < 0$ : les gaz **cèdent** de la puissance à la turbine ($|P_T| \approx 55$ kW reçus par la turbine).

### Q43
> [!INDICATION]
> $\eta_{TC} = P_C/|P_T|$ avec les valeurs de Q35 et Q42. D'où viennent les pertes ?

#### Solution
$$\eta_{TC} = \frac{17{,}9}{55{,}4} \approx 0{,}32$$

$$\boxed{\eta_{TC} \approx 32\ \%}$$

Pertes : irréversibilités aérodynamiques (compresseur $\eta_C \approx 0{,}67$, turbine), pertes thermiques vers l'extérieur, frottements dans les paliers, pertes de charge et fuites.

### Q44
> [!INDICATION]
> La roue de compresseur et la turbine appartiennent au système $S$ : appliquer le principe des actions réciproques entre l'air/les gaz et $S$.

#### Solution
$$P_C' = -P_C$$

$$P_T' = -P_T$$

### Q45
> [!INDICATION]
> Énergie cinétique d'un solide en rotation à vitesse angulaire $N$ autour d'un axe fixe.

#### Solution
$$E_c = \frac{1}{2}J N^2$$

### Q46
> [!INDICATION]
> TEC sur $S$ dans le référentiel du sol : $\frac{\mathrm{d}E_c}{\mathrm{d}t} = P_T' + P_C' + P_f$ ; remplacer $E_c$ et les puissances de Q44.

#### Solution
$$\frac{\mathrm{d}E_c}{\mathrm{d}t} = P_T' + P_C' + P_f$$

$$J N\frac{\mathrm{d}N}{\mathrm{d}t} = -P_T - P_C - fN^2$$

### Q47
> [!INDICATION]
> Exprimer les puissances en couples : $P_T' = \Gamma_T N$, $P_C' = -\Gamma_C N$, $P_f = -fN^2$ ; simplifier par $N$ et mettre sous la forme $\frac{\mathrm{d}N}{\mathrm{d}t} + \frac{N}{\tau} = \frac{\Gamma_T - \Gamma_C}{J}$.

#### Solution
$$J\frac{\mathrm{d}N}{\mathrm{d}t} = \Gamma_T - \Gamma_C - fN$$

$$\boxed{\frac{\mathrm{d}N}{\mathrm{d}t} + \frac{N}{\tau} = \frac{\Gamma_T - \Gamma_C}{J}}$$

$$\tau = \frac{J}{f}$$

### Q48
> [!INDICATION]
> Équation linéaire du premier ordre en $N$ à coefficients constants, avec $N(0) = 0$ : solution = régime forcé + régime transitoire exponentiel.

#### Solution
$$\boxed{N(t) = \frac{\Gamma_T - \Gamma_C}{f}\left(1 - e^{-t/\tau}\right)}$$

avec $\tau = J/f$ ; $N$ tend vers $N_\infty = \frac{\Gamma_T - \Gamma_C}{f}$.

### Q49
> [!INDICATION]
> Pour que $N$ croisse à partir de 0, quelle inégalité sur les couples ?

#### Solution
Il faut $\Gamma_T > \Gamma_C$ (couple moteur de la turbine supérieur au couple résistant du compresseur).

### Q50
> [!INDICATION]
> Masse volumique divisée par 3 : que devient le moment d'inertie $J$ du rotor ? Et la constante de temps $\tau = J/f$ ?

#### Solution
$J$ est divisé par environ 3, donc $\tau = J/f$ diminue : montée en régime plus rapide, « turbo lag » réduit, meilleure réponse en accélération.

### Q51
> [!INDICATION]
> À 160 000 tr/min, que se passe-t-il sans huile dans les paliers ? Quels rôles jouent le film d'huile et l'amorçage ?

#### Solution
Sans lubrification : contact métal-métal, échauffement destructeur et usure rapide. L'huile forme un film lubrifiant (moins de frottement et d'usure) et évacue la chaleur. L'amorçage (figure 18) garantit l'huile dès le démarrage.

#### Compléments de cours — Problème 2, partie II (turbocompresseur)

**Gaz parfait et suralimentation.** $\rho = \frac{pM}{RT} = \frac{p}{rT}$ avec $r = R/M \approx 287\ \text{J}\cdot\text{kg}^{-1}\cdot\text{K}^{-1}$ : à volume de cylindre fixé, la masse d'air admise croît avec $p$ et décroît avec $T$. Le compresseur élève $p$ (au prix d'un échauffement), l'intercooler refroidit à $p$ constante : d'où le gain de remplissage. Pour une transformation isentropique, $\frac{T_2}{T_1} = \left(\frac{p_2}{p_1}\right)^{\frac{\gamma-1}{\gamma}}$ avec $\gamma = 1{,}38$, soit $\frac{\gamma-1}{\gamma} \approx 0{,}275$.

**Premier principe système ouvert et rendement isentropique.** En régime stationnaire, $\dot{m}(\Delta h + \Delta e_c + \Delta e_p) = P_u + P_{\text{th}}$. Pour une machine adiabatique sans variation d'énergie cinétique/potentielle, $P = \dot{m}c_p\Delta T$. Le rendement isentropique d'un compresseur est $\eta_C = \frac{P_{C,s}}{P_C} = \frac{T_{B,s}-T_A}{T_B-T_A}$, avec $T_{B,s} = T_A\pi_C^{(\gamma-1)/\gamma}$ et $\pi_C = p_B/p_A$. Les grandeurs réduites d'une carte de compresseur sont $N_C = N\sqrt{T_0/T_A}$ et $q_C = q_A\frac{\sqrt{T_A/T_0}}{p_A/p_0}$ ; ici $p_0 \approx 1013$ hPa et $T_0 \approx 288$ K (15 °C).

**Échangeur.** Efficacité $\varepsilon = \frac{T_B - T_{Be}}{T_B - T_r}$ ; la puissance échangée $\Phi = q_A c_p (T_B - T_{Be})$ est gagnée par l'air extérieur de balayage, de débit $\rho_r S V$, qui ne doit pas se réchauffer de plus de $\Delta T_r = 10$ K : d'où $S = \frac{q_A(T_B-T_{Be})}{\rho_r V \Delta T_r}$.

**Dynamique du rotor.** TEC sur le système $S$ (arbre + turbine + roue) : $J N\frac{\mathrm{d}N}{\mathrm{d}t} = P_T' + P_C' + P_f = N(\Gamma_T - \Gamma_C - fN)$, soit $\frac{\mathrm{d}N}{\mathrm{d}t} + \frac{N}{\tau} = \frac{\Gamma_T-\Gamma_C}{J}$ avec $\tau = J/f$. À couples constants et $N(0)=0$ : $N(t) = \frac{\Gamma_T-\Gamma_C}{f}(1-e^{-t/\tau})$. Le démarrage exige $\Gamma_T > \Gamma_C$ ; alléger le rotor (céramiques, masse volumique 3 fois moindre) divise $J$ donc $\tau$ et accélère la montée en régime.

## Bilan

**Méthodes à retenir** :

- **Induction** : Maxwell-Faraday locale, loi de Faraday $e = -\mathrm{d}\Phi/\mathrm{d}t$ ; seuls les conducteurs développent des courants de Foucault significatifs (Q1–Q2).
- **RLC série** : équation canonique, $T = T_0/\sqrt{1-1/(4Q^2)}$, $T^2 = \frac{aC}{1-bC}$, $R_c' = 2\sqrt{L/C}$ ; régimes pseudo-périodique, critique et apériodique (courbes 3, 2 et 1 de la figure 4) ; mesure de $L$ et $r$ par régressions affines, validée par une courbe de résonance (Q3–Q10).
- **Oscillateur à résistance négative** : $R_n = -R_2R_3/R_1$ (ALI + diviseur), oscillations entretenues pour $R_n = -(R+r)$, $\xi = \frac{R+r+R_n}{2}\sqrt{C/L}$ (Q11–Q15).
- **Battement de fréquence** : couplage mutuel $L' = L(1 - M^2/(LL_m))$, $\Delta f_d/f_d = M^2/(2LL_m)$ ; multiplieur → deux raies ($f_r+f_d$ et $\Delta f$) ; passe-bas $f_c \approx 1$ kHz $\ll 15$ kHz ; écart lu sur la figure 11 : Δf ≈ 200 Hz (Q16–Q21).
- **Thermodynamique du moteur** : cycle ABCDEA en diagramme de Clapeyron (sens horaire = moteur), $\eta = 1 + Q_f/Q_c$, Carnot $\eta_C = 1 - T_f/T_c \approx 89\ \%$, rendement réel $\approx 14\ \%$ (Q22–Q27).
- **Turbocompresseur** : $\rho = p/(rT)$, $r = R/M \approx 287\ \text{J}\cdot\text{kg}^{-1}\cdot\text{K}^{-1}$ ; grandeurs réduites ($p_0 \approx 1013$ hPa, $T_0 \approx 288$ K) ; loi de Laplace, $\pi_C \approx 2{,}12$, $T_{B,s} \approx 94\ °\text{C}$, $\eta_C \approx 0{,}70$ sur la carte (0,67 d'après le tableau 1), $P_C \approx 17{,}9$ kW, $\Delta\rho/\rho_A \approx +58\ \%$ ; échangeur $\varepsilon = 0{,}56$, $S \approx 0{,}04$–$0{,}08\ \text{m}^2$ ; débit estimé $q_g \approx 0{,}28$ kg/s contre 176 g/s mesurés ; turbine $P_T \approx -55$ kW, $\eta_{TC} \approx 32\ \%$ (Q28–Q43).
- **Dynamique de rotation** : TEC, $\frac{\mathrm{d}N}{\mathrm{d}t} + \frac{N}{\tau} = \frac{\Gamma_T - \Gamma_C}{J}$, $\tau = J/f$, $N(t) = \frac{\Gamma_T-\Gamma_C}{f}(1-e^{-t/\tau})$, condition $\Gamma_T > \Gamma_C$, intérêt des céramiques ($J$ divisé par 3) (Q44–Q51).

**Pré-requis à revoir** : équations de Maxwell et induction, régimes transitoires du RLC série, ALI en régime linéaire, battements et filtrage, gaz parfait et loi de Laplace, premier principe système ouvert, cycles thermodynamiques et rendement, TEC appliqué à un solide en rotation.

**Questions classiques transposables** : Q3–Q7 (RLC série, facteur de qualité, résistance critique), Q13–Q15 (résistance négative, oscillateur entretenu), Q17–Q18 (couplage mutuel, variation relative de fréquence), Q19–Q21 (battement, filtre passe-bas), Q24–Q27 (cycle moteur, Carnot), Q33–Q38 (isentropique, rendement de compresseur), Q39–Q40 (masse volumique, échangeur), Q46–Q48 (montée en régime d'un rotor).

**Limites** : les valeurs tirées des figures (Q8, Q10, Q21, Q37) sont des lectures graphiques, à la précision du tracé ; Q27 et Q41 dépendent de la lecture d'une donnée de l'énoncé (énergie par cylindre, cylindrée par cylindre), discutée dans la réponse.
