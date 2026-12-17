# ENS de Lyon Second concours — Biologie-biochimie 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de trois heures comprend deux parties indépendantes. La première, prévue pour deux heures, étudie les effets d'une expansion de répétitions dans le gène C9ORF72, des arbres généalogiques aux modèles murins et aux neurones de patients. La seconde, prévue pour une heure, examine le rôle de l'histone H2A.Z dans la mémoire de souris à partir de mesures de chromatine, d'expression génique et de comportement. L'annexe fournit le code génétique et le principe de la PCR. Les lectures graphiques s'appuient sur le PDF du sujet.

## Partie I — Mécanismes pathologiques liés aux mutations de C9ORF72

### Q1

#### Solution

Dans l'arbre de gauche, des individus atteints ont des descendants atteints sur plusieurs générations, y compris lorsque le conjoint est sain. Dans les fratries concernées, des individus sains et atteints coexistent. Ce profil vertical **suggère une transmission autosomique dominante**. Les losanges masquent le sexe, ce qui laisse ouverte la question d'une éventuelle liaison à un chromosome sexuel sur ce seul arbre.

### Q2

#### Solution

Les deux parents sont indemnes à 90 et 89 ans, alors que deux de leurs enfants ont été diagnostiqués à 57 et 59 ans. Dans le modèle dominant de Q1, **un parent peut transmettre un allèle à risque sans exprimer la maladie**, par pénétrance incomplète. Une faible expansion parentale devenue plus grande à la transmission fournirait aussi une explication. Le pedigree seul est également compatible avec une transmission récessive dans cette famille.

### Q3

#### Solution

Le rotor possède 24 logements régulièrement répartis. Placer **trois tubes aux positions 1, 9 et 17** et les quatre autres en **deux paires diamétrales, 2–14 et 3–15**. Les rayons du premier groupe sont espacés de 120° et leur somme vectorielle est nulle. Dans chaque paire, les contributions au déséquilibre s'annulent, puisque les tubes ont la même masse et sont au même rayon. Les vecteurs $\vec r_i$ joignent l'axe au centre de chaque tube dans le plan du rotor. Pour des tubes de masse $m$, le bilan s'écrit

$$\sum_i m\vec r_i=\vec 0$$

Le centre de masse des sept tubes se trouve ainsi sur l'axe.

### Q4

#### Solution

Les enzymes coupent l'ADN à des sites définis. Elles libèrent des **fragments de longueur mesurable** par électrophorèse, dont ceux qui portent la région reconnue par la sonde. À sites de coupure inchangés, la comparaison de ces fragments révèle une variation de longueur de la région entre les sites.

### Q5

#### Solution

Placer la **cathode (−) du côté des puits** et l'**anode (+) à l'extrémité opposée**. Le squelette phosphaté de l'ADN est chargé négativement dans le tampon. Sous l'action du champ électrique, les fragments quittent les puits et traversent le gel vers l'anode.

```text
                Cuve avec tampon
  (−) cathode │ puits ├───── gel ────────┤ anode (+)
                       ADN → → → → → →
```

### Q6

#### Solution

La sonde hybridise un brin transféré sur la membrane par **appariement complémentaire et antiparallèle** des bases. La dénaturation rend la séquence cible accessible sous forme simple brin. Après lavage, le marqueur porté par la sonde révèle l'emplacement des fragments qui contiennent cette séquence.

### Q7

#### Solution

Sur le panneau A, une bande basse, un peu au-dessus du repère de 2,3 kpb, apparaît dans les pistes 3 à 10, y compris chez le témoin sain (10). Le sujet 9686 (piste 4) présente une seconde bande vers 2,7 kpb. Le malade 9548 (piste 5) présente en plus une large traînée vers les grandes tailles. Les pistes 6 et 7 montrent des signaux diffus plus faibles. Le patient non apparenté (piste 9) a un signal supplémentaire de grande taille, plus concentré.

Sur le panneau B, chacun des clones issus de malades (11 à 14) présente une bande basse et **une bande haute distincte, de taille variable d'un clone à l'autre**. Le clone issu du sujet sain (15) présente la seule bande basse. La bande haute des clones est plus nette que la traînée de la piste 5.

### Q8

#### Solution

Le maintien du fragment court et l'apparition d'un fragment plus long sont compatibles avec une **hétérozygotie pour un allèle allongé**. Le Southern blot seul laisse aussi envisager une modification d'un site de restriction. La traînée d'un échantillon non clonal et les bandes nettes de tailles différentes dans les clones suggèrent un **mosaïcisme somatique de longueur**. Une répétition instable rend compte de cette variabilité.

