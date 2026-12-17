# ENS de Lyon Second concours — Biologie-biochimie 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

L'épreuve dure trois heures et se compose de deux parties indépendantes dans leur résolution. La première est une question de cours sur le neurone et les modalités de communication. La seconde suit la construction d'un modèle de régulation de la prise alimentaire, du sang aux circuits hypothalamiques, puis du tube digestif à ces mêmes circuits. La plupart des questions de la partie II peuvent se traiter en quelques phrases, en s'appuyant sur une comparaison explicite.

- **Partie I, Q1.** Consacrer les 30 minutes proposées à un exposé structuré, une figure fonctionnelle et un tableau final. Le tout doit tenir en trois pages au maximum.
- **Partie II A, Q2 à Q9.** La parabiose et l'apport de leptine distinguent la production d'un signal de la réponse à ce signal. Les blots renseignent ensuite sur la nature du facteur et sur sa source.
- **Partie II B, Q10 à Q21.** Les courbes dose-réponse, l'expression des gènes et les interventions sur des neurones permettent de relier la voie des mélanocortines à la consommation.
- **Partie II C, Q22 à Q26.** Les variations de ghréline et les injections centrales conduisent au schéma d'intégration final.

Pour les 2 h 30 de la partie II, une répartition possible est de passer environ 45 minutes sur A, 75 sur B et 30 sur C, en réservant quelques minutes à chacun des modèles demandés. Les questions de lecture directe comme Q6, Q12 et Q22 permettent d'avancer rapidement. Pour les expériences comportant plusieurs traitements, repérer le témoin et les unités avant de lire les courbes.

## Partie I — Message nerveux, message hormonal

Un exposé de physiologie s'organise autour d'un trajet. Suivre le signal depuis les zones réceptrices du neurone jusqu'à la cellule cible permet d'introduire les compartiments au moment où ils interviennent. Le tableau final reprend ensuite des critères communs aux deux modes de communication.

### Q1

> [!INDICATION]
> Tracer la silhouette d'un neurone polarisé. Placer sur ce dessin l'entrée du signal, le lieu où se décide sa propagation et le lieu où la cellule communique avec la suivante.

> [!INDICATION]
> Pour le tableau final, choisir des critères qui s'appliquent aux deux messages, depuis leur production jusqu'à la réponse de la cellule cible.

#### Solution

Le neurone est une cellule polarisée au sein d'un réseau. Sa membrane transforme une stimulation en variations électriques. Ses terminaisons transmettent l'information à d'autres cellules.

**Excitabilité et propagation.** Le potentiel de repos résulte de gradients ioniques entretenus par la pompe Na⁺/K⁺ et de la perméabilité de la membrane, qui laisse principalement passer le K⁺ au repos. Sur les dendrites et le soma, les réponses à une stimulation sont graduées. Les variations de potentiel s'additionnent dans l'espace lorsqu'elles proviennent d'entrées distinctes et dans le temps lorsqu'elles se succèdent rapidement.

Si le potentiel atteint le seuil au segment initial, les canaux Na⁺ voltage-dépendants s'ouvrent et l'entrée de Na⁺ dépolarise rapidement la membrane. L'inactivation de ces canaux et l'ouverture de canaux K⁺ voltage-dépendants permettent la repolarisation. Le potentiel d'action obéit à la loi du tout ou rien et se régénère de proche en proche, de nœud en nœud dans un axone myélinisé. La fréquence du train de potentiels d'action peut varier avec l'intensité de la stimulation.

**Sécrétion et réponse de la cible.** La dépolarisation de la terminaison présynaptique ouvre des canaux Ca²⁺ voltage-dépendants. L'entrée de Ca²⁺ déclenche l'exocytose des vésicules de neurotransmetteur. Le médiateur diffuse dans la fente et se lie aux récepteurs postsynaptiques. Il peut rendre le déclenchement d'un potentiel d'action plus ou moins probable ou activer un effecteur, selon les récepteurs et la cellule cible. Sa recapture, sa dégradation ou sa diffusion hors de la fente limitent le signal.

```text
Dendrites et soma        Segment initial         Axone
Signaux gradués ───────► Sommation et seuil ────► Train de PA
                                                      │
                                                      ▼
                 Fente synaptique             Terminaison
Cellule cible ◄── Neurotransmetteur ◄───────── Exocytose
                                              après entrée de Ca²⁺
```

**Coordination de l'organisme.** Dans le réflexe myotatique, le neurone sensitif transmet l'information d'étirement à la moelle épinière. Le motoneurone la relaie vers le muscle, dont il déclenche la contraction grâce à l'acétylcholine libérée à la jonction neuromusculaire. Le neurone peut aussi agir par voie endocrine. Des neurones de l'hypothalamus synthétisent la vasopressine et la libèrent dans le sang depuis la neurohypophyse. La circulation achemine l'hormone jusqu'à ses cibles, dont le rein.

| Critère | Message nerveux | Message hormonal |
|---|---|---|
| Support et codage | Potentiels d'action le long de l'axone, codage notamment par leur fréquence. Relais local par un neurotransmetteur à la synapse chimique. | Molécule sécrétée dans le sang, signal porté par sa concentration et sa variation dans le temps. |
| Portée et cible | Un axone peut parcourir une grande distance. Les connexions et les récepteurs postsynaptiques déterminent les cibles. | La circulation expose de nombreux tissus. La réponse dépend des récepteurs des cellules cibles. |
| Délai et durée usuels | Relais souvent rapide, de l'ordre de la milliseconde, et effet souvent bref. | Délai généralement plus long, effet souvent prolongé et modulé par la durée de présence du signal. |

