# Bac technologique STL — Biochimie, Biologie et Biotechnologies — Métropole — Antilles-Guyane 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | DeepSeek V4.1 Flash via Fireworks Nexus | high · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/06664ccec8d5fd7fd7e06baa98b2b6263f25f615#diff-b59d26a5639c441dff41946b2a4942e5ea5b96122c529cc1ff8e03b64bac4846) |

## Présentation du sujet

Épreuve de spécialité du baccalauréat technologique STL en **Biochimie, Biologie et Biotechnologies** (BBB), session 2024 (jeudi 20 juin, 3 h, calculatrice en mode examen ou sans mémoire autorisée). Le sujet s'appuie sur un scénario unique de **recherche et développement pharmaceutique** : étudier l'intérêt d'un traitement de l'acné fondé sur le **rééquilibrage du microbiote cutané** plutôt que sur la destruction de *Cutibacterium acnes*. Les compétences évaluées sont réparties en six colonnes (analyser 3 pts, calculer 2 pts, interpréter 4 pts, argumenter 5 pts, synthèse 5 pts, communiquer 1 pt), et le barème se répartit sur **vingt questions** (Q1 à Q20).

Le sujet comporte deux parties :

- **Partie I — Questionnement scientifique et technologique** (Q1 à Q19) : 1. mise en évidence de l'apparition de souches de *C. acnes* résistantes à l'érythromycine (antibiogramme, cible de l'antibiotique, mécanisme de résistance) ; 2. répartition des phylotypes de *C. acnes* au sein du microbiote cutané (métagénomique, dysbiose à l'échelle des phylotypes) ; 3. conséquence du déséquilibre du microbiote (inflammation, TLR, interleukine-1, dosage ELISA) ; 4. bilan argumenté.
- **Partie II — Question de synthèse** (Q20) : liens entre dysbiose et pathologie et stratégies thérapeutiques associées, à partir du dossier « microbiotes humains et santé » (document 8 : microbiote intestinal, transplantation de microbiote fécal, microbiote vaginal).

**Notions mobilisées** : exigences de croissance d'une bactérie et milieux de culture, antibiogramme et diamètres critiques, cible moléculaire d'un antibiotique, résistance génétique, structure bactérienne, microbiote et phylotypes, dysbiose, immunité innée (cellules sentinelles, TLR, cytokines), dosage immunologique ELISA, diagnostic déductif à partir de documents. Les deux questions de calcul (Q2 et Q17) relèvent de la compétence C2, notée sur 2 points au total.

## Partie I — Questionnement scientifique et technologique

### 1. Mise en évidence de l'apparition d'une résistance à l'érythromycine

#### 1.1. Élaboration d'un milieu de culture pour la réalisation de l'antibiogramme

### Q1
#### Solution

Un milieu permet la culture d'une bactérie s'il réunit **les nutriments** qu'elle sait utiliser et **les conditions physico-chimiques** de sa croissance. Le document 1 montre que le milieu SLM remplit ces deux exigences pour *C. acnes*.

**Nutriments.** *C. acnes* est un saprophyte qui dégrade de la matière organique riche en **lipides** et en **glucose**. Le milieu SLM contient précisément ces deux sources de carbone et d'énergie : 50 g·L⁻¹ de lipides et 5 g·L⁻¹ de glucose. Le Tween 80 (15 g·L⁻¹) émulsionne les lipides et les rend accessibles aux enzymes bactériennes. Les autres ingrédients couvrent les besoins généraux : peptone (10 g·L⁻¹), extraits de viande et de levure (10 et 3 g·L⁻¹) apportent acides aminés, vitamines et sels minéraux ; le chlorure de sodium (5 g·L⁻¹) assure la pression osmotique ; le chlorhydrate de cystéine (0,5 g·L⁻¹) est un agent réducteur qui abaisse le potentiel d'oxydoréduction, ce qui convient à cette bactérie vivant dans les profondeurs du follicule, pauvres en oxygène. L'agar (12 g·L⁻¹) est le gélifiant du milieu.

**Conditions physico-chimiques.** Le pH final du milieu est de 6,8 (± 0,2), donc compris dans l'intervalle de pH optimal 6,0–7,0 donné par l'énoncé. Le milieu sera incubé à 37 °C (document 1), valeur de l'intervalle de température optimale 30–37 °C.

