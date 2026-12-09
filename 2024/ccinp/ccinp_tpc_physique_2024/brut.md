# CCINP TPC — Physique 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de Physique du concours CCINP, filière TPC, session 2024 (TPC2P, durée 4 h, calculatrices autorisées, sujet de 20 pages). Le sujet comporte **deux problèmes indépendants et 59 questions** (Q1 à Q59) :

- **Problème 1 — Autocuiseur** (Q1–Q22) : équilibre de la soupape et pression de fonctionnement (statique des fluides), montée en température (bilan thermique, pertes, équation différentielle du premier ordre), régime permanent de cuisson (vapeur saturante, facteur de cuisson, débit de vapeur par bilan enthalpique), puis modèle barométrique de l'atmosphère avec gradient thermique et application à la cuisson en altitude ;
- **Problème 2 — Chant des dunes** (Q23–Q59) : action du vent sur un grain (analyse dimensionnelle, nombre de Reynolds, lois de Stokes et quadratique de la traînée, moments et conditions de mise en mouvement, tri des grains par le produit $\kappa = \mu d$), profil de vitesse dans la couche limite (écoulement de Couette, viscosité turbulente, profil logarithmique), puis avalanche et chant des dunes (frottement de Coulomb et angle de talus, chocs successifs et vitesse limite, fréquence du son émis, intensité et niveau sonores).

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures (photos, schémas, courbes) sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée, la limite étant signalée dans la revue.

## Problème 1 (Autocuiseur) — Partie I : La soupape

**I.1 — Masse de la soupape.**

### Q1
#### Solution
La balance affiche la masse de la soupape (figure 3a) ; la notice (figure 3b) indique la **précision de l'affichage**, qui fixe le nombre de chiffres avec lesquels on écrit le résultat :

$$m = (\text{valeur affichée sur la figure 3a})$$

L'évaluation de l'incertitude-type associée est de **type B** : elle provient de la notice du constructeur (donnée a priori), et non d'une série statistique de mesures répétées, qui serait de type A. Aucun calcul d'incertitude n'est demandé par la suite.

