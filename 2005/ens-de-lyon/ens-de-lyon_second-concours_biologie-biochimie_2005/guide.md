# ENS de Lyon Second concours — Biologie-biochimie 2005 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve écrite de trois heures est commune aux ENS Ulm et Lyon. La calculatrice de poche autonome est autorisée dans les conditions indiquées en couverture. Le barème est indicatif et les deux problèmes sont indépendants.

- **Problème 1 (5 points).** Une généalogie du village de Bengkala permet de proposer un modèle de transmission de la surdité. Il faut ensuite passer du locus au gène candidat, puis du gène à une hypothèse sur la fonction d’une myosine.
- **Problème 2 (15 points).** Une première partie articule structure de l’ARN, probabilités et interprétation des conservations. La seconde utilise un gel de retard de migration et un rapporteur de traduction pour raisonner sur l’affinité et la coopérativité. Les parties sont indépendantes. Les applications d’ingénierie du VIH-1 sont traitées au niveau des principes généraux.

Une répartition possible est de consacrer environ 40 minutes au premier problème, 55 minutes à la partie 1 du second, 70 minutes à sa partie 2 et le reste à la relecture. Les questions sur l’arbre, les appariements Watson-Crick et la définition de $K_d$ mobilisent des résultats de cours. Pour les questions d’interprétation, notez d’abord la grandeur mesurée, le témoin et la comparaison pertinente.

## Problème 1

Le raisonnement part de la distribution des phénotypes dans une famille. Un **allèle** est une version d’un gène. Un **haplotype** est une combinaison d’allèles portée par un même chromosome. La **pénétrance** est la proportion de porteurs d’un génotype qui présentent le phénotype associé à ce génotype.

### Q1

> [!INDICATION]
> Dans l’arbre, repérez les enfants malentendants dont les deux parents sont entendants. Examinez ensuite le phénotype du père de l’une de ces filles.

> [!INDICATION]
> Vérifiez que le modèle choisi rend aussi compte des fratries dont les deux parents sont malentendants.

#### Solution

Les parents 1 et 2, entendants, ont le fils malentendant 11. Les parents 5 et 6, également entendants, ont la fille malentendante 16. Si la pénétrance est complète, un modèle dominant impliquerait qu’au moins un des parents porteurs exprime le phénotype auditif. Le modèle récessif permet, lui, la transmission d’un allèle causal par chacun des deux parents entendants.

Pour une fille atteinte par un caractère récessif lié à l’X, le père devrait transmettre un X porteur et serait atteint lui-même dans ce modèle. Or le père 6 est entendant. Le modèle autosomique récessif explique à la fois ce cas et la présence de malentendants des deux sexes.

Notons $a$ l’allèle causal et $A$ l’allèle fonctionnel. Les génotypes $AA$ et $Aa$ correspondent à la catégorie des entendants. Le génotype $aa$ correspond à celle des malentendants.

Deux porteurs peuvent transmettre chacun l’allèle récessif avec une probabilité d’un demi. Dans ce croisement, on obtient

$$P(aa\mid Aa\times Aa)=\frac{1}{4}$$

Deux parents $aa$ transmettent chacun nécessairement $a$. Les fratries 20–23, 24–27 et 34–35 ont précisément ce profil. À l’inverse, l’individu entendant 18 reçoit nécessairement $a$ de son père malentendant 8. Il a donc le génotype $Aa$, ce qui est compatible avec le fait qu’il ait lui-même un enfant malentendant, 28.

**Une surdité monogénique autosomique récessive à pénétrance complète est le modèle le plus parcimonieux de l’arbre.** Une semi-dominance se traduirait par un phénotype intermédiaire chez les hétérozygotes. Ici, les hétérozygotes obligatoires sont classés entendants. La classification binaire laisse d’éventuelles nuances du déficit auditif hors de l’observation.

> [!METHODE]
> Citez un couple et un enfant pour chaque argument de transmission. Le cas d’une fille atteinte dont le père est entendant apporte une information que la seule présence des deux sexes parmi les atteints ne fournit pas.

### Q2

> [!INDICATION]
> Distinguez le phénotype de chacun des parents du nombre de loci susceptibles de produire ce phénotype. Suivez ensuite les allèles transmis à l’enfant à chaque locus.

#### Solution

