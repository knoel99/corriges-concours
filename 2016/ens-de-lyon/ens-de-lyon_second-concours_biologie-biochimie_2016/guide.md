# ENS de Lyon Second concours — Biologie-biochimie 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

Cette composition de trois heures, sans document ni calculatrice, comprend 33 questions réparties en deux parties indépendantes. Elle s'appuie sur onze figures et deux annexes de cours, l'une sur le code génétique, l'autre sur la PCR. Les figures sont lues dans le PDF du sujet.

- **Partie I, deux heures, Q1 à Q25.** L'étude de C9ORF72 relie transmission familiale, taille des fragments d'ADN, expression d'un allèle expansé et phénotypes. Il faut maîtriser la lecture des blots, l'orientation des brins, la lecture du code génétique et la comparaison de modèles animaux.
- **Partie II, une heure, Q26 à Q33.** La charge des histones et leur association à l'ADN introduisent la ChIP autour du départ de la transcription. Une seconde expérience met à l'épreuve l'effet de H2A.Z sur la mémoire contextuelle.

Les questions de principe (Q3 à Q6, Q9–Q10 et Q26) se traitent brièvement. Réservez du temps aux schémas de Q11, Q25 et Q31 et à la lecture des quatre séries de mesures en Q27. Chaque réponse attend une justification. Pour travailler avec ce corrigé, essayez l'indication, revenez à l'énoncé, puis comparez votre raisonnement à la solution.

## Partie I — Mécanismes pathologiques liés aux mutations de C9ORF72

Cette partie part de la transmission d'un phénotype pour tester plusieurs effets possibles de l'allèle. **Rappel de cours.** Le Southern blot renseigne sur la taille de fragments d'ADN, la PCR sur l'amplification d'une région ciblée et le western blot sur une protéine. Pour attribuer une variation à la maladie, relevez dans chaque figure le matériau analysé et le témoin qui sert de référence.

### Q1

> [!INDICATION]
> Suivez les branches de l'arbre sur plusieurs générations et repérez dans quelles fratries coexistent des individus atteints et indemnes.

#### Solution

Dans l'arbre de gauche, des individus atteints ont des descendants atteints sur plusieurs générations, y compris lorsque le conjoint est sain. Dans les fratries concernées, des individus sains et atteints coexistent. Ce profil vertical **suggère une transmission autosomique dominante**. Les losanges masquent le sexe, ce qui laisse ouverte la question d'une éventuelle liaison à un chromosome sexuel sur ce seul arbre.

> [!METHODE]
> La dominance qualifie le phénotype associé à l'hétérozygotie. Dans le modèle autosomique dominant avec un parent hétérozygote et un parent dépourvu de l'allèle à risque, la probabilité de transmettre l'allèle est de 1 sur 2 par enfant. La fréquence de malades dans une petite fratrie peut s'écarter de cette valeur, notamment si la pénétrance est incomplète.

### Q2

> [!INDICATION]
> Comparez l'âge au diagnostic des enfants à l'âge des parents. L'âge des parents rend-il plausible un simple décalage dans le suivi ?

> [!INDICATION]
> Dans le modèle de la question précédente, demandez-vous si le fait de porter un allèle impose de présenter le phénotype.

#### Solution

Les deux parents sont indemnes à 90 et 89 ans, alors que deux de leurs enfants ont été diagnostiqués à 57 et 59 ans. Dans le modèle dominant de Q1, **un parent peut transmettre un allèle à risque sans exprimer la maladie**, par pénétrance incomplète. Une faible expansion parentale devenue plus grande à la transmission fournirait aussi une explication. Le pedigree seul est également compatible avec une transmission récessive dans cette famille.

La pénétrance est la proportion de porteurs qui expriment le phénotype, éventuellement à un âge donné. L'anticipation désigne un début plus précoce au fil des générations et peut être liée à un allongement de la répétition. Ici, l'âge du diagnostic est renseigné chez les deux membres atteints de la fratrie. Pour établir une anticipation, il faudrait une comparaison de l'âge de déclaration entre générations.

### Q3

> [!INDICATION]
> Représentez chaque tube par un vecteur radial de même norme. Cherchez quelles symétries annulent une somme de tels vecteurs.

> [!INDICATION]
> Regroupez les sept positions en sous-ensembles pouvant chacun être équilibrés.

#### Solution

Le rotor possède 24 logements régulièrement répartis. Placer **trois tubes aux positions 1, 9 et 17** et les quatre autres en **deux paires diamétrales, 2–14 et 3–15**. Les rayons du premier groupe sont espacés de 120° et leur somme vectorielle est nulle. Dans chaque paire, les contributions au déséquilibre s'annulent, puisque les tubes ont la même masse et sont au même rayon. Les vecteurs $\vec r_i$ joignent l'axe au centre de chaque tube dans le plan du rotor. Pour des tubes de masse $m$, le bilan s'écrit

$$\sum_i m\vec r_i=\vec 0$$

Le centre de masse des sept tubes se trouve ainsi sur l'axe.