Le profil légèrement allongé du parent sain 9686 et celui, beaucoup plus allongé, de l'enfant atteint 9548 sont compatibles avec une augmentation du nombre de répétitions à la transmission. Les signaux faibles de sujets indemnes invitent à distinguer présence de l'allèle et expression clinique.

### Q9

#### Solution

Le complément inverse de Reverse est **5′-GCTTTCGCCTCTAGCGACT-3′**. Ce segment correspond aux bases 300 à 318 du brin fourni, en comptant depuis son extrémité 5′. Reverse s'y fixe de façon antiparallèle, en aval de la région répétée GGGGCC dans l'orientation de ce brin. Son extrémité 3′ est dirigée vers les répétitions.

### Q10

#### Solution

**Forward 2 correspond exactement aux 21 nucléotides de l'extrémité 5′ de Forward 1.** Forward 1 porte en plus, à son extrémité 3′, trois motifs GGGGCC suivis de quatre G. Cette partie s'apparie au brin complémentaire du brin donné dans la région répétée. La partie commune sert de queue 5′ et Forward 2 trouvera un site sur les produits de PCR qui auront copié cette queue.

### Q11

#### Solution

Après dénaturation, Reverse s'apparie au brin fourni et est allongée vers la région répétée. Forward 1 s'apparie, par son extrémité 3′ répétée, au brin complémentaire et est allongée vers le site de Reverse. **Sa queue 5′ non appariée est incorporée au brin produit**, puisqu'elle fait partie de l'amorce. Forward 2 reste libre à ce premier cycle.

```text
Brin fourni           5′ ── [répétitions] ─── [cible R] ── 3′
Élongation de Reverse              ←───────── 3′─ R ─5′

Brin complémentaire   3′ ── [répétitions*] ── [cible R*] ─ 5′
Élongation de F1     5′─queue─[partie répétée]─3′ ────→
```

L'astérisque désigne la séquence complémentaire écrite ici de gauche à droite dans le sens 3′ vers 5′. Les flèches indiquent le sens de l'élongation depuis le 3′ des amorces.

### Q12

#### Solution

Au deuxième cycle, Reverse peut s'hybrider sur le produit issu de Forward 1 et copier sa queue. **À partir du troisième cycle, Forward 2 peut s'apparier au complément de la queue** ainsi créé et prendre le relais de Forward 1, qui s'épuise. Forward 2 et Reverse amplifient les fragments étiquetés. Les premières fixations de Forward 1 en différents registres dans la répétition ont engendré des produits dont les tailles diffèrent par multiples de six bases.

### Q13

#### Solution

Les pics bleus forment une échelle espacée de six paires de bases, le pas du motif GGGGCC. Un décalage d'un motif de l'amorçage de Forward 1 modifie de six bases la distance au site fixe de Reverse. Si $L_0$ est la longueur du plus court produit de la série et $n$ le nombre de pas à partir de ce produit, on écrit

$$L_n=L_0+n\,(6\,\mathrm{pb})$$

Le témoin présente une courte série de pics. **La série se prolonge vers les grands fragments chez le patient**, comme attendu pour une répétition expansée. La figure ne donne pas de longueur absolue des marqueurs permettant de compter précisément les répétitions.

### Q14

#### Solution

L'ARNm de C9orf72 chez les hétérozygotes est ramené à environ la moitié du niveau sauvage. Le western blot montre une baisse de la protéine cérébrale C9ORF72 avec des bandes de GAPDH comparables. Les courbes de survie restent proches pendant le suivi et le poids ne diffère significativement à aucun des trois âges montrés. **L'invalidation d'un allèle réduit l'expression de C9orf72 sans effet manifeste sur ces deux paramètres dans les conditions de l'étude.**

### Q15

#### Solution

Dans le labyrinthe de Barnes, le nombre d'erreurs diminue d'un bloc de trois jours au suivant chez les souris sauvages et hétérozygotes, ce qui traduit une amélioration de la performance avec l'entraînement. Les valeurs des deux groupes sont proches et aucune différence significative n'est indiquée. **La réduction de C9ORF72 ne fait pas apparaître de déficit de performance dans ce test.**

### Q16

#### Solution

Le nombre d'erreurs diminue au cours des essais chez les témoins et dans les deux lignées transgéniques. Les souris de la lignée bleue commettent plus d'erreurs que les témoins aux trois périodes, avec des différences significatives. Pour la lignée rouge, l'écart au témoin est significatif aux jours 4–6 et 7–9. **Le port d'un allèle expansé s'accompagne d'une moins bonne performance spatiale**, malgré une amélioration au cours du temps. Ceci appuie l'hypothèse d'un effet propre à l'allèle mutant, vu l'absence de déficit manifeste chez les hétérozygotes invalidés dans la figure 6.

