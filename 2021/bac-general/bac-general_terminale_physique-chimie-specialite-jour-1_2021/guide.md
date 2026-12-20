# Bac général Terminale — Physique-chimie (spécialité) — jour 1 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/12c3559914c76c1006b6758e986d7008753a0964#diff-ab5c91531026849d836a4f0776c9b0d0bcfc43c0b6e26a57e050c3082db982b3) |

## Présentation du sujet

Le sujet 21-PYCJ1ME2 dure 3 h 30. La calculatrice en mode examen ou sans mémoire est autorisée. L’exercice 1 sur les missions Apollo est obligatoire et vaut 10 points. Le candidat choisit ensuite deux exercices de 5 points. Les trois options sont traitées ici.

- **Exercice 1 — Missions sur la Lune.** Le début mobilise l’énergie mécanique et le mouvement circulaire. La dernière partie combine la dérivation d’un modèle de position et les équations d’une chute libre.
- **Exercice A — Synthèse de Cannizzaro.** Il faut relier les données de solubilité et d’acido-basicité aux opérations de synthèse, d’extraction et d’isolement, puis lire une chromatographie sur couche mince.
- **Exercice B — Degré d’hydratation du chlorure de magnésium.** Le calcul repose sur la dilution, la stœchiométrie de la précipitation et l’interprétation d’une courbe de conductivité.
- **Exercice C — Le pomelo.** Le titrage pH-métrique mesure l’acidité titrable. L’étalonnage spectrophotométrique du diiode restant permet ensuite de calculer la concentration en acide ascorbique.

Une répartition possible est de consacrer 1 h 35 à l’exercice obligatoire, 50 min à chacune des deux options choisies et 15 min à la relecture. Les bilans de forces, les conversions d’unités, les protocoles et les lectures directes permettent d’avancer rapidement. Les calculs à plusieurs étapes demandent surtout de garder la trace du système, de la solution et du volume auxquels se rapporte chaque grandeur.

## Exercice 1 — Missions sur la Lune · 1. Décollage depuis la Terre de la mission Apollo 11

Pour un mouvement circulaire uniforme, la durée d’un tour est la circonférence divisée par la valeur de la vitesse. L’énergie mécanique additionne les énergies cinétique et potentielle dans le même référentiel. La valeur de l’énergie potentielle dépend de l’origine choisie.

### Q1.1

> [!INDICATION]
> Exprimez la longueur d’un tour d’orbite, puis utilisez la vitesse pour en déduire une durée. Choisissez la même unité de longueur pour le rayon et pour la vitesse.

#### Solution

Un tour sur le cercle de rayon $r_{\mathrm T}$ correspond à la distance $2\pi r_{\mathrm T}$. Le vaisseau effectue un tour et demi, à la vitesse $v_h$. On convertit le rayon en mètres, ce qui donne $r_{\mathrm T}=6{,}56\times10^6\,\mathrm{m}$.

$$\Delta t=\frac{1{,}5\times2\pi r_{\mathrm T}}{v_h}$$

$$\boxed{\Delta t\simeq 7{,}94\times10^3\,\mathrm{s}}$$

Cela représente environ **132 minutes**, soit **2 h 12 min**.

> [!PIEGE]
> Le rayon donné est mesuré à partir du centre de la Terre. Il entre directement dans le calcul de la circonférence.

### Q1.2.1

> [!INDICATION]
> Identifiez la masse qui correspond à l’ensemble présent sur cette orbite et utilisez la vitesse dans le référentiel de l’étude.

#### Solution

Le module lunaire est encore fixé au vaisseau. On prend donc la masse $m_1$ de l’ensemble pour le calcul dans le référentiel géocentrique.

$$E_c=\frac12 m_1 v_h^2$$

$$E_c=\frac12(4{,}50\times10^4)(7{,}79\times10^3)^2\,\mathrm{J}$$

$$\boxed{E_c\simeq 1{,}37\times10^{12}\,\mathrm{J}}$$

Le carré de la vitesse porte l’unité $\mathrm{m^2\,s^{-2}}$. Le produit par la masse en kilogrammes donne bien des joules.

### Q1.2.2

> [!INDICATION]
> Combinez les énergies du vaisseau sur l’orbite en conservant le signe de l’énergie potentielle donnée.

#### Solution

L’énergie potentielle vaut $-2{,}74\times10^{12}\,\mathrm{J}$ lorsque son origine est prise à grande distance. En additionnant cette valeur à l’énergie cinétique, on trouve

$$E_m=E_c+E_p$$

$$\boxed{E_m\simeq -1{,}37\times10^{12}\,\mathrm{J}}$$

La valeur négative provient du choix du zéro d’énergie potentielle et du fait que $|E_p|$ dépasse $E_c$.

### Q1.3.1

> [!INDICATION]
> Repérez les deux états à comparer. Dans le cas idéal sans dissipation, reliez l’énergie fournie à la variation entre ces états.

#### Solution

L’état initial est le vaisseau avant le décollage. L’état final est le vaisseau sur l’orbite terrestre. En l’absence de pertes, le travail fourni par le lanceur au vaisseau correspond à la variation d’énergie mécanique. L’énergie mécanique finale est plus élevée que l’énergie mécanique initiale.

