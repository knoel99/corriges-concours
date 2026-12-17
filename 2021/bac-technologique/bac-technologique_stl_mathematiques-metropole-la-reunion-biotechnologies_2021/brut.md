# Bac technologique STL — Biochimie, biologie et biotechnologies — Métropole – La Réunion 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | DeepSeek V4.1 Flash via Fireworks Nexus | high · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/34b760247941f22234a3879eb8beebc4124d09e2#diff-26c79e1d86b33b9a6ff83cbf76b07948cb729d6b70604b90d661a2fb47b9afe6) |

## Présentation du sujet

Épreuve de spécialité « Biochimie, biologie et biotechnologies » du baccalauréat technologique STL, session 2021 (Métropole – La Réunion, épreuve 21-TL3BME2, 3 h, calculatrice en mode examen ou sans mémoire autorisée). L'évaluation se fait **par compétences**, avec la même pondération pour les deux sujets : C1 analyser un document (3 pts), C2 effectuer les calculs (3 pts), C3 interpréter des données (3 pts), C4 argumenter un choix (5 pts), C5 élaborer une synthèse (5 pts), C6 communiquer à l'écrit (1 pt).

Le candidat traite **en entier un seul des deux sujets au choix** et reporte son numéro sur sa copie ; les deux corrigés sont donc donnés ici, chacun dans la numérotation de son propre sujet, et ne sont pas à traiter ensemble.

