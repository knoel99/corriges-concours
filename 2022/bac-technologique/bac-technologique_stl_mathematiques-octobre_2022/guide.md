# Bac technologique STL — Biochimie, biologie et biotechnologies 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | DeepSeek V4.1 Flash via Fireworks Nexus | high · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/972d10cc8420c50efdb01d1ee1245c79034e680e#diff-c1a6f15e25ec3d69345edf226bee28b080dee856f0a04fd346cc3bf5c2bbe5ee) |

## Présentation du sujet

Épreuve d'enseignement de spécialité de la série STL, spécialité « Biochimie, biologie et biotechnologies », session 2022 (code 22-TL3BNC1, durée 3 h, calculatrice autorisée). Thème unique : **l'utilisation de la toxine de *Bacillus thuringiensis* (toxine Bt) dans l'agriculture**, traitée sous ses deux stratégies — la pulvérisation du biopesticide bactérien (agriculture biologique) et le maïs transgénique producteur de la toxine (agriculture conventionnelle).

**Découpage et notions mobilisées** — deux parties, **16 questions** avec **système de choix par compétences** :

- **Partie I — Questionnement scientifique et technologique** (2 h 30 indicatives) :
  - **1. Sélection et production de *B. thuringiensis* à grande échelle** (Q1–Q6) : microbiologie de base — cycle de vie des bactéries sporogènes (sporulation, germination), coloration de Gram, isolement d'une souche sur milieu sélectif (chauffage, L-sérine), courbe de croissance en bioréacteur et sporulation ;
  - **2. Dosage de la toxine par ELISA** (Q7–Q11) : immunologie — méthode immuno-enzymatique « sandwich », rôle de la solution d'arrêt, exploitation quantitative par proportionnalité (une seule question de calcul, Q9, compétence C2), organigramme de production ;
  - **3. Plantes productrices de la toxine** (Q12–Q15) : biotechnologies — enzymes de restriction et extrémités cohésives, vecteur recombiné et marqueurs de sélection, vecteur de clonage « vide ».
- **Partie II — Question de synthèse** (30 min indicatives) : **Q16**, argumentaire scientifique sur l'expérimentation de démoustication en Camargue par *B. thuringiensis israelensis* et l'avis négatif du CSPNB (2012).

**Le système de choix doit être lu avant de commencer** : trois questions parmi Q1\*–Q4\* (C1, 3 points), Q9 obligatoire (C2, 1 point), trois parmi Q5\*\*, Q7\*\*, Q13\*\*, Q15\*\* (C3, 5 points), quatre parmi Q6\*\*\*, Q8\*\*\*, Q10\*\*\*, Q12\*\*\*, Q14\*\*\* (C4, 5 points), Q11 et Q16 obligatoires (C5, 5 points), C6 (1 point) évaluant l'écrit sur l'ensemble de la copie. En 3 h, ne pas viser les seize questions : choisir tôt, dans chaque famille à astérisques, les questions que l'on sait traiter, et **garder du temps pour Q11 et Q16** (obligatoires et lourdement notées, compétence C5). Le corrigé traite **les seize questions**, pour la révision comme pour le choix.

**Difficulté et questions abordables** — Certaines questions se complètent. Q10, par exemple, croise les observations de Q5 et les résultats de Q9. Les questions de lecture directe et de calcul (Q2, Q3, Q4, Q8, Q9) s'appuient sur des données explicites. Prévoir du temps pour les schémas de Q7 et Q13 et l'organigramme de Q11.

## Partie I — Questionnement scientifique et technologique