Le phénotype « surdité » peut désigner les manifestations de différentes causes génétiques. Dans un modèle à deux loci, le génotype $aa$ ou le génotype $bb$ suffit pour donner le phénotype.

Un parent $aaBB$ transmet $aB$. L’autre parent, $AAbb$, transmet $Ab$. Leur enfant $AaBb$ possède une copie fonctionnelle de chacun des deux gènes. C’est une **complémentation entre loci**. Des causes acquises peuvent également être en jeu dans certains cas parentaux pris dans la population générale.

Une mutation transmise par un ancêtre commun peut devenir fréquente dans une population isolée. L’endogamie augmente alors la probabilité que deux personnes portent la même mutation ancestrale. Si deux personnes malentendantes sont homozygotes pour cet allèle, leur descendance reçoit une copie de chaque parent. L’enrichissement en cas d’origine commune réduit l’hétérogénéité génétique et augmente les chances de retrouver un segment chromosomique partagé.

> [!PIEGE]
> L’argument de complémentation suppose une copie fonctionnelle à chaque locus chez l’enfant. Deux allèles différents d’un même gène, tous deux inactivants, laissent en général ce locus dépourvu de copie fonctionnelle.

### Q3

> [!INDICATION]
> Cherchez quels indices permettraient de suivre la transmission des deux copies d’un chromosome, même en ignorant encore l’identité du gène.

> [!INDICATION]
> Pour un allèle récessif ancestral, demandez-vous ce que les deux chromosomes des personnes malentendantes devraient avoir en commun dans le voisinage du locus.

#### Solution

On génotype à intervalles réguliers des marqueurs polymorphes, par exemple des microsatellites ou des SNP, chez les personnes malentendantes et chez leurs apparentés entendants. Les génotypes des parents et des enfants permettent d’attribuer des combinaisons de marqueurs au chromosome maternel ou paternel et de repérer les recombinaisons au cours d’une transmission.

On recherche une coségrégation répétée entre marqueurs et phénotype dans des méioses informatives. Deux loci transmis indépendamment donnent une fraction de recombinants de $1/2$. Une transmission préférentielle en bloc soutient une liaison. Pour une mutation fondatrice, les personnes malentendantes devraient en outre partager **un intervalle homozygote d’origine ancestrale commune**, attendu autour de l’allèle récessif.

Les marqueurs qui cessent de coségréger aux bords de l’intervalle permettent de le réduire. Les apparentés et les différentes branches de la famille servent à départager un segment lié au phénotype des autres segments homozygotes fréquents dans cette population. Une liaison à des régions différentes selon les familles inviterait à tester une hétérogénéité de locus.

> [!METHODE]
> Présentez le raisonnement dans l’ordre « mesure des marqueurs, transmission dans les familles, délimitation par les recombinants ». À ce stade, on localise une région chromosomique candidate.

### Q4

> [!INDICATION]
> Combinez l’ordre des gènes conservé entre les espèces et la ressemblance des phénotypes. Cette hypothèse de travail donne-t-elle le nombre de gènes à comparer ?

> [!INDICATION]
> Transformez la longueur en centimorgans en longueur physique. Estimez ensuite la part que l’intervalle représente sur le chromosome.

#### Solution

La synténie décrite permet de faire correspondre les régions chromosomiques. La mutation Shaker2 cause chez la souris une surdité congénitale accompagnée d’anomalies de l’oreille interne. **L’orthologue humain de Shaker2 est donc un candidat prioritaire** dans l’intervalle lié au phénotype.

En répartissant uniformément les 40 000 gènes dans le génome, la fraction de 3 % attribuée au chromosome 17 donne

$$N_{17}=0{,}03\times 40\,000$$

$$N_{17}\approx 1\,200$$

La longueur physique du chromosome estimée d’après la même fraction est

$$L_{17}=0{,}03\times 3{,}2\times10^9\,\mathrm{pb}$$

$$L_{17}\approx 96\times10^6\,\mathrm{pb}$$

Pour l’intervalle, la conversion moyenne fournit

$$L_{\mathrm{intervalle}}\approx 12\times10^6\,\mathrm{pb}$$

L’intervalle représente environ un huitième du chromosome. La proportion de gènes attendue est la même sous l’hypothèse de densité uniforme.

$$N_{\mathrm{intervalle}}\approx N_{17}\frac{L_{\mathrm{intervalle}}}{L_{17}}$$

$$\boxed{N_{\mathrm{intervalle}}\approx 150\ \text{gènes}}$$

