# ENS de Lyon Second concours — Biologie-biochimie 2012 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

L’épreuve dure trois heures, sans document ni calculatrice. Les 26 questions se répartissent en quatre parties indépendantes. Chaque réponse demande une justification, même brève. La Q1 demande un exposé d’une page, hors figures éventuelles.

| Partie | Temps prévu par le sujet | Travail attendu |
| --- | --- | --- |
| I, Q1 | 30 min | Relier les propriétés chimiques du phosphate à ses fonctions cellulaires. |
| II, Q2 à Q5 | 30 min | Comparer deux masses apparentes, distinguer abondance et activité, proposer un mécanisme de complémentation. |
| III, Q6 à Q24 | 1 h 30 | Interpréter des courbes, des expériences de sauvetage, des matrices de complémentation et un gel de liaison à l’ADN. |
| IV, Q25 et Q26 | 30 min | Relier phénotypes, isoformes protéiques et ARNm pour expliquer un résultat de génétique. |

Les lectures directes des témoins et des figures (Q2, Q3, Q8, Q11 et Q22) posent les observations à exploiter ensuite. Réservez quelques minutes en partie III pour réunir les résultats dans le schéma de la Q24. Dans les questions d’interprétation, relevez d’abord la comparaison qui fait changer le phénotype, puis formulez l’hypothèse qu’elle permet de tester.

## Partie I — Rôles du groupement phosphate dans la cellule

**Rappel de cours** — Le phosphate inorganique, noté $P_i$, existe sous plusieurs formes protonées. Une liaison phosphoester rattache le phosphate à un alcool. Dans une liaison phosphodiester, un même phosphate relie deux alcools. Ces propriétés permettent de relier les charges du groupe, sa réactivité et ses fonctions.

### Q1

> [!INDICATION]
> Partir de deux propriétés du groupement, sa charge et la possibilité de le transférer. Repérer où chacune est mise à profit dans la cellule.

> [!INDICATION]
> Faire un inventaire des niveaux d’organisation, du constituant d’une molécule à la coordination des activités cellulaires. Choisir un exemple par rôle.

#### Solution

**Structure et compartimentation.** Les phosphates relient les sucres par des liaisons phosphodiester 3′–5′ dans l’ADN et l’ARN. Ils forment ainsi un squelette polaire et chargé négativement. Les phospholipides associent une tête hydrophile contenant un phosphate à des chaînes hydrophobes, ce qui permet la formation des bicouches membranaires.

**Transferts d’énergie.** L’hydrolyse de l’ATP en ADP et phosphate inorganique est énergétiquement favorable. Son couplage avec une réaction défavorable, par transfert de phosphate par exemple, rend le bilan global favorable. L’ATP alimente ainsi biosynthèses, transports actifs et mouvements. Il est régénéré par phosphorylation au niveau du substrat ou par l’ATP synthase qui exploite un gradient de protons, par exemple lors de la respiration ou de la photosynthèse. La phosphocréatine permet de régénérer rapidement l’ATP dans le muscle.

**Métabolisme.** L’hexokinase transfère un phosphate de l’ATP au glucose. Le glucose-6-phosphate, chargé, est retenu dans la cellule et peut alimenter la glycolyse, la voie des pentoses phosphates ou la synthèse de glycogène. Des coenzymes phosphorylés, comme le NADP, participent à des réactions d’oxydoréduction. Le phosphate supplémentaire du NADP contribue à sa reconnaissance par les enzymes.

**Régulation, signalisation et adressage.** Les kinases phosphorylent des protéines et les phosphatases hydrolysent les liaisons ainsi formées. La modification réversible peut changer l’activité, les interactions ou la localisation de la cible. Les protéines G changent d’état lors de la fixation et de l’hydrolyse du GTP. Dans la membrane, le clivage du phosphatidylinositol-4,5-bisphosphate produit notamment de l’inositol-1,4,5-trisphosphate, qui déclenche la libération de calcium du réticulum endoplasmique. Le mannose-6-phosphate contribue à l’adressage des hydrolases lysosomales.

**Équilibre acido-basique et réserve.** Le couple dihydrogénophosphate/hydrogénophosphate capte ou cède des protons autour du pH physiologique et contribue au pouvoir tampon intracellulaire. Certaines cellules accumulent aussi des polyphosphates qui servent de réserve de phosphate.

> [!METHODE]
> Pour tenir sur une page, associez à chaque rôle une propriété et un exemple. Les charges expliquent notamment la solubilité de nombreux intermédiaires phosphorylés. Pour l’ATP, comparez les énergies libres des réactifs et des produits du couplage. La rupture d’une liaison prise isolément demande un apport d’énergie.

## Partie II — Particularités de l’expression de l’argininosuccinate lyase humaine

**Rappel de cours** — En exclusion stérique, les grosses particules pénètrent peu dans les pores du gel et sortent tôt. En SDS-PAGE réductrice, les chaînes sont séparées et leur mobilité dépend surtout de leur masse. Le western blot permet ensuite de repérer une protéine parmi les chaînes séparées, à l’aide d’un anticorps.