> [!METHODE]
> Garder une légende orientée sur les transformations du signal. Pour tenir la limite de trois pages, on peut réserver un premier ensemble à l'excitabilité, un second à la synapse et à l'exemple, puis terminer avec le tableau. Les détails ioniques gagnent à rester associés à la phase électrique qu'ils expliquent.

## Partie II — Quelques aspects du contrôle de la prise alimentaire chez les Mammifères

Les figures associent des expériences d'observation et d'intervention. Une réponse courte peut préciser le changement mesuré, nommer le témoin auquel il est comparé, puis formuler la conclusion permise par cette comparaison. Les barres d'écart-type décrivent la dispersion des mesures. Lire les signes de significativité à partir de la légende et des accolades.

## A. Contrôle périphérique

**Rappels de cours.** En communication endocrine, un tissu émetteur libère une molécule qui circule jusqu'à une cible dotée d'un récepteur. Un défaut peut toucher l'abondance du ligand, sa disponibilité, sa fixation ou la réponse de la cellule. Un Western blot renseigne sur une protéine immunodétectable et sa masse apparente. Un Northern blot détecte un ARN par complémentarité de séquence.

### Q2

> [!INDICATION]
> Séparer l'origine de l'hyperphagie, la cause du gain de réserves et l'origine du diabète. Les trois manifestations peuvent-elles se suivre dans le temps ?

> [!INDICATION]
> Décomposer une voie de régulation en étapes. Chercher deux défauts distincts qui auraient le même effet sur la prise alimentaire.

#### Solution

Les deux lignées sont homozygotes pour des mutations de gènes différents. Un premier modèle est que la prise alimentaire devient excessive par défaut d'un signal de satiété. Le gène muté pourrait intervenir dans la production du signal chez une lignée et dans sa réception ou sa transmission chez l'autre. Une activité excessive d'une voie de la faim reste possible avant les expériences.

L'augmentation des réserves peut s'écrire, sur une période donnée, comme la différence entre l'énergie assimilée et l'énergie dépensée.

$$\Delta E_{\text{réserves}} = E_{\text{assimilée}} - E_{\text{dépensée}}$$

Une hyperphagie peut augmenter l'énergie assimilée et conduire à l'obésité. Un défaut primaire des dépenses ou de la régulation métabolique, avec une modification secondaire de la prise alimentaire, est aussi envisageable. Le diabète pourrait découler en partie de l'obésité, par exemple par insulinorésistance, ou être un effet associé du défaut génétique. **Plusieurs scénarios causaux restent compatibles avec la description initiale.**

### Q3

> [!INDICATION]
> Dans chaque paire, suivre le comportement de chaque partenaire et le comparer à celui attendu pour son génotype. Commencer par la paire témoin.

> [!INDICATION]
> Pour expliquer un changement de comportement, distinguer ce que fournit un animal par son sang de ce que son partenaire est capable de détecter.

#### Solution

La circulation est commune et l'accès à la nourriture est comparable entre partenaires. La paire sauvage–sauvage, sans effet particulier, sert de témoin pour l'intervention.

| Paire | Effet observé | Déduction |
|---|---|---|
| ob/ob et +/+ | ob/ob mange moins et maigrit. La souris +/+ reste inchangée. | La souris +/+ apporte un facteur circulant qui freine la consommation d'ob/ob. Le partenaire mutant conserve la capacité de répondre. |
| db/db et +/+ | La souris +/+ cesse de se nourrir et meurt de faim. db/db garde son comportement et continue de grossir. | Le sang de db/db exerce un effet anorexigène marqué sur une souris réceptive. db/db reste sans réponse à ce facteur. |
| ob/ob et db/db | La souris ob/ob cesse de manger, maigrit et meurt de faim. db/db continue de grossir. | ob/ob répond aussi au facteur apporté par db/db. L'effet dépasse la correction observée avec un partenaire sauvage. |
| +/+ et +/+ | Pas d'effet particulier. | L'intervention seule n'explique pas les changements observés dans les paires mixtes. |

**Le transfert de l'effet par la circulation indique une communication humorale, vraisemblablement endocrine.** Le modèle commun aux trois paires mixtes comprend un facteur anorexigène. Il manque ou reste inactif chez ob/ob, alors que db/db en produit en excès et présente un défaut de réponse. L'identité du facteur et la nature du défaut de réponse restent à déterminer.

> [!METHODE]
> Pour interpréter une parabiose, poser deux questions pour chaque partenaire. Peut-il apporter un signal à l'autre ? Réagit-il lorsqu'il reçoit le signal ? Une même expérience peut renseigner sur les deux fonctions.

### Q4

> [!INDICATION]
> Repérer les symboles des traitements dans la légende. Pour chaque génotype, comparer la courbe traitée aux deux témoins en vérifiant l'unité de l'axe vertical et la durée du suivi.

> [!INDICATION]
> Une variation de masse peut avoir lieu dans plusieurs groupes. Chercher la part de cette évolution qui accompagne spécifiquement la leptine.

#### Solution

Les carrés pleins désignent les injections de leptine, les triangles pleins l'eau salée et les cercles vides l'absence d'injection. Les témoins permettent de tenir compte d'un effet éventuel de la manipulation ou du suivi.

