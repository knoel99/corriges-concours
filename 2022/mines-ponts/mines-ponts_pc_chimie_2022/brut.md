# Mines-Ponts PC — Chimie 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Chimie du concours Mines-Ponts, filière PC, session 2022 (durée 4 h, calculatrice et tout dispositif électronique interdits ; énoncé de 19 pages). Le sujet, « Le Graphène », comporte **48 questions** en cinq parties indépendantes :

- **Partie 1 — Structures cristallographiques du carbone** (Q1–Q6) : maille, densité et compacité du graphite, caractère conducteur, maille et densité surfacique du graphène ;
- **Partie 2 — Production du graphène par CVD** (Q7–Q14) : thermodynamique de la décomposition du méthane, spectres Raman, nucléation/croissance, mécanismes Cu vs Ni, cinétique d'adsorption (état quasi stationnaire) ;
- **Partie 3 — Applications du graphène** (Q15–Q27) : batterie Li-ion (électrodes graphite/LiCoO₂, capacité, SOC, rendement de charge), nanocomposites polymères ;
- **Partie 4 — Exfoliation du graphite par réaction de Diels-Alder** (Q28–Q40) : contrôle orbitalaire, approche endo/exo, mécanismes, synthèse d'anthrones polycycliques ;
- **Partie 5 — Post-fonctionnalisation des adduits de graphène** (Q41–Q48) : oxydation, activation DCC, mécanismes, RMN ¹H, complexe de ruthénium (n.o., géométrie, échange d'ions).

Les données figurent en annexes (pages 17–19) : constantes usuelles, données numériques, données thermodynamiques, potentiels standard, diagrammes de phase C–Ni et C–Cu, orbitales frontalières, table RMN.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures et schémas (figures 1 à 11, schémas 1 à 8, annexes graphiques) sont en grande partie illisibles. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée, avec la limite signalée (voir la revue).

## Partie 1 — Structures cristallographiques du carbone

### Q1
#### Solution
La maille hexagonale du graphite (représentée en gras sur la figure 1, empilement AB des plans A et B) contient **4 atomes de carbone** : les 12 sommets du prisme hexagonal comptent pour $12\times\frac{1}{6}=2$ atomes, auxquels s'ajoutent 2 atomes intérieurs (un par plan, au-dessus du centre d'un hexagone du plan voisin).

Chaque atome de carbone a une **coordinence de 3** : hybridé $sp^2$, il forme trois liaisons covalentes $\sigma$ dans le plan avec ses trois voisins à la distance $l_{\mathrm{C-C}}$ ; l'interaction avec les plans voisins (distance inter-feuillets $d$) est de type van der Waals, non liante.

### Q2
#### Solution
Le paramètre réticulaire du plan vaut $a=\sqrt{3}\,l_{\mathrm{C-C}}$. Le volume de la maille (hauteur $c=2d=0{,}68$ nm) est :

$$V=\frac{\sqrt{3}}{2}a^{2}c$$

$$V=\frac{3\sqrt{3}}{2}l_{\mathrm{C-C}}^{2}\,c$$

La masse de la maille vaut $m=\frac{4M_{\mathrm{C}}}{\mathcal{N}_{\mathrm{A}}}$, d'où la densité :

$$d=\frac{m}{V}$$

$$d=\frac{8M_{\mathrm{C}}}{3\sqrt{3}\,\mathcal{N}_{\mathrm{A}}\,l_{\mathrm{C-C}}^{2}\,c}$$

$$d=\frac{8\times12\times10^{-3}}{3\times1{,}7\times6\times10^{23}\times(0{,}14\times10^{-9})^{2}\times0{,}68\times10^{-9}}$$

$$\boxed{d\approx2{,}35\times10^{3}\ \mathrm{kg\cdot m^{-3}}}$$

(valeur usuelle : $2{,}26\ \mathrm{g\cdot cm^{-3}}$).

Compacité (4 atomes traités comme des sphères dures de rayon $r=l_{\mathrm{C-C}}/2$, tangentes dans le plan) :

$$\mathcal{C}=\frac{4\times\frac{4}{3}\pi r^{3}}{V}$$

$$\boxed{\mathcal{C}=\frac{4\pi\,l_{\mathrm{C-C}}}{9\sqrt{3}\,c}}$$

$$\boxed{\mathcal{C}\approx0{,}16}$$