### Q2

> [!INDICATION]
> Identifier la forme de l’enzyme que chaque technique permet d’observer. Quel effet ont la chaleur, le SDS et le réducteur ?

> [!INDICATION]
> Lire les deux masses sur les axes, les exprimer dans la même unité et former un rapport.

#### Solution

L’exclusion stérique conserve l’ASL sous forme active. La figure 1 situe sa masse apparente native à environ **200 kDa**. Dans la figure 2, le SDS et le chauffage dissocient les associations non covalentes, et le mercaptoéthanol réduit les ponts disulfure. L’électrophorèse donne alors une masse de chaîne d’environ **50 kDa**. Le nombre de sous-unités de cette masse est estimé par le rapport suivant.

$$n \simeq \frac{M_{\mathrm{native}}}{M_{\text{chaîne}}}$$

Le rapport des masses donne l’estimation suivante.

$$\boxed{n \simeq 4}$$

**L’ASL active est un tétramère de sous-unités de masse voisine**, ce qui concorde avec un homotétramère pour le produit du gène *ASL*.

En exclusion stérique, le volume d’élution $V_e$ est repéré par rapport au volume d’exclusion $V_0$. Le volume $V_t$ correspond à l’élution d’une espèce qui a accès à tout le volume du liquide.

$$K_{\mathrm{av}} = \frac{V_e - V_0}{V_t - V_0}$$

La taille hydrodynamique dépend aussi de la forme de la protéine. La calibration permet ici d’estimer la masse apparente avec une précision suffisante pour proposer quatre chaînes.

### Q3

> [!INDICATION]
> Identifier le témoin COS et la référence WT. Comparer séparément la hauteur et l’intensité des bandes.

#### Solution

Sur la figure 3, le témoin COS donne au plus un faible fond à la hauteur de l’ASL. Les échantillons WT ont une bande intense entre les repères de 43 et 68 kDa. D87G, Q286R et la double transfection donnent une bande de même mobilité apparente, plus faible et d’intensité variable entre essais.

**L’ASL est détectée dans les trois conditions mutantes, à une abondance inférieure au WT.** Les deux formes mutantes ont des mobilités trop proches pour que la bande de la double transfection renseigne sur leurs abondances respectives.

> [!PIEGE]
> L’intensité d’une bande renseigne sur l’abondance du produit détecté. L’activité vient d’un autre dosage. Pour expliquer les écarts d’abondance, on peut examiner la quantité d’ARNm, la stabilité de la protéine ou la quantité totale de protéines chargée sur le gel.

### Q4

> [!INDICATION]
> Lire les intitulés et les notes du tableau. Quel est le dénominateur de chaque mesure d’activité ?

> [!INDICATION]
> Comparer la double transfection aux deux transfections simples. Pour évaluer l’écart à abondance comparable, repérer la colonne qui tient compte du signal au western blot.

#### Solution

D’après le tableau 1, les trois conditions mutantes donnent des quantités d’ASL du même ordre, **environ 20 % du WT**. L’activité par milligramme de protéines cellulaires est de 1 900 pmol·min⁻¹·mg⁻¹ pour WT, de 15 pour D87G, inférieure à 1 pour Q286R et remonte à 130 lors de la double transfection. Le témoin sans construction a une activité nulle.

Après correction par l’abondance d’ASL, D87G conserve environ **4,5 %** de l’activité spécifique du WT, Q286R moins de **0,05 %**, et la double transfection environ **30 %**. **La coexpression des deux produits mutants restaure partiellement l’activité de l’enzyme, à abondance d’ASL comparable.**

L’activité brute relative de la double transfection correspond au rapport des activités par masse de protéines cellulaires totales, exprimé en pourcentage.

$$r_{\mathrm{brut}} = \frac{A_{\mathrm{double}}}{A_{\mathrm{WT}}}$$

$$r_{\mathrm{brut}} \simeq 6{,}8\,\%$$

L’estimation à partir de 130 et 1 900 est cohérente avec les 6,9 % du tableau. Le second rapport, fondé sur l’activité ramenée à l’intensité de bande, donne environ 30 %. Les deux pourcentages concernent respectivement l’extrait cellulaire et l’enzyme détectée.

### Q5

> [!INDICATION]
> Reprendre la structure native déduite en Q2. Quelles associations deviennent possibles lorsque deux formes de la chaîne sont produites dans une même cellule ?

> [!INDICATION]
> Pour chacune des chaînes, repérer laquelle des deux régions proches des positions 87 et 286 est intacte.

#### Solution

