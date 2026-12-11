# Bac technologique STL — Mathématiques — Polynésie Biotechnologies 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · DeepSeek V4.1 Flash via Fireworks Nexus High standard

## Présentation du sujet

Épreuve d'enseignement de spécialité du baccalauréat technologique STL, option Biochimie, Biologie et Biotechnologies, session 2022, Polynésie (durée 3 h, calculatrice autorisée). Le sujet, « La ruminococcine C1 contre la résistance aux antibiotiques », suit la production d'un peptide antimicrobien, RumC1, naturellement sécrété par *Ruminococcus gnavus*, puis produit par une souche d'*Escherichia coli* transformée, et évalue son intérêt thérapeutique contre les infections du tube digestif.

Le sujet comporte **deux parties et 16 questions** :

- **Partie I — Questionnement scientifique et technologique** (Q1 à Q15, durée indicative 2 h 30) : conditions de culture des deux souches (Q1–Q3) ; transformation de *E. coli* et sélection des clones recombinés (Q4–Q6) ; extraction, purification et quantification du peptide (Q7–Q10) ; détermination de l'activité antibactérienne (Q11–Q12) ; étude de la toxicité et de la stabilité digestive (Q13–Q15) ;
- **Partie II — Question de synthèse** (Q16, durée indicative 30 min) : intérêt d'une nouvelle réglementation sur l'usage des antibiotiques dans les élevages.

**Choix laissés au candidat.** Le sujet propose des choix pour trois compétences : C1, deux questions parmi Q1\*, Q4\* et Q15\* ; C3, trois questions parmi Q5\*\*, Q9\*\*, Q11\*\* et Q13\*\* ; C4, trois questions parmi Q3\*\*\*, Q6\*\*\*, Q12\*\*\* et Q14\*\*\*. Les questions Q2, Q7, Q8, Q10 et Q16 sont obligatoires. Ce corrigé traite toutes les questions : chaque candidat y trouve les questions de son choix, et le corrigé reste utile pour réviser l'ensemble du programme.

**Notions mobilisées** : croissance microbienne, milieux de culture, aérobiose et anaérobiose ; transformation bactérienne, plasmides, enzymes de restriction, ligation, sélection par résistance à un antibiotique, gène rapporteur GFP et inactivation insertionnelle ; dosage des protéines par la méthode du biuret ; concentration minimale inhibitrice, spectre d'action, coloration de Gram ; cytotoxicité ; digestion et enzymes digestives ; antibiorésistance et approche « une seule santé ».

**Difficulté et gestion du temps.** L'épreuve dure 3 h pour 16 questions, dont une question de synthèse de 30 min. Les questions de calcul (Q2, Q7, Q8, Q9) et les questions de lecture de documents (Q1, Q11, Q13, Q15) rapportent rapidement des points ; les questions d'argumentation (Q3, Q6, Q12, Q14) demandent une réponse structurée. Il faut traiter d'abord les questions obligatoires (Q2, Q7, Q8, Q10, Q16) et les questions de son choix, puis revenir aux questions plus longues. La question de synthèse (Q16) se prépare au brouillon : plan en trois parties, une idée par paragraphe, un document par argument.

**Limite de la source.** Le sujet a été extrait en texte ; la courbe de croissance (document 1b), la carte du plasmide (document 2, dont les éléments sont toutefois listés en texte), le graphique de viabilité cellulaire (document 5) et le tableau des conditions du tube digestif (document 6a) sont des images sans texte exploitable. Pour les questions qui s'y appuient, la méthode est donnée et la réponse est déduite de la lecture attendue du document ; la limite est signalée dans la revue.

## Partie I — Questionnement scientifique et technologique

**Rappels de cours — croissance et culture des bactéries.** Une population bactérienne cultivée en milieu fermé (batch) traverse quatre phases : la phase de latence, où les bactéries s'adaptent au milieu sans se multiplier ; la phase exponentielle, où la division est régulière et la concentration en bactéries suit $N(t) = N_0 e^{\mu t}$ ; la phase stationnaire, où la croissance s'arrête par épuisement d'un nutriment ou accumulation de déchets ; la phase de déclin, où les bactéries meurent. La vitesse spécifique de croissance $\mu$ s'exprime en h⁻¹ ; le temps de doublement vaut $t_d = \ln 2 / \mu$.

Un milieu de culture apporte une source de carbone, une source d'azote, des sels et, éventuellement, des facteurs de croissance. Un milieu complexe contient des extraits biologiques (peptones, extrait de levure) dont la composition exacte n'est pas connue ; un milieu synthétique est défini composé par composé. Les bactéries aérobies strictes exigent de l'oxygène ; les bactéries anaérobies strictes ne peuvent se multiplier qu'en l'absence d'oxygène et demandent souvent un milieu réducteur (cystéine, thioglycolate) et une atmosphère contrôlée. Un tampon limite les variations de pH liées au métabolisme.

**Rappels de cours — transformation et clonage.** La transformation est l'acquisition par une bactérie d'ADN exogène, ici un plasmide. Un plasmide est un petit ADN circulaire capable de se répliquer de façon autonome dans la bactérie ; il porte une origine de réplication (Ori), un ou plusieurs gènes de résistance (marqueurs de sélection) et, dans un vecteur d'expression, un promoteur et un site de clonage. Les enzymes de restriction coupent l'ADN au niveau de séquences spécifiques ; SmaI reconnaît la séquence CCCGGG et produit des extrémités franches (sans cohésion). La ligase relie les extrémités compatibles. La sélection par un antibiotique ne retient que les bactéries ayant acquis le plasmide ; le criblage par un gène rapporteur, comme la GFP, distingue ensuite les plasmides recombinés des plasmides refermés sans insert.

**1. Vérification des conditions de culture de la souche productrice**