### Q3
#### Solution
Chaque atome de carbone du graphite est hybridé $sp^2$ : trois électrons participent aux liaisons $\sigma$ dans le plan, le quatrième occupe une orbitale $p_z$ perpendiculaire au plan. Les orbitales $p_z$ forment un système $\pi$ délocalisé sur tout le feuillet ; les bandes $\pi$ et $\pi^{*}$ se touchent (cônes de Dirac aux points K), la bande $\pi$ est donc partiellement remplie : **le graphite est conducteur dans le plan** (conduction quasi nulle perpendiculairement aux feuillets, d'où un conducteur anisotrope).

### Q4
#### Solution
Le graphène est un **cristal bidimensionnel** dont le réseau de Bravais est le **réseau hexagonal** (maille losange d'angle 120°) : il appartient à la **famille hexagonale**.

### Q5
#### Solution
La maille élémentaire (losange) contient **2 atomes de carbone** : $4\times\frac{1}{4}=1$ atome aux sommets plus 1 atome intérieur. La **coordinence vaut 3** (chaque atome a trois voisins à la distance $l_{\mathrm{C-C}}$).

Les deux atomes de la base sont situés en coordonnées réduites :

$$\boxed{(0,0)}$$

$$\boxed{\left(\frac{1}{3},\frac{2}{3}\right)}$$

soit, en coordonnées cartésiennes avec l'axe $x$ porté par une liaison, $(0,0)$ et $(l_{\mathrm{C-C}},0)$.

### Q6
#### Solution
L'aire de la maille 2D vaut $S=\frac{3\sqrt{3}}{2}l_{\mathrm{C-C}}^{2}$. La densité surfacique vaut $\sigma=\frac{2}{S}$ :

$$\boxed{\sigma=\frac{4}{3\sqrt{3}\,l_{\mathrm{C-C}}^{2}}}$$

$$\sigma=\frac{4}{3\times1{,}7\times(0{,}14\times10^{-9})^{2}}$$

$$\boxed{\sigma\approx4{,}0\times10^{19}\ \mathrm{atomes\cdot m^{-2}}}$$

(soit $\approx4\times10^{15}$ atomes par cm²).

## Partie 2 — Production du graphène par CVD

### Q7
#### Solution
Bilan de la déposition : $\mathrm{CH_4(g)\rightarrow C(graph\grave{e}ne)+2\,H_2(g)}$. Par les enthalpies de liaison et de sublimation :

$$\Delta_{\mathrm{r}}H^{\circ}=4D_{\mathrm{C-H}}-2D_{\mathrm{H-H}}-\Delta_{\mathrm{sub}}H^{\circ}(\mathrm{C})$$

$$\Delta_{\mathrm{r}}H^{\circ}=4\times410-2\times430-720=+60\ \mathrm{kJ\cdot mol^{-1}}$$

La réaction est **endothermique** ($\Delta_{\mathrm{r}}H^{\circ}>0$), mais elle crée des molécules de gaz ($1\to2$ mol de gaz), donc $\Delta_{\mathrm{r}}S^{\circ}>0$ : $\Delta_{\mathrm{r}}G^{\circ}=\Delta_{\mathrm{r}}H^{\circ}-T\Delta_{\mathrm{r}}S^{\circ}$ ne devient négatif qu'à **haute température**. Il faut donc travailler à haute température ; expérimentalement (figure 3), les bandes G et 2D caractéristiques du graphène sont observées dès 600 °C :

$$\boxed{\text{il faut travailler à partir d'environ }600\ \mathrm{^\circ C}\ (\text{et au-del\`a})}$$

### Q8
#### Solution
C'est à la **température la plus élevée, 1000 °C**, que le graphène est de meilleure qualité : le rapport $I_{\mathrm{D}}/I_{\mathrm{G}}$ (défauts) y est minimal et $I_{\mathrm{G}}/I_{\mathrm{2D}}<1$ (monocouche). Explication : à haute température, les espèces carbonées adsorbées sont très mobiles (diffusion de surface ; énergie d'activation de croissance ≈ 5 eV d'après les diagrammes d'Arrhenius de la figure 5) : les défauts sont cicatrisés et les grains deviennent grands ; la solubilité du carbone dans le cuivre restant quasi nulle, la croissance reste limitée à une monocouche.

### Q9
#### Solution
La synthèse est favorisée à **faible concentration en méthane** (41 ppm) : bande 2D bien définie et bande D faible. Explication : à faible $P_{\mathrm{CH_4}}$, la densité de nucléation est faible et la croissance des germes domine → grands monocristaux, peu de défauts ; à forte concentration (819 ppm), la nucléation est abondante → grains petits, polycristallin, défauts (bande D) et multicouches.

### Q10
#### Solution
D'après la figure 5 : la densité de nucléation **diminue** quand $T$ augmente et quand $P_{\mathrm{H_2}}/P_{\mathrm{CH_4}}$ augmente ; la taille des grains **augmente** avec $T$ et avec $P_{\mathrm{H_2}}/P_{\mathrm{CH_4}}$. Les conditions optimales (densité de nucléation faible ≈ $10^{2}$ mm⁻² et grains géants ≈ $10^{2}$ µm) sont donc :

$$\boxed{T=1050\ \mathrm{^\circ C}}$$

$$\boxed{P_{\mathrm{H_2}}/P_{\mathrm{CH_4}}=1800}$$

Rôle de H₂ : il grave les petits germes et passive la surface du cuivre, favorisant la croissance plutôt que la nucléation. (Valeurs lues sur les diagrammes d'Arrhenius, images ; voir revue.)

### Q11
#### Solution
**Cuivre** : d'après le diagramme C–Cu (annexe 5), sous 1000 °C le cuivre ne forme pas de solution solide avec le carbone (solubilité $<0{,}04\ \%$ at. à 1084 °C ; domaine $(\mathrm{Cu})+(C)$) → le carbone reste adsorbé en surface → mécanisme de surface **(a)** : décomposition de CH₄, adsorption, déshydrogénation, migration de surface et croissance du graphène sur le cuivre.

**Nickel** : d'après le diagramme C–Ni, le nickel dissout le carbone (solution solide $(\mathrm{Ni})$ étendue, eutectique à 1326 °C) → mécanisme **(b)** : dissolution du carbone adsorbé dans le bulk, diffusion, puis précipitation en surface lors du refroidissement.

### Q12
#### Solution
Équilibres rapides (1) et (2) : $\tau_{\mathrm{CH_4^{*}}}=K_1P_{\mathrm{CH_4}}\tau^{*}$ et $\tau_{\mathrm{O_2^{*}}}=K_2P_{\mathrm{O_2}}\tau^{*}$ ($P^{\circ}$ négligé).

État quasi stationnaire de O* : $2k_3\tau_{\mathrm{O_2^{*}}}\tau^{*}=(k_6\tau_{\mathrm{CHy^{*}}}+k_7P_{\mathrm{H_2}})\tau_{\mathrm{O^{*}}}$. Avec l'hypothèse $k_6\tau_{\mathrm{CHy^{*}}}\ll k_7P_{\mathrm{H_2}}$ (soit $k_6\ll k_7$) :

$$\tau_{\mathrm{O^{*}}}\approx\frac{2k_3K_2P_{\mathrm{O_2}}\tau^{*2}}{k_7P_{\mathrm{H_2}}}$$

État quasi stationnaire de CHy* : $k_4\tau_{\mathrm{CH_4^{*}}}\tau^{*n}=(k_5+k_6\tau_{\mathrm{O^{*}}})\tau_{\mathrm{CHy^{*}}}$.

Taux de croissance du graphène : $\frac{d\tau_{\mathrm{g}}}{dt}=v_5=k_5\tau_{\mathrm{CHy^{*}}}$, avec $\tau_{\mathrm{CH_4^{*}}}$ renormalisé en $\tau_{\mathrm{CH_4^{*}}}(1-\tau_{\mathrm{g}})$ (la surface active diminue avec la couverture de graphène). Avec $\tau^{*}=1$ :

$$\boxed{\frac{d\tau_{\mathrm{g}}}{dt}=\frac{K_1k_4P_{\mathrm{CH_4}}(1-\tau_{\mathrm{g}})}{1+k_{\mathrm{inhib}}}}$$

$$\boxed{k_{\mathrm{inhib}}=\frac{2k_3k_6K_2P_{\mathrm{O_2}}}{k_5k_7P_{\mathrm{H_2}}}}$$

**Justification de $\tau^{*}=1$** : les taux de recouvrement des espèces adsorbées (CH₄*, O₂*, O*, CHy*, H*) sont faibles devant 1 (pressions partielles faibles, espèces consommées rapidement par les étapes suivantes) ; le bilan des sites $\tau^{*}+\sum\tau_{X^{*}}+\tau_{\mathrm{g}}=1$ donne alors $\tau^{*}\approx1$.

### Q13
#### Solution
L'équation est de la forme $\frac{d\tau_{\mathrm{g}}}{dt}=k(1-\tau_{\mathrm{g}})$ avec $k=\frac{K_1k_4P_{\mathrm{CH_4}}}{1+k_{\mathrm{inhib}}}$. Avec $\tau_{\mathrm{g}}(0)=0$ :

$$\boxed{\tau_{\mathrm{g}}(t)=1-e^{-kt}}$$

### Q14
#### Solution
$k_{\mathrm{inhib}}\propto P_{\mathrm{O_2}}$ : quand le niveau d'impuretés oxydantes (O₂) augmente, $k_{\mathrm{inhib}}$ augmente, donc $k$ diminue. Pour atteindre une couverture donnée $\tau_{\mathrm{g}}$ (couche complète : $\tau_{\mathrm{g}}\to1$), il faut $t=-\frac{\ln(1-\tau_{\mathrm{g}})}{k}$ : **plus $P_{\mathrm{O_2}}$ est élevé, plus le temps nécessaire est long**. L'oxygène consomme CHy* en CO (étape 6) au lieu de laisser croître le graphène.

## Partie 3 — Quelques exemples d'applications du graphène

### Q15
#### Solution
Le graphite est un empilement de feuillets de graphène maintenus par des forces de van der Waals faibles. La distance inter-feuillets $d=0{,}34$ nm est supérieure au diamètre de l'ion lithium ($2r_{\mathrm{Li^+}}=0{,}16$ nm) et même au diamètre de l'atome ($2r_{\mathrm{Li}}=0{,}30$ nm) : les ions Li⁺ peuvent s'**intercaler** entre les feuillets sans détruire la structure. De plus, le graphite est conducteur, ce qui permet l'insertion couplée $\mathrm{Li^+}+e^-\to\mathrm{Li}$ (composé d'insertion LiC₆ à l'état chargé).

### Q16
#### Solution
L'électrode de graphite est l'électrode **négative (−)** à la charge comme à la décharge.

Charge (réduction ; électrode = cathode) :

$$6\,\mathrm{C(s)}+\mathrm{Li^+}+e^-\rightarrow\mathrm{LiC_6}$$

Décharge (oxydation ; électrode = anode) :

$$\mathrm{LiC_6}\rightarrow6\,\mathrm{C(s)}+\mathrm{Li^+}+e^-$$

### Q17
#### Solution
Dans $\mathrm{CoO_2}$ : O à $-\mathrm{II}$, donc Co à $+\mathrm{IV}$. Dans $\mathrm{LiCoO_2}$ : Li à $+\mathrm{I}$, O à $-\mathrm{II}$, donc Co à $+\mathrm{III}$. **C'est bien le cobalt qui change de nombre d'oxydation** ($+\mathrm{IV}\to+\mathrm{III}$).

Électrode **positive (+)**. Charge (oxydation ; anode) :

$$\mathrm{LiCoO_2}\rightarrow\mathrm{CoO_2}+\mathrm{Li^+}+e^-$$

Décharge (réduction ; cathode) :

$$\mathrm{CoO_2}+\mathrm{Li^+}+e^-\rightarrow\mathrm{LiCoO_2}$$

### Q18
#### Solution
Charge :

$$6\,\mathrm{C(s)}+\mathrm{LiCoO_2}\rightarrow\mathrm{LiC_6}+\mathrm{CoO_2}$$

Décharge :

$$\mathrm{LiC_6}+\mathrm{CoO_2}\rightarrow6\,\mathrm{C(s)}+\mathrm{LiCoO_2}$$

### Q19
#### Solution
Capacité massique : $Q=\frac{n\mathcal{F}}{3600\,M}$ (en A·h·kg⁻¹), où $n$ est le nombre d'électrons échangés par unité d'insertion et $M$ la masse molaire correspondante du matériau d'insertion. Pour LiC₆ (1 électron pour 6 atomes C, soit $M=6M_{\mathrm{C}}$ par électron échangé) :

$$Q=\frac{\mathcal{F}}{6M_{\mathrm{C}}\times3600}$$

$$Q=\frac{10^{5}}{6\times12\times10^{-3}\times3600}$$

$$\boxed{Q\approx386\ \mathrm{A\cdot h\cdot kg^{-1}}}$$

(capacité théorique du graphite).

### Q20
#### Solution
Énergie massique maximale = énergie utilisable / masse de la batterie (document 2) :

$$e=\frac{41\ \mathrm{kWh}}{305\ \mathrm{kg}}$$

$$e=0{,}134\ \mathrm{kWh\cdot kg^{-1}}$$

$$\boxed{e\approx134\ \mathrm{Wh\cdot kg^{-1}}}$$

**Commentaire** : la valeur est dans la plage 90–180 Wh·kg⁻¹ annoncée pour les batteries Li-ion : c'est cohérent.

### Q21
#### Solution
Le SOC est proportionnel à l'énergie emmagasinée, donc l'énergie à fournir pour passer de 20 % à 80 % est :

$$\Delta E=(0{,}80-0{,}20)\times41$$

$$\boxed{\Delta E=24{,}6\ \mathrm{kWh}}$$

Le rendement de la charge est $\eta=\dfrac{\Delta E}{P\times\Delta t}$ avec $P=7{,}40$ kW et $\Delta t$ durée de charge entre SOC = 20 % et 80 % lue sur la courbe du document 2 (lecture : courbe quasi linéaire, 80 % atteints en 5 h, soit $\Delta t\approx3{,}75$ h). Alors $E_{\text{fournie}}=7{,}40\times3{,}75\approx27{,}8$ kWh et :

$$\eta=\frac{24{,}6}{27{,}8}$$

$$\boxed{\eta\approx0{,}89\ \text{soit}\ 89\ \%}$$

**Commentaire** : rendement inférieur à 1 à cause des pertes (effet Joule dans la résistance interne de la batterie et dans le chargeur) ; ≈ 89 % est une valeur usuelle. ($\Delta t$ lu graphiquement, limite signalée dans la revue.)

### Q22
#### Solution
Perte de capacité : $784-635=149\ \mathrm{mA\cdot h\cdot g^{-1}}$, soit une fraction $\frac{149}{784}\approx0{,}19$ de la capacité initiale. La perte irréversible de Li⁺ étant attribuée à la passivation de la surface de l'anode (décomposition de l'électrolyte), on estime la **perte de surface spécifique** à environ :

$$\boxed{\frac{149}{784}\approx19\ \%}$$

de la surface spécifique initiale.

### Q23
#### Solution
**Thermoplastique** : polymère linéaire ou ramifié qui ramollit par chauffage (passage de $T_{\mathrm{g}}$ puis fusion) et durcit au refroidissement de façon **réversible** (transformation physique) : il est remoulable et recyclable. **Thermodurcissable** : polymère réticulé en réseau tridimensionnel par liaisons covalentes lors du moulage (transformation chimique **irréversible**) : infusible, insoluble, non remoulable.

### Q24
#### Solution
Le polypropylène, poly(1-méthyléthylène), a pour motif :

$$\boxed{\mathrm{-CH_2-CH(CH_3)-}}$$

Selon la tacticité (position des CH₃ le long de la chaîne) : polypropylène **isotactique** (CH₃ du même côté), **syndiotactique** (CH₃ alternés), **atactique** (CH₃ répartis au hasard).

### Q25
#### Solution
D'après la figure 9, quand la fraction massique de NFG augmente :

- le **module d'Young augmente** (pente initiale des courbes plus raide) ;
- la **résistance à la traction augmente** (contrainte maximale plus élevée) ;
- l'**allongement à la rupture diminue** (rupture à plus faible déformation).

### Q26
#### Solution
Ce sont les **propriétés mécaniques** qui intéressent ces industries : module d'Young et résistance à la traction nettement renforcés pour une très faible fraction massique de NFG (quelques %), avec conservation de la légèreté — résistance des emballages, tenue mécanique des textiles.

### Q27
#### Solution
L'incorporation de graphène dans le béton vise un **renforcement mécanique** (résistance à la compression et à la traction, ténacité, limitation de la fissuration) pour une très faible teneur ; elle permet aussi de réduire la quantité de ciment nécessaire (empreinte CO₂ diminuée), et apporte une conductivité électrique utile au suivi de santé des structures.

## Partie 4 — Exfoliation du graphite par fonctionnalisation du graphène selon la réaction de Diels-Alder

### Q28
#### Solution
La réaction de Diels-Alder est une cycloaddition $[4+2]$ **concertée** : sa régio- et sa stéréosélectivité s'expliquent par les recouvrements entre **orbitales frontalières** (HOMO du diène et LUMO du diénophile, recouvrement maximal aux extrémités, symétrie conservée — règle de Woodward-Hoffmann) : c'est le **contrôle orbitalaire** (théorie des OM frontaliers).

### Q29
#### Solution
Avec les OM frontalières de l'annexe 6 (HOMO du cyclopentadiène à $-9{,}08$ eV, LUMO de l'acrylate de méthyle à $-11{,}07$ eV, plus gros coefficients aux extrémités du diène et sur le carbone β de l'acrylate) :

- approche **endo** : le groupement $\mathrm{CO_2Me}$ de l'acrylate est orienté **vers le diène** (au-dessus du plan du cyclopentadiène, du même côté que le pont CH₂), ce qui permet des interactions orbitales secondaires stabilisantes (HOMO du diène avec le $\pi^{*}$ du C=O de l'ester) ; l'adduit endo a $\mathrm{CO_2Me}$ du même côté que le pont CH₂ ;
- approche **exo** : $\mathrm{CO_2Me}$ dirigé **à l'opposé** du diène ; produit exo (CO₂Me de l'autre côté du pont).

### Q30
#### Solution
Le graphène porte des unités diéniques conjuguées $\mathrm{C=C-C=C}$ (ses cycles hexagonaux) : il peut jouer le rôle de **diène** vis-à-vis de diénophiles pauvres en électrons comme le TCNE (quatre groupes CN attracteurs abaissent fortement son LUMO). Réciproquement, son affinité électronique est élevée (LUMO bas) : vis-à-vis de diènes riches en électrons (anthrone ou 9-hydroxyanthracène, HOMO haut) il se comporte comme **diénophile**. Selon le partenaire, le graphène est donc diène ou diénophile.

### Q31
#### Solution
La forme énol, le 9-hydroxyanthracène, possède un cycle central aromatique et un OH à effet mésomère donneur ($+M$) : le diène central est **riche en électrons** (HOMO haut), donc très réactif vis-à-vis du diénophile pauvre en électrons qu'est le N-méthylmaléimide (LUMO bas). La forme cétone (anthrone) a au contraire un cycle central non aromatique et un C=O attracteur : diène appauvri, peu réactif. D'où une réactivité environ $10^{4}$ fois plus grande pour la forme énol.

### Q32
#### Solution
L'énol est plus polaire (groupement OH) et peut former des **liaisons hydrogène** avec les solvants polaires ou basiques (DMF, accepteur de liaison H ; pyridine et triéthylamine, basiques, qui déplacent l'équilibre céto-énolique vers l'énol) : il y est stabilisé. Dans un solvant non polaire, aucune stabilisation de l'énol n'est possible : la **forme cétone**, moins polaire, est favorisée.

### Q33
#### Solution
Mécanisme en milieu basique (HO⁻) :

1. HO⁻ arrache un proton au CH₂ en α du carbonyle de l'anthrone → **énolate**, stabilisé par conjugaison (carbanion en C10 ↔ oxyanion sur l'oxygène du C=O, avec les noyaux aromatiques) ;
2. protonation de l'atome d'oxygène de l'énolate par H₂O → **9-hydroxyanthracène** (énol) + HO⁻ régénéré (base catalytique).

