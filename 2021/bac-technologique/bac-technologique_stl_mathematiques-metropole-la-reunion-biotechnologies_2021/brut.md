# Bac technologique STL — Mathématiques — Métropole — La Réunion Biotechnologies 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · DeepSeek V4.1 Flash via Fireworks Nexus High standard

## Présentation du sujet

Épreuve d'enseignement de spécialité du baccalauréat technologique STL, voie Biochimie, biologie et biotechnologies, session 2021 (Métropole – La Réunion, épreuve 21-TL3BME2, 3 h, calculatrice avec mode examen autorisée). L'évaluation se fait **par compétences**, avec la même pondération pour les deux sujets : C1 analyser un document (3 pts), C2 effectuer les calculs (3 pts), C3 interpréter des données (3 pts), C4 argumenter un choix (5 pts), C5 élaborer une synthèse (5 pts), C6 communiquer à l'écrit (1 pt).

Le candidat traite **au choix un seul des deux sujets** ; les deux corrigés sont donc donnés ici, chacun dans la numérotation de son propre sujet, et ne sont pas à traiter ensemble.

- **Sujet 1 — L'hémochromatose héréditaire** (Q1 à Q14) : établir le lien entre les perturbations physiologiques et la mutation par trois analyses complémentaires — dosage spectrophotométrique du fer sérique (oxydoréduction, loi de Beer-Lambert), dosage immunologique de la ferritine par ELFA (ELISA sandwich à détection fluorescente), recherche de la mutation G845A du gène *hfe* (PCR, séquençage, structure des protéines), puis question de synthèse sur les tests génétiques prédictifs.
- **Sujet 2 — Mise en place d'un système d'aquaculture durable** (Q1 à Q13) : place des bactéries nitrifiantes (nitratation chez *Nitrospira* : oxydoréduction, loi de Nernst, couplage énergétique de la synthèse d'ATP, type trophique), validation de la microalgue *Chlorella* (culture sur milieu Bristol, numération en cellule de Malassez, dilution, valeur alimentaire), contrôle qualité de l'eau (dosage enzymatique en point final des ions nitrate), puis synthèse sur le déséquilibre du cycle de l'azote et les marées vertes.

**Limite de la source** : le sujet a été extrait en texte sans OCR. Les schémas du document 3 (cône ELFA) et du document 4 (étapes de la PCR) sont des images sans texte exploitable, mais leurs légendes suffisent à traiter les questions ; l'« équation aux grandeurs » du document 1 est illisible dans l'extraction et a été reconstruite à partir de la procédure et des données (contrôle de cohérence en Q4–Q5, voir la revue). Les schémas demandés (Q9 du sujet 1 et Q12 du sujet 2) sont donnés en blocs texte.

## Sujet 1 — L'hémochromatose héréditaire

### Q1
#### Solution

D'après le principe du document 1, les trois réactions se succèdent dans l'ordre chronologique.

**Étape 1 — libération du fer des protéines**, en milieu acide (pH 5,5) et en présence de guanidine (G) :

$$\mathrm{Fe^{3+}\!-\!P \;\longrightarrow\; Fe^{3+} + P}$$

**Étape 2 — réduction du fer ferrique** en fer ferreux par l'acide ascorbique :

$$\mathrm{2\,Fe^{3+} + C_6H_8O_6 \;\longrightarrow\; 2\,Fe^{2+} + C_6H_6O_6 + 2\,H^+}$$

**Étape 3 — formation du composé coloré** avec le Ferène-S (noté F dans le document 1) :

$$\mathrm{Fe^{2+} + F \;\longrightarrow\; (Fe\!-\!F)^{2+}}$$

le complexe $\mathrm{(Fe\!-\!F)^{2+}}$ étant le produit coloré dosé à 593 nm.

Le **réducteur** est l'**acide ascorbique** $\mathrm{C_6H_8O_6}$ (réactif 1) : il cède deux électrons aux ions $\mathrm{Fe^{3+}}$ et est oxydé en acide déshydroascorbique $\mathrm{C_6H_6O_6}$. Le **chromogène** est le **Ferène-S** (réactif 2) : c'est le réactif qui, en se complexant au fer ferreux, donne au milieu sa couleur.

### Q2
#### Solution

L'absorbance est mesurée à 593 nm **contre le blanc réactif** : elle ne provient donc que du complexe coloré formé à l'étape 3. D'après la **loi de Beer-Lambert**, à longueur d'onde et largeur de cuve fixées, l'absorbance est proportionnelle à la concentration de la seule espèce absorbante :

$$A_{593} = k \times c(\text{complexe})$$

Chaque étape du dosage est totale : tout le fer sérique est libéré des protéines (milieu acide et guanidine en excès), puis entièrement réduit en $\mathrm{Fe^{2+}}$ (acide ascorbique en excès) et entièrement complexé (Ferène-S en excès). La concentration du complexe coloré est donc égale à la concentration totale en fer de l'échantillon :

$$c(\text{complexe}) = c(\text{fer sérique})$$

Comme $A_{593}$ lui est proportionnelle, la mesure de l'absorbance du produit coloré permet de déterminer la concentration en fer : un étalon de concentration connue ($35{,}8\ \mu\text{mol·L}^{-1}$), traité dans les mêmes conditions, fournit le coefficient de proportionnalité (exploité en Q4).

### Q3
#### Solution

Demi-équation électronique du couple $\mathrm{Fe^{3+}/Fe^{2+}}$ (réduction) :

$$\mathrm{Fe^{3+} + e^- = Fe^{2+}}$$

Demi-équation électronique du couple $\mathrm{C_6H_6O_6/C_6H_8O_6}$ (oxydation) :

$$\mathrm{C_6H_8O_6 = C_6H_6O_6 + 2\,H^+ + 2\,e^-}$$

En multipliant la première par 2 puis en additionnant membre à membre (les électrons échangés se compensent), l'équation bilan de la réduction des ions ferriques par l'acide ascorbique s'écrit :

$$\mathrm{2\,Fe^{3+} + C_6H_8O_6 \longrightarrow 2\,Fe^{2+} + C_6H_6O_6 + 2\,H^+}$$

### Q4
#### Solution

Le chromogène n'étant ajouté qu'avec le réactif 2, la grandeur exploitable est l'accroissement d'absorbance $\Delta A = A_2 - A_1$ de chaque milieu. D'après l'équation aux grandeurs du document 1 (reconstruite, voir Présentation) :

$$c(\text{fer} ;\ \text{échantillon}) = \frac{(A_2 - A_1)_{\text{échantillon}}}{(A_2 - A_1)_{\text{étalon}}} \times c(\text{fer} ;\ \text{étalon})$$

Pour l'étalon : $A_2 - A_1 = 0{,}205 - 0{,}003 = 0{,}202$. Pour l'échantillon de sérum : $A_2 - A_1 = 0{,}526 - 0{,}068 = 0{,}458$. D'où l'équation aux valeurs numériques :

$$c(\text{fer} ;\ \text{échantillon}) = \frac{0{,}458}{0{,}202} \times 35{,}8\ \mu\text{mol·L}^{-1}$$

$$\boxed{c(\text{fer} ;\ \text{sérum du patient}) = 81{,}2\ \mu\text{mol·L}^{-1}}$$

### Q5
#### Solution

La concentration en masse est le produit de la concentration en quantité de matière par la masse molaire :

$$\rho(\text{fer}) = c(\text{fer}) \times M(\text{fer})$$

Équation aux valeurs numériques :

$$\rho(\text{fer}) = 81{,}2\times 10^{-6}\ \text{mol·L}^{-1} \times 55{,}8\ \text{g·mol}^{-1}$$

$$\boxed{\rho(\text{fer} ;\ \text{sérum}) = 4{,}53\times 10^{-3}\ \text{g·L}^{-1} = 4{,}53\ \text{mg·L}^{-1}}$$

On retrouve bien la valeur annoncée par l'énoncé, ce qui valide le calcul de la Q4.

### Q6
#### Solution

Le patient étant un homme, les valeurs de référence du document 1 sont $0{,}31$ à $1{,}67\ \text{mg·L}^{-1}$. Sa concentration en fer sérique vaut $4{,}53\ \text{mg·L}^{-1}$, soit environ **2,7 fois la limite supérieure** chez l'homme : le patient sort très nettement de l'intervalle de référence.

Ce dosage révèle donc une **hyperferrémie franche**, signe d'une **surcharge de l'organisme en fer**, cohérente avec la symptomatologie (perte de poids, arthropathie, douleurs abdominales) et les antécédents familiaux. Ce résultat concorde avec la ferritinémie quatre fois supérieure à la valeur maximale de référence (mise en réserve du fer accrue) et conforte l'hypothèse d'hémochromatose héréditaire. Il ne l'établit pas à lui seul — d'autres causes de surcharge martiale existent — : le diagnostic définitif repose sur le test génétique (partie 3 du sujet).

### Q7
#### Solution

L'**antigène** est la **ferritine** du sérum du patient (contenu du puits 1). D'après le document 3, le **cône à usage unique sert de phase solide** pour la réaction immunologique : sa surface interne est recouverte d'**anticorps anti-ferritine immobilisés**. Lors des cycles d'aspiration/refoulement du contenu du puits 1, le sérum traverse le cône et la ferritine qu'il contient est mise en contact répété avec ces anticorps immobilisés : elle s'y lie spécifiquement (reconnaissance antigène-anticorps) et **reste fixée à la surface du cône** lorsque le contenu du puits est refoulé. La liaison antigène-anticorps se produit donc bien **dans le cône**, à l'issue de l'aspiration du contenu du puits 1 — et non dans le puits, qui sert uniquement de réservoir de sérum.

### Q8
#### Solution

Après l'étape du puits 5, le cône porte l'édifice « anticorps immobilisé – ferritine – anticorps marqué à la phosphatase alcaline », mais le cône et le milieu contiennent aussi tout ce qui n'a pas été fixé : constituants du sérum et, surtout, **excès d'anticorps anti-ferritine marqués à l'enzyme non complexés**.

Les trois lavages successifs (puits 6, 7 et 8 de tampon de lavage) ont pour rôle d'**éliminer toutes les espèces non fixées à la surface du cône** : chaque cycle d'aspiration/refoulement du tampon rince la paroi interne et entraîne les molécules libres. Sans ces lavages, l'enzyme libre restée dans le cône serait mise en présence du substrat du puits 10 et y catalyserait la formation de produit fluorescent : la fluorescence mesurée serait **parasitée par un signal indépendant de la concentration en ferritine**, ce qui fausserait le dosage. La répétition sur trois puits garantit une élimination complète et rend la mesure spécifique de la ferritine fixée.

### Q9
#### Solution

Après l'étape du puits 8 (dernier lavage), l'édifice moléculaire fixé à la surface du cône de prélèvement est un **complexe immunologique « en sandwich »** :

```text
   surface interne du cône (phase solide)
     │
     │  anticorps anti-ferritine immobilisé
     │
   liaison antigène – anticorps  (site antigénique n°1)
     │
   FERRITINE  (antigène)
     │
   liaison antigène – anticorps  (site antigénique n°2)
     │
     │  anticorps anti-ferritine marqué avec
     │  l'enzyme phosphatase alcaline (PAL)
```

À la surface du cône : un anticorps anti-ferritine immobilisé porte une molécule de ferritine, sur un autre site antigénique de laquelle est fixé un second anticorps anti-ferritine conjugué à l'enzyme phosphatase alcaline.

### Q10
#### Solution

Le **témoin négatif** vérifie que, **en l'absence d'antigène**, le signal mesuré est nul (proche du bruit de fond) : il met ainsi en évidence une éventuelle **liaison non spécifique** des anticorps marqués à la surface du cône, ou une **contamination** des réactifs, qui fausseraient tous les dosages. Il valide donc la spécificité de la technique : toute fluorescence mesurée sur un échantillon ne peut alors provenir que de la ferritine fixée dans l'édifice sandwich.

Pour le réaliser, il faut remplacer l'échantillon par un **milieu sans ferritine**, tout le reste de la procédure étant inchangé : le **puits 1 du témoin négatif contient par exemple 200 µL d'eau déminéralisée** (ou de tampon, ou de sérum physiologique) **à la place du sérum**.

### Q11
#### Solution

Chaque molécule de ferritine fixée sur le cône permet la fixation d'un anticorps marqué (édifice sandwich de la Q9) : la quantité d'enzyme (phosphatase alcaline) fixée à la surface du cône est donc **proportionnelle à la quantité de ferritine capturée**, elle-même proportionnelle à la concentration en ferritine du sérum.

Au puits 10, l'enzyme fixée catalyse l'hydrolyse du substrat en produit fluorescent ; pour une durée de réaction donnée, la quantité de produit formé — donc la fluorescence émise, mesurée à 450 nm — est proportionnelle à la quantité d'enzyme fixée. En chaînant ces proportionnalités :

$$\text{fluorescence} \propto \text{produit formé} \propto \text{enzyme fixée} \propto \text{ferritine fixée} \propto c(\text{ferritine du sérum})$$

Le signal de fluorescence mesuré est donc d'autant plus élevé que la concentration en ferritine du sérum est élevée.

### Q12
#### Solution

Les trois étapes de chaque cycle de PCR (document 4) ont pour rôle :

1. **Dénaturation** (température élevée, environ 95 °C) : la double hélice d'ADN est dénaturée — les liaisons hydrogène entre bases complémentaires sont rompues — et les deux brins se séparent, fournissant les **matrices simple brin** sur lesquelles l'amplification va se faire.
2. **Hybridation (appariement) des amorces** (température intermédiaire) : chaque **amorce**, courte séquence d'ADN simple brin complémentaire d'une extrémité du fragment à amplifier, se lie spécifiquement à sa séquence cible sur chaque brin matrice ; elles **délimitent la région à amplifier** — ici le fragment du gène *hfe* contenant le nucléotide 845.
3. **Élongation** (environ 72 °C) : l'**ADN polymérase** (thermostable) synthétise le brin complémentaire de chaque matrice à partir de l'extrémité 3′ de chaque amorce, en incorporant les désoxyribonucléotides selon l'appariement des bases.

Chaque cycle double le nombre de copies du fragment situé entre les amorces : $n$ cycles produisent $2^n$ copies, d'où l'**amplification exponentielle** du fragment, en quantité suffisante pour l'étape de séquençage.

### Q13
#### Solution

D'après le document 5, dans la protéine HFE non mutée, la cystéine en position 282 forme un **pont disulfure** avec la cystéine en position 225 (pont C225–C282). La mutation C282Y **remplace cette cystéine par une tyrosine** : le résidu 282 ne porte plus de groupe thiol —SH, et le pont disulfure C225–C282 **ne peut plus se former**. Or les ponts disulfures sont des liaisons covalentes qui **stabilisent la structure tridimensionnelle** des protéines ; leur disparition — renforcée par le changement de nature du résidu (la tyrosine, aromatique et volumineuse, n'a ni la taille ni les propriétés chimiques de la cystéine) — peut modifier le repliement de la protéine : la mutation C282Y pourrait donc bien entraîner un **changement de structure tridimensionnelle de la protéine HFE**.

