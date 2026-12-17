# Mines-Ponts PC — Chimie 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/5935c2468ce53cee6b6783d1a2207da560c93be5#diff-aa8421e2b995252cd4e62e48f8267c7536fb387320afc6dde772c663ff7eeeba) |

## Présentation du sujet

Épreuve de Chimie du concours Mines-Ponts, filière PC, session 2022 (durée 4 h, calculatrice et tout dispositif électronique interdits ; énoncé de 19 pages). Le sujet, « Le Graphène », comporte **48 questions** en cinq parties indépendantes :

- **Partie 1 — Structures cristallographiques du carbone** (Q1–Q6) : maille, densité et compacité du graphite, caractère conducteur, maille et densité surfacique du graphène ;
- **Partie 2 — Production du graphène par CVD** (Q7–Q14) : thermodynamique de la décomposition du méthane, spectres Raman, nucléation/croissance, mécanismes sur Cu et Ni, cinétique d'adsorption (état quasi stationnaire) ;
- **Partie 3 — Applications du graphène** (Q15–Q27) : batterie Li-ion (électrodes graphite/LiCoO₂, capacité, SOC, rendement de charge), nanocomposites polymères ;
- **Partie 4 — Exfoliation du graphite par réaction de Diels-Alder** (Q28–Q40) : contrôle orbitalaire, approche endo/exo, mécanismes, synthèse d'anthrones polycycliques ;
- **Partie 5 — Post-fonctionnalisation des adduits de graphène** (Q41–Q48) : oxydation, activation DCC, mécanismes, RMN ¹H, complexe de ruthénium (n.o., géométrie, échange d'ions).

Les données figurent en annexes (pages 17–19) : constantes usuelles, données numériques, données thermodynamiques, potentiels standard, diagrammes de phase C–Ni et C–Cu, orbitales frontalières, table RMN.

## Partie 1 — Structures cristallographiques du carbone

### Q1
#### Solution
La maille en gras de la figure 1 est un prisme à base losange. On compte 8 atomes aux sommets, 4 au milieu des arêtes verticales, 2 à l'intérieur des faces de type A et 1 à l'intérieur de la maille dans le plan B. La population est donc de **4 atomes de carbone**.

$$8\times\frac18+4\times\frac14+2\times\frac12+1=4$$

Chaque atome de carbone a une **coordinence de 3**. Il forme trois liaisons covalentes $\sigma$ dans le plan avec ses trois voisins à la distance $l_{\mathrm{C-C}}$ ; l'interaction avec les plans voisins (distance inter-feuillets $d$) est de type van der Waals, non liante.

### Q2
#### Solution
Notons $h=0{,}34\ \mathrm{nm}$ l'espacement des feuillets (noté $d$ en annexe 2), pour réserver $d$ à la densité. Deux liaisons C–C à $120^\circ$ donnent $a=2l_{\mathrm{C-C}}\sin 60^\circ=\sqrt{3}\,l_{\mathrm{C-C}}$. Le volume de la maille (hauteur $c=2h=0{,}68$ nm) est :

$$V=\frac{\sqrt{3}}{2}a^{2}c$$

$$V=\frac{3\sqrt{3}}{2}l_{\mathrm{C-C}}^{2}\,c$$

L'annexe 2 comporte une coquille. Le carbone a pour numéro atomique $Z=6$ et on prend $M_{\mathrm C}=12\ \mathrm{g\cdot mol^{-1}}$. La masse de la maille vaut $m=\frac{4M_{\mathrm{C}}}{\mathcal{N}_{\mathrm{A}}}$. On obtient, avec $\sqrt{3}\simeq 7/4$,

$$\rho=\frac{m}{V}$$

$$\rho=\frac{8M_{\mathrm{C}}}{3\sqrt{3}\,\mathcal{N}_{\mathrm{A}}\,l_{\mathrm{C-C}}^{2}\,c}$$

$$\rho\simeq\frac{8\times12\times10^{-3}}{3\times1{,}75\times6\times10^{23}\times(0{,}14\times10^{-9})^{2}\times0{,}68\times10^{-9}}\ \mathrm{kg\cdot m^{-3}}$$

$$\rho\simeq2{,}3\times10^{3}\ \mathrm{kg\cdot m^{-3}}$$

$$\boxed{d=\frac{\rho}{\rho_{\text{eau}}}\simeq2{,}3}$$

Compacité (4 atomes traités comme des sphères dures de rayon $r=l_{\mathrm{C-C}}/2$, tangentes dans le plan) :

$$\mathcal{C}=\frac{4\times\frac{4}{3}\pi r^{3}}{V}$$

$$\boxed{\mathcal{C}=\frac{4\pi\,l_{\mathrm{C-C}}}{9\sqrt{3}\,c}}$$

$$\boxed{\mathcal{C}\approx0{,}16}$$

### Q3
#### Solution
Pour chaque atome de carbone du graphite, trois électrons de valence participent aux liaisons $\sigma$ dans le plan, le quatrième occupe une orbitale $p_z$ perpendiculaire au plan. Les orbitales $p_z$ forment un système $\pi$ délocalisé sur tout le feuillet. Les électrons délocalisés peuvent se déplacer sous l'effet d'un champ électrique. **Le graphite conduit le courant dans le plan** et beaucoup moins bien dans la direction perpendiculaire, car le recouvrement entre feuillets est faible.

### Q4
#### Solution
Les liaisons C–C assurent la cohésion du graphène. C'est un **cristal covalent bidimensionnel** dont le réseau de Bravais est le **réseau hexagonal** (maille losange d'angle 120°) : il appartient à la **famille hexagonale**.