L'énol est le produit thermodynamique (aromaticité du cycle central restaurée).

### Q34
#### Solution
Rétro-Diels-Alder thermique : **cycloréversion concertée à 6 électrons** (suprafaciale, autorisée à chaud) de l'adduit : les deux liaisons $\sigma$ C–C formées lors de l'addition se rompent simultanément tandis que se reforment les deux liaisons $\pi$ du diène et la liaison $\pi$ du diénophile → restitution du diène (unité anthracénique du graphène, ou 9-hydroxyanthracène dans le modèle simplifié) et du diénophile. Le chauffage à 100 °C déplace l'équilibre réversible vers la rétro-addition.

### Q35
#### Solution
La première étape est une **condensation aldolique double**, catalysée par NaOH, entre deux équivalents de phtalaldéhyde (2). Mécanisme, limité à l'addition d'un seul équivalent : HO⁻ déprotonne le CH₂ en α d'un carbonyle de 2 → énolate ; l'énolate attaque le carbonyle de l'autre équivalent de 2 → alcoolate ; protonation par le solvant (EtOH) → produit d'aldol (β-hydroxycarbonylé), qui se déshydrate ensuite (crotonisation, milieu basique) en cétone α,β-insaturée. La répétition de la séquence (deuxième équivalent) referme le système polycyclique dicétone 3. (Structures des schémas en images ; voir revue.)

