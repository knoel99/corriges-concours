# ENS de Lyon Second concours — Biologie-biochimie 2006 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

L’épreuve commune aux ENS d’Ulm et de Lyon dure trois heures, avec calculatrice autonome autorisée. Elle porte sur la glutamine synthétase et l’incorporation de l’ammonium chez *Escherichia coli*. La partie A étudie l’assimilation de l’azote et la régulation de l’enzyme. La partie B examine la transcription de l’opéron *glnALG*. La partie C montre le rôle des fractions PI et PII. La partie D réunit ces résultats dans un schéma.

## A. La régulation de l’entrée d’azote, principes généraux

### Q1

#### Solution

Le glutamate est la forme α-aminée de l’α-cétoglutarate. La glutamine est l’amide du carboxyle latéral du glutamate. De même, l’asparagine est l’amide du carboxyle latéral de l’aspartate. Une transamination relie les deux couples.

$$
\text{Glutamate} + \text{oxaloacétate} \rightleftharpoons
\alpha\text{-cétoglutarate} + \text{aspartate}
$$

L’asparagine synthétase dépendante de la glutamine transfère l’azote amidé de celle-ci à l’aspartate, avec consommation d’ATP. Elle libère de l’asparagine et du glutamate.

La glutamate déshydrogénase (GDH) incorpore l’ammonium par amination réductrice de l’α-cétoglutarate. La glutamine synthétase (GS) incorpore l’azote ammoniacal sous forme d’azote amidé dans la glutamine. La glutamate synthase (GOGAT) transfère cet azote à un α-cétoglutarate en consommant du NADPH et forme deux glutamates. L’un régénère le glutamate utilisé par la GS et l’autre représente le gain net du cycle. **L’azote de la glutamine alimente directement certaines synthèses, dont celle de l’asparagine, et se répartit entre de nombreux acides aminés par transamination après son transfert au glutamate.**

### Q2

#### Solution

On suit un **échange isotopique de position** dans l’ATP. L’oxygène ¹⁸O est initialement dans le pont β–γ. Lors du transfert réversible du phosphoryle γ au carboxylate latéral du glutamate, la liaison entre cet oxygène et le phosphore γ se rompt. Le ¹⁸O reste sur le phosphate β de l’ADP, associé à l’enzyme. Une réorientation de ce phosphate permet à chacun de ses trois oxygènes terminaux de reformer le pont à la réaction inverse. Dans l’ATP régénéré, le ¹⁸O peut donc occuper le pont β–γ ou l’une des deux positions non pontantes sur β. La répartition statistique donne deux tiers de positions non pontantes, en accord avec les 67 % observés.

La coupure et la reformation de l’ATP interviennent en l’absence d’ammoniac et s’accordent avec la formation préalable d’un **γ-glutamyl phosphate**. Le PA₂LA ressemble à cet intermédiaire, avec un groupement phosphonate stable à la place de la fonction acylphosphate réactive. Il peut occuper le site actif et gêner la fixation ou la transformation du véritable intermédiaire.

En écrivant les fonctions acides sous forme protonée, le γ-glutamyl phosphate a pour formule HOOC–CH(NH₂)–CH₂–CH₂–C(=O)–O–P(=O)(OH)₂. L’ammoniac attaque le carbone du carbonyle activé. En notant R le fragment HOOC–CH(NH₂)–CH₂–CH₂–, l’adduit tétraédrique s’écrit R–C(O⁻)(NH₃⁺)–O–P(=O)(OH)₂. Après transferts de protons et élimination du phosphate, le carbonyle se reforme et **la glutamine porte le groupement latéral –C(=O)–NH₂**.

### Q3

#### Solution

L’histidine et le tryptophane incorporent de l’azote issu de la glutamine. Celle-ci alimente aussi la synthèse du noyau purique de l’AMP, l’amination de l’UTP en CTP, la formation du carbamoyl-phosphate et celle de la glucosamine-6-phosphate. L’alanine et la glycine reflètent plus indirectement l’état des réserves d’azote organique. L’AMP renseigne aussi sur l’état énergétique. Quand ces métabolites s’accumulent, leur action sur la GS constitue une **rétro-inhibition par plusieurs branches du métabolisme azoté**. En milieu riche en ammonium, le recours majoritaire à la GDH permet d’incorporer l’azote sans la dépense d’ATP propre à la GS.

