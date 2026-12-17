# ENS de Lyon Second concours — Biologie-biochimie 2011 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

L’épreuve dure **trois heures**, sans document ni calculatrice. Elle porte sur le VIH-1, nommé HIV-1 dans l’énoncé. On peut traiter les trois parties indépendamment, avec les durées proposées dans le sujet.

- **Partie I, 30 min.** Un exposé de deux pages au maximum, figure comprise, sur le cycle d’un rétrovirus. Les figures 1 et 2 aident à associer les constituants de la particule et les étapes du cycle.
- **Partie II, 1 h 30.** Une série d’expériences sur Tat permet de passer de la mesure de l’activité d’un rapporteur à un modèle de la régulation de la transcription. Les notions importantes sont les étapes de la transcription eucaryote, la structure de l’ARN, la liaison ARN–protéine et la phosphorylation.
- **Partie III, 1 h.** On suit les différentes classes d’ARN viraux et la localisation de Rev. L’épissage, la reconnaissance par une sonde et les échanges entre noyau et cytoplasme donnent les clés de l’analyse.

Les questions de cours et de méthode, de la tige-boucle aux contrôles de transfection, se traitent rapidement. Pour les gels à nombreuses pistes, relever d’abord ce que l’on détecte et repérer deux pistes qui ne diffèrent que par un facteur. Garder quelques minutes à la fin de chaque partie expérimentale pour le schéma de synthèse.

## Partie I — Le cycle de HIV-1

Le cycle se suit à la fois par les formes successives du génome et par les compartiments traversés. Sur le schéma, chaque flèche doit désigner un événement biologique.

### Q1

> [!INDICATION]
> Distinguer les constituants déjà présents dans le virion de ceux que la cellule produira au cours du cycle. Utiliser les deux figures pour retrouver les acteurs majeurs.

> [!INDICATION]
> Suivre le génome de la particule qui entre jusqu’à celui des particules qui sortent. Placer sur ce trajet les changements de nature de l’acide nucléique et le passage par le noyau.

#### Solution

**Entrée.** Le VIH-1 est un rétrovirus enveloppé qui possède deux copies de son ARN génomique simple brin dans la capside. À la surface d’une cellule cible, par exemple un lymphocyte T CD4, la glycoprotéine gp120 reconnaît le récepteur CD4 puis un corécepteur tel que CCR5 ou CXCR4. La glycoprotéine transmembranaire gp41 permet alors la fusion de l’enveloppe du virus et de la membrane cellulaire. La décapsidation rend accessibles le génome et les enzymes apportées par la particule.

**Formation du provirus.** La transcriptase inverse produit de l’ADN double brin à partir de l’ARN viral. L’ADN gagne le noyau et l’intégrase l’insère dans un chromosome. L’ADN viral intégré, ou provirus, devient une matrice pour la transcription.

**Expression du provirus.** L’ARN polymérase II cellulaire transcrit le provirus à partir du LTR 5′. Tat stimule l’élongation. L’épissage produit plusieurs familles d’ARN, dont certaines gardent des introns. Rev permet l’export de ces formes longues. Dans le cytoplasme sont traduites les polyprotéines Gag et Gag-Pol. Les glycoprotéines Env sont synthétisées dans la voie sécrétoire puis acheminées à la membrane plasmique.

**Sortie et maturation.** Des protéines virales et deux copies d’ARN génomique s’assemblent à la membrane plasmique. La particule bourgeonne en emportant une enveloppe lipidique portant Env. Le clivage de Gag et Gag-Pol par la protéase virale réorganise la capside et permet la maturation en particule infectieuse.

```text
Virion → attachement, fusion et décapsidation
                         ↓
ARN génomique → ADN double brin → provirus dans le noyau
                                         ↓ transcription
                                    ARN viraux
                       ┌─────────────────┴─────────────────┐
           protéines après traduction             ARN à encapsider
                       └─────────────┬─────────────────────┘
                            Assemblage à la membrane
                                     ↓ bourgeonnement
                              Particule immature
                                     ↓ protéase
                                Virion mature
```

> [!METHODE]
> Suivre le génome donne l’ossature de l’exposé. Associer ensuite une enzyme à chaque étape qu’elle catalyse. Le schéma suffit à illustrer les deux devenirs des ARN viraux et à distinguer la sortie de la maturation.

## Partie II — Fonctions de la protéine Tat

Les expériences mesurent successivement l’activité d’un rapporteur, l’abondance des ARN puis les interactions entre molécules. Pour établir le rôle de Tat, il faut remonter du produit final à l’étape de l’expression sur laquelle agit le facteur.

