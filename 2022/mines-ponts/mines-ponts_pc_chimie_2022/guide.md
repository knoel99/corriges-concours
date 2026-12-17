# Mines-Ponts PC — Chimie 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/5935c2468ce53cee6b6783d1a2207da560c93be5#diff-2280df838ccd4eab36cc9e2500ae30acd1e470ecec424bcd4ebaaad47e877dce) |

## Présentation du sujet

Épreuve de Chimie du concours Mines-Ponts, filière PC, session 2022 : **4 heures, calculatrice et tout dispositif électronique interdits**, énoncé de 19 pages avec annexes (pages 17–19). Le sujet, « Le Graphène », propose d'explorer quelques propriétés et applications du graphène à travers **cinq parties indépendantes et 48 questions** :

- **Partie 1 — Structures cristallographiques du carbone (Q1–Q6)** : cristallographie (maille, densité, compacité du graphite ; maille 2D et densité surfacique du graphène) et conductivité (orbitales $\pi$) ;
- **Partie 2 — Production du graphène par CVD (Q7–Q14)** : thermodynamique de la décomposition du méthane (enthalpies de liaison), spectres Raman (bandes D, G, 2D), nucléation et croissance (diagrammes d'Arrhenius), mécanismes sur Cu et Ni (diagrammes de phase), puis cinétique d'adsorption avec état quasi stationnaire (Q12–Q14) ;
- **Partie 3 — Applications du graphène (Q15–Q27)** : batterie Li-ion (insertion dans le graphite, couples LiC₆/C et CoO₂/LiCoO₂, capacité, SOC, rendement de charge) et nanocomposites polymères (PP-NFG) ;
- **Partie 4 — Exfoliation du graphite par Diels-Alder (Q28–Q40)** : chimie organique mécanistique (orbitales frontalières, endo/exo, céto-énol, mécanismes de condensation, réductions) ;
- **Partie 5 — Post-fonctionnalisation des adduits de graphène (Q41–Q48)** : oxydation, couplage peptidique (DCC/SuOH), RMN ¹H, complexe de ruthénium (n.o., géométrie, échange d'ions).

**Difficulté et gestion du temps** : 4 h pour 48 questions (~5 min/question en moyenne). Les parties 1, 3 et 5 sont très abordables (calculs directs, cours classiques) ; la partie 2 (cinétique Q12–Q14) et la partie 4 (mécanismes) demandent plus de temps. **Questions à ne pas manquer** : Q2, Q6, Q7, Q16–Q21 (batterie), Q41, Q44–Q48. Les mécanismes (Q33–Q35, Q37, Q43) se préparent au brouillon avec des flèches propres.

## Partie 1 — Structures cristallographiques du carbone

Cette partie est de la cristallographie classique appliquée au carbone. Chaque atome compte pour l'inverse du nombre de mailles qui se le partagent. La compacité vaut $\mathcal{C}=V_{\text{atomes}}/V_{\text{maille}}$ dans le modèle des sphères dures tangentes. La densité du graphite est le rapport de sa masse volumique à celle de l'eau. Dans le graphène, chaque carbone forme trois liaisons $\sigma$ et contribue au système $\pi$ délocalisé.

### Q1
> [!INDICATION]
> Repérer les deux faces en losange de la maille en gras et le plan intermédiaire. Distinguer les atomes des sommets, des arêtes, des faces et de l'intérieur.

> [!INDICATION]
> Pour la coordinence, chercher les plus proches voisins dans un feuillet et comparer leur distance à l'espacement entre feuillets.

#### Solution
La maille en gras de la figure 1 est un prisme à base losange. On compte 8 atomes aux sommets, 4 au milieu des arêtes verticales, 2 à l'intérieur des faces de type A et 1 à l'intérieur de la maille dans le plan B. La population est donc de **4 atomes de carbone**.

$$8\times\frac18+4\times\frac14+2\times\frac12+1=4$$

La **coordinence vaut 3** : chaque atome a trois voisins à $l_{\mathrm{C-C}}=0{,}14$ nm dans le plan ; les atomes des plans voisins (distance $d=0{,}34$ nm) ne sont pas liés chimiquement.

> [!METHODE]
> Pour compter les atomes d'une maille : sommet → inverse du nombre de mailles partageant ce sommet ; atome intérieur → 1. Ne pas confondre coordinence chimique (liaisons) et nombre de proches voisins au sens large.

### Q2
> [!INDICATION]
> Deux liaisons C–C issues du même atome forment un angle de $120^\circ$. Quelle distance sépare leurs deux autres extrémités ? La hauteur de la maille couvre deux intervalles entre feuillets.

> [!INDICATION]
> Rapporter la masse volumique du graphite à celle de l'eau. Pour la compacité, repérer les contacts entre sphères dans chaque feuillet.

#### Solution
Notons $h=0{,}34\ \mathrm{nm}$ l'espacement des feuillets (noté $d$ en annexe 2), pour réserver $d$ à la densité. Deux liaisons C–C à $120^\circ$ donnent $a=2l_{\mathrm{C-C}}\sin 60^\circ=\sqrt{3}\,l_{\mathrm{C-C}}$.

La maille a pour volume $V=\frac{\sqrt{3}}{2}a^{2}c=\frac{3\sqrt{3}}{2}l_{\mathrm{C-C}}^{2}c$ (hauteur $c=2h=0{,}68$ nm, deux plans par maille en empilement AB).

L'annexe 2 comporte une coquille. Le carbone a pour numéro atomique $Z=6$ et on prend $M_{\mathrm C}=12\ \mathrm{g\cdot mol^{-1}}$. La masse de la maille vaut $m=\frac{4M_{\mathrm{C}}}{\mathcal{N}_{\mathrm{A}}}$. On obtient, avec $\sqrt{3}\simeq 7/4$,

$$\rho=\frac{m}{V}$$

$$\rho=\frac{8M_{\mathrm{C}}}{3\sqrt{3}\,\mathcal{N}_{\mathrm{A}}\,l_{\mathrm{C-C}}^{2}\,c}$$

$$\rho\simeq\frac{8\times12\times10^{-3}}{3\times1{,}75\times6\times10^{23}\times(0{,}14\times10^{-9})^{2}\times0{,}68\times10^{-9}}\ \mathrm{kg\cdot m^{-3}}$$

$$\rho\simeq2{,}3\times10^{3}\ \mathrm{kg\cdot m^{-3}}$$

$$\boxed{d=\frac{\rho}{\rho_{\text{eau}}}\simeq2{,}3}$$

Compacité :

$$\mathcal{C}=\frac{4\times\frac{4}{3}\pi(l_{\mathrm{C-C}}/2)^{3}}{V}$$

$$\boxed{\mathcal{C}=\frac{4\pi\,l_{\mathrm{C-C}}}{9\sqrt{3}\,c}}$$

$$\mathcal{C}\approx\frac{4\times3\times0{,}14}{9\times1{,}75\times0{,}68}$$

$$\boxed{\mathcal{C}\approx0{,}16}$$

> [!PIEGE]
> Ne pas oublier que la maille du graphite contient deux plans ($c=2h$), et que les atomes sont modélisés tangents dans le plan : r = l/2, pas l.

### Q3
> [!INDICATION]
> Où se trouve le quatrième électron de valence de chaque carbone ? Identifier les orbitales qui peuvent se recouvrir de proche en proche.

#### Solution
Chaque carbone engage trois électrons de valence dans les trois liaisons $\sigma$ du plan. Le quatrième électron occupe une orbitale $p_z$ perpendiculaire au plan. Les $p_z$ forment un système $\pi$ délocalisé sur tout le feuillet. Les électrons délocalisés peuvent se déplacer sous l'effet d'un champ électrique. **Le graphite conduit le courant dans le plan** et beaucoup moins bien dans la direction perpendiculaire, car le recouvrement entre feuillets est faible.

> [!METHODE]
> Pour expliquer l'anisotropie de la conduction, comparer les recouvrements des orbitales dans le plan et d'un plan à l'autre.

### Q4
> [!INDICATION]
> Quelle est la nature des liaisons qui assurent la cohésion de la feuille ? Identifier aussi la symétrie du réseau.

#### Solution
Les liaisons C–C assurent la cohésion du graphène. C'est un **cristal covalent bidimensionnel** à réseau de Bravais hexagonal (maille losange d'angle 120°, deux atomes par maille).

### Q5
> [!INDICATION]
> Dans le losange, compter les atomes (sommets + atome intérieur). Coordinence du réseau en nid d'abeilles. Position du second atome de la base : à quelle distance du premier, et en quelles coordonnées réduites ?

#### Solution
La maille contient **2 atomes** ($4\times\frac{1}{4}=1$ aux sommets + 1 intérieur). **Coordinence 3**.

Prenons pour origine le sommet supérieur gauche du losange de la figure 2. Les vecteurs de base $\vec a_1$ et $\vec a_2$ vont respectivement vers les sommets inférieur gauche et supérieur droit. Ils forment un angle de $120^\circ$. L'atome intérieur est au centre du triangle de ses trois voisins (les deux sommets supérieurs et le sommet inférieur droit). Sa position est donc $(\vec a_1+2\vec a_2)/3$. Les coordonnées réduites du motif sont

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

$$\sigma\simeq\frac{4}{3\times1{,}75\times(0{,}14\times10^{-9})^{2}}\ \mathrm{m^{-2}}$$

$$\boxed{\sigma\approx3{,}9\times10^{19}\ \mathrm{atomes\cdot m^{-2}}}$$

#### Compléments de cours — Partie 1 (cristallographie du carbone)

**Maille du graphite.** Paramètres $a=\sqrt{3}l_{\mathrm{C-C}}\approx0{,}24$ nm et $c=2h=0{,}68$ nm. Le prisme à base losange contient quatre atomes, pour un volume $V=\frac{3\sqrt{3}}{2}l_{\mathrm{C-C}}^{2}c$. La densité vaut environ 2,3. La faible compacité $\mathcal{C}\approx0{,}16$ traduit la structure ouverte des feuillets et leur espacement.

**Graphène 2D.** Réseau de Bravais hexagonal, maille losange (2 atomes), densité surfacique $\sigma=\frac{4}{3\sqrt{3}l^{2}}\approx3{,}9\times10^{19}$ m⁻². Chaque atome a 3 voisins ; le quatrième électron ($p_z$) forme le système $\pi$ délocalisé, responsable de la conduction dans le plan.

## Partie 2 — Production du graphène par CVD

Cette partie enchaîne thermodynamique (Q7), lecture de spectres et de diagrammes (Q8–Q11) et cinétique de surface (Q12–Q14). **Rappels de cours** : enthalpie de réaction par les enthalpies de liaison, $\Delta_{\mathrm{r}}H^{\circ}=\sum D_{\text{rompues}}-\sum D_{\text{formées}}$ (avec sublimation pour le carbone solide) ; l'évolution dans le sens direct est favorisée lorsque $Q_{\mathrm r}<K^\circ$. Spectroscopie Raman du graphène : bande D (~1350 cm⁻¹, défauts), bande G (~1600 cm⁻¹), bande 2D (~2700 cm⁻¹) ; $I_{\mathrm{G}}/I_{\mathrm{2D}}<1$ → monocouche, $I_{\mathrm{D}}/I_{\mathrm{G}}$ → densité de défauts. Cinétique : équilibre rapide (loi d'action de masse, $K=\frac{\tau_{X^{*}}}{P_X\tau^{*}}$), état quasi stationnaire ($\frac{d\tau_X}{dt}\approx0$), bilan des sites sur la fraction de cuivre encore exposée.