Dans les cellules doublement transfectées, des chaînes D87G et Q286R peuvent s’associer dans un même tétramère. Supposons qu’un site actif se construise à l’interface de plusieurs chaînes. Une chaîne Q286R fournit une région intacte autour d’Asp87 et une chaîne D87G une région intacte autour de Gln286. Certaines dispositions des chaînes peuvent alors reconstituer des sites actifs mieux fonctionnels que dans les tétramères homogènes mutants. La répartition des chaînes et les sites qui restent altérés rendent compte d’une restauration partielle. **Il s’agit d’un modèle de complémentation interallélique au sein de l’enzyme oligomérique.**

> [!METHODE]
> Un modèle de complémentation prédit des complexes qui réunissent les deux types de chaîne. On pourrait distinguer les formes par des marqueurs et vérifier que des complexes mixtes sont récupérés ensemble à l’état natif. Leur dosage d’activité testerait le lien entre assemblage et restauration.

## Partie III — Quelques aspects de la régulation de la bioluminescence chez la bactérie *Vibrio fischeri*

**Rappel de cours** — Un phénotype lumineux dépend du fonctionnement de la luciférase et des substrats qu’elle reçoit. Un surnageant acellulaire peut transférer un composé soluble. Une complémentation entre plasmides teste le rétablissement d’une fonction lorsque les deux copies mutées sont présentes dans la même cellule.

### Q6

> [!INDICATION]
> Découper le suivi en phases. Repérer les périodes où croissance, lumière in vivo et activité in vitro évoluent différemment.

#### Solution

Dans la figure 4, le nombre de cellules viables augmente, avec une phase initiale approximativement exponentielle puisque la courbe est presque rectiligne en coordonnées semi-logarithmiques. Jusqu’à environ 3 h, la lumière *in vivo* faiblit alors que l’activité *in vitro* reste basse et à peu près constante. Vers 3 à 4 h apparaît une forte remontée des deux signaux lumineux, de plusieurs ordres de grandeur. Après un maximum vers 7 à 8 h, l’émission *in vivo* diminue, tandis que l’activité *in vitro* se stabilise à un niveau élevé.

**La lumière mesurée dans la culture varie donc à la fois avec l’accumulation de luciférase et avec les conditions dans lesquelles celle-ci fonctionne.** Le dernier écart entre les deux courbes suggère une limitation de la réaction dans les cellules.

> [!METHODE]
> Sur une ordonnée logarithmique, une pente constante traduit une multiplication par le même facteur à intervalles réguliers. Les mesures du nombre de cellules et de la luminescence partagent le graphique. Chacune se lit dans sa propre unité.

### Q7

> [!INDICATION]
> Lister les ingrédients de la réaction et repérer ceux dont les auteurs maîtrisent l’apport dans le dosage sur enzyme extraite.

#### Solution

La mesure *in vivo* intègre la quantité de luciférase et la disponibilité de ses trois substrats, l’aldéhyde, le dioxygène et le FMNH₂. Dans la mesure *in vitro*, la luciférase est extraite et examinée avec un apport de substrats dans des conditions communes. La superposition de cette courbe avec celle du dosage de la luciférase permet de lire **l’évolution de l’abondance de l’enzyme**. Ainsi, un écart entre les deux mesures permet de rechercher une limitation de la réaction en culture.

La réaction éclaire le choix des contrôles de substrats dans la suite du sujet.

$$\mathrm{FMNH_2} + \mathrm{O_2} + \mathrm{RCHO} \longrightarrow \mathrm{FMN} + \mathrm{RCOOH} + \mathrm{H_2O} + h\nu$$

L’activité de l’enzyme extraite peut refléter à la fois le nombre de molécules d’enzyme et leur état fonctionnel. Ici, un dosage indépendant de l’abondance de luciférase confirme l’interprétation de la courbe in vitro.

### Q8

> [!INDICATION]
> Identifier le rôle de l’aldéhyde dans l’équation de la luciférase, puis comparer +ALD à la culture non traitée au moment du creux.

#### Solution

L’aldéhyde aliphatique à longue chaîne est un substrat de la luciférase. En ajouter permet de tester si sa disponibilité limite la réaction. Dans la figure 5, la courbe +ALD est au-dessus de la courbe *in vivo* pendant le creux, mais une baisse demeure. **La disponibilité de l’aldéhyde explique une partie de la baisse initiale.**

La comparaison de +CN+ALD avec +CN fournit un second indice pendant le creux. Un apport d’aldéhyde relève aussi le signal en présence de cyanure. L’aldéhyde peut donc rester limitant même lorsque la respiration est inhibée.

### Q9

> [!INDICATION]
> Suivre le devenir du dioxygène et du NADH quand la respiration fonctionne. Relier chacun à la réaction lumineuse.

#### Solution

Le cyanure inhibe la chaîne respiratoire. Il réduit ainsi la consommation respiratoire de dioxygène et peut laisser davantage de pouvoir réducteur disponible pour former le FMNH₂ à partir du FMN. La courbe +CN est relevée par rapport à la courbe *in vivo* durant le creux. **L’inhibition de la respiration révèle une limitation liée au métabolisme respiratoire.** La part du dioxygène et celle du FMNH₂ restent indéterminées dans ce montage.

