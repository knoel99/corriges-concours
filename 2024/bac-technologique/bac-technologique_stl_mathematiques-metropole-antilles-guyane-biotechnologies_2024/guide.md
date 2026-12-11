# Bac technologique STL — Mathématiques — Métropole — Antilles-Guyane Biotechnologies 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · DeepSeek V4.1 Flash via Fireworks Nexus High standard

## Présentation du sujet

Épreuve de spécialité du baccalauréat technologique STL, option **Biochimie, Biologie et Biotechnologies**, session 2024 (jeudi 20 juin, **3 h**, calculatrice autorisée). Un scénario unique porte tout le sujet : le service R&D d'une entreprise pharmaceutique veut savoir s'il vaut mieux **rééquilibrer le microbiote cutané** que **détruire *Cutibacterium acnes*** pour traiter l'acné. Toutes les questions servent ce fil : d'abord montrer que le traitement actuel s'essouffle (résistances à l'érythromycine), puis caractériser le déséquilibre du microbiote à une échelle nouvelle (les phylotypes), enfin démontrer pourquoi ce déséquilibre aggrave l'inflammation.

**Découpage et notions mobilisées** — deux parties, **vingt questions** (Q1–Q20), barème par compétences (C1 analyser 3 pts, C2 calculer 2 pts, C3 interpréter 4 pts, C4 argumenter 5 pts, C5 synthèse 5 pts, C6 communiquer 1 pt) :

- **Partie I — Questionnement scientifique et technologique (Q1–Q19)**, elle-même en quatre étapes : 1. milieu de culture SLM et antibiogramme (Q1–Q5) ; 2. cible de l'antibiotique et mécanisme de résistance (Q6–Q7) ; 3. microbiote, phylotypes et dysbiose (Q8–Q12) ; 4. inflammation, TLR, interleukines et dosage ELISA (Q13–Q18) ; bilan (Q19) ;
- **Partie II — Question de synthèse (Q20)** : liens entre dysbiose et pathologie et stratégies thérapeutiques, à partir du document 8 (microbiote intestinal et transplantation de microbiote fécal, microbiote vaginal).

**Difficulté et gestion du temps** : 3 h pour 20 questions, soit environ 9 minutes par question — le rythme est confortable, mais la partie I descend en profondeur progressive (chaque étape réutilise les précédentes : ne pas bâcler Q1, Q3 et Q5, qui fondent Q11 et Q19). Les deux questions de calcul (Q2, Q17) sont des points faciles à ne pas manquer ; les questions « argumenter » (Q11, Q18, Q19) et la synthèse (Q20) portent les points les plus lourds (C4 et C5 : 10 points à eux deux) — leur réserver du temps de rédaction. **Questions abordables à ne pas laisser passer** : Q1, Q2, Q3, Q6, Q9, Q10, Q13, Q16.

**Limite de la source** : le sujet a été extrait en texte ; les documents 4 (électronographie annotée), 5 (graphiques métagénomiques), 6 (étapes du bouton d'acné), 7 (courbe d'étalonnage ELISA) et les représentations schématiques de la Q16 sont des **images**. Pour ces questions, les indications donnent la méthode et la solution s'appuie sur ce qui reste déductible des textes du sujet et des résultats publiés des articles cités (Rozas 2021, Dréno 2020) ; les lectures dont la valeur exacte dépend de l'image sont signalées.

## Partie I — Questionnement scientifique et technologique

Les trois premières étapes suivent la démarche du service R&D : faire pousser la bactérie, tester son antibiorésistance, comprendre la résistance au niveau moléculaire. **Rappel de cours** : une bactérie ne se multiplie dans un milieu de culture que si celui-ci fournit ses nutriments (sources de carbone, d'azote, d'énergie) et ses conditions physico-chimiques optimales (pH, température, oxygénation) ; un **antibiogramme** compare la zone d'inhibition mesurée autour d'un disque d'antibiotique à des **concentrations critiques** officielles — si le diamètre mesuré est inférieur au diamètre critique inférieur $d$, la souche est **résistante**, s'il est supérieur au diamètre critique supérieur $D$, elle est **sensible**. Un test n'a de valeur que validé par un **contrôle** : une souche de référence de statut connu, traitée dans les mêmes conditions, doit répondre conformément à son statut.

### 1. Mise en évidence de l'apparition d'une résistance à l'érythromycine

#### 1.1. Élaboration d'un milieu de culture pour la réalisation de l'antibiogramme

### Q1
> [!INDICATION]
> Relire la description de *C. acnes* (saprophyte, substrats, produits, pH et température optimaux) et vérifier, ingrédient par ingrédient, que le milieu SLM y répond.

> [!INDICATION]
> Classer les ingrédients du document 1 en trois familles : sources de carbone et d'énergie, apports généraux (azote, vitamines, sels), agents de condition (gélifiant, réducteur, émulsifiant) — puis conclure sur pH et température d'incubation.

#### Solution

Un milieu permet la culture d'une bactérie s'il réunit **les nutriments** qu'elle sait utiliser et **les conditions physico-chimiques** de sa croissance. Le document 1 montre que le milieu SLM remplit ces deux exigences pour *C. acnes*.

**Nutriments.** *C. acnes* est un saprophyte qui dégrade de la matière organique riche en **lipides** et en **glucose**. Le milieu SLM contient précisément ces deux sources de carbone et d'énergie : 50 g·L⁻¹ de lipides et 5 g·L⁻¹ de glucose. Le Tween 80 (15 g·L⁻¹) émulsionne les lipides et les rend accessibles aux enzymes bactériennes. Les autres ingrédients couvrent les besoins généraux : peptone (10 g·L⁻¹), extraits de viande et de levure (10 et 3 g·L⁻¹) apportent acides aminés, vitamines et sels minéraux ; l'amidon soluble (1 g·L⁻¹) et l'acétate de sodium (3 g·L⁻¹) sont des nutriments complémentaires ; le chlorure de sodium (5 g·L⁻¹) assure la pression osmotique ; le chlorhydrate de cystéine (0,5 g·L⁻¹) est un agent réducteur qui abaisse le potentiel d'oxydoréduction, ce qui convient à cette bactérie vivant dans les profondeurs du follicule, pauvres en oxygène. L'agar (12 g·L⁻¹), non métabolisable, sert uniquement de gélifiant pour obtenir un milieu solide sur lequel les colonies sont dénombrables et séparées.

**Conditions physico-chimiques.** Le pH final du milieu est de 6,8 (± 0,2), donc compris dans l'intervalle de pH optimal 6,0–7,0 donné par l'énoncé. Le milieu sera incubé à 37 °C (document 1), valeur de l'intervalle de température optimale 30–37 °C.