$$E_{\min}=E_m-E_{m0}$$

$$E_{\min}\simeq \bigl(-1{,}37-(-2{,}81)\bigr)\times10^{12}\,\mathrm{J}$$

$$\boxed{E_{\min}\simeq 1{,}44\times10^{12}\,\mathrm{J}}$$

Le lanceur peut fournir de l’ordre de $5\times10^{12}\,\mathrm{J}$. Cette capacité est supérieure au minimum calculé. **Saturn V satisfait au critère énergétique de l’énoncé.**

### Q1.3.2

> [!INDICATION]
> Suivez le point de la surface terrestre sur lequel repose le vaisseau. Comment sa position évolue-t-elle par rapport aux axes dirigés vers des étoiles fixes ?

#### Solution

Les axes du référentiel géocentrique gardent une direction fixe dans l’espace. Le site de lancement de cap Canaveral, situé hors de l’axe de rotation de la Terre, est entraîné par la rotation terrestre. Le vaisseau partage cette vitesse avant même son décollage. **Son énergie cinétique dans le référentiel géocentrique est donc strictement positive.**

## Exercice 1 — Missions sur la Lune · 2. Michael Collins en orbite autour de la Lune lors de la mission Apollo 11

Dans le modèle newtonien de la gravitation, la force est dirigée vers le centre de l’astre et sa valeur dépend de la distance à ce centre. Dans un mouvement circulaire uniforme, la vitesse garde la même norme. Son changement de direction produit une accélération centripète.

### Q2.1

> [!INDICATION]
> Faites le bilan des forces sur le vaisseau. Dans la loi de gravitation, exprimez la distance au centre de la Lune à partir du rayon lunaire et de l’altitude.

> [!INDICATION]
> Vérifiez le sens du vecteur unitaire fourni avant de projeter ou d’écrire la force.

#### Solution

Le vaisseau sans son module a pour masse $m_2$. Il est soumis à la seule attraction lunaire, à la distance $r_{\mathrm L}=R_L+h_L$ du centre de la Lune. Comme la force est attractive, son sens est celui de $\vec n$.

$$\vec F_{\mathrm{L}\to\mathrm{vaisseau}}=\frac{G M_L m_2}{(R_L+h_L)^2}\,\vec n$$

Dans le référentiel centré sur la Lune et supposé galiléen, la deuxième loi de Newton s’écrit

$$m_2\vec a=\vec F_{\mathrm{L}\to\mathrm{vaisseau}}$$

En divisant par $m_2$, on obtient

$$\boxed{\vec a=\frac{G M_L}{(R_L+h_L)^2}\,\vec n}$$

La masse du vaisseau disparaît de l’expression. À une altitude donnée, ce modèle donne la même accélération gravitationnelle à chaque objet.

### Q2.2

> [!INDICATION]
> Exprimez l’accélération d’un mouvement circulaire uniforme en fonction de la vitesse et du rayon, puis combinez cette relation avec la Q2.1.

#### Solution

Le rayon du cercle décrit est $R_L+h_L$. Comme la norme de la vitesse est constante, la composante tangentielle de l’accélération est nulle et il reste

$$\vec a=\frac{v^2}{R_L+h_L}\,\vec n$$

Les deux expressions de $\vec a$ ont le même vecteur unitaire. On identifie leurs coefficients.

$$\frac{v^2}{R_L+h_L}=\frac{G M_L}{(R_L+h_L)^2}$$

$$v^2=\frac{G M_L}{R_L+h_L}$$

La norme de la vitesse est positive, d’où

$$\boxed{v=\sqrt{\frac{G M_L}{R_L+h_L}}}$$

### Q2.3

> [!INDICATION]
> Calculez d’abord la vitesse, puis la durée nécessaire pour parcourir une circonférence. Ramenez ensuite la période et la durée du séjour à la même unité.

#### Solution

On convertit le rayon orbital dans les unités de la constante de gravitation.

$$R_L+h_L=1{,}84\times10^6\,\mathrm{m}$$

La Q2.2 donne $v\simeq 1{,}63\times10^3\,\mathrm{m\,s^{-1}}$. La période est le temps nécessaire pour accomplir une révolution.

$$T=\frac{2\pi(R_L+h_L)}{v}$$

$$\boxed{T\simeq 7{,}09\times10^3\,\mathrm{s}}$$

Soit environ 1 h 58 min. Les astronautes restent au sol pendant $\Delta t_{\mathrm{sol}}=77\,760\,\mathrm{s}$.

$$N=\frac{\Delta t_{\mathrm{sol}}}{T}$$

Le quotient vaut environ 10,97. Michael Collins réalise **environ 11 tours** pendant le séjour de ses coéquipiers au sol.

## Exercice 1 — Missions sur la Lune · 3. Saut de John Young lors de la mission Apollo 16

La vitesse verticale est la dérivée temporelle de la position et l’accélération verticale est celle de la vitesse. Durant la chute libre, le poids est la seule force prise en compte. Avec un axe ascendant, l’accélération algébrique est négative pendant toute la phase en l’air.

