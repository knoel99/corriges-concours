# Bac technologique STI2D — Corrigé — Le sujet Bac STI2D ETT Métropole Septembre 2019 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commits/master/2019/bac-technologique/bac-technologique_sti2d_corrige-le-sujet-bac-sti2d-ett-metropole-septembre-2019_2019/guide.md) |

## Présentation du sujet

L’épreuve d’enseignements technologiques transversaux du 12 septembre 2019 (4 h, coefficient 8, calculatrice autorisée) porte sur la **valorisation énergétique par méthanisation** sur le site d’Éteignières, dans les Ardennes. On suit le biogaz depuis les casiers de stockage jusqu’aux moteurs qui produisent l’électricité et la chaleur. Une partie de cette chaleur sert à protéger les cultures des serres voisines.

Les **32 questions** sont réparties en deux parties indépendantes. L’énoncé propose de consacrer **3 h à l’unité de méthanisation** (Q1.1 à Q1.25), puis **1 h à la gestion climatique des serres** (Q2.1 à Q2.7). Quinze documents techniques (DT) fournissent les données. Cinq documents réponse (DR) sont à compléter.

La difficulté tient aux lectures graphiques. Repérer les courbes à utiliser en Q1.6 et les origines des temps en Q1.23 et Q1.24. Q1.5 et Q2.1 sont accessibles par lecture directe. Garder quelques minutes en fin de partie pour vérifier les DR et les conclusions.

## Partie 1 — Unité de méthanisation

**Intérêt de la valorisation énergétique sur le site d’Éteignières**

Le DT1 permet de suivre les flux de matière et d’énergie. Le DT2 précise les besoins des usagers.

### Q1.1

> [!INDICATION]
> Suivre chaque branche du schéma de la page 4 depuis la collecte. Quels produits en sortent ?

> [!INDICATION]
> Sur le DT1, repérer le lieu où les déchets sont déposés puis l’origine des conduites qui rejoignent le groupe aéraulique.

#### Solution

La figure présente quatre voies de traitement.

| Voie | Produit ou valorisation possible |
|---|---|
| Tri puis recyclage | Matières premières secondaires |
| Incinération | Électricité ou vapeur produite à partir de la chaleur dégagée |
| Stockage | Biogaz issu de la fermentation de la fraction organique |
| Compostage | Apport de matière organique au sol |

Le DT1 montre des casiers d’enfouissement équipés d’un réseau de captage. Le gaz recueilli est traité puis envoyé vers les groupes de cogénération. La filière étudiée est donc le **stockage avec valorisation énergétique du biogaz**.

> [!METHODE]
> Pour identifier une filière, partir du sort du déchet solide. La combustion d’un gaz formé dans un casier se distingue ainsi de l’incinération directe des déchets.

### Q1.2

> [!INDICATION]
> Relever dans le texte un effet sur les personnes, un effet sur les dépenses ou les recettes et un effet sur le milieu naturel.

#### Solution

- **Pilier social** — Le site emploie 12 salariés à temps plein et fait travailler des entreprises de transport, de maintenance et de contrôle. Il soutient l’emploi local, direct et indirect.
- **Pilier économique** — Les 750 000 € de recettes annuelles tirées de la valorisation contribuent à diminuer la facture des ménages et à financer les améliorations du site.
- **Pilier environnemental** — Le captage limite l’émission directe de méthane, gaz à effet de serre. L’énergie renouvelable du biogaz peut en outre se substituer à une énergie fossile.

### Q1.3

> [!INDICATION]
> Suivre séparément la ligne électrique et les conduites de chaleur du DT1. Chercher ensuite une production portant sur la même durée que la consommation d’un foyer.

> [!INDICATION]
> Dans le DT2, la production annuelle et la consommation annoncée pour un foyer n’ont pas le même préfixe d’unité.

#### Solution

L’électricité est vendue à **Enedis** pour injection sur le réseau public. Le réseau d’eau chaude dessert deux usages internes, l’évapo-concentrateur et le bassin biologique de traitement des lixiviats, et un usage externe, le chauffage des **serres**. Les lixiviats sont les liquides recueillis au contact des déchets stockés.

**Rappel de cours sur l’énergie et la puissance**

À puissance constante, l’énergie produite pendant une durée $t$ vaut $E=Pt$. Ici le DT2 fournit directement l’énergie annuelle. Un gigawattheure représente mille mégawattheures.

$$
\begin{aligned}
E_{\mathrm{an}} &= 8{,}25\,\mathrm{GWh} \\
&= 8\,250\,\mathrm{MWh}.
\end{aligned}
$$

On divise cette production par la consommation annuelle d’un foyer.

$$
\begin{aligned}
N &= \frac{E_{\mathrm{an}}}{E_{\mathrm{foyer,an}}} \\
&= \frac{8\,250}{3{,}2} \\
&\approx \boxed{2\,578}.
\end{aligned}
$$

L’électricité injectée sur le réseau couvre l’équivalent de la consommation annuelle de **2 578 foyers**.

> [!PIEGE]
> Les 1,5 MW indiqués dans la présentation sont la puissance totale des génératrices. Les multiplier par la durée d’une année supposerait un fonctionnement à pleine puissance pendant toute l’année.

## Dimensionnement du compresseur

L’aspiration maintient les puits en dépression, tandis que le refoulement doit alimenter la tour en surpression. Après le choix du groupe, on confronte un calcul simplifié aux mesures du constructeur.

### Q1.4

> [!INDICATION]
> Placer les deux pressions relatives sur un axe dont le zéro correspond à la pression atmosphérique. Quelle distance sépare l’entrée de la sortie ?

> [!INDICATION]
> Comparer simultanément le débit et l’élévation de pression aux domaines du DT3. Sur le DR3, regarder la marge du point par rapport au bord de chaque plage.

#### Solution

**Rappel de cours sur les pressions relatives**

La pression relative est la différence entre la pression absolue du fluide et la pression atmosphérique. Quand on soustrait deux pressions relatives mesurées sur le même site, la référence atmosphérique s’élimine.

Le compresseur fait passer le gaz de −70 mbar à +80 mbar. Il faut déjà gagner 70 mbar pour revenir à la pression atmosphérique.