Le milieu SLM reproduit donc les conditions nutritionnelles du sébum (d'où son nom *Sebum-Like Medium*) et réunit l'ensemble des exigences de croissance de *C. acnes* : **il peut permettre sa culture.**

### Q2
#### Solution

La préparation du document 1 indique de peser **114,5 g de milieu complet déshydraté pour 1 L d'eau**. La masse à peser est proportionnelle au volume préparé :

$$m = 114{,}5 \times \frac{150}{1000}$$

$$\boxed{m = 17{,}175\ \text{g} \approx 17{,}2\ \text{g}}$$

(On vérifie au passage que la somme des ingrédients du tableau, 10 + 10 + 3 + 1 + 5 + 50 + 5 + 0,5 + 3 + 15 + 12, vaut bien 114,5 g·L⁻¹ : le milieu est dit « complet », sans apport extérieur.)

### Q3
#### Solution

Le document 1 donne le résultat de la mise en culture de la même souche de *C. acnes* sur deux milieux incubés dans les mêmes conditions (37 °C, 72 h) :

- **milieu ordinaire : absence de colonie** ;
- **milieu SLM : présence de colonies**.

Dans les conditions du document 1, **seul le milieu SLM a permis d'observer des colonies de la souche étudiée**. Ce résultat concorde avec la présence, dans le SLM, de nutriments du sébum utilisables par *C. acnes* (Q1).

La composition du milieu ordinaire n'est pas précisée. La comparaison ne permet donc ni d'attribuer l'écart à un ingrédient particulier, ni d'affirmer que le SLM est indispensable ou spécifique à cette espèce.

#### 1.2. Étude de la sensibilité à l'érythromycine de deux souches de C. acnes

### Q4
#### Solution

Le document 2 indique que le contrôle et l'essai ont été réalisés en parallèle dans les mêmes conditions. Dans les deux cas, le schéma montre des colonies jointives en dehors de la zone d'inhibition.

La souche de référence ATCC 6919 est connue pour être **sensible** à l'érythromycine. Le diamètre de sa zone d'inhibition est de 26 mm, au-dessus du diamètre critique $D = 16\ \text{mm}$. Le résultat du contrôle est conforme à celui attendu pour une souche sensible. **La procédure est donc valide pour interpréter l'essai.**

### Q5
#### Solution

Pour la souche d'essai, isolée d'un patient atteint d'acné, le diamètre d'inhibition mesuré vaut 7 mm. On le compare aux deux diamètres critiques du document 2.

$$7\ \text{mm} < d_{\text{érythromycine}} = 12\ \text{mm} < D_{\text{érythromycine}} = 16\ \text{mm}$$

Le diamètre mesuré est **inférieur au seuil de 12 mm**. Le schéma montre une étroite zone d'inhibition autour du disque. La souche d'essai est donc **résistante à l'érythromycine**, alors que la souche de référence, testée dans les mêmes conditions, est sensible (26 mm).

Ce résultat établit la présence d'une souche résistante dans le prélèvement. Il ne permet pas de savoir quand cette résistance est apparue ni si sa fréquence a augmenté.

#### 1.3. Cible de l'érythromycine et mécanisme de résistance

### Q6
#### Solution

D'après le document 3, les macrolides « se lient à la sous-unité 50 S du ribosome des microorganismes sensibles, ce qui bloque son activité de synthèse ». Le ribosome assure la **traduction**, c'est-à-dire la **synthèse des protéines** à partir de l'ARN messager.

$$\boxed{\text{La fonction métabolique bloquée est la synthèse des protéines (traduction).}}$$

L'érythromycine se fixe sur la sous-unité 50 S du ribosome bactérien et empêche l'élongation de la chaîne peptidique. Elle freine ainsi la multiplication des bactéries sensibles.

### Q7
#### Solution

Le document 3 mentionne une modification génétique qui affecte la cible de l'antibiotique. Par exemple, une **mutation spontanée** peut modifier la structure de la cible ribosomique de l'érythromycine (Q6). Si l'antibiotique se fixe alors moins bien, il inhibe moins la synthèse des protéines. La bactérie peut ainsi devenir résistante et transmettre ce caractère à sa descendance.

Le document évoque aussi la production d'une protéine qui expulse l'antibiotique. Ce mécanisme peut lui aussi avoir une origine génétique, par exemple l'acquisition d'un gène de résistance. L'antibiogramme de la Q5 ne permet pas de déterminer le mécanisme en cause chez la souche étudiée.

**L'acquisition de la résistance et la sélection sont deux phénomènes distincts.** Le traitement peut favoriser les bactéries déjà résistantes, dont la proportion augmente alors dans la population.

### 2. Étude de la répartition de C. acnes au sein du microbiote cutané

Le document 4 est une électronographie en transmission de *C. acnes* ; le document 5 présente les résultats simplifiés d'études métagénomiques comparant une peau saine et une peau acnéique.

### Q8
#### Solution

Sur l'électronographie du document 4, les flèches désignent les structures suivantes.

- **A — Paroi bactérienne**. Cette couche épaisse, riche en peptidoglycane, entoure le bacille à Gram positif.
- **B — Nucléoïde**. La flèche vise la région centrale plus claire du cytoplasme qui contient le chromosome bactérien (ADN).
- **C — Membrane plasmique**. Ce fin liseré délimite le cytoplasme juste sous la paroi.

### Q9
#### Solution

Le premier graphique du document 5 donne l'abondance relative moyenne de *C. acnes* parmi les bactéries du microbiote cutané. Elle est d'environ **48 % chez les sujets sans acné et 47 % chez les sujets présentant de l'acné**. Les autres espèces représentent donc ensemble environ 52 % et 53 % respectivement.

La part de *C. acnes* est **très proche dans les deux groupes**. Le graphique ne montre pas d'augmentation de cette part avec l'acné. Les autres espèces étant regroupées, il ne permet pas de comparer leur nombre ni de conclure à une perte de diversité bactérienne.

### Q10
#### Solution

Les deux diagrammes circulaires du document 5 montrent la répartition des phylotypes **au sein de l'espèce *C. acnes***.

$$
\begin{array}{c|cc}
\text{Phylotype} & \text{Sans acné} & \text{Avec acné} \\
\hline
\mathrm{IA1} & 0\,\% & 6\,\% \\
\mathrm{IA2} & 33\,\% & 8\,\% \\
\mathrm{IB}  & 17\,\% & 0\,\% \\
\mathrm{IC}  & 42\,\% & 71\,\% \\
\mathrm{II}  & 8\,\% & 15\,\%
\end{array}
$$

**IC est le phylotype le plus représenté dans les deux groupes.** Sa part augmente de 29 points et dépasse la moitié chez les sujets acnéiques. Les parts des phylotypes II et IA1 augmentent aussi, mais IA1 reste minoritaire. Celles d'IA2 et d'IB diminuent.

Le changement ne porte donc pas sur la présence de l'espèce *C. acnes* (présente dans les deux cas) mais sur **les sous-groupes qui la composent** : la répartition des phylotypes est un marqueur plus fin que la seule abondance de l'espèce.

### Q11
#### Solution

La part globale de *C. acnes* est comparable dans les deux groupes (Q9). En revanche, chez les sujets présentant de l'acné, le phylotype IC représente à lui seul 71 % des *C. acnes*, contre 42 % chez les sujets sans acné. Dans le même temps, la part cumulée d'IA2 et d'IB passe de 50 % à 8 % (Q10).

Cette répartition beaucoup moins équilibrée entre les phylotypes de *C. acnes* met en évidence une **dysbiose au sein de l'espèce**. Elle peut passer inaperçue si l'on considère seulement l'abondance relative de l'espèce dans le microbiote.

### Q12
#### Solution

Dans le contexte de l'acné, la part globale de *C. acnes* varie peu entre les deux groupes (Q9). Ce qui change, c'est la **composition en phylotypes au sein de l'espèce** (Q10).

**La dysbiose cutanée associée à l'acné est un déséquilibre des proportions relatives des phylotypes de *C. acnes* par rapport à celles observées sur une peau sans acné.**

### 3. Étude de la conséquence du déséquilibre du microbiote cutané

#### 3.1. Réaction inflammatoire déclenchée par C. acnes

### Q13
#### Solution

Le schéma attendu met en scène l'information donnée par l'énoncé : le **peptidoglycane de la paroi** de *C. acnes* est reconnu par les récepteurs **TLR**, récepteurs membranaires du macrophage impliqués dans la reconnaissance du non-soi ; la fixation déclenche chez le macrophage la libération d'**interleukines pro-inflammatoires**. Schéma annoté à réaliser sur la copie, dont la structure est la suivante :

```text
      C. acnes (bacille Gram positif)                Macrophage (cellule sentinelle)
   ┌───────────────────────────────┐                ┌──────────────────────────────┐
   │  paroi : PEPTIDOGLYCANE ──────┼── fixation ────┤─ TLR (récepteur membranaire) │
   │  membrane plasmique           │  moléculaire   │        │                     │
   │  cytoplasme (ADN, ribosomes)  │  (interaction  │        ▼                     │
   └───────────────────────────────┘   spécifique   │  transduction intracellulaire│
                                     entre les deux │        ▼                     │
                                     molécules)     │  sécrétion d'INTERLEUKINES   │
                                                    │  pro-inflammatoires          │
                                                    └──────────────────────────────┘
```

Le contact entre le peptidoglycane de la paroi bactérienne et le TLR de la membrane du macrophage déclenche la réponse de cette cellule sentinelle. Les interleukines libérées contribuent à l'inflammation locale.

### Q14
#### Solution

Le document 6 présente les étapes de formation du bouton d'acné.

1. **Hyperproduction de sébum** par les glandes sébacées (hypersécrétion liée à l'acné) et obstruction du follicule pilo-sébacé : le sébum s'accumule dans le canal folliculaire.
2. **Prolifération de *C. acnes*** dans le follicule obstrué, au niveau du comédon.
3. **Reconnaissance du peptidoglycane bactérien par les TLR des macrophages** (Q13) : les cellules sentinelles sont activées et libèrent des **interleukines pro-inflammatoires**.
4. **Réaction inflammatoire locale**. À l'étape 3, le document signale une **rougeur** et un **œdème** (gonflement) autour du follicule. L'œdème reste visible à l'étape 4.

Ces deux signes, associés à la sécrétion d'interleukine-1 par les macrophages, montrent que **le bouton d'acné est bien associé à une réaction inflammatoire.**

### Q15
#### Solution

Les interleukines (et notamment l'interleukine-1) sont des **cytokines** : des molécules de signalisation de l'immunité qui agissent en se fixant sur des **récepteurs spécifiques** à la surface des cellules cibles. Le mécanisme attendu :

1. Les macrophages activés par la reconnaissance de *C. acnes* (via TLR) **sécrètent de l'interleukine-1** dans le milieu extracellulaire du follicule.
2. L'interleukine-1 diffuse et **se fixe sur les récepteurs spécifiques** présents sur les cellules de la zone inflammatoire : cellules endothéliales des vaisseaux, kératinocytes, autres cellules immunitaires.
3. Cette fixation déclenche des réponses qui **amplifient et entretiennent l'inflammation**. L'interleukine-1 favorise la vasodilatation (document 6). L'afflux sanguin explique la **rougeur**. L'augmentation de la perméabilité des vaisseaux permet à du liquide de passer dans le tissu, d'où l'**œdème**. Des cellules immunitaires quittent aussi le sang et rejoignent le foyer inflammatoire.

Les cellules recrutées peuvent à leur tour libérer des cytokines pro-inflammatoires. Cette **boucle d'amplification** peut entretenir l'inflammation locale.

#### 3.2. Déséquilibre du microbiote cutané comme facteur aggravant l'inflammation

### Q16
#### Solution

Le dosage ELISA du document 7 est un **sandwich immunologique**. Avant l'ajout du substrat, à la fin de l'étape 6, l'interleukine-1 est liée à deux anticorps spécifiques.

```text
               ( E )       Enzyme liée à l'anticorps de détection
                 │
                ╱ ╲        Anticorps de détection anti-interleukine-1
               ╱   ╲
              ◆            Interleukine-1
         ╲   ╱
          ╲ ╱              Anticorps de capture anti-interleukine-1
           │
───────────┴────────────   Support de la plaque (fond du puits)
```

De bas en haut : l'**anticorps de capture** est fixé par adsorption au fond du puits ; il a immobilisé l'**interleukine-1** contenue dans l'échantillon ; l'**anticorps de détection**, spécifique d'un autre épitope de l'interleukine-1 et **couplé à l'enzyme (E)**, est fixé sur l'antigène. Les lavages éliminent les molécules non fixées. C'est l'enzyme E de cet édifice qui transformera ensuite le substrat chromogène en produit coloré, dosé par absorbance à 450 nm.

### Q17
#### Solution

D'après la droite d'étalonnage du document 7, l'absorbance $A$ à 450 nm et la concentration en masse $C$ d'interleukine-1, exprimée en $\mathrm{pg\cdot mL^{-1}}$, vérifient la relation

$$A = 0{,}0036\,C + 0{,}0536.$$

Pour l'essai avec le phylotype IA1, $A = 0{,}349$. On obtient donc

$$
\begin{aligned}
C &= \frac{A-0{,}0536}{0{,}0036} \\
  &= \frac{0{,}349-0{,}0536}{0{,}0036} \\
  &\approx 82{,}06.
\end{aligned}
$$

La concentration en masse d'interleukine-1 est donc d'environ **82 pg·mL⁻¹**.

### Q18
#### Solution

Deux arguments, l'un de composition du microbiote, l'autre de pouvoir pro-inflammatoire, désignent le phylotype IA1 comme cible privilégiée d'un traitement ciblé :

1. **Répartition associée à l'acné.** Le document 5 indique 6 % d'IA1 parmi les *C. acnes* chez les sujets présentant de l'acné, contre 0 % chez les sujets sans acné. Dans cette étude, IA1 n'est donc détecté que dans le groupe présentant de l'acné, même s'il reste minoritaire.
2. **Réponse inflammatoire plus forte dans le modèle étudié.** La concentration d'interleukine-1 atteint environ 82 pg·mL⁻¹ en présence d'IA1 (Q17), contre 40 pg·mL⁻¹ avec IA2 et 30 pg·mL⁻¹ avec II (document 7). Parmi les trois phylotypes testés, IA1 est donc associé à la plus forte sécrétion de cette cytokine pro-inflammatoire.

Ces résultats justifient d'étudier un traitement ciblant IA1, qui pourrait épargner les autres phylotypes. Ils ne permettent pas de classer IA1 par rapport à IC, le phylotype majoritaire, pour lequel le document 7 ne donne aucun dosage.

### 4. Bilan

### Q19
#### Solution

**Intérêt du traitement antibiotique.** L'érythromycine cible la sous-unité 50 S du ribosome bactérien et bloque la synthèse des protéines de *C. acnes* (Q6). Elle limite ainsi la multiplication des souches sensibles et peut réduire la stimulation des macrophages et l'inflammation.

**Limite du traitement antibiotique.** Son usage prolongé peut sélectionner des bactéries résistantes (Q7) et réduire l'efficacité du traitement. L'antibiogramme met en évidence une souche clinique résistante (Q5). Les études citées dans le document 3 signalent une augmentation du nombre de souches résistantes.

**Éléments d'explication de l'apparition d'un état inflammatoire lors du développement de l'acné**, à rassembler sous forme de chaîne causale :

1. L'acné s'accompagne d'une **hypersécrétion de sébum** par les glandes sébacées ; le follicule pilo-sébacé est obstrué et le sébum s'accumule.
2. ***C. acnes* prolifère localement** dans le comédon (document 6). À l'échelle du microbiote cutané, l'abondance relative de l'espèce est comparable entre les deux groupes. La **dysbiose** concerne les phylotypes, avec une prédominance accrue d'IC et la présence d'IA1 chez les sujets acnéiques (Q9–Q12).
3. Le **peptidoglycane** de la paroi de *C. acnes* est reconnu par les **TLR des macrophages**, cellules sentinelles de l'immunité innée (Q13).
4. Les macrophages activés **libèrent des interleukines pro-inflammatoires**, notamment l'interleukine-1 (IL-1). Dans le modèle étudié, IA1 induit une sécrétion d'interleukine-1 plus forte que celle mesurée avec IA2 ou II (Q17–Q18). Sa présence pourrait donc aggraver l'inflammation.
5. Les interleukines déclenchent et amplifient la réaction inflammatoire locale (Q15) : vasodilatation, afflux de cellules immunitaires, rougeur et gonflement — **le bouton d'acné** (Q14).

$$
\boxed{\begin{aligned}
&\text{Excès de sébum} \to \text{comédon} \to \text{prolifération locale de } \textit{C. acnes} \\
&\quad \to \text{activation des macrophages} \to \text{libération d'IL-1} \to \text{inflammation}
\end{aligned}}
$$

## Partie II — Question de synthèse

### Q20
#### Solution

**Dysbiose et pathologie : des liens désormais établis dans de nombreux microbiotes.**

Le document 8 met en relation, pour différents organes, un déséquilibre du microbiote et des troubles de santé. Le sens de cette relation peut varier selon la situation.

**Le microbiote intestinal** (extrait 1, Inserm, 2021) est devenu central pour la recherche médicale : il constitue probablement un **biomarqueur** qui reflète différents états de santé. Le lien avec la pathologie peut être **bidirectionnel** : certaines maladies sont secondaires à une dysbiose, mais la dysbiose peut elle-même être causée par des événements de santé. Dans le cas décrit par l'extrait 2, des traitements antibiotiques répétés ont fragilisé le microbiote intestinal de Benjamin et permis l'installation opportuniste de *Clostridioides difficile*, bactérie toxinogène responsable de diarrhées sévères. Le microbiote intestinal n'est d'ailleurs pas seulement bactérien (champignons, virus), et les interactions entre microbiotes de différents organes (bouche, fosses nasales, intestin, peau) sont un champ d'exploration récent.

**Le microbiote vaginal** (extrait 3, 2023) illustre le lien entre composition et protection. Les bactéries lactiques du genre *Lactobacillus* produisent notamment de l'acide lactique et contribuent au maintien d'un pH acide (3,8 à 4,5). Cette acidité freine la prolifération de *Gardnerella vaginalis* et limite la croissance de *Candida albicans*. Le microbiote participe aussi aux défenses locales. Un déséquilibre peut donc favoriser des infections vaginales.

Dans les trois cas — acné (partie I), intestin, vagin —, le schéma est le même : **un microbiote équilibré participe à la santé, et sa dysbiose est associée à une pathologie** ; la nature du lien (cause, conséquence, ou les deux) doit être établie pour chaque situation, comme le souligne l'extrait 1 sur les relations bidirectionnelles.

**Stratégies thérapeutiques associées.** Les exemples du dossier illustrent deux objectifs complémentaires, limiter la prolifération de certaines bactéries et rétablir un microbiote protecteur.

1. **Limiter la multiplication des bactéries sensibles par les antibiotiques.** C'est la stratégie classique illustrée par le traitement de l'acné (partie I). Son efficacité est limitée par les résistances. Dans le cas intestinal de l'extrait 2, des traitements répétés ont fragilisé le microbiote, puis deux cures supplémentaires n'ont pas suffi à éliminer *C. difficile*, multirésistante.
2. **Restaurer l'équilibre du microbiote intestinal par transplantation de microbiote fécal (TMF)** (extrait 2). Chez le patient décrit, le microbiote d'un donneur sain a permis de rétablir l'équilibre bactérien et de prévenir les récidives. Les symptômes avaient disparu deux semaines après la transplantation.
3. **Restaurer ou soutenir le microbiote protecteur.** Pour le microbiote vaginal, le rétablissement d'un équilibre favorable aux bactéries lactiques peut aider à prévenir les infections (extrait 3). Dans l'acné, une piste à l'étude consiste à cibler le phylotype IA1 pour limiter la réponse inflammatoire tout en préservant les autres phylotypes de *C. acnes* (Q18).

**Une dysbiose peut favoriser une pathologie ou en être la conséquence. Selon le cas, la restauration du microbiote peut compléter les traitements dirigés contre les agents responsables de la maladie.**

## Bilan

- **Un sujet de biotechnologies en trois étapes** : caractériser une bactérie (milieu SLM, antibiogramme), caractériser son écologie (phylotypes, métagénomique, dysbiose), caractériser sa pathogénie (TLR, interleukines, ELISA) — puis remonter à la stratégie thérapeutique.
- **Milieu de culture** (Q1–Q3) : tout milieu se justifie par ses nutriments (sources de carbone et d'énergie adaptées à la bactérie) et ses conditions physico-chimiques (pH, température) ; le résultat de la comparaison vaut pour la souche et les conditions étudiées.
- **Antibiogramme** (Q4–Q5) : la validité repose sur un contrôle de souche de référence de statut connu et sur des conditions identiques ; l'interprétation compare le diamètre d'inhibition aux diamètres critiques du document 2.
- **Antibiotique et résistance** (Q6–Q7). Relier la sous-unité 50 S du ribosome à la synthèse des protéines. Distinguer l'origine génétique d'une résistance de la sélection des bactéries résistantes.
- **Microbiote et dysbiose** (Q8–Q12). La métagénomique permet de distinguer l'abondance de *C. acnes* parmi les bactéries du microbiote et la répartition des phylotypes au sein de cette espèce. Le déséquilibre apparaît à cette seconde échelle.
- **Immunité innée** (Q13–Q18) : chaîne causale peptidoglycane → TLR → interleukines → inflammation ; schéma moléculaire du dosage ELISA sandwich (anticorps de capture / antigène / anticorps de détection-enzyme) ; calcul de la concentration à partir de l'équation de la droite d'étalonnage.
- **Argumentation et synthèse** (Q18–Q20). IA1, minoritaire, est détecté uniquement dans le groupe présentant de l'acné et induit la plus forte sécrétion d'interleukine-1 parmi les trois phylotypes testés. La synthèse rapproche les trois microbiotes et les stratégies thérapeutiques associées.