Cette protéine, localisée dans la membrane des entérocytes, **limite normalement l'absorption intestinale du fer**. Si sa structure tridimensionnelle est modifiée, elle devient non fonctionnelle : cette régulation disparaît, l'absorption intestinale du fer devient **excessive**, d'où l'augmentation de la concentration sérique en fer constatée chez les patients atteints d'hémochromatose — chez le patient étudié, $4{,}53\ \text{mg·L}^{-1}$ contre $0{,}31$ à $1{,}67\ \text{mg·L}^{-1}$ chez l'homme sain — et la mise en réserve accrue de fer (ferritinémie multipliée par quatre).

### Q14
#### Solution

Un test génétique prédictif est effectué sur un individu **ne présentant aucun symptôme**, pour découvrir une altération génétique indiquant un risque de développer ultérieurement la maladie. Plusieurs raisons peuvent conduire à le demander dans le cas d'une maladie héréditaire comme l'hémochromatose.

**Des raisons liées à l'histoire familiale.** L'hémochromatose est une maladie monogénique qui ne se manifeste, comme la mucoviscidose citée par le document 6, que lorsque les deux allèles du gène *hfe* sont altérés : les apparentés d'une personne atteinte (frères, sœurs, enfants) ont donc un risque élevé d'avoir hérité d'un ou de deux allèles mutés, et l'arbre généalogique peut révéler des membres atteints. La maladie se révèle surtout à l'âge adulte et, comme le rappelle l'énoncé, elle est souvent diagnostiquée trop tardivement pour prévenir efficacement des complications invalidantes.