$$
\begin{aligned}
\Delta p &= p_{\mathrm{sortie}}-p_{\text{entrée}} \\
&= [80-(-70)]\,\mathrm{mbar} \\
&= 150\,\mathrm{mbar} \\
&= \boxed{0{,}150\,\mathrm{bar}}.
\end{aligned}
$$

D’après le DT3, le **compresseur centrifuge** convient à un grand débit et à une faible différence de pression. C’est le cas ici avec 800 m³/h et 0,150 bar.

Sur le DR3, repérer la graduation 800 juste à gauche de 1 000 sur l’axe du débit et tracer la verticale. Tracer ensuite l’horizontale de 0,150 bar, en dessous de la première grande graduation de 0,5 bar. Leur intersection donne le point de fonctionnement. La **référence 020** est la plus adaptée. Les références 008 et 031, voire 051, sont aussi envisageables, à la limite de leur plage de débit.

> [!PIEGE]
> L’axe des débits présente des graduations inégalement espacées. Pour placer 800, suivre les petites graduations entre 100 et 1 000.

### Q1.5

> [!INDICATION]
> Le DT4 affiche deux puissances dans la zone des résultats. Se demander laquelle le moteur doit fournir à l’arbre du compresseur.

#### Solution

On lit **11,1 kW de puissance mécanique absorbée** dans le DT4. Les 3,33 kW utiles indiqués dans la même zone correspondent à la puissance transmise au fluide dans le modèle.

Pour vérifier la lecture, on convertit la différence de pression en pascals et le débit en mètres cubes par seconde. Avec l’hypothèse de fluide incompressible, le rendement du DT4 relie les deux puissances.

$$
\begin{aligned}
P_{\mathrm{utile}} &= \Delta p\,Q \\
&= 15\,000\times\frac{800}{3\,600}\,\mathrm{W} \\
&\approx 3\,333\,\mathrm{W}.
\end{aligned}
$$

$$
\begin{aligned}
P_{\mathrm{abs}} &= \frac{P_{\mathrm{utile}}}{\eta} \\
&\approx \frac{3\,333}{0{,}30}\,\mathrm{W} \\
&\approx 11{,}1\,\mathrm{kW}.
\end{aligned}
$$

### Q1.6

> [!INDICATION]
> Utiliser la même abscisse pour les deux graphiques du DR1. Sur le second, chaque courbe correspond à une température d’entrée particulière.

> [!INDICATION]
> Pour pouvoir interpréter le signe de l’écart, écrire d’abord quelle puissance est retranchée à quelle autre.

#### Solution

Sur le premier graphique, on monte depuis 800 m³/h jusqu’à la courbe, puis on rejoint horizontalement l’axe des puissances. L’intersection est légèrement sous 14 kW, à **environ 13,7 kW**.

$$
\begin{aligned}
\Delta P &= P_{\text{mesurée}}-P_{\text{simulée}} \\
&\approx (13{,}7-11{,}1)\,\mathrm{kW} \\
&\approx \boxed{2{,}6\,\mathrm{kW}}.
\end{aligned}
$$

La valeur positive montre que **la simulation sous-estime la puissance nécessaire**. Un entraînement dimensionné au seul résultat de 11,1 kW serait insuffisant à ce débit.

Sur le second graphique, on suit la courbe en pointillés fins repérée 25 °C à droite. On projette son intersection avec la verticale à 800 m³/h sur l’axe des ordonnées. La **température de sortie est voisine de 60 °C**.

### Q1.7

> [!INDICATION]
> Confronter la variation mesurée à la liste des hypothèses qui précède la Q1.5. Quelles propriétés d’un gaz réel peuvent varier pendant une compression ?

#### Solution

Le gaz entre à 25 °C et sort vers 60 °C. L’écart, compté positivement lors d’un échauffement, est

$$
\begin{aligned}
\Delta\theta &= \theta_{\mathrm{s}}-\theta_{\mathrm{e}} \\
&\approx (60-25)\,{}^\circ\mathrm{C} \\
&\approx \boxed{35\,{}^\circ\mathrm{C}}.
\end{aligned}
$$

Le logiciel utilise une seule température de fluide, 25 °C. **Il ne prend pas en compte cet échauffement.** Le modèle retient également une masse volumique constante et un écoulement sans frottement. Dans le compresseur réel, la masse volumique du biogaz compressible dépend de sa température et de sa pression. Le travail de compression échauffe le gaz et les frottements dissipent de l’énergie.

Ces phénomènes expliquent les limites de la simulation. La mesure conduit à retenir **13,7 kW** au point étudié. Les courbes ne permettent pas de répartir précisément les 2,6 kW d’écart entre les différentes causes.

> [!PIEGE]
> Une compression peut échauffer le gaz même sans échange de chaleur avec l’extérieur. C’est l’hypothèse de température constante que la mesure invalide directement.

## Étude de la tour de désulfuration

On examine successivement la charge verticale, l’action du vent et leurs effets sur les fixations et le sol. Une force se mesure en newtons, un moment en newtons-mètres et une contrainte ou une pression en pascals.

### Q1.8

> [!INDICATION]
> Observer la disposition des douze fixations. Que devient la charge si chaque point en reprend la même part ?

#### Solution

Le schéma présente une charge centrée sur la tour et des ancrages répartis régulièrement. Dans ce cas de charge, les douze forces verticales ont la même intensité. Leur somme doit restituer les 151 kN.

$$
\begin{aligned}
nF_{\mathrm{g}} &= F_{\mathrm{total}} \\
F_{\mathrm{g}} &= \frac{F_{\mathrm{total}}}{n} \\
&= \frac{151}{12}\,\mathrm{kN} \\
&\approx \boxed{12{,}6\,\mathrm{kN}}.
\end{aligned}
$$

La masse de la tour et celle des éléments qu’elle contient sont soumises à la pesanteur. L’action transmise **par la tour à chaque fixation** est donc **verticale vers le bas**.

> [!METHODE]
> Identifier qui exerce l’action et qui la reçoit avant de dessiner une flèche. La réaction de l’appui sur la tour aurait le sens opposé.

### Q1.9

> [!INDICATION]
> Calculer la distance parcourue en une heure à cette vitesse, puis convertir cette distance en kilomètres. Comparer l’ordre de grandeur à celui d’une rafale de tempête.

#### Solution