### Q3.1

> [!INDICATION]
> Dérivez séparément les deux termes du modèle. À quel instant faut-il évaluer la dérivée pour trouver la vitesse initiale ?

#### Solution

La dérivation du terme quadratique donne $-2\times 0{,}86\,t$ et celle du terme linéaire donne $1{,}4$. Pour $t$ exprimé en secondes, la valeur numérique de la vitesse en mètres par seconde est

$$\boxed{v_y(t)=-1{,}72\,t+1{,}4}$$

En évaluant à $t=0$, on obtient

$$\boxed{v_{0y}=1{,}4\,\mathrm{m\,s^{-1}}}$$

Cette vitesse algébrique est positive car l’astronaute monte au départ.

### Q3.2

> [!INDICATION]
> Utilisez la pente de la vitesse pour obtenir l’accélération. Dans quel sens agit le poids par rapport à l’axe $Oy$ ?

#### Solution

On dérive $v_y(t)$ pour obtenir l’accélération algébrique constante.

$$a_y=-1{,}72\,\mathrm{m\,s^{-2}}$$

En notant $m$ la masse de l’astronaute équipé, la projection de la deuxième loi de Newton donne

$$m a_y=-m g_L$$

En identifiant les expressions après division par $m$, on obtient

$$\boxed{g_L\simeq 1{,}7\,\mathrm{m\,s^{-2}}}$$

> [!PIEGE]
> Dans le modèle de position, le coefficient de $t^2$ est la moitié de l’accélération algébrique. L’intensité de la pesanteur est une grandeur positive.

### Q3.3

> [!INDICATION]
> Reprenez le même modèle de chute libre en remplaçant la pesanteur lunaire par la pesanteur terrestre. Conservez la vitesse initiale et l’origine au sol.

> [!INDICATION]
> Écrivez la condition vérifiée par la vitesse au sommet, puis celle vérifiée par la position au retour au sol.

#### Solution

Pour un saut de même vitesse initiale et avec un axe vertical ascendant, l’accélération est $-g_T$. En prenant l’origine des dates au départ du sol, on obtient

$$v_{y,\mathrm T}(t)=v_{0y}-g_Tt$$

$$y_{\mathrm T}(t)=v_{0y}t-\frac12 g_Tt^2$$

Au changement de sens, la vitesse s’annule. L’instant correspondant vaut

$$t_{\max}=\frac{v_{0y}}{g_T}$$

On remplace $t$ par $t_{\max}$ dans la position pour obtenir

$$h_{\mathrm T}=\frac{v_{0y}^2}{2g_T}$$

$$\boxed{h_{\mathrm T}\simeq 0{,}10\,\mathrm{m}}$$

Pour trouver la durée totale, on factorise l’équation du passage au niveau du sol.

$$t\left(v_{0y}-\frac12 g_Tt\right)=0$$

La racine nulle est l’instant de départ. L’autre est l’instant d’atterrissage.

$$\Delta t_{\mathrm T}=\frac{2v_{0y}}{g_T}$$

$$\boxed{\Delta t_{\mathrm T}\simeq 0{,}29\,\mathrm{s}}$$

Avec la pesanteur lunaire mesurée, la même expression donne une durée d’environ 1,6 s. La hauteur indiquée sur la Lune est d’environ 60 cm. **Le saut terrestre serait environ six fois moins haut et six fois plus court.** Dans le modèle, à vitesse initiale fixée, la hauteur et la durée varient toutes deux en raison inverse de l’intensité de la pesanteur. Le poids et l’inertie sont proportionnels à la masse, qui se simplifie dans la loi de Newton.

## Exercice A — Synthèse de Cannizzaro · 1. Modélisation de la synthèse de Cannizzaro

Dans un couple oxydant / réducteur, l’oxydant capte des électrons lorsqu’il est réduit. Le réducteur cède des électrons lorsqu’il est oxydé.

### Q1.1

> [!INDICATION]
> Repérez le carbone lié à l’oxygène par une double liaison, puis identifiez ce qui complète les liaisons de ce carbone.

#### Solution

Sur la formule topologique, un sommet du cycle aromatique est lié au carbone du groupe représenté entre crochets.

```text
       ______
      /      \
     /   ○    \──[C(=O)─H]
     \        /
      \______/
```

Le cercle dans l’hexagone représente le cycle benzénique, que l’on peut aussi dessiner avec trois doubles liaisons alternées. Le carbone du groupe carbonyle est lié à un hydrogène et au cycle. Le groupe à entourer est $-\mathrm{C}(=\mathrm{O})-\mathrm{H}$. Il caractérise **la famille des aldéhydes**.

### Q1.2

> [!INDICATION]
> Retrouvez la place du benzaldéhyde dans chacun des deux couples. Associez chaque produit à une perte ou à un gain d’électrons par le benzaldéhyde.

#### Solution

Dans le couple **ion benzoate / benzaldéhyde**, le benzaldéhyde joue le rôle de réducteur. Son oxydation donne de l’ion benzoate. En milieu basique, on peut écrire