### Q4

#### Solution

L’histidine, le tryptophane et l’AMP laissent respectivement 80 %, 70 % et 60 % de l’activité initiale. Ensemble, ils en laissent 34 %. Si chaque effecteur retranche la même fraction de l’activité restante qu’en présence de lui seul, l’activité relative attendue vaut

$$
a_{\mathrm{rel}}=(0{,}80)(0{,}70)(0{,}60)
$$

$$
a_{\mathrm{rel}}=0{,}336
$$

L’expérience est compatible avec des **inhibitions cumulatives approximativement indépendantes** aux concentrations testées. Un modèle est celui de sites de liaison distincts, permettant à plusieurs effecteurs d’être fixés simultanément sur la GS. Le tableau renseigne sur l’effet fonctionnel combiné, avec une seule mesure du mélange.

### Q5

#### Solution

La GSi, peu active et sensible aux inhibiteurs, absorbe davantage dans l’UV que la GSs, active et insensible aux inhibiteurs testés. Les deux spectres se rapprochent au-delà d’environ 285 nm. Le maximum du spectre différentiel vers 260–265 nm évoque un chromophore nucléotidique. La persistance de la différence après traitement acide ou basique est compatible avec **une modification covalente stable dans les conditions de l’essai**. À ce stade, un changement conformationnel affectant les chromophores de la protéine ou la fixation très stable d’un ligand reste envisageable.

Une phosphorylation réversible peut modifier l’activité d’une enzyme, comme pour la glycogène phosphorylase. Une acétylation peut modifier la charge d’une lysine et les interactions de l’enzyme. Une protéolyse limitée peut activer irréversiblement un précurseur, comme le trypsinogène converti en trypsine.

### Q6

#### Solution

- La transcription, la stabilité de l’ARNm et la traduction règlent la quantité d’enzyme produite.
- La protéolyse, ainsi que la dilution lors de la croissance, règlent la quantité d’enzyme disponible.
- L’expression de différentes isoenzymes permet d’adapter la catalyse aux conditions du milieu.
- Le transport et le métabolisme modulent les concentrations en substrats, produits et cofacteurs.
- Le pH, l’état rédox ou l’association à une autre protéine peuvent modifier la fraction d’enzyme active.

### Q7

#### Solution

Après purification, le ¹⁴C reste associé à la GS, dont les propriétés deviennent celles de la GSi. Le carbone marqué appartient à la partie organique de l’ATP. On propose donc le transfert à la GS d’un fragment organique issu de l’ATP, probablement **un groupement adénylyle (AMP)**. L’expérience relie cette incorporation à la perte d’activité et à la sensibilité aux inhibiteurs. La libération ultérieure d’AMP par la phosphodiestérase confirme l’adénylylation.

### Q8

#### Solution

L’ATase transfère le groupement adénylyle de l’ATP à la GSs et libère du pyrophosphate. L’ATdase retire ce groupement de la GSi et redonne de la GSs. La réaction bactérienne de désadénylylation peut se faire par phosphorolyse avec formation d’ADP. La phosphodiestérase de venin réalise une autre réaction, qui libère l’AMP et rétablit le spectre et les propriétés de la GSs. Le fractionnement révèle les deux activités et laisse ouverte la question de leur support protéique. La présence d’ATP et d’UTP dans le mélange ne suffit pas à établir leur rôle dans la réaction d’ATdase.

La figure 3 montre une forte stimulation de l’ATdase par l’α-cétoglutarate, avec une activité proche du maximum vers 15–20 mmol·L⁻¹. Dans la figure 4, la glutamine abaisse l’activité à environ 20 % dès 1 mmol·L⁻¹. **Quand l’α-cétoglutarate est relativement abondant et la glutamine rare, la désadénylylation accroît l’activité de la GS. L’accumulation de glutamine freine cette réactivation.**

## B. L’opéron *glnALG* et sa régulation

### Q9

#### Solution