En une heure il y a 3 600 secondes, et 1 000 mètres forment un kilomètre. Pour des valeurs numériques exprimées dans les unités indiquées en indice, la conversion s’écrit

$$
\begin{aligned}
v_{\mathrm{km/h}} &= v_{\mathrm{m/s}}\frac{3\,600}{1\,000} \\
&= 41{,}9\times3{,}6 \\
&= 150{,}84.
\end{aligned}
$$

Un vent de **150,8 km/h** est de l’ordre d’une rafale de forte tempête. Il est **très peu probable** qu’une telle vitesse soit atteinte ou dépassée à Éteignières, dans les Ardennes. Une probabilité chiffrée exigerait des relevés météorologiques.

### Q1.10

> [!INDICATION]
> La charge du DT5 est indiquée par mètre de hauteur. Visualiser le rectangle formé par la répartition uniforme et déterminer son centre.

#### Solution

**Rappel de cours sur une charge répartie**

Une charge linéique uniforme d’intensité $q$ sur une longueur $H$ peut être remplacée par une force unique. Son intensité est l’aire du rectangle de charge et son point d’application se trouve au milieu du segment chargé.

$$
\begin{aligned}
F_{\mathrm{v}} &= qH \\
&= 2{,}5\,\mathrm{kN/m}\times15\,\mathrm{m} \\
&= \boxed{37{,}5\,\mathrm{kN}}.
\end{aligned}
$$

La force est **horizontale, dans le sens du vent**, à 7,5 m au-dessus du pied de la tour. Le diamètre n’intervient plus puisque l’intensité par mètre est déjà donnée.

### Q1.11

> [!INDICATION]
> Depuis le point O, tracer la perpendiculaire à la droite portant la résultante. Quelle longueur obtient-on ?

#### Solution

Le moment mesure la tendance d’une force à provoquer une rotation. Sa valeur absolue est le produit de l’intensité par le bras de levier $d$, distance perpendiculaire du point à la ligne d’action. Ici, la force est horizontale et le bras de levier est vertical.

$$
\begin{aligned}
d &= \frac{H}{2} \\
&= 7{,}5\,\mathrm{m}.
\end{aligned}
$$

$$
\begin{aligned}
\lvert M_O\rvert &= F_{\mathrm{v}}\,d \\
&= 37{,}5\times7{,}5\,\mathrm{kN}\cdot\mathrm{m} \\
&= \boxed{281{,}25\,\mathrm{kN}\cdot\mathrm{m}}.
\end{aligned}
$$

Sur la vue de face du DT5, le vent de gauche à droite tend à faire tourner la tour dans le sens horaire.

### Q1.12

> [!INDICATION]
> Imaginer un très léger basculement de la tour dans le sens du vent. Quel bord de sa base perdrait le contact avec la dalle ?

#### Solution

Le moment calculé en Q1.11 tend à faire pivoter le pied de la tour. **Du côté exposé au vent**, le pied tend à se décoller du radier. La tour tire les ancrages vers le haut, avec un risque d’arrachement. **Du côté opposé**, le pied tend à s’enfoncer et appuie vers le bas sur le radier.

Ces deux séries de forces verticales agissent à distance les unes des autres. Elles traduisent l’effet de renversement de la poussée horizontale.

### Q1.13

> [!INDICATION]
> Sélectionner parmi les flèches de la simulation celle qui correspond à l’arrachement maximal. Examiner ensuite si chacun des deux efforts déjà présents augmente ou réduit la tension du tirant.

#### Solution

La plus grande flèche orientée vers le haut est repérée **25,8 kN** pour le vent seul. On choisit la traction comme sens positif.

| Effet sur le tirant étudié | Contribution (kN) |
|---|---:|
| Soulèvement dû au vent | +25,8 |
| Mise en tension initiale par serrage | +30,0 |
| Poids ramené à un point de fixation | −12,6 |

$$
\begin{aligned}
F_{\mathrm{tirant}} &= F_{\mathrm{arr}}+F_{\mathrm{serrage}}-F_{\mathrm{g}} \\
&\approx (25{,}8+30-12{,}6)\,\mathrm{kN} \\
&\approx \boxed{43{,}2\,\mathrm{kN}}.
\end{aligned}
$$

Le signe positif confirme une sollicitation **en traction**. La précontrainte correspond à la tension que la vis supporte déjà après le serrage.

### Q1.14

> [!INDICATION]
> La question porte sur un maximum local. Chercher l’extrémité supérieure de l’échelle du DT5 et repérer séparément la limite d’élasticité.

> [!INDICATION]
> Former le rapport qui indique combien de fois la contrainte calculée est contenue dans la limite d’élasticité. Comparer au minimum imposé avant d’arrondir.

#### Solution

L’échelle de la simulation de la fixation la plus sollicitée est en N/mm², unité équivalente au MPa. Le nombre $3{,}264\times10^2$ lu en haut de l’échelle donne une **contrainte maximale de 326,4 MPa**.

Le coefficient de sécurité vis-à-vis de la limite d’élasticité est sans dimension.

$$
\begin{aligned}
s &= \frac{R_{\mathrm{e}}}{\sigma_{\max}} \\
&= \frac{640}{326{,}4} \\
&\approx \boxed{1{,}96}.
\end{aligned}
$$

Le coefficient imposé fixe la contrainte admissible.

$$
\begin{aligned}
\sigma_{\mathrm{adm}} &= \frac{R_{\mathrm{e}}}{s_{\text{exigé}}} \\
&= \frac{640}{2}\,\mathrm{MPa} \\
&= 320\,\mathrm{MPa}.
\end{aligned}
$$

La contrainte locale dépasse la valeur admissible de 6,4 MPa. **Les tirants ne respectent pas le coefficient minimal de 2.** Augmenter le diamètre ou choisir un acier de limite d’élasticité supérieure permettrait de reprendre le dimensionnement. Il faudrait alors contrôler le nouveau maximum.

> [!PIEGE]
> Diviser 43 200 N par 460 mm² donne environ 94 MPa. C’est une contrainte moyenne sur la section filetée. Cette division ne rend pas compte des concentrations locales de contrainte que montre le DT5.

### Q1.15