Les logements sont séparés de 15°. Huit intervalles donnent un pas de 120° et douze intervalles un pas de 180°. Pour le groupe de trois, les extrémités des vecteurs de position forment un triangle équilatéral dont le centre coïncide avec l'axe du rotor.

### Q4

> [!INDICATION]
> Pensez à l'effet d'une coupure reproductible sur la taille de l'ADN à charger et à la mesure qui suit cette étape.

#### Solution

Les enzymes coupent l'ADN à des sites définis. Elles libèrent des **fragments de longueur mesurable** par électrophorèse, dont ceux qui portent la région reconnue par la sonde. À sites de coupure inchangés, la comparaison de ces fragments révèle une variation de longueur de la région entre les sites.

La digestion fixe les frontières des fragments. La sonde révèle ensuite, parmi tous ces fragments, ceux qui comprennent la séquence cible. L'interprétation dépend donc à la fois de la carte des sites de restriction et de la position de la séquence reconnue.

### Q5

> [!INDICATION]
> Identifiez le groupement qui porte la charge de l'ADN. Placez ensuite les électrodes pour que la migration se fasse depuis les puits vers l'intérieur du gel.

#### Solution

Placer la **cathode (−) du côté des puits** et l'**anode (+) à l'extrémité opposée**. Le squelette phosphaté de l'ADN est chargé négativement dans le tampon. Sous l'action du champ électrique, les fragments quittent les puits et traversent le gel vers l'anode.

```text
                Cuve avec tampon
  (−) cathode │ puits ├───── gel ────────┤ anode (+)
                       ADN → → → → → →
```

> [!METHODE]
> Dans un schéma d'électrophorèse horizontale, indiquez les puits, le gel, les deux pôles et le sens de déplacement de l'espèce étudiée. Dans le gel, les petits fragments d'ADN traversent plus facilement les mailles et migrent plus loin que les fragments longs.

### Q6

> [!INDICATION]
> Reliez la dénaturation de l'ADN à la propriété qui permet à deux brins de former un duplex.

#### Solution

La sonde hybridise un brin transféré sur la membrane par **appariement complémentaire et antiparallèle** des bases. La dénaturation rend la séquence cible accessible sous forme simple brin. Après lavage, le marqueur porté par la sonde révèle l'emplacement des fragments qui contiennent cette séquence.

Les appariements canoniques sont A avec T et G avec C pour deux brins d'ADN. Une sonde qui s'apparie à plusieurs fragments révèle chacun d'eux, ce qui fait de sa spécificité un paramètre essentiel du test.

### Q7

> [!INDICATION]
> Commencez par les marqueurs et les témoins. Estimez à quelle zone de tailles appartiennent les signaux des échantillons.

> [!INDICATION]
> Dans chaque panneau, distinguez la position d'une bande, sa largeur et les traînées éventuelles.

#### Solution

Sur le panneau A, une bande basse, un peu au-dessus du repère de 2,3 kpb, apparaît dans les pistes 3 à 10, y compris chez le témoin sain (10). Le sujet 9686 (piste 4) présente une seconde bande vers 2,7 kpb. Le malade 9548 (piste 5) présente en plus une large traînée vers les grandes tailles. Les pistes 6 et 7 montrent des signaux diffus plus faibles. Le patient non apparenté (piste 9) a un signal supplémentaire de grande taille, plus concentré.

Sur le panneau B, chacun des clones issus de malades (11 à 14) présente une bande basse et **une bande haute distincte, de taille variable d'un clone à l'autre**. Le clone issu du sujet sain (15) présente la seule bande basse. La bande haute des clones est plus nette que la traînée de la piste 5.

> [!METHODE]
> Pour chaque piste, relevez le nombre de signaux, leur position relative aux marqueurs et leur forme. Le pedigree sert ensuite à relier chaque profil à un individu.

### Q8

> [!INDICATION]
> Imaginez ce que représentent deux tailles de fragment chez un sujet diploïde. Une coupure déplacée et une variation de la région comprise entre les coupures auraient-elles le même effet sur la migration ?

> [!INDICATION]
> Comparez ce que mesure un prélèvement contenant de nombreuses cellules à ce que mesure une culture issue d'une cellule.

#### Solution

Le maintien du fragment court et l'apparition d'un fragment plus long sont compatibles avec une **hétérozygotie pour un allèle allongé**. Le Southern blot seul laisse aussi envisager une modification d'un site de restriction. La traînée d'un échantillon non clonal et les bandes nettes de tailles différentes dans les clones suggèrent un **mosaïcisme somatique de longueur**. Une répétition instable rend compte de cette variabilité.

Le profil légèrement allongé du parent sain 9686 et celui, beaucoup plus allongé, de l'enfant atteint 9548 sont compatibles avec une augmentation du nombre de répétitions à la transmission. Les signaux faibles de sujets indemnes invitent à distinguer présence de l'allèle et expression clinique.