$$\mathrm{C_6H_5CHO}+3\,\mathrm{HO^-}\longrightarrow\mathrm{C_6H_5COO^-}+2\,\mathrm{H_2O}+2\,\mathrm{e^-}$$

Dans le couple **benzaldéhyde / alcool benzylique**, il joue le rôle d’oxydant. Sa réduction donne de l’alcool benzylique.

$$\mathrm{C_6H_5CHO}+2\,\mathrm{H_2O}+2\,\mathrm{e^-}\longrightarrow\mathrm{C_6H_5CH_2OH}+2\,\mathrm{HO^-}$$

En additionnant les demi-équations, les électrons se simplifient et on retrouve l’équation du sujet. Comme une partie du benzaldéhyde est oxydée tandis qu’une autre partie est réduite, **la réaction est une dismutation**.

## Exercice A — Synthèse de Cannizzaro · 2. Optimisation de la synthèse de Cannizzaro

### Q2

> [!INDICATION]
> Repérez les facteurs cinétiques sur lesquels agissent la concentration de la solution et le montage. Suivez le trajet des vapeurs au-dessus du ballon.

#### Solution

L’hydroxyde de potassium en solution apporte les ions hydroxyde qui figurent parmi les réactifs. Une concentration plus élevée en ions hydroxyde augmente la vitesse de la transformation. Chauffer le milieu est un autre moyen d’accélérer la réaction. Dans le **montage à reflux**, les vapeurs montent dans le réfrigérant, se condensent et retombent dans le ballon, ce qui limite les pertes de matière.

L’agitation accroît le contact entre la solution aqueuse et le benzaldéhyde, donné comme insoluble dans l’eau.

## Exercice A — Synthèse de Cannizzaro · 3. Séparation et contrôle de la pureté des produits de la synthèse

Une extraction liquide-liquide utilise deux phases non miscibles. La densité permet de déterminer leur ordre dans l’ampoule. Les solubilités renseignent sur les espèces qui se retrouvent dans chaque phase.

### Q3.1

> [!INDICATION]
> Comparez la densité de l’éther à celle de l’eau. Utilisez ensuite les solubilités pour répartir les espèces dans les deux couches.

#### Solution

L’éther diéthylique a une densité de 0,71 par rapport à l’eau. La phase organique est donc au-dessus de la phase aqueuse.

```text
             [ bouchon ]
                 | |
               /     \
              /       \
             |    1    |
             |---------|  interface
              \   2   /
               \     /
                 | |
              ---o---  robinet
                 |
```

1. **Phase organique supérieure** — éther diéthylique, alcool benzylique soluble dans l’éther et benzaldéhyde résiduel également soluble dans l’éther.
2. **Phase aqueuse inférieure** — eau, ions benzoate, ions potassium issus de la solution d’hydroxyde de potassium et ions hydroxyde éventuellement restants.

### Q3.2

> [!INDICATION]
> Lisez le tableau de solubilité pour les deux produits de la réaction avant acidification. Quelle autre propriété faut-il au solvant pour que les couches puissent être séparées ?

#### Solution

L’éther diéthylique et l’eau forment deux phases distinctes, parce que l’éther est non miscible à l’eau. Parmi les deux produits formés, l’alcool benzylique est soluble dans l’éther et insoluble dans l’eau selon le tableau. L’ion benzoate est très soluble dans l’eau et insoluble dans l’éther. **La décantation sépare une phase organique riche en alcool benzylique d’une phase aqueuse contenant les ions benzoate.** Le benzaldéhyde résiduel est entraîné avec la phase organique, ce qui explique l’intérêt du contrôle par CCM.

### Q3.3

> [!INDICATION]
> Identifiez la forme du couple benzoïque qui prédomine quand le pH est inférieur au $\mathrm{p}K_a$. Que permet la faible solubilité de cette forme dans l’eau ?

#### Solution

L’acidification fournit des ions oxonium qui réagissent avec les ions benzoate.

$$\mathrm{C_6H_5COO^-}+\mathrm{H_3O^+}\longrightarrow\mathrm{C_6H_5COOH}+\mathrm{H_2O}$$

Pour les formes dissoutes, la relation de prédominance du couple est

$$\frac{[\mathrm{C_6H_5COO^-}]}{[\mathrm{C_6H_5COOH}]}=10^{\mathrm{pH}-\mathrm{p}K_a}$$

Avec $\mathrm{p}K_a=4{,}2$, un pH inférieur à 2 implique

$$\frac{[\mathrm{C_6H_5COO^-}]}{[\mathrm{C_6H_5COOH}]}<10^{-2{,}2}$$

Il y a alors moins d’un ion benzoate pour cent molécules d’acide parmi les formes dissoutes. **L’acidification favorise donc fortement l’acide benzoïque**, dont la faible solubilité dans l’eau permet la précipitation sous forme de produit B.

### Q3.4

> [!INDICATION]
> Comparez les deux solubilités de l’acide benzoïque dans l’eau. À volume de liquide donné, à quelle température peut-il rester le moins d’acide dissous ?

#### Solution