**Rappel de cours** : *Bacillus thuringiensis* est un **bacille à Gram positif sporogène**. Une bactérie sporogène alterne deux formes : la **forme végétative** (qui se multiplie par scissiparité tant que le milieu est riche) et la **spore** (forme de résistance différenciée quand le milieu s'épuise, qui ne se multiplie pas et ne fixe pas les colorants de la coloration de Gram). Une courbe de croissance en bioréacteur (logarithme de la concentration de bactéries en fonction du temps) montre : phase de latence, **phase exponentielle** (multiplication maximale), **phase stationnaire** (concentration bactérienne globalement stable) et phase de déclin. Le document 1 propose l'épuisement du milieu comme cause possible de la sporulation.

### 1. Sélection et production de *Bacillus thuringiensis* à grande échelle

Cette première section enchaîne : lecture du cycle de vie (Q1), justification expérimentale de deux étapes d'isolement — le chauffage (Q2) et le milieu sélectif (Q3, Q4) — puis exploitation de la courbe de croissance et des observations microscopiques (Q5, Q6).

### Q1
> [!INDICATION]
> Le document 1 donne les deux définitions à utiliser : ce qui se passe quand les conditions deviennent défavorables, et ce qui se passe quand elles redeviennent favorables. Chaque étape numérotée de la figure correspond à l'une des deux transitions du cycle.

> [!INDICATION]
> Suivre chaque flèche bleue du document 1 et comparer la forme de départ à celle d'arrivée.

#### Solution
Le texte du document 1 fournit les deux transitions du cycle : « la sporulation des bactéries se produit lorsque les conditions environnantes deviennent défavorables, par exemple lorsque les éléments nutritifs sont épuisés », et « la germination des spores est spontanée lorsque les conditions environnantes deviennent favorables ». Sur la figure, la flèche 1 part des formes végétatives et la flèche 2 part de la spore libérée.

- **Étape 1 : la sporulation.** Sous forme végétative, la bactérie répond à l'épuisement du milieu (disparition des éléments nutritifs) en différenciant une **spore**, forme de résistance non multiplicatrice. L'introduction du sujet ajoute un critère d'identification : « la spore ne fixe pas les colorants de la coloration Gram », en raison de la structure de sa paroi.
- **Étape 2 : la germination.** Lorsque les conditions redeviennent favorables (nutriments de nouveau disponibles), la spore **germe spontanément** et redonne une bactérie sous forme végétative, qui reprend ses multiplications et referme le cycle.

**Réponse : étape 1 = sporulation (forme végétative → spore, conditions défavorables) ; étape 2 = germination (spore → forme végétative, conditions favorables).**

> [!METHODE]
> Pour analyser un cycle, relier le sens de chaque flèche à la définition correspondante.

### Q2
> [!INDICATION]
> Question « montrer que » : raisonner en deux temps sur les deux formes de la bactérie — comparer la température du traitement aux indications de résistance données dans la remarque du document 2.

> [!INDICATION]
> Conclure en termes de survie : après chauffage, quelles cellules restent vivantes et capables de se multiplier dans le milieu ?

#### Solution
Le traitement appliqué à la suspension de terre est un **chauffage à 80 °C pendant 15 min**. La remarque du document 2 donne les deux données de résistance thermique :

- « les formes végétatives de *Bacillus thuringiensis* sont détruites au-delà d'une température supérieure à 60 °C » ;
- « les formes sporulées et certaines autres bactéries du sol résistent à des températures supérieures à 80 °C ».

Or 80 °C est nettement **au-dessus du seuil de 60 °C** : au cours des 15 min de traitement, **toutes les formes végétatives** de *B. thuringiensis* présentes dans la suspension sont détruites. La même température est en revanche **à la portée des formes sporulées**, qui **résistent** au traitement.

**Le chauffage sélectionne donc les formes sporulées de *B. thuringiensis*.** Cette sélection n'est pas spécifique de l'espèce puisque, d'après le document 2, certaines autres bactéries du sol résistent aussi au chauffage.

> [!METHODE]
> Distinguer la sélection d'une forme bactérienne de celle d'une espèce. Vérifier la portée de chaque donnée du document.

> [!PIEGE]
> L'observation de colonies à l'œil nu se distingue de celle des spores au microscope.

### Q3
> [!INDICATION]
> « Étudier la pureté » : compter les types de colonies décrits dans le document 2c et se demander si plusieurs morphologies signifient plusieurs espèces.

#### Solution
Dans le **milieu A** (sans L-sérine), l'observation après 24 h à 37 °C révèle **plusieurs types différents de colonies** :

- des colonies de **4 mm**, plates, crémeuses, à surface rugueuse et à bords irréguliers, caractéristiques de *Bacillus thuringiensis* d'après le document 2c,
- des colonies de **5 mm**, de type R, ternes, sèches et à bords irréguliers.

La présence de **deux morphologies distinctes** suggère que plusieurs populations bactériennes coexistent, ce qui est compatible avec la survie d'autres bactéries du sol mentionnée dans le document 2. L'aspect des colonies ne permet pas à lui seul de dénombrer les espèces.

**L'échantillon de terre paraît donc impur.**

> [!METHODE]
> L'aspect des colonies donne un premier indice de pureté. Des espèces différentes peuvent présenter le même aspect, et une même espèce peut présenter plusieurs aspects.

### Q4
> [!INDICATION]
> Faire le tableau des différences entre les résultats des milieux A et B, puis identifier la seule différence de **composition** entre les deux milieux (document 2b) : c'est elle qui explique la différence d'observation.

#### Solution
**Comparaison des résultats** :

- **Milieu A** (sans L-sérine) : **plusieurs types de colonies** (4 mm et 5 mm) ;
- **Milieu B** (avec **0,2 mmol de L-sérine** par litre) : **un seul type de colonies**, aux caractéristiques de *B. thuringiensis* (4 mm, plate, crémeuse, surface rugueuse, bords irréguliers).

La seule différence de composition entre les deux milieux est la présence de **L-sérine** dans le milieu B (document 2b). Seul le type de colonies de 4 mm y est observé.

Ces observations suggèrent un **rôle sélectif de la L-sérine** dans les conditions étudiées. Elle semble inhiber le développement du second type de colonies sans empêcher celui du type caractéristique de *B. thuringiensis*. L'uniformité d'aspect sur le milieu B ne suffit pas à prouver la pureté de la culture.

> [!METHODE]
> Comparer les compositions et les observations des deux milieux. Limiter la conclusion aux types de colonies décrits dans le document.

### Q5
> [!INDICATION]
> Le critère d'identification de la spore est donné dès la page d'introduction du sujet : à la coloration de Gram, la spore ne fixe pas les colorants. Chercher, sur les deux photographies du document 4, où ce critère apparaît.

> [!INDICATION]
> Pour l'hypothèse : relier la position du prélèvement sur la courbe de croissance (document 3) à l'état du milieu de culture, puis au déclencheur de la sporulation donné par le document 1.

#### Solution
**Identification** — Le **prélèvement 2** montre des zones ovales claires à l'intérieur des bacilles violets (document 4). Ce sont des spores, qui ne fixent pas les colorants de Gram d'après l'énoncé. Les bacilles du prélèvement 1 ont au contraire un aspect homogène, caractéristique des formes végétatives.

**Hypothèse expliquant l'apparition des spores** — Sur la courbe du document 3, le prélèvement 1 se situe sur la partie ascendante, en phase exponentielle. Le prélèvement 2 se situe **au début du déclin**, sur la partie descendante après le plateau stationnaire. Les nutriments ont pu s'épuiser en fin de croissance. D'après le document 1, ces conditions défavorables peuvent expliquer la sporulation observée dans le prélèvement 2.

> [!METHODE]
> Croiser trois documents pour une question de ce type : le critère microscopique (introduction / document 4), la position dans la courbe de croissance (document 3) et le déclencheur physiologique (document 1). Une hypothèse en biologie s'appuie toujours sur un mécanisme documenté.

### Q6
> [!INDICATION]
> L'introduction du sujet donne le moment de production de la toxine : « principalement lors de la phase de sporulation ». Traduire la sporulation en phase de croissance grâce à Q5, puis comparer les deux phases du point de vue de la quantité de toxine récupérable.

#### Solution
L'introduction du sujet indique que *Bacillus thuringiensis* « produit la toxine Bt **principalement lors de la phase de sporulation** ».

Le document 4 montre des spores dans le prélèvement 2, alors que les bacilles du premier prélèvement ont l'aspect de formes végétatives. La présence de spores est donc l'indice pertinent pour associer la toxine au **prélèvement 2, situé au début du déclin, juste après la phase stationnaire** (Q5).

> [!PIEGE]
> L'ordonnée du document 3 représente le logarithme de la concentration en bactéries. Cette courbe ne renseigne ni sur le maximum de concentration en toxine, ni sur l'instant précis où la sporulation commence.

### 2. Mise en évidence de la production de la toxine Bt par la méthode ELISA

Cette section applique la méthode ELISA au dosage de la toxine : compréhension de l'édifice moléculaire (Q7), du protocole (Q8), puis exploitation quantitative (Q9, Q10) et synthèse procédurale (Q11). **Rappel de cours** : la méthode ELISA « sandwich » repose sur la **spécificité antigène-anticorps** — un anticorps fixé dans la cupule capture la molécule cible (l'antigène), un second anticorps, conjugué à une **enzyme** (ici la peroxydase), la détecte ; l'enzyme transforme un **substrat incolore en produit coloré**, dont l'**absorbance** mesure la quantité d'antigène.

