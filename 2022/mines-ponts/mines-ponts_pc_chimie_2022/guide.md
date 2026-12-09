# Mines-Ponts PC — Chimie 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Chimie du concours Mines-Ponts, filière PC, session 2022 : **4 heures, calculatrice et tout dispositif électronique interdits**, énoncé de 19 pages avec annexes (pages 17–19). Le sujet, « Le Graphène », propose d'explorer quelques propriétés et applications du graphène à travers **cinq parties indépendantes et 48 questions** :

- **Partie 1 — Structures cristallographiques du carbone (Q1–Q6)** : cristallographie (maille, densité, compacité du graphite ; maille 2D et densité surfacique du graphène) et conductivité (orbitales $\pi$) ;
- **Partie 2 — Production du graphène par CVD (Q7–Q14)** : thermodynamique de la décomposition du méthane (enthalpies de liaison), spectres Raman (bandes D, G, 2D), nucléation et croissance (diagrammes d'Arrhenius), mécanismes sur Cu et Ni (diagrammes de phase), puis cinétique d'adsorption avec état quasi stationnaire (Q12–Q14) ;
- **Partie 3 — Applications du graphène (Q15–Q27)** : batterie Li-ion (insertion dans le graphite, couples LiC₆/C et CoO₂/LiCoO₂, capacité, SOC, rendement de charge) et nanocomposites polymères (PP-NFG) ;
- **Partie 4 — Exfoliation du graphite par Diels-Alder (Q28–Q40)** : chimie organique mécanistique (OM frontaliers, endo/exo, céto-énol, mécanismes de condensation, réductions) ;
- **Partie 5 — Post-fonctionnalisation des adduits de graphène (Q41–Q48)** : oxydation, couplage peptidique (DCC/SuOH), RMN ¹H, complexe de ruthénium (n.o., géométrie, échange d'ions).

**Difficulté et gestion du temps** : 4 h pour 48 questions (~5 min/question en moyenne). Les parties 1, 3 et 5 sont très abordables (calculs directs, cours classiques) ; la partie 2 (cinétique Q12–Q14) et la partie 4 (mécanismes) demandent plus de temps. **Questions à ne pas manquer** : Q2, Q6, Q7, Q16–Q21 (batterie), Q41, Q44–Q48. Les mécanismes (Q33–Q35, Q37, Q43) se préparent au brouillon avec des flèches propres.

**Limite de la source** : extraction texte sans OCR ; figures et schémas (figures 1–11, schémas 1–8, annexes graphiques) largement illisibles. Pour ces questions, la méthode est donnée et la réponse déductible du texte, la limite étant signalée (voir la revue).

## Partie 1 — Structures cristallographiques du carbone

Cette partie est de la cristallographie classique appliquée au carbone. **Rappels de cours** : dans une maille, un atome aux sommet compte pour $\frac{1}{8}$ (maille cubique) ou $\frac{1}{6}$ (prisme hexagonal), un atome sur une face pour $\frac{1}{2}$, un atome intérieur pour 1 ; la compacité vaut $\mathcal{C}=\frac{V_{\text{atomes}}}{V_{\text{maille}}}$ avec des atomes supposés sphères dures tangentes ($r=l_{\mathrm{C-C}}/2$ dans le plan) ; la densité vaut $d=\frac{m_{\text{maille}}}{V_{\text{maille}}}$. Dans le graphène, chaque C est $sp^2$ : 3 liaisons $\sigma$ + 1 électron en $p_z$ → système $\pi$ délocalisé.

### Q1
> [!INDICATION]
> Compter les atomes de la maille hexagonale du graphite : sommets du prisme hexagonal (12 sommets, chacun partagé par 6 mailles) et atomes intérieurs (un par plan, au-dessus du centre d'un hexagone du plan voisin).

> [!INDICATION]
> La coordinence est le nombre de voisins liés par une liaison chimique : ici les liaisons covalentes sont dans le plan (hybridation $sp^2$) ; l'interaction inter-feuillets est de van der Waals.

#### Solution
La maille hexagonale du graphite (en gras sur la figure 1, empilement AB) contient **4 atomes de carbone** : $12\times\frac{1}{6}=2$ atomes aux sommets + 2 atomes intérieurs (un par plan). La **coordinence vaut 3** : chaque atome, hybridé $sp^2$, a trois voisins à $l_{\mathrm{C-C}}=0{,}14$ nm dans le plan ; les atomes des plans voisins (distance $d=0{,}34$ nm) ne sont pas liés chimiquement.

> [!METHODE]
> Pour compter les atomes d'une maille : sommet → fraction du nombre de mailles partageant ce sommet ; atome intérieur → 1. Ne pas confondre coordinence chimique (liaisons) et nombre de proches voisins au sens large.

### Q2
> [!INDICATION]
> Exprimer le paramètre $a$ du réseau hexagonal en fonction de $l_{\mathrm{C-C}}$ (géométrie du losange formé par deux atomes voisins et leurs voisins communs), puis le volume de la maille $V=\frac{\sqrt{3}}{2}a^{2}c$ avec $c=2d$.

> [!INDICATION]
> Densité $d=\frac{4M_{\mathrm{C}}/\mathcal{N}_{\mathrm{A}}}{V}$. Compacité : 4 sphères dures de rayon $r=l_{\mathrm{C-C}}/2$ (tangentes dans le plan) sur le volume de maille.

#### Solution
Dans le plan, $a=\sqrt{3}\,l_{\mathrm{C-C}}$. La maille a pour volume $V=\frac{\sqrt{3}}{2}a^{2}c=\frac{3\sqrt{3}}{2}l_{\mathrm{C-C}}^{2}c$ (hauteur $c=2d=0{,}68$ nm, deux plans par maille en empilement AB). La masse de maille est $m=\frac{4M_{\mathrm{C}}}{\mathcal{N}_{\mathrm{A}}}$, donc :

$$d=\frac{m}{V}$$

$$d=\frac{8M_{\mathrm{C}}}{3\sqrt{3}\,\mathcal{N}_{\mathrm{A}}\,l_{\mathrm{C-C}}^{2}\,c}$$

$$d=\frac{8\times12\times10^{-3}}{3\times1{,}7\times6\times10^{23}\times(0{,}14\times10^{-9})^{2}\times0{,}68\times10^{-9}}$$

$$\boxed{d\approx2{,}35\times10^{3}\ \mathrm{kg\cdot m^{-3}}}$$

Valeur usuelle : $2{,}26\ \mathrm{g\cdot cm^{-3}}$.

Compacité :

$$\mathcal{C}=\frac{4\times\frac{4}{3}\pi(l_{\mathrm{C-C}}/2)^{3}}{V}$$

$$\boxed{\mathcal{C}=\frac{4\pi\,l_{\mathrm{C-C}}}{9\sqrt{3}\,c}}$$

$$\mathcal{C}\approx\frac{4\times3\times0{,}14}{9\times1{,}7\times0{,}68}$$

$$\boxed{\mathcal{C}\approx0{,}16}$$

> [!PIEGE]
> Ne pas oublier que la maille du graphite contient deux plans (c = 2d), et que les atomes sont modélisés tangents dans le plan : r = l/2, pas l.

### Q3
> [!INDICATION]
> Hybridation du carbone dans le graphite ? Où va le 4e électron de valence ? Penser bandes d'énergie : que dire d'une bande partiellement remplie ?

#### Solution
Chaque C est $sp^2$ : trois liaisons $\sigma$ dans le plan, le quatrième électron dans une orbitale $p_z$ perpendiculaire au plan. Les $p_z$ forment un système $\pi$ délocalisé sur tout le feuillet ; les bandes $\pi$ et $\pi^{*}$ se touchent aux points K de la zone de Brillouin (cônes de Dirac) : la bande de conduction est partiellement remplie, donc **le graphite conduit le courant dans le plan** (et très mal perpendiculairement : conducteur anisotrope).

> [!METHODE]
> Conducteur = bande partiellement remplie (ou recouvrement de bandes). Isolant/semi-conducteur = bande pleine séparée par un gap. Le graphite a un recouvrement partiel : c'est un semi-métal.

### Q4
> [!INDICATION]
> Le graphène est un cristal de dimension 2 ; quel est le réseau de Bravais 2D dont la maille est un losange d'angle 120° ?

#### Solution
Le graphène appartient à la **famille hexagonale** : c'est un cristal bidimensionnel à réseau de Bravais hexagonal (maille losange d'angle 120°, deux atomes par maille).

### Q5
> [!INDICATION]
> Dans le losange, compter les atomes (sommets + atome intérieur). Coordinence du réseau en nid d'abeilles. Position du second atome de la base : à quelle distance du premier, et en quelles coordonnées réduites ?

#### Solution
La maille contient **2 atomes** ($4\times\frac{1}{4}=1$ aux sommets + 1 intérieur). **Coordinence 3**. Les deux atomes de la base sont en $(0,0)$ et $(\frac{1}{3},\frac{2}{3})$ en coordonnées réduites — soit à la distance $l_{\mathrm{C-C}}$ l'un de l'autre (par exemple $(0,0)$ et $(l_{\mathrm{C-C}},0)$ en cartésien) :

**2 atomes par maille, coordinence 3.** Les deux atomes de la base sont en coordonnées réduites :

$$\boxed{(0,0)}$$

$$\boxed{\left(\frac{1}{3},\frac{2}{3}\right)}$$

### Q6
> [!INDICATION]
> Densité surfacique = nombre d'atomes par maille / aire de la maille 2D. Aire du losange de côté $a=\sqrt{3}l$ et d'angle 120°.

#### Solution
$$S=\frac{\sqrt{3}}{2}a^{2}$$

$$S=\frac{3\sqrt{3}}{2}l_{\mathrm{C-C}}^{2}$$

d'où :

$$\sigma=\frac{2}{S}$$

$$\boxed{\sigma=\frac{4}{3\sqrt{3}\,l_{\mathrm{C-C}}^{2}}}$$

$$\sigma=\frac{4}{3\times1{,}7\times(0{,}14\times10^{-9})^{2}}$$

$$\boxed{\sigma\approx4{,}0\times10^{19}\ \mathrm{atomes\cdot m^{-2}}}$$

#### Compléments de cours — Partie 1 (cristallographie du carbone)

**Maille hexagonale du graphite.** Paramètres $a=\sqrt{3}l_{\mathrm{C-C}}\approx0{,}24$ nm et $c=2d\approx0{,}68$ nm ; 4 atomes par maille (12 sommets × 1/6 + 2 intérieurs) ; volume $V=\frac{3\sqrt{3}}{2}l^{2}c$. Densité $d=\frac{8M_{\mathrm{C}}}{3\sqrt{3}\mathcal{N}_{\mathrm{A}}l^{2}c}\approx2{,}3\ \mathrm{g\cdot cm^{-3}}$ ; compacité (sphères dures de rayon $l/2$) $\mathcal{C}=\frac{4\pi l}{9\sqrt{3}c}\approx0{,}16$ — valeur faible, caractéristique des liaisons fortement directionnelles ($sp^2$) et de l'empilement lâche des feuillets.

**Graphène 2D.** Réseau de Bravais hexagonal, maille losange (2 atomes), densité surfacique $\sigma=\frac{4}{3\sqrt{3}l^{2}}\approx3{,}8\times10^{19}$ m⁻². Hybridation $sp^2$ : chaque atome a 3 voisins ; le quatrième électron ($p_z$) forme le système $\pi$ délocalisé, responsable de la conduction (bandes $\pi$ et $\pi^{*}$ se touchant aux points K → semi-métal, mobilité électronique élevée).

## Partie 2 — Production du graphène par CVD

Cette partie enchaîne thermodynamique (Q7), lecture de spectres et de diagrammes (Q8–Q11) et cinétique de surface (Q12–Q14). **Rappels de cours** : enthalpie de réaction par les enthalpies de liaison, $\Delta_{\mathrm{r}}H^{\circ}=\sum D_{\text{rompues}}-\sum D_{\text{formées}}$ (avec sublimation pour le carbone solide) ; critère d'évolution $\Delta_{\mathrm{r}}G^{\circ}=\Delta_{\mathrm{r}}H^{\circ}-T\Delta_{\mathrm{r}}S^{\circ}$ ; signe de $\Delta_{\mathrm{r}}S^{\circ}$ au nombre de molécules de gaz. Spectroscopie Raman du graphène : bande D (~1350 cm⁻¹, défauts), bande G (~1600 cm⁻¹), bande 2D (~2700 cm⁻¹) ; $I_{\mathrm{G}}/I_{\mathrm{2D}}<1$ → monocouche, $I_{\mathrm{D}}/I_{\mathrm{G}}$ → densité de défauts. Cinétique : équilibre rapide (loi d'action de masse, $K=\frac{\tau_{X^{*}}}{P_X\tau^{*}}$), état quasi stationnaire ($\frac{d\tau_X}{dt}\approx0$), bilan des sites $\tau^{*}+\sum\tau_{X^{*}}+\tau_{\mathrm{g}}=1$.

### Q7
> [!INDICATION]
> Écrire le bilan $\mathrm{CH_4(g)\to C(graph\grave{e}ne)+2H_2(g)}$ et calculer $\Delta_{\mathrm{r}}H^{\circ}$ avec les 4 liaisons C–H rompues, les 2 liaisons H–H formées et la sublimation du carbone.

> [!INDICATION]
> Signe de $\Delta_{\mathrm{r}}S^{\circ}$ (nombre de molécules de gaz) : pour quelle gamme de température $\Delta_{\mathrm{r}}G^{\circ}<0$ ? Comparer à la figure 3 (spectres de 600 à 1000 °C).

#### Solution
$$\Delta_{\mathrm{r}}H^{\circ}=4D_{\mathrm{C-H}}-2D_{\mathrm{H-H}}-\Delta_{\mathrm{sub}}H^{\circ}(\mathrm{C})$$

$$\Delta_{\mathrm{r}}H^{\circ}=4\times410-2\times430-720=+60\ \mathrm{kJ\cdot mol^{-1}}$$

Réaction **endothermique** ($\Delta_{\mathrm{r}}H^{\circ}>0$). Le nombre de molécules de gaz passe de 1 à 2, donc $\Delta_{\mathrm{r}}S^{\circ}>0$ et $\Delta_{\mathrm{r}}G^{\circ}=\Delta_{\mathrm{r}}H^{\circ}-T\Delta_{\mathrm{r}}S^{\circ}$ devient négatif à haute température : **il faut travailler à haute température**. Expérimentalement (figure 3), les bandes G et 2D du graphène apparaissent dès 600 °C :

$$\boxed{\text{à partir d'environ }600\ \mathrm{^\circ C}}$$

> [!METHODE]
> Raisonner sur $\Delta_{\mathrm{r}}G^{\circ}(T)$ : réaction endothermique + création de gaz → favorisée par les hautes températures (principe de modération appliqué à T).

### Q8
> [!INDICATION]
> Sur la figure 3 (droite), suivre $I_{\mathrm{D}}/I_{\mathrm{G}}$ (défauts) et $I_{\mathrm{G}}/I_{\mathrm{2D}}$ (nombre de couches) en fonction de T : quelle température donne le moins de défauts et la monocouche ?

> [!INDICATION]
> Explication physique : mobilité des adsorbés et énergie d'activation de croissance (diagrammes d'Arrhenius de la figure 5, ~5 eV) ; la solubilité du C dans Cu reste nulle → croissance limitée à une monocouche.

#### Solution
C'est à **1000 °C** que la qualité est la meilleure : $I_{\mathrm{D}}/I_{\mathrm{G}}$ minimal (peu de défauts) et $I_{\mathrm{G}}/I_{\mathrm{2D}}<1$ (monocouche). Explication : à haute température, la diffusion de surface des espèces carbonées est rapide (croissance avec une énergie d'activation ≈ 5 eV, supérieure à celle de la nucléation) : les défauts sont cicatrisés et les grains grands ; comme le cuivre ne dissout pas le carbone, la croissance s'arrête à une monocouche.

### Q9
> [!INDICATION]
> Sur la figure 4, comparer les spectres à 41, 163 et 819 ppm de méthane : intensité de la bande D (défauts) et de la bande 2D. Quelle concentration donne le graphène le plus propre ?

> [!INDICATION]
> Explication : à faible $P_{\mathrm{CH_4}}$, nucléation rare et croissance dominante (grands grains) ; à forte $P_{\mathrm{CH_4}}$, nombreux germes (polycristal, défauts, multicouches).

#### Solution
La synthèse est favorisée à **faible concentration en méthane (41 ppm)** : bande 2D intense, bande D faible. À forte concentration (819 ppm), la nucléation est abondante : grains petits, joints de grains et défauts (bande D), voire multicouches. La qualité diminue quand $P_{\mathrm{CH_4}}$ augmente.

> [!PIEGE]
> Ne pas confondre «Favorisée» (rendement/cinétique) et «qualité» : ici les deux vont dans le même sens, faible $P_{\mathrm{CH_4}}$ = monocouche propre.

### Q10
> [!INDICATION]
> Lire la figure 5 : sens de variation de la densité de nucléation et de la taille des grains avec T (abscisse $1/T$) et avec $P_{\mathrm{H_2}}/P_{\mathrm{CH_4}}$ (50 vs 1800).

> [!INDICATION]
> Rôle de H₂ : gravure des petits germes, passivation de la surface → croissance plutôt que nucléation.

#### Solution
La densité de nucléation **diminue** quand $T$ augmente et quand $P_{\mathrm{H_2}}/P_{\mathrm{CH_4}}$ augmente ; la taille des grains **augmente** dans les deux cas. Conditions optimales (peu de germes, grains géants ≈ $10^{2}$ µm, densité ≈ $10^{2}$ mm⁻²) :

$$\boxed{T=1050\ \mathrm{^\circ C}}$$

$$\boxed{P_{\mathrm{H_2}}/P_{\mathrm{CH_4}}=1800}$$

(valeurs lues sur les diagrammes d'Arrhenius, images ; voir revue.)

### Q11
> [!INDICATION]
> Lire les diagrammes de phase de l'annexe 5 : le cuivre forme-t-il une solution solide avec C sous 1000 °C ? Et le nickel (solution solide étendue, eutectique à 1326 °C) ?

> [!INDICATION]
> Associer chaque métal au mécanisme de la figure 6 : surface (adsorption/migration) ou dissolution-diffusion-précipitation.

#### Solution
**Cuivre** : pas de solution solide avec C sous 1000 °C (solubilité $<0{,}04\ \%$ at. ; domaine $(\mathrm{Cu})+(C)$) → le carbone reste en surface → mécanisme **(a)** de la figure 6 (adsorption, déshydrogénation, migration de surface, croissance). **Nickel** : le carbone se dissout dans Ni (solution solide $(\mathrm{Ni})$ étendue) → mécanisme **(b)** : dissolution dans le bulk, diffusion, précipitation en surface au refroidissement.

> [!METHODE]
> Un catalyseur qui ne dissout pas le carbone donne une croissance limitée à la surface (monocouche, auto-limitée) ; un métal qui le dissout donne une croissance par précipitation (épaisseurs mal contrôlées).

### Q12
> [!INDICATION]
> Écrire les équilibres rapides (1) et (2) (loi d'action de masse sur les taux de recouvrement), puis l'état quasi stationnaire de O* et de CHy*. Hypothèse $k_6\ll k_7$ : que devient $\tau_{\mathrm{O^{*}}}$ ?

> [!INDICATION]
> Le taux de croissance est $v_5=k_5\tau_{\mathrm{CHy^{*}}}$ ; renormaliser $\tau_{\mathrm{CH_4^{*}}}$ par $(1-\tau_{\mathrm{g}})$ (surface active réduite par le graphène) et poser $\tau^{*}=1$ : justifier cette hypothèse par le bilan des sites (recouvrements adsorbés faibles).

#### Solution
Équilibres rapides : $\tau_{\mathrm{CH_4^{*}}}=K_1P_{\mathrm{CH_4}}\tau^{*}$, $\tau_{\mathrm{O_2^{*}}}=K_2P_{\mathrm{O_2}}\tau^{*}$. QSSA sur O* : $2k_3\tau_{\mathrm{O_2^{*}}}\tau^{*}=(k_6\tau_{\mathrm{CHy^{*}}}+k_7P_{\mathrm{H_2}})\tau_{\mathrm{O^{*}}}$, d'où avec $k_6\ll k_7$ :

$$\tau_{\mathrm{O^{*}}}\approx\frac{2k_3K_2P_{\mathrm{O_2}}\tau^{*2}}{k_7P_{\mathrm{H_2}}}$$

QSSA sur CHy* : $k_4\tau_{\mathrm{CH_4^{*}}}\tau^{*n}=(k_5+k_6\tau_{\mathrm{O^{*}}})\tau_{\mathrm{CHy^{*}}}$. Croissance $\frac{d\tau_{\mathrm{g}}}{dt}=k_5\tau_{\mathrm{CHy^{*}}}$ avec $\tau_{\mathrm{CH_4^{*}}}\to\tau_{\mathrm{CH_4^{*}}}(1-\tau_{\mathrm{g}})$. Avec $\tau^{*}=1$ :

$$\boxed{\frac{d\tau_{\mathrm{g}}}{dt}=\frac{K_1k_4P_{\mathrm{CH_4}}(1-\tau_{\mathrm{g}})}{1+k_{\mathrm{inhib}}}}$$

$$\boxed{k_{\mathrm{inhib}}=\frac{2k_3k_6K_2P_{\mathrm{O_2}}}{k_5k_7P_{\mathrm{H_2}}}}$$

**Justification de $\tau^{*}=1$** : les recouvrements des espèces adsorbées sont faibles devant 1 (pressions faibles, consommation rapide), donc $\tau^{*}+\sum\tau_{X^{*}}+\tau_{\mathrm{g}}=1$ donne $\tau^{*}\approx1$.

> [!METHODE]
> Cinétique de surface : équilibres rapides → expressions des recouvrements ; QSSA sur les intermédiaires réactifs ; bilan des sites ; c'est la méthode standard des mécanismes d'adsorption (type Langmuir-Hinshelwood).

> [!PIEGE]
> Ne pas oublier le facteur $(1-\tau_{\mathrm{g}})$ : la surface active diminue à mesure que le graphène recouvre le cuivre. Ne pas confondre $k_{\mathrm{inhib}}$ (terme d'inhibition par O₂) et les constantes d'équilibre K.

### Q13
> [!INDICATION]
> L'équation obtenue est du type $\frac{d\tau_{\mathrm{g}}}{dt}=k(1-\tau_{\mathrm{g}})$ : primitive avec la condition initiale $\tau_{\mathrm{g}}(0)=0$.

#### Solution
Avec $k=\frac{K_1k_4P_{\mathrm{CH_4}}}{1+k_{\mathrm{inhib}}}$ et $\tau_{\mathrm{g}}(0)=0$ :

$$\boxed{\tau_{\mathrm{g}}(t)=1-e^{-kt}}$$

La couverture croît exponentiellement vers 1 (couche complète).

### Q14
> [!INDICATION]
> Exprimer le temps nécessaire pour atteindre une couverture $\tau_{\mathrm{g}}$ donnée en fonction de $k$ ; que devient $k$ quand $P_{\mathrm{O_2}}$ (impuretés) augmente ?

#### Solution
$t=-\frac{\ln(1-\tau_{\mathrm{g}})}{k}$. Or $k_{\mathrm{inhib}}\propto P_{\mathrm{O_2}}$ : quand le niveau d'impuretés oxydantes augmente, $k_{\mathrm{inhib}}$ augmente, $k$ diminue, donc $t$ augmente pour toute couverture visée, et a fortiori pour la couche complète ($\tau_{\mathrm{g}}\to1$) : **il faut plus de temps**. L'oxygène consomme CHy* en CO (étape 6) au détriment de la croissance.

#### Compléments de cours — Partie 2 (CVD et cinétique de surface)

**Thermodynamique de la décomposition du méthane.** $\mathrm{CH_4(g)\to C(graph\grave{e}ne,s)+2H_2(g)}$ : $\Delta_{\mathrm{r}}H^{\circ}=4D_{\mathrm{C-H}}-2D_{\mathrm{H-H}}-\Delta_{\mathrm{sub}}H^{\circ}=+60$ kJ·mol⁻¹ (endothermique) ; $\Delta_{\mathrm{r}}S^{\circ}>0$ (1 → 2 mol de gaz) ; donc $\Delta_{\mathrm{r}}G^{\circ}<0$ seulement à haute température. En pratique : CVD entre 600 et 1000 °C, qualité optimale vers 1000 °C (moins de défauts, monocouche).

**Raman du graphène.** Bandes D (défauts, ~1350 cm⁻¹), G (~1600 cm⁻¹) et 2D (~2700 cm⁻¹) ; $I_{\mathrm{G}}/I_{\mathrm{2D}}<1$ → monocouche ; $I_{\mathrm{D}}/I_{\mathrm{G}}$ → densité de défauts. La qualité augmente quand $P_{\mathrm{CH_4}}$ diminue et quand $T$ et $P_{\mathrm{H_2}}/P_{\mathrm{CH_4}}$ augmentent (nucléation rare, croissance rapide, H₂ grave les petits germes).

**Mécanismes de croissance.** Cu (pas de solution solide avec C) : croissance de surface, auto-limitée à la monocouche. Ni (dissout C) : dissolution → diffusion → précipitation au refroidissement.

**Cinétique d'adsorption (mécanisme de la figure 7).** Équilibres rapides (1), (2) ; QSSA sur O* et CHy* ; bilan des sites ; hypothèse $\tau^{*}\approx1$ (recouvrements adsorbés faibles) ; renormalisation par $(1-\tau_{\mathrm{g}})$. Résultat : $\frac{d\tau_{\mathrm{g}}}{dt}=\frac{K_1k_4P_{\mathrm{CH_4}}(1-\tau_{\mathrm{g}})}{1+k_{\mathrm{inhib}}}$, $k_{\mathrm{inhib}}=\frac{2k_3k_6K_2P_{\mathrm{O_2}}}{k_5k_7P_{\mathrm{H_2}}}$, d'où $\tau_{\mathrm{g}}(t)=1-e^{-kt}$. Les impuretés oxydantes (O₂) inhibent la croissance via le terme $k_{\mathrm{inhib}}$.

## Partie 3 — Quelques exemples d'applications du graphène

Cette partie applique l'électrochimie des accumulateurs (Q15–Q22) et la chimie des polymères (Q23–Q27). **Rappels de cours** : dans une pile/accumulateur en décharge, l'anode (−) est le siège de l'oxydation et la cathode (+) de la réduction ; en charge, les rôles sont inversés (l'électrode négative reste however la cathode). Capacité massique $Q=\frac{n\mathcal{F}}{3600M}$ (A·h·kg⁻¹). SOC = énergie emmagasinée/énergie maximale × 100. Thermoplastique (ramollit à chaud, réversible) vs thermodurcissable (réticulé, irréversible).

### Q15
> [!INDICATION]
> Structure du graphite : feuillets + forces de van der Waals faibles. Comparer la distance inter-feuillets $d=0{,}34$ nm aux diamètres de Li⁺ ($2\times0{,}08$ nm) et de Li ($2\times0{,}15$ nm).

> [!INDICATION]
> L'insertion de Li⁺ se fait avec un électron : le graphite doit être conducteur (Q3).

#### Solution
La distance inter-feuillets $d=0{,}34$ nm est supérieure au diamètre de Li⁺ ($0{,}16$ nm) et même de Li ($0{,}30$ nm) : les ions lithium peuvent s'intercaler entre les feuillets sans détruire la structure (les liaisons de van der Waals se prêtent à l'écartement). Le graphite étant conducteur, l'insertion couplée $\mathrm{Li^+}+e^-\to\mathrm{Li}$ est possible → composé d'insertion **LiC₆** à l'état chargé.

### Q16
> [!INDICATION]
> À l'état chargé, le graphite contient LiC₆. Pendant la charge, cette électrode reçoit Li⁺ + e⁻ (réduction) ; pendant la décharge, elle les cède (oxydation). Signe de l'électrode de graphite dans les deux cas ?

#### Solution
Électrode **négative (−)** dans les deux cas. Charge (réduction, cathode pendant la charge) :

$$6\,\mathrm{C(s)}+\mathrm{Li^+}+e^-\rightarrow\mathrm{LiC_6}$$

Décharge (oxydation, anode pendant la décharge) :

$$\mathrm{LiC_6}\rightarrow6\,\mathrm{C(s)}+\mathrm{Li^+}+e^-$$

> [!PIEGE]
> Ne pas confondre signe de l'électrode (toujours − pour le graphite) et rôle cathode/anode (inversé entre charge et décharge).

### Q17
> [!INDICATION]
> Calculer le n.o. de Co dans CoO₂ et dans LiCoO₂ (O à −II, Li à +I) : quel élément change de n.o. ?

> [!INDICATION]
> Écrire les demi-équations à l'électrode positive (+) : oxydation de LiCoO₂ pendant la charge, réduction de CoO₂ pendant la décharge.

#### Solution
Dans $\mathrm{CoO_2}$ : Co à $+\mathrm{IV}$ ; dans $\mathrm{LiCoO_2}$ : Co à $+\mathrm{III}$. C'est bien **le cobalt** qui change de n.o. ($+\mathrm{IV}\to+\mathrm{III}$, réduction lors de la charge de la batterie... c'est-à-dire lors de l'insertion de Li⁺). Électrode **positive (+)**. Charge (oxydation) :

$$\mathrm{LiCoO_2}\rightarrow\mathrm{CoO_2}+\mathrm{Li^+}+e^-$$

Décharge (réduction) :

$$\mathrm{CoO_2}+\mathrm{Li^+}+e^-\rightarrow\mathrm{LiCoO_2}$$

### Q18
> [!INDICATION]
> Sommer les deux demi-équations de chaque électrode (les électrons se compensent, ainsi que les Li⁺) : écrire le bilan de charge et celui de décharge.

#### Solution
Charge :

$$6\,\mathrm{C(s)}+\mathrm{LiCoO_2}\rightarrow\mathrm{LiC_6}+\mathrm{CoO_2}$$

Décharge :

$$\mathrm{LiC_6}+\mathrm{CoO_2}\rightarrow6\,\mathrm{C(s)}+\mathrm{LiCoO_2}$$

### Q19
> [!INDICATION]
> Capacité massique $Q=\frac{n\mathcal{F}}{3600\,M}$ : pour LiC₆, combien d'électrons par atome de carbone (1 Li pour 6 C) ? Masse de graphite par électron échangé : $6M_{\mathrm{C}}$.

#### Solution
$Q=\frac{n\mathcal{F}}{3600M}$ (A·h·kg⁻¹) ; ici $n=1$ électron pour 6 C, soit $M=6M_{\mathrm{C}}=72\times10^{-3}$ kg par électron :

$$Q=\frac{\mathcal{F}}{6M_{\mathrm{C}}\times3600}$$

$$Q=\frac{10^{5}}{6\times12\times10^{-3}\times3600}$$

$$\boxed{Q\approx386\ \mathrm{A\cdot h\cdot kg^{-1}}}$$

(capacité théorique du graphite).

### Q20
> [!INDICATION]
> Énergie massique = énergie utilisable (41 kWh) / masse (305 kg) ; convertir en Wh·kg⁻¹ (1 kWh·kg⁻¹ = 1000 Wh·kg⁻¹) et comparer à la plage 90–180 Wh·kg⁻¹.

#### Solution
$$e=\frac{41\ \mathrm{kWh}}{305\ \mathrm{kg}}$$

$$e=0{,}134\ \mathrm{kWh\cdot kg^{-1}}$$

$$\boxed{e\approx1{,}3\times10^{2}\ \mathrm{Wh\cdot kg^{-1}}}$$

**Commentaire** : la valeur appartient bien à la plage 90–180 Wh·kg⁻¹ des batteries Li-ion : cohérent.

### Q21
> [!INDICATION]
> Le SOC est proportionnel à l'énergie emmagasinée : $\Delta E=(0{,}80-0{,}20)\times41$ kWh. Rendement de charge $\eta=\frac{\Delta E}{P\Delta t}$ : lire sur la courbe du document 2 la durée $\Delta t$ entre SOC = 20 % et 80 %.

> [!INDICATION]
> Lecture graphique (courbe quasi linéaire, 80 % en 5 h) : $\Delta t\approx3{,}75$ h. Calculer $E_{\text{fournie}}=P\Delta t$ puis $\eta$. Commenter (pertes Joule < 100 %).

#### Solution
$\Delta E=0{,}60\times41=24{,}6$ kWh. Avec $\Delta t\approx3{,}75$ h (lecture graphique, voir revue) : $E_{\text{fournie}}=7{,}40\times3{,}75\approx27{,}8$ kWh, d'où :

$$\eta=\frac{24{,}6}{27{,}8}$$

$$\boxed{\eta\approx0{,}89\ \text{soit}\ 89\ \%}$$

**Commentaire** : $\eta<1$ à cause des pertes (Joule dans la résistance interne et dans le chargeur) ; ≈ 89 % est une valeur usuelle et satisfaisante.

> [!PIEGE]
> Ne pas confondre énergie emmagasinée (24,6 kWh) et énergie fournie par la borne (27,8 kWh) : le rendement est leur rapport, inférieur à 1.

### Q22
> [!INDICATION]
> Perte relative de capacité = (784 − 635)/784. Le texte attribue la perte irréversible de Li⁺ à la passivation de la surface de l'anode : la perte de surface spécifique s'estime par cette même fraction.

#### Solution
$\Delta Q=784-635=149\ \mathrm{mA\cdot h\cdot g^{-1}}$, soit $\frac{149}{784}\approx0{,}19$ :

$$\boxed{\frac{149}{784}\approx19\ \%}$$

### Q23
> [!INDICATION]
> Définition d'un thermoplastique (ramollissement à chaud réversible, transformation physique) ; opposer au thermodurcissable (réseau 3D de liaisons covalentes, irréversible, infusible).

#### Solution
**Thermoplastique** : polymère linéaire ou ramifié qui ramollit au chauffage et durcit au refroidissement de façon **réversible** (transformation physique) : remoulable, recyclable. **Thermodurcissable** : polymère réticulé en réseau tridimensionnel par liaisons covalentes (transformation chimique irréversible au moulage) : infusible, insoluble, non remoulable, mais plus rigide et résistant à la chaleur.

### Q24
> [!INDICATION]
> Le propène CH₂=CH–CH₃ polymérise par ouverture de la double liaison : quel motif –CH₂–CH(R)– avec R = CH₃ ? Nommer poly(1-méthyléthylène).

> [!INDICATION]
> Stéréoisomérie de tacticité : positions relatives des CH₃ le long de la chaîne (isotactique, syndiotactique, atactique).

#### Solution
Motif : $\mathrm{-CH_2-CH(CH_3)-}$ (poly(1-méthyléthylène)). Tacticités possibles : **isotactique** (CH₃ tous du même côté), **syndiotactique** (alternés), **atactique** (aléatoire).

### Q25
> [!INDICATION]
> Sur la figure 9, lire pour chaque courbe (1 : PP seul → 7 : PP-NFG 3,0) : la pente initiale (module d'Young), le maximum de contrainte (résistance à la traction), la déformation à la rupture (allongement).

#### Solution
Quand la fraction massique de NFG augmente : **module d'Young ↑** (pente initiale plus raide), **résistance à la traction ↑** (contrainte maximale plus élevée), **allongement à la rupture ↓** (rupture à déformation plus faible). Le nanocomposite est plus rigide et plus résistant, mais plus fragile. (Lecture qualitative sur la figure 9, image ; voir revue.)

### Q26
> [!INDICATION]
> Quelles propriétés ressortent de la figure 9 et intéressent l'emballage (résistance mécanique, barrière, légèreté) et le textile (tenue mécanique) ?

#### Solution
Les **propriétés mécaniques** : module et résistance à la traction fortement augmentés pour quelques % de NFG seulement, avec une faible densité — d'où l'intérêt pour les emballages (résistance, légèreté) et les textiles (tenue mécanique, résistance à l'usure).

### Q27
> [!INDICATION]
> Penser au rôle d'un renfort dans une matrice cimentaire : résistance mécanique, fissuration ; et à l'avantage environnemental (moins de ciment).

#### Solution
Intérêt du graphène dans le béton : **renforcement mécanique** (résistance à la compression et à la traction, ténacité, limitation de la propagation des fissures) pour une très faible teneur ; cela permet de réduire la quantité de ciment (empreinte CO₂) ; la conductivité électrique du graphène peut aussi servir au suivi de santé des structures (capteurs).

#### Compléments de cours — Partie 3 (batterie Li-ion et polymères)

**Accumulateur Li-ion.** En décharge : anode (−) = graphite lithié, $\mathrm{LiC_6}\to6\mathrm{C}+\mathrm{Li^+}+e^-$ (oxydation) ; cathode (+) = $\mathrm{CoO_2}+\mathrm{Li^+}+e^-\to\mathrm{LiCoO_2}$ (réduction, Co +IV → +III). En charge, les demi-réactions sont inversées (l'électrode − reçoit $\mathrm{Li^+}+e^-\to\mathrm{LiC_6}$). Bilan de décharge : $\mathrm{LiC_6}+\mathrm{CoO_2}\to6\mathrm{C}+\mathrm{LiCoO_2}$. Capacité massique $Q=\frac{n\mathcal{F}}{3600M}$ ; graphite (LiC₆, 1 e⁻/6 C) : $Q\approx372$–$386\ \mathrm{A\cdot h\cdot kg^{-1}}$ selon la masse comptée. Énergie massique de la batterie du document 2 : $41/305\approx134\ \mathrm{Wh\cdot kg^{-1}}$ (plage Li-ion : 90–180). SOC proportionnel à l'énergie ; rendement de charge $\eta=\frac{\Delta E_{\text{stockée}}}{P\Delta t}\approx89\ \%$ (pertes Joule).

**Insertion dans le graphite.** Distance inter-feuillets 0,34 nm > diamètre de Li⁺ (0,16 nm) : intercalation possible sans détruire la structure ; graphite conducteur nécessaire (Li⁺ + e⁻). Perte de capacité irréversible (Wang et coll.) : 784 → 635 mA·h·g⁻¹, soit ≈ 19 % de capacité perdue, attribuée à la passivation de la surface (décomposition de l'électrolyte) — estimée à ≈ 19 % de surface spécifique perdue.

**Polymères.** Thermoplastique (réversible, remoulable) vs thermodurcissable (réticulé, irréversible). Polypropylène = poly(1-méthyléthylène), motif $\mathrm{-CH_2-CH(CH_3)-}$, tacticités iso/syndio/atactique. Nanocomposites PP-NFG : module d'Young et résistance à la traction augmentent, allongement à la rupture diminue quand la fraction de NFG augmente (figure 9).

## Partie 4 — Exfoliation du graphite par fonctionnalisation du graphène selon la réaction de Diels-Alder

Cette partie est de la chimie organique mécanistique. **Rappels de cours** : la réaction de Diels-Alder est une cycloaddition $[4+2]$ concertée, sous **contrôle orbitalaire** (interaction HOMO(diène)–LUMO(diénophile), recouvrement maximal aux extrémités ; interactions secondaires pour la sélectivité endo). La règle endo : le groupe électro-attracteur du diénophile se place sous le diène. Équilibre céto-énolique : l'énol est stabilisé par les solvants polaires/basiques (liaisons H). Mécanismes usuels : énolate (base arrache un H en α d'un carbonyle), aldolisation (addition d'énolate sur C=O puis déshydratation), réduction des carbonyles par NaBH₄ (→ alcools), déshydratation acide d'un diol (type pinacol → cétone), réduction d'une quinone par Sn²⁺ (E°(Sn⁴⁺/Sn²⁺) = 0,14 V).

### Q28
> [!INDICATION]
> La Diels-Alder est une cycloaddition [4+2] concertée : qu'est-ce qui gouverne sa régio/stéréosélectivité ? Penser théorie des OM frontaliers (HOMO diène, LUMO diénophile, recouvrement de symétrie autorisée).

#### Solution
C'est une cycloaddition $[4+2]$ concertée dont la sélectivité est expliquée par les **orbitales frontalières** : recouvrement maximal entre le HOMO du diène et le LUMO du diénophile aux extrémités des systèmes conjugués, avec conservation de symétrie (réaction suprafaciale autorisée à chaud). C'est le **contrôle orbitalaire**.

### Q29
> [!INDICATION]
> Avec l'annexe 6 (HOMO du cyclopentadiène −9,08 eV ; LUMO de l'acrylate −11,07 eV ; coefficients aux extrémités), placer les deux molécules l'une au-dessus de l'autre, CO₂Me vers le diène (endo) ou à l'opposé (exo).

> [!INDICATION]
> Justifier l'endo par les interactions orbitales secondaires (HOMO du diène avec le π* du C=O de l'ester) ; produit endo = CO₂Me du même côté que le pont CH₂.

#### Solution
- **endo** : $\mathrm{CO_2Me}$ orienté **vers le cyclopentadiène** (sous le diène, même côté que le pont CH₂ du produit) — stabilisé par interactions secondaires (HOMO diène / π* de l'ester) ;
- **exo** : $\mathrm{CO_2Me}$ **à l'opposé** du diène.

Les plus gros coefficients des OM frontalières sont aux extrémités du diène et sur le carbone β de l'acrylate : ce sont ces atomes qui forment les deux nouvelles liaisons σ.

> [!METHODE]
> Règle pratique : le produit majoritaire de Diels-Alder est souvent l'adduit endo (interactions secondaires), sauf encombrement stérique contraire.

### Q30
> [!INDICATION]
> Le graphène a des unités C=C–C=C conjuguées (cycles) : diène possible, surtout avec un diénophile pauvre (TCNE, 4 CN → LUMO bas). Mais son LUMO est aussi bas (forte affinité électronique) : avec un diène riche (anthrone/énol), il peut être le diénophile.

#### Solution
Le graphène porte des diènes conjugués (ses hexagones) : il joue le rôle de **diène** avec les diénophiles pauvres en électrons (TCNE). Réciproquement, son affinité électronique élevée (LUMO bas) lui permet de jouer le rôle de **diénophile** avec les diènes riches (anthrone, 9-hydroxyanthracène, HOMO haut). **Selon le partenaire, le graphène est diène ou diénophile.**

### Q31
> [!INDICATION]
> Comparer la forme cétone (anthrone : cycle central non aromatique, C=O attracteur) et la forme énol (9-hydroxyanthracène : cycle central aromatique, OH donneur +M) : quel diène a le HOMO le plus haut, donc réagit le plus vite avec le N-méthylmaléimide (LUMO bas) ?

#### Solution
L'énol (9-hydroxyanthracène) a un cycle central aromatique et un OH à effet $+M$ : son diène central est **riche en électrons** (HOMO haut) → excellente interaction avec le LUMO bas du N-méthylmaléimide → réaction très rapide. L'anthrone (C=O attracteur, cycle central non aromatique) est un diène appauvri, peu réactif. D'où le facteur ~$10^{4}$.

> [!PIEGE]
> Ce n'est pas l'anthracène qui réagit, mais son équilibre céto-énolique : la forme énol, même minoritaire, est piégée par le diénophile (déplacement d'équilibre).

### Q32
> [!INDICATION]
> L'énol porte un OH (polaire, liaison H) ; DMF, pyridine, Et₃N sont polaires/basiques et stabilisent l'énol (liaisons H, déplacement d'équilibre). En solvant non polaire, pas de stabilisation → forme cétone (moins polaire) favorisée.

#### Solution
L'énol, plus polaire, est stabilisé par **liaisons hydrogène** avec les solvants polaires ou basiques (DMF accepteur de H ; pyridine et triéthylamine basiques, qui déplacent l'équilibre céto-énolique vers l'énol). Dans un solvant non polaire, aucune stabilisation : la **forme cétone** est favorisée.

### Q33
> [!INDICATION]
> Milieu basique : HO⁻ arrache le proton du CH₂ en α du C=O de l'anthrone → énolate (stabilisé par conjugaison : carbanion ↔ oxyanion). Puis protonation de l'oxygène par H₂O → énol + HO⁻ régénéré.

#### Solution
1. $\mathrm{HO^-}$ déprotonne le CH₂ en α du carbonyle de l'anthrone → **énolate** (stabilisé par mésomérie : $\mathrm{C^-{-}C{=}O \leftrightarrow C{=}C{-}O^-}$, plus les cycles aromatiques) ;
2. protonation de l'oxygène de l'énolate par $\mathrm{H_2O}$ → **9-hydroxyanthracène** + $\mathrm{HO^-}$ (catalytique).

L'énol est le produit thermodynamique (aromaticité du cycle central).

> [!METHODE]
> Mécanisme de la tautomérisation céto-énolique en milieu basique : déprotonation en α → énolate → protonation sur O. En milieu acide : protonation du C=O → énol → déprotonation sur C.

### Q34
> [!INDICATION]
> La rétro-Diels-Alder est la réaction inverse, concertée : à chaud, les deux liaisons σ de l'adduit se rompent pendant que se reforment 2 π (diène) + 1 π (diénophile). Décrire les flèches courbes (6 électrons, cyclique).

#### Solution
Chauffage de l'adduit (modèle simplifié du schéma 2) → **cycloréversion [4+2] concertée** (6 électrons, suprafaciale, autorisée thermiquement) : les deux liaisons $\sigma$ C–C de l'adduit se rompent, les deux liaisons $\pi$ du diène et la liaison $\pi$ du diénophile se reforment → restitution du **diène** (unité anthracénique/graphène) et du **diénophile**. L'équilibre réversible est déplacé vers la rétro-addition par chauffage (100 °C).

### Q35
> [!INDICATION]
> Première étape du schéma 3 (NaOH, EtOH, 25 °C) : condensation aldolique entre deux équivalents de 2. Mécanisme demandé pour un seul équivalent : déprotonation en α d'un carbonyle par HO⁻ → énolate ; addition sur le C=O de l'autre équivalent → alcoolate ; protonation par EtOH → aldol, puis déshydratation (crotonisation).

> [!INDICATION]
> La double condensation referme le système polycyclique dicétone 3. (Structures des schémas en images ; voir revue.)

#### Solution
Mécanisme (addition d'un équivalent de 2) : HO⁻ arrache un proton au CH₂ en α d'un carbonyle de 2 → énolate ; l'énolate attaque le carbonyle de la seconde molécule de 2 → alcoolate ; protonation par le solvant → produit d'aldol (β-hydroxycarbonylé), qui se déshydrate ensuite en cétone α,β-insaturée (milieu basique). La répétition de la séquence avec le deuxième équivalent conduit à la dicétone polycyclique 3.

> [!PIEGE]
> Ne pas oublier l'étape de protonation de l'alcoolate (par le solvant) ni la déshydratation finale ; écrire les flèches de mésomérie de l'énolate.

### Q36
> [!INDICATION]
> NaBH₄ est un donneur d'hydrure doux qui réduit les aldéhydes et les cétones en alcools : que deviennent les deux C=O de la dicétone 3 ?

#### Solution
Les deux carbonyles de 3 sont réduits en alcools secondaires : 4 est le **diol** correspondant (deux $\mathrm{C{=}O}\to\mathrm{CH{-}OH}$), sans stéréochimie précisée.

### Q37
> [!INDICATION]
> Milieu acide (HCl) sur un diol vicinal (ou 1,2-diol aromatique) : penser déshydratation de type pinacol — protonation d'un OH, départ d'eau, carbocation stabilisé, déprotonation voisine, tautomérisation énol → cétone.

#### Solution
En milieu acide, le diol 4 se déshydrate (type **pinacol**) : protonation d'un OH, départ d'eau → carbocation diaryle stabilisé par les noyaux aromatiques ; déprotonation sur le carbone voisin porteur de l'autre OH → énol → tautomérisation en cétone. Produit : la **pentacen-6(13H)-one (1)** (un C=O, un CH₂ sur le cycle central).

### Q38
> [!INDICATION]
> La quinone 5 porte des OH donneurs (+M) et des liaisons H intramoléculaires : ses carbonyles sont peu électrophiles, son potentiel de réduction est bas. Comparer les réducteurs : NaBH₄ (doux) vs Sn²⁺ (E°(Sn⁴⁺/Sn²⁺) = 0,14 V) en milieu acide (protonation des C=O).

#### Solution
La quinone 5 est enrichie en électrons (OH +M, conjugaison étendue, liaisons H intramoléculaires) : carbonyles peu électrophiles, potentiel de réduction abaissé → **NaBH₄, donneur d'hydrure doux, est inefficace**. SnCl₂ en milieu acide est plus fort ($\mathrm{Sn^{2+}}\to\mathrm{Sn^{4+}}+2e^-$, $E^{\circ}=0{,}14$ V) et le milieu acide protone les carbonyles (plus électrophiles) : la réduction est efficace à 120 °C.

### Q39
> [!INDICATION]
> Demi-équations : quinone + 2 H⁺ + 2 e⁻ → hydroquinone ; Sn²⁺ → Sn⁴⁺ + 2 e⁻. Assembler avec HCl et SnCl₂ (les Cl⁻ forment SnCl₄).

#### Solution
$$\boxed{5+\mathrm{SnCl_2}+2\,\mathrm{HCl}\rightarrow6+\mathrm{SnCl_4}}$$

(5 + 2 H⁺ + 2 e⁻ → 6 ; Sn²⁺ → Sn⁴⁺ + 2 e⁻.)

### Q40
> [!INDICATION]
> Rendre 6 soluble dans l'eau = greffer des groupes polaires ionisables (–CO₂H, –NH₃⁺). Les OH de 6 peuvent réagir avec un dérivé d'acide (anhydride cyclique type succinique, ou chlorure d'acide ω-carboxylé) → esters de 7 portant –CO₂H.

#### Solution
Voie proposée : **estérification des OH de 6** par le réactif 8, chosen porteur d'une fonction acide carboxylique terminale (par exemple anhydride succinique, qui s'ouvre en demi-ester –CO₂H, ou chlorure d'acide ω-carboxylé) : 6 + 8 → 7, dont les chaînes greffées portent des $\mathrm{-CO_2H}$ libres assurant la solubilité dans l'eau. (Structure exacte de 8 en image ; voir revue.)

#### Compléments de cours — Partie 4 (réaction de Diels-Alder et mécanismes)

**Contrôle orbitalaire.** Cycloaddition [4+2] concertée : HOMO(diène)–LUMO(diénophile) (ou HOMO(diénophile)–LUMO(diène) si diène pauvre). Recouvrement maximal aux extrémités → sélectivité ; interactions secondaires (π* du substituant électro-attracteur) → règle **endo**. La rétro-Diels-Alder est la cycloréversion thermique (6 e⁻, suprafaciale) : équilibre déplacé par la température.

**Diénes riches vs pauvres.** Un diène riche (énol, éther d'énol, anthrone énolisé) a un HOMO haut → réagit vite avec les diénophiles pauvres (maléimides, quinones, TCNE). Le graphène, avec ses diènes conjugués et son LUMO bas, peut jouer les deux rôles.

**Céto-énolique.** Équilibre déplacé vers l'énol en solvant polaire/protique ou basique (stabilisation par liaison H) ; vers la cétone en solvant apolaire. Mécanisme basique : déprotonation en α → énolate → protonation sur O.

**Réactions du schéma 3–5.** Aldolisation double (NaOH) de 2 → dicétone 3 ; NaBH₄ réduit les C=O en OH (diol 4) ; HCl déshydrate le diol (type pinacol) → cétone 1. NaBH₄ inefficace sur la quinone 5 (OH donneurs, H intramoléculaires, potentiel bas) ; SnCl₂/HCl réduit (bilan $5+\mathrm{SnCl_2}+2\mathrm{HCl}\to6+\mathrm{SnCl_4}$). Greffage de groupes hydrosolubles (–CO₂H) par estérification des OH.

## Partie 5 — Post-fonctionnalisation des adduits de graphène

Dernière partie : chimie organique de synthèse (oxydation Q41, activation/couplage Q42–Q43, RMN Q44) et chimie de coordination (complexe de ruthénium Q45–Q48). **Rappels de cours** : n.o. d'un carbone selon ses liaisons (H +I, O −II, C 0) ; oxydation = perte d'électrons (Δn.o. > 0) ; DCC active un acide carboxylique (O-acylisouée) pour former un ester activé (NHS) avec un alcool, puis l'amine attaque (addition-élimination) → amide ; RMN ¹H : déplacement chimique, intégration, multiplicité (couplage $^{3}J$ avec les voisins non équivalents, règle de 2nI+1) ; complexe octaédrique de Ru(II) : $d^6$ bas spin ; échange d'ions sur résine échangeuse de cations (espèces chargées retenues, élution par action de masse).

### Q41
> [!INDICATION]
> n.o. du carbone du CH₃ (3 H à +I, 1 C à 0) : −III. n.o. du carbone du CO₂H (C, O de OH, O du C=O) : +III. Variation par carbone ?

> [!INDICATION]
> +6 = perte de 6 électrons : c'est une oxydation (KMnO₄, Mn +VII → +IV, est le accepteur d'électrons).

#### Solution
Carbone de CH₃ : $-\mathrm{III}$ ; carbone de CO₂H : $+\mathrm{III}$ :

$$\boxed{\Delta(\text{n.o.})=+6\ \text{par carbone modifié}}$$

(2 carbones → +12). C'est une **oxydation** (augmentation du n.o. ; KMnO₄ réduit en MnO₂, $E^{\circ}(\mathrm{MnO_4^-/MnO_2})=1{,}51$ V).

### Q42
> [!INDICATION]
> Bilan : diacide 13 + 2 SuOH + 2 DCC → bis(ester NHS) 14 + 2 DCU (dicyclohexylurée). Quel rôle du DCC (schéma 8) : activation de l'acide (O-acylisouée), conditions douces, DCU insoluble éliminé ; DMAP = catalyseur de transfert d'acyle.

#### Solution
$$\boxed{13+2\,\mathrm{SuOH}+2\,\mathrm{DCC}\xrightarrow{\mathrm{DMAP\ cat.}}14+2\,\mathrm{DCU}}$$

**Intérêt du DCC** : activation *in situ* de l'acide carboxylique par formation d'une **O-acylisouée** (schéma 8), qui rend le carbonyle plus électrophile vis-à-vis de SuOH ; conditions douces, et le DCC est consommé en DCU (dicyclohexylurée), insoluble, facilement éliminé.

### Q43
> [!INDICATION]
> Mécanisme addition-élimination : l'amine (acide 6-aminohexanoïque) attaque le carbonyle de l'ester NHS de 14 → intermédiaire tétraédrique → départ de SuO⁻ (bon groupe partant) → amide. Deux fois (deux chaînes).

#### Solution
L'amine attaque le carbonyle de l'ester activé 14 → intermédiaire tétraédrique → expulsion de l'ion succinimide (SuO⁻, stabilisé par mésomérie) → liaison **amide**. Bilan : 14 + 2 acide 6-aminohexanoïque → **15** + 2 SuOH.

> [!METHODE]
> Esters activés (NHS, etc.) : l'alcool/amine attaque, le groupe partant stabilisé (pKa de l'acide conjugué faible) s'expulse — mécanisme d'addition-élimination, pas de substitution directe.

### Q44
> [!INDICATION]
> Structure de 15 : bipyridine 4,4′-disubstituée (6 H aromatiques) + 2 chaînes –CO–NH–(CH₂)₅–CO₂H (12 H de CH₂ centraux, 4 H de CH₂–CO₂H, 4 H de CH₂–NH, 2 NH, 2 CO₂H). Utiliser l'annexe 7 (δ) et les intégrations.

> [!INDICATION]
> Multiplicités : H5/H6 couplés entre eux (d, J = 4,6 Hz) ; H3 sans voisin (s) ; NH couplé au CH₂ (t) ; CH₂–NH couplé au NH et au CH₂ (dt) ; CH₂–CO₂H couplé au CH₂ (t).

#### Solution
| Signal | $\delta$ (ppm) | Intégration | Multiplicité | Attribution |
|---|---|---|---|---|
| A | 1,20–1,65 | 12 H | m | 3 CH₂ centraux × 2 chaînes |
| B | 2,22 | 4 H | t, $J=7{,}1$ Hz | $\mathrm{CH_2-CO_2H}$ |
| C | 3,30 | 4 H | dt, $J=6{,}3$ et $7{,}0$ Hz | $\mathrm{CH_2-NH}$ |
| D | 7,84 | 2 H | d, $J=4{,}6$ Hz | H5, H5′ (bipy) |
| E | 8,79 | 2 H | s | H3, H3′ (bipy, C4 substitué) |
| F | 8,86 | 2 H | d, $J=4{,}6$ Hz | H6, H6′ (bipy) |
| G | 8,95 | 2 H | t, $J=6{,}3$ Hz | NH amide |
| H | 12,01 | 2 H | s | $\mathrm{CO_2H}$ |

### Q45
> [!INDICATION]
> Z(Ru) = 44 : configuration de l'atome (règle de Klechkowski, exception du Ru : 4d⁷5s¹). Dans 11, quel est le n.o. de Ru (2 PF₆⁻, ligands neutres) ? Configuration de l'ion correspondant.

#### Solution
$\mathrm{Ru}$ ($Z=44$) : $[\mathrm{Kr}]\,4d^{7}5s^{1}$. Dans 11, Ru est à $+\mathrm{II}$ (deux $\mathrm{PF_6^-}$) :

$$\boxed{\mathrm{Ru^{2+}}:\ [\mathrm{Kr}]\,4d^{6}}$$

($d^6$ bas spin en champ octaédrique fort.)

### Q46
> [!INDICATION]
> Coordinence 6 (3 ligands bidentés dans 11 ; 2 bidentés + 2 Cl dans 16) : quelle géométrie usuelle pour la coordinence 6 ?

#### Solution
Géométrie **octaédrique** pour 16 ($[\mathrm{Ru(bpy)_2Cl_2}]$) et pour 11 ($[\mathrm{Ru(bpy)_2(bpy-fonct.)}]^{2+}$, trois bipyridines bidentées).

### Q47
> [!INDICATION]
> n.o. de Ru dans 16 (2 Cl⁻ + 2 bipy neutres) et dans 11 (3 ligands neutres + 2 PF₆⁻). Nommer les deux étapes 15 + 16 → 11 : substitution des Cl⁻ par 15, puis échange des contre-ions (métathèse anionique avec NH₄PF₆).

#### Solution
16 : Ru $+\mathrm{II}$ ; 11 : Ru $+\mathrm{II}$ :

$$\boxed{\text{Ru au n.o. }+\mathrm{II}\ \text{dans 16 et 11}}$$

Étapes : **substitution** des deux chlorures de 16 par la bipyridine fonctionnalisée 15 (EtOH, 100 °C), puis **métathèse anionique** (échange Cl⁻/PF₆⁻ avec $\mathrm{NH_4PF_6}$, précipitation du sel 11).

### Q48
> [!INDICATION]
> Résine échangeuse de cations : seules les espèces chargées positivement sont retenues. 16 est neutre → élué à l'eau ; 11 est 2+ → retenu (échange avec H⁺), élué par NaCl (action de masse de Na⁺, Cl⁻ contre-ion), puis précipité par NH₄PF₆ (PF₆⁻, sel peu soluble).

#### Solution
Sur la résine échangeuse de **cations**, le complexe **neutre 16** n'est pas retenu (élué à l'eau) ; le complexe **dicationique 11** est fixé (échange avec les H⁺ de la résine). L'élution par NaCl déplace 11 par action de masse (Na⁺) : il sort sous forme de sel de chlorure (Cl⁻ = contre-ion). L'ajout de $\mathrm{NH_4PF_6}$ provoque la métathèse et la **précipitation** de 11 sous forme $(\mathrm{PF_6})_2$, peu soluble : séparation.

> [!METHODE]
> Séparation sur résine échangeuse d'ions = jouer sur la charge : espèce neutre éluée à l'eau, espèce chargée retenue puis éluée par un sel (action de masse), et précipitation sélective par échange de contre-ion (solubilité).

#### Compléments de cours — Partie 5 (synthèse organique et chimie de coordination)

**Oxydation des méthyles aromatiques.** KMnO₄/H₂O, reflux : $\mathrm{Ar{-}CH_3}\to\mathrm{Ar{-}CO_2H}$ ; n.o. du carbone : −III → +III (Δ = +6, oxydation ; Mn +VII → +IV). **Activation/couplage** : DCC + acide → O-acylisouée ; + SuOH (NHS) → ester activé (14) + DCU ; DMAP catalyse. **Amidation** : amine + ester activé → addition-élimination → amide + SuOH (15 = bipy-(CO–NH–(CH₂)₅–CO₂H)₂).

**RMN ¹H de 15.** δ et multiplicités : CH₂ centraux 1,20–1,65 (12 H, m) ; CH₂–CO₂H 2,22 (4 H, t) ; CH₂–NH 3,30 (4 H, dt) ; H5/H5′ 7,84 (d) ; H3/H3′ 8,79 (s) ; H6/H6′ 8,86 (d) ; NH 8,95 (t) ; CO₂H 12,01 (s). Règle de multiplicité : n voisins équivalents → n+1 raies.

**Complexes de ruthénium.** Ru (Z = 44) : $[\mathrm{Kr}]4d^{7}5s^{1}$ ; Ru(II) : $[\mathrm{Kr}]4d^{6}$ (bas spin, octaédrique). 16 = $[\mathrm{Ru(bpy)_2Cl_2}]$ (neutre, Ru +II) ; 11 = $[\mathrm{Ru(bpy)_3}]^{2+}$ fonctionnalisé, $(\mathrm{PF_6})_2$ (Ru +II, octaédrique). Formation : substitution des Cl⁻ par 15, puis métathèse anionique (NH₄PF₆). Séparation : résine échangeuse de cations (16 neutre à l'eau ; 11²⁺ retenu, élué au NaCl, précipité par PF₆⁻).

## Bilan

**Méthodes à retenir** :

- Cristallographie : comptage des atomes d'une maille (sommets, faces, intérieurs), $d=\frac{m_{\text{maille}}}{V_{\text{maille}}}$, compacité avec sphères dures tangentes ($r=l/2$), maille 2D hexagonale (2 atomes, $\sigma=\frac{4}{3\sqrt{3}l^{2}}$) (Q1–Q6).
- Thermodynamique des réactions gaz/solide : $\Delta_{\mathrm{r}}H^{\circ}$ par les enthalpies de liaison + sublimation, signe de $\Delta_{\mathrm{r}}S^{\circ}$ au bilan de gaz, $\Delta_{\mathrm{r}}G^{\circ}<0$ à haute T (Q7) ; lecture de spectres Raman (D/G/2D) et de diagrammes d'Arrhenius (Q8–Q10) ; diagrammes de phase pour le mécanisme de croissance (Q11).
- Cinétique de surface : équilibres rapides, QSSA, bilan des sites, $\tau^{*}\approx1$, renormalisation $(1-\tau_{\mathrm{g}})$, inhibition par O₂ : $\tau_{\mathrm{g}}(t)=1-e^{-kt}$ (Q12–Q14).
- Accumulateur Li-ion : demi-équations et signes (graphite = −, CoO₂/LiCoO₂ = +, Co +IV→+III), capacité $Q=\frac{n\mathcal{F}}{3600M}\approx386$ A·h·kg⁻¹ pour le graphite, SOC, énergie massique ≈ 134 Wh·kg⁻¹, rendement de charge ≈ 89 % (Q15–Q22). Polymères : thermoplastique vs thermodurcissable, motif et tacticité du PP, effet des NFG (module ↑, résistance ↑, allongement ↓) (Q23–Q27).
- Diels-Alder : contrôle orbitalaire (HOMO/LUMO), endo/exo, graphène diène et diénophile, réactivité de l'énol, mécanismes (énolate, rétro-DA, aldol double, NaBH₄, pinacol, SnCl₂/HCl) (Q28–Q40).
- Synthèse et coordination : n.o. (CH₃ −III → CO₂H +III), DCC/SuOH (ester activé), amidation, RMN ¹H (attribution complète de 15), Ru ($[\mathrm{Kr}]4d^{7}5s^{1}$, Ru²⁺ $4d^{6}$), complexes octaédriques +II, substitution + métathèse anionique, séparation sur résine échangeuse de cations (Q41–Q48).

**Pré-requis à revoir** : cristallographie (maille hexagonale, compacité) ; thermochimie (enthalpies de liaison, critère d'évolution) ; cinétique chimique (QSSA, adsorption) ; électrochimie (accumulateurs, capacité, rendement) ; OM frontaliers et mécanismes organiques ; RMN ¹H ; chimie de coordination (n.o., géométrie, échange d'ions).

**Questions classiques transposables** : Q2/Q6 (maille, densité, compacité), Q7 (ΔrH° par les liaisons), Q12–Q14 (QSSA + inhibition), Q16–Q21 (batterie : demi-équations, capacité 386 A·h·kg⁻¹, SOC, rendement), Q29/Q31 (endo, diène riche), Q33/Q37 (énolate, pinacol), Q41 (n.o.), Q44 (RMN), Q47–Q48 (n.o. Ru, métathèse, résine échangeuse).

**Limites** : les questions appuyées sur des figures/schémas non OCRisés (figures 1–11, schémas 1–8, courbe SOC du document 2, diagrammes d'Arrhenius, annexes graphiques, structures des composés 3, 4, 6, 7, 8, 10, 13–16) ont été traitées par la méthode et les valeurs déductibles du texte ; les lectures graphiques et les structures exactes sont signalées dans la revue.