### Q7
> [!INDICATION]
> Écrire le bilan $\mathrm{CH_4(g)\to C_{\text{graphène}}+2H_2(g)}$ et calculer $\Delta_{\mathrm{r}}H^{\circ}$ avec les 4 liaisons C–H rompues, les 2 liaisons H–H formées et la sublimation du carbone.

> [!INDICATION]
> Repérer le premier spectre où apparaissent les deux bandes caractéristiques. Quel est l'effet de la température sur la constante d'équilibre d'une réaction endothermique ?

#### Solution
$$\Delta_{\mathrm{r}}H^{\circ}=4D_{\mathrm{C-H}}-2D_{\mathrm{H-H}}-\Delta_{\mathrm{sub}}H^{\circ}(\mathrm{C})$$

$$\Delta_{\mathrm{r}}H^{\circ}=4\times410-2\times430-720=+60\ \mathrm{kJ\cdot mol^{-1}}$$

La réaction est **endothermique**. D'après la loi de van 't Hoff, $d\ln K^\circ/dT=\Delta_{\mathrm r}H^\circ/(RT^2)>0$ dans l'approximation où l'enthalpie de réaction est constante. Une température élevée favorise donc le dépôt.

Sur la figure 3, les spectres restent plats de 600 à 800 °C. Les bandes G et 2D deviennent visibles ensemble à **850 °C**, première température testée où l'on détecte le graphène.

> [!METHODE]
> L'enthalpie renseigne sur le sens de variation de la constante d'équilibre. Le seuil observé se lit sur les spectres et dépend des conditions de l'expérience.

### Q8
> [!INDICATION]
> Sur la figure 3 (droite), suivre $I_{\mathrm{D}}/I_{\mathrm{G}}$ (défauts) et $I_{\mathrm{G}}/I_{\mathrm{2D}}$ (nombre de couches) en fonction de T : quelle température donne le moins de défauts et la monocouche ?

> [!INDICATION]
> Comment la température agit-elle sur la mobilité des espèces adsorbées à la surface du cuivre ?

#### Solution
C'est à **1000 °C** que la qualité est la meilleure : $I_{\mathrm{D}}/I_{\mathrm{G}}$ minimal (peu de défauts) et $I_{\mathrm{G}}/I_{\mathrm{2D}}<1$ (monocouche). À haute température, les espèces carbonées adsorbées diffusent plus rapidement. Elles peuvent ainsi rejoindre les grains existants et occuper des sites qui resteraient vacants, ce qui limite les défauts.

### Q9
> [!INDICATION]
> Pour discuter le dépôt, écrire le quotient de réaction à pression de dihydrogène fixée. Pour la qualité, comparer les deux rapports d'intensités du document 1 sur la figure 4.

> [!INDICATION]
> Quand l'apport de carbone est rapide, les atomes adsorbés ont-ils le temps de se réorganiser ?

#### Solution
À température et pression de dihydrogène fixées, le quotient de la réaction de dépôt vaut

$$Q_{\mathrm r}=\frac{P_{\mathrm{H_2}}^2}{P_{\mathrm{CH_4}}P^\circ}.$$

Une **forte concentration en méthane** abaisse ce quotient et favorise donc le dépôt de carbone.

La **meilleure qualité** est obtenue à **41 ppm**. De 41 à 819 ppm, $I_{\mathrm D}/I_{\mathrm G}$ augmente et $I_{\mathrm G}/I_{\mathrm{2D}}$ augmente tout en restant inférieur à 1 (figure 4). Le dépôt reste essentiellement monocouche, avec davantage de défauts. Un apport plus lent de carbone laisse plus de temps aux espèces adsorbées pour diffuser et s'ordonner.

> [!PIEGE]
> Les rapports Raman renseignent sur les défauts et le nombre de couches. Ils ne mesurent ni la vitesse de croissance ni le rendement de la synthèse.

### Q10
> [!INDICATION]
> Lire la figure 5 : sens de variation de la densité de nucléation et de la taille des grains avec T (abscisse $1/T$) et avec $P_{\mathrm{H_2}}/P_{\mathrm{CH_4}}$ (50 ou 1800).

> [!INDICATION]
> À température fixée, comparer la position des points ronds et des carrés sur chacun des deux graphes.

#### Solution
À rapport de pressions fixé, la densité de nucléation **diminue** et la taille des grains **augmente** quand $T$ augmente (vers la gauche sur les figures 5c et 5d). À température donnée, les points ronds (rapport 50) sont sous les carrés (1800) pour la densité et au-dessus pour la taille.

Les meilleures conditions étudiées sont donc

$$\boxed{P_{\mathrm{H_2}}/P_{\mathrm{CH_4}}=50}$$

$$\boxed{T\simeq 1\,060\ ^\circ\mathrm C}$$

On lit alors environ $3\times10^2\ \mathrm{mm^{-2}}$ pour la densité et $100\ \mathrm{\mu m}$ pour la taille des grains.

### Q11
> [!INDICATION]
> Comparer les échelles de pourcentage atomique de carbone de l'annexe 5. Comment varie la limite de solubilité dans le nickel au refroidissement ?

> [!INDICATION]
> Associer chaque métal au mécanisme de la figure 6 selon que le carbone migre en surface ou diffuse dans le métal.

#### Solution
**Cuivre.** Vers 1 000 °C, la solubilité du carbone dans le cuivre solide n'est que de quelques centièmes de pour cent atomique (annexe 5). On peut la négliger. Le carbone issu de la décomposition du méthane reste adsorbé et migre à la surface du cuivre pour former le graphène, selon le mécanisme **(a)** de la figure 6.

**Nickel.** À la même température, la solubilité du carbone dans le nickel est de l'ordre du pour cent atomique. Le carbone peut se dissoudre et diffuser dans le métal. Au refroidissement, la solubilité diminue et l'excédent de carbone peut précipiter en surface, selon le mécanisme **(b)**.

> [!METHODE]
> Lire la composition du solide à la frontière entre la solution solide et le domaine à deux phases. Comparer cette composition à chaud et à froid.

### Q12
> [!INDICATION]
> Appliquer la loi d'action de masse aux équilibres (1) et (2), puis l'approximation des états quasi stationnaires à $\mathrm{O^*}$ et à $\mathrm{CH}_y^*$. Combien d'atomes d'oxygène fournit l'étape (3) ?