- **Sujet 1 — L'hémochromatose héréditaire** (Q1 à Q14) : établir le lien entre les perturbations physiologiques et la mutation par trois analyses complémentaires — dosage spectrophotométrique du fer sérique (oxydoréduction, loi de Beer-Lambert), dosage immunologique de la ferritine par ELFA (ELISA sandwich à détection fluorescente), recherche de la mutation G845A du gène *hfe* (PCR, séquençage, structure des protéines), puis question de synthèse sur les tests génétiques prédictifs.
- **Sujet 2 — Mise en place d'un système d'aquaculture durable** (Q1 à Q13) : place des bactéries nitrifiantes (nitratation chez *Nitrospira* : oxydoréduction, loi de Nernst, couplage énergétique de la synthèse d'ATP, type trophique), validation de la microalgue *Chlorella* (culture sur milieu Bristol, numération en cellule de Malassez, dilution, valeur alimentaire), contrôle qualité de l'eau (dosage enzymatique en point final des ions nitrate), puis synthèse sur le déséquilibre du cycle de l'azote et les marées vertes.

Les schémas demandés en Q9 du sujet 1 et en Q12 du sujet 2 sont présentés en blocs de texte.

## Sujet 1 — L'hémochromatose héréditaire

### Partie I — Questionnement scientifique et technologique

### 1. Dosage spectrophotométrique du fer sérique

### Q1
#### Solution

D'après le principe du document 1, les trois réactions se succèdent dans l'ordre chronologique.

**Étape 1 — libération du fer des protéines**, en milieu acide (pH 5,5) et en présence de guanidine (G) :

$$\mathrm{Fe^{3+}\!-\!P \;\longrightarrow\; Fe^{3+} + P}$$

**Étape 2 — réduction du fer ferrique** en fer ferreux par l'acide ascorbique :

$$\mathrm{2\,Fe^{3+} + C_6H_8O_6 \;\longrightarrow\; 2\,Fe^{2+} + C_6H_6O_6 + 2\,H^+}$$

**Étape 3 — formation du composé coloré** avec le Ferène-S (F). Le document 1 permet d'écrire la réaction sous forme schématique.

$$\mathrm{Fe^{2+}} + n\,\mathrm{F} \longrightarrow \text{complexe coloré fer(II)–Ferène-S}$$

Le document ne précise pas le nombre $n$ de molécules de chromogène liées à un ion fer(II). Le complexe est dosé à 593 nm.

Le **réducteur** est l'**acide ascorbique** $\mathrm{C_6H_8O_6}$ (réactif 1) : il cède deux électrons aux ions $\mathrm{Fe^{3+}}$ et est oxydé en acide déshydroascorbique $\mathrm{C_6H_6O_6}$. Le **chromogène** est le **Ferène-S** (réactif 2) : c'est le réactif qui, en se complexant au fer ferreux, donne au milieu sa couleur.

### Q2
#### Solution

À 593 nm, le **blanc réactif** corrige l'absorbance des réactifs. Le sérum peut lui-même absorber, comme le montre la valeur $A_1 = 0{,}068$ avant ajout du chromogène. Le document 1 utilise donc l'accroissement $\Delta A = A_2-A_1$ pour mesurer la contribution du complexe coloré. D'après la **loi de Beer-Lambert**, à longueur d'onde et trajet optique fixés, dans le domaine de linéarité,

$$\Delta A = k \times c(\text{complexe dans la cuve}).$$

Si la libération, la réduction puis la complexation sont totales, chaque ion fer du prélèvement donne un complexe. Les $200\ \mu\text{L}$ de sérum sont dilués dans un volume final de $200 + 1\,000 + 20 = 1\,220\ \mu\text{L}$. On obtient donc

$$c(\text{complexe dans la cuve}) = \frac{200}{1\,220}\,c(\text{fer sérique}).$$

Ainsi, $\Delta A$ est **proportionnel à la concentration en fer du sérum**. L'étalon à $35{,}8\ \mu\text{mol·L}^{-1}$ subit la même dilution. Le rapport des accroissements d'absorbance donne donc le rapport des concentrations initiales (Q4).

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

Le chromogène n'étant ajouté qu'avec le réactif 2, la grandeur exploitable est l'accroissement d'absorbance $\Delta A = A_2 - A_1$ de chaque milieu. D'après l'équation aux grandeurs du document 1 :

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

Ce dosage révèle donc une **hyperferrémie franche**, compatible avec une **surcharge de l'organisme en fer**, cohérente avec la symptomatologie (perte de poids, arthropathie, douleurs abdominales) et les antécédents familiaux. Ce résultat concorde avec la ferritinémie quatre fois supérieure à la valeur maximale de référence (mise en réserve du fer accrue) et conforte l'hypothèse d'hémochromatose héréditaire. Il ne l'établit pas à lui seul — d'autres causes de surcharge martiale existent — : le diagnostic définitif repose sur le test génétique (partie 3 du sujet).

### 2. Dosage immunologique de la ferritine sérique par technique immunoenzymatique à détection en fluorescence

### Q7
#### Solution

L'**antigène** est la **ferritine** du sérum du patient (contenu du puits 1). D'après le document 3, le **cône à usage unique sert de phase solide** pour la réaction immunologique : sa surface interne est recouverte d'**anticorps anti-ferritine immobilisés**. Lors des cycles d'aspiration/refoulement du contenu du puits 1, le sérum traverse le cône et la ferritine qu'il contient est mise en contact répété avec ces anticorps immobilisés : elle s'y lie spécifiquement (reconnaissance antigène-anticorps) et **reste fixée à la surface du cône** lorsque le contenu du puits est refoulé. La liaison antigène-anticorps se produit donc bien **dans le cône**, à l'issue de l'aspiration du contenu du puits 1 — et non dans le puits, qui sert uniquement de réservoir de sérum.

### Q8
#### Solution

Après l'étape du puits 5, le cône porte l'édifice « anticorps immobilisé – ferritine – anticorps marqué à la phosphatase alcaline », mais le cône et le milieu contiennent aussi tout ce qui n'a pas été fixé : constituants du sérum et, surtout, **excès d'anticorps anti-ferritine marqués à l'enzyme non complexés**.

Les trois lavages successifs (puits 6, 7 et 8 de tampon de lavage) ont pour rôle d'**éliminer les espèces non fixées à la surface du cône** : chaque cycle d'aspiration/refoulement du tampon rince la paroi interne et entraîne les molécules libres. Sans ces lavages, l'enzyme des anticorps restés libres dans le cône serait mise en présence du substrat aspiré depuis le puits 10 et catalyserait la formation de produit fluorescent : la fluorescence mesurée serait **parasitée par un signal indépendant de la concentration en ferritine**, ce qui fausserait le dosage. La répétition des lavages réduit ce signal parasite.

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

Le **témoin négatif** permet de mesurer le bruit de fond **en l'absence de ferritine**. Une fluorescence anormalement élevée peut révéler une **fixation non spécifique** des anticorps marqués, un lavage insuffisant ou une **contamination**. Un faible signal indique que ce bruit de fond est limité dans les conditions du test.

Dans le **puits 1**, on remplace le sérum du patient par **le même volume de sérum dépourvu de ferritine**. Tout le reste de la procédure est inchangé.

### Q11
#### Solution

Dans le domaine de mesure du dosage, plus le sérum est riche en ferritine, plus le cône en capture et plus il retient d'anticorps marqués à la **phosphatase alcaline** après lavage (Q9).

La phosphatase alcaline hydrolyse le substrat aspiré dans le cône depuis le puits 10. À durée égale, plus il y a d'enzyme fixée, plus il se forme de produit fluorescent. Après refoulement dans le puits 10, **la fluorescence mesurée à 450 nm augmente donc avec la concentration en ferritine du sérum**.

### 3. Recherche de la mutation G845A du gène HFE

### Q12
#### Solution

Les trois étapes de chaque cycle de PCR (document 4) ont pour rôle :

1. **Dénaturation** (température élevée, environ 95 °C) : la double hélice d'ADN est dénaturée — les liaisons hydrogène entre bases complémentaires sont rompues — et les deux brins se séparent, fournissant les **matrices simple brin** sur lesquelles l'amplification va se faire.
2. **Hybridation (appariement) des amorces** (température intermédiaire) : chaque **amorce**, courte séquence d'ADN simple brin complémentaire d'une extrémité du fragment à amplifier, se lie spécifiquement à sa séquence cible sur l'un des deux brins. Les deux amorces se fixent sur des brins opposés et **délimitent la région à amplifier** — ici le fragment du gène *hfe* contenant le nucléotide 845.
3. **Élongation** (environ 72 °C) : l'**ADN polymérase** (thermostable) synthétise le brin complémentaire de chaque matrice à partir de l'extrémité 3′ de chaque amorce, en incorporant les désoxyribonucléotides selon l'appariement des bases.

Dans le modèle idéal, le nombre de copies de la séquence cible double à chaque cycle. Il est donc multiplié par $2^n$ en $n$ cycles. Cette **amplification exponentielle** permet d'obtenir assez d'ADN pour le séquençage.

### Q13
#### Solution

D'après le document 5, dans la protéine HFE non mutée, la cystéine en position 282 forme un **pont disulfure** avec la cystéine en position 225 (pont C225–C282). La mutation C282Y **remplace cette cystéine par une tyrosine** : le résidu 282 ne porte plus de groupe thiol —SH, et le pont disulfure C225–C282 **ne peut plus se former**. Or les ponts disulfures sont des liaisons covalentes qui **stabilisent la structure tridimensionnelle** des protéines ; la perte du pont C225–C282 — associée au changement de nature du résidu (la tyrosine, aromatique et volumineuse, n'a ni la taille ni les propriétés chimiques de la cystéine) — peut modifier le repliement de la protéine : la mutation C282Y pourrait donc bien entraîner un **changement de structure tridimensionnelle de la protéine HFE**.

