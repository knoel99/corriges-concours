# CCINP PC — Chimie 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique — filière PC du concours CCINP, session 2021 (PC3C), durée 4 h, calculatrices autorisées. Le sujet comporte **deux problèmes indépendants**, chaque problème étant constitué de parties indépendantes, avec des données en fin de chaque problème :

- **Problème 1 (Q1 à Q25)** : synthèse asymétrique de la (–)-swainsonine à partir de la (–)-érythronolactone (chimie organique) : groupes fonctionnels et mécanismes, spectres RMN ¹H et IR du prop-2-yn-1-ol, synthèse du 3-triméthylsilylprop-2-yn-1-ol (réactif de Grignard, silylation), stéréochimie (descripteurs R/S, chiralité axiale des allènes, stéréoisomérie de l'addition sur la sulfinimine), acidité et pKa (méthanolate de potassium), puis accès à la (–)-swainsonine (désilylation, mésylation, cyclisation, N-allylation, métathèse des alcènes au carbène de Grubbs I).
- **Problème 2 (Q26 à Q50)** : le chlorure d'or (III) : structure électronique et place de Au dans la classification, structure cubique faces centrées et masse volumique, diagramme d'orbitales moléculaires des complexes ML₆/ML₄, thermochimie et électrochimie (oxydation de l'or par l'eau régale, potentiels standard, constantes d'équilibre, surtensions), puis cinétique formelle de la réduction de AuCl₄⁻ par l'acide méthanoïque (ordres partiels, constante de vitesse, loi d'Arrhenius).

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les schémas réactionnels et plusieurs figures (spectres, diagrammes d'OM, courbes) sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée, la limite étant signalée (voir la revue).

## Problème 1 — Synthèse asymétrique de la (–)-swainsonine

Deux parties indépendantes. Notations simplifiées autorisées pour les mécanismes.

**Partie I — Synthèse de l'intermédiaire I**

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

Groupes caractéristiques entourés : la fonction **ester cyclique (lactone)** (C=O dans le cycle, famille ester) et les deux fonctions **alcool secondaire** (C–OH, famille alcool).

### Q2
#### Solution
Le schéma réactionnel 1 → 2 est une image non lisible dans l'extraction texte : la transformation exacte n'est pas identifiable avec certitude et aucune structure n'est inventée ici. Méthode de rédaction d'un mécanisme (à appliquer sur le schéma original) : faire partir chaque flèche courbe d'un doublet nucléophile (ou d'une liaison π) vers l'atome électrophile, respecter la règle de l'octet à chaque étape, conserver les atomes et la charge globale, ne faire intervenir que les espèces présentes dans le milieu, et faire apparaître les intermédiaires entre crochets. Limite signalée dans la revue.

### Q3
#### Solution
Le schéma 3 → 4 est une image non lisible : la transformation n'est pas identifiable avec certitude. Toutefois, la N-tert-butylsulfinylimine 5 étant classiquement obtenue par condensation d'un **aldéhyde** avec la tert-butanesulfinamide, l'espèce 4 est très vraisemblablement un aldéhyde ; 3 → 4 serait alors une **oxydation ménagée d'un alcool primaire en aldéhyde**, par exemple au PCC (CH₂Cl₂) ou au periodinane de Dess–Martin, ou par oxydation de Swern (DMSO, (COCl)₂, Et₃N, −78 °C). Hypothèse non confirmable sur le texte seul — limite signalée dans la revue.

### Q4
#### Solution
La structure de l'espèce 5 étant une image, les priorités de Cahn–Ingold–Prelog ne peuvent être établies avec certitude. Méthode : classer les quatre substituants du carbone asymétrique par numéro atomique décroissant (priorité 1 à 4) ; orienter le substituant 4 vers l'arrière ; si le parcours 1 → 2 → 3 est horaire, descripteur **R**, sinon **S** (les doublets libres comptent comme un substituant de priorité minimale). Limite signalée dans la revue.

**I.2 — Synthèse du 3-triméthylsilylprop-2-yn-1-ol 10**

### Q5
#### Solution
D'après le tableau de données (O–H : 1,0–6,0 ppm ; C≡C–H : 2,0–2,5 ppm ; –CH–O– : 3,5–4,8 ppm) :

- **A (doublet, ≈ 4,2 ppm)** : les **2 H du groupe CH₂–OH** (–CH–O–), couplés au H acétylénique (J ≈ 2–3 Hz) → doublet ;
- **B (triplet, ≈ 2,4 ppm)** : le **1 H acétylénique C≡C–H**, couplé aux 2 H du CH₂ → triplet ;
- **C (singulet)** : le **1 H de l'hydroxyle O–H** (déplacement variable, 1,0–6,0 ppm).

Réaction responsable de la disparition de C avec D₂O (échange proton/deutérium) :

$$
\mathrm{HC{\equiv}C{-}CH_2{-}OH + D_2O \rightleftharpoons HC{\equiv}C{-}CH_2{-}OD + HOD}
$$

Le proton de l'alcool est remplacé par un deutérium, non observé en RMN ¹H.

### Q6
#### Solution
D'après le tableau de données IR :

- **C (bande large et intense vers 3 200–3 650 cm⁻¹)** : vibration **ν(O–H)** de l'alcool (large par liaison hydrogène ; chevauchée par ν(≡C–H) vers 3 250–3 300 cm⁻¹) ;
- **B (bande moyenne vers 2 840–2 960 cm⁻¹)** : vibrations **ν(C–H)** du CH₂ (alcane) ;
- **A (bande faible vers 2 000–2 260 cm⁻¹)** : vibration **ν(C≡C)** de la liaison triple (faible car peu polaire).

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
Les conditions soulignées visent à éviter les réactions secondaires exothermiques et les pertes de réactifs volatils :

- **T < 50 °C** pendant l'addition de EtBr : la formation du Grignard est exothermique ; à plus haute température, le **couplage de Wurtz** se développe :

$$
\mathrm{2\,CH_3CH_2Br + Mg \rightarrow CH_3CH_2{-}CH_2CH_3 + MgBr_2}
$$

(butane), qui consomme EtBr et Mg et fait chuter le rendement ;
- **T < 10 °C** pendant l'addition du prop-2-yn-1-ol : la réaction acide-base avec le Grignard est quasi totale (pKa 13,6 ≪ pKa de l'éthane ≈ 50) et très exothermique, avec dégagement d'éthane :

$$
\mathrm{HC{\equiv}CCH_2OH + CH_3CH_2MgBr \rightarrow HC{\equiv}CCH_2OMgBr + CH_3CH_3 \uparrow}
$$

Réaction très exothermique, maintenue à T < 10 °C pour éviter l'emballement ;
- **T < 25 °C** pendant l'addition de TMSCl : la silylation est exothermique et TMSCl est volatil (éb. ≈ 57 °C) ; on évite ainsi les pertes par évaporation et l'emballement ;
- **reflux pendant 2 h** : achève la silylation ;
- **trempe par H₂SO₄ aqueux** : détruit l'excès de Grignard et hydrolyse les sels de magnésium :

$$
\mathrm{CH_3CH_2MgBr + H_3O^+ \rightarrow CH_3CH_3 \uparrow + Mg^{2+} + H_2O}
$$

$$
\mathrm{R{-}OMgBr + H_3O^+ \rightarrow R{-}OH + Mg^{2+} + H_2O}
$$

et détruit l'excès de TMSCl :

$$
\mathrm{TMSCl + H_2O \rightarrow TMSOH + HCl}
$$

$$
\mathrm{2\,TMSOH \rightarrow TMS{-}O{-}TMS + H_2O}
$$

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

Le silicium porte la charge partielle positive : c'est le site **électrophile**. L'atome de carbone nucléophile de l'acétylure de 8 attaque le silicium de TMSCl (et Cl⁻ part) :

$$
\mathrm{BrMg{-}C{\equiv}C{-}CH_2{-}OMgBr + TMSCl \rightarrow TMS{-}C{\equiv}C{-}CH_2{-}OMgBr + MgBrCl}
$$

L'espèce **9** est donc l'alcoolate silylé sur l'alcyne : $\mathrm{TMS{-}C{\equiv}C{-}CH_2{-}OMgBr}$.

### Q11
#### Solution
- **Extraction au diéthyléther** : le produit 10, organique et apolaire, passe de la phase aqueuse (contenant H₂SO₄, les sels de magnésium et les produits minéraux) vers la phase éthérée ; les deux extractions de 400 mL épuisent la phase aqueuse.
- **Lavages à l'eau** : éliminent l'acide sulfurique résiduel et les sels minéraux dissous dans la phase organique.
- **Lavage à la saumure (NaCl saturé)** : diminue la solubilité des composés organiques dans l'eau (relargage), ce qui facilite la séparation des phases et casse les émulsions ; c'est aussi un pré-séchage.
- **Séchage sur MgSO₄ anhydre** : piège les dernières traces d'eau ; la concentration à l'évaporateur rotatif élimine l'éther, puis la distillation sous vide purifie 10.

### Q12
#### Solution
Les atomes d'hydrogène portés par le carbone propargylique (position 1) sont les plus acides de l'espèce 11 car leur base conjuguée est stabilisée par **mésomérie avec la liaison C≡C** (équilibre propargyle/allène) :

$$
\mathrm{^{-}CH_2{-}C{\equiv}C{-}R \leftrightarrow CH_2{=}C{=}CH{-}R}
$$

à laquelle s'ajoute l'effet inductif attracteur du substituant porté par ce carbone. D'après le tableau de pKa : pKa(RC≡CH) ≈ 23, contre ≈ 50 pour un alcane : les H propargyliques sont donc beaucoup plus acides que les autres H de la molécule, et le sec-butyllithium (base très forte) les arrache quantitativement.

### Q13
#### Solution
L'allénylzinc 12a (par exemple $\mathrm{TMS{-}CH{=}C{=}CH{-}ZnBr}$) est un **allène** : les deux liaisons π cumulées sont dans des plans perpendiculaires, et chaque carbone terminal porte deux substituants différents. La molécule ne possède alors ni plan ni centre de symétrie : elle est **chirale** (chiralité axiale, axe C₂) ; 12b est son énantiomère.

Le mélange étant obtenu à partir de réactifs achiraux et en l'absence de toute influence chirale, il est **racémique** : 12a et 12b sont formés en proportions égales,

$$
\boxed{x_{12a} = x_{12b} = 50\,\%}
$$

et le mélange n'a aucune activité optique.

### Q14
#### Solution
L'addition du mélange d'allénylzincs sur la C=N de la sulfinimine 5 **crée un nouveau centre stéréogène** (le carbone portant l'azote). La sulfinimine 5 étant énantiopure (configuration fixée du carbone 1 et du soufre du groupe sulfinyle), seuls les stéréoisomères différant par la configuration du **nouveau** centre peuvent se former : il se forme donc, outre I majoritaire, **un seul autre stéréoisomère**, qui est un **diastéréoisomère de I** (mêmes configurations de C1 et de S, configuration opposée du carbone créé). (Au total, la constitution admet 2² = 4 stéréoisomères si les deux configurations du soufre étaient possibles, formant deux couples d'énantiomères ; seules deux sont réellement formées à partir de 5 énantiopure.)

**Partie II — Accès à la (–)-swainsonine**

### Q15
#### Solution
Réaction acide-base entre le méthanol et le carbonate de potassium :

$$
\mathrm{MeOH + CO_3^{2-} \rightleftharpoons MeO^- + HCO_3^-}
$$

Constante d'équilibre (règle pKa : acide le plus fort à gauche) :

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
Le schéma 13 → 14 est une image non lisible dans l'extraction texte : la transformation n'est pas identifiable avec certitude et l'on ne propose pas de conditions inventées. Méthode : lire les réactifs au-dessus de la flèche du schéma original, choisir un solvant anhydre adapté à la fonction réactive (protection d'alcool, réaction organométallique, etc.) et fixer la température en fonction de l'exothermicité. Limite signalée dans la revue.

### Q18
#### Solution
Mécanisme d'addition-élimination (A–E) au silicium hypervalent. L'espèce 14 porte un groupe triméthylsilyle sur l'atome à désilyler ; un ion fluorure F⁻ (réactif fluoré, ex. TBAF) attaque le silicium, acide de Lewis (Si^δ+), pour former un **silicate pentacoordonné** (silicium hypervalent) :

$$
\mathrm{R{-}SiMe_3 + F^- \rightarrow [R{-}SiMe_3(F)]^-}
$$

puis, par élimination, la liaison Si–R se rompt (le carbanion R⁻ part) et il se forme le fluorure de triméthylsilyle :

$$
\mathrm{[R{-}SiMe_3(F)]^- \rightarrow R^- + Me_3Si{-}F}
$$

$$
\mathrm{R^- + H^+ \rightarrow R{-}H \ (= 15,\ \text{produit désilylé})}
$$

La force motrice est la formation de la liaison **Si–F très forte** (≈ 565 kJ·mol⁻¹, à comparer à Si–C ≈ 320 kJ·mol⁻¹ et Si–O ≈ 450 kJ·mol⁻¹).

### Q19
#### Solution
Réaction de mésylation de l'alcool 15 par le chlorure de mésyle en présence de triéthylamine :

$$
\mathrm{15{-}OH + MeSO_2Cl + Et_3N \rightarrow 15{-}O{-}SO_2CH_3\ (16) + Et_3NH^+Cl^-}
$$

Représentation topologique de 16 : le groupe –O–SO₂–CH₃ (mésylate –OMs) est fixé sur le carbone de 15 ; l'atome de soufre est tétraédrique, lié aux deux oxygènes du sulfonyle (S=O), au CH₃ et à l'oxygène de 15.

**Intérêt** : le mésylate –OMs est un **excellent groupe partant** (base conjuguée d'un acide fort), bien meilleur que –OH : la transformation 15 → 16 **active l'alcool en bon nucléofuge**, ce qui permet la substitution intramoléculaire (cyclisation) de l'étape suivante 16 → 17.

### Q20
#### Solution
Le schéma 16 → 17 est une image non lisible : le gaz dégagé et le mécanisme exact ne sont pas déductibles du texte seul, et rien n'est inventé ici. Méthode : si 16 → 17 est une cyclisation intramoléculaire par substitution nucléophile du mésylate par l'azote de la sulfinamide, le mécanisme est une SN2 (flèche du doublet de N vers le carbone porteur de –OMs, départ de MsO⁻), formant le cycle 17. Limite signalée dans la revue.

### Q21
#### Solution
En milieu acide, l'azote basique de 17 est protoné (réaction acide-base) : le doublet de N attaque le proton de H₃O⁺, la liaison O–H se rompt :

$$
\mathrm{17 + H_3O^+ \rightarrow 18 + H_2O}
$$

L'espèce **18** est le **chlorure d'alkylammonium** : ion alkylammonium (N–H⁺) avec Cl⁻ comme contre-ion.

### Q22
#### Solution
La triéthylamine (en excès) déprotonne l'ammonium 18 (libère l'amine 17), qui attaque le bromure d'allyle par SN2 sur le carbone primaire porteur du Br ; HBr formé est piégé par Et₃N. Équation globale :

$$
\mathrm{18 + CH_2{=}CH{-}CH_2Br + 2\,Et_3N \rightarrow 19 + Et_3NH^+Cl^- + Et_3NH^+Br^-}
$$

(19 = amine N-allylée, $\mathrm{17{-}N{-}CH_2{-}CH{=}CH_2}$).

### Q23
#### Solution
Mécanisme de Chauvin de la métathèse des alcènes, appliqué à la diène 19 dont la double liaison entourée est la plus réactive. Après un premier échange avec une double liaison terminale (départ d'éthylène C₂H₄), l'espèce active est le **carbène I** = méthylidène de ruthénium :

```text
   carbène I :   L₂Cl₂Ru=CH₂
```

- **Métallacycle I** : cycloaddition [2+2] du carbène sur la double liaison entourée de 19 → cyclobutane métallique :

```text
      CH₂ — C(19)
     /         \
   Ru           C(19)
     \         /
      ————————
```

- **Métallacycle II** : cycloaddition [2+2] intramoléculaire du nouveau carbène Ru=CH–(fragment de 19) avec la seconde double liaison de 19 → second cyclobutane métallique (les deux atomes de carbone du cycle appartiennent à 19) ;
- **Cyclorétro-[2+2]** du métallacycle II → alcène cyclique **20** (noyau bicyclique) + régénération du carbène [Ru]=CH₂.

### Q24
#### Solution
La transformation 21 → 22 libère les fonctions alcool : c'est une **déprotection par hydrolyse acide** des groupements protecteurs des alcools (acétonide), par exemple à l'aide d'un acide aqueux dilué (HCl ou H₂SO₄ dilué dans un mélange THF/eau, ou TFA/H₂O), à température ambiante ou à reflux doux. Les diols sont alors libérés et l'on obtient la **(–)-swainsonine**. (Nature exacte des protecteurs : schéma image, limite signalée dans la revue.)

### Q25
#### Solution
C'est **l'autre stéréoisomère** formé lors de la réaction du mélange racémique 12a/12b avec la sulfinimine 5 (Q14) — c'est-à-dire le diastéréoisomère minoritaire, et non I — qui conduit, par la même stratégie de synthèse, à la **(–)-8-épi-swainsonine** (épimère en C8 de la (–)-swainsonine obtenue à partir de I).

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

- **f1, f2, f3** = d_xy, d_xz, d_yz : OM **t₂g**, non liantes (leurs lobes pointent entre les axes portant les ligands) ;
- **f4, f5** = d_z², d_x²−y² : OM **e_g** antiliantes (notées e_g*, σ*) : leurs lobes pointent directement vers les 6 ligands selon ±x, ±y, ±z.

**Levée de dégénérescence** : le champ de ligands octaédrique crée des interactions σ avec d_x²−y² et d_z², dont l'énergie monte (e_g*) ; d_xy, d_xz, d_yz, pointant entre les ligands, restent à plus basse énergie (t₂g). L'écart Δ_o = E(e_g*) − E(t₂g) est le paramètre du champ octaédrique.

### Q30
#### Solution
En passant de ML₆ octaédrique à ML₄ plan carré (retrait des deux ligands selon z) :

- **f6, f7, f8** = d_xy, d_xz, d_yz : d_xz et d_yz **baissent** (plus de ligands selon z) ; d_xy, désormais dans le plan des ligands, monte légèrement ;
- **f9** = d_z² : baisse nettement (le lobe selon z n'est plus déstabilisé) ;
- **f10** = d_x²−y² : **monte** et devient la plus haute (toute l'interaction σ antiante se concentre dans le plan xy, les 4 lobes pointant vers les 4 ligands).

Représentations : **f9 = d_z²** (deux lobes selon ±z et toreau dans le plan xy) ; **f10 = d_x²−y²** (quatre lobes selon ±x et ±y, dirigés vers les ligands).

### Q31
#### Solution
AuCl₄⁻ est diamagnétique : tous les électrons sont appariés. L'ion Au³⁺ est d⁸. Dans la géométrie **plan carré**, les 8 électrons remplissent les quatre OM basses f6–f9 (d_xy, d_xz, d_yz, d_z²) et f10 (d_x²−y²) reste vide → configuration diamagnétique. Dans la géométrie octaédrique (t₂g⁶ e_g²) ou tétraédrique (e⁴ t₂⁴), il resterait deux électrons célibataires (paramagnétique).

$$
\boxed{\mathrm{AuCl_4^-}\ \text{est plan carré}}
$$

## Partie II — Synthèse du chlorure d'or (III)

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
On trace les courbes courant-potentiel sur électrode d'or :

- branche **anodique** d'oxydation de Au en présence de Cl⁻ (couple AuCl₄⁻/Au, E° = 0,90 V) ;
- branche **cathodique** de réduction de NO₃⁻ en NO sur Au, avec surtension η = −0,02 V (courbe peu déplacée, E ≈ 0,94 V) ;
- branche **cathodique** de réduction de H₃O⁺ en H₂ sur Au, avec surtension η = −0,31 V (courbe fortement déplacée vers les potentiels négatifs : dégagement de H₂ **bloqué** sur l'or).

Le potentiel mixte est l'intersection de la branche anodique de l'or avec la branche cathodique de NO₃⁻/NO (peu déplacée) : le courant d'échange correspondant est non nul. **L'oxydation de l'or par l'eau régale ne présente donc pas de blocage cinétique** (la réduction de H₃O⁺ est bloquée sur Au, mais elle n'est pas nécessaire ; c'est la réduction de NO₃⁻ qui assure le courant cathodique).

### Q36
#### Solution
Les complexes sont $\mathrm{AuCl_x(H_2O)_y^{(3-x)+}}$ avec x + y = 4 ; l'aquation successive remplace les Cl⁻ par des H₂O. Dans l'ordre des pH croissants (figure 2) :

- **A** = $\mathrm{AuCl_4^-}$ ;
- **B** = $\mathrm{AuCl_3(H_2O)}$ ;
- **C** = $\mathrm{[AuCl_2(H_2O)_2]^+}$ ;
- **D** = $\mathrm{[AuCl(H_2O)_3]^{2+}}$ ;
- **E** = $\mathrm{[Au(H_2O)_4]^{3+}}$.

La prédominance de AuCl₄⁻ est compatible avec le domaine **très acide** (forte concentration en Cl⁻ et pH bas), qui déplace les équilibres d'aquation $\mathrm{AuCl_4^- + H_2O \rightleftharpoons AuCl_3(H_2O) + Cl^-}$ vers la gauche ; l'intervalle exact se lit sur la figure 2 (image non OCRisée — typiquement pH ≲ 2).

**II.2 — Synthèse industrielle**

### Q37
#### Solution
Bilan de la synthèse : $\mathrm{Au(s) + \tfrac{3}{2}\,Cl_2(g) \rightarrow AuCl_3(g)}$, avec Δ_rH° = Δ_fH°(AuCl₃(g)) = **−115 kJ·mol⁻¹ < 0** : la réaction est exothermique et, comme Δ_n(gaz) = 1 − 3/2 = −1/2 < 0 (Δ_rS° < 0), élever la température défavorise l'équilibre (Δ_rG° = Δ_rH° − TΔ_rS°). Le choix de **250 °C** se justifie autrement : à cette température, AuCl₃ est **gazeux** et est entraîné hors du réacteur par le courant de dichlore, ce qui déplace l'équilibre vers la droite (Le Chatelier) et permet une conversion poussée ; 250 °C assure aussi une cinétique rapide, tout en restant en dessous de la température de décomposition de AuCl₃ (qui se décomposerait en AuCl + Cl₂).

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

## Partie III — Applications du chlorure d'or (III)

### Q40
#### Solution
Le cycle catalytique décrit l'**hydratation de l'alcyne** (addition d'eau sur la triple liaison, orientation Markovnikov) catalysée par AuCl₃, qui conduit à la cétone :

$$
\boxed{\mathrm{R^1{-}C{\equiv}C{-}R^2 + H_2O \xrightarrow{AuCl_3\ (cat.)} R^1{-}CO{-}CH_2{-}R^2}}
$$

### Q41
#### Solution
Étape (2) : la coordination de l'alcyne sur AuCl₃ (acide de Lewis) appauvrit la liaison C≡C en électrons π et la rend électrophile. Mécanisme aux flèches courbes : le doublet de l'oxygène de H₂O attaque le carbone le plus substitué de la triple liaison (orientation Markovnikov, la charge positive se développant sur le carbone le mieux stabilisé), tandis que les électrons π de la liaison C≡C se déplacent pour former la liaison C–Au sur l'autre carbone. On obtient un intermédiaire vinyl-or portant un groupe –OH₂⁺, qui par déprotonation conduit à l'énol (puis à la cétone par tautomérie).

### Q42
#### Solution
L'étape (4) est une **protodémétallation** : le groupement –AuCl₃ fixé sur le carbone vinylique est remplacé par un proton H⁺ (attaque électrophile de H⁺ sur le carbone riche en électrons lié à l'or), ce qui régénère le catalyseur AuCl₃. Elle s'apparente à une **substitution électrophile sur le carbone** (échange H/métal, analogue à une démercuration).

### Q43
#### Solution
L'étape (5) peut être décrite comme un processus **concerté** : migration du proton de l'oxygène vers le carbone vinylique accompagnée du départ de AuCl₃ et de la formation de la liaison C=O (tautomérisation de l'énol en cétone), sans rupture hétérolytique préliminaire.

Ce n'est **pas** une élimination réductrice : dans une élimination réductrice, le métal est **réduit** (ici Au passerait de +III à +I) avec formation d'une liaison C–H (ou C–C) et perte de deux ligands. Or, dans ce cycle catalytique, AuCl₃ est régénéré tel quel : le nombre d'oxydation de l'or reste **+III** à toutes les étapes. (Schéma exact de l'étape (5) : image, limite signalée dans la revue.)

### Q44
#### Solution
pKa(HCOOH/HCOO⁻) = 3,8 et pH = 2,7 < pKa :

```text
        HCOOH  |  HCOO⁻
   0 ─────────●───────── 14
            pH = 3,8
```

L'espèce prédominante est **HCOOH** (fraction ≈ 1/(1+10^(2,7−3,8)) ≈ 93 %).

### Q45
#### Solution
λ₀ est choisie au **maximum d'absorption de AuCl₄⁻** dans la fenêtre tracée (≈ 230 nm, lecture graphique indicatif — figure 3 en image), où seul AuCl₄⁻ absorbe (HCOOH n'absorbe pas) et où la variation d'absorbance est maximale. Comme la réaction consomme AuCl₄⁻, l'absorbance à λ₀ diminue au cours du temps :

$$
\boxed{\text{(a)} : t_0 = 0 \text{ (absorbance maximale, } [\mathrm{AuCl_4^-}] = C_0)}
$$

$$
\boxed{\text{(b)} : t = 120\ \text{min (AuCl_4^- consommé)}}
$$

### Q46
#### Solution
À λ₀, seule AuCl₄⁻ absorbe : loi de Beer–Lambert A = ε·l·[AuCl₄⁻], d'où [AuCl₄⁻](t) = A(t)/(ε·l). La vitesse vaut v = −d[AuCl₄⁻]/dt = −(1/(ε·l))·dA/dt. La **vitesse initiale v₀** est donc la pente de la tangente à l'origine de la courbe A(t), multipliée par −1/(ε·l) :

$$
\boxed{v_0 = -\frac{1}{\varepsilon\,l}\left(\frac{dA}{dt}\right)_{t=0}}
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

La loi de vitesse est $v = k\,[\mathrm{AuCl_4^-}]\,[\mathrm{HCOOH}]^{1/2}$. Un ordre partiel **non entier** (1/2) est impossible pour un acte élémentaire (où les ordres sont des entiers égaux à la molécularité) : la réaction **n'est pas un acte élémentaire**, c'est un mécanisme en plusieurs étapes.

### Q50
#### Solution
Série C : [HCOOH]₀ fixé, température variable, d'où k_obs = k(T)[HCOOH]₀^q et, par la loi d'Arrhenius k = A·exp(−E_a/RT) :

$$
\ln k_{\mathrm{obs}} = \ln A + q\ln[\mathrm{HCOOH}]_0 - \frac{E_a}{R}\cdot\frac{1}{T}
$$

Le graphe ln k_obs = f(1/T) a pour pente −E_a/R = −4,44×10³ K et pour ordonnée à l'origine 11,8 (R² = 0,996). Donc :

$$
E_a = 4{,}44{\times}10^{3} \times 8{,}31
$$

$$
\boxed{E_a \approx 36{,}9\ \mathrm{kJ\cdot mol^{-1}} \approx 37\ \mathrm{kJ\cdot mol^{-1}}}
$$

et, en unités de k_obs (s⁻¹) :

$$
\boxed{A = e^{11{,}8} \approx 1{,}3{\times}10^{5}\ \mathrm{s^{-1}}}
$$

## Bilan

- **Problème 1 (chimie organique)** : familles fonctionnelles (lactone, alcools) ; spectroscopie RMN ¹H (déplacements chimiques, couplages, échange D₂O) et IR (bandes caractéristiques) du prop-2-yn-1-ol ; réactif de Grignard formé in situ (EtMgBr) et réactions acide-base quasi totales (pKa) avec dégagement d'éthane ; double déprotonation (OH puis C≡C–H) puis silylation de l'acétylure par TMSCl (Si^δ+–Cl^δ−, silicium électrophile) ; stéréochimie (chiralité axiale des allènes, mélange racémique 50/50, diastéréoisomérie de l'addition sur la sulfinimine énantiopure) ; équilibre acide-base MeOH/K₂CO₃ déplacé par précipitation de KHCO₃ (Le Chatelier, solubilités) ; mécanisme A–E au silicium hypervalent (force motrice : liaison Si–F) ; mésylation (bon groupe partant) ; N-allylation ; mécanisme de Chauvin de la métathèse des alcènes (carbène [Ru]=CH₂, métallacyclobutanes, cyclorétro-[2+2]).
- **Problème 2 (chlorure d'or)** : Z = 79, période 6, colonne 11, exception de remplissage (5d¹⁰ 6s¹, stabilité de d¹⁰, NO +I stable) ; CFC (a = 2√2 r) et ρ(Au) ≈ 19,4 g·cm⁻³ ; diagramme d'OM des complexes (t₂g/e_g, plan carré vs octaédrique, AuCl₄⁻ d⁸ diamagnétique plan carré) ; électrochimie (E°(AuCl₄⁻/Au) = 0,90 V via β₄ = 10³⁰, K = 10⁻²⁷ avec HNO₃, 10⁻⁴⁵ avec HCl, eau régale E° = +0,06 V, pas de blocage cinétique grâce à la faible surtension de NO₃⁻/NO sur Au) ; thermochimie industrielle (Δ_rH° = −115 kJ·mol⁻¹, 250 °C = produit gazeux entraîné, Le Chatelier, Δ_n(gaz) = −1/2 donc haute pression favorable, rendement 78,5 %) ; catalyse par AuCl₃ (hydratation d'alcyne, protodémétallation) ; cinétique formelle (v = k[AuCl₄⁻][HCOOH]^½, méthode des vitesses initiales, pseudo-ordre k_obs = k[HCOOH]₀^q, E_a ≈ 37 kJ·mol⁻¹, A ≈ 1,3×10⁵ s⁻¹).
- **Limites** : questions appuyées sur des images non OCRisées (schémas réactionnels du problème 1, figures 2 et 3 du problème 2) traitées par la méthode et les réponses déductibles du texte ; voir la revue.