> [!INDICATION]
> Chercher la plus grande valeur sur la carte située en bas du DT5. Utiliser la définition du pascal pour exprimer les deux pressions dans la même unité.

#### Solution

La répartition est inégale sous le radier. Le maximum se lit du côté où la tour appuie davantage sur la dalle, en haut à droite du plan. Un kilonewton par mètre carré vaut un kilopascal.

$$
\begin{aligned}
p_{\max} &= 39{,}3\,\mathrm{kN/m^2} \\
&= 39{,}3\,\mathrm{kPa}.
\end{aligned}
$$

$$
\begin{aligned}
p_{\mathrm{adm}} &= 0{,}2\,\mathrm{MPa} \\
&= 200\,\mathrm{kPa}.
\end{aligned}
$$

La pression admissible est plus de cinq fois supérieure au maximum relevé. **Le sol résiste dans la configuration étudiée.**

Pour une même force normale $F$ répartie sur une surface $S$, la pression moyenne vaut $p_{\mathrm{moy}}=F/S$. Si la pression était excessive, on pourrait **augmenter la surface du radier**, puis vérifier à nouveau la pression maximale sous l’effet du vent.

## Étude de la valorisation énergétique du biogaz par la cogénération

Pour chaque module, on suit les flux à travers le moteur, l’alternateur et les échangeurs. La frontière du système détermine les puissances à retenir pour le rendement global.

### Q1.16

> [!INDICATION]
> Dans le DR2, repérer les deux entrées du moteur, puis suivre la branche de l’alternateur et celle des échangeurs. Que reçoit l’usager à l’extrémité de chacune ?

> [!INDICATION]
> Utiliser le DR3 pour identifier ce qui sort encore du moteur après récupération de la chaleur. Distinguer les flux de matière et les transferts d’énergie.

#### Solution

Le moteur entraîne l’alternateur et chauffe le circuit de refroidissement ainsi que les gaz d’échappement. Ces deux chemins de l’énergie apparaissent sur le DR2.

| Flèche du diagramme | Information à porter sur la flèche |
|---|---|
| Première entrée du moteur | Biogaz, combustible qui apporte l’énergie chimique |
| Seconde entrée du moteur | Air, comburant qui apporte le dioxygène |
| Moteur → alternateur | Énergie mécanique de rotation |
| Alternateur → extérieur | Énergie électrique vers le réseau public Enedis |
| Moteur → échangeurs | Énergie thermique du refroidissement et des gaz d’échappement |
| Échangeurs → extérieur | Énergie thermique utile pour le traitement des lixiviats et le chauffage des serres |
| Échappement → extérieur | CO₂, CO, vapeur d’eau, oxydes d’azote, hydrocarbures imbrûlés, particules et chaleur résiduelle |
| Pertes du moteur, de l’alternateur et des échangeurs | Énergie dissipée sans utilisation |

La **cogénération** associe donc **production d’électricité et fourniture de chaleur utile** à partir d’un seul combustible. Elle valorise une partie de l’énergie qui serait dissipée par un groupe produisant uniquement de l’électricité.

### Q1.17

> [!INDICATION]
> Relever la ligne du bon combustible dans le DT8 et la colonne du bon module dans le DT7. Combiner les unités pour que le volume disparaisse.

#### Solution

Le biogaz à 65 % de méthane fournit **6,5 kWh/m³** (DT8). Le module n° 1 consomme **377,5 m³/h** à pleine charge (DT7).

**Rappel de cours sur le pouvoir calorifique**

Le pouvoir calorifique volumique $\mathrm{PCV}$ indique l’énergie libérée par unité de volume de combustible. Un volume $V$ fournit donc l’énergie $E=\mathrm{PCV}V$. En divisant par la durée de consommation, le volume devient un débit et l’énergie une puissance.

$$
\begin{aligned}
P_{\mathrm{gaz},1} &= \mathrm{PCV}\,Q_{\mathrm{gaz},1} \\
&= 6{,}5\times377{,}5\,\mathrm{kW} \\
&= 2\,453{,}75\,\mathrm{kW} \\
&\approx \boxed{2\,454\,\mathrm{kW}}.
\end{aligned}
$$

En une heure, les 377,5 m³ consommés fournissent 2 453,75 kWh. Le quotient de kilowattheures par des heures donne directement des kilowatts.

### Q1.18

> [!INDICATION]
> Sur le DR3, repérer la puissance à l’entrée de l’alternateur. Utiliser son rendement dans le DT7 pour trouver la puissance à sa sortie.

> [!INDICATION]
> Entourer tout le groupe de cogénération sur le schéma. Quelles puissances utiles traversent le contour vers les usagers ?

#### Solution

La puissance apportée par le biogaz est celle de la Q1.17. La branche supérieure du DR3 reçoit les **970 kW mécaniques** fournis par le moteur. L’alternateur en convertit 97,3 % en électricité.

$$
\begin{aligned}
P_{\text{él},1} &= \eta_{\mathrm{alt}}P_{\text{méc},1} \\
&= 0{,}973\times970\,\mathrm{kW} \\
&= 943{,}81\,\mathrm{kW}.
\end{aligned}
$$

La branche inférieure récupère la chaleur de deux sources. Les chiffres du DT7 sont déjà des puissances thermiques utiles.

$$
\begin{aligned}
P_{\mathrm{th},1} &= P_{\mathrm{refroidissement}}+P_{\text{échappement}} \\
&= (656+539)\,\mathrm{kW} \\
&= 1\,195\,\mathrm{kW}.
\end{aligned}
$$

| Case à renseigner sur le DR3 | Puissance à inscrire |
|---|---:|
| Biogaz à l’entrée du moteur | 2 454 kW |
| Sortie de l’alternateur | 944 kW |
| Sortie des échangeurs | 1 195 kW |

Le rendement global rapporte la somme des puissances utiles fournies aux usagers à la puissance consommée par le module.

$$
\begin{aligned}
\eta_1 &= \frac{P_{\text{él},1}+P_{\mathrm{th},1}}{P_{\mathrm{gaz},1}} \\
&= \frac{943{,}81+1\,195}{2\,453{,}75} \\
&\approx \boxed{87{,}2\,\%}.
\end{aligned}
$$