### Q5
#### Solution
La maille élémentaire (losange) contient **2 atomes de carbone** : $4\times\frac{1}{4}=1$ atome aux sommets plus 1 atome intérieur. La **coordinence vaut 3** (chaque atome a trois voisins à la distance $l_{\mathrm{C-C}}$).

Prenons pour origine le sommet supérieur gauche du losange de la figure 2. Les vecteurs de base $\vec a_1$ et $\vec a_2$ vont respectivement vers les sommets inférieur gauche et supérieur droit. Ils forment un angle de $120^\circ$. L'atome intérieur est au centre du triangle de ses trois voisins (les deux sommets supérieurs et le sommet inférieur droit). Sa position est donc $(\vec a_1+2\vec a_2)/3$. Les coordonnées réduites du motif sont

$$\boxed{(0,0)}$$

$$\boxed{\left(\frac{1}{3},\frac{2}{3}\right)}$$

soit, en coordonnées cartésiennes avec l'axe $x$ porté par une liaison, $(0,0)$ et $(l_{\mathrm{C-C}},0)$.

### Q6
#### Solution
L'aire de la maille 2D vaut $S=\frac{3\sqrt{3}}{2}l_{\mathrm{C-C}}^{2}$. La densité surfacique vaut $\sigma=\frac{2}{S}$ :

$$\boxed{\sigma=\frac{4}{3\sqrt{3}\,l_{\mathrm{C-C}}^{2}}}$$

$$\sigma\simeq\frac{4}{3\times1{,}75\times(0{,}14\times10^{-9})^{2}}\ \mathrm{m^{-2}}$$

$$\boxed{\sigma\approx3{,}9\times10^{19}\ \mathrm{atomes\cdot m^{-2}}}$$

(soit $\approx3{,}9\times10^{15}$ atomes par cm²).

## Partie 2 — Production du graphène par CVD

### Q7
#### Solution
Bilan de la déposition : $\mathrm{CH_4(g)\rightarrow C_{\text{graphène}}+2\,H_2(g)}$. Par les enthalpies de liaison et de sublimation :

$$\Delta_{\mathrm{r}}H^{\circ}=4D_{\mathrm{C-H}}-2D_{\mathrm{H-H}}-\Delta_{\mathrm{sub}}H^{\circ}(\mathrm{C})$$

