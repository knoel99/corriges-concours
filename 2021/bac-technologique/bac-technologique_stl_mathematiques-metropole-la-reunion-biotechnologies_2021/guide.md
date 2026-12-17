# Bac technologique STL — Biochimie, biologie et biotechnologies — Métropole – La Réunion 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | DeepSeek V4.1 Flash via Fireworks Nexus | high · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/34b760247941f22234a3879eb8beebc4124d09e2#diff-7bb538de5d40cd778713259fb3da54df79763b34fe17998d0ebffb72d520addf) |

## Présentation du sujet

Épreuve de spécialité « Biochimie, biologie et biotechnologies » du baccalauréat technologique STL, session 2021 (Métropole – La Réunion, épreuve 21-TL3BME2, 3 h, calculatrice en mode examen ou sans mémoire autorisée). L'évaluation se fait **par compétences**, avec la même pondération pour les deux sujets : C1 analyser un document (3 pts), C2 effectuer les calculs (3 pts), C3 interpréter des données (3 pts), C4 argumenter un choix (5 pts), C5 élaborer une synthèse (5 pts), C6 communiquer à l'écrit (1 pt).

**Le candidat traite en entier un seul des deux sujets au choix** (et reporte son numéro sur la copie) ; les deux corrigés sont donc donnés ici, chacun dans la numérotation de son propre sujet. Ne traiter que celui qu'on a choisi.

- **Sujet 1 — L'hémochromatose héréditaire** (Q1 à Q14) : trois analyses complémentaires d'un même patient — dosage spectrophotométrique du fer sérique (redox, Beer-Lambert), dosage immunologique de la ferritine par ELFA (immunologie, enzymologie), test génétique de la mutation G845A (PCR, séquençage, structure des protéines) — puis une synthèse sur les tests génétiques prédictifs. Notions : S1.1 (ATP, métabolisme) en filigrane, T6 (ELISA), T9.2 (PCR), L1.2.4 (évaluation de résultats).
- **Sujet 2 — Mise en place d'un système d'aquaculture durable** (Q1 à Q13) : nitratation chez *Nitrospira* (redox, loi de Nernst, couplage énergétique ATP, types trophiques), étude de la microalgue *Chlorella* (milieu Bristol, numération Malassez, dilution, valeur alimentaire), contrôle qualité de l'eau (dosage enzymatique en point final), puis synthèse sur le cycle de l'azote et les marées vertes.

**Choix du sujet et gestion du temps** : partie I environ 2 h 30, question de synthèse 30 min. Le sujet 1 privilégie l'immunologie et la génétique (raisonnements qualitatifs à appuyer sur les documents), le sujet 2 la biochimie énergétique et les calculs de biotechnologie (Nernst, Malassez, dilution, droite d'étalonnage). Les calculs relèvent de la compétence C2. Les 5 points de C4 et les 5 points de C5 sont répartis entre les questions qui mobilisent chacune de ces compétences. Réserver du temps pour argumenter les choix et rédiger la synthèse.

Les schémas demandés en Q9 du sujet 1 et en Q12 du sujet 2 sont présentés en blocs de texte.

## Sujet 1 — L'hémochromatose héréditaire

La partie I enchaîne deux dosages et un test génétique autour d'un même patient ; la partie II est une synthèse. **Rappels de cours utiles** :

- **Redox** : l'oxydant d'un couple capte des électrons ; on écrit la demi-équation de réduction du couple oxydant/réducteur, puis on combine demi-équation d'oxydation et de réduction en multipliant pour compenser les électrons.
- **Loi de Beer-Lambert** : $A_\lambda = \varepsilon_\lambda \times l \times c$ — à longueur d'onde et cuve fixées, l'absorbance est proportionnelle à la concentration de l'espèce qui absorbe à cette longueur d'onde.
- **ELISA sandwich** : un anticorps de capture immobilisé sur une phase solide fixe l'antigène ; un second anticorps, marqué par une enzyme, se fixe sur un autre site de l'antigène ; après lavage, l'enzyme fixée transforme un substrat en produit mesurable (ici fluorescent) — dans le domaine de mesure, le signal augmente avec la quantité d'antigène.
- **PCR** : trois étapes par cycle (dénaturation, hybridation des amorces, élongation), multiplication théorique du nombre de copies de la séquence cible par $2^n$ en $n$ cycles idéaux.
- **Structure des protéines** : les ponts disulfures (liaisons S–S entre cystéines) stabilisent la structure tridimensionnelle ; remplacer une cystéine empêche le pont de se former.

### Partie I — Questionnement scientifique et technologique

### 1. Dosage spectrophotométrique du fer sérique

### Q1
> [!INDICATION]
> Relire le « Principe » du document 1 et repérer ce que subit le fer à chaque phrase : d'abord sa libération, puis son changement d'état d'oxydation, enfin la formation du produit coloré.

> [!INDICATION]
> Identifier l'espèce qui cède des électrons et celle qui intervient dans la coloration. Les couples redox de la Q3 permettent d'équilibrer la deuxième équation.

#### Solution

Les trois réactions se succèdent dans l'ordre chronologique.

**Étape 1 — libération du fer des protéines**, en milieu acide (pH 5,5) et en présence de guanidine (G) :

$$\mathrm{Fe^{3+}\!-\!P \;\longrightarrow\; Fe^{3+} + P}$$

**Étape 2 — réduction du fer ferrique** en fer ferreux par l'acide ascorbique (bilan établi en Q3) :

$$\mathrm{2\,Fe^{3+} + C_6H_8O_6 \;\longrightarrow\; 2\,Fe^{2+} + C_6H_6O_6 + 2\,H^+}$$

**Étape 3 — formation du composé coloré** avec le Ferène-S (F). Le document 1 permet d'écrire la réaction sous forme schématique.