### Q7
> [!INDICATION]
> Distinguer les éléments fixés au fond de la cupule des molécules présentes en solution.

> [!INDICATION]
> Relire la légende du document 5a. Quel symbole représente chaque réactif et où apparaît la couleur ?

#### Solution
**Édifice moléculaire après incubation** (symboles du document 5a)

```text
│           │─(E)              │
│          ╱ ╲       △ → ✹     │
│         ●                    │
│          ╲ ╱                 │
│           │                  │
└───────────┴──────────────────┘
```

Les deux Y représentent les anticorps anti-toxine Bt du document 5a. Le premier (noir) est fixé au fond de la cupule. Le second (gris) est représenté ici à l'envers. Le disque rouge (●) entre leurs bras représente la toxine Bt. Le second anticorps porte la peroxydase (E). Le triangle vide (△) représente le substrat incolore et l'étoile bleue (✹) le produit coloré formé sous l’action de la peroxydase. Ce dernier reste en solution, séparé du complexe fixé.

> [!METHODE]
> Pour reconnaître un ELISA « sandwich », repérer l'antigène entre les deux anticorps. La flèche entre le substrat et le produit représente une transformation chimique, distincte des liaisons entre les molécules du complexe.

### Q8
> [!INDICATION]
> Chercher la fonction de la solution dans le document 5b et relier la variation de pH à l'activité d'une enzyme.

> [!INDICATION]
> Penser à ce que mesure l'absorbance : la quantité de produit coloré formé à l'instant de la lecture. Que se passerait-il si l'enzyme continuait à transformer le substrat pendant les lectures ?

#### Solution
La solution d'**acide sulfurique** à 1 mol·L⁻¹ est explicitement nommée **solution d'arrêt** dans le protocole (document 5b). Son rôle s'explique en trois points :