$$\Delta_{\mathrm{r}}H^{\circ}=4\times410-2\times430-720=+60\ \mathrm{kJ\cdot mol^{-1}}$$

La réaction est **endothermique**. D'après la loi de van 't Hoff, $d\ln K^\circ/dT=\Delta_{\mathrm r}H^\circ/(RT^2)>0$ dans l'approximation où l'enthalpie de réaction est constante. Une température élevée favorise donc le dépôt.

Sur la figure 3, les spectres restent plats de 600 à 800 °C. Les bandes G et 2D deviennent visibles ensemble à **850 °C**, première température testée où l'on détecte le graphène.

### Q8
#### Solution
C'est à la **température la plus élevée, 1000 °C**, que le graphène est de meilleure qualité : le rapport $I_{\mathrm{D}}/I_{\mathrm{G}}$ (défauts) y est minimal et $I_{\mathrm{G}}/I_{\mathrm{2D}}<1$ (monocouche). À haute température, les espèces carbonées adsorbées diffusent plus rapidement. Elles peuvent ainsi rejoindre les grains existants et occuper des sites qui resteraient vacants, ce qui limite les défauts.

### Q9
#### Solution
À température et pression de dihydrogène fixées, le quotient de la réaction de dépôt vaut

$$Q_{\mathrm r}=\frac{P_{\mathrm{H_2}}^2}{P_{\mathrm{CH_4}}P^\circ}.$$

Une **forte concentration en méthane** abaisse ce quotient et favorise donc le dépôt de carbone.

La **meilleure qualité** est obtenue à **41 ppm**. De 41 à 819 ppm, $I_{\mathrm D}/I_{\mathrm G}$ augmente et $I_{\mathrm G}/I_{\mathrm{2D}}$ augmente tout en restant inférieur à 1 (figure 4). Le dépôt reste essentiellement monocouche, avec davantage de défauts. Un apport plus lent de carbone laisse plus de temps aux espèces adsorbées pour diffuser et s'ordonner.

### Q10
#### Solution
À rapport de pressions fixé, la densité de nucléation **diminue** et la taille des grains **augmente** quand $T$ augmente (vers la gauche sur les figures 5c et 5d). À température donnée, les points ronds (rapport 50) sont sous les carrés (1800) pour la densité et au-dessus pour la taille.

Les meilleures conditions étudiées sont donc

$$\boxed{P_{\mathrm{H_2}}/P_{\mathrm{CH_4}}=50}$$

$$\boxed{T\simeq 1\,060\ ^\circ\mathrm C}$$

On lit alors environ $3\times10^2\ \mathrm{mm^{-2}}$ pour la densité et $100\ \mathrm{\mu m}$ pour la taille des grains.

### Q11
#### Solution
**Cuivre.** Vers 1 000 °C, la solubilité du carbone dans le cuivre solide n'est que de quelques centièmes de pour cent atomique (annexe 5). On peut la négliger. Le carbone issu de la décomposition du méthane reste adsorbé et migre à la surface du cuivre pour former le graphène, selon le mécanisme **(a)** de la figure 6.

**Nickel.** À la même température, la solubilité du carbone dans le nickel est de l'ordre du pour cent atomique. Le carbone peut se dissoudre et diffuser dans le métal. Au refroidissement, la solubilité diminue et l'excédent de carbone peut précipiter en surface, selon le mécanisme **(b)**.

### Q12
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

### Q13
#### Solution
L'équation est de la forme $\frac{d\tau_{\mathrm{gr}}}{dt}=k(1-\tau_{\mathrm{gr}})$ avec $k=\frac{K_1k_4P_{\mathrm{CH_4}}}{1+k_{\mathrm{inhib}}P_{\mathrm{O_2}}/P_{\mathrm{H_2}}}$. Avec $\tau_{\mathrm{gr}}(0)=0$, l'intégration à pressions constantes donne $\ln(1-\tau_{\mathrm{gr}})=-kt$, soit