$$\mathrm{Fe^{2+}} + n\,\mathrm{F} \longrightarrow \text{complexe coloré fer(II)–Ferène-S}$$

Le document ne précise pas le nombre $n$ de molécules de chromogène liées à un ion fer(II). Le complexe est dosé à 593 nm.

Le **réducteur** est l'**acide ascorbique** $\mathrm{C_6H_8O_6}$ (réactif 1) : il cède deux électrons aux ions $\mathrm{Fe^{3+}}$ et est oxydé en acide déshydroascorbique $\mathrm{C_6H_6O_6}$. Le **chromogène** est le **Ferène-S** (réactif 2) : c'est lui qui, en se complexant au fer ferreux, donne au milieu sa couleur.

> [!PIEGE]
> « Réducteur » ne veut pas dire « espèce réduite » : l'acide ascorbique est le réducteur parce qu'il **réduit** le fer — c'est lui-même qui s'oxyde. De même, ne pas inverser les rôles des réactifs : le réactif 1 est le réducteur, le réactif 2 le chromogène.

### Q2
> [!INDICATION]
> Comparer les compositions du blanc et de l'essai. Que mesure-t-on déjà à 593 nm avant l'ajout du chromogène ?

> [!INDICATION]
> Si tout le fer est complexé, quelle relation existe-t-il entre la quantité de fer prélevée et la quantité de complexe formée ? Tenir compte du volume final dans la cuve.

#### Solution

À 593 nm, le **blanc réactif** corrige l'absorbance des réactifs. Le sérum peut lui-même absorber, comme le montre la valeur $A_1 = 0{,}068$ avant ajout du chromogène. Le document 1 utilise donc l'accroissement $\Delta A = A_2-A_1$ pour mesurer la contribution du complexe coloré. D'après la **loi de Beer-Lambert**, à longueur d'onde et trajet optique fixés, dans le domaine de linéarité,

$$\Delta A = k \times c(\text{complexe dans la cuve}).$$

Si la libération, la réduction puis la complexation sont totales, chaque ion fer du prélèvement donne un complexe. Les $200\ \mu\text{L}$ de sérum sont dilués dans un volume final de $200 + 1\,000 + 20 = 1\,220\ \mu\text{L}$. On obtient donc

$$c(\text{complexe dans la cuve}) = \frac{200}{1\,220}\,c(\text{fer sérique}).$$

Ainsi, $\Delta A$ est **proportionnel à la concentration en fer du sérum**. L'étalon à $35{,}8\ \mu\text{mol·L}^{-1}$ subit la même dilution. Le rapport des accroissements d'absorbance donne donc le rapport des concentrations initiales (Q4).

### Q3
> [!INDICATION]
> Écrire les deux demi-équations en orientant l'une dans le sens de la réduction et l'autre dans celui de l'oxydation. Ajuster le nombre d'électrons avant de les additionner.

#### Solution

Demi-équation du couple $\mathrm{Fe^{3+}/Fe^{2+}}$ (réduction) :

$$\mathrm{Fe^{3+} + e^- = Fe^{2+}}$$

Demi-équation du couple $\mathrm{C_6H_6O_6/C_6H_8O_6}$ (oxydation de l'acide ascorbique) :

$$\mathrm{C_6H_8O_6 = C_6H_6O_6 + 2\,H^+ + 2\,e^-}$$

La première est multipliée par 2 pour échanger autant d'électrons que la seconde ; en additionnant, les électrons se compensent :

$$\boxed{\mathrm{2\,Fe^{3+} + C_6H_8O_6 \longrightarrow 2\,Fe^{2+} + C_6H_6O_6 + 2\,H^+}}$$

> [!METHODE]
> Pour un bilan redox : demi-équations de réduction des deux couples, orientation de celle du réducteur en oxydation, ajustage des électrons, somme — puis vérifier la conservation des charges et des atomes.

### Q4
> [!INDICATION]
> Le chromogène n'arrive qu'avec le réactif 2 : quelle grandeur faut-il comparer entre étalon et échantillon — $A_1$, $A_2$ ou une combinaison ?

> [!INDICATION]
> L'équation aux grandeurs (document 1) relie la concentration cherchée à la concentration de l'étalon par le rapport des accroissements d'absorbance $\Delta A = A_2 - A_1$.

#### Solution

La grandeur exploitable est l'accroissement d'absorbance lié à la formation du complexe coloré, $\Delta A = A_2 - A_1$ :

$$c(\text{fer} ;\ \text{échantillon}) = \frac{(A_2 - A_1)_{\text{échantillon}}}{(A_2 - A_1)_{\text{étalon}}} \times c(\text{fer} ;\ \text{étalon})$$

Pour l'étalon : $A_2 - A_1 = 0{,}205 - 0{,}003 = 0{,}202$. Pour l'échantillon : $A_2 - A_1 = 0{,}526 - 0{,}068 = 0{,}458$. Équation aux valeurs numériques :

$$c(\text{fer} ;\ \text{échantillon}) = \frac{0{,}458}{0{,}202} \times 35{,}8\ \mu\text{mol·L}^{-1}$$

$$\boxed{c(\text{fer} ;\ \text{sérum du patient}) = 81{,}2\ \mu\text{mol·L}^{-1}}$$

> [!PIEGE]
> Ne pas utiliser $A_2$ seule : la mesure $A_1$ corrige l'absorbance du milieu avant le chromogène ; seul l'accroissement $\Delta A$ est proportionnel au fer.

### Q5
> [!INDICATION]
> Passer de la concentration en quantité de matière à la concentration en masse par la masse molaire — attention aux préfixes (µmol → mol, g → mg).

#### Solution

$$\rho(\text{fer}) = c(\text{fer}) \times M(\text{fer})$$

$$\rho(\text{fer}) = 81{,}2\times 10^{-6}\ \text{mol·L}^{-1} \times 55{,}8\ \text{g·mol}^{-1}$$

$$\boxed{\rho(\text{fer} ;\ \text{sérum}) = 4{,}53\times 10^{-3}\ \text{g·L}^{-1} = 4{,}53\ \text{mg·L}^{-1}}$$

On retrouve la valeur annoncée par l'énoncé, ce qui valide le calcul de la Q4.

> [!METHODE]
> Pour contrôler la Q4 à partir de la valeur fournie, utiliser la relation inverse $c = \rho/M$ en convertissant d'abord les mg·L⁻¹ en g·L⁻¹.

### Q6
> [!INDICATION]
> Comparer le résultat aux valeurs de référence du document 1 — penser à choisir la ligne « Hommes », le patient étant un homme.

> [!INDICATION]
> Croiser avec les autres données de l'énoncé : signes cliniques, antécédents familiaux, ferritinémie ×4 ; le dosage suffit-il à lui seul à conclure au diagnostic ?

#### Solution

Valeurs de référence chez l'homme : $0{,}31$ à $1{,}67\ \text{mg·L}^{-1}$. Le patient : $4{,}53\ \text{mg·L}^{-1}$, environ **2,7 fois la limite supérieure**. Ce dosage révèle une **hyperferrémie franche**, compatible avec une **surcharge de l'organisme en fer**, cohérente avec la symptomatologie (perte de poids, arthropathie, douleurs abdominales) et les antécédents familiaux. Le résultat concorde avec la ferritinémie égale à quatre fois la limite supérieure de référence (stockage du fer accru) et conforte l'hypothèse d'hémochromatose héréditaire ; il ne l'établit pas à lui seul (d'autres causes de surcharge martiale existent), le diagnostic définitif reposant sur le test génétique (partie 3).