### Q2

> [!INDICATION]
> Lire le niveau d’activité dans les deux conditions et l’unité employée. Remonter ensuite de l’activité de CAT vers les étapes qui précèdent sa production.

#### Solution

Sans Tat, l’activité CAT est proche du niveau de base. Avec Tat, elle atteint environ 50 unités arbitraires (figure 4). **La présence de Tat augmente fortement l’activité du rapporteur.**

Une augmentation d’activité peut venir d’un plus grand nombre de molécules de CAT actives. Cette quantité dépend de la production et de la stabilité de l’ARNm, de l’efficacité de sa traduction et de la stabilité de la protéine CAT. L’activité par molécule de CAT pourrait elle aussi varier. À ce stade, chacune de ces possibilités est compatible avec la mesure.

> [!METHODE]
> Un gène rapporteur fournit une mesure indirecte. Identifier le produit effectivement dosé et dérouler les étapes entre le changement introduit et le signal observé.

### Q3

> [!INDICATION]
> Identifier la molécule reconnue par la sonde. Comparer Tat− et Tat+ aux mêmes temps puis chercher quelles hypothèses de la Q2 prédisent cette différence.

#### Solution

Un Northern blot sépare les ARN selon leur taille puis révèle ceux qui s’hybrident avec la sonde. Ici, la sonde reconnaît les ARN contenant la séquence CAT. Le signal devient net avec Tat aux deux derniers temps de la figure 5, à 24 et à 36 minutes selon la légende. En l’absence de Tat, aucun signal comparable ne se détache aux mêmes temps.

**Les ARN portant la séquence CAT s’accumulent davantage en présence de Tat.** L’augmentation d’activité de la Q2 peut donc s’expliquer par un effet sur la synthèse ou la stabilité de ces ARN. Une action limitée à la traduction, à la durée de vie de CAT ou à son activité spécifique ne rendrait pas compte, à elle seule, de la différence observée sur les ARN.

> [!PIEGE]
> Une mesure d’abondance à un instant donné résulte à la fois de la synthèse et de la disparition de l’ARN. La seule intensité d’une bande ne donne pas la vitesse de transcription.

### Q4

> [!INDICATION]
> Repérer quelle molécule porte le marquage dans la légende de la figure 6. Se demander quelle partie de la sonde peut résister à la RNase lorsque l’ARN cible est présent.

> [!INDICATION]
> Situer le démarrage de la transcription, la fin de la zone sondée et la séquence CAT sur la figure 6b. Comparer cette sonde à celle de la figure 5.

#### Solution

La lecture suit la légende de la figure 6, qui indique une **sonde d’ARN antisens radioactive**. La partie de la sonde qui s’apparie à un ARN cible forme un duplex protégé. La RNase A dégrade les portions d’ARN restées simple brin, notamment la partie de la sonde qui s’étend en amont du site d’initiation.

```text
ARN nucléaires + sonde ARN antisens marquée
                   ↓ hybridation
Duplex sur les séquences complémentaires
                   ↓ RNase A
Fragments de sonde protégés dans les duplex
                   ↓ électrophorèse puis autoradiographie
Bandes selon la longueur des fragments protégés
```

La piste 1, issue de cellules non transfectées, contrôle le signal de fond. En piste 2, avec Tat, la forte bande de **205 nucléotides** signifie que l’ARN a protégé la sonde du site +1 jusqu’à son extrémité en +205. Le transcrit atteint donc au moins cette position. La mesure donne la taille de la portion protégée.

En piste 3, sans Tat, le signal prédominant est à **59 nucléotides**. La transcription démarre, puisque la sonde est protégée près de son origine. La faible longueur protégée indique que des ARN courts s’accumulent, ce qui est compatible avec un arrêt précoce de l’élongation.

Dans la figure 5, la sonde est dirigée contre CAT, une région située en aval du LTR. Un ARN court qui s’arrête à proximité de l’initiation ne contient pas cette région. Un ARN détecté par la sonde CAT migre selon la taille du transcrit entier. Le fragment du LTR de 205 nucléotides est produit spécifiquement par le test de protection.

### Q5

> [!INDICATION]
> Interpréter séparément la présence d’un ARN court et la présence d’un ARN qui protège la sonde sur toute la région transcrite qu’elle couvre.

#### Solution

La présence du fragment de 59 nucléotides sans Tat indique que le recrutement de la polymérase et le démarrage de la transcription ont pu avoir lieu. Le signal de 205 nucléotides devient prédominant avec Tat. **Tat favorise donc principalement l’élongation productive après l’initiation.**