$$\boxed{\tau_{\mathrm{gr}}(t)=1-e^{-kt}}$$

### Q14
#### Solution
La couverture exacte de 1 n'est atteinte qu'asymptotiquement. Fixons une couverture pratique $1-\varepsilon$, avec $0<\varepsilon\ll1$. D'après la Q13,

$$t_\varepsilon=\frac{\ln(1/\varepsilon)}{K_1k_4P_{\mathrm{CH_4}}}\left(1+k_{\mathrm{inhib}}\frac{P_{\mathrm{O_2}}}{P_{\mathrm{H_2}}}\right).$$

À température et pressions de méthane et de dihydrogène fixées, **le temps nécessaire augmente avec la pression de dioxygène**. L'oxygène consomme une partie de $\mathrm{CH}_y^*$ en formant du CO (étape 6) au détriment de la croissance.

## Partie 3 — Quelques exemples d'applications du graphène

### Q15
#### Solution
Le graphite est un empilement de feuillets de graphène maintenus par des forces de van der Waals faibles. Dans le modèle des sphères de la Q2, l'espace libre entre les deux plans tangents aux atomes de feuillets successifs a pour épaisseur $h-l_{\mathrm{C-C}}=0{,}34-0{,}14=0{,}20\ \mathrm{nm}$. Le diamètre d'un ion lithium est $2r_{\mathrm{Li^+}}=0{,}16\ \mathrm{nm}$. Les ions peuvent donc **s'intercaler** entre les feuillets sans rompre les liaisons covalentes du réseau. Le graphite conducteur reçoit un électron par ion $\mathrm{Li^+}$ inséré. Les électrons délocalisés dans les feuillets compensent la charge des ions, ce qui donne **LiC₆** à pleine charge.

### Q16
#### Solution
L'électrode de graphite est l'électrode **négative (−)** à la charge comme à la décharge.

Charge (réduction ; électrode = cathode) :

$$6\,\mathrm{C(s)}+\mathrm{Li^+}+e^-\rightarrow\mathrm{LiC_6}$$

Décharge (oxydation ; électrode = anode) :

$$\mathrm{LiC_6}\rightarrow6\,\mathrm{C(s)}+\mathrm{Li^+}+e^-$$

### Q17
#### Solution
Dans $\mathrm{CoO_2}$ : O à $-\mathrm{II}$, donc Co à $+\mathrm{IV}$.

Dans $\mathrm{LiCoO_2}$ : Li à $+\mathrm{I}$, O à $-\mathrm{II}$, donc Co à $+\mathrm{III}$. **C'est bien le cobalt qui change de nombre d'oxydation** ($+\mathrm{IV}\to+\mathrm{III}$).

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
Pour une mole de matériau d'insertion de masse molaire $M$ (en $\mathrm{kg\cdot mol^{-1}}$), l'échange de $n$ moles d'électrons correspond à une charge $n\mathcal F$. Comme $1\ \mathrm{A\cdot h}=3\,600\ \mathrm C$, la capacité massique vaut

$$Q=\frac{n\mathcal{F}}{3600\,M}\quad\text{en }\mathrm{A\cdot h\cdot kg^{-1}}.$$

Pour LiC₆, on échange une mole d'électrons pour six moles de carbone. On prend donc $n=1$ et $M=6M_{\mathrm C}=72\times10^{-3}\ \mathrm{kg\cdot mol^{-1}}$.

$$Q=\frac{\mathcal{F}}{6M_{\mathrm{C}}\times3600}$$

$$Q=\frac{10^{5}}{6\times12\times10^{-3}\times3600}$$

$$\boxed{Q\approx386\ \mathrm{A\cdot h\cdot kg^{-1}}}$$

(capacité théorique du graphite).

### Q20
#### Solution
Énergie massique maximale = énergie utilisable / masse de la batterie (document 2) :

$$e=\frac{41\ \mathrm{kWh}}{305\ \mathrm{kg}}$$