Si un site de restriction disparaît, l'enzyme coupe au prochain site disponible, ce qui peut aussi donner une bande haute. Pour identifier une expansion, il faut donc un indice spécifique de la répétition étudiée. La RP-PCR fournit cet indice en Q13. Les clones illustrent la discrétisation des tailles après sélection de cellules individuelles. Le panneau B ne précise pas si plusieurs clones viennent d'un même patient, d'où l'intérêt de la traînée de l'échantillon non clonal pour l'hypothèse du mosaïcisme.

### Q9

> [!INDICATION]
> Écrivez la séquence complémentaire de l'amorce avant de la réorienter en 5′ vers 3′. Cherchez alors cette suite dans le brin fourni.

#### Solution

Le complément inverse de Reverse est **5′-GCTTTCGCCTCTAGCGACT-3′**. Ce segment correspond aux bases 300 à 318 du brin fourni, en comptant depuis son extrémité 5′. Reverse s'y fixe de façon antiparallèle, en aval de la région répétée GGGGCC dans l'orientation de ce brin. Son extrémité 3′ est dirigée vers les répétitions.

Vérification de l'appariement

```text
Brin fourni   5′-GCTTTCGCCTCTAGCGACT-3′
Reverse       3′-CGAAAGCGGAGATCGCTGA-5′
```

> [!METHODE]
> Pour rechercher la cible d'une amorce écrite en 5′ vers 3′ dans une séquence également écrite en 5′ vers 3′, calculez le complément inverse. L'alignement physique, lui, exige deux polarités opposées.

### Q10

> [!INDICATION]
> Alignez les deux séquences à partir du 5′. Examinez ensuite quelle extrémité d'une amorce doit s'apparier pour être allongée.

#### Solution

**Forward 2 correspond exactement aux 21 nucléotides de l'extrémité 5′ de Forward 1.** Forward 1 porte en plus, à son extrémité 3′, trois motifs GGGGCC suivis de quatre G. Cette partie s'apparie au brin complémentaire du brin donné dans la région répétée. La partie commune sert de queue 5′ et Forward 2 trouvera un site sur les produits de PCR qui auront copié cette queue.

Le segment ajouté à Forward 2 mesure 22 bases et apparaît à partir de la base 41 dans le brin fourni. Forward 1 porte donc à son 3′ la même séquence que cette portion du brin fourni et reconnaît le brin opposé. La queue à son 5′ sert à introduire un site de reconnaissance commun aux futurs produits.

### Q11

> [!INDICATION]
> Repérez les deux matrices et écrivez leurs polarités avant de placer les amorces.

> [!INDICATION]
> Sur chaque amorce appariée, repérez le 3′ libre. Suivez le devenir de la partie de l'amorce qui dépasse de la matrice.

#### Solution

Après dénaturation, Reverse s'apparie au brin fourni et est allongée vers la région répétée. Forward 1 s'apparie, par son extrémité 3′ répétée, au brin complémentaire et est allongée vers le site de Reverse. **Sa queue 5′ non appariée est incorporée au brin produit**, puisqu'elle fait partie de l'amorce. Forward 2 reste libre à ce premier cycle.

```text
Brin fourni           5′ ── [répétitions] ─── [cible R] ── 3′
Élongation de Reverse              ←───────── 3′─ R ─5′

Brin complémentaire   3′ ── [répétitions*] ── [cible R*] ─ 5′
Élongation de F1     5′─queue─[partie répétée]─3′ ────→
```

L'astérisque désigne la séquence complémentaire écrite ici de gauche à droite dans le sens 3′ vers 5′. Les flèches indiquent le sens de l'élongation depuis le 3′ des amorces.

L'annexe donne les trois étapes à nommer sur un schéma de PCR. La dénaturation sépare les matrices. Le refroidissement permet l'hybridation des amorces. La polymérase allonge ensuite seulement le 3′ d'une amorce appariée. La queue 5′ de Forward 1 est déjà présente au moment où la synthèse commence, ce qui explique sa présence dans le produit.

### Q12

> [!INDICATION]
> Cherchez sur lequel des deux brins néoformés au premier cycle se trouve la queue de Forward 1.

> [!INDICATION]
> Demandez-vous quel brin Forward 2 pourrait reconnaître et quelle extension peut le produire.

#### Solution

Au deuxième cycle, Reverse peut s'hybrider sur le produit issu de Forward 1 et copier sa queue. **À partir du troisième cycle, Forward 2 peut s'apparier au complément de la queue** ainsi créé et prendre le relais de Forward 1, qui s'épuise. Forward 2 et Reverse amplifient les fragments étiquetés. Les premières fixations de Forward 1 en différents registres dans la répétition ont engendré des produits dont les tailles diffèrent par multiples de six bases.

Au début du deuxième cycle, la queue et Forward 2 portent la même séquence orientée en 5′ vers 3′. C'est la copie de la queue par Reverse qui crée la séquence antiparallèle et complémentaire disponible au cycle suivant. Les produits obtenus avec Forward 2 possèdent à nouveau les sites nécessaires au jeu d'amorces des cycles ultérieurs, d'où leur amplification exponentielle.

### Q13

> [!INDICATION]
> Prenez deux positions d'amorçage voisines dans la région périodique et mesurez leur écart par rapport au site fixe de Reverse.