### 2. Dosage immunologique de la ferritine sérique par technique immunoenzymatique à détection en fluorescence

### Q7
> [!INDICATION]
> Identifier d'abord l'antigène : quelle molécule du puits 1 est dosée ? Puis chercher, dans le document 3, ce qui sert de phase solide et ce qui y est fixé.

#### Solution

L'**antigène** est la **ferritine** du sérum du patient (puits 1). Le document 3 précise que le **cône à usage unique sert de phase solide** pour la réaction immunologique : sa surface interne porte des **anticorps anti-ferritine immobilisés**. Lors des cycles d'aspiration/refoulement du contenu du puits 1, la ferritine du sérum est mise en contact répété avec ces anticorps et s'y lie spécifiquement : elle **reste fixée à la surface du cône** quand le contenu est refoulé. La liaison antigène-anticorps se produit donc **dans le cône**, à l'issue de l'aspiration du puits 1 — et non dans le puits, simple réservoir.

> [!PIEGE]
> Ne pas inverser : les anticorps de capture sont **immobilisés sur le cône** (phase solide), pas dissous dans le puits ; c'est ce qui permet d'entraîner l'édifice immunologique d'un puits à l'autre.

### Q8
> [!INDICATION]
> Faire l'inventaire de ce qui reste dans le cône après le puits 5 : ce qui est fixé, et tout ce qui ne l'est pas.

> [!INDICATION]
> Se demander ce qui arriverait au substrat du puits 10 en présence d'anticorps marqués restés libres dans le cône — quel signal mesurerait-on alors ?

#### Solution

Après le puits 5, le cône porte l'édifice « anticorps immobilisé – ferritine – anticorps marqué à la phosphatase alcaline », mais il reste aussi les constituants du sérum et surtout l'**excès d'anticorps marqués à l'enzyme non complexés**. Les trois lavages (puits 6, 7, 8 de tampon) **éliminent les espèces non fixées** : chaque cycle de tampon rince la paroi et entraîne les molécules libres. Sans lavage, l'enzyme des anticorps restés libres hydrolyserait elle aussi le substrat aspiré dans le cône depuis le puits 10. Les lavages successifs réduisent ainsi la **fluorescence parasite** qui fausserait le dosage.

### Q9
> [!INDICATION]
> Partir de la surface du cône et empiler vers le bas : anticorps immobilisé, puis antigène, puis ce qui a été ajouté au puits 5.

#### Solution

L'édifice fixé à la surface du cône après le puits 8 (dernier lavage) est un **complexe immunologique « en sandwich »** :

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

Un anticorps anti-ferritine immobilisé porte une molécule de ferritine, sur un autre site antigénique de laquelle est fixé un second anticorps anti-ferritine conjugué à la phosphatase alcaline.

> [!METHODE]
> Schéma d'un ELISA sandwich : toujours dessiner de la phase solide vers la solution, une flèche ou un trait par liaison Ag–Ac, et nommer chaque élément (anticorps, antigène, enzyme).

### Q10
> [!INDICATION]
> Quel signal attend-on en l'absence de ferritine ? Que pourrait révéler une fluorescence supérieure au bruit de fond ?

> [!INDICATION]
> Pour la composition : garder toute la procédure, remplacer une seule chose dans le puits 1.

#### Solution

Le **témoin négatif** permet de mesurer le bruit de fond **en l'absence de ferritine**. Une fluorescence anormalement élevée peut révéler une **fixation non spécifique** des anticorps marqués, un lavage insuffisant ou une **contamination**. Un faible signal indique que ce bruit de fond est limité dans les conditions du test.

Dans le **puits 1**, on remplace le sérum du patient par **le même volume de sérum dépourvu de ferritine**. Tout le reste de la procédure est inchangé.

### Q11
> [!INDICATION]
> Relier successivement la quantité de ferritine du sérum, la quantité d'enzyme retenue sur le cône et la quantité de produit fluorescent.

#### Solution

Dans le domaine de mesure du dosage, plus le sérum est riche en ferritine, plus le cône en capture et plus il retient d'anticorps marqués à la **phosphatase alcaline** après lavage (Q9).