> [!INDICATION]
> Raisonner sur les sites du cuivre encore accessible. Quelle fraction de la surface totale cela représente-t-il pour l'étape (5) ?

#### Solution
On rapporte les fractions de sites libres et occupés par les adsorbats au **cuivre encore découvert**. Sur cette surface, $\tau^*+\sum_X\tau_{X^*}=1$. Le méthane est dilué, le dioxygène est à l'état de traces et les intermédiaires sont rapidement consommés. On suppose donc les recouvrements faibles, d'où $\tau^*\simeq1$.

En omettant $P^\circ$ comme dans l'énoncé, les équilibres rapides donnent

$$
\begin{aligned}
\tau_{\mathrm{CH_4^*}}&=K_1P_{\mathrm{CH_4}}\tau^*,\\
\tau_{\mathrm{O_2^*}}&=K_2P_{\mathrm{O_2}}\tau^*.
\end{aligned}
$$

Pour $\mathrm{O^*}$, l'état quasi stationnaire donne $2v_3=v_6+v_7$, soit

$$2k_3\tau_{\mathrm{O_2^*}}\tau^*=(k_6\tau_{\mathrm{CH}_y^*}+k_7P_{\mathrm{H_2}})\tau_{\mathrm{O^*}}.$$

Avec $k_6\ll k_7$ et du dihydrogène en excès, on néglige $k_6\tau_{\mathrm{CH}_y^*}$ devant $k_7P_{\mathrm{H_2}}$ dans ce bilan. Il vient

$$\tau_{\mathrm{O^*}}\simeq\frac{2k_3K_2P_{\mathrm{O_2}}}{k_7P_{\mathrm{H_2}}}.$$

Pour $\mathrm{CH}_y^*$, l'état quasi stationnaire donne $v_4=v_5+v_6$, soit

$$k_4\tau_{\mathrm{CH_4^*}}(\tau^*)^n=(k_5+k_6\tau_{\mathrm{O^*}})\tau_{\mathrm{CH}_y^*}.$$

Seule la fraction $1-\tau_{\mathrm{gr}}$ de la surface totale contribue à la croissance. En remplaçant les recouvrements dans $d\tau_{\mathrm{gr}}/dt=k_5\tau_{\mathrm{CH}_y^*}(1-\tau_{\mathrm{gr}})$, on obtient

$$\boxed{\frac{d\tau_{\mathrm{gr}}}{dt}=\frac{K_1k_4P_{\mathrm{CH_4}}(1-\tau_{\mathrm{gr}})}{1+k_{\mathrm{inhib}}P_{\mathrm{O_2}}/P_{\mathrm{H_2}}}}$$

$$\boxed{k_{\mathrm{inhib}}=\frac{2k_3k_6K_2}{k_5k_7}}$$

> [!METHODE]
> L'étape (6) peut être négligeable devant (7) pour la consommation de $\mathrm{O^*}$ tout en concurrençant (5) pour la consommation de $\mathrm{CH}_y^*$.

> [!PIEGE]
> Appliquer une seule fois le facteur $1-\tau_{\mathrm{gr}}$ pour passer de la vitesse locale à la vitesse rapportée à la surface totale.

### Q13
> [!INDICATION]
> L'équation obtenue est du type $\frac{d\tau_{\mathrm{gr}}}{dt}=k(1-\tau_{\mathrm{gr}})$ : primitive avec la condition initiale $\tau_{\mathrm{gr}}(0)=0$.

#### Solution
Avec $k=\frac{K_1k_4P_{\mathrm{CH_4}}}{1+k_{\mathrm{inhib}}P_{\mathrm{O_2}}/P_{\mathrm{H_2}}}$ et $\tau_{\mathrm{gr}}(0)=0$, l'intégration à pressions constantes donne $\ln(1-\tau_{\mathrm{gr}})=-kt$, soit

$$\boxed{\tau_{\mathrm{gr}}(t)=1-e^{-kt}}$$

La fraction non recouverte décroît exponentiellement vers zéro. La couverture tend vers 1.

### Q14
> [!INDICATION]
> Exprimer le temps nécessaire pour atteindre une couverture $\tau_{\mathrm{gr}}$ donnée en fonction de $k$ ; que devient $k$ quand $P_{\mathrm{O_2}}$ (impuretés) augmente ?

#### Solution
La couverture exacte de 1 n'est atteinte qu'asymptotiquement. Fixons une couverture pratique $1-\varepsilon$, avec $0<\varepsilon\ll1$. D'après la Q13,

$$t_\varepsilon=\frac{\ln(1/\varepsilon)}{K_1k_4P_{\mathrm{CH_4}}}\left(1+k_{\mathrm{inhib}}\frac{P_{\mathrm{O_2}}}{P_{\mathrm{H_2}}}\right).$$

À température et pressions de méthane et de dihydrogène fixées, **le temps nécessaire augmente avec la pression de dioxygène**. L'oxygène consomme une partie de $\mathrm{CH}_y^*$ en formant du CO (étape 6) au détriment de la croissance.

#### Compléments de cours — Partie 2 (CVD et cinétique de surface)

**Thermodynamique de la décomposition du méthane.** $\mathrm{CH_4(g)\to C_{\text{graphène}}+2H_2(g)}$ : $\Delta_{\mathrm{r}}H^{\circ}=4D_{\mathrm{C-H}}-2D_{\mathrm{H-H}}-\Delta_{\mathrm{sub}}H^{\circ}=+60$ kJ·mol⁻¹ (endothermique). Une élévation de température favorise la formation de graphène. Les premières bandes caractéristiques apparaissent à 850 °C et la qualité est optimale vers 1 000 °C sur la figure 3.

**Raman du graphène.** Bandes D (défauts, ~1350 cm⁻¹), G (~1600 cm⁻¹) et 2D (~2700 cm⁻¹) ; $I_{\mathrm{G}}/I_{\mathrm{2D}}<1$ → monocouche ; $I_{\mathrm{D}}/I_{\mathrm{G}}$ → densité de défauts. La figure 4 donne la meilleure qualité à 41 ppm de méthane. Sur la figure 5, les grains les plus grands et la nucléation la plus faible s'observent à haute température pour un rapport de pressions de 50.

**Mécanismes de croissance.** Le carbone migre à la surface du cuivre, qui en dissout très peu. Il peut se dissoudre dans le nickel et précipiter en surface au refroidissement.

**Cinétique d'adsorption (figure 7).** Les équilibres rapides (1) et (2) et les états quasi stationnaires de $\mathrm{O^*}$ et de $\mathrm{CH}_y^*$ donnent la vitesse sur le cuivre découvert. La multiplication par $1-\tau_{\mathrm{gr}}$ conduit à une loi de croissance exponentielle. Le facteur d'inhibition $1+k_{\mathrm{inhib}}P_{\mathrm{O_2}}/P_{\mathrm{H_2}}$ augmente avec la teneur en impuretés oxydantes.

## Partie 3 — Quelques exemples d'applications du graphène

Cette partie applique l'électrochimie des accumulateurs (Q15–Q22) et la chimie des polymères (Q23–Q27). **Rappels de cours** : dans un accumulateur en décharge, l'anode (−) est le siège de l'oxydation et la cathode (+) de la réduction ; en charge, les rôles sont inversés (l'électrode négative devient la cathode). Capacité massique $Q=\frac{n\mathcal{F}}{3600M}$ (A·h·kg⁻¹). SOC = énergie emmagasinée/énergie maximale × 100. Thermoplastique (ramollit à chaud, réversible) et thermodurcissable (réticulé, irréversible).

### Q15
> [!INDICATION]
> Comparer la taille de l'ion lithium à l'espace disponible entre feuillets en utilisant le modèle de sphères de la Q2.

> [!INDICATION]
> Comment la charge de chaque ion lithium inséré est-elle compensée ?

#### Solution
Les faibles interactions de van der Waals entre feuillets permettent leur écartement. Dans le modèle des sphères de la Q2, l'espace libre entre les deux plans tangents aux atomes de feuillets successifs a pour épaisseur $h-l_{\mathrm{C-C}}=0{,}34-0{,}14=0{,}20\ \mathrm{nm}$. Le diamètre d'un ion lithium est $2r_{\mathrm{Li^+}}=0{,}16\ \mathrm{nm}$. Les ions peuvent donc **s'intercaler** entre les feuillets sans rompre les liaisons covalentes du réseau. Le graphite conducteur reçoit un électron par ion $\mathrm{Li^+}$ inséré. Les électrons délocalisés dans les feuillets compensent la charge des ions, ce qui donne **LiC₆** à pleine charge.

### Q16
> [!INDICATION]
> Écrire l'insertion de Li⁺ dans le graphite en équilibrant les charges. À quel moment le composé LiC₆ se forme-t-il ? Relier le sens du transfert d'électrons au rôle de l'électrode.

#### Solution
Électrode **négative (−)** dans les deux cas. Charge (réduction, cathode pendant la charge) :

