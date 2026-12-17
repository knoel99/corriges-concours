# ENS de Lyon Second concours — Biologie-biochimie 2006 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de trois heures, commune aux ENS d’Ulm et de Lyon, étudie la façon dont *Escherichia coli* ajuste l’incorporation de l’ammonium sous forme organique. Les documents sont interdits et les calculatrices autonomes autorisées. Les réponses doivent toutes être justifiées. L’annexe fournit le code génétique, les formules de plusieurs molécules, la masse moyenne d’un résidu et la correspondance entre gènes et protéines.

- **A, Q1 à Q8, 45 min conseillées.** Suivre les transferts d’azote et de phosphoryle, puis expliquer la modulation de l’activité glutamine synthétase.
- **B, Q9 à Q20, 1 h 15 conseillée.** Identifier les protéines qui contrôlent la transcription de *glnALG*. Les fusions rapporteurs, les mutants et les gels interrogent des étapes différentes.
- **C, Q21 à Q29, 50 min conseillées.** Déterminer ce que les fractions PI et PII réalisent séparément, puis ce que leur association change pour la glutamine synthétase et pour NRI.
- **D, Q30, 10 min conseillées.** Construire un schéma des deux réponses opposées à la disponibilité d’azote.

Les questions de cours Q1, Q3 et Q6 sont abordables d’emblée. Pour Q11, Q15 et Q19, relever les comparaisons décisives au brouillon permet de justifier chaque interprétation sans commenter indistinctement toutes les valeurs. Noter au fur et à mesure les équivalences de noms, notamment *ntrC* = *glnG* et *ntrA* = *glnF*.

## A. La régulation de l’entrée d’azote, principes généraux

**Rappel de cours.** L’azote ammoniacal entre dans le métabolisme par une amination ou une amidation. Une transamination transfère ensuite un groupe α-aminé d’un acide aminé à un acide α-cétonique. Pour interpréter un marquage, suivre l’atome marqué à chaque rupture et à chaque formation de liaison.

### Q1

> [!INDICATION]
> Comparez les chaînes latérales du glutamate et de la glutamine, puis celles de l’aspartate et de l’asparagine. Repérez l’azote ajouté dans chaque couple.

> [!INDICATION]
> Additionnez les réactions de la GS et de la GOGAT en suivant le nombre de glutamates consommés puis formés.

#### Solution

Le glutamate et l’α-cétoglutarate ont le même squelette carboné. Au carbone α, le premier porte une fonction aminée et le second une fonction cétone. Le glutamate porte un carboxyle en bout de chaîne latérale. La glutamine porte à cet endroit une fonction carboxamide, ce qui lui donne deux atomes d’azote distincts. L’asparagine et l’aspartate illustrent la même relation avec un groupe –CH₂– de moins dans la chaîne latérale. Une asparagine synthétase dépendante de la glutamine transfère l’azote amidé de la glutamine à l’aspartate, avec consommation d’ATP. Le donneur de l’azote devient du glutamate.

La glutamate déshydrogénase (GDH) et la glutamine synthétase (GS) incorporent directement l’azote ammoniacal selon les bilans de l’énoncé. $\mathrm{P_i}$ désigne le phosphate inorganique.

$$
\alpha\text{-cétoglutarate}+\mathrm{NH_4^+}+\mathrm{NADH}+\mathrm{H^+}
\longrightarrow \text{glutamate}+\mathrm{NAD^+}+\mathrm{H_2O}
$$

$$
\text{Glutamate}+\mathrm{NH_3}+\mathrm{ATP}
\longrightarrow \text{glutamine}+\mathrm{ADP}+\mathrm{P_i}
$$

La glutamate synthase (GOGAT) réutilise la glutamine.

$$
\text{Glutamine}+\alpha\text{-cétoglutarate}+\mathrm{NADPH}+\mathrm{H^+}
\longrightarrow 2\,\text{glutamates}+\mathrm{NADP^+}
$$

Sur les deux glutamates formés, l’un remplace celui consommé par la GS. L’autre constitue le gain net et porte, sur son carbone α, l’azote initialement amidé par la GS. Les aminotransférases emploient le glutamate comme donneur. Avec l’oxaloacétate comme accepteur, on obtient l’aspartate et on régénère l’α-cétoglutarate. Avec le pyruvate, on obtient l’alanine. **La glutamine distribue donc son azote amidé directement à certaines voies, dont celle de l’asparagine, et indirectement par le glutamate aux voies de transamination.**

> [!METHODE]
> Lorsqu’une voie consomme et régénère le même métabolite, écrivez son bilan net. Vous pourrez alors identifier le squelette carboné qui reçoit effectivement le nouvel azote.

### Q2

> [!INDICATION]
> À partir de la figure 1, demandez-vous de quel côté reste l’oxygène marqué quand le phosphoryle terminal quitte l’ATP.

> [!INDICATION]
> Sur l’ADP, comptez les oxygènes terminaux que le phosphate β pourrait présenter au phosphoryle γ. Pour le PA₂LA, comparez la liaison au phosphore avec celle de l’intermédiaire proposé en annexe.

#### Solution

Le ¹⁸O marque l’oxygène qui relie les phosphates β et γ. Dans la première étape proposée, le carboxylate latéral du glutamate reçoit le phosphoryle γ. L’oxygène du pont reste lié au phosphore β et devient un oxygène terminal de l’ADP. Le départ de l’ADP est très lent dans l’hypothèse posée par l’énoncé. Une réorientation de son groupement phosphate au site actif suffit à présenter un autre oxygène au phosphoryle γ lors de la réaction inverse. L’ATP est reformé et sa composition isotopique globale est conservée. **C’est la position de son isotope qui peut changer.**

Une fois l’échange établi, le ¹⁸O se retrouve dans l’une de trois positions du phosphate β de l’ATP, le pont β–γ ou l’une de ses deux positions non pontantes. Si les trois oxygènes terminaux de l’ADP ont la même probabilité de servir à reformer le pont, la fraction attendue de marqueur en position non pontante est

$$
f_{\mathrm{non\ pontant}}=\frac{2}{3}
$$

Le résultat est cohérent avec 67 % de positions non pontantes et avec la coupure réversible de la liaison à γ avant l’arrivée de l’ammoniac. Le glutamate est présent lors de l’échange. Son activation sous forme de γ-glutamyl phosphate rend compte de cette observation.

Le PA₂LA présente les fonctions de reconnaissance d’un acide aminé et un phosphonate à l’extrémité de sa chaîne. La liaison carbone–phosphore du phosphonate remplace la liaison réactive phosphore–oxygène de l’acylphosphate. **Le PA₂LA peut donc occuper le site actif en tant qu’analogue stable du γ-glutamyl phosphate.** Cette explication et l’échange isotopique convergent vers le même intermédiaire.