> [!PIEGE]
> Les 970 kW mécaniques sont transférés du moteur à l’alternateur à l’intérieur du groupe. Les ajouter aux deux sorties compterait deux fois l’énergie transformée en électricité et donnerait un rendement supérieur à 100 %.

### Q1.19

> [!INDICATION]
> Passer au module n° 2. Sur le DT9, conserver la même entrée de combustible dans les deux calculs et choisir les sorties utiles selon que la chaleur est récupérée ou perdue.

#### Solution

Le module n° 2 absorbe 1 300 kW. L’alternateur fournit 537 kW électriques et les échangeurs rendent disponibles 456 kW de chaleur. Si cette chaleur sert au site ou aux serres, la puissance utile atteint 993 kW.

$$
\begin{aligned}
\eta_{\mathrm{avec}} &= \frac{P_{\text{él},2}+P_{\mathrm{th},2}}{P_{\mathrm{gaz},2}} \\
&= \frac{993}{1\,300} \\
&\approx \boxed{76{,}4\,\%}.
\end{aligned}
$$

Sans récupération, la seule puissance utile est celle de l’alternateur.

$$
\begin{aligned}
\eta_{\mathrm{sans}} &= \frac{P_{\text{él},2}}{P_{\mathrm{gaz},2}} \\
&= \frac{537}{1\,300} \\
&\approx \boxed{41{,}3\,\%}.
\end{aligned}
$$

Pour la même consommation et la même puissance électrique, **le rendement gagne environ 35,1 points**.

> [!METHODE]
> La différence de deux rendements exprimés en pourcentage se donne en points. On peut la contrôler directement en divisant la puissance thermique récupérée par la puissance du combustible.

### Q1.20

> [!INDICATION]
> Lire l’en-tête de la colonne des facteurs d’émission du DT8. Quelle énergie fournit le combustible en une heure de fonctionnement du module n° 2 ?

> [!INDICATION]
> Examiner ensuite le devenir du méthane produit par les déchets si on le laisse s’échapper. Quelle autre ressource faudrait-il consommer pour produire la même énergie utile ?

#### Solution

Les deux scénarios du DT9 fournissent 1 300 kW à l’entrée du moteur. Sur une heure, l’énergie commune de référence est

$$
\begin{aligned}
E_{\mathrm{comb}} &= P_{\mathrm{comb}}\,t \\
&= 1\,300\times1\,\mathrm{kWh} \\
&= 1\,300\,\mathrm{kWh}.
\end{aligned}
$$

Le facteur d’émission $f$ est une masse de CO₂ par kilowattheure fourni par le combustible. La relation $m=fE_{\mathrm{comb}}$ donne pour le gaz naturel

$$
\begin{aligned}
m_{\mathrm{CO_2}}(\text{gaz naturel}) &= 0{,}206\times1\,300\,\mathrm{kg} \\
&= 267{,}8\,\mathrm{kg}.
\end{aligned}
$$

Pour le biogaz, on obtient

$$
\begin{aligned}
m_{\mathrm{CO_2}}(\text{biogaz}) &= 0{,}270\times1\,300\,\mathrm{kg} \\
&= 351\,\mathrm{kg}.
\end{aligned}
$$

**À l’échappement, le biogaz rejette davantage de CO₂**, environ 351 kg contre 268 kg en une heure. Pour apprécier l’intérêt du captage, il faut aussi regarder ce qui se passerait sans lui. Les déchets continueraient à produire du méthane qui s’échapperait dans l’atmosphère. D’après la donnée de l’épreuve, à masse égale ce méthane a un potentiel de réchauffement global 25 fois supérieur à celui du CO₂.

La combustion du méthane capté évite son rejet direct et fournit à la fois électricité et chaleur en économisant du gaz naturel fossile. **Ces deux effets expliquent l’intérêt de la valorisation.**

> [!PIEGE]
> Le facteur 25 compare des masses égales de deux gaz différents. Il ne s’applique à aucune des deux masses de CO₂ calculées. Un bilan climatique chiffré complet nécessiterait notamment de connaître la masse de méthane dont le rejet est évité.

## Analyse des flux d’énergie sur le réseau de chaleur pour différentes configurations

La bouteille de découplage met en relation le circuit primaire des producteurs de chaleur et le circuit secondaire des utilisateurs. Elle permet aux deux circuits de fonctionner à des débits différents. L’eau qu’elle contient constitue aussi une réserve d’énergie.

### Q1.21

> [!INDICATION]
> Identifier sur le DT10 les piquages les plus chauds. Suivre d’abord une boucle complète du côté du moteur, puis une boucle complète du côté du bassin.

> [!INDICATION]
> Repérer dans quelle partie de chaque boucle l’eau gagne de l’énergie et dans quelle partie elle en cède. En déduire la couleur de chaque tronçon du DR4.

#### Solution

Le moteur cède de la chaleur à l’eau dans l’échangeur primaire E_M1. L’eau rejoint alors le haut de la bouteille, où l’eau la plus chaude, moins dense, s’accumule. Le bassin prélève de la chaleur à l’eau dans l’échangeur secondaire E_Bb. Son retour se fait vers le bas de la bouteille.

Voici les flèches à reporter sur le DR4, en suivant les repères des deux branches supérieures du schéma.

| Circuit et couleur | Trajet fléché |
|---|---|
| Moteur 1, **rouge** | Sortie de E_M1 → débitmètre Q_M1 → thermomètre θA_M1 → entrée haute gauche de la bouteille |
| Moteur 1, **bleu** | Sortie basse gauche de la bouteille → thermomètre θR_M1 → pompe P_M1 → entrée de E_M1 |
| Bassin biologique, **rouge** | Sortie haute droite de la bouteille → pompe P_Bb → débitmètre Q_Bb → thermomètre θD_Bb → entrée de E_Bb |
| Bassin biologique, **bleu** | Sortie de E_Bb → thermomètre θR_Bb → entrée basse droite de la bouteille |

> [!METHODE]
> Vérifier la continuité des deux boucles. En haut, le primaire alimente la bouteille et le secondaire la quitte. En bas, les sens s’inversent. La pompe du moteur 1 se trouve sur le retour bleu, celle du bassin sur le départ rouge.

### Q1.22

> [!INDICATION]
> Comparer séparément chaque récepteur avant et après l’arrêt. Entre le débit et l’écart de température départ-retour, quelle grandeur varie le plus ?