$$6\,\mathrm{C(s)}+\mathrm{Li^+}+e^-\rightarrow\mathrm{LiC_6}$$

Décharge (oxydation, anode pendant la décharge) :

$$\mathrm{LiC_6}\rightarrow6\,\mathrm{C(s)}+\mathrm{Li^+}+e^-$$

> [!PIEGE]
> Ne pas confondre signe de l'électrode (toujours − pour le graphite) et rôle cathode/anode (inversé entre charge et décharge).

### Q17
> [!INDICATION]
> Calculer le nombre d'oxydation de Co dans chacun des oxydes, avec O à −II et Li à +I.

> [!INDICATION]
> Suivre le sens du déplacement des ions lithium sur la figure 8 et équilibrer le transfert électronique.

#### Solution
Avec O à $-\mathrm{II}$ et Li à $+\mathrm I$, l'électroneutralité impose au cobalt le nombre d'oxydation $+\mathrm{IV}$ dans $\mathrm{CoO_2}$ et $+\mathrm{III}$ dans $\mathrm{LiCoO_2}$.

C'est bien **le cobalt** qui change de n.o. ($+\mathrm{IV}\to+\mathrm{III}$, réduction lors de la décharge, quand Li⁺ s'insère dans CoO₂). Électrode **positive (+)**. Charge (oxydation) :

$$\mathrm{LiCoO_2}\rightarrow\mathrm{CoO_2}+\mathrm{Li^+}+e^-$$

Décharge (réduction) :

$$\mathrm{CoO_2}+\mathrm{Li^+}+e^-\rightarrow\mathrm{LiCoO_2}$$

### Q18
> [!INDICATION]
> Pour chaque phase, sommer les demi-équations des deux électrodes (les électrons se compensent, ainsi que les Li⁺) : écrire le bilan de charge et celui de décharge.

#### Solution
Charge :

$$6\,\mathrm{C(s)}+\mathrm{LiCoO_2}\rightarrow\mathrm{LiC_6}+\mathrm{CoO_2}$$

Décharge :

$$\mathrm{LiC_6}+\mathrm{CoO_2}\rightarrow6\,\mathrm{C(s)}+\mathrm{LiCoO_2}$$

### Q19
> [!INDICATION]
> Quelle charge transporte une mole d'électrons ? Utiliser la stœchiométrie de la Q16 pour déterminer la masse de graphite correspondante, puis convertir les coulombs en ampères-heures.

#### Solution
Pour une mole de matériau d'insertion de masse molaire $M$ (en $\mathrm{kg\cdot mol^{-1}}$), l'échange de $n$ moles d'électrons correspond à une charge $n\mathcal F$. Comme $1\ \mathrm{A\cdot h}=3\,600\ \mathrm C$, la capacité massique vaut

$$Q=\frac{n\mathcal{F}}{3600\,M}\quad\text{en }\mathrm{A\cdot h\cdot kg^{-1}}.$$

Pour LiC₆, on échange une mole d'électrons pour six moles de carbone. On prend donc $n=1$ et $M=6M_{\mathrm C}=72\times10^{-3}\ \mathrm{kg\cdot mol^{-1}}$.

$$Q=\frac{\mathcal{F}}{6M_{\mathrm{C}}\times3600}$$

$$Q=\frac{10^{5}}{6\times12\times10^{-3}\times3600}$$

$$\boxed{Q\approx386\ \mathrm{A\cdot h\cdot kg^{-1}}}$$

(capacité théorique du graphite).

### Q20
> [!INDICATION]
> Énergie massique = énergie utilisable (41 kWh) / masse (305 kg) ; convertir en Wh·kg⁻¹ (1 kWh·kg⁻¹ = 1000 Wh·kg⁻¹) et comparer à la plage 90–180 Wh·kg⁻¹.

#### Solution
$$e=\frac{41\ \mathrm{kWh}}{305\ \mathrm{kg}}$$

$$e\simeq0{,}134\ \mathrm{kWh\cdot kg^{-1}}$$

$$\boxed{e\approx134\ \mathrm{Wh\cdot kg^{-1}}}$$

**Commentaire** : la valeur appartient bien à la plage 90–180 Wh·kg⁻¹ des batteries Li-ion : cohérent.

### Q21
> [!INDICATION]
> Le SOC est proportionnel à l'énergie emmagasinée. Quelle fraction de l'énergie utilisable la batterie gagne-t-elle ?

> [!INDICATION]
> Lire séparément les instants correspondant aux deux valeurs du SOC, puis utiliser la puissance de la borne pour calculer l'énergie fournie pendant cet intervalle.

#### Solution
Le SOC est proportionnel à l'énergie emmagasinée. Pour passer de 20 % à 80 %, la batterie stocke

$$\Delta E=(0{,}80-0{,}20)\times41\ \mathrm{kWh}$$

$$\boxed{\Delta E=24{,}6\ \mathrm{kWh}}$$

Sur la courbe du document 2, on lit $t_{20}\simeq1{,}4\ \mathrm h$ et $t_{80}\simeq5{,}5\ \mathrm h$, soit $\Delta t\simeq4{,}1\ \mathrm h$. La borne fournit donc

$$
\begin{aligned}
E_{\text{fournie}}&=P\Delta t\\
&\simeq7{,}40\times4{,}1\ \mathrm{kWh}\\
&\simeq30{,}3\ \mathrm{kWh}.
\end{aligned}
$$

Le rendement est la fraction de cette énergie qui est stockée dans la batterie.

$$\eta=\frac{\Delta E}{E_{\text{fournie}}}\simeq\frac{24{,}6}{30{,}3}$$

$$\boxed{\eta\simeq81\ \%}$$

Environ 19 % de l'énergie fournie est perdue, notamment par effet Joule dans le chargeur et la batterie.

> [!PIEGE]
> La durée de charge se calcule par différence des deux abscisses. À 5 h, la courbe indique seulement 73 % de charge environ.

### Q22
> [!INDICATION]
> Relier la capacité spécifique à la surface qui reste accessible aux ions lithium. Quelle hypothèse permet d'en comparer les pertes relatives ?

#### Solution
La capacité spécifique diminue de $784-635=149\ \mathrm{mA\cdot h\cdot g^{-1}}$ en 100 cycles. Si chaque unité de surface accessible à la lithiation conserve la même capacité, la passivation entraîne la même perte relative de surface active et de capacité. On estime donc la **fraction de surface spécifique perdue** à

$$\boxed{\frac{S_0-S_{100}}{S_0}\simeq\frac{149}{784}\simeq19\ \%}$$

Une valeur absolue en $\mathrm{m^2\cdot g^{-1}}$ nécessiterait de connaître la surface spécifique initiale du composite ou sa capacité par unité de surface active.

### Q23
> [!INDICATION]
> Comparer l'effet de chauffages et refroidissements successifs sur les deux types de polymères. Quel rôle jouent les liaisons covalentes entre chaînes ?

#### Solution
**Thermoplastique** : polymère linéaire ou ramifié qui ramollit au chauffage et durcit au refroidissement de façon **réversible** (transformation physique) : remoulable, recyclable. **Thermodurcissable** : polymère réticulé en réseau tridimensionnel par liaisons covalentes (transformation chimique irréversible au moulage) : infusible, insoluble, non remoulable.

### Q24
> [!INDICATION]
> Que devient la liaison double du propène lors de la polymérisation ? Repérer les substituants de la chaîne carbonée obtenue.

> [!INDICATION]
> Dessiner plusieurs motifs consécutifs avec une chaîne en zigzag dans le plan. Comparer les orientations possibles des groupes méthyle.

#### Solution
Motif : $\mathrm{-CH_2-CH(CH_3)-}$ (poly(1-méthyléthylène)). Tacticités possibles : **isotactique** (CH₃ tous du même côté), **syndiotactique** (alternés), **atactique** (aléatoire).