On retrouve l’ordre de grandeur en comptant en moyenne un gène pour 80 000 paires de bases dans le génome donné. La conclusion porte donc sur de nombreux candidats possibles, dont Shaker2 se distingue par la concordance des phénotypes.

> [!PIEGE]
> Un centimorgan est une unité de distance génétique, fondée sur la recombinaison. Près d’un centromère, la recombinaison est souvent réduite. Une même distance génétique peut alors couvrir davantage de paires de bases que ne le suggère la conversion moyenne.

### Q5

> [!INDICATION]
> Le clone de souris fournit une séquence de référence. Cherchez comment passer de cette séquence à un candidat humain puis du candidat à un variant qui suit le phénotype dans la famille.

#### Solution

On recherche d’abord la séquence humaine apparentée à celle de Shaker2, par comparaison avec les séquences humaines disponibles ou par hybridation d’une sonde issue du clone murin dans un criblage de banque humaine. La similarité de séquence et la position sur le chromosome 17, dans la région synténique et liée au phénotype, appuient l’identification de l’orthologue.

On recherche ensuite des variants de ce gène chez les malentendants, leurs apparentés et des témoins entendants de la population. Sous l’hypothèse d’un seul allèle fondateur et d’une pénétrance complète, **le variant candidat devrait être homozygote chez les atteints et hétérozygote chez leurs parents entendants**. Des témoins entendants hétérozygotes sont attendus dans une population où l’allèle circule. Des témoins entendants homozygotes conduiraient à revoir le modèle ou le statut causal du variant.

La cartographie et la coségrégation désignent un candidat. On renforce l’attribution causale en montrant que le variant compromet une fonction de la myosine et que l’allèle fonctionnel rétablit le phénotype cellulaire dans un modèle approprié. Le test fonctionnel est important dans un intervalle ancestral où des variants voisins ont pu être transmis ensemble.

### Q6

> [!INDICATION]
> Identifiez le filament situé dans ces microvillosités et déduisez d’après la localisation de la myosine à quel endroit un défaut pourrait apparaître.

> [!INDICATION]
> Prévoyez des conditions qui permettent de distinguer un retard d’arrivée d’une protéine et sa disparition après une arrivée normale.

#### Solution

Les structures apicales décrites sont les stéréocils. Le faisceau central d’actine est polarisé avec les extrémités barbées vers la pointe. Une myosine présente à cette pointe pourrait **acheminer des protéines le long de l’actine**. Elle pourrait également contribuer à retenir ou à stabiliser les composants apicaux. Ces fonctions participeraient à la croissance et à l’organisation du faisceau de stéréocils. La déflexion de ce faisceau intervient dans l’ouverture des canaux de mécanotransduction.

On compare des cellules ciliées cochléaires de même stade et de même type.

| Condition | Rôle dans la comparaison |
| --- | --- |
| Cellules sauvages | Établir la dynamique et la distribution normales du cargo apical. |
| Cellules Shaker2 mutantes | Rechercher la perte d’acheminement ou d’enrichissement apical. |
| Cellules mutantes complémentées avec la myosine XVa fonctionnelle | Vérifier si la fonction et la morphologie sont restaurées. |

On suit par fluorescence une protéine normalement présente à la pointe, et l’on marque les faisceaux d’actine. On compare la fréquence des déplacements dirigés, le signal à la pointe rapporté au signal total et l’organisation des stéréocils. Un contrôle de l’abondance du cargo permet de distinguer un défaut de localisation d’une baisse de production. Une mesure précoce, avant désorganisation du faisceau, aide à établir l’ordre des événements.

**Un défaut d’arrivée du cargo à la pointe corrigé par la myosine fonctionnelle soutient l’hypothèse de transport.** Si le cargo arrive et se maintient moins longtemps, un rôle dans la rétention devient plus plausible. La complémentation relie le défaut à la fonction de la myosine.

## Problème 2

Le dossier relie la reconnaissance d’un ARN à la régulation de l’expression virale dans le modèle présenté en introduction. Une mesure de liaison, une mesure de répression et une observation de l’assemblage en complexes renseignent sur des étapes différentes.

## Partie 1 — Analyse de la structure secondaire de la région RRE de l’ARNm primaire de HIV-1