On peut proposer que Tat favorise la reprise d’une polymérase en pause au début du transcrit ou qu’elle limite les terminaisons précoces. Elle pourrait agir sur la polymérase ou en mobilisant un facteur d’élongation cellulaire. La taille des fragments protégés établit la position du changement observé sur les ARN et guide la recherche de son mécanisme.

### Q6

> [!INDICATION]
> Suivre le marquage et comparer la hauteur de la bande repérée par le triangle à celle de l’acide nucléique libre. Examiner ensuite les deux panneaux.

#### Solution

Dans le gel non dénaturant de la figure 7, la sonde libre migre vers le bas. Le triangle repère **un retard de migration de l’ARN TAR** après incubation avec Tat. L’ARN porte le marquage, donc la bande retardée contient cet ARN. L’expérience avec Tat purifiée étaye l’existence d’une association directe entre Tat et l’ARN TAR.

L’ADN correspondant à TAR reste près de la position de l’acide nucléique libre, sans forme retardée comparable. La comparaison indique que la reconnaissance détectée ici dépend de la forme ARN de TAR, qui peut adopter une structure propre.

### Q7

> [!INDICATION]
> Comparer le support de la séquence reconnue et le moment auquel elle devient disponible. Faire le lien avec l’étape identifiée en Q5.

#### Solution

Dans un schéma classique de régulation transcriptionnelle, un facteur se lie à une séquence d’ADN régulatrice et influence le recrutement de la polymérase ou l’initiation. La séquence TAR est inscrite dans le provirus, en aval du site de démarrage, et se retrouve au début du transcrit.

**Le site reconnu par Tat est porté par l’ARN naissant.** Sa formation suppose que la transcription ait déjà commencé. Cette reconnaissance permet une action sur le complexe de transcription au début de l’élongation. TAR est ainsi un élément qui agit sur le transcrit qui le porte, tandis que la protéine Tat peut agir sur un transcrit distinct de celui qui a permis sa synthèse.

### Q8

> [!INDICATION]
> Suivre le brin depuis +1. Comparer la nature des bases reliées par les traits pleins et de celles reliées par des pointillés.

#### Solution

**TAR présente une structure secondaire en tige-boucle.** Le brin se replie sur lui-même. L’appariement entre bases de régions complémentaires, par des liaisons hydrogène, rapproche deux segments du même ARN et forme la tige. Les nucléotides sans partenaire dans ce schéma forment la boucle terminale et des renflements le long de la tige.

Les traits pleins relient des paires canoniques A–U et G–C. Les pointillés relient des bases G et U, qui peuvent former un appariement non canonique. La liaison entre deux bases ainsi dessinée se distingue de la liaison covalente qui relie deux nucléotides successifs du brin.

### Q9

> [!INDICATION]
> Repérer le sucre, le groupe qui lui est lié et la présence éventuelle de phosphate. Comparer l’ensemble au substrat d’une kinase.

#### Solution

La figure 9 montre un ribose sous forme cyclique lié à un hétérocycle azoté, le benzimidazole, portant deux atomes de chlore. Le sucre ne porte pas de groupement phosphate. **Le DRB est un analogue de nucléoside.**

L’association d’un ribose et d’un hétérocycle rappelle le motif des nucléosides puriques. CDK9, la sous-unité catalytique de p-TEFb, doit fixer un nucléotide donneur pour transférer un phosphate à une protéine. On peut proposer que le DRB occupe un site de liaison au donneur et gêne la réaction. La formule suggère cette hypothèse, dont la vérification demanderait des arguments de cinétique enzymatique.

### Q10

> [!INDICATION]
> Retrouver ce qui est nécessaire pour initier la transcription sur un promoteur eucaryote. Pour la résine, distinguer ce qui reste fixé de ce que l’on recueille.

#### Solution

L’ARN polymérase II catalyse la synthèse d’ARN, mais elle a besoin des facteurs généraux de transcription pour initier spécifiquement au promoteur. Ceux-ci contribuent à la reconnaissance du promoteur, au recrutement de la polymérase et à la formation du complexe de préinitiation. **Les extraits nucléaires apportent ces facteurs** et peuvent aussi apporter des protéines qui interviennent après l’initiation.