$$e\simeq0{,}134\ \mathrm{kWh\cdot kg^{-1}}$$

$$\boxed{e\approx134\ \mathrm{Wh\cdot kg^{-1}}}$$

**Commentaire** : la valeur est dans la plage 90–180 Wh·kg⁻¹ annoncée pour les batteries Li-ion : c'est cohérent.

### Q21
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

### Q22
#### Solution
La capacité spécifique diminue de $784-635=149\ \mathrm{mA\cdot h\cdot g^{-1}}$ en 100 cycles. Si chaque unité de surface accessible à la lithiation conserve la même capacité, la passivation entraîne la même perte relative de surface active et de capacité. On estime donc la **fraction de surface spécifique perdue** à

$$\boxed{\frac{S_0-S_{100}}{S_0}\simeq\frac{149}{784}\simeq19\ \%}$$

Une valeur absolue en $\mathrm{m^2\cdot g^{-1}}$ nécessiterait de connaître la surface spécifique initiale du composite ou sa capacité par unité de surface active.

### Q23
#### Solution
**Thermoplastique** : polymère linéaire ou ramifié qui ramollit par chauffage (seuls les domaines cristallins présentent une fusion) et durcit au refroidissement de façon **réversible** (transformation physique) : il est remoulable et recyclable. **Thermodurcissable** : polymère réticulé en réseau tridimensionnel par liaisons covalentes lors du moulage (transformation chimique **irréversible**) : infusible, insoluble, non remoulable.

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
La **résistance à la traction** accrue pour quelques pour cent de NFG est utile aux fils textiles et aux films d'emballage. Un module d'Young plus élevé améliore la tenue des emballages rigides. Pour les textiles et les films souples, il faut aussi conserver un allongement à la rupture suffisant.

### Q27
#### Solution
L'incorporation de graphène dans le béton vise un **renforcement mécanique** (résistance à la compression et à la traction, ténacité, limitation de la fissuration) pour une très faible teneur ; elle pourrait aussi permettre de réduire la quantité de ciment nécessaire à résistance égale et, si le composite devient conducteur, de suivre l'état de la structure par des mesures électriques.

## Partie 4 — Exfoliation du graphite par fonctionnalisation du graphène selon la réaction de Diels-Alder

### Q28
#### Solution
La réaction de Diels-Alder est une cycloaddition $[4+2]$ concertée. Sous contrôle cinétique, l'approche favorisée est celle qui stabilise le plus l'état de transition. On parle de **contrôle orbitalaire** lorsque cette stabilisation dépend principalement de l'interaction entre l'orbitale haute occupée (HO) d'un partenaire et la basse vacante (BV) de l'autre. Un faible écart d'énergie et des recouvrements constructifs simultanés aux deux sites de formation des liaisons favorisent cette interaction.

### Q29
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

### Q30
#### Solution
Dans une écriture de Kekulé du graphène, on repère dans un hexagone un fragment conjugué $\mathrm{C{=}C{-}C{=}C}$ en conformation s-cis. Il peut fournir quatre électrons $\pi$ et jouer le rôle de **diène** face au TCNE, dont les quatre groupes cyano attracteurs abaissent la BV (schéma 1).

Une liaison $\mathrm{C{=}C}$ du feuillet peut aussi fournir les deux électrons $\pi$ d'un **diénophile** face à un diène riche en électrons comme le 9-hydroxyanthracène, forme énol de l'anthrone (schéma 2).

### Q31
#### Solution
Par rapport à l'**anthracène**, le **9-hydroxyanthracène** porte un OH à effet mésomère donneur ($+M$). Il relève l'énergie de la HO du diène. L'écart avec la BV du N-méthylmaléimide diminue, ce qui renforce l'interaction stabilisante à l'état de transition et accélère la réaction.