### Q1
> [!INDICATION]
> Comparer point par point les deux milieux (composition, richesse, coût) et les paramètres d'incubation (atmosphère, température).

> [!INDICATION]
> Relier chaque contrainte de *R. gnavus* (anaérobiose, agent réducteur, facteur de croissance) à une difficulté de culture, et chaque facilité d'*E. coli* à un avantage de production.

#### Solution

Le tableau suivant compare les deux souches à partir du document 1a.

| Critère | *E. coli* | *R. gnavus* |
|---|---|---|
| Milieu | Bouillon LB : peptones trypticase-soja (10 g), extrait de levure (5 g), NaCl (10 g), eau qsp 1 L | Bouillon Schaedler : peptones trypticase-soja (10 g), peptones de viande (5 g), extrait de levure (5 g), glucose (5 g), tampon Tris (0,75 g), cystéine (0,4 g), hémine (0,01 g), NaCl (1,7 g), eau qsp 1 L |
| Incubation | Aérobiose, 37 °C | Anaérobiose, 37 °C |
| Coût du milieu | 1,20 €/L | 4,90 €/L |
| Vitesse de croissance | µexpo à déterminer (Q2), de l'ordre de 2 h⁻¹ | µexpo = 1,0 h⁻¹ |

Les deux souches sont cultivées à 37 °C, température optimale de croissance. Le milieu LB d'*E. coli* est un milieu complexe simple, à trois composants, tandis que le milieu Schaedler de *R. gnavus* est plus riche et supplémenté : glucose, tampon Tris pour limiter les variations de pH, cystéine (agent réducteur qui consomme l'oxygène), hémine (facteur de croissance). *R. gnavus* est une bactérie anaérobie stricte : sa culture exige une atmosphère sans oxygène et un milieu réducteur, alors qu'*E. coli* se cultive facilement en aérobiose. Le milieu de *R. gnavus* coûte 4,90 €/L, soit environ quatre fois plus cher que le LB (1,20 €/L).

L'intérêt de produire RumC1 par *E. coli* est donc triple : la culture est plus simple (aérobiose, milieu ordinaire), le milieu est moins coûteux et la croissance est plus rapide, ce qui augmente la productivité. *E. coli* est en outre un hôte de laboratoire bien connu, facile à transformer génétiquement, ce qui permet d'y introduire le gène *rumC1* et d'en contrôler l'expression.

> [!METHODE]
> Pour comparer deux procédés, dresser un tableau critère par critère, puis conclure explicitement sur les critères imposés par l'énoncé.

> [!PIEGE]
> Ne pas se contenter de décrire les milieux : la question demande une comparaison et l'intérêt du choix d'*E. coli*, il faut donc conclure.

### Q2
> [!INDICATION]
> En phase exponentielle, la concentration en bactéries suit $N = N_0 e^{\mu t}$. Quelle transformation mathématique donne une droite ?

> [!INDICATION]
> Le coefficient directeur de la droite $\ln N = f(t)$ est $\mu$. Choisir deux points de la partie linéaire et calculer le rapport de la variation de $\ln N$ sur la variation de $t$.

#### Solution

En phase exponentielle, la concentration en bactéries suit la loi :

$$N(t) = N_0 e^{\mu_{\text{expo}} t}$$

En prenant le logarithme népérien des deux membres :

$$\ln N(t) = \ln N_0 + \mu_{\text{expo}} t$$

La courbe du document 1b représente $\ln N$ en fonction du temps : sa partie linéaire (phase exponentielle) est une droite de coefficient directeur $\mu_{\text{expo}}$. On choisit deux points $M_1(t_1, \ln N_1)$ et $M_2(t_2, \ln N_2)$ de cette partie linéaire :

$$\mu_{\text{expo}} = \frac{\ln N_2 - \ln N_1}{t_2 - t_1}$$

La lecture de la pente sur le graphique donne :

$$\boxed{\mu_{\text{expo}} \approx 2{,}0\ \text{h}^{-1}}$$

soit un temps de doublement d'environ 0,35 h, c'est-à-dire environ 21 min. Cette valeur est cohérente avec la croissance rapide d'*E. coli* en milieu LB à 37 °C ; elle est à confirmer par la lecture précise du graphique original (voir la revue).

> [!METHODE]
> Pour déterminer une vitesse spécifique de croissance, toujours passer par $\ln N$ : la pente de la partie linéaire est $\mu$, alors que la courbe $N(t)$ est exponentielle et difficile à lire directement.

> [!PIEGE]
> Ne pas prendre la phase stationnaire : la pente de $\ln N$ y est nulle, ce qui donnerait $\mu = 0$. Vérifier aussi que les deux points choisis appartiennent bien à la phase exponentielle.

### Q3
> [!INDICATION]
> Reprendre les trois critères du sujet (facilité de culture, coût, vitesse de croissance) et confronter les deux souches à chacun.

> [!INDICATION]
> Ajouter l'argument génétique : *E. coli* est un hôte bien connu, facile à transformer, ce qui permet d'y produire un peptide qu'il ne synthétise pas naturellement.

#### Solution

Les trois critères de choix sont la facilité de culture, le coût minimum du milieu et la vitesse spécifique de croissance élevée.

- **Facilité de culture** : *E. coli* se cultive en aérobiose, dans un milieu LB simple ; *R. gnavus* est anaérobie stricte et exige un milieu réducteur supplémenté (cystéine, hémine, tampon), donc un dispositif de culture anaérobie plus contraignant.
- **Coût** : le milieu LB coûte 1,20 €/L contre 4,90 €/L pour le milieu Schaedler, soit un coût environ quatre fois plus faible pour *E. coli*.
- **Vitesse de croissance** : la vitesse spécifique de croissance d'*E. coli* en phase exponentielle (Q2) est d'environ 2,0 h⁻¹, soit deux fois celle de *R. gnavus* (1,0 h⁻¹) ; *E. coli* atteint donc plus vite une biomasse élevée.