### Q25
> [!INDICATION]
> Sur la figure 9, lire pour chaque courbe (1 : PP seul → 7 : PP-NFG 3,0) : la pente initiale (module d'Young), le maximum de contrainte (résistance à la traction), la déformation à la rupture (allongement).

#### Solution
Quand la fraction massique de NFG augmente : **module d'Young ↑** (pente initiale plus raide), **résistance à la traction ↑** (contrainte maximale plus élevée), **allongement à la rupture ↓** (rupture à déformation plus faible). Le nanocomposite est plus rigide et plus résistant, mais moins ductile.

### Q26
> [!INDICATION]
> Relier les propriétés de la figure 9 aux sollicitations d'un fil textile, d'un film souple ou d'un emballage rigide.

#### Solution
La **résistance à la traction** accrue pour quelques pour cent de NFG est utile aux fils textiles et aux films d'emballage. Un module d'Young plus élevé améliore la tenue des emballages rigides. Pour les textiles et les films souples, il faut aussi conserver un allongement à la rupture suffisant.

### Q27
> [!INDICATION]
> Quelle faiblesse mécanique du béton un renfort résistant à la traction pourrait-il compenser ?

#### Solution
Intérêt du graphène dans le béton : **renforcement mécanique** (résistance à la compression et à la traction, ténacité, limitation de la propagation des fissures) pour une très faible teneur ; cela pourrait permettre de réduire la quantité de ciment (empreinte CO₂) ; la conductivité électrique du graphène peut aussi servir au suivi de santé des structures (capteurs).

#### Compléments de cours — Partie 3 (batterie Li-ion et polymères)

**Accumulateur Li-ion.** En décharge, l'anode (−) est le graphite lithié, qui s'oxyde selon $\mathrm{LiC_6}\to6\mathrm{C}+\mathrm{Li^+}+e^-$. À la cathode (+), $\mathrm{CoO_2}+\mathrm{Li^+}+e^-\to\mathrm{LiCoO_2}$ (réduction, Co +IV → +III). En charge, les demi-réactions sont inversées. L'électrode négative est alors le siège de la réaction $6\mathrm C+\mathrm{Li^+}+e^-\to\mathrm{LiC_6}$.

La capacité massique $Q=n\mathcal{F}/(3600M)$ vaut environ 386 A·h·kg⁻¹ de graphite avec la valeur approchée de l'annexe 1 et 372 A·h·kg⁻¹ avec $\mathcal F\simeq96\,485\ \mathrm{C\cdot mol^{-1}}$. La batterie du document 2 a une énergie massique de $41\,000/305\simeq134\ \mathrm{Wh\cdot kg^{-1}}$ et un rendement de charge d'environ 81 % entre 20 et 80 % de SOC.

**Insertion dans le graphite.** Espace libre estimé à 0,20 nm > diamètre de Li⁺ (0,16 nm) : intercalation possible sans détruire la structure ; graphite conducteur nécessaire (Li⁺ + e⁻). Perte de capacité irréversible (Wang et coll.) : 784 → 635 mA·h·g⁻¹, soit ≈ 19 % de capacité perdue, attribuée à la passivation de la surface (décomposition de l'électrolyte) — soit environ 19 % de surface spécifique perdue si la capacité est proportionnelle à la surface active.

**Polymères.** Thermoplastique (réversible, remoulable) et thermodurcissable (réticulé, irréversible). Polypropylène = poly(1-méthyléthylène), motif $\mathrm{-CH_2-CH(CH_3)-}$, tacticités iso/syndio/atactique. Nanocomposites PP-NFG : module d'Young et résistance à la traction augmentent, allongement à la rupture diminue quand la fraction de NFG augmente (figure 9).

## Partie 4 — Exfoliation du graphite par fonctionnalisation du graphène selon la réaction de Diels-Alder

Cette partie porte sur les mécanismes en chimie organique. Pour la réaction de Diels-Alder, on étudie le recouvrement des orbitales frontalières des deux partenaires. Pour les transformations de l'anthrone et de ses dérivés, repérer les carbones qui changent de fonction et suivre les déplacements des doublets à travers les systèmes conjugués.

### Q28
> [!INDICATION]
> Quelles orbitales des deux partenaires peuvent interagir ? Examiner à la fois leur écart d'énergie et le recouvrement aux deux extrémités du diène.

#### Solution
La réaction de Diels-Alder est une cycloaddition $[4+2]$ concertée. Sous contrôle cinétique, l'approche favorisée est celle qui stabilise le plus l'état de transition. On parle de **contrôle orbitalaire** lorsque cette stabilisation dépend principalement de l'interaction entre l'orbitale haute occupée (HO) d'un partenaire et la basse vacante (BV) de l'autre. Un faible écart d'énergie et des recouvrements constructifs simultanés aux deux sites de formation des liaisons favorisent cette interaction.

### Q29
> [!INDICATION]
> Comparer les deux écarts HO–BV de l'annexe 6. Disposer les partenaires dans deux plans parallèles en mettant en regard les lobes de même phase aux deux sites réactifs.

> [!INDICATION]
> Conserver les deux contacts et retourner l'acrylate autour de l'axe de sa double liaison. Où se trouve le groupe ester par rapport aux carbones internes du diène ?

#### Solution
D'après l'annexe 6, la HO du cyclopentadiène est à $-9{,}08$ eV et la BV de l'acrylate à $-0{,}01$ eV. Leur écart de **9,07 eV** est inférieur à celui de l'autre couple, $0{,}48-(-11{,}07)=11{,}55$ eV.

On numérote le diène $\mathrm{C_1{=}C_2{-}C_3{=}C_4}$. Les deux plans sont représentés séparément en vue de dessus. Pour les superposer, placer le carbone $\alpha$ de l'acrylate sous C1 et le carbone $\beta$ sous C4.

Les coefficients des lobes en regard peuvent alors être choisis de même signe aux deux contacts. On lit $(-0{,}60\,;\,-0{,}29)$ pour C1 et $\alpha$, puis $(+0{,}60\,;\,+0{,}66)$ pour C4 et $\beta$.

```text
          endo                         exo
     C2 ═ C1                      C2 ═ C1
     │     ╲                      │     ╲
     │      CH₂                   │      CH₂
     │     ╱                      │     ╱
     C3 ═ C4                      C3 ═ C4

  MeO₂C — CαH                          CαH — CO₂Me
          ║                            ║
          CβH₂                         CβH₂
```

- **Endo** — Le groupe $\mathrm{CO_2Me}$ se place sous le système conjugué, vers C2 et C3. Un recouvrement secondaire stabilisant avec le carbonyle est possible. Dans l'adduit, le groupe ester est du côté de la double liaison résiduelle, à l'opposé du pont court CH₂.
- **Exo** — Le groupe $\mathrm{CO_2Me}$ pointe vers l'extérieur du système conjugué. Dans l'adduit, il se trouve du côté du pont court CH₂.

> [!METHODE]
> Repérer d'abord les deux liaisons qui se forment dans les deux approches. La position du substituant par rapport au pont portant la double liaison permet ensuite de distinguer les deux adduits.

### Q30
> [!INDICATION]
> Repérer dans une écriture de Kekulé du graphène les fragments capables de fournir respectivement quatre et deux électrons π. Identifier le partenaire dans chacun des schémas 1 et 2.

#### Solution
Dans une écriture de Kekulé du graphène, on repère dans un hexagone un fragment conjugué $\mathrm{C{=}C{-}C{=}C}$ en conformation s-cis. Il peut fournir quatre électrons $\pi$ et jouer le rôle de **diène** face au TCNE, dont les quatre groupes cyano attracteurs abaissent la BV (schéma 1).

Une liaison $\mathrm{C{=}C}$ du feuillet peut aussi fournir les deux électrons $\pi$ d'un **diénophile** face à un diène riche en électrons comme le 9-hydroxyanthracène, forme énol de l'anthrone (schéma 2).

### Q31
> [!INDICATION]
> Comparer l'anthracène et le 9-hydroxyanthracène. Quel effet le doublet de l'oxygène a-t-il sur l'énergie de la HO du diène ?

#### Solution
Par rapport à l'**anthracène**, le **9-hydroxyanthracène** porte un OH à effet mésomère donneur ($+M$). Il relève l'énergie de la HO du diène. L'écart avec la BV du N-méthylmaléimide diminue, ce qui renforce l'interaction stabilisante à l'état de transition et accélère la réaction.

> [!PIEGE]
> Le facteur $10^4$ donné dans le sujet compare l'anthrone en équilibre avec son énol à l'anthracène. La question porte sur l'effet du groupe OH dans la forme réactive, le 9-hydroxyanthracène.

### Q32
> [!INDICATION]
> Quel tautomère est donneur de liaison hydrogène ? Identifier un site accepteur dans chacun des trois solvants de la figure 11.

#### Solution
L'énol peut donner une **liaison hydrogène** par son groupe OH à l'oxygène du DMF ou à l'azote de la pyridine ou de la triéthylamine. La cétone ne possède pas ce groupe donneur. Cette solvatation préférentielle stabilise donc l'énol dans les trois solvants cités. En solvant apolaire, cet avantage disparaît et la forme cétone prédomine.

### Q33
> [!INDICATION]
> Repérer le groupe CH₂ qui disparaît lors de l'énolisation. Suivre un chemin conjugué entre ce carbone et le carbonyle à travers la jonction avec un cycle latéral.

#### Solution
Dans l'anthrone, le CH₂ en C10 est **opposé** au carbonyle C9 dans le cycle central. On note A et B les deux carbones de jonction d'un même cycle latéral, dans l'ordre C10–A–B–C9.

1. $\mathrm{HO^-}$ prélève un proton de C10. Le doublet de la liaison C10–H reste sur C10 et l'on forme de l'eau.
2. Dans une écriture où A et B sont doublement liés, le doublet de C10 peut former C10=A. Les doublets $\pi$ de A=B et de C9=O se déplacent respectivement vers B–C9 et vers O. On obtient deux formes mésomères du même anion.

$$
\begin{aligned}
&\mathrm{HC_{10}^{-}{-}A{=}B{-}C_9{=}O}\\
\leftrightarrow\ &\mathrm{HC_{10}{=}A{-}B{=}C_9{-}O^-}
\end{aligned}
$$

3. L'oxygène de cet énolate conjugué est protoné par l'eau, ce qui donne le **9-hydroxyanthracène** et régénère $\mathrm{HO^-}$.

> [!METHODE]
> La double flèche de mésomérie relie deux écritures d'un seul intermédiaire. Les deux transferts de proton sont les étapes chimiques du mécanisme.

### Q34
> [!INDICATION]
> Identifier les deux liaisons σ entre les fragments du schéma 2. Vérifier si leurs extrémités permettent de tracer le cycle à six atomes d'une rétro-Diels-Alder.

#### Solution
**Lecture du schéma 2.** Dans le modèle simplifié, les deux liaisons entre fragments aboutissent à des sommets opposés du cycle inférieur. Les deux sommets d'un diénophile qui participent à une Diels-Alder doivent être voisins. Le dessin ne permet donc pas, tel quel, une rétro-Diels-Alder $[4+2]$ en une étape.

Pour la **rétro-Diels-Alder demandée**, on suppose que les deux points d'attache A et B du feuillet sont voisins. Notons $\mathrm{D_1{-}D_2{=}D_3{-}D_4{-}B{-}A}$ le cycle de l'adduit, fermé par A–D1, avec D1 et D4 en C9 et C10 du fragment anthracénique. À chaud, trois doublets se déplacent simultanément.

$$
\begin{aligned}
\sigma(\mathrm{D_1{-}A})&\longrightarrow\pi(\mathrm{A{=}B}),\\
\sigma(\mathrm{B{-}D_4})&\longrightarrow\pi(\mathrm{D_4{=}D_3}),\\
\pi(\mathrm{D_3{=}D_2})&\longrightarrow\pi(\mathrm{D_2{=}D_1}).
\end{aligned}
$$

La cycloréversion restitue le **9-hydroxyanthracène** et rétablit la conjugaison du **graphène**.

Si l'on conserve les attaches opposées du dessin, on repère deux motifs $\mathrm{X{-}Y{=}Z{-}W}$ et $\mathrm{X'{-}Y'{=}Z'{-}W'}$ reliés par X–X′ et W–W′. Une hypothèse de rupture par étapes consiste à rompre la liaison X–X′ par homolyse, puis à délocaliser chaque radical allylique de X vers Z en formant X=Y. La rupture de W–W′ permet alors de former Z=W sur chaque fragment. On retrouve le 9-hydroxyanthracène et le benzène qui modélise le feuillet. Ce bilan formel à huit électrons sort du cadre de la rétro-Diels-Alder annoncée.

### Q35
> [!INDICATION]
> Lequel des deux réactifs du schéma 3 possède des hydrogènes en α d'une cétone ? Identifier l'électrophile et le nucléophile.

> [!INDICATION]
> Après la première addition, repérer le second aldéhyde de la même molécule et chercher comment fermer un cycle à six chaînons. Examiner ensuite les possibilités de crotonisation.

#### Solution
Le phtalaldéhyde **2** n'a pas d'hydrogène en position $\alpha$. C'est la **cyclohexane-1,4-dione** qui fournit l'énolate. Considérons l'un de ses fragments $\mathrm{{-}CO{-}CH_2{-}CH_2{-}CO{-}}$ et un seul équivalent de **2**.

1. $\mathrm{HO^-}$ prélève un proton du premier CH₂. Le carbone nucléophile de l'énolate attaque un des deux groupes CHO de **2**. Le doublet $\pi$ du carbonyle se déplace vers l'oxygène, puis le solvant protone l'alcoolate.
2. La déprotonation du CH₂ voisin, en $\alpha$ du second carbonyle de la dione, donne un autre énolate. Celui-ci attaque le second CHO de la **même** molécule de **2**. Cette aldolisation intramoléculaire ferme un cycle à six atomes. Après protonation, les deux anciens groupes CHO sont devenus des groupes CH(OH).
3. Deux crotonisations basiques ont lieu. Pour chacune, la base arrache le H restant en $\alpha$ de la cétone, puis l'énolate forme une double liaison avec le carbone portant OH en expulsant $\mathrm{HO^-}$. Le nouveau cycle devient aromatique.

Cette double condensation élimine deux molécules d'eau. Sa répétition sur l'autre côté de la dione, avec un second équivalent de **2**, conduit à la dicétone **3**.

> [!PIEGE]
> Un seul équivalent de phtalaldéhyde fournit déjà deux fonctions aldéhyde. Chaque CH₂ de la paire forme une liaison C–C avec un carbone d'aldéhyde différent.

### Q36
> [!INDICATION]
> NaBH₄ est un donneur d'hydrure doux qui réduit les aldéhydes et les cétones en alcools : que deviennent les deux C=O de la dicétone 3 ?

#### Solution
Les deux carbonyles de 3 sont réduits en alcools secondaires : 4 est le **diol** correspondant, avec un groupe CH(OH) en C6 et un autre en C13 du cycle central (deux $\mathrm{C{=}O}\to\mathrm{CH{-}OH}$), sans stéréochimie précisée.

### Q37
> [!INDICATION]
> Repérer les deux alcools sur le cycle central de 4. Après le départ d'eau, délocaliser la charge positive jusqu'au voisinage du carbone qui porte encore OH.

> [!INDICATION]
> Chercher à rétablir la conjugaison sur le cycle central, puis utiliser la tautomérie étudiée à la Q33 en sens inverse.

#### Solution
Dans **4**, les deux groupes CH(OH) sont en positions **1,4** sur le cycle central. On note A et B deux carbones de jonction sur le trajet C13–A–B–C6.

1. La protonation du groupe OH en C13 permet le départ de $\mathrm{H_2O}$. Le carbocation formé est stabilisé par conjugaison.

$$\mathrm{HC_{13}^{+}{-}A{=}B{-}C_6H(OH)\ \leftrightarrow\ HC_{13}{=}A{-}B^+{-}C_6H(OH)}$$

2. Une molécule d'eau prélève le proton lié au **carbone C6**. Le doublet de C6–H forme la liaison B=C6, ce qui rétablit le système aromatique et donne le **6-hydroxypentacène**.
3. Lors de la tautomérie acido-catalysée, la liaison C13=A capte un proton en C13. Le doublet de B=C6 forme A=B et un doublet de l'oxygène forme C6=O. La déprotonation de l'oxonium régénère le catalyseur acide et donne la **pentacen-6(13H)-one (1)**, avec C6=O et CH₂ en C13.

### Q38
> [!INDICATION]
> Comparer les substituants de 3 et de 5. Quel effet les doublets des oxygènes phénoliques peuvent-ils exercer sur l'électrophilie des carbonyles ?

#### Solution
La quinone **5** porte deux groupes phénoliques donneurs par mésomérie ($+M$). Par conjugaison, chacun peut enrichir en électrons l'un des carbonyles, ce qui rend son carbone **moins électrophile** et défavorise l'addition nucléophile d'un hydrure de $\mathrm{BH_4^-}$. De plus, les protons acides des phénols peuvent consommer une partie des hydrures avec dégagement de dihydrogène.

### Q39
> [!INDICATION]
> Comparer chaque carbonyle de 5 au groupe correspondant dans l'intermédiaire entre crochets du schéma 4. Compter les hydrogènes gagnés sur le carbone et sur l'oxygène.

> [!INDICATION]
> Équilibrer les deux demi-équations en milieu acide. Quelle petite molécule est éliminée lors du passage du diol à 6 ?

#### Solution
Chaque transformation $\mathrm{C{=}O}\to\mathrm{CH(OH)}$ consomme deux protons et deux électrons. Pour les deux carbonyles, en notant D le diol entre crochets du schéma 4, les demi-équations sont

$$
\begin{aligned}
\mathbf{5}+4\,\mathrm{H^+}+4\,e^-&\longrightarrow\mathrm D,\\
\mathrm{Sn^{2+}}&\longrightarrow\mathrm{Sn^{4+}}+2\,e^-.
\end{aligned}
$$

Il faut donc deux équivalents de chlorure d'étain(II).

$$\mathbf{5}+2\,\mathrm{SnCl_2}+4\,\mathrm{HCl}\longrightarrow\mathrm D+2\,\mathrm{SnCl_4}$$

En milieu acide, D donne **6** en perdant une molécule d'eau, comme en Q37. Le bilan global est

$$\boxed{\mathbf{5}+2\,\mathrm{SnCl_2}+4\,\mathrm{HCl}\longrightarrow\mathbf{6}+2\,\mathrm{SnCl_4}+\mathrm{H_2O}}$$

### Q40
> [!INDICATION]
> Identifier les deux nouvelles liaisons de 7 et compter les motifs oxyéthylène de chaque chaîne. Quel dérivé halogéné primaire permettrait de former ces liaisons par substitution ?

#### Solution
Dans le schéma 5, deux nouvelles liaisons éther relient le squelette de **6** à des chaînes terminées chacune par un OH. On propose une **double synthèse de Williamson**. Le réactif **8** peut être le dérivé monobromé du triéthylène glycol

$$\boxed{\mathrm{Br{-}CH_2CH_2{-}O{-}CH_2CH_2{-}O{-}CH_2CH_2{-}OH}}.$$

En présence de $\mathrm{K_2CO_3}$ dans le DMF, les deux fonctions phénol de **6**, plus acides que l'alcool terminal de **8**, sont converties en phénolates. Chacun attaque le carbone primaire porteur du brome d'une molécule de **8** par substitution $\mathrm{S_N2}$ avec départ de $\mathrm{Br^-}$. Deux équivalents de **8** installent ainsi les deux chaînes $\mathrm{Ar{-}O{-}(CH_2CH_2{-}O)_3H}$ de **7**.

#### Compléments de cours — Partie 4 (réaction de Diels-Alder et mécanismes)

**Contrôle orbitalaire.** Comparer les deux écarts HO–BV, puis chercher des recouvrements constructifs aux deux sites de la cycloaddition [4+2]. Un recouvrement secondaire avec le substituant du diénophile peut favoriser l'approche **endo**. La rétro-Diels-Alder est la cycloréversion inverse à six électrons.

**Diènes riches en électrons.** Le groupe OH du 9-hydroxyanthracène élève l'énergie de sa HO, ce qui favorise la réaction avec les diénophiles pauvres en électrons. Le graphène peut engager deux ou quatre électrons de son système conjugué.

**Tautomérie céto-énolique.** Les solvants accepteurs de liaison hydrogène de la figure 11 stabilisent le 9-hydroxyanthracène. En milieu basique, l'anthrone est déprotonée en C10 puis l'anion conjugué est protoné sur l'oxygène.

**Réactions des schémas 3 à 5.** Chaque molécule de **2** subit deux condensations aldoliques avec la dione. La réduction de **3** donne le diol **4**, dont la déshydratation suivie d'une tautomérie donne **1**. Les OH donneurs de **5** diminuent l'électrophilie des carbonyles. Deux ions étain(II) fournissent les quatre électrons de la réduction. Les phénols de **6** permettent de greffer les deux chaînes de **7** par synthèse de Williamson.

## Partie 5 — Post-fonctionnalisation des adduits de graphène

Dernière partie : chimie organique de synthèse (oxydation Q41, activation/couplage Q42–Q43, RMN Q44) et chimie de coordination (complexe de ruthénium Q45–Q48). **Rappels de cours** : pour le nombre d'oxydation du carbone, chaque liaison C–H compte pour −1, chaque liaison simple C–O pour +1 et chaque liaison C–C pour 0. Une augmentation du nombre d'oxydation traduit une oxydation. Le DCC active les fonctions acide carboxylique en vue de la réaction avec le N-hydroxysuccinimide. Pour l'analyse RMN, croiser les déplacements chimiques, les intégrations et les couplages. Pour les complexes, distinguer charge globale, nombre d'oxydation du métal et coordinence.

### Q41
> [!INDICATION]
> Attribuer les doublets de liaison à l'atome le plus électronégatif. Comparer les trois liaisons C–H initiales avec les liaisons carbone–oxygène du groupe carboxyle.

#### Solution
Les trois liaisons C–H du méthyle donnent au carbone un nombre d'oxydation de $-\mathrm{III}$. Dans le groupe carboxyle, la liaison C–O et la double liaison C=O lui donnent $+\mathrm{III}$. La liaison au cycle ne contribue pas.

$$\boxed{\Delta(\text{n.o.})=+6\ \text{par carbone modifié}}$$

Il s'agit donc d'une **oxydation**, correspondant à la perte formelle de douze électrons pour les deux méthyles.

### Q42
> [!INDICATION]
> Combien de fonctions faut-il activer sur la molécule 13 ? Examiner l'intermédiaire du schéma 8 pour identifier le groupe qui pourra être remplacé par SuO.

#### Solution
$$\boxed{13+2\,\mathrm{SuOH}+2\,\mathrm{DCC}\xrightarrow{\mathrm{DMAP\ cat.}}14+2\,\mathrm{DCU}}$$

**Intérêt du DCC** : activation *in situ* de l'acide carboxylique par formation d'une **O-acylisourée** (schéma 8), qui rend le carbonyle plus électrophile vis-à-vis de SuOH ; conditions douces, et le DCC est consommé en DCU (dicyclohexylurée), peu soluble et facilement éliminée par filtration. La DMAP catalyse le transfert d'acyle.

### Q43
> [!INDICATION]
> Choisir le site nucléophile de l'acide 6-aminohexanoïque qui donne la liaison observée dans 15. Suivre les charges au cours de l'addition, de l'élimination et du transfert de proton.

#### Solution
Posons $\mathrm{R'=(CH_2)_5CO_2H}$. Chacun des deux esters activés $\mathrm{R{-}CO{-}OSu}$ de **14** subit une **addition-élimination**.

1. Le doublet de l'azote de $\mathrm{H_2N{-}R'}$ attaque le carbone du carbonyle. Le doublet $\pi$ de C=O se déplace sur O et donne l'intermédiaire tétraédrique $\mathrm{R{-}C(O^-)(OSu){-}NH_2^+{-}R'}$.
2. Un doublet de $\mathrm{O^-}$ reforme C=O. La rupture de la liaison C–OSu libère $\mathrm{SuO^-}$, base conjuguée du N-hydroxysuccinimide, et l'amide protoné.
3. Le transfert d'un proton de l'azote à $\mathrm{SuO^-}$ donne l'**amide** $\mathrm{R{-}CO{-}NH{-}R'}$ et SuOH.