Les cinq paires de flèches opposées repèrent des répétitions inversées imparfaites en amont du promoteur. Leur symétrie est compatible avec la fixation d’une protéine régulatrice dimérique. La flèche ondulée part du site d’initiation +1 et donne le sens de la transcription.

Un promoteur dépendant du facteur bactérien σ⁷⁰ présente classiquement une boîte −35 de consensus TTGACA et une boîte −10 de consensus TATAAT (boîte de Pribnow). Pour *glnAp2*, les motifs repérés sont dans les régions −24 et −12, avec des doublets caractéristiques GG et GC. **Ce promoteur fait intervenir un facteur σ différent, σ⁵⁴, et son activation requiert un régulateur.** La séquence +1 à +79 est transcrite et constitue la région 5′ non traduite de l’ARNm de *glnA*. La traduction commence au codon situé à partir de +80.

### Q10

#### Solution

Les pistes 1 et 2 sont des repères de séquence (coupures en G et en G ou A). On compare la piste 3, digestion par la DNase I sans NRI, à la piste 4, digestion avec NRI purifiée. Le profil change dans plusieurs des régions 1 à 5, avec des bandes atténuées et des coupures qui persistent ou s’accentuent. L’atténuation traduit une protection locale de l’ADN par la protéine fixée. **NRI interagit directement avec plusieurs régions en amont de *glnA*.** Une titration serait nécessaire pour classer précisément l’affinité des sites.

Pour tester l’implication de *ntrA* et *ntrC*, on peut comparer, dans les mêmes conditions d’azote, l’expression d’une fusion transcriptionnelle *glnAp2–lacZ* dans une souche témoin, deux souches où l’un ou l’autre gène est inactivé, puis les souches complémentées par l’allèle fonctionnel correspondant. On peut aussi mesurer l’ARNm de *glnA*. Une perte d’expression suivie d’une restauration par complémentation établit le rôle du gène dans la régulation.

### Q11

#### Solution

```text
Plasmide 1   promoteur de glnA → lacZ → β-galactosidase
Plasmide 2   promoteur lacUV5  → lacZ → β-galactosidase
```

Les deux plasmides portent le même rapporteur. Dans les extraits S30 *ntrA*⁺, l’ajout de NRI fait passer l’activité du plasmide 1 de 390 à 31 780 unités et modifie peu celle du témoin. Dans les extraits *ntrA*⁻, l’activité du plasmide 1 reste faible avec ou sans NRI, alors que le témoin reste fortement exprimé. Dans l’essai direct de transcription du tableau II, avec le cœur E et NRI, gpntrA favorise le plasmide 1 (1 280 contre 40 avec σ⁷⁰), tandis que σ⁷⁰ favorise le plasmide 2 (550 contre 20 avec gpntrA).

Dans la figure 7, le transcrit spécifique de 509 nucléotides est visible aux pistes 1 et 9 à 11, qui reçoivent E, gpntrA et NRI. Les pistes 2 à 4 et 8 ne présentent pas cette bande spécifique. Dans les pistes 5 à 7, l’holoenzyme à σ⁷⁰ peut initier sur d’autres promoteurs du fragment cloné ou du plasmide. Des sites de départ et d’arrêt multiples et des transcrits de différentes longueurs expliquent la traînée.

**GpntrA est le facteur σ⁵⁴, qui confère au cœur de l’ARN polymérase la spécificité pour *glnAp2*. NRI est l’activateur qui agit sur ce promoteur avec l’holoenzyme à σ⁵⁴.**

### Q12

#### Solution

À chaque arrêt de la réaction, les transcrits les plus longs viennent des premières initiations. Ils délimitent le front supérieur du gel. Les initiations plus tardives et les pauses d’élongation produisent des ARN plus courts, répartis en une traînée vers le bas.

On repère la limite supérieure du signal avec les marqueurs et on estime une vitesse d’élongation par la pente de la longueur maximale $L_{\max}$ en fonction de la durée.

$$
v\simeq\frac{L_{\max}(t_2)-L_{\max}(t_1)}{t_2-t_1}
$$

Le front est de l’ordre de 1 000 nucléotides à 4 min et de 3 000 nucléotides à 20 min.

$$
v\simeq\frac{3\,000-1\,000}{20-4}\ \mathrm{nt\,min^{-1}}
$$

