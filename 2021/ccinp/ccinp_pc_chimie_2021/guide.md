# CCINP PC — Chimie 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Opus 5.5 | max · standard | 19/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f23b9c5e0c7b95381489f6f8356af780848a9978#diff-a6959ad0e4bec1a6f1d8f705904ff4050d76866e521210d27d83af5bef5ed4bd) |

## Présentation du sujet

Épreuve spécifique — filière PC du concours CCINP, session 2021 (PC3C), durée 4 h, calculatrices autorisées. **Deux problèmes indépendants**, à traiter dans l'ordre de votre choix, chaque problème étant lui-même constitué de parties indépendantes avec leurs données en fin de problème.

**Problème 1 (Q1–Q25) — Synthèse asymétrique de la (–)-swainsonine** (chimie organique, d'après Organic Letters 2011, 13, 6452) :

- *Partie I* : synthèse de l'intermédiaire I à partir de la (–)-érythronolactone — préparation de la N-tert-butylsulfinylimine 5 (Q1–Q4), préparation du 3-triméthylsilylprop-2-yn-1-ol 10 par réaction de Grignard puis silylation (Q5–Q11, avec spectres RMN ¹H et IR), puis addition du mélange d'allénylzincs 12a/12b sur la sulfinimine (Q12–Q14) ;
- *Partie II* : accès à la (–)-swainsonine — désilylation de l'alcyne au méthanolate de potassium (Q15–Q16), hydrogénation ménagée, coupure de l'éther silylé, mésylation et cyclisation (Q17–Q20), coupure du groupe sulfinyle et N-allylation (Q21–Q22), métathèse des alcènes au carbène de Grubbs I (Q23), hydrogénation finale (Q24), stéréoisomère conduisant à la 8-épi-swainsonine (Q25).

Notions mobilisées : familles fonctionnelles et mécanismes aux flèches courbes, spectroscopie RMN ¹H/IR, acidité (pKa) et réactions acide-base, réactifs organométalliques (Grignard, allénylzinc), silicium électrophile et liaison Si–F, stéréochimie (R/S, chiralité axiale des allènes, diastéréoisomérie), mésylation, mécanisme de Chauvin de la métathèse.

**Problème 2 (Q26–Q50) — Le chlorure d'or (III)** (chimie des éléments et cinétique) :

- *Partie I* : structure électronique de Au, structure CFC et masse volumique, diagramme d'OM des complexes ML₆/ML₄, géométrie de AuCl₄⁻ (Q26–Q31) ;
- *Partie II* : synthèse du chlorure d'or (III) — eau régale, potentiels standard, constantes d'équilibre, surtensions (Q32–Q36), synthèse industrielle à 250 °C sous 10 bar de Cl₂ (Q37–Q39) ;
- *Partie III* : applications — catalyse par AuCl₃ (synthèse de cétones aromatiques à partir d'alcynes, Q40–Q43) et étude cinétique de la réduction de AuCl₄⁻ par HCOOH (Q44–Q50 : ordres partiels, loi d'Arrhenius).

Notions mobilisées : configuration électronique et classification, empilement CFC, théorie du champ cristallin (OM des complexes), thermochimie, électrochimie (Nernst, E°, K, surtensions, courbes i–E), cinétique formelle (loi de vitesse, ordres, méthode des vitesses initiales, pseudo-ordre, Arrhenius).

**Difficulté et gestion du temps** : 4 h pour 50 questions (environ 4–5 min par question en moyenne) ; les questions de calcul rapide (Q16, Q28, Q32–Q34, Q39, Q48–Q50) et de cours (Q26, Q29, Q31, Q44) rapportent vite des points — ne pas s'y attarder. Les mécanismes (Q8, Q18, Q41, Q43) demandent de la précision dans les flèches courbes. **Questions abordables à ne pas manquer** : Q1, Q5–Q11, Q13, Q15–Q16, Q26–Q28, Q31–Q34, Q38–Q39, Q44, Q48–Q50.

## Problème 1 — Synthèse asymétrique de la (–)-swainsonine

Deux parties indépendantes ; notations simplifiées autorisées pour les mécanismes.

**Rappel de cours** : un mécanisme se rédige avec des flèches courbes allant des doublets nucléophiles (ou liaisons π) vers les sites électrophiles, en respectant la règle de l'octet et la conservation des atomes et des charges. En spectroscopie, le déplacement chimique situe le proton (tableau fourni), la multiplicité renseigne sur le nombre de voisins (n+1), et l'échange avec D₂O fait disparaître le signal des protons labiles (O–H).

**Partie I — Synthèse de l'intermédiaire I**

**I.1 — Synthèse de la N-tert-butylsulfinylimine 5**

### Q1
> [!INDICATION]
> La (–)-érythronolactone est la lactone (ester cyclique) de l'acide érythronique : un cycle à 5 sommets avec un C=O et deux CH–OH.

> [!INDICATION]
> Entourer le carbonyle du cycle et les deux C–OH ; nommer chaque famille (ester cyclique = lactone ; alcool).

#### Solution
La (–)-érythronolactone est la γ-lactone de l'acide érythronique, 3,4-dihydroxyoxolan-2-one :

```text
        O
        ‖
   O — C
   |     |
  CH2    CH — OH
    \   /
     CH — OH
```

Groupes caractéristiques à entourer : le groupe **ester** –C(=O)–O–, inclus dans le cycle (ester cyclique, ou lactone), de la famille des **esters**, et les deux groupes **hydroxyle** –OH, de la famille des **alcools** (ici secondaires). Sur le dessin de l'énoncé, les deux liaisons C–OH sont en arrière du plan : les deux groupes OH sont du même côté du cycle.

### Q2
> [!INDICATION]
> Comparer 1 et 2 : quel groupe caractéristique de 1 est transformé, et quel réactif apporte le groupe OMe ? Quel est le rôle de H₂SO₄ ?

> [!INDICATION]
> C'est une addition nucléophile suivie d'une élimination sur un ester, en catalyse acide : commencer par activer le carbonyle, puis rendre l'oxygène du cycle bon groupe partant avant de l'éliminer.

#### Solution
La transformation 1 → 2 (H₂SO₄ en quantité catalytique, méthanol à reflux) ouvre la lactone 1 en ester méthylique 2, HO–CH₂–CH(OBn)–CH(OBn)–CO₂Me. C'est une **transestérification en catalyse acide**, par addition nucléophile puis élimination. En notation simplifiée, on ne représente que le groupe ester du cycle, –C(=O)–O–CH₂–.

1. **Activation électrophile** : un doublet de l'oxygène du carbonyle capte un proton ; le carbone de l'ion obtenu, stabilisé par mésomérie, est plus électrophile.
2. **Addition nucléophile** : un doublet de l'oxygène du méthanol attaque ce carbone et le doublet π se rabat sur l'oxygène ; on obtient un intermédiaire tétraédrique.
3. **Prototropie** : le proton porté par l'oxygène du méthanol fixé passe sur l'oxygène intracyclique, qui devient un bon groupe partant.
4. **Élimination** : un doublet du groupe OH reforme la liaison C=O et la liaison entre le carbone et l'oxygène intracyclique se rompt. Le cycle s'ouvre : l'alcool primaire HO–CH₂– est libéré.
5. **Déprotonation** : l'ester protoné cède son proton ; on obtient 2 et le catalyseur est régénéré.

```text
1.  >C=O  +  H⁺                 ⇌   >C=O⁺–H   ↔   >C⁺–O–H
2.  >C⁺–OH  +  CH3–OH           ⇌   HO–C(–O–CH2–)–O⁺(H)–CH3
3.  HO–C(–O–CH2–)–O⁺(H)–CH3     ⇌   HO–C(–OCH3)–O⁺(H)–CH2–
4.  HO–C(–OCH3)–O⁺(H)–CH2–      ⇌   H–O⁺=C(–OCH3)–   +   HO–CH2–
5.  H–O⁺=C(–OCH3)–              ⇌   O=C(–OCH3)–   +   H⁺
```

Toutes les étapes sont renversables : le méthanol, solvant en très large excès, déplace l'équilibre vers l'ester méthylique 2.

> [!METHODE]
> Sur un ester en catalyse acide, l'ordre des étapes est toujours le même : protonation du carbonyle, addition du nucléophile, prototropie, élimination du groupe partant protoné, déprotonation. Chaque flèche part d'un doublet et la charge globale se conserve.

### Q3
> [!INDICATION]
> Comparer 3 et 4 : quel groupe caractéristique est transformé ? S'agit-il d'une oxydation ou d'une réduction ?

> [!INDICATION]
> Il faut un donneur d'hydrure qui s'arrête au stade de l'aldéhyde : penser au réactif encombré que l'on emploie à basse température, en quantité stœchiométrique.

#### Solution
La transformation 3 → 4 convertit le groupe ester –CO₂Me en groupe aldéhyde –CHO : c'est une **réduction ménagée d'un ester en aldéhyde**. On utilise **un seul équivalent d'hydrure de diisobutylaluminium (DIBAL-H)**, dans un solvant apolaire anhydre (toluène ou dichlorométhane), **à basse température (−78 °C)** et sous atmosphère inerte, puis on hydrolyse le milieu à froid. À cette température, l'intermédiaire d'addition de l'hydrure est stable jusqu'à l'hydrolyse, ce qui évite la réduction jusqu'à l'alcool primaire. LiAlH₄ ne conviendrait pas : il réduirait l'ester en alcool primaire.

### Q4
> [!INDICATION]
> Classer les quatre substituants du carbone 1 avec les règles de Cahn, Ingold et Prelog. Pour départager les deux substituants carbonés, comparer les atomes qu'ils portent ; une double liaison compte deux fois l'atome lié.

> [!INDICATION]
> Repérer où pointe l'atome d'hydrogène, non dessiné, à partir de la liaison C–OBn hachurée, puis lire le sens de rotation 1 → 2 → 3.

#### Solution
Le carbone 1 de 5 porte quatre substituants différents : –OBn, –CH(OBn)–, –CH=N– et H. Classement de Cahn, Ingold et Prelog :

- rang 1 : **–OBn** (atome O, Z = 8) ;
- rang 2 : **–CH(OBn)–**, dont le carbone porte (O, C, H) ;
- rang 3 : **–CH=N–**, dont le carbone porte (N, N, H), la double liaison comptant deux fois l'azote ; au premier point de différence, O l'emporte sur N, donc ce groupe passe après le précédent ;
- rang 4 : **H**.

Sur le dessin de l'énoncé, la liaison C–OBn est en arrière du plan : l'atome d'hydrogène, non représenté, pointe vers l'avant. Vu de face, le parcours 1 → 2 → 3 (OBn en bas, carbone voisin en haut à gauche, carbone de l'imine en haut à droite) se fait dans le sens horaire. Comme le substituant de rang 4 pointe vers l'observateur, le sens réel est inverse.

$$
\boxed{\text{le carbone 1 de 5 est de configuration } S}
$$

La géométrie de ce carbone n'a pas changé depuis la lactone, où il est R : c'est le classement des deux substituants carbonés qui s'inverse quand le groupe ester (O, O, O) est remplacé par le groupe imine (N, N, H).

> [!PIEGE]
> Quand le substituant de rang 4 pointe vers l'observateur, le sens lu sur le dessin est l'inverse du sens réel. Autre confusion fréquente : un descripteur peut changer au cours d'une synthèse sans que la géométrie du carbone change.

**I.2 — Synthèse du 3-triméthylsilylprop-2-yn-1-ol 10**

**Rappel de cours** : en RMN ¹H, un proton avec n voisins équivalents donne un signal à n+1 pics ; les déplacements chimiques usuels sont donnés dans le tableau du sujet (O–H 1,0–6,0 ; C≡C–H 2,0–2,5 ; –CH–O– 3,5–4,8 ppm). En IR (tableau fourni) : O–H 3 200–3 650 cm⁻¹ (large, intense), ≡C–H 3 250–3 300, C–H alcane 2 840–2 960, C≡C 2 000–2 260 (faible). Un proton labile (O–H) s'échange avec D₂O et son signal disparaît.

### Q5
> [!INDICATION]
> Compter les protons du prop-2-yn-1-ol (HC≡C–CH₂–OH) et apparier chaque signal (multiplicité, déplacement) à un groupe de protons équivalents.

> [!INDICATION]
> Le signal qui disparaît avec D₂O est celui d'un proton échangeable : lequel ? Écrire l'échange H/D.

#### Solution
D'après le tableau de données (O–H : 1,0–6,0 ppm ; C≡C–H : 2,0–2,5 ppm ; –CH–O– : 3,5–4,8 ppm) :

- **A (doublet, ≈ 4,3 ppm)** : les **2 H du groupe CH₂–OH** (–CH–O–), couplés au H acétylénique (J ≈ 2–3 Hz) → doublet ;
- **B (triplet, ≈ 2,5 ppm)** : le **1 H acétylénique C≡C–H**, couplé aux 2 H du CH₂ → triplet ;
- **C (singulet, ≈ 1,8 ppm)** : le **1 H de l'hydroxyle O–H** (déplacement variable, 1,0–6,0 ppm).

Les hauteurs des paliers d'intégration sont bien dans le rapport 2 : 1 : 1.

Réaction responsable de la disparition de C avec D₂O (échange proton/deutérium) :

$$
\mathrm{HC{\equiv}C{-}CH_2{-}OH + D_2O \rightleftharpoons HC{\equiv}C{-}CH_2{-}OD + HOD}
$$

Le proton de l'alcool est remplacé par un deutérium, non observé en RMN ¹H.

> [!PIEGE]
> Ne pas confondre multiplicités : le CH₂ (2 H voisins du H acétylénique) donne un doublet, et le H acétylénique (2 voisins) donne un triplet.

### Q6
> [!INDICATION]
> Lire le nombre d'onde de chaque bande repérée (A et B sont très proches, C est isolée) et le confronter aux gammes du tableau de données IR.

> [!INDICATION]
> Deux liaisons du tableau absorbent dans la même région : la largeur de la bande permet de les distinguer.

#### Solution
Sur le spectre, les bandes A et B sont toutes deux voisines de 3 300 cm⁻¹ et la bande C est voisine de 2 100 cm⁻¹. D'après le tableau de données IR :

- **A (bande large et intense, vers 3 350 cm⁻¹)** : vibration d'élongation **ν(O–H)** de l'alcool, élargie par les liaisons hydrogène (3 200–3 650 cm⁻¹) ;
- **B (bande fine et intense, vers 3 290 cm⁻¹, qui émerge de la bande large)** : vibration d'élongation **ν(C–H) de l'alcyne terminal** ≡C–H (3 250–3 300 cm⁻¹) ;
- **C (bande fine et faible, vers 2 120 cm⁻¹)** : vibration d'élongation **ν(C≡C)** de la triple liaison (2 000–2 260 cm⁻¹).

Les deux petites bandes vers 2 900 cm⁻¹, que l'énoncé ne repère pas, sont celles des liaisons C–H du groupe CH₂ (2 840–2 960 cm⁻¹).

### Q7
> [!INDICATION]
> Quel réactif organomagnésien se forme quand du magnésium réagit avec le bromoéthane dans le THF ? Écrire l'équation d'insertion du Mg dans C–Br.

#### Solution
Le réactif 6, formé in situ à partir des copeaux de magnésium et du bromoéthane dans le THF anhydre, est le **bromure d'éthylmagnésium** (réactif de Grignard) :

$$
\mathrm{CH_3CH_2Br + Mg \rightarrow CH_3CH_2MgBr}
$$

(insertion du magnésium dans la liaison C–Br). Le dosage en retour par le diiode repose sur :

$$
\mathrm{CH_3CH_2MgBr + I_2 \rightarrow CH_3CH_2I + MgBrI}
$$

ce qui donne le rendement de 73 % de la réaction de formation.

### Q8
> [!INDICATION]
> Les trois mentions soulignées concernent la préparation de l'organomagnésien 6. Quelle propriété de ce réactif impose d'écarter toute trace d'eau ?

> [!INDICATION]
> Pour l'addition lente : quelle réaction peut avoir lieu entre l'organomagnésien déjà formé et le bromoéthane encore présent dans le ballon ? Penser aussi à l'exothermicité.

#### Solution
Les trois conditions soulignées dans le protocole (THF **anhydre**, verrerie **passée à l'étuve**, addition **goutte-à-goutte** du bromoéthane) concernent la préparation de l'organomagnésien 6.

- **THF anhydre et verrerie passée à l'étuve** : il faut éliminer toute trace d'eau. L'organomagnésien est une base très forte (pKa du couple de l'éthane égal à 50) : l'eau le détruirait par une réaction acide-base totale.

$$
\mathrm{CH_3CH_2MgBr + H_2O \rightarrow CH_3CH_3 + \tfrac{1}{2}\,Mg(OH)_2 + \tfrac{1}{2}\,MgBr_2}
$$

L'atmosphère inerte répond au même souci : elle écarte la vapeur d'eau, le dioxygène et le dioxyde de carbone de l'air, qui réagissent aussi avec l'organomagnésien.

$$
\mathrm{CH_3CH_2MgBr + CO_2 \rightarrow CH_3CH_2CO_2MgBr}
$$

- **Addition goutte-à-goutte du bromoéthane** : le bromoéthane reste en faible concentration dans le ballon, ce qui limite le **couplage de Wurtz** entre l'organomagnésien déjà formé et le bromoéthane qui n'a pas encore réagi.

$$
\mathrm{CH_3CH_2MgBr + CH_3CH_2Br \rightarrow CH_3CH_2CH_2CH_3 + MgBr_2}
$$

L'addition lente permet aussi de maîtriser l'échauffement : la formation de l'organomagnésien est très exothermique et le protocole impose de rester en dessous de 50 °C (le THF bout à 66 °C).

> [!METHODE]
> Un organomagnésien est à la fois nucléophile (carbone δ−) et très basique : il déprotone tout composé à hydrogène acide (eau, alcool, alcyne terminal) en donnant l'alcane correspondant. C'est ce qui impose un milieu rigoureusement anhydre, et c'est aussi ce qu'exploite la suite du protocole (Q9).

### Q9
> [!INDICATION]
> Combien d'équivalents de EtMgBr reste-t-il après la première déprotonation (0,72 mol d'alcool pour 1,46 mol de Grignard) ? Quelles sont les deux fonctions acides du prop-2-yn-1-ol (pKa 13,6 et ≈ 23) ?

> [!INDICATION]
> Comparer ces pKa à celui de l'éthane (≈ 50, tableau) : les réactions acide-base sont quasi totales (K = 10^ΔpKa). Nommer le gaz formé.

#### Solution
Le Grignard étant en excès (n(EtMgBr) = 2,0 × 0,73 = 1,46 mol pour 0,72 mol d'alcool), il se produit une **double déprotonation** :

- **7** = alcoolate de magnésium : $\mathrm{HC{\equiv}C{-}CH_2{-}OMgBr}$ ;
- **8** = alcoolate-acétylure : $\mathrm{BrMg{-}C{\equiv}C{-}CH_2{-}OMgBr}$.

Le gaz dégagé est l'**éthane** $\mathrm{CH_3CH_3}$ (un équivalent à chaque déprotonation). Justification thermodynamique : pKa(HC≡CCH₂OH) = 13,6 et pKa(RC≡CH) ≈ 23, très inférieurs à pKa(C₂H₆) ≈ 50, donc :

$$
K_1 = 10^{50 - 13{,}6} \approx 10^{36} \gg 1
$$

$$
K_2 = 10^{50 - 23} = 10^{27} \gg 1
$$

Les deux réactions acide-base sont quasi totales.

### Q10
> [!INDICATION]
> Comparer les électronégativités de Pauling de Si (1,9) et Cl (3,2) : quel atome porte le δ+ (site électrophile) ?

> [!INDICATION]
> Combien de sites nucléophiles l'espèce 8 possède-t-elle, et combien d'équivalents de TMSCl introduit-on ? Contrôler la structure proposée avec la formule brute de 9 donnée par l'énoncé.

#### Solution
Électronégativités de Pauling : χ(Cl) = 3,2 > χ(Si) = 1,9, donc la liaison est polarisée :

$$
\mathrm{Si^{\delta+}{-}Cl^{\delta-}}
$$

Le silicium porte la charge partielle positive : c'est le site **électrophile** de TMSCl. L'espèce 8 possède deux sites nucléophiles, le carbone de l'acétylure et l'oxygène de l'alcoolate, et l'on introduit deux équivalents de TMSCl (1,45 mol pour 0,72 mol) : chaque site attaque un atome de silicium et substitue un ion chlorure.

$$
\mathrm{BrMg{-}C{\equiv}C{-}CH_2{-}OMgBr + 2\,Me_3SiCl \rightarrow Me_3Si{-}C{\equiv}C{-}CH_2{-}O{-}SiMe_3 + 2\,MgBrCl}
$$

L'espèce **9** est donc $\mathrm{Me_3Si{-}C{\equiv}C{-}CH_2{-}O{-}SiMe_3}$, soit TMS–C≡C–CH₂–O–TMS. Sa formule brute est bien C₉H₂₀OSi₂, celle de l'énoncé. L'hydrolyse acide coupe ensuite la liaison O–Si de l'éther silylé et libère l'alcool 10 ; la liaison C–Si de l'alcyne est conservée.

> [!PIEGE]
> Ne silyler que le carbone de l'acétylure donnerait une espèce à un seul atome de silicium, incompatible avec la formule C₉H₂₀OSi₂ : la formule brute fournie par l'énoncé sert de contrôle.

### Q11
> [!INDICATION]
> Quel est le rôle d'une extraction liquide-liquide (solubilité du produit organique dans Et₂O vs sels minéraux dans l'eau) ? À quoi servent les lavages (eau, puis saumure) et le séchage sur MgSO₄ ?

#### Solution
- **Extraction au diéthyléther** : le produit 10, peu soluble dans l'eau et très soluble dans l'éther, passe de la phase aqueuse (contenant H₂SO₄, les sels de magnésium et les produits minéraux) vers la phase éthérée ; les deux extractions de 400 mL épuisent la phase aqueuse.
- **Lavages à l'eau** : éliminent l'acide sulfurique résiduel et les sels minéraux dissous dans la phase organique.
- **Lavage à la saumure (NaCl saturé)** : diminue la solubilité des composés organiques dans l'eau (relargage), ce qui facilite la séparation des phases et casse les émulsions ; c'est aussi un pré-séchage.
- **Séchage sur MgSO₄ anhydre** : piège les dernières traces d'eau ; la concentration à l'évaporateur rotatif élimine l'éther, puis la distillation sous vide purifie 10.

**I.3 — Obtention de l'intermédiaire I**

### Q12
> [!INDICATION]
> Quelle base conjuguée obtient-on en arrachant un H du carbone 1 de 11 ? Chercher ses formes mésomères.

> [!INDICATION]
> Passer en revue les autres atomes d'hydrogène de 11 : leur base conjuguée serait-elle stabilisée par délocalisation ? Attention, l'alcyne de 11 ne porte plus d'hydrogène acétylénique.

#### Solution
Dans 11, TMS–C≡C–CH₂–OMOM, l'alcyne ne porte plus d'hydrogène acétylénique. La base conjuguée obtenue en arrachant un H du carbone 1 est un carbanion **stabilisé par mésomérie** : la charge négative se délocalise sur la triple liaison (forme propargylique et forme allénique).

$$
\mathrm{TMS{-}C{\equiv}C{-}\overset{\ominus}{C}H{-}OMOM \;\longleftrightarrow\; TMS{-}\overset{\ominus}{C}{=}C{=}CH{-}OMOM}
$$

S'y ajoute l'effet inductif attracteur de l'atome d'oxygène lié à ce carbone. Les autres atomes d'hydrogène de 11 (groupes CH₃ du TMS, groupes O–CH₂–O et O–CH₃ du MOM) donneraient des carbanions sans délocalisation, comparables à celui d'un alcane (pKa de l'ordre de 50). Les H du carbone 1 sont donc les plus acides, et le sec-butyllithium, base très forte, les arrache quantitativement. La forme allénique annonce la structure des allénylzincs 12a et 12b.

> [!METHODE]
> Pour justifier qu'un H est « le plus acide », comparer les pKa et invoquer la stabilisation de la base conjuguée (mésomérie, effet inductif).

### Q13
> [!INDICATION]
> Rappeler la géométrie d'un allène (deux π perpendiculaires) : quelles conditions sur les substituants terminaux rendent la molécule chirale (chiralité axiale) ?

> [!INDICATION]
> Deux énantiomères ont des pouvoirs rotatoires spécifiques opposés : que dit la loi de Biot pour un mélange dont le pouvoir rotatoire est nul ?

#### Solution
L'allénylzinc 12a est l'**allène** $\mathrm{(TMS)(BrZn)C{=}C{=}CH(OMOM)}$. Les deux liaisons π cumulées sont dans des plans perpendiculaires : le plan qui contient TMS et ZnBr est perpendiculaire au plan qui contient H et OMOM. Chaque carbone terminal porte deux substituants différents : la molécule n'a ni plan ni centre de symétrie et n'est pas superposable à son image dans un miroir. Elle est **chirale** (chiralité axiale, sans atome de carbone asymétrique) ; 12b est son énantiomère.

Deux énantiomères ont des pouvoirs rotatoires spécifiques opposés. D'après la loi de Biot, le pouvoir rotatoire du mélange est proportionnel à la différence de leurs concentrations : il n'est nul que si elles sont égales. Le mélange est donc **racémique** :

$$
\boxed{x_{12a} = x_{12b} = 50\,\%}
$$

C'est le résultat attendu, puisque 12a et 12b sont formés à partir de l'espèce 11, achirale, sans induction asymétrique.

> [!PIEGE]
> Un allène n'est chiral que si chaque carbone terminal porte deux substituants différents ; un allène symétrique (ex. H₂C=C=CH₂) est achiral.

### Q14
> [!INDICATION]
> Comparer les formules de 5, de 12a et de I : combien d'atomes de carbone asymétriques la réaction crée-t-elle ? Les centres stéréogènes déjà présents dans 5 sont-ils touchés ?

> [!INDICATION]
> Deux stéréoisomères qui ont en commun la configuration de certains centres stéréogènes peuvent-ils être énantiomères ?

#### Solution
L'addition de l'allénylzinc sur la liaison C=N de 5, suivie de l'hydrolyse, crée **deux nouveaux atomes de carbone asymétriques** : le carbone lié à l'azote (ancien carbone de l'imine) et le carbone qui porte le groupe OMOM (ancien carbone terminal de l'allène). Les trois centres stéréogènes apportés par 5, énantiopure, gardent leur configuration : les deux carbones qui portent OBn et l'atome de soufre.

Il y a donc 2² = 4 stéréoisomères possibles, dont I. La réaction forme :

$$
\boxed{3 \text{ autres stéréoisomères}}
$$

L'énoncé les représente avec deux liaisons de configuration non précisée. Ces quatre stéréoisomères ont la même configuration pour les trois centres hérités de 5 et diffèrent par un ou deux des nouveaux centres, jamais par tous leurs centres stéréogènes : aucun n'est l'image d'un autre dans un miroir. Ils sont donc tous **diastéréoisomères** entre eux, et en particulier diastéréoisomères de I. Des diastéréoisomères se forment en quantités inégales, d'où le caractère majoritaire de I.

> [!METHODE]
> Pour compter les stéréoisomères formés : fixer les éléments stéréogènes apportés par le réactif énantiopur, ne faire varier que ceux que la réaction crée (2ⁿ possibilités pour n centres créés), puis conclure sur les relations. Deux stéréoisomères qui ne diffèrent que par une partie de leurs centres sont diastéréoisomères.

#### Compléments de cours — Partie I (problème 1)

**Familles fonctionnelles et spectroscopies.** La lactone est un ester cyclique. En RMN ¹H, la multiplicité suit la règle n+1 et les déplacements chimiques dépendent de l'environnement (tableau du sujet) ; les protons labiles (O–H, N–H) s'échangent avec D₂O (disparition du signal). En IR, ν(O–H) alcool est large et intense vers 3 200–3 650 cm⁻¹, ν(C≡C) est faible vers 2 000–2 260 cm⁻¹.

**Réactifs de Grignard.** R–MgX se forme par insertion de Mg dans C–X ; c'est une base forte (alcane RH formé par protonation, pKa ≈ 50) et un nucléophile. Réactions parasites : destruction par l'eau (milieu anhydre indispensable) et couplage de Wurtz (R–MgX + R–X → R–R + MgX₂), limité par une addition lente. Le dosage au diiode (R–MgX + I₂ → R–I) permet de titrer le réactif formé.

**Silicium électrophile.** χ(Si) = 1,9 < χ(Cl) = 3,2 : la liaison Si–Cl est polarisée Si^δ+–Cl^δ− ; les nucléophiles (acétylures, alcoolate) attaquent le silicium. La liaison Si–F (≈ 565 kJ·mol⁻¹) est la plus forte : c'est la force motrice des désilylations par les fluorures (mécanisme A–E via un silicium pentacoordonné).

**Stéréochimie.** Règles de Cahn–Ingold–Prelog pour R/S. Allènes à substituants terminaux différents : chiralité axiale. Un mélange racémique (50/50 d'énantiomères) est optiquement inactif. Addition diastéréosélective sur une sulfinimine énantiopure (auxiliaire d'Ellman) : création de deux atomes de carbone asymétriques, quatre produits diastéréoisomères.

**Partie II — Accès à la (–)-swainsonine**

**Rappel de cours** : réaction acide-base et constante d'équilibre K = 10^(pKa(acide produit) − pKa(acide réactif)) ; principe de Le Chatelier (précipitation d'un produit insoluble déplace l'équilibre) ; mésylation (–OMs = bon groupe partant) ; mécanisme de Chauvin de la métathèse (carbène métallique [M]=CR₂, cycloaddition [2+2] → métallacyclobutane, cyclorétro-[2+2]).

### Q15
> [!INDICATION]
> Écrire la réaction acide-base entre MeOH (acide) et CO₃²⁻ (base) : quels sont l'acide et la base conjugués formés ?

> [!INDICATION]
> K = 10^(pKa(acide formé) − pKa(acide de départ)) avec pKa(HCO₃⁻/CO₃²⁻) = 10,3 et pKa(MeOH/MeO⁻) = 15,5 : conclure.

#### Solution
Réaction acide-base entre le méthanol et le carbonate de potassium :

$$
\mathrm{MeOH + CO_3^{2-} \rightleftharpoons MeO^- + HCO_3^-}
$$

Constante d'équilibre (quotient des constantes d'acidité des deux couples) :

$$
K = 10^{\,pK_a(\mathrm{HCO_3^-}) - pK_a(\mathrm{MeOH})}
$$

$$
K = 10^{10{,}3 - 15{,}5} = 10^{-5{,}2} \approx 6{\times}10^{-6}
$$

$K \ll 1$ : la réaction est a priori **très peu avancée** (le méthanol, acide plus faible que HCO₃⁻, cède mal son proton à CO₃²⁻).

### Q16
> [!INDICATION]
> Calculer n(K₂CO₃) introduit (M = 138,2 g·mol⁻¹) et la masse de KHCO₃ qui se formerait si la réaction était totale (M(KHCO₃) = 100,1 g·mol⁻¹) : comparer à 6,88 g.

> [!INDICATION]
> Expliquer le caractère total par les solubilités dans MeOH (tableau) : KHCO₃ précipite (Le Chatelier), MeOK reste dissous.

#### Solution
Quantités introduites : M(K₂CO₃) = 2×39,1 + 12,0 + 3×16,0 = 138,2 g·mol⁻¹ ;

$$
n(\mathrm{K_2CO_3}) = \frac{9{,}50}{138{,}2} = 6{,}87{\times}10^{-2}\ \mathrm{mol}
$$

Masse de méthanol : m = 100 mL × 0,792 kg·L⁻¹ = 79,2 g, soit n(MeOH) = 79,2/32,0 = 2,48 mol (large excès).

Si la réaction était totale, il se formerait n(HCO₃⁻) = 6,87×10⁻² mol de KHCO₃, soit :

$$
m(\mathrm{KHCO_3}) = 6{,}87{\times}10^{-2} \times (39{,}1 + 1{,}0 + 12{,}0 + 48{,}0) = 6{,}87{\times}10^{-2} \times 100{,}1
$$

$$
\boxed{m(\mathrm{KHCO_3}) = 6{,}88\ \mathrm{g}}
$$

C'est exactement la masse observée (6,88 g) : la réaction est **totale** après 6 h.

Explication par les solubilités dans le méthanol : KHCO₃ y est **insoluble** (≈ 0 mmol/100 mL) → il précipite et est séparé par filtration, ce qui déplace l'équilibre vers la droite (principe de Le Chatelier) et rend la réaction totale malgré un K défavorable ; MeOK formé (68,7 mmol dans 100 mL) reste dissous (solubilité 86,7 mmol/100 mL), tandis que K₂CO₃ solide (solubilité 22,5 mmol/100 mL) se dissout au fur et à mesure de la consommation. D'où [MeOK] ≈ 0,687 ≈ 0,7 mol·L⁻¹.

> [!METHODE]
> Un équilibre thermodynamiquement défavorable (K ≪ 1) peut devenir total si un produit précipite ou est éliminé : penser Le Chatelier + solubilités.

### Q17
> [!INDICATION]
> Comparer 13 et 14 : la triple liaison terminale –C≡C–H de 13 devient une double liaison terminale –CH=CH₂ dans 14. Quelle transformation est-ce ?

> [!INDICATION]
> Il faut réduire l'alcyne en alcène **sans aller jusqu'à l'alcane** et sans toucher aux éthers (OBn, OTBS) : penser au catalyseur au palladium désactivé employé pour l'hydrogénation ménagée des alcynes.

#### Solution
La transformation 13 → 14 convertit l'alcyne terminal –C≡C–H en alcène terminal –CH=CH₂ : c'est une **hydrogénation ménagée** (semi-hydrogénation) de la triple liaison. On emploie du **dihydrogène H₂** (pression voisine de 1 bar, un seul équivalent consommé) en présence du **catalyseur de Lindlar** (palladium déposé sur CaCO₃, empoisonné par des sels de plomb et de la quinoléine), à température ambiante, dans un solvant comme l'acétate d'éthyle ou le méthanol. Le catalyseur empoisonné arrête la réduction au stade de l'alcène et laisse intacts les éthers benzyliques (OBn) et l'éther silylé (OTBS), qu'une hydrogénation sur palladium actif couperait (cf. Q24).

### Q18
> [!INDICATION]
> 14 porte un éther silylé R–CH₂–O–Si(tBu)Me₂ (groupe TBS) : la désilylation par un fluorure commence par l'addition de F⁻ sur le silicium (acide de Lewis). Écrire l'intermédiaire pentacoordonné (silicium hypervalent).

> [!INDICATION]
> L'élimination rompt la liaison **Si–O** : c'est l'ion alcoolate R–CH₂–O⁻ qui part (puis se protone en alcool 15). Pourquoi la formation de la liaison Si–F est-elle la force motrice ?

#### Solution
La transformation 14 → 15 coupe l'**éther silylé** R–CH₂–O–Si(tBu)Me₂ (groupe TBS, porté par l'alcool primaire) et libère l'alcool primaire R–CH₂–OH ; le réactif est un fluorure (ici nBu₄N⁺F⁻, TBAF). Mécanisme d'addition-élimination (A–E) au silicium hypervalent.