La phosphatase alcaline hydrolyse le substrat aspiré dans le cône depuis le puits 10. À durée égale, plus il y a d'enzyme fixée, plus il se forme de produit fluorescent. Après refoulement dans le puits 10, **la fluorescence mesurée à 450 nm augmente donc avec la concentration en ferritine du sérum**.

> [!PIEGE]
> Seule la ferritine **fixée sur le cône** retient spécifiquement l'anticorps marqué. Les lavages (Q8) limitent la contribution des anticorps marqués non fixés.

### 3. Recherche de la mutation G845A du gène HFE

### Q12
> [!INDICATION]
> Trois températures par cycle : associer à chacune ce qu'elle provoque sur l'ADN, sur les amorces, sur la polymérase.

#### Solution

1. **Dénaturation** (environ 95 °C) : les liaisons hydrogène entre bases complémentaires sont rompues, les deux brins se séparent et servent de **matrices**.
2. **Hybridation (appariement) des amorces** (température intermédiaire) : chaque **amorce**, courte séquence complémentaire d'une extrémité du fragment visé, se lie spécifiquement à sa cible ; les deux amorces **délimitent le fragment à amplifier** (ici, celui du gène *hfe* contenant le nucléotide 845).
3. **Élongation** (environ 72 °C) : l'**ADN polymérase** thermostable synthétise le brin complémentaire de chaque matrice à partir de l'extrémité 3′ de chaque amorce.

Dans le modèle idéal, le nombre de copies de la séquence cible double à chaque cycle. Il est donc multiplié par $2^n$ en $n$ cycles. Cette **amplification exponentielle** permet d'obtenir assez d'ADN pour le séquençage.

> [!PIEGE]
> La PCR ne copie pas tout le génome : seules les séquences situées **entre les deux amorces** sont amplifiées — d'où le choix des amorces encadrant le nucléotide 845.

### Q13
> [!INDICATION]
> Chercher, dans le document 5, ce que fait la cystéine 282 dans la protéine non mutée ; que perd-on en la remplaçant par une tyrosine ?

> [!INDICATION]
> Pour le lien avec le dosage : quelle est la fonction de HFE (donnée de l'énoncé), et que devient l'absorption intestinale du fer si la protéine est non fonctionnelle ?

#### Solution

Le document 5 indique que la cystéine 282 forme un **pont disulfure** avec la cystéine 225 (C225–C282). La mutation C282Y **remplace la cystéine par une tyrosine** : le résidu 282 ne porte plus de groupe thiol —SH, le pont C225–C282 **ne peut plus se former**. Les ponts disulfures **stabilisent la structure tridimensionnelle** des protéines ; la perte du pont C225–C282, associée au changement de nature du résidu (tyrosine aromatique et volumineuse), peut modifier le repliement : la mutation C282Y pourrait donc entraîner un **changement de structure tridimensionnelle de HFE**.

HFE, dans la membrane des entérocytes, **limite l'absorption intestinale du fer**. Chez le patient, les deux allèles portent la mutation G845A. Si le changement de repliement réduit l'activité de HFE, l'absorption peut devenir **excessive**, d'où la concentration sérique en fer élevée constatée chez les patients atteints d'hémochromatose — $4{,}53\ \text{mg·L}^{-1}$ chez le patient, contre $0{,}31$ à $1{,}67\ \text{mg·L}^{-1}$ chez l'homme sain (Q6) — et la mise en réserve accrue (ferritinémie égale à quatre fois la limite supérieure de référence).

> [!METHODE]
> Relier la perte du pont disulfure à une modification possible de la **structure**, puis de la **fonction** de HFE. Expliquer ensuite l'**observation clinique** en s'appuyant sur la valeur du fer sérique.

### Partie II — Question de synthèse

### Q14
> [!INDICATION]
> Définir d'abord le test prédictif avec le document 6 (individu sans symptôme, recherche d'un risque), puis chercher les raisons dans l'énoncé : caractère héréditaire, révélation à l'âge adulte, diagnostic tardif et complications.

> [!INDICATION]
> Organiser la réponse en trois blocs : raisons, intérêts, précautions — en appuyant chaque précaution sur le document 6 (liberté de décision, confidentialité, conseil génétique, tests de susceptibilité).

#### Solution

Un test génétique prédictif est effectué sur un individu **ne présentant aucun symptôme**, pour découvrir une altération génétique indiquant un risque de développer ultérieurement la maladie.

**Raisons pouvant conduire à le demander.** Les **antécédents familiaux** d'abord : la forme d'hémochromatose liée au gène *hfe* étudiée ici se transmet sur un mode récessif ; les proches parents d'un malade peuvent avoir hérité de la même mutation, et l'arbre généalogique peut révéler des membres atteints. Ensuite le **caractère tardif de la révélation** : la maladie se manifeste surtout à l'âge adulte et est souvent diagnostiquée trop tard pour prévenir des complications invalidantes (cirrhose, diabète, cardiomyopathie, décès prématuré) ; un test prédictif permettrait de repérer une prédisposition avant tout symptôme.

**Intérêts potentiels.** Repérer une prédisposition permet de proposer une surveillance du bilan en fer et, si une surcharge apparaît, un traitement **précoce** pour limiter les complications. Le **conseil génétique** aide aussi à informer la famille et à éclairer un projet parental. Si les deux parents sont hétérozygotes pour G845A, chacun transmet l'allèle muté avec une probabilité de $1/2$. À chaque grossesse, la probabilité que l'enfant soit homozygote pour cette mutation vaut donc $1/2 \times 1/2 = 1/4$, soit **25 %**. La probabilité de développer des symptômes est plus faible.