Dans une tige d’ARN, deux segments de la chaîne se suivent en sens opposés. Une **covariation** est une variation statistiquement associée de deux positions. La question structurale consiste à déterminer si les changements observés ensemble sont compatibles avec le maintien d’une interaction.

### Q1

> [!INDICATION]
> Comparez ce que montre l’écriture d’une séquence de 5′ en 3′ et ce qu’ajoute un dessin en tiges et boucles.

#### Solution

La structure primaire donne l’ordre des ribonucléotides A, U, G et C dans le sens 5′ vers 3′. Dans la chaîne, le squelette alterne riboses et phosphates. Les liaisons phosphodiester connectent le 3′ d’un ribose au 5′ du suivant.

La structure secondaire précise quelles bases sont appariées. Dans une tige boucle, deux portions antiparallèles d’un même brin forment une tige et l’intervalle qui les relie peut rester non apparié. Des boucles internes et des renflements sont également possibles. **La séquence décrit l’ordre des bases et la structure secondaire leur réseau d’appariements.** La structure tertiaire décrit l’agencement spatial de ces éléments.

### Q2

> [!INDICATION]
> Placez une purine face à une pyrimidine puis repérez les groupes qui peuvent donner ou accepter une liaison hydrogène sur chaque bord.

#### Solution

Le cycle à six sommets suit la succession N1, C2, N3, C4, C5, C6. Les purines possèdent aussi le cycle fusionné C4, C5, N7, C8, N9. Dans les deux paires, le C1′ du ribose est lié au N9 du côté purine et au N1 du côté pyrimidine. Le ribose porte un hydroxyle en 2′ et le phosphate appartient au squelette.

Les substituants utiles au dessin sont le groupe amino en C6 de l’adénine, les deux carbonyles en C2 et C4 de l’uracile, le groupe amino en C2 et le carbonyle en C6 de la guanine, puis le carbonyle en C2 et le groupe amino en C4 de la cytosine.

```text
A (N9–C1′ du ribose)         U (N1–C1′ du ribose)
                 N6–H ··· O4
                   N1 ··· H–N3

G (N9–C1′ du ribose)         C (N1–C1′ du ribose)
                   O6 ··· H–N4
                 N1–H ··· N3
                 N2–H ··· O2
```

Le H est relié au donneur par une liaison covalente, puis à l’accepteur par la liaison hydrogène représentée en pointillés. **On compte deux liaisons hydrogène pour A–U et trois pour G–C.** L’appariement d’une purine à deux cycles avec une pyrimidine à un cycle contribue à conserver la largeur de la tige.

### Q3

> [!INDICATION]
> Sur une tige quelconque, envisagez ce qui change quand un seul membre d’une paire est modifié. Puis demandez-vous quels changements pourraient laisser deux bases compatibles.

> [!INDICATION]
> Pour le calcul, distinguez la conservation de chacune des lettres de la conservation du caractère apparié.

#### Solution

Une première substitution peut déstabiliser une tige en rompant un appariement. Une deuxième peut rétablir la complémentarité avec la première base modifiée. Si le signal fonctionnel est également restauré, l’expérience soutient un modèle où le repliement local contribue à la fonction. Le retour de l’activité est compatible avec une identité des bases différente.

Dans le modèle probabiliste donné, la probabilité de conserver une base à un emplacement est $p=0{,}65$. Pour retrouver toute la séquence sur 66 positions, chaque emplacement doit conserver sa base. Sous l’hypothèse de tirages indépendants, cela donne

$$P_{\mathrm{identité}}=p^{66}$$

$$\boxed{P_{\mathrm{identité}}\approx 4{,}49\times10^{-13}}$$

« Paire conservée » au sens de l’identité des deux bases désigne un événement à deux positions, les autres positions étant libres.

$$P_{\mathrm{paire}}=p^2$$

$$\boxed{P_{\mathrm{paire}}=0{,}4225}$$

On obtient une valeur différente si l’événement visé est « une paire quelconque de type Watson-Crick ». Les trois autres couples ordonnés nécessitent chacun un changement aux deux positions. Avec les trois substitutions équiprobables, chacune a une probabilité de $0{,}10$. Pour une paire initialement canonique, on obtient dans ce modèle

$$P_{\mathrm{appariement}}=0{,}65^2+3\times 0{,}10^2$$

$$P_{\mathrm{appariement}}=0{,}4525$$