1. **Addition** : l'ion fluorure F⁻, nucléophile, attaque l'atome de silicium, électrophile (liaison Si–O polarisée, Si^δ+). Le silicium, élément de la 3ᵉ période, s'entoure de cinq liaisons : on obtient un **silicate pentacoordonné** (silicium hypervalent), chargé négativement.

$$
\mathrm{R{-}CH_2{-}O{-}Si(tBu)Me_2 + F^- \rightarrow [R{-}CH_2{-}O{-}Si(F)(tBu)Me_2]^-}
$$

2. **Élimination** : le doublet de la liaison Si–O se rabat sur l'oxygène et l'ion **alcoolate** est expulsé, tandis que se forme le fluorure de silyle F–Si(tBu)Me₂.

$$
\mathrm{[R{-}CH_2{-}O{-}Si(F)(tBu)Me_2]^- \rightarrow R{-}CH_2{-}O^- + F{-}Si(tBu)Me_2}
$$

3. **Protonation** de l'alcoolate par l'eau du milieu : on obtient l'alcool 15.

$$
\mathrm{R{-}CH_2{-}O^- + H_2O \rightarrow R{-}CH_2{-}OH + HO^-}
$$

La force motrice est la formation de la liaison **Si–F très forte** (≈ 565 kJ·mol⁻¹, contre ≈ 450 kJ·mol⁻¹ pour Si–O).