Cette protéine, localisée dans la membrane des entérocytes, **limite normalement l'absorption intestinale du fer**. Le patient est homozygote pour la mutation G845A. Si le changement de structure de HFE réduit sa fonction régulatrice, l'absorption intestinale du fer peut devenir **excessive**, d'où l'augmentation de la concentration sérique en fer constatée chez les patients atteints d'hémochromatose — chez le patient étudié, $4{,}53\ \text{mg·L}^{-1}$ contre $0{,}31$ à $1{,}67\ \text{mg·L}^{-1}$ chez l'homme sain — et la mise en réserve accrue de fer (ferritinémie égale à quatre fois la limite supérieure de référence).

### Partie II — Question de synthèse

### Q14
#### Solution

Un test génétique prédictif est effectué sur un individu **ne présentant aucun symptôme**, pour découvrir une altération génétique indiquant un risque de développer ultérieurement la maladie. Plusieurs raisons peuvent conduire à le demander dans le cas d'une maladie héréditaire comme l'hémochromatose.

**Des raisons liées à l'histoire familiale.** La forme d'hémochromatose liée au gène *hfe* étudiée ici se transmet sur un mode récessif. Lorsqu'un cas est identifié dans une famille, un apparenté sans symptôme peut vouloir savoir s'il a hérité de la mutation. L'arbre généalogique aide à repérer les personnes à risque. La maladie se révèle surtout à l'âge adulte et, comme le rappelle l'énoncé, elle est souvent diagnostiquée trop tardivement pour prévenir efficacement des complications invalidantes.