L’eau peut dissoudre $2{,}9\,\mathrm{g}$ d’acide benzoïque par litre à 20 °C, contre $1{,}7\,\mathrm{g}$ par litre à 0 °C. Le bain d’eau et de glace abaisse la température. Une partie de l’acide encore dissous peut alors rejoindre le solide. **Le refroidissement améliore la récupération du produit B.**

### Q3.5

> [!INDICATION]
> Cherchez une technique pour récupérer les cristaux lorsque le milieu contient à la fois un solide et un liquide.

#### Solution

On réalise une **filtration sous vide sur Büchner**. Le filtre retient les cristaux d’acide benzoïque et le filtrat est recueilli dans la fiole à vide. On peut rincer les cristaux avec un peu d’eau froide pour éliminer la solution qui les imprègne, puis les sécher.

### Q3.6

> [!INDICATION]
> Comparez les hauteurs des taches des dépôts (1) et (3) avec celles des deux produits de référence. Repérez dans quelle fraction se trouve chaque espèce.

#### Solution

Sur une même plaque de CCM, on compare les taches à partir de la ligne de dépôt. Le rapport frontal $R_f$ est la distance parcourue par la tache divisée par celle du front de l’éluant. Des hauteurs comparables correspondent à des rapports frontaux comparables.

La zone basse du dépôt (1) recoupe la hauteur de la tache d’alcool benzylique du dépôt (2). La tache basse du dépôt (3) est à la hauteur de celle d’acide benzoïque du dépôt (4). Les deux composés attendus sont donc observés dans deux fractions différentes. **La séparation de l’alcool benzylique et de l’acide benzoïque est efficace dans les conditions de la CCM.**

### Q3.7

> [!INDICATION]
> Comptez les taches dans chaque dépôt de produit. Comparez ensuite la position de toute tache supplémentaire avec les dépôts de référence.

#### Solution

Le produit A, déposé en (1), donne deux zones visibles. La zone basse correspond à l’alcool benzylique et la tache haute correspond au benzaldéhyde du dépôt (5). **A contient du benzaldéhyde résiduel et est impur.**

Le produit B, déposé en (3), présente une seule tache détectable. Elle correspond à l’acide benzoïque du dépôt (4). **B apparaît pur dans les conditions de révélation de cette CCM.**

> [!METHODE]
> La répartition de deux produits entre deux fractions renseigne sur la séparation. Le nombre de taches détectées dans chaque fraction renseigne sur la pureté apparente. Une seule tache peut correspondre à des espèces qui migrent ensemble ou laisser des impuretés sous le seuil de détection.

## Exercice B — Degré d’hydratation du chlorure de magnésium

La quantité de soluté prélevée est conservée lors d’une dilution. À l’équivalence d’un titrage, les réactifs ont été introduits dans les proportions de l’équation de réaction. Il faut suivre les quantités successivement dans le bécher, dans la solution diluée et dans la solution préparée avec tout le sachet.

### Q1

> [!INDICATION]
> Comptez les ions libérés à partir d’un motif de chlorure de magnésium. Quel est le devenir de l’eau d’hydratation lors de la dissolution ?

#### Solution

La poudre est un solide ionique hydraté. Elle libère un ion magnésium et deux ions chlorure par motif. Son eau d’hydratation rejoint l’eau liquide du solvant.

$$\boxed{\bigl(\mathrm{MgCl_2}\cdot 4{,}5\,\mathrm{H_2O}\bigr)_{(\mathrm{s})}\longrightarrow \mathrm{Mg}^{2+}_{(\mathrm{aq})}+2\,\mathrm{Cl}^{-}_{(\mathrm{aq})}+4{,}5\,\mathrm{H_2O}_{(\ell)}}$$

La charge totale des ions libérés est nulle. Le coefficient 4,5 exprime la quantité molaire d’eau par mole de composé hydraté.

### Q2

> [!INDICATION]
> Utilisez la conservation de la quantité de soluté pour déterminer le volume à prélever, puis choisissez la verrerie correspondant à chacun des deux volumes.

#### Solution

En notant $V_p$ le volume de solution mère à prélever et $V_f$ le volume final de solution fille, la dilution conserve la quantité prélevée.

$$C_1 V_p=C_2 V_f$$

Le facteur de dilution est $C_1/C_2=5$, d’où

$$V_p=\frac{V_f}{5}$$

$$\boxed{V_p=20{,}0\,\mathrm{mL}}$$

1. Rincer une pipette jaugée de 20,0 mL avec un peu de solution $\mathrm{S_1}$. Prélever 20,0 mL de cette solution à l’aide d’une propipette.
2. Vider la pipette dans une fiole jaugée de 100,0 mL. Ajouter de l’eau distillée jusqu’aux deux tiers environ et agiter.
3. Compléter à l’eau distillée, goutte à goutte à l’approche du trait, jusqu’à ce que le bas du ménisque soit au niveau du trait de jauge, à hauteur des yeux. Boucher et homogénéiser la solution par retournements.

### Q3

> [!INDICATION]
> Repérez les ions qui figurent dans l’équation de la réaction support. Suivez le devenir des autres ions dissous.

#### Solution