En écrivant les fonctions acides sous forme protonée, le γ-glutamyl phosphate a pour formule HOOC–CH(NH₂)–CH₂–CH₂–C(=O)–O–P(=O)(OH)₂. Le doublet libre de NH₃ attaque le carbone du carbonyle activé. En désignant tout ce qui précède ce carbonyle par R, l’intermédiaire tétraédrique s’écrit R–C(O⁻)(NH₃⁺)–O–P(=O)(OH)₂. Après transferts de protons, la reformation du carbonyle chasse le phosphate inorganique et donne le groupement amide R–C(=O)–NH₂ de la glutamine.

> [!PIEGE]
> Le ¹⁸O est un isotope de l’oxygène. Suivre uniquement le mouvement du phosphore γ ferait perdre la trace de l’atome que l’expérience mesure.

### Q3

> [!INDICATION]
> Cherchez pour chaque composé une voie de synthèse qui mobilise de l’azote organique. Demandez-vous ce que leur accumulation signale à une enzyme placée en amont de ces voies.

#### Solution

La glutamine cède son azote amidé à plusieurs branches de biosynthèse chez *E. coli*.

| Métabolite | Lien avec le métabolisme azoté |
|---|---|
| Histidine | La glutamine fournit un azote au cours de la formation du noyau imidazole. |
| Tryptophane | La glutamine donne l’azote utilisé pour former l’anthranilate. |
| AMP | La glutamine fournit des azotes au noyau purique. L’AMP renseigne également sur l’état énergétique. |
| CTP | La glutamine fournit l’azote de l’amination de l’UTP. |
| Carbamoyl-phosphate | Sa synthèse mobilise la glutamine. Il alimente notamment les voies de l’arginine et des pyrimidines. |
| Glucosamine-6-phosphate | Sa formation à partir du fructose-6-phosphate reçoit l’azote amidé de la glutamine. |
| Alanine et glycine | Leur disponibilité reflète indirectement l’abondance d’azote organique. L’alanine peut recevoir son azote du glutamate. La glycine peut dériver de la sérine, dont l’azote provient lui aussi d’une transamination. |

L’accumulation de ces métabolites signale que plusieurs demandes en azote sont satisfaites. Ils exercent donc une **rétro-inhibition** sur l’étape coûteuse catalysée par la GS. En milieu riche en ammonium, la GDH assure 85 % de l’assimilation d’après l’énoncé. Cette voie utilise un réducteur et épargne la dépense directe d’ATP de la GS.

### Q4

> [!INDICATION]
> Normalisez les activités à celle du témoin. Si chaque inhibiteur agit sur la même fraction de ce qui reste actif, quelle opération faut-il faire pour trois inhibiteurs ?

#### Solution

Dans le tableau I, l’activité sans effecteur vaut 1. Les fractions résiduelles avec histidine, tryptophane et AMP valent respectivement 0,80, 0,70 et 0,60. Si les effets sont indépendants, la présence d’un premier effecteur laisse une fraction active sur laquelle le deuxième peut à son tour agir. Le calcul se fait donc sur les fractions restantes.

$$
a_{\text{mélange}}=a_{\mathrm{His}}\,a_{\mathrm{Trp}}\,a_{\mathrm{AMP}}
$$

$$
a_{\text{mélange}}=(0{,}80)(0{,}70)(0{,}60)
$$

$$
a_{\text{mélange}}=0{,}336
$$

La valeur expérimentale de 0,34 est très proche de cette prédiction. Une hypothèse structurale est que plusieurs effecteurs peuvent occuper en même temps des sites régulateurs de la GS, avec un effet partiel de chacun. **Le tableau est compatible avec une inhibition cumulative.** Une série où l’on ferait varier les concentrations des effecteurs permettrait de tester l’indépendance et d’étayer le modèle structural.

> [!PIEGE]
> Additionner les pertes de 20 %, 30 % et 40 % suppose que chaque inhibiteur retranche toujours la même quantité d’activité du témoin. Ce calcul donnerait seulement 10 % d’activité résiduelle, loin des 34 % mesurés.

### Q5

> [!INDICATION]
> Identifiez les deux préparations à l’aide de la légende. Localisez ensuite le maximum de la différence d’absorption et rapprochez-le d’une famille de molécules qui absorbe dans cette région.

#### Solution

La GSi (pointillés) provient de cultures riches en ammoniac. Elle est peu active et sensible aux inhibiteurs. La GSs (trait continu) provient de cultures carencées. Elle est plus active et insensible aux inhibiteurs testés. Les spectres rapportent l’absorption à la même quantité d’enzyme. Le signal supplémentaire de la GSi se voit surtout entre 250 et 275 nm, et le spectre différentiel est maximal autour de 260–265 nm. Dans cette zone, les bases des nucléotides absorbent fortement. La différence est donc compatible avec l’ajout d’un groupement contenant une base. Sa persistance après les traitements acide et basique renforce l’hypothèse d’une liaison covalente. Une modification de l’environnement des acides aminés aromatiques ou un ligand très fortement retenu pourrait aussi modifier le spectre. L’identification chimique du groupement sera apportée par le marquage et le clivage des questions suivantes.

D’autres modifications modulent l’activité enzymatique. Un phosphate ajouté de façon réversible à un résidu peut déplacer l’équilibre entre conformations actives et inactives, comme chez la glycogène phosphorylase. L’acétylation d’une lysine peut modifier sa charge, donc ses interactions et les propriétés du site actif. Une coupure protéolytique peut déclencher l’activation irréversible d’un précurseur, comme dans la conversion du trypsinogène en trypsine.

### Q6

> [!INDICATION]
> Décomposez l’activité mesurée en deux facteurs, l’abondance de l’enzyme et son activité dans les conditions de la cellule.

#### Solution

- L’induction ou la répression de la transcription règle la production de l’ARNm.
- La stabilité de l’ARNm et son efficacité de traduction règlent la synthèse de l’enzyme.
- La protéolyse et la dilution au cours de la croissance règlent son abondance.
- Le choix d’isoenzymes et les interactions protéiques modulent la capacité catalytique.
- Le transport, les voies métaboliques et le milieu intracellulaire modulent les disponibilités en substrats, produits et cofacteurs, le pH et l’état rédox.

### Q7

> [!INDICATION]
> Situez le carbone de l’ATP. Cherchez ce qu’un transfert du seul phosphate pourrait laisser comme marque dans la GS purifiée.

#### Solution

Dans l’ATP, le carbone appartient à l’adénosine, formée d’une base et d’un ribose. Après incubation de la GSs avec l’extrait de cellules cultivées en milieu riche en ammoniac, une partie importante de la GS purifiée porte le ¹⁴C. Un transfert du seul phosphate laisserait la marque dans la partie organique du nucléotide. L’obtention simultanée d’une GS peu active et sensible aux inhibiteurs associe le changement d’état à l’incorporation d’un fragment carboné issu de l’ATP.

**Une adénylylation de la GSs en GSi explique les deux observations.** À elle seule, la position du ¹⁴C distingue un fragment organique d’un phosphoryle, mais laisse ouverte l’identité exacte du fragment organique. La libération ultérieure d’AMP par la phosphodiestérase, accompagnée du retour à l’état GSs, identifie le groupement adénylyle.