> [!INDICATION]
> Additionner ensuite les puissances de chaque côté de la bouteille. Que devient son contenu énergétique si les récepteurs prélèvent plus que ce que fournit le primaire ?

#### Solution

| Récepteur | Puissance avant (kW) | Puissance après (kW) | Débit avant (m³/h) | Débit après (m³/h) |
|---|---:|---:|---:|---:|
| Bassin biologique | 260 | 131 | 28,7 | 14,4 |
| Évapo-concentrateur | 490 | 245 | 64,8 | 32,9 |
| Serres | 127 | 64 | 9,5 | 4,7 |
| **Total** | **877** | **440** | **103,0** | **52,0** |

**Rappel de cours sur la puissance thermique**

Pour l’eau qui traverse un échangeur, la puissance cédée dépend du débit massique $\dot m$, de la capacité thermique massique de l’eau $c_p$ et de la baisse de température entre départ et retour.

$$
P_{\mathrm{th}}=\dot m\,c_p(\theta_{\mathrm{D}}-\theta_{\mathrm{R}}).
$$

Pour une même eau, le débit massique est proportionnel au débit volumique. Au bassin par exemple, le départ et le retour passent de 81,2 et 73,4 °C à 80,5 et 72,7 °C. Leur écart reste de 7,8 °C, tandis que le débit passe de 28,7 à 14,4 m³/h. La puissance est donc pratiquement divisée par deux. On observe la même tendance sur les deux autres branches. **Le technicien agit sur les débits en pilotant les circulateurs.**

Avant l’arrêt, les moteurs apportent ensemble 927 kW, soit 540 kW et 387 kW, pour 877 kW prélevés. Juste après, le moteur 1 et la chaudière sont à l’arrêt. Le bilan des puissances indiquées devient

$$
\begin{aligned}
P_{\mathrm{bilan}} &= P_{\text{générateurs}}-P_{\text{récepteurs}} \\
&= 387\,\mathrm{kW}-(131+245+64)\,\mathrm{kW} \\
&= \boxed{-53\,\mathrm{kW}}.
\end{aligned}
$$

Le secondaire puise 53 kJ par seconde dans la réserve de la bouteille. L’inertie thermique des récepteurs atténue les effets de la baisse de puissance. **Le régime reste temporaire** car l’eau de départ se refroidit vers la limite de 50 °C (DT11).

### Q1.23

> [!INDICATION]
> Sur le modèle du DT11, distinguer la donnée liée à la géométrie de la bouteille des deux entrées qui dépendent des matériels en service.

> [!INDICATION]
> Repérer en ordonnée la limite de fonctionnement du secondaire. Rejoindre la courbe, puis projeter le point obtenu sur l’axe des temps et vérifier son unité.

#### Solution

Le **volume de la bouteille, 1,5 m³**, est un paramètre interne de construction. À déficit de puissance donné, une masse d’eau plus importante met plus de temps à se refroidir d’un degré.

Le tableau n° 2 justifie les deux paramètres externes du modèle.

| Entrée du DT11 | Justification après l’arrêt du moteur 1 |
|---|---|
| **387 kW fournis** | Seul le moteur 2 fonctionne. |
| **440 kW absorbés** | Le bassin prélève 131 kW, l’évapo-concentrateur 245 kW et les serres 64 kW. |

L’eau part d’environ 79,1 °C. L’horizontale d’ordonnée 50 °C rencontre la droite décroissante un peu avant la graduation 2 500 s. On lit environ **2 470 s**.

$$
\begin{aligned}
t_{\mathrm{lim}} &\approx \frac{2\,470}{60}\,\mathrm{min} \\
&\approx 41{,}2\,\mathrm{min}.
\end{aligned}
$$

Le délai maximal avant le démarrage de la Biochaude est **d’environ 41 min après l’arrêt du moteur 1**.

### Q1.24

> [!INDICATION]
> Identifier le nouvel événement qui fixe l’origine du temps sur le DT12. Lire l’abscisse du point correspondant à la température optimale.

> [!INDICATION]
> Comparer les deux puissances placées à l’entrée du modèle. Si le réglage reste inchangé une fois la température souhaitée atteinte, dans quel sens évoluera-t-elle ?

#### Solution

Le DT12 décrit la phase où la chaudière vient d’être mise en service, pour une eau au départ à 51 °C. Le moteur 2 et la chaudière apportent désormais 664 kW, alors que les récepteurs prélèvent toujours 440 kW. La réserve d’énergie se reconstitue.

En partant de 85 °C en ordonnée, on rejoint la droite montante puis on descend sur l’axe des temps entre 1 000 et 1 200 s. La lecture donne **environ 1 135 s**.

$$
\begin{aligned}
t_{85} &\approx \frac{1\,135}{60}\,\mathrm{min} \\
&\approx 18{,}9\,\mathrm{min}.
\end{aligned}
$$

Le réseau retrouve donc 85 °C **environ 19 min après le démarrage de la chaudière**. À réglage inchangé, la production excéderait encore les prélèvements de 224 kW. Le technicien peut **réduire la puissance de la Biochaude**. Si les utilisateurs ont besoin de plus de chaleur, il peut aussi rétablir progressivement leurs débits jusqu’à équilibrer les puissances.

> [!PIEGE]
> Les courbes ont des origines différentes. Le DT11 mesure le délai pour atteindre la limite basse après l’arrêt du moteur. Le DT12 mesure la durée de remise en température après le démarrage de l’appoint.

## Synthèse de la partie 1

### Q1.25

> [!INDICATION]
> Relier les résultats précédents à trois décisions d’exploitation. Quelle production privilégier en régime normal, comment gagner du temps lors d’une panne et comment stabiliser ensuite le réseau ?

#### Solution

Pour valoriser au mieux le biogaz, l’exploitant privilégie **les moteurs de cogénération**. Ils alimentent le réseau électrique et fournissent de la chaleur au traitement des lixiviats et aux serres. La chaudière Biochaude offre un appoint souple lorsque la production thermique des moteurs est insuffisante.

La disponibilité du gaz et sa teneur en méthane varient. Le technicien adapte donc les débits des récepteurs à la puissance thermique disponible. Après l’arrêt du moteur 1, cette action ramène la demande de 877 à 440 kW. La bouteille compense temporairement le déficit et les récepteurs évoluent lentement grâce à leur inertie thermique.