**Précautions à prendre.** Décision **personnelle** et libre — demander ou non le test, connaître ou non les résultats —, qui suppose une information claire et complète (consentement éclairé) ; **confidentialité** des résultats, données sensibles touchant l'« intimité biologique » ; **accompagnement par un conseil génétique** ; lucidité sur la portée : un test prédictif n'apporte le plus souvent qu'une indication de risque (test de susceptibilité, facteurs environnementaux), et la pénétrance de l'hémochromatose est incomplète (homozygotes asymptomatiques, surtout des femmes) ; enfin, prévenir l'anxiété et le risque de discrimination (assurance, emploi).

> [!METHODE]
> La Q14 relève de la compétence C5. Appuyer les paragraphes sur le document 6 sans le recopier. Pour chaque intérêt du test, préciser ce que le résultat permet de savoir et ce qui reste incertain.

## Sujet 2 — Mise en place d'un système d'aquaculture durable

La partie I enchaîne la biochimie énergétique de la nitrification, l'étude de la microalgue *Chlorella* et un contrôle qualité ; la partie II est une synthèse sur le cycle de l'azote. **Rappels de cours utiles** :

- **Couplage énergétique**. Le document 1 donne $\Delta_r G^{\prime\circ} = -nF\Delta E^{\prime\circ}$. Dans les conditions standard du document, une valeur négative indique une réaction exergonique. Pour étudier le couplage à la synthèse d'ATP, on additionne les enthalpies libres des deux réactions en tenant compte des quantités mises en jeu.
- **Types trophiques** (document 2) : source d'énergie (lumière → phototrophe ; oxydation → chimiotrophe), source d'électrons (minérale → lithotrophe ; organique → organotrophe), source de carbone (minérale/CO₂ → autotrophe ; organique → hétérotrophe).
- **Numération en cellule de Malassez** : on compte les cellules dans un nombre connu d'unités de comptage de volume connu ; $c_N = \frac{\sum n}{a \times V} \times F_d$.
- **Dilution d'une suspension**. Le nombre de cellules transférées se conserve, d'où $c_{\text{mère}} V_{\text{mère}} = c_{\text{fille}} V_{\text{fille}}$.
- **Cycle de l'azote** : azote organique → ammonium → nitrite → nitrate (nitrification, bactéries nitrifiantes) → assimilation par les végétaux → azote organique.

### Partie I — Questionnement scientifique et technologique

### 1. Nitratation chez *Nitrospira*

### Q1
> [!INDICATION]
> Pour chaque couple, écrire la demi-équation **de réduction**. Équilibrer les atomes d'oxygène avec $\mathrm{H_2O}$, ceux d'hydrogène avec $\mathrm{H^+}$ et les charges avec des électrons.

#### Solution

Réduction du couple $\mathrm{NO_3^- / NO_2^-}$ (oxydant : $\mathrm{NO_3^-}$ ; réducteur : $\mathrm{NO_2^-}$) :

$$\mathrm{NO_3^- + 2\,H^+ + 2\,e^- \longrightarrow NO_2^- + H_2O}$$

Réduction du couple $\mathrm{O_2 / H_2O}$ (oxydant : $\mathrm{O_2}$ ; réducteur : $\mathrm{H_2O}$) :

$$\mathrm{O_2 + 4\,H^+ + 4\,e^- \longrightarrow 2\,H_2O}$$

### Q2
> [!INDICATION]
> Le document 1 dit quel est le donneur initial (réducteur du couple 1) et quel est l'accepteur final (oxydant du couple 2) : l'équation-bilan est l'oxydation du premier par le second.

> [!INDICATION]
> Inverser la demi-équation du couple 1, diviser par 2 celle du couple 2 (pour deux électrons), puis additionner.

#### Solution

Donneur initial d'électrons : le **nitrite** $\mathrm{NO_2^-}$ ; accepteur final : le **dioxygène** $\mathrm{O_2}$. Oxydation du nitrite (inverse de la demi-équation de Q1) :

$$\mathrm{NO_2^- + H_2O \longrightarrow NO_3^- + 2\,H^+ + 2\,e^-}$$

Réduction du dioxygène pour deux électrons :

$$\mathrm{\tfrac{1}{2}\,O_2 + 2\,H^+ + 2\,e^- \longrightarrow H_2O}$$

Somme (électrons et protons compensés) — équation-bilan de la nitratation :

$$\boxed{\mathrm{NO_2^- + \tfrac{1}{2}\,O_2 \longrightarrow NO_3^-}}$$

(soit $2\,\mathrm{NO_2^-} + \mathrm{O_2} \longrightarrow 2\,\mathrm{NO_3^-}$ après multiplication par 2).

> [!PIEGE]
> Le donneur d'électrons est bien le **nitrite** et non le nitrate : dans le couple $\mathrm{NO_3^- / NO_2^-}$ mis en jeu ici, *Nitrospira* oxyde le nitrite (c'est la nitratation) — le nitrate est le produit.

### Q3
> [!INDICATION]
> Calculer d'abord $\Delta E^{\prime\circ} = E_2^{\prime\circ} - E_1^{\prime\circ}$ (potentiel de l'accepteur moins celui du donneur), puis appliquer $\Delta_r G^{\prime\circ} = -nF\Delta E^{\prime\circ}$ avec $n = 2$.

#### Solution

$$\begin{aligned}
\Delta E^{\prime\circ} &= E_2^{\prime\circ} - E_1^{\prime\circ} \\
&= (0{,}82 - 0{,}42)\ \text{V} \\
&= 0{,}40\ \text{V}.
\end{aligned}$$

$$\begin{aligned}
\Delta_r G^{\prime\circ} &= -n F \Delta E^{\prime\circ} \\
&= -2 \times 96\,500 \times 0{,}40\ \text{J·mol}^{-1} \\
&= -77\,200\ \text{J·mol}^{-1}.
\end{aligned}$$

$$\boxed{\Delta_r G^{\prime\circ} \approx -77\ \text{kJ·mol}^{-1}}$$