$$
\boxed{v\simeq 1{,}3\times 10^2\ \mathrm{nt\,min^{-1}}}
$$

C’est une estimation à 23 °C avec l’holoenzyme à σ⁷⁰. À 4 min, la figure 8 montre déjà des ARN de plus de 509 nucléotides. Dans les conditions propres à la figure 7, à 37 °C, le transcrit attendu se voit dès 1 min (piste 9). **Les 4 min choisies sont suffisantes.**

### Q13

#### Solution

Dans la figure 9A, une préincubation plus longue avec NRII avant l’ajout d’UTP augmente la quantité de transcrit de 309 nucléotides. Les durées de transcription étant identiques, un état plus actif s’établit avant l’initiation. Dans la figure 9B, le prétraitement de NRI avec NRII et les nucléotides augmente le signal dès les préincubations courtes. **NRII prépare une forme de NRI plus apte à activer la transcription**, ce qui suggère une modification de NRI. NRII est présent pendant la transcription dans les deux séries.

### Q14

#### Solution

Le mutant Δ*glnF*208 a une activité GS inférieure à 10 unités dans le milieu supplémenté. Sa très faible capacité de synthèse de glutamine explique un besoin en glutamine exogène. On prévoit donc un **mutant auxotrophe pour la glutamine**. La comparaison de la croissance avec et sans apport de glutamine permettrait de vérifier ce besoin.

### Q15

#### Solution

Chez le sauvage, l’activité GS, indicatrice ici de la transcription de *glnA*, passe de 1 365 en milieu limitant Ggln à 40 en LBgln. Les mutants simples précisent la contribution de chaque protéine.

- Δ*glnG* perd la forte induction et Δ*glnF* garde une activité très faible. NRI et gpntrA sont nécessaires à la forte expression.
- Δ*glnB* conserve l’induction en Ggln et exprime davantage la GS en GNgln (540 contre 154). PII contribue à la répression en milieu riche.
- Δ*glnD* induit peu la GS en Ggln (337). GlnD favorise l’induction en situation de limitation.
- Δ*glnL* conserve une forte induction en Ggln et est partiellement déréprimé en GN (570 contre 200). NRII contribue à la répression dans ce milieu. L’induction conservée en Ggln indique une voie d’activation possible en l’absence de NRII.

Chez les doubles mutants, Δ*glnG* ou Δ*glnF* masque la dérépression due à Δ*glnB*. Il faut donc NRI et gpntrA pour exprimer cette dérépression. En GLBgln, Δ*glnL* ramène l’effet de Δ*glnB* de 371 à 46. En Ggln, Δ*glnL* supprime le défaut d’induction de Δ*glnD* (1 583 contre 337). Δ*glnB* atténue également ce défaut en Ggln et le double Δ*glnB* Δ*glnD* est déréprimé en milieu riche. Ces dépendances sont cohérentes avec un relais **GlnD → PII → NRII → NRI**, ce dernier agissant sur la transcription avec gpntrA. Il s’agit de **relations d’épistasie ou de suppression**, qui dépendent ici du milieu.

### Q16

#### Solution

NRII2302 active constitutivement l’expression de *glnA*. Son emploi facilite l’étude de l’étape d’activation en limitant l’influence du contrôle exercé normalement sur NRII. NRII étant codée par *glnL*, c’est à ce gène que se rapporte ici l’allèle de la protéine NRII2302.

Le signal du transcrit augmente nettement quand la préincubation comprend de l’ATP, seul ou avec CTP et GTP. Le signal est bien plus faible si l’ATP manque pendant cette étape. Les quatre nucléotides sont ensuite présents dans toutes les réactions de transcription. **L’ATP suffit parmi les nucléotides à la préactivation efficace de NRI par NRII2302.** Un rôle de donneur de phosphate est compatible avec ces résultats.

### Q17

#### Solution

La coloration du gel montre une bande de NRI comparable dans toutes les pistes. L’autoradiographie ne détecte pas de marquage de NRI avec [α-³²P]ATP (piste 1). Avec [γ-³²P]ATP, la bande marquée de NRI apparaît et augmente au cours du temps en présence de NRII2302 (pistes 2 à 5). Elle reste indétectable sans NRII2302 (pistes 6 à 9). **NRII2302 permet la phosphorylation de NRI à partir du phosphate terminal γ de l’ATP.** Le mutant constitutif rend cette modification plus aisée à suivre dans ces conditions.