La FMN réductase relie la luminescence au pouvoir réducteur fourni par le NADH.

$$\mathrm{FMN} + \mathrm{NADH} + \mathrm{H^+} \longrightarrow \mathrm{FMNH_2} + \mathrm{NAD^+}$$

Respiration et réduction du FMN peuvent se trouver en concurrence pour le pouvoir réducteur. Le cyanure agit sur la respiration, et la lumière rapporte l’effet indirect sur les substrats de la luciférase.

### Q10

> [!INDICATION]
> Comparer les deux traitements simples au traitement combiné. Quelle variation persiste lorsque les deux traitements sont appliqués simultanément ?

> [!INDICATION]
> Utiliser la superposition avec le dosage in vitro pour situer le moment où la quantité de luciférase commence à changer.

#### Solution

Pendant le creux initial, la luciférase extraite conserve une activité presque constante. Les deux traitements séparés atténuent le creux dans la culture et leur combinaison le supprime presque. La courbe +CN+ALD se superpose, d’après l’énoncé, à l’activité *in vitro*. **Au début, la baisse de lumière traduit une limitation conjointe par l’aldéhyde et par des ressources mobilisées par la respiration.** À la fin des quatre premières heures, l’activité *in vitro* remonte aussi. Sa concordance avec le dosage de l’enzyme indique qu’une augmentation de l’abondance de luciférase contribue alors à la forte remontée de lumière.

> [!METHODE]
> Dans cette comparaison à quatre conditions, chaque apport partiel isole une contribution et la combinaison teste leur effet cumulé. La mesure in vitro fournit une référence indépendante pour situer le changement d’abondance de l’enzyme.

### Q11

> [!INDICATION]
> Distinguer l’OD portée en abscisse de celle inscrite près de chaque courbe. Comparer la position des minima, puis les intensités à une même abscisse.

#### Solution

Dans la figure 6, chaque courbe rapporte la luminescence à l’OD₆₆₀ de la **culture receveuse**. Les chiffres portés près des courbes désignent l’OD₆₆₀ du **donneur**. La luminescence baisse d’abord, puis elle remonte. Par rapport à la courbe « COMP. », le surnageant d’un donneur peu dense, par exemple à 0,27, relève la luminescence à OD receveuse comparable. Avec les surnageants de donneurs plus denses, le minimum est généralement moins profond et la remontée survient à une OD plus faible. **L’avance de la remontée et le gain en luminescence augmentent globalement avec la densité du donneur.** Les courbes des donneurs les plus denses se rapprochent.

Vers une OD receveuse de 0,2, les courbes des donneurs les plus denses dépassent une unité de luminescence. La courbe de comparaison est de l’ordre du millième d’unité. Sur l’échelle logarithmique, cet écart représente plusieurs ordres de grandeur.

### Q12

> [!INDICATION]
> Chercher ce que le surnageant peut transporter d’une culture à l’autre. Relier la quantité apportée au délai et à l’amplitude de la réponse.

> [!INDICATION]
> Reprendre la distinction entre lumière de la culture et quantité de luciférase. Imaginer un effet possible à chacun de ces deux niveaux.

#### Solution

Le surnageant acellulaire peut contenir **un facteur diffusible produit et accumulé par les bactéries**. Les receveuses en produiraient elles-mêmes pendant leur croissance. Un surnageant peu concentré réduit le délai avant que le signal atteigne un niveau inducteur. Un surnageant plus concentré réduit davantage ce délai. Une réponse qui approche un maximum rendrait compte du rapprochement des courbes aux plus fortes densités du donneur. Le creux initial reste compatible avec les limitations métaboliques révélées par la figure 5.

Une autre explication de l’effet du surnageant serait un changement de composition du milieu qui améliore directement la réaction lumineuse, par exemple par l’apport d’un substrat. La quantité de luciférase des receveuses permet de départager ces effets.

> [!PIEGE]
> Une hausse de lumière à densité fixée peut venir de la quantité de luciférase ou de la disponibilité de ses réactifs. Le suivi de l’enzyme est nécessaire pour départager ces explications.

### Q13

> [!INDICATION]
> Concevoir une comparaison où seule varie la supplémentation. Préciser le témoin, les mesures et la prédiction associée à chaque hypothèse.

> [!INDICATION]
> Chercher comment suivre la production de luciférase indépendamment de la réaction lumineuse dans la culture.

#### Solution

Comparer des receveuses identiques, à OD comparable, avec du milieu frais ou une série de doses de surnageant acellulaire d’un même donneur, à volume final et conditions de milieu comparables. Suivre à la fois la croissance, la lumière de la culture, puis l’abondance ou l’activité *in vitro* de la luciférase. **Une hausse anticipée de la quantité de luciférase appuie l’hypothèse d’un inducteur**, tandis qu’une hausse immédiate de lumière à quantité d’enzyme stable appuie un apport métabolique. Un apport d’aldéhyde seul sert à tester cette dernière possibilité.