### Q36
#### Solution
NaBH₄ réduit les deux carbonyles cétoniques de la dicétone 3 en alcools secondaires : le composé 4 est le **diol** correspondant (deux C=O → deux CH–OH), sans stéréochimie précisée.

### Q37
#### Solution
En milieu acide (HCl, 75 °C), le diol 4 se déshydrate (mécanisme de type **pinacol**) : protonation d'un OH, départ d'eau → carbocation diaryle stabilisé par conjugaison avec les noyaux aromatiques ; déprotonation sur le carbone voisin porteur de l'autre OH → énol, qui se tautomérise en cétone. Il se forme la **pentacen-6(13H)-one (1)** (un C=O et un CH₂ sur le cycle central).

### Q38
#### Solution
La quinone 5 est une quinone polycyclique portant des OH à effet donneur ($+M$) et stabilisée par liaisons H intramoléculaires : ses carbonyles sont **peu électrophiles** et son potentiel de réduction est abaissé ; NaBH₄, donneur d'hydrure doux, n'est pas assez réactif. SnCl₂ en milieu acide est un réducteur plus fort ($\mathrm{Sn^{2+}\to Sn^{4+}+2e^-}$, $E^{\circ}(\mathrm{Sn^{4+}/Sn^{2+}})=0{,}14$ V) et le milieu acide protone les carbonyles, les rendant plus électrophiles : la réduction est alors efficace (HCl, 120 °C).