- **Stopper la réaction enzymatique** — La forte baisse du pH inactive la peroxydase. Elle cesse de transformer le substrat. Le document 5b impose une même durée de réaction de 30 minutes pour tous les puits.
- **Stabiliser le signal** — La quantité de produit coloré n'augmente plus sous l'action de l'enzyme.
- **Rendre la mesure fiable et comparable** : l'absorbance à 450 nm peut alors être lue pour tous les puits (blanc réactif, étalon, échantillons) dans des conditions identiques et stables — condition indispensable pour exploiter la **proportionnalité** entre absorbance et concentration annoncée par le document 6.

L'acide sulfurique **arrête la réaction après une durée identique pour chaque puits** et permet ainsi de comparer les absorbances.

> [!PIEGE]
> Sans arrêt de la réaction, la coloration pourrait encore évoluer pendant la lecture. Les écarts d'absorbance pourraient alors tenir en partie à des durées de réaction différentes.

### Q9
> [!INDICATION]
> Question obligatoire (C2). L'équation aux grandeurs est donnée au document 6 : il s'agit d'abord de l'écrire **avec les valeurs numériques** — absorbance de l'étalon (0,510), concentration de l'étalon (2,50 µmol·L⁻¹), facteur de dilution de chaque prélèvement.

> [!INDICATION]
> Vérifier le domaine de linéarité et comparer les dilutions annoncées dans les documents 5b et 6. Comment passer de la fraction indiquée au facteur de dilution ?

#### Solution
**Équation aux grandeurs** (document 6) :

$$c(\text{toxine Bt}\,;\,\text{prélèvement}) = \frac{A_{450\,\mathrm{nm}}(\text{toxine Bt}\,;\,\text{prélèvement})}{A_{450\,\mathrm{nm}}(\text{toxine Bt}\,;\,\text{étalon})} \times c(\text{toxine Bt}\,;\,\text{étalon de travail}) \times F_d$$

Le tableau de résultats du document 6 donne $A_{\text{étalon}} = 0{,}510$ et $c_{\text{étalon}} = 2{,}50\ \mu\mathrm{mol}\cdot\mathrm{L}^{-1}$. Pour les deux prélèvements, on lit les valeurs suivantes.

- $A_1 = 0{,}001$ pour une dilution au $1/10$, soit $F_{d1} = 10$.
- $A_2 = 0{,}420$ pour une dilution au $1/100$, soit $F_{d2} = 100$.

**Les documents divergent pour le premier prélèvement.** Le document 5b indique $1/100$ pour les deux surnageants. On retient ici les dilutions du document 6, directement associées aux absorbances mesurées.

Les quatre absorbances du tableau, blanc compris, appartiennent au domaine de linéarité $[0{,}000\,;\,1{,}200]$. Les concentrations sont exprimées en $\mu\mathrm{mol}\cdot\mathrm{L}^{-1}$ dans les calculs qui suivent.

**Équation aux valeurs numériques et calcul pour le prélèvement 1** (avec $F_{d1} = 10$) :

$$c_1 = \frac{0{,}001}{0{,}510} \times 2{,}50 \times 10$$

$$c_1 \approx 4{,}9 \times 10^{-2}\ \mu\mathrm{mol}\cdot\mathrm{L}^{-1}$$

**Équation aux valeurs numériques et calcul pour le prélèvement 2** (avec $F_{d2} = 100$) :

$$c_2 = \frac{0{,}420}{0{,}510} \times 2{,}50 \times 100$$

$$c_2 \approx 206\ \mu\mathrm{mol}\cdot\mathrm{L}^{-1}$$

**Résultats** — Pour les surnageants avant dilution, on obtient $\boxed{c_1 \approx 0{,}049\ \mu\mathrm{mol}\cdot\mathrm{L}^{-1}}$ et $\boxed{c_2 \approx 206\ \mu\mathrm{mol}\cdot\mathrm{L}^{-1}}$.

Avec la dilution du document 5b, le premier résultat serait multiplié par dix, soit $c_1 \approx 0{,}49\ \mu\mathrm{mol}\cdot\mathrm{L}^{-1}$. Le second resterait inchangé.

> [!METHODE]
> Tout dosage par proportionnalité suit le même chemin : écrire l'équation aux grandeurs, la remplir avec les valeurs de l'**étalon** et de l'**échantillon**, appliquer le **facteur de dilution**, et vérifier le domaine de linéarité avant de conclure. Toujours préciser l'unité et l'ordre de grandeur du résultat.

> [!PIEGE]
> La dilution abaisse la concentration. Pour retrouver celle du surnageant d'origine, il faut multiplier la concentration mesurée par le facteur de dilution.

### Q10
> [!INDICATION]
> « Montrer que » : croiser deux résultats déjà établis — la nature des prélèvements (Q5 : quel prélèvement est sporulé ?) et les concentrations calculées en Q9. Quantifier l'écart entre les deux.