On peut ensuite fractionner le surnageant et rechercher l’activité inductrice dans les fractions, en les comparant à des fractions de milieu frais. La récupération de l’effet dans une fraction enrichie et sa disparition du surnageant appauvri appuieraient l’existence d’un facteur transférable.

On peut aussi examiner l’effet du surnageant sur une préparation où la quantité de luciférase est fixée. Un effet dans ce système soutiendrait une action sur la réaction elle-même. Dans les cultures, contrôler le pH et suivre la densité permet de repérer un effet général du milieu ou de la croissance.

### Q14

> [!INDICATION]
> Partir du phénotype d’E. coli sauvage, puis préciser ce que l’ajout du fragment change dans un même contexte cellulaire.

#### Solution

*E. coli* sauvage est dépourvue de luminescence, mais plusieurs clones qui possèdent le même fragment de 11 kb de *V. fischeri* émettent de la lumière avec une régulation proche de celle de la bactérie donneuse. **Le fragment suffit, dans cet hôte et avec le vecteur utilisé, à conférer un système de luminescence régulé.** Il porte les déterminants transférables du phénomène. Le métabolisme et la machinerie d’expression d’*E. coli* fournissent le contexte dans lequel ils fonctionnent.

> [!METHODE]
> Le transfert du fragment entier établit une suffisance dans le système testé. Pour localiser les séquences nécessaires, la suite du sujet examine les pertes de luminescence après perturbation de ce fragment.

### Q15

> [!INDICATION]
> Regarder les positions communes et distinctes des sites d’insertion. Tenir compte du signal d’arrêt de la transcription avant d’interpréter chaque cercle.

#### Solution

Dans les deux séries de la figure 7, une seule insertion peut abolir la luminescence et les insertions associées à ce phénotype se répartissent à de nombreuses positions. La carte repère **les régions dont l’intégrité contribue à la luminescence détectable** dans cet essai. Une insertion peut interrompre une séquence codante, une séquence régulatrice ou la transcription des gènes situés en aval sur le même transcrit. Plusieurs insertions à des positions distinctes peuvent donc avoir le même effet. Une région sans site repéré peut être dispensable dans cet essai, mais le grand nombre de plasmides traités ne garantit pas que toutes les positions aient reçu une insertion.

Les numéros 331, 335 et 336 sont regroupés au même emplacement sur la carte A. Les numéros identifient des plasmides d’insertion. Des insertions en des points distincts peuvent aussi entraîner le même phénotype si elles interrompent une même unité de transcription.

### Q16

> [!INDICATION]
> Lire une ligne à travers toutes les colonnes et regrouper les lignes au profil identique. Faire la même opération pour les colonnes.

> [!INDICATION]
> Pour une association lumineuse, demander ce que chaque copie peut apporter à la cellule malgré son insertion.

#### Solution

Dans la figure 8, les mutants A 331, 335 et 336 se comportent tous comme les mutants B 451, 450, 462 et 470. Les associations correspondantes donnent des colonies sombres. Les autres mutants A testés se comportent comme les mutants B 411, 421, 437, 415 et 416, et leurs associations sont également sombres. Les associations entre profils opposés, comme 331 avec 411 ou 347 avec 451, sont lumineuses.

**Il existe deux groupes de complémentation pour les insertions testées.** Dans une colonie lumineuse, chaque plasmide peut fournir la fonction manquante à l’autre. Plusieurs gènes d’une même unité de transcription peuvent être interrompus ensemble par une insertion polaire, ce qui explique que le nombre de groupes d’insertion puisse être inférieur au nombre de gènes.

> [!METHODE]
> Choisir une case sombre et une case lumineuse, puis prolonger la lecture sur les positions comparables. Le regroupement s’appuie sur le profil complet de restauration. Il rend compte des fonctions qui peuvent être fournies par l’autre copie dans la même cellule.

### Q17

> [!INDICATION]
> Chercher à l’extérieur du transposon l’élément qui manque au rapporteur. Comparer la rencontre de l’ARN polymérase avec le rapporteur dans les deux orientations.

#### Solution

Lorsqu’il est inséré dans une région transcrite, le gène rapporteur de la β-galactosidase peut être transcrit à partir d’un **promoteur du fragment de *V. fischeri*** situé en amont. Il faut que l’ARN polymérase arrive sur la séquence codante dans son sens de lecture. En orientation inverse, elle transcrit l’autre brin du rapporteur. Une expression dans environ la moitié des clones est compatible avec deux orientations d’insertion équiprobables, dont une seule est favorable. La séquence d’arrêt située après le rapporteur peut interrompre la transcription des gènes situés plus loin. Cela explique qu’un clone exprime la β-galactosidase tout en ayant perdu la luminescence.