La précipitation associe les ions argent et les ions chlorure en chlorure d’argent solide. Les ions magnésium sont déjà présents dans le prélèvement de $\mathrm{S_2}$ et les ions nitrate sont apportés par la solution titrante. Ces ions restent sous forme dissoute et **ne sont ni formés ni consommés par cette réaction**. Ils sont donc spectateurs et contribuent à la conductivité mesurée.

### Q4

> [!INDICATION]
> Pour un petit ajout de titrant, comparez les ions qui entrent en solution et ceux qui précipitent. Faites le bilan de part et d’autre de l’équivalence.

> [!INDICATION]
> Sur la courbe, prolongez les deux portions de pentes différentes et lisez l’abscisse de leur intersection.

#### Solution

La relation entre la conductivité et les concentrations des ions s’écrit

$$\sigma=\sum_i\lambda_i[i]$$

On exprime les conductivités molaires $\lambda_i$ en $\mathrm{mS\,m^2\,mol^{-1}}$ et les concentrations ioniques en $\mathrm{mol\,m^{-3}}$. On obtient alors $\sigma$ en $\mathrm{mS\,m^{-1}}$. La figure 2 est graduée en $\mathrm{mS\,cm^{-1}}$, avec $1\,\mathrm{mS\,cm^{-1}}=100\,\mathrm{mS\,m^{-1}}$ : pour comparer une valeur calculée à la courbe, il faut donc la diviser par 100. L’ajout initial d’environ 200 mL d’eau limite l’effet de la variation de volume liée à l’ajout du titrant.

**Avant l’équivalence**, chaque ion argent ajouté précipite avec un ion chlorure. La solution perd donc un ion chlorure et gagne un ion nitrate pour chaque ion argent introduit. L’ion nitrate a une conductivité molaire ionique plus faible que celle de l’ion chlorure. Le remplacement de l’un par l’autre explique la légère baisse de conductivité. Les ions magnésium restent dissous.

**Après l’équivalence**, les chlorures initialement présents ont été consommés. Les ions argent ajoutés et leurs contre-ions nitrate restent tous deux dissous. Leurs contributions font augmenter la conductivité.

Le changement de pente de la figure 2 se situe vers 9 mL. L’intersection des prolongements des deux branches donne la lecture approchée

$$\boxed{V_E\simeq 9{,}1\,\mathrm{mL}}$$

### Q5

> [!INDICATION]
> Reliez la quantité de chlorure prélevée à la quantité d’argent versée à l’équivalence. Remontez d’abord de $\mathrm{S_2}$ à $\mathrm{S_1}$, puis de la quantité de chlorure à celle de sel.

#### Solution

Les coefficients stœchiométriques de l’ion argent et de l’ion chlorure sont tous les deux égaux à 1. Si $c_2$ est la concentration en chlorures dans $\mathrm{S_2}$, à l’équivalence on a

$$c_2 V_2=C_S V_E$$

On retrouve la concentration $c_1$ dans $\mathrm{S_1}$ en multipliant par le facteur de dilution.

$$c_1=5\,\frac{C_S V_E}{V_2}$$

$$\boxed{c_1\simeq 2{,}3\times10^{-1}\,\mathrm{mol\,L^{-1}}}$$

Le calcul donne $0{,}2275\,\mathrm{mol\,L^{-1}}$ avant arrondi. Dans le volume $V_1=1{,}00\,\mathrm{L}$ de $\mathrm{S_1}$ préparé avec le sachet entier, la quantité de matière d’ions chlorure vaut $c_1V_1$. La dissolution libère deux ions chlorure par motif de sel, donc

$$n(\mathrm{MgCl_2})=\frac{c_1 V_1}{2}$$

$$m(\mathrm{MgCl_2})=\frac{c_1 V_1 M_2}{2}$$

$$\boxed{m(\mathrm{MgCl_2})\simeq 10{,}8\,\mathrm{g}}$$

> [!PIEGE]
> L’eau ajoutée dans le bécher modifie la concentration des ions au moment de la mesure, tandis que la quantité de chlorure prélevée reste $c_2 V_2$. Utilisez le volume de 10,0 mL de $\mathrm{S_2}$ dans la relation d’équivalence.

### Q6

> [!INDICATION]
> Déduisez la masse d’eau de la différence entre la masse de poudre et celle du sel anhydre. Exprimez ensuite la proportion demandée à partir de quantités de matière.

#### Solution

La masse de poudre vaut $m=20{,}3\,\mathrm{g}$. Après retrait de la masse de sel anhydre $m_2^{\ast}=10{,}8\,\mathrm{g}$, il reste 9,5 g d’eau. Les quantités de matière sont obtenues en divisant chaque masse par la masse molaire correspondante.

$$n(\mathrm{H_2O})=\frac{m-m_2^{\ast}}{M_{\mathrm{eau}}}$$

$$n(\mathrm{MgCl_2})=\frac{m_2^{\ast}}{M_2}$$

Le degré d’hydratation est le nombre de moles d’eau associé à une mole de sel.

$$x=\frac{n(\mathrm{H_2O})}{n(\mathrm{MgCl_2})}$$