> [!PIEGE]
> Respecter l'ordre $E_2^{\prime\circ} - E_1^{\prime\circ}$ (accepteur final moins donneur). Inverser les potentiels changerait le signe de l'enthalpie libre et conduirait à conclure à tort que la nitratation est défavorable dans les conditions standard.

### Q4
> [!INDICATION]
> Quel est le signe de la somme des enthalpies libres si l'on couple l'oxydation d'une mole de nitrite à la synthèse d'une mole d'ATP ? Suivre ensuite les flèches des protons sur le schéma du document 1.

#### Solution

Dans les conditions standard du document 1, la nitratation est **exergonique** ($-77{,}2\ \text{kJ·mol}^{-1}$) et la synthèse d'ATP est **endergonique** ($+30\ \text{kJ·mol}^{-1}$). Pour une mole de nitrite oxydée couplée à la formation d'une mole d'ATP, le bilan vaut

$$\Delta G^{\prime\circ}_{\text{bilan}} = (-77{,}2 + 30)\ \text{kJ} = -47{,}2\ \text{kJ} < 0.$$

**Le couplage est donc énergétiquement possible.** D'après le schéma du document 1, le transfert des électrons du nitrite au dioxygène permet le passage de protons vers l'espace périplasmique. Leur retour vers le cytoplasme à travers l'ATP synthase fournit l'énergie nécessaire à la formation d'ATP à partir d'ADP et de phosphate. Ce bilan ne détermine pas la quantité d'ATP effectivement produite.

> [!METHODE]
> Additionner les enthalpies libres des réactions couplées en tenant compte de leurs coefficients. Le couplage est favorable si le bilan est négatif dans les conditions considérées.

### Q5
> [!INDICATION]
> Utiliser le document 2 : caractériser *Nitrospira* successivement par sa source d'énergie et sa source d'électrons, en appui sur le document 1.

#### Solution

- **Source d'énergie** : l'énergie vient de l'**oxydation d'un composé minéral**, l'ion nitrite (document 1 : énergie produite lors de l'oxydation des nitrites) → **chimiotrophe** ;
- **source d'électrons** : le donneur d'électrons est un **composé minéral**, le nitrite → **lithotrophe**.

*Nitrospira* est donc **chimiolithotrophe**. La source de carbone est un critère distinct que le document 1 ne précise pas.

### 2. Étude de la microalgue *Chlorella*

### 2.1. Culture de *Chlorella* en eau de pisciculture

### Q6
> [!INDICATION]
> Repérer dans le document 3 le sel qui apporte l'essentiel de l'azote minéral. Sous quelle forme cet azote est-il présent dans l'eau de pisciculture après biofiltration ?

> [!INDICATION]
> Quelles molécules indispensables à la multiplication de *Chlorella* contiennent de l'azote ?

#### Solution

Dans le milieu de Bristol (document 3), le nitrate de sodium $\mathrm{NaNO_3}$ apporte l'essentiel de l'azote minéral sous forme d'ions nitrate. Le milieu contient aussi de l'EDTA, un composé organique. Le sujet précise que les microalgues peuvent assimiler le nitrate issu de la biofiltration. La croissance de *Chlorella* sur ce milieu éclairé illustre cette capacité.

Elle assimile le **nitrate** comme source d'azote pour synthétiser ses molécules azotées (acides aminés, protéines, acides nucléiques) nécessaires à la multiplication. Dans l'eau de pisciculture, les nitrates issus de la biofiltration constituent donc une source d'azote assimilable : *Chlorella* **élimine le nitrate tout en se multipliant**, ce qui épure l'eau d'élevage.

### Q7
> [!INDICATION]
> Écrire d'abord l'équation aux unités : microalgues / (unités × mL par unité), le facteur de dilution étant sans unité.

> [!INDICATION]
> Attention à la conversion du volume d'une unité de comptage : 0,01 µL, exprimé en mL. Le résultat est arrondi à deux chiffres significatifs.

#### Solution

Équation aux grandeurs (document 4) :

$$c_N = \frac{\sum n(\text{microalgues} ;\ \text{unité de comptage})}{a \times V(\text{unité de comptage})} \times F_d$$

Équation aux unités :

$$\frac{\text{microalgues}}{\text{unités} \times \text{mL par unité}} \times (\text{sans unité}) = \text{microalgues·mL}^{-1}$$

Avec $V = 0{,}01\ \mu\text{L} = 10^{-5}\ \text{mL}$, $a = 10$, $\sum n = 380$ et $F_d = 10$ (dilution au 1/10) :

$$c_N = \frac{380}{10 \times 10^{-5}} \times 10\ \text{microalgues·mL}^{-1}$$

$$\boxed{c_N = 3{,}8\times 10^{7}\ \text{microalgues·mL}^{-1}}$$

L'étiquette annonce $4{,}0\times 10^{7} \pm 0{,}4\times 10^{7}$, soit l'intervalle $[3{,}6\times 10^{7}\ ;\ 4{,}4\times 10^{7}]$ microalgues·mL⁻¹ : la valeur $3{,}8\times 10^{7}$ y appartient, la suspension est **conforme** à l'annonce du fournisseur.

> [!PIEGE]
> Deux conversions se nichent dans cette question : $0{,}01\ \mu\text{L} = 10^{-5}\ \text{mL}$, et le facteur de dilution $F_d = 10$ **multiplie** le résultat de la numération (la suspension est dix fois plus concentrée que la dilution comptée).

### Q8
> [!INDICATION]
> Lors de la dilution, le nombre de cellules se conserve. Exprimer le volume final en fonction du litre d'eau initial et du volume ajouté.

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

> [!METHODE]
> Avec une concentration en cellules par mL, le produit $c_N V$ donne un **nombre de cellules** si $V$ est exprimé en mL. Distinguer le volume d'eau initial du volume final de la suspension.