> [!METHODE]
> Un promoteur fixe le point de départ et le sens de la transcription. Un rapporteur révèle cette activité quand il est placé sous le contrôle du promoteur et que son produit peut être traduit et détecté.

### Q18

> [!INDICATION]
> Reporter les deux sens d’expression du rapporteur sur la figure 7B. Regarder de quel côté de chaque zone la transcription doit commencer.

#### Solution

Dans la figure 7B, 411 est à droite de 453 et 421 est à gauche de 432. L’expression du rapporteur révèle une transcription **vers la gauche**, de 411 vers 453, et une transcription **vers la droite**, de 421 vers 432. Les deux groupes de la figure 8 s’expliquent donc par **deux unités de transcription divergentes**, dont les départs se situent à proximité de la jonction des deux régions. Les orientations identifient les sens de transcription, avec une localisation seulement approximative des promoteurs.

La lecture de la carte peut se résumer ainsi.

```text
453  ←  411        421  →  432
     vers la gauche   vers la droite
```

Chaque flèche part du côté où les ARN polymérases doivent arriver sur le rapporteur. La région médiane est celle où chercher les séquences de commande.

### Q19

> [!INDICATION]
> Partir du devenir des acides aminés marqués. Quel ADN est encore présent pendant l’incubation et quels produits la technique peut-elle révéler ?

#### Solution

Les acides aminés radioactifs révèlent des polypeptides synthétisés pendant l’incubation. Les minicellules conservent la machinerie de traduction et portent le plasmide, tandis que leur ADN chromosomique est absent. Les sept produits détectés sont **compatibles avec l’expression de sept gènes sur le fragment**, répartis entre les deux unités de transcription. Un plasmide sans insert permettrait d’attribuer à l’insert les bandes spécifiques qui s’ajoutent à celles du vecteur ou du fond cellulaire.

> [!PIEGE]
> Plusieurs formes d’un même polypeptide peuvent donner plusieurs bandes, et deux chaînes peuvent migrer ensemble. Le nombre d’unités génétiques est mieux étayé lorsqu’une expérience indépendante, ici celle de complémentation, donne le même nombre.

### Q20

> [!INDICATION]
> Repérer les blocs sombres sur la diagonale et relever les numéros correspondants. Comparer leur nombre à celui des produits détectés en Q19.

> [!INDICATION]
> Comparer l’étendue des effets d’une mutation ponctuelle et d’une insertion qui arrête la transcription.

#### Solution

La figure 9 montre sept blocs sombres le long de la diagonale et des associations lumineuses entre blocs. En lisant les numéros des deux plasmides à chaque intersection, on obtient les groupes suivants.

| Série 500 | Série 600 du même groupe |
| --- | --- |
| 501, 502 | 601, 602 |
| 560, 561 | 660, 661 |
| 525, 528 | 625, 628 |
| 546, 547 | 646, 647 |
| 508, 510 | 608, 610 |
| 505, 515 | 605, 615 |
| 537, 545 | 637, 645 |

**La figure est cohérente avec les résultats précédents.** Les mutations ponctuelles distinguent sept groupes, en accord avec les sept polypeptides. Une mutation ponctuelle peut inactiver un produit tout en laissant s’exprimer d’autres gènes du même transcrit. Les insertions polaires, elles, peuvent interrompre des séries de gènes et ramener leurs profils à deux ensembles.

Par exemple, 501 associé à 601 reste sombre et 501 associé à 660 est lumineux. Cette lecture à deux coordonnées identifie les partenaires qui apportent la fonction manquante. Les sept groupes génétiques précisent les fonctions situées dans les deux unités de transcription.

### Q21

> [!INDICATION]
> Pour chaque groupe, repérer le composé dont l’apport rétablit la lumière. Quelles fonctions doivent rester actives pour rendre ce rétablissement possible ?

> [!INDICATION]
> Distinguer une activité résiduelle constante d’une extinction dans toutes les conditions. Reprendre les étapes déjà mises en évidence.

#### Solution

| Mutants | Information fonctionnelle |
| --- | --- |
| 525, 528, 546, 547, 537, 545 | L’aldéhyde ajouté rétablit la lumière. Trois groupes concourent donc à la production ou à la disponibilité de l’aldéhyde. |
| 560, 561 | Le surnageant rétablit la lumière sans apport d’aldéhyde. Ce groupe est requis pour fournir le signal extracellulaire, auquel les mutants restent capables de répondre. |
| 508, 510, 505, 515 | Les deux groupes restent éteints dans les conditions testées. Ils correspondent à des fonctions indispensables à la réaction lumineuse. Les deux sous-unités de la luciférase sont des candidates. |
| 501, 502 | Une lumière très faible persiste sans réponse détectable aux conditions d’induction. Ce groupe est candidat pour la perception du signal ou l’activation de l’expression induite. |

**Le fragment porte donc des fonctions de synthèse des substrats, de production et de réponse au signal, et de réalisation de la réaction lumineuse.** Les rétablissements par apport externe localisent des étapes fonctionnelles et laissent ouverte l’identité biochimique précise de chaque produit.