Le technicien surveille le départ secondaire pour **engager l’appoint avant de passer sous 50 °C**, puis corrige le réglage à 85 °C. Il maintient ainsi le service tout en poursuivant la production combinée du moteur disponible.

## Partie 2 — Gestion climatique des serres

**Acquisition et transmission de la température ambiante**

La sonde mesure une température, mais l’automate reçoit un nombre. On suit les transformations de l’information, puis on utilise le diagramme d’états pour reconstituer les ordres envoyés aux aérothermes.

### Q2.1

> [!INDICATION]
> Partir de la sortie du conditionneur et lire le nom de chaque bloc du DR4. À quel endroit la grandeur électrique est-elle codée en valeurs discrètes ?

#### Solution

La Pt100 est une sonde de platine dont la résistance vaut 100 Ω à 0 °C et évolue avec la température. Le conditionneur transforme cette résistance variable en un courant de boucle. Une résistance fixe placée dans la boucle fournit une tension proportionnelle au courant selon la loi d’Ohm $U=RI$.

**Rappel de cours sur les signaux**

Une grandeur analogique peut varier continûment dans sa plage de mesure. Une conversion analogique-numérique associe à la tension mesurée l’une des valeurs d’un ensemble de codes. Le passage du courant à la tension conserve donc la nature analogique de l’information.

| Étiquette du DR4 | Support | Nature |
|---|---|---|
| Après le conditionneur | **Courant** de 4 à 20 mA | **Analogique** |
| Après le convertisseur courant-tension | **Tension** | **Analogique** |
| Après le convertisseur analogique-numérique, avant l’interface du bus | **Nombre** représentant la température | **Numérique** |

> [!PIEGE]
> Le convertisseur analogique-numérique réalise le codage de la mesure. Le bus CAN désigne ici le réseau de communication qui transporte ensuite les données codées.

### Q2.2

> [!INDICATION]
> Travailler sur la courbe du haut du DR5. Calculer l’amplitude totale de la variation, puis l’erreur résiduelle autorisée autour de la valeur finale.

> [!INDICATION]
> La courbe est décroissante. Par quel côté entre-t-elle dans la bande de tolérance ? Comparer ensuite le temps lu à la durée du cycle visible en bas du DR5.

#### Solution

L’échelon fait passer la sonde de 77,9 °C à 1,7 °C. La valeur absolue de la variation est

$$
\begin{aligned}
\Delta S &= \lvert\theta_{\mathrm{f}}-\theta_{\mathrm{i}}\rvert \\
&= \lvert1{,}7-77{,}9\rvert\,{}^\circ\mathrm{C} \\
&= 76{,}2\,{}^\circ\mathrm{C}.
\end{aligned}
$$

Le temps de réponse à 5 % est le délai à partir duquel l’écart à la valeur finale reste inférieur ou égal à 5 % de l’amplitude de l’échelon. Ici, l’écart toléré est de 3,81 °C. La sonde refroidit et s’approche de la valeur finale par valeurs supérieures. On utilise donc la borne haute de la bande.

$$
\begin{aligned}
\theta_{5\,\%} &= \theta_{\mathrm{f}}+0{,}05\,\Delta S \\
&= (1{,}7+0{,}05\times76{,}2)\,{}^\circ\mathrm{C} \\
&= \boxed{5{,}51\,{}^\circ\mathrm{C}}.
\end{aligned}
$$

Sur le DR5, on trace l’horizontale à environ 5,5 °C, puis la verticale qui passe par son intersection avec la courbe. L’abscisse est voisine de **24 s**. La courbe reste ensuite dans la bande.

En bas du DR5, le cycle de chauffage s’étend sur plusieurs centaines de secondes. **La sonde est suffisamment rapide à cette échelle**, même si le délai de l’ensemble du chauffage doit être pris en compte pour régler les seuils.

### Q2.3

> [!INDICATION]
> Utiliser le DT15 pour choisir l’identificateur de zone, puis numéroter les octets à partir du début du champ de données. Vérifier lequel des deux octets est de poids fort.

> [!INDICATION]
> Développer le mot en puissances de 16 avant d’appliquer la loi de conversion affine.

#### Solution

L’identificateur **0B6h** correspond à la zone 1. Le champ de données de cette trame est **30 19 14 2B 66 00 00 00** en hexadécimal. Le premier octet représente l’humidité. Les octets 2 et 3 représentent la température ambiante, les deux suivants celle de l’eau.

Le poids fort arrive en premier. On juxtapose donc 19 et 14 dans cet ordre pour former le mot **$(1914)_{16}$**. Chaque rang vers la gauche multiplie le poids d’un chiffre par 16.

$$
\begin{aligned}
N &= 1\times16^3+9\times16^2+1\times16+4 \\
&= 4\,096+2\,304+16+4 \\
&= 6\,420.
\end{aligned}
$$

En appliquant au nombre décimal l’échelle et le décalage du DT15, on obtient

$$
\begin{aligned}
T_{\mathrm{amb},1} &= (0{,}01N-50)\,{}^\circ\mathrm{C} \\
&= (0{,}01\times6\,420-50)\,{}^\circ\mathrm{C} \\
&= \boxed{14{,}2\,{}^\circ\mathrm{C}}.
\end{aligned}
$$

> [!METHODE]
> Pour vérifier la conversion par octets, le premier vaut 25 en décimal et le second 20. Un décalage d’un octet multiplie le premier par 256. On retrouve 6 420 en ajoutant ensuite 20.

## Commande de chauffage par aérothermes

### Q2.4

> [!INDICATION]
> Commencer au point initial du diagramme d’états DT14. Dans chaque état, ne surveiller que les conditions inscrites sur les flèches qui en sortent.

> [!INDICATION]
> Projeter chaque franchissement utile sur les deux axes de commande du DR5. Recopier les valeurs indiquées dans le nouvel état jusqu’à la transition suivante.

#### Solution

**Rappel de cours sur un diagramme d’états**

Un état reste actif tant qu’aucune de ses transitions de sortie n’est franchie. Deux températures ambiantes identiques, l’une en phase de refroidissement et l’autre en phase de réchauffement, peuvent donc correspondre à des ordres différents.