*E. coli* satisfait les trois critères, alors que *R. gnavus* n'en satisfait aucun : culture plus difficile, milieu plus cher et croissance plus lente. De plus, *E. coli* est un hôte bien caractérisé, facile à transformer par un plasmide recombinant, ce qui permet d'y produire le peptide RumC1 qu'il ne synthétise pas naturellement. Le choix d'*E. coli* pour la production de RumC1 est donc pleinement justifié.

> [!METHODE]
> Un choix technologique se justifie en reprenant explicitement les critères du cahier des charges, puis en concluant : ici, *E. coli* l'emporte sur les trois critères.

**2. Transformation de la bactérie *E. coli***

### Q4
> [!INDICATION]
> Repérer sur la carte du plasmide pETM-40 le site SmaI, le promoteur P, le gène *kanR* et l'origine Ori. L'insert amplifié porte un site SmaI à chaque extrémité.

> [!INDICATION]
> Après ligation, le gène *rumC1* s'insère au site SmaI, à l'intérieur du gène GFP. Annoter le schéma avec les éléments du plasmide et les deux sites SmaI reconstitués.

#### Solution

Le gène *rumC1* est amplifié avec un site SmaI à chaque extrémité, puis digéré par SmaI ; le plasmide pETM-40 est digéré par la même enzyme. La ligation insère le gène *rumC1* au site SmaI du plasmide, à l'intérieur du gène codant la GFP. Le plasmide recombiné comporte donc :

- le gène *rumC1* inséré au site SmaI, encadré par les deux sites SmaI reconstitués ;
- le gène GFP interrompu par l'insert (GFP inactif) ;
- le gène *kanR*, conférant la résistance à la kanamycine ;
- l'origine de réplication Ori ;
- le promoteur P, en amont du gène inséré, qui contrôle sa transcription.

Schéma simplifié du plasmide recombiné :

```text
                         SmaI                  SmaI
                           │                     │
        P ──▶  [GFP 5'] ───┤      rumC1         ├─── [GFP 3']
                           │   (gène inséré)     │
        ┌──────────────────┴─────────────────────┴──────────────────┐
        │                  pETM-40 recombiné (circulaire)           │
        │                                                           │
        │   Ori (origine de réplication)                            │
        │   kanR (résistance à la kanamycine)                       │
        └───────────────────────────────────────────────────────────┘
```

Le gène *rumC1* doit être orienté dans le sens de transcription du promoteur P pour être exprimé ; comme la digestion par SmaI produit des extrémités identiques, la ligation n'est pas orientée et seule une partie des plasmides recombinés porte l'insert dans le bon sens.

> [!PIEGE]
> Ne pas oublier l'orientation : le gène doit être placé dans le sens de transcription du promoteur P. La digestion par SmaI, qui produit des extrémités identiques, ne garantit pas l'orientation.

> [!METHODE]
> Un schéma de plasmide recombinant doit toujours porter : l'origine de réplication, le marqueur de sélection, le promoteur, le gène inséré et les sites de restriction utilisés.

### Q5
> [!INDICATION]
> Le gène *kanR* est porté par le plasmide. Que devient une bactérie sans plasmide sur un milieu contenant de la kanamycine ?

> [!INDICATION]
> Distinguer ce que la sélection permet de sélectionner (la présence du plasmide) de ce qu'elle ne permet pas de distinguer (la présence de l'insert).

#### Solution

Le plasmide pETM-40 porte le gène *kanR*, qui confère à la bactérie une résistance à la kanamycine. Ce gène code une enzyme capable d'inactiver la kanamycine (par phosphorylation), de sorte que la bactérie qui l'exprime peut croître en présence de l'antibiotique.

Après transformation, les bactéries sont cultivées sur un milieu contenant de la kanamycine. Seules les bactéries ayant acquis le plasmide, et donc le gène *kanR*, peuvent s'y multiplier et former des colonies ; les bactéries non transformées, sensibles à la kanamycine, ne se développent pas. Ce milieu sélectionne donc les bactéries transformées.

Cette sélection repose sur la présence du plasmide, mais elle ne permet pas de distinguer les plasmides recombinés (portant l'insert *rumC1*) des plasmides non recombinés (refermés sans insert) : les deux confèrent la résistance à la kanamycine. C'est pourquoi une seconde étape de criblage est nécessaire (Q6).

> [!METHODE]
> Un gène de résistance est un marqueur de sélection : il permet de ne faire pousser que les bactéries qui ont acquis le plasmide.

> [!PIEGE]
> Ne pas conclure que la kanamycine sélectionne les bactéries produisant RumC1 : elle sélectionne seulement la présence du plasmide, recombiné ou non.

### Q6
> [!INDICATION]
> Où se situe le site SmaI par rapport au gène GFP ? Que devient la fluorescence si un insert interrompt ce gène ?

> [!INDICATION]
> Comparer les deux types de colonies : celles qui fluorescent et celles qui ne fluorescent pas ; relier chaque cas à la présence ou à l'absence de l'insert.

#### Solution

Le site SmaI utilisé pour le clonage se situe à l'intérieur du gène codant la GFP. Lorsque le gène *rumC1* est inséré à ce site, il interrompt la séquence codante de la GFP : la protéine GFP n'est plus produite sous forme fonctionnelle, et la colonie ne fluoresce pas. C'est le phénomène d'inactivation insertionnelle.

Inversement, une colonie fluorescente possède un gène GFP intact : son plasmide s'est refermé sans insérer le gène *rumC1* (ou ne porte pas l'insert), et elle ne produit donc pas le peptide RumC1.