$$\boxed{x\simeq 4{,}7}$$

Le résultat est sans unité et **proche de la valeur de 4,5 indiquée sur le sachet**. La lecture graphique de l’équivalence et les arrondis se répercutent dans le calcul de ce rapport.

## Exercice C — Le pomelo · 1. Acidité titrable d’un jus de pomelo

Le pH renseigne sur l’acidité du jus au départ. L’acidité titrable est ici une concentration massique en équivalent d’acide citrique, obtenue à partir de la quantité de base qui a réagi à l’équivalence.

### Q1.1

> [!INDICATION]
> À quel volume versé la solution dans le bécher représente-t-elle le jus initial ? Lisez le pH correspondant.

#### Solution

À $V=0\,\mathrm{mL}$, le bécher contient le jus frais et filtré avant l’ajout de soude. On lit l’ordonnée de la courbe.

$$\boxed{\mathrm{pH}_{\mathrm{initial}}\simeq 3}$$

Ce pH est inférieur à 7. **Le jus est acide.**

### Q1.2

> [!INDICATION]
> Placez la solution de concentration connue dans l’appareil qui mesure le volume versé. Ajoutez au schéma le dispositif qui mesure le pH et celui qui homogénéise le mélange.

#### Solution

On prélève 20,0 mL de jus filtré à la pipette jaugée et on les verse dans le bécher. La burette est remplie avec la solution titrante d’hydroxyde de sodium à $0{,}50\,\mathrm{mol\,L^{-1}}$. Le robinet permet de contrôler le volume versé. La sonde du pH-mètre est immergée dans la solution du bécher et placée à l’écart du barreau aimanté.

```text
          Support ── burette graduée (solution de soude)
                            │
                         Robinet
                            ↓
                   ┌───────────────┐
     pH-mètre ─────┼─ Sonde        │
                   │  immergée     │  Bécher (jus de pomelo)
                   │      ━━━      │  Barreau aimanté
                   └───────────────┘
                    Agitateur magnétique
```

On relève le pH après stabilisation à chaque ajout. Des ajouts plus petits au voisinage du saut affinent la lecture de l’équivalence.

### Q1.3.1

> [!INDICATION]
> Cherchez le pH au milieu du saut. Comparez cette valeur aux zones de virage proposées.

#### Solution

Le pH varie le plus rapidement autour de l’équivalence. Le point d’inflexion de la courbe est voisin de $\mathrm{pH}=8$. Le **rouge de crésol** a une zone de virage de 7,2 à 8,8 qui contient ce pH et se situe dans la partie raide de la courbe. Son changement de couleur intervient donc pour un volume de soude proche de celui de l’équivalence.

### Q1.3.2

> [!INDICATION]
> Déterminez dans quel sens le pH varie pendant le titrage. Dans le tableau, lisez les couleurs des deux formes de l’indicateur choisi.

#### Solution

Initialement, le pH acide du jus se situe au-dessous de la zone de virage. Le rouge de crésol est principalement sous sa forme acide, **jaune**. L’ajout de soude augmente le pH. Au-dessus de la zone de virage, la forme basique prédomine et la solution prend la couleur **rouge** de cette forme.

### Q1.4

> [!INDICATION]
> Lisez l’abscisse du point de pente maximale, puis convertissez ce volume de soude en quantité d’ions hydroxyde.

> [!INDICATION]
> Utilisez les coefficients de la réaction pour trouver la quantité d’acide citrique dans le prélèvement. L’acidité titrable est une masse par litre de jus.

#### Solution

Le point d’inflexion du saut de pH est situé à environ $V_E=10{,}0\,\mathrm{mL}$. Le triacide $\mathrm{H_3A}$ consomme trois ions hydroxyde. À l’équivalence, on écrit donc, pour la soude de concentration $C_b$

$$n(\mathrm{H_3A})=\frac{C_b V_E}{3}$$

La division par le volume $V_j$ de jus titré donne la concentration molaire d’acide citrique équivalent.

$$c_{\mathrm{cit}}=\frac{C_b V_E}{3 V_j}$$

$$c_{\mathrm{cit}}\simeq 8{,}3\times10^{-2}\,\mathrm{mol\,L^{-1}}$$

On multiplie par la masse molaire de l’acide citrique pour obtenir l’acidité titrable.

$$t_{\mathrm{cit}}=M(\mathrm{C_6H_8O_7})\,c_{\mathrm{cit}}$$

$$\boxed{t_{\mathrm{cit}}\simeq 16\,\mathrm{g\,L^{-1}}}$$

Cette valeur est de l’ordre de la dizaine de grammes par litre, comme annoncé. Elle exprime l’acidité du jus dans le modèle où l’acide citrique représente tous les acides titrés.

## Exercice C — Le pomelo · 2. Détermination de la quantité d’acide ascorbique dans un jus de pomelo

À conditions de mesure fixées, la loi de Beer-Lambert relie proportionnellement l’absorbance et la concentration de l’espèce absorbante. La droite d’étalonnage permet de lire une concentration. Ici, cette concentration porte sur le diiode restant après réaction. La quantité consommée se calcule par différence avec la quantité introduite.