### Q32
#### Solution
L'énol peut donner une **liaison hydrogène** par son groupe OH à l'oxygène du DMF ou à l'azote de la pyridine ou de la triéthylamine. La cétone ne possède pas ce groupe donneur. Cette solvatation préférentielle stabilise donc l'énol dans les trois solvants cités. En solvant apolaire, cet avantage disparaît et la forme cétone prédomine.

### Q33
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

### Q34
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
#### Solution
Le phtalaldéhyde **2** n'a pas d'hydrogène en position $\alpha$. C'est la **cyclohexane-1,4-dione** qui fournit l'énolate. Considérons l'un de ses fragments $\mathrm{{-}CO{-}CH_2{-}CH_2{-}CO{-}}$ et un seul équivalent de **2**.

1. $\mathrm{HO^-}$ prélève un proton du premier CH₂. Le carbone nucléophile de l'énolate attaque un des deux groupes CHO de **2**. Le doublet $\pi$ du carbonyle se déplace vers l'oxygène, puis le solvant protone l'alcoolate.
2. La déprotonation du CH₂ voisin, en $\alpha$ du second carbonyle de la dione, donne un autre énolate. Celui-ci attaque le second CHO de la **même** molécule de **2**. Cette aldolisation intramoléculaire ferme un cycle à six atomes. Après protonation, les deux anciens groupes CHO sont devenus des groupes CH(OH).
3. Deux crotonisations basiques ont lieu. Pour chacune, la base arrache le H restant en $\alpha$ de la cétone, puis l'énolate forme une double liaison avec le carbone portant OH en expulsant $\mathrm{HO^-}$. Le nouveau cycle devient aromatique.

Cette double condensation élimine deux molécules d'eau. Sa répétition sur l'autre côté de la dione, avec un second équivalent de **2**, conduit à la dicétone **3**.

### Q36
#### Solution
NaBH₄ réduit les deux carbonyles cétoniques de la dicétone 3 en alcools secondaires : le composé 4 est le **diol** correspondant, avec un groupe CH(OH) en C6 et un autre en C13 du cycle central (deux C=O → deux CH–OH), sans stéréochimie précisée.

### Q37
#### Solution
Dans **4**, les deux groupes CH(OH) sont en positions **1,4** sur le cycle central. On note A et B deux carbones de jonction sur le trajet C13–A–B–C6.

1. La protonation du groupe OH en C13 permet le départ de $\mathrm{H_2O}$. Le carbocation formé est stabilisé par conjugaison.

$$\mathrm{HC_{13}^{+}{-}A{=}B{-}C_6H(OH)\ \leftrightarrow\ HC_{13}{=}A{-}B^+{-}C_6H(OH)}$$

2. Une molécule d'eau prélève le proton lié au **carbone C6**. Le doublet de C6–H forme la liaison B=C6, ce qui rétablit le système aromatique et donne le **6-hydroxypentacène**.
3. Lors de la tautomérie acido-catalysée, la liaison C13=A capte un proton en C13. Le doublet de B=C6 forme A=B et un doublet de l'oxygène forme C6=O. La déprotonation de l'oxonium régénère le catalyseur acide et donne la **pentacen-6(13H)-one (1)**, avec C6=O et CH₂ en C13.

### Q38
#### Solution
La quinone **5** porte deux groupes phénoliques donneurs par mésomérie ($+M$). Par conjugaison, chacun peut enrichir en électrons l'un des carbonyles, ce qui rend son carbone **moins électrophile** et défavorise l'addition nucléophile d'un hydrure de $\mathrm{BH_4^-}$. De plus, les protons acides des phénols peuvent consommer une partie des hydrures avec dégagement de dihydrogène.

### Q39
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
#### Solution
Dans le schéma 5, deux nouvelles liaisons éther relient le squelette de **6** à des chaînes terminées chacune par un OH. On propose une **double synthèse de Williamson**. Le réactif **8** peut être le dérivé monobromé du triéthylène glycol

$$\boxed{\mathrm{Br{-}CH_2CH_2{-}O{-}CH_2CH_2{-}O{-}CH_2CH_2{-}OH}}.$$