### 2.2. Les microalgues *Chlorella*, un aliment piscicole

### Q9
> [!INDICATION]
> Repérer dans le document 5 les besoins d'un bassin de 3 000 L (masse totale, lipides, acides gras) et la composition des *Chlorella* ; les comparer, critère par critère, aux apports de 650 g de biomasse.

> [!INDICATION]
> Pour justifier le « maximum » : tester le bassin suivant (4 000 L) sur le critère limitant.

#### Solution

Pour un bassin de 3 000 L, besoins journaliers : **420 g** de nourriture totale, dont **63 g** de lipides et **6,3 g** d'acides gras. Composition des *Chlorella* : 10,5 g de lipides et 2,7 g d'acides gras pour 100 g. Apports de 650 g de biomasse par jour :

- **masse totale** : $650\ \text{g} \geq 420\ \text{g}$ — couvert ;
- **lipides** : $650\ \text{g} \times \dfrac{10{,}5}{100} = 68{,}25\ \text{g} \geq 63\ \text{g}$ — couvert ;
- **acides gras** : $650\ \text{g} \times \dfrac{2{,}7}{100} = 17{,}55\ \text{g} \geq 6{,}3\ \text{g}$ — couvert.

Pour fournir les 63 g de lipides, il faut disposer de $63/0{,}105 = 600\ \text{g}$ de *Chlorella*, ce que permettent les 650 g produits. Les trois besoins indiqués pour 3 000 L sont couverts par la production journalière. Les bassins plus petits ont des besoins inférieurs. Dès 4 000 L, il faudrait au moins $84\ \text{g}$ de lipides par jour, davantage que les $68{,}25\ \text{g}$ disponibles. **Parmi les bassins du document 5, celui de 3 000 L est donc le plus grand dont les besoins sont couverts.**

> [!PIEGE]
> Le critère limitant n'est pas la masse totale (650 ≥ 420 semble confortable) mais les **lipides** : toujours comparer tous les critères avant de conclure, et tester le bassin suivant pour justifier un « maximum ».

### 3. Contrôle qualité de l'eau du système d'aquaculture

### Q10
> [!INDICATION]
> Chercher dans la fiche technique (document 6) tout ce qui indique que la mesure se fait **après l'achèvement** des réactions, et non au cours de la cinétique : durée d'incubation, mention « totale », unique relevé d'absorbance.

#### Solution

Les informations caractérisant le dosage enzymatique **en point final** :