> [!METHODE]
> Nommez l’événement avant le calcul. On multiplie les probabilités pour des événements indépendants requis ensemble. On additionne les probabilités de plusieurs possibilités mutuellement exclusives.

### Q4

> [!INDICATION]
> Commencez par une seule colonne de l’alignement. Faites la différence entre « 29 fois la base de référence » et « 29 fois n’importe quelle base identique ».

> [!INDICATION]
> Pour évaluer la structure proposée, comparez ce que permettent de conclure une colonne conservée et une paire de positions qui covarient.

#### Solution

À une position donnée, notons $p_0$ la probabilité de la base de référence et $p_1$, $p_2$ et $p_3$ les probabilités des trois substitutions. Sous l’hypothèse de 29 tirages indépendants avant sélection, la probabilité d’observer 29 fois une base donnée est sa probabilité élevée à la puissance 29. Les quatre événements sont disjoints, et une délétion est une absence de base.

$$q=p_0^{29}+p_1^{29}+p_2^{29}+p_3^{29}$$

Comme $p_0=0{,}65$ et que les trois autres probabilités totalisent $0{,}30$, la masse des trois termes alternatifs est au plus $0{,}30^{29}$. L’approximation est donc valide quelle que soit la répartition entre les substitutions.

$$\boxed{q\approx 3{,}75\times10^{-6}}$$

Pour neuf positions spécifiées, l’indépendance des positions donne un produit. L’unanimité peut porter sur une base différente d’une colonne à l’autre.

$$P_9\approx q^9$$

$$\boxed{P_9\approx 1{,}48\times10^{-49}}$$

Les neuf positions ont été repérées après examen des clones. On peut majorer la probabilité que neuf colonnes quelconques parmi 66 soient unanimes. Si $q_{\max}=0{,}65^{29}+0{,}30^{29}$, une majoration consiste à additionner les probabilités sur tous les choix de neuf colonnes.

$$P(\text{au moins neuf colonnes unanimes})\leq \binom{66}{9}q_{\max}^{9}$$

Cette borne reste de l’ordre de $5{,}5\times10^{-39}$ dans le modèle indépendant. **Le consensus traduit un enrichissement très marqué par rapport à ce modèle.** Des clones apparentés diminueraient le nombre de tirages effectivement indépendants et changeraient la portée des probabilités calculées.

Les colonnes fortement conservées se concentrent en deux régions qui recouvrent une partie des plages appariées du modèle. Une conservation locale peut correspondre à la nécessité d’un appariement, d’un groupe chimique exposé pour la liaison, ou plus généralement d’une conformation. À elle seule, elle renseigne peu sur le partenaire d’une base conservée. Des substitutions compensatoires examinées par paires apportent une information structurale supplémentaire.

### Q5

> [!INDICATION]
> Examinez les couples de positions qui changent ensemble. Comment les dessiner si les deux bases restent compatibles avec une même tige ?

#### Solution

On place deux positions covariantes sur des brins antiparallèles. Dans cet exemple générique, la double modification conserve un couple Watson-Crick et s’insère dans un ensemble de paires voisines. Le trait courbe représente la continuité de l’ARN dans la boucle.

```text
5′ … A – G ╮         5′ … U – G ╮
     ⋮   ⋮ │              ⋮   ⋮ │
3′ … U – C ╯         3′ … A – C ╯
```

Un ensemble de covariations concordantes entre paires voisines soutient le prolongement de la tige. Les positions sans partenaire établi peuvent figurer dans des boucles ou des renflements candidats. Une colonne strictement conservée montre une contrainte d’identité et fournit peu d’information sur la covariation, justement parce qu’elle ne varie pas dans l’échantillon.

**Le raisonnement conduit à un modèle local d’appariement à tester.** Un même jeu de variations peut être compatible avec plusieurs arrangements pour les régions moins contraintes.

### Q6

> [!INDICATION]
> Prenez comme repère l’activité du domaine de référence. Distinguez la comparaison de longueurs de la comparaison entre formes de boucle.

#### Solution

On cherche la plus petite longueur **effectivement testée** parmi celles dont l’activité de liaison est du même ordre que celle du domaine de référence. Cela donne un support suffisant dans les conditions de l’essai. Une baisse d’activité pour un fragment modifié peut traduire une perte de contact ou une déstabilisation de son repliement.