> [!INDICATION]
> Comparez jusqu'où se prolonge le profil de pics bleus du patient et du témoin.

#### Solution

Les pics bleus forment une échelle espacée de six paires de bases, le pas du motif GGGGCC. Un décalage d'un motif de l'amorçage de Forward 1 modifie de six bases la distance au site fixe de Reverse. Si $L_0$ est la longueur du plus court produit de la série et $n$ le nombre de pas à partir de ce produit, on écrit

$$L_n=L_0+n\,(6\,\mathrm{pb})$$

Le témoin présente une courte série de pics. **La série se prolonge vers les grands fragments chez le patient**, comme attendu pour une répétition expansée. La figure ne donne pas de longueur absolue des marqueurs permettant de compter précisément les répétitions.

> [!PIEGE]
> L'espacement renseigne sur la longueur de l'unité répétée. La longueur maximale visible dépend aussi de l'amorçage, de l'efficacité d'amplification et de la sensibilité de détection. Le nombre de pics discernables donne un profil de l'expansion, sans constituer un comptage exact des copies de la répétition.

### Q14

> [!INDICATION]
> Vérifiez l'effet de l'invalidation sur l'ARN et la protéine à l'aide de leurs références respectives.

> [!INDICATION]
> Traitez séparément les mesures d'expression et les deux mesures à l'échelle de l'animal.

#### Solution

L'ARNm de C9orf72 chez les hétérozygotes est ramené à environ la moitié du niveau sauvage. Le western blot montre une baisse de la protéine cérébrale C9ORF72 avec des bandes de GAPDH comparables. Les courbes de survie restent proches pendant le suivi et le poids ne diffère significativement à aucun des trois âges montrés. **L'invalidation d'un allèle réduit l'expression de C9orf72 sans effet manifeste sur ces deux paramètres dans les conditions de l'étude.**

Dans le panneau A, 100 % représente la référence sauvage et les deux astérisques signalent une différence significative. Dans le panneau B, la GAPDH renseigne sur la comparabilité des dépôts. Une baisse spécifique de la protéine étudiée se lit à contrôle de charge comparable.

### Q15

> [!INDICATION]
> Pour chaque génotype, suivez les erreurs au cours de l'entraînement. Puis comparez les deux génotypes dans chacun des blocs de trois jours.

#### Solution

Dans le labyrinthe de Barnes, le nombre d'erreurs diminue d'un bloc de trois jours au suivant chez les souris sauvages et hétérozygotes, ce qui traduit une amélioration de la performance avec l'entraînement. Les valeurs des deux groupes sont proches et aucune différence significative n'est indiquée. **La réduction de C9ORF72 ne fait pas apparaître de déficit de performance dans ce test.**

> [!PIEGE]
> Des barres d'erreur visibles ne suffisent pas à conclure à une différence significative ni à une équivalence. La formulation porte sur le déficit détectable dans ce test et aux âges étudiés. Le nombre d'erreurs peut aussi dépendre de la stratégie de recherche ou de la motricité.

### Q16

> [!INDICATION]
> Lisez un bloc de jours à la fois. Quels groupes sont reliés par les traits surmontés d'un astérisque ?

> [!INDICATION]
> Rapprochez ensuite la nature de cette modification génétique de celle étudiée dans le test précédent.

#### Solution

Le nombre d'erreurs diminue au cours des essais chez les témoins et dans les deux lignées transgéniques. Les souris de la lignée bleue commettent plus d'erreurs que les témoins aux trois périodes, avec des différences significatives. Pour la lignée rouge, l'écart au témoin est significatif aux jours 4–6 et 7–9. **Le port d'un allèle expansé s'accompagne d'une moins bonne performance spatiale**, malgré une amélioration au cours du temps. Ceci appuie l'hypothèse d'un effet propre à l'allèle mutant, vu l'absence de déficit manifeste chez les hétérozygotes invalidés dans la figure 6.

Les comparaisons étoilées relient chaque lignée au sauvage. Il faudrait une comparaison directe des deux lignées pour évaluer la significativité de leur écart.

### Q17

> [!INDICATION]
> Pensez à ce qui peut varier entre deux allèles expansés et aux facteurs qui changent la quantité de transcrit produite.

#### Solution

Les deux allèles humains peuvent différer par la **longueur de la répétition**, qui pourrait modifier la production ou l'accumulation d'ARN répétés et de produits dipeptidiques. Un autre facteur est le niveau d'expression du transgène, qui dépend notamment de son insertion. La mesure de la longueur et de l'expression de l'allèle dans chaque lignée permettrait de préciser l'hypothèse.

Si la toxicité dépend de la quantité totale d'ARN répété, une lignée peut être plus affectée parce que chaque ARN porte une expansion plus longue ou parce qu'elle produit davantage de transcrits. Mesurer, à côté de l'expression, l'abondance des foyers et des dipeptides permettrait de rapprocher la différence moléculaire de la différence de performance.

### Q18

> [!INDICATION]
> Utilisez le bleu pour repérer le contour du noyau. Où se trouve le brun dans chacune des deux images ?