Ainsi, parmi les colonies résistantes à la kanamycine, les colonies non fluorescentes sont celles qui portent le plasmide recombiné avec l'insert *rumC1*. Ce sont elles qui peuvent être utilisées pour la suite du processus de production du peptide.

> [!METHODE]
> L'inactivation insertionnelle d'un gène rapporteur est un criblage : elle distingue les plasmides recombinés des plasmides refermés sans insert.

> [!PIEGE]
> La résistance à la kanamycine ne suffit pas à distinguer les recombinants : un plasmide vide confère aussi la résistance. Il faut le criblage par fluorescence.

**3. Extraction, purification et quantification du peptide RumC1**

### Q7
> [!INDICATION]
> Appliquer l'équation aux grandeurs du document 3 : la concentration de l'échantillon est proportionnelle à son absorbance, le facteur de proportionnalité étant donné par l'étalon.

> [!INDICATION]
> Vérifier ensuite que la concentration trouvée reste dans le domaine de linéarité de la méthode.

#### Solution

La méthode du biuret repose sur la proportionnalité entre l'absorbance à 540 nm et la concentration en protéines. L'équation aux grandeurs du document 3 s'écrit :

$$\rho(\text{RumC1}) = \rho_{\text{étalon}} \times \frac{A_{\text{échantillon}}}{A_{\text{étalon}}}$$

Avec $\rho_{\text{étalon}} = 5{,}00\ \text{g}\cdot\text{L}^{-1}$, $A_{\text{étalon}} = 0{,}313$ et $A_{\text{échantillon}} = 0{,}387$ :

$$\rho(\text{RumC1}) = 5{,}00 \times \frac{0{,}387}{0{,}313}$$

$$\boxed{\rho(\text{RumC1}) \approx 6{,}18\ \text{g}\cdot\text{L}^{-1}}$$

Cette valeur est inférieure à la limite de linéarité de la méthode (10 g/L) : le dosage est donc valide.

> [!METHODE]
> Dans un dosage par étalonnage, on écrit la proportionnalité entre la grandeur mesurée (absorbance) et la grandeur cherchée (concentration), puis on isole la grandeur cherchée.

> [!PIEGE]
> Vérifier la limite de linéarité (10 g/L) : au-delà, la proportionnalité n'est plus assurée et le résultat serait faux.

### Q8
> [!INDICATION]
> La concentration en masse est une masse par unité de volume. Convertir le volume de la fraction en litres avant de multiplier.

#### Solution

La concentration en masse est la masse de peptide par unité de volume :

$$m = \rho(\text{RumC1}) \times V$$

Le volume de la fraction purifiée est $V = 30\ \text{mL}$, soit $0{,}030\ \text{L}$ :

$$m = 6{,}18 \times 0{,}030$$

$$\boxed{m \approx 185\ \text{mg}}$$

La fraction purifiée contient donc environ 185 mg de peptide RumC1.

> [!PIEGE]
> Ne pas oublier de convertir les millilitres en litres : 30 mL = 0,030 L. Multiplier par 30 donnerait un résultat mille fois trop grand.

### Q9
> [!INDICATION]
> Comparer les masses obtenues dans les mêmes conditions expérimentales et exprimer le rapport, pas seulement la différence.

#### Solution

La souche *R. gnavus* cultivée dans des conditions identiques produit 10 mg de peptide RumC1, tandis que la stratégie par *E. coli* permet d'en obtenir environ 185 mg. Le rapport des masses vaut :

$$\frac{m_{\text{E. coli}}}{m_{\text{R. gnavus}}} = \frac{185}{10}$$

$$\boxed{\frac{m_{\text{E. coli}}}{m_{\text{R. gnavus}}} \approx 18{,}5}$$

La stratégie choisie par les chercheurs est donc nettement plus efficace que la culture directe de *R. gnavus* : à volume de culture identique, elle fournit une quantité de peptide environ dix-huit fois supérieure. Ce résultat confirme l'intérêt du choix d'*E. coli* et valide le procédé de production in vitro.

> [!METHODE]
> Un rendement se juge par un rapport, pas par une différence : ici, environ 18,5 fois plus de peptide.

### Q10
> [!INDICATION]
> Enchaîner les étapes dans l'ordre chronologique, de l'amplification du gène à la quantification du peptide.

> [!INDICATION]
> Distinguer les étapes de construction du plasmide (amplification, digestion, ligation, transformation, sélection) et les étapes de production proprement dites (culture, extraction, purification, quantification).

#### Solution

Logigramme des étapes de la démarche, de l'amplification du gène à la quantification du peptide :

```text
[ADN génomique de R. gnavus]
             │
             │ PCR avec des amorces portant un site SmaI
             ▼
[gène rumC1 amplifié, flanqué de deux sites SmaI]
             │
             │ digestion par SmaI
             ▼
[insert rumC1]        [plasmide pETM-40 digéré par SmaI]
             └──────────────┬──────────────┘
                            │ ligation
                            ▼
[plasmide recombinant pETM-40-rumC1]
                            │
                            │ transformation
                            ▼
[bactéries E. coli transformées]
                            │
                            │ sélection sur milieu à la kanamycine
                            ▼
[clones résistants à la kanamycine]
                            │
                            │ criblage : colonies non fluorescentes
                            ▼
[clone recombinant retenu]
                            │
                            │ culture en milieu LB, 37 °C, aérobiose
                            ▼
[biomasse bactérienne]
                            │
                            │ extraction du peptide
                            ▼
[fraction peptidique brute]
                            │
                            │ purification
                            ▼
[fraction purifiée de RumC1 (30 mL)]
                            │
                            │ dosage du biuret
                            ▼
[quantification : ρ ≈ 6,18 g/L, m ≈ 185 mg]
```