**Des intérêts potentiels.** Repérer précocement une **prédisposition** permet de proposer une surveillance du bilan en fer et, si une surcharge apparaît, un traitement précoce pour limiter les complications (cirrhose, diabète, cardiomyopathie). Connaître son statut permet aussi d'informer sa famille et d'éclairer un projet parental. Si les deux parents sont hétérozygotes pour G845A, chacun transmet l'allèle muté avec une probabilité de $1/2$. À chaque grossesse, la probabilité que l'enfant reçoive les deux allèles mutés est donc de $1/2 \times 1/2 = 1/4$, soit **25 %**. Ce chiffre concerne le génotype. La probabilité de développer des symptômes est plus faible.

**Des précautions à prendre.** La décision de faire le test est **personnelle** : le document 6 insiste sur la liberté de demander ou non le test, et de connaître ou non les résultats, ce qui suppose une information claire et complète et la possibilité de poser toutes ses questions (consentement libre et éclairé). Les résultats constituent des **données personnelles sensibles**, touchant l'« intimité biologique » : ils sont confidentiels et doivent être protégés, notamment contre toute discrimination (assurance, emploi). Un **accompagnement par un conseil génétique** est vivement conseillé pour s'assurer de la bonne compréhension de la portée et des implications des résultats. Enfin, un test prédictif n'est pas un diagnostic certain : dans la plupart des cas, il n'apporte qu'une indication de risque (test de susceptibilité), des facteurs environnementaux jouant aussi un rôle ; pour l'hémochromatose, la pénétrance est d'ailleurs incomplète, puisque certains homozygotes — surtout des femmes — ne développent jamais de symptômes. Un résultat positif peut enfin être source d'anxiété : d'où l'importance du consentement éclairé, de la confidentialité et de l'accompagnement.

## Sujet 2 — Mise en place d'un système d'aquaculture durable

### Partie I — Questionnement scientifique et technologique

### 1. Nitratation chez *Nitrospira*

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

$$\begin{aligned}
\Delta E^{\prime\circ} &= E_2^{\prime\circ} - E_1^{\prime\circ} \\
&= (0{,}82 - 0{,}42)\ \text{V} \\
&= 0{,}40\ \text{V}.
\end{aligned}$$

Pour une mole de nitrite oxydée, le document 1 donne $n = 2$. On applique la relation fournie.

$$\begin{aligned}
\Delta_r G^{\prime\circ} &= -n F \Delta E^{\prime\circ} \\
&= -2 \times 96\,500 \times 0{,}40\ \text{J·mol}^{-1} \\
&= -77\,200\ \text{J·mol}^{-1}.
\end{aligned}$$

$$\boxed{\Delta_r G^{\prime\circ} \approx -77\ \text{kJ·mol}^{-1}}$$

### Q4
#### Solution

Dans les conditions standard du document 1, la nitratation est **exergonique** ($-77{,}2\ \text{kJ·mol}^{-1}$) et la synthèse d'ATP est **endergonique** ($+30\ \text{kJ·mol}^{-1}$). Pour une mole de nitrite oxydée couplée à la formation d'une mole d'ATP, le bilan vaut

$$\Delta G^{\prime\circ}_{\text{bilan}} = (-77{,}2 + 30)\ \text{kJ} = -47{,}2\ \text{kJ} < 0.$$

**Le couplage est donc énergétiquement possible.** D'après le schéma du document 1, le transfert des électrons du nitrite au dioxygène permet le passage de protons vers l'espace périplasmique. Leur retour vers le cytoplasme à travers l'ATP synthase fournit l'énergie nécessaire à la formation d'ATP à partir d'ADP et de phosphate. Ce bilan ne détermine pas la quantité d'ATP effectivement produite.

### Q5
#### Solution

D'après le document 2, le type trophique se lit sur trois critères. Pour *Nitrospira* :