Une protéine reconnue par l’anticorps fixé sur la résine est retenue, éventuellement avec des partenaires qui lui sont associés. L’extrait dNe est ainsi **immunodéplété en p-TEFb**. L’extrait Ne a subi le même passage sur résine, avec un anticorps non spécifique. Il permet de comparer l’effet de la déplétion spécifique à celui de la manipulation de l’extrait.

### Q11

> [!INDICATION]
> Dans chacun des trois groupes de pistes, comparer les mêmes conditions avec et sans Tat, puis avec et sans DRB.

> [!INDICATION]
> Repérer les trois pistes qui contiennent Tat sans DRB. Vérifier ce que la déplétion change et ce que l’ajout de p-TEFb rétablit. Tenir compte de la taille minimale détectable.

#### Solution

Le marquage révèle les ARN synthétisés et retenus dans le gel. La figure 10 comporte quatre conditions pour chaque type d’extrait. Les comparaisons suivantes isolent le rôle de Tat, de l’inhibiteur et de p-TEFb.

| Pistes | Lecture du gel | Déduction |
|---|---|---|
| 1 et 2 | La piste 2, avec Tat, présente un signal bien plus fort que la piste 1. | Tat stimule la production d’ARN suffisamment longs pour rester dans le gel. |
| 3 et 4 | Sous DRB, le signal reste très faible, même avec Tat en piste 4. | Comparé à la piste 2, le signal de la piste 4 montre l’inhibition de la stimulation par le DRB. |
| 5 à 8 | Avec l’extrait déplété, le signal de la piste 6, avec Tat sans DRB, devient très faible. Les autres pistes n’ont pas de signal notable. | La déplétion compromet la stimulation par Tat. |
| 9 à 12 | L’ajout de p-TEFb restaure un signal fort en piste 10 (Tat sans DRB). Les pistes 9, 11 et 12 restent très faibles. | La restauration dépend de Tat et demeure sensible au DRB. |

**p-TEFb est nécessaire à la forte stimulation de la production d’ARN longs par Tat dans cet extrait.** La réapparition du signal après ajout de p-TEFb relie la perte de réponse à la déplétion spécifique. L’extrait fournit toujours les autres facteurs de transcription.

> [!PIEGE]
> Les ARN de moins de 200 nucléotides sont sortis du gel. Une piste sans bande détectable reste compatible avec une initiation suivie d’une élongation trop courte.

### Q12

> [!INDICATION]
> Prendre la piste 1 pour repère de la sonde libre. Examiner si la cycline T suffit à déplacer l’ARN, puis ce qui change quand elle est associée à Tat.

> [!INDICATION]
> Dans les pistes 5 et 6, seule la sonde radioactive est visible. Prédire l’effet d’un compétiteur non marqué s’il reconnaît le même ensemble de protéines que la sonde.

#### Solution

| Piste | Interprétation du signal |
|---|---|
| 1 | L’ARN TAR marqué est libre. |
| 2 | La cycline T seule ne produit aucun retard détectable. |
| 3 | Avec Tat seule, une partie de l’ARN TAR migre plus lentement. |
| 4 | Tat et la cycline T donnent une bande davantage retardée et plus intense que celle de la piste 3. |
| 5 | Le TAR sauvage non marqué capte une partie des protéines qui se liaient à la sonde. La bande retardée marquée disparaît. |
| 6 | Le TAR muté non marqué ne produit pas de compétition détectable dans ces conditions. Le retard de la sonde est conservé. |

**La cycline T contribue à la formation d’un complexe stable associant Tat à TAR.** Le retard supplémentaire est compatible avec un complexe associant les trois partenaires. Les deux compétiteurs permettent de tester la sélectivité de cette interaction. Le TAR sauvage concurrence la sonde beaucoup plus efficacement que le TAR muté, ce qui relie la reconnaissance aux propriétés de la séquence et de la structure de TAR.

> [!METHODE]
> Dans un retard sur gel, la position d’une bande renseigne sur la mobilité du complexe. Sa radioactivité vient de la sonde qu’il contient. Un ARN compétiteur non marqué peut se lier aux protéines sans apparaître sur l’autoradiographie.

### Q13

> [!INDICATION]
> En A, prendre pour référence la piste sans nucléotide, puis repérer la forme qui apparaît avec un donneur de phosphate. En B, déterminer ce que le remplacement de l’extrait entier permet d’attribuer à une préparation précise.

#### Solution

Le CTD contient des acides aminés à chaîne latérale hydroxylée qui peuvent porter un phosphate. Dans le panneau A, le départ est dominé par IIa. L’ATP fait apparaître IIo, la bande qui migre plus lentement. **IIo est la forme hyperphosphorylée et IIa la forme peu ou pas phosphorylée.**