### Q8

> [!INDICATION]
> Lisez séparément ce que devient la GSi après traitement et l’effet de chaque métabolite sur l’activité des fractions. Repérez quelle réaction est effectivement mesurée en ordonnée.

> [!INDICATION]
> Pensez au sens dans lequel la cellule a intérêt à faire varier l’activité de la GS quand la glutamine devient rare.

#### Solution

L’ATase adényle la GSs en transférant le groupement AMP de l’ATP et en libérant du pyrophosphate. L’ATdase réalise la conversion inverse au niveau de la protéine, en enlevant le groupement adénylyle. Chez *E. coli*, la désadénylylation par phosphorolyse produit de l’ADP. Dans l’essai distinct avec la phosphodiestérase de venin, le clivage libère de l’AMP. Le retour simultané du spectre et de l’activité de la GSs établit le lien entre l’état du groupement adénylyle et l’état fonctionnel de la GS.

Les extraits fractionnés permettent de suivre les deux sens de l’interconversion. La nature des protéines qui les portent restait à déterminer à ce stade. Dans les figures 3 et 4, les activités sont mesurées avec d’autres composants présents, dont ATP et UTP. Une expérience d’omission serait nécessaire pour établir la fonction particulière de chaque nucléotide.

Dans la figure 3, l’ATdase est très peu active à concentration nulle d’α-cétoglutarate. Elle atteint environ 50 % vers 1 mmol·L⁻¹ et approche d’un plateau aux concentrations les plus élevées. Dans la figure 4, l’activité normalisée part de 100 % sans glutamine et tombe à environ 20 % vers 1 mmol·L⁻¹, puis à environ 10 % vers 5 mmol·L⁻¹.

**L’α-cétoglutarate favorise la réactivation de la GS et la glutamine la freine.** Un α-cétoglutarate relativement abondant face à la glutamine indique que des squelettes carbonés restent disponibles alors que l’azote assimilé est limitant. Activer la GS aide alors à capter cet azote. Quand la glutamine s’accumule, la baisse de l’ATdase contribue à réduire la dépense d’ATP.

## B. L’opéron *glnALG* et sa régulation

**Rappel de cours.** Le facteur σ guide le cœur de l’ARN polymérase bactérienne vers une classe de promoteurs. Une empreinte à la DNase I renseigne sur la fixation d’une protéine à l’ADN. Une fusion transcriptionnelle révèle l’activité d’un promoteur à travers l’expression d’un même gène rapporteur. Un gel d’ARN marqués permet de rechercher un transcrit de longueur attendue.

### Q9

> [!INDICATION]
> Distinguez les flèches droites par paires, les marques proches du promoteur et la flèche ondulée qui part de +1.

> [!INDICATION]
> Replacez les deux consensus d’un promoteur ordinaire à σ⁷⁰ par rapport à +1. Comparez leurs positions et leurs séquences aux motifs repérés.

#### Solution

Les paires de petites flèches de sens opposés de la figure 5 correspondent à des motifs en répétition inversée imparfaite, en amont du début de la transcription. Leur symétrie permet d’envisager que deux sous-unités d’une protéine régulatrice reconnaissent chacune une moitié du site. La flèche ondulée, orientée vers les positions positives, part du premier nucléotide transcrit.

Pour un promoteur bactérien classique dépendant de σ⁷⁰, le consensus est TTGACA vers −35 et TATAAT vers −10, la boîte de Pribnow. Les signaux repérés en figure 5 sont décalés vers −24 et −12 et présentent les doublets GG et GC caractéristiques du promoteur à σ⁵⁴. On s’attend donc à une reconnaissance sélective par l’ARN polymérase munie de σ⁵⁴. L’efficacité de la transcription dépendra aussi de l’activateur NRI, comme le montrent les essais suivants.

De +1 à +79, l’ARNm est déjà transcrit alors que le cadre codant de *glnA* commence à +80. Cette portion constitue la **région 5′ non traduite**, où peut notamment se trouver le site de recrutement du ribosome.

### Q10

> [!INDICATION]
> Repérez la piste qui sert de référence de digestion et celle où NRI est la seule différence. Que signifie la disparition d’une bande ?

> [!INDICATION]
> Pour chacun des deux gènes, imaginez une mesure de la réponse azotée après perte de fonction et après restauration de la fonction.

#### Solution

Le test de la figure 6 utilise un fragment marqué à une extrémité. Une coupure donne un fragment marqué dont la longueur renseigne sur la distance au site de coupure. Les pistes 1 et 2 servent au repérage de la séquence par les coupures en G et en G ou A. Dans la piste 3, la DNase I coupe l’ADN sans NRI. Dans la piste 4, la DNase I rencontre le même ADN en présence de NRI purifiée.

Des bandes s’atténuent ou disparaissent en présence de NRI dans les régions repérées en amont de *glnA*. Des coupures subsistent et certaines sont accentuées, ce qui peut refléter une modification locale de l’accessibilité de l’ADN. **La protéine se fixe directement à plusieurs régions en amont de *glnA*.** Une concentration unique de NRI donne une empreinte et une titration est nécessaire pour comparer les affinités. La comparaison détaillée des sites 1 et 2 sera reprise en figure 14.

Pour tester génétiquement *ntrA* et *ntrC*, on peut comparer des souches isogéniques portant un rapporteur sous la commande de *glnAp2*, dans un milieu riche et un milieu limitant en azote. L’une des souches manque de *ntrA*, une autre de *ntrC*, et le témoin possède les deux gènes. Dans chaque mutant, la complémentation par le gène fonctionnel correspondant teste la restauration de l’induction. La mesure de l’ARNm de *glnA* vérifie directement l’effet transcriptionnel. La reconstitution de la transcription avec des protéines purifiées permet ensuite de préciser la contribution de chacune.

### Q11

> [!INDICATION]
> Comparez les deux plasmides à l’intérieur d’un même extrait S30, puis l’effet de NRI pour un même plasmide avec ou sans gpntrA.

> [!INDICATION]
> Sur la figure 7, cherchez la bande à la position du transcrit fléché. Relevez les protéines communes aux pistes qui la montrent.

#### Solution

Les plasmides portent le même gène rapporteur *lacZ*, sous des promoteurs différents.

```text
Plasmide 1   glnAp2  → ARN de lacZ → β-galactosidase
Plasmide 2   lacUV5  → ARN de lacZ → β-galactosidase
```

Les extraits S30 sont dépourvus de *glnA* et de *ntrC* et diffèrent par leur état *ntrA*⁺ ou *ntrA*⁻. Le témoin *lacUV5* vérifie leur capacité générale à transcrire puis à traduire. Dans le tableau II, à la lecture couplée transcription–traduction, le plasmide 1 passe de 390 à 31 780 unités après l’ajout de NRI dans l’extrait *ntrA*⁺. Son signal reste faible dans l’extrait *ntrA*⁻ (285 puis 128). Le plasmide 2 reste fortement exprimé dans les deux types d’extraits. Dans l’essai de transcription directe, on associe NRI et le cœur E à l’un des deux facteurs σ. Avec gpntrA, le plasmide 1 donne 1 280 unités, contre 40 avec σ⁷⁰. Le plasmide 2 donne 550 unités avec σ⁷⁰ et 20 avec gpntrA.

