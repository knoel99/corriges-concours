# CCINP PC — Chimie 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Opus 5.5 | max · standard | 19/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f23b9c5e0c7b95381489f6f8356af780848a9978#diff-a777a04f9f37f556a64493f46c4c5d3b7f317bce6292fbd793a89f86744dbb5b) |

## Présentation du sujet

Épreuve spécifique — filière PC du concours CCINP, session 2021 (PC3C), durée 4 h, calculatrices autorisées. Le sujet comporte **deux problèmes indépendants**, chaque problème étant constitué de parties indépendantes, avec des données en fin de chaque problème :

- **Problème 1 (Q1 à Q25)** : synthèse asymétrique de la (–)-swainsonine à partir de la (–)-érythronolactone (chimie organique) : groupes fonctionnels et mécanismes, spectres RMN ¹H et IR du prop-2-yn-1-ol, synthèse du 3-triméthylsilylprop-2-yn-1-ol (réactif de Grignard, silylation), stéréochimie (descripteurs R/S, chiralité axiale des allènes, stéréoisomérie de l'addition sur la sulfinimine), acidité et pKa (méthanolate de potassium), puis accès à la (–)-swainsonine (désilylation, mésylation, cyclisation, N-allylation, métathèse des alcènes au carbène de Grubbs I).
- **Problème 2 (Q26 à Q50)** : le chlorure d'or (III) : structure électronique et place de Au dans la classification, structure cubique faces centrées et masse volumique, diagramme d'orbitales moléculaires des complexes ML₆/ML₄, thermochimie et électrochimie (oxydation de l'or par l'eau régale, potentiels standard, constantes d'équilibre, surtensions), puis cinétique formelle de la réduction de AuCl₄⁻ par l'acide méthanoïque (ordres partiels, constante de vitesse, loi d'Arrhenius).

## Problème 1 — Synthèse asymétrique de la (–)-swainsonine

Deux parties indépendantes. Notations simplifiées autorisées pour les mécanismes.

**Partie I — Synthèse de l'intermédiaire I**

**I.1 — Synthèse de la N-tert-butylsulfinylimine 5**

### Q1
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

### Q3
#### Solution
La transformation 3 → 4 convertit le groupe ester –CO₂Me en groupe aldéhyde –CHO : c'est une **réduction ménagée d'un ester en aldéhyde**. On utilise **un seul équivalent d'hydrure de diisobutylaluminium (DIBAL-H)**, dans un solvant apolaire anhydre (toluène ou dichlorométhane), **à basse température (−78 °C)** et sous atmosphère inerte, puis on hydrolyse le milieu à froid. À cette température, l'intermédiaire d'addition de l'hydrure est stable jusqu'à l'hydrolyse, ce qui évite la réduction jusqu'à l'alcool primaire. LiAlH₄ ne conviendrait pas : il réduirait l'ester en alcool primaire.

### Q4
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

**I.2 — Synthèse du 3-triméthylsilylprop-2-yn-1-ol 10**

### Q5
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

### Q6
#### Solution
Sur le spectre, les bandes A et B sont toutes deux voisines de 3 300 cm⁻¹ et la bande C est voisine de 2 100 cm⁻¹. D'après le tableau de données IR :

- **A (bande large et intense, vers 3 350 cm⁻¹)** : vibration d'élongation **ν(O–H)** de l'alcool, élargie par les liaisons hydrogène (3 200–3 650 cm⁻¹) ;
- **B (bande fine et intense, vers 3 290 cm⁻¹, qui émerge de la bande large)** : vibration d'élongation **ν(C–H) de l'alcyne terminal** ≡C–H (3 250–3 300 cm⁻¹) ;
- **C (bande fine et faible, vers 2 120 cm⁻¹)** : vibration d'élongation **ν(C≡C)** de la triple liaison (2 000–2 260 cm⁻¹).

Les deux petites bandes vers 2 900 cm⁻¹, que l'énoncé ne repère pas, sont celles des liaisons C–H du groupe CH₂ (2 840–2 960 cm⁻¹).

### Q7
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

### Q9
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

### Q11
#### Solution
- **Extraction au diéthyléther** : le produit 10, peu soluble dans l'eau et très soluble dans l'éther, passe de la phase aqueuse (contenant H₂SO₄, les sels de magnésium et les produits minéraux) vers la phase éthérée ; les deux extractions de 400 mL épuisent la phase aqueuse.
- **Lavages à l'eau** : éliminent l'acide sulfurique résiduel et les sels minéraux dissous dans la phase organique.
- **Lavage à la saumure (NaCl saturé)** : diminue la solubilité des composés organiques dans l'eau (relargage), ce qui facilite la séparation des phases et casse les émulsions ; c'est aussi un pré-séchage.
- **Séchage sur MgSO₄ anhydre** : piège les dernières traces d'eau ; la concentration à l'évaporateur rotatif élimine l'éther, puis la distillation sous vide purifie 10.

**I.3 — Obtention de l'intermédiaire I**

### Q12
#### Solution
Dans 11, TMS–C≡C–CH₂–OMOM, l'alcyne ne porte plus d'hydrogène acétylénique. La base conjuguée obtenue en arrachant un H du carbone 1 est un carbanion **stabilisé par mésomérie** : la charge négative se délocalise sur la triple liaison (forme propargylique et forme allénique).

$$
\mathrm{TMS{-}C{\equiv}C{-}\overset{\ominus}{C}H{-}OMOM \;\longleftrightarrow\; TMS{-}\overset{\ominus}{C}{=}C{=}CH{-}OMOM}
$$

S'y ajoute l'effet inductif attracteur de l'atome d'oxygène lié à ce carbone. Les autres atomes d'hydrogène de 11 (groupes CH₃ du TMS, groupes O–CH₂–O et O–CH₃ du MOM) donneraient des carbanions sans délocalisation, comparables à celui d'un alcane (pKa de l'ordre de 50). Les H du carbone 1 sont donc les plus acides, et le sec-butyllithium, base très forte, les arrache quantitativement. La forme allénique annonce la structure des allénylzincs 12a et 12b.

### Q13
#### Solution
L'allénylzinc 12a est l'**allène** $\mathrm{(TMS)(BrZn)C{=}C{=}CH(OMOM)}$. Les deux liaisons π cumulées sont dans des plans perpendiculaires : le plan qui contient TMS et ZnBr est perpendiculaire au plan qui contient H et OMOM. Chaque carbone terminal porte deux substituants différents : la molécule n'a ni plan ni centre de symétrie et n'est pas superposable à son image dans un miroir. Elle est **chirale** (chiralité axiale, sans atome de carbone asymétrique) ; 12b est son énantiomère.

Deux énantiomères ont des pouvoirs rotatoires spécifiques opposés. D'après la loi de Biot, le pouvoir rotatoire du mélange est proportionnel à la différence de leurs concentrations : il n'est nul que si elles sont égales. Le mélange est donc **racémique** :

$$
\boxed{x_{12a} = x_{12b} = 50\,\%}
$$

C'est le résultat attendu, puisque 12a et 12b sont formés à partir de l'espèce 11, achirale, sans induction asymétrique.

### Q14
#### Solution
L'addition de l'allénylzinc sur la liaison C=N de 5, suivie de l'hydrolyse, crée **deux nouveaux atomes de carbone asymétriques** : le carbone lié à l'azote (ancien carbone de l'imine) et le carbone qui porte le groupe OMOM (ancien carbone terminal de l'allène). Les trois centres stéréogènes apportés par 5, énantiopure, gardent leur configuration : les deux carbones qui portent OBn et l'atome de soufre.

Il y a donc 2² = 4 stéréoisomères possibles, dont I. La réaction forme :

$$
\boxed{3 \text{ autres stéréoisomères}}
$$

L'énoncé les représente avec deux liaisons de configuration non précisée. Ces quatre stéréoisomères ont la même configuration pour les trois centres hérités de 5 et diffèrent par un ou deux des nouveaux centres, jamais par tous leurs centres stéréogènes : aucun n'est l'image d'un autre dans un miroir. Ils sont donc tous **diastéréoisomères** entre eux, et en particulier diastéréoisomères de I. Des diastéréoisomères se forment en quantités inégales, d'où le caractère majoritaire de I.

**Partie II — Accès à la (–)-swainsonine**

### Q15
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

### Q17
#### Solution
La transformation 13 → 14 convertit l'alcyne terminal –C≡C–H en alcène –CH=CH₂ : c'est une **hydrogénation ménagée** de la triple liaison. On utilise du **dihydrogène H₂** (pression voisine de 1 bar, un seul équivalent consommé) en présence d'un **catalyseur au palladium désactivé**, le palladium de Lindlar (palladium déposé sur carbonate de calcium, empoisonné par des sels de plomb et de la quinoléine), à température ambiante, dans un solvant comme l'acétate d'éthyle ou le méthanol. Le catalyseur empoisonné arrête la réduction au stade de l'alcène et laisse intacts les éthers benzyliques, qu'une hydrogénation sur palladium actif couperait (Q24).

### Q18
#### Solution
La transformation 14 → 15 coupe l'éther silylé R–CH₂–O–Si(tBu)Me₂ (groupe TBS) et libère l'alcool primaire R–CH₂–OH. Mécanisme d'addition-élimination sur le silicium :

1. **Addition** : l'ion fluorure, nucléophile, attaque l'atome de silicium, électrophile (liaison Si–O polarisée). Le silicium, élément de la troisième période, peut s'entourer de cinq liaisons : on obtient un intermédiaire **pentacoordiné (silicium hypervalent)**, chargé négativement.

$$
\mathrm{R{-}CH_2{-}O{-}Si(tBu)Me_2 + F^- \rightarrow [R{-}CH_2{-}O{-}Si(F)(tBu)Me_2]^-}
$$

2. **Élimination** : le doublet de la liaison Si–O se rabat sur l'oxygène et l'ion alcoolate est expulsé.

$$
\mathrm{[R{-}CH_2{-}O{-}Si(F)(tBu)Me_2]^- \rightarrow R{-}CH_2{-}O^- + F{-}Si(tBu)Me_2}
$$

3. **Protonation** de l'alcoolate par l'eau du milieu : on obtient l'alcool 15.

$$
\mathrm{R{-}CH_2{-}O^- + H_2O \rightarrow R{-}CH_2{-}OH + HO^-}
$$

La force motrice est la formation de la liaison **Si–F très forte** (≈ 565 kJ·mol⁻¹, contre ≈ 450 kJ·mol⁻¹ pour Si–O).

### Q19
#### Solution
Le chlorure de mésyle transforme l'alcool primaire de 15 en **mésylate** (méthanesulfonate) ; la triéthylamine capte le chlorure d'hydrogène formé.

$$
\mathrm{R{-}CH_2{-}OH + CH_3SO_2Cl + Et_3N \rightarrow R{-}CH_2{-}O{-}SO_2CH_3 + Et_3NH^+Cl^-}
$$

Seule la liaison O–H de l'alcool est rompue : aucun centre stéréogène n'est touché. La représentation spatiale de **16** est celle de 15, où le groupe HO– est remplacé par le groupe CH₃SO₂–O–, noté MsO–.

```text
                                  tBu
                                   ▲
              BnO           HN ─── S ═ O
               ▲             ┆
               │             ┆
               CH            CH            CH ══ CH2
            ╱      ╲      ╱      ╲      ╱
MsO ── CH2            CH            CH
                      ┆             │
                      ┆             ▼
                     OBn           OMOM
```

Les symboles ▲ et ▼ marquent les liaisons en avant du plan ; le trait ┆ marque les liaisons en arrière du plan.

**Intérêt** : le mésylate –OMs est un **excellent groupe partant** (base conjuguée d'un acide fort), bien meilleur que –OH : la transformation 15 → 16 **active l'alcool en bon nucléofuge**, ce qui permet la substitution intramoléculaire (cyclisation) de l'étape suivante 16 → 17.

### Q20
#### Solution
Le gaz est le **dihydrogène H₂**. L'ion hydrure apporté par NaH est une base très forte (pKa du couple H₂/H⁻ égal à 35) : il arrache le proton porté par l'azote de la sulfinamide de 16 (pKa voisin de 25). La constante de cette réaction vaut 10^(35 − 25) = 10¹⁰ et le départ du gaz la rend totale.

1. **Réaction acide-base** : le doublet de l'ion hydrure attaque l'atome d'hydrogène lié à l'azote ; le doublet de la liaison N–H reste sur l'azote, qui porte alors une charge négative.

$$
\mathrm{R{-}NH{-}S(O)tBu + H^- \rightarrow R{-}\overset{\ominus}{N}{-}S(O)tBu + H_2}
$$

2. **Substitution nucléophile intramoléculaire (S_N2)** : un doublet de l'azote attaque le carbone primaire qui porte le groupe mésylate, à l'opposé de la liaison C–O ; dans le même temps, cette liaison se rompt et l'ion mésylate CH₃SO₃⁻, très bon nucléofuge, est expulsé.

L'azote se lie ainsi au carbone CH₂ situé en bout de chaîne : avec les trois carbones qui les séparent, il ferme un cycle à cinq chaînons (pyrrolidine), ce qui donne 17. Le carbone attaqué est un CH₂ : aucun centre stéréogène n'est modifié.

$$
\mathrm{16 + NaH \rightarrow 17 + H_2 + CH_3SO_3Na}
$$

### Q21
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

4. **Élimination (E1)** : le carbocation perd un proton en position β, capté par le méthanol ou un ion chlorure ; il se forme le 2-méthylpropène.

$$
\mathrm{(CH_3)_3C^{\oplus} \rightarrow (CH_3)_2C{=}CH_2 + H^+}
$$

5. **Protonation de l'amine** par l'acide chlorhydrique (pKa du couple voisin de 11) : on obtient le chlorure d'alkylammonium 18.

$$
\mathrm{R_2NH + HCl \rightarrow R_2NH_2^+ + Cl^-}
$$

Les étapes 2 à 4 peuvent aussi s'écrire de façon concertée : une base arrache un H d'un groupe méthyle pendant que les liaisons C–S et S–N se rompent. Le départ des deux gaz rend la transformation totale.

### Q22
#### Solution
La triéthylamine, en excès, déprotone l'ion ammonium 18 et libère l'amine secondaire R₂NH. Les pKa des deux couples sont voisins (10,6 et environ 11) : l'excès de triéthylamine et la consommation de l'amine déplacent cet équilibre. L'azote de l'amine attaque le carbone primaire du bromure d'allyle (S_N2) et l'ion bromure part ; l'ion ammonium formé est déprotoné par un second équivalent de triéthylamine. Équation globale :

$$
\mathrm{18 + CH_2{=}CH{-}CH_2Br + 2\,Et_3N \rightarrow 19 + Et_3NH^+Cl^- + Et_3NH^+Br^-}
$$

avec 18 = R₂NH₂⁺Cl⁻ et 19 = R₂N–CH₂–CH=CH₂ (amine tertiaire N-allylée).

### Q23
#### Solution
La double liaison entourée de 19 est celle du groupe N-allyle : elle joue le rôle de l'alcène R¹–CH=CH₂ du cycle de l'énoncé, R¹ étant le groupe –CH₂–N< relié au reste de la molécule. Le second alcène, R²–CH=CH₂, est le groupe vinyle porté par le carbone C(OMOM) de la même molécule : la métathèse est intramoléculaire et ferme un cycle. Dans les schémas, N< désigne l'azote du cycle pyrrolidine de 19.

- **Métallacycle I** : cycloaddition [2+2] du carbène de Grubbs I, [Ru]=CHPh, sur la double liaison du groupe N-allyle. Son ouverture libère du styrène PhCH=CH₂ et donne le **carbène I**.

```text
Métallacycle I                        Carbène I

 [Ru] ─── CH ── CH2 ── N<             [Ru] ══ CH ── CH2 ── N<
   │       │
Ph─CH ─── CH2
```

- **Métallacycle II** : cycloaddition [2+2] intramoléculaire du carbène I sur le groupe vinyle CH₂=CH–CH(OMOM)–. Le dernier CH du schéma est le carbone du cycle pyrrolidine lié à l'azote.

```text
 [Ru] ─── CH ── CH2 ── N ───────┐
   │       │                    │
  CH2 ─── CH ── CH(OMOM) ── CH ─┘
```

L'ouverture du métallacycle II libère la double liaison C=C du bicycle **20** et le carbène [Ru]=CH₂ (carbène II). Celui-ci réagit avec une nouvelle molécule de 19 (métallacycle III) : de l'éthylène se dégage et le carbène I est régénéré.

### Q24
#### Solution
La transformation 21 → 22 est l'**hydrogénation de la double liaison C=C** du cycle à six chaînons : **dihydrogène H₂** (pression de 1 bar ou un peu plus) en présence de **palladium sur charbon (Pd/C)**, catalyseur solide, dans un solvant comme le méthanol ou l'éthanol, à température ambiante. Dans ces conditions, les deux éthers benzyliques subissent une **hydrogénolyse** (coupure de la liaison O–CH₂Ph, avec formation de toluène) : les fonctions alcool sont libérées et l'on obtient la (–)-swainsonine.

$$
\mathrm{R{-}O{-}CH_2Ph + H_2 \xrightarrow{Pd/C} R{-}OH + CH_3Ph}
$$

### Q25
#### Solution
La (–)-8-épi-swainsonine ne diffère de la (–)-swainsonine que par la configuration du carbone 8, qui porte un groupe OH. Ce carbone provient du carbone de I qui porte le groupe OMOM. Le carbone voisin, à la jonction des deux cycles, provient du carbone de I lié à l'azote : il a la même configuration dans les deux alcaloïdes.

Il faut donc partir du **stéréoisomère qui ne diffère de I que par la configuration du carbone portant OMOM** : même configuration que I pour le carbone lié à l'azote, pour les deux carbones qui portent OBn et pour le soufre. Dans la représentation de l'énoncé, c'est la structure de I où la liaison C–OMOM est en arrière du plan au lieu d'être en avant. C'est l'un des trois diastéréoisomères de I dénombrés à la question Q14.

## Problème 2 — Le chlorure d'or (III)

**Partie I — Structure du chlorure d'or (III)**

### Q26
#### Solution
Configuration [Xe] 4f¹⁴ 5d¹⁰ 6s¹ : Z(Au) = 54 + 14 + 10 + 1 :

$$
\boxed{Z(\mathrm{Au}) = 79}
$$

L'or est dans la **période 6** (couche de plus grand n = 6, électron 6s) et dans la **colonne 11** (configuration de valence d¹⁰s¹, groupe du cuivre Cu, argent Ag, or Au).

### Q27
#### Solution
Non : d'après la règle de Klechkowski (remplissage par n + ℓ croissants), on attendrait [Xe] 4f¹⁴ **6s² 5d⁹**, et non 5d¹⁰ 6s¹. L'or est une **exception** (comme Cu, Ag, Cr) : la promotion d'un électron s vers d est favorisée par la stabilité particulière de la sous-couche **5d pleine** et par les effets relativistes.

Le nombre d'oxydation particulièrement stable est **+I** : l'ion Au⁺ a la configuration [Xe] 4f¹⁴ **5d¹⁰**, sous-couche d pleine, très stable (perte facile de l'électron 6s unique). Le degré +III (5d⁸) est également très stable sous forme complexée (par exemple β₄(AuCl₄⁻) = 10³⁰).

### Q28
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
#### Solution
Dans le complexe ML₆ octaédrique, les 5 orbitales d du métal se séparent en deux niveaux (figure 1) :

- **φ₁, φ₂, φ₃** = d_xy, d_xz, d_yz : OM **non liantes** (niveau t₂g), dont les lobes pointent entre les axes qui portent les ligands ;
- **φ₄** = d_z² et **φ₅** = d_x²−y² : OM **antiliantes** (niveau e_g), dont les lobes pointent vers les ligands situés sur les axes x, y et z.

**Levée de dégénérescence** : les orbitales des six ligands, dirigées selon les axes, ont un recouvrement non nul avec d_z² et d_x²−y². Chacune de ces deux orbitales donne une OM liante, surtout développée sur les ligands, et une OM antiliante, surtout développée sur le métal et déstabilisée : ce sont φ₄ et φ₅. Le recouvrement des orbitales des ligands avec d_xy, d_xz et d_yz est nul par symétrie : ces trois orbitales restent non liantes, à l'énergie des orbitales d du métal. Les cinq orbitales d se séparent donc en un groupe de trois et un groupe de deux.

### Q30
#### Solution
On retire les deux ligands de l'axe z ; les quatre ligands restants sont sur les axes x et y.

- **φ₆, φ₇, φ₈** (d_xy, d_xz, d_yz) : ces orbitales ne recouvrent les orbitales d'aucun ligand, dans l'octaèdre comme dans le plan carré. Elles restent **non liantes, à la même énergie** que φ₁, φ₂, φ₃.
- **φ₉** (d_z²) : dans l'octaèdre, ses deux gros lobes pointent vers les ligands de l'axe z et l'interaction antiliante est forte. Ces ligands retirés, il ne reste que le faible recouvrement de son tore, situé dans le plan xy, avec les quatre ligands du plan. L'orbitale est **fortement stabilisée** : elle devient presque non liante, juste au-dessus de φ₆, φ₇, φ₈.
- **φ₁₀** (d_x²−y²) : ses quatre lobes pointent toujours vers les quatre ligands du plan, et l'axe z est dans ses plans nodaux : le départ des ligands de l'axe z ne supprime aucune interaction. Elle reste **fortement antiliante** et devient la plus haute ; la figure la place même un peu au-dessus de φ₅.

La dégénérescence de φ₄ et φ₅ est ainsi levée.

Représentations : dans ces deux OM antiliantes, l'orbitale de chaque ligand est de signe opposé à celui du lobe du métal qui lui fait face.

```text
φ10 (vue de dessus, plan xy)            φ9 (vue en coupe, plan xz)

             L (+)                                 (+)
               ┆                                    │  lobe selon z
              (−)                                   │
 L (−) ┄ (+)   M   (+) ┄ L (−)           L (+) ┄ (−) M (−) ┄ L (+)
              (−)                                   │
               ┆                                    │  lobe selon z
             L (+)                                 (+)
```

Pour φ₁₀, les lobes de d_x²−y² sont positifs selon x et négatifs selon y. Pour φ₉, les deux lobes de d_z² selon z sont positifs et le tore du plan xy, négatif, fait face aux quatre ligands.

### Q31
#### Solution
Dans AuCl₄⁻, l'or est au nombre d'oxydation +III : l'ion Au³⁺ a la configuration [Xe] 4f¹⁴ 5d⁸, soit 8 électrons à placer dans les OM de la figure 1.

- Géométrie **plan carré** : les 8 électrons remplissent les quatre OM basses φ₆ à φ₉ et φ₁₀, nettement plus haute, reste vide. Tous les électrons sont appariés : le complexe est diamagnétique.
- Géométrie **tétraédrique** : φ₁₁ et φ₁₂ reçoivent 4 électrons, et les 4 autres se répartissent dans les trois OM dégénérées φ₁₃, φ₁₄, φ₁₅. D'après la règle de Hund, deux électrons restent célibataires : le complexe serait paramagnétique.

$$
\boxed{\mathrm{AuCl_4^-}\ \text{est plan carré}}
$$

**Partie II — Synthèse du chlorure d'or (III)**

**II.1 — Synthèse au laboratoire**

### Q32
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
#### Solution
Demi-équation : $\mathrm{AuCl_4^- + 3\,e^- \rightleftharpoons Au + 4\,Cl^-}$. La complexation de Au³⁺ par Cl⁻ (β₄ = 10³⁰ pour Au³⁺ + 4 Cl⁻ ⇌ AuCl₄⁻) abaisse le potentiel. Le potentiel d'une électrode d'or plongeant dans une solution qui contient les trois espèces est unique : on peut l'écrire avec l'un ou l'autre couple (formules de Nernst à 298 K).

$$
E = E^\circ(\mathrm{Au^{3+}/Au}) + \frac{0{,}06}{3}\log[\mathrm{Au^{3+}}]
$$

$$
E = E^\circ(\mathrm{AuCl_4^-/Au}) + \frac{0{,}06}{3}\log\frac{[\mathrm{AuCl_4^-}]}{[\mathrm{Cl^-}]^4}
$$

Comme β₄ = [AuCl₄⁻]/([Au³⁺][Cl⁻]⁴), l'égalité de ces deux expressions donne :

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

### Q34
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
#### Solution
On trace l'allure des courbes courant-potentiel sur électrode d'or, pour des activités voisines de 1 :

- branche **anodique** : oxydation de Au en AuCl₄⁻ en présence de Cl⁻, à partir de E ≈ 0,90 V (surtension anodique nulle) ;
- branche **cathodique** : réduction de NO₃⁻ en NO sur l'or, à partir de E ≈ 0,96 − 0,02 = 0,94 V ;
- branche **cathodique** : réduction de H₃O⁺ en H₂ sur l'or, seulement à partir de E ≈ 0 − 0,31 = −0,31 V.

```text
        i
        ↑                                  ╱  Au → AuCl4⁻
        │                                 ╱
        │      −0,31                0,90 ╱     0,94
   ─────┼────────●───────────────────── ● ──── ● ─────→ E (V)
        │       ╱                             ╱
        │      ╱                             ╱
        │     ╱                             ╱
        │  H3O⁺ → H2                  NO3⁻ → NO
```

Entre 0,90 V et 0,94 V, le courant anodique de l'or et le courant cathodique des ions nitrate sont tous deux non nuls : il existe un potentiel mixte, compris entre ces deux valeurs, pour lequel le courant anodique est l'opposé du courant cathodique. **L'oxydation de l'or par l'eau régale ne présente donc pas de blocage cinétique.** L'intervalle est étroit (0,04 V) : les courants restent faibles et la réaction est lente. La réduction de H₃O⁺ n'intervient pas : sa vague ne débute qu'à −0,31 V.

### Q36
#### Solution
Les complexes s'écrivent AuCl_x(HO)_y⁻ avec x + y = 4 : l'or, au nombre d'oxydation +III, est entouré de quatre ligands anioniques, chlorure ou hydroxyde, et la charge vaut toujours −1. Quand le pH augmente, la concentration en ions hydroxyde augmente : les ligands chlorure sont remplacés un à un par des ligands hydroxyde.

$$
\mathrm{AuCl_4^- + HO^- \rightleftharpoons AuCl_3(HO)^- + Cl^-}
$$

Les courbes se succèdent donc dans l'ordre des y croissants :

- **A** = $\mathrm{AuCl_4^-}$ ;
- **B** = $\mathrm{AuCl_3(HO)^-}$ ;
- **C** = $\mathrm{AuCl_2(HO)_2^-}$ ;
- **D** = $\mathrm{AuCl(HO)_3^-}$ ;
- **E** = $\mathrm{Au(HO)_4^-}$.

Sur la figure 2, la courbe A croise la courbe B vers pH = 5 : **AuCl₄⁻ prédomine pour un pH inférieur à 5 environ**. Il est pratiquement la seule espèce (plus de 95 %) pour un pH inférieur à 4 environ, condition largement remplie en milieu chlorhydrique concentré.

**II.2 — Synthèse industrielle**

### Q37
#### Solution
Bilan de la synthèse : $\mathrm{Au(s) + \tfrac{3}{2}\,Cl_2(g) \rightarrow AuCl_3(g)}$, avec Δ_rH° = Δ_fH°(AuCl₃(g)) = **−115 kJ·mol⁻¹ < 0** : la réaction est exothermique. D'après la loi de Van 't Hoff, la constante d'équilibre diminue quand la température augmente.

$$
\frac{\mathrm{d}\ln K^\circ}{\mathrm{d}T} = \frac{\Delta_r H^\circ}{RT^2} < 0
$$

D'un point de vue thermodynamique, une basse température serait donc préférable. Le choix de **250 °C** est un compromis. Cette température est assez élevée pour que la réaction soit très rapide et pour que AuCl₃ soit **gazeux** : il est entraîné par le courant de dichlore loin des copeaux d'or, puis déposé dans le réservoir froid. Elle reste assez modérée pour ne pas trop défavoriser l'équilibre, c'est-à-dire pour éviter la décomposition de AuCl₃ par la réaction inverse.

### Q38
#### Solution
La réaction consomme du gaz : Δ_n(gaz) = 1 − 3/2 = **−1/2 < 0**. D'après la loi de Le Chatelier, **augmenter la pression déplace l'équilibre dans le sens d'une diminution du nombre de moles de gaz**, c'est-à-dire vers la formation de AuCl₃. Une pression élevée de Cl₂ (10 bar, en excès) décale donc l'équilibre dans le sens direct et rend la conversion de l'or **quantitative** ; elle augmente aussi la vitesse (concentration élevée en Cl₂).

### Q39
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

**Partie III — Applications du chlorure d'or (III)**

### Q40
#### Solution
Sur un tour de cycle, le catalyseur AuCl₃ est consommé à l'étape (1) et régénéré à l'étape (5). Les réactifs sont l'aldéhyde aromatique qui entre à l'étape (1), un benzaldéhyde portant un groupe alcynyle –C≡C–R en position ortho, et l'alcyne R¹–C≡C–R² qui entre à l'étape (3). Le produit est la cétone aromatique libérée à l'étape (5).

$$
\boxed{\mathrm{R{-}C{\equiv}C{-}C_6H_4{-}CHO + R^1{-}C{\equiv}C{-}R^2 \xrightarrow{AuCl_3\ (cat.)} C_{10}H_5(R^1)(R^2){-}CO{-}R}}
$$

Le produit est un naphtalène qui porte le groupe acyle –CO–R sur le carbone 1, R¹ sur le carbone 2 et R² sur le carbone 3 ; le carbone 4 porte l'atome d'hydrogène de l'ancien groupe aldéhyde. Tous les atomes des réactifs se retrouvent dans le produit : c'est une addition, sans sous-produit.

### Q41
#### Solution
À l'issue de l'étape (1), la triple liaison est coordonnée à AuCl₃, acide de Lewis : appauvrie en électrons, elle est devenue électrophile. L'étape (2) est une **addition nucléophile intramoléculaire** de l'oxygène du groupe aldéhyde sur cet alcyne activé. On note C(α) le carbone de la triple liaison lié au cycle benzénique Ar et C(β) celui qui porte R. Deux flèches courbes :

- la première part d'un doublet non liant de l'oxygène du carbonyle et pointe vers C(β) : la liaison O–C(β) se forme et ferme un cycle à six atomes ;
- la seconde part du doublet π de la triple liaison coordonné à l'or et pointe entre C(α) et Au : la liaison σ C(α)–Au se forme.

```text
Avant (complexe π)                    Après l'étape (2)

      CH ═ O                                CH ═ O⁺
     ╱                                     ╱      ╲
   Ar                                    Ar        C(β) ─ R
     ╲                                     ╲      ╱╱
      C(α) ≡ C(β) ─ R                       C(α)
        ┆                                    │
       AuCl3                                ⁻AuCl3
```

L'oxygène, engagé dans trois liaisons, porte une charge formelle positive ; l'or, lié à trois atomes de chlore et à C(α), porte une charge formelle négative. L'espèce reste globalement neutre. La triple liaison est devenue double et le nouveau cycle (ion benzopyrylium) est aromatique.

### Q42
#### Solution
C'est à l'**étape (3)** que l'alcyne R¹–C≡C–R² (diénophile, deux électrons π) s'additionne sur l'ion benzopyrylium (oxadiène, quatre électrons π), au terme d'une cycloaddition **[4+2] de type Diels-Alder** : il se forme l'adduit ponté oxabicyclique, où R¹ et R² sont portés par le cycle nouvellement créé.

L'**étape (4) est le processus inverse** : cet adduit ponté se fragmente par une **rétro-cycloaddition [4+2]**, le pont oxygéné s'ouvrant tandis que le carbocycle à six atomes s'aromatise en noyau naphtalénique. L'étape (4) s'apparente donc à une **rétro-Diels-Alder**.

### Q43
#### Solution
Mécanisme concerté de l'étape (5), en trois flèches courbes sur l'intermédiaire aryl-or issu de l'étape (4) :

- la première part du doublet de la liaison C(α)–Au et forme une double liaison entre C(α) et le carbone voisin, qui porte R¹ ;
- la deuxième déplace le doublet π de la liaison C(R¹)=C(R²) entre C(R²) et le carbone qui porte H ;
- la troisième part du doublet de la liaison σ entre ce carbone et l'oxygène chargé positivement, et se rabat sur l'oxygène.

La dernière liaison carbone–oxygène se rompt : l'oxygène redevient neutre dans le groupe carbonyle de la cétone –CO–R, le noyau naphtalénique achève de s'aromatiser (force motrice) et AuCl₃ est libéré.

Ce n'est **pas une élimination réductrice**. Une élimination réductrice fait partir du métal deux ligands qui se lient entre eux, et le nombre d'oxydation du métal diminue de deux unités. Ici, un seul ligand quitte l'or, en emportant le doublet de la liaison C–Au, et le nombre d'oxydation de l'or ne change pas : il vaut **+III** dans l'intermédiaire, où l'or porte quatre ligands de charge −1 pour une charge −1, comme dans AuCl₃.

### Q44
#### Solution
pKa(HCOOH/HCOO⁻) = 3,8 et pH = 2,7 < pKa :

```text
      HCOOH prédomine      │      HCOO⁻ prédomine
 ──────────────●───────────┼──────────────────────→ pH
            pH = 2,7    pKa = 3,8
```

L'espèce prédominante est **HCOOH** (fraction ≈ 1/(1+10^(2,7−3,8)) ≈ 93 %).

### Q45
#### Solution
λ₀ est choisie au **maximum d'absorption de AuCl₄⁻**. Sur la figure 3, ce maximum se situe vers :

$$
\boxed{\lambda_0 \approx 310\ \mathrm{nm}}
$$

À cette longueur d'onde, l'absorbance et sa variation au cours du temps sont les plus grandes, donc les mesures les plus précises. L'acide méthanoïque ne gêne pas : sa concentration, en large excès, ne varie presque pas. Comme la réaction consomme AuCl₄⁻, l'absorbance à λ₀ diminue au cours du temps : la courbe la plus haute est celle de l'instant initial.

$$
\boxed{\text{(a)} : t_0 = 0 \text{ (absorbance maximale, } [\mathrm{AuCl_4^-}] = C_0)}
$$

$$
\boxed{\text{(b)} : t = 120\ \text{min (absorbance la plus faible)}}
$$

### Q46
#### Solution
À λ₀, l'absorbance due à AuCl₄⁻ suit la loi de Beer-Lambert, A = ε·ℓ·[AuCl₄⁻]. Le nombre stœchiométrique de AuCl₄⁻ dans l'équation de la réaction vaut 2, d'où :

$$
v = -\frac{1}{2}\,\frac{\mathrm{d}[\mathrm{AuCl_4^-}]}{\mathrm{d}t}
$$

$$
v = -\frac{1}{2\,\varepsilon\,\ell}\,\frac{\mathrm{d}A}{\mathrm{d}t}
$$

La **vitesse initiale v₀** se déduit donc de la pente de la tangente à l'origine de la courbe A(t). Le produit ε·ℓ est donné par l'absorbance initiale, A₀ = ε·ℓ·[AuCl₄⁻]₀.

$$
\boxed{v_0 = -\frac{[\mathrm{AuCl_4^-}]_0}{2\,A_0}\left(\frac{\mathrm{d}A}{\mathrm{d}t}\right)_{t=0}}
$$

### Q47
#### Solution
Dans les séries B et C, l'acide méthanoïque est en **large excès** devant AuCl₄⁻ (série B : [HCOOH]₀ = 5×10⁻³–2×10⁻² M ≫ [AuCl₄⁻]₀ = 5×10⁻⁵ M ; série C : 1,5×10⁻³ M ≫ 1,5×10⁻⁴ M). Sa concentration reste quasi constante au cours du temps : on pose une **constante de vitesse observée** (pseudo-ordre) :

$$
\boxed{k_{\mathrm{obs}} = k\,[\mathrm{HCOOH}]_0^{\,q}}
$$

de sorte que v = k_obs [AuCl₄⁻]^p. Cela permet de déterminer q (série B, à T fixée) puis la dépendance en température de k_obs (série C, loi d'Arrhenius).

### Q48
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
#### Solution
Série B : [AuCl₄⁻]₀ fixé, [HCOOH]₀ variable. Avec k_obs = k[HCOOH]₀^q (et p = 1) :

$$
\ln k_{\mathrm{obs}} = \ln k + q\,\ln[\mathrm{HCOOH}]_0
$$

La pente du graphe ln k_obs = f(ln[HCOOH]₀) vaut 0,51 (R² = 0,999), donc :

$$
\boxed{q = 0{,}5}
$$

La loi de vitesse est $v = k\,[\mathrm{AuCl_4^-}]\,[\mathrm{HCOOH}]^{1/2}$. Un ordre partiel **non entier** (1/2) est impossible pour un acte élémentaire (dont les ordres partiels sont égaux aux nombres stœchiométriques, donc entiers : ici 2 et 3, soit une molécularité de 5, invraisemblable) : la réaction **n'est pas un acte élémentaire**, c'est un mécanisme en plusieurs étapes.

### Q50
#### Solution
Série C : [HCOOH]₀ fixé, température variable, d'où k_obs = k(T)[HCOOH]₀^q et, par la loi d'Arrhenius k = A·exp(−E_a/RT) :

$$
\ln k_{\mathrm{obs}} = \ln\!\left(A\,[\mathrm{HCOOH}]_0^{\,q}\right) - \frac{E_a}{R}\cdot\frac{1}{T}
$$

Le graphe ln k_obs = f(1/T) est une droite (R² = 0,996), de pente −E_a/R = −4,44×10³ K et d'ordonnée à l'origine 11,8. On en tire les deux grandeurs caractéristiques de la réaction : l'**énergie d'activation** et le **facteur pré-exponentiel**.

$$
E_a = 4{,}44{\times}10^{3} \times 8{,}31
$$

$$
\boxed{E_a \approx 36{,}9\ \mathrm{kJ\cdot mol^{-1}} \approx 37\ \mathrm{kJ\cdot mol^{-1}}}
$$

L'ordonnée à l'origine donne le facteur pré-exponentiel de k_obs. Le temps étant exprimé en minutes, k_obs est en min⁻¹ (p = 1).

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

## Bilan

- **Problème 1 (chimie organique)** : familles fonctionnelles (ester cyclique, alcools) ; transestérification en catalyse acide (ouverture de la lactone) ; réduction ménagée d'un ester en aldéhyde (DIBAL-H, −78 °C) ; descripteur S du carbone 1 de 5 ; RMN ¹H (doublet 2 H, triplet 1 H, singulet échangeable) et IR (O–H large et ≡C–H fin vers 3 300 cm⁻¹, C≡C vers 2 100 cm⁻¹) du prop-2-yn-1-ol ; organomagnésien EtMgBr (milieu anhydre, addition lente contre le couplage de Wurtz) ; double déprotonation avec dégagement d'éthane, puis double silylation par TMSCl (9 = TMS–C≡C–CH₂–O–TMS) ; allénylzinc chiral (chiralité axiale, mélange racémique) ; deux carbones asymétriques créés, donc trois autres stéréoisomères, tous diastéréoisomères ; équilibre MeOH/K₂CO₃ déplacé par la précipitation de KHCO₃ ; hydrogénation ménagée de l'alcyne (palladium de Lindlar) ; coupure de l'éther silylé par F⁻ (addition-élimination sur le silicium, liaison Si–F) ; mésylation, puis cyclisation S_N2 par l'azote déprotoné (dégagement de H₂) ; coupure du groupe sulfinyle en milieu acide ; N-allylation ; métathèse cyclisante (carbène [Ru]=CH–CH₂–N<, métallacyclobutanes) ; hydrogénation sur Pd/C avec hydrogénolyse des éthers benzyliques.
- **Problème 2 (chlorure d'or)** : Z = 79, période 6, colonne 11, exception de remplissage (5d¹⁰ 6s¹), nombre d'oxydation +I stable ; CFC (a = 2√2 r) et ρ(Au) ≈ 19,4 g·cm⁻³ ; OM du bloc d (octaèdre : trois non liantes et deux antiliantes ; plan carré : d_z² stabilisée, d_x²−y² la plus haute ; AuCl₄⁻ d⁸ diamagnétique, donc plan carré) ; électrochimie (E°(AuCl₄⁻/Au) = 0,90 V, K = 10⁻²⁷ avec HNO₃, 10⁻⁴⁵ avec HCl, 10³ pour l'eau régale, pas de blocage cinétique) ; complexes AuCl_x(HO)_y⁻, AuCl₄⁻ prédominant pour un pH inférieur à 5 environ ; synthèse industrielle (Δ_rH° = −115 kJ·mol⁻¹, 250 °C comme compromis, pression élevée favorable, rendement 78,5 %) ; catalyse par AuCl₃ (formation d'une cétone naphtalénique à partir d'un ortho-alcynylbenzaldéhyde et d'un alcyne, étapes de type Diels-Alder puis rétro-Diels-Alder, pas d'élimination réductrice) ; cinétique (λ₀ ≈ 310 nm, v = k[AuCl₄⁻][HCOOH]^½, k_obs = k[HCOOH]₀^q, E_a ≈ 37 kJ·mol⁻¹, A ≈ 3,4×10⁶ L^½·mol^−½·min⁻¹).