Le GTP favorise aussi la conversion dans l’extrait, avec un effet net à des concentrations plus élevées que pour l’ATP. Le CTP et l’UTP y laissent prédominer IIa. Dans la série à ATP fixé, des concentrations croissantes de DRB font progressivement disparaître la forme IIo. L’effet de l’inhibiteur sur la phosphorylation est donc dépendant de sa concentration.

Dans le panneau B, la préparation de p-TEFb remplace l’extrait nucléaire. En présence d’ATP, la forme IIa laisse progressivement place à IIo au cours du temps. **Cela attribue à p-TEFb une capacité de phosphorylation du CTD en présence d’ATP.** Le résultat avec le GTP concerne l’extrait complet, qui contient d’autres enzymes, tandis que la préparation de p-TEFb est testée avec l’ATP.

### Q14

> [!INDICATION]
> Dire ce que révèle la coloration à l’argent, puis identifier l’origine du marquage radioactif dans l’autre panneau. Déterminer à quoi sert chacun des deux témoins.

#### Solution

La coloration du panneau gauche révèle les protéines de la préparation purifiée. La bande IIa y est beaucoup plus intense que la bande IIo. **La forme IIa domine dans la population totale échantillonnée.**

Dans le panneau droit, le marquage est introduit dans les ARN par incorporation de nucléotides radioactifs. L’exposition aux UV crée des liaisons covalentes entre des molécules en contact. Elle permet donc à l’ARN marqué de rester associé à la polymérase qui le porte lors de l’électrophorèse. En piste 1, la bande radioactive est à la hauteur de IIo. **La forme IIo est celle que l’expérience associe principalement à l’élongation.**

En piste 2, l’inhibiteur empêche la production d’ARN marqué par la polymérase. En piste 3, l’absence d’UV empêche le pontage. Même si la synthèse d’ARN a eu lieu, le marquage ne reste pas associé à la protéine pendant la migration. Ces deux témoins expliquent l’absence de bande radioactive à la hauteur de l’enzyme.

> [!PIEGE]
> Le panneau de gauche informe sur l’abondance des formes dans la préparation. Le panneau de droite révèle l’association à un ARN synthétisé pendant la réaction. Une conclusion sur l’élongation se fonde sur ce second type de signal.

### Q15

> [!INDICATION]
> Dérouler le trajet depuis le LTR jusqu’à l’ARN long. Situer les étapes étayées par la protection à la RNase, le retard sur gel, la déplétion et la phosphorylation.

#### Solution

```text
LTR 5′ → initiation par l’ARN polymérase II
                      ↓
           ARN naissant portant TAR
                      ↓ liaison de Tat
        Complexe TAR–Tat près de la polymérase
                      ↓ recrutement de p-TEFb (cycline T et CDK9)
           Phosphorylation du CTD par CDK9
                      ↓
        Polymérase IIo en élongation productive
                      ↓
                Transcrits longs
```

La transcription peut démarrer en l’absence de Tat, comme l’indiquent les ARN courts. Lorsque la région TAR se replie sur le transcrit naissant, Tat s’y fixe. L’association avec la cycline T rend compte du recrutement de p-TEFb à proximité de l’ARN polymérase. CDK9 phosphoryle le CTD. **Le modèle relie ainsi la fixation de Tat sur TAR au franchissement de la pause précoce et à la production de transcrits longs.**

La déplétion de p-TEFb affaiblit la réponse à Tat et l’ajout de p-TEFb la rétablit. Le DRB inhibe la phosphorylation et la production d’ARN longs stimulée par Tat. Le pontage aux UV relie enfin la forme IIo à la polymérase en cours d’élongation.

## Partie III — Fonctions de la protéine Rev

La taille d’un ARN, la présence de régions détectées par une sonde et sa localisation apportent trois informations complémentaires. Les expériences de marquage de Rev suivent quant à elles la protéine qui influe sur le devenir des ARN.

### Q16

> [!INDICATION]
> Repérer le contrôle du Northern et comparer chaque mutant au sauvage. Chercher ensuite à quelle étape un seul transcrit primaire peut donner plusieurs classes de taille.

#### Solution

Le panneau inférieur détecte l’ARNm de la β-actine, d’origine cellulaire. Un signal est visible dans les quatre pistes. Ce contrôle indique que les échantillons contiennent des ARN détectables et permet de contrôler leur dépôt et leur transfert. La piste 1 du panneau supérieur, issue de cellules non transfectées, fournit le niveau de fond de la sonde virale.