L’ARN de 509 nucléotides de la figure 7 est un marqueur direct du démarrage au promoteur étudié. La bande apparaît avec l’ensemble E, gpntrA et NRI (pistes 1, 9, 10 et 11). Les ajouts incomplets dans les pistes 2, 3, 4 et 8 ne font pas apparaître la bande. En présence de σ⁷⁰ (pistes 5, 6 et 7), une traînée d’ARN de longueurs variées témoigne de nombreuses transcriptions. Plusieurs kilobases d’ADN génomique ont été clonées et peuvent porter d’autres promoteurs reconnus par σ⁷⁰. Des initiations à d’autres positions et des arrêts à des distances variables donnent des tailles hétérogènes.

**GpntrA est le facteur σ⁵⁴ qui dirige le cœur E vers *glnAp2*. NRI est le régulateur qui active la transcription à partir de ce promoteur reconnu.**

> [!METHODE]
> L’activité β-galactosidase combine la production d’ARN et de protéine. En comparant les promoteurs avec le même rapporteur puis en contrôlant directement l’ARN, on peut rattacher la différence observée à la transcription.

### Q12

> [!INDICATION]
> Reliez la position haute du gel à la taille des ARN. Imaginez deux polymérases qui commencent à transcrire à des instants différents puis sont arrêtées en même temps.

> [!INDICATION]
> Utilisez les marqueurs voisins du haut des traînées pour au moins deux durées. Le centre d’une traînée donne une autre information que son front.

#### Solution

Les grands ARN migrent moins loin. Les premières polymérases engagées ont eu le plus de temps pour avancer quand la réaction est arrêtée, d’où la limite supérieure assez nette. Un ARN peut être plus court parce que sa transcription a commencé plus tard ou que l’élongation a pris du retard. De nombreuses longueurs inférieures à la taille maximale se superposent donc vers le bas du gel.

Pour estimer la vitesse, on reporte le bord supérieur visible sur les tailles des marqueurs de droite. L’encadrement par les étalons proches donne environ 1 kilonucléotide à 4 min et environ 3 kilonucléotides à 20 min. La longueur attendue du transcrit complet dépasse un peu 4 kilonucléotides. Les fronts choisis sont donc en deçà de cette taille et permettent une estimation de l’élongation.

$$
v\simeq\frac{\Delta L_{\max}}{\Delta t}
$$

$$
v\simeq\frac{3\,000-1\,000}{20-4}\ \mathrm{nt\,min^{-1}}
$$

$$
\boxed{v\simeq 1{,}3\times10^2\ \mathrm{nt\,min^{-1}}}
$$

Ces lectures donnent un ordre de grandeur d’environ deux nucléotides par seconde avec σ⁷⁰ à 23 °C. Le front à 4 min dépasse déjà la longueur de 509 nucléotides. Les conditions de la figure 7 diffèrent par la température (37 °C) et par le facteur σ. Son contrôle direct est la piste 9, dans laquelle le transcrit spécifique de 509 nucléotides est visible dès 1 min. **Une transcription de 4 min suffit dans les conditions de la figure 7.**

### Q13

> [!INDICATION]
> Localisez le moment où l’UTP est ajouté. Que varie-t-on avant cet ajout ? Quelles protéines sont déjà présentes lors du prétraitement de la partie B ?

#### Solution

Le mélange contient initialement trois nucléotides et le démarrage nécessite le quatrième, l’UTP. Dans la figure 9A, la quantité de transcrit de 309 nucléotides augmente avec la durée de préincubation en présence de NRII. Comme le temps de transcription est identique dans tous les tubes, une préparation du système a lieu avant son démarrage.

Dans la figure 9B, le prétraitement de NRI avec NRII, l’ATP, le CTP et le GTP pendant 20 min à 37 °C renforce déjà le signal aux temps courts par rapport au témoin sans prétraitement. Cette étape a lieu avant l’ajout des autres éléments du système de transcription. L’étape lente révélée par la partie A peut donc se dérouler entre NRI et NRII. **Les résultats suggèrent que NRII convertit NRI en une forme activatrice de la transcription.** La nature chimique de cette conversion reste à identifier. NRII étant présente pendant la transcription dans les deux séries, sa contribution à cette étape demanderait une expérience distincte.

### Q14

> [!INDICATION]
> Relevez l’activité GS de Δ*glnF*208 et cherchez quel composé le milieu apporte sous une forme directement utilisable.

#### Solution

L’activité GS du mutant est inférieure à 10 unités en GNgln, un milieu qui contient déjà de la glutamine. *glnF*, aussi appelé *ntrA*, code le facteur σ nécessaire à la forte expression de *glnA*. Le déficit de GS risque donc de priver la cellule de glutamine, même lorsque du glutamate et de l’ammonium sont disponibles.

**On attend un phénotype d’auxotrophie pour la glutamine.** On vérifierait une croissance dépendante de l’apport de glutamine en comparant deux milieux autrement identiques avec et sans cet apport. La seule activité mesurée dans l’extrait estime le défaut de synthèse.

### Q15

> [!INDICATION]
> Utilisez le sauvage pour définir la réponse au milieu. Comparez à milieu égal avant de donner un rôle positif ou négatif à chaque protéine.

> [!INDICATION]
> Pour chaque double mutant, demandez-vous quel phénotype simple est masqué, conservé ou atténué. Cherchez ensuite où les deux facteurs nécessaires à la transcription agissent.

#### Solution

Le tableau III donne l’activité GS comme indicateur de la transcription à partir du promoteur de *glnA*. La souche sauvage exprime fortement la GS en Ggln (1 365), moins en GN (200) et en GNgln (154), et faiblement en LBgln (40).

| Gène inactivé | Comparaison en milieu identique | Rôle déduit |
|---|---|---|
| *glnG* (*ntrC*) | En Ggln, 70 au lieu de 1 365. | NRI est nécessaire à l’induction. |
| *glnF* (*ntrA*) | En GNgln, moins de 10 au lieu de 154. | GpntrA contribue à l’expression de *glnA*, comme le confirme le tableau II. |
| *glnB* | En GNgln, 540 au lieu de 154. La forte expression en Ggln est conservée. | PII participe au frein en milieu riche. |
| *glnD* | En Ggln, 337 au lieu de 1 365. En LBgln, les activités sont voisines (36 et 40). | GlnD favorise la pleine induction lors de la limitation. |
| *glnL* | En GN, 570 au lieu de 200. En Ggln, l’induction reste forte (1 382 contre 1 365). | NRII aide à la répression en GN. Une voie d’activation de NRI indépendante de NRII peut expliquer l’induction conservée en Ggln. |

Les comparaisons avec les doubles mutants précisent l’ordre des dépendances.