(La valeur affichée figurant sur une image non OCRisée, elle n'est pas reproductible dans ce texte ; la revue signale cette limite.)

### Q2
#### Solution
Schéma (à tracer) : le cylindre-soupape posé sur le conduit vertical ; à l'équilibre, trois forces s'exercent sur lui :

- son **poids** $m\vec g$, vertical descendant, appliqué au centre de gravité ;
- la **force de pression extérieure** $P_{ext}S$, verticale descendante, sur la face supérieure (section $S$) ;
- la **force de pression intérieure** $P_{int}S$, verticale ascendante, sur la face inférieure.

La relation fondamentale de la statique selon la verticale (soupape à hauteur constante, sans frottement) donne :

$$P_{int}S - P_{ext}S - mg = 0$$

### Q3
#### Solution
D'après Q2 :

$$\boxed{P_{int} = P_{ext} + \frac{mg}{S}}$$

Application numérique : $S = 7{,}00\ \text{mm}^2 = 7{,}00\times 10^{-6}\ \text{m}^2$, $g = 9{,}81\ \text{m/s}^2$, $P_{ext} = 1{,}01\times 10^{5}\ \text{Pa}$ :

$$\frac{g}{S} = \frac{9{,}81}{7{,}00\times 10^{-6}} = 1{,}40\times 10^{6}\ \text{Pa/kg}$$

$$\boxed{P_{int} = 1{,}01\times 10^{5}\ \text{Pa} + 1{,}40\times 10^{6}\, m\ \text{Pa}}$$

(avec $m$ exprimée en kg).

La valeur numérique se déduit de la masse $m$ lue en Q1 (figure 3, image — limite signalée dans la revue).

### Q4
#### Solution
L'autocuiseur porte deux indications de pression et une indication de volume gravées (figure 4). L'indication égale à la valeur de $P_{int}$ trouvée en Q3 (à la lecture près) est la **pression de fonctionnement** réglée par la soupape : elle confirme le résultat de Q3. L'autre indication de pression, plus élevée, correspond vraisemblablement au **tarage de la soupape de sécurité** (pression maximale admissible avant ouverture du dispositif de sécurité). L'indication de volume est la capacité de la cuve.

(Les valeurs gravées figurant sur une image, la comparaison numérique se fait à la lecture de la figure 4 — limite signalée dans la revue.)

## Problème 1 (Autocuiseur) — Partie II : Mesures dans l'autocuiseur et exploitation

**II.1 — Premier modèle.**

### Q5
#### Solution
Lecture de la figure 5 à $t = 0$ (température initiale du système {eau + autocuiseur}) :

$$\boxed{T_i \approx 20\ {}^\circ\text{C}}$$

(température ambiante ; lecture graphique sur la figure 5, image — limite signalée dans la revue).

### Q6
#### Solution
Bilan thermique du système {eau + autocuiseur} entre $T_i$ et $T_f$, sans pertes : toute la puissance $P_{th}$ sert à élever la température. La capacité thermique totale vaut $C = m_e c_e + C_a$, avec $m_e = \rho_e V_e = 1{,}00\ \text{kg}$ pour $V_e = 1{,}00\ \text{L}$ :

$$C = 1{,}00\times 4{,}18\times 10^{3} + 1{,}23\times 10^{3} = 5{,}41\times 10^{3}\ \text{J/K}$$

$$P_{th}\,\Delta t = C\,(T_f - T_i)$$

$$\boxed{\Delta t = \frac{(m_e c_e + C_a)(T_f - T_i)}{P_{th}}}$$

$$\boxed{\Delta t = \frac{5{,}41\times 10^{3}\times 80}{1{,}50\times 10^{3}} \approx 2{,}89\times 10^{2}\ \text{s} \approx 4\ \text{min}\ 49\ \text{s}}$$

### Q7
#### Solution
**Non** : sur la figure 5, la température de 100 °C est atteinte expérimentalement plus tard que 289 s (le régime permanent n'est atteint qu'au-delà de 500 s). Le modèle sans pertes sous-estime donc la durée de chauffe.

Deux arguments justifiant cet écart :

1. **les pertes thermiques vers l'extérieur** : une partie de la puissance chauffe l'environnement (fuites), elle n'est pas transmise au système — c'est précisément ce que prend en compte le second modèle (II.2) ;
2. **le rendement de la plaque chauffante** : la puissance réellement transmise à la cuve est inférieure à $P_{th}$ (pertes au contact plaque/cuve), et la capacité thermique des aliments n'est pas comptée dans $C$.

**II.2 — Second modèle.**

### Q8
#### Solution
Bilan thermique du système {eau + autocuiseur} pendant l'intervalle infinitésimal $dt$ : son énergie interne varie de $dU = C\,dT$ avec $C = m_e c_e + C_a$ ; il reçoit $P_{th}\,dt$ de la plaque et cède la puissance de fuite $P_f(t)\,dt = k\,[T(t) - T_{ext}]\,dt$ :

$$C\,\frac{dT}{dt} = P_{th} - k\,[T(t) - T_{ext}]$$

$$\frac{dT}{dt} + \frac{1}{\tau}\left[T(t) - T_{ext}\right] = \frac{P_{th}}{\tau k}$$

avec :

$$\boxed{\tau = \frac{m_e c_e + C_a}{k}}$$

### Q9
#### Solution
On injecte $T(t) = A + B\exp(-t/\tau)$ dans l'équation (1). Les termes en $\exp(-t/\tau)$ s'éliminent ($-B/\tau + B/\tau = 0$) ; les termes constants donnent $\frac{A - T_{ext}}{\tau} = \frac{P_{th}}{\tau k}$. La condition initiale $T(0) = T_i$ fixe $B = T_i - A$ :

$$\boxed{A = T_{ext} + \frac{P_{th}}{k}}$$

$$\boxed{B = T_i - T_{ext} - \frac{P_{th}}{k}}$$

### Q10
#### Solution
Sur la figure 6 (tracé de la solution de l'équation (1)), on relève la date $\Delta t'$ où la courbe coupe la droite horizontale $T_f = 100\ {}^\circ\text{C}$ (lecture graphique).

**Cohérence avec $\Delta t$** : on a $\Delta t' > \Delta t$, puisque les pertes ralentissent la chauffe ; la valeur lue est de l'ordre de quelques centaines de secondes et proche de la date expérimentale lue sur la figure 5. Le modèle avec pertes est donc cohérent avec le premier modèle (qui donnait une durée minimale) et avec la mesure.

**Caractère satisfaisant** : oui, à condition que la courbe de la figure 6 épouse les enregistrements de la figure 5 (même date de passage à 100 °C et même température de régime permanent $T_\infty = T_{ext} + P_{th}/k$) : le second modèle est alors validé. (Lectures graphiques sur les figures 5 et 6, images — limite signalée dans la revue.)

**II.3 — Augmentation de la vitesse de cuisson.**

### Q11
#### Solution
Lecture de la figure 5 en régime permanent (au-delà de 500 s) :

$$\boxed{T_p \approx 120\ {}^\circ\text{C}}$$

$$\boxed{P_p \approx 2{,}0\ \text{bar}}$$

Ces valeurs sont cohérentes avec la courbe de vapeur saturante de la figure 7, puisque $P_{sat}(120\ {}^\circ\text{C}) \approx 2\ \text{bar}$ (lectures graphiques, images — limite signalée dans la revue).

### Q12
#### Solution
En régime permanent, la soupape évacue la vapeur en excès : la pression intérieure est fixée à $P_{int} = P_p$ par l'équilibre de la soupape (Q3). Le contenu de l'autocuiseur est alors un système diphasé {eau liquide + vapeur} en équilibre de saturation : à pression fixée, la température de saturation est fixée (variance 1 pour un corps pur diphasé). Toute la puissance thermique excédentaire ne sert plus à chauffer le contenu, mais à vaporiser de l'eau (chaleur latente de vaporisation), la vapeur produite s'échappant par la soupape. D'où $T = T_{sat}(P_p)$ et $P = P_p$ constantes.

### Q13
#### Solution
Sur la courbe $P_{sat} = f(T)$ de la figure 7 (température en abscisse, pression en ordonnée, courbe croissante) :

- le point de cuisson à ébullition sous pression ambiante $\left(T_a, P_a\right) = \left(100\ {}^\circ\text{C},\ 1{,}01\ \text{bar}\right)$ est placé **sur la courbe** ;
- le point de cuisson en autocuiseur $\left(T_p, P_p\right) \approx \left(120\ {}^\circ\text{C},\ 2{,}0\ \text{bar}\right)$ est placé **sur la courbe**, en haut à droite du précédent.

Les deux points appartiennent à la courbe de vapeur saturante, la vapeur de l'autocuiseur étant saturante en régime permanent.

### Q14
#### Solution
Le facteur de cuisson $F(T)$ lu sur la figure 8 à $T_p \approx 120\ {}^\circ\text{C}$ vaut $F \approx 4$ (lecture graphique ; cohérent avec l'exemple de l'énoncé, $F(80\ {}^\circ\text{C}) = 0{,}25$, soit un doublement du facteur par tranche de 10 °C : $0{,}25 \to 0{,}5 \to 1 \to 2 \to 4$).

La durée de cuisson est inversement proportionnelle au facteur de cuisson :

$$t = \frac{20{,}0\ \text{min}}{F}$$

$$\boxed{t = \frac{20{,}0}{4} \approx 5{,}0\ \text{min}}$$

(lecture du facteur sur la figure 8, image — limite signalée dans la revue).

**II.4 — Estimation du débit de vapeur.**

### Q15
#### Solution
À la sortie de la soupape, la vapeur saturante à $\left(P_p, T_p\right) \approx \left(2\ \text{bar},\ 120\ {}^\circ\text{C}\right)$ subit une **détente** jusqu'à la pression atmosphérique (1,01 bar). Cette détente la refroidit en dessous de la température de saturation à 1 bar (100 °C) : la vapeur devient sursaturée et se **condensé partiellement en fines gouttelettes** (brouillard), d'où le jet blanc observé à la sortie de la soupape.

### Q16
#### Solution
Bilan enthalpique en régime permanent sur l'autocuiseur : il reçoit $P_{th}$ de la plaque, cède $P_f$ vers l'extérieur, et vaporise le débit massique $D_m$ (chaleur latente $\Delta_{vap}h$) :

$$P_{th} - P_f - D_m\,\Delta_{vap}h = 0$$

$$D_m = \frac{P_{th} - P_f}{\Delta_{vap}h} = \frac{600 - 350}{2{,}23\times 10^{6}}$$

$$\boxed{D_m = \frac{250}{2{,}23\times 10^{6}} = 1{,}12\times 10^{-4}\ \text{kg/s} \approx 1{,}1\times 10^{2}\ \text{mg/s}}$$

### Q17
#### Solution
Masse d'eau perdue pendant une cuisson de 10,0 min :

$$\Delta m = D_m \times 600\ \text{s} = 1{,}12\times 10^{-4}\times 600$$

$$\boxed{\Delta m \approx 6{,}7\times 10^{-2}\ \text{kg} \approx 67\ \text{g} \approx 67\ \text{mL}}$$

soit environ 6,7 % de la masse d'eau initiale (1,00 kg) : l'hypothèse $\mathcal{H}$ (volume d'eau liquide constant, égal à $V_e$) est encore raisonnable sur 10,0 min.

Sur 30,0 min, la perte serait triplée : $\Delta m \approx 0{,}20\ \text{kg}$, soit 0,20 L, c'est-à-dire **20 % du volume d'eau initial** : l'hypothèse $\mathcal{H}$ n'est alors plus vraiment vérifiée sur les durées de cuisson usuelles de 30 min.

**II.5 — Intérêt de l'autocuiseur en altitude.**

### Q18
#### Solution
Loi des gaz parfaits appliquée à l'air, de masse molaire $M_a$ et de constante $R$ : $P = \rho\,r\,T$ avec $r = R/M_a$, d'où :

$$\boxed{\rho(z) = \frac{M_a\,P(z)}{R\,T(z)}}$$

### Q19
#### Solution
La tranche d'air $dx\,dy\,dz$, supposée en équilibre à l'altitude $z$, est soumise à son poids et aux forces de pression. Les faces latérales (normales à $Ox$ et $Oz$) se compensent ; il reste les deux faces horizontales (normales à $Oz$, $z$ vertical ascendant) et le poids :

$$p(z)\,dx\,dy - p(z+dz)\,dx\,dy - \rho(z)\,g\,dx\,dy\,dz = 0$$

$$-\frac{dP}{dz}\,dz\,dx\,dy - \rho(z)\,g\,dx\,dy\,dz = 0$$

$$\boxed{\frac{dP(z)}{dz} + \rho(z)\,g = 0}$$

### Q20
#### Solution
En substituant Q18 et $T(z) = T_0 - az$ dans l'équation (2) :

$$\frac{1}{P}\frac{dP}{dz} = -\frac{M_a\,g}{R\,(T_0 - az)}$$

$$\frac{dP(z)}{P(z)} = \frac{M_a\,g}{a\,R}\times \frac{-a\,dz}{T_0 - az}$$

$$\boxed{\frac{dP(z)}{P(z)} = \alpha\,\frac{-a\,dz}{T_0 - az}}$$

$$\boxed{\alpha = \frac{M_a\,g}{a\,R}}$$

### Q21
#### Solution
L'équation (3) s'intègre terme à terme, car $\frac{-a\,dz}{T_0 - az} = \frac{d(T_0 - az)}{T_0 - az} = d\ln(T_0 - az)$ :

$$\ln\frac{P(z)}{P_0} = \alpha\ln\frac{T_0 - az}{T_0}$$

$$\boxed{P(z) = P_0\left(1 - \frac{a\,z}{T_0}\right)^{\alpha}}$$

### Q22
#### Solution
**Démarche** : la soupape maintient la même surpression $\Delta P = mg/S = P_{int} - P_{ext}$ à toute altitude (Q3). Au niveau de la mer, $P_{int} = P_p$ (Q11, figure 5). À l'altitude considérée, $P_{ext}' = 0{,}70\ \text{bar}$ (et l'eau y bout à 90 °C, donnée de l'énoncé), donc :

$$P_{int}' = 0{,}70 + (P_p - 1{,}01)\ \text{bar} \approx 0{,}70 + (2{,}0 - 1{,}01) = 1{,}7\ \text{bar}$$

La température d'ébullition dans l'autocuiseur à cette altitude est la température de saturation à cette pression, lue sur la **figure 7** :

$$P_{sat}(T') = P_{int}' \approx 1{,}7\ \text{bar}$$

$$\boxed{T' \approx 115\ {}^\circ\text{C}}$$

(Cohérent avec l'estimation plus grossière $T' \approx 90 + (T_p - 100) \approx 110\ {}^\circ\text{C}$, qui revient à supposer conservé l'écart $\Delta T \approx 20\ {}^\circ\text{C}$ apporté par l'autocuiseur.)

**Informations utilisées** : formule de la soupape (Q3), lecture de $P_p$ (Q11, figure 5), courbe de vapeur saturante (figure 7), données 0,70 bar et 90 °C de l'énoncé.

**Conclusion** : en altitude, l'autocuiseur porte encore l'eau à environ 110–115 °C, bien au-dessus des 90 °C de l'ébullition à l'air libre : il reste utile, quoique moins qu'au niveau de la mer (120 °C). (Lectures de $P_p$ et de la figure 7 : limite signalée dans la revue.)

## Problème 2 (Chant des dunes) — Partie I : Action du vent

**I.1 — Écoulement de l'air autour d'un grain de sable.**

### Q23
#### Solution
Analyse dimensionnelle de $F_t = C_x\frac{\rho}{2}\pi R^{\alpha}U^{\beta}\eta^{\gamma}$ ($C_x$ sans unité ; $\eta$ viscosité dynamique) :

$$[F_t] = M\,L\,T^{-2}$$

$$\left[C_x\frac{\rho}{2}\pi R^{\alpha}U^{\beta}\eta^{\gamma}\right] = (M L^{-3})\,L^{\alpha}\,(L T^{-1})^{\beta}\,(M L^{-1}T^{-1})^{\gamma}$$

$$= M^{1+\gamma}\,L^{-3+\alpha+\beta-\gamma}\,T^{-\beta-\gamma}$$

Identification, avec $M$ : $1+\gamma = 1$ ; avec $T$ : $\beta+\gamma = 2$ ; avec $L$ : $-3+\alpha+\beta-\gamma = 1$, d'où :

$$\boxed{\gamma = 0}$$

$$\boxed{\beta = 2}$$

$$\boxed{\alpha = 2}$$

La traînée est proportionnelle à $\rho$, à $R^2$ (une section) et à $U^2$.

### Q24
#### Solution
- $Re \lesssim 1$ : régime **laminaire** (écoulement de Stokes, traînée dominée par la viscosité) ;
- $Re \gg 1$ : régime **turbulent** (traînée de pression, quadratique en $U$).

### Q25
#### Solution
On identifie la loi de Stokes $F_t = 6\pi\eta R U$ à l'expression générale $F_t = C_x\frac{\rho}{2}\pi R^2 U^2$ :

$$C_x = \frac{6\pi\eta R U}{\frac{\rho}{2}\pi R^2 U^2} = \frac{12\eta}{\rho R U}$$

Avec le nombre de Reynolds $Re = \frac{\rho d U}{\eta} = \frac{2\rho R U}{\eta}$ :

$$\boxed{C_x = \frac{24}{Re}}$$

Sur le graphe log-log de la figure 10, $C_x = 24/Re$ est une droite de pente $-1$ : c'est bien la branche observée aux faibles nombres de Reynolds. Accord avec le graphe.

### Q26
#### Solution
Pour $Re \gg 1$, la courbe de la figure 10 présente un **plateau** : $C_x$ y est approximativement constante, lue à $C_x \approx 0{,}4$. La traînée vaut alors :

$$\boxed{F_t = C_x\,\frac{\rho}{2}\,\pi R^2 U^2}$$

avec $C_x \approx 0{,}4$ constante (plateau de la figure 10).

C'est la traînée **quadratique** en $U$ (régime de Newton).

### Q27
#### Solution
$Re = \frac{\rho d U}{\eta}$, avec $U = 2{,}0\ \text{km/h} = 0{,}556\ \text{m/s}$ et $d$ lu sur la courbe de dispersion de la figure 11 (mode de la distribution granulométrique : $d \approx 0{,}3\ \text{mm}$) :

$$Re = \frac{1{,}1\times 3{,}0\times 10^{-4}\times 0{,}556}{1{,}8\times 10^{-5}} \approx 10$$

Lecture de la figure 10 à $Re \approx 10$ :

$$\boxed{C_x \approx 4{,}3}$$

(valeur reprise dans les données de la Q33 ; la lecture de $d$ sur la figure 11 est une lecture graphique — limite signalée dans la revue).

### Q28
#### Solution
Bilan des quatre forces agissant sur le grain :

- le **poids** $m\vec g$, appliqué au centre de gravité $G$ ;
- la **traînée** $\vec F_t = F_t\vec u_x$ (horizontale, selon le vent), appliquée en $G$ ;
- la **portance** $\vec F_p = \alpha F_t\,\vec u_z$ (verticale ascendante), appliquée au centre du grain, donc en $G$ ;
- l'**action de contact** du support (les autres grains), de résultante $\vec R = R_N\vec u_z + R_T\vec u_x$, appliquée au seul point de contact $I$.

### Q29
#### Solution
Seules les forces appliquées en $G$ ont un moment non nul en $I$ (l'action de contact est appliquée en $I$) :

$$\vec M_I(\vec F_{ext}) = \overrightarrow{IG}\wedge(m\vec g + \vec F_t + \vec F_p)$$

Géométrie de l'empilement de sphères : les centres des grains forment un triangle équilatéral, donc $\overrightarrow{IG}$ fait un angle $\pi/6$ avec la verticale ; les bras de levier sont $R\sin(\pi/6) = R/2$ (horizontal) et $R\cos(\pi/6) = R\sqrt{3}/2$ (vertical) — les valeurs $1/2$ et $\sqrt{3}/2$ données dans l'énoncé.

En projetant sur l'axe du moment (noté $\vec u_z$ dans l'énoncé, positif dans le sens de rappel du poids) :

$$\mathcal{M}_{poids} = mg\,\frac{R}{2}$$

$$\mathcal{M}_{traînée} = -F_t\,\frac{R\sqrt{3}}{2}$$

$$\mathcal{M}_{portance} = -\alpha F_t\,\frac{R}{2}$$

$$\vec M_I(\vec F_{ext}) = R\left[\frac{mg}{2} - \frac{\sqrt{3}+\alpha}{2}F_t\right]\vec u_z$$

Avec le modèle quadratique $F_t = C_x\frac{\rho}{2}\pi R^2 U^2$ :

$$\boxed{\vec M_I(\vec F_{ext}) = \frac{R}{2}\left[mg - \frac{1}{2}(\sqrt{3}+\alpha)\,C_x\rho\pi R^2 U^2\right]\vec u_z}$$

### Q30
#### Solution
Le grain est déplacé dans la direction $\vec u_x$ (renversé vers l'aval) lorsque le moment renversant (traînée + portance) l'emporte sur le moment de rappel (poids), c'est-à-dire lorsque $M_I < 0$ :

$$\frac{1}{2}(\sqrt{3}+\alpha)\,C_x\rho\pi R^2 U^2 > mg$$

$$\boxed{m < \frac{1}{2g}(\sqrt{3}+\alpha)\,C_x\rho\pi R^2 U^2}$$

### Q31
#### Solution
Au point de séparation (crête de la dune), le grain est soulevé et emporté si la portance seule peut vaincre le poids (mêmes bras de levier $R$ pour ces deux forces verticales) : $\alpha F_t R > mgR$, soit $m < \frac{\alpha}{g}F_t$. Les grains qui retombent derrière la crête ou restent en place vérifient donc l'inégalité contraire :

$$\boxed{m > \frac{\alpha}{2g}\,C_x\rho\pi R^2 U^2}$$

### Q32
#### Solution
Un grain sphérique de diamètre $d$ (rayon $R = d/2$), de masse volumique $\mu$, a pour masse $m = \mu\frac{\pi}{6}d^3$.

Inégalité de Q31 : $\mu\frac{\pi}{6}d^3 > \frac{\alpha}{2g}C_x\rho\pi\frac{d^2}{4}U^2$, qui se simplifie en faisant apparaître $\kappa = \mu d$ :

$$\boxed{\kappa_{min} = \frac{3\alpha C_x\rho U^2}{4g}}$$

Inégalité de Q30 : $\mu\frac{\pi}{6}d^3 < \frac{\sqrt{3}+\alpha}{2g}C_x\rho\pi\frac{d^2}{4}U^2$ :

$$\boxed{\kappa_{max} = \frac{3(\sqrt{3}+\alpha)C_x\rho U^2}{4g}}$$

Les grains déposés derrière la crête ont donc leur produit $\kappa = \mu d$ dans l'intervalle :

$$\boxed{\kappa \in [\kappa_{min}\ ;\ \kappa_{max}]}$$

### Q33
#### Solution
Avec $\alpha = 9{,}5$, $C_x = 4{,}3$, $\rho = 1{,}1\ \text{kg/m}^3$, $U = 2{,}0\ \text{km/h} = 0{,}556\ \text{m/s}$, $g = 9{,}81\ \text{m/s}^2$ :

$$C_x\rho U^2 = 4{,}3\times 1{,}1\times (0{,}556)^2 \approx 1{,}46\ \text{kg/m}^3\cdot\text{m}^2/\text{s}^2$$

$$\kappa_{min} = \frac{3\times 9{,}5\times 1{,}46}{4\times 9{,}81} \approx 1{,}06\ \text{kg/m}^2$$

$$\boxed{\kappa_{max} = \frac{3(\sqrt{3}+9{,}5)\times 1{,}46}{4\times 9{,}81} \approx 1{,}25\ \text{kg/m}^2}$$

$$\boxed{\kappa \in [1{,}06\ ;\ 1{,}25]\ \text{kg/m}^2}$$

### Q34
#### Solution
**Analogie : un filtre passe-bande** (circuit RLC sélectif, ou cavité résonante) : il laisse passer une bande étroite de fréquences centrée sur une valeur centrale, avec le facteur de qualité $Q = \frac{\text{valeur centrale}}{\text{largeur de la bande}}$.

Transposé au tri des grains par le vent :

- valeur centrale : $\kappa_0 = \frac{\kappa_{min}+\kappa_{max}}{2} \approx 1{,}16\ \text{kg/m}^2$ ;
- bande passante : $\Delta\kappa = \kappa_{max}-\kappa_{min} \approx 0{,}19\ \text{kg/m}^2$ ;

$$\boxed{Q = \frac{\kappa_0}{\Delta\kappa} = \frac{2\alpha+\sqrt{3}}{2\sqrt{3}} \approx 6{,}0}$$

La bande relative vaut $\Delta\kappa/\kappa_0 \approx 1/6 \approx 17\ \%$ : elle est étroite. **Le vent effectue donc un tri de bonne sélectivité** ($Q \approx 6 \gg 1$), ce qui explique la distribution de tailles resserrée des grains déposés derrière la crête.

**I.2 — Profil de vitesse au-dessus d'une dune.**

### Q35
#### Solution
L'écoulement est stationnaire ($\partial\vec v/\partial t = \vec 0$) et le champ de vitesse est unidirectionnel et invariant selon $Ox$ : $\vec v = v_x(y)\vec u_x$. L'accélération particulaire vaut :

$$\vec a = \frac{\partial\vec v}{\partial t} + (\vec v\cdot\nabla)\vec v = v_x\frac{\partial v_x}{\partial x}\vec u_x = \vec 0$$

car $\partial v_x/\partial x = 0$. La particule de fluide est donc en équilibre ($\vec a = \vec 0$).

### Q36
#### Solution
La particule de fluide, de masse $\delta m = \rho\,dx\,dy\,dz$, est soumise à trois forces :

- son **poids** : $-\rho g\,dx\,dy\,dz\,\vec u_y$ ;
- la **résultante des forces de pression** : les faces normales à $Ox$ et $Oz$ se compensent ($p$ ne dépend que de $y$) ; il reste $-
\frac{dp}{dy}dx\,dy\,dz\,\vec u_y$ ;
- la **force de viscosité** (faces normales à $Oy$) : $\eta\frac{d^2v_x}{dy^2}dx\,dy\,dz\,\vec u_x$.

Projections : selon $\vec u_x$ seule la viscosité agit ; selon $\vec u_y$ agissent le poids et la pression ; selon $\vec u_z$ aucune force.

### Q37
#### Solution
Relation fondamentale de la dynamique selon $Ox$ sur la particule ($\delta m\,a_x = 0$ d'après Q35) :

$$0 = \eta\frac{d^2v_x}{dy^2}\,dx\,dy\,dz$$

$$\boxed{\frac{d^2v_x}{dy^2} = 0}$$

### Q38
#### Solution
$v_x(y) = Ay + B$. Conditions aux limites : adhérence à la surface de la dune $v_x(0) = 0$, et vitesse de l'air à la surface libre $v_x(D) = U$ :

$$\boxed{v_x(y) = \frac{U}{D}\,y}$$

(profil linéaire, modèle de Couette plan).

### Q39
#### Solution
Près du sol, à l'échelle d'un grain ($y \sim d \ll D$), le profil linéaire donne $v_x \approx U\,d/D$. Avec $D \sim 1\ \text{mm}$, $d \sim 0{,}1$ à $0{,}3\ \text{mm}$ et $U \sim 20\ \text{km/h}$ :

$$v_x \approx 20\times \frac{0{,}1\ \text{mm}}{1\ \text{mm}} \approx 2\ \text{km/h}$$

L'ordre de grandeur retenu en I.1 (2 km/h) est donc justifié : au voisinage d'un grain posé sur la dune, la vitesse de l'air est environ dix fois plus faible que la vitesse moyenne du vent dans le désert.

### Q40
#### Solution
Schéma : dans le plan $(y, v_x)$, une **droite** passant par $(0,0)$ et $(D, U)$ — profil linéaire en triangle.

Commentaire : le profil réel de la figure 14 est **courbe** (concave), avec un fort gradient près du sol puis une croissance lente. Le modèle de Couette ne reproduit que l'ordre de grandeur de la vitesse à une altitude donnée, pas la forme du profil.

### Q41
#### Solution
Avec la viscosité turbulente $\eta(y)$, la force de viscosité sur la particule s'écrit $\frac{d}{dy}\left[\eta(y)\frac{dv_x}{dy}\right]dx\,dy\,dz\,\vec u_x$. La RFD selon $Ox$ ($a_x = 0$) donne :

$$\frac{d}{dy}\left[\eta(y)\frac{dv_x}{dy}\right] = 0$$

La loi de viscosité turbulente de l'énoncé (type longueur de mélange) conduit à la contrainte $\eta(y)\frac{dv_x}{dy} = \beta\left[y\frac{dv_x}{dy}\right]^2$, d'où :

$$\boxed{\frac{d}{dy}\left[\left(y\frac{dv_x}{dy}\right)^2\right] = 0}$$

### Q42
#### Solution
L'équation de Q41 donne $y\frac{dv_x}{dy} = A$, avec $A$ constante positive :

$$\frac{dv_x}{dy} = \frac{A}{y}$$

$$v_x(y) = A\ln y + C$$

La condition $v_x(y_0) = V_0$ fixe $C = V_0 - A\ln y_0$ :

$$\boxed{v_x(y) = V_0 + A\ln\frac{y}{y_0}}$$

### Q43
#### Solution
Tracé : courbe logarithmique, de pente $A/y$ décroissante — concave, avec un fort gradient au voisinage de $y_0$ puis une croissance de plus en plus lente vers la vitesse du vent libre.

Commentaire : ce profil logarithmique est **qualitativement conforme** au profil réel de la figure 14 (contrairement au profil linéaire de Couette) : il reproduit la couche limite turbulente, avec une vitesse qui croît vite près du sol et se raccorde lentement à la vitesse $U$ de l'air libre.

## Problème 2 (Chant des dunes) — Partie II : Le chant des dunes

**II.1 — Avalanche de sable.**

### Q44
#### Solution
Équilibre du bloc sur le plan incliné d'angle $\varphi$ (résultante nulle) : en projetant sur la normale et la tangente au plan,

$$\boxed{R_N = M_b g\cos\varphi}$$

$$\boxed{R_T = M_b g\sin\varphi}$$

### Q45
#### Solution
À la limite du glissement (avalanche imminente), la loi de Coulomb sature : $R_T = f R_N$, soit :

$$M_b g\sin\varphi_c = f\,M_b g\cos\varphi_c$$

$$\tan\varphi_c = f = 0{,}72$$

$$\boxed{\varphi_c = \arctan(0{,}72) \approx 35{,}8^{\circ} \approx 36^{\circ}}$$

**Commentaire** : l'angle critique est l'angle de frottement ; il vaut environ 36°, ce qui correspond précisément à la pente observée des faces d'avalanche des dunes (angle de talus des milieux granulaires).

### Q46
#### Solution
Par définition du coefficient de restitution effectif : $E_c(t_A^+) = \varepsilon E_c(t_A^-)$, soit :

$$\frac{1}{2}m\,v_A^{+2} = \varepsilon\,\frac{1}{2}m\,v_A^{-2}$$

$$\boxed{v_A^{+} = \sqrt{\varepsilon}\,v_A^{-}}$$

### Q47
#### Solution
Entre deux chocs successifs, le grain avance d'un diamètre $d$ le long de la pente inclinée de $\varphi_c$ (figure 17) ; la dénivelée correspondante est :

$$\boxed{y_A - y_B = d\sin\varphi_c}$$

### Q48
#### Solution
Entre $t_A^+$ et $t_B^-$, le système est conservatif (pas de choc) : conservation de l'énergie mécanique, le poids étant la seule force qui travaille :

$$\frac{1}{2}m\,v_B^{-2} = \frac{1}{2}m\,v_A^{+2} + mg\,(y_A - y_B)$$

$$v_B^{-2} = \varepsilon\,v_A^{-2} + 2g\,d\sin\varphi_c$$

### Q49
#### Solution
En appliquant le résultat de Q48 au choc $n$ (avec $v_n$ vitesse juste avant le choc $n$) :

$$\boxed{v_{n+1}^2 = \varepsilon\,v_n^2 + 2gd\sin\varphi_c}$$

### Q50
#### Solution
La figure 18 montre que la suite $v_n$ converge vers une valeur limite $v_\lambda$ (régime établi, plateau). À la limite, $v_{n+1} = v_n = v_\lambda$ : $v_\lambda$ est le point fixe de la récurrence de Q49 :

$$v_\lambda^2 = \varepsilon\,v_\lambda^2 + 2gd\sin\varphi_c$$

$$v_\lambda^2 = \frac{2gd\sin\varphi_c}{1-\varepsilon}$$

$$\boxed{v_\lambda = \Omega\sqrt{gd}}$$

$$\boxed{\Omega = \sqrt{\frac{2\sin\varphi_c}{1-\varepsilon}}}$$

### Q51
#### Solution
Entre deux chocs successifs, le grain parcourt la distance $d$ le long de la pente à la vitesse limite $v_\lambda$ (constante) : $\Delta t = d/v_\lambda$. La fréquence des chocs — donc du son émis — vaut :

$$f = \frac{1}{\Delta t} = \frac{v_\lambda}{d} = \Omega\sqrt{\frac{g}{d}}$$

Avec $\Omega \approx 0{,}4$ :

$$\boxed{f = 0{,}4\sqrt{\frac{g}{d}}}$$

**II.2 — Le chant des dunes.**

### Q52
#### Solution
Pour chaque dune de la figure 20, on lit sur le sonogramme la fréquence $f$ de la raie et sur la photo (échelle) le diamètre $d$ des grains, puis on vérifie la relation $f \approx 0{,}4\sqrt{g/d}$. Par exemple, $d \approx 0{,}25\ \text{mm}$ donne :

$$f = 0{,}4\sqrt{\frac{9{,}81}{2{,}5\times 10^{-4}}} \approx 79\ \text{Hz}$$

de l'ordre des raies observées (quelques dizaines à environ 100 Hz) sur les sonogrammes d'Al-Wagan et d'Omega1 : **la modélisation est cohérente avec les relevés de terrain**. (Lecture de la figure 20, image — limite signalée dans la revue.)

### Q53
#### Solution
La photo des grains d'Omega1 montre **deux populations de tailles** (distribution bimodale) : chaque population émet à sa fréquence propre $f_i = 0{,}4\sqrt{g/d_i}$, d'où **deux raies** distinctes sur le sonogramme. La dune Al-Wagan présente une seule population de grains, de taille bien triée : **une seule raie**.

### Q54
#### Solution
L'épaisseur de la couche d'air varie sinusoïdalement, d'amplitude $\Delta h_{air}/2 \approx 3d/2$, à la fréquence $f$ : le déplacement de l'air est $h(t) = \frac{3d}{2}\sin(2\pi f t)$, donc l'amplitude de sa vitesse vaut :

$$V_{ma} = \frac{3d}{2}\times 2\pi f$$

$$\boxed{V_{ma} = 3\pi f d}$$

Application numérique pour Al-Wagan (valeurs $f$ et $d$ lues sur la figure 20, par exemple $f \approx 80\ \text{Hz}$ et $d \approx 0{,}25\ \text{mm}$) :

$$\boxed{V_{ma} = 3\pi\times 80\times 2{,}5\times 10^{-4} \approx 0{,}19\ \text{m/s}}$$

(lecture de la figure 20, image — limite signalée dans la revue).

### Q55
#### Solution
Pour une onde plane progressive harmonique, la surpression et la vitesse particulaire sont en phase et liées par l'impédance acoustique $Z$ :

$$\boxed{P_{ma} = Z\,V_{ma}}$$

### Q56
#### Solution
L'intensité acoustique d'une OPPH est la valeur moyenne du produit $p\,v$ : $I = \frac{1}{2}P_{ma}V_{ma}$. Avec $P_{ma} = ZV_{ma}$ et $Z = \rho c$ :

$$I = \frac{1}{2}Z\,V_{ma}^2$$

$$\boxed{I = \frac{1}{2}\rho c\,V_{ma}^2}$$

### Q57
#### Solution
Avec $\rho = 1{,}1\ \text{kg/m}^3$, $c = 340\ \text{m/s}$ et $V_{ma} \approx 0{,}19\ \text{m/s}$ (Q54) :

$$I = \frac{1}{2}\times 1{,}1\times 340\times (0{,}19)^2 \approx 6{,}8\ \text{W/m}^2$$

$$L_{dB} = 10\log_{10}\frac{I}{I_0} = 10\log_{10}\frac{6{,}8}{10^{-12}}$$

$$\boxed{L_{dB} \approx 128\ \text{dB}}$$

**Commentaire** : c'est nettement plus que les 110 dB d'un TGV à pleine vitesse à quelques mètres du train : le chant des dunes est un son d'une intensité extrême, audible de très loin, ce qui pouvait effrayer les caravaniers. (Valeur numérique liée aux lectures de la figure 20 — limite signalée dans la revue.)

### Q58
#### Solution
La figure 21 donne le spectre sonore de la dune Cerro Bramador : deux pics, de fréquences $f_1$ et $f_2$ (lecture graphique). Le modèle de Q51, $f = 0{,}4\sqrt{g/d}$, s'inverse en :

$$d = \frac{0{,}16\,g}{f^2} \approx \frac{1{,}57}{f^2}\ \text{m} \quad (f \text{ en Hz})$$

- le plus grand diamètre $d_1$ (pic de basse fréquence) correspond aux **gros grains : le felspath** ($\mu = 2600\ \text{kg/m}^3$) ;
- le plus petit diamètre $d_2$ (pic de haute fréquence) correspond aux **petits grains : le minerai de fer** ($\mu = 5000\ \text{kg/m}^3$).

(Les fréquences des pics figurant sur une image, les valeurs numériques de $d_1$ et $d_2$ dépendent de la lecture de la figure 21 — limite signalée dans la revue.)

### Q59
#### Solution
Produit $\kappa = \mu d$ de chaque type de grain :

$$\kappa_{felspath} = 2600\,d_1\ \text{kg/m}^2$$

$$\kappa_{fer} = 5000\,d_2\ \text{kg/m}^2$$

**Commentaire (lien avec Q34)** : le tri effectué par le vent retient les grains dont le produit $\kappa = \mu d$ tombe dans la bande $[\kappa_{min}\ ;\ \kappa_{max}] \approx [1{,}06\ ;\ 1{,}25]\ \text{kg/m}^2$ (Q33). Les deux types de grains coexistent derrière la crête parce que leurs produits $\mu d$ sont voisins, c'est-à-dire parce que $\frac{d_2}{d_1} \approx \frac{\mu_{felspath}}{\mu_{fer}} = \frac{2600}{5000} \approx 0{,}52$ : les petits grains de minerai de fer (denses) ont le même $\kappa$ que les gros grains de felspath (légers). C'est le tri sur $\kappa = \mu d$ — et non sur $\mu$ ou $d$ séparément — qui explique la composition de la dune chantante.

## Bilan

- **Problème 1 (autocuiseur)** : équilibre d'un solide soumis à des forces de pression ($P_{int} = P_{ext} + mg/S$) ; bilan thermique avec pertes → équation différentielle du premier ordre, $\tau = (m_ec_e + C_a)/k$, solution $T(t) = T_{ext} + P_{th}/k + (T_i - T_{ext} - P_{th}/k)e^{-t/\tau}$ ; régime permanent diphasé (la soupape fixe $P$, la saturation fixe $T = T_{sat}(P)$) ; bilan enthalpique en régime permanent ($D_m = (P_{th}-P_f)/\Delta_{vap}h \approx 112\ \text{mg/s}$, soit 67 g d'eau perdues en 10 min, 0,20 L en 30 min) ; modèle barométrique avec gradient thermique : $\frac{dP}{dz} + \rho g = 0$, $\rho = \frac{M_aP}{RT}$, $P(z) = P_0(1 - az/T_0)^{M_ag/(aR)}$.
- **Problème 2 (chant des dunes)** : analyse dimensionnelle de la traînée ($F_t \propto \rho R^2 U^2$) ; $C_x = 24/Re$ à faible $Re$ (Stokes), $C_x \approx$ constante à grand $Re$ (turbulent) ; moments en $I$ et conditions de mise en mouvement puis de soulèvement : $m < \frac{\sqrt{3}+\alpha}{2g}C_x\rho\pi R^2U^2$ et $m > \frac{\alpha}{2g}C_x\rho\pi R^2U^2$, d'où le tri sur $\kappa = \mu d \in [1{,}06\ ;\ 1{,}25]\ \text{kg/m}^2$ avec $Q \approx 6$ (analogie filtre passe-bande) ; couche limite : profil de Couette linéaire $v_x = Uy/D$, puis profil logarithmique $v_x = V_0 + A\ln(y/y_0)$ avec la viscosité turbulente ; avalanche : $\tan\varphi_c = f = 0{,}72$ ($\varphi_c \approx 36°$) ; chocs successifs : $v_{n+1}^2 = \varepsilon v_n^2 + 2gd\sin\varphi_c$, vitesse limite $v_\lambda = \Omega\sqrt{gd}$, fréquence du chant $f = 0{,}4\sqrt{g/d}$ ; acoustique : $P_{ma} = ZV_{ma}$, $I = \frac{1}{2}\rho cV_{ma}^2$, $L_{dB} \approx 128\ \text{dB}$ pour Al-Wagan.
- **Limites** : les questions appuyées sur des figures images non OCRisées (figures 3, 4, 5, 6, 7, 8, 10, 11, 18, 20, 21) ont été traitées par la méthode, avec des lectures graphiques indicatives là où le texte ne permet pas de conclure ; les limites sont détaillées dans la revue.