> [!METHODE]
> Le sauvetage par un apport externe situe le défaut en amont du composé qui rétablit le phénotype. Pour les mutants qui restent éteints, doser l’activité de leur luciférase extraite avec tous ses substrats aiderait à distinguer une défaillance de l’enzyme d’un défaut d’approvisionnement cellulaire.

### Q22

> [!INDICATION]
> Utiliser la première piste comme repère de mobilité. Suivre séparément les intensités des deux bandes en lisant les pistes de gauche à droite.

#### Solution

La première piste de la figure 10 donne la position de l’ADN libre, dans la bande basse. Avec la protéine et les fortes quantités de surnageant, une bande haute prédomine. À mesure que la quantité de surnageant diminue, la bande haute s’atténue et la bande basse devient majoritaire. À 0,025 unité arbitraire, la bande haute est au plus très faible.

**Le surnageant favorise la formation d’un complexe retardé entre la protéine et la région 411–470.** Le surnageant seul et le remplacement par un autre fragment d’ADN donnent uniquement la migration de l’ADN libre. Ces témoins appuient la spécificité de l’association pour la région testée.

La position de la bande retardée reste à peu près la même. C’est sa part relative qui varie. Si l’intensité est proportionnelle à la quantité d’ADN marqué, cette part s’estime pour chaque piste à partir des intensités $I_{\mathrm{haut}}$ et $I_{\mathrm{bas}}$.

$$f_{\text{lié}} \simeq \frac{I_{\mathrm{haut}}}{I_{\mathrm{haut}} + I_{\mathrm{bas}}}$$

La figure permet une lecture qualitative de cette fraction. La concentration du principe actif dans le surnageant reste inconnue.

### Q23

> [!INDICATION]
> Rapprocher la localisation du fragment qui fixe la protéine et celle de la jonction entre unités de transcription. Relier l’effet du surnageant sur la liaison à son effet sur la lumière.

#### Solution

La protéine est candidate pour la fonction de **régulateur transcriptionnel activé par le signal du surnageant**. Sa fixation près de la jonction des unités de transcription peut augmenter l’expression du système luminescent lorsque ce signal s’accumule. Ce rôle concorde avec le phénotype des mutants 501 et 502, qui gardent une faible luminescence et perdent la réponse d’induction. Le retard en gel démontre une interaction avec l’ADN dans les conditions de l’essai. L’activation de la transcription est la fonction proposée.

Le modèle prédit que l’ajout du facteur et la présence de la protéine augmentent ensemble l’expression d’un rapporteur commandé par la région 411–470. Le retard en gel renseigne sur la liaison à l’ADN. L’association directe du facteur avec le régulateur reste à vérifier.

### Q24

> [!INDICATION]
> Distinguer ce que porte la construction rapporteur et ce que doit lui fournir la cellule. Dans quelles expériences retrouve-t-on chacun de ces éléments ?

> [!INDICATION]
> Relier la densité, le facteur du surnageant, la liaison à l’ADN et la transcription. Vérifier si l’une des fonctions induites peut renforcer le signal.

#### Solution

Chez *V. fischeri*, le fragment amont 411–470 confère au rapporteur β-galactosidase une régulation analogue à celle de la luciférase. Il porte donc des éléments régulateurs **en cis**. L’absence d’expression détectée chez *E. coli* sauvage s’explique si la réponse nécessite un facteur de *V. fischeri* agissant **en trans**, comme le régulateur sensible au signal.

```text
Unité luxR  ←  région 411–470  →  unité luxI et gènes de luminescence

Faible densité → peu de signal → faible transcription des gènes de luminescence

Densité élevée → accumulation du signal produit par les cellules
Signal + régulateur → régulateur actif
Régulateur actif → fixation près du promoteur de l’unité de luminescence
Promoteur activé → davantage de luciférase et de synthèse d’aldéhyde
Promoteur activé → davantage de synthèse du signal → autoinduction
```

Dans le modèle classique, LuxR désigne le régulateur et LuxI la protéine impliquée dans la production de l’autoinducteur. Leur action conjointe rend compte de **l’induction de l’expression de la luciférase par un signal extracellulaire accumulé à forte densité**.

> [!METHODE]
> Le comportement des mutants 560 et 561 s’explique si un apport extérieur supplée leur manque de signal. Les mutants 501 et 502 sont compatibles avec un défaut dans la réponse, ce qui rend compte d’un sauvetage différent. La boucle d’autoinduction du schéma prédit qu’une première activation peut s’amplifier à forte densité.

## Partie IV — Particularités de l’expression de *mod(mdg4)* chez la Drosophile

**Rappel de cours** — Un enhancer agit sur un promoteur situé sur le même ADN. Un isolateur interposé peut interrompre cette communication. Comparez les mouches au même contexte d’insertion, puis utilisez les deux anticorps et le dosage du messager pour remonter du phénotype vers la maturation de l’ARN.