Le milieu SLM reproduit donc les conditions nutritionnelles du sébum (d'où son nom *Sebum-Like Medium*) et réunit l'ensemble des exigences de croissance de *C. acnes* : **il peut permettre sa culture.**

> [!METHODE]
> « Montrer en quoi un milieu permet la culture » = deux volets obligatoires, nutriments et conditions physiques, chacun appuyé sur un chiffre du document (composition et pH côté milieu, optima et incubation côté bactérie). Une réponse qui cite les ingrédients sans les relier aux exigences de la bactérie ne gagne pas les points.

### Q2
> [!INDICATION]
> Le protocole du document 1 donne la masse à peser pour un litre. La masse demandée est proportionnelle au volume : combien de fois 150 mL tient-il dans 1 L ?

#### Solution

La préparation du document 1 indique de peser **114,5 g de milieu complet déshydraté pour 1 L d'eau**. La masse à peser est proportionnelle au volume préparé :

$$m = 114{,}5 \times \frac{150}{1000}$$

$$\boxed{m = 17{,}175\ \text{g} \approx 17{,}2\ \text{g}}$$

(On vérifie au passage que la somme des ingrédients du tableau, 10 + 10 + 3 + 1 + 5 + 50 + 5 + 0,5 + 3 + 15 + 12, vaut bien 114,5 g·L⁻¹ : le milieu est dit « complet », sans apport extérieur.)

> [!PIEGE]
> Les ingrédients sont donnés **pour un litre** et la question demande 150 **mL** : la conversion 150 mL = 0,150 L (facteur 0,15, pas 1,5) est le seul vrai danger de cette question. Donner la valeur avec une unité (g) et un nombre de chiffres significatifs cohérent (3).

### Q3
> [!INDICATION]
> Deux milieux, deux résultats : décrire d'abord ce qu'on observe sur chacun, avant d'interpréter.

> [!INDICATION]
> Relier chaque résultat aux exigences de croissance établies en Q1 : que manque le milieu ordinaire pour cette bactérie ?

#### Solution

Le document 1 donne le résultat de la mise en culture de la même souche de *C. acnes* sur deux milieux incubés dans les mêmes conditions (37 °C, 72 h) :

- **milieu ordinaire : absence de colonie** ;
- **milieu SLM : présence de colonies**.

L'absence de croissance sur milieu ordinaire montre que ce milieu ne convient pas à *C. acnes* : il ne lui fournit pas les nutriments particuliers qu'elle sait exploiter, en premier lieu les lipides abondants du sébum. La présence de colonies sur milieu SLM montre au contraire que celui-ci réunit toutes les exigences nutritionnelles et physiques de la bactérie (Q1) : la culture y réussit.

**Conclusion** : le milieu SLM, qui mime la composition du sébum, est **nécessaire et suffisant** à la culture de *C. acnes* ; la comparaison des deux milieux valide la spécificité de ce milieu pour cette bactérie et garantit que l'antibiogramme sera réalisé sur un milieu où la souche se développe effectivement.

> [!METHODE]
> Toute interprétation de résultats de culture suit le même triptyque : **décrire** (absence/présence de colonies), **expliquer** (relier aux exigences de la bactérie), **conclure** (ce que la comparaison valide pour la suite). Un résultat négatif (« absence de colonie ») est une information à exploiter, pas un oubli.

#### 1.2. Étude de la sensibilité à l'érythromycine de deux souches de C. acnes

### Q4
> [!INDICATION]
> « Vérifier la validité » demande de contrôler la démarche, pas la souche d'essai : que doit donner le témoin pour que le test soit recevable ?

> [!INDICATION]
> Vérifier aussi que rien ne différencie témoin et essai hormis la souche (milieu, ensemencement, disque, incubation), et que le milieu permet bien la croissance (Q3).

#### Solution

Un test de sensibilité n'est interprétable que si sa **procédure est validée par un contrôle**. Ici, le document 2 fournit les garanties suivantes :

1. **Conditions identiques pour les deux essais** : les deux milieux SLM (milieu qui convient à la bactérie, cf. Q3) ont été ensemencés en parallèle avec la même technique d'ensemencement en surface, et incubés dans les mêmes conditions (72 h à 37 °C) ; le même disque d'érythromycine est déposé dans les deux cas.
2. **Un contrôle positif conforme** : le milieu témoin reçoit la souche de référence ATCC 6919, connue pour être **sensible** à l'érythromycine. La zone d'inhibition mesurée autour de son disque vaut 26 mm, valeur supérieure au diamètre correspondant à la concentration critique supérieure, $D_{\text{érythromycine}} = 16$ mm. Le témoin se comporte comme attendu pour une souche sensible : la technique (ensemencement, dépôt du disque, incubation, lecture) est donc **valide**.
3. **Milieu et temps d'incubation adaptés** : le milieu SLM permet la croissance (Q3) et 72 h à 37 °C couvrent la croissance lente de la bactérie, donc la diffusion effective de l'antibiotique a pu s'observer.

La procédure opératoire est **valide** : le contrôle répond comme une souche sensible doit répondre, et les conditions expérimentales n'introduisent aucune différence entre témoin et essai autre que la souche testée.

> [!METHODE]
> Dans tout contrôle de validité, chercher trois choses : un **témoin de statut connu** qui répond conformément à son statut, des **conditions strictement identiques** entre les essais comparés, et des **conditions de culture adaptées** à l'organisme testé. C'est un réflexe valable pour tout contrôle expérimental, pas seulement l'antibiogramme.

### Q5
> [!INDICATION]
> Il n'y a qu'une donnée chiffrée pour l'essai (7 mm) et deux seuils donnés en bas du document 2 : les trois valeurs se comparent.

> [!INDICATION]
> Situer 7 mm par rapport à $d$ et $D$, puis traduire en « sensible / intermédiaire / résistant ». Que signifient les « colonies jointives » dessinées près du disque ?

#### Solution

Pour la souche d'essai, isolée d'un patient atteint d'acné, le diamètre d'inhibition mesuré vaut 7 mm. On le compare aux deux concentrations critiques données :

$$7 < d_{\text{érythromycine}} = 12\ \text{mm} < D_{\text{érythromycine}} = 16\ \text{mm}$$

Le diamètre mesuré est **inférieur au diamètre correspondant à la concentration critique inférieure** : la souche n'est inhibée qu'au voisinage immédiat du disque et des colonies se développent jusqu'à celui-ci (« colonies jointives » du document 2). La souche d'essai est donc **résistante à l'érythromycine**, alors que la souche de référence, testée dans les mêmes conditions, est sensible (26 mm).

**Conclusion** : ce résultat met en évidence l'apparition de souches de *C. acnes* **résistantes** à l'érythromycine parmi les souches cliniques, ce qui remet en cause l'efficacité du traitement antibiotique usuel de l'acné — première étape de la démarche du service R&D.

> [!PIEGE]
> Ne pas se contenter de dire « la zone est plus petite que celle du témoin » : la comparaison témoin/essai n'interprète pas elle-même le résultat, c'est la comparaison aux **concentrations critiques** ($d$ et $D$) qui porte le diagnostic. Le témoin sert à valider la technique (Q4), les seuils à classer la souche (Q5).

#### 1.3. Cible de l'érythromycine et mécanisme de résistance

### Q6
> [!INDICATION]
> Quelle fonction cellulaire se déroule dans le ribosome ? Nommer la fonction, pas seulement l'organelle.

#### Solution

D'après le document 3, les macrolides « se lient à la sous-unité 50 S du ribosome des microorganismes sensibles, ce qui bloque son activité de synthèse ». Le ribosome est l'organite moléculaire de la **traduction**, c'est-à-dire de la **synthèse des protéines** à partir de l'ARN messager.

$$\boxed{\text{La fonction métabolique bloquée est la synthèse des protéines (traduction).}}$$

L'érythromycine se fixe sur la sous-unité 50 S du ribosome bactérien et empêche l'élongation de la chaîne peptidique : la bactérie ne peut plus fabriquer ses protéines et ne peut plus se multiplier ni se maintenir.

> [!METHODE]
> La question demande une **fonction métabolique**, pas un organelle : « le ribosome » seul est une réponse incomplète. Toujours traduire la structure (ribosome 50 S) en fonction (synthèse des protéines).

### Q7
> [!INDICATION]
> Le tableau du document 3 donne, pour la famille des macrolides, deux mécanismes : lequel est qualifié de « génétique » ? Quelle molécule précise de la bactérie est alors modifiée ?

> [!INDICATION]
> Construire la chaîne complète : événement génétique → modification moléculaire de la cible → conséquence pour l'antibiotique → rôle de la pression de sélection du traitement.

#### Solution

Le document 3 classe, pour les macrolides, deux mécanismes de résistance : une **modification génétique entraînant une modification de la cible** de l'antibiotique, et la production d'une protéine d'efflux qui rejette l'antibiotique hors de la cellule. La résistance cherchée ici est d'origine **génétique**, donc le mécanisme à expliquer est le premier.

Le raisonnement complet est le suivant :

1. **Événement génétique** : une mutation spontanée d'un gène de *C. acnes* (ou l'acquisition d'un gène de résistance par transfert horizontal de matériel génétique entre bactéries, par plasmide ou transposon) modifie la séquence du gène codant la cible de l'érythromycine — l'ARN ribosomique de la sous-unité 50 S.
2. **Modification moléculaire de la cible** : la modification génétique entraîne une modification structurale du site de fixation de l'érythromycine sur le ribosome (par exemple par méthylation de l'ARNr 23 S).
3. **Conséquence phénotypique** : l'érythromycine ne se fixe plus sur sa cible ; la synthèse des protéines redevient fonctionnelle en présence de l'antibiotique.
4. **Sélection** : sous la pression de sélection exercée par les traitements prolongés à l'érythromycine (traitement de longue durée évoqué dans le contexte du sujet), seules les bactéries porteuses de la modification survivent et se multiplient : la souche résistante se développe et devient majoritaire.