En présence de $\mathrm{K_2CO_3}$ dans le DMF, les deux fonctions phénol de **6**, plus acides que l'alcool terminal de **8**, sont converties en phénolates. Chacun attaque le carbone primaire porteur du brome d'une molécule de **8** par substitution $\mathrm{S_N2}$ avec départ de $\mathrm{Br^-}$. Deux équivalents de **8** installent ainsi les deux chaînes $\mathrm{Ar{-}O{-}(CH_2CH_2{-}O)_3H}$ de **7**.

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

(DCU = dicyclohexylurée). **Intérêt du DCC** (schéma 8) : il **active in situ** l'acide carboxylique par formation d'une O-acylisourée (schéma 8), qui rend le carbonyle plus électrophile vis-à-vis de SuOH ; les conditions restent douces et le DCC, consommé en DCU insoluble, s'élimine facilement. DMAP catalyse le transfert d'acyle.

### Q43
#### Solution
Posons $\mathrm{R'=(CH_2)_5CO_2H}$. Chacun des deux esters activés $\mathrm{R{-}CO{-}OSu}$ de **14** subit une **addition-élimination**.

1. Le doublet de l'azote de $\mathrm{H_2N{-}R'}$ attaque le carbone du carbonyle. Le doublet $\pi$ de C=O se déplace sur O et donne l'intermédiaire tétraédrique $\mathrm{R{-}C(O^-)(OSu){-}NH_2^+{-}R'}$.
2. Un doublet de $\mathrm{O^-}$ reforme C=O. La rupture de la liaison C–OSu libère $\mathrm{SuO^-}$, base conjuguée du N-hydroxysuccinimide, et l'amide protoné.
3. Le transfert d'un proton de l'azote à $\mathrm{SuO^-}$ donne l'**amide** $\mathrm{R{-}CO{-}NH{-}R'}$ et SuOH.

$$\mathbf{14}+2\,\mathrm{H_2N(CH_2)_5CO_2H}\longrightarrow\mathbf{15}+2\,\mathrm{SuOH}$$

### Q44
#### Solution
La molécule 15 est la 4,4′-bis[(5-carboxypentyl)carbamoyl]-2,2′-bipyridine : deux chaînes $\mathrm{-CO-NH-(CH_2)_5-CO_2H}$ sur la bipyridine. Les multiplicités s'expliquent par les couplages $^{3}J$ entre voisins.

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
#### Solution
Le ruthénium ($Z=44$) possède huit électrons au-delà du cœur de krypton. La règle de Klechkowski fait prévoir $[\mathrm{Kr}]\,4d^6 5s^2$. Le ruthénium fait exception à cette règle. Sa configuration fondamentale est **$[\mathrm{Kr}]\,4d^7 5s^1$**.

Dans **11**, les trois ligands sont neutres et les deux contre-ions $\mathrm{PF_6^-}$ compensent la charge $+2$ du complexe. L'ion ruthénium a perdu l'électron $5s$ et un électron $4d$.

$$\boxed{\mathrm{Ru^{2+}}\colon\ [\mathrm{Kr}]\,4d^{6}}$$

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
Sur une **résine échangeuse de cations**, seuls les cations sont retenus : le complexe **neutre 16** n'est pas fixé et est élué à l'eau ; le complexe **dicationique 11** est retenu (échange avec deux contre-ions monovalents de la résine, par exemple deux H⁺). L'élution par une solution de NaCl déplace le complexe par action de masse des Na⁺ : 11 est élué sous forme de **sel de chlorure** (Cl⁻ joue le rôle de contre-ion). L'ajout de $\mathrm{NH_4PF_6}$ apporte les ions $\mathrm{PF_6^-}$. En notant $\mathrm{M^{2+}}$ le dication, le produit ionique $[\mathrm{M^{2+}}][\mathrm{PF_6^-}]^2$ finit par dépasser le produit de solubilité du sel de **11**. Il y a alors **précipitation**.