#### Solution

Le signal brun est **cytoplasmique et accolé au noyau** dans le panneau supérieur et **intranucléaire** dans le panneau inférieur. Le noyau contient le génome et est le siège de la transcription et de la maturation des ARN. Le cytoplasme est notamment le siège de la traduction et de nombreuses voies métaboliques. Les taches brunes correspondent à des inclusions marquées pour poly(GA).

Le contraste brun–bleu permet une localisation à l'échelle des compartiments. La figure ne permet pas d'identifier une sous-structure nucléaire ou un organite particulier. Un dépôt intranucléaire peut correspondre à l'accumulation dans le noyau d'une protéine traduite dans le cytoplasme.

### Q19

> [!INDICATION]
> Écrivez deux motifs adjacents et délimitez des codons à partir d'un premier point de départ.

> [!INDICATION]
> Décalez successivement votre point de départ d'un nucléotide et utilisez le tableau de l'annexe.

#### Solution

L'ARN sens répété contient une alternance périodique de deux codons dans chacun des trois cadres. Avec le code génétique de l'annexe, on obtient les dipeptides suivants.

| Début de lecture dans le motif GGGGCC | Paire de codons répétée | Produit attendu |
| --- | --- | --- |
| Premier nucléotide | GGG GCC | Gly–Ala, poly(GA) |
| Deuxième nucléotide | GGG CCG | Gly–Pro, poly(GP) |
| Troisième nucléotide | GGC CGG | Gly–Arg, poly(GR) |

**Les trois anticorps ciblent les trois produits prédits par la traduction de la répétition dans le sens étudié.**

> [!METHODE]
> Dans une séquence périodique, prolongez le motif avant de découper les codons. Par exemple, le dernier G de CCG dans le deuxième cadre provient de la copie suivante du motif. Le caractère multiple de trois de la période fixe le même cadre d'un motif au suivant.

### Q20

> [!INDICATION]
> Quel intermédiaire peut relier les triplets de la répétition aux produits protéiques détectés ?

> [!INDICATION]
> Cherchez un triplet AUG dans le motif et demandez-vous quelles informations donnerait un anticorps sur l'initiation.

#### Solution

La présence de poly(GA) dans les inclusions, jointe à la détection de poly(GP) et poly(GR) chez les patients, suggère que **des ARN contenant l'expansion sont traduits dans plusieurs cadres**. Le motif ne contient aucun AUG. Le résultat est compatible avec une traduction non canonique associée aux répétitions, dite RAN. Les données présentées ne localisent pas le site d'initiation et ne démontrent pas que ces inclusions causent la mort neuronale.

Pour préciser l'initiation, il faudrait rechercher le début des produits protéiques et le relier aux séquences des transcrits qui les ont formés.

### Q21

> [!INDICATION]
> Écrivez le complément inverse du motif, en conservant la polarité 5′ vers 3′.

> [!INDICATION]
> Traduisez cette nouvelle répétition dans ses trois cadres et comparez au spectre des dipeptides du motif initial.

#### Solution

L'ARN issu de la **transcription antisens** contient le motif complémentaire inverse GGCCCC. Ses trois cadres donnent les paires GGC–CCC (Gly–Pro), GCC–CCG (Ala–Pro) et CCC–CGG (Pro–Arg). Poly(AP) et poly(PR), absents des trois cadres du motif sens, indiquent donc que l'expansion est transcrite dans les deux sens et que des transcrits antisens sont traduits. Poly(GP) peut avoir les deux origines.

Les dipeptides poly(AP) et poly(PR) sont les plus informatifs pour distinguer les deux orientations dans l'ensemble de produits étudiés. La présence moindre de ces deux espèces peut refléter l'abondance, l'efficacité de traduction ou la stabilité des produits. L'intensité du signal ne mesure pas à elle seule la quantité de transcription antisens.

### Q22

> [!INDICATION]
> Écrivez le complément inverse de la sonde puis utilisez le DAPI pour localiser les points rouges.

> [!INDICATION]
> Comparez d'abord le cortex du patient et celui du témoin avec la même sonde. Qu'est-ce qui change dans le panneau D ?

#### Solution

La sonde d'ADN 5′-(GGCCCC)₄-3′ est complémentaire du motif sens 5′-GGGGCC-3′. Elle révèle des **foyers nucléaires de séquences répétées** dans le cortex et la moelle du patient. Aucun foyer de ce type n'est visible dans le cortex témoin avec la même sonde, ni dans la moelle témoin avec la sonde de motif CAGG. L'interprétation est l'accumulation d'ARN sens expansés dans le noyau. Le contrôle discriminant serait la disparition du signal après traitement par une RNase et son maintien après élimination de l'ADN, puisque la complémentarité seule vaut aussi pour l'ADN.

Le panneau C présente la comparaison la plus directe avec A, puisque le tissu et la sonde sont les mêmes. En D, la moelle témoin est examinée avec une sonde de séquence différente. Ce panneau documente le bruit avec cette sonde sur le témoin, alors qu'un contrôle avec la sonde CAGG sur la moelle du patient isolerait la spécificité du signal dans ce tissu.