### Q17

#### Solution

Les deux allèles humains peuvent différer par la **longueur de la répétition**, qui pourrait modifier la production ou l'accumulation d'ARN répétés et de produits dipeptidiques. Un autre facteur est le niveau d'expression du transgène, qui dépend notamment de son insertion. La mesure de la longueur et de l'expression de l'allèle dans chaque lignée permettrait de préciser l'hypothèse.

### Q18

#### Solution

Le signal brun est **cytoplasmique et accolé au noyau** dans le panneau supérieur et **intranucléaire** dans le panneau inférieur. Le noyau contient le génome et est le siège de la transcription et de la maturation des ARN. Le cytoplasme est notamment le siège de la traduction et de nombreuses voies métaboliques. Les taches brunes correspondent à des inclusions marquées pour poly(GA).

### Q19

#### Solution

L'ARN sens répété contient une alternance périodique de deux codons dans chacun des trois cadres. Avec le code génétique de l'annexe, on obtient les dipeptides suivants.

| Début de lecture dans le motif GGGGCC | Paire de codons répétée | Produit attendu |
| --- | --- | --- |
| Premier nucléotide | GGG GCC | Gly–Ala, poly(GA) |
| Deuxième nucléotide | GGG CCG | Gly–Pro, poly(GP) |
| Troisième nucléotide | GGC CGG | Gly–Arg, poly(GR) |

**Les trois anticorps ciblent les trois produits prédits par la traduction de la répétition dans le sens étudié.**

### Q20

#### Solution

La présence de poly(GA) dans les inclusions, jointe à la détection de poly(GP) et poly(GR) chez les patients, suggère que **des ARN contenant l'expansion sont traduits dans plusieurs cadres**. Le motif ne contient aucun AUG. Le résultat est compatible avec une traduction non canonique associée aux répétitions, dite RAN. Les données présentées ne localisent pas le site d'initiation et ne démontrent pas que ces inclusions causent la mort neuronale.

### Q21

#### Solution

L'ARN issu de la **transcription antisens** contient le motif complémentaire inverse GGCCCC. Ses trois cadres donnent les paires GGC–CCC (Gly–Pro), GCC–CCG (Ala–Pro) et CCC–CGG (Pro–Arg). Poly(AP) et poly(PR), absents des trois cadres du motif sens, indiquent donc que l'expansion est transcrite dans les deux sens et que des transcrits antisens sont traduits. Poly(GP) peut avoir les deux origines.

### Q22

#### Solution

La sonde d'ADN 5′-(GGCCCC)₄-3′ est complémentaire du motif sens 5′-GGGGCC-3′. Elle révèle des **foyers nucléaires de séquences répétées** dans le cortex et la moelle du patient. Aucun foyer de ce type n'est visible dans le cortex témoin avec la même sonde, ni dans la moelle témoin avec la sonde de motif CAGG. L'interprétation est l'accumulation d'ARN sens expansés dans le noyau. Le contrôle discriminant serait la disparition du signal après traitement par une RNase et son maintien après élimination de l'ADN, puisque la complémentarité seule vaut aussi pour l'ADN.

### Q23

#### Solution

Écrite en 5′ vers 3′, une sonde répétée GGGGCC serait complémentaire de l'**ARN antisens** à motif GGCCCC. On attend des foyers nucléaires chez les patients si l'ARN antisens est suffisamment abondant et retenu dans le noyau. La présence de produits de traduction antisens rend plausible l'existence de cet ARN, mais ne garantit ni des foyers ni une intensité comparable au signal sens.

### Q24

#### Solution

Les ARN expansés peuvent recruter de façon répétée des protéines de liaison à l'ARN et **les séquestrer dans les foyers**, ce qui réduit la quantité disponible pour leurs fonctions habituelles. Des perturbations de l'épissage, de la maturation ou de l'export des ARN peuvent en résulter, puis modifier l'expression de nombreux gènes neuronaux. Le marquage établit la présence des foyers, et leur toxicité est une hypothèse mécanistique.

### Q25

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

## Partie II — Fonction de H2A.Z dans la mémoire

### Q26

#### Solution

À pH physiologique, la **charge nette moyenne de l'histone est positive**. Les groupements basiques, notamment ceux des lysines et des arginines, contribuent à ce bilan. Cela favorise l'association avec l'ADN dont les phosphates sont négatifs. Quand le pH augmente, les groupements ionisables se déprotonent et la charge nette diminue. Elle est positive en dessous du point isoélectrique, nulle à ce point et négative au-dessus.