#### Solution
Il faut croiser les résultats du dosage (Q9) avec la nature des prélèvements (Q5).

- Le **prélèvement 1** montre des bacilles d'aspect végétatif. Son absorbance de 0,001 est très proche de celle du blanc (0,000). La concentration calculée est très faible, sans que l'on puisse affirmer l'absence totale de toxine.
- Le **prélèvement 2** présente les spores identifiées en Q5. Sa concentration en toxine est beaucoup plus élevée.

Avec les valeurs non arrondies de Q9 et les dilutions du document 6, on obtient

$$\frac{c_2}{c_1} = \frac{0{,}420 \times 100}{0{,}001 \times 10}$$

soit un rapport de $4\,200$. Il serait de $420$ avec les dilutions du document 5b. **Dans les deux cas, l'abondance de toxine dans le prélèvement où l'on observe des spores confirme le lien entre production de toxine Bt et sporulation.** Ces deux observations ne datent pas précisément le début de chacun des phénomènes.

> [!METHODE]
> Croiser, pour chaque prélèvement, une observation microscopique et un résultat chiffré. Distinguer l'association observée d'une preuve de causalité.

### Q11
> [!INDICATION]
> Question obligatoire (C5). Reprendre les grandes étapes dans l'ordre du sujet. Les flèches doivent permettre de suivre l'enchaînement des étapes.

> [!INDICATION]
> Distinguer les étapes de production du contrôle analytique. Les documents décrivent-ils aussi la fabrication du produit commercial ?

#### Solution
Organigramme des principales étapes de production de la toxine Bt à partir d'un échantillon de terre (chaque maillon est établi par une question de la partie I) :

```text
Échantillon de terre
        │
        ▼
Mise en suspension : 1,0 g de terre + 9,0 mL d'eau physiologique stérile, homogénéisation
        │
        ▼
Chauffage à 80 °C pendant 15 min
   (sélection des formes sporulées de B. thuringiensis, Q2)
        │
        ▼
Ensemencement du milieu B (gélose + L-sérine, milieu sélectif)
        │
        ▼
Incubation 24 h à 37 °C  →  un seul type de colonies observé (document 2c)
        │
        ▼
Culture de la souche en bioréacteur
   • phase de latence puis croissance exponentielle (formes végétatives)
   • sporulation observée, épuisement du milieu supposé (Q5)
        │
        ▼
Prélèvements 1 et 2 (documents 3 et 4)
        │
        ▼
Centrifugation → récupération du surnageant contenant la toxine Bt
        │
        ▼
Dosage de la toxine Bt par la méthode ELISA
   (mise en évidence et quantification de la production)
```

**Portée de l'organigramme** — L'énoncé mentionne l'extraction sans en donner le détail. L'ELISA sert à mettre en évidence et à doser la toxine. Les documents ne décrivent pas la fabrication complète du produit commercial.

> [!METHODE]
> Une case de l'organigramme correspond à une étape. Identifier séparément les observations et les contrôles qui renseignent sur le résultat obtenu.

### 3. Une alternative à la culture du *Bacillus thuringiensis* : des plantes productrices de la toxine Bt insecticide

**Rappel de cours** : le clonage d'un gène dans un plasmide mobilise des **enzymes de restriction** (coupant l'ADN au niveau de séquences palindromiques spécifiques, souvent en **extrémités cohésives**), l'**ADN ligase** (soudant les fragments d'ADN) et des **marqueurs de sélection** (gènes de résistance à un antibiotique pour les bactéries, gène de résistance à un herbicide pour les cellules végétales) qui permettent de ne retenir que les cellules transformées.

### Q12
> [!INDICATION]
> Trois critères structurent le choix d'une enzyme de restriction pour un clonage : nombre de sites de coupure dans le plasmide, position des sites par rapport au gène à cloner, nature des extrémités produites. Vérifiez chacun avec EcoRI.

> [!INDICATION]
> La clé est que **la même enzyme** est utilisée aux deux étapes 2 et 3 : que peut-on dire des extrémités du gène Bt et de celles du plasmide ouvert ?

#### Solution
Le document 7 distingue le plasmide de départ (étape 2) du vecteur de clonage (étape 3).

- **Lecture du schéma** — À l'étape 2, deux repères EcoRI encadrent le gène d'intérêt. À l'étape 3, le vecteur de clonage ne porte qu'un repère EcoRI. L'expression « site unique » concerne donc seulement ce second dessin.
- **Des extrémités cohésives complémentaires** : EcoRI reconnaît une séquence palindrome et coupe l'ADN en **extrémités adhésives (cohésives)**. Utilisée **aux deux étapes** — libération du gène Bt (étape 2) et ouverture du plasmide de clonage (étape 3) —, elle produit des extrémités **compatibles entre elles** : le gène et le plasmide ouvert portent les mêmes extrémités cohésives, que l'**ADN ligase** peut souder pour former le vecteur recombiné (gène Bt inséré dans le plasmide).