Quand deux formes qui diffèrent par leur boucle conservent des activités comparables, le système tolère au moins ces deux boucles dans cet essai. Ce résultat renseigne sur les contraintes de la boucle dans le contexte du fragment. Il laisse ouverte la contribution de la géométrie d’ensemble et la nécessité de chaque nucléotide. **La comparaison fixe une borne de taille pour l’activité de liaison testée.** La longueur strictement minimale et les effets en cellule demandent d’autres données.

### Q7

> [!INDICATION]
> Examinez séparément les deux effets isolés et l’effet combiné. Demandez-vous ce que signifie une récupération de l’activité pour l’indépendance des deux positions.

#### Solution

Quand une perturbation isolée à chacune de deux positions fait perdre de l’activité et que les deux ensemble la rétablissent, **les effets sont interdépendants**. Cette compensation fonctionnelle est cohérente avec la covariation. Elle suggère que les deux positions contribuent conjointement au maintien de la forme reconnue ou de la disposition de groupes chimiques importants pour la liaison.

Une interaction directe entre les bases est plausible, y compris par une géométrie non canonique. Il est également possible qu’une réorganisation de la structure voisine rende à nouveau accessible le site de liaison. Le test fonctionnel autorise ainsi une hypothèse d’interaction structurale. L’identification des contacts et des liaisons hydrogène requiert une information structurale indépendante.

## Partie 2 — Analyse de la structure de la protéine Rev

Un rapporteur traduit une perturbation moléculaire en signal mesurable. Un gel de retard de migration permet d’observer la répartition de l’ARN entre plusieurs états. **Rappel de cours.** Une liaison est coopérative quand la première occupation modifie la probabilité d’une occupation supplémentaire.

### Q8

> [!INDICATION]
> Écrivez la loi d’action de masse pour une protéine liée à un seul site. Exprimez la fraction occupée à partir de la somme des formes libre et liée.

> [!INDICATION]
> Sur le gel, repérez les bandes qu’il faut quantifier. Sur le graphe de corrélation, examinez le sens de variation et l’échelle des axes.

#### Solution

Pour un ARN $A$, une protéine $P$ et un complexe $AP$, la constante de dissociation à l’équilibre est

$$K_d=\frac{[A]_{\mathrm{libre}}[P]_{\mathrm{libre}}}{[AP]}$$

Le numérateur est un produit de concentrations et le dénominateur une concentration. $K_d$ s’exprime donc en unités de concentration. À quantité de protéine libre comparable, une constante plus faible correspond à une occupation plus élevée.

En tenant compte du bilan en ARN, la fraction occupée se calcule de deux façons.

$$f_{\mathrm{lié}}=\frac{[AP]}{[A]_{\mathrm{libre}}+[AP]}$$

$$f_{\mathrm{lié}}=\frac{[P]_{\mathrm{libre}}}{K_d+[P]_{\mathrm{libre}}}$$

Sur chaque piste du gel, l’ARN lié est dans la bande retardée et l’ARN libre dans la bande qui a migré le plus loin. Les intensités corrigées du fond fournissent la fraction liée, si le signal est proportionnel à la quantité d’ARN.

$$f_{\mathrm{lié}}=\frac{I_{\mathrm{complexe}}}{I_{\mathrm{complexe}}+I_{\mathrm{libre}}}$$

L’ajustement de la fraction liée en fonction de la concentration libre donne $K_d$. **La moitié de l’ARN est liée lorsque la concentration libre de protéine vaut $K_d$.** L’approximation par la concentration totale de protéine est bonne quand la sonde mobilise une faible fraction de la protéine. Si cette mobilisation devient appréciable, le bilan du ligand permet de retrouver la concentration libre.

$$[P]_{\mathrm{libre}}=[P]_{\mathrm{totale}}-[AP]$$

La figure 6B oppose les faibles valeurs de $K_d$, associées à une répression forte, aux grandes valeurs de $K_d$, associées à une répression faible. L’accord avec la première partie est qualitatif. L’identité des bases et le repliement déterminent la reconnaissance. Deux modifications de même nature apparente peuvent donc laisser des affinités différentes si elles modifient différemment la stabilité ou les groupes chimiques présentés.

> [!PIEGE]
> La droite observée est tracée sur des axes logarithmiques. Elle indique une relation empirique entre les deux mesures dans ce jeu de données. La comparaison quantitative d’affinités repose sur les mesures d’équilibre.

### Q9