$$\boxed{\text{Une modification génétique (mutation ou transfert de gène) modifie la cible ribosomique de l'antibiotique, qui ne se fixe plus ; la pression de sélection du traitement fait émerger la souche résistante.}}$$

> [!METHODE]
> Toute résistance génétique aux antibiotiques se raconte en quatre temps : **événement génétique, modification de la cible (ou de l'antibiotique), perte d'efficacité, sélection**. Le lien avec Q6 est à faire explicitement : la cible modifiée est celle que l'antibiotique attaquait.

### 2. Étude de la répartition de C. acnes au sein du microbiote cutané

Cette étape change d'échelle : de la bactérie pure à l'**écosystème** peau. **Rappel de cours** : un **microbiote** est l'ensemble des microorganismes vivant dans un milieu donné ; la **métagénomique** séquence l'ADN de tous les microorganismes d'un prélèvement sans les cultiver, ce qui permet d'identifier les espèces, leurs abondances relatives et, à l'intérieur d'une espèce, des **phylotypes** (sous-groupes définis par une séquence nucléotidique très proche). Une **dysbiose** est un déséquilibre de la composition du microbiote associé à un état pathologique ; le sujet en propose justement de redéfinir le périmètre.

Le document 4 est une électronographie en transmission de *C. acnes* ; le document 5 présente les résultats simplifiés d'études métagénomiques comparant une peau saine et une peau acnéique.

### Q8
> [!INDICATION]
> Réviser la structure d'une bactérie Gram positive : quelles sont les trois structures qu'on distingue sur une coupe en microscopie électronique à transmission, de l'extérieur vers l'intérieur ?

> [!INDICATION]
> Le sujet donne une piste en biais : quelle structure de *C. acnes* réapparaît à la partie 3 comme cible de la reconnaissance immunitaire ? C'est la couche la plus externe.

#### Solution

L'électronographie du document 4 est une **image** de la source (non reproductible en texte) ; la légende exacte s'obtient en reportant sur la copie les lettres A, B et C en face des repères du document. Les structures attendues sur une coupe d'un **bacille Gram positif** comme *C. acnes*, et qu'il faut donc savoir associer aux trois repères, sont :

- la **paroi bactérienne**, épaisse et riche en **peptidoglycane** — c'est la couche la plus externe dense ; c'est elle qui est reconnue par les récepteurs TLR des macrophages (partie 3 du sujet) et qui constitue la cible de la résistance décrite en Q7 ;
- la **membrane plasmique** (membrane cytoplasmique), plus fine, située immédiatement sous la paroi, délimitant le cytoplasme ;
- le **cytoplasme** avec le **nucléoïde** (ADN chromosomique non entouré d'une enveloppe) et les ribosomes, éventuellement des inclusions de réserve lipidique.

La démarche attendue : reconnaître ces trois structures sur l'image (paroi externe épaisse, membrane interne fine, matériel nucléaire en zone centrale peu dense) et noter pour chaque lettre la structure correspondante. La correspondance exacte des lettres dépend de l'image du sujet, ce qui est signalé en limites ; la réponse attendue porte sur l'identification de ces structures bactériennes et sur leur organisation caractéristique d'un Gram positif.

> [!METHODE]
> Une électronographie se lit du dehors vers le dedans avec la check-list des structures bactériennes : capsule éventuelle, paroi, membrane plasmique, cytoplasme (ribosomes en pointillé fin, nucléoïde en zone claire filamenteuse), inclusions. La révision des structures bactériennes sert aussi les parties suivantes du sujet.

### Q9
> [!INDICATION]
> Le premier graphique du document 5 compare la **diversité** : chercher un nombre d'espèces (ou un indice de diversité) différent entre peau saine et peau acnéique — dans quel sens ?

> [!INDICATION]
> Interpréter l'écart comme un appauvrissement ou un enrichissement de l'écosystème, puis relier ce mot à la notion de dysbiose donnée dans le contexte.

#### Solution

Le document 5 compare la **diversité des espèces bactériennes** du microbiote cutané d'une peau saine et d'une peau acnéique (graphique issu de Miquel Rozas et al., 2021, cité par le sujet — image de la source). L'interprétation s'appuie sur les principes de la métagénomique rappelés par l'énoncé : elle identifie les espèces présentes et leur abondance relative sans culture.

Le résultat attendu, celui qui structure toute la suite du sujet, est :

- chez le **sujet ne présentant pas d'acné**, le microbiote cutané présente une **diversité d'espèces bactériennes élevée** : plusieurs genres coexistent, aucun ne domine excessivement ;
- chez le **sujet présentant de l'acné**, cette diversité est **réduite** : le nombre d'espèces représentées diminue et la composition du microbiote se concentre sur un petit nombre d'entre elles, au premier rang desquelles *Cutibacterium acnes*, espèce majoritaire de la peau acnéique (donnée du contexte du sujet).

**Interprétation** : la peau acnéique présente une **perte de diversité bactérienne** — un appauvrissement du microbiote au profit de *C. acnes*. Cette rupture de l'équilibre habituel de l'écosystème cutané est la signature d'un **déséquilibre du microbiote** (dysbiose), ce que la question suivante précise à l'échelle de l'espèce.

> [!PIEGE]
> Une question « interpréter » ne s'arrête pas à la lecture du graphique : la description (« la diversité diminue ») ne vaut que si elle est suivie de l'interprétation biologique (« perte de diversité = déséquilibre de l'écosystème »). C'est la deuxième moitié qui porte les points C3.

### Q10
> [!INDICATION]
> Le second graphique ne porte plus sur les espèces mais sur les **phylotypes de C. acnes** : lire la barre (ou la part) de chaque phylotype dans les deux situations.

> [!INDICATION]
> Vérifier si l'espèce est plus abondante ou simplement si sa **composition interne** change : quel phylotype bascule du statut de minoritaire à celui de majoritaire ?

#### Solution

Le second graphique du document 5 (issu de Brigitte Dréno et al., 2020, cité par le sujet) donne la répartition des **phylotypes de *C. acnes*** (sous-groupes au sein de l'espèce, définis par leur séquence nucléotidique) chez des sujets sains et chez des sujets acnéiques — image de la source. La comparaison attendue, conforme aux résultats publiés de cette étude, est la suivante :

- chez les **sujets ne présentant pas d'acné**, les phylotypes **IA2** et **II** sont les plus représentés ; le phylotype IA1 y est peu abondant ;
- chez les **sujets présentant de l'acné**, la répartition est inversée : le phylotype **IA1 devient majoritaire**, aux dépens des phylotypes IA2 et II qui reculent.

$$\boxed{\text{La proportion des phylotypes change radicalement : IA1, minoritaire sur peau saine, devient dominant sur peau acnéique.}}$$

Le changement ne porte donc pas sur la présence de l'espèce *C. acnes* (présente dans les deux cas) mais sur **les sous-groupes qui la composent** : la répartition des phylotypes est un marqueur plus fin que la seule abondance de l'espèce.

> [!METHODE]
> « Comparer » deux répartitions : nommer les modalités (**IA1, IA2, II**), donner la position de chacune dans les deux situations (majoritaire/minoritaire), puis formuler l'écart en une phrase qui se passe de relecture du graphique. La phrase « IA1 passe de minoritaire à majoritaire » est la conclusion-type attendue.

### Q11
> [!INDICATION]
> « Argumenter » : il faut au moins deux arguments indépendants, tous deux issus des résultats qu'on vient d'interpréter (Q9 et Q10).

> [!INDICATION]
> Chaque argument doit comparer l'état de référence (peau saine) à l'état observé (peau acnéique) et montrer l'écart de composition.

#### Solution

Argumenter l'existence d'un déséquilibre du microbiote cutané chez un sujet acnéique, c'est montrer que **deux caractéristiques de son microbiote s'écartent de l'état de référence** observé chez le sujet sain :

1. **Déséquilibre inter-espèces** (Q9) : la diversité bactérienne du microbiote cutané est réduite chez le sujet acnéique ; l'écosystème s'appauvrit et *C. acnes* devient l'espèce dominante, ce qui rompt l'équilibre des populations habituelles.
2. **Déséquilibre intra-espèce** (Q10) : au sein même de l'espèce *C. acnes*, les proportions des phylotypes sont bouleversées — le phylotype IA1, peu abondant chez le sujet sain, devient majoritaire chez le sujet acnéique.

Ces deux modifications concomitantes, observées systématiquement entre peaux saines et peaux acnéiques, constituent un **déséquilibre du microbiote cutané** : la composition du microbiote du sujet acnéique ne correspond plus à l'état d'équilibre associé à une peau saine. C'est l'argument qui justifie le terme de **dysbiose** et qui fonde la stratégie de traitement visant à **rééquilibrer** le microbiote plutôt qu'à détruire la bactérie.

> [!METHODE]
> Structure gagnante d'une question « argumenter » (compétence C4) : une thèse claire en une phrase (« le microbiote cutané du sujet acnéique est déséquilibré »), puis des arguments numérotés chacun appuyé sur un résultat précis déjà obtenu, puis une phrase de conclusion qui ouvre sur la suite. C'est exactement l'architecture que le sujet récompense.

### Q12
> [!INDICATION]
> Pourquoi l'énoncé dit-il que le concept « à l'échelle de l'espèce est remis en question » ? Qu'est-ce qui est déséquilibré si ce n'est pas la répartition des espèces ?

> [!INDICATION]
> Reprendre la définition d'un phylotype (donnée page 3) et la réutiliser dans la définition proposée : la nouvelle dysbiose est un déséquilibre de quoi, à quelle échelle, avec quel critère ?

#### Solution

Dans le contexte de l'acné, la notion classique de dysbiose (déséquilibre quantitatif d'un microbiote entre espèces) ne suffit plus : l'espèce *C. acnes* reste majoritaire et présente dans les deux situations. Ce qui change, c'est la **composition en phylotypes au sein de l'espèce**.

$$\boxed{\text{Nouvelle définition : dans le contexte de l'acné, la dysbiose est un déséquilibre de la composition en phylotypes de l'espèce } C. \textit{acnes}, caractérisé par la surabondance de phylotypes pro-inflammatoires (IA1) au sein du microbiote cutané.}}$$

Autrement dit, la dysbiose doit être comprise **à l'échelle de l'espèce** : c'est le déplacement des proportions relatives des sous-groupes de *C. acnes*, et non la seule variation de l'abondance des espèces, qui définit l'état dysbiotique associé à l'acné.

> [!JURY]
> Une « définition proposée » est évaluée comme une phrase complète et autonome : elle doit pouvoir être lue seule, contenir le terme défini (dysbiose), l'échelle (au sein de l'espèce *C. acnes*), et le critère (proportions des phylotypes). Une réponse d'une demi-ligne qui réemploie les mots du sujet sans les relier est jugée insuffisante ; les exigences générales de rédaction de ce type d'épreuve récompensent la définition intégrée au raisonnement.

### 3. Étude de la conséquence du déséquilibre du microbiote cutané

On descend d'un cran dans l'échelle : du microbiote à la **molécule**. **Rappel de cours** : l'**immunité innée** repose sur des cellules sentinelles (macrophages, cellules dendritiques) dont les **récepteurs membranaires de reconnaissance du non-soi** (comme les récepteurs **TLR**, *Toll-Like Receptor*) reconnaissent des motifs microbiens (ici le **peptidoglycane** de la paroi bactérienne) ; la reconnaissance déclenche la sécrétion de **cytokines** — dont les **interleukines** pro-inflammatoires — qui attirent et activent d'autres cellules immunitaires : c'est la **réaction inflammatoire** (rougeur, chaleur, gonflement, douleur). Le **dosage ELISA** (« sandwich ») quantifie une molécule (ici une interleukine) grâce à deux anticorps spécifiques : un **anticorps de capture** fixé au fond du puits et un **anticorps de détection** couplé à une enzyme ; la quantité de produit coloré, mesurée par **absorbance**, est proportionnelle à la quantité d'antigène, lue sur une **courbe d'étalonnage**.

#### 3.1. Réaction inflammatoire déclenchée par C. acnes

### Q13
> [!INDICATION]
> Lister ce que l'énoncé demande de faire figurer : une bactérie, un macrophage, et les interactions moléculaires entre les deux — trois molécules du texte à repositionner.

> [!INDICATION]
> Le sens de la flèche compte : la reconnaissance (peptidoglycane–TLR) précède la sécrétion d'interleukines, qui est une réponse **du macrophage**. Annoter chaque étage du schéma.

#### Solution

Le schéma attendu met en scène l'information donnée par l'énoncé : le **peptidoglycane de la paroi** de *C. acnes* est reconnu par les récepteurs **TLR**, récepteurs membranaires du macrophage impliqués dans la reconnaissance du non-soi ; la fixation déclenche chez le macrophage la libération d'**interleukines pro-inflammatoires**. Schéma annoté à réaliser sur la copie, dont la structure est la suivante :

```text
      C. acnes (bacille Gram positif)                Macrophage (cellule sentinelle)
   ┌───────────────────────────────┐                ┌──────────────────────────────┐
   │  paroi : PEPTIDOGLYCANE ──────┼── fixation ────┤─ TLR (récepteur membranaire) │
   │  membrane plasmique           │  moléculaire   │        │                     │
   │  cytoplasme (ADN, ribosomes)  │  (interaction  │        ▼                     │
   └───────────────────────────────┘   spécifique    │  transduction intracellulaire│
                                      entre les deux  │        ▼                     │
                                      molécules)      │  sécrétion d'INTERLEUKINES   │
                                                      │  pro-inflammatoires          │
                                                      └──────────────────────────────┘
```

Annotations indispensables : **peptidoglycane** (paroi de *C. acnes*, molécule du non-soi) ; **TLR** (récepteur membranaire du macrophage, reconnaissance du non-soi) ; interaction moléculaire de reconnaissance entre les deux ; **interleukines pro-inflammatoires** libérées par le macrophage en réponse. La légende indique que la réaction inflammatoire en résulte (apparition de la lésion cutanée).

> [!METHODE]
> Un schéma annoté « gagne des points » par ses légendes, pas par son réalisme : chaque élément demandé par l'énoncé (ici les interactions moléculaires) doit y figurer avec son nom exact et un lien de cause à effet lisible (flèches ordonnées). Tracer d'abord la chaîne causale au brouillon, puis dessiner les boîtes autour.

### Q14
> [!INDICATION]
> Le document 6 est une image : la méthode est d'ordonner les étapes du schéma (qu'il faut reconnaître : sébum, bactéries, cellules immunitaires) et de les relier aux connaissances acquises dans le sujet (Q1, Q13).

> [!INDICATION]
> Conclure en montrant que les signes du bouton correspondent aux manifestations connues d'une réaction inflammatoire : lesquels ?

#### Solution

Le document 6 (schéma de la source, image) présente les étapes de formation du bouton d'acné ; la démonstration attendue relie les étapes du schéma aux signes de l'inflammation :

1. **Hyperproduction de sébum** par les glandes sébacées (hypersécrétion liée à l'acné) et obstruction du follicule pilo-sébacé : le sébum s'accumule dans le canal folliculaire.
2. **Prolifération de *C. acnes*** dans ce milieu riche en lipides : la bactérie, dont le milieu SLM a montré qu'elle exploite le sébum (Q1 et Q3), se multiplie dans le follicule obstrué.
3. **Reconnaissance du peptidoglycane bactérien par les TLR des macrophages** (Q13) : les cellules sentinelles sont activées et libèrent des **interleukines pro-inflammatoires**.
4. **Réaction inflammatoire locale** : les interleukines provoquent une vasodilatation et une attraction des cellules immunitaires vers le follicule — d'où les signes visibles du bouton : **rougeur (érythème), gonflement (œdème)** lié à l'afflux de liquide et de cellules dans le tissu, et sensibilité douloureuse.

Le bouton d'acné réunit ainsi les manifestations caractéristiques d'une réaction inflammatoire — rougeur, gonflement, chaleur et douleur, provoquées par l'afflux sanguin et l'infiltration cellulaire déclenchés par les interleukines libérées à la suite de la reconnaissance de *C. acnes* : **le bouton d'acné est bien associé à une réaction inflammatoire.**

> [!METHODE]
> « Montrer que » impose une démonstration fermée : partir des étapes du document, aboutir aux **signes cardinaux de l'inflammation** (rougeur, chaleur, gonflement, douleur), et ne rien introduire qui ne vienne ni du document ni du cours. La conclusion reprend les termes de la question.

### Q15
> [!INDICATION]
> Une interleukine est une cytokine : comment agit une molécule de signalisation sur une cellule cible ? Quel type de liaison, quels récepteurs ?

> [!INDICATION]
> Dérouler les conséquences de cette liaison sur les cellules voisines : vaisseaux, cellules immunitaires, autres sécrétions de cytokines — pourquoi parle-t-on d'amplification ?

#### Solution

Les interleukines (et notamment l'interleukine-1) sont des **cytokines** : des molécules de signalisation de l'immunité qui agissent en se fixant sur des **récepteurs spécifiques** à la surface des cellules cibles. Le mécanisme attendu :

1. Les macrophages activés par la reconnaissance de *C. acnes* (via TLR) **sécrètent de l'interleukine-1** dans le milieu extracellulaire du follicule.
2. L'interleukine-1 diffuse et **se fixe sur les récepteurs spécifiques** présents sur les cellules de la zone inflammatoire : cellules endothéliales des vaisseaux, kératinocytes, autres cellules immunitaires.
3. Cette fixation déclenche dans ces cellules des réponses qui **amplifient et entretiennent l'inflammation** : vasodilatation et perméabilisation des vaisseaux (œdème, rougeur), expression de molécules d'adhérence facilitant le passage des cellules immunitaires (neutrophiles, monocytes) du sang vers le tissu, et **sécrétion d'autres cytokines pro-inflammatoires** par les cellules recrutées.

Il s'agit d'une **boucle d'amplification** : les cytokines libérées activent de nouvelles cellules, qui sécrètent à leur tour des interleukines, ce qui entretient la réaction inflammatoire au niveau du bouton d'acné tant que le stimulus (la bactérie) est présent.

> [!PIEGE]
> Ne pas confondre l'échelle des acteurs : les interleukines sont **sécrétées** par les macrophages (immunité innée) mais **agissent** sur d'autres cellules cibles — une cytokine n'agit pas « sur l'inflammation » en général, elle agit sur les récepteurs de cellules précises. C'est la spécificité récepteur/médiateur qui explique la localisation du bouton.

#### 3.2. Déséquilibre du microbiote cutané comme facteur aggravant l'inflammation

### Q16
> [!INDICATION]
> Le nom de la technique dit tout : ELISA « sandwich ». Quels sont les deux « tranches de pain » et qu'est-ce qui est en sandwich entre elles ?

> [!INDICATION]
> Attention à la question posée : **avant** l'ajout du substrat — donc l'enzyme E est déjà en place (étape 4), mais la réaction colorée n'a pas encore eu lieu. Lire le protocole du document 7 étape par étape.

#### Solution

Le dosage ELISA du document 7 est un **sandwich immunologique** : l'interleukine-1 est prise en sandwich entre deux anticorps spécifiques. L'édifice moléculaire obtenu **avant l'ajout du substrat** (c'est-à-dire à l'issue des étapes 1 à 6 du protocole, après dépôt de l'échantillon, incubation, lavages et dépôt de l'anticorps de détection) est, de haut en bas :

```text
        anticorps de détection (spécifique de l'interleukine-1)
                couplé à l'enzyme E                ○E
                            │
                   ┌────────┴────────┐
                   │  interleukine-1 │   (antigène dosé)
                   └────────┬────────┘
                            │
        anticorps de capture (spécifique de l'interleukine-1)
                            │
══════════════════ fond du puits (adsorbé) ══════════════════
```

De bas en haut : l'**anticorps de capture** est fixé par adsorption au fond du puits ; il a immobilisé l'**interleukine-1** contenue dans l'échantillon ; l'**anticorps de détection**, spécifique d'un autre épitope de l'interleukine-1 et **couplé à l'enzyme (E)**, est fixé sur l'antigène. Les trois lavages ont éliminé tout ce qui n'est pas retenu dans ce complexe. C'est l'enzyme E de cet édifice qui transformera ensuite le substrat chromogène en produit coloré, dosé par absorbance à 450 nm. (Les représentations schématiques moléculaires du sujet sont des images de la source ; la structure logique de l'édifice — anticorps de capture / antigène / anticorps de détection-enzyme, un complexe par molécule d'interleukine-1 dosée — est celle qui est attendue.)

> [!METHODE]
> Pour tout schéma moléculaire à représenter avec des symboles imposés : repérer d'abord les **rôles** (capture / cible / détection), puis traduire chaque rôle avec le symbole correspondant, et vérifier l'ordre vertical du fond du puits vers le haut. Les lavages (étapes 3 et 6) expliquent pourquoi seul l'édifice fixé subsiste : c'est l'argument à mentionner.

### Q17
> [!INDICATION]
> À quoi sert une courbe d'étalonnage dans un dosage ? On connaît l'absorbance de l'essai : dans quel axe la projeter et que lit-on sur l'autre axe ?

> [!INDICATION]
> Vérifier l'unité de l'axe des abscisses de la courbe avant de conclure : c'est celle du résultat attendu.

#### Solution

La méthode du dosage repose sur la **courbe d'étalonnage** (document 7, image de la source) :

1. La solution d'essai « phylotype IA1 » a donné une absorbance $A_{450\ \text{nm}} = 0{,}349$.
2. On projette cette valeur sur l'axe des ordonnées de la courbe d'étalonnage (absorbance en fonction de la concentration en masse d'interleukine-1), on rejoint la droite d'étalonnage, puis on abaisse la perpendiculaire vers l'axe des abscisses.
3. La concentration lue à l'intersection est la concentration en masse recherchée.

$$C_{\text{IA1}} = \text{concentration lue sur la courbe d'étalonnage pour } A = 0{,}349$$

La courbe d'étalonnage étant une **image** de la source, la valeur numérique exacte dépend de cette lecture ; elle doit être supérieure aux concentrations obtenues pour les phylotypes IA2 (40 pg·mL⁻¹) et II (30 pg·mL⁻¹) — c'est précisément la hiérarchie que la question suivante exploite. La limite est signalée dans la revue du corrigé. Le résultat s'exprime en **pg·mL⁻¹**, unité de l'axe de la courbe.

> [!METHODE]
> Lecture d'une courbe d'étalonnage : **absorbance de l'échantillon → ordonnée → point sur la courbe → abscisse → concentration**. Toujours recopier l'unité de l'axe (pg·mL⁻¹ ici) telle quelle : c'est le seul endroit du sujet où elle est donnée.

### Q18
> [!INDICATION]
> « Deux arguments » : les chercher dans deux résultats différents déjà obtenus — l'un sur la répartition des phylotypes (Q10), l'autre sur les dosages d'interleukine (Q17 et tableau du document 7).

> [!INDICATION]
> Penser « cible d'un traitement » : pourquoi IA1 plutôt que l'espèce entière ? Qu'est-ce que chacun des deux arguments apporte au choix de la cible ?

#### Solution

Deux arguments, l'un de composition du microbiote, l'autre de pouvoir pro-inflammatoire, désignent le phylotype IA1 comme cible privilégiée d'un traitement ciblé :

1. **Le phylotype IA1 est celui qui est associé à l'acné** : d'après l'étude métagénomique du document 5 (Q10), il est minoritaire chez les sujets sains et devient **majoritaire chez les sujets présentant de l'acné**. Cibler IA1, c'est cibler le sous-groupe dont la surabondance définit la dysbiose acnéique, sans viser les phylotypes IA2 et II qui composent l'espèce en peau saine.
2. **Le phylotype IA1 est le plus pro-inflammatoire** : le dosage ELISA (Q17 et tableau du document 7) montre que sa présence induit la réponse la plus forte des cellules sentinelle — la concentration en masse d'interleukine-1 mesurée pour IA1 dépasse celles obtenues pour IA2 (40 pg·mL⁻¹) et II (30 pg·mL⁻¹). IA1 est donc le sous-groupe qui **active le plus fortement le système immunitaire inné** et provoque la réaction inflammatoire responsable du bouton d'acné.

Cibler le phylotype IA1 revient ainsi à s'attaquer à la fois au marqueur de la dysbiose et à son principal agent aggravant l'inflammation, tout en épargnant les phylotypes compatibles avec un microbiote équilibré — ce qui illustre l'intérêt du rééquilibrage du microbiote plutôt que de la destruction de l'espèce entière.

> [!METHODE]
> Un argument d'**écologie** (le phylotype dominant dans la pathologie) et un argument **fonctionnel** (le phylotype le plus inflammatoire) : deux arguments indépendants et complémentaires valent mieux qu'un argument développé deux fois. Relier enfin au scénario du sujet : pourquoi cette cible illustre le rééquilibrage plutôt que la destruction.

### 4. Bilan

### Q19
> [!INDICATION]
> La question a deux volets explicites : l'**intérêt et la limite** du traitement antibiotique d'abord, les **éléments d'explication de l'état inflammatoire** ensuite. Structurer la copie en deux.

> [!INDICATION]
> Pour le second volet, reconstruire la chaîne causale complète avec les résultats du sujet : sébum → bactérie (quel phylotype ?) → reconnaissance → molécules → inflammation. Chaque maillon vient d'une question précédente.

> [!INDICATION]
> Pour le premier volet, appuyer l'intérêt sur la cible de l'érythromycine (Q6) et la limite sur deux faits du sujet : les résistances (Q5, Q7) et l'absence de discrimination entre phylotypes.

#### Solution

**Intérêt du traitement antibiotique.** L'érythromycine cible la sous-unité 50 S du ribosome bactérien et bloque la synthèse des protéines de *C. acnes* (Q6) : en détruisant la bactérie, elle supprime le stimulus inflammatoire au cœur de la pathologie, et elle a été très utilisée contre l'acné dès 1952 (document 3) — le traitement antibiotique est donc efficace sur l'agent causal.

**Limite du traitement antibiotique.** Son usage prolongé exerce une pression de sélection : des souches résistantes apparaissent par modification génétique de la cible ribosomique (Q7) et se multiplient. L'antibiogramme le démontre (Q5) : une souche clinique de *C. acnes* est désormais résistante à l'érythromycine, et les études citées par le document 3 montrent une augmentation du nombre de souches résistantes. De plus, l'antibiotique détruit *C. acnes* sans distinction de phylotypes, ce qui appauvrit le microbiote au lieu de le rééquilibrer.

**Éléments d'explication de l'apparition d'un état inflammatoire lors du développement de l'acné**, à rassembler sous forme de chaîne causale :

1. L'acné s'accompagne d'une **hypersécrétion de sébum** par les glandes sébacées ; le follicule pilo-sébacé est obstrué et le sébum s'accumule.
2. **C. acnes prolifère** dans ce milieu riche en lipides ; chez le sujet acnéique, la dysbiose s'installe : diversité bactérienne réduite (Q9) et **surabondance du phylotype IA1** (Q10), le plus pro-inflammatoire.
3. Le **peptidoglycane** de la paroi de *C. acnes* est reconnu par les **TLR des macrophages**, cellules sentinelles de l'immunité innée (Q13).
4. Les macrophages activés **libèrent des interleukines pro-inflammatoires** (interleukine-1), dont la production est maximale pour le phylotype IA1 (Q17–Q18).
5. Les interleukines déclenchent et amplifient la réaction inflammatoire locale (Q15) : vasodilatation, afflux de cellules immunitaires, rougeur et gonflement — **le bouton d'acné** (Q14).

$$\boxed{\text{Hypersécrétion de sébum} \to \text{prolifération de } C. \textit{acnes} \text{ (dysbiose, phylotype IA1)} \to \text{reconnaissance par TLR} \to \text{interleukines} \to \text{inflammation.}}$$

> [!JURY]
> Une question de bilan (compétence C5, 5 points) se gagne à l'organisation autant qu'au contenu : répondre en deux blocs visibles (intérêt/limite, puis chaîne explicative), numérotés ou titrés, avec chaque maillon de la chaîne justifié par une référence au sujet (question ou document). Une rédaction en un seul paragraphe compact fait perdre l'essentiel des points de communication et de synthèse, indépendamment de l'exactitude.

## Partie II — Question de synthèse

La question de synthèse n'attend pas une dissertation mais une **exposition organisée** du dossier : il faut citer et exploiter les trois extraits du document 8, les relier entre eux, et les articuler avec tout ce que la partie I a établi pour l'acné. **Rappel de méthode** : dégager d'abord le point commun des documents (des pathologies liées à des dysbioses de microbiotes différents), puis organiser la réponse autour de deux nœuds — les **liens** dysbiose/pathologie (y compris leur sens causal, qui n'est pas univoque) et les **stratégies thérapeutiques** associées (de la destruction à la restauration) ; terminer par une ouverture qui revient au scénario du sujet. Aucune connaissance extérieure au dossier n'est exigée : les documents suffisent, à condition d'être chacun cité et exploité.

### Q20
> [!INDICATION]
> Inventorier le dossier avant d'écrire : quel microbiote, quelle dysbiose, quelle pathologie, quelle stratégie dans chacun des trois extraits ?

> [!INDICATION]
> L'extrait 1 apporte une nuance que les deux autres n'ont pas : le sens du lien entre dysbiose et maladie. La repérer montre qu'on a lu le dossier et pas seulement résumé trois fiches.

> [!INDICATION]
> Les stratégies thérapeutiques se classent en deux logiques : détruire (antibiotiques) et restaurer (transplantation, rééquilibrage). Relier cette deuxième logique au scénario du sujet pour refermer l'ensemble.

#### Solution

**Dysbiose et pathologie : des liens désormais établis dans de nombreux microbiotes.**

Le dossier du document 8 montre que le concept forgé pour l'acné — une pathologie liée à un déséquilibre du microbiote — s'applique à d'autres organes, et que le sens du lien entre dysbiose et maladie est plus riche qu'une simple cause unique.

**Le microbiote intestinal** (extrait 1, Inserm, 2021) est devenu central pour la recherche médicale : il constitue probablement un **biomarqueur** qui reflète différents états de santé. Le lien avec la pathologie est **bidirectionnel** : certaines maladies sont secondaires à une dysbiose, mais la dysbiose peut elle-même être causée par des événements de santé — l'extrait 2 en donne la démonstration clinique, où des traitements antibiotiques répétés ont fragilisé le microbiote intestinal de Benjamin et permis l'installation opportuniste de *Clostridioides difficile*, bactérie toxinogène responsable de diarrhées sévères. Le microbiote intestinal n'est d'ailleurs pas seulement bactérien (champignons, virus), et les interactions entre microbiotes de différents organes (bouche, fosses nasales, intestin, peau) sont un champ d'exploration récent.

**Le microbiote vaginal** (extrait 3, 2023) illustre le lien direct entre composition et protection : les bactéries lactiques (*Lactobacillus*) maintiennent un pH acide (3,8–4,5) qui empêche la prolifération de pathogènes comme *Gardnerella vaginalis* et limite *Candida albicans*, et produisent des substances immunomodulatrices (cytokines, défensines). Sa dysbiose entraîne des pathologies : infections vaginales et déséquilibres associés.

Dans les trois cas — acné (partie I), intestin, vagin —, le schéma est le même : **un microbiote équilibré participe à la santé, et sa dysbiose est associée à une pathologie** ; la nature du lien (cause, conséquence, ou les deux) doit être établie pour chaque situation, comme le souligne l'extrait 1 sur les relations bidirectionnelles.

**Stratégies thérapeutiques associées.** Le dossier fait apparaître trois niveaux de stratégie :

1. **Détruire l'agent pathogène : les antibiotiques.** C'est la stratégie classique, illustrée par le traitement de l'acné (partie I) et par le traitement antibiotique préalable à la transplantation de Benjamin. Ses limites sont doublement documentées : émergence de résistances (souches de *C. acnes* résistantes à l'érythromycine ; *C. difficile* multirésistante résistant à deux cures) et destruction du microbiote lui-même, qui fragilise l'organisme.
2. **Restaurer l'équilibre du microbiote : la transplantation de microbiote fécal (TMF)** (extrait 2). L'injection de selles filtrées d'un donneur sain (100 mL) a rétabli l'équilibre bactérien de l'intestin du receveur et fait disparaître les symptômes en deux semaines, là où les antibiotiques avaient échoué : c'est le traitement du rééquilibrage, appliqué à l'intestin.
3. **Restaurer ou soutenir le microbiote protecteur** (extrait 3) : pour le microbiote vaginal, un traitement approprié visant à restaurer l'équilibre (maintien des bactéries lactiques et du pH acide) prévient les infections ; c'est la même logique que celle proposée pour l'acné dans le contexte du sujet (partie I), où le service R&D développe un traitement qui cible le rééquilibrage du microbiote cutané plutôt que la destruction de *C. acnes* — avec la nuance apportée par la partie 2 du sujet qu'il faut viser les bons phylotypes (limiter IA1, préserver IA2 et II).

$$\boxed{\text{Dysbiose et pathologie sont liées dans de nombreux microbiotes (peau, intestin, vagin) ; face aux limites de l'antibiothérapie, les stratégies actuelles visent à restaurer l'équilibre du microbiote plutôt qu'à détruire ses composants.}}$$

> [!PIEGE]
> Le piège classique de la synthèse est le **résumé document par document** (un paragraphe par extrait, sans fil conducteur) : la consigne demande d'exposer des **liens** et des **stratégies**, donc d'organiser la réponse par idées en convoquant chaque extrait là où il sert. Deuxième piège : oublier de relier la partie II à la partie I — l'acné du scénario est le quatrième microbiote du dossier, et la nuance sur les phylotypes (Q12, Q18) est l'apport personnel que le sujet attend.

> [!METHODE]
> Trame réutilisable pour toute question de synthèse sur les microbiotes : (1) point commun des documents ; (2) le concept au centre (ici dysbiose) appliqué à chaque organe avec ses spécificités ; (3) les stratégies classées en deux logiques (détruire/restaurer) ; (4) conclusion qui revient au scénario du sujet. Le tout en citant chaque extrait au moins une fois, avec son auteur et sa date.

## Bilan

**Méthodes à retenir** :

- **Caractériser une bactérie** : un milieu de culture se justifie toujours en deux volets (nutriments adaptés / conditions physico-chimiques optimales), avec les chiffres du document ; la comparaison à un milieu ordinaire prouve la spécificité (Q1–Q3).
- **Antibiogramme** : validité par le témoin de statut connu (Q4), diagnostic par les concentrations critiques — $\leq d$ : résistant, $\geq D$ : sensible (Q5). Le couple « vérifier la validité puis interpréter » est une paire classique du sujet type bac.
- **Antibiotique** : cible moléculaire (ici ribosome 50 S, synthèse des protéines) puis résistance génétique en quatre temps (mutation ou transfert → cible modifiée → antibiotique inopérant → sélection par le traitement) (Q6–Q7).
- **Métagénomique et dysbiose** : diversité (Q9) puis composition en sous-groupes (Q10) ; l'argumentation en deux niveaux (inter-espèces, intra-espèce) mène à la redéfinition d'un concept — exercice fréquent en fin de partie (Q11–Q12).
- **Immunité innée** : la chaîne causale « motif microbien → récepteur de reconnaissance (TLR) → cytokines → inflammation » structure Q13 à Q19 ; savoir la tracer en schéma annoté et la dérouler en bilan.
- **ELISA** : édifice sandwich (capture / antigène / détection-enzyme), courbe d'étalonnage (absorbance → concentration, unité de l'axe), comparaison inter-échantillons (Q16–Q18).
- **Synthèse** : organiser par idées (liens, puis stratégies), classer les stratégies en deux logiques (détruire / restaurer), citer chaque document, relier au scénario du sujet (Q20).

**Prérequis à revoir** si ces questions ont posé problème : exigences de croissance des bactéries et composition d'un milieu de culture (rôle de l'agar, du tampon, des agents réducteurs) ; lecture d'un antibiogramme et notions de concentrations critiques ; structure d'une bactérie Gram positive (paroi, peptidoglycane, membrane, nucléoïde) ; métagénomique (ce qu'elle mesure, pourquoi elle évite la culture) ; immunité innée (cellules sentinelles, TLR, cytokines, signes de l'inflammation) ; principe et intérêt d'un dosage ELISA ; notions de microbiote, phylotype et dysbiose.

**Questions classiques transposables à d'autres sujets STL** :

- « Montrer en quoi ce milieu permet la culture de… » et le calcul de masse pour un volume donné (Q1–Q2) : le même gabarit tombe sur toute bactérie de référence, avec ses optima et son milieu dédié ;
- « Vérifier la validité de la procédure / interpréter le résultat » de l'antibiogramme (Q4–Q5) : transposable à tout test de sensibilité avec concentrations critiques ;
- « Identifier la fonction bloquée / expliquer le mécanisme de résistance » (Q6–Q7) : tombe aussi pour les bêta-lactamines (enzyme dégradant l'antibiotique) et les aminosides ;
- le schéma annoté de reconnaissance par une cellule sentinelle (Q13) et l'édifice ELISA (Q16) : les deux schémas moléculaires les plus demandés du programme STL ;
- la chaîne causale complète du bilan (Q19) et la question de synthèse multi-microbiotes (Q20) : gabarits réutilisables pour toute pathologie liée à un microbiote (intestin, vagin, bouche).

**Limites** : les documents 4 (électronographie A/B/C), 5 (graphiques métagénomiques), 6 (étapes du bouton d'acné) et 7 (courbe d'étalonnage) sont des **images** de la source, non reproductibles en texte. Les réponses correspondantes (Q8, Q9, Q10, Q14, Q17) sont établies par la méthode attendue, les textes du sujet et les résultats publiés des articles cités (Rozas 2021, Dréno 2020) ; les valeurs dont la lecture exacte dépend de l'image — légendes A/B/C de Q8, concentration lue de Q17 — sont signalées comme telles dans la revue du corrigé.