$$\mathbf{14}+2\,\mathrm{H_2N(CH_2)_5CO_2H}\longrightarrow\mathbf{15}+2\,\mathrm{SuOH}$$

> [!METHODE]
> Vérifier la charge de l'azote après chaque étape. L'azote porte quatre liaisons après l'addition et retrouve trois liaisons dans l'amide neutre.

### Q44
> [!INDICATION]
> Utiliser la symétrie de 15 pour relier les intégrations aux nombres de protons de chaque chaîne. Comparer les déplacements chimiques aux plages de l'annexe 7.

> [!INDICATION]
> Rechercher les constantes de couplage communes à deux signaux. Distinguer les protons aromatiques selon leur proximité avec l'azote et leurs voisins protonés.

#### Solution
Les deux moitiés de **15** sont équivalentes. Pour les couplages vicinaux résolus, un groupe de $n$ protons équivalents voisins donne $n+1$ raies.

$$
\begin{array}{c c c c l}
\text{Signal}&\delta\ (\mathrm{ppm})&\text{Int.}&\text{Mult.}&\text{Protons de 15}\\
\hline
\mathrm{A}&1{,}20\text{–}1{,}65&12\,\mathrm H&\mathrm m&\mathrm{H10,\ H11,\ H12}\\
\mathrm{B}&2{,}22&4\,\mathrm H&\mathrm t&\mathrm{H13}\ (\mathrm{CH_2{-}CO_2H})\\
\mathrm{C}&3{,}30&4\,\mathrm H&\mathrm{dt}&\mathrm{H9}\ (\mathrm{CH_2{-}NH})\\
\mathrm{D}&7{,}84&2\,\mathrm H&\mathrm d&\mathrm{H5,\ H5'}\\
\mathrm{E}&8{,}79&2\,\mathrm H&\mathrm s&\mathrm{H3,\ H3'}\\
\mathrm{F}&8{,}86&2\,\mathrm H&\mathrm d&\mathrm{H6,\ H6'}\\
\mathrm{G}&8{,}95&2\,\mathrm H&\mathrm t&\mathrm{H8}\ (\mathrm{NH})\\
\mathrm{H}&12{,}01&2\,\mathrm H&\mathrm s&\mathrm{H15}\ (\mathrm{CO_2H})
\end{array}
$$

- **A et B.** Les multiplets des CH₂ centraux, couplés aux CH₂ voisins, se superposent. Les H13, déblindés par le carboxyle, forment un triplet par couplage avec les deux H12 ($J=7{,}1$ Hz).
- **C et G.** Le couplage entre H8 et les deux H9 ($J=6{,}3$ Hz) explique le triplet du NH et le dédoublement du signal des H9. Chaque composante de ce doublet est un triplet par couplage avec les deux H10 ($J=7{,}0$ Hz).
- **D, E et F.** H5 et H6 donnent deux doublets de même constante ($J=4{,}6$ Hz). H6, voisin de l'azote, est le plus déblindé. H3 n'a pas de voisin protoné en C2 ou C4 et les couplages à longue distance ne sont pas résolus. Il en va de même pour le second cycle.
- **H.** Le proton acide, très déblindé et échangeable, donne un singulet sans couplage résolu.

Les intégrations totalisent bien **30 protons** (6 aromatiques, 20 sur les CH₂, 2 NH et 2 OH acides).

### Q45
> [!INDICATION]
> Combien reste-t-il d'électrons au-delà du cœur de krypton ? Déduire la charge de l'ion métallique de celle des ligands et des contre-ions. Pour former le cation, vider d'abord la sous-couche $5s$.

#### Solution
Le ruthénium ($Z=44$) possède huit électrons au-delà du cœur de krypton. La règle de Klechkowski fait prévoir $[\mathrm{Kr}]\,4d^6 5s^2$. Le ruthénium fait exception à cette règle. Sa configuration fondamentale est **$[\mathrm{Kr}]\,4d^7 5s^1$**.

Dans **11**, les trois ligands sont neutres et les deux contre-ions $\mathrm{PF_6^-}$ compensent la charge $+2$ du complexe. L'ion ruthénium a perdu l'électron $5s$ et un électron $4d$.

$$\boxed{\mathrm{Ru^{2+}}\colon\ [\mathrm{Kr}]\,4d^{6}}$$

### Q46
> [!INDICATION]
> Combien d'atomes donneurs entourent le ruthénium dans chaque complexe ? Examiner leur disposition sur le schéma 7.

#### Solution
Deux bipyridines bidentées et deux chlorures entourent Ru dans **16**, contre trois bipyridines bidentées dans **11**. Les six sites de coordination représentés au schéma 7 donnent une géométrie **octaédrique** pour 16 ($[\mathrm{Ru(bpy)_2Cl_2}]$) et pour 11 ($[\mathrm{Ru(bpy)_2(bpy-fonct.)}]^{2+}$, trois bipyridines bidentées).

### Q47
> [!INDICATION]
> Distinguer les ions liés directement au ruthénium des contre-ions. Comparer la sphère de coordination avant et après chaque étape du schéma 7.

#### Solution
Dans le complexe neutre **16**, deux ligands chlorure apportent chacun une charge $-1$. Dans le dication **11**, tous les ligands sont neutres. On obtient dans les deux cas

$$\boxed{\text{Ru au n.o. }+\mathrm{II}\ \text{dans 16 et 11}}$$

Étapes : **substitution** des deux chlorures de 16 par la bipyridine fonctionnalisée 15 (EtOH, 100 °C), puis **métathèse anionique** (échange Cl⁻/PF₆⁻ avec $\mathrm{NH_4PF_6}$, précipitation du sel 11).

### Q48
> [!INDICATION]
> Comparer les charges des complexes. Quel ion de la solution de NaCl peut entrer en compétition avec le complexe fixé ? Quel est le rôle de l'hexafluorophosphate ?

#### Solution
Sur la résine échangeuse de **cations**, le complexe **neutre 16** n'est pas retenu (élué à l'eau) ; le complexe **dicationique 11** est fixé (échange avec deux contre-ions monovalents de la résine, par exemple deux H⁺). L'élution par NaCl déplace 11 par action de masse (Na⁺) : il sort sous forme de sel de chlorure (Cl⁻ = contre-ion). L'ajout de $\mathrm{NH_4PF_6}$ apporte les ions $\mathrm{PF_6^-}$. En notant $\mathrm{M^{2+}}$ le dication, le produit ionique $[\mathrm{M^{2+}}][\mathrm{PF_6^-}]^2$ finit par dépasser le produit de solubilité du sel de **11**. Il y a alors **précipitation**.

$$\mathrm{M^{2+}_{(aq)}+2\,{PF_6^-}_{(aq)}\longrightarrow {M(PF_6)_2}_{(s)}}.$$

> [!METHODE]
> Séparation sur résine échangeuse d'ions = jouer sur la charge : espèce neutre éluée à l'eau, cation retenu puis élué par un excès de cations concurrents (action de masse), et précipitation sélective par échange de contre-ion (solubilité).

#### Compléments de cours — Partie 5 (synthèse organique et chimie de coordination)

**Oxydation des méthyles aromatiques.** KMnO₄/H₂O, reflux : $\mathrm{Ar{-}CH_3}\to\mathrm{Ar{-}CO_2H}$ ; n.o. du carbone : −III → +III (Δ = +6, oxydation ; Mn +VII → +IV). **Activation/couplage** : DCC + acide → O-acylisourée ; + SuOH (NHS) → ester activé (14) + DCU ; DMAP catalyse. **Amidation** : amine + ester activé → addition-élimination → amide + SuOH (15 = bipy-(CO–NH–(CH₂)₅–CO₂H)₂).

**RMN ¹H de 15.** δ et multiplicités : CH₂ centraux 1,20–1,65 (12 H, m) ; CH₂–CO₂H 2,22 (4 H, t) ; CH₂–NH 3,30 (4 H, dt) ; H5/H5′ 7,84 (d) ; H3/H3′ 8,79 (s) ; H6/H6′ 8,86 (d) ; NH 8,95 (t) ; CO₂H 12,01 (s). Règle de multiplicité : n voisins équivalents → n+1 raies.

**Complexes de ruthénium.** Ru (Z = 44) : $[\mathrm{Kr}]4d^{7}5s^{1}$ ; Ru(II) : $[\mathrm{Kr}]4d^{6}$ (dans les complexes octaédriques étudiés). 16 = $[\mathrm{Ru(bpy)_2Cl_2}]$ (neutre, Ru +II) ; 11 = $[\mathrm{Ru(bpy)_3}]^{2+}$ fonctionnalisé, $(\mathrm{PF_6})_2$ (Ru +II, octaédrique). Formation : substitution des Cl⁻ par 15, puis métathèse anionique (NH₄PF₆). Séparation : résine échangeuse de cations (16 neutre à l'eau ; 11²⁺ retenu, élué au NaCl, précipité par PF₆⁻).

## Bilan

**Méthodes à retenir** :

- Cristallographie : comptage des atomes d'une maille (sommets, faces, intérieurs), $d=m_{\text{maille}}/(V_{\text{maille}}\rho_{\text{eau}})$, compacité avec sphères dures tangentes ($r=l/2$), maille 2D hexagonale (2 atomes, $\sigma=\frac{4}{3\sqrt{3}l^{2}}$) (Q1–Q6).
- Thermodynamique des réactions gaz/solide : $\Delta_{\mathrm{r}}H^{\circ}$ par les enthalpies de liaison + sublimation, loi de van 't Hoff (Q7) ; lecture de spectres Raman (D/G/2D) et de diagrammes d'Arrhenius (Q8–Q10) ; diagrammes de phase pour le mécanisme de croissance (Q11).
- Cinétique de surface : équilibres rapides, AEQS, bilan des sites, $\tau^{*}\approx1$, renormalisation $(1-\tau_{\mathrm{gr}})$, inhibition par O₂ : $\tau_{\mathrm{gr}}(t)=1-e^{-kt}$ (Q12–Q14).
- Accumulateur Li-ion : demi-équations et signes (graphite = −, CoO₂/LiCoO₂ = +, Co +IV→+III), capacité $Q=\frac{n\mathcal{F}}{3600M}\approx386$ A·h·kg⁻¹ pour le graphite, SOC, énergie massique ≈ 134 Wh·kg⁻¹, rendement de charge ≈ 81 % (Q15–Q22). Polymères : thermoplastique et thermodurcissable, motif et tacticité du PP, effet des NFG (module ↑, résistance ↑, allongement ↓) (Q23–Q27).
- Diels-Alder : contrôle orbitalaire (HO/BV), endo/exo, graphène diène et diénophile, réactivité de l'énol, mécanismes (énolate, rétro-DA, aldol double, NaBH₄, déshydratation du diol 1,4, SnCl₂/HCl, Williamson) (Q28–Q40).
- Synthèse et coordination : n.o. (CH₃ −III → CO₂H +III), DCC/SuOH (ester activé), amidation, RMN ¹H (attribution complète de 15), Ru ($[\mathrm{Kr}]4d^{7}5s^{1}$, Ru²⁺ $4d^{6}$), complexes octaédriques +II, substitution + métathèse anionique, séparation sur résine échangeuse de cations (Q41–Q48).

**Pré-requis à revoir** : cristallographie (maille hexagonale, compacité) ; thermochimie (enthalpies de liaison, critère d'évolution) ; cinétique chimique (AEQS, adsorption) ; électrochimie (accumulateurs, capacité, rendement) ; orbitales frontalières et mécanismes organiques ; RMN ¹H ; chimie de coordination (n.o., géométrie, échange d'ions).

**Questions classiques transposables** : Q2/Q6 (maille, densité, compacité), Q7 (ΔrH° par les liaisons), Q12–Q14 (AEQS + inhibition), Q16–Q21 (batterie : demi-équations, capacité 386 A·h·kg⁻¹, SOC, rendement), Q29/Q31 (endo, diène riche), Q33/Q37 (énolate conjugué, tautomérie), Q41 (n.o.), Q44 (RMN), Q47–Q48 (n.o. Ru, métathèse, résine échangeuse).