> [!INDICATION]
> Remontez du signal du rapporteur à ses causes possibles. Pour obtenir une répression, que faut-il à la fois pour la protéine et pour son interaction avec l’ARN ?

#### Solution

Un premier mécanisme est **une baisse de la quantité de protéine active**. La protéine peut être produite en moindre quantité, dégradée, insoluble ou partiellement mal repliée. La quantité totale présente dans la cellule et la fraction réellement capable de réprimer sont deux grandeurs distinctes.

Un deuxième mécanisme est une perte de reconnaissance de l’ARN par une protéine pourtant présente. Une modification peut perturber un contact local ou déplacer la région de liaison. La baisse de liaison peut alors diminuer l’occupation de l’ARN et augmenter le signal de traduction.

Un contrôle de l’accumulation et de la solubilité de la protéine, combiné à une mesure directe de liaison, aide à choisir entre ces explications. Le fait que plusieurs rapporteurs soient affectés est compatible avec un défaut commun de la protéine.

### Q10

> [!INDICATION]
> Comparez l’effet sur les cibles modifiées et sur la référence. Quel type d’interprétation permet une mesure d’accumulation comparable entre les protéines ?

#### Solution

Une répression plus élevée sur une cible modifiée traduit une amélioration du signal fonctionnel. À accumulation comparable, une différence de quantité totale rend mal compte de cet écart. Le profil sur la cible de référence permet ensuite de discuter la nature de l’effet. Un gain généralisé est compatible avec une augmentation globale de l’occupation ou de l’efficacité de répression. Un gain marqué principalement pour certaines cibles modifiées est compatible avec un changement de préférence.

**La restauration partielle de la répression est une compensation fonctionnelle.** Elle peut découler d’une meilleure compatibilité entre les conformations de l’ARN et de la protéine. Elle peut aussi venir d’un effet indirect sur la proportion de protéine active ou sur l’efficacité avec laquelle une occupation bloque la traduction. Une mesure de liaison et une structure du complexe apporteraient des informations distinctes sur ces hypothèses.

### Q11

> [!INDICATION]
> Divisez un tour complet par le nombre de résidus par tour d’une hélice α. Représentez ensuite deux résidus voisins et deux résidus séparés d’environ un tour.

> [!INDICATION]
> Comparez la charge de la chaîne latérale de l’arginine et celle du squelette phosphaté de l’ARN.

#### Solution

Une hélice α idéale contient **environ 3,6 acides aminés par tour**. Les liaisons hydrogène du squelette relient notamment le carbonyle d’un résidu au groupe NH situé quatre résidus plus loin. Le décalage angulaire entre positions voisines est

$$\Delta\theta\approx\frac{360^\circ}{3{,}6}$$

$$\Delta\theta\approx 100^\circ$$

Une projection en roue représente chaque résidu par sa direction autour de l’axe. Par rapport à un point de départ quelconque, un résidu à quatre positions d’écart présente un angle d’environ $40^\circ$ modulo un tour. Un résidu à seulement une position d’écart est orienté à environ $100^\circ$. Ces écarts permettent de situer qualitativement le secteur des contacts connus et celui d’autres chaînes latérales. La projection décrit la géométrie moyenne de l’hélice. Les orientations fines et l’accessibilité dépendent de la conformation du complexe.

Au pH physiologique, le groupement guanidinium de l’arginine porte une charge positive. Il peut former des contacts électrostatiques et des liaisons hydrogène avec des phosphates. Des liaisons hydrogène avec des bases peuvent également contribuer à la reconnaissance. **Une face de l’hélice exposant plusieurs arginines est donc adaptée à un contact avec l’ARN.**

### Q12

> [!INDICATION]
> Écrivez le rapport qui définit la répression. Identifiez la comparaison qui sert à estimer le signal de fond et celle qui renseigne sur une occupation supplémentaire.

#### Solution

Si $A_{-}$ est l’activité du rapporteur en l’absence de protéine et $A_{+}$ son activité en présence de protéine, le taux de répression est

$$T=\frac{A_{-}}{A_{+}}$$

Lorsque $T$ est proche de 1, l’effet sur la traduction est faible. Un changement de ce faible signal dans le témoin peut venir de la reconnaissance résiduelle du site, de la proportion de protéine active ou d’un effet général sur l’expression du rapporteur. La comparaison du témoin en présence des différentes protéines détecte une partie de ces effets.