- **source d'énergie** : l'énergie vient de l'**oxydation d'un composé minéral**, l'ion nitrite $\mathrm{NO_2^-}$ (document 1) → **chimiotrophe** ;
- **source d'électrons** : le donneur d'électrons est un **composé minéral**, le nitrite → **lithotrophe**.

*Nitrospira* est donc bien **chimiolithotrophe**.

### 2. Étude de la microalgue *Chlorella*

### 2.1. Culture de *Chlorella* en eau de pisciculture

### Q6
#### Solution

Dans le milieu de Bristol (document 3), le nitrate de sodium $\mathrm{NaNO_3}$ apporte l'essentiel de l'azote minéral sous forme d'ions nitrate. Le milieu contient aussi de l'EDTA, un composé organique. Le sujet précise que les microalgues peuvent assimiler le nitrate issu de la biofiltration. La croissance de *Chlorella* sur ce milieu éclairé illustre cette capacité.

Elle assimile le **nitrate** pour synthétiser ses propres molécules azotées (acides aminés, protéines, acides nucléiques) nécessaires à sa multiplication. Dans l'eau de pisciculture, les ions nitrate issus de la biofiltration bactérienne représentent donc pour *Chlorella* une source d'azote assimilable : les microalgues **éliminent le nitrate de l'eau tout en se multipliant**, ce qui épure l'eau d'élevage.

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

On note $V_{\text{com}}$ le volume ajouté aux $1\,000\ \text{mL}$ d'eau. En supposant que l'eau ne contient initialement pas de *Chlorella*, la conservation du nombre de cellules donne

$$c_{\text{com}} V_{\text{com}} = c_{\text{finale}} (V_{\text{eau}} + V_{\text{com}}).$$

Avec la concentration mesurée en Q7, on obtient

$$\begin{aligned}
V_{\text{com}} &= \frac{c_{\text{finale}} V_{\text{eau}}}{c_{\text{com}} - c_{\text{finale}}} \\
&= \frac{4\times 10^{4} \times 1\,000}{3{,}8\times 10^{7} - 4\times 10^{4}}\ \text{mL} \\
&\approx 1{,}054\ \text{mL}.
\end{aligned}$$

$$\boxed{V_{\text{com}} \approx 1{,}1\ \text{mL}}$$

Il faut introduire environ 1,1 mL de suspension commerciale dans 1 L d'eau de pisciculture.

### 2.2. Les microalgues *Chlorella*, un aliment piscicole

### Q9
#### Solution

Pour un bassin de 3 000 L, le document 5 indique des besoins journaliers de **420 g de nourriture totale**, dont **63 g de lipides** et **6,3 g d'acides gras**. La production journalière de biomasse de *Chlorella* est de **650 g**, dont la composition est : 10,5 g de lipides et 2,7 g d'acides gras pour 100 g.

Apports journaliers de la biomasse produite :

- **masse totale** : $650\ \text{g} \geq 420\ \text{g}$ — besoin couvert ;
- **lipides** : $650\ \text{g} \times \dfrac{10{,}5}{100} = 68{,}25\ \text{g} \geq 63\ \text{g}$ — besoin couvert ;
- **acides gras** : $650\ \text{g} \times \dfrac{2{,}7}{100} = 17{,}55\ \text{g} \geq 6{,}3\ \text{g}$ — besoin couvert.

Pour fournir les 63 g de lipides, il faut disposer de $63/0{,}105 = 600\ \text{g}$ de *Chlorella*, ce que permettent les 650 g produits. La production journalière de *Chlorella* couvre les trois besoins indiqués pour 3 000 L et donc aussi ceux des bassins plus petits.

À partir de 4 000 L, il faudrait au moins $84\ \text{g}$ de lipides par jour, davantage que les $68{,}25\ \text{g}$ disponibles. **Parmi les bassins du document 5, celui de 3 000 L est donc le plus grand dont les besoins sont couverts.**

### 3. Contrôle qualité de l'eau du système d'aquaculture

### Q10
#### Solution

Les informations de la fiche technique (document 6) qui caractérisent un **dosage enzymatique en point final** :