| Génotype | Prise alimentaire | Masse corporelle |
|---|---|---|
| ob/ob, A et B | Avec la leptine, elle chute et reste généralement vers 4 à 7 g par jour contre 12 à 15 g chez les témoins. | La masse traitée passe d'environ 64 à 38 g. Les témoins gagnent de la masse. |
| db/db, C et D | Les trois courbes restent dans une zone de consommation élevée. Il n'apparaît pas de chute comparable à celle de la lignée ob/ob. | Les courbes de masse restent voisines pour les trois groupes. |
| +/+, E et F | La prise diminue d'abord, puis l'écart se réduit. Les valeurs sous leptine restent globalement inférieures à celles des témoins. | La masse passe d'environ 20 à 17 g dans le groupe traité. Les témoins restent proches de 20 g. |

**La leptine réduit la prise alimentaire et la masse chez ob/ob et +/+, avec une réponse particulièrement nette chez ob/ob. Chez db/db, une telle réponse est absente dans les conditions étudiées.** La comparaison rejoint les résultats de parabiose. ob/ob retrouve la réponse quand l'hormone lui est fournie, alors que l'apport de leptine n'apporte pas la même correction chez db/db.

> [!PIEGE]
> Prise alimentaire et variation de masse sont deux variables distinctes. La figure renseigne sur l'ingestion et sur la variation nette de masse. La part des dépenses énergétiques dans cette variation demanderait une autre mesure.

### Q5

> [!INDICATION]
> Identifier le point commun entre les pistes et le produit que les levures peuvent fabriquer grâce au gène introduit. Comparer ensuite les hauteurs des bandes des échantillons positifs.

> [!INDICATION]
> Pour les plasmas mutants, relever séparément la position de la bande, son intensité et, le cas échéant, le seuil de détection de la méthode.

#### Solution

La piste de levures exprimant *OB* contient une protéine reconnue par l'anticorps anti-leptine. La bande est alignée avec celle du plasma sauvage, un peu sous le marqueur de 19,4 kDa. La masse apparente est de l'ordre de 16 kDa. La coïncidence de la reconnaissance immunologique et de la migration, à partir de l'expression du gène dans la levure, indique que **le produit de *OB* est la leptine**.

Le plasma ob/ob ne présente pas de bande détectable à cette hauteur. Cela peut traduire une absence de synthèse, une instabilité du produit ou une forme mutée que l'anticorps reconnaît mal. La réponse des souris ob/ob à la leptine injectée soutient le diagnostic fonctionnel d'un déficit de leptine active. Dans le plasma db/db, la bande est bien visible et plus intense que chez +/+. Cette observation est compatible avec un excès de leptine circulante. Un dosage étalonné serait nécessaire pour donner une concentration.

> [!METHODE]
> La hauteur de migration et l'intensité répondent à deux questions différentes. La première renseigne sur la masse apparente. La seconde informe sur la quantité détectée, dans les limites du chargement et de la réponse de l'anticorps.

### Q6

> [!INDICATION]
> Nommer la molécule recherchée par la sonde, puis lire les pistes positives et les pistes sans bande nette. Quelle échelle de localisation fournit l'échantillonnage ?

#### Solution

La sonde complémentaire révèle l'ARNm de *OB*. Une bande intense apparaît dans le tissu adipeux. Le signal est indétectable dans les pistes du cerveau, de l'intestin grêle, de l'estomac, du pancréas, du poumon, du testicule, du cœur et du foie avec cette méthode.

**Le tissu adipeux est le principal tissu d'expression de *OB* parmi ceux testés.** Le résultat relie ce tissu à la leptine retrouvée dans le plasma. La provenance cellulaire précise et la quantité de protéine effectivement sécrétée demanderaient des données à l'échelle cellulaire et protéique.

### Q7

> [!INDICATION]
> Partir d'une protéine circulante. À quel endroit d'une cellule cible faut-il détecter son arrivée pour qu'elle puisse modifier l'activité de la cellule ?

> [!INDICATION]
> Croiser le Western blot avec la réponse à la leptine injectée. Quel maillon de la communication mérite d'être étudié chez db/db ?

#### Solution

Une hormone protéique circulante atteint l'extérieur de ses cellules cibles. Sa fixation à une protéine de surface peut être convertie en réponse intracellulaire. **Ob-R est donc un candidat attendu pour assurer la réception du signal leptinique.** L'identification d'une protéine qui lie la leptine fournit un moyen de rechercher quels tissus la reçoivent et comment ils y répondent.

Chez db/db, la leptine est immunodétectable et l'injection supplémentaire entraîne peu de réponse observable. *DB* pourrait coder Ob-R, avec une mutation affectant sa localisation, sa liaison à la leptine ou la transmission du signal. Un défaut d'un partenaire de la voie reste possible. La comparaison de la séquence du récepteur, de sa fixation du ligand et de la réponse cellulaire permettrait en principe de distinguer ces possibilités.

### Q8

> [!INDICATION]
> Lire d'abord l'effet de la durée de jeûne au sein de chaque groupe. À quelles comparaisons s'appliquent l'astérisque et le signe « + » ?

> [!INDICATION]
> Comparer ensuite le niveau de production chez les femmes obèses à ce que l'on sait de la leptine dans les deux modèles mutants.

#### Solution

La figure 5 rapporte une **production**, normalisée à 100 g de masse corporelle et exprimée par minute. Chez les femmes minces, la moyenne passe d'environ 7,5 à 3 ng pour 100 g et par minute quand le jeûne est prolongé de 14 à 22 h. L'astérisque indique une diminution significative. Chez les femmes obèses, les moyennes sont proches de 11 ng pour 100 g et par minute aux deux durées. Le signe « + » indique une différence non significative entre ces deux moyennes. Les moyennes représentées sont plus élevées chez les femmes obèses aux deux durées, sans test intergroupe indiqué.