- **Δ*glnB* Δ*glnG* et Δ*glnB* Δ*glnF*.** Le signal reste faible. En GNgln, il vaut 52 chez le premier et moins de 10 chez le second, alors que Δ*glnB* seul atteint 540. NRI et gpntrA sont donc requis pour exprimer le phénotype déréprimé.
- **Δ*glnL* Δ*glnB*.** En GLBgln, le double mutant donne 46 contre 371 pour Δ*glnB*. La dérépression qui suit la perte de PII dans ce milieu dépend donc de NRII. En Ggln, les deux souches restent fortement exprimées.
- **Δ*glnL* Δ*glnD* et Δ*glnB* Δ*glnD*.** En Ggln, l’induction faible de Δ*glnD* (337) est restaurée par la perte de NRII (1 583), et partiellement par la perte de PII (590). De plus, en LBgln, Δ*glnB* Δ*glnD* remonte à 410 contre 36 pour Δ*glnD*. L’effet du défaut de GlnD transite donc au moins en partie par PII et NRII.

**Ces relations d’épistasie et de suppression sont compatibles avec l’ordre GlnD → PII → NRII → NRI.** Au niveau du promoteur, NRI agit avec l’ARN polymérase associée à gpntrA. La génétique indique quelles fonctions dépendent les unes des autres. Les expériences de phosphorylation et d’interconversion préciseront le mécanisme du relais.

> [!PIEGE]
> La comparaison dépend du milieu. Le tableau donne des essais individuels. Les écarts marqués étayent le modèle, et les petits écarts de valeurs demanderaient des répétitions pour tester leur signification.

### Q16

> [!INDICATION]
> Que simplifie l’usage d’un mutant activateur constitutif ? Dans la figure 10, groupez les préincubations selon la présence ou l’absence de chaque nucléotide.

#### Solution

NRII2302 entraîne l’activation de *glnA* quelle que soit la disponibilité d’ammonium. On s’en sert pour mettre en évidence la réaction positive sur NRI en s’affranchissant du contrôle azoté habituel de NRII. La nomenclature de l’opéron attribue NRII à *glnL* et NRI à *glnG*. L’allèle donnant NRII2302 concerne donc *glnL*.

Dans la figure 10, les séries ATP–CTP–GTP, ATP–GTP et ATP–CTP donnent un signal qui augmente avec la préincubation. Avec le seul ATP, un signal net se développe aussi. Avec CTP et GTP seuls ou sans nucléotide, le signal est beaucoup plus faible. Toutes les pistes reçoivent finalement les quatre nucléotides de transcription. Les faibles signaux dans les séries privées d’ATP à la préincubation sont compatibles avec une activation lorsque l’ATP est fourni au démarrage.

**Parmi les nucléotides étudiés, l’ATP suffit à assurer une bonne préactivation par NRII2302.** La figure met en évidence un besoin d’ATP lors de l’étape préparatoire et suggère de rechercher un transfert de son phosphoryle.

### Q17

> [!INDICATION]
> Comparez chaque bande d’autoradiographie à la quantité de protéine sur le gel coloré. Quelle est la différence entre un marquage au phosphate α et au phosphate γ ?

#### Solution

Le phosphate α est le plus proche de l’adénosine et γ est le phosphate terminal. La coloration au bleu de Coomassie (figure 11A) confirme la présence d’une quantité comparable de NRI dans les neuf pistes. L’autoradiographie (11B) révèle le devenir du marqueur.

- Dans la piste 1, en présence de NRII2302, la NRI incubée avec [α-³²P]ATP ne donne pas de signal radioactif.
- Dans les pistes 2 à 5, avec NRII2302 et [γ-³²P]ATP, le marquage à la position de NRI augmente au cours du temps.
- Dans les pistes 6 à 9, avec [γ-³²P]ATP sans NRII2302, le marqueur n’est pas détecté à la position de NRI.

**C’est le phosphoryle terminal de l’ATP qui marque NRI, et ce marquage dépend de NRII2302.** L’emploi du mutant constitutif favorise l’accumulation de la forme modifiée et facilite sa détection. La suite examinera comment la NRII sauvage transmet le phosphoryle.

### Q18

> [!INDICATION]
> Lisez d’abord les pistes où une seule protéine est présente. Dans les autres, demandez-vous simultanément où le signal apparaît et où il diminue.

> [!INDICATION]
> Cherchez les pistes contenant la même concentration de NRII que la piste 6. Repérez ce que la préincubation séparée permet de suivre après le mélange.

#### Solution

Le [γ-³²P]ATP permet de suivre le phosphoryle terminal qu’une kinase peut transférer. Dans les pistes 1 à 3 de la figure 12, une bande radioactive apparaît au niveau de NRII incubée seule. Son intensité augmente lorsque la quantité de NRII déposée augmente. NRII a donc une activité d’autophosphorylation.

Dans la piste 4, NRI seule avec l’ATP marqué reste sans bande radioactive. Dans la piste 5, en présence de NRII, la bande de NRI devient très intense aux deux durées et celle de NRII est moins marquée que dans la piste 3, à concentration égale de NRII. Le marquage de NRI dépend de NRII.

Dans la piste 6, les deux protéines ont d’abord été incubées séparément avec l’ATP marqué. Après mélange, NRI acquiert le marqueur et le marquage de NRII est plus faible que dans la piste 2, qui contenait 58 nM de NRII sans NRI. **Le scénario le plus simple est une autophosphorylation de NRII suivie d’un transfert de NRII vers NRI.** Comme le mélange de la piste 6 contient encore de l’ATP, une expérience avec NRII préphosphorylée et débarrassée du donneur libre doit confirmer le transfert direct. C’est l’objet de la figure 13.

### Q19

> [!INDICATION]
> Après la séparation des fractions protéique et non protéique, repérez quelle molécule porte le seul marqueur disponible. Faites les comparaisons EDTA/MgCl₂ à temps égal.

> [!INDICATION]
> Dans les pistes avec ADP, distinguez le devenir du signal visible sur le gel de celui que l’on pourrait rechercher dans la fraction soluble. Repérez enfin l’atome qui porte le phosphoryle sur chacun des deux acides aminés.

#### Solution

Dans les pistes 8 à 10 de la figure 13, la NRII préphosphorylée est incubée avec de l’ADP et de l’EDTA. Le signal sur NRII est encore visible et diminue modérément. Avec ADP et MgCl₂, aux pistes 11 à 13, la perte du signal est plus nette au cours du temps. Une explication est que la réaction d’autophosphorylation est réversible en présence d’ADP, surtout quand le magnésium est disponible. L’ADP recevrait alors le phosphoryle pour reformer de l’ATP. Pour tester cette interprétation, il faudrait détecter le produit radioactif dans la fraction non protéique. La figure montre directement la diminution du phosphate lié à la protéine.