**Conclusion** — Le schéma montre à la fois la préservation du gène d'intérêt et la compatibilité des extrémités représentées.

> [!METHODE]
> Toujours préciser à quelle molécule se rapporte une observation. Ici, le mot « plasmide » employé seul est ambigu.

### Q13
> [!INDICATION]
> Distinguer les éléments déjà légendés sur le vecteur du document 7 et ce qui caractérise le vecteur recombiné.

#### Solution
**Schéma de principe du vecteur recombiné** (document 7, sans indication de distance ni d'orientation)

```text
                                Ori
                                 │
                            ╭────┴────╮
Résistance à l’ampicilline ─┤         ╰╮
                            │ Plasmide ├─ Gène Bt
                            ╰────┬─────╯
                                 │
                       Résistance à l’herbicide
```

**Légende**

- **Plasmide circulaire** : molécule d'ADN double brin circulaire servant de vecteur de clonage ;
- **Gène Bt** : gène de *Bacillus thuringiensis* codant la toxine Bt, inséré dans le plasmide au niveau du site de coupure par EcoRI ;
- **Gène de résistance à l'ampicilline** : marqueur de sélection permettant de repérer les bactéries transformées (cf. Q14) ;
- **Gène de résistance à l'herbicide** — second marqueur mentionné dans le document 7, associé aux cellules de maïs (Q14).
- **Origine de réplication (Ori)** — région liée à la réplication du plasmide. Le document 7 la distingue du site EcoRI.

> [!PIEGE]
> Vérifier que chaque légende reprend un élément du schéma et que les deux résistances évoquées en Q14 sont représentées.

### Q14
> [!INDICATION]
> À quelles cellules s'applique chaque agent dans le document 7 ? Relier dans chaque cas le caractère observé à l'une des légendes du vecteur.

> [!INDICATION]
> Relire l'observation qui précède la Q15. Quelle limite apporte-t-elle à la conclusion ?

#### Solution
L'ampicilline et l'herbicide sont les **agents de sélection**. Les **marqueurs de sélection** sont les gènes de résistance correspondants, représentés dans le document 7.

**Ampicilline (étape 6)** — La sélection porte sur la résistance des bactéries à l'antibiotique. Elle ne distingue pas les bactéries portant le vecteur recombiné de celles portant un vecteur « vide ». L'analyse des colonies mentionnée avant la Q15 le montre directement.

**Herbicide (étape 9)** — De même, chez les cellules de maïs, le caractère sélectionné est la résistance à l'herbicide.

**Dans les deux cas, la résistance observée ne prouve pas à elle seule la présence du gène Bt.**

> [!METHODE]
> Distinguer le caractère observé de ce que l'on cherche à démontrer. Un marqueur et le gène d'intérêt correspondent ici à deux informations différentes.

### Q15
> [!INDICATION]
> Comparer le sens de « vide » dans l'énoncé avec ce que le document 7 appelle un vecteur recombiné. Quel événement faut-il expliquer ?

> [!INDICATION]
> Expliquez aussi pourquoi ces vecteurs « vides » ne sont pas éliminés par la sélection (Q14) : quel gène du plasmide est intact même sans le gène Bt ?

#### Solution
L'analyse génétique de colonies bactériennes révèle des vecteurs de clonage **« vides »**, sans le gène Bt. L'hypothèse à formuler porte sur le mécanisme de leur formation :

Après l'ouverture du plasmide par **EcoRI**, le plasmide linéarisé porte deux **extrémités cohésives complémentaires entre elles**. Lors de l'étape de ligation, deux événements sont en concurrence :

- la **ligation du gène Bt** entre les deux extrémités du plasmide, résultat recherché (vecteur recombiné) ;
- la **recircularisation du plasmide sur lui-même** : l'ADN ligase peut **réunir directement les deux extrémités cohésives du plasmide** l'une à l'autre, sans y insérer le gène Bt.

**Hypothèse** : le vecteur de clonage « vide » provient d'une **ligation du plasmide sur lui-même** (recircularisation sans insertion du gène Bt), événement en concurrence avec l'insertion du gène. Les bactéries porteuses de ce vecteur vide restent **résistantes à l'ampicilline** (le gène de résistance, porté par le plasmide, est intact), donc **survivent à la sélection** de l'étape 6 : c'est pourquoi elles figurent parmi les colonies analysées, alors qu'elles ne peuvent pas produire la toxine Bt.

> [!METHODE]
> Une bactérie porteuse d'un vecteur « vide » a bien été transformée. Le terme « vide » se rapporte à l'absence du gène d'intérêt.

> [!JURY]
> Distinguer l'observation et l'hypothèse. L'analyse citée révèle l'absence du gène Bt. Ce constat ne prouve pas à lui seul le mécanisme proposé pour l'expliquer.

## Partie II — Question de synthèse

**Rappel de méthode** : la question de synthèse (compétence C5, obligatoire) demande un **argumentaire structuré**, appuyé sur les documents et l'introduction du sujet, qui réponde **aux deux volets** de la consigne — ici, la pertinence de l'expérimentation **et** l'avis négatif. Un argumentaire se rédige en paragraphes courts, chacun construit sur un document précis, avec une introduction qui cadre le débat et une conclusion qui tranche.

### Q16
> [!INDICATION]
> Décomposez la consigne : deux volets à défendre **simultanément** — on ne choisit pas son camp. Listez d'un côté ce qui rend l'expérimentation scientifiquement justifiée (produit, protocole, terrain), de l'autre ce que les études ont révélé qui fonde l'avis négatif.

> [!INDICATION]
> Le document 8 est double : un mécanisme moléculaire (mode d'action de la toxine, spécificité apparente) et des observations de terrain sur la chaîne alimentaire, complétées par une analyse du risque de résistance. Le volet « pertinence » s'appuie sur le mécanisme et le protocole, le volet « avis négatif » sur les résultats de terrain.

> [!INDICATION]
> Repérez les termes du document à réutiliser avec le vocabulaire scientifique attendu : pH alcalin / acide, récepteurs spécifiques, espèces prédatrices, résistances, refuge, « lutte de confort ».

#### Solution
La question demande de **développer un argumentaire en deux volets** : la **pertinence de l'expérimentation** menée par le CSPNB (pulvérisation directe de *Bacillus thuringiensis israelensis* entre 2007 et 2011 pour lutter contre les moustiques dans le Parc naturel régional de Camargue) et **l'avis négatif** du 23 novembre 2012, qui préconise de stopper l'utilisation du biopesticide.

**1. La pertinence de l'expérimentation.**

- **Un cadre expérimental contrôlé et rigoureux** : la campagne, commanditée par le Conseil général des Bouches-du-Rhône au 1er septembre 2006, a été conduite à titre **expérimental** dans un espace protégé. Des **études scientifiques** ont été menées entre 2007 et 2011 pour **suivre diverses populations animales de la chaîne alimentaire, en zone traitée et en zone non traitée** : comparer des zones traitées et non traitées, sur plusieurs années et à plusieurs niveaux trophiques, est la démarche expérimentale rigoureuse pour évaluer un produit de lutte biologique avant une généralisation.
- **Un produit a priori attractif sur le plan biochimique** : *B. thuringiensis israelensis* est un **biopesticide d'origine naturelle**. Son mode d'action, décrit par le document 8, paraît sélectif : les **protoxines Bt**, produites sous forme de cristaux protéiques lors de la sporulation, sont **hydrolysées par les protéases digestives** de la larve d'insecte et **activées par le pH alcalin** de son tube digestif ; les protéines Bt actives se lient à des **récepteurs spécifiques** des cellules de l'épithélium intestinal, la paroi de l'estomac se perfore et la larve meurt en 48 h. Chez l'Homme, la protoxine est **inactivée par le pH acide de l'estomac**. En alternative aux insecticides chimiques de synthèse, dont l'introduction du sujet rappelle qu'ils peuvent être toxiques pour des espèces non nuisibles comme les abeilles, ce produit se justifiait pleinement à l'essai.
- **Un enjeu local** — Dans le Parc naturel régional de Camargue, la diminution des nuisances dues aux piqûres doit être mise en balance avec les conséquences possibles pour la biodiversité.

L'expérimentation était donc **pertinente** pour évaluer, par un suivi comparatif pluriannuel, les effets d'un produit qui paraissait sélectif.

**2. L'avis négatif du CSPNB.**

- **Une toxicité qui ne se limite pas aux moustiques** : les études menées montrent que la bactérie **tue les larves de moustiques, mais aussi celles d'autres espèces**, qui sont consommées par une grande diversité d'espèces aquatiques et terrestres. Le spectre d'action **réel** de terrain dépasse la cible visée par le mécanisme moléculaire.
- **Des effets indirects en cascade sur la biodiversité** : les **espèces prédatrices — libellules, araignées, oiseaux — sont négativement affectées**, en raison du **manque ou de la modification de leur nourriture**. Le traitement perturbe plusieurs niveaux de la chaîne alimentaire, dans un espace protégé dont la préservation de la biodiversité est précisément l'objet.
- **Un risque de résistance** — Jusqu'en 2006, la Camargue servait de refuge à des populations de moustiques sensibles aux traitements. La préservation de ces populations peut freiner la progression des résistances. L'épandage menace ce refuge. Le CSPNB évoque aussi le rôle possible de la Camargue comme **barrière naturelle** face à l'installation de moustiques susceptibles de transmettre des maladies émergentes.
- **Une lutte « de confort »** : l'avis porte sur une démoustication qualifiée de **« de confort »**, non motivée par une urgence sanitaire : le rapport entre le coût écologique mis en évidence et le bénéfice obtenu n'est pas favorable.

**Conclusion** — Le suivi comparatif a permis de mettre en évidence des effets sur les espèces non ciblées et leurs prédateurs. Ces effets, auxquels s'ajoute le risque de perdre un refuge de populations sensibles, pèsent lourd face au bénéfice attendu d'une démoustication de confort. **Le CSPNB recommande donc l'arrêt de l'épandage en Camargue.**

> [!METHODE]
> Un argumentaire à deux volets se rédige comme un raisonnement en miroir : chacun des deux camps s'appuie sur des **faits précis du document** (mécanisme et protocole d'un côté, résultats des études de l'autre), et la conclusion explique **pourquoi les deux sont vrais en même temps** — c'est le progrès des connaissances qui fait basculer le jugement.

> [!PIEGE]
> Donner raison au CSPNB en déniant la pertinence de l'expérimentation (ou l'inverse) : la consigne demande **les deux**, et le document 8 fournit de quoi argumenter chacun. Distinguer les effets observés sur les espèces prédatrices du risque de résistance évoqué par le CSPNB.

> [!JURY]
> La compétence C5 porte sur la synthèse et la compétence C6 sur la qualité de l'expression écrite dans l'ensemble de la copie. Appuyer chaque argument sur une donnée du document et employer un vocabulaire scientifique précis.

## Bilan

**Ce que le sujet a construit, étape par étape** :

- **Procédé de production de la toxine Bt** (Q1 à Q11) : cycle des bactéries sporogènes (sporulation quand les conditions deviennent défavorables, germination quand elles redeviennent favorables) ; chauffage à 80 °C pendant 15 min sélectionnant les spores (formes végétatives de *B. thuringiensis* détruites au-delà de 60 °C, spores résistantes au-delà de 80 °C) ; L-sérine rendant le milieu B sélectif (un seul type de colonies, caractéristique de *B. thuringiensis*) ; spores visibles dans le prélèvement 2, au début du déclin après le plateau stationnaire ; dosage ELISA « sandwich » avec solution d'arrêt à l'acide sulfurique et exploitation par proportionnalité des absorbances :
  $c = \dfrac{A_{\text{prélèvement}}}{A_{\text{étalon}}} \times c_{\text{étalon}} \times F_d$,
  d'où $c_1 \approx 0{,}049\ \mu\mathrm{mol}\cdot\mathrm{L}^{-1}$ et $c_2 \approx 206\ \mu\mathrm{mol}\cdot\mathrm{L}^{-1}$ avec les dilutions du document 6. L'autre lecture du premier résultat est détaillée en Q9.
- **Génie génétique du maïs Bt** (Q12 à Q15) — Distinguer les deux plasmides du document 7, les agents de sélection et les deux marqueurs de résistance. L'existence de vecteurs « vides » illustre la différence entre présence du vecteur et présence du gène d'intérêt.
- **Question de synthèse** (Q16) : croiser le mécanisme moléculaire (sélectivité apparente du produit) et les résultats d'expérimentation de terrain (effets sur la chaîne alimentaire, risque de résistance) pour expliquer à la fois la pertinence de l'essai et l'avis négatif du CSPNB.

**Méthodes à retenir** :

- lire un protocole d'isolement bactérien en croisant **composition des milieux** et **résultats de culture** (Q2, Q3, Q4) : chaque ingrédient qui change a un rôle à dégager (sélectif, facteur de croissance, agent gélifiant) ;
- relier les **phases d'une courbe de croissance** à la physiologie bactérienne (Q5, Q6) : latence, croissance exponentielle, phase stationnaire et déclin ;
- exploiter un **dosage immuno-enzymatique** par proportionnalité (Q9, Q10) : équation aux grandeurs, facteur de dilution, domaine de linéarité, comparaison des deux prélèvements ;
- décrire et légender un **édifice moléculaire** et un **vecteur recombiné** (Q7, Q13) : tout élément dessiné doit être nommé et localisé ;
- argumenter un **choix d'enzyme de restriction** (Q12) et une **question de synthèse à deux volets** (Q16) : critères explicites, faits précis des documents, conclusion qui articule les deux volets.

**Prérequis à revoir si ces questions ont posé problème** : structure et paroi des bactéries à Gram positif, sporulation et germination ; conditions d'une culture pure et d'un milieu sélectif ; principe d'une méthode immuno-enzymatique (antigène-anticorps, enzyme conjuguée, absorbance) et usage d'un facteur de dilution ; outils du génie génétique (enzymes de restriction, extrémités cohésives, ADN ligase, plasmides, marqueurs de sélection) ; vocabulaire de l'écologie (chaîne alimentaire, espèces prédatrices, résistance).

**Questions classiques transposables** : Q2 (tout protocole de sélection thermique — même raisonnement sur d'autres spores ou d'autres seuils) ; Q4 (tout couple de milieux à comparer) ; Q5–Q6 (toute courbe de croissance bactérienne et toute production métabolique associée à une phase) ; Q9 (tout dosage par proportionnalité avec étalon et dilution) ; Q12–Q14 (tout montage de clonage avec marqueurs de sélection) ; Q16 (toute question de synthèse où des résultats de terrain amendent une théorie séduisante).