Le modèle **db/db** correspond mieux à la coexistence d'une obésité et d'une leptine produite en quantité importante. Chez ob/ob, la leptine plasmatique est indétectable. Une réponse réduite à la leptine chez les femmes obèses est compatible avec les résultats. L'efficacité de cette réponse et la nature d'un éventuel défaut ne sont pas mesurées ici.

> [!PIEGE]
> Une forte production de leptine et une forte action anorexigène sont deux observations différentes. Le rapprochement avec une lignée de souris porte ici sur un profil physiologique.

### Q9

> [!INDICATION]
> Sur un schéma, placer le tissu qui envoie le signal, son transport et le tissu qui le reçoit. Suivre le signe de l'effet jusqu'à la prise alimentaire.

> [!INDICATION]
> Fermer ensuite la boucle en reliant la consommation aux réserves. Marquer sur le trajet où l'effet des mutations diffère.

#### Solution

Le tissu adipeux, source de leptine, émet un signal circulant dont la production renseigne sur l'état des réserves. Une augmentation des réserves s'accompagne d'un signal plus important. Les cellules qui y répondent freinent la prise alimentaire, ce qui limite le gain initial. Si les réserves diminuent, la réduction du signal relâche ce frein.

```text
Réserves adipeuses en hausse
         │
         ▼
Production de leptine en hausse
         │ transport sanguin
         ▼
Cellules cibles sensibles via Ob-R
         │
         ▼
Prise alimentaire en baisse
         │
         ▼
Limitation du gain initial de réserves
```

**La boucle est un rétrocontrôle négatif.** Chez ob/ob, la rupture est du côté du ligand. L'ajout de leptine restaure le signal et son effet sur la consommation. Chez db/db, elle est du côté de la réponse. Une augmentation du ligand reste sans effet notable, même si le plasma contient déjà un signal abondant.

> [!METHODE]
> Pour vérifier le signe d'un rétrocontrôle, partir d'une petite hausse de la variable régulée et suivre les conséquences jusqu'au retour sur cette même variable. Une action qui limite la hausse indique un rétrocontrôle négatif.

## B. Contrôle central

**Rappels de cours.** Un agoniste active une voie réceptrice. Un antagoniste diminue la réponse à l'agoniste. Une courbe dose-réponse permet de distinguer un déplacement horizontal, qui change la concentration requise pour une réponse donnée, d'une modification du plateau. En physiologie, une perte ciblée de fonction teste la nécessité d'un élément pour la réponse étudiée. Son activation ciblée teste la capacité de cet élément à provoquer une réponse.

### Q10

> [!INDICATION]
> Pour chaque panneau, identifier ce qui est maintenu constant et ce qui varie. Commencer par les cellules non transfectées.

> [!INDICATION]
> Dans le panneau B, comparer la concentration requise pour une même activité, puis l'activité obtenue quand l'α-MSH est abondante.

#### Solution

En A, sans Mc1R, l'augmentation de la concentration d'α-MSH ne modifie guère l'activité adénylate cyclase de base. La présence d'Agouti ne rend pas les cellules sensibles à l'α-MSH.

En B, avec Mc1R, l'α-MSH provoque une montée de l'activité suivie d'un plateau. L'axe des concentrations est logarithmique, ce qui donne à la réponse saturable une allure sigmoïde classique. À dose fixe d'Agouti, il faut une concentration plus forte d'α-MSH pour atteindre une activité donnée. Aux fortes concentrations d'α-MSH testées, les deux réponses redeviennent voisines.

En C, une concentration fixe d'α-MSH stimule la voie et des concentrations croissantes d'Agouti abaissent l'activité. **Agouti antagonise l'action de l'α-MSH sur la voie Mc1R.** Le décalage vers les fortes concentrations et le rétablissement apparent de la réponse avec beaucoup d'α-MSH sont compatibles avec une compétition. La figure mesure une réponse cellulaire. L'établissement d'un site de liaison commun demanderait des mesures de fixation.

> [!PIEGE]
> L'activité mesurée est celle de l'adénylate cyclase de la cellule. Mc1R est un récepteur qui commande cette enzyme par une voie de signalisation. L'AMPc est le second messager produit par l'enzyme.

### Q11

> [!INDICATION]
> Dans chacun des deux groupes de pistes, relever les tissus qui présentent une bande. Comparer ensuite la hauteur des bandes détectables à l'aide des repères.

> [!INDICATION]
> Distinguer une modification du lieu d'expression du gène et une modification de l'activité de la protéine qu'il code.

#### Solution

Chez a/a, seule la piste de la peau présente un faible signal identifiable. Chez $A^y/a$, le signal cutané est plus marqué et des bandes sont visibles également dans le cerveau, le foie, le poumon, la rate et le rein. Les bandes sont proches du repère de 1,35 kb.

**Le génotype $A^y/a$ s'accompagne d'une expression ectopique du gène *Agouti*, y compris dans le cerveau.** Un dérèglement de la transcription pourrait rendre compte de cette distribution. Le caractère dominant est compatible avec une production de la protéine dans les nouveaux tissus par une seule copie de l'allèle. La protéine pourrait conserver l'activité antagoniste décrite en Q10. Une taille apparente d'ARNm voisine renseigne peu sur la séquence codante. Il faudrait caractériser le produit pour vérifier son activité.