Une baisse surtout observée dans la condition dépendant d’une occupation supplémentaire est **compatible avec une perte de coopérativité de liaison**. Dans ce modèle, la seconde occupation devient moins probable, ce qui atténue la répression. L’hypothèse exige de conserver une première liaison suffisante. Comme une mesure au niveau du fond est peu informative sur cette liaison, une observation indépendante du premier complexe est nécessaire pour distinguer défaut de recrutement et défaut d’ancrage initial.

### Q13

> [!INDICATION]
> Repérez d’abord la bande de sonde libre puis rangez les bandes retardées dans l’ordre de leur migration. Dans chaque classe, jusqu’à quel état les complexes majoritaires s’accumulent-ils ?

#### Solution

En l’absence de ligand, la sonde libre est la bande la plus mobile. À mesure que la concentration de ligand augmente, plusieurs bandes plus lentes apparaissent. Dans le modèle de recrutement progressif du dossier, on attribue l’espèce $n$ à **un ARN portant $n$ molécules de protéine**. Les espèces numérotées de 1 à 6 occupent ainsi six niveaux, du premier complexe à l’état le plus occupé.

Les profils donnent deux informations distinctes.

| Profil dominant | Étape conservée | Étape fortement limitée |
| --- | --- | --- |
| Espèce 1 | Première fixation sur l’ARN | Recrutement efficace du deuxième ligand et accumulation des complexes suivants |
| Espèce 2 | Assemblage à deux ligands sur l’ARN | Extension vers les états de plus forte occupation |

Le profil de la première classe montre qu’un défaut des assemblages supérieurs peut coexister avec une première fixation détectable. Celui de la seconde classe situe la limitation plus tard. Une bande secondaire faible reste compatible avec un défaut partiel. La mobilité sert ici à suivre les états. L’attribution des compositions s’appuie aussi sur le modèle d’occupation du sujet.

> [!METHODE]
> Précisez à la fois ce qui est conservé et où commence l’écart. Une comparaison fondée sur la seule présence d’une bande retardée manquerait l’information sur l’occupation supérieure.

### Q14

> [!INDICATION]
> Revenez à la nature des chaînes latérales aliphatiques et envisagez ce qu’une forte conservation suggère pour leur rôle. Utilisez ensuite la première espèce qui s’accumule dans chaque classe pour ordonner les étapes.

#### Solution

Les chaînes latérales de la valine, de la leucine et de l’isoleucine sont hydrophobes. Elles peuvent stabiliser des contacts entre protéines lorsqu’elles sont exposées sur une interface. Elles peuvent aussi contribuer au cœur replié d’une protéine. La forte conservation est compatible avec une sélection purificatrice, car des changements de ces positions pourraient compromettre une fonction ou une structure requise.

**Un modèle minimal comporte trois étapes logiques.** Un ligand s’ancre sur l’ARN. Un deuxième est recruté et stabilisé par des contacts supplémentaires. D’autres ligands rejoignent le complexe et permettent des occupations croissantes jusqu’à six. Un profil dominé par l’espèce 1 correspond à un défaut précoce de recrutement. Un profil dominé par l’espèce 2 correspond à un défaut d’extension. Cela suggère des exigences distinctes pour les deux étapes, impliquant éventuellement plusieurs interfaces protéiques et des contacts avec l’ARN.

Les bandes rendent compte du nombre d’occupants dans ce modèle. La topologie du complexe, la contribution individuelle des interfaces et l’existence éventuelle de sous-assemblages gardent plusieurs interprétations possibles.

## Bilan

- **Génétique.** Dans un arbre, justifiez le modèle par des individus repérables et annoncez vos hypothèses de pénétrance. Pour passer d’un marqueur lié à une cause, combinez la coségrégation et un argument fonctionnel.
- **Structure de l’ARN.** Refaire les paires Watson-Crick, distinguer conservation et covariation, puis relier chaque argument au type de contrainte qu’il révèle.
- **Probabilités et sélection.** Fixez l’événement, la distribution de référence et les hypothèses d’indépendance. Une probabilité sous un modèle de tirage et une fréquence parmi les clones retenus répondent à des questions différentes.
- **Liaison.** Savoir retrouver $K_d$ à partir de la loi d’action de masse et lire la fraction occupée sur un gel. Dans un essai à plusieurs occupations, repérez d’abord quelles espèces persistent et à partir de quel rang le profil change.