Sur le DR5, le circulateur et la ventilation sont initialement au repos. L’axe horizontal est gradué de 60 s en 60 s. Les trois instants de commutation suivants sont approximatifs.

| Temps sur le DR5 | Transition ou état | CIRCU | VENTIL |
|---|---|---:|---:|
| Du début à environ 100 s | Repos, en attente de la demande de chauffage | 0 | 0 |
| De 100 à 200 s environ | L’air passe sous 14 °C. L’eau circule et réchauffe les aérothermes. | 1 | 0 |
| De 200 à 400 s environ | Le retour d’eau dépasse 60 °C. L’air chaud est propulsé. | 1 | 1 |
| Au-delà d’environ 400 s | L’air dépasse 16 °C. L’automate revient au repos. | 0 | 0 |

Le tracé comporte donc **un créneau haut de 100 à 400 s environ pour CIRCU** et **un créneau haut de 200 à 400 s environ pour VENTIL**. Les deux commandes descendent au même instant. Les durées en chauffage de l’eau et en propulsion restent toutes deux inférieures aux 15 min du délai de défaut, soit 900 s.

> [!PIEGE]
> Au début du cycle, l’air franchit 16 °C en refroidissant. Aucune transition ne quitte le repos sur cet événement. De même, quand l’air repasse au-dessus de 14 °C pendant la chauffe, la ventilation continue.

### Q2.5

> [!INDICATION]
> Au démarrage du circulateur, comparer la température de retour de l’eau à celle qu’elle atteint en régime établi. Que souffleraient les ventilateurs s’ils démarraient immédiatement ?

#### Solution

Le circulateur amène l’eau chaude jusqu’aux échangeurs des aérothermes. Au début du cycle, l’eau de retour est encore froide. Attendre que **le retour dépasse 60 °C** laisse le temps au circuit de se réchauffer et évite de **souffler de l’air froid sur les cultures**.

Pour la température ambiante, le démarrage a lieu sous 14 °C et l’arrêt au-dessus de 16 °C. La commande présente donc une **hystérésis de 2 °C**. Une petite oscillation autour de 14 °C ne suffit pas à arrêter le chauffage qui vient de démarrer. Cela limite les commutations répétées.

## Stockage des messages d’alarme

### Q2.6

> [!INDICATION]
> Compter d’abord les échantillons d’un message à partir de sa durée. Tenir compte du nombre de canaux, de la taille de chaque échantillon puis du nombre de messages.

#### Solution

**Rappel de cours sur un enregistrement numérique**

La fréquence d’échantillonnage $f_{\mathrm{e}}$ indique le nombre d’échantillons prélevés par seconde et par canal. Pour obtenir le nombre d’octets, on la multiplie par la durée $t$, le nombre de canaux $n$ et le nombre d’octets $b$ par échantillon.

Ici, le son est mono et chaque échantillon occupe 8 bits, soit un octet. Pour un message de 10 s, on trouve

$$
\begin{aligned}
S_1 &= f_{\mathrm{e}}\,t\,n\,b \\
&= 8\,000\times10\times1\times1\,\mathrm{octets} \\
&= 80\,000\,\mathrm{octets}.
\end{aligned}
$$

Les quatre messages occupent donc

$$
\begin{aligned}
S_4 &= 4S_1 \\
&= \boxed{320\,000\,\mathrm{octets}}.
\end{aligned}
$$

En divisant par 1 024 octets par kibioctet, on trouve **312,5 Kio**. En convention décimale, on obtient 320 ko. **Les 512 ko suffisent dans les deux conventions.**

> [!PIEGE]
> Le codage sur huit bits est déjà pris en compte par le facteur d’un octet par échantillon. Multiplier encore par huit donnerait une taille en bits.

## Synthèse de la partie 2

### Q2.7

> [!INDICATION]
> Traduire la consigne et sa tolérance en deux limites. Regarder les températures extrêmes atteintes sur le DR5, y compris après le changement d’état des commandes.

> [!INDICATION]
> Observer le sens de variation de la température au moment de chaque commutation. Dans quel sens déplacer chaque seuil pour anticiper le retard thermique ?

#### Solution

L’exigence de 15 °C à 1 °C près impose de maintenir l’air **entre 14 et 16 °C**. La chaîne d’acquisition transmet à l’automate les mesures des deux zones. En zone 1, la valeur ponctuelle de 14,2 °C décodée en Q2.3 appartient bien à cette plage. Il reste à contrôler le cycle complet.

- **Au démarrage**, la température passe sous 14 °C et déclenche le circulateur. Pendant que l’eau réchauffe les échangeurs, l’air continue à se refroidir. Le minimum du DR5 est inférieur à la limite basse.
- **À l’arrêt**, la ventilation cesse lorsque la température dépasse 16 °C. La chaleur déjà transférée conduit encore à une hausse de la température sur le relevé.

**Les réglages ne garantissent pas le respect de l’exigence.** Il faut démarrer plus tôt en relevant le seuil bas et couper plus tôt en abaissant le seuil haut. Un écart entre ces deux seuils reste nécessaire pour limiter les commutations. On vérifiera sur un nouveau relevé que les extrema restent dans la plage prescrite.

En cas de défaut prolongé, le diagramme d’états prévoit une alarme et le transmetteur GSM peut avertir le responsable. Cette protection ne corrige pas les excursions de température d’un cycle normal.

## Bilan

- **Lire un graphique** en identifiant les axes, la grandeur qui sélectionne la courbe et l’origine du temps. Cette méthode sert autant pour le compresseur que pour la bouteille et la sonde.
- **Vérifier une exigence** avec la grandeur réellement demandée. La contrainte locale des tirants conduit à un coefficient de 1,96, insuffisant. La pression maximale de 39,3 kPa reste admissible pour le sol.
- **Faire un bilan** en délimitant le système. Pour le rendement, on additionne les sorties utiles. Pour une réserve thermique, le signe de la différence entre puissances entrante et sortante indique si elle se charge ou se décharge.
- **Distinguer consigne et résultat mesuré**. Une sonde assez rapide et une commande conforme au diagramme d’états peuvent coexister avec un dépassement de température. Il faut valider les seuils sur un cycle complet, en tenant compte de l’inertie.