$$\mathrm{M^{2+}_{(aq)}+2\,{PF_6^-}_{(aq)}\longrightarrow {M(PF_6)_2}_{(s)}}.$$

## Bilan

- **Partie 1 (cristallographie)** : maille du graphite à base losange (4 atomes, coordinence 3), $d=\rho/\rho_{\text{eau}}\approx2{,}3$, compacité $\mathcal{C}=\frac{4\pi l}{9\sqrt{3}c}\approx0{,}16$ ; graphène = cristal covalent 2D hexagonal, 2 atomes/maille, $\sigma=\frac{4}{3\sqrt{3}l^{2}}\approx3{,}9\times10^{19}$ m⁻² ; conduction par le système $\pi$ délocalisé.
- **Partie 2 (CVD)** — La réaction $\mathrm{CH_4\to C+2H_2}$ est endothermique ($+60$ kJ/mol). Le graphène apparaît à 850 °C et sa qualité est optimale à 1 000 °C sur la figure 3. La figure 4 favorise 41 ppm pour la qualité. La figure 5 donne les grains les plus grands pour $P_{\mathrm{H_2}}/P_{\mathrm{CH_4}}=50$ vers 1 060 °C. La croissance se fait en surface sur Cu et par dissolution et précipitation sur Ni. Les états quasi stationnaires conduisent à $\tau_{\mathrm{gr}}(t)=1-e^{-kt}$, où $k$ diminue quand $P_{\mathrm{O_2}}/P_{\mathrm{H_2}}$ augmente à pression de méthane fixée.
- **Partie 3 (applications)** : insertion de Li⁺ dans le graphite (espace libre de 0,20 nm pour un diamètre ionique de 0,16 nm) ; demi-équations LiC₆/6C (électrode −) et CoO₂/LiCoO₂ (électrode +, Co +IV→+III) ; capacité du graphite $Q=\frac{\mathcal{F}}{6M_{\mathrm{C}}\times3600}\approx386$ A·h·kg⁻¹ ; batterie du document 2 : $e\approx134$ Wh·kg⁻¹, $\Delta E=24{,}6$ kWh pour 20→80 %, $\eta\approx81\%$ ; perte de capacité Wang ≈ 19 % ≈ perte de surface spécifique ; PP thermoplastique (motifs, tacticité) renforcé par les NFG (module et résistance ↑, allongement ↓) ; intérêt du graphène dans le béton (renforcement mécanique, économie de ciment).
- **Partie 4 (Diels-Alder)** — Cycloaddition [4+2] concertée sous contrôle orbitalaire. En approche endo, CO₂Me est tourné vers les carbones internes du diène. Le graphène joue le rôle de diène avec le TCNE et de diénophile avec le 9-hydroxyanthracène, plus réactif que l'anthracène grâce à l'effet donneur du groupe OH. Les solvants de la figure 11 stabilisent l'énol par liaison hydrogène. La synthèse de **1** passe par les condensations aldoliques donnant **3**, la réduction en diol **4**, sa déshydratation puis une tautomérie. La réduction de **5** en milieu acide consomme deux équivalents de SnCl₂. Une double synthèse de Williamson permet de passer de **6** à **7**.
- **Partie 5 (complexe de Ru)** : CH₃→CO₂H : n.o. −III→+III (Δ = +6, oxydation) ; activation DCC (O-acylisourée) + SuOH → ester NHS 14 ; amidation par l'acide 6-aminohexanoïque → 15 ; RMN ¹H de 15 attribuée (tableau) ; Ru : $[\mathrm{Kr}]4d^{7}5s^{1}$, Ru²⁺ $[\mathrm{Kr}]4d^{6}$ ; complexes 16 et 11 octaédriques, Ru +II ; substitution des Cl⁻ puis métathèse anionique (NH₄PF₆) ; séparation sur résine échangeuse de cations (16 neutre élué à l'eau, 11 dicationique retenu puis élué au NaCl, précipité par PF₆⁻).