### Q25

> [!INDICATION]
> Se servir de k et l pour identifier les caractères sauvages. Comparer ensuite a–b, c–d et e–f, qui partagent les mêmes insertions d’IoG.

#### Solution

La figure 11 compare des animaux porteurs de $y^2$ et $ct^6$ aux témoins sauvages k et l. En $mod^{+/+}$, l’abdomen est peu pigmenté et le bord de l’aile est tronqué ou échancré (a et b). IoG bloque donc l’action des enhancers de *yellow* et *cut* sur leurs promoteurs respectifs. L’effet est conservé en $mod^{A/+}$ ou $mod^{B/+}$.

En $mod^{B/B}$ (c et d), la pigmentation réapparaît par plages et le contour de l’aile se rapproche du sauvage. Le blocage exercé par IoG est atténué. En $mod^{A/B}$ (e et f), l’abdomen faiblement pigmenté et l’aile échancrée réapparaissent. **Les allèles A et B se complémentent donc pour la fonction de *mod* requise par IoG.** La létalité larvaire de $mod^{A/A}$ empêche la comparaison des adultes de ce génotype.

> [!METHODE]
> Les mutations d’insertion de y et ct sont conservées dans les trois comparaisons utiles. La variation du phénotype rapporte donc l’effet du fond mod sur IoG. La pigmentation et le contour de l’aile fournissent deux lectures de cette activité.

### Q26

> [!INDICATION]
> Comparer les signaux des deux anticorps et la présence du messager selon le génotype. À quel stade du trajet de l’ADN à la protéine la restauration devient-elle visible ?

> [!INDICATION]
> Dessiner les régions commune et spécifique de l’isoforme, puis chercher quelle contribution pourrait rester disponible chez chacun des deux mutants.

#### Solution

La bande de 115 kDa est détectée chez $mod^{+/+}$ et $mod^{A/B}$, et elle est absente chez $mod^{B/B}$ (figure 12). L’anticorps dirigé contre la partie codée par les premiers exons donne le même résultat pour cette bande et révèle les mêmes autres bandes dans les trois génotypes. L’absence précoce de la bande chez $mod^{A/A}$ et la présence d’un ARNm de l’isoforme uniquement avec un allèle sauvage ou chez $mod^{A/B}$ situent le rétablissement au niveau de la production de l’ARNm.

**Un trans-épissage entre pré-ARN issus des deux allèles** explique les résultats. Supposons que l’allèle A conserve un précurseur 3′ utilisable, portant des exons propres à l’isoforme de 115 kDa, et que l’allèle B fournisse un précurseur 5′ utilisable, portant les premiers exons communs. Leur jonction chez $mod^{A/B}$ permet de produire un ARNm complet, puis la protéine portant les deux régions reconnues par les anticorps. Chaque homozygote mutant manque d’une des contributions pour cette isoforme. Les autres isoformes peuvent utiliser la partie commune fournie par B et d’autres exons terminaux. La viabilité de $mod^{B/B}$ malgré l’absence de bande de 115 kDa suggère que la létalité de $mod^{A/A}$ implique une atteinte plus large.

Le second anticorps permet d’éprouver une explication limitée à la perte de l’épitope touché par B. Si l’isoforme de 115 kDa était encore présente chez B/B, sa partie commune devrait fournir un signal. Le profil des deux anticorps et celui de l’ARNm renforcent donc l’interprétation fondée sur l’épissage. La jonction proposée se représente ainsi.

```text
Pré-ARN de B (exons communs 5′) + pré-ARN de A (exons spécifiques 3′)
                  ↓ trans-épissage
ARNm mature (5′ de B relié au 3′ de A) → isoforme de 115 kDa
```

Pour tester l’hypothèse, on chercherait sur un même ADN complémentaire de l’ARNm de 115 kDa un marqueur de B du côté 5′ et un marqueur de A du côté 3′. L’ADN génomique des mêmes individus servirait à vérifier que les marqueurs restent portés par des allèles distincts.

## Bilan

- Pour une question de biochimie de cours, relier une propriété chimique à une fonction, puis l’illustrer par une réaction ou une molécule. Les rôles du phosphate couvrent notamment la structure, le couplage énergétique et la régulation.
- Pour une protéine, distinguer masse native, masse de chaîne, abondance et activité rapportée à la quantité de protéine détectée. Pour l’ASL, la normalisation précède la proposition d’un tétramère mixte.
- Pour un système régulé, rapprocher les mesures de croissance, de phénotype et de quantité d’enzyme. Suivre les sauvetages par ajout de composés, puis distinguer mutation polaire, mutation ponctuelle et effet d’une séquence régulatrice en cis.
- Pour une hypothèse de maturation de l’ARN, comparer la distribution du phénotype, de la protéine et du messager selon les génotypes. Chez la drosophile, ces trois observations soutiennent une contribution de chaque allèle à l’ARNm restauré.