À la piste 1, seule NRII porte le marqueur après séparation de l’ATP libre. On ajoute ensuite NRI. Avec l’EDTA, le signal sur NRI n’apparaît nettement que tardivement. Avec MgCl₂, il apparaît tôt et augmente en parallèle avec la baisse du signal de NRII. La présence d’un marqueur sur NRI alors que le donneur libre a été retiré établit le **transfert du phosphoryle de NRII à NRI**. La chélation par l’EDTA et la stimulation par Mg²⁺ soulignent le rôle du magnésium dans ce transfert.

L’analyse chimique identifie une τ-phosphohistidine dans NRII. Son phosphate est porté par un azote de l’imidazole. L’acidification favorise l’hydrolyse de cette liaison phosphoramidate P–N, d’où la perte du marquage à pH inférieur ou égal à 3. Les phosphorylations de sérine, de thréonine et de tyrosine portent sur un oxygène. La phosphorylation d’une histidine est caractéristique des histidine kinases bactériennes. Sur NRI, l’aspartate phosphorylé porte un acylphosphate.

Le schéma des transferts, dans le sens activateur, est le suivant.

$$
\text{NRII-His}+\mathrm{ATP}
\longrightarrow \text{NRII-His-P}+\mathrm{ADP}
$$

$$
\text{NRII-His-P}+\text{NRI-Asp}
\longrightarrow \text{NRII-His}+\text{NRI-Asp-P}
$$

**NRII et NRI forment un système à deux composants, une histidine kinase et un régulateur de réponse.** EnvZ/OmpR régule notamment l’expression de porines en fonction de l’osmolarité. PhoR/PhoB intervient dans la réponse à la limitation en phosphate.

### Q20

> [!INDICATION]
> Traitez d’abord le site isolé. Pour interpréter les deux sites adjacents, utilisez la courbe théorique d’indépendance comme référence.

#### Solution

Dans la figure 14a, les points correspondant à NRI phosphorylée et à NRI non phosphorylée se superposent pratiquement. Les deux états de NRI ont une affinité apparente comparable pour le site 1 isolé.

Dans la figure 14b, deux sites indépendants donneraient déjà davantage de fragments d’ADN liés à une même concentration de NRI que le site 1 seul, puisqu’il suffit qu’un des deux sites soit occupé pour qu’un fragment soit lié. Cet effet est pris en compte par la courbe théorique B. La courbe expérimentale C est encore plus à gauche. La présence de l’un des sites favorise donc la fixation sur son voisin, ce qui révèle une **coopérativité positive**.

Dans la figure 14c, la courbe obtenue avec NRI phosphorylée et les deux sites est encore décalée vers les faibles concentrations. La phosphorylation renforce donc surtout la fixation coopérative aux sites 1 et 2 adjacents. Elle peut favoriser les interactions entre protéines NRI. Le promoteur peut ainsi répondre à de faibles concentrations de NRI phosphorylée, même quand l’affinité apparente pour le site isolé varie peu.

## C. Les fractions PI et PII

**Rappel de cours.** Une purification suit une activité de fraction en fraction. Une coélution répétée indique que deux activités restent associées. Pour comprendre une expérience de préincubation, il faut distinguer les molécules présentes pendant la préparation de celles ajoutées au moment de l’essai. La chromatographie d’exclusion classe les espèces selon leur taille hydrodynamique sous forme native.

### Q21

> [!INDICATION]
> Pour chaque sens de conversion, choisissez la forme de GS qui doit être présente au départ. Cherchez un signal direct que l’on peut suivre durant la réaction.

#### Solution

On veut comparer les fractions au moyen de deux essais complémentaires.

| Activité recherchée | Substrat de l’essai | Observation |
|---|---|---|
| ATase, adénylylation | GSs et ATP marqué sur sa partie adénosine | Acquisition de la marque par la GS. |
| ATdase, désadénylylation | GSi ayant déjà reçu un adénylyle marqué | Perte de marque de la GS ou apparition de marque dans les produits libérés. |

On réalise ces mesures en présence de chaque fraction et pour un témoin sans fraction. Dans chaque série, on garde les mêmes cofacteurs et on peut, au besoin, apporter une même quantité de PII sous la forme qui favorise la réaction mesurée. Le retour ou la perte d’une activité typique de la GSs donne une lecture fonctionnelle complémentaire, à conditions de mesure identiques.

Filtration sur gel, chromatographie et électrophorèse donnent toutes des fractions dans lesquelles les deux activités restent associées. **PI contient l’ATase et l’ATdase.** Les résultats sont compatibles avec une enzyme bifonctionnelle, GlnE, ou, sur la seule base des séparations, avec deux protéines en association stable. PII est une fraction distincte, qui règle les activités de PI.

### Q22

> [!INDICATION]
> Repérez ce que tous les mélanges reçoivent à la fin. Cherchez quelles molécules doivent déjà être ensemble pendant la préincubation pour voir un changement important.

#### Solution

Le tableau IV compare des assemblages préincubés 0 ou 60 min puis ajoutés au mélange d’essai contenant PI et PII. Tous les mélanges peuvent donc présenter une activité basale au moment de la mesure. Les lignes contenant PI et PII pendant la préincubation se distinguent. L’activité passe de 3,4 à 18,7 pmol·min⁻¹ sans GS dans la préincubation, et de 3,5 à 18,7 pmol·min⁻¹ avec GS. Les autres conditions restent autour de 3 à 4 pmol·min⁻¹.

**La stimulation d’environ cinq fois se prépare par l’association de PI et PII, avant qu’une GS soit disponible pour subir la désadénylylation.** Ces essais désignent une étape qui implique les fractions protéiques elles-mêmes. La figure 15 étudie laquelle acquiert un nouveau pouvoir régulateur.

### Q23

> [!INDICATION]
> Interprétez « quantité ajoutée » en faisant l’inventaire de ce que le prélèvement contient déjà.

> [!INDICATION]
> Dans A et B, trouvez si la préincubation modifie le gain par quantité ajoutée ou le signal de départ. Lisez l’intersection négative comme une extrapolation.

#### Solution

Lorsque l’abscisse vaut zéro, on teste encore les 7,5 µg de PI et les 1,75 µg de PII du prélèvement. Leur activité de départ donne une ordonnée à l’origine positive pour les séries « avant incubation ».

- **Figure 15A, ajout de PI fraîche.** Après préincubation, une même quantité supplémentaire de PI donne un gain supérieur d’activité ATdase. L’extrapolation des deux droites à la même abscisse négative correspondrait à l’annulation de la quantité totale de PI, en tenant compte des 7,5 µg déjà présents. L’ensemble de la PI, y compris celle ajoutée après coup, bénéficie donc de la stimulation.
- **Figure 15B, ajout de PII fraîche.** Les pentes sont voisines. Chaque quantité supplémentaire de PII donne le même gain dans les deux séries. Le décalage entre les droites est déjà présent avant l’ajout de PII fraîche. Il s’explique par une PII préincubée plus efficace pour stimuler l’ATdase.

Le tableau IV avait déjà montré qu’il faut les deux fractions pendant la préincubation, même en l’absence de GS. La figure 15 est cohérente avec **l’apparition d’un état de PII qui stimule la désadénylylation de la GS par PI**. Une modification limitée à la PI déjà préincubée expliquerait difficilement le gain d’activité de la PI fraîche dans la partie A.