### Q12

> [!INDICATION]
> Repérer les paires associées par une accolade. Comparer chaque groupe mutant à son témoin de même lignée et lire l'unité de consommation.

#### Solution

Chez les souris Agouti, on passe d'environ 3,7 g par souris et par jour pour a/a à 5,0 g pour $A^y/a$. Chez les souris de l'autre lignée, la consommation passe d'environ 3,5 g pour Mc4R⁺/⁺ à 5,1 g pour Mc4R⁻/⁻. Dans les deux cas, l'astérisque indique que l'augmentation est significative pour la paire tracée.

**Les deux modifications génétiques s'accompagnent d'une hyperphagie.** Dans la comparaison Mc4R⁺/⁺–Mc4R⁻/⁻, c'est la perte du récepteur qui augmente la consommation. Son activité contribue donc, en situation normale, à limiter la prise alimentaire.

### Q13

> [!INDICATION]
> Relier une particularité tissulaire de $A^y/a$ à la localisation de Mc4R. Tenir compte de la concentration nécessaire pour que la protéine Agouti agisse sur ce récepteur.

> [!INDICATION]
> Suivre l'effet d'un affaiblissement de la voie Mc4R sur la consommation, puis celui d'une consommation élevée sur les réserves.

#### Solution

Le Northern blot montre un signal d'*Agouti* dans le cerveau des souris $A^y/a$. Mc4R est exprimé dans l'hypothalamus, notamment au niveau du noyau paraventriculaire. Les essais in vitro montrent qu'une concentration plus élevée d'Agouti est nécessaire pour agir sur Mc4R que sur Mc1R. Si l'expression ectopique amène localement assez de protéine, Agouti peut contrarier la stimulation de Mc4R par l'α-MSH.

**L'affaiblissement du frein Mc4R expliquerait l'hyperphagie des souris $A^y/a$**, cohérente avec le phénotype des souris privées de Mc4R. L'excédent énergétique contribue ensuite à l'obésité. La concentration d'Agouti dans les zones où Mc4R fonctionne reste un élément à établir pour ce modèle.

Dans la peau, Mc1R est la cible pertinente. La diminution de la signalisation α-MSH–Mc1R réduit la stimulation de la synthèse d'eumélanine et favorise le pigment jaune. La différence de récepteur et de tissu permet de relier le pelage et l'hyperphagie à une même anomalie d'expression.

### Q14

> [!INDICATION]
> Utiliser la coupe C pour situer le territoire marqué sur A. Identifier ce que la sonde révèle dans les cellules de ce territoire.

> [!INDICATION]
> Rechercher un mode de communication compatible avec un peptide libéré par un neurone et dont l'effet est local. Quel récepteur mérite d'être envisagé après Q10 à Q13 ?

#### Solution

L'image A correspond à la souris nourrie. Le signal rouge est visible en deux zones latérales proches de la base du troisième ventricule et de l'éminence médiane. La coupe C les situe dans le noyau arqué. Les cellules marquées sont des neurones selon l'observation à plus fort grossissement. Le rouge révèle les ARNm d'*AgRP*.

**AgRP est un candidat neuropeptide à action locale.** Il pourrait être transporté vers les terminaisons, puis libéré au voisinage des neurones cibles. La parenté avec Agouti conduit à proposer un antagonisme de la voie α-MSH–Mc4R. Le site de libération du peptide et les cellules qui y répondent restent à identifier à partir d'autres données.

### Q15

> [!INDICATION]
> Comparer les deux images dans la même région anatomique. Distinguer la localisation du signal et son importance relative.

> [!INDICATION]
> Mettre en relation la situation de jeûne, la fonction supposée d'AgRP et le signe de l'effet d'une activation de Mc4R sur la prise alimentaire.

#### Solution

Dans les deux coupes, le signal se situe de part et d'autre du troisième ventricule, dans le noyau arqué. Chez la souris à jeun depuis 48 h, il est plus intense et occupe une surface plus large. Cette comparaison est compatible avec une augmentation de l'abondance des ARNm d'*AgRP* dans la population marquée.

L'action proposée d'AgRP sur Mc4R permet d'interpréter le résultat. Si davantage de peptide est produit et libéré lors du jeûne, il atténue le signal qui freine l'alimentation. La levée de ce frein facilite la reprise de nourriture. **Le modèle attribue donc une action orexigène aux neurones à AgRP.**

> [!PIEGE]
> Une hybridation in situ met ici en évidence un ARN. Une zone plus fluorescente peut refléter davantage d'ARN détectable dans des neurones déjà présents. Le dénombrement des neurones, la libération du peptide et la fréquence des potentiels d'action relèvent de mesures distinctes.

### Q16

> [!INDICATION]
> Comparer les trajectoires des deux groupes après la perturbation. Distinguer la mesure alimentaire, normalisée au début du suivi, de la masse mesurée en grammes.

> [!INDICATION]
> Formuler la conclusion en termes de fonction de la population éliminée dans les conditions de l'expérience.

#### Solution

Les rats sauvages soumis à la même intervention gardent une consommation voisine de celle de départ et leur masse augmente légèrement. Dans le groupe transgénique, la population à AgRP est éliminée selon l'hypothèse de l'énoncé. La prise alimentaire baisse fortement au cours de la semaine, jusqu'à moins de 20 % de la valeur initiale vers le septième jour. En parallèle, la masse moyenne passe d'environ 99 à 79 g.