- la **réaction enzymatique** (réduction du nitrate en nitrite par la nitrate réductase NaR, en présence du donneur d'électrons NADH,H⁺) est conduite **jusqu'à son terme** : incubation de 20 min, « durée nécessaire pour que la réaction enzymatique soit **totale** » — la totalité du nitrate de l'échantillon est alors réduite en nitrite ;
- les nitrites formés participent ensuite à une **réaction chimique totale indicatrice** qui donne un produit coloré. Le document prévoit 10 min d'incubation à température ambiante pour cette révélation ;
- la mesure de l'absorbance à 540 nm contre un blanc réactif est effectuée **une seule fois, après un temps fixé** (fin de réaction), et non au cours de la cinétique.

C'est la définition d'un dosage en point final : on mesure le résultat de la réaction achevée, la grandeur mesurée reflétant la concentration initiale du substrat.

### Q11
#### Solution

La droite d'étalonnage est $A = 0{,}004 \times \rho(\mathrm{NO_3^-}) - 0{,}001$, avec $\rho$ en mg·L⁻¹. Pour l'échantillon, $A = 0{,}383$ :

$$\rho(\mathrm{NO_3^-} ;\ \text{échantillon}) = \frac{A + 0{,}001}{0{,}004}$$

$$\rho = \frac{0{,}383 + 0{,}001}{0{,}004} = \frac{0{,}384}{0{,}004}$$

$$\boxed{\rho(\mathrm{NO_3^-}) = 96\ \text{mg·L}^{-1}}$$

**Conclusion** : la concentration en ions nitrate de l'eau du système d'aquaculture, 96 mg·L⁻¹, est comprise dans l'intervalle de 40 à 120 mg·L⁻¹ dans lequel la croissance des microalgues et la survie des poissons sont satisfaisantes. **La teneur en nitrate est donc conforme et ne nécessite aucun ajustement ce jour.**

### Q12
#### Solution

Représentation du cycle de l'azote dans le système d'aquaculture (le nom des organismes impliqués est indiqué à chaque transformation) :

```text
   AZOTE ORGANIQUE  (biomasse des poissons, aliments, déjections)
        │
        │  excrétion d'ammonium par les poissons
        │  et minéralisation des déchets organiques par les décomposeurs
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

Les organismes impliqués sont : les **poissons** (excrétion d'ammonium), les **microorganismes décomposeurs** (minéralisation des déchets), les **bactéries nitrifiantes** — nitrosantes du genre *Nitrosomonas* (ammonium → nitrite) et nitratantes *Nitrospira* (nitrite → nitrate) — et les **microalgues *Chlorella*** (assimilation du nitrate, retour à l'azote organique consommé par les poissons).

### Partie II — Question de synthèse

### Q13
#### Solution

**Comment les rejets d'azote contribuent aux marées vertes.** Dans les modèles agricoles et d'élevage à grande échelle, l'azote est rejeté sous différentes formes (document 7) : nitrates des **engrais minéraux** lessivés des sols, ammonium et matière organique des **effluents d'élevage intensif** (lisier, rejets des ateliers hors sol). Les microorganismes décomposeurs minéralisent l'azote organique en ammonium. Les bactéries nitrifiantes transforment ensuite l'ammonium en nitrite puis en nitrate, comme dans le système d'aquaculture.

Quand les apports dépassent les besoins des cultures, les pluies peuvent lessiver les nitrates en excès. Ceux-ci gagnent les cours d'eau, puis le littoral. Après une fin d'hiver sèche, de fortes pluies de printemps peuvent entraîner d'un coup les nitrates accumulés dans les sols. Les algues vertes assimilent cet azote pour se multiplier. Avec un fort ensoleillement, elles prolifèrent et s'échouent sur le rivage, formant des **marées vertes**. D'après le document 7, la baie de Saint-Brieuc concentre 70 % des **zones d'échouage** du littoral breton.

**Préconisation 2 — limiter la culture de légumineuses.** Les bactéries symbiotiques des légumineuses fixent le diazote atmosphérique $\mathrm{N_2}$. Une partie de cet azote se retrouve dans les résidus végétaux laissés au sol. Leur décomposition libère de l'ammonium, que la nitrification transforme en nitrate. Dans un sol déjà excédentaire en azote, limiter cet apport supplémentaire peut réduire la quantité de nitrate lessivable, à condition de ne pas le remplacer par des engrais azotés.

**Préconisation 4 — planter des végétaux entre les cultures et les cours d'eau.** Les nitrates drainés par les eaux de ruissellement doivent traverser cette bande végétalisée avant d'atteindre le cours d'eau. Les végétaux qui la composent **assimilent le nitrate** (source d'azote de leur croissance) et interceptent ainsi une partie du flux d'azote ; la bande ralentit de surcroît le ruissellement. Moins d'azote minéral parvient donc au cours d'eau puis au littoral, ce qui limite la prolifération des algues vertes : la préconisation agit comme un **filtre biologique** sur le trajet du nitrate dans le cycle.

## Bilan

**Sujet 1 — Hémochromatose héréditaire** :

- Dosage spectrophotométrique : trois réactions en chaîne (libération du fer, réduction $\mathrm{2\,Fe^{3+} + C_6H_8O_6 \rightarrow 2\,Fe^{2+} + C_6H_6O_6 + 2\,H^+}$, complexation avec le chromogène Ferène-S) ; accroissement d'absorbance proportionnel à la concentration en fer à dilution identique (Beer-Lambert), étalonnage par comparaison à l'étalon.
- Résultats : $c(\text{fer}) = 81{,}2\ \mu\text{mol·L}^{-1}$, soit $\rho = 4{,}53\ \text{mg·L}^{-1}$ — environ 2,7 fois la limite supérieure chez l'homme : hyperferrémie, surcharge martiale concordant avec la ferritinémie égale à quatre fois sa limite supérieure de référence.
- ELFA : test immunoenzymatique sandwich sur phase solide (cône) : anticorps immobilisé – ferritine (antigène) – anticorps marqué à la phosphatase alcaline ; lavages indispensables pour éliminer l'enzyme non fixée ; signal croissant avec la concentration en ferritine dans le domaine de mesure ; témoin négatif = puits 1 sans antigène.
- Génétique : PCR (dénaturation, hybridation des amorces, élongation) avant séquençage ; la substitution C282Y empêche la formation du pont disulfure C225–C282. Le repliement de HFE peut alors changer et la régulation de l'absorption intestinale du fer s'affaiblir, ce qui expliquerait le fer sérique élevé.
- Synthèse : le test prédictif se justifie par les antécédents familiaux et la gravité d'un diagnostic tardif ; il exige un consentement libre et éclairé et le respect de la confidentialité. Le conseil génétique est recommandé pour comprendre notamment la pénétrance incomplète.

**Sujet 2 — Aquaculture durable** :

- Nitratation chez *Nitrospira*. Le nitrite donne les électrons et le dioxygène les accepte selon le bilan $\mathrm{NO_2^- + \tfrac{1}{2}O_2 \rightarrow NO_3^-}$. Cette réaction exergonique ($\Delta_r G^{\prime\circ} \approx -77\ \text{kJ·mol}^{-1}$) permet un couplage à la synthèse d'ATP (+30 kJ·mol⁻¹) chez cette bactérie chimiolithotrophe.
- *Chlorella* : se multiplie en assimilant le nitrate comme source d'azote (épuration de l'eau) ; numération Malassez : $3{,}8\times 10^{7}$ microalgues·mL⁻¹, conforme à l'étiquette ; ensemencement : ≈ 1,1 mL de suspension par litre ; production journalière de 650 g couvre les besoins (masse, lipides, acides gras) du bassin de 3 000 L, le plus grand compatible parmi ceux du tableau.
- Contrôle qualité : dosage enzymatique en point final (réaction totale, mesure unique après incubation) ; $\rho(\mathrm{NO_3^-}) = 96\ \text{mg·L}^{-1}$, dans l'intervalle 40–120 mg·L⁻¹ → teneur en nitrate satisfaisante.
- Cycle de l'azote : poissons → ammonium → nitrite (nitrosantes) → nitrate (*Nitrospira*) → biomasse de *Chlorella* → poissons ; les excès d'azote agricole lessivés vers le littoral nourrissent les marées vertes, d'où les préconisations (limiter les apports supplémentaires d'azote fixé par les bactéries des légumineuses ; filtrer le nitrate — bandes végétalisées).