### Q19
> [!INDICATION]
> MeSO₂Cl + Et₃N sur un alcool : quelle réaction classique (mésylation) ? Écrire l'équation avec Et₃N qui piège HCl.

> [!INDICATION]
> Pourquoi le mésylate –OMs est-il un bien meilleur groupe partant que –OH (penser au pKa de l'acide correspondant) ?

#### Solution
Réaction de mésylation de l'alcool 15 par le chlorure de mésyle en présence de triéthylamine :

$$
\mathrm{15{-}OH + MeSO_2Cl + Et_3N \rightarrow 15{-}O{-}SO_2CH_3\ (16) + Et_3NH^+Cl^-}
$$

Représentation topologique de 16 : le groupe –O–SO₂–CH₃ (mésylate –OMs) est fixé sur le carbone de 15 ; l'atome de soufre est tétraédrique, lié aux deux oxygènes du sulfonyle (S=O), au CH₃ et à l'oxygène de 15.

**Intérêt** : le mésylate –OMs est un **excellent groupe partant** (base conjuguée d'un acide fort), bien meilleur que –OH : la transformation 15 → 16 **active l'alcool en bon nucléofuge**, ce qui permet la substitution intramoléculaire (cyclisation) de l'étape suivante 16 → 17.

### Q20
> [!INDICATION]
> Le réactif est NaH : l'ion hydrure H⁻ (base très forte) arrache le proton porté par l'azote de la sulfinamide de 16. Quel gaz se dégage alors ?

> [!INDICATION]
> L'amidure ainsi formé (N⁻) fait une **substitution nucléophile intramoléculaire (SN2)** sur le carbone primaire porteur de –OMs : flèche du doublet de N vers ce carbone, départ de MsO⁻, fermeture d'un cycle à cinq chaînons (pyrrolidine 17).

#### Solution
Le réactif est NaH. Le gaz dégagé est le **dihydrogène H₂**. L'ion hydrure apporté par NaH est une base très forte (pKₐ du couple H₂/H⁻ égal à 35) : il arrache le proton porté par l'azote de la sulfinamide de 16 (pKₐ voisin de 25). La constante de cette réaction vaut 10^(35 − 25) = 10¹⁰ et le départ du gaz la rend totale.

1. **Réaction acide-base** : le doublet de l'ion hydrure attaque l'atome d'hydrogène lié à l'azote ; le doublet de la liaison N–H reste sur l'azote, qui porte alors une charge négative.

$$
\mathrm{R{-}NH{-}S(O)tBu + H^- \rightarrow R{-}\overset{\ominus}{N}{-}S(O)tBu + H_2}
$$

2. **Substitution nucléophile intramoléculaire (SN2)** : un doublet de l'azote attaque le carbone primaire qui porte le groupe mésylate, à l'opposé de la liaison C–O ; dans le même temps, cette liaison se rompt et l'ion mésylate CH₃SO₃⁻, très bon nucléofuge, est expulsé.

L'azote se lie ainsi au carbone CH₂ situé en bout de chaîne : avec les trois carbones qui les séparent, il ferme un cycle à cinq chaînons (pyrrolidine), ce qui donne 17. Le carbone attaqué est un CH₂ : aucun centre stéréogène n'est modifié.

$$
\mathrm{16 + NaH \rightarrow 17 + H_2 + CH_3SO_3Na}
$$

### Q21
> [!INDICATION]
> La transformation 17 → 18 coupe la liaison **N–S** (retrait de l'auxiliaire sulfinyle) : les deux gaz de l'énoncé sont le 2-méthylpropène et le monoxyde de soufre S=O. Commencer par protoner l'azote (doublet de N vers H de H₃O⁺).

> [!INDICATION]
> L'azote protoné devient un bon groupe partant : la liaison N–S se rompt en libérant l'amine ; le fragment tert-butyle–S(O)⁺ se fragmente en carbocation tert-butyle (→ 2-méthylpropène) et S=O. L'amine est enfin protonée en ammonium (contre-ion Cl⁻).

#### Solution
La transformation 17 → 18 coupe la liaison N–S : l'azote se retrouve dans un ion ammonium et le groupe tert-butylsulfinyle part sous forme de 2-méthylpropène et de monoxyde de soufre, tous deux gazeux. On note R₂N–S(O)–C(CH₃)₃ l'espèce 17.

1. **Protonation de l'azote** : un doublet de l'azote capte un proton de l'acide.

$$
\mathrm{R_2N{-}S(O){-}C(CH_3)_3 + H^+ \rightleftharpoons R_2\overset{\oplus}{N}H{-}S(O){-}C(CH_3)_3}
$$

2. **Rupture de la liaison N–S** : le doublet de cette liaison se rabat sur l'azote chargé positivement, devenu bon groupe partant ; l'amine secondaire R₂NH est libérée.

$$
\mathrm{R_2\overset{\oplus}{N}H{-}S(O){-}C(CH_3)_3 \rightarrow R_2NH + (CH_3)_3C{-}\overset{\oplus}{S}{=}O}
$$

3. **Fragmentation** : le doublet de la liaison C–S se rabat sur le soufre ; on obtient le monoxyde de soufre et un carbocation tertiaire, stabilisé par ses trois groupes méthyle.

$$
\mathrm{(CH_3)_3C{-}\overset{\oplus}{S}{=}O \rightarrow (CH_3)_3C^{\oplus} + S{=}O}
$$

4. **Élimination (E1)** : le carbocation perd un proton en position β ; il se forme le 2-méthylpropène.

$$
\mathrm{(CH_3)_3C^{\oplus} \rightarrow (CH_3)_2C{=}CH_2 + H^+}
$$

5. **Protonation de l'amine** par l'acide chlorhydrique (pKₐ du couple voisin de 11) : on obtient le chlorure d'alkylammonium 18.

$$
\mathrm{R_2NH + HCl \rightarrow R_2NH_2^+ + Cl^-}
$$

Le départ des deux gaz (2-méthylpropène et S=O) rend la transformation totale.

### Q22
> [!INDICATION]
> Le bromure d'allyle est un électrophile (C–Br primaire) : qui attaque (l'amine libérée par Et₃N de l'ammonium 18) ? Équilibrer avec les sels d'ammonium formés.

#### Solution
La triéthylamine (en excès) déprotonne l'ammonium 18 (libère l'amine 17), qui attaque le bromure d'allyle par SN2 sur le carbone primaire porteur du Br ; HBr formé est piégé par Et₃N. Équation globale :

$$
\mathrm{18 + CH_2{=}CH{-}CH_2Br + 2\,Et_3N \rightarrow 19 + Et_3NH^+Cl^- + Et_3NH^+Br^-}
$$

(19 = amine N-allylée, $\mathrm{17{-}N{-}CH_2{-}CH{=}CH_2}$).

### Q23
> [!INDICATION]
> Mécanisme de Chauvin : cycloaddition [2+2] du carbène métallique sur la double liaison entourée de 19 → métallacyclobutane I ; cyclorétro-[2+2] → nouveau carbène + éthylène ; seconde [2+2] intramoléculaire → métallacycle II ; cyclorétro-[2+2] → 20 + carbène régénéré.

> [!INDICATION]
> Le carbène actif du cycle est le méthylidène [Ru]=CH₂ : représenter les deux cyclobutanes métalliques (Ru + 3 carbones).

#### Solution
Mécanisme de Chauvin de la métathèse des alcènes (RCM, fermeture de cycle intramoléculaire), appliqué à la diène 19 dont la double liaison entourée (groupe N-allyle) est la plus réactive vis-à-vis du carbène de Grubbs I, [Ru]=CHPh.

- **Métallacycle I** : cycloaddition [2+2] du carbène de Grubbs I [Ru]=CHPh sur la double liaison du groupe N-allyle de 19. Son ouverture (cyclorétro-[2+2]) libère le **styrène** PhCH=CH₂ et donne le **carbène I**.

```text
Métallacycle I                        Carbène I

 [Ru] ─── CH ── CH2 ── N<             [Ru] ══ CH ── CH2 ── N<
   │       │
Ph─CH ─── CH2
```

Le **carbène I** est donc [Ru]=CH–CH₂–N< (carbène de ruthénium portant le fragment issu du N-allyle), et non le méthylidène [Ru]=CH₂.

- **Métallacycle II** : cycloaddition [2+2] **intramoléculaire** du carbène I sur l'autre double liaison de 19 (le groupe vinyle CH₂=CH–CH(OMOM)–). Les deux atomes de carbone du cycle appartiennent à 19.

```text
 [Ru] ─── CH ── CH2 ── N ───────┐
   │       │                    │
  CH2 ─── CH ── CH(OMOM) ── CH ─┘
```

L'ouverture (cyclorétro-[2+2]) du métallacycle II libère la double liaison C=C du bicycle **20** et le carbène [Ru]=CH₂ (méthylidène, carbène II). Ce dernier réagit avec une nouvelle molécule de 19 (métallacycle III) : de l'éthylène se dégage et le carbène I est régénéré.

> [!METHODE]
> Métathèse des alcènes (Chauvin) : [M]=CR₂ + C=C → métallacyclobutane → cyclorétro-[2+2] → nouveau C=C + nouveau [M]=CR₂. Les fragments alkylidène sont échangés entre les alcènes.

### Q24
> [!INDICATION]
> 21 porte encore une double liaison C=C (issue de la métathèse) et deux éthers benzyliques (OBn) ; 22, la (–)-swainsonine, est saturée et porte trois OH libres. Quelle réaction réduit la C=C **et** coupe les éthers benzyliques ?

> [!INDICATION]
> L'hydrogénation catalytique sur Pd/C réduit l'alcène et réalise l'**hydrogénolyse** des liaisons O–CH₂Ph (départ de toluène), libérant les fonctions alcool.

#### Solution
La transformation 21 → 22 est une **hydrogénation catalytique** sur **palladium sur charbon (Pd/C)** : **dihydrogène H₂** (pression de 1 bar ou un peu plus), catalyseur solide, dans un solvant comme le méthanol ou l'éthanol, à température ambiante. Dans ces conditions, deux transformations ont lieu :

- **réduction de la double liaison C=C** du cycle à six chaînons (issue de la métathèse) ;
- **hydrogénolyse des deux éthers benzyliques** (coupure des liaisons O–CH₂Ph, avec formation de toluène) : les fonctions alcool sont libérées.

$$
\mathrm{R{-}O{-}CH_2Ph + H_2 \xrightarrow{Pd/C} R{-}OH + CH_3Ph}
$$

On obtient la **(–)-swainsonine**, trihydroxyindolizidine saturée.

### Q25
> [!INDICATION]
> La (–)-8-épi-swainsonine ne diffère de la (–)-swainsonine que par la configuration du carbone 8 (celui qui porte OH sur le cycle à six chaînons). De quel carbone de I ce C8 provient-il ?

> [!INDICATION]
> C8 provient du carbone portant OMOM. Il faut donc le stéréoisomère de I identique en tout sauf à ce carbone : c'est l'un des trois diastéréoisomères dénombrés en Q14.

#### Solution
La (–)-8-épi-swainsonine ne diffère de la (–)-swainsonine que par la configuration du carbone 8, qui porte un groupe OH. Ce carbone provient du carbone de I qui porte le groupe OMOM. Le carbone voisin, à la jonction des deux cycles, provient du carbone de I lié à l'azote : il a la même configuration dans les deux alcaloïdes.

Il faut donc partir du **stéréoisomère qui ne diffère de I que par la configuration du carbone portant OMOM** : même configuration que I pour le carbone lié à l'azote, pour les deux carbones qui portent OBn et pour le soufre. C'est l'un des trois diastéréoisomères de I dénombrés à la question Q14.

#### Compléments de cours — Partie II (problème 1)

**Acidité et équilibre acide-base.** K = 10^(pKa(acide produit) − pKa(acide réactif)) ; un équilibre défavorable est déplacé si un produit précipite (Le Chatelier). Ici : MeOH + CO₃²⁻ ⇌ MeO⁻ + HCO₃⁻, K = 10⁻⁵·², mais KHCO₃ insoluble dans MeOH précipite → réaction totale et [MeOK] ≈ 0,7 mol·L⁻¹.

**Désilylation par les fluorures.** Mécanisme A–E : addition de F⁻ sur Si (Lewis acide) → silicate pentacoordonné (Si hypervalent) → élimination → Si–F formé (liaison très forte, force motrice) + carbanion/alcoolate qui se protone.

**Mésylation et substitution.** R–OH + MsCl/Et₃N → R–OMs ; –OMs est un excellent groupe partant (base conjuguée d'acide fort), ce qui active l'alcool pour une SN2 intramoléculaire (cyclisation).

**Métathèse des alcènes (Grubbs I, mécanisme de Chauvin).** [Ru]=CHPh échange ses fragments alkylidène avec les alcènes : [2+2] → métallacyclobutane → cyclorétro-[2+2]. Pour une diène, la métathèse intramoléculaire (RCM) donne un cycloalcène (ici le bicycle 20) avec départ d'éthylène.

## Problème 2 — Le chlorure d'or (III)

**Partie I — Structure du chlorure d'or (III)**

**Rappel de cours** : configuration électronique et règles de remplissage (Klechkowski, exceptions : sous-couche d pleine) ; structure CFC (a = 2√2 r, 4 atomes/maille, masse volumique ρ = 4M/(N_A a³)) ; théorie du champ cristallin pour les complexes (splitting des d : t₂g/e_g en octaédrique, passage au plan carré).

### Q26
> [!INDICATION]
> Z(Au) se déduit de la configuration [Xe] 4f¹⁴ 5d¹⁰ 6s¹ en comptant les électrons (Z(Xe) = 54).

> [!INDICATION]
> Période = plus grand n ; colonne = groupe de la configuration de valence (d¹⁰s¹ → colonne 11, famille de Cu).

#### Solution
Configuration [Xe] 4f¹⁴ 5d¹⁰ 6s¹ : Z(Au) = 54 + 14 + 10 + 1 :

$$
\boxed{Z(\mathrm{Au}) = 79}
$$

L'or est dans la **période 6** (couche de plus grand n = 6, électron 6s) et dans la **colonne 11** (configuration de valence d¹⁰s¹, groupe du cuivre Cu, argent Ag, or Au).

### Q27
> [!INDICATION]
> La règle de Klechkowski prévoit-elle 6s² 5d⁹ ou 5d¹⁰ 6s¹ ? Pourquoi la sous-couche d pleine est-elle favorisée (exceptions : Cr, Cu, Ag, Au) ?

> [!INDICATION]
> Quel ion obtient-on en perdant l'électron 6s unique ? Sa configuration d¹⁰ est-elle particulièrement stable ?

#### Solution
Non : d'après la règle de Klechkowski (remplissage par n + ℓ croissants), on attendrait [Xe] 4f¹⁴ **6s² 5d⁹**, et non 5d¹⁰ 6s¹. L'or est une **exception** (comme Cu, Ag, Cr) : la promotion d'un électron s vers d est favorisée par la stabilité particulière de la sous-couche **5d pleine** et par les effets relativistes.

Le nombre d'oxydation particulièrement stable est **+I** : l'ion Au⁺ a la configuration [Xe] 4f¹⁴ **5d¹⁰**, sous-couche d pleine, très stable (perte facile de l'électron 6s unique). Le degré +III (5d⁸) est également très stable sous forme complexée (par exemple β₄(AuCl₄⁻) = 10³⁰).

### Q28
> [!INDICATION]
> En CFC, les atomes se touchent selon la diagonale de face : √2 a = 4r, donc a = 2√2 r. Combien d'atomes par maille ?

> [!INDICATION]
> Masse volumique ρ = 4M/(N_A a³) ; comparer à l'eau (1,0) et au plomb (11,3 g·cm⁻³).

#### Solution
Structure CFC : les atomes se touchent suivant la diagonale d'une face, donc √2·a = 4r, soit a = 2√2 r :

$$
a = 2\sqrt{2} \times 144\ \mathrm{pm} = 407\ \mathrm{pm} = 4{,}07{\times}10^{-8}\ \mathrm{cm}
$$

Une maille CFC contient 4 atomes, d'où :

$$
\rho = \frac{4\,M(\mathrm{Au})}{N_A\,a^3}
$$

$$
\rho = \frac{4 \times 197{,}0}{6{,}02{\times}10^{23} \times (4{,}073{\times}10^{-8})^3}
$$

$$
\boxed{\rho(\mathrm{Au}) \approx 19{,}4\ \mathrm{g\cdot cm^{-3}}}
$$

(≈ 19,3 g·cm⁻³ expérimentalement) : l'or est bien un métal **très dense** (à comparer : eau 1,0 ; plomb 11,3 g·cm⁻³).

### Q29
> [!INDICATION]
> Dans le champ octaédrique (6 ligands selon ±x, ±y, ±z), quelles orbitales d pointent vers les ligands (interaction σ, niveau haut e_g*) et lesquelles pointent entre les axes (niveau bas t₂g) ?

#### Solution
Dans le complexe ML₆ octaédrique, les 5 orbitales d du métal se séparent en deux niveaux (figure 1) :

- **f1, f2, f3** = d_xy, d_xz, d_yz : OM **t₂g**, non liantes (leurs lobes pointent entre les axes portant les ligands) ;
- **f4, f5** = d_z², d_x²−y² : OM **e_g** antiliantes (notées e_g*) : leurs lobes pointent directement vers les 6 ligands selon ±x, ±y, ±z.

**Levée de dégénérescence** : le champ de ligands octaédrique crée des interactions σ avec d_x²−y² et d_z², dont l'énergie monte (e_g*) ; d_xy, d_xz, d_yz, pointant entre les ligands, restent à plus basse énergie (t₂g). L'écart Δ_o = E(e_g*) − E(t₂g) est le paramètre du champ octaédrique.

### Q30
> [!INDICATION]
> Retirer les deux ligands selon z : quelles OM à composante z (d_z², d_xz, d_yz) voient leur énergie baisser ? Laquelle concentre toute l'interaction σ dans le plan xy (d_x²−y², la plus haute) ?

#### Solution
En passant de ML₆ octaédrique à ML₄ plan carré (retrait des deux ligands situés le long de l'axe z) :

- **f6, f7, f8** = d_xy, d_xz, d_yz : ces orbitales ne recouvraient les orbitales d'aucun ligand, ni dans l'octaèdre ni dans le plan carré (leurs lobes pointent entre les axes). Elles restent **non liantes, à la même énergie** que f1, f2, f3 ;
- **f9** = d_z² : dans l'octaèdre, ses deux gros lobes selon ±z pointaient vers les ligands de l'axe z (interaction antiliante forte) ; ces ligands retirés, il ne subsiste que le faible recouvrement de son tore, dans le plan xy, avec les quatre ligands restants. L'orbitale est **fortement stabilisée** et devient presque non liante, juste au-dessus de f6, f7, f8 ;
- **f10** = d_x²−y² : ses quatre lobes pointent toujours vers les quatre ligands du plan xy, et l'axe z est dans ses plans nodaux ; le départ des ligands de l'axe z ne supprime aucune interaction. Elle reste **fortement antiliante** et devient la plus haute.

La dégénérescence de f4 et f5 est ainsi levée.

Représentations : **f9 = d_z²** (deux lobes selon ±z et un tore dans le plan xy) ; **f10 = d_x²−y²** (quatre lobes selon ±x et ±y, dirigés vers les ligands).

### Q31
> [!INDICATION]
> AuCl₄⁻ est diamagnétique et Au est au degré +III (d⁸) : dans quelle géométrie les 8 électrons remplissent-ils les 4 OM basses sans laisser de célibataire (f10 vide) ?

#### Solution
AuCl₄⁻ est diamagnétique : tous les électrons sont appariés. L'ion Au³⁺ est d⁸. Dans la géométrie **plan carré**, les 8 électrons remplissent les quatre OM basses f6–f9 (d_xy, d_xz, d_yz, d_z²) et f10 (d_x²−y²) reste vide → configuration diamagnétique. Dans la géométrie octaédrique (t₂g⁶ e_g²) ou tétraédrique (e⁴ t₂⁴), il resterait deux électrons célibataires (paramagnétique).

$$
\boxed{\mathrm{AuCl_4^-}\ \text{est plan carré}}
$$

> [!METHODE]
> Argument diamagnétique/paramagnétique : compter les électrons célibataires attendus dans chaque géométrie (d⁸ plan carré → 0 ; d⁸ octaédrique ou tétraédrique → 2).

#### Compléments de cours — Partie I (problème 2)

**Configuration électronique.** Z déduit de la configuration ; période = plus grand n ; colonne = groupe de la valence (d¹⁰s¹ → 11). Exceptions de Klechkowski (Cr, Cu, Ag, Au) : stabilité de la sous-couche d pleine et effets relativistes.

**Structure CFC.** Compacité maximale ; a = 2√2 r ; 4 atomes par maille ; ρ = Z·M/(N_A·a³) avec Z = 4. Or : a ≈ 407 pm, ρ ≈ 19,3–19,4 g·cm⁻³.

**Théorie du champ cristallin (complexes).** Champ octaédrique : e_g* (d_z², d_x²−y²) au-dessus de t₂g (d_xy, d_xz, d_yz), écart Δ_o. Plan carré (retrait des ligands z) : d_z², d_xz, d_yz baissent, d_x²−y² devient la plus haute. Conséquence : un d⁸ plan carré (Au³⁺, Pt²⁺, Pd²⁺, Ni²⁺) est diamagnétique (f10 vide).

**Partie II — Synthèse du chlorure d'or (III)**

**Rappel de cours** : pile électrochimique, E°_pile = E°(cathode) − E°(anode), constante d'équilibre log K = n·E°_pile/0,06 à 298 K (RT ln 10/F = 0,06 V) ; loi de Nernst et complexes (E°(ML_n/M) = E°(M^n+/M) − (0,06/n) log β_n) ; courbes i–E et surtensions (potentiel mixte) ; principe de Le Chatelier (pression, température, précipitation).

### Q32
> [!INDICATION]
> La réaction la plus favorable couple Au³⁺/Au (E° = 1,50 V) et NO₃⁻/NO (E° = 0,96 V) : écrire l'équation (n = 3 électrons) et calculer E°_pile.

> [!INDICATION]
> En déduire log K = n·E°_pile/0,06 : conclure sur le caractère thermodynamiquement impossible.

#### Solution
L'oxydation de Au par l'acide nitrique la plus favorable met en jeu le couple NO₃⁻/NO (E° = 0,96 V) et Au³⁺/Au (E° = 1,50 V), à n = 3 électrons :

$$
\mathrm{Au + NO_3^- + 4\,H_3O^+ \rightarrow Au^{3+} + NO + 6\,H_2O}
$$

Force électromotrice standard :

$$
E^\circ_{\text{pile}} = E^\circ(\mathrm{NO_3^-/NO}) - E^\circ(\mathrm{Au^{3+}/Au}) = 0{,}96 - 1{,}50
$$

$$
E^\circ_{\text{pile}} = -0{,}54\ \mathrm{V} < 0
$$

La réaction est défavorisée ; sa constante d'équilibre à 298 K :

$$
\log K = \frac{n\,E^\circ_{\text{pile}}}{0{,}06} = \frac{3 \times (-0{,}54)}{0{,}06} = -27
$$

$$
\boxed{K = 10^{-27} \ll 1}
$$

L'or ne peut donc pas être oxydé par l'acide nitrique seul.

### Q33
> [!INDICATION]
> Couple AuCl₄⁻/Au : écrire la demi-équation (3 e⁻) et combiner Nernst avec β₄ = 10³⁰ pour relier E°(AuCl₄⁻/Au) à E°(Au³⁺/Au).

> [!INDICATION]
> Avec HCl (H₃O⁺/H₂, E° = 0) : E°_pile = −0,90 V, puis log K = 3×(−0,90)/0,06 : conclure.

#### Solution
Demi-équation : $\mathrm{AuCl_4^- + 3\,e^- \rightleftharpoons Au + 4\,Cl^-}$. La complexation de Au³⁺ par Cl⁻ (β₄ = 10³⁰ pour Au³⁺ + 4 Cl⁻ ⇌ AuCl₄⁻) abaisse le potentiel. Par combinaison de Nernst :

$$
E^\circ(\mathrm{AuCl_4^-/Au}) = E^\circ(\mathrm{Au^{3+}/Au}) - \frac{0{,}06}{3}\log\beta_4
$$

$$
E^\circ(\mathrm{AuCl_4^-/Au}) = 1{,}50 - \frac{0{,}06}{3} \times 30 = 1{,}50 - 0{,}60
$$

$$
\boxed{E^\circ(\mathrm{AuCl_4^-/Au}) = 0{,}90\ \mathrm{V}}
$$

Oxydation par HCl (couple H₃O⁺/H₂, E° = 0) : $\mathrm{Au + 4\,Cl^- + 3\,H_3O^+ \rightarrow AuCl_4^- + \tfrac{3}{2}\,H_2 + 3\,H_2O}$, à n = 3 :

$$
E^\circ_{\text{pile}} = 0 - 0{,}90 = -0{,}90\ \mathrm{V} < 0
$$

$$
\log K = \frac{3 \times (-0{,}90)}{0{,}06} = -45
$$

$$
\boxed{K = 10^{-45}}
$$

L'or ne peut pas être oxydé par l'acide chlorhydrique seul.

> [!METHODE]
> Un ligand complexant abaisse le potentiel standard du couple M^n+/M de (0,06/n) log β_n : c'est la complexation par Cl⁻ qui rend l'eau régale oxydante.

### Q34
> [!INDICATION]
> Dans l'eau régale, Cl⁻ complexe Au³⁺ (E° passe de 1,50 à 0,90 V) : comparer à E°(NO₃⁻/NO) = 0,96 V et E°(Cl₂/Cl⁻) = 1,36 V.

> [!INDICATION]
> Écrire l'équation bilan de l'oxydation de Au par NO₃⁻ en milieu chlorhydrique (n = 3) et conclure qualitativement (E°_pile > 0).

#### Solution
Dans l'eau régale (mélange HCl + HNO₃), les ions Cl⁻ **complexent** Au³⁺ en AuCl₄⁻, ce qui abaisse le potentiel du couple Au(III)/Au de 1,50 V à **0,90 V**, valeur inférieure à E°(NO₃⁻/NO) = 0,96 V (et à E°(Cl₂/Cl⁻) = 1,36 V pour le dichlore formé dans le mélange) : l'oxydation de l'or devient thermodynamiquement possible :

$$
E^\circ_{\text{pile}} = 0{,}96 - 0{,}90 = +0{,}06\ \mathrm{V} > 0
$$

$$
K = 10^{3}
$$

Équation de réaction :

$$
\mathrm{Au + NO_3^- + 4\,H_3O^+ + 4\,Cl^- \rightarrow AuCl_4^- + NO + 6\,H_2O}
$$

### Q35
> [!INDICATION]
> Tracer les branches i–E : anodique (oxydation de Au, E° = 0,90 V en présence de Cl⁻) et cathodiques (H₃O⁺/H₂ sur Au avec η = −0,31 V ; NO₃⁻/NO sur Au avec η = −0,02 V).

> [!INDICATION]
> Le potentiel mixte est l'intersection de la branche anodique de Au avec la branche cathodique la moins déplacée (NO₃⁻) : le courant est-il nul (blocage) ou non ?

#### Solution
On trace les courbes courant-potentiel sur électrode d'or :

- branche **anodique** d'oxydation de Au en présence de Cl⁻ (couple AuCl₄⁻/Au, E° = 0,90 V) ;
- branche **cathodique** de réduction de NO₃⁻ en NO sur Au, avec surtension η = −0,02 V (courbe peu déplacée, E ≈ 0,94 V) ;
- branche **cathodique** de réduction de H₃O⁺ en H₂ sur Au, avec surtension η = −0,31 V (courbe fortement déplacée vers les potentiels négatifs : dégagement de H₂ **bloqué** sur l'or).

Le potentiel mixte est l'intersection de la branche anodique de l'or avec la branche cathodique de NO₃⁻/NO (peu déplacée) : le courant d'échange correspondant est non nul. **L'oxydation de l'or par l'eau régale ne présente donc pas de blocage cinétique** (la réduction de H₃O⁺ est bloquée sur Au, mais elle n'est pas nécessaire ; c'est la réduction de NO₃⁻ qui assure le courant cathodique).

> [!PIEGE]
> Ne pas conclure au blocage parce que H₂ est bloqué sur Au : c'est la surtension de la réduction de NO₃⁻ (−0,02 V, faible) qui compte pour le potentiel mixte en eau régale.

### Q36
> [!INDICATION]
> L'énoncé donne la formule AuCl_x(HO)_y⁻ avec x + y = 4 : les quatre ligands (Cl⁻ ou HO⁻) sont anioniques et l'or est au degré +III, donc la charge vaut toujours −1. Énumérer les 5 complexes par remplacement progressif de Cl⁻ par HO⁻ (A = x = 4).

> [!INDICATION]
> Quand le pH augmente, [HO⁻] augmente : les ligands Cl⁻ sont remplacés un à un par HO⁻. AuCl₄⁻ prédomine donc à bas pH — lire l'intervalle sur la figure 2.

#### Solution
Les complexes s'écrivent $\mathrm{AuCl_x(HO)_y^-}$ avec x + y = 4 : l'or, au nombre d'oxydation +III, est entouré de quatre ligands anioniques (chlorure ou hydroxyde), si bien que la charge vaut **toujours −1**. Quand le pH augmente, la concentration en ions hydroxyde augmente et les ligands chlorure sont remplacés un à un par des ligands hydroxyde :

$$
\mathrm{AuCl_4^- + HO^- \rightleftharpoons AuCl_3(HO)^- + Cl^-}
$$

Dans l'ordre des pH croissants (y croissant, figure 2) :

- **A** = $\mathrm{AuCl_4^-}$ ;
- **B** = $\mathrm{AuCl_3(HO)^-}$ ;
- **C** = $\mathrm{AuCl_2(HO)_2^-}$ ;
- **D** = $\mathrm{AuCl(HO)_3^-}$ ;
- **E** = $\mathrm{Au(HO)_4^-}$.

Sur la figure 2, la courbe A (AuCl₄⁻) reste à près de 100 % jusque vers pH 4, puis décroît et croise la courbe B vers pH 5 : **AuCl₄⁻ prédomine pour un pH inférieur à 5 environ** (et est pratiquement seul, > 95 %, pour pH < 4), condition largement remplie en milieu chlorhydrique concentré.

**II.2 — Synthèse industrielle**

### Q37
> [!INDICATION]
> Δ_rH° = −115 kJ·mol⁻¹ < 0 et Δ_n(gaz) = −1/2 : la haute température seule défavorise l'équilibre (Δ_rG° = Δ_rH° − TΔ_rS°). Quel rôle joue le fait qu'à 250 °C, AuCl₃ soit gazeux et entraîné hors du réacteur ?

#### Solution
Bilan de la synthèse : $\mathrm{Au(s) + \tfrac{3}{2}\,Cl_2(g) \rightarrow AuCl_3(g)}$, avec Δ_rH° = Δ_fH°(AuCl₃(g)) = **−115 kJ·mol⁻¹ < 0** : la réaction est exothermique et, comme Δ_n(gaz) = 1 − 3/2 = −1/2 < 0 (Δ_rS° < 0), élever la température défavorise l'équilibre (Δ_rG° = Δ_rH° − TΔ_rS°). Le choix de **250 °C** se justifie autrement : à cette température, AuCl₃ est **gazeux** et est entraîné hors du réacteur par le courant de dichlore, ce qui déplace l'équilibre vers la droite (Le Chatelier) et permet une conversion poussée ; 250 °C assure aussi une cinétique rapide, tout en restant en dessous de la température de décomposition de AuCl₃ (qui se décomposerait en AuCl + Cl₂).

### Q38
> [!INDICATION]
> Δ_n(gaz) = 1 − 3/2 = −1/2 < 0 : quel est l'effet d'une augmentation de pression sur l'équilibre (Le Chatelier) ?

#### Solution
La réaction consomme du gaz : Δ_n(gaz) = 1 − 3/2 = **−1/2 < 0**. D'après la loi de Le Chatelier, **augmenter la pression déplace l'équilibre dans le sens d'une diminution du nombre de moles de gaz**, c'est-à-dire vers la formation de AuCl₃. Une pression élevée de Cl₂ (10 bar, en excès) décale donc l'équilibre dans le sens direct et rend la conversion de l'or **quantitative** ; elle augmente aussi la vitesse (concentration élevée en Cl₂).

### Q39
> [!INDICATION]
> n(Au) = 100/197,0 ; masse théorique de AuCl₃ avec M = 303,5 g·mol⁻¹ ; rendement R = m_obtenue/m_th.

#### Solution
Quantité d'or : n(Au) = 100/197,0 = 0,5076 mol. Masse théorique de AuCl₃ (M = 197,0 + 3×35,5 = 303,5 g·mol⁻¹) :

$$
m_{\text{th}} = 0{,}5076 \times 303{,}5 = 154{,}1\ \mathrm{g}
$$

Rendement :

$$
\boxed{R = \frac{121}{154{,}1} \approx 0{,}785 \ \text{soit}\ 78{,}5\ \% \approx 79\ \%}
$$

Commentaire : le rendement est inférieur à 100 % (pertes mécaniques lors du dépôt de AuCl₃ dans le tube et le réservoir réfrigéré, conversion non rigoureusement totale malgré la pression et l'entraînement gazeux), mais reste convenable à l'échelle industrielle.

#### Compléments de cours — Partie II (problème 2)

**Electrochimie en solution aqueuse.** E°_pile = E°(cathode) − E°(anode) ; à 298 K, log K = n·E°_pile/0,06. Complexation : E°(ML_n/M) = E°(M^n+/M) − (0,06/n)·log β_n (ici E°(AuCl₄⁻/Au) = 1,50 − 0,02×30 = 0,90 V). Eau régale : la complexation par Cl⁻ abaisse le potentiel de Au(III)/Au sous celui de NO₃⁻/NO (0,96 V) → oxydation possible (K = 10³). Surtensions : H₂ bloqué sur Au (η = −0,31 V) mais NO₃⁻ peu bloqué (η = −0,02 V) → pas de blocage cinétique.

**Thermochimie industrielle.** Δ_rH° < 0 et Δ_n(gaz) < 0 : la température défavorise l'équilibre mais assure la cinétique et la vaporisation du produit (entraîné, Le Chatelier) ; la pression élevée favorise le sens qui consomme du gaz (Δ_n(gaz) = −1/2). Rendement = masse obtenue / masse théorique.

## Partie III — Applications du chlorure d'or (III)

**Rappel de cours** : catalyse par acide de Lewis (AuCl₃ active la triple liaison C≡C envers l'attaque d'un nucléophile) ; benzannulation d'Asao-Yamamoto (un ortho-alcynylbenzaldéhyde et un alcyne donnent une cétone naphtalénique, via un ion benzopyrylium, une cycloaddition [4+2] puis sa rétro) ; déauration sans changement du degré d'oxydation de l'or ; cinétique formelle (loi de vitesse v = k[A]^p[B]^q, méthode des vitesses initiales, pseudo-ordre en présence d'un réactif en excès, loi d'Arrhenius ln k = ln A − E_a/RT).

### Q40
> [!INDICATION]
> Repérer les deux réactifs qui entrent dans le cycle (l'ortho-alcynylbenzaldéhyde à l'étape (1), l'alcyne R¹–C≡C–R² à l'étape (3)) et le produit libéré à l'étape (5). Le catalyseur AuCl₃ n'apparaît pas dans le bilan.

#### Solution
Le cycle catalytique décrit une **benzannulation** (Asao-Yamamoto) : un ortho-alcynylbenzaldéhyde (benzaldéhyde portant un groupe –C≡C–R en ortho) et un alcyne R¹–C≡C–R² donnent, sous catalyse par AuCl₃, une **cétone naphtalénique**. Tous les atomes des réactifs se retrouvent dans le produit (addition, sans sous-produit ni eau) :

$$
\boxed{\mathrm{R{-}C{\equiv}C{-}C_6H_4{-}CHO + R^1{-}C{\equiv}C{-}R^2 \xrightarrow{AuCl_3\ (cat.)} C_{10}H_5(R^1)(R^2){-}CO{-}R}}
$$

Le produit est un naphtalène qui porte le groupe acyle –CO–R, R¹ et R² ; l'hydrogène de l'ancien groupe aldéhyde se retrouve sur le noyau.

### Q41
> [!INDICATION]
> Étape (2) : AuCl₃ (acide de Lewis) a coordonné la triple liaison ortho à l'étape (1) et l'a rendue électrophile. Le nucléophile est **intramoléculaire** : c'est l'oxygène du groupe aldéhyde. Écrire les flèches (doublet de O vers l'alcyne, π de l'alcyne vers Au).

#### Solution
À l'issue de l'étape (1), la triple liaison (ortho du benzaldéhyde) est coordonnée à AuCl₃, acide de Lewis : appauvrie en électrons, elle est devenue électrophile. L'étape (2) est une **addition nucléophile intramoléculaire** de l'oxygène du groupe aldéhyde sur cet alcyne activé (cyclisation 6-endo-dig). On note C(α) le carbone de la triple liaison lié au cycle benzénique et C(β) celui qui porte R. Deux flèches courbes :

- la première part d'un doublet non liant de l'oxygène du carbonyle et pointe vers C(β) : la liaison O–C(β) se forme et ferme un cycle à six atomes ;
- la seconde part du doublet π de la triple liaison coordonné à l'or et pointe vers l'or : la liaison σ C(α)–Au se forme.

On obtient l'**ion benzopyrylium** (cycle à six atomes contenant l'oxygène, aromatique) : l'oxygène, engagé dans trois liaisons, porte une charge formelle positive, et l'or, lié à C(α), une charge formelle négative ; l'espèce reste globalement neutre.

### Q42
> [!INDICATION]
> À l'étape (3), l'ion benzopyrylium (oxadiène, 4 e⁻ π) et l'alcyne (diénophile) font une cycloaddition [4+2] : il se forme un adduit ponté oxabicyclique. Que devient ce pont à l'étape (4) ?

#### Solution
À l'**étape (3)**, l'alcyne R¹–C≡C–R² (diénophile) s'additionne sur l'ion benzopyrylium (oxadiène, quatre électrons π) : cette cycloaddition **[4+2] de type Diels-Alder** forme un adduit ponté oxabicyclique portant R¹ et R².

L'**étape (4)** est le processus inverse : l'adduit ponté se fragmente par une **rétro-cycloaddition [4+2]**, le pont oxygéné s'ouvrant tandis que le carbocycle à six atomes s'aromatise en noyau naphtalénique. L'étape (4) s'apparente donc à une **rétro-Diels-Alder**.

### Q43
> [!INDICATION]
> Étape (5) : l'intermédiaire aryl-or issu de l'étape (4) libère AuCl₃ de façon concertée (la liaison C–Au se rompt, l'oxocarbénium redevient carbonyle, le naphtalène s'aromatise). Une élimination réductrice suppose une réduction du métal : le NO de Au change-t-il ici ?

#### Solution
L'intermédiaire issu de l'étape (4) est un aryl-or : le noyau naphtalénique en formation porte encore la liaison C(α)–Au et un oxocarbénium. L'étape (5) en est l'effondrement **concerté** : la liaison C(α)–Au se rompt en formant la double liaison qui achève l'aromatisation du naphtalène, la dernière liaison C–O se défait et l'oxygène redevient le carbonyle de la cétone –CO–R ; AuCl₃ est libéré. L'aromatisation du naphtalène est la force motrice.

Ce n'est **pas** une élimination réductrice : dans une élimination réductrice, le métal est **réduit** (ici Au passerait de +III à +I) avec formation d'une liaison C–C (ou C–H) entre deux ligands qui quittent le métal. Or un seul ligand (C(α)) quitte l'or, en emportant le doublet de la liaison C–Au, et AuCl₃ est régénéré tel quel : le nombre d'oxydation de l'or reste **+III**.

> [!PIEGE]
> « Élimination réductrice » exige une diminution du nombre d'oxydation du métal : vérifier toujours le NO du métal avant et après l'étape.

### Q44
> [!INDICATION]
> Diagramme de prédominance du couple HCOOH/HCOO⁻ (pKa = 3,8) : à pH = 2,7 < pKa, quelle espèce domine ?

#### Solution
pKa(HCOOH/HCOO⁻) = 3,8 et pH = 2,7 < pKa :

```text
        HCOOH  |  HCOO⁻
   0 ─────────●───────── 14
            pH = 3,8
```

L'espèce prédominante est **HCOOH** (fraction ≈ 1/(1+10^(2,7−3,8)) ≈ 93 %).

### Q45
> [!INDICATION]
> λ₀ est choisie là où seule AuCl₄⁻ absorbe et où sa bande est maximale (≈ 310 nm, lecture de la figure 3) ; les courbes (a) et (b) sont deux spectres à deux instants : lequel correspond au début (absorbance maximale) ?

#### Solution
λ₀ est choisie au **maximum d'absorption de AuCl₄⁻**, situé vers **310 nm** sur la figure 3, où seul AuCl₄⁻ absorbe (HCOOH n'absorbe pas dans cette région) et où la variation d'absorbance au cours du temps est la plus grande (mesures les plus précises). Comme la réaction consomme AuCl₄⁻, l'absorbance à λ₀ diminue au cours du temps : la courbe la plus haute est celle de l'instant initial.

$$
\boxed{\lambda_0 \approx 310\ \mathrm{nm}}
$$

$$
\boxed{\text{(a)} : t_0 = 0 \text{ (absorbance maximale)}}
$$

$$
\boxed{\text{(b)} : t = 120\ \text{min (absorbance la plus faible)}}
$$

### Q46
> [!INDICATION]
> Loi de Beer–Lambert à λ₀ (une seule espèce absorbante) : A = ε·l·[AuCl₄⁻] → [AuCl₄⁻](t) = A(t)/(ε·l).

> [!INDICATION]
> v = −(1/2)·d[AuCl₄⁻]/dt (nombre stœchiométrique 2) : la vitesse initiale v₀ se lit sur la pente de la tangente à l'origine de A(t).

#### Solution
À λ₀, seule AuCl₄⁻ absorbe : loi de Beer–Lambert A = ε·l·[AuCl₄⁻], d'où [AuCl₄⁻](t) = A(t)/(ε·l). Le nombre stœchiométrique de AuCl₄⁻ valant 2 dans l'équation de la réaction, la vitesse de réaction s'écrit v = −(1/2)·d[AuCl₄⁻]/dt = −(1/(2ε·l))·dA/dt. La **vitesse initiale v₀** se déduit donc de la pente de la tangente à l'origine de la courbe A(t) :

$$
\boxed{v_0 = -\frac{1}{2\,\varepsilon\,l}\left(\frac{dA}{dt}\right)_{t=0}}
$$

### Q47
> [!INDICATION]
> En séries B et C, HCOOH est en large excès devant AuCl₄⁻ : sa concentration est quasi constante → définir k_obs = k[HCOOH]₀^q (pseudo-ordre).

#### Solution
Dans les séries B et C, l'acide méthanoïque est en **large excès** devant AuCl₄⁻ (série B : [HCOOH]₀ = 5×10⁻³–2×10⁻² M ≫ [AuCl₄⁻]₀ = 5×10⁻⁵ M ; série C : 1,5×10⁻³ M ≫ 1,5×10⁻⁴ M). Sa concentration reste quasi constante au cours du temps : on pose une **constante de vitesse observée** (pseudo-ordre) :

$$
\boxed{k_{\mathrm{obs}} = k\,[\mathrm{HCOOH}]_0^{\,q}}
$$

de sorte que v = k_obs [AuCl₄⁻]^p. Cela permet de déterminer q (série B, à T fixée) puis la dépendance en température de k_obs (série C, loi d'Arrhenius).

> [!METHODE]
> Réactif en large excès = concentration constante = pseudo-ordre ; on regroupe k·[excès]^q dans k_obs.

### Q48
> [!INDICATION]
> Série A : [HCOOH]₀ fixé, [AuCl₄⁻]₀ variable. log v₀ = log k′ + p·log[AuCl₄⁻]₀ : la pente du graphe donne quel ordre ?

#### Solution
Série A : [HCOOH]₀ fixé (5,0×10⁻³ M), [AuCl₄⁻]₀ variable. Avec v₀ = k[AuCl₄⁻]₀^p[HCOOH]₀^q = k′[AuCl₄⁻]₀^p :

$$
\log v_0 = \log k' + p\,\log[\mathrm{AuCl_4^-}]_0
$$

La pente du graphe log v₀ = f(log[AuCl₄⁻]₀) est le **p** cherché : pente = 0,99 (R² = 0,997), donc :

$$
\boxed{p = 1}
$$

(ordre 1 par rapport à AuCl₄⁻).

### Q49
> [!INDICATION]
> Série B : ln k_obs = ln k + q·ln[HCOOH]₀ : la pente du graphe (0,51) donne quel ordre q ?

> [!INDICATION]
> Un ordre partiel non entier (1/2) est-il compatible avec un acte élémentaire (molécularité entière) ?

#### Solution
Série B : [AuCl₄⁻]₀ fixé, [HCOOH]₀ variable. Avec k_obs = k[HCOOH]₀^q (et p = 1) :

$$
\ln k_{\mathrm{obs}} = \ln k + q\,\ln[\mathrm{HCOOH}]_0
$$

La pente du graphe ln k_obs = f(ln[HCOOH]₀) vaut 0,51 (R² = 0,999), donc :

$$
\boxed{q = 0{,}5}
$$

La loi de vitesse est $v = k\,[\mathrm{AuCl_4^-}]\,[\mathrm{HCOOH}]^{1/2}$. Un ordre partiel **non entier** (1/2) est impossible pour un acte élémentaire (où les ordres sont des entiers égaux à la molécularité) : la réaction **n'est pas un acte élémentaire**, c'est un mécanisme en plusieurs étapes.

### Q50
> [!INDICATION]
> Série C : loi d'Arrhenius ln k_obs = cste − (E_a/R)·(1/T) : la pente (−4,44×10³ K) donne E_a = R×4,44×10³ ; l'ordonnée à l'origine (11,8) donne A = e^11,8.

#### Solution
Série C : [HCOOH]₀ fixé, température variable, d'où k_obs = k(T)[HCOOH]₀^q et, par la loi d'Arrhenius k = A·exp(−E_a/RT) :

$$
\ln k_{\mathrm{obs}} = \ln\!\left(A\,[\mathrm{HCOOH}]_0^{\,q}\right) - \frac{E_a}{R}\cdot\frac{1}{T}
$$

Le graphe ln k_obs = f(1/T) a pour pente −E_a/R = −4,44×10³ K et pour ordonnée à l'origine 11,8 (R² = 0,996). On en tire les deux grandeurs caractéristiques : l'**énergie d'activation** E_a et le **facteur pré-exponentiel** A.

$$
E_a = 4{,}44{\times}10^{3} \times 8{,}31
$$

$$
\boxed{E_a \approx 36{,}9\ \mathrm{kJ\cdot mol^{-1}} \approx 37\ \mathrm{kJ\cdot mol^{-1}}}
$$

Le temps étant exprimé en minutes et p = 1, k_obs est en min⁻¹. L'ordonnée à l'origine donne le facteur pré-exponentiel de k_obs :

$$
\boxed{A\,[\mathrm{HCOOH}]_0^{\,q} = e^{11{,}8} \approx 1{,}3{\times}10^{5}\ \mathrm{min^{-1}}}
$$

On en déduit celui de k, avec q = 1/2 et [HCOOH]₀ = 1,5×10⁻³ mol·L⁻¹ :

$$
A = \frac{1{,}3{\times}10^{5}}{(1{,}5{\times}10^{-3})^{1/2}}
$$

$$
\boxed{A \approx 3{,}4{\times}10^{6}\ \mathrm{L^{1/2}\cdot mol^{-1/2}\cdot min^{-1}}}
$$

> [!METHODE]
> Détermination graphique des ordres : pente de log v₀ (ou ln k_obs) en fonction de log (ou ln) de la concentration du réactif non fixé. Arrhenius : pente de ln k_obs = f(1/T) = −E_a/R, ordonnée à l'origine = ln A (+ q ln[HCOOH]₀).

#### Compléments de cours — Partie III (problème 2)

**Catalyse par Au(III) (benzannulation d'Asao-Yamamoto, 2002).** AuCl₃, acide de Lewis, coordonne et active la triple liaison ortho d'un alcynylbenzaldéhyde ; l'oxygène du carbonyle s'y additionne (formation de l'ion benzopyrylium, étape 2), qui subit une cycloaddition [4+2] avec un alcyne (étape 3) puis une rétro-[4+2] (étape 4, aromatisation en naphtalène), avant déauration (étape 5) → cétone naphtalénique. Le NO de l'or reste +III : pas d'élimination réductrice.

**Cinétique formelle de la réduction de AuCl₄⁻ par HCOOH.** v = k[AuCl₄⁻]^p[HCOOH]^q ; méthode des vitesses initiales (pentes des log) ; pseudo-ordre k_obs = k[HCOOH]₀^q quand HCOOH est en excès ; résultats : p = 1, q = 1/2 (mécanisme non élémentaire), E_a ≈ 37 kJ·mol⁻¹, A ≈ 1,3×10⁵ s⁻¹. Suivi spectrophotométrique à λ₀ (Beer–Lambert, une seule espèce absorbante) : v₀ = pente initiale de A(t) × (−1/(εl)).

## Bilan

**Méthodes à retenir** :

- Chimie organique : mécanismes aux flèches courbes (octet, charges conservées) ; RMN ¹H (règle n+1, déplacements, échange D₂O) et IR (bandes du tableau) ; réactif de Grignard (formation, dosage au I₂, réactions acide-base avec dégagement d'alcane, couplage de Wurtz à éviter) ; silicium électrophile (Si^δ+–Cl^δ−) et désilylation par F⁻ via Si hypervalent (liaison Si–F, force motrice) ; mésylation = activation en bon groupe partant ; stéréochimie (CIP, chiralité axiale des allènes, racémique 50/50, diastéréoisomérie) ; équilibre acide-base (K = 10^ΔpKa) déplacé par précipitation (Le Chatelier, solubilités) ; mécanisme de Chauvin de la métathèse (métallacyclobutanes, RCM).
- Chimie de l'or : Z = 79, période 6, colonne 11, exception 5d¹⁰ 6s¹, NO +I stable (d¹⁰) ; CFC (a = 2√2 r, ρ ≈ 19,4 g·cm⁻³) ; OM des complexes (t₂g/e_g, plan carré d⁸ diamagnétique) ; électrochimie (E°(AuCl₄⁻/Au) = E°(Au³⁺/Au) − (0,06/3)log β₄ = 0,90 V ; log K = nE°/0,06 ; eau régale, surtensions, potentiel mixte) ; thermochimie (Le Chatelier pression/température, rendement) ; cinétique formelle (v = k[AuCl₄⁻][HCOOH]^½, k_obs, Arrhenius E_a ≈ 37 kJ·mol⁻¹).

**Pré-requis à revoir** : mécanismes réactionnels organiques et spectroscopies, pKa et équilibres acide-base, organomagnésiens, stéréochimie ; configuration électronique et CFC, champ cristallin, électrochimie (Nernst, E°, K, surtensions), thermochimie de Le Chatelier, cinétique formelle (ordres, Arrhenius, Beer–Lambert).

**Questions classiques transposables** : Q5–Q6 (spectres d'un alcool propargylique), Q8–Q10 (Grignard + silylation), Q13–Q14 (allène chiral, addition diastéréosélective), Q15–Q16 (pKa + précipitation), Q28 (masse volumique d'un CFC), Q29–Q31 (OM des complexes, d⁸ plan carré), Q32–Q35 (E°, K, complexation, eau régale, surtensions), Q37–Q39 (Le Chatelier industriel, rendement), Q48–Q50 (ordres par pentes de log, Arrhenius).

**Limites** : les schémas réactionnels du problème 1, les structures des espèces 1–22 et les figures 1 à 4 du problème 2 ont été lus directement sur le sujet ; les réponses (conditions opératoires, mécanismes, formules et lectures graphiques de λ₀ et de l'intervalle de pH de Q36) sont donc fermes. Seuls les descripteurs stéréochimiques fins (Q4) reposent sur l'orientation des liaisons telles qu'elles sont dessinées sur le sujet.