**Ces neurones sont nécessaires au maintien d'une alimentation normale chez ces rats.** La baisse pondérale est cohérente avec la réduction des apports. La suppression ciblée porte sur toutes les fonctions des neurones à AgRP. L'expérience établit la nécessité de la population et laisse à déterminer la contribution du seul peptide.

### Q17

> [!INDICATION]
> Suivre l'effet de l'ouverture d'un canal perméable aux cations sur le potentiel de membrane. Regarder ensuite ce qui change entre t1, t2 et t3.

> [!INDICATION]
> Mettre en regard les deux interventions des Q16 et Q17. Que permet d'établir l'une lorsque l'autre porte sur la propriété complémentaire ?

#### Solution

L'ouverture de la channelrhodopsine sous lumière bleue provoque une entrée nette de cations, notamment de Na⁺. La dépolarisation peut atteindre le seuil de déclenchement des potentiels d'action dans les neurones à AgRP.

Sur le panneau b, lorsque la lumière est appliquée à t2, la prise de nourriture atteint en moyenne environ 0,8 g. Elle est significativement plus élevée qu'avant et qu'après l'éclairement. Les valeurs de t1 et t3 sont faibles et leur différence est indiquée comme non significative. Le groupe en lumière nulle présente des prises faibles aux trois périodes. Sur le panneau c, la prise augmente par paliers avec le nombre de neurones éclairés, de l'ordre de 0,1 g pour le groupe le moins recruté à environ 0,8 g pour le plus recruté.

**Activer les neurones à AgRP suffit à déclencher une prise de nourriture dans ces conditions.** Le début rapide et la réversibilité de la réponse concordent avec un effet de l'activité neuronale. Leur élimination réduisait la consommation en Q16. L'activation et la perte de fonction donnent ainsi deux arguments causaux pour leur rôle orexigène.

> [!METHODE]
> Une perte de fonction teste la nécessité pour maintenir un comportement. Une activation teste la suffisance pour le déclencher dans un contexte donné. Dans les deux cas, préciser si l'expérience porte sur un type de neurones, un ligand ou un récepteur.

### Q18

> [!INDICATION]
> Partir du produit dérivé de POMC mentionné dans l'énoncé. Chercher parmi les expériences précédentes quel récepteur central il pourrait activer et quel comportement fait suite à la perte de ce récepteur.

#### Solution

La POMC est une proprotéine. Son clivage produit notamment l'α-MSH. Les neurones à POMC du noyau arqué pourraient donc libérer de l'α-MSH au voisinage de cibles exprimant Mc4R, notamment dans le noyau paraventriculaire. L'α-MSH active la voie des récepteurs mélanocortinergiques, et l'invalidation de Mc4R rend les souris hyperphagiques.

**Les neurones à POMC sont des candidats à une action anorexigène via l'α-MSH.** Leur effet proposé converge avec celui des neurones à AgRP sur Mc4R, avec des signes opposés. La présence d'ARNm de *POMC* constitue un premier indice de cette fonction.

### Q19

> [!INDICATION]
> Lire les deux panneaux indépendamment. En A, quelle est la référence de la normalisation ? En B, comparer d'abord chaque mutant à la référence sauvage, puis les deux conditions au sein du même génotype.

> [!INDICATION]
> Rapprocher la restauration éventuelle de l'ARNm du défaut de signal établi en Q4 et Q5.

#### Solution

En A, le témoin nourri vaut 100 %. Après 48 h de jeûne, la quantité d'ARNm de *POMC* dans le noyau arqué vaut environ 50 % du témoin. La voie POMC présente donc une baisse du signal d'expression au cours du jeûne.

Dans le panneau B, les souris sauvages constituent la référence à 100 %. Sous solution saline, les valeurs sont d'environ 55 à 60 % pour ob/ob et 30 à 35 % pour db/db. Avec la leptine, l'abondance de l'ARNm remonte près de la référence chez ob/ob, alors qu'elle reste près de 30 % chez db/db. C'est la comparaison saline–leptine à l'intérieur de chaque lignée qui permet d'identifier la réponse à l'hormone.

**La leptine augmente le signal d'ARNm de *POMC* dans la lignée déficitaire ob/ob, tandis que la réponse est absente chez db/db.** Ce lien est cohérent avec un contrôle de la voie anorexigène par l'état des réserves et de la nutrition. La figure mesure l'ARNm dans le noyau arqué. Elle laisse ouverte la part de la transcription et de la stabilité de l'ARN dans la variation observée.

### Q20

> [!INDICATION]
> Faire correspondre corps cellulaire et prolongements entre les deux images. Associer chaque couleur à la protéine que le marquage détecte.

#### Solution

Sur une même coupe du noyau arqué, le corps cellulaire et les prolongements du même neurone se retrouvent dans les deux canaux. En rouge, la fluorescence repère la POMC. En vert, elle repère le récepteur de la leptine. La forme générale de la cellule concorde, même si les signaux des protéines ont des répartitions différentes à l'intérieur de cette cellule.

**Un neurone à POMC peut donc exprimer Ob-R.** Cette coexpression fournit un support à l'hypothèse d'une action directe de la leptine sur une partie de ces neurones, compatible avec l'augmentation des ARNm observée en Q19. La fréquence de cette coexpression parmi les neurones de la région et la réponse fonctionnelle du neurone illustré restent à mesurer.

### Q21

> [!INDICATION]
> Dessiner les positions relatives du noyau arqué, du troisième ventricule, de l'éminence médiane et du noyau paraventriculaire. Repérer le voisinage où un signal périphérique pourrait être perçu puis le relais neuronal.