### Q27

#### Solution

Le tableau indique les différences significatives par rapport aux témoins naïfs à 30 minutes. La référence vaut 100 % pour H2A.Z en ChIP et 1 pour l'enrichissement en ARNm.

| Gène | H2A.Z au nucléosome −1 | H2A.Z au nucléosome +1 | ARNm |
| --- | --- | --- | --- |
| *Npas4* | Augmente | Diminue | Augmente |
| *Egr2* | Augmente | Diminue | Augmente |
| *Arc* | Écart non signalé comme significatif | Diminue | Augmente |
| *Ppp3ca* | Augmente | Augmente | Diminue |

À 30 minutes, **l'occupation en H2A.Z en +1 varie en sens inverse de l'abondance de l'ARNm** pour les quatre gènes. À 2 heures, les ARNm d'*Egr2* et d'*Arc* restent significativement élevés. Les écarts d'ARNm de *Npas4* et de *Ppp3ca* ne sont plus marqués comme significatifs. Dans les panneaux ChIP à 2 heures, aucun écart n'est annoté par un astérisque, bien que les valeurs de *Ppp3ca* en −1 et +1 restent visuellement au-dessus de la référence.

### Q28

#### Solution

La perte de H2A.Z en +1 accompagne l'augmentation des ARNm de trois gènes favorisant la mémoire. **H2A.Z pourrait freiner l'expression de ces gènes et, par ce biais, limiter la formation du souvenir.** Son enrichissement simultané sur *Ppp3ca* accompagne la baisse d'un gène qui freine lui-même la mémoire. La figure met en évidence des associations locales, dont l'effet global reste à tester en modifiant H2A.Z.

### Q29

#### Solution

Un vecteur AAV peut faire exprimer un **petit ARN en épingle (shRNA)** dirigé contre l'ARNm codant H2A.Z. Après maturation, le petit ARN guide un complexe d'interférence sur l'ARNm complémentaire, ce qui diminue son abondance ou sa traduction et réduit la quantité de protéine. Le vecteur Scr AAV porte une séquence témoin sans complémentarité attendue avec cet ARNm.

### Q30

#### Solution

À J14, le western blot montre moins de H2A.Z après traitement par H2A.Z AAV qu'après Scr AAV, avec des signaux d'actine comparables. Les souris traitées par H2A.Z AAV s'immobilisent significativement plus dans la chambre de conditionnement **à J15 et à J30**. Ces résultats soutiennent l'hypothèse que H2A.Z limite la mémoire contextuelle mesurée par le test. Le traitement ayant précédé le conditionnement, l'effet peut se situer à plusieurs étapes entre apprentissage et restitution. L'immobilité dépend également de l'état moteur et de la réactivité à la peur.

### Q31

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

### Q32

#### Solution

**La diminution de H2A.Z renforce-t-elle un souvenir propre au contexte appris ?** Après conditionnement dans la chambre A, comparer pour chaque traitement des groupes testés dans A ou dans une chambre B distincte. Une augmentation de l'immobilité limitée à A appuierait un renforcement du souvenir de ce contexte. Une hausse dans les deux chambres suggérerait une généralisation de la peur ou une modification de l'immobilité indépendante du souvenir de A.

### Q33

#### Solution

Au nucléosome +1, **H2A.Z peut moduler l'accès de l'ARN polymérase II et son passage au début du gène** en modifiant la stabilité ou la position du nucléosome. Le remplacement ou le déplacement d'un nucléosome contenant H2A.Z après conditionnement pourrait faciliter l'expression de certains activateurs de mémoire. Les modifications chimiques de H2A.Z pourraient aussi changer le recrutement de protéines qui remodèlent la chromatine ou régulent la transcription, avec des effets dépendant du locus.

Une mesure de H2A.Z rapportée à une histone commune comme H3 aiderait à distinguer un changement de composition d'une perte de nucléosomes. La mesure de l'accessibilité de l'ADN, de la présence de l'ARN polymérase et des ARN naissants après réduction de H2A.Z permettrait de tester le lien avec la transcription.

## Bilan

L'expansion de C9ORF72 est étayée par la taille des fragments au Southern blot et par le pas de six bases en RP-PCR. Les tests chez la souris, les foyers nucléaires d'ARN et les inclusions dipeptidiques soutiennent l'existence d'effets propres à l'allèle expansé. Pour H2A.Z, la ChIP relie un changement local de chromatine à l'expression de gènes de mémoire. La réduction expérimentale de H2A.Z augmente l'immobilité dans le contexte appris, ce qui appuie l'hypothèse d'un frein sur la mémoire contextuelle.