### Q2.1

> [!INDICATION]
> Reportez l’absorbance mesurée sur l’axe vertical de la droite d’étalonnage. À quel mélange appartient la concentration lue ?

> [!INDICATION]
> Pour obtenir la quantité consommée, calculez séparément la quantité introduite et la quantité restante, chacune avec le volume qui lui correspond.

#### Solution

Le blanc est réalisé avec du jus dilué afin de tenir compte de l’absorption propre du jus. En reportant l’absorbance $A=0{,}11$ sur la droite et en projetant sur l’axe des abscisses, on lit la concentration de diiode dans F.

$$\boxed{c_{\mathrm F}\simeq 1{,}1\,\mathrm{mmol\,L^{-1}}}$$

La quantité initiale se calcule à partir des 5,0 mL de solution de diiode de concentration $C_{\mathrm{I_2}}$ qui ont été introduits.

$$n_{\mathrm{initial}}=C_{\mathrm{I_2}}V_{\mathrm{I_2}}$$

$$n_{\mathrm{initial}}\simeq 4{,}0\times10^{-5}\,\mathrm{mol}$$

Le diiode restant est réparti dans les 10,0 mL du mélange final.

$$n_{\mathrm{restant}}=c_{\mathrm F}V_{\mathrm F}$$

$$n_{\mathrm{restant}}\simeq 1{,}1\times10^{-5}\,\mathrm{mol}$$

On en déduit la quantité de diiode qui a réagi avec l’acide ascorbique.

$$n_{\text{réagi}}=n_{\mathrm{initial}}-n_{\mathrm{restant}}$$

$$\boxed{n_{\text{réagi}}\simeq 2{,}9\times10^{-5}\,\mathrm{mol}}$$

### Q2.2

> [!INDICATION]
> Lisez les coefficients du diiode et de l’acide ascorbique dans l’équation. Rapportez ensuite la quantité d’acide au volume de jus avant mélange.

#### Solution

Le diiode est en excès et la transformation est totale. L’équation montre qu’une mole d’acide ascorbique consomme une mole de diiode. La quantité d’acide ascorbique initialement dans le prélèvement de jus est donc $n_{\text{réagi}}$.

Avec le volume de jus $V_j=5{,}0\,\mathrm{mL}$, on trouve

$$c_{\mathrm{asc}}=\frac{n_{\text{réagi}}}{V_j}$$

$$\boxed{c_{\mathrm{asc}}\simeq 5{,}8\times10^{-3}\,\mathrm{mol\,L^{-1}}}$$

La valeur annoncée, d’environ $6\times10^{-3}\,\mathrm{mol\,L^{-1}}$, est retrouvée.

> [!METHODE]
> Le calcul de la quantité de diiode restante porte sur le mélange final. Le calcul de la concentration d’acide ascorbique porte sur le prélèvement initial de jus. Identifiez ces deux volumes avant les applications numériques.

### Q2.3

> [!INDICATION]
> Convertissez la concentration molaire d’acide ascorbique en masse par litre. Utilisez ensuite la masse de référence donnée par l’énoncé pour calculer un volume.

#### Solution

Un litre de jus contient $c_{\mathrm{asc}}$ moles d’acide ascorbique. Sa concentration massique est donc

$$t_{\mathrm{asc}}=M(\mathrm{C_6H_8O_6})\,c_{\mathrm{asc}}$$

Elle vaut environ $1{,}0\,\mathrm{g\,L^{-1}}$. La masse de référence pour un adulte donnée par l’énoncé est de $100\,\mathrm{mg}$, soit $0{,}100\,\mathrm{g}$.

$$V=\frac{m_{\mathrm{asc}}}{t_{\mathrm{asc}}}$$

$$\boxed{V\simeq 9{,}8\times10^{-2}\,\mathrm{L}}$$

**Environ 100 mL du jus étudié**, soit un petit verre, suffisent pour atteindre cette masse dans le cadre de l’expérience.

## Bilan

- **Orbite et chute libre.** Le rayon de l’orbite se mesure à partir du centre de l’astre. En mouvement circulaire uniforme, l’accélération est dirigée vers ce centre. Dans un saut, la vitesse s’annule au sommet tandis que la position retrouve sa valeur initiale à l’atterrissage.
- **Synthèse et séparation.** Les données de densité situent les couches de l’ampoule et les solubilités indiquent où se répartissent les espèces. Le pH détermine la forme acido-basique majoritaire. Pour la CCM, comparez les taches aux témoins avant de conclure sur la séparation et la pureté.
- **Titrages.** Passez du volume à l’équivalence à une quantité de matière à l’aide de la concentration du titrant, puis appliquez le rapport stœchiométrique. Dans le titrage des chlorures, la dilution du prélèvement au bécher conserve les moles d’ions présentes. Dans le titrage du triacide, trois moles de base sont consommées par mole d’acide.
- **Étalonnage après réaction.** La lecture graphique donne la concentration du réactif restant dans le mélange. Calculez la quantité consommée par différence, puis utilisez l’équation chimique et le volume de l’échantillon initial.