### Q24

> [!INDICATION]
> Q24 renvoie à la figure 16, celle dont l’insert montre une activité maximale. Identifiez la grandeur qui varie avec le temps et celle que compare l’insert.

> [!INDICATION]
> Suivez le ¹⁴C et le ³²P à partir de l’UTP. Rapprochez aussi l’effet de la phosphodiestérase de ce que vous aviez appris en Q7–Q8.

#### Solution

La figure 16 compare des durées de préincubation avec une quantité fixe de PI et différentes quantités de PII. Pour chaque quantité de PII, l’activité ATdase accessible augmente au cours du temps jusqu’à tendre vers un plateau. L’insert reporte la hauteur du plateau en fonction de la quantité initiale de PII. Dans la gamme de la figure, la relation est approximativement linéaire. En appelant $A_{\infty}$ l’activité au plateau et $A_0$ le niveau basal, on peut écrire

$$
A_{\infty}-A_0\propto m_{\mathrm{PII}}
$$

Ce comportement est compatible avec la conversion progressive de PII en un activateur. La quantité initiale de PII limite la quantité d’activateur qui peut s’accumuler. La mesure au plateau renseigne sur l’activité ATdase accessible à la fin de cette conversion.

Le texte indique qu’un mélange préparé au dernier moment stimule l’ATase d’environ un facteur trois. Après préincubation avec ATP, UTP et α-cétoglutarate, cette stimulation baisse de plus de moitié alors que l’activité ATdase a augmenté. La forme isolée après conversion porte le ¹⁴C de l’UTP, donc un fragment contenant le nucléoside uridine. Elle ne retient pas le phosphate γ marqué. La conversion inverse par la phosphodiestérase appuie l’hypothèse de la fixation d’un **groupement UMP** par une liaison clivable.

- **PII-AT** correspond à PII non uridylylée. Elle stimule l’ATase de PI, qui adényle la GS.
- **PII-DA** correspond à PII uridylylée. Elle stimule l’ATdase de PI, qui désadényle la GS.

La glutamine réduit fortement l’accumulation de PII-DA. Elle favorise ainsi indirectement le maintien de la GS à l’état adénylylé. La préincubation met en évidence un changement d’état de PII qui suffit à expliquer la stimulation observée sur des ajouts de PI fraîche. Les fractions utilisées à ce stade peuvent contenir plusieurs protéines. L’expérience ultérieure avec GlnD purifiée précise l’origine de l’activité qui convertit PII.

> [!PIEGE]
> Les courbes principales sont des suivis en fonction du temps. Le plateau représente ici l’activité que le mélange atteint après préincubation. Une courbe de Michaelis–Menten comparerait des vitesses initiales à différentes concentrations de substrat.

### Q25

> [!INDICATION]
> Pour chaque mécanisme déjà rencontré, identifiez ce qu’il change dans la cellule. Pensez au délai nécessaire pour modifier une enzyme présente ou pour en produire de nouvelles.

#### Solution

La cellule dispose de trois réglages.

1. **Rétro-inhibition par les métabolites.** Des produits des branches azotées exercent une inhibition cumulative sur la GS sensible. Ce réglage peut répondre rapidement à l’accumulation d’un groupe de métabolites.
2. **Interconversion de la GS.** L’adénylylation par PI abaisse l’activité de la GS. La désadénylylation la rétablit. Les états interconvertibles de PII, réglés par GlnD en réponse à la disponibilité relative de glutamine et d’α-cétoglutarate, orientent PI dans le sens approprié.
3. **Transcription de *glnA*.** La transcription à partir de *glnAp2* est activée par NRI phosphorylée et l’holoenzyme associée à σ⁵⁴. Le relais NRII/NRI est aussi relié à l’état de PII, ce qui accorde la synthèse de GS avec le réglage de son activité.

**La réponse combine une modulation rapide de l’enzyme existante et un ajustement plus durable de la capacité de synthèse de glutamine.** La bactérie peut maintenir une forte capacité quand l’ammonium est rare puis limiter sa consommation d’ATP quand les besoins en azote sont couverts. Les concentrations de glutamine et d’α-cétoglutarate l’informent de l’équilibre entre azote organique et squelettes carbonés.

### Q26

> [!INDICATION]
> Comparez la direction de chaque courbe juste avant et juste après l’ajout de PII. Recherchez les mêmes changements dans les bandes de transcription correspondantes.

#### Solution

Avant l’ajout de PII, la modification de NRI augmente dans les deux systèmes. Avec la NRII sauvage (figure 17A), la quantité de NRI modifiée décroît après l’ajout de PII à 3 min. Avec NRII2302 (17B), elle continue d’augmenter. L’ajout de PII modifie donc le bilan de phosphorylation en présence de NRII sauvage. NRII2302 reste capable d’accumuler la forme modifiée dans ces conditions.

Dans la figure 17C, le transcrit spécifique de *glnA* est le plus visible aux instants où la modification de NRI est élevée, puis devient faible après l’ajout de PII. En 17D, la bande spécifique reste présente et s’intensifie dans la série avec NRII2302. Les pistes témoins, sans NRI ni la forme de NRII utilisée dans la série, servent à repérer le signal qui dépend du système régulateur.

**PII favorise la perte de NRI phosphorylée par l’intermédiaire de NRII et diminue ainsi la transcription de *glnA*.** Le modèle attribue à NRII une activité de déphosphorylation favorisée par PII. Une inhibition de la phosphorylation peut aussi contribuer à la baisse du signal. La figure mesure le bilan des deux processus. Elle montre que le frein exercé par PII sur la forme sauvage est contourné par NRII2302, ce qui éclaire l’expression constitutive associée à cet allèle.

### Q27

> [!INDICATION]
> En figure 18, encadrez le sommet du pic de PII par les étalons voisins. En figure 19, comptez les résidus à partir de la méthionine jusqu’au dernier codon traduit.

> [!INDICATION]
> Comparez la grandeur mesurée en conditions natives à des multiples entiers de la masse mesurée par spectrométrie.

#### Solution

En exclusion, les plus grosses espèces accèdent à une moindre fraction des pores du gel et sortent plus tôt. Le maximum observé pour PII se trouve vers 84–85 mL, dans la zone des étalons 50 et 40 kDa et près du second. La masse native apparente est donc de l’ordre de 40 kDa. Elle dépend du rayon hydrodynamique de PII et de sa comparaison avec les protéines étalons.

Dans la figure 19, le cadre codant commence par l’ATG de la méthionine 1. Le dernier résidu numéroté est la proline 103, suivie du stop TGA. La masse d’un résidu est estimée à 110 Da dans l’annexe. La masse d’une chaîne polypeptidique vaut donc approximativement

$$
M_{\text{chaîne}}\simeq n\,m_{\text{résidu}}
$$

$$
M_{\text{chaîne}}\simeq 103\times110\ \mathrm{Da}
$$