**Des intérêts potentiels.** Un test prédictif permettrait un **diagnostic avant l'apparition des symptômes** : chez un homozygote identifié tôt, la surveillance de la ferritinémie et un traitement simple et précoce (saignées) préviennent la surcharge en fer et ses complications (cirrhose, diabète, cardiomyopathie, décès prématuré). Le résultat a aussi une valeur pour le **conseil génétique** : connaître son statut de porteur informe sur le risque pour la descendance — un enfant de deux porteurs sains a 25 % de risque d'hériter de deux allèles mutés — et permet d'informier la famille. Il éclaire enfin des décisions personnelles de vie ou de procréation.

**Des précautions à prendre.** La décision de faire le test est **personnelle** : le document 6 insiste sur la liberté de demander ou non le test, et de connaître ou non les résultats, ce qui suppose une information claire et complète et la possibilité de poser toutes ses questions (consentement libre et éclairé). Les résultats constituent des **données personnelles sensibles**, touchant l'« intimité biologique » : ils sont confidentiels et doivent être protégés, notamment contre toute discrimination (assurance, emploi). Un **accompagnement par un conseil génétique** est vivement conseillé pour s'assurer de la bonne compréhension de la portée et des implications des résultats. Enfin, un test prédictif n'est pas un diagnostic certain : dans la plupart des cas, il n'apporte qu'une indication de risque (test de susceptibilité), des facteurs environnementaux jouant aussi un rôle ; pour l'hémochromatose, la pénétrance est d'ailleurs incomplète, puisque certains homozygotes — surtout des femmes — ne développent jamais de symptômes. Un résultat positif peut enfin être source d'anxiété : d'où l'importance du consentement éclairé, de la confidentialité et de l'accompagnement.