> [!INDICATION]
> Placer les neurones étudiés et leurs médiateurs sur le trajet. Déterminer, pour chacun, le signe de l'effet prévu sur Mc4R et sur la consommation.

#### Solution

La coupe transversale situe le noyau arqué (ARC) en bordure de la base du troisième ventricule, près de l'éminence médiane. La leptine apportée par le sang peut atteindre ce territoire par des interfaces entre le sang et le cerveau. Le liquide céphalorachidien étant élaboré à partir du plasma, sa proximité rend plausible un accès par le voisinage ventriculaire. Le trajet exact d'une molécule de leptine jusqu'à une cellule de l'ARC reste à établir.

La coupe longitudinale relie le noyau arqué à plusieurs structures hypothalamiques, dont le noyau paraventriculaire (PVN). Un circuit plausible est le suivant.

```text
Tissu adipeux → leptine circulante → Ob-R dans le noyau arqué
                                      ↓
Neurones POMC (ARC) → α-MSH → stimulation de Mc4R (PVN)
Neurones AgRP (ARC) → AgRP  → inhibition de cette stimulation
                                      ↓
                        Réglage du frein alimentaire
```

- **Quand le signal des réserves est élevé**, la leptine soutient la voie POMC par l'intermédiaire d'Ob-R. L'α-MSH issue de POMC augmente l'activité de Mc4R, ce qui réduit la consommation.
- **En période de jeûne**, le signal POMC s'affaiblit, ce qui est compatible avec une moindre stimulation par la leptine. Le signal d'ARNm d'*AgRP* augmente. L'AgRP libéré par les neurones correspondants pourrait limiter la réponse de Mc4R à l'α-MSH. Le frein sur la prise alimentaire est alors réduit.

Les deux voies centrales contribuent donc à adapter les apports à l'état énergétique. La figure 16 donne un cadre anatomique aux connexions proposées. La présence d'Ob-R dans un neurone POMC soutient la première voie. Les résultats de jeûne à eux seuls laissent ouvert le signal précis responsable de l'augmentation d'AgRP.

## C. Contrôle par le tube digestif

Les mesures au cours d'une journée suggèrent une fonction de la ghréline, puis les interventions centrales mettent cette fonction à l'épreuve. Pour lire les associations de traitements, partir de la condition déjà connue et repérer ce que change l'ajout d'une molécule.

### Q22

> [!INDICATION]
> Utiliser les repères des repas sur l'axe du temps. Pour chacun, comparer le sens de la variation avant et après la prise de nourriture.

#### Solution

Aux abords du petit déjeuner, du déjeuner et du dîner, la concentration de ghréline s'élève vers des maxima voisins de 700 pg/mL. Elle baisse ensuite, avec une chute particulièrement nette après le petit déjeuner. La hausse précède ou accompagne le début des repas.

**La ghréline gastrique pourrait favoriser le déclenchement du repas**, en fournissant un signal orexigène quand l'estomac est vide ou quand le repas approche. Ce profil temporel est compatible avec un rôle dans le contrôle de la faim. Une injection et la mesure de l'effet sur le comportement permettent ensuite de tester la causalité.

### Q23

> [!INDICATION]
> Comparer en premier lieu les deux conditions sans ghréline. Dans les conditions restantes, repérer quelle variable change et laquelle est maintenue constante.

#### Solution

Sur quatre heures, les souris ayant reçu l'eau salée consomment environ 3 g. Sous leptine seule, l'ingestion vaut environ 1 g. La leptine a donc ici un effet anorexigène. Lorsque l'on ajoute des quantités croissantes de ghréline à une dose fixe de leptine, la consommation atteint environ 1,2, 2,2 puis 5 g. À la dose la plus élevée, elle dépasse la moyenne du témoin salin.

**L'effet de la ghréline est orexigène et s'oppose à l'effet anorexigène de la leptine.** Le profil est compatible avec un effet croissant de la ghréline dans les conditions testées. L'expérience compare les doses de ghréline en présence de leptine. Elle permet de conclure à une opposition fonctionnelle des deux signaux, avec un mécanisme à préciser.

### Q24

> [!INDICATION]
> Prendre comme point de départ la consommation sans traitement donnée dans la question. Comparer chaque traitement seul au niveau de base, puis lire les comparaisons indiquées par les accolades.

> [!INDICATION]
> Relier l'expérience de neutralisation à l'image du noyau arqué. L'une teste la contribution d'un peptide au comportement et l'autre repère le signal d'expression de son gène.

#### Solution

Sur le panneau a, la ghréline seule donne environ 3,2 g en 2 h et AgRP seul environ 2,9 g, par rapport à 0,25 à 0,5 g sans traitement. Ce sont donc deux traitements orexigènes dans ce dispositif.

| Ajout testé | Comparaison sur la prise de nourriture | Interprétation |
|---|---|---|
| Anticorps anti-AgRP avec la ghréline | Environ 1 g en 2 h, contre 3,2 g avec la ghréline seule. | La neutralisation d'AgRP réduit fortement la réponse à la ghréline. |
| α-MSH avec la ghréline | Environ 1,2 g, contre 3,2 g avec la ghréline seule. | La voie stimulée par l'α-MSH s'oppose à l'effet de la ghréline. |
| α-MSH avec AgRP | Environ 0,5 g, contre 2,9 g avec AgRP seul. | L'α-MSH s'oppose aussi à l'effet d'AgRP, et la moyenne revient près du niveau de base. |