La piste 2, correspondant au sauvage, révèle trois classes de taille, **9,2 kb, 4,3 kb et 1,8 à 2 kb**. Le promoteur unique conduit à proposer un précurseur primaire commun de 9,2 kb. Selon les régions retenues lors de l’épissage, plusieurs classes plus courtes en dérivent.

Dans la piste 3, la mutation de Tat réduit fortement l’ensemble des signaux viraux, tandis que le signal de β-actine est présent. Ce résultat est cohérent avec l’effet de Tat sur la transcription productive, en amont de la formation des différentes classes.

Dans la piste 4, la mutation de Rev fait tomber les deux grandes classes sous le seuil de détection. Le signal de la plus petite classe augmente par rapport au sauvage. **Rev favorise sélectivement l’accumulation des ARN longs.** Dans un premier modèle, sa présence limite l’épissage qui produit les petits ARN. Dans un second, elle favorise le maintien des formes longues, par exemple en permettant leur accès au cytoplasme ou en augmentant leur stabilité.

> [!METHODE]
> Comparer d’abord une même classe d’ARN entre différentes pistes. Deux classes de taille différente peuvent fixer la sonde du génome entier sur des longueurs différentes, ce qui complique la comparaison directe de leurs intensités.

### Q17

> [!INDICATION]
> Lire le tableau par colonnes, en repérant quelles séquences disparaissent successivement des classes de plus petite taille. Garder la colonne RRE pour la question suivante.

#### Solution

| Classe | Régions détectées parmi les quatre demandées | Interprétation |
|---|---|---|
| 9,2 kb | gag, env, Tat et Rev | La taille correspond à celle du génome viral et les quatre régions sont présentes. Il s’agit de la classe non épissée. |
| 4,3 kb | env, Tat et Rev | La région détectée par la sonde gag a été perdue. Un épissage partiel du précurseur explique cette combinaison. |
| 1,8 à 2 kb | Tat et Rev | Les régions détectées par les sondes gag et env ont été perdues. Plusieurs ARN davantage épissés peuvent contribuer au signal. |

Les ARN de 4,3 kb et de 1,8 à 2 kb conservent des régions communes avec le transcrit de 9,2 kb tout en perdant certaines séquences internes. **Le tableau confirme l’hypothèse d’un épissage différentiel du même transcrit primaire.** Chaque résultat positif concerne une classe de taille. Plusieurs isoformes peuvent y contribuer et conserver des séquences différentes.

### Q18

> [!INDICATION]
> Ajouter le RRE aux classes où sa sonde révèle un signal. Représenter les trois classes à partir du même précurseur et faire figurer la légende de chaque case.

#### Solution

```text
LTR 5′ → transcrit primaire
                  │
                  ├─ Forme non épissée
                  │  9,2 kb ───── [gag] [env] [Tat] [Rev] [RRE]
                  │
                  ├─ Épissage partiel
                  │  4,3 kb ─────       [env] [Tat] [Rev] [RRE]
                  │
                  └─ Épissages multiples
                     1,8–2 kb ───             [Tat] [Rev]
```

Chaque case correspond à un signal positif pour la sonde indiquée. Les colonnes reprennent l’ordre du tableau, et la longueur des traits est conventionnelle. **Les ARN qui gardent le RRE sont les formes non et partiellement épissées.** Les mesures d’hybridation suffisent pour représenter la présence des régions sondées dans chaque classe. La cartographie précise des jonctions demanderait d’autres données.

### Q19

> [!INDICATION]
> Distinguer une action sur la formation d’une classe de taille d’une action sur le devenir de cette classe dans la cellule. Se demander quelle observation permettrait de comparer ces deux modèles.

#### Solution

La liaison de Rev au RRE peut expliquer que son effet concerne les grandes classes, qui conservent cette région sous forme d’ARN.

1. **Effet sur l’épissage.** Rev pourrait ralentir l’excision d’une région qui contient le RRE. Les formes longues persisteraient alors davantage et produiraient moins d’ARN complètement épissés.
2. **Effet sur l’export.** Rev pourrait permettre aux formes qui contiennent le RRE de passer du noyau au cytoplasme. Des ARN longs seraient alors soustraits à l’épissage nucléaire ultérieur.

La répartition d’un même ARN entre noyau et cytoplasme est la donnée qui permet de tester l’hypothèse d’export.

### Q20

> [!INDICATION]
> Énumérer les formes que peut prendre l’ARN issu du rapporteur à deux exons. Déterminer si la sonde d’exon reconnaît chacune d’elles et les classer selon leur taille.