### Q18

#### Solution

- **Pistes 1 à 3.** NRII est radioactive lorsqu’elle est incubée seule avec de l’ATP marqué. Le signal s’accroît lorsque davantage de NRII est déposée. NRII s’autophosphoryle et le marquage en γ suit le phosphoryle terminal transféré.
- **Pistes 4 et 5.** Avec l’ATP seul, NRI ne présente pas de bande radioactive. Quand NRII est présente, NRI devient fortement radioactive et la bande de NRII est plus faible que dans la piste 3 à la même concentration de NRII.
- **Piste 6.** Quand les protéines préincubées séparément sont mélangées, un signal apparaît sur NRI et la bande de NRII faiblit par rapport à la piste 2, qui contient la même concentration de NRII. Cela suggère un **relais du phosphoryle de l’ATP vers NRII, puis de NRII vers NRI**. L’ATP libre demeure dans ce mélange. La figure 13 teste le transfert après son élimination.

### Q19

#### Solution

Aux pistes 8 à 13, la NRII préalablement marquée est mise en présence d’ADP. Son marquage s’atténue au cours du temps, surtout avec Mg²⁺ (pistes 11 à 13). Une interprétation est la réaction inverse de l’autophosphorylation, qui transfère le phosphoryle de NRII à l’ADP. L’autoradiographie de la fraction protéique indique la perte du marqueur. Il faudrait identifier le produit soluble pour établir la reformation d’ATP.

La piste 1 montre la NRII marquée après retrait de l’ATP libre. Dans les pistes 2 à 7, l’arrivée du marquage sur NRI et sa disparition progressive de NRII témoignent d’un transfert direct. La comparaison des pistes 2–4 (EDTA) et 5–7 (MgCl₂) montre que **Mg²⁺ favorise fortement le transfert**. Le ³²P est retrouvé sur une histidine de NRII et un aspartate de NRI. La liaison phosphoramidate P–N de la τ-phosphohistidine est acidolabile, ce qui explique la perte rapide du ³²P à pH bas. Cette phosphorylation de l’azote de l’imidazole est caractéristique des histidine kinases.

**NRII est l’histidine kinase et NRI le régulateur de réponse d’un système à deux composants.** Des couples comparables sont EnvZ/OmpR pour la réponse à l’osmolarité et PhoR/PhoB pour la réponse à la limitation en phosphate.

### Q20

#### Solution

En figure 14a, la phosphorylation change peu la liaison de NRI au site 1 seul. En 14b, avec les sites 1 et 2 adjacents, la liaison mesurée est supérieure à celle que prédit le modèle de fixation indépendante. La liaison présente donc déjà une coopérativité positive. En 14c, la phosphorylation décale encore la courbe à deux sites vers les faibles concentrations de NRI. **La phosphorylation accroît surtout la fixation coopérative de NRI sur les sites adjacents.** Elle favorise ainsi l’occupation de la région activatrice à faible concentration de NRI.

## C. Les fractions PI et PII

### Q21

#### Solution

Pour chaque fraction, on suit l’adénylylation en ajoutant de la GSs et de l’ATP dont la partie adénosine est marquée, puis en mesurant le marquage associé à la GS. Pour la désadénylylation, on part d’une GSi portant un adénylyle marqué et on suit la perte de ce marqueur. Pour chaque sens, les fractions sont testées avec les mêmes cofacteurs et, au besoin, avec un apport standard de PII sous la forme appropriée. Un essai sans fraction donne le bruit de fond de chaque mesure. La baisse d’activité de la GSs et la réactivation de la GSi fournissent des lectures fonctionnelles complémentaires.

**Les deux activités se retrouvent dans PI**, quelle que soit la méthode de séparation, ce qui suggère une enzyme bifonctionnelle (GlnE chez *E. coli*) ou une association stable. PII, isolable à part, intervient dans leur régulation.

### Q22

#### Solution