- la **réaction enzymatique** (nitrate réductase NaR + donneur d'électrons NADH,H⁺) est conduite à son terme : incubation 20 min, « durée nécessaire pour que la réaction enzymatique soit **totale** » — tout le nitrate de l'échantillon est réduit en nitrite ;
- les nitrites formés participent ensuite à une **réaction chimique totale indicatrice** qui donne un produit coloré. Le document prévoit 10 min d'incubation à température ambiante pour cette révélation ;
- l'absorbance est relevée **une seule fois à 540 nm, contre un blanc réactif, après un temps fixé** — pas de suivi cinétique.

En point final : on mesure le résultat de la réaction achevée, qui reflète la concentration initiale en substrat.

### Q11
> [!INDICATION]
> Inverser la droite d'étalonnage $A = 0{,}004\rho - 0{,}001$ : isoler $\rho$ puis substituer $A = 0{,}383$. Conclure par comparaison à l'intervalle 40–120 mg·L⁻¹.

#### Solution

$$\rho(\mathrm{NO_3^-}) = \frac{A + 0{,}001}{0{,}004}$$

$$\rho = \frac{0{,}383 + 0{,}001}{0{,}004} = \frac{0{,}384}{0{,}004}$$

$$\boxed{\rho(\mathrm{NO_3^-}) = 96\ \text{mg·L}^{-1}}$$

$40 \leq 96 \leq 120$ : la concentration est dans l'intervalle où croissance des microalgues et survie des poissons sont satisfaisantes — **la teneur en nitrate est conforme et ne nécessite aucun ajustement**.

> [!PIEGE]
> Ne pas oublier l'ordonnée à l'origine $-0{,}001$ en inversant la droite : $\rho = (A + 0{,}001)/0{,}004$, et non $A/0{,}004$.

### Q12
> [!INDICATION]
> Suivre l'azote dans le système : sous quelle forme part-il des poissons, qui le transforme et en quoi, qui l'assimile ? Préciser le nom des organismes à chaque flèche.

#### Solution

```text
   AZOTE ORGANIQUE  (biomasse des poissons, aliments, déjections)
        │
        │  excrétion d'ammonium par les poissons
        │  et minéralisation des déchets organiques par les décomposeurs
        ▼
   NH4+  (ammonium)
        │
        │  bactéries nitrosantes (Nitrosomonas) : nitritation
        ▼
   NO2-  (nitrite)
        │
        │  bactéries nitrifiantes nitratantes (Nitrospira) : nitratation
        ▼
   NO3-  (nitrate)
        │
        │  microalgues Chlorella : assimilation (croissance)
        ▼
   AZOTE ORGANIQUE  (biomasse de Chlorella)
        │
        │  poissons : consommation (aliment piscicole)
        ▼
   AZOTE ORGANIQUE  (biomasse des poissons)   → cycle refermé
```

Organismes impliqués : **poissons** (excrétion d'ammonium), **microorganismes décomposeurs** (minéralisation des déchets), **bactéries nitrifiantes** — nitrosantes du genre *Nitrosomonas* (ammonium → nitrite) et nitratantes *Nitrospira* (nitrite → nitrate) —, **microalgues *Chlorella*** (assimilation du nitrate), retour aux poissons par l'alimentation.

> [!METHODE]
> Un cycle biogéochimique se dessine en suivant **l'élément** (ici N) d'étape en étape : formes organique et minérales (NH₄⁺, NO₂⁻, NO₃⁻), transformation à chaque flèche, organisme responsable nommé sur la flèche.

### Partie II — Question de synthèse

### Q13
> [!INDICATION]
> Premier temps : remonter la chaîne — rejets agricoles (quelles formes d'azote ? document 7), transport par les cours d'eau, prolifération des algues (quel nutriment limite normalement leur croissance ?).

> [!INDICATION]
> Pour chaque préconisation (2 et 4), l'expliquer par un mécanisme du cycle de l'azote : d'où vient l'azote visé, où agit la préconisation sur son trajet ?

#### Solution

**Rejets d'azote et marées vertes.** Les pratiques agricoles et d'élevage intensives rejettent l'azote sous plusieurs formes (document 7) : nitrates des **engrais minéraux**, ammonium et matière organique des **effluents d'élevage** (lisier, ateliers hors sol). Les microorganismes décomposeurs minéralisent l'azote organique en ammonium. Les bactéries nitrifiantes transforment ensuite l'ammonium en nitrite puis en nitrate, comme dans le système d'aquaculture.

Quand les apports dépassent les besoins des cultures, les pluies peuvent lessiver les nitrates en excès. Ceux-ci gagnent les cours d'eau, puis le littoral. Après une fin d'hiver sèche, de fortes pluies de printemps peuvent entraîner d'un coup les nitrates accumulés dans les sols. Les algues vertes assimilent cet azote pour se multiplier. Avec un fort ensoleillement, elles prolifèrent et s'échouent sur le rivage, formant des **marées vertes**. D'après le document 7, la baie de Saint-Brieuc concentre 70 % des **zones d'échouage** du littoral breton.

**Préconisation 2 — limiter les légumineuses.** Les bactéries symbiotiques des légumineuses fixent le diazote atmosphérique $\mathrm{N_2}$. Une partie de cet azote se retrouve dans les résidus végétaux laissés au sol. Leur décomposition libère de l'ammonium, que la nitrification transforme en nitrate. Dans un sol déjà excédentaire en azote, limiter cet apport supplémentaire peut réduire la quantité de nitrate lessivable, à condition de ne pas le remplacer par des engrais azotés.

**Préconisation 4 — végétaux entre cultures et cours d'eau.** Le nitrate drainé par les eaux de ruissellement doit traverser cette bande végétalisée avant d'atteindre le cours d'eau ; les végétaux qui la composent **assimilent le nitrate** (leur source d'azote) et interceptent une partie du flux, tout en ralentissant le ruissellement. Moins d'azote minéral parvient au cours d'eau puis au littoral : la bande agit comme **filtre biologique** sur le trajet du nitrate dans le cycle.

> [!METHODE]
> La Q13 relève de la compétence C5. Pour chaque préconisation du document 7, préciser quelle forme d'azote est en jeu et comment la mesure réduit l'apport de nitrate au littoral.

## Bilan

**Méthodes à retenir** :

- **Dosage spectrophotométrique** : identifier l'espèce qui absorbe (mesure contre blanc), relier l'absorbance à la concentration (Beer-Lambert) sous l'hypothèse de transformations totales, puis étalonner par comparaison à un étalon traité identiquement — en exploitant $\Delta A = A_2 - A_1$ quand le chromogène arrive en seconde étape (sujet 1, Q1–Q5).
- **Bilans redox** : demi-équations de réduction des couples, oxydation du réducteur, ajustage des électrons, somme ; repérer donneur et accepteur dans une chaîne respiratoire (sujet 2, Q1–Q2).
- **Énergétique**. Utiliser $\Delta_r G^{\prime\circ} = -nF\Delta E^{\prime\circ}$ pour l'oxydoréduction, puis ajouter le coût de la synthèse d'ATP. Vérifier le signe du bilan dans les conditions standard (sujet 2, Q3–Q4).
- **Immunodosage ELFA/ELISA** : raisonner en sandwich (anticorps immobilisé – antigène – anticorps marqué), justifier les lavages (éliminer l'enzyme non fixée), la hausse du signal (antigène → enzyme → produit fluorescent) et le témoin négatif (bruit de fond) (sujet 1, Q7–Q11).
- **Génétique moléculaire** : les trois étapes de la PCR et leur rôle ; relier mutation, structure des protéines (ponts disulfures) et fonction, puis fonction et observation clinique (sujet 1, Q12–Q13).
- **Biotechnologies de mesure** : numération directe en cellule de Malassez (équations aux unités puis aux valeurs, conversions µL→mL, facteur de dilution) ; dilution d'ensemencement par conservation du nombre de cellules ; dosage enzymatique en point final (réaction totale, mesure unique) et inversion d'une droite d'étalonnage (sujet 2, Q6–Q11).
- **Synthèses** : construire la réponse en blocs (définition, raisons/intérêts, précautions ; ou mécanisme, puis chaque préconisation) en appuyant chaque affirmation sur un document, sans le recopier (sujet 1 Q14, sujet 2 Q13).

**Prérequis à revoir** : oxydoréduction et demi-équations ; loi de Beer-Lambert et étalonnage ; structure des protéines (liaisons, ponts disulfures, repliement) ; principes de l'ELISA et de la PCR ; types trophiques ; loi de Nernst et couplage énergétique du métabolisme ; numération microbienne et dilutions ; cycle de l'azote (nitritation, nitratation, assimilation).

**Questions classiques transposables**. Les Q1 à Q5 du sujet 1 illustrent un dosage spectrophotométrique avec un étalon unique et les Q7 à Q11 un immunodosage en sandwich. Dans le sujet 2, les Q3 et Q4 portent sur le couplage énergétique, les Q7 et Q8 sur la numération directe suivie d'une dilution et la Q11 sur l'exploitation d'une droite d'étalonnage.