### Q23

> [!INDICATION]
> Appliquez le même calcul de complément inverse à la seconde sonde. Reliez sa cible aux transcrits envisagés en Q21.

#### Solution

Écrite en 5′ vers 3′, une sonde répétée GGGGCC serait complémentaire de l'**ARN antisens** à motif GGCCCC. On attend des foyers nucléaires chez les patients si l'ARN antisens est suffisamment abondant et retenu dans le noyau. La présence de produits de traduction antisens rend plausible l'existence de cet ARN, mais ne garantit ni des foyers ni une intensité comparable au signal sens.

Une double détection distinguerait des transcrits présents dans les mêmes noyaux de transcrits accumulés dans les mêmes foyers. Les deux situations exigent des sondes spécifiques aux deux orientations et des témoins adaptés.

### Q24

> [!INDICATION]
> Que peut-il arriver à une protéine qui a de nombreux sites de fixation sur un ARN retenu dans le noyau ? Quelles étapes du devenir des ARN pourraient en être affectées ?

#### Solution

Les ARN expansés peuvent recruter de façon répétée des protéines de liaison à l'ARN et **les séquestrer dans les foyers**, ce qui réduit la quantité disponible pour leurs fonctions habituelles. Des perturbations de l'épissage, de la maturation ou de l'export des ARN peuvent en résulter, puis modifier l'expression de nombreux gènes neuronaux. Le marquage établit la présence des foyers, et leur toxicité est une hypothèse mécanistique.

Un exemple de conséquence serait une modification des variants d'épissage produits pour un même gène. On pourrait tester le modèle en comparant la localisation d'un facteur de maturation de l'ARN et les profils d'épissage en présence ou en absence des foyers.

### Q25

> [!INDICATION]
> Partez de l'anomalie d'ADN et faites correspondre à chaque observation le niveau qu'elle renseigne, de l'ARN jusqu'au comportement.

> [!INDICATION]
> Faites apparaître dans les branches du schéma ce que testent l'invalidation d'un allèle et l'introduction d'un allèle de patient.

#### Solution

```text
C9ORF72 : expansion du motif GGGGCC
├─ Transmission compatible avec une dominance à pénétrance variable
│  Southern : fragments longs, hétérogénéité de longueur
│  RP-PCR : nombreux produits séparés de 6 pb
├─ Perte partielle de fonction possible
│  Souris +/− : baisse de C9orf72, pas de déficit manifeste
│  pour la survie, le poids ou le labyrinthe de Barnes étudiés
└─ Effets propres à l'allèle expansé
   ├─ ARN répétés : foyers nucléaires → perturbations possibles
   │  de la maturation des ARN
   ├─ Transcrits sens et antisens → dipeptides répétés
   │  → accumulation en inclusions dont la toxicité reste à tester
   └─ Souris avec allèle humain expansé : déficit au labyrinthe
```

**Les données soutiennent des gains de fonction potentiellement toxiques**, par les ARN et les produits dipeptidiques. Une baisse de fonction normale peut contribuer à la maladie, même si l'invalidation d'un seul allèle ne suffit pas à reproduire le déficit étudié.

> [!METHODE]
> Dans un schéma de synthèse, rattachez les branches du mécanisme à des observations précises. Indiquez où l'effet reste hypothétique, comme entre l'accumulation des produits et la toxicité neuronale.

## Partie II — Fonction de H2A.Z dans la mémoire

Le nucléosome comporte environ 150 paires de bases enroulées autour d'un octamère d'histones. Deux dimères H2A–H2B s'associent à deux H3 et deux H4, et H2A.Z peut occuper une position de H2A. L'étude combine trois niveaux de mesure autour de l'apprentissage, l'occupation locale de la chromatine, la quantité d'ARNm et la réponse comportementale.

### Q26

> [!INDICATION]
> Faites le bilan des charges des groupements ionisables. Que devient leur protonation si le milieu s'enrichit en ions hydrogène ?

#### Solution

À pH physiologique, la **charge nette moyenne de l'histone est positive**. Les groupements basiques, notamment ceux des lysines et des arginines, contribuent à ce bilan. Cela favorise l'association avec l'ADN dont les phosphates sont négatifs. Quand le pH augmente, les groupements ionisables se déprotonent et la charge nette diminue. Elle est positive en dessous du point isoélectrique, nulle à ce point et négative au-dessus.

À pH bas, les fonctions carboxyliques se trouvent davantage sous forme COOH et les fonctions amines sous leur forme protonée, positive. À pH élevé, les carboxyles sont sous forme COO⁻ et les amines tendent à perdre leur charge positive. Une histone globalement positive au pH physiologique a un point isoélectrique supérieur à ce pH.

### Q27

> [!INDICATION]
> Repérez les deux positions autour du TSS, les deux durées et les références pointillées propres aux mesures de ChIP et d'ARNm.

> [!INDICATION]
> À chaque durée, comparez l'occupation en +1 à la variation d'ARNm. Contrôlez le sens des variations et la présence d'astérisques.