L’ajout du mélange PI et PII préincubé fait passer l’activité ATdase de 3,4 à 18,7 pmol·min⁻¹. Avec de la GS dans la préincubation, le résultat est pratiquement identique, de 3,5 à 18,7 pmol·min⁻¹. Les autres combinaisons restent proches du niveau basal. **Dans les conditions du tableau IV, PI et PII doivent donc être présentes ensemble pendant la préincubation pour produire la forte stimulation. La GS peut être apportée au moment de l’essai.**

### Q23

#### Solution

Même sans ajout, le prélèvement contient déjà 7,5 µg de PI et 1,75 µg de PII. Il présente une activité ATdase basale, d’où les ordonnées à l’origine non nulles avant préincubation.

En figure 15A, la préincubation augmente la pente de la relation entre l’activité et la quantité de PI ajoutée. Les deux extrapolations s’annulent au point où la quantité totale de PI serait nulle. La stimulation s’applique aussi à la PI fraîche ajoutée. En figure 15B, les droites parallèles montrent que l’ajout de PII fraîche a le même effet marginal avant et après préincubation, alors que la PII déjà présente dans le prélèvement explique le gain d’activité constant.

Avec le tableau IV, ces résultats suggèrent que **la préincubation produit une forme activatrice de PII, qui stimule l’activité ATdase de PI sur la GS**.

### Q24

#### Solution

En figure 16, l’activité ATdase augmente avec le temps de préincubation, puis tend vers un plateau. À quantité de PI fixée, l’insert montre que l’activité au plateau croît approximativement en proportion de la quantité initiale de PII. Cela s’explique par la conversion progressive d’une quantité initialement limitée de PII en une forme qui stimule l’ATdase. La quantité de forme active gouverne alors l’amplitude du plateau dans le domaine étudié.

Le mélange frais PI et PII stimule l’ATase d’environ un facteur trois. La préincubation atténue cette stimulation de plus de moitié et favorise l’ATdase. La PII-DA isolée porte le ¹⁴C de l’UTP, sans son phosphate γ marqué. La phosphodiestérase ramène PII-DA à l’état PII-AT. L’ensemble indique un transfert d’UMP sur PII et son retrait lors du retour à PII-AT.

**PII-AT, non uridylylée, stimule l’ATase de PI. PII-DA, uridylylée, stimule l’ATdase de PI.** La glutamine freine l’accumulation de PII-DA et favorise indirectement l’état adénylylé, peu actif, de la GS. Les essais sur fractions permettent de suivre cette conversion. L’attribution de l’interconversion à GlnD vient des données qui suivent.

### Q25

#### Solution

- À court terme, l’accumulation de métabolites azotés rétro-inhibe la GS sensible aux effecteurs.
- L’interconversion de PII par GlnD répond à l’équilibre glutamine/α-cétoglutarate. PII oriente l’activité de PI vers l’adénylylation ou la désadénylylation de la GS.
- La quantité de GS dépend de la transcription de *glnA*. La cascade NRII/NRI et l’holoenzyme à σ⁵⁴ commandent l’induction de *glnAp2* et sont reliées à l’état de PII.

**L’activité des enzymes déjà présentes et leur quantité s’ajustent sur des temps différents.** La coordination de ces réglages favorise la capture de l’ammonium en carence et évite une dépense d’ATP superflue quand l’azote abonde.

### Q26

#### Solution

En figure 17A, le marquage de NRI augmente avec NRII puis décroît après l’addition de PII. En B, il continue à augmenter après le même ajout en présence de NRII2302. En C, la bande de transcription spécifique de *glnA* s’affaiblit après l’ajout de PII, tandis qu’en D elle persiste et s’intensifie. Les contrôles privés des régulateurs ne donnent pas de bande spécifique.

**PII favorise la disparition nette de NRI phosphorylée et fait baisser la transcription en présence de NRII sauvage.** On l’explique par une stimulation de l’activité de déphosphorylation dépendante de NRII, avec une possible contribution d’une baisse de l’activité kinase. NRII2302 échappe à ce contrôle dans l’essai, ce qui rend compte de son phénotype d’activation constitutive.

### Q27

#### Solution