## Sujet 2 — Mise en place d'un système d'aquaculture durable

### Q1
#### Solution

Équation de réduction du couple $\mathrm{NO_3^- / NO_2^-}$ (l'oxydant $\mathrm{NO_3^-}$ gagne des électrons, le réducteur du couple est $\mathrm{NO_2^-}$) :

$$\mathrm{NO_3^- + 2\,H^+ + 2\,e^- \longrightarrow NO_2^- + H_2O}$$

Équation de réduction du couple $\mathrm{O_2 / H_2O}$ (l'oxydant est $\mathrm{O_2}$, le réducteur du couple est $\mathrm{H_2O}$) :

$$\mathrm{O_2 + 4\,H^+ + 4\,e^- \longrightarrow 2\,H_2O}$$

### Q2
#### Solution

D'après le document 1, le **donneur initial d'électrons** est le réducteur du couple 1 : l'ion **nitrite** $\mathrm{NO_2^-}$ ; l'**accepteur final d'électrons** est l'oxydant du couple 2 : le **dioxygène** $\mathrm{O_2}$.

La nitratation est donc l'oxydation de $\mathrm{NO_2^-}$ par $\mathrm{O_2}$. Oxydation du nitrite (l'inverse de la demi-équation de Q1) :

$$\mathrm{NO_2^- + H_2O \longrightarrow NO_3^- + 2\,H^+ + 2\,e^-}$$

Réduction du dioxygène divisée par 2 (pour échanger deux électrons) :

$$\mathrm{\tfrac{1}{2}\,O_2 + 2\,H^+ + 2\,e^- \longrightarrow H_2O}$$

En additionnant, les électrons et les protons se compensent, d'où l'équation bilan de la nitratation :

$$\boxed{\mathrm{NO_2^- + \tfrac{1}{2}\,O_2 \longrightarrow NO_3^-}}$$

(soit, en multipliant par 2 : $\mathrm{2\,NO_2^- + O_2 \longrightarrow 2\,NO_3^-}$).

### Q3
#### Solution

La différence de potentiel standard apparent vaut :

$$\Delta E'° = E'°_2 - E'°_1 = 0{,}82 - 0{,}42 = 0{,}40\ \text{V}$$

D'après la loi de Nernst (donnée du document 1, avec $n = 2$) :

$$\Delta_r G'° = -n \times F \times \Delta E'°$$

$$\Delta_r G'° = -2 \times 96\,500 \times 0{,}40 = -77\,200\ \text{J·mol}^{-1}$$

$$\boxed{\Delta_r G'° \approx -77\ \text{kJ·mol}^{-1}}$$

### Q4
#### Solution

La réaction de nitratation a une enthalpie libre standard **négative** ($-77\ \text{kJ·mol}^{-1}$) : elle est **exergonique**, elle libère de l'énergie. La synthèse d'ATP est au contraire **endergonique**, avec $\Delta_r G'°_{\text{ATP}} = +30\ \text{kJ·mol}^{-1}$.

Le couplage énergétique est possible parce que **l'énergie libérée par la réaction d'oxydoréduction est supérieure à l'énergie requise par la synthèse d'ATP** : la réduction de l'accepteur final par les électrons issus du nitrite libère environ 77 kJ par mole de nitrite oxydé, de quoi phosphoryler une mole d'ADP (30 kJ) et même deux (60 kJ, ce qui reste inférieur à 77 kJ). Au niveau de la chaîne respiratoire membranaire de *Nitrospira* (document 1), l'énergie de la réaction exergonique $\mathrm{NO_2^- / NO_3^- / O_2}$ est donc récupérée pour rendre possible la réaction endergonique de synthèse d'ATP : c'est ce **couplage énergétique** qui alimente le métabolisme de la bactérie.

### Q5
#### Solution

D'après le document 2, le type trophique se lit sur trois critères. Pour *Nitrospira* :

- **source d'énergie** : l'énergie vient de l'**oxydation d'un composé minéral**, l'ion nitrite $\mathrm{NO_2^-}$ (document 1) → **chimiotrophe** ;
- **source d'électrons** : le donneur d'électrons est un **composé minéral**, le nitrite → **lithotrophe**.

*Nitrospira* est donc bien **chimiolithotrophe** (sa source de carbone étant de surcroît minérale — le $\mathrm{CO_2}$ qu'elle fixe —, elle est de plus autotrophe : chimiolithoautotrophe).

### Q6
#### Solution

Le milieu de Bristol (document 3) ne contient **que des sels minéraux** : nitrate de sodium (source d'azote), phosphates, sulfate de magnésium, chlorure de calcium, oligo-éléments, fer — **aucun composé organique** (ni glucose, ni acides aminés). Puisque *Chlorella* cultive sur ce milieu (donnée de l'énoncé), c'est qu'elle est capable de se multiplier avec **uniquement des sels minéraux, du $\mathrm{CO_2}$ et de la lumière** (conditions d'incubation : enceinte végétale éclairée mimant l'alternance jour-nuit, 20–25 °C) : cette microalgue est **photoautotrophe**.

Elle y trouve notamment l'azote sous forme de **nitrate**, qu'elle assimile pour synthétiser ses propres molécules azotées (acides aminés, protéines, acides nucléiques) nécessaire à sa multiplication. Dans l'eau de pisciculture, les ions nitrate issus de la biofiltration bactérienne représentent donc pour *Chlorella* une source d'azote assimilable : les microalgues **éliminent le nitrate de l'eau tout en se multipliant**, ce qui épure l'eau d'élevage.

### Q7
#### Solution

Équation aux grandeurs (document 4) :

$$c_N = \frac{\sum n(\text{microalgues} ;\ \text{unité de comptage})}{a \times V(\text{unité de comptage})} \times F_d$$

Équation aux unités :

$$\frac{\text{microalgues}}{\text{unités} \times \text{mL par unité}} \times (\text{sans unité}) = \text{microalgues·mL}^{-1}$$

Le volume d'une unité de comptage est $0{,}01\ \mu\text{L} = 10^{-5}\ \text{mL}$, le nombre d'unités dénombrées $a = 10$, la somme des microalgues comptées $\sum n = 380$ et le facteur de dilution $F_d = 10$ (dilution au 1/10). Équation aux valeurs numériques :

$$c_N = \frac{380}{10 \times 10^{-5}} \times 10\ \text{microalgues·mL}^{-1}$$

$$\boxed{c_N = 3{,}8\times 10^{7}\ \text{microalgues·mL}^{-1}}$$

L'étiquette annonce $4{,}0\times 10^{7} \pm 0{,}4\times 10^{7}$ microalgues·mL⁻¹, soit un intervalle de $3{,}6\times 10^{7}$ à $4{,}4\times 10^{7}$ microalgues·mL⁻¹. La valeur déterminée, $3{,}8\times 10^{7}$, **appartient à cet intervalle** : la concentration de la suspension commerciale est **conforme à la valeur annoncée par le fournisseur**.

### Q8
#### Solution

Le volume à prélever suit la conservation de la quantité de microalgues lors de la dilution :

$$c_{\text{com}} \times V_{\text{com}} = c_{\text{finale}} \times V_{\text{final}}$$

Avec $c_{\text{com}} = 3{,}8\times 10^{7}$ microalgues·mL⁻¹, $c_{\text{finale}} = 4\times 10^{4}$ microalgues·mL⁻¹ et $V_{\text{final}} = 1\ \text{L} = 1000\ \text{mL}$ :

$$V_{\text{com}} = \frac{c_{\text{finale}} \times V_{\text{final}}}{c_{\text{com}}}$$

$$V_{\text{com}} = \frac{4\times 10^{4} \times 1000}{3{,}8\times 10^{7}}$$

$$\boxed{V_{\text{com}} \approx 1{,}1\ \text{mL}}$$

Il faut introduire environ 1,1 mL de suspension commerciale dans 1 L d'eau de pisciculture.

### Q9
#### Solution

Pour un bassin de 3 000 L, le document 5 indique des besoins journaliers de **420 g de nourriture totale**, dont **63 g de lipides** et **6,3 g d'acides gras**. La production journalière de biomasse de *Chlorella* est de **650 g**, dont la composition est : 10,5 g de lipides et 2,7 g d'acides gras pour 100 g.

Apports journaliers de la biomasse produite :

- **masse totale** : $650\ \text{g} \geq 420\ \text{g}$ — besoin couvert ;
- **lipides** : $650 \times \dfrac{10{,}5}{100} = 68\ \text{g} \geq 63\ \text{g}$ — besoin couvert ;
- **acides gras** : $650 \times \dfrac{2{,}7}{100} = 17{,}6\ \text{g} \geq 6{,}3\ \text{g}$ — besoin couvert.

La biomasse de *Chlorella* produite par jour couvre donc tous les besoins alimentaires journaliers d'un bassin de 3 000 L (masse totale, lipides et acides gras).

La limite est bien 3 000 L : pour un bassin de 4 000 L, le besoin en lipides atteindrait $84\ \text{g} > 68\ \text{g}$, non couvert par la production. **La production journalière est adaptée aux besoins des poissons pour un bassin piscicole de 3 000 L au maximum.**

### Q10
#### Solution

Les informations de la fiche technique (document 6) qui caractérisent un **dosage enzymatique en point final** :

- la **réaction enzymatique** (réduction du nitrate en nitrite par la nitrate réductase NaR, en présence du donneur d'électrons NADH,H⁺) est conduite **jusqu'à son terme** : incubation de 20 min, « durée nécessaire pour que la réaction enzymatique soit **totale** » — la totalité du nitrate de l'échantillon est alors réduite en nitrite ;
- les réactifs enzymatiques (enzyme, NADH,H⁺) sont ajoutés **en excès** pour que la quantité de nitrite formé dépende uniquement de la quantité de nitrate initialement présente ;
- la révélation est une **réaction chimique totale indicatrice** : les nitrites formés donnent un produit coloré ;
- la mesure de l'absorbance à 540 nm contre un blanc réactif est effectuée **une seule fois, après un temps fixé** (fin de réaction), et non au cours de la cinétique.

C'est la définition d'un dosage en point final : on mesure le résultat de la réaction achevée, la grandeur mesurée reflétant la concentration initiale du substrat.

### Q11
#### Solution

La droite d'étalonnage est $A = 0{,}004 \times \rho(\mathrm{NO_3^-}) - 0{,}001$, avec $\rho$ en mg·L⁻¹. Pour l'échantillon, $A = 0{,}383$ :

$$\rho(\mathrm{NO_3^-} ;\ \text{échantillon}) = \frac{A + 0{,}001}{0{,}004}$$

$$\rho = \frac{0{,}383 + 0{,}001}{0{,}004} = \frac{0{,}384}{0{,}004}$$

$$\boxed{\rho(\mathrm{NO_3^-}) = 96\ \text{mg·L}^{-1}}$$

**Conclusion** : la concentration en ions nitrate de l'eau du système d'aquaculture, 96 mg·L⁻¹, est comprise dans l'intervalle de 40 à 120 mg·L⁻¹ dans lequel la croissance des microalgues et la survie des poissons sont satisfaisantes. **La qualité de l'eau est donc conforme ; aucun ajustement n'est nécessaire ce jour.**

### Q12
#### Solution

Représentation du cycle de l'azote dans le système d'aquaculture (le nom des organismes impliqués est indiqué à chaque transformation) :

```text
   AZOTE ORGANIQUE  (biomasse des poissons, aliments, déjections)
        │
        │  poissons : excrétion ; dégradation des déchets organiques
        ▼
   NH4+  (ammonium, forme minérale réduite)
        │
        │  bactéries nitrosantes (Nitrosomonas) : nitritation
        ▼
   NO2-  (nitrite)
        │
        │  bactéries nitrifiantes nitratantes (Nitrospira) : nitratation
        ▼
   NO3-  (nitrate, forme minérale oxydée)
        │
        │  microalgues Chlorella : assimilation (source d'azote de croissance)
        ▼
   AZOTE ORGANIQUE  (biomasse de Chlorella)
        │
        │  poissons : consommation des Chlorella (aliment piscicole)
        ▼
   AZOTE ORGANIQUE  (biomasse des poissons)   → le cycle est refermé
```

Les organismes impliqués sont : les **poissons** (azote organique → ammonium), les **bactéries nitrifiantes** — nitrosantes du genre *Nitrosomonas* (ammonium → nitrite) et nitratantes *Nitrospira* (nitrite → nitrate) — et les **microalgues *Chlorella*** (assimilation du nitrate, retour à l'azote organique consommé par les poissons).

### Q13
#### Solution

**Comment les rejets d'azote contribuent aux marées vertes.** Dans les modèles agricoles et d'élevage à grande échelle, l'azote est rejeté sous différentes formes (document 7) : nitrates des **engrais minéraux** lessivés des sols, ammonium et matière organique des **effluents d'élevage intensif** (lisier, rejets des ateliers hors sol). Ces formes minérales rejoignent les cours d'eau par lessivage — aggravé par les pluies qui lessivent des sols chargés en nitrates — puis le littoral. Or le nitrate est la forme d'azote **minérale assimilable par les algues** : apportées en nutriments, les algues vertes prolifèrent lorsque s'y ajoutent un ensoleillement et des températures favorables, d'où les **marées vertes** (baie de Saint-Brieuc : 70 % des échouages bretons). Le déséquilibre du cycle de l'azote — des entrées d'azote supérieures à ce que la végétation et les microorganismes assimilent — alimente donc directement la croissance algale.

**Préconisation 2 — limiter la culture de légumineuses.** Les légumineuses vivent en symbiose avec des bactéries fixatrices qui réduisent l'azote atmosphérique $\mathrm{N_2}$ en azote assimilable : elles **enrichissent le sol en azote** sans apport d'engrais. Cet azote fixé s'ajoute au stock du sol, où il est minéralisé en nitrate, forme mobile et lessivable. Limiter les légumineuses **réduit les entrées d'azote dans le cycle du sol**, donc la quantité de nitrate disponible pour le lessivage vers les cours d'eau : la préconisation agit à la source du déséquilibre.

**Préconisation 4 — planter des végétaux entre les cultures et les cours d'eau.** Les nitrates drainés par les eaux de ruissellement doivent traverser cette bande végétalisée avant d'atteindre le cours d'eau. Les végétaux qui la composent **assimilent le nitrate** (source d'azote de leur croissance) et interceptent ainsi une partie du flux d'azote ; la bande ralentit de surcroît le ruissellement. Moins d'azote minéral parvient donc au cours d'eau puis au littoral, ce qui limite la prolifération des algues vertes : la préconisation agit comme un **filtre biologique** sur le trajet du nitrate dans le cycle.

## Bilan

**Sujet 1 — Hémochromatose héréditaire** :

- Dosage spectrophotométrique : trois réactions en chaîne (libération du fer, réduction $\mathrm{2\,Fe^{3+} + C_6H_8O_6 \rightarrow 2\,Fe^{2+} + C_6H_6O_6 + 2\,H^+}$, complexation avec le chromogène Ferène-S) ; absorbance proportionnelle à la concentration (Beer-Lambert), étalonnage par comparaison à l'étalon.
- Résultats : $c(\text{fer}) = 81{,}2\ \mu\text{mol·L}^{-1}$, soit $\rho = 4{,}53\ \text{mg·L}^{-1}$ — environ 2,7 fois la limite supérieure chez l'homme : hyperferrémie, surcharge martiale concordant avec la ferritinémie ×4.
- ELFA : test immunoenzymatique sandwich sur phase solide (cône) : anticorps immobilisé – ferritine (antigène) – anticorps marqué à la phosphatase alcaline ; lavages indispensables pour éliminer l'enzyme non fixée ; signal de fluorescence proportionnel à la concentration en ferritine ; témoin négatif = puits 1 sans antigène.
- Génétique : PCR (dénaturation, hybridation des amorces, élongation) avant séquençage ; mutation C282Y supprime le pont disulfure C225–C282 → structure 3D modifiée → protéine HFE non fonctionnelle → absorption intestinale du fer non limitée → fer sérique élevé.
- Synthèse : le test prédictif se justifie par les antécédents familiaux et la gravité d'un diagnostic tardif ; il exige consentement libre et éclairé, confidentialité et conseil génétique, en gardant à l'esprit la pénétrance incomplète.

**Sujet 2 — Aquaculture durable** :

- Nitratation chez *Nitrospira* : $\mathrm{NO_2^- + \tfrac{1}{2}O_2 \rightarrow NO_3^-}$, donneur d'électrons $\mathrm{NO_2^-}$, accepteur final $\mathrm{O_2}$ ; $\Delta_r G'° = -nF\Delta E'° = -77\ \text{kJ·mol}^{-1}$, exergonique, couplée à la synthèse d'ATP (+30 kJ·mol⁻¹) ; bactérie chimiolithotrophe (et autotrophe).
- *Chlorella* : photoautotrophe, se multiplie sur milieu uniquement minéral en assimilant le nitrate (épuration de l'eau) ; numération Malassez : $3{,}8\times 10^{7}$ microalgues·mL⁻¹, conforme à l'étiquette ; ensemencement : ≈ 1,1 mL de suspension par litre ; production journalière de 650 g couvre les besoins (masse, lipides, acides gras) d'un bassin de 3 000 L au maximum.
- Contrôle qualité : dosage enzymatique en point final (réaction totale, mesure unique après incubation) ; $\rho(\mathrm{NO_3^-}) = 96\ \text{mg·L}^{-1}$, dans l'intervalle 40–120 mg·L⁻¹ → eau satisfaisante.
- Cycle de l'azote : poissons → ammonium → nitrite (nitrosantes) → nitrate (*Nitrospira*) → biomasse de *Chlorella* → poissons ; les excès d'azote agricole lessivés vers le littoral nourrissent les marées vertes, d'où les préconisations (limiter les entrées d'azote — légumineuses ; filtrer le nitrate — bandes végétalisées).

**Limites de la source** : équation aux grandeurs du document 1 reconstruite (contrôlée par la cohérence Q4/Q5 : 81,2 µmol·L⁻¹ ↔ 4,53 mg·L⁻¹) ; schémas des documents 3 et 4 en images non exploitables mais légendés ; schémas demandés restitués en blocs texte. Détail dans la revue.