#### Solution

Le tableau indique les différences significatives par rapport aux témoins naïfs à 30 minutes. La référence vaut 100 % pour H2A.Z en ChIP et 1 pour l'enrichissement en ARNm.

| Gène | H2A.Z au nucléosome −1 | H2A.Z au nucléosome +1 | ARNm |
| --- | --- | --- | --- |
| *Npas4* | Augmente | Diminue | Augmente |
| *Egr2* | Augmente | Diminue | Augmente |
| *Arc* | Écart non signalé comme significatif | Diminue | Augmente |
| *Ppp3ca* | Augmente | Augmente | Diminue |

À 30 minutes, **l'occupation en H2A.Z en +1 varie en sens inverse de l'abondance de l'ARNm** pour les quatre gènes. À 2 heures, les ARNm d'*Egr2* et d'*Arc* restent significativement élevés. Les écarts d'ARNm de *Npas4* et de *Ppp3ca* ne sont plus marqués comme significatifs. Dans les panneaux ChIP à 2 heures, aucun écart n'est annoté par un astérisque, bien que les valeurs de *Ppp3ca* en −1 et +1 restent visuellement au-dessus de la référence.

Les ordonnées changent d'échelle d'un panneau à l'autre. À 30 minutes, l'enrichissement d'ARNm d'*Egr2* est ainsi de l'ordre de 12 fois le témoin, contre environ 2,5 fois pour *Arc*. Ces rapports se lisent sur les graduations. La ChIP renseigne sur l'enrichissement de fragments de chromatine associés à H2A.Z. L'ARNm mesuré résulte à la fois de sa production et de sa dégradation.

> [!METHODE]
> Dans une figure à plusieurs panneaux, repérez d'abord la référence, l'unité et les annotations statistiques. Lisez séparément le sens et l'amplitude de l'écart. Un écart de hauteur dépourvu d'annotation doit être décrit avec sa portée dans le document.

### Q28

> [!INDICATION]
> Pour chaque gène, combinez le sens de la variation d'ARNm avec le rôle indiqué dans l'énoncé. Demandez-vous ensuite si la ChIP permet d'attribuer un effet comportemental à l'histone.

#### Solution

La perte de H2A.Z en +1 accompagne l'augmentation des ARNm de trois gènes favorisant la mémoire. **H2A.Z pourrait freiner l'expression de ces gènes et, par ce biais, limiter la formation du souvenir.** Son enrichissement simultané sur *Ppp3ca* accompagne la baisse d'un gène qui freine lui-même la mémoire. La figure met en évidence des associations locales, dont l'effet global reste à tester en modifiant H2A.Z.

Pour les activateurs, une hausse de l'ARNm est cohérente avec une facilitation de la mémoire. Une baisse du répresseur *Ppp3ca* peut avoir un effet de même sens sur la mémoire, alors même que sa réponse locale en H2A.Z est opposée à celle des activateurs. La réponse globale dépend donc des gènes et de la région cérébrale touchés par la perturbation.

### Q29

> [!INDICATION]
> Cherchez une intervention fondée sur la reconnaissance d'une séquence du produit du gène, en aval de la transcription.

#### Solution

Un vecteur AAV peut faire exprimer un **petit ARN en épingle (shRNA)** dirigé contre l'ARNm codant H2A.Z. Après maturation, le petit ARN guide un complexe d'interférence sur l'ARNm complémentaire, ce qui diminue son abondance ou sa traduction et réduit la quantité de protéine. Le vecteur Scr AAV porte une séquence témoin sans complémentarité attendue avec cet ARNm.

C'est un exemple d'**interférence par l'ARN**. L'ARN guide impose la spécificité par complémentarité avec l'ARNm. Le traitement diminue l'expression d'un gène qui reste présent dans le génome. Le contrôle Scr aide à attribuer l'effet à la séquence ciblante en tenant compte des effets de l'injection et du vecteur.

### Q30

> [!INDICATION]
> Vérifiez dans un premier temps si le traitement a réduit sa cible et si le témoin de charge est comparable.

> [!INDICATION]
> Comparez les comportements aux deux délais. Quelle étape de l'expérience a reçu l'intervention ?

#### Solution

À J14, le western blot montre moins de H2A.Z après traitement par H2A.Z AAV qu'après Scr AAV, avec des signaux d'actine comparables. Les souris traitées par H2A.Z AAV s'immobilisent significativement plus dans la chambre de conditionnement **à J15 et à J30**. Ces résultats soutiennent l'hypothèse que H2A.Z limite la mémoire contextuelle mesurée par le test. Le traitement ayant précédé le conditionnement, l'effet peut se situer à plusieurs étapes entre apprentissage et restitution. L'immobilité dépend également de l'état moteur et de la réactivité à la peur.

L'immobilité est de l'ordre de 35 % chez les témoins et de 65 % chez les souris traitées à J15. À J30, elle passe d'environ 38 % à 53 %. Chaque différence est évaluée à son propre délai.