En chromatographie d’exclusion (figure 18), le maximum de PII se situe vers 84–85 mL, près du marqueur de 40 kDa. La PII native a donc une masse apparente de l’ordre de 40 kDa. La figure 19 donne 103 résidus de la méthionine initiatrice au codon stop exclu. En utilisant la masse moyenne $m_{\text{résidu}}$ fournie en annexe, on estime la masse d’une chaîne.

$$
M_{\text{chaîne}}\simeq 103\,m_{\text{résidu}}
$$

$$
M_{\text{chaîne}}\simeq 11{,}3\ \mathrm{kDa}
$$

Les 12 435 Da mesurés par spectrométrie de masse sont du même ordre que cette estimation d’une chaîne. Trois chaînes de la masse mesurée représentent 37,3 kDa, une valeur proche de la masse native apparente. **La PII native est oligomérique et les données favorisent un trimère.** La chromatographie mesure indirectement la masse à partir de la taille hydrodynamique, d’où l’intérêt de la vérification à la question suivante.

### Q28

#### Solution

La figure 20 montre quatre mobilités au total. La forme PII-DA initiale disparaît au profit de la PII-AT finale, en passant par deux formes intermédiaires. Sous l’hypothèse d’un site uridylylable par chaîne, les quatre bandes correspondent à **un trimère portant successivement trois, deux, un puis zéro UMP**. La conservation du complexe en électrophorèse native et l’ordre de grandeur des masses de Q27 concordent avec ce modèle.

### Q29

#### Solution

En figure 21A, PII-DA s’accumule dans le système contenant GlnD puis diminue après l’ajout de glutamine. Un apport d’α-cétoglutarate inverse à nouveau le sens de variation. Le rapport entre les deux métabolites oriente donc l’interconversion de PII.

En figure 21B, l’ajout de PII-AT fait décroître NRI phosphorylée, tandis qu’après l’ajout de PII-DA son niveau reste proche du plateau. La forme qui rend compte de l’effet inhibiteur de PII dans la figure 17A est donc **PII-AT**. Lorsque la glutamine abonde, cette forme freine à la fois l’activité de la GS, par son adénylylation, et sa production, par la baisse de NRI phosphorylée. Lorsque l’α-cétoglutarate est relativement abondant, la forme PII-DA prédomine et l’assimilation est favorisée.

## D. Récapitulation

### Q30

#### Solution

```text
Carence en azote : glutamine basse, α-cétoglutarate relativement élevé
  GlnD favorise PII–UMP (PII-DA)
    ├─ PI/GlnE : désadénylylation → GS plus active
    └─ frein de PII-AT levé : NRII peut phosphoryler NRI
        → NRI phosphorylée aux sites amont + ARN polymérase–σ⁵⁴
        → induction de glnAp2 → transcription de glnA, glnL et glnG
  Ammonium incorporé dans la glutamine (GS), puis dans le glutamate (GOGAT)

Azote abondant : glutamine élevée par rapport à l’α-cétoglutarate
  GlnD favorise PII non uridylylée (PII-AT)
    ├─ PI/GlnE : adénylylation → GS moins active
    └─ NRII favorise la déphosphorylation de NRI
        → moindre induction de glnAp2 → synthèse de GS réduite
  Métabolites azotés accumulés → rétro-inhibition de la GS sensible
  GDH → voie majoritaire d’assimilation de l’ammonium
```

*glnA* code la GS, *glnL* code NRII et *glnG* code NRI. La figure 22 indique une expression basale assurée par *glnAp1* pour *glnA* et par *glnLp* pour *glnL* et *glnG*. La glutamine, produite par la GS, signale la disponibilité d’azote organique. L’α-cétoglutarate, squelette carboné consommé par la GOGAT, renseigne sur la disponibilité du carbone à aminer. **Leur disponibilité relative coordonne l’activité et la synthèse de la GS.**

## Bilan

Chez *E. coli*, le contrôle de l’assimilation de l’azote combine la rétro-inhibition de la GS, sa désadénylylation ou son adénylylation par PI, et la transcription de *glnA* sous le contrôle de NRI et de σ⁵⁴. L’état d’uridylylation de PII, ajusté par GlnD, relie les signaux métaboliques à la régulation enzymatique et transcriptionnelle.