### Q39
#### Solution
Réduction de la quinone en hydroquinone (2 C=O → 2 OH, soit 2 H⁺ + 2 e⁻) par Sn²⁺. Bilan :

$$\boxed{5+\mathrm{SnCl_2}+2\,\mathrm{HCl}\rightarrow6+\mathrm{SnCl_4}}$$

avec les demi-équations $5+2\,\mathrm{H^+}+2e^-\rightarrow6$ et $\mathrm{Sn^{2+}}\rightarrow\mathrm{Sn^{4+}}+2e^-$.

### Q40
#### Solution
Voie proposée : **estérification des fonctions alcool de 6** par un réactif 8 porteur d'un groupe hydrosolubilisant, par exemple un anhydride cyclique du type anhydride succinique (ou un chlorure d'acide ω-carboxylé) : les OH de 6 réagissent avec 8 pour former des esters portant des fonctions $\mathrm{-CO_2H}$ libres (hydrosolubilisantes), ce qui donne 7. (Structure exacte de 8 en image ; voir revue.)

## Partie 5 — Post-fonctionnalisation des adduits de graphène

### Q41
#### Solution
Carbone du CH₃ (lié à 3 H et 1 C) : n.o. $-\mathrm{III}$. Carbone du CO₂H (lié à 1 C, 1 O de l'OH et 1 O du C=O) : n.o. $+\mathrm{III}$. Variation par carbone modifié :

$$\Delta(\text{n.o.})=+\mathrm{III}-(-\mathrm{III})$$

$$\boxed{\Delta(\text{n.o.})=+6}$$

(deux carbones modifiés, soit +12 au total). C'est une **oxydation** (augmentation du n.o., perte de 6 e⁻ par CH₃ ; KMnO₄ est réduit, Mn +VII → +IV dans le couple $\mathrm{MnO_4^-/MnO_2}$).

### Q42
#### Solution
Bilan de la formation de l'ester activé 14 à partir du diacide 13 :

$$\boxed{13+2\,\mathrm{SuOH}+2\,\mathrm{DCC}\xrightarrow{\mathrm{DMAP\ cat.}}14+2\,\mathrm{DCU}}$$

(DCU = dicyclohexylurée). **Intérêt du DCC** (schéma 8) : il **active in situ** l'acide carboxylique par formation d'une O-acylisouée (schéma 8), qui rend le carbonyle plus électrophile vis-à-vis de SuOH ; les conditions restent douces et le DCC, consommé en DCU insoluble, s'élimine facilement. DMAP catalyse le transfert d'acyle.

### Q43
#### Solution
Mécanisme de type **addition-élimination** : l'amine de l'acide 6-aminohexanoïque attaque le carbonyle de l'ester activé (NHS) de 14 → intermédiaire tétraédrique → expulsion de l'ion succinimide (SuO⁻, bon groupe partant stabilisé par mésomérie) → liaison **amide**. La réaction a lieu sur les deux chaînes : 14 + 2 acide 6-aminohexanoïque → 15 + 2 SuOH.

### Q44
#### Solution
La molécule 15 est la 4,4′-bis[(5-carboxypentyl)carbamoyl]-2,2′-bipyridine : deux chaînes $\mathrm{-CO-NH-(CH_2)_5-CO_2H}$ sur la bipyridine. Attribution (les multiplicités se justifient par les couplages $^{3}J$ entre voisins) :

| Signal | $\delta$ (ppm) | Intégration | Multiplicité | Attribution |
|---|---|---|---|---|
| A | 1,20–1,65 | 12 H | m | 3 CH₂ centraux de chaque chaîne (×2 chaînes) |
| B | 2,22 | 4 H | t, $J=7{,}1$ Hz | $\mathrm{CH_2-CO_2H}$ (couplé au CH₂ voisin) |
| C | 3,30 | 4 H | dt, $J=6{,}3$ et $7{,}0$ Hz | $\mathrm{CH_2-NH}$ (couplé au NH et au CH₂ voisin) |
| D | 7,84 | 2 H | d, $J=4{,}6$ Hz | H5, H5′ de la bipyridine (couplés à H6, H6′) |
| E | 8,79 | 2 H | s | H3, H3′ (C4 substitué : pas de voisin, singulet) |
| F | 8,86 | 2 H | d, $J=4{,}6$ Hz | H6, H6′ (au voisinage de N, couplés à H5, H5′) |
| G | 8,95 | 2 H | t, $J=6{,}3$ Hz | NH amide (couplé au CH₂ voisin) |
| H | 12,01 | 2 H | s | $\mathrm{CO_2H}$ |

### Q45
#### Solution
Ruthénium ($Z=44$) : atome $\mathrm{Ru}$ : $[\mathrm{Kr}]\,4d^{7}5s^{1}$.

Dans le complexe 11, Ru est au n.o. +II (deux contre-ions $\mathrm{PF_6^-}$) : $\mathrm{Ru^{2+}}$ : 

$$\boxed{[\mathrm{Kr}]\,4d^{6}}$$

(configuration $d^{6}$ bas spin en champ octaédrique fort).

### Q46
#### Solution
Les deux complexes sont à **géométrie octaédrique** (coordinence 6) : 16 = $[\mathrm{Ru(bpy)_2Cl_2}]$ (deux bipyridines bidentées + deux chlorures) ; 11 = $[\mathrm{Ru(bpy)_2(bpy\ fonctionnalis\acute{e}e)}]^{2+}$ (trois bipyridines bidentées).

### Q47
#### Solution
- 16 : deux Cl⁻ et deux bipyridines neutres → $\mathrm{Ru}$ à $+\mathrm{II}$ ;
- 11 : trois ligands bipyridine neutres et deux $\mathrm{PF_6^-}$ → $\mathrm{Ru}$ à $+\mathrm{II}$.

$$\boxed{\text{n.o. du Ru} = +\mathrm{II}\ \text{dans 16 et dans 11}}$$

Les étapes de formation de 11 à partir de 15 (et de 16) sont : une **substitution** des deux ligands chlorure de 16 par la bipyridine fonctionnalisée 15 (complexation, EtOH, 100 °C), puis une **métathèse anionique** (échange des contre-ions Cl⁻ par $\mathrm{PF_6^-}$ au contact de $\mathrm{NH_4PF_6}$, qui précipite le sel).

### Q48
#### Solution
Sur une **résine échangeuse de cations**, seuls les cations sont retenus : le complexe **neutre 16** n'est pas fixé et est élué à l'eau ; le complexe **dicationique 11** est retenu (échange avec les H⁺ de la résine). L'élution par une solution de NaCl déplace le complexe par action de masse des Na⁺ : 11 est élué sous forme de **sel de chlorure** (Cl⁻ joue le rôle de contre-ion). L'ajout de $\mathrm{NH_4PF_6}$ provoque alors la métathèse et la **précipitation** du sel $(\mathrm{PF_6})_2$, peu soluble : 11 est séparé de 16.

## Bilan

- **Partie 1 (cristallographie)** : maille hexagonale du graphite (4 atomes, coordinence 3), $d=\frac{8M_{\mathrm{C}}}{3\sqrt{3}\mathcal{N}_{\mathrm{A}}l^{2}c}\approx2{,}4\ \mathrm{g\cdot cm^{-3}}$, compacité $\mathcal{C}=\frac{4\pi l}{9\sqrt{3}c}\approx0{,}16$ ; graphène = cristal 2D hexagonal, 2 atomes/maille, $\sigma=\frac{4}{3\sqrt{3}l^{2}}\approx4\times10^{19}$ m⁻² ; conduction par le système $\pi$ délocalisé ($sp^2$, bandes $\pi/\pi^{*}$).
- **Partie 2 (CVD)** : $\mathrm{CH_4\to C+2H_2}$ endothermique ($+60$ kJ/mol) mais $\Delta_{\mathrm{r}}S^{\circ}>0$ → haute température nécessaire (graphène dès 600 °C, qualité optimale à 1000 °C) ; faible $P_{\mathrm{CH_4}}$ et rapport $P_{\mathrm{H_2}}/P_{\mathrm{CH_4}}$ élevé (1800, 1050 °C) pour peu de germes et de grands grains ; Cu = mécanisme de surface (pas de solution solide), Ni = dissolution-précipitation ; cinétique : QSSA sur O* et CHy*, $\tau^{*}\approx1$, $\frac{d\tau_{\mathrm{g}}}{dt}=\frac{K_1k_4P_{\mathrm{CH_4}}(1-\tau_{\mathrm{g}})}{1+k_{\mathrm{inhib}}}$, $\tau_{\mathrm{g}}(t)=1-e^{-kt}$, $k_{\mathrm{inhib}}\propto P_{\mathrm{O_2}}$ (les impuretés ralentissent la croissance).
- **Partie 3 (applications)** : insertion de Li⁺ dans le graphite ($d=0{,}34$ nm > $2r_{\mathrm{Li^+}}$) ; demi-équations LiC₆/6C (électrode −) et CoO₂/LiCoO₂ (électrode +, Co +IV→+III) ; capacité du graphite $Q=\frac{\mathcal{F}}{6M_{\mathrm{C}}\times3600}\approx386$ A·h·kg⁻¹ ; batterie du document 2 : $e\approx134$ Wh·kg⁻¹, $\Delta E=24{,}6$ kWh pour 20→80 %, $\eta\approx89\%$ ; perte de capacité Wang ≈ 19 % ≈ perte de surface spécifique ; PP thermoplastique (motifs, tacticité) renforcé par les NFG (module et résistance ↑, allongement ↓) ; intérêt du graphène dans le béton (renforcement mécanique, économie de ciment).
- **Partie 4 (Diels-Alder)** : cycloaddition [4+2] concertée sous contrôle orbitalaire (HOMO diène/LUMO diénophile) ; approche endo (CO₂Me vers le diène, interactions secondaires) vs exo ; le graphène peut être diène (avec TCNE) ou diénophile (avec l'anthrone riche) ; l'énol 9-hydroxyanthracène est un diène bien plus réactif que l'anthrone (cycle central aromatique, OH +M) ; équilibre céto-énolique déplacé vers l'énol en solvant polaire/basique ; mécanismes : énolate (HO⁻), rétro-Diels-Alder thermique (cycloréversion 6 e⁻), aldol double (synthèse de 3), réduction NaBH₄ (diol 4), déshydratation acide de type pinacol (→ 1) ; SnCl₂/HCl réduit la quinone 5 peu réactive ($E^{\circ}(\mathrm{Sn^{4+}/Sn^{2+}})=0{,}14$ V) ; bilan $5+\mathrm{SnCl_2}+2\mathrm{HCl}\to6+\mathrm{SnCl_4}$ ; greffage de groupes hydrosolubles (–CO₂H) sur 6 → 7.
- **Partie 5 (complexe de Ru)** : CH₃→CO₂H : n.o. −III→+III (Δ = +6, oxydation) ; activation DCC (O-acylisouée) + SuOH → ester NHS 14 ; amidation par l'acide 6-aminohexanoïque → 15 ; RMN ¹H de 15 attribuée (tableau) ; Ru : $[\mathrm{Kr}]4d^{7}5s^{1}$, Ru²⁺ $[\mathrm{Kr}]4d^{6}$ ; complexes 16 et 11 octaédriques, Ru +II ; substitution des Cl⁻ puis métathèse anionique (NH₄PF₆) ; séparation sur résine échangeuse de cations (16 neutre élué à l'eau, 11 dicationique retenu puis élué au NaCl, précipité par PF₆⁻).
- **Limites** : questions appuyées sur des figures/schémas non OCRisés (figures 1–11, schémas 1–8, courbes SOC et diagrammes d'Arrhenius, annexes graphiques) traitées par la méthode et les valeurs déductibles du texte ; lectures graphiques et structures exactes signalées dans la revue.