$$
M_{\text{chaîne}}\simeq 11{,}3\ \mathrm{kDa}
$$

La spectrométrie donne 12,435 kDa, un ordre de grandeur compatible avec celui d’une chaîne. Le calcul à 110 Da par résidu est une estimation à partir de la longueur, et l’origine de l’écart avec la valeur mesurée n’est pas documentée. En prenant cette valeur mesurée $M_{\mathrm{mes}}$ comme masse d’un protomère, les masses candidates sont

$$
3M_{\mathrm{mes}}\simeq 37{,}3\ \mathrm{kDa}
$$

$$
4M_{\mathrm{mes}}\simeq 49{,}7\ \mathrm{kDa}
$$

Le pic de PII est plus proche de l’étalon à 40 kDa que de celui à 50 kDa. **Un homotrimère est donc plausible.** L’expérience d’exclusion renseigne sur la taille du complexe intact et celle de la figure 20 apporte un argument supplémentaire sur le nombre de sous-unités.

### Q28

> [!INDICATION]
> Comptez les niveaux de migration visibles sur l’ensemble du gel. Dans le modèle d’une modification par sous-unité, combien de niveaux attend-on si les modifications disparaissent une par une ?

#### Solution

La première piste montre la forme PII-DA initiale. La dernière montre la forme PII-AT finale. En cours de conversion, notamment à la piste 4, quatre bandes sont visibles simultanément. Deux mobilités intermédiaires apparaissent puis disparaissent. Le gel est natif et les quatre formes correspondent donc à des états de la protéine assemblée.

Une explication est qu’un même trimère peut porter trois, deux, un ou zéro UMP. La PII-DA initiale est alors la forme triplement uridylylée. L’élimination progressive d’un groupement sur chaque sous-unité donne les deux intermédiaires puis la PII-AT non modifiée. La fixation d’UMP change la masse et la charge du complexe, qui contribuent ensemble à sa mobilité. **Ce modèle à trois sous-unités et un site modifiable par chaîne concorde avec la masse native estimée en Q27.**

### Q29

> [!INDICATION]
> Dans la partie A, regardez le sens de variation du signal après chacun des deux ajouts. Dans la partie B, identifiez la forme de PII qui reproduit la baisse observée en figure 17A.

#### Solution

En figure 21A, en présence de GlnD et des substrats nucléotidiques, la quantité de PII-DA augmente à partir de PII-AT. Après l’ajout de glutamine, le signal décroît. L’accumulation nette est donc remplacée par une perte nette de PII-DA. L’ajout d’α-cétoglutarate, alors que la glutamine est toujours présente, rétablit une accumulation. **Les deux métabolites orientent en sens opposé le bilan de l’interconversion de PII dans le système contenant GlnD.**

En figure 21B, la quantité de NRI phosphorylée croît avant l’ajout de PII. À partir de 22 min, l’ajout de PII-AT provoque la baisse du signal, tandis que l’ajout de PII-DA laisse le signal proche du plateau. L’utilisation des deux formes purifiées révèle la nature de l’espèce qui reproduit la figure 17A. **La PII non uridylylée (PII-AT) favorise la baisse de NRI phosphorylée en présence de NRII sauvage.** Dans la figure 17B, NRII2302 échappe à cet effet.

Quand l’azote assimilé abonde, la glutamine s’accumule et le système favorise PII-AT. Cette forme oriente PI vers l’adénylylation de la GS et NRII vers la diminution de NRI phosphorylée. La GS devient moins active et sa synthèse est réduite. En carence, le rapport glutamine/α-cétoglutarate baisse, PII-DA s’accumule et la voie GS–GOGAT est favorisée. Le signal provient ainsi du produit de la GS et d’un squelette carboné consommé par la voie d’assimilation qu’elle alimente.

## D. Récapitulation

### Q30

> [!INDICATION]
> Faites deux colonnes, azote limitant et azote abondant. Partez des concentrations relatives de glutamine et d’α-cétoglutarate et descendez jusqu’aux deux états de PII.

> [!INDICATION]
> À partir de PII, tracez une branche vers la GS déjà produite et une branche vers le promoteur. Ajoutez la rétro-inhibition, puis vérifiez le sens des flèches avec les figures 21 et 22.

#### Solution

La glutamine renseigne sur l’azote organique disponible. L’α-cétoglutarate, issu du métabolisme du carbone et consommé dans la réaction GOGAT, renseigne sur les squelettes carbonés susceptibles d’être aminés. GlnD règle le passage entre les formes de PII en fonction de la disponibilité relative de ces signaux.

```text
AZOTE LIMITANT
  glutamine basse et α-cétoglutarate relativement abondant
    → GlnD favorise l’uridylylation de PII (PII-DA)
       ├─ PI/GlnE agit en ATdase → GS désadénylylée, plus active
       └─ le frein de PII-AT sur le relais NRII/NRI est levé
          → NRII phosphoryle NRI
          → NRI-P, fixée aux sites en amont, active la transcription
            avec l’ARN polymérase porteuse de σ⁵⁴ (gpntrA)
          → glnAp2 induit → davantage de GS, de NRII et de NRI
    → la voie GS–GOGAT incorpore efficacement l’ammonium

AZOTE ABONDANT
  glutamine élevée par rapport à l’α-cétoglutarate
    → GlnD favorise la forme non uridylylée de PII (PII-AT)
       ├─ PI/GlnE agit en ATase → GS adénylylée, moins active
       └─ NRII favorise la déphosphorylation de NRI
          → baisse de la forme activatrice NRI-P
          → glnAp2 peu induit → moins de GS produite
    → accumulation des métabolites azotés → rétro-inhibition de la GS sensible
    → la GDH assure la majeure partie de l’assimilation de l’ammonium
```

Le promoteur inductible *glnAp2* dirige la transcription des trois gènes *glnA* (GS), *glnL* (NRII) et *glnG* (NRI). La figure 22 prévoit aussi une expression basale sous le contrôle de *glnAp1* pour *glnA* et de *glnLp* pour *glnL* et *glnG*. Les protéines du relais peuvent donc être présentes avant l’induction. L’activité résiduelle de la GS en milieu riche contribue à fournir la glutamine nécessaire aux biosynthèses. **Les mêmes signaux métaboliques ajustent la production de GS et l’état des molécules de GS déjà présentes.**

## Bilan

Pour suivre le circuit, retenir trois porteurs et leurs modifications. La GS porte éventuellement un groupement AMP, PII un groupement UMP et NRI un phosphoryle. Suivre l’atome marqué permet de reconnaître la modification, tandis qu’ajouter ou retirer une protéine permet de tester si elle est nécessaire. Pour lire un gel, identifier d’abord le témoin comparable, puis confronter le signal à celui de la bande attendue. Pour interpréter une épistasie, comparer les mutants à milieu égal et vérifier par une expérience biochimique l’ordre suggéré par les phénotypes. Ces méthodes permettent de reconstruire un réseau de régulation à partir d’expériences qui ne mesurent chacune qu’une étape.