> [!METHODE]
> Reliez la vérification moléculaire du traitement à sa conséquence comportementale. Pour attribuer l'effet à la mémoire elle-même, la mobilité spontanée, la réponse aux chocs et le comportement dans un contexte distinct fourniraient des comparaisons utiles.

### Q31

> [!INDICATION]
> Suivez d'un côté les événements qui succèdent au conditionnement et de l'autre l'effet de la diminution expérimentale de H2A.Z. Repérez où placer les mesures moléculaires et celles de comportement.

#### Solution

```text
Conditionnement à la peur → changements dans CA1, à 30 min
├─ Npas4, Egr2, Arc : H2A.Z diminue en +1 et les ARNm augmentent
│  En −1, H2A.Z augmente significativement pour Npas4 et Egr2
└─ Ppp3ca : H2A.Z augmente en −1 et +1 et l'ARNm diminue
À 2 h, les ARNm d'Egr2 et d'Arc restent élevés.

H2A.Z AAV → baisse de H2A.Z à J14 (western blot)
          → après conditionnement, davantage d'immobilité
             dans le contexte appris à J15 et à J30
```

L'expérience d'interférence appuie un **effet de frein de H2A.Z sur la mémoire contextuelle**. Les changements de chromatine et d'ARNm désignent des gènes candidats pour expliquer cet effet.

Établir que les gènes de la première série expliquent l'effet de la seconde demanderait de mesurer leur expression et de tester leur contribution chez les souris traitées.

### Q32

> [!INDICATION]
> Quel aspect du souvenir l'observation dans la seule chambre de conditionnement laisse-t-elle indéterminé ?

#### Solution

**La diminution de H2A.Z renforce-t-elle un souvenir propre au contexte appris ?** Après conditionnement dans la chambre A, comparer pour chaque traitement des groupes testés dans A ou dans une chambre B distincte. Une augmentation de l'immobilité limitée à A appuierait un renforcement du souvenir de ce contexte. Une hausse dans les deux chambres suggérerait une généralisation de la peur ou une modification de l'immobilité indépendante du souvenir de A.

Les chambres A et B doivent se distinguer par leurs indices contextuels, pour que l'animal puisse les discriminer. Comparer des groupes appariés au même délai évite qu'une première réexposition à la chambre change le comportement au second test.

### Q33

> [!INDICATION]
> Reliez la position du nucléosome +1 à la progression de l'ARN polymérase.

> [!INDICATION]
> Quelles mesures distingueraient un échange de variants, un déplacement de nucléosome et une modification de la transcription ?

#### Solution

Au nucléosome +1, **H2A.Z peut moduler l'accès de l'ARN polymérase II et son passage au début du gène** en modifiant la stabilité ou la position du nucléosome. Le remplacement ou le déplacement d'un nucléosome contenant H2A.Z après conditionnement pourrait faciliter l'expression de certains activateurs de mémoire. Les modifications chimiques de H2A.Z pourraient aussi changer le recrutement de protéines qui remodèlent la chromatine ou régulent la transcription, avec des effets dépendant du locus.

Une mesure de H2A.Z rapportée à une histone commune comme H3 aiderait à distinguer un changement de composition d'une perte de nucléosomes. La mesure de l'accessibilité de l'ADN, de la présence de l'ARN polymérase et des ARN naissants après réduction de H2A.Z permettrait de tester le lien avec la transcription.

Le nucléosome −1 est en amont du départ de la transcription et peut influencer l'accès au promoteur. Le nucléosome +1, en aval, se situe sur le trajet de la polymérase au début de la transcription. Une autre explication compatible avec la corrélation de Q27 est que le démarrage de la transcription entraîne le déplacement de H2A.Z. Une mesure temporelle fine et une perturbation de H2A.Z avant la mesure des ARN naissants aideraient à distinguer ces sens de causalité.

## Bilan

- **Génétique et biologie moléculaire.** Confrontez le pedigree à l'analyse de l'ADN avant d'attribuer un génotype à un sujet indemne. Pour un fragment supplémentaire au Southern blot, interrogez sa taille, la carte de restriction et la composition cellulaire du prélèvement. Dans la RP-PCR, suivez le 3′ des amorces et le moment où le complément de la queue devient disponible.
- **Expression d'une expansion.** Revoyez le complément inverse et les trois cadres par orientation. Le même dipeptide peut avoir deux origines. Un foyer d'ARN ou une inclusion protéique renseignent sur la présence et la localisation d'un produit. Leur contribution aux atteintes cellulaires se teste par une perturbation.
- **Chromatine et comportement.** Comparez séparément découverte et intervention. La ChIP autour du TSS indique où et quand varie l'occupation en H2A.Z. Le traitement par le vecteur ciblant H2A.Z indique l'effet d'une baisse expérimentale sur l'immobilité. L'attribution de cet effet à un processus de mémoire précis requiert une comparaison adaptée au contexte et à l'étape étudiée.

Ces méthodes se transposent à l'étude d'un allèle à pénétrance incomplète, au diagnostic d'une expansion de répétitions et à l'analyse d'une régulation d'expression à partir de mesures de chromatine.