> [!INDICATION]
> Comparer les pistes Rev− et Rev+ dans chaque fraction. Suivre séparément la bande supérieure et la bande inférieure.

#### Solution

L’exon reconnu par la sonde appartient à la fois au précurseur et au produit de l’épissage. **La bande supérieure est l’ARN non épissé qui conserve l’intron contenant le RRE. La bande inférieure est l’ARN épissé qui a perdu cet intron.**

| Pistes | Observation | Interprétation |
|---|---|---|
| 1 | Aucun signal dans le témoin dépourvu du rapporteur pRRE. | Les bandes des autres pistes proviennent du rapporteur. |
| 2 et 3 | Les deux formes sont présentes dans les ARN totaux, sans et avec Rev. | Les deux formes sont produites. L’épissage a lieu même avec Rev. |
| 4 et 5 | Les deux formes sont détectées dans le noyau, sans et avec Rev. | Le substrat non épissé existe déjà dans le noyau sans Rev. |
| 6 et 7 | Dans le cytoplasme, on détecte l’ARN court dans les deux conditions. L’ARN long apparaît avec Rev. | La présence cytoplasmique de la forme qui conserve le RRE dépend de Rev. |

**Rev favorise l’export nucléaire de l’ARN porteur du RRE**, selon le modèle qui rend compte à la fois de sa présence nucléaire et de son apparition cytoplasmique. Le maintien d’un signal court avec Rev atteste que le rapporteur continue de subir un épissage. La figure mesure les quantités dans chaque compartiment, de sorte qu’une contribution de la stabilité de l’ARN cytoplasmique reste possible.

### Q21

> [!INDICATION]
> Comparer le même champ en lumière blanche et en fluorescence. Revenir à la manière dont les cellules acquièrent la capacité de produire Rev.

#### Solution

La figure 16d permet de voir des cellules dont le signal anti-Rev est inférieur au seuil de détection dans la figure 16c. La transfection d’une population de cellules est généralement partielle. Des cellules peuvent aussi exprimer Rev en quantité insuffisante pour être détectées.

**Les cellules sans signal constituent un contrôle interne du bruit de fond.** Elles ont subi la même fixation et le même marquage que les cellules fluorescentes. Leur faible fluorescence aide à attribuer le signal intense des cellules voisines à la présence de Rev.

### Q22

> [!INDICATION]
> Reporter les zones brillantes de a et c sur les images correspondantes b et d. Comparer le compartiment où elles se trouvent à celui où agissent les ribosomes.

#### Solution

Les plages brillantes se situent à l’intérieur des noyaux et apparaissent sous forme de foyers. **Rev présente une accumulation nucléaire, avec des foyers compatibles avec les nucléoles.** L’identification de ces foyers sur la figure est morphologique.

Les ribosomes qui traduisent Rev se trouvent dans le cytoplasme. La concentration nucléaire observée suppose un déplacement ou une accumulation après la traduction. Un signal de localisation nucléaire peut être reconnu par des protéines d’import qui facilitent le passage de Rev par les pores nucléaires. Des interactions avec des constituants nucléolaires peuvent ensuite contribuer à sa rétention locale.

### Q23

> [!INDICATION]
> Pour Rev sauvage, suivre l’ordre des traitements de a à d. Utiliser b pour isoler l’effet de la cycloheximide, puis comparer c à c′ pour analyser la mutation.

> [!INDICATION]
> Déterminer si de la Rev nouvelle peut être synthétisée pendant le traitement double. Vérifier ensuite quelles drogues sont retirées avant l’image d.

#### Solution

Sans traitement (a et a′), Rev sauvage et Rev-M10 donnent des foyers nucléaires. La cycloheximide seule (b et b′) laisse persister ce type de marquage. Lorsque D est ajoutée (c), **Rev sauvage s’accumule dans le cytoplasme** et les foyers nucléaires s’estompent. La cycloheximide bloque la synthèse protéique avant cet ajout. Le signal cytoplasmique reflète donc la redistribution d’un stock de Rev déjà synthétisé.

Le résultat implique que Rev sauvage peut sortir du noyau. La drogue D modifie le bilan entre sortie, entrée et rétention nucléaire, ce qui peut s’expliquer, par exemple, par une diminution du retour vers le noyau.

Sous le même traitement (c′), Rev-M10 reste surtout nucléaire. **Le mutant M10 présente un défaut de redistribution vers le cytoplasme, compatible avec un défaut d’export.** Sa présence dans le noyau indique qu’il peut s’y accumuler.