Les accolades indiquent les comparaisons significatives effectuées dans la figure. Sur le panneau b, le signal d'hybridation pour les ARNm d'*AgRP* est plus étendu et plus intense chez les souris traitées par la ghréline que chez les témoins. Il reste centré sur le noyau arqué.

**Les deux panneaux soutiennent une médiation au moins partielle de l'effet de la ghréline par AgRP.** Le peptide est impliqué à la fois par la hausse du signal d'expression et par l'effet de sa neutralisation sur la consommation. La réponse résiduelle à la ghréline est compatible avec une neutralisation partielle ou avec un relais supplémentaire. L'opposition de l'α-MSH est cohérente avec le modèle mélanocortinergique proposé plus haut.

> [!METHODE]
> Un traitement qui neutralise un médiateur permet de tester sa contribution à l'effet d'un signal situé en amont. Associer cette intervention à une mesure d'expression aide à établir l'ordre probable des étapes.

### Q25

> [!INDICATION]
> Si la ghréline atteint directement ces neurones, quel élément leur permet de reconnaître une molécule présente dans le milieu extracellulaire ?

#### Solution

Les neurones à AgRP devraient porter **un récepteur membranaire de la ghréline, GHS-R**, si la ghréline agit directement sur eux. Sa fixation permettrait à la cellule de transduire le signal, avec une augmentation possible de son activité ou de l'abondance des ARNm d'*AgRP*.

Les résultats de Q24 placent la voie AgRP en aval de la ghréline. Une cellule intermédiaire reste possible. Pour distinguer ces modèles, on pourrait rechercher une coexpression du récepteur et d'un marqueur des neurones à AgRP, puis caractériser la réponse neuronale à la ghréline.

### Q26

> [!INDICATION]
> Reprendre le circuit de Q21 et ajouter le signal produit par l'estomac. Sur chaque flèche, préciser le signe de l'effet et distinguer les trajets sanguins des communications dans le cerveau.

> [!INDICATION]
> Tester le schéma sur un animal qui manque de leptine, un animal qui y répond mal et un animal privé de Mc4R. Vérifier aussi qu'il explique les associations de traitements de la figure 19.

#### Solution

La leptine est un signal issu du tissu adipeux, lié à l'état des réserves. La ghréline est un signal digestif, principalement gastrique, qui varie autour des repas. Les deux signaux circulants rejoignent des voies du noyau arqué dont les effets convergent vers le contrôle de Mc4R. Le signe « + » indique une stimulation, et le signe « − » une inhibition.

```text
Tissu adipeux                        Estomac (avant le repas)
      │                                        │
      ▼                                        ▼
Leptine dans le sang                  Ghréline dans le sang
      │ + via Ob-R                             │ +
      ▼                                        ▼
Neurones POMC (ARC)                    Neurones AgRP (ARC)
      │                                        │
      ▼                                        ▼
    α-MSH                                     AgRP
      │ +                                      │ −
      └────────────► Mc4R (PVN) ◄──────────────┘
                          │
                          ▼
               Frein sur la prise alimentaire
```

**La leptine soutient la branche anorexigène.** Elle augmente l'abondance des ARNm de *POMC* lorsque le signal faisait défaut et les neurones montrés en Q20 sont capables de porter Ob-R. L'α-MSH issue de POMC active la voie Mc4R, qui freine la consommation.

**La ghréline favorise la branche orexigène.** Son augmentation avant le repas est cohérente avec une mise en activité de la voie à AgRP. Le récepteur sur les neurones à AgRP est un mécanisme proposé pour cette action. AgRP atténue la stimulation de Mc4R et facilite l'alimentation. La réduction de l'effet lorsque l'on ajoute un anticorps anti-AgRP ou de l'α-MSH étaye cette articulation.

La consommation modifie en retour les signaux périphériques. Après le repas, la ghréline plasmatique baisse. À plus long terme, l'accumulation de réserves adipeuses soutient la production de leptine, ce qui contribue au frein sur les apports. Un défaut d'émission de leptine (ob/ob), une réponse insuffisante (db/db), une perte de Mc4R ou l'antagonisme proposé chez $A^y/a$ réduisent ce frein par des mécanismes différents.

## Bilan

- **Suivre une communication endocrine.** Les parabioses de Q3, le remplacement de la leptine de Q4 et les blots de Q5–Q6 distinguent le tissu émetteur, le ligand circulant et la cellule capable de répondre.
- **Tirer parti du témoin adapté.** En Q10, comparer les cellules avec et sans récepteur, puis examiner la hauteur du plateau et la concentration requise pour une même réponse. En Q12, utiliser le témoin de chaque lignée. En Q19, examiner l'effet du traitement à génotype fixé.
- **Relier expression et fonction.** Les ARNm, la coexpression de deux protéines et la réponse alimentaire correspondent à des niveaux d'observation différents. L'élimination et l'activation des neurones à AgRP, en Q16 et Q17, testent la nécessité et la suffisance.
- **Vérifier les signes d'un circuit.** En Q21 et Q26, suivre chaque médiateur jusqu'à Mc4R et jusqu'à la prise alimentaire. En Q24, la neutralisation d'AgRP permet de tester sa place entre la ghréline et le comportement.

Les prérequis à revoir sont les bases de l'excitabilité, de la transmission synaptique et endocrine, la lecture des blots et des courbes dose-réponse, et le raisonnement par rétrocontrôle négatif.