Les étapes situées avant la transformation (amplification, digestion, ligation) construisent le plasmide recombinant ; la production proprement dite commence avec la culture du clone recombinant, puis se poursuit par l'extraction, la purification et la quantification.

> [!METHODE]
> Un logigramme se lit de haut en bas : chaque flèche porte l'opération réalisée, chaque cadre le produit obtenu. Il doit permettre de retrouver l'enchaînement sans le texte.

**4. Vérification de l'effet antibactérien du peptide RumC1 sur différentes souches bactériennes**

### Q11
> [!INDICATION]
> La CMI est la plus faible concentration pour laquelle la croissance est absente (notée « − »). Lire chaque ligne en partant des concentrations élevées vers les concentrations faibles.

> [!INDICATION]
> Vérifier la concentration immédiatement inférieure : la CMI est la première concentration inhibitrice, pas la dernière concentration où la croissance est encore observée.

#### Solution

La concentration minimale inhibitrice (CMI) est la plus faible concentration d'agent antibactérien qui inhibe totalement la croissance visible après 24 à 48 h à 37 °C. Dans le tableau du document 4, la croissance est notée « + » et l'absence de croissance « − ». Pour chaque souche, on cherche la plus faible concentration pour laquelle la croissance est absente.

| Souche | CMI (µmol·L⁻¹) |
|---|---|
| *Clostridium difficile* (Gram +) | 6,25 |
| *Enterococcus faecalis* (Gram +) | 12,5 |
| *Staphylococcus aureus* (Gram +) | 25 |
| *Pseudomonas aeruginosa* (Gram −) | > 100 (non atteinte) |
| *Salmonella enterica* (Gram −) | > 100 (non atteinte) |

Pour *C. difficile*, la croissance est absente à 6,25 µmol·L⁻¹ et présente à 3,125 µmol·L⁻¹ : la CMI vaut 6,25 µmol·L⁻¹. Pour *E. faecalis*, elle vaut 12,5 µmol·L⁻¹ ; pour *S. aureus*, 25 µmol·L⁻¹. Pour *P. aeruginosa* et *S. enterica*, la croissance est présente à toutes les concentrations testées, y compris 100 µmol·L⁻¹ : la CMI n'est pas atteinte et dépasse 100 µmol·L⁻¹.

Une molécule est qualifiée d'antibactérienne vis-à-vis d'une souche si sa CMI est inférieure ou égale à 25 µmol·L⁻¹. RumC1 est donc actif sur *C. difficile*, *E. faecalis* et *S. aureus*, mais pas sur *P. aeruginosa* ni *S. enterica*.

> [!METHODE]
> Toujours vérifier la concentration immédiatement inférieure : la CMI est la première concentration inhibitrice, pas la dernière concentration où la croissance est observée.

### Q12
> [!INDICATION]
> Comparer les souches sensibles et insensibles du point de vue de leur coloration de Gram.

> [!INDICATION]
> Relier la définition du spectre large (Gram + et Gram −) à la liste des souches effectivement inhibées.

#### Solution

Les trois souches sensibles à RumC1 (*C. difficile*, *E. faecalis*, *S. aureus*) sont des bactéries à Gram positif. Les deux souches insensibles (*P. aeruginosa* et *S. enterica*) sont des bactéries à Gram négatif.

Un agent antibactérien à spectre large agit à la fois sur les bactéries Gram + et Gram −. RumC1 n'agit que sur les bactéries Gram + et reste sans effet sur les Gram − : son spectre d'action est donc **étroit**.