Après élimination des drogues (d), le marquage redevient nucléaire et focal. La redistribution est donc réversible à l’échelle de la cellule. La reprise éventuelle de la synthèse après le lavage peut contribuer au signal, car la cycloheximide est également retirée.

### Q24

> [!INDICATION]
> Identifier les noyaux visibles en contraste de phase et identifier leur origine à l’aide du canal anti-hnRNPC. Reporter ensuite le signal anti-Rev sur le même champ.

> [!INDICATION]
> Tracer un trajet entre deux noyaux d’origines différentes. Situer le compartiment qu’ils partagent et comparer les trajets compatibles avec les signaux de Rev sauvage et de M10.

#### Solution

L’hétérocaryon contient plusieurs noyaux restés distincts au sein d’un cytoplasme commun. Le canal anti-hnRNPC (a ou d) repère les noyaux humains. Parmi les noyaux visibles en contraste de phase (c ou f), ceux sans marquage hnRNPC sont les noyaux murins.

```text
┌────────────────────── Membrane de l’hétérocaryon ──────────────────────┐
│                                                                        │
│   [Noyau humain]                 →                  [Noyau murin]      │
│     hnRNPC +          par le cytoplasme commun         hnRNPC −        │
│                                                                        │
└────────────────────────────────────────────────────────────────────────┘

Trajet proposé pour Rev sauvage après sa présence dans un noyau humain.
```

Rev sauvage est détectée dans les noyaux humains et dans des noyaux murins du même hétérocaryon (b). Rev-M10 est détectée dans les noyaux humains seulement (e). La distribution de Rev sauvage montre qu’elle peut gagner un autre noyau en passant par le cytoplasme, sans ajout de la drogue D. Le confinement de M10 concorde avec son défaut de redistribution dans la figure 17.

**Les deux expériences de localisation étayent une navette de Rev entre noyau et cytoplasme.** La figure 18 donne une localisation à un instant donné. La redistribution de protéines préexistantes sous cycloheximide dans la figure 17 appuie plus directement la sortie du noyau. En lien avec la figure 15, cette capacité de navette rend plausible une fonction de transporteur des ARN porteurs du RRE.

### Q25

> [!INDICATION]
> Partir des ARN disponibles dans le cytoplasme quand Rev est encore rare. Suivre ensuite le trajet de la protéine puis celui de ses ARN cibles. Associer un devenir à chaque grande classe d’ARN.

#### Solution

Les ARN multiépissés de 1,8 à 2 kb sont dépourvus de RRE. Ils peuvent gagner le cytoplasme par la voie cellulaire d’export des ARNm. Ils permettent l’expression précoce de régulateurs comme Tat et Rev, qui agissent ensuite dans le noyau.

Rev se concentre dans le noyau et reconnaît le RRE sur le transcrit non épissé de 9,2 kb et sur les ARN partiellement épissés de 4,3 kb. **Rev agit comme un adaptateur d’export** en reliant ces ARN à la machinerie cellulaire de transport vers le cytoplasme. Sa capacité de navette lui permet de retourner dans le noyau.

```text
Noyau                                       Cytoplasme

Petits ARN multiépissés ───── export ──────→ Traduction de Rev
Rev se lie au RRE       ←──── import ─────── Rev
ARN longs avec Rev      ───── export ──────→ ARN longs disponibles
```

Dans le cytoplasme, les ARN partiellement épissés permettent notamment la traduction d’Env. L’ARN non épissé sert d’ARNm pour Gag et Gag-Pol ou de génome pour les futures particules. **L’accumulation de Rev permet ainsi le passage de l’expression des régulateurs précoces à la production des protéines de structure et à l’encapsidation du génome.**

## Bilan

**Tat permet d’obtenir davantage de transcrits longs. Rev rend disponibles dans le cytoplasme ceux qui conservent le RRE.** Le premier mécanisme s’établit en reliant une cible d’ARN naissant, un facteur d’élongation et l’état de phosphorylation de la polymérase. Le second relie l’épissage, la distribution des ARN et le déplacement d’une protéine entre deux compartiments.

Sur un sujet de ce type, commencer chaque interprétation par le signal mesuré et le témoin pertinent. La taille d’un fragment protégé renseigne sur la région hybridée. Le Northern renseigne sur la taille et l’abondance des ARN reconnus. L’immunofluorescence donne la répartition de la protéine au moment de l’observation. Les expériences successives permettent de passer de ces mesures à un mécanisme.