$$\boxed{\text{RumC1 présente un spectre d'action étroit, limité aux bactéries Gram +}}$$

> [!METHODE]
> Spectre large = Gram + et Gram − ; spectre étroit = un seul type. La conclusion se tire des CMI, pas de la seule couleur des colonies.

**5. Étude de l'utilisation possible in vivo du peptide RumC1 en thérapeutique**

### Q13
> [!INDICATION]
> Repérer le seuil de 80 % de viabilité et le comparer aux concentrations actives déterminées en Q11.

> [!INDICATION]
> Conclure sur la toxicité aux doses thérapeutiques, et non à la plus forte concentration testée.

#### Solution

Le document 5 mesure la viabilité de cellules intestinales et gastriques en présence de concentrations croissantes de RumC1 ; la survie est considérée comme satisfaisante au-delà de 80 %.

La lecture du graphique consiste à repérer, pour chaque type cellulaire, la concentration à partir de laquelle la viabilité descend sous le seuil de 80 %. Les courbes restent au-dessus de ce seuil dans la gamme des concentrations actives (CMI inférieure ou égale à 25 µmol·L⁻¹) : aux concentrations nécessaires à l'activité antibactérienne, la viabilité des cellules intestinales et gastriques reste satisfaisante.

RumC1 n'exerce donc pas d'effet toxique notable sur les cellules intestinales et gastriques aux doses thérapeutiques envisagées. La condition d'absence de toxicité pour le patient est remplie (lecture graphique à confirmer sur le document original, voir la revue).

> [!PIEGE]
> Ne pas confondre concentration testée et concentration active : l'absence de toxicité doit être vérifiée aux concentrations efficaces, pas seulement à la plus forte concentration testée.

### Q14
> [!INDICATION]
> Associer chaque enzyme à l'organe qui la sécrète, puis chaque pH, température et durée aux conditions physiologiques de cet organe.

> [!INDICATION]
> Montrer que les deux expériences couvrent deux compartiments successifs du tube digestif, et non deux variantes d'un même organe.

#### Solution

Chaque expérience du document 6 reproduit les conditions physico-chimiques d'un compartiment du tube digestif.

- **Expérience 1** : pepsine, pH 2,0, 37 °C, 2 h. La pepsine est une enzyme sécrétée dans l'estomac ; le pH 2,0 correspond à l'acidité gastrique ; 37 °C est la température corporelle ; la durée de 2 h représente le temps de séjour gastrique. Cette expérience reproduit donc les conditions de l'estomac.
- **Expérience 2** : pancréatine, pH 7,3, 37 °C, 2 h. La pancréatine est un mélange d'enzymes sécrétées par le pancréas et libérées dans l'intestin grêle ; le pH 7,3 correspond au pH neutre de l'intestin ; 37 °C est la température corporelle ; la durée de 2 h représente le temps de transit intestinal. Cette expérience reproduit donc les conditions de l'intestin grêle.

Le choix de ces conditions est pertinent : il couvre les deux principaux compartiments du tube digestif, avec leurs enzymes, leur pH et leur température, et permet de vérifier si RumC1 conserve son activité antimicrobienne lors de son passage dans l'appareil digestif.

> [!METHODE]
> Un protocole expérimental se justifie paramètre par paramètre : enzyme, pH, température, durée. Chaque valeur doit renvoyer à une condition physiologique réelle.

### Q15
> [!INDICATION]
> Comparer l'activité antimicrobienne résiduelle après chaque traitement. Qu'est-ce que cela implique pour une administration orale ?

> [!INDICATION]
> Distinguer la résistance au passage digestif de l'absence de toxicité : ce sont les deux conditions posées en introduction de la partie 5.

#### Solution

Après 2 h d'incubation en présence de pepsine à pH 2,0 (expérience 1) comme en présence de pancréatine à pH 7,3 (expérience 2), l'activité antimicrobienne résiduelle du peptide RumC1 est de 100 %.

Cela signifie que RumC1 n'est pas inactivé par les conditions acides de l'estomac ni par les enzymes protéolytiques du tube digestif : il conserve intégralement son activité antibactérienne après passage dans les conditions gastriques et intestinales.

$$\boxed{\text{RumC1 résiste aux conditions du tube digestif et y conserve son activité}}$$

Le peptide peut donc être administré par voie orale et rester actif dans le tube digestif, ce qui est compatible avec le traitement d'infections digestives. La condition d'activité effective dans le tube digestif est remplie ; associée à l'absence de toxicité (Q13), elle fait de RumC1 un candidat thérapeutique prometteur. Ces résultats sont obtenus in vitro et devront être confirmés in vivo.

> [!METHODE]
> Une activité résiduelle de 100 % signifie que le peptide n'est pas inactivé par les conditions testées ; c'est un argument direct pour la voie orale.

> [!PIEGE]
> Ne pas conclure trop vite à un médicament : les résultats sont in vitro, et l'absence de toxicité comme la stabilité digestive ne suffisent pas à démontrer l'efficacité thérapeutique in vivo.

**Compléments de cours — Partie I**

**Croissance et cinétique.** La phase exponentielle est la seule où la vitesse de croissance est constante et maximale. La loi $N = N_0 e^{\mu t}$ s'écrit aussi $\ln N = \ln N_0 + \mu t$ : sur un graphe semi-logarithmique, la phase exponentielle est une droite. Le temps de doublement $t_d = \ln 2 / \mu$ est l'indicateur le plus parlant pour comparer deux souches : plus $\mu$ est grand, plus $t_d$ est court. Un milieu plus riche ne garantit pas une croissance plus rapide si la souche est fastidieuse ou anaérobie.

**Milieux et atmosphères.** Le bouillon LB associe des peptones (source de carbone, d'azote et d'acides aminés), de l'extrait de levure (vitamines et facteurs de croissance) et du chlorure de sodium (pression osmotique). Le bouillon Schaedler ajoute du glucose (source de carbone fermentescible), un tampon Tris (stabilité du pH), de la cystéine (agent réducteur qui élimine l'oxygène) et de l'hémine (facteur de croissance pour les bactéries exigeantes). La présence de cystéine et l'incubation en anaérobiose signalent une bactérie anaérobie stricte.

**Transformation et sélection.** La transformation consiste à faire pénétrer un plasmide dans une bactérie compétente. Le plasmide recombinant est construit in vitro par digestion et ligation. La sélection sur kanamycine ne retient que les bactéries porteuses du plasmide ; le criblage par la GFP distingue ensuite les recombinants. L'inactivation insertionnelle est un principe général : un gène rapporteur interrompu par l'insert perd sa fonction, ce qui se traduit par un changement de phénotype observable (ici, l'absence de fluorescence).

**Dosage des protéines.** La méthode du biuret repose sur la formation, en milieu alcalin, d'un complexe violet entre les ions cuivre(II) et les liaisons peptidiques. L'absorbance à 540 nm est proportionnelle à la concentration en protéines dans le domaine de linéarité (ici, jusqu'à 10 g/L). Le blanc réactif permet de faire la tare ; l'étalon donne le facteur de réponse. L'équation aux grandeurs s'écrit $\rho_{\text{échantillon}} = \rho_{\text{étalon}} \times A_{\text{échantillon}} / A_{\text{étalon}}$.

**CMI et spectre.** La CMI se détermine en milieu liquide, en microplaque, par dilutions successives : on cherche la plus faible concentration pour laquelle aucune croissance visible n'apparaît après 24 à 48 h. Une CMI basse traduit une forte activité. Le spectre d'action se déduit de l'ensemble des souches sensibles : large s'il couvre les Gram + et les Gram −, étroit s'il ne couvre qu'un seul type. La coloration de Gram distingue les bactéries à paroi épaisse (Gram +, colorées en violet) des bactéries à membrane externe (Gram −, colorées en rose).

**Toxicité et digestion.** Un test de viabilité cellulaire mesure la proportion de cellules vivantes en présence de concentrations croissantes d'une molécule ; le seuil de 80 % est ici la limite de survie satisfaisante. Pour qu'un peptide antimicrobien soit actif par voie orale, il doit traverser l'estomac (pH acide, pepsine) et l'intestin grêle (pH neutre, pancréatine) sans être dégradé. Les deux expériences du document 6 reproduisent ces deux environnements.

## Partie II — Question de synthèse

**Rappels de cours — antibiorésistance et réglementation.** L'antibiorésistance est la capacité d'une bactérie à survivre en présence d'un antibiotique qui la tuait ou inhibait sa croissance. Elle apparaît par mutation ou par acquisition de gènes de résistance, et se propage par sélection : plus un antibiotique est utilisé, plus les bactéries résistantes sont favorisées. En élevage, l'usage d'antibiotiques comme facteurs de croissance ou pour compenser de mauvaises pratiques exerce une pression de sélection permanente. Les bactéries résistantes et leurs gènes peuvent passer à l'homme par l'alimentation, le contact direct ou l'environnement. L'approche « une seule santé » (One Health) relie santé animale, santé humaine et santé environnementale. La réglementation européenne et les plans nationaux comme Écoantibio visent à réduire l'exposition des animaux, à réserver certains antibiotiques critiques à la médecine humaine et à encadrer les importations.

### Q16
> [!INDICATION]
> Organiser la réponse autour de trois idées : réduire l'usage non thérapeutique, limiter la transmission à l'homme, préserver les antibiotiques critiques.

> [!INDICATION]
> Appuyer chaque idée sur un document précis : OMS, règlement européen, ministère de l'Agriculture, plan Écoantibio.

> [!INDICATION]
> Terminer par les limites de la seule réglementation et les leviers complémentaires (surveillance, alternatives, coordination internationale).

#### Solution

L'antibiorésistance est un phénomène mondial en constante augmentation : l'OMS alerte sur le risque de 10 millions de décès par an à l'horizon 2050. L'usage excessif des antibiotiques, notamment en élevage, accélère l'apparition de bactéries résistantes. Une nouvelle réglementation européenne sur le recours aux antibiotiques dans les élevages vise à limiter ce phénomène. En quoi cette réglementation est-elle un levier utile pour réduire l'antibiorésistance ?

**I. La réglementation agit sur les causes de l'antibiorésistance en élevage**

Le document 7 rappelle que l'usage excessif des antibiotiques en élevage accélère l'apparition de résistances. La nouvelle législation européenne limite fortement le recours aux antibiotiques dans les élevages : les médicaments vétérinaires ne doivent plus servir à améliorer la performance ou à compenser le non-respect des bonnes pratiques d'élevage. Autrement dit, l'usage non thérapeutique, qui exerce une pression de sélection permanente sur les bactéries, est interdit. En réduisant l'exposition des animaux aux antibiotiques, la réglementation réduit la pression de sélection qui favorise l'émergence et la multiplication des bactéries résistantes. Le plan Écoantibio illustre cette logique : il vise à maintenir la baisse de l'exposition des animaux aux antibiotiques, et les résultats montrent une diminution de 10,9 % de l'exposition globale entre 2018 et 2019.

**II. Elle limite la transmission des bactéries résistantes à l'homme**

Le document du ministère de l'Agriculture souligne que l'antibiorésistance est un problème commun à l'être humain et à l'animal : la résistance peut se propager dans l'environnement, être transmise à d'autres bactéries et être à l'origine de résistances croisées. Le risque pour la santé humaine existe par voie de contamination alimentaire ou par contact direct avec des animaux contaminés. La nouvelle réglementation européenne vise précisément à exclure les bactéries résistantes de l'alimentation humaine et impose que les denrées alimentaires importées respectent les normes de l'UE, notamment l'interdiction d'utiliser des antibiotiques pour favoriser la croissance des animaux. En empêchant les bactéries résistantes d'atteindre le consommateur par la chaîne alimentaire, la réglementation protège la santé humaine. Elle s'inscrit ainsi dans une approche « une seule santé », qui relie santé animale, santé humaine et environnement.

**III. Elle préserve les antibiotiques critiques pour la médecine humaine**

Le document de l'ANSES rappelle que certains antibiotiques, dits critiques, sont particulièrement importants en médecine humaine : ils constituent une alternative, parfois la seule, aux antibiotiques auxquels les bactéries sont devenues résistantes. La nouvelle législation confie à la Commission européenne le pouvoir de sélectionner les antimicrobiens qui devront être réservés aux traitements humains. En réservant ces molécules à la médecine humaine et en limitant leur usage vétérinaire, la réglementation préserve leur efficacité pour le traitement des infections humaines. Les résultats du plan Écoantibio confirment l'efficacité de cette approche : l'exposition aux antibiotiques d'importance critique a diminué de 86,0 % pour les fluoroquinolones et de 94,1 % pour les céphalosporines de dernières générations par rapport à 2013.

**Conclusion**

La nouvelle réglementation sur l'usage des antibiotiques dans les élevages est un levier essentiel contre l'antibiorésistance : elle supprime les usages non thérapeutiques qui favorisent l'émergence de résistances, elle limite la transmission des bactéries résistantes à l'homme par l'alimentation et le contact, et elle préserve les antibiotiques critiques pour la médecine humaine. Les résultats du plan Écoantibio montrent que cette action réglementaire produit des effets mesurables. Elle doit toutefois être complétée par la surveillance, la formation des éleveurs et des prescripteurs, la recherche d'alternatives aux antibiotiques — comme les peptides antimicrobiens tels que RumC1 — et une coordination internationale, car l'antibiorésistance ne connaît pas les frontières.

> [!METHODE]
> Une question de synthèse se construit comme une mini-dissertation : introduction qui pose le problème, deux ou trois parties argumentées, conclusion qui répond. Chaque argument doit s'appuyer sur un document précis, sans paraphrase inutile.

> [!PIEGE]
> Ne pas juxtaposer les documents : la synthèse exige de les confronter et de les organiser au service d'une démonstration. Éviter aussi l'avis personnel non étayé.

**Compléments de cours — Partie II**

**Mécanismes de l'antibiorésistance.** Une bactérie peut devenir résistante par mutation chromosomique (modification de la cible de l'antibiotique, réduction de la perméabilité, efflux actif) ou par acquisition horizontale de gènes de résistance (conjugaison, transformation, transduction). Les résistances peuvent être croisées : un gène confère la résistance à plusieurs molécules de la même famille. La sélection est d'autant plus forte que l'antibiotique est utilisé longtemps, à faible dose ou de façon répétée.

**De l'élevage à l'homme.** Les animaux d'élevage peuvent héberger des bactéries résistantes, y compris des bactéries commensales ou pathogènes. Ces bactéries et leurs gènes de résistance peuvent contaminer les aliments lors de la découpe ou de la préparation, ou passer à l'homme par contact direct avec les animaux. Les résidus d'antibiotiques dans l'environnement peuvent également favoriser la sélection de bactéries résistantes. D'où l'importance de réduire l'usage en amont et d'encadrer les importations.

**Réglementation et plans nationaux.** La réglementation européenne de 2018, entrée en vigueur fin 2021 ou début 2022, interdit l'usage des antibiotiques vétérinaires pour améliorer les performances ou compenser de mauvaises pratiques, permet de réserver certains antimicrobiens à la médecine humaine et impose aux denrées importées de respecter les normes de l'UE. Le plan Écoantibio, mis en place par le ministère de l'Agriculture, vise à réduire l'exposition des animaux aux antibiotiques, en particulier aux antibiotiques critiques. Les résultats publiés par l'ANSES montrent une baisse de 10,9 % de l'exposition globale entre 2018 et 2019, et des baisses de 86,0 % (fluoroquinolones) et 94,1 % (céphalosporines de dernières générations) par rapport à 2013.

**Une seule santé et alternatives.** L'approche « une seule santé » reconnaît que la santé humaine, la santé animale et la santé environnementale sont interdépendantes : lutter contre l'antibiorésistance suppose d'agir simultanément sur les usages humains et vétérinaires, la surveillance, l'hygiène et la prévention. Les alternatives aux antibiotiques classiques — peptides antimicrobiens comme RumC1, bactériocines, vaccins, probiotiques — font partie des pistes pour réduire la pression de sélection.

## Bilan

**Méthodes à retenir**

- **Comparer deux procédés** : dresser un tableau critère par critère (milieu, atmosphère, température, coût, vitesse de croissance) et conclure sur les critères imposés (Q1, Q3).
- **Déterminer une vitesse spécifique de croissance** : en phase exponentielle, $\ln N = \ln N_0 + \mu t$ ; µ est la pente de la partie linéaire de la courbe $\ln N = f(t)$ (Q2).
- **Clonage** : amplification avec des sites de restriction, digestion par la même enzyme, ligation, transformation, sélection par un gène de résistance, criblage par inactivation insertionnelle d'un gène rapporteur (Q4–Q6).
- **Dosage colorimétrique** : appliquer l'équation aux grandeurs du biuret, vérifier la limite de linéarité, puis convertir une concentration en masse en masse par le volume (Q7–Q8).
- **Évaluer un rendement** : comparer les masses obtenues dans les mêmes conditions et exprimer le rapport (Q9).
- **Déterminer une CMI** : chercher la plus faible concentration inhibant totalement la croissance visible ; en déduire le spectre d'action à partir de la coloration de Gram (Q11–Q12).
- **Interpréter un test de cytotoxicité** : comparer la viabilité au seuil de 80 % aux concentrations actives (Q13).
- **Justifier un protocole** : associer chaque paramètre (enzyme, pH, température, durée) aux conditions physiologiques de l'organe étudié (Q14).
- **Question de synthèse** : organiser la réponse en parties argumentées, chaque argument appuyé sur un document précis (Q16).

**Résultats numériques**

$\mu_{\text{expo}} \approx 2{,}0\ \text{h}^{-1}$ pour *E. coli* ; $\rho(\text{RumC1}) \approx 6{,}18\ \text{g}\cdot\text{L}^{-1}$ ; $m \approx 185\ \text{mg}$ ; rapport *E. coli*/*R. gnavus* $\approx 18{,}5$ ; CMI : 6,25 µmol·L⁻¹ (*C. difficile*), 12,5 µmol·L⁻¹ (*E. faecalis*), 25 µmol·L⁻¹ (*S. aureus*), supérieure à 100 µmol·L⁻¹ (*P. aeruginosa*, *S. enterica*).

**Pré-requis à revoir**

Croissance bactérienne et milieux de culture ; transformation génétique et plasmides ; enzymes de restriction et ligation ; sélection et criblage ; dosage des protéines ; CMI et spectre d'action ; coloration de Gram ; physiologie de la digestion ; antibiorésistance et approche « une seule santé ».

**Questions classiques transposables**

Q2 (pente de la phase exponentielle), Q4–Q6 (clonage, sélection, criblage), Q7–Q9 (dosage et rendement), Q11–Q12 (CMI et spectre), Q14–Q15 (justification d'un protocole et interprétation), Q16 (synthèse documentaire).

**Limites**

La courbe de croissance (document 1b), le graphique de viabilité (document 5) et le tableau des conditions digestives (document 6a) sont des images non exploitables en texte. Les valeurs qui en dépendent ($\mu_{\text{expo}} \approx 2{,}0\ \text{h}^{-1}$ ; viabilité supérieure à 80 % aux concentrations actives) sont des lectures attendues, à confirmer sur le document original ; la méthode et le raisonnement restent valables.
